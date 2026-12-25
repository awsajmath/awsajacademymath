// Checker for the Measurement strand's picture kinds (lessons/regen/strands/rulerjug.js): a ruler, a jug, a kitchen scale
// and a thermometer.
//   node lessons/regen/strands/rulerjug_test.js [runs]   (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is READ FROM THE PICTURE here: the ruler numbers under the two red end lines, the water level against the
// numbered marks of the jug, the angle of the red pointer against the numbered dial, the end of the red line against the
// thermometer's numbers. Never the engine's values. A writing line (p.line) is checked way by way; a choice card must have
// exactly one right choice. The words must agree with the picture ("The straw starts at 4." starts at 4; no start words:
// it starts at 0), and the object must span exactly the marks between its red lines (honest lengths).
'use strict';

const FORM = { abc: 0, box: 1, line: 2 };
const formOf = (p) => (p.choices ? 'abc' : p.line ? 'line' : 'box');
const num = (s) => Number(String(s).replace(/,/g, ''));
const comma = (n) => Number(n).toLocaleString('en-US', { maximumFractionDigits: 6 });
const near = (a, b, e) => Math.abs(a - b) < (e || 1e-6);
// the scale numbers (data-scale="1") with their x and y
function scaleTexts(svg) {
  return [...String(svg).matchAll(/<text x="([-\d.]+)" y="([-\d.]+)"[^>]*data-scale="1"[^>]*>([^<]*)<\/text>/g)].map((m) => ({ x: +m[1], y: +m[2], v: num(m[3].replace(/ mL$/, '')), t: m[3] }));
}
// a straight-line fit value = A + B * pos through the numbered marks (pos: x or y); every number must sit on it
function fit(H, pts, what) {
  H.ok(pts.length >= 2, what + ': at least 2 numbers on the scale');
  const a = pts[0], b = pts[pts.length - 1], B = (b.v - a.v) / (b.pos - a.pos), A = a.v - B * a.pos;
  H.ok(pts.every((q) => near(A + B * q.pos, q.v, Math.abs(B) * 0.6 + 1e-6)), what + ': the numbers are evenly spaced');
  return (pos) => A + B * pos;
}
const L = (i) => 'ABCD'[i];
function pickChoice(H, p, want, what) {
  const hits = p.choices.items.map((x, i) => (x === want ? i : -1)).filter((i) => i >= 0);
  H.ok(hits.length === 1, what + ': exactly one choice is right');
  return hits[0];
}
// the x extent of the drawn object (its rects, polygons, paths and lines)
function extent(g) {
  const xs = [];
  for (const m of g.matchAll(/<rect x="([-\d.]+)"[^>]*? width="([-\d.]+)"/g)) xs.push(+m[1], +m[1] + +m[2]);
  for (const m of g.matchAll(/points="([^"]+)"/g)) m[1].trim().split(/\s+/).forEach((pt) => xs.push(+pt.split(',')[0]));
  for (const m of g.matchAll(/ d="([^"]+)"/g)) (m[1].match(/[ML]([-\d.]+),/g) || []).forEach((q) => xs.push(+q.slice(1, -1)));
  for (const m of g.matchAll(/<line x1="([-\d.]+)"[^>]*x2="([-\d.]+)"/g)) xs.push(+m[1], +m[2]);
  return [Math.min(...xs), Math.max(...xs)];
}

// ---------------------------------------------------------- solvers
const UNIT = { cm: ['cm', 'centimeter', 'centimeters'], in: ['inch', 'inches', 'in'], mm: ['mm', 'millimeter', 'millimeters'] };
function lenWays(s) {
  // "9 cm", "9 centimeters", "about 5 inches", "4 in", "13 − 4 = 9 cm", "4 cm and 6 mm" -> { n, u, sub: [end, start] }
  s = s.trim();
  let m = /^(about )?(\d+) (cm|centimeters?|inch|inches|in|mm|millimeters?)$/.exec(s);
  const uo = (w) => (/^c/.test(w) ? 'cm' : /^i/.test(w) ? 'in' : 'mm');
  if (m) return { about: !!m[1], n: +m[2], u: uo(m[3]) };
  m = /^(\d+) − (\d+) = (\d+) (cm|inch|inches|mm)$/.exec(s);
  if (m) return { n: +m[3], u: uo(m[4]), sub: [+m[1], +m[2]] };
  m = /^(\d+) (?:cm|centimeters?) and (\d) (?:mm|millimeters?)$/.exec(s);
  if (m) return { n: 10 * +m[1] + +m[2], u: 'mm' };
  return null;
}
function readRuler(p, H, what) {
  const pic = p.picture, g = H.part(pic, 'ruler'), unit = (/data-unit="(\w+)"/.exec(g) || [])[1];
  H.ok(!!unit, what + ': a ruler');
  const pts = scaleTexts(g).map((q) => ({ pos: q.x, v: q.v }));
  H.ok(pts[0] && pts[0].v === 0, what + ': the ruler starts at 0');
  const at = fit(H, pts, what);
  const ends = [...pic.matchAll(/<line data-end="1" x1="([-\d.]+)"/g)].map((m) => +m[1]);
  H.ok(ends.length === 2, what + ': two red end lines');
  const ex = extent(H.part(pic, 'object'));
  H.ok(near(ex[0], ends[0], 0.6) && near(ex[1], ends[1], 0.6), what + ': the object spans exactly the marks between its red lines');
  // the mark readings, in the ruler's own numbers (cm, inches, or mm on a ruler numbered in mm)
  const a = at(ends[0]), b = at(ends[1]);
  return { unit, a, b, max: pts[pts.length - 1].v };
}
const solve = {
  rj_ruler(p, H) {
    const what = 'rj_ruler', R = readRuler(p, H, what), f = formOf(p);
    // "[] cm and [] mm" (the frame, the choices, or "in cm and mm" in the words): read in mm, written in two units
    const cm2 = /cm and \[\] mm/.test(p.frame) || /in cm and mm/.test(p.prompt) || !!(p.choices && p.choices.items.every((x) => / cm and \d mm$/.test(x)));
    const ask = cm2 || /in millimeters/.test(p.prompt) ? 'mm' : R.unit === 'in' ? 'in' : R.unit === 'mm' ? 'mm' : 'cm';
    const nearest = /to the nearest/.test(p.prompt);
    const k = R.unit === 'cm' && ask === 'mm' ? 10 : 1;          // a cm ruler read in millimeters
    const a = R.a * k, b = R.b * k;
    // the words agree with the picture
    const st = /starts at (\d+)( cm| mm)?\./.exec(p.prompt);
    if (st) H.ok(near(+st[1] * (st[2] === ' cm' ? 10 : 1), st[2] ? a : R.a, 0.05), what + ': it starts where the words say');
    else if (/does not start at 0/.test(p.prompt)) H.ok(!near(R.a, 0, 0.05), what + ': it does not start at 0');
    else H.ok(near(R.a, 0, 0.05), what + ': no start in the words: it starts at 0');
    H.ok(near(a, Math.round(a), 0.05), what + ': the start is on a mark');
    let len = b - a;
    if (nearest) { H.ok(!near(b, Math.round(b), 0.15), what + ': "to the nearest": the end falls between two marks'); len = Math.round(len); }
    else { H.ok(near(len, Math.round(len), 0.05), what + ': the end is on a mark'); len = Math.round(len); }
    H.ok(len >= 1 && b <= R.max * k + 1e-6, what + ': the object fits on the ruler');
    const u = ask, word = u === 'in' ? (len === 1 ? 'inch' : 'inches') : u;
    const usual = cm2 ? Math.floor(len / 10) + ' cm and ' + len % 10 + ' mm' : (nearest ? 'about ' : '') + comma(len) + ' ' + word;
    if (cm2) H.ok(len % 10 > 0, what + ': cm and mm: not a whole cm');
    const score = [FORM[f], R.a > 0.05 ? 1 : 0];
    if (f === 'abc') { const i = pickChoice(H, p, usual, what); return { answer: [L(i)], right: i, score }; }
    if (f === 'line') {
      const value = (s) => {
        const w = lenWays(s);
        if (!w || w.n !== len || w.u !== u) return false;
        if (w.sub) return !nearest && near(w.sub[0], b, 0.05) && near(w.sub[1], a, 0.05) && w.sub[0] - w.sub[1] === len;
        return true;
      };
      return { answer: [usual], value, score };
    }
    if (cm2) { H.ok(p.frame === '[] cm and [] mm', what + ': the frame prints cm and mm'); return { answer: [String(Math.floor(len / 10)), String(len % 10)], score }; }
    H.ok(p.frame === (nearest ? 'about ' : '') + '[] ' + (u === 'in' ? 'inches' : u), what + ': the frame prints the unit');
    return { answer: [String(len)], score };
  }
};

// ---------------------------------------------------------- jugs, scales, thermometers
const UW = { mL: ['mL', 'milliliters'], g: ['g', 'grams'], kg: ['kg', 'kilograms'], C: ['°C', 'degrees Celsius', 'degrees'] };
function readingAnswer(p, H, what, v, u, f) {
  const usual = comma(v) + ' ' + UW[u][0];
  if (f === 'abc') { const i = pickChoice(H, p, usual, what); return { answer: [L(i)], right: i, score: [FORM[f]] }; }
  if (f === 'line') {
    const value = (s) => {
      let m = new RegExp('^([\\d,.]+) (' + UW[u].map((x) => x.replace(/[°]/g, '°')).join('|') + ')$').exec(s);
      if (m) return near(num(m[1]), v);
      m = new RegExp('^halfway between ([\\d,.]+) and ([\\d,.]+) ' + UW[u][0] + '$').exec(s);
      if (m) return near((num(m[1]) + num(m[2])) / 2, v) && num(m[1]) < v;
      return false;
    };
    return { answer: [usual], value, score: [FORM[f]] };
  }
  return { answer: [String(v)], score: [FORM[f]] };
}
Object.assign(solve, {
  rj_jug(p, H) {
    const what = 'rj_jug', g = H.part(p.picture, 'scale');
    const ticks = [...g.matchAll(/<line data-v="mark" x1="[-\d.]+" y1="([-\d.]+)"/g)].map((m) => +m[1]);
    // each number sits just under its mark: the nearest mark at or above the number
    const pts = scaleTexts(g).map((q) => { const t = ticks.filter((y) => y <= q.y).sort((x, y) => q.y - x - (q.y - y))[0]; return { pos: t, v: q.v }; });
    const at = fit(H, pts.sort((x, y) => y.pos - x.pos), what);
    const lv = +/<g data-part="level">.*?<line x1="[-\d.]+" y1="([-\d.]+)"/.exec(p.picture)[1];
    H.ok(ticks.some((y) => near(y, lv, 0.6)), what + ': the water is on a mark');
    const v = Math.round(at(lv));
    H.ok(v > 0 && v < Math.max(...pts.map((q) => q.v)), what + ': the water is inside the pitcher, below the top');
    H.ok(/^Read the (liquid volume|(?:jug|pitcher))\./.test(p.prompt), what + ': the lesson\'s words');
    if (formOf(p) === 'box') H.ok(/\[\] mL$/.test(p.frame), what + ': the frame prints mL');
    return readingAnswer(p, H, what, v, 'mL', formOf(p));
  },
  rj_scale(p, H) {
    const what = 'rj_scale', g = H.part(p.picture, 'scale');
    const cx = +/data-cx="([-\d.]+)"/.exec(g)[1], cy = +/data-cy="([-\d.]+)"/.exec(g)[1];
    const ang = (x, y) => { let a = Math.atan2(x - cx, cy - y); if (a < -1e-9) a += 2 * Math.PI; return Math.max(0, a); };
    const labs = scaleTexts(g).map((q) => ({ a: ang(q.x, q.y - 8), v: q.v }));
    H.ok(labs.some((q) => q.v === 0 && near(q.a, 0, 0.02)), what + ': 0 at the top');
    const nz = labs.filter((q) => q.v > 0), kk = nz[0].v / nz[0].a;
    H.ok(nz.every((q) => near(q.v / q.a, kk, kk * 0.02)), what + ': the numbers go round evenly');
    const pm = /<g data-part="pointer"><line x1="[-\d.]+" y1="[-\d.]+" x2="([-\d.]+)" y2="([-\d.]+)"/.exec(p.picture);
    const raw = kk * ang(+pm[1], +pm[2]), step = (nz[1] ? nz[1].v - nz[0].v : nz[0].v) / 4, v = Math.round(raw / step) * step;
    H.ok(near(raw, v, step * 0.1), what + ': the pointer is on a mark');
    const u = /\bkg</.test(p.picture) ? 'kg' : 'g';
    if (formOf(p) === 'box') H.ok(p.frame === '[] ' + u, what + ': the frame prints the unit');
    return readingAnswer(p, H, what, Math.round(v * 1000) / 1000, u, formOf(p));
  },
  rj_thermo(p, H) {
    const what = 'rj_thermo', g = H.part(p.picture, 'scale');
    const at = fit(H, scaleTexts(g).map((q) => ({ pos: q.x, v: q.v })), what);
    const m = /<g data-part="level"><rect x="([-\d.]+)" y="[-\d.]+" width="([-\d.]+)"/.exec(p.picture);
    const raw = at(+m[1] + +m[2]), v = Math.round(raw);
    H.ok(near(raw, v, 0.1), what + ': the red line ends on a mark');
    if (formOf(p) === 'box') H.ok(p.frame === 'It is [] °C.', what + ': the lesson\'s frame');
    return readingAnswer(p, H, what, v, 'C', formOf(p));
  }
});

// the scale numbers are what the child reads: leave them out, then no answer on the page
function strip(p) { return Object.assign({}, p, { picture: p.picture.replace(/<text[^>]*data-scale="1"[^>]*>[^<]*<\/text>/g, '') }); }
function leakOf(p, text, H) {
  const t = H.R.studentText(strip(p)), toks = (t.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
  return p.answerParts.some((a) => toks.includes(String(a).replace(/,/g, '')));
}
const leak = { rj_ruler: leakOf, rj_jug: leakOf, rj_scale: leakOf, rj_thermo: leakOf };

const params = {
  rj_ruler: [
    { unit: 'cm', rn: 10, ask: 'of' }, { unit: 'cm', rn: 15, kind: 'line', grades: ['G2'] }, { unit: 'cm', rn: 15, mid: 1, ask: 'starts', grades: ['G2'] },
    { unit: 'cm', rn: 8, mid: 1, ask: 'notzero', grades: ['G2'] }, { unit: 'cm', rn: 7, ask: 'howlong', grades: ['G1'] }, { unit: 'cm', rn: 8, ask: 'bare' },
    { unit: 'in', rn: 6, grades: ['G2', 'G3'] }, { unit: 'in', rn: 6, mid: 1, ask: 'count', grades: ['G2'] }, { unit: 'in', rn: 7, near: 1, grades: ['G2'] },
    { unit: 'cm', rn: 10, near: 1, grades: ['G2'] }, { unit: 'cmmm', rn: 6, ask: 'of', grades: ['G2'] }, { unit: 'mm', rn: 8, grades: ['G2'] }, { unit: 'mm', lab: 'mm', rn: 100, kind: 'line', grades: ['G2'] }
  ],
  rj_jug: [{ max: 1000, every: 200, grades: ['G3'] }, { max: 500, every: 100, grades: ['G3'] }, { style: 'g4', ask: 'jug', grades: ['G4'] }, { style: 'g4', ask: 'full', grades: ['G4'] }],
  rj_scale: [{ max: 1000, every: 200 }, { max: 500, every: 100 }, { unit: 'kg' }],
  rj_thermo: [{ hi: 50 }, { hi: 50, every: 10, step: 10 }, { hi: 100 }, { hi: 20 }]
};
const pages = [
  [[{ type: 'rj_ruler', params: { grade: 'G2', unit: 'cm', rn: 10 } }, { type: 'rj_jug', params: { grade: 'G3', max: 1000, every: 200 } }], { count: 8, level: 'mixed' }],
  [[{ type: 'rj_thermo', params: { grade: 'G1', hi: 50 } }], { count: 6, level: 'mixed' }]
];

// the picture copies the lesson's own scale: which marks carry numbers
function extra(H, runs) {
  const R = H.R;
  const nums = (p) => scaleTexts(H.part(p.picture, 'scale')).map((q) => q.t).join(' ');
  for (let s = 1; s <= Math.max(5, runs / 6); s++) for (const lv of ['easier', 'same', 'harder']) {
    H.ok(nums(R.generate('rj_jug', { grade: 'G3', max: 1000, every: 200 }, lv, s)) === '200 400 600 800 1000', 'rj_jug G3: numbers every 200 mL, as the lesson');
    H.ok(nums(R.generate('rj_jug', { grade: 'G3', max: 500, every: 100 }, lv, s)) === '100 200 300 400 500', 'rj_jug G3: numbers every 100 mL to 500, as the lesson');
    H.ok(nums(R.generate('rj_jug', { grade: 'G4', style: 'g4', ask: 'jug' }, lv, s)) === '500 mL 1,000 mL', 'rj_jug G4: numbers only at 500 and 1,000 mL, as the lesson');
    const g4 = R.generate('rj_jug', { grade: 'G4', style: 'g4' }, lv, s);
    const t = scaleTexts(g4.picture).find((q) => q.t === '1,000 mL');
    H.ok(t && t.x - 32 * 0.6 * 8 >= 0, 'rj_jug G4: "1,000 mL" is not cut at the left edge');
    H.ok(nums(R.generate('rj_scale', { grade: 'G3', max: 1000, every: 200 }, lv, s)) === '0 200 400 600 800', 'rj_scale: numbers every 200 g, as the lesson');
    H.ok(nums(R.generate('rj_thermo', { grade: 'G1', hi: 100 }, lv, s)) === '0 20 40 60 80 100', 'rj_thermo: numbers every 20, as the lesson');
    const ru = R.generate('rj_ruler', { grade: 'G2', unit: 'in', rn: 6 }, lv, s);
    H.ok(/data-unit="in"/.test(ru.picture) && /inches<\/text>/.test(ru.picture), 'rj_ruler: an inch ruler for an inch lesson');
    // Easier and Same start at 0; Harder starts part way (Tim, L4)
    const rc = R.generate('rj_ruler', { grade: 'G2', unit: 'cm', rn: 10 }, lv, s);
    H.ok((lv === 'harder') === /starts at \d/.test(rc.prompt), 'rj_ruler: only Harder starts part way');
  }
}

module.exports = { strand: 'rulerjug', strandId: 'measurement', solve, params, pages, leak, extra, storyNoName: true };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'rulerjug'], { stdio: 'inherit' });
  process.exit(r.status);
}
