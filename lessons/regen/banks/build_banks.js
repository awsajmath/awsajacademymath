// Builds lessons/regen/banks/banks.js (window.RegenBanks) from the story_*.json banks, for the browser.
// node loads the JSON files directly. Run after editing a bank:
//   node lessons/regen/banks/build_banks.js
// regen_test.js (story_solve.js) fails while banks.js is out of date.
'use strict';
const fs = require('fs'), path = require('path');
const BANKS = ['story_moreless', 'story_compare', 'story_tensones', 'story_round'];

function render() {
  const out = {};
  for (const b of BANKS) out[b] = JSON.parse(fs.readFileSync(path.join(__dirname, b + '.json'), 'utf8'));
  return '// Built by lessons/regen/banks/build_banks.js from the story_*.json banks. Do not edit by hand.\n' +
    'window.RegenBanks = Object.assign(window.RegenBanks || {}, ' + JSON.stringify(out, null, 1) + ');\n';
}

if (require.main === module) {
  fs.writeFileSync(path.join(__dirname, 'banks.js'), render());
  console.log('wrote lessons/regen/banks/banks.js (' + BANKS.length + ' banks)');
}
module.exports = { render, BANKS };
