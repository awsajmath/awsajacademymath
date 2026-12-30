// Try it, one step at a time, for the fraction and part-whole tools: real problems, real clicks. Every step gets a wrong go
// first ("Not yet", the hint does not hold the answer), then the right one ("Right!"), to the last step; no page errors.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/tryit_part_test.js PORT [tool]
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const { report } = require('./still_there.js'), GONE = [];      // a tool that its problem does not offer any more is left out and named
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const arg = process.argv.slice(2), PORT = +(arg.find(a => /^\d+$/.test(a)) || 8991), ONLY = arg.find(a => !/^\d+$/.test(a));
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
// [lesson, problem, tool, moves at least]
const CASES = [
  ['g2-add-fractions', 'ido-0', 'fractionbar', 1], ['g2-non-unit-fractions-of-a-set-of-objects', 'ido-0', 'fractionbar', 1], ['g4-add-to-a-mixed-number', 'ido-0', 'fractionbar', 1], ['g1-count-in-fractions-up-to-a-whole', 'wedo-0', 'fractionbar', 1],
  ['g4-find-fractions-equivalent-to-a-unit-fraction', 'ido-0', 'fractionstrips', 1], ['g1-count-in-fractions-up-to-a-whole', 'warm-1', 'fractionstrips', 0], ['g1-non-unit-fractions', 'ido-1', 'fractionstrips', 0], ['g2-add-fractions', 'pre-1', 'fractionstrips', 0],
  ['g2-add-fractions', 'ido-0', 'fractioncircles', 1], ['k-tell-the-time-to-the-half-hour', 'ido-0', 'fractioncircles', 1], ['g1-count-in-fractions-up-to-a-whole', 'exit-1', 'fractioncircles', 1],
  ['g4-compare-fractions-less-than-1', 'ido-2', 'fractionlines', 1], ['g5-subtract-mixed-numbers', 'ido-0', 'fractionlines', 1], ['g2-equivalent-fractions-as-bar-models', 'ido-1', 'fractionlines', 0], ['g4-add-to-a-mixed-number', 'pre-2', 'fractionlines', 0],
  ['k-find-a-quarter-of-an-object-or-a-shape', 'ido-0', 'partition', 1], ['g1-count-in-fractions-up-to-a-whole', 'pre-1', 'partition', 0], ['g1-non-unit-fractions', 'pre-0', 'partition', 0], ['g1-recognise-three-quarters', 'pre-0', 'partition', 0],
  ['g3-understand-improper-fractions', 'wedo-1', 'mixedfrac', 1], ['g4-add-to-a-mixed-number', 'youdo-6', 'mixedfrac', 1], ['g4-subtract-from-a-mixed-number-breaking-the-whole', 'ido-2', 'mixedfrac', 1], ['g5-multiply-fractions-by-fractions', 'pre-1', 'mixedfrac', 0],
  ['g5-fraction-of-an-amount', 'wedo-1', 'fracamount', 1], ['g5-fraction-of-an-amount', 'ido-2', 'fracamount', 1], ['g5-fraction-of-an-amount', 'youdo-6', 'fracamount', 1], ['g5-pie-charts-with-percentages', 'ido-2', 'fracamount', 1],
  // part-whole: cross out, add on, join, share out, number cards
  ['g1-missing-number-problems', 'pre-0', 'partwhole', 1], ['pk-bonds-to-10-3-parts', 'wedo-3', 'partwhole', 1], ['k-add-ones-using-number-bonds', 'exit-1', 'partwhole', 1], ['k-add-ones-using-number-bonds', 'pre-1', 'partwhole', 1],
  ['g1-missing-number-problems', 'warm-0', 'partwhole', 1], ['g1-missing-number-problems', 'pre-2', 'partwhole', 0], ['pk-bonds-to-10-3-parts', 'ido-0', 'partwhole', 1],
  ['pk-composition', 'ido-0', 'partwhole', 1], ['pk-composition', 'ido-1', 'partwhole', 1], ['pk-bonds-to-10-3-parts', 'wedo-2', 'partwhole', 1],
  ['g2-inverse-operations', 'wedo-1', 'partwhole', 1], ['g1-missing-number-problems', 'youdo-3', 'partwhole', 1], ['g2-add-fractions', 'wedo-1', 'partwhole', 1], ['g3-subtract-two-fractions', 'wedo-2', 'partwhole', 1], ['g1-partition-numbers-to-100', 'ido-0', 'partwhole', 0],
  ['g2-inverse-operations', 'pre-1', 'factfamily', 1], ['g2-inverse-operations', 'wedo-0', 'factfamily', 1], ['g2-inverse-operations', 'pre-0', 'factfamily', 1], ['g3-7-times-table-and-division-facts', 'ido-0', 'factfamily', 1],
  // the mat: move a part out, put a part in, join
  ['g1-missing-number-problems', 'pre-0', 'partmat', 1], ['g1-missing-number-problems', 'pre-1', 'partmat', 1], ['k-partition-into-tens-and-ones', 'youdo-4', 'partmat', 1], ['pk-composition', 'ido-0', 'partmat', 1], ['pk-composition', 'ido-1', 'partmat', 1],
  ['pk-composition-of-1-5', 'ido-0', 'partmat', 1], ['pk-composition', 'youdo-0', 'partmat', 1], ['pk-composition', 'youdo-4', 'partmat', 1], ['pk-composition', 'youdo-2', 'partmat', 1],
];
// what a right (or a wrong) go is, for the tools with their own moves: [selector] taps or [from, to] drags
const HOOK = `(c,ok)=>{const k=c.key||c.def.key,s=c.s;
 if(k==='fracamount'){return [['[data-pt="'+(ok?s.num-1:s.num>1?s.num-2:s.num)+'"]']]}
 const m=s.dm&&s.dm.mv;if((k==='partwhole'||k==='factfamily'||c.def.key==='partwhole')&&m){const C=x=>'[data-c="'+x+'"]',rep=(x,n)=>Array.from({length:n},()=>[x]),V=window.AwsajW1.solvePW(s.whole,s.parts,s.st||{}),W=+V.whole.v;
  if(m.t==='put'){const S0=JSON.parse(c.start),pl=c.dplan,ans=(()=>{for(let i=0;i<m.c.length;i++){const z={dm:{mv:{c:m.c,at:Object.fromEntries(['w'].concat(s.parts.map((_,j)=>'p'+j)).map((q,j)=>[q,(i+j)%m.c.length]))}}};if(c.tr.check(z)===true)return i}})(),n=m.c.length,keys=['w'].concat(s.parts.map((_,j)=>'p'+j)),off=ok?ans:(ans+1)%n;
    if(ok&&Object.keys(m.at).length===n){const h=Object.keys(m.at).find(q=>m.at[q]===ans);return [[C(h),C('w')]]}
    return keys.map((q,j)=>j%2?['[data-chip="'+(off+j)%n+'"]',C(q)]:[['[data-chip="'+(off+j)%n+'"]'],[C(q)]]).flatMap(x=>Array.isArray(x[0])?x:[x])}
  if(m.t==='join'){const P=s.parts.map((_,i)=>i).filter(i=>+V.parts[i].v>0&&!m.in.includes(i));return (ok?P:P.slice(0,-1)).map(i=>[C('p'+i)])}
  if(m.t==='cross'){const T=window.__K;const K=(()=>{for(let n=0;n<=W;n++)if(c.tr.check({dm:{mv:{n}}})===true)return n})();return ok?(m.n<K?rep(C('w'),K-m.n):rep(C('-w'),m.n-K)):rep(C('w'),K>1?K-1:K+1)}
  if(m.t==='add'){const X=W-m.K;return ok?rep(C(m.k),X-m.n):rep(C(m.k),X>1?X-1:0)}
  if(m.t==='share'){const ks=Object.keys(m.into),L=ks.filter(q=>q!==m.last),want=q=>+V.parts[+q.slice(1)].v;if(!ok)return rep(C(L[0]),Math.max(1,want(L[0])-1));return L.flatMap(q=>{const d=want(q)-m.into[q];return d>=0?rep(C(q),d):rep(C('-'+q),-d)}).concat([[C(m.last)]])}}
 if(k==='partmat'&&m){const n=c=>s.pc.filter(p=>p.loc===c).length,P=c=>s.pc.filter(p=>p.loc===c).map(p=>['[data-pc="'+p.id+'"]']);
  if(m.join){const L=[1,2].filter(n);return (ok?L:L.slice(0,-1)).map(c=>['[data-pc="'+s.pc.find(p=>p.loc===c).id+'"]'])}
  if(s.kind==='ten'){const z=s.pc.filter(p=>p.loc===m.from&&p.v===10);const want=ok?z:z.slice(1);return want.length?want.map(p=>['[data-pc="'+p.id+'"]']):[['[data-pc="'+s.pc.find(p=>p.v===1).id+'"]']]}
  let K=0;for(let q=0;q<=s.pc.length;q++){if(c.tr.check({pc:s.pc.map((p,i)=>({v:1,loc:i<q?m.to:m.from})),dm:s.dm})===true){K=q;break}}
  const cur=n(m.to),t=ok?K-cur:(K>1?K-1:K+1)-cur;return t<0?P(m.to).slice(0,-t):P(m.from).slice(0,t)}
 return null}`;
let bad = 0, moves = {};
const LIVE = `const c = AwsajTK.live().filter(x => x.root.isConnected).pop();`;
(async () => {
  const b = await chromium.launch();
  for (const [L, Q, K, min] of CASES.filter(PART)) {
    if (ONLY && K !== ONLY) continue;
    const errs = [], fail = m => errs.push(m), p = await b.newPage({ viewport: { width: 1366, height: 768 } });
    p.on('pageerror', e => fail('page error: ' + e.message));
    await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    const C = f => p.evaluate(`(() => { ${LIVE} return (${f})(c); })()`);
    const at = async sel => C(`c => { const e = c.root.querySelector(${JSON.stringify(sel)}); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }`);
    const click = async sel => { await p.waitForTimeout(40); const q = await at(sel); if (!q) return fail('nothing at ' + sel); await p.mouse.click(...q); };
    const drag = async (f, t) => { const a = await at(f), z = await at(t); if (!a || !z) return fail('no drag ' + f); await p.mouse.move(...a); await p.mouse.down(); await p.mouse.move((a[0] + z[0]) / 2, (a[1] + z[1]) / 2, { steps: 4 }); await p.mouse.move(...z, { steps: 4 }); await p.mouse.up(); };
    const move = async right => {
      const hk = await C(`c => (${HOOK})(c, ${right})`); if (hk) { for (const q of hk) { if (q.length === 1) await click(q[0]); else await drag(...q); await p.waitForTimeout(60); } return; }
      const mv = await C(`c => { const m = c.s.dm && c.s.dm.mv; return m ? { m, d: c.s.dm.d, W: c.s.dm.groups[0].wh.map(w => [w.c, !!w.ring]) } : null; }`);
      if (mv) {      // mixed numbers: ring the full wholes, shade or cross out up to a part
        const m = mv.m, d = mv.d;
        if (m.t === 'ring') { const F = mv.W.map((w, i) => [w, i]).filter(([w]) => !/w/.test(w[0]) && !w[1]); for (const [, i] of (right ? F : F.slice(0, F.length - 1))) await click(`[data-part="0_${i}_0"]`); return; }
        for (let g = 0; g < m.c0.length; g++) { const idx = [...m.c1[g]].map((x, i) => x !== m.c0[g][i] ? i : -1).filter(i => i >= 0); if (!idx.length) continue; const l = idx[idx.length - 1], n = m.t === 'x' ? (right ? idx[0] : Math.min(idx[0] + 1, l)) : right ? l : Math.max(idx[0], l - 1); await click(`[data-part="${g}_${Math.floor(n / d)}_${n % d}"]`); } return;
      }
      const t = await C(`c => c.s.dm && c.s.dm.tap ? { t: c.s.dm.tap, line: c._fh.rep === 'line' } : null`); if (!t) return fail('a move with no way to do it');
      const T = t.t;
      if (T.cut) { const d = await C('c => c.s.dm.rows[0].d'); for (let i = d; i < (right ? T.cut : 2); i++) await click('[data-id="p0_0"]'); return; }
      if (T.turn != null) return click(`[data-id="p${T.turn}_${right ? T.n - 1 : T.n > 1 ? 0 : 2}"]`);
      for (let j = 0; j < T.rows.length; j++) {
        const R = T.rows[j]; if (!R.n) continue; const idx = [...R.c1].map((x, i) => x !== R.c0[i] ? i : -1).filter(i => i >= 0), l = idx[idx.length - 1];
        if (t.line) { const k = T.x ? idx[0] : l + 1; await click(`[data-tick="${right ? k : T.x ? k + 1 : k > 1 ? k - 1 : 2}"][data-row="${j}"]`); }
        else if (T.fill) await click(`[data-id="p${j}_${T.x ? (right ? idx[0] : Math.min(idx[0] + 1, l)) : right ? l : Math.max(idx[0], l - 1)}"]`);
        else { const cur = await C(`c => c.s.dm.rows[${j}].c`); for (const i of (right ? idx.filter(i => cur[i] === R.c0[i]) : idx.slice(0, -1))) await click(`[data-id="p${j}_${i}"]`); }
      }
    };
    let n = 0, nm = 0;
    try {
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`);
      await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 60000 });
      await p.evaluate(q => { const T = AwsajNav.toc, t = (typeof T === 'function' ? T() : T).flatMap(t => t.items).find(i => i.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, Q); await p.waitForTimeout(800);
      if (!await p.evaluate(k => [...(document.querySelector('.gbest-top[data-best]') || document).querySelectorAll('.gbb')].some(x => x.dataset.k === k), K)) { GONE.push(`${L} ${Q} ${K}`); await p.close(); continue; }
      await p.evaluate(k => { [...(document.querySelector('.gbest-top[data-best]') || document).querySelectorAll('.gbb')].find(x => x.dataset.k === k).click(); }, K); await p.waitForTimeout(1000);
      await click('[data-mode="try"]'); await p.waitForTimeout(400);
      for (;;) {
        const t = await C(`c => c.tr ? { k: c.tr.k, read: c.tr.read, done: c.tr.done, move: c.tr.move, slots: c.tr.slots.map(s => ({ a: s.a, opts: s.opts, say: s.say })), n: c.stp.list.length } : null`);
        if (!t) { fail('no guided Try it'); break; } if (++n > 24) { fail('no end'); break; }
        if (t.read || t.done) { if (t.k === t.n - 1) break; await click('[data-dm="tnext"]'); await p.waitForTimeout(1300); continue; }
        const st = 'step ' + (t.k + 1) + ': ';
        const fill = async ok => { for (let j = 0; j < t.slots.length; j++) { const s = t.slots[j]; if (s.say) continue; await click(`[data-dm="tslot"][data-i="${j}"]`);
          if (s.opts) await C(`c => [...c.root.querySelectorAll('[data-dm="topt"]')].find(x => x.dataset.v === ${JSON.stringify(ok ? s.a : s.opts.find(o => o !== s.a))}).click()`);
          else { for (let z = await C(`c => c.tr.slots[${j}].v.length`); z > 0; z--) await click('[data-dm="tkey"][data-v="del"]'); for (const d of (ok ? s.a : s.a === '1' ? '2' : '1').replace(/,/g, '')) await click(`[data-dm="tkey"][data-v="${d}"]`); } } };
        const small = t.move ? await C(`c => { const h = c.root.querySelector('.fh-halo, .fa-halo, .pw-halo, .pm-halo, .nl-dot'); if (!h) return 'no blue dashed place'; const r = c.v.box.getBoundingClientRect(), d = c.v.dm.getBoundingClientRect(), q = h.getBoundingClientRect(); return q.top < r.top - 4 || q.bottom > d.top + 4 && q.left < d.right && q.right > d.left ? 'the place to touch is cut off' : ''; }`) : '';
        if (small) fail(st + small);
        if (t.move) { nm++; await move(false); } else await fill(false); if (t.move && t.slots.length) await fill(true);
        await click('[data-dm="tcheck"]'); await p.waitForTimeout(150);
        if (!t.slots.length || !t.slots.every(s => s.say)) {
          const e = await C(`c => ({ d: c.tr.done, m: c.tr.msg.replace(/<[^>]+>/g, ' '), t: c.root.querySelector('.dm-t').innerText })`);
          if (e.d) { fail(st + 'a wrong answer was taken'); continue; } if (!/Not yet/.test(e.t)) fail(st + 'no "Not yet"');
          const said = (e.m.replace(/,(?=\d{3})/g, '').match(/\d+/g) || []).map(Number); if (t.slots.some(s => !s.opts && !s.say && said.includes(+s.a.replace(/,/g, '')))) fail(st + 'the hint tells the answer: ' + e.m);
          if (t.move) await move(true); await fill(true); await click('[data-dm="tcheck"]');
        }
        await p.waitForTimeout(1500);
        const r = await C(`c => ({ d: c.tr.done, t: c.root.querySelector('.dm-t').innerText.replace(/\\s+/g, ' ') })`); if (!r.d || (!/Right!/.test(r.t) && !t.slots.every(s => s.say))) { fail(st + 'the right answer was not taken: ' + r.t); break; }
      }
      if (nm < min) fail('no move on the picture');
    } catch (e) { fail(String(e.message).split('\n')[0]); }
    await p.close(); moves[K] = (moves[K] || 0) + nm; if (errs.length) bad++;
    console.log(`${errs.length ? 'FAIL' : 'ok  '} ${K} ${L} ${Q}: ${nm} move${nm === 1 ? '' : 's'}${errs.length ? '\n     ' + errs.join('\n     ') : ''}`);
  }
  if (!report(GONE, CASES.filter(PART).length)) bad++;
  await b.close(); console.log('moves:', JSON.stringify(moves), bad ? `${bad} FAILED` : 'all passed'); process.exit(bad ? 1 : 0);
})();
