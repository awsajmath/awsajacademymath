// Checker for time2.js: clock times are read from the hands.   node lessons/regen/strands/time2_test.js [runs]
'use strict';
const parts = (p, n) => p.split('<g data-part="' + n + '"').slice(1), L = 'ABCD';
const right = (p, i) => ({ answer: [p.choices.style === 'list' ? L[i] : p.choices.items[i]], right: i });
const hands = (s) => { const l = [...s.matchAll(/<line x1="100" y1="100" x2="([\d.]+)" y2="([\d.]+)" stroke="(#\w+)"/g)].slice(0, 2).map((m) => ({ a: (Math.atan2(+m[1] - 100, 100 - +m[2]) * 180 / Math.PI + 360) % 360, c: m[3], l: Math.hypot(+m[1] - 100, +m[2] - 100) })); l.sort((a, b) => b.l - a.l); const m = Math.round(l[0].a / 6) % 60, h = Math.round((l[1].a - m / 2) / 30 + 12) % 12 || 12; if (Math.abs(((l[1].a - (h % 12 * 30 + m / 2)) + 540) % 360 - 180) > 0.6) throw new Error('the hour hand does not fit'); return h * 60 + m; };
const N = 720, md = (x) => ((x % N) + N) % N;
const say = (s) => { let m; if ((m = /(\d+) o’clock/.exec(s))) return md(+m[1] * 60); if ((m = /half past (\d+)/.exec(s))) return md(+m[1] * 60 + 30); if ((m = /quarter past (\d+)/.exec(s))) return md(+m[1] * 60 + 15); if ((m = /quarter to (\d+)/.exec(s))) return md(+m[1] * 60 - 15); if ((m = /(\d+) minutes? past (\d+)/.exec(s))) return md(+m[2] * 60 + +m[1]); if ((m = /(\d+) minutes? to (\d+)/.exec(s))) return md(+m[2] * 60 - +m[1]); throw new Error('no time in ' + s); };
const T = /(\d+):(\d\d)/g, tm = (s) => [...s.matchAll(T)].map((m) => +m[1] % 12 * 60 + +m[2]), dg = (t) => { t = md(t); return [String(Math.floor(t / 60) || 12), String(t % 60).padStart(2, '0')]; };
const cls = (s, d) => { const o = s % 60 + d % 60; return d >= 60 ? (o < 60 ? 3 : 4) : o < 60 ? (s % 10 || d % 10 ? 1 : 0) : 2; };
const len = (s) => { const h = /(\d+) hour/.exec(s), m = /(\d+) minute/.exec(s); return (h ? +h[1] * 60 : 0) + (m ? +m[1] : 0); };
const D = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const HP = { 'half an hour': 30, '1 hour': 60, 'a quarter of an hour': 15, 'three quarters of an hour': 45, '1 hour and a quarter': 75, '1 hour and a half': 90, '1 hour and three quarters': 105, '2 hours': 120 };
const solve = {
  ms_tclock(p, H) {
    const g = parts(p.picture, 'clock').map(hands), sc = [p.choices ? p.choices.items.length : 0];
    if (/clock that/.test(p.prompt)) { const w = say(p.prompt), h = g.map((x) => md(x) === w); H.ok(h.filter(Boolean).length === 1, 'ms_tclock: 1 clock fits'); return Object.assign(right(p, h.indexOf(true)), { score: sc }); }
    const add = /5 minutes later/.test(p.prompt) ? 5 : /1 hour later/.test(p.prompt) ? 60 : 0, t = md(g[0] + add);
    if (/^Circle the time/.test(p.prompt)) { const h = p.choices.items.map((x) => say(x) === t); H.ok(h.filter(Boolean).length === 1, 'ms_tclock: 1 time fits'); return Object.assign(right(p, h.indexOf(true)), { score: sc }); }
    if (/What time is it\? Circle/.test(p.prompt)) { const h = p.choices.items.map((x) => say(x) === t); H.ok(h.filter(Boolean).length === 1, 'ms_tclock: 1 time fits'); return Object.assign(right(p, h.indexOf(true)), { score: [0] }); }
    if (/says:/.test(p.prompt)) return Object.assign(right(p, say(p.prompt.replace(/.*later it is/, '')) === t ? 0 : 1), { score: [add ? 2 : 1] });
    const hh = Math.floor(t / 60) || 12, n = hh % 12 + 1, m = t % 60, f = p.frame, s = [add ? 2 : m % 5 ? 1 : /mm/.test('') ? 0 : m && !/quarter|half/.test(f) ? 0.5 : 1];
    if (/minutes/.test(f)) return { answer: / past /.test(f) ? [String(m), String(hh)] : [String(60 - m), String(n)], score: s }; return { answer: [String(/quarter to/.test(f) ? n : hh)], score: s };
  },
  ms_tdur(p, H) {
    const q = p.prompt, all = q + ' ' + (p.frame || ''), g = p.picture ? parts(p.picture, 'clock').map(hands) : [], dd = p.picture ? tm([...p.picture.matchAll(/data-dig="1"[^>]*>([^<]+)</g)].map((m) => m[1]).join(' ')) : [];
    const ti = g.length ? g : dd.length ? dd : tm(all.replace(/\[\]:\[\]/g, '')), ap = /[ap]\.m\./.exec(all);
    if (/end time|start time|does (it|the \w+) (end|start)|ends? at|What time/.test(q) && !/How long|how long/.test(q)) {
      const d = len(q), back = /ends at|ended at/.test(q), t = back ? md(ti[0] - d) : md(ti[0] + d), s0 = back ? t : ti[0]; H.ok(ti.length === 1 && d > 0, 'ms_tdur: a time and a length');
      if (p.choices) { const h = p.choices.items.map((x) => tm(x)[0] === t); H.ok(h.filter(Boolean).length === 1, 'ms_tdur: 1 time fits'); return Object.assign(right(p, h.indexOf(true)), { score: [cls(s0, d)] }); }
      return { answer: dg(t), score: [cls(s0, d)] };
    }
    H.ok(ti.length === 2, 'ms_tdur: 2 times ' + all); const d = md(ti[1] - ti[0]); return { answer: /hour/.test(p.frame) ? [String(Math.floor(d / 60)), String(d % 60)] : [String(d)], score: [cls(ti[0], d)] };
  },
  ms_tcmp(p) { const t = tm(p.prompt + ' ' + (p.story || '')), a = md(t[1] - t[0]), b = md(t[3] - t[2]), sc = [Math.max(cls(t[0], a), cls(t[2], b))]; return p.choices ? Object.assign(right(p, a > b ? 0 : 1), { score: sc }) : { answer: [String(a), String(b), a < b ? '<' : a > b ? '>' : '='], score: sc }; },
  ms_day(p) {
    const q = p.prompt + ' ' + (p.story || ''), X = /month/.test(q) ? M : D, n = X.length, two = /2 (days|months)|first/.test(q), names = q.match(new RegExp(X.join('|'), 'g')), i = X.indexOf(names[0]), s = two ? 2 : 1, a = /missing/.test(q) ? i + 1 : /after|tomorrow|comes in/.test(q) ? i + s : i - s, w = X[(a + n) % n];
    return Object.assign(right(p, p.choices.items.indexOf(w)), { score: [s * 10 + p.choices.items.length] });
  },
  ms_part(p) { const k = Object.keys(HP).sort((a, b) => b.length - a.length).find((x) => p.prompt.includes(x)), m = HP[k], sc = [[30, 60].includes(m) && !/quarter/.test(k) ? (m === 30 ? 0 : 0) : m < 60 ? 1 : 2]; if (p.choices) return Object.assign(right(p, p.choices.items.indexOf(m + ' minutes')), { score: [p.choices.items.length] }); if (/Compare/.test(p.prompt)) { const o = +/(\d+) minutes$/.exec(p.frame)[1]; return { answer: [String(m), m < o ? '<' : m > o ? '>' : '='], score: sc }; } return { answer: [String(m)], score: sc }; },
  ms_t24(p, H) {
    const mn = (s) => { const m = /(\d+):(\d\d)( [ap])?/.exec(s); return m[3] ? (+m[1] % 12 + (m[3] === ' p' ? 12 : 0)) * 60 + +m[2] : +m[1] * 60 + +m[2]; }, a = [...p.prompt.matchAll(/\d+:\d\d(?: [ap]\.m)?/g)].map((m) => mn(m[0]));
    if (/True/.test(p.prompt)) return Object.assign(right(p, a[0] === a[1] ? 0 : 1), { score: [a[0] % 30 === 0 ? 0 : a[0] >= 1140 || a[0] < 780 ? 2 : 1] }); const h = p.choices.items.map((x) => mn(x) === a[0]); H.ok(h.filter(Boolean).length === 1, 'ms_t24: 1 time fits'); return Object.assign(right(p, h.indexOf(true)), { score: [p.choices.items.length] });
  }
};
const KD = ['hour', 'half', 'qp', 'qt', 'past', 'to', 'mp', 'mt'];
const params = {
  ms_tclock: [].concat(...['write', 'clock', 'words', 'tf'].map((ask) => KD.map((kind) => ({ ask, kind })))), ms_tdur: [].concat(...[0, 1, 2, 3].map((mx) => [{ mx }, { mx, pic: 'clocks' }, { mx, pic: 'digital' }, { mx, pic: 'line' }, { mx, ask: 'end', ap: 'p.m.' }, { mx, ask: 'end', pic: 'line', ap: 'p.m.' }, { mx, ask: 'start', ap: 'a.m.' }, { mx, ask: 'end', abc: 1 }])),
  ms_tcmp: [{}, { ask: 'sign' }], ms_day: [].concat(...['day', 'month'].map((of) => ['after', 'before', 'missing'].map((ask) => ({ of, ask })))).concat([{ ask: 'tomorrow' }, { ask: 'yesterday' }]), ms_part: [{}, { ask: 'pick' }, { ask: 'sign' }], ms_t24: [{}, { dir: 'from24' }, { ask: 'tf' }, { ask: 'tf', dir: 'from24' }]
};
module.exports = { strand: 'time2', strandId: 'measurement', solve, params, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'time2'], { stdio: 'inherit' }).status);
