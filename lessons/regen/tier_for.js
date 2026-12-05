// Batch: the tier for each lesson problem from its own number (Regen.tierFor), or for a strand lesson problem from its
// size key ({"key": "2|0"}: Regen.tierForSize). Used by coverage.py and coverage_strands.py.
//   echo '[{"type":"count","params":{"grade":"PK"},"n":8}]' | node lessons/regen/tier_for.js   ->  [2]
'use strict';
const R = require('./regen.js');
// the problem families register their types too (lessons/regen/types/*.js)
const fs = require('fs'), path = require('path');
for (const dir of ['types', 'strands']) {
  const TD = path.join(__dirname, dir);
  if (fs.existsSync(TD)) for (const f of fs.readdirSync(TD).filter((f) => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(TD, f));
}
let input = '';
process.stdin.on('data', (d) => { input += d; });
process.stdin.on('end', () => {
  const out = JSON.parse(input).map((it) => (it.key != null ? R.tierForSize(it.type, it.params, it.key)
    : it.n == null ? null : R.tierFor(it.type, it.params, it.n)));
  process.stdout.write(JSON.stringify(out));
});
