// Opens the slides of a lesson in the real player as a teacher sees them, presses Show answer on each, and hands back what is on
// the screen: the words, the answer boxes, the ringed choices, and anything covered, cut off or hidden. Used by slide_check.js;
// what counts as a fault is in slide_rules.js. A headless browser and a small server on this computer; nothing outside is asked.
const { serve } = require('./tool_open.js');

// runs in the page once: window.awsajSlide(i) shows slide i with its answers and reads it
function pageCode() {
  const wait = ms => new Promise(r => setTimeout(r, ms)), P = () => window.AwsajPlayer;
  const NOT = '.pm, .bar, .ps-layer, style, script, template, .fbb, .hear-b, .hear-l, .hear-br, .cpa-pill, .cpa-chips, .tick, .badge, .st, .wtag, .fillwork';
  const ANS = '.kd, .jp, .mg-a, .wansv, .answer, .aval, .a, .mg-note, [data-mg], .mg-pick, .lp';
  const BOX = '.jbox, .sbox, .dbox', FRAC = '.sfrac, .fr, .frac, .mg-fr';
  const seen = e => { const c = getComputedStyle(e); return c.visibility !== 'hidden' && c.display !== 'none' && +c.opacity > .05; };
  const shown = e => { if (getComputedStyle(e).visibility === 'hidden') return false; for (let x = e; x && x.tagName !== 'SECTION'; x = x.parentElement) { const c = getComputedStyle(x); if (c.display === 'none' || +c.opacity <= .05) return false; } return true; };
  const dotted = n => { if (!n.classList.contains('ans') || !shown(n)) return false; const c = getComputedStyle(n, '::after').backgroundColor; return !/^rgba\(.*, 0\)$|^rgb\(255, 255, 255\)$/.test(c); };      // the decimal point's ring is filled in
  const tidy = t => t.replace(/\u00a0/g, ' ').replace(/[ \t\n]+/g, ' ').replace(/ ?¶[ ¶]*/g, ' ¶ ').trim().replace(/^¶ | ¶$/g, '').trim();
  // the words as they are read: a/b for a fraction, □ an empty box; ⟦ ⟧ round what Show answer wrote
  function words(root, mark) {
    let out = '';
    let tight = 0;      // inside an answer box or a fraction: its digits are one number, whatever their layout
    const go = (n, ans) => {
      if (n.nodeType === 3) { out += n.nodeValue; return; }
      if (n.nodeType !== 1) return;
      if (n.matches(NOT) || n.namespaceURI.endsWith('/svg')) { out += ' '; return; }
      if (!seen(n) && !(n.tagName === 'SPAN' && n.querySelector('*') && getComputedStyle(n).display !== 'none')) return;
      if (n.tagName === 'BR') { out += ' ¶ '; return; }
      if (n.matches('.gdp')) { out += '.'; return; }
      if (n.matches('.jp')) { if (dotted(n)) out += '.'; return; }
      if (n.matches('.js[data-c]')) { out += n.dataset.c; return; }      // the : of a time
      const now = ans || n.matches('.kd, .mg-a, .mg-pick, [data-mg]');
      if (n.matches(FRAC)) {
        const a = n.querySelector('.fn, .n') || n.firstElementChild, b = n.querySelector('.fd, .d') || n.lastElementChild;
        if (a && b && a !== b) { tight++; out += ' '; go(a, now); out += '/'; go(b, now); out += ' '; tight--; return; }
      }
      if (n.matches(BOX)) {
        const at = out.length; tight++; for (const c of n.childNodes) go(c, true); tight--;
        const got = out.slice(at).replace(/\s/g, '');
        out = out.slice(0, at) + (got ? (mark ? ' ⟦' + out.slice(at).trim() + '⟧ ' : ' ' + out.slice(at).trim() + ' ') : ' □ '); return;
      }
      const d = getComputedStyle(n).display, block = !tight && (/^(block|flex|grid|list-item|table|table-row)$/.test(d) || n.matches('td, th, .a, .aval'));
      if (block) out += ' ¶ ';
      if (n.tagName === 'SUP') out += '^';
      if (n.matches('.yw, .yq')) out += ' ';
      if (n.matches('.sch, .spick')) { out += (n.matches('.mg-pick') ? ' ◉' : ' ○') + '('; for (const c of n.childNodes) go(c, now); out += ') '; return; }
      (n.shadowRoot || n).childNodes.forEach(c => go(c, now));
      if (block) out += ' ¶ ';
    };
    root.childNodes.forEach(c => go(c, false));
    return tidy(out);
  }
  const pictureWords = root => [...root.querySelectorAll('svg text')].filter(t => !t.closest('.pm, .bar, .ps-layer, button') && shown(t)).map(t => t.textContent.replace(/\s+/g, ' ').trim()).filter(Boolean);
  // a number sentence drawn as a picture (1/2 = 2/4): its numbers from left to right, one over the other = a fraction
  const drawn = root => [...root.querySelectorAll('svg')].filter(v => !v.closest('.pm, .bar, .ps-layer, button') && !v.parentElement.closest('svg') && shown(v)).map(v => {
    const T = [...v.querySelectorAll('text')].filter(t => shown(t) && t.textContent.trim()).map(t => { const r = t.getBoundingClientRect(); return { t: t.textContent.trim(), x: r.left + r.width / 2, y: r.top + r.height / 2, h: r.height, w: r.width }; });
    if (T.length < 3 || T.length > 30 || !T.some(t => /^[=<>]$/.test(t.t))) return '';
    const O = [], used = new Set(), e = T.find(t => /^[=<>]$/.test(t.t));
    for (const t of T) { if (used.has(t)) continue; const u = T.find(q => q !== t && !used.has(q) && Math.abs(q.x - t.x) < Math.max(t.w, q.w) * .5 && Math.abs(q.y - t.y) < t.h * 1.7 && /^\d+$/.test(q.t) && /^\d+$/.test(t.t)); used.add(t); if (u) { used.add(u); const [a, b] = t.y < u.y ? [t, u] : [u, t]; O.push({ t: a.t + '/' + b.t, x: a.x, y: (a.y + b.y) / 2 }); } else O.push(t); }
    if (O.some(o => Math.abs(o.y - e.y) > e.h * .6)) return '';
    return O.sort((a, b) => a.x - b.x).map(o => o.t).join(' ');
  }).filter(Boolean);
  // words the lesson holds for this problem that nobody can see
  function hidden(root) {
    const out = [], w = document.createTreeWalker(root, 4); let n;
    while ((n = w.nextNode())) { const e = n.parentElement; if (!/\d/.test(n.nodeValue) || e.closest(NOT + ',' + ANS + ', .talkf, aw-why, svg') || shown(e)) continue; out.push(n.nodeValue.replace(/\s+/g, ' ').trim()); }
    return [...new Set(out)];
  }
  const boxes = root => [...root.querySelectorAll(BOX)].filter(b => shown(b) && b.getBoundingClientRect().width > 3 && !b.closest('.talkf, .answer') && !b.parentElement.closest(BOX))
    .map(b => { const o = { got: words(b) }; if (b.dataset.an) o.an = b.dataset.an; if (o.an && o.an.includes('.') && b.querySelector('.jp') && ![...b.querySelectorAll('.jp.ans')].some(dotted)) o.point = 1; const p = b.closest('.ylist li, .ccell, .wcell, .acell, .ecell'); if (p && p !== root) o.in = 1; return o; });
  // what is inside each red ring that Show answer drew on a picture
  const rings = S => { const T = [], w = document.createTreeWalker(S, 4); let n; while ((n = w.nextNode())) { const e = n.parentElement; if (!n.nodeValue.trim() || e.closest('.pm, .bar, .ps-layer, style, script, button') || !shown(e)) continue; const g = document.createRange(); g.selectNodeContents(n); const r = g.getBoundingClientRect(); T.push([n.nodeValue.trim(), r.left + r.width / 2, r.top + r.height / 2]); }
    const out = [], sr = S.getBoundingClientRect(); S.querySelectorAll('[data-mg] rect, [data-mg] ellipse, rect[data-mg], ellipse[data-mg], [data-mg] path').forEach(m => { if (m.tagName === 'path' && !/z\s*$/i.test(m.getAttribute('d') || '')) return; const c = getComputedStyle(m); if (c.fill !== 'none' || !/^rgb\((?:19[89]|2\d\d), [2-4]\d, [2-4]\d\)$/.test(c.stroke)) return; const r = m.getBoundingClientRect(); if (r.width < 8 || r.width * r.height > sr.width * sr.height * .4) return; out.push(T.filter(t => t[1] > r.left && t[1] < r.right && t[2] > r.top && t[2] < r.bottom).map(t => t[0]).join(' ')); });
    S.querySelectorAll('svg .mg-pick').forEach(m => { if (!shown(m)) return; const r = m.getBoundingClientRect(); out.push(T.filter(t => t[1] > r.left && t[1] < r.right && t[2] > r.top && t[2] < r.bottom).map(t => t[0]).join(' ')); });
    return out; };
  // boxes in a picture that stay empty while others like them were filled by Show answer: [filled, empty]
  const RECT = 'rect:not([data-mg])';
  function pictureBoxes(root) {
    let full = 0, empty = 0;
    root.querySelectorAll('svg').forEach(v => {
      if (v.closest('.pm, .bar, .ps-layer, button') || v.parentElement.closest('svg') || !shown(v)) return;
      const T = [...v.querySelectorAll('text')].filter(shown).map(t => { const r = t.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, mg: !!t.closest('[data-mg]') }; }), like = {};
      v.querySelectorAll(RECT).forEach(b => { if (b.closest('[data-mg]')) return; const r = b.getBoundingClientRect(), c = getComputedStyle(b); if (r.width < 9 || r.height < 9 || c.stroke === 'none' || !(parseFloat(b.getAttribute('rx')) > 0)) return;      // answer boxes have round corners, the parts of a bar or a grid do not
       
        const k = [b.getAttribute('rx') || 0, c.fill, c.stroke, c.strokeDasharray, Math.round(parseFloat(c.strokeWidth) * 4)].join('|'), inn = T.filter(t => t.x > r.left && t.x < r.right && t.y > r.top && t.y < r.bottom), o = like[k] = like[k] || []; o.push({ r, n: inn.length, mg: inn.some(t => t.mg) }); });
      for (const k in like) { const F = like[k].filter(b => b.mg), E = like[k].filter(b => !b.n && F.some(f => f.r.width / b.r.width < 2.6 && b.r.width / f.r.width < 2.6 && f.r.height / b.r.height < 2 && b.r.height / f.r.height < 2)); if (F.length) { full += F.length; empty += E.length; } }
    });
    return full && empty ? [full, empty] : null;
  }
  // a picture that Show answer drew across words that were there before
  function across(root) {
    const out = []; if (!root.querySelector('[data-mg]')) return out;
    const T = [], w = document.createTreeWalker(root, 4); let n;
    while ((n = w.nextNode())) { const e = n.parentElement; if (!/[\p{L}\d]/u.test(n.nodeValue) || e.closest('.pm, .bar, .ps-layer, style, script, button, [data-mg], .answer') || !shown(e)) continue; const g = document.createRange(); g.selectNodeContents(n); T.push([n.nodeValue.trim(), g.getBoundingClientRect(), e]); }
    for (const [t, r, e] of T) { let hit = 0; const X = Math.min(24, Math.max(6, Math.round(r.width / 4))), Y = 6; for (let i = 0; i < X; i++) for (let j = 0; j < Y; j++) { const q = document.elementFromPoint(r.left + r.width * (.06 + .88 * i / (X - 1)), r.top + r.height * (.26 + .48 * j / (Y - 1))); const m = q && q.closest('[data-mg]'); if (!m || q.tagName === 'text' || q.tagName === 'tspan' || q.contains(e)) continue; const c = getComputedStyle(q); if (c.stroke !== 'none' && (c.fill === 'none' || +c.fillOpacity * c.opacity > .85)) hit++; } if (hit >= Math.max(5, X * Y * .1)) out.push(t.slice(0, 40)); }
    return out;
  }
  function covered(S) {
    const sr = S.getBoundingClientRect(), k = sr.width / 1600, out = [], T = [], w = document.createTreeWalker(S, 4); let n;
    while ((n = w.nextNode())) {
      const e = n.parentElement; if (!n.nodeValue.trim() || e.closest('.pm, .bar, .ps-layer, style, script, template, .fbb, button, .tick, .answer.inbox') || !shown(e)) continue;
      const g = document.createRange(); g.selectNodeContents(n);
      for (const r of g.getClientRects()) if (r.width > 2 && r.height > 2) T.push({ e, r, t: n.nodeValue.replace(/\s+/g, ' ').trim().slice(0, 40), svg: !!e.closest('svg') });
    }
    const st = document.createElement('style'); st.textContent = 'section.on *{pointer-events:auto!important}'; document.head.appendChild(st);
    const solid = x => { const c = getComputedStyle(x); if (x.closest('svg')) { if (x.tagName === 'svg' || x.tagName === 'g') return false; return c.fill !== 'none' && +c.fillOpacity * c.opacity > .85 && !/, 0\)$/.test(c.fill); } const m = /rgba?\(([^)]+)\)/.exec(c.backgroundColor); return !!m && (m[1].split(',').length < 4 || +m[1].split(',')[3] > .5); };
    for (const { e, r, t } of T) {
      const h = r.height * .2, v = e.closest('svg'), vr = v && v.getBoundingClientRect(); if (vr && getComputedStyle(v).overflow !== 'visible' && (r.left > vr.right || r.right < vr.left || r.top > vr.bottom || r.bottom < vr.top)) continue;      // cut away by its picture: never seen
      if (r.right > sr.right + 6 * k || r.left < sr.left - 6 * k || r.bottom - h > sr.bottom + 4 * k || r.top + h < sr.top - 4 * k) { out.push({ why: 'off the slide', t }); continue; }
      let bad = 0, by = null; const X = [.2, .5, .8];
      for (const f of X) { const q = document.elementFromPoint(r.left + r.width * f, r.top + r.height * .52); if (!q || !S.contains(q) || q === e || q.contains(e) || e.contains(q) || q.closest('.ps-layer')) continue; if (q.closest('button, .pm')) { bad++; by = by || q; } else if (solid(q) && (q.closest('text') !== e.closest('text') || !q.closest('text'))) { bad++; by = q; } }
      if (bad >= 2 && !/^[?_□.…\s]+$/.test(t)) out.push({ why: 'covered', t, by: (by.closest('.talkf') ? 'Talk first box' : by.closest('.pm') ? 'the + button' : by.closest('svg') ? (by.closest('[data-mg]') ? 'the answer picture' : 'the picture') : '.' + String(by.className).split(' ')[0]) });
    }
    // two pieces of writing on top of each other
    const box = x => { const h = x.r.height, cut = x.svg ? .24 : .26; return [x.r.left, x.r.top + h * cut, x.r.right, x.r.bottom - h * cut]; };
    const L = T.map(x => ({ x, b: box(x) }));
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) {
      const a = L[i], b = L[j]; if (a.x.e === b.x.e || (a.x.svg && b.x.svg && a.x.e.closest('text') === b.x.e.closest('text')) || (a.x.e.closest(FRAC) && a.x.e.closest(FRAC) === b.x.e.closest(FRAC))) continue;
      const W = Math.min(a.b[2], b.b[2]) - Math.max(a.b[0], b.b[0]), H = Math.min(a.b[3], b.b[3]) - Math.max(a.b[1], b.b[1]); if (W <= 0 || H <= 0) continue;
      const m = Math.min((a.b[2] - a.b[0]) * (a.b[3] - a.b[1]), (b.b[2] - b.b[0]) * (b.b[3] - b.b[1])); if (W * H <= m * .3 || /^[_\s]+$/.test(a.x.t) || /^[_\s]+$/.test(b.x.t)) continue;
      const hit = document.elementsFromPoint((Math.max(a.b[0], b.b[0]) + Math.min(a.b[2], b.b[2])) / 2, (Math.max(a.b[1], b.b[1]) + Math.min(a.b[3], b.b[3])) / 2);      // both are really there (not cut away)
      if (hit.includes(a.x.e) && hit.includes(b.x.e)) out.push({ why: 'words on words', t: a.x.t + ' | ' + b.x.t });
    }
    // a row squeezed to nothing: its words lie on the rows around it
    S.querySelectorAll('.ylist > li').forEach(e => { if (shown(e) && e.textContent.trim() && e.getBoundingClientRect().height < 16 * k) out.push({ why: 'words on words', t: 'row ' + (e.textContent.match(/^\s*\d+/) || [''])[0].trim() + ' of the list | the words above it' }); });
    across(S).forEach(t => out.push({ why: 'covered', t, by: 'the answer picture' }));
    st.remove();
    // the Talk first box over the picture
    const tf = S.querySelector(':scope > .talkf'); if (tf) { const r = tf.getBoundingClientRect(); [...S.querySelectorAll('svg')].filter(v => !v.closest('.pm, .bar, .talkf, .ps-layer, button') && !v.parentElement.closest('svg') && shown(v)).forEach(v => { const q = v.getBoundingClientRect(); if (q.bottom > r.top + 6 * k && q.top < r.bottom && q.right > r.left && q.height > 20) out.push({ why: 'covered', t: 'picture', by: 'Talk first box' }); }); }
    return out.slice(0, 12);
  }
  // waits until nothing on the slide has changed for a moment (at least `least`, at most `most` ms)
  const still = async (S, least, most) => { let last = performance.now(); const t = last, m = new MutationObserver(() => { last = performance.now(); }); m.observe(S, { subtree: true, childList: true, attributes: true, characterData: true }); await wait(least); while (performance.now() - last < 90 && performance.now() - t < most) await wait(20); m.disconnect(); };
  // slow: more time before each reading (a second look at a slide with a finding)
  window.awsajSlide = async (i, slow) => {
    P().nav.go(i, -1); const S = P().slides[i]; await still(S, slow ? 700 : 70, slow ? 2500 : 900);
    const o = { n: i + 1, sec: S.dataset.sec || '', bar: ((S.querySelector('.bar span') || {}).textContent || '').trim() };
    if (/^(Title|Where)/.test(o.sec) || S.classList.contains('msc') || S.dataset.msc) return Object.assign(o, { skip: 1 });
    const cells = [...S.querySelectorAll('.wcell, .acell, .ccell, .ecell, .ylist > li')], roots = cells.length ? cells : [S];
    const had = [...document.querySelectorAll('button')].filter(x => x.offsetParent && /^Show answer/.test(x.innerText.trim()))[0]; o.button = !!had;
    const before = roots.map(r => words(r)), hid = roots.map(hidden);
    if (had) { had.click(); await still(S, slow ? 1000 : 130, slow ? 3000 : 1500); }
    o.probs = roots.map((r, k) => {
      const q = r.matches('section') ? (r.querySelector(':scope > .pm') || {}).dataset : ((r.querySelector('.pm') || {}).dataset), b = r.querySelector('.badge');
      const ab = r.querySelector('.answer:not([hidden])') || (r.matches('section') ? null : r.querySelector('.a, .aval, .lp')), z = { q: (q && q.q) || S.dataset.q || '', no: b ? b.textContent.trim() : '', before: before[k], after: words(r, 1), boxes: boxes(r) };
      if (ab) { z.line = words(ab); if (ab.matches('.answer.inbox')) z.inbox = 1; } const wa = r.querySelector('.wansv, .mg-note'); if (wa && !z.line) z.line = words(wa);
      const pw = pictureWords(r); if (pw.length) z.pic = pw.slice(0, 60);
      const dr = drawn(r); if (dr.length) z.drawn = dr; const marks = r.querySelectorAll('svg [data-mg], svg[data-mg]').length; if (marks) { z.marks = marks; const mt = [...r.querySelectorAll('svg text')].filter(t => t.closest('[data-mg]') && shown(t)).map(t => t.textContent.trim()).filter(Boolean); if (mt.length) z.wrote = mt.slice(0, 40); }
      const pb = pictureBoxes(r); if (pb) z.picBoxes = pb;
      z.ch = [...r.querySelectorAll('.sch, .spick')].filter(e => shown(e) && !e.closest('.talkf')).map(e => [words(e), e.classList.contains('mg-pick') ? 1 : 0]); if (!z.ch.length) delete z.ch;
      const h2 = hid[k].filter(t => hidden(r).includes(t)); if (h2.length) z.hidden = h2;
      return z;
    });
    const tf = S.querySelector(':scope > .talkf'); if (tf) { o.talk = words(tf.shadowRoot ? { childNodes: tf.shadowRoot.childNodes } : tf); }
    const sm = S.querySelector('.bar small'); if (sm) o.small = sm.textContent.trim();
    const al = cells.length && S.querySelector(':scope > .answer:not([hidden])'); if (al) { o.line = words(al); if (al.matches('.inbox')) o.inbox = 1; }
    roots.forEach((r, k) => { const rg = rings(r); if (rg.length) o.probs[k].rings = rg; });
    if (tf && tf.shadowRoot) { const on = [...tf.shadowRoot.querySelectorAll('*')].filter(e => shown(e) && /rgb\(198, 40, 40\)/.test(getComputedStyle(e).outlineColor) && parseFloat(getComputedStyle(e).outlineWidth) > 2 && getComputedStyle(e).outlineStyle !== 'none'); if (on[0]) o.right = words(on[0]); }
    const c = covered(S); if (c.length) o.covered = c;
    return o;
  };
}

// slugs -> each(slug, { slides, errors } or { fail }) as they are done; stop() true ends early; size [w, h]
// opt.slow: more time for each slide (a second look)
// opt.only(slug, n): read only these slides
// opt.first: run in the page before the slides are read
// parts: 'main' (all but Mastery Practice and Homework) or 'all'
async function readLessons(slugs, each, opt = {}) {
  const { chromium } = require('playwright'), srv = opt.port ? { port: opt.port, close() {} } : await serve(), b = await chromium.launch(), Q = slugs.slice(), [width, height] = opt.size || [1366, 768];
  const one = async () => {
    while (Q.length && !(opt.stop && opt.stop())) {
      const slug = Q.shift(); let res = null;
      for (let go = 0; go < 2 && !(res && !res.fail); go++) {
        const x = await b.newContext({ viewport: { width, height }, serviceWorkers: 'block', reducedMotion: 'reduce' }), errors = [];
        try {
          const p = await x.newPage(); p.setDefaultTimeout(60000); p.on('pageerror', e => errors.push(String(e).slice(0, 160)));
          await p.route(/^https?:\/\/(?!127\.0\.0\.1|localhost)/, r => r.abort());
          await p.goto(`http://127.0.0.1:${srv.port}/lessons/${slug}/index.html?layout=aplus&bar=simple&stems=auto`, { waitUntil: 'load' });
          await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic && window.AwsajWarmAns && window.AwsajAplus && AwsajAplus.ready);
          await p.evaluate(() => document.fonts && document.fonts.ready.then(() => 1)); await p.waitForTimeout(400);
          await p.evaluate(pageCode);
          if (opt.first) await p.evaluate(opt.first);
          const all = await p.evaluate(() => AwsajPlayer.slides.map(s => s.classList.contains('ms') || 'ms' in s.dataset ? 'Mastery' : s.dataset.sec)), slides = [];
          for (let i = 0; i < all.length; i++) { if (opt.only ? !opt.only(slug, i + 1) : (all[i] === 'Mastery' || all[i] === 'Homework') && opt.parts !== 'all') continue; const r = await p.evaluate(([i, slow]) => awsajSlide(i, slow), [i, !!opt.slow]); if (r.skip) continue; r.part = all[i]; slides.push(r); }
          res = { slides, errors: [...new Set(errors)] };
        } catch (e) { res = { fail: String(e).slice(0, 300) }; }
        await x.close();
      }
      await each(slug, res);
    }
  };
  await Promise.all(Array.from({ length: opt.workers || 4 }, one)); await b.close(); srv.close();
}
// one lesson; first: something to do in the page before it is read (the test puts faults in)
const readSlides = async (slug, first) => { let out; await readLessons([slug], (s, r) => { out = r; }, { first, workers: 1 }); return out; };
module.exports = { readLessons, readSlides };
