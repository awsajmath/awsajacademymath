/* The teacher screen, layout A "Coach panel" (Tim, 4 Dec; handoff/simplify/screen/A-pk4.png, SPED_ELL_DECISIONS
   "Teacher screen" and "Pacing timer"). Built on the A+ layout with the simple toolbar (html.aplus.sb):
   - top bar: Back, the lesson title (centered), Print;
   - the part bar (partbar.js) in its own row under it, full width;
   - the slide large on the left; the Guide panel on the right (A+ side deck: drag its edge to resize, the slide refits;
     its fold button folds it to a thin rail, one tap brings it back; A+ remembers both);
   - the 7-button toolbar at the bottom; its fold button folds it to a small "Buttons" handle (one tap brings it back);
   - no duplicate controls: no Contents, no "where am I" line, no slide counter on the toolbar (the part bar shows it);
   - the top folds to one thin strip (Back, the part track, the timer chip; one tap expands it again);
   - the pacing timer: a small chip at the top right, left of Print ("We Do 5:48 / 10" and a thin line colored gently for
     on time, ahead or behind); a tap opens a popover with the lesson total, Pause and Plan (which parts and minutes,
     the bar's minutes unless changed). It stays in the thin strip. Plan, folds and the toolbar state are remembered on this device (localStorage
     awsajPlayer:coach); the clock itself is kept per lesson for the day. */
(function () {
  'use strict';
  if (window.AwsajCoach) return;
  const root = document.documentElement;
  const C = window.AwsajCoach = {};
  const L = window.LESSON || {};
  const LSK = 'awsajPlayer:coach', LID = L.id || location.pathname;
  const ROW0 = 64, HDR = 64, BAR0 = 0;
  // the one-top-bar layout (Tim, 19 Dec, 44a "Option A", ly44 below): a 46 px lesson-parts row and a 56 px bottom bar
  const LY = () => root.classList.contains('ly44');
  const rowH = () => (LY() ? 46 : ROW0), barH = () => (LY() ? 56 : BAR0);          // layout C (Tim, 6 Dec): no bottom bar: the buttons sit at the foot of the side panel
  const PARTS = ['Warm-up', 'I Do', 'We Do', 'You Do', 'Exit'];
  // One set of minutes (Tim, 26 Dec, "The minutes in the bar"): the clock counts to the minutes on the lesson parts row
  // (partbar.js minutes()), and the teacher's own Plan changes both. DEF, the minutes per grade before that, is only the
  // fallback and the way to know an old saved plan that never changed a part's minutes.
  const DEF = { PK: [4, 5, 7, 6, 3], K: [5, 6, 8, 8, 3], G1: [5, 8, 10, 12, 5], G2: [5, 8, 10, 12, 5], G3: [5, 10, 10, 15, 5], G4: [5, 10, 10, 15, 5], G5: [5, 10, 10, 15, 5] };
  const grade = String(L.grade || '').toUpperCase().replace(/^PK.*/, 'PK');
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = n => window.AwsajIcons && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const get = () => { try { return JSON.parse(localStorage.getItem(LSK) || '{}') || {}; } catch (e) { return {}; } };
  const put = o => { try { localStorage.setItem(LSK, JSON.stringify(Object.assign(get(), o))); } catch (e) { } };
  const today = () => new Date().toISOString().slice(0, 10);

  let P, AP, st = get();
  const CU = () => (window.AwsajCatch && window.AwsajCatch.on && window.AwsajCatch.plan ? window.AwsajCatch : null);   // the Catch-up lesson (catchup.js)
  function plan() {
    if (CU()) return CU().plan();
    const per = (st.plan && st.plan[grade]) || {};
    const d = DEF[grade] || DEF.G3, bar = window.AwsajParts && window.AwsajParts.minutes && window.AwsajParts.minutes();
    // before 26 Dec a saved plan kept every part's minutes, changed or not: the old default is not a choice (own = set since)
    const own = (o, i) => (o && o.min > 0 && (o.own || +o.min !== d[i]) ? +o.min : 0);
    return PARTS.map((n, i) => ({ name: n, min: own(per[n], i) || (bar && bar[n]) || d[i], on: per[n] ? per[n].on !== false : true }))
      .filter(p => !bar || !Object.keys(bar).length || bar[p.name]);      // only the parts this lesson has
  }
  // with 2 or 3 groups: one clock for the group's time, 20 or 13 minutes (short.js)
  const GR = () => { const S = window.AwsajShort; return !CU() && S && S.on && S.on() ? S.groupMin() : 0; };

  /* ---------------------------------------------------------------- the frame */
  let row, handle, timer, topT, backT;
  const THIN = 46;
  function frame() {
    const folded = st.bar === 'folded', thin = st.top === 'thin';
    root.classList.toggle('coach-barfold', folded); root.classList.toggle('coach-thin', thin);
    if (timer) { const pr = document.getElementById('apHdrPrint'); if (thin || LY()) row.insertBefore(timer, topT); else if (pr) pr.parentElement.insertBefore(timer, pr); }
    if (topT) { topT.innerHTML = icon(thin ? 'chevron-down' : 'chevron-up'); topT.title = thin ? 'Show the whole top' : 'Fold the top to a thin strip'; topT.setAttribute('aria-label', topT.title); topT.setAttribute('aria-expanded', String(!thin)); }
    if (AP && AP.frame) AP.frame(thin ? THIN : HDR + rowH(), folded ? 0 : barH());
    try { window.AwsajBar && window.AwsajBar.sync(); } catch (e) { }
  }
  function foldBar(v) { st.bar = v ? 'folded' : 'open'; put({ bar: st.bar }); frame(); }
  function placePartbar() {
    const pb = document.getElementById('partbar');
    if (pb && pb.parentElement !== row) row.insertBefore(pb, row.querySelector('#coachChip, #coachTopT'));
  }

  /* ---------------------------------------------------------------- the pacing timer */
  // the clock, per lesson, for today: ms per part and in all; it runs while a lesson part is on screen
  const CK = 'awsajPlayer:coachClock:' + LID + (/[#&]catch=/.test(location.hash) ? ':catch' : '');
  let clock = (() => { try { const c = JSON.parse(localStorage.getItem(CK) || 'null'); return c && c.day === today() ? c : null; } catch (e) { return null; } })() || { day: today(), all: 0, parts: {}, paused: false };
  const saveClock = () => { try { localStorage.setItem(CK, JSON.stringify(clock)); } catch (e) { } };
  function partNow() {
    try {
      if (P.nav.mode() !== 'slides') return null;
      if (CU()) return CU().partNow();
      const c = P.nav.cur(), pl = window.AwsajParts && window.AwsajParts.plan ? window.AwsajParts.plan() : [];
      const p = pl.find(x => x.idx.includes(c)); return p ? p.name : null;
    } catch (e) { return null; }
  }
  const mmss = ms => { const s = Math.max(0, Math.round(ms / 1000)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  let last = Date.now();
  function tick() {
    const now = Date.now(), dt = Math.min(5000, now - last); last = now;
    const pn = partNow();
    if (pn && !clock.paused && document.visibilityState === 'visible') {
      clock.all += dt; clock.parts[pn] = (clock.parts[pn] || 0) + dt; if (GR()) clock.group = (clock.group || 0) + dt;
      tick.n = (tick.n || 0) + 1; if (tick.n % 5 === 0) saveClock();
    }
    drawTimer(pn);
  }
  // the pace: when this part ends at this pace vs the plan (only once the lesson has run a minute)
  function pace(pn) {
    const pl = plan().filter(p => p.on), cur = pl.find(p => p.name === pn);
    if (!cur || clock.all < 60000) return { txt: '', cls: 'ok' };
    const before = pl.slice(0, pl.indexOf(cur)).reduce((a, p) => a + p.min, 0) * 60000;
    const pe = clock.parts[pn] || 0, pp = cur.min * 60000;
    const delta = (clock.all + Math.max(0, pp - pe)) - (before + pp), m = Math.round(Math.abs(delta) / 60000);
    return m < 1 ? { txt: 'On time', cls: 'ok' } : delta > 0 ? { txt: m + ' min behind', cls: 'behind' } : { txt: m + ' min ahead', cls: 'ahead' };
  }
  // the chip in the top bar (left of Print; in the thin strip when the top is folded): "We Do 5:48 / 10" and a thin line
  function drawTimer(pn) {
    if (!timer) return;
    if (GR()) return drawGroup();
    const pl = plan().filter(p => p.on), total = pl.reduce((a, p) => a + p.min, 0);
    const cur = pl.find(p => p.name === pn), pe = cur ? clock.parts[pn] || 0 : 0, pc = pace(pn);
    timer.className = 'pc-' + pc.cls + (clock.paused ? ' paused' : '');
    timer.title = (cur ? pn + ' ' + mmss(pe) + ' of ' + cur.min + ' min. ' : '') + 'Lesson ' + mmss(clock.all) + ' of ' + total + ' min' + (pc.txt ? '. ' + pc.txt : '') + '. Tap for Pause and Plan.';
    // the one-top-bar layout: a small caps kicker ("WARM-UP CLOCK") over the time ("0:02 / 5 min")
    if (LY()) timer.innerHTML = `${icon(clock.paused ? 'pause' : 'clock')}<span class="ch-t"><small class="ch-k">${esc(cur ? pn : 'Lesson')} clock</small><span>${cur ? `${mmss(pe)} / ${cur.min} min` : `${mmss(clock.all)} / ${total} min`}</span></span>` +
      `<i class="ch-line"><i style="width:${cur ? Math.min(100, 100 * pe / (cur.min * 60000)) : Math.min(100, 100 * clock.all / Math.max(1, total * 60000))}%"></i></i>`;
    else timer.innerHTML = `${icon(clock.paused ? 'pause' : 'clock')}<span class="ch-t">${cur ? `<b>${esc(pn)}</b> ${mmss(pe)} / ${cur.min}` : `<b>Lesson</b> ${mmss(clock.all)} / ${total}`}</span>` +
      `<i class="ch-line"><i style="width:${cur ? Math.min(100, 100 * pe / (cur.min * 60000)) : Math.min(100, 100 * clock.all / Math.max(1, total * 60000))}%"></i></i>`;
    if (pop && !pop.hidden) drawPop(pn);
  }
  function drawGroup() {
    const min = GR(), t = clock.group || 0, over = t > min * 60000;
    timer.className = 'pc-' + (over ? 'behind' : 'ok') + (clock.paused ? ' paused' : '');
    timer.title = 'This group ' + mmss(t) + ' of ' + min + ' min. Tap for Pause and Next group.';
    timer.innerHTML = `${icon(clock.paused ? 'pause' : 'clock')}<span class="ch-t">${LY() ? `<small class="ch-k">Group clock</small><span>${mmss(t)} / ${min} min</span>` : `<b>Group</b> ${mmss(t)} / ${min}`}</span><i class="ch-line"><i style="width:${Math.min(100, 100 * t / (min * 60000))}%"></i></i>`;
    if (pop && !pop.hidden) drawPop(null);
  }
  // the chip's popover: the lesson total, the pace, Pause and Plan
  let pop;
  function drawPop(pn) {
    const pause = `<button type="button" data-ct="pause">${icon(clock.paused ? 'play' : 'pause')}<span>${clock.paused ? 'Start' : 'Pause'}</span></button>`;
    if (GR()) return void (pop.innerHTML = `<div class="cpo-r"><b>This group</b><span>${mmss(clock.group || 0)} of ${GR()} min</span></div><div class="cpo-f">${pause}<button type="button" data-ct="group">${icon('rotate-ccw')}<span>Next group</span></button></div>`);
    const pl = plan().filter(p => p.on), total = pl.reduce((a, p) => a + p.min, 0), cur = pl.find(p => p.name === pn), pc = pace(pn);
    pop.innerHTML = (cur ? `<div class="cpo-r"><b>${esc(pn)}</b><span>${mmss(clock.parts[pn] || 0)} of ${cur.min} min</span></div>` : `<div class="cpo-r cpo-idle">${pn ? esc(pn) + ' is not in the plan' : 'The clock starts at the warm-up'}</div>`) +
      `<div class="cpo-r"><b>Lesson</b><span>${mmss(clock.all)} of ${total} min</span></div>` + (pc.txt ? `<div class="cpo-pace pc-${pc.cls}">${pc.txt}</div>` : '') +
      `<div class="cpo-f">${pause}<button type="button" data-ct="plan">${icon('settings')}<span>Plan</span></button></div>`;
  }
  function openPop(on) {
    if (!pop) { pop = document.createElement('div'); pop.id = 'coachPop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Pacing timer'); pop.hidden = true; document.body.appendChild(pop); pop.addEventListener('click', onTimer); }
    pop.hidden = !on; if (!on) return;
    drawPop(partNow());
    const r = timer.getBoundingClientRect(); pop.style.top = (r.bottom + 8) + 'px'; pop.style.right = Math.max(8, innerWidth - r.right) + 'px';
  }
  // Plan: which parts and how many minutes (per grade, remembered)
  let planBox;
  function openPlan() {
    if (!planBox) { planBox = document.createElement('div'); planBox.id = 'coachPlan'; planBox.setAttribute('role', 'dialog'); planBox.setAttribute('aria-label', 'Lesson plan'); document.body.appendChild(planBox); planBox.addEventListener('click', onPlan); planBox.addEventListener('input', onPlanInput); }
    const pl = plan();
    planBox.innerHTML = `<div class="cp-h"><b>Plan for this lesson</b><span>What you mean to go through, and the minutes for each part. Your changes show on the lesson bar and on the clock, in every ${esc(L.gradeName || grade)} lesson.</span></div>` +
      pl.map(p => `<div class="cp-r${p.on ? '' : ' off'}" data-p="${esc(p.name)}"><label class="cp-on"><input type="checkbox" ${p.on ? 'checked' : ''} data-k="on"><span>${esc(p.name)}</span></label>` +
        `<button type="button" class="cp-pm" data-d="-1" aria-label="One minute less">−</button><input type="number" min="1" max="60" value="${p.min}" data-k="min" aria-label="${esc(p.name)} minutes"><span class="cp-u">min</span><button type="button" class="cp-pm" data-d="1" aria-label="One minute more">+</button></div>`).join('') +
      `<div class="cp-f"><span class="cp-tot">In all: <b>${pl.filter(p => p.on).reduce((a, p) => a + p.min, 0)} min</b></span><button type="button" data-cp="reset">Defaults</button><button type="button" data-cp="clock">Restart the clock</button><button type="button" class="go" data-cp="done">Done</button></div>`;
    planBox.hidden = false;
  }
  const bar = () => { try { window.AwsajParts.render(); } catch (e) { } };
  function setPart(name, o) {
    st = get(); const all = st.plan || {}; const g = all[grade] || {};
    const p = plan().find(x => x.name === name); const was = g[name] || {}, i = PARTS.indexOf(name), old = was.min > 0 && (was.own || +was.min !== (DEF[grade] || DEF.G3)[i]) ? { min: was.min, own: 1 } : {};
    g[name] = Object.assign({ on: p.on }, old, o, o.min ? { own: 1 } : {});      // the minutes only when the teacher changed them
    all[grade] = g; put({ plan: all }); st = get(); bar();
  }
  function onPlan(e) {
    const pm = e.target.closest('.cp-pm');
    if (pm) { const r = pm.closest('.cp-r'), p = plan().find(x => x.name === r.dataset.p); setPart(r.dataset.p, { min: Math.max(1, Math.min(60, p.min + +pm.dataset.d)) }); openPlan(); drawTimer(partNow()); return; }
    const b = e.target.closest('[data-cp]'); if (!b) return;
    if (b.dataset.cp === 'reset') { st = get(); const all = st.plan || {}; delete all[grade]; put({ plan: all }); st = get(); bar(); openPlan(); }
    else if (b.dataset.cp === 'clock') restartClock();
    else if (b.dataset.cp === 'done') planBox.hidden = true;
    drawTimer(partNow());
  }
  function onPlanInput(e) {
    const r = e.target.closest('.cp-r'); if (!r) return;
    if (e.target.dataset.k === 'on') setPart(r.dataset.p, { on: e.target.checked });
    if (e.target.dataset.k === 'min') { const v = Math.round(+e.target.value); if (v >= 1 && v <= 60) setPart(r.dataset.p, { min: v }); }
    r.classList.toggle('off', !plan().find(x => x.name === r.dataset.p).on);
    const t = planBox.querySelector('.cp-tot b'); if (t) t.textContent = plan().filter(p => p.on).reduce((a, p) => a + p.min, 0) + ' min';
    drawTimer(partNow());
  }
  function onTimer(e) {
    const b = e.target.closest('[data-ct]'); if (!b) return;
    if (b.dataset.ct === 'pause') { clock.paused = !clock.paused; saveClock(); }
    if (b.dataset.ct === 'group') { clock.group = 0; clock.paused = false; saveClock(); }
    if (b.dataset.ct === 'plan') { openPop(false); return openPlan(); }
    drawTimer(partNow());
  }
  // the top: the top bar + the part bar row, or one thin strip (Back, the part track, the timer chip)
  function setThin(v) { st.top = v ? 'thin' : 'open'; put({ top: st.top }); frame(); }

  /* ---------------------------------------------------------------- start */
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer; AP = window.AwsajAplus;
    const ok = P && P.nav && AP && AP.ready && window.AwsajBar && window.AwsajBar.ready && document.getElementById('aphdr') && document.getElementById('apdeck');
    if (!ok && tries++ < 300) return setTimeout(wait, 50);
    if (!ok || !root.classList.contains('aplus') || !window.AwsajBar.on) return;
    root.classList.add('coach');
    // the one-top-bar layout is on unless this device turned it off (localStorage awsajPlayer:ly44 = off, or ?ly=old)
    try { const q = (location.search.match(/[?&]ly=(\w+)/) || [])[1]; if (q) localStorage.setItem('awsajPlayer:ly44', q === 'old' ? 'off' : 'on'); } catch (e) { }
    let lyOn = true; try { lyOn = localStorage.getItem('awsajPlayer:ly44') !== 'off'; } catch (e) { }
    if (lyOn) { root.classList.add('ly44'); const b = document.createElement('div'); b.id = 'lyBot'; b.className = 'ap-ui'; b.setAttribute('role', 'toolbar'); b.setAttribute('aria-label', 'Lesson bottom bar'); document.body.appendChild(b); }
    row = document.createElement('div'); row.id = 'coachRow'; document.body.appendChild(row);
    placePartbar(); new MutationObserver(placePartbar).observe(document.getElementById('aphdr'), { childList: true });
    // the toolbar's fold button (on the bar) and its handle (when folded)
    handle = document.createElement('button'); handle.type = 'button'; handle.id = 'coachBarH'; handle.title = 'Show the buttons'; handle.setAttribute('aria-label', 'Show the buttons');
    handle.innerHTML = `${icon('chevron-up')}<span>Buttons</span>`; handle.onclick = () => foldBar(false); document.body.appendChild(handle);
    const addFold = () => { const bar = document.getElementById('sbar'); if (!bar || bar.querySelector('#coachBarF')) return;
      const f = document.createElement('button'); f.type = 'button'; f.id = 'coachBarF'; f.title = 'Fold the buttons away'; f.setAttribute('aria-label', 'Fold the buttons away');
      f.innerHTML = icon('chevron-down'); f.onclick = e => { e.stopPropagation(); foldBar(true); }; bar.appendChild(f); };
    addFold(); new MutationObserver(addFold).observe(document.getElementById('sbar'), { childList: true });
    // the thin top: Back (only in the strip), the fold button at the row's end
    backT = document.createElement('button'); backT.type = 'button'; backT.id = 'coachBack'; backT.innerHTML = `${icon('chevron-left')}<span>Back</span>`; backT.title = 'Back to where you were on the website';
    backT.onclick = () => { const b = document.getElementById('apBack'); if (b) b.click(); }; row.insertBefore(backT, row.firstChild);
    topT = document.createElement('button'); topT.type = 'button'; topT.id = 'coachTopT'; topT.onclick = () => setThin(st.top !== 'thin'); row.appendChild(topT);
    // the pacing timer: a chip in the top bar, left of Print (in the strip when thin); a tap opens its popover
    timer = document.createElement('button'); timer.type = 'button'; timer.id = 'coachChip'; timer.setAttribute('aria-haspopup', 'dialog');
    timer.onclick = e => { e.stopPropagation(); openPop(!pop || pop.hidden); };
    document.addEventListener('pointerdown', e => { if (pop && !pop.hidden && !pop.contains(e.target) && !timer.contains(e.target)) openPop(false); }, true);
    placePartbar();
    frame();
    setInterval(tick, 1000); tick(); addEventListener('pagehide', saveClock);
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && planBox && !planBox.hidden) { planBox.hidden = true; e.stopPropagation(); } else if (e.key === 'Escape' && pop && !pop.hidden) { openPop(false); e.stopPropagation(); } }, true);
    C.ready = true; bar();
  })();
  const restartClock = () => { clock = { day: today(), all: 0, parts: {}, group: 0, paused: false }; saveClock(); drawTimer(partNow()); };
  Object.assign(C, { restartClock, foldBar, setThin, plan, clock: () => clock, openPlan, openPop, frame });
})();

/* The one-top-bar lesson screen (Tim, 19 Dec: design review 44, "Option A, One strong top bar", picture
   ux-audit/mockups/44a-player-option-a.png). It regroups the Coach layout's own buttons; nothing is rebuilt, every button
   still presses the one it pressed before, so every feature and key works as it did.
   - Top bar (black): "‹ Back to <where you came from>" and the kicker + title | TOOLS: Number
     Fluency · Resources · Print · How this works · More (the toolbar's More menu, Settings and Feedback in it).
   - The lesson-parts row under it (partbar.js), with the lesson clock, the Stations timer and the fold button at its end.
   - The pen rail with a word under every button, in groups PENS / ZOOM / UNDO (aplus.js), Full screen at its foot.
   - The Guide on the right with a black heading bar; Best tools, Materials and Teach it as shaded boxes (coach.css).
   - The bottom bar: VIEW: Slides · PDF · Both (Ana, 30 Dec: at the left end, it was in the top bar), big Back and Next with
     the slide count between, Clear and Answer (simplebar.js's row, moved here).
   - Under the Guide, at the foot of its panel: Unit (the lesson sequence timeline, seqbar.js, in a pop-up; Ana, 30 Dec: it
     was in the bottom bar). It stays while the Guide scrolls; with the panel folded it is an icon.
   - Both: the slide and the student sheet side by side; the Guide slims to its Teach it strip ("Open the full Guide").
   - How this works: a labeled map of the screen (window.AwsajLayoutMap: the parts are data, a later tour can reuse them).
   Off on this device: localStorage awsajPlayer:ly44 = off (or ?ly=old). */
(function () {
  'use strict';
  if (window.AwsajLayoutMap) return;
  const root = document.documentElement;
  const L = window.LESSON || {};
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const OWN = { ellipsis: '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>' };
  const icon = n => window.AwsajIcons && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'lu' })
    : `<svg class="lu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${OWN[n] || ''}</svg>`;
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : '';
  const RAILW = 72;                 // the rail with words; the Guide gives up the same 24 px, so the slide keeps today's size
  const VK = 'awsajPlayer:ly44view';
  const M = window.AwsajLayoutMap = { ready: false };
  let P, A;

  /* ---------------------------------------------------------------- the top bar */
  // Back names where it goes (re-audit 23 Dec, S08 option A): "Back to the Tigers week", "Back to Grade 3", "Back to Home",
  // "Back to Multiplication and Division" (aplus.js backTarget: awsajReturn.label when the website saves one, else the page
  // the teacher came from)
  function backName() {
    const AP = window.AwsajAplus;
    try { if (AP && AP.backTarget) return AP.backTarget().name; } catch (e) { }
    return 'Home';
  }
  function kicker() {
    const w = window.AwsajSeq && window.AwsajSeq.where ? window.AwsajSeq.where() : null;
    // opened from a class's calendar (?cg=G5): that class's grade, as on the title slide (seqbar.js)
    const cg = (/[?&]cg=(PK|K|G[1-5])(?:&|$)/i.exec(location.search) || [])[1], cgn = cg ? ({ PK: 'PK4', K: 'Kindergarten' }[cg.toUpperCase()] || 'Grade ' + cg.slice(1)) : '';
    const g = (w && w.grade) || cgn || L.gradeName || (L.grade ? 'Grade ' + String(L.grade).replace(/^G/i, '') : '');
    // re-audit 20 Dec (R01): "Week 15 · lesson 38 of 40" from the school calendar (seqbar.js where().cal, home/when.js);
    // a lesson that is not on the calendar: its place in its unit
    if (w && w.cal && w.di) return [w.week || g, 'lesson ' + w.di + ' of ' + w.dn].filter(Boolean).join(' · ');
    return [w && w.n ? 'Lesson ' + w.n + (w.N ? ' of ' + w.N : '') : '', w && w.kind === 'intervention' ? w.rung : g, w && w.week].filter(Boolean).join(' · ');
  }
  function words() {
    const b = $('#apBack .bl'), n = backName();
    if (b) { b.textContent = 'Back to ' + n; $('#apBack').title = 'Back to ' + n + ' (the page you opened this lesson from)'; }
    // the title: one line, cut with "…" when it does not fit; the whole title in the hover tip (S08)
    const t = $('#aphdr .ttl b'); if (t && !t.title && !t.dataset.awtip) t.title = 'Lesson title\n' + (L.title || t.textContent || '').trim();   // the site tip: gold "Lesson title", the whole title under it
    const k = $('#aphdr .ly-k'); if (k) k.textContent = kicker();
    unitWords();
  }
  let tools;
  function buildTop() {
    const hdr = $('#aphdr'), back = $('#apBack'), ttl = hdr.querySelector('.ttl');
    const gl = el('div', 'ly-g ly-gl'); hdr.insertBefore(gl, hdr.firstChild); gl.appendChild(back); if (ttl) { gl.appendChild(ttl); ttl.insertBefore(el('small', 'ly-k'), ttl.firstChild); }
    const has = !!(L.sheet || L.sheetHtml);
    const gv = el('div', 'ly-g ly-view', `<div class="ly-seg" role="group" aria-label="View">` +
      `<button type="button" data-lv="slides" title="Slides: one slide at a time">${icon('presentation')}<span>Slides</span></button>` +
      `<button type="button" data-lv="pdf" class="pdf" title="${has ? 'PDF: the student sheet here in the player, with the same pens (S)' : 'This lesson has no student sheet yet'}"${has ? '' : ' disabled'}>${icon('file-text')}<span>PDF</span></button>` +
      `<button type="button" data-lv="both" title="${has ? 'Both: the slide and the student sheet side by side' : 'This lesson has no student sheet yet'}"${has ? '' : ' disabled'}>${icon('columns-2')}<span>Both</span></button></div>`);
    const bot = $('#lyBot'), left = el('div', 'ly-left'); left.appendChild(gv); bot.insertBefore(left, bot.firstChild);
    const gt = el('div', 'ly-g ly-tools', '<i class="ly-gh">Tools</i><div class="ly-tb"></div>');
    gl.after(gt); tools = gt.querySelector('.ly-tb');
    const pr = $('#apHdrPrint'); if (pr) tools.appendChild(pr);
    const how = el('button', 'ap-btn', `${icon('circle-help')}<span class="bl">Help</span>`); how.type = 'button'; how.id = 'lyHow'; how.dataset.help = '';
    how.title = 'Help: see how this screen works, or how to do a job'; how.setAttribute('aria-haspopup', 'dialog'); tools.appendChild(how);   // opens home/help.js (data-help)
    const more = el('button', 'ap-btn', `${icon('ellipsis')}<span class="bl">More</span>`); more.type = 'button'; more.id = 'sbMoreBtn';   // the toolbar's More (simplebar.js), now in the top bar
    more.title = 'More: every other button, Settings and Feedback'; more.setAttribute('aria-haspopup', 'menu'); more.setAttribute('aria-expanded', 'false');
    more.onclick = () => { const B = window.AwsajBar; if (B && B.open) B.open(!(B.isOpen && B.isOpen())); }; tools.appendChild(more);
    gv.addEventListener('click', e => { const b = e.target.closest('[data-lv]'); if (b && !b.disabled) setView(b.dataset.lv); });
    adopt();
    // Number Fluency, Resources (and a pinned No writing access) come in later, each beside Print: they join the Tools
    new MutationObserver(adopt).observe(hdr, { childList: true });
  }
  function adopt() {
    const pr = $('#apHdrPrint'); if (!tools || !pr) return;
    ['#apNF', '#apRes', '#apNp'].forEach(s => { const b = $(s); if (b && b.parentElement !== tools) tools.insertBefore(b, pr); });
    const nf = $('#apNF'), rs = $('#apRes'); if (nf && rs && nf.nextElementSibling !== rs) tools.insertBefore(nf, rs);
    const hl = $('#apHl'); if (hl && pr.nextElementSibling !== hl) pr.after(hl);   // the highlight button stays beside Print (nav.js)
    // the Stations timer chip: at the right end of the lesson-parts row, before the lesson clock
    const st = $('#stChip'), row = $('#coachRow'), ck = $('#coachChip'), ft = $('#coachTopT');
    if (st && row && st.parentElement !== row) row.insertBefore(st, ck && ck.parentElement === row ? ck : ft);
  }
  // the parts row: its pieces get tighter until they fit (Paper words, then the dots' gaps, then the Homework count)
  function fitRow() {
    const pb = $('#coachRow #partbar'); if (!pb) return;
    pb.classList.remove('ly-t1', 'ly-t2', 'ly-t3', 'ly-t4', 'ly-t5', 'ly-t6', 'ly-t7', 'ly-t8', 'ly-t9', 'ly-t10');
    const over = () => { const t = pb.querySelector('.pb-track'); return t && t.scrollWidth > t.clientWidth + 1 || pb.scrollWidth > pb.clientWidth + 1; };
    ['ly-t1', 'ly-t2', 'ly-t3', 'ly-t4', 'ly-t5', 'ly-t6', 'ly-t7', 'ly-t8', 'ly-t9', 'ly-t10'].forEach(c => { if (over()) pb.classList.add(c); });
  }

  window.AwsajFitParts = fitRow;      // partbar.js: after it draws the parts again (the "slide 9 of 14" chip moves to another part)

  /* ---------------------------------------------------------------- the view: Slides · PDF · Both */
  const sheetView = () => document.body.classList.contains('sheetmode') || (A.view && A.view() === 'sheet');
  let both = false;
  function curView() { return both ? 'both' : sheetView() ? 'pdf' : 'slides'; }
  function syncView() {
    const v = curView();
    $$('#lyBot [data-lv]').forEach(b => { const on = b.dataset.lv === v; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
  }
  function setView(v) {
    try { localStorage.setItem(VK, v === 'both' ? 'both' : ''); } catch (e) { }
    if (v === 'both') { if (sheetView()) { A.setView('slides'); setTimeout(() => setBoth(true), 260); } else setBoth(true); return syncView(); }
    if (both) setBoth(false);
    A.setView(v === 'pdf' ? 'sheet' : 'slides');
    setTimeout(syncView, 300); syncView();
  }
  // Both: the slide at the left, the student sheet at the right (its pages scroll), the Guide a narrow Teach it strip; an open
  // tool needs more room than the strip (26 Dec: its picture was 70 px wide and its buttons were cut off)
  function bothSizes() {
    const tool = root.classList.contains('ap-toolon'), deck = tool ? Math.max(340, Math.min(520, Math.round(innerWidth * 0.29))) : Math.max(200, Math.min(260, Math.round(innerWidth * 0.153))), free = innerWidth - RAILW - deck;
    return { deck, sheet: Math.round(free * 0.42) };
  }
  function setBoth(on) {
    both = !!on; root.classList.toggle('ly-both', both);
    const btn = $('#lyFullG');
    if (both) {
      if (P.loadSheet) try { P.loadSheet(); } catch (e) { }
      const z = bothSizes();
      root.style.setProperty('--ly-sheet', z.sheet + 'px'); root.style.setProperty('--ly-deck', z.deck + 'px');
      A.ly({ deckW: z.deck, extraR: z.sheet });
      if (!btn) addFullGuide();
      setTimeout(() => { dispatchEvent(new Event('resize')); ringSheet(true); }, 80);
    } else {
      A.ly({ deckW: null, extraR: 0 });
      const sh = $('#sheet'); if (sh) sh.scrollTop = 0; lastQ = null;
      setTimeout(() => dispatchEvent(new Event('resize')), 60);
    }
    syncView();
  }
  { let was = false; new MutationObserver(() => { const now = root.classList.contains('ap-toolon'); if (now !== was) { was = now; if (both) setBoth(true); } }).observe(root, { attributes: true, attributeFilter: ['class'] }); }
  function addFullGuide() {
    const g = $('#guideBody'); if (!g || $('#lyFullG')) return;
    const b = el('button', 'ly-fullg', `${icon('book-open')}<span>Open the full Guide</span>`); b.type = 'button'; b.id = 'lyFullG';
    b.title = 'Back to the slide with the whole Guide beside it'; b.onclick = () => setView('slides');
    g.parentElement.insertBefore(b, g);
  }
  // the problem in focus on the slide is ringed on the sheet too (the player's own sheet frame), and kept in view
  let lastQ = null;
  function ringSheet(force) {
    if (!both || !A.sheetEntry || !P.focusSheet) return;
    let m = null; try { m = A.sheetEntry(); } catch (e) { }
    if (!m || !(P.sheetPages && P.sheetPages()[m.p])) return;      // its page is not loaded yet: the next look finds it
    const key = m.q + '/' + m.p + '/' + m.l;
    if (key === lastQ && !force) return; lastQ = key;
    try { P.focusSheet(m); } catch (e) { }
    const f = $('#sheet .sfocus'), box = $('#sheet');
    if (f && box) { const r = f.getBoundingClientRect(), b = box.getBoundingClientRect(); box.scrollTop += (r.top + r.height / 2) - (b.top + b.height / 2); }
  }

  /* ---------------------------------------------------------------- the bottom bar: View, Back / Next, Clear / Answer; Unit under the Guide */
  let unitB, unitBox, unitPop;
  function buildBottom() {
    const bot = $('#lyBot'); if (!bot) return;
    unitB = el('button', 'ly-unit', `${icon('list')}<span class="ly-ut"><small>Unit</small><b></b></span>${icon('chevron-up')}`); unitB.type = 'button'; unitB.id = 'lyUnit';
    unitB.setAttribute('aria-haspopup', 'dialog'); unitB.setAttribute('aria-expanded', 'false'); unitB.hidden = true;
    unitB.onclick = e => { e.stopPropagation(); openUnit(unitPop.hidden); };
    unitBox = el('div', 'ly-ub ap-ui'); unitBox.id = 'lyUb'; unitBox.hidden = true; unitBox.appendChild(unitB); $('#apdeck').appendChild(unitBox);
    const lab = el('span', 'ly-this', 'This slide'); bot.appendChild(lab);
    unitPop = el('div', 'ly-unitpop ap-ui', '<div class="ly-uph"><b>Unit</b><span></span><button type="button" class="ly-x" aria-label="Close">' + icon('x') + '</button></div><div class="ly-upb"></div>');
    unitPop.id = 'lyUnitPop'; unitPop.hidden = true; unitPop.setAttribute('role', 'dialog'); unitPop.setAttribute('aria-label', 'Every lesson and assessment of the unit');
    unitPop.querySelector('.ly-x').onclick = () => openUnit(false);
    document.body.appendChild(unitPop);
    document.addEventListener('pointerdown', e => { if (!unitPop.hidden && !unitPop.contains(e.target) && !unitB.contains(e.target) && !(e.target.closest && e.target.closest('#sqTip'))) openUnit(false); }, true);
    if (window.AwsajBar && window.AwsajBar.rebuild) window.AwsajBar.rebuild();
  }
  function unitWords() {
    if (!unitB) return;
    const S = window.AwsajSeq, w = S && S.where ? S.where() : null;
    const row = $('#seqbar');
    unitB.hidden = unitBox.hidden = !(w && row); root.classList.toggle('ly-hasub', !unitB.hidden);
    if (!w) return;
    const name = w.kind === 'grade' ? (w.unit ? w.unit : w.grade) : [w.strand, w.rung].filter(Boolean).join(' · ');
    const t = (name || 'This unit') + (w.n ? ' · lesson ' + w.n + ' of ' + w.N : '');
    unitB.querySelector('b').textContent = t;
    unitB.title = 'Unit: ' + t + '. Every lesson and assessment, this lesson ringed';
    unitPop.querySelector('.ly-uph span').textContent = t;
    if (row && row.parentElement !== unitPop.querySelector('.ly-upb')) unitPop.querySelector('.ly-upb').appendChild(row);
  }
  function openUnit(on) {
    unitPop.hidden = !on; unitB.setAttribute('aria-expanded', String(!!on)); unitB.classList.toggle('on', !!on);
    if (on) { const S = window.AwsajSeq; if (S && S.relayout) requestAnimationFrame(() => S.relayout()); const c = unitPop.querySelector('.sq-i[aria-current]'); if (c) c.focus({ preventScroll: true }); }
  }

  /* ---------------------------------------------------------------- How this works: a labeled map of the screen */
  // The parts are data (sel: where it is; t: its name; d: one short line; at: where the label goes). A later tour can
  // walk the same list (window.AwsajLayoutMap.items, .rect(item), .open(), .close()).
  const ITEMS = [
    { id: 'back', sel: '#apBack', t: 'Back', d: 'Back to the page you came from.', at: 'below' },
    { id: 'view', sel: '#lyBot .ly-view', t: 'View', d: 'Slides, the PDF sheet, or Both side by side.', at: 'above' },
    { id: 'tools', sel: '#aphdr .ly-tools', t: 'Tools', d: 'Number Fluency, Resources, Print, this map. More has every other button, Settings and Feedback.', at: 'below' },
    { id: 'nf', sel: '#nfRoot', t: 'Number Fluency', d: 'Tap the problem to pause and change the seconds or the level. Tap Lesson at the top to go back to your slide.', at: 'center' },
    { id: 'parts', sel: '#coachRow .pb-track', t: 'Lesson parts', d: 'Whole class shows every slide. 2 groups and 3 groups show the short lesson. Tap any part, gray ones too.', at: 'below' },
    { id: 'clock', sel: '#coachChip', t: 'Lesson clock', d: 'Time for this part. Tap it for Pause and Plan.', at: 'below' },
    { id: 'rail', sel: '#apPen', t: 'Pens', d: 'Pointer, Pen, Magic pen, Board, zoom and undo.', at: 'right' },
    { id: 'stage', sel: '#stage', t: 'The slide', d: 'Tap a problem to focus it. The arrow keys move through the problems.', at: 'center', view: 'slides' },
    { id: 'sheet', sel: '#sheet', t: 'The student sheet', d: 'The same pens work here.', at: 'center', view: 'sheet' },
    { id: 'guide', sel: '#apdeck', t: 'Guide', d: 'What to say, ask and point to for this problem. Support has ELL and Tier 2-3 help.', at: 'center' },
    { id: 'unit', sel: '#lyUnit', t: 'Unit', d: 'Every lesson and assessment of the unit.', at: 'above' },
    { id: 'nav', sel: '#lyBot [data-sb="next"]', t: 'Back and Next', d: 'The next or the last slide or problem (← →).', at: 'above' },
    { id: 'slide', sel: '#lyBot .clr', t: 'This slide', d: 'Clear takes every mark off. Answer shows the answer.', at: 'above' }
  ];
  let map;
  function rect(it) {
    if (root.classList.contains('nf-over') && !['back', 'tools', 'nf'].includes(it.id)) return null;   // under Number Fluency: only what shows
    let e = $(it.sel); if (it.id === 'nf' && e && e.shadowRoot) e = e.shadowRoot.querySelector('.nf'); if (!e) return null;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return null;
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return null;
    const x = Math.max(0, r.left), y = Math.max(0, r.top);
    return { x, y, w: Math.min(innerWidth, r.right) - x, h: Math.min(innerHeight, r.bottom) - y };
  }
  function drawMap() {
    const v = sheetView() && !both ? 'sheet' : 'slides';
    const boxes = [];
    ITEMS.forEach(it => {
      if (it.view && it.view !== v && !(both && it.id === 'sheet')) return;
      const r = rect(it); if (!r) return;
      boxes.push({ it, r, n: boxes.length + 1 });
    });
    // the outlines first, then a short name tag at each part, then the legend card (number, name, one line) with Close
    let h = boxes.map(({ r }) => `<div class="ly-mb" style="left:${r.x}px;top:${r.y}px;width:${r.w}px;height:${r.h}px"></div>`).join('');
    h += boxes.map(({ it, n }) => `<div class="ly-ml" data-mi="${it.id}"><i>${n}</i><b>${esc(it.t)}</b></div>`).join('');
    h += '<div class="ly-mh" role="document"><div class="ly-mht"><b>How this works</b><span>The main parts of this screen</span></div><ol>' +
      boxes.map(({ it, n }) => `<li><i>${n}</i><span><b>${esc(it.t)}</b> ${esc(it.d)}</span></li>`).join('') +
      '</ol><button type="button" class="ly-mx" data-close>' + icon('x') + '<span>Close</span></button></div>';
    map.innerHTML = h;
    const tags = [...map.querySelectorAll('.ly-ml')], placed = [];
    const hit = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
    tags.forEach((t, k) => {
      const { it, r } = boxes[k], tw = t.offsetWidth, th = t.offsetHeight;
      let x = r.x + 6, y = r.y + 6;
      if (it.at === 'below') y = r.y + r.h + 6;
      if (it.at === 'above') y = r.y - th - 6;
      if (it.at === 'right') { x = r.x + r.w + 8; y = r.y + 8; }
      x = Math.max(6, Math.min(innerWidth - tw - 6, x)); y = Math.max(6, Math.min(innerHeight - th - 6, y));
      let box = { x, y, w: tw, h: th }, n = 0;
      while (placed.some(p => hit(box, p)) && n++ < 30) { box.x += 24; if (box.x + tw > innerWidth - 6) { box.x = 6; box.y += th + 4; } }
      placed.push(box); t.style.left = Math.round(box.x) + 'px'; t.style.top = Math.round(box.y) + 'px';
    });
    // the legend card sits over the middle of the slide area
    const card = map.querySelector('.ly-mh'), F = A.freeRect ? A.freeRect() : { x: 0, y: 0, w: innerWidth, h: innerHeight };
    const cw = card.offsetWidth, ch = card.offsetHeight;
    card.style.left = Math.round(Math.max(8, Math.min(innerWidth - cw - 8, F.x + F.w / 2 - cw / 2))) + 'px';
    card.style.top = Math.round(Math.max(8, Math.min(innerHeight - ch - 8, F.y + F.h / 2 - ch / 2))) + 'px';
  }
  function openMap() {
    if (!map) {
      map = el('div', 'ly-map ap-ui'); map.id = 'lyMap'; map.setAttribute('role', 'dialog'); map.setAttribute('aria-label', 'How this works: a map of this screen');
      map.addEventListener('click', e => { if (e.target.closest('[data-close]') || e.target === map) closeMap(); });
      document.body.appendChild(map);
    }
    const B = window.AwsajBar; if (B && B.open) B.open(false);
    map.hidden = false; drawMap(); const x = map.querySelector('[data-close]'); if (x) x.focus();
  }
  function closeMap() { if (map) map.hidden = true; const h = $('#lyHow'); if (h) h.focus(); }
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && map && !map.hidden) { closeMap(); e.stopPropagation(); e.preventDefault(); }
    else if (e.key === 'Escape' && unitPop && !unitPop.hidden) { openUnit(false); e.stopPropagation(); }
  }, true);
  addEventListener('resize', () => { if (map && !map.hidden) drawMap(); if (both) { const z = bothSizes(); root.style.setProperty('--ly-sheet', z.sheet + 'px'); root.style.setProperty('--ly-deck', z.deck + 'px'); if (A.ly().extraR !== z.sheet || A.ly().deckW !== z.deck) A.ly({ deckW: z.deck, extraR: z.sheet }); } fitRow(); });

  /* ---------------------------------------------------------------- start once the Coach layout is up */
  let tries = 0;
  (function wait() {
    const C = window.AwsajCoach;
    if (!(C && C.ready) && tries++ < 400) return setTimeout(wait, 50);
    if (!(C && C.ready) || !root.classList.contains('ly44')) return;
    P = window.AwsajPlayer; A = window.AwsajAplus;
    if (DIR && !document.querySelector('link[href*="home/fonts.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = new URL('../../home/fonts.css', DIR).href; document.head.appendChild(l); }
    buildTop(); buildBottom();
    A.ly({ penW: RAILW, shift: RAILW - 48 });
    C.frame();
    words(); syncView(); fitRow();
    if (A.railRender) A.railRender();
    // the pathway (seqbar.js) loads after: the names follow
    let n = 0; const t = setInterval(() => { words(); if ((window.AwsajSeq && window.AwsajSeq.ready) || ++n > 60) { clearInterval(t); words(); fitRow(); } }, 250);
    new MutationObserver(() => { syncView(); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    const pb = $('#partbar'); if (pb) new MutationObserver(() => requestAnimationFrame(fitRow)).observe(pb, { childList: true, subtree: true });
    setInterval(() => ringSheet(false), 400);
    try { if (localStorage.getItem(VK) === 'both' && (L.sheet || L.sheetHtml)) setTimeout(() => setView('both'), 400); } catch (e) { }
    M.ready = true;
    // wave 3 (Team Flow): the first-visit tour, the End of lesson card, the Lesson | Number Fluency switch
    if (DIR) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'flow.css'; document.head.appendChild(l);
      ['tour', 'exitcorrections', 'endlesson', 'nfswitch', 'twodays'].forEach(n => { const sc = document.createElement('script'); sc.src = DIR + n + '.js'; document.body.appendChild(sc); }); }
  })();
  Object.assign(M, { items: ITEMS, rect, open: openMap, close: closeMap, setView, view: curView });
})();
