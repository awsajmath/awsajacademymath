// The Steps button is hidden on the site until Steps are fixed (Tim, 10 Dec); the Guide panel step dots stay. With ?steps=off (what a teacher's browser gets by
// default) no problem has a Steps button and AwsajSteps.open does nothing; ?steps=on brings them back.
// node steps_hidden_test.js <port>
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8765;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  for (const slug of ['g1-add-and-subtract-10s', 'g4-multiply-a-2-digit-number-by-a-2-digit-number', 'k-addition-problems']) {
    for (const mode of ['off', 'on']) {
      const p = await b.newPage({ viewport: { width: 1366, height: 768 } });
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple&steps=${mode}`);
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajPlayer, null, { timeout: 15000 }).catch(() => { });
      await p.waitForTimeout(2500);
      const r = await p.evaluate(() => { const A = window.AwsajSteps, l = A.list();
        return { btns: document.querySelectorAll('.ps-btn').length, n: l.length, opened: l.length ? !!A.open(l[0].q) : null, on: A.on }; });
      if (mode === 'off') { ok(r.btns === 0, `${slug} off: no Steps button (${r.btns})`); ok(!r.opened, `${slug} off: open does nothing`); ok(r.on === false, `${slug} off: AwsajSteps.on is false`); }
      else { ok(r.btns > 0, `${slug} on: Steps buttons (${r.btns})`); ok(r.on === true, `${slug} on: AwsajSteps.on`); }
      await p.close();
    }
  }
  await b.close();
  console.log(`steps_hidden_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
