// Check for the Number Fluency teacher templates (lessons/player/nfpages-c.js).
// Serve the repo first: python3 -m http.server 8792 (from the repo root). Then:
//   node lessons/_kit/check_nfpages_c.js [outdir]
// Makes every template (the level map for every set of levels), checks nothing runs past its sheet,
// no em dash, no "Grade" on paper, counts right. With outdir: screenshots and approved-vs-built pictures.
'use strict';
const { chromium } = require('playwright');
const path = require('path');
const BASE = process.env.NFBASE || 'http://localhost:8792/';
const OUT = process.argv[2] || '';
const MOCK = '/mnt/project-files/m-jobs/fast-facts/print/png/';
const PAIRS = { rec40: '33-template-40.png', recfour: '34-template-four-box.png', recchain: '35-template-chain.png', levelmap: '29-level-map.png' };
let fails = 0, checks = 0;
const ok = (c, msg) => { checks++; if (!c) { fails++; console.log('FAIL', msg); } };

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  await p.goto(BASE + 'lessons/_kit/');   // any page on the server: a blank start
  await p.setContent(`<html><body><script src="${BASE}lessons/player/nfpages-c.js"></script></body></html>`);
  await p.waitForFunction(() => window.AwsajNFTemplates);
  const T = await p.evaluate(() => ({ list: window.AwsajNFTemplates.list.map(x => x.id), grades: window.AwsajNFTemplates.GRADES }));
  ok(T.list.join() === 'rec40,recfour,recchain,levelmap', 'list ids ' + T.list);
  const idx = await (await p.request.get(BASE + 'lessons/player/fluency/index.json')).json();
  // a long made-up map (every set of skills in one) must go on to more pages, not be cut
  idx.grades.BIG = { levels: idx.grades.G3.levels, skills: Object.keys(idx.grades).filter(g => g !== 'BIG').flatMap(g => idx.grades[g].skills) };
  const runs = [['rec40'], ['recfour'], ['recchain']].concat(T.grades.map(g => ['levelmap', g]), [['levelmap', 'BIG']]);
  const docs = await p.evaluate(([runs, big]) => runs.map(([id, g]) => window.AwsajNFTemplates.doc(id, { grade: g, index: g === 'BIG' ? big : undefined, fonts: location.origin + '/lessons/player/fonts/' })), [runs, idx]);
  const view = await ctx.newPage();
  await view.goto(BASE + 'lessons/_kit/');   // same origin, so the fonts load
  for (let r = 0; r < runs.length; r++) {
    const [id, g] = runs[r], D = docs[r], tag = id + (g ? ' ' + g : '');
    ok(D && D.html, tag + ' made'); if (!D) continue;
    await view.setContent(D.html, { waitUntil: 'load' });
    await view.evaluate(() => document.fonts.ready);
    const m = await view.evaluate(() => {
      const sheets = [...document.querySelectorAll('.sheet')], over = [];
      sheets.forEach((s, si) => { const sb = s.getBoundingClientRect().bottom + .5, sr = s.getBoundingClientRect().right + .5;
        s.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.height && (r.bottom > sb || r.right > sr)) over.push(si + ':' + e.className + ':' + Math.round(r.bottom - sb)); });
        // the body's own content must not be cut by the sheet's flex
        const bd = s.querySelector('.body'); if (bd && bd.scrollHeight > bd.clientHeight + 1) over.push(si + ':body scroll ' + (bd.scrollHeight - bd.clientHeight));
        const ft = s.querySelector('.foot'); [...bd.children].forEach(c => { if (c.getBoundingClientRect().bottom > ft.getBoundingClientRect().top + .5) over.push(si + ':under foot ' + c.className); }); });
      const txt = document.body.innerText;
      const q = s => document.querySelectorAll(s).length;
      return { over, pages: sheets.length, txt, n: q('.sheet .c.a'), ck: q('.sheet .ck'), sec: q('.sec'), card: q('.card'), work: q('.work'), sb: q('.sb'), chain: q('.chain'),
        rows: q('.lmr'), ex: q('.lmr.ex'), circ: q('.lmr .lv i:not(.no)'), fields: q('.flds'), score: q('.bx'), lines: [...document.querySelectorAll('.lmr .nm')].map(e => e.textContent) };
    });
    ok(!m.over.length, tag + ' past the sheet: ' + m.over.slice(0, 5).join(' | '));
    ok(m.pages === D.pages, tag + ' pages ' + m.pages + ' vs ' + D.pages);
    ok(!/[\u2014]/.test(m.txt), tag + ' em dash');
    ok(!/grade/i.test(m.txt), tag + ' says Grade');
    ok(!/\b(PK|G[1-5]|BIG)\b/.test(m.txt), tag + ' shows a grade id');
    if (id !== 'levelmap') { ok(m.fields === 1 && m.score === 1, tag + ' skill/level lines and score box'); ok(/Skill:/.test(m.txt) && /Level:/.test(m.txt), tag + ' Skill and Level'); }
    if (id === 'rec40') { ok(m.n === 40, 'rec40 boxes ' + m.n); ok(m.ck === 40, 'rec40 tick circles ' + m.ck); ok(m.sec === 4, 'rec40 blocks ' + m.sec); ok((m.txt.match(/\/ 10/g) || []).length === 4, 'rec40 block scores'); ok(/\/ 40/.test(m.txt), 'rec40 score 40'); }
    if (id === 'recfour') { ok(m.card === 8 && m.work === 8, 'recfour boxes ' + m.card); ok(m.ck === 8, 'recfour circles ' + m.ck); ok(m.sec === 2, 'recfour rounds'); ok(/\/ 8/.test(m.txt), 'recfour score 8'); }
    if (id === 'recchain') { ok(m.chain === 3, 'chains ' + m.chain); ok(m.sb === 30, 'chain step boxes ' + m.sb); ok(m.ck === 30, 'chain circles ' + m.ck); }
    if (id === 'levelmap') {
      const G = idx.grades[g], want = G.skills.reduce((a, k) => a + k[3].length, 0), nl = Math.max(...G.levels.map(l => l[0]));
      ok(m.rows === G.skills.length, tag + ' rows ' + m.rows + ' vs ' + G.skills.length);
      ok(m.ex === G.skills.filter(k => !k[3].length).length, tag + ' extra rows');
      ok(m.circ === want, tag + ' level circles ' + m.circ + ' vs ' + want);
      ok(m.txt.includes('Levels 1 to ' + nl), tag + ' Levels 1 to ' + nl);
      ok(/What each level practices/.test(m.txt), tag + ' level list');
      if (g === 'BIG') ok(m.pages > 1, 'long map goes on to more pages: ' + m.pages);
    }
    if (OUT) {
      const name = id + (g ? '-' + g : '');
      const els = await view.$$('.sheet');
      for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(OUT, `${name}${els.length > 1 ? '-p' + (i + 1) : ''}.png`) });
      if (!g || g === 'G3') {   // side by side: approved mockup left, built right
        const sbs = await ctx.newPage();
        await sbs.setViewportSize({ width: 1640, height: 1240 });
        const img = 'data:image/png;base64,' + require('fs').readFileSync(MOCK + PAIRS[id]).toString('base64');
        const built = 'data:image/png;base64,' + require('fs').readFileSync(path.join(OUT, `${name}${els.length > 1 ? '-p1' : ''}.png`)).toString('base64');
        await sbs.setContent(`<body style="margin:0;background:#E9E6DF;font:700 22px sans-serif;display:flex;gap:20px;padding:16px"><div><div style="padding:6px 0">Approved mockup</div><img src="${img}" style="width:790px;border:1px solid #999"></div><div><div style="padding:6px 0">Built${g ? ' (levelmap, ' + g + ' data, page 1)' : ''}</div><img src="${built}" style="width:790px;border:1px solid #999"></div></body>`);
        await sbs.screenshot({ path: path.join(OUT, `side-by-side-${id}.png`), fullPage: true }); await sbs.close();
      }
    }
    console.log(tag, 'pages', m.pages, id === 'levelmap' ? 'rows ' + m.rows + ' circles ' + m.circ : '');
  }
  // the loader: open() writes into a given window, unknown ids give null
  ok(await p.evaluate(() => window.AwsajNFTemplates.doc('nope') === null), 'unknown id is null');
  await b.close();
  console.log(`${checks} checks, ${fails} failures`);
  process.exit(fails ? 1 : 0);
})();
