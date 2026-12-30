// The tool check (lessons/_kit/tool_check.js): what counts as "ends on the answer", and that a tool on the off list leaves the
// lesson everywhere it was offered, and comes back when its row is changed.
//   node tool_check_test.js        (starts its own small server)
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const KIT = path.resolve(__dirname, '..', '..', '..'), ROOT = path.resolve(KIT, '..', '..'), { judge, judgeRow } = require(path.join(KIT, 'tool_judge.js'));
let ok = 0, bad = 0; const is = (c, w, x) => { if (c) ok++; else { bad++; console.log('FAIL', w, x === undefined ? '' : JSON.stringify(x)); } };
const J = [   // [what it should be, problem words, answer key, the last words of each part, the sum on top, other steps]
  ['fits', 'Work out 528 − 60. 528 − 60 =', '−20 to 508 · −40 to 468 · 468', ['So 528 − 60 = 468.']], ['fits', '400 ÷ 10 = 400 ÷ 100 =', '40 and 4. ÷ 10 moves the digits 1 place. ÷ 100 moves the digits 2 places.', ['400 ÷ 10 = 40.', '400 ÷ 100 = 4.']],
  ['fits', '742 ÷ 2', '7 ÷ 2 = 3 r 1, exchange: 14 ÷ 2 = 7, 2 ÷ 2 = 1. 742 ÷ 2 = 371', ['Add the top. So 742 ÷ 2 = 371.']], ['off', '180 ÷ 3 = 1,800 ÷ 3 = 1,818 ÷ 3 =', '60 · 600 · 606', ['So 1,818 ÷ 3 = 606.']],
  ['fits', 'Write 2 near doubles. Then add.', 'More than one answer. One way: 4 + 5 = 9 and 8 + 9 = 17.', ['So 4 + 5 = 9.']],
  ['word', 'Saad says 150 × 3 = 45. Is Saad correct? Yes No 150 × 3 =', 'No. 0 ones. 15 tens = 1 hundred and 5 tens. 3 + 1 = 4 hundreds. 450.', ['150 × 3 = 450.']],
  ['fits', 'Circle all the isosceles triangles.', 'A and C (B and D have no equal sides)', ['Circle A and C.']], ['read', 'Circle the shapes with 1 fourth shaded.', 'A and D', ['Look for a shape with 1 of 4 equal parts shaded.']],
  ['fits', 'Circle the better unit.', 'm', ['The best unit is m.']], ['fits', 'Circle all that are true.', 'a), b) and d)', ['Circle a), b) and d).']], ['fits', '12:30: a.m. or p.m.?', 'p.m.', ['Circle p.m.']],
  ['fits', 'Which shape is below the heart?', 'the circle', ['The circle is below the heart.']],
  ['fits', 'Write the other 2 vertices.', '(2, 4), (9, 2)', ['3 vertices: (2, 4), (9, 2).']], ['off', 'Write the other 2 vertices.', '(2, 4), (9, 2)', ['Go right. (9, 2).']],
  ['word', 'Write in Roman numerals. 55 =', 'LV', ['5 tens and 5 ones is 55.']], ['fits', 'Write in Roman numerals. 55 =', 'LV', ['55 is LV.']],
  ['fits', '76 + 8 =', '76 + 4 = 80, 80 + 4 = 84', ['So 76 + 8 = 84.']],
  ['off', 'Use 10 × 3 = 30 to find 12 × 3.', '12 × 3 = 30 + 6 = 36', ['We land on 30. So 10 × 3 = 30.']],
  ['off', 'Reem says, “56 ÷ 4 has remainder 2.” Do you agree? 56 ÷ 4 =', 'Disagree. 56 ÷ 4 = 14, no remainder.', ['1 on each plate. 2 left over. 6 ÷ 4 = 1 r 2.']],
  ['off', 'Half of 12 is . A fourth of 12 is .', '6. 3.', ['Half of 12 is 6.']],
  ['fits', 'Half of 12 is . A fourth of 12 is .', '6. 3.', ['Half of 12 is 6.', 'A fourth of 12 is 3.']],
  ['off', 'Estimate 604 + 38.', 'Estimate: 600 + 40 = 640.', ['We land on 642. So 604 + 38 = 642.']],
  ['fits', '1/4 of 12 are eaten. How many are left?', '9 dates are left.', ['12 − 3 = 9. 9 dates are left.']],
  ['off', '1/4 of 12 are eaten. How many are left?', '9 dates are left.', ['So 1/4 of 12 = 3.']],
  ['word', 'True or false? 848 ÷ 4 = 212', 'True. 848 ÷ 4 = 212.', ['So 848 ÷ 4 = 212.']],
  ['fits', '367 + 5 = 372 True False', 'True.', ['367 + 5 = 372 is true.']],
  ['off', '367 + 5 = 372 True False 254 + 6 = 250 True False', 'True. Then False, because 254 + 6 = 260.', ['367 + 5 = 372 is true.']],
  ['off', '9 = 3 + 6 True False 8 = 2 + 5 True False', 'True. False.', ['9 = 3 + 6 is true.']],
  ['fits', '56 ÷ 6 =', '9 r 2', ['56 ÷ 6 = 9 r 2.']], ['fits', '764 × 10 =', '7640', ['764 × 10 = 7,640.']],
  ['fits', 'Write <, > or =. 0.45 0.5', '<', ['So 0.45 < 0.5.']], ['fits', 'Circle the obtuse angle.', 'B', ['Circle B.']],
  ['fits', 'How much is left?', 'QR 4 and 35 dh', ['It is 435 dh.']], ['fits', 'Add. Use the number line.', '7 tenths', ['We land on 7/10.']],
  ['fits', 'Find the sum.', '1 13/20 kg', ['So it is 33/20.']], ['fits', 'Write the number.', 'forty-one', ['41 in words is forty-one.']],
  ['fits', 'Which is the improper fraction? 3 fourths 5 fourths', '5 fourths', ['Circle 5/4.']],
  ['fits', 'A pen costs QR 2 and 40 dh. A book costs QR 3 more. How much is the book?', 'QR 5 and 40 dh', ['240 dh + 300 dh = 540 dh.']],
  ['fits', 'Write <, > or =. 900 g 1 kg', '900 g < 1 kg.', ['So 900 < 1,000.']], ['fits', 'Estimate the area.', 'Area about 20 cm² (accept 18 to 22).', ['The area is about 21 square cm.']],
  ['fits', 'Find 27 + 6. Write it in columns.', '33. 7 + 6 = 13: write 3 ones, 1 ten goes to the tens.', ['So 27 + 6 = 33.']],
  ['fits', 'Circle coins that make 30 dh.', '25 + 5, or 10 + 10 + 10', ['25 + 5 = 30.']], ['fits', 'Find 638 ÷ 3. 600 ÷ 3 = 30 ÷ 3 = 8 ÷ 3 = 638 ÷ 3 =', '200; 10; 2 r 2; 212 r 2', ['638 ÷ 3 = 212 r 2.']],
  ['off', '16 + 4 = 16 + 5 = 16 + 6 =', '20 · 21 · 22', ['So 16 + 4 = 20.']], ['off', '10 more than 132? 100 more than 132?', '142 · 232', ['132 + 10 = 142.']], ['off', '40 + 30 + 20 =', '40 + 30 + 20 = 90.', ['40 + 30 = 70.']],
  ['off', 'Reem has 1 third of 24. Amir has 1 fourth of 24. How many in total?', '24 ÷ 3 = 8. 24 ÷ 4 = 6. 8 + 6 = 14 counters.', ['24 ÷ 3 = 8.']],
  ['read', 'What do you see?', 'the big glass on the right', ['3 is more than 2.']],
  ['fits', 'Sara has this money. Reem has 10 dh more. Draw the money of Reem.', '90 dh: 50 dh + 25 dh + 10 dh + 5 dh.', ['The total is 90 dh.']], ['off', 'Reem has 10 dh more. Draw the money of Reem.', '90 dh: 50 dh + 25 dh + 10 dh + 5 dh.', ['The total is 80 dh.']],
  ['fits', 'It is 1:41. Draw the time 5 minutes later.', '1:46. Short hand nearly at 2. Long hand 1 small mark past 9.', ['The time is 1:46.']], ['fits', 'Draw counters to show 9.04.', '9 ones, 0 tenths and 4 hundredths.', ['9 ones and 4 hundredths. The whole is 9.04.']],
  ['fits', 'Who has more money?', 'Nasser. QR 11 > QR 5 and 75 dh', ['So 1,100 > 575. The answer is Nasser.']], ['off', 'There are 27 stickers in all. Draw the circles for Omar.', 'Omar: 3 circles.', ['So 27 − 21 = 6. Omar has 6 stickers.']],
];
for (const [w, words, key, ends] of J) { const r = judge({ words, key }, { parts: ends.map(e => ({ steps: ['Look.', e + ' Why? We checked. Class echo Good.'], eq: '' })) }); is(r.is === w, `judge: ${words} -> ${key} | ${ends.join(' / ')}`, r); }
const row = (key, ...ends) => judgeRow({ words: '5 × 8 = 40 7 × 8 = 4 × 8 =', key, tools: ends.map(e => ({ parts: [{ steps: [e], eq: '' }] })) }).map(r => r.is).join();
is(row('56. 32.', 'So 7 × 8 = 56.', 'So 4 × 8 = 32.') === 'part,part', 'two tools that share the answers stay on');
is(row('56. 32.', 'So 7 × 8 = 56.', 'So 7 × 8 = 56.') === 'off,off', 'two tools that do the same half come off');
is(row('56. 32.', 'So 7 × 8 = 56.', 'So 7 × 8 = 56. So 4 × 8 = 32.') === 'off,fits', 'a half beside a whole comes off');

const SLUG = 'g2-multiply-by-3', Q = 'youdo-7';
(async () => {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json' };
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, path.normalize(decodeURIComponent(q.url.split('?')[0]))); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r)); const b = await chromium.launch(), base = `http://127.0.0.1:${srv.address().port}/lessons/${SLUG}/index.html?layout=aplus&bar=simple`;
  // off: the text of toolsoff.js; late: it arrives after the guide is drawn
  const open = async (off, late, sl = SLUG, q0 = Q) => {
    const x = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }), p = await x.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    await p.route(/toolsoff\.js/, async r => { if (late) await new Promise(z => setTimeout(z, 4000)); await r.fulfill({ status: 200, contentType: 'text/javascript', body: 'window.AwsajToolsOff = ' + JSON.stringify(off) + ';' }); });
    await p.goto(base.replace(SLUG, sl), { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready, null, { timeout: 60000 });
    const row = () => p.evaluate(async q => {
      try { AwsajPlayer.guide(true); } catch (e) { /* open */ } const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = T.flatMap(t => t.items).find(i => i.key === q && i.slide != null);
      AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); await new Promise(r => setTimeout(r, 900)); const el = document.querySelector('.gbest-top[data-best]');
      return { names: [...el.querySelectorAll('.gbb:not(.gbecho):not(.g3xt)')].map(z => z.dataset.k), nums: [...el.querySelectorAll('.gbn')].map(z => z.textContent), echo: !!el.querySelector('.gbecho'), list: AwsajAplus.bestList().map(c => c.k), extra: [...el.querySelectorAll('.g3xt .gbt')].map(z => z.textContent), setup: AwsajPlayer.bestParse(el, true).list.filter(c => { try { return AwsajTK.setupFor(c.k); } catch (e) { return false; } }).map(c => c.k), all: AwsajPlayer.bestParse(el, true).list.map(c => c.k), mark: AwsajPlayer.rowMark(el.dataset.best) };
    }, q0);
    return { p, x, row, errs };
  };
  const a = await open({}), A = await a.row(); await a.x.close();
  is(A.names.length >= 2 && A.names.join() === A.list.join(), 'nothing off: the row as it was', A);
  const cut = A.names[1], left = A.names.filter((k, i) => i !== 1), OFF = { [SLUG]: { [A.mark]: [1] } };
  const c = await open(OFF), C = await c.row();
  is(C.names.join() === left.join(), `${cut} is off the row`, C); is(C.list.join() === left.join(), 'and off the bottom bar and the Tools menu', C.list); is(C.all.join() === A.all.join(), 'the check still sees it', C.all);
  is(C.nums.slice(0, left.length).join() === left.map((k, i) => i + 1).join(), 'the numbers have no gap', C.nums); is(C.extra.join() === A.extra.join(), 'it does not come back as an extra tool', C.extra); is(A.setup.includes(cut) && !C.setup.includes(cut), 'the tools menu does not open it with the old set-up', [A.setup, C.setup]); is(C.echo === A.echo, 'Class echo stays', C); is(!c.errs.length, 'no script error', c.errs); await c.x.close();
  const d = await open({ [SLUG]: { zzzz: [1] } }), D = await d.row(); await d.x.close(); is(D.names.join() === A.names.join(), 'a row that was changed is not on the list any more', D);
  const e = await open({ 'g2-multiply-by-4': { [A.mark]: [1] } }), E = await e.row(); await e.x.close(); is(E.names.join() === A.names.join(), 'the same row in another lesson stays', E);
  const f = await open(OFF, true); await f.row(); await f.p.waitForTimeout(4500); const F = await f.p.evaluate(() => { const el = document.querySelector('.gbest-top[data-best]'); return { names: [...el.querySelectorAll('.gbb:not(.gbecho):not(.g3xt)')].map(z => z.dataset.k), echo: !!el.querySelector('.gbecho') }; }); await f.x.close();
  is(F.names.join() === left.join() && F.echo === A.echo, 'the list comes late: the row is drawn again', F);
  // a tool after the first three (from the teacher notes): off the row and out of the numbers, the others stay; another set-up's mark does nothing
  const SX = 'g1-make-equal-groups-grouping', QX = 'pre-0', g = await open({}, false, SX, QX), G = await g.row();
  is(G.extra.length > 1, 'the row has tools after Class echo', G); if (G.extra.length) {
    const X = await g.p.evaluate(() => { const el = document.querySelector('.gbest-top[data-best]'), z = [...el.querySelectorAll('.g3xt')].map(b => b._cfg); return { cfg: z, m: z.map(c => AwsajPlayer.extraMark(c)), other: z.map(c => AwsajPlayer.extraMark(Object.assign({}, c, { n9: 99 }))) }; }); await g.x.close();
    is(X.cfg.every(Boolean), 'each extra button knows its set-up', X); const go = async m => { const h = await open({ [SX]: { [G.mark]: m } }, false, SX, QX), H = await h.row(); await h.x.close(); is(!h.errs.length, 'no script error (extra)', h.errs); return H; };
    const H = await go(X.m); is(!H.extra.length && H.names.join() === G.names.join() && H.echo === G.echo, 'all extra tools off: the best tools and Class echo stay', H);
    is(H.nums.length === G.nums.length - G.extra.length, 'their numbers go too', [G.nums, H.nums]); const O = await go(X.other); is(O.extra.join() === G.extra.join(), 'the mark is for one set-up', O);
  }
  { const { faultsOf } = require(path.join(KIT, 'tool_check.js')), tool = (at, k, end) => ({ at, k, name: k, cfg: { k }, ...(end ? { parts: [{ steps: [end], eq: '' }] } : { none: 'no Show me' }) }), pr = o => Object.assign({ q: 'q', label: 'Q', words: '5 × 8 =', key: '40', mark: 'm', xmark: 'xa xb xc', tools: [tool(0, 'array'), tool('xa', 'cube'), tool('xb', 'hundred', 'So 5 × 6 = 30.'), tool('xc', 'counters', 'So 5 × 8 = 40.')] }, o), S0 = () => ({ faults: {}, fine: {} });
    const r = faultsOf(S0(), 'l', [pr()], true).out; is(r.map(f => f.k + f.off).join() === 'cube1,hundred1', 'an extra tool with no Show me or a wrong end is off, also with --keep; a Best tool with no Show me stays', r);
    const s = S0(); s.faults.l = r; is(faultsOf(s, 'l', [pr({ same: 2, tools: [tool(0, 'array')] })]).out.length === 2 && !faultsOf(s, 'l', [pr({ same: 1, tools: [tool('xa', 'cube', 'So 5 × 8 = 40.')] })]).out.length, 'only the Best tools played again: the extra ones stay as they were; played and mended: back'); }
  console.log(ok, 'passed,', bad, 'failed'); await b.close(); srv.close(); process.exit(bad ? 1 : 0);
})();
