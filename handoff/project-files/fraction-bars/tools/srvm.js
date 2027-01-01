// node srv.js ROOT PORT : static server with caching; serves the patched probsteps.js; no fonts, images or sound
const http = require('http'), fs = require('fs'), path = require('path'); const [ROOT, PORT] = process.argv.slice(2);
const T = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.bin': 'application/octet-stream' };
const src = fs.readFileSync(process.env.PS || ROOT + '/lessons/player/probsteps.js', 'utf8').replace('  window.AwsajSteps = {\n', `  window.AwsajSteps = {
  _dump: async q => { const it = S.byQ[q]; if (!it) return null; let d = null; try { d = await resolve(it); } catch (e) { return { q, err: String(e) }; } if (!d) return { q, none: 1 };
    const m = d.model || {}, slim = x => JSON.parse(JSON.stringify(x, (k, v) => typeof v === 'string' && v.length > 300 ? v.slice(0, 80) + '…' : v));
    return { q, kind: it.kind, prompt: d.src.prompt, answer: d.src.answer, from: d.src.from, ex: !!d.src.example, pic: !!d.src.pic, steps: d.src.steps.map(x => x.text + (x.change ? ' | ' + x.change : '')), mk: m.kind, parts: m.kind === 'parts' ? slim(m.parts) : slim({ kind: m.kind, vis: m.vis, n: m.n, d: m.d, of: m.of, ans: m.ans, list: m.list }) }; },\n`);
http.createServer((q, r) => { let u = decodeURIComponent(q.url.split('?')[0]); if (u.endsWith('/')) u += 'index.html'; const f = path.join(ROOT, path.normalize(u)), e = path.extname(f);
  if (/\.(mp3|pdf)$/.test(e)) { r.writeHead(404); return r.end(); }
  const h = { 'Content-Type': T[e] || 'application/octet-stream', 'Cache-Control': e === '.html' ? 'no-store' : 'max-age=86400' };
  if (f.endsWith('/lessons/player/probsteps.js')) { r.writeHead(200, h); return r.end(src); }
  if (f.endsWith('/player/cpa.js')) { r.writeHead(200, h); return r.end(fs.readFileSync(f, 'utf8').replace('if (!host || !own) return;', "if (!host || !own || host.querySelector('.ps-fpieces')) return;")); }
  fs.readFile(f, (x, b) => { if (x) { r.writeHead(404); return r.end(); } r.writeHead(200, h); r.end(b); }); }).listen(+PORT, '127.0.0.1');
