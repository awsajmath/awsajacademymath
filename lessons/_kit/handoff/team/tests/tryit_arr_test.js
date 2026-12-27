// Try it, one step at a time (Tim, 23 Dec), arrays and groups: every step of real problems done with real taps, a wrong one
// first ("Not yet", no answer in the hint), then the right one ("Right!"), to the end; no page errors.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/tryit_arr_test.js PORT [tool or lesson]
//   SHOT=/tmp/x- saves a picture at every stop, SIZE=820x1180 for the upright tablet, ONE="lesson key tool" runs one problem
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const [PORT, ONLY] = [process.argv[2] || 8991, process.argv[3] || ''], SHOT = process.env.SHOT, [VW, VH] = (process.env.SIZE || '1366x768').split('x').map(Number);
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
// [lesson, problem, tool, the moves it has (rows, deal, color, cut, look, own; '' = none asked for)]
const CASES = [
  ['g3-multiply-three-numbers', 'pre-1', 'array', 'rows look'],
  ['g4-area-of-rectangles', 'pre-1', 'array', 'rows'],
  ['g3-use-factor-pairs', 'pre-2', 'array', 'rows'],
  ['g3-use-factor-pairs', 'warm-0', 'array', 'rows cut'],
  ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'pre-0', 'array', 'rows cut'],
  ['g4-use-fractions-as-operators', 'warm-0', 'array', 'rows cut'],
  ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'warm-1', 'array', 'deal'],
  ['g3-use-factor-pairs', 'exit-1', 'array', 'deal'],
  ['g4-efficient-division', 'pre-1', 'array', 'deal'],
  ['g4-efficient-division', 'warm-1', 'array', 'rows'],
  ['g3-multiply-three-numbers', 'pre-2', 'equalgroups', 'deal'],
  ['g1-recognise-a-half', 'pre-2', 'equalgroups', 'deal'],
  ['g4-use-fractions-as-operators', 'wedo-1', 'equalgroups', 'deal'],
  ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'pre-0', 'equalgroups', 'rows'],
  ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'ido-0', 'equalgroups', 'rows look'],
  ['k-recognise-a-half-of-a-quantity', 'youdo-0', 'equalgroups', 'look'],
  ['k-recognise-a-half-of-a-quantity', 'youdo-2', 'equalgroups', 'rows'],
  ['g5-area-of-a-parallelogram', 'pre-0', 'grid', 'rows'],
  ['g5-area-of-a-parallelogram', 'ido-0', 'grid', 'slide'],
  ['g4-area-of-rectangles', 'ido-1', 'grid', 'rows'],
  ['g4-area-of-rectangles', 'wedo-0', 'grid', 'rows'],
  ['g5-area-of-a-triangle-counting-squares', 'ido-1', 'grid', 'box'],
  ['g5-mental-calculations-and-estimation', 'ido-2', 'areamodel', 'box'],
  ['g4-efficient-division', 'pre-2', 'areamodel', 'box'],
  ['g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model', 'ido-0', 'areamodel', 'rows cut'],
  ['g4-efficient-division', 'wedo-0', 'areamodel', 'box'],
  ['g5-find-the-area-of-a-rectangle-with-fractional-side-lengths', 'ido-0', 'areamodel', ''],
  ['g1-make-equal-groups-sharing', 'wedo-3', 'sharemat', 'plate'],
  ['g2-divide-by-3', 'exit-0', 'sharemat', 'plate'],
  ['pk-explore-sharing', 'youdo-3', 'sharemat', 'plate'],
  ['g3-one-step-multiplication-and-division-word-problems', 'youdo-5', 'sharemat', 'pile'],
  ['g1-count-in-fractions-up-to-a-whole', 'wedo-2', 'sharemat', 'pile'],
  ['g2-odd-and-even-numbers', 'wedo-0', 'sharemat', 'pile'],
  ['g2-odd-and-even-numbers', 'ido-1', 'sharemat', 'pile'],
  ['k-recognise-equal-groups', 'ido-0', 'sharemat', 'box'],
  ['g4-common-factors', 'pre-0', 'factorpairs', 'deal'],
  ['g4-common-factors', 'pre-2', 'factorpairs', 'rows'],
  ['g3-use-factor-pairs', 'warm-1', 'factorpairs', 'deal'],
  ['g3-use-factor-pairs', 'ido-0', 'factorpairs', 'box'],
  ['g5-introduction-to-the-ratio-symbol', 'ido-0', 'objects', ''],
  ['g3-the-3-6-and-9-times-tables', 'warm-0', 'countingstick', 'jump'],
  ['g3-the-3-6-and-9-times-tables', 'pre-0', 'countingstick', 'jump'],
  ['g4-count-through-zero-in-multiples', 'wedo-1', 'countingstick', 'jump'],
  ['g1-tell-the-time-to-5-minutes', 'ido-1', 'countingstick', 'jump'],
  ['g5-use-ratio-language', 'wedo-1', 'doublenumberline', 'jump'],
  ['g5-use-ratio-language', 'youdo-4', 'doublenumberline', 'jump'],
  ['g5-metric-measures', 'pre-1', 'doublenumberline', 'box'],
  ['g3-compare-amounts-of-money', 'warm-1', 'doublenumberline', 'box'],
  ['k-subtraction-on-a-number-line', 'ido-1', 'numbertrack', 'hop'],
  ['k-1-more-1-less', 'youdo-5', 'numbertrack', 'hop'],
  ['g1-add-and-subtract-1s', 'youdo-4', 'numbertrack', 'hop'],
  ['g1-add-and-subtract-1s', 'warm-3', 'numbertrack', 'hop'],
];
(async () => {
  const b = await chromium.launch(); let pass = 0, fail = 0;
  const LIST = process.env.ONE ? [process.env.ONE.split(' ')] : CASES.filter(c => !ONLY || c[2] === ONLY || c[0] === ONLY);
  for (const [L, Q, K, MV] of LIST.filter(PART)) {
    const p = await b.newPage({ viewport: { width: VW, height: VH } }), id = `${K} ${L} ${Q}`, errs = [], did = []; let bad = '';
    p.on('pageerror', e => errs.push(e.message));
    const C = (f, a) => p.evaluate(`(()=>{const c=AwsajTK.live().filter(x=>x.root.isConnected).pop();return (${f})(c,${JSON.stringify(a === undefined ? null : a)})})()`);
    try {
      await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
      await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`);
      await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 60000 });
      await p.evaluate(q => { const T = AwsajNav.toc, t = (typeof T === 'function' ? T() : T).flatMap(t => t.items).find(i => i.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, Q); await p.waitForTimeout(800);
      await p.evaluate(k => { [...document.querySelectorAll('.gbb')].find(x => x.dataset.k === k).click(); }, K); await p.waitForTimeout(1100);
      let n = 0; const shot = async () => { if (!SHOT) return; const r = await C('c=>{const r=c.root.getBoundingClientRect();return {x:Math.max(0,r.x),y:r.y,width:r.width,height:Math.min(r.height,innerHeight-r.y)}}'); await p.screenshot({ path: `${SHOT}${++n}.png`, clip: r }); };
      const at = s => C('(c,s)=>{const e=[...c.root.querySelectorAll(s)].find(x=>{const r=x.getBoundingClientRect();return r.width&&r.height});if(!e)return null;const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width,r.height]}', s);
      const tap = async s => { const q = await at(s); if (!q) throw Error('nothing to tap: ' + s); if (q[1] > VH || q[0] > VW) throw Error('off the screen: ' + s); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(40); return q; };
      const card = () => C("c=>{const t=c.root.querySelector('.tr-card');return t?t.innerText.replace(/\\s+/g,' '):''}");
      await tap('[data-mode="try"]'); await p.waitForTimeout(400);
      for (let i = 0; i < 14; i++) {
        const t = await C("c=>c.tr?{k:c.tr.k,read:!!c.tr.read,done:!!c.tr.done,move:c.tr.move,slots:c.tr.slots.map(s=>({a:s.a,opts:s.opts,say:s.say})),n:c.stp.list.length,T:typeof c.s.T==='object'&&c.s.T||(c.s.T0?{m:c.s.T0,N:c.s.T,G:c.s.G,E:c.s.E,mode:c.s.mode}:null),D:c.s.D?{R:c.s.D.R,C:c.s.D.C}:null,once:!!(c.dplan.steps[c.tr.k].try||{}).once}:null");
        if (!t) throw Error('no Try it'); await shot(); if (process.env.ONE) console.log(JSON.stringify(t).slice(0, 300), '|', await card());
        if (t.read) { if (t.k === t.n - 1) break; await tap('[data-dm="tnext"]'); await p.waitForTimeout(SHOT ? 1300 : 250); continue; }
        const chk = () => tap('[data-dm="tcheck"]').then(() => p.waitForTimeout(60));
        const notYet = async w => { const c = await card(); if (!/Not yet/.test(c)) throw Error(`step ${t.k + 1}: a wrong ${w} is not "Not yet": ${c}`); if (/NaN|undefined/.test(c)) throw Error('hint: ' + c); await shot(); };
        const T = t.move ? t.T : null, both = t.move && !(T && T.m === 'look') && t.slots.length; did.push(T ? T.m : t.move ? 'own' : 'box');
        const small = q => { if (q && Math.min(q[2], q[3]) < 47) throw Error('small touch place ' + q.map(Math.round)); };
        if (t.slots.length) {
          const wrong = t.slots.findIndex(s => !s.say); const fill = async w => { for (let j = 0; j < t.slots.length; j++) { const s = t.slots[j]; if (s.say) continue; await tap(`[data-dm="tslot"][data-i="${j}"]`); if (s.opts) await C('(c,a)=>[...c.root.querySelectorAll(\'[data-dm="topt"]\')].find(x=>x.dataset.v===a).click()', w && j === wrong ? s.opts.find(o => o !== s.a) : s.a); else { if (!w) for (let d = 0; d < 9; d++) { if (!(await C('(c,j)=>c.tr.slots[j].v', j))) break; await tap('[data-dm="tkey"][data-v="del"]'); } for (const d of (w && j === wrong ? s.a.replace(/,/g, '') + '1' : s.a.replace(/,/g, ''))) await tap(`[data-dm="tkey"][data-v="${d}"]`); } } };
          if (both) await fill(false); else if (wrong >= 0) { await fill(true); await chk(); await notYet('number'); await fill(false); }
        }
        if (T && T.m === 'rows') { if (T.n === 0) small(await tap('[data-hand="add"]')); await chk(); await notYet('row'); const to = t.D.R; for (let k = T.n || 1; k < to; k++) await tap('[data-hand="add"]'); }
        else if (T && T.m === 'deal') { if (T.all) { small(await tap('[data-hand="all"]')); if (t.once) await tap('[data-hand="all"]'); if (t.once || Math.floor(T.N / T.R) > 1 + T.h.length / T.R) { await chk(); await notYet('share'); } if (t.once) await tap('[data-hand="back"]'); else for (let k = 1 + T.h.length / T.R; k < Math.floor(T.N / T.R); k++) await tap('[data-hand="all"]'); }
          else { const h = T.h.length, z = Math.min(2, T.N - h); for (let k = 0; k < z; k++) small(await tap('[data-hand="to0"]')); await chk(); await notYet('share'); if (z > 1) await tap('[data-hand="back"]'); for (let k = h + 1; k < (t.once ? T.R : T.R * Math.floor(T.N / T.R)); k++) await tap(`[data-hand="to${k % T.R}"]`); } }
        else if (T && T.m === 'color') { await chk(); await notYet('color'); const to = await C('c=>c.dplan.steps[c.tr.k].try.to'); for (let k = 0; k < to; k++) small(await tap(`[data-hand="on${k}"]`)); }
        else if (T && T.m === 'cut') { await chk(); await notYet('cut'); const g = await C("c=>{const m=c.svg().getScreenCTM(),T=c.s.T,to=c.dplan.steps[c.tr.k].try.to,k=T.geo[0]+T.geo[1]*to;const h=c.svg().querySelector('g[data-hand=\"cut\"] circle').getBoundingClientRect(),x=h.x+h.width/2,y=h.y+h.height/2;return T.ax==='r'?[x,y,x,m.d*k+m.f]:[x,y,m.a*k+m.e,y]}"); await p.mouse.move(g[0], g[1]); await p.mouse.down(); await p.mouse.move((g[0] + g[2]) / 2, (g[1] + g[3]) / 2, { steps: 3 }); await p.mouse.move(g[2], g[3], { steps: 3 }); await p.mouse.up(); await p.waitForTimeout(250); }
        else if (T && T.m === 'slide') { await chk(); await notYet('slide'); const q = await at('[data-hand="slide"]'), d = await C('c=>c.s.T.px*c.svg().getScreenCTM().a'); small(q); await p.mouse.move(q[0], q[1]); await p.mouse.down(); await p.mouse.move(q[0] - d / 2, q[1], { steps: 4 }); await p.mouse.move(q[0] - d, q[1], { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(250); }
        else if (T && /^(jump|hop|plate|pile)$/.test(T.m)) await JUMP(t, { C, tap, chk, notYet, at, small });
        else if (t.move && !(T && T.m === 'look')) throw Error('no way to do this move');
        if (SHOT && t.move) await shot(); await chk(); await p.waitForTimeout(SHOT ? 2600 : 300); const c = await card(); if (!t.slots.some(s => s.say) && !/Right!/.test(c)) throw Error(`step ${t.k + 1}: the right one is not "Right!": ${c}`);
        const fit = await C("c=>{const r=c.root.querySelector('.dm-nav').getBoundingClientRect();return r.bottom<=innerHeight+1&&r.right<=innerWidth+1}"); if (!fit) throw Error('the card is cut off');
        await shot(); if (t.k === t.n - 1) break; await tap('[data-dm="tnext"]'); await p.waitForTimeout(SHOT ? 1300 : 250);
      }
      if (MV && !MV.split(' ').every(m => did.includes(m))) throw Error('moves: ' + did.join(' '));
      if (errs.length) throw Error('page error ' + errs[0]);
    } catch (e) { bad = e.message.split('\n')[0]; }
    if (bad) { fail++; console.log('FAIL', id, bad); } else { pass++; if (process.env.V || process.env.ONE) console.log('ok', id, did.join(' ')); }
    await p.close();
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
// the counting stick and the two lines (tap: the next jump) and the number track (tap the square to land on)
async function JUMP(t, U) {
  const T = t.T, { tap, chk, notYet, small } = U;
  // share and group: tap each plate, or the box
  if (T.m === 'plate') { small(await tap('rect[data-plate="0"][fill="transparent"]')); await chk(); await notYet('share'); for (let k = 1; k < T.G; k++) await tap(`[data-plate="${k}"]`); return; }
  if (T.m === 'pile') { const box = '.w2-lab'; small(await U.at('[data-pile]')); await chk(); await notYet('group'); for (let k = 0; k < 60; k++) { const n = await U.C('c=>c.s.it.filter(x=>x.loc<0).length'); if (T.mode === 'group' ? n < T.E : !n || n < T.G && n === T.N % T.G) break; await tap(box); } return; }
  if (T.m === 'jump') { small(await tap('[data-hand="jump"]')); if (T.to > 1) { await chk(); await notYet('count of jumps'); for (let k = 1; k < T.to; k++) await tap('[data-hand="jump"]'); } else if (T.max > 1) { await tap('[data-hand="jump"]'); await chk(); await notYet('count of jumps'); await tap('[data-hand="back"]'); } }
  else { await chk(); await notYet('hop'); const w = T.to[0] + (T.to[0] - T.st), z = await U.at(`[data-hand="v${w}"]`); if (z && !T.to.includes(w)) { await tap(`[data-hand="v${w}"]`); await chk(); await notYet('hop'); await tap('[data-hand="back"]'); } for (const v of T.to) small(await tap(`[data-hand="v${v}"]`)); }
}
