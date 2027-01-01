// Word cards: builds lessons/player/wordcards/{flat.js, words.json, units.json} from pics/*.js and the lessons' own key words.
//   node lessons/_kit/wordcards/build_cards.js [--check] [--list]
//   --check  writes nothing; fails when a file is out of date or a key word has no card
//   --list   also prints the cards whose Arabic is not from the lessons, and where a lesson's Arabic is not the card's
// A card is one call in pics/: card(id, 'word;other name', a sentence, steps, picture, {options})
//   m, ar, tr  meaning, Arabic, Arabic in English letters. Left out: the ones most lessons use for the word
//   f          the forms to highlight on slides (regular expressions, with commas). '-' = only on Let's learn. Left out: the word and its plural
//   w          the word on the card, when it is not the first name;  pic  another card's picture
//   when       for a word with 2 meanings: the card is used when this is found in the lesson's meaning or Arabic
// words.json: {words: {id: {w, ar, tr, m, say, forms, pic}}, by: {name: [[id, when]]}, skip}. The player finds a lesson's words on its own Let's learn slide
// skip (skip.json here): {id: [text]} = the card would give the answer on a slide with this text
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.join(__dirname, '../../..'), OUT = path.join(ROOT, 'lessons/player/wordcards'), P = path.join(__dirname, 'pics'), arg = a => process.argv.includes(a);
const src = fs.readdirSync(P).filter(f => f.endsWith('.js')).sort().map(f => fs.readFileSync(path.join(P, f), 'utf8').trimEnd()).join('\n') + '\n';
const box = { window: { AwsajCards: [] }, console }; vm.runInNewContext(src, box); const CARDS = box.window.AwsajCards, { FLAT } = box.window.AwsajWordPics;
const SOLID = new Set(['vertex', 'face', 'edge', 'flat', 'curved', 'shape3d', 'solid']);
const name = s => s.replace(/['`]/g, '’').replace(/\s+/g, ' ').trim().toLowerCase();
const plain = s => s.replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#x27;/g, "'").replace(/&#39;|&rsquo;/g, '’').replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();

// ---- the lessons' key words
const LES = {}; for (const d of fs.readdirSync(path.join(ROOT, 'lessons'))) {
  const f = path.join(ROOT, 'lessons', d, 'index.html'); if (!fs.existsSync(f)) continue; const t = fs.readFileSync(f, 'utf8'), m = /<section[^>]*data-sec="Learn"[^>]*>([\s\S]*?)<\/section>/.exec(t); if (!m) continue;
  for (const c of m[1].split(/(?=<\w+ class="chip)/).slice(1)) { const w = /<b>([\s\S]*?)<\/b>/.exec(c); if (!w) continue;
    const ar = /lang="ar"[^>]*>([\s\S]*?)<\//.exec(c), tr = /\(([^()]*)\)\s*(?:<\/i>|<\/span>|<\/em>)/.exec(c), body = c.slice(w.index + w[0].length), cut = body.search(/<\w+ class="arw/);
    (LES[d] = LES[d] || []).push({ w: plain(w[1]), m: plain(cut >= 0 ? body.slice(0, cut) : body.split(/<\/(?:div|span|p)>/)[0]).replace(/^=\s*/, ''), ar: ar ? plain(ar[1]) : '', tr: tr ? plain(tr[1]) : '' }); } }
const by = {}, bad = []; for (const c of CARDS) (c.o.words || c.words).split(';').forEach(a => (by[name(a)] = by[name(a)] || []).push([c.id, c.o.when || '']));
// a card that has the word as its first name comes before one that only lists it
const first = {}; CARDS.forEach(c => (first[c.id] = name(c.words.split(';')[0]))); for (const a in by) by[a].sort((x, y) => (first[y[0]] === a) - (first[x[0]] === a));
const pick = k => { const l = by[name(k.w)]; if (!l) return null; const t = k.m + ' ' + k.ar; return (l.find(([, w]) => w && new RegExp(w, 'i').test(t)) || l.find(([, w]) => !w) || l[0])[0]; };
const used = {}; for (const [s, l] of Object.entries(LES)) for (const k of l) { const id = pick(k); if (id) (used[id] = used[id] || []).push({ s, ...k }); else bad.push(`no card: "${k.w}" (${s})`); }
const top = a => { const n = {}; a.filter(Boolean).forEach(x => (n[x] = (n[x] || 0) + 1)); return Object.keys(n).sort((x, y) => n[y] - n[x])[0] || ''; };

// ---- the cards
const words = {}, ours = [], differ = []; for (const c of CARDS) { const o = c.o, U = used[c.id] || [], w = o.w || c.words.split(';')[0], pic = o.pic || c.id;
  if (words[c.id]) bad.push('2 cards with the id ' + c.id); if (!FLAT[pic] && !SOLID.has(pic)) bad.push('no picture: ' + c.id);
  // a name that is only on another card's list is not this word's own Arabic: take the lessons that use the word itself first
  const own = U.filter(k => name(k.w) === name(w)), P1 = own.some(k => k.ar) ? own : U, ar = o.ar || top(P1.map(k => k.ar)), tr = o.tr || top(P1.filter(k => k.ar === ar).map(k => k.tr)), m = o.m || top(own.map(k => k.m)) || top(U.map(k => k.m));
  if (!ar || !tr || !m) bad.push(`${c.id} has no ${[!ar && 'Arabic', !tr && 'English letters', !m && 'meaning'].filter(Boolean).join(', ')}`);
  if (ar && !U.some(k => k.ar === ar)) ours.push([w, ar, tr]); U.forEach(k => { if (k.ar && k.ar !== ar) differ.push(`${c.id}: ${ar} | ${k.w} in ${k.s}: ${k.ar}`); });
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), base = w.replace(/\s*\([^)]*\)/g, '').trim(), pl = /[^aeiou]y$/.test(base) ? base.slice(0, -1) + 'ies' : /(s|x|sh|ch)$/.test(base) ? base + 'es' : base + 's';
  const forms = o.f === '-' ? [] : o.f ? o.f.split(',') : /^[\w ’\-]+$/.test(base) ? [base, pl].map(esc) : []; words[c.id] = { w, ar, tr, m, say: c.say, forms, pic }; }

// ---- the units of the grade level pathway, for the word wall
const seq = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/sequence.json'), 'utf8')), units = {}, lessons = {};
for (const x of seq.paces.Standard.items) { if (x.k !== 'l' || !x.u) continue; const s = seq.L[x.l][0].split('/')[1], U = units[x.u] = units[x.u] || { name: seq.units[x.u], grade: { PK: 'PK4', K: 'Kindergarten' }[x.g] || 'Grade ' + String(x.g).replace(/\D/g, ''), words: [] };
  (LES[s] || []).forEach(k => { const id = pick(k); if (id && !U.words.includes(id)) U.words.push(id); }); (lessons[s] = lessons[s] || []).includes(x.u) || lessons[s].push(x.u); }
for (const u in units) if (!units[u].words.length) delete units[u];
const skip = JSON.parse(fs.readFileSync(path.join(__dirname, 'skip.json'), 'utf8')); for (const id in skip) if (!words[id]) bad.push('skip.json: no card ' + id);
const files = { 'flat.js': src, 'words.json': JSON.stringify({ about: 'Built by lessons/_kit/wordcards/build_cards.js; do not edit by hand.', words, by, skip }) + '\n', 'units.json': JSON.stringify({ about: 'Built by lessons/_kit/wordcards/build_cards.js; do not edit by hand.', units, lessons }) + '\n' };
let old = 0; for (const [f, t] of Object.entries(files)) { const p = path.join(OUT, f); if (fs.existsSync(p) && fs.readFileSync(p, 'utf8') === t) continue; old++; if (arg('--check')) console.log('out of date: ' + f); else fs.writeFileSync(p, t); }
if (arg('--list')) { console.log(`\nArabic that is not from the lessons (${ours.length}):`); ours.forEach(x => console.log('  ' + x.join(' | '))); console.log(`\nA lesson's Arabic is not the card's (${differ.length}):`); [...new Set(differ)].forEach(x => console.log('  ' + x)); }
[...new Set(bad)].forEach(x => console.log('PROBLEM ' + x));
console.log(`${Object.keys(words).length} cards, ${Object.keys(LES).length} lessons, ${Object.keys(units).length} units; not used by a lesson: ${Object.keys(words).filter(i => !used[i]).join(', ') || 'none'}`);
process.exit(bad.length || (arg('--check') && old) ? 1 : 0);
