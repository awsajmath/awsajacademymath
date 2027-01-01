// Try it, one step at a time, in the place value family (23 Dec): base ten blocks, bundles, place value chart, decimal grid,
// ten frame, arrow cards, number cards, place value slider.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/tryit_place_test.js PORT [tool] [shots folder]
// Real problems, opened from the lesson; real taps. Every step: a wrong answer (or a wrong or half-done move) says "Not yet"
// and its hint does not give the answer; then the right one says "Right!"; it goes on to the end. Touch places are 47 px or
// more, the picture's touch places and the card stay inside the panel, no answer word shows before the end, no page errors.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const { report } = require('./still_there.js'), GONE = [];      // a tool that its problem does not offer any more is left out and named
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), A = process.argv.slice(2);
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
const PORT = +(A.find(a => /^\d+$/.test(a)) || 8991), ONLY = A.find(a => /^[a-z0-9]+$/.test(a) && !/^\d+$/.test(a)) || '', SHOTS = A.find(a => a.startsWith('/')) || '';
// tool, lesson, problem key, moves it has (add, x: exchange or tie, brk: break or untie, take, slide, shade, cards, pick, tap, move, tint)
const CASES = [
  ['base10', 'g3-add-up-to-two-4-digit-numbers-no-exchange', 'pre-1'], ['base10', 'g2-add-two-numbers-across-a-100', 'wedo-0'], ['base10', 'g1-subtract-two-2-digit-numbers-across-a-10', 'youdo-2'],
  ['base10', 'g2-add-1s-across-a-10', 'youdo-4'], ['base10', 'g2-subtract-a-2-digit-number-from-a-3-digit-number', 'youdo-5'], ['base10', 'g4-add-decimals-with-the-same-number-of-decimal-places', 'youdo-4'],
  ['base10', 'g1-10-more-10-less', 'youdo-1'], ['base10', 'g3-thousands', 'pre-0'], ['base10', 'g2-spot-the-pattern', 'pre-1'], ['base10', 'g3-represent-numbers-to-10000', 'wedo-3'],
  ['bundles', 'g1-subtract-two-2-digit-numbers-across-a-10', 'ido-0'], ['bundles', 'g1-subtract-two-2-digit-numbers-across-a-10', 'pre-1'], ['bundles', 'g1-mixed-addition-and-subtraction', 'youdo-2'], ['bundles', 'g1-mixed-addition-and-subtraction', 'ido-0'], ['bundles', 'g1-add-to-the-next-10', 'ido-2'],
  ['bundles', 'g1-mixed-addition-and-subtraction', 'warm-3'], ['bundles', 'g1-subtract-two-2-digit-numbers-not-across-a-10', 'ido-0'], ['bundles', 'k-understand-14-15-and-16', 'wedo-2'],
  ['pvchart', 'g2-add-two-numbers-across-a-100', 'youdo-0'], ['pvchart', 'g2-add-2-digit-and-3-digit-numbers', 'wedo-2'], ['pvchart', 'g2-subtract-a-2-digit-number-from-a-3-digit-number', 'wedo-3'], ['pvchart', 'g2-subtract-a-2-digit-number-from-a-3-digit-number', 'youdo-1'], ['pvchart', 'g1-subtract-two-2-digit-numbers-across-a-10', 'wedo-2'],
  ['pvchart', 'g4-add-decimals-with-the-same-number-of-decimal-places', 'youdo-3'], ['pvchart', 'g3-divide-by-10', 'youdo-3'], ['pvchart', 'g5-multiply-by-10-100-and-1000', 'pre-0'], ['pvchart', 'g3-divide-by-100', 'youdo-5'], ['pvchart', 'g3-hundredths-on-a-place-value-chart', 'ido-1'], ['pvchart', 'g5-multiply-decimals-by-integers', 'ido-1'],
  ['decimalgrid', 'g3-make-a-whole-with-tenths', 'youdo-1'], ['decimalgrid', 'g4-complements-to-1', 'youdo-3'], ['decimalgrid', 'g3-tenths-as-decimals', 'youdo-4'], ['decimalgrid', 'g3-hundredths-as-decimals', 'youdo-5'], ['decimalgrid', 'g4-thousandths-as-fractions', 'wedo-2'], ['decimalgrid', 'g5-percentages-missing-values', 'pre-0'],
  ['tenframe', 'k-find-a-part', 'youdo-4'], ['tenframe', 'g1-add-by-making-10', 'youdo-1'], ['tenframe', 'g1-add-by-making-10', 'youdo-6'], ['tenframe', 'g1-add-by-making-10', 'pre-2'], ['tenframe', 'g1-10-more-10-less', 'warm-0'], ['tenframe', 'pk-1-more', 'youdo-0'], ['tenframe', 'pk-1-more', 'pre-0'], ['tenframe', 'pk-1-less', 'wedo-4'], ['tenframe', 'k-understand-20', 'ido-0'],
  ['arrowcards', 'g5-numbers-to-1000000', 'exit-0'],  ['arrowcards', 'g2-flexible-partitioning-of-numbers-to-1000', 'youdo-4'], ['arrowcards', 'g1-write-numbers-to-100-in-words', 'ido-2'], ['arrowcards', 'g4-numbers-to-1000000', 'ido-0'], ['arrowcards', 'g4-numbers-to-1000000', 'exit-0'], ['arrowcards', 'g1-write-numbers-to-100-in-expanded-form', 'exit-0'], ['arrowcards', 'g1-write-numbers-to-100-in-expanded-form', 'youdo-3'],
  ['numcards', 'k-before-and-after', 'youdo-1'], ['numcards', 'k-before-and-after', 'exit-0'], ['numcards', 'k-days-of-the-week', 'exit-0'], ['numcards', 'k-days-of-the-week', 'wedo-1'], ['numcards', 'k-order-numbers-to-20', 'exit-0'], ['numcards', 'k-ordinal-numbers', 'youdo-3'],
  ['pvslide', 'g4-divide-by-10-100-and-1000', 'wedo-1'], ['pvslide', 'g4-divide-by-10-100-and-1000', 'pre-0'], ['pvslide', 'g3-multiply-by-10', 'wedo-3'],
];
let ok = 0, bad = 0; const moves = {};
const T = (c, m) => { if (c) ok++; else { bad++; console.log('   FAIL ' + m); } };
(async () => {
  const b = await chromium.launch(), L = CASES.filter(c => !ONLY || c[0] === ONLY).filter(PART); let i = 0;
  for (const [tool, les, key] of L) {
    const [w, h] = i++ % 3 === 2 ? [820, 1180] : [1366, 768], nm = `${tool} ${les} ${key} ${w}`, errs = [];
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); p.on('pageerror', e => errs.push(e.message));
    const C = f => p.evaluate(`(()=>{const c=AwsajTK.live().filter(x=>x.root.isConnected).pop();return (${f})(c)})()`), ms = n => p.waitForTimeout(n);
    const click = q => C(`c=>{const x=c.root.querySelector('${q}');if(x)x.click()}`), words = () => C(`c=>c.root.querySelector('.dm-t').innerText.replace(/\\s+/g,' ')`);
    let shot = 0; const snap = async () => { if (!SHOTS) return; const r = await C(`c=>{const r=c.root.getBoundingClientRect();return {x:Math.max(0,r.x),y:r.y,width:r.width,height:Math.min(r.height,innerHeight-r.y)}}`); await p.screenshot({ path: `${SHOTS}/${tool}_${i}_${++shot}.png`, clip: r }); };
    const tap = async n => { const r = await C(`c=>{const H=c._hand,t=H[${n}],g=t.k==='hit'&&t.l==='Take it away'?H.findIndex(x=>x.q===t.q&&x.k==='ring'):-1,r=c.root.querySelector('[data-hd="'+(g<0?${n}:g)+'"]').getBoundingClientRect(),R=c.root.getBoundingClientRect(),z=c.root.querySelector('[data-hd="${n}"]').getBoundingClientRect();return [z.x+z.width/2,z.y+z.height/2,r.width,r.height,r.x>=R.x-3&&r.right<=R.right+3]}`); T(r[2] >= 47 && r[3] >= 47, `${nm}: touch place ${Math.round(r[2])}x${Math.round(r[3])}`); T(r[4], `${nm}: a touch place is cut off`); await p.mouse.click(r[0], r[1]); await ms(30); };
    // the touch place to tap next (-1: the move is done)
    const next = () => C(`c=>{const s=c.s,m=s.tm,H=c._hand||[],y=c.dplan.steps[c.tr.k].try,n=q=>H.filter(x=>x.q===q&&x.k==='hit').length+(m.base&&m.base[q]||0);
      if(m.t==='tap'&&y.m.ids.length>1){const o=H.findIndex(x=>m.on.includes(x.q)&&!y.m.ids.includes(x.q));if(o>=0)return o}
      if(y.next&&H.length&&H[0].i==null)return y.check(s,c)===true?-1:y.next(c);
      if(H.length&&H[0].i!=null&&y.m)return y.check(s,c)===true?-1:H.findIndex(x=>x.k==='plus'||x.k==='ring');
      if(m.t==='add'){for(const q in m.to)if(n(q)<m.to[q])return H.findIndex(x=>x.q===q&&x.k==='plus');return -1}
      if(m.t==='x'||m.t==='brk')return H.length?0:-1;
      if(m.t==='take'){for(const q in m.to)if((m.out[q]||[]).length<m.to[q])return H.findIndex(x=>x.q===q&&x.k==='hit'&&x.l==='Take it away');return -1}
      if(m.t==='slide')return c.tr.check(s,c)===true?-1:m.want?(m.want>m.sh?0:1):0;
      return -1}`);
    // the grid: tap the last part to shade (wrong: another part)
    const shade = async wrong => { const F = () => C(`c=>{const t=c.dplan.steps[c.tr.k].try.m;return t.R.map(r=>{const w=r.n===r.by?Math.min(r.n+r.by,r.max-r.a):r.n-r.by,g=v=>{const j=r.x?r.max-v:r.a+v-1,e=c.root.querySelector(t.dgm?'[data-u="'+r.ord[j]+'"]':'[data-id="p'+r.ri+'_'+j+'"]').getBoundingClientRect();return [e.x+e.width/2,e.y+e.height/2]};return [g(r.n),g(w)]})}`), n = (await F()).length;
      for (let j = 0; j < n; j++) { const q = (await F())[j][wrong ? 1 : 0]; await p.mouse.click(q[0], q[1]); await ms(50); if (wrong) return; } };
    const doMove = async wrong => {
      const t = await C(`c=>c.s.tm.t`); if (t === 'shade') return shade(wrong);
      if (wrong) { if (/^(cards|tap)$/.test(t)) { const n = await C(`c=>{const m=c.dplan.steps[c.tr.k].try.m,I=m.ids||(m.t==='pick'?[m.p]:[]);return c._hand.findIndex(x=>!I.includes(x.q))}`); if (n >= 0) await tap(n); return; }
        const right = await next(); if (t === 'slide') return tap(1 - right); if (/add|take|tint|move/.test(t) && right >= 0) await tap(right); return; }
      for (let k = 0; k < 60; k++) { const n = await next(); if (n < 0) return; await tap(n); } };
    try {
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${les}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 60000 });
      await p.evaluate(q => { const N = AwsajNav.toc, t = (typeof N === 'function' ? N() : N).flatMap(x => x.items).find(x => x.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, key); await ms(800);
      if (!await p.evaluate(k => [...(document.querySelector('.gbest-top[data-best]') || document).querySelectorAll('.gbb')].some(x => x.dataset.k === k), tool)) { GONE.push(nm); await p.close(); continue; }
      await p.evaluate(k => [...(document.querySelector('.gbest-top[data-best]') || document).querySelectorAll('.gbb')].find(x => x.dataset.k === k).click(), tool); await ms(1000); await click('[data-mode="try"]'); await ms(400);
      let end = false, mv = 0;
      for (let g = 0; g < 14 && !end; g++) {
        const t = await C(`c=>c.tr&&{k:c.tr.k,n:c.stp.list.length,read:c.tr.read,move:c.tr.move,slots:c.tr.slots.map(s=>({a:s.a,opts:s.opts,say:s.say})),kind:c.s.tm&&c.s.tm.t}`); if (!t) { T(false, `${nm}: no step to try`); break; }
        await snap(); const fits = await C(`c=>{const R=c.root.getBoundingClientRect(),e=c.root.querySelector('.tr-card,.wy-dm'),r=e.getBoundingClientRect(),b=[...c.root.querySelectorAll('.tr-pad button,[data-dm="tcheck"],[data-dm="tnext"]')].every(x=>{const q=x.getBoundingClientRect();return !q.width||(q.bottom<=innerHeight+1&&q.right<=R.right+1&&x.scrollWidth<=x.clientWidth+1)});return r.bottom<=innerHeight+1&&b}`); T(fits, `${nm} step ${t.k + 1}: the card or a key is cut off`);
        if (!t.read) {
          if (t.k === t.n - 1) T(!(await C(`c=>[...c.root.querySelectorAll('.dm-eq .eq-a, .dm-eq .dm-a')].some(x=>/\\d/.test(x.textContent))`)), `${nm} step ${t.k + 1}: the title shows the answer`);
          const fill = async wrong => { for (let j = 0; j < t.slots.length; j++) { const s = t.slots[j]; if (s.say) continue; await click(`[data-dm="tslot"][data-i="${j}"]`);
            if (s.opts) { const v = wrong ? s.opts.find(o => o !== s.a) : s.a; await C(`c=>[...c.root.querySelectorAll('[data-dm="topt"]')].find(x=>x.dataset.v===${JSON.stringify(v)}).click()`); }
            else { for (let q = 0; q < 9; q++) await click('[data-dm="tkey"][data-v="del"]'); const v = s.a.replace(/,/g, ''); for (const d of wrong ? v.replace(/\d/, x => (+x + 1) % 10 || 1) : v) await click(`[data-dm="tkey"][data-v="${d}"]`); } } };
          if (t.move) { mv++; moves[tool + ' ' + t.kind] = (moves[tool + ' ' + t.kind] || 0) + 1; await fill(false); await doMove(true); } else await fill(true);
          await click('[data-dm="tcheck"]'); await ms(420);
          if (!(await C(`c=>c.tr.done`))) {
            const m = await C(`c=>c.root.querySelector('.dm-t').innerText.replace(/\\s+/g,' ')`), hint = String(await C(`c=>c.tr.msg||''`)).replace(/<[^>]+>/g, ' ').replace(/^\s*[\d,.]+ is too (big|small)/, ''); T(/Not yet/.test(m), `${nm} step ${t.k + 1}: no "Not yet": ${m}`); await snap();
            if (!t.move) t.slots.filter(s => !s.say).forEach(s => T(!new RegExp(`(^|[^\\d,.a-z])${s.a.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^\\d,a-z])`, 'i').test(hint), `${nm} step ${t.k + 1}: the hint gives ${s.a}: ${hint}`));
            await (t.move ? doMove(false) : fill(false)); await click('[data-dm="tcheck"]');
          } else T(t.move, `${nm} step ${t.k + 1}: a wrong answer was right`);
          await ms(700); T(/Right!/.test(await words()), `${nm} step ${t.k + 1}: not "Right!": ${await words()}`); if (!(await C(`c=>c.tr.done`))) break;
        }
        if (t.k === t.n - 1) end = true; else { await click('[data-dm="tnext"]'); await ms(900); }
      }
      await ms(900); await snap(); T(end, `${nm}: did not reach the end`); T(!errs.length, `${nm}: ${errs[0]}`); console.log(`${end ? 'ok  ' : 'STOP'} ${nm}: ${mv} moves`);
    } catch (e) { T(false, `${nm}: ${String(e).slice(0, 200)}`); }
    await p.close();
  }
  if (!report(GONE, L.length)) bad++;
  await b.close(); console.log('moves:', Object.entries(moves).map(x => x.join(' ')).join(', ')); console.log(`${L.length} real problems, ${ok} checks passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
