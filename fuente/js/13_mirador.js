// Mirador: apunta el teléfono y aparecen los lugares en su dirección real. Brújula + ubicación, sin red.
(() => {
  const { U, E, $ } = AT, ANG = 62; let rumbo = 180, sensor = false, video, bloqueo, cuadro, L = [], quita = [];
  const rosa = { es: 'NESO', en: 'NESW', fr: 'NESO', it: 'NESO', zh: '北东南西' };
  const dibuja = () => {
    cuadro = 0; const d = $('#lookout'); if (!d.open) return; const w = d.clientWidth, h = d.clientHeight, filas = [[], [], [], []], arriba = 118, paso = Math.min(92, (h - 330) / 4);
    for (const x of L) {
      const a = ((x.r - rumbo + 540) % 360) - 180, X = w / 2 + a / ANG * w, b = x.b; if (Math.abs(a) > ANG / 2 + 14) { b.style.visibility = 'hidden'; continue; }
      const f = filas.findIndex(F => F.every(y => Math.abs(y - X) > 180)); if (f < 0) { b.style.visibility = 'hidden'; continue; } filas[f].push(X);
      b.style.visibility = 'visible'; b.style.transform = `translate(${X.toFixed(1)}px,${arriba + (3 - f) * paso}px)`; b.style.setProperty('--h', 16 + f * paso + 'px');
    }
    const R = $('#regla'); if (R) R.innerHTML = [...rosa[AT.idioma]].map((c, i) => { const a = ((i * 90 - rumbo + 540) % 360) - 180; return Math.abs(a) < 100 ? `<span style="transform:translateX(${w / 2 + a / 200 * w}px)">${c}</span>` : ''; }).join('');
  };
  const pide = () => { cuadro ||= requestAnimationFrame(dibuja); };
  const gira = v => { const d = ((v - rumbo + 540) % 360) - 180; rumbo = (rumbo + d * (sensor ? .25 : 1) + 360) % 360; pide(); };
  const oye = () => {
    const f = e => { let r = e.webkitCompassHeading; if (r == null && e.absolute && e.alpha != null) r = 360 - e.alpha; if (r == null) return; if (!sensor) { sensor = true; rumbo = r; $('#m-nota').textContent = AT.t('mirador_nota'); } gira(r + (screen.orientation?.angle || 0)); };
    for (const t of ['deviceorientationabsolute', 'deviceorientation']) { addEventListener(t, f); quita.push(() => removeEventListener(t, f)); }
  };
  AT.Mirador = {
    async abrir() {
      const o = AT.app.origen(), d = $('#lookout'), t = AT.t; L = U.cerca(AT.app.datos.lugares, o, 40, l => !l.osm && U.dist(o, l) > 25).map(({ l, m }) => ({ l, m, r: U.rumbo(o, l) })); rumbo = L[0]?.r ?? 180; sensor = false;
      const permiso = typeof DeviceOrientationEvent !== 'undefined' && DeviceOrientationEvent.requestPermission;
      d.innerHTML = `<video playsinline muted hidden></video><div class="sombra"></div><div id="puntos"></div><div class="arriba"><div><h2>${E.esc(t('mirador'))}</h2><p>${E.esc(t(AT.app.cerca() ? 'cerca' : 'cerca_zocalo'))}</p></div><button class="b" data-m="cerrar">${E.i('x')}<span>${E.esc(t('cerrar'))}</span></button></div><div class="abajo"><div id="regla" aria-hidden="true"></div><p id="m-nota">${E.esc(t(permiso ? 'mirador_nota' : 'sin_brujula'))}</p><div class="fila" style="justify-content:center">${permiso ? `<button class="b" data-m="brujula">${E.i('ruta')}${E.esc(t('brujula'))}</button>` : ''}<button class="b" data-m="camara">${E.i('cam')}${E.esc(t('activar_cam'))}</button></div></div>`;
      d.setAttribute('aria-label', t('mirador')); const P = $('#puntos'); for (const x of L) { const b = x.b = document.createElement('button'); b.textContent = U.nombre(x.l, AT.idioma); const s = document.createElement('small'); s.textContent = U.metros(x.m, AT.idioma); b.append(s); b.onclick = () => { this.cerrar(); AT.app.ficha(x.l.id); }; P.append(b); }
      d.showModal(); if (!permiso) oye(); pide(); navigator.wakeLock?.request('screen').then(b => bloqueo = b).catch(() => { });
      let x0 = null; d.onpointerdown = e => { if (!e.target.closest('.b')) x0 = e.clientX; }; d.onpointermove = e => { if (x0 != null && !sensor) { gira(rumbo - (e.clientX - x0) / d.clientWidth * ANG); x0 = e.clientX; } }; d.onpointerup = d.onpointercancel = () => x0 = null;
      d.onkeydown = e => { if (e.key === 'ArrowLeft') gira(rumbo - 12); if (e.key === 'ArrowRight') gira(rumbo + 12); }; d.oncancel = e => { e.preventDefault(); this.cerrar(); }; onresize = pide;
      d.onclick = async e => {
        const q = e.target.closest('[data-m]')?.dataset.m; if (q === 'cerrar') this.cerrar();
        if (q === 'brujula') { try { if (await DeviceOrientationEvent.requestPermission() === 'granted') { oye(); e.target.closest('button').remove(); } } catch { } }
        if (q === 'camara') { try { video = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } }); const v = d.querySelector('video'); v.srcObject = video; v.hidden = false; await v.play(); e.target.closest('button').remove(); } catch { E.aviso(t('cam_no')); $('#m-nota').textContent = t('cam_no'); } }
      };
    },
    cerrar() { video?.getTracks().forEach(t => t.stop()); video = null; quita.forEach(f => f()); quita = []; bloqueo?.release?.().catch(() => { }); bloqueo = null; onresize = null; $('#lookout').close(); $('#lookout').innerHTML = ''; },
    rumbo: () => rumbo,
  };
})();
