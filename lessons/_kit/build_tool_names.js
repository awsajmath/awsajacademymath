/* node lessons/_kit/build_tool_names.js [--check] : lessons/player/tk/names.js, the name of every tool, for lessons, where the tool kit comes after the
   lesson is ready (tk/later.js). Run it after you add, rename or remove a tool, or change def.short or def.beta. publish.py --write runs it.
   --check: exit 1 when names.js is out of date. It opens an empty page with the tool files of tools.js, as they load on every other page. */
'use strict';
const fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '../..'), OUT = path.join(ROOT, 'lessons/player/tk/names.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
(async () => {
  const b = await require(PW).chromium.launch(), p = await b.newPage();
  const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.html': 'text/html' };
  await p.route('**/*', r => {
    const u = decodeURIComponent(new URL(r.request().url()).pathname);
    if (u === '/names.html') return r.fulfill({ contentType: 'text/html', body: '<!DOCTYPE html><meta charset="utf-8"><body><script src="/lessons/player/tools.js"></script></body>' });
    const f = path.join(ROOT, u); return f.startsWith(ROOT) && fs.existsSync(f) && fs.statSync(f).isFile() ? r.fulfill({ contentType: TYPES[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' });
  });
  await p.goto('http://names.local/names.html', { waitUntil: 'load' });
  const d = await p.evaluate(() => ({ tools: Object.entries(window.LESSON_TOOLS_EXTRA).map(([k, t]) => [k, t[0]]),
    defs: Object.entries(window.AwsajTK.defs).map(([k, x]) => x.beta === false ? [k, x.short || '', false] : x.short ? [k, x.short] : [k]) }));
  await b.close();
  if (d.tools.length < 80 || d.defs.length < 60) throw new Error('only ' + d.tools.length + ' tools and ' + d.defs.length + ' kit tools found: a tool file did not load');
  const s = '/* made by lessons/_kit/build_tool_names.js: every tool\'s name, before the tools are here (tk/later.js). tools: [key, label] in the player\'s order;\n   defs: [key, short tab name, false when "New tools" does not cover it] */\nwindow.AwsajToolNames = {\n  tools: [\n' +
    d.tools.map(x => '    ' + JSON.stringify(x)).join(',\n') + '\n  ],\n  defs: [\n' + d.defs.map(x => '    ' + JSON.stringify(x)).join(',\n') + '\n  ],\n};\n';
  const same = fs.existsSync(OUT) && fs.readFileSync(OUT, 'utf8') === s;
  if (process.argv.includes('--check')) { console.log(same ? 'tk/names.js is up to date' : 'tk/names.js is out of date: run node lessons/_kit/build_tool_names.js'); process.exit(same ? 0 : 1); }
  if (!same) fs.writeFileSync(OUT, s);
  console.log((same ? 'tk/names.js already up to date: ' : 'wrote tk/names.js: ') + d.tools.length + ' tools, ' + d.defs.length + ' kit tools');
})().catch(e => { console.error(e); process.exit(1); });
