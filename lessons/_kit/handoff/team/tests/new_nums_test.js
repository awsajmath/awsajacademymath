// New numbers inside the slide (Tim, 27 Dec, audit #41 "Yes, Grade 3 facts first"; lessons/player/newnums.js): Easier, Same and
// Harder on a Grade 3 multiply or divide fact change the problem ON its slide. For each random problem:
// - no window opens; the slide shows a different problem; every number sentence on it is true once the answers show;
// - Show answer fills the answers in; the pen writes on the slide; the Guide has the new answers and new facts, not the lesson's;
// - Harder is harder: a missing number, or facts further up the tables than the lesson's (told by this test, not by the engine);
// - Show me plays the new numbers; "First problem" brings the lesson's own slide, Guide and pen lines back exactly.
//   KIT=place (a kit of newnums/, all grades) or none (Grade 3 multiply and divide); LESSON=regex, TYPE=regex narrow it
//   node lessons/_kit/handoff/team/tests/new_nums_test.js PORT [how many = 25, or all] [seed = 1] [screenshot dir] [part, as 1/3]
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const PORT = +(process.argv[2] || 8977), ALL = process.argv[3] === 'all', N = +(ALL ? 9999 : process.argv[3] || 25), SEED = +(process.argv[4] || 1), SHOTS = process.argv[5] || '', PART = (process.argv[6] || '1/1').split('/').map(Number);
const ROOT = path.join(__dirname, '../../../../..'), wait = ms => new Promise(r => setTimeout(r, ms));
let fin = 0; let s0 = SEED * 7919; const rnd = () => { s0 = (s0 * 1103515245 + 12345) % 2147483648; return s0 / 2147483648; };
const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

// every Grade 3 problem with these buttons (which of them change in the slide is asked in the lesson itself)
const all = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/regen_matches.json'), 'utf8')), byLesson = all.lessons || all;
const KIT = process.env.KIT || '', LES = new RegExp(process.env.LESSON || (KIT ? '^(?:pk|k|g[1-5])-' : '^g3-')), TYPE = new RegExp(process.env.TYPE || (KIT ? '.' : '^multdiv_')), kitName = require(path.join(ROOT, 'lessons/player/newnums.js')).kitName;
const idOf = d => { try { return (fs.readFileSync(path.join(ROOT, 'lessons', d, 'index.html'), 'utf8').match(/"id": ?"([A-Za-z0-9]+_[^"]+)"/) || [])[1]; } catch (e) { return ''; } };
const lessons = shuffle(fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => LES.test(d)).sort().filter(d => { const v = byLesson[idOf(d)]; return v && v.some(x => TYPE.test(x[2]) && (!KIT || kitName(x[2]) === KIT)); }));
if (!lessons.length) { console.log('no lessons found'); process.exit(1); }

// how hard a set of facts is: the biggest "other number" (2, 5 and 10 are the easy tables), and one more band for a missing number
const band = n => [0, 1, 2, 5, 10].includes(n) ? 1 : n <= 4 ? 2 : n <= 9 ? 3 : n <= 12 ? 4 : n <= 30 ? 5 : 6;
const facts = t => { const o = []; for (const m of t.matchAll(/(\d+) ?([×÷]) ?(\d+) ?= ?(\d+)/g)) o.push(m[2] === '×' ? [+m[1], +m[3]] : [+m[3], +m[4]]); return o; };
const hard = (t, missing) => { const f = facts(t); return (f.length ? f.reduce((a, [x, y]) => a + band(x) + band(y) + x * y / 1000, 0) / f.length : 0) + (missing ? 2 : 0); };
const truths = t => { const o = []; t = t.replace(/(\d),(?=\d{3}(?!\d))/g, '$1'); for (const m of t.matchAll(/(?<![\d./] ?|[×÷+−] ?)((?:\d+(?:\.\d+)? ?[×÷+−] ?)+\d+(?:\.\d+)?) ?= ?(?=((?:\d+(?:\.\d+)? ?[×÷+−] ?)*\d+(?:\.\d+)?)(?! ?(?:r\b|[\d./]| \d+\/)))/g)) { const v = s => Function('return ' + s.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-'))(); o.push([m[0] + m[2], Math.abs(v(m[1]) - v(m[2])) < 1e-9]); } return o; };

// in the page: the problem's words and numbers as they show (answers too when they show), and its boxes that come before "="
const READ = q => {
  const m = AwsajRegen.list.find(m => m.q === q), el = m.slide.el, hid = [...el.querySelectorAll('.kd')].map(k => getComputedStyle(k).visibility === 'hidden' || getComputedStyle(k).opacity === '0'), c = el.cloneNode(true);
  c.querySelectorAll('.kd').forEach((k, i) => { if (hid[i]) k.textContent = ''; });      // an answer digit that does not show yet
  c.querySelectorAll('svg, .pm, .nnb, .answer, .talkf, .badge, .bar, .goal, style, script, .wtag, .wansv').forEach(e => e.remove());
  c.querySelectorAll('.jp.ans, .gdp').forEach(e => { e.textContent = '.'; });
  c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); if (n && d) f.textContent = ' ' + n.textContent.trim() + '/' + d.textContent.trim() + ' '; });
  let t = '', miss = false;
  const walk = (n, live) => { for (const x of n.childNodes) { if (x.nodeType === 3) t += x.nodeValue; else if (x.nodeType === 1) { if (x.matches('.sch, .spick')) { t += ' ; '; walk(x); t += ' ; '; } else if (x.matches('.jbox, .sbox')) { t += ' ' + (x.textContent.trim() || '□') + ' '; if (/^\s*([×÷]|=\s*\d)/.test((x.nextSibling || {}).textContent || '')) miss = true; else if (/^\s*=/.test((x.nextSibling || {}).textContent || '')) miss = true; } else { walk(x); if (/^(DIV|BR|P|LI|TR)$/.test(x.tagName)) t += ' ; '; } } } };
  walk(c); return { t: t.replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim(), miss };
};
// its pictures (a problem can change only there)
const PIC = q => { const c = AwsajRegen.list.find(m => m.q === q).slide.el.cloneNode(true); c.querySelectorAll('.pm, .nnb, [data-mg], .mg-ring').forEach(e => e.remove()); return [...c.querySelectorAll('svg')].map(s => s.innerHTML.replace(/ class=""/g, '')).join('|'); };
// what the Show me window says on this step, its picture's words too
const STEP = () => { const x = document.querySelector('.ps-layer'); return x ? [...x.querySelectorAll('.ps-scroll, .ps-q, .ps-parts, .ps-big')].map(e => e.innerText + ' ' + [...e.querySelectorAll('svg text')].map(t => t.textContent).join(' ')).join(' ').replace(/\s+/g, ' ') + ' ' + (/Step \d+ of \d+/.exec(x.innerText) || [''])[0] : ''; };
// the teacher's own Show answer button (a warm-up shows its answers another way than AwsajMagic.ans)
const ANSWER = () => { const b = [...document.querySelectorAll('button')].filter(b => /^(Show|Hide) answer$/.test(b.textContent.trim()) && b.offsetWidth)[0]; if (!b) throw new Error('no Show answer button'); b.click(); };
const GUIDE = () => (document.querySelector('#guide, .guide, #apGuide') || document.body).innerText.replace(/\s+/g, ' ');
const HTML = q => { const m = AwsajRegen.list.find(m => m.q === q), c = m.slide.el.cloneNode(true); c.querySelectorAll('.pm, .nnb, .pvis svg, [data-mg]').forEach(e => e.remove()); return c.textContent.replace(/\s+/g, ' ') + '|' + [...m.slide.el.querySelectorAll('svg')].filter(s => !s.closest('.pm, .nnb')).map(s => s.querySelectorAll('circle').length).join(); };

(async () => {
  const b = await chromium.launch(), fails = [], rows = []; let made = 0, li = 0;
  const mine = lessons.filter((x, i) => i % PART[1] === PART[0] - 1), want = Math.ceil(N / PART[1]) - (PART[0] - 1 >= (N % PART[1] || PART[1]) ? 1 : 0);
  while (made < want && li < mine.length * (ALL ? 1 : 3)) {
    const slug = mine[li++ % mine.length], p = await b.newPage({ viewport: { width: 1366, height: 768 } }), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/?layout=aplus&bar=simple&stems=auto`);
    await p.waitForFunction(() => window.AwsajRegen && AwsajRegen.ready && window.AwsajNewNums && window.AwsajSteps && window.AwsajNav && AwsajNav.toc && window.AwsajMagic && AwsajMagic.ans && window.AwsajShowPic, null, { timeout: 60000 }); await wait(1500);
    const can = await p.evaluate(([all, kit, type]) => AwsajRegen.list.filter(m => m.slide && m.part !== 'hw' && new RegExp(type).test(m.type) && (!kit || AwsajNewNums.core.kitName(m.type) === kit) && AwsajNewNums.can(m) && (all || AwsajNewNums.has(m, 'harder'))).map(m => m.q), [ALL, KIT, TYPE.source]), pick = can.filter(q => !rows.some(r => r.id === slug + ' ' + q));
    if (!pick.length) { await p.close(); continue; }
    for (const q of ALL ? pick : [pick[Math.floor(rnd() * pick.length)]]) { const top = await p.evaluate(q => !AwsajNewNums.has(AwsajRegen.list.find(m => m.q === q), 'harder'), q), id = slug + ' ' + q, bad = m => fails.push(id + ': ' + m); made++;
    await p.evaluate(q => { const m = AwsajRegen.list.find(m => m.q === q), sec = m.slide.el.closest('section'); AwsajPlayer.nav.go(AwsajPlayer.slides.indexOf(sec), [...sec.querySelectorAll('.wcell, .ccell, .ecell')].indexOf(m.slide.el)); }, q); await wait(500);
    const was = await p.evaluate(READ, q), wasHtml = await p.evaluate(HTML, q), wasPic = await p.evaluate(PIC, q), wasGuide = await p.evaluate(GUIDE);
    await p.evaluate(ANSWER); await wait(250); const wasA = await p.evaluate(READ, q), RING = q => { const e = AwsajRegen.list.find(m => m.q === q).slide.el; return !e.querySelector('.sch, .spick') || !!e.querySelector('.mg-pick, .mg-circ'); }, wasRing = await p.evaluate(RING, q); await p.evaluate(ANSWER); await wait(200);
    // a pen line of the teacher's on the lesson's own problem
    const pen = async dy => {
      const box = await p.evaluate(([q, dy]) => { const m = AwsajRegen.list.find(m => m.q === q), r = m.slide.el.getBoundingClientRect(); AwsajPlayer.setTool('pen'); return [Math.max(r.left, 80) + 60, r.top + r.height * dy]; }, [q, dy]); await wait(150);
      const n = () => p.evaluate(() => AwsajPlayer.inkApi.strokes.get(AwsajPlayer.nav.cur()).length), n0 = await n();
      await p.mouse.move(...box); await p.mouse.down(); await p.mouse.move(box[0] + 90, box[1] + 12, { steps: 6 }); await p.mouse.up(); await wait(150);
      const n1 = await n(); await p.evaluate(() => AwsajPlayer.setTool('pointer')); return [n0, n1]; };
    const ink0 = await pen(.6);
    // Harder, from the problem's own corner button
    await p.evaluate(([q, k]) => { const m = AwsajRegen.list.find(m => m.q === q); m.cl.querySelector('[data-pm="' + k + '"]').click(); }, [q, top ? 'same' : 'harder']); await wait(700);
    if (await p.evaluate(() => [...document.querySelectorAll('.rgv, .rgw')].some(e => e.offsetWidth > 300))) bad('the window opened');
    const now = await p.evaluate(READ, q); if (now.t === was.t && await p.evaluate(PIC, q) === wasPic) bad('the slide did not change'); if (/□|▢/.test(was.t) && !/□/.test(now.t)) bad('an answer shows before Show answer: ' + now.t);
    // the parts that finish the picture (newnums/finish.js) wait for Show answer, and the ? goes away with it
    const FIN = q => { const e = AwsajRegen.list.find(m => m.q === q).slide.el, vis = x => getComputedStyle(x).visibility === 'visible'; return { a: [...e.querySelectorAll('.nqa')].map(vis), q: [...e.querySelectorAll('.nq')].map(vis) }; };
    { const F = await p.evaluate(FIN, q); if (F.a.some(x => x) || F.q.some(x => !x)) bad('the finished picture shows before Show answer'); if (F.a.length) fin++; }
    const guide = await p.evaluate(GUIDE), ans = await p.evaluate(q => AwsajNewNums.core.answers(AwsajNewNums.problem(q)), q);
    const [i0, i1] = await pen(.62); if (i1 !== i0 + 1) bad(`the pen did not write (${i0} to ${i1})`); if (i0 !== ink0[1] - 1 && i0 !== 0) bad('the old pen line is still on the new problem');
    try { await p.evaluate(ANSWER); } catch (e) { bad('Show answer crashed: ' + e.message.slice(0, 120)); } await wait(350);
    { const F = await p.evaluate(FIN, q); if (F.a.some(x => !x) || F.q.some(x => x)) bad('Show answer does not finish the picture'); }
    const shown = await p.evaluate(READ, q); if (SHOTS) await p.screenshot({ path: `${SHOTS}/${slug}-${q}.png` });
    if (/□/.test(shown.t)) bad('an answer box is empty: ' + shown.t);
    const tr = truths(shown.t); if (!KIT && truths(wasA.t).length && !tr.length && !/rows of/.test(shown.t)) bad('no number sentence: ' + shown.t); const claims = await p.evaluate(q => (AwsajNewNums.problem(q).claims || []).map(c => String(c).replace(/[\s,]/g, '')), q);      // a sentence that is false on purpose (True or False)
    tr.filter(x => !x[1] && !claims.some(c => c.includes(x[0].replace(/\s/g, '')) || x[0].replace(/\s/g, '').includes(c))).forEach(x => bad('not true: ' + x[0]));
    const bare = s => String(s).replace(/<\/?[a-z][^>]*>/gi, '').replace(/[\s/]/g, ''); if (!bare(guide).includes(bare(ans.join('; ')))) bad('the Guide does not have the new answers ' + ans);
    const oldEq = (wasA.t.match(/\d+ [×÷] \d+ = \d+/g) || []).filter(e => !shown.t.includes(e)); oldEq.forEach(e => { if (guide.includes(e)) bad('the Guide still says ' + e); });
    const own = KIT ? await p.evaluate(q => { const x = AwsajNewNums.problem(q); return x.harder == null ? null : [x.harder0, x.harder]; }, q) : null;
    const h0 = KIT ? (own || [0])[0] : hard(wasA.t, was.miss), h1 = KIT ? (own || [0, 1])[1] : hard(shown.t, now.miss), harder = top ? null : h1 > h0 + .001;
    const line = await p.evaluate(q => { const e = AwsajRegen.list.find(m => m.q === q).slide.el.querySelector('.wansv'); return e && e.offsetWidth ? e.textContent.replace(/\s/g, '') : null; }, q); if (line !== null && line !== ans.map(a => String(a).replace(/<[^>]*>/g, '')).join(';').replace(/\s/g, '')) bad('the answer in the warm-up box says ' + line + ', not ' + ans.join('; '));
    const wide = await p.evaluate(q => [...AwsajRegen.list.find(m => m.q === q).slide.el.querySelectorAll('.sbox .mg-a')].filter(e => e.getBoundingClientRect().width > e.closest('.sbox').getBoundingClientRect().width + 2 || parseFloat(getComputedStyle(e).fontSize) < 26).map(e => e.textContent), q); if (wide.length) bad('the answer is too small or too wide for its box: ' + wide);
    if (wasRing && !await p.evaluate(RING, q)) bad('no choice is ringed when the answer shows');
    await p.evaluate(ANSWER); await wait(200);
    // Show me
    await p.evaluate(q => AwsajSteps.open(q), q).catch(() => { }); await wait(500);
    let st = await p.evaluate(STEP); const steps = +((/Step \d+ of (\d+)/.exec(st) || [])[1] || 1); for (let k = 1; k < steps; k++) { await p.keyboard.press('ArrowRight'); await wait(200); st += ' ' + await p.evaluate(STEP); }
    const plain = s => s.replace(/(\d)[,\s](?=\d{3}(?!\d))/g, '$1'), nums = plain(now.t).match(/\d+/g) || [], flat = plain(st), gone = nums.filter(n => !flat.includes(n));
    if (!st || gone.length) bad('Show me does not have the new numbers ' + gone + ': ' + st.slice(0, 200)); if (/undefined|NaN/.test(st)) bad('Show me says undefined'); if (/First problem/.test(st)) bad('Show me reads the buttons'); await p.keyboard.press('Escape'); await wait(200);
    // back
    await p.evaluate(q => { const m = AwsajRegen.list.find(m => m.q === q); m.slide.el.querySelector('.nnb [data-nn="first"]').click(); }, q); await wait(500);
    if (await p.evaluate(HTML, q) !== wasHtml || await p.evaluate(PIC, q) !== wasPic) bad('First problem did not bring the slide back'); const g2 = await p.evaluate(GUIDE); if (g2 !== wasGuide) { let i = 0; while (g2[i] === wasGuide[i]) i++; bad(`First problem did not bring the Guide back: "${wasGuide.slice(Math.max(0, i - 30), i + 50)}" is now "${g2.slice(Math.max(0, i - 30), i + 50)}"`); }
    if (await p.evaluate(() => AwsajPlayer.inkApi.strokes.get(AwsajPlayer.nav.cur()).length) !== ink0[1]) bad('the pen lines did not come back');
    errs.forEach(e => bad('page error ' + e));
    rows.push({ id, harder, was: wasA.t, now: shown.t, h: [h0, h1] }); console.log(`${top ? 'same (no Harder)' : harder ? 'harder' : 'NOT HARDER'} | ${id} | ${wasA.t} -> ${shown.t}`); errs.length = 0; }
    await p.close();
  }
  fails.forEach(f => console.log('  FAIL', f));
  console.log(`${rows.length} problems, ${rows.filter(r => r.harder).length} truly harder, ${fin} with a finished picture, ${fails.length} faults`); await b.close(); process.exit(fails.length || rows.filter(r => r.harder === false).length > rows.length * .12 ? 1 : 0);
})();
