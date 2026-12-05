// Stations MOCKUPS (Tim, 4 Dec, "Station rotation"): three ways to show a lesson's stations, for Tim to pick.
// Injected into the live site (top bar kept), 1366 x 768 at deviceScaleFactor 2. Real data from
// g2-add-two-numbers-across-a-10 (its guide), the lesson taught before it on Standard pacing (g2-subtract-two-numbers-no-exchange,
// its SAY lines), its warm-up paper, older lessons from the pacing and the G2 fluency ladder.
// Serve the repo root (python3 -m http.server 8977), then: node build.js 8977 <out dir>
const { chromium } = require('playwright');
const path = require('path');
const PORT = process.argv[2] || '8977', OUT = process.argv[3] || __dirname;

const D = {
  lesson: { title: 'Add two numbers (across a 10)', code: '2.NBT.B.7', week: 'W06',
    say: ['In this lesson we will add two numbers in columns.', 'When the ones make 10 or more, we exchange 10 ones for 1 ten.', '10 ones is the same as 1 ten, so I exchange.', 'Ones: 8 + 4 = 12. Ring 10 ones. Exchange them for 1 ten.'],
    routine: [['Start', 'Warm-up on the board, 4 minutes'], ['Learn', 'I Do with base 10: exchange 10 ones for 1 ten'], ['Together', 'We Do: partner A says "exchange" or "no exchange"'], ['Alone', 'You Do: check each first ★ problem in 2 minutes'], ['Check', 'Exit ticket: 136 + 457, 28 + 43'], ['Done', 'Collect the exit tickets: they sort tomorrow\'s groups']],
    mats: [['Slides', 'pri'], ['Sheet', ''], ['Print', ''], ['Exit ticket', '']] },
  small: { title: 'Subtract two numbers (no exchange)', code: '2.NBT.B.7', week: 'W06', who: 'Instructional assistant', note: 'Taught yesterday by the teacher. Practice only, nothing new.',
    say: ['Ones first, then tens, then hundreds.', 'Enough ones to take away? Yes. No exchange.', '8 ones minus 5 ones is equal to 3 ones.', 'We take away from 438 only.'],
    routine: [['Start', 'Sit at the table. Whiteboards and pens out.'], ['Model', 'Do one problem with the slides. Read the SAY lines.'], ['Together', '3 problems: each child says the stem, then writes.'], ['Alone', '2 problems each. Watch the ones column first.'], ['Stuck', 'Cover all but the ones column. "Ones first."'], ['Done', 'Tick the group sheet: got it / not yet.']],
    mats: [['Group page', 'pri'], ['Slides', ''], ['Print', '']] },
  ind: { title: 'Independent practice', who: 'On their own',
    work: [['Warm-up card', 'Core or Support: bonds through 10, add 10s', 'warm'], ['Review', 'Subtract 10s across a 100 (W05) · Make connections (W06)', 'rev'], ['Fluency ladder', 'Level 3: bonds to 100, the 2 times table, 1 minute', 'flu']],
    say: ['Get your folder. Do the cards in order.', 'Check each card with the answer card.', 'Stuck? Put a dot on it and go on.', 'When the timer rings, put it back in the folder.'],
    routine: [['📁', 'Get your folder'], ['✏️', 'Warm-up card'], ['✅', 'Check with the answer card'], ['⏱️', 'Fluency: 1 minute'], ['🔴', 'Stuck? Put a dot. Go on.'], ['🎲', 'Done? Number game'], ['🧹', 'Timer rings: clean up']],
    mats: [['Warm-up paper', 'pri'], ['Review sheet', ''], ['Fluency', ''], ['Picture routine', '']] }
};
const ROT = [['Group 1', ['Lesson', 'Small group', 'Independent']], ['Group 2', ['Independent', 'Lesson', 'Small group']], ['Group 3', ['Small group', 'Independent', 'Lesson']]];
const COL = { Lesson: '#1A1614', 'Small group': '#0F7C7A', Independent: '#6B4FBB' };

const CSS = `
#st{font-family:inherit;color:#1A1614;padding:14px 32px 40px;background:var(--bg,#F7F2E8)}
#st *{box-sizing:border-box}
.st-tag{display:inline-block;font-size:12px;font-weight:800;background:#1A1614;color:#fff;border-radius:6px;padding:2px 8px;letter-spacing:.04em}
.st-h{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:6px 0 10px}
.st-h h2{font-size:28px;margin:0}
.st-h small{font-size:15px;color:#4A3F35}
.st-opts{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-left:auto}
.st-seg{display:inline-flex;border:2px solid #1A1614;border-radius:12px;overflow:hidden}
.st-seg span{min-height:40px;padding:0 12px;display:inline-flex;align-items:center;font-size:15px;font-weight:700;background:#fff}
.st-seg span.on{background:#1A1614;color:#fff}
.st-lab{font-size:14px;font-weight:700;color:#4A3F35}
.st-cols{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.st-card{background:#fff;border:1px solid #D9D0C2;border-top:8px solid var(--c);border-radius:14px;padding:10px 14px;display:grid;gap:8px;align-content:start}
.st-card .who{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--c)}
.st-card h3{margin:0;font-size:20px;line-height:1.15}
.st-card h3 small{display:block;font-size:13.5px;font-weight:400;color:#4A3F35;margin-top:2px}
.st-mats{display:flex;gap:6px;flex-wrap:wrap}
.st-mats span{min-height:38px;display:inline-flex;align-items:center;padding:0 10px;border-radius:10px;border:1px solid #CFC6B8;background:#fff;font-size:14px;font-weight:700}
.st-mats span.pri{background:#1A1614;color:#fff;border-color:#1A1614}
.st-k{font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#4A3F35;margin:2px 0 0}
.st-say{margin:0;padding:6px 10px;background:#FBF8F3;border-left:4px solid var(--c);border-radius:6px;font-size:14.5px;display:grid;gap:3px}
.st-say p{margin:0}
.st-rt{margin:0;padding:0;list-style:none;display:grid;gap:3px;font-size:14px}
.st-rt li{display:grid;grid-template-columns:70px 1fr;gap:6px}
.st-rt b{color:var(--c)}
.st-pic{display:grid;grid-template-columns:repeat(7,1fr);gap:4px}
.st-pic div{border:1px solid #D9D0C2;border-radius:10px;padding:4px 2px;text-align:center;font-size:11.5px;line-height:1.15;background:#fff}
.st-pic div b{display:block;font-size:22px;line-height:1.3}
.st-timer{display:inline-flex;align-items:center;gap:6px;font-size:15px;font-weight:800;border-radius:999px;padding:4px 12px;background:#FFF4DC;border:1px solid #E8D2A8}
.st-rot{border-collapse:separate;border-spacing:4px;font-size:14.5px}
.st-rot th{font-size:13px;color:#4A3F35;text-align:left;padding:0 6px}
.st-rot td{padding:6px 10px;border-radius:8px;color:#fff;font-weight:700;text-align:center}
.st-rot td.g{background:transparent;color:#1A1614;text-align:left;padding-left:0}
.st-note{font-size:14px;color:#4A3F35;margin:0}
.st-work{display:grid;gap:4px}
.st-work div{display:flex;gap:8px;align-items:baseline;font-size:14px}
.st-work b{min-width:110px}
.st-tabs{display:flex;gap:6px;margin:8px 0 0}
.st-tabs span{min-height:46px;display:inline-flex;align-items:center;gap:8px;padding:0 16px;border-radius:12px 12px 0 0;border:2px solid var(--c);border-bottom:0;font-weight:800;font-size:16px;background:#fff;color:var(--c)}
.st-tabs span.on{background:var(--c);color:#fff}
.st-panel{border:2px solid var(--c);border-radius:0 14px 14px 14px;background:#fff;padding:12px 16px;display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:16px}
.st-board{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.st-big{border-radius:16px;padding:12px 14px;color:#fff;background:var(--c);display:grid;gap:8px;align-content:start}
.st-big h3{margin:0;font-size:24px}
.st-big .grp{font-size:15px;font-weight:700;background:rgba(255,255,255,.18);border-radius:999px;padding:3px 10px;justify-self:start}
.st-big .st-pic div{color:#1A1614}
.st-big ol{margin:0;padding-left:20px;font-size:15px;display:grid;gap:2px}
.st-teach{margin-top:10px;background:#fff;border:1px solid #D9D0C2;border-radius:14px;padding:8px 14px;display:grid;grid-template-columns:auto 1fr 1fr 1fr;gap:12px;align-items:start;font-size:14px}
`;

const say = (l) => `<div class="st-say">${l.map(x => `<p>&ldquo;${x}&rdquo;</p>`).join('')}</div>`;
const rt = (l) => `<ol class="st-rt">${l.map(([a, b]) => `<li><b>${a}</b><span>${b}</span></li>`).join('')}</ol>`;
const pic = (l) => `<div class="st-pic">${l.map(([a, b]) => `<div><b>${a}</b>${b}</div>`).join('')}</div>`;
const mats = (l) => `<div class="st-mats">${l.map(([a, c]) => `<span class="${c}">${a}</span>`).join('')}</div>`;
const opts = (n, m) => `<div class="st-opts"><span class="st-lab">Groups</span><span class="st-seg"><span class="${n === 2 ? 'on' : ''}">2</span><span class="${n === 3 ? 'on' : ''}">3</span></span>
  <span class="st-lab">Minutes per station</span><span class="st-seg"><span class="${m === 15 ? 'on' : ''}">15</span><span class="${m === 18 ? 'on' : ''}">18</span><span class="${m === 20 ? 'on' : ''}">20</span></span></div>`;
const rot = (m) => `<table class="st-rot"><tr><th></th>${[1, 2, 3].map(r => `<th>Round ${r} · ${m} min</th>`).join('')}</tr>${ROT.map(([g, l]) => `<tr><td class="g"><b>${g}</b></td>${l.map(s => `<td style="background:${COL[s]}">${s === 'Small group' ? 'Small group instruction' : s === 'Independent' ? 'Independent practice' : 'Lesson'}</td>`).join('')}</tr>`).join('')}</table>`;
const head = (tag) => `<span class="st-tag">${tag}</span><div class="st-h"><h2>Stations</h2><small>Grade 2 · ${D.lesson.title} · ${D.lesson.code} · Week 6</small>`;
const FIRST = `<p class="st-note"><b>First day of a unit:</b> a 5-minute whole-class launch first, or the instructional assistant does a hands-on preview instead of practice.</p>`;

const A = `${head('MOCKUP A · three station cards side by side')}${opts(3, 18)}</div>
<div class="st-cols">
  <section class="st-card" style="--c:${COL.Lesson}"><div class="who">1 · Lesson · Teacher</div><h3>${D.lesson.title}<small>New learning: only at this table</small></h3>${mats(D.lesson.mats)}<span class="st-timer">⏱ 18 min</span>
    <p class="st-k">Script</p>${say(D.lesson.say)}<p class="st-k">Routine</p>${rt(D.lesson.routine)}</section>
  <section class="st-card" style="--c:${COL['Small group']}"><div class="who">2 · Small group instruction · ${D.small.who}</div><h3>${D.small.title}<small>${D.small.note}</small></h3>${mats(D.small.mats)}<span class="st-timer">⏱ 18 min</span>
    <p class="st-k">Script (the guide's SAY lines)</p>${say(D.small.say)}<p class="st-k">Routine</p>${rt(D.small.routine)}</section>
  <section class="st-card" style="--c:${COL.Independent}"><div class="who">3 · Independent practice · On their own</div><h3>Warm-up, review and fluency<small>Older lessons only. No adult needed.</small></h3>${mats(D.ind.mats)}<span class="st-timer">⏱ 18 min</span>
    <div class="st-work">${D.ind.work.map(([a, b]) => `<div><b>${a}</b><span>${b}</span></div>`).join('')}</div>
    <p class="st-k">Script (to start the station)</p>${say(D.ind.say)}<p class="st-k">Routine (picture checklist on the table)</p>${pic(D.ind.routine)}</section>
</div>
<div style="display:flex;gap:16px;align-items:flex-start;margin-top:10px;flex-wrap:wrap">${rot(18)}${FIRST}</div>`;

const B = `${head('MOCKUP B · rotation plan first, one station at a time')}${opts(3, 20)}</div>
<div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap">${rot(20)}<div style="display:grid;gap:6px"><span class="st-timer">⏱ Round 1 of 3 · 20:00 · Start</span>${FIRST}</div></div>
<div class="st-tabs"><span class="on" style="--c:${COL['Small group']}">2 · Small group instruction</span><span style="--c:${COL.Lesson}">1 · Lesson</span><span style="--c:${COL.Independent}">3 · Independent practice</span></div>
<div class="st-panel" style="--c:${COL['Small group']}">
  <div><div class="st-k" style="color:${COL['Small group']}">${D.small.who}</div><h3 style="margin:4px 0;font-size:22px">${D.small.title}</h3><p class="st-note">${D.small.note}</p><div style="margin-top:8px">${mats(D.small.mats)}</div></div>
  <div><p class="st-k">Script (the guide's SAY lines)</p>${say(D.small.say)}</div>
  <div><p class="st-k">Routine</p>${rt(D.small.routine)}</div>
</div>
<p class="st-note" style="margin-top:8px">Each tab shows that station's materials, script and routine. Independent practice adds the picture checklist to print for the table.</p>`;

const C = `${head('MOCKUP C · board view for the class, adult scripts below')}${opts(2, 15)}</div>
<div class="st-board">
  <section class="st-big" style="--c:${COL.Lesson}"><span class="grp">Group 1 now · Group 2 next</span><h3>1 · Lesson</h3><b>With the teacher</b><ol><li>Sit at the teacher table.</li><li>Bring a pencil.</li><li>Listen, then try.</li></ol></section>
  <section class="st-big" style="--c:${COL.Independent}"><span class="grp">Group 2 now · Group 1 next</span><h3>3 · Independent practice</h3><b>On your own</b>${pic(D.ind.routine)}</section>
  <section class="st-big" style="--c:#8A8174"><span class="grp">2 groups: no small group station</span><h3>2 · Small group instruction</h3><b>With the instructional assistant (3 groups only)</b><p style="margin:0;font-size:15px">With 2 groups, the instructional assistant helps at independent practice.</p></section>
</div>
<div class="st-teach"><span class="st-timer">⏱ 15:00</span>
  <div style="--c:${COL.Lesson}"><p class="st-k">Lesson script</p>${say(D.lesson.say.slice(0, 2))}<p class="st-k">Routine</p>${rt(D.lesson.routine)}${mats(D.lesson.mats)}</div>
  <div style="--c:${COL['Small group']}"><p class="st-k">Small group script (3 groups)</p>${say(D.small.say.slice(0, 2))}<p class="st-k">Routine</p>${rt(D.small.routine)}${mats(D.small.mats)}</div>
  <div style="--c:${COL.Independent}"><p class="st-k">Independent practice script</p>${say(D.ind.say.slice(0, 2))}<p class="st-k">Order (2 groups)</p>
    <table class="st-rot"><tr><th></th><th>Round 1 · 15 min</th><th>Round 2 · 15 min</th></tr><tr><td class="g"><b>Group 1</b></td><td style="background:${COL.Lesson}">Lesson</td><td style="background:${COL.Independent}">Independent</td></tr><tr><td class="g"><b>Group 2</b></td><td style="background:${COL.Independent}">Independent</td><td style="background:${COL.Lesson}">Lesson</td></tr></table>${mats(D.ind.mats.slice(0, 3))}</div></div>
${FIRST}`;

(async () => {
  const b = await chromium.launch();
  for (const [name, html] of [['A.png', A], ['B.png', B], ['C.png', C]]) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
    const p = await ctx.newPage();
    await p.goto(`http://localhost:${PORT}/index.html`); await p.waitForSelector('#maTop'); await p.waitForTimeout(800);
    await p.addStyleTag({ content: CSS });
    await p.evaluate(h => { const r = document.querySelector('#root'); const top = document.querySelector('#maTop');
      [...r.children].forEach(e => { if (!e.contains(top)) e.style.display = 'none'; });
      [...top.parentElement.children].forEach(e => { if (e !== top) e.style.display = 'none'; });
      top.insertAdjacentHTML('afterend', '<section id="st">' + h + '</section>'); document.getElementById('st').style.display = 'block';
      ['pdModeBtn', 'pdGuidesBtn'].forEach(id => { const e = document.getElementById(id); if (e) e.style.display = 'none'; }); scrollTo(0, 0); }, html);
    await p.waitForTimeout(300); await p.screenshot({ path: path.join(OUT, name) }); await p.screenshot({ path: path.join(OUT, name.replace('.png', '-full.png')), fullPage: true }); console.log('saved', name); await ctx.close();
  }
  await b.close();
})();
