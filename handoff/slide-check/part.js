// node handoff/slide-check/part.js I N   the lessons of part I of N (1 to N), one grade mix in each part, so N machines share the full read
const fs = require('fs'), path = require('path'), L = path.resolve(__dirname, '..', '..', 'lessons'), [i, n] = process.argv.slice(2).map(Number);
console.log(fs.readdirSync(L).filter(d => /^(?:pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(L, d, 'index.html'))).sort().filter((d, k) => k % n === i - 1).join('\n'));
