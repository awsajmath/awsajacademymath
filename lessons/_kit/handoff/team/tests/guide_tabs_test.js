// Guide = Teach | Additional supports (Tim, 28 Nov): each problem's guide card is Teach (Point, Say, Do, Watch for, For the
// class, best tools on top) with a coloured "Additional supports:" strip of chips; the supports (✋ No-pencil way, ELL,
// SPED / Tier 2, Visual / concrete with its tools, If stuck) are in the A+ deck tab "Additional supports" (it follows the
// problem in focus, count badge) or, in classic, a folded section under the card (open / closed remembered). Print still
// prints every section.
//   node lessons/_kit/handoff/team/tests/guide_tabs_test.js [PORT] [--shots DIR] [slug ...]
// Serves the repo root itself when no PORT is given.
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const argv = process.argv.slice(2), si = argv.indexOf('--shots');
const SHOTS = si >= 0 ? argv.splice(si, 2)[1] : path.join(ROOT, 'lessons/_kit/handoff/team/qa/guide_tabs');
const PORT = /^\d+$/.test(argv[0] || '') ? +argv.shift() : 0;
const SLUGS = argv.length ? argv : ['pk-1-more', 'k-part-whole-model', 'g1-add-across-a-10', 'g2-add-1s-across-a-10', 'g3-fractions-on-a-number-line',
  'g4-3d-shapes', 'g5-multiply-fractions-by-fractions', 'g5-1-step-function-machines'];
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.pdf': 'application/pdf', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const SUPPORT_H = /^(ell|tier 2|sped|if stuck|no.?pencil|no writing)/i;

// in the page: the original note of the slide (or of box `pick`), as sections { h, where, snip }
const SECTIONS = `(i, pick) => {
  const raw = (window.LESSON.guideSlides || [])[i] || '', box = document.createElement('div'); box.innerHTML = raw;
  let host = box; const qs = box.querySelectorAll('.gq'); if (qs.length && pick != null) host = qs[pick] || box;
  const al = s => (s || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  const out = []; let cur = null;
  [...host.children].forEach(n => {
    if (n.tagName === 'H4') { cur = { h: n.textContent.trim(), t: '' }; out.push(cur); return; }
    if (n.matches('.gsupport')) { cur = null; let c = null;
      [...n.children].forEach(m => { if (m.tagName === 'H5') { c = { h: 'card: ' + m.textContent.trim(), t: '' }; out.push(c); } else if (c && !m.matches('.gstool, .gtools')) c.t += ' ' + m.textContent; }); return; }
    if (n.matches('.gnopencil')) { out.push({ h: 'No-pencil way', t: n.textContent }); cur = null; return; }
    if (cur && !n.matches('.gtools, .gbest, .gqh')) cur.t += ' ' + n.textContent;
  });
  return out.map(s => ({ h: s.h, snip: al(s.t.split(/Response:/i)[0]).replace(/^1(?=[a-z])/, '').slice(0, 24) })).filter(s => s.snip.length >= 4);
}`;

async function serve() {
  if (PORT) return { base: `http://localhost:${PORT}`, close: () => { } };
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
    fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  await new Promise(res => srv.listen(0, res));
  return { base: `http://localhost:${srv.address().port}`, close: () => srv.close() };
}
async function open(b, base, slug, ap, vp, theme) {
  const ctx = await b.newContext({ viewport: vp });
  await ctx.addInitScript(([ap, theme]) => { try { localStorage.setItem('awsajPlayer:layout', ap ? 'aplus' : 'classic');
    if (theme) localStorage.setItem('awsajPlayer:aplus:theme', JSON.stringify(theme)); } catch (e) { } }, [ap, theme]);
  const pg = await ctx.newPage(); pg.errs = [];
  pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  await pg.goto(`${base}/lessons/${slug}/index.html#slide=1`); await pg.waitForTimeout(1200);
  if (ap) await pg.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 8000 }).catch(() => { });
  await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
  // the guide shows SAY, ASK, LOOK FOR first and folds the rest under More help (guide3.js): open it to check the whole note
  await pg.waitForFunction(() => window.AwsajGuide3, null, { timeout: 5000 }).catch(() => { });
  await pg.evaluate(() => { if (window.AwsajGuide3) window.AwsajGuide3.more(true); });
  await pg.waitForTimeout(300);
  return { ctx, pg };
}
const goto = async (pg, i, pick) => { await pg.evaluate(([i, p]) => window.AwsajPlayer.nav.go(i, p), [i, pick == null ? -1 : pick]); await pg.waitForTimeout(450); };
const opened = pg => pg.evaluate(() => document.querySelectorAll('.panel, .ap-tool, #manip > *').length);

// the focused problem's Teach text and Support text (alnum), and the strip / badge
const AREAS = `(ap) => {
  const al = s => (s || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  const th = document.querySelector('#guideBody .gthis'); if (!th) return null;
  const host = th.querySelector('.gq.gpick') || (th.querySelectorAll('.gq').length > 1 ? null : (th.querySelector('.gq') || th));
  if (!host) return null;
  const c = host.cloneNode(true); c.querySelectorAll('.gsplit, .tws-ic').forEach(x => x.remove());   // step numbers would split a step list's text
  const sec = host.querySelector('.gsplit');
  const sup = ap ? (document.querySelector('#apSupport .ap-sups') || {}).textContent || '' : sec ? sec.textContent : '';
  const tab = document.querySelector('.ap-tab[data-id="support"]'), bd = tab && tab.querySelector('.tbadge');
  return { teach: al(c.textContent), sup: al(sup), chips: [...host.querySelectorAll('.gss-c')].map(b => b.dataset.si),
    strip: !!host.querySelector('.gsupstrip'), badge: bd && !bd.hidden ? +bd.textContent : 0, label: (document.querySelector('#apSupport .ap-pp') || {}).textContent || '',
    pick: host.matches('.gq') ? [...th.querySelectorAll('.gq')].indexOf(host) : -1,
    gsplitOpen: !!(sec && sec.open), gsplitShown: !!(sec && getComputedStyle(sec).display !== 'none'),
    order: [...host.querySelectorAll('.gteach > *')].map(e => e.className.split(' ')[0] + (e.querySelector('.tws-say') ? ':say' : e.querySelector('.tws-do') ? ':do' : e.querySelector('.tws-wic') ? ':watch' : '')) };
}`;

async function lesson(b, base, slug, ap, vp, shot) {
  const tag = `${slug} ${ap ? 'A+' : 'classic'} ${vp.width}`;
  const { ctx, pg } = await open(b, base, slug, ap, vp, shot && shot.theme);
  try {
    const n = await pg.evaluate(() => (window.LESSON.guideSlides || []).length);
    // a slide whose note (one problem or box 1) has a support section
    const cand = await pg.evaluate(() => (window.LESSON.guideSlides || []).map((h, i) => [i, h || '']).filter(([i, h]) => /<h4>/.test(h) && /<h4>\s*(ELL|Tier 2|SPED)/i.test(h)).map(([i, h]) => [i, /class="gq"/.test(h)]));
    ok(cand.length > 0, `${tag}: a slide with ELL / Tier 2 notes (${n} slides)`);
    if (!cand.length) return;
    const one = cand.find(c => !c[1]) || cand[0], multi = cand.find(c => c[1]);
    await goto(pg, one[0], one[1] ? 0 : null);
    // Teach is the default
    if (ap) ok(await pg.evaluate(() => window.AwsajAplus.state().active === 'guide'), `${tag}: the Guide (Teach) tab is the default`);
    let A = await pg.evaluate(`(${AREAS})(${ap})`);
    ok(A && A.strip, `${tag}: the "Additional supports:" strip is on the card`);
    if (!A) return;
    if (!ap) ok(!A.gsplitOpen, `${tag}: classic: the supports section is folded at first`);
    if (ap) ok(!A.gsplitShown, `${tag}: A+: the supports are not in the Guide tab`);
    // Teach order: Point, Say, Do, Watch for, For the class
    const ord = A.order.filter(x => /tws-pt|:say|:do|:watch|tws-stu/.test(x)).map(x => x.includes('tws-pt') ? 'pt' : x.includes('tws-stu') ? 'stu' : x.split(':')[1]);
    const rank = { pt: 0, say: 1, do: 2, watch: 3, stu: 4 }, sorted = ord.every((x, k) => k === 0 || rank[ord[k - 1]] <= rank[x]);
    ok(sorted, `${tag}: Teach order Point, Say, Do, Watch for, For the class (${ord.join(',')})`);
    // A+: the support tab shows this problem's supports
    if (ap) { await pg.evaluate(() => window.AwsajAplus.activate('support')); await pg.waitForTimeout(350); A = await pg.evaluate(`(${AREAS})(true)`); }
    else { await pg.locator('#guideBody .gsplit > summary').first().click(); await pg.waitForTimeout(200); A = await pg.evaluate(`(${AREAS})(false)`); }
    // every heading of the original note: in exactly one of Teach / Support, and in the right one
    const secs = await pg.evaluate(`(${SECTIONS})(${one[0]}, ${A.pick >= 0 ? A.pick : 'null'})`);
    ok(secs.length >= 4, `${tag}: the note has sections (${secs.length})`);
    secs.forEach(s => {
      const inT = A.teach.includes(s.snip), inS = A.sup.includes(s.snip), want = SUPPORT_H.test(s.h) || /^card:/.test(s.h) ? 'S' : 'T';
      ok(inT !== inS, `${tag}: "${s.h}" is in exactly one place (teach ${inT}, support ${inS}) [${s.snip}]`);
      ok((want === 'S' ? inS : inT), `${tag}: "${s.h}" is in ${want === 'S' ? 'Additional supports' : 'Teach'}`);
    });
    ok(A.chips.length >= 1, `${tag}: chips on the strip (${A.chips})`);
    if (ap) ok(A.badge === A.chips.length, `${tag}: the tab's count badge = the chips (${A.badge} vs ${A.chips.length})`);
    if (shot && ap) await pg.screenshot({ path: path.join(SHOTS, `aplus_${shot.theme}_${vp.width}_supports.png`) });
    if (shot && !ap) await pg.screenshot({ path: path.join(SHOTS, `classic_light_${vp.width}_supports_open.png`) });
    // a support tool opens from Additional supports
    const stsel = ap ? '#apSupport .gstool .gbb:not(.planned)' : '#guideBody .gsplit .gstool .gbb:not(.planned)';
    if (await pg.locator(stsel).count()) { const b0 = await opened(pg); await pg.locator(stsel).first().click(); await pg.waitForTimeout(500);
      ok(await opened(pg) > b0, `${tag}: a support-card tool opens from Additional supports`);
      await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove())); }
    // remembered across slides
    const other = cand.find(c => c[0] !== one[0] && !c[1]) || cand.find(c => c[0] !== one[0]);
    if (other) { await goto(pg, other[0], other[1] ? 0 : null); const B = await pg.evaluate(`(${AREAS})(${ap})`);
      if (ap) ok(await pg.evaluate(() => window.AwsajAplus.state().active === 'support'), `${tag}: the Additional supports tab stays chosen on the next slide`);
      else ok(B && B.gsplitOpen, `${tag}: the open supports section is remembered on the next slide`);
      if (ap && B) ok(B.badge === B.chips.length && B.sup.length > 0, `${tag}: the supports follow the slide (${B.badge})`);
      await goto(pg, one[0], one[1] ? 0 : null); }
    // back to Teach; best tools open from the guide's top row
    if (ap) { await pg.evaluate(() => window.AwsajAplus.activate('guide')); await pg.waitForTimeout(250); }
    else { const op = pg.locator('#guideBody .gsplit[open] > summary'); if (await op.count()) { await op.first().click(); await pg.waitForTimeout(150); } }
    if (shot) { await pg.evaluate(() => { const s = document.querySelector('#guideBody .gthis .gsupstrip'); if (s) s.scrollIntoView({ block: 'end' }); }); await pg.waitForTimeout(200);
      await pg.screenshot({ path: path.join(SHOTS, `${ap ? 'aplus_' + shot.theme : 'classic_light'}_${vp.width}_teach.png`) }); }
    const bsel = '.gbest-top .gbb:not(.planned)';
    if (await pg.locator(bsel).count()) { const b0 = await opened(pg); await pg.locator(bsel).first().click(); await pg.waitForTimeout(500);
      ok(await opened(pg) > b0, `${tag}: a best tool opens from the Teach card's top row`);
      await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove())); }
    // a chip opens Additional supports at that item
    const chip = A.chips.find(c => c === 'ell') || A.chips[0];
    await pg.locator(`#guideBody .gss-c[data-si="${chip}"]`).first().click(); await pg.waitForTimeout(500);
    const C = await pg.evaluate(([ap, chip]) => {
      const root = ap ? document.querySelector('#apSupport .doc') : document.querySelector('#guideBody .gsplit[open]');
      const t = root && window.AwsajNav.supportTarget(root, chip), r = t && t.getBoundingClientRect();
      return { open: ap ? window.AwsajAplus.state().active === 'support' : !!root, seen: !!r && r.top >= 0 && r.top < innerHeight };
    }, [ap, chip]);
    ok(C.open && C.seen, `${tag}: the "${chip}" chip opens Additional supports at it (${JSON.stringify(C)})`);
    if (!ap) await pg.evaluate(() => document.querySelectorAll('#guideBody .gsplit[open]').forEach(d => { d.open = false; }));
    if (ap) await pg.evaluate(() => window.AwsajAplus.activate('guide'));
    // A+: Additional supports follow the problem in focus (box 1 -> box 2)
    if (ap && multi) {
      await goto(pg, multi[0], 0); await pg.evaluate(() => window.AwsajAplus.activate('support')); await pg.waitForTimeout(350);
      const m0 = await pg.evaluate(`(${AREAS})(true)`);
      await goto(pg, multi[0], 1); await pg.waitForTimeout(250);
      const m1 = await pg.evaluate(`(${AREAS})(true)`);
      ok(m0 && m1 && m0.label !== m1.label && m0.pick === 0 && m1.pick === 1, `${tag}: Additional supports follow the focused box (${m0 && m0.label} -> ${m1 && m1.label})`);
      if (m1 && m1.chips.length) ok(m1.badge === m1.chips.length, `${tag}: badge for box 2 (${m1.badge})`);
      if (shot && vp.width === 1366) { await goto(pg, multi[0], 0); await pg.evaluate(() => window.AwsajAplus.activate('guide')); await pg.waitForTimeout(300);
        await pg.screenshot({ path: path.join(SHOTS, `aplus_${shot.theme}_${vp.width}_warmup_teach.png`) }); }
      await pg.evaluate(() => window.AwsajAplus.activate('guide'));
    }
    // print: every section of the note, in full
    const doc = await pg.evaluate(() => window.AwsajNav.teacherDoc('lesson', 'cards'));
    const pal = doc.replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;|&#\d+;/g, ' ').toLowerCase().replace(/[^a-z0-9]/g, '');
    const missing = secs.filter(s => !pal.includes(s.snip)).map(s => s.h);
    ok(!missing.length, `${tag}: print has every section (missing ${missing})`);
    ok(!/gsupstrip|gsplit|gss-c/.test(doc), `${tag}: print is not grouped (no strip / section)`);
    ok(!pg.errs.length, `${tag}: no console errors ${pg.errs.slice(0, 2)}`);
  } catch (e) { ok(false, `${tag}: crashed ${String(e.message).split('\n')[0]}`); }
  finally { await ctx.close(); }
}

(async () => {
  fs.mkdirSync(SHOTS, { recursive: true });
  const S = await serve(), b = await chromium.launch();
  for (const slug of SLUGS) {
    const shot = slug === 'g3-fractions-on-a-number-line';
    for (const w of [1160, 1366, 1920]) await lesson(b, S.base, slug, true, { width: w, height: w === 1920 ? 1080 : 768 }, shot && w === 1366 ? { theme: 'light' } : null);
    await lesson(b, S.base, slug, false, { width: 1366, height: 768 }, shot ? { theme: 'light' } : null);
    if (shot) await lesson(b, S.base, slug, true, { width: 1366, height: 768 }, { theme: 'dark' });
    console.log(`${slug}: done (${passes} pass, ${fails} fail so far)`);
  }
  await b.close(); S.close();
  console.log(`guide_tabs: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
