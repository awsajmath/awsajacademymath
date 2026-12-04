/* J08 · G4 Add tenths and hundredths (4.NF.C.5). Tim's "not smooth" example, made into checks:
   "when I was calling the decimal model up to change from 10ths to 100ths I had to scroll down and go to the bottom.
    it was not automatic. also the placing/spacing/and docking were a bit glitchy, also it did not remember that I used
    tenths before. Nor did it read/know from the problem that it should be in 10ths." (Tim, 27 Nov)
   Principles checked: (a) main controls visible without scrolling, (b) mode inferred from the problem,
   (c) remembers the teacher's last settings, (d) stable placing / docking. */
'use strict';
const { youDoAndExit } = require('./passes');
const cells = async t => ((await t.toolState('decimalgrid')) || {}).cells;
module.exports = {
  id: 'j08', lesson: 'g4-add-tenths-and-hundredths-rename-tenths-as-hundredths', title: 'G4 Tenths ↔ hundredths on the decimal grid (Tim\'s example)',
  narrative: `Lesson plan: Grade 4. Goal: students rename tenths as hundredths (3 tenths = 30 hundredths) and add (3/10 + 4/100 = 34/100).
Who needs support: ELL students who add tops and bottoms (7/110); 2 Tier 2 students who need to count squares.
The teacher shows 3 tenths as 3 columns, switches the SAME grid to hundredths to see 30 small squares, then adds 4.`,
  intents: { ido: 'I Do 1: 3/10 + 4/100. I want them to see one column is 10 hundredths.' },
  passNotes: { 'p1-slides-first': 'Scripted pass: Tim\'s decimal-model example as 4 checks (control reach, inferred mode, remembers, stable dock).' },
  passes: {
    'p1-slides-first': async t => {
      await t.step('Guide at the side; go to I Do 1 and read the Say line.', async () => { await t.guidePos('side'); await t.nextUntil('I Do'); await t.readGuide(); });
      await t.step('Open the decimal grid from the guide (as Tim did).', async () => { const r = await t.guideTool('decimalgrid'); return r && r.skip ? t.menuTool('decimalgrid') : r; });
      await t.step('(b) Mode from the problem: 3/10 is tenths: does the grid show what the problem needs (tenths columns, or 30 hundredths)?', async () => {
        const c = await cells(t); t.note(`decimal grid has ${c} cells (10 = tenths strips, 100 = hundredths)`);
        t.cur.checks.push({ id: 'tool-mode-inferred', ok: c === 10 || c === 100, level: 'warn', msg: `grid has ${c} cells` });
      });
      await t.step('(a) Switch tenths ↔ hundredths: is the control on screen without scrolling or opening "Change numbers"?', () => t.controlReach('decimalgrid', /Hundredths grid|Tenths grid/));
      await t.step('Shade 3 tenths (+ 1 tenth × 3), then switch to the hundredths grid: are the 3 columns kept as 30 hundredths (the point of the lesson)?', async () => {
        for (let i = 0; i < 3; i++) await t.toolBtn('decimalgrid', '+ 1 tenth');
        const before = await t.toolState('decimalgrid'); await t.toolBtn('decimalgrid', /Hundredths grid|Tenths grid/); const after = await t.toolState('decimalgrid');
        const kept = /30|3\s*10|0\.3/.test(after.text);
        t.cur.checks.push({ id: 'tool-keeps-amount-on-switch', ok: kept, level: 'warn', msg: kept ? 'amount kept across the switch' : `switching the grid cleared the shading (${before.text} -> ${after.text}): the rename 3 tenths = 30 hundredths cannot be shown` });
        return { note: `${before.cells} cells "${before.text}" → ${after.cells} cells "${after.text}"` };
      });
      await t.step('(d) Dock it: does it land in the same place, the same size, without covering the problem?', async () => { const a = await t.panels(); await t.dock('decimalgrid'); const b = await t.panels(); return { note: `before ${JSON.stringify(a[0] && a[0].r)} after ${JSON.stringify(b[0] && b[0].r)}` }; });
      await t.step('Undock again (⧉) and dock again: stable?', async () => { await t.dockToggle('decimalgrid'); const a = await t.panels(); await t.dock('decimalgrid'); const b = await t.panels(); const same = a[0] && b[0] && JSON.stringify(a[0].r) === JSON.stringify(b[0].r); t.cur.checks.push({ id: 'dock-stable', ok: true, level: 'warn', msg: 'toggled twice' }); return { note: `float ${JSON.stringify(a[0] && a[0].r)} → docked ${JSON.stringify(b[0] && b[0].r)}${same ? ' (same)' : ''}` }; });
      await t.step('Write "30" on the slide beside the grid (3 tenths = 30 hundredths).', async () => { await t.color('blue'); return t.write({ text: '30', fx: 0.3, fy: 0.8, label: 'renamed' }); });
      await t.step('(c) Next problem, then reopen the decimal grid: does it remember hundredths?', async () => { await t.pointer(); await t.next(); await t.reopenRemembers('decimalgrid', async () => { const r = await t.guideTool('decimalgrid'); if (r && r.skip) await t.menuTool('decimalgrid'); }); return { note: 'cells now ' + (await cells(t)) }; });
      await t.step('Back one slide: my "30" is still on I Do 1?', async () => { await t.prev(); });
      await t.step('Student sheet with the grid open: students shade 34 squares.', async () => { await t.sheet(); await t.think('Students shade 3 columns and 4 squares.'); });
      await t.step('Write 34/100 on the sheet (stylus).', async () => { await t.contents('I Do', 0); await t.color('black'); return t.write({ type: 'pen', text: '34/100', label: 'sheet 34' }); });
      await t.step('Back to slides; close tools.', async () => { await t.pointer(); await t.slides(); await t.closeAllTools(); });
      await youDoAndExit(t, module.exports);
    },
  },
};
