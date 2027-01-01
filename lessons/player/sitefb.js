/* Site feedback button (the home page, and any page that is not a lesson): a small "💬 Feedback" pill at the bottom right.
   It sends a general note (type: 'general') to the tracker the same way the lesson player does (POST TRACKER/api/feedback,
   lessons/_kit/TRACKER_FEEDBACK.md). A note that cannot be sent waits in this browser (localStorage awsaj_feedback_queue,
   shared with the lesson player) and is sent on the next visit, every 3 minutes, and when the network comes back.
   Windows over a page (Print, Assign, Challenge, This week, guides, More resources ...) cover the pill or are about one thing,
   so each gets its own Feedback button beside its close X: SPOTS below. Its note carries "Part: <window>".
   A page shown inside another page of ours that has the pill (the assessment viewer's board) leaves it to that page.
   Load with <script src="lessons/player/sitefb.js" defer></script>. Teachers can read the notes at lessons/feedback.html. */
(function () {
  'use strict';
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const PRINTED = (document.currentScript && document.currentScript.dataset.page) || '';   // a page made to print (AwsajDocFb)
  // Help on every page (Tim, 26 Dec): home/help.js puts its button beside this one (the paper page is written again as a lesson: player.js loads it there)
  if (!window.AwsajHelp && HERE && !PRINTED && !/\/lessons\/paper\//.test(location.pathname) && !document.querySelector('script[src*="home/help.js"]')) { const s = document.createElement('script'); s.src = new URL('../../home/help.js', HERE).href; document.head.appendChild(s); }
  if (window.AwsajSiteFb || window.AwsajPlayer) return;          // a lesson page has the player's own 💬
  const TRACKER = 'https://awsaj-math-tracker-api.tjm-my-worker.workers.dev';
  const QKEY = 'awsaj_feedback_queue', Q_MAX = 500, VER = 'site 2026-11-27';
  const VIEWER = HERE ? new URL('../feedback.html', HERE).href : 'lessons/feedback.html';
  /* Two groups (Tim, 22 Dec, option B): "Something wrong?" with the problems most likely on THIS page, then
     "What works, or an idea" (the same four as in the lesson player). The page is read when the form opens. */
  const GOOD = ['Love it', 'Students got it', 'Idea to improve', 'Add more like this'];
  const AR = 'Arabic is wrong';
  const PAGES = [
    [PRINTED, () => !!PRINTED, ['Wrong problems', 'An answer is wrong', 'Pages cut off', 'Wrong size', 'Print problem']],
    ['Word cards', () => /\/wordwall\.html$/.test(location.pathname), [AR, 'Picture is wrong', 'English meaning is wrong', 'A word is missing', 'Print problem']],
    ['Family page', () => isView('family'), [AR, 'English is wrong', 'Activity does not fit', 'Layout is off', 'Print problem']],
    ['Challenge task', () => isView('challenge'), ['Too hard or too easy', 'Answer guide is wrong', 'Confusing wording', 'Print problem']],
    ['Number Fluency', () => /\/number-fluency\.html$/.test(location.pathname), ['Facts too hard or too easy', 'Timer problem', 'Wrong answer', 'Print problem', 'Screen too busy']],
    ['Guides', () => /\/guides\.html$/.test(location.pathname), ['Confusing words', 'A step is wrong', 'A step is missing', 'Print problem']],
    ['Catch-up paper', () => /catchup-paper\.html$/.test(location.pathname), ['Wrong problems', 'An answer is wrong', 'Layout is off', 'Print problem']],
    ['Materials to print', () => /\/materials\/print\.html$/.test(location.pathname), ['Wrong materials', 'Wrong size', 'A page is missing', 'Print problem']],
    ['Answer key', () => /-key\.html$/.test(location.pathname) || /[?&]key\b/.test(location.search), ['An answer is wrong', 'An answer is missing', 'Layout is off', 'Print problem']],
    ['Homework paper', () => /\/lessons\/paper\//.test(location.pathname), ['Wrong problems', 'Too long', 'Layout is off', 'Print problem']],
    ['Assessments', () => /weekly-quizzes|domain-exams|\/tests\//.test(location.pathname) || crumb() === 'Assessments', ['Wrong test for this week', 'Answer key is wrong', 'Print problem', 'Hard to find']],
    ['Intervention pathway', () => /\/intervention\//.test(location.pathname), ['Wrong strand order', 'A lesson is missing', 'Gap in the chain', 'A button doesn\'t work']],
    ['Lessons list', () => !!crumb() && !/^(Assessments|Standards|Resources|How we teach|My Teaching|Class progress|Extra files)$/.test(crumb()),
      ['Wrong week or order', 'A button doesn\'t work', 'A resource is missing', 'Support chip is wrong']],
    ['Home', () => /(\/|index\.html)$/.test(location.pathname) && !crumb(), ['Can\'t find a lesson', 'Numbers don\'t match', 'Link is broken', 'Slow']]];
  /* A page we make to print, in a tab of its own (practice pages, Number Fluency sheets, the lesson's print document): it gets the
     Feedback pill too (Tim, 26 Dec: "new pdf pages have the feedback button"). On the screen only, never on the paper. */
  window.AwsajDocFb = w => { try { if (!w || w.closed || w.frameElement) return; const s = w.document.createElement('script'); s.src = HERE; s.dataset.page = 'Page to print'; w.document.body.appendChild(s); } catch (e) { } };
  // a window's own "Something wrong?" chips, by its part name
  const PARTS = [
    [/^Word card/, [AR, 'Picture is wrong', 'English meaning is wrong', 'Sound is wrong']],
    [/^Print/, ['Wrong size', 'Pages cut off', 'Wrong pages', 'Missing a print option', 'Slow']],
    [/^Get this week ready/, ['Wrong lessons', 'A page is missing', 'Pages cut off', 'Slow', 'Missing an option']],
    [/^Assign/, ["Link doesn't work", 'Wrong parts', 'Google or Seesaw problem', 'Missing an option']],
    [/^Challenge/, ['Too hard or too easy', 'Answer guide is wrong', 'Confusing wording', 'Print problem']],
    [/^Group lesson/, ['Time is wrong', 'Confusing words', 'Missing an option']],
    [/^(Guide|How this works)/, ['Confusing words', 'A step is wrong', 'A step is missing']],
    [/^(More resources|Lesson links)/, ['Link is broken', 'Wrong file for this lesson', 'A resource is missing', 'Hard to find what I need']],
    [/^Standard/, ['Wrong lessons', 'Wrong standard', 'A lesson is missing']],
    [/^Search/, ["Can't find a lesson", AR, 'Wrong results', 'A word is missing', 'Slow']]];
  const isView = d => /\/tests\/view\.html$/.test(location.pathname) && (new URLSearchParams(location.search).get('paper') || '').indexOf('lessons/' + d + '/') === 0;
  // the home page's "You are here" line: its last part names the page (index.html MaCrumbs)
  function crumb() { const c = document.querySelectorAll('.ma-crumbs li'); return c.length ? c[c.length - 1].textContent.trim() : ''; }
  function page() { for (const [name, test, bad] of PAGES) { try { if (test()) return { name, bad }; } catch (e) { } }
    return { name: '', bad: ['Bug', 'Hard to find', 'Slow'] }; }
  const queue = () => { try { const q = JSON.parse(localStorage.getItem(QKEY) || '[]'); return Array.isArray(q) ? q : []; } catch (e) { return []; } };
  const setQueue = q => { let ok = true; try { localStorage.setItem(QKEY, JSON.stringify(q.slice(-Q_MAX))); } catch (e) { ok = false; } count(); return ok; };   // false: this browser keeps nothing
  const qid = x => x.cid || (x.at + '|' + x.note), sending = new Set();   // sending: notes on their way now, so flush() leaves them alone
  const auth = () => { try { return JSON.parse(localStorage.getItem('awsaj_trk') || 'null') || {}; } catch (e) { return {}; } };
  function uaShort() {
    const u = navigator.userAgent || '', b = u.match(/(Edg|OPR|Firefox|Chrome|Version)\/(\d+)/) || [];
    const name = ({ Edg: 'Edge', OPR: 'Opera', Version: 'Safari' })[b[1]] || b[1] || 'browser';
    const os = /Windows/.test(u) ? 'Windows' : /CrOS/.test(u) ? 'ChromeOS' : /Android/.test(u) ? 'Android' : /iPhone|iPad/.test(u) ? 'iOS' : /Mac/.test(u) ? 'Mac' : /Linux/.test(u) ? 'Linux' : '?';
    const touch = (navigator.maxTouchPoints || 0) > 0, sw = screen.width, sh = screen.height, big = Math.max(sw, sh);
    const device = touch && big >= 1800 ? 'board' : touch && big < 1100 ? 'tablet/phone' : touch ? 'touch laptop' : big >= 1800 ? 'desktop' : 'laptop';
    return { ua: `${name} ${b[2] || ''} · ${os} · ${device} · screen ${sw}x${sh} · window ${innerWidth}x${innerHeight}`.replace(/\s+/g, ' '), device };
  }
// the tracker refuses any field named student, name, id or score (HANDOFF_STREAMS 4.5): the typed name travels as
  // 'teacher', and tool values as JSON text
  // the tracker takes a note of 8,000 letters at most. no: how many times it refused this note; after 5 it is kept here and not sent again
  const wire = it => { const o = Object.assign({}, it); delete o.no; o.note = String(o.note || '').slice(0, 8000); if (o.name && !o.teacher) o.teacher = o.name; delete o.name;
    ['toolCfg', 'toolState'].forEach(k => { if (o[k] != null && typeof o[k] !== 'string') o[k] = JSON.stringify(o[k]); }); return o; };
  async function sendOne(item) {
    const a = auth(), h = { 'content-type': 'application/json' }; if (a.token) h.authorization = 'Bearer ' + a.token;
    const body = JSON.stringify(wire(item)), stop = new AbortController(), tm = setTimeout(() => stop.abort(), 20000); // no answer in 20 s (a slow line) counts as not sent; keepalive: the send goes on when the page closes
    const r = await fetch(TRACKER + '/api/feedback', { method: 'POST', headers: h, body, signal: stop.signal, keepalive: body.length < 20000 }).finally(() => clearTimeout(tm));
    if (!r.ok) { const e = new Error('tracker ' + r.status); e.status = r.status; throw e; }
  }
  const refused = e => e.status === 400 || e.status === 413 || e.status === 422, waiting = () => queue().filter(x => !(x.no >= 5));
  let flushing = false;
  async function flush() {
    if (flushing) return; const q = waiting().filter(x => !sending.has(qid(x))); if (!q.length) return;
    flushing = true; const left = []; let stop = false;
    try { for (const it of q) { if (stop) { left.push(it); continue; }
      try { await sendOne(it); } catch (e) { left.push(it); if (refused(e)) it.no = (it.no || 0) + 1; else stop = true; } } }
    finally { const was = new Set(q.map(qid)); setQueue(left.concat(queue().filter(x => !was.has(qid(x))))); flushing = false; }
  }

  const css = document.createElement('style');
  css.textContent = `#sfbBtn{position:fixed;right:14px;bottom:14px;z-index:9980;font:600 13px system-ui,sans-serif;padding:7px 12px;border-radius:18px;border:1px solid rgba(0,0,0,.18);background:rgba(255,255,255,.92);color:#333;box-shadow:0 2px 8px rgba(0,0,0,.15);cursor:pointer;opacity:.8}
#sfbBtn:hover{opacity:1}#sfbBtn .ct[hidden]{display:none}#sfbBtn .ct{display:inline-block;min-width:16px;margin-left:5px;padding:0 4px;border-radius:8px;background:#e8720c;color:#fff;font-size:12px;line-height:16px;text-align:center}
#sfbM{position:fixed;inset:0;width:100%;height:100%;max-width:none;max-height:none;margin:0;padding:0;border:0;z-index:2147483600;background:rgba(0,0,0,.5);display:none;align-items:center;justify-content:center;font-family:system-ui,sans-serif}
#sfbM.open{display:flex}#sfbM .box{background:#fff;color:#1a1614;border-radius:14px;width:min(520px,94vw);padding:18px 20px;box-shadow:0 12px 40px rgba(0,0,0,.4);box-sizing:border-box}
#sfbM h3{margin:0 0 4px;font-size:19px}#sfbM .sub{color:#555;font-size:14px;margin-bottom:10px}
#sfbM .tags{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 10px}#sfbM .tags button{border-radius:16px;padding:6px 12px;font:14px system-ui,sans-serif;background:#fff;border:2px solid #9aaabd;color:#1d2a3a;cursor:pointer}
#sfbM .tags button.on{background:#1F5FA8;border-color:#1F5FA8;color:#fff}
#sfbM .tags .g{flex-basis:100%;font:700 12px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#B3261E}#sfbM .tags .g.good{color:#1B5E20;margin-top:4px}
#sfbM label{display:block;font-size:14px;color:#333}#sfbM textarea,#sfbM input{width:100%;box-sizing:border-box;font:15px system-ui,sans-serif;padding:8px 10px;border:1.5px solid #bbb;border-radius:8px;margin:4px 0 10px}
#sfbM textarea{height:110px;resize:vertical}#sfbM .row{display:flex;gap:8px;justify-content:flex-end;align-items:center}
#sfbM .row a{margin-right:auto;font-size:13px;color:#1F5FA8}#sfbM .row button{font:14px system-ui,sans-serif;padding:8px 16px;border-radius:8px;border:1px solid #888;background:#f3f3f3;cursor:pointer}
#sfbM .row button.go{background:#1F5FA8;color:#fff;border-color:#1F5FA8}#sfbM .msg{font-size:13px;min-height:16px;margin-top:6px;color:#B3261E}
#sfbM .nm{margin:0 0 10px;font-size:15px;font-weight:700;color:#1a1614}
#sfbM .sent{margin:0 0 8px;font-size:13px;color:#555}
#sfbM .wait{font-size:12px;color:#8a4b00;margin:-4px 0 8px}#sfbM .wait:empty{display:none}
#sfbToast{position:fixed;left:50%;bottom:60px;transform:translateX(-50%);background:#222;color:#fff;padding:9px 16px;border-radius:10px;font:14px system-ui,sans-serif;z-index:2147483601;display:none}
#sfbM::backdrop{background:none}
.sfb2{all:unset;box-sizing:border-box;flex:none;display:inline-flex;align-items:center;justify-content:center;gap:5px;min-width:40px;min-height:40px;padding:0 12px;border:1.5px solid currentColor;border-radius:20px;color:inherit;font:600 14px/1 system-ui,sans-serif!important;white-space:nowrap;cursor:pointer}
.sfb2 svg{margin:0!important;width:16px;height:16px;vertical-align:0!important}.sfb2:hover{background:rgba(127,127,127,.22)}.sfb2:focus-visible{outline:3px solid #F6C96A;outline-offset:2px}
.sfb2.i{padding:0}.sfb2.i span{display:none}.mr-h .sfb2{margin-left:auto}.mr-h .sfb2+.mr-x{margin-left:0}.sp-h .sfb2{margin-left:auto}.ss-p>.sfb2{margin:8px 10px 10px}
@media (max-width:760px){.sfb2{padding:0}.sfb2 span{display:none}}
/* a phone: the picture only, so the corner buttons cover less (Audit 4, SD-16) */
@media (max-width:760px){#sfbBtn{min-width:44px;height:44px;padding:0 12px;border-radius:22px}#sfbBtn .w{display:none}#sfbBtn>svg{margin:0!important}}
@media print{.sfb2,#sfbBtn,#sfbM,#sfbToast{display:none!important}}`;
  document.head.appendChild(css);
  const FBI = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-4px;margin-right:6px;flex:none"><path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/></svg>';   // Lucide message-square (ISC, lessons/player/vendor/LUCIDE_LICENSE.txt)
  const btn = document.createElement('button'); btn.type = 'button'; btn.id = 'sfbBtn'; btn.title = 'Feedback on the site: ideas, bugs, anything';
  btn.setAttribute('aria-label', 'Feedback'); btn.innerHTML = FBI + '<span class="w">Feedback</span><span class="ct" hidden></span>';
  // a modal dialog: it is always on top, and a window under it cannot take the typing back
  const m = document.createElement('dialog'); m.id = 'sfbM';
  m.innerHTML = `<div class="box" role="dialog" aria-label="Feedback"><h3>${FBI}Feedback</h3><div class="sub">About the site and the lesson player overall. (For one problem or tool, use the 💬 inside a lesson.)</div>
<div class="tags"></div>
<label>Your note<textarea id="sfbText" maxlength="4000" placeholder="What's wrong, what you like, or an idea to make it better."></textarea></label>
<label id="sfbNameRow">Teacher name (optional)<input id="sfbName" placeholder="So we can ask you about it"></label><p class="nm">Do not write student names.</p><p class="sent">Sent with your note: this page’s address and your device. Only the site owner reads it.</p><div class="wait" id="sfbWait"></div>
<div class="row"><span></span><button type="button" id="sfbCancel">Cancel</button><button type="button" class="go" id="sfbSend">Send</button></div><div class="msg" id="sfbMsg"></div></div>`;
  const toastEl = document.createElement('div'); toastEl.id = 'sfbToast';
  const toast = t => { toastEl.textContent = t; toastEl.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.style.display = 'none', 3200); };
  function count() { const n = waiting().length, c = btn.querySelector('.ct'); c.hidden = !n; c.textContent = n; c.title = n + ' note(s) waiting on this device'; }
  const $ = id => document.getElementById(id);
  function open(o) {
    const part = o && o.part ? String(o.part) : '', bad = part && (PARTS.find(x => x[0].test(part)) || [0, ['Bug', 'Hard to find', 'Slow']])[1];
    const pg = open.pg = part ? { name: part, bad, part } : page(), chip = t => `<button type="button" data-t="${t.replace(/"/g, '&quot;')}">${t}</button>`;
    m.querySelector('.tags').innerHTML = `<div class="g bad">Something wrong?</div>` + pg.bad.concat(['Other']).map(chip).join('') +
      `<div class="g good">What works, or an idea</div>` + GOOD.map(chip).join('');
    m.querySelector('.sub').textContent = (part ? 'About: ' + part + '.' : pg.name ? 'About this page: ' + pg.name + '.' : 'About the site.') + ' (For one problem or tool, use the 💬 inside a lesson.)';
    const d = drafts[open.dk = location.pathname + '|' + (part || pg.name)]; open.opt = o; $('sfbText').value = d ? d.text : '';      // words that were not sent come back
    if (d) m.querySelectorAll('.tags button').forEach(b => b.classList.toggle('on', d.tags.includes(b.dataset.t)));
    $('sfbMsg').textContent = ''; $('sfbNameRow').style.display = auth().teacher ? 'none' : '';
    const n = waiting().length; $('sfbWait').textContent = n ? `${n} note${n === 1 ? ' is' : 's are'} waiting on this device. They will be sent when you are online.` : '';
    m.classList.add('open'); if (m.showModal && !m.open) m.showModal(); $('sfbText').focus();
  }
  /* A tap outside the form, or Esc, keeps its words for the same page or window until they are sent, also after the next page (Audit 4, HF-22). Cancel drops them. */
  const DK = 'awsaj_feedback_draft'; let drafts = {}; try { drafts = JSON.parse(sessionStorage.getItem(DK) || '{}') || {}; } catch (e) { }
  const keep = (k, d) => { if (d) drafts[k] = d; else delete drafts[k]; try { sessionStorage.setItem(DK, JSON.stringify(drafts)); } catch (e) { } };
  const typed = () => ({ text: $('sfbText').value, tags: [...m.querySelectorAll('.tags button.on')].map(b => b.dataset.t) });
  const close = drop => { const on = m.classList.contains('open'), d = typed(); m.classList.remove('open'); if (m.open) m.close(); if (!on) return;
    keep(open.dk, drop === true || !(d.text.trim() || d.tags.length) ? null : d); if (drop !== true && d.text.trim()) toast('Your words are kept. Open Feedback here again to finish.'); };
  /* the windows: [their close button, the part's name (text or a function of the close button), 'i' = the picture only (small pop-ups)] */
  const txt = (e, s) => { const x = e && e.querySelector(s); return x ? x.textContent.replace(/\s+/g, ' ').trim().slice(0, 90) : ''; };
  const SPOTS = [
    ['.prp-h > .prp-x', a => txt(a.parentElement, '#prpT') || 'Print'],
    ['.wkr-h > .wkr-x', () => 'Get this week ready'],
    ['.asg-h > .asg-x', a => txt(a.parentElement, '#asgT') || 'Assign'],
    ['.ch-h > .ch-x', a => txt(a.parentElement, 'b') || 'Challenge', 'i'],
    ['.gp-h > .gp-x', () => 'Group lesson: how many groups', 'i'],
    ['.awg-h > .awg-x', a => 'Guide: ' + txt(a.parentElement, '.awg-t b')],
    ['.aw-hwh > .aw-hwx', a => 'How this works: ' + txt(a.parentElement, '.aw-hwt span')],
    ['.sp-h > .sp-x', a => 'Standard ' + txt(a.parentElement, '.sp-c'), 'i'],
    ['.mr-h > .mr-x', () => 'More resources', 'i'],
    ['.pwl-ph > .pwl-x', a => txt(a.parentElement, 'small') + ': ' + txt(a.parentElement, 'b'), 'i']];
  function place() {
    for (const [sel, name, i] of SPOTS) document.querySelectorAll(sel).forEach(a => {
      if (a.parentElement.querySelector(':scope > .sfb2')) return;
      a.before(mk(name(a), i)); });
    // the Word cards page: in an open card's row of buttons
    document.querySelectorAll('.wco > .ft').forEach(f => { if (!f.querySelector('.sfb2')) f.appendChild(mk('Word card: ' + txt(f.parentElement, '.en'))); });
    // the search box: under its results
    document.querySelectorAll('.ss-p:not([hidden])').forEach(p => { const b = p.querySelector(':scope > .sfb2'); if (p.firstElementChild && (!b || b.nextElementSibling)) { if (b) b.remove(); p.appendChild(mk('Search')); } });
  }
  function mk(part, i) {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'sfb2' + (i ? ' i' : ''); b.dataset.part = part;
    b.title = 'Feedback on this window: tell us what is wrong or what you need'; b.setAttribute('aria-label', 'Feedback on ' + part); b.innerHTML = FBI + '<span>Feedback</span>'; return b;
  }
  function mount() {
    let up = null; try { up = parent !== window && parent.AwsajSiteFb; } catch (e) { }
    if (!up) document.body.appendChild(btn);
    document.body.appendChild(m); document.body.appendChild(toastEl);
    m.addEventListener('close', () => m.classList.remove('open'));
    let t = 0; new MutationObserver(() => { if (!t) t = requestAnimationFrame(() => { t = 0; place(); }); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); place();
    // on the window, so a pop-up's own handler (close on a tap) never sees it first. The part's name is read now: titles can come late
    window.addEventListener('click', e => { const b = e.target.closest && e.target.closest('.sfb2'); if (!b) return; e.preventDefault(); e.stopImmediatePropagation();
      const x = b.nextElementSibling, s = x && SPOTS.find(q => x.matches(q[0])); open({ part: s ? s[1](x) : b.dataset.part }); }, true);
    // typing in the form is only for the form: a window under it does not turn its page, or close, on a key
    window.addEventListener('keydown', e => { if (!m.classList.contains('open')) return; if (e.key === 'Escape') { e.preventDefault(); close(); } e.stopImmediatePropagation(); }, true);
    btn.onclick = () => open(); $('sfbCancel').onclick = () => close(true); window.addEventListener('pagehide', () => { if (m.classList.contains('open') && $('sfbText').value.trim()) keep(open.dk, typed()); });
    m.addEventListener('click', e => { if (e.target === m) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && m.classList.contains('open')) close(); });
    m.querySelector('.tags').addEventListener('click', e => { const b = e.target.closest('button[data-t]'); if (b) b.classList.toggle('on'); });
    $('sfbSend').onclick = async () => {
      const note = $('sfbText').value.trim(), tags = [...m.querySelectorAll('.tags button.on')].map(b => b.dataset.t);
      if (!note && !tags.length) { $('sfbMsg').textContent = 'Please pick a tag or write a note first.'; return; }
      const a = auth(), T = a.teacher || null, U = uaShort();
      const item = { type: 'general', lesson: 'site', grade: null, title: document.title, view: 'home', slide: null, section: null, page: null,
        kind: tags.join(', ') || 'Other', note: (note || '(no note)') + '\n\nGeneral feedback (the site' + (open.pg && open.pg.name ? ': ' + open.pg.name : '') + ')' + (open.pg && open.pg.part ? '\nPart: ' + open.pg.part : '') + ' · ' + location.href, text: note, tags,
        name: T ? (T.name || T.email || '') : $('sfbName').value.trim(), teacher: T ? (T.name || T.email || null) : null, teacherId: T ? (T.id || null) : null,
        problem: null, problemLabel: null, problemText: null, tool: null, toolCfg: null, toolState: null,
        at: new Date().toISOString(), url: location.pathname + location.search + location.hash, ua: U.ua, device: U.device, version: VER,
        cid: Date.now().toString(36) + Math.random().toString(36).slice(2, 8) };
      // saved on this device first, so a page that closes on a slow connection cannot lose it (the same in player.js and tk.js)
      const kept = setQueue(queue().concat([item])), go = $('sfbSend'), was = { dk: open.dk, opt: open.opt, d: { text: note, tags } };
      if (kept) { close(true); toast('Saved. Sending…'); } else { go.disabled = true; $('sfbMsg').textContent = 'Sending…'; }      // nothing can be saved here: the words stay on the screen until they are sent
      sending.add(item.cid);
      try { await sendOne(item); setQueue(queue().filter(x => qid(x) !== item.cid)); if (!kept) close(true); toast('Thank you. Your feedback was sent.'); setTimeout(() => flush().catch(() => { })); }
      catch (e) {
        if (refused(e)) {      // the tracker will not take this note: it does not wait, its words come back on the screen
          setQueue(queue().filter(x => qid(x) !== item.cid)); keep(was.dk, was.d); if (kept && !m.classList.contains('open')) open(was.opt);
          if (open.dk === was.dk) $('sfbMsg').textContent = 'Not sent. Please make the note shorter and press Send again.'; else toast('Your last note was not sent. Its words are kept.');
        } else if (kept) toast('Saved on this device. It will be sent when you are online.'); else $('sfbMsg').textContent = 'Not sent. Please check the internet and press Send again.'; }
      finally { sending.delete(item.cid); go.disabled = false; }
    };
    count(); flush().catch(() => { });
    setInterval(() => flush().catch(() => { }), 3 * 60 * 1000);
    window.addEventListener('online', () => flush().catch(() => { }));
  }
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  window.AwsajSiteFb = { open, flush, queue };
})();
