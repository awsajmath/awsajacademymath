/* Tests open a lesson the way a teacher sees it: require('./teacher_view.js') as the first line of any test that opens a lesson.
   The player looks for a test browser (navigator.webdriver) and then shows the OLD layout and the old bar, turns the "I can" line off and skips the
   first visit tour (player.js, simplebar.js, stems.js, tour.js). So the tests missed what teachers saw: the Talk first box covered the picture in 643
   lessons (26 Dec), because the "I can" line was off. This file takes that sign away on every page the test opens, so every default is the teacher's.
   The tour is marked as seen, like a teacher's second lesson; a test of the tour asks for it with ?tour=1.
   A test that is about an older layout still says so in the address: ?layout=classic, ?bar=full, ?stems=0. ?stems=auto is not needed any more.
   AWSAJ_VIEW=robot leaves all of this out. teacher_view_test.js checks it, and that no test forgets this line. */
'use strict';
if (process.env.AWSAJ_VIEW !== 'robot') {
  const asTeacher = () => {
    Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false, configurable: true });
    if (/[?&]tour=1\b/.test(location.search)) return;
    const seen = () => { try { if (!localStorage.getItem('awsajPlayer:tour')) localStorage.setItem('awsajPlayer:tour', 'done'); } catch (e) { /* a page with no storage (about:blank) */ } };
    seen(); document.addEventListener('DOMContentLoaded', seen);      // again when the page is read: many tests empty the storage as it opens
  };
  const browser = b => { if (b.__teacher) return b; b.__teacher = true;
    const n = b.newContext.bind(b); b.newContext = async o => { const c = await n(o); await c.addInitScript(asTeacher); return c; };
    const f = b.newPage.bind(b); b.newPage = async o => { const p = await f(o); await p.addInitScript(asTeacher); return p; }; return b; };
  const seen = new Set();
  [process.env.PW, '/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].filter(Boolean).forEach(w => {
    let m; try { m = require(w); } catch (e) { return; }
    if (seen.has(m.chromium)) return; seen.add(m.chromium);
    const l = m.chromium.launch.bind(m.chromium); m.chromium.launch = async o => browser(await l(o));
  });
}
