/* Tool kit wave 2 shared helpers: the early-years, money and time tools (counters, numbertrack, grid + areatiles, coins + money,
   clock, cube + cubes, objects, dotcards (+ dots cards), hundred, compare, fingers, calendar).
   Loaded by tools.js after tk/tk.js and tk/w1a.js (it uses AwsajW1.gestures) and before those tool files; adds tk/w2.css.
   Additive: the shell (tk.js) is not changed. Gives the wave-2 tools: arrows whose head tip sits exactly on the line's end point,
   the picture counters' pictures (tools2.js ICON, outlines drawn in the kit's ink so they read in light and dark), the Qatari
   money rules (TOOL_SPECS 1.5, as tools.js coins), a Colour ▸ action, the +/− heading and a few small words helpers. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajW2) return;
  const { esc, clamp, fmt } = TK.util;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/w2.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/w2\.js(\?.*)?$/, 'w2.css'); (document.head || document.documentElement).appendChild(l);
  }
  const plural = (n, w, ws) => `${fmt(n)} ${n === 1 ? w : (ws || w + 's')}`;
  /* an arrow from (x1, y1) to (x2, y2), bent by `bend` (drawing units, + = to the left of the direction of travel).
     The head's tip is exactly the end point and it points along the curve's last direction; the line stops inside the head. */
  function arrow(x1, y1, x2, y2, o = {}) {
    const bend = o.bend || 0, hl = o.head || 18, hw = hl * 0.62, w = o.w || 4;
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, L = Math.hypot(x2 - x1, y2 - y1) || 1, nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
    const cx = mx + nx * bend, cy = my + ny * bend;
    let dx = x2 - cx, dy = y2 - cy; const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
    const bx = x2 - dx * hl, by = y2 - dy * hl, ex = x2 - dx * hl * 0.5, ey = y2 - dy * hl * 0.5;
    const r = v => Math.round(v * 100) / 100;
    const line = bend ? `M${r(x1)} ${r(y1)} Q${r(cx)} ${r(cy)} ${r(ex)} ${r(ey)}` : `M${r(x1)} ${r(y1)} L${r(ex)} ${r(ey)}`;
    const head = `M${r(bx + -dy * hw / 2)} ${r(by + dx * hw / 2)} L${r(bx - -dy * hw / 2)} ${r(by - dx * hw / 2)} L${r(x2)} ${r(y2)} Z`;
    const st = o.c ? ` style="stroke:${esc(o.c)}"` : '', hs = o.c ? ` style="fill:${esc(o.c)}"` : '';
    return `<g class="w2-arrow ${o.cls || ''}"${o.attrs || ''} data-x2="${r(x2)}" data-y2="${r(y2)}"><path class="w2-al" d="${line}" stroke-width="${w}"${st}/>` +
      `<path class="w2-ah" d="${head}"${hs}/></g>`;
  }
  // the point of a quadratic arrow at t (for a label on the bend)
  function arrowMid(x1, y1, x2, y2, bend) {
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, L = Math.hypot(x2 - x1, y2 - y1) || 1, nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
    return [mx + nx * bend / 2, my + ny * bend / 2];
  }
  /* pictures (tools2.js): ICON[kind](fill) in a 100 × 100 box; colour names as tools2 */
  const T2 = () => window.AwsajTools2 || {};
  const KINDS = () => Object.keys(T2().ICON || { apple: 1, ball: 1, car: 1, teddy: 1, star: 1, flower: 1, fish: 1 });
  const COLN = { red: '#e5484d', blue: '#3b7dd8', yellow: '#f5c518', green: '#2fb36b', orange: '#f28c28', purple: '#9b59b6', pink: '#ec7fb0', brown: '#9c6b3f' };
  const KIND_COL = { apple: 'red', ball: 'blue', car: 'red', teddy: 'brown', star: 'yellow', flower: 'pink', fish: 'orange', cup: 'blue', spoon: 'green', cube: 'red', sock: 'purple', leaf: 'green' };
  const colHex = c => c == null ? null : COLN[String(c).toLowerCase()] || (/^#[0-9a-f]{3,8}$/i.test(String(c)) ? String(c) : null);
  function pic(kind, fill, x, y, s) {
    const I = T2().ICON || {}, SL = window.AwsajSlide, f = I[kind] || SL && (SL.icons[kind] || SL.FLAT[kind]) || kind === 'counter' && (c => `<circle cx="50" cy="50" r="42" fill="${c}" stroke="#1d2733" stroke-width="4"/>`) || I.ball;
    const body = f ? f(fill) : `<circle cx="50" cy="50" r="40" fill="${fill}"/>`;
    return `<svg class="w2-pic" x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${body}</svg>`;
  }
  /* money (Qatari: dirhams and riyals; written for the grade as tools.js coins) */
  const DH_COINS = [1, 5, 10, 25, 50], QR_NOTES = [1, 5, 10, 50, 100, 200, 500];
  const gradeNum = g => { const m = String(g == null ? '' : g).match(/(\d)/); return m ? +m[1] : 0; };
  const OLD_COIN = { p: 1, n: 5, d: 10, q: 25, h: 50 };
  const n0 = v => { const x = parseFloat(String(v).replace(/[^\d.\-]/g, '')); return Number.isFinite(x) ? x : NaN; };
  function coinOf(c) {
    if (typeof c === 'number' && c > 0 && c < 1) c = Math.round(c * 100);
    if (typeof c === 'number') return c > 0 ? (c >= 100 && c % 100 === 0 ? { v: c, note: true } : { v: Math.round(c) }) : null;
    const s = String(c).trim().toLowerCase();
    if (OLD_COIN[s]) return { v: OLD_COIN[s] };
    if (/\$|qr|riyal/.test(s)) { const n = n0(s.replace(/qr|riyals?/g, '')); return n > 0 ? { v: Math.round(n * 100), note: Number.isInteger(n) } : null; }
    const n = n0(s.replace(/dirhams?|dh|¢|c$/g, '')); return n > 0 ? coinOf(/dh|dirham|¢/.test(s) ? Math.round(n) : n) : null;
  }
  function money(dh, G) {
    dh = Math.round(dh); const r = Math.floor(Math.abs(dh) / 100), d = Math.abs(dh) % 100, sg = dh < 0 ? '−' : '';
    if (G >= 4) return sg + 'QR ' + r.toLocaleString('en-US') + (d ? '.' + String(d).padStart(2, '0') : '');
    if (G === 3) return sg + (r && d ? 'QR ' + r.toLocaleString('en-US') + ' and ' + d + ' dh' : r ? 'QR ' + r.toLocaleString('en-US') : d + ' dh');
    return sg + Math.abs(dh).toLocaleString('en-US') + (Math.abs(dh) === 1 ? ' dirham' : ' dirhams');
  }
  const coinTxt = (v, G) => G >= 4 ? (v / 100).toFixed(2) : String(v);
  /* a Colour ▸ action for the bubble */
  const colAct = (get, set, hint, label = 'Color') => ({ id: 'col', ic: 'palette', label, hint, colour: { get, set } });
  // the +/− heading over the picture (TOOL_DESIGN 3.1): one pair, on the picture's own heading
  function stepHead(ctx, word, lessT, moreT, extra = '') {
    if (ctx.v.head.dataset.w2 === word + extra) return;
    ctx.v.head.dataset.w2 = word + extra;
    ctx.v.head.innerHTML = `<div class="wy-colh w1-colh" style="left:0;width:100%"><button type="button" class="wy-step" data-d="-1" title="${esc(lessT)}" aria-label="${esc(lessT)}">${TK.util.icon('minus')}</button>` +
      `<span>${esc(word)}</span><button type="button" class="wy-step" data-d="1" title="${esc(moreT)}" aria-label="${esc(moreT)}">${TK.util.icon('plus')}</button>${extra}</div>`;
  }
  // a "?" box on the picture (tap to show): x, y centre
  const qbox = (x, y, w, h, key, shown, txt, size, cls = '') =>
    `<g class="w2-q${shown ? ' on' : ''} ${cls}" data-q="${esc(key)}"><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="12"/>` +
    `<text x="${x}" y="${y + 1}" font-size="${size}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(shown ? txt : '?')}</text></g>`;
  const list = v => Array.isArray(v) ? v : v == null || v === '' ? [] : String(v).split(/[\s,]+/).filter(Boolean);
  window.AwsajW2 = { plural, arrow, arrowMid, pic, KINDS, COLN, KIND_COL, colHex, DH_COINS, QR_NOTES, gradeNum, coinOf, money, coinTxt, colAct, stepHead, qbox, list };
})();
