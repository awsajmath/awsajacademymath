/* The three standard teaching passes. Each is a full lesson taught by a teacher, in the lesson's own order, driven by
   the lesson's structure (lib.js reads its slides) and by the journey's teaching intents (journeys/jNN-*.js).

   pass 1  slides-first   Teach from the slides: warm-up, I Do modelled with the guide's best tool and the pen, We Do on the
                          slide then on the student sheet, You Do pop-up, support card for a student who does not get it,
                          exit, print. Guide at the side.
   pass 2  sheet-first    Teach from the student sheet (what students hold): step through the problems with ▼, read the guide
                          at the bottom, write answers in several colours, open the PDFs and come back, then the slides,
                          and check the sheet ink is still on its page.
   pass 3  mixed-heavy    Lots of tools: best tools 1-2-3 plus a menu tool, dock / popup, drag, resize, A+, guide at the top,
                          tools open while switching views, magic ink, highlighter, eraser, undo, clear, Expand all,
                          feedback, then 12 seeded free-play actions.

   A journey can replace any pass with its own scripted pass (see j01-g2-hundreds.js). Intents come from J.intents. */
'use strict';
const { freePlay } = require('./lib');

const I = (J, k, d) => (J.intents && J.intents[k]) || d;
const hasSec = (t, sec) => t.lesson.slides.some(s => s.sec === sec && !/answers|Extra/i.test(s.bar));

async function slidesFirst(t, J) {
  await t.step(I(J, 'start', 'Open the lesson with the guide at the side; read the student line aloud so the class knows the goal.'), async () => { await t.guidePos('side'); await t.readGuide(); });
  if (hasSec(t, 'Warm-up')) {
    await t.step(I(J, 'warm', 'Warm-up: students try the 4 boxes; I pick box 1 and read its guide note.'), async () => { await t.nextUntil('Warm-up'); await t.pickProblem(0); await t.readGuide(); });
    await t.step(I(J, 'warmTool', 'Box 1: a student is stuck, so I open its best tool to show the idea.'), () => t.bestTool(1));
    await t.step('Close the tool and write the answer in box 1 with the black pen, so everyone sees it.', async () => { await t.closeAllTools(); await t.color('black'); await t.write({ label: 'warm box 1' }); });
    await t.step('Box 3 with my finger (touch), in red: show the harder one.', async () => { await t.pointer(); await t.pickProblem(2); await t.color('red'); return t.write({ type: 'touch', label: 'warm box 3' }); });
    await t.step('Show the warm-up answers.', async () => { await t.pointer(); await t.next(); });
  }
  if (hasSec(t, 'I Do')) {
    await t.step(I(J, 'ido', 'I Do 1: I model the method. First I read the guide steps and Say line.'), async () => { await t.nextUntil('I Do'); await t.readGuide(); });
    await t.step(I(J, 'idoTool', 'Open best tool 1, already loaded with this problem, to show the structure.'), () => t.bestTool(1));
    await t.step(I(J, 'idoWrite', 'Write the key step on the slide beside the tool (blue), so the model and the numbers sit together.'), async () => { await t.color('blue'); return t.write({ fx: 0.25, fy: 0.5, label: 'I Do model' }); });
    await t.step('Highlight the number that matters.', () => t.highlight({ fx: 0.2, fy: 0.35 }));
    await t.step('Put the tool in the side column (◫) so the slide is clear for writing.', () => t.dock(null));
    await t.step('Close the tool; next slide.', async () => { await t.pointer(); await t.closeAllTools(); await t.next(); });
  }
  if (hasSec(t, 'We Do')) {
    await t.step(I(J, 'wedo', 'We Do: we solve it together; I read what to ask the class.'), async () => { await t.nextUntil('We Do'); await t.readGuide(); });
    await t.step(I(J, 'wedoTool', 'Open the guide\'s first tool for this problem.'), () => t.guideTool());
    await t.step('Write a student\'s answer on the slide (green).', async () => { await t.color('green'); return t.write({ label: 'We Do slide' }); });
    await t.step('Switch to the student sheet so they see where to write it on their page.', async () => { await t.pointer(); await t.closeAllTools(); await t.sheet(); });
    await t.step('On the sheet, ☰ Contents → We Do 1 (the same problem) and write the answer with the pen, as students will.', async () => { await t.contents('We Do', 0); await t.color('black'); return t.write({ type: 'pen', label: 'sheet answer' }); });
    await t.step('Back to the slides: my We Do writing must still be on its slide.', async () => { await t.pointer(); await t.slides(); });
  }
  await youDoAndExit(t, J);
}

/* the end of a lesson: You Do pop-up, support card (concrete then visual tool), exit, print, Extra Practice */
async function youDoAndExit(t, J = {}) {
  if (hasSec(t, 'You Do')) {
    await t.step(I(J, 'youdo', 'You Do: I show problem 1 big (pop-up) for the class.'), async () => { await t.nextUntil('You Do'); const s = t.lesson.slides[(await t.where()).slide]; if (!s.ypop) return { skip: 'no You Do pop-up on this lesson' }; await t.pickProblem(0); });
    await t.step('Write on the pop-up to start them off.', async () => { await t.color('blue'); return t.write({ label: 'You Do pop-up' }); });
    await t.step(I(J, 'support', 'A student does not get it: open the Visual / concrete support card.'), async () => { await t.pointer(); return t.supportCard(); });
    await t.step(I(J, 'supportTool', 'Open its concrete tool to re-teach with objects.'), () => t.supportTool('concrete'));
    await t.step('Then its visual tool to bridge to the picture.', () => t.supportTool('visual'));
    await t.step('Close the tools and the pop-up.', async () => { await t.closeAllTools(); await t.closePop(); });
  }
  if (hasSec(t, 'Exit')) {
    await t.step(I(J, 'exit', 'Exit ticket: students answer on their own; I read the guide for what to look for.'), async () => { await t.nextUntil('Exit'); await t.readGuide(); });
  }
  await t.step('Print the lesson sheet for tomorrow (Print ▸ Lesson only ▸ Open in new tab), then come back to the lesson.', () => t.printMenu('lesson'));
  await t.step('Extra Practice for early finishers.', async () => { if (!(await t.page.locator('#xpBtn').isVisible())) return { skip: 'no Extra Practice' }; await t.extraPractice(); });
}

async function sheetFirst(t, J) {
  await t.step(I(J, 's_start', 'Start on the student sheet, the page the students hold. Guide at the bottom.'), async () => { await t.sheet(); await t.guidePos('bottom'); });
  await t.step('First problem: ▼ picks it; read the guide for it.', async () => { await t.sheetProblem(1); await t.readGuide(); });
  await t.step(I(J, 's_tool', 'Open its best tool beside the sheet.'), () => t.bestTool(1));
  await t.step('Write the answer on the sheet (black, stylus).', async () => { await t.color('black'); return t.write({ type: 'pen', label: 'sheet p1' }); });
  await t.step('Next problem ▼ with the tool still open: does the tool follow the problem?', async () => { await t.pointer(); await t.sheetProblem(1); await t.readGuide(); });
  await t.step('Write in blue with a finger.', async () => { await t.color('blue'); return t.write({ type: 'touch', label: 'sheet p2' }); });
  await t.step('Jump ahead 3 problems (▼▼▼) and write in red.', async () => { await t.pointer(); await t.sheetProblem(3); await t.color('red'); return t.write({ label: 'sheet p5' }); });
  await t.step('Undo that last mark (wrong place).', async () => { await t.undo(); t.marks.pop(); });
  await t.step('Open the student sheet PDF in a new tab, then come back.', () => t.openPdf('sheet'));
  await t.step('Open the Extra Practice PDF, then come back.', () => t.openPdf('extra'));
  await t.step('To the slides (the same problem should be in focus).', async () => { await t.pointer(); await t.closeAllTools(); await t.slides(); });
  await t.step('Next slide, then back to the sheet: my sheet ink must be on the same page and problem.', async () => { await t.next(); await t.sheet(); await t.page.waitForTimeout(600); });
  await t.step('Contents: jump to the You Do part on the sheet.', () => t.contents('You Do'));
  await t.step('Feedback 💬 on this page.', () => t.slideFeedback());
  await t.step('Print the sheet with my writing (Print ▸ Everything ▸ Cards).', () => t.printMenu('all', 'cards'));
}

async function mixedHeavy(t, J) {
  await t.step(I(J, 'm_start', 'Guide at the top; go to the I Do.'), async () => { await t.guidePos('top'); if (hasSec(t, 'I Do')) await t.nextUntil('I Do'); });
  await t.step('Expand all teacher notes (Watch for, ELL, Tier 2).', () => t.expandAll().catch(() => ({ skip: 'no Expand all here' })));
  await t.step('Best tool 1.', () => t.bestTool(1));
  await t.step('Best tool 2 at the same time.', () => t.bestTool(2));
  await t.step('Best tool 3 too.', () => t.bestTool(3));
  await t.step('Plus the number line from the Tools menu.', () => t.menuTool('numberline'));
  await t.step('Side by side: dock them all (◫).', () => t.dock(null));
  await t.step('Drag one out of the column (undock) to the middle.', async () => (await t.panels()).length ? t.dragTool(null, -500, 120) : { skip: 'no tool open' });
  await t.step('Make it bigger from the ⇲ corner.', async () => (await t.panels()).length ? t.resizeTool(null, 160, 100) : { skip: 'no tool open' });
  await t.step('A+ three times so the back row can see it.', async () => (await t.panels()).length ? t.toolZoom(null, '+', 3) : { skip: 'no tool open' });
  await t.step('Magic colour ink on the slide.', () => t.magicInk());
  await t.step('Magic answer pen.', () => t.magicAnswer());
  await t.step('Pen in red: write on the slide around the tools.', async () => { await t.color('red'); return t.write({ fx: 0.2, fy: 0.4, label: 'mixed slide' }); });
  await t.step('Switch to the student sheet with tools open.', async () => { await t.pointer(); await t.sheet(); });
  await t.step('Write on the sheet next to the tools (green).', async () => { await t.sheetProblem(2); await t.color('green'); return t.write({ label: 'mixed sheet' }); });
  await t.step('Back to slides: tools, values and focus as I left them?', async () => { await t.pointer(); await t.slides(); });
  await t.step('Highlighter on the key number.', () => t.highlight({ fx: 0.6, fy: 0.3 }));
  await t.step('Eraser on that highlight (only it should go).', () => t.erase());
  await t.step('Feedback 💬 on a tool.', async () => (await t.panels()).length ? t.toolFeedback(null) : { skip: 'no tool open' });
  await t.step('Clear the ink on this slide (🗑) and close all tools.', async () => { await t.pointer(); await t.clearInk(); t.marks = t.marks.filter(m => m.view !== 'slides'); await t.closeAllTools(); });
  await t.step('Support card on the You Do: visual tool.', async () => { if (!hasSec(t, 'You Do')) return { skip: 'no You Do' }; await t.nextUntil('You Do'); await t.pickProblem(1).catch(() => {}); await t.closePop(); const r = await t.supportCard(); if (r && r.skip) return r; return t.supportTool('visual'); });
  await freePlay(t, J.freeSteps || 12, J.seed || 7);
}

module.exports = { youDoAndExit, slidesFirst, sheetFirst, mixedHeavy, PASSES: { 'p1-slides-first': slidesFirst, 'p2-sheet-first': sheetFirst, 'p3-mixed-heavy': mixedHeavy } };
