/* The lesson sequence timeline (Tim, 5 Dec, night: handoff/SPED_ELL_DECISIONS.md "Lesson sequence timeline", mockup B,
   centred). A thin row at the very bottom of the lesson screen, under the tool bar, so a teacher always sees where this
   lesson is in the sequence: the units side by side in pills ("Unit: Shape"), the lessons as dots (filled = done, the
   ring = this lesson, kept at the centre), the assessments as diamonds (purple: strand assessment; green: pre-assessment;
   red: post-assessment, STOP; red outline: the CCSS assessment at the end of a domain); the units after this one in blue,
   the next grade in amber. ‹ and › beside the strip go to the previous or next lesson or assessment.
   Hover, focus or a long press on a mark: its name, "Lesson n of N", unit and standard (an assessment: what and when to
   give it). A click goes there: the lesson page, or the assessment in the paper player (its PDF when it has no items).
   The pathway is the one the teacher came from: ?pw=grade or ?pw=<strand> on the address (the intervention ladder adds
   &pw=<strand> to the hash, #slides&pw=<strand>), else the home page's choice (localStorage awsaj_pathway), grade level by default. Grade level: every grade, in the
   class's pacing (awsajAssess:pace). Intervention: the strand's rungs grade to grade, the strand assessment first, in the
   ladder's view (critical steps, or the full chain: awsajPathway:view).
   Data: home/sequence.json and home/sequence-intervention.json (built by home/build_sequence.js), one file per pathway.
   On the A+ layout (slides, Sheet view and the paper player): the slide area and the tool bar move up by the row's height
   (A+ frame). Settings has "Lesson sequence timeline" (on by default; localStorage awsajPlayer:seqbar). */
(function () {
  'use strict';
  if (window.AwsajSeq) return;
  const S = window.AwsajSeq = { ready: false };
  const root = document.documentElement;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : '';
  const SITE = DIR ? new URL('../../', DIR) : new URL('../../', location.href);
  const ROW = 44;
  const Q = new URLSearchParams(location.search);
  const L = window.LESSON || {};
  const LS = { get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }, set(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { } } };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const GN = { PK: 'PK4', K: 'Kindergarten' };
  const gname = g => GN[g] || (/^G\d$/.test(g || '') ? 'Grade ' + g.slice(1) : g || '');
  const gshort = g => g === 'PK' ? 'PK4' : g === 'K' ? 'K' : gname(g);
  /* The title slide's grade line and "ENRICHMENT · BEYOND CCSS" tag were made from the lesson's own folder: a Grade 4 class could
     read "Grade 3 · …", or see a tag that is only true for Grade 3. They follow the calendar that opened the lesson: ?cg=<grade> on
     its address (home/home.js, and this file's own marks). Opened any other way (search, a strand): no calendar grade, so none is shown. */
  const CALG = (Q.get('cg') || '').toUpperCase(), calGrade = /^(PK|K|G[1-5])$/.test(CALG) ? CALG : '';
  (function titleLine() {
    if (!L.grade && !document.querySelector('#stage > section[data-sec="Title"] .meta')) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', titleLine, { once: true }); return; }
    const m = document.querySelector('#stage > section[data-sec="Title"] .meta'), own = String(L.grade || '').toUpperCase();
    if (m) { const a = m.textContent.split(' \u00b7 '); if (/^(PK4?|Kindergarten|Grade \d)$/.test(a[0])) m.textContent = (calGrade ? [gname(calGrade)] : []).concat(a.slice(1)).join(' \u00b7 '); }
    if (!calGrade || calGrade !== own) document.querySelectorAll('#stage .enrbadge').forEach(e => { e.hidden = true; e.style.display = 'none'; });
  })();
  const wkName = w => (w ? 'Week ' + parseInt(String(w).slice(1), 10) : '');
  const isOn = () => LS.get('awsajPlayer:seqbar', 'on') !== 'off';

  /* ---------------------------------------------------------------- where this page is */
  const sitePath = u => { try { const x = new URL(u, location.href); return x.pathname.startsWith(SITE.pathname) ? decodeURIComponent(x.pathname.slice(SITE.pathname.length)) : ''; } catch (e) { return ''; } };
  // a lesson: lessons/<slug>/; a paper of a lesson (homework, warm-up): its lesson; an assessment: its file
  function here() {
    const p = sitePath(location.href).replace(/(index|group)\.html$/, '');
    if (/^lessons\/paper\/?$/.test(p)) {
      const pdf = Q.get('pdf'), src = Q.get('src') || '', back = Q.get('back') || '';
      if (pdf) return { h: String(pdf).replace(/^\/+/, '').replace(/-key\.pdf$/i, '.pdf') };
      const m = /^\/?lessons\/papers\/([^/]+)\//.exec(src) || /^\/?lessons\/([^/]+)\/?$/.exec(back);
      return m && !/^(fluency|tests)$/.test(m[1]) ? { path: 'lessons/' + m[1] + '/' } : null;
    }
    return /^lessons\/[^/]+\/$/.test(p) ? { path: p } : null;
  }

  /* ---------------------------------------------------------------- the sequence for this page */
  const getJson = u => fetch(new URL(u, SITE).href).then(r => (r.ok ? r.json() : null)).catch(() => null);
  let SEQ = null;       // { kind, items:[{it, i}], pills, L, cur, label, q }
  function pick(list, me, sq) {
    const ok = x => (me.h ? x.it.h === me.h : x.it.k === 'l' && S._L[x.it.l][0] === me.path);
    if (sq != null) { const j = list.findIndex(x => x.i === sq); if (j >= 0 && ok(list[j])) return j; }
    const all = list.map((x, j) => (ok(x) ? j : -1)).filter(j => j >= 0);
    if (!all.length) return -1;
    const g = calGrade || String(L.grade || '').toUpperCase();
    return all.find(j => !list[j].it.o && list[j].it.g === g) ?? all.find(j => list[j].it.g === g) ?? all.find(j => !list[j].it.o) ?? all[0];
  }
  async function load() {
    const me = here(); if (!me) return null;
    const hpw = (location.hash.match(/(?:^#|&)pw=([^&]+)/) || [])[1];
    const qpw = Q.get('pw') || (hpw ? decodeURIComponent(hpw) : null), sq = Q.get('sq') != null ? parseInt(Q.get('sq'), 10) : null;
    const wantI = qpw ? qpw !== 'grade' : !calGrade && LS.get('awsaj_pathway', 'grade') === 'intervention';
    if (wantI) {
      const d = await getJson('home/sequence-intervention.json');
      if (d && d.strands) {
        S._L = d.L;
        const full = LS.get('awsajPathway:view', 'crit') === 'full';
        const tryS = id => { const s = d.strands[id]; if (!s) return null;
          let list = s.items.map((it, i) => ({ it, i })).filter(x => full || x.it.k !== 'l' || x.it.c);
          let cur = pick(list, me, id === qpw ? sq : null);
          if (cur < 0 && !full) { list = s.items.map((it, i) => ({ it, i })); cur = pick(list, me, id === qpw ? sq : null); }
          return cur >= 0 ? { kind: 'intervention', strand: id, name: s.name, items: list, pills: s.pills, cur, q: 'pw=' + encodeURIComponent(id) } : null; };
        const order = [qpw && qpw !== 'grade' ? qpw : null, LS.get('awsajSeq:strand', null)].filter(Boolean).concat(Object.keys(d.strands));
        for (const id of order) { const r = tryS(id); if (r) { LS.set('awsajSeq:strand', id); return r; } }
      }
    }
    const d = await getJson('home/sequence.json');
    if (!d || !d.paces) return null;
    S._L = d.L;
    const pace = ['Standard', 'Priority', 'Essential'].find(p => p === LS.get('awsajAssess:pace', 'Standard')) || 'Standard';
    const P = d.paces[pace] || d.paces.Standard, had = {};
    // the rule line on Assessments: a strand assessment before the strand is FIRST taught, so one mark for each strand in a grade
    const list = P.items.map((it, i) => ({ it, i })).filter(({ it }) => { if (it.k !== 's') return true; const k = it.g + '|' + it.sn; if (had[k]) return false; had[k] = 1; return true; });
    const cur = pick(list, me, qpw === 'grade' ? sq : null);
    return cur >= 0 ? { kind: 'grade', pace, items: list, pills: P.pills, units: d.units || {}, cur, q: 'pw=grade' } : null;
  }

  /* ---------------------------------------------------------------- words */
  const lessonOf = it => S._L[it.l] || ['', '', ''];
  function unitName(it) { return SEQ.kind === 'grade' ? (SEQ.units[it.u] || it.u || '') : (it.un || ''); }
  function rungName(p) { const P = SEQ.pills[p]; return P && P.g ? gname(P.g) + ' rung' + (P.t ? ' (' + P.t + ')' : '') : ''; }
  function nOfN(j) {
    const x = SEQ.items[j].it, same = SEQ.kind === 'grade' ? (y => y.k === 'l' && !y.o && y.g === x.g && y.u === x.u) : (y => y.k === 'l' && y.p === x.p);
    if (SEQ.kind === 'grade' && (x.o || !x.u)) return null;
    const ls = SEQ.items.filter(y => same(y.it)); const n = ls.findIndex(y => y.it === x);
    return n >= 0 ? { n: n + 1, N: ls.length } : null;
  }
  const state = j => (j < SEQ.cur ? 'done' : j === SEQ.cur ? 'today' : j === SEQ.cur + 1 ? 'next' : '');
  function tipHtml(j) {
    const x = SEQ.items[j].it, st = state(j), stw = st === 'today' ? ' · this lesson' : st === 'next' ? ' · next' : st === 'done' ? ' · done' : '';
    const gr = x.g ? gname(x.g) : '';
    if (x.k === 'l') {
      const l = lessonOf(x), nn = nOfN(j), un = unitName(x);
      const head = nn ? 'Lesson ' + nn.n + ' of ' + nn.N : SEQ.kind === 'grade' && x.y ? x.y.replace(/ lesson$/, '') + ' lesson' : 'Lesson';
      const where = SEQ.kind === 'grade' ? [un && !x.o ? 'Unit: ' + un : (x.y && un ? x.y + ' of Unit: ' + un : ''), l[2]] : [rungName(x.p), un ? 'Unit: ' + un : '', l[2]];
      const pc = placeOf(j), wkw = pc ? (pc.wk ? wkName(pc.wk) + ' · lesson ' + pc.i + ' of ' + pc.n : '') : window.AwsajWhen ? '' : wkName(x.w);   // re-audit 20 Dec: the school calendar's week
      return `<b>${esc(head + (st === 'today' ? ' · this lesson' : stw))}</b><span class="t">${esc(l[1])}</span><small>${esc(where.filter(Boolean).join(' · '))}</small>` +
        `<small>${esc([x.og ? gname(x.og) + ' lesson' : '', SEQ.kind === 'grade' ? [gr, wkw].filter(Boolean).join(', ') : ''].filter(Boolean).join(' · '))}${l[0] ? '' : ' Not built yet.'}</small>`;
    }
    const un = unitName(x), when = SEQ.kind === 'grade' ? [gr, wkName(x.w)].filter(Boolean).join(', ') : '';
    const nb = x.h ? '' : '<small>Coming: not on the site yet.</small>';
    if (x.k === 's') return SEQ.kind === 'grade'
      ? `<b>Strand assessment Form ${esc(x.f || 'A')}${esc(stw)}</b><span class="t">${esc(x.sn || '')}</span><small>Required. Give it before the strand is first taught: before Unit: ${esc(un)} (${esc(when)}).</small>${nb}`
      : `<b>Strand assessment${esc(stw)}</b><span class="t">${esc(x.sn || SEQ.name)}</span><small>Required. Give Form A before the strand is first taught. It shows the grade each student starts at. Form B is the retest, at the end of the domain.</small>${nb}`;
    if (x.k === 'pre') return SEQ.kind === 'grade'
      ? `<b>Unit pre-assessment${esc(stw)}</b><span class="t">Unit: ${esc(un)} (${esc(SEQ.pace)})</span><small>First day of the unit, before its first lesson (${esc(when)}).</small>${nb}`
      : `<b>Rung pre-assessment${esc(stw)}</b><span class="t">${esc(rungName(x.p))}</span><small>First day of the rung, at the grade where the strand assessment places the student.</small>${nb}`;
    if (x.k === 'post') return SEQ.kind === 'grade'
      ? `<b>Unit post-assessment · STOP${esc(stw)}</b><span class="t">End of Unit: ${esc(un)} (${esc(SEQ.pace)})</span><small>Last day of the unit (${esc(when)}). Give it before the next unit.</small>${nb}`
      : `<b>Rung post-assessment · STOP${esc(stw)}</b><span class="t">End of the ${esc(rungName(x.p))}</span><small>Last day of the rung. Give it before the next rung.</small>${nb}`;
    if (x.k === 'x') return `<b>Domain assessment${esc(stw)}</b><span class="t">${esc(x.dn || '')}</span><small>Required. At the end of the domain. My Teaching shows the day for your group.</small>${nb}`;
    return '';
  }
  function label(j) { const x = SEQ.items[j].it; if (x.k === 'l') return lessonOf(x)[1];
    const m = /<b>([^<]*)<\/b><span class="t">([^<]*)</.exec(tipHtml(j)); return m ? (m[1] + ': ' + m[2]).replace(/&amp;/g, '&') : ''; }

  /* ---------------------------------------------------------------- where a mark goes */
  function href(j) {
    const x = SEQ.items[j].it, i = SEQ.items[j].i, q = SEQ.q + '&sq=' + i + (SEQ.kind === 'grade' && x.g ? '&cg=' + x.g : '');
    if (x.k === 'l') { const p = lessonOf(x)[0]; return p ? new URL(p + '?' + q, SITE).href : ''; }
    if (!x.h) return '';
    if (/^https?:/.test(x.h)) return x.h;
    if (x.pp) return new URL('lessons/paper/?pdf=' + encodeURIComponent(x.h).replace(/%2F/g, '/') + '&' + q, SITE).href;
    return new URL(x.h, SITE).href;
  }
  const outside = u => !u.startsWith(SITE.href) || /\.pdf($|\?)/i.test(u);
  function go(j) {
    const u = href(j); if (!u) return;
    if (outside(u)) { window.open(u, '_blank', 'noopener'); return; }
    location.href = u;
  }
  const step = d => { for (let j = SEQ.cur + d; j >= 0 && j < SEQ.items.length; j += d) if (href(j)) return j; return -1; };

  /* ---------------------------------------------------------------- the row */
  let row, vp, tr, prevB, nextB, tip, marks = [];
  const W = 150;        // marks drawn either side of this one (the rest is far off screen)
  function pillClass(p, g) {
    const P = SEQ.pills[p] || {}, cp = SEQ.items[SEQ.cur].it.p, cg = SEQ.items[SEQ.cur].it.g;
    if (P.k === 'start') return 'start';
    if (p === cp) return 'now';
    if (P.k === 'other' || P.k === 'enrich') return 'other' + (p < cp ? ' past' : '');
    if (p === cp) return 'now';
    if (p < cp) return 'past';
    return SEQ.kind === 'grade' && g !== cg ? 'ng' : 'next';
  }
  function pillLabel(p) {
    const P = SEQ.pills[p] || {};
    if (SEQ.kind === 'grade') return P.t || '';
    if (P.k === 'start') return 'Start';
    return 'Rung: ' + gshort(P.g);
  }
  function draw() {
    const a = Math.max(0, SEQ.cur - W), b = Math.min(SEQ.items.length, SEQ.cur + W + 1);
    let h = '', open = null, lastG = null; marks = [];
    const cg = SEQ.items[SEQ.cur].it.g;
    for (let j = a; j < b; j++) {
      const x = SEQ.items[j].it;
      if (x.p !== open) {
        if (open !== null) h += '</span>';
        const g = x.g || (SEQ.pills[x.p] || {}).g;
        if (SEQ.kind === 'grade' && g !== lastG && lastG !== null) h += `<span class="sq-gr ${g === cg ? 'now' : j < SEQ.cur ? 'past' : ''}">${esc(gname(g))}</span>`;
        lastG = g; open = x.p;
        h += `<span class="sq-u ${pillClass(x.p, g)}" data-pill="${x.p}"><span class="sq-ul">${esc(pillLabel(x.p))}</span>`;
      }
      const u = href(j), cls = j < SEQ.cur ? ' f' : j === SEQ.cur ? ' c' : '';
      const mk = x.k === 'l' ? 'sq-d' + (u ? cls : ' nb' + (j === SEQ.cur ? ' c' : '')) : 'sq-a ' + x.k + (u ? cls : ' nb' + (j === SEQ.cur ? ' c' : ''));
      h += `<a class="sq-i ${mk}" data-j="${j}" data-k="${x.k}"${u ? ` href="${esc(u)}"` : ''} tabindex="${j === SEQ.cur ? 0 : -1}" aria-label="${esc(label(j))}"${j === SEQ.cur ? ' aria-current="step"' : ''}></a>`;
    }
    if (open !== null) h += '</span>';
    tr.innerHTML = h;
    marks = [...tr.querySelectorAll('.sq-i')];
    const pj = step(-1), nj = step(1);
    prevB.disabled = pj < 0; nextB.disabled = nj < 0;
    prevB.title = pj < 0 ? 'The start of the pathway' : 'Previous: ' + label(pj); nextB.title = nj < 0 ? 'The end of the pathway' : 'Next: ' + label(nj);
    prevB.setAttribute('aria-label', prevB.title); nextB.setAttribute('aria-label', nextB.title);
    prevB.dataset.j = pj; nextB.dataset.j = nj;
    layout(false);
  }
  // the viewport fills the row between ‹ and ›; the track moves so this lesson sits at its centre
  function layout(anim) {
    if (!row || !SEQ || !row.offsetWidth) return;
    const room = row.clientWidth - 16 - 2 * 40 - 2 * 8;
    vp.style.width = Math.max(120, room) + 'px';
    const c = tr.querySelector('.sq-i[aria-current]'); if (!c || !c.offsetParent) return;
    tr.classList.toggle('anim', !!anim);
    tr.style.transform = 'none';
    const x = c.offsetLeft + c.offsetWidth / 2 + (c.offsetParent === tr ? 0 : c.offsetParent.offsetLeft);
    tr.style.transform = `translateX(${Math.round(vp.clientWidth / 2 - x)}px)`;
  }
  function showTip(el) {
    const j = +el.dataset.j; if (!tip) { tip = document.createElement('div'); tip.id = 'sqTip'; tip.setAttribute('role', 'tooltip'); tip.hidden = true; document.body.appendChild(tip); }
    tip.innerHTML = tipHtml(j); tip.hidden = false; tip.dataset.j = j;
    const r = el.getBoundingClientRect(), w = tip.offsetWidth, cx = r.left + r.width / 2;
    const left = Math.max(6, Math.min(innerWidth - w - 6, cx - 24));
    tip.style.left = left + 'px'; tip.style.top = (row.getBoundingClientRect().top - 10 - tip.offsetHeight) + 'px';
    tip.style.setProperty('--ax', Math.round(cx - left) + 'px');
  }
  const hideTip = () => { if (tip) tip.hidden = true; };

  function build() {
    if (!document.querySelector('link[href*="seqbar.css"]') && DIR) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'seqbar.css'; document.head.appendChild(l); }
    row = document.createElement('nav'); row.id = 'seqbar';
    row.setAttribute('aria-label', SEQ.kind === 'grade' ? 'Lesson sequence: grade level pathway (' + SEQ.pace + ')' : 'Lesson sequence: intervention pathway, ' + SEQ.name);
    row.innerHTML = '<button type="button" class="sq-nav pv" data-sq="prev">‹</button><div class="sq-vp"><div class="sq-tr" role="list"></div></div><button type="button" class="sq-nav nx" data-sq="next">›</button>';
    document.body.appendChild(row);
    vp = row.querySelector('.sq-vp'); tr = row.querySelector('.sq-tr'); prevB = row.querySelector('.pv'); nextB = row.querySelector('.nx');
    [prevB, nextB].forEach(b => b.addEventListener('click', () => { const j = +b.dataset.j; if (j >= 0) go(j); }));
    // hover and focus: the tooltip; a long press on touch: the tooltip (and no click)
    tr.addEventListener('pointerover', e => { const m = e.target.closest('.sq-i'); if (m && e.pointerType !== 'touch') showTip(m); });
    tr.addEventListener('pointerout', e => { const m = e.target.closest('.sq-i'); if (m && !m.contains(e.relatedTarget)) hideTip(); });
    tr.addEventListener('focusin', e => { const m = e.target.closest('.sq-i'); if (m) showTip(m); });
    tr.addEventListener('focusout', hideTip);
    let lp = 0, lpDone = false;
    tr.addEventListener('pointerdown', e => { const m = e.target.closest('.sq-i'); lpDone = false; if (!m || e.pointerType === 'mouse') return; clearTimeout(lp); lp = setTimeout(() => { lpDone = true; showTip(m); }, 450); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => tr.addEventListener(t, () => clearTimeout(lp)));
    tr.addEventListener('contextmenu', e => { if (e.target.closest('.sq-i')) e.preventDefault(); });
    tr.addEventListener('click', e => {
      const m = e.target.closest('.sq-i'); if (!m) return; e.preventDefault();
      if (lpDone) { lpDone = false; setTimeout(hideTip, 1800); return; }
      go(+m.dataset.j);
    });
    // the keys: ← → move along the marks, Home this lesson, Enter goes; the slide keys do not see them
    tr.addEventListener('keydown', e => {
      const m = e.target.closest('.sq-i'); if (!m) return;
      const i = marks.indexOf(m); let k = -1;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') k = Math.min(marks.length - 1, i + 1);
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') k = Math.max(0, i - 1);
      else if (e.key === 'Home') k = marks.findIndex(x => x.hasAttribute('aria-current'));
      else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); go(+m.dataset.j); return; }
      else if (e.key === 'Escape') { hideTip(); m.blur(); }
      e.stopPropagation();
      if (k >= 0) { e.preventDefault(); m.tabIndex = -1; marks[k].tabIndex = 0; marks[k].focus({ preventScroll: true }); keep(marks[k]); }
    });
    addEventListener('resize', () => { layout(false); hideTip(); });
    draw();
    requestAnimationFrame(() => layout(true));
  }
  // a mark moved to with the keys stays in view
  function keep(m) {
    const v = vp.getBoundingClientRect(), r = m.getBoundingClientRect();
    if (r.left > v.left + 40 && r.right < v.right - 40) return;
    const t = new DOMMatrix(getComputedStyle(tr).transform).m41;
    tr.classList.add('anim'); tr.style.transform = `translateX(${Math.round(t + (v.left + v.width / 2) - (r.left + r.width / 2))}px)`;
  }

  /* ---------------------------------------------------------------- the frame: room for the row under the tool bar */
  let AP = null, base = null, origFrame = null;
  function frame() {
    if (!AP || !origFrame) return;
    const on = isOn() && !!SEQ;
    // the one-top-bar layout (coach.js, 44a): the row lives in the bottom bar's Unit pop-up, so it takes no room
    const pop = root.classList.contains('ly44');
    root.classList.toggle('sq-on', on && !pop);
    origFrame(base.h, base.b + (on && !pop ? ROW : 0));
    if (on) requestAnimationFrame(() => layout(false));
    try { window.AwsajBar && window.AwsajBar.sync(); } catch (e) { }
  }
  function hook() {
    AP = window.AwsajAplus;
    if (!AP || typeof AP.frame !== 'function' || AP.frame._sq) return;
    const cs = getComputedStyle(root);
    base = { h: parseFloat(cs.getPropertyValue('--ap-hdr')) || 64, b: (v => isNaN(v) ? 92 : v)(parseFloat(cs.getPropertyValue('--ap-bar'))) };
    origFrame = AP.frame;
    AP.frame = (h, b) => { base = { h, b }; frame(); };
    AP.frame._sq = 1;
  }
  function setOn(on) { LS.set('awsajPlayer:seqbar', on ? null : 'off'); frame(); syncSettings(); }

  /* ---------------------------------------------------------------- Settings: on or off (on by default) */
  function syncSettings() { document.querySelectorAll('[data-sqset]').forEach(b => { const on = isOn(); b.setAttribute('aria-checked', String(on)); b.classList.toggle('on', on); }); }
  function injectSettings() {
    const ap = document.querySelector('#apSet .cols > div');
    if (!ap || document.querySelector('#apSet [data-sqset]')) return;
    const sec = document.createElement('div'); sec.className = 'sec sqset';
    sec.innerHTML = '<h4>Lesson sequence</h4><div class="ap-sw-row"><span><b>Lesson sequence timeline</b><small>The thin row at the very bottom: the units, lessons and assessments, this lesson at the centre. Off: hidden.</small></span>' +
      '<button type="button" class="ap-tg" role="switch" data-sqset aria-checked="false" aria-label="Lesson sequence timeline"></button></div>';
    sec.querySelector('[data-sqset]').onclick = e => { e.stopPropagation(); setOn(!isOn()); };
    ap.appendChild(sec); syncSettings();
  }

  /* ---------------------------------------------------------------- start once A+ is ready */
  let tries = 0;
  (async function wait() {
    if (!root.classList.contains('aplus')) { if (tries++ < 100) return setTimeout(wait, 100); return; }   // the classic player: no row
    const A = window.AwsajAplus;
    if (!(A && A.ready && typeof A.frame === 'function') && tries++ < 200) return setTimeout(wait, 60);
    if (!(A && typeof A.frame === 'function')) return;
    const calP = calReady();   // re-audit 20 Dec: the school calendar (home/when.js + home/calendar.js), as Home and My Teaching count
    SEQ = await load();
    await calP;
    hook();
    new MutationObserver(() => { if (document.querySelector('#apSet .cols') && !document.querySelector('#apSet [data-sqset]')) injectSettings(); }).observe(document.body, { childList: true, subtree: true });
    if (!SEQ) { S.ready = true; S.none = true; return; }
    build(); frame();
    S.ready = true;
    whereWeAre().catch(() => { });
  })();
  /* Intervention pathway (Tim, 22 Dec: the audit): the "Where we are" slide is made with the grade level order. A teacher who
     came from a strand gets that strand's own last and next lessons on it, with the teacher's words for it (notes, Guide).
     Each card is the neighbour lesson's own Today card (its picture, title and "we" words), read from that lesson's page.
     Grade level pathway (Audit 4.0, 1 Jan): the slide kept one fixed order whatever the pacing. Its last and next lessons are now the
     ones on the school calendar at the teacher's own pacing (AwsajWhen.around); a slide that already says them, or a lesson that is
     not on that calendar, stays as it is. */
  async function whereWeAre() {
    const sec = document.querySelector('#stage > section[data-sec="Where we are"]'), path = sec && sec.querySelector('.wwa-path'), today = path && path.querySelector('.wwa-card.today');
    if (!today) return;
    const g = SEQ.kind === 'grade' ? gradeNear() : null; if (SEQ.kind === 'grade' && !g) return;
    const near = d => { if (g) return d < 0 ? g.last : g.next; for (let j = SEQ.cur + d; SEQ.items[j]; j += d) if (SEQ.items[j].it.k === 'l' && lessonOf(SEQ.items[j].it)[0]) return lessonOf(SEQ.items[j].it)[0]; return ''; };
    const esc = s => String(s).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
    const read = async p => { if (!p) return null;
      const url = new URL(p.replace(/\/?$/, '/index.html'), SITE).href, r = await fetch(url); if (!r.ok) throw new Error('no page');
      const t = await r.text(), d = new DOMParser().parseFromString(t, 'text/html'), c = d.querySelector('section[data-sec="Where we are"] .wwa-card.today'), o = OWN[p.replace(/^.*\/(?=[^/]+\/?$)|\/$/g, '')]; if (!c && o) return { pic: o[2], title: o[0], words: esc(o[1]), n: o[1].length, say: o[1] }; if (!c) throw new Error('no card');
      c.querySelectorAll('img[src]').forEach(i => i.setAttribute('src', new URL(i.getAttribute('src'), url).href));
      const full = (t.match(/STUDENTS: (?:Last lesson we learned to .*?\. )?This lesson we will explore how to (.*?)\.(?: This will help us understand how to |\\n)/) || [])[1];
      const b = c.querySelector('.wwa-txt b'), txt = document.createElement('textarea'); txt.innerHTML = full ? JSON.parse('"' + full + '"') : esc(b.textContent);
      return { pic: c.querySelector('.wwa-pic').innerHTML, title: c.querySelector('.wwa-ttl').textContent, words: b.innerHTML, n: b.textContent.length, say: txt.value }; };
    // four lessons have no "Where we are" slide of their own, so their card is written here: title, "we" words, picture
    const pic = s => `<svg viewBox="0 0 200 120" width="200" height="120" stroke="#222" stroke-width="3" font-family="inherit">${s}</svg>`;
    const boxes = (n, x, y, w, h, f) => Array.from({ length: n }, (_, i) => `<rect x="${x + i * w}" y="${y}" width="${w}" height="${h}" fill="${f}"/>`).join('');
    const words = (x, y, s, n) => `<text x="${x}" y="${y}" font-size="${n || 24}" font-weight="700" text-anchor="middle" fill="#222" stroke="none">${s}</text>`;
    const OWN = {
      'k-equal-parts': ['Equal parts', 'check if the parts are the same size', pic(boxes(2, 40, 20, 60, 80, '#8fc1ea'))],
      'g3-one-step-multiplication-and-division-word-problems': ['One-step multiplication and division word problems', 'draw a bar to solve a word problem', pic(boxes(4, 20, 38, 40, 44, '#8fc1ea') + [40, 80, 120, 160].map(x => words(x, 68, '3')).join(''))],
      'g3-draw-scaled-picture-and-bar-graphs': ['Draw scaled picture and bar graphs', 'draw a picture graph and a bar graph with a key of 2, 5 or 10', pic('<path d="M30 10V105H180" fill="none"/><rect x="50" y="65" width="28" height="40" fill="#8fc1ea"/><rect x="95" y="25" width="28" height="80" fill="#f2b84b"/><rect x="140" y="45" width="28" height="60" fill="#8cc98f"/>')],
      'g5-convert-customary-units-of-weight-and-capacity': ['Convert customary units of weight and capacity', 'convert pounds, ounces, gallons, quarts, pints and cups', pic('<rect x="8" y="35" width="184" height="50" rx="10" fill="#fff"/>' + words(100, 68, '1 lb = 16 oz'))]
    };
    const [a, z] = await Promise.all([read(near(-1)), read(near(1))]);
    const size = (n, x, y) => (n > y ? ' xlong' : n > x ? ' long' : '');
    const card = (k, lab, frame, x) => { const pre = 'wwp' + k[0] + '-', ids = [...x.pic.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]).sort((p, q) => q.length - p.length);
      let pic = x.pic; ids.forEach(i => { pic = pic.split(`id="${i}"`).join(`id="${pre + i}"`).split(`url(#${i})`).join(`url(#${pre + i})`).split(`href="#${i}"`).join(`href="#${pre + i}"`); });
      return `<div class="wwa-card ${k}"><div class="wwa-lab">${lab}</div><div class="wwa-pic">${pic}</div><div class="wwa-ttl${size(x.title.length, 24, 44)}">${esc(x.title)}</div>` +
        `<div class="wwa-txt${size(frame.length + 1 + x.n, 74, 100)}">${frame} <b>${x.words}</b>.</div></div>`; };
    const arr = '<div class="wwa-arr">➜</div>';
    path.querySelectorAll('.wwa-card.last, .wwa-card.next, .wwa-arr').forEach(e => e.remove());
    if (a) today.insertAdjacentHTML('beforebegin', card('last', 'Last lesson', 'Last lesson we learned to', a) + arr);
    if (z) today.insertAdjacentHTML('afterend', arr + card('next', 'Next', 'This will help us understand how to', z));
    // the words: the note and the Guide, sentence by sentence
    const i = [...document.querySelectorAll('#stage > section')].indexOf(sec), me = selfWords() || '';
    const stu = (a ? `Last lesson we learned to ${a.say}. ` : '') + `This lesson we will explore how to ${me}.` + (z ? ` This will help us understand how to ${z.say}.` : '');
    const spoken = ['Look at our path.', a && `Last lesson we learned to ${a.say}.`, `Today we ${me}.`, z && `Next we will learn to ${z.say}.`, 'Point to the star: we are here.'].filter(Boolean).join(' ');
    const ask = a ? 'What did we learn last lesson?' : 'What will we learn today?';
    const act = 'Point to each card as you read it: ' + [a && 'Last lesson', 'Today (the star)', z && 'Next'].filter(Boolean).join(', ') + '. Students point and repeat.';
    if (me && L.notes && L.notes[i]) L.notes[i] = `STUDENTS: ${esc(stu)}\nSAY: "${esc(spoken)}"\nASK: "${ask}"\nDO: ${act}`;
    if (me && L.guideSlides && L.guideSlides[i]) L.guideSlides[i] = `<h4>Introduce</h4><p>${esc(stu)}</p><h4>Teacher words</h4><p>“${esc(spoken)}”</p><h4>How to do it</h4><ol><li>${act}</li><li>Ask: “${ask}”</li></ol>`;
    if (me && window.awsajGuide3Line) window.awsajGuide3Line(i + 1, e => { e.say = `Look at our path: today we ${me}.`; e.ask = ask;
      e.look_for = { right: `We ${a ? 'learned' : 'will learn'} to ${a ? a.say : me}.`, mistake: a ? 'Names today’s lesson, not last lesson.' : 'Talks about the warm-up, not today’s lesson.' }; });
    sec.dataset.wwaPath = SEQ.kind === 'grade' ? 'grade' : SEQ.strand;
    // the lesson pages before and after this one on the grade's calendar, or null: nothing to change
    function gradeNear() {
      const x = SEQ.items[SEQ.cur].it, W = window.AwsajWhen; if (x.k !== 'l' || !x.g || !W || !W.around) return null;
      const n = W.around(slugOf(lessonOf(x)[0]), x.g, W.paceFor(x.g), x.y === 'Review' ? x.w : ''); if (!n) return null;
      const page = s => (s ? `lessons/${s}/` : ''), ttl = s => ((s && (S._L || []).find(l => l[0] === page(s))) || ['', ''])[1];
      const flat = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(), shown = k => { const e = path.querySelector(`.wwa-card.${k} .wwa-ttl`); return e ? flat(e.textContent) : ''; };
      return shown('last') === flat(ttl(n.last)) && shown('next') === flat(ttl(n.next)) ? null : { last: page(n.last), next: page(n.next) };
    }
    function selfWords() { const m = String((L.notes || [])[i] || '').match(/This lesson we will explore how to (.*?)\.(?: This will help us understand how to |\n)/); if (!m) return ''; const x = document.createElement('textarea'); x.innerHTML = m[1]; return x.value; }
  }
  /* re-audit 20 Dec (R01): the week and the lesson numbers come from the ONE school calendar (home/when.js AwsajWhen.lessonAt over
     home/calendar.js, made from My Teaching's calendar) for the teacher's grade and pacing, so the player says what Home, My
     Teaching and the grade page say: "Week 15 · lesson 38 of 40 · Operations and Algebra, lesson 2 of 4". A lesson that is not on
     that calendar shows only its place in its unit (no week). */
  function calReady() {
    const add = f => new Promise(res => { const sc = document.createElement('script'); sc.src = new URL(f, SITE).href; sc.onload = sc.onerror = () => res(); document.head.appendChild(sc); });
    return (window.AwsajWhen ? Promise.resolve() : add('home/when.js')).then(() => (window.AWSAJ_CAL ? null : add('home/calendar.js')));
  }
  const slugOf = p => (String(p || '').match(/lessons\/([a-z0-9][a-z0-9-]*)\/?$/) || [])[1] || '';
  function placeOf(j) {   // the calendar place of item j (a lesson on the grade level pathway), or null
    const W = window.AwsajWhen; if (!SEQ || SEQ.kind !== 'grade' || !W || !SEQ.items[j]) return null;
    const x = SEQ.items[j].it; if (x.k !== 'l' || !x.g) return null;
    return W.lessonAt(slugOf(lessonOf(x)[0]), x.g, W.paceFor(x.g), x.y === 'Review' ? x.w : '');
  }
  // where this lesson is, in words (the one-top-bar layout: "Back to Grade 3 · Week 15", the kicker, the Unit button)
  function where() {
    if (!SEQ) return null;
    const x = SEQ.items[SEQ.cur].it, nn = x.k === 'l' ? nOfN(SEQ.cur) : null, c = placeOf(SEQ.cur), W = window.AwsajWhen;
    const n = c && c.ui ? c.ui : nn ? nn.n : null, N = c && c.ui ? c.un : nn ? nn.N : null, unit = (c && c.unit) || unitName(x);
    const o = { kind: SEQ.kind, grade: x.g ? gname(x.g) : '', week: SEQ.kind === 'grade' ? (c ? (c.wk ? 'Week ' + parseInt(c.wk.slice(1), 10) : '') : (W ? '' : wkName(x.w))) : '', unit,
      strand: SEQ.kind === 'intervention' ? SEQ.name : '', rung: SEQ.kind === 'intervention' ? rungName(x.p) : '', n, N, cal: c };
    o.di = c ? c.i : null; o.dn = c ? c.n : null;
    o.line = W ? W.lessonLine({ wk: c ? c.wk : '', i: o.di, n: o.dn, unit, ui: n, un: N }) : '';
    return o;
  }
  Object.assign(S, {
    seq: () => SEQ, where, placeOf, on: isOn, set: setOn, go, href, tip: j => tipHtml(j),
    prev: () => (SEQ ? step(-1) : -1), next: () => (SEQ ? step(1) : -1), relayout: () => layout(false)
  });
})();
