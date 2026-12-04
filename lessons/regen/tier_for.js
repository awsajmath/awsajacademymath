// Batch: the tier for each lesson problem from its own number (Regen.tierFor). Used by coverage.py.
//   echo '[{"type":"count","params":{"grade":"PK"},"n":8}]' | node lessons/regen/tier_for.js   ->  [2]
'use strict';
const R = require('./regen.js');
let input = '';
process.stdin.on('data', (d) => { input += d; });
process.stdin.on('end', () => {
  const out = JSON.parse(input).map((it) => (it.n == null ? null : R.tierFor(it.type, it.params, it.n)));
  process.stdout.write(JSON.stringify(out));
});
