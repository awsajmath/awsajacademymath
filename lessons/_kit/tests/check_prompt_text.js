#!/usr/bin/env node
/* Every word of every question reaches the paper (Tim, 5 Dec: "Write the shaded part as a decimal." printed without
   "as a decimal.", "What number is IV?" without the "?").
     node lessons/_kit/tests/check_prompt_text.js [--verbose] [--show] [--player=<paper.js>] [slug ...]
   (no browser needed; --verbose adds each problem item's words and its card's words, --show every item's, --player runs
   another copy of paper.js, for instance an older one from git show, to see what it printed)
   For every item of every landed paper (lessons/papers/<slug>/{warmup,homework}-{core,support}.json), student view and
   key view, it runs the paper player's own code (lessons/paper/paper.js: pickItem, then card, the card that both the slide
   and the printed page show) under Node with the small DOM below, and compares what the card shows with what the item
   says (its prompt, its work, its drawing, its choices, its answer line):
     LOST     a word, number or sign of the item that the card does not show, in order (a longest common subsequence of
              the two token lists; a token is a run of letters or digits, or one other character);
     FRAC     a stacked fraction (.sfrac, .frac, data-fr) that the card does not draw stacked (it would read 12, not 1/2);
     BOX      an answer box of the item's work (.box) that the card does not draw (.pp-box);
     PICK     a word to circle (.pick) or a choice (.ch) of the work that the card does not show;
     PIC      a choice's picture (an <svg> choice, or a Support choice that is a picture with its number) that the card's
              choices do not draw (5 Dec: base-ten blocks and ten frames printed their number only);
     ENTITY   a character reference (&#8202;, &amp;) printed as its letters.
   Prints each problem with the paper and the question, the counts per grade, and exits 1 when anything is lost. */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.resolve(__dirname, '../../..');
const args = process.argv.slice(2), VERBOSE = args.includes('--verbose'), SHOW = args.includes('--show'), ONLY = args.filter(a => !a.startsWith('--'));
// --player=<file>: another copy of paper.js (to see what an older player printed)
const PLAYER = (args.find(a => a.startsWith('--player=')) || '').slice(9) || path.join(ROOT, 'lessons/paper/paper.js');

/* ---------------------------------------------------------------- a small DOM (what paper.js uses to build a card) */
const VOID = new Set(['br', 'img', 'hr', 'input', 'meta', 'link', 'wbr', 'col', 'area', 'source']);
const CLOSES_P = new Set(['p', 'div', 'ul', 'ol', 'table', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'blockquote', 'pre', 'section', 'figure']);
const ENT = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: '\u00a0', minus: '\u2212', times: '\u00d7', divide: '\u00f7', ndash: '\u2013',
  frac12: '\u00bd', frac14: '\u00bc', frac34: '\u00be', deg: '\u00b0', cent: '\u00a2', hellip: '\u2026', middot: '\u00b7', thinsp: '\u2009', hairsp: '\u200a' };
const decode = s => s.replace(/&(#x[0-9a-f]+|#\d+|[a-z][a-z0-9]*);/gi, (m, e) => e[0] === '#'
  ? String.fromCodePoint(e[1] === 'x' || e[1] === 'X' ? parseInt(e.slice(2), 16) : +e.slice(1)) : ENT[e] != null ? ENT[e] : m);
const escT = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/\u00a0/g, '&nbsp;');
const escA = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/\u00a0/g, '&nbsp;');

class Node {
  constructor(type) { this.nodeType = type; this.parentNode = null; this.childNodes = []; }
  get parentElement() { return this.parentNode && this.parentNode.nodeType === 1 ? this.parentNode : null; }
  get textContent() { return this.nodeType === 3 ? this.data : this.childNodes.map(k => k.textContent).join(''); }
  set textContent(v) { this.childNodes.forEach(k => { k.parentNode = null; }); this.childNodes = []; if (v !== '') this.appendChild(new Text(String(v))); }
  appendChild(n) { if (n.nodeType === 11) { [...n.childNodes].forEach(k => this.appendChild(k)); return n; } if (n.parentNode) n.remove(); n.parentNode = this; this.childNodes.push(n); return n; }
  remove() { const p = this.parentNode; if (p) { p.childNodes.splice(p.childNodes.indexOf(this), 1); this.parentNode = null; } }
  replaceWith(...ns) {
    const p = this.parentNode; if (!p) return;
    const flat = []; ns.forEach(n => { if (typeof n === 'string') flat.push(new Text(n)); else if (n.nodeType === 11) flat.push(...n.childNodes); else flat.push(n); });
    flat.forEach(n => { if (n.parentNode) n.remove(); });
    const i = p.childNodes.indexOf(this); p.childNodes.splice(i, 1, ...flat); flat.forEach(n => { n.parentNode = p; }); this.parentNode = null;
  }
  get firstChild() { return this.childNodes[0] || null; }
  get lastChild() { return this.childNodes[this.childNodes.length - 1] || null; }
  get nextSibling() { const p = this.parentNode; return p ? p.childNodes[p.childNodes.indexOf(this) + 1] || null : null; }
}
class Text extends Node {
  constructor(d) { super(3); this.data = d; }
  cloneNode() { return new Text(this.data); }
  get outerHTML() { return escT(this.data); }
}
class Element extends Node {
  constructor(tag, attrs, svg) { super(1); this.localName = tag; this.attrs = new Map(attrs || []); this.svg = !!svg; this.dataset = {}; this.style = { setProperty() { } }; }
  get tagName() { return this.svg ? this.localName : this.localName.toUpperCase(); }
  get children() { return this.childNodes.filter(k => k.nodeType === 1); }
  get firstElementChild() { return this.children[0] || null; }
  get className() { return this.attrs.get('class') || ''; }
  set className(v) { this.attrs.set('class', String(v)); }
  get classList() { const e = this; return { contains: c => e.className.split(/\s+/).includes(c), add: c => { if (!this.contains(c)) e.className = (e.className + ' ' + c).trim(); } }; }
  get id() { return this.attrs.get('id') || ''; }
  getAttribute(k) { return this.attrs.has(k) ? this.attrs.get(k) : null; }
  setAttribute(k, v) { this.attrs.set(k, String(v)); }
  removeAttribute(k) { this.attrs.delete(k); }
  hasAttribute(k) { return this.attrs.has(k); }
  cloneNode(deep) { const e = new Element(this.localName, this.attrs, this.svg); if (deep) this.childNodes.forEach(k => e.appendChild(k.cloneNode(true))); return e; }
  get innerHTML() { return this.childNodes.map(k => k.outerHTML).join(''); }
  set innerHTML(h) { this.childNodes.forEach(k => { k.parentNode = null; }); this.childNodes = []; parseInto(this, h); }
  get outerHTML() {
    const a = [...this.attrs].map(([k, v]) => ` ${k}="${escA(v)}"`).join('');
    return `<${this.localName}${a}>` + (VOID.has(this.localName) && !this.svg ? '' : this.innerHTML + `</${this.localName}>`);
  }
  matches(sel) { return parseSel(sel).some(chain => matchChain(this, chain)); }
  closest(sel) { for (let e = this; e; e = e.parentElement) if (e.matches(sel)) return e; return null; }
  querySelectorAll(sel) { const out = []; const walk = n => n.children.forEach(k => { if (k.matches(sel)) out.push(k); walk(k); }); walk(this); return out; }
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
}
class Fragment extends Node { constructor() { super(11); } }
class Doc extends Element {
  constructor() { super('#document'); }
  createElement(t) { return new Element(String(t).toLowerCase()); } addEventListener() {} removeEventListener() {}
  createTextNode(d) { return new Text(d); }
  createDocumentFragment() { return new Fragment(); }
  getElementById(id) { const f = n => { for (const k of n.children) { if (k.id === id) return k; const r = f(k); if (r) return r; } return null; }; return f(this); }
}
Element.prototype.ownerDocument = null;

// selectors: a comma list of chains of compound selectors (tag, .class, #id, [attr], [attr="v"], *), joined by spaces
const SELC = new Map();
function parseSel(sel) {
  if (SELC.has(sel)) return SELC.get(sel);
  const r = sel.split(',').map(s => s.trim().split(/\s+/).map(c => {
    const o = { tag: null, cls: [], id: null, attr: [] };
    c.replace(/^([a-z0-9*]+)|\.([\w-]+)|#([\w-]+)|\[([\w-]+)(?:="([^"]*)")?\]/gi, (m, t, cl, id, ak, av) => {
      if (t) o.tag = t === '*' ? null : t.toLowerCase(); if (cl) o.cls.push(cl); if (id) o.id = id; if (ak) o.attr.push([ak, av]); return ''; });
    return o;
  }));
  SELC.set(sel, r); return r;
}
const matchOne = (e, o) => (!o.tag || e.localName.toLowerCase() === o.tag) && o.cls.every(c => e.className.split(/\s+/).includes(c)) &&
  (!o.id || e.id === o.id) && o.attr.every(([k, v]) => e.hasAttribute(k) && (v == null || e.getAttribute(k) === v));
function matchChain(e, chain) {
  if (!matchOne(e, chain[chain.length - 1])) return false;
  let i = chain.length - 2, a = e.parentElement;
  while (i >= 0 && a) { if (a.nodeType === 1 && matchOne(a, chain[i])) i--; a = a.parentElement; }
  return i < 0;
}

// the HTML parser: tags, attributes, text, comments; void elements; SVG children may close themselves; a block start closes an open <p>
const TOK = /<!--[\s\S]*?-->|<\/([a-zA-Z][\w:-]*)\s*>|<([a-zA-Z][\w:-]*)((?:\s+[^\s=>/]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))?)*)\s*(\/?)>|[^<]+|</g;
const ATTR = /([^\s=>/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g;
function parseInto(root, html) {
  const st = [root]; let m; TOK.lastIndex = 0;
  const inSvg = () => st.some(e => e.svg);
  while ((m = TOK.exec(html))) {
    const [all, end, tag, attrs, self] = m;
    if (all.startsWith('<!--')) continue;
    if (end) { const t = end.toLowerCase(); for (let i = st.length - 1; i > 0; i--) if (st[i].localName.toLowerCase() === t) { st.length = i; break; } continue; }
    if (tag) {
      const t = inSvg() ? tag : tag.toLowerCase(), svg = inSvg() || t.toLowerCase() === 'svg';
      if (!svg && CLOSES_P.has(t)) for (let i = st.length - 1; i > 0; i--) if (st[i].localName === 'p') { st.length = i; break; }
      const a = []; let x; ATTR.lastIndex = 0;
      while ((x = ATTR.exec(attrs || ''))) a.push([inSvg() || t === 'svg' ? x[1] : x[1].toLowerCase(), decode(x[2] != null ? x[2] : x[3] != null ? x[3] : x[4] != null ? x[4] : '')]);
      const e = new Element(t, a, svg); st[st.length - 1].appendChild(e);
      if (!(VOID.has(t) && !svg) && !(self && svg)) st.push(e);
      continue;
    }
    st[st.length - 1].appendChild(new Text(decode(all)));
  }
}
const parseHTML = h => { const d = new Doc(); const body = new Element('body'); d.appendChild(body); parseInto(body, h); return { d, body }; };

/* ---------------------------------------------------------------- paper.js, run with that DOM */
function loadPlayer() {
  let api = null;
  const win = { __paperCheck: x => { api = x; } };
  const document = new Doc();
  Object.assign(document, { currentScript: null, title: '', head: new Element('head'), body: new Element('body') });
  const ctx = vm.createContext({
    window: win, document, location: { href: 'https://example.invalid/lessons/paper/', search: '' }, URL, URLSearchParams, console,
    DOMParser: class { parseFromString(h) { const d = new Doc(); parseInto(d, h); return d; } },
    fetch: () => Promise.reject(new Error('no fetch in the check')), XMLHttpRequest: class { }, setTimeout, Promise
  });
  vm.runInContext(fs.readFileSync(PLAYER, 'utf8'), ctx, { filename: 'paper.js' });
  if (!api) throw new Error('paper.js did not give the check its functions (window.__paperCheck)');
  return api;
}

/* ---------------------------------------------------------------- the comparison */
const tokens = s => (s.match(/[\p{L}\p{N}]+|[^\s\p{L}\p{N}]/gu) || []);
function lost(want, got) {                              // the tokens of want that are not in a longest common subsequence
  const n = want.length, m = got.length, L = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) L[i][j] = want[i] === got[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const out = []; let i = 0, j = 0;
  while (i < n) { if (j < m && want[i] === got[j]) { i++; j++; } else if (j < m && L[i][j + 1] >= L[i + 1][j]) j++; else out.push(want[i++]); }
  return out;
}
// the words as read: a space at every element's edge (the card's parts are flex items, its number a span of its own),
// the same on both sides, so "1" and "Half of 14" stay two tokens
const spaced = n => n.nodeType === 3 ? n.data : ' ' + n.childNodes.map(spaced).join('') + ' ';
const textOf = h => spaced(parseHTML(String(h == null ? '' : h)).body);
const count = (h, sel) => parseHTML(String(h || '')).body.querySelectorAll(sel).length;
// a stacked fraction in the words (one drawn inside a drawing, <g data-fr>, is the drawing's): .sfrac (lesson data),
// .frac or data-fr (warm-up banks; a data-fr span wraps its .frac)
const fracsOf = b => b.querySelectorAll('.sfrac, .frac, [data-fr]').filter(e => !e.closest('svg') && (!e.matches('[data-fr]') || !e.querySelector('.frac'))).length;
const fracsIn = h => fracsOf(parseHTML(String(h || '')).body);

function checkItem(P, it, isKey) {
  const o = P.pickItem(it, isKey), html = P.card(o), out = parseHTML(html).body;
  const shown = spaced(out);
  // what the item says: the prompt, the drawing (as the view keeps it), the work, the choices, the answer line
  const src = [`<div>${it.prompt == null ? '' : it.prompt}</div>`, o.svg || ''];
  if (o.work != null) src.push(o.work);
  else {
    (Array.isArray(it.choices) ? it.choices : []).forEach(c => src.push(`<div>${c}</div>`));
    if (it.answer_line && !(o.kind === 'fraction' && o.frac_boxes) && !o.choices.length) src.push(`<div>${String(it.answer_line).replace(/_{3,}/g, ' ')}</div>`);
  }
  const want = tokens(src.map(textOf).join(' ')), got = tokens(shown);
  const probs = [];
  const miss = lost(want, got);
  if (miss.length) probs.push(['LOST', miss.join(' ')]);
  const fs_ = src.reduce((s, h) => s + fracsIn(h), 0), fo = fracsOf(out);
  if (fo < fs_) probs.push(['FRAC', `${fs_ - fo} of ${fs_} not stacked`]);
  if (o.work != null) {
    const bs = count(o.work, '.box'), bo = out.querySelectorAll('.pp-box').filter(b => !b.closest('.pp-konly')).length;
    if (bo < bs) probs.push(['BOX', `${bs - bo} of ${bs} answer boxes not drawn`]);
    const ps = count(o.work, '.pick'), po = out.querySelectorAll('.pp-pick').length;
    if (po < ps) probs.push(['PICK', `${ps - po} of ${ps} words to circle not shown`]);
    const cs = count(o.work, '.ch'), co = out.querySelectorAll('.pp-chs span').length;
    if (co < cs) probs.push(['PICK', `${cs - co} of ${cs} choices not shown`]);
  }
  // a choice's picture (an <svg> choice, or a Support choice <div><svg>..</svg><span>83</span></div>): drawn in the card's
  // choices (.pp-circle, .pp-choices), not only its number (5 Dec: base-ten blocks and ten frames printed the number only)
  if (o.work == null && o.choices.length) {
    const outer = b => b.querySelectorAll('svg').filter(sv => !sv.parentElement || !sv.parentElement.closest('svg'));
    const ps = o.choices.reduce((s, c) => s + outer(parseHTML(String(c)).body).length, 0);
    const po = out.querySelectorAll('.pp-circle, .pp-choices').reduce((s, b) => s + outer(b).length, 0);
    if (po < ps) probs.push(['PIC', `${ps - po} of ${ps} choice pictures not drawn`]);
  }
  const ent = shown.match(/&(?:#x?[0-9a-f]+|[a-z]+);/gi);
  if (ent) probs.push(['ENTITY', ent.join(' ')]);
  return { probs, want: src.map(textOf).join(' ').replace(/\s+/g, ' ').trim(), shown: shown.replace(/\s+/g, ' ').trim() };
}

// a stacked fraction needs its rule in both views, or it shows as 12: the slides (lessons/paper/paper.css) and the
// printed paper (paper.js PRINT_CSS)
function cssProblems() {
  const views = { 'slides (lessons/paper/paper.css)': fs.readFileSync(path.join(ROOT, 'lessons/paper/paper.css'), 'utf8'),
    'printed paper (paper.js PRINT_CSS)': fs.readFileSync(PLAYER, 'utf8') };
  const rules = { '.sfrac': /\.sfrac\s*>\s*\.fd\s*\{[^}]*border-top/, '.frac': /\.frac u\s*\{[^}]*border-top/ };
  const out = [];
  Object.entries(views).forEach(([v, css]) => Object.entries(rules).forEach(([c, re]) => { if (!re.test(css)) out.push(`CSS    the ${v} has no fraction bar rule for ${c}: its fractions show as 12`); }));
  return out;
}

function main() {
  const P = loadPlayer();
  const css = cssProblems();
  css.forEach(l => console.log(l));
  const dir = path.join(ROOT, 'lessons/papers');
  const slugs = (ONLY.length ? ONLY : fs.readdirSync(dir)).filter(s => fs.existsSync(path.join(dir, s))).sort();
  const per = {}, kinds = {}; let papers = 0, items = 0, bad = 0;
  for (const slug of slugs) {
    const g = slug.split('-')[0].toUpperCase();
    for (const f of ['warmup-core', 'warmup-support', 'homework-core', 'homework-support']) {
      const file = path.join(dir, slug, f + '.json'); if (!fs.existsSync(file)) continue;
      const d = JSON.parse(fs.readFileSync(file, 'utf8')); papers++;
      const F = P.forms(d)[0]; if (!F) continue;
      for (const it of F.items) {
        items++;
        const pr = { s: checkItem(P, it, false), k: checkItem(P, it, true) };
        const all = [...pr.s.probs.map(x => ['student', ...x]), ...pr.k.probs.map(x => ['key', ...x])];
        if (SHOW) console.log(`${slug}/${f} q${it.n}\n         item: ${pr.s.want}\n         card: ${pr.s.shown}`);
        if (!all.length) continue;
        bad++; per[g] = (per[g] || 0) + 1;
        new Set(all.map(x => x[1])).forEach(k => { kinds[k] = (kinds[k] || 0) + 1; });
        const seen = new Set();
        all.forEach(([v, k, msg]) => { const key = k + msg; if (seen.has(key)) return; seen.add(key);
          console.log(`${k.padEnd(6)} ${slug}/${f} q${it.n} (${v}): ${msg}  | ${JSON.stringify(it.prompt)}`); });
        if (VERBOSE) console.log(`         item: ${pr.s.want}\n         card: ${pr.s.shown}`);
      }
    }
  }
  const G = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  console.log(`checked ${papers} papers, ${items} items (student and key view); items with something missing: ${bad}` +
    (bad ? ' (' + G.filter(g => per[g]).map(g => `${g} ${per[g]}`).join(', ') + '; ' + Object.entries(kinds).map(([k, n]) => `${k} ${n}`).join(', ') + ')' : ''));
  if (css.length) console.log(`stylesheet problems: ${css.length}`);
  process.exit(bad || css.length ? 1 : 0);
}
main();
