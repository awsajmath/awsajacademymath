/* Site feedback button (the home page, and any page that is not a lesson): a small "💬 Feedback" pill at the bottom right.
   It sends a general note (type: 'general') to the tracker the same way the lesson player does (POST TRACKER/api/feedback,
   lessons/_kit/TRACKER_FEEDBACK.md). A note that cannot be sent waits in this browser (localStorage awsaj_feedback_queue,
   shared with the lesson player) and is sent on the next visit, every 3 minutes, and when the network comes back.
   Load with <script src="lessons/player/sitefb.js" defer></script>. Teachers can read the notes at lessons/feedback.html. */
(function () {
  'use strict';
  if (window.AwsajSiteFb || window.AwsajPlayer) return;          // a lesson page has the player's own 💬
  const TRACKER = 'https://awsaj-math-tracker-api.tjm-my-worker.workers.dev';
  const QKEY = 'awsaj_feedback_queue', Q_MAX = 500, VER = 'site 2026-11-27';
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const VIEWER = HERE ? new URL('../feedback.html', HERE).href : 'lessons/feedback.html';
  /* Two groups (Tim, 22 Dec, option B): "Something wrong?" with the problems most likely on THIS page, then
     "What works, or an idea" (the same four as in the lesson player). The page is read when the form opens. */
  const GOOD = ['Love it', 'Students got it', 'Idea to improve', 'Add more like this'];
  const PAGES = [
    ['Answer key', () => /-key\.html$/.test(location.pathname) || /[?&]key\b/.test(location.search), ['An answer is wrong', 'An answer is missing', 'Layout is off', 'Print problem']],
    ['Homework paper', () => /\/lessons\/paper\//.test(location.pathname), ['Wrong problems', 'Too long', 'Layout is off', 'Print problem']],
    ['Assessments', () => /weekly-quizzes|domain-exams|\/tests\//.test(location.pathname) || crumb() === 'Assessments', ['Wrong test for this week', 'Answer key is wrong', 'Print problem', 'Hard to find']],
    ['Intervention pathway', () => /\/intervention\//.test(location.pathname), ['Wrong strand order', 'A lesson is missing', 'Gap in the chain', 'A button doesn\'t work']],
    ['Lessons list', () => !!crumb() && !/^(Assessments|Standards|Resources|How we teach|My Teaching|Class progress|Fluency Up!|Power Up!)$/.test(crumb()),
      ['Wrong week or order', 'A button doesn\'t work', 'A resource is missing', 'Support chip is wrong']],
    ['Home', () => /(\/|index\.html)$/.test(location.pathname) && !crumb(), ['Can\'t find a lesson', 'Numbers don\'t match', 'Link is broken', 'Slow']]];
  // the home page's "You are here" line: its last part names the page (index.html MaCrumbs)
  function crumb() { const c = document.querySelectorAll('.ma-crumbs li'); return c.length ? c[c.length - 1].textContent.trim() : ''; }
  function page() { for (const [name, test, bad] of PAGES) { try { if (test()) return { name, bad }; } catch (e) { } }
    return { name: '', bad: ['Bug', 'Hard to find', 'Slow'] }; }
  const queue = () => { try { const q = JSON.parse(localStorage.getItem(QKEY) || '[]'); return Array.isArray(q) ? q : []; } catch (e) { return []; } };
  const setQueue = q => { try { localStorage.setItem(QKEY, JSON.stringify(q.slice(-Q_MAX))); } catch (e) { } count(); };
  const qid = x => x.cid || (x.at + '|' + x.note);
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
  const wire = it => { const o = Object.assign({}, it); if (o.name && !o.teacher) o.teacher = o.name; delete o.name;
    ['toolCfg', 'toolState'].forEach(k => { if (o[k] != null && typeof o[k] !== 'string') o[k] = JSON.stringify(o[k]); }); return o; };
  async function sendOne(item) {
    const a = auth(), h = { 'content-type': 'application/json' }; if (a.token) h.authorization = 'Bearer ' + a.token;
    const r = await fetch(TRACKER + '/api/feedback', { method: 'POST', headers: h, body: JSON.stringify(wire(item)) });
    if (!r.ok) { const e = new Error('tracker ' + r.status); e.status = r.status; throw e; }
  }
  let flushing = false;
  async function flush() {
    if (flushing) return; const q = queue(); if (!q.length) return;
    flushing = true; const left = []; let stop = false;
    try { for (const it of q) { if (stop) { left.push(it); continue; }
      try { await sendOne(it); } catch (e) { left.push(it); if (!(e.status === 400 || e.status === 413 || e.status === 422)) stop = true; } } }
    finally { const was = new Set(q.map(qid)); setQueue(left.concat(queue().filter(x => !was.has(qid(x))))); flushing = false; }
  }

  const css = document.createElement('style');
  css.textContent = `#sfbBtn{position:fixed;right:14px;bottom:14px;z-index:9980;font:600 13px system-ui,sans-serif;padding:7px 12px;border-radius:18px;border:1px solid rgba(0,0,0,.18);background:rgba(255,255,255,.92);color:#333;box-shadow:0 2px 8px rgba(0,0,0,.15);cursor:pointer;opacity:.8}
#sfbBtn:hover{opacity:1}#sfbBtn .ct[hidden]{display:none}#sfbBtn .ct{display:inline-block;min-width:16px;margin-left:5px;padding:0 4px;border-radius:8px;background:#e8720c;color:#fff;font-size:12px;line-height:16px;text-align:center}
#sfbM{position:fixed;inset:0;z-index:9990;background:rgba(0,0,0,.5);display:none;align-items:center;justify-content:center;font-family:system-ui,sans-serif}
#sfbM.open{display:flex}#sfbM .box{background:#fff;color:#1a1614;border-radius:14px;width:min(520px,94vw);padding:18px 20px;box-shadow:0 12px 40px rgba(0,0,0,.4);box-sizing:border-box}
#sfbM h3{margin:0 0 4px;font-size:19px}#sfbM .sub{color:#555;font-size:14px;margin-bottom:10px}
#sfbM .tags{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 10px}#sfbM .tags button{border-radius:16px;padding:6px 12px;font:14px system-ui,sans-serif;background:#fff;border:2px solid #9aaabd;color:#1d2a3a;cursor:pointer}
#sfbM .tags button.on{background:#1F5FA8;border-color:#1F5FA8;color:#fff}
#sfbM .tags .g{flex-basis:100%;font:700 12px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#B3261E}#sfbM .tags .g.good{color:#1B5E20;margin-top:4px}
#sfbM label{display:block;font-size:14px;color:#333}#sfbM textarea,#sfbM input{width:100%;box-sizing:border-box;font:15px system-ui,sans-serif;padding:8px 10px;border:1.5px solid #bbb;border-radius:8px;margin:4px 0 10px}
#sfbM textarea{height:110px;resize:vertical}#sfbM .row{display:flex;gap:8px;justify-content:flex-end;align-items:center}
#sfbM .row a{margin-right:auto;font-size:13px;color:#1F5FA8}#sfbM .row button{font:14px system-ui,sans-serif;padding:8px 16px;border-radius:8px;border:1px solid #888;background:#f3f3f3;cursor:pointer}
#sfbM .row button.go{background:#1F5FA8;color:#fff;border-color:#1F5FA8}#sfbM .msg{font-size:13px;min-height:16px;margin-top:6px;color:#B3261E}
#sfbM .wait{font-size:12px;color:#8a4b00;margin:-4px 0 8px}#sfbM .wait:empty{display:none}
#sfbToast{position:fixed;left:50%;bottom:60px;transform:translateX(-50%);background:#222;color:#fff;padding:9px 16px;border-radius:10px;font:14px system-ui,sans-serif;z-index:9995;display:none}
@media print{#sfbBtn,#sfbM,#sfbToast{display:none!important}}`;
  document.head.appendChild(css);
  const FBI = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-4px;margin-right:6px;flex:none"><path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/></svg>';   // Lucide message-square (ISC, lessons/player/vendor/LUCIDE_LICENSE.txt)
  const btn = document.createElement('button'); btn.type = 'button'; btn.id = 'sfbBtn'; btn.title = 'Feedback on the site: ideas, bugs, anything';
  btn.innerHTML = FBI + 'Feedback<span class="ct" hidden></span>';
  const m = document.createElement('div'); m.id = 'sfbM';
  m.innerHTML = `<div class="box" role="dialog" aria-label="Feedback"><h3>${FBI}Feedback</h3><div class="sub">About the site and the lesson player overall. (For one problem or tool, use the 💬 inside a lesson.)</div>
<div class="tags"></div>
<label>Your note<textarea id="sfbText" placeholder="What's wrong, what you like, or an idea to make it better."></textarea></label>
<label id="sfbNameRow">Teacher name (optional)<input id="sfbName" placeholder="So we can ask you about it"></label><div class="wait" id="sfbWait"></div>
<div class="row"><span></span><button type="button" id="sfbCancel">Cancel</button><button type="button" class="go" id="sfbSend">Send</button></div><div class="msg" id="sfbMsg"></div></div>`;
  const toastEl = document.createElement('div'); toastEl.id = 'sfbToast';
  const toast = t => { toastEl.textContent = t; toastEl.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.style.display = 'none', 3200); };
  function count() { const n = queue().length, c = btn.querySelector('.ct'); c.hidden = !n; c.textContent = n; c.title = n + ' note(s) waiting on this device'; }
  const $ = id => document.getElementById(id);
  function open() {
    const pg = open.pg = page(), chip = t => `<button type="button" data-t="${t.replace(/"/g, '&quot;')}">${t}</button>`;
    m.querySelector('.tags').innerHTML = `<div class="g bad">Something wrong?</div>` + pg.bad.concat(['Other']).map(chip).join('') +
      `<div class="g good">What works, or an idea</div>` + GOOD.map(chip).join('');
    m.querySelector('.sub').textContent = (pg.name ? 'About this page: ' + pg.name + '.' : 'About the site.') + ' (For one problem or tool, use the 💬 inside a lesson.)';
    $('sfbText').value = ''; $('sfbMsg').textContent = ''; $('sfbNameRow').style.display = auth().teacher ? 'none' : '';
    const n = queue().length; $('sfbWait').textContent = n ? `${n} note${n === 1 ? ' is' : 's are'} waiting on this device. They will be sent when the tracker can take them.` : '';
    m.classList.add('open'); setTimeout(() => $('sfbText').focus(), 50);
  }
  const close = () => m.classList.remove('open');
  function mount() {
    document.body.appendChild(btn); document.body.appendChild(m); document.body.appendChild(toastEl);
    btn.onclick = open; $('sfbCancel').onclick = close;
    m.addEventListener('click', e => { if (e.target === m) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && m.classList.contains('open')) close(); });
    m.querySelector('.tags').addEventListener('click', e => { const b = e.target.closest('button[data-t]'); if (b) b.classList.toggle('on'); });
    $('sfbSend').onclick = async () => {
      const note = $('sfbText').value.trim(), tags = [...m.querySelectorAll('.tags button.on')].map(b => b.dataset.t);
      if (!note && !tags.length) { $('sfbMsg').textContent = 'Please pick a tag or write a note first.'; return; }
      const a = auth(), T = a.teacher || null, U = uaShort();
      const item = { type: 'general', lesson: 'site', grade: null, title: document.title, view: 'home', slide: null, section: null, page: null,
        kind: tags.join(', ') || 'Other', note: (note || '(no note)') + '\n\nGeneral feedback (the site' + (open.pg && open.pg.name ? ': ' + open.pg.name : '') + ') · ' + location.href, text: note, tags,
        name: T ? (T.name || T.email || '') : $('sfbName').value.trim(), teacher: T ? (T.name || T.email || null) : null, teacherId: T ? (T.id || null) : null,
        problem: null, problemLabel: null, problemText: null, tool: null, toolCfg: null, toolState: null,
        at: new Date().toISOString(), url: location.pathname + location.search + location.hash, ua: U.ua, device: U.device, version: VER,
        cid: Date.now().toString(36) + Math.random().toString(36).slice(2, 8) };
      close();
      try { await sendOne(item); toast('Thank you. Your feedback was sent.'); flush().catch(() => { }); }
      catch (e) { setQueue(queue().concat([item])); toast('Saved on this device. It will be sent when the tracker can take it.'); }
    };
    count(); flush().catch(() => { });
    setInterval(() => flush().catch(() => { }), 3 * 60 * 1000);
    window.addEventListener('online', () => flush().catch(() => { }));
  }
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  window.AwsajSiteFb = { open, flush, queue };
})();
