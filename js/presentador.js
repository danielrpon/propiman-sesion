{
  const A = window.PMV_API, P = window.PMV, esc = A.esc;
  const $ = (s) => document.querySelector(s);
  const S = [...document.querySelectorAll('.slide')];
  const KC = 'pmv-clave::' + A.SES;
  let i = 0, clave = null, data = { participantes: [], respuestas: [] }, lastPush = null;
  try { clave = sessionStorage.getItem(KC); } catch (e) {}
  if (A.DEMO && !clave) clave = 'admin';
  const ITEMS = {}; P.GRUPOS.forEach(g => g.items.forEach(it => ITEMS[it.id] = it));
  const joinURL = location.origin + location.pathname.replace(/presentador\.html$/, '') + (A.SES !== window.PMV_CONFIG.SESION ? '?s=' + A.SES : '') + (A.DEMO ? (A.SES !== window.PMV_CONFIG.SESION ? '&' : '?') + 'demo=1' : '');

  // ---------- navegación
  function fit() { const k = Math.min(innerWidth / 1280, innerHeight / 720); S.forEach(s => s.style.transform = `translate(-50%,-50%) scale(${k})`); }
  function keyOf(s) { return s.dataset.key || ('info:' + s.dataset.title); }
  function go(n) {
    i = Math.max(0, Math.min(S.length - 1, n));
    S.forEach((s, j) => s.classList.toggle('on', j === i));
    $('#cnt').textContent = (i + 1) + ' / ' + S.length;
    location.hash = String(i + 1);
    push(); paint();
    document.querySelectorAll('video.pv').forEach(v => { if (S[i].contains(v)) { v.currentTime = 0; v.play().catch(() => {}); } else v.pause(); });
  }
  async function push() {
    const k = keyOf(S[i]); if (!clave || k === lastPush) return;
    try { await A.admin(clave, 'actual', k); lastPush = k; setNet(true); } catch (e) { setNet(false, e); }
  }
  function setNet(ok, e) {
    const d = $('#net'); d.className = 'pmv-dot ' + (ok ? 'ok' : 'ko');
    d.title = ok ? 'Conectado' : 'Sin conexión' + (e ? ': ' + e.message : '');
    if (e && e.code === 'clave') { clave = null; try { sessionStorage.removeItem(KC); } catch (x) {} askKey('Clave incorrecta'); }
  }

  // ---------- respuestas
  function byPart() {
    const m = {}; data.participantes.forEach(p => m[p.id] = { nombre: p.nombre, ph: p.ph, correo: p.correo, telefono: p.telefono, r: {} });
    data.respuestas.forEach(r => { if (m[r.p]) m[r.p].r[r.q] = r.v; });
    return Object.values(m);
  }
  const has = (v) => v != null && !(Array.isArray(v) && !v.length) && !(typeof v === 'object' && !Array.isArray(v) && !Object.values(v).some(x => x != null && x !== '')) && v !== '';
  function rangoL(v) { const r = P.RANGOS.find(x => x.v === v); return r ? r.l : '—'; }
  function resumen(it, v) {
    if (!has(v)) return '—';
    switch (it.tipo) {
      case 'escala': return v + ' de ' + it.max;
      case 'texto': case 'unica': return String(v);
      case 'multi': return v.join(', ');
      case 'orden': return v.map((x, k) => (k + 1) + '. ' + x).join(' · ');
      case 'matriz': return it.filas.map((f, k) => v[k] ? f + ': ' + v[k] : null).filter(Boolean).join(' · ');
      case 'horas': { const t = it.filas.reduce((a, [k]) => a + (parseFloat(v[k]) || 0), 0); return it.filas.map(([k, l]) => v[k] != null ? l + ' ' + v[k] + ' h' : null).filter(Boolean).join(' · ') + ` (≈ ${Math.round(t * 4.3)} h/mes)`; }
      case 'precio': return it.filas.map(([k, l]) => v[k] ? l + ': ' + rangoL(v[k]) : null).filter(Boolean).join(' · ');
    }
    return JSON.stringify(v);
  }

  // ---------- pintar
  const parts = () => byPart();
  function optCounts(it, getSel) {
    const ps = parts(); return (o) => ps.filter(p => getSel(p.r[it.id], o)).map(p => p.nombre);
  }
  function chipsViz(it, opts, isSel) {
    const who = optCounts(it, isSel), many = parts().length > 1;
    return '<div class="vchips">' + opts.map(o => { const w = who(o); return `<span class="vc${w.length ? ' on' : ''}">${esc(o)}${many && w.length ? `<b>${w.length}</b>` : ''}</span>`; }).join('') + '</div>';
  }
  function viz(it) {
    const ps = parts().filter(p => has(p.r[it.id]));
    const lab = it.label ? `<div class="vl">${esc(it.label)}</div>` : '';
    if (it.tipo === 'unica') return `<div class="vi">${lab}${chipsViz(it, it.opciones, (v, o) => v === o)}</div>`;
    if (it.tipo === 'multi') return `<div class="vi">${lab}${chipsViz(it, it.opciones, (v, o) => Array.isArray(v) && v.includes(o))}</div>`;
    if (it.tipo === 'escala') {
      const avg = ps.length ? ps.reduce((a, p) => a + p.r[it.id], 0) / ps.length : null;
      return `<div class="vi">${lab}<div class="vscale">` + Array.from({ length: it.max }, (_, k) => `<span class="${avg != null && Math.round(avg) === k + 1 ? 'on' : ''}">${k + 1}</span>`).join('') + `</div><div class="vends"><span>${esc(it.extremos[0])}</span><span>${esc(it.extremos[1])}</span></div></div>`;
    }
    if (it.tipo === 'texto') return `<div class="vi">${lab}` + (ps.length ? ps.map(p => `<blockquote>${esc(p.r[it.id])}<cite>${esc(p.nombre)}</cite></blockquote>`).join('') : '<div class="vempty">Sin comentario todavía</div>') + '</div>';
    if (it.tipo === 'orden') {
      return `<div class="vi">${lab}` + (ps.length ? ps.map(p => '<ol class="vord">' + p.r[it.id].map(x => `<li>${esc(x)}</li>`).join('') + '</ol>').join('') : '<div class="vempty">Esperando el orden…</div>') + '</div>';
    }
    if (it.tipo === 'matriz') {
      const all = parts();
      return `<div class="vi">${lab}<table class="vmx"><thead><tr><th></th>${it.opciones.map(o => `<th>${esc(o)}</th>`).join('')}</tr></thead><tbody>` +
        it.filas.map((f, k) => `<tr><td>${esc(f)}</td>` + it.opciones.map(o => { const n = all.filter(p => p.r[it.id] && p.r[it.id][k] === o).length; return `<td class="${n ? 'on' : ''}">${n ? (all.length > 1 ? n : '●') : ''}</td>`; }).join('') + '</tr>').join('') + '</tbody></table></div>';
    }
    if (it.tipo === 'horas') {
      const p = ps[0]; const o = p ? p.r[it.id] : {};
      const mx = Math.max(10, ...it.filas.map(([k]) => parseFloat(o[k]) || 0));
      const tot = it.filas.reduce((a, [k]) => a + (parseFloat(o[k]) || 0), 0);
      return `<div class="vi vhrs">` + it.filas.map(([k, l]) => `<div class="hr"><span>${esc(l)}</span><i><b style="width:${(parseFloat(o[k]) || 0) / mx * 100}%"></b></i><em>${o[k] != null ? esc(o[k]) + ' h' : '—'}</em></div>`).join('') + `<div class="htot">≈ <b>${Math.round(tot * 4.3)}</b> horas al mes de su equipo</div></div>`;
    }
    if (it.tipo === 'precio') {
      const n = it.opciones.length, cols = ['#8FA0C8', '#1C7C4A', '#E28A1C', '#C62F45'];
      const p = ps[0]; const o = p ? p.r[it.id] : {};
      const marks = it.filas.map(([k, l], j) => { const x = it.opciones.findIndex(r => r.v === o[k]); return x < 0 ? '' : `<div class="vwm" style="left:${(x + .5) / n * 100}%;top:${j * 34}px;--c:${cols[j]}"><i></i><span>${esc(l)}</span></div>`; }).join('');
      const g = it.opciones.findIndex(r => r.v === o.ganga), c = it.opciones.findIndex(r => r.v === o.caro);
      const band = g >= 0 && c >= 0 && c >= g ? `<div class="vwb" style="left:${g / n * 100}%;width:${(c - g + 1) / n * 100}%"></div>` : '';
      const ref = (r) => r.b ? `$${Math.round(r.a * it.ref / 1000)}–${Math.round(r.b * it.ref / 1000)} mil` : `+$${Math.round(r.a * it.ref / 1000)} mil`;
      return `<div class="vi vw"><div class="vwr">${band}${it.opciones.map(r => `<div class="vwc"><b>${esc(r.l)}</b><small>${ref(r)} · ${it.ref} viv.</small></div>`).join('')}</div><div class="vwz">${marks || '<div class="vempty">Esperando sus respuestas…</div>'}</div>` +
        (band ? `<div class="vwt">Rango que le parece razonable: <b>${esc(rangoL(o.ganga))}</b> a <b>${esc(rangoL(o.caro))}</b> por vivienda al mes</div>` : '') + '</div>';
    }
    return '';
  }
  function paint() {
    const s = S[i], k = s.dataset.key, g = k && P.porKey[k];
    const who = parts();
    $('#pp').textContent = who.length ? who.map(p => p.nombre + (p.ph ? ' · ' + p.ph : '')).join(', ') : 'Nadie conectado todavía';
    if (!g) { const ov = s.querySelector('.ov'); ov && ov.remove(); return; }
    if (s.classList.contains('qs')) {
      const done = who.some(p => g.items.some(it => has(p.r[it.id])));
      s.innerHTML = `<div class="qk">${esc(g.bloque)}</div><div class="qt">${esc(g.titulo)}</div>` +
        `<div class="qlive${done ? ' done' : ''}"><i></i>${done ? esc(who.map(p => p.nombre).join(', ')) + ' respondiendo en vivo' : 'Esperando respuestas desde el celular…'}</div>` +
        `<div class="qbody${g.items.length > 2 ? ' three' : ''}${g.items.some(it => ['precio', 'horas', 'matriz', 'orden'].includes(it.tipo)) ? ' wide' : ''}">${g.items.map(viz).join('')}</div>` +
        '<img class="logo" src="img/propiman-logo.png" alt="Propiman">';
    } else {
      let ov = s.querySelector('.ov');
      const lines = who.flatMap(p => g.items.map(it => has(p.r[it.id]) ? `<div><b>${esc(it.label || g.titulo)}</b>${esc(resumen(it, p.r[it.id]))}</div>` : '')).join('');
      if (!lines) { ov && ov.remove(); return; }
      if (!ov) { ov = document.createElement('div'); ov.className = 'ov'; s.appendChild(ov); }
      ov.innerHTML = `<p><i></i>${esc(who.map(p => p.nombre).join(', '))} · en vivo</p>${lines}`;
    }
  }
  async function pull() {
    if (!clave) return;
    try { data = await A.admin(clave, 'resultados') || data; setNet(true); paint(); if (lastPush !== keyOf(S[i])) push(); }
    catch (e) { setNet(false, e); }
  }

  // ---------- exportar
  function md() {
    const L = ['# Sesión de valor Propiman · ' + new Date().toLocaleDateString('es-CO'), ''];
    byPart().forEach(p => {
      L.push('## ' + p.nombre + (p.ph ? ' · ' + p.ph : ''), '', '- Correo: ' + (p.correo || '—'), '- Teléfono: ' + (p.telefono || '—'), '');
      P.GRUPOS.forEach(g => { L.push('### ' + g.titulo); g.items.forEach(it => L.push('- ' + (it.label || it.id) + ': ' + resumen(it, p.r[it.id]))); L.push(''); });
    });
    return L.join('\n');
  }
  function toast(t) { const e = $('#ts'); e.textContent = t; e.style.display = 'block'; clearTimeout(e._t); e._t = setTimeout(() => e.style.display = 'none', 2400); }
  $('#bE').onclick = async () => {
    await pull(); const t = md();
    try { await navigator.clipboard.writeText(t); } catch (e) {}
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([t], { type: 'text/markdown' }));
    a.download = 'Sesion Propiman ' + new Date().toISOString().slice(0, 10) + '.md'; a.click(); toast('Respuestas copiadas y descargadas');
  };
  $('#bR').onclick = async () => {
    if ($('#bR').dataset.armed !== '1') { $('#bR').dataset.armed = '1'; $('#bR').textContent = '¿Seguro? Toque otra vez'; setTimeout(() => { $('#bR').dataset.armed = ''; $('#bR').textContent = 'Reiniciar'; }, 3000); return; }
    try { await A.admin(clave, 'reiniciar'); lastPush = null; data = { participantes: [], respuestas: [] }; toast('Sesión reiniciada'); push(); paint(); } catch (e) { setNet(false, e); }
    $('#bR').dataset.armed = ''; $('#bR').textContent = 'Reiniciar';
  };
  function fs() { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen().catch(() => {}); }
  $('#bF').onclick = fs;

  // ---------- clave
  function askKey(msg) {
    const m = $('#key'); m.style.display = 'flex'; $('#kmsg').textContent = msg || ''; setTimeout(() => $('#kin').focus(), 50);
  }
  $('#kf').addEventListener('submit', async (e) => {
    e.preventDefault(); const c = $('#kin').value;
    try { await A.admin(c, 'resultados'); clave = c; try { sessionStorage.setItem(KC, c); } catch (x) {} $('#key').style.display = 'none'; lastPush = null; push(); pull(); }
    catch (x) { $('#kmsg').textContent = x.code === 'clave' ? 'Clave incorrecta' : 'Sin conexión con la base de datos'; }
  });

  // ---------- ingreso (QR en la portada)
  document.querySelectorAll('.join .url').forEach(e => e.textContent = joinURL.replace(/^https?:\/\//, ''));
  if (window.QRCode) document.querySelectorAll('.join .qr').forEach(e => new QRCode(e, { text: joinURL, width: 112, height: 112, colorDark: '#0D132D', colorLight: '#ffffff', correctLevel: QRCode.CorrectLevel.M }));

  addEventListener('keydown', (e) => {
    if (/INPUT|TEXTAREA/.test(document.activeElement.tagName)) return;
    if (['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); go(i + 1); }
    else if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); go(i - 1); }
    else if (e.key === 'f' || e.key === 'F') fs();
    else if (e.key === 'o' || e.key === 'O') document.body.classList.toggle('sin-ov');
  });
  document.querySelectorAll('video.pv').forEach(v => {
    const sec = v.closest('section'), b = sec.querySelector('.vplay');
    const sync = () => sec.classList.toggle('vplaying', !v.paused && !v.ended);
    ['play', 'playing', 'pause', 'ended'].forEach(e => v.addEventListener(e, sync));
    v.addEventListener('click', () => v.paused ? v.play() : v.pause());
    b && b.addEventListener('click', (e) => { e.stopPropagation(); if (v.ended) v.currentTime = 0; v.play().catch(() => {}); });
  });
  addEventListener('resize', fit);
  if (A.DEMO) A.onLocal(pull);
  i = Math.max(0, (parseInt(location.hash.slice(1)) || 1) - 1);
  fit(); go(i);
  if (!clave) askKey(); else pull();
  setInterval(pull, window.PMV_CONFIG.POLL_MS);
}
