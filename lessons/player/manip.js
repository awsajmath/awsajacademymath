/* Printable concrete and visual manipulatives, and the lesson's materials list (M19, Tim 11 Dec: "Answer cards and
   concrete/visual manipulatives"; "this can also print the materials list, also on the For the teacher").
   AwsajManip.forLesson(L) -> [{ id, name, per, pic }] the printouts for the lesson's tools (L.tools), in the lesson's order
   AwsajManip.page(id, L)   -> the A4 page (an <svg> 210 x 297 mm) of that printout
   AwsajManip.listPage(L, extra) -> the A4 materials list page (HTML): every tool of the lesson, how many, and whether
     it has a printout here or is a real object; then the sheets.
   Amounts are a default per tool until the M9 materials lists (per lesson) land; then forLesson reads them.
   Drawn as plain SVG in mm (print 1:1): no pictures to load, the same on every printer. */
(function () {
  'use strict';
  const C = { red: '#d84a3a', yel: '#f6c343', blue: '#3c78c8', grn: '#3e9a54', ink: '#222', pale: '#f4f6fa' };
  const svg = (body, title) => `<svg class="mp-page" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 297" width="210mm" height="297mm" font-family="Lexend,Andika,sans-serif">` +
    `<text x="105" y="14" text-anchor="middle" font-size="7" font-weight="700" fill="${C.ink}">${title}</text>` +
    `<text x="200" y="290" text-anchor="end" font-size="3" fill="#888">print at 100% (actual size)</text><text x="105" y="294.4" text-anchor="middle" font-size="2.1" fill="#666">© 2027 Cultivating the Digital</text>${body}</svg>`;
  const rect = (x, y, w, h, o) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${(o && o.f) || 'none'}" stroke="${(o && o.s) || C.ink}" stroke-width="${(o && o.sw) || 0.5}"${o && o.r ? ` rx="${o.r}"` : ''}${o && o.d ? ' stroke-dasharray="2 1.5"' : ''}/>`;
  const txt = (x, y, t, s, o) => `<text x="${x}" y="${y}" font-size="${s || 4}" text-anchor="${(o && o.a) || 'middle'}" font-weight="${(o && o.b) ? 700 : 400}" fill="${(o && o.f) || C.ink}">${t}</text>`;
  const line = (x1, y1, x2, y2, w) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${C.ink}" stroke-width="${w || 0.5}"/>`;
  const big = g => ['K', 'PK', 'G1'].indexOf(g) < 0;                    // G2 and up: bigger numbers

  // each printout: name, default amount, the page (L = the lesson), a small picture for the menu
  const T = {
    counters: { name: 'Counters (two colors)', per: '20 per pair, cut out', page: () => { let b = '';
      for (let r = 0; r < 10; r++) for (let c = 0; c < 8; c++) b += `<circle cx="${30 + c * 21}" cy="${32 + r * 25}" r="9" fill="${r < 5 ? C.red : C.yel}" stroke="${C.ink}" stroke-width=".5"/>`;
      return svg(b, 'Counters: cut out (red on one half, yellow on the other)'); } },
    tenframe: { name: 'Double ten frames', per: '1 per pair', page: () => { let b = '';
      for (let k = 0; k < 3; k++) [0, 1].forEach(j => { for (let r = 0; r < 2; r++) for (let c = 0; c < 5; c++) b += rect(20 + j * 90 + c * 16, 30 + k * 85 + r * 16 + (j ? 0 : 0), 16, 16, { sw: 0.8 }); });
      return svg(b, 'Double ten frames'); } },
    numberline: { name: 'Number lines', per: '1 per student', page: L => { const hi = big(L.grade) ? 100 : 20, st = hi / 20; let b = '';
      for (let k = 0; k < 6; k++) { const y = 40 + k * 42; b += line(15, y, 195, y, 0.8);
        for (let i = 0; i <= 20; i++) { const x = 15 + i * 9; b += line(x, y - 3, x, y + 3, 0.6) + txt(x, y + 8, i * st, 3.4); } }
      return svg(b, `Number lines 0 to ${hi}`); } },
    numbertrack: { name: 'Number track 1 to 20', per: '1 per student', page: () => { let b = '';
      for (let k = 0; k < 6; k++) for (let i = 0; i < 20; i++) b += rect(15 + (i % 10) * 18, 30 + k * 42 + Math.floor(i / 10) * 18, 18, 18) + txt(24 + (i % 10) * 18, 42 + k * 42 + Math.floor(i / 10) * 18, i + 1, 6);
      return svg(b, 'Number tracks 1 to 20'); } },
    partwhole: { name: 'Part-whole mat', per: '1 per pair', page: () => {
      const b = `<circle cx="105" cy="80" r="40" fill="${C.pale}" stroke="${C.ink}"/><circle cx="55" cy="200" r="40" fill="#fff" stroke="${C.ink}"/><circle cx="155" cy="200" r="40" fill="#fff" stroke="${C.ink}"/>` +
        line(85, 115, 70, 162, 1) + line(125, 115, 140, 162, 1) + txt(105, 50, 'whole', 6, { b: 1 }) + txt(55, 170, 'part', 6, { b: 1 }) + txt(155, 170, 'part', 6, { b: 1 });
      return svg(b, 'Part-whole mat'); } },
    barmodel: { name: 'Bar model mat', per: '1 per pair', page: () => { let b = '';
      for (let k = 0; k < 3; k++) { const y = 30 + k * 85; b += rect(20, y, 170, 22, { f: C.pale }) + txt(105, y + 14, 'whole', 5) + rect(20, y + 28, 100, 22) + rect(120, y + 28, 70, 22) + txt(70, y + 42, 'part', 5) + txt(155, y + 42, 'part', 5); }
      return svg(b, 'Bar models'); } },
    hundred: { name: 'Hundred square', per: '1 per student', page: () => { let b = '';
      for (let i = 0; i < 100; i++) { const x = 20 + (i % 10) * 17, y = 40 + Math.floor(i / 10) * 17; b += rect(x, y, 17, 17) + txt(x + 8.5, y + 11, i + 1, 5); }
      return svg(b, 'Hundred square'); } },
    grid: { name: 'Squared paper (1 cm)', per: '1 per student', page: () => { let b = '';
      for (let x = 15; x <= 195; x += 10) b += line(x, 25, x, 285, 0.25); for (let y = 25; y <= 285; y += 10) b += line(15, y, 195, y, 0.25);
      return svg(b, 'Squared paper (1 cm squares)'); } },
    dots: { name: 'Dot paper', per: '1 per student', page: () => { let b = '';
      for (let x = 15; x <= 195; x += 10) for (let y = 25; y <= 285; y += 10) b += `<circle cx="${x}" cy="${y}" r=".7" fill="${C.ink}"/>`;
      return svg(b, 'Dot paper (1 cm)'); } },
    pvchart: { name: 'Place value chart', per: '1 per student', page: L => { const cols = big(L.grade) ? ['Th', 'H', 'T', 'O'] : ['T', 'O'], w = 170 / cols.length; let b = '';
      for (let k = 0; k < 2; k++) cols.forEach((c, i) => { b += rect(20 + i * w, 30 + k * 130, w, 18, { f: [C.grn, C.blue, C.red, C.yel][i + 4 - cols.length] + '55' }) + txt(20 + i * w + w / 2, 43 + k * 130, c, 8, { b: 1 }) + rect(20 + i * w, 48 + k * 130, w, 100); });
      return svg(b, 'Place value chart'); } },
    column: { name: 'Column method mat', per: '1 per student', page: L => { const cols = big(L.grade) ? ['H', 'T', 'O'] : ['T', 'O']; let b = '';
      for (let k = 0; k < 3; k++) { const y = 30 + k * 85, w = 30; cols.forEach((c, i) => { b += txt(70 + i * w + w / 2, y + 6, c, 6, { b: 1 }); for (let r = 0; r < 3; r++) b += rect(70 + i * w, y + 10 + r * 22, w, 22); }); b += txt(62, y + 47, '+', 9) + line(70, y + 54, 70 + cols.length * w, y + 54, 1.2); }
      return svg(b, 'Column method'); } },
    multchart: { name: 'Multiplication grid', per: '1 per student', page: () => { let b = ''; const n = 12, s = 13.5;
      for (let r = 0; r <= n; r++) for (let c = 0; c <= n; c++) { const x = 17 + c * s, y = 30 + r * s, h = !r || !c; b += rect(x, y, s, s, { f: h ? C.pale : 'none', sw: 0.3 }) + ((r || c) ? txt(x + s / 2, y + s * 0.68, h ? (r || c) : r * c, 3.6, { b: h }) : txt(x + s / 2, y + s * 0.68, '×', 4.5, { b: 1 })); }
      return svg(b, 'Multiplication grid'); } },
    fractionbar: { name: 'Fraction wall', per: '1 per student', page: () => { let b = ''; const ds = [1, 2, 3, 4, 5, 6, 8, 10, 12];
      ds.forEach((d, k) => { const w = 180 / d; for (let i = 0; i < d; i++) b += rect(15 + i * w, 30 + k * 26, w, 22, { f: k % 2 ? '#e8f0fb' : '#fff8e1' }) + txt(15 + i * w + w / 2, 44 + k * 26, d === 1 ? '1' : `1/${d}`, d > 8 ? 3.4 : 4.5); });
      return svg(b, 'Fraction wall'); } },
    cube: { name: 'Cubes to cut out', per: '20 per pair', page: () => { let b = ''; const cs = [C.red, C.blue, C.yel, C.grn];
      for (let r = 0; r < 12; r++) for (let c = 0; c < 9; c++) b += rect(22 + c * 19, 28 + r * 21, 16, 16, { f: cs[(r >> 1) % 4], r: 1.5 });
      return svg(b, 'Cubes: cut out'); } },
    equalgroups: { name: 'Equal groups mat', per: '1 per pair', page: () => { let b = '';
      for (let i = 0; i < 6; i++) b += `<circle cx="${55 + (i % 2) * 100}" cy="${65 + Math.floor(i / 2) * 80}" r="34" fill="#fff" stroke="${C.ink}" stroke-dasharray="3 2"/>`;
      return svg(b, 'Equal groups'); } },
    ruler: { name: 'Paper ruler (19 cm)', per: '1 per student', page: () => { let b = '';   // true size: 1 unit = 1 mm (viewBox 210 x 297 at 210 mm)
      for (let k = 0; k < 5; k++) { const y = 30 + k * 50; b += rect(5, y, 200, 22, { f: '#fffbe6' });
        for (let i = 0; i <= 38; i++) { const x = 10 + i * 5; b += line(x, y, x, y + (i % 2 ? 4 : 8), 0.3) + (i % 2 ? '' : txt(x, y + 13, i / 2, 3.4)); } }
      return svg(b + txt(105, 285, 'Check: from 0 to 10 is 10 cm on a real ruler', 4), 'Paper rulers (print at 100%, actual size)'); } },
    base10: { name: 'Base 10 cut-outs', per: '1 set per pair', page: () => { let b = '';
      for (let i = 0; i < 2; i++) b += rect(20 + i * 85, 25, 80, 80, { f: '#fde7a8', sw: 0.6 }) + [...Array(9)].map((_, j) => line(20 + i * 85 + (j + 1) * 8, 25, 20 + i * 85 + (j + 1) * 8, 105, 0.2) + line(20 + i * 85, 25 + (j + 1) * 8, 100 + i * 85, 25 + (j + 1) * 8, 0.2)).join('');
      for (let i = 0; i < 10; i++) b += rect(20 + i * 12, 115, 8, 80, { f: '#f6c343' }) + [...Array(9)].map((_, j) => line(20 + i * 12, 115 + (j + 1) * 8, 28 + i * 12, 115 + (j + 1) * 8, 0.2)).join('');
      for (let i = 0; i < 40; i++) b += rect(20 + (i % 20) * 9, 205 + Math.floor(i / 20) * 10, 8, 8, { f: C.red });
      return svg(b, 'Base 10: hundreds, tens and ones (cut out)'); } },
    decimalgrid: { name: 'Hundredths grids', per: '1 per student', page: () => { let b = '';
      for (let k = 0; k < 4; k++) { const x0 = 20 + (k % 2) * 90, y0 = 30 + Math.floor(k / 2) * 125; for (let i = 0; i < 100; i++) b += rect(x0 + (i % 10) * 8, y0 + Math.floor(i / 10) * 8, 8, 8, { sw: 0.25 }); }
      return svg(b, 'Hundredths grids'); } },
    clock: { name: 'Clock face', per: '1 per pair', page: () => { let b = `<circle cx="105" cy="110" r="75" fill="#fff" stroke="${C.ink}" stroke-width="1.2"/>`;
      for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30, r1 = i % 5 ? 71 : 66; b += line(105 + Math.sin(a) * r1, 110 - Math.cos(a) * r1, 105 + Math.sin(a) * 75, 110 - Math.cos(a) * 75, i % 5 ? 0.3 : 0.9); }
      for (let h = 1; h <= 12; h++) { const a = h * Math.PI / 6; b += txt(105 + Math.sin(a) * 57, 112.5 - Math.cos(a) * 57, h, 8, { b: 1 }); }
      b += rect(40, 210, 12, 60, { f: C.blue }) + rect(70, 210, 10, 75, { f: C.red }) + txt(105, 240, 'cut out the hands; join with a split pin', 4, { a: 'start' });
      return svg(b, 'Clock face'); } },
    coins: { name: 'Money cut-outs', per: '1 set per pair', page: () => { let b = ''; const v = ['1 dh', '5 dh', '10 dh', '25 dh', '50 dh'];
      for (let i = 0; i < 25; i++) b += `<circle cx="${32 + (i % 5) * 36}" cy="${40 + Math.floor(i / 5) * 34}" r="${12 + (i % 5) * 1.2}" fill="#f1e2b3" stroke="${C.ink}"/>` + txt(32 + (i % 5) * 36, 41.5 + Math.floor(i / 5) * 34, v[i % 5], 4.2, { b: 1 });
      for (let i = 0; i < 6; i++) b += rect(20 + (i % 2) * 90, 210 + Math.floor(i / 2) * 26, 80, 22, { f: '#e3f0e0', r: 2 }) + txt(60 + (i % 2) * 90, 224 + Math.floor(i / 2) * 26, ['QR 1', 'QR 5', 'QR 10', 'QR 1', 'QR 5', 'QR 10'][i], 6, { b: 1 });
      return svg(b, 'Money: coins and notes (cut out)'); } }
  };
  /* the printable materials library (PR 42, served as lessons/materials/printables.js since PR 79, Ana's top 15): when it is loaded, these
     printouts use its true-size A4 pages (cut lines edge to edge, enough for a class); the rest stay drawn here */
  const PR_MAP = { counters: 'counters', tenframe: 'ten_frames', numberline: 'number_line', numbertrack: 'number_track', partwhole: 'part_whole_mat',
    hundred: 'hundred_chart', grid: 'grid_paper', pvchart: 'pv_chart', multchart: 'mult_chart', cube: 'cubes', ruler: 'ruler', base10: ['base10_flats', 'base10_rods', 'base10_units'],
    clock: 'clock', coins: 'coins_notes', fractionbar: 'fraction_pieces' };
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const PR_SRC = HERE ? HERE.replace(/[^/]*$/, '') + '../materials/printables.js' : '';
  const PRL = () => window.AwsajPrintables;
  const ready = new Promise(res => {
    if (PRL() || !PR_SRC) return res();
    const sc = document.createElement('script'); sc.src = PR_SRC; sc.onload = () => res(); sc.onerror = () => res(); document.head.appendChild(sc);
    setTimeout(res, 4000);
  });
  const prIds = id => { const m = PRL() && PR_MAP[id]; return m ? [].concat(m).filter(p => PRL().ITEMS[p]) : []; };
  // every A4 page of a printout: [{ svg, land }]
  function pages(id, L) {
    L = L || {};
    const P = PRL(), ids = prIds(id), out = [];
    ids.forEach(p => { try { P.pages(p, P.variantFor(p, { grade: L.grade, title: L.title, text: L.text || '' })).forEach(svg => out.push({ svg, land: /pr-land/.test(svg.slice(0, 200)) })); } catch (e) { } });
    if (out.length) return out;
    return T[id] ? [{ svg: T[id].page(L), land: false }] : [];
  }
  const nameOf = id => { const ids = prIds(id); return ids.length === 1 ? PRL().ITEMS[ids[0]].name : T[id].name; };
  const ALIAS = { cubes: 'cube', rod: 'base10', flat: 'base10', pv1: 'base10', pv10: 'base10', pv100: 'base10', pv1000: 'base10', bundles: 'base10',
    array: 'dots', fractionstrips: 'fractionbar', fractionlines: 'fractionbar', money: 'coins', timer: null };
  // tools with no printout: what the teacher gets out instead (the materials list says so)
  const REAL = { ruler: 'rulers', scale: 'kitchen scales', jug: 'measuring pitchers', shapes3d: '3D shapes', shapes2d: '2D shapes', protractor: 'protractors',
    dice: 'dice', rekenrek: 'a rekenrek', geoboard: 'geoboards', patternblocks: 'pattern blocks', balance: 'a balance', fingers: 'fingers', objects: 'classroom objects' };
  const idOf = t => t in ALIAS ? ALIAS[t] : T[t] ? t : null;
  function forLesson(L) {
    const seen = new Set(), out = [];
    (L.tools || []).forEach(t => { const id = idOf(t); if (!id || seen.has(id)) return; seen.add(id); out.push({ id, name: nameOf(id), per: T[id].per }); });
    return out;
  }
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // the lesson kit page (PR 42/79: lessons/materials/print.html?lesson=<slug>), a full address so it works from the printout
  const SLUG = (location.pathname.match(/\/lessons\/([^/]+)\/(?:index\.html)?$/) || [])[1] || '';
  const kitUrl = () => HERE && SLUG ? new URL('../materials/print.html?lesson=' + encodeURIComponent(SLUG), HERE).href : '';
  function listPage(L, more) {
    const rows = [], seen = new Set();
    (L.tools || []).forEach(t => { const id = idOf(t);
      if (id && !seen.has(id)) { seen.add(id); rows.push([nameOf(id), T[id].per, 'Printout: Print > Cards and manipulatives']); }
      else if (!id && REAL[t] && !seen.has(t)) { seen.add(t); rows.push([REAL[t][0].toUpperCase() + REAL[t].slice(1), '1 set per group', 'Real objects']); } });
    (more || []).forEach(r => rows.push(r));
    return `<div class="mp-list"><h1>Materials list</h1><div class="mp-sub">${esc(L.title || '')} · ${esc(L.gradeName || L.grade || '')}</div>
<table><thead><tr><th></th><th>What</th><th>How many</th><th>Where from</th></tr></thead><tbody>${rows.map(r => `<tr><td class="mp-tick"></td><td><b>${esc(r[0])}</b></td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join('')}</tbody></table>
<p class="mp-note">Check off each one when it is ready. The amounts are a guide: change them for your class.</p>${kitUrl() ? `<p class="mp-kit">The whole lesson kit (every printout, with copies for your class): <a href="${esc(kitUrl())}" target="_blank" rel="noopener">${esc(kitUrl().replace(/^https?:\/\//, ''))}</a></p>` : ''}</div>`;
  }
  const CSS = `.mp-pg{width:210mm;height:297mm;break-after:page;page-break-after:always;overflow:hidden;background:#fff}.mp-pg svg{display:block}
.mp-pg.mp-land svg{transform:translateX(210mm) rotate(90deg);transform-origin:0 0}
.mp-list{width:210mm;min-height:297mm;box-sizing:border-box;padding:16mm 16mm;break-after:page;page-break-after:always;background:#fff;font:11pt Lexend,sans-serif;color:#111}
.mp-list{position:relative}.mp-list::after{content:"© 2027 Cultivating the Digital";position:absolute;left:0;right:0;bottom:3mm;text-align:center;font-size:6pt;color:#666}
.mp-list h1{margin:0;font:700 20pt Lexend,sans-serif;color:#1F4E8C}.mp-sub{color:#555;margin:2mm 0 6mm}
.mp-list table{width:100%;border-collapse:collapse}.mp-list th{text-align:left;border-bottom:2px solid #333;padding:2mm}.mp-list td{border-bottom:1px solid #ccc;padding:3mm 2mm;vertical-align:middle}
.mp-kit{margin-top:3mm;color:#333}.mp-kit a{color:#1F4E8C;word-break:break-all}.mp-tick{width:8mm}.mp-tick::before{content:"";display:inline-block;width:5mm;height:5mm;border:1.5px solid #333;border-radius:1mm}.mp-note{color:#555;margin-top:6mm}`;
  window.AwsajManip = { ready, pages, kitUrl, lib: id => prIds(id).length > 0, forLesson, page: (id, L) => T[id] ? T[id].page(L || {}) : '', pic: (id, L) => T[id] ? T[id].page(L || {}) : '', listPage, CSS, has: id => !!T[id] };
})();
