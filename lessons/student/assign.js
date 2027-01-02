/* Assign (Tim, 23 Dec, mockup A): a teacher ticks the parts of a lesson, or takes a whole assessment, and sends it to Seesaw (one
   PDF to add to an activity: Seesaw has no way in for a website) or Google Classroom (its share link, with the student page).
   Any [data-assign-lesson="lessons/<slug>/"], [data-assign-test="<folder>/<form>"] or [data-assign-nf="G3.L1"] (Number Fluency,
   steps 1 to 3 in assign-nf.js) button opens the panel. The rows ask
   AwsajAssign.on(key) before they draw the button: ON lists what has it: a key = that one, '*' = everything. */
(function () {
  'use strict';
  if (window.AwsajAssign) return;
  const ON = ['*'];   // every lesson and assessment (Tim, 24 Dec)
  const HERE = document.currentScript.src.replace(/assign\.js.*$/, ''), ROOT = new URL('../../', HERE).href, SEESAW = 'https://app.seesaw.me/', MAX = 20;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = HERE + 'assign.css'; document.head.append(css);
  const on = k => ON.includes('*') || ON.includes(k), testOf = u => ((/lessons\/tests\/((?!skills-tracker)[a-z0-9-]+\/[A-Za-z0-9-]+)\.(?:pdf|html)$/.exec(String(u || '')) || [])[1] || '');
  const get = (u, d) => (/\.html$/.test(u) ? need('../player/databundles.js', '__awsajBundles') : Promise.resolve()).then(() => fetch(ROOT + u))   // the sheets are packed on the site: databundles.js opens them
    .then(r => (r.ok ? (/json$/.test(u) ? r.json() : r.text()) : d)).catch(() => d);
  const need = (f, g) => (window[g] ? Promise.resolve(window[g]) : new Promise((ok, no) => { const s = document.createElement('script'); s.src = HERE + f; s.onload = () => ok(window[g]); s.onerror = () => no(new Error('load')); document.head.append(s); })), engine = () => need('parts.js', 'AwsajParts'), google = () => need('form-google.js', 'AwsajFormGoogle').catch(() => null);
  let box, from, job, KEEP = 'awsajAssign:parts';

  function close() { if (!box) return; box.remove(); box = null; job = null; if (from && from.isConnected) from.focus(); }
  const n = i => `<i class="asg-n" aria-hidden="true">${i}</i>`;
  const plural = (c, w) => c + ' ' + w + (c === 1 ? '' : 's');

  // the lesson's parts, with how many problems each has: [key, name, small line, count]
  async function partsOf(slug) {
    const [P, sh, ex, ms, hw, nf] = await Promise.all([engine(), get(`lessons/${slug}/sheet.html`, ''), get(`lessons/${slug}/extra.html`, ''), get('lessons/mastery/list.json', []), get('home/hw_index.json', {}), get('home/nf_index.json', {})]);
    const keys = h => [...h.matchAll(/data-q="([^"]+)"/g)].map(m => m[1]), S = keys(sh);
    return P.PARTS.map(([k, name, , re]) => {
      if (k === 'fluency') return (nf.none || [slug]).includes(slug) ? 0 : [k, name, (/^p?k-/.test(slug) ? 6 : 10) + ' quick facts, this lesson’s level', /^p?k-/.test(slug) ? 6 : 10];
      if (k === 'mastery') return ms.includes(slug) ? [k, name, 'Chart, practice, exit ticket', 0] : 0;
      if (k === 'hw') return (hw.hw || {})[slug] ? [k, name, 'The homework paper', 0] : 0;
      const c = (k === 'extra' ? keys(ex) : S.filter(q => re.test(q) && q !== 'learn')).length;
      return c ? [k, name, plural(c, 'problem'), c] : 0;
    }).filter(Boolean);
  }

  async function open(btn) {
    close(); from = btn;
    const test = btn.dataset.assignTest, nf = btn.dataset.assignNf, slug = String(btn.dataset.assignLesson || '').replace(/\/$/, '').split('/').pop(), my = job = {};
    box = document.createElement('div'); box.className = 'asg'; box.innerHTML = `<div class="asg-b" role="dialog" aria-modal="true" aria-labelledby="asgT"><div class="asg-h"><b id="asgT">Assign</b><button type="button" class="asg-x" aria-label="Close">✕</button></div><div class="asg-c"><p class="asg-w">Opening…</p></div></div>`;
    document.body.append(box); box.onclick = e => { if (e.target === box || e.target.closest('.asg-x')) close(); }; box.querySelector('.asg-x').focus();
    let P, parts = [], set = null, NF = null, G = null;
    try { P = await engine(); if (test) { [set, G] = await Promise.all([P.load({ t: test }), google()]); if (G && !G.on(test)) G = null; if (G) G.ready().catch(() => 0); } else if (nf) await Promise.all([P.nf(), need('assign-nf.js', 'AwsajAssignNF')]); else parts = await partsOf(slug); } catch (e) { if (my === job) box.querySelector('.asg-c').innerHTML = '<p class="asg-w">This could not open. Check the internet, then try again.</p>'; return; }
    if (my !== job) return;
    let title = nf ? '' : test ? set.title : (btn.dataset.assignTitle || (await get(`lessons/${slug}/sheet.html`, '')).replace(/^[^]*?class="title"[^>]*>([^<]*)<[^]*$/, '$1')).trim();
    if (my !== job) return;
    let ticked = ['youdo', 'exit']; try { ticked = JSON.parse(localStorage.getItem(KEEP)) || ticked; } catch (e) { }
    if (!parts.some(p => ticked.includes(p[0]))) ticked = ['youdo', 'exit'];
    if (title) box.querySelector('#asgT').textContent = 'Assign · ' + title;
    const c = box.querySelector('.asg-c');
    c.innerHTML = (nf ? '<div class="asg-nf"></div>' : test ? `<div class="asg-s">${n(1)}<b>What students get</b></div><div class="asg-all"><b>The whole assessment</b><small>${plural(set.items.length, set.items[0].whole ? 'page' : 'question')}. No answers, no Show me.</small></div>`
      : `<div class="asg-s">${n(1)}<b>Choose the parts</b><span class="asg-k" role="status"></span></div><div class="asg-g">${parts.map(p => `<label><input type="checkbox" value="${p[0]}"${ticked.includes(p[0]) ? ' checked' : ''}><i aria-hidden="true"></i><span><b>${p[1]}</b><small>${p[2]}</small></span></label>`).join('')}</div>`) +
      `<div class="asg-s">${n(nf ? 4 : 2)}<b>Choose where</b></div><div class="asg-g"><button type="button" class="asg-go see" data-go="seesaw"><b>Seesaw</b><small>Saves one PDF, then opens Seesaw</small></button><a class="asg-go goo" data-go="google" target="_blank" rel="noreferrer"><b>Google Classroom</b><small>${G ? 'The student page: students write on it' : 'Opens a new post with the link in it'}</small></a>${G ? '<button type="button" class="asg-go frm" data-go="form"><b>Google Form</b><small>A quiz in your Drive. Students see ✓ or ✗</small></button><button type="button" class="asg-go scr" data-go="scores"><b>Get scores</b><small>Reads the Form and marks it like the paper</small></button>' : ''}</div>` +
      `<div class="asg-l"><a data-go="page" target="_blank" rel="noreferrer">See the student page</a><button type="button" data-go="copy">Copy the student link</button><button type="button" data-go="pdf">Get the PDF</button>${nf ? '<button type="button" data-go="key">Get the answer key</button>' : ''}</div><div class="asg-m" role="status"></div>`;
    const msg = c.querySelector('.asg-m'), want = () => [...c.querySelectorAll('input:checked')].map(i => i.value);
    const req = () => (nf ? NF && NF.req() : test ? { t: test } : { l: slug, p: want() });
    const sync = () => {
      if (NF) title = NF.title();
      const w = want(), ok = nf ? !!req() : !!test || w.length, link = ok ? P.link(req()) : '', T = title, days = ok && nf && req().d > 1;
      c.querySelectorAll('[data-go]').forEach(b => { if (b.tagName === 'A') ok ? b.setAttribute('href', b.dataset.go === 'page' ? link : 'https://classroom.google.com/share?' + new URLSearchParams({ url: link, title: T, itemtype: 'assignment', body: 'Open the link. ' + (days ? 'Choose the day. ' : '') + 'Do the problems. Tap Save my work. Add your PDF here, then turn it in.' })) : b.removeAttribute('href'); else b.disabled = !ok; });
      const k = c.querySelector('.asg-k'); if (k) { const m = parts.filter(p => w.includes(p[0])).reduce((a, p) => a + p[3], 0); k.textContent = ok ? plural(w.length, 'part') + (m && !w.some(x => /mastery|hw/.test(x)) ? ' · ' + plural(m, 'problem') : '') : 'Check a part'; }
      msg.innerHTML = '';
    };
    if (!nf) c.onchange = () => { try { localStorage.setItem(KEEP, JSON.stringify(want())); } catch (e) { } sync(); };
    sync();
    if (nf) try {
      const N = await window.AwsajAssignNF.mount(c.querySelector('.asg-nf'), nf, window.AwsajPartsNF, () => { if (NF) sync(); }); if (my !== job) return;
      NF = N; box.querySelector('#asgT').textContent = 'Assign · ' + N.head; sync();
    } catch (e) { console.error(e); if (my === job) c.innerHTML = '<p class="asg-w">This could not open. Check the internet, then try again.</p>'; return; }
    async function makePdf(seesaw, key) {
      const bs = [...c.querySelectorAll('button, input, select')].filter(b => !b.disabled); bs.forEach(b => { b.disabled = true; }); msg.innerHTML = '<p>Making the PDF…</p>'; let h;
      try {
        const s = set || await P.load(Object.assign({ key }, req())), f = await P.pdf(s);
        if (seesaw && f.pages > MAX) h = `<p class="bad">This is ${f.pages} pages. Seesaw takes up to ${MAX}. ${nf ? 'Choose fewer days' : 'Untick a part'}, then try again.</p>`;
        else { P.save(f, title + (key ? ' - answer key' : '')); h = `<p><b>Saved: ${plural(f.pages, 'page')}.</b> It is in your downloads.</p>` + (seesaw ? `<ol><li>In Seesaw, tap <b>+ Add</b>, then <b>Assign Activity</b>.</li><li>Tap <b>Create Activity</b>, upload the PDF, then <b>Save</b>.</li><li>Choose the students, then <b>Assign Now</b>.</li></ol><a class="asg-open" href="${SEESAW}" target="_blank" rel="noreferrer">Open Seesaw</a>` : ''); }
      } catch (e) { console.error(e); h = '<p class="bad">The PDF could not be made. Check the internet, then try again.</p>'; }
      if (my !== job) return; bs.forEach(b => { b.disabled = false; }); msg.innerHTML = h; msg.scrollIntoView({ block: 'nearest' }); const o = msg.querySelector('a'); if (o) o.focus();
    }
    async function makeForm() {
      const bs = [...c.querySelectorAll('button')].filter(b => !b.disabled); bs.forEach(b => { b.disabled = true; }); let h;
      try {
        const f = await G.make(test, title, t => { if (my === job) msg.innerHTML = `<p>${esc(t)}</p>`; }), p = f.paper, last = p.length > 1 ? p.slice(0, -1).join(', ') + ' and ' + p[p.length - 1] : p[0];
        h = `<p><b>Your Form is ready.</b> It is in your Google Drive.</p>` + (p.length ? `<p>${p.length > 1 ? 'Questions' : 'Question'} ${last} ${p.length > 1 ? 'stay' : 'stays'} on paper, because students draw, measure or explain.</p>` : '') +
          // the teacher ticks the students in Google Classroom: no names on our site (Tim, 24 Dec). The Form has no points: the scores come from Get scores (27 Dec)
          `<div class="asg-s asg-s3">${n(3)}<b>Give it to students</b></div><div class="asg-g asg-two"><div><a class="asg-go goo" href="${esc('https://classroom.google.com/share?' + new URLSearchParams({ url: f.view, title, itemtype: 'assignment', body: 'Open the Form. Answer every question, then press Submit.' }))}" target="_blank" rel="noreferrer"><b>Google Classroom</b><small>Opens a new post with the Form in it</small></a><ol><li>Choose your class.</li><li>Press <b>All students</b> and check who gets it.</li><li>Press <b>Assign</b>.</li></ol></div>` +
          `<div><b class="asg-after">After students press Submit</b><ol><li>Open this Assign window again.</li><li>Press <b>Get scores</b>.</li><li>You see each student’s level for every standard. The Form shows only ✓ and ✗, no points.</li></ol></div></div>` +
          `<div class="asg-l"><a href="${esc(f.edit)}" target="_blank" rel="noreferrer">Open the Form</a><a href="${esc(f.view)}" target="_blank" rel="noreferrer">See it as a student</a></div>`;
      } catch (e) { console.error(e); h = `<p class="bad">${esc(G.why(e))}</p>`; }
      if (my !== job) return; bs.forEach(b => { b.disabled = false; }); msg.innerHTML = h; msg.scrollIntoView({ block: 'nearest' }); const o = msg.querySelector('a'); if (o) o.focus();
    }
    // the scores of a Form, on this page only: nothing about a student is kept or sent
    async function getScores(id) {
      const bs = [...c.querySelectorAll('button')].filter(b => !b.disabled); bs.forEach(b => { b.disabled = true; }); let h, R = null; const say = t => { if (my === job) msg.innerHTML = `<p>${esc(t)}</p>`; };
      const day = d => (d ? new Date(d).toLocaleString('en-US', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }) : '');
      try {
        let L = null; if (!id) { L = await G.list(test, title, say); const mine = L.filter(f => f.mine); if (mine.length) L = mine; if (mine.length === 1) id = mine[0].id; if (!mine.length) L.none = 1; }
        if (id) { R = await G.scores(test, id, say); h = R.students.length ? '' : `<p><b>No answers yet.</b> Students press Submit in the Form. Then press Get scores again.</p>`; }
        else if (!L.length) h = '<p><b>There is no Google Form yet.</b> Press Google Form to make one. This finds only the Forms that this site made, in the Google account you chose.</p>';
        else h = (L.none ? '<p><b>We cannot find a Form with the name of this paper.</b> Is it one of these?</p>' : '<p><b>Which Form?</b></p>') + `<div class="asg-fl">${L.slice(0, 30).map(f => `<button type="button" data-form="${esc(f.id)}"><b>${esc(f.name)}</b><small>Made ${esc(day(f.made))}</small></button>`).join('')}</div>`;
      } catch (e) { console.error(e); h = `<p class="bad">${esc(G.why(e, true))}</p>`; }
      if (my !== job) return; bs.forEach(b => { b.disabled = false; });
      if (!R || !R.students.length) { msg.innerHTML = h; msg.scrollIntoView({ block: 'nearest' }); const o = msg.querySelector('button'); if (o) o.focus(); return; }
      const S = window.AwsajScores, wide = box.querySelector('.asg-b'), notes = S.notes(R); let view = 'standard';
      const show = () => { msg.querySelector('.asg-tb').innerHTML = S.table(R, view); msg.querySelectorAll('[data-view]').forEach(b => b.setAttribute('aria-pressed', b.dataset.view === view)); };
      wide.classList.add('wide'); c.classList.add('scores');
      msg.innerHTML = `<div class="asg-s"><b>Scores, marked like the paper</b><span class="asg-k">${plural(R.students.length, 'student')} · ${plural(R.total, 'question')}</span></div><p class="asg-ru">${esc(S.RULE)}</p>${notes.map(x => `<p class="asg-no">${x}</p>`).join('')}` +
        `<div class="asg-cs"><button type="button" class="asg-ch" data-view="standard">By standard</button><button type="button" class="asg-ch" data-view="question">By question</button><button type="button" class="asg-ch pr" data-print>Print</button><button type="button" class="asg-ch" data-back>Back</button></div><div class="asg-tb" tabindex="0" role="region" aria-label="Scores"></div><p class="asg-ru">This table is not saved. Print it, or press Get scores again.</p>`;
      show(); c.scrollTop = 0; msg.querySelector('[data-view]').focus();
      msg.onclick = e => {
        const b = e.target.closest('button'); if (!b) return;
        if (b.dataset.view) { view = b.dataset.view; show(); }
        if ('back' in b.dataset) { wide.classList.remove('wide'); c.classList.remove('scores'); msg.onclick = null; msg.innerHTML = ''; c.querySelector('[data-go=scores]').focus(); }
        if ('print' in b.dataset) printScores(`<h1>${esc(R.name || title)}</h1><p>${esc(S.RULE)}</p>${notes.map(x => `<p>${x}</p>`).join('')}${S.table(R, view)}`);
      };
    }
    function printScores(html) {   // in a frame of its own, so that only the table is on the paper
      const f = document.createElement('iframe'); f.setAttribute('aria-hidden', 'true'); f.style.cssText = 'position:fixed;left:-3000px;width:1100px;height:700px;border:0';
      f.onload = () => { const w = f.contentWindow; w.onafterprint = () => f.remove(); w.focus(); w.print(); };
      f.srcdoc = `<!doctype html><html lang="en"><meta charset="utf-8"><title>Scores</title><link rel="stylesheet" href="${esc(HERE)}assign.css"><style>@page{size:A4 landscape;margin:10mm}body{margin:0;font:400 11pt/1.35 Archivo,Arial,sans-serif;color:#1A1614;-webkit-print-color-adjust:exact;print-color-adjust:exact}h1{font-size:16pt;margin:0 0 2mm}p{margin:0 0 2mm}</style><body class="asg-pr">${html}</body></html>`; document.body.append(f);
    }
    c.onclick = async e => {
      const pick = e.target.closest('[data-form]'); if (pick) { getScores(pick.dataset.form); return; }
      const b = e.target.closest('[data-go]'), g = b && b.dataset.go; if (!g) return;
      if (g === 'form') makeForm();
      if (g === 'scores') getScores('');
      if (/^(seesaw|pdf|key)$/.test(g)) makePdf(g === 'seesaw', g === 'key');
      if (g === 'copy') { const l = P.link(req()); try { await navigator.clipboard.writeText(l); msg.innerHTML = '<p><b>Link copied.</b></p>'; } catch (er) { msg.innerHTML = `<p>Copy this link:</p><input class="asg-u" readonly value="${esc(l)}">`; msg.querySelector('input').select(); } }
    };
  }
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-assign-lesson],[data-assign-test],[data-assign-nf]'); if (b) { e.preventDefault(); open(b); } });
  document.addEventListener('keydown', e => {
    if (!box) return; if (e.key === 'Escape') { e.stopPropagation(); close(); return; }
    if (e.key !== 'Tab') return; const f = [...box.querySelectorAll('button:not(:disabled),input:not(:disabled),select:not(:disabled),a[href]')], a = document.activeElement;   // Tab stays in the panel
    if (e.shiftKey ? a === f[0] : a === f[f.length - 1]) { e.preventDefault(); f[e.shiftKey ? f.length - 1 : 0].focus(); }
  }, true);
  window.AwsajAssign = { on, testOf };
})();
