/* node ask_why_test.js [port]   Ask, then answer, then Why (Tim, 23 Dec: "dont give answers all at once"):
   1 Show me in the tools: a step that works a number out asks first; the answer box stays empty until the last step; the end is
     its own card with Why and Class echo; an exchange has its own click.
   2 Steps and the Guide, one lesson of each grade: the Guide's line is the line of the step on the board, and the last step has the Why.
   3 MW4K sheets (a blank page stands in for the PDF): the sheet's own steps ask first too, and end with the Why.
   Needs a server on the repo (python3 -m http.server 8977). ONLY=1, 2 or 3: that part only. */
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('./long_steps'), path = require('path'), fs = require('fs'), ROOT = path.join(__dirname, '../../../../..');
const PORT = process.argv[2] || 8977, B = `http://127.0.0.1:${PORT}`, ONLY = process.env.ONLY || '123';
let good = 0, bad = 0; const ok = (c, m) => { c ? good++ : (bad++, console.log('  FAIL ' + m)); };
const TOOLS = [
  [{ k: 'base10', a: 345, b: 278, op: '+' }, '345 + 278 =', '623', 2], [{ k: 'base10', a: 42, b: 17, op: '-' }, '42 − 17 =', '25', 1], [{ k: 'column', a: 345, b: 278, op: '+' }, '345 + 278 =', '623', 2],
  [{ k: 'column', a: 400, b: 135, op: '-' }, '400 − 135 =', '265', 0], [{ k: 'pvchart', a: 345, b: 278, op: '+' }, '345 + 278 =', '623', 2], [{ k: 'tenframe', count: 9, count2: 6, frames: 2 }, '9 + 6 =', '15', 0],
  [{ k: 'array', rows: 4, cols: 6 }, '4 × 6 =', '24', 0], [{ k: 'barmodel', mode: 'partwhole', whole: '?', parts: [15, 28], answer: 43 }, '15 + 28 =', '43', 0], [{ k: 'numberline', from: 0, to: 20, step: 1, jumps: [[8, 14, '+6']] }, '8 + 6 =', '14', 0]
];
const GRADES = ['k-1-more', 'g1-add-by-making-10', 'g2-add-and-subtract-10s', 'g3-add-two-4-digit-numbers-one-exchange', 'g4-fraction-of-an-amount', 'g5-volume-of-a-cuboid'].filter(l => fs.existsSync(path.join(ROOT, 'lessons', l)));
// a PDF of n empty pages
function blank(n) {
  const o = ['<</Type/Catalog/Pages 2 0 R>>', `<</Type/Pages/Count ${n}/Kids[${Array.from({ length: n }, (_, i) => `${i + 3} 0 R`).join(' ')}]>>`, ...Array(n).fill('<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Resources<<>>>>')];
  let b = '%PDF-1.4\n'; const at = o.map((x, i) => { const p = b.length; b += `${i + 1} 0 obj${x}endobj\n`; return p; }), x = b.length;
  return Buffer.from(b + `xref\n0 ${o.length + 1}\n0000000000 65535 f \n` + at.map(p => String(p).padStart(10, '0') + ' 00000 n \n').join('') + `trailer<</Size ${o.length + 1}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF`);
}
(async () => {
  const br = await chromium.launch();
  const page = async (o = {}) => { const c = await br.newContext(Object.assign({ viewport: { width: 1366, height: 800 }, serviceWorkers: 'block' }, o)), p = await c.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); p.on('pageerror', e => ok(false, 'page error ' + e.message)); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); return p; };
  const lesson = async (p, l) => { await p.goto(`${B}/lessons/${l}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK && window.AwsajSteps && AwsajSteps.ready, null, { timeout: 60000 }); await p.waitForTimeout(600); };

  async function tools() {
    const p = await page({ reducedMotion: 'reduce' }); await lesson(p, 'g4-fraction-of-an-amount');
    for (const [cfg, words, ans, ex] of TOOLS) {
      const at = `${cfg.k} ${words} ${ans}`;
      const L = await p.evaluate(async ([cfg, words, ans]) => {
        const d = document.createElement('div'); d.innerHTML = `${words} <div class="answer">Answer: ${ans}</div>`; window.AwsajSheetProblem = d;
        let h = document.getElementById('awt'); if (!h) { h = document.createElement('div'); h.id = 'awt'; h.style.cssText = 'position:fixed;left:60px;top:40px;width:900px;height:700px;z-index:99999;background:#fff;display:flex;flex-direction:column'; document.body.append(h); }
        h.innerHTML = ''; const c = AwsajTK.embed(cfg.k, h, cfg); if (!c || !c.dplan) return null; c.draw(); const out = [], t = s => { const e = h.querySelector(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
        for (let i = 0; i < 60; i++) { const k = h.querySelector('.dm-card'), z = h.querySelector('.dm-next'); out.push({ n: t('.dm-n'), t: t('.dm-t'), ask: k.classList.contains('ask'), why: k.classList.contains('why'), box: t('.wy-eqn .eq-box') }); if (z.dataset.dm !== 'next') break; z.click(); await new Promise(r => setTimeout(r, 30)); }
        c.destroy(); return out; }, [cfg, words, ans]);
      ok(L, `${at}: has steps`); if (!L) continue;
      const asks = L.filter(x => x.ask), end = L[L.length - 1], last = L.filter(x => !x.why).pop();
      ok(asks.length > 0, `${at}: asks before it answers`);
      ok(L.every((x, i) => !x.ask || (L[i + 1] && !L[i + 1].ask && L[i + 1].n === x.n)), `${at}: the answer comes on the press after its question`);
      ok(asks.every(x => /\?/.test(x.t)), `${at}: a question has a ?`);
      ok(L.slice(0, L.indexOf(last)).every(x => !x.box.includes(ans)), `${at}: the answer box waits for the last step`);
      ok(last.box === '' || last.box.replace(/,/g, '') === ans, `${at}: the answer is in the box at the end (${last.box})`);
      ok(end.why && /Why\?/.test(end.t) && /Class echo/.test(end.t), `${at}: ends with Why and Class echo (${end.t.slice(0, 60)})`);
      ok(!/Why\?\s*Check:/.test(end.t), `${at}: the Why is a reason, not a check`);
      if (ex) ok(L.filter(x => !x.ask && /10 (ones|tens|hundreds)/.test(x.t) && /1 (ten|hundred|thousand)|10 ones/.test(x.t)).length >= ex, `${at}: each exchange has its own click (${ex})`);
    }
    await p.context().close();
  }
  async function guide(l) {
    const p = await page(); await lesson(p, l);
    const q = await p.evaluate(async () => { const L = AwsajSteps.list().map(x => x.q), q = L.includes('ido-0') ? 'ido-0' : L[0]; AwsajPlayer.guide(true); const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = T.flatMap(t => t.items).find(i => i.key === q); if (it) AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); await new Promise(r => setTimeout(r, 700)); AwsajSteps.open(q); return q; });
    let n = 0, why = false, stage = '', base = 0;
    for (; n < 40; n++) {
      await p.waitForTimeout(350);
      const s = await p.evaluate(() => { const L = document.querySelector('.ps-layer'); if (!L) return null; const t = e => e ? (e.innerText || '').replace(/\s+/g, ' ').trim() : '', v = s => [...document.querySelectorAll(s)].find(e => e.offsetParent);
        return { all: L.classList.contains('ps-all'), of: t(L.querySelector('.ps-prog')), g: t(v('.g3sof')), why: [...L.querySelectorAll('*')].some(e => /^Why\??$/i.test((e.textContent || '').trim()) && e.offsetParent) }; });
      if (!s || s.all) break; why = s.why;
      // the board counts over all the stages, the Guide inside its stage: "Step 8 of 13" is "Write it: 1 of 5"
      const a = /(\d+) of (\d+)/i.exec(s.of), g = /(?:(.*?):\s*)?(\d+) of (\d+)/i.exec(s.g); if (g && (g[1] || '') !== stage) { stage = g[1] || ''; base = a ? a[1] - 1 : 0; }
      ok(a && g && +a[1] - base === +g[2] && +g[2] <= +g[3], `${l} ${q}: the Guide is on the board's step (board "${s.of}", Guide "${s.g}")`);
      await p.evaluate(() => AwsajSteps.next());
    }
    ok(n > 2, `${l} ${q}: has steps (${n})`); ok(why, `${l} ${q}: the last step shows the Why`); await p.context().close();
  }
  async function sheet(id, name) {
    const p = await page(); await p.route(/googleapis/, r => r.fulfill({ status: 200, contentType: 'application/pdf', headers: { 'access-control-allow-origin': '*' }, body: blank(6) }));
    await p.goto(`${B}/lessons/sheet/?id=${id}&t=test&g=4&layout=aplus&bar=simple`); await p.waitForSelector('#mwSteps .go', { timeout: 60000 }); await p.waitForTimeout(700); const L = [];
    for (let i = 0; i < 24; i++) { const s = await p.evaluate(() => { const N = document.querySelector('#mwSteps .now'), t = s => document.querySelector(s).textContent; return { c: N.className, t: N.textContent, no: t('#mwSteps .no'), b: document.querySelector('#mwSteps .go .m').disabled ? 'end' : t('#mwSteps .go .m') }; }); L.push(s); if (!/Next step/.test(s.b)) break; await p.click('#mwSteps .go .m'); }
    ok(L.some(x => /ask/.test(x.c)), `sheet ${name}: asks first`); ok(L.every((x, i) => !/ask/.test(x.c) || L[i + 1].no === x.no && !/ask/.test(L[i + 1].c)), `sheet ${name}: the answer comes on the next press`);
    const e = L[L.length - 1]; ok(/why/.test(e.c) && /Why\?/.test(e.t) && /Class echo/.test(e.t), `sheet ${name}: ends with Why and Class echo`); await p.context().close();
  }
  const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/mw4k_steps.json'), 'utf8')), S = Object.keys(D).map(i => [i, D[i].kind]);
  const jobs = [ONLY.includes('1') && tools, ...(ONLY.includes('2') ? GRADES.map(l => () => guide(l)) : []), ...(ONLY.includes('3') ? S.map(([i, k]) => () => sheet(i, k)) : [])].filter(Boolean);
  await Promise.all([0, 1, 2].map(async () => { while (jobs.length) { const j = jobs.shift(); try { await j(); } catch (e) { ok(false, String(e).slice(0, 300)); } } }));
  await br.close(); console.log(`ask_why: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
