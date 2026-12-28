/* The Print screen (Ana, 28 Dec 2026): one big screen in 3 steps, like the Number Fluency screen.
     1 Choose      the parts of the lesson and its papers, one bold tile each; the part on screen is checked and marked
     2 See the pages   the real document, the same one that prints, with a small picture of every page
     3 Print       the answer key (after each part, or all at the end), the button, the settings
   nav.js draws it in #navPrintBox: AwsajPrintScreen(H) with nav.js's own helpers gives { open(want), draw() }.
   want = { part: the part on screen } or { only: 'sheet' | 'slides' | 'extra' | 'ms' | 'hw' | 'g2' | 'g3' } (a lesson button's
   Print, home/grouppop.js): only that one is checked. With neither: the whole lesson and its Extra Practice.

   The document. Every page comes from its own source (sheet.html, extra.html, the papers, Advanced Practice, the Group lesson's
   packets), laid out in a hidden frame, then put in one document with its styles kept inside its own wrapper (.src0, .src1 ...).
   A few parts of the sheet: only their problems stay, and they move up onto as few pages as they fit on. With the key "after
   each part", each part is followed by its own key; the whole sheet counts as one part, so it is never split.

   Settings (AwsajPrintSet, shared with the site's lesson rows, localStorage awsajPrintSet; "Remember my settings" off: this
   tab only): press = ask | show | print (what a lesson button does), hl = highlight the part on screen, key = none | each | end. */
(function () {
  'use strict';
  if (window.AwsajPrintScreen) return;
  const HERE = (document.currentScript && document.currentScript.src) || '', DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'printscreen.css'; document.head.appendChild(l); }
  const PARTS = [['warm', 'Warm-up', '#D9731A'], ['ido', 'I Do', '#1F5FA8'], ['wedo', 'We Do', '#2E7D32'], ['youdo', 'You Do', '#C0392B'], ['exit', 'Exit ticket', '#4A4F5A']];
  const NAME = Object.assign({ slides: 'Lesson slides', extra: 'Extra Practice', ms: 'Advanced Practice', hw: 'Homework' }, Object.fromEntries(PARTS));
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  /* ---------- the pages of one source, laid out in a hidden frame ---------- */
  const frames = {};
  const cssText = {};
  function frame(url) {
    return frames[url] || (frames[url] = new Promise((ok, no) => {
      const f = document.createElement('iframe'); f.className = 'pz-src'; f.tabIndex = -1; f.setAttribute('aria-hidden', 'true');
      const late = setTimeout(() => { f.remove(); no(new Error('timeout')); }, 40000);
      f.onload = async () => {
        try {
          const w = f.contentWindow, d = f.contentDocument, key = /[?&]key\b/.test(url), sheet = !/[?&](src|l)=/.test(url);
          const ready = () => (sheet ? (key ? w.AwsajKeyReady : d.readyState === 'complete') : w.__report || w.__done);
          for (let i = 0; i < 250 && !ready(); i++) await sleep(100);
          try { await Promise.race([d.fonts.ready, sleep(6000)]); } catch (e) { }
          await sleep(150); clearTimeout(late);
          if (!d.querySelector('.page')) throw new Error('no pages');
          ok({ f, d, url, css: await styles(d) });
        } catch (e) { clearTimeout(late); f.remove(); no(e); }
      };
      f.src = url; document.body.appendChild(f);
    }).catch(e => { delete frames[url]; throw e; }));
  }
  // the source's own style: what is written in it and what it links
  async function styles(d, only) {
    const out = await Promise.all([...d.querySelectorAll('style, link[rel~="stylesheet"]')].filter(x => !/help\.css/.test(x.href || '') && !(only && x.href && !only(x.href))).map(async x => {
      if (x.tagName === 'STYLE') return x.textContent;
      const t = cssText[x.href] || (cssText[x.href] = fetch(x.href).then(r => (r.ok ? r.text() : '')).catch(() => ''));
      return x.media && !/all|print/.test(x.media) ? `@media ${x.media}{${await t}}` : t; }));
    return out.join('\n');
  }
  // one page with the boxes around it, up to the body, which becomes the wrapper that holds the source's styles
  function boxed(pg, cls) {
    let el = pg.cloneNode(true);
    for (let p = pg.parentElement; p && p.tagName !== 'BODY'; p = p.parentElement) { const c = p.cloneNode(false); c.appendChild(el); el = c; }
    const b = pg.ownerDocument.body, w = document.createElement('div');
    if (b) for (const a of b.attributes) if (a.name !== 'style') w.setAttribute(a.name, a.value);
    w.classList.add(cls); w.appendChild(el);
    return w.outerHTML;
  }
  /* some parts of a sheet: the other parts' problems go, and what is left moves up onto as few pages as it fits on */
  const partOf = q => { const k = String(q || '').split('-')[0]; return k === 'pre' ? 'warm' : k === 'learn' ? 'ido' : PARTS.some(p => p[0] === k) ? k : ''; };
  const barPart = el => { const m = el.className.match(/sec-([a-z]+)/), k = m ? m[1] : ''; return /^(warm|check|pre)/.test(k) ? 'warm' : partOf(k); };
  function onlyParts(d, want) {
    const root = d.querySelector('#pages') || d.body, was = root.innerHTML, pages = [...root.querySelectorAll('.page')];
    const kept = [];
    pages.forEach(pg => pg.querySelectorAll('.pbody').forEach(pb => [...pb.children].forEach(top => {
      const blks = top.matches('.blk') ? [top] : [...top.querySelectorAll('.blk')];
      let any = false;
      blks.forEach(blk => { let sec = '';
        [...blk.children].forEach(el => {
          if (el.matches('.bar')) sec = barPart(el);
          if (el.matches('.ican, .cut')) return;
          // a part that goes on from the page before has no bar of its own: its problems say which part it is
          const q = el.closest('[data-q]') || el.querySelector('[data-q]'), k = (!el.matches('.bar') && q && partOf(q.dataset.q)) || sec;
          if (k && want.has(k)) any = true; else el.remove(); }); });
      if (any) kept.push(top); else top.remove(); })));
    const bodies = pages.map(pg => pg.querySelector('.pbody')).filter(Boolean), H = bodies.map(b => b.clientHeight);
    const hs = kept.map(x => x.getBoundingClientRect().height);
    let at = 0, used = 0;
    kept.forEach((x, i) => { if (used && used + hs[i] > H[at] + 2 && at < bodies.length - 1) { at++; used = 0; } bodies[at].appendChild(x); used += hs[i]; });
    const out = pages.slice(0, kept.length ? at + 1 : 0);
    out.forEach((pg, i) => { const n = pg.querySelector('.phead .pn'); if (n && /^\s*\d+\s*$/.test(n.textContent)) n.textContent = i + 1; });
    return { pages: out, back: () => { root.innerHTML = was; } };
  }

  /* ---------- the settings ---------- */
  const SKEY = 'awsajPrintSet', DEF = { press: 'ask', hl: true, key: 'each', keep: true };
  const read = s => { try { return JSON.parse(s.getItem(SKEY) || 'null') || {}; } catch (e) { return {}; } };
  const SET = window.AwsajPrintSet = {
    get: () => { let v = {}; try { v = Object.assign({}, read(localStorage), read(sessionStorage)); } catch (e) { } return Object.assign({}, DEF, v); },
    put(o) {
      const v = Object.assign(SET.get(), o);
      try { if (v.keep) { localStorage.setItem(SKEY, JSON.stringify(v)); sessionStorage.removeItem(SKEY); } else { localStorage.removeItem(SKEY); sessionStorage.setItem(SKEY, JSON.stringify(v)); } } catch (e) { }
      window.dispatchEvent(new Event('awsaj-print-set'));
    } };

  /* ---------- the screen ---------- */
  window.AwsajPrintScreen = function (H) {
    const { L, box, esc, LU, POP } = H, $$ = (s, r) => [...(r || box).querySelectorAll(s)];
    let sel = null, here = '', openL = false, more = false, pane = false, words = H.get('printWords', 'short'), layout = H.get('twLayout', 'cards') === 'table' ? 'table' : 'cards';
    let doc = null, turn = 0, timer = 0, busy = false, noPaper = '';   // noPaper: the part on screen has no page of its own on the student sheet
    let keyOn = true, keyAt = 'each';

    /* what this lesson has */
    const HW = () => window.AwsajHomework || {}, SH = () => window.AwsajShort, MP = () => window.AwsajManip;
    const has = k => k === 'sheet' ? !!(L.sheetHtml || L.sheet) : lone ? false : k === 'slides' ? true : k === 'extra' ? !!(L.extraHtml || H.extraUrl) : k === 'ms' ? !!L.masteryHtml : k === 'hw' ? !!HW().print : false;
    // a paper or an MW4K sheet open in the player has no parts and no other papers: all of it, and never its answers
    const lone = !!(L.paper || L.mwSheet), parts = () => { const p = lone ? [] : PARTS.filter(x => H.hasPart(x[0])); return p.length ? p : [['whole', 'All pages', '#1A1614']]; };
    const all = () => parts().length > 0 && parts().every(p => sel.parts.has(p[0]));
    const blank = () => ({ parts: new Set(), slides: false, extra: false, ms: false, hw: false, more: new Set() });

    function open(want) {
      const s = SET.get(); want = want || {}; sel = blank(); here = want.part || ''; more = false; pane = false;
      keyOn = s.key !== 'none'; if (keyOn) keyAt = s.key;
      const only = want.only || (s.hl && here ? here : '');
      if (only === 'sheet') parts().forEach(p => sel.parts.add(p[0]));
      else if (/^g[23]$/.test(only)) { sel.more.add(only + 'stu'); more = true; }
      else if (only && parts().some(p => p[0] === only)) sel.parts.add(only);
      else if (/^(slides|extra|ms|hw)$/.test(only)) sel[only] = true;
      else { parts().forEach(p => sel.parts.add(p[0])); sel.extra = has('extra'); }
      noPaper = !want.only && s.hl && !lone && PARTS.some(p => p[0] === here) && !parts().some(p => p[0] === here) ? NAME[here] : '';
      openL = sel.parts.size > 0;
      draw(); make();
    }

    /* 1 Choose */
    const chk = on => `<span class="pz-c" aria-hidden="true">${on === 'some' ? '<i></i>' : on ? LU('check') : ''}</span>`;
    const tag = k => (here === k ? '<em class="pz-tag">On screen</em>' : '');
    const row = (k, name, on, sub, col) => `<button type="button" class="pz-s${on ? ' on' : ''}" role="checkbox" aria-checked="${!!on}" data-pick="${k}">${col ? `<u style="background:${col}"></u>` : ''}${chk(on)}<span>${esc(name)}${sub ? `<small>${esc(sub)}</small>` : ''}</span>${tag(k)}</button>`;
    const tile = (k, q, name) => { const ok = has(k), on = ok && sel[k];
      return `<button type="button" class="pz-t t-${k}${on ? ' on' : ''}" role="checkbox" aria-checked="${!!on}" data-pick="${k}"${ok ? '' : ' disabled'}><span class="pz-q" aria-hidden="true">${q}</span><span class="pz-n">${name}${ok ? '' : '<small>Not in this lesson</small>'}</span>${tag(k)}${ok ? chk(on) : ''}</button>`; };
    function moreHtml() {
      const S = SH(), m = k => sel.more.has(k), g = (t, h) => (h ? `<div class="pz-g" role="group" aria-label="${t}"><h4>${t}</h4>${h}</div>` : ''), RG = window.AwsajRegen;
      const go = (a, t, s) => `<button type="button" class="pz-go2" data-act="${a}">${esc(t)}${s ? `<small>${esc(s)}</small>` : ''}${LU('chevron-right')}</button>`;
      const opts = S && S.printOpts ? S.printOpts().filter(o => ['g2', 'g3'].some(n => m(n + o.of) && (!o.g || o.g === +n[1]))) : [];
      const mps = MP() ? MP().forLesson(L) : [];
      return g('Groups', S && S.print && !lone ? [2, 3].map(n => row(`g${n}stu`, `${n} groups: student packet`, m(`g${n}stu`), '1 for each student') + row(`g${n}adult`, `${n} groups: teacher set`, m(`g${n}adult`), '1 copy')).join('') +
          (opts.length ? `<div class="pz-o">${opts.map(o => `<label><input type="checkbox" data-short="${o.k}"${o.on ? ' checked' : ''}> ${esc(o.t)}</label>`).join('')}</div>` : '') : '') +
        g('Cards and materials', (L.cards ? row('cards', 'Answer cards', m('cards'), 'To hold up in place of writing') : '') + (L.visual || L.visualHtml ? row('visual', 'Picture pages', m('visual'), 'Hands-on and picture versions') : '') +
          mps.map(x => row('mp_' + x.id, x.name, m('mp_' + x.id), x.per)).join('') + row('list', 'Materials list', m('list'), 'What to get ready, and how many')) +
        g('Teacher words', row('twl', 'Words for the lesson', m('twl'), sel.parts.size && !all() ? 'The parts you checked' : 'What to do and say') + (H.hasXpWords ? row('twx', 'Words for Extra Practice', m('twx')) : '') +
          (m('twl') || m('twx') ? seg('words', [['short', 'Short'], ['full', 'Full, with supports']], words) + seg('layout', [['cards', 'Cards'], ['table', 'Table']], layout) : '')) +
        g('Other papers', (L.warmPaper ? row('warmPaper', 'Quick facts warm-up', m('warmPaper')) : '') + (L.exitPaper ? row('exitPaper', 'Exit ticket paper', m('exitPaper')) : '') + (HW().support ? row('hwSup', 'Homework, support level', m('hwSup')) : '') +
          (RG && RG.list && RG.list.length ? go('build', 'Build an Extra Practice sheet', 'Easier or harder problems') : '') + (H.marked() ? go('marked', 'The sheet with my writing', 'What is drawn on it here') : ''));
    }
    const seg = (k, xs, v) => `<div class="pz-seg" role="group" aria-label="${{ words: 'How much', layout: 'Layout', press: 'When I press a lesson button', key: 'Answer key', keyAt: 'Where the key goes' }[k]}">${xs.map(([a, t]) => `<button type="button" data-seg="${k}" data-v="${a}" class="${a === v ? 'on' : ''}" aria-pressed="${a === v}">${t}</button>`).join('')}</div>`;
    const sw = (k, t, on) => `<button type="button" class="pz-sw" role="switch" aria-checked="${!!on}" data-sw="${k}"><b>${t}</b><i></i></button>`;
    function choose() {
      const n = parts().filter(p => sel.parts.has(p[0])).length, st = !n ? false : all() ? true : 'some';
      const sub = lone ? 'All of its pages' : L.review ? 'The 8 problems' : openL ? 'Check the parts to print' : 'Warm-up to exit ticket';
      return nfHtml() + (noPaper ? `<p class="pz-note">${noPaper} is only on the slides, so the whole lesson is checked.</p>` : '') + (has('sheet') ? `<div class="pz-t t-sheet${openL ? ' op' : ''}${n ? ' on' : ''}"><span class="pz-q" aria-hidden="true">L</span><button type="button" class="pz-n" data-act="lesson" aria-expanded="${openL}"><span>${lone ? 'This paper' : 'Lesson PDF'}<small>${sub}</small></span>${LU('chevron-down')}</button>` +
          `<button type="button" class="pz-a" role="checkbox" aria-checked="${st === 'some' ? 'mixed' : st}" aria-label="All parts of the lesson" data-pick="sheet">${chk(st)}</button></div>` +
          (openL ? `<div class="pz-sub">${parts().map(([k, t, c]) => row(k, t, sel.parts.has(k), '', c)).join('')}</div>` : '') : '') +
        (lone ? '' : tile('slides', 'S', 'Lesson slides') + tile('extra', 'X', 'Extra Practice') + tile('ms', 'A', 'Advanced Practice') + tile('hw', 'H', 'Homework') +
        `<button type="button" class="pz-more" data-act="more" aria-expanded="${more}">More: groups, cards, teacher words ${LU('chevron-down')}</button>` + (more ? `<div class="pz-mb">${moreHtml()}</div>` : ''));
    }
    // Number Fluency is on the screen: its own sheets come first (Tim, 24 Dec)
    function nfHtml() {
      const NF = window.AwsajNF, np = NF && NF.prints && NF.prints(); if (!np) return '';
      const nb = ([k, t, s]) => `<button type="button" class="pm-nfb" data-nfp="${k}">${LU('printer')}<span><b>${esc(t)}</b><small>${esc(np.days > 1 && k !== 'ans' ? 'A new page each day' : s)}</small></span></button>`;
      return `<div class="pm-nf" role="group" aria-label="Number Fluency sheets"><div class="pm-nfh">${LU('zap')}<span><b>Number Fluency</b><small>${esc(np.title)}</small></span></div>` +
        (np.main.length ? `<div class="pm-nfg">${np.main.map(nb).join('')}</div>` : '<div class="npnote">Loading the sheets…</div>') +
        `<div class="pm-nfo"><span>Days</span><span class="pm-nfd" role="group" aria-label="How many days">${[1, 2, 3, 4, 5, 10].map(v => `<button type="button" data-nfd="${v}" class="${v === np.days ? 'on' : ''}" aria-pressed="${v === np.days}">${v}</button>`).join('')}</span><button type="button" class="pm-nfk${np.key ? ' on' : ''}" data-nfk="1" aria-pressed="${np.key}">${LU(np.key ? 'check' : 'x', 'lu-s')} Answer key</button></div>` +
        (np.more.length ? `<button type="button" class="pm-nfm" data-act="nfmore" aria-expanded="${!!nfMore}">More kinds of sheet ${LU(nfMore ? 'chevron-up' : 'chevron-down', 'lu-s')}</button>${nfMore ? `<div class="pm-nfg">${np.more.map(nb).join('')}</div>` : ''}` : '') + '</div>';
    }
    let nfMore = false;

    /* 3 Print */
    const picked = () => [...(all() ? ['sheet'] : [...sel.parts]), ...['slides', 'extra', 'ms', 'hw'].filter(k => sel[k]), ...sel.more];
    const canKey = () => !lone && (sel.parts.size || sel.extra || sel.ms || sel.hw || ['warmPaper', 'exitPaper', 'hwSup'].some(k => sel.more.has(k)));
    const what = () => { const p = picked(); return p.length !== 1 ? '' : p[0] === 'sheet' ? (lone ? '' : 'Lesson PDF') : NAME[p[0]] || ''; };
    function side() {
      if (pane) { const s = SET.get();
        return `<h3>${LU('settings')} Print settings</h3><div class="pz-cd"><b>When I press a lesson button</b>${seg('press', [['ask', 'Ask me'], ['show', 'Show'], ['print', 'Print']], s.press)}` +
          `<small>${s.press === 'ask' ? 'You choose Show or Print each time.' : 'To change it back, open Print in any lesson, then Settings.'}</small>${sw('hl', 'Highlight the part on screen', s.hl)}<b>Answer key</b>${seg('key', [['none', 'None'], ['each', 'After each part'], ['end', 'At the end']], s.key)}` +
          `${sw('keep', 'Remember my settings', s.keep)}<small>${s.keep ? 'Kept on this computer.' : 'Kept until you close this tab.'}</small></div><button type="button" class="pz-done" data-act="set">Done</button>`; }
      const n = picked().length, c = doc ? doc.n : 0, k = doc && doc.keys;
      return `<h3><span>3</span>Print</h3><div class="pz-cd">${canKey() ? sw('key', 'Answer key', keyOn) + (keyOn ? seg('keyAt', [['each', 'After each part'], ['end', 'At the end']], keyAt) : '') : ''}` +
        `<button type="button" class="pz-print" data-act="print"${doc && c && !busy ? '' : ' disabled'}><span>${LU('printer')} Print ${esc(what())}</span><small>${!n ? 'Check something first' : busy || !doc ? 'Making the pages…' : c + (c === 1 ? ' page' : ' pages') + (k ? ', with the key' : '')}</small></button>` +
        `<button type="button" class="pz-lk" data-act="pdf"${doc && c && !busy ? '' : ' disabled'}>Save as PDF</button>${doc && doc.notes.length ? `<p class="pz-note" role="status">${esc(doc.notes.join(' '))}</p>` : ''}</div>` +
        `<button type="button" class="pz-lk pz-set" data-act="set">${LU('settings')} Settings</button>`;
    }

    // the whole screen the first time, then only what changed, so the pages stay and the lists keep their place
    function draw() {
      if (!sel) return;
      H.loadManip();
      if (!box.querySelector('.pz')) box.innerHTML = `<div class="nph"><b>${LU('printer')} Print</b><small class="pz-title">${esc(L.title || document.title)}</small><button class="npx" data-act="close" title="Close (Esc)" aria-label="Close">${LU('x')}</button></div>` +
        '<div class="pz"><div role="group" class="pz-1" aria-label="Choose"><h3><span>1</span>Choose</h3><div class="pz-list"></div></div>' +
        '<div role="group" class="pz-2" aria-label="See the pages"><h3><span>2</span>See the pages</h3><div class="pz-v"><div class="pz-big"><p class="pz-w" role="status"></p></div><div class="pz-th"></div></div></div><div role="group" class="pz-3" aria-label="Print"></div></div>';
      const a = document.activeElement, id = a && box.contains(a) ? ['pick', 'act', 'seg', 'sw', 'nfd', 'nfk'].filter(k => a.dataset[k]).map(k => `[data-${k}="${a.dataset[k]}"]${k === 'seg' ? `[data-v="${a.dataset.v}"]` : ''}`)[0] : '';
      box.querySelector('.pz-list').innerHTML = choose(); box.querySelector('.pz-3').innerHTML = side();
      if (id) { const b = box.querySelector(id); if (b) b.focus({ preventScroll: true }); }
      wait();
    }
    function wait() { const v = box.querySelector('.pz-v'); if (!v) return; v.classList.toggle('busy', busy); const w = v.querySelector('.pz-w'); w.textContent = !picked().length ? 'Check something on the left to see its pages here.' : busy ? 'Making the pages…' : ''; }

    /* ---------- the document ---------- */
    const abs = u => new URL(u, H.base()).href;
    async function build(on) {
      const css = [], srcs = {}, notes = [], out = [], end = [], T = window.AwsajShortPrint || await H.script('shortprint.js', () => window.AwsajShortPrint);
      const cls = F => srcs[F.url] || (srcs[F.url] = (c => { css.push(T.scopeCss(F.css, '.' + c, F.url)); return c; })('src' + Object.keys(srcs).length));
      const add = (F, pages, label, key, to) => pages.forEach(pg => (to || out).push({ html: boxed(pg, cls(F)), label: key ? 'Key' : label, of: label, key: !!key }));
      const fail = name => notes.push(name + ' could not be loaded. Check the connection and try again.');
      const keyTo = keyAt === 'end' ? end : out, keyed = keyOn && canKey();
      const pics = async (url, label) => (await H.pdfPages(url)).forEach(src => out.push({ html: `<div class="imgpage"><img src="${src}" alt=""></div>`, label }));
      // a paper and its key
      const paper = async (url, keyUrl, label) => {
        try { const F = await frame(abs(url)); if (!on()) return; add(F, [...F.d.querySelectorAll('.page')], label); } catch (e) { return fail(label); }
        if (keyed && keyUrl) try { const K = await frame(abs(keyUrl)); if (on()) add(K, [...K.d.querySelectorAll('.page')], label, true, keyTo); } catch (e) { fail(label + ' key'); } };
      const sheet = L.sheetHtml || (/\.html?$/i.test(L.sheet || '') ? L.sheet : '');
      if (sel.parts.size && sheet) {
        const some = !all(), names = [...parts()].filter(p => sel.parts.has(p[0])).map(p => p[0]);
        const cut = async (ks, key, to) => { const F = await frame(abs(sheet + (key ? '?key' : ''))); if (!on()) return;
          const label = !some ? 'Lesson' : ks.length > 1 ? 'Lesson' : NAME[ks[0]];
          if (!some) return add(F, [...F.d.querySelectorAll('.page')], label, key, to);
          const r = onlyParts(F.d, new Set(ks)); try { add(F, r.pages, label, key, to); } finally { r.back(); } };
        try {
          if (some && keyed && keyAt === 'each') for (const k of names) { await cut([k]); await cut([k], true); }
          else { await cut(names); if (keyed) await cut(names, true, keyTo); }
        } catch (e) { fail('The lesson sheet'); }
      } else if (sel.parts.size) { try { await pics(L.sheet, 'Lesson'); if (!all()) notes.push('This sheet is a PDF, so all of its pages print.'); } catch (e) { fail('The lesson sheet'); } }
      if (!on()) return null;
      if (sel.slides) try { await slides(css, out, T); } catch (e) { fail('The slides'); }
      if (sel.extra) { if (L.extraHtml) await paper(L.extraHtml, L.extraHtml + '?key', 'Extra Practice'); else try { await pics(H.extraUrl, 'Extra Practice'); } catch (e) { fail('Extra Practice'); } }
      if (sel.ms) await paper(L.masteryHtml + '&print', L.masteryHtml + '&key', 'Advanced Practice');
      if (sel.hw) await paper(HW().print, HW().printKey, 'Homework');
      if (!on()) return null;
      const m = k => sel.more.has(k);
      if (m('hwSup')) await paper(HW().support, HW().support + '&view=key', 'Homework, support');
      if (m('warmPaper')) await paper(L.warmPaper, L.warmPaper + '&view=key', 'Quick facts');
      if (m('exitPaper')) await paper(L.exitPaper, L.exitPaper + '&view=key', 'Exit ticket paper');
      for (const g of [2, 3]) for (const w of ['stu', 'adult']) if (m(`g${g}${w}`)) { try { const F = await packet(g, w); if (!on()) return null; add(F, F.pages, `${g} groups`); } catch (e) { fail(`The ${g} groups packet`); } }
      if (m('cards')) try { await pics(L.cards, 'Answer cards'); } catch (e) { fail('The answer cards'); }
      if (m('visual')) { if (L.visualHtml) await paper(L.visualHtml, '', 'Picture pages'); else try { await pics(L.visual, 'Picture pages'); } catch (e) { fail('The picture pages'); } }
      const M = [...sel.more].some(k => /^(list$|mp_)/.test(k)) ? await H.loadManip() : null;
      if (M) { css.push(M.CSS); M.forLesson(L).filter(x => m('mp_' + x.id)).forEach(x => (M.pages ? M.pages(x.id, L) : [{ svg: M.page(x.id, L) }]).forEach(p => out.push({ html: `<div class="mp-pg${p.land ? ' mp-land' : ''}">${p.svg}</div>`, label: x.name }))); }
      if (M && m('list')) out.push({ html: M.listPage(L, [sel.parts.size ? ['Student sheet', '1 per student', 'Print, then Lesson PDF'] : null, L.cards ? ['Answer cards (no writing access)', '1 set per student who needs it', 'Print, then More, then Answer cards'] : null].filter(Boolean)), label: 'Materials' });
      let tw = null;
      if (m('twl') || m('twx')) tw = H.words(m('twl') && m('twx') ? 'both' : m('twl') ? 'lesson' : 'xp', layout, words, sel.parts.size && !all() ? [...sel.parts] : null);
      return { css, pages: out.concat(end), notes, tw, T };
    }
    // the lesson's own slides as they fill the screen, 2 on a page, with no answers showing
    let slideCss = null;
    async function slides(css, out, T) {
      const P = window.AwsajPlayer, bar = s => ((s.querySelector('.bar span') || {}).textContent || '').trim(), boxes = [];
      const at = P.slides.map((s, i) => i).filter(i => !P.slides[i].dataset.ms && P.slides[i].dataset.sec !== 'Homework' && !/Extra Practice/i.test(bar(P.slides[i])));
      const cls = [...new Set([...document.documentElement.classList, ...document.body.classList])].join(' ');
      for (const i of at) {
        const s = P.nav.copyOf(i); s.classList.add('on');
        s.querySelectorAll('.answer').forEach(x => { x.hidden = true; }); s.querySelectorAll('button, .pm, template, .tfcue').forEach(x => x.remove());
        s.querySelectorAll('.picked, .stephide, .wshow').forEach(x => x.classList.remove('picked', 'stephide', 'wshow'));
        boxes.push(`<div class="pz-sl"><b>${boxes.length + 1}</b><div class="shw" style="width:700px;height:394px"><div class="shs ${cls}" style="transform:scale(.4375)"><div id="stage" class="pz-stage">${s.outerHTML}</div></div></div></div>`);
        if (i % 4 === 3) await sleep(0);
      }
      slideCss = slideCss || T.scopeCss(await styles(document, x => /\/player\//.test(x)), '.shs', DIR);
      css.push(slideCss);
      for (let i = 0; i < boxes.length; i += 2) out.push({ html: `<div class="pz-sp">${boxes.slice(i, i + 2).join('')}</div>`, label: 'Slides' });
    }
    // a Group lesson packet: short.js writes it in a hidden frame, and its pages come from there
    async function packet(g, which) {
      const S = SH(), f = document.createElement('iframe'); f.className = 'pz-src'; f.tabIndex = -1; f.setAttribute('aria-hidden', 'true'); document.body.appendChild(f);
      try {
        const w = f.contentWindow; w.close = () => { }; await S.print(which, { win: w, groups: g });
        for (let i = 0; i < 300 && !w.__shortReady; i++) await sleep(100);
        if (!w.__shortReady) throw new Error('timeout');
        await sleep(100);
        const d = f.contentDocument, bar = d.getElementById('ppbar'); if (bar) bar.remove();
        const pages = [...d.querySelectorAll('.page, .tpage, .fold, .imgpage, .flupg, .pk-blank, .hnote')].filter(x => !x.parentElement.closest('.page, .tpage, .fold, .imgpage, .flupg, .hnote'));
        if (!pages.length) throw new Error('no pages');
        return { d, url: `packet-${g}-${which}`, css: await styles(d), pages };
      } finally { setTimeout(() => f.remove(), 0); }
    }

    const FONTS = ['Lexend', 'Andika'].map(n => [400, 700].map(w => `@font-face{font-family:${n};src:url(${DIR}fonts/${n.toLowerCase()}-${w}.woff) format('woff');font-weight:${w}}`).join('')).join('');
    const PAGE = `@page{size:A4 portrait;margin:0}@page land{size:A4 landscape;margin:0}html,body{margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pzp{width:210mm;height:297mm;overflow:hidden;position:relative;background:#fff;break-after:page;break-inside:avoid}.pzp:last-of-type{break-after:auto}.pzp.land{page:land;width:297mm;height:210mm}
.pzp .page{margin:0!important;box-shadow:none!important;break-after:auto!important;page-break-after:auto!important}.pzp>div{margin:0!important}.pzp>[class*=src]{padding:0!important;background:#fff!important}
.imgpage{width:210mm;height:297mm}.imgpage img{width:100%;height:100%;object-fit:contain;display:block}
.pzp .mp-pg{break-after:auto}.pzp>.pz-sp{box-sizing:border-box;padding:12mm 0!important;height:297mm}.pz-sl{width:700px;margin:0 auto 12mm;font:700 17px Lexend,sans-serif}.pz-sl>b{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#1A1614;color:#fff;margin:0 0 2mm}
.shw{contain:strict;position:relative;overflow:hidden;border:1.5px solid #bbb;border-radius:4px;background:#fff}.shs{position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0;background:#fff;overflow:hidden;font-family:Andika,'Segoe UI',sans-serif}.shs{margin:0!important;padding:0!important}.shs .pz-stage{position:absolute!important;inset:0!important;width:1600px!important;height:900px!important;transform:none!important;margin:0!important;overflow:hidden}.shs section{display:block!important}
.pzp>.twp{box-sizing:border-box;width:100%;height:100%;padding:12mm 12mm 14mm!important;position:relative}.twdoc *{box-sizing:border-box}.pzp.land>.twp{padding:10mm 10mm 12mm!important}.twp>footer{position:absolute;right:12mm;bottom:6mm;font:8.5pt Lexend,sans-serif;color:#555}`;
    // the teacher words are one long text: put on pages here, so each page can be seen and counted before it prints
    function wordPages(d, tw) {
      const land = !tw.portrait, page = () => { const w = d.createElement('div'); w.className = 'pzp' + (land ? ' land' : ''); w.dataset.label = 'Words'; w.innerHTML = '<div class="twp twdoc"></div>'; d.body.appendChild(w); return w.firstChild; };
      const src = d.createElement('div'); src.innerHTML = tw.body;
      let p = page(); const full = () => { const r = p.getBoundingClientRect(), l = p.lastElementChild, cs = d.defaultView.getComputedStyle(p); return l && l.getBoundingClientRect().bottom > r.bottom - parseFloat(cs.paddingBottom); };
      const put = (el, head) => { p.appendChild(el); if (!full() || p.children.length === 1) return; p = page(); if (head) p.appendChild(head); p.appendChild(el); };
      [...src.children].forEach(el => {
        if (el.matches('.brk') && p.children.length) p = page();
        if (el.matches('.twgrid')) { const cs = [...el.children]; for (let i = 0; i < cs.length; i += 2) { const g = d.createElement('div'); g.className = 'twgrid'; g.append(...cs.slice(i, i + 2)); g.style.marginBottom = '3.5mm';
            const last = p.lastElementChild; put(g, i === 0 && last && last.matches('h2') ? last : null);
            for (let z = .97; z > .6 && full(); z -= .03) g.style.zoom = z; } }
        else if (el.matches('table')) { const mk = () => { const t = el.cloneNode(false); const h = el.querySelector('thead'); if (h) t.appendChild(h.cloneNode(true)); t.appendChild(d.createElement('tbody')); return t; };
          let t = mk(); p.appendChild(t); let sec = null;
          [...el.querySelectorAll('tbody > tr')].forEach(r => { t.lastElementChild.appendChild(r); if (full() && t.lastElementChild.children.length > 1) { const lone = sec && sec.nextElementSibling === r ? sec : null; p = page(); t = mk(); p.appendChild(t); if (lone) t.lastElementChild.appendChild(lone); t.lastElementChild.appendChild(r); } sec = r.matches('.sec') ? r : null; }); }
        else put(el);
      });
      const ps = [...d.querySelectorAll('.twp')]; ps.forEach((x, i) => x.insertAdjacentHTML('beforeend', `<footer>Teacher words · ${i + 1} of ${ps.length}</footer>`));
    }
    const title = () => `${L.title || ''} · ${what() || 'Print'}`;
    async function make() {
      const me = ++turn, on = () => me === turn && box.classList.contains('open');
      clearTimeout(timer);
      if (!picked().length) { busy = false; doc = null; clear(); return draw(); }
      busy = true; draw();
      await sleep(0); if (me !== turn) return;
      let B = null; try { B = await build(() => me === turn); } catch (e) { B = { css: [], pages: [], notes: ['The pages could not be made (' + e.message + ').'] }; }
      if (me !== turn || !B) return;
      const f = document.createElement('iframe'); f.title = 'The pages to print'; f.className = 'pz-doc'; f.style.visibility = 'hidden';
      box.querySelector('.pz-big').appendChild(f);
      const d = f.contentDocument;
      d.open(); d.write(`<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="${esc(H.base())}"><title>${esc(title())}</title><style>${B.css.join('\n')}</style><style>${FONTS}${B.tw ? H.scope(B.tw.css, '.twdoc') : ''}${PAGE}</style></head><body>` +
        B.pages.map((p, i) => `<div class="pzp" data-i="${i}" data-label="${esc(p.label)}"${p.key ? ` data-key="${esc(p.of || '')}"` : ''}>${p.html}</div>`).join('') + '</body></html>'); d.close();
      try {
        await Promise.race([(async () => { d.body.getBoundingClientRect(); await sleep(40); await Promise.all([...d.fonts].map(x => x.load().catch(() => { }))); await Promise.all([...d.images].map(x => x.decode().catch(() => { }))); })(), sleep(8000)]);
        if (B.tw) wordPages(d, B.tw);
        await H.fitPages(d);
      } catch (e) { }
      if (me !== turn) return f.remove();
      doc = { f, d, n: d.querySelectorAll('.pzp').length, keys: d.querySelectorAll('.pzp[data-key]').length, notes: B.notes };
      $$('.pz-doc').forEach(x => { if (x !== f) x.remove(); });
      busy = false; thumbs(); view(); f.style.visibility = ''; draw();
      box.dispatchEvent(new CustomEvent('pz-ready'));
    }
    const later = () => { clearTimeout(timer); turn++; busy = !!picked().length; draw(); timer = setTimeout(make, 250); };
    const clear = () => { $$('.pz-doc, .pz-ths').forEach(x => x.remove()); };

    /* 2 See the pages: the document fits the width; the small pages beside it are the same document again */
    // (made smaller as a picture, never laid out again: a line that wraps here wraps the same way on paper)
    const VIEW = 'html{background:#E4DDCD}body{padding:14px 0 1px!important}.pzp{margin:0 auto 16px;box-shadow:0 0 0 1px #8f8674,0 3px 10px rgba(0,0,0,.25)}';
    function view() {
      if (!doc) return; const { f, d } = doc; let st = d.getElementById('pzView'); if (!st) { st = d.createElement('style'); st.id = 'pzView'; d.head.appendChild(st); }
      const wide = d.querySelector('.pzp.land') ? 1123 : 794, W = f.clientWidth || 600, z = Math.max(.2, (W - 34) / wide), at = d.scrollingElement.scrollTop / (doc.z || z);
      st.textContent = `@media screen{${VIEW}body{width:${wide}px;transform-origin:0 0;transform:translateX(10px) scale(${z.toFixed(4)})}}`;
      st.textContent += `@media screen{html{height:${Math.ceil(d.body.offsetHeight * z)}px;overflow-x:hidden}}`; doc.z = z; d.scrollingElement.scrollTop = at * z;
      d.addEventListener('scroll', mark, { passive: true }); d.defaultView.addEventListener('keydown', H.key, true);
    }
    function thumbs() {
      const host = box.querySelector('.pz-th'); host.innerHTML = ''; if (!doc) return;
      const f = document.createElement('iframe'); f.className = 'pz-ths'; f.title = 'Small pictures of the pages'; host.appendChild(f);
      const d = f.contentDocument, src = doc.d.documentElement.cloneNode(true); d.open(); d.write('<!doctype html>' + src.outerHTML); d.close();
      const Z = .105, st = d.createElement('style'); st.textContent = `html,body{background:none!important}body{padding:2px 4px 8px!important}.th{display:block;box-sizing:border-box;width:98px;margin:0 0 9px;padding:4px;border:2.5px solid #1A1614;border-radius:8px;background:#fff;color:#1A1614;font:700 13px/1.25 Lexend,sans-serif;text-align:center;cursor:pointer}.th i{display:block;height:118px;width:83px;margin:0 auto;overflow:hidden}.th .pzp{transform:scale(${Z});transform-origin:0 0;pointer-events:none}.th .pzp.land{transform:scale(.0745)}.th i:has(.land){height:60px}.th span{display:block;padding-top:3px}.th.key{border-color:#A3231B;color:#A3231B}.th.on{background:#F6C96A}.th:focus-visible{outline:3px solid #1F5FA8;outline-offset:1px}`;
      d.head.appendChild(st);
      d.querySelectorAll('.pzp').forEach((p, i) => { const b = d.createElement('div'); b.className = 'th' + (p.dataset.key != null ? ' key' : ''); b.tabIndex = 0; b.setAttribute('role', 'button'); b.setAttribute('aria-label', `Page ${i + 1}: ${p.dataset.label}${p.dataset.key ? ', ' + p.dataset.key : ''}`);
        const pic = d.createElement('i'); p.replaceWith(b); pic.appendChild(p); b.appendChild(pic); b.insertAdjacentHTML('beforeend', `<span>${esc(p.dataset.label)}</span>`);
        b.onclick = () => { const t = doc.d.querySelectorAll('.pzp')[i]; doc.d.scrollingElement.scrollTop += t.getBoundingClientRect().top - 10; mark(i); };
        b.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); b.onclick(); } }; });
      d.defaultView.addEventListener('keydown', H.key, true); mark(0);
    }
    function mark(to) {
      const f = box.querySelector('.pz-ths'); if (!f || !doc) return;
      let i = typeof to === 'number' ? to : 0;
      if (typeof to !== 'number') { const mid = doc.d.defaultView.innerHeight / 3; [...doc.d.querySelectorAll('.pzp')].forEach((p, k) => { if (p.getBoundingClientRect().top <= mid) i = k; }); }
      const th = [...f.contentDocument.querySelectorAll('.th')]; th.forEach((x, k) => x.classList.toggle('on', k === i));
      const t = th[i]; if (t) { const r = t.getBoundingClientRect(), h = f.clientHeight; if (r.top < 0 || r.bottom > h) f.contentDocument.scrollingElement.scrollTop += r.top - h / 3; }
    }
    new ResizeObserver(() => { if (doc && box.classList.contains('open')) view(); }).observe(box);

    /* print it. An iPad or iPhone prints the whole page and not a frame, so there the pages open in their own tab */
    const IOS = /iPad|iPhone/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1);
    function print(pdf) {
      if (!doc || busy) return;
      if (IOS) {
        const w = window.open('', '_blank'); if (!w) return H.toast('Allow pop-ups for this site to open the pages.');
        const c = doc.d.documentElement.cloneNode(true), v = c.querySelector('#pzView'); if (v) v.textContent = `@media screen{${VIEW}}#ppbar{position:sticky;top:0;z-index:9;background:#1A1614;padding:10px;text-align:center}#ppbar button{font:700 18px Lexend,sans-serif;background:#F6C96A;border:0;border-radius:10px;padding:10px 20px}@media print{#ppbar{display:none}}`;
        c.querySelector('body').insertAdjacentHTML('afterbegin', '<div id="ppbar"><button onclick="print()">Print or save as PDF</button></div>');
        w.document.open(); w.document.write('<!doctype html>' + c.outerHTML); w.document.close(); return;
      }
      if (pdf) H.toast('In the print window, choose "Save as PDF" as the printer.');
      const was = document.title; document.title = title();
      try { doc.f.contentWindow.focus(); doc.f.contentWindow.print(); } finally { setTimeout(() => { document.title = was; }, 500); }
    }

    /* the taps */
    box.addEventListener('change', e => { const o = e.target.closest('[data-short]'); if (o) { SH().setPrint(o.dataset.short, o.checked); later(); } });
    box.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b || b.disabled) return; const D = b.dataset;
      if (D.pick) {
        const k = D.pick;
        if (k === 'sheet') { if (all()) sel.parts.clear(); else { parts().forEach(p => sel.parts.add(p[0])); openL = true; } }
        else if (parts().some(p => p[0] === k)) sel.parts.has(k) ? sel.parts.delete(k) : sel.parts.add(k);
        else if (k in sel) sel[k] = !sel[k]; else sel.more.has(k) ? sel.more.delete(k) : sel.more.add(k);
        return later();
      }
      if (D.seg) { const v = D.v;
        if (D.seg === 'words') { words = v; H.put('printWords', v); return later(); }
        if (D.seg === 'layout') { layout = v; H.put('twLayout', v); return later(); }
        if (D.seg === 'keyAt') { keyAt = v; SET.put({ key: v }); return later(); }
        if (D.seg === 'key') { SET.put({ key: v }); keyOn = v !== 'none'; if (keyOn) keyAt = v; return later(); }
        SET.put({ [D.seg]: v }); return draw(); }
      if (D.sw) { if (D.sw === 'key') { keyOn = !keyOn; return later(); } SET.put({ [D.sw]: !SET.get()[D.sw] }); return draw(); }
      if (D.nfp) { H.close(); return window.AwsajNF.print(D.nfp); }
      if (D.nfd || D.nfk) { window.AwsajNF.printSet(D.nfd ? 'days' : 'key', D.nfd); return draw(); }
      if (D.act === 'close') return POP ? POP.close() : H.close();
      if (D.act === 'lesson') { openL = !openL; return draw(); }
      if (D.act === 'more') { more = !more; draw(); if (more) box.querySelector('.pz-more').scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
      if (D.act === 'nfmore') { nfMore = !nfMore; return draw(); }
      if (D.act === 'set') { pane = !pane; return draw(); }
      if (D.act === 'print') return print();
      if (D.act === 'pdf') return print(true);
      if (D.act === 'build') { H.close(); return window.AwsajRegen.xpBuilder(); }
      if (D.act === 'marked') { H.close(); return H.marked().click(); }
    });
    return { open, draw, doc: () => doc, busy: () => busy };
  };
})();
