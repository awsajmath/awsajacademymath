/* The first-visit tour (wave 3, Team Flow; mockup ux-audit/mockups/24b-player-help.png, Option A, built on the new
   one-top-bar player). Four short tips in the site's black tip style (gold title, "2 of 4", Skip, Back, Next), each lighting
   up one part of the screen: 1 Move through the lesson, 2 Slides or PDF, 3 Pens and tools, 4 The Guide.
   It comes once per device, on the teacher's first lesson (localStorage awsajPlayer:tour = done), and "Replay the tour" in
   More brings it back. The parts are found the way How this works finds them (window.AwsajLayoutMap.rect on its items).
   Automated test browsers (navigator.webdriver) only get it with ?tour=1, so older test suites are not covered by it.
   Loaded by coach.js once the one-top-bar layout (ly44) is up. API: window.AwsajTour = { start(), stop() }. */
(function () {
  'use strict';
  if (window.AwsajTour) return;
  const $ = s => document.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const LSK = 'awsajPlayer:tour';
  // each tip lights up one or more of How this works' parts (AwsajLayoutMap items, by id), joined into one box
  const TIPS = [
    { t: 'Move through the lesson', d: 'Next and Back go slide by slide, problem by problem (← →). Tap a lesson part or a dot at the top to jump there.', parts: ['parts', 'nav'], at: 'stage' },
    { t: 'Slides or PDF', d: 'Slides go on the board. PDF is the student sheet: the same problems. Both shows them side by side. Switch any time.', parts: ['view'], at: 'below' },
    { t: 'Pens and tools', d: 'The pens on the left write on the slide or the sheet. Number Fluency, Resources, Print and More are at the top.', parts: ['rail', 'tools'], at: 'right' },
    { t: 'The Guide', d: 'What to say, ask and point to for each problem. Support has ELL and Tier 2-3 help. How this works shows every part.', parts: ['guide'], at: 'left' }
  ];
  let ov = null, k = 0;
  const M = () => window.AwsajLayoutMap;
  function box(tip) {
    const m = M(); if (!m || !m.items) return null;
    const rs = tip.parts.map(id => m.items.find(i => i.id === id)).filter(Boolean).map(i => m.rect(i)).filter(Boolean);
    return rs.length ? rs : null;   // two parts far apart (the parts row and the bottom bar): each one is lit
  }
  function draw() {
    const tip = TIPS[k], rs = box(tip) || [];
    const W0 = innerWidth, H0 = innerHeight, g = r => ({ x: Math.round(r.x - 4), y: Math.round(r.y - 4), w: Math.round(r.w + 8), h: Math.round(r.h + 8) });
    // one dim layer with a hole at each lit part (even-odd), and a gold outline round each
    const holes = `<svg class="ft-mask" width="${W0}" height="${H0}" aria-hidden="true"><path fill-rule="evenodd" d="M0 0H${W0}V${H0}H0Z${rs.map(r => { const q = g(r); return `M${q.x} ${q.y}h${q.w}v${q.h}h-${q.w}Z`; }).join('')}"/></svg>` +
      rs.map(r => { const q = g(r); return `<div class="ft-hole" style="left:${q.x}px;top:${q.y}px;width:${q.w}px;height:${q.h}px"></div>`; }).join('');
    ov.innerHTML = `${holes}<div class="ft-tip" role="dialog" aria-modal="true" aria-labelledby="ftT" aria-describedby="ftD">
      <div class="ft-k">First visit · a short tour</div><b id="ftT">${esc(tip.t)}</b><p id="ftD">${esc(tip.d)}</p>
      <div class="ft-f"><span class="ft-dots" aria-hidden="true">${TIPS.map((x, i) => `<i class="${i === k ? 'on' : i < k ? 'was' : ''}"></i>`).join('')}</span><span class="ft-n">${k + 1} of ${TIPS.length}</span>
      <button type="button" class="ft-skip" data-ft="skip">Skip</button>${k ? '<button type="button" class="ft-bk" data-ft="back">Back</button>' : ''}<button type="button" class="ft-nx" data-ft="next">${k === TIPS.length - 1 ? 'Done' : 'Next'}</button></div></div>`;
    ov.classList.toggle('ft-dim', !rs.length);
    // the tip card beside the lit part, kept on screen
    const c = ov.querySelector('.ft-tip'), cw = c.offsetWidth, ch = c.offsetHeight, W = innerWidth, H = innerHeight;
    const u = rs.reduce((a, r) => a ? { x: Math.min(a.x, r.x), y: Math.min(a.y, r.y), r: Math.max(a.r, r.x + r.w), b: Math.max(a.b, r.y + r.h) } : { x: r.x, y: r.y, r: r.x + r.w, b: r.y + r.h }, null) || { x: W / 2, y: H / 2, r: W / 2, b: H / 2 };
    let x = W / 2 - cw / 2, y = H / 2 - ch / 2;
    if (tip.at === 'below') { x = u.x; y = u.b + 16; }
    else if (tip.at === 'right') { const r0 = rs[0]; x = r0.x + r0.w + 16; y = r0.y + 140; }
    else if (tip.at === 'left') { x = u.x - cw - 16; y = u.y + 60; }
    else if (tip.at === 'stage') { const F = window.AwsajAplus && window.AwsajAplus.freeRect ? window.AwsajAplus.freeRect() : null; if (F) { x = F.x + F.w / 2 - cw / 2; y = F.y + F.h / 2 - ch / 2; } }
    c.style.left = Math.round(Math.max(10, Math.min(W - cw - 10, x))) + 'px';
    c.style.top = Math.round(Math.max(10, Math.min(H - ch - 10, y))) + 'px';
    const nx = c.querySelector('.ft-nx'); if (nx) nx.focus({ preventScroll: true });
  }
  function start() {
    const m = M(); if (!m || !m.ready) return false;
    const B = window.AwsajBar; if (B && B.open) B.open(false);
    if (m.close && $('#lyMap') && !$('#lyMap').hidden) m.close();
    if (!ov) {
      ov = document.createElement('div'); ov.id = 'flTour'; ov.className = 'fl-tour ap-ui';
      ov.addEventListener('click', e => { const b = e.target.closest('[data-ft]'); if (!b) return; const a = b.dataset.ft;
        if (a === 'skip') stop(); else if (a === 'back') { k = Math.max(0, k - 1); draw(); } else if (k >= TIPS.length - 1) stop(); else { k++; draw(); } });
      document.body.appendChild(ov);
    }
    k = 0; ov.hidden = false; draw();
    return true;
  }
  function stop() { if (ov) ov.hidden = true; try { localStorage.setItem(LSK, 'done'); } catch (e) { } }
  const on = () => !!(ov && !ov.hidden);
  document.addEventListener('keydown', e => {
    if (!on()) return;
    if (e.key === 'Escape') stop();
    else if (e.key === 'ArrowRight' || e.key === 'Enter') { if (e.target && e.target.closest && e.target.closest('[data-ft]') && e.key === 'Enter') return; if (k >= TIPS.length - 1) stop(); else { k++; draw(); } }
    else if (e.key === 'ArrowLeft') { k = Math.max(0, k - 1); draw(); }
    else return;
    e.preventDefault(); e.stopPropagation();
  }, true);
  addEventListener('resize', () => { if (on()) draw(); });
  window.AwsajTour = { start, stop, on };

  // More: "Replay the tour"
  const addMore = () => { const B = window.AwsajBar; if (!B || !B.add) return false;
    B.add({ id: 'tour', g: 'Other', label: 'Replay the tour', ic: 'circle-help', title: 'Replay the tour: 4 short tips about this screen', run: () => start(), avail: () => true }); return true; };
  // once per device, on the first lesson; test browsers only with ?tour=1
  let n = 0;
  (function wait() {
    const m = M();
    if (!(m && m.ready)) { if (n++ < 200) setTimeout(wait, 100); return; }
    addMore();
    let seen = true; try { seen = localStorage.getItem(LSK) === 'done'; } catch (e) { }
    const ask = /[?&]tour=1(&|$)/.test(location.search);
    if (ask || (!seen && !navigator.webdriver)) setTimeout(() => { const N = window.AwsajNF; if (!(N && N.isOpen && N.isOpen())) start(); }, ask ? 300 : 1400);
  })();
})();
