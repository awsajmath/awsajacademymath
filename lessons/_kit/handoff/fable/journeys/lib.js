/* Fable teacher-journey harness: shared helpers (lessons/_kit/handoff/fable/JOURNEYS.md explains how to use it).

   A journey is a lesson taught by a teacher, in PASSES. Each pass is one full teaching run through the lesson on a fresh
   browser context (fresh localStorage), along a different route. Every step is written as the TEACHER'S INTENT
   ("I want them to see 10 tens make 100"), then the action, then automatic invariant checks and a screenshot.

   Usage (see run.js):
     const H = require('./lib');
     const srv = await H.serve();                       // python3 -m http.server on a free port (never 8765)
     const run = H.newRun({ out: 'BASELINE/run-x', shots: 'fail+one' });
     const t = await run.pass({ config: H.CONFIGS.laptop, journey: 'j01', pass: 'p1-slides-first', lesson: 'g2-hundreds', narrative });
     await t.step('I want ...', async () => { await t.next(); });
     await t.end(); await run.finish(); srv.close();

   Every helper that a teacher would do by hand counts taps (t.taps). Helpers never use the player's private API to do
   the teaching (they click the real buttons); AwsajPlayer / AwsajDock are only READ for checks (state, current problem).
   Features that are not built yet (magic ink, magic answer, ...) are detected; a step that needs one is logged as
   SKIP "not built yet" instead of failing. */
'use strict';
const fs = require('fs');
const path = require('path');
const net = require('net');
const { spawn } = require('child_process');
let PW; try { PW = require('playwright'); } catch (e) { PW = require('/opt/node22/lib/node_modules/playwright'); }

const REPO = path.resolve(__dirname, '../../../../..');
const CONFIGS = {
  board: { name: 'board-1920x1080', viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 },
  laptop: { name: 'laptop-1366x768', viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 },
  // the Promethean board as a touch screen: coarse pointer, touch events; ink is drawn with pointerType touch / pen
  touch: { name: 'touch-board-1920x1080', viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1, hasTouch: true, isMobile: false, input: 'touch' },
};
const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
// a simple handwriting (unit box, y down) so ink on the video reads as digits, not scribbles
const GLYPH = {
  '0': [[[.5, 0], [.15, .2], [.1, .6], [.35, 1], [.75, .95], [.9, .5], [.8, .1], [.5, 0]]],
  '1': [[[.25, .2], [.55, 0], [.55, 1]]],
  '2': [[[.1, .25], [.35, 0], [.75, .05], [.85, .3], [.1, 1], [.9, 1]]],
  '3': [[[.1, .1], [.8, .1], [.4, .45], [.85, .65], [.6, 1], [.1, .9]]],
  '4': [[[.7, 1], [.7, 0], [.08, .7], [.95, .7]]],
  '5': [[[.85, 0], [.2, 0], [.15, .45], [.65, .4], [.85, .7], [.5, 1], [.1, .9]]],
  '6': [[[.8, 0], [.3, .35], [.12, .8], [.45, 1], [.85, .78], [.55, .5], [.15, .7]]],
  '7': [[[.08, 0], [.92, 0], [.4, 1]]],
  '8': [[[.5, .48], [.15, .25], [.5, 0], [.85, .25], [.5, .48], [.1, .75], [.5, 1], [.9, .75], [.5, .48]]],
  '9': [[[.85, .3], [.5, .5], [.15, .3], [.5, 0], [.85, .3], [.8, 1]]],
  '+': [[[.5, .2], [.5, .8]], [[.15, .5], [.85, .5]]], '-': [[[.15, .5], [.85, .5]]], '−': [[[.15, .5], [.85, .5]]],
  '=': [[[.1, .35], [.9, .35]], [[.1, .65], [.9, .65]]], '✓': [[[0, .6], [.35, 1], [1, 0]]], '/': [[[.85, 0], [.15, 1]]],
  ' ': [], '~': [[[0, .5], [.25, .3], [.5, .6], [.75, .3], [1, .5]]],
};
// on-screen overlay for videos: a cursor / touch dot with a ripple, and a caption bar (part · intent · teacher words)
const OVERLAY = () => {
  const mk = () => {
    if (document.getElementById('fableCap') || !document.body) return;
    const st = document.createElement('style');
    st.textContent = `#fableCur{position:fixed;z-index:2147483647;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;background:rgba(255,80,0,.55);border:2px solid #fff;box-shadow:0 0 0 2px rgba(0,0,0,.4);pointer-events:none;transition:transform .08s;left:-50px;top:-50px}
#fableCur.down{transform:scale(.7);background:rgba(255,40,0,.85)}.fableRip{position:fixed;z-index:2147483646;width:16px;height:16px;margin:-8px 0 0 -8px;border-radius:50%;border:3px solid rgba(255,80,0,.9);pointer-events:none;animation:fr .6s ease-out forwards}
@keyframes fr{to{transform:scale(4);opacity:0}}
#fableCap{position:fixed;z-index:2147483645;left:50%;transform:translateX(-50%);bottom:72px;max-width:min(1100px,92vw);background:rgba(15,20,30,.86);color:#fff;font:600 17px/1.35 system-ui,sans-serif;padding:8px 14px;border-radius:10px;pointer-events:none;box-shadow:0 4px 16px rgba(0,0,0,.3)}
#fableCap .p{display:inline-block;background:#f5c518;color:#111;border-radius:6px;padding:0 7px;margin-right:8px;font-size:14px}#fableCap .n{opacity:.7;margin-right:6px}#fableCap .s{display:block;font-weight:500;font-style:italic;color:#ffe9a8;margin-top:2px}#fableCap .a{display:block;font-weight:400;font-size:13px;opacity:.75}
#fableBadge{position:fixed;z-index:2147483645;right:10px;top:60px;background:#c0392b;color:#fff;font:600 12px system-ui;padding:3px 8px;border-radius:12px;pointer-events:none;opacity:.92;display:none}`;
    document.head.appendChild(st);
    const cur = document.createElement('div'); cur.id = 'fableCur'; const cap = document.createElement('div'); cap.id = 'fableCap'; cap.style.display = 'none';
    const bd = document.createElement('div'); bd.id = 'fableBadge'; document.body.append(cur, cap, bd);
    const mv = e => { cur.style.left = e.clientX + 'px'; cur.style.top = e.clientY + 'px'; };
    addEventListener('pointermove', mv, true);
    addEventListener('pointerdown', e => { mv(e); cur.classList.add('down'); const r = document.createElement('div'); r.className = 'fableRip'; r.style.left = e.clientX + 'px'; r.style.top = e.clientY + 'px'; document.body.appendChild(r); setTimeout(() => r.remove(), 700); }, true);
    addEventListener('pointerup', () => cur.classList.remove('down'), true);
    const C = {}; const esc = t => String(t || '').replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
    window.__cap = c => { if (c.n != null) { C.n = c.n; C.part = c.part; C.intent = c.intent; C.action = c.action; C.say = c.say || ''; } else if (c.say != null) C.say = c.say;
      cap.style.display = ''; cap.innerHTML = `<span class="n">${C.n || ''}</span>${C.part ? `<span class="p">${esc(C.part)}</span>` : ''}${esc(C.intent)}${C.say ? `<span class="s">“${esc(C.say)}”</span>` : ''}${C.action ? `<span class="a">${esc(C.action)}</span>` : ''}`; };
    window.__badge = (ids, skip) => { bd.style.display = ids.length || skip ? '' : 'none'; bd.style.background = ids.length ? '#c0392b' : '#666'; bd.textContent = ids.length ? '⚠ UI: ' + ids.join(', ') : 'skipped: ' + skip; };
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mk); else mk();
};
let FF = null; const hasFfmpeg = () => { if (FF === null) { try { require('child_process').execFileSync('ffmpeg', ['-version'], { stdio: 'ignore' }); FF = true; } catch (e) { FF = false; } } return FF; };
const TARGET_MIN = 44;
// APLUS=1: run the journeys with the new layout (A+, lessons/_kit/handoff/team/APLUS.md) switched on. The old buttons are
// hidden there; each tap goes to the A+ button that does the same (the map below), and tool windows may sit in a tab of the
// side deck or on the stage (not only body > .panel).
const APLUS = process.env.APLUS === '1';
const PANEL = APLUS ? '.panel' : 'body > .panel';
const APMAP = [[/^#next$/, '#apNext'], [/^#prev$/, '#apPrev'], [/^#pkDn$/, '#apNext'], [/^#pkUp$/, '#apPrev'], [/^#modeSlides$/, '#apViews [data-v=slides]'],
  [/^#modeSheet$/, '#apViews [data-v=sheet]'], [/^#navToc$/, '#apTabs .ap-tab[data-id=contents]'], [/^#guideBtn$/, '#apTabs .ap-tab[data-id=guide]'], [/^#guideX$/, '#apTabs .ap-tab[data-id=guide]'],
  [/^#moreBtn$/, '#apAll'], [/^#fbBtn$/, '#apFbB'], [/^#bar \[data-tool="(\w+)"\]$/, '#apTeach [data-ink="$1"]'], [/^#undo$/, '#apUndo'], [/^#clear$/, '#apPen [data-clear]'],
  [/^#navPrint$/, '#apPrint'], [/^#xpBtn$/, '#apHdrXp'], [/^#bar \.sw\[data-col="([^"]+)"\]$/, '#apPen [data-col="$1"]']];
const apSel = sel => { if (!APLUS) return sel; for (const [re, to] of APMAP) if (re.test(sel)) return sel.replace(re, to); return sel; };               // px, WCAG 2.5.5 / Tim's board: 56 wanted for the pen palette

/* ---------------- server ---------------- */
function freePort(start) {
  return new Promise(res => { const s = net.createServer(); s.once('error', () => res(freePort(start + 1)));
    s.listen(start, '127.0.0.1', () => { const p = s.address().port; s.close(() => res(p)); }); });
}
async function serve(root = REPO, start = +process.env.JOURNEY_PORT || 8790) {
  let port = await freePort(start); if (port === 8765) port = await freePort(8766);
  const ps = spawn('python3', ['-m', 'http.server', String(port), '--bind', '127.0.0.1', '--directory', root], { stdio: 'ignore' });
  for (let i = 0; i < 50; i++) { // wait until it answers
    const ok = await new Promise(r => { const c = net.connect(port, '127.0.0.1', () => { c.end(); r(true); }); c.on('error', () => r(false)); });
    if (ok) break; await new Promise(r => setTimeout(r, 100));
  }
  return { port, base: `http://127.0.0.1:${port}`, close: () => ps.kill() };
}

/* ---------------- run + report ---------------- */
function newRun(opt) {
  const out = path.resolve(opt.out); fs.mkdirSync(path.join(out, 'shots'), { recursive: true });
  const results = { started: new Date().toISOString(), base: opt.base, shots: opt.shots || 'fail+one', video: !!opt.video, passes: [] };
  if (opt.video) fs.mkdirSync(path.join(out, 'videos'), { recursive: true });
  let browser = null;
  const run = {
    out, results,
    opt,
    async browser() { if (!browser) browser = await (opt.slowMo ? PW.chromium.launch({ slowMo: +opt.slowMo }) : PW.chromium.launch()); return browser; },
    async pass(o) { const t = new Teacher(run, o); await t.start(); return t; },
    async finish() {
      if (browser) await browser.close();
      results.finished = new Date().toISOString();
      fs.writeFileSync(path.join(out, 'results.json'), JSON.stringify(results, null, 1));
      require('./report').write(out, results);
      return results;
    },
  };
  return run;
}

/* ---------------- the teacher ---------------- */
class Teacher {
  constructor(run, o) {
    this.run = run; this.o = o; this.cfg = o.config || CONFIGS.laptop;
    this.rec = { journey: o.journey, pass: o.pass, lesson: o.lesson, config: this.cfg.name, narrative: o.narrative || '', steps: [], started: Date.now() };
    run.results.passes.push(this.rec);
    this.errs = []; this.taps = 0; this.marks = []; this.state = { guide: true, expectTool: null }; this.n = 0; this.shotOne = false;
    this.input = this.cfg.input === 'touch' ? 'touch' : 'mouse';
  }
  async start() {
    const b = await this.run.browser();
    const c = Object.assign({}, this.cfg); delete c.name; delete c.input;
    this.video = !!this.run.opt.video;
    // natural teacher pacing: pauses after each action (and handwriting-speed ink) when recording, or with --pace
    this.pace = this.run.opt.pace != null ? +this.run.opt.pace : this.video ? 1 : 0;
    if (this.video) c.recordVideo = { dir: path.join(this.run.out, 'videos', 'tmp'), size: c.viewport };
    this.ctx = await b.newContext(c);
    if (APLUS) await this.ctx.addInitScript(() => { try { if (!localStorage.getItem('awsajPlayer:layout')) localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });
    if (this.video) await this.ctx.addInitScript(OVERLAY);
    // never reach the internet (feedback tracker, fonts): answer the tracker with OK and record what was sent
    this.sent = [];
    await this.ctx.route(u => !/^https?:\/\/(127\.0\.0\.1|localhost)/.test(u.href), r => {
      const q = r.request(); if (/feedback/.test(q.url())) { this.sent.push({ url: q.url(), body: q.postData() }); return r.fulfill({ status: 200, contentType: 'application/json', body: '{"ok":true}' }); }
      return r.abort();
    });
    // smoothness probes: layout shifts (CLS-like, ignoring shifts right after input), long tasks (> 50 ms main-thread
    // blocks) and slow frames (rAF gaps > 50 ms); each step reads and resets them
    await this.ctx.addInitScript(() => {
      const P = window.__fable = { cls: 0, shifts: 0, long: 0, longN: 0, slowFrames: 0, frames: 0 };
      try { new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) { P.cls += e.value; P.shifts++; } })).observe({ type: 'layout-shift', buffered: true }); } catch (e) { }
      try { new PerformanceObserver(l => l.getEntries().forEach(e => { P.long += e.duration; P.longN++; })).observe({ type: 'longtask', buffered: true }); } catch (e) { }
      let last = 0; const f = t => { if (last && t - last > 50) P.slowFrames++; P.frames++; last = t; requestAnimationFrame(f); }; requestAnimationFrame(f);
    });
    this.page = await this.ctx.newPage(); this.page.setDefaultTimeout(6000); this.bind(this.page); this.vt0 = Date.now();
    const base = this.run.results.base || this.o.base;
    await this.page.goto(`${base}/lessons/${this.o.lesson}/index.html`, { waitUntil: 'load' });
    await this.page.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav, null, { timeout: 15000 });
    await this.page.waitForTimeout(600);
    this.lesson = await this.page.evaluate(() => ({ id: LESSON.id, title: LESSON.title, grade: LESSON.grade, sheet: LESSON.sheet, extra: LESSON.extra,
      slides: [...document.querySelectorAll('#stage section')].map((s, i) => ({ i, sec: s.dataset.sec, bar: ((s.querySelector('.bar span') || {}).textContent || '').trim(), probs: s.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell').length, ypop: s.querySelectorAll('template.ypop').length })) }));
    this.features = await this.detectFeatures();
    this.rec.lessonTitle = this.lesson.title; this.rec.features = this.features;
  }
  bind(p) {
    p.on('pageerror', e => this.errs.push('pageerror: ' + e.message));
    p.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|Failed to load resource/.test(m.text())) this.errs.push('console: ' + m.text()); });
    p.on('dialog', d => d.accept());                 // "Clear all marks?" confirm: the teacher says yes
  }
  async detectFeatures() {
    return this.page.evaluate(() => {
      const q = s => !!document.querySelector(s), txt = re => [...document.querySelectorAll('button,[title]')].some(b => re.test((b.title || '') + ' ' + b.textContent));
      return {
        magicInk: q('[data-tool="magic"], [data-tool="magicink"], [data-p="magic"]') || txt(/magic (colou?r|ink|pen)/i),
        magicAnswer: q('[data-tool="magicans"], [data-p="magicans"]') || txt(/magic answer/i),
        dock: !!window.AwsajDock, nav: !!window.AwsajNav, penpal: q('#penpal'), bestRow: q('.gbest, .gbest-top') || /gbest|data-best/.test(document.documentElement.innerHTML.slice(0, 2e6)),
        support: /gsupport/.test(document.documentElement.innerHTML.slice(0, 3e6)), tools: Object.keys((window.AwsajPlayer || {}).TOOLS || {}).length,
      };
    });
  }

  /* ----- one step: intent, action, checks, screenshot ----- */
  async step(intent, fn, opt = {}) {
    const s = { i: ++this.n, intent, action: opt.action || '', t0: Date.now(), taps: 0, checks: [], notes: [] };
    this.cur = s; const tap0 = this.taps; this.errs.length = 0;
    s.vt = +((Date.now() - this.vt0) / 1000).toFixed(1);
    if (this.video) { s.part = await this.part(); await this.caption({ n: s.i, part: s.part, intent, say: opt.say || '', action: opt.action || '' }); await this.wait(900); }
    try { const r = await fn(); if (r && r.skip) { s.skip = r.skip; } if (r && r.note) s.notes.push(r.note); }
    catch (e) { s.checks.push({ id: 'action', ok: false, level: 'fail', msg: String(e.message || e).split('\n')[0].slice(0, 300) }); }
    s.actMs = Date.now() - s.t0;
    await this.wait(700);                              // let the class (and the video) see what happened
    s.readyMs = await this.settle();                  // until the screen stops moving (time-to-ready)
    s.ms = Date.now() - s.t0; s.taps = this.taps - tap0;
    s.perf = await this.page.evaluate(() => { const P = window.__fable || {}, o = { cls: +(P.cls || 0).toFixed(3), shifts: P.shifts || 0, longMs: Math.round(P.long || 0), longN: P.longN || 0, slowFrames: P.slowFrames || 0 };
      Object.assign(P, { cls: 0, shifts: 0, long: 0, longN: 0, slowFrames: 0, frames: 0 }); return o; }).catch(() => ({}));
    if (!s.skip) await this.check(s, opt);
    s.ok = !s.checks.some(c => !c.ok && c.level === 'fail');
    if (this.video) await this.badge(s.checks.filter(c => !c.ok && c.level === 'fail').map(c => c.id), s.skip);
    s.view = await this.where().catch(() => null);
    const want = this.run.results.shots;
    if (want === 'all' || !s.ok || opt.shot || (!this.shotOne && s.i >= 3 && want !== 'none')) {
      const f = `${this.rec.journey}_${this.rec.pass}_${this.cfg.name}_${String(s.i).padStart(2, '0')}.jpg`.replace(/[^\w.-]/g, '_');
      try { await this.page.screenshot({ path: path.join(this.run.out, 'shots', f), type: 'jpeg', quality: 70 }); s.shot = 'shots/' + f; if (s.ok) this.shotOne = true; } catch (e) { }
    }
    delete s.t0; this.rec.steps.push(s);
    return s;
  }
  note(t) { if (this.cur) this.cur.notes.push(t); }
  /** a teacher's pause (scaled by pace; 0 when not recording) */
  wait(ms) { return this.pace ? this.page.waitForTimeout(ms * this.pace) : Promise.resolve(); }
  /** the lesson part on screen now (Warm-up / I Do / ... / Student sheet) */
  async part() { return this.page.evaluate(() => { const N = window.AwsajPlayer.nav; if (N.mode() === 'sheet') return 'Student sheet'; const s = document.querySelectorAll('#stage section')[N.cur()]; return s ? (((s.querySelector('.bar span') || {}).textContent || s.dataset.sec || '').trim()) : ''; }).catch(() => ''); }
  async caption(c) { if (this.video) await this.page.evaluate(c => window.__cap && window.__cap(c), c).catch(() => {}); }
  async badge(ids, skip) { if (this.video) await this.page.evaluate(([ids, skip]) => window.__badge && window.__badge(ids, skip), [ids, skip || '']).catch(() => {}); }
  /** the teacher says something (the guide's Say line): shown as the subtitle, with time to say it */
  async say(text) { if (!text) return; text = String(text).trim().replace(/^[“"]+|[”"]+$/g, ""); this.note('Teacher says: ' + text.slice(0, 200)); if (this.video) { await this.caption({ say: text }); await this.wait(Math.min(4500, 900 + text.length * 35)); } }
  /** students work (think time): a caption and a pause */
  async think(text = 'Students try it on their sheet.', ms = 2500) { this.note(text); if (this.video) { await this.caption({ say: '⏳ ' + text }); await this.wait(ms); } }
  /** wait until the stage, the sheet, the guide and the tool windows stop moving for 3 frames in a row (max 4 s); returns ms */
  async settle(max = 4000) {
    const t0 = Date.now();
    await this.page.evaluate(max => new Promise(res => {
      const sig = () => [...document.querySelectorAll('#stage, #sheet, #guide, ' + (document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + ', .sfocus, #ydpop')].map(e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(','); }).join('|') + document.querySelectorAll('#sheet .spage').length;
      let last = '', same = 0; const t = performance.now();
      const f = () => { const s = sig(); same = s === last ? same + 1 : 0; last = s; if (same >= 3 || performance.now() - t > max) return res(); requestAnimationFrame(f); };
      setTimeout(() => requestAnimationFrame(f), 60);
    }), max).catch(() => {});
    return Date.now() - t0;
  }
  async end() {
    this.rec.ms = Date.now() - this.rec.started; this.rec.taps = this.taps;
    this.rec.ok = this.rec.steps.every(s => s.ok);
    this.rec.feedbackSent = this.sent.length;
    const vid = this.video && this.page.video();
    await this.ctx.close();
    if (vid) {
      const base = `${this.rec.lesson}_${this.rec.pass}_${this.cfg.name}`.replace(/[^\w.-]/g, '_'), dir = path.join(this.run.out, 'videos');
      try {
        const src = await vid.path(); let f = base + '.webm'; fs.renameSync(src, path.join(dir, f));
        if (this.run.opt.mp4 && hasFfmpeg()) { try { require('child_process').execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', path.join(dir, f), '-c:v', 'libx264', '-crf', '30', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(dir, base + '.mp4')]); fs.unlinkSync(path.join(dir, f)); f = base + '.mp4'; } catch (e) { } }
        this.rec.video = 'videos/' + f;
        // chapters: step -> time (JSON) and WebVTT captions (part · intent · teacher words), for the report's player
        const ch = this.rec.steps.map(st => ({ i: st.i, t: st.vt, part: st.part || '', intent: st.intent, ok: st.ok, skip: st.skip || '' }));
        fs.writeFileSync(path.join(dir, base + '.chapters.json'), JSON.stringify(ch, null, 1));
        const ts = x => { const h = Math.floor(x / 3600), m = Math.floor(x / 60) % 60, sec = (x % 60).toFixed(3); return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${sec.padStart(6, '0')}`; };
        const end = (Date.now() - this.vt0) / 1000;
        fs.writeFileSync(path.join(dir, base + '.vtt'), 'WEBVTT\n\n' + ch.map((c, k) => `${k + 1}\n${ts(c.t)} --> ${ts(k + 1 < ch.length ? ch[k + 1].t : end)}\n${c.i}. ${c.part ? c.part + ' · ' : ''}${c.intent}${c.ok ? '' : ' [UI problem]'}\n`).join('\n'));
        this.rec.chapters = 'videos/' + base + '.chapters.json'; this.rec.vtt = 'videos/' + base + '.vtt';
      } catch (e) { this.rec.videoError = String(e.message || e); }
    }
    try { fs.rmSync(path.join(this.run.out, 'videos', 'tmp'), { recursive: true, force: true }); } catch (e) { }
  }

  /* ----- where are we ----- */
  where() {
    return this.page.evaluate(() => {
      const N = window.AwsajPlayer.nav, pop = !document.getElementById('ydpop').hidden;
      const sq = N.sheetQ && N.sheetQ();
      return { mode: N.mode(), slide: N.cur(), sec: (document.querySelectorAll('#stage section')[N.cur()] || {}).dataset?.sec,
        pick: [...document.querySelectorAll('#stage section.on .picked')].length ? [...document.querySelectorAll('#stage section.on ' + '.wcell, .acell, .ccell, .ylist > li, .ecell')].findIndex(e => e.classList.contains('picked')) : -1,
        pop, sheetQ: sq ? sq.q : null, panels: document.querySelectorAll('' + (document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + '').length, guide: document.body.classList.contains('guideopen'),
        dock: window.AwsajDock ? window.AwsajDock.state() : null };
    });
  }

  /* ----- low-level input (counts taps) ----- */
  async tapSel(sel, opt = {}) {
    sel = apSel(sel);
    if (APLUS && sel === '#pkBig') { await this.page.evaluate(() => document.getElementById('pkBig').click()); this.taps++; return; }
    const el = this.page.locator(sel).filter({ visible: true }).first();
    await el.waitFor({ state: 'visible', timeout: opt.timeout || 4000 });
    this.taps++;
    if (this.input === 'touch') await el.tap({ timeout: 4000 }); else await el.click({ timeout: 4000 });
  }
  async tapText(scope, re) {
    const el = this.page.locator(scope).filter({ hasText: re }).filter({ visible: true }).first();
    await el.waitFor({ state: 'visible', timeout: 4000 }); this.taps++;
    if (this.input === 'touch') await el.tap(); else await el.click();
  }
  async key(k) { this.taps++; await this.page.keyboard.press(k); }

  /* ----- moving through the lesson ----- */
  next() { return this.tapSel('#next'); }
  prev() { return this.tapSel('#prev'); }
  problemDown() { return this.tapSel('#pkDn'); }
  problemUp() { return this.tapSel('#pkUp'); }
  async slides() { await this.tapSel('#modeSlides'); }
  async sheet() {
    await this.tapSel('#modeSheet');
    await this.page.waitForFunction(() => document.querySelectorAll('#sheet .spage').length > 0, null, { timeout: 15000 });
    await this.page.waitForTimeout(500);
  }
  /** Contents menu: go to a part ("I Do") or one of its problems ("I Do 1"), in the current view */
  async contents(part, item) {
    if (APLUS) {          // A+: ☰ Contents is a tab of the side deck; a tap goes there in the current view
      await this.tapSel('#apTabs .ap-tab[data-id=contents]');
      const pi = await this.page.evaluate(src => { const re = new RegExp(src, 'i'); return window.AwsajNav.toc.findIndex(p => re.test(p.title) || re.test(p.sec)); }, part);
      if (pi < 0) throw new Error('no part ' + part + ' in Contents');
      const sel = `.appane[data-id=contents] [data-cp="${pi}"]` + (item != null && await this.page.locator(`.appane[data-id=contents] [data-cp="${pi}"][data-ci="${item}"]`).count() ? `[data-ci="${item}"]` : '');
      await this.tapSel(sel); await this.page.waitForTimeout(900); return;
    }
    await this.tapSel('#navToc');
    const scope = this.page.locator('#navTocBox .ntp').filter({ has: this.page.locator('.ntsec', { hasText: new RegExp(part, 'i') }) }).first();
    if (item == null) { this.taps++; await scope.locator('.ntsec').click(); }
    else { const b = scope.locator('.nti').nth(item); if (await b.count()) { this.taps++; await b.click(); } else { this.taps++; await scope.locator('.ntsec').click(); } }
    await this.page.waitForTimeout(900);
  }
  /** next slide whose section is sec (Warm-up, Check, Learn, I Do, We Do, You Do, Exit) using ▶ only, like a teacher */
  async nextUntil(sec, nth = 0, max = 40) {
    for (let k = 0; k < max; k++) {
      const w = await this.where(); const s = this.lesson.slides[w.slide];
      if (w.mode === 'slides' && s && s.sec === sec && !/answers|Extra/i.test(s.bar)) { if (nth-- <= 0) return w.slide; }
      if (w.slide >= this.lesson.slides.length - 1) throw new Error('no ' + sec + ' slide found');
      if (w.pop) await this.tapSel('#ydhead .ypx');
      await this.next();
    }
  }
  /** click a problem on the current slide (picks it; a You Do problem opens the pop-up) */
  async pickProblem(n) {
    const els = this.page.locator('#stage section.on').locator(PROB_SEL);
    const c = await els.count(); if (!c) throw new Error('no problems on this slide');
    const el = els.nth(Math.min(n, c - 1)); this.taps++;
    if (this.input === 'touch') await el.tap({ position: { x: 20, y: 20 } }); else await el.click({ position: { x: 20, y: 20 } });
  }
  async closePop() { if (await this.page.locator('#ydhead').isVisible()) await this.tapSel('#ydhead .ypx'); }
  /** student sheet: step to the next problem (▼) n times */
  async sheetProblem(steps = 1) { for (let i = 0; i < steps; i++) await this.problemDown(); await this.page.waitForTimeout(500); }

  /* ----- the guide ----- */
  async guideOpen(on = true) {
    if (APLUS) {          // A+: the guide is the 📘 tab of the side deck (one guide); open = that tab shown, close = deck folded
      const is = await this.page.evaluate(() => { const s = window.AwsajAplus.state(); return s.active === 'guide' && !s.collapsed; });
      if (is !== on) await this.tapSel('#apTabs .ap-tab[data-id=guide]');
      this.state.guide = on; return;
    }
    const is = await this.page.evaluate(() => document.body.classList.contains('guideopen'));
    if (is !== on) await this.tapSel(on ? '#guideBtn' : '#guideX');
    this.state.guide = on;
  }
  async guidePos(pos) {
    if (APLUS) { await this.guideOpen(true); return { note: "A+: one guide, in the side deck (no side / top / bottom)" }; }
    await this.guideOpen(true); await this.tapSel(`#guide .gpos button[data-p="${pos}"]`); }
  /** read what the guide says for this problem: the Say lines, steps and student line; returns text (also logged) */
  async readGuide() {
    const g = await this.page.evaluate(() => {
      const gb = document.getElementById('guideBody'); if (!gb) return null;
      const th = gb.querySelector('.gq.gpick') || gb.querySelector('.gthis') || gb;
      const t = s => [...th.querySelectorAll(s)].map(e => e.textContent.trim()).filter(Boolean);
      return { title: (document.getElementById('guideTitle') || {}).textContent, stu: t('.tws-stu'), steps: t('.tws-step'), say: t('.tws-say'), student: t('.tws-st'),
        best: [...document.querySelectorAll('.gbest-top .gbb')].map(b => b.textContent.trim()), words: th.textContent.trim().split(/\s+/).length,
        scrollToSee: th.getBoundingClientRect().bottom > (gb.getBoundingClientRect().bottom + 2) };
    });
    if (g && (g.say[0] || g.stu[0])) await this.say(g.say[0] || g.stu[0]);
    if (g) this.note(`Guide "${g.title}": ${g.say.length} Say, ${g.steps.length} steps, ${g.words} words${g.scrollToSee ? ' (must scroll to read it all)' : ''}. Say: ${(g.say[0] || g.stu[0] || '—').slice(0, 160)}`);
    return g;
  }
  async expandAll() { await this.tapSel('#guideBody .tws-all'); }
  async chip(kind) { await this.tapSel(`#guideBody .tws-chip.c-${kind}`); }       // watch, ell, tier, pt ...

  /* ----- tools ----- */
  async panels() {
    return this.page.evaluate(() => [...document.querySelectorAll('' + (document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + '')].map(p => { const r = p.getBoundingClientRect();
      return { id: p.id, tool: p.dataset.tool || '', title: (p.querySelector('.pt') || {}).textContent, docked: p.dataset.docked === '1', r: [r.left, r.top, r.width, r.height].map(Math.round) }; }));
  }
  async pieces() { return this.page.evaluate(() => document.querySelectorAll('#manip > *').length); }
  /** open best tool by rank (1-3) from the "★ Best tools" row at the top of the guide */
  async bestTool(rank = 1) {
    await this.guideOpen(true);
    const b = this.page.locator('.gbest-top .gbb').nth(rank - 1);
    if (!(await b.count())) return { skip: 'no best-tools row for this problem (data not filled yet)' };
    const planned = await b.evaluate(e => e.classList.contains('planned'));
    const k = await b.getAttribute('data-k'); this.taps++;
    if (this.input === 'touch') await b.tap(); else await b.click();
    this.state.expectTool = planned ? null : k;
    if (planned) return { note: `best tool ${rank} = ${k} is planned (coming soon chip)` };
    return this.expectOpened(k);
  }
  /** open a tool from the guide's "Tools:" row of the current problem by key (or the first) */
  async guideTool(key) {
    await this.guideOpen(true);
    const i = await this.page.evaluate(k => {
      const boxes = [...document.querySelectorAll('#guideBody .gq.gpick .gtools, #guideBody .gthis .gtools, #guideBody .gtools')].filter(b => !b.closest('.gsupport'));
      for (const box of boxes) { let l = []; try { l = JSON.parse(box.dataset.tools || '[]'); } catch (e) { }
        const j = k ? l.findIndex(c => c.k === k) : 0; const btns = box.querySelectorAll('.gtb');
        if (j >= 0 && btns[j] && !btns[j].disabled) { btns[j].setAttribute('data-fable', '1'); return { k: l[j].k, cfg: l[j] }; } }
      return null;
    }, key || null);
    if (!i) return { skip: `tool ${key || '(any)'} not in this problem's guide tools` };
    await this.tapSel('[data-fable="1"]'); await this.page.evaluate(() => document.querySelectorAll('[data-fable]').forEach(e => e.removeAttribute('data-fable')));
    this.state.expectTool = i.k; return this.expectOpened(i.k, i.cfg);
  }
  /** open a tool from 🧰 Tools ▾ (no set-up: the tool's own defaults) */
  async menuTool(key) {
    const label = await this.page.evaluate(k => (window.AwsajPlayer.TOOLS[k] || [])[0], key);
    if (!label) return { skip: 'tool ' + key + ' not in this build' };
    await this.tapSel('#moreBtn');
    const b = APLUS ? this.page.locator(`#apTools [data-tool*='"k":"${key}"']`).first() : this.page.locator('#more button').filter({ hasText: label }).first(); this.taps++; await b.click();
    this.state.expectTool = key; return this.expectOpened(key);
  }
  async expectOpened(k, cfg) {
    await this.page.waitForTimeout(500);
    const r = await this.page.evaluate(([k, cfg]) => {
      const ps = [...document.querySelectorAll('' + (document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + '')], p = ps.find(x => x.dataset.tool === k) || ps[ps.length - 1];
      const pcs = document.querySelectorAll('#manip > *').length;
      if (!p) return { panel: false, pieces: pcs };
      const text = p.innerText + ' ' + [...p.querySelectorAll('svg text, input')].map(e => e.value || e.textContent).join(' ');
      const vals = []; if (cfg) for (const key of ['n', 'value', 'digits', 'count', 'a', 'b', 'total', 'start', 'end', 'to', 'from', 'price', 'num', 'den', 'whole']) { const v = cfg[key]; if (typeof v === 'number' || (typeof v === 'string' && /\d/.test(v))) vals.push(String(v)); }
      const norm = s => String(s).replace(/[,\s]/g, '');
      const missing = vals.filter(v => !norm(text).includes(norm(v)));
      return { panel: true, id: p.id, tool: p.dataset.tool, vals, missing };
    }, [k, cfg || null]);
    if (!r.panel && !r.pieces) throw new Error(`tool ${k} did not open (no window, no pieces)`);
    if (r.panel && r.missing && r.missing.length && r.vals.length) this.cur.checks.push({ id: 'tool-values', ok: false, level: 'warn', msg: `${k}: set-up values not shown as text: ${r.missing.join(', ')} (graphical tool? see screenshot)` });
    else if (r.vals && r.vals.length) this.cur.checks.push({ id: 'tool-values', ok: true, level: 'fail', msg: `${k}: ${r.vals.join(', ')} shown` });
    return { note: r.panel ? `opened ${k} in window ${r.id}` : `opened ${k} as ${r.pieces} pieces on the slide` };
  }
  /** mark the tool window to act on (tool key k, or the top-most one) and return a CSS selector for it */
  async ps(k) {
    await this.page.evaluate(k => { document.querySelectorAll('[data-fl]').forEach(e => e.removeAttribute('data-fl'));
      const ps = [...document.querySelectorAll('' + (document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + '')].filter(p => !k || p.dataset.tool === k || p.id === 'p-' + k);
      const vis = p => !p.closest('.appane:not(.on), #apdeck.collapsed');
      const p = ps.sort((a, b) => (vis(a) - vis(b)) || (+a.style.zIndex || 0) - (+b.style.zIndex || 0)).pop(); if (p) p.setAttribute('data-fl', '1'); }, k || null);
    if (APLUS) {
      const hid = await this.page.evaluate(() => { const p = document.querySelector('[data-fl="1"]'); return p && p.closest('.appane:not(.on), #apdeck.collapsed') ? p.id : null; });
      if (hid) { await this.tapSel(`#apTabs .ap-tab[data-id="tool:${hid}"]`); await this.page.waitForTimeout(300); }
    }
    return PANEL + '[data-fl="1"]';
  }
  async closeTool(k) { await this.tapSel(`${await this.ps(k)} .ph .x`); }
  async closeAllTools() {
    if (APLUS) { if (await this.page.evaluate(() => Object.keys(window.AwsajAplus.W).length)) { if (await this.page.evaluate(() => window.AwsajAplus.state().collapsed)) await this.tapSel('#apCollapse'); await this.tapSel('#apMore'); await this.tapSel('#apMoreMenu [data-mm=closetools]'); } return; } for (let i = 0; i < 8; i++) { if (!(await this.page.locator(PANEL).count())) break; await this.tapSel(`${await this.ps(null)} .ph .x`); } }
  async toolZoom(k, dir = '+', times = 1) {
    const sel = `${await this.ps(k)} .ph ${dir === '+' ? '.zp' : '.zm'}`;
    if (!(await this.page.locator(sel).isVisible())) return { skip: `A${dir === '+' ? '+' : '−'} is not shown on this tool (docked tools hide A+ / A−)` };
    for (let i = 0; i < times; i++) await this.tapSel(sel);
  }
  /** press a button inside a tool window by its text ("Make a hundred", "Show all", ...) */
  async toolBtn(k, text) {
    const b = this.page.locator(`${await this.ps(k)} .pb2 button`).filter({ hasText: text }).filter({ visible: true }).first();
    if (!(await b.count())) return { skip: `no "${text}" button in ${k || 'the tool'} (folded set-up?)` };
    this.taps++; if (this.input === 'touch') await b.tap(); else await b.click();
  }
  /** Tim's "not smooth" example (decimal grid, 27 Nov): is the control a teacher needs (by its text, e.g. "Grid",
      "hundredths", "Make a hundred") on screen inside the tool WITHOUT scrolling or opening "Change numbers"?
      Records check 'tool-control-reachable' (warn) and returns { found, hiddenInSettings, needsScroll }. */
  async controlReach(k, re) {
    const r = await this.page.evaluate(([sel, src]) => {
      const rx = new RegExp(src, 'i'), p = document.querySelector(sel); if (!p) return { found: false };
      const b2 = p.querySelector('.pb2') || p, br = b2.getBoundingClientRect();
      const el = [...p.querySelectorAll('button, label, select, summary, option, input')].find(e => rx.test(e.textContent + ' ' + (e.title || '') + ' ' + (e.value || '')));
      if (!el) return { found: false };
      const d = el.closest('details'), hidden = !!(d && !d.open && !el.matches('summary')), r = (el.matches('option') ? el.closest('select') : el).getBoundingClientRect();
      return { found: true, hiddenInSettings: hidden, needsScroll: !hidden && (r.bottom > br.bottom + 2 || r.top < br.top - 2 || r.bottom > innerHeight), text: el.textContent.trim().slice(0, 40) };
    }, [await this.ps(k), re.source || String(re)]);
    const ok = r.found && !r.hiddenInSettings && !r.needsScroll;
    if (this.cur) this.cur.checks.push({ id: 'tool-control-reachable', ok, level: 'warn', msg: ok ? `"${r.text}" visible` : !r.found ? `no control matching /${re.source || re}/ in ${k}` : `"${r.text}" in ${k} is ${r.hiddenInSettings ? 'hidden in "Change numbers" (extra taps)' : 'below the fold (must scroll)'}` });
    return r;
  }
  /** what a tool is set to now (readout text + a mode signature: decimal grid cell count, fraction parts, number line ends) */
  async toolState(k) {
    return this.page.evaluate(sel => { const p = document.querySelector(sel); if (!p) return null;
      return { text: ((p.querySelector('.tk-out') || p).innerText || '').replace(/\s+/g, ' ').trim().slice(0, 160), cells: p.querySelectorAll('.tk-dc').length,
        inputs: [...p.querySelectorAll('input, select')].map(i => i.value).join('|').slice(0, 160) }; }, await this.ps(k));
  }
  /** close a tool and open it again the same way: does it remember the teacher's last settings? */
  async reopenRemembers(k, how) {
    const before = await this.toolState(k); await this.closeTool(k); await how(); const after = await this.toolState(k);
    const ok = !!(before && after && before.cells === after.cells && before.inputs === after.inputs);
    this.cur.checks.push({ id: 'tool-remembers', ok, level: 'warn', msg: ok ? 'same settings after reopening' : `reopened ${k} forgot the teacher's settings (${JSON.stringify(before)} -> ${JSON.stringify(after)})` });
  }
  /** text the tool shows now (its readout), for checking values */
  async toolText(k) { return this.page.locator(await this.ps(k)).first().innerText().catch(() => ''); }
  async toolFold(k) { await this.tapSel(`${await this.ps(k)} .ph .sm`); }
  async dockToggle(k) { await this.tapSel(`${await this.ps(k)} .ph .dk`); }      // ◫ side by side / ⧉ popup (flips)
  /** make sure the tools are docked (◫ side by side) or floating (⧉ popup); taps only if they are not already */
  async dock(k, want = true) {
    const sel = await this.ps(k); const d = await this.page.evaluate(sel => { const p = document.querySelector(sel); return p ? p.dataset.docked === '1' : null; }, sel);
    if (d === null) return { skip: 'no tool window open' };
    if (d === want) return { note: `already ${want ? 'docked' : 'floating'} (Auto layout at this width)` };
    await this.tapSel(`${sel} .ph .dk`);
  }
  float(k) { return this.dock(k, false); }
  async zoomToggle(k) { await this.tapSel(`${await this.ps(k)} .ph .dz`); }      // 🔍
  /** drag a tool by its title bar by (dx, dy): it must only MOVE (size unchanged) */
  async dragTool(k, dx, dy) {
    const h = this.page.locator(`${await this.ps(k)} .ph .pt`).first();
    const b = await h.boundingBox(); if (!b) throw new Error('tool title bar not visible');
    const p0 = await this.panels();
    await this.pointerDrag([[b.x + 10, b.y + b.height / 2], [b.x + 10 + dx, b.y + b.height / 2 + dy]]);
    const p1 = await this.panels();
    const a = p0.find(x => !k || x.tool === k), z = p1.find(x => x.id === (a && a.id));
    if (a && z && !a.docked && (Math.abs(a.r[2] - z.r[2]) > 3 || Math.abs(a.r[3] - z.r[3]) > 3))
      this.cur.checks.push({ id: 'drag-moves-only', ok: false, level: 'fail', msg: `drag changed size ${a.r[2]}x${a.r[3]} -> ${z.r[2]}x${z.r[3]}` });
  }
  /** resize from the ⇲ corner handle */
  async resizeTool(k, dx, dy) {
    if (APLUS && await this.page.evaluate(() => { const p = document.querySelector('[data-fl="1"]') || document.querySelector('.ap-host > .panel'); return !!p && !!p.closest('.ap-host'); })) {
      const e = this.page.locator('#apStage.on .st-edge').first(), eb = await e.boundingBox().catch(() => null);
      if (!eb) return { skip: 'A+: the tool fills its tab (resize the deck by its edge)' };
      await this.pointerDrag([[eb.x + eb.width / 2, eb.y + eb.height / 2], [eb.x + eb.width / 2 - dx, eb.y + eb.height / 2 - dy]]); return { note: 'A+: resized the stage tool with its divider' };
    }
    const h = this.page.locator(`${await this.ps(k)} .rz`).first(); const b = await h.boundingBox();
    if (!b) return { skip: 'no visible resize handle (docked tools have none)' };
    await this.pointerDrag([[b.x + b.width / 2, b.y + b.height / 2], [b.x + b.width / 2 + dx, b.y + b.height / 2 + dy]]);
  }
  async toolFeedback(k, tag = 'Tool problem') {
    await this.tapSel(`${await this.ps(k)} .ph .pfb`); await this.page.waitForTimeout(300);
    const lab = await this.page.locator('#fbOnLabel').textContent().catch(() => '');
    await this.tapSel(`#fbTags button[data-t="${tag}"]`);
    await this.page.fill('#fbText', 'Fable harness test note (not real feedback)'); this.taps++;
    await this.tapSel('#fbCancel');
    return { note: 'feedback dialog on: ' + (lab || '(no problem label)') };
  }
  async slideFeedback() {
    await this.tapSel('#fbBtn'); await this.page.waitForTimeout(300);
    const lab = await this.page.locator('#fbOnLabel').textContent().catch(() => '');
    await this.tapSel('#fbCancel'); return { note: 'slide feedback on: ' + (lab || '(none)') };
  }
  /** Visual / concrete support card of the current problem, then its concrete or visual tool */
  async supportCard() {
    if (APLUS) {          // A+: the support card is the 🧩 Support tab
      await this.tapSel('#apTabs .ap-tab[data-id=support]');
      if (!(await this.page.locator('#apSupport .ap-sup').count())) return { skip: 'no support card for this problem (data not filled yet)' };
      return { note: 'Support tab opened' };
    }
    await this.guideOpen(true);
    const s = this.page.locator('#guideBody .gq.gpick details.gsupport > summary, #guideBody .gthis details.gsupport > summary').first();
    if (!(await s.count())) return { skip: 'no support card for this problem (data not filled yet)' };
    await s.scrollIntoViewIfNeeded(); this.taps++; await s.click();
    return { note: 'support card opened' };
  }
  async supportTool(role = 'concrete') {
    const b = this.page.locator(APLUS ? `#apSupport .gstool[data-role="${role}"] .gbb` : `#guideBody details.gsupport[open] .gstool[data-role="${role}"] .gbb`).first();
    if (!(await b.count())) return { skip: `no ${role} tool on the support card` };
    const k = await b.getAttribute('data-k'); const planned = await b.evaluate(e => e.classList.contains('planned'));
    await b.scrollIntoViewIfNeeded(); this.taps++; await b.click();
    if (planned) return { note: `${role} tool ${k} is planned (coming soon)` };
    return this.expectOpened(k);
  }

  /* ----- ink: pen, colours, highlighter, eraser, magic ink ----- */
  async penTool(t = 'pen') { await this.tapSel(`#bar [data-tool="${t}"]`); if (APLUS) await this.page.waitForTimeout(300); }   // A+: the pen colours pop up above the bar and the stage moves up (220 ms)
  /** pick a pen colour: the bar's swatch, or (when the bar hides its swatches on screens under 1500 px) the pen palette */
  async color(c) {
    const m = { black: '#111111', blue: '#1F5FA8', red: '#C0392B', green: '#2E7D32' }, col = m[c] || c;
    if (APLUS) { if (!(await this.page.locator(`#apPen [data-col="${col}"]`).isVisible())) await this.penTool('pen'); return this.tapSel(`#apPen [data-col="${col}"]`); }
    if (await this.page.locator(`#bar .sw[data-col="${col}"]`).isVisible()) return this.tapSel(`#bar .sw[data-col="${col}"]`);
    if (!(await this.page.locator(`#penpal .pc[data-c="${col}"]`).isVisible())) await this.penTool('pen');
    this.note('colour swatches are not on the bar at this width: used the pen palette');
    await this.tapSel(`#penpal .pc[data-c="${col}"]`);
  }
  async pointer() { await this.tapSel('#bar [data-tool="point"]'); }
  async undo() { await this.tapSel('#undo'); }
  async clearInk() { await this.tapSel('#clear'); }
  async magicInk() { if (!this.features.magicInk) return { skip: 'magic colour ink: not built yet (branch magicpen in progress)' };
    await this.tapSel('[data-tool="magic"], [data-tool="magicink"], [data-p="magic"], button[title*="agic"]'); }
  async magicAnswer() { if (!this.features.magicAnswer) return { skip: 'magic answer pen: not built yet (branch magicpen in progress)' };
    await this.tapSel('[data-tool="magicans"], [data-p="magicans"], button[title*="agic answer"]'); }
  /** low-level pointer path, as mouse / touch / pen. A synthetic PointerEvent stream for touch and pen (what a board sends).
      With pace > 0 the points come at handwriting speed (~16 ms apart), so a video shows the ink being written. */
  async pointerDrag(pts, type, count = true) {
    type = type || (this.input === 'touch' ? 'touch' : 'mouse'); if (count) this.taps++;
    const dt = this.pace ? Math.round(14 * this.pace) : 0;
    if (type === 'mouse') {
      await this.page.mouse.move(pts[0][0], pts[0][1]); await this.page.mouse.down();
      for (let i = 1; i < pts.length; i++) { await this.page.mouse.move(pts[i][0], pts[i][1], { steps: 4 }); if (dt) await this.page.waitForTimeout(dt); }
      await this.page.mouse.up(); return;
    }
    // touch and stylus go through the Chrome DevTools Protocol, so the page gets REAL pointer events (pointerType touch /
    // pen, with active pointers: setPointerCapture works), as a Promethean board sends them
    if (!this.cdp) this.cdp = await this.ctx.newCDPSession(this.page);
    const C = this.cdp, nap = () => dt ? this.page.waitForTimeout(dt) : null, sub = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
    if (type === 'touch') {
      const tp = ([x, y]) => ({ touchPoints: [{ x, y, radiusX: 4, radiusY: 4, force: 0.5, id: 1 }] });
      await C.send('Input.dispatchTouchEvent', Object.assign({ type: 'touchStart' }, tp(pts[0])));
      for (let i = 1; i < pts.length; i++) { for (let k = 1; k <= 3; k++) await C.send('Input.dispatchTouchEvent', Object.assign({ type: 'touchMove' }, tp(sub(pts[i - 1], pts[i], k / 3)))); const z = nap(); if (z) await z; }
      await C.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
      return;
    }
    const me = (t, [x, y], extra) => C.send('Input.dispatchMouseEvent', Object.assign({ type: t, x, y, pointerType: 'pen', button: 'left', buttons: t === 'mouseReleased' ? 0 : 1, clickCount: 1, force: 0.5 }, extra || {}));
    await me('mouseMoved', pts[0], { buttons: 0, button: 'none' }); await me('mousePressed', pts[0]);
    for (let i = 1; i < pts.length; i++) { for (let k = 1; k <= 3; k++) await me('mouseMoved', sub(pts[i - 1], pts[i], k / 3)); const z = nap(); if (z) await z; }
    await me('mouseReleased', pts[pts.length - 1]);
  }
  /** write on the current problem (slide, pop-up or sheet), as a teacher would: the text (digits, + − = ✓, default "✓")
      in a simple handwriting, at (fx, fy) of the problem box. Records a mark so later steps check that the ink stays
      anchored to that problem (same slide / page / pop-up, same place). */
  async write(opt = {}) {
    const box = await this.focusBox(); if (!box) throw new Error('no problem box to write in');
    const on = await this.page.evaluate(() => (document.querySelector('#bar [data-tool].on') || {}).dataset?.tool || 'point');
    if (on === 'point') await this.penTool('pen');
    let fx = opt.fx != null ? opt.fx : 0.7, fy = opt.fy != null ? opt.fy : 0.6; const text = String(opt.text || '✓');
    // a teacher writes where she can see the page: if a tool, the guide or a bar covers that spot, she moves to a free one
    const free = await this.page.evaluate(([b, fx, fy]) => {
      const cover = (x, y) => { const st = document.elementsFromPoint(x, y).filter(e => !e.matches('#ink, canvas.sink, #manip, .sfocus, #paper, html, body, #fableCur'));
        return !!(st[0] && st[0].closest('body > .panel, #guide, #dockStrip, #bar, #navbar, #penpal, .dk-dim, .navpop')); };
      const ok = (fx, fy) => fx >= 0 && fy >= 0 && fx <= 1 && fy <= 1 && ![[-0.12, 0], [0.12, 0], [0, -0.06], [0, 0.06]].some(([dx, dy]) => cover(b.x + b.w * (fx + dx), b.y + b.h * (fy + dy))) && !cover(b.x + b.w * fx, b.y + b.h * fy);
      if (ok(fx, fy)) return [fx, fy, false];
      for (const y of [0.6, 0.8, 0.4, 0.2, 0.9]) for (const x of [0.2, 0.35, 0.5, 0.65, 0.8]) if (ok(x, y)) return [x, y, true];
      return null;
    }, [box, fx, fy]);
    if (!free) { this.cur.checks.push({ id: 'room-to-write', ok: false, level: 'fail', msg: `nowhere to write on ${box.key}: tools / guide cover the whole problem` }); return { note: 'no free spot to write' }; }
    if (free[2]) this.note(`moved the pen to a free spot (${Math.round(free[0] * 100)}%,${Math.round(free[1] * 100)}%): the planned spot was under a tool or the guide`);
    fx = free[0]; fy = free[1];
    const h = Math.max(18, Math.min(56, box.h * 0.18)), w = h * 0.6, gap = h * 0.25;
    let x0 = box.x + box.w * fx - (text.length * (w + gap)) / 2; const y0 = box.y + box.h * fy - h / 2;
    x0 = Math.max(box.x + 4, Math.min(x0, box.x + box.w - text.length * (w + gap) - 4));
    const strokes = [];
    for (const ch of text) { (GLYPH[ch] || GLYPH['~']).forEach(st => strokes.push(st.map(([u, v]) => [x0 + u * w, y0 + v * h]))); x0 += w + gap; }
    for (let i = 0; i < strokes.length; i++) { await this.pointerDrag(strokes[i], opt.type, i === 0); if (this.pace) await this.page.waitForTimeout(60 * this.pace); }
    await this.page.waitForTimeout(150);
    const [x, y] = strokes[0][Math.min(1, strokes[0].length - 1)];
    const wv = await this.where();
    const mark = { at: [x, y], view: wv.mode, slide: wv.slide, pop: wv.pop, q: wv.sheetQ, boxKey: box.key, fx, fy, text, label: opt.label || '' };
    mark.page = await this.page.evaluate(([x, y]) => { const c = document.elementsFromPoint(x, y).find(e => e.matches && e.matches('canvas.sink')); return c ? +c.dataset.page : null; }, [x, y]);
    mark.logical = await this.page.evaluate(([x, y, page]) => { const cv = page == null ? document.getElementById('ink') : document.querySelector(`canvas.sink[data-page="${page}"]`); const r = cv.getBoundingClientRect(); return [(x - r.left) / r.width, (y - r.top) / r.height]; }, [x, y, mark.page]);
    mark.inked = await this.inkAt(mark);
    if (!mark.inked && !opt.expectNone) this.cur.checks.push({ id: 'ink-drawn', ok: false, level: 'fail', msg: `${opt.type || this.input} writing "${text}" left no ink at the pen position (${box.key})` });
    if (!opt.expectNone && mark.inked) this.marks.push(mark);
    return { note: `wrote "${text}" with ${opt.type || this.input} at ${Math.round(fx * 100)}%,${Math.round(fy * 100)}% of ${box.key}` };
  }
  async highlight(opt = {}) { await this.penTool('hl'); const r = await this.write(Object.assign({ fx: 0.5, fy: 0.3, label: 'highlight' }, opt)); return r; }
  async erase(opt = {}) {
    const m = this.marks[this.marks.length - 1]; if (!m) return { skip: 'nothing to erase' };
    await this.penTool('eraser');
    const [x, y] = m.at; await this.pointerDrag([[x - 50, y], [x + 50, y], [x - 50, y + 10], [x + 50, y + 10]], opt.type);
    this.marks = this.marks.filter(k => !(k.view === m.view && k.slide === m.slide && k.pop === m.pop && Math.abs(k.at[0] - x) < 110 && Math.abs(k.at[1] - y) < 70));
  }
  /** is there ink at the mark's logical place on the canvas it belongs to? */
  async inkAt(m) {
    return this.page.evaluate(m => {
      const cv = m.page == null ? document.getElementById('ink') : document.querySelector(`canvas.sink[data-page="${m.page}"]`);
      if (!cv) return false; const c = cv.getContext('2d'); const X = Math.round(m.logical[0] * cv.width), Y = Math.round(m.logical[1] * cv.height);
      const R = Math.max(6, Math.round(cv.width / 120));
      try { const d = c.getImageData(Math.max(0, X - R), Math.max(0, Y - R), 2 * R, 2 * R).data; for (let i = 3; i < d.length; i += 4) if (d[i] > 20) return true; } catch (e) { }
      return false;
    }, m);
  }
  /** the box of the problem in focus: You Do pop-up, picked problem, sheet focus, or the whole slide */
  async focusBox() {
    return this.page.evaluate(SEL => {
      const box = (el, key) => { if (!el) return null; const r = el.getBoundingClientRect(); return r.width ? { x: r.left, y: r.top, w: r.width, h: r.height, key } : null; };
      const N = window.AwsajPlayer.nav;
      if (!document.getElementById('ydpop').hidden) return box(document.querySelector('#ydpop .ypi'), 'popup');
      if (N.mode() === 'sheet') { const f = document.querySelector('.sfocus'); return box(f, 'sheet:' + (N.sheetQ() || {}).q) || box(document.querySelector('#sheet .spage'), 'sheet-page'); }
      const s = document.querySelector('#stage section.on'), ps = [...s.querySelectorAll(SEL)], k = ps.findIndex(e => e.classList.contains('picked'));
      if (k >= 0) return box(ps[k], 'slide' + N.cur() + ':p' + k);
      return box(s, 'slide' + N.cur());
    }, PROB_SEL);
  }

  /* ----- print, PDFs, extra practice ----- */
  // the Print screen (lessons/player/printscreen.js): 'lesson' = the whole student sheet, 'all' = with Extra Practice and Homework
  async printMenu(preset = 'lesson') {
    await this.tapSel('#navPrint');
    const on = () => this.page.evaluate(() => [...document.querySelectorAll('#navPrintBox .pz [data-pick].on')].map(b => b.dataset.pick));
    const want = preset === 'all' ? ['extra', 'hw'] : [];
    if (await this.page.locator('#navPrintBox .pz-a[aria-checked=true]').count() === 0) await this.tapSel('#navPrintBox [data-pick=sheet]');
    for (const k of ['slides', 'extra', 'ms', 'hw']) if ((await on()).includes(k) !== want.includes(k) && await this.page.locator(`#navPrintBox .t-${k}:not([disabled])`).count()) await this.tapSel(`#navPrintBox .t-${k}`);
    // time until the preview has its pages (what the teacher waits for)
    const t0 = Date.now(); let info = {};
    for (let i = 0; i < 120; i++) { info = await this.page.evaluate(() => { const f = document.querySelector('.pz-doc'), d = f && f.contentDocument, b = document.querySelector('.pz-print'); return b && !b.disabled && d ? { pages: d.querySelectorAll('.pzp').length, text: d.body.innerText.length } : {}; });
      if (info.pages > 0) break; await this.page.waitForTimeout(500); }
    info.readyMs = Date.now() - t0;
    if (info.readyMs > 5000) this.cur.checks.push({ id: 'print-slow', ok: false, level: 'warn', msg: `the Print screen took ${Math.round(info.readyMs / 1000)} s to show its pages` });
    try { const f = `${this.rec.journey}_${this.rec.pass}_${this.cfg.name}_print_${this.n}.jpg`.replace(/[^\w.-]/g, '_'); await this.page.screenshot({ path: path.join(this.run.out, 'shots', f), type: 'jpeg', quality: 60, timeout: 8000 }); this.cur.extraShot = 'shots/' + f; } catch (e) { }
    await this.page.keyboard.press('Escape');
    if (!info.pages) this.cur.checks.push({ id: 'print-doc', ok: false, level: 'fail', msg: 'the Print screen has no pages' });
    return { note: `print "${preset}": ${info.pages || 0} pages in the preview, ready after ${Math.round(info.readyMs / 100) / 10} s` };
  }
  /** the PDFs a teacher opens from the player (sheet.pdf, extra.pdf): they must exist; then come back to the lesson */
  async openPdf(which = 'sheet') {
    const url = which === 'extra' ? this.lesson.extra : this.lesson.sheet; if (!url) return { skip: 'no ' + which + ' PDF' };
    this.taps++;
    const href = new URL(url, this.page.url()).href;
    const r = await this.ctx.request.get(href).catch(() => null); const st = r ? r.status() : 0;
    // open it in a tab as the teacher does (headless Chrome downloads PDFs instead of showing them), then come back
    const pg = await this.ctx.newPage(); await pg.goto(href).catch(() => {}); await pg.waitForTimeout(300); await pg.close(); await this.page.bringToFront();
    if (st !== 200) this.cur.checks.push({ id: 'pdf', ok: false, level: 'fail', msg: `${which}.pdf HTTP ${st}` });
    return { note: `${which} PDF HTTP ${st}; back to the lesson tab` };
  }
  async extraPractice() { await this.tapSel('#xpBtn'); }

  /* ----- checks (after every step) ----- */
  async check(s, opt) {
    const add = (id, ok, msg, level = 'fail') => s.checks.push({ id, ok, level, msg });
    const v = await this.page.evaluate(([SEL, MIN]) => {
      const W = innerWidth, Hh = innerHeight, out = {};
      out.hscroll = document.scrollingElement.scrollWidth - W;
      const vis = el => { if (!el) return false; const cs = getComputedStyle(el), r = el.getBoundingClientRect(); return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 4 && r.height > 4 && r.right > 0 && r.bottom > 0 && r.left < W && r.top < Hh; };
      out.guides = ['#guide.open', '#dockStrip', '#notes'].filter(s => vis(document.querySelector(s))).map(s => s);
      out.aplus = document.documentElement.classList.contains('aplus');
      // the problem in focus
      const N = window.AwsajPlayer.nav, pop = !document.getElementById('ydpop').hidden;
      let el = null, key = '';
      if (pop) { el = document.querySelector('#ydpop .ypi'); key = 'You Do pop-up'; }
      else if (N.mode() === 'sheet') { el = document.querySelector('body.ap-v-pdf .apfocus') || document.querySelector('.sfocus'); key = 'sheet ' + ((N.sheetQ() || {}).q || ''); }
      else { const s = document.querySelector('#stage section.on'); el = s.querySelector('.picked') || s; key = el === s ? 'slide ' + (N.cur() + 1) : 'picked problem'; }
      out.focus = key;
      if (el) {
        const ap = document.documentElement.classList.contains('aplus');
        const r = el.getBoundingClientRect(), top = ap ? 64 : (window.AwsajNav && !document.body.classList.contains('dock-zoom') ? 52 : 0), bot = Hh - (ap ? 92 : 64);
        out.rect = [r.left, r.top, r.right, r.bottom].map(Math.round);
        out.inView = r.left >= -2 && r.top >= top - 2 && r.right <= W + 2 && r.bottom <= bot + 2;
        out.visFrac = Math.max(0, Math.min(r.right, W) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, bot) - Math.max(r.top, top)) / (r.width * r.height || 1);
        // covered? sample a 6 x 6 grid of points; what is on top (ink, pieces and the focus frame do not count)
        let cov = 0, n = 0, palN = 0; const by = {};
        for (let i = 1; i <= 6; i++) for (let j = 1; j <= 6; j++) {
          const x = r.left + r.width * i / 7, y = r.top + r.height * j / 7; if (x < 0 || y < 0 || x > W || y > Hh) continue; n++;
          const stack = document.elementsFromPoint(x, y).filter(e => !e.matches('#ink, canvas.sink, #manip, .sfocus, #paper, html, body'));
          const t = stack[0]; if (!t) continue;
          const over = t.closest('#fableCap, body > .panel:not(.ap-ovl), .ap-host > .panel, .ap-ui, #guide, #dockStrip, #bar, #navbar, .dk-dim, #penpal, #more.open, #dockMenu, .navpop, #fbm, #toast');
          if (over) { const k = over.id ? '#' + over.id : '.' + [...over.classList].join('.'); by[k] = (by[k] || 0) + 1; if (over.id === 'penpal') palN++; else cov++; }
        }
        out.covered = n ? cov / n : 0; out.coveredBy = by; out.palCovered = n ? palN / n : 0;
        // the slide itself is shrunk: scale of the stage and of the fit-zoom
        const st = document.getElementById('stage'); out.stageScale = +((st.style.transform.match(/scale\(([\d.]+)/) || [])[1] || 1);
        const fz = el.closest('section') && el.closest('section').querySelector(':scope > .fitz'); out.fitZoom = fz && fz.style.zoom ? +fz.style.zoom : 1;
      }
      // tool windows
      out.panels = [...document.querySelectorAll('' + (document.documentElement.classList.contains('aplus') ? '.panel' : 'body > .panel') + '')].filter(p => !p.closest('.appane:not(.on), #apdeck.collapsed')).map(p => {
        const r = p.getBoundingClientRect(), x = p.querySelector('.ph .x'), xr = x && x.getBoundingClientRect(), b2 = p.querySelector('.pb2');
        const hit = xr && document.elementFromPoint(xr.left + xr.width / 2, xr.top + xr.height / 2);
        const inner = b2 ? [b2, ...b2.querySelectorAll('*')].filter(e => { const cs = getComputedStyle(e); return /(auto|scroll)/.test(cs.overflowX) && e.scrollWidth > e.clientWidth + 2; }).length : 0;
        const cut = b2 ? [...b2.querySelectorAll('svg, canvas, .tw, .tool')].filter(e => { const q = e.getBoundingClientRect(), bb = b2.getBoundingClientRect(); return q.width > 20 && (q.right > bb.right + 4 || q.left < bb.left - 4); }).length : 0;
        return { id: p.id, tool: p.dataset.tool || '', docked: p.dataset.docked === '1', r: [r.left, r.top, r.right, r.bottom].map(Math.round),
          inView: r.left >= -2 && r.top >= -2 && r.right <= W + 2 && r.bottom <= Hh + 2, xOk: !!(hit && hit.closest('.x')),
          xSize: xr ? Math.round(Math.min(xr.width, xr.height)) : 0, innerH: inner, cut, vScroll: b2 ? b2.scrollHeight > b2.clientHeight + 4 : false };
      });
      // touch targets in the teacher's main controls
      const small = []; document.querySelectorAll('#bar button, #navbar button, .panel .ph button, .gbest-top .gbb, #ydhead button, .tws-all, .tws-chip, #guide .gh button, #aphdr > button, .ap-cl button, .ap-tab').forEach(b => {
        if (!vis(b)) return; const r = b.getBoundingClientRect(); if (Math.min(r.width, r.height) < MIN) small.push((b.id ? '#' + b.id : (b.className || b.tagName).toString().split(' ')[0]) + ':' + Math.round(r.width) + 'x' + Math.round(r.height)); });
      out.small = [...new Set(small)];
      out.dock = window.AwsajDock ? window.AwsajDock.state() : null;
      return out;
    }, [PROB_SEL, TARGET_MIN]);
    add('no-hscroll', v.hscroll <= 1, `page scrolls sideways by ${v.hscroll}px`);
    const wantGuide = this.state.guide;
    add('one-guide', v.guides.length <= 1 && (!wantGuide || v.guides.length === 1 || v.aplus), `guides visible: ${v.guides.join(', ') || 'none'}${wantGuide ? ' (one expected)' : ''}`);
    if (v.rect) {
      add('problem-visible', v.inView && v.visFrac > 0.97, `${v.focus} not fully on screen (${Math.round(v.visFrac * 100)}% visible, rect ${v.rect})`);
      add('problem-not-covered', v.covered <= 0.05, `${v.focus} ${Math.round(v.covered * 100)}% covered by ${JSON.stringify(v.coveredBy)}`);
      if (v.palCovered > 0.05) add('problem-under-pen-palette', false, `the pen palette covers ${Math.round(v.palCovered * 100)}% of ${v.focus}`, 'warn');
      const sc = v.stageScale * v.fitZoom;
      add('problem-readable', sc >= 0.5, `slide drawn at ${Math.round(sc * 100)}% (stage ${v.stageScale.toFixed(2)} x fit ${v.fitZoom})`, 'warn');
    }
    v.panels.forEach(p => {
      add('tool-in-view', p.inView, `${p.tool || p.id} window outside the screen ${p.r}`);
      add('tool-close-reachable', p.xOk, `${p.tool || p.id}: ✕ not reachable (covered or off screen)`);
      add('tool-no-inner-hscroll', !p.innerH && !p.cut, `${p.tool || p.id}: content wider than its window (${p.innerH} scrollers, ${p.cut} clipped)`);
      if (p.vScroll) add('tool-fits', false, `${p.tool || p.id}: must scroll inside the tool to see all of it`, 'warn');
      if (p.xSize && p.xSize < TARGET_MIN) add('tool-close-size', false, `${p.tool || p.id}: ✕ is ${p.xSize}px (< ${TARGET_MIN})`, 'warn');
    });
    if (v.small.length) add('touch-targets', false, `${v.small.length} controls under ${TARGET_MIN}px: ${v.small.slice(0, 12).join(' ')}`, 'warn');
    const P = s.perf || {};
    if (P.cls > 0.1) add('smooth-layout-shift', false, `layout shift ${P.cls} (${P.shifts} shifts) after this action`, 'warn');
    if (P.longMs > 300) add('smooth-long-tasks', false, `main thread blocked ${P.longMs} ms (${P.longN} long tasks)`, 'warn');
    if (s.readyMs > 1500) add('smooth-time-to-ready', false, `screen kept moving for ${s.readyMs} ms after the tap`, 'warn');
    add('no-console-errors', !this.errs.length, this.errs.slice(0, 3).join(' | '));
    // ink stays where it was written (on the same slide / page / problem) when that view is on screen again
    const w = await this.where();
    for (const m of this.marks) {
      const here = m.view === w.mode && (m.view === 'sheet' ? true : (m.slide === w.slide && m.pop === w.pop));
      if (!here) continue;
      if (m.view === 'sheet') { const vis = await this.page.evaluate(p => { const c = document.querySelector(`canvas.sink[data-page="${p}"]`); if (!c) return false; const r = c.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; }, m.page); if (!vis) continue; }
      const ok = await this.inkAt(m);
      add('ink-anchored', ok, `ink written at step ${m.label || ''} (${m.view} ${m.view === 'sheet' ? 'page ' + (m.page + 1) : 'slide ' + (m.slide + 1)}${m.pop ? ' pop-up' : ''}) is gone or moved`);
    }
    if (opt.expect) { try { const r = await opt.expect(this, v); if (r !== true) add('expect', false, String(r)); } catch (e) { add('expect', false, e.message); } }
    s.state = { dock: v.dock, focus: v.focus, panels: v.panels.map(p => p.tool + (p.docked ? '(docked)' : '')) };
  }
}

/* ---------------- free play: random realistic teacher actions, seeded ---------------- */
function rng(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
const FREE = [
  ['next slide', 6, t => t.next()], ['previous slide', 2, t => t.prev()], ['next problem ▼', 4, t => t.problemDown()],
  ['pick a problem on the slide', 3, t => t.pickProblem(Math.floor(t.r() * 4))],
  ['to the student sheet', 3, t => t.sheet()], ['back to the slides', 3, t => t.slides()],
  ['open best tool 1', 4, t => t.bestTool(1)], ['open best tool 2', 2, t => t.bestTool(2)], ['open a guide tool', 3, t => t.guideTool()],
  ['open a tool from the Tools menu', 2, t => t.menuTool(['numberline', 'hundred', 'pvchart', 'fractionbar', 'clock', 'money', 'bundles', 'barmodel', 'array', 'column'][Math.floor(t.r() * 10)])],
  ['pen, random colour, write on the problem', 6, async t => { await t.color(['black', 'blue', 'red', 'green'][Math.floor(t.r() * 4)]); return t.write({ fx: 0.3 + t.r() * 0.5, fy: 0.3 + t.r() * 0.5, type: ['mouse', 'touch', 'pen'][Math.floor(t.r() * 3)] }); }],
  ['highlight', 2, t => t.highlight()], ['undo', 2, t => t.undo()], ['eraser on the last mark', 1, t => t.erase()],
  ['magic colour ink', 1, t => t.magicInk()], ['pointer', 3, t => t.pointer()],
  ['drag a tool', 2, async t => (await t.panels()).length ? t.dragTool(null, Math.round((t.r() - 0.5) * 600), Math.round((t.r() - 0.5) * 300)) : { skip: 'no tool open' }],
  ['resize a tool', 1, async t => (await t.panels()).length ? t.resizeTool(null, 120, 80) : { skip: 'no tool open' }],
  ['dock / popup toggle', 2, async t => (await t.panels()).length ? t.dockToggle(null) : { skip: 'no tool open' }],
  ['A+ on a tool', 1, async t => (await t.panels()).length ? t.toolZoom(null, '+', 2) : { skip: 'no tool open' }],
  ['close a tool', 3, async t => (await t.panels()).length ? t.closeTool(null) : { skip: 'no tool open' }],
  ['guide side / top / bottom', 2, t => t.guidePos(['side', 'top', 'bottom'][Math.floor(t.r() * 3)])],
  ['support card + concrete tool', 2, async t => { const r = await t.supportCard(); if (r && r.skip) return r; return t.supportTool(t.r() < 0.5 ? 'concrete' : 'visual'); }],
  ['You Do pop-up', 1, async t => { const w = await t.where(); const s = t.lesson.slides[w.slide]; return s && s.ypop ? t.pickProblem(0) : { skip: 'not a You Do slide' }; }],
  ['feedback 💬 on the slide', 1, t => t.slideFeedback()],
];
async function freePlay(t, steps = 25, seed = 1) {
  t.r = rng(seed); const tot = FREE.reduce((a, f) => a + f[1], 0);
  for (let i = 0; i < steps; i++) {
    let x = t.r() * tot, f = FREE[0]; for (const g of FREE) { x -= g[1]; if (x <= 0) { f = g; break; } }
    await t.step(`free play #${i + 1} (seed ${seed}): ${f[0]}`, () => f[2](t), { action: f[0] });
  }
}

module.exports = { hasFfmpeg, GLYPH, serve, newRun, CONFIGS, Teacher, freePlay, rng, PROB_SEL, REPO };
