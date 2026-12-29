// Does an old answer stay on the slide after new numbers? (Audit 3.0, 29 Dec 2026: Show answer, then Same, left "37 m > 73 m" on 40 slides
// and no check saw it.) Opens lessons in the real player and does what a teacher does on each problem that makes new numbers on
// its slide: Show answer, then Same, then Show answer again, then First problem. After each change nothing of an answer may show.
//   node lessons/_kit/new_numbers_check.js              ALWAYS and few() below: every maker of new numbers (lessons/player/newnums/)
//   node lessons/_kit/new_numbers_check.js --kinds      more lessons: every kind of problem at least once
//   node lessons/_kit/new_numbers_check.js --all        every lesson
//   node lessons/_kit/new_numbers_check.js NAME ...     these lessons
//   ... --csv FILE      the faults as a table;  --workers N  lessons open at the same time (4)
// Do not ask AwsajNewNums.can() before Show answer here: the first look at a problem is kept, and a clean first look hides the fault.
// Ends with 1 when there is a fault. One part of before_publish.py ("numbers").
'use strict';
const fs = require('fs'), path = require('path');
const { openPages, lessons, ROOT } = require('./check_pages.js');

// lessons that had the fault: the sign in a box, rings round the right numbers, a ring in a box of a Check page
const ALWAYS = ['g1-compare-lengths-and-heights', 'g3-6-times-table-and-division-facts', 'g4-compare-and-order-numbers-to-100000'];
// every maker (kinds: every kind of problem, the names in regen_matches.json), in a box and on a slide of its own, in as few lessons as possible
function few(kinds) {
  const all = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/regen_matches.json'), 'utf8')), by = all.lessons || all, left = new Set(), of = {};
  const { kitName } = require(path.join(ROOT, 'lessons/player/newnums.js'));
  for (const s of lessons()) {
    const id = (/"id": ?"([A-Za-z0-9]+_[^"]+)"/.exec(fs.readFileSync(path.join(ROOT, 'lessons', s, 'index.html'), 'utf8')) || [])[1];
    of[s] = new Set((by[id] || []).filter(m => !/^hw|^mastery/.test(m[0])).map(m => `${/^(?:warm|pre)/.test(m[0]) ? 'box' : 'slide'} ${kitName(m[2]) || 'fact'} ${kinds ? m[2] : ''}`)); of[s].forEach(k => left.add(k));
  }
  const out = [];
  while (left.size) { let best = '', n = 0; for (const s in of) { const k = [...of[s]].filter(x => left.has(x)).length; if (k > n) { n = k; best = s; } } out.push(best); of[best].forEach(k => left.delete(k)); }
  return out;
}

// runs in the page -> { n: problems tried, bad: [{ q, label, what }] }
async function work() {
  const P = AwsajPlayer, wait = ms => new Promise(r => setTimeout(r, ms)), bad = [], ANS = '.mg-a, .mg-circ, .mg-pick, .mg-tok, [data-mg="txt"], [data-mg="note"]'; let n = 0;
  const seen = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.opacity !== '0'; };
  // a box on a Warm-up or Check page can keep its answer on: then the new answer, or a ring round it, is no old one
  let q = ''; const bare = t => String(t).replace(/<[^>]*>/g, '').replace(/[\s,]/g, ''), right = e => { if (e.closest('section').matches('.nn-on') || !shown() || !AwsajNewNums.changed(q)) return false;
    const b = e.closest('[data-an]'), A = AwsajNewNums.core.answers(AwsajNewNums.problem(q)).map(bare), t = bare(e.textContent); return !!t && (!!b && bare(b.dataset.an) === t || A.includes(t) || A.some(x => x.endsWith(')' + t) || t.endsWith(')' + x))); };
  const drawn = el => [...el.querySelectorAll(ANS)].filter(e => !e.closest('.pm, .nnb') && seen(e)), left = el => drawn(el).filter(e => !right(e));
  const empty = el => [...el.querySelectorAll('.sbox, .jbox')].filter(e => seen(e) && !e.closest('.answer, .pm, .nnb') && !e.parentElement.closest('.sbox, .jbox') && ![e, ...e.querySelectorAll('*')].some(x => seen(x) && [...x.childNodes].some(c => c.nodeType === 3 && c.nodeValue.trim())) && !e.querySelector('svg')).length;
  const say = L => { const t = L.map(e => e.matches('.mg-a') || !e.querySelector('.mg-a') ? e.textContent.trim() : '').filter(Boolean)[0]; return t ? `the old answer "${t.slice(0, 40)}"` : 'a mark of the old answer'; };
  // the teacher's own button: on a Warm-up page it does more than AwsajPlayer.answer
  const btn = () => [...document.querySelectorAll('button')].filter(b => /^(?:Show|Hide) answers?$/.test(b.textContent.trim()) && b.offsetWidth)[0], shown = () => { const b = btn(); return !!b && /^Hide/.test(b.textContent.trim()); }, press = () => { const b = btn(); if (b) b.click(); };
  const until = async f => { for (let i = 0; i < 40; i++) { if (f()) return true; await wait(25); } return false; };
  const list = AwsajRegen.list.filter(m => m.slide && m.slide.el && /^(?:warm|pre|prereq|ido|wedo|youdo|exit)$/.test(m.part));
  for (const m of list) {
    const el = m.slide.el, sec = el.closest('section'), i = P.slides.indexOf(sec), b = m.cl && m.cl.querySelector('[data-pm="same"]'); if (i < 0 || !b) continue; q = m.q;
    const put = what => bad.push({ q: m.q, slide: i + 1, what });
    P.nav.go(i, -1); await until(() => P.nav.cur() === i); await until(btn);
    const was = left(el).length; if (!shown()) press(); await until(() => left(el).length > was); await wait(30); const marks = left(el).length - was, holes = empty(el);
    b.click(); await until(() => AwsajNewNums.changed(m.q) || document.querySelector('.rgv, .rgw-pop'));
    if (!AwsajNewNums.changed(m.q)) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await wait(30); continue; }      // this one opens in a window of its own
    n++; await wait(120); let L = left(el); const words = () => el.innerText.replace(/\s+/g, ' ').slice(0, 160);
    if (L.length > was) { put(`after Show answer and Same, ${say(L)} stays on the new numbers (${words()})`); continue; }
    // the new problem's own answer: once in each box, and gone again with First problem
    // (on a Warm-up page the answers can stay on, with the new one in its box: hide them, then show them)
    if (shown()) { press(); await until(() => !shown()); await wait(120); }
    const dull = words() + empty(el), bare0 = drawn(el).length, told = () => drawn(el).length > bare0 || words() + empty(el) !== dull; press(); await until(told); await wait(150);
    const two = [...el.querySelectorAll('.jbox, .sbox')].find(x => [...x.querySelectorAll('.mg-a')].filter(seen).length > 1); if (two) put(`two answers lie on each other in one box after Same and Show answer (${words()})`);
    if (marks && !told()) put(`Show answer shows nothing on the new numbers after Same (${words()})`);
    else if (empty(el) > holes) put(`Show answer leaves ${empty(el) - holes} box${empty(el) - holes > 1 ? 'es' : ''} empty on the new numbers after Same (${words()})`);
    AwsajNewNums.restore(m.q); await wait(120); L = left(el); if (L.length > was) put(`after First problem, ${say(L)} of the new numbers stays (${words()})`);
  }
  return { n, bad };
}

async function main(A) {
  const opt = n => { const i = A.indexOf('--' + n); return i < 0 ? null : A.splice(i, 2)[1]; }, csv = opt('csv'), workers = +opt('workers') || 4, all = A.includes('--all'), names = A.filter(a => !a.startsWith('--'));
  const L = names.length ? names : all ? lessons() : [...new Set([...ALWAYS, ...few(A.includes('--kinds'))])], rows = [], tried = {}; let n = 0, done = 0; const t0 = Date.now();
  const fail = await openPages(L, { workers, ready: () => window.AwsajRegen && AwsajRegen.ready && window.AwsajNewNums && window.AwsajMagic && window.AwsajShowPic, seconds: 240, say: (slug, bad) => {
    bad.forEach(b => { rows.push([slug, b.q, b.slide, b.what]); console.log(`FAULT ${slug} slide ${b.slide}: ${b.what}`); });
    if (++done % 50 === 0) console.log(`${done} of ${L.length} lessons, ${Math.round((Date.now() - t0) / 1000)} seconds`);
  } }, async (slug, p) => { const r = await p.evaluate(work); tried[slug] = r.n; return r.bad.map(b => Object.assign(b, { key: b.q })); });
  Object.values(tried).forEach(x => { n += x; });
  fail.forEach(([s, e]) => console.log(`FAULT ${s} slide 0: the lesson could not be checked: ${e}`));
  if (csv) fs.writeFileSync(csv, '\ufeff' + [['lesson', 'problem', 'slide', 'what is wrong'], ...rows].map(r => r.map(v => '"' + String(v).replace(/"/g, '""') + '"').join(',')).join('\n') + '\n');
  console.log(`numbers: ${n} problems in ${L.length} lessons got new numbers, ${rows.length + fail.length} faults (${Math.round((Date.now() - t0) / 1000)} seconds)`);
  return rows.length || fail.length || !n ? 1 : 0;
}
module.exports = { few };
if (require.main === module) main(process.argv.slice(2)).then(c => process.exit(c), e => { console.error(e); process.exit(1); });
