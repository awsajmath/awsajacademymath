// Intervention tracker MOCKUPS (Tim, 4 Dec): nothing here is built. Injected into the live home page with Playwright,
// 1366 x 768 at deviceScaleFactor 2. Serve the repo root (python3 -m http.server 8977), then: node build.js 8977
// Numbers follow lessons/intervention/intervention_units.json where it has them (G3 Place Value W11 to W14, 6 days;
// 2 days per step); the G4 plans and dates are examples of the rules, marked "example" on the images.
const { chromium } = require('playwright');
const path = require('path');
const PORT = process.argv[2] || '8977', BASE = `http://localhost:${PORT}/`, OUT = __dirname;

const CSS = `
.it{--iv:#6B4FBB;--ivbg:#F1ECFB;--ink:#1A1614;--ok:#2E7D32;--warn:#B0500A;font-family:inherit;color:var(--ink)}
.it *{box-sizing:border-box}
.it .k{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#4A3F35;margin:0 0 6px}
.it-card{border:2px solid var(--iv);border-radius:18px;background:#fff;padding:14px 20px 16px;display:grid;gap:12px}
.it-top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.it-top h3{margin:0;font-size:24px}
.it-pill{font-size:15px;font-weight:700;border-radius:999px;padding:4px 12px;background:var(--ivbg);color:#3D2A7A;border:1px solid #CBBDF0}
.it-pill.y{background:#F6C96A;border-color:#E0B04F;color:#1A1614}
.it-pill.ok{background:#E3F1E4;border-color:#9CCB9F;color:#1D5A21}
.it-pill.warn{background:#FFF1E4;border-color:#E9B184;color:#6B3207}
.it-ladder{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:15px}
.it-ladder span{padding:4px 12px;border-radius:10px;border:1px solid #D9D0C2;background:#fff;color:#4A3F35}
.it-ladder span.done{background:#EFEAE0;color:#4A3F35;text-decoration:line-through}
.it-ladder span.on{border:2px solid var(--iv);background:var(--ivbg);color:#2B1C5E;font-weight:800}
.it-ladder span.gl{border:2px solid var(--ink);font-weight:800;color:var(--ink)}
.it-ladder i{font-style:normal;color:#8A8174}
.it-bar{display:grid;gap:3px}
.it-cells{display:grid;gap:4px}
.it-cell{height:46px;border-radius:8px;display:grid;place-items:center;font-size:13px;font-weight:700;text-align:center;line-height:1.1;padding:2px}
.it-cell.l1{background:#D9CCF4;color:#2B1C5E}.it-cell.l2{background:#B9A5EA;color:#21154A}.it-cell.l3{background:#9A83E0;color:#fff}
.it-cell.done{opacity:.55}
.it-cell.now{outline:3px solid #F6C96A;outline-offset:1px}
.it-cell.as{background:#B3261E;color:#fff}
.it-cell.rj{background:#1A1614;color:#fff}
.it-cell.over{background:repeating-linear-gradient(45deg,#FFE3CC,#FFE3CC 6px,#FFF4EA 6px,#FFF4EA 12px);color:#6B3207;border:2px dashed var(--warn)}
.it-cell.carry{background:#fff;border:2px dashed var(--iv);color:#3D2A7A}
.it-days{display:grid;gap:4px;font-size:12px;color:#4A3F35;text-align:center}
.it-end{position:relative}
.it-facts{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.it-fact{border:1px solid #E5DED2;border-radius:12px;padding:8px 12px;background:#FBF8F3}
.it-fact small{display:block;font-size:13px;color:#4A3F35;font-weight:700}
.it-fact b{font-size:17px}
.it-fact span{display:block;font-size:14px;color:#4A3F35}
.it-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.it-btn{display:inline-flex;align-items:center;gap:6px;min-height:46px;padding:0 14px;border-radius:12px;border:1px solid #CFC6B8;background:#fff;color:var(--ink);font:inherit;font-size:15px;font-weight:700}
.it-btn.pri{background:var(--ink);color:#fff;border-color:var(--ink)}
.it-note{border-radius:12px;padding:10px 14px;font-size:15.5px}
.it-note.warn{background:#FFF1E4;border:2px solid #E9B184;color:#5A2A05}
.it-note.ok{background:#E9F5EA;border:2px solid #9CCB9F;color:#1D4A20}
.it-note b{font-weight:800}
.it-opts{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.it-opt{border:1px solid #D9D0C2;border-radius:12px;padding:8px 10px;background:#fff;display:grid;gap:4px;align-content:start}
.it-opt b{font-size:15px}
.it-opt span{font-size:13.5px;color:#4A3F35}
.it-opt em{font-style:normal;font-size:13.5px;font-weight:800;color:#1D5A21}
.it-opt em.no{color:#6B3207}
.it-tag{position:absolute;top:-13px;right:14px;font-size:12px;font-weight:800;background:#1A1614;color:#fff;border-radius:6px;padding:2px 8px;letter-spacing:.04em;z-index:5}
.it-strip{border:2px solid var(--iv);border-radius:14px;background:#fff;padding:8px 14px;display:grid;gap:6px;position:relative}
.it-strip .s1{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:15.5px}
.it-strip .s1 b{font-size:16.5px}
.it-thin{display:grid;gap:2px;height:14px}
.it-thin i{border-radius:3px;display:block}
.it-lane{border:2px solid var(--iv);border-radius:12px;background:var(--ivbg);padding:8px 12px;display:grid;gap:6px;font-size:15px}
.it-lane .h{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.it-sw{display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:600}
.it-sw i{width:46px;height:28px;border-radius:14px;background:#8A8174;position:relative;display:inline-block}
.it-sw i:after{content:"";position:absolute;top:3px;left:3px;width:22px;height:22px;border-radius:11px;background:#fff}
.it-sw.on i{background:#2E7D52}.it-sw.on i:after{left:21px}
.it-sel{min-height:44px;border-radius:10px;border:1px solid #CFC6B8;padding:0 10px;font:inherit;font-size:15px;background:#fff;display:inline-flex;align-items:center;gap:8px}
.it-mc{display:grid;grid-template-columns:1.25fr 1fr 1.1fr;gap:6px 10px;align-items:center}
.it-mc .hd{font-size:13px;font-weight:700;color:#4A3F35}
.it-arow td{padding:0}
`;

const days = (labels) => `<div class="it-days" style="grid-template-columns:repeat(${labels.length},1fr)">${labels.map(x => `<span>${x}</span>`).join('')}</div>`;
const cells = (list) => `<div class="it-cells" style="grid-template-columns:repeat(${list.length},1fr)">${list.map(([c, t]) => `<div class="it-cell ${c}">${t}</div>`).join('')}</div>`;

// ---------- A: a card on Today (G3, Counting and Place Value > Grade 2 Intervention), real unit numbers
const A = `
<section class="it it-card" id="itA" style="position:relative;margin:0 0 4px">
  <span class="it-tag">MOCKUP A · card on Today</span>
  <div class="it-top"><p class="k" style="margin:0">Intervention group · Counting and Place Value</p></div>
  <div class="it-top"><h3>Grade 2 Intervention · day 4 of 6</h3><span class="it-pill y">Lesson 2 of 3, day 2</span><span class="it-pill ok">On track</span></div>
  <div class="it-ladder"><span>Grade 1 Intervention</span><i>›</i><span class="on">Grade 2 Intervention</span><i>›</i><span>Grade 3 Intervention</span><i>›</i><span class="gl">Grade 3 (grade level)</span></div>
  <div class="it-bar">
    ${cells([['l2 done', 'Represent numbers to 100'], ['l2 done', 'day 2'], ['l2 done', 'Partition numbers to 100'], ['l2 now', 'day 2 (today)'], ['l2', 'Compare numbers to 1,000'], ['as', 'Grade 2 Intervention assessment'], ['rj', 'Rejoin grade level']])}
    ${days(['Tue 8', 'Wed 9', 'Thu 10', 'Sun 13', 'Mon 14', 'Tue 15 Dec', 'Wed 16 Dec'])}
  </div>
  <div class="it-facts">
    <div class="it-fact"><small>Ends with the grade level unit</small><b>Tue 15 Dec</b><span>Unit: Place Value ends (post-assessment)</span></div>
    <div class="it-fact"><small>Intervention assessment</small><b>Tue 15 Dec</b><span>Grade 2 Intervention assessment · Print · Key</span></div>
    <div class="it-fact"><small>Rejoin grade level</small><b>Wed 16 Dec</b><span>Unit: Multiplication and Division B, with the rest of the class</span></div>
  </div>
  <div><p class="k">After the assessment</p>
    <div class="it-row"><span class="it-btn pri">Ready: rejoin grade level</span><span class="it-btn">Move up: Grade 3 Intervention in the next Counting and Place Value unit</span><span class="it-btn">Hold at Grade 2 Intervention</span></div></div>
</section>`;
const A_WEEK = `
<li class="hm-arow" style="background:#F1ECFB;border-radius:10px;padding:8px 10px"><b class="hm-aday">Tue</b><span class="hm-aname"><small>Intervention · Grade 2 Intervention assessment (new)</small><span>Counting and Place Value, before the group rejoins grade level</span></span><span class="hm-alinks"><a>Print</a><a>Key</a></span></li>`;

// A, behind: what to combine or drop so the assessment still lands
const A_BEHIND = `
<section class="it it-card" id="itA2" style="position:relative">
  <span class="it-tag">MOCKUP A · behind</span>
  <div class="it-top"><h3>Grade 2 Intervention · day 3 of 6</h3><span class="it-pill warn">1 lesson day behind</span></div>
  <div class="it-note warn"><b>To give the assessment on Tue 15 Dec:</b> teach "Partition numbers to 100" in one day today, and "Compare numbers to 1,000" in one day on Mon 14 Dec. Core lessons stay; the optional "Order numbers to 1,000" is left out.</div>
  <div class="it-bar">${cells([['l2 done', 'Represent numbers to 100'], ['l2 done', 'day 2'], ['l2 now', 'Partition numbers to 100 (one day, today)'], ['l2', 'Compare numbers to 1,000 (one day)'], ['as', 'Grade 2 Intervention assessment'], ['rj', 'Rejoin grade level']])}${days(['Wed 9', 'Thu 10', 'Sun 13', 'Mon 14', 'Tue 15 Dec', 'Wed 16 Dec'])}</div>
</section>`;

// ---------- B: a slim strip under the Today heading; the same G4 group with prerequisites on (runs over) and off (fits)
const STRIP = (on) => `
<div class="it it-strip" style="margin:0 0 8px">
  ${on ? '<span class="it-tag">MOCKUP B · slim strip (example dates)</span>' : ''}
  <div class="s1"><b>Intervention group</b> · Counting and Place Value · start: <span class="it-pill">Grade 1 Intervention</span>
    <span class="it-sw ${on ? 'on' : ''}"><i></i>Include prerequisite lessons</span>
    <span>· ${on ? '16 lessons' : '12 lessons'} · Standard</span>
    ${on ? '<span class="it-pill warn">3 lessons past the end of Place Value</span>' : '<span class="it-pill ok">Fits: assessment Wed 13 Jan, rejoin Thu 14 Jan</span>'}</div>
  <div class="it-thin" style="grid-template-columns:${on ? '4fr 1fr 8fr 1fr 3fr' : '4fr 1fr 6fr 1fr 1fr 3fr'}">
    ${on ? '<i style="background:#D9CCF4"></i><i style="background:#B3261E"></i><i style="background:#B9A5EA"></i><i style="background:#B3261E"></i><i style="background:repeating-linear-gradient(45deg,#FFE3CC,#FFE3CC 4px,#F5C9A3 4px,#F5C9A3 8px)"></i>'
      : '<i style="background:#D9CCF4"></i><i style="background:#B3261E"></i><i style="background:#B9A5EA"></i><i style="background:#B3261E"></i><i style="background:#1A1614"></i><i style="background:transparent"></i>'}
  </div>
  <div class="s1" style="font-size:14px;color:#4A3F35">Grade 1 Intervention (4) · assessment · Grade 2 Intervention (${on ? '8' : '6'}) · assessment · ${on ? '<b style="color:#6B3207">3 lessons past Thu 14 Jan</b>' : 'rejoin grade level'} · grade level unit ends Thu 14 Jan</div>
  ${on ? `<div class="it-opts">
    <div class="it-opt"><b>Skip the prerequisite lessons</b><span>12 lessons. Assessment Wed 13 Jan, rejoin Thu 14 Jan.</span><em>Fits</em></div>
    <div class="it-opt"><b>Start a level higher</b><span>Grade 2 Intervention only: 9 lessons. Assessment Sun 10 Jan.</span><em>Fits, 3 days spare</em></div>
    <div class="it-opt"><b>Carry the rest into the next unit</b><span>3 lessons move to Addition and Subtraction (Week 20).</span><em class="no">Rejoins one unit later</em></div>
    <div class="it-opt"><b>Switch to Priority pacing</b><span>13 lessons. Assessment Thu 14 Jan, rejoin Sun 17 Jan.</span><em>Fits, no spare day</em></div></div>` : ''}
</div>`;

// ---------- C: a section in the week view: the group's lane in the lesson list, levels flowing through one 7-day unit
const C = `
<section class="it it-lane" id="itC" style="position:relative;margin:0 0 10px">
  <span class="it-tag">MOCKUP C · in the week view (example)</span>
  <div class="h"><b style="font-size:17px">Intervention group · Counting and Place Value</b><span class="it-pill">starts at Grade 1 Intervention</span><span class="it-sw"><i></i>Include prerequisite lessons</span><span>· this unit: 7 days</span></div>
  <div class="it-ladder"><span class="on">Grade 1 Intervention · 2 lessons</span><i>›</i><span>Grade 2 Intervention · 8 lessons</span><i>›</i><span>Grade 3 Intervention</span><i>›</i><span class="gl">Grade 4 (grade level)</span></div>
  <div class="it-bar">${cells([['l1', 'G1 lesson 1'], ['l1', 'G1 lesson 2'], ['as', 'Grade 1 Intervention assessment'], ['l2', 'G2 lesson 1'], ['l2', 'G2 lesson 2'], ['l2', 'G2 lesson 3'], ['l2', 'G2 lesson 4'], ['carry', 'G2 lessons 5 to 8 continue next unit']])}
    ${days(['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Sun', 'Mon', 'next Counting and Place Value unit'])}</div>
  <div class="it-row" style="font-size:15px"><span><b>Grade 1 (2)</b> | assessment | <b>Grade 2 (4 of 8)</b> → continues in the next Counting and Place Value unit (Week 20)</span></div>
  <div class="it-row"><span class="it-btn pri">Move up now</span><span class="it-btn">Hold at Grade 1 Intervention</span><span style="font-size:14px;color:#4A3F35">The plan and dates work out again from here.</span></div>
  <div class="it-note ok"><b>Another G4 group, starting at Grade 3 Intervention, prerequisite lessons off:</b> 5 lessons, assessment Thu, rejoins grade level next Sun with Unit: Addition and Subtraction. Fits.</div>
</section>`;

// ---------- My class: who I teach; per strand: start level (from the pre-assessment) and prerequisite lessons
const MYCLASS = `
<section class="hm-sec it" id="itMC" style="position:relative">
  <span class="it-tag" style="top:2px">MOCKUP · My class</span>
  <h3>I teach</h3>
  <div class="hm-seg"><button aria-pressed="false"><b>Grade level</b><small>the whole class on grade level</small></button><button aria-pressed="true"><b>Grade level with an intervention group</b><small>the tracker shows</small></button><button aria-pressed="false"><b>Intervention only</b><small>an intervention class</small></button></div>
  <h3 style="margin-top:14px">Intervention group: where it starts</h3>
  <p class="hm-sub">Set the start level for each strand from the pre-assessment.</p>
  <div class="it-mc"><span class="hd">Strand</span><span class="hd">Start level</span><span class="hd">Prerequisite lessons</span>
    <b>Counting and Place Value</b><span class="it-sel">Grade 1 Intervention ▾</span><span class="it-sw on"><i></i>Include</span>
    <b>Addition and Subtraction</b><span class="it-sel">Grade 2 Intervention ▾</span><span class="it-sw"><i></i>Include</span>
    <b>Multiplication, Division</b><span class="it-sel">Grade 3 Intervention ▾</span><span class="it-sw"><i></i>Include</span>
    <b>Fractions</b><span class="it-sel">Grade level ▾</span><span style="font-size:14px;color:#4A3F35">not in the group</span></div>
</section>`;

(async () => {
  const b = await chromium.launch();
  const shot = async (cls, when, fn, name) => {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
    await ctx.addInitScript(c => { try { if (!sessionStorage.getItem('it')) { localStorage.clear(); localStorage.setItem('awsaj_class', JSON.stringify(c)); sessionStorage.setItem('it', '1'); } } catch (e) { } }, cls);
    const p = await ctx.newPage(); await p.clock.setFixedTime(new Date(when));
    await p.goto(BASE + 'index.html'); await p.waitForSelector('#maToday [data-today=grade]', { timeout: 20000 }); await p.waitForTimeout(1200);
    await p.addStyleTag({ content: CSS });
    await fn(p); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(OUT, name) }); console.log('saved', name);
    await ctx.close();
  };
  const G3 = { grade: 'G3', pace: 'Standard', iv: { strand: '', rung: '', pace: 'Standard', start: '' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true }, groups: ['tier23'] };
  const G4 = Object.assign({}, G3, { grade: 'G4' });
  const top = (p, sel, off) => p.evaluate(([s, o]) => scrollTo(0, document.querySelector(s).getBoundingClientRect().top + scrollY - o), [sel, off]);
  // A: card on Today, then the This week list with the intervention assessment
  await shot(G3, '2026-12-13T08:00:00', async p => {
    await p.evaluate(html => { const g = document.querySelector('#maToday [data-today=grade]'); g.insertAdjacentHTML('beforebegin', html); }, A);
    await top(p, '#itA', 170);
  }, 'A-card-on-today.png');
  await shot(G3, '2026-12-13T08:00:00', async p => {
    await p.evaluate(([html, row]) => { const g = document.querySelector('#maToday [data-today=grade]'); g.insertAdjacentHTML('beforebegin', html);
      const ul = document.querySelector('#maWeekAssess ul') || (() => { const u = document.createElement('ul'); document.querySelector('#maWeekAssess').appendChild(u); return u; })(); ul.insertAdjacentHTML('beforeend', row);
      const n = document.querySelector('#maWeekAssess [data-assess-none]'); if (n) n.remove(); }, [A_BEHIND, A_WEEK]);
    await top(p, '#itA2', 170);
  }, 'A-behind.png');
  await shot(G3, '2026-12-13T08:00:00', async p => {
    await p.evaluate(row => { const ul = document.querySelector('#maWeekAssess ul') || (() => { const u = document.createElement('ul'); document.querySelector('#maWeekAssess').appendChild(u); return u; })(); ul.insertAdjacentHTML('beforeend', row);
      const n = document.querySelector('#maWeekAssess [data-assess-none]'); if (n) n.remove();
      document.querySelector('#maWeekAssess').insertAdjacentHTML('afterbegin', '<span class="it-tag" style="position:relative;top:0;right:0;float:right">MOCKUP A · This week list</span>'); }, A_WEEK);
    await top(p, '#maWeekAssess', 300);
  }, 'A-this-week-list.png');
  // B: slim strip under the Today heading, prerequisites on (runs over) and off (fits)
  await shot(G4, '2026-12-13T08:00:00', async p => {
    await p.evaluate(([on, off]) => { const hd = document.querySelector('#maToday .hm-head'); hd.insertAdjacentHTML('afterend', on + off); }, [STRIP(true), STRIP(false)]);
    await top(p, '#maToday', 110);
  }, 'B-strip-prerequisites-on-off.png');
  // C: in the week view (the grade lesson list), the group's lane above this week's lessons
  await shot(G4, '2026-12-13T08:00:00', async p => {
    await p.click('#maTiles [data-tile=G4]'); await p.waitForSelector('#maLessonList .ll-wk'); await p.waitForTimeout(800);
    await p.addStyleTag({ content: CSS });
    await p.evaluate(html => { const w = document.querySelector('#maLessonList .ll-wk.now .ll-items') || document.querySelector('#maLessonList .ll-wk .ll-items'); w.insertAdjacentHTML('afterbegin', html); }, C);
    await top(p, '#itC', 150);
  }, 'C-week-view-levels.png');
  // My class settings
  await shot(G3, '2026-12-13T08:00:00', async p => {
    await p.click('#maToday [data-act=setup]'); await p.waitForSelector('#maSetup');
    await p.addStyleTag({ content: CSS });
    await p.evaluate(html => { const s = [...document.querySelectorAll('#maSetup .hm-sec')][2]; s.insertAdjacentHTML('beforebegin', html); s.style.display = 'none'; document.querySelector('#itMC').scrollIntoView({ block: 'start' }); }, MYCLASS);
  }, 'D-my-class-settings.png');
  await b.close();
})();
