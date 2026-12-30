// Checker for lessons/regen/strands/geometry.js (angles, turns, lines).
//   node lessons/regen/strands_test.js 60 geometry
// Angles are MEASURED from the drawn arms (<line data-arm>), turns from the drawn hands and the words, lines from their
// arrow heads: never from the engine's values.
'use strict';
const at = (t, k) => { const m = new RegExp('\\b' + k + '="([^"]*)"').exec(t); return m ? m[1] : null; };
const lines = (svg, key) => [...String(svg).matchAll(new RegExp('<line\\b[^>]*data-' + key + '="([^"]*)"[^>]*>', 'g'))].map((m) => ({ k: m[1], x1: +at(m[0], 'x1'), y1: +at(m[0], 'y1'), x2: +at(m[0], 'x2'), y2: +at(m[0], 'y2'), c: at(m[0], 'stroke') }));
const dir = (l) => ((Math.atan2(l.y1 - l.y2, l.x2 - l.x1) * 180 / Math.PI) + 360) % 360;
const texts = (svg) => [...String(svg).matchAll(/<text([^>]*)>([^<]*)<\/text>/g)].map((m) => ({ a: m[1], x: +at(m[1], 'x'), y: +at(m[1], 'y'), t: m[2] }));
const near = (a, b, e) => Math.abs(a - b) <= (e || 1.2);
const round = (ns) => ns.every((x) => x % 10 === 0) ? 0 : ns.every((x) => x % 5 === 0) ? 1 : 2;
const TOT = { 'line': 180, 'right': 90, 'point': 360 };
// the drawn sectors: [{size, label}] counterclockwise, from the arms and the labels between them
function sectors(H, p, what, full) {
  const arms = lines(p.picture, 'arm'), V = [arms[0].x1, arms[0].y1], d = arms.map(dir), out = [];
  H.ok(arms.every((a) => a.x1 === V[0] && a.y1 === V[1]), what + ': every arm starts at the vertex');
  const n = full ? d.length : d.length - 1;
  for (let i = 0; i < n; i++) out.push({ a: d[i], s: ((d[(i + 1) % d.length] - d[i]) + 360) % 360 });
  for (const t of texts(p.picture)) {
    if (/data-whole/.test(t.a)) continue;
    const q = ((Math.atan2(V[1] - (t.y - 10), t.x - V[0]) * 180 / Math.PI) + 360) % 360;
    const s = out.find((o) => { const e = (q - o.a + 360) % 360; return e > 0 && e < o.s; });
    H.ok(!!s && !s.t, what + ': each label sits in its own angle');
    if (s) s.t = t.t;
  }
  return out;
}
const kindOf = (d) => near(d, 90, 0.8) ? 'right' : d < 90 ? 'acute' : d < 180 ? 'obtuse' : 'reflex';
// one angle: its size from arm 1 to arm 2 (counterclockwise) and how it is turned
function one(p) { const a = lines(p.picture, 'arm'), x = dir(a.find((l) => l.k === '1')), y = dir(a.find((l) => l.k === '2')); return { d: (y - x + 360) % 360, b: x, flat: [x, y].some((q) => near(q % 90, 0, 0.8) || near(q % 90, 90, 0.8)) }; }
const closeness = (d) => Math.min(near(d, 90, 0.8) ? 99 : Math.abs(d - 90), Math.abs(d - 180));
const WORDQ = { quarter: 1, half: 2, 'three-quarter': 3, full: 4 };
const DW = { north: 0, east: 1, south: 2, west: 3, N: 0, E: 1, S: 2, W: 3, up: 0, right: 1, down: 2, left: 3 };
const pickItem = (p, it) => ({ answer: [it], right: p.choices.items.indexOf(it) });
const letter = (p, i) => ({ answer: ['ABCD'[i]], right: i });
const choose = (p, it) => p.choices.style === 'list' ? letter(p, p.choices.items.indexOf(it)) : pickItem(p, it);

const solve = {
  geo_angle(p, H) {
    const w = 'geo_angle', whole = texts(p.picture).find((t) => /data-whole/.test(t.a)), arms = lines(p.picture, 'arm');
    const full = arms.length > 1 && !whole && p.picture.indexOf('viewBox="0 0 340 340"') > 0, S = sectors(H, p, w, full), sum = S.reduce((a, s) => a + s.s, 0);
    const un = S.filter((s) => !s.t || !/^\d+°$/.test(s.t)), sq = (p.picture.match(/data-right/g) || []).length;
    let ans, tot = whole && /^\d/.test(whole.t) ? parseInt(whole.t, 10) : null, given = S.filter((s) => /^\d+°$/.test(s.t || '')).map((s) => parseInt(s.t, 10));
    S.forEach((s) => { if (/^\d+°$/.test(s.t || '')) H.ok(near(s.s, parseInt(s.t, 10)), w + ': each angle is drawn at its size'); });
    let marked = 0;
    if (whole && tot == null) ans = given.reduce((a, b) => a + b, 0);
    else {
      if (tot == null) tot = Math.round(sum);
      H.ok([90, 180, 360].includes(tot) || !!whole, w + ': the total is a right angle, a line or a full turn');
      H.ok(near(sum, tot) , w + ': the picture shows the total');
      if (sq && tot === 180) { marked = 90; H.ok(un.length === 2 && un.some((s) => !s.t && near(s.s, 90)), w + ': the square corner marks a right angle'); }
      if (tot === 90) H.ok(sq === 1 || !!whole, w + ': the right angle is marked');
      ans = tot - marked - given.reduce((a, b) => a + b, 0);
      const u = un.find((s) => s.t); H.ok(!!u && near(u.s, ans), w + ': the unknown angle is drawn at its size');
    }
    const all = whole && /^\d/.test(whole.t) ? given.concat([tot]) : given, score = [given.length, round(all)];
    if (p.choices) { const c = +/is (\d+)°/.exec(p.prompt)[1], r = c === ans ? 'True' : 'False'; return Object.assign(pickItem(p, r), { score }); }
    if (/°.*=/.test(p.frame.replace(/^\w = /, ''))) { const ex = p.frame.replace(/^\w = /, '').replace(/ = \[\]°$/, '').replace(/°/g, '').replace(/−/g, '-').split(' '); let v = +ex[0]; for (let i = 1; i < ex.length; i += 2) v += (ex[i] === '-' ? -1 : 1) * ex[i + 1]; H.ok(v === ans, w + ': the calculation fits the picture'); }
    return { answer: [String(ans)], score };
  },
  geo_equal(p, H) {
    const w = 'geo_equal', full = p.picture.indexOf('viewBox="0 0 340 340"') > 0, S = sectors(H, p, w, full), n = S.length, T = full ? 360 : Math.round(S.reduce((a, s) => a + s.s, 0));
    H.ok(S.every((s) => near(s.s, S[0].s) && s.t && s.t === S[0].t), w + ': equal angles with the same letter');
    H.ok(+/The (\d+) angles/.exec(p.prompt)[1] === n, w + ': the words count the angles');
    return { answer: [String(T / n)], score: [n] };
  },
  geo_anglename(p, H) {
    const w = 'geo_anglename', deg = /measures (\d+)°/.exec(p.prompt); let d, lv;
    if (deg) { d = +deg[1]; lv = closeness(d) <= 4 ? 2 : d % 10 === 0 ? 0 : 1; }
    else { const a = one(p); d = a.d; lv = a.flat ? 0 : closeness(d) <= 18 ? 2 : 1; if (near(d, 90, 0.8) || d > 180) lv = a.flat ? 0 : null; H.ok(closeness(d) >= 4, w + ': a kind a child can see'); }
    const k = kindOf(d); let it;
    if (/right angle\? Circle/.test(p.prompt)) it = k === 'right' ? 'Yes' : 'No'; else if (/angle acute/.test(p.prompt)) it = k === 'acute' ? 'Yes' : 'No';
    else if (/^Compare/.test(p.prompt)) it = k === 'acute' ? 'less than' : 'greater than'; else it = k;
    // a turned right angle or reflex angle looks the same at the two upper levels: its level cannot be read from the picture
    return Object.assign(choose(p, it), { score: [lv == null ? p.tier : lv] });
  },
  geo_measure(p, H) {
    const w = 'geo_measure', a = lines(p.picture, 'arm').map(dir), flip = near(a[0], 180); let d = flip ? 180 - a[1] : a[1]; d = Math.round(d);
    const at0 = texts(p.picture).filter((t) => t.t === '0'); H.ok(at0.length === 2, w + ': two scales');
    const typ = kindOf(d), score = [round([d])];
    if (/^Tiny|says/.test(p.prompt)) { const c = +/is (\d+)°/.exec(p.prompt)[1]; H.ok(c === d || c === 180 - d, w + ': the claim is the angle or the other scale'); return Object.assign(pickItem(p, c === d ? 'True' : 'False'), { score }); }
    return { answer: [String(d)], right: p.choices ? p.choices.items.indexOf(typ) : undefined, score };
  },
  geo_estimate(p, H) {
    const d = one(p).d, it = p.choices.items.map((x) => parseInt(x, 10)), df = it.map((x) => Math.abs(x - d)), i = df.indexOf(Math.min(...df));
    H.ok(df.every((x, j) => j === i || x > 15), 'geo_estimate: one estimate is clearly the best');
    return Object.assign(letter(p, i), { score: [-(it[1] - it[0])] });
  },
  geo_drawangle(p, H) {
    const w = 'geo_drawangle', q = +/(\d+)° angle/.exec(p.prompt)[1], a = lines(p.meta.keyPicture, 'arm'), x = dir(a[0]), y = dir(a[1]), d = Math.round(Math.min((y - x + 360) % 360, (x - y + 360) % 360));
    H.ok(d === q && lines(p.picture, 'arm').length === 1, w + ': the key shows the angle, the student page one arm');
    return { answer: [], key: (/^(8|11$|18)/.test(String(d)) ? 'an ' : 'a ') + d + '° angle', score: [round([d])] };
  },
  geo_turndeg(p, H) {
    const w = 'geo_turndeg'; let d;
    const hand = /from (\d+) to (\d+)/.exec(p.prompt), face = /faces (\w+)\..*to face (\w+)\./.exec(p.prompt);
    if (hand) {
      d = ((+hand[2] - +hand[1] + 12) % 12) * 30; const h = lines(p.picture, 'hand'), a = (90 - 30 * hand[1] + 720) % 360, b = (90 - 30 * hand[2] + 720) % 360;
      H.ok(near(Math.cos((dir(h[0]) - a) * Math.PI / 180), 1, 0.001) && near(Math.cos((dir(h[1]) - b) * Math.PI / 180), 1, 0.001), w + ': the hands are where the words say');
    } else if (face) { d = ((DW[face[2]] - DW[face[1]] + 4) % 4) * 90; const h = lines(p.picture, 'hand')[0]; H.ok(near((90 - 90 * DW[face[1]] + 360) % 360, dir(h) % 360) , w + ': the arrow shows the start'); }
    else { const f = p.frame, n = /(\d) (right|quarter|half)/.exec(f); d = n ? +n[1] * (n[2] === 'half' ? 180 : 90) : /corner/.test(f) ? 90 : /line/.test(f) ? 180 : 90 * WORDQ[/A (\S+) turn/.exec(f)[1]]; }
    return { answer: [String(d)], score: [d % 90 ? 9 : d / 90] };
  },
  geo_face(p, H) {
    const w = 'geo_face', m = /(?:faces|points) (\w+)\./.exec(p.prompt), q = /(\d+)°/.exec(p.prompt) ? +/(\d+)°/.exec(p.prompt)[1] / 90 : WORDQ[/a (\S+) turn/.exec(p.prompt)[1]], s = /counterclockwise/.test(p.prompt) ? -1 : 1, to = (DW[m[1]] + s * q + 8) % 4;
    const st = lines(p.picture, 'hand'), start = st.find((l) => l.k === 'start'); H.ok(near(((90 - 90 * DW[m[1]]) + 360) % 360, dir(start) % 360), w + ': the arrow shows the start');
    const score = [q === 1 && s > 0 ? 0 : q < 3 ? 1 : 2];
    if (p.choices.style === 'picture') { const o = st.filter((l) => l.k === 'opt').map((l) => Math.round(((90 - dir(l) + 360) % 360) / 90) % 4); H.ok(new Set(o).size === 4, w + ': four different arrows'); return Object.assign(letter(p, o.indexOf(to)), { score }); }
    return Object.assign({ right: p.choices.items.findIndex((x) => DW[x] === to), answer: [p.choices.items.find((x) => DW[x] === to)] }, { score });
  },
  geo_turn(p, H) {
    const w = 'geo_turn', d = /data-turn="1" d="M([\d.-]+),([\d.-]+) A(\d+),\d+ 0 0 (\d) ([\d.-]+),([\d.-]+) A\d+,\d+ 0 0 \d ([\d.-]+),([\d.-]+)"/.exec(p.picture), cx = p.picture.indexOf('viewBox="0 0 500') > 0 ? 250 : 130, cy = cx === 250 ? 90 : 130;
    const an = (x, y) => Math.atan2(cy - y, x - cx) * 180 / Math.PI, s = +d[4] ? 1 : -1, a = an(+d[1], +d[2]), b = an(+d[7], +d[8]), h = an(+d[5], +d[6]);
    const cwd = (u, v) => ((s * (u - v)) % 360 + 360) % 360, q = Math.round((cwd(a, h) + cwd(h, b) + 14) / 90);
    const hs = lines(p.picture, 'hand'), st = dir(hs[0]), en = hs[1] ? dir(hs[1]) : st; H.ok(near(Math.cos((st - s * 90 * q - en) * Math.PI / 180), 1, 0.001), w + ': the end arrow fits the turn');
    const dirs = p.choices.items.some((x) => /clockwise/.test(x)), nm = Object.keys(WORDQ).find((k) => WORDQ[k] === q) + ' turn' + (dirs ? (s > 0 ? ' clockwise' : ' counterclockwise') : '');
    const three = p.choices.items.some((x) => /three/.test(x)), full = p.choices.items.some((x) => /full/.test(x)), qs = p.choices.items.some((x) => /^quarter/.test(x));
    return Object.assign(choose(p, nm), { score: [dirs && cx === 130 && /o'clock|<circle cx="130" cy="130" r="118"/.test(p.picture) ? q - 1 : dirs ? (q === 3 ? 2 : s > 0 ? 0 : 1) : three ? 2 : full && (!qs || q === 4 || q === 2 && p.tier === 0) ? 0 : 1] });
  },
  geo_linename(p, H) {
    const heads = (p.picture.match(/<polygon/g) || []).length, N = { 2: 'line', 0: 'line segment', 1: 'ray' }[heads], e = [...p.picture.matchAll(/<circle[^>]*data-end="1"[^>]*>/g)].map((m) => [+at(m[0], 'cx'), +at(m[0], 'cy')]);
    const sl = Math.abs(Math.atan2(e[1][1] - e[0][1], e[1][0] - e[0][0]) * 180 / Math.PI), s = Math.min(sl, 180 - sl), score = [s < 1 ? 0 : s < 45 ? 1 : 2];
    const m = /says this is a ([\w ]+)\./.exec(p.prompt); return m ? Object.assign(pickItem(p, m[1] === N ? 'Yes' : 'No'), { score }) : Object.assign(choose(p, N), { score });
  },
  geo_linepair(p, H) {
    const l = lines(p.picture, 'l').map((x) => dir(x) % 180), df = Math.min(Math.abs(l[0] - l[1]), 180 - Math.abs(l[0] - l[1])), perp = /perpendicular/.test(p.prompt), dev = perp ? Math.abs(90 - df) : df, yes = dev < 1;
    H.ok(yes || dev > 8, 'geo_linepair: a difference a child can see');
    const w = p.choices.items[0] === 'Yes' ? (yes ? 'Yes' : 'No') : (yes ? '' : 'not ') + (perp ? 'perpendicular' : 'parallel');
    const flat = l.some((x) => near(x % 90, 0) || near(x % 90, 90)) && [0, 90, 180].some((q) => near(l[0], q));
    return Object.assign(pickItem(p, w), { score: [flat ? 0 : yes ? p.tier : dev < 20 ? 2 : 1] });
  }
};
const F = (k) => ({ k });
const params = {
  geo_angle: [F('line'), F('point'), F('right'), F('part'), F('whole'), { k: 'line', sq: 1 }, { k: 'part', q: 1, fr: 'calc' }, { k: 'line', tf: 1 }, { k: 'point', tf: 1, L: 'x' }, { k: 'line', L: 'a', fr: 'calc' }, { k: 'point', tier: 3 }],
  geo_equal: [F('line'), F('point'), F('right')],
  geo_anglename: [{}, { set: 4 }, { set: 'r', src: 'deg' }, { src: 'deg', form: 'list' }, { ask: 'right' }, { ask: 'acute' }, { ask: 'cmp' }, { set: 2 }],
  geo_measure: [{}, { typ: 1 }, { tf: 1 }], geo_estimate: [{}], geo_drawangle: [{}],
  geo_turndeg: [F('clock'), F('compass'), F('fact')],
  geo_face: [{ unit: 'deg' }, { ans: 'letter', who: 'arrow' }, { ans: 'arrow', who: 'arrow' }],
  geo_turn: [{}, { two: 1 }, { dir: 1, look: 'compass', form: 'list' }, { dir: 1, look: 'clock', form: 'list' }, { look: 'compass' }],
  geo_linename: [{}, { tf: 1 }], geo_linepair: [{}, { ask: 'perp' }, { w: 'word' }]
};
const pages = [[[{ type: 'geo_angle', params: { grade: 'G4', k: 'line' } }, { type: 'geo_measure', params: { grade: 'G4' } }], { count: 8, level: 'mixed' }], [[{ type: 'geo_turn', params: { grade: 'G2' } }], { count: 8, level: 'mixed' }]];
// the numbers printed on a tool (a protractor's scale, a clock's face) are part of the tool, not the answer
const noTool = (p, H) => { const t = (H.R.studentText(Object.assign({}, p, { picture: String(p.picture).replace(/<text[^>]*data-tool="1"[^>]*>[^<]*<\/text>/g, '') })).match(/\d[\d,.]*\d|\d/g) || []); return p.answerParts.some((a) => t.includes(a)); };
const leak = { geo_measure: (p, t, H) => noTool(p, H), geo_turndeg: (p, t, H) => noTool(p, H) };
module.exports = { leak, noTool, strand: 'geometry', strandId: 'geometry', solve, params, pages, storyNoName: true, util: { at, lines, dir, texts, near, round, pickItem, letter, choose } };
