/* The reteach page (index.html here). ?paper=lessons/tests/<folder>/<form>.pdf
   1. The teacher taps the questions most students missed (never saved, no names).
   2. For each one the page shows the question worked: the finished picture and the steps of its own Show me, read from the
      assessment on the board (lessons/paper/) in a hidden frame. If that can't open: the answer key's card and the lesson's steps.
   3. Then 2 new problems like it. Which ones: "new" in lessons/tests/help/<folder>.json, from lessons/_kit/reteach/picks.json
      (made by the Regenerate engine, taken from the lesson's Mastery Practice, or written for this question).
   On the board: the same, one at a time: Show me for the question, then its 2 new problems with Show answer. */
(function () {
  'use strict';
  const Q = new URLSearchParams(location.search);
  const ROOT = new URL('../../', document.currentScript.src).href, site = p => ROOT + String(p).replace(/^\/+/, '');
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const plain = h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent.replace(/\s+/g, ' ').trim(); };
  const json = u => fetch(site(u)).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
  const text = u => fetch(site(u)).then(r => { if (!r.ok) throw new Error(u); return r.text(); });
  const script = u => new Promise((ok, no) => { const s = document.createElement('script'); s.src = site(u); s.onload = ok; s.onerror = () => no(new Error(u)); document.head.appendChild(s); });
  const PER = 2;                                                                            // questions on a page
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
    const [d, page, H] = await Promise.all([json(`lessons/tests/${m[1]}/items.json`), text(`lessons/tests/${m[1]}/${m[2]}.html`), json(`lessons/tests/help/${m[1]}.json`)]);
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

  /* ---------- the finished picture and the steps of the question's Show me, read from the assessment on the board */
  const wait = ms => new Promise(r => setTimeout(r, ms));
  let live = null;
  const board = q => site('lessons/paper/?pdf=' + encodeURIComponent(paper).replace(/%2F/g, '/') + '&help=ask' + (q ? '&q=' + q + '&show=1' : ''));
  const player = () => live || (live = new Promise((ok, no) => {
    const f = document.createElement('iframe'); f.className = 'rt-live'; f.tabIndex = -1; f.setAttribute('aria-hidden', 'true'); f.setAttribute('inert', ''); f.src = board();
    document.body.appendChild(f); const t0 = Date.now();
    (function look() { const w = f.contentWindow;
      if (w && w.AwsajSteps && w.AwsajSteps.ready !== false && w.AwsajPaper && w.AwsajPaper.showMe && (w.AwsajPlayer || {}).nav) return ok(w);
      if (Date.now() - t0 > 25000) { f.remove(); return no(new Error('Show me did not open')); } setTimeout(look, 50); })();
  }));
  // a copy of a part of the frame, with its look written on each piece (the frame's styles are not on this page)
  const LOOK = 'display position left top right bottom width height min-width min-height max-width margin padding box-sizing flex flex-direction flex-wrap align-items align-self justify-content gap grid-template-columns grid-template-rows grid-column grid-row font-family font-size font-weight font-style line-height letter-spacing text-align white-space vertical-align color background-color background-image border-top border-right border-bottom border-left border-radius border-collapse border-spacing opacity visibility overflow transform transform-origin z-index'.split(' ');
  const SVG = 'fill stroke stroke-width stroke-dasharray opacity fill-opacity visibility display font-family font-size font-weight text-anchor dominant-baseline paint-order transform'.split(' ');
  function copy(w, el) {
    const c = el.cloneNode(true), A = [el, ...el.querySelectorAll('*')], B = [c, ...c.querySelectorAll('*')];
    A.forEach((e, i) => { const cs = w.getComputedStyle(e), isSvg = e.namespaceURI === 'http://www.w3.org/2000/svg' && e.tagName !== 'svg', L = isSvg ? SVG : LOOK;
      let t = ''; for (const k of L) { const v = cs.getPropertyValue(k); if (v && !(isSvg && k === 'transform' && v === 'none')) t += k + ':' + v + ';'; } B[i].setAttribute('style', t); B[i].removeAttribute('id'); });
    B.forEach(e => { if (e.matches('script,button,canvas')) e.remove(); });
    return c;
  }
  let turn = Promise.resolve();
  const showMe = q => (turn = turn.catch(() => {}).then(async () => {
    const w = await player(), A = w.AwsajSteps, id = 'q-' + q.n, is = () => { const s = A.state(); return s && s.open && s.problem === id ? s : null; };
    w.AwsajPaper.showMe(id); for (let i = 0; i < 160 && !is(); i++) await wait(25);
    let s = is(); if (!s) throw new Error('no Show me: ' + id);
    A.goAt((s.preTotal || 0) + s.total);                                                     // the last step of Write it: the picture is finished
    const D = w.document, P = () => D.querySelector('.ps-layer .ps-parts'); let was = '', same = 0;
    for (let i = 0; i < 24 && same < 3; i++) { await wait(80); const all = D.querySelector('.ps-layer .ps-cu-all'); if (all) { P().querySelectorAll('.ps-ck').forEach(e => { e.style.transition = 'none'; }); all.click(); } const h = P() ? P().innerHTML : ''; same = h && h === was ? same + 1 : 0; was = h; }   // its pieces have stopped moving
    s = is(); if (!s || !P()) throw new Error('no picture: ' + id);
    // a problem in parts: the part it ends on. The parts before it are closed up, and only their names are left
    if (P().querySelector(':scope > .ps-cur')) P().querySelectorAll(':scope > .ps-was').forEach(e => { const p = e.querySelector('.ps-vis'); if (p && p.offsetHeight < 20) e.remove(); });
    if (P().children.length === 1) P().querySelectorAll('.ps-pt').forEach(e => { if (/^Part \d+:\s*$/.test(e.textContent)) e.remove(); });
    const v = P().children.length === 1 && P().querySelector(':scope > .cpa-pic > svg'), qt = D.querySelector('.ps-layer .ps-qt');
    let pic; if (v) { pic = v.cloneNode(true); const [, , vw, vh] = (v.getAttribute('viewBox') || '').split(/[ ,]+/).map(Number); pic.setAttribute('width', vw); pic.setAttribute('height', vh); pic.removeAttribute('style'); }
    else { pic = copy(w, P()); pic.style.cssText += `;position:relative;left:0;top:0;margin:0;width:${P().offsetWidth}px;height:${P().offsetHeight}px;transform:none`; }
    q.pic = pic.outerHTML; q.ask = qt && !qt.querySelector('img') ? ask(qt, q) : ''; if ((s.steps || []).length) q.steps = s.steps.slice(); q.live = true;
  }));
  // the question's words with its answers in the boxes, at the page's own size
  function ask(el, q) {
    const c = el.cloneNode(true); c.querySelectorAll('button,script,.ps-ink').forEach(x => x.remove());
    // a number that is not in the question (2 lines run together, 15 and 7 as 157): the question's own words instead
    const nums = t => (String(t).replace(/(\d),(?=\d{3})/g, '$1').match(/\d+/g) || []), own = new Set(nums(plain(q.prompt + ' ' + JSON.stringify(q.it.answer || '') + ' ' + q.cell.replace(/>/g, '> '))));
    if ([...c.querySelectorAll('.ps-r-given')].some(b => nums(b.textContent).some(n => !own.has(n)))) return '';
    // no box and no choice to mark, or a box that holds 2 answers: the question's own words say it better
    const box = [...c.querySelectorAll('.jbox')];
    if (!box.length && !c.querySelector('.ps-ch-on') || box.some(b => / and |[;,] /.test(b.dataset.v || '')) || /(^|\s)\/(\s|$)/.test(c.textContent)) return '';
    box.forEach(b => { if (b.dataset.v && !b.querySelector('.ps-fr')) b.textContent = b.dataset.v; });   // with its decimal point or comma
    // a box, then a new number sentence: a clear space between them
    c.querySelectorAll('.jbox').forEach(b => { const t = b.nextSibling, n = t && t.nextSibling; if (t && t.nodeType === 3 && !t.data.trim() && n && n.nodeType === 1) t.data = '\u2003 '; });
    c.querySelectorAll('*').forEach(e => { const f = /\b(ps-fr|ps-fn|ps-fd|ps-chs|ps-ch-on|ps-ch)\b/.exec(e.className.baseVal || e.className || ''), box = e.matches('.jbox,.ps-abox'), on = e.matches('.ps-ch-on'); [...e.attributes].forEach(a => { if (!e.closest('svg')) e.removeAttribute(a.name); }); if (f) e.className = f[1] === 'ps-ch' && on ? 'ps-ch-on' : f[1]; else if (box) e.className = 'rt-bx'; });
    return c.innerHTML;
  }

  /* ---------- 2 new problems */
  let eng = null, MAT = null;
  const engine = () => eng || (eng = script('lessons/player/regenbtns.js').then(() => window.AwsajRegen.engine()));
  const words = t => String(t || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').replace(/ circle$/, '').trim();
  const sig = p => plain([p.prompt, p.story, p.frame, p.picture, JSON.stringify(p.answer || p.answerParts || '')].join(' '));
  const usedBy = q => new Set(S.qs.filter(x => x !== q && S.on.has(x.n) && x.seed === S.seed).flatMap(x => (x.new || []).map(f => f.w)));
  async function made(q, key) {   // "youdo-3": new numbers for that problem of the lesson
    MAT = MAT || await json('lessons/player/regen_matches.json'); if (!q.lid) q.lid = (await lesson(q.slug)).id;
    const [part, n] = String(key || '').split('-'), m = ((MAT.lessons || {})[q.lid] || []).find(x => x[0] === part && +x[1] === +n);
    if (!m) return null;
    const Rg = await engine(), [, , type, params, , lad] = m, L = lad && Rg.ladder ? Rg.ladder.levels(type, params, lad, MAT.specs || []) : null, out = [], seen = new Set(), used = usedBy(q), was = new Set(S.qs.map(x => words(x.prompt)));
    for (let k = 1; k < 30 && out.length < 2; k++) {
      const code = 'v' + (S.seed * 40 + k + q.n), p = L ? Rg.ladder.problem(L.levels[L.at], code) : Rg.generate(type, params, 'same', code), s = sig(p);
      if (seen.has(s) || k < 20 && used.has(s) || /\d/.test(p.prompt) && was.has(words([p.story, p.prompt].join(' ')))) continue; seen.add(s); out.push(p);
    }
    return out.length === 2 ? out.map(p => Object.assign(key => window.AwsajRegenView.problemHTML(p, { scale: 1, avail: 300, key, paper: true }), { w: sig(p) })) : null;
  }
  // a problem in words (and a picture): Mastery Practice, or written for the question. ___ and [[answer]] are its lines
  function written(p) {
    const bl = (h, k) => { let n = 0; const one = (String(h).match(/___+/g) || []).length === 1;
      return String(h).replace(/\[\[(?:w\|)?(.*?)\]\]|___+/g, (_, a) => `<span class="ms-ln${k ? ' f' : ''}">${k ? a || (one && !n++ ? p.ans : '') : ''}</span>`); };
    const fills = /\[\[/.test(p.prompt) || (p.prompt.match(/___+/g) || []).length === 1 && plain(p.ans).length < 12;
    return Object.assign(k => `<div class="rt-m"><div${p.q || plain(p.prompt).length < 22 ? ' class="w' + (p.q ? '' : ' s') + '"' : ''}>${bl(p.prompt, k && fills)}</div>${k && p.key || p.art || ''}${k && !fills ? `<b class="rt-a">${p.ans}</b>` : ''}${!k && !fills && !p.art ? '<div class="rt-al">Answer: <i></i></div>' : ''}</div>`, { m: 1 });
  }
  const MS = {};
  async function mastery(q, key) {   // "s:1", "t:0": that skill or type; nothing: any
    if (!MS[q.slug]) { window.MASTERY = null; await script('lessons/' + q.slug + '/mastery.js'); MS[q.slug] = window.MASTERY; }
    const M = MS[q.slug]; if (!M) return null;
    const [k, i] = String(key || '').split(':'), one = k === 's' ? (M.skill || [])[+i] : k === 't' ? M.types[+i] : null;
    const was = new Set(S.qs.map(x => words(x.prompt))), all = one ? one.own : (M.skill && M.skill.length ? M.skill : M.types).flatMap(t => t.own);
    let own = all.filter(p => !/\d/.test(p.prompt) || !was.has(words(plain(p.prompt)))); if (own.length < 2) own = all; if (own.length < 2) return null;
    const used = usedBy(q), k0 = (S.seed - 1) * 2 % own.length, ring = own.map((_, n) => own[(k0 + n) % own.length]), W = p => words(plain(p.prompt) + (p.art || ''));
    const twice = new Set(), one2 = L => L.filter(p => !twice.has(W(p)) && twice.add(W(p))), pick = one2(ring.filter(p => !used.has(W(p)))).concat(one2(ring));
    if (pick.length < 2) return one ? mastery(q) : null;                                     // this skill has 1 problem only: the lesson's others too
    return pick.slice(0, 2).map(p => Object.assign(written(p), { w: W(p) }));   // not the 2 problems another question on the page has
  }
  async function problems(q) {
    const w = q.h.new, tries = [];
    if (w && w.x) tries.push(() => (q.same = true, w.x.map(([prompt, ans]) => written({ prompt, ans, q: prompt.length > 21 }))));
    else if (/^[st]:/.test(w || '')) tries.push(() => mastery(q, w));
    else if (/^r:/.test(w || '')) tries.push(() => made(q, w.slice(2)));
    tries.push(() => made(q, q.h.q), () => mastery(q));
    for (const f of tries) { try { const r = await f(); if (r) return r; } catch (e) { console.warn(q.n, e); } }
    return [];
  }
  let order = Promise.resolve();
  async function ready(q) {
    if (!q.asked) q.asked = showMe(q).catch(e => console.warn(q.n, e.message));
    const news = q.seed === S.seed ? 0 : (order = order.then(() => problems(q)).then(r => { q.new = r; q.seed = S.seed; }));   // one after the other: each one sees what the others have
    await Promise.all([q.asked, news]);
    if (!q.live && !q.steps) q.steps = await stepsOf(q);
  }

  /* ---------- the paper */
  function pages() {
    const L = S.qs.filter(q => S.on.has(q.n)), out = []; let n = 0;
    const P = []; L.forEach(q => { const l = P[P.length - 1]; if (q.tall || !l || l.length === PER || l[0].tall) P.push([q]); else l.push(q); });   // a question whose pictures need room has its own page
    for (const Z of P) out.push(`<div class="rt-w"><div class="rt-p">
      <div class="rt-nd"><span>Name: <i style="width:300px"></i></span><span>Date: <i style="width:130px"></i></span></div>
      <div class="rt-t">Let's look again<small>${esc(S.title)}</small>${S.key ? '<em>Answer key</em>' : ''}</div>
      ${Z.map(q => `<section class="rt-b${q.tall ? ' tall' : ''}" data-n="${q.n}"><div class="rt-h"><span>Question ${q.n}: ${esc(q.less)}</span></div>
        <div class="rt-look"><div class="ck"><div class="rt-lab">Look</div><div class="rt-pr${plain(q.ask || q.prompt).length > 120 ? ' sm' : ''}">${q.ask || esc(q.prompt)}</div><div class="rt-fit" data-${q.live ? 'pic' : 'cell'}="${q.n}">${q.live ? '<div class="in">' + q.pic + '</div>' : ''}</div></div><div class="st"><div class="rt-lab">Steps</div><ol class="rt-st">${q.steps.map((s, j) => `<li><i>${j + 1}</i><span>${esc(s)}</span></li>`).join('')}</ol></div></div>
        <div class="rt-new">${q.new.map(f => `<div class="rt-c rgx ms"><b>${++n}</b><div class="rt-q"></div><div class="rt-fit" data-fit><div class="in${f.m ? '' : ' rgv'}">${f(S.key)}</div></div></div>`).join('')}</div></section>`).join('')}
      <div class="rt-ft">Reteach page · © 2027 Cultivating the Digital</div></div></div>`);
    return out.join('');
  }
  function fit(r) {
    const R = r.querySelector('.rt-r'); if (R) R.style.setProperty('--s', Math.min(1, (R.clientWidth - 60) / 794));
    r.querySelectorAll('.rt-fit[data-cell]').forEach(b => {
      if (b._d) return; b._d = 1;
      const q = S.qs.find(x => x.n === +b.dataset.cell), h = document.createElement('div'), sh = h.attachShadow({ mode: 'open' }); h.className = 'in'; h.style.width = '560px';
      sh.innerHTML = `<style>${S.css.replace(/(^|[\s,}])(body|html)(?=[\s.{,])/g, '$1.bd')}\n.bd{background:none!important;--k:1}.cell{border:0!important;width:560px!important;height:auto!important;background:none!important;page-break-inside:auto}.qh,.gapfill{display:none!important}.knote{position:static!important;font-size:22px!important;line-height:1.25!important;border:0!important;padding:4px 0!important;max-width:none!important;width:auto!important;text-align:center;color:#C62828!important}</style><div class="bd ${esc((/bodyclass:([^*]*)\*/.exec(S.css) || [])[1] || '')}">${q.cell}</div>`;
      b.appendChild(h);
    });
    // more steps than the box holds: the words get a little smaller, never under 13 px
    r.querySelectorAll('.rt-st').forEach(o => { const box = o.parentElement; for (let z = 18; z > 13 && box.scrollHeight > box.clientHeight + 1; z -= .5) { o.style.fontSize = z + 'px'; o.style.gap = z < 16.5 ? '2px' : '4px'; if (z < 16) o.style.lineHeight = '1.2'; } });
    // the words of a new problem at one reading size; its picture and boxes fill the room left
    r.querySelectorAll('.rt-c').forEach(c => { const t = c.querySelector('.rt-q'), wp = c.querySelector('.rg-wp');
      if (wp) {   // a word problem: its story, room to draw (the key: the bar), the number sentence and the answer
        const g = x => wp.querySelector(x), bar = g('.rg-wp-bar'), svg = S.key && bar && bar.querySelector('svg'); t.appendChild(g('.rg-wp-story'));
        const d = document.createElement('div'); d.className = 'rt-wp'; if (svg) d.appendChild(svg);
        const f = document.createElement('div'); f.className = 'rt-wa'; f.append(g('.rg-wp-eq'), g('.rg-wp-ans')); d.appendChild(f);
        c.querySelector('.rt-fit').replaceWith(d); return;
      } c.querySelectorAll('.in .rg-story,.in .rg-prompt,.in .rt-m>.w').forEach(x => t.appendChild(x)); });
    r.querySelectorAll('.rt-c .rt-fit .rt-al').forEach(x => { const c = x.closest('.rt-c'); if (!c.querySelector('.rt-fit .in .rt-m').textContent.replace(x.textContent, '').trim()) c.querySelector('.rt-fit').remove(); c.appendChild(x); });
    // a fact family: its facts, big; no room for its part-whole picture too
    r.querySelectorAll('.rt-c .rg-side > .rg-pic').forEach(x => x.replaceWith(''));
    r.querySelectorAll('.rt-fit').forEach(b => {
      const i = b.querySelector('.in'); if (!i) return;
      if (b.dataset.pic) { const v = i.firstElementChild, w = v.tagName === 'svg' ? +v.getAttribute('width') : v.offsetWidth, h = v.tagName === 'svg' ? +v.getAttribute('height') : v.offsetHeight, k = Math.min(1.3, b.clientWidth / w, b.clientHeight / h);
        i.style.width = w + 'px'; i.style.transform = `translate(${(b.clientWidth - w * k) / 2}px,${Math.max(0, (b.clientHeight - h * k) / 2)}px) scale(${k})`; i.dataset.k = k.toFixed(2); return; }
      const look = b.dataset.cell !== undefined, W0 = look ? 560 : 290;
      i.style.transform = 'none'; i.style.width = W0 + 'px'; const big = !!b.closest('.tall');
      if (!look) i.querySelectorAll('.rg-pic svg').forEach(v => { const [, , w, h] = (v.getAttribute('viewBox') || '0 0 1 1').split(/[ ,]+/).map(Number); const k = Math.min(W0 / w, (big ? 330 : 190) / h, 1.6); v.style.cssText = `width:${w * k}px;height:${h * k}px;flex:none`; });
      const W = Math.max(i.scrollWidth, ...[...i.querySelectorAll('.rg-frame,.rg-ans,.rg-list')].map(x => x.scrollWidth)), H = i.scrollHeight; i.style.width = W + 'px';
      const k = Math.min(look ? 1.5 : big ? 2.1 : 1.25, b.clientWidth / W, b.clientHeight / i.scrollHeight);
      i.style.transform = `translate(${Math.max(0, (b.clientWidth - W * k) / 2)}px,0) scale(${k})`; i.dataset.k = k.toFixed(2);
    });
  }
  // the smallest words of a question's 2 new problems, in px on the paper; 0 when something goes over its box
  function least(B) {
    const z = B.getBoundingClientRect().width / B.offsetWidth; let m = 99;
    for (const x of B.querySelectorAll('.rt-look>div,.rt-c')) {
      const o = x.getBoundingClientRect().bottom + 2; if ([...x.querySelectorAll('.rt-pr,.rt-q,.rt-st li,.rt-al,.rt-wp')].some(e => e.getBoundingClientRect().bottom > o)) return 0;
      if (x.matches('.rt-c')) x.querySelectorAll('.rt-fit *').forEach(e => { if (![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) return;
        const f = parseFloat(getComputedStyle(e).fontSize), c = e.closest('svg') && e.getScreenCTM && e.getScreenCTM(); m = Math.min(m, c ? f * Math.hypot(c.a, c.b) / z : f * (+x.querySelector('.in').dataset.k || 1)); });
    }
    return m;
  }
  let job = 0;
  async function draw() {
    const my = ++job, L = S.qs.filter(q => S.on.has(q.n)), np = Math.ceil(L.length / PER);
    el.innerHTML = `<div class="rt-l"><h1>Which questions did most students miss?</h1><p>Tap them. You can skip this page after any assessment.</p>
      <div class="rt-qs">${S.qs.map(q => `<button type="button" data-n="${q.n}" aria-pressed="${S.on.has(q.n)}" title="${esc('Question ' + q.n + ': ' + plain(q.prompt))}">${q.n}</button>`).join('')}</div>
      ${L.length ? `<ul class="rt-pick">${L.map(q => `<li><b>${q.n}</b><span>${esc(q.less)}</span><button type="button" class="rt-sm" data-show="${q.n}" title="Show me question ${q.n} on the board, step by step">Show me ▸</button></li>`).join('')}</ul>
      <div class="rt-go"><button type="button" class="main" data-a="print" title="Print this page for each student">Print the page</button><button type="button" data-a="board" title="On the board: Show me for each question, then its 2 new problems">On the board</button><button type="button" data-a="key" title="${S.key ? 'Hide the answers' : 'Show the answers to the new problems'}">${S.key ? 'Student page' : 'Answer key'}</button><button type="button" data-a="new" title="2 other problems for each question">New problems</button></div>
      <p class="rt-note"><span data-np>${np} page${np > 1 ? 's' : ''}</span>, about ${L.length * 4 + 1} minutes. ${L.length > 3 ? 'For 10 minutes, choose 2 or 3 questions. ' : ''}Nothing is saved, and no names are asked.</p>` : '<p class="rt-note">Nothing is saved, and no names are asked.</p>'}</div>
      <div class="rt-r">${L.length ? '' : '<p class="rt-empty">The page shows here when you tap a question.</p>'}</div>`;
    if (L.some(q => !q.live)) el.querySelector('.rt-r').innerHTML = L.length ? '<p class="rt-empty" role="status">Making the page…</p>' : el.querySelector('.rt-r').innerHTML;
    await Promise.all([Promise.all(L.map(ready)), document.fonts.ready]); if (my !== job) return;
    const R = el.querySelector('.rt-r');
    if (L.length) {
      L.forEach(q => { q.tall = false; }); R.innerHTML = pages(); await wait(30); await document.fonts.ready; if (my !== job) return; fit(el);
      L.forEach(q => { q.tall = least(R.querySelector(`.rt-b[data-n="${q.n}"]`)) < 10; }); if (L.some(q => q.tall)) R.innerHTML = pages();
      const np = R.querySelectorAll('.rt-w').length; el.querySelector('[data-np]').textContent = np + (np > 1 ? ' pages' : ' page');
    }
    fit(el); await new Promise(r => setTimeout(r, 200)); if (my === job) { fit(el); document.body.dataset.ready = my; }
  }
  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.n) { const n = +b.dataset.n; S.on.has(n) ? S.on.delete(n) : S.on.add(n); draw(); }
    else if (b.dataset.a === 'print') print();
    else if (b.dataset.a === 'key') { S.key = !S.key; draw(); }
    else if (b.dataset.a === 'new') { S.seed++; draw(); }
    else if (b.dataset.a === 'board') openBoard(0);
    else if (b.dataset.show) openBoard(S.qs.filter(q => S.on.has(q.n)).findIndex(q => q.n === +b.dataset.show) * 3);
  });

  /* ---------- on the board: for each question its Show me, then new problem 1 and 2 */
  let bd = null;
  function openBoard(at) {
    const L = S.qs.filter(q => S.on.has(q.n)), T = L.flatMap(q => [{ q }, ...q.new.map((f, i) => ({ q, f, i }))]); if (!T.length) return;
    closeBoard(); bd = document.createElement('div'); bd.className = 'rt-bd'; bd.setAttribute('role', 'dialog'); bd.setAttribute('aria-label', 'Reteach on the board');
    let k = Math.max(0, at), key = false, inn = 0; const from = document.activeElement;
    bd.innerHTML = `<div class="rt-bn"><button type="button" data-b="x" title="Close: back to the page">Close</button><span></span><button type="button" data-b="a" title="Show or hide the answer">Show answer</button><button type="button" data-b="p" title="Back">Back</button><button type="button" class="main" data-b="n" title="Next">Next</button></div><div class="rt-bm"></div>`;
    const M = bd.querySelector('.rt-bm'), B = x => bd.querySelector(`[data-b=${x}]`);
    const f = document.createElement('iframe'); f.title = 'Show me'; f.setAttribute('allow', 'fullscreen');
    const c = document.createElement('div'); c.className = 'rt-one'; M.append(f, c);
    function go() {
      const t = T[k]; plays(!t.f); f.hidden = !!t.f; c.hidden = !t.f; B('a').hidden = !t.f; B('p').disabled = !k; B('n').disabled = k === T.length - 1;
      B('a').textContent = key ? 'Hide answer' : 'Show answer';
      bd.querySelector('span').textContent = `Question ${t.q.n}: ` + (t.f ? `new problem ${t.i + 1} of ${t.q.new.length}` : 'Show me') + ` · ${k + 1} of ${T.length}`;
      if (!t.f) { if (inn !== t.q.n) { inn = t.q.n; f.src = board(t.q.n); } return; }
      c.innerHTML = `<div class="rt-c rgx ms"><b>${t.i + 1}</b><div class="rt-q"></div><div class="rt-fit" data-fit><div class="in${t.f.m ? '' : ' rgv'}">${t.f(key)}</div></div></div>`;
      const z = c.firstElementChild, s = Math.min(M.clientWidth / 440, M.clientHeight / 270); z.style.cssText = `width:${M.clientWidth / s}px;height:${M.clientHeight / s}px;transform:scale(${s})`; fit(c);
    }
    bd.addEventListener('click', e => { const b = e.target.closest('[data-b]'); if (!b) return; const a = b.dataset.b;
      if (a === 'x') { closeBoard(); if (from && from.focus) from.focus(); } else if (a === 'a') { key = !key; go(); } else { k = Math.max(0, Math.min(T.length - 1, k + (a === 'n' ? 1 : -1))); key = false; go(); } });
    bd.go = go; document.body.appendChild(bd); go(); B('n').focus();
  }
  function closeBoard() { if (bd) bd.remove(); bd = null; plays(false); }
  // Show me fills the view (lessons/tests/view.js): its own Help and Feedback are used, the viewer's would cover its Show answer
  function plays(on) { try { if (parent !== window && parent.document.querySelector('.av-bar')) parent.document.body.classList.toggle('av-play', on); } catch (e) { } }
  addEventListener('keydown', e => { if (!bd) return; const k = { ArrowRight: 'n', PageDown: 'n', ArrowLeft: 'p', PageUp: 'p', Escape: 'x' }[e.key]; if (k) { e.preventDefault(); e.stopPropagation(); bd.querySelector(`[data-b=${k}]`).click(); } });
  addEventListener('resize', () => bd && bd.go());
  addEventListener('resize', () => fit(el));
  load().then(() => { draw(); player().catch(() => {}); }, e => { el.innerHTML = `<p class="rt-empty">This page could not be made. ${esc(e.message)}</p>`; });
  window.AwsajReteach = S;
})();
