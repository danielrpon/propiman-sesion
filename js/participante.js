{
  const A = window.PMV_API, P = window.PMV, esc = A.esc;
  const $ = (s) => document.querySelector(s);
  const KP = 'pmv-part::' + A.SES + (A.DEMO ? '::demo' : '');
  let pid = null, mine = {}, actual = null, saving = {};
  try { pid = localStorage.getItem(KP); } catch (e) {}

  const fmt = (n) => '$' + Math.round(n).toLocaleString('es-CO');
  const money = (n) => n >= 1e6 ? '$' + (n / 1e6).toLocaleString('es-CO', { maximumFractionDigits: 1 }) + ' M' : '$' + Math.round(n / 1000).toLocaleString('es-CO') + ' mil';

  function chipsHTML(id, opts, sel, cls) {
    return `<div class="chips ${cls || ''}" data-id="${id}">` + opts.map(o => `<button type="button" class="chip${sel(o) ? ' on' : ''}" data-v="${esc(o)}">${esc(o)}</button>`).join('') + '</div>';
  }
  function item(it) {
    const v = mine[it.id];
    const lb = it.label ? `<span class="lb">${esc(it.label)}</span>` : '';
    switch (it.tipo) {
      case 'escala': {
        const n = []; for (let i = it.min; i <= it.max; i++) n.push(String(i));
        return `<div class="it">${lb}${chipsHTML(it.id, n, o => String(v) === o, 'scale')}<div class="ends"><span>${esc(it.extremos[0])}</span><span>${esc(it.extremos[1])}</span></div></div>`;
      }
      case 'texto':
        return `<div class="it"><label for="t_${it.id}">${esc(it.label)}</label><textarea id="t_${it.id}" data-id="${it.id}" rows="${it.corto ? 2 : 3}" maxlength="900" placeholder="${esc(it.ph || '')}">${esc(v || '')}</textarea></div>`;
      case 'unica':
        return `<div class="it">${lb}${chipsHTML(it.id, it.opciones, o => v === o)}</div>`;
      case 'multi':
        return `<div class="it">${lb}${chipsHTML(it.id, it.opciones, o => Array.isArray(v) && v.includes(o))}</div>`;
      case 'orden': {
        const arr = Array.isArray(v) ? v : [];
        return `<div class="it">${lb}<div class="chips ord" data-id="${it.id}">` + it.opciones.map(o => { const k = arr.indexOf(o); return `<button type="button" class="chip${k >= 0 ? ' on' : ''}" data-v="${esc(o)}">${k >= 0 ? `<span class="n">${k + 1}</span>` : ''}${esc(o)}</button>`; }).join('') + `</div><div class="ends"><span>${arr.length}/${it.opciones.length} ordenados</span><span>Toque de nuevo para quitar</span></div></div>`;
      }
      case 'matriz': {
        const o = v || {};
        return `<div class="it">${lb}` + it.filas.map((f, i) => `<div class="row"><div class="rl">${esc(f)}</div><div class="chips mx" data-id="${it.id}" data-f="${i}">` + it.opciones.map(op => `<button type="button" class="chip${o[i] === op ? ' on' : ''}" data-v="${esc(op)}">${esc(op)}</button>`).join('') + '</div></div>').join('') + '</div>';
      }
      case 'horas': {
        const o = v || {};
        const tot = it.filas.reduce((a, [k]) => a + (parseFloat(o[k]) || 0), 0);
        return `<div class="it hrs">` + it.filas.map(([k, l]) => `<div class="row"><label class="rl" for="h_${k}">${esc(l)}</label><input id="h_${k}" type="number" inputmode="decimal" min="0" max="200" step="1" placeholder="0" data-id="${it.id}" data-k="${k}" value="${esc(o[k] ?? '')}"></div>`).join('') +
          `</div><div class="total"><span>Al mes, aprox.</span><b id="htot">${Math.round(tot * 4.3)} h</b></div>`;
      }
      case 'precio': {
        const o = v || {};
        return `<div class="it">` + it.filas.map(([k, l]) => {
          const sel = it.opciones.find(r => r.v === o[k]);
          const eq = sel ? `En una copropiedad de ${it.ref} viviendas: <b>${sel.b ? money(sel.a * it.ref) + ' – ' + money(sel.b * it.ref) : 'más de ' + money(sel.a * it.ref)}</b> al mes` : '&nbsp;';
          return `<div class="row"><div class="rl">${esc(l)}</div><div class="chips pr" data-id="${it.id}" data-k="${k}">` + it.opciones.map(r => `<button type="button" class="chip${o[k] === r.v ? ' on' : ''}" data-v="${r.v}">${esc(r.l)}</button>`).join('') + `</div><div class="eq">${eq}</div></div>`;
        }).join('') + `<div class="warn" id="pwarn">Normalmente cada respuesta queda igual o por encima de la anterior. Si lo ve distinto, está bien: déjelo así.</div></div>`;
      }
    }
    return '';
  }

  function renderGroup(g) {
    const idx = P.GRUPOS.indexOf(g);
    $('#prog').textContent = `${idx + 1} de ${P.GRUPOS.length}`;
    $('#bar').style.width = ((idx + 1) / P.GRUPOS.length * 100) + '%';
    $('#app').innerHTML = `<p class="kick">${esc(g.bloque)}</p><h1>${esc(g.titulo)}</h1>${g.ayuda ? `<p class="help">${esc(g.ayuda)}</p>` : '<p class="help"></p>'}` +
      g.items.map(item).join('') + '<p class="note">Sus respuestas se guardan solas. Juan Camilo y Daniel las ven para entender su operación.</p>';
    checkPrecio();
  }
  function renderInfo(t) {
    $('#prog').textContent = ''; $('#bar').style.width = '0';
    $('#app').innerHTML = `<div class="wait"><div class="dot"></div><p class="kick">En la presentación</p><h1>${esc(t)}</h1><p class="help">Siga la presentación en la llamada. Cuando haya una pregunta para usted, aparecerá aquí.</p></div>`;
  }
  function renderJoin(msg) {
    $('#prog').textContent = '';
    $('#app').innerHTML = `<p class="kick">Bienvenido</p><h1>Queremos <em>escucharle</em></h1><p class="help">Durante la presentación le haremos algunas preguntas cortas. Sus respuestas nos ayudan a diseñar Propiman para administradoras como la suya.</p>
      <form id="jf" class="it jf" novalidate>
        <label for="nm">Su nombre</label><input id="nm" type="text" autocomplete="name" maxlength="60" required placeholder="Nombre y apellido">
        <label for="ph">Administradora o PH</label><input id="ph" type="text" autocomplete="organization" maxlength="100" required placeholder="Nombre de la administradora">
        <label for="em">Correo electrónico</label><input id="em" type="email" inputmode="email" autocomplete="email" maxlength="120" required placeholder="nombre@empresa.com">
        <label for="tl">Teléfono de contacto</label><input id="tl" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" required placeholder="300 000 0000">
        <button class="btn" type="submit">Entrar</button>${msg ? `<p class="err">${esc(msg)}</p>` : ''}
        <p class="help small">Solo Juan Camilo y Daniel ven estos datos. Los usamos para enviarle el resumen de la sesión.</p></form>`;
    const KD = KP + '::datos'; try { const d = JSON.parse(localStorage.getItem(KD) || '{}'); ['nm', 'ph', 'em', 'tl'].forEach(k => d[k] && ($('#' + k).value = d[k])); } catch (x) {}
    // Invitación personal (?i=<código>): prellena lo que ya sabemos; el enlace genérico llega en blanco.
    const tok = (new URLSearchParams(location.search).get('i') || '').replace(/[^a-z0-9]/gi, '').slice(0, 40);
    if (tok && !msg) A.invitacion(tok).then(v => { if (!v) return; [['nm', v.nombre], ['ph', v.ph], ['em', v.correo], ['tl', v.telefono]].forEach(([k, x]) => { const el = $('#' + k); if (el && x && !el.value) el.value = x; }); const vacio = ['nm', 'ph', 'em', 'tl'].find(k => !$('#' + k).value); if (vacio) $('#' + vacio).focus(); }).catch(() => {});
    $('#jf').addEventListener('submit', async (e) => {
      e.preventDefault();
      const d = { nombre: $('#nm').value.trim(), ph: $('#ph').value.trim(), correo: $('#em').value.trim().toLowerCase(), telefono: $('#tl').value.trim() };
      try { localStorage.setItem(KD, JSON.stringify({ nm: d.nombre, ph: d.ph, em: d.correo, tl: d.telefono })); } catch (x) {}
      const bad = d.nombre.length < 2 ? 'nm' : d.ph.length < 2 ? 'ph' : !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.correo) ? 'em' : !/^\+?[0-9 ()-]{7,20}$/.test(d.telefono) ? 'tl' : null;
      if (bad) { renderJoin({ nm: 'Escriba su nombre.', ph: 'Escriba el nombre de la administradora.', em: 'Revise el correo electrónico.', tl: 'Revise el teléfono (solo números).' }[bad]); $('#' + bad).focus(); return; }
      e.submitter && (e.submitter.disabled = true);
      try { pid = await A.unirse(d); try { localStorage.setItem(KP, pid); } catch (x) {} actual = null; tick(); }
      catch (x) { renderJoin(x.code === 'sesion' ? 'La sesión no está abierta todavía.' : ['correo', 'telefono', 'ph', 'nombre'].includes(x.code) ? 'Revise los datos e intente de nuevo.' : 'No pudimos entrar. Revise su conexión e intente de nuevo.'); }
    });
  }

  let toastT;
  function toast(t) { const s = $('#saved'); s.textContent = t; s.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => s.classList.remove('on'), 1400); }
  function save(id, val) {
    mine[id] = val;
    clearTimeout(saving[id]);
    saving[id] = setTimeout(async () => {
      try { await A.responder(pid, id, val); toast('Guardado ✓'); }
      catch (e) { if (e.code === 'participante') { localStorage.removeItem(KP); pid = null; renderJoin('La sesión se reinició. Entre de nuevo, por favor.'); } else toast('Sin conexión: reintentando…'), setTimeout(() => save(id, val), 2500); }
    }, 350);
  }
  function findItem(id) { for (const g of P.GRUPOS) for (const it of g.items) if (it.id === id) return it; }
  function checkPrecio() {
    const w = $('#pwarn'); if (!w) return;
    const it = findItem('precio'), o = mine.precio || {}, idx = (k) => it.opciones.findIndex(r => r.v === o[k]);
    const s = it.filas.map(([k]) => idx(k)).filter(x => x >= 0);
    w.style.display = s.some((x, i) => i && x < s[i - 1]) ? 'block' : 'none';
  }

  document.addEventListener('click', (e) => {
    const b = e.target.closest('.chip'); if (!b) return;
    const box = b.parentElement, id = box.dataset.id, it = findItem(id), v = b.dataset.v;
    if (!it) return;
    if (it.tipo === 'escala') save(id, Number(v));
    else if (it.tipo === 'unica') save(id, mine[id] === v ? null : v);
    else if (it.tipo === 'multi') {
      const a = Array.isArray(mine[id]) ? [...mine[id]] : [];
      const k = a.indexOf(v);
      if (k >= 0) a.splice(k, 1); else { if (it.max && a.length >= it.max) { toast('Máximo ' + it.max); return; } a.push(v); }
      save(id, a);
    } else if (it.tipo === 'orden') {
      const a = Array.isArray(mine[id]) ? [...mine[id]] : []; const k = a.indexOf(v);
      if (k >= 0) a.splice(k, 1); else a.push(v); save(id, a);
    } else if (it.tipo === 'matriz') {
      const o = { ...(mine[id] || {}) }, f = box.dataset.f; o[f] = o[f] === v ? null : v; save(id, o);
    } else if (it.tipo === 'precio') {
      const o = { ...(mine[id] || {}) }, k = box.dataset.k; o[k] = o[k] === v ? null : v; save(id, o);
    }
    const g = P.porKey[actual]; if (g) { const y = scrollY; renderGroup(g); scrollTo(0, y); }
  });
  document.addEventListener('input', (e) => {
    const t = e.target, id = t.dataset.id; if (!id) return;
    const it = findItem(id);
    if (it.tipo === 'texto') save(id, t.value.slice(0, 900));
    if (it.tipo === 'horas') {
      const o = { ...(mine[id] || {}) }; o[t.dataset.k] = t.value === '' ? null : Math.max(0, Math.min(200, Number(t.value))); save(id, o);
      const tot = it.filas.reduce((a, [k]) => a + (parseFloat(o[k]) || 0), 0); $('#htot').textContent = Math.round(tot * 4.3) + ' h';
    }
  });

  async function tick() {
    if (!pid) { if (!$('#jf')) renderJoin(); return; }
    let st;
    try { st = await A.estado(); } catch (e) { return; }
    if (!st) { renderInfo('La sesión no está abierta todavía'); return; }
    if (st.actual === actual) return;
    const typing = document.activeElement && /TEXTAREA|INPUT/.test(document.activeElement.tagName);
    if (typing) { document.activeElement.blur(); }
    actual = st.actual;
    if (!Object.keys(mine).length) { try { mine = (await A.mias(pid)) || {}; } catch (e) {} }
    const g = P.porKey[actual];
    if (g) { renderGroup(g); scrollTo(0, 0); }
    else if (actual === 'fin') renderInfo('¡Gracias por su tiempo!');
    else renderInfo(String(actual).replace(/^info:/, ''));
  }
  tick();
  setInterval(tick, window.PMV_CONFIG.POLL_MS);
  A.onLocal(tick);
}
