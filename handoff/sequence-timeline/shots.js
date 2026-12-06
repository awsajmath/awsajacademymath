// Screenshots of the lesson sequence timeline (lessons/player/seqbar.js) for handoff/sequence-timeline/STATUS.md.
// Run: python3 -m http.server PORT (repo root), then NODE_PATH=$(npm root -g) node handoff/sequence-timeline/shots.js PORT
const { chromium } = require('playwright');
const PORT = process.argv[2] || 9642;
const OUT = __dirname;
const Q = '?layout=aplus&bar=simple';
const SHOTS = [
  { n: 'grade-mid-unit', u: 'lessons/g2-turns-and-angles/index.html' + Q + '&pw=grade' },
  { n: 'grade-unit-end-stop-next', u: 'lessons/g2-draw-polygons/index.html' + Q + '&pw=grade' },
  { n: 'intervention-rung-to-rung', u: 'lessons/k-sort-3-d-shapes/index.html' + Q + '&pw=geometry' },
  { n: 'tooltip-lesson', u: 'lessons/g2-turns-and-angles/index.html' + Q + '&pw=grade', tip: 1 },
  { n: 'tooltip-assessment', u: 'lessons/g2-draw-polygons/index.html' + Q + '&pw=grade', tip: 'post' },
  { n: 'sheet-view', u: 'lessons/g2-turns-and-angles/index.html' + Q + '&pw=grade#sheet' },
  { n: 'homework-paper', u: 'lessons/paper/' + Q + '&src=lessons/papers/g2-use-arrays/homework-core.json&back=lessons/g2-use-arrays/' }
];
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1366, 768], [1920, 1080]]) for (const s of SHOTS) {
    if ((s.n === 'sheet-view' || s.n === 'homework-paper') && w === 1920) continue;
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await p.goto(`http://localhost:${PORT}/${s.u}`);
    await p.waitForFunction(() => window.AwsajSeq && window.AwsajSeq.ready, null, { timeout: 30000 });
    await p.waitForTimeout(2200);
    if (s.tip) {
      const sel = s.tip === 1 ? '#seqbar .sq-i[aria-current] ~ .sq-i' : `#seqbar .sq-i[data-k="${s.tip}"][data-j="${await p.evaluate(k => { const q = AwsajSeq.seq(); for (let j = q.cur; j < q.items.length; j++) if (q.items[j].it.k === k) return j; return -1; }, s.tip)}"]`;
      await p.hover(sel); await p.waitForTimeout(300);
    }
    const f = `${OUT}/${s.n}-${w}.png`; await p.screenshot({ path: f }); console.log(f); await p.close();
  }
  await b.close();
})();
