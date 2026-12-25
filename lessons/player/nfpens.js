/* Number Fluency pens (Tim 23 Dec: the Magic pen, and all the pens, on every surface students see).
   While a round, a strategy card or a sheet being marked fills the screen (.nf.full), the lesson's pen rail stands at the
   left of it too: Pointer, Pen, Magic, Eraser, Undo, Clear and the six colors. It works in the lesson and on
   number-fluency.html, which has no lesson player. Loaded by numfluency.js, inside its shadow root.
   - Pen: draws over the problem. The buttons under the problem (Next, Show all, Right, Wrong) still work with a pen on.
   - Magic: a tap colors one number, one digit space, one word or one part of a picture; the same tap again clears it.
     Inside a closed shape drawn with the pen it fills the shape.
   - Each problem keeps its own ink and colors while the round is open; nothing is saved. */
(function () {
  if (window.AwsajNFPens) return;
  const COLS = [['#111111', 'Black'], ['#E53935', 'Red'], ['#FB8C00', 'Orange'], ['#43A047', 'Green'], ['#1E88E5', 'Blue'], ['#D81B60', 'Pink']];
  const MCOLS = [['#E53935', 'Red'], ['#FB8C00', 'Orange'], ['#FDD835', 'Yellow'], ['#43A047', 'Green'], ['#1E88E5', 'Blue'], ['#D81B60', 'Pink']];
  const P = {
    point: '<path d="M22 14a8 8 0 0 1-8 8h-2a8 8 0 0 1-6.6-3.5L2 14.5a2 2 0 0 1 3-2.6L7 14V5a2 2 0 0 1 4 0v5a2 2 0 0 1 4 0v1a2 2 0 0 1 4 0v1a2 2 0 0 1 3 1.7Z"/>',
    pen: '<path d="M21.2 6.8a2.8 2.8 0 0 0-4-4L3.8 16.2a2 2 0 0 0-.5.8L2 21.4a.5.5 0 0 0 .6.6L7 20.7a2 2 0 0 0 .8-.5Z"/><path d="m15 5 4 4"/>',
    magic: '<path d="m21.6 3.6-1.2-1.2a1.2 1.2 0 0 0-1.8 0L2.4 18.6a1.2 1.2 0 0 0 0 1.8l1.2 1.2a1.2 1.2 0 0 0 1.8 0L21.6 5.4a1.2 1.2 0 0 0 0-1.8Z"/><path d="m14 7 3 3M5 6v4M19 14v4M10 2v2M7 8H3M21 16h-4M11 3H9"/>',
    eraser: '<path d="m7 21-4.3-4.3a2.4 2.4 0 0 1 0-3.4l9.6-9.6a2.4 2.4 0 0 1 3.4 0l5.6 5.6a2.4 2.4 0 0 1 0 3.4L13 21"/><path d="M22 21H7M5 11l9 9"/>',
    undo: '<path d="M3 7v6h6"/><path d="M21 17a9 9 0 0 0-15-6.7L3 13"/>',
    clear: '<path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M10 11v6M14 11v6"/>'
  };
  const svg = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${P[n]}</svg>`;
  const TOOLS = [['point', 'Pointer', 'Pointer: stop drawing'], ['pen', 'Pen', 'Pen: draw on the problem'], ['magic', 'Magic', 'Magic pen: tap a number, a digit space, a word or part of a picture to color it. Tap again to clear it'], ['eraser', 'Eraser', 'Eraser: touch a line or a color to rub it out']];
  const CSS = `.nf.full .stage{padding-left:84px}
.nfp{position:fixed;left:0;bottom:0;width:72px;z-index:99991;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;gap:3px;padding:8px 0;background:#fff;color:#1A1614;border-right:2px solid #E5DED1;overflow-y:auto;scrollbar-width:none}
.nfp[hidden],.nfpc[hidden]{display:none}
.nfp button{position:relative;width:64px;height:52px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:0;border:2px solid transparent;border-radius:8px;background:none;color:inherit;font:700 12px/1 Lexend,'Segoe UI',sans-serif;cursor:pointer;touch-action:manipulation}
.nfp button svg{width:22px;height:22px}
.nfp button:hover{background:#F6EEDC}
.nfp button.on{background:#F6C96A;border-color:#1A1614;color:#1A1614}
.nfp button:disabled{opacity:.4;cursor:default;background:none}
.nfp button:focus-visible{outline:3px solid #1F4E8C;outline-offset:1px}
.nfp .nfpg{display:grid;grid-template-columns:28px 28px;gap:4px;padding:6px 0;flex:none}
.nfp .nfpg button{width:28px;height:28px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #8A8178}
.nfp .nfpg button.on{box-shadow:0 0 0 3px #1A1614}
.nfpc{position:fixed;z-index:99990;touch-action:none;pointer-events:none}
.nfpc.on{pointer-events:auto;cursor:crosshair}
.nf.nfmg .stage{cursor:pointer;touch-action:none}
.nfw{border-radius:.16em}
:host([data-look=dark]) .nfp{background:#1F1B18;color:#F3EAD8;border-right-color:#3D3530}
:host([data-look=dark]) .nfp button:not(.on):not([data-c]):hover{background:#332D28}
:host([data-look=lavender]) .nfp{background:#F7F4FC;border-right-color:#D9D0EC}`;

  // o: { sr: the shadow root, root: .nf, key: () => the name of what is on screen ('' = nothing to write on) }
  function mount(o) {
    const { sr, root } = o;
    const st = document.createElement('style'); st.textContent = CSS; sr.appendChild(st);
    const rail = document.createElement('div'); rail.className = 'nfp'; rail.hidden = true; rail.setAttribute('role', 'toolbar'); rail.setAttribute('aria-label', 'Pens');
    const cv = document.createElement('canvas'); cv.className = 'nfpc'; cv.hidden = true;
    sr.append(cv, rail);
    let tool = 'point', pc = COLS[0][0], mc = (() => { try { const c = localStorage.getItem('awsajPlayer:magicColor'); return MCOLS.some(x => x[0] === c) ? c : MCOLS[0][0]; } catch (e) { return MCOLS[0][0]; } })();
    let pages = new Map(), key = null, box = null, cur = null, act = null;
    const page = () => { if (!pages.has(key)) pages.set(key, { ink: [], marks: {}, past: [] }); return pages.get(key); };
    const keep = () => { const p = page(); p.past.push({ ink: p.ink.slice(), marks: Object.assign({}, p.marks) }); if (p.past.length > 100) p.past.shift(); };

    function paintRail() {
      const p = key && page(), cs = tool === 'magic' ? MCOLS : COLS, c = tool === 'magic' ? mc : pc, blk = key ? blackInk() : COLS[0][0];
      rail.innerHTML = TOOLS.map(([k, w, t]) => `<button type="button" data-p="${k}" class="${tool === k ? 'on' : ''}" aria-pressed="${tool === k}" title="${t}">${svg(k)}<span>${w}</span></button>`).join('') +
        (tool === 'pen' || tool === 'magic' ? `<div class="nfpg">${cs.map(([v, n]) => `<button type="button" data-c="${v}" class="${v === c ? 'on' : ''}" style="background:${v === COLS[0][0] ? blk : v}" title="${n}" aria-label="${n}"></button>`).join('')}</div>` : '') +
        `<button type="button" data-p="undo" title="Undo" ${p && p.past.length ? '' : 'disabled'}>${svg('undo')}<span>Undo</span></button><button type="button" data-p="clear" title="Clear the ink and the colors here (Undo brings them back)" ${p && (p.ink.length || Object.keys(p.marks).length) ? '' : 'disabled'}>${svg('clear')}<span>Clear</span></button>`;
      cv.classList.toggle('on', tool === 'pen' || tool === 'eraser');
      if (root.classList.contains('nfmg') !== (tool === 'magic')) root.classList.toggle('nfmg');
    }
    rail.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.c) { if (tool === 'magic') { mc = b.dataset.c; try { localStorage.setItem('awsajPlayer:magicColor', mc); } catch (er) { } } else pc = b.dataset.c; return paintRail(); }
      const k = b.dataset.p, p = page();
      if (k === 'undo') { const was = p.past.pop(); if (was) { p.ink = was.ink; p.marks = was.marks; } }
      else if (k === 'clear') { keep(); p.ink = []; p.marks = {}; }
      else { tool = tool === k && k !== 'point' ? 'point' : k; }        // a second tap on a pen turns it off, as in a lesson
      show();
      const f = rail.querySelector(`[data-p="${k}"]`); if (f && !f.disabled) f.focus({ preventScroll: true });
    });

    // on a dark board the black pen writes in cream, as the words do
    function blackInk() {
      const e = root.querySelector('.stage .box, .stage .pc') || root.querySelector('.stage'); let v = null;
      for (let q = e; q && q.nodeType === 1 && !v; q = q.parentElement) { const m = getComputedStyle(q).backgroundColor.match(/[\d.]+/g); if (m && (m[3] == null || +m[3] > 0.5)) v = m; }
      return v && (+v[0] + +v[1] + +v[2]) / 3 < 110 ? '#F3EAD8' : COLS[0][0];
    }
    /* ---- the ink: points are fractions of the stage, so a window that changes size keeps them in place */
    const size = () => { const s = root.querySelector('.stage'); return s ? s.getBoundingClientRect() : null; };
    function draw() {
      if (!box) return;
      const c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, cv.width, cv.height);
      const w = cv.width, h = cv.height, path = (s, shut) => { c.beginPath(); s.d.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x * w, y * h)); if (s.d.length === 1) c.lineTo(s.d[0][0] * w + 0.1, s.d[0][1] * h); if (shut) c.closePath(); };
      page().ink.forEach(s => { if (s.f) { c.globalAlpha = 0.45; c.fillStyle = s.f; path(s, true); c.fill(); c.globalAlpha = 1; } });
      c.lineCap = c.lineJoin = 'round'; c.lineWidth = 5 * w / box.width;
      const blk = blackInk(); page().ink.forEach(s => { c.strokeStyle = s.c === COLS[0][0] ? blk : s.c; path(s); c.stroke(); });
    }
    // a button under the pen (Next, Show all, Right ...) still works; the answer boxes are paper, so the pen writes on them
    const under = e => { cv.style.pointerEvents = 'none'; const el = sr.elementFromPoint(e.clientX, e.clientY); cv.style.pointerEvents = ''; return el; };
    const button = el => { const b = el && el.closest && el.closest('button, [data-act]'); return b && root.contains(b) && !b.matches('.box, .ctl') ? b : null; };
    const at = e => [(e.clientX - box.left) / box.width, (e.clientY - box.top) / box.height];
    function rub(e) {
      const p = page(), [x, y] = at(e), n = p.ink.length;
      // how far the eraser is from the piece of line between two points
      const far = (a, b) => { const X = v => (v - x) * box.width, Y = v => (v - y) * box.height, ax = X(a[0]), ay = Y(a[1]), bx = X(b[0]) - ax, by = Y(b[1]) - ay, L = bx * bx + by * by, t = L ? Math.max(0, Math.min(1, -(ax * bx + ay * by) / L)) : 0; return Math.hypot(ax + t * bx, ay + t * by); };
      p.ink = p.ink.filter(s => !s.d.some((q, i) => far(q, s.d[i + 1] || q) < 16));
      let hit = p.ink.length !== n; if (hit) draw();
      const m = markAt(e.clientX, e.clientY); if (m) { delete p.marks[m]; paint(); hit = true; }
      return hit;
    }
    cv.addEventListener('pointerdown', e => {
      if (e.button || act || !box) return; e.preventDefault();
      const b = button(under(e)); if (b) { b.click(); return; }
      try { cv.setPointerCapture(e.pointerId); } catch (er) { }
      act = e.pointerId; keep();
      if (tool === 'eraser') { cur = { rub: rub(e) }; return; }
      cur = { c: pc, d: [at(e)] }; page().ink.push(cur); draw();
    });
    cv.addEventListener('pointermove', e => {
      if (act !== e.pointerId || !cur) return;
      if (cur.d) { const l = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (l.length ? l : [e]).forEach(x => cur.d.push(at(x))); draw(); } else if (rub(e)) cur.rub = true;
    });
    const up = e => { if (act !== e.pointerId) return; if (cur && !cur.d && !cur.rub) page().past.pop(); act = null; cur = null; paintRail(); };
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => cv.addEventListener(t, up));
    cv.addEventListener('contextmenu', e => e.preventDefault());

    /* ---- Magic: what can be colored, each with a name that is the same after the screen is drawn again */
    const facts = () => [...root.querySelectorAll('.stage .fact, .stage .srow, .stage .sln, .stage .snm, .stage .csay, .stage .ctrk, .stage .sup, .stage .skc, .stage .sky')].filter(f => !f.parentElement.closest('.fact, .srow, .ctrk, .sup, .skc'));
    const inR = (r, x, y, m) => x >= r.left - m && x <= r.right + m && y >= r.top - m && y <= r.bottom + m;
    const SHAPES = 'rect,circle,ellipse,polygon,path';
    function shapesOf(f) { return [...f.querySelectorAll('svg')].flatMap(s => [...s.querySelectorAll(SHAPES)]); }
    // the numbers and words of a fact: { node, from, to, id }
    function words(f) {
      const out = [], n = {}, tw = document.createTreeWalker(f, NodeFilter.SHOW_TEXT);
      // a word already wrapped stays one word: its text is read the same way
      for (let t; (t = tw.nextNode());) { if (t.parentElement.closest('svg, .ab')) continue;
        for (const m of t.data.matchAll(/\d[\d,.]*\d|\d|[^\s\d]+/g)) { const id = m[0]; n[id] = (n[id] || 0) + 1; out.push({ node: t, from: m.index, to: m.index + id.length, id: id + '#' + n[id] }); } }
      return out;
    }
    const rectOf = w => { const r = document.createRange(); r.setStart(w.node, w.from); r.setEnd(w.node, w.to); return r.getBoundingClientRect(); };
    function find(x, y) {
      const F = facts(), i = F.findIndex(f => inR(f.getBoundingClientRect(), x, y, 14)); if (i < 0) return null;
      const f = F[i], d = [...f.querySelectorAll('.ab i')], k = d.findIndex(e => inR(e.getBoundingClientRect(), x, y, 3)); if (k >= 0) return i + '|box|' + k;
      const el = sr.elementFromPoint(x, y), S = shapesOf(f), s = el && el.closest(SHAPES) ? S.indexOf(el.closest(SHAPES)) : -1; if (s >= 0) return i + '|pic|' + s;
      let best = null, bd = 13;
      words(f).forEach(w => { const r = rectOf(w); if (!r.width) return; const dx = Math.max(r.left - x, 0, x - r.right), dy = Math.max(r.top - y, 0, y - r.bottom), q = Math.hypot(dx, dy); if (q < bd) { bd = q; best = w; } });
      return best ? i + '|word|' + best.id : null;
    }
    const markAt = (x, y) => { const m = find(x, y); return m && page().marks[m] ? m : null; };
    let own = false;                                // our own marks do not count as a new screen
    function paint() {
      own = true;
      root.querySelectorAll('.nfw').forEach(w => { const p = w.parentNode; w.replaceWith(...w.childNodes); p.normalize(); });
      root.querySelectorAll('[data-nfp]').forEach(e => { e.style.cssText = e.dataset.nfp; delete e.dataset.nfp; });
      const F = facts(), M = page().marks;
      Object.keys(M).forEach(m => {
        const [i, t, ...r] = m.split('|'), f = F[+i], id = r.join('|'), c = M[m]; if (!f) return;
        const put = (e, k) => { if (!e) return; e.dataset.nfp = e.style.cssText; e.style.setProperty(k, c, 'important'); };
        if (t === 'box') return put(f.querySelectorAll('.ab i')[+id], 'background');
        if (t === 'pic') { const e = shapesOf(f)[+id]; return put(e, e && getComputedStyle(e).fill === 'none' && !/z\s*$/i.test(e.getAttribute('d') || 'z') ? 'stroke' : 'fill'); }
        const w = words(f).find(q => q.id === id); if (!w) return;
        const g = document.createRange(); g.setStart(w.node, w.from); g.setEnd(w.node, w.to);
        const s = document.createElement('span'); s.className = 'nfw'; s.style.background = `linear-gradient(${c}8C, ${c}8C) 0 58% / 100% 74% no-repeat`; g.surroundContents(s);
      });
      seen.takeRecords(); own = false;
    }
    const inPoly = (d, x, y) => { let q = false; for (let i = 0, j = d.length - 1; i < d.length; j = i++) if ((d[i][1] > y) !== (d[j][1] > y) && x < (d[j][0] - d[i][0]) * (y - d[i][1]) / (d[j][1] - d[i][1]) + d[i][0]) q = !q; return q; };
    const shut = d => { if (d.length < 8) return false; const X = d.map(q => q[0] * box.width), Y = d.map(q => q[1] * box.height), w = Math.max(...X) - Math.min(...X), h = Math.max(...Y) - Math.min(...Y); return w > 14 && h > 14 && Math.hypot(X[0] - X[X.length - 1], Y[0] - Y[Y.length - 1]) < Math.max(30, (w + h) * 0.3); };
    let handled = 0;
    root.addEventListener('pointerdown', e => { if (tool === 'magic' && key) act = { x: e.clientX, y: e.clientY, id: e.pointerId }; });
    root.addEventListener('pointerup', e => {
      const a = act; if (tool !== 'magic' || !a || a.id !== e.pointerId) return; act = null;
      if (Math.hypot(e.clientX - a.x, e.clientY - a.y) > 30 || !box || !inR(box, a.x, a.y, 0) || button(sr.elementFromPoint(a.x, a.y))) return;
      handled = performance.now();
      const p = page(), x = (a.x - box.left) / box.width, y = (a.y - box.top) / box.height;
      const loop = p.ink.filter(s => shut(s.d) && inPoly(s.d, x, y)).pop(), m = loop ? null : find(a.x, a.y);     // a shape drawn with the pen fills first, as on a slide
      if (!m && !loop) return;
      keep();
      if (m) { if (p.marks[m] === mc) delete p.marks[m]; else p.marks[m] = mc; paint(); }
      else { p.ink = p.ink.map(s => s === loop ? Object.assign({}, s, { f: s.f === mc ? null : mc }) : s); draw(); }
      paintRail();
    });
    root.addEventListener('pointercancel', () => { if (tool === 'magic') act = null; });
    // a Magic tap on an answer box colors it; it does not also show the answer
    sr.addEventListener('click', e => { if (tool === 'magic' && performance.now() - handled < 700 && e.target.closest && e.target.closest('.stage') && !button(e.target)) { e.stopPropagation(); e.preventDefault(); } }, true);

    function show() {
      const on = root.classList.contains('full') && root.style.display !== 'none', k = on ? o.key() : '';
      const s = k ? size() : null;
      if (k !== key) { if (k && key && k.split('/')[0] !== key.split('/')[0]) pages = new Map(); if (!k) pages = new Map(); key = k || null; act = cur = null; if (!k) tool = 'point'; }
      rail.hidden = !s; cv.hidden = !s; if (!s) { if (root.classList.contains('nfmg')) root.classList.remove('nfmg'); return; }
      const T = root.querySelector('.top'), top = T ? T.getBoundingClientRect().bottom : s.top;
      rail.style.top = top + 'px';
      box = { left: 72, top: s.top, width: s.right - 72, height: s.height, right: s.right, bottom: s.bottom };
      Object.assign(cv.style, { left: box.left + 'px', top: box.top + 'px', width: box.width + 'px', height: box.height + 'px' });
      const adj = root.querySelector('.adj'); cv.style.clipPath = adj ? `inset(0 0 ${Math.max(0, s.bottom - adj.getBoundingClientRect().top)}px 0)` : '';     // no ink on the settings of a paused round
      const r = Math.min(2, window.devicePixelRatio || 1), W = Math.round(box.width * r), H = Math.round(box.height * r); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
      paint(); draw(); paintRail();
    }
    // the screen is drawn again at every step, answer and pause: put the marks back, or start a clean page
    let raf = 0; const again = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(show); };
    const seen = new MutationObserver(L => { if (!own && L.some(m => m.type === 'attributes' ? m.target === root : m.target === root || (m.target.closest && m.target.closest('.stage') && !m.target.closest('.tstrip')))) again(); });
    seen.observe(root, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'style'] });
    window.addEventListener('resize', again);
    api.state = () => ({ tool, key, ink: key ? page().ink.length : 0, marks: key ? Object.assign({}, page().marks) : {} });
    show();
  }
  const api = window.AwsajNFPens = { mount };
})();
