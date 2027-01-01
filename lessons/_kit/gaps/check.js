// node lessons/_kit/gaps/check.js PLACES.json FILE.js [--shot DIR] [--only text]   checks the steps of a hand-written file without opening every lesson
// PLACES: [{ slug, q, words, key, tools: [..] }]. It says which steps do not draw, do not say the whole answer, or are too long; --shot saves the pictures of the steps, 6 problems to a sheet.
const fs = require('fs'), path = require('path'), http = require('http'), { load } = require('./dsl.js'), ROOT = path.resolve(__dirname, '../../..');
const A = process.argv.slice(2), opt = n => { const i = A.indexOf(n); return i < 0 ? null : A.splice(i, 2)[1]; }, SHOT = opt('--shot'), ONLY = opt('--only'), P = Object.fromEntries(JSON.parse(fs.readFileSync(A[0])).map(p => [p.slug + '|' + p.q, p]));
const L = load([A[1]]).filter(x => !ONLY || (x.id + ' ' + x.k).includes(ONLY)), dig = t => String(t).replace(/<[^>]*>/g, ' ').replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?/g) || [];
(async () => {
  const s = http.createServer((q, r) => { fs.readFile(path.join(ROOT, decodeURIComponent(q.url.split('?')[0])), (e, b) => { const t = { '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.html': 'text/html; charset=utf-8' }; r.writeHead(e ? 404 : 200, { 'Content-Type': t[path.extname(q.url.split('?')[0])] || 'application/octet-stream' }); r.end(b || ''); }); });
  await new Promise(k => s.listen(0, '127.0.0.1', k)); const { chromium } = require('playwright'), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1500, height: 1000 } }), warn = [];
  p.on('console', m => { if (/steps work/.test(m.text())) warn.push(m.text().slice(0, 200)); }); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await p.addInitScript('window.AWSAJ_ASK_OFF=true'); await p.goto(`http://127.0.0.1:${s.address().port}/lessons/${(A[1].match(/g[1-5]/) || ['g2'])[0] === 'g4' ? 'g4-prime-numbers' : 'g2-divide-by-4'}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
  await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready, null, { timeout: 90000 }); await p.evaluate(async () => { if (window.AwsajToolsLoad) await AwsajToolsLoad(); });
  let bad = 0, n = 0, sheet = [], ns = 0;
  const flush = async () => { if (!sheet.length) return; await p.setContent(`<body style="margin:8px;font:15px sans-serif;background:#fff">${sheet.join('')}</body>`); await p.screenshot({ path: path.join(SHOT, `sheet${++ns}.png`), fullPage: true }); sheet = []; };
  const res = await p.evaluate(X => X.map(w => { if (!w) return null; const K = AwsajWork, q = K.make(w); if (!q) return { err: 'no steps from this work' }; try {
    return { eq: q.eq(true), st: q.steps.map(z => ({ say: String(z.say), svg: q.pic(z.d || {}, 1000, 620).filter(Boolean).map(e => `<g${e.o != null ? ` opacity="${e.o}"` : ''} transform="translate(${e.x} ${e.y})${e.r ? ` rotate(${e.r})` : ''}${e.k && e.k !== 1 ? ` scale(${e.k})` : ''}">${e.g}</g>`).join('') })) }; } catch (e) { return { err: String(e) }; } }), L.map(x => x.work));
  if (SHOT) fs.mkdirSync(SHOT, { recursive: true });
  for (let i = 0; i < L.length; i++) {
    const x = L[i], q = P[x.id], r = res[i], no = []; n++; if (!q) no.push('this problem is not in the list'); else if (x.old && !q.tools.includes(x.old)) no.push('the row has no ' + x.old + ': ' + q.tools);
    else if (x.t !== 'put' && x.k && q.tools.includes(x.k)) no.push(x.k + ' is in the row already');
    if (r && r.err) no.push(r.err); else if (r) {
      const t = r.st.map(z => z.say).join(' ') + ' ' + r.eq, tx = t.replace(/<[^>]*>/g, ' '), said = dig(t.replace(/<\/?(?:b|span)[^>]*>/g, '')).concat(dig(t)), key = String(q && q.key || '').replace(/\([^)]*\)/g, ' '), open = /\b(?:check|for example|e\.g\.|any|also|many|works? too|can be)\b/i.test(key);
      const miss = open ? [] : dig(key).filter(v => !said.includes(v)), w = open ? [] : (key.toLowerCase().match(/\b(?:yes|no|true|false|always|sometimes|never)\b/g) || []).filter(v => !new RegExp('\\b' + v + '\\b', 'i').test(tx));
      if (miss.length || w.length) no.push('the answer has ' + miss.concat(w).join(', ') + ', the steps never say it'); if (r.st.length < 2 || r.st.length > 6) no.push(r.st.length + ' steps'); if (/undefined|NaN|\[object/.test(t + r.st.map(z => z.svg).join(''))) no.push('undefined or NaN'); if (/[{}\[\]*~^_]/.test(tx)) no.push('a mark is left in the words: ' + tx.match(/.{0,20}[{}\[\]*~^_].{0,20}/)[0]);
      if (r.st.every(z => z.svg === r.st[0].svg)) no.push('the picture never changes');
      if (SHOT) { sheet.push(`<div style="border-top:3px solid #345;padding:4px 0"><b>${x.id} · ${x.t === 'swap' ? x.old + ' to ' : ''}${x.k}</b> ${q ? q.words : ''} <i>key: ${q ? q.key : ''}</i><div style="display:flex;gap:8px">${r.st.map(z => `<div style="width:${Math.min(360, 1470 / r.st.length - 8)}px"><svg viewBox="0 0 1000 620" style="border:1px solid #aab;width:100%">${z.svg}</svg><div>${z.say}</div></div>`).join('')}</div></div>`); }
    }
    if (no.length) { bad++; console.log('✗', x.id, x.k || x.old, '|', no.join('; '), q ? '| key: ' + q.key.slice(0, 90) : ''); }
  }
  if (SHOT) while (sheet.length) { const rest = sheet.splice(6); await flush(); sheet = rest; }
  const done = new Set(L.map(x => x.id + '|' + (x.old || '+'))); console.log(`${n} entries, ${bad} to look at; ${warn.length} warnings ${warn[0] || ''}`, SHOT ? ns + ' sheets' : ''); await b.close(); s.close();
})();
