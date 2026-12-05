// Batch generator for audit.py: reads [{type, params, level?, code?}] as JSON on stdin and writes, for each,
// one regenerated problem in short form (or the error). Used only by the match audit.
//   echo '[{"type":"count","params":{"grade":"K"}}]' | node lessons/regen/audit_gen.js
'use strict';
const R = require('./regen.js');
// the problem families register their types too (lessons/regen/types/*.js)
const fs = require('fs'), path = require('path');
// and the strands (a CPV lesson problem can match a strand type: Complete the part-whole model, addsub_pwmodel)
for (const dir of ['types', 'strands']) {
  const TD = path.join(__dirname, dir);
  if (fs.existsSync(TD)) for (const f of fs.readdirSync(TD).filter((f) => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(TD, f));
}
let input = '';
process.stdin.on('data', (d) => { input += d; });
process.stdin.on('end', () => {
  const out = JSON.parse(input).map((it) => {
    try {
      const p = R.generate(it.type, it.params, it.level || 'same', it.code || 'v1');
      return { prompt: p.prompt, story: p.story, frame: p.frame, answer: p.answer, pic: !!p.picture, tier: p.tier,
        max: p.meta && p.meta.max != null ? p.meta.max : null, obj: p.meta && p.meta.obj || null, canEasier: p.canEasier };
    } catch (e) { return { error: e.message }; }
  });
  process.stdout.write(JSON.stringify(out));
});
