// Number Fluency Extra skills (Tim 20 Dec 18:15: "nothing is deleted"). Every skill of a grade's old White Rose ladder
// (lessons/papers/fluency/wr/<grade>.json) is still reachable: carried by the new Common Core ladder (wr_map: old id ->
// new skill ids) or kept as an Extra skill (extra: 1, on no level, last in the skills list so print codes keep their
// numbers). Grade 3 is checked by hand: its 11s, 12s, count in 25s to 1,000s, bonds to 100, add and subtract through
// 10s, add and subtract 10s, multiply and divide mentally and consolidate facts are Extras. On screen: Pick skills
// shows an "Extra skills" group with the black hover tip, a picked Extra says Extra, By grade tags it, and a sheet's
// print code with an Extra skill (skill 31 and up) reads back to the same skill.
//   node lessons/_kit/handoff/team/tests/nf_extra_skills_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const J = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8'));

// --- data: every old skill of every grade with a wr/ ladder is reachable
const IDX = J('lessons/player/fluency/index.json');
for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
  const wr = 'lessons/papers/fluency/wr/' + g + '.json';
  ok(fs.existsSync(path.join(ROOT, wr)), g + ': old White Rose ladder kept in ' + wr);
  if (!fs.existsSync(path.join(ROOT, wr))) continue;
  const D = J('lessons/player/fluency/' + g + '.json'), W = J(wr), ids = new Set(D.skills.map(s => s.id));
  const old = [...new Set(W.levels.flatMap(L => L.items.map(it => it.fluency.stage)))];
  const lost = old.filter(st => { const m = (D.wr_map || {})[st];
    if (m === 'extra') return !D.skills.some(s => s.extra && s.id === st && !s.levels.length && s.facts.length);
    if (Array.isArray(m)) return !m.length || !m.every(id => ids.has(id));
    return !ids.has(st);   // a grade still on its White Rose ladder has the old skill itself
  });
  ok(!lost.length, g + ': every old skill is on the ladder or an Extra (' + old.length + ' old skills; lost: ' + lost.join(', ') + ')');
  const xi = D.skills.findIndex(s => s.extra);
  ok(xi < 0 || D.skills.slice(xi).every(s => s.extra), g + ': Extra skills come last (print codes keep their numbers)');
  ok(D.skills.length <= 62, g + ': at most 62 skills (print codes)');
  ok(IDX.grades[g].skills.every((s, i) => !!s[5] === !!D.skills[i].extra), g + ': index rows mark the Extras');
  ok(D.levels.every(L => L.skills.every(id => !(D.skills.find(s => s.id === id) || {}).extra)), g + ': no Extra skill on a level');
}
const G3 = J('lessons/player/fluency/G3.json'), x3 = G3.skills.filter(s => s.extra);
const want = ['G3-7', 'G3-8', 'G3-m-countgap', 'G3-p2', 'G3-p1', 'G3-p3', 'G3-m-mentalx', 'G3-10'];
ok(want.every(id => x3.some(s => s.id === id)) && x3.length === want.length, 'G3: the 8 old skills off the ladder are Extras (' + x3.map(s => s.name).join(', ') + ')');
ok(x3.find(s => s.id === 'G3-7').facts.some(f => /11/.test(f.t)) && x3.find(s => s.id === 'G3-8').facts.some(f => /12/.test(f.t)), 'G3: the 11s and 12s Extras have their facts');
ok(Array.isArray(G3.wr_map['G3-m-round']) && Array.isArray(G3.wr_map['G3-1']) && Array.isArray(G3.wr_map['G3-9']), 'G3: rounding and the 1 to 10 tables are carried by the new ladder');
const bad = x3.flatMap(s => s.facts).filter(f => { const m = /^(\d[\d,]*) ([+−×÷]) (\d[\d,]*)$/.exec(f.t); if (!m) return false;
  const a = +m[1].replace(/,/g, ''), b = +m[3].replace(/,/g, ''), r = m[2] === '+' ? a + b : m[2] === '−' ? a - b : m[2] === '×' ? a * b : a / b; return r !== +f.a.replace(/,/g, ''); });
const N = x => +String(x).replace(/,/g, '');
const seqs = x3.flatMap(s => s.facts).filter(f => /^[\d,]*\d(, |, □, |□, )/.test(f.t) && !/[+−×÷=]/.test(f.t));
const seq = seqs.filter(f => { const parts = f.t.replace(/,\s*$/, '').split(', ').map(x => x.trim() === '□' ? N(f.a) : N(x));
  if (!f.t.includes('□')) parts.push(N(f.a)); const d = parts[1] - parts[0]; return parts.some((x, i) => i && x - parts[i - 1] !== d); });
ok(seqs.length > 20, 'G3: counting sequences found (' + seqs.length + ')');
ok(!seq.length, 'G3: Extra counting sequences are right (' + seq.slice(0, 3).map(f => f.t + ' ' + f.a).join(', ') + ')');
ok(!bad.length, 'G3: Extra facts are right (' + bad.slice(0, 3).map(f => f.t + ' = ' + f.a).join(', ') + ')');

(async () => {
  const b = await chromium.launch(), errs = [];
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage(); p.on('pageerror', e => errs.push(e.message));
  const S = (fn, a) => p.evaluate(([f, a]) => new Function('r', 'a', f)(document.querySelector('#nfRoot').shadowRoot, a), [fn, a]);
  const click = async sel => { const n = await S('const e = r.querySelector(a); if (e) e.click(); return !!e;', sel); await p.waitForTimeout(400); return n; };
  await p.goto(`${B}/lessons/g3-round-to-the-nearest-10/?layout=aplus&bar=simple&nf=1`, { waitUntil: 'networkidle' });
  await p.waitForFunction(() => { const r = document.querySelector('#nfRoot'); return r && r.shadowRoot && r.shadowRoot.querySelector('[data-tab=pick]'); }, null, { timeout: 20000 }).catch(() => {});
  await click('[data-tab=pick]'); await click('[data-ptab=ladder]'); await click('[data-fold="ladder:G3"]');
  await p.waitForFunction(() => document.querySelector('#nfRoot').shadowRoot.querySelector('.xgrp'), null, { timeout: 10000 }).catch(() => {});
  const g = await S("const x = r.querySelector('.xgrp'); return x ? { h: x.querySelector('.h2').innerText, n: x.querySelectorAll('.row').length, tip: x.querySelector('.h2').title, rowTip: x.querySelector('.row').title, txt: x.innerText } : null");
  ok(g && /Extra skills/.test(g.h) && g.n === 8, 'Pick skills, Skill ladders: an Extra skills group with 8 skills (' + (g && g.n) + ')');
  ok(g && /Not on the Common Core ladder\. Use any time\./.test(g.tip) && /Not on the Common Core ladder/.test(g.rowTip), 'Extra skills have the hover tip');
  ok(g && /11 times table/.test(g.txt) && /Bonds and complements to 100/.test(g.txt), 'the group lists the 11s and bonds to 100');
  await click('.xgrp .row[data-id="G3-10"]');
  const side = await S("return r.querySelector('.side').innerText");
  ok(/Consolidate facts/.test(side) && /Grade 3 · Extra/.test(side), 'a picked Extra says Extra in Your pick (' + side.split('\n').slice(0, 4).join(' / ') + ')');
  // the print code of a sheet with this Extra (skill number 31: the 5 more bits) reads back to the same skill
  await click('[data-tab=print]'); await p.waitForTimeout(600);
  const code = await S("const c = r.querySelector('.pcodechip'); return c ? c.innerText.trim() : ''");
  ok(/^NF-\d{4}-[0-9A-Z]+$/.test(code), 'print code shows (' + code + ')');
  await click('[data-tab=pick]'); await click('.side [data-act=unpick]');
  ok(!/Consolidate facts/.test(await S("return r.querySelector('.side').innerText")), 'picks cleared');
  await click('[data-tab=print]'); await p.waitForTimeout(400);
  await S("const i = r.querySelector('.pcode'); i.value = a; i.dispatchEvent(new Event('change', { bubbles: true }));", code); await p.waitForTimeout(900);
  await click('[data-tab=pick]');
  ok(/Consolidate facts/.test(await S("return r.querySelector('.side').innerText")), 'the print code reads back to the Extra skill');
  // By grade: the Extra tag
  await click('[data-ptab=grade]'); await click('[data-fold="grade:G3"]'); await p.waitForTimeout(600);
  const bg = await S("return [...r.querySelectorAll('.row')].filter(x => x.querySelector('.xtag')).map(x => x.innerText.split('\\n')[0])");
  ok(bg.length === 8, 'By grade tags the 8 Extras (' + bg.length + ')');
  // print: an Extra skill's sheet builds (nfprint)
  const pr = await p.evaluate(sk => { const d = window.AwsajNFPrint.doc('across', [{ name: sk.name, facts: sk.facts }], { count: 20, key: true, code: 1234 }); return d && d.html ? /Consolidate facts|12/.test(d.html) : false; }, x3.find(s => s.id === 'G3-10'));
  ok(pr, 'an Extra skill prints');
  await p.screenshot({ path: '/tmp/nfx-extra-after.png' });
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`nf_extra_skills: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
