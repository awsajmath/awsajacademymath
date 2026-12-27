// The touch-first tool frame (handoff/TOOLS_PLAN.md, DESIGN.md "Tools"), for the tools converted so far:
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/tools_touch_test.js PORT
//   options: ONLY=key,key   SHOTS=dir (screenshots of each tool at 1366 x 768, normal and A+ x2, deviceScaleFactor 1)
// For each converted tool (fraction bar, then the top 5 by use: number line, place value chart, bar model, ten frame,
// base-ten blocks), in the A+ lesson player:
//  1. No select elements and no pop-up menus: every button of the tool (the bar, its own controls, the gear's panel) and
//     a tap on its picture's parts leave no keypad, digit picker, choice list or context bubble open.
//  2. Every target is at least 60 px at 1920 x 1080 (at least 44 px at 1366 x 768).
//  3. The controls are under the picture and the bottom bar is at the bottom (or both in the column beside the picture,
//     Tim's layout C for a Guide-panel tab): Load this problem, Show answer, Show steps,
//     Start again and Feedback always in the bar; Undo, pen and A− / A+ behind the gear, not in the bar.
//  4. Load this problem, for the sample problems of handoff/tools-audit/sample_210.csv that use the tool (their ★ config
//     put in LESSON.best for the problem on screen): every number the problem gives (in its text and its config) is in the
//     loaded model, and the answer is not, until Show answer. The ½ = 5/10 fraction bar problem loads both bars.
//  5. Start again after moves brings back the problem as loaded.
//  6. Show steps: one step a tap, with words and the part it is about lit; after the answer the steps play by themselves (Pause / Play) and Start
//     again stops them; with reduced motion nothing plays by itself.
//  7. The setting "Open tools with this problem's numbers" stays off: opening a tool never loads the problem.
//  8. Clear (Tim, 4 Dec: every tool has one, on the bottom bar, never behind the gear): after moves and a pen line,
//     Clear wipes the drawing and the class's marks (the tool's own clear, or back to the start when that is the same).
//  9. Bundles Show me plans; 10. Cube towers Show me plans and Try it; 11. Counting stick Show me plans and Try it; 12. Bar builder
//     Show me plans and Try it; 13. Compare Show me plans and Try it (tools audit 18 Dec); 14. Mixed numbers Show me plans
//     and Try it, the shared shape kit (every shape cuts into exactly equal parts) and the Mixed | Improper | Both view; 15. Time
//     line Show me plans (how long, end time, count back, a clock; 12:00, midnight, 24-hour), Try it, the jumps animated. 16. Side
//     and top view. 17. Thermometer Show me plans (read by the mark value, colour to, warmer / colder, the difference, compare,
//     below zero, a counting pattern), the no-plan guard, Try it (drag the red line, a gentle hint), the hops animated.
//  18. Symmetry Show me plans (fold: match / no match; count the lines; draw the line; the circle; sort the shapes; copy
//     the half on a grid: vertical, horizontal and diagonal lines), the no-plan guard, Try it (tap the line, tap the
//     shapes, tap squares: a wrong square gets a hint), the fold animated (nothing moves with reduced motion).
//  19. Tangram Show me plans (count the pieces, 2 triangles join, a new way, cut on the line, the house, the boat's flip,
//     turn into the square, which piece fits, the flip fit, the sail, your own picture), the no-plan guard (the select-shapes
//     boat: "the red shape for the bottom"), Try it (real drags snap into the outline, taps turn, Flip, gentle hints, pick,
//     cut), the moves animated one piece at a time (nothing moves with reduced motion).
//  20. Picture graph Show me plans (read a row by the key, a part picture, compare 2 rows, the total, draw from a table,
//     complete the "?" row, how many circles, a half circle), the no-plan guard, the pictures match the problem, Try it (real
//     taps build a row, the right side of a space makes a half, gentle hints; count by the key, then pick; the longer row;
//     each row, then the total), new pictures and hops animated (nothing moves with reduced motion).
//  21. Geoboard Show me plans (perimeter with jump arcs, cm or units; sides and corners / vertices; right angles; the name;
//     draw a shape; a line N spaces long; 1 horizontal and 1 vertical line), the no-plan guard (the answer is not the band's,
//     a slanted side with no length, claims, area, a set-up from another problem), Try it (real taps stretch the band, the
//     first peg closes it, gentle hints "That is 3 by 2. Make it 4 by 2.", a colour swatch), the free board with no plan,
//     the picture fits its room beside the slide, new parts pop in (nothing moves with reduced motion).
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8991);
const BASE = `http://127.0.0.1:${PORT}/`;
const LESSON = 'lessons/g3-6-times-table-and-division-facts/index.html';
// in usage order; each batch adds the tools it converts (handoff/tools-frame/STATUS.md)
const TOOLS = ['fractionbar', 'numberline', 'pvchart', 'barmodel', 'tenframe', 'base10',
  'array', 'column', 'partwhole', 'equalgroups', 'multchart',
  'numbertrack', 'areatiles', 'cube', 'shapes2d', 'bundles', 'counters',
  'fractionstrips', 'dotcards', 'hundred', 'decimalgrid', 'countingstick', 'arrowcards',
  'geoboard', 'clock', 'timeline', 'rounding', 'paperfold', 'coins', 'barbuilder', 'convert',
  'doublenumberline', 'objects', 'mixedfrac', 'compare', 'fractionlines', 'gridmap',
  'areamodel', 'sharemat', 'matchline', 'ruler', 'countmat', 'numcards', 'rekenrek', 'zoomline', 'angle', 'fingers', 'storymat', 'patternblocks', 'shapes3d', 'datatable', 'partmat', 'unitmeasure', 'partition',
  // (position is not here: it opens Position scene)
  'jug', 'barchart', 'scale', 'sorter', 'ruletable', 'turns', 'tally', 'patternmaker', 'factorpairs', 'volume', 'dice',
  'functionmachine', 'calendar', 'lineplot', 'timer', 'sortcircles', 'walkedge', 'fracamount', 'rodtrain',
  'ordercards', 'placescene', 'numeralwrite', 'expression', 'roman', 'pour', 'pourfill', 'shapehunt', 'topview', 'actionpattern', 'shapepicture', 'equationbalance', 'linegraph', 'pvslide', 'thermometer', 'symmetry', 'tangram', 'picturegraph'];
// a problem for each tool (Show steps, screenshots)
const PROB = {
  fractionbar: { k: 'fractionbar', den: 4, shaded: '?', answer: 3 }, numberline: { k: 'numberline', from: 0, to: 10, jumps: [[2, 5, '?'], [5, 9, '?']], answer: 9 },
  pvchart: { k: 'pvchart', digits: 245 }, barmodel: { k: 'barmodel', mode: 'partwhole', whole: 10, parts: [6, '?'], answer: 4 }, tenframe: { k: 'tenframe', count: 7 },
  base10: { k: 'base10', a: 27, b: 15, op: '+' }, array: { k: 'array', rows: 3, cols: 7, split: 5 }, column: { k: 'column', a: 347, b: 285, op: '+' },
  partwhole: { k: 'partwhole', whole: '?', parts: [6, 4], answer: 10 }, equalgroups: { k: 'equalgroups', groups: 3, each: 4 }, multchart: { k: 'multchart', row: 6, col: 7 },
  numbertrack: { k: 'numbertrack', from: 10, to: 20, marker: 13, hide: [16], answer: 16 }, areatiles: { k: 'areatiles', cols: 6, rows: 4, answer: 24 },
  bundles: { k: 'bundles', tens: 3, ones: 6, answer: 36 }, counters: { k: 'counters', red: 5, yellow: 3, answer: 8 },
  fractionstrips: { k: 'fractionstrips', dens: [1, 4, 8], shade: { 4: 3 }, line: '3/4', answer: 6 }, dotcards: { k: 'dotcards', n: 5, layout: 'dice', parts: [3, 2], answer: 5 },
  hundred: { k: 'hundred', window: [1, 40], hide: [20], answer: 20 }, decimalgrid: { k: 'decimalgrid', grid: 100, shaded: 75, show: 'hidden', answer: 0.75 },
  countingstick: { k: 'countingstick', step: 11, ask: [2, 4], answer: 44 }, arrowcards: { k: 'arrowcards', n: '?', answer: 67, split: true },
  geoboard: { k: 'geoboard', size: 5, shapes: [[[0, 0], [4, 0], [2, 3]]], show: ['sides'], answer: 3 }, clock: { k: 'clock', time: '8:45', to: '?', answer: '10:10' },
  rounding: { k: 'rounding', n: '6,482', to: 100, answer: '6,500' },
  timeline: { k: 'timeline', start: '3:25', end: '4:10', ticks: 5, answer: '45 minutes' },
  paperfold: { k: 'paperfold', shape: 'strip', parts: 4, shade: 3, answer: '3/4' }, coins: { k: 'coins', coins: [50, 25, 10], answer: 85 },
  barbuilder: { k: 'barbuilder', story: 'Ali has 386 marbles. Sam has 125 fewer marbles than Ali. How many marbles does Sam have?', target: { mode: 'compare', bars: [{ label: 'Ali', value: 386 }, { label: 'Sam', value: '?' }], diff: 125 }, answer: 261 },
  convert: { k: 'convert', pair: 'wk-d', rows: [1, 2, 3], answer: 14 },
  cube: { k: 'cube', towers: [6, 4], answer: 2 }, shapes2d: { k: 'shapes2d', shapes: ['equilateral', 'pentagon', 'hexagon'], show: ['symmetry'], answer: 6 },
  mixedfrac: {"k": "mixedfrac", "whole": 2, "num": 1, "den": 4, "show": "mixed", "answer": "9/4"}, compare: {"k": "compare", "a": 34, "b": 36, "answer": "<"}, fractionlines: {"k": "fractionlines", "dens": [3, 6], "marks": ["2/3", {"at": "4/6", "show": "?"}], "answer": "4/6"}, gridmap: {"k": "gridmap", "coords": true, "size": 6, "start": [2, 4], "route": "3 down", "hide": true}, doublenumberline: {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}, "pairs": [[1, 100], [3, "?"]], "answers": [300]}, objects: {"k": "objects", "items": [{"kind": "apple", "n": 3}, {"kind": "ball", "n": 2, "color": "blue"}], "answer": 5},
  areamodel: {"k": "areamodel", "a": 34, "b": 6, "split": "place", "answer": 204},
  sharemat: {"k": "sharemat", "mode": "share", "total": 12, "groups": 3, "item": "apple", "answer": 4},
  matchline: {"k": "matchline", "a": 5, "b": 3, "kind_a": "apple", "kind_b": "apple", "answer": 2},
  ruler: {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "crayon", "answer": 7},
  countmat: {"k": "countmat", "n": 6, "kind": "apple", "layout": "line", "answer": 6},
  numcards: {"k": "numcards", "from": 3, "to": 9, "hide": [6], "answer": 6},
  rekenrek: {"k": "rekenrek", "beads": 20, "show": 13, "answer": 13},
  zoomline: {"k": "zoomline", "n": 437, "round": 100, "answer": 400},
  angle: {"k": "angle", "deg": 90, "split": 28, "hide": "b", "answer": 62},
  fingers: {"k": "fingers", "n": 7, "hide": true, "answer": 7}, storymat: { k: "storymat", scene: "pond", item: "frog", start: 2, change: 1, action: "join" },
  walkedge: { k: 'walkedge', sides: [7, 5, 5, 3, 12, 8], units: 'cm', show: 'perimeter' },
  fracamount: { k: 'fracamount', total: 200, num: 3, den: 5, answer: 120 },
  rodtrain: { k: 'rodtrain', rods: [2, 4], trains: [[2, 2]] },
  ordercards: { k: 'ordercards', cards: ['wake up', 'school', 'lunch', 'bed'], slots: ['First', 'Then', 'Next', 'Last'] },
  placescene: { k: 'placescene', scene: 'classroom', ask: 'Is the star left of or right of the tree?', hide: true },
  numeralwrite: { k: 'numeralwrite', n: 6, show_amount: true },
  expression: { k: 'expression', expr: '4 + 3 × 5' },
  roman: { k: 'roman', n: 14 },
  pour: { k: 'pour', containers: ['glass', 'glass'], levels: [1, 0], mode: 'pour' },
  pourfill: { k: 'pourfill', container: 'glass', cups: 1, unit: 'cup', answer: 1 },
  shapehunt: { k: 'shapehunt', mode: '3d', shapes: ['sphere', 'cube', 'cone'], objects: ['ball', 'dice', 'party hat'] },
  topview: { k: 'topview', items: [[1, 1, 'table'], [1, 1, 'plate'], [2, 1, 'plate']], cols: 3, rows: 3, view: 'both' },
  actionpattern: { k: 'actionpattern', pattern: 'AB', actions: ['clap', 'stamp'], repeats: 2 },
  shapepicture: { k: 'shapepicture', picture: 'house', mode: 'describe' },
  equationbalance: { k: 'equationbalance', left: '14 − 5', right: '14 + 5', show: 'cubes' },
  linegraph: { k: 'linegraph', xs: [0, 1, 2, 3, 4], ys: [0, 2, 4, 6, 8] },
  pvslide: { k: 'pvslide', n: 28, op: '×', by: 10 },
  sortcircles: { k: 'sortcircles', rules: ['multiple of 2', 'multiple of 3'], items: [2, 3, 4, 6, 8, 9, 10, 12], type: 'venn' },
  patternblocks: {"k": "patternblocks", "outline": "hexagon", "pieces": ["rhombus", "rhombus", "rhombus"], "hideCount": true, "answer": 3},
  shapes3d: {"k": "shapes3d", "shape": "cube", "ask": "faces", "answer": 6},
  datatable: {"k": "datatable", "title": "Favorite fruit", "cols": ["Girls", "Boys"], "rows": ["Apple", "Banana", "Grape"], "data": [[5, 3], [4, "?"], [2, 6]], "answers": [7]},
  partmat: {"k": "partmat", "whole": 10, "parts": [6, "?"], "answer": 4, "hide": "part"},
  unitmeasure: {"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": true, "items": [{"name": "pencil", "len": 7, "color": "red"}, {"name": "crayon", "len": 4, "color": "blue"}], "answer": 3},
  partition: {"k": "partition", "shape": "circle", "parts": 4, "shade": 3, "answer": "3/4"},
  jug: {"k": "jug", "value": "?", "answer": 250, "max": 500, "step": 100, "minor": 2, "unit": "mL"},
  barchart: {"k": "barchart", "cats": ["Cats", "Dogs", "Fish", "Birds"], "vals": [6, "?", 3, 5], "answers": [7], "step": 2, "max": 12, "axis": "Pets", "answer": 7},
  scale: {"k": "scale", "mode": "dial", "value": "?", "answer": 12, "max": 20, "step": 5, "minor": 5, "unit": "kg"},
  sorter: {"k": "sorter", "items": [12, 7, 20, 15, 8, 31], "sort": "even", "answer": 3},
  ruletable: {"k": "ruletable", "rule": "× 4 + 1", "inputs": [1, 2, 3, 10], "outputs": [5, 9, 13, "?"], "answer": 41},
  turns: {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "around": ["door", "window", "board", "clock"], "answer": "window"},
  tally: {"k": "tally", "cats": ["Red", "Blue", "Green"], "counts": [7, 12, 5], "hide": true, "answer": 24},
  patternmaker: {"k": "patternmaker", "pattern": "AAB", "items": "shapes", "repeats": 2, "blanks": 3, "answer": "AAB"},
  factorpairs: {"k": "factorpairs", "n": 12, "answer": 3},
  position: {"k": "position", "obj": "ball", "spot": "under", "hide": true},
  volume: {"k": "volume", "l": 4, "w": 3, "h": "?", "volume": 24, "answer": 2},
  dice: {"k": "dice", "n": 2, "values": [4, 3], "answer": 7},
  functionmachine: {"k": "functionmachine", "input": 6, "rules": ["× 2", "+ 3"], "output": "?", "answer": 15},
  calendar: {"k": "calendar", "month": "March", "start": "Wednesday", "days": 31, "from": 5, "to": 21, "answer": 16},
  lineplot: {"k": "lineplot", "from": 0, "to": 2, "den": 4, "data": ["1/4", "1/2", "1/2", "3/4", "3/4", "3/4", "1", "1 1/4", "1 1/2"], "answer": "3/4"},
  timer: {"k": "timer", "minutes": 5, "left": 2, "answer": 3},
  thermometer: { k: 'thermometer', min: 0, max: 20, step: 2, unit: '°C', value: 14 },
  symmetry: { k: 'symmetry', grid: { cols: 8, rows: 6 }, line: 'v', at: 4, cells: [[1, 1], [2, 1], [3, 2]] },
  tangram: { k: 'tangram', target: 'house', ask: 'moves', pieces: ['square', 'small triangle'], move: ['slide', 'turn'] },
  picturegraph: { k: 'picturegraph', cats: ['Class A', 'Class B', 'Class C'], vals: [30, '?', 40], answers: [50], key: 10, unit: 'riyals' },
};
// TOOLS=key,key tests those tools (a tool being converted); PROB='{"key": {cfg}}' gives their problems
if (process.env.TOOLS) process.env.TOOLS.split(',').forEach(k => { if (!TOOLS.includes(k)) TOOLS.push(k); });
if (process.env.PROB) Object.assign(PROB, JSON.parse(process.env.PROB));
const ONLY = process.env.ONLY ? process.env.ONLY.split(',') : process.env.TOOLS ? process.env.TOOLS.split(',') : null;
const KEYS = TOOLS.filter(k => !ONLY || ONLY.includes(k));
const SHOTS = process.env.SHOTS || null;
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
const ROOT = path.resolve(__dirname, '../../../../..');
let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) passes++; else { fails++; failList.push(m); console.log('  FAIL', m); } };

async function open(b, o = {}) {
  const ctx = await b.newContext({ viewport: { width: o.W || 1366, height: o.H || 768 }, deviceScaleFactor: 1, reducedMotion: o.rm ? 'reduce' : 'no-preference' });
  await ctx.addInitScript(() => {
    try { if (!sessionStorage.getItem('ttInit')) { localStorage.clear(); sessionStorage.setItem('ttInit', '1'); }
      // the tools' own controls are tested here: Try it one step at a time (tryit_*_test.js) is off
      localStorage.setItem('awsajTK:pref:free', '1');
      localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { }
  });
  const p = await ctx.newPage(); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; });   // one press a step; ask_why_test.js checks the questions
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(BASE + LESSON + (o.hash || ''));
  await p.waitForFunction(() => window.AwsajTK && window.AwsajPlayer && window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 30000 });
  await p.waitForTimeout(400);
  return { ctx, p };
}
async function tool(p, k) {
  await p.evaluate(k => window.AwsajAplus.openTool(k), k);
  await p.waitForFunction(k => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs[k] && x.root.isConnected), k, { timeout: 8000 });
  await p.waitForTimeout(600);
  // a tool that opens on the page's problem in Show me (Area tiles on a × problem): these checks are of Try it, the bar
  await p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); const t = c && c.mode === 'show' && c.v.mrow.querySelector('[data-mode="try"]'); if (t) t.click(); }, k);
}
// in the page: the live tool
const C = `(k => window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]))`;
const POPS = '.wy-kp, .wy-bub, .wy-pop.choice, .wy-pop.digits';

// ---------------------------------------------------------------- 1-3: no pop-ups, big targets, the bar at the bottom
async function frame(b) {
  console.log('1-3. No pop-ups, big targets, controls under the picture, the bottom bar');
  for (const [W, H, min] of [[1920, 1080, 60], [1366, 768, 44]]) {
    for (const k of KEYS) {
      const { ctx, p } = await open(b, { W, H });
      await tool(p, k);
      const r = await p.evaluate(async ([k, C, POPS, min]) => {
        const c = eval(C)(k), sleep = ms => new Promise(r => setTimeout(r, ms)), T = window.AwsajTK, out = { pops: [], small: [], sel: 0 };
        const vis = el => { const r = el.getBoundingClientRect(), cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
        const name = b => (b.getAttribute('aria-label') || b.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40);
        const sizes = where => [...c.root.querySelectorAll(where)].filter(vis).forEach(b => { const r = b.getBoundingClientRect(); if (Math.min(r.width, r.height) < min - 0.5) out.small.push(`${name(b)} ${Math.round(r.width)}x${Math.round(r.height)}`); });
        out.sel = c.root.querySelectorAll('select').length;
        sizes('.wy-bar button, .wy-top button, .wy-head button');
        // where things are
        const pic = c.v.pic.getBoundingClientRect(), bar = c.v.bar.getBoundingClientRect(), top = c.v.vals.parentNode.getBoundingClientRect(), root = c.root.getBoundingClientRect();
        // the controls under the picture and the bar at the bottom; or (Tim, 4 Dec, layout C) both in the column beside it
        out.side = c.root.classList.contains('wy-side');
        out.barBelow = out.side ? bar.right <= pic.left + 1 : bar.top >= pic.bottom - 1 && bar.bottom >= root.bottom - 2;
        out.ctlBelow = !c.v.vals.textContent.trim() || (out.side ? top.right <= pic.left + 1 : top.top >= pic.bottom - 1);
        const bt = [...c.v.bar.querySelectorAll('button[data-t]')].map(x => x.dataset.t);
        out.bar = bt; out.fbVis = vis(c.v.bar.querySelector('[data-t="fb"]'));
        // the gear's panel: big targets, Undo / pen / A− / A+ there
        c.v.bar.querySelector('[data-t="gear"]').click(); await sleep(150);
        out.gear = [...c.v.gear.querySelectorAll('button[data-t]')].map(x => x.dataset.t);
        sizes('.wy-gear button');
        out.gearSel = c.v.gear.querySelectorAll('select').length;
        // press every button in the gear (not the pen, help or close), one at a time: no pop-up
        const press = async (sel, skip) => {
          const n = c.root.querySelectorAll(sel).length;
          for (let i = 0; i < Math.min(n, 30); i++) {
            const bs = [...c.root.querySelectorAll(sel)].filter(x => vis(x) && !x.disabled && !skip(x)); const bb = bs[i]; if (!bb) break;
            const nm = name(bb); bb.click(); await sleep(70);
            if (document.querySelector(POPS)) out.pops.push(nm);
            T.closePops();
            if (sel.includes('gear') && c.v.gear.hidden) { c.v.bar.querySelector('[data-t="gear"]').click(); await sleep(60); }
          }
        };
        await press('.wy-gear button', x => ['ink', 'help', 'gear', 'zi', 'zo'].includes(x.dataset.t));
        if (!c.v.gear.hidden) { c.v.bar.querySelector('[data-t="gear"]').click(); await sleep(80); }
        await press('.wy-top button, .wy-head button', () => false);
        await press('.wy-bar button', x => ['fb', 'gear', 'reset'].includes(x.dataset.t));
        // taps on the picture's parts
        const ps = [...c.v.box.querySelectorAll(c.def.parts || '[data-x]')];
        for (let i = 0; i < Math.min(10, ps.length); i++) {
          const el = [...c.v.box.querySelectorAll(c.def.parts || '[data-x]')][(i * 5) % Math.max(1, ps.length)]; if (!el || !c.def.tap) break;
          try { c.def.tap(c, el, el.getBoundingClientRect()); } catch (e) { out.pops.push('tap error ' + e); }
          await sleep(60); if (document.querySelector(POPS)) out.pops.push('tap on ' + (el.getAttribute('aria-label') || 'a part'));
          T.closePops();
        }
        return out;
      }, [k, C, POPS, min]);
      const tag = `${k} ${W}`;
      ok(!r.sel && !r.gearSel, `${tag}: no select elements`);
      ok(!r.pops.length, `${tag}: no pop-up menus or keypads (${r.pops.slice(0, 6).join('; ')})`);
      ok(!r.small.length, `${tag}: every target at least ${min} px (${r.small.slice(0, 6).join('; ')})`);
      ok(r.barBelow, `${tag}: the bottom bar is under the picture, at the bottom of the tool (or in the column beside it: ${r.side})`);
      ok(r.ctlBelow, `${tag}: the tool's own controls are under the picture (or in the column beside it)`);
      ok(['load', 'eye', 'steps', 'reset', 'fb', 'gear'].every(x => r.bar.includes(x)), `${tag}: the bar has Load this problem, Show answer, Show steps, Start again, Feedback, the gear (${r.bar.join(' ')})`);
      ok(r.fbVis, `${tag}: Feedback is visible in the bar`);
      ok(!['undo', 'ink', 'zi', 'zo'].some(x => r.bar.includes(x)) && ['undo', 'ink', 'zi', 'zo'].every(x => r.gear.includes(x)), `${tag}: Undo, pen, A− / A+ are behind the gear (${r.gear.join(' ')})`);
      ok(!p.errs.length, `${tag}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
      await ctx.close();
    }
  }
}

// ---------------------------------------------------------------- 4-5: Load this problem, Start again
function samples() {
  const csv = fs.readFileSync(path.join(ROOT, 'handoff/tools-audit/sample_210.csv'), 'utf8');
  const rows = []; let f = [], cur = '', q = false, row = [];
  for (let i = 0; i < csv.length; i++) {
    const ch = csv[i];
    if (q) { if (ch === '"' && csv[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch; continue; }
    if (ch === '"') q = true; else if (ch === ',') { row.push(cur); cur = ''; } else if (ch === '\n') { row.push(cur); rows.push(row); row = []; cur = ''; } else if (ch !== '\r') cur += ch;
  }
  if (cur || row.length) { row.push(cur); rows.push(row); }
  const head = rows.shift(); f = head;
  return rows.map(r => Object.fromEntries(f.map((h, i) => [h, r[i]]))).map(r => { try { r.cfg = JSON.parse(r.star1_config); } catch (e) { r.cfg = null; } return r; })
    .filter(r => r.cfg && KEYS.includes(r.cfg.k));
}
// number tokens: "6,175" -> "6175", "1/2", "0.5"
const toks = t => (String(t == null ? '' : t).match(/\d+\/\d+|\d[\d,]*(?:\.\d+)?|\.\d+/g) || []).map(x => x.replace(/,/g, '')).map(x => /\//.test(x) ? x : String(+x));
const ANSK = ['answer', 'answers', 'label', 'k', 'why', 'covers', 'steps'];
function cfgToks(c, out = []) {
  if (c == null) return out;
  if (Array.isArray(c)) { c.forEach(x => cfgToks(x, out)); return out; }
  if (typeof c === 'object') { Object.keys(c).forEach(x => { if (!ANSK.includes(x)) cfgToks(c[x], out); }); return out; }
  out.push(...toks(c)); return out;
}
// the config's answers, at any depth (a mark's or a model's own answer too)
function ansToks(c, a = []) {
  if (Array.isArray(c)) c.forEach(x => ansToks(x, a));
  else if (c && typeof c === 'object') Object.keys(c).forEach(x => { if (x === 'answer' || x === 'answers') a.push(...toks([].concat(c[x]).join(' '))); else ansToks(c[x], a); });
  return a;
}

async function load(b) {
  console.log('4-5. Load this problem (sample problems), Start again');
  const S = samples(); const { ctx, p } = await open(b);
  // the setting stays off: opening a tool never loads the problem
  const setOff = await p.evaluate(() => { try { return localStorage.getItem('awsajPlayer:loadProblem'); } catch (e) { return 'err'; } });
  ok(setOff == null || setOff === '0' || setOff === 'false', `"Open tools with this problem's numbers" stays off (${setOff})`);
  const extra = [{ lesson: 'two models', problem_key: 'x', question: '1/2 = ?/10. Shade the tenths bar to show 1 half.', cfg: { k: 'fractionbar', models: [{ den: 2, shaded: 1, name: '1/2' }, { den: 10, shaded: '?', answer: 5 }], align: 'stack' }, two: true }];
  for (const r of extra.concat(S)) {
    const k = r.cfg.k; await tool(p, k);
    // the numbers the problem gives: in its text and in its config (not the config's answer). A number line's jump sizes
    // are its steps (Show steps, Next jump), so they are not on the line at Load (its first jump's start is)
    const cA = ansToks(r.cfg), jl = k === 'numberline' ? (r.cfg.jumps || []).map(j => toks(j[2])).flat() : [];
    const cT = cfgToks(k === 'numberline' ? Object.assign({}, r.cfg, { jumps: (r.cfg.jumps || []).map(j => j.slice(0, 2)) }) : r.cfg);
    const qn = toks(/^[★\s]*1\. /.test(r.question) ? r.question.replace(/(^|\s)\d\. (?=[A-Z])/g, ' ') : r.question);   // the numbers of a list (1. Find ... 2. Find ...) are not given numbers
    const giv = [...new Set(cT.filter(t => qn.includes(t) && !cA.includes(t)))], ans = cA.filter(t => !giv.includes(t)); void jl;
    const out = await p.evaluate(async ([k, C, cfg, giv, ans]) => {
      const c = eval(C)(k), sleep = ms => new Promise(r => setTimeout(r, ms));
      const pk = (window.AwsajPlayer.currentProblem && (window.AwsajPlayer.currentProblem() || {}).key) || 'none';
      window.LESSON = window.LESSON || {}; window.LESSON.best = window.LESSON.best || {};
      window.LESSON.best[pk] = { gives: giv, answer: ans, tools: [cfg] };
      const opened = c.def.shows ? c.def.shows(c).join(' | ') : '';
      c._canLoad = null; c.v.bar.querySelector('[data-t="load"]').click(); await sleep(150);
      const sh = () => (c.def.shows ? c.def.shows(c) : []).map(String);
      const loaded = sh(), loadedState = JSON.stringify(Object.assign({}, c.s, { ink: undefined }));
      // moves: a + stepper, a tap on a part, then Start again
      const plus = c.root.querySelector('.wy-top [data-cd="1"]:not([disabled]), .wy-head [data-d="1"]'); if (plus) { plus.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, button: 0 })); window.dispatchEvent(new PointerEvent('pointerup')); plus.click(); }
      const part = c.v.box.querySelector(c.def.parts || '[data-x]'); if (part && c.def.tap) { try { c.def.tap(c, part, part.getBoundingClientRect()); } catch (e) { } window.AwsajTK.closePops(); }
      await sleep(80);
      const moved = JSON.stringify(Object.assign({}, c.s, { ink: undefined })) !== loadedState;
      c.v.bar.querySelector('[data-t="reset"]').click(); await sleep(120);
      const back = JSON.stringify(Object.assign({}, c.s, { ink: undefined })) === loadedState;
      const eye = c.v.bar.querySelector('[data-t="eye"]'); let shownAns = null;
      if (eye && !eye.hidden) { eye.click(); await sleep(120); shownAns = sh(); c.v.bar.querySelector('[data-t="reset"]').click(); await sleep(60); }
      return { opened, loaded, moved, back, shownAns, bars: Array.isArray(c.s.m) ? c.s.m.map(m => m.d) : null, hasShows: !!c.def.shows };
    }, [k, C, r.cfg, giv, ans]);
    const tag = `${k} ${r.lesson} ${r.problem_key}`;
    // a fraction on show shows its numerator and denominator too (1/2 shows 1 and 2)
    const has = (list, t) => list.some(x => toks(x).includes(t) || x === t || toks(x).some(y => /\//.test(y) && y.split('/').includes(t)));
    ok(out.hasShows, `${tag}: the tool says what its model shows (def.shows)`);
    const miss = giv.filter(t => !has(out.loaded, t));
    ok(!miss.length, `${tag}: Load puts every given number on the tool (missing ${miss.join(', ')}; shows ${out.loaded.join(' | ').slice(0, 120)})`);
    const leak = ans.filter(t => has(out.loaded, t));
    ok(!leak.length, `${tag}: the answer is hidden after Load (${leak.join(', ')} shows)`);
    if (ans.length && out.shownAns) { const no = ans.filter(t => !has(out.shownAns, t)); ok(!no.length, `${tag}: Show answer shows the answer (${no.join(', ')} missing; ${out.shownAns.join(' | ').slice(0, 120)})`); }
    if (out.moved) ok(out.back, `${tag}: Start again after moves brings back the problem as loaded`);
    if (r.two) ok(out.bars && out.bars.join(',') === '2,10', `two models: the ½ bar above the tenths bar (${out.bars})`);
  }
  ok(!p.errs.length, `load: no console errors (${p.errs.join(' | ').slice(0, 300)})`);
  await ctx.close();
}

// ---------------------------------------------------------------- 6: Show steps
async function steps(b) {
  console.log('6. Show steps (one a tap, then a loop with Pause / Play; reduced motion: no loop)');
  const probs = PROB;
  for (const rm of [false, true]) {
    // one tool; a page that closes under the run (a busy machine) is tried once more before it counts as a failure
    const one = async k => {
      const { ctx, p } = await open(b, { rm }); await tool(p, k);
      const r = await p.evaluate(async ([k, C, cfg]) => {
        const c = eval(C)(k), sleep = ms => new Promise(r => setTimeout(r, ms)), out = {};
        const pk = (window.AwsajPlayer.currentProblem && (window.AwsajPlayer.currentProblem() || {}).key) || 'none';
        window.LESSON.best = window.LESSON.best || {}; window.LESSON.best[pk] = { tools: [cfg] }; c._canLoad = null;
        c.v.bar.querySelector('[data-t="load"]').click(); await sleep(120);
        // a tool with a Show me demo for this problem (M18, Tim 11 Dec): the Show me | Try it switch, a step card a tap,
        // the last step the answer
        if (c.dplan) {
          const sw = c.v.mrow.querySelector('[data-mode="show"]'); out.demo = { sw: !!sw };
          if (sw) { sw.click(); await sleep(80); }
          const card = () => c.v.dm.querySelector('.dm-t'); out.demo.words = card() ? card().textContent.trim() : '';
          out.demo.n = c.stp ? c.stp.list.length : 0;
          for (let i = 1; i < out.demo.n; i++) { const nx = c.v.dm.querySelector('[data-dm="next"]'); if (nx) nx.click(); await sleep(40); }
          out.demo.all = !!c.s.all; out.demo.allBtn = !!c.v.dm.querySelector('[data-dm="all"]');
          c.v.mrow.querySelector('[data-mode="try"]').click(); await sleep(40); out.demo.tryOk = c.mode === 'try' && !c.v.bar.hidden;
          return out;
        }
        const st = () => c.v.bar.querySelector('[data-t="steps"]');
        out.nod = !!(c.def.demo && c.loaded && !c.dplan);
        out.stepsVis = st() && !st().hidden;
        if (!out.stepsVis) return out;
        st().click(); await sleep(80);
        out.words = c.v.say.hidden ? '' : c.v.say.textContent.trim();
        out.hi = c.v.box.querySelectorAll('.wy-shi').length;     // the part this step is about, lit (Tim, 4 Dec)
        out.n = c.stp ? c.stp.list.length : 0;
        for (let i = 1; i < out.n; i++) { st().click(); await sleep(50); }
        out.all = !!c.s.all;
        const play = c.v.bar.querySelector('[data-t="play"]'); out.play = !!play && !play.hidden && getComputedStyle(play).display !== 'none';
        // Play steps (Tim, 12 Dec): the steps play when the button is pressed, never by themselves
        out.selfPlay = !!(c.stp && c.stp.play);
        if (out.play && !out.selfPlay) { play.click(); await sleep(60); }
        out.playing = !!(c.stp && c.stp.play);
        const i0 = c.stp ? c.stp.i : -1; out.moved = false; for (let t = 0; t < 22; t++) { await sleep(200); if (c.stp && c.stp.i !== i0) out.moved = true; }
        c.v.bar.querySelector('[data-t="reset"]').click(); await sleep(60);
        out.stopped = !c.stp; return out;
      }, [k, C, probs[k]]);
      const tag = `${k}${rm ? ' (reduced motion)' : ''}`;
      if (r.demo) {
        const d = r.demo;
        ok(d.sw && !!d.words, `${tag}: Show me shows a step card with words ("${d.words}")`);
        ok(d.n >= 2 && d.n <= 6 && d.all && d.allBtn, `${tag}: Show me runs ${d.n} steps (2 to 6), the last is the answer, then All steps`);
        ok(d.tryOk, `${tag}: Try it brings back the tool's bar`);
        ok(!p.errs.length, `${tag}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
        await ctx.close(); return;
      }
      // a Show me tool with no plan for this problem hides Show answer / Show steps (tool audit round 2, 12 Dec):
      // the old generic steps showed wrong math there
      if (r.nod) { ok(!r.stepsVis, `${tag}: no Show steps when the Show me tool has no plan for this problem`); await ctx.close(); return; }
      ok(r.stepsVis, `${tag}: Show steps is in the bar once a problem with an answer is loaded`);
      if (!r.stepsVis) { await ctx.close(); return; }
      ok(!!r.words, `${tag}: a step shows big words under the picture ("${r.words}")`);
      if (!rm) ok(r.hi > 0, `${tag}: the first step lights the part it is about (${r.hi} lit)`);
      ok(r.all, `${tag}: the last step is the answer (${r.n} steps)`);
      if (!rm) { ok(r.play && !r.selfPlay && r.playing && r.moved, `${tag}: Play steps plays the steps (and they never start by themselves) (button ${r.play}, by itself ${r.selfPlay}, playing ${r.playing}, moved ${r.moved})`); }
      else ok(!r.play && !r.playing && !r.moved, `${tag}: nothing plays by itself (button ${r.play}, playing ${r.playing}, moved ${r.moved})`);
      ok(r.stopped, `${tag}: Start again stops the steps`);
      ok(!p.errs.length, `${tag}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
      await ctx.close();
    };
    for (const k of KEYS) { try { await one(k); } catch (e) { try { await one(k); } catch (e2) { ok(false, `${k}: Show steps ran (${String(e2).slice(0, 100)})`); } } }
  }
}

// ---------------------------------------------------------------- 8: Clear
async function clearBtn(b) {
  console.log('8. Clear on the bottom bar, and it works');
  for (const k of KEYS) {
    const { ctx, p } = await open(b); await tool(p, k);
    const r = await p.evaluate(async ([k, C, cfg]) => {
      const c = eval(C)(k), sleep = ms => new Promise(r => setTimeout(r, ms)), out = {};
      const pk = (window.AwsajPlayer.currentProblem && (window.AwsajPlayer.currentProblem() || {}).key) || 'none';
      if (cfg) { window.LESSON.best = window.LESSON.best || {}; window.LESSON.best[pk] = { tools: [cfg] }; c._canLoad = null; const L = c.v.bar.querySelector('[data-t="load"]'); if (L && !L.disabled) { L.click(); await sleep(150); } }
      const vis = e => !!e && !e.hidden && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 0;
      const btns = [...c.v.bar.querySelectorAll('[data-t="clear"], [data-t="reset"]')].filter(vis);
      const cl = btns.find(e => /^Clear/.test(e.getAttribute('aria-label') || ''));
      out.bar = !!cl; out.gear = [...c.v.gear.querySelectorAll('button')].some(e => /^Clear$/i.test((e.textContent || '').trim()));
      if (!cl) return out;
      const start = JSON.stringify(Object.assign({}, c.s, { ink: undefined }));
      // moves: taps on the picture's parts and the first − / + under it, and a pen line
      const ps = [...c.v.box.querySelectorAll(c.def.parts || '[data-x]')];
      for (let i = 0; i < Math.min(4, ps.length); i++) { try { c.def.tap && c.def.tap(c, ps[(i * 5) % ps.length], ps[(i * 5) % ps.length].getBoundingClientRect()); } catch (e) { } await sleep(40); }
      const plus = c.v.vals.querySelector('[data-cd="1"]'); if (plus && !plus.disabled) { plus.click(); await sleep(60); }
      c.s.ink.push({ t: 'pen', c: 'ink', d: [[10, 10], [60, 60]] }); c.draw(); await sleep(40);
      out.moved = JSON.stringify(Object.assign({}, c.s, { ink: undefined })) !== start;
      // the bar is painted again after the moves: find the button again
      const cl2 = [...c.v.bar.querySelectorAll('[data-t="clear"], [data-t="reset"]')].filter(vis).find(e => /^Clear/.test(e.getAttribute('aria-label') || ''));
      cl2.click(); await sleep(250);
      out.ink = c.s.ink.length;
      out.back = JSON.stringify(Object.assign({}, c.s, { ink: undefined })) === start;
      out.own = cl2.dataset.t === 'clear';
      return out;
    }, [k, C, PROB[k]]);
    ok(r.bar, `${k}: a Clear button on the bottom bar`);
    ok(!r.gear, `${k}: Clear is not behind the gear`);
    if (r.bar) {
      ok(r.ink === 0, `${k}: Clear wipes the drawing (${r.ink} lines left)`);
      if (!r.own) ok(r.back, `${k}: Clear (the same as Start again here) brings back the start (moved ${r.moved})`);
    }
    ok(!p.errs.length, `${k}: Clear: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
    await ctx.close();
  }
}

// ---------------------------------------------------------------- 9: Bundles Show me plans (tools audit 18 Dec, mockup
// 11-bundles-rebuild): the set-up is only { tens, ones }, so the plan reads the problem's words. An exchange each way
// (tie 10 ones into a ten, untie a ten), 10 more, a count with the number hidden until the last step, a compare, and no
// plan when the plan would not land on the problem's answer.
async function bundlesDemo(b) {
  if (!KEYS.includes('bundles')) return;
  console.log('9. Bundles Show me plans (problem words, exchanges)');
  const { ctx, p } = await open(b); await tool(p, 'bundles');
  // [text, answers, set-up, want: { n steps, last words, eq answer, a tie / an untie step } or null]
  const CASES = [
    ['63 + 29 =', [92], { tens: 9, ones: 2 }, { n: 5, last: '63 + 29 = 92.', ans: '92', tie: true }],
    ['63 − 27 =', [36], { tens: 6, ones: 3 }, { n: 5, last: '63 − 27 = 36.', ans: '36', untie: true }],
    ['34 + 25 =', [], { tens: 3, ones: 4 }, { n: 4, last: '34 + 25 = 59.', ans: '59' }],
    ['43 + 10 =', [53], { tens: 4, ones: 3 }, { n: 3, last: '43 + 10 = 53.', ans: '53' }],
    ['2 tens 6 ones =', [26], { tens: 2, ones: 6 }, { n: 3, last: '2 tens and 6 ones is 26.', ans: '26' }],
    ['Circle the greater number. 47 74', [74], { tens: 4, ones: 7 }, { n: 3, last: '74 is greater.', ans: '&lt;' }],
    ['35 + 21 =', [99], { tens: 3, ones: 5 }, null],
    ['Count in 10s: 20, , 40', [30], { tens: 4, ones: 0 }, null],
  ];
  for (const [text, ans, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.bundles, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init(Object.assign({ k: 'bundles' }, cfg), {}); S0.rev = {}; S0.col = { h: [], t: [], o: [] };
      const plan = d.demo({ start: JSON.stringify(S0) }, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => st.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,])/g, '$1').trim());
      return { plan: true, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true),
        tie: pics.some(D => D && D.ring && D.arrow === 'tie' && D.T.some(x => x.s === 'new')), untie: pics.some(D => D && D.arrow === 'untie' && D.T.some(x => x.s === 'ghost') && D.O.filter(x => x.s === 'new').length === 10),
        anim: plan.steps.slice(1).every(st => typeof st.anim === 'function') };
    }, [text, ans, cfg]);
    if (!want) { ok(!r.plan, `bundles "${text}" (${ans}): no Show me plan`); continue; }
    ok(r.plan, `bundles "${text}": Show me has a plan`); if (!r.plan) continue;
    ok(r.n === want.n, `bundles "${text}": ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 200)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `bundles "${text}": the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(!/eq-a/.test(r.eq0) && r.eq1.includes(`<span class="eq-a">${want.ans}</span>`), `bundles "${text}": the answer box is empty, then ${want.ans} in blue`);
    if (want.tie) ok(r.tie, `bundles "${text}": a step rings 10 ones and ties them into a new ten`);
    if (want.untie) ok(r.untie, `bundles "${text}": a step unties a ten into 10 ones`);
    ok(r.anim, `bundles "${text}": each step after the first moves the picture from the step before`);
  }
  ok(!p.errs.length, `bundles plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

// ---------------------------------------------------------------- 10: Cube towers Show me plans and Try it (tools audit
// 18 Dec, mockup 13-cube-rebuild): the set-up is only the towers, so the plan reads the problem's words. A compare (the
// bottoms level, a dashed line across, the extra cubes ringed), 1 more (a cube drops on top), 1 less (a cube lifts off), odd
// or even (pairs, 1 left over), a ten and more (count on 11 … 16), how many more on a block diagram, make a ten, and no plan
// where the cubes do not fit (position, a sum that does not land on the answer, a block diagram's names). Try it: a dashed
// box over each tower (tap: +1 cube), the counts "?" until tapped, no Difference / Total readings and no "new" label.
async function cubeDemo(b) {
  if (!KEYS.includes('cube')) return;
  console.log('10. Cube towers Show me plans (problem words) and Try it');
  const { ctx, p } = await open(b); await tool(p, 'cube');
  // [text, answers, towers, want: { n steps, last words, eq answer, pic: what the last picture has } or null]
  const CASES = [
    ['Tiny says: “The balloon is heavier. It is bigger.” Circle True or False. 2 cubesA5 cubesB True False', [2], [2, 5], { n: 3, last: 'The red tower has 3 more cubes.', ans: '3', pic: 'ring3' }],
    ['Circle the taller tower.', [], [5, 8], { n: 3, last: 'So 8 is taller.', ans: '8', pic: 'ring3' }],
    ['There are 6 cubes. Add 1 more cube. How many now? 1 more than 6 is .', [7], [6, 7], { n: 3, last: '6 and 1 more is 7. 7 is the next number.', ans: '7', pic: 'drop' }],
    ['Take 1 cube away. How many now? 1 less than 7 is .', [6], [7], { n: 3, last: '6 are left.', ans: '6', pic: 'off' }],
    ['Is 17 odd or even?', [], [9, 8], { n: 3, last: '8 pairs, 1 left over. 17 is odd.', ans: 'odd', pic: 'pairs' }],
    ['Count the cubes. Circle the number. 16 6 10', [], [10, 6], { n: 3, last: '10 and 6 more is 16.', ans: '16', pic: 'count16' }],
    ['Find how many more like yellow than red. yellow orange red blue', [11, 5, 6], [11, 9, 5, 9], { n: 3, last: 'The blue tower has 6 more cubes.', ans: '6', pic: 'ring6' }],
    ['Tiny says 6 + 7 = 12. Circle True or False. 6 + 7 =', [13], [6, 7], { n: 3, last: '6 + 7 = 13.', ans: '13', pic: 'ten' }],
    ['The cup is the book. Circle the word. above below', [], [3], null],
    ['8 + 5 =', [99], [8, 5], null],
    ['Find how many children chose a dog. cat dog fish bird', [8], [6, 8, 2, 5], null],
    ['Show the same tower.', [], [3], null],
  ];
  for (const [text, ans, towers, want] of CASES) {
    const r = await p.evaluate(([text, ans, towers]) => {
      const TK = window.AwsajTK, d = TK.defs.cube, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init({ k: 'cube', towers }, {}); S0.col = {};
      const plan = d.demo({ start: JSON.stringify(S0) }, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => st.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,])/g, '$1').trim());
      const L = pics[pics.length - 1] || { T: [] }, cubes = L.T.flatMap(t => t.cs), lab = cubes.map(c => c.l).filter(Boolean);
      const pic = {
        ring3: !!(L.ring && L.ring.ids.length === 3 && L.ring.c === 'g' && L.line && L.more && /3 more/.test(L.more.t)),
        ring6: !!(L.ring && L.ring.ids.length === 6 && L.line && L.T.filter(t => t.dim).length === 2),
        drop: !!(cubes.some(c => c.s === 'new' && pics.some(D => D && D.from && D.from[c.id] === '@above')) && lab.join(',') === '1,2,3,4,5,6,7' && L.plus),
        off: cubes.filter(c => c.s === 'off').length === 1 && cubes.length === 7 && !!L.plus,
        pairs: !!L.pairs && cubes.length === 17 && cubes.filter(c => c.s === 'left').length === 1 && !!L.ring && /8 pairs and 1 left over/.test((L.note || {}).t || ''),
        count16: L.T.length === 2 && L.T[0].cs.length === 10 && lab.join(',') === '11,12,13,14,15,16' && !!L.T[0].t,
        ten: L.T.length === 2 && L.T[0].cs.length === 10 && L.T[1].cs.length === 3 && lab.join(',') === '11,12,13',
      };
      return { plan: true, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true), pic,
        anim: plan.steps.slice(1).every(st => typeof st.anim === 'function') };
    }, [text, ans, towers]);
    const tag = `cube "${text.slice(0, 50)}"`;
    if (!want) { ok(!r.plan, `${tag} (${ans}): no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 200)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(!/eq-a/.test(r.eq0) && r.eq1.includes(`<span class="eq-a">${want.ans}</span>`), `${tag}: the answer box is empty, then ${want.ans} in blue`);
    ok(r.pic[want.pic], `${tag}: the last picture shows it (${want.pic})`);
    ok(r.anim, `${tag}: each step after the first moves the picture from the step before`);
  }
  // Try it on the live tool: a dashed box over each tower adds a cube, the counts are "?" until tapped, no readings, no "new"
  const t = await p.evaluate(async ([C]) => {
    const c = eval(C)('cube'), sleep = ms => new Promise(r => setTimeout(r, ms)), out = {};
    c.s.tw = [[{ id: 0, b: 0 }, { id: 1, b: 0 }], [{ id: 2, b: 1 }, { id: 3, b: 1 }, { id: 4, b: 1 }]]; c.s.nid = 5; c.s.rev = {}; c.draw(); await sleep(60);
    out.adds = c.v.box.querySelectorAll('[data-add]').length;
    out.q = [...c.v.box.querySelectorAll('[data-tower] text')].map(x => x.textContent);
    out.reads = c.def.read(c).length; out.newLab = /\bnew\b/.test(c.v.box.textContent);
    const a = c.v.box.querySelector('[data-add="0"]'); c.def.tap(c, a, a.getBoundingClientRect()); await sleep(60);
    out.h0 = c.s.tw[0].length;
    const q0 = c.v.box.querySelector('[data-tower="0"]'); c.def.tap(c, q0, q0.getBoundingClientRect()); await sleep(60);
    out.q0 = c.v.box.querySelector('[data-tower="0"] text').textContent;
    return out;
  }, [C]);
  ok(t.adds === 2, `cube Try it: a dashed box over each tower (${t.adds})`);
  ok(t.q.join(',') === '?,?', `cube Try it: the counts are "?" until tapped (${t.q.join(',')})`);
  ok(t.reads === 0 && !t.newLab, `cube Try it: no Difference / Total readings (${t.reads}) and no "new" place`);
  ok(t.h0 === 3, `cube Try it: a tap on the dashed box puts 1 more cube on the tower (${t.h0})`);
  ok(t.q0 === '3', `cube Try it: a tap on a "?" shows the count (${t.q0})`);
  ok(!p.errs.length, `cube plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

// ---------------------------------------------------------------- 11: Counting stick Show me plans and Try it (tools audit
// 18 Dec, mockup 17-countingstick-rebuild): the set-up is only { step, from, ask }, so the plan reads the problem's words. A
// times fact from a known fact (6 × 9: 10 jumps to 60, one 6 back in red), 4 hands of 5 (a stick of 4 sections), a count
// back from 25 (from the high end, red jumps), a count in 10s (the sequence's numbers shown, the blank a "?"), a divide, and
// no plan where the stick does not fit (a sum that is not the set-up's, an answer the plan does not land on, a box with 3
// questions). The answer is a "?" (and the equation's box empty) until the last step. Try it: Jumps and Count in behind the
// gear, a tap on the stick = one more jump, where it lands a "?" until tapped; with a plan, the plan's stick (a count back
// jumps back from 25).
async function stickDemo(b) {
  if (!KEYS.includes('countingstick')) return;
  console.log('11. Counting stick Show me plans (problem words) and Try it');
  const { ctx, p } = await open(b); await tool(p, 'countingstick');
  // [text, answers, set-up, want: { n steps, last words, eq answer, N sections, hops "a>b c" of the last picture, the
  // answer's mark } or null]
  const CASES = [
    ['6 × 9 =', [54], { step: 6 }, { n: 3, last: '60 take away 6 is 54. So 6 × 9 = 54.', ans: '54', N: 10, hops: '10>9r', at: 9, b: 10 }],
    ['7 × 9 =', [63], { step: 9, ask: [7] }, { n: 3, last: '70 take away 7 is 63.', ans: '63', N: 10, hops: '10>9r', at: 9, b: 10 }],
    ['How many fingers on 4 hands?', [20], { step: 5, ask: [4] }, { n: 5, last: '5, 10, 15, 20. 4 hands is 20 fingers.', ans: '20', N: 4, hops: '0>1b 1>2b 2>3b 3>4b', at: 4 }],
    ['Count back from 25. 202122232425', [25, 24, 23, 22, 21, 20], { step: 1, from: 20, ask: [1, 2, 3, 4] }, { n: 3, last: 'Before 21 comes 20.', ans: '20', N: 5, hops: '5>4r 4>3r 3>2r 2>1r 1>0r', at: 0, b: 5 }],
    ['Count in 10s: 10, 20, 30,', [40], { step: 10, ask: [4], answer: 40 }, { n: 3, last: 'The missing number is 40.', ans: '40', N: 4, hops: '0>1b 1>2b 2>3b 3>4b', at: 4 }],
    ['Count in 100s: 700, 800,', [900], { step: 100, ask: [9], answer: 900 }, { n: 3, last: 'The missing number is 900.', ans: '900', N: 2, at: 2 }],
    ['72 ÷ 8 =', [9], { step: 8 }, { n: 6, last: '9 jumps of 8 make 72. So 72 ÷ 8 = 9.', ans: '9', N: 9 }],
    ['8 × 2 =', [], { step: 11, ask: [2, 4], answer: 44 }, null],
    ['6 × 9 =', [99], { step: 6 }, null],
    ['Complete. × 3 = 27 18 ÷ 3 = 3 × = 30', [9, 6, 10], { step: 3, ask: [2, 3] }, null],
    ['Circle the multiples of 5. 122540537085', [25, 40, 70, 85], { step: 5, ask: [5, 8] }, null],
  ];
  for (const [text, ans, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.countingstick, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init(Object.assign({ k: 'countingstick' }, cfg), {}); S0.col = {}; S0.ink = [];
      const plan = d.demo({ start: JSON.stringify(S0) }, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => st.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,])/g, '$1').trim());
      const F = pics[0], L = pics[pics.length - 1];
      return { plan: true, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true), N: L.N, hops: L.H.map(h => `${h.a}>${h.b}${h.c}`).join(' '),
        L: L.L, F: F.L, q0: F.L.filter(x => x === 'q').length, a0: F.L.filter(x => x === 'a').length, anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), stick: !!plan.stick };
    }, [text, ans, cfg]);
    const tag = `countingstick "${text.slice(0, 40)}"`;
    if (!want) { ok(!r.plan, `${tag} (${ans}): no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 220)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(!/eq-a/.test(r.eq0) && r.eq1.includes(`<span class="eq-a">${want.ans}</span>`), `${tag}: the answer box is empty, then ${want.ans} in blue`);
    ok(r.N === want.N, `${tag}: the stick is as long as the problem needs (${want.N} sections; ${r.N})`);
    if (want.hops) ok(r.hops === want.hops, `${tag}: the jumps of the last picture are ${want.hops} (${r.hops})`);
    if (want.at != null) ok(r.F[want.at] === 'q' && r.L[want.at] === 'a' && r.a0 === 0, `${tag}: the answer's mark is a "?" until the end, then blue (${r.F[want.at]} → ${r.L[want.at]})`);
    if (want.b != null) ok(r.L[want.b] === 'b', `${tag}: the known number (the start of the count back, the known fact) is blue (${r.L[want.b]})`);
    ok(r.anim && r.stick, `${tag}: each step after the first moves the picture from the step before; Try it gets the plan's stick`);
  }
  // Try it on the live tool: Jumps and Count in behind the gear, the stick fills the width, a tap on the stick jumps one more
  // and where it lands is a "?" until tapped; with the count back plan, the plan's stick (20 to 25) and the jumps go back
  const t = await p.evaluate(async ([C]) => {
    const c = eval(C)('countingstick'), d = c.def, TK = window.AwsajTK, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {};
    if (c.mode === 'show') { const tb = c.v.mrow.querySelector('[data-mode="try"]'); if (tb) tb.click(); await sleep(60); }
    const S = d.init({ k: 'countingstick', step: 7, hide: true }, {}); S.col = c.s.col || {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.s.rev = {}; c.draw(); await sleep(60);
    out.gear = d.controls(c).filter(x => x.k === 'j' || x.k === 'st').map(x => !!x.opt).join(',');
    const vb = c.svg().viewBox.baseVal, sec = [...c.v.box.querySelectorAll('.cs-sec')].map(r => r.getBBox()), x0 = Math.min(...sec.map(r => r.x)), x1 = Math.max(...sec.map(r => r.x + r.width));
    out.fill = (x1 - x0) / vb.width;
    const tapSec = async i => { const el = c.v.box.querySelector(`.cs-sec[data-sec="${i}"]`); d.tap(c, el, el.getBoundingClientRect()); await sleep(60); };
    await tapSec(0); out.c1 = c.s.cnt; out.q1 = c.s.m[1] + ':' + (c.v.box.querySelector('[data-mk="1"] .w2-q') ? '?' : 'num');
    await tapSec(5); out.c2 = c.s.cnt; out.m1 = c.s.m[1]; out.q2 = c.s.m[2];
    const mk = c.v.box.querySelector('[data-mk="2"]'); d.tap(c, mk, mk.getBoundingClientRect()); await sleep(60);
    out.shown2 = d.shows(c).includes('14');
    out.cap = (c.v.box.querySelector('.cs-cap') || {}).textContent || '';
    // the count back plan's stick in Try it
    const P = { text: 'Count back from 25. 202122232425', ex: null, ans: [25, 24, 23, 22, 21, 20], gives: [] };
    const S1 = d.init({ k: 'countingstick', step: 1, from: 20, ask: [1, 2, 3, 4] }, {}); S1.col = {}; S1.ink = [];
    const plan = d.demo({ start: JSON.stringify(S1) }, P);
    c.dplan = plan; c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
    out.back = [c.s.N, c.s.k0, c.s.back, d.shows(c).includes('25'), c.s.m[0]].join(',');
    await tapSec(4); out.bc = c.s.cnt + ':' + c.s.m[4] + ':' + (c.v.box.querySelector('.cs-hop path.cs-arc') || { getAttribute: () => '' }).getAttribute('stroke');
    c.dplan = null; c.reset(); await sleep(60);
    return out;
  }, [C]);
  ok(t.gear === 'true,true', `countingstick Try it: Jumps and Count in are behind the gear (${t.gear})`);
  ok(t.fill > 0.8, `countingstick Try it: the stick fills the width (${t.fill.toFixed(2)})`);
  ok(t.c1 === 1 && t.q1 === 'j:?', `countingstick Try it: a tap on the stick jumps once and where it lands is a "?" (${t.c1}, ${t.q1})`);
  ok(t.c2 === 2 && t.m1 === 'on' && t.q2 === 'j', `countingstick Try it: a tap further on the stick jumps ONE more (${t.c2}); the mark before shows its number (${t.m1}), the new landing is the "?" (${t.q2})`);
  ok(t.shown2 && /2 jumps of 7\. 14/.test(t.cap), `countingstick Try it: a tap on the "?" shows its number, the caption says "2 jumps of 7. 14" ("${t.cap}")`);
  ok(t.back === '5,5,true,true,q', `countingstick Try it with a plan: the plan's stick (5 sections, the start at 25, backwards, 25 shown, 20 a "?") (${t.back})`);
  ok(/^1:j:#c0392b$/.test(t.bc), `countingstick Try it with a count back plan: a tap jumps back from 25, red (${t.bc})`);
  ok(!p.errs.length, `countingstick plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

// ---------------------------------------------------------------- 12: Bar builder Show me plans and Try it (tools audit 18
// Dec, mockup 19-barbuilder-rebuild): the set-up's target says the model, the story gives the names and units. Parts and
// whole (45 + 32: two parts orange and green, the brace on top "?" then 77 in blue), compare (12 cm and 9 cm: the starts lined
// up, a dashed line, the gap a dashed box, 3 in blue), equal parts (24 ÷ 6: the whole on a brace, parts of 6, the running
// count 6, 12, 18, 24 under them, 4 parts), a fraction shared (6/10 ÷ 3: tenths, 6 shaded in 3 groups, "2/10" over each);
// a wrong target read from the story ("The whole is 8. It has 4 equal parts. Find 1 part." with total "?": 8 ÷ 4 = 2) and no
// plan where neither fits the problem's answer, or the story is two steps. Try it: 1 pick the bar (a wrong pick: a hint, no
// red cross), 2 drop the chips (a wrong box sends the chip back with a hint), 3 tap the ? (the answer in blue).
async function barBuilderDemo(b) {
  if (!KEYS.includes('barbuilder')) return;
  console.log('12. Bar builder Show me plans (target + story) and Try it');
  const { ctx, p } = await open(b); await tool(p, 'barbuilder');
  const MO = "Mo scores 45 points, then 32 points. Find Mo's total.";
  // [text, answers, set-up, want: { n steps, last words, eq answer, pic: what the last picture has } or null]
  const CASES = [
    [MO, [77], { story: MO, target: { mode: 'partwhole', whole: 77, parts: [45, 32] } }, { n: 3, last: 'The parts join to make the whole: 45 + 32 = 77.', ans: '77', pic: 'pw' }],
    ['Which is longer: 12 cm or 9 cm? By how much?', [3], { story: 'Which is longer: 12 cm or 9 cm? By how much?', target: { mode: 'compare', bars: [{ label: '12 cm', value: 12 }, { label: '9 cm', value: 9 }], diff: '?', unit: 'cm' } }, { n: 3, last: 'The gap is 3 cm. 12 cm is 3 cm longer.', ans: '3', pic: 'cmp' }],
    ['How many 6s make 24?', [4], { story: '24 ÷ 6 =', target: { mode: 'group', total: 24, each: 6, groups: '?', unit: '', answer: 4 } }, { n: 3, last: '6, 12, 18, 24. That is 4 sixes. 24 ÷ 6 = 4.', ans: '4', pic: 'grp' }],
    ['Share 6 tenths into 3 groups.', [0.2], { target: { mode: 'share', total: '6/10', groups: 3, each: '?', answer: '2/10' } }, { n: 3, last: 'Each group gets 2 tenths: 6/10 ÷ 3 = 2/10.', ans: '2/10', pic: 'fs' }],
    ['The whole is 8. It has 4 equal parts. Find 1 part.', [2], { story: 'The whole is 8. It has 4 equal parts. Find 1 part.', target: { mode: 'equal', groups: 4, each: 2, total: '?', answer: 8 } }, { n: 3, last: '8 ÷ 4 = 2. Each part is 2.', ans: '2', pic: 'share' }],
    ['Bilal has 10 cars. Saad has 4 more cars than Bilal. How many cars does Saad have?', [10, 4, 14], { target: { mode: 'compare', bars: [{ label: 'Bilal', value: 10 }, { label: 'Saad', value: '?' }], diff: 4 } }, { n: 3, last: '10 + 4 = 14. Saad has 14.', ans: '14', pic: 'cmpq' }],
    // the lesson's own page: the target's "?" (8) is a number the story gives, the answers say 2: the story's reading
    ['Find the whole The whole is 8. It has 4 equal parts. Find 1 part. 8 1/4 of 8 =', [2, 0.25, 8, 2], { story: 'The whole is 8. It has 4 equal parts. Find 1 part.', target: { mode: 'equal', groups: 4, each: 2, total: '?', answer: 8 } }, { n: 3, last: '8 ÷ 4 = 2. Each part is 2.', ans: '2', pic: 'share' }],
    ['A bike costs QR 72. It costs 8 times as much as a ball. How much does the ball cost?', [72, 8, 72, 8, 9, 9], { story: 'A bike costs QR 72. It costs 8 times as much as a ball. How much does the ball cost?', target: { mode: 'compare', bars: [{ label: 'Ball', value: '?' }, { label: 'Bike', value: 72 }], answer: 9 } }, { n: 3, last: 'Ball costs QR 9.', ans: 'QR 9', pic: 'tm' }],
    // two steps: 13 × 5 is only the first, the answer is the pots
    ['Mrs Rose buys 13 packs of 5 crayons. Mrs Rose puts 8 crayons in each pot. How many pots does Mrs Rose need?', [13, 5, 65, 65, 8, 8, 1, 9], { story: 'Mrs Rose buys 13 packs of 5 crayons. Mrs Rose puts 8 crayons in each pot. How many pots does Mrs Rose need?', target: { mode: 'equal', groups: 13, each: 5, total: '?', unit: 'crayons', answer: 65 } }, null],
    ['The whole is 8. It has 4 equal parts. Find 1 part.', [5], { story: 'The whole is 8. It has 4 equal parts. Find 1 part.', target: { mode: 'equal', groups: 4, each: 2, total: '?', answer: 8 } }, null],
    ['5 bags of 4 oranges. 6 are eaten. Find how many are left.', [14], { story: '5 bags of 4 oranges. 6 are eaten. Find how many are left.', target: { mode: 'equal', groups: 5, each: 4, total: '?', answer: 20 } }, { n: 4, last: '= 14', ans: '14' }],   // two steps: 20, then 6 are eaten
    ['Huda carries 2 boxes: 2 kg 400 g and 1 kg 300 g. She takes out 500 g of apples. How much is left?', [], { target: { mode: 'partwhole', whole: '3 kg 700 g', parts: ['500 g', '?'], unit: 'kg' } }, null],
  ];
  for (const [text, ans, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.barbuilder, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init(Object.assign({ k: 'barbuilder' }, cfg), {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => st.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,:])/g, '$1').trim());
      const F = pics[0], L = pics[pics.length - 1], segs = L.rows.flatMap(x => x.segs), br = L.braces || [], un = (L.unders || []).map(u => u.t).join(',');
      const ansIn = D => JSON.stringify(D).includes('"st":"a"');
      const pic = {
        pw: L.rows.length === 1 && segs.map(x => x.f + x.t).join(',') === 'o45,g32' && br.length === 1 && br[0].t === '77' && br[0].st === 'a' && (pics[1].braces || [])[0].st === 'q',
        cmp: L.rows.length === 2 && L.rows[0].segs[0].f === 'o' && L.rows[1].segs[0].f === 'g' && L.rows[1].segs[1].dash && L.rows[1].segs[1].st === 'a' && L.rows[1].segs[1].t === '3 cm' && !!L.line,
        grp: br[0] && br[0].t === '24' && segs.length === 4 && segs.every(x => x.t === '6') && segs.map(x => x.f).join('') === 'ogog' && un === '6,12,18,24' && /^4 parts/.test(L.note.t.map(x => x[0]).join('')) && L.note.t[0][1] === 'a',
        fs: segs.length === 10 && segs.filter(x => x.f !== 'w').length === 6 && segs.slice(0, 6).map(x => x.f).join('') === 'oogg' + 'oo' && br.length === 3 && br.every(x => x.t === '2/10' && x.st === 'a'),
        share: br[0] && br[0].t === '8' && segs.length === 4 && segs.every(x => x.t === '2'),
        tm: L.rows.length === 2 && L.rows[1].segs.length === 8 && L.rows[0].segs[0].st === 'a' && L.rows[0].segs[0].f === 'g' && L.braces[0].t === 'QR 72',
        cmpq: L.rows.length === 2 && L.rows[0].segs[0].t === '14' && L.rows[0].segs[0].st === 'a' && L.rows[1].segs[1].t === '4',
      };
      return { plan: true, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true), pic, firstNoAns: !ansIn(F),
        anim: plan.steps.slice(1).every(st => typeof st.anim === 'function') };
    }, [text, ans, cfg]);
    const tag = `barbuilder "${text.slice(0, 44)}" (${ans})`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 220)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(!/eq-a/.test(r.eq0) && r.eq1.includes(`<span class="eq-a">${want.ans}</span>`) && r.firstNoAns, `${tag}: the answer is hidden (box empty) until the last step, then ${want.ans} in blue`);
    if (want.pic) ok(r.pic[want.pic], `${tag}: the last picture shows it (${want.pic})`);
    ok(r.anim, `${tag}: each step after the first glides from the step before`);
  }
  // Try it on the live tool, 45 + 32: 1 pick the bar (a wrong pick: a hint), 2 drop the chips (a wrong box: the chip goes
  // back with a hint; a real drag too), 3 tap the ? (77 in blue, the equation filled)
  const t = await p.evaluate(async ([C, MO]) => {
    const c = eval(C)('barbuilder'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {};
    const S = d.init({ k: 'barbuilder', story: MO, target: { mode: 'partwhole', whole: 77, parts: [45, 32] } }, c); S.col = {}; S.ink = [];
    Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.start = JSON.stringify(c.s);
    c.dplan = d.demo(c, { text: MO, ans: [77], ex: null, gives: [] }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
    const tap = async sel => { const el = c.v.box.querySelector(sel); if (el) d.tap(c, el, el.getBoundingClientRect()); await sleep(50); return !!el; };
    out.cards = [...c.v.box.querySelectorAll('[data-pick]')].map(x => x.dataset.pick).join(',');
    out.eqStory = /eq-g/.test(c.v.mrow.innerHTML) && !/eq-a/.test(c.v.mrow.innerHTML);
    await tap('[data-pick="cmp"]'); out.wrong = [c.s.tr.st, c.s.tr.hint, !!c.v.box.querySelector('.bb-card.no'), /#c0392b|red/i.test(c.v.box.innerHTML)];
    await tap('[data-pick="pw"]'); out.st2 = c.s.tr.st; out.slots = [...c.v.box.querySelectorAll('[data-slot]')].map(x => x.dataset.slot).join(',');
    out.chips = d.chips(c).join(',');
    const put = async (ci, k) => { await tap(`[data-chip="${ci}"]`); await tap(`[data-slot="${k}"]`); };
    const ix = v => d.chips(c).indexOf(v);
    await put(ix('45'), 'w'); await put(ix('32'), 'p0'); await put(ix('?'), 'p1');
    out.bad = [c.s.tr.st, c.s.tr.hint, JSON.stringify(c.s.tr.put)];
    // a real drag: 45 onto the second part
    const box = el => { const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
    const a = box(c.v.box.querySelector(`[data-chip="${ix('45')}"] rect`)), z = box(c.v.box.querySelector('[data-slot="p1"] rect'));
    const ev = (type, x, y) => c.v.box.dispatchEvent(new PointerEvent(type, { bubbles: true, clientX: x, clientY: y, pointerId: 1, button: 0 }));
    const tgt = c.v.box.querySelector(`[data-chip="${ix('45')}"] rect`);
    tgt.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, clientX: a[0], clientY: a[1], pointerId: 1, button: 0 }));
    for (let i = 1; i <= 6; i++) ev('pointermove', a[0] + (z[0] - a[0]) * i / 6, a[1] + (z[1] - a[1]) * i / 6);
    ev('pointerup', z[0], z[1]); await sleep(60);
    out.drag = c.s.tr.put.p1 === ix('45');
    await put(ix('?'), 'w');
    out.st3 = [c.s.tr.st, c.s.tr.done];
    out.shows0 = d.shows(c).includes('77');
    await tap('[data-slot="w"]');
    out.done = [c.s.tr.done, (c.v.box.querySelector('[data-slot="w"]') || {}).textContent, !!c.v.box.querySelector('[data-slot="w"] .bb-ta'), c.v.mrow.innerHTML.includes('<span class="eq-a">77</span>'), d.shows(c).includes('77')];
    c.dplan = null; c.reset(); await sleep(60);
    return out;
  }, [C, MO]);
  ok(t.cards === 'pw,cmp,eq', `barbuilder Try it step 1: three picture buttons (${t.cards})`);
  ok(t.eqStory, 'barbuilder Try it: the strip shows the story with its numbers yellow, no answer');
  ok(t.wrong[0] === 1 && /Tap Parts and whole/.test(t.wrong[1]) && t.wrong[2] && !t.wrong[3], `barbuilder Try it: a wrong pick stays on step 1 with a hint and no red cross (${t.wrong.join(' | ')})`);
  ok(t.st2 === 2 && t.slots === 'p0,p1,w', `barbuilder Try it step 2: the parts and the whole are boxes (${t.st2}: ${t.slots})`);
  ok(t.chips === '45,32,?', `barbuilder Try it: the chips are the story's numbers and a ? (${t.chips})`);
  ok(t.bad[0] === 2 && /45 is a part, not the whole/.test(t.bad[1]) && !/"w"/.test(t.bad[2]), `barbuilder Try it: a wrong box sends the chip back with a hint (${t.bad.join(' | ')})`);
  ok(t.drag, 'barbuilder Try it: a chip dragged onto a box goes in');
  ok(t.st3[0] === 3 && !t.st3[1] && !t.shows0, `barbuilder Try it step 3: all boxes right, the ? still hidden (${t.st3.join(',')}, 77 shows: ${t.shows0})`);
  ok(t.done[0] && t.done[1] === '77' && t.done[2] && t.done[3] && t.done[4], `barbuilder Try it: a tap on the ? shows 77 in blue and fills the equation (${t.done.join(' | ')})`);
  ok(!p.errs.length, `barbuilder plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

// ---------------------------------------------------------------- 13: Compare Show me plans and Try it (tools audit 18 Dec,
// mockup 21-compare-rebuild): the look comes from the numbers. Cube trains (9 and 7: matched one to one, 2 left over ringed
// blue), Tens | Ones (47 and 74: the tens decide; 43 and 47: the tens the same, the ones decide), a place-value chart (3,405
// and 3,450: Th and H the same, the tens decide; 300 and 3: more digits; 7 digits equal), fraction bars (3/8 and 3/5: fewer
// parts, bigger parts), decimals (0.6 and 0.58: the points lined up, a ghost zero); "=" in every look; no plan for a "?", a
// negative number, or answers that are not the two numbers. Try it: 1 tap the column that decides (a wrong tap: a toast, no
// change), 2 tap the sign: the right one goes blue in the box and the sentence shows.
async function compareDemo(b) {
  if (!KEYS.includes('compare')) return;
  console.log('13. Compare Show me plans (the look from the numbers) and Try it');
  const { ctx, p } = await open(b); await tool(p, 'compare');
  // [text, answers, set-up, want: { look, n steps, last words, sign, pic: what the last picture has } or null]
  const CASES = [
    ['Which is more: 9 or 7?', [], { a: 9, b: 7 }, { look: 'A', n: 3, last: '9 is greater than 7: 9 > 7.', sign: '>', pic: 'left' }],
    ['9 − 7 =', [2], { a: 9, b: 7, towers: false }, { look: 'A', n: 3, last: '9 > 7', sign: '>', pic: 'left' }],
    ['Compare 20 and 20.', [], { a: 20, b: 20 }, { look: 'A', n: 3, last: 'Every cube has a partner, so they are equal.', sign: '=', pic: 'match' }],
    ['Compare 47 and 74.', [47, 74], { a: 47, b: 74 }, { look: 'B', n: 2, last: 'Tens first: 4 tens is less than 7 tens. So 47 < 74.', sign: '<', pic: 'T' }],
    ['Write <, > or =. 43 47', [], { a: 43, b: 47 }, { look: 'B', n: 3, last: 'Ones: 3 is less than 7. So 43 < 47.', sign: '<', pic: 'O' }],
    ['Write <, > or =. 56 56', [], { a: 56, b: 56 }, { look: 'B', n: 3, last: 'So 56 = 56.', sign: '=', pic: 'same' }],
    ['Compare 3,405 and 3,450.', [3405, 3450], { a: 3405, b: 3450 }, { look: 'C', n: 3, last: 'Tens: 0 is less than 5. So 3,405 < 3,450.', sign: '<', pic: 'win2' }],
    ['Compare 300 cm and 3 cm.', [], { a: 300, b: 3 }, { look: 'C', n: 2, last: 'More digits means greater. So 300 > 3.', sign: '>', pic: 'win0' }],
    ['Compare. 4,597,093 4,597,093', [], { a: '4,597,093', b: '4,597,093' }, { look: 'C', n: 2, last: 'So 4,597,093 = 4,597,093.', sign: '=', pic: 'allsame' }],
    ['Compare 3/8 and 3/5.', [], { a: '3/8', b: '3/5' }, { look: 'D', n: 3, last: 'Fewer parts in the whole means bigger parts.', sign: '<', pic: 'hib' }],
    ['Compare 5/8 and 3/8.', [], { a: '5/8', b: '3/8' }, { look: 'D', n: 3, last: 'The parts are the same size, so more parts is greater.', sign: '>', pic: 'hia' }],
    ['Compare 3/8 and 3/8.', [], { a: '3/8', b: '3/8' }, { look: 'D', n: 3, last: 'So 3/8 = 3/8.', sign: '=', pic: 'marks' }],
    ['Compare 0.6 and 0.58.', [], { a: 0.6, b: 0.58 }, { look: 'E', n: 3, last: 'Tenths: 6 is greater than 5. So 0.6 > 0.58.', sign: '>', pic: 'win1ghost' }],
    // a problem with three parts: its answers list each pair, the set-up is the first
    ['Write <, > or =. 47 91 47 39 47 45', [47, 91, 47, 39, 47, 45], { a: 47, b: 91 }, { look: 'B', n: 2, last: 'So 47 < 91.', sign: '<', pic: 'T' }],
    ['Draw a group with more dots than 8.', [9], { a: 8, b: '?', answer: 9 }, null],
    ['Compare −3 and −1.', [], { a: '-3', b: '-1' }, null],
    ['9 − 7 =', [5], { a: 9, b: 7 }, null],
    ['Compare 47 and 74.', [12], { a: 47, b: 74 }, null],
    ['Compare 9 and 7.', [], { a: 9, b: 7, answer: '<' }, null],
  ];
  for (const [text, ans, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.compare, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init(Object.assign({ k: 'compare' }, cfg), {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => { const e = document.createElement('div'); e.innerHTML = st.say; return e.textContent.replace(/\s+/g, ' ').trim(); });
      const L = pics[pics.length - 1], stv = Object.values(L.st || {});
      const pic = {
        left: L.left === true && L.match === true, match: L.match === true && L.left === true,
        T: L.st && L.st.T === 'win', O: L.st && L.st.T === 'same' && L.st.O === 'win', same: L.st && L.st.T === 'same' && L.st.O === 'same',
        win2: L.st && L.st[0] === 'same' && L.st[1] === 'same' && L.st[2] === 'win' && !L.st[3], win0: L.st && L.st[0] === 'win' && L.ch.cols[0].eb,
        allsame: L.ch && stv.length === L.ch.cols.length && stv.every(x => x === 'same'),
        hia: L.hi === 'a' && L.marks, hib: L.hi === 'b' && L.marks, marks: L.marks === true && !L.hi,
        win1ghost: L.st && L.st[0] === 'same' && L.st[1] === 'win' && L.ch.cols[2].ga === true && L.ghost === true && L.ch.pt === 1,
      };
      return { plan: true, look: plan.look, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true), pic, firstNoAns: !/"st":\{[^}]*win/.test(JSON.stringify(pics[0])) && !pics[0].left,
        anim: plan.steps.slice(1).every(st => typeof st.anim === 'function') };
    }, [text, ans, cfg]);
    const tag = `compare "${text.slice(0, 40)}" (${JSON.stringify(cfg)})`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.look === want.look, `${tag}: look ${want.look} (${r.look})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 240)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    const se = want.sign === '<' ? '&lt;' : want.sign === '>' ? '&gt;' : '=';
    ok(!/eq-a/.test(r.eq0) && r.eq1.includes(`<span class="eq-a">${se}</span>`) && (r.eq1.match(/eq-g/g) || []).length === 2 && r.firstNoAns, `${tag}: the sign box is empty between the two yellow numbers, then ${want.sign} in blue (${r.eq1})`);
    ok(r.pic[want.pic], `${tag}: the last picture shows it (${want.pic})`);
    ok(r.anim, `${tag}: each step after the first glides from the step before`);
  }
  // Try it on the live tool: 468 and 486 (a chart: tap the tens column, then <), 9 and 7 (tap a cube with no partner), 3/8 and
  // 3/5 (tap the greater bar), 20 and 20 (straight to the sign)
  const t = await p.evaluate(async ([C]) => {
    const c = eval(C)('compare'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {}, msgs = [];
    const t0 = c.toast; c.toast = m => { msgs.push(m); t0(m); };
    const set = (cfg, P) => { const S = d.init(Object.assign({ k: 'compare' }, cfg), c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); };
    const card = () => [...c.v.box.querySelectorAll('svg > text')].map(x => x.textContent).join(' ');
    const tapEl = async el => { if (el) d.tap(c, el, el.getBoundingClientRect()); await sleep(50); return !!el; };
    const sign = async v => { const bt = [...c.root.querySelectorAll('[data-ck="sign"] button')].find(x => x.dataset.cv === v); if (bt) bt.click(); await sleep(60); return !!bt; };
    set({ a: 468, b: 486 }, { text: 'Compare 468 and 486.', ans: [], gives: [] }); await sleep(60);
    out.c1 = [c.s.tr.st, /Step 1 of 2: tap the column that decides/.test(card()), /Hundreds are the same \(4 and 4\)/.test(card()), c.v.box.querySelectorAll('[data-hit="col"]').length, !/eq-a/.test(c.v.mrow.innerHTML)];
    let n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-hit="col"][data-c="0"]'));
    out.cWrong = [c.s.tr.st, msgs.length > n0 ? msgs[msgs.length - 1] : ''];
    await tapEl(d.tryTarget(c)); out.cRight = [c.s.tr.st, (d.tryTarget(c) || { dataset: {} }).dataset.c, /Step 2 of 2/.test(card()), !!c.v.box.querySelector('rect[stroke="#1565C0"]')];
    n0 = msgs.length; await sign('>'); out.sWrong = [c.s.tr.done, msgs.length > n0, /eq-a/.test(c.v.mrow.innerHTML)];
    await sign('<'); out.sRight = [c.s.tr.done, c.v.mrow.innerHTML.includes('<span class="eq-a">&lt;</span>'), /468 is less than 486\./.test(card()), d.shows(c).includes('<')];
    set({ a: 9, b: 7 }, { text: 'Which is more: 9 or 7?', ans: [], gives: [] }); await sleep(60);
    n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-hit="cube"][data-k="a"][data-i="0"]')); out.aWrong = [c.s.tr.st, msgs.length > n0 ? msgs[msgs.length - 1] : ''];
    await tapEl(c.v.box.querySelector('[data-hit="cube"][data-k="a"][data-i="8"]')); out.aRight = [c.s.tr.st, !!c.v.box.querySelector('rect[stroke-dasharray="11 8"]')];
    await sign('>'); out.aDone = [c.s.tr.done, /9 is greater than 7\./.test(card())];
    set({ a: '3/8', b: '3/5' }, { text: 'Compare 3/8 and 3/5.', ans: [], gives: [] }); await sleep(60);
    await tapEl(c.v.box.querySelector('[data-hit="bar"][data-k="a"]')); out.dWrong = c.s.tr.st;
    await tapEl(c.v.box.querySelector('[data-hit="bar"][data-k="b"]')); out.dRight = c.s.tr.st;
    await sign('<'); out.dDone = c.s.tr.done;
    set({ a: 20, b: 20 }, { text: 'Compare 20 and 20.', ans: [], gives: [] }); await sleep(60);
    out.eq = [c.s.tr.st, /tap <, > or =/.test(card())]; await sign('='); out.eq.push(c.s.tr.done, c.v.mrow.innerHTML.includes('<span class="eq-a">=</span>'));
    // a "?" (pk: more than 8): the plain look, no plan, no crash
    set({ a: 8, b: '?', answer: 9 }, { text: 'Draw a group with more dots than 8.', ans: [9], gives: [] }); await sleep(60);
    out.q = [!c.dplan, /more than 8/.test(card()), d.summary(c).tryLook];
    c.toast = t0; c.dplan = null; c.reset(); await sleep(60);
    return out;
  }, [C]);
  ok(t.c1[0] === 1 && t.c1[1] && t.c1[2] && t.c1[3] === 3 && t.c1[4], `compare Try it 468 and 486: step 1 card, the hundreds the same, 3 columns to tap, the sign box empty (${t.c1.join(', ')})`);
  ok(t.cWrong[0] === 1 && /same/.test(t.cWrong[1]), `compare Try it: a tap on a column that is the same stays on step 1 with a gentle toast (${t.cWrong.join(' | ')})`);
  ok(t.cRight[0] === 2 && t.cRight[2] && t.cRight[3], `compare Try it: a tap on the tens goes to step 2, the column boxed blue (${t.cRight.join(', ')})`);
  ok(!t.sWrong[0] && t.sWrong[1] && !t.sWrong[2], `compare Try it: a wrong sign gets a toast, the box stays empty (${t.sWrong.join(', ')})`);
  ok(t.sRight.every(Boolean), `compare Try it: < goes blue in the box, the card says "468 is less than 486." (${t.sRight.join(', ')})`);
  ok(t.aWrong[0] === 1 && /partner/.test(t.aWrong[1]) && t.aRight[0] === 2 && t.aRight[1] && t.aDone.every(Boolean), `compare Try it 9 and 7: a cube with a partner gets a toast, a cube left over is right (ringed), then > (${[t.aWrong, t.aRight, t.aDone].join(' / ')})`);
  ok(t.dWrong === 1 && t.dRight === 2 && t.dDone, `compare Try it 3/8 and 3/5: the greater bar is 3/5, then < (${t.dWrong}, ${t.dRight}, ${t.dDone})`);
  ok(t.eq[0] === 2 && t.eq[1] && t.eq[2] && t.eq[3], `compare Try it 20 and 20: straight to the sign, = goes blue (${t.eq.join(', ')})`);
  ok(t.q[0] && t.q[1] && t.q[2] === 'P', `compare "?" (more than 8): no plan, the plain look, a talk card (${t.q.join(', ')})`);
  ok(!p.errs.length, `compare plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

// ---------------------------------------------------------------- 14: Mixed numbers Show me plans, Try it, shapes, the view
async function mixedFracDemo(b) {
  if (!KEYS.includes('mixedfrac')) return;
  console.log('14. Mixed numbers Show me plans and Try it; the shape kit; Mixed | Improper | Both');
  const { ctx, p } = await open(b); await tool(p, 'mixedfrac');
  // [text, answers, set-up, want: { kind, n, last words, answer in the equation } or null (no plan: the plan must land on the answer)]
  const CASES = [
    ['Write 2 1/3 as an improper fraction.', [7 / 3], { whole: 2, num: 1, den: 3, show: 'mixed' }, { kind: 'A', n: 3, last: '3, 6, 7. So 2 1/3 = 7 thirds = 7/3.', ans: '7' }],
    ['Write 13/4 as a mixed number.', [3.25], { num: 13, den: 4 }, { kind: 'B', n: 3, last: '13 ÷ 4 = 3, 1 left over. So 13/4 = 3 1/4.', ans: '3' }],
    ['Find 2 3/4 + 1 2/4.', [4.25], { whole: 4, num: 1, den: 4 }, { kind: 'C', n: 3, last: '5 fourths make 1 whole and 1 fourth. 3 + 1 = 4, so the answer is 4 1/4.', ans: '4' }],
    ['Find 1 2/3 + 2 7/9 .', [4 + 4 / 9], { whole: 4, num: 4, den: 9, show: 'mixed' }, { kind: 'C', n: 3, last: 'so the answer is 4 4/9.', ans: '4' }],
    ['Find 3 1/4 − 1 3/4.', [1.5], { whole: 3, num: 1, den: 4 }, { kind: 'D', n: 3, last: '3 1/4 = 2 5/4. Take away 1 whole and 3 fourths. 1 2/4 is left.', ans: '1' }],
    ['Find 3 3/4 − 2.', [1.75], { whole: 3, num: 3, den: 4 }, { kind: 'D', n: 3, last: '1 3/4 is left.', ans: '1' }],
    ['Multiply. Write a mixed number. 3/5 × 2 =', [1.2], { num: 6, den: 5 }, { kind: 'E', n: 3, last: '3/5 × 2 = 6/5 = 1 1/5.', ans: '1' }],
    ['What is 3 × 1 3/8 ? Circle it.', [4.125], { num: 9, den: 8, show: 'improper' }, { kind: 'E', n: 3, last: 'So 3 × 1 3/8 = 4 1/8.', ans: '4' }],
    ['Which is greater, 2 1/3 or 1 2/3 ?', [2.333, 1.667], { whole: 2, num: 1, den: 3 }, null],
    ['Find 2 1/5 + 3 3/5 .', [7], { whole: 5, num: 4, den: 5 }, null],
    ['Find 2 3/4 + 1 2/4.', [9], { whole: 4, num: 1, den: 4 }, null],
  ];
  for (const [text, ans, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.mixedfrac, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init(Object.assign({ k: 'mixedfrac' }, cfg), {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => { const e = document.createElement('div'); e.innerHTML = st.say; return e.textContent.replace(/\s+/g, ' ').trim(); });
      // the last picture: its wholes' shaded parts (orange / green / blue)
      const L = pics[pics.length - 1], codes = L.groups.flatMap(g => g.wh.map(w => w.c)).join('');
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true), ansC: plan.tr.ans.c, d: plan.tr.ans.d,
        choices: plan.tr.choices.map(x => [x.c, x.ok]), codes, anim: plan.steps.slice(1).every(st => typeof st.anim === 'function') };
    }, [text, ans, cfg]);
    const tag = `mixedfrac "${text.slice(0, 40)}" (${JSON.stringify(cfg)})`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan (a plan would not land on the problem's answer)`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind, `${tag}: plan ${want.kind} (${r.kind})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 240)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    const a1 = r.eq1.split('class="eq-a"')[1] || '';
    ok(!r.eq0.replace(/<[^>]+>/g, '').endsWith(a1.replace(/<[^>]+>/g, '').replace(/^[^>]*>/, '')) && a1.includes(want.ans) && /eq-g/.test(r.eq1), `${tag}: the answer box is empty, then the answer in blue (${r.eq1.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ')})`);
    const sh = (r.codes.match(/[ogb]/g) || []).length;
    ok(Math.abs(r.ansC / r.d - ans[0]) < 0.01 && (want.kind === 'D' || sh === r.ansC), `${tag}: the plan lands on the problem's answer, and the last picture shows it (${r.ansC}/${r.d}, ${sh} parts shaded)`);
    ok(r.choices.length === 3 && r.choices.filter(x => x[1]).length === 1 && r.choices.find(x => x[1])[0] === r.ansC, `${tag}: Try it offers 3 answers, one right (${JSON.stringify(r.choices)})`);
    ok(r.anim, `${tag}: each step after the first glides from the step before`);
  }
  // the shape kit: every shape, any number of parts, cuts into parts of exactly the same area, each label inside its part
  const k = await p.evaluate(() => {
    const FS = window.AwsajTK.FS, bad = [];
    const inside = (P, q) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, yi] = P[i], [xj, yj] = P[j]; if ((yi > q[1]) !== (yj > q[1]) && q[0] < (xj - xi) * (q[1] - yi) / (yj - yi) + xi) c = !c; } return c; };
    let worst = 0, n = 0;
    FS.KINDS.map(x => x[0]).forEach(kind => [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 24].forEach(d => {
      const P = FS.parts(kind, d, 10, 20, 300, 300), A = P.parts.map(q => FS.area(q.poly)), m = A.reduce((a, b) => a + b, 0) / A.length;
      const e = Math.max(...A.map(a => Math.abs(a - m) / m)); worst = Math.max(worst, e); n++;
      if (P.parts.length !== d || e > 1e-6) bad.push(`${kind} ${d}: ${P.parts.length} parts, ${e.toExponential(1)}`);
      if (d > 1) P.parts.forEach((q, i) => { if (!inside(q.poly, q.c)) bad.push(`${kind} ${d}: label ${i} outside`); });
    }));
    return { bad, worst, n, kinds: FS.KINDS.map(x => x[0]).join(',') };
  });
  ok(k.kinds === 'bar,circle,square,triangle,hexagon' && k.n === 65 && !k.bad.length, `the shape kit: ${k.n} cuts (5 shapes, 1 to 24 parts) all exactly equal, every label inside its part (worst ${k.worst.toExponential(1)}; ${k.bad.slice(0, 4).join('; ')})`);
  // Try it on the live tool: 2 3/4 + 1 2/4: shade 2 3/4 (step 1), add 1 2/4 in green (step 2), a wrong answer, then the right one
  const t = await p.evaluate(async ([C]) => {
    const c = eval(C)('mixedfrac'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {}, msgs = [];
    const t0 = c.toast; c.toast = m => { msgs.push(m); t0(m); };
    const set = (cfg, P) => { const S = d.init(Object.assign({ k: 'mixedfrac' }, cfg), c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); };
    const card = () => [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' ');
    const tap = async i => { const el = c.v.box.querySelector(`[data-part="${i}"]`); if (el) d.tap(c, el, el.getBoundingClientRect()); await sleep(30); return !!el; };
    set({ whole: 4, num: 1, den: 4 }, { text: 'Find 2 3/4 + 1 2/4.', ans: [4.25], gives: [] }); await sleep(60);
    out.s1 = [c.s.tr.st, /Step 1 of 3: shade 2 3\/4 in orange/.test(card()), c.v.box.querySelectorAll('[data-part]').length, /eq-a[^>]*>\?/.test(c.v.mrow.innerHTML)];
    for (let i = 0; i < 11; i++) await tap(i);
    out.s2 = [c.s.tr.st, /Step 2 of 3: add the second number in green/.test(card())];
    let n0 = msgs.length; await tap(0); out.s2wrong = [c.s.tr.st, msgs.length > n0];
    for (let i = 11; i < 17; i++) await tap(i);
    out.s3 = [c.s.tr.st, /Step 3 of 3: pick the answer/.test(card()), !!c.root.querySelector('[data-ck="pick"]')];
    const pick = v => { const bt = [...c.root.querySelectorAll('[data-ck="pick"] button')].find(x => +x.dataset.cv === v); if (bt) bt.click(); return !!bt; };
    n0 = msgs.length; out.wrongPick = [pick(13), c.s.tr.done, msgs.length > n0]; await sleep(60);
    out.rightPick = [pick(17), c.s.tr.done]; await sleep(60);
    out.end = [/Yes!/.test(card()), /4 1\/4/.test(card()), c.v.mrow.innerHTML.includes('eq-a') && !/eq-a[^>]*>\?/.test(c.v.mrow.innerHTML), d.shows(c).includes('4 1/4')];
    // a shape and the view, on the same steps: circles keep the parts and the answer; Both writes the two sentences
    c._fsShp = 'circle'; c._fsView = 'both'; c.draw(); await sleep(60);
    out.circ = [c.v.box.querySelectorAll('[data-part]').length, d.summary(c).shape, /Mixed counts wholes, then parts: 1, 2, 3, 4 wholes and 1 fourth\./.test(card()), /Improper counts every part: 1, 2, 3 … 17 fourths\./.test(card()), c.s.tr.done];
    c._fsView = 'improper'; c.draw(); await sleep(40);
    out.imp = [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent.trim()).filter(x => /^\d+$/.test(x)).map(Number).sort((a, b) => a - b).slice(-1)[0];
    c._fsShp = null; c._fsView = null; c.draw(); await sleep(40);
    // the pills over the picture: a shape pill draws the tool in it and keeps the pick (one key, no student data)
    const pill = c.root.querySelector('.fs-pill[data-fs="triangle"]'); out.pill = !!pill; if (pill) { pill.click(); await sleep(60); }
    out.pick = [d.summary(c).shape, localStorage.getItem('awsajTK:fracShape')];
    c._fsShp = null; localStorage.removeItem('awsajTK:fracShape'); c.draw();
    // no plan (a compare problem): the free tool
    set({ whole: 2, num: 1, den: 3 }, { text: 'Which is greater, 2 1/3 or 1 2/3 ?', ans: [], gives: [] }); await sleep(40);
    out.free = [!c.dplan, c.v.box.querySelectorAll('[data-part]').length > 0];
    return out;
  }, [C]);
  ok(t.s1[0] === 1 && t.s1[1] && t.s1[2] >= 16 && t.s1[3], `mixedfrac Try it: step 1 asks to shade 2 3/4 in orange, the answer is a "?" (${t.s1})`);
  ok(t.s2[0] === 2 && t.s2[1], `mixedfrac Try it: 11 orange parts go on to step 2, add 1 2/4 in green (${t.s2})`);
  ok(t.s2wrong[0] === 2 && t.s2wrong[1], `mixedfrac Try it: a tap on an orange part in step 2 says why (${t.s2wrong})`);
  ok(t.s3[0] === 3 && t.s3[1] && t.s3[2], `mixedfrac Try it: 6 green parts go on to step 3, pick the answer (${t.s3})`);
  ok(t.wrongPick[0] && !t.wrongPick[1] && t.wrongPick[2], `mixedfrac Try it: a wrong answer is not taken, a toast says look again (${t.wrongPick})`);
  ok(t.rightPick[0] && t.rightPick[1] && t.end.every(Boolean), `mixedfrac Try it: 4 1/4 finishes it: Yes!, the answer in blue (${t.rightPick} ${t.end})`);
  ok(t.circ[0] === 20 && t.circ[1] === 'circle' && t.circ[2] && t.circ[3] && t.circ[4], `mixedfrac: in circles the same 5 wholes of 4 parts, and Both writes how each is counted (${t.circ})`);
  ok(t.imp === 17, `mixedfrac: Improper numbers every counted part, 1 to 17 (${t.imp})`);
  ok(t.pill && t.pick[0] === 'triangle' && t.pick[1] === '"triangle"', `mixedfrac: the Triangles pill draws triangles and the pick is kept for the fraction tools (${t.pick})`);
  ok(t.free.every(Boolean), `mixedfrac: a problem with no plan opens the free tool (${t.free})`);
  // the other fraction tools: the same shape pick, the same parts and taps (fraction bar, wall, fraction of an amount, equal parts)
  const o = await p.evaluate(async () => {
    const T = window.AwsajTK, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {};
    const live = k => T.live().find(x => x.def === T.defs[k] && x.root.isConnected);
    const load = (k, cfg) => { const c = live(k), d = c.def, S = d.init(Object.assign({ k }, cfg), c); S.col = {}; S.ink = []; S.rev = S.rev || {}; Object.keys(c.s).forEach(x => delete c.s[x]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.dplan = null; c.mode = 'try'; c.draw(); return c; };
    localStorage.setItem('awsajTK:fracShape', JSON.stringify('circle'));
    window.AwsajAplus.openTool('fractionbar'); await sleep(500);
    let c = load('fractionbar', { den: 4, shaded: 11 }); await sleep(60);
    out.fb = [c.def.summary(c).drawn, c.v.box.querySelectorAll('path.fb-part').length, c.v.box.querySelectorAll('path.fb-part.on').length];
    const el = c.v.box.querySelector('[data-i="0:11"]'); if (el) c.def.tap(c, el); await sleep(30); out.fbTap = c.def.summary(c).shaded;
    c._fsView = 'both'; c.draw(); await sleep(30);
    const tx = [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' ');
    out.fbView = [/1 whole/.test(tx), /Mixed counts wholes, then parts: 1, 2, 3 wholes\./.test(tx), /Improper counts every part: 1, 2, 3 … 12 fourths\./.test(tx)];
    c._fsView = null; c._fsShp = 'bar'; c.draw(); out.fbBar = c.v.box.querySelectorAll('rect.fb-part').length; c._fsShp = null;
    window.AwsajAplus.openTool('fractionstrips'); await sleep(500);
    c = load('fractionstrips', { dens: [1, 2, 4, 8], shade: { 4: 3 }, line: '3/4' }); await sleep(60);
    out.fs = [c.def.summary(c).drawn, c.v.box.querySelectorAll('path.fs-p').length, c.v.box.querySelectorAll('path.fs-rl').length, c.def.summary(c).aligned.join(',')];
    window.AwsajAplus.openTool('fracamount'); await sleep(500);
    c = load('fracamount', { total: 12, num: 2, den: 3, answer: 8 }); await sleep(60);
    out.fa = [c.def.summary(c).shape, c.v.box.querySelectorAll('path[data-pt]').length];
    window.AwsajAplus.openTool('partition'); await sleep(500);
    c = load('partition', { parts: 4 }); await sleep(60);
    out.pt = [c.s.sh, c.def.summary(c).pieces.every(x => x.equal)];
    c = load('partition', { shape: 'rectangle', parts: 4 }); out.pt2 = c.s.sh;
    localStorage.removeItem('awsajTK:fracShape');
    return out;
  });
  ok(o.fb[0] === 'circle' && o.fb[1] === 12 && o.fb[2] === 11, `fraction bars open in the teacher's pick (circles): 3 circles of 4 parts, 11 shaded (${o.fb})`);
  ok(o.fbTap === 12, `fraction bars: a tap on a circle's part shades it (${o.fbTap})`);
  ok(o.fbView.every(Boolean), `fraction bars past 1 whole: Both labels each full whole and writes how each is counted (${o.fbView})`);
  ok(o.fbBar === 12, `fraction bars: the Bars pick draws bars again (${o.fbBar})`);
  ok(o.fs[0] === 'circle' && o.fs[1] === 15 && o.fs[2] === 4 && o.fs[3] === '4,8', `fraction wall in circles: 15 parts, the line a ray in each strip, 3/4 = 6/8 ringed (${o.fs})`);
  ok(o.fa[0] === 'circle' && o.fa[1] === 3, `fraction of an amount in a circle of 3 equal parts (${o.fa})`);
  ok(o.pt[0] === 'circle' && o.pt[1] && o.pt2 === 'rectangle', `equal parts: a set-up with no shape takes the pick (circle), a set-up's own shape stays (${o.pt} ${o.pt2})`);
  ok(!p.errs.length, `mixed numbers and the shape kit: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}


// ---------------------------------------------------------------- 15: Time line Show me plans and Try it (tools audit 18 Dec,
// mockup timeline_mock round 2, #A-#F): how long (to the next o'clock, then on, then the total; whole hours as blue jumps,
// "1 hour 15 minutes"), the end time (+ jumps; after 12 noon it is p.m.; 12:00 on the 12-hour clock; midnight), 24-hour
// times (13:50, 08:10), the start time by counting back (the arrows point left), reading a clock (half past 9); no plan for
// a true-or-false claim, answers that are not the trip, a "which is faster" question or two clock times to choose from.
// Try it: 1 tap where the first jump lands (a wrong tap: a toast, no change), 2 tap the end, 3 pick the total. The jumps
// animate (the arc draws, a ball rides it); with reduced motion nothing moves.
async function timelineDemo(b) {
  if (!KEYS.includes('timeline')) return;
  console.log('15. Time line Show me plans (how long, end time, count back, a clock), Try it, the jumps animated');
  const { ctx, p } = await open(b); await tool(p, 'timeline');
  // [text, answers, set-up, want: { kind, look, n steps, last words, eq: the answer in the strip, hops: [[from, to, colour]], pins } or null]
  const CASES = [
    ['How long is it from 3:25 to 4:10?', [], { start: '3:25', end: '4:10' }, { kind: 'long', look: 'A', n: 3, last: '35 + 10 = 45 minutes.', eq: '45 min', hops: [[205, 240, 'o'], [240, 250, 'g']], pins: ['3:25', '4:10'] }],
    ['How long is the trip from 9:40 to 11:15?', [], { start: '9:40', end: '11:15' }, { kind: 'long', look: 'C', n: 4, last: 'Total: 1 hour 35 minutes.', eq: '1 h 35 min', hops: [[580, 600, 'o'], [600, 660, 'b'], [660, 675, 'g']], pins: ['9:40', '11:15'] }],
    ['The train leaves at 13:50 and arrives at 15:05. How long is the journey?', [1, 15], { start: '13:50', end: '15:05' }, { kind: 'long', look: 'C', n: 4, last: 'Then 5 minutes to 15:05. Total: 1 hour 15 minutes.', eq: '1 h 15 min', hops: [[830, 840, 'o'], [840, 900, 'b'], [900, 905, 'g']], pins: ['13:50', '15:05'] }],
    ['A film starts at 3:45. It lasts 40 minutes. What time does it end?', [4, 25], { start: '3:45', end: '4:25' }, { kind: 'end', look: 'B', n: 3, last: '4:00 + 25 = 4:25.', eq: '4:25', hops: [[225, 240, 'o'], [240, 265, 'g']], pins: ['3:45', '4:25'] }],
    ['Lunch starts at 11:50. It lasts 25 minutes. What time does it end?', [], { start: '11:50', end: '12:15' }, { kind: 'end', look: 'B', n: 3, last: '12:00 + 15 = 12:15. After 12 noon it is p.m.', eq: '12:15', hops: [[710, 720, 'o'], [720, 735, 'g']], pins: ['11:50', '12:15'] }],
    ['The bus leaves at 08:10. It takes 35 minutes. What time does it arrive?', [], { start: '08:10', end: '08:45' }, { kind: 'end', look: 'B', n: 2, last: '08:10 + 35 = 08:45.', eq: '08:45', hops: [[490, 525, 'o']], pins: ['08:10', '08:45'] }],
    ['The class starts at 11:30 a.m. It lasts 1 hour. What time does it end?', [], { start: '11:30 a.m.', end: '12:30 p.m.', ticks: 30, clock: true }, { kind: 'end', look: 'B', n: 2, last: 'After 12 noon it is p.m. So it is 12:30 p.m.', eq: '12:30 p.m.', hops: [[690, 750, 'b']], pins: ['11:30 a.m.', '12:30 p.m.'], first: 'Start at 11:30 a.m. Add 1 hour.' }],
    ['The party starts at 11:30 p.m. It lasts 45 minutes. When does it end?', [], { start: '11:30 p.m.', end: '12:15 a.m.' }, { kind: 'end', look: 'B', n: 3, last: 'After 12 midnight it is a.m. So it is 12:15 a.m.', eq: '12:15 a.m.', hops: [[1410, 1440, 'o'], [1440, 1455, 'g']], pins: ['11:30 p.m.', '12:15 a.m.'] }],
    ['The show ended at 4:10. It lasted 45 minutes. What time did it start?', [3, 25], { start: '3:25', end: '4:10' }, { kind: 'start', look: 'D', n: 3, last: 'Then 35 more back to 3:25.', eq: '3:25', hops: [[250, 240, 'g'], [240, 205, 'o']], pins: ['3:25', '4:10'] }],
    ['What time is it? half past 9', [], { start: '9:00', end: '9:30', ticks: 30 }, { kind: 'read', look: 'E', n: 2, last: '30 minutes after 9 is half past 9.', eq: 'half past 9', hops: [], pins: [] }],
    ['True or false: 3:25 to 4:10 is 85 minutes.', [], { start: '3:25', end: '4:10' }, null],
    ['How long from 3:25 to 4:10?', [85], { start: '3:25', end: '4:10' }, null],
    ['Which bus is faster, Bus A or Bus B?', [], { start: '07:50', end: '09:05' }, null],
    ["Circle the time. 9 o'clock half past 9", [], { start: '9:00', end: '9:30' }, null],
  ];
  for (const [text, ans, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.timeline, P = { text, ex: TK.probExpr(text), ans, gives: [] };
      const S0 = d.init(Object.assign({ k: 'timeline', ticks: 5 }, cfg), {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const says = plan.steps.map(st => { const e = document.createElement('div'); e.innerHTML = st.say; return e.textContent.replace(/\s+/g, ' ').trim(); });
      const L = pics[pics.length - 1], txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const ansPin = (pics[0].pins || []).filter(q => q.show === 'y' && q.ans).length;
      return { plan: true, kind: plan.kind, look: plan.look, n: says.length, says, last: says[says.length - 1], eq0: plan.eq(false), eq1: plan.eq(true), eqT: txt(plan.eq(true)),
        hops: (L.hops || []).map(h => [h.x1, h.x2, h.c]), pins: (L.pins || []).map(q => q.lab), ansPin, hops0: (pics[0].hops || []).length,
        dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function') };
    }, [text, ans, cfg]);
    const tag = `timeline "${text.slice(0, 44)}" (${cfg.start} to ${cfg.end})`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind && r.look === want.look, `${tag}: ${want.kind}, look ${want.look} (${r.kind}, ${r.look})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    if (want.first) ok(r.says[0] === want.first, `${tag}: the first step says "${want.first}" ("${r.says[0]}")`);
    ok(!r.dots, `${tag}: no double full stops (${r.says.join(' / ').slice(0, 200)})`);
    ok(!/eq-a">[^<]/.test(r.eq0) && r.eq1.includes(`>${want.eq}</span>`) && r.eqT.includes(want.eq), `${tag}: the strip's answer box is empty, then "${want.eq}" in blue (${r.eqT})`);
    ok(JSON.stringify(r.hops) === JSON.stringify(want.hops), `${tag}: the last picture's jumps ${JSON.stringify(want.hops)} (${JSON.stringify(r.hops)})`);
    ok(JSON.stringify(r.pins) === JSON.stringify(want.pins), `${tag}: the times on the line ${want.pins.join(', ')} (${r.pins.join(', ')})`);
    ok(r.hops0 === 0 && r.ansPin === 0, `${tag}: the first step has no jumps and no answer yet`);
    ok(r.anim, `${tag}: each step after the first animates from the step before`);
  }
  // Try it on the live tool: 3:25 to 4:10 (tap 4:00, tap 4:10, pick 45 min), the end time 3:45 + 40 min, a single jump (1 of 2)
  const t = await p.evaluate(async ([C]) => {
    const c = eval(C)('timeline'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {}, msgs = [];
    const t0 = c.toast; c.toast = m => { msgs.push(m); t0(m); };
    const set = (cfg, P) => { const S = d.init(Object.assign({ k: 'timeline', ticks: 5 }, cfg), c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); };
    const card = () => [...c.v.box.querySelectorAll('svg > text, svg > g > text')].map(x => x.textContent).join(' ');
    const tapEl = async el => { if (el) d.tap(c, el, el.getBoundingClientRect()); await sleep(60); return !!el; };
    const pick = async v => { const bt = [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].find(x => x.dataset.cv === String(v)); if (bt) bt.click(); await sleep(80); return !!bt; };
    const picks = () => [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].map(x => x.dataset.cv);
    set({ start: '3:25', end: '4:10' }, { text: 'How long is it from 3:25 to 4:10?', ans: [], gives: [] }); await sleep(60);
    out.s1 = [c.s.tr.st, /Step 1 of 3: tap where the first jump lands/.test(card()), c.v.box.querySelectorAll('[data-hit="m"]').length > 5, picks().length, !/eq-a">[^<]/.test(c.v.mrow.innerHTML), (d.tryTarget(c) || { dataset: {} }).dataset.m];
    let n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-hit="m"][data-m="230"]'));
    out.w1 = [c.s.tr.st, msgs.length > n0 ? msgs[msgs.length - 1] : ''];
    await tapEl(d.tryTarget(c)); out.s2 = [c.s.tr.st, /Step 2 of 3: tap the end time/.test(card()), d.summary(c).hops.length];
    n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-hit="m"][data-m="245"]')); out.w2 = [c.s.tr.st, msgs.length > n0];
    await tapEl(d.tryTarget(c)); await sleep(60); out.s3 = [c.s.tr.st, /Step 3 of 3: pick the total/.test(card()), d.summary(c).hops.length, picks().join(',')];
    n0 = msgs.length; await pick(85); out.pw = [c.s.tr.done, msgs.length > n0];
    await pick(45); out.pr = [c.s.tr.done, /Yes!/.test(card()), /3:25 to 4:10 is 45 minutes\./.test(card()), c.v.mrow.innerHTML.includes('>45 min</span>'), d.shows(c).includes('45 minutes')];
    set({ start: '3:45', end: '4:25' }, { text: 'A film starts at 3:45. It lasts 40 minutes. What time does it end?', ans: [], gives: [] }); await sleep(60);
    out.e1 = [c.s.tr.st, (d.tryTarget(c) || { dataset: {} }).dataset.m, !/4:25/.test(card())];
    await tapEl(d.tryTarget(c)); await tapEl(d.tryTarget(c)); await sleep(60);
    out.e3 = [c.s.tr.st, /pick the end time/.test(card()), picks().includes('265')]; await pick(265); out.e3.push(c.s.tr.done, /The end time is 4:25\./.test(card()));
    set({ start: '08:10', end: '08:45' }, { text: 'The bus leaves at 08:10. It takes 35 minutes. What time does it arrive?', ans: [], gives: [] }); await sleep(60);
    out.one = [c.s.tr.st, /Step 1 of 2/.test(card()), (d.tryTarget(c) || { dataset: {} }).dataset.m];
    // no plan: the free line (tap to jump), the jumps add up
    set({ start: '3:25', end: '4:10' }, { text: 'True or false: 3:25 to 4:10 is 85 minutes.', ans: [], gives: [] }); await sleep(60);
    await tapEl(c.v.box.querySelector('[data-hit="m"][data-m="240"]')); await tapEl(c.v.box.querySelector('[data-hit="m"][data-m="250"]'));
    out.free = [!c.dplan, d.summary(c).free, d.summary(c).fj.join(','), /You got to the end!/.test(card())];
    c.toast = t0; c.dplan = null; c.reset(); await sleep(60);
    return out;
  }, [C]);
  ok(t.s1[0] === 1 && t.s1[1] && t.s1[2] && t.s1[3] === 0 && t.s1[4] && t.s1[5] === '240', `timeline Try it 3:25 to 4:10: step 1 card, the line tappable, no choices yet, the strip empty, the target 4:00 (${t.s1.join(', ')})`);
  ok(t.w1[0] === 1 && /o'clock/.test(t.w1[1]), `timeline Try it: a tap that is not the next o'clock stays on step 1 with a gentle toast (${t.w1.join(' | ')})`);
  ok(t.s2[0] === 2 && t.s2[1] && t.s2[2] === 1, `timeline Try it: a tap on 4:00 goes to step 2 and draws the first jump (${t.s2.join(', ')})`);
  ok(t.w2[0] === 2 && t.w2[1], `timeline Try it: a tap that is not the end gets a toast (${t.w2.join(', ')})`);
  ok(t.s3[0] === 3 && t.s3[1] && t.s3[2] === 2 && t.s3[3].split(',').includes('45'), `timeline Try it: a tap on 4:10 goes to step 3, both jumps, the choices (${t.s3.join(', ')})`);
  ok(!t.pw[0] && t.pw[1], `timeline Try it: "85" (an hour as 100 minutes) gets a toast, not done (${t.pw.join(', ')})`);
  ok(t.pr.every(Boolean), `timeline Try it: 45 min is right: "Yes!", the answer in the strip (${t.pr.join(', ')})`);
  ok(t.e1[0] === 1 && t.e1[1] === '240' && t.e1[2] && t.e3.every(Boolean), `timeline Try it the end time: 4:25 hidden, tap 4:00, tap 4:25, pick 4:25 (${[t.e1, t.e3].join(' / ')})`);
  ok(t.one[0] === 2 && t.one[1] && t.one[2] === '525', `timeline Try it one jump (08:10 + 35 min): Step 1 of 2, tap 08:45 (${t.one.join(', ')})`);
  ok(t.free[0] && t.free[1] && t.free[2] === '240,250' && t.free[3], `timeline no plan: the free line, two taps jump to the end (${t.free.join(', ')})`);
  ok(!p.errs.length, `timeline plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
  // the jumps animate in Show me (Web Animations, the arc draws, a ball rides it); with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'timeline');
    const a = await o.p.evaluate(async ([C]) => {
      const c = eval(C)('timeline'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init({ k: 'timeline', start: '3:25', end: '4:10', ticks: 5 }, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'How long is it from 3:25 to 4:10?', ans: [], gives: [] }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(120);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(250);
      // the hop runs on animation frames (AwsajHop: .hop-ball rides the arc as it draws); the other parts fade in (Web Animations)
      const arc = c.v.box.querySelector('.tl-arc');
      const mid = { anims: document.getAnimations().length, hop: !!c.hop, ball: !!c.v.box.querySelector('.hop-ball'), drawing: !!(arc && arc.style.strokeDashoffset && +arc.style.strokeDashoffset > 0) };
      await sleep(2600);
      const fin = { anims: document.getAnimations().filter(x => x.playState === 'running').length, ball: !!c.v.box.querySelector('.hop-ball'), arcs: c.v.box.querySelectorAll('.tl-arc').length, lab: [...c.v.box.querySelectorAll('.tl-lab')].map(x => getComputedStyle(x).opacity).join(',') };
      if (nx()) nx().click(); await sleep(120);
      const all = { anims: document.getAnimations().length, hop: !!c.hop, arcs: c.v.box.querySelectorAll('.tl-arc').length, last: !!c.s.all };
      return { sw: !!sw, mid, fin, all };
    }, [C]);
    const tag = `timeline Show me${rm ? ' (reduced motion)' : ''}`;
    if (!rm) {
      ok(a.sw && a.mid.hop && a.mid.ball && a.mid.drawing, `${tag}: the first jump plays (the arc drawing itself, the ball on it) (${JSON.stringify(a.mid)})`);
      ok(a.fin.anims === 0 && !a.fin.ball && a.fin.arcs === 1 && a.fin.lab === '1', `${tag}: then it rests: one arc, its label shown (${JSON.stringify(a.fin)})`);
    } else {
      ok(a.sw && a.mid.anims === 0 && !a.mid.hop && !a.mid.ball && !a.mid.drawing && a.all.anims === 0 && !a.all.hop && a.all.arcs === 2 && a.all.last, `${tag}: nothing moves, each step shows at once (${JSON.stringify([a.mid, a.all])})`);
    }
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

// ---------------------------------------------------------------- 16. Side and top view: Show me plans, Try it, the walk animated
async function topviewDemo(b) {
  if (!KEYS.includes('topview')) return;
  console.log('16. Side and top view Show me plans (position words, in front / behind, maps, side vs top, plan vs model), Try it, the walk animated');
  const { ctx, p } = await open(b); await tool(p, 'topview');
  const T = (items, cols, rows, o = {}) => Object.assign({ k: 'topview', items, cols, rows, view: 'side' }, o);
  const FARM = [[0, 1, 'fence'], [1, 1, 'hay'], [3, 2, 'tree'], [3, 1, 'cow'], [0, 1, 'sheep'], [1, 1, 'hen'], [2, 0, 'dog']];
  const MAP = [[1, 4, 'parking lot'], [3, 4, 'garden'], [0, 3, 'road'], [3, 3, 'road'], [1, 2, 'school'], [2, 2, 'playground'], [2, 0, 'soccer field']];
  const SHOP = T([[0, 2, 'house'], [2, 0, 'shop'], [4, 2, 'palms'], [6, 0, 'school']], 7, 3, { view: 'both', route: [[0, 1], [1, 1], [2, 1], [3, 1], [4, 1], [5, 1], [6, 1]] });
  // [text, hidden answer, set-up, want: { kind, look, n, word (the picture's word), last (the sentence), eq } or null (no plan)]
  const CASES = [
    // the three audit bugs: Show me used a word the problem does not (the grid said "in front of")
    ['Circle the ball under the table.', '', T([[1, 1, 'table'], [1, 0, 'ball']], 3, 2, { words: true }), { kind: 'pos', look: 'A', n: 3, word: 'under', last: 'The ball is under the table.', eq: 'under' }],
    ['Circle the cat under the table.', '', T([[1, 1, 'table'], [1, 1, 'cat']], 3, 3, { words: true }), { kind: 'pos', look: 'A', n: 3, word: 'under', last: 'The cat is under the table.', eq: 'under' }],
    ['I DoVisualize from different positions Find the bird. Explain: can Sara see it? Ali seesSara sees', "Ali: The bird is next to the tree. Sara: I can't see the bird.", T([[1, 1, 'tree'], [1, 0, 'bird']], 3, 3, { from: 'front', words: true }), { kind: 'pos', look: 'A', n: 3, word: 'next to', last: 'The bird is next to the tree.', eq: 'next to' }],
    ['Circle the tree next to the house.', '', T([[1, 1, 'house'], [2, 1, 'tree'], [0, 0, 'tree']], 3, 2, { words: true }), { kind: 'pos', look: 'A', n: 3, word: 'next to', last: 'The tree is next to the house.', eq: 'next to' }],
    // the problem's own words: "inside", "on top of"
    ['Show the sheep inside the fence.', '', T(FARM, 4, 3, { copy: true, words: true }), { kind: 'pos', look: 'A', n: 3, word: 'in', wd: 'inside', last: 'The sheep is inside the fence.', eq: 'inside' }],
    ['Show the hen on top of the hay.', '', T(FARM, 4, 3, { copy: true, words: true }), { kind: 'pos', look: 'A', n: 3, word: 'on', wd: 'on top of', last: 'The hen is on top of the hay.', eq: 'on top of' }],
    // B: in front of / behind, with the eye
    ['Circle the teddy in front of the log.', '', T([[1, 1, 'log'], [1, 0, 'teddy']], 3, 3, { from: 'front', words: true }), { kind: 'pos', look: 'B', n: 3, word: 'in front of', last: 'The teddy is in front of the log.', eq: 'in front of', eye: true }],
    ['Circle the cat behind the tree.', '', T([[1, 1, 'tree'], [1, 2, 'cat']], 3, 3, { words: true }), { kind: 'pos', look: 'B', n: 3, word: 'behind', last: 'The cat is behind the tree.', eq: 'behind', eye: true }],
    // C: a route and a map from above
    ['Start at the house. Find what you pass first.', '', SHOP, { kind: 'route', n: 3, last: 'The first place is the shop.', eq: 'shop', walk: true }],
    ["Show the trees, ducks, wolf, then Grandma's house.", '', T([[0, 0, 'house'], [2, 0, 'forest'], [4, 0, 'ducks'], [6, 0, 'wolf'], [8, 0, 'Grandma']], 9, 1, { view: 'both', route: [[0, 0], [8, 0]] }), { kind: 'route', n: 5, last: "Stop at Grandma's house.", eq: 'Grandma', walk: true }],
    ['Circle the place next to the parking lot, at its side.', '', T(MAP, 4, 5, { view: 'both', words: true }), { kind: 'map', n: 3, last: 'The garden is next to the parking lot.', eq: 'garden' }],
    // D: from the side and from above
    ['A bird looks down. Circle the table seen from above.', '', T([[1, 1, 'table'], [1, 1, 'plate'], [2, 1, 'plate']], 3, 3, { view: 'both' }), { kind: 'views', n: 2, last: 'We cannot see the legs.', eq: 'The table from above' }],
    ['Match each thing to its top view.', '', T([[0, 0, 'box'], [1, 0, 'ball']], 2, 1, { view: 'both' }), { kind: 'views', n: 3, last: 'From above, the ball is a circle.', eq: 'circle' }],
    // E: plan and model
    ['Compare the farms. Explain: same or different?', 'Different: the cow is next to the tree, not under the tree.', T(FARM, 4, 3, { copy: true, words: true }), { kind: 'copy', n: 3, last: 'The cow is in a different place. They are not the same.', eq: 'No' }],
    ['Compare the scenes: same or different?', 'Same: the tree, the house, the girl and the cat. Different: the car is next to the tree, not in front of the house.', T([[0, 1, 'girl'], [1, 1, 'house'], [2, 1, 'tree'], [2, 2, 'cat'], [1, 0, 'car']], 3, 3, { copy: true, words: true }), { kind: 'copy', n: 3, last: 'The car is in a different place.', eq: 'No' }],
    ['Show the same tower.', '', T([[1, 0, 'red cube'], [1, 0, 'blue cube'], [1, 0, 'yellow cube']], 3, 3, { copy: true, words: true }), { kind: 'copy', n: 3, last: 'Put the yellow cube on top.', eq: 'yellow' }],
    // no plan: the problem gives no place word Show me can trust, or its points of view disagree
    ['Find things on the map.', '', T(MAP, 4, 5, { view: 'both' }), null],
    ['Find the giraffe. Explain where it is.', '', T([[1, 1, 'log'], [1, 0, 'giraffe']], 3, 3, { from: 'front', words: true }), null],
    ['Find the camel. Explain what Ali and Sara see.', 'Ali: The camel is in front of the log. Sara: The camel is behind the log.', T([[1, 1, 'log'], [1, 0, 'camel']], 3, 3, { from: 'front', words: true }), null],
    ['Show the same scene.', '', T(FARM, 4, 3, { copy: true, words: true }), null],
    // what moved is never a guess: no answer naming it, no plan
    ['Compare the 2 farms. Circle what is different.', '', T(FARM, 4, 3, { copy: true, words: true }), null],
  ];
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.topview, P = { text, ex: TK.probExpr(text), ans: [], gives: [], answer };
      const S0 = d.init(cfg, {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const says = plan.steps.map(st => txt(st.say)), L = pics[pics.length - 1], F = pics[0];
      return { plan: true, kind: plan.kind, look: plan.look, n: says.length, says, last: says[says.length - 1], eq0: txt(plan.eq(false)), eq1: txt(plan.eq(true)),
        w: L.w || null, wd: L.wd || null, eye: !!L.eye, sel0: F.sel || null, show0: F.show || null, walk: pics.some(V => V.o && V.o.walk != null) && L.o && L.o.walk > 0,
        dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), contra: c._tv && c._tv.R ? c._tv.R.w : null };
    }, [text, answer, cfg]);
    const tag = `topview "${text.slice(0, 46)}"`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan (the free tool)`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind && (!want.look || r.look === want.look), `${tag}: ${want.kind}${want.look ? ', look ' + want.look : ''} (${r.kind}, ${r.look})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(!r.dots, `${tag}: no double full stops`);
    ok(r.eq1.includes(want.eq) && (want.kind === 'views' || !r.eq0.includes(want.eq) || want.eq === 'The table from above'), `${tag}: the strip shows "${want.eq}" only at the end ("${r.eq0}" -> "${r.eq1}")`);
    if (want.word) {
      ok(r.w === want.word && (r.wd || r.w) === (want.wd || want.word), `${tag}: the picture shows the problem's word "${want.wd || want.word}" (${r.w} / ${r.wd})`);
      // never contradict the problem: no other place word in any step
      const other = ['under', 'on top', 'next to', 'in front of', 'behind', 'inside'].filter(x => !(want.wd || want.word).includes(x) && !(want.word === 'in' && x === 'inside'));
      ok(!r.says.some(x => other.some(o => new RegExp(`\\bis ${o}\\b`).test(x))), `${tag}: no step says another place word (${r.says.join(' / ').slice(0, 200)})`);
      ok(r.show0 === 'y' || r.sel0 == null, `${tag}: the first step shows only the ${'Y'} thing, no word picked yet`);
    }
    if (want.eye) ok(r.eye, `${tag}: the eye shows where we look from`);
    if (want.walk) ok(r.walk, `${tag}: the walker moves along the route`);
    ok(r.anim, `${tag}: each step after the first animates from the step before`);
  }
  // Try it on the live tool: drag the ball to the drop zones (wrong -> a gentle toast), then pick the sentence; a map tap
  const t = await p.evaluate(async ([C, T1, T2]) => {
    const c = eval(C)('topview'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {}, msgs = [];
    const t0 = c.toast; c.toast = m => { msgs.push(m); t0(m); };
    const set = (cfg, P) => { const S = d.init(cfg, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); };
    const card = () => [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' ');
    const tapEl = async el => { if (el) d.tap(c, el, el.getBoundingClientRect()); await sleep(60); return !!el; };
    set(T1, { text: 'Circle the ball under the table.', ans: [], gives: [], answer: '' }); await sleep(60);
    const zones = [...c.v.box.querySelectorAll('[data-zone]')].map(z => z.dataset.zone);
    out.s1 = [c.s.tr.st, /Step 1 of 2/.test(card()), zones.join(','), !!c.v.box.querySelector('[data-drag]'), !c.v.box.querySelector('[data-chip]'), (d.tryTarget(c) || { dataset: {} }).dataset.zone];
    let n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-zone="on"]'));
    out.w1 = [c.s.tr.st, msgs.length > n0 ? msgs[msgs.length - 1] : ''];
    // a real drag (the mouse, below): the ball follows the finger, drops on "under"
    const dr = c.v.box.querySelector('[data-drag]'), zr = c.v.box.querySelector('[data-zone="under"]');
    if (dr && zr) { const a = dr.getBoundingClientRect(), z = zr.getBoundingClientRect(); out.drag = [a.left + a.width / 2, a.top + a.height / 2, z.left + z.width / 2, z.top + z.height / 2]; }
    c.toast = t0; window.__tvMsgs = msgs;
    return out;
  }, [C, T([[1, 1, 'table'], [1, 0, 'ball']], 3, 2, { words: true }), SHOP]);
  let moved = false;
  if (t.drag) {
    const [x0, y0, x1, y1] = t.drag; await p.mouse.move(x0, y0); await p.mouse.down();
    for (let i = 1; i <= 10; i++) { await p.mouse.move(x0 + (x1 - x0) * i / 10, y0 + (y1 - y0) * i / 10); if (i === 5) moved = await p.evaluate(() => { const e = document.querySelector('[data-tool="topview"] [data-drag], [data-drag]'); return !!(e && /translate/.test((e.getAttribute('transform') || '') + (e.style.transform || ''))); }); }
    await p.mouse.up(); await p.waitForTimeout(150);
  }
  Object.assign(t, await p.evaluate(async ([C, T1, T2, moved]) => {
    const c = eval(C)('topview'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = {}, msgs = window.__tvMsgs || [];
    const t0 = c.toast; c.toast = m => { msgs.push(m); t0(m); };
    const set = (cfg, P) => { const S = d.init(cfg, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); };
    const card = () => [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' ');
    const tapEl = async el => { if (el) d.tap(c, el, el.getBoundingClientRect()); await sleep(60); return !!el; };
    let n0;
    out.dropped = c.s.tr.st === 2;
    if (c.s.tr.st === 1) await tapEl(d.tryTarget(c));
    out.s2 = [c.s.tr.st, /Step 2 of 2/.test(card()), c.v.box.querySelectorAll('[data-chip]').length, (d.tryTarget(c) || { dataset: {} }).dataset.chip, moved, out.dropped];
    n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-chip="on"]')); out.w2 = [c.s.tr.done, msgs.length > n0];
    await tapEl(c.v.box.querySelector('[data-chip="under"]'));
    out.s3 = [c.s.tr.done, /Yes!/.test(card()), d.shows(c).includes('under'), c.v.mrow.textContent.includes('under')];
    // a route: tap the place you pass first
    set(T2, { text: 'Start at the house. Find what you pass first.', ans: [], gives: [], answer: '' }); await sleep(60);
    out.r1 = [d.summary(c).tryKind, /Tap the place you pass first/.test(card()), (d.tryTarget(c) || { dataset: {} }).dataset.it];
    n0 = msgs.length; await tapEl(c.v.box.querySelector('[data-it="3"]')); out.r2 = [c.s.tr.done, msgs.length > n0];
    await tapEl(d.tryTarget(c)); out.r3 = [c.s.tr.done, /Yes!/.test(card())];
    // no plan: the free tool
    set(T1, { text: 'Find the ball. Talk about it.', ans: [], gives: [], answer: '' }); await sleep(60);
    out.free = [!c.dplan, d.summary(c).tryKind];
    c.toast = t0; c.dplan = null; c.reset(); await sleep(60);
    return out;
  }, [C, T([[1, 1, 'table'], [1, 0, 'ball']], 3, 2, { words: true }), SHOP, moved]));
  ok(t.s1[0] === 1 && t.s1[1] && t.s1[2].split(',').includes('under') && t.s1[2].split(',').length >= 2 && t.s1[3] && t.s1[4] && t.s1[5] === 'under', `topview Try it: step 1 card, dashed drop zones (${t.s1[2]}), the ball to drag, no word chips yet, the target "under" (${t.s1.join(', ')})`);
  ok(t.w1[0] === 1 && /Look again/.test(t.w1[1]), `topview Try it: a drop on "on" stays on step 1 with a gentle toast (${t.w1.join(' | ')})`);
  ok(t.s2[0] === 2 && t.s2[1] && t.s2[2] >= 3 && t.s2[3] === 'under', `topview Try it: the ball dropped under the table goes to step 2, the sentence chips (${t.s2.join(', ')})`);
  ok(t.s2[4] && t.s2[5], `topview Try it: the ball follows the finger while it is dragged, and a drop on "under" counts (${t.s2.slice(4).join(', ')})`);
  ok(!t.w2[0] && t.w2[1], `topview Try it: the chip "on" gets a toast, not done (${t.w2.join(', ')})`);
  ok(t.s3.every(Boolean), `topview Try it: "under" is right: "Yes!", the word in the strip (${t.s3.join(', ')})`);
  ok(t.r1[0] === 'tap' && t.r1[1] && t.r1[2] === '1' && !t.r2[0] && t.r2[1] && t.r3.every(Boolean), `topview Try it route: tap the shop (a wrong tap gets a toast) (${[t.r1, t.r2, t.r3].join(' / ')})`);
  ok(t.free[0] && t.free[1] === 'free', `topview no plan: the free tool (${t.free.join(', ')})`);
  ok(!p.errs.length, `topview plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
  // the walker walks in Show me (Web Animations); things glide and fade in; with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'topview');
    const a = await o.p.evaluate(async ([C, cfg]) => {
      const c = eval(C)('topview'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init(cfg, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'Start at the house. Find what you pass first.', ans: [], gives: [], answer: '' }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(120);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(300);
      const wk = c.v.box.querySelector('[data-id="walker"]');
      const mid = { anims: document.getAnimations().filter(x => x.playState === 'running').length, walker: !!wk, walking: !!(wk && wk.getAnimations().some(x => x.playState === 'running')) };
      await sleep(2600);
      const fin = { anims: document.getAnimations().filter(x => x.playState === 'running').length };
      if (nx()) nx().click(); await sleep(120);
      const all = { anims: document.getAnimations().filter(x => x.playState === 'running').length, last: !!c.s.all || !nx() };
      return { sw: !!sw, mid, fin, all };
    }, [C, SHOP]);
    const tag = `topview Show me${rm ? ' (reduced motion)' : ''}`;
    if (!rm) {
      ok(a.sw && a.mid.walker && a.mid.walking, `${tag}: the walker walks along the road (${JSON.stringify(a.mid)})`);
      ok(a.fin.anims === 0, `${tag}: then it rests (${JSON.stringify(a.fin)})`);
    } else ok(a.sw && a.mid.anims === 0 && !a.mid.walking && a.all.anims === 0, `${tag}: nothing moves, each step shows at once (${JSON.stringify([a.mid, a.all])})`);
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

// ---------------------------------------------------------------- 17. Thermometer: Show me plans, Try it (drag the red line), the hops animated
async function thermometerDemo(b) {
  if (!KEYS.includes('thermometer')) return;
  console.log('17. Thermometer Show me plans (read by the mark value, colour to, warmer / colder, the difference, compare, below zero, a counting pattern), Try it, the hops animated');
  const { ctx, p } = await open(b); await tool(p, 'thermometer');
  const TH = (min, max, step, value, o = {}) => Object.assign({ k: 'thermometer', min, max, step, unit: '°C', value }, o);
  // [text, answer (as written), set-up, want: { kind, n, last, eq (the answer in the strip), lab } or null (no plan)]
  const CASES = [
    // the real g1-temperature problems (their words as the page gives them)
    ['Read the thermometer. 01020°C 1 mark = °C', '2 · 14 °C', TH(0, 20, 2, 14), { kind: 'read', n: 3, last: 'From 10, count on by 2: 12, 14. It is 14 °C.', eq: ['2', '14'], lab: 10 }],
    ['Read the thermometer. 01020304050°C It is °C.', '35 °C', TH(0, 50, 5, 35), { kind: 'read', n: 3, last: '35 is the mark halfway between 30 and 40. It is 35 °C.', eq: ['35'], lab: 10 }],
    ['Read the thermometer. 020406080100°C It is °C.', '70 °C', TH(0, 100, 10, 70), { kind: 'read', n: 3, last: 'It is 70 °C.', eq: ['70'], lab: 20 }],
    ['★Read the thermometer.', '', TH(0, 20, 1, 9), { kind: 'read', n: 3, last: 'From 5, count on by 1: 6, 7, 8, 9. It is 9 °C.', eq: ['9'], lab: 5 }],
    ['★Read the thermometer.', '', TH(0, 50, 10, 40), { kind: 'read', n: 2, last: 'The red line stops at 40. It is 40 °C.', eq: ['40'], lab: 10 }],
    ['Hamad says: “It is 35 °C.” Circle True or False. Explain. 010203040°C True False It is °C.', 'False. Each mark is 2. It is 38 °C.', TH(0, 40, 2, 38), { kind: 'read', n: 3, last: 'It is 38 °C. Not 35: False.', eq: ['False'] }],
    ['Reem says: “The red line is between 18 and 20, so it is 19 °C.” Circle True or False. 02468101214161820°C True False', 'True', TH(0, 20, 1, 19), { kind: 'read', n: 3, last: 'Reem is right: True.', eq: ['True'], lab: 2 }],
    ['Color the thermometer to show 30 °C. 01020304050°C', 'Red line to 30 °C', TH(0, 50, 5, 30), { kind: 'color', n: 2, last: 'Start at the bulb. Color up to 30.', eq: [] }],
    ['Color the thermometer to show 45 °C. 01020304050°C', 'Red line to 45 °C', TH(0, 50, 5, 45), { kind: 'color', n: 3, last: 'Color up to 45.', eq: [] }],
    ['It is 12 °C. It gets 5 °C warmer. Find the new temperature. °C', '17 °C', TH(0, 20, 1, 12, { value2: 5 }), { kind: 'change', n: 3, last: 'Go up 5 marks: 13, 14, 15, 16, 17. It is 17 °C.', eq: ['17'] }],
    ['It is 17 °C. It gets 3 °C colder. Find the new temperature. °C', '14 °C', TH(10, 20, 1, 17, { value2: -3 }), { kind: 'change', n: 3, last: 'Go down 3 marks: 16, 15, 14. It is 14 °C.', eq: ['14'] }],
    ['It is 32 °C in Doha. It is 14 °C in London. How much warmer is Doha?', '', TH(0, 40, 2, 14, { value2: 18 }), { kind: 'diff', n: 3, last: '6 + 12 = 18.', eq: ['18'] }],
    ['Which is warmer? Circle A or B. 0102030°CA0102030°CB', 'B (24 °C is warmer than 18 °C)', TH(0, 30, 2, 24), { kind: 'cmp', n: 2, last: 'B is warmer.', eq: ['B'] }],
    ['Which temperature is the coldest? Circle it. a) 25 °Cb) 9 °Cc) 31 °C', 'b) 9 °C', TH(0, 40, 5, 9), { kind: 'cmp', n: 2, last: 'b) 9 °C is the coldest.', eq: ['b) 9 °C'] }],
    ['Which is greater, 25 or 18?', '', TH(0, 30, 1, 25), { kind: 'cmp', n: 2, last: '25 is greater.', eq: ['25'] }],
    ['10, 20, 30, , 50 10203050', '', TH(0, 50, 10, 40), { kind: 'seq', n: 2, last: '30 and 10 more is 40.', eq: ['40'] }],
    // Grade 4: below zero (G), and a change across 0
    ['Which is colder, −2 °C or −5 °C?', '', TH(-10, 5, 1, -5), { kind: 'cmp', n: 2, last: '−5 is less than −2.', eq: ['−5'] }],
    ['It is 3 °C. It gets 5 °C colder. Find the new temperature.', '−2 °C', TH(-10, 10, 1, 3, { value2: -5 }), { kind: 'change', n: 3, last: 'Go down 5 marks: 2, 1, 0, −1, −2. It is −2 °C.', eq: ['−2'] }],
    // no plan: the plan would not land on the problem's answer, or the problem does not say
    ['Read the thermometer.', '15 °C', TH(0, 20, 2, 14), null],
    ['Which is warmer? Circle A or B.', '', TH(0, 30, 2, 24), null],
    ['It is 12 °C. It gets 5 °C colder. Find the new temperature.', '', TH(0, 20, 1, 12, { value2: 5 }), null],
    ['It is 32 °C in Doha. It is 14 °C in London. How much warmer is Doha?', '20 °C', TH(0, 40, 2, 14, { value2: 18 }), null],
    ['Hamad says: “It is 38 °C.” Circle True or False.', 'False', TH(0, 40, 2, 38), null],
    ['Color the thermometer to show 25 °C.', '', TH(0, 50, 5, 30), null],
    ['Draw a picture of a hot day.', '', TH(0, 50, 5, 30), null],
  ];
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.thermometer, P = { text, ex: TK.probExpr(text), ans: (answer.match(/[−-]?\d+(?:\.\d+)?/g) || []).map(x => +x.replace('−', '-')), gives: [], answer };
      const S0 = d.init(cfg, {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const says = plan.steps.map(st => txt(st.say)), F = pics[0], L = pics[pics.length - 1];
      const eqA = on => { const e = document.createElement('div'); e.innerHTML = plan.eq(on); return [...e.querySelectorAll('.eq-a')].map(x => x.textContent); };
      const echo = (() => { const e = document.createElement('div'); e.innerHTML = plan.steps[plan.steps.length - 1].say; const x = e.querySelector('.dm-echo'); return x ? x.textContent.replace(/^\s*Class echo\s*/, '').trim() : ''; })();
      // nothing gives the answer away before its step: no readout, no blue answer in the words, the hidden label stays hidden
      const early = pics.slice(0, -1).some(V => V.ro != null || V.box || (V.dif && V.dif.sum)) || plan.steps.slice(0, -1).some(st => /dm-a/.test(st.say) && !/1 mark =/.test(txt(st.say)));
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0: eqA(false), eq1: eqA(true), lab: L.sc && L.sc.lab, early, echo,
        dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), roLast: L.ro != null || !!L.box || L.level != null || !!(L.dif && L.dif.sum) };
    }, [text, answer, cfg]);
    const tag = `thermometer "${text.slice(0, 46)}" (${cfg.value}${cfg.value2 != null ? ', ' + cfg.value2 : ''})`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind, `${tag}: ${want.kind} (${r.kind})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(r.echo && r.echo.split(/[.!?]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is plain, at most 7 words a chunk ("${r.echo}")`);
    ok(!r.dots, `${tag}: no double full stops`);
    ok(!r.eq0.length && JSON.stringify(r.eq1) === JSON.stringify(want.eq), `${tag}: the strip's answer boxes are empty, then ${JSON.stringify(want.eq)} in blue (${JSON.stringify(r.eq0)} -> ${JSON.stringify(r.eq1)})`);
    ok(!r.early && r.roLast, `${tag}: the answer shows only at the last step`);
    if (want.lab) ok(r.lab === want.lab, `${tag}: labels every ${want.lab} (${r.lab})`);
    ok(r.anim, `${tag}: each step after the first animates from the step before`);
  }
  // Try it on the live tool: colour to 45 by dragging the round handle (a gentle hint at 40), read by picking, tap the warmer one,
  // the difference (two drags, then the total), no plan: the free red line
  const cfgP = async (cfg, P) => p.evaluate(async ([C, cfg, P]) => {
    const c = eval(C)('thermometer'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
    const S = d.init(cfg, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
    c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); await sleep(80);
    window.__thMsgs = []; if (!c.__t0) { c.__t0 = c.toast; c.toast = m => { window.__thMsgs.push(m); c.__t0(m); }; }
    return d.summary(c);
  }, [C, cfg, P]);
  // the screen point of a value on the scale (the handle's x)
  const ptOf = v => p.evaluate(([C, v]) => {
    const c = eval(C)('thermometer'), sv = c.svg(), m = sv.getScreenCTM(), H = c._tryH, cd = c._tryCd || { h: 0 }, yb = H - 124 - cd.h, yt = 52, s = c.s;
    const g = sv.querySelector('[data-drag] circle'), x = +g.getAttribute('cx') + (c.W - 440) / 2, y = yb - (v - s.min) / (s.max - s.min) * (yb - yt);
    return [m.a * x + m.e, m.d * y + m.f];
  }, [C, v]);
  const handleAt = () => p.evaluate(([C]) => { const el = eval(C)('thermometer').v.box.querySelector('[data-drag] circle'); if (!el) return null; const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, [C]);
  const drag = async v => { const a = await handleAt(); const z = await ptOf(v); if (!a) return false; await p.mouse.move(a[0], a[1]); await p.mouse.down(); await p.mouse.move(a[0], a[1] - 30); for (let i = 1; i <= 8; i++) await p.mouse.move(a[0], a[1] - 30 + (z[1] - a[1] + 30) * i / 8); await p.mouse.up(); await p.waitForTimeout(120); return true; };
  const state = () => p.evaluate(([C]) => { const c = eval(C)('thermometer'), d = c.def; return Object.assign(d.summary(c), { card: [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' '), strip: c.v.mrow.textContent, msgs: (window.__thMsgs || []).slice(), picks: [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].map(x => x.dataset.cv) }); }, [C]);
  const pick = v => p.evaluate(async ([C, v]) => { const c = eval(C)('thermometer'); const bt = [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].find(x => x.dataset.cv === String(v)); if (bt) bt.click(); await new Promise(r => setTimeout(r, 100)); return !!bt; }, [C, v]);
  const tapTh = i => p.evaluate(async ([C, i]) => { const c = eval(C)('thermometer'), el = c.v.box.querySelector(`[data-th="${i}"]`); if (el) c.def.tap(c, el, el.getBoundingClientRect()); await new Promise(r => setTimeout(r, 80)); return !!el; }, [C, i]);
  // colour to 45
  let s0 = await cfgP(TH(0, 50, 5, 45), { text: 'Color the thermometer to show 45 °C.', ans: [45], gives: [], answer: 'Red line to 45 °C' });
  let st = await state();
  const c1 = [s0.kind, /Step 1 of 1: Drag the top of the red line up to 45/.test(st.card), !!(await handleAt()), !/45 °C/.test(st.card.replace('up to 45', ''))];
  await drag(40); const w1 = await state();
  await drag(45); const r1 = await state();
  ok(c1[0] === 'color' && c1[1] && c1[2], `thermometer Try it colour to 45: the step card and the round handle (${c1.join(', ')})`);
  ok(!w1.done && w1.lv === 40 && w1.hint === '40 is close. Go up 1 more mark.' && /40 is close\. Go up 1 more mark\./.test(w1.card), `thermometer Try it: a drag to 40 snaps to the mark and gets a gentle hint (${w1.lv}, "${w1.hint}")`);
  ok(r1.done && r1.lv === 45 && /Yes!/.test(r1.card) && !r1.hint, `thermometer Try it: a drag to 45 is right: "Yes!" (${r1.lv}, ${r1.done})`);
  // read: pick the mark value (a wrong pick gets a toast), then the temperature
  s0 = await cfgP(TH(0, 20, 2, 14), { text: 'Read the thermometer. 01020°C 1 mark = °C', ans: [2, 14], gives: [], answer: '2 · 14 °C' });
  st = await state();
  const p1 = [st.pick, st.picks.join(','), /Step 1 of 2/.test(st.card), !/14 °C/.test(st.card)];
  await pick(1); const pw = await state(); await pick(2); const p2 = await state(); await pick(14); const p3 = await state();
  ok(p1[0] === 'mark' && p1[1].split(',').includes('2') && p1[2] && p1[3], `thermometer Try it read: step 1 picks the mark value, no answer shown (${p1.join(' | ')})`);
  ok(pw.st === 1 && pw.msgs.length > 0, `thermometer Try it read: "1 mark = 1" gets a toast, stays on step 1 (${pw.msgs.join(' | ')})`);
  ok(p2.st === 2 && p2.pick === 'read' && p2.picks.includes('14') && p3.done && /Yes!/.test(p3.card) && /14/.test(p3.strip), `thermometer Try it read: step 2 picks 14 °C, done, the strip shows it (${p2.st}, ${p2.picks}, ${p3.done})`);
  // compare: tap the warmer one
  s0 = await cfgP(TH(0, 30, 2, 24), { text: 'Which is warmer? Circle A or B.', ans: [24, 18], gives: [], answer: 'B (24 °C is warmer than 18 °C)' });
  await tapTh(0); const t1 = await state(); await tapTh(1); const t2 = await state();
  ok(s0.kind === 'cmp' && !t1.done && /Look again/.test(t1.hint) && t2.done && /Yes!/.test(t2.card), `thermometer Try it compare: A gets a hint, B is right (${t1.hint} / ${t2.done})`);
  // the difference: drag 14 -> 20, 20 -> 32, pick 18
  s0 = await cfgP(TH(0, 40, 2, 14, { value2: 18 }), { text: 'It is 32 °C in Doha. It is 14 °C in London. How much warmer is Doha?', ans: [], gives: [], answer: '' });
  await drag(20); const d1 = await state(); await drag(32); const d2 = await state(); await pick(18); const d3 = await state();
  ok(s0.kind === 'diff' && d1.st === 2 && d2.st === 3 && d2.pick === 'diff' && d3.done, `thermometer Try it difference: drag to the ten, drag on, pick 18 (${d1.st}, ${d2.st}, ${d2.pick}, ${d3.done})`);
  // colder: drag down 3 marks
  s0 = await cfgP(TH(10, 20, 1, 17, { value2: -3 }), { text: 'It is 17 °C. It gets 3 °C colder. Find the new temperature.', ans: [14], gives: [], answer: '14 °C' });
  await drag(15); const k1 = await state(); await drag(14); const k2 = await state();
  ok(s0.kind === 'change' && !k1.done && /15 is close\. Go down 1 more mark\./.test(k1.hint) && k2.done, `thermometer Try it colder: 15 gets "Go down 1 more mark", 14 is right (${k1.hint} / ${k2.done})`);
  // no plan: the free red line
  s0 = await cfgP(TH(0, 50, 5, 30), { text: 'Draw a picture of a hot day.', ans: [], gives: [], answer: '' });
  await drag(25); const f1 = await state();
  ok(s0.free && f1.lv === 25 && /25 °C/.test(f1.card), `thermometer no plan: the free thermometer, the red line drags to 25 (${f1.lv})`);
  ok(!p.errs.length, `thermometer plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await p.evaluate(([C]) => { const c = eval(C)('thermometer'); if (c.__t0) c.toast = c.__t0; c.dplan = null; c.reset(); }, [C]);
  await ctx.close();
  // the hops draw themselves and the red line slides in Show me (Web Animations); with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'thermometer');
    const a = await o.p.evaluate(async ([C]) => {
      const c = eval(C)('thermometer'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init({ k: 'thermometer', min: 10, max: 20, step: 1, value: 17, value2: -3, unit: '°C' }, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'It is 17 °C. It gets 3 °C colder. Find the new temperature.', ans: [14], gives: [], answer: '14 °C' }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(120);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(150);
      if (nx()) nx().click(); await sleep(200);
      const run = () => document.getAnimations().filter(x => x.playState === 'running');
      const liq = c.v.box.querySelector('.th-liq'), arc = c.v.box.querySelector('.th-hop .th-arc');
      const mid = { anims: run().length, liq: !!(liq && liq.getAnimations().length), arc: !!(arc && arc.getAnimations().length), hops: c.v.box.querySelectorAll('.th-hop').length, last: !!c.s.all };
      await sleep(2800);
      const fin = { anims: run().length };
      return { sw: !!sw, mid, fin };
    }, [C]);
    const tag = `thermometer Show me${rm ? ' (reduced motion)' : ''}`;
    if (!rm) {
      ok(a.sw && a.mid.anims > 0 && a.mid.liq && a.mid.arc && a.mid.hops >= 1 && a.mid.last, `${tag}: the hops down the tube draw themselves and the red line slides down (${JSON.stringify(a.mid)})`);
      ok(a.fin.anims === 0, `${tag}: then it rests (${JSON.stringify(a.fin)})`);
    } else ok(a.sw && a.mid.anims === 0 && a.mid.hops >= 1 && a.mid.last, `${tag}: nothing moves, each step shows at once (${JSON.stringify(a.mid)})`);
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

// ---------------------------------------------------------------- 18: Symmetry (tools audit 18-19 Dec)
async function symmetryDemo(b) {
  if (!KEYS.includes('symmetry')) return;
  console.log('18. Symmetry: Show me plans (fold, count, draw, circle, sort, grid), the no-plan guard, Try it, the fold animated');
  const { ctx, p } = await open(b); await tool(p, 'symmetry');
  const SY = (shape, line) => ({ k: 'symmetry', shape, line: line || 'vertical' });
  const SH = (...shapes) => ({ k: 'symmetry', shapes });
  const GR = (cols, rows, line, at, cells) => ({ k: 'symmetry', grid: { cols, rows }, line, at, cells });
  const G11 = GR(8, 6, 'v', 4, [[1, 1], [2, 1], [3, 1], [3, 2], [2, 3], [3, 3], [3, 4]]);
  const CNT = 'Draw all the lines of symmetry. Write how many. lines';
  const CASES = [
    // the fold: Yes / No (g4 Check, Nouf's scalene right triangle, the rectangle's diagonal, the slanted line, Talal)
    ['Is the dashed line a line of symmetry?', 'Yes', SY('square'), { kind: 'yn', n: 3, last: 'They match. It is a line of symmetry: Yes.', eq: ['Yes'] }],
    ['Nouf drew a line in the middle. Is it a line of symmetry? Circle Yes or No. YesNo', 'Answer: No', SY('right triangle'), { kind: 'yn', n: 3, last: 'Not a match: No.', eq: ['No'] }],
    ['Is the dashed line a line of symmetry? Circle Yes or No. YesNo', 'Answer: No. A diagonal of a rectangle is not a line of symmetry: the halves do not match when we fold.', SY('rectangle', 'diagonal'), { kind: 'yn', n: 3, last: 'a corner sticks out and a gap shows. Not a match: No.', eq: ['No'] }],
    ['Is the dashed line a line of symmetry? Circle Yes or No. YesNo', 'Answer: No', SY('right triangle', 'slant'), { kind: 'yn', n: 3, last: 'Not a match: No.', eq: ['No'] }],
    ['Talal says: “The line cuts the shape into 2 equal parts, so it is a line of symmetry.” Explain why Talal is wrong. When I fold, the 2 parts do not .', 'Answer: match', SY('parallelogram'), { kind: 'yn', n: 3, last: 'The 2 parts do not match.', eq: ['match'] }],
    ['Does this triangle have a vertical line of symmetry? Circle Yes or No.', 'Yes', SY('triangle'), { kind: 'yn', n: 3, last: 'It is a line of symmetry: Yes.', eq: ['Yes'] }],
    // count the lines (the required table: square 4, rectangle 2, pentagon 5, hexagon 6, kite 1, trapezoid 1, parallelogram 0, equilateral 3)
    [CNT, 'Answer: 2 (1 vertical, 1 horizontal)', SY('rectangle'), { kind: 'count', n: 4, last: 'Fold corner to corner: corners stick out. In all, 2 lines.', eq: ['2'] }],
    [CNT, 'Answer: 4', SY('square'), { kind: 'count', n: 4, last: 'Fold corner to corner: 2 ways match. In all, 4 lines.', eq: ['4'] }],
    ['How many lines of symmetry does this pentagon have? Circle one. a) 1b) 2c) 4d) 5', 'Answer: d) 5', SY('pentagon'), { kind: 'count', n: 2, last: '5 lines.', eq: ['5'] }],
    [CNT, 'Answer: 6', SY('hexagon'), { kind: 'count', n: 3, last: '6 lines.', eq: ['6'] }],
    ['How many lines of symmetry does a kite have?', '1', SY('kite'), { kind: 'count', n: 3, last: '1 line.', eq: ['1'] }],
    ['How many lines of symmetry does this trapezoid have?', '1', SY('trapezoid'), { kind: 'count', n: 3, last: '1 line.', eq: ['1'] }],
    ['How many lines of symmetry does a parallelogram have?', '0', SY('parallelogram'), { kind: 'count', last: '0 lines.', eq: ['0'] }],
    ['How many lines of symmetry does an equilateral triangle have?', '3', SY('equilateral'), { kind: 'count', last: '3 lines.', eq: ['3'] }],
    ['How many lines of symmetry does a circle have?', 'so many', SY('circle'), { kind: 'count', n: 3, last: 'A circle has so many lines.', eq: ['so many'] }],
    ['How many lines of symmetry does a circle have?', 'infinitely many', SY('circle'), { kind: 'count', n: 3, last: 'A circle has infinitely many lines.', eq: ['infinitely many'] }],
    // draw the line
    ['Draw the line of symmetry.', 'Answer: 1 vertical line from the top vertex.', SY('triangle'), { kind: 'draw', n: 3, last: 'Draw the line: up-down, from the top corner down.', eq: ['up-down'] }],
    // sort the shapes: has a line, more than 1, a line on each
    ['Circle the shapes that have a line of symmetry. ABCDE', 'Answer: B, C and E', SH('right triangle', 'rectangle', 'arrow', 'parallelogram', 'octagon'), { kind: 'sort', n: 3, last: 'B, C and E have a line of symmetry.', eq: ['B, C and E'] }],
    ['Circle all the shapes with more than 1 line of symmetry. ABCD', 'Answer: B and D', SH('kite', 'square', 'arrow', 'hexagon'), { kind: 'sort', n: 3, last: 'B and D have more than 1.', eq: ['B and D'] }],
    ['Draw a line of symmetry on each shape. ABCD', 'Answer: A: any line through the center. B: vertical. C: any of 8 lines. D: vertical or horizontal.', SH('circle', 'trapezoid', 'octagon', 'rhombus'), { kind: 'sort', n: 3, last: 'A line on each shape.', eq: ['✓'] }],
    // the grid: copy the half, counting from the line (vertical, horizontal, diagonal), a shape's name
    ['Shade squares to make the shape symmetrical.', 'Answer: The mirror image on the right: each shaded square has a partner the same number of squares from the line (7 squares shaded).', G11, { kind: 'grid', n: 4, last: '3 from the line, so 3 on the other side. 7 squares copied.', eq: ['7'] }],
    ['Shade squares to make the pattern symmetrical.', 'Answer: The mirror image below the line: rows 5, 4, 4 and 3 (4 more squares).', GR(6, 6, 'h', 3, [[1, 0], [3, 2], [4, 1], [2, 1]]), { kind: 'grid', n: 4, last: '4 squares copied.', eq: ['4'] }],
    ['The mirror line is diagonal. Shade squares to make the pattern symmetrical.', 'Answer: Swap across the diagonal: (0, 2), (1, 3), (1, 5), (3, 4). Count squares across to the line, then the same down.', { k: 'symmetry', grid: { cols: 6, rows: 6 }, line: 'd', cells: [[3, 1], [2, 0], [5, 1], [4, 3]] }, { kind: 'grid', n: 4, last: '4 across to the line, so 4 down from the line. 4 squares copied.', eq: ['4'] }],
    ['Shade squares to make the pattern symmetrical.', 'Answer: (4, 1), (6, 2), (5, 3) counted from the left, top row 0: the same distance on the right of the line.', GR(8, 5, 'v', 4, [[3, 1], [1, 2], [2, 3]]), { kind: 'grid', n: 4, last: '3 squares copied.', eq: ['3'] }],
    ['Complete the shape. Count the squares.', 'Answer: the mirror on the right: vertices 1 and 2 squares right of the line; a T shape', GR(6, 6, 'v', 3, [[1, 1], [2, 1], [1, 2], [2, 2], [2, 3], [2, 4]]), { kind: 'grid', n: 3, last: 'It makes a T shape.', eq: ['T shape'] }],
    ['Complete the shape.', 'Answer: the mirror on the right: an I shape', GR(6, 6, 'v', 3, [[1, 1], [2, 1], [2, 2], [2, 3], [1, 4], [2, 4]]), { kind: 'grid', n: 3, last: 'It makes an I shape.', eq: ['I shape'] }],
    // no plan: not a symmetry question, or the plan would not land on the problem's own answer
    ['How many sides does a hexagon have?', '', SY('hexagon'), null],
    ['Which line is vertical? Circle. ABC', '', SY('rectangle'), null],
    ['Nouf drew a line in the middle. Is it a line of symmetry? Circle Yes or No.', 'Yes', SY('right triangle'), null],
    ['Is the dashed line a line of symmetry?', 'Yes', SY('rectangle', 'diagonal'), null],
    [CNT, 'Answer: 4', SY('rectangle'), null],
    [CNT, 'Answer: 1', SY('right triangle'), null],
    ['Circle the shapes that have a line of symmetry. ABCDE', 'Answer: A and D', SH('right triangle', 'rectangle', 'arrow', 'parallelogram', 'octagon'), null],
    ['Shade squares to make the shape symmetrical.', 'Answer: 5 squares shaded.', G11, null],
    ['Draw a picture of a butterfly.', '', SY('square'), null],
  ];
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.symmetry, P = { text, ex: TK.probExpr(text), ans: (answer.match(/\d+/g) || []).map(Number), gives: [], answer };
      const S0 = d.init(cfg, {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const says = plan.steps.map(st => txt(st.say)), L = pics[pics.length - 1];
      const eqA = on => { const e = document.createElement('div'); e.innerHTML = plan.eq(on); return [...e.querySelectorAll('.eq-a')].map(x => x.textContent); };
      const echo = (() => { const e = document.createElement('div'); e.innerHTML = plan.steps[plan.steps.length - 1].say; const x = e.querySelector('.dm-echo'); return x ? x.textContent.replace(/^\s*Class echo\s*/, '').trim() : ''; })();
      // nothing gives the answer away before its step: no readout, no tick, no blue answer in the words
      const early = pics.slice(0, -1).some(V => V.ro != null || V.done || V.res === 'match' && V.look !== 'one' || V.ring) || plan.steps.slice(0, -1).some(st => /dm-a/.test(st.say));
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0: eqA(false), eq1: eqA(true), early, echo,
        rhyme: false, dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), roLast: L.ro != null };
    }, [text, answer, cfg]);
    const tag = `symmetry "${text.slice(0, 40)}" (${cfg.shape || (cfg.shapes || []).join('/') || (cfg.grid ? cfg.grid.cols + 'x' + cfg.grid.rows + ' ' + cfg.line : '')}${cfg.line && cfg.shape ? ' ' + cfg.line : ''}, "${answer.slice(0, 20)}")`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind, `${tag}: ${want.kind} (${r.kind})`);
    if (want.n) ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(r.echo && r.echo.split(/[.!?]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is plain, at most 7 words a chunk ("${r.echo}")`);
    ok(!r.dots, `${tag}: no double full stops`);
    ok(!r.eq0.length && JSON.stringify(r.eq1) === JSON.stringify(want.eq), `${tag}: the strip's answer boxes are empty, then ${JSON.stringify(want.eq)} in blue (${JSON.stringify(r.eq0)} -> ${JSON.stringify(r.eq1)})`);
    ok(!r.early && r.roLast, `${tag}: the answer shows only at the last step`);
    ok(r.anim, `${tag}: each step after the first animates from the step before`);
  }
  // Try it on the live tool
  const cfgP = async (cfg, P) => p.evaluate(async ([C, cfg, P]) => {
    const c = eval(C)('symmetry'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
    const S = d.init(cfg, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
    c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); await sleep(80);
    window.__syMsgs = []; if (!c.__t0) { c.__t0 = c.toast; c.toast = m => { window.__syMsgs.push(m); c.__t0(m); }; }
    return d.summary(c);
  }, [C, cfg, P]);
  const state = () => p.evaluate(([C]) => { const c = eval(C)('symmetry'), d = c.def; return Object.assign(d.summary(c), { card: [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' '), msgs: (window.__syMsgs || []).slice(), picks: [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].map(x => x.dataset.cv) }); }, [C]);
  const tapSel = sel => p.evaluate(async ([C, sel]) => { const c = eval(C)('symmetry'), el = c.v.box.querySelector(sel); if (el) c.def.tap(c, el, el.getBoundingClientRect()); await new Promise(r => setTimeout(r, 80)); return !!el; }, [C, sel]);
  const pick = v => p.evaluate(async ([C, v]) => { const c = eval(C)('symmetry'); const bt = [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].find(x => x.dataset.cv === String(v)); if (bt) bt.click(); await new Promise(r => setTimeout(r, 100)); return !!bt; }, [C, v]);
  // a real tap (the mouse, through the tool's gestures): taps are not dead
  const clickSel = async sel => { const r = await p.evaluate(([C, sel]) => { const el = eval(C)('symmetry').v.box.querySelector(sel); if (!el) return null; const b = el.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }, [C, sel]); if (!r) return false; await p.mouse.click(r[0], r[1]); await p.waitForTimeout(150); return true; };
  // the fold (yes / no): tap the dashed line, then pick
  let s0 = await cfgP(SY('square'), { text: 'Is the dashed line a line of symmetry?', ans: [], gives: [], answer: 'Yes' });
  const y0 = await state(); const yc = await clickSel('[data-ln="m"]'); const y1 = await state();
  await pick('No'); const y2 = await state(); await pick('Yes'); const y3 = await state();
  ok(s0.kind === 'yn' && y0.st === 1 && /Tap the dashed line/.test(y0.card) && !/Yes!/.test(y0.card), `symmetry Try it fold: step 1 asks to tap the dashed line, no answer shown (${y0.st}, "${y0.card.slice(0, 80)}")`);
  ok(yc && y1.folded && y1.st === 2 && y1.picks.join() === 'Yes,No', `symmetry Try it fold: a real tap on the line folds it, step 2 picks Yes or No (${y1.folded}, ${y1.picks})`);
  ok(!y2.done && y2.msgs.length > 0 && y3.done && /Yes!/.test(y3.card), `symmetry Try it fold: No gets a toast, Yes is right (${y2.msgs.join(' | ')} / ${y3.done})`);
  // count the lines (rectangle): a corner-to-corner fold tints orange with the hint, the 2 folds that match turn green, then 2
  s0 = await cfgP(SY('rectangle'), { text: CNT, ans: [2], gives: [], answer: 'Answer: 2 (1 vertical, 1 horizontal)' });
  const ls = await p.evaluate(([C]) => { const c = eval(C)('symmetry'); return [...c.v.box.querySelectorAll('[data-ln]')].map(x => x.dataset.ln); }, [C]);
  let l1 = null, found = 0;
  for (const i of ls) { await tapSel(`[data-ln="${i}"]`); const st = await state(); if (st.tried.length && !l1) l1 = st; found = st.found.length; }
  const l2 = await state(); await pick('3'); const l3 = await state(); await pick('2'); const l4 = await state();
  ok(l1 && l1.hint === 'Fold in your head. Do the 2 sides meet?' && /Do the 2 sides meet\?/.test(l1.card), `symmetry Try it count: a fold that does not match tints orange and hints "Fold in your head. Do the 2 sides meet?" (${l1 && l1.hint})`);
  ok(found === 2 && l2.st === 2 && l2.picks.includes('2'), `symmetry Try it count: the 2 folds that match turn green, then step 2 picks how many (${found}, ${l2.st}, ${l2.picks})`);
  ok(!l3.done && l4.done && /Yes!/.test(l4.card), `symmetry Try it count: 3 is wrong, 2 is right (${l3.done} / ${l4.done})`);
  // sort: A gets a hint, B, C and E are right
  s0 = await cfgP(SH('right triangle', 'rectangle', 'arrow', 'parallelogram', 'octagon'), { text: 'Circle the shapes that have a line of symmetry. ABCDE', ans: [], gives: [], answer: 'Answer: B, C and E' });
  await tapSel('[data-sh="0"]'); const o1 = await state();
  for (const i of [1, 2, 4]) await tapSel(`[data-sh="${i}"]`); const o2 = await state();
  ok(s0.kind === 'sort' && o1.bad.includes(0) && !!o1.hint && !o1.done && o2.done && /Yes!/.test(o2.card), `symmetry Try it sort: A gets a hint, B, C and E finish it (${o1.hint} / ${o2.done})`);
  // the grid: a wrong square gets a dashed "?" and a hint counted from the line; the partners finish it (real taps)
  s0 = await cfgP(G11, { text: 'Shade squares to make the shape symmetrical.', ans: [7], gives: [], answer: 'Answer: The mirror image on the right (7 squares shaded).' });
  const g0 = await state(); await clickSel('[data-cell="6,4"]'); const g1 = await state();
  const parts = await p.evaluate(([C]) => { const c = eval(C)('symmetry'), s = c.s; return s.cells.map(([x, y]) => `${2 * s.at - 1 - x},${y}`); }, [C]);
  for (const k of parts) await clickSel(`[data-cell="${k}"]`); const g2 = await state();
  ok(s0.kind === 'grid' && g0.st === 1 && /Tap squares to copy the left half right of the line/.test(g0.card), `symmetry Try it grid: step 1 of 3, copy the left half (${g0.st}, "${g0.card.slice(0, 90)}")`);
  ok(g1.badCell === '6,4' && /^Count right from the line: 1(, \d)*\. Stop on \d\.$/.test(g1.hint) && g1.cells.length === 0, `symmetry Try it grid: a wrong square gets a dashed "?" and "${g1.hint}"`);
  ok(g2.done && g2.cells.length === 7 && !g2.badCell && /Yes!/.test(g2.card), `symmetry Try it grid: the 7 partners finish it (${g2.cells.length}, ${g2.done})`);
  // no plan: the free tool still folds (tap a line)
  s0 = await cfgP(SY('hexagon'), { text: 'How many sides does a hexagon have?', ans: [6], gives: [], answer: '6' });
  const f0 = await state(); await clickSel('[data-ln="0"]'); const f1 = await state();
  ok(s0.free && f0.free && (f1.found.length + f1.tried.length) === 1, `symmetry no plan: the free tool, a tap on a line folds it (${f1.found.length + f1.tried.length})`);
  ok(!p.errs.length, `symmetry plans and Try it: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await p.evaluate(([C]) => { const c = eval(C)('symmetry'); if (c.__t0) c.toast = c.__t0; c.dplan = null; c.reset(); }, [C]);
  await ctx.close();
  // the fold moves in Show me (Web Animations: the half lifts over the line); with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'symmetry');
    const a = await o.p.evaluate(async ([C]) => {
      const c = eval(C)('symmetry'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init({ k: 'symmetry', shape: 'right triangle', line: 'vertical' }, c); S.col = {}; S.ink = []; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'Nouf drew a line in the middle. Is it a line of symmetry? Circle Yes or No.', ans: [], gives: [], answer: 'No' }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(120);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(200);
      const run = () => document.getAnimations().filter(x => x.playState === 'running');
      const fl = c.v.box.querySelector('[data-fold] .sy-fl');
      const mid = { anims: run().length, flap: !!(fl && fl.getAnimations().length), fold: !!c.v.box.querySelector('[data-fold]') };
      await sleep(2600);
      if (nx()) nx().click(); await sleep(250);
      const land = { anims: run().length, res: !!c.s.all };
      await sleep(3200);
      const fin = { anims: run().length };
      return { sw: !!sw, mid, land, fin };
    }, [C]);
    const tag = `symmetry Show me${rm ? ' (reduced motion)' : ''}`;
    if (!rm) {
      ok(a.sw && a.mid.anims > 0 && a.mid.flap && a.mid.fold, `${tag}: the half lifts over the line (${JSON.stringify(a.mid)})`);
      ok(a.land.anims > 0 && a.land.res, `${tag}: then lands, the gap and the corner show (${JSON.stringify(a.land)})`);
      ok(a.fin.anims === 0, `${tag}: then it rests (${JSON.stringify(a.fin)})`);
    } else ok(a.sw && a.mid.anims === 0 && a.mid.fold && a.land.anims === 0 && a.land.res, `${tag}: nothing moves, each step shows at once (${JSON.stringify(a.mid)} ${JSON.stringify(a.land)})`);
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

async function tangramDemo(b) {
  if (!KEYS.includes('tangram')) return;
  console.log('19. Tangram: Show me plans (count, join, a new way, cut, house, boat, turn, fit, flip fit, the sail, your own), the no-plan guard, Try it (drag, snap, tap to turn, Flip, gentle hints, pick), the moves animated');
  const { ctx, p } = await open(b); await tool(p, 'tangram');
  const TG = (target, ask, pieces, move) => Object.assign({ k: 'tangram', target, ask }, pieces ? { pieces } : {}, move ? { move } : {});
  const ST = ['small triangle', 'small triangle'], LT = ['large triangle', 'large triangle'], FIT = ['square', 'small triangle', 'parallelogram'];
  // [text, answer (as written), set-up, want: { kind, n, last, eq } or null (no plan)]: the real pk- ★ problems
  const CASES = [
    ['I Do Compose shapes Make the triangle. How many pieces?', 'Answer: 2 pieces. “I used 2 shapes to make a triangle.”', TG('triangle', 'pieces', ST, ['slide', 'turn']), { kind: 'count', n: 3, last: 'Count: 1, 2. 2 pieces.', eq: ['2'] }],
    ['Count the pieces in the square. 123', '', TG('square', 'pieces', LT, ['slide']), { kind: 'count', n: 3, last: 'Count: 1, 2. 2 pieces.', eq: ['2'] }],
    ['Count the pieces in the square. 123 2', '2', TG('square', 'pieces', LT, ['slide']), { kind: 'count', n: 3, last: '2 pieces.', eq: ['2'] }],
    ['I Do Decompose shapes Use the 2 triangles. Make a new shape with 3 sides.', 'Answer: a big triangle. “I can make a triangle using 2 triangles.”', TG('triangle', 'shape', ST, ['slide', 'turn']), { kind: 'join', n: 3, last: 'Count the sides: 1, 2, 3. A big triangle.', eq: ['triangle'] }],
    ['We Do Decompose shapes Find one more way. Make a shape with 4 sides.', 'Answer: a shape with 4 sides that leans (or the rectangle again)', TG('parallelogram', 'sides', ST, ['turn', 'slide']), { kind: 'para', n: 3, last: 'It leans. 4 sides.', eq: ['4 sides'] }],
    ['You Do Decompose shapes ★★ Circle the shape the 2 triangles make.', 'Answer: the big triangle', TG('triangle', 'shape', ST, ['slide', 'turn']), { kind: 'join', n: 3, last: 'A big triangle.', eq: ['big triangle'] }],
    ['Cut the rectangle on the line. Circle the shapes you make. ABC', '', TG('rectangle', 'cut', null, ['slide']), { kind: 'cut', n: 3, last: 'Each part has 3 sides. 2 triangles.', eq: ['2 triangles'] }],
    ['I Do Manipulate shapes Make the house. Slide the square. Turn the triangle.', 'Answer: slide the square into the bottom space; turn the triangle so its point is up, then slide it onto the roof', TG('house', 'moves', ['square', 'small triangle'], ['slide', 'turn']), { kind: 'house', n: 3, last: 'Moves: slide, turn.', eq: ['slide, turn'] }],
    ['I Do Manipulate shapes Make the boat. Flip the shape.', 'Answer: flip the shape over; then it fits the bottom of the boat', TG('boat', 'moves', ['medium triangle', 'parallelogram'], ['flip']), { kind: 'boat', n: 3, last: 'Flip it over: it fits. Flip.', eq: ['flip'] }],
    ['We Do Manipulate shapes Make the square. Which way must the triangle go?', 'Answer: turn the triangle so its square corner is at the bottom right', TG('square', 'moves', LT, ['turn']), { kind: 'turnsq', n: 3, last: 'It fits: a square. Turn it.', eq: ['turn'] }],
    ['We Do Manipulate shapes Which piece fits the space? Circle. ABC', 'Answer: the triangle (turn it to fit)', TG('space', 'fit', FIT, ['turn']), { kind: 'fit', n: 3, last: 'Turn it in: triangle.', eq: ['triangle'] }],
    ['Circle the shape that fits the space. ABC', '', TG('space', 'fit', FIT, ['turn']), { kind: 'fit', n: 3, last: 'Turn it in: triangle.', eq: ['triangle'] }],
    ['We Do Manipulate shapes Make your own picture. Tell your partner how you moved each shape.', 'Answer: any picture; the child says “I turned it”, “I slid it” or “I flipped it”', TG('picture', 'free', ['parallelogram', 'medium triangle', 'small triangle', 'square'], ['slide', 'turn', 'flip']), { kind: 'own', n: 3, last: 'Moves: slide, turn, flip.', eq: ['slide, turn, flip'] }],
    ['Extra Practice Manipulate shapes ★★★ Circle the piece that fits. Flip it.', 'Answer: the blue-green piece (flip it over)', TG('space', 'fit', ['parallelogram', 'square', 'small triangle'], ['flip']), { kind: 'flipfit', n: 4, last: 'Flip it over: it fits. The blue-green piece.', eq: ['blue-green'] }],
    ['We Do Rotate shapes Turn the sail to make it fit.', 'Answer: turn the triangle so its straight up side is on the mast (a half turn); it fits the sail space', TG('sail', 'moves', ['medium triangle'], ['turn']), { kind: 'sail', n: 3, last: 'A half turn.', eq: ['half turn'] }],
    // no plan: unclear, not a tangram move, or the plan would not land on the problem's own answer
    ['We Do Select shapes for a purpose Find the shapes to build the boat.', 'Answer: the red shape for the bottom and the triangle for the sail (not the circle)', { k: 'tangram' }, null],
    ['Find the shapes to build the boat.', 'Answer: the red shape for the bottom and the triangle for the sail (not the circle)', TG('boat', 'moves', ['medium triangle', 'parallelogram'], ['flip']), null],
    ['Make the house. Slide the square. Turn the triangle.', 'Answer: flip the square', TG('house', 'moves', ['square', 'small triangle'], ['slide', 'turn']), null],
    ['Make the boat. Flip the shape.', 'Answer: turn it twice', TG('boat', 'moves', ['medium triangle', 'parallelogram'], ['flip']), null],
    ['Which piece fits the space? Circle. ABC', 'Answer: the square', TG('space', 'fit', FIT, ['turn']), null],
    ['Circle the shape that fits the space. ABC', '', TG('fish', 'fit', FIT, ['turn']), null],
    ['Make the triangle. How many pieces?', 'Answer: 3 pieces', TG('triangle', 'pieces', ST, ['slide']), null],
    ['Make the triangle. How many pieces?', 'Answer: 2 pieces', TG('square', 'pieces', LT, ['slide']), null],
    ['Turn the sail to make it fit.', 'Answer: a quarter turn', TG('sail', 'moves', ['medium triangle'], ['turn']), null],
    ['Cut the rectangle on the line. Circle the shapes you make.', 'Answer: 2 rectangles', TG('rectangle', 'cut'), null],
    ['How many sides does a triangle have?', '3', TG('triangle', 'sides', ST), null],
  ];
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.tangram, P = { text, ex: TK.probExpr(text), ans: (answer.match(/\d+/g) || []).map(Number), gives: [], answer };
      const S0 = d.init(cfg, {});
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const says = plan.steps.map(st => txt(st.say)), L = pics[pics.length - 1];
      const eqA = on => { const e = document.createElement('div'); e.innerHTML = plan.eq(on); return [...e.querySelectorAll('.eq-a')].map(x => x.textContent); };
      const echo = (() => { const e = document.createElement('div'); e.innerHTML = plan.steps[plan.steps.length - 1].say; const x = e.querySelector('.dm-echo'); return x ? x.textContent.replace(/^\s*Class echo\s*/, '').trim() : ''; })();
      const early = pics.slice(0, -1).some(V => V.ro != null || V.boxes) || plan.steps.slice(0, -1).some(st => /dm-a/.test(st.say));
      // the pieces in each picture are the problem's own (no tray of spare pieces), each piece drawn once
      const sc = d.scene(L.sc), kinds = sc.pcs.map(q => q.kind).sort().join();
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0: eqA(false), eq1: eqA(true), early, echo, kinds, npcs: sc.pcs.length,
        dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), roLast: L.ro != null || !!L.boxes };
    }, [text, answer, cfg]);
    const tag = `tangram "${text.slice(0, 44)}" (${cfg.target || '-'}, "${answer.slice(0, 22)}")`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind, `${tag}: ${want.kind} (${r.kind})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(r.echo && r.echo.split(/[.!?]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is plain, at most 7 words a chunk ("${r.echo}")`);
    ok(!r.dots, `${tag}: no double full stops`);
    ok(!r.eq0.length && JSON.stringify(r.eq1) === JSON.stringify(want.eq), `${tag}: the strip's answer boxes are empty, then ${JSON.stringify(want.eq)} in blue (${JSON.stringify(r.eq0)} -> ${JSON.stringify(r.eq1)})`);
    ok(!r.early && r.roLast, `${tag}: the answer shows only at the last step`);
    ok(r.anim, `${tag}: each step after the first animates from the step before`);
    ok(r.npcs <= 4, `${tag}: only the pieces the problem needs (${r.kinds})`);
  }
  // Try it on the live tool
  const cfgP = async (cfg, P) => p.evaluate(async ([C, cfg, P]) => {
    const c = eval(C)('tangram'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
    const S = d.init(cfg, c); Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
    c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); await sleep(80);
    window.__tgMsgs = []; if (!c.__t0) { c.__t0 = c.toast; c.toast = m => { window.__tgMsgs.push(m); c.__t0(m); }; }
    return d.summary(c);
  }, [C, cfg, P]);
  const state = () => p.evaluate(([C]) => { const c = eval(C)('tangram'), d = c.def; return Object.assign(d.summary(c), { card: [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' '), msgs: (window.__tgMsgs || []).slice(), picks: [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].map(x => x.dataset.cv), flipBtn: !!c.root.querySelector('[data-cc="flip"]') }); }, [C]);
  // the next right move, in screen pixels
  const target = () => p.evaluate(([C]) => {
    const c = eval(C)('tangram'), t = c.def.tryTarget(c); if (!t) return null;
    const svg = c.v.box.querySelector('svg'), m = svg.getScreenCTM(), px = q => { const pt = svg.createSVGPoint(); pt.x = q[0]; pt.y = q[1]; const r = pt.matrixTransform(m); return [r.x, r.y]; };
    if (t.cut) { const b = t.el.getBoundingClientRect(); return { cut: true, at: [b.left + b.width / 2, b.top + b.height / 2] }; }
    return { id: t.id, from: px(t.from), to: px(t.to), flip: t.flip, turns: t.turns };
  }, [C]);
  // real mouse moves through the tool's gestures
  const drag = async (a, z) => { await p.mouse.move(a[0], a[1]); await p.mouse.down(); for (let i = 1; i <= 8; i++) await p.mouse.move(a[0] + (z[0] - a[0]) * i / 8, a[1] + (z[1] - a[1]) * i / 8); await p.mouse.up(); await p.waitForTimeout(160); };
  const click = async a => { await p.mouse.click(a[0], a[1]); await p.waitForTimeout(160); };
  // a point on the piece itself (the press lands on it), the nearest to the middle of its box
  const pieceAt = id => p.evaluate(([C, id]) => {
    const c = eval(C)('tangram'), e = c.v.box.querySelector(`[data-pc="${id}"]`); if (!e) return null; const b = e.getBoundingClientRect(), pts = [];
    for (let i = 1; i < 10; i++) for (let j = 1; j < 10; j++) pts.push([b.left + b.width * i / 10, b.top + b.height * j / 10]);
    pts.sort((u, v) => Math.hypot(u[0] - b.left - b.width / 2, u[1] - b.top - b.height / 2) - Math.hypot(v[0] - b.left - b.width / 2, v[1] - b.top - b.height / 2));
    return pts.find(q => { const t = document.elementFromPoint(q[0], q[1]); return t && t.closest('[data-pc]') === e; }) || null;
  }, [C, id]);
  const pick = v => p.evaluate(async ([C, v]) => { const c = eval(C)('tangram'); const bt = [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].find(x => x.dataset.cv === String(v)); if (bt) bt.click(); await new Promise(r => setTimeout(r, 120)); return !!bt; }, [C, v]);
  const flipBtn = () => p.evaluate(async ([C]) => { const c = eval(C)('tangram'); const e = c.root.querySelector('[data-cc="flip"]'); if (e) e.click(); await new Promise(r => setTimeout(r, 150)); return !!e; }, [C]);
  // the house: drag the square in (it snaps); the triangle dropped point down gets the gentle hint; tap it to turn it, then it snaps
  let s0 = await cfgP(TG('house', 'moves', ['square', 'small triangle'], ['slide', 'turn']), { text: 'Make the house. Slide the square. Turn the triangle.', ans: [], gives: [], answer: 'Answer: slide the square into the bottom space; turn the triangle so its point is up' });
  const h0 = await state(); let t = await target();
  ok(s0.kind === 'house' && h0.st === 1 && /Drag the square/.test(h0.card) && !/Yes/.test(h0.card) && t && t.id === 'q', `tangram Try it house: step 1 drags the square, no answer shown (${h0.st}, "${h0.card.slice(0, 80)}", ${t && t.id})`);
  await drag(t.from, [t.to[0] + 9, t.to[1] - 7]); const h1 = await state();
  ok(h1.land.q === 'q' && h1.st === 2, `tangram Try it house: a real drag near the space snaps the square in, step 2 (${JSON.stringify(h1.land)}, ${h1.st})`);
  t = await target(); await drag(t.from, t.to); const h2 = await state();
  ok(!h2.land.t && /Point it up/.test(h2.hint) && /Point it up/.test(h2.card), `tangram Try it house: the triangle point down does not fit, a gentle hint ("${h2.hint}")`);
  t = await target(); const turns = t.turns;
  for (let i = 0; i < turns; i++) await click(await pieceAt('t'));
  // turned point up on the roof's space: it snaps in
  const h4 = await state();
  ok(turns === 2 && h4.land.t === 't' && h4.done && /Yes/.test(h4.card), `tangram Try it house: real taps turn the triangle (${turns} taps), it snaps onto the roof, done (${JSON.stringify(h4.land)}, ${h4.done}, ${h4.msgs.slice(-1)})`);
  // the boat: the bottom piece leans the wrong way: a drop gets "Press Flip"; Flip, then it snaps
  s0 = await cfgP(TG('boat', 'moves', ['medium triangle', 'parallelogram'], ['flip']), { text: 'Make the boat. Flip the shape.', ans: [], gives: [], answer: 'Answer: flip the shape over; then it fits the bottom of the boat' });
  const b0 = await state(); t = await target();
  ok(s0.kind === 'boat' && b0.flipBtn && t && t.flip, `tangram Try it boat: a Flip control, the piece needs a flip (${b0.flipBtn}, ${t && t.flip})`);
  await drag(t.from, t.to); const b1 = await state();
  ok(!b1.land.h && /Press Flip/.test(b1.hint), `tangram Try it boat: dropped unflipped, a gentle hint ("${b1.hint}")`);
  await flipBtn(); t = await target(); for (let i = 0; i < (t ? t.turns : 0); i++) await click(await pieceAt('h'));
  t = await target(); if (t) await drag(t.from, t.to); const b2 = await state();
  ok(b2.land.h === 'h' && b2.done, `tangram Try it boat: Flip, then it snaps in, done (${JSON.stringify(b2.land)}, ${b2.done})`);
  // which piece fits: the square near the space gets "Count the sides"; the triangle turned fits
  s0 = await cfgP(TG('space', 'fit', FIT, ['turn']), { text: 'Which piece fits the space? Circle. ABC', ans: [], gives: [], answer: 'Answer: the triangle (turn it to fit)' });
  t = await target(); const qAt = await pieceAt('q'); await drag(qAt, t.to); const f1 = await state();
  ok(!Object.keys(f1.land).length && /Count the sides of the space: 3/.test(f1.hint), `tangram Try it fit: the square does not fit, "${f1.hint}" (${JSON.stringify(qAt)} -> ${JSON.stringify(t.to)}, ${JSON.stringify(f1.pos)})`);
  t = await target(); for (let i = 0; i < t.turns; i++) await click(await pieceAt('t'));
  t = await target(); if (t) await drag(t.from, t.to); const f2 = await state();
  ok(f2.land.t === 't' && f2.done, `tangram Try it fit: the triangle, turned, fits (${JSON.stringify(f2.land)}, ${f2.done})`);
  // how many pieces: build it, then pick (1 is wrong, 2 is right)
  s0 = await cfgP(TG('triangle', 'pieces', ST, ['slide', 'turn']), { text: 'Make the triangle. How many pieces?', ans: [2], gives: [], answer: 'Answer: 2 pieces.' });
  for (let k = 0; k < 2; k++) { t = await target(); if (!t) break; for (let i = 0; i < t.turns; i++) await click(await pieceAt(t.id)); t = await target(); if (t) await drag(t.from, t.to); }
  const c1 = await state(); await pick('1'); const c2 = await state(); await pick('2'); const c3 = await state();
  ok(Object.keys(c1.land).length === 2 && c1.pick === 'n' && c1.picks.join() === '1,2,3' && !c1.done, `tangram Try it count: both pieces in, then pick how many (${JSON.stringify(c1.land)}, ${c1.picks})`);
  ok(!c2.done && c2.msgs.length > c1.msgs.length && c3.done, `tangram Try it count: 1 gets a toast, 2 is right (${c2.msgs.slice(-1)} / ${c3.done})`);
  // the cut: tap the dashed line, then pick triangles
  s0 = await cfgP(TG('rectangle', 'cut', null, ['slide']), { text: 'Cut the rectangle on the line. Circle the shapes you make. ABC', ans: [], gives: [], answer: '' });
  t = await target(); if (t && t.cut) await click(t.at); const k1 = await state(); await pick('triangles'); const k2 = await state();
  ok(s0.kind === 'cut' && k1.cut && k1.pick === 'shape' && k2.done, `tangram Try it cut: a real tap cuts on the line, then triangles (${k1.cut}, ${k2.done})`);
  // no plan (the select-shapes boat): the free tool, the 7 pieces; a drag moves a piece, Flip is there
  s0 = await cfgP({ k: 'tangram' }, { text: 'Find the shapes to build the boat.', ans: [], gives: [], answer: 'Answer: the red shape for the bottom and the triangle for the sail (not the circle)' });
  const n0 = await state(); const rAt = await pieceAt('r'); if (rAt) await drag(rAt, [rAt[0] + 40, rAt[1] + 30]); const n1 = await state();
  ok(s0.free && n0.sc === 'set7' && n0.flipBtn && n1.pos.r, `tangram no plan: the free tool, 7 pieces, Flip, a drag moves a piece (${n0.sc}, ${n0.flipBtn}, ${!!n1.pos.r})`);
  ok(!p.errs.length, `tangram plans and Try it: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await p.evaluate(([C]) => { const c = eval(C)('tangram'); if (c.__t0) c.toast = c.__t0; c.dplan = null; c.reset(); }, [C]);
  await ctx.close();
  // the pieces move in Show me (Web Animations: slide, turn, flip, one at a time); with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'tangram');
    const a = await o.p.evaluate(async ([C]) => {
      const c = eval(C)('tangram'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init({ k: 'tangram', target: 'boat', ask: 'moves', pieces: ['medium triangle', 'parallelogram'], move: ['flip'] }, c); Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'Make the boat. Flip the shape.', ans: [], gives: [], answer: 'Answer: flip the shape over' }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(120);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(250);
      const run = () => document.getAnimations().filter(x => x.playState === 'running');
      const pc = c.v.box.querySelector('[data-pc="h"]');
      const mid = { anims: run().length, piece: !!(pc && pc.getAnimations().length), arrow: !!c.v.box.querySelector('[data-id^="ar"]') };
      await sleep(3200);
      if (nx()) nx().click(); await sleep(250);
      const pc2 = c.v.box.querySelector('[data-pc="h"]');
      const land = { anims: run().length, piece: !!(pc2 && pc2.getAnimations().length), tick: !!c.v.box.querySelector('[data-id="tk-h"]') };
      await sleep(3600);
      const fin = { anims: run().length };
      return { sw: !!sw, mid, land, fin };
    }, [C]);
    const tag = `tangram Show me${rm ? ' (reduced motion)' : ''}`;
    if (!rm) {
      ok(a.sw && a.mid.anims > 0 && a.mid.piece, `${tag}: the piece slides and turns over to the space (${JSON.stringify(a.mid)})`);
      ok(a.land.anims > 0 && a.land.piece && a.land.tick, `${tag}: then flips in, a tick on it (${JSON.stringify(a.land)})`);
      ok(a.fin.anims === 0, `${tag}: then it rests (${JSON.stringify(a.fin)})`);
    } else ok(a.sw && a.mid.anims === 0 && a.land.anims === 0 && a.land.tick, `${tag}: nothing moves, each step shows at once (${JSON.stringify(a.mid)} ${JSON.stringify(a.land)})`);
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

async function picturegraphDemo(b) {
  if (!KEYS.includes('picturegraph')) return;
  console.log('20. Picture graph: Show me plans (read a row by the key, a part picture, compare 2 rows, the total, draw from a table, complete the "?" row, how many circles, a half circle), the no-plan guard, Try it (tap spaces to build a row, the right side for a half, gentle hints; tap circles to count, then pick; tap the longer row; tap each row, then the total), new pictures and hops animated');
  const { ctx, p } = await open(b); await tool(p, 'picturegraph');
  const PG = o => Object.assign({ k: 'picturegraph' }, o);
  const TEAM = { cats: ['Team A', 'Team B', 'Team C', 'Team D'], key: 4, unit: 'points', mode: 'picture' };
  const SPORT = PG({ cats: ['Football', 'Swimming', 'Running'], vals: [20, 15, 10], key: 5, unit: 'children', ask: 'draw', row: 'Football' });
  // [text, answer (as written), set-up, want: { kind, n, last, eq } or null (no plan)]: the real G3 ★ problems
  const CASES = [
    ['1 circle = 2 children. How many chose pears? ApplesPearsKey:= 2 children', '', PG({ cats: ['Apples', 'Pears'], vals: [8, 6], key: 2, unit: 'children', row: 'Pears' }), { kind: 'read', n: 2, last: 'Count in 2s: 2, 4, 6. 6 children chose pears.', eq: ['6'] }],
    ['1 circle = 2 children. How many chose pears? = 6', '= 6', PG({ cats: ['Apples', 'Pears'], vals: [8, 6], key: 2, unit: 'children', row: 'Pears' }), { kind: 'read', n: 2, last: '6 children chose pears.', eq: ['6'] }],
    ['1 circle = 10 riyals. Ali has 3 circles. How many riyals? AliKey:= 10 riyals', '', PG({ cats: ['Ali'], vals: [30], key: 10, unit: 'riyals' }), { kind: 'read', n: 2, last: 'Count in 10s: 10, 20, 30. Ali has 30 riyals.', eq: ['30'] }],
    ['How many points did Team C score? Team ATeam BTeam CTeam DKey:= 4 points points', 'Answer: 13', PG(Object.assign({ vals: [6, 6, '?', 7], answers: [13] }, TEAM)), { kind: 'read', n: 3, last: 'A quarter circle is 1 more. Team C has 13 points.', eq: ['13'] }],
    ['Compare Team A and Team C. Circle. 6 ○ 13 > < =', 'Answer: < (6 is less than 13)', PG(Object.assign({ vals: [6, 6, 13, 7] }, TEAM)), { kind: 'compare', n: 3, last: 'Team C has 7 more. 6 < 13.', eq: ['<'] }],
    ['How many points did the 4 teams score in all?', 'Answer: 6 + 6 + 13 + 7 = 32 points', PG(Object.assign({ vals: ['?', '?', '?', '?'], answers: [6, 6, 13, 7] }, TEAM)), { kind: 'total', n: 3, last: '6 + 6 = 12. 13 + 7 = 20. 12 + 20 = 32 points.', eq: ['32'] }],
    ['Draw the picture graph. 1 circle stands for 2 books. NameBooks readSara8Omar6Mariam10 Key:= 2 books Sara: 8 books = circles', 'Answer: 4 circles (8 ÷ 2 = 4). Omar 3 circles, Mariam 5 circles.', PG({ cats: ['Sara', 'Omar', 'Mariam'], vals: [8, 6, 10], key: 2, unit: 'books', ask: 'draw', row: 'Sara' }), { kind: 'draw', n: 3, last: 'Count in 2s: 2, 4, 6, 8. Sara 8: 4 circles.', eq: ['4'] }],
    ['Draw the picture graph. 1 circle stands for 5 children. SportChildrenFootball20Swimming15Running10 Key:= 5 children Football: circles', 'Answer: 4 circles (20 ÷ 5). Swimming 3 circles, Running 2 circles.', SPORT, { kind: 'draw', n: 3, last: 'Football 20: 4 circles.', eq: ['4'] }],
    ['★Draw the picture graph. 1 circle stands for 2 stickers.Ali: circles3 circles. Noor 2 circles.', '3 circles. Noor 2 circles.', PG({ cats: ['Ali', 'Noor'], vals: [6, 4], key: 2, unit: 'stickers', ask: 'draw', row: 'Ali' }), { kind: 'draw', n: 3, last: 'Ali 6: 3 circles.', eq: ['3'] }],
    ['Draw the picture graph. 1 circle stands for 10 riyals. ClassMoney (QR)Class A30Class B50Class C40 Key:= 10 riyals Class B needs circles', 'Answer: 5 circles (50 ÷ 10). Class A 3 circles, Class C 4 circles.', PG({ cats: ['Class A', 'Class B', 'Class C'], vals: [30, '?', 40], answers: [50], key: 10 }), { kind: 'complete', n: 2, last: 'Count in 10s: 10, 20, 30, 40, 50. Class B needs 5 circles.', eq: ['5'] }],
    ['1 circle stands for 10 riyals. Class D has QR 35. How many circles? Draw them. Class DKey:= 10 riyals circles', 'Answer: 3 and a half circles (3 circles = 30, half a circle = 5)', PG({ cats: ['Class D'], vals: [35], key: 10, unit: 'riyals' }), { kind: 'circles', n: 3, last: '3 circles and half a circle. 3 and a half.', eq: ['3 and a half'] }],
    ['1 circle stands for 5 books. Draw the circles for 20 books. AliKey:= 5 books circles', '', PG({ cats: ['Ali'], vals: [20], key: 5, unit: 'books' }), { kind: 'circles', n: 2, last: 'Count in 5s: 5, 10, 15, 20. 20 books is 4 circles.', eq: ['4'] }],
    ['1 circle stands for 5 shells. Huda has 45 shells. How many circles does Huda need?', 'Answer: 9 (45 ÷ 5)', PG({ cats: ['Huda'], vals: [45], key: 5, unit: 'shells' }), { kind: 'circles', n: 2, last: 'Huda needs 9 circles.', eq: ['9'] }],
    // no plan: the set-up does not hold the problem's rows, or the plan would not land on the problem's own answer
    ['1 circle stands for 10 riyals. Class D has QR 35. How many circles? Draw them.', 'Answer: 3 and a half circles', PG({ key: 10 }), null],
    ['1 circle stands for 10 riyals. Class D has QR 35. How many circles? Draw them.', 'Answer: 3 and a half circles', PG({ cats: ['A', 'B', 'C', 'D'], vals: [10, 20, 30, 40], key: 10 }), null],
    ['1 circle stands for 10 riyals. Class D has QR 35. How many circles? Draw them.', 'Answer: 4 circles', PG({ cats: ['Class D'], vals: [35], key: 10 }), null],
    ['1 circle = 10 riyals. Ali has 3 circles. How many riyals?', '', PG({ cats: ['Ali'], vals: [30], key: 5 }), null],
    ['1 circle = 10 riyals. Ali has 3 circles. How many riyals?', '', PG({ cats: ['Ali'], vals: [40], key: 10 }), null],
    ['How many points did Team C score?', 'Answer: 12', PG(Object.assign({ vals: [6, 6, 13, 7] }, TEAM)), null],
    ['Compare Team A and Team C. Circle.', 'Answer: >', PG(Object.assign({ vals: [6, 6, 13, 7] }, TEAM)), null],
    ['How many points did the 4 teams score in all?', 'Answer: 30 points', PG(Object.assign({ vals: [6, 6, 13, 7] }, TEAM)), null],
    ['Draw the picture graph. 1 circle stands for 5 children. Football20Swimming15Running10 Football: circles', 'Answer: 20 circles', SPORT, null],
    ['Draw the picture graph. 1 circle stands for 2 books. Sara8Omar6Mariam10 Sara: 8 books = circles', 'Answer: 4 circles. Omar 4 circles, Mariam 5 circles.', PG({ cats: ['Sara', 'Omar', 'Mariam'], vals: [8, 6, 10], key: 2, unit: 'books' }), null],
    ['1 circle stands for 5 shells. Huda has 47 shells. How many circles does Huda need?', '', PG({ cats: ['Huda'], vals: [47], key: 5 }), null],
    ['Which key is best for this data?', 'Answer: 1 circle = 5', PG({ cats: ['A', 'B'], vals: [10, 15], key: 5 }), null],
  ];
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.picturegraph, P = { text, ex: TK.probExpr(text), ans: [], gives: [], answer };
      const S0 = d.init(cfg, {});
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const says = plan.steps.map(st => txt(st.say)), L = pics[pics.length - 1];
      const eqA = on => { const e = document.createElement('div'); e.innerHTML = plan.eq(on); return [...e.querySelectorAll('.eq-a')].map(x => x.textContent); };
      const echo = (() => { const e = document.createElement('div'); e.innerHTML = plan.steps[plan.steps.length - 1].say; const x = e.querySelector('.dm-echo'); return x ? x.textContent.replace(/^\s*Class echo\s*/, '').trim() : ''; })();
      const early = pics.slice(0, -1).some(V => V.ro != null || (V.hops || []).some(h => h.blue) || (V.eq || []).length) || plan.steps.slice(0, -1).some(st => /dm-a/.test(st.say));
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0: eqA(false), eq1: eqA(true), early, echo,
        dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), ansLast: L.ro != null || (L.eq || []).length > 0, rows: (L.rows || []).length };
    }, [text, answer, cfg]);
    const tag = `picturegraph "${text.slice(0, 44)}" (${(cfg.cats || ['-']).join('/').slice(0, 24)}, "${answer.slice(0, 22)}")`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind, `${tag}: ${want.kind} (${r.kind})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(r.echo && r.echo.split(/[.!?]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is plain, at most 7 words a chunk ("${r.echo}")`);
    ok(!r.dots, `${tag}: no double full stops`);
    ok(!r.eq0.length && JSON.stringify(r.eq1) === JSON.stringify(want.eq), `${tag}: the strip's answer box is empty, then ${JSON.stringify(want.eq)} in blue (${JSON.stringify(r.eq0)} -> ${JSON.stringify(r.eq1)})`);
    ok(!r.early && r.ansLast, `${tag}: the answer shows only at the last step`);
    ok(r.anim, `${tag}: each step after the first animates from the step before`);
  }
  // the pictures match the problem (a coin for riyals, a ball for points, a child for children, a pear for the pears row ...)
  const icons = await p.evaluate(() => { const d = window.AwsajTK.defs.picturegraph, G = (cfg, t) => d.graphOf(d.init(cfg, {}), { text: t || '' });
    return [G({ cats: ['Ali'], vals: [30], key: 10, unit: 'riyals' }).icon, G({ cats: ['Team A'], vals: [6], key: 4, unit: 'points' }).icon, G({ cats: ['Football'], vals: [20], key: 5, unit: 'children' }).icon,
      G({ cats: ['Sara'], vals: [8], key: 2, unit: 'books' }).icon, G({ cats: ['Ali'], vals: [6], key: 2, unit: 'stickers' }).icon, G({ cats: ['Huda'], vals: [45], key: 5, unit: 'shells' }).icon,
      G({ cats: ['Apples', 'Pears'], vals: [8, 6], key: 2, unit: 'children' }).rows.map(r => r.icon).join('+'), G({ cats: ['Class B'], vals: [50], key: 10 }, '1 circle stands for 10 riyals.').icon]; });
  ok(icons.join() === 'coin,ball,kid,book,sticker,shell,apple+pear,coin', `picturegraph: the pictures match the problem (${icons.join()})`);
  // Try it on the live tool
  const cfgP = async (cfg, P) => p.evaluate(async ([C, cfg, P]) => {
    const c = eval(C)('picturegraph'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
    const S = d.init(cfg, c); Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
    c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.draw(); await sleep(80);
    window.__pgMsgs = []; if (!c.__t0) { c.__t0 = c.toast; c.toast = m => { window.__pgMsgs.push(m); c.__t0(m); }; }
    return d.summary(c);
  }, [C, cfg, P]);
  const state = () => p.evaluate(([C]) => { const c = eval(C)('picturegraph'), d = c.def; return Object.assign(d.summary(c), { card: [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' '), msgs: (window.__pgMsgs || []).slice(), picks: [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].map(x => x.dataset.cv) }); }, [C]);
  // the next right tap, in screen pixels (its element's middle)
  const target = () => p.evaluate(([C]) => { const c = eval(C)('picturegraph'), t = c.def.tryTarget(c); if (!t) return null; if (!t.el) return { pick: t.pick }; const r = t.el.getBoundingClientRect(); return { at: [r.left + r.width / 2, r.top + r.height / 2], r: t.r, k: t.k, side: t.side, part: t.part, w: r.width, h: r.height }; }, [C]);
  const slotAt = (r, k, side) => p.evaluate(([C, r, k, side]) => { const c = eval(C)('picturegraph'), e = c.v.box.querySelector(`[data-slot="${r}:${k}"][data-side="${side}"]`); if (!e) return null; const b = e.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }, [C, r, k, side]);
  const rowAt = r => p.evaluate(([C, r]) => { const c = eval(C)('picturegraph'), e = c.v.box.querySelector(`[data-row="${r}"]`); if (!e) return null; const b = e.getBoundingClientRect(); return [b.left + b.width * 0.7, b.top + b.height / 2]; }, [C, r]);
  const click = async a => { if (!a) { ok(false, 'picturegraph Try it: a space to tap is missing'); return; } await p.mouse.click(a[0], a[1]); await p.waitForTimeout(140); };
  const pick = v => p.evaluate(async ([C, v]) => { const c = eval(C)('picturegraph'); const bt = [...c.root.querySelectorAll('[data-ck="pick"] button[data-cv]')].find(x => x.dataset.cv === String(v)); if (bt) bt.click(); await new Promise(r => setTimeout(r, 120)); return !!bt; }, [C, v]);
  const minHit = () => p.evaluate(([C]) => { const c = eval(C)('picturegraph'); return Math.min(...[...c.v.box.querySelectorAll('[data-slot], [data-hit], [data-row]')].map(e => { const b = e.getBoundingClientRect(); return Math.min(b.width * 2, b.height); })); }, [C]);
  // draw the sports graph: Swimming, Running, then Football; a space too many gets the gentle hint
  let s0 = await cfgP(SPORT, { text: 'Draw the picture graph. 1 circle stands for 5 children. Football20Swimming15Running10 Football: circles', ans: [], gives: [], answer: 'Answer: 4 circles (20 ÷ 5). Swimming 3 circles, Running 2 circles.' });
  const d0 = await state();
  ok(s0.kind === 'draw' && d0.st === 1 && /Row 1 of 3: Swimming is 15 children/.test(d0.card) && !/Yes/.test(d0.card), `picturegraph Try it draw: row 1 of 3 is Swimming, no answer shown (${d0.st}, "${d0.card.slice(-120)}")`);
  ok(await minHit() >= 30, `picturegraph Try it: each space is a big target (${Math.round(await minHit())} px)`);
  for (let i = 0; i < 3; i++) { const t = await target(); await click(t.at); }
  const d1 = await state();
  ok(JSON.stringify(d1.rows['1']) === '[1,1,1]' && d1.st === 2 && /Running is 10/.test(d1.card), `picturegraph Try it draw: 3 real taps build Swimming, a tick, row 2 (${JSON.stringify(d1.rows)}, ${d1.st})`);
  await click(await slotAt(2, 0, 'l')); await click(await slotAt(2, 2, 'l')); const dg = await state();
  ok(/Start at the line/.test(dg.hint), `picturegraph Try it draw: a gap gets "Start at the line" ("${dg.hint}")`);
  await click(await slotAt(2, 1, 'l'));
  const d2 = await state();
  ok(/Running is 10\. Count in 5s: 5, 10\./.test(d2.hint) && /Running is 10\. Count in 5s/.test(d2.card), `picturegraph Try it draw: one circle too many, a gentle hint ("${d2.hint}")`);
  await click(await slotAt(2, 2, 'l')); const d3 = await state();
  ok(JSON.stringify(d3.rows['2']) === '[1,1]' && !d3.hint && d3.st === 3, `picturegraph Try it draw: tap it again, it goes; Running is right (${JSON.stringify(d3.rows['2'])}, ${d3.st})`);
  for (let i = 0; i < 4; i++) { const t = await target(); if (t && t.at) await click(t.at); }
  const d4 = await state();
  ok(d4.done && /Yes/.test(d4.card) && JSON.stringify(d4.rows['0']) === '[1,1,1,1]', `picturegraph Try it draw: Football 4 circles, done (${d4.done}, ${d4.msgs.slice(-1)})`);
  // QR 35: 3 circles, then the right side of the 4th space: a half
  s0 = await cfgP(PG({ cats: ['Class D'], vals: [35], key: 10, unit: 'riyals' }), { text: '1 circle stands for 10 riyals. Class D has QR 35. How many circles? Draw them.', ans: [], gives: [], answer: 'Answer: 3 and a half circles' });
  await click(await slotAt(0, 0, 'l')); await click(await slotAt(0, 1, 'r')); await click(await slotAt(0, 2, 'l'));
  const h1 = await state();
  ok(JSON.stringify(h1.rows['0']) === '[1,0.5,1]' && /half circle last/.test(h1.hint), `picturegraph Try it half: a half in the middle gets "Put the half circle last" (${JSON.stringify(h1.rows['0'])}, "${h1.hint}")`);
  await click(await slotAt(0, 1, 'l')); await click(await slotAt(0, 3, 'r')); const h2 = await state();
  ok(JSON.stringify(h2.rows['0']) === '[1,1,1,0.5]' && h2.done, `picturegraph Try it half: the right side of a space makes a half; 3 and a half, done (${JSON.stringify(h2.rows['0'])}, ${h2.done})`);
  // read Team C: tap each circle (4, 8, 12, 13), then pick (12 is wrong, 13 is right)
  s0 = await cfgP(PG(Object.assign({ vals: [6, 6, '?', 7], answers: [13] }, TEAM)), { text: 'How many points did Team C score?', ans: [13], gives: [], answer: 'Answer: 13' });
  for (let i = 0; i < 4; i++) { const t = await target(); if (t && t.at) await click(t.at); }
  const r1 = await state(); await pick('4'); const r2 = await state(); await pick('13'); const r3 = await state();
  ok(r1.hops === 4 && r1.pick === 'n' && r1.picks.includes('13') && /4 8 12 13/.test(r1.card), `picturegraph Try it read: 4 real taps hop 4, 8, 12, 13, then pick (${r1.hops}, ${r1.picks})`);
  ok(!r2.done && /Count in 4s/.test(r2.msgs.slice(-1)[0] || '') && r3.done, `picturegraph Try it read: 4 gets a hint, 13 is right (${r2.msgs.slice(-1)} / ${r3.done})`);
  // compare: the shorter row gets a hint, the longer row shows the bracket; then <
  s0 = await cfgP(PG(Object.assign({ vals: [6, 6, 13, 7] }, TEAM)), { text: 'Compare Team A and Team C. Circle.', ans: [], gives: [], answer: 'Answer: <' });
  await click(await rowAt(0)); const c1 = await state(); await click(await rowAt(2)); const c2 = await state(); await pick('>'); const c3 = await state(); await pick('<'); const c4 = await state();
  ok(/Look where each row ends/.test(c1.hint) && c2.longer && /7 more/.test(c2.card) && c2.picks.join() === '>,<,=', `picturegraph Try it compare: the shorter row, a hint; the longer row, "7 more" (${c1.hint}, ${c2.longer})`);
  ok(!c3.done && c4.done, `picturegraph Try it compare: > is wrong, < is right (${c4.done})`);
  // total: tap each row, then 32
  s0 = await cfgP(PG(Object.assign({ vals: ['?', '?', '?', '?'], answers: [6, 6, 13, 7] }, TEAM)), { text: 'How many points did the 4 teams score in all?', ans: [], gives: [], answer: 'Answer: 6 + 6 + 13 + 7 = 32 points' });
  for (let i = 0; i < 4; i++) { const t = await target(); if (t && t.at) await click(t.at); }
  const t1 = await state(); await pick('32'); const t2 = await state();
  ok(t1.seen.length === 4 && t1.pick === 'n' && t2.done, `picturegraph Try it total: 4 real taps read each row, then 32 (${t1.seen}, ${t2.done})`);
  // no plan: free; a tap adds a circle, a second tap takes it away
  s0 = await cfgP(PG({ key: 10 }), { text: 'Which key is best?', ans: [], gives: [], answer: '' });
  const f0 = await state(); await click(await slotAt(0, 0, 'l')); const f1 = await state(); await click(await slotAt(0, 0, 'l')); const f2 = await state();
  ok(f0.free && JSON.stringify(f1.rows['0']) === '[1]' && JSON.stringify(f2.rows['0']) === '[]', `picturegraph no plan: free, a tap adds a circle, a tap takes it away (${JSON.stringify(f1.rows)} ${JSON.stringify(f2.rows)})`);
  ok(!p.errs.length, `picturegraph plans and Try it: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await p.evaluate(([C]) => { const c = eval(C)('picturegraph'); if (c.__t0) c.toast = c.__t0; c.dplan = null; c.reset(); }, [C]);
  await ctx.close();
  // Show me: new pictures pop in, the hops come one by one (Web Animations); with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'picturegraph');
    const a = await o.p.evaluate(async ([C]) => {
      const c = eval(C)('picturegraph'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init({ k: 'picturegraph', cats: ['Class A', 'Class B', 'Class C'], vals: [30, '?', 40], answers: [50], key: 10 }, c); Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'Draw the picture graph. 1 circle stands for 10 riyals. Class A30Class B50Class C40 Class B needs circles', ans: [], gives: [], answer: 'Answer: 5 circles' }); c.stp = null; c.mode = 'try'; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(120);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(300);
      const run = () => document.getAnimations().filter(x => x.playState === 'running' || x.playState === 'pending');
      const ic = c.v.box.querySelector('[data-id="ic-1-4"]'), hp = c.v.box.querySelector('[data-id="hc-1-4"]');
      const mid = { anims: run().length, icon: !!(ic && ic.getAnimations().length), hop: !!(hp && hp.getAnimations().length), ro: !!c.v.box.querySelector('[data-id="ro"]') };
      await sleep(5200);
      return { sw: !!sw, mid, fin: { anims: run().length } };
    }, [C]);
    const tag = `picturegraph Show me${rm ? ' (reduced motion)' : ''}`;
    if (!rm) {
      ok(a.sw && a.mid.anims > 0 && a.mid.icon && a.mid.hop && a.mid.ro, `${tag}: Class B's new circles pop in, the hops come one by one (${JSON.stringify(a.mid)})`);
      ok(a.fin.anims === 0, `${tag}: then it rests (${JSON.stringify(a.fin)})`);
    } else ok(a.sw && a.mid.anims === 0 && a.mid.ro, `${tag}: nothing moves, the step shows at once (${JSON.stringify(a.mid)})`);
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

async function roundingDemo(b) {
  if (!KEYS.includes('rounding')) return;
  console.log('22. Rounding: reads the problem (one number, lists, tables, round then + − × ÷), the lesson\'s answer is the judge, Show me plans, Try it by tapping, the rows of the guide, the steps animate');
  const { ctx, p } = await open(b); await tool(p, 'rounding');
  // [text, answer, want: { kind, ans: what each number rounds to, n steps, last words } or null: not a rounding problem, or an answer that does not fit]
  const CASES = [
    ['Round 6,482 to the nearest 100.', '6,500', { kind: 'one', ans: '6,500', n: 6, last: '6,482 rounds to 6,500.' }],
    ['Round 6,432 to the nearest 100.', '6,400', { kind: 'one', ans: '6,400', n: 6, last: '6,432 rounds to 6,400.' }],
    ['Round 6,982 to the nearest 100.', '7,000', { kind: 'one', ans: '7,000', n: 6, last: 'nearer 7,000 than 6,900' }],
    ['Round 4,650 to the nearest 100.', '4,700', { kind: 'one', ans: '4,700', n: 6, last: 'exactly halfway. 5 goes up.' }],
    ['Round 67 to the nearest 100.', '100', { kind: 'one', ans: '100', n: 6, last: '67 rounds to 100.' }],
    ['Round 37 to the nearest 100.', '0', { kind: 'one', ans: '0', n: 6, last: '37 rounds to 0.' }],
    ['Round 3.96 to the nearest tenth.', '4.0', { kind: 'one', ans: '4.0', n: 6, last: '3.96 rounds to 4.0.' }],
    ['Round 86 to the nearest 10. 86 is between 80 and 90. It is after halfway. 86 rounds to □', '90', { kind: 'one', ans: '90', n: 6, last: '86 rounds to 90.' }],
    ['Which hundred is each number closer to? Circle it. 486 is closer to 400 500 219 is closer to 200 300 651 is closer to 600 700', '500 · 200 · 700', { kind: 'list', ans: '500 200 700', n: 3, last: '700.' }],
    ['Estimate 34 + 44.', '70', { kind: 'est', ans: '30 40', n: 3, last: 'Now add: 30 + 40 = 70.' }],
    ['Estimate 812 − 389.', '400', { kind: 'est', ans: '800 400', n: 3, last: 'Now subtract: 800 − 400 = 400.' }],
    ['Estimate 4,812 × 2.', '10,000', { kind: 'est', ans: '5,000 2', n: 3, last: 'the exact answer is less than 10,000' }],
    ['Round 6,482 to the nearest 100.', '6,400', null],
    ['Measure the pencil to the nearest centimetre.', '7 cm', null],
    ['Work out 34 + 44.', '78', null],
  ];
  for (const [text, answer, want] of CASES) {
    const r = await p.evaluate(([text, answer]) => {
      const TK = window.AwsajTK, d = TK.defs.rounding, rd = window.AwsajRoundRead.read(text, answer); if (!rd) return null;
      const P = { text, answer, ex: null, ans: [], gives: [] }, S0 = d.init({ k: 'rounding' }, {}), plan = d.demo({ start: JSON.stringify(S0), s: S0, mode: 'show' }, P); if (!plan) return { plan: null };
      const says = plan.steps.map(st => { const e = document.createElement('div'); e.innerHTML = st.say; return e.textContent.replace(/\s+/g, ' ').trim(); });
      return { plan: true, kind: plan.kind, ans: plan.rd.items.map(x => x.ansS).join(' '), says, last: says[says.length - 1], anim: plan.steps.every(st => typeof st.anim === 'function') };
    }, [text, answer]);
    const tag = `rounding "${text.slice(0, 50)}" (${answer})`;
    if (!want) { ok(!r, `${tag}: not offered`); continue; }
    ok(r && r.plan, `${tag}: Show me has a plan`); if (!r || !r.plan) continue;
    ok(r.kind === want.kind && r.ans === want.ans, `${tag}: ${want.kind}, rounds to ${want.ans} (${r.kind}, ${r.ans})`);
    ok(r.says.length === want.n, `${tag}: ${want.n} steps (${r.says.length}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    ok(!r.says.some(x => /\.\.|NaN|undefined/.test(x)) && r.anim, `${tag}: clean words, every step animates (${r.says.join(' / ').slice(0, 200)})`);
  }
  // the table: every digit right of the circle is 0, each place in turn
  const tb = await p.evaluate(() => { const R = window.AwsajRoundRead; return ['3476.258', '62', '999'].map(n => R.places(n).map(e => R.item(n, e).ansS).join(' ')); });
  ok(tb[0] === '3,476.26 3,476.3 3,476 3,480 3,500 3,000' && tb[1] === '60 100' && tb[2] === '1,000 1,000', `rounding table: every place (${tb.join(' | ')})`);
  // Try it: a wrong tap gives a hint and stays; right taps finish
  const go = await p.evaluate(async () => {
    const TK = window.AwsajTK, zz = ms => new Promise(r => setTimeout(r, ms)), out = {};
    window.AwsajAplus.openTool({ k: 'rounding', n: '6,482', to: 100 }); await zz(500); const c = TK.last, d = c.def, msgs = []; const t0 = c.toast; c.toast = m => { msgs.push(m); t0(m); };
    const try1 = c.v.mrow.querySelector('[data-mode="try"]'); if (c.mode === 'show') try1.click(); await zz(80);
    const tap = async el => { d.tap(c, el, el.getBoundingClientRect()); await zz(60); };
    out.big = [...c.v.box.querySelectorAll('[data-hit="d"]')].every(x => x.getBoundingClientRect().width >= 40);
    const bad = [...c.v.box.querySelectorAll('[data-hit="d"]')].find(x => x !== d.tryTarget(c)); await tap(bad); out.wrong = [d.summary(c).st, msgs.length];
    for (let i = 0; i < 3; i++) await tap(d.tryTarget(c)); out.done = d.summary(c).done; out.svg = /6,500/.test(c.v.box.textContent);
    c.toast = t0; return out;
  });
  ok(go.big, 'rounding Try it: every digit is a big target');
  ok(go.wrong[0] === 1 && go.wrong[1] === 1, `rounding Try it: a wrong digit gets one hint and stays (${go.wrong.join(', ')})`);
  ok(go.done && go.svg, 'rounding Try it: place, neighbor, up the score: 6,500');
  ok(!p.errs.length, `rounding: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
  // on the lesson: the slide of four problems gives Rounding only to the one that rounds; its chip opens that problem
  const o = await open(b); await o.p.goto(BASE + 'lessons/g3-add-and-subtract-1s-10s-100s-and-1000s/index.html'); await o.p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajRounding, null, { timeout: 30000 }); await o.p.waitForTimeout(600);
  await o.p.keyboard.press('ArrowRight'); await o.p.waitForTimeout(400);
  const rows = await o.p.evaluate(() => [...document.querySelectorAll('#guideBody .gbest:not(.gbest-top)')].map(r => [...r.querySelectorAll('.gbb')].map(x => x.dataset.k).includes('rounding')));
  ok(rows.join() === 'false,false,false,true', `rounding: only the rounding problem of a warm-up offers it (${rows.join()})`);
  // the steps move, and with reduced motion nothing does
  const mv = async rm => { const q = await open(b, { rm }); const v = await q.p.evaluate(async () => { const zz = ms => new Promise(r => setTimeout(r, ms)); localStorage.setItem('awsajTK:mode', '"show"'); window.AwsajAplus.openTool({ k: 'rounding', n: '6,482', to: 100 }); await zz(700); const c = window.AwsajTK.last; if (c.mode !== 'show') c.v.mrow.querySelector('[data-mode="show"]').click(); const n = [];
    for (let i = 0; i < 5; i++) { c.v.dm.querySelector('[data-dm="next"]').click(); let m = 0; for (let k = 0; k < 5; k++) { await zz(40); m = Math.max(m, c.v.box.querySelector('svg').getAnimations({ subtree: true }).length); } n.push(m); await zz(1300); } return n; }); await q.ctx.close(); return v; };
  const [a1, a2] = await Promise.all([mv(false), mv(true)]);
  ok(a1.every(x => x > 0), `rounding: every step moves (${a1.join(', ')})`); ok(a2.every(x => !x), `rounding: reduced motion, nothing moves (${a2.join(', ')})`);
  ok(!o.p.errs.length, `rounding on a lesson: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`); await o.ctx.close();
}

// ---------------------------------------------------------------- screenshots for Tim (1366 x 768, normal and A+ x2)
async function geoboardDemo(b) {
  if (!KEYS.includes('geoboard')) return;
  console.log('21. Geoboard: Show me plans (perimeter with jump arcs, sides and corners, right angles, the name, draw a shape, a line, 1 of each line), the no-plan guard, Try it (real taps stretch the band, the first peg closes it, gentle hints), the picture fits its room, new parts pop in');
  const { ctx, p } = await open(b); await tool(p, 'geoboard');
  const GB = (size, ...shapes) => Object.assign({ k: 'geoboard', size }, shapes.length ? { shapes } : {});
  const R42 = GB(5, [[0, 0], [4, 0], [4, 2], [0, 2]]), SQ3 = GB(5, [[0, 0], [3, 0], [3, 3], [0, 3]]), TRI = GB(5, [[0, 0], [4, 0], [2, 3]]);
  const HEX = GB(5, [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]), PEN = GB(6, [[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]);
  const CASES = [
    // perimeter (G2 What is perimeter: = 1 cm; units when the problem gives no unit)
    ['Find the perimeter. = 1 cm', '12 cm (4 + 2 + 4 + 2)', R42, { kind: 'perim', n: 4, last: 'Add all 4 sides: 4 + 2 + 4 + 2. 12 cm.', eq: ['12 cm'], hops: true }],
    ['What is the perimeter of the square?', '12 units', SQ3, { kind: 'perim', n: 4, last: '3 + 3 + 3 + 3. 12 units.', eq: ['12 units'], hops: true }],
    // sides and corners (K build and draw shapes; vertices when the problem says vertices)
    ['Count the sides', '3', TRI, { kind: 'sides', n: 3, last: '3 sides and 3 corners. A triangle.', eq: ['3'] }],
    ['How many sides and vertices?', '6 sides, 6 vertices', HEX, { kind: 'sides', n: 3, last: '6 sides and 6 vertices. A hexagon.', eq: ['6', '6'] }],
    ['How many sides?', '5', PEN, { kind: 'sides', n: 3, last: '5 sides and 5 corners. A pentagon.', eq: ['5'] }],
    // right angles, the name
    ['How many right angles does a rectangle have?', '4', GB(6, [[0, 0], [4, 0], [4, 2], [0, 2]]), { kind: 'angles', n: 2, last: '4 right angles.', eq: ['4'] }],
    ['Name the shape.', 'triangle', GB(6, [[0, 0], [4, 0], [2, 3]]), { kind: 'name', n: 3, last: 'It is a triangle.', eq: ['triangle'] }],
    ['Name the shape.', 'square', SQ3, { kind: 'name', n: 3, last: '4 equal sides, 4 right angles. It is a square.', eq: ['square'] }],
    ['Name the shape.', 'rectangle', SQ3, { kind: 'name', n: 3, last: 'It is a rectangle.', eq: ['rectangle'], not: /long sides|short sides/ }],
    // draw a shape, a line, 1 of each line (G2 horizontal and vertical)
    ['Draw a hexagon.', '', HEX, { kind: 'draw', n: 3, last: '6 sides and 6 corners. A hexagon.', eq: ['6 sides'] }],
    ['Draw a horizontal line 4 squares long', '', GB(6), { kind: 'line', n: 3, last: 'The band goes across: 1, 2, 3, 4. A horizontal line.', eq: ['horizontal'], hops: true }],
    ['Draw a vertical line.', '', GB(5), { kind: 'line', n: 3, last: 'A vertical line.', eq: ['vertical'] }],
    ['Draw 1 horizontal line and 1 vertical line.', '', GB(5), { kind: 'hv', n: 3, last: '1 horizontal line and 1 vertical line.', eq: ['1', '1'] }],
    ['Find the area.', '8 square units', R42, { kind: 'count', n: 3, last: 'The area is 8 squares.', eq: ['8'] }],
    // no plan: the answer is not the band's (14 cm), a slanted side with no length, a claim, a set-up from another problem
    ['Find the perimeter.', '14 cm', R42, null],
    ['Find the perimeter of the triangle.', '12', TRI, null],
    ['Esraa says: “Only shape A is a hexagon.” Circle True or False.', 'True', HEX, null],
    ['4 × 5 cm = 20 cm', '', GB(6), null],
    ['What is the best name for this shape?', 'rhombus', GB(5, [[2, 0], [4, 2], [2, 4], [0, 2]]), null],
    ['Make a rectangle with a perimeter of 10 units.', '', GB(5), null],
    ['Perimeter means: the distance around, or the space inside?', '', GB(5, [[0, 0], [4, 0], [4, 3], [0, 3]]), null],
    ['Name the shape.', 'pentagon', TRI, null],
  ];
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs.geoboard, P = { text, ex: TK.probExpr(text), ans: (answer.match(/\d+/g) || []).map(Number), gives: [], answer };
      const S0 = d.init(cfg, {}); S0.col = {}; S0.ink = [];
      const c = { start: JSON.stringify(S0), s: S0, mode: 'show' }, plan = d.demo(c, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), pics = [];
      plan.steps.forEach(st => { st.run && st.run(S); pics.push(JSON.parse(JSON.stringify(S.dm || null))); });
      const txt = h => { const e = document.createElement('div'); e.innerHTML = h; return e.textContent.replace(/\s+/g, ' ').trim(); };
      const says = plan.steps.map(st => txt(st.say));
      const eqA = on => { const e = document.createElement('div'); e.innerHTML = plan.eq(on); return [...e.querySelectorAll('.eq-a')].map(x => x.textContent); };
      const echo = (() => { const e = document.createElement('div'); e.innerHTML = plan.steps[plan.steps.length - 1].say; const x = e.querySelector('.dm-echo'); return x ? x.textContent.replace(/^\s*Class echo\s*/, '').trim() : ''; })();
      // nothing gives the answer away before its step: no sum with the total, no read-out, no blue answer in the words
      const early = pics.slice(0, -1).some(V => V.ro != null || (V.sum || []).some(([, k]) => k === 'b')) || plan.steps.slice(0, -1).some(st => /dm-a/.test(st.say));
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0: eqA(false), eq1: eqA(true), early, echo,
        dots: says.some(x => /\.\./.test(x)), anim: plan.steps.slice(1).every(st => typeof st.anim === 'function'), hops: pics.some(V => (V.hops || []).length > 0), tr: !!plan.tr };
    }, [text, answer, cfg]);
    const tag = `geoboard "${text.slice(0, 40)}" (${JSON.stringify(cfg.shapes || cfg.size)}, "${answer.slice(0, 20)}")`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind, `${tag}: ${want.kind} (${r.kind})`);
    ok(r.n === want.n, `${tag}: ${want.n} steps (${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last) && /Class echo/.test(r.last), `${tag}: the last step says "${want.last}" with Why and Class echo ("${r.last}")`);
    if (want.not) ok(!r.says.some(x => want.not.test(x)), `${tag}: never says ${want.not} (${r.says.join(' / ').slice(0, 200)})`);
    ok(r.echo && r.echo.split(/[.!?:]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is plain, at most 7 words a chunk ("${r.echo}")`);
    ok(!r.dots, `${tag}: no double full stops`);
    ok(!r.eq0.length && JSON.stringify(r.eq1) === JSON.stringify(want.eq), `${tag}: the strip's answer boxes are empty, then ${JSON.stringify(want.eq)} in blue (${JSON.stringify(r.eq0)} -> ${JSON.stringify(r.eq1)})`);
    ok(!r.early, `${tag}: the answer shows only at the last step`);
    if (want.hops) ok(r.hops, `${tag}: jump arcs count the spaces`);
    ok(r.anim && r.tr, `${tag}: each step after the first animates; Try it has a task`);
  }
  // Try it on the live tool: real taps (the mouse, through the tool's gestures)
  const cfgP = async (cfg, P) => p.evaluate(async ([C, cfg, P]) => {
    const c = eval(C)('geoboard'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
    const S = d.init(cfg, c); S.col = {}; S.ink = []; S.rev = {}; S.all = false; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
    c.start = JSON.stringify(c.s); c.dplan = d.demo(c, P); c.stp = null; c.mode = 'try'; c.loaded = true; c.leaveSteps && c.leaveSteps(); c.draw(); await sleep(80);
    return d.summary(c);
  }, [C, cfg, P]);
  const state = () => p.evaluate(([C]) => { const c = eval(C)('geoboard'), d = c.def; return Object.assign(d.summary(c), { card: [...c.v.box.querySelectorAll('svg text')].map(x => x.textContent).join(' '), head: c.v.mrow ? (c.root.querySelector('.gbx-eq') || {}).textContent || '' : '', target: d.tryTarget(c) }); }, [C]);
  const clickPeg = async q => { const r = await p.evaluate(([C, q]) => { const el = eval(C)('geoboard').v.box.querySelector(`[data-peg="${q[0]},${q[1]}"] .gb-phit`); if (!el) return null; const b = el.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }, [C, q]); if (!r) return false; await p.mouse.click(r[0], r[1]); await p.waitForTimeout(140); return true; };
  // the rectangle: a 3 by 2 band gets "That is 3 by 2. Make it 4 by 2.", Clear, then the 4 by 2 band is right
  let s0 = await cfgP(R42, { text: 'Find the perimeter. = 1 cm', ans: [12], gives: [], answer: '12 cm (4 + 2 + 4 + 2)' });
  const t0 = await state();
  ok(s0.plan && s0.tr && s0.tr.mode === 'rect' && t0.tryBands.length === 0 && /Make a rectangle: 4 by 2/.test(t0.head) && /Tap pegs to stretch the band/.test(t0.card), `geoboard Try it: an empty board, "Make a rectangle: 4 by 2", the card says to tap pegs ("${t0.head}" / "${t0.card.slice(0, 80)}")`);
  for (const q of [[0, 0], [3, 0], [3, 2]]) await clickPeg(q); const t1 = await state();
  ok(t1.tryDraft && t1.tryDraft.length === 3 && t1.tryBands.length === 0, `geoboard Try it: real taps stretch the band peg by peg (${JSON.stringify(t1.tryDraft)})`);
  for (const q of [[0, 2], [0, 0]]) await clickPeg(q); const t2 = await state();
  ok(t2.tryBands.length === 1 && !t2.done && t2.hint === 'That is 3 by 2. Make it 4 by 2.' && /That is 3 by 2/.test(t2.card), `geoboard Try it: the first peg closes it; a 3 by 2 band gets a gentle hint ("${t2.hint}")`);
  await p.evaluate(([C]) => { const c = eval(C)('geoboard'), k = c.v.bar.querySelector('[data-t="clear"]'); if (k) k.click(); }, [C]); await p.waitForTimeout(120);
  const t3 = await state();
  for (const q of t3.target || []) await clickPeg(q); const t4 = await state();
  ok(t3.tryBands.length === 0 && t4.done && /Yes!/.test(t4.card) && /12 cm/.test(t4.head), `geoboard Try it: Clear, then the 4 by 2 band is right: Yes!, the answer in the strip (${t3.tryBands.length}, ${t4.done}, "${t4.head}")`);
  // a line: 3 spaces gets "That line is 3 spaces. Make it 4."; 4 spaces is right
  s0 = await cfgP(GB(6), { text: 'Draw a horizontal line 4 squares long', ans: [4], gives: [], answer: '' });
  await clickPeg([0, 2]); await clickPeg([3, 2]); const u1 = await state();
  await p.evaluate(([C]) => { const c = eval(C)('geoboard'); c.act(() => { c.s.tr.bands = []; c.s.tr.dr = null; c.s.tr.hint = ''; }); }, [C]); await p.waitForTimeout(80);
  for (const q of (await state()).target) await clickPeg(q); const u2 = await state();
  ok(s0.kind === 'line' && u1.hint === 'That line is 3 spaces. Make it 4.' && !u1.done && u2.done, `geoboard Try it line: 2 pegs make a line; 3 spaces gets a hint, 4 is right ("${u1.hint}", ${u2.done})`);
  // a colour swatch colours the next band
  await p.evaluate(([C]) => { const c = eval(C)('geoboard'), el = c.v.box.querySelector('[data-sw="purple"]'); if (el) c.def.tap(c, el, el.getBoundingClientRect()); }, [C]); await p.waitForTimeout(80);
  ok((await state()).pc === 'purple', `geoboard Try it: a colour swatch picks the band's colour`);
  // no plan: the free board, its old moves (a tap on pegs makes a band)
  s0 = await cfgP(GB(5), { text: 'Make a rectangle with a perimeter of 10 units.', ans: [10], gives: [], answer: '' });
  for (const q of [[0, 0], [2, 0], [2, 3], [0, 0]]) await clickPeg(q); const f1 = await state();
  ok(!s0.plan && f1.bands.length === 1 && f1.bands[0].sides === 3, `geoboard no plan: the free board, taps on pegs make a band (${f1.bands.length}, ${f1.bands[0] && f1.bands[0].sides} sides)`);
  ok(!p.errs.length, `geoboard plans and Try it: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await p.evaluate(([C]) => { const c = eval(C)('geoboard'); c.dplan = null; c.reset(); }, [C]);
  await ctx.close();
  // Show me on a real problem (G2 What is perimeter, slide 21): the picture fits its room beside the slide; step 2's arcs
  // pop in (Web Animations), with reduced motion nothing moves
  for (const rm of [false, true]) {
    const o = await open(b, { rm }); await tool(o.p, 'geoboard');
    const a = await o.p.evaluate(async ([C]) => {
      const c = eval(C)('geoboard'), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms));
      const S = d.init({ k: 'geoboard', size: 5, shapes: [[[0, 0], [4, 0], [4, 2], [0, 2]]] }, c); S.col = {}; S.ink = []; S.rev = {}; S.all = false; Object.keys(c.s).forEach(k => delete c.s[k]); Object.assign(c.s, S);
      c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text: 'Find the perimeter. = 1 cm', ans: [12], gives: [], answer: '12 cm (4 + 2 + 4 + 2)' }); c.stp = null; c.mode = 'try'; c.loaded = true; c.draw(); await sleep(60);
      const sw = c.v.mrow.querySelector('[data-mode="show"]'); if (sw) sw.click(); await sleep(150);
      const nx = () => c.v.dm.querySelector('[data-dm="next"]');
      if (nx()) nx().click(); await sleep(120);
      const run = document.getAnimations().filter(x => x.playState === 'running').length, hops = c.v.box.querySelectorAll('[data-id^="h0"], [data-id^="h1"]').length;
      for (let i = 0; i < 3; i++) { if (nx()) nx().click(); await sleep(60); }
      await sleep(1500);
      const svg = c.svg(), sb = svg.getBoundingClientRect(), dm = c.v.dm.getBoundingClientRect(), pic = c.v.pic.getBoundingClientRect();
      return { sw: !!sw, run, hops, all: !!c.s.all, tall: c.root.classList.contains('wy-tall'), over: sb.bottom > dm.top + 2 && sb.top < dm.bottom && dm.height > 0, svgH: sb.height, picH: pic.height,
        sum: [...svg.querySelectorAll('[data-id="sum"] text')].map(x => x.textContent).join('').replace(/\s+/g, '') };
    }, [C]);
    const tag = `geoboard Show me${rm ? ' (reduced motion)' : ''}`;
    ok(a.sw && a.hops > 0, `${tag}: step 2 draws jump arcs (${a.hops})`);
    if (!rm) ok(a.run > 0, `${tag}: new parts pop in (${a.run} running)`); else ok(a.run === 0, `${tag}: nothing moves (${a.run} running)`);
    ok(a.all && a.sum === '4+2+4+2=12', `${tag}: the last step is the answer, 4 + 2 + 4 + 2 = 12 (${a.sum})`);
    ok(!a.tall && !a.over, `${tag}: the picture fits its room and never covers the step card (tall ${a.tall}, over ${a.over})`);
    ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
    await o.ctx.close();
  }
}

// ---------------------------------------------------------------- 22: the multiplication chart and the 1 to 100 chart
async function chartDemo(b) {
  if (!KEYS.includes('multchart') && !KEYS.includes('hundred')) return;
  console.log('22. Multiplication chart and 1 to 100 chart: a Show me plan for every kind of problem, no plan when the numbers do not agree with the answer, each step animates and lands on the still picture');
  const { ctx, p } = await open(b); if (KEYS.includes('multchart')) await tool(p, 'multchart'); else await tool(p, 'hundred');
  const M = o => Object.assign({ k: 'multchart' }, o), H = o => Object.assign({ k: 'hundred' }, o);
  // [text, answer, set-up, want: { kind, n steps, last words, eq answer boxes, blue: the numbers marked blue at the end }]
  const CASES = [
    ['7 × 9 =', '', M({ hit: [7, 9] }), { kind: 'mul', n: 3, last: 'So 7 × 9 = 63.', eq: ['63'], blue: [63] }],
    ['Find the missing number. 6 × ? = 24', '4', M(), { kind: 'miss', n: 3, last: 'So 6 × 4 = 24.', eq: ['4'], blue: [4] }],
    ['36 ÷ 4 =', '9', M(), { kind: 'div', n: 3, last: 'So 36 ÷ 4 = 9.', eq: ['9'], blue: [9] }],
    ['26 ÷ 4 =', '6 r 2', M(), { kind: 'rem', n: 4, last: 'So 26 ÷ 4 = 6 r 2.', eq: ['6 r 2'], blue: [6] }],
    ['4 × 30 =', '120', M(), { kind: 'tens', n: 3, last: '12 × 10 = 120.', eq: ['120'], blue: [12] }],
    ['5,600 ÷ 80 =', '70', M(), { kind: 'dtens', n: 3, last: 'So 5,600 ÷ 80 = 70.', eq: ['70'], blue: [] }],
    ['Work out 2 × 9 × 5.', '2 × 5 = 10. 10 × 9 = 90.', M(), { kind: 'chain', n: 4, last: 'So 2 × 9 × 5 = 90.', eq: ['90'], blue: [90] }],
    ['5 shirts. 2 shorts. How many outfits? ? × ? = ', '5 × 2 = 10', M(), { kind: 'mul', n: 3, last: 'So 5 × 2 = 10.', eq: ['10'], blue: [10] }],
    ['Circle all the multiples of 9. a) 27b) 36c) 49d) 72', 'a) 27, b) 36 and d) 72', M(), { kind: 'list', n: 3, last: 'The numbers are 27 36 72.', eq: [], blue: [27, 36, 72] }],
    ['Find the first common multiple of 8 and 12.', '24 (the next is 48)', M(), { kind: 'common', n: 3, last: 'both columns: 24.', eq: ['24'], blue: [24, 24] }],
    ['Is 24 a multiple of 6?', 'Yes', M(), { kind: 'is', n: 3, last: 'Yes, 24 is a multiple of 6.', eq: ['Yes'], blue: [24] }],
    ['Is 51 a multiple of 6?', 'No', M(), { kind: 'is', n: 3, last: 'No, 51 is not a multiple of 6.', eq: ['No'], blue: [] }],
    ['Find all the factor pairs of 24.', '1 × 24, 2 × 12, 3 × 8, 4 × 6', M(), { kind: 'pairs', n: 4, last: 'All the pairs: 1 × 24 2 × 12 3 × 8 4 × 6.', eq: [], blue: [24, 24, 24] }],
    ['7 × 9 =', '64', M({ hit: [7, 9] }), null],
    ['Is 24 a multiple of 6?', 'No', M(), null],
    ['Find the area.', '24 cm²', M(), null],
    ['Is 96 a multiple of 4?', 'Yes', M(), { kind: 'part', n: 4, last: '20 + 4 = 24. So 96 = 24 × 4. Yes.', eq: ['Yes'], blue: [] }],
    ['Is 97 a multiple of 4?', 'Yes', M(), null],
    ['Count in 5s: 5, 10, 15,', '20', H({}), { kind: 'seq', n: 2, last: '15 and 5 more is 20.', eq: [], blue: [20] }],
    ['Fill in the missing numbers. 605436', '48, 42, 30', H({ multiples: 6 }), { kind: 'seq', n: 4, last: '36 and 6 less is 30.', eq: [], blue: [30, 42, 48] }],
    ['Start at 71. Subtract 4 each time.', '67, 63, 59', H({}), { kind: 'seq', n: 4, last: '63 and 4 less is 59.', eq: [], blue: [59, 63, 67] }],
    ['24 + 23 =', '47', H({}), { kind: 'add', n: 4, last: 'So 24 + 23 = 47.', eq: ['47'], blue: [47] }],
    ['60 − 24 =', '36', H({}), { kind: 'sub', n: 4, last: 'So 60 − 24 = 36.', eq: ['36'], blue: [36] }],
    ['What is 10 more than 32?', '42', H({}), { kind: 'more', n: 3, last: '10 more than 32 is 42.', eq: ['42'], blue: [42] }],
    ['I say 10. You say the next number. 10?', '11', H({}), { kind: 'next', n: 3, last: '11 comes after 10.', eq: ['11'], blue: [11] }],
    ['2 tens and 6 ones. How many?', '26', H({}), { kind: 'place', n: 3, last: '2 tens and 6 ones is 26.', eq: ['26'], blue: [26] }],
    ['Which number is fifty? Circle. 1550', '', H({}), { kind: 'place', n: 2, last: '5 tens is 50.', eq: ['50'], blue: [50] }],
    ['Circle the smaller number. 4664', '46', H({}), { kind: 'bigger', n: 3, last: 'So 46 is the smaller number.', eq: ['46'], blue: [46] }],
    ['Is 38 odd or even?', 'even', H({}), { kind: 'oddeven', n: 3, last: '38 is even.', eq: ['even'], blue: [38] }],
    ['Circle the multiples of 6: 12, 16, 24, 32, 36', '12, 24, 36', H({}), { kind: 'multiples', n: 3, last: 'Not multiples: 16, 32.', eq: [], blue: [12, 24, 36] }],
    ['Find the first common multiple of 8 and 12.', '24', H({}), { kind: 'common', n: 3, last: 'In both counts: 24.', eq: ['24'], blue: [24] }],
    ['Is 24 a multiple of 6?', 'Yes', H({}), { kind: 'is', n: 3, last: 'Yes, 24 is a multiple of 6.', eq: ['Yes'], blue: [24] }],
    ['Write the prime numbers to 30.', '2, 3, 5, 7, 11, 13, 17, 19, 23, 29', H({}), { kind: 'primes', n: 4, last: 'The prime numbers to 30 are 2 3 5 7 11 13 17 19 23 29.', eq: [], blue: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29] }],
    ['24 + 23 =', '48', H({}), null],
    ['Is 38 odd or even?', 'odd', H({}), null],
    ['Count the dots in the ten frame.', '', H({}), null],
    ['Circle the bigger number. 3663', '36', H({}), null],
    // tk/chartplan2.js: the kinds added for the rest of the chart problems (22 Dec)
    ['True or False? Circle. 9 × 3 = 3 × 9 True False 9 × 4 = 35 True False', 'True; False (36)', M({ col: 9 }), { kind: 'claims', n: 2, last: 'Row 9 and column 4 meet at 36. It is not 35, so 9 × 4 = 35 is False.', eq: [], blue: [36] }],
    ['Is it true or false? Every even number is divisible by 4.', 'False. 6 is even, but 6 ÷ 4 = 1 r 2.', M(), { kind: 'subset', n: 2, last: 'Now the 4s column. 2 is not there, so it is False.', eq: [], blue: [2] }],
    ['Divide. 18 ÷ 6 = 72 ÷ 9 =', '', M({ col: 6 }), { kind: 'facts', n: 2, last: 'Read down the 9s column to 72. It is row 8. 72 ÷ 9 = 8.', eq: ['3', '8'], blue: [8] }],
    ['Is 7,425 divisible by 3, 9 and 5?', 'Yes, yes, yes', M(), { kind: 'rule', n: 4, last: 'The ones digit is 5. Divisible by 5? Yes.', eq: [], blue: [] }],
    ['Find the common factors of 20 and 32.', '1, 2, 4', M(), { kind: 'comfac', n: 3, last: 'Common factors of 20 and 32: 1 2 4.', eq: ['1, 2, 4'], blue: [4] }],
    ['Find the common multiples of 4 and 10 to 100.', '20, 40, 60, 80 and 100', M(), { kind: 'common', n: 4, last: 'Common multiples of 4 and 10: 20 40 60 80 100.', eq: ['20, 40, 60, 80, 100'], blue: [20, 40, 60, 80, 100] }],
    ['Compare. Circle <, > or =. 7 × 5 ? 5 × 8 <>=', '< (7 fives is less than 8 fives)', M({ col: 5 }), { kind: 'compare', n: 3, last: '35 is less than 40. So 7 × 5 < 5 × 8.', eq: ['<'], blue: [] }],
    ['Complete. ? = 7 × 10', '70', M(), { kind: 'turned', n: 2, last: 'Row 7 and column 10 meet at 70. So 70 = 7 × 10.', eq: ['70'], blue: [70] }],
    ['For every 1 teacher there are 5 students. There are 3 teachers. How many students?', '15', M(), { kind: 'ratio', n: 3, last: 'Column 3, row 5: 15. So 3 teachers go with 15 students.', eq: ['15'], blue: [15] }],
    ['Find the rule. Write the missing output. In1234Out102030Rule:', '', M({ col: 10 }), { kind: 'table', n: 3, last: 'Every pair fits. The rule is multiply by 10.', eq: ['multiply by 10'], blue: [10, 20, 30, 40] }],
    ['Look at the 10 column. Write the last digit of every product.Every product ends in .0', '', M({ col: 10 }), { kind: 'pattern', n: 3, last: 'Every number ends in 0.', eq: [], blue: [] }],
    ['Here is an array: 4 rows of 7. Write a × fact and a ÷ fact. × = ÷ =', '', M({ col: 4 }), { kind: 'family', n: 3, last: 'row 4: 28 ÷ 7 = 4. In the 4s column it is row 7: 28 ÷ 4 = 7.', eq: ['28'], blue: [4, 7] }],
    ['248 ÷ 2 =', '124', M(), { kind: 'part', n: 5, last: 'Add the parts: 100 + 20 + 4 = 124. So 248 ÷ 2 = 124.', eq: ['124'], blue: [] }],
    ['16 × 10 =', '160', M(), { kind: 'split', n: 4, last: 'Add: 100 + 60 = 160. So 16 × 10 = 160.', eq: ['160'], blue: [] }],
    ['Find 3/5 of 40.', '24', M(), { kind: 'fraction', n: 3, last: 'arts of 8. Row 3 and column 8 meet at 24. So 3/5 of 40 = 24.', eq: ['24'], blue: [24] }],
    ['Find all the factors of 7 and of 8. Prime or composite?', '7: 1, 7 (prime). 8: 1, 2, 4, 8 (composite).', M(), { kind: 'factors', n: 2, last: 'Look for 8: 1 × 8 2 × 4. 8 has 4 factors: 1, 2, 4, 8. Not prime.', eq: [], blue: [8, 8] }],
    ['Circle the common factor of 14 and 21.', '5', M(), null],
    ['Find 3/5 of 40.', '25', M(), null],
    ['Compare. Circle <, > or =. 7 × 5 ? 5 × 8 <>=', '>', M({ col: 5 }), null],
    ['Count in 3s from 0. Do you say these numbers? 9: Yes No 11: Yes No', '9: Yes · 11: No', H({ multiples: 3, window: [1, 30], hide: [] }), { kind: 'claims', n: 2, last: '11 is in the 3s count? Count in 3s: 3, 6, 9, 12. We jump over 11. No.', eq: [], blue: [] }],
    ['Every multiple of 10 is a multiple of 5. True or False', 'True', H(), { kind: 'subset', n: 2, last: 'Are they all in the 5s? Yes. True.', eq: [], blue: [] }],
    ['Is 7,425 divisible by 3, 9 and 5?', 'Yes, yes, yes', H(), { kind: 'rule', n: 4, last: 'The ones digit is 5. Divisible by 5? Yes.', eq: [], blue: [] }],
    ['Fill in the 120 chart. 969799106108110116117119', '98, 100 · 107, 109 · 118, 120', H({ end: 120, window: [91, 120], hide: [98, 100, 107, 109, 118, 120] }), { kind: 'fill', n: 4, last: 'After 117 comes 118. After 119 comes 120.', eq: [], blue: [98, 100, 107, 109, 118, 120] }],
    ['There are 5 bags. Each bag has 10 balloons. How many balloons in all? Count in 10s.', '50', H(), { kind: 'groups', n: 3, last: '5 bags of 10 are 50. So 5 × 10 = 50.', eq: ['50'], blue: [50] }],
    ['Saad starts at 6 and counts in 10s. Will Saad say 26? 616 Yes No', 'Yes. 6, 16, 26, 36, 46: the ones digit stays 6.', H({ shade: [6, 16, 26, 36, 46], window: [1, 50] }), { kind: 'say', n: 3, last: 'The count lands on 26. Yes.', eq: ['Yes'], blue: [26] }],
    ['Rami counts in 3s. Which number is wrong? 222528303437 It should be .', '30 is wrong. It should be 31.', H({ shade: [22, 25, 28], window: [21, 40] }), { kind: 'wrong', n: 2, last: '30 is not in the count. After 28 comes 31.', eq: ['30'], blue: [30] }],
    ['Use the cards. Find two pairs that make 100. One card is left over. 3745635564 + = 100 + = 100', '37 + 63 = 100 · 45 + 55 = 100 (64 is left)', H({ window: [31, 100] }), { kind: 'make100', n: 2, last: 'Start at 45. Down 5 rows is 50. On 5 more is 100. So 45 + 55 = 100.', eq: ['37 + 63', '45 + 55'], blue: [100] }],
    ['Start at 71. Amal counts on from 71. Circle the numbers Amal says. 60 76 80 99', '76, 80, 99', H(), { kind: 'ahead', n: 3, last: 'They say: 76 80 99.', eq: [], blue: [76, 80, 99] }],
    ['Write the numbers from smallest to greatest. 84, 14, 48', '14, 48, 84', H(), { kind: 'order', n: 3, last: 'Read down the chart: 14 48 84.', eq: ['14, 48, 84'], blue: [14, 48, 84] }],
    ['Sort the numbers into the Venn diagram. Multiples of 2 and multiples of 9. 4, 9, 14, 18, 27, 36, 40, 45', 'both: 18, 36', H(), { kind: 'venn', n: 4, last: 'Both: 18 36. Only 2s: 4, 14, 40. Only 9s: 9, 27, 45.', eq: [], blue: [18, 36] }],
    ['Count the money. 50 dh, 25 dh, 10 dh, 5 dh. How much?', '90', H(), { kind: 'money', n: 4, last: 'One 5 dh from 85: 90. We land on 90 dh.', eq: ['90'], blue: [90] }],
    ['Count back in 10s. Complete the track. 40200', '50, 30, 10', H({ hide: [10, 30, 50] }), { kind: 'seq', n: 4, last: '20 and 10 less is 10.', eq: [], blue: [10, 30, 50] }],
    ['59 is to the left of the midpoint. Is this correct?', 'No', H(), { kind: 'bigger', n: 3, last: 'On a line, more is to the right. No.', eq: ['No'], blue: [59] }],
    ['Circle the number that is less. a) 74b) 79c) 77', 'a) 74', H(), { kind: 'order', n: 3, last: 'Read along the row: 74 77 79.', eq: ['74, 77, 79'], blue: [74, 77, 79] }],
    ['Circle the multiples of 10. How do you know? 7055300806 I know is a multiple of 10 because', '70 and 300. They end in 0.', H({ multiples: 10 }), { kind: 'multiples', n: 3, last: 'Multiples of 10: 70. 300 is past the chart. The ones digit is 0, so it fits.', eq: [], blue: [70] }],
    ['Estimate where 45 goes on the number line.', '45', H(), null],
    ['Which pairs have only one common factor? Circle them. 9 and 106 and 87 and 114 and 12', '9 and 10, 7 and 11', M({ col: 3 }), { kind: 'comfac', n: 3, last: 'Common factors of 9 and 10: 1. 9 and 10 share only 1. So do 7 and 11.', eq: ['1'], blue: [1] }],
    ['Tick the boxes. Number÷ 3?÷ 4?÷ 12?3693', '36: all three. 93: ÷ 3', M({ col: 12 }), { kind: 'is', n: 3, last: '36 is in the column. Yes, 36 is a multiple of 12. 36 is in the 3s, the 4s and the 12s. 93 is only in the 3s.', eq: ['Yes'], blue: [36] }],
    ['2/5 = 20', '8/20', M({ col: 4 }), { kind: 'mul', n: 3, last: 'Both parts × 4: 2/5 = 8/20.', eq: ['20'], blue: [20] }],
    ['Two prime numbers add to 30. Find 2 pairs. + = 30 + = 30', '7 + 23, 11 + 19, 13 + 17 (any two).', H({ window: [1, 30] }), { kind: 'primes', n: 4, last: 'Pairs that make 30: 7 + 23 11 + 19 13 + 17.', eq: [], blue: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29] }],
    ['Every multiple of 5 is a multiple of 10. True or False', 'True', H(), null],
    // the same problems as the slides give their words now, with spaces between the cards
    ['Rami counts in 3s. Which number is wrong? 22 25 28 30 34 37 It should be .', '30 is wrong. It should be 31.', H({ shade: [22, 25, 28], window: [21, 40] }), { kind: 'wrong', n: 2, last: '30 is not in the count. After 28 comes 31.', eq: ['30'], blue: [30] }],
    ['Circle the prime number. 9 15 17 21', '', H({ shade: [9, 15, 17, 21] }), { kind: 'primes', n: 3, last: 'The prime number in the problem is 17.', eq: [], blue: [17] }],
    ['★★ Write the answers under the line. TO1510+ TO7210−', '25 · 62', H({ shade: [15] }), { kind: 'add', n: 3, last: 'So 15 + 10 = 25. The same way, 72 − 10 = 62: 1 row up.', eq: ['25'], blue: [25] }],
    ['★★ Circle the number that does not belong. Count in 2s: 2 4 6 9 10 Count in 5s: 15 20 26 30 35', '9 · 26', H({ multiples: 2, window: [1, 10] }), { kind: 'multiples', n: 3, last: '9 does not belong in the 2s. In the 5s, it is 26.', eq: [], blue: [2, 4, 6, 10] }],
    ['★★★ Find the missing numbers. 48453933', 'Rule: subtract 3. 42 and 36', H({ shade: [48, 45, 42, 39, 36, 33], window: [1, 50] }), { kind: 'seq', n: 3, last: '39 and 3 less is 36.', eq: [], blue: [36, 42] }],
    ['Count the cubes in 3s. Keep counting.', '18, 21', H({ window: [1, 30], multiples: 3, hide: [18, 21] }), { kind: 'seq', n: 3, last: '18 and 3 more is 21.', eq: [], blue: [18, 21] }],
    ['★★ Circle all the facts that equal 96. a) 8 × 12 b) 12 × 8 c) 9 × 12 d) 10 × 12', 'a) 8 × 12 and b) 12 × 8', M({ hit: [8, 12] }), { kind: 'mul', n: 3, last: '12 × 8 is 96 too.', eq: ['96'], blue: [96] }],
    ['Here is an array: 4 groups of 3. Write 4 facts. 4 columns of 3 × = × = ÷ = ÷ =', '4 × 3 = 12, 3 × 4 = 12, 12 ÷ 3 = 4, 12 ÷ 4 = 3', M({ col: 3, hit: [4, 3] }), { kind: 'mul', n: 3, last: 'So 4 × 3 = 12.', eq: ['12'], blue: [12] }],
    ['Rami counts in 3s. Which number is wrong? 222528303437 It should be .', '31 is wrong.', H({ shade: [22, 25, 28], window: [21, 40] }), null],
  ].filter(c => KEYS.includes(c[2].k));
  for (const [text, answer, cfg, want] of CASES) {
    const r = await p.evaluate(([text, answer, cfg]) => {
      const TK = window.AwsajTK, d = TK.defs[cfg.k], P = { text, ex: TK.probExpr(text), ans: TK.numsIn(answer), gives: [], answer };
      const S0 = d.init(cfg, {}); S0.col = {}; S0.ink = []; S0.rev = S0.rev || {};
      const plan = d.demo({ start: JSON.stringify(S0), s: S0, mode: 'show' }, P); if (!plan) return { plan: null };
      const S = JSON.parse(JSON.stringify(S0)), el = document.createElement('div'), txt = h => { el.innerHTML = h.replace(/<br>/g, ' '); return el.textContent.replace(/\s+/g, ' ').trim(); };
      const blue = () => cfg.k === 'hundred' ? Object.keys(S.sh).filter(v => S.sh[v] === '#1857b8').map(Number)
        : Object.keys(S.mk || {}).filter(k => S.mk[k] === 'a').map(k => { const [r, c] = k.split('_').map(Number); return r && c ? r * c : r || c; }).concat(S.hit && S.rev.p ? [S.hit[0] * S.hit[1]] : []);
      const pics = plan.steps.map(st => { st.run(S); return blue(); }), says = plan.steps.map(st => txt(st.say));
      const eqA = on => { el.innerHTML = plan.eq(on); return [...el.querySelectorAll('.eq-a')].map(x => x.textContent); }, eq0 = eqA(false), eq1 = eqA(true);
      el.innerHTML = plan.steps[plan.steps.length - 1].say; const x = el.querySelector('.dm-echo');
      return { plan: true, kind: plan.kind, n: says.length, says, last: says[says.length - 1], eq0, eq1, blue: pics[pics.length - 1].sort((a, b) => a - b), echo: x ? x.textContent.replace(/^\s*Class echo\s*/, '').trim() : '' };
    }, [text, answer, cfg]);
    const tag = `${cfg.k} "${text.slice(0, 44)}" ("${answer.slice(0, 20)}")`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan (${r.kind})`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind && r.n === want.n, `${tag}: ${want.kind}, ${want.n} steps (${r.kind}, ${r.n}: ${r.says.join(' / ').slice(0, 260)})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last), `${tag}: the last step says "${want.last}" with Why ("${r.last}")`);
    ok(r.echo && r.echo.split(/[.!?:]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is at most 7 words a chunk ("${r.echo}")`);
    ok(!r.eq0.length && JSON.stringify(r.eq1) === JSON.stringify(want.eq), `${tag}: the answer box is empty, then ${JSON.stringify(want.eq)} (${JSON.stringify(r.eq0)} -> ${JSON.stringify(r.eq1)})`);
    ok(JSON.stringify(r.blue) === JSON.stringify(want.blue), `${tag}: blue at the end: ${want.blue} (${r.blue})`);
  }
  ok(!p.errs.length, `chart plans: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
  // the live tool: each step moves, then stands exactly as the still picture; with reduced motion nothing moves
  const LIVE = [['multchart', { k: 'multchart', hit: [7, 9] }, '7 × 9 =', '63'], ['hundred', { k: 'hundred' }, '24 + 23 =', '47']].filter(x => KEYS.includes(x[0]));
  for (const [k, cfg, text, answer] of LIVE) {
    const still = [];
    for (const rm of [true, false]) {
      const o = await open(b, { rm }); await tool(o.p, k);
      const a = await o.p.evaluate(async ([C, k, cfg, text, answer]) => {
        const c = eval(C)(k), d = c.def, sleep = ms => new Promise(r => setTimeout(r, ms)), out = [];
        const S = d.init(cfg, c); S.col = {}; S.ink = []; S.rev = S.rev || {}; S.all = false; Object.keys(c.s).forEach(x => delete c.s[x]); Object.assign(c.s, S);
        c.start = JSON.stringify(c.s); c.dplan = d.demo(c, { text, ans: window.AwsajTK.numsIn(answer), gives: [], answer }); c.stp = null; c.mode = 'try'; c.loaded = cfg; c.draw();
        c.v.mrow.querySelector('[data-mode="show"]').click();
        for (let i = 0; i < c.dplan.steps.length; i++) {
          if (i) c.v.dm.querySelector('[data-dm="next"]').click();
          let run = 0; for (let j = 0; j < 8; j++) { await sleep(50); const svg = c.svg(); run = Math.max(run, svg.getAnimations({ subtree: true }).filter(x => x.playState === 'running').length + svg.querySelectorAll('.mo-x').length); }
          for (let j = 0; j < 70 && (c.svg().querySelector('.mo-x') || c.svg().getAnimations({ subtree: true }).some(x => x.playState === 'running')); j++) await sleep(60);
          await sleep(60); const e = c.svg().cloneNode(true);
          out.push({ run, left: e.querySelectorAll('.mo-x').length, pic: [...e.querySelectorAll('rect, circle, text, path')].map(x => [x.tagName, x.getAttribute('class'), x.getAttribute('fill'), x.textContent, x.style.opacity].join('|')).join('\n') });
        }
        return out;
      }, [C, k, cfg, text, answer]);
      const tag = `${k} Show me ${text}${rm ? ' (reduced motion)' : ''}`;
      if (rm) { a.forEach(x => still.push(x.pic)); ok(a.every(x => !x.run), `${tag}: nothing moves (${a.map(x => x.run)})`); }
      else { ok(a.every(x => x.run > 0), `${tag}: every step moves (${a.map(x => x.run)})`); ok(a.every((x, i) => !x.left && x.pic === still[i]), `${tag}: each step ends on the still picture`); }
      ok(!o.p.errs.length, `${tag}: no console errors (${o.p.errs.join(' | ').slice(0, 200)})`);
      await o.ctx.close();
    }
  }
}

// ------------------------------------------------- 23: the zoom number line in blocks (whole numbers, decimals, rounding)
async function zoomDemo(b) {
  if (!KEYS.includes('zoomline')) return;
  console.log('23. Zoom number line: count the tens, open the next ten, count the ones; decimals; rounding; each step moves; no plan when the answer does not fit');
  const Z = o => Object.assign({ k: 'zoomline' }, o), T = n => Z({ n, from: 0, to: 100, levels: 2, answer: n });
  // [the problem's words, its answer, the set-up, { kind, steps, last step has, blue answer(s) in the picture }], null = no plan
  const CASES = [
    ['Write the number the arrow points to. It is between □ and □. It is □.', 'Between 40 and 50. It is 47.', T(47), { kind: 'tens', n: 4, last: 'The arrow is on 47.', blue: ['47'] }],
    ['Write the numbers the arrows point to. The arrows show □ and □.', '72 and 78', T(72), { kind: 'tens', n: 4, last: 'The next arrow is on 78.', blue: ['72', '78'] }],
    ['0 to 100 in 10s. Write the number the arrow points to.', '70', T(70), { kind: 'tens', n: 3, last: 'The arrow is on 70.', blue: ['70'] }],
    ['Asma says the arrow is on 58. Find the mistake. The arrow is on □.', 'Asma counted in 10s. Each interval is 1, so the arrow is on 31.', Z({ n: 31, from: 28, to: 38, levels: 1 }), { kind: 'tens', n: 3, last: 'The arrow is on 31, not 58.', blue: ['31'] }],
    ['Estimate the number the arrow points to. It is between □ and □. It is about □.', 'Between 50 and 60. About 58 (57, 58 or 59).', T(58), { kind: 'tens', n: 4, last: 'The arrow is about 58. 57 and 59 are close too.', blue: ['58'] }],
    ['Amir says: “The arrow is on 28.” Noor says: “The arrow is on 22.” Who is right? Circle the name.', 'Amir. The arrow is past halfway, closer to 30.', T(28), { kind: 'tens', n: 4, last: 'Amir is right.', blue: ['28'] }],
    ['Draw arrows to show sixty-one and sixty-eight.', '61: 1 mark after 60. 68: 2 marks before 70.', T(61), { kind: 'tens', n: 4, last: 'Draw an arrow at 68.', blue: ['61', '68'] }],
    ['Draw arrows to estimate 43, 97 and sixty-one.', '43: just past 40. 97: close to 100. 61: just past 60.', T(43), { kind: 'tens', n: 4, last: '61 is just past 60.', blue: ['61'] }],
    ['Salma spills paint on the number line. The paint covers a number. What can the number be? It could be □ or □.', 'Any 2 numbers between 40 and 60, e.g. 45 and 52.', T(45), { kind: 'tens', n: 3, last: 'Any number between 40 and 60', blue: ['45', '52'] }],
    ['4 ones, 2 tenths, 3 hundredths. Write the number. □', '4.23', Z({ n: 4.23, from: 4, to: 5 }), { kind: 'place', n: 5, last: '4 + 0.2 + 0.03 = 4.23.', blue: ['4.23'] }],
    ['Round 384 to the nearest 100. 384 rounds to □.', '400', Z({ n: 384, from: 300, to: 400, showHalf: true, round: '100' }), { kind: 'round', n: 4, last: '384 is after halfway. Round up to 400.', blue: [] }],
    ['Round 650 to the nearest 100.', '700', Z({ n: 650, round: '100' }), { kind: 'round', n: 4, last: '650 is halfway. Round up to 700.', blue: [] }],
    ['Round 6.51 to the nearest tenth.', '6.5', Z({ n: 6.51, round: '0.1' }), { kind: 'round', n: 4, last: 'Round down to 6.5.', blue: [] }],
    ['Round 4,682 to the nearest thousand.', '5,000', Z({ n: 4500, round: '1000' }), { kind: 'round', n: 4, last: '4,682 is after halfway. Round up to 5,000.', blue: [] }],
    ['Estimate 5,867 − 2,134. Round to the nearest 1,000. □ − □ = □', '6,000 − 2,000 = 4,000', Z({ n: 5867, round: '1000' }), { kind: 'est', n: 5, last: '6,000 − 2,000 = 4,000. So 5,867 − 2,134 is about 4,000.', blue: [] }],
    ['Round 4,996 to the nearest 100 and 2,006 to the nearest 1,000. 4,996 → □ 2,006 → □', '5,000 ; 2,000', Z({ n: 4996, round: '100' }), { kind: 'est', n: 4, last: '2,006 is before halfway. Round down to 2,000.', blue: [] }],
    ['Round 7.349. nearest whole number: □ nearest tenth: □ nearest hundredth: □', '7 ; 7.3 ; 7.35', Z({ n: 7.349, round: '1' }), { kind: 'many', n: 4, last: 'Round up to 7.35.', blue: [] }],
    ['Round each number to the nearest 10. 34 → □ 145 → □ 898 → □', '30 ; 150 ; 900', Z({ n: 145, round: '10' }), { kind: 'many', n: 4, last: '898 is after halfway (895). Round up to 900.', blue: [] }],
    ['Is 599 closer to 500 or 600?', '600', Z({ n: 599, round: '100' }), { kind: 'round', n: 4, last: 'It is closer to 600.', blue: [] }],
    ['What number is halfway between 400 and 500?', '450', Z({ n: 450, from: 400, to: 500, round: '100' }), { kind: 'half', n: 3, last: 'Halfway between 400 and 500 is 450.', blue: ['450'] }],
    ['4,823 is between 4,000 and □ .', '5,000', Z({ n: 4823, from: 4000, to: 5000 }), { kind: 'betw', n: 3, last: '4,823 is past 4,000. It is before 5,000.', blue: [] }],
    ['Circle the numbers that round to 380. 389 379 371 381 375 385', '379, 381, 375', Z({ n: 371, from: 370, to: 390, round: '10' }), { kind: 'zone', n: 4, last: 'Halfway rounds up: 375 rounds to 380, and 385 rounds to 390.', blue: ['375', '379', '381'] }],
    ['What is the smallest and the greatest whole number that rounds to 400? smallest □ greatest □', '350 and 449', Z({ n: 350, from: 300, to: 500, round: '100' }), { kind: 'zone', n: 3, last: 'The smallest is 350. The greatest is 449.', blue: ['350', '449'] }],
    ['Find the greatest whole number that rounds to 70,000 (nearest 10,000).', '74,999', Z({ n: 75000, round: '10000' }), { kind: 'zone', n: 3, last: 'The greatest is 74,999.', blue: ['74,999'] }],
    ['Circle all the numbers greater than 2.5. 2.48 2.6 2.05 3.1 2.52', '2.6, 3.1, 2.52', Z({ n: 2.5, from: 2, to: 3 }), { kind: 'zone', n: 3, last: '2.6, 3.1, 2.52 are more than 2.5.', blue: ['2.52', '2.6', '3.1'] }],
    ['Draw an arrow to estimate 7,300. 7,300 is closer to □ than □ .', 'Just left of 7,500. 7,300 is closer to 7,500 than 5,000.', Z({ n: 7300, from: 0, to: 10000 }), { kind: 'about', n: 4, last: '7,300 is closer to 7,500 than 5,000.', blue: null }],
    ['Estimate 5,867 − 2,134. Round to the nearest 1,000. □ − □ = □', '3,000', Z({ n: 5867, round: '1000' }), null],
    ['Circle the numbers that round to 380. 389 379 371 381 375 385', '379, 381', Z({ n: 371, from: 370, to: 390, round: '10' }), null],
    ['Round 384 to the nearest 100. 384 rounds to □.', '300', Z({ n: 384, round: '100' }), null],
    ['Write the number the arrow points to.', '147', T(47), null],
  ];
  const { ctx, p } = await open(b); await tool(p, 'zoomline');
  for (const [words, ans, cfg, want] of CASES) {
    const r = await p.evaluate(async ([words, ans, cfg]) => {
      const TK = window.AwsajTK, NL = window.AwsajNL, keep = NL.problem, d = TK.defs.zoomline, c = TK.live().find(x => x.def === d), sl = ms => new Promise(r => setTimeout(r, ms));
      NL.problem = () => ({ words, ans, A: NL.numsOf(ans), key: '', el: document.createElement('div') }); let q; try { q = d.fromProb(Object.assign({}, cfg), {}); } finally { NL.problem = keep; }
      if (!q) return { plan: null };
      const S = d.init(q, c); S.col = {}; S.ink = []; S.rev = S.rev || {}; S.all = false; Object.keys(c.s).forEach(x => delete c.s[x]); Object.assign(c.s, S); c.start = JSON.stringify(c.s); c.loaded = q; c.stp = null; c.mode = 'try'; c.dplan = d.demo(c, {}); if (!c.dplan) return { plan: null };
      c.draw(); c.v.mrow.querySelector('[data-mode="show"]').click(); const el = document.createElement('div'), txt = h => { el.innerHTML = h.replace(/<br>/g, ' '); return el.textContent.replace(/\s+/g, ' ').trim(); }, out = [], early = [];
      const blue = () => [...c.v.box.querySelectorAll('.pl-ans text')].map(x => x.textContent);
      for (let i = 0; i < c.dplan.steps.length; i++) { if (i) c.v.dm.querySelector('[data-dm="next"]').click(); let run = 0; for (let j = 0; j < 5; j++) { await sl(40); const v = c.svg(); run = Math.max(run, v.getAnimations({ subtree: true }).filter(a => a.playState === 'running').length + v.querySelectorAll('.mo-x').length); } out.push(run); if (i === 0) early.push(...blue()); }
      const svg = c.svg(), vb = svg.viewBox.baseVal, off = [...svg.querySelectorAll('text')].filter(t => { const g = t.getBBox(); return g.x < -2 || g.y < -2 || g.x + g.width > vb.width + 2 || g.y + g.height > vb.height + 2; }).map(t => t.textContent);
      el.innerHTML = c.dplan.steps[c.dplan.steps.length - 1].say; const e = el.querySelector('.dm-echo');
      return { plan: 1, kind: c.dplan.kind, n: out.length, still: out.map((x, i) => x ? 0 : i + 1).filter((x, i) => x && i), last: txt(c.dplan.steps[c.dplan.steps.length - 1].say), blue: blue(), early, off, echo: e ? e.textContent.replace(/^\s*Class echo\s*/, '').trim() : '' };
    }, [words, ans, cfg]);
    const tag = `zoomline "${words.slice(0, 40)}" ("${ans.slice(0, 20)}")`;
    if (!want) { ok(!r.plan, `${tag}: no Show me plan (${r.kind})`); continue; }
    ok(r.plan, `${tag}: Show me has a plan`); if (!r.plan) continue;
    ok(r.kind === want.kind && r.n === want.n, `${tag}: ${want.kind}, ${want.n} steps (${r.kind}, ${r.n})`);
    ok(r.last.includes(want.last) && /Why\?/.test(r.last), `${tag}: the last step says "${want.last}" with Why ("${r.last}")`);
    ok(r.echo && r.echo.split(/[.!?:,]/).every(ch => ch.trim().split(/\s+/).filter(Boolean).length <= 7), `${tag}: the Class echo is at most 7 words a chunk ("${r.echo}")`);
    if (want.blue) ok(JSON.stringify(r.blue) === JSON.stringify(want.blue) && !r.early.length, `${tag}: blue only at the end: ${want.blue} (${r.early} -> ${r.blue})`);
    ok(!r.still.length, `${tag}: every step moves (${r.still})`); ok(!r.off.length, `${tag}: nothing outside the picture (${r.off})`);
  }
  // Try it: a block opens, the arrow moves by the numbers
  const t = await p.evaluate(() => { const TK = window.AwsajTK, d = TK.defs.zoomline, c = TK.live().find(x => x.def === d), S = d.init({ n: 47, from: 0, to: 100, levels: 1 }, c); Object.keys(c.s).forEach(x => delete c.s[x]); Object.assign(c.s, S, { col: {}, ink: [], rev: S.rev }); c.dplan = null; c.mode = 'try'; c.stp = null; c.draw();
    d.tap(c, c.svg().querySelector('[data-iv="0_4"]')); const a = c.s.lines.length; d.tap(c, c.svg().querySelector('[data-tick="1_3"]')); const n = c.s.n; d.tap(c, c.svg().querySelector('[data-iv="0_4"]')); return { a, n, z: c.s.lines.length }; });
  ok(t.a === 2 && t.n === 43 && t.z === 1, `zoomline Try it: tap 40 to 50 opens it, tap 43 moves the arrow, tap again closes (${JSON.stringify(t)})`);
  ok(!p.errs.length, `zoomline: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

async function shots(b) {
  if (!SHOTS) return;
  // one tool's shots; a crashed page (a long run) is tried once more
  const one = async (k, z) => {
    // a slide with a problem (slide 4: Check A, 6 × 3), problem A picked, so the slide and the tool show together. The tool
    // loads that problem when the problem fits it (its ★ tools), else it opens empty (coordinator, 4 Dec)
    const { ctx, p } = await open(b, { hash: '#slide=5' });
    await p.evaluate(() => { const i = AwsajPlayer.probs().findIndex(x => ((x.querySelector('.badge') || {}).textContent || '').trim() === 'A'); if (i >= 0) AwsajAplus.focusBox(i); }); await p.waitForTimeout(500);
    await tool(p, k);
    await p.evaluate(([k, C]) => { const c = eval(C)(k); c._canLoad = null; c.draw(); const l = c.v.bar.querySelector('[data-t="load"]'); if (l && l.getAttribute('aria-disabled') !== 'true') l.click(); }, [k, C]);
    await p.waitForTimeout(2200);       // the "loaded" note has gone
    for (let i = 0; i < z; i++) { await p.evaluate(([k, C]) => { const c = eval(C)(k); c.setZoom(c.z + 0.15); }, [k, C]); await p.waitForTimeout(400); }
    await p.screenshot({ path: path.join(SHOTS, `${k}_${z ? 'aplus' : 'normal'}.png`) });
    if (!z) { await p.evaluate(([k, C]) => eval(C)(k).v.bar.querySelector('[data-t="gear"]').click(), [k, C]); await p.waitForTimeout(250); await p.screenshot({ path: path.join(SHOTS, `${k}_gear.png`) }); }
    await ctx.close();
  };
  for (const k of KEYS) for (const z of [0, 2]) { try { await one(k, z); } catch (e) { try { await one(k, z); } catch (e2) { console.log(`  (no screenshot of ${k}: ${String(e2).slice(0, 80)})`); } } }
}

(async () => {
  const t0 = Date.now();
  const b = await chromium.launch();
  try { await frame(b); await load(b); await steps(b); await clearBtn(b); await bundlesDemo(b); await cubeDemo(b); await stickDemo(b); await barBuilderDemo(b); await compareDemo(b); await mixedFracDemo(b); await timelineDemo(b); await topviewDemo(b); await thermometerDemo(b); await symmetryDemo(b); await tangramDemo(b); await picturegraphDemo(b); await geoboardDemo(b); await chartDemo(b); await roundingDemo(b); await zoomDemo(b); await shots(b); } finally { await b.close(); }
  console.log(`\n${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  if (fails) { console.log(failList.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
