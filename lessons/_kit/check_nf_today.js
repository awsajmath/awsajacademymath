// Checks today's skill first without a browser: node lessons/_kit/check_nf_today.js [G3 ...]   (no grade: all that are built)
//   every sum is worked out again, no problem of the exit ticket, a card for every set, short words, every picture draws
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../..'), P = f => path.join(ROOT, 'lessons/player', f);
global.window = {}; require(P('nfcards.js')); const C = window.AwsajNFCards; let bad = 0, sure = 0, asked = [];
const no = (s, m) => { bad++; console.log('  FAIL', s + ':', m); };
// a plain sum: whole numbers, decimals, fractions, + − × ÷ in order (× ÷ first)
const num = x => { x = x.replace(/,/g, ''); const m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(x); return m ? (+(m[1] || 0)) + m[2] / m[3] : /^\d+(\.\d+)?$/.test(x) ? +x : NaN; };
function val(s) {
  s = s.trim().replace(/(\d) (\d+\/\d+)/g, '$1_$2'); const p = s.split(' ').map(x => x.replace('_', ' ')); if (p.length % 2 === 0) return NaN;
  const v = [num(p[0])], o = []; for (let i = 1; i < p.length; i += 2) { const n = num(p[i + 1]); if (p[i] === '×') v.push(v.pop() * n); else if (p[i] === '÷') v.push(v.pop() / n); else if (p[i] === '+') v.push(n); else if (p[i] === '−') v.push(-n); else return NaN; }
  return v.reduce((a, b) => a + b, 0);
}
const eq = (a, b) => Math.abs(a - b) < 1e-9;
function right(t, a) {   // true, false, or null: not a plain sum, so the grade file's own code is the only check
  let m; if (/^[<>=]$/.test(a)) { const [l, r] = t.split('□').map(val); return isNaN(l) || isNaN(r) ? null : a === (eq(l, r) ? '=' : l < r ? '<' : '>'); }
  if ((m = /^Double ([\d,]+)$/.exec(t))) return num(a) === 2 * num(m[1]);
  if ((m = /^Half of ([\d,]+)$/.exec(t))) return 2 * num(a) === num(m[1]);
  if ((m = /^([\d,.]+) (more|less) than ([\d,.]+)$/.exec(t))) return eq(num(a), m[2] === 'more' ? num(m[3]) + num(m[1]) : num(m[3]) - num(m[1]));
  if ((m = /^Round ([\d,.]+) to the nearest ([\d,.]+)$/.exec(t)) && !isNaN(num(m[2]))) { const n = num(m[1]), p = num(m[2]); return eq(num(a), Math.floor(n / p + .5 + 1e-9) * p); }
  if (/ = /.test(t) && t.includes('□')) { const [l, r] = t.replace('□', a).split(' = ').map(val); return isNaN(l) || isNaN(r) ? null : eq(l, r); }
  if (/ [+−×÷] /.test(t) && !t.includes('□')) { const v = val(t); return isNaN(v) || isNaN(num(a)) ? null : eq(v, num(a)); }
  return null;
}
for (const g of process.argv.slice(2).length ? process.argv.slice(2) : ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
  if (!fs.existsSync(P('fluency/today-' + g + '.json'))) continue;
  if (fs.existsSync(P('nftoday-' + g + '.js'))) require(P('nftoday-' + g + '.js'));
  const T = JSON.parse(fs.readFileSync(P('fluency/today-' + g + '.json'), 'utf8')); asked = []; sure = 0; const b0 = bad;
  for (const [slug, raw] of Object.entries(T)) {
    const d = C.unpack(raw);
    const m = fs.readFileSync(path.join(ROOT, 'lessons', slug, 'index.html'), 'utf8').match(/<section data-sec="Exit[\s\S]*?<\/section>/);
    const h = m ? m[0].replace(/<style[\s\S]*?<\/style>/g, '').replace(/<[^>]+>/g, ' ').replace(/&minus;/g, '−').replace(/&times;/g, '×').replace(/&divide;/g, '÷').split('Answer:')[0].replace(/\s+/g, ' ').replace(/(\d) (?=\d)/g, '$1') : '';
    const SUM = /[\d,.]+ [+−×÷] [\d,.]+(?: [+−×÷] [\d,.]+)*/g, exit = new Set(h.match(SUM) || []), odd = new Set();
    if (d.sets.length !== 12 || !d.sets.every(s => s.length === 4 && new Set(s.map(x => x[0] + JSON.stringify(x[2] || ''))).size === 4)) no(slug, '12 sets of 4 different problems');
    if (d.name.length > 30) no(slug, 'the name is long: ' + d.name);
    if (!C.has(d.card[0])) { no(slug, 'no card way ' + d.card[0]); continue; }
    d.sets.forEach(s => {
      s.forEach(([t, a, x]) => {
        if (/undefined|NaN|None/.test(t + a + JSON.stringify(x || ''))) no(slug, 'broken: ' + t);
        const r = x ? null : right(t, String(a)); if (r === false) no(slug, `${t} -> ${a} is wrong`); else if (r) sure++; else odd.add(x ? 'picture ' + x.g.k + ' ' + (x.g.n || '') + ': ' + t + ' -> ' + a : t + ' -> ' + a);
        (t.replace('□', a).match(SUM) || []).forEach(e => { if (exit.has(e)) no(slug, e + ' is in the exit ticket'); });
        if (x && x.g && x.g.k === 'pic' && (!C.hasPic(x.g.n) || /undefined|NaN/.test(C.pic(x.g.n, x.g.v)) || !C.pic(x.g.n, x.g.v))) no(slug, 'picture ' + x.g.n + ' does not draw ' + JSON.stringify(x.g.v));
        if (t.length > 62) no(slug, 'long problem: ' + t);
      });
      let c = null; try { c = C.way(d.card, s.map(x => Object.assign({ t: x[0] }, x[2]))); } catch (e) { no(slug, 'card: ' + e.message); return; }
      if (!c) no(slug, 'no card example left for ' + s.map(x => x[0]).join(' | ') + ' (add one more example)');
      else { s.forEach(([t, a, x]) => { if (x && x.g && x.g.k === 'pic' && t === c.q && c.steps.some(y => y[1].includes(C.pic(x.g.n, x.g.v)))) no(slug, 'the card shows a problem of the round: ' + t); }); if (c.steps.length !== 3 || /undefined|NaN/.test(JSON.stringify(c))) no(slug, 'broken card'); if (!c.echo.split(' / ').every(x => x.split(' ').length <= 7)) no(slug, 'long echo: ' + c.echo); c.steps.forEach(x => { if (x[0].replace(/<[^>]+>/g, '').length > 46) no(slug, 'long step: ' + x[0]); }); }
    });
    if (odd.size) asked.push(slug + '  ' + [...odd].slice(0, 6).join('  |  '));
  }
  console.log(`${g}: ${Object.keys(T).length} lessons, ${sure} sums worked out again, ${bad - b0} faults`);
  if (asked.length && process.argv.length > 2) console.log('  read these answers yourself:\n   ' + asked.join('\n   '));
}
process.exit(bad ? 1 : 0);
