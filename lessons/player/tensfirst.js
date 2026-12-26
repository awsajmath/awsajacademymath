/* "Say the tens first" (Tim, 25 Dec): Arabic says 45 as "five and forty", so some students write 54. A small box at the top of
   ELL access in the Support tab (guide3.js supFill calls add): a two-digit number from the problem on screen, how English and
   Arabic say it, and what to say when a student switches the digits. For the teacher only: the slide does not change.
   Where: Kindergarten to Grade 2 lessons, and every lesson opened on the Intervention pathway.
   Numbers: 21 to 99, not a whole ten and not 33 or 44. (English says 13 to 19 with the ones first too.)
   The Arabic words are only here, in ONES and TENS. */
(function () {
  'use strict';
  if (window.AwsajTensFirst) return;
  // On since 26 Dec (Tim). An Arabic reader has not checked the words yet. Set false to hide the box; ?tens=1 still shows it.
  const ON = true;
  // [Arabic, how to say it, English]
  const ONES = [, ['واحد', 'wahid', 'one'], ['اثنان', 'ithnan', 'two'], ['ثلاثة', 'thalatha', 'three'], ['أربعة', "arba'a", 'four'], ['خمسة', 'khamsa', 'five'],
    ['ستة', 'sitta', 'six'], ['سبعة', "sab'a", 'seven'], ['ثمانية', 'thamaniya', 'eight'], ['تسعة', "tis'a", 'nine']];
  const TENS = [, , ['عشرون', "'ishrun", 'twenty'], ['ثلاثون', 'thalathun', 'thirty'], ['أربعون', "arba'un", 'forty'], ['خمسون', 'khamsun', 'fifty'],
    ['ستون', 'sittun', 'sixty'], ['سبعون', "sab'un", 'seventy'], ['ثمانون', 'thamanun', 'eighty'], ['تسعون', "tis'un", 'ninety']];
  const get = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const slug = () => (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || '';
  // the lesson bar's pathway, read as classgrade.js and seqbar.js read it
  function intervention() {
    const m = (location.search + '&' + location.hash.replace('#', '&')).match(/[?&]pw=([^&]+)/);
    return m ? m[1] !== 'grade' : get('awsaj_pathway') === 'intervention';
  }
  const here = () => (ON || /[?&]tens=1/.test(location.search)) && (/^(k|g1|g2)-/.test(slug()) || (/^g[3-5]-/.test(slug()) && intervention()));

  // a two-digit number that stands alone: not part of 145, 4.5, 3:45, 3/45 or 45%
  const NUM = /(?<![\d.,:/])(?<!\d )[2-9][1-9](?![\d%])(?![.,:/]\d)(?! \d{3})/g;
  const good = t => (String(t || '').match(NUM) || []).find(n => n[0] !== n[1]) || '';
  // the first good number in an element's own words, piece by piece (so 5/8 in a stacked fraction is never 58)
  const SKIP = 'style, script, .bar, .badge, .sfrac, button, ';
  function find(el, skip) {
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) { const v = good(n.data); if (v && !n.parentElement.closest(SKIP + skip)) return v; }
    return '';
  }
  // the problem's own words, then its picture, then its answer
  function fromSlide(sec) {
    const each = (sel, f) => { for (const e of sec.querySelectorAll(sel)) { const v = f(e); if (v) return v; } return ''; };
    return each('.prompt', e => find(e, '.answer, [hidden]')) || find(sec, '.answer, [hidden]') ||
      each('.jbox[data-an]', e => good(e.dataset.an)) || each('.answer', e => find(e, '.none'));
  }
  function number() {
    const P = window.AwsajPlayer || {}, N = P.nav || {};
    if (N.mode && N.mode() !== 'slides') { const q = P.currentProblem && P.currentProblem(); return q ? good(q.text) : ''; }
    const sec = N.cur && (P.slides || [])[N.cur()];
    return sec ? fromSlide(sec) : '';
  }

  function css() {
    if (document.getElementById('tensFirstCss')) return;
    const st = document.createElement('style'); st.id = 'tensFirstCss';
    st.textContent = `
.tf1{display:grid;grid-template-columns:auto 1fr;gap:2px 14px;align-items:center;margin:0 0 10px;padding:8px 12px 9px;border:1.5px solid #1F5FA8;border-radius:10px;background:#fff;color:#1A1614}
.tf1-h{grid-column:1/-1;font-size:.86em;font-weight:800;color:#1A56A0}
.tf1-n{font:800 2.1em/1 Lexend,sans-serif;letter-spacing:.06em;text-align:center}
.tf1-n svg{display:block;width:100%;height:12px;margin-top:3px}
.tf1 p{margin:0;line-height:1.45}
.tf1 .tf1-say{grid-column:1/-1;margin-top:4px}
.tf1-ar{font-family:"Noto Naskh Arabic","Geeza Pro",Tahoma,Arial,sans-serif;font-size:1.12em;white-space:nowrap}
html.aplus[data-theme=dark] .tf1,html[data-look=dark] .tf1{background:#1b2433;color:#F2F5FA;border-color:#8FB8F0}
html.aplus[data-theme=dark] .tf1-h,html[data-look=dark] .tf1-h{color:#8FB8F0}`;
    document.head.appendChild(st);
  }
  function box(n) {
    const t = TENS[+n[0]], o = ONES[+n[1]], d = document.createElement('div'); d.className = 'tf1'; d.dataset.n = n;
    d.innerHTML = `<div class="tf1-h">Arabic speakers: say the tens first</div>
<div class="tf1-n">${n}<svg viewBox="0 0 48 12" fill="none" stroke="#1565C0" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h38M36 1.5 42.5 6 36 10.5"/></svg></div>
<div><p>English: <b>${t[2]}</b>-${o[2]}</p><p>Arabic says ${n[1]} and ${n[0]}0:<br><span class="tf1-ar" lang="ar" dir="rtl">${o[0]} و${t[0]}</span> <span class="tf1-tr">(${o[1]} wa ${t[1]})</span></p></div>
<p class="tf1-say">If a student writes ${n[1]}${n[0]}, say: “Tens first. Left to right.”</p>`;
    return d;
  }
  // SUP: the Support tab's page, just filled. True when the box is in it.
  function add(SUP) {
    if (!here()) return false;
    const n = number(), body = n && SUP.querySelector('.g3sec-ell .g3secb'); if (!body) return false;
    css(); body.prepend(box(n)); return true;
  }
  window.AwsajTensFirst = { add, number, good, here, box };
  if (window.AwsajGuide3) window.AwsajGuide3.sched();            // loaded after the Guide was drawn
})();
