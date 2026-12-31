/* home/calendar.js: the school calendar for pages that do not load the home app (the stand-alone Intervention strand
   pages, lessons/intervention/<strand>/index.html). Their countdown (lessons/intervention/pathway.js) needs the school
   weeks (PACING.weekDates) and each grade's domain blocks with their first and last school day, as My Teaching works
   them out (home/teaching.js view + home/progress.js gradeLists over index.html's PACING). This script reads them from
   the real home app, so the numbers cannot differ from it:
     node lessons/_kit/build_calendar.js          writes home/calendar.js
     node lessons/_kit/build_calendar.js --check  exit 1 if home/calendar.js is out of date
   Run it after the pacing calendar in index.html changes. python3 lessons/_kit/publish.py --write runs it, and
   publish.py --check fails while home/calendar.js was made from another calendar (it compares the "src" fingerprint:
   sha1 of JSON.stringify(PACING.weekDates) + JSON.stringify(PACING.grades), the same in both scripts). */
'use strict';
const fs = require('fs'), path = require('path'), http = require('http'), zlib = require('zlib'), crypto = require('crypto');
const ROOT = path.resolve(__dirname, '..', '..'), OUT = path.join(ROOT, 'home', 'calendar.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });

// index.html's data: <script id="__data"> holds gzipped JSON (base64); PACING is one of its keys
function pacing() {
  const s = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8'), m = /<script id="__data"[^>]*>([\s\S]*?)<\/script>/.exec(s);
  if (!m) throw new Error('index.html: no __data block');
  return JSON.parse(zlib.gunzipSync(Buffer.from(m[1].trim(), 'base64')).toString('utf8')).PACING;
}
const fingerprint = P => crypto.createHash('sha1').update(JSON.stringify(P.weekDates) + JSON.stringify(P.grades), 'utf8').digest('hex');
const current = () => { try { const m = /"src":"([0-9a-f]{40})"/.exec(fs.readFileSync(OUT, 'utf8')); return m ? m[1] : ''; } catch (e) { return ''; } };

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
function serve() {
  return new Promise(res => {
    const srv = http.createServer((q, r) => {
      const u = decodeURIComponent(q.url.split('?')[0].split('#')[0]), f = path.join(ROOT, u.endsWith('/') ? u + 'index.html' : u);
      if (!f.startsWith(ROOT)) { r.writeHead(403); return r.end(); }
      fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
    }).listen(0, '127.0.0.1', () => res(srv));
  });
}

(async () => {
  const P = pacing(), src = fingerprint(P);
  if (process.argv.includes('--check')) {
    const ok = current() === src; console.log(ok ? 'home/calendar.js is up to date' : 'home/calendar.js is out of date: run node lessons/_kit/build_calendar.js');
    process.exit(ok ? 0 : 1);
  }
  if (!PW) throw new Error('needs Playwright');
  const srv = await serve(), port = srv.address().port, b = await require(PW).chromium.launch();
  try {
    const ctx = await b.newContext();
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await ctx.addInitScript(() => { try { localStorage.clear(); sessionStorage.setItem('awsajSeen', '1'); } catch (e) { } });
    const p = await ctx.newPage();
    await p.goto(`http://127.0.0.1:${port}/index.html`);
    await p.waitForFunction(() => window.AwsajTeaching && window.AwsajTeaching.view && window.AwsajProgressPage && window.PACING && typeof maGradePlan === 'function', null, { timeout: 60000 });
    const got = await p.evaluate(async () => {
      const D = await AwsajProgressPage.loadAll(), out = {}, keys = {}, units = {}, dayIx = {};
      if (window.AwsajWhen) AwsajWhen.schoolDays().forEach((d, i) => { dayIx[d] = i; });
      for (const G of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) for (const pace of ['Standard', 'Priority', 'Essential']) {
        const g = { id: 'cal', name: 'cal', color: '#F6C96A', path: 'grade', grade: G, pace, strand: '', start: '', follow: '', since: '2000-01-01', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} };
        const L = (AwsajTeaching.view(g, D).lists || []).map(x => { const o = { id: x.id, name: x.name, a: x.a, z: x.z };
          if (x.kind) o.kind = x.kind; const e = x.end && x.end[0] && x.end[0].key; if (e) o.end = e;
          // re-audit 20 Dec (home/when.js): the block's lessons in My Teaching's order (teaching.js sched: a lesson listed twice
          // is one lesson), each [lesson key index (lk), school day index, unit index (un) or -1]; its strands (day 1) and the
          // units whose post-assessment is in this block
          if (AwsajTeaching.sched) {
            const lk = (keys[G] = keys[G] || []), un = (units[G] = units[G] || []);
            const ki = k => { let i = lk.indexOf(k); if (i < 0) { i = lk.length; lk.push(k); } return i; };
            const UN = (D.as && D.as.IU && D.as.IU.units) || {};
            // a unit: [id, name, strand slug] (20 Dec: a strand assessment goes on the day its strand is first taught)
            const ui = id => { if (!id) return -1; let i = un.findIndex(u => u[0] === id); if (i < 0) { const r = (x.rows || []).find(r => r.id === id); i = un.length; un.push([id, r ? r.name : id, (UN[id] || {}).strand_slug || '']); } return i; };
            o.l = AwsajTeaching.sched(x).map(q => [ki(q.key), q.date && dayIx[q.date] != null ? dayIx[q.date] : -1, ui(q.x.unit)]);
            const sl = (x.start || []).map(i => String(i.key).indexOf('strand:') === 0 ? i.key.slice(7) : '').filter(Boolean); if (sl.length) o.s = sl;
            const up = (x.rows || []).filter(r => r.id !== '_' && r.items.some(i => i.t === 'a' && i.cls === 'post')).map(r => ui(r.id)); if (up.length) o.up = up;
            // t: the block's assessments on their own days in the pacing (Tim, 17 Dec: tests take their own day), school day indexes:
            // { exam, "strand:<slug>", "upre:<unit>", "upost:<unit>" } (index.html maBlockTests, teaching.js tDate)
            if (x.tAt && AwsajTeaching.tDate) { const t = {}; Object.keys(x.tAt).forEach(k => { const d = AwsajTeaching.tDate(x, k); if (d && dayIx[d] != null) t[k] = dayIx[d]; }); if (Object.keys(t).length) o.t = t; }
          }
          return o; });
        if (L.length) out[G + '|' + pace] = L;
      }
      const sn = {}; ((D.pw && D.pw.strands) || []).forEach(s => { sn[s.id] = s.name; });
      return { out, keys, units, sn };
    });
    const wd = {}; Object.keys(P.weekDates).forEach(k => { const w = P.weekDates[k]; if (!w || !w.start) return; const o = { start: w.start, end: w.end || w.start };
      if (typeof w.days === 'number') o.days = w.days; if (w.off) o.off = w.off; if (w.extra) o.extra = w.extra; wd[k] = o; });
    const grades = got.out, data = { v: 1, src, weekDates: wd, grades, lk: got.keys, un: got.units, sn: got.sn };
    const txt = '/* The school calendar for the stand-alone strand pages (lessons/intervention/pathway.js loads it when the home app\'s\n' +
      '   data is not on the page). MADE BY lessons/_kit/build_calendar.js from index.html: do not edit by hand.\n' +
      '   weekDates: the school weeks; grades["G3|Standard"]: a grade\'s domain blocks (first and last school day, the domain\n' +
      '   assessment key), as My Teaching works them out; l: its lessons [key index into lk[grade], school day index, unit index\n' +
      '   into un[grade] or -1]; un[grade]: [unit id, name, strand slug]; s: its strands (each strand assessment is on the first day of\n' +
      '   that strand\'s first lesson in the block, home/when.js strandDay); up: the units whose post-assessment is in it; sn: strand names. */\n' +
      'window.AWSAJ_CAL = ' + JSON.stringify(data) + ';\n';
    fs.writeFileSync(OUT, txt);
    console.log(`home/calendar.js: ${Object.keys(wd).length} weeks, ${Object.keys(grades).length} grade calendars, ${txt.length} bytes (src ${src.slice(0, 10)})`);
  } finally { await b.close(); srv.close(); }
})().catch(e => { console.error(e); process.exit(1); });
