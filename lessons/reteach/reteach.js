/* The reteach page (index.html here). ?paper=lessons/tests/<folder>/<form>.pdf
   1. The teacher taps the questions most students missed (never saved, no names).
   2. For each one the page shows the question worked: the answer key's own card, and the steps of its Show me.
   3. Then 2 new problems like it, made by the Regenerate engine from the match of the lesson problem the question comes from
      (lessons/player/regen_matches.json), or taken from that lesson's Mastery Practice (lessons/<slug>/mastery.js). */
(function () {
  'use strict';
  const Q = new URLSearchParams(location.search);
  const ROOT = new URL('../../', document.currentScript.src).href, site = p => ROOT + String(p).replace(/^\/+/, '');
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const plain = h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent.replace(/\s+/g, ' ').trim(); };
  const json = u => fetch(site(u)).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
  const text = u => fetch(site(u)).then(r => { if (!r.ok) throw new Error(u); return r.text(); });
  const script = u => new Promise((ok, no) => { const s = document.createElement('script'); s.src = site(u); s.onload = ok; s.onerror = () => no(new Error(u)); document.head.appendChild(s); });
  const B = Q.get('look') === 'b', PER = B ? 3 : 2;                                         // questions on a page
  const paper = (Q.get('paper') || '').replace(/^\/+/, '').replace(/-key\.pdf$/, '.pdf');
  const el = document.getElementById('rt');
  const S = { on: new Set((Q.get('q') || '').split(',').filter(Boolean).map(Number)), seed: 1, key: false, qs: [], css: '', title: '' };

  /* ---------- the test: its questions, key cards and help */
  // the paper's questions in order (as forms() in lessons/paper/paper.js): a unit's Pre opens with Part 1
  function formOf(d) {
    const name = f => String(f || '').split('/').pop().replace(/^domain-/, ''), want = name(paper); let hit = null;
    Object.values(d.versions || {}).forEach(V => Object.entries(V.forms || {}).forEach(([k, F]) => {
      if (hit || name(F.paper) !== want) return;
      hit = { name: F.name || '', items: (k === 'pre' && d.part1 && d.part1.items || []).concat(F.items || []) };
    }));
    if (!hit) throw new Error('This test has no list of questions.');
    return hit;
  }
  async function load() {
    const m = /^lessons\/tests\/([^/]+)\/([^/]+)\.pdf$/.exec(paper); if (!m) throw new Error('No test was named.');
    const [d, page, H] = await Promise.all([json(`lessons/tests/${m[1]}/items.json`), text(`lessons/tests/${m[1]}/${m[2]}-key.html`).catch(() => ''), json(`lessons/tests/help/${m[1]}.json`)]);
    const doc = new DOMParser().parseFromString(page, 'text/html'), cells = [...doc.querySelectorAll('.cell[data-q]')];
    const F = formOf(d), items = F.items;
    S.css = [...doc.querySelectorAll('style')].map(s => s.textContent.replace(/@font-face\s*{[^}]*}/g, '')).join('\n');
    S.title = [String(d.grade || '').replace(/^G(?=\d)/, 'Grade '), d.name || '', F.name].filter(Boolean).join(' · ');
    S.qs = cells.map((c, i) => {
      const n = +((c.querySelector('.num') || {}).textContent || i + 1), it = items.length === cells.length ? items[i] : items.find(x => +x.n === n) || {};
      return { n, it, cell: c.outerHTML, h: H[it.id] || {}, less: (it.source_lesson || {}).title || '', slug: (H[it.id] || {}).l || (it.source_lesson || {}).slug, prompt: it.prompt || '' };
    });
  }

  /* ---------- a question's steps: its own card, else its lesson problem's guide note ("How to do it") */
  const LS = {};
  const lesson = slug => LS[slug] || (LS[slug] = text('lessons/' + slug + '/').then(h => window.awsajLessonOf(h) || {}));
  async function stepsOf(q) {
    let c = q.h.card; const L = await lesson(q.slug).catch(() => ({}));
    q.lid = L.id; if (!c) c = ((L.guideProblems || {})[q.h.q] || {}).html || '';
    const d = document.createElement('div'); d.innerHTML = c;
    const h = [...d.querySelectorAll('h4')].find(x => /^How to do it/.test(x.textContent)), o = h && h.nextElementSibling;
    return o ? [...o.querySelectorAll('li')].map(l => l.textContent.replace(/^\d+\.\s*/, '').trim()) : [];
  }

  /* ---------- 2 new problems */
  let eng = null, MAT = null;
  const engine = () => eng || (eng = script('lessons/player/regenbtns.js').then(() => window.AwsajRegen.engine()));
  const words = t => String(t || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').replace(/ circle$/, '').trim();
  const sig = p => plain([p.prompt, p.story, p.frame, p.picture, JSON.stringify(p.answer || p.answerParts || '')].join(' '));
  async function made(q) {
    MAT = MAT || await json('lessons/player/regen_matches.json');
    const [part, n] = String(q.h.q || '').split('-'), m = ((MAT.lessons || {})[q.lid] || []).find(x => x[0] === part && +x[1] === +n);
    if (!m) return null;
    const Rg = await engine(), [, , type, params, , lad] = m, L = lad && Rg.ladder ? Rg.ladder.levels(type, params, lad, MAT.specs || []) : null, out = [], seen = new Set(), was = new Set(S.qs.map(x => words(x.prompt)));
    for (let k = 1; k < 30 && out.length < 2; k++) {
      const code = 'v' + (S.seed * 40 + k + q.n), p = L ? Rg.ladder.problem(L.levels[L.at], code) : Rg.generate(type, params, 'same', code), s = sig(p);
      if (seen.has(s) || /\d/.test(p.prompt) && was.has(words([p.story, p.prompt].join(' ')))) continue; seen.add(s); out.push(p);
    }
    return out.length === 2 ? out.map(p => key => window.AwsajRegenView.problemHTML(p, { scale: 1, avail: 300, key, paper: true })) : null;
  }
  async function mastery(q) {
    window.MASTERY = null; await script('lessons/' + q.slug + '/mastery.js'); const M = window.MASTERY; if (!M) return null;
    const own = (M.skill && M.skill.length ? M.skill : M.types).flatMap(t => t.own), i = (S.seed * 2 + q.n) % own.length;
    const bl = (h, k) => String(h).replace(/\[\[(?:w\|)?(.*?)\]\]|___/g, (_, a) => `<span class="ms-ln${k ? ' f' : ''}">${k ? a || '' : ''}</span>`);
    return [own[i], own[(i + 1) % own.length]].map(p => k => `<div class="rt-m"><div${p.q || plain(p.prompt).length < 22 ? ' class="w' + (p.q ? '' : ' s') + '"' : ''}>${bl(p.prompt, k)}</div>${k && p.key || p.art || ''}${k ? `<b class="rt-a">${p.ans}</b>` : ''}</div>`).map(f => Object.assign(f, { m: 1 }));
  }
  async function ready(q) {
    if (!q.steps) q.steps = await stepsOf(q);
    if (q.seed !== S.seed) { q.new = await made(q).catch(e => (console.warn(q.n, e), null)) || await mastery(q).catch(() => null) || []; q.seed = S.seed; }
  }

  /* ---------- the paper */
  function pages() {
    const L = S.qs.filter(q => S.on.has(q.n)), out = []; let n = 0;
    for (let i = 0; i < L.length; i += PER) out.push(`<div class="rt-w"><div class="rt-p">
      <div class="rt-nd"><span>Name: <i style="width:300px"></i></span><span>Date: <i style="width:130px"></i></span></div>
      <div class="rt-t">Let's look again<small>${esc(S.title)}</small>${S.key ? '<em>Answer key</em>' : ''}</div>
      ${L.slice(i, i + PER).map(q => `<section class="rt-b" data-n="${q.n}"><div class="rt-h"><span>Question ${q.n}: ${esc(q.less)}</span></div>
        ${B ? '' : `<div class="rt-look"><div class="ck"><div class="rt-lab">Look</div><p class="rt-pr">${esc(q.prompt)}</p><div class="rt-fit" data-cell="${q.n}"></div></div><div class="st"><div class="rt-lab">Steps</div><ol class="rt-st">${q.steps.map((s, j) => `<li><i>${j + 1}</i><span>${esc(s)}</span></li>`).join('')}</ol></div></div>`}
        <div class="rt-new">${q.new.map(f => `<div class="rt-c rgx"><b>${++n}</b><div class="rt-q"></div><div class="rt-fit" data-fit><div class="in${f.m ? '' : ' rgv'}">${f(S.key)}</div></div></div>`).join('')}</div></section>`).join('')}
      <div class="rt-ft">Reteach page · © 2027 Cultivating the Digital</div></div></div>`);
    return out.join('');
  }
  function fit(r) {
    const R = r.querySelector('.rt-r'), s = Math.min(1, (R.clientWidth - 60) / 794); R.style.setProperty('--s', s);
    r.querySelectorAll('[data-cell]').forEach(b => {
      if (b._d) return; b._d = 1;
      const q = S.qs.find(x => x.n === +b.dataset.cell), h = document.createElement('div'), sh = h.attachShadow({ mode: 'open' }); h.className = 'in'; h.style.width = '560px';
      sh.innerHTML = `<style>${S.css.replace(/(^|[\s,}])(body|html)(?=[\s.{,])/g, '$1.bd')}\n.bd{background:none!important;--k:1}.cell{border:0!important;width:560px!important;height:auto!important;background:none!important;page-break-inside:auto}.qh,.gapfill{display:none!important}.knote{position:static!important;font-size:22px!important;line-height:1.25!important;border:0!important;padding:4px 0!important;max-width:none!important;width:auto!important;text-align:center;color:#C62828!important}</style><div class="bd ${esc((/bodyclass:([^*]*)\*/.exec(S.css) || [])[1] || '')}">${q.cell}</div>`;
      b.appendChild(h);
    });
    // the words of a new problem at one reading size; its picture and boxes fill the room left
    r.querySelectorAll('.rt-c').forEach(c => { const t = c.querySelector('.rt-q'), wp = c.querySelector('.rg-wp');
      if (wp) {   // a word problem: its story, room to draw (the key: the bar), the number sentence and the answer
        const g = x => wp.querySelector(x), bar = g('.rg-wp-bar'), svg = S.key && bar && bar.querySelector('svg'); t.appendChild(g('.rg-wp-story'));
        const d = document.createElement('div'); d.className = 'rt-wp'; if (svg) d.appendChild(svg);
        const f = document.createElement('div'); f.className = 'rt-wa'; f.append(g('.rg-wp-eq'), g('.rg-wp-ans')); d.appendChild(f);
        c.querySelector('.rt-fit').replaceWith(d); return;
      } c.querySelectorAll('.in .rg-story,.in .rg-prompt,.in .rt-m>.w').forEach(x => t.appendChild(x)); });
    r.querySelectorAll('.rt-fit').forEach(b => {
      const i = b.querySelector('.in'); if (!i) return;
      const look = b.dataset.cell !== undefined, W0 = look ? 560 : 290;
      i.style.transform = 'none'; i.style.width = W0 + 'px';
      if (!look) i.querySelectorAll('.rg-pic svg').forEach(v => { const [, , w, h] = (v.getAttribute('viewBox') || '0 0 1 1').split(/[ ,]+/).map(Number); const k = Math.min(W0 / w, 190 / h, 1.6); v.style.cssText = `width:${w * k}px;height:${h * k}px;flex:none`; });
      const W = Math.max(i.scrollWidth, ...[...i.querySelectorAll('.rg-frame,.rg-ans,.rg-list')].map(x => x.scrollWidth)), H = i.scrollHeight; i.style.width = W + 'px';
      const k = Math.min(look ? 1.5 : 1.25, b.clientWidth / W, b.clientHeight / i.scrollHeight);
      i.style.transform = `translate(${Math.max(0, (b.clientWidth - W * k) / 2)}px,0) scale(${k})`; i.dataset.k = k.toFixed(2);
    });
  }
  let job = 0;
  async function draw() {
    const my = ++job, L = S.qs.filter(q => S.on.has(q.n)), np = Math.ceil(L.length / PER);
    el.innerHTML = `<div class="rt-l"><h1>Which questions did most students miss?</h1><p>Tap them. You can skip this page after any assessment.</p>
      <div class="rt-qs">${S.qs.map(q => `<button type="button" data-n="${q.n}" aria-pressed="${S.on.has(q.n)}" title="${esc(q.prompt)}">${q.n}</button>`).join('')}</div>
      ${L.length ? `<ul class="rt-pick">${L.map(q => `<li><b>${q.n}</b><span>${esc(q.less)}</span><button type="button" class="rt-sm" data-show="${q.n}">Show me ▸</button></li>`).join('')}</ul>
      <div class="rt-go"><button type="button" class="main" data-a="print">Print the page</button><button type="button" data-a="board">On the board</button><button type="button" data-a="key">${S.key ? 'Student page' : 'Answer key'}</button><button type="button" data-a="new">New problems</button></div>
      <p class="rt-note">${np} page${np > 1 ? 's' : ''}, about ${L.length * 4 + 1} minutes. ${L.length > 3 ? 'For 10 minutes, choose 2 or 3 questions. ' : ''}Nothing is saved, and no names are asked.</p>` : '<p class="rt-note">Nothing is saved, and no names are asked.</p>'}</div>
      <div class="rt-r">${L.length ? '' : '<p class="rt-empty">The page shows here when you tap a question.</p>'}</div>`;
    await Promise.all([Promise.all(L.map(ready)), document.fonts.ready]); if (my !== job) return;
    if (L.length) el.querySelector('.rt-r').innerHTML = pages();
    fit(el); await new Promise(r => setTimeout(r, 200)); if (my === job) { fit(el); document.body.dataset.ready = my; }
  }
  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.n) { const n = +b.dataset.n; S.on.has(n) ? S.on.delete(n) : S.on.add(n); draw(); }
    else if (b.dataset.a === 'print') print();
    else if (b.dataset.a === 'key') { S.key = !S.key; draw(); }
    else if (b.dataset.a === 'new') { S.seed++; draw(); }
  });
  addEventListener('resize', () => fit(el));
  load().then(draw, e => { el.innerHTML = `<p class="rt-empty">This page could not be made. ${esc(e.message)}</p>`; });
  window.AwsajReteach = S;
})();
