// Tool feedback: every tool has a clear Feedback button, and the form it opens is about tools.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/toolfb_test.js PORT [--shots DIR]
// Checks (classic player, the A+ player in light and dark, and a page with a tool and no player):
//  - 3 kit tools open in a lesson; each shows a Feedback button in its bottom bar, never behind the gear (word "Feedback" where there is room), >= 44 px,
//    with an aria-label
//  - pressing it opens the feedback dialog with the "This tool" scope on, the tool tags (Doesn't do what I wanted, ...),
//    and the tool prompt in the empty note; context lines say what goes with the note
//  - Send POSTs to the tracker's /api/feedback (intercepted here: page.route, the real tracker is never asked): type 'tool',
//    the tool key, the tags, toolCfg / toolState as JSON text, lesson, slide, device; no field the tracker refuses
//  - a page that mounts a tool without the lesson player: its own form also POSTs, and a note the tracker cannot take
//    waits in localStorage awsaj_feedback_queue
// --shots DIR saves screenshots (deviceScaleFactor 2) of the Feedback button and the open form, light and dark.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8990);
const BASE = `http://127.0.0.1:${PORT}/`;
const si = argv.indexOf('--shots'), SHOTS = si >= 0 ? path.resolve(argv[si + 1]) : null;
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
const LESSON = 'lessons/g3-represent-numbers-to-1000/index.html';
const TOOLS = ['tenframe', 'counters', 'numberline'];
const TOOL_TAGS = ["Doesn't do what I wanted", 'Looks wrong (picture or drawing)', "A button doesn't work", 'Too clunky / too many steps',
  'Too small or too big', 'Wrong numbers', 'Need a feature',
  'Love it', 'Students got it', 'Idea to improve', 'Add more like this'];   // two groups since 22 Dec: Something wrong? / What works, or an idea
const ASK = 'What were you trying to do, and what happened?';
const FORBIDDEN = ['student', 'name', 'id', 'score'];
let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) passes++; else { fails++; failList.push(m); console.log('  FAIL', m); } };

async function open(b, o = {}) {
  const ctx = await b.newContext({ viewport: { width: o.w || 1366, height: o.h || 768 }, deviceScaleFactor: o.dsf || 1, colorScheme: o.dark ? 'dark' : 'light' });
  await ctx.addInitScript(([aplus, dark]) => {
    try {
      if (!sessionStorage.getItem('tfbInit')) { localStorage.clear(); sessionStorage.setItem('tfbInit', '1'); }
      localStorage.setItem('awsajPlayer:toolTips', '0');
      localStorage.setItem('awsajPlayer:layout', aplus ? 'aplus' : 'classic');
      localStorage.setItem('awsajPlayer:aplus:theme', JSON.stringify(dark ? 'dark' : 'light'));
      localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(dark ? 'dark' : 'light'));
    } catch (e) { }
  }, [!!o.aplus, !!o.dark]);
  const p = await ctx.newPage();
  p.errs = []; p.posts = [];
  p.on('pageerror', e => p.errs.push(String(e)));
  // nothing leaves the test (registered first: the later routes win) ...
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  // ... the tracker: catch the feedback POST, never send it
  await p.route(/workers\.dev/, r => {
    const req = r.request(), u = new URL(req.url()), cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type,authorization' };
    if (req.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: cors });
    if (u.pathname === '/api/feedback' && req.method() === 'POST') {
      let body = null; try { body = JSON.parse(req.postData() || 'null'); } catch (e) { body = null; }
      p.posts.push(body);
      if (p.trackerDown) return r.fulfill({ status: 404, headers: cors, contentType: 'application/json', body: '{"error":"No such endpoint."}' });
      return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: '{"ok":true}' });
    }
    return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: '{}' });
  });
  return { ctx, p };
}
async function lesson(p, q = '') {
  await p.goto(BASE + LESSON + q);
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajTK && window.AwsajPlayer.feedback, null, { timeout: 15000 });
  await p.waitForTimeout(1200);
}
const panelSel = k => `.panel[data-tk="${k}"]`;
async function openTool(p, k) {
  await p.evaluate(k => window.AwsajTK.open(k), k);
  await p.waitForSelector(panelSel(k) + ' .wy-bar .wyfb', { timeout: 8000 });
  await p.waitForTimeout(500);
}
async function btnInfo(p, k) {
  return p.evaluate(sel => {
    const b = document.querySelector(sel + ' .wy-bar .wyfb'); if (!b) return null;
    const r = b.getBoundingClientRect(), w = b.querySelector('.wyfbw'), cs = getComputedStyle(b);
    return { w: r.width, h: r.height, aria: b.getAttribute('aria-label'), word: !!(w && w.offsetWidth > 0 && /Feedback/.test(w.textContent)),
      icon: !!b.querySelector('svg'), bar: b.closest('.wy-bar').getBoundingClientRect().width, border: parseFloat(cs.borderTopWidth) || 0, vis: r.width > 0 && cs.visibility !== 'hidden' };
  }, panelSel(k));
}
async function formInfo(p) {
  return p.evaluate(() => {
    const m = document.getElementById('fbm');
    return { open: m.classList.contains('open'), scope: (document.querySelector('#fbScope button.on') || {}).dataset ? document.querySelector('#fbScope button.on').dataset.s : null,
      tags: [...document.querySelectorAll('#fbTags button')].map(b => b.dataset.t), on: [...document.querySelectorAll('#fbTags button.on')].map(b => b.dataset.t),
      ph: document.getElementById('fbText').placeholder, ask: document.getElementById('fbAsk').textContent,
      label: document.getElementById('fbOnLabel').textContent, sent: document.getElementById('fbOnSent').textContent, tool: document.getElementById('fbOnTool').textContent };
  });
}
function checkBody(b, k, tags, label) {
  ok(!!b, `${label}: a POST to /api/feedback`); if (!b) return;
  ok(b.type === 'tool', `${label}: type is 'tool' (got ${b.type})`);
  ok(b.tool === k, `${label}: tool is '${k}' (got ${b.tool})`);
  ok(Array.isArray(b.tags) && tags.every(t => b.tags.includes(t)), `${label}: the tags ${JSON.stringify(tags)} (got ${JSON.stringify(b.tags)})`);
  ok(typeof b.kind === 'string' && tags.every(t => b.kind.includes(t)), `${label}: kind has the tags`);
  ok(typeof b.toolState === 'string' && b.toolState.length > 2, `${label}: toolState is JSON text (${String(b.toolState).slice(0, 60)})`);
  ok(b.toolCfg == null || typeof b.toolCfg === 'string', `${label}: toolCfg is JSON text or empty`);
  ok(!!b.lesson && b.lesson !== 'site', `${label}: lesson (${b.lesson})`);
  ok(!!b.device && !!b.ua, `${label}: device and browser (${b.device})`);
  ok(/Tool: /.test(b.note || ''), `${label}: the note has the Tool: line`);
  ok(!!b.cid && !!b.at, `${label}: cid and time`);
  const bad = FORBIDDEN.filter(f => Object.prototype.hasOwnProperty.call(b, f));
  ok(!bad.length, `${label}: no field the tracker refuses (${bad.join(', ')})`);
}
async function sendForm(p, tags, note) {
  for (const t of tags) await p.click(`#fbTags button[data-t="${t.replace(/"/g, '\\"')}"]`);
  await p.fill('#fbText', note);
  const n = p.posts.length;
  await p.click('#fbSend');
  for (let i = 0; i < 40 && p.posts.length === n; i++) await p.waitForTimeout(100);
  await p.waitForTimeout(200);
  return p.posts[p.posts.length - 1];
}
const shot = async (p, name, clip) => { if (!SHOTS) return; await p.waitForTimeout(250); await p.screenshot({ path: path.join(SHOTS, name + '.png'), clip: clip || undefined }); };
async function clipOf(p, sel, pad = 12) {
  const r = await p.evaluate(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, sel);
  if (!r) return null;
  const vw = p.viewportSize();
  const x = Math.max(0, r.x - pad), y = Math.max(0, r.y - pad);
  return { x, y, width: Math.min(vw.width - x, r.w + pad * 2), height: Math.min(vw.height - y, r.h + pad * 2) };
}

async function playerRun(b, o) {
  const tag = o.aplus ? (o.dark ? 'A+ dark' : 'A+ light') : 'classic';
  console.log('Player, ' + tag);
  const { ctx, p } = await open(b, { aplus: o.aplus, dark: o.dark, dsf: SHOTS ? 2 : 1 });
  await lesson(p, o.aplus ? '?layout=aplus&bar=simple' : '?layout=classic&bar=full');
  const tools = o.tools || TOOLS;
  for (let i = 0; i < tools.length; i++) {
    const k = tools[i];
    await openTool(p, k);
    const bi = await btnInfo(p, k);
    ok(!!bi && bi.vis, `${tag} ${k}: the bottom bar shows a Feedback button`);
    if (!bi) continue;
    ok(bi.w >= 44 && bi.h >= 44, `${tag} ${k}: Feedback button at least 44 px (${Math.round(bi.w)}x${Math.round(bi.h)})`);
    ok(/feedback/i.test(bi.aria || ''), `${tag} ${k}: aria-label (${bi.aria})`);
    ok(bi.icon && bi.border >= 2, `${tag} ${k}: an outlined pill with the icon`);
    // the word shows where the bottom bar has room; a narrow bar keeps the outlined icon pill
    if (bi.bar > 640) ok(bi.word, `${tag} ${k}: the word "Feedback" shows in a ${Math.round(bi.bar)} px bottom bar`);
    if (bi.bar < 560) ok(!bi.word, `${tag} ${k}: a narrow ${Math.round(bi.bar)} px bottom bar shows only the icon`);
    if (i === 0) await shot(p, `${o.aplus ? 'aplus' : 'classic'}_${o.dark ? 'dark' : 'light'}_button`, await clipOf(p, panelSel(k) + ' .wy-bar', 10));
    if (i === 0 && !o.aplus) await shot(p, `classic_light_window`);
    await p.click(panelSel(k) + ' .wy-bar .wyfb');
    await p.waitForSelector('#fbm.open', { timeout: 4000 });
    const f = await formInfo(p);
    ok(f.open, `${tag} ${k}: the feedback dialog opens`);
    ok(f.scope === 'tool', `${tag} ${k}: "This tool" scope is on (got ${f.scope})`);
    ok(JSON.stringify(f.tags) === JSON.stringify(TOOL_TAGS), `${tag} ${k}: the tool tags show (${f.tags.join(' | ')})`);
    ok(f.on.length === 0, `${tag} ${k}: no tag picked for the teacher`);
    ok(f.ph === ASK, `${tag} ${k}: the note asks "${ASK}" (got ${f.ph})`);
    ok(/Pick any/.test(f.ask), `${tag} ${k}: the question over the tags`);
    ok(/settings|what it shows now/.test(f.sent) && /device/.test(f.sent), `${tag} ${k}: says what is sent with the note (${f.sent})`);
    ok(!!f.label, `${tag} ${k}: names the tool (${f.label})`);
    if (i === 0) await shot(p, `${o.aplus ? 'aplus' : 'classic'}_${o.dark ? 'dark' : 'light'}_form`);
    const tags = [TOOL_TAGS[i], TOOL_TAGS[(i + 3) % TOOL_TAGS.length]];
    const body = await sendForm(p, tags, `Test note about ${k}`);
    checkBody(body, k, tags, `${tag} ${k}`);
    if (body) ok(body.slide >= 1 && body.view === 'slide', `${tag} ${k}: the slide (${body.slide})`);
    const closed = await p.evaluate(() => !document.getElementById('fbm').classList.contains('open'));
    ok(closed, `${tag} ${k}: the dialog closes after Send`);
    await p.evaluate(k => { const x = document.querySelector(`.panel[data-tk="${k}"] .ph .x`); if (x) x.click(); }, k);
    await p.waitForTimeout(300);
  }
  // the scope switch still has the other scopes' own tags (and keeps them)
  await openTool(p, tools[0]);
  await p.click(panelSel(tools[0]) + ' .wy-bar .wyfb');
  await p.waitForSelector('#fbm.open');
  await p.click('#fbScope button[data-s="general"]');
  const g = await formInfo(p);
  ok(g.tags.includes('Bug') && !g.tags.includes('Wrong numbers'), `${tag}: General scope keeps its own tags`);
  ok(/what you like/.test(g.ph), `${tag}: General scope keeps its own prompt (problems, likes or ideas, 22 Dec)`);
  await p.click('#fbCancel');
  ok(!p.errs.length, `${tag}: no page errors (${p.errs.slice(0, 2).join(' / ')})`);
  await ctx.close();
}

// a page with a kit tool and no lesson player: the tool's own form
async function standalone(b, o) {
  const tag = 'standalone ' + (o.dark ? 'dark' : 'light');
  console.log('No player, ' + tag);
  const { ctx, p } = await open(b, { dark: o.dark, dsf: SHOTS ? 2 : 1, w: 1000, h: 760 });
  const html = `<!doctype html><html><head><meta charset="utf-8"><title>Tool alone</title>
<style>body{margin:0;background:${o.dark ? '#0f1318' : '#efece5'};font-family:system-ui}#host{position:absolute;left:20px;top:20px;width:900px;height:640px;border-radius:16px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,.25)}</style>
<script>window.LESSON = { id: 'tool-alone-test', grade: 'G3', title: 'Tool alone' };</script>
<script src="lessons/player/tk/tk.js"></script><script src="lessons/player/tk/numberline.js"></script></head>
<body><div id="host" class="wy"></div><script>
document.documentElement.dataset.tkTheme = ${JSON.stringify(o.dark ? 'dark' : 'light')};
window.addEventListener('load', () => { window.CTX = AwsajTK.mount('numberline', document.getElementById('host'), { k: 'numberline', min: 0, max: 20 }, { chrome: true }); });
</script></body></html>`;
  await p.route(BASE + '__toolfb_alone.html', r => r.fulfill({ status: 200, contentType: 'text/html', body: html }));
  await p.goto(BASE + '__toolfb_alone.html');
  await p.waitForFunction(() => window.CTX && document.querySelector('.wy-bar .wyfb'), null, { timeout: 10000 });
  await p.waitForTimeout(600);
  ok(await p.evaluate(() => !window.AwsajPlayer), `${tag}: no lesson player on the page`);
  const bi = await p.evaluate(() => { const b = document.querySelector('.wy-bar .wyfb'), r = b.getBoundingClientRect(), w = b.querySelector('.wyfbw');
    return { w: r.width, h: r.height, aria: b.getAttribute('aria-label'), word: !!(w && w.offsetWidth > 0) }; });
  ok(bi.w >= 44 && bi.h >= 44, `${tag}: Feedback button at least 44 px (${Math.round(bi.w)}x${Math.round(bi.h)})`);
  ok(bi.word && /feedback/i.test(bi.aria || ''), `${tag}: the word "Feedback" and an aria-label`);
  await shot(p, `standalone_${o.dark ? 'dark' : 'light'}_button`, await clipOf(p, '.wy-bar', 10));
  await p.click('.wy-bar .wyfb');
  await p.waitForSelector('.wy-fb', { timeout: 4000 });
  const f = await p.evaluate(() => ({ tags: [...document.querySelectorAll('.wy-fb .wy-fbtags button')].map(b => b.dataset.t), ph: document.querySelector('.wy-fb textarea').placeholder }));
  ok(JSON.stringify(f.tags) === JSON.stringify(TOOL_TAGS), `${tag}: the tool tags show`);
  ok(f.ph === ASK, `${tag}: the tool prompt`);
  // empty: asks for a tag or a note, sends nothing
  const n0 = p.posts.length;
  await p.click('.wy-fb .send'); await p.waitForTimeout(300);
  ok(p.posts.length === n0 && await p.evaluate(() => !!document.querySelector('.wy-fb') && /Please pick/.test(document.querySelector('.wy-fb .wy-fbmsg').textContent)), `${tag}: an empty note is not sent`);
  const tags = ["A button doesn't work", 'Wrong numbers'];
  for (const t of tags) await p.click(`.wy-fb .wy-fbtags button[data-t="${t.replace(/"/g, '\\"')}"]`);
  await p.fill('.wy-fb textarea', 'The jump button did nothing');
  await shot(p, `standalone_${o.dark ? 'dark' : 'light'}_form`);
  await p.click('.wy-fb .send');
  for (let i = 0; i < 40 && p.posts.length === n0; i++) await p.waitForTimeout(100);
  await p.waitForTimeout(300);
  const body = p.posts[p.posts.length - 1];
  checkBody(p.posts.length > n0 ? body : null, 'numberline', tags, tag);
  if (body) ok(body.lesson === 'tool-alone-test' && /min/.test(body.toolCfg || ''), `${tag}: lesson and the tool's settings (${body.toolCfg})`);
  ok(await p.evaluate(() => /sent/.test((document.querySelector('.wy-toast') || {}).textContent || '')), `${tag}: says it was sent`);
  ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_feedback_queue') || '[]').length === 0), `${tag}: nothing left waiting`);
  // the tracker cannot take it: the note waits on this device
  p.trackerDown = true;
  await p.click('.wy-bar .wyfb'); await p.waitForSelector('.wy-fb');
  await p.click('.wy-fb .wy-fbtags button[data-t="Love it"]');
  const n1 = p.posts.length;
  await p.click('.wy-fb .send');
  for (let i = 0; i < 40 && p.posts.length === n1; i++) await p.waitForTimeout(100);
  await p.waitForTimeout(300);
  const q = await p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_feedback_queue') || '[]'));
  ok(q.length === 1 && q[0].tool === 'numberline' && q[0].type === 'tool', `${tag}: a note the tracker cannot take waits in awsaj_feedback_queue (${q.length})`);
  ok(await p.evaluate(() => /Saved on this device/.test((document.querySelector('.wy-toast') || {}).textContent || '')), `${tag}: says it is saved on this device`);
  // the tracker is back: the waiting note goes
  p.trackerDown = false;
  await p.evaluate(() => window.AwsajTK.fbFlush());
  await p.waitForTimeout(400);
  ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_feedback_queue') || '[]').length === 0), `${tag}: the waiting note is sent when the tracker is back`);
  ok(!p.errs.length, `${tag}: no page errors (${p.errs.slice(0, 2).join(' / ')})`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch();
  try {
    await playerRun(b, { aplus: false, dark: false });
    await playerRun(b, { aplus: true, dark: false });
    await playerRun(b, { aplus: true, dark: true, tools: ['tenframe'] });
    await standalone(b, { dark: false });
    await standalone(b, { dark: true });
  } catch (e) { fails++; failList.push('crash: ' + (e && e.stack || e)); console.log(e); }
  await b.close();
  console.log(`\n${passes} passed, ${fails} failed`);
  if (fails) { console.log(failList.join('\n')); process.exit(1); }
})();
