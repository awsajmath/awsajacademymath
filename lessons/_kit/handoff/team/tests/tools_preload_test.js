// Every tool key a guide's data-tools uses opens, with that problem's set-up.
// 1. Census: reads every lessons/*/index.html, collects the data-tools configs per key (several distinct ones per key).
// 2. In a browser (Playwright), on one lesson page, opens each config as a chip does (AwsajPlayer.TOOLS[k][1](cfg); the older
//    names, like venn or percentgrid, through the player's swap), and once with no config (the Tools menu), and checks: the tool's
//    window opens with a picture that has a size, no "undefined" or "NaN" on it, the set-up's main numbers are in the tool
//    (its model, words or picture), and no console or page errors.
// 3. Fraction "1 whole" rings: a fully shaded hundred grid has a ring; a part-shaded one has none.
// (That a tool ends on its problem's answer is checked before each publish by lessons/_kit/tool_check.js.)
// Run: node lessons/_kit/handoff/team/tests/tools_preload_test.js [PORT] [tool ...]   SHARD=0/3: the first of 3 parts
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../../../..');              // lessons/
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8765), ONLY = A.filter(a => !/^\d+$/.test(a));
const BASE = process.env.BASE || `http://localhost:${PORT}/lessons/`, PAGE = process.env.PAGE || 'g4-multiples', PER_KEY = +(process.env.PER_KEY || 8);
const [PART, OF] = (process.env.SHARD || '0/1').split('/').map(Number);

// ---------- census ----------
function unhtml(s) { return s.replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'); }
function census() {
  const per = {}, count = {};
  for (const d of fs.readdirSync(ROOT)) {
    const f = path.join(ROOT, d, 'index.html'); if (!fs.existsSync(f)) continue;
    const s = fs.readFileSync(f, 'utf8'), re = /data-tools=\\"(.*?)\\"/g; let m;
    while ((m = re.exec(s))) {
      let list; try { list = JSON.parse(unhtml(JSON.parse('"' + m[1] + '"'))); } catch (e) { continue; }
      for (const c of list.flat()) {
        const k = c.k; count[k] = (count[k] || 0) + 1;
        const P = per[k] = per[k] || { seen: new Set(), shapes: {}, list: [] };
        const j = JSON.stringify(c); if (P.seen.has(j)) continue; P.seen.add(j);
        const shape = Object.keys(c).sort().join(',');
        P.shapes[shape] = (P.shapes[shape] || 0) + 1;
        if (P.shapes[shape] <= 3) P.list.push({ cfg: c, lesson: d });
      }
    }
  }
  const out = {};
  Object.keys(per).forEach(k => { out[k] = { n: count[k], list: per[k].list.slice(0, PER_KEY) }; });
  return out;
}

// keys a lesson might name that no lesson uses yet (aliases and small tools): tested with these configs
const EXTRA = {
  cubes: [{ k: 'cubes', towers: [4, 6] }], balance: [{ k: 'balance', left: ['apple'], right: ['cube', 'cube'] }],
  areatiles: [{ k: 'areatiles', cols: 5, rows: 3 }], factorpairs: [{ k: 'factorpairs', n: 24 }],
  factfamily: [{ k: 'factfamily', whole: 9, parts: [4, 5] }, { k: 'factfamily', whole: 7, parts: [3, 4], facts: 8 }],
  money: [{ k: 'money', currency: 'QR' }], lineplot: [{ k: 'lineplot' }],
  functionmachine: [{ k: 'functionmachine', input: 3, rules: ['+ 2', '× 3'], output: '?' }],
  fractioncircles: [{ k: 'fractioncircles', den: 4, shaded: 4 }, { k: 'fractioncircles', den: 3, shaded: 5 }],
  sorter: [{ k: 'sorter', items: [10, 15, 22, 40], sort: 'ones' }],
  pvchart: [{ k: 'pvchart', digits: '3,748,215', cols: ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'] }, { k: 'pvchart', digits: '3045.27' }, { k: 'pvchart', digits: 1000000, cols: ['HTh', 'TTh', 'Th', 'H', 'T', 'O'] }],
  numberline: [{ k: 'numberline', from: 0, to: 1, step: '1/4', labels: 'all', mark: '3/4' }, { k: 'numberline', from: 0, to: 1000, step: 100, marks: [{ at: 300, show: '?' }], answers: ['300'] }],
  cube: [{ k: 'cube', count: 3 }], rod: [{ k: 'rod', n: 3 }], grid: [{ k: 'grid', rows: 3, cols: 7, split: 5 }],
  barmodel: [{ k: 'barmodel', mode: 'compare', a: 9, b: 5 }], bar: [{ k: 'bar', parts: [35, 25] }],
  numbertrack: [{ k: 'numbertrack', from: 1, to: 10, marks: [6] }], tenframe: [{ k: 'tenframe', n: 6 }],
  fractionbar: [{ k: 'fractionbar', den: 3, shaded: '?', bars: 2, answer: 5, label: '5/3' }, { k: 'fractionbar', den: 6, shaded: 11, bars: 2 }],
  decimalgrid: [{ k: 'decimalgrid', shaded: 100 }, { k: 'decimalgrid', grid: 10, shaded: 10 }],
  mixedfrac: [{ k: 'mixedfrac', num: 12, den: 5, shape: 'circle' }, { k: 'mixedfrac', whole: 2, num: 1, den: 4 }],
};

// the parts of a set-up that a tool must show or hold
const MAIN = ['a', 'b', 'n', 'rows', 'cols', 'groups', 'each', 'whole', 'from', 'to', 'den', 'shaded', 'count'];

(async () => {
  const C = census();
  Object.keys(EXTRA).forEach(k => { C[k] = C[k] || { n: 0, list: [] }; EXTRA[k].forEach(cfg => C[k].list.push({ cfg, lesson: '(extra)' })); });
  const keys = Object.keys(C).sort().filter((k, i) => i % OF === PART && (!ONLY.length || ONLY.includes(k)));
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1600, height: 900 } }), errors = [];
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errors.push(m.text().slice(0, 160)); }); p.on('pageerror', e => errors.push('pageerror: ' + e.message.slice(0, 160)));
  await p.route(/^https?:\/\/(?!localhost|127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(BASE + PAGE + '/index.html?layout=aplus&bar=simple'); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK && AwsajPlayer.TOOLS); await p.waitForTimeout(500);
  await p.evaluate(() => { const i = AwsajPlayer.slides.findIndex(s => !s.querySelector('.answer')); AwsajPlayer.nav.go(Math.max(i, 0), -1); });      // a page with no problem: the tool opens free, with its own set-up
  let pass = 0; const fails = [], per = {};
  const open = async (k, cfg) => {
    errors.length = 0;
    const r = await p.evaluate(async ([k, cfg]) => {
      const TK = window.AwsajTK, wait = n => new Promise(r => setTimeout(r, n));
      TK.live().forEach(c => { const w = c.win || (c.root && c.root.closest('.panel')), x = w && w.querySelector('.close,.pclose,[data-act="close"],[aria-label="Close"]'); if (x) x.click(); });
      document.querySelectorAll('.panel, .piece').forEach(e => e.remove());
      const c0 = Object.assign({ k }, cfg || {}); let c = c0; try { const e = document.createElement('div'); e.dataset.best = JSON.stringify([c0]); const L = AwsajPlayer.bestParse(e).list; if (L && L[0]) c = L[0]; } catch (e) { /* its own name */ }
      const t = AwsajPlayer.TOOLS[c.k] || AwsajPlayer.TOOLS[k]; if (!t) return { err: 'not registered' };
      try { t[1](cfg || c.k !== k ? JSON.parse(JSON.stringify(c)) : undefined); } catch (e) { return { err: 'threw: ' + e.message }; }
      let L = []; for (let n = 0; n < 25 && !L.length; n++) { await wait(40); L = TK.live().filter(x => x.root && x.root.isConnected); } await wait(60);
      const x = L[L.length - 1], root = x ? x.root : [...document.querySelectorAll('.panel, .piece')].pop(); if (!root) return (k === 'dots' || k === 'grid') && !(cfg && cfg.rows) ? { full: 1, w: 99, h: 99, words: '', all: '' } /* squares on the page itself */ : { err: 'nothing opened' };
      const loose = x ? '' : ' ' + document.querySelectorAll('.piece').length;      // pieces on the page itself
      const pic = x && x.v && x.v.box ? x.v.box : root, q = pic.getBoundingClientRect(), words = root.textContent + ' ' + [...root.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).join(' ');
      let sum = ''; try { sum = JSON.stringify(x.def.summary(x)); } catch (e) { /* none */ } let st = ''; try { st = JSON.stringify(x.s); } catch (e) { /* none */ }
      return { key: x ? x.key : '', w: q.width, h: q.height, full: pic.innerHTML.length > 60, words: words.replace(/,(?=\d{3})/g, ''), all: (words + loose + ' ' + sum + ' ' + st).replace(/,(?=\d{3})/g, ''), rings: root.querySelectorAll('.tk-whole, .g-whole').length };
    }, [k, cfg]);
    let why = r.err || (!r.full || r.w < 15 || r.h < 15 ? `an empty picture (${Math.round(r.w)} x ${Math.round(r.h)})` : '') || (/undefined|NaN|\[object/.test(r.words) ? 'says ' + r.words.match(/.{0,20}(undefined|NaN|\[object).{0,20}/)[0] : '');
    if (!why && cfg) { const num = v => typeof v === 'number' || typeof v === 'string' && /^\d[\d,.]*$/.test(v), want = MAIN.filter(q => q !== 'n' || !cfg.parts).map(q => cfg[q]).filter(v => v != null && num(v)).map(v => String(v).replace(/,/g, '')), miss = want.filter(v => !new RegExp('(?<![\\d.])' + v.replace('.', '\\.') + '(?![\\d])').test(r.all)); if (miss.length) why = 'its set-up is not there: ' + miss.join(', '); }
    if (!why && errors.length) why = 'console: ' + errors.join(' | ');
    const P = per[k] = per[k] || [0, 0]; if (why) { P[1]++; fails.push(`${k} ${JSON.stringify(cfg)}: ${why}`); } else { P[0]++; pass++; } return r;
  };
  for (const k of keys) { for (const e of C[k].list) await open(k, e.cfg); if (await p.evaluate(k => !!AwsajPlayer.TOOLS[k], k)) await open(k, null); /* an older name is not in the Tools menu */ }
  const rings = async (k, cfg, n) => { if (!keys.includes(k)) return; const r = await open(k, cfg); if (r.rings === n) pass++; else fails.push(`${k} ${JSON.stringify(cfg)}: ${r.rings} rings round 1 whole, not ${n}`); };
  await rings('decimalgrid', { k: 'decimalgrid', shaded: 100 }, 1); await rings('decimalgrid', { k: 'decimalgrid', shaded: 60 }, 0);
  await b.close(); console.log(Object.keys(per).map(k => `${k} ${per[k][0]}${per[k][1] ? ` (${per[k][1]} FAIL)` : ''}`).join(', ')); fails.forEach(f => console.log('FAIL', f.slice(0, 260)));
  console.log(`${keys.length} tools: ${pass} passed, ${fails.length} failed`); process.exit(fails.length ? 1 : 0);
})();
