/* J01 · G2 Hundreds (2.NBT.A.1). Place value with bundles, the hundreds bucket, the place value chart and the number line. */
'use strict';
const { youDoAndExit } = require('./passes');
module.exports = {
  id: 'j01', lesson: 'g2-hundreds', title: 'G2 Hundreds: 10 tens make 100',
  narrative: `Lesson plan: Grade 2, ELL-heavy class. Goal: students see that 10 tens make 1 hundred and count in hundreds (100, 200 ... 1,000).
Who needs support: 4 ELL students who count 100 as "ten-ten"; 2 SPED students who need to touch the bundles before the chart.
The teacher models with sticks (bundles tool, hundreds bucket), bridges to the place value chart, then the number line in 100s.`,
  intents: {
    ido: 'I Do 1: I want students to see 10 tens make 100. I read the guide\'s Say line first.',
    idoTool: 'Open the best tool (bundles, 10 tens) so they see ten bundles.',
    wedo: 'We Do: count in hundreds together. What do I ask?',
    support: 'A SPED student still calls 300 "three": open the support card to re-teach with bundles.',
  },
  passNotes: { 'p1-slides-first': 'Scripted pass: the bundles → bucket → chart → number line bridge.' },
  passes: {
    'p1-slides-first': async t => {
      await t.step('Start: guide at the side. Read the student line: "In this lesson we will count in 100s".', async () => { await t.guidePos('side'); await t.readGuide(); });
      await t.step('Warm-up: pick box 1, read its note (warm-ups review older skills).', async () => { await t.nextUntil('Warm-up'); await t.pickProblem(0); await t.readGuide(); });
      await t.step('Box 4 is a bar model word problem: open its best tool to show part-whole.', async () => { await t.pickProblem(3); return t.bestTool(1); });
      await t.step('Close it; write 17 in box 4 with the pen (black).', async () => { await t.closeAllTools(); await t.color('black'); return t.write({ text: '17', label: 'warm box 4' }); });
      await t.step('I Do: I want students to see 10 tens make 100. Read the Say line.', async () => { await t.pointer(); await t.nextUntil('I Do'); await t.readGuide(); });
      await t.step('Find the I Do problem whose guide offers the bundles (10 tens) and open it from the guide.', async () => {
        for (let k = 0; k < 4; k++) { const r = await t.guideTool('bundles'); if (!(r && r.skip)) return r; await t.next(); }
        t.note('no I Do / We Do guide offers bundles: opened from Tools menu (defaults, not this problem)'); return t.menuTool('bundles'); }, { say: 'Look: one ten, two tens ... ten tens.' });
      await t.step('"Make a hundred": 10 tens go into the bucket. Students see the bucket say 100.', async () => { const r = await t.toolBtn('bundles', 'Make a hundred'); await t.say('Ten tens make one hundred.'); return r; });
      await t.step('Smooth-tool check: is "Make a hundred" visible without scrolling or opening settings?', () => t.controlReach('bundles', /Make a hundred/));
      await t.step('Dock the bundles in the side column, so I can write on the slide.', () => t.dock('bundles'));
      await t.step('Write "100" on the slide in blue, beside the model.', async () => { await t.color('blue'); return t.write({ text: '100', fx: 0.3, fy: 0.75, label: 'I Do 100' }); });
      await t.step('Bridge to the chart: open the place value chart from the Tools menu.', async () => { await t.pointer(); return t.menuTool('pvchart'); });
      await t.step('Switch to the student sheet: students write 100 in their box.', async () => { await t.sheet(); await t.think('Students find the I Do box on their sheet.'); });
      await t.step('On the sheet, ☰ Contents → I Do 1 and write 100 with the stylus.', async () => { await t.contents('I Do', 0); await t.color('black'); return t.write({ type: 'pen', text: '100', label: 'sheet 100' }); });
      await t.step('Back to the slides: my "10 tens = 100" ink must still be on the I Do slide, the bundles still in the bucket.', async () => { await t.pointer(); await t.slides(); return { note: (await t.toolText('bundles')).replace(/\s+/g, ' ').slice(0, 120) }; });
      await t.step('Next slide (I Do 2). Close all tools first.', async () => { await t.closeAllTools(); await t.next(); await t.readGuide(); });
      await t.step('We Do: count in 100s on a number line (from the guide; Tools menu if the guide has none).', async () => { await t.nextUntil('We Do'); await t.readGuide();
        for (let k = 0; k < 4; k++) { const r = await t.guideTool('numberline'); if (!(r && r.skip)) return r; await t.next(); } return t.menuTool('numberline'); });
      await t.step('The number line window: make it wider (⇲) so 0 to 1,000 fits.', () => t.resizeTool('numberline', 300, 0));
      await t.step('A+ so the back row sees the jumps.', () => t.toolZoom('numberline', '+', 2));
      await t.step('Pointer; close the tools.', async () => { await t.pointer(); await t.closeAllTools(); });
      await youDoAndExit(t, module.exports);
    },
  },
};
