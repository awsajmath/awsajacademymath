// What Show answer does on the slides of _kit/goal_match/<slug>.json, under the key of each slide:
//   "show"  the values of the empty boxes      -> player/show_answers.json
//   "draw"  the marks that finish the picture  -> _kit/show_pics/drawn.json   ([marks] = the first picture of this problem; {"1": [marks]} = that picture of the slide)
//   "pick"  the right choices                  -> _kit/show_pics/picks.json
// node _kit/goal_match_show.js [slug ...]     then: node _kit/show_pics/build_show_pics.js
// An exit slide has one entry for its questions together. Keys that no slide has any more (the old problems) are taken out of drawn, picks, skip and colors.
'use strict';
const { chromium } = require('playwright'), { spawnSync } = require('child_process'), fs = require('fs'), path = require('path'), os = require('os');
const K = __dirname, LES = path.join(K, '..'), D = path.join(K, 'goal_match'), only = process.argv.slice(2), J = f => JSON.parse(fs.readFileSync(f, 'utf8'));
const BUILD = path.join(K, 'show_pics/build_show_pics.js'), SP = n => path.join(K, 'show_pics', n + '.json'), same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const save = (f, d, sorted) => { const spaced = f.endsWith('colors.json') || f.endsWith('skip.json');   // one line for each lesson, as the other scripts write it
  const s = v => spaced ? JSON.stringify(v, null, 1).replace(/\n\s*/g, ' ').replace(/\{ /g, '{').replace(/ \}/g, '}').replace(/\[ /g, '[').replace(/ \]/g, ']') : JSON.stringify(v);
  fs.writeFileSync(f, '{\n' + (sorted ? Object.keys(d).sort() : Object.keys(d)).map(k => JSON.stringify(k) + ': ' + s(d[k])).join(',\n') + '\n}\n'); };
const list = path.join(os.tmpdir(), `goal_match_show_${process.pid}.json`), run = spawnSync('node', [BUILD, '--check', '--list', list], { encoding: 'utf8', maxBuffer: 1 << 28 });   // --check ends with 1 when old keys are left
finish(run.stdout, J(list)).then(() => fs.unlinkSync(list));
async function finish(log, L) {
  const S = {}; for (const o of L) (S[o.s] = S[o.s] || []).push(o);
  const A = J(path.join(LES, 'player/show_answers.json')), dr = J(SP('drawn')), pk = J(SP('picks')); let n = { show: 0, draw: 0, pick: 0 }, bad = 0;
  const b = await chromium.launch(), p = await b.newPage(); await p.setContent('<p>x'); await p.addScriptTag({ path: path.join(LES, 'player/showpic.js') });
  for (const f of fs.readdirSync(D).sort()) { const s = f.slice(0, -5); if (only.length && !only.includes(s)) continue; const d = J(path.join(D, f)), N = Object.entries(d.new || {}).filter(([, it]) => it.show !== undefined || it.draw || it.pick); if (!N.length) continue;
    const html = fs.readFileSync(path.join(LES, s, 'index.html'), 'utf8'), id = /window\.LESSON\s*=\s*\{"id":\s*"([^"]+)"/.exec(html)[1];
    // the pictures before this question on its exit slide
    const ex = await p.evaluate(h => { const x = new DOMParser().parseFromString(h, 'text/html').querySelector('section[data-sec="Exit"]'); if (!x) return []; const v = window.AwsajShowPic.pics(x); return [...x.querySelectorAll('.ecell')].map(c => v.findIndex(z => c.contains(z))); }, html);
    const G = new Map(); for (const [q, it] of N) { const o = q.startsWith('exit') ? exitOf(html, S[s]) : S[s].find(o => o.q === q); if (!o) { bad++; console.log('no slide', s, q); continue; } G.set(o, [...G.get(o) || [], [q, it]]); }
    for (const [o, Q] of G) { const [k] = o.key.split('.'); let sh, pick, draw = {};
      for (const [q, it] of Q) {
        if (it.show !== undefined) { if (sh !== undefined && !same(sh, it.show)) { console.log('two "show" on one slide', s, q, JSON.stringify(sh), JSON.stringify(it.show)); bad++; } sh = sh !== undefined && !Array.isArray(sh) ? sh : it.show; }
        if (it.pick) { if (pick && !same(pick, it.pick)) console.log('two "pick" on one slide, put together', s, JSON.stringify(pick), JSON.stringify(it.pick)); pick = Array.isArray(it.pick) ? [...new Set([...(pick || []), ...it.pick])].sort((a, b) => a - b) : it.pick; }
        if (it.draw) { if (Array.isArray(it.draw)) { const i = q.startsWith('exit') ? Math.max(0, ex[+q.split('-')[1]] ?? 0) : 0; draw[i] = it.draw; } else for (const i in it.draw) draw[i] = it.draw[i]; } }
      if (sh !== undefined) { (A[id] = A[id] || {})[k] = sh; n.show++; }
      if (pick) { (pk[s] = pk[s] || {})[o.key] = pick; n.pick++; }
      const w = Object.keys(draw); if (w.length) { if (w.some(i => !o.box[i])) { console.log('no such picture', s, Q[0][0], w, o.box.length); bad++; } else { (dr[s] = dr[s] || {})[o.key] = w.length === 1 && w[0] === '0' ? draw[0] : draw; n.draw++; } } } }
  await b.close(); let gone = 0; const F = { drawn: dr, picks: pk, skip: J(SP('skip')), colors: J(SP('colors')) };
  for (const [, w, s, k] of log.matchAll(/(\w+)\.json: no slide of (\S+) has the key (\S+) any/g)) if (fs.existsSync(path.join(D, s + '.json')) && (F[w][s] || {})[k] !== undefined && !(S[s] || []).some(o => o.key === k)) { gone++; delete F[w][s][k]; if (!Object.keys(F[w][s]).length) delete F[w][s]; }
  for (const w in F) save(SP(w), F[w], w === 'drawn' || w === 'picks');
  const f = path.join(LES, 'player/show_answers.json'), end = fs.readFileSync(f, 'utf8').endsWith('\n') ? '\n' : ''; fs.writeFileSync(f, JSON.stringify(A) + end);
  console.log(n.show, 'slides with values,', n.draw, 'finished pictures,', n.pick, 'with choices,', gone, 'old keys out,', bad, 'to look at');
}
// an exit slide with 2 questions has no problem id in the list: it is the slide whose section is the Exit
function exitOf(html, L) { const secs = [...html.matchAll(/<section[^>]*data-sec="([^"]*)"/g)].map(m => m[1]), i = secs.indexOf('Exit'); return L.find(o => o.i === i); }
