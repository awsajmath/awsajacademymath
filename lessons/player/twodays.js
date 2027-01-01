/* The longest lessons can take 1 or 2 days (Tim, 25 Dec): a stop point after We Do. The calendar does not change.
   LIST = the lessons that need about 43 minutes or more without the warm-up (an estimate, not timed in a class).
   To add or take off a lesson, change LIST only. Used in three places:
   1) every lesson row (home/pacing.js, index.html MaLessonRow, lessons/intervention/pathway.js): the "1 or 2 days" chip;
   2) the lesson-parts row (partbar.js): the "Day 2 starts" flag before You Do. A tap goes to You Do;
   3) the lesson: Next after the last We Do slide opens the "Stop here today" card over You Do.
   Whole class lesson only: the Group lesson and the Catch-up lesson are already short. Nothing is saved.
   Loaded by index.html, pathway.js and coach.js. API: window.AwsajTwoDays = { has(slug), chip(slug), Chip(h, slug), flag(slide), open(), close() }. */
(function () {
  'use strict';
  if (window.AwsajTwoDays) return;
  const LIST = ['g3-add-two-4-digit-numbers-one-exchange', 'g3-find-the-rule-in-an-input-output-table', 'g3-multiply-by-1-and-0',
    'g4-add-whole-numbers-with-more-than-four-digits', 'g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model', 'g4-subtract-whole-numbers-with-more-than-four-digits',
    'g5-consolidation-of-arithmetic', 'g5-introduction-to-long-division', 'g5-long-division-with-remainders', 'g5-problem-solving-across-strands', 'g5-short-division'];
  const WORDS = '1 or 2 days', TIP = 'A long lesson. You can stop after We Do and start day 2 at You Do.';
  const here = (location.pathname.match(/\/lessons\/([^/]+)\/[^/]*$/) || [])[1] || '';
  const has = slug => LIST.includes(slug === undefined ? here : slug);
  const chip = slug => (has(slug || '') ? `<span class="two-d" title="${TIP}">${WORDS}</span>` : '');
  const Chip = (h, slug) => (has(slug || '') ? h('span', { key: 'two', className: 'two-d', title: TIP }, WORDS) : null);
  const flag = i => `<button type="button" class="two-flag" data-two-go="${i}" title="A stop point. Day 2 starts at You Do" aria-label="Day 2 starts here: go to You Do"><span>Day 2</span><span>starts</span></button>`;

  const css = document.createElement('style');
  css.textContent = `.two-d{display:inline-block;flex:none;padding:5px 9px;border-radius:7px;background:#1b1815;color:#f6c969;font:800 13px/1.1 Lexend,'Segoe UI',sans-serif;white-space:nowrap}
.pc-nar .pc-row:not(.open):not(.big) .two-d{display:none}
#partbar .two-flag{flex:none;align-self:stretch;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:0;padding:0 7px;border:0;border-radius:0;background:#1b1815;color:#f6c969;font:800 12px/1.15 Lexend,'Segoe UI',sans-serif;white-space:nowrap;cursor:pointer}
#coachRow:has(.two-flag) .fl-fw{display:none}
#partbar.ly-t7:has(.two-flag) .pb-chip{display:none}#partbar.ly-t7 .two-flag{padding:0 4px}#partbar.ly-t7:has(.two-flag) .pb-gb{padding:0 3px}
#partbar .two-flag:focus-visible,#twoStop button:focus-visible{outline:3px solid #1565C0;outline-offset:2px}
#twoStop{position:fixed;z-index:2400;display:flex;align-items:center;justify-content:center;padding:14px;box-sizing:border-box;background:rgba(26,22,20,.55)}
#twoStop[hidden]{display:none}
#twoStop .ts-in{box-sizing:border-box;width:100%;max-width:560px;padding:24px 26px;border:3px solid #1b1815;border-radius:14px;background:#fff;color:#1b1815;box-shadow:7px 7px 0 #1b1815;text-align:center;font-family:Lexend,'Segoe UI',sans-serif}
#twoStop h2{margin:0;font:800 30px/1.15 Lexend,'Segoe UI',sans-serif;color:#1b1815}
#twoStop p{margin:10px 0 18px;font-size:18px;line-height:1.4}
#twoStop .ts-b{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
#twoStop button{min-height:52px;padding:6px 22px;border:3px solid #1b1815;border-radius:10px;background:#fff;color:#1b1815;font:700 18px/1.2 Lexend,'Segoe UI',sans-serif;cursor:pointer}
#twoStop button.go{background:#f6c969}`;
  document.head.appendChild(css);

  const out = window.AwsajTwoDays = { LIST, has, chip, Chip, flag, open: () => { }, close: () => { }, isOpen: () => false };
  if (!window.LESSON || !has()) return;

  /* ---------------------------------------------------------------- inside the lesson */
  const $ = s => document.querySelector(s);
  const parts = () => (window.AwsajParts && window.AwsajParts.plan ? window.AwsajParts.plan() : []);
  const slideNow = () => [...document.querySelectorAll('#stage section')].findIndex(x => x.classList.contains('on'));
  const wholeClass = () => !(window.AwsajShort && window.AwsajShort.on()) && !(window.AwsajCatch && window.AwsajCatch.on) && !(window.AwsajHwCheck && window.AwsajHwCheck.on);
  let box = null, back = null;
  function place() {
    if (!box || box.hidden) return;
    const r = (s, k, d) => { const e = $(s), b = e && e.getBoundingClientRect(); return b && (b.width || b.height) ? b[k] : d; };
    const top = r('#coachRow', 'bottom', 110), left = r('#apPen', 'right', 72), bot = r('#lyBot', 'top', innerHeight - 56);
    let right = r('#apdeck', 'left', innerWidth); if (right - left < 420) right = innerWidth;
    Object.assign(box.style, { top: top + 'px', left: left + 'px', width: Math.max(300, right - left) + 'px', height: Math.max(260, bot - top) + 'px' });
  }
  const isOpen = () => !!(box && !box.hidden);
  function close() { if (!isOpen()) return; box.hidden = true; if (back && back.isConnected) back.focus({ preventScroll: true }); }
  function open() {
    if (!box) {
      box = document.createElement('div'); box.id = 'twoStop'; box.className = 'ap-ui';
      box.innerHTML = '<div class="ts-in" role="dialog" aria-labelledby="twoH" aria-describedby="twoP"><h2 id="twoH">Stop here today?</h2><p id="twoP">This lesson can take 2 days. Day 2 starts at You Do.</p>' +
        '<div class="ts-b"><button type="button" class="go" data-ts="end">Finish day 1</button><button type="button" data-ts="on">Keep going</button></div></div>';
      box.addEventListener('click', e => {
        const b = e.target.closest('[data-ts]'); if (!b) return;
        close(); if (b.dataset.ts === 'end') { const bk = $('#apBack'); if (bk) bk.click(); }
      });
      document.body.appendChild(box);
    }
    back = document.activeElement; box.hidden = false; place(); box.querySelector('.go').focus({ preventScroll: true });
  }
  Object.assign(out, { open, close, isOpen });

  // Next from the last We Do slide to You Do. The player has moved already, so the lesson opens at You Do on day 2
  function watch() {
    if (isOpen() || !wholeClass()) return;
    const p = parts(), we = p.find(x => x.name === 'We Do'), you = p.find(x => x.name === 'You Do'), from = slideNow();
    if (!we || !you || from !== we.idx[we.idx.length - 1]) return;
    setTimeout(() => { if (slideNow() === you.idx[0]) { open(); last = slideNow(); } }, 120);
  }
  // Next while the card is open: You Do 1 is already behind the card, so Next only closes it (it would pass You Do 1 by)
  let eat = false; const onNext = e => !!(e.target.closest && e.target.closest('#lyBot [data-sb="next"], #apNext'));
  addEventListener('pointerdown', e => { eat = isOpen() && onNext(e); if (eat) e.stopPropagation(); }, true);
  addEventListener('click', e => { if (!onNext(e) || !(eat || isOpen())) return; eat = false; close(); e.preventDefault(); e.stopImmediatePropagation(); }, true);
  document.addEventListener('click', e => { if (e.target.closest && e.target.closest('#lyBot [data-sb="next"], #apNext')) watch(); }, true);
  document.addEventListener('keydown', e => {
    const t = e.target; if (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable)) return;
    if (isOpen() && e.key === 'Escape') { close(); e.preventDefault(); e.stopPropagation(); return; }
    if (isOpen() && /^(ArrowRight|PageDown)$/.test(e.key)) { close(); e.preventDefault(); e.stopImmediatePropagation(); return; }
    if (/^(ArrowRight|PageDown)$/.test(e.key) && !e.ctrlKey && !e.metaKey && !e.altKey) watch();
  }, true);
  // Back, a part or a dot while the card is open: the teacher went on teaching
  let last = -1;
  setInterval(() => { const i = slideNow(); if (isOpen() && i !== last) close(); last = i; }, 300);
  addEventListener('resize', place);
  if (window.AwsajParts && window.AwsajParts.render) window.AwsajParts.render();   // the flag, when the row was drawn first
})();
