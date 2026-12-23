// After this, run `python3 lessons/_kit/hands_clip.py`: without it the hands print with the wrong finger count.
// Builds hands_data.json from the APPROVED hand drawings (Tim, 4 Dec): handoff/mockups/hands/hands.js.
// Original drawings only (never the K5 Learning reference art). Run: node lessons/_kit/hands_build.js
const path = require('path'), fs = require('fs');
const H = require(path.join(__dirname, '..', '..', 'handoff', 'mockups', 'hands', 'hands.js'));
const out = {};
for (let n = 0; n <= 5; n++) for (const tone of ['light', 'brown', 'dark']) for (const side of ['R', 'L'])
  out[`${n}-${tone}-${side}`] = H.hand(n, { tone, side }).replace(/\bhd\d+/g, '__HID__');   // ids made unique per use
fs.writeFileSync(path.join(__dirname, 'hands_data.json'), JSON.stringify(out));
console.log(Object.keys(out).length, 'hands');
