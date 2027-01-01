/* Exit ticket corrections (Tim, 26 Dec: "B on screen, A as the printout"; the name is his too). After the exit ticket the teacher taps the wrong
   answer students wrote and sees what it means, a 5-minute reteach in 3 pictures and one new problem to check with. Print
   gives every wrong answer on one page. Opened from the gold row on the Finish card (endlesson.js).
   The words: lessons/exit-corrections/<grade of the lesson's name>.json, written by lessons/_kit/exit_corrections/build.py (edit there, not the
   json). A lesson that is not in the file has no gold row. Nothing about students is kept or sent.
   window.AwsajExitFix = { load() -> the lesson's data or null, open(next), close(), isOpen(), next } */
(function () {
  'use strict';
  if (window.AwsajExitFix) return;
  const HERE = (document.currentScript && document.currentScript.src) || '', SITE = HERE.replace(/player\/exitcorrections\.js.*$/, '');
  const slug = (location.pathname.match(/\/lessons\/([a-z0-9][a-z0-9-]*)\/(?:index\.html)?$/) || [])[1] || '';
  const GRADES = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'];   // the grades that have a file in lessons/exit-corrections/
  const BL = '#7A9AC2', BD = '#1F4E8C', YE = '#F6C96A', PE = '#F2C8A0', INK = '#1A1614', RED = '#C62828', ANS = '#0D47A1';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // a number sentence never breaks over two lines
  const fx = h => (window.AwsajExitPics ? window.AwsajExitPics.frac(h) : h), et = s => fx(esc(s));   // 3/4 is written one number over the other
  const md = s => fx(esc(s).replace(/(\d) ([+−×÷=]) (?=[\d*?(−])/g, '$1\u00a0$2\u00a0').replace(/(\d) (?=\d+\/\d)/g, '$1\u00a0')).replace(/\*\*(.+?)\*\*/g, '<b class="tm-w">$1</b>');

  /* ---------------------------------------------------------------- the pictures */
  const svg = (w, h, b) => `<svg viewBox="0 0 ${w} ${h}" style="--w:${w}px" aria-hidden="true">${b}</svg>`;
  const T = (x, y, s, z, c, extra) => (/\/\d/.test(s) && window.AwsajExitPics) ? window.AwsajExitPics.T(x, y, s, z, c) : `<text x="${x}" y="${y}" font-size="${z}" fill="${c || INK}" text-anchor="middle" font-family="Andika,Lexend,sans-serif" font-weight="700" ${extra || ''}>${esc(s)}</text>`;
  const X = (x, y, w, h) => `<path d="M${x - 2} ${y - 2}L${x + w + 2} ${y + h + 2}M${x + w + 2} ${y - 2}L${x - 2} ${y + h + 2}" stroke="${RED}" stroke-width="3.5"/>`;
  // base-ten blocks: h, t, o = how many; n = how many of them are new (yellow); x = crossed out; g = given away (dashed); r = ringed ones
  function blocks(p) {
    const n = p.n || {}, x = p.x || {}, g = p.g || {}, c = 9; let at = 3, s = '', H = 10 * c;
    const hs = (p.h || 0) + (g.h || 0);
    if (hs) { const f = 7, S = 10 * f, two = hs > 2;
      for (let i = 0; i < hs; i++) { const col = two ? Math.floor(i / 2) : i, a = at + col * (S + 7), b = 3 + (two && i % 2 ? S + 7 : 0), gone = i >= (p.h || 0);
        s += `<rect x="${a}" y="${b}" width="${S}" height="${S}" fill="${gone ? '#fff' : i >= p.h - (n.h || 0) ? YE : BL}" stroke="${gone ? '#8A8178' : BD}" ${gone ? 'stroke-dasharray="4 4"' : ''}/>`;
        if (!gone) { let d = ''; for (let k = 1; k < 10; k++) d += `M${a + k * f} ${b}v${S}M${a} ${b + k * f}h${S}`; s += `<path d="${d}" stroke="${BD}" stroke-width=".7" fill="none"/>`; if (i >= p.h - (x.h || 0)) s += X(a, b, S, S); } }
      at += (two ? Math.ceil(hs / 2) : hs) * (S + 7) + 8; if (two) H = 2 * S + 7; }
    const ts = (p.t || 0) + (g.t || 0);
    for (let i = 0; i < ts; i++) { const gone = i >= (p.t || 0), row = Math.floor(i / 10), a = at + (i % 10) * (c + 6), b = 3 + row * (10 * c + 6), nw = i >= p.t - (n.t || 0);
      for (let k = 0; k < 10; k++) s += `<rect x="${a}" y="${b + k * c}" width="${c}" height="${c}" fill="${gone ? '#fff' : nw ? YE : BL}" stroke="${gone ? '#8A8178' : BD}" ${gone ? 'stroke-dasharray="2 2"' : ''}/>`;
      if (!gone && i >= p.t - (x.t || 0)) s += X(a, b, c, 10 * c); H = Math.max(H, (row + 1) * (10 * c + 6) - 6); }
    if (ts) at += Math.min(ts, 10) * (c + 6) + 8;
    const q = 14, u = q + 5, top = 5;
    for (let i = 0; i < (p.o || 0); i++) { const a = at + Math.floor(i / top) * u, b = 3 + (i % top) * u, nw = i >= p.o - (n.o || 0);
      s += `<rect x="${a}" y="${b}" width="${q}" height="${q}" rx="2" fill="${nw ? YE : PE}" stroke="${INK}"/>`; if (i >= p.o - (x.o || 0)) s += X(a, b, q, q); }
    if (p.r) s += `<rect x="${at - 4}" y="-1" width="${2 * u + 3}" height="${5 * u + 3}" rx="8" fill="none" stroke="${RED}" stroke-width="3"/>`;
    if (p.o) at += Math.ceil(p.o / top) * u;
    return [at + 3, H + 6, s];
  }
  // two numbers, one under the other
  function two(p) { const a = blocks(p.a), b = blocks(p.b), w = Math.max(a[0], b[0]) + 26; return svg(w, a[1] + b[1] + 12, `<g transform="translate(26 0)">${a[2]}</g><path d="M4 ${a[1] + 4}H${w - 4}" stroke="#D6CDBD" stroke-width="2"/><g transform="translate(26 ${a[1] + 12})">${b[2]}</g>${T(12, a[1] + 12 + b[1] / 2 + 8, '+', 26)}`); }
  // the written method: top = small numbers over the columns, cr = crossed out columns, hi = the column in use, ans = the answer so far
  function column(p) {
    const n = Math.max(p.a.length, p.b.length, (p.ans || '').length), W = 46, w = 40 + n * W + 8, at = (s, i) => 40 + (n - s.length + i) * W + W / 2; let s = '';
    if (p.hi != null) s += `<rect x="${40 + p.hi * W + 2}" y="0" width="${W - 4}" height="172" rx="8" fill="#FFF1C9"/>`;
    [...p.a].forEach((d, i) => { s += T(at(p.a, i), 62, d, 38); if ((p.cr || []).includes(i)) s += `<path d="M${at(p.a, i) - 15} 64L${at(p.a, i) + 15} 32" stroke="${RED}" stroke-width="4"/>`; });
    [...p.b].forEach((d, i) => { if (d !== ' ') s += T(at(p.b, i), 106, d, 38, p.bad ? RED : INK); });
    Object.entries(p.top || {}).forEach(([i, d]) => { s += T(40 + i * W + W / 2, 24, d, 25, ANS); });
    s += T(20, 106, p.op, 36) + `<path d="M8 120H${w - 4}" stroke="${INK}" stroke-width="3.5"/>`;
    [...(p.ans || '')].forEach((d, i) => { if (d !== ' ') s += T(at(p.ans, i), 160, d, 38, ANS); });
    return svg(w, 184, `<g transform="translate(0 7)">${s}</g>`);
  }
  // jumps on a number line: j = [[from, to, word]]
  function line(p) {
    // to scale, but a short jump gets at least a quarter of the line, so its numbers do not touch
    const all = p.j.flatMap(a => [a[0], a[1]]), pts = [...new Set(all)].sort((a, b) => a - b), len = pts.at(-1) - pts[0], w = pts.slice(1).map((v, i) => Math.max(.26, (v - pts[i]) / len)), sum = w.reduce((a, b) => a + b, 0);
    const pad = Math.max(0, Math.max(...[pts[0], pts.at(-1)].map(v => v.toLocaleString('en-US').length)) * 6.6 - 30), at = v => 34 + pad + w.slice(0, pts.indexOf(v)).reduce((a, b) => a + b, 0) / sum * 232; let s = `<path d="M${6 + pad} 92H${294 + pad}" stroke="${INK}" stroke-width="3"/>`;
    p.j.forEach(([a, b, w]) => { const x = at(a), y = at(b), m = (x + y) / 2, h = 46, d = Math.sign(y - x);
      s += `<path d="M${x} 88Q${m} ${88 - h * 1.5} ${y - d * 5} 78" fill="none" stroke="${BD}" stroke-width="3.5"/><path d="M${y} 90L${y - d * 13} 80L${y - d * 1} 73Z" fill="${BD}"/>` + T(m, 36, w, 23, ANS); });
    pts.forEach(v => { s += `<path d="M${at(v)} 85V99" stroke="${INK}" stroke-width="3"/>` + T(at(v), 122, v.toLocaleString('en-US'), 22, v === p.end ? ANS : INK); });
    return svg(300 + 2 * pad, 128, s);
  }
  // ten frames: a blue counters, b yellow ones, num = count the empty boxes
  function frames(p) {
    let s = '', k = 0; const c = 26, N = p.n || 2;
    for (let f = 0; f < N; f++) for (let i = 0; i < 10; i++) { const at = f * 10 + i, x = 3 + (i % 5) * c, y = 3 + f * (2 * c + 12) + Math.floor(i / 5) * c;
      s += `<rect x="${x}" y="${y}" width="${c}" height="${c}" fill="#fff" stroke="${INK}" stroke-width="1.8"/>`;
      if (at < p.a) s += `<circle cx="${x + c / 2}" cy="${y + c / 2}" r="9.5" fill="${BL}" stroke="${BD}"/>`;
      else if (at < p.a + (p.b || 0)) s += `<circle cx="${x + c / 2}" cy="${y + c / 2}" r="9.5" fill="${YE}" stroke="${INK}"/>`;
      else if (p.num) s += T(x + c / 2, y + c / 2 + 6, ++k, 17, ANS); }
    return svg(5 * c + 6, N * (2 * c + 12) - 6, s);
  }
  function bar(p) {
    const tot = p.v ? p.v[0] + p.v[1] : 2, w1 = p.v ? 280 * p.v[0] / tot : 140, o = k => (p.hi || '').includes(k); 
    const box = (x, y, w, t, on) => `<rect x="${x}" y="${y}" width="${w}" height="52" fill="${on ? '#FFF1C9' : '#EAF1FB'}" stroke="${INK}" stroke-width="2.5"/>` + T(x + w / 2, y + 37, t, 30, t === '?' ? RED : INK);
    return svg(286, 112, box(3, 3, 280, p.w, o('w')) + box(3, 57, w1, p.p[0], o('a')) + box(3 + w1, 57, 280 - w1, p.p[1], o('b')));
  }
  function chart(p) {
    const n = p.d[0].length, H = ['Hundreds', 'Tens', 'Ones'].slice(3 - n), W = 92; let s = '';
    H.forEach((h, i) => { s += `<rect x="${3 + i * W}" y="3" width="${W}" height="${34 + p.d.length * 48}" fill="${p.hi === i ? '#FFF1C9' : '#fff'}" stroke="${INK}" stroke-width="2.5"/>` + T(3 + i * W + W / 2, 26, h, 17); });
    s += `<path d="M3 36H${3 + n * W}" stroke="${INK}" stroke-width="2"/>`;
    p.d.forEach((r, k) => r.forEach((d, i) => { s += T(3 + i * W + W / 2, 74 + k * 48, d, 34, p.hi === i ? ANS : INK); }));
    return svg(n * W + 6, 40 + p.d.length * 48, s);
  }
  // big number sentences: **blue**, ((circled))
  const words = p => `<div class="tm-e"><div style="${p.l.length > 2 ? 'line-height:1.35;' : ''}font-size:${Math.min(1, 8.5 / Math.max(1, ...p.l.map(x => (x.replace(/\*\*|\(\(|\)\)/g, '').length + (x.includes('((') ? 1.6 : 0)) * .53))).toFixed(2)}em">${p.l.map(x => `<div>${md(x).replace(/\(\((.+?)\)\)/g, '<i>$1</i>')}</div>`).join('')}</div></div>`;
  const boxed = m => { const v = m.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>([^]*)<\/svg>$/); return v ? [+v[1], +v[2], v[3]] : [10, 10, '']; };
  const pic = p => { const P = window.AwsajExitPics; if (p.k === 'b') { const [w, h, s] = blocks(p); return svg(w, h, s); }
    if (P && P.has(p.k)) { const d = P.draw(p, q => (P.has(q.k) ? P.draw(q, a => P.draw(a)) : boxed(pic(q)))); return d ? svg(Math.round(d[0]), Math.round(d[1]), d[2]) : ''; }
    return ({ b2: two, c: column, l: line, f: frames, r: bar, v: chart, e: words })[p.k](p); };

  /* ---------------------------------------------------------------- the styles (screen and printed page) */
  const E = `.tm-w{color:${ANS};font-weight:800}.tm-e{font:700 34px/1.5 Andika,Lexend,sans-serif;text-align:center;white-space:nowrap}.tm-e i{font-style:normal;display:inline-block;min-width:1.35em;border:4px solid ${RED};border-radius:1em;padding:0 .18em;line-height:1.25;background:#FFF1C9;text-align:center}.tm-fw{white-space:nowrap}.tm-f{display:inline-flex;flex-direction:column;vertical-align:middle;font-size:.84em;line-height:1.08;text-align:center;margin:0 .08em}.tm-f>span+span{border-top:.09em solid currentColor}`;
  const CSS = E + `
#tmPage{position:fixed;inset:0;z-index:100000;display:grid;place-items:center;background:rgba(20,16,12,.5);padding:14px 20px 20px 14px;box-sizing:border-box;font:500 18px/1.35 Lexend,sans-serif;color:${INK}}
#tmPage[hidden]{display:none}#tmPage *{box-sizing:border-box}
#tmPage .tm-in{width:min(1400px,100%);height:min(860px,100%);display:flex;flex-direction:column;background:#F6EEDC;border:3px solid ${INK};border-radius:18px;box-shadow:7px 7px 0 ${INK};overflow:hidden}
#tmPage .tm-h{flex:none;display:flex;align-items:center;gap:14px;padding:12px 20px;background:${INK};color:#fff}
#tmPage h2{margin:0;font:800 28px/1.1 Archivo,Lexend,sans-serif;color:#fff;white-space:nowrap}#tmPage h2 em{font:italic 500 30px/1 Fraunces,Georgia,serif;color:${YE}}
#tmPage .tm-q{flex:1;min-width:0;font-weight:600;color:#E9DFCB}#tmPage .tm-q b{color:#fff}
#tmPage .tm-h button{flex:none;min-height:46px;padding:0 16px;border:2px solid #fff;border-radius:11px;background:transparent;color:#fff;font:700 17px Archivo,Lexend,sans-serif;cursor:pointer}
#tmPage .tm-b{flex:1;min-height:0;display:grid;grid-template-columns:280px 1fr}
#tmPage .tm-l{padding:12px 14px;border-right:2px solid ${INK};display:flex;flex-direction:column;gap:9px;overflow:auto}
#tmPage .tm-k{font:700 13px/1.2 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#3B322A}
#tmPage .tm-t{display:flex;align-items:center;gap:12px;width:100%;min-height:62px;padding:7px 13px;background:#fff;border:2px solid ${INK};border-radius:13px;font:600 16px/1.25 Lexend,sans-serif;color:${INK};text-align:left;cursor:pointer}
#tmPage .tm-t b{flex:none;min-width:58px;font:700 36px/1 Andika,sans-serif;color:${RED}}#tmPage .tm-t b.m{font-size:27px}#tmPage .tm-t b.s{font-size:21px}#tmPage .tm-t b.xs{flex:0 0 auto;max-width:52%;overflow-wrap:break-word;font-size:16px;line-height:1.15}#tmPage .tm-t span{min-width:0}
#tmPage .tm-t.g b{color:#2E7D32}#tmPage .tm-t.o b{color:${INK}}#tmPage .tm-t[aria-pressed=true]{background:${YE};box-shadow:4px 4px 0 ${INK}}
#tmPage button:focus-visible{outline:4px solid #1565C0;outline-offset:2px}
#tmPage .tm-n{margin-top:auto;padding-top:6px;font-size:16px}
#tmPage .tm-m{min-width:0;padding:13px 20px;display:flex;flex-direction:column;gap:10px;background:#fff;overflow:auto}
#tmPage .tm-mean{min-height:82px;display:flex;align-items:center;gap:18px;padding:8px 18px;border:2px solid ${RED};border-radius:14px;font-size:22px}
#tmPage .tm-mean>b{flex:none;font:700 46px/1.3 Andika,sans-serif;color:${RED}}#tmPage .tm-mean>b.s{font-size:32px}#tmPage .tm-mean .tm-k{color:${RED}}
#tmPage .tm-ask{padding:7px 18px;border-radius:12px;background:#FFF1C9;font-size:19px}#tmPage .tm-ask .tm-r{color:${RED};font-weight:800}#tmPage .tm-ask small{margin-left:8px;font-size:16px;color:#3B322A;white-space:nowrap}
#tmPage .tm-mean.o{border-color:${INK}}#tmPage .tm-mean.o>b,#tmPage .tm-mean.o .tm-k{color:${INK}}
#tmPage .tm-s{flex:1;min-height:240px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
#tmPage .tm-s>div{display:flex;flex-direction:column;gap:8px;min-height:0;padding:11px 13px;border:2px solid ${INK};border-radius:14px}
#tmPage .tm-tt{display:flex;align-items:center;gap:11px;min-height:46px;font:700 20px/1.15 Lexend,sans-serif}
#tmPage .tm-c{flex:none;width:44px;height:44px;border-radius:50%;background:#1F4E8C;color:#fff;font:800 23px/44px Lexend,sans-serif;text-align:center}
#tmPage .tm-c.sm{width:28px;height:28px;font-size:16px;line-height:28px;display:inline-block;margin-right:8px}
#tmPage .tm-p{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden}#tmPage .tm-p>svg{overflow:visible}#tmPage .tm-p>svg{width:100%;height:100%;max-width:calc(var(--w)*1.75);max-height:300px}
#tmPage .tm-y{display:flex;align-items:center;min-height:66px;padding:7px 12px;border-radius:10px;background:#EAF1FB;font-size:18px}
#tmPage .tm-ck{display:flex;align-items:center;gap:18px;padding:9px 18px;border:2px solid #2E7D32;border-radius:14px;background:#E6F4E7}
#tmPage .tm-ck>b{font:700 30px/1.15 Andika,sans-serif;white-space:nowrap}#tmPage .tm-ck>b.s{font-size:22px;white-space:normal}
#tmPage .tm-go{margin:auto;max-width:720px;text-align:center;font-size:24px}#tmPage .tm-go strong{display:block;font:700 64px/1.2 Andika,sans-serif;color:#2E7D32}#tmPage .tm-go strong.s{font-size:38px}
#tmPage .tm-go button{margin-top:18px;min-height:58px;padding:0 26px;border:3px solid ${INK};border-radius:12px;background:${YE};box-shadow:4px 4px 0 ${INK};font:800 20px Archivo,Lexend,sans-serif;color:${INK};cursor:pointer}
@media (max-width:1000px){#tmPage .tm-b{grid-template-columns:210px 1fr}#tmPage .tm-q{display:none}#tmPage h2{flex:1;font-size:22px}}
@media (max-width:720px){#tmPage .tm-b{display:block;overflow:auto}#tmPage .tm-l{border:0}#tmPage .tm-s{grid-template-columns:1fr}#tmPage .tm-s svg{height:200px}#tmPage .tm-ck{flex-wrap:wrap}}
@media print{#tmPage{display:none!important}}`;
  const PRINT = E + `@page{size:landscape;margin:9mm}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}body{width:261mm;margin:0 auto;font:500 12.5pt/1.3 Lexend,sans-serif;color:${INK}}
h1{margin:0;font:800 19pt Archivo,Lexend,sans-serif}.sub{margin:1mm 0 3mm;font-size:11.5pt}.r{display:grid;grid-template-columns:47mm 1fr 78mm 53mm;gap:4mm;align-items:center;border:1.6px solid ${INK};border-radius:3mm;padding:2mm 4mm;margin-top:2.2mm;break-inside:avoid}
.r.k{border:0;margin:0;padding:0 4mm;font:700 9pt 'JetBrains Mono',monospace;letter-spacing:.08em;text-transform:uppercase}.w{display:flex;align-items:center;gap:3mm;font:700 27pt/1.15 Andika,sans-serif;color:${RED}}.w.m{font-size:22pt}.w.s{font-size:14pt}.w.xs{font-size:12.5pt}
.c{flex:none;width:9mm;height:9mm;border-radius:50%;background:#1F4E8C;color:#fff;font:800 13pt/9mm Lexend,sans-serif;text-align:center}.p{height:var(--ph,26mm);display:flex;align-items:center;justify-content:center;margin-top:1mm}.p>svg{width:100%;height:100%;overflow:visible}.p .tm-e{font-size:17pt;line-height:1.35}
.t{background:#EAF1FB;border-radius:2mm;padding:2mm 3mm;font:700 14pt/1.25 Andika,sans-serif}.t.s{font-size:11.5pt}.t small{display:block;font:500 11pt Lexend,sans-serif}.g{background:#E6F4E7;border-color:#2E7D32;grid-template-columns:47mm 1fr;}.g .w{color:#2E7D32}.g .c{background:#2E7D32}.ft{margin:3mm 0 0}`;

  /* ---------------------------------------------------------------- the data */
  let D = null, asked = null, next = '', el = null, pick = 0, back = null;
  function load() {
    const g = (slug.match(/^(pk|k|g\d)-/) || [])[1]; if (!GRADES.includes(g)) return Promise.resolve(null);
    return asked || (asked = fetch(SITE + 'exit-corrections/' + g + '.json').then(r => (r.ok ? r.json() : {})).then(j => (D = j[slug] || null)).then(d => d && !window.AwsajExitPics ? new Promise(ok => { const c = document.createElement('script'); c.src = SITE + 'player/exitpics.js'; c.onload = c.onerror = () => ok(d); document.head.appendChild(c); }) : d).catch(() => { asked = null; return null; }));
  }
  const list = () => D.flatMap((q, qi) => q.wrong.map(w => ({ ...w, q, qi })));
  const size = w => (/^\d+\/\d+$/.test(w) ? 'm' : w.length > 12 ? 's xs' : w.length > 7 ? 's' : w.length > 3 ? 'm' : '');
  const said = q => `<b>${et(q.q)}</b>`;
  const right = () => D.map(q => q.a).join(' and ');
  const FEW = '<b>Many students?</b> Whole class first.<br><b>A few?</b> Small group in You Do.';

  /* ---------------------------------------------------------------- the screen (look B) */
  function steps(w) {
    return `<div class="tm-k">5-minute reteach${w.use ? ' · ' + esc(w.use) : ''}</div><div class="tm-s">${w.steps.map((s, i) => `<div><div class="tm-tt"><span class="tm-c">${i + 1}</span><span>${et(s.h)}</span></div><div class="tm-p">${pic(s.p)}</div><div class="tm-y"><span>${md(s.say)}</span></div></div>`).join('')}</div>`;
  }
  // Tim, 26 Dec: good error analysis even when no student wrote it
  const DID = /^([A-Z][a-z]+ed|Drew|Put|Took|Said|Gave|Went|Made|Left|Wrote|Chose|Cut|Kept|Built|Got|Held|Hid|Did|Swam|Stood|Split|Used) /;   // 'Picked the ball': someone picked the ball
  const ask = w => `<div class="tm-ask"><b>Ask the class:</b> “Someone ${DID.test(w.w) ? `<b class="tm-r">${et(w.w[0].toLowerCase() + w.w.slice(1))}</b>` : `wrote <b class="tm-r">${et(w.w)}</b>`}. ${/^Right, not/.test(w.name) ? 'Is it finished?' : /wrong reason/.test(w.name) ? 'What is wrong with the reason?' : 'Why is it wrong?'}” <small>Good to do even if no student did.</small></div>`;
  const check = w => `<div class="tm-ck"><span class="tm-k">Then check</span><b class="${w.check.q.length > 16 ? 's' : ''}">${md(w.check.q)} <span class="tm-w">${md(w.check.a)}</span></b><span><b>${md(w.check.a)}:</b> ready for the next lesson.<br><b>${et(w.check.same)}:</b> same mistake. Do the 3 steps again.</span></div>`;
  function main(all) {
    const w = all[pick];
    if (w) return `<div class="tm-mean"><b class="${size(w.w) ? 's' : ''}">${et(w.w)}</b><span><span class="tm-k">What it means</span><br>${md(w.means)}</span></div>${ask(w)}${steps(w)}${check(w)}`;
    if (pick === all.length) return `<div class="tm-go"><strong class="${right().length > 9 ? 's' : ''}">${et(right())}</strong>Correct. These students are ready.${next ? `<br>Next lesson: <b>${esc(next)}</b><br><button type="button" data-tm="next">Open the next lesson</button>` : ''}</div>`;
    const f = all[0];
    return `<div class="tm-mean o"><b>?</b><span><span class="tm-k">First, ask</span><br>“Show me how you did it.” Then do these 3 steps together.</span></div>${steps(f)}<div class="tm-ck"><span class="tm-k">Then check</span><b class="${f.check.q.length > 16 ? 's' : ''}">${md(f.check.q)} <span class="tm-w">${et(f.check.a)}</span></b><span><b>${et(f.check.a)}:</b> ready for the next lesson.</span></div>`;
  }
  function render() {
    const all = list(), many = D.length > 1, tab = (i, cls, big, small) => `<button type="button" class="tm-t ${cls}" data-tm-i="${i}" aria-pressed="${i === pick}"><b class="${size(big)}">${et(big)}</b><span>${et(small)}</span></button>`;
    const old = el.querySelector('.tm-l'), top = old ? old.scrollTop : 0;
    el.innerHTML = `<div class="tm-in" role="dialog" aria-modal="true" aria-labelledby="tmH"><div class="tm-h"><h2 id="tmH">Exit ticket <em>corrections</em></h2><span class="tm-q">${D.map(said).join(' &nbsp;·&nbsp; ')}</span><button type="button" data-tm="print">Print</button><button type="button" data-tm="close">✕ Close</button></div>
      <div class="tm-b"><div class="tm-l"><span class="tm-k">What did they write?</span>${all.map((w, i) => (many && (!i || all[i - 1].qi !== w.qi) ? `<span><span class="tm-c sm">${w.qi + 1}</span>${et(w.q.short || w.q.q)}</span>` : '') + tab(i, '', w.w, w.name)).join('')}${tab(all.length, 'g', '✓', 'Correct: go on')}${tab(all.length + 1, 'o', '?', 'Blank or other answer')}<div class="tm-n">${FEW}</div></div><div class="tm-m">${main(all)}</div></div></div>`;
    el.querySelector('.tm-l').scrollTop = top;
  }

  /* ---------------------------------------------------------------- the printed page (look A) */
  function paper() {
    const all = list(), many = D.length > 1, h = document.querySelector('#aphdr .ttl b'), t = (h && h.textContent.trim()) || document.title;
    return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Exit ticket corrections ${esc(t)}</title><link rel="stylesheet" href="${esc(SITE)}../home/fonts.css"><style>${['lexend', 'andika'].flatMap(n => [400, 700].map(w => `@font-face{font-family:${n[0].toUpperCase() + n.slice(1)};src:url('${SITE}player/fonts/${n}-${w}.woff') format('woff');font-weight:${w}}`)).join('')}${PRINT}</style></head><body style="--ph:${all.length > 3 ? 20 : 28}mm"><h1>Exit ticket corrections</h1><p class="sub">${esc(t)} · ${D.map(said).join(' · ')}</p>
      <div class="r k"><span>They wrote</span><span>What it means</span><span>5-minute reteach</span><span>Then check</span></div>${all.map((w, i) => `<div class="r"><div class="w ${size(w.w)}"><span class="c">${i + 1}</span><span>${et(w.w)}</span></div><div>${many ? `<b>${et(w.q.short || w.q.q)}</b><br>` : ''}${md(w.means)}</div><div><b>${et(w.short)}</b><div class="p">${pic(w.steps[w.show == null ? 1 : w.show].p)}</div></div><div class="t ${w.check.q.length > 16 ? 's' : ''}">${md(w.check.q)} <span class="tm-w">${md(w.check.a)}</span><small>Same mistake: ${et(w.check.same)}</small></div></div>`).join('')}
      <div class="r g"><div class="w ${size(right())}"><span class="c">✓</span><span>${et(right())}</span></div><div><b>Ready.</b> Go on to the next lesson${next ? ': ' + esc(next) : ''}.</div></div><p class="ft"><b>Many students?</b> Reteach the whole class first. &nbsp; <b>A few?</b> Teach them in a small group during You Do.<br><b>No one wrote it?</b> Still ask: “Someone wrote this answer. Why is it wrong?” Finding the mistake is good practice for everyone.</p><script>(document.fonts ? document.fonts.ready : Promise.resolve()).then(function () { var b = document.body, h = parseFloat(b.style.getPropertyValue('--ph')); while (b.offsetHeight > 188 * 96 / 25.4 && h > 10) b.style.setProperty('--ph', (h -= 1) + 'mm'); document.documentElement.dataset.fit = h; });<\/script></body></html>`;
  }
  function print() {
    let f = document.getElementById('tmPrint'); if (f) f.remove();
    f = document.createElement('iframe'); f.id = 'tmPrint'; f.setAttribute('aria-hidden', 'true'); f.style.cssText = 'position:fixed;left:-9999px;top:0;width:1060px;height:900px;border:0';
    f.onload = () => { const w = f.contentWindow, go = () => { w.focus(); w.print(); }; (w.document.fonts && w.document.fonts.ready ? w.document.fonts.ready : Promise.resolve()).then(() => setTimeout(go, 150)); };
    f.srcdoc = paper(); document.body.appendChild(f);
  }

  /* ---------------------------------------------------------------- open and close */
  let goNext = null;
  function open(o) {
    o = o || {}; if (o.data) D = o.data; if (!D) return false;   // data: only the check gives it (exit_corrections_test.js)
     next = o.next || ''; goNext = o.go || null; back = document.activeElement; pick = 0;
    if (!el) {
      const c = document.createElement('style'); c.id = 'tmCss'; c.textContent = CSS; document.head.appendChild(c);
      el = document.createElement('div'); el.id = 'tmPage'; el.className = 'ap-ui'; document.body.appendChild(el);
      el.addEventListener('click', e => {
        if (e.target === el) return close();
        const t = e.target.closest('[data-tm-i]'); if (t) { pick = +t.dataset.tmI; render(); const b = el.querySelector(`[data-tm-i="${pick}"]`); if (b) b.focus({ preventScroll: true }); return; }
        const b = e.target.closest('[data-tm]'); if (!b) return;
        if (b.dataset.tm === 'close') close(); else if (b.dataset.tm === 'print') print(); else if (goNext) goNext();
      });
    }
    el.hidden = false; render(); el.querySelector('[data-tm-i]').focus({ preventScroll: true }); return true;
  }
  function close() { if (!el || el.hidden) return; el.hidden = true; if (back && back.isConnected) back.focus({ preventScroll: true }); }
  const isOpen = () => !!(el && !el.hidden);
  // while the page is open the keys stay on it: the slide behind does not move
  window.addEventListener('keydown', e => {
    if (!isOpen()) return; e.stopPropagation();
    if (e.key === 'Escape') { e.preventDefault(); return close(); }
    if (e.key === 'Tab') { const b = [...el.querySelectorAll('button')], i = b.indexOf(document.activeElement); if (e.shiftKey ? i <= 0 : i === b.length - 1) { e.preventDefault(); b[e.shiftKey ? b.length - 1 : 0].focus(); } return; }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { const n = list().length + 2; e.preventDefault(); pick = (pick + (e.key === 'ArrowDown' ? 1 : n - 1)) % n; render(); el.querySelector(`[data-tm-i="${pick}"]`).focus(); }
  }, true);
  window.AwsajExitFix = { load, open, close, isOpen, paper };
})();
