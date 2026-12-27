/* Yesterday's homework from today's lesson (Tim, 23 Dec: "the homework check should be for the day before. Is there a quick
   link ... and then go straight back to today's lesson?"; mockup A: a button before Warm-up).
   In the lesson: "Yesterday's homework", first in the lesson parts (partbar.js draws it with button()). It is the homework of
   the lesson before this one on the class's own pathway (seqbar.js: the grade's pacing, or the strand on Intervention).
   It opens over the lesson, in a frame, so today's lesson stays as it is: the same slide, pen marks and clock.
   In the frame (?hwcheck=1): the same player, only its homework: the row has "Back to today's lesson", Back and Next stay
   on the homework's slides, and what belongs to a whole lesson (home, clock, finish, unit) is hidden (hwcheck.css).
   No button on the first lesson of a pathway. Settings has "Yesterday's homework" (Tim: on by default; localStorage
   awsajPlayer:hwcheck). Loaded by partbar.js. */
(function () {
  'use strict';
  if (window.AwsajHwCheck) return;
  const root = document.documentElement, A = window.AwsajHwCheck = { on: false, button: () => '' };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = n => (window.AwsajIcons && window.AwsajIcons.svg ? window.AwsajIcons.svg(n) : '');
  let up = null; try { up = window.parent !== window && window.parent.AwsajHwCheck || null; } catch (e) { }      // another site's frame (Google Site): no
  const redraw = () => window.AwsajParts && window.AwsajParts.render && window.AwsajParts.render();

  /* ---------------------------------------------------------------- in the frame: yesterday's homework */
  if (up && /[?&]hwcheck=1/.test(location.search)) {
    A.on = true; root.classList.add('hwcheck');
    A.button = () => `<button type="button" class="pb-hwback" data-hwback="1">${icon('chevron-left')}<span>Back to today’s lesson</span></button>` +
      `<span class="pb-hwt"><b>Yesterday’s homework</b><span class="pb-hwn"> · ${esc((window.LESSON || {}).title || '')}</span></span>`;
    A.click = () => up.close();
    // the place this lesson was left at stays as it was
    const kept = {}; try { Object.keys(localStorage).filter(k => /^lesson:.*:pos$/.test(k)).forEach(k => { kept[k] = localStorage.getItem(k); }); } catch (e) { }
    A.leave = () => { try { Object.keys(localStorage).filter(k => /^lesson:.*:pos$/.test(k)).forEach(k => { if (k in kept) localStorage.setItem(k, kept[k]); else localStorage.removeItem(k); }); } catch (e) { } };
    redraw();
    let n = 0;
    (function wait() {
      const P = window.AwsajPlayer;
      if (!(P && P.nav && P.slides && document.querySelector('#partbar .pb-hwback')) && n++ < 300) return setTimeout(wait, 50);
      const hw = P.slides.map((s, i) => s.dataset.sec === 'Homework' ? i : -1).filter(i => i >= 0);
      if (!hw.length) return up.ready();
      let was = hw[0];
      // Back on the first question and Next on the last one stay on the homework
      const stay = () => { const c = P.nav.cur(); if (hw.includes(c)) { was = c; return; } P.nav.go(c < hw[0] && was !== hw[0] ? hw[0] : was); };
      P.nav.go(hw[0]);
      const mo = new MutationObserver(stay); P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
      // the PDF view opens on the homework's page, and Back and Next stay on its problems too
      let wasQ = null;
      const stayPdf = () => { if (P.nav.mode() !== 'sheet') return; const q = P.nav.sheetQ(); if (!q) return;
        if (/^hw-/.test(q.q)) { wasQ = q; return; }
        const m = wasQ || (P.sheetMap || []).find(x => x.q === 'hw-1'); if (m) P.nav.sheet(m); };
      const sheet = document.getElementById('sheet');
      if (sheet) new MutationObserver(() => setTimeout(stayPdf, 0)).observe(sheet, { childList: true, subtree: true });
      up.ready();
    })();
    return;
  }

  /* ---------------------------------------------------------------- in the lesson: the button */
  // the lesson before this one on the pathway (an extra lesson of the calendar and assessments are passed over)
  function before() {
    const Q = window.AwsajSeq, S = Q && Q.ready && Q.seq(); if (!S) return null;
    const me = Q.href(S.cur).split('?')[0];
    for (let j = S.cur - 1; j >= 0; j--) { const x = S.items[j].it; if (x.k === 'l' && /-mixed-review-\d+\//.test(Q.href(j) || '')) return null;      // yesterday was a mixed review day: no homework
      if (x.k !== 'l' || x.o) continue;
      const u = Q.href(j); if (u && u.split('?')[0] !== me) return { u, title: (Q._L[x.l] || [])[1] || '' }; }
    return null;
  }
  let box = null, src = '';
  const isOn = () => { try { return localStorage.getItem('awsajPlayer:hwcheck') !== 'off'; } catch (e) { return true; } };
  A.button = () => { const b = isOn() && before(); return b ? `<button type="button" class="pb-hwy" data-hwy="1" title="Check yesterday’s homework: ${esc(b.title)}">${icon('check')}<span class="pb-hwl">Yesterday’s homework</span><span class="pb-hws">Yesterday’s HW</span></button>` : ''; };
  A.click = () => {
    const b = before(); if (!b) return;
    const u = b.u + (b.u.includes('?') ? '&' : '?') + 'hwcheck=1' + (location.search.match(/&?(?:layout|bar)=\w+/g) || []).map(x => '&' + x.replace(/^&/, '')).join('');
    if (!box) {
      box = document.createElement('div'); box.id = 'hwcheck'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Yesterday’s homework');
      box.innerHTML = '<div class="hwc-wait"><b>Opening yesterday’s homework</b><button type="button">Back to today’s lesson</button></div>';
      box.querySelector('button').addEventListener('click', () => A.close()); document.body.appendChild(box);
    }
    // the same frame again keeps the pen marks of the check
    if (src !== u) { src = u; box.classList.remove('ok'); const o = box.querySelector('iframe'); if (o) o.remove();
      const f = document.createElement('iframe'); f.title = 'Yesterday’s homework: ' + b.title; f.allow = 'fullscreen'; f.src = u; box.appendChild(f); }
    box.hidden = false; focusIn();
  };
  const focusIn = () => { const f = box && box.querySelector('iframe'); if (f && f.contentWindow) f.contentWindow.focus(); };
  A.ready = () => { if (!box) return; box.classList.add('ok'); if (!box.hidden) focusIn(); };
  A.close = () => { if (!box) return; const f = box.querySelector('iframe');
    try { const c = f && f.contentWindow.AwsajHwCheck; if (c && c.leave) c.leave(); } catch (e) { }
    box.hidden = true; window.focus(); const b = document.querySelector('.pb-hwy'); if (b) b.focus({ preventScroll: true }); if (document.activeElement) document.activeElement.blur(); };
  /* ---------------------------------------------------------------- Settings: on or off */
  function settings() {
    const col = document.querySelector('#apSet .cols > div'); if (!col || document.querySelector('#apSet [data-hwyset]')) return;
    const sec = document.createElement('div'); sec.className = 'sec';
    sec.innerHTML = '<h4>Homework check</h4><div class="ap-sw-row"><span><b>Yesterday’s homework</b><small>The button before Warm-up. It opens the homework of the lesson before this one.</small></span><button type="button" class="ap-tg" role="switch" data-hwyset aria-label="Yesterday’s homework"></button></div>';
    const b = sec.querySelector('button'), show = () => { b.classList.toggle('on', isOn()); b.setAttribute('aria-checked', String(isOn())); };
    b.onclick = e => { e.stopPropagation(); try { if (isOn()) localStorage.setItem('awsajPlayer:hwcheck', 'off'); else localStorage.removeItem('awsajPlayer:hwcheck'); } catch (x) { } show(); redraw(); };
    show(); col.appendChild(sec);
  }
  new MutationObserver(settings).observe(document.body, { childList: true, subtree: true });

  let n = 0; const t = setInterval(() => { if ((window.AwsajSeq && window.AwsajSeq.ready) || ++n > 80) { clearInterval(t); redraw(); } }, 250);
})();
