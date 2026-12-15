// Builds lessons/regen/banks/wp_banks.js (window.RegenBanks) from the word-problem bank (wp_style.json and the
// wp_*.json frames), for the browser. node loads the JSON files directly. Run after editing a frame:
//   node lessons/regen/banks/build_wp_banks.js
// regen_test.js (types/wp_solve.js) fails while wp_banks.js is out of date. Kept apart from banks.js (the story banks).
'use strict';
const fs = require('fs'), path = require('path');
const BANKS = ['wp_style', 'wp_puttogether', 'wp_takeaway', 'wp_compare', 'wp_equalgroups', 'wp_timesmany'];

function render() {
  const out = {};
  for (const b of BANKS) out[b] = JSON.parse(fs.readFileSync(path.join(__dirname, b + '.json'), 'utf8'));
  return '// Built by lessons/regen/banks/build_wp_banks.js from wp_style.json and the wp_*.json frames. Do not edit by hand.\n' +
    'window.RegenBanks = Object.assign(window.RegenBanks || {}, ' + JSON.stringify(out) + ');\n';
}

if (require.main === module) {
  fs.writeFileSync(path.join(__dirname, 'wp_banks.js'), render());
  console.log('wrote lessons/regen/banks/wp_banks.js (' + BANKS.length + ' files)');
}
module.exports = { render, BANKS };
