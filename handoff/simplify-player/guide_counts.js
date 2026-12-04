// Guide SAY / ASK / LOOK FOR coverage (lessons/player/guide3.js): walks every lesson that uses the player, every slide
// with a guide note (each problem on a slide with several), and counts the ones lacking each line.
//   python3 -m http.server <PORT>   (repo root)
//   node handoff/simplify-player/guide_counts.js <PORT> [classic|aplus|both] [--out FILE] [--limit N] [--workers N] [--aplus-match REGEX] [slug ...]
// Writes the table to handoff/simplify-player/guide_counts.md (or --out) and prints it.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(n); return i >= 0 ? argv.splice(i, 2)[1] : d; };
const OUT = opt('--out', path.join(__dirname, 'guide_counts.md')), LIMIT = +opt('--limit', 0);
const WORKERS = +opt('--workers', 4), AMATCH = opt('--aplus-match', '');   // e.g. --aplus-match '^(pk|g3)-': A+ on those lessons only
const PORT = +argv.shift(), LAY = /^(classic|aplus|both)$/.test(argv[0] || '') ? argv.shift() : 'both';
let slugs = argv.length ? argv : fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => {
  const f = path.join(ROOT, 'lessons', d, 'index.html'); return fs.existsSync(f) && /player\/player\.js/.test(fs.readFileSync(f, 'utf8')); }).sort();
if (LIMIT) slugs = slugs.slice(0, LIMIT);
const ALL = slugs;

// in the page: every slide, every problem: the three lines and where ASK / ✓ came from
const WALK = async () => {
  const A = window.AwsajPlayer, G = window.AwsajGuide3, tick = () => new Promise(r => setTimeout(r, 0));
  const out = [];
  for (let i = 0; i < A.slides.length; i++) {
    A.nav.go(i); await tick(); await tick();
    const th = document.querySelector('#guideBody .gthis'); if (!th || !G.lines()) { out.push({ i, none: true }); continue; }
    const n = th.querySelectorAll('.gq').length;
    const ks = n > 1 && A.probs().length === n ? [...Array(n).keys()] : [-1];
    for (const k of ks) {
      if (k >= 0) { A.setPick(k); await tick(); await tick(); }
      const L = G.lines() || {}, M = G.lines(true) || {};
      out.push({ i, k, empty: !(L.say || L.ask || L.ok || L.no), say: !!L.say, ask: !!L.ask, askData: L.askFrom === 'note' || L.askFrom === 'slide' || L.askFrom === 'hand', askFrom: L.askFrom, ok: !!L.ok, okFrom: L.okFrom, no: !!L.no, hand: !!L.hand,
        mSay: !!M.say, mAsk: !!M.ask, mAskData: M.askFrom === 'note' || M.askFrom === 'slide', mOk: !!M.ok, mNo: !!M.no });
    }
  }
  return out;
};

async function run(b, lay) {
  const rows = [], errs = []; let next = 0;
  const slugs = lay === 'aplus' && AMATCH ? ALL.filter(s => new RegExp(AMATCH).test(s)) : ALL;
  async function worker() {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
    await ctx.route(/\.(pdf|png|jpe?g|woff2?)$/, r => r.abort());
    while (next < slugs.length) {
      const slug = slugs[next++], pg = await ctx.newPage();
      try {
        await pg.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}`, { waitUntil: 'load', timeout: 30000 });
        await pg.waitForFunction(() => window.AwsajGuide3 && window.AwsajGuide3.handReady() && window.AwsajPlayer && window.AwsajPlayer.nav && (!window.AwsajPlayer.aplus || (window.AwsajAplus && window.AwsajAplus.ready)), null, { timeout: 15000 });
        await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
        const r = await pg.evaluate(WALK);
        r.forEach(x => { x.slug = slug; rows.push(x); });
      } catch (e) { errs.push(slug + ': ' + String(e).split('\n')[0]); }
      await pg.close();
      if (next % 50 === 0) process.stderr.write(`${lay} ${next}/${slugs.length}\n`);
    }
    await ctx.close();
  }
  await Promise.all([...Array(WORKERS)].map(worker));
  return { rows, errs };
}
const pct = (a, b) => b ? (100 * a / b).toFixed(1) + '%' : '-';
function table(rows, label) {
  const units = rows.filter(r => !r.none), slides = new Set(units.map(r => r.slug + ':' + r.i));
  const grp = [['All', () => true], ['PK4 (pk-)', r => /^pk-/.test(r.slug)], ['K (k-)', r => /^k-/.test(r.slug)], ['G1', r => /^g1-/.test(r.slug)], ['G2', r => /^g2-/.test(r.slug)],
    ['G3', r => /^g3-/.test(r.slug)], ['G4', r => /^g4-/.test(r.slug)], ['G5', r => /^g5-/.test(r.slug)]];
  let t = `### ${label}\n\nA unit is one slide with a guide note, or one problem on a slide with several problems (each one is picked in turn). ` +
    `${new Set(rows.map(r => r.slug)).size} lessons, ${slides.size} slides with a guide note, ${units.length} units; ${rows.filter(r => r.none).length} slides have no "This problem" note or are the title slide, and show the guide as before; ${units.filter(r => r.empty).length} units have a note but none of the three lines (no card, the guide shows as before).\n\n` +
    'Each cell: units lacking the line as shown (lessons/guide3 entry first, the made line when it is missing) / units lacking it with the made lines only (no guide3 file).\n\n' +
    '| Group | Units | With a guide3 entry | No SAY | No ASK (before the fallback) | No ASK at all | No LOOK FOR ✓ (right answer) | No LOOK FOR ✗ (mistake) |\n|---|---:|---:|---:|---:|---:|---:|---:|\n';
  grp.forEach(([g, f]) => { const u = units.filter(f); if (!u.length) return;
    const c = k => u.filter(r => !r[k]).length, cell = (k, m) => `${c(k)} (${pct(c(k), u.length)}) / ${c(m)} (${pct(c(m), u.length)})`;
    t += `| ${g} | ${u.length} | ${u.filter(r => r.hand).length} | ${cell('say', 'mSay')} | ${cell('askData', 'mAskData')} | ${c('ask')} / ${c('mAsk')} | ${cell('ok', 'mOk')} | ${cell('no', 'mNo')} |\n`; });
  const by = (k) => { const m = {}; units.forEach(r => { const v = r[k] || '(none)'; m[v] = (m[v] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]).map(([v, n]) => `${v} ${n}`).join(', '); };
  t += `\nWhere ASK came from: ${by('askFrom')} (note = a question in the teacher words or Watch for Say; slide = the slide's own question; made = "What is 6,058 + 30?", "How many dots?", "<the task> How do you know?"; steps = "What do we do first?"; hand = lessons/guide3/<slug>.json).\n\n`;
  t += `Where LOOK FOR ✓ came from: ${by('okFrom')} (answer = the slide's .aval / Answer / answers slide; students = the note's Students say (no blanks); np = No writing access "Correct when"; frame = a Students say sentence frame with blanks; hand = lessons/guide3/<slug>.json).\n\n`;
  return t;
}
(async () => {
  const b = await chromium.launch(), t0 = Date.now();
  let md = `# Guide: SAY, ASK, LOOK FOR coverage\n\nMade by \`node handoff/simplify-player/guide_counts.js <port> ${LAY}\` on ${new Date().toISOString().slice(0, 10)} (lessons/player/guide3.js). ` +
    `Lessons: every lesson under lessons/*/index.html that uses the player (${slugs.length})${AMATCH ? `; A+ on the ones matching /${AMATCH}/` : ''}. The Guide reads lessons/guide3/<slug>.json first (main 3104affca: a file for every lesson) and makes a line from the lesson's own data only when the file, the slide's entry or that field is missing.\n\n`;
  const res = {};
  for (const lay of LAY === 'both' ? ['classic', 'aplus'] : [LAY]) {
    res[lay] = await run(b, lay);
    md += table(res[lay].rows, lay === 'aplus' ? 'A+ layout (?layout=aplus)' : 'Classic layout (?layout=classic)');
    if (res[lay].errs.length) md += `Lessons that did not load (${res[lay].errs.length}): ${res[lay].errs.slice(0, 20).join('; ')}\n\n`;
  }
  if (res.classic && res.aplus) {
    const key = r => `${r.slug}:${r.i}:${r.k}`, m = new Map(res.classic.rows.filter(r => !r.none).map(r => [key(r), r]));
    let diff = 0; res.aplus.rows.filter(r => !r.none).forEach(r => { const c = m.get(key(r)); if (!c) return; if (['say', 'ask', 'ok', 'no'].some(k => c[k] !== r[k])) diff++; });
    md += `Classic and A+ give different lines on ${diff} of the units both walked.\n\n`;
  }
  md += `Run time ${Math.round((Date.now() - t0) / 1000)} s.\n`;
  fs.writeFileSync(OUT, md); console.log(md);
  await b.close();
})();
