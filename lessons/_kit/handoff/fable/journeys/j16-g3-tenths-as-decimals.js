/* J16 · G3 Tenths as decimals (decimal model must open in tenths). Runs the 3 standard teaching passes (passes.js) with this lesson's teacher intents. */
'use strict';
const { slidesFirst } = require('./passes');
module.exports = {
  id: 'j16', lesson: 'g3-tenths-as-decimals', title: "G3 Tenths as decimals (decimal model must open in tenths)",
  narrative: "Lesson plan: Goal: 1 tenth = 0.1; say a number three ways (tenths, fraction, decimal).\nWho needs support: Grade 3, ELL; students write 0.08 for 8 tenths.\nLook for: Tim's example (b): the decimal model must read the problem and open in tenths.",
  intents: {
    "ido": "I Do: 1 tenth = 0.1 on a bar of 10.",
    "idoTool": "Best tool 1: decimal grid, which must open in TENTHS (grid 10) for this problem.",
    "idoWrite": "Write 0.1 under the shaded part.",
    "wedoTool": "Place value chart with 0.1 counters."
  },
  passes: {
    'p1-slides-first': async t => {
      // Tim's example (b): open the decimal grid on a tenths problem: it must already be in tenths (10 strips)
      await t.step('Go to I Do; open the decimal grid from the guide on this tenths problem.', async () => { await t.guidePos('side'); await t.nextUntil('I Do'); await t.readGuide();
        for (let k = 0; k < 4; k++) { const r = await t.guideTool('decimalgrid'); if (!(r && r.skip)) return r; await t.next(); } return t.menuTool('decimalgrid'); });
      await t.step('Is it in tenths already (read from the problem)?', async () => { const s = await t.toolState('decimalgrid'); const ok = s && s.cells === 10;
        t.cur.checks.push({ id: 'tool-mode-inferred', ok, level: 'warn', msg: ok ? 'opened in tenths' : `opened with ${s && s.cells} cells on a tenths problem` }); });
      await t.step('Close it.', () => t.closeAllTools());
      await slidesFirst(t, module.exports);
    },
  },
};
