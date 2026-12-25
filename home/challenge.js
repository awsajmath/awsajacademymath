/* The Challenge button beside the unit name (Tim, 25 Dec: "B: button beside the unit name"; pictures 11 and 12 in
   /mnt/project-files/challenge/). Every unit has one challenge task: an open task with more than one right answer, for early
   finishers on any day of the unit or for the whole class at its end. The button (home/pacing.js, data-challenge="<unit id>")
   opens this small pop-up: Paper (the student page), On the board (the slide in the paper player, with pens and tools) and Key
   (the teacher's answer guide). The tasks and lessons/challenge/index.json are made by lessons/_kit/challenge/build.py. */
(function () {
  'use strict';
  if (window.AwsajChallenge) return;
  const DIR = 'lessons/challenge/';
  const CSS = `
#chPop{position:fixed;z-index:100000;box-sizing:border-box;width:400px;max-width:calc(100vw - 16px);background:#fff;color:#1A1614;border:2.5px solid #1A1614;border-radius:12px;box-shadow:4px 4px 0 #1A1614;padding:14px;font-family:Lexend,'Segoe UI',system-ui,sans-serif}
#chPop .ch-h{display:flex;align-items:center;justify-content:space-between;gap:8px}
#chPop .ch-h b{font-size:17px;line-height:1.2;color:#4F3573}
#chPop .ch-x{width:32px;height:32px;flex:none;border:0;border-radius:8px;background:none;color:inherit;font-size:20px;line-height:1;cursor:pointer}
#chPop .ch-x:hover{background:#F1EBDD}
#chPop p{margin:6px 0 12px;font-size:16px;line-height:1.35}
#chPop .ch-r{display:flex;gap:8px}
#chPop .ch-r a{flex:1 1 auto;box-sizing:border-box;min-height:46px;display:flex;align-items:center;justify-content:center;padding:8px 12px;border:2px solid #1A1614;border-radius:9px;color:#fff;font-size:16px;font-weight:700;text-decoration:none;white-space:nowrap}
#chPop .ch-r a:hover{filter:brightness(1.15)}
#chPop small{display:block;margin-top:10px;font-size:13px;line-height:1.35;color:#4A433C}
#chPop a:focus-visible,#chPop button:focus-visible{outline:3px solid #1F5FA8;outline-offset:2px}`;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let pop = null, from = null, list = null;
  const load = () => list || (list = fetch(DIR + 'index.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(e => { list = null; throw e; }));
  function close(focus) { if (!pop) return; pop.remove(); pop = null; if (from) { from.setAttribute('aria-expanded', 'false'); if (focus) from.focus(); } from = null; }
  function place() {
    if (!pop || !from) return;
    const z = pop.offsetWidth ? pop.getBoundingClientRect().width / pop.offsetWidth : 1;      // A+ zooms the page: fixed places are in zoomed px
    const r = from.getBoundingClientRect(), w = pop.offsetWidth * z, h = pop.offsetHeight * z;
    if (!r.width || r.bottom < 0 || r.top > innerHeight) return close();
    const x = Math.max(8, Math.min(innerWidth - w - 8, r.right - w)), y = r.bottom + 8 + h <= innerHeight - 8 ? r.bottom + 8 : Math.max(8, r.top - h - 8);
    pop.style.left = x / z + 'px'; pop.style.top = y / z + 'px';
  }
  function open(b) {
    close(); const name = b.dataset.challengeName || '';
    if (!document.getElementById('chCss')) { const st = document.createElement('style'); st.id = 'chCss'; st.textContent = CSS; document.head.appendChild(st); }
    from = b; pop = document.createElement('div'); pop.id = 'chPop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Challenge task: ' + name);
    pop.innerHTML = `<div class="ch-h"><b>Challenge: ${esc(name)}</b><button type="button" class="ch-x" aria-label="Close">×</button></div><div class="ch-in"><p>Loading…</p></div>`;
    document.body.appendChild(pop); b.setAttribute('aria-expanded', 'true'); place();
    const me = pop, say = h => { if (pop === me) { me.querySelector('.ch-in').innerHTML = h; place(); } };
    load().then(L => {
      const t = L[b.dataset.challenge]; if (!t) return say('<p>This unit has no challenge task yet.</p>');
      const u = DIR + t[0], a = (h, c, n, tip) => `<a href="${esc(h)}" target="_blank" rel="noreferrer" style="background:${c}" title="${tip}">${n}</a>`;
      say(`<p>${esc(t[1])}</p><div class="ch-r">${a(u + '.pdf', '#2E7D32', 'Paper', 'The student page to print')}${a('lessons/paper/?src=' + u + '.json', '#1A1614', 'On the board', 'The task on the board, with pens and tools')}${a(u + '-key.pdf', '#5B3AA8', 'Key', 'The answer guide for the teacher')}</div><small>More than 1 right answer. Early finishers can come back to it for several days.</small>`);
      const f = me.querySelector('.ch-r a'); if (pop === me && f) f.focus({ preventScroll: true });
    }).catch(() => say('<p>The task did not load. Check the internet, then press Challenge again.</p>'));
  }
  addEventListener('click', e => {
    if (!e.target.closest) return;
    if (pop && pop.contains(e.target)) { if (e.target.closest('.ch-x')) close(true); return; }
    const b = e.target.closest('[data-challenge]');
    if (b) { e.preventDefault(); if (from === b) close(); else open(b); return; }
    close();
  }, true);
  addEventListener('keydown', e => { if (pop && e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(true); } }, true);
  addEventListener('scroll', place, true); addEventListener('resize', place);
  window.AwsajChallenge = { open, close };
})();
