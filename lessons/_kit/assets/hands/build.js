// node build.js : writes hand_<n>_<tone>_<side>.svg here (n 0 to 5; tone light, brown, dark; side R, L) from the
// approved counting-hand set, handoff/mockups/hands/hands.js (original drawings; Tim's finger order: 1 index, 2 adds
// middle, 3 adds ring, 4 adds little with the thumb folded, 5 open hand). The lessons read these files through
// defs/_pk_b5.ahand (picture fixes, 4 Dec). Run it again whenever hands.js changes.
const fs = require('fs'), path = require('path');
const H = require(path.join(__dirname, '../../../../handoff/mockups/hands/hands.js'));
for (let n = 0; n <= 5; n++)
  for (const tone of ['light', 'brown', 'dark'])
    for (const side of ['R', 'L'])
      fs.writeFileSync(path.join(__dirname, `hand_${n}_${tone}_${side}.svg`), H.hand(n, { tone, side }) + '\n');
