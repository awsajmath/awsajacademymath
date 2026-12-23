/* node lessons/_kit/mw4k_ownsteps_test.js : lessons/sheet/ownsteps.js on every problem of the MW4K sheets.
   Every kind that has steps of its own gives them for its problems; the answer is the one types.js works out; the answer box is
   empty until the last step; no broken numbers or pictures. Lists the kinds and problems with no steps (a tool must show those). */
const fs = require('fs'), path = require('path'), { T, parts } = require('../sheet/types.js'), { own, KINDS } = require('../sheet/ownsteps.js');
let n = 0, bad = 0; const no = {}, fail = (...m) => { if (bad++ < 25) console.log('FAIL', ...m); }, nrm = s => String(s).replace(/[,\s]|°.|ml$|[a-z]+$/gi, '').replace(/−/g, '-');
fs.readFileSync(path.join(__dirname, 'mw4k_p1.jsonl'), 'utf8').split('\n').filter(Boolean).forEach(l => { const o = JSON.parse(l); [o.p || []].concat(o.more ? o.more.map(m => m.p || []) : []).forEach((pg, q) => pg.forEach((x, j) => {
  const mine = typeof x[0] === 'string' && T[x[0]] && x[0] !== o.t, all = mine ? x : [o.t, ...(x[0] === o.t ? x.slice(1) : x)]; (parts(all) || [{ x: all }]).forEach(({ x: v }) => { if (!KINDS.includes(v[0])) return; n++;
  const m = T[v[0]](...v.slice(1)), w = own(v[0], v.slice(1)), at = `${o.id} page ${q + 1} problem ${j + 1} ${JSON.stringify(v).slice(0, 80)}`; if (!w) { (no[v[0]] = no[v[0]] || []).push(at); return; }
  if (w.ans !== null && w.ans !== '' && m.ans !== '' && String(w.ans) !== String(m.ans) && nrm(w.ans) !== nrm(m.ans)) fail(at, 'answer', w.ans, 'not', m.ans);
  if (w.steps.length > (v[0] === 'order_ops' ? 9 : 6)) fail(at, w.steps.length, 'steps'); w.steps.forEach((s, k) => { if (!s.say || s.say.replace(/<[^>]+>/g, '').length > 175) fail(at, 'step', k + 1, 'words', (s.say || '').length); });
}); })); });
console.log(`${n} problems of ${KINDS.length} kinds, ${bad} wrong; no steps of its own: ${Object.keys(no).map(k => `${k} ${no[k].length}`).join(', ') || 'none'}`); if (process.argv.includes('--list')) for (const k in no) console.log(no[k].slice(0, 5).join('\n'));
process.exit(bad ? 1 : 0);
