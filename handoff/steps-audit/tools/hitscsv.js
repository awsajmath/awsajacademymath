// node hitscsv.js before.jsonl after.jsonl out.csv : every hit of checks 1-23, before (main) and after (this branch), 1366 wide
const fs = require('fs'), check = require('./checks.js');
const NAMES = { 1: 'every problem has Steps', 2: 'every step changes the picture', 3: "the problem's own picture, big", 4: 'starts at the beginning', 5: 'one hop / one piece per Next',
  6: 'never the answer early', 7: 'sequences: predict, then fill', 8: 'number lines: labelled ticks, given blue, answer green', 9: 'shape and colour patterns', 10: 'art',
  11: 'problem line: no glyph', 12: 'last step fills the box with the key', 13: 'fits 1366 and 1920', 14: 'the guide follows each step', 15: 'centred and big, no thumbnail with "?"',
  16: 'every step shows what it says', 17: 'comparisons end with a visual verdict', 18: 'the strategy the lesson teaches', 19: 'arrows', 20: 'placeholder run', 21: 'visual mismatch',
  22: 'the main idea', 23: 'atomized' };
const q = x => '"' + String(x == null ? '' : x).replace(/"/g, '""') + '"';
const [B, A, OUT] = process.argv.slice(2), rows = ['phase,grade,lesson,problem,label,steps_kind,source,check,check_name,detail,prompt'];
for (const [phase, f] of [['before', B], ['after', A]]) {
  const R = {}; fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).forEach(l => { try { const r = JSON.parse(l); if (r.q && r.vw === 1366) R[r.slug + ' ' + r.q] = r; } catch (e) { } });
  Object.values(R).sort((a, b) => (a.slug + a.q).localeCompare(b.slug + b.q)).forEach(r => {
    let h = []; try { h = r.opened ? check(r) : (r.hits || []); } catch (e) { h = [[0, 'check crashed']]; }
    h.forEach(([c, d]) => rows.push([phase, r.slug.split('-')[0].toUpperCase(), r.slug, r.q, q(r.label), r.vis || '', r.source || '', c, q(NAMES[c] || ''), q(d), q(r.prompt)].join(',')));
  });
}
fs.writeFileSync(OUT, rows.join('\n') + '\n'); console.log(rows.length - 1, 'hits');
