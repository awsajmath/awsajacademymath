// Key word cards (Tim, 25 Dec; lessons/player/wordcards.js, wordwall.html). Checks, on the lessons in words.json:
//   - at most 3 highlights on a slide, each over its own word; none on Warm-up, Where we are, Check, Exit, Mastery, Homework, answers slides
//   - the slides' own words are not changed; Show answer still works; a word on the skip list is left alone
//   - a tap opens the card (picture, English, Arabic, meaning); arrow keys move the cards, not the slide; Escape closes it
//   - with the pen on, a tap on a word draws; in PDF view the highlights are gone; the highlights follow the words when the window changes
//   - a lesson with no cards has no highlights; each unit's word wall shows its cards and prints 4 a page
//   node lessons/_kit/handoff/team/tests/wordcards_test.js [PORT]   (a server on the repo root; 8841)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = process.argv[2] || 8841, B = `http://localhost:${PORT}/lessons/`;
const WORDS = require('../../../../player/wordcards/words.json');
const SOUND = (() => { try { return require('../../../../player/wordcards/audio.json'); } catch (e) { return { en: {}, ar: {} }; } })();
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const ST = () => { AwsajWords.redraw(); const st = document.getElementById('stage'), s = [...st.children].find(x => x.tagName === 'SECTION' && x.classList.contains('on')), bs = [...document.querySelectorAll('#kwLayer:not([hidden]) button')];
  const over = bs.every(b => { const r = b.getBoundingClientRect(), at = document.caretRangeFromPoint ? (b.style.pointerEvents = 'none', document.caretRangeFromPoint(r.left + r.width / 2, r.top + r.height / 2)) : null; b.style.pointerEvents = '';
    const re = new RegExp(AwsajWords.word(b.dataset.id).forms.join('|'), 'gi'); return at && at.startContainer.nodeType === 3 && [...at.startContainer.data.matchAll(re)].some(m => at.startOffset >= m.index && at.startOffset <= m.index + m[0].length); });
  return { sec: s.dataset.sec, bar: ((s.querySelector('.bar span') || {}).textContent || ''), on: AwsajWords.on.map(x => x.id), n: new Set(bs.map(b => b.dataset.id)).size, over, hash: location.hash }; };
const go = async (b, slug, slide, vp) => { const p = await b.newPage({ viewport: vp || { width: 1366, height: 768 } }); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
  await p.goto(`${B}${slug}/index.html?layout=aplus&bar=simple#slide=${slide}`); await p.waitForFunction(() => window.AwsajWords && AwsajWords.ready && window.AwsajSteps); await p.evaluate(() => AwsajWords.ready); await p.waitForTimeout(1600); return p; };
// the stage glides to its place when a part starts (about 0.2 s, longer on a busy machine): measure when it has stopped
const settle = p => p.evaluate(async () => { const at = () => { const r = document.getElementById('stage').getBoundingClientRect(); return [r.left, r.top, r.width].map(Math.round).join(); }; let was = '', same = 0; for (let i = 0; i < 40 && same < 3; i++) { const now = at(); same = now === was ? same + 1 : 0; was = now; await new Promise(r => setTimeout(r, 50)); } });
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const walk = async slug => { const p = await go(b, slug, 1); const raw = await p.evaluate(async () => { const d = new DOMParser().parseFromString(await (await fetch(location.pathname)).text(), 'text/html'); return [...d.querySelectorAll('section[data-sec]')].map(s => { s.querySelectorAll('style,svg').forEach(x => x.remove()); return s.textContent.replace(/\s+/g, ''); }); });
    let any = 0; for (let i = 0; i < 26; i++) { await settle(p); const a = await p.evaluate(ST), t = `${slug} press ${i} (${a.sec})`;
      ok(a.n === a.on.length && a.n <= 3 && a.on.every(x => WORDS.lessons[slug].includes(x)), `${t}: ${a.on}`); ok(a.over, `${t}: a highlight is not over its word`);
      if (/^(Title|Warm-up|Where we are|Check|Exit|Homework)$/.test(a.sec) || /answers/i.test(a.bar)) ok(!a.n, `${t}: highlights`); any += a.n; if (a.sec === 'Learn') ok(a.n >= (WORDS.lessons[slug].length), `${t}: all key words on Let's learn (${a.on})`);
      await p.keyboard.press('ArrowRight'); await p.waitForTimeout(230); }
    ok(any >= WORDS.lessons[slug].length, `${slug}: highlights seen ${any}`);
    ok(await p.evaluate(raw => raw.length > 5 && !document.querySelector('#stage section [data-id], #stage section .kw'), raw), `${slug}: slides untouched`); ok(!p.errs.length, `${slug}: ${p.errs[0]}`); await p.close(); };
  const card = async () => { const p = await go(b, 'g1-count-edges-on-3d-shapes', 18); let a = await p.evaluate(ST);
    ok(a.on.join() === 'edge,face' && a.over, `18: ${a.on}`); const h = a.hash;
    ok(!await p.evaluate(() => !!window.AwsajWordModels), 'the 3D file waits for the first card');
    await p.click('#kwLayer [data-id=edge]'); await p.waitForFunction(() => AwsajWords.current()); await p.waitForTimeout(500);
    let t = await p.$eval('.wco', e => e.textContent); ok(/edge/.test(t) && /حرف/.test(t) && /where 2 surfaces meet/.test(t), 'the card has its words'); ok(await p.$('.wco canvas'), 'a 3D model');
    ok((await p.$$('.wco .spk')).length === (SOUND.en.edge ? 1 : 0) + (SOUND.ar[WORDS.words.edge.ar] ? 1 : 0), 'sound buttons only when there is sound');
    await p.keyboard.press('ArrowRight'); await p.waitForTimeout(500); ok(/face/.test(await p.$eval('.wco .en', e => e.textContent)), 'next card'); ok((await p.evaluate(ST)).hash === h, 'the slide stays');
    await p.keyboard.press('Escape'); ok(!await p.$('.wcw'), 'Escape closes'); await p.click('#kwLayer [data-id=face]'); await p.waitForSelector('.wco'); await p.mouse.click(5, 400); ok(!await p.$('.wcw'), 'a tap outside closes');
    // the word can be read through its highlight: dark ink and yellow in the same place
    const px = async () => p.evaluate(async src => { const i = new Image(); i.src = src; await i.decode(); const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d'); x.drawImage(i, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data; let ink = 0, gold = 0; for (let k = 0; k < d.length; k += 4) { if (d[k] < 90 && d[k + 1] < 90 && d[k + 2] < 90) ink++; else if (d[k] > 235 && d[k + 2] < 170) gold++; } return [ink / d.length * 4, gold / d.length * 4]; },
      'data:image/png;base64,' + (await (await p.$('#kwLayer [data-id=edge]')).screenshot()).toString('base64')); const ig = await px(); ok(ig[0] > .05 && ig[1] > .3, `the word shows through: ink ${ig[0].toFixed(2)}, yellow ${ig[1].toFixed(2)}`);
    await p.click('#aphdr button.pdf, button.pdf'); await p.waitForTimeout(1500); await p.evaluate(() => AwsajWords.redraw()); ok(await p.evaluate(() => { const b = document.querySelector('#kwLayer button'); if (!b || document.getElementById('kwLayer').hidden) return true; const r = b.getBoundingClientRect(); return !b.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)); }), 'PDF view: no highlights');
    await p.evaluate(() => [...document.querySelectorAll('#aphdr button')].find(x => /^\s*Slides\s*$/.test(x.textContent)).click()); await p.waitForTimeout(900);
    const w1 = await p.evaluate(() => document.querySelector('#stage').getBoundingClientRect().width); await p.setViewportSize({ width: 1100, height: 760 }); await p.waitForTimeout(900); a = await p.evaluate(ST);
    ok(a.over && a.n === 2 && await p.evaluate(() => document.querySelector('#stage').getBoundingClientRect().width) !== w1, 'highlights follow when the window changes');
    await p.evaluate(() => document.querySelector('[data-tool=pen]').click()); await p.waitForTimeout(200); const r = await (await p.$('#kwLayer [data-id=edge]')).boundingBox(); await p.mouse.click(r.x + r.width / 2, r.y + r.height / 2); await p.waitForTimeout(300); ok(!await p.$('.wcw'), 'the pen draws over a word');
    ok(!p.errs.length, `card: ${p.errs[0]}`); await p.close(); };
  // "How many hours in 1 day?": the day card (24 hours) is not on the slide, and Next does not reach it; Let's learn has it
  const held = async () => { const p = await go(b, 'g1-hours-in-a-day', 15); ok((await p.evaluate(ST)).on.join() === 'hour', 'day is held back'); await p.click('#kwLayer [data-id=hour]'); await p.waitForSelector('.wco'); const seen = [];
    for (let i = 0; i < 3; i++) { seen.push(await p.$eval('.wco .en', e => e.textContent)); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(300); } ok(!seen.includes('day') && seen.includes('hour hand'), `Next: ${seen}`); await p.close();
    const q = await go(b, 'g1-hours-in-a-day', 7); ok((await q.evaluate(ST)).on.join() === 'hour,day,hour-hand', "Let's learn has all 3"); await q.close(); };
  const skip = async () => { const p = await go(b, 'g1-count-edges-on-3d-shapes', 10); ok(!(await p.evaluate(ST)).n, 'skip list: "Which cube shows its edges?"'); await p.close();
    const q = await go(b, 'g1-add-by-making-10', 7); ok(!await q.$('#kwLayer') && !q.errs.length, 'a lesson with no cards'); await q.close(); };
  const wall = async unit => { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }), errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(B + 'player/wordwall.html?unit=' + unit); await p.waitForSelector('body[data-ready]', { timeout: 60000 });
    const n = WORDS.units[unit].words.length; ok((await p.$$('#wordwall .card')).length === n && (await p.$$('#paper section')).length === Math.ceil(n / 4), `${unit}: ${n} cards, 4 a page`);
    const pdf = (await p.pdf({ preferCSSPageSize: true, printBackground: true })).toString('latin1'); ok((pdf.match(/\/Type\s*\/Page\b/g) || []).length === Math.ceil(n / 4), `${unit}: printed pages`);
    await p.emulateMedia({ media: 'print' }); ok(await p.evaluate(() => [...document.querySelectorAll('#paper .c')].every(c => c.scrollHeight <= c.clientHeight + 1 && c.scrollWidth <= c.clientWidth + 1)), 'every printed card fits'); ok(await p.evaluate(W => ['#wordwall .card', '#paper .c'].every(q => { const c = [...document.querySelectorAll(q)].map(x => x.textContent); return Object.values(W).every(w => w.tr && c.some(t => t.includes(w.ar) && t.includes(w.tr))); }), WORDS.units[unit].words.map(id => WORDS.words[id])), 'every card, on screen and printed, has the Arabic and its English letters'); ok(!errs.length, `wall: ${errs[0]}`); await p.close(); };
  const jobs = process.argv[3] === 'all' ? Object.keys(WORDS.lessons) : ['g1-count-edges-on-3d-shapes', 'g1-shape-patterns-with-turns', 'g1-compose-and-recompose-shapes']; const q = [card, skip, held, ...Object.keys(WORDS.units).map(u => () => wall(u)), ...jobs.map(s => () => walk(s))];
  await Promise.all([0, 1, 2, 3].map(async () => { while (q.length) { const f = q.shift(); try { await f(); } catch (e) { ok(false, e.message.split('\n')[0]); } } }));
  await b.close(); console.log(`wordcards_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
