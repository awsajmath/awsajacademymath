/* Tool kit wave 4 shared helpers: the data, rule and classroom tools (dice, position, tally, lineplot, ruletable,
   functionmachine, factorpairs, sorter, barchart (+ bargraph, pictogram; picturegraph is tk/picturegraph.js now), turns, volume, timer).
   Loaded by tools.js after tk/tk.js, tk/w1a.js and tk/w2.js (it uses AwsajW1.gestures and AwsajW2.arrow / qbox / colAct)
   and before those tool files; adds tk/w4.css. Additive: the shell (tk.js) is not changed. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajW4) return;
  const { esc, clamp, fmt } = TK.util;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/w4.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/w4\.js(\?.*)?$/, 'w4.css'); (document.head || document.documentElement).appendChild(l);
  }
  const T2 = () => window.AwsajTools2 || {};
  const r2 = v => Math.round(v * 100) / 100;
  // an arrow along a circle (centre cx, cy, radius r) from angle a0 to a1 (degrees, 0 = up, clockwise +): the head's tip is
  // exactly the arc's end point and points along the arc; the line stops inside the head (the same parts as AwsajW2.arrow)
  function arcArrow(cx, cy, r, a0, a1, o = {}) {
    const P = a => [cx + r * Math.sin(a * Math.PI / 180), cy - r * Math.cos(a * Math.PI / 180)];
    const hl = o.head || 22, hw = hl * 0.7, w = o.w || 7, sg = a1 >= a0 ? 1 : -1;
    const da = sg * (hl / r) * 180 / Math.PI, aEnd = a1 - da * 0.5, n = Math.max(6, Math.round(Math.abs(aEnd - a0) / 6));
    let d = ''; for (let k = 0; k <= n; k++) { const [x, y] = P(a0 + (aEnd - a0) * k / n); d += (k ? ' L' : 'M') + r2(x) + ' ' + r2(y); }
    const [tx, ty] = P(a1), [bx0, by0] = P(a1 - da);
    let dx = tx - bx0, dy = ty - by0; const L = Math.hypot(dx, dy) || 1; dx /= L; dy /= L;
    const bx = tx - dx * hl, by = ty - dy * hl;
    const head = `M${r2(bx - dy * hw / 2)} ${r2(by + dx * hw / 2)} L${r2(bx + dy * hw / 2)} ${r2(by - dx * hw / 2)} L${r2(tx)} ${r2(ty)} Z`;
    const st = o.c ? ` style="stroke:${esc(o.c)}"` : '', hs = o.c ? ` style="fill:${esc(o.c)}"` : '';
    return `<g class="w2-arrow ${o.cls || ''}" data-x2="${r2(tx)}" data-y2="${r2(ty)}"><path class="w2-al" d="${d}" stroke-width="${w}"${st}/><path class="w2-ah" d="${head}"${hs}/></g>`;
  }
  // text that fits a width: font size
  const fitSize = (s, w, base, min = 14) => clamp((w - 12) / (Math.max(1, String(s).length) * 0.58), min, base);
  // a text label (class w4-t, the kit's ink): fractions a/b drawn stacked (AwsajW1.textSVG)
  const txt = (x, y, s, size, cls = 'w4-t', anchor = 'middle') => anchor === 'middle' && /\d\/\d/.test(String(s)) && window.AwsajW1
    ? window.AwsajW1.textSVG(x, y, s, size, cls)
    : `<text class="${cls}" x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" dominant-baseline="middle" pointer-events="none">${esc(String(s))}</text>`;
  // rules: "+ 3", "× 4", "× 5 + 2", "× 5, + 4" (tools2.js parseRule / applyRule)
  const parseRule = s => (T2().parseRule ? T2().parseRule(s) : []);
  const applyRule = (ops, v) => (T2().applyRule ? T2().applyRule(ops, v) : v);
  const inverse = ops => ops.slice().reverse().map(([o, n]) => [o === '+' ? '-' : o === '-' ? '+' : o === '×' ? '÷' : '×', n]);
  const opTxt = ops => ops.map(o => (o[0] === '-' ? '−' : o[0]) + ' ' + fmt(o[1])).join(' then ');
  const RULES = ['+ 1', '+ 2', '+ 3', '+ 5', '+ 10', '− 1', '− 2', '− 10', '× 2', '× 3', '× 4', '× 5', '× 10', '÷ 2', '÷ 10', '× 2 + 1'];
  const r3 = v => Math.round(v * 1000) / 1000;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const list = v => Array.isArray(v) ? v : v == null || v === '' ? [] : String(v).split(',').map(x => x.trim()).filter(Boolean);
  // a white "card" box with a hit area (the part); cls adds its state
  const box = (x, y, w, h, cls, attrs = '', rx = 12) => `<rect class="${cls}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}"${attrs}/>`;
  window.AwsajW4 = { arcArrow, fitSize, txt, parseRule, applyRule, inverse, opTxt, RULES, r3, isQ, list, box, T2 };
})();
