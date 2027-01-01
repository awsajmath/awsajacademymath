/* Feedback everywhere (TRACKER_FEEDBACK.md): node fb2_feedback_test.js [screenshot dir]
   No web server and no real tracker: every request is answered by the test (files from this repo; the tracker is a mock),
   so no test note ever reaches the live tracker. Checks, in 3 lessons:
     problem 💬 on a Guide D problem heading and by a problem number on the student sheet, a tool window's 💬, the 💬 chip on
     pieces (counters), the magic pen's 💬, the bottom bar's scope switch (slide, general); every payload field;
     the offline queue (tracker route missing -> saved, badge count, one request per flush, sent on flush and on load);
     the home page's 💬 Feedback (general); lessons/feedback.html with mock data and with the route missing (404).
   Fails on any page error or console error (except the expected 404s of the "route missing" checks). Exit 1 on failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), os = require('os');
const ROOT = path.resolve(__dirname, '../../../../..');
const OUT = process.argv[2] || path.join(os.tmpdir(), 'fb2_shots');
fs.mkdirSync(OUT, { recursive: true });
const SITE = 'http://site.test';
const TRACKER = 'awsaj-math-tracker-api.tjm-my-worker.workers.dev';
const LESSONS = ['g4-multiples', 'k-count-from-50-to-100', 'g2-the-3-times-table'];
const TYPES = { html: 'text/html', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', json: 'application/json', pdf: 'application/pdf',
  png: 'image/png', jpg: 'image/jpeg', svg: 'image/svg+xml', woff2: 'font/woff2', woff: 'font/woff', ttf: 'font/ttf', md: 'text/plain' };
let fails = 0, passes = 0;
// The A+ layout is on, as teachers have it (APLUS=0: the classic layout) (lessons/_kit/handoff/team/APLUS.md): the old bar's buttons are hidden, the new bar has the same ones
const AP = process.env.APLUS !== '0', VIEW = AP ? '' : '?layout=classic&bar=full';
const APMAP = { '#mgFb': '#apPen [data-fbm]', '#fbBtn': '#sbMore [data-mi=fb] .sb-mb', '#modeSheet': '[data-lv=pdf]' };
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('FAIL', m); } };

// one browser page with the site served from the repo and a mock tracker. mock.fb: 'ok' | 'missing' (404 like today)
async function open(b, mock, vp) {
  const p = await b.newPage({ viewport: vp || { width: 1366, height: 768 } }); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); if (process.env.APLUS !== '0') await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });   // the A+ layout on (APLUS.md)
  if (AP) { const c0 = p.click.bind(p); p.click = async (sel, o) => { if (sel === '#fbBtn') await c0('#sbMoreBtn'); return c0(APMAP[sel] || sel, o); }; }   // A+: the same buttons in the new bar (Feedback is in More)
  const rec = { posts: [], gets: [], errs: [] };
  p.on('pageerror', e => rec.errs.push('pageerror: ' + e.message));
  p.on('console', m => { if (m.type() !== 'error') return; const t = m.text();
    if (/Failed to load resource: the server responded with a status of 404/.test(t) && mock.fb === 'missing') return;   // expected: route missing
    rec.errs.push('console: ' + t); });
  await p.route('**/*', async r => {
    const q = r.request(), u = new URL(q.url());
    if (u.host === TRACKER) {
      const cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type,authorization', 'access-control-allow-methods': 'GET,POST,OPTIONS' };
      if (q.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: cors });
      if (!u.pathname.startsWith('/api/feedback')) return r.fulfill({ status: 404, headers: cors, contentType: 'application/json', body: '{"error":"No such endpoint."}' });
      if (mock.fb === 'missing') { if (q.method() === 'POST') rec.posts.push({ refused: true }); return r.fulfill({ status: 404, headers: cors, contentType: 'application/json', body: '{"error":"No such endpoint."}' }); }
      if (q.method() === 'POST' && u.pathname === '/api/feedback') { { const b = JSON.parse(q.postData()); rec.raw = (rec.raw || []).concat([b]); ['toolCfg', 'toolState'].forEach(k => { if (typeof b[k] === 'string') b[k] = JSON.parse(b[k]); }); rec.posts.push(b); } return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: '{"ok":true}' }); }
      if (q.method() === 'POST') { rec.posts.push({ status: JSON.parse(q.postData()) }); return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: '{"ok":true}' }); }
      rec.gets.push(u.pathname + u.search);
      return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: JSON.stringify({ items: (mock.items || []).filter(x => !mock.paging || !u.searchParams.get('before') || x.id < +u.searchParams.get('before')).slice(0, 2000) }) });
    }
    if (u.host !== 'site.test') return r.fulfill({ status: 204, body: '' });          // nothing else leaves the test
    let f = path.join(ROOT, decodeURIComponent(u.pathname)); if (f.endsWith('/')) f += 'index.html';
    if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return r.fulfill({ status: 404, body: 'not found' });
    return r.fulfill({ status: 200, contentType: TYPES[f.split('.').pop()] || 'application/octet-stream', body: fs.readFileSync(f) });
  });
  return { p, rec };
}
const dlg = p => p.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'),
  scope: (document.querySelector('#fbScope button.on') || {}).dataset?.s, scopes: [...document.querySelectorAll('#fbScope button')].filter(b => !b.hidden).map(b => b.dataset.s),
  label: document.getElementById('fbOnLabel').textContent, tool: document.getElementById('fbOnTool').textContent,
  tags: [...document.querySelectorAll('#fbTags button')].map(b => b.dataset.t), on: [...document.querySelectorAll('#fbTags button.on')].map(b => b.dataset.t) }));
async function send(p, rec, tag, note) {
  const n = rec.posts.length;
  if (tag) await p.click(`#fbTags button[data-t="${tag}"]`);
  await p.fill('#fbText', note || 'fb2 test note (mock tracker)');
  await p.click('#fbSend');
  for (let i = 0; i < 40 && rec.posts.length === n; i++) await p.waitForTimeout(50);
  const it = rec.posts[rec.posts.length - 1];
  // tool values travel as JSON text (the tracker refuses student-like field names inside objects)
  if (it) ['toolCfg', 'toolState'].forEach(k => { if (typeof it[k] === 'string') { try { it[k] = JSON.parse(it[k]); } catch (e) { } } });
  return it;
}
// the fields every note carries
function common(it, L, tag, msg) {
  ok(it && it.lesson === L.id && it.grade === L.grade && it.title === L.title, `${msg}: lesson/grade/title ${it && [it.lesson, it.grade, it.title]}`);
  ok(it && ['tool', 'problem', 'slide', 'general'].includes(it.type), `${msg}: type ${it && it.type}`);
  ok(it && Array.isArray(it.tags) && (!tag || it.tags.includes(tag)) && it.kind === (it.tags.join(', ') || 'Other'), `${msg}: tags/kind ${it && JSON.stringify([it.tags, it.kind])}`);
  ok(it && typeof it.note === 'string' && it.note.startsWith(it.text || '(no note)') && it.text, `${msg}: note/text`);
  ok(it && /^\d{4}-\d\d-\d\dT/.test(it.at) && /\/lessons\//.test(it.url) && it.cid, `${msg}: at/url/cid`);
  ok(it && /screen \d+x\d+/.test(it.ua) && ['board', 'laptop', 'desktop', 'touch laptop', 'tablet/phone'].includes(it.device), `${msg}: ua/device ${it && it.ua}`);
  ok(it && /^player \d{4}-\d\d-\d\d/.test(it.version), `${msg}: version ${it && it.version}`);
  ok(it && ['slide', 'sheet'].includes(it.view) && !('name' in it) && 'teacher' in it && 'section' in it && 'page' in it && 'slide' in it, `${msg}: view/teacher (no name field)/section/page`);
}

(async () => {
  const b = await chromium.launch();
  for (const slug of LESSONS) {
    const { p, rec } = await open(b, { fb: 'ok' });
    await p.goto(`${SITE}/lessons/${slug}/index.html${VIEW}#slide=1`); await p.waitForTimeout(1200);
    const L = await p.evaluate(() => ({ id: LESSON.id, grade: LESSON.grade, title: LESSON.title }));
    await p.evaluate(() => { window.AwsajPlayer.guide(true); if (window.AwsajGuide3 && window.AwsajGuide3.more) window.AwsajGuide3.more(true); });   // Guide 3 folds the old guide: More help shows its problem headings (and their 💬)

    // 1. problem: 💬 on a problem heading in Guide D (a slide with one card per problem)
    const at = await p.evaluate(() => { const S = document.querySelectorAll('#stage section');
      for (let i = 0; i < S.length; i++) { window.AwsajPlayer.nav.go(i); const h = document.querySelector('#guideBody .gthis .gq .gqh .gqfb'); if (h) return { i, label: h.parentElement.textContent.replace('💬', '').trim() }; }
      for (let i = 0; i < S.length; i++) { window.AwsajPlayer.nav.go(i); if (document.querySelector('#guideBody .gthis .gph .gqfb') && window.AwsajPlayer.currentProblem()) return { i, label: '' }; }
      return null; });
    ok(at, `${slug}: a guide problem heading with 💬`);
    if (at) {
      await p.waitForTimeout(200);
      await p.click('#guide .g3fb, #guideBody .gthis .gqfb >> visible=true >> nth=0');   await p.waitForTimeout(200);   // M5: the note's heading is hidden; the Guide heading's 💬 clicks it
      const d = await dlg(p);
      ok(d.open && d.scope === 'problem' && d.tags.includes('Wrong answer') && d.tags.includes('Love it') && d.tags.includes('Picture problem'), `${slug}: guide 💬 opens problem feedback ${JSON.stringify(d)}`);
      await p.screenshot({ path: path.join(OUT, `${slug}_problem_dialog.png`) });
      const it = await send(p, rec, 'Confusing wording');
      common(it, L, 'Confusing wording', `${slug} guide problem`);
      ok(it && it.type === 'problem' && it.problemLabel && (!at.label || it.problemLabel === at.label) && it.view === 'slide' && it.slide === at.i + 1 && it.tool === null,
        `${slug}: problem payload ${it && JSON.stringify([it.type, it.problem, it.problemLabel, it.view, it.slide, at.label])}`);
    }

    // 2. tool window 💬 (a tool opened from the guide, already set up)
    const tw = await p.evaluate(() => { const S = document.querySelectorAll('#stage section');
      for (let i = 0; i < S.length; i++) { window.AwsajPlayer.nav.go(i);
        const btn = [...document.querySelectorAll('#guideBody .gtb, #guideBody .gbb')].find(x => !x.disabled && !/Counter|Ten frame|Place value|Grid|rod|cube|coming soon/i.test(x.textContent + x.className));
        if (btn) { btn.click(); const pn = [...document.querySelectorAll('.panel')].pop(); if (pn) return { i, k: pn.dataset.tool }; } } return null; });
    ok(tw && tw.k, `${slug}: a tool window opened from the guide`);
    if (tw) {
      await p.waitForTimeout(400);
      await p.click('.panel .ph .pfb, .panel .wy-bar .wyfb, .panel .wy-mrow [data-dm="fb"] >> visible=true >> nth=-1');   // Show me (M18): the 💬 is on the Show me row   // the new tool windows (wy): the 💬 is on their bar await p.waitForTimeout(200);
      const d = await dlg(p);
      ok(d.open && d.scope === 'tool' && /^(Tool|Settings):/.test(d.tool) && d.tags.includes('Love it') && d.scopes.includes('general'), `${slug}: tool window 💬 ${JSON.stringify(d)}`);
      await p.screenshot({ path: path.join(OUT, `${slug}_tool_dialog.png`) });
      const it = await send(p, rec, 'Too clunky / too many steps');
      common(it, L, 'Too clunky / too many steps', `${slug} tool window`);
      ok(it && it.type === 'tool' && it.tool === tw.k && it.toolCfg && it.toolCfg.k && it.slide === tw.i + 1, `${slug}: tool payload ${it && JSON.stringify([it.tool, it.toolCfg, it.problemLabel])}`);
      await p.evaluate(() => document.querySelectorAll('.panel').forEach(x => x.remove()));
    }

    // 3. pieces on the slide: the 💬 ✕ chip (counters, set up)
    await p.evaluate(() => { window.AwsajPlayer.nav.go(1); window.AwsajPlayer.TOOLS.counters[1]({ k: 'counters', n: 6, rows: 3 }); });
    await p.waitForTimeout(300);
    // with ⚙ New tools (beta) on (the default), counters open as a kit mat window whose title bar has its own 💬
    const kit = await p.evaluate(() => !!(window.AwsajTK && window.AwsajTK.beta && window.AwsajTK.beta()));
    if (kit) {
      const w = await p.evaluate(() => { const b = [...document.querySelectorAll('.panel .ph .pfb, .panel .wyfb, .wy [data-dm="fb"]')].find(x => x.getBoundingClientRect().width > 0); return { fb: !!b }; });
      ok(w.fb, `${slug}: counters (kit window) has a visible 💬 ${JSON.stringify(w)}`);
      // the old on-slide pieces (⚙ New tools (beta) off) keep their own 💬 ✕ chip: test them too
      await p.evaluate(() => { document.querySelectorAll('.panel').forEach(x => x.remove()); window.AwsajTK.setBeta(false); window.AwsajPlayer.TOOLS.counters[1]({ k: 'counters', n: 6, rows: 3 }); });
      await p.waitForTimeout(300);
    }
    {
      const chips = await p.evaluate(() => ({ n: document.querySelectorAll('#manip .piece').length, first: document.querySelectorAll('#manip .piece.pcfirst').length,
        vis: (() => { const c = document.querySelector('#manip .piece.pcfirst .pcfb'); return !!c && c.getBoundingClientRect().width > 0; })() }));
      ok(chips.n === 6 && chips.first === 1 && chips.vis, `${slug}: counters chip ${JSON.stringify(chips)}`);
    }
    await p.screenshot({ path: path.join(OUT, `${slug}_pieces_chip.png`) });
    await p.click('#manip .piece.pcfirst .pcfb'); await p.waitForTimeout(200);
    let d = await dlg(p);
    ok(d.open && d.scope === 'tool', `${slug}: piece 💬 opens tool feedback ${JSON.stringify(d)}`);
    let it = await send(p, rec, 'Wrong numbers');
    common(it, L, 'Wrong numbers', `${slug} pieces`);
    ok(it && it.type === 'tool' && it.tool === 'counters' && it.toolCfg && it.toolCfg.n === 6 && it.toolState && it.toolState.pieces === 6 && it.toolState.red === 6,
      `${slug}: pieces payload ${it && JSON.stringify([it.tool, it.toolCfg, it.toolState])}`);
    await p.click('#manip .piece.pcfirst .pcx'); await p.waitForTimeout(150);
    ok(await p.evaluate(() => document.querySelectorAll('#manip .piece').length) === 0, `${slug}: chip ✕ takes the counters off the slide`);
    if (kit) await p.evaluate(() => window.AwsajTK.setBeta(true));

    // 4. magic pen: 💬 Magic pen while it is on
    await p.evaluate(() => window.AwsajMagic && window.AwsajMagic.set('color')); await p.waitForTimeout(150);
    if (AP) await p.evaluate(() => window.AwsajAplus.fly('magic'));   // layout C: the magic pen's 💬 is in its flyout (the Magic pen on the rail, tapped again)
    ok(await p.evaluate(s => { const m = document.querySelector(s); return !!m && !m.hidden && m.getBoundingClientRect().width > 0; }, APMAP['#mgFb'] && AP ? APMAP['#mgFb'] : '#mgFb'), `${slug}: magic pen 💬 shows`);
    await p.click('#mgFb'); await p.waitForTimeout(200);
    d = await dlg(p);
    ok(d.open && d.scope === 'tool' && /Magic color/.test(d.label), `${slug}: magic 💬 ${JSON.stringify(d)}`);
    it = await send(p, rec, 'Love it');
    common(it, L, 'Love it', `${slug} magic`);
    ok(it && it.tool === 'magic-color' && it.toolCfg && /^#/.test(it.toolCfg.color), `${slug}: magic payload ${it && JSON.stringify([it.tool, it.toolCfg])}`);
    await p.evaluate(() => window.AwsajMagic.off()); await p.waitForTimeout(100);
    ok(await p.evaluate(() => document.getElementById('mgFb').hidden), `${slug}: magic 💬 hides when the pen is off`);

    // 5. bottom bar 💬: scope switch -> this slide, then general
    await p.evaluate(() => window.AwsajPlayer.nav.go(2)); await p.waitForTimeout(150);
    await p.click('#fbBtn'); await p.waitForTimeout(150);
    await p.click('#fbScope button[data-s="slide"]');
    d = await dlg(p);
    ok(d.scope === 'slide' && /Slide 3 of/.test(d.label) && d.tags.includes('Layout problem'), `${slug}: slide scope ${JSON.stringify(d)}`);
    it = await send(p, rec, 'Layout problem');
    common(it, L, 'Layout problem', `${slug} slide`);
    ok(it && it.type === 'slide' && it.slide === 3 && it.problem === null && it.tool === null, `${slug}: slide payload ${it && JSON.stringify([it.type, it.slide, it.problem])}`);
    await p.click('#fbBtn'); await p.waitForTimeout(150);
    await p.click('#fbScope button[data-s="general"]');
    d = await dlg(p);
    ok(d.scope === 'general' && d.tags.includes('Idea to improve') && d.tags.includes('Bug'), `${slug}: general scope ${JSON.stringify(d)}`);
    await p.screenshot({ path: path.join(OUT, `${slug}_general_dialog.png`) });
    it = await send(p, rec, 'Idea to improve');
    common(it, L, 'Idea to improve', `${slug} general`);
    ok(it && it.type === 'general' && /General feedback/.test(it.note), `${slug}: general payload`);

    // 6. student sheet: 💬 by each problem number
    await p.click('#modeSheet');
    // the 💬 by each problem number, or (probmenu.js, Tim 5 Dec, night) the problem's corner button with its Feedback
    const FB = '.spage .sqfb, .spage .pm';
    for (let i = 0; i < 60 && !(await p.$(FB)); i++) await p.waitForTimeout(200);
    const sq = await p.evaluate(FB => ({ n: document.querySelectorAll(FB).length, q: (document.querySelector(FB) || {}).dataset?.q }), FB);
    ok(sq.n >= 3, `${slug}: sheet problem 💬 buttons ${JSON.stringify(sq)}`);
    if (sq.n) {
      await p.locator(FB).first().scrollIntoViewIfNeeded(); await p.waitForTimeout(300);
      await p.screenshot({ path: path.join(OUT, `${slug}_sheet_marks.png`) });
      if (await p.$('.spage .sqfb')) await p.locator('.spage .sqfb').first().click();
      else sq.pm = await p.evaluate(() => { const m = document.querySelector('.spage .pm'); m.querySelector('.pm-menu').click(); m.querySelector('[data-pm=feedback]').click(); let k = null; try { const r = window.AwsajPlayer.probOf(m.dataset.q); k = r && r.key; } catch (e) { } return { q: m.dataset.q, key: k, page: m._page }; });   // the A+ sheet moves its camera on a tap: pressed directly
      await p.waitForTimeout(200);
      d = await dlg(p);
      ok(d.open && d.scope === 'problem', `${slug}: sheet 💬 opens problem feedback ${JSON.stringify(d)}`);
      it = await send(p, rec, 'Too hard');
      common(it, L, 'Too hard', `${slug} sheet problem`);
      const sqKey = await p.evaluate(q => { try { const r = window.AwsajPlayer.probOf && window.AwsajPlayer.probOf(q); return (r && r.key) || q; } catch (e) { return q; } }, sq.q);   // the player's own key for the problem
      ok(it && it.type === 'problem' && it.view === 'sheet' && (it.problem === sq.q || it.problem === sqKey || (sq.pm && it.problem === sq.pm.key)) && it.page >= 1, `${slug}: sheet payload ${it && JSON.stringify([it.view, it.problem, it.page, sq.q, sq.pm])}`);
      await p.emulateMedia({ media: 'print' });
      ok(await p.evaluate(() => [...document.querySelectorAll('.sqfb, .spage .pm')].every(x => getComputedStyle(x).display === 'none')), `${slug}: sheet 💬 not printed`);
      await p.emulateMedia({ media: 'screen' });
      // guide in the sheet view: "This problem: ..." has a 💬 too
      ok(await p.evaluate(() => !document.querySelector('#guideBody .gthis') || !!document.querySelector('#guideBody .gthis .gph .gqfb')), `${slug}: sheet guide heading 💬`);
    }
    ok(await p.evaluate(() => window.AwsajPlayer.feedbackQueue().length) === 0, `${slug}: nothing queued while the tracker answers`);
    ok(!rec.errs.length, `${slug}: errors ${rec.errs.join(' | ')}`);
    await p.close();
  }

  // 7. offline queue: the route is missing (404, as today) -> saved here, count shown, one request per flush; then sent
  {
    const mock = { fb: 'missing' };
    const { p, rec } = await open(b, mock);
    await p.goto(`${SITE}/lessons/g4-multiples/index.html${VIEW}#slide=3`); await p.waitForTimeout(1200);
    await p.evaluate(() => localStorage.removeItem('awsaj_feedback_queue'));
    for (const t of ['Too hard', 'Too easy', 'Love it']) {
      await p.click('#fbBtn'); await p.waitForTimeout(100);
      await p.click('#fbScope button[data-s="slide"]').catch(() => { });
      if (t !== 'Too hard') await p.click('#fbScope button[data-s="general"]');
      await p.fill('#fbText', 'queued ' + t);
      await p.click('#fbSend'); await p.waitForTimeout(250);
    }
    let q = await p.evaluate(() => ({ n: window.AwsajPlayer.feedbackQueue().length, badge: (document.querySelector('#fbCt .badge-ct') || {}).textContent, toast: document.getElementById('toast').textContent }));
    ok(q.n === 3 && q.badge === '3' && /Saved on this device/.test(q.toast), `offline: queued with count ${JSON.stringify(q)}`);
    await p.click('#fbBtn'); await p.waitForTimeout(100);
    ok(/3 notes are waiting/.test(await p.textContent('#fbWait')), 'offline: dialog says how many are waiting');
    await p.click('#fbCancel');
    const before = rec.posts.length;
    await p.evaluate(() => window.AwsajPlayer.feedbackFlush());
    ok(rec.posts.length - before === 1, `offline: a flush asks the tracker once, not once per note (${rec.posts.length - before})`);
    mock.fb = 'ok';
    await p.evaluate(() => window.AwsajPlayer.feedbackFlush());
    q = await p.evaluate(() => ({ n: window.AwsajPlayer.feedbackQueue().length, badge: !!document.querySelector('#fbCt .badge-ct') }));
    const got = rec.posts.filter(x => x.lesson);
    ok(q.n === 0 && !q.badge && got.length === 3 && got.map(x => x.text).join('|') === 'queued Too hard|queued Too easy|queued Love it', `offline: flushed in order ${JSON.stringify(q)} ${got.map(x => x.text)}`);
    ok(got.every(x => x.cid && x.version && x.ua) && got[1].type === 'general', 'offline: queued notes keep every field');
    ok(!rec.errs.length, `offline: errors ${rec.errs.join(' | ')}`);
    // waiting notes are sent when a lesson opens
    await p.evaluate(() => localStorage.setItem('awsaj_feedback_queue', JSON.stringify([{ lesson: 'G1_X', note: 'old note 1', kind: 'Other', at: '2026-11-01T00:00:00Z' }, { type: 'tool', lesson: 'G2_Y', note: 'old note 2', tool: 'numberline', at: '2026-11-02T00:00:00Z', cid: 'abc' }])));
    const n0 = rec.posts.length;
    await p.goto(`${SITE}/lessons/k-count-from-50-to-100/index.html${VIEW}#slide=1`); await p.waitForTimeout(1500);
    ok(rec.posts.length - n0 === 2 && await p.evaluate(() => window.AwsajPlayer.feedbackQueue().length) === 0, `offline: sent on load (${rec.posts.length - n0})`);
    await p.close();
  }

  // 8. home page: 💬 Feedback sends a general note
  {
    const hmock = { fb: 'ok' };
    const { p, rec } = await open(b, hmock, { width: 1366, height: 800 });
    await p.goto(`${SITE}/index.html`);
    await p.waitForSelector('#sfbBtn', { timeout: 30000 }); await p.waitForTimeout(1500);
    await p.screenshot({ path: path.join(OUT, 'home_button.png') });
    await p.click('#sfbBtn'); await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(OUT, 'home_dialog.png') });
    await p.click('#sfbM .tags button[data-t="Idea to improve"]'); await p.fill('#sfbText', 'fb2 test: home idea'); await p.fill('#sfbName', 'Test');
    await p.click('#sfbSend'); await p.waitForTimeout(400);
    const it = rec.posts.find(x => x.lesson === 'site');
    ok(it && it.type === 'general' && it.view === 'home' && it.tags[0] === 'Idea to improve' && it.text === 'fb2 test: home idea' && it.teacher === 'Test' && !('name' in it) && /^site /.test(it.version) && it.ua && it.cid && it.url,
      `home: general payload ${JSON.stringify(it)}`);
    ok(await p.evaluate(() => getComputedStyle(document.querySelector('#sfbBtn .ct')).display === 'none'), 'home: no waiting count when nothing waits');
    hmock.fb = 'missing';                       // the route missing: the note waits here, and the pill shows the count
    await p.click('#sfbBtn'); await p.click('#sfbM .tags button[data-t="Other"]'); await p.click('#sfbSend'); await p.waitForTimeout(400);
    ok(await p.evaluate(() => document.querySelector('#sfbBtn .ct').textContent === '1' && getComputedStyle(document.querySelector('#sfbBtn .ct')).display !== 'none'
      && JSON.parse(localStorage.getItem('awsaj_feedback_queue')).length === 1), 'home: offline note waits, count shown');
    ok(!rec.errs.length, `home: errors ${rec.errs.join(' | ')}`);
    await p.close();
  }

  // 9. the viewer with mock data
  {
    const items = [
      { id: 3, created_at: '2026-11-27T10:00:00Z', type: 'tool', lesson: 'G4_Multiples', grade: 'G4', title: 'Multiples', view: 'slide', slide: 12, tool: 'counters', tool_cfg: '{"k":"counters","n":6}', tool_state: '{"pieces":6}', tags: '["Wrong numbers"]', text: 'counts are off', note: 'counts are off\n\nTool: counters', problem: 'youdo-2', problem_label: 'You Do 3', name: 'Ms A', status: 'open', device: 'board', version: 'player 2026-11-27 #abc' },
      { id: 2, created_at: '2026-11-27T09:00:00Z', type: 'problem', lesson: 'G4_Multiples', grade: 'G4', title: 'Multiples', view: 'sheet', page: 2, problem: 'youdo-2', problem_label: 'You Do 3', problem_text: 'Is 36 a multiple of 4?', tags: '["Too hard"]', text: 'too hard for my class', note: 'too hard for my class', name: 'Mr B', status: 'open' },
      { id: 1, created_at: '2026-11-26T09:00:00Z', lesson: 'G2_The_3_times_table', grade: 'G2', title: 'The 3 times-table', view: 'slide', slide: 4, section: 'We Do', kind: 'Mistake/error', note: 'old style note', name: 'Ms C', status: 'open' },
      { id: 4, created_at: '2026-11-25T09:00:00Z', type: 'general', lesson: 'site', view: 'home', tags: '["Idea"]', text: 'dark mode please', note: 'dark mode please', status: 'open' }];
    const { p, rec } = await open(b, { fb: 'ok', items });
    await p.addInitScript(() => localStorage.setItem('awsaj_trk', JSON.stringify({ token: 'tok', teacher: { id: 1, name: 'Tim' } })));
    await p.goto(`${SITE}/lessons/feedback.html`); await p.waitForTimeout(800);
    const v = await p.evaluate(() => ({ n: document.querySelectorAll('#items .it').length, tools: document.getElementById('byTool').textContent, probs: document.getElementById('byProblem').textContent,
      types: document.getElementById('byType').textContent, who: document.getElementById('who').textContent, banner: document.getElementById('banner').textContent, done: document.querySelectorAll('#items button[data-st="done"]').length }));
    ok(v.n === 4 && /counters\s*1/.test(v.tools) && /You Do 3\s*2/.test(v.probs) && /problem/.test(v.types) && /Tim/.test(v.who) && !v.banner && v.done === 4, `viewer: renders mock data ${JSON.stringify(v)}`);
    ok(rec.gets.some(g => /status=open/.test(g)), `viewer: GET with status ${rec.gets}`);
    await p.screenshot({ path: path.join(OUT, 'viewer.png'), fullPage: true });
    await p.selectOption('#fType', 'tool');
    ok(await p.evaluate(() => document.querySelectorAll('#items .it').length) === 1, 'viewer: type filter');
    await p.selectOption('#fType', '');
    await p.selectOption('#fTag', 'Too hard');
    ok(await p.evaluate(() => document.querySelectorAll('#items .it').length) === 1, 'viewer: tag filter');
    await p.click('#fClear');
    await p.selectOption('#fGrade', 'G2');
    ok(await p.evaluate(() => document.querySelectorAll('#items .it').length) === 1, 'viewer: grade filter (old-style row)');
    await p.click('#fClear');
    await p.click('#items button[data-st="done"] >> nth=0'); await p.waitForTimeout(300);
    ok(rec.posts.some(x => x.status && x.status.row === 3 && x.status.id === 3 && x.status.status === 'done'), 'viewer: Mark done posts the status (id + row: the live tracker reads id)');
    ok(!rec.errs.length, `viewer: errors ${rec.errs.join(' | ')}`);
    await p.close();
  }
  // 9b. Trends and full log: every status, all pages of 2,000, filters, and the message when older notes cannot be loaded
  for (const paging of [true, false]) {
    const day = n => new Date(Date.now() - n * 864e5).toISOString(), TAGS = ['Too hard', 'Love it', 'Wrong numbers'];
    const items = Array.from({ length: 2300 }, (_, i) => ({ id: 2300 - i, created_at: day(i / 20), type: 'problem', lesson: i % 2 ? 'G4_Multiples' : 'G2_The_3_times_table', grade: i % 2 ? 'G4' : 'G2', title: i % 2 ? 'Multiples' : 'The 3 times-table',
      tags: JSON.stringify([TAGS[i % 3]]), text: 'n' + i, note: 'n' + i, name: 'Ms A', status: i % 4 ? 'done' : 'open' }));
    const { p, rec } = await open(b, { fb: 'ok', items, paging });
    await p.addInitScript(() => localStorage.setItem('awsaj_trk', JSON.stringify({ token: 'tok', teacher: { id: 1, name: 'Tim' } })));
    await p.goto(`${SITE}/lessons/feedback.html`); await p.waitForTimeout(800);
    await p.click('#vTrends'); await p.waitForTimeout(1200);
    const v = await p.evaluate(() => ({ n: +document.querySelector('.tile b').textContent, log: document.querySelectorAll('.log tbody tr').length, cut: /could load only/.test(document.querySelector('.kept').textContent),
      inbox: document.getElementById('inbox').hidden, cols: document.querySelectorAll('.col').length, sum: [...document.querySelectorAll('.col')].reduce((s, c) => s + c.dataset.tip.split('\n').slice(1).reduce((a, x) => a + +x.split(': ')[1], 0), 0) }));
    const want = paging ? 2300 : 2000;
    ok(rec.gets.some(g => /status=all/.test(g)) && v.n === want && v.log === want && v.sum === want && v.cut === !paging && v.inbox, `trends (${paging ? 'older notes load' : 'tracker without before'}): ${JSON.stringify(v)}`);
    if (paging) {
      await p.click('.hb[data-sel="fGrade"][data-k="G2"]');
      ok(await p.evaluate(() => document.getElementById('fGrade').value === 'G2' && +document.querySelector('.tile b').textContent === 1150), 'trends: press a grade to filter');
      await p.click('[data-by="month"]');
      ok(await p.evaluate(() => /Notes each month/.test(document.getElementById('trends').textContent)), 'trends: by month');
      await p.click('#vInbox'); await p.waitForTimeout(500);
      ok(await p.evaluate(() => !document.getElementById('inbox').hidden && document.getElementById('trends').hidden && document.getElementById('fStatus').value === 'open'), 'trends: back to the Inbox, open notes');
    }
    ok(!rec.errs.length, `trends: errors ${rec.errs.join(' | ')}`);
    await p.close();
  }
  // 10. the viewer when the route is missing: the friendly message and this browser's waiting notes
  {
    const { p, rec } = await open(b, { fb: 'missing' });
    await p.addInitScript(() => localStorage.setItem('awsaj_trk', JSON.stringify({ token: 'tok', teacher: { id: 1, name: 'Tim' } })));   // Tim only (18 Dec)
    await p.addInitScript(() => localStorage.setItem('awsaj_feedback_queue', JSON.stringify([
      { type: 'problem', lesson: 'G4_Multiples', grade: 'G4', title: 'Multiples', problem: 'youdo-2', problemLabel: 'You Do 3', tags: ['Too hard'], text: 'waiting note', note: 'waiting note', at: '2026-11-27T08:00:00Z', view: 'slide', slide: 12, cid: 'q1' },
      { type: 'tool', lesson: 'G4_Multiples', grade: 'G4', title: 'Multiples', tool: 'pvchart', toolCfg: { k: 'pvchart', digits: 372 }, tags: ['Tool problem'], text: 'chart too small', note: 'chart too small', at: '2026-11-27T08:05:00Z', view: 'slide', slide: 3, cid: 'q2' }])));
    await p.goto(`${SITE}/lessons/feedback.html`); await p.waitForTimeout(800);
    const v = await p.evaluate(() => ({ banner: document.getElementById('banner').textContent, link: (document.querySelector('#banner a') || {}).getAttribute?.('href'),
      local: document.querySelectorAll('#localBox .it').length, tools: document.getElementById('byTool').textContent }));
    ok(/has not been set up for feedback yet/.test(v.banner) && /TRACKER_FEEDBACK\.md/.test(v.banner) && /TRACKER_FEEDBACK\.md$/.test(v.link) && v.local === 2 && /pvchart/.test(v.tools), `viewer 404: ${JSON.stringify(v)}`);
    await p.screenshot({ path: path.join(OUT, 'viewer_404.png'), fullPage: true });
    ok(!rec.errs.length, `viewer 404: errors ${rec.errs.join(' | ')}`);
    await p.close();
  }
  await b.close();
  console.log(`fb2 feedback: ${passes} passed, ${fails} failed. Screens: ${OUT}`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
