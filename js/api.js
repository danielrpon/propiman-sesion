// Capa de datos: Supabase (RPC por fetch, sin librería) o modo práctica (?demo=1, localStorage entre pestañas).
(function () {
  const C = window.PMV_CONFIG;
  const q = new URLSearchParams(location.search);
  const SES = (q.get('s') || C.SESION).replace(/[^a-z0-9-]/gi, '').slice(0, 40);
  const DEMO = q.get('demo') === '1';

  async function rpc(fn, args) {
    const r = await fetch(`${C.SUPABASE_URL}/rest/v1/rpc/${fn}`, {
      method: 'POST',
      headers: { apikey: C.SUPABASE_ANON_KEY, Authorization: `Bearer ${C.SUPABASE_ANON_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify(args)
    });
    const t = await r.text();
    let d = null; try { d = t ? JSON.parse(t) : null; } catch (e) { d = t; }
    if (!r.ok) { const m = (d && d.message) || r.statusText; const e = new Error(m); e.code = m; throw e; }
    return d;
  }

  // ---- modo práctica
  const K = 'pmv-demo::' + SES;
  const bc = ('BroadcastChannel' in window) ? new BroadcastChannel(K) : null;
  function dl() { try { return JSON.parse(localStorage.getItem(K)) || { actual: 'info:Bienvenida', parts: [], resp: {} }; } catch (e) { return { actual: 'info:Bienvenida', parts: [], resp: {} }; } }
  function ds(o) { localStorage.setItem(K, JSON.stringify(o)); bc && bc.postMessage(1); }
  const uid = () => (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random());

  const api = DEMO ? {
    estado: async () => ({ actual: dl().actual, nombre: 'Sesión de práctica' }),
    unirse: async (d) => { const o = dl(); const id = uid(); o.parts.push({ id, nombre: d.nombre, correo: d.correo, ph: d.ph, telefono: d.telefono }); ds(o); return id; },
    responder: async (p, k, v) => { const o = dl(); o.resp[p + '|' + k] = { p, q: k, v, t: new Date().toISOString() }; ds(o); },
    mias: async (p) => { const o = dl(), r = {}; Object.values(o.resp).forEach(x => { if (x.p === p) r[x.q] = x.v; }); return r; },
    admin: async (clave, op, arg) => {
      const o = dl();
      if (clave !== 'admin') throw Object.assign(new Error('clave'), { code: 'clave' });
      if (op === 'actual') { o.actual = arg; ds(o); return { ok: true }; }
      if (op === 'resultados') return { participantes: o.parts, respuestas: Object.values(o.resp) };
      if (op === 'reiniciar') { ds({ actual: 'info:Bienvenida', parts: [], resp: {} }); return { ok: true }; }
    }
  } : {
    estado: () => rpc('pmv_estado', { p_sesion: SES }),
    // Si la base aún no tiene el ingreso de 5 campos, entra con el de 2 (nombre + PH en el nombre) para no bloquear la sesión.
    unirse: (d) => rpc('pmv_unirse', { p_sesion: SES, p_nombre: d.nombre, p_correo: d.correo, p_ph: d.ph, p_tel: d.telefono })
      .catch(e => /pmv_unirse|PGRST202|schema cache/i.test(e.message) ? rpc('pmv_unirse', { p_sesion: SES, p_nombre: (d.nombre + ' · ' + d.ph).slice(0, 60) }) : Promise.reject(e)),
    responder: (p, k, v) => rpc('pmv_responder', { p_sesion: SES, p_part: p, p_pregunta: k, p_valor: v }),
    mias: (p) => rpc('pmv_mis_respuestas', { p_sesion: SES, p_part: p }),
    invitacion: (tok) => DEMO ? Promise.resolve(null) : rpc('pmv_invitacion', { p_token: tok }),
    admin: (clave, op, arg) => rpc('pmv_admin', { p_sesion: SES, p_clave: clave, p_op: op, p_arg: arg ?? null })
  };
  api.SES = SES; api.DEMO = DEMO;
  api.onLocal = (fn) => { if (bc) bc.onmessage = fn; window.addEventListener('storage', e => { if (e.key === K) fn(); }); };
  api.esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  window.PMV_API = api;
})();
