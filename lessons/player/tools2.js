/* Awsaj lesson player: more interactive maths tools (tools2.js), loaded by tools.js (before player.js).
   Adds to window.LESSON_TOOLS_EXTRA = { key: [buttonLabel, fn(cfg)] } and uses the helpers tools.js exports (window.AwsajTools).
   Early number: fingers, dice, dots / dotcards (dot cards, flash), numcards, objects (picture counters), compare.
   Shape, space, pattern: patternblocks (pattern blocks and tangram), position, patternmaker.
   Measure: ruler, unitmeasure (non-standard units, compare length / height), scale (balance or dial), jug,
   angle and protractor, decimalgrid, lineplot, ruletable, convert.
   Position and direction: turns (quarter / half / three-quarter / full turns), gridmap (moves on a grid, coordinates).
   Every tool opens already set up from the problem's cfg (lessons/_kit/TOOLS_SPEC.md); with no cfg it opens with defaults.
   Big, clear SVG (900 wide, scales with the panel), touch and mouse (pointer events), "?" readouts tap to show. */
(function () {
  'use strict';
  if (window.AwsajTools2) return;
  const A = window.AwsajTools;
  if (!A || !A.frame) return;
  window.AwsajTools2 = true;
  const { open, num, frame, btn, fields, fld, svgXY, svgOpen, esc, T, R, fitSize, INK, GREEN, ORANGE } = A;
  // the stylesheet sits next to this file
  (function css() {
    const me = document.currentScript && document.currentScript.src;
    if (!me || document.querySelector('link[href*="tools2.css"]')) return;
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.replace(/tools2\.js(\?.*)?$/, 'tools2.css');
    (document.head || document.documentElement).appendChild(l);
  })();

  const fin = v => typeof v === 'number' && isFinite(v);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const int = (v, d) => { const n = num(v); return fin(n) ? Math.round(n) : d; };
  const has = (o, k) => o && o[k] != null && o[k] !== '';
  const grade = () => String((window.LESSON || {}).grade || '').toUpperCase();
  const early = () => /^(PK|K)/.test(grade());
  const COL = { red: '#e5484d', blue: '#3b7dd8', yellow: '#f5c518', green: '#2fb36b', orange: '#f28c28', purple: '#9b59b6', pink: '#ec7fb0', brown: '#9c6b3f' };
  const COLS = ['red', 'blue', 'yellow', 'green', 'orange', 'purple'];
  const colOf = c => COL[c] || (typeof c === 'string' && /^#/.test(c) ? c : COL.red);
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  // a readout box: plain, or a "?" that the teacher taps to show (st.rev[key])
  const shown = (st, k) => !!(st.all || (st.rev && st.rev[k]));
  const hq = (st, key, value) => { const on = shown(st, key); return `<span class="tk-hq${on ? ' on' : ''}" data-q="${key}">${esc(on ? value : '?')}</span>`; };
  function tapOut(el, st, redraw) {
    el.addEventListener('click', e => { const s = e.target.closest && e.target.closest('[data-q]'); if (!s) return; const k = s.getAttribute('data-q'); st.rev[k] = !st.rev[k]; redraw(); });
  }
  // pointer helper on an SVG view: start(p, e) returns a drag object (or null); move(d, p); end(d, moved, p). A short press is a tap.
  function pointer(view, h) {
    let d = null, p0 = null, moved = false;
    const xy = e => svgXY(view.querySelector('svg'), e);
    view.addEventListener('pointerdown', e => {
      if (e.button > 0) return;
      const p = xy(e); d = h.start(p, e); if (!d) return;
      p0 = [e.clientX, e.clientY]; moved = false;
      try { view.setPointerCapture(e.pointerId); } catch (x) { }
      e.preventDefault();
    });
    view.addEventListener('pointermove', e => {
      if (!d) return;
      if (!moved && Math.hypot(e.clientX - p0[0], e.clientY - p0[1]) < 6) return;
      moved = true; h.move && h.move(d, xy(e), e);
    });
    const up = e => { if (!d) return; const x = d; d = null; h.end && h.end(x, moved, xy(e), e); };
    view.addEventListener('pointerup', up);
    view.addEventListener('pointercancel', up);
  }
  // the ratio between screen pixels and the element's own pixels (panel zoom, docked scale)
  const ratio = el => { const r = el.getBoundingClientRect(); return (r.width / (el.offsetWidth || 1)) || 1; };
  // a fraction (or mixed number) drawn stacked: whole, then numerator over denominator
  function fracSVG(cx, cy, v, den, size = 26, fill = INK) {
    const n = Math.round(v * den), w = Math.floor(n / den), r = n - w * den;
    if (!r) return T(cx, cy, String(w), size, fill);
    const g = gcd(r, den), a = r / g, b = den / g, fs = size * 0.78, fw = Math.max(String(a).length, String(b).length) * fs * 0.62 + 6;
    const wx = w ? cx - fw / 2 - 4 : cx, fx = w ? cx + size * 0.32 : cx;
    return (w ? T(wx - size * 0.1, cy, String(w), size, fill) : '') +
      T(fx, cy - fs * 0.62, String(a), fs, fill) + `<line x1="${fx - fw / 2}" y1="${cy}" x2="${fx + fw / 2}" y2="${cy}" stroke="${fill}" stroke-width="2.5"/>` + T(fx, cy + fs * 0.62, String(b), fs, fill);
  }
  const fracTxt = (v, den) => {
    const n = Math.round(v * den), w = Math.floor(n / den), r = n - w * den;
    if (!r) return String(w);
    const g = gcd(r, den); return (w ? w + ' ' : '') + (r / g) + '/' + (den / g);
  };
  const say = (n, one, many) => n + ' ' + (n === 1 ? one : many);

  /* ================= 1. Fingers: 0 to 10 on two hands ================= */
  // fingers count left to right across the screen: left hand little finger ... thumb, then right hand thumb ... little finger
  function fingers(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ n: 3 }, cfg, { rev: {} });
    let up = [], hideN = !!st.hide, covered = false, timer = null;
    const setN = n => { n = clamp(int(n, 0), 0, 10); up = Array.from({ length: 10 }, (_, i) => i < n); };
    const SKIN = '#f2c9a0', SKIN2 = '#e0a979';
    // one hand: fingers listed left to right; mirror = right hand (thumb on its left)
    function hand(ox, mirror, ups, base) {
      // finger x centers, heights, widths (left hand: little, ring, middle, index; thumb at the right side)
      const F = [[28, 104, 38], [74, 132, 42], [122, 146, 42], [170, 132, 42]];
      let g = '';
      const px = x => mirror ? ox + 300 - x : ox + x;
      const order = mirror ? [4, 3, 2, 1, 0] : [0, 1, 2, 3, 4];   // finger index (0 little .. 3 index, 4 thumb) for each count position
      // palm
      g += `<rect x="${px(mirror ? 206 : 6)}" y="230" width="200" height="190" rx="54" fill="${SKIN}" stroke="${INK}" stroke-width="3"/>`;
      order.forEach((fi, pos) => {
        const on = ups[pos], k = base + pos;
        if (fi < 4) {
          const [cx, h, w] = F[fi], x = px(cx + 6) - w / 2, H = on ? h : 34, y = 250 - H;
          g += `<g class="tk-finger" data-f="${k}"><rect x="${x - 8}" y="${y - 10}" width="${w + 16}" height="${H + 40}" fill="transparent"/>` +
            `<rect x="${x}" y="${y}" width="${w}" height="${H + 30}" rx="${w / 2}" fill="${on ? SKIN : SKIN2}" stroke="${INK}" stroke-width="3"/>` +
            (on ? `<path d="M${x + 9} ${y + 22} q${w / 2 - 9} -10 ${w - 18} 0" fill="none" stroke="#c98d5c" stroke-width="2.5"/>` : '') + '</g>';
        } else {
          // thumb: out to the side when up, folded across the palm when down
          if (on) {
            const tr = `rotate(${mirror ? 38 : -38} ${px(196)} 330)`, bx = mirror ? ox + 300 - 214 - 56 : ox + 204;
            g += `<g class="tk-finger" data-f="${k}" transform="${tr}"><rect x="${bx - 6}" y="250" width="66" height="110" fill="transparent"/>` +
              `<rect x="${bx}" y="250" width="50" height="104" rx="25" fill="${SKIN}" stroke="${INK}" stroke-width="3"/></g>`;
          } else {
            const bx = mirror ? ox + 100 : ox + 80;
            g += `<g class="tk-finger" data-f="${k}"><rect x="${bx}" y="292" width="120" height="48" rx="24" fill="${SKIN2}" stroke="${INK}" stroke-width="3"/></g>`;
          }
        }
      });
      return g;
    }
    function draw() {
      const n = up.filter(Boolean).length;
      let g = hand(40, false, up.slice(0, 5), 0) + hand(500, true, up.slice(5), 5);
      if (covered) g += `<g class="tk-cover"><rect x="20" y="20" width="800" height="420" rx="24" fill="#3d5a80"/>${T(420, 230, 'How many fingers?', 46, '#fff')}</g>`;
      f.view.innerHTML = svgOpen(840, 450) + g + '</svg>';
      f.out.innerHTML = hideN ? `<span>Fingers up: ${hq(st, 'n', n)}</span>` : `<span class="tk-big">${n}</span><span>${n === 1 ? 'finger' : 'fingers'}</span>` +
        (n > 5 ? `<span class="tk-small">5 and ${n - 5}</span>` : '');
    }
    f.view.addEventListener('click', e => {
      if (covered) { covered = false; draw(); return; }
      const g = e.target.closest && e.target.closest('[data-f]'); if (!g) return;
      const k = +g.getAttribute('data-f'), n = up.filter(Boolean).length;
      // tap: show that many (tap the last raised finger to put it down)
      setN(up[k] && k === n - 1 ? k : k + 1); st.rev = {}; draw();
    });
    tapOut(f.out, st, draw);
    btn(f.btns, '− 1', () => { setN(up.filter(Boolean).length - 1); st.rev = {}; draw(); });
    btn(f.btns, '+ 1', () => { setN(up.filter(Boolean).length + 1); st.rev = {}; draw(); });
    btn(f.btns, '0', () => { setN(0); draw(); });
    btn(f.btns, '5', () => { setN(5); draw(); });
    btn(f.btns, '10', () => { setN(10); draw(); });
    const hb = btn(f.btns, hideN ? 'Show number' : 'Hide number', () => { hideN = !hideN; st.rev = {}; hb.textContent = hideN ? 'Show number' : 'Hide number'; draw(); });
    btn(f.btns, '⚡ Flash', () => { covered = false; clearTimeout(timer); draw(); timer = setTimeout(() => { covered = true; draw(); }, clamp(num(st.flash) || 2, 0.5, 10) * 1000); });
    fields(f.row, [fld(st, 'n', 'Fingers (0 to 10)'), fld(st, 'flash', 'Flash seconds')], () => { setN(st.n); draw(); });
    setN(st.n); draw(); if (fresh) f.set.open = false;
  }

  /* ================= 2. Dice ================= */
  const PIPS = { 1: [[1, 1]], 2: [[0, 0], [2, 2]], 3: [[0, 0], [1, 1], [2, 2]], 4: [[0, 0], [2, 0], [0, 2], [2, 2]], 5: [[0, 0], [2, 0], [1, 1], [0, 2], [2, 2]],
    6: [[0, 0], [0, 1], [0, 2], [2, 0], [2, 1], [2, 2]] };
  function dieSVG(x, y, s, v, k, numerals, fill = '#fff', pip = INK) {
    let g = `<g class="tk-die" data-d="${k}"><rect x="${x}" y="${y}" width="${s}" height="${s}" rx="${s * 0.16}" fill="${fill}" stroke="${INK}" stroke-width="4"/>`;
    if (numerals || v > 6 || v < 1) g += T(x + s / 2, y + s / 2, String(v), s * 0.55, pip);
    else PIPS[v].forEach(([c, r]) => { g += `<circle cx="${x + s * (0.24 + c * 0.26)}" cy="${y + s * (0.24 + r * 0.26)}" r="${s * 0.095}" fill="${pip}"/>`; });
    return g + '</g>';
  }
  function dice(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ n: early() ? 1 : 2, sides: 6 }, cfg, { rev: {} });
    let vals = [], rolling = null, dbl = !!st.doubles, numerals = !!st.numerals;
    const N = () => clamp(int(st.n, 1), 1, 2), S = () => [6, 9, 10, 12].includes(int(st.sides, 6)) ? int(st.sides, 6) : 6;
    const rnd = () => S() === 10 ? Math.floor(Math.random() * 10) : 1 + Math.floor(Math.random() * S());
    const setup = () => { const v = Array.isArray(st.values) ? st.values.map(x => int(x, 1)) : []; vals = [0, 1].map(i => fin(v[i]) ? v[i] : (st.value != null && i === 0 ? int(st.value, 1) : rnd())); if (dbl) vals[1] = vals[0]; };
    function draw() {
      const n = N(), s = 220, gap = 80, W = 840, x0 = (W - (n * s + (n - 1) * gap)) / 2;
      let g = '';
      for (let i = 0; i < n; i++) g += dieSVG(x0 + i * (s + gap), 20, s, vals[i], i, numerals || S() > 6, i ? '#eaf2fd' : '#fff');
      if (n === 2) g += T(W / 2, 130, '+', 60);
      f.view.innerHTML = svgOpen(W, 260) + g + '</svg>';
      const tot = n === 2 ? vals[0] + vals[1] : vals[0];
      f.out.innerHTML = rolling ? '<span>Rolling…</span>' : n === 2 ? `<span>${vals[0]} + ${vals[1]} = ${hq(st, 't', tot)}</span>` + (vals[0] === vals[1] ? '<span class="tk-tag">Double!</span>' : '') : `<span>The dice shows ${hq(st, 't', tot)}</span>`;
    }
    function roll() {
      if (rolling) return; let k = 0; st.rev = {};
      rolling = setInterval(() => {
        vals = [rnd(), rnd()]; if (dbl) vals[1] = vals[0]; draw();
        f.view.querySelectorAll('.tk-die').forEach((d, i) => d.setAttribute('transform', `rotate(${(k % 2 ? 6 : -6) * (i ? -1 : 1)} ${210 + i * 300} 130)`));
        if (++k > 9) { clearInterval(rolling); rolling = null; draw(); }
      }, 70);
    }
    f.view.addEventListener('click', e => {
      const d = e.target.closest && e.target.closest('[data-d]'); if (!d || rolling) return;
      const i = +d.getAttribute('data-d'), lo = S() === 10 ? 0 : 1;
      vals[i] = vals[i] >= S() - (lo ? 0 : 1) ? lo : vals[i] + 1; if (dbl) vals[1 - i] = vals[i]; st.rev = {}; draw();
    });
    tapOut(f.out, st, draw);
    btn(f.btns, '🎲 Roll', roll, 'tk-main');
    const nb = btn(f.btns, N() === 1 ? '2 dice' : '1 dice', () => { st.n = N() === 1 ? 2 : 1; nb.textContent = N() === 1 ? '2 dice' : '1 dice'; st.rev = {}; draw(); });
    const db = btn(f.btns, dbl ? 'Doubles: on' : 'Doubles: off', () => { dbl = !dbl; if (dbl) { st.n = 2; vals[1] = vals[0]; nb.textContent = '1 dice'; } db.textContent = dbl ? 'Doubles: on' : 'Doubles: off'; draw(); });
    const pb = btn(f.btns, numerals ? 'Dots' : 'Numbers', () => { numerals = !numerals; pb.textContent = numerals ? 'Dots' : 'Numbers'; draw(); });
    fields(f.row, [fld(st, 'n', 'Dice (1 or 2)'), fld(st, 'values', 'Show (e.g. 3, 4)', 'list'), fld(st, 'sides', 'Sides (6, 9, 10, 12)', 'sel', [[6, '1 to 6'], [9, '1 to 9'], [10, '0 to 9'], [12, '1 to 12']])], () => { setup(); draw(); });
    setup(); draw();
  }

  /* ================= 3. Dot cards (subitising): dice, line, five / ten frame, scattered, two colors, flash ================= */
  const LAYOUTS = [['dice', 'Dice'], ['line', 'Line'], ['frame', 'Ten frame'], ['scatter', 'Scattered'], ['domino', 'Domino']];
  function dotPos(n, layout, seed) {
    const P = [];
    if (n <= 0) return P;
    if (layout === 'line') { const s = Math.min(80, 600 / n); for (let i = 0; i < n; i++) P.push([300 - (n - 1) * s / 2 + i * s, 180]); return P; }
    if (layout === 'frame') {
      const two = n > 5, cols = 5, s = 92;
      for (let i = 0; i < n; i++) P.push([300 - 2 * s + (i % cols) * s, (two ? 134 : 180) + Math.floor(i / cols) * s]);
      return P;
    }
    if (layout === 'scatter') {
      let r = seed || 7; const rnd = () => { r = (r * 9301 + 49297) % 233280; return r / 233280; };
      for (let i = 0; i < n; i++) {
        let best = null, bd = -1;
        for (let t = 0; t < 40; t++) { const p = [80 + rnd() * 440, 70 + rnd() * 220]; const d = Math.min(...P.map(q => Math.hypot(q[0] - p[0], q[1] - p[1])), 999); if (d > bd) { bd = d; best = p; } if (d > 95) break; }
        P.push(best);
      }
      return P;
    }
    // dice patterns; 7 to 10: two dice patterns side by side (5 and the rest)
    const die = (cx, cy, k, s) => (PIPS[k] || []).map(([c, r]) => [cx + (c - 1) * s, cy + (r - 1) * s]);
    if (layout === 'domino' || n > 6) {
      const a = layout === 'domino' ? Math.ceil(n / 2) : 5, bb = n - a;
      return die(160, 180, Math.min(a, 6), 78).concat(die(440, 180, Math.min(bb, 6), 78));
    }
    return die(300, 180, n, 96);
  }
  function dotcards(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ n: 3, layout: 'dice' }, cfg, { rev: {} });
    let covered = false, timer = null, seed = 7, two = Array.isArray(st.parts);
    const N = () => clamp(int(st.n, 3), 0, 10);
    const parts = () => { const p = Array.isArray(st.parts) ? st.parts.map(x => int(x, 0)) : []; const n = N(); return p.length >= 2 ? [clamp(p[0], 0, n), n - clamp(p[0], 0, n)] : [Math.ceil(n / 2), Math.floor(n / 2)]; };
    function draw() {
      const n = N(), lay = st.layout === 'domino' && n > 12 ? 'dice' : st.layout, P = dotPos(n, lay, seed), pa = parts();
      let g = `<rect x="6" y="6" width="588" height="348" rx="26" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
      if (lay === 'frame') {
        const rows = n > 5 ? 2 : 1, y0 = rows === 2 ? 88 : 134;
        for (let r = 0; r < rows; r++) for (let c = 0; c < 5; c++) g += `<rect x="${300 - 2.5 * 92 + c * 92}" y="${y0 + r * 92}" width="92" height="92" fill="none" stroke="${INK}" stroke-width="3"/>`;
      }
      if (lay === 'domino' || (lay === 'dice' && n > 6)) g += `<line x1="300" y1="40" x2="300" y2="320" stroke="${INK}" stroke-width="3"/>`;
      P.forEach((p, i) => { const second = two && i >= pa[0]; g += `<circle cx="${p[0]}" cy="${p[1]}" r="32" fill="${second ? COL.blue : COL.red}" stroke="${INK}" stroke-width="3"/>`; });
      if (covered) g += `<rect x="6" y="6" width="588" height="348" rx="26" fill="#3d5a80"/>${T(300, 180, 'How many?', 54, '#fff')}`;
      f.view.innerHTML = svgOpen(600, 360) + g + '</svg>';
      f.out.innerHTML = `<span>How many dots? ${hq(st, 'n', n)}</span>` + (two && n ? `<span class="tk-small">Red and blue: ${hq(st, 'p', pa[0] + ' and ' + pa[1])}</span>` : '');
    }
    tapOut(f.out, st, draw);
    f.view.addEventListener('click', () => { if (covered) { covered = false; clearTimeout(timer); draw(); } });
    const nums = document.createElement('div'); nums.className = 'tk-numrow';
    for (let i = 0; i <= 10; i++) btn(nums, String(i), () => { st.n = i; st.rev = {}; covered = false; seed++; draw(); });
    f.btns.parentNode.insertBefore(nums, f.btns);
    const lay = document.createElement('select'); lay.className = 'tk-sel';
    LAYOUTS.forEach(([v, t]) => { const o = document.createElement('option'); o.value = v; o.textContent = t; lay.appendChild(o); });
    lay.value = LAYOUTS.some(l => l[0] === st.layout) ? st.layout : 'dice'; st.layout = lay.value;
    lay.onchange = () => { st.layout = lay.value; seed++; draw(); }; f.btns.appendChild(lay);
    btn(f.btns, '⚡ Flash', () => { covered = false; st.rev = {}; clearTimeout(timer); draw(); timer = setTimeout(() => { covered = true; draw(); }, clamp(num(st.flash) || 1.5, 0.3, 10) * 1000); }, 'tk-main');
    btn(f.btns, 'Show', () => { covered = false; clearTimeout(timer); draw(); });
    const tb = btn(f.btns, two ? 'One color' : 'Two colors', () => { two = !two; tb.textContent = two ? 'One color' : 'Two colors'; draw(); });
    btn(f.btns, 'Mix up', () => { seed++; if (st.layout !== 'scatter') { st.layout = 'scatter'; lay.value = 'scatter'; } draw(); });
    fields(f.row, [fld(st, 'n', 'Dots (0 to 10)'), fld(st, 'parts', 'Two colors (e.g. 3, 2)', 'list'), fld(st, 'flash', 'Flash seconds')], () => { two = Array.isArray(st.parts) && st.parts.length > 1 || two; tb.textContent = two ? 'One color' : 'Two colors'; draw(); });
    draw();
  }
  // "dots": dot cards when the problem gives a number (or in a PK lesson); otherwise the dot paper background, as before
  function dots(cfg) {
    const c = cfg && typeof cfg === 'object' && typeof cfg.k === 'string' ? cfg : null;
    if ((c && has(c, 'n')) || /^PK/.test(grade())) return open('p-dotcards', 'Dot cards: how many?', c || {}, dotcards, 120, 70);
    const p = document.getElementById('paper'); if (p) p.className = p.className === 'dots' ? '' : 'dots';
  }

  /* ================= 4. Number cards: drag into order, tap to turn over ================= */
  function numcards(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ from: 1, to: 5 }, cfg, { rev: {} });
    const mat = document.createElement('div'); mat.className = 'tk-mat tk-cards'; f.view.appendChild(mat);
    let cards = [];
    function setup(order) {
      let a = int(st.from, 1), z = int(st.to, 5); if (z < a) [a, z] = [z, a]; z = Math.min(z, a + 19);
      const vals = []; for (let v = a; v <= z; v++) vals.push(v);
      if (order === 'shuffle' || (order == null && st.order === 'shuffle')) for (let i = vals.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [vals[i], vals[j]] = [vals[j], vals[i]]; }
      const hide = (Array.isArray(st.hide) ? st.hide : []).map(x => int(x, NaN));
      const n = vals.length, per = Math.min(n, 10), w = Math.min(120, Math.floor(860 / per) - 10), h = Math.round(w * 1.35);
      mat.style.height = (Math.ceil(n / per) * (h + 24) + 40) + 'px';
      cards = vals.map((v, i) => ({ v, x: 20 + (i % per) * (w + 10) + (860 - per * (w + 10)) / 2, y: 20 + Math.floor(i / per) * (h + 24), w, h, down: hide.includes(v) }));
      draw();
    }
    function draw() {
      mat.innerHTML = '';
      cards.forEach((c, i) => {
        const d = document.createElement('div'); d.className = 'tk-card' + (c.down ? ' down' : '');
        d.style.cssText = `left:${c.x}px;top:${c.y}px;width:${c.w}px;height:${c.h}px;font-size:${Math.round(c.w * 0.55)}px`;
        d.textContent = c.down ? '' : String(c.v); d.dataset.i = i; mat.appendChild(d);
      });
    }
    let drag = null;
    mat.addEventListener('pointerdown', e => {
      const d = e.target.closest('.tk-card'); if (!d) return;
      const c = cards[+d.dataset.i], r = ratio(mat);
      drag = { c, d, sx: e.clientX, sy: e.clientY, ox: c.x, oy: c.y, r, moved: false };
      d.style.zIndex = 5; mat.appendChild(d); d.setPointerCapture(e.pointerId); e.preventDefault();
    });
    mat.addEventListener('pointermove', e => {
      if (!drag) return; const dx = (e.clientX - drag.sx) / drag.r, dy = (e.clientY - drag.sy) / drag.r;
      if (Math.hypot(dx, dy) > 5) drag.moved = true;
      drag.c.x = clamp(drag.ox + dx, 0, mat.offsetWidth - drag.c.w); drag.c.y = clamp(drag.oy + dy, 0, mat.offsetHeight - drag.c.h);
      drag.d.style.left = drag.c.x + 'px'; drag.d.style.top = drag.c.y + 'px';
    });
    const end = () => { if (!drag) return; const c = drag.c; if (!drag.moved) c.down = !c.down; cards.splice(cards.indexOf(c), 1); cards.push(c); drag = null; draw(); };
    mat.addEventListener('pointerup', end); mat.addEventListener('pointercancel', end);
    btn(f.btns, '🔀 Mix up', () => setup('shuffle'), 'tk-main');
    btn(f.btns, 'In order', () => setup('order'));
    btn(f.btns, 'All face down', () => { cards.forEach(c => c.down = true); draw(); });
    btn(f.btns, 'All face up', () => { cards.forEach(c => c.down = false); draw(); });
    fields(f.row, [fld(st, 'from', 'From'), fld(st, 'to', 'To'), fld(st, 'hide', 'Face down', 'list')], () => setup());
    setup();
  }

  /* ================= 5. Picture counters (objects): tap to add, drag, sort into hoops ================= */
  const ICON = {
    apple: c => `<path d="M50 30c-8-8-34-10-36 20 0 26 18 44 36 38 18 6 36-12 36-38-2-30-28-28-36-20z" fill="${c}" stroke="${INK}" stroke-width="4"/><path d="M50 30c0-10 4-18 10-22" fill="none" stroke="${INK}" stroke-width="4"/><path d="M54 18c10-8 22-6 26 0-8 8-20 8-26 0z" fill="#2fb36b" stroke="${INK}" stroke-width="3"/>`,
    ball: c => `<circle cx="50" cy="52" r="40" fill="${c}" stroke="${INK}" stroke-width="4"/><path d="M14 40q36 18 72 0M14 64q36 -18 72 0" fill="none" stroke="#fff" stroke-width="5"/>`,
    car: c => `<path d="M8 66v-16l14-4 12-18h34l14 18 10 4v16z" fill="${c}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><path d="M38 34h12v14h-22zM56 34h10l9 14h-19z" fill="#dff1ff" stroke="${INK}" stroke-width="3"/><circle cx="28" cy="68" r="11" fill="#333" stroke="${INK}" stroke-width="3"/><circle cx="74" cy="68" r="11" fill="#333" stroke="${INK}" stroke-width="3"/>`,
    teddy: c => `<circle cx="28" cy="20" r="11" fill="${c}" stroke="${INK}" stroke-width="3"/><circle cx="72" cy="20" r="11" fill="${c}" stroke="${INK}" stroke-width="3"/><ellipse cx="50" cy="72" rx="30" ry="24" fill="${c}" stroke="${INK}" stroke-width="3"/><circle cx="50" cy="34" r="24" fill="${c}" stroke="${INK}" stroke-width="3"/><circle cx="42" cy="30" r="3.5" fill="${INK}"/><circle cx="58" cy="30" r="3.5" fill="${INK}"/><ellipse cx="50" cy="42" rx="8" ry="6" fill="#f3dcc0" stroke="${INK}" stroke-width="2"/>`,
    star: c => `<path d="M50 6l12 28 30 3-23 20 7 30-26-16-26 16 7-30-23-20 30-3z" fill="${c}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`,
    flower: c => `<path d="M50 56v40" stroke="#2fb36b" stroke-width="6"/>${[0, 72, 144, 216, 288].map(a => `<circle cx="${50 + 20 * Math.cos(a * Math.PI / 180)}" cy="${38 + 20 * Math.sin(a * Math.PI / 180)}" r="15" fill="${c}" stroke="${INK}" stroke-width="3"/>`).join('')}<circle cx="50" cy="38" r="11" fill="#f5c518" stroke="${INK}" stroke-width="3"/>`,
    fish: c => `<path d="M10 50q30-34 66 0q-36 34-66 0z" fill="${c}" stroke="${INK}" stroke-width="4"/><path d="M74 50l18-16v32z" fill="${c}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><circle cx="28" cy="46" r="4" fill="${INK}"/>`,
    cup: c => `<path d="M18 22h56l-7 66h-42z" fill="${c}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><path d="M73 34c18 0 18 30 -3 30" fill="none" stroke="${INK}" stroke-width="6"/>`,
    spoon: c => `<ellipse cx="50" cy="26" rx="16" ry="22" fill="${c}" stroke="${INK}" stroke-width="4"/><rect x="45" y="46" width="10" height="48" rx="5" fill="${c}" stroke="${INK}" stroke-width="4"/>`,
    cube: c => `<path d="M14 30l36-18 36 18v40l-36 18-36-18z" fill="${c}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><path d="M14 30l36 18 36-18M50 48v40" fill="none" stroke="${INK}" stroke-width="3"/><path d="M50 48l36-18v40l-36 18z" fill="rgba(0,0,0,.15)"/>`,
    sock: c => `<path d="M30 8h30v46l20 20c8 10-2 24-14 18l-30-20c-6-4-6-10-6-16z" fill="${c}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><rect x="28" y="8" width="34" height="12" fill="#fff" stroke="${INK}" stroke-width="3"/>`,
    leaf: c => `<path d="M14 86C10 40 40 12 88 12c2 48-28 78-74 74z" fill="${c === COL.red ? '#2fb36b' : c}" stroke="${INK}" stroke-width="4"/><path d="M14 86L70 30" stroke="${INK}" stroke-width="3"/>`,
  };
  const KIND_COL = { apple: 'red', ball: 'blue', car: 'red', teddy: 'brown', star: 'yellow', flower: 'pink', fish: 'orange', cup: 'blue', spoon: 'green', cube: 'red', sock: 'purple', leaf: 'green' };
  const iconSVG = (k, c, s) => `<svg viewBox="0 0 100 100" width="${s}" height="${s}">${(ICON[k] || ICON.ball)(colOf(c))}</svg>`;
  function objects(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({}, cfg, { rev: {} });
    const pal = document.createElement('div'); pal.className = 'tk-pal'; f.view.appendChild(pal);
    const mat = document.createElement('div'); mat.className = 'tk-mat tk-objmat'; f.view.appendChild(mat);
    let items = [], kind = ICON[st.kind] ? st.kind : 'apple', color = st.color || null, big = true, hoops = !!st.hoops, sel = null;
    const SZ = () => big ? 92 : 58;
    function place(k, c, s) {
      const n = items.length, per = 8, x = 20 + (n % per) * 106, y = 20 + Math.floor(n / per) * 106;
      items.push({ k, c, s, x: x % 840, y: Math.min(y, 300) });
    }
    function setup() {
      items = []; sel = null;
      // no items given: a small mixed set to sort, count or compare (Clear empties the mat)
      const list = Array.isArray(st.items) ? st.items : (has(st, 'n') ? [{ kind: st.kind || kind, n: st.n, color: st.color, size: st.size }] :
        [{ kind: 'apple', n: 2 }, { kind: 'ball', n: 2, color: 'blue' }, { kind: 'teddy', n: 1 }, { kind: 'ball', n: 1, color: 'yellow', size: 'small' }, { kind: 'apple', n: 1, size: 'small' }]);
      list.forEach(it => { for (let i = 0; i < clamp(int(it.n, 1), 0, 30); i++) place(ICON[it.kind] ? it.kind : kind, it.color || KIND_COL[it.kind] || 'red', it.size === 'small' ? 58 : 92); });
      draw();
    }
    function palette() {
      pal.innerHTML = Object.keys(ICON).map(k => `<button type="button" class="tk-pi${k === kind ? ' on' : ''}" data-k="${k}" title="${k}">${iconSVG(k, color || KIND_COL[k], 44)}</button>`).join('') +
        '<span class="tk-psep"></span>' + COLS.concat(['brown', 'pink']).map(c => `<button type="button" class="tk-sw${c === color ? ' on' : ''}" data-c="${c}" style="background:${COL[c]}" title="${c}"></button>`).join('');
    }
    function draw() {
      mat.innerHTML = hoops ? '<div class="tk-hoop" style="left:40px"></div><div class="tk-hoop" style="left:470px;border-color:#3b7dd8"></div>' : '';
      items.forEach((it, i) => {
        const d = document.createElement('div'); d.className = 'tk-obj' + (i === sel ? ' sel' : ''); d.dataset.i = i;
        d.style.cssText = `left:${it.x}px;top:${it.y}px;width:${it.s}px;height:${it.s}px`; d.innerHTML = iconSVG(it.k, it.c, it.s); mat.appendChild(d);
      });
      const n = items.length;
      let out = `<span>How many? ${hq(st, 'n', n)}</span>`;
      if (hoops) {
        const inH = cx => items.filter(it => Math.hypot(it.x + it.s / 2 - cx, it.y + it.s / 2 - 200) < 180).length;
        out += `<span class="tk-small">Red hoop ${hq(st, 'h1', inH(220))}</span><span class="tk-small">Blue hoop ${hq(st, 'h2', inH(650))}</span>`;
      }
      f.out.innerHTML = out;
    }
    pal.addEventListener('click', e => {
      const k = e.target.closest('[data-k]'), c = e.target.closest('[data-c]');
      if (k) { kind = k.dataset.k; if (items.length < 40) place(kind, color || KIND_COL[kind], SZ()); palette(); draw(); }
      if (c) { color = c.dataset.c; if (sel != null && items[sel]) items[sel].c = color; palette(); draw(); }
    });
    let drag = null;
    mat.addEventListener('pointerdown', e => {
      const d = e.target.closest('.tk-obj'); if (!d) { sel = null; draw(); return; }
      const it = items[+d.dataset.i]; drag = { it, d, sx: e.clientX, sy: e.clientY, ox: it.x, oy: it.y, r: ratio(mat), moved: false };
      d.setPointerCapture(e.pointerId); e.preventDefault();
    });
    mat.addEventListener('pointermove', e => {
      if (!drag) return; const dx = (e.clientX - drag.sx) / drag.r, dy = (e.clientY - drag.sy) / drag.r;
      if (Math.hypot(dx, dy) > 5) drag.moved = true;
      drag.it.x = clamp(drag.ox + dx, -10, mat.offsetWidth - drag.it.s + 10); drag.it.y = clamp(drag.oy + dy, -10, mat.offsetHeight - drag.it.s + 10);
      drag.d.style.left = drag.it.x + 'px'; drag.d.style.top = drag.it.y + 'px';
    });
    const end = () => { if (!drag) return; const i = items.indexOf(drag.it); if (!drag.moved) sel = sel === i ? null : i; else { items.splice(i, 1); items.push(drag.it); sel = items.length - 1; } drag = null; draw(); };
    mat.addEventListener('pointerup', end); mat.addEventListener('pointercancel', end);
    tapOut(f.out, st, draw);
    const bb = btn(f.btns, 'New ones: big', () => { big = !big; bb.textContent = 'New ones: ' + (big ? 'big' : 'small'); });
    btn(f.btns, 'Bigger / smaller', () => { if (sel != null && items[sel]) { items[sel].s = items[sel].s > 70 ? 58 : 92; draw(); } });
    btn(f.btns, 'Remove', () => { if (sel != null) { items.splice(sel, 1); sel = null; } else items.pop(); draw(); });
    const hb = btn(f.btns, hoops ? 'Hoops off' : 'Sorting hoops', () => { hoops = !hoops; hb.textContent = hoops ? 'Hoops off' : 'Sorting hoops'; draw(); });
    btn(f.btns, 'Line up', () => { const l = items.slice(); items = []; l.forEach(it => place(it.k, it.c, it.s)); sel = null; draw(); });
    btn(f.btns, 'Clear', () => { items = []; sel = null; st.rev = {}; draw(); });
    fields(f.row, [fld(st, 'n', 'How many'), fld(st, 'kind', 'Picture', 'sel', Object.keys(ICON).map(k => [k, k])), fld(st, 'color', 'Color', 'sel', [['', 'own color']].concat(COLS.map(c => [c, c])))], () => { kind = st.kind || kind; color = st.color || null; palette(); setup(); });
    palette(); setup();
  }

  /* ================= 6. Compare mat: two numbers (as cube towers), tap the sign ================= */
  function compare(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ a: 7, b: 5 }, cfg, { rev: {} });
    const SIGNS = ['?', '<', '>', '='];
    let sign = 0, towers = st.towers !== false;
    function draw() {
      const a = int(st.a, 0), c = int(st.b, 0), right = a < c ? '<' : a > c ? '>' : '=';
      let g = '';
      const tower = (cx, n, colr) => { let s = ''; const k = Math.min(n, 20), sz = Math.min(26, 260 / Math.max(10, k)); for (let i = 0; i < k; i++) s += `<rect x="${cx - 22}" y="${330 - (i + 1) * sz}" width="44" height="${sz}" fill="${colr}" stroke="${INK}" stroke-width="2"/>`; return s; };
      if (towers) g += tower(180, a, COL.red) + tower(660, c, COL.blue);
      g += T(180, towers ? 380 : 180, String(st.a), 80) + T(660, towers ? 380 : 180, String(st.b), 80);
      const s = SIGNS[sign], ok = s === right;
      g += `<g class="tk-q" data-sign="1"><rect x="360" y="${towers ? 320 : 120}" width="120" height="120" rx="16" fill="#fff" stroke="${s === '?' ? ORANGE : ok ? GREEN : '#c0392b'}" stroke-width="4" ${s === '?' ? 'stroke-dasharray="10 6"' : ''}/>` +
        T(420, towers ? 380 : 180, s, 80, s === '?' ? ORANGE : ok ? GREEN : '#c0392b') + '</g>';
      f.view.innerHTML = svgOpen(840, towers ? 450 : 260) + g + '</svg>';
      f.out.innerHTML = sign ? `<span>${ok ? '✓ ' : ''}${esc(String(st.a))} ${s} ${esc(String(st.b))}</span>` + (ok ? `<span class="tk-small">${s === '<' ? 'is less than' : s === '>' ? 'is greater than' : 'is equal to'}</span>` : '<span class="tk-small">Try again</span>') : '<span class="tk-small">Tap the box to choose &lt;, &gt; or =</span>';
    }
    f.view.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-sign]')) { sign = (sign + 1) % 4; draw(); } });
    const tb = btn(f.btns, towers ? 'Hide towers' : 'Show towers', () => { towers = !towers; tb.textContent = towers ? 'Hide towers' : 'Show towers'; draw(); });
    btn(f.btns, 'Clear sign', () => { sign = 0; draw(); });
    fields(f.row, [fld(st, 'a', 'Left'), fld(st, 'b', 'Right')], () => { sign = 0; draw(); });
    draw();
  }

  /* ================= 7. Pattern blocks and tangram ================= */
  const S60 = 64;
  const regPoly = (n, s, rot = 0) => { const R0 = s / (2 * Math.sin(Math.PI / n)); return Array.from({ length: n }, (_, i) => { const a = rot + (i * 2 * Math.PI / n); return [R0 * Math.cos(a), R0 * Math.sin(a)]; }); };
  const cent = pts => { const n = pts.length; return pts.map(p => [p[0] - pts.reduce((s, q) => s + q[0], 0) / n, p[1] - pts.reduce((s, q) => s + q[1], 0) / n]); };
  const h3 = Math.sqrt(3) / 2;
  const BLOCKS = {
    hexagon: { fill: '#f5c518', pts: regPoly(6, S60) },
    trapezoid: { fill: '#e5484d', pts: cent([[0, 0], [2 * S60, 0], [1.5 * S60, -h3 * S60], [0.5 * S60, -h3 * S60]]) },
    rhombus: { fill: '#3b7dd8', pts: cent([[0, 0], [S60, 0], [1.5 * S60, -h3 * S60], [0.5 * S60, -h3 * S60]]) },
    triangle: { fill: '#2fb36b', pts: cent([[0, 0], [S60, 0], [0.5 * S60, -h3 * S60]]) },
    square: { fill: '#f28c28', pts: cent([[0, 0], [S60, 0], [S60, -S60], [0, -S60]]) },
    thin: { fill: '#e8d3a8', pts: cent([[0, 0], [S60, 0], [S60 + S60 * Math.cos(Math.PI / 6), -S60 / 2], [S60 * Math.cos(Math.PI / 6), -S60 / 2]]) },
  };
  const TG = 260;  // tangram square side
  const TANGRAM = {
    'big triangle': { fill: '#e5484d', pts: cent([[0, 0], [TG, 0], [TG / 2, -TG / 2]]) },
    'big triangle 2': { fill: '#3b7dd8', pts: cent([[0, 0], [TG, 0], [TG / 2, -TG / 2]]) },
    'medium triangle': { fill: '#9b59b6', pts: cent([[0, 0], [TG / 2, 0], [0, -TG / 2]]) },
    'small triangle': { fill: '#2fb36b', pts: cent([[0, 0], [TG / 2, 0], [TG / 4, -TG / 4]]) },
    'small triangle 2': { fill: '#f28c28', pts: cent([[0, 0], [TG / 2, 0], [TG / 4, -TG / 4]]) },
    square: { fill: '#f5c518', pts: cent([[0, 0], [TG / 4, -TG / 4], [0, -TG / 2], [-TG / 4, -TG / 4]]) },
    parallelogram: { fill: '#ec7fb0', pts: cent([[0, 0], [TG / 2, 0], [TG / 4 * 3, -TG / 4], [TG / 4, -TG / 4]]) },
  };
  function patternblocks(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ set: 'blocks' }, cfg, { rev: {} });
    let set = st.set === 'tangram' ? 'tangram' : 'blocks', pieces = [], sel = -1, outline = st.outline || null;
    const W = 900, H = 600, PAL = 150;
    const lib = () => set === 'tangram' ? TANGRAM : BLOCKS;
    const ptsOf = p => { const a = p.rot * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return lib()[p.k].pts.map(([x, y]) => { x = p.flip ? -x : x; return [p.x + x * c - y * s, p.y + x * s + y * c]; }); };
    const poly = (pts, extra) => `<polygon points="${pts.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" ${extra}/>`;
    function outlinePts() {
      if (!outline) return null;
      const cx = PAL + (W - PAL) / 2, cy = H / 2;
      if (outline === 'hexagon') return regPoly(6, S60 * (st.big ? 2 : 1)).map(([x, y]) => [cx + x, cy + y]);
      if (outline === 'triangle') return cent([[0, 0], [2 * S60, 0], [S60, -2 * h3 * S60]]).map(([x, y]) => [cx + x, cy + y]);
      if (outline === 'square') { const s = set === 'tangram' ? TG : 2 * S60; return [[cx - s / 2, cy - s / 2], [cx + s / 2, cy - s / 2], [cx + s / 2, cy + s / 2], [cx - s / 2, cy + s / 2]]; }
      if (outline === 'rectangle') return [[cx - 2 * S60, cy - S60 / 2], [cx + 2 * S60, cy - S60 / 2], [cx + 2 * S60, cy + S60 / 2], [cx - 2 * S60, cy + S60 / 2]];
      return null;
    }
    function setup() {
      pieces = []; sel = -1;
      (Array.isArray(st.pieces) ? st.pieces : set === 'tangram' ? Object.keys(TANGRAM) : []).forEach((p, i) => { const k = typeof p === 'string' ? p : p.k; if (!lib()[k]) return; const tg = set === 'tangram';
        const TP = [[130, 120], [400, 120], [590, 150], [90, 420], [240, 420], [390, 420], [590, 430]][i] || [200, 300];
        pieces.push({ k, x: tg ? PAL + TP[0] : PAL + 120 + (i % 5) * 140, y: tg ? TP[1] : 140 + Math.floor(i / 5) * 150, rot: (p && p.rot) || 0, flip: false }); });
      draw();
    }
    function draw() {
      let g = `<rect x="0" y="0" width="${PAL}" height="${H}" fill="#f4f1e8"/><line x1="${PAL}" y1="0" x2="${PAL}" y2="${H}" stroke="#c9bf9f" stroke-width="2"/>`;
      // palette: each shape, small
      const keys = Object.keys(lib()), sc = set === 'tangram' ? 0.34 : 0.62, dy = (H - 20) / keys.length;
      keys.forEach((k, i) => {
        const pts = lib()[k].pts.map(([x, y]) => [PAL / 2 + x * sc, 10 + dy * (i + 0.5) + y * sc]);
        g += `<g class="tk-pb-pal" data-k="${k}"><rect x="4" y="${10 + dy * i}" width="${PAL - 8}" height="${dy}" fill="transparent"/>${poly(pts, `fill="${lib()[k].fill}" stroke="${INK}" stroke-width="2.5"`)}</g>`;
      });
      const op = outlinePts();
      if (op) g += poly(op, `fill="#fff" stroke="#555" stroke-width="4" stroke-dasharray="12 8"`);
      pieces.forEach((p, i) => { g += `<g class="tk-pb" data-i="${i}">${poly(ptsOf(p), `fill="${lib()[p.k].fill}" stroke="${i === sel ? '#000' : INK}" stroke-width="${i === sel ? 6 : 3}" stroke-linejoin="round"`)}</g>`; });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const cnt = {}; pieces.forEach(p => { const k = p.k.replace(/ 2$/, ''); cnt[k] = (cnt[k] || 0) + 1; });
      f.out.innerHTML = pieces.length ? Object.keys(cnt).map(k => `<span class="tk-small">${say(cnt[k], k, k + 's')}</span>`).join('') : '<span class="tk-small">Tap a shape on the left to add it. Drag to move, tap to pick, then turn.</span>';
    }
    // vertex snap: after a drag, move the piece so its nearest corner sits on a nearby corner of another piece (or the outline)
    function snap(i) {
      const p = pieces[i], mine = ptsOf(p);
      const others = [].concat(...pieces.map((q, j) => j === i ? [] : ptsOf(q)), outlinePts() || []);
      let best = null, bd = 18;
      mine.forEach(a => others.forEach(o => { const d = Math.hypot(a[0] - o[0], a[1] - o[1]); if (d < bd) { bd = d; best = [o[0] - a[0], o[1] - a[1]]; } }));
      if (best) { p.x += best[0]; p.y += best[1]; }
    }
    const inside = (pt, pts) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi) c = !c; } return c; };
    pointer(f.view, {
      start: (p, e) => {
        const pal = e.target.closest && e.target.closest('[data-k]');
        if (pal) {
          const k = pal.getAttribute('data-k');
          if (set === 'tangram' && pieces.some(q => q.k === k)) { sel = pieces.findIndex(q => q.k === k); draw(); return null; }
          pieces.push({ k, x: PAL + 90 + Math.random() * 60, y: p[1], rot: 0, flip: false }); sel = pieces.length - 1; draw();
          return { i: sel, dx: 0, dy: 0, fresh: true };
        }
        for (let i = pieces.length - 1; i >= 0; i--) if (inside(p, ptsOf(pieces[i]))) { const q = pieces.splice(i, 1)[0]; pieces.push(q); return { i: pieces.length - 1, dx: p[0] - q.x, dy: p[1] - q.y }; }
        sel = -1; draw(); return null;
      },
      move: (d, p) => { const q = pieces[d.i]; q.x = clamp(p[0] - d.dx, PAL + 20, W - 10); q.y = clamp(p[1] - d.dy, 10, H - 10); sel = d.i; draw(); },
      end: (d, moved) => {
        if (d.fresh && !moved) { const q = pieces[d.i]; q.x = PAL + 160 + (pieces.length % 4) * 150; q.y = 120 + (Math.floor(pieces.length / 4) % 3) * 160; }
        if (moved || d.fresh) snap(d.i);
        sel = d.i; draw();
      },
    });
    const step = () => set === 'tangram' ? 45 : 30;
    btn(f.btns, '↻ Turn', () => { if (pieces[sel]) { pieces[sel].rot = (pieces[sel].rot + step()) % 360; snap(sel); draw(); } }, 'tk-main');
    btn(f.btns, '↺ Turn back', () => { if (pieces[sel]) { pieces[sel].rot = (pieces[sel].rot - step() + 360) % 360; snap(sel); draw(); } });
    btn(f.btns, '⇋ Flip', () => { if (pieces[sel]) { pieces[sel].flip = !pieces[sel].flip; draw(); } });
    btn(f.btns, 'Copy', () => { if (pieces[sel]) { const q = Object.assign({}, pieces[sel], { x: pieces[sel].x + 30, y: pieces[sel].y + 30 }); pieces.push(q); sel = pieces.length - 1; draw(); } });
    btn(f.btns, 'Remove', () => { if (pieces[sel]) { pieces.splice(sel, 1); sel = -1; draw(); } });
    btn(f.btns, 'Clear', () => { pieces = []; sel = -1; draw(); });
    const sb = btn(f.btns, set === 'tangram' ? 'Pattern blocks' : 'Tangram', () => { set = set === 'tangram' ? 'blocks' : 'tangram'; sb.textContent = set === 'tangram' ? 'Pattern blocks' : 'Tangram'; setup(); });
    fields(f.row, [{ l: 'Outline to fill', t: 'sel', o: [['', 'none'], ['hexagon', 'hexagon'], ['triangle', 'big triangle'], ['square', 'square'], ['rectangle', 'rectangle']], get: () => outline || '', set: v => { outline = v || null; } }], () => draw());
    setup();
  }

  /* ================= 8. Position: a teddy and a table (on, under, next to, in front of, behind, above) ================= */
  function position(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ obj: 'teddy', prop: 'table' }, cfg, { rev: {} });
    let tx = 220, ty = 470, layer = 'mid', hideWord = !!st.hide;
    const TB = { x0: 300, x1: 640, top: 260, floor: 470 };
    const objSVG = (x, y, s) => `<g class="tk-pos" transform="translate(${x - 60 * s} ${y - 120 * s}) scale(${s * 1.2})">${(ICON[st.obj] || ICON.teddy)(colOf(st.color || KIND_COL[st.obj] || 'brown'))}</g>`;
    function word() {
      const over = tx > TB.x0 - 10 && tx < TB.x1 + 10;
      if (over && Math.abs(ty - TB.top) < 30) return 'on';
      if (over && ty < TB.top - 30) return 'above';
      if (over && ty > TB.top + 30) return layer === 'front' ? 'in front of' : layer === 'back' ? 'behind' : 'under';
      const gap = tx < TB.x0 ? TB.x0 - tx : tx - TB.x1;
      return gap < 130 ? 'next to' : 'far from';
    }
    function table() {
      return `<rect x="${TB.x0}" y="${TB.top}" width="${TB.x1 - TB.x0}" height="24" rx="6" fill="#b07a46" stroke="${INK}" stroke-width="4"/>` +
        `<rect x="${TB.x0 + 14}" y="${TB.top + 24}" width="22" height="${TB.floor - TB.top - 24}" fill="#9c6b3f" stroke="${INK}" stroke-width="3"/>` +
        `<rect x="${TB.x1 - 36}" y="${TB.top + 24}" width="22" height="${TB.floor - TB.top - 24}" fill="#9c6b3f" stroke="${INK}" stroke-width="3"/>`;
    }
    function draw() {
      const w = word(), over = tx > TB.x0 - 10 && tx < TB.x1 + 10 && ty > TB.top + 30;
      const s = over && layer === 'front' ? 1.15 : over && layer === 'back' ? 0.8 : 1, y = over && layer === 'front' ? Math.min(ty + 40, 540) : over && layer === 'back' ? ty - 50 : ty;
      let g = `<rect x="0" y="0" width="900" height="${TB.floor}" fill="#eef6ff"/><rect x="0" y="${TB.floor}" width="900" height="110" fill="#e9dcc3"/><line x1="0" y1="${TB.floor}" x2="900" y2="${TB.floor}" stroke="#a99" stroke-width="3"/>`;
      const o = objSVG(tx, y, s);
      g += (over && layer === 'back') ? o + table() : table() + o;
      f.view.innerHTML = svgOpen(900, 580) + g + '</svg>';
      const name = st.obj === 'teddy' ? 'teddy' : st.obj;
      f.out.innerHTML = `<span>The ${esc(name)} is ${hideWord ? hq(st, 'w', w) : '<b class="tk-word">' + w + '</b>'} the table.</span>`;
    }
    pointer(f.view, {
      start: (p, e) => (e.target.closest && e.target.closest('.tk-pos')) ? { dx: p[0] - tx, dy: p[1] - ty } : null,
      move: (d, p) => { tx = clamp(p[0] - d.dx, 50, 850); ty = clamp(p[1] - d.dy, 140, 560); st.rev = {}; draw(); },
      end: () => {
        // settle: on the table top, or on the floor
        const over = tx > TB.x0 - 10 && tx < TB.x1 + 10;
        if (over && Math.abs(ty - TB.top) < 50) ty = TB.top;
        else if (ty > TB.top + 50) ty = TB.floor;
        draw();
      },
    });
    tapOut(f.out, st, draw);
    const go = (x, y, l) => { tx = x; ty = y; layer = l || 'mid'; st.rev = {}; draw(); };
    btn(f.btns, 'On', () => go(470, TB.top));
    btn(f.btns, 'Under', () => go(470, TB.floor, 'mid'));
    btn(f.btns, 'Next to', () => go(740, TB.floor));
    btn(f.btns, 'In front of', () => go(470, TB.floor, 'front'));
    btn(f.btns, 'Behind', () => go(470, TB.floor, 'back'));
    btn(f.btns, 'Above', () => go(470, 170));
    const hb = btn(f.btns, hideWord ? 'Show word' : 'Hide word', () => { hideWord = !hideWord; st.rev = {}; hb.textContent = hideWord ? 'Show word' : 'Hide word'; draw(); });
    fields(f.row, [fld(st, 'obj', 'Object', 'sel', [['teddy', 'teddy'], ['ball', 'ball'], ['cat', 'cat'], ['car', 'car'], ['apple', 'apple'], ['cup', 'cup']].filter(o => ICON[o[0]]))], () => draw());
    draw();
  }

  /* ================= 9. Pattern maker: AB, ABB, ABC... with shapes or colors ================= */
  const PSETS = {
    shapes: [['circle', 'red'], ['square', 'blue'], ['triangle', 'yellow'], ['star', 'green'], ['heart', 'purple']],
    colors: [['cube', 'red'], ['cube', 'blue'], ['cube', 'yellow'], ['cube', 'green'], ['cube', 'purple']],
    shape: [['circle', 'blue'], ['square', 'blue'], ['triangle', 'blue'], ['star', 'blue'], ['heart', 'blue']],
    objects: [['apple', 'red'], ['ball', 'blue'], ['star', 'yellow'], ['flower', 'pink'], ['fish', 'orange']],
  };
  function pshape(kind, c, x, y, s) {
    const fill = colOf(c), st = `fill="${fill}" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"`;
    if (kind === 'circle') return `<circle cx="${x}" cy="${y}" r="${s * 0.42}" ${st}/>`;
    if (kind === 'square') return `<rect x="${x - s * 0.38}" y="${y - s * 0.38}" width="${s * 0.76}" height="${s * 0.76}" ${st}/>`;
    if (kind === 'cube') return `<rect x="${x - s * 0.44}" y="${y - s * 0.44}" width="${s * 0.88}" height="${s * 0.88}" rx="${s * 0.08}" ${st}/><rect x="${x - s * 0.18}" y="${y - s * 0.18}" width="${s * 0.36}" height="${s * 0.36}" fill="rgba(255,255,255,.35)"/>`;
    if (kind === 'triangle') return `<polygon points="${x},${y - s * 0.42} ${x + s * 0.44},${y + s * 0.36} ${x - s * 0.44},${y + s * 0.36}" ${st}/>`;
    if (kind === 'heart') return `<path d="M${x} ${y + s * 0.38} C${x - s * 0.62} ${y - s * 0.02} ${x - s * 0.3} ${y - s * 0.52} ${x} ${y - s * 0.18} C${x + s * 0.3} ${y - s * 0.52} ${x + s * 0.62} ${y - s * 0.02} ${x} ${y + s * 0.38}z" ${st}/>`;
    if (ICON[kind]) return `<g transform="translate(${x - s * 0.45} ${y - s * 0.45}) scale(${s * 0.009})">${ICON[kind](fill)}</g>`;
    return `<circle cx="${x}" cy="${y}" r="${s * 0.4}" ${st}/>`;
  }
  function patternmaker(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ pattern: 'AB', items: 'shapes', repeats: 3, blanks: 2 }, cfg, { rev: {} });
    let row = [], blanks = 0, ring = false, setName = PSETS[st.items] ? st.items : 'shapes', spot = -1;
    const SET = () => PSETS[setName];
    const letters = s => String(s || 'AB').toUpperCase().replace(/[^A-E]/g, '').split('').map(ch => ch.charCodeAt(0) - 65);
    function setup() {
      const unit = letters(st.pattern); if (!unit.length) unit.push(0, 1);
      const reps = clamp(int(st.repeats, 3), 1, 8), nb = clamp(int(st.blanks, 2), 0, 8);
      row = []; for (let r = 0; r < reps; r++) unit.forEach(u => row.push(u));
      for (let i = 0; i < nb; i++) row.push(unit[(reps * unit.length + i) % unit.length]);
      blanks = nb; st.rev = {}; spot = -1;
      if (has(st, 'mistake')) { spot = clamp(int(st.mistake, 1) - 1, 0, row.length - blanks - 1); row[spot] = (row[spot] + 1) % Math.max(2, Math.max(...unit) + 1); }
      draw();
    }
    function unitLen() {
      // the shortest repeating unit of the shown items
      const shownRow = row.slice(0, row.length - blanks);
      for (let L = 1; L <= shownRow.length / 2; L++) if (shownRow.every((v, i) => v === shownRow[i % L])) return L;
      return 0;
    }
    function draw() {
      const n = row.length, s = clamp(Math.floor(860 / Math.max(n, 6)), 48, 110), x0 = (900 - n * s) / 2, y = 90;
      let g = '';
      const L = unitLen();
      if (ring && L) for (let k = 0; k * L < n; k++) {
        const a = k * L, z = Math.min(n, a + L), done = z <= n - blanks;
        g += `<rect x="${x0 + a * s + 3}" y="${y - s / 2 - 8}" width="${(z - a) * s - 6}" height="${s + 16}" rx="18" fill="none" stroke="${done ? '#8e44ad' : '#c9b3f0'}" stroke-width="4" stroke-dasharray="${done ? '' : '8 6'}"/>`;
      }
      row.forEach((v, i) => {
        const x = x0 + i * s + s / 2, bl = i >= n - blanks, key = 'b' + i;
        if (bl && !shown(st, key)) g += `<g class="tk-q" data-q="${key}"><rect x="${x - s * 0.42}" y="${y - s * 0.42}" width="${s * 0.84}" height="${s * 0.84}" rx="10" fill="#fff" stroke="${ORANGE}" stroke-width="3.5" stroke-dasharray="9 6"/>${T(x, y, '?', s * 0.5, ORANGE)}</g>`;
        else g += `<g class="tk-pm" data-i="${i}"${bl ? ` data-q="${key}"` : ''}><rect x="${x - s / 2}" y="${y - s / 2}" width="${s}" height="${s}" fill="transparent"/>${pshape(SET()[v % SET().length][0], SET()[v % SET().length][1], x, y, s)}</g>`;
      });
      if (!n) g += T(450, y, 'Tap the shapes below to build a pattern', 30, '#777');
      // palette
      const P = SET(), ps = 84, px0 = (900 - P.length * (ps + 16)) / 2;
      g += `<line x1="40" y1="200" x2="860" y2="200" stroke="#ddd" stroke-width="2"/>`;
      P.forEach((p, k) => { const x = px0 + k * (ps + 16) + ps / 2; g += `<g class="tk-pal-i" data-add="${k}"><rect x="${x - ps / 2}" y="214" width="${ps}" height="${ps}" rx="12" fill="#f6f6f6" stroke="#bbb" stroke-width="2"/>${pshape(p[0], p[1], x, 256, ps * 0.8)}</g>`; });
      f.view.innerHTML = svgOpen(900, 312) + g + '</svg>';
      const U = L ? row.slice(0, L).map(v => String.fromCharCode(65 + v)).join('') : '';
      f.out.innerHTML = n ? `<span class="tk-small">The pattern unit: ${hq(st, 'u', U || 'no repeat yet')}</span>` : '';
    }
    f.view.addEventListener('click', e => {
      const q = e.target.closest && e.target.closest('[data-q]'), it = e.target.closest && e.target.closest('[data-i]'), add = e.target.closest && e.target.closest('[data-add]');
      if (add) { if (row.length < 18) { row.splice(row.length - blanks, 0, +add.getAttribute('data-add')); } draw(); return; }
      if (q) { const k = q.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); return; }
      // tap an item: change it to the next shape (to make or fix a mistake)
      if (it) { const i = +it.getAttribute('data-i'); row[i] = (row[i] + 1) % SET().length; draw(); }
    });
    tapOut(f.out, st, draw);
    const P = document.createElement('div'); P.className = 'tk-numrow';
    ['AB', 'AAB', 'ABB', 'ABC', 'AABB'].forEach(p => btn(P, p, () => { st.pattern = p; st.mistake = null; setup(); }));
    f.btns.parentNode.insertBefore(P, f.btns);
    btn(f.btns, 'Next ▶', () => { const i = row.findIndex((v, k) => k >= row.length - blanks && !shown(st, 'b' + k)); if (i >= 0) { st.rev['b' + i] = true; draw(); } }, 'tk-main');
    btn(f.btns, '+ ?', () => { const L = unitLen() || 2; if (row.length < 18) { row.push(row[row.length - L] != null ? row[row.length - L] : 0); blanks++; } draw(); });
    const rb = btn(f.btns, 'Ring the unit', () => { ring = !ring; rb.textContent = ring ? 'Rings off' : 'Ring the unit'; draw(); });
    btn(f.btns, 'Undo', () => { if (blanks && row.length) { row.pop(); blanks--; } else row.pop(); draw(); });
    btn(f.btns, 'Clear (build your own)', () => { row = []; blanks = 0; st.rev = {}; draw(); });
    const sel = document.createElement('select'); sel.className = 'tk-sel';
    [['shapes', 'Shapes and colors'], ['colors', 'Cubes (colors)'], ['shape', 'Shapes (one color)'], ['objects', 'Pictures']].forEach(([v, t]) => { const o = document.createElement('option'); o.value = v; o.textContent = t; sel.appendChild(o); });
    sel.value = setName; sel.onchange = () => { setName = sel.value; draw(); }; f.btns.appendChild(sel);
    fields(f.row, [fld(st, 'pattern', 'Pattern (AB, ABB, ABC…)', 'text'), fld(st, 'repeats', 'Repeats shown'), fld(st, 'blanks', '? boxes'), fld(st, 'mistake', 'Mistake at (position)')], () => setup());
    setup();
  }

  /* ================= 10. Non-standard units: compare and measure length or height ================= */
  function unitmeasure(b, cfg, fresh) {
    const tall = cfg.mode === 'height' || /tall|height|tower/i.test(cfg.label || '');
    const f = frame(b), st = Object.assign({ mode: tall ? 'height' : 'length', unit: 'cubes' }, cfg, { rev: {} });
    if (!Array.isArray(st.items)) st.items = st.mode === 'height' ? [{ name: 'red tower', len: 7, color: 'red' }, { name: 'blue tower', len: 4, color: 'blue' }] : [{ name: 'red ribbon', len: 8, color: 'red' }, { name: 'blue ribbon', len: 5, color: 'blue' }];
    let it = [], units = st.units != null ? !!st.units : st.mode === 'height', off = [];
    const H = () => st.mode === 'height';
    function setup() {
      it = st.items.slice(0, 4).map((x, i) => (typeof x === 'object' ? { name: x.name || ('item ' + (i + 1)), len: clamp(num(x.len != null ? x.len : x.value) || 4, 1, 15), color: colOf(x.color || COLS[i]) } : { name: 'item ' + (i + 1), len: clamp(num(x) || 4, 1, 15), color: colOf(COLS[i]) }));
      off = it.map((_, i) => st.aligned === false ? [0, 60, 25, 90][i] : 0); st.rev = {}; draw();
    }
    const U = () => H() ? Math.min(52, 400 / Math.max(...it.map(x => x.len), 6)) : Math.min(64, 680 / (Math.max(...it.map(x => x.len), 6) + 1.5));
    function unitShape(x, y, u, k) {
      if (st.unit === 'clips') return `<rect x="${x + 2}" y="${y + u * 0.3}" width="${u - 4}" height="${u * 0.4}" rx="${u * 0.2}" fill="none" stroke="#7a8794" stroke-width="3"/><rect x="${x + 8}" y="${y + u * 0.38}" width="${u - 20}" height="${u * 0.24}" rx="${u * 0.12}" fill="none" stroke="#7a8794" stroke-width="2.5"/>`;
      return `<rect x="${x}" y="${y}" width="${u}" height="${u}" fill="${k % 2 ? '#a8d5a2' : '#7cc47f'}" stroke="${INK}" stroke-width="2"/>`;
    }
    function draw() {
      const u = U(); let g = '', Wd = 900, Hd;
      if (!H()) {
        const x0 = 150; Hd = 40 + it.length * 130;
        g += `<line x1="${x0}" y1="10" x2="${x0}" y2="${Hd - 10}" stroke="#999" stroke-width="2" stroke-dasharray="6 6"/>`;
        it.forEach((o, i) => {
          const y = 30 + i * 130, x = x0 + off[i], w = o.len * u;
          g += T(x0 - 14, y + 30, o.name, fitSize(o.name, 130, 24), INK, 'end', 700);
          g += `<g class="tk-um" data-i="${i}"><rect x="${x}" y="${y + 10}" width="${w}" height="40" rx="8" fill="${o.color}" stroke="${INK}" stroke-width="3"/></g>`;
          g += `<g class="tk-umend" data-e="${i}"><circle cx="${x + w}" cy="${y + 30}" r="15" fill="#fff" stroke="${INK}" stroke-width="3"/><path d="M${x + w - 6} ${y + 30}h12" stroke="${INK}" stroke-width="3"/></g>`;
          if (units) for (let k = 0; k < Math.ceil(o.len - 1e-9); k++) g += unitShape(x + k * u, y + 58, u * Math.min(1, o.len - k) > u - 1 ? u : u, k);
        });
      } else {
        const base = 470; Hd = 520;
        g += `<line x1="40" y1="${base}" x2="860" y2="${base}" stroke="${INK}" stroke-width="4"/>`;
        const gap = 820 / it.length;
        it.forEach((o, i) => {
          const cx = 40 + gap * (i + 0.5), yb = base - off[i], n = Math.round(o.len);
          if (off[i]) g += `<rect x="${cx - u}" y="${yb}" width="${2 * u}" height="${off[i]}" fill="#d9c7a3" stroke="${INK}" stroke-width="2"/>`;
          g += `<g class="tk-um" data-i="${i}">`;
          for (let k = 0; k < n; k++) g += `<rect x="${cx - u / 2}" y="${yb - (k + 1) * u}" width="${u}" height="${u}" fill="${o.color}" stroke="${INK}" stroke-width="2.5"/>`;
          g += '</g>' + T(cx, base + 28, o.name, fitSize(o.name, gap - 10, 24));
        });
      }
      f.view.innerHTML = svgOpen(Wd, Hd) + g + '</svg>';
      // readouts: how many units each; which is longer / taller
      const word = H() ? ['taller', 'shorter'] : ['longer', 'shorter'], L = it.map(o => o.len), mx = Math.max(...L), mn = Math.min(...L);
      let out = '';
      if (units) out += it.map((o, i) => `<span class="tk-small">${esc(o.name)}: ${hq(st, 'u' + i, say(Math.round(o.len * 10) / 10, st.unit === 'clips' ? 'paperclip' : 'cube', st.unit === 'clips' ? 'paperclips' : 'cubes'))}</span>`).join('');
      if (it.length >= 2 && mx !== mn) out += `<span class="tk-small">Which is ${it.length > 2 ? (H() ? 'tallest' : 'longest') : word[0]}? ${hq(st, 'w', 'The ' + it[L.indexOf(mx)].name + ' is ' + (it.length > 2 ? (H() ? 'the tallest' : 'the longest') : word[0]) + '.')}</span>`;
      if (it.some((_, i) => off[i])) out += '<span class="tk-small tk-warn">The ends are not lined up!</span>';
      f.out.innerHTML = out;
    }
    pointer(f.view, {
      start: (p, e) => {
        const en = e.target.closest && e.target.closest('[data-e]'); if (en) return { e: +en.getAttribute('data-e'), x: p[0] };
        const g = e.target.closest && e.target.closest('[data-i]'); if (g) { const i = +g.getAttribute('data-i'); return { i, x: p[0], y: p[1], o: off[i] }; }
        return null;
      },
      move: (d, p) => {
        const u = U();
        if (d.e != null) { const o = it[d.e]; o.len = clamp(Math.round((p[0] - 150 - off[d.e]) / u * 2) / 2, 1, 15); }
        else off[d.i] = H() ? clamp(d.o - (p[1] - d.y), 0, 120) : clamp(d.o + p[0] - d.x, -100, 300);
        draw();
      },
      end: () => draw(),
    });
    tapOut(f.out, st, draw);
    btn(f.btns, 'Line up the ends', () => { off = off.map(() => 0); draw(); }, 'tk-main');
    btn(f.btns, 'Move apart', () => { off = off.map((_, i) => H() ? [0, 70, 35, 100][i] : [0, 70, 30, 110][i]); draw(); });
    const ub = btn(f.btns, units ? 'Hide units' : 'Measure with units', () => { units = !units; ub.textContent = units ? 'Hide units' : 'Measure with units'; st.rev = {}; draw(); });
    const kb = btn(f.btns, st.unit === 'clips' ? 'Use cubes' : 'Use paperclips', () => { st.unit = st.unit === 'clips' ? 'cubes' : 'clips'; kb.textContent = st.unit === 'clips' ? 'Use cubes' : 'Use paperclips'; draw(); });
    btn(f.btns, H() ? 'Lengths' : 'Heights (towers)', e => { st.mode = H() ? 'length' : 'height'; e.target.textContent = H() ? 'Lengths' : 'Heights (towers)'; setup(); });
    fields(f.row, [{ l: 'Sizes (e.g. 8, 5)', t: 'list', get: () => it.map(o => o.len), set: v => { st.items = v.map((x, i) => ({ name: (it[i] || {}).name || (COLS[i] + (H() ? ' tower' : ' ribbon')), len: x, color: COLS[i] })); } },
      { l: 'Names (e.g. pencil, crayon)', t: 'text', get: () => it.map(o => o.name).join(', '), set: v => { const n = String(v).split(',').map(s => s.trim()); st.items = it.map((o, i) => ({ name: n[i] || o.name, len: o.len, color: COLS[i] })); } }], () => setup());
    setup();
  }

  /* ================= 11. Ruler: inches or cm, draggable; measure an object that need not start at 0 ================= */
  const OBJ = {
    pencil: (x, y, w, h) => `<path d="M${x} ${y + h / 2} l${Math.min(40, w / 3)} ${-h / 2} h${w - Math.min(40, w / 3) - 14} v${h} h${-(w - Math.min(40, w / 3) - 14)} z" fill="#f5c518" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/><path d="M${x} ${y + h / 2} l${Math.min(14, w / 8)} ${-h * 0.17} v${h * 0.34} z" fill="${INK}"/><rect x="${x + w - 14}" y="${y}" width="14" height="${h}" fill="#ec7fb0" stroke="${INK}" stroke-width="3"/>`,
    ribbon: (x, y, w, h) => `<rect x="${x}" y="${y + h * 0.15}" width="${w}" height="${h * 0.7}" fill="#e5484d" stroke="${INK}" stroke-width="3"/>`,
    crayon: (x, y, w, h) => `<path d="M${x} ${y + h / 2} l${Math.min(26, w / 4)} ${-h * 0.35} h${w - Math.min(26, w / 4)} v${h * 0.7} h${-(w - Math.min(26, w / 4))} z" fill="#3b7dd8" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>`,
    stick: (x, y, w, h) => `<rect x="${x}" y="${y + h * 0.2}" width="${w}" height="${h * 0.6}" rx="${h * 0.3}" fill="#b07a46" stroke="${INK}" stroke-width="3"/>`,
  };
  function ruler(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ unit: 'in' }, cfg, { rev: {} });
    let unit, len, P, rx, ox, olen, ostart, sub;
    const cm = () => unit === 'cm';
    function setup() {
      unit = /^c/i.test(st.unit || '') ? 'cm' : 'in';
      len = clamp(int(st.length, cm() ? 30 : 12), 2, cm() ? 30 : 12);
      P = Math.min(cm() ? 60 : 110, 820 / len);
      sub = cm() ? (st.mm ? 10 : 2) : clamp(int(st.marks, 4), 1, 8);
      const s0 = fin(num(st.start)) ? num(st.start) : 0, e0 = fin(num(st.end)) ? num(st.end) : Math.min(len - 1, cm() ? 9 : 5);
      ostart = s0; olen = Math.max(0.25, e0 - s0);
      rx = 40; ox = rx + s0 * P; st.rev = {}; draw();
    }
    function draw() {
      const RW = len * P + 40, rY = 210, g0 = [];
      let g = '';
      // object above the ruler
      g += `<g class="tk-robj">${(OBJ[st.object] || OBJ.pencil)(ox, 110, olen * P, 70)}</g>`;
      g += `<g class="tk-rend"><rect x="${ox + olen * P - 12}" y="96" width="24" height="98" fill="transparent"/><path d="M${ox + olen * P} 92v104" stroke="#2f6fbd" stroke-width="3" stroke-dasharray="5 4"/></g>`;
      g += `<line x1="${ox}" y1="92" x2="${ox}" y2="${rY + 70}" stroke="#2f6fbd" stroke-width="2" stroke-dasharray="5 4"/><line x1="${ox + olen * P}" y1="92" x2="${ox + olen * P}" y2="${rY + 70}" stroke="#2f6fbd" stroke-width="2" stroke-dasharray="5 4"/>`;
      // the ruler
      g += `<g class="tk-ruler"><rect x="${rx - 20}" y="${rY}" width="${RW}" height="110" rx="6" fill="#ffe38a" stroke="${INK}" stroke-width="3"/>`;
      for (let k = 0; k <= len * sub; k++) {
        const x = rx + k * P / sub, whole = k % sub === 0, half = !whole && (k * 2) % sub === 0, q = !whole && !half && (k * 4) % sub === 0;
        const h = whole ? 42 : half ? 30 : q ? 22 : 14;
        g += `<line x1="${x}" y1="${rY}" x2="${x}" y2="${rY + h}" stroke="${INK}" stroke-width="${whole ? 3 : 2}"/>`;
        if (whole) g += T(x, rY + 66, String(k / sub), P < 34 ? 18 : 26);
      }
      g += T(rx + len * P / 2, rY + 96, cm() ? 'cm' : 'inches', 18, '#7a6a2a', 'middle', 400) + '</g>';
      f.view.innerHTML = svgOpen(Math.max(900, RW + 40), 340) + g + '</svg>';
      const a = (ox - rx) / P, z = a + olen, D = cm() ? 10 : 8, fx = v => cm() ? String(Math.round(v * 10) / 10) : fracTxt(Math.round(v * D) / D, D);
      const U = cm() ? 'cm' : (olen === 1 ? 'inch' : 'inches');
      f.out.innerHTML = `<span>Length: ${hq(st, 'l', fx(olen) + ' ' + U)}</span>` + (Math.abs(a) > 0.01 ? `<span class="tk-small">Starts at ${fx(a)}, ends at ${fx(z)}</span>` : '<span class="tk-small">Lined up at 0</span>');
    }
    const snapU = v => { const D = cm() ? (st.mm ? 10 : 2) : sub; return Math.round(v * D) / D; };
    pointer(f.view, {
      start: (p, e) => {
        const t = e.target.closest && e.target.closest('.tk-rend, .tk-robj, .tk-ruler');
        if (!t) return null;
        if (t.classList.contains('tk-rend')) return { k: 'end' };
        if (t.classList.contains('tk-robj')) return { k: 'obj', dx: p[0] - ox };
        return { k: 'rul', dx: p[0] - rx };
      },
      move: (d, p) => {
        if (d.k === 'end') olen = clamp(snapU((p[0] - ox) / P), 0.25, len);
        else if (d.k === 'obj') ox = clamp(p[0] - d.dx, 0, 880 - olen * P);
        else rx = clamp(p[0] - d.dx, -len * P + 60, 860);
        st.rev = {}; draw();
      },
      end: d => { // the ends snap to the nearest mark
        if (d.k === 'obj') ox = rx + snapU((ox - rx) / P) * P;
        if (d.k === 'rul') rx = ox - snapU((ox - rx) / P) * P;
        draw();
      },
    });
    tapOut(f.out, st, draw);
    btn(f.btns, 'Line up at 0', () => { rx = ox; draw(); }, 'tk-main');
    btn(f.btns, 'Move the ruler', () => { rx = ox - Math.min(2, len / 4) * P; draw(); });
    const ub = btn(f.btns, cm() ? 'Inches' : 'Centimeters', () => { st.unit = cm() ? 'in' : 'cm'; st.length = null; st.start = null; st.end = null; setup(); ub.textContent = cm() ? 'Inches' : 'Centimeters'; });
    fields(f.row, [fld(st, 'length', 'Ruler length'), fld(st, 'start', 'Object starts at'), fld(st, 'end', 'Object ends at'),
      fld(st, 'marks', 'Inch marks', 'sel', [[1, 'whole'], [2, 'halves'], [4, 'quarters'], [8, 'eighths']]), fld(st, 'object', 'Object', 'sel', Object.keys(OBJ).map(k => [k, k])), fld(st, 'mm', 'mm marks', 'chk')], () => setup());
    setup(); ub.textContent = cm() ? 'Inches' : 'Centimeters';
  }

  /* ================= 12. Scale: a balance (heavier / lighter) or a dial scale to read ================= */
  function scale(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ mode: early() ? 'balance' : 'dial', max: 10, unit: 'lb', value: 4, step: 1 }, cfg, { rev: {} });
    let L = [], Rr = [], side = 0, val = num(st.value) || 0;
    const wOf = k => ({ leaf: 0.3, apple: 3, teddy: 4, ball: 2, cube: 1, cup: 2, star: 1, car: 5, book: 6, fish: 2 }[k] || 2);
    function setup() {
      L = (Array.isArray(st.left) ? st.left : []).slice(); Rr = (Array.isArray(st.right) ? st.right : []).slice();
      if (st.mode === 'balance' && !L.length && !Rr.length && !cfg.left) { L = ['teddy']; Rr = ['ball']; }
      val = clamp(num(st.value) || 0, 0, num(st.max) || 10); st.rev = {}; draw();
    }
    const total = a => a.reduce((s, k) => s + wOf(k), 0);
    function drawBalance() {
      const d = total(Rr) - total(L), ang = clamp(d * 4, -18, 18), a = ang * Math.PI / 180, cx = 450, cy = 160, arm = 300;
      const lx = cx - arm * Math.cos(a), ly = cy - arm * Math.sin(a), rx2 = cx + arm * Math.cos(a), ry = cy + arm * Math.sin(a);
      let g = `<path d="M${cx - 70} 470 L${cx} ${cy} L${cx + 70} 470z" fill="#cfd8e3" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><rect x="${cx - 140}" y="462" width="280" height="22" rx="8" fill="#9aa8b8" stroke="${INK}" stroke-width="3"/>`;
      g += `<line x1="${lx}" y1="${ly}" x2="${rx2}" y2="${ry}" stroke="${INK}" stroke-width="10" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="12" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
      const pan = (x, y, list, s) => {
        let h = `<path d="M${x} ${y} L${x - 110} ${y + 120} M${x} ${y} L${x + 110} ${y + 120}" stroke="#666" stroke-width="2.5"/>` +
          `<g class="tk-pan" data-side="${s}"><path d="M${x - 130} ${y + 120} h260 q-20 40 -130 40 q-110 0 -130 -40z" fill="${side === s ? '#fff3c4' : '#e8edf3'}" stroke="${INK}" stroke-width="4"/></g>`;
        list.forEach((k, i) => { const sz = 70, px = x - (Math.min(list.length, 3) * sz) / 2 + (i % 3) * sz, py = y + 120 - sz - Math.floor(i / 3) * (sz - 10);
          h += `<g class="tk-inpan" data-s="${s}" data-j="${i}" transform="translate(${px} ${py}) scale(${sz / 100})">${(ICON[k] || ICON.cube)(colOf(KIND_COL[k] || 'red'))}</g>`; });
        return h;
      };
      g += pan(lx, ly, L, 0) + pan(rx2, ry, Rr, 1);
      f.view.innerHTML = svgOpen(900, 500) + g + '</svg>';
      const res = d === 0 ? 'They balance: the same.' : (d > 0 ? 'The right side is heavier.' : 'The left side is heavier.');
      f.out.innerHTML = `<span class="tk-small">Adding to the ${side ? 'right' : 'left'} pan (tap a pan to choose)</span><span>Which is heavier? ${hq(st, 'r', res)}</span>`;
    }
    function drawDial() {
      const max = num(st.max) || 10, step = num(st.step) || 1, minor = clamp(int(st.minor, 2), 1, 16), cx = 450, cy = 270, R0 = 210;
      const angOf = v => (-225 + 270 * v / max) * Math.PI / 180;
      let g = `<rect x="${cx - 250}" y="20" width="500" height="490" rx="40" fill="#cfd8e3" stroke="${INK}" stroke-width="4"/><rect x="${cx - 170}" y="30" width="340" height="24" rx="8" fill="#9aa8b8" stroke="${INK}" stroke-width="3"/>`;
      g += `<circle cx="${cx}" cy="${cy}" r="${R0 + 14}" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
      const nMinor = Math.round(max / step * minor);
      for (let k = 0; k <= nMinor; k++) {
        const v = k * step / minor, a = angOf(v), maj = k % minor === 0, r1 = R0 - (maj ? 30 : 16);
        g += `<line x1="${cx + R0 * Math.cos(a)}" y1="${cy + R0 * Math.sin(a)}" x2="${cx + r1 * Math.cos(a)}" y2="${cy + r1 * Math.sin(a)}" stroke="${INK}" stroke-width="${maj ? 3.5 : 2}"/>`;
        if (maj) g += T(cx + (R0 - 56) * Math.cos(a), cy + (R0 - 56) * Math.sin(a), String(Math.round(v * 100) / 100), 26);
      }
      const a = angOf(val);
      g += T(cx, cy + 90, st.unit || '', 26, '#555', 'middle', 400);
      g += `<g class="tk-needle"><line x1="${cx}" y1="${cy}" x2="${cx + (R0 - 20) * Math.cos(a)}" y2="${cy + (R0 - 20) * Math.sin(a)}" stroke="#e5484d" stroke-width="7" stroke-linecap="round"/><circle cx="${cx + (R0 - 24) * Math.cos(a)}" cy="${cy + (R0 - 24) * Math.sin(a)}" r="20" fill="rgba(229,72,77,.18)"/></g><circle cx="${cx}" cy="${cy}" r="14" fill="${INK}"/>`;
      f.view.innerHTML = svgOpen(900, 530) + g + '</svg>';
      const D = minor, v = Math.round(val * D / step) * step / D;
      f.out.innerHTML = `<span>The scale shows ${hq(st, 'v', (Number.isInteger(v) ? v : (step === 1 ? fracTxt(v, D) : Math.round(v * 100) / 100)) + ' ' + (st.unit || ''))}</span>`;
    }
    const draw = () => st.mode === 'balance' ? drawBalance() : drawDial();
    pointer(f.view, {
      start: (p, e) => {
        if (st.mode === 'balance') {
          const ip = e.target.closest && e.target.closest('[data-j]');
          if (ip) { (+ip.getAttribute('data-s') ? Rr : L).splice(+ip.getAttribute('data-j'), 1); st.rev = {}; draw(); return null; }
          const pn = e.target.closest && e.target.closest('[data-side]'); if (pn) { side = +pn.getAttribute('data-side'); draw(); }
          return null;
        }
        return { dial: true };
      },
      move: (d, p) => {
        const max = num(st.max) || 10; let a = Math.atan2(p[1] - 270, p[0] - 450) * 180 / Math.PI; // -180..180
        let t = (a + 225) % 360; if (t < 0) t += 360; if (t > 300) t = 0; t = Math.min(t, 270);
        const D = (num(st.step) || 1) / clamp(int(st.minor, 2), 1, 16); val = Math.round(t / 270 * max / D) * D; st.rev = {}; draw();
      },
    });
    tapOut(f.out, st, draw);
    // balance: things to put on a pan
    const pal = document.createElement('div'); pal.className = 'tk-pal';
    ['leaf', 'cube', 'ball', 'cup', 'apple', 'teddy', 'car', 'fish'].forEach(k => { const x = document.createElement('button'); x.type = 'button'; x.className = 'tk-pi'; x.title = k; x.innerHTML = iconSVG(k, KIND_COL[k] || 'red', 44);
      x.onclick = () => { const a = side ? Rr : L; if (a.length < 6) a.push(k); st.rev = {}; draw(); }; pal.appendChild(x); });
    f.view.parentNode.insertBefore(pal, f.view);
    const mb = btn(f.btns, st.mode === 'balance' ? 'Dial scale' : 'Balance', () => { st.mode = st.mode === 'balance' ? 'dial' : 'balance'; mb.textContent = st.mode === 'balance' ? 'Dial scale' : 'Balance'; pal.style.display = eb.style.display = st.mode === 'balance' ? '' : 'none'; setup(); });
    const eb = btn(f.btns, 'Empty the pans', () => { L = []; Rr = []; st.rev = {}; draw(); });
    pal.style.display = eb.style.display = st.mode === 'balance' ? '' : 'none';
    fields(f.row, [fld(st, 'value', 'Dial reading'), fld(st, 'max', 'Dial up to'), fld(st, 'step', 'Number every'), fld(st, 'minor', 'Marks between'), fld(st, 'unit', 'Unit', 'text')], () => setup());
    setup();
  }

  /* ================= 13. Measuring jug (capacity): drag the water level; or two containers to compare ================= */
  function jug(b, cfg, fresh) {
    const cust = /cup|pint|quart|gallon/i.test(String((window.LESSON || {}).title || ''));
    const f = frame(b), st = Object.assign(early() ? { scale: false, jugs: [0.9, 0.4] } : cust ? { max: 8, step: 1, minor: 2, unit: 'cups', value: 3 } : { max: 1000, step: 100, minor: 2, unit: 'ml', value: 600 }, cfg, { rev: {} });
    const NAMES = () => levels.length === 2 ? ['big', 'small'] : ['big', 'middle', 'small'];
    let levels = [];
    const plain = () => st.scale === false;
    function setup() {
      if (plain()) levels = (Array.isArray(st.jugs) ? st.jugs : [0.9, 0.4]).slice(0, 3).map(v => clamp(num(v) || 0, 0, 1));
      else levels = [clamp(num(st.value) || 0, 0, num(st.max) || 1000)];
      st.rev = {}; draw();
    }
    const geo = i => {
      if (!plain()) return { x: 300, y: 60, w: 300, h: 420 };
      const n = levels.length, sizes = [[220, 360], [150, 240], [110, 170]];
      const [w, h] = sizes[i] || sizes[2], cx = 900 / n * (i + 0.5);
      return { x: cx - w / 2, y: 480 - h, w, h };
    };
    const word = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : Math.abs(v - 0.5) < 0.08 ? 'half full' : v > 0.75 ? 'nearly full' : v < 0.25 ? 'nearly empty' : v > 0.5 ? 'more than half full' : 'less than half full';
    function draw() {
      let g = '';
      levels.forEach((v, i) => {
        const { x, y, w, h } = geo(i), frac = plain() ? v : v / (num(st.max) || 1000), wy = y + h - frac * h;
        g += `<g class="tk-jug" data-j="${i}"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#f4faff"/>` +
          `<rect x="${x}" y="${wy}" width="${w}" height="${y + h - wy}" fill="#7fc3f0"/>` +
          `<path d="M${x} ${y} v${h} h${w} v${-h}" fill="none" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>` +
          (plain() ? '' : `<path d="M${x + w} ${y + 60} c60 0 60 160 0 160" fill="none" stroke="${INK}" stroke-width="6"/>`) +
          `<line x1="${x - 6}" y1="${wy}" x2="${x + w + 6}" y2="${wy}" stroke="#2f6fbd" stroke-width="4"/><circle cx="${x + w / 2}" cy="${wy}" r="14" fill="#fff" stroke="#2f6fbd" stroke-width="4"/></g>`;
        if (!plain()) {
          const max = num(st.max) || 1000, step = num(st.step) || 100, minor = clamp(int(st.minor, 2), 1, 10), n = Math.round(max / step * minor);
          for (let k = 0; k <= n; k++) { const yy = y + h - k / n * h, maj = k % minor === 0; g += `<line x1="${x}" y1="${yy}" x2="${x + (maj ? 50 : 26)}" y2="${yy}" stroke="${INK}" stroke-width="${maj ? 3 : 2}"/>`; if (maj && k) g += T(x + 58, yy, String(Math.round(k * step / minor * 100) / 100), 22, INK, 'start'); }
          g += T(x + w / 2, y + h + 26, st.unit || '', 24, '#555', 'middle', 400);
        } else g += T(x + w / 2, 506, NAMES()[i] + ' container', 22, '#555', 'middle', 400);
      });
      f.view.innerHTML = svgOpen(900, 520) + g + '</svg>';
      if (plain()) f.out.innerHTML = levels.map((v, i) => `<span class="tk-small">The ${NAMES()[i]} one is ${hq(st, 'w' + i, word(v))}</span>`).join('');
      else { const s = (num(st.step) || 100) / clamp(int(st.minor, 2), 1, 10), v = Math.round(levels[0] / s) * s; f.out.innerHTML = `<span>The jug holds ${hq(st, 'v', (Math.round(v * 100) / 100) + ' ' + (st.unit || ''))}</span>`; }
    }
    pointer(f.view, {
      start: (p, e) => { const j = e.target.closest && e.target.closest('[data-j]'); return j ? { i: +j.getAttribute('data-j') } : null; },
      move: (d, p) => {
        const { y, h } = geo(d.i), fr = clamp((y + h - p[1]) / h, 0, 1);
        if (plain()) levels[d.i] = Math.round(fr * 20) / 20; else { const max = num(st.max) || 1000, s = (num(st.step) || 100) / clamp(int(st.minor, 2), 1, 10); levels[0] = Math.round(fr * max / s) * s; }
        st.rev = {}; draw();
      },
      end: () => draw(),
    });
    // a tap (no drag) on a jug sets the level there too
    f.view.addEventListener('click', e => { const j = e.target.closest && e.target.closest('[data-j]'); if (!j) return; const i = +j.getAttribute('data-j'), p = svgXY(f.view.querySelector('svg'), e), { y, h } = geo(i), fr = clamp((y + h - p[1]) / h, 0, 1);
      if (plain()) levels[i] = Math.round(fr * 20) / 20; else { const max = num(st.max) || 1000, s = (num(st.step) || 100) / clamp(int(st.minor, 2), 1, 10); levels[0] = Math.round(fr * max / s) * s; } st.rev = {}; draw(); });
    tapOut(f.out, st, draw);
    btn(f.btns, 'Fill', () => { levels = levels.map(() => plain() ? 1 : num(st.max) || 1000); draw(); });
    btn(f.btns, 'Half', () => { levels = levels.map(() => plain() ? 0.5 : (num(st.max) || 1000) / 2); draw(); });
    btn(f.btns, 'Empty', () => { levels = levels.map(() => 0); draw(); });
    const sb = btn(f.btns, plain() ? 'Measuring jug' : 'Compare containers', () => { st.scale = plain() ? true : false; if (!plain() && !has(st, 'max')) Object.assign(st, { max: 1000, step: 100, minor: 2, unit: 'ml', value: 500 }); sb.textContent = plain() ? 'Measuring jug' : 'Compare containers'; setup(); });
    fields(f.row, [fld(st, 'value', 'Amount'), fld(st, 'max', 'Up to'), fld(st, 'step', 'Number every'), fld(st, 'minor', 'Marks between'), fld(st, 'unit', 'Unit (ml, L, cups)', 'text')], () => { st.scale = true; sb.textContent = 'Compare containers'; setup(); });
    setup();
  }

  /* ================= 14. Angle maker and protractor ================= */
  function angle(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ deg: 60 }, cfg, { rev: {} });
    let deg, split, pro = !!st.protractor, showDeg = st.hideDeg ? false : true, base = 0;
    const cx = 450, cy = 430, RAY = 330;
    function setup() { deg = clamp(num(st.deg) || 60, 1, 360); split = has(st, 'split') ? clamp(num(st.split), 1, deg - 1) : (Array.isArray(st.parts) ? clamp(num(st.parts[0]), 1, deg - 1) : null); st.rev = {}; draw(); }
    const pt = (a, r) => [cx + r * Math.cos(-(a + base) * Math.PI / 180), cy + r * Math.sin(-(a + base) * Math.PI / 180)];
    function arc(a0, a1, r, col, w = 4, dash = '') {
      const [x0, y0] = pt(a0, r), [x1, y1] = pt(a1, r), big = a1 - a0 > 180 ? 1 : 0;
      return `<path d="M${x0} ${y0} A${r} ${r} 0 ${big} 0 ${x1} ${y1}" fill="none" stroke="${col}" stroke-width="${w}" ${dash ? `stroke-dasharray="${dash}"` : ''}/>`;
    }
    const type = d => d === 90 ? 'right angle' : d < 90 ? 'acute angle' : d < 180 ? 'obtuse angle' : d === 180 ? 'straight angle' : 'reflex angle';
    function draw() {
      let g = '';
      if (pro) {
        // protractor: a half circle, outer scale 0 at the right, inner scale 0 at the left
        const R1 = 300;
        g += `<path d="M${cx - R1 - 14} ${cy} A${R1 + 14} ${R1 + 14} 0 0 1 ${cx + R1 + 14} ${cy} z" fill="rgba(200,225,255,.55)" stroke="#2f6fbd" stroke-width="3"/>`;
        for (let k = 0; k <= 180; k++) {
          const a = k * Math.PI / 180, l = k % 10 === 0 ? 26 : k % 5 === 0 ? 18 : 10;
          g += `<line x1="${cx + R1 * Math.cos(a)}" y1="${cy - R1 * Math.sin(a)}" x2="${cx + (R1 - l) * Math.cos(a)}" y2="${cy - (R1 - l) * Math.sin(a)}" stroke="#2f6fbd" stroke-width="${k % 10 ? 1.2 : 2}"/>`;
          if (k % 10 === 0) { g += T(cx + (R1 - 42) * Math.cos(a), cy - (R1 - 42) * Math.sin(a), String(k), 17, '#1d4f91'); g += T(cx + (R1 - 70) * Math.cos(a), cy - (R1 - 70) * Math.sin(a), String(180 - k), 14, '#c0392b', 'middle', 400); }
        }
        g += `<circle cx="${cx}" cy="${cy}" r="6" fill="#2f6fbd"/>`;
      }
      // the angle
      g += `<path d="M${cx} ${cy} L${pt(deg, 90)[0]} ${pt(deg, 90)[1]} ${''}" fill="none"/>`;
      if (deg === 90) { const [ax, ay] = pt(0, 40), [bx, by] = pt(90, 40), [qx, qy] = pt(45, 40 * Math.SQRT2); g += `<path d="M${ax} ${ay} L${qx} ${qy} L${bx} ${by}" fill="none" stroke="${ORANGE}" stroke-width="4"/>`; }
      else if (split == null) g += arc(0, deg, 70, ORANGE, 5);
      if (split != null) { g += arc(0, split, 70, COL.blue, 6) + arc(split, deg, 95, COL.green, 6) + arc(0, deg, 120, '#888', 3, '9 6'); }
      const ray = (a, col, k) => { const [x, y] = pt(a, RAY); return `<line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="${col}" stroke-width="7" stroke-linecap="round"/>` + (k ? `<g class="tk-ray" data-r="${k}"><circle cx="${x}" cy="${y}" r="24" fill="#fff" stroke="${col}" stroke-width="5"/></g>` : ''); };
      g += ray(0, INK, 'base') + ray(deg, INK, 'arm');
      if (split != null) g += ray(split, '#555', 'split');
      g += `<circle cx="${cx}" cy="${cy}" r="9" fill="${INK}"/>`;
      f.view.innerHTML = svgOpen(900, 470) + g + '</svg>';
      const D = Math.round(deg);
      let out = `<span>${showDeg ? '<b>' + D + '°</b>' : hq(st, 'd', D + '°')}</span><span class="tk-small">It is ${/^[ao]/.test(type(D)) && shown(st, 't') ? 'an' : 'a'} ${hq(st, 't', type(D))}</span>`;
      if (split != null) { const a = Math.round(split), c = D - a; out += `<span><b style="color:${COL.blue}">${a}°</b> + <b style="color:${COL.green}">${c}°</b> = ${D}°</span>`; }
      f.out.innerHTML = out;
    }
    const angAt = p => { let a = Math.atan2(cy - p[1], p[0] - cx) * 180 / Math.PI - base; while (a < 0) a += 360; while (a >= 360) a -= 360; return a; };
    pointer(f.view, {
      start: (p, e) => { const r = e.target.closest && e.target.closest('[data-r]'); return r ? { k: r.getAttribute('data-r') } : null; },
      move: (d, p) => {
        const snapD = pro ? 1 : 5; let a = Math.round(angAt(p) / snapD) * snapD;
        if (d.k === 'arm') { deg = clamp(a || 360, 1, 360); if (split != null) split = clamp(split, 1, deg - 1); }
        else if (d.k === 'split') split = clamp(a, 1, deg - 1);
        else if (d.k === 'base') { base = (base + a) % 360; }
        st.rev = {}; draw();
      },
    });
    tapOut(f.out, st, draw);
    const nb = document.createElement('div'); nb.className = 'tk-numrow';
    [30, 45, 60, 90, 120, 135, 180].forEach(d => btn(nb, d + '°', () => { deg = d; if (split != null) split = clamp(split, 1, d - 1); st.rev = {}; draw(); }));
    f.btns.parentNode.insertBefore(nb, f.btns);
    const pb = btn(f.btns, pro ? 'Hide protractor' : 'Protractor', () => { pro = !pro; pb.textContent = pro ? 'Hide protractor' : 'Protractor'; base = 0; draw(); }, 'tk-main');
    const sp = btn(f.btns, split != null ? 'One angle' : 'Split into 2 angles', () => { split = split == null ? Math.round(deg / 2) : null; sp.textContent = split != null ? 'One angle' : 'Split into 2 angles'; draw(); });
    const hd = btn(f.btns, showDeg ? 'Hide degrees' : 'Show degrees', () => { showDeg = !showDeg; st.rev = {}; hd.textContent = showDeg ? 'Hide degrees' : 'Show degrees'; draw(); });
    btn(f.btns, 'Line up the base', () => { base = 0; draw(); });
    fields(f.row, [fld(st, 'deg', 'Angle (degrees)'), fld(st, 'split', 'Split at (degrees)')], () => { setup(); sp.textContent = split != null ? 'One angle' : 'Split into 2 angles'; });
    setup();
  }

  /* ================= 15. Decimal grid: tenths or hundredths, shade with 1 or 2 colors ================= */
  function decimalgrid(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ grid: 100 }, cfg, { rev: {} });
    let cells = [], paint = 1, down = false, mode = 0, reading = st.show !== 'hidden';
    const N = () => int(st.grid, 100) === 10 ? 10 : 100;
    function setup() {
      cells = new Array(N()).fill(0);
      const a = clamp(int(st.shaded, 0), 0, N()), c = clamp(int(st.shaded2, 0), 0, N() - a);
      for (let i = 0; i < a; i++) cells[i] = 1; for (let i = a; i < a + c; i++) cells[i] = 2; st.rev = {}; draw();
    }
    // the hundredths fill down the columns: cell i is column floor(i / 10), row i % 10 (so 3 tenths = 3 full columns)
    function draw() {
      const n = N(), S = 460, x0 = 220, y0 = 10; let g = '';
      for (let i = 0; i < n; i++) {
        const c = n === 10 ? i : Math.floor(i / 10), r = n === 10 ? 0 : i % 10, w = S / 10, h = n === 10 ? S : S / 10;
        g += `<rect class="tk-dc" data-c="${i}" x="${x0 + c * w}" y="${y0 + r * h}" width="${w}" height="${h}" fill="${cells[i] === 1 ? '#f5c518' : cells[i] === 2 ? '#7cb8f0' : '#fff'}" stroke="#555" stroke-width="1.5"/>`;
      }
      for (let k = 0; k <= 10; k++) g += `<line x1="${x0 + k * S / 10}" y1="${y0}" x2="${x0 + k * S / 10}" y2="${y0 + S}" stroke="${INK}" stroke-width="${k % 10 ? 2.5 : 4}"/>`;
      g += `<rect x="${x0}" y="${y0}" width="${S}" height="${S}" fill="none" stroke="${INK}" stroke-width="4"/>`;
      f.view.innerHTML = svgOpen(900, S + 20) + g + '</svg>';
      const a = cells.filter(v => v === 1).length, c = cells.filter(v => v === 2).length, t = a + c;
      const dec = k => n === 10 ? (k === 10 ? '1' : '0.' + k) : (k === 100 ? '1' : '0.' + String(k).padStart(2, '0'));
      const fr = k => k + '/' + n;
      const show = (key, s) => reading ? `<b>${esc(s)}</b>` : hq(st, key, s);
      let out = `<span>${show('f', fr(t))} = ${show('d', dec(t))}</span>`;
      if (c && a) out += `<span class="tk-small"><b style="color:#b8900a">${dec(a)}</b> + <b style="color:#2f6fbd">${dec(c)}</b> = ${show('s', dec(t))}</span>`;
      if (n === 100 && t % 10 === 0 && t) out += `<span class="tk-small">${t / 10}/10 = ${t}/100</span>`;
      f.out.innerHTML = out;
    }
    const v = f.view;
    v.addEventListener('pointerdown', e => {
      const c = e.target.closest && e.target.closest('[data-c]'); if (!c) return;
      const i = +c.getAttribute('data-c'); mode = cells[i] === paint ? 0 : paint; cells[i] = mode; down = true; st.rev = {}; draw();
      try { v.releasePointerCapture(e.pointerId); } catch (x) { } e.preventDefault();
    });
    v.addEventListener('pointermove', e => {
      if (!down) return; const el = document.elementFromPoint(e.clientX, e.clientY), c = el && el.closest && el.closest('[data-c]');
      if (c && v.contains(c)) { const i = +c.getAttribute('data-c'); if (cells[i] !== mode) { cells[i] = mode; draw(); } }
    });
    document.addEventListener('pointerup', () => { down = false; });
    tapOut(f.out, st, draw);
    const cb = btn(f.btns, 'Color: yellow', () => { paint = paint === 1 ? 2 : 1; cb.textContent = 'Color: ' + (paint === 1 ? 'yellow' : 'blue'); }, 'tk-main');
    btn(f.btns, '+ 1 tenth', () => { let k = 0; for (let i = 0; i < N() && k < N() / 10; i++) if (!cells[i]) { cells[i] = paint; k++; } draw(); });
    btn(f.btns, '+ 1 hundredth', () => { if (N() === 100) { const i = cells.indexOf(0); if (i >= 0) cells[i] = paint; draw(); } });
    const gb = btn(f.btns, N() === 100 ? 'Tenths grid' : 'Hundredths grid', () => { st.grid = N() === 100 ? 10 : 100; st.shaded = 0; st.shaded2 = 0; gb.textContent = N() === 100 ? 'Tenths grid' : 'Hundredths grid'; setup(); });
    const rb = btn(f.btns, reading ? 'Hide reading' : 'Show reading', () => { reading = !reading; st.rev = {}; rb.textContent = reading ? 'Hide reading' : 'Show reading'; draw(); });
    btn(f.btns, 'Clear', () => { cells = cells.map(() => 0); draw(); });
    fields(f.row, [fld(st, 'shaded', 'Shaded (yellow)'), fld(st, 'shaded2', 'Then (blue)'), fld(st, 'grid', 'Grid', 'sel', [[100, 'hundredths'], [10, 'tenths']])], () => setup());
    setup();
  }

  /* ================= 16. Line plot: tap above a mark to add an X ================= */
  function lineplot(b, cfg, fresh) {
    const f = frame(b), st = Object.assign(grade() === 'G4' || grade() === 'G5' ? { from: 0, to: 1, den: 8 } : { from: 0, to: 3, den: 2 }, cfg, { rev: {} });
    let counts = {}, showN = false, D, a, z;
    function setup() {
      a = num(st.from) || 0; z = num(st.to); if (!fin(z) || z <= a) z = a + 3; D = clamp(int(st.den, 1), 1, 16); if ((z - a) * D > 40) D = Math.max(1, Math.floor(40 / (z - a)));
      counts = {}; (Array.isArray(st.data) ? st.data : []).forEach(x => { const v = num(x); if (fin(v)) { const k = Math.round((v - a) * D); if (k >= 0 && k <= (z - a) * D) counts[k] = (counts[k] || 0) + 1; } });
      st.rev = {}; draw();
    }
    function draw() {
      const n = Math.round((z - a) * D), x0 = 70, W = 760, gap = W / n, base = 330, xs = Math.min(gap * 0.9, 28);
      let g = `<line x1="${x0 - 30}" y1="${base}" x2="${x0 + W + 30}" y2="${base}" stroke="${INK}" stroke-width="4"/><path d="M${x0 + W + 40} ${base} l-16 -9 v18z M${x0 - 40} ${base} l16 -9 v18z" fill="${INK}"/>`;
      for (let k = 0; k <= n; k++) {
        const x = x0 + k * gap, v = a + k / D, whole = Math.abs(v - Math.round(v)) < 1e-9;
        g += `<g class="tk-lp" data-k="${k}"><rect x="${x - gap / 2}" y="20" width="${gap}" height="${base - 14}" fill="transparent"/></g>`;
        g += `<line x1="${x}" y1="${base - (whole ? 16 : 10)}" x2="${x}" y2="${base + (whole ? 16 : 10)}" stroke="${INK}" stroke-width="${whole ? 3.5 : 2.5}"/>`;
        if (D <= 8 || whole || n <= 24) g += fracSVG(x, base + 46, v, D, gap < 34 ? 16 : 22);
        const c = counts[k] || 0;
        for (let j = 0; j < c; j++) g += T(x, base - 34 - j * (xs + 4), '✕', xs, '#c0392b');
        if (showN && c) g += T(x, base - 34 - c * (xs + 4) - 6, String(c), 20, '#2f6fbd');
      }
      if (st.title) g += T(450, 406, st.title, 22, '#555', 'middle', 400);
      f.view.innerHTML = svgOpen(900, st.title ? 422 : 400) + g + '</svg>';
      const tot = Object.values(counts).reduce((s, x) => s + x, 0);
      f.out.innerHTML = `<span class="tk-small">X marks: ${tot}</span>`;
    }
    let take = false;
    f.view.addEventListener('click', e => {
      const c = e.target.closest && e.target.closest('[data-k]'); if (!c) return; const k = +c.getAttribute('data-k');
      if (take) { if (counts[k]) counts[k]--; } else if ((counts[k] || 0) < 9) counts[k] = (counts[k] || 0) + 1;
      draw();
    });
    const tb = btn(f.btns, 'Mode: add X', () => { take = !take; tb.textContent = take ? 'Mode: take away X' : 'Mode: add X'; }, 'tk-main');
    const nb = btn(f.btns, 'Show counts', () => { showN = !showN; nb.textContent = showN ? 'Hide counts' : 'Show counts'; draw(); });
    btn(f.btns, 'Clear', () => { counts = {}; draw(); });
    fields(f.row, [fld(st, 'from', 'From'), fld(st, 'to', 'To'), fld(st, 'den', 'Parts in each whole (2, 4, 8)'), fld(st, 'data', 'Data (e.g. 1 1/2, 2, 2 1/4)', 'list'), fld(st, 'title', 'Label', 'text')], () => setup());
    setup();
  }

  /* ================= 17. Rule table (input / output) ================= */
  function parseRule(s) {
    const ops = []; const re = /([+\-−–×x*÷/])\s*(\d+(?:\.\d+)?)/g; let m;
    while ((m = re.exec(String(s || '')))) ops.push([m[1].replace(/[−–]/, '-').replace(/[x*]/, '×').replace('/', '÷'), +m[2]]);
    return ops;
  }
  const applyRule = (ops, v) => ops.reduce((x, [o, n]) => o === '+' ? x + n : o === '-' ? x - n : o === '×' ? x * n : n ? x / n : x, v);
  function ruletable(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ rule: '+ 3', inputs: [1, 2, 3, 4] }, cfg, { rev: {} });
    let hideRule = !!st.hideRule;
    function draw() {
      const ops = parseRule(st.rule), ins = (Array.isArray(st.inputs) ? st.inputs : [1, 2, 3, 4]).slice(0, 10), outs = Array.isArray(st.outputs) ? st.outputs : [];
      const ruleTxt = ops.map(o => o[0] + ' ' + o[1]).join(' then ') || '?';
      const n = ins.length, cw = Math.min(130, 700 / n), x0 = 160, y0 = 150;
      let g = `<rect x="300" y="12" width="300" height="96" rx="18" fill="#c9b3f0" stroke="${INK}" stroke-width="4"/>` +
        T(215, 60, 'IN', 30) + `<path d="M245 60h40" stroke="${INK}" stroke-width="5"/><path d="M297 60l-16 -10v20z" fill="${INK}"/>` +
        `<path d="M603 60h40" stroke="${INK}" stroke-width="5"/><path d="M655 60l-16 -10v20z" fill="${INK}"/>` + T(700, 60, 'OUT', 30);
      g += hideRule && !shown(st, 'rule') ? `<g class="tk-q" data-q="rule">${T(450, 60, 'Rule: ?', 34, ORANGE)}</g>` : `<g class="tk-q" data-q="rule">${T(450, 60, ruleTxt, fitSize(ruleTxt, 280, 40), INK)}</g>`;
      g += R(x0 - 140, y0, 140, 70, '#e6f4ea') + T(x0 - 70, y0 + 35, 'In', 28) + R(x0 - 140, y0 + 70, 140, 70, '#fff3c4') + T(x0 - 70, y0 + 105, 'Out', 28);
      ins.forEach((v, i) => {
        const x = x0 + i * cw, iv = num(v), given = outs[i] != null && outs[i] !== '?' ? outs[i] : null, ov = given != null ? given : fin(iv) ? Math.round(applyRule(ops, iv) * 1000) / 1000 : '?';
        g += R(x, y0, cw, 70, '#fff') + T(x + cw / 2, y0 + 35, String(v), fitSize(String(v), cw, 32));
        if (given != null) g += R(x, y0 + 70, cw, 70, '#fff') + T(x + cw / 2, y0 + 105, String(ov), fitSize(String(ov), cw, 32));
        else { const on = shown(st, 'o' + i); g += `<g class="tk-q" data-q="o${i}">${R(x, y0 + 70, cw, 70, '#fff', on ? '' : 'stroke-dasharray="8 5"')}${T(x + cw / 2, y0 + 105, on ? String(ov) : '?', fitSize(String(ov), cw, 32), on ? GREEN : ORANGE)}</g>`; }
      });
      f.view.innerHTML = svgOpen(900, 310) + g + '</svg>';
      f.out.innerHTML = '';
    }
    f.view.addEventListener('click', e => { const q = e.target.closest && e.target.closest('[data-q]'); if (!q) return; const k = q.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); });
    btn(f.btns, 'Next ▶', () => { const n = (st.inputs || []).length; for (let i = 0; i < n; i++) if (!shown(st, 'o' + i)) { st.rev['o' + i] = true; break; } draw(); }, 'tk-main');
    btn(f.btns, 'Show all', () => { st.all = !st.all; if (!st.all) st.rev = {}; draw(); });
    btn(f.btns, '+ Column', () => { const a = (st.inputs || []).map(num).filter(fin); const d = a.length > 1 ? a[a.length - 1] - a[a.length - 2] : 1; if (a.length < 10) st.inputs = (st.inputs || []).concat([a.length ? a[a.length - 1] + d : 1]); draw(); });
    const hb = btn(f.btns, hideRule ? 'Show rule' : 'Hide rule', () => { hideRule = !hideRule; hb.textContent = hideRule ? 'Show rule' : 'Hide rule'; st.rev.rule = false; draw(); });
    fields(f.row, [fld(st, 'rule', 'Rule (× 4, + 3, × 2 + 1)', 'text'), fld(st, 'inputs', 'In', 'list'), fld(st, 'outputs', 'Out (blank or ? to find)', 'list')], () => { st.rev = {}; draw(); });
    draw();
  }

  /* ================= 18. Convert units: a conversion table ================= */
  const CONV = [['ft-in', 'feet', 'inches', 12], ['yd-ft', 'yards', 'feet', 3], ['yd-in', 'yards', 'inches', 36], ['mi-ft', 'miles', 'feet', 5280], ['lb-oz', 'pounds', 'ounces', 16],
    ['gal-qt', 'gallons', 'quarts', 4], ['qt-pt', 'quarts', 'pints', 2], ['pt-c', 'pints', 'cups', 2], ['gal-c', 'gallons', 'cups', 16], ['m-cm', 'meters', 'centimeters', 100],
    ['km-m', 'kilometers', 'meters', 1000], ['cm-mm', 'centimeters', 'millimeters', 10], ['kg-g', 'kilograms', 'grams', 1000], ['l-ml', 'liters', 'milliliters', 1000],
    ['h-min', 'hours', 'minutes', 60], ['min-s', 'minutes', 'seconds', 60], ['d-h', 'days', 'hours', 24], ['wk-d', 'weeks', 'days', 7]];
  function convert(b, cfg, fresh) {
    const title = String((window.LESSON || {}).title || '');
    const guess = /capacity|cup|quart|gallon/i.test(title) ? 'gal-qt' : /weight|pound|ounce/i.test(title) ? 'lb-oz' : /mass|gram/i.test(title) ? 'kg-g' : /time|minute|hour/i.test(title) ? 'h-min' : /metric|meter|centimet/i.test(title) ? 'm-cm' : 'ft-in';
    const f = frame(b), st = Object.assign({ pair: guess, rows: [1, 2, 3, 4] }, cfg, { rev: {} });
    function cur() {
      const p = CONV.find(c => c[0] === st.pair) || CONV[0];
      return { big: st.from || p[1], small: st.to || p[2], k: num(st.factor) || p[3] };
    }
    function draw() {
      const c = cur(), rows = (Array.isArray(st.rows) ? st.rows : [1, 2, 3, 4]).slice(0, 8), x = 230, w = 220, h = 62;
      let g = T(450, 34, `1 ${c.big.replace(/s$/, '')} = ${c.k} ${c.small}`, 32, '#5b3c9e');
      g += R(x, 70, w, h, '#e6f4ea') + T(x + w / 2, 70 + h / 2, c.big, fitSize(c.big, w, 28)) + R(x + w, 70, w, h, '#fff3c4') + T(x + w + w / 2, 70 + h / 2, c.small, fitSize(c.small, w, 28));
      rows.forEach((v, i) => {
        const y = 70 + (i + 1) * h, val = num(v), out = fin(val) ? Math.round(val * c.k * 1000) / 1000 : '?', on = shown(st, 'r' + i);
        g += R(x, y, w, h, '#fff') + T(x + w / 2, y + h / 2, String(v), 30);
        g += `<g class="tk-q" data-q="r${i}">${R(x + w, y, w, h, '#fff', on ? '' : 'stroke-dasharray="8 5"')}${T(x + w * 1.5, y + h / 2, on ? out.toLocaleString('en-US') : '?', 30, on ? GREEN : ORANGE)}</g>`;
        g += T(x + 2 * w + 60, y + h / 2, '× ' + c.k, 22, '#888', 'start', 400);
      });
      f.view.innerHTML = svgOpen(900, 70 + (rows.length + 1) * h + 12) + g + '</svg>';
      f.out.innerHTML = '';
    }
    f.view.addEventListener('click', e => { const q = e.target.closest && e.target.closest('[data-q]'); if (!q) return; const k = q.getAttribute('data-q'); st.rev[k] = !st.rev[k]; draw(); });
    btn(f.btns, 'Next ▶', () => { const n = (st.rows || []).length; for (let i = 0; i < n; i++) if (!shown(st, 'r' + i)) { st.rev['r' + i] = true; break; } draw(); }, 'tk-main');
    btn(f.btns, 'Show all', () => { st.all = !st.all; if (!st.all) st.rev = {}; draw(); });
    const sel = document.createElement('select'); sel.className = 'tk-sel';
    CONV.forEach(c => { const o = document.createElement('option'); o.value = c[0]; o.textContent = `${c[1]} → ${c[2]}`; sel.appendChild(o); });
    sel.value = CONV.some(c => c[0] === st.pair) ? st.pair : 'ft-in';
    sel.onchange = () => { st.pair = sel.value; st.from = st.to = st.factor = null; st.rev = {}; draw(); }; f.btns.appendChild(sel);
    fields(f.row, [fld(st, 'rows', 'Rows', 'list'), fld(st, 'from', 'Big unit', 'text'), fld(st, 'to', 'Small unit', 'text'), fld(st, 'factor', 'Times')], () => { st.rev = {}; draw(); });
    draw();
  }

  /* ================= 19. Turns: an arrow (or a character) on a centre point; quarter, half, three-quarter, full turns ================= */
  // shared by turns and gridmap: a character drawn facing up, centred on 0,0, about `s` across
  const DIRS = ['up', 'right', 'down', 'left'];
  const DIR_ALIAS = { up: 0, north: 0, n: 0, right: 1, east: 1, e: 1, down: 2, south: 2, s: 2, left: 3, west: 3, w: 3 };
  const dirOf = (v, d) => { if (fin(num(v))) return ((Math.round(num(v) / 90) % 4) + 4) % 4; const k = DIR_ALIAS[String(v == null ? '' : v).trim().toLowerCase()]; return k == null ? d : k; };
  // plain shapes for the grid map (drawn in a 100 box like the picture counters), and one lookup for both
  const SHAPE_ICON = {
    circle: c => `<circle cx="50" cy="50" r="38" fill="${c}" stroke="${INK}" stroke-width="5"/>`,
    square: c => `<rect x="14" y="14" width="72" height="72" fill="${c}" stroke="${INK}" stroke-width="5"/>`,
    triangle: c => `<path d="M50 10 L90 84 L10 84 Z" fill="${c}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>`,
    heart: c => `<path d="M50 86 C20 64 8 46 14 30 C20 14 42 12 50 30 C58 12 80 14 86 30 C92 46 80 64 50 86 Z" fill="${c}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>`,
  };
  // pictures drawn side-on, facing right (car) or left (fish): turned so that they face up, the way the character faces
  const SIDE_ON = { car: -90, fish: 90 };
  const SHAPE_COL = { circle: 'blue', square: 'red', triangle: 'green', heart: 'pink' };
  const PIC = k => { k = String(k == null ? '' : k).toLowerCase(); return SHAPE_ICON[k] ? (c => SHAPE_ICON[k](colOf(c || SHAPE_COL[k]))) : ICON[k] ? (c => ICON[k](colOf(c || KIND_COL[k]))) : null; };
  function charSVG(kind, s, col) {
    const k = s / 100;
    if (kind === 'arrow') {
      const c = col || '#e5484d';
      return `<g transform="scale(${k})"><path d="M-16 34 L-16 -78 L-48 -78 L0 -150 L48 -78 L16 -78 L16 34 Z" fill="${c}" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>` +
        `<circle cx="0" cy="0" r="22" fill="#fff" stroke="${INK}" stroke-width="6"/><circle cx="0" cy="0" r="8" fill="${INK}"/></g>`;
    }
    if (kind === 'bot' || (!ICON[kind] && !SHAPE_ICON[kind])) {
      // a friendly round bug, looking the way it faces (eyes and a pointed nose at the top)
      const c = col || '#2fb36b';
      return `<g transform="scale(${k})"><path d="M0 -62 L20 -40 L-20 -40 Z" fill="${ORANGE}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>` +
        `<circle cx="0" cy="4" r="44" fill="${c}" stroke="${INK}" stroke-width="5"/>` +
        `<path d="M0 -38 L0 46" stroke="${INK}" stroke-width="3" opacity=".35"/>` +
        `<circle cx="-16" cy="-18" r="12" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="16" cy="-18" r="12" fill="#fff" stroke="${INK}" stroke-width="3"/>` +
        `<circle cx="-16" cy="-22" r="5" fill="${INK}"/><circle cx="16" cy="-22" r="5" fill="${INK}"/>` +
        `<path d="M-12 14 q12 10 24 0" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round"/></g>`;
    }
    // a shape: no pointer (it does not face a way); a picture (teddy, car, ...) with a red pointer above its head showing which way it faces
    if (SHAPE_ICON[kind]) return `<g transform="scale(${k}) translate(-46 -46) scale(.92)">${PIC(kind)(col)}</g>`;
    return `<g transform="scale(${k})"><path d="M-20 -54 L0 -82 L20 -54 Z" fill="#e5484d" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>` +
      `<g transform="${SIDE_ON[kind] ? `rotate(${SIDE_ON[kind]}) ` : ''}translate(-46 -46) scale(.92)">${ICON[kind](colOf(col || KIND_COL[kind] || 'brown'))}</g></g>`;
  }
  const TURN_NAME = ['no turn', 'quarter turn', 'half turn', 'three-quarter turn', 'full turn'];
  const turnName = q => q <= 4 ? TURN_NAME[q] : q % 4 === 0 ? (q / 4) + ' full turns' : q + ' quarter turns';
  const wayWord = (cw, anti) => cw ? 'clockwise' : (anti ? 'anticlockwise' : 'counterclockwise');
  function quarters(v) {
    if (fin(num(v))) return clamp(Math.round(num(v)), 0, 8);
    const s = String(v || '').toLowerCase();
    return /three|3\/4|¾|270/.test(s) ? 3 : /half|1\/2|½|180/.test(s) ? 2 : /full|whole|360/.test(s) ? 4 : /quarter|1\/4|¼|90/.test(s) ? 1 : 0;
  }
  function turns(b, cfg, fresh) {
    const f = frame(b), st = Object.assign({ start: 'up', char: 'arrow' }, cfg, { rev: {} });
    const CX = 450, CY = 300, RT = 205;
    let start, ang, ghost = true, last = null, net = 0, busy = null, hideName = !!st.hide;
    const anti = /anti/i.test(String(st.dir || '')) || !!st.anti;
    const ccwOK = st.ways !== 'clockwise' && st.ways !== false;
    const word = h => { const a = Array.isArray(st.around) ? st.around[((h % 4) + 4) % 4] : null; return a ? 'the ' + a : DIRS[((h % 4) + 4) % 4]; };
    const pt = (deg, r) => [CX + r * Math.sin(deg * Math.PI / 180), CY - r * Math.cos(deg * Math.PI / 180)];
    function board() {
      let g = `<circle cx="${CX}" cy="${CY}" r="${RT}" fill="#f4f8fc" stroke="#c9d6e3" stroke-width="4" stroke-dasharray="14 10"/>`;
      for (let i = 0; i < 4; i++) { const [x, y] = pt(i * 90, RT); g += `<circle cx="${x}" cy="${y}" r="9" fill="#9fb3c8"/>`; }
      if (Array.isArray(st.around)) st.around.slice(0, 4).forEach((w, i) => {
        if (!w) return; const [x, y] = pt(i * 90, RT + 52), pic = ICON[String(w).toLowerCase()];
        if (pic) { g += `<g transform="translate(${x - 34} ${y - 34}) scale(.68)">${pic(colOf(KIND_COL[String(w).toLowerCase()] || 'red'))}</g>`; return; }
        const s = String(w), wpx = Math.max(90, s.length * 15 + 26);
        g += `<rect x="${x - wpx / 2}" y="${y - 22}" width="${wpx}" height="44" rx="10" fill="#fff8dc" stroke="#b8900a" stroke-width="3"/>` + T(x, y, s, 24);
      });
      return g;
    }
    function draw() {
      f.view.innerHTML = svgOpen(900, 600) + board() +
        `<g class="tk-tarc"></g><g class="tk-tghost" style="transform:translate(${CX}px,${CY}px) rotate(${start * 90}deg)">${charSVG(st.char, st.char === 'arrow' ? 120 : 190, '#9aa5b1')}</g>` +
        `<g class="tk-tchar" style="transform:translate(${CX}px,${CY}px) rotate(${ang}deg)">${charSVG(st.char, st.char === 'arrow' ? 120 : 190)}</g></svg>`;
      paint(0);
    }
    // the blue (clockwise) or purple (counterclockwise) arrow around the last turn, with its quarter turns counted 1, 2, 3
    function arcSVG() {
      if (!last || !last.q) return '';
      const col = last.cw ? '#2f6fbd' : '#8e44ad', r = 150, a0 = last.from, sweep = (last.cw ? 1 : -1) * last.q * 90;
      const a1 = a0 + sweep - (last.cw ? 9 : -9), [x0, y0] = pt(a0, r);
      let d = `M${x0} ${y0}`;
      for (let k = 1; k <= 24; k++) { const [x, y] = pt(a0 + (a1 - a0) * k / 24, r); d += ` L${x.toFixed(1)} ${y.toFixed(1)}`; }
      const [hx, hy] = pt(a0 + sweep, r), [bx, by] = pt(a1, r), ux = hx - bx, uy = hy - by, L = Math.hypot(ux, uy) || 1, nx = -uy / L * 16, ny = ux / L * 16;
      let g = `<path d="${d}" fill="none" stroke="${col}" stroke-width="9" stroke-linecap="round"/>` +
        `<path d="M${hx + ux / L * 8} ${hy + uy / L * 8} L${bx + nx} ${by + ny} L${bx - nx} ${by - ny} Z" fill="${col}"/>`;
      if (last.q > 1) for (let k = 1; k <= last.q; k++) { const [x, y] = pt(a0 + (last.cw ? 1 : -1) * (k * 90 - 45), r + 34); g += `<circle cx="${x}" cy="${y}" r="17" fill="#fff" stroke="${col}" stroke-width="3"/>` + T(x, y, String(k), 20, col); }
      return g;
    }
    function paint(ms) {
      const c = f.view.querySelector('.tk-tchar'), gh = f.view.querySelector('.tk-tghost'), arc = f.view.querySelector('.tk-tarc');
      if (!c) return;
      c.style.transition = ms ? `transform ${ms}ms ease-in-out` : 'none';
      c.style.transform = `translate(${CX}px,${CY}px) rotate(${ang}deg)`;
      gh.style.display = ghost ? '' : 'none';
      clearTimeout(busy);
      const fin2 = () => { busy = null; arc.innerHTML = arcSVG(); readout(); };
      if (ms) { arc.innerHTML = ''; readout(true); busy = setTimeout(fin2, ms + 30); } else fin2();
    }
    function readout(moving) {
      const h = Math.round(ang / 90), faces = `<span class="tk-small">It faces <b class="tk-word">${esc(word(h))}</b></span>`;
      if (moving) { f.out.innerHTML = `<span class="tk-small">Turning…</span>`; return; }
      if (!last) { f.out.innerHTML = `<span class="tk-small">Start: it faces <b class="tk-word">${esc(word(start))}</b></span>`; return; }
      const name = turnName(last.q), way = last.q ? wayWord(last.cw, anti) : '';
      // hidden: one "?" box for the turn and its way (tap to show both)
      if (hideName && !shown(st, 'n')) { f.out.innerHTML = `<span>The turn: ${hq(st, 'n', '')}</span>` + faces; return; }
      let o = `<span class="tk-tag${hideName ? ' tk-hq on' : ''}"${hideName ? ' data-q="n"' : ''}>${esc(name)}</span>` +
        (way ? `<span class="tk-tway ${last.cw ? 'cw' : 'ccw'}">${last.cw ? '↻' : '↺'} ${esc(way)}</span>` : '') + faces;
      const n = ((Math.round((ang - start * 90) / 90) % 4) + 4) % 4;
      if (net > 1) o += `<span class="tk-small">From the start: ${n === 0 ? 'back where it started' : 'a ' + turnName(n) + ' clockwise' + (n !== 2 ? ' (or a ' + turnName(4 - n) + ' ' + wayWord(false, anti) + ')' : '')}</span>`;
      f.out.innerHTML = o;
    }
    function turn(q, cw) {
      const from = ang; ang += (cw ? 1 : -1) * q * 90; last = { q, cw, from }; net++; st.rev = {};
      paint(q === 4 ? 1500 : q === 3 ? 1200 : q === 2 ? 950 : 650);
    }
    function setup() {
      start = dirOf(st.start, 0); ang = start * 90; last = null; net = 0; st.rev = {};
      const q = quarters(st.turn), cw = !/counter|anti|ccw|left/i.test(String(st.dir || ''));
      if (q && st.end) { last = { q, cw, from: ang }; ang += (cw ? 1 : -1) * q * 90; net = 1; }
      draw();
    }
    pointer(f.view, {
      start: (p, e) => (e.target.closest && e.target.closest('.tk-tchar')) && !busy ? { a0: ang, prev: Math.atan2(p[0] - CX, CY - p[1]) * 180 / Math.PI, acc: 0 } : null,
      move: (d, p) => {
        const a = Math.atan2(p[0] - CX, CY - p[1]) * 180 / Math.PI; let da = a - d.prev; if (da > 180) da -= 360; if (da < -180) da += 360;
        d.prev = a; d.acc += da; ang = d.a0 + d.acc;
        const c = f.view.querySelector('.tk-tchar'); c.style.transition = 'none'; c.style.transform = `translate(${CX}px,${CY}px) rotate(${ang}deg)`;
      },
      end: (d, moved) => {
        if (!moved) return;
        const q = Math.round(d.acc / 90); ang = d.a0 + q * 90;
        if (q) { last = { q: Math.abs(q), cw: q > 0, from: d.a0 }; net++; st.rev = {}; }
        paint(200);
      },
    });
    tapOut(f.out, st, () => readout());
    const row = (cw) => {
      const r = document.createElement('div'); r.className = 'tk-numrow tk-trow ' + (cw ? 'cw' : 'ccw');
      const lab = document.createElement('span'); lab.className = 'tk-trl'; lab.textContent = (cw ? '↻ ' : '↺ ') + wayWord(cw, anti); r.appendChild(lab);
      [[1, 'Quarter turn'], [2, 'Half turn'], [3, 'Three-quarter turn'], [4, 'Full turn']].forEach(([q, l]) => btn(r, l, () => turn(q, cw)));
      f.btns.parentNode.insertBefore(r, f.btns);
    };
    row(true); if (ccwOK) row(false);
    if (quarters(st.turn)) btn(f.btns, '▶ Show the turn', () => { setup0(); setTimeout(() => turn(quarters(st.turn), !/counter|anti|ccw|left/i.test(String(st.dir || ''))), 60); }, 'tk-main');
    const setup0 = () => { const e = st.end; st.end = false; setup(); st.end = e; };
    btn(f.btns, '⟲ Back to start', () => setup0());
    const gb = btn(f.btns, 'Hide start', () => { ghost = !ghost; gb.textContent = ghost ? 'Hide start' : 'Show start'; paint(0); });
    const hb = btn(f.btns, hideName ? 'Show turn name' : 'Hide turn name', () => { hideName = !hideName; st.rev = {}; hb.textContent = hideName ? 'Show turn name' : 'Hide turn name'; readout(); });
    const dsel = [['up', 'up'], ['right', 'right'], ['down', 'down'], ['left', 'left']];
    fields(f.row, [fld(st, 'start', 'Start facing', 'sel', dsel),
      fld(st, 'char', 'Picture', 'sel', [['arrow', 'arrow'], ['bot', 'bug'], ['teddy', 'teddy'], ['car', 'car'], ['fish', 'fish']]),
      fld(st, 'around', 'Things around (up, right, down, left)', 'list')], () => setup());
    setup();
  }

  /* ================= 20. Grid map: move a character on a grid (forwards / turns, or up / down / left / right); coordinates ================= */
  // [x, y] pairs from [[1, 2], ...], "1,2; 3,1", or {x, y}
  function pairs(v) {
    if (v == null || v === '') return [];
    if (typeof v === 'string') return v.split(/;|\)\s*,?\s*\(/).map(s => s.replace(/[()]/g, '').split(/[ ,]+/).filter(Boolean).map(Number)).filter(p => p.length >= 2 && fin(p[0]) && fin(p[1]));
    if (Array.isArray(v) && v.length >= 2 && !Array.isArray(v[0]) && fin(num(v[0])) && fin(num(v[1])) && (v.length === 2 || typeof v[2] === 'string')) return [[num(v[0]), num(v[1]), v[2]]];
    return (Array.isArray(v) ? v : [v]).map(p => Array.isArray(p) ? [num(p[0]), num(p[1]), p[2]] : p && typeof p === 'object' ? [num(p.x != null ? p.x : (p.at || [])[0]), num(p.y != null ? p.y : (p.at || [])[1]), p.label || p.obj] : null)
      .filter(p => p && fin(p[0]) && fin(p[1]));
  }
  // a route "2 forwards, turn right, 1 forwards" or "3 right, 2 up" (or a list) as single moves
  function parseRoute(r) {
    const out = [];
    (Array.isArray(r) ? r : String(r || '').split(/[,;]|\bthen\b/i)).forEach(s => {
      s = String(s).trim().toLowerCase(); if (!s) return;
      let m = s.match(/turn\s*(left|right)|quarter turn\s*(clockwise|counter|anti)/);
      if (m) { out.push(m[1] === 'left' || (m[2] && m[2] !== 'clockwise') ? 'L' : 'R'); return; }
      m = s.match(/(\d+)?\s*(?:squares?|steps?)?\s*(forwards?|backwards?|up|down|left|right)/);
      if (!m) return;
      const n = clamp(m[1] ? +m[1] : 1, 1, 20), w = m[2].replace(/s$/, '');
      for (let i = 0; i < n; i++) out.push(w === 'forward' ? 'f' : w === 'backward' ? 'b' : w);
    });
    return out;
  }
  function gridmap(b, cfg, fresh) {
    const coordG = /^G[3-9]/.test(grade());
    const f = frame(b), st = Object.assign({ coords: coordG, char: 'bot' }, cfg, { rev: {} });
    let C, Rr, pts, cellS, bx, by, W, H, x, y, h, ang, log, hist, trail, marks, mode, busy = null, hideMoves = !!st.hide, msgT = null;
    const coords = () => !!st.coords, noChar = () => st.char === 'none' || st.char === false, rot = () => SHAPE_ICON[st.char] ? 0 : ang;
    let showPts = false;
    function setup() {
      const n = int(st.size, coords() ? (/^G5/.test(grade()) ? 10 : 8) : 5);
      C = clamp(int(st.cols, n), 1, 15); Rr = clamp(int(st.rows, n), 1, 15);
      mode = st.mode === 'arrows' || st.mode === 'turns' ? st.mode : (coords() ? 'arrows' : 'turns');
      const s0 = pairs(st.start)[0] || [0, 0];
      const mx = coords() ? C : C - 1, my = coords() ? Rr : Rr - 1;
      st._s = [clamp(Math.round(s0[0]), 0, mx), clamp(Math.round(s0[1]), 0, my)];
      x = st._s[0]; y = st._s[1]; h = dirOf(st.face, coords() ? 1 : 0); ang = h * 90;
      log = []; hist = []; trail = [[x, y]]; marks = []; st.rev = {};
      // board size: fit about 640 by 520
      const pad = coords() ? 70 : 20;
      cellS = Math.floor(Math.min(110, 680 / (coords() ? C : C), 540 / (coords() ? Rr : Rr)));
      const gw = cellS * C, gh = cellS * Rr; W = Math.max(900, gw + pad * 2 + 20); H = gh + (coords() ? 120 : 50);
      bx = (W - gw) / 2 + (coords() ? 10 : 0); by = coords() ? 56 : 25;
      // plot: true hides all the items (they are the points to plot); toPlot: hidden points to plot beside items that stay shown
      const its = pairs(st.items || st.points), tp = pairs(st.toPlot);
      pts = { obst: pairs(st.obstacles), items: st.plot ? [] : its, hidden: st.plot ? its.concat(tp) : tp, goal: pairs(st.goal)[0] || null };
      draw();
    }
    const at = (px, py) => coords() ? [bx + px * cellS, by + (Rr - py) * cellS] : [bx + (px + 0.5) * cellS, by + (Rr - 1 - py + 0.5) * cellS];
    const inside = (px, py) => coords() ? px >= 0 && py >= 0 && px <= C && py <= Rr : px >= 0 && py >= 0 && px < C && py < Rr;
    const blocked = (px, py) => !inside(px, py) || pts.obst.some(o => o[0] === px && o[1] === py);
    const cellAt = p => coords() ? [Math.round((p[0] - bx) / cellS), Rr - Math.round((p[1] - by) / cellS)] : [Math.floor((p[0] - bx) / cellS), Rr - 1 - Math.floor((p[1] - by) / cellS)];
    const VEC = [[0, 1], [1, 0], [0, -1], [-1, 0]];
    function itemSVG(it, big) {
      const [cx, cy] = at(it[0], it[1]), lab = it[2], s = cellS * (big ? 0.8 : 0.7);
      if (lab && PIC(lab)) return `<g transform="translate(${cx - s / 2} ${cy - s / 2}) scale(${s / 100})">${PIC(lab)()}</g>`;
      if (coords()) return `<path d="M${cx - 10} ${cy - 10} L${cx + 10} ${cy + 10} M${cx + 10} ${cy - 10} L${cx - 10} ${cy + 10}" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/>` + (lab ? T(cx + 14, cy - 18, String(lab), 24, '#c0392b', 'start') : '');
      // a word (a place on a map: house, pond, school) is a card; a letter or number is a blue counter
      if (lab && String(lab).length > 2) { const w = cellS * 0.94, hh = Math.min(cellS * 0.5, 44); return `<rect x="${cx - w / 2}" y="${cy - hh / 2}" width="${w}" height="${hh}" rx="8" fill="#fff8dc" stroke="#b8900a" stroke-width="3"/>` + T(cx, cy, String(lab), fitSize(String(lab), w, Math.min(24, hh * 0.6))); }
      return `<circle cx="${cx}" cy="${cy}" r="${s * 0.32}" fill="#3b7dd8" stroke="${INK}" stroke-width="3"/>` + (lab ? T(cx, cy, String(lab), Math.min(26, s * 0.4), '#fff') : '');
    }
    function star(cx, cy, r, fill) {
      let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; d += (i ? 'L' : 'M') + (cx + rr * Math.cos(a)).toFixed(1) + ' ' + (cy + rr * Math.sin(a)).toFixed(1); }
      return `<path d="${d}Z" fill="${fill}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>`;
    }
    function board() {
      let g = '';
      const gw = cellS * C, gh = cellS * Rr;
      if (coords()) {
        g += `<rect x="${bx}" y="${by}" width="${gw}" height="${gh}" fill="#fbfdff"/>`;
        for (let i = 0; i <= C; i++) g += `<line x1="${bx + i * cellS}" y1="${by}" x2="${bx + i * cellS}" y2="${by + gh}" stroke="#b7c7d8" stroke-width="2"/>`;
        for (let j = 0; j <= Rr; j++) g += `<line x1="${bx}" y1="${by + j * cellS}" x2="${bx + gw}" y2="${by + j * cellS}" stroke="#b7c7d8" stroke-width="2"/>`;
        // axes with arrows, numbers on the lines
        g += `<line x1="${bx}" y1="${by + gh}" x2="${bx + gw + 26}" y2="${by + gh}" stroke="${COL.blue}" stroke-width="5"/><path d="M${bx + gw + 38} ${by + gh} l-16 -9 v18z" fill="${COL.blue}"/>`;
        g += `<line x1="${bx}" y1="${by + gh}" x2="${bx}" y2="${by - 22}" stroke="#c0392b" stroke-width="5"/><path d="M${bx} ${by - 34} l-9 16 h18z" fill="#c0392b"/>`;
        g += T(bx + gw + 34, by + gh + 28, 'x', 30, COL.blue) + T(bx + 28, by - 34, 'y', 30, '#c0392b');
        const fs = clamp(cellS * 0.42, 15, 24);
        for (let i = 0; i <= C; i++) g += T(bx + i * cellS, by + gh + 22, String(i), fs, COL.blue);
        for (let j = 1; j <= Rr; j++) g += T(bx - 20, by + (Rr - j) * cellS, String(j), fs, '#c0392b', 'end');
        marks.forEach(m => { g += itemSVG([m[0], m[1], ''], false); const [cx, cy] = at(m[0], m[1]); g += T(cx + 12, cy + 22, `(${m[0]}, ${m[1]})`, 18, '#c0392b', 'start', 700); });
      } else {
        for (let i = 0; i < C; i++) for (let j = 0; j < Rr; j++) g += `<rect x="${bx + i * cellS}" y="${by + j * cellS}" width="${cellS}" height="${cellS}" fill="${(i + j) % 2 ? '#eef6e8' : '#f7fbf3'}" stroke="#8fae7e" stroke-width="2"/>`;
        g += `<rect x="${bx}" y="${by}" width="${gw}" height="${gh}" fill="none" stroke="${INK}" stroke-width="4"/>`;
      }
      // start marker (none on a picture grid with no character)
      const [sx, sy] = at(st._s[0], st._s[1]), q = cellS * 0.46;
      if (!noChar()) {
      g += coords() ? `<circle cx="${sx}" cy="${sy}" r="${q * 0.7}" fill="none" stroke="${GREEN}" stroke-width="4" stroke-dasharray="7 5"/>`
        : `<rect x="${sx - q}" y="${sy - q}" width="${q * 2}" height="${q * 2}" rx="8" fill="#c8f0d2" stroke="${GREEN}" stroke-width="3"/>`;
      g += (coords() ? T(sx + 8, sy - q * 0.95, 'Start', clamp(cellS * 0.26, 14, 18), GREEN, 'start') : T(sx, sy + q - 12, 'Start', clamp(cellS * 0.2, 12, 18), GREEN));
      }
      pts.obst.forEach(o => { if (!inside(o[0], o[1])) return; const [ox, oy] = at(o[0], o[1]), r = cellS * 0.42; g += `<g><rect x="${ox - r}" y="${oy - r}" width="${2 * r}" height="${2 * r}" rx="8" fill="#8d8d8d" stroke="${INK}" stroke-width="3"/><path d="M${ox - r} ${oy} h${2 * r} M${ox} ${oy - r} v${r} M${ox - r / 2} ${oy} v${r} M${ox + r / 2} ${oy} v${r}" stroke="#5c5c5c" stroke-width="3"/></g>`; });
      pts.items.forEach(it => { g += itemSVG(it, true); });
      if (showPts) pts.hidden.forEach(it => { g += itemSVG(it, true); });
      else marks.forEach(m => { const it = pts.hidden.find(i => i[0] === m[0] && i[1] === m[1] && i[2]); if (it) { const [cx, cy] = at(m[0], m[1]); g += T(cx + 14, cy - 18, String(it[2]), 24, GREEN, 'start'); } });
      if (pts.goal) {
        const [gx, gy] = at(pts.goal[0], pts.goal[1]), k = pts.goal[2] && PIC(pts.goal[2]);
        g += `<g class="tk-goal">${k ? itemSVG(pts.goal, true) : star(gx, gy, cellS * 0.38, '#f5c518')}</g>`;
      }
      return g;
    }
    function trailSVG() {
      if (trail.length < 2) return '';
      return `<polyline points="${trail.map(p => at(p[0], p[1]).join(',')).join(' ')}" fill="none" stroke="${ORANGE}" stroke-width="${clamp(cellS * 0.09, 4, 8)}" stroke-dasharray="12 8" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>`;
    }
    function routeSVG() {
      if (!st.showRoute || !st.route) return '';
      let px = st._s[0], py = st._s[1], hh = dirOf(st.face, coords() ? 1 : 0); const P = [[px, py]];
      parseRoute(st.route).forEach(m => {
        if (m === 'L' || m === 'R') { hh = (hh + (m === 'R' ? 1 : 3)) % 4; return; }
        const v = m === 'f' ? VEC[hh] : m === 'b' ? VEC[(hh + 2) % 4] : VEC[DIRS.indexOf(m)]; px += v[0]; py += v[1]; P.push([px, py]);
      });
      return `<polyline points="${P.map(p => at(p[0], p[1]).join(',')).join(' ')}" fill="none" stroke="#8e44ad" stroke-width="${clamp(cellS * 0.12, 5, 10)}" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>`;
    }
    function draw() {
      const [cx, cy] = at(x, y);
      f.view.innerHTML = svgOpen(W, H) + board() + routeSVG() + `<g class="tk-gtrail">${trailSVG()}</g>` +
        (noChar() ? '' : `<g class="tk-gchar" style="transform:translate(${cx}px,${cy}px) rotate(${rot()}deg)"><g class="tk-gin">${charSVG(st.char || 'bot', cellS * (coords() ? 0.85 : 0.78))}</g></g>`) + '</svg>';
      readout();
    }
    function place(ms) {
      const c = f.view.querySelector('.tk-gchar'); if (!c) { if (!noChar()) draw(); return; }
      const [cx, cy] = at(x, y);
      c.style.transition = ms ? `transform ${ms}ms ease-in-out` : 'none';
      c.style.transform = `translate(${cx}px,${cy}px) rotate(${rot()}deg)`;
      f.view.querySelector('.tk-gtrail').innerHTML = trailSVG();
      readout();
    }
    // the moves so far, joined: "2 forwards, turn right, 1 forwards" or "3 right, 2 up"
    function movesText() {
      const parts = [];
      log.forEach(m => { const l = parts[parts.length - 1]; if (l && l.m === m && m !== 'L' && m !== 'R') l.n++; else parts.push({ m, n: 1 }); });
      return parts.map(p => p.m === 'L' ? 'turn left' : p.m === 'R' ? 'turn right' : p.m === 'f' ? p.n + ' forwards' : p.m === 'b' ? p.n + ' backwards' : p.n + ' ' + p.m).join(', ');
    }
    function readout(msg) {
      if (noChar() && !coords()) { f.out.innerHTML = ''; return; }
      if (noChar()) {
        f.out.innerHTML = marks.length ? `<span>Plotted: <b class="tk-word">${marks.map(m => `(${m[0]}, ${m[1]})`).join(', ')}</b></span>` : '<span class="tk-small">Tap a point where 2 lines cross to plot it.</span>';
        return;
      }
      const steps = log.filter(m => m !== 'L' && m !== 'R').length, tn = log.length - steps, mt = movesText();
      const atGoal = pts.goal && pts.goal[0] === x && pts.goal[1] === y;
      let o = `<span class="tk-gmoves">Moves: ${mt ? (hideMoves ? hq(st, 'm', mt) : '<b class="tk-word">' + esc(mt) + '</b>') : '<span class="tk-small">none yet</span>'}</span>`;
      o += `<span class="tk-small">Steps: <b>${steps}</b>${mode === 'turns' ? ` · Turns: <b>${tn}</b>` : ''}</span>`;
      if (coords()) { const v = `(${x}, ${y})`; o += `<span>Position: ${hideMoves ? hq(st, 'p', v) : `<b>(<span style="color:${COL.blue}">${x}</span>, <span style="color:#c0392b">${y}</span>)</b>`}</span>`; }
      if (st.route) o += `<span class="tk-small">Route: ${st.hideRoute ? hq(st, 'r', String(Array.isArray(st.route) ? st.route.join(', ') : st.route)) : esc(Array.isArray(st.route) ? st.route.join(', ') : st.route)}</span>`;
      if (msg) o += `<span class="tk-warn">${esc(msg)}</span>`;
      else if (atGoal && log.length) o += `<span class="tk-tag">⭐ You got there!</span>`;
      f.out.innerHTML = o;
      const gl = f.view.querySelector('.tk-goal'); if (gl) gl.classList.toggle('on', !!atGoal);
    }
    function bump(text) {
      const c = f.view.querySelector('.tk-gin'); if (c) { c.classList.remove('tk-bump'); c.getBoundingClientRect(); requestAnimationFrame(() => c.classList.add('tk-bump')); }
      clearTimeout(msgT); readout(text || 'Blocked! Try another way.'); msgT = setTimeout(() => readout(), 1400);
    }
    // one move: 'f', 'b', 'L', 'R' or 'up' / 'down' / 'left' / 'right'; returns false when blocked
    function move(m, ms = 380) {
      hist.push([x, y, h, ang, log.length, trail.length]);
      if (m === 'L' || m === 'R') { h = (h + (m === 'R' ? 1 : 3)) % 4; ang += m === 'R' ? 90 : -90; log.push(m); place(ms); return true; }
      let v;
      if (m === 'f') v = VEC[h]; else if (m === 'b') v = VEC[(h + 2) % 4];
      else { const d = DIRS.indexOf(m); v = VEC[d]; if (d !== h) { let da = (d - h + 4) % 4; ang += da === 3 ? -90 : da * 90; h = d; } }
      if (blocked(x + v[0], y + v[1])) { hist.pop(); place(ms); bump(inside(x + v[0], y + v[1]) ? 'Blocked! Try another way.' : 'That is the edge of the grid.'); return false; }
      x += v[0]; y += v[1]; log.push(m); trail.push([x, y]); st.rev = {}; place(ms); return true;
    }
    // a step towards square d (from a drag or a tap): in turns mode, turn to face it first
    function stepTo(d, ms) {
      if (mode === 'arrows') return move(DIRS[d], ms);
      if (blocked(x + VEC[d][0], y + VEC[d][1])) { bump(inside(x + VEC[d][0], y + VEC[d][1]) ? 'Blocked! Try another way.' : 'That is the edge of the grid.'); return false; }
      if (d === h) return move('f', ms);
      if (d === (h + 2) % 4) return move('b', ms);
      move(d === (h + 1) % 4 ? 'R' : 'L', ms); return move('f', ms);
    }
    function undo() { const s = hist.pop(); if (!s) return; [x, y, h, ang] = s; log.length = s[4]; trail.length = s[5]; place(250); }
    function play() {
      const list = parseRoute(st.route); if (!list.length) return;
      x = st._s[0]; y = st._s[1]; h = dirOf(st.face, coords() ? 1 : 0); ang = h * 90; log = []; hist = []; trail = [[x, y]]; place(0);
      let i = 0; clearTimeout(busy);
      const next = () => { if (i >= list.length) { busy = null; return; } const ok = move(list[i++], 420); busy = ok ? setTimeout(next, 560) : null; };
      busy = setTimeout(next, 300);
    }
    pointer(f.view, {
      start: (p, e) => {
        if (busy) return null;
        if (e.target.closest && e.target.closest('.tk-gchar')) return { drag: true };
        return { tap: cellAt(p) };
      },
      move: (d, p) => {
        if (!d.drag) return;
        const [tx, ty] = cellAt(p); let guard = 0;
        while ((tx !== x || ty !== y) && guard++ < 4) {
          const dx = tx - x, dy = ty - y, d4 = Math.abs(dx) >= Math.abs(dy) ? (dx > 0 ? 1 : 3) : (dy > 0 ? 0 : 2);
          if (!stepTo(d4, 120)) break;
        }
      },
      end: (d, moved) => {
        if (moved || !d.tap) return;
        const [tx, ty] = d.tap;
        if (coords()) {
          // tap a grid point to plot (or take away) a cross
          if (!inside(tx, ty)) return;
          const k = marks.findIndex(m => m[0] === tx && m[1] === ty);
          if (k >= 0) marks.splice(k, 1); else marks.push([tx, ty]);
          draw(); return;
        }
        if (noChar()) return;
        const dx = tx - x, dy = ty - y;
        if (Math.abs(dx) + Math.abs(dy) === 1) stepTo(dx > 0 ? 1 : dx < 0 ? 3 : dy > 0 ? 0 : 2, 380);
      },
    });
    tapOut(f.out, st, () => readout());
    const pad = document.createElement('div'); pad.className = 'tk-gpad';
    f.btns.parentNode.insertBefore(pad, f.btns);
    function pads() {
      pad.innerHTML = '';
      const B = (l, fn, cls) => { const x2 = btn(pad, l, () => { if (!busy) fn(); }); x2.className = cls; return x2; };
      if (mode === 'turns') {
        // a track (one row or one column): no turns, only forwards and backwards
        const track = Rr === 1 || C === 1;
        if (!track) B('↰ Turn left', () => move('L'), 'tl');
        B('⬆ Forwards', () => move('f'), 'fw');
        if (!track) B('↱ Turn right', () => move('R'), 'tr');
        B('⬇ Backwards', () => move('b'), 'bw');
      } else {
        B('↑ Up', () => move('up'), 'up'); B('← Left', () => move('left'), 'lf'); B('→ Right', () => move('right'), 'rt'); B('↓ Down', () => move('down'), 'dn');
      }
      pad.className = 'tk-gpad ' + mode;
      pad.style.display = noChar() ? 'none' : '';
    }
    pads();
    if (st.route) btn(f.btns, '▶ Follow the route', play, 'tk-main');
    if (st.plot || st.toPlot) { const sb = btn(f.btns, 'Show the points', () => { showPts = !showPts; sb.textContent = showPts ? 'Hide the points' : 'Show the points'; draw(); }, 'tk-main'); }
    btn(f.btns, '↶ Undo', () => { if (busy) return; if (noChar()) { marks.pop(); draw(); } else undo(); });
    btn(f.btns, '⟲ Start again', () => { clearTimeout(busy); busy = null; const m = mode; setup(); mode = m; pads(); readout(); });
    const mb = btn(f.btns, '', () => { mode = mode === 'turns' ? 'arrows' : 'turns'; log = []; hist = []; trail = [[x, y]]; mb.textContent = mbt(); pads(); place(0); });
    const mbt = () => mode === 'turns' ? 'Use up, down, left, right' : 'Use forwards and turns'; mb.textContent = mbt();
    const hb = btn(f.btns, hideMoves ? 'Show moves' : 'Hide moves', () => { hideMoves = !hideMoves; st.rev = {}; hb.textContent = hideMoves ? 'Show moves' : 'Hide moves'; readout(); });
    const ptxt = v => pairs(v).map(p => p[0] + ',' + p[1]).join('; ');
    const sp = { start: ptxt(st.start), goal: ptxt(st.goal), obstacles: ptxt(st.obstacles) };
    fields(f.row, [fld(st, 'cols', 'Across'), fld(st, 'rows', 'Up'), fld(sp, 'start', 'Start x,y', 'text'), fld(sp, 'goal', 'Goal x,y', 'text'),
      fld(sp, 'obstacles', 'Walls x,y; x,y', 'text'), fld(st, 'coords', 'Coordinates (x, y)', 'chk'),
      fld(st, 'char', 'Picture', 'sel', [['bot', 'bug'], ['arrow', 'arrow'], ['teddy', 'teddy'], ['car', 'car'], ['fish', 'fish'], ['ball', 'ball'], ['star', 'star'], ['circle', 'circle'], ['square', 'square'], ['triangle', 'triangle'], ['heart', 'heart'], ['none', 'none']].concat(PIC(st.char) || ['bot', 'arrow', 'none'].includes(st.char) ? [] : [[st.char, st.char]]))], () => {
      st.start = sp.start; st.goal = sp.goal; st.obstacles = sp.obstacles; st.mode = null; setup(); pads(); mb.textContent = mbt();
    });
    setup(); pads(); mb.textContent = mbt();
    if (noChar()) mb.style.display = hb.style.display = 'none';
  }

  const X = window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    fingers: ['✋ Fingers', c => open('p-fingers', 'Fingers: tap a finger to show that many', c, fingers, 120, 70)],
    dice: ['🎲 Dice', c => open('p-dice', 'Dice: roll, or tap a dice to change it', c, dice, 140, 80)],
    dotcards: ['⚄ Dot cards', c => open('p-dotcards', 'Dot cards: how many?', c, dotcards, 120, 70)],
    dots: [/^PK/.test(grade()) ? '⚄ Dot cards' : '⠿ Dot paper', dots],
    numcards: ['🃏 Number cards', c => open('p-numcards', 'Number cards: drag into order, tap to turn over', c, numcards, 100, 80)],
    objects: ['🍎 Picture counters', c => open('p-objects', 'Picture counters: tap a picture to add it, drag to move', c, objects, 90, 60)],
    compare: ['⚖ Compare (<, >, =)', c => open('p-compare', 'Compare: tap the box for <, > or =', c, compare, 120, 80)],
    patternblocks: ['⬢ Pattern blocks', c => open('p-patternblocks', 'Pattern blocks: tap a shape to add it, drag to move', c, patternblocks, 80, 50)],
    tangram: ['◩ Tangram', c => open('p-patternblocks', 'Tangram: tap a piece to add it, drag to move', Object.assign({ set: 'tangram' }, c && c.k ? c : { k: 'tangram' }), patternblocks, 80, 50)],
    position: ['🧸 Position', c => open('p-position', 'Position: drag the teddy', c, position, 100, 60)],
    patternmaker: ['🔺 Pattern maker', c => open('p-patternmaker', 'Pattern maker: what comes next?', c, patternmaker, 90, 70)],
    unitmeasure: ['📐 Measure with units', c => open('p-unitmeasure', 'Compare and measure: drag to move, drag the end circle to change', c, unitmeasure, 90, 70)],
    ruler: ['📏 Ruler', c => open('p-ruler', 'Ruler: drag the ruler or the object; drag the dashed end to change the length', c, ruler, 70, 70)],
    scale: ['⚖️ Scale', c => open('p-scale', 'Scale', c, scale, 110, 60)],
    jug: ['🫗 Measuring jug', c => open('p-jug', 'Capacity: drag the water up or down', c, jug, 120, 60)],
    angle: ['∠ Angle maker', c => open('p-angle', 'Angle: drag the white circles to turn', c, angle, 100, 60)],
    protractor: ['◠ Protractor', c => open('p-angle', 'Protractor: drag the white circles to turn', Object.assign({ protractor: true }, c && c.k ? c : { k: 'protractor' }), angle, 100, 60)],
    decimalgrid: ['▦ Decimal grid', c => open('p-decimalgrid', 'Decimal grid: tap or drag to shade', c, decimalgrid, 110, 60)],
    lineplot: ['✕ Line plot', c => open('p-lineplot', 'Line plot: tap above a mark to add an X', c, lineplot, 90, 70)],
    ruletable: ['⇢ Rule table', c => open('p-ruletable', 'Rule table: tap ? to show', c, ruletable, 110, 80)],
    convert: ['⇄ Convert units', c => open('p-convert', 'Convert units: tap ? to show', c, convert, 120, 70)],
    turns: ['↻ Turns and directions', c => open('p-turns', 'Turns: tap a turn, or drag the arrow round', c, turns, 110, 60)],
    gridmap: ['🗺 Grid map moves', c => open('p-gridmap', 'Grid map: move with the buttons, or drag', c, gridmap, 90, 50)],
    // the coordinate grid is the grid map with axes and no character: xmax / ymax, points [[x, y, "A"]], plot: true (points hidden; tap to plot)
    coordgrid: ['⌗ Coordinate grid', c => { const g = c && c.k ? c : { k: 'coordgrid' }; open('p-gridmap', 'Coordinate grid: tap a point to plot it', Object.assign({ coords: true, char: 'none', cols: g.xmax != null ? g.xmax : (g.size || 10), rows: g.ymax != null ? g.ymax : (g.size || 10), items: g.points }, g), gridmap, 90, 50); }],
  });
  window.AwsajTools2 = { keys: Object.keys(X), parseRule, applyRule, dotPos, parseRoute, pairs };
})();
