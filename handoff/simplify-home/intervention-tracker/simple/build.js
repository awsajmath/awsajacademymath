// Intervention tracker, SIMPLE versions of B (Tim, 4 Dec, SPED_ELL_DECISIONS "Intervention tracker look"): one plain line;
// the levels and choices only behind a tap, and only when the group is behind. Plus the lesson's paperclip on Today.
// MOCKUPS ONLY. Serve the repo root (python3 -m http.server 8977), then: node build.js 8977
const { chromium } = require('playwright');
const path = require('path');
const PORT = process.argv[2] || '8977', BASE = `http://localhost:${PORT}/`, OUT = __dirname;

const CSS = `
.sb{font-family:inherit;color:#1A1614}
.sb-tag{display:inline-block;font-size:12px;font-weight:800;background:#1A1614;color:#fff;border-radius:6px;padding:2px 8px;letter-spacing:.04em;margin:0 0 6px}
.sb1{display:flex;align-items:center;gap:12px;border:2px solid #6B4FBB;border-left-width:8px;border-radius:12px;background:#fff;padding:10px 16px;font-size:19px}
.sb1 b{font-weight:800}
.sb1 .more{margin-left:auto;font-size:16px;font-weight:700;text-decoration:underline;text-underline-offset:3px}
.sb2{display:grid;gap:6px;border:2px solid #6B4FBB;border-radius:12px;background:#fff;padding:10px 16px}
.sb2 .t{font-size:19px}
.sb2 .dots{display:flex;gap:6px;align-items:center}
.sb2 .dots i{width:26px;height:10px;border-radius:5px;background:#E3DBF5;display:block}
.sb2 .dots i.d{background:#6B4FBB}
.sb2 .dots i.c{background:#6B4FBB;outline:3px solid #F6C96A;outline-offset:1px}
.sb2 .dots i.a{background:#B3261E;width:34px}
.sb2 .dots span{font-size:14px;color:#4A3F35;margin-left:6px}
.sb3{font-size:19px;padding:6px 0 6px 14px;border-left:6px solid #6B4FBB}
.sb3.behind{border-left-color:#B0500A}
.sb3 button{font:inherit;font-size:17px;font-weight:700;margin-left:10px;min-height:44px;padding:0 14px;border-radius:999px;border:2px solid #B0500A;background:#FFF1E4;color:#6B3207}
.sb-open{margin:8px 0 0 20px;border:1px solid #D9D0C2;border-radius:12px;background:#FBF8F3;padding:10px 14px;display:grid;gap:8px;font-size:16.5px;max-width:900px}
.sb-open p{margin:0}
.sb-open .btns{display:flex;gap:8px;flex-wrap:wrap}
.sb-open .btns span{display:inline-flex;align-items:center;min-height:46px;padding:0 14px;border-radius:12px;border:1px solid #CFC6B8;background:#fff;font-weight:700;font-size:15.5px}
.sb-open .btns span.pri{background:#1A1614;color:#fff;border-color:#1A1614}
.sb-open small{color:#4A3F35;font-size:14.5px}
.clip{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 12px;border-radius:10px;border:2px solid #E35D5D;background:#fff;color:#B3261E;font-size:16px;font-weight:800;margin-left:10px;vertical-align:middle;position:relative}
.clip-pop{position:absolute;top:46px;left:0;z-index:50;width:430px;background:#fff;border:1px solid #D9D0C2;border-radius:14px;box-shadow:0 14px 40px rgba(20,16,12,.22);padding:10px 14px;display:grid;gap:6px;font-size:15px;color:#1A1614;font-weight:400;text-align:left}
.clip-pop b{font-size:14px;color:#4A3F35;letter-spacing:.06em;text-transform:uppercase}
.clip-pop span{display:flex;gap:8px;align-items:center}
.clip-pop i{font-style:normal;font-size:12px;font-weight:800;border-radius:5px;padding:1px 6px;color:#fff}
`;
const LINE = 'Grade 2 Intervention: <b>day 4 of 6</b>. Assessment <b>Tue 15 Dec</b>. Back with the class <b>Wed 16 Dec</b>.';
const V1 = `<div class="sb" id="sbV" style="margin:0 0 10px"><span class="sb-tag">SIMPLE B1 · one line in a box</span>
  <div class="sb1"><span>Intervention group · ${LINE}</span></div></div>`;
const V2 = `<div class="sb" id="sbV" style="margin:0 0 10px"><span class="sb-tag">SIMPLE B2 · one line and 6 dots</span>
  <div class="sb2"><div class="t">Intervention group · ${LINE}</div>
  <div class="dots"><i class="d"></i><i class="d"></i><i class="d"></i><i class="c"></i><i></i><i class="a"></i><span>3 days done · today is day 4 · the assessment is day 6</span></div></div></div>`;
const V3 = (open) => `<div class="sb" id="sbV" style="margin:0 0 10px"><span class="sb-tag">SIMPLE B3 · plain line, no box${open ? ' · behind, tapped' : ' · behind'}</span>
  <div class="sb3 behind">Intervention group · Grade 2 Intervention: <b>day 3 of 6</b>. Assessment <b>Tue 15 Dec</b>. Back with the class <b>Wed 16 Dec</b>.<button>1 day behind ${open ? '▾' : '›'}</button></div>
  ${open ? `<div class="sb-open">
    <p><b>To keep the assessment on Tue 15 Dec:</b> teach "Partition numbers to 100" in one day today, and "Compare numbers to 1,000" in one day tomorrow.</p>
    <div class="btns"><span class="pri">Do that</span><span>Move the assessment to the next unit</span><span>Switch to Priority pacing</span></div>
    <small>Levels: Grade 1 Intervention › <b>Grade 2 Intervention</b> › Grade 3 Intervention › back with the class</small></div>` : ''}</div>`;
const V3_ONTRACK = `<div class="sb" style="margin:0 0 10px"><span class="sb-tag">SIMPLE B3 · on track (nothing to tap)</span>
  <div class="sb3">Intervention group · ${LINE}</div></div>`;
// the lesson's paperclip on Today (the same files as the pacing guide's clip: White Rose papers, Twinkl, IXL, MW4K)
const CLIP = (open) => `<span class="clip" id="sbClip">📎 13${open ? `<span class="clip-pop"><b>This lesson's 13 files</b>
  <span><i style="background:#F26A1B">WRM</i>White Rose lesson, worksheet and answers</span>
  <span><i style="background:#1F6FB2">Twinkl</i>Rounding to 10, 100 and 1,000 activity sheets</span>
  <span><i style="background:#2E7D32">IXL</i>Round whole numbers</span>
  <span><i style="background:#7D3C98">MW4K</i>Rounding on a number line</span>
  <span><i style="background:#4D5B6B">Before</i>Prerequisite: Partition numbers to 1,000</span></span>` : ''}</span>`;

(async () => {
  const b = await chromium.launch();
  const G3 = { grade: 'G3', pace: 'Standard', iv: { strand: '', rung: '', pace: 'Standard', start: '' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true }, groups: [] };
  const shot = async (name, html, clipOpen) => {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
    await ctx.addInitScript(c => { try { if (!sessionStorage.getItem('sb')) { localStorage.clear(); localStorage.setItem('awsaj_class', JSON.stringify(c)); sessionStorage.setItem('sb', '1'); } } catch (e) { } }, G3);
    const p = await ctx.newPage(); await p.clock.setFixedTime(new Date('2026-12-13T08:00:00'));
    await p.goto(BASE + 'index.html'); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]', { timeout: 20000 }); await p.waitForTimeout(1200);
    await p.addStyleTag({ content: CSS });
    await p.evaluate(([h, clip]) => {
      document.querySelector('#maToday .hm-head').insertAdjacentHTML('afterend', h);
      document.querySelector('#maToday [data-today=grade] [data-today-title]').insertAdjacentHTML('beforeend', clip);
    }, [html, CLIP(clipOpen)]);
    await p.evaluate(() => scrollTo(0, document.querySelector('#maToday').getBoundingClientRect().top + scrollY - 100));
    await p.waitForTimeout(300); await p.screenshot({ path: path.join(OUT, name) }); console.log('saved', name); await ctx.close();
  };
  await shot('B1-one-line-box.png', V1, true);
  await shot('B2-line-and-dots.png', V2, false);
  await shot('B3-plain-line-on-track.png', V3_ONTRACK, false);
  await shot('B3-plain-line-behind-tapped.png', V3(true), false);
  await b.close();
})();
