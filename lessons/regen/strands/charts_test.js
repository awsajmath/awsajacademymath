// Checker for the chart types (lessons/regen/strands/charts.js): chart_bar, chart_pict, chart_tally.
//   node lessons/regen/strands/charts_test.js [runs]     (runs lessons/regen/strands_test.js on this strand, plus the checks below)
// Every answer is worked out here from the PICTURE and the words, never from the engine's values:
//   a bar chart   the scale numbers' positions give the scale; each bar's end is read against it (a block diagram: its
//                 colored blocks are counted); each bar belongs to the category label under (or beside) it
//   a pictogram   the key ("= 2 cars") and the key icon's area; each row's icons are measured (a half or quarter icon is
//                 that share of the key icon's area) and multiplied by the key
//   tally marks   every mark is one line (a gate's line across is the 5th)
// Then the question is read from the words: which categories it names, and how many / how many more / fewer / in all /
// the most / the least.
'use strict';

const num = (s) => Number(String(s).replace(/,/g, ''));
const FORM = { abc: 0, box: 1, line: 2 };
function formOf(p) { return p.choices ? 'abc' : p.line ? 'line' : 'box'; }
const attrs = (tag) => { const o = {}; for (const m of tag.matchAll(/([\w:-]+)="([^"]*)"/g)) o[m[1]] = m[2]; return o; };
function texts(svg) {
  return [...String(svg).matchAll(/<text\b([^>]*)>([^<]*)<\/text>/g)].map((m) => { const a = attrs(m[1]); return { x: +a.x, y: +a.y, fs: +a['font-size'], scale: a['data-scale'] === '1', label: a['data-label'] === '1', key: a['data-keylabel'] === '1', w: m[2].replace(/&amp;/g, '&') }; });
}
function shoelace(pts) { let a = 0; for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; a += p[0] * q[1] - q[0] * p[1]; } return Math.abs(a) / 2; }
// every pictogram icon: its centre and its area
function iconsOf(svg) {
  const out = [];
  for (const m of String(svg).matchAll(/<(rect|circle|polygon|path)\b([^>]*data-icon="1"[^>]*)>/g)) {
    const a = attrs(m[2]);
    if (m[1] === 'rect') out.push({ cx: +a.x + a.width / 2, cy: +a.y + a.height / 2, area: a.width * a.height });
    else if (m[1] === 'circle') out.push({ cx: +a.cx, cy: +a.cy, area: Math.PI * a.r * a.r });
    else if (m[1] === 'polygon') {
      const pts = a.points.split(' ').map((p) => p.split(',').map(Number));
      const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
      out.push({ cx: (Math.min(...xs) + Math.max(...xs)) / 2, cy: (Math.min(...ys) + Math.max(...ys)) / 2, area: shoelace(pts) });
    } else {
      // a slice of a circle: M centre L start A r,r 0 large 1 end Z (clockwise from the start)
      const d = /M([-\d.]+),([-\d.]+) L([-\d.]+),([-\d.]+) A([\d.]+),[\d.]+ 0 (\d) 1 ([-\d.]+),([-\d.]+) Z/.exec(a.d);
      const [cx, cy, sx, sy, r, , ex, ey] = d.slice(1).map(Number);
      let ang = Math.atan2(ey - cy, ex - cx) - Math.atan2(sy - cy, sx - cx);
      while (ang <= 0) ang += 2 * Math.PI;
      out.push({ cx, cy, area: ang / 2 * r * r });
    }
  }
  return out;
}
const near = (x, q) => Math.abs(x - Math.round(x / q) * q) < 0.02 * q;

// ---------------------------------------------------------- reading the picture
function readChart(p, H) {
  const svg = p.picture, T = texts(svg);
  const labels = T.filter((t) => t.label);
  const cats = labels.map((t) => t.w);
  if (/aria-label="tally marks"/.test(svg)) return { kind: 'marks', cats: [], vals: [(svg.match(/<line\b/g) || []).length] };
  if (/aria-label="tally chart"/.test(svg)) {
    const groups = [...svg.matchAll(/<g data-part="row\d+" transform="translate\(([-\d.]+),([-\d.]+)\)">(.*?)<\/g>/g)];
    const vals = labels.map((l) => { const g = groups.find((x) => Math.abs(+x[2] + 16 - (l.y - l.fs * 0.36)) < 20); return g ? (g[3].match(/<line\b/g) || []).length : 0; });
    return { kind: 'tally', cats, vals, unit: 1 };
  }
  if (/aria-label="(?:pictogram|picture graph)"/.test(svg)) {
    const key = T.find((t) => t.scale && /^= \d+ /.test(t.w)), k = +/^= (\d+)/.exec(key.w)[1];
    const ic = iconsOf(svg), ky = key.y - key.fs * 0.36;
    const keyIcon = ic.filter((i) => i.cx < key.x).sort((a, b) => Math.abs(a.cy - ky) - Math.abs(b.cy - ky))[0];
    const vals = labels.map((l) => {
      const cy = l.y - l.fs * 0.36;
      const mine = ic.filter((i) => i !== keyIcon && Math.abs(i.cy - cy) < 18 && i.cx > l.x);
      const share = mine.reduce((s, i) => s + i.area / keyIcon.area, 0);
      H.ok(near(share, 0.25), 'chart_pict: every icon is a whole icon, a half or a quarter');
      return Math.round(share * 4) / 4 * k;
    });
    const parts = ic.some((i) => i !== keyIcon && Math.abs(i.area / keyIcon.area - 1) > 0.02);
    return { kind: 'pict', cats, vals, k, unit: parts ? k / 4 : k };
  }
  if (/aria-label="double bar chart"/.test(svg)) return readDbar(svg, T, labels, cats, H);
  // a bar chart or a block diagram: the scale
  const sc = T.filter((t) => t.scale).map((t) => ({ v: num(t.w), x: t.x, y: t.y - (t.fs || 20) * 0.36 }));
  H.ok(sc.length >= 3, 'chart_bar: the scale has its numbers');
  const vert = Math.abs(sc[0].x - sc[1].x) < 1;          // the numbers in a column: the bars stand up
  const pos = (s) => (vert ? s.y : s.x), a = pos(sc[0]), per = (pos(sc[sc.length - 1]) - a) / (sc[sc.length - 1].v - sc[0].v);
  H.ok(sc.every((s) => Math.abs(pos(s) - (a + per * (s.v - sc[0].v))) < 0.6), 'chart_bar: the scale numbers are evenly spaced');
  const step = sc[1].v - sc[0].v;
  if (/aria-label="block diagram"/.test(svg)) {
    const blocks = [...svg.matchAll(/<rect\b([^>]*data-block="1"[^>]*)>/g)].map((m) => attrs(m[1]));
    const vals = labels.map((l) => blocks.filter((b) => +b.x <= l.x && l.x <= +b.x + +b.width).length);
    // each column's top block meets the scale's mark for its count
    labels.forEach((l, i) => {
      const mine = blocks.filter((b) => +b.x <= l.x && l.x <= +b.x + +b.width);
      if (mine.length) { const topY = Math.min(...mine.map((b) => +b.y)); H.ok(Math.abs((topY - (sc[0].y - sc[0].v * per)) / per - vals[i]) < 0.05 || Math.abs(sc[0].y + vals[i] * per - topY) < 1, 'chart_bar: the blocks reach the scale mark for their count'); }
    });
    return { kind: 'block', cats, vals, step, unit: 1 };
  }
  const bars = [...svg.matchAll(/<rect\b([^>]*data-bar="1"[^>]*)>/g)].map((m) => attrs(m[1]));
  const zero = vert ? Math.max(...sc.map((s) => s.y)) : Math.min(...sc.map((s) => s.x));
  const vals = labels.map((l) => {
    const b = bars.find((r) => (vert ? +r.x <= l.x && l.x <= +r.x + +r.width : +r.y <= l.y && l.y - l.fs <= +r.y + +r.height));
    if (!b) return 0;
    const end = vert ? +b.y : +b.x + +b.width, v = (end - (vert ? zero : zero)) / per;
    return Math.round(v * 100) / 100;
  });
  const half = /stroke-dasharray|data-dbar="1"/.test(svg);   // a double bar lesson's chart (1 series): a bar may end halfway, no light lines
  vals.forEach((v) => H.ok(near(v, half ? step / 2 : step), 'chart_bar: every bar ends on a scale line' + (half ? ' or halfway between two' : '')));
  return { kind: 'bar', cats, vals: vals.map((v) => Math.round(v / (half ? step / 2 : step)) * (half ? step / 2 : step)), step, unit: half ? step / 2 : step };
}

// a double bar chart (charts.js drawDbar, the lesson's _yb56.dbar): the scale from the axis numbers; the key from its
// colored squares and the names beside them; each label's two bars (the ones over it), each read against the axis and
// named by its color in the key
function readDbar(svg, T, labels, cats, H) {
  const sc = T.filter((t) => t.scale).map((t) => ({ v: num(t.w), y: t.y - t.fs * 0.36, x: t.x }));
  H.ok(sc.length >= 3 && sc.every((s) => Math.abs(s.x - sc[0].x) < 1), 'chart_dbar: the scale numbers stand in a column');
  const per = (sc[sc.length - 1].y - sc[0].y) / (sc[sc.length - 1].v - sc[0].v);
  H.ok(sc.every((s) => Math.abs(s.y - (sc[0].y + per * (s.v - sc[0].v))) < 0.6), 'chart_dbar: the scale numbers are evenly spaced');
  const step = sc[1].v - sc[0].v, zero = sc[0].y - sc[0].v * per;
  const keyR = [...svg.matchAll(/<rect\b([^>]*data-key="1"[^>]*)>/g)].map((m) => attrs(m[1]));
  const keyT = T.filter((t) => t.key);
  const keys = keyR.map((r) => { const t = keyT.filter((x) => x.x > +r.x + +r.width && x.x - (+r.x + +r.width) < 20 && Math.abs(x.y - (+r.y + +r.height)) < 8)[0]; return { fill: r.fill, name: t ? t.w : null }; });
  H.ok(keys.length === 2 && keys.every((k) => k.name) && keys[0].fill !== keys[1].fill, 'chart_dbar: the key names 2 colors');
  const bars = [...svg.matchAll(/<rect\b([^>]*data-bar="1"[^>]*)>/g)].map((m) => attrs(m[1]));
  const slot = labels.length > 1 ? labels[1].x - labels[0].x : 100;
  const V = [labels.map(() => 0), labels.map(() => 0)];
  labels.forEach((l, i) => {
    const mine = bars.filter((b) => Math.abs(+b.x + b.width / 2 - l.x) < slot / 2).sort((a, b) => a.x - b.x);
    H.ok(mine.length === 2, 'chart_dbar: 2 bars over every label');
    mine.forEach((b, j) => {
      const k = keys.findIndex((x) => x.fill === b.fill);
      H.ok(k === j, 'chart_dbar: each bar has a key color, in the key\'s order');
      const v = (+b.y - zero) / per;
      H.ok(Math.abs(+b.y + +b.height - zero) < 0.6, 'chart_dbar: every bar stands on 0');
      H.ok(near(v, step / 2), 'chart_dbar: every bar ends on a line or halfway between two');
      if (k >= 0) V[k][i] = Math.round(v / (step / 2)) * (step / 2);
    });
  });
  const light = /stroke="#e3e8ef"/.test(svg);
  return { kind: 'dbar', cats, keys: keys.map((k) => k.name), V, step, light };
}
// round 3 (L4 round 3): which label has the most of one series, a difference of g, how many more using both series,
// Mo's claim, drawing a series (the key picture). Each is worked out from the bars read off the picture.
function seriesNamed(ql, keys) {
  return keys.map((k, j) => ({ j, i: ql.search(new RegExp('(?<![\\w-])' + k.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\w-])')) })).filter((x) => x.i >= 0).sort((a, b) => a.i - b.i).map((x) => x.j);
}
function labelAnswer(p, ch, i, H, score) {
  // the label i as the card asks for it: circled in place, a letter, or written on the line (every way the key lists)
  const full = (c) => FULL[c.toLowerCase()] || c;
  const forms = [...new Set([full(ch.cats[i]), full(ch.cats[i]).toLowerCase(), ch.cats[i], ch.cats[i].toLowerCase()])];
  if (p.line) { const value = (s) => forms.indexOf(String(s).trim()) >= 0; return { answer: [p.line.accept.find(value) || '?'], value, score }; }
  const k = p.choices.items.findIndex((it) => { const nm = named(it, ch.cats); return nm.length === 1 && nm[0] === i && (it === ch.cats[i] || it === full(ch.cats[i])); });
  H.ok(k >= 0, 'chart_dbar: the right label is among the choices');
  if (p.choices.style === 'circle') return { answer: [p.choices.items[k]], right: k, score };
  return { answer: [String.fromCharCode(65 + k)], right: k, score };
}
function solveDbar3(p, ch, H) {
  const q = p.prompt, ql = q.toLowerCase(), F = FORM[formOf(p)], V = ch.V, n = ch.cats.length;
  if (/^which \w+ has a difference of /.test(ql)) {
    const g = num(/a difference of ([\d,.]+) between/.exec(q)[1]);
    const G = ch.cats.map((c, i) => Math.abs(V[0][i] - V[1][i])), hit = G.map((x, i) => (x === g ? i : -1)).filter((i) => i >= 0);
    H.ok(hit.length === 1, 'chart_dbar: exactly one label has a difference of ' + g);
    // the closest other difference (Easier a step or more away, Same and Harder half a step), then the answer form
    const off = Math.min(...G.filter((x, i) => i !== hit[0]).map((x) => Math.abs(x - g)));
    return labelAnswer(p, ch, hit[0], H, [-off, p.line ? 1 : 0]);
  }
  if (/^(?:on )?which \w+ /.test(ql) && /\bthe most\b/.test(ql)) {
    const sn = seriesNamed(ql, ch.keys);
    H.ok(sn.length === 1, 'chart_dbar: the question names one series');
    const xs = V[sn[0]], top = Math.max(...xs), i = xs.indexOf(top);
    H.ok(xs.filter((x) => x === top).length === 1, 'chart_dbar: exactly one tallest bar of that series');
    const gap = top - Math.max(...xs.filter((x, k) => k !== i));
    return labelAnswer(p, ch, i, H, [-gap]);
  }
  if (/\buse both\b/.test(ql)) {
    const nm = named(q, ch.cats);
    H.ok(nm.length === 2 && /how many more/.test(ql) && seriesNamed(ql, ch.keys).length === 0, 'chart_dbar: how many more, 2 labels, both series');
    const T = (i) => V[0][i] + V[1][i], ans = T(nm[0]) - T(nm[1]);
    H.ok(ans > 0, 'chart_dbar: the first label has more in all');
    return numAnswer(p, ans, H, [F]);
  }
  const mo = /^(\w+) says: “More (.+?) chose (.+?) than (.+?)\.”/.exec(q);
  if (mo) {
    const d = named(mo[3], ch.cats), sn = seriesNamed(mo[0].toLowerCase(), ch.keys);
    H.ok(d.length === 1 && sn.length === 2, 'chart_dbar: Mo names one label and both series');
    const c = sn[0], big = sn[1], a0 = V[0][d[0]], a1 = V[1][d[0]];
    H.ok(V[c][d[0]] < V[big][d[0]], 'chart_dbar: Mo is really wrong');
    if (p.choices) {
      const k = p.choices.items.findIndex((it) => { const m = new RegExp('^' + ch.keys[0] + ': ([\\d,]+), ' + ch.keys[1] + ': ([\\d,]+)$').exec(it); return m && num(m[1]) === a0 && num(m[2]) === a1; });
      H.ok(k >= 0 && p.choices.items.length === 3 && new Set(p.choices.items).size === 3, 'chart_dbar: the right pair is among 3 different choices');
      return { answer: [String.fromCharCode(65 + k)], right: k, score: [F] };
    }
    const bk = ch.keys[big], diff = V[big][d[0]] - V[c][d[0]];
    if (p.line) {
      const value = (s) => { const m = /^(.+?)(?: has|,|:) ([\d,]+) more(?: [a-z]+)?$/i.exec(String(s).trim()); return !!m && m[1].toLowerCase() === bk.toLowerCase() && num(m[2]) === diff; };
      return { answer: [p.line.accept.find(value) || '?'], value, score: [F] };
    }
    return { answer: [fmtN(a0), fmtN(a1), /(\d+)$/.exec(bk)[1]], score: [F] };
  }
  return null;
}
function numAnswer(p, ans, H, score) {
  const value = (s) => { const m = /^([\d,]+)(?: [a-zA-Z -]+)?$/.exec(String(s).trim()); return m ? num(m[1]) === ans : String(s).trim() === H.R.kit.words(ans); };
  if (p.choices) { H.ok(p.choices.items.length === 3 && new Set(p.choices.items).size === 3, 'chart: Easier has 3 different choices (A, B, C)'); const i = p.choices.items.findIndex((x) => num(x) === ans); return { answer: [String.fromCharCode(65 + i)], right: i, score }; }
  if (p.line) return { answer: [p.line.accept.find(value) || '?'], value, score };
  return { answer: [fmtN(ans)], score };
}
// draw a series: the page has the other series' bars only; the key picture (meta.keyPicture) has both, and the drawn
// series' bars are the values the words give, each ending on its line or halfway (read from the key picture's own bars)
function solveDraw(p, H) {
  const m = /^Draw the (.+?) bars\. (.+?): ((?:[A-Za-z]+ [\d,]+, )*[A-Za-z]+ [\d,]+)\.$/.exec(p.prompt);
  H.ok(!!m && m[1] === m[2] && !!(p.meta && p.meta.keyPicture), 'chart_dbar draw: the words name the series and its values');
  const kp = Object.assign({}, p, { picture: p.meta.keyPicture }), T = texts(kp.picture), labels = T.filter((t) => t.label);
  const ch = readDbar(kp.picture, T, labels, labels.map((t) => t.w), H), j = ch.keys.indexOf(m[1]);
  H.ok(j >= 0, 'chart_dbar draw: the series is in the key');
  const want = m[3].split(', ').map((x) => { const k = x.lastIndexOf(' '); return [x.slice(0, k), num(x.slice(k + 1))]; });
  H.ok(want.length === ch.cats.length && want.every((w, i) => w[0] === ch.cats[i] && w[1] === ch.V[j][i]), 'chart_dbar draw: the key picture draws the values the words give');
  // the page: the same chart without that series (its key stays), the other series' bars as on the key
  const bars = [...p.picture.matchAll(/<rect\b([^>]*data-bar="1"[^>]*)>/g)].map((x) => attrs(x[1]));
  const keyR = [...p.picture.matchAll(/<rect\b([^>]*data-key="1"[^>]*)>/g)].map((x) => attrs(x[1]));
  const kb = [...kp.picture.matchAll(/<rect\b([^>]*data-bar="1"[^>]*)>/g)].map((x) => attrs(x[1]));
  H.ok(keyR.length === 2 && bars.length === ch.cats.length && bars.every((b) => b.fill === keyR[1 - j].fill) && bars.every((b) => kb.some((k) => k.x === b.x && k.y === b.y && k.height === b.height)), 'chart_dbar draw: the page shows only the other series\' bars, as on the key');
  const key = ch.cats.map((c, i) => c + ' ' + fmtN(ch.V[j][i])).join(', ');
  return { answer: [], key, score: [ch.V[j].filter((v) => v % ch.step !== 0).length] };
}
function solveDbar(p, ch, H) {
  const r3 = solveDbar3(p, ch, H);
  if (r3) return r3;
  const q = p.prompt.replace(/ (?:Circle|Write) the answer\.$/, ''), ql = q.toLowerCase();
  const day = [...new Set(named(q, ch.cats))];
  H.ok(day.length === 1, 'chart_dbar: the question names one label (' + q + ')');
  const d = day[0];
  const sn = ch.keys.map((k, j) => ({ j, i: ql.search(new RegExp('(?<![\\w-])' + k.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\w-])')) })).filter((x) => x.i >= 0).sort((a, b) => a.i - b.i).map((x) => x.j);
  const a = (j) => ch.V[j][d];
  let ans;
  if (/how many (?:more|fewer)|\bdifference\b/.test(ql)) {
    H.ok(sn.length === 2, 'chart_dbar: how many more names both series');
    ans = Math.abs(a(0) - a(1));
    if (/how many more/.test(ql)) H.ok(a(sn[0]) > a(sn[1]), 'chart_dbar: "how many more" names the bigger one first');
    if (/how many fewer/.test(ql)) H.ok(a(sn[0]) < a(sn[1]), 'chart_dbar: "how many fewer" names the smaller one first');
  } else if (/\bin all\b|altogether|in total/.test(ql)) ans = a(0) + a(1);
  else { H.ok(sn.length === 1, 'chart_dbar: the question names one series'); ans = a(sn[0]); }
  const A = fmtN(ans);
  const value = (s) => { const m = /^([\d,]+)(?: [a-zA-Z -]+)?$/.exec(String(s).trim()); return m ? num(m[1]) === ans : String(s).trim() === H.R.kit.words(ans); };
  const score = [FORM[formOf(p)]];
  if (p.choices) { H.ok(p.choices.items.length === 3 && new Set(p.choices.items).size === 3, 'chart: Easier has 3 different choices (A, B, C)'); const i = p.choices.items.findIndex((x) => num(x) === ans); return { answer: [String.fromCharCode(65 + i)], right: i, score }; }
  if (p.line) return { answer: [p.line.accept.find(value) || '?'], value, score };
  return { answer: [A], score };
}
const fmtN = (n) => Number(n).toLocaleString('en-US', { maximumFractionDigits: 2 });

// ---------------------------------------------------------- reading the question
// a chart's short day and month names, and the full names a question uses
const FULL = { mon: 'Monday', tue: 'Tuesday', wed: 'Wednesday', thu: 'Thursday', fri: 'Friday', sat: 'Saturday', sun: 'Sunday',
  jan: 'January', feb: 'February', mar: 'March', apr: 'April', jun: 'June', jul: 'July', aug: 'August', sep: 'September', oct: 'October', nov: 'November', dec: 'December' };
function named(q, cats) {
  const hits = [];
  const al = cats.map((c) => FULL[c.toLowerCase()] || c);
  [...cats, ...al].sort((a, b) => b.length - a.length).forEach((c0) => {
    const c = c0, ci = cats.indexOf(c0) >= 0 ? cats.indexOf(c0) : al.indexOf(c0);
    const re = new RegExp('(?<![\\w-])' + c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?=s?(?![\\w-]))', 'gi');
    for (const m of q.matchAll(re)) if (!hits.some((h) => !(m.index + m[0].length <= h.i || m.index >= h.i + h.n))) hits.push({ i: m.index, n: m[0].length, c: ci });
  });
  return hits.sort((a, b) => a.i - b.i).map((h) => h.c);
}
function solveChart(p, H) {
  if (/^Draw the .+? bars\. /.test(p.prompt)) return solveDraw(p, H);
  const ch = readChart(p, H), { cats, vals } = ch;
  if (ch.kind === 'dbar') return solveDbar(p, ch, H);
  const q = p.prompt.replace(/^The scale goes up in \d+s\. /, '').replace(/ (?:Circle|Write) the answer\.$/, ''), ql = q.toLowerCase();
  // the instruction word "Circle" (Circle. / Circle the ...) is not the category circle
  const nm = [...new Set(named(q.replace(/(^|[.?!] )Circle(?=[.]| the | all )/g, '$1~'), cats))];
  let ans = null, pick = null;
  if (ch.kind === 'marks' || /count the tally marks/.test(ql)) ans = vals[0];
  else if (/how many (?:more|fewer)|\bdifference between\b/.test(ql)) { H.ok(nm.length === 2, 'chart: how many more names two'); ans = Math.abs(vals[nm[0]] - vals[nm[1]]); }
  else if (/^are there more /.test(ql)) pick = vals[nm[0]] > vals[nm[1]] ? nm[0] : nm[1];
  else if (/\b(?:most|biggest|tallest|greatest)\b/.test(ql) && !/how many/.test(ql)) pick = vals.indexOf(Math.max(...vals));
  else if (/\b(?:least|fewest|smallest)\b/.test(ql) && !/how many/.test(ql)) pick = vals.indexOf(Math.min(...vals));
  else if (/in all|altogether|in total|in the class|voted\b|total\b/.test(ql) && nm.length < 2) ans = vals.reduce((a, b) => a + b, 0);
  else if (nm.length >= 2) ans = nm.reduce((s, i) => s + vals[i], 0);
  else if (nm.length === 1) ans = vals[nm[0]];
  else if (cats.length === 1) ans = vals[0];
  H.ok(ans != null || pick != null, 'chart: the question is read (' + p.prompt + ')');
  // the score: Easier < Same < Harder
  let score;
  if (pick != null) {
    const pool = /^are there more /.test(ql) ? nm.map((i) => vals[i]) : vals, v = vals[pick];
    H.ok(pool.filter((x) => x === v).length === 1, 'chart: exactly one is the most (least)');
    const rest = pool.filter((x) => x !== v), gap = Math.min(...rest.map((x) => Math.abs(x - v)));
    score = [-gap / (ch.unit || 1) * (ch.kind === 'bar' && ch.unit !== ch.step ? 1 : 2)];
    score = [-gap];
    const item = cats[pick];
    if (p.choices.style === 'circle') return { answer: [item], right: p.choices.items.indexOf(item), score };
    return { answer: [String.fromCharCode(65 + p.choices.items.indexOf(item))], right: p.choices.items.indexOf(item), score };
  }
  const A = String(Math.round(ans * 100) / 100);
  const value = (s) => { const m = /^(?:(\d+) − (\d+) = )?([\d,]+)(?: [a-zA-Z -]+)?$/.exec(String(s).trim()); if (!m) return /data-dbar/.test(p.picture) && String(s).trim() === H.R.kit.words(+A); return num(m[3]) === +A && (!m[1] || +m[1] - +m[2] === +A); };
  score = [FORM[formOf(p)]];
  if (p.choices) H.ok(p.choices.items.length === 3 && new Set(p.choices.items).size === 3, 'chart: Easier has 3 different choices (A, B, C)');
  if (p.choices) { const i = p.choices.items.findIndex((x) => num(x) === +A); return { answer: [String.fromCharCode(65 + i)], right: i, score }; }
  if (p.line) return { answer: [p.line.accept.find(value) || '?'], value, score };
  if (/^\[\] − \[\] = \[\]$/.test(p.frame)) { const big = nm.map((i) => vals[i]).sort((a, b) => b - a); return { answer: [String(big[0]), String(big[1]), A], score }; }
  return { answer: [/data-dbar/.test(p.picture) ? fmtN(+A) : A], score };
}
const solve = { chart_bar: solveChart, chart_pict: solveChart, chart_tally: solveChart };

// the numbers of the scale (data-scale) are the tool, not the answer: the answer may not be anywhere else on the page
function noScale(p, text0, H) {
  // (a chart's labels, when the answer is one of them, are the tool too: data-tool)
  const pic = p.picture.replace(/<text[^>]*data-(?:scale|tool)="1"[^>]*>[^<]*<\/text>/g, '');
  const text = H.R.studentText(Object.assign({}, p, { picture: pic }));
  if (p.line) { const flat = text.replace(/\s+/g, ' ').toLowerCase(); return p.line.accept.some((a) => flat.indexOf(a.toLowerCase()) >= 0); }
  const toks = (text.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
  // Mo's 3 boxes (leak 'joined'): the 2 bars read may not be on the page; the last box is one of the 2 grades printed there
  const parts = p.leak === 'joined' && /\[\] has more\.$/.test(p.frame) ? p.answerParts.slice(0, -1) : p.answerParts;
  return parts.some((a) => toks.includes(String(a).replace(/,/g, '')));
}
const leak = { chart_bar: noScale, chart_pict: noScale, chart_tally: noScale };

// ---------------------------------------------------------- what to sweep (the lessons' own chart looks)
const BAR_A = { f: 'a', o: 'v', w: 502, h: 360, fs: 24, tw: '700', cfs: 24, cw: '700', step: 1, top: 10, cols: ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828'], title: 'Our favorite fruit', tfs: 26, ylab: 'children', yfs: 24, cats: ['apple', 'banana', 'grapes', 'orange'] };
const BAR_AH = { f: 'a', o: 'h', w: 506, h: 320, fs: 24, tw: '700', cfs: 24, cw: '700', step: 2, top: 10, cols: ['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828'], title: 'Our favorite sport', tfs: 26, xlab: 'children', half: 1, cats: ['soccer', 'basketball', 'swimming', 'running'] };
const BAR_A10 = { f: 'a', o: 'v', w: 515, h: 360, fs: 24, tw: '700', cfs: 24, cw: '700', step: 10, top: 80, cols: ['#2f6fd1', '#f2c300', '#3f9b3a'], title: 'Points in a game', tfs: 26, ylab: 'points', yfs: 24, half: 1, cats: ['Sam', 'Ali', 'Teddy'] };
const BAR_B = { f: 'b', o: 'v', w: 544, h: 302, fs: 34, tw: '400', cfs: 34, cw: '700', step: 2, top: 10, bw: 80, gap: 24, cols: ['#5fb5ee', '#f6a04d', '#8fd18a', '#ffd84d'], ylab: 'Children', yfs: 32, cats: ['Art', 'Music', 'PE', 'Math'] };
const BAR_B1 = { f: 'b', o: 'v', w: 394, h: 264, fs: 26, tw: '400', cfs: 26, cw: '700', step: 1, top: 8, bw: 104, gap: 36, cols: ['#e8574f', '#5aa9e6'], cats: ['Red', 'Blue'] };
const BAR_B4 = { f: 'b', o: 'v', w: 608, h: 452, fs: 34, tw: '400', cfs: 34, cw: '700', step: 4, top: 20, bw: 104, gap: 36, cols: ['#5fb5ee', '#f6a04d', '#8fd18a', '#ffd84d'], ylab: 'Children', yfs: 32, cats: ['Apple', 'Banana', 'Grape', 'Orange'] };
const BAR_B5 = { f: 'b', o: 'v', w: 494, h: 302, fs: 34, tw: '400', cfs: 34, cw: '700', step: 5, top: 30, bw: 80, gap: 24, cols: ['#5fb5ee', '#f6a04d', '#8fd18a'], ylab: 'Children', yfs: 32, cats: ['Walk', 'Car', 'Bus'] };
const BLOCK = { f: 'k', o: 'v', w: 390, h: 323, fs: 22, tw: '400', cfs: 22, cw: '700', step: 1, top: 10, cols: ['#c59be6', '#8fd18a', '#5fb5ee', '#ffd84d'], cell: 1, cats: ['cat', 'dog', 'fish', 'bird'] };
const PICT_T = { f: 't', w: 452, h: 389, sym: 'square', k: 2, unit: 'cars', fs: 26, s: 40, col: '#5fb5ee', head: ['Color', 'Number of cars'], parts: 2, max: 6, cats: ['red', 'blue', 'white', 'yellow'] };
const PICT_STAR = { f: 't', w: 401, h: 449, sym: 'star', k: 10, unit: 'ice creams', fs: 26, s: 40, col: '#f6a04d', head: ['Day', 'Ice creams sold'], parts: 2, max: 4, cats: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] };
const PICT_1 = { f: 't', w: 517, h: 389, sym: 'square', k: 1, unit: 'child', fs: 26, s: 40, col: '#5fb5ee', head: ['Sandwich', 'Number of children'], parts: 1, max: 7, cats: ['cheese', 'egg', 'chicken', 'tuna'] };
const PICT_TRI = { f: 't', w: 452, h: 329, sym: 'triangle', k: 1, unit: 'teacher', fs: 26, s: 40, col: '#7cc16b', head: ['Lunch', 'Number of teachers'], parts: 1, max: 6, cats: ['fish', 'rice', 'salad'] };
const PICT_R4 = { f: 'r', w: 462, h: 408, sym: 'circle', k: 4, unit: 'points', fs: 34, s: 67, lw: 150, rh: 80, col: '#5fb5ee', parts: 4, max: 4, cats: ['Team A', 'Team B', 'Team C', 'Team D'] };
const PICT_R2 = { f: 'r', w: 626, h: 328, sym: 'circle', k: 2, unit: 'books', fs: 34, s: 67, lw: 170, rh: 80, col: '#c59be6', parts: 2, max: 5, cats: ['Sara', 'Omar', 'Huda'] };
const PICT_RC = { f: 'r', w: 428, h: 228, sym: 'circle', k: 1, unit: 'child', fs: 26, s: 44, lw: 120, rh: 58, col: '#5fb5ee', cols: ['#e8574f', '#5aa9e6', '#8fd18b'], parts: 1, max: 6, cats: ['Red', 'Blue', 'Green'] };
// the G5 double bar charts (_yb56.dbar, read by charts_params.read_dbar from the lesson's own pictures)
const DB_LUNCH = { f: 'd', cats: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu'], full: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday'], keys: ['School lunch', 'Home lunch'], cols: ['#2f6fd1', '#f2a33a'], step: 2, top: 16, minor: 1, ylab: 'Children', fs: 24, ph: 250, cw: 112 };
const DB_MUSEUM = { f: 'd', cats: ['Jan', 'Feb', 'Mar', 'Apr'], full: ['January', 'February', 'March', 'April'], keys: ['Adults', 'Children'], cols: ['#2f6fd1', '#f2a33a'], step: 200, top: 1000, minor: 100, ylab: 'Visitors', fs: 24, ph: 250, cw: 140 };
const DB_SPORT = { f: 'd', cats: ['Football', 'Basketball', 'Swimming', 'Running'], keys: ['Grade 4', 'Grade 5'], cols: ['#2f6fd1', '#f2a33a'], step: 2, top: 16, ylab: 'Students', fs: 22, ph: 210, cw: 120 };
const DB_ONE = { f: 'd', cats: ['Apples', 'Dates', 'Grapes'], cols: ['#2f6fd1'], step: 2, top: 12, fs: 24, ph: 170, cw: 110 };
const DBAR = [
  { S: DB_LUNCH, ask: 'one', q: 'How many children had {slow} on {a}?', unit: 'children', af: 'box', hl: 1 },
  { S: DB_LUNCH, ask: 'more', ser: [0, 1], q: 'How many more children had {slow} than {tlow} on {a}?', unit: 'more children', af: 'box', hl: 1 },
  { S: DB_LUNCH, ask: 'fewer', ser: [1, 0], q: 'How many fewer children had {slow} than {tlow} on {a}?', unit: 'fewer children', af: 'box', hl: 0 },
  { S: DB_MUSEUM, ask: 'one', q: 'How many {slow} visited the museum in {a}?', unit: '{slow}', af: 'box', hl: 0 },
  { S: DB_MUSEUM, ask: 'diff', ser: [0, 1], q: 'Find the difference between {slow} and {tlow} in {a}.', unit: 'visitors', af: 'box', hl: 1 },
  { S: DB_SPORT, ask: 'one', q: 'How many {s} students chose {alow}?', unit: 'students', af: 'box', hl: 0 },
  { S: DB_SPORT, ask: 'more', ser: [0, 1], q: 'How many more {s} than {t} students chose {alow}?', unit: 'more students', af: 'box', hl: 0 },
  { S: DB_SPORT, ask: 'total', q: 'How many students chose {alow} in all?', unit: 'students', af: 'box', hl: 1 },
  { S: DB_ONE, ask: 'one', q: 'Read the bar for {alow}.', unit: 'children', af: 'box', hl: 0 }
];
// round 3 (L4 round 3, the 6 left): most of one series, a difference of g, both series, Mo's claim, drawing a series
const DB_CLASS = { f: 'd', cats: ['Blue', 'Yellow', 'Green', 'Red'], keys: ['Class A', 'Class B'], cols: ['#2f6fd1', '#f2a33a'], step: 2, top: 14, ylab: 'Votes', fs: 22, ph: 230, cw: 120 };
const DBAR3 = [
  { S: DB_LUNCH, ask: 'dmost', ser: [1], q: 'On which day did the most children have {slow}?', ch: 'circle', af: 'pick', hl: 0 },
  { S: DB_SPORT, ask: 'dmost', ser: [1], q: 'Which sport did the most {s} students choose? Circle one.', ch: 'circle', af: 'pick', hl: 0 },
  { S: DB_SPORT, ask: 'dgap', q: 'Which sport has a difference of {g} between the grades? Circle one.', g: 3, ch: 'list', af: 'pick', hl: 1 },
  { S: DB_SPORT, ask: 'both', q: 'How many more students chose {alow} than {blow}? Use both grades.', nm: [0, 2], unit: 'more students', af: 'box', hl: 0 },
  { S: DB_SPORT, ask: 'mo', ser: [1, 0], q: 'Mo says: “More {s} students chose {alow} than {t}.” Explain why Mo is wrong.', nm: [2], noun: 'students', af: 'box', hl: 0 },
  { S: DB_CLASS, ask: 'draw', ser: [1], q: 'Draw the {s} bars. {s}: {list}.', af: 'draw', given: [6, 9, 10, 7], hl: 1 }
];
const TALLY_T = { f: 't', fs: 26, head: ['Shape', 'Tally'], cats: ['square', 'triangle', 'circle'] };
const g = (x) => ({ grades: [x] });
const params = {
  chart_bar: [
    Object.assign(g('G2'), { S: BAR_A, ask: 'one', q: 'Find how many children chose {a}.', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_A, ask: 'more', q: 'Find how many more children chose {a} than {b}.', fr: 'sentence', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_A, ask: 'total', q: 'Use the fruit chart. Find how many children are in the class.', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_AH, ask: 'one', q: 'The scale goes up in 2s. Find how many children chose {a}.', unit: 'children', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: BAR_A10, ask: 'one', q: 'Find how many points {a} got.', unit: 'points', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: BAR_A10, ask: 'most', q: 'Circle the day with the most children.', ch: 'list', nch: 3, af: 'pick1', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B, ask: 'one', q: 'How many children chose {a}?', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: BAR_B1, ask: 'more', q: 'How many more chose {a} than {b}?', unit: 'more', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B4, ask: 'fewer', q: 'How many fewer children chose {a} than {b}?', unit: 'fewer children', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B4, ask: 'sum', q: 'How many children chose {a} and {b} in all?', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: BAR_B5, ask: 'one', q: 'How many children {a} to school?', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: BLOCK, ask: 'one', q: 'Find how many children chose a {a}.', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: BLOCK, ask: 'least', q: 'Circle the least popular pet.', ch: 'circle', af: 'pick1', hl: 0 }),
    Object.assign(g('G1'), { S: BLOCK, ask: 'sum', q: 'Find how many children chose a {a}, a {b} or a {c}. Write the number.', nm: [0, 1, 2], af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: Object.assign({}, BAR_B, { cats: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], full: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] }), ask: 'sum', q: 'How many hours of sun on {a} and {b} in all?', nm: [0, 1], unit: 'hours', af: 'box', hl: 1 }),
    Object.assign(g('G3'), { S: Object.assign({}, BAR_B, { cats: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], full: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'] }), ask: 'more', q: 'How many more hours of sun on {a} than on {b}?', nm: [0, 1], unit: 'more hours', af: 'box', hl: 0 })
  ].concat(DBAR.concat(DBAR3).map((x) => Object.assign(g('G5'), x))),
  chart_pict: [
    Object.assign(g('G2'), { S: PICT_T, ask: 'more', q: 'Find how many more {a} cars than {b} cars.', unit: 'more', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: PICT_STAR, ask: 'one', q: 'Find how many ice creams were sold on {a}.', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: PICT_STAR, ask: 'most', q: 'On which day were the most ice creams sold? Circle.', ch: 'circle', af: 'pick1', hl: 0 }),
    Object.assign(g('G1'), { S: PICT_1, ask: 'one', q: 'Find how many children chose {a}.', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: PICT_1, ask: 'sum', q: 'Find how many children chose {a} or {b}.', unit: 'children', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: PICT_TRI, ask: 'most', q: 'Which lunch did the most teachers have? Circle.', ch: 'circle', af: 'pick1', hl: 0 }),
    Object.assign(g('G3'), { S: PICT_R4, ask: 'one', q: 'How many points did {a} score?', unit: 'points', af: 'box', hl: 1 }),
    Object.assign(g('G3'), { S: PICT_R4, ask: 'total', q: 'How many points did the 4 teams score in all?', af: 'box', hl: 0 }),
    Object.assign(g('G3'), { S: PICT_R2, ask: 'one', q: 'How many books did {a} read?', unit: 'books', af: 'box', hl: 1 }),
    Object.assign(g('G2'), { S: PICT_RC, ask: 'one', q: 'How many chose {a}?', unit: 'children', af: 'box', hl: 0 })
  ],
  chart_tally: [
    Object.assign(g('G1'), { S: { f: 'm', mh: 70, ms: 18, mg: 30, sw: 3.2 }, ask: 'count', q: 'Count the tally marks.', af: 'box', hl: 0 }),
    Object.assign(g('G2'), { S: { f: 'm' }, ask: 'count', q: 'Count the tally marks.', af: 'box', hl: 1 }),
    Object.assign(g('G1'), { S: TALLY_T, ask: 'more', q: 'Find how many more {a}s than {b}s.', unit: 'more', af: 'box', hl: 0 }),
    Object.assign(g('G1'), { S: TALLY_T, ask: 'more2', q: 'Are there more {a}s or {b}s? Circle.', ch: 'circle', af: 'pick1', hl: 0 })
  ]
};
const pages = [
  [[{ type: 'chart_bar', params: Object.assign({ grade: 'G2' }, params.chart_bar[0], { grades: undefined }) }], { count: 8, level: 'mixed' }],
  [[{ type: 'chart_pict', params: Object.assign({ grade: 'G2' }, params.chart_pict[0], { grades: undefined }) }, { type: 'chart_tally', params: { grade: 'G1', S: { f: 'm' }, ask: 'count', q: 'Count the tally marks.', af: 'box', hl: 0 } }], { count: 8, layout: 'sections' }]
];
pages.forEach((pg) => pg[0].forEach((it) => { delete it.params.grades; }));

// ---------------------------------------------------------- strand checks the shared runner calls (extra)
function extra(H) {
  const R = H.R;
  // Easier / Same / Harder: choices, boxes, a line, one step each; the Harder bar sits between two scale lines
  const P = Object.assign({ grade: 'G2' }, params.chart_bar[0]); delete P.grades;
  for (let s = 1; s <= 10; s++) {
    const e = R.generate('chart_bar', P, 'easier', s), m = R.generate('chart_bar', P, 'same', s), h = R.generate('chart_bar', P, 'harder', s);
    H.ok(e.choices && e.choices.items.length === 3 && !m.choices && m.boxes.length === 1 && h.line && h.line.accept.length >= 2, 'chart_bar: Easier choices, Same a box, Harder a line');
    H.ok(/The scale goes up in 2s\./.test(h.prompt) && /stroke-dasharray/.test(h.picture), 'chart_bar: Harder reads the scale in 2s, a bar between the lines');
    H.ok(m.frame === '[] children', 'chart_bar: Same keeps the printed words');
  }
  // the ladder core keeps all three answer forms
  const LD = require('../ladder.js');
  const c = LD.core('chart_bar', Object.assign({}, P, { tier: 1 }));
  H.ok(c.tiers.join() === '0,1,2' && c.at === 1, 'chart_bar: the ladder core is choices, boxes, line (' + c.tiers.join() + ')');
  // the lesson's colors and look are kept
  const q = R.generate('chart_bar', P, 'same', 3);
  H.ok(['#2f6fd1', '#f2c300', '#3f9b3a', '#d62828'].every((c2) => q.picture.indexOf(c2) >= 0) && q.picture.indexOf('Our favorite fruit') >= 0, 'chart_bar: the lesson\'s colors and title');
  // the scale numbers do not block an answer that is on the scale, but a number elsewhere does
  H.ok(!noScale(q, "", H), 'chart_bar: the scale is not a leak');
  // the double bar charts (Tim, 12 Dec): Easier drops to 1 bar (a plain chart, no key, every bar on a labeled line, A/B/C);
  // Same and Harder have both bars, the lesson's colors and the key; Same: light lines, the asked bar on one, number boxes;
  // Harder: no light lines, the asked bar between two lines, a writing line, the other color's bar among the mistakes
  DBAR.forEach((x) => {
    const P2 = Object.assign({ grade: 'G5' }, x), two = !!x.S.keys;
    for (let s = 1; s <= 12; s++) {
      const e = R.generate('chart_bar', P2, 'easier', s), m = R.generate('chart_bar', P2, 'same', s), h = R.generate('chart_bar', P2, 'harder', s);
      const tag = 'chart_dbar ' + x.ask + (two ? '' : ' (1 series)');
      H.ok(e.choices && e.choices.items.length === 3 && m.boxes.length === 1 && !m.choices && h.line, tag + ': Easier A/B/C, Same a box, Harder a line');
      H.ok(/aria-label="bar chart"/.test(e.picture) && !/data-key=/.test(e.picture) && !/#e3e8ef/.test(e.picture), tag + ': Easier is a plain bar chart, no key, no light lines');
      const ce = readChart(e, H);
      H.ok(ce.vals.every((v) => v % x.S.step === 0), tag + ': every Easier bar is on a labeled line');
      if (!two) {
        H.ok(/aria-label="bar chart"/.test(m.picture + h.picture) && !/data-key=/.test(m.picture + h.picture), tag + ': a 1-series lesson stays 1 series');
        const ch = readChart(h, H), d = named(h.prompt, ch.cats)[0];
        H.ok(ch.vals[d] % x.S.step !== 0, tag + ': Harder reads a bar between two lines');
        continue;
      }
      const tq = e.prompt.toLowerCase(), title = (/<text[^>]*>([^<]*)<\/text>/.exec(e.picture.replace(/<text[^>]*data-(?:scale|label|keylabel)="1"[^>]*>[^<]*<\/text>/g, '').replace(/<text[^>]*rotate[^>]*>[^<]*<\/text>/g, '')) || [])[1] || '';
      if (x.ask === 'one') {
        const j = x.S.keys.findIndex((k) => tq.indexOf(k.toLowerCase()) >= 0);
        H.ok(j >= 0 && title === x.S.keys[j] && e.picture.indexOf('fill="' + x.S.cols[j] + '"') >= 0 && e.picture.indexOf('fill="' + x.S.cols[1 - j] + '"') < 0, tag + ': Easier shows the asked series alone, in its own color, its name on top');
      } else {
        const lab = ce.cats.join('|');
        H.ok(lab === x.S.keys[x.ser ? x.ser[0] : 0] + '|' + x.S.keys[x.ser ? x.ser[1] : 1] && (x.S.full || x.S.cats).some((c) => c === title), tag + ': Easier shows the asked label\'s 2 bars, the label on top');
      }
      [m, h].forEach((p, k) => {
        H.ok(/aria-label="double bar chart"/.test(p.picture) && x.S.cols.every((c) => p.picture.indexOf('fill="' + c + '"') >= 0) && x.S.keys.every((kk) => p.picture.indexOf('>' + kk + '<') >= 0), tag + ': Same and Harder keep both bars, the colors and the key');
        H.ok(/#e3e8ef/.test(p.picture) === (k === 0), tag + ': light lines on Same only');
        const ch = readChart(p, H), d = named(p.prompt, ch.cats)[0];
        const sn = ch.keys.map((kk, j) => ({ j, i: p.prompt.toLowerCase().indexOf(kk.toLowerCase()) })).filter((y) => y.i >= 0).map((y) => y.j);
        const asked = x.ask === 'one' ? [ch.V[sn[0]][d]] : [ch.V[0][d], ch.V[1][d]];
        H.ok(asked.some((v) => v % x.S.step !== 0), tag + ': the asked bar ends ' + (k ? 'between two lines' : 'on a light line'));
        if (x.ask === 'one') H.ok(p.key.mistake.indexOf(String(ch.V[1 - sn[0]][d]).replace(/\B(?=(\d{3})+(?!\d))/g, ',') + ' = read the ' + colorOf(x.S.cols[1 - sn[0]])) === 0, tag + ': the first mistake is the other color\'s bar');
      });
      H.ok(m.frame === '[] ' + m.prompt.replace(/^.*$/, '') + m.frame.slice(3) && /^\[\] [a-z ]+$/.test(m.frame), tag + ': Same keeps the printed words');
    }
  });
  // round 3: the lesson's own double bar chart at every level (both series, the key, its colors); the ladder of each kind
  DBAR3.forEach((x) => {
    const P2 = Object.assign({ grade: 'G5' }, x), tag = 'chart_dbar ' + x.ask;
    for (let s = 1; s <= 12; s++) {
      const L = ['easier', 'same', 'harder'].map((lv) => R.generate('chart_bar', P2, lv, s)), [e, m, h] = L;
      L.forEach((p) => H.ok(/aria-label="double bar chart"/.test(p.picture) && x.S.cols.every((c) => p.picture.indexOf('fill="' + c + '"') >= 0) && x.S.keys.every((kk) => p.picture.indexOf('>' + kk + '<') >= 0), tag + ': the lesson\'s chart, both colors and the key'));
      const read = (p) => readChart(x.ask === 'draw' ? Object.assign({}, p, { picture: p.meta.keyPicture }) : p, H);
      const ce = read(e);
      if (x.ask === 'draw') {
        L.forEach((p) => H.ok(p.meta.check === 'teacher' && p.boxes.length === 0 && /bars match this chart/.test(p.meta.checkNote), tag + ': teacher-checked, no boxes'));
        const odd = L.map((p) => read(p).V[1].filter((v) => v % x.S.step !== 0).length);
        H.ok(odd[0] === 0 && odd[1] === 2 && odd[2] === 4, tag + ': Easier on the lines, Same 2 halfway, Harder all halfway (' + odd + ')');
        continue;
      }
      if (x.ask === 'dmost' || x.ask === 'dgap') {
        H.ok(e.choices && e.choices.items.length === 3 && m.choices && m.choices.style === (x.ch === 'list' ? 'list' : 'circle') && m.choices.items.length === Math.min(4, x.S.cats.length) && h.line && h.line.accept.length >= 2, tag + ': Easier 3 to circle (A/B/C), Same the lesson\'s labels, Harder a line');
        H.ok(/ Write it\.$/.test(h.prompt) && / Circle the answer\.$/.test(e.prompt), tag + ': Harder writes it, Easier circles the answer');
        H.ok(ce.V.every((row) => row.every((v) => v % x.S.step === 0)), tag + ': every Easier bar on a line');
      } else {
        H.ok(e.choices && e.choices.items.length === 3 && !m.choices && m.boxes.length === (x.ask === 'mo' ? 3 : 1) && h.line, tag + ': Easier A/B/C, Same boxes, Harder a line');
        H.ok(ce.V.every((row) => row.every((v) => v % x.S.step === 0)), tag + ': every Easier bar on a line');
      }
      if (x.ask === 'dmost') {
        // Easier: the wrong ones are the most of the other series and the fewest; Same / Harder: a taller bar of the other series
        const sn = x.ser[0], top = (p) => Math.max(...read(p).V[sn]), oth = (p) => Math.max(...read(p).V[1 - sn]);
        H.ok(oth(m) > top(m) && oth(h) > top(h), tag + ': Same and Harder have a taller bar of the other series');
        const ch = read(e), full = (i) => (x.S.full || x.S.cats)[i], items = e.choices.items;
        const om = ch.V[1 - sn].indexOf(Math.max(...ch.V[1 - sn])), fw = ch.V[sn].indexOf(Math.min(...ch.V[sn]));
        H.ok(items.indexOf(full(om)) >= 0 && items.indexOf(full(fw)) >= 0, tag + ': Easier\'s wrong ones: the other series\' most and the fewest');
      }
      if (x.ask === 'dgap') H.ok(/a difference of \d+ between/.test(m.prompt) && read(h).V[0].some((v, i) => Math.abs(v - read(h).V[1][i]) % x.S.step !== 0), tag + ': Harder\'s difference ends halfway');
      if (x.ask === 'both') {
        H.ok(m.frame === '[] more students' && /working space/.test(m.picture) && h.line.accept.indexOf(h.line.accept[0].replace(/ more students$/, '')) > 0, tag + ': Same keeps the working space and "[] more students"; Harder a line');
        const nm = named(e.prompt, ce.cats), d0 = ce.V[0][nm[0]] - ce.V[0][nm[1]], d1 = ce.V[1][nm[0]] - ce.V[1][nm[1]];
        H.ok(e.choices.items.map(num).indexOf(d0 + d1 + 2 * (ce.V[0][nm[1]] + ce.V[1][nm[1]])) >= 0 && e.choices.items.map(num).some((v) => v === Math.max(d0, d1)), tag + ': Easier\'s wrong ones: one grade only, everything added');
      }
      if (x.ask === 'mo') H.ok(m.frame === 'Grade 4: [] Grade 5: [] Grade [] has more.' && m.leak === 'joined', tag + ': Same keeps the lesson\'s 3 boxes');
    }
  });
}
const colorOf = (c) => require('./charts.js').util.colorName(c);

module.exports = { strand: 'charts', strandId: 'statistics-data', solve, params, pages, leak, extra, readChart, solveDbar };

if (require.main === module) {
  const cp = require('child_process'), path = require('path');
  const r = cp.spawnSync('node', [path.join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'charts'], { stdio: 'inherit' });
  process.exit(r.status);
}
