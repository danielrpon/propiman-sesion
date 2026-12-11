-- ============================================================
-- Propiman · Sesión de valor con administradoras (tablas pmv_)
-- Proyecto Supabase compartido con el foro / IA-abilities.
-- Correr completo en el SQL Editor. Es idempotente.
-- Seguridad: las tablas no se leen ni escriben directo desde el navegador;
-- todo pasa por funciones que validan sesión, participante y tamaño.
-- La clave del presentador se guarda con hash (bcrypt) y se valida en el servidor.
-- ============================================================
create extension if not exists pgcrypto with schema extensions;

create table if not exists pmv_sesiones (
  id          text primary key,
  nombre      text not null,
  clave_hash  text not null,
  actual      text not null default 'info:Bienvenida',
  activa      boolean not null default true,
  created_at  timestamptz not null default now()
);

create table if not exists pmv_participantes (
  id         uuid primary key default gen_random_uuid(),
  sesion_id  text not null references pmv_sesiones(id) on delete cascade,
  nombre     text not null,
  created_at timestamptz not null default now()
);
alter table pmv_participantes add column if not exists correo   text;
alter table pmv_participantes add column if not exists ph       text;
alter table pmv_participantes add column if not exists telefono text;

create table if not exists pmv_respuestas (
  sesion_id      text not null references pmv_sesiones(id) on delete cascade,
  participante   uuid not null references pmv_participantes(id) on delete cascade,
  pregunta       text not null,
  valor          jsonb not null,
  updated_at     timestamptz not null default now(),
  primary key (participante, pregunta)
);

alter table pmv_sesiones      enable row level security;
alter table pmv_participantes enable row level security;
alter table pmv_respuestas    enable row level security;
revoke all on pmv_sesiones, pmv_participantes, pmv_respuestas from anon, authenticated;

-- Estado público de la sesión: solo la lámina/pregunta actual.
create or replace function pmv_estado(p_sesion text) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('actual', actual, 'nombre', nombre)
  from pmv_sesiones where id = p_sesion and activa;
$$;

drop function if exists pmv_unirse(text, text);
create or replace function pmv_unirse(p_sesion text, p_nombre text, p_correo text, p_ph text, p_tel text) returns uuid
language plpgsql security definer set search_path = public as $$
declare v uuid; n text := btrim(coalesce(p_nombre, '')); c text := lower(btrim(coalesce(p_correo, '')));
        h text := btrim(coalesce(p_ph, '')); t text := btrim(coalesce(p_tel, ''));
begin
  if not exists (select 1 from pmv_sesiones where id = p_sesion and activa) then raise exception 'sesion'; end if;
  if length(n) < 2 or length(n) > 60 then raise exception 'nombre'; end if;
  if length(c) > 120 or c !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then raise exception 'correo'; end if;
  if length(h) < 2 or length(h) > 100 then raise exception 'ph'; end if;
  if t !~ '^\+?[0-9 ()-]{7,20}$' then raise exception 'telefono'; end if;
  if (select count(*) from pmv_participantes where sesion_id = p_sesion) >= 25 then raise exception 'cupo'; end if;
  insert into pmv_participantes (sesion_id, nombre, correo, ph, telefono) values (p_sesion, n, c, h, t) returning id into v;
  return v;
end $$;

create or replace function pmv_responder(p_sesion text, p_part uuid, p_pregunta text, p_valor jsonb) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from pmv_participantes p join pmv_sesiones s on s.id = p.sesion_id
                 where p.id = p_part and p.sesion_id = p_sesion and s.activa) then raise exception 'participante'; end if;
  if p_pregunta !~ '^[a-z0-9_]{1,40}$' then raise exception 'pregunta'; end if;
  if length(p_valor::text) > 4000 then raise exception 'largo'; end if;
  if (select count(*) from pmv_respuestas where participante = p_part) >= 80 then raise exception 'cupo'; end if;
  insert into pmv_respuestas (sesion_id, participante, pregunta, valor) values (p_sesion, p_part, p_pregunta, p_valor)
  on conflict (participante, pregunta) do update set valor = excluded.valor, updated_at = now();
end $$;

-- Lo que el propio participante respondió (para retomar si recarga).
create or replace function pmv_mis_respuestas(p_sesion text, p_part uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce(jsonb_object_agg(pregunta, valor), '{}'::jsonb)
  from pmv_respuestas where sesion_id = p_sesion and participante = p_part;
$$;

-- Operaciones del presentador (clave validada en el servidor).
create or replace function pmv_admin(p_sesion text, p_clave text, p_op text, p_arg text default null) returns jsonb
language plpgsql security definer set search_path = public, extensions as $$
declare h text;
begin
  select clave_hash into h from pmv_sesiones where id = p_sesion;
  if h is null or crypt(coalesce(p_clave, ''), h) <> h then raise exception 'clave'; end if;
  if p_op = 'actual' then
    if length(coalesce(p_arg, '')) > 120 then raise exception 'largo'; end if;
    update pmv_sesiones set actual = p_arg where id = p_sesion;
    return jsonb_build_object('ok', true);
  elsif p_op = 'resultados' then
    return jsonb_build_object(
      'participantes', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'nombre', nombre, 'correo', correo, 'ph', ph, 'telefono', telefono) order by created_at)
                                 from pmv_participantes where sesion_id = p_sesion), '[]'::jsonb),
      'respuestas', coalesce((select jsonb_agg(jsonb_build_object('p', participante, 'q', pregunta, 'v', valor, 't', updated_at))
                              from pmv_respuestas where sesion_id = p_sesion), '[]'::jsonb));
  elsif p_op = 'reiniciar' then
    delete from pmv_participantes where sesion_id = p_sesion;
    update pmv_sesiones set actual = 'info:Bienvenida' where id = p_sesion;
    return jsonb_build_object('ok', true);
  end if;
  raise exception 'op';
end $$;

revoke all on function pmv_estado(text), pmv_unirse(text, text, text, text, text), pmv_responder(text, uuid, text, jsonb),
  pmv_mis_respuestas(text, uuid), pmv_admin(text, text, text, text) from public;
grant execute on function pmv_estado(text), pmv_unirse(text, text, text, text, text), pmv_responder(text, uuid, text, jsonb),
  pmv_mis_respuestas(text, uuid), pmv_admin(text, text, text, text) to anon, authenticated;

-- ============================================================
-- Crear la sesión: cambie <<CLAVE>> por una clave suya (no la escriba en ningún documento).
-- insert into pmv_sesiones (id, nombre, clave_hash)
-- values ('jd-dic26', 'Propiman · Sesión de valor', extensions.crypt('<<CLAVE>>', extensions.gen_salt('bf')));
-- ============================================================

-- ---- Invitaciones personales (10-dic): ?i=<código> prellena el formulario de ingreso.
-- Los datos viven aquí, nunca en el enlace ni en el repo. El enlace sin ?i= llega en blanco.
create table if not exists pmv_invitaciones (
  token text primary key check (length(token) between 16 and 40),
  sesion text not null references pmv_sesiones(id) on delete cascade,
  nombre text, correo text, ph text, telefono text,
  creada timestamptz not null default now()
);
alter table pmv_invitaciones enable row level security;
revoke all on pmv_invitaciones from anon, authenticated;

create or replace function pmv_invitacion(p_token text) returns json
language sql stable security definer set search_path = public as $$
  select json_build_object('sesion', sesion, 'nombre', nombre, 'correo', correo, 'ph', ph, 'telefono', telefono)
  from pmv_invitaciones where token = p_token and length(p_token) >= 16;
$$;
revoke all on function pmv_invitacion(text) from public;
grant execute on function pmv_invitacion(text) to anon, authenticated;
