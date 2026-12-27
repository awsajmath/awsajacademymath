/* Steps for first-three tools that had none: the hand-written files gk1.js, g2.js ... in this folder call these functions; build.js turns them into
   lessons/player/tk/gaps/<grade>.js (data) and the row changes. Check a file with check.js.
     put(id, 'tool', work)            the tool stays in the row and gets these steps          id = 'lesson|problem'
     swap(id, 'tool', 'new', work)    the tool does not suit: another one stands in its place, with these steps (work null: the new one has its own)
     add(id, 'new', work)             a third tool for a row with 2
     off(id, 'tool', 'why')           it does not suit and nothing else does */
const vm = require('vm'), fs = require('fs'), path = require('path');
const range = (n, f) => Array.from({ length: Math.max(0, n) }, (_, i) => f ? f(i) : i), ands = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1], cm = n => Number(n).toLocaleString('en-US');
const us = eq => eq.replace(/\*[^*]+\*/g, t => t.replace(/ /g, '_'));
// S: [[words, picture], ...]
const kit = { range, ands, cm, sum: L => L.reduce((p, q) => p + q, 0),
  cnt: (eq, S, why, echo) => ({ do: 'cnt', eq: us(eq), S, why, echo }), cards: (eq, S, why, echo) => ({ do: 'cards', eq, S, why, echo }),
  bx: (eq, ...s) => ({ do: 'bx', st: 'bundle', eq, s }), cubes: (eq, ...s) => ({ do: 'bx', st: 'tower', eq, s }),
  paper: (C, R, eq, S, why, echo, o) => Object.assign({ do: 'paper', C, R, eq, S, why, echo }, o), bars: (rep, eq, S, why, echo) => ({ do: 'xbars', rep, eq, S, why, echo }),
  work: (kind, o) => Object.assign({ do: kind }, o) };
function load(files) {
  const out = [], say = (t, id, a, b, w) => { if (out.some(x => x.id === id && x.old === a && x.k === b)) throw new Error('twice: ' + [id, a || b].join(' ')); out.push({ t, id, old: a, k: b, work: w && JSON.parse(JSON.stringify(w)) || null }); };
  const env = Object.assign({ console, put: (id, k, w) => k === 'rod' ? say('swap', id, k, 'base10', w) : say('put', id, k, k, w), swap: (id, k, n, w) => say('swap', id, k, n, w), add: (id, n, w) => say('add', id, null, n, w), off: (id, k, why) => { say('off', id, k, null); out[out.length - 1].why = why; } }, kit);
  files.forEach(f => vm.runInNewContext(fs.readFileSync(f, 'utf8'), env, { filename: path.resolve(f) })); return out;
}
module.exports = { load, kit };
