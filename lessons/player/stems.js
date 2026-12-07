/* Stems on the slide (Tim, 4 Dec, Simplify item 9; mockup handoff/simplify/09-stems.png).
   - "I can" under the slide title: the lesson's objective (its studentIntro "In this lesson we will ..."; else the Title
     slide's "I can"), small, the same place and style in every grade.
   - "Say it" strip at the bottom: the general stem "I know ___ because ___." and this problem's stem from the Guide's
     ELL access box (the quoted frame with a blank, e.g. “The tens digit goes up by ___.”).
   Both sit in one layer over the slide (#stemLayer, no taps: the pens draw through it). The slide's fill area
   (player.js fillSlide) is told to leave their room (CSS variables on the section), so the problem still fills, large
   and centered, the rest of the slide. Grid slides (warm-up, check and exit boxes) keep their whole space: no stems.
   Two switches in More (each can be pinned to the toolbar): "I can" line (on by default) and "Say it" strip (on by default
   when My class has the ELL group, else off); once a teacher sets one, it is remembered on this device (localStorage
   awsajPlayer:stemsIcan / stemsSay). Automated test browsers keep both off unless the URL asks for ?stems=1. */
(function () {
  'use strict';
  if (window.AwsajStems) return;
  const root = document.documentElement, LSK = 'awsajPlayer:stems';
  // two switches (Tim, 4 Dec): "I can" and "Say it". ?stems=1 / ?stems=0 sets both (tests).
  // I can: on by default. Say it: on by default when My class has the ELL group (awsaj_class.groups has "ell"), else off,
  // until the teacher sets it; then the teacher's choice is remembered. Automated browsers: both off unless ?stems=1.
  const LSI = 'awsajPlayer:stemsIcan', LSS = 'awsajPlayer:stemsSay';
  const lsGet = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
  const hasEll = () => { try { const c = JSON.parse(localStorage.getItem('awsaj_class') || 'null'); return !!(c && Array.isArray(c.groups) && c.groups.includes('ell')); } catch (e) { return false; } };
  const Q = (location.search.match(/[?&]stems=(\w+)/) || [])[1];
  const WD = navigator.webdriver && Q !== 'auto';     // ?stems=auto: the teacher defaults, choices cleared (tests)
  (() => { const q = Q;
    if (q === 'auto') { try { localStorage.removeItem(LSI); localStorage.removeItem(LSS); localStorage.removeItem(LSK); } catch (e) { } return; }
    if (q) { const v = q === '0' || q === 'off' ? 'off' : 'on'; lsSet(LSI, v); lsSet(LSS, v); }
    const old = lsGet(LSK); if (old && !lsGet(LSI)) lsSet(LSI, old); })();          // the one switch before: keeps its I can choice
  let icanOn = (() => { const v = lsGet(LSI); return v ? v === 'on' : !WD; })();
  let sayOn = (() => { const v = lsGet(LSS); return v ? v === 'on' : !WD && hasEll(); })();
  let on = icanOn || sayOn;
  const S = window.AwsajStems = { on: () => on, ican: () => icanOn, say: () => sayOn };
  const L = window.LESSON || {};
  const CELLS = '.w4grid > .wcell, .agrid > .acell, .cgrid > .ccell, .egrid > .ecell';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // ___ (any run of 2+ underscores) -> a blank to say aloud
  const blanks = s => esc(s).replace(/_{2,}/g, '<span class="st-blank"></span>');
  const GEN = 'I know ___ because ___.';
  const GEO = { gap: 8, ican: 46, sayH: 74, sayB: 14 };      // slide px (1600 x 900)

  // the lesson's objective (studentIntro: "In this lesson we will find the heavier one and the lighter one." -> "find the
  // heavier one and the lighter one"), so it never contradicts a slide (the Title slide's line can name one side only:
  // "I can find the heavier one." over "Which is lighter?"); else the Title slide's "I can"
  function ican() {
    const si = String(L.studentIntro || L.student_intro || '').replace(/<[^>]+>/g, '').trim().split(/(?<=[.!?])\s/)[0];
    const m = si.match(/^\W*in this lesson,? we (?:will|are going to) (.+?)[.!]?\W*$/i);
    if (m) return m[1].trim();
    const t = document.querySelector('#stage section[data-sec="Title"] .ican');
    let s = (t && t.textContent.trim()) || L.ican || L.iCan || '';
    return s.replace(/^\s*I can\s*/i, '').trim();
  }
  // this slide's ELL frame: the quoted line with a blank in the "ELL access" part of its Guide note
  function ellStem(i, pick) {
    const raw = (L.guideSlides || [])[i] || ''; if (!raw) return '';
    const box = document.createElement('div'); box.innerHTML = raw;
    const qs = box.querySelectorAll('.gq'); const host = qs.length ? (qs[Math.max(0, pick)] || qs[0]) : box;
    const out = [];
    [...host.querySelectorAll('h4, h5, .gsub, b, strong')].filter(h => /^\s*ell/i.test(h.textContent)).forEach(h => {
      let n = h.tagName === 'H4' || h.tagName === 'H5' ? h.nextElementSibling : h.parentElement;
      for (let k = 0; n && k < 3 && !/^H[45]$/.test(n.tagName); k++, n = n.nextElementSibling) out.push(n.textContent);
    });
    const txt = out.join(' ');
    const quotes = [...txt.matchAll(/[“"]([^”"]{3,120})[”"]/g)].map(m => m[1].trim());
    const q = quotes.find(x => /_{2,}/.test(x)) || '';          // a frame with a blank only: a full sentence can give the answer away
    return q && q.replace(/\s+/g, ' ') !== GEN ? q : '';
  }

  let layer, P;
  const cur = () => { try { return P.nav.cur(); } catch (e) { return 0; } };
  const secOn = () => (P && P.slides && P.slides[cur()]) || document.querySelector('#stage section.on');
  const usable = sec => sec && sec.dataset.sec !== 'Title' && !sec.querySelector(CELLS) && document.body.classList.contains('fill');
  // the title bar's bottom (slide px); a hidden slide is shown for a moment, unseen, to measure it (as player.js does)
  function barBottom(sec) {
    const bar = sec.querySelector(':scope > .bar'); if (!bar) return 20;
    if (bar.offsetHeight) return bar.offsetTop + bar.offsetHeight;
    const css = sec.style.cssText;
    sec.style.cssText = css + ';display:block!important;visibility:hidden!important';
    const v = bar.offsetTop + bar.offsetHeight; sec.style.cssText = css;
    if (v) return v;
    // the whole stage is hidden (the lesson opened in the PDF view): no layout to measure, so read the bar's own CSS
    // (Tim, 6 Dec: on "Explore length" the I can line then sat on the first vocab card, its room reserved for a 20 px bar)
    const cb = getComputedStyle(bar), cs = getComputedStyle(sec);
    return (parseFloat(cs.paddingTop) || 0) + (parseFloat(cb.marginTop) || 0) + (parseFloat(cb.height) || 0) || 20;
  }
  const topFor = bb => (icanOn ? bb + GEO.gap + GEO.ican + 8 : bb + 14) + 'px';
  // every slide that takes stems leaves their room (set before it is filled, so the fill counts it)
  function reserve() {
    (P.slides || []).forEach(sec => {
      const u = on && usable(sec);
      sec.classList.toggle('st', !!u);
      if (!u) { sec.style.removeProperty('--st-top'); sec.style.removeProperty('--st-bot'); return; }
      const bb = barBottom(sec);
      sec.style.setProperty('--st-top', topFor(bb));     // off: the fill's own top / bottom
      sec.style.setProperty('--st-bot', (sayOn ? GEO.sayB + GEO.sayH + 12 : 14) + 'px');
    });
  }
  function draw() {
    if (!layer) return;
    const sec = secOn(), mode = P && P.nav ? P.nav.mode() : 'slides';
    if (!on || mode !== 'slides' || !usable(sec)) { layer.hidden = true; return; }
    const bb = barBottom(sec);
    // the room is the line's own: if it was set aside for another bar height (measured while the slides were hidden),
    // set it again from the bar as drawn and fill the slide again, so the content starts below the line
    if (sec.classList.contains('st') && sec.style.getPropertyValue('--st-top') !== topFor(bb)) { sec.style.setProperty('--st-top', topFor(bb)); try { P.show(cur()); } catch (e) { } }
    const side = sec.querySelector(':scope > .badge.pb') ? 110 : 50;
    const ic = ican(), st = ellStem(cur(), P.pick ? P.pick() : -1);
    layer.hidden = false;
    layer.innerHTML = (ic && icanOn ? `<div class="st-ican" style="top:${bb + GEO.gap}px;left:${side}px;right:50px;height:${GEO.ican}px"><b>I can</b><span>${esc(ic)}</span></div>` : '') +
      (sayOn ? `<div class="st-say" style="bottom:${GEO.sayB}px;left:50px;right:50px;height:${GEO.sayH}px"><b>Say it</b><span class="st-gen">${blanks(GEN)}</span>` +
      (st ? `<span class="st-own">${blanks(st)}</span>` : '') + '</div>' : '');
  }
  function refill() { reserve(); try { P.show(cur()); } catch (e) { } draw(); }
  function set(which, v) {
    if (which === 'ican') { icanOn = !!v; lsSet(LSI, icanOn ? 'on' : 'off'); } else { sayOn = !!v; lsSet(LSS, sayOn ? 'on' : 'off'); }
    on = icanOn || sayOn;
    root.classList.toggle('stems', on); refill();
    if (P && P.nav) P.nav.toast(which === 'ican' ? (icanOn ? '"I can" is on the slides.' : '"I can" is off.') : (sayOn ? '"Say it" is on the slides.' : '"Say it" is off.'));
  }
  Object.assign(S, { set, toggleIcan: () => set('ican', !icanOn), toggleSay: () => set('say', !sayOn), draw });

  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav && P.slides && document.getElementById('stage')) && tries++ < 200) return setTimeout(wait, 50);
    if (!P || !P.nav) return;
    root.classList.toggle('stems', on);
    layer = document.createElement('div'); layer.id = 'stemLayer'; layer.setAttribute('aria-live', 'polite'); layer.hidden = true;
    document.getElementById('stage').appendChild(layer);
    if (on) refill(); else draw();
    // a new slide or a new picked problem: draw again
    const mo = new MutationObserver(() => draw());
    P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    document.addEventListener('click', () => setTimeout(draw, 30), true);
    document.addEventListener('keyup', () => setTimeout(draw, 30));
    // More > Stems (simplebar.js)
    const add = () => { if (!window.AwsajBar) return;
      window.AwsajBar.add({ id: 'ican', g: 'Lesson', label: '"I can" line', ic: 'notepad-text', title: '"I can" under the slide title: show or hide', run: () => S.toggleIcan(), active: () => icanOn, avail: () => true });
      window.AwsajBar.add({ id: 'sayit', g: 'Lesson', label: '"Say it" strip', ic: 'message-square', title: '"Say it" sentence stems at the bottom of the slide: show or hide', run: () => S.toggleSay(), active: () => sayOn, avail: () => true }); };
    if (window.AwsajBar) add(); else setTimeout(add, 1500);
  })();
})();
