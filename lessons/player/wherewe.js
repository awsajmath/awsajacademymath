/* "Start the lesson" note in the PDF (sheet) view (M15, Tim; mockup m15-pdf-note.png).
   Every lesson has a Title slide and a "Where we are" slide (lessons/_kit/where_we_are.py) before the lesson proper. A
   teacher who teaches from the PDF never sees them, so the first time the focus reaches a problem after the warm-up
   (the first Check / Learn / I Do problem on the sheet), a card drops over the top of the sheet:
     ⭐ Start the lesson: title and Where we are   ·   2 slides before I Do. Show them to the class first.
     two small pictures of the slides   ·   ▶ Show intro   ·   Skip
   Show intro opens the two slides big (Back / Next / Close, like the You Do pop-up; arrow keys, Esc); Close goes back to
   the same place on the PDF (the sheet is never left). Once per lesson load: remembered for the tab in sessionStorage
   (awsajWhere:<path>). The card sits over the sheet's top edge, not over the problem in focus, and goes on Skip or Show
   intro. Nothing happens on a page without the two slides. */
(function () {
  'use strict';
  if (window.AwsajWhere) return;
  const W = window.AwsajWhere = {};
  const KEY = 'awsajWhere:' + location.pathname;
  const seen = () => { try { return sessionStorage.getItem(KEY) === '1'; } catch (e) { return false; } };
  const remember = () => { try { sessionStorage.setItem(KEY, '1'); } catch (e) { } };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = (n, t) => (window.AwsajIcons && window.AwsajIcons.has && window.AwsajIcons.has(n) ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '') + (t ? `<span>${esc(t)}</span>` : '');

  const CSS = `
#wwnote{position:fixed;z-index:60;display:flex;align-items:center;gap:16px;background:#fff;border:3px solid #1F4E8C;border-radius:16px;
  box-shadow:0 10px 30px rgba(0,0,0,.35);padding:12px 16px 12px 14px;font-family:Lexend,Andika,sans-serif;max-width:calc(100vw - 24px);box-sizing:border-box}
#wwnote[hidden],#wwbig[hidden]{display:none}
#wwnote.narrow .wwn-ths,#wwnote.narrow .wwn-star{display:none}#wwnote.narrow .wwn-h br{display:none}#wwnote.narrow .wwn-h{font-size:18px}
#wwnote .wwn-star{font-size:40px;line-height:1;flex:none}
#wwnote .wwn-t{flex:1 1 auto;min-width:170px}
#wwnote .wwn-h{font:700 21px/1.2 Lexend,sans-serif;color:#1F4E8C}
#wwnote .wwn-s{font:400 15px/1.3 Andika,sans-serif;color:#333;margin-top:4px}
#wwnote .wwn-ths{display:flex;gap:8px;flex:none}
#wwnote .wwn-th{width:112px;height:63px;border:1.5px solid #bbb;border-radius:4px;overflow:hidden;position:relative;background:#fff;cursor:pointer;padding:0}
#wwnote .wwn-b{display:flex;flex-direction:column;gap:8px;flex:none}
#wwnote button.wwn-go{font:700 17px Lexend,sans-serif;background:#1F4E8C;color:#fff;border:0;border-radius:12px;padding:9px 16px;cursor:pointer;display:flex;align-items:center;gap:6px;justify-content:center}
#wwnote button.wwn-skip{font:700 15px Lexend,sans-serif;background:#fff;color:#333;border:2px solid #999;border-radius:12px;padding:6px 16px;cursor:pointer}
#wwnote button:hover{filter:brightness(1.08)}#wwnote button.wwn-skip:hover{background:#f2f2f2}
#wwnote .lu{width:18px;height:18px}
.wwn-st{position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0;background:#fff;overflow:hidden;pointer-events:none}
.wwn-st>section{display:block!important}
#wwbig{position:fixed;inset:0;z-index:70;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center}
#wwbig .wwb-box{background:#fff;border:8px solid #FFC400;border-radius:22px;overflow:hidden;box-shadow:0 0 40px rgba(255,196,0,.6);display:flex;flex-direction:column}
#wwbig .wwb-h{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#1F4E8C;color:#fff;height:64px;padding:0 12px 0 22px;font:700 26px Lexend,Andika,sans-serif;flex:none}
#wwbig .wwb-n{display:flex;gap:10px}
#wwbig .wwb-n button{font:700 22px Lexend,Andika,sans-serif;border:0;border-radius:12px;height:48px;padding:0 18px;cursor:pointer;display:flex;align-items:center;gap:6px}
#wwbig .wwb-p,#wwbig .wwb-f{background:#FFC400;color:#111}#wwbig .wwb-x{background:#fff;color:#1F4E8C}
#wwbig .wwb-n button:disabled{opacity:.4;cursor:default}
#wwbig .wwb-n button:not(:disabled):hover{filter:brightness(1.07)}
#wwbig .wwb-v{position:relative;overflow:hidden;flex:none}
#wwbig .lu{width:24px;height:24px}`;

  function stageOf(sec, w) {          // a copy of a slide at width w (the 1600 x 900 slide, scaled)
    const st = document.createElement('div'); st.className = 'wwn-st'; st.style.transform = `scale(${w / 1600})`;
    const c = sec.cloneNode(true); c.classList.add('on'); c.classList.remove('fillsec'); st.appendChild(c); return st;
  }

  function start() {
    const P = window.AwsajPlayer, N = P && P.nav;
    if (!N || !N.mode || !N.sheetQ) return false;
    const secs = [...document.querySelectorAll('#stage > section')];
    const title = secs.find(s => s.dataset.sec === 'Title'), where = secs.find(s => s.dataset.sec === 'Where we are');
    if (!title || !where) return true;                           // not a lesson with the two slides: nothing to do
    const two = [title, where];
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

    /* ---------- the big view: the two slides, Back / Next / Close ---------- */
    let big = null, at = 0;
    function bigShow(k) {
      at = Math.max(0, Math.min(two.length - 1, k));
      const vw = innerWidth * 0.92, vh = innerHeight * 0.92 - 64 - 16;
      const w = Math.floor(Math.min(vw, vh * 16 / 9)), h = Math.round(w * 9 / 16);
      const v = big.querySelector('.wwb-v'); v.style.width = w + 'px'; v.style.height = h + 'px';
      v.replaceChildren(stageOf(two[at], w));
      big.querySelector('.wwb-t').textContent = `Start the lesson · ${at === 0 ? 'Title' : 'Where we are'} (${at + 1} of ${two.length})`;
      big.querySelector('.wwb-p').disabled = at === 0; big.querySelector('.wwb-f').disabled = at === two.length - 1;
    }
    function bigOpen() {
      if (!big) {
        big = document.createElement('div'); big.id = 'wwbig'; big.hidden = true; big.setAttribute('role', 'dialog'); big.setAttribute('aria-label', 'Start the lesson');
        big.innerHTML = `<div class="wwb-box"><div class="wwb-h"><span class="wwb-t"></span><span class="wwb-n">` +
          `<button type="button" class="wwb-p" title="Back (←)">${icon('chevron-left', 'Back')}</button>` +
          `<button type="button" class="wwb-f" title="Next (→)"><span>Next</span>${icon('chevron-right')}</button>` +
          `<button type="button" class="wwb-x" title="Close (Esc)">${icon('x', 'Close')}</button></span></div><div class="wwb-v"></div></div>`;
        document.body.appendChild(big);
        big.querySelector('.wwb-p').onclick = () => bigShow(at - 1);
        big.querySelector('.wwb-f').onclick = () => bigShow(at + 1);
        big.querySelector('.wwb-x').onclick = bigClose;
        big.addEventListener('click', e => { if (e.target === big) bigClose(); });
        addEventListener('resize', () => { if (!big.hidden) bigShow(at); });
      }
      big.hidden = false; bigShow(0); big.querySelector('.wwb-f').focus();
    }
    function bigClose() { if (big) big.hidden = true; }
    // the keys go to the big view while it is open (not to the player's own keys behind it)
    addEventListener('keydown', e => {
      if (!big || big.hidden || document.querySelector('#fbm.open')) return;   // the Feedback form is over it
      const k = e.key;
      if (k === 'Escape') bigClose(); else if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ') bigShow(at + 1);
      else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp') bigShow(at - 1); else if (k !== 'Tab') return;
      if (k !== 'Tab') { e.preventDefault(); e.stopImmediatePropagation(); }
    }, true);
    W.open = bigOpen; W.close = bigClose;

    /* ---------- the note ---------- */
    let note = null;
    function place() {                // over the top of the sheet (its header), centred on the sheet column
      const sh = document.getElementById('sheet'); if (!note || !sh) return;
      const r = sh.getBoundingClientRect(), w = Math.min(note.classList.contains('narrow') ? 9999 : note.scrollWidth, r.width - 16);
      note.style.width = w + 'px'; note.classList.toggle('narrow', w < 600);      // Both: a narrow sheet has room for the words and the 2 buttons only
      note.style.left = Math.max(8, r.left + (r.width - w) / 2) + 'px'; note.style.top = (r.top + 8) + 'px';
    }
    function noteClose() { if (note) note.hidden = true; removeEventListener('resize', place); }
    function noteShow() {
      remember();
      note = document.createElement('div'); note.id = 'wwnote'; note.setAttribute('role', 'dialog'); note.setAttribute('aria-label', 'Start the lesson');
      note.innerHTML = `<div class="wwn-star" aria-hidden="true">⭐</div><div class="wwn-t"><div class="wwn-h">Start the lesson: <br>title and Where we are</div>` +
        `<div class="wwn-s">2 slides before I Do. Show them to the class first.</div></div><div class="wwn-ths"></div>` +
        `<div class="wwn-b"><button type="button" class="wwn-go">▶ Show intro</button><button type="button" class="wwn-skip">Skip</button></div>`;
      const ths = note.querySelector('.wwn-ths');
      two.forEach((s, k) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'wwn-th';
        b.title = k ? 'Where we are' : 'Title'; b.setAttribute('aria-label', 'Show the ' + b.title + ' slide');
        b.appendChild(stageOf(s, 112)); b.onclick = () => { noteClose(); bigOpen(); bigShow(k); }; ths.appendChild(b); });
      note.querySelector('.wwn-go').onclick = () => { noteClose(); bigOpen(); };
      note.querySelector('.wwn-skip').onclick = noteClose;
      document.body.appendChild(note); place(); addEventListener('resize', place);
      W.note = note;
    }
    W.show = () => { if (!note || note.hidden) noteShow(); };
    // the first problem after the warm-up: any sheet problem whose key is not a warm-up one (warm, warm-0 .. warm-3)
    const lessonQ = q => !!q && !!q.q && !/^(warm|mastery|mchart)(-|$)/.test(q.q);      // Mastery Practice comes after the lesson: no intro there
    const tick = () => {
      if (seen()) { clearInterval(timer); return; }
      let m = '', q = null; try { m = N.mode(); q = N.sheetQ(); } catch (e) { return; }
      // the slides are past the two already (a later slide is open, then PDF or Both is pressed): the lesson has started, no note
      if (m !== 'sheet') { if (N.cur() >= secs.indexOf(where)) { remember(); clearInterval(timer); } return; }
      if (lessonQ(q)) { clearInterval(timer); noteShow(); }
    };
    const timer = setInterval(tick, 300);
    // leaving the PDF view closes the note (it belongs to the sheet)
    addEventListener('click', () => { setTimeout(() => { try { if (note && !note.hidden && N.mode() !== 'sheet') noteClose(); } catch (e) { } }, 0); }, true);
    return true;
  }
  // the player builds AwsajPlayer.nav as it starts: wait for it
  let tries = 0;
  (function wait() { if (start() || ++tries > 100) return; setTimeout(wait, 100); })();
})();
