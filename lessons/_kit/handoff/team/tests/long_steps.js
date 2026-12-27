// Tests of the long Steps window use this in place of require('playwright'): every page they open gets the long version
// (the shorter Steps, since 25 Dec, are what a teacher sees first; short_steps_test.js tests those).
require('./teacher_view.js');
const pw = require('playwright');
const LONG = () => { window.AWSAJ_STEPS_LONG = true; };
const launch = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = async o => {
  const b = await launch(o), ctx = b.newContext.bind(b), page = b.newPage.bind(b);
  b.newContext = async x => { const c = await ctx(x); await c.addInitScript(LONG); return c; };
  b.newPage = async x => { const p = await page(x); await p.addInitScript(LONG); return p; };
  return b;
};
module.exports = pw;
