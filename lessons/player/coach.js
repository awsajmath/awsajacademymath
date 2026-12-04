/* The teacher screen, layout A "Coach panel" (Tim, 4 Dec; handoff/simplify/screen/A-pk4.png, SPED_ELL_DECISIONS
   "Teacher screen" and "Pacing timer"). Built on the A+ layout with the simple toolbar (html.aplus.sb):
   - top bar: Back, the lesson title (centered), Print;
   - the part bar (partbar.js) in its own row under it, full width;
   - the slide large on the left; the Guide panel on the right (A+ side deck: drag its edge to resize, the slide refits;
     its fold button folds it to a thin rail, one tap brings it back; A+ remembers both);
   - the 7-button toolbar at the bottom; its fold button folds it to a small "Buttons" handle (one tap brings it back);
   - no duplicate controls: no Contents, no "where am I" line, no slide counter on the toolbar (the part bar shows it);
   - the pacing timer at the foot of the Guide panel: this part ("We Do 5:48 of 10 min", a bar) and the whole lesson
     ("Lesson 24:10 of 45 min"), gently "on time / ahead / behind"; Plan sets which parts and minutes (defaults per
     grade); it folds to one line. Plan, folds and the toolbar state are remembered on this device (localStorage
     awsajPlayer:coach); the clock itself is kept per lesson for the day. */
(function () {
  'use strict';
  if (window.AwsajCoach) return;
  const root = document.documentElement;
  const C = window.AwsajCoach = {};
  const L = window.LESSON || {};
  const LSK = 'awsajPlayer:coach', LID = L.id || location.pathname;
  const ROW = 64, HDR = 64, BAR = 92;
  const PARTS = ['Warm-up', 'I Do', 'We Do', 'You Do', 'Exit'];
  // minutes per part, by grade (Tim: PK4 shorter)
  const DEF = { PK: [4, 5, 7, 6, 3], K: [5, 6, 8, 8, 3], G1: [5, 8, 10, 12, 5], G2: [5, 8, 10, 12, 5], G3: [5, 10, 10, 15, 5], G4: [5, 10, 10, 15, 5], G5: [5, 10, 10, 15, 5] };
  const grade = String(L.grade || '').toUpperCase().replace(/^PK.*/, 'PK');
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = n => window.AwsajIcons && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const get = () => { try { return JSON.parse(localStorage.getItem(LSK) || '{}') || {}; } catch (e) { return {}; } };
  const put = o => { try { localStorage.setItem(LSK, JSON.stringify(Object.assign(get(), o))); } catch (e) { } };
  const today = () => new Date().toISOString().slice(0, 10);

  let P, AP, st = get();
  function plan() {
    const per = (st.plan && st.plan[grade]) || {};
    const d = DEF[grade] || DEF.G3;
    return PARTS.map((n, i) => ({ name: n, min: per[n] && per[n].min > 0 ? +per[n].min : d[i], on: per[n] ? per[n].on !== false : true }));
  }

  /* ---------------------------------------------------------------- the frame */
  let row, handle, timer;
  function frame() {
    const folded = st.bar === 'folded';
    root.classList.toggle('coach-barfold', folded);
    if (AP && AP.frame) AP.frame(HDR + ROW, folded ? 0 : BAR);
    try { window.AwsajBar && window.AwsajBar.sync(); } catch (e) { }
  }
  function foldBar(v) { st.bar = v ? 'folded' : 'open'; put({ bar: st.bar }); frame(); }
  function placePartbar() {
    const pb = document.getElementById('partbar');
    if (pb && pb.parentElement !== row) row.appendChild(pb);
  }

  /* ---------------------------------------------------------------- the pacing timer */
  // the clock, per lesson, for today: ms per part and in all; it runs while a lesson part is on screen
  const CK = 'awsajPlayer:coachClock:' + LID;
  let clock = (() => { try { const c = JSON.parse(localStorage.getItem(CK) || 'null'); return c && c.day === today() ? c : null; } catch (e) { return null; } })() || { day: today(), all: 0, parts: {}, paused: false };
  const saveClock = () => { try { localStorage.setItem(CK, JSON.stringify(clock)); } catch (e) { } };
  function partNow() {
    try {
      if (P.nav.mode() !== 'slides') return null;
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
      clock.all += dt; clock.parts[pn] = (clock.parts[pn] || 0) + dt;
      tick.n = (tick.n || 0) + 1; if (tick.n % 5 === 0) saveClock();
    }
    drawTimer(pn);
  }
  function drawTimer(pn) {
    if (!timer) return;
    const pl = plan().filter(p => p.on), total = pl.reduce((a, p) => a + p.min, 0) * 60000;
    const cur = pl.find(p => p.name === pn);
    const foldT = st.timer === 'folded';
    timer.classList.toggle('folded', foldT);
    let pace = '', cls = 'ok';
    if (cur && clock.all >= 60000) {             // a pace only once the lesson has run a minute
      const before = pl.slice(0, pl.indexOf(cur)).reduce((a, p) => a + p.min, 0) * 60000;
      const pe = clock.parts[pn] || 0, pp = cur.min * 60000;
      const delta = (clock.all + Math.max(0, pp - pe)) - (before + pp);    // when this part ends at this pace vs the plan
      const m = Math.round(Math.abs(delta) / 60000);
      if (m < 1) pace = 'On time'; else if (delta > 0) { pace = m + ' min behind'; cls = 'behind'; } else { pace = m + ' min ahead'; cls = 'ahead'; }
    }
    const pe = cur ? clock.parts[pn] || 0 : 0, pp = cur ? cur.min * 60000 : 1;
    const head = `<button type="button" class="ct-fold" data-ct="fold" title="${foldT ? 'Show the timer' : 'Fold the timer'}" aria-label="${foldT ? 'Show the timer' : 'Fold the timer'}">${icon(foldT ? 'chevron-up' : 'chevron-down')}</button>`;
    if (foldT) {
      timer.innerHTML = `${icon('clock')}<span class="ct-one">${cur ? esc(pn) + ' ' + mmss(pe) : 'Lesson'} · ${mmss(clock.all)} of ${Math.round(total / 60000)} min</span>${pace ? `<span class="ct-pace ${cls}">${pace}</span>` : ''}${head}`;
      return;
    }
    timer.innerHTML = `<div class="ct-h">${icon('clock')}<b>${cur ? esc(pn) + ' timer' : 'Pacing timer'}</b>${pace ? `<span class="ct-pace ${cls}">${pace}</span>` : ''}` +
      `<span class="ct-sp"></span><button type="button" class="ct-b" data-ct="pause" title="${clock.paused ? 'Start the clock' : 'Pause the clock'}">${icon(clock.paused ? 'play' : 'pause')}<span>${clock.paused ? 'Start' : 'Pause'}</span></button>` +
      `<button type="button" class="ct-b" data-ct="plan" title="Plan: the parts and minutes for this lesson">${icon('settings')}<span>Plan</span></button>${head}</div>` +
      (cur ? `<div class="ct-part"><span class="ct-big">${mmss(pe)}</span> <span>of ${cur.min} min</span></div><div class="ct-track"><i style="width:${Math.min(100, 100 * pe / pp)}%"></i></div>`
        : `<div class="ct-part ct-idle">${pn ? esc(pn) + ' is not in the plan' : 'Starts at the warm-up'}</div>`) +
      `<div class="ct-all">Lesson <b>${mmss(clock.all)}</b> of ${Math.round(total / 60000)} min</div>`;
  }
  // Plan: which parts and how many minutes (per grade, remembered)
  let planBox;
  function openPlan() {
    if (!planBox) { planBox = document.createElement('div'); planBox.id = 'coachPlan'; planBox.setAttribute('role', 'dialog'); planBox.setAttribute('aria-label', 'Lesson plan'); document.body.appendChild(planBox); planBox.addEventListener('click', onPlan); planBox.addEventListener('input', onPlanInput); }
    const pl = plan();
    planBox.innerHTML = `<div class="cp-h"><b>Plan for this lesson</b><span>What you mean to go through, and the minutes for each part. ${esc(L.gradeName || grade)} default: ${(DEF[grade] || DEF.G3).reduce((a, b) => a + b, 0)} min.</span></div>` +
      pl.map(p => `<div class="cp-r${p.on ? '' : ' off'}" data-p="${esc(p.name)}"><label class="cp-on"><input type="checkbox" ${p.on ? 'checked' : ''} data-k="on"><span>${esc(p.name)}</span></label>` +
        `<button type="button" class="cp-pm" data-d="-1" aria-label="One minute less">−</button><input type="number" min="1" max="60" value="${p.min}" data-k="min" aria-label="${esc(p.name)} minutes"><span class="cp-u">min</span><button type="button" class="cp-pm" data-d="1" aria-label="One minute more">+</button></div>`).join('') +
      `<div class="cp-f"><span class="cp-tot">In all: <b>${pl.filter(p => p.on).reduce((a, p) => a + p.min, 0)} min</b></span><button type="button" data-cp="reset">Defaults</button><button type="button" data-cp="clock">Restart the clock</button><button type="button" class="go" data-cp="done">Done</button></div>`;
    planBox.hidden = false;
  }
  function setPart(name, o) {
    st = get(); const all = st.plan || {}; const g = all[grade] || {};
    const p = plan().find(x => x.name === name); g[name] = Object.assign({ min: p.min, on: p.on }, g[name] || {}, o);
    all[grade] = g; put({ plan: all }); st = get();
  }
  function onPlan(e) {
    const pm = e.target.closest('.cp-pm');
    if (pm) { const r = pm.closest('.cp-r'), p = plan().find(x => x.name === r.dataset.p); setPart(r.dataset.p, { min: Math.max(1, Math.min(60, p.min + +pm.dataset.d)) }); openPlan(); drawTimer(partNow()); return; }
    const b = e.target.closest('[data-cp]'); if (!b) return;
    if (b.dataset.cp === 'reset') { st = get(); const all = st.plan || {}; delete all[grade]; put({ plan: all }); st = get(); openPlan(); }
    else if (b.dataset.cp === 'clock') { clock = { day: today(), all: 0, parts: {}, paused: false }; saveClock(); }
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
    if (b.dataset.ct === 'fold') { st.timer = st.timer === 'folded' ? 'open' : 'folded'; put({ timer: st.timer }); root.classList.toggle('coach-timerfold', st.timer === 'folded'); }
    if (b.dataset.ct === 'pause') { clock.paused = !clock.paused; saveClock(); }
    if (b.dataset.ct === 'plan') return openPlan();
    drawTimer(partNow());
  }

  /* ---------------------------------------------------------------- start */
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer; AP = window.AwsajAplus;
    const ok = P && P.nav && AP && AP.ready && window.AwsajBar && window.AwsajBar.ready && document.getElementById('aphdr') && document.getElementById('apdeck');
    if (!ok && tries++ < 300) return setTimeout(wait, 50);
    if (!ok || !root.classList.contains('aplus') || !window.AwsajBar.on) return;
    root.classList.add('coach');
    row = document.createElement('div'); row.id = 'coachRow'; document.body.appendChild(row);
    placePartbar(); new MutationObserver(placePartbar).observe(document.getElementById('aphdr'), { childList: true });
    // the toolbar's fold button (on the bar) and its handle (when folded)
    handle = document.createElement('button'); handle.type = 'button'; handle.id = 'coachBarH'; handle.title = 'Show the buttons'; handle.setAttribute('aria-label', 'Show the buttons');
    handle.innerHTML = `${icon('chevron-up')}<span>Buttons</span>`; handle.onclick = () => foldBar(false); document.body.appendChild(handle);
    const addFold = () => { const bar = document.getElementById('sbar'); if (!bar || bar.querySelector('#coachBarF')) return;
      const f = document.createElement('button'); f.type = 'button'; f.id = 'coachBarF'; f.title = 'Fold the buttons away'; f.setAttribute('aria-label', 'Fold the buttons away');
      f.innerHTML = icon('chevron-down'); f.onclick = e => { e.stopPropagation(); foldBar(true); }; bar.appendChild(f); };
    addFold(); new MutationObserver(addFold).observe(document.getElementById('sbar'), { childList: true });
    // the pacing timer at the foot of the Guide panel
    timer = document.createElement('div'); timer.id = 'coachTimer'; timer.setAttribute('aria-label', 'Pacing timer');
    document.getElementById('apdeck').appendChild(timer); timer.addEventListener('click', onTimer);
    root.classList.toggle('coach-timerfold', st.timer === 'folded');
    frame();
    setInterval(tick, 1000); tick(); addEventListener('pagehide', saveClock);
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && planBox && !planBox.hidden) { planBox.hidden = true; e.stopPropagation(); } }, true);
    C.ready = true;
  })();
  Object.assign(C, { foldBar, plan, clock: () => clock, openPlan, frame });
})();
