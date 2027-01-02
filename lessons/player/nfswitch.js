/* The Lesson | Number Fluency switch (wave 3, Team Flow; mockup ux-audit/mockups/45-number-fluency-in-lesson.png, Option B).
   A two-part switch in the lesson top bar, after Back (group "Show"), in place of the Number Fluency tool button:
   - Lesson: the lesson screen as it was. Number Fluency: the Number Fluency panel (numfluency.js) under the top bar, in
     place of the lesson parts, pens and Guide.
   - Flip any time. The slide never moves (the lesson stays under the panel). A running round pauses when the teacher
     flips to Lesson and goes on when they flip back (AwsajNF.away); nothing is reset.
   - The round's end card gets a gold "Back to the lesson" (the same slide is waiting) that points to the switch.
   - The Number Fluency side opens on a "Today" view (AwsajNFDoors.html, drawn inside the panel by numfluency.js): one gold
     Start with today's choices, and Print practice and Follow the ladder as smaller doors. The other tabs stay as they were.
   Loaded by coach.js once the one-top-bar layout (ly44) is up. API: window.AwsajNFSwitch = { flip('lesson'|'nf'), side() }. */
(function () {
  'use strict';
  if (window.AwsajNFSwitch) return;
  const root = document.documentElement;
  const $ = s => document.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const ICO = {
    book: '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
    zap: '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
    left: '<path d="m15 18-6-6 6-6"/>'
  };
  const svg = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICO[n]}</svg>`;
  const NF = () => window.AwsajNF;
  let sw = null;

  function side() { const N = NF(); return N && N.isOpen && N.isOpen() && !(N.isAway && N.isAway()) ? 'nf' : 'lesson'; }
  function sync() {
    if (!sw) return; const s = side();
    sw.querySelectorAll('[data-sw]').forEach(b => { const on = b.dataset.sw === s; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
    root.classList.toggle('fl-nfon', s === 'nf');
  }
  function slideWord() {
    const c = (($('#lyBot .sb-count, #count') || {}).textContent || '').replace(/\s+/g, ' ').trim();
    const sl = [...document.querySelectorAll('#stage section')], i = sl.findIndex(x => x.classList.contains('on'));
    return i >= 0 ? 'Slide ' + (i + 1) + ' is waiting' : c || 'The lesson is waiting';
  }
  function flip(to) {
    const N = NF(); if (!N) return;
    if (to === 'nf') {
      const B = window.AwsajBar; if (B && B.open) B.open(false);
      const M = window.AwsajLayoutMap; if (M && M.close && $('#lyMap') && !$('#lyMap').hidden) M.close();
      if (N.isOpen() && N.isAway && N.isAway()) N.away(false);   // back to the panel or the round, where it was
      else if (!N.isOpen()) N.open('door');
    } else if (N.isOpen() && !(N.isAway && N.isAway())) N.away(true);
    sync();
    setTimeout(sync, 60);
  }

  function build() {
    const hdr = $('#aphdr'), back = $('#apBack'); if (!hdr || !back || $('#flSw')) return !!$('#flSw');
    const g = document.createElement('div'); g.className = 'ly-g ly-show'; g.id = 'flSw';
    g.innerHTML = '<i class="ly-gh">Show</i><div class="ly-seg fl-seg" role="group" aria-label="Show the lesson or Number Fluency">' +
      `<button type="button" data-sw="lesson" title="The lesson: it waits on the slide you left">${svg('book')}<span>Lesson</span></button>` +
      `<button type="button" data-sw="nf" class="fl-nf" title="Number Fluency: quick facts for the whole class, one student, or on paper. Flip back to the lesson any time">${svg('zap')}<span>Number Fluency</span></button></div>`;
    back.after(g);
    sw = g;
    g.addEventListener('click', e => { const b = e.target.closest('[data-sw]'); if (b) flip(b.dataset.sw); });
    root.classList.add('fl-sw');
    dispatchEvent(new Event('resize'));
    sync();
    return true;
  }

  // the round's end card: a gold "Back to the lesson" beside Done (the end screens all have a Done button)
  function endCard() {
    const h = document.getElementById('nfRoot'), r = h && h.shadowRoot && h.shadowRoot.querySelector('.nf'); if (!r) return;
    if (!r.classList.contains('full')) return;
    const done = [...r.querySelectorAll('[data-act="done"]')].pop();
    if (!done || r.querySelector('[data-nfback]')) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'go nfback'; b.setAttribute('data-nfback', '');
    b.style.cssText = 'flex:1.4;background:#F6C96A;color:#1A1614;border:3px solid #1A1614;box-shadow:4px 4px 0 #1A1614';
    b.innerHTML = `<span style="display:inline-flex;align-items:center;gap:8px">${svg('left').replace('<svg', '<svg style="width:26px;height:26px"')} Back to the lesson</span><small style="color:#3D3530;opacity:1">${esc(slideWord())} · or tap Lesson at the top</small>`;
    b.addEventListener('click', e => { e.stopPropagation(); const N = NF(); if (N && N.act) N.act({ act: 'done' }); flip('lesson'); });
    done.parentNode.insertBefore(b, done);
  }

  /* ---------------------------------------------------------------- the Today view, drawn inside the panel */
  const DCSS = `.fdw{flex:1;display:flex;gap:14px;min-height:0;padding:14px;overflow:auto}
.fdw .fdl{flex:1.7;display:flex;flex-direction:column;gap:12px;min-width:0;background:#fff;border:3px solid #1A1614;border-radius:12px;box-shadow:5px 5px 0 #1A1614;padding:16px 18px;overflow:auto}
.fdw .fdr{flex:1;display:flex;flex-direction:column;gap:14px;min-width:300px;max-width:440px}
.fdw .fdk{display:flex;align-items:center;gap:8px;font:700 12px/1 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#1A1614}
.fdw .fdk i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:50%;background:#F6C96A;border:2px solid #1A1614;font:800 13px Archivo,Lexend,sans-serif;letter-spacing:0}
.fdw .fdh{display:flex;align-items:flex-end;gap:14px;flex-wrap:wrap}
.fdw h2{margin:0;font:800 34px/1 Archivo,Lexend,sans-serif;letter-spacing:-.02em;color:#1A1614}
.fdw h2 em{font:italic 400 30px Fraunces,Georgia,serif}
.fdw .fds{font:500 16px/1.35 Lexend,sans-serif;color:#3D3530}
.fdw .fdseg{display:inline-flex;border:2px solid #1A1614;border-radius:9px;overflow:hidden}
.fdw .fdseg button{border:0;border-left:2px solid #1A1614;background:#fff;padding:9px 14px;font:700 15px Lexend,sans-serif;cursor:pointer;color:#1A1614}
.fdw .fdseg button:first-child{border-left:0}
.fdw .fdseg button.on{background:#1A1614;color:#F6C96A}
.fdw .fdmix{border:2px solid #1A1614;border-radius:10px;background:#F6EEDC;padding:10px 12px;display:flex;flex-direction:column;gap:6px}
.fdw .fdmix .mixrow{display:flex;align-items:center;gap:10px;padding:4px 2px;background:none;border:0;box-shadow:none;min-height:0}
.fdw .fdmix .mixrow .n{width:30px;height:30px;font-size:15px;flex:none}
.fdw .fdmix .mixrow b{font:700 15px Lexend,sans-serif}
.fdw .fdmix .mixrow .ex{margin-left:auto;font-size:19px;padding:2px 10px;min-height:0}
.fdw .fdmix.two{display:grid;grid-template-columns:1fr 1fr;gap:4px 18px}.fdw .fdmix.two>.fdk,.fdw .fdmix.two>.fds{grid-column:1/-1}.fdw .fdmix.two .mixrow{min-width:0}.fdw .fdmix.two .mixrow .ex{min-width:0;font-size:17px;flex:none}.fdw .fdl:has(.nftd){gap:10px}.fdw .fdl .nftd,.fdw .fdl:has(.nftd) .nftopic{margin-top:0!important}
@media (max-height:800px){.fdw .fdl:has(.nftd){padding-top:12px;gap:8px}.fdw .fdl:has(.nftd) .fdgo{min-height:66px}.fdw .fdmix.two .mixrow b{font-size:14px;line-height:1.15}.fdw .fdmix.two .mixrow{padding-top:3px;padding-bottom:3px;min-height:0;margin:0}}
/* a short screen (a Chromebook): the topic box stays one row, so Start does not cut it (AF-21) */
@media (max-height:800px){.fdw .nftopic{gap:12px!important;padding:7px 12px!important}.fdw .nftopic b{font-size:18px!important;line-height:1.15!important}.fdw .nftopic .kick{font-size:12px;letter-spacing:.04em;white-space:nowrap}.fdw .nftopic .ex{font-size:19px;flex:none}.fdw .nftopic .b{flex:none;padding:0 12px;font-size:14px;min-height:42px}}
/* the skills, today's skill and the topic scroll in their own box, so Start is always in sight under them and never over them */
.fdw .fdl>*{flex:none}.fdw .fdl>.fdsc{flex:1 1 auto;min-height:110px;overflow:auto;display:flex;flex-direction:column;gap:12px;padding:0 6px 5px 0}.fdw .fdsc>*{flex:none}.fdw .fdl:has(.nftd) .fdsc{gap:10px}
@media (max-height:800px){.fdw .fdl{padding-top:12px;padding-bottom:10px;gap:8px}.fdw .fdgo{min-height:66px}.fdw .fdnote{display:none}}
.fdw .fdgo{display:flex;align-items:center;justify-content:space-between;gap:14px;width:100%;min-height:84px;padding:10px 22px;border:3px solid #1A1614;border-radius:12px;background:#F6C96A;box-shadow:5px 5px 0 #1A1614;color:#1A1614;cursor:pointer;text-align:left}
.fdw .fdgo b{display:flex;align-items:center;gap:10px;font:800 28px/1.05 Archivo,Lexend,sans-serif}
.fdw .fdgo b svg{width:30px;height:30px}
.fdw .fdgo small{font:600 14px/1.3 Lexend,sans-serif;text-align:right}
.fdw .fdgo:hover{filter:brightness(1.04)}
.fdw .fdsm{display:flex;gap:8px;flex-wrap:wrap}
.fdw .fdsm .b{min-height:44px}
.fdw .fddoor{background:#fff;border:3px solid #1A1614;border-radius:12px;box-shadow:4px 4px 0 #1A1614;padding:14px 16px;display:flex;flex-direction:column;gap:10px}
.fdw .fddoor h3{margin:0;font:800 23px/1.05 Archivo,Lexend,sans-serif;color:#1A1614}
.fdw .fddoor .fdbtn{display:flex;align-items:center;gap:10px;width:100%;min-height:52px;padding:6px 14px;border:2px solid #1A1614;border-radius:9px;background:#fff;font:700 16px Lexend,sans-serif;color:#1A1614;cursor:pointer;text-align:left}
.fdw .fddoor .fdbtn.pp{background:#2E7D32;border-color:#1B5E20;color:#fff}
.fdw .fddoor .fdbtn small{margin-left:auto;font:600 13px Lexend,sans-serif;opacity:.85}
.fdw .fdlad{display:flex;align-items:flex-end;gap:3px;height:74px;padding:4px 2px 0;border-bottom:2px solid #1A1614}
.fdw .fdlad button{flex:1;min-width:0;border:1.5px solid #1A1614;border-bottom:0;border-radius:4px 4px 0 0;background:#E3DCF3;cursor:pointer;padding:0;font:700 12px Lexend,sans-serif;color:#1A1614;display:flex;align-items:flex-start;justify-content:center}
.fdw .fdlad button.at{background:#F6C96A}
.fdw .fdlad button.done{background:#B9D2AE}
.fdw .fdlad button.cur{outline:3px solid #1F4E8C;outline-offset:1px}
.fdw .fdnote{font:500 13px Lexend,sans-serif;color:#55606C;padding-left:24px}`;
  function doorsHtml(c) {
    const { I, esc: e, D, lv, lessonLevel } = c, N = D.levels.length, lvN = lv ? lv.l : lessonLevel;
    const skills = (lv ? lv.skills : []).slice(0, 6).map((id, i) => {
      const s = c.skillOf(id) || { name: id, facts: [] }, f = (lv.facts || []).find(x => x.s === id) || (s.facts || [])[0];
      return `<div class="mixrow"><span class="n s44">${'ABCDEF'[i]}</span><b>${e(s.name)}</b>${f ? `<span class="ex fact">${c.factHTML(f, false)}</span>` : ''}</div>`;
    }).join('');
    const drills = ['paper', 'four', 'chain'].filter(k => k !== 'chain' || c.chain !== false).map(k => `<button type="button" data-act="rddrill" data-v="${k}" class="${c.drill === k ? 'on' : ''}">${e(c.DRILLS[k])}</button>`).join('');
    const own = c.picks !== 1 || !c.cur;
    const bars = D.levels.map((x, i) => `<button type="button" data-act="lvl" data-d="${x.l - (c.cur || lessonLevel)}" class="${x.l === lessonLevel ? 'at' : x.l < lessonLevel ? 'done' : ''}${x.l === lvN && !own ? ' cur' : ''}" style="height:${Math.round(24 + 70 * (i + 1) / N)}%" title="Level ${x.l}${x.l === lessonLevel ? ': this lesson’s level' : ''}">${x.l}</button>`).join('');
    return `<style>${DCSS}</style><div class="fdw">
      <section class="fdl" aria-label="On the board, with the class">
        <div class="fdk"><i>1</i> On the board · with the class</div>
        <div class="fdh"><h2>Run a drill <em>today.</em></h2><span class="fds">${c.lesson ? 'Today’s round for <b>' + e(c.lesson) + '</b> · ' : ''}${e(c.gname)} · Level ${lvN} of ${N}</span></div>
        <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap"><span class="fdk" style="letter-spacing:.1em">Drill</span><div class="fdseg" role="group" aria-label="Which drill">${drills}</div>
          <span class="fds" style="font-size:14px">${c.drill === 'one' || c.drill === 'say' ? e(c.DRILLS[c.drill]) + ' is chosen (step by step has every drill).' : ''}</span></div>
        <div class="fdsc">${c.first || ''}<div class="fdmix${c.first ? ' two' : ''}"><div class="fdk" style="letter-spacing:.1em">${own ? e(c.title) : c.then ? e(c.then) : 'This lesson’s mix · Level ' + lvN}</div>${own ? '<div class="fds" style="font-size:14px">Your own pick. “This lesson’s mix” above has the lesson’s level.</div>' : skills}</div>${c.topic || ''}</div>
        <button type="button" class="fdgo" data-act="today"><b>${I('play')} Start with today’s choices</b><small>${e(c.line)}</small></button>
        <div class="fdsm"><button class="b sm" data-act="rdopen">${I('list')} Choose step by step</button><button class="b sm" data-act="play" data-who="class">${I('monitor')} Whole class</button><button class="b sm" data-act="play" data-who="one">${I('user')} One student</button><button class="b sm" data-tab="set">${I('timer')} Settings</button></div>
        <div class="fdnote">Nothing about students is saved. Tap <b>Lesson</b> at the top any time: the slide and the round both wait.</div>
      </section>
      <div class="fdr">
        <section class="fddoor" aria-label="On paper"><div class="fdk"><i>2</i> On paper</div><h3>Print practice</h3>
          <button type="button" class="fdbtn pp" data-tab="print" data-psub="sheets">${I('printer')} Practice sheets<small>with answer keys</small></button>
          <button type="button" class="fdbtn" data-act="markopen">${I('check')} Mark a sheet with the class</button></section>
        <section class="fddoor" aria-label="Level by level"><div class="fdk"><i>3</i> Level by level</div><h3>Follow the ladder</h3>
          <div class="fds" style="font-size:14px">${e(c.gname)}: ${N} levels, about two school weeks each. Gold = this lesson’s level. Tap a step to play it.</div>
          <div class="fdlad" role="group" aria-label="The ${e(c.gname)} ladder">${bars}</div>
          <button type="button" class="fdbtn" data-act="today">${I('play')} Play Level ${lvN}<small>on the board</small></button></section>
      </div></div>`;
  }
  window.AwsajNFDoors = { html: doorsHtml };

  /* ---------------------------------------------------------------- start */
  let tries = 0;
  (function wait() {
    if (!(NF() && $('#apBack') && $('#aphdr .ly-gl'))) { if (tries++ < 200) setTimeout(wait, 100); return; }
    window.AwsajNFSwitch = { flip, side };
    build();
    document.addEventListener('awsaj-nf', () => { sync(); setTimeout(endCard, 30); });
    const N = NF();
    // opened from the site's lesson row (?nf=1) before this file came in: show the Today view
    if (N.isOpen() && N.tab && N.tab() === 'mix' && !N.inRound()) N.open('door');
    let mo = null;
    (function hook() {
      const h = document.getElementById('nfRoot'); if (!h || !h.shadowRoot) return setTimeout(hook, 400);
      mo = new MutationObserver(() => { endCard(); sync(); }); mo.observe(h.shadowRoot, { childList: true, subtree: true });
    })();
    sync();
  })();
})();
