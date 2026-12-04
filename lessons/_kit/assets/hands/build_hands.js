// Builds hands.json from the approved hand set (handoff/mockups/hands/hands.js), so the Python lesson builder can draw
// the same hands (defs/_hands.py). Run from the repo root: node lessons/_kit/assets/hands/build_hands.js
const path = require('path'), fs = require('fs');
const H = require(path.join(__dirname, '..', '..', '..', '..', 'handoff', 'mockups', 'hands', 'hands.js'));
const out = {};
for (const tone of ['light', 'brown', 'dark'])
  for (const side of ['R', 'L'])
    for (let n = 0; n <= 5; n++) out[`${n}${tone[0]}${side}`] = H.hand(n, { tone, side });
fs.writeFileSync(path.join(__dirname, 'hands.json'), JSON.stringify(out));
console.log(Object.keys(out).length, 'hands');
