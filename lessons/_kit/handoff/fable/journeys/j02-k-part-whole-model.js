/* J02 · K Part-whole model (K.OA.A.3). Best-tools pilot: ★ row and support-card concrete / visual tools are filled. */
'use strict';
const { youDoAndExit } = require('./passes');
module.exports = {
  id: 'j02', lesson: 'k-part-whole-model', title: 'K Part-whole model: two parts make the whole',
  narrative: `Lesson plan: Kindergarten, 5-year-olds, mostly ELL; 3 students with SPED plans who need objects in their hands first.
Goal: students see that the whole (5 animals) is made of two parts (3 dogs and 2 cats) and say "3 and 2 make 5".
The teacher counts real objects, then counters on the part-whole mat, then the drawn model, using the guide's ★ Best tools in rank order.`,
  intents: {
    warm: 'Warm-up box 1: count the objects. I read its note first (K: one short instruction at a time).',
    warmTool: 'A student miscounts: open best tool 1 (counters) to count together, touching each one.',
    ido: 'I Do 1: I want them to see 5 animals split into 3 dogs and 2 cats. I read the Say line aloud.',
    idoTool: 'Best tool 1 (lesson\'s own model), loaded with 5 = 3 + 2.',
    idoWrite: 'Write 3+2=5 under the model as I say "3 and 2 make 5".',
    wedo: 'We Do: students tell me the parts; I record.',
    support: 'Amir can\'t say the parts: open the support card.',
    supportTool: '✋ Concrete tool: counters on the mat, so he moves them himself.',
  },
  passNotes: { 'p1-slides-first': 'Scripted pass: best tools in rank order 1 → 2 → 3, and the support card concrete → visual bridge.' },
  passes: {
    'p1-slides-first': async t => {
      const J = module.exports;
      await t.step('Start: guide at the side; say the student line.', async () => { await t.guidePos('side'); await t.readGuide(); });
      await t.step(J.intents.warm, async () => { await t.nextUntil('Warm-up'); await t.pickProblem(0); await t.readGuide(); });
      await t.step(J.intents.warmTool, () => t.bestTool(1));
      await t.step('Close; write the number in box 1 (black, finger).', async () => { await t.closeAllTools(); await t.color('black'); return t.write({ type: 'touch', label: "K warm 1" }); });
      await t.step(J.intents.ido, async () => { await t.pointer(); await t.nextUntil('I Do'); await t.readGuide(); });
      await t.step('Best tool 1: the lesson\'s own model (the part-whole picture on the slide).', () => t.bestTool(1));
      await t.step('Best tool 2: the bridge one step more concrete (picture counters). Two tools now: where do they go?', () => t.bestTool(2));
      await t.step('Best tool 3: a different view of the same idea.', () => t.bestTool(3));
      await t.step('Too many windows for K: dock them so the problem stays big.', () => t.dock(null));
      await t.step(J.intents.idoWrite, async () => { await t.color('blue'); return t.write({ text: "3+2=5", fx: 0.5, fy: 0.85, label: 'K I Do' }); });
      await t.step('Close all tools; We Do.', async () => { await t.pointer(); await t.closeAllTools(); await t.nextUntil('We Do'); await t.readGuide(); });
      await t.step('Open the support card (a child is stuck).', () => t.supportCard());
      await t.step('✋ Concrete tool from the card.', () => t.supportTool('concrete'));
      await t.step('👁 Visual tool from the card (bridge to the drawing).', () => t.supportTool('visual'));
      await t.step('Students try it on their sheet: switch view with the tools still open.', async () => { await t.sheet(); await t.think('Students draw the parts on their sheet.'); });
      await t.step('On the sheet: write the parts in the We Do box (stylus).', async () => { await t.contents('We Do', 0); await t.color('black'); return t.write({ type: 'pen', text: "3", label: "K sheet" }); });
      await t.step('Back to the slides; close the tools.', async () => { await t.pointer(); await t.slides(); await t.closeAllTools(); });
      await youDoAndExit(t, J);
    },
  },
};
