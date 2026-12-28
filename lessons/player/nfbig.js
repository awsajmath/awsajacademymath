/* Number Fluency sheets with big answer boxes (Ana, 28 Dec): the space for one digit follows the grade of the SKILL, never the
   lesson it was opened from. Today's old size (6.3 x 9.6 mm) stays for Grade 5; Grade 4 is 2 times that, Grades 1 to 3 2.5 times,
   Kindergarten 3 and PK4 3.5 times, wider and taller, with fewer problems on a page.
   Loaded after nfpages-*.js. Same page types, with opt.big: the sheet code carries it, so sheets printed before are still
   made again as they were (nfprint.js without opt.big). */
(function () {
  'use strict';
  const NP = window.AwsajNFPrint, K = NP && NP.K; if (!K || !NP.big) return;
  const G = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const F = { PK: 3.5, K: 3, G1: 2.5, G2: 2.5, G3: 2.5, G4: 2, G5: 1 };              // times today's box, both ways
  const T = { PK: 30, K: 28, G1: 25, G2: 25, G3: 24, G4: 19, G5: 13.5 };             // the problem, pt
  const MAX = { PK: 6, K: 8, G1: 12, G2: 12, G3: 12, G4: 18, G5: 30 };               // problems on a page
  const W = g => 6.3 * F[g], H = g => 9.6 * F[g], EM = g => T[g] * .3528, cls = g => 'nb nb' + g;
  const young = picks => G[Math.min(...picks.map(p => Math.max(0, G.indexOf(p.grade))))] || 'G5';   // several grades on one page: the youngest one's boxes

  /* ---- the answer box: one space for each digit, with the point, the colon or the fraction bar printed */
  const FRA = /^(?:(\d+) )?(\d+)\/(\d+)$/, NUM = /^[\d,]+(\.\d+)?$/, TIME = /^\d{1,2}:\d\d$/;
  function box(a, key) {
    const v = String(a), m = FRA.exec(v), d = s => `<span class="db">${s.replace(/,/g, '').split('').map(c => /\d/.test(c) ? `<i>${key ? c : ''}</i>` : `<b class="co">${c}</b>`).join('')}</span>`;
    if (m) return (m[1] ? d(m[1]) : '') + `<span class="fr fb"><b>${d(m[2])}</b><b>${d(m[3])}</b></span>`;
    if (NUM.test(v) || TIME.test(v)) return d(v);
    return `<span class="db t"><i>${key ? K.esc(v) : ''}</i></span>`;
  }
  const digs = v => String(v).replace(/[^\d]/g, '').length;
  function boxW(a, g) {
    const v = String(a), m = FRA.exec(v); if (m) return (m[1] ? digs(m[1]) * W(g) + 5 : 0) + Math.max(digs(m[2]), digs(m[3])) * W(g) + 6;
    if (/^[<>=]$/.test(v)) return H(g) * .8 + 3;
    return NUM.test(v) || TIME.test(v) ? digs(v) * W(g) + (/[.:]/.test(v) ? 2.6 + F[g] : 0) + 3 : wordW(g) + 3;
  }
  const TF = g => ({ PK: 11, K: 10 })[g] || 9;   // one space of a ten frame
  const wordW = g => 12 + 11 * F[g];   // odd or even: one size, so the box does not give the answer away
  const boxH = (a, g) => FRA.test(String(a)) ? 2 * H(g) + 10 : H(g) + 1;
  // the words and numbers of a problem, without its box (mm)
  function textW(f, g) {
    const v = String(f.a), n = FRA.exec(v), dg = n ? Math.max(digs(n[2]), digs(n[3])) : v.replace(/,/g, '').length;
    const b = K.isCmp(f) ? 11.6 : /^[\d,]+$/.test(v) || (n && !n[1]) ? dg * 6.3 + 3.5 : Math.max(11, (/^(odd|even)$/.test(v) ? 4 : v.length) * 3.4 + 4) + 2;
    return Math.max(0, K.width(Object.assign({}, f, { f: null })) - b) * T[g] / 13.5;
  }
  const FRT = /(\d+|□)\/(\d+|□)/g;
  const words = (s, f, key) => K.esc(s).replace(FRT, (m, n, d) => K.frac(n, d).replace('"fr"', '"fr fx"')).replace(/½/g, K.frac(1, 2)).split('□').join(K.isCmp(f) ? K.cmp(f.a, key) : box(f.a, key));
  const NR = 21;   // a problem as wide as its cell moves right, off the round number in the corner
  const pad = (cw, w) => { const m = NR - (cw - w); return m > .3 ? ` style="margin-left:${Math.min(9.5, m).toFixed(1)}mm"` : ''; };
  const z = (s, h) => s < .995 ? `<div style="zoom:${s.toFixed(3)}">${h}</div>` : h;

  /* ---- one problem in a cell cw mm wide: { h: the height it needs, z: how much it had to shrink, html(key) } */
  function fit(f, g, cw) {
    const bw = boxW(f.a, g), bh = boxH(f.a, g), em = EM(g);
    if (f.g && f.g.k === 'frac') return { h: Math.max(26, bh) + 8, z: Math.min(1, (cw - 6) / (49 + bw)), html: key => `<div class="pic side"><div class="svg">${K.gPic(f.g)}</div><div class="h">${box(f.a, key)}</div></div>` };
    if (f.g) {
      const t = f.t.replace(/^[^?]*\?\s*/, ''), n = (f.g.v || []).length + (f.g.c || []).length, ck = f.g.k === 'clock', s = Math.min(1, (cw - 6) / (bw + (/[a-z]/i.test(t) ? em * 1.9 : 0)));
      return { h: (ck ? 42 : 10.5 * Math.ceil(n / 4)) + bh + (ck ? 9 : 14), z: Math.min(s, ck ? 1 : (cw - 5) / (Math.min(4, n) * 19 + 2)), html: key => `<div class="pic gp ${f.g.k}"><div class="svg"${ck ? '' : ` style="width:${Math.min(4, n) * 19 + 2}mm;max-width:100%"`}>${K.gPic(f.g)}</div>${z(s, `<div class="h">${t.split('□').map(K.esc).join(box(f.a, key))}</div>`)}</div>` };
    }
    if (f.p) {   // a drawn picture: 24 mm tall, or as wide as the cell lets it be
      const v = /viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"/.exec(f.p), w0 = 24 * (v ? v[1] / v[2] : 1), w = Math.min(w0, cw - 20, 74);
      return { h: 24 * w / w0 + bh + 11, z: Math.min(1, (cw - 20) / Math.min(w0, 70)), html: key => `<div class="pic"><div class="svg own" style="width:${w.toFixed(1)}mm">${f.p}</div><div class="h">${box(f.a, key)}</div></div>` };
    }
    if (f.d) return { h: 24 + bh + 9, z: Math.min(1, (cw - 20) / (f.d > 6 ? 5 * TF(g) : 26)), html: key => `<div class="pic">${K.dotsHTML(f.d)}<div class="h">${box(f.a, key)}</div></div>` };
    if (f.f === 'bracket' && f.x) { const w = (digs(f.x[0]) + digs(f.x[1])) * em * .6 + 8, s = Math.min(1, (cw - 14) / Math.max(w, bw + digs(f.x[1]) * em * .6 + 3));
      return { h: bh + em * 1.3 + 9, z: s, html: key => z(s, `<div class="nld"><span></span><span class="q">${box(f.a, key)}</span><span class="dv">${K.esc(f.x[1])}</span><span class="dd">${K.esc(f.x[0])}</span></div>`) }; }
    if (f.f === 'bar' && f.x) { const w = Math.max(digs(f.x[0]), digs(f.x[1])) * em * .65 + em * 1.6 + bw + 10, s = Math.min(1, (cw - 8) / w);
      return { h: Math.max(bh, em * 2.4) + 9, z: s, html: key => z(s, `<div class="h"${pad(cw / s, w - 6)}>${K.frac(f.x[0], f.x[1]).replace('"fr"', '"fr fx"')} = ${box(f.a, key)}</div>`) }; }
    const p = K.promptOf(f).trim(), tw = textW(f, g), line = tw + bw, end = p.endsWith('□') && !K.isCmp(f), hasF = /\//.test(p) ? em * 2.5 + 2 : 0, inF = /\/□|□\//.test(p) ? em * 1.4 + 2 : 0, one = Math.max(bh + inF, hasF) + 9;
    const txt = p.replace(/□$/, '').trim().replace(/\?\s*=$/, '?');
    if (line + 12 <= cw) return { h: one, z: 1, line: end, tw, bw, txt, html: key => `<div class="h"${pad(cw, line)}>${words(p, f, key)}</div>` };
    if (end) {   // the box under the problem
      const n = Math.ceil(tw / (cw - 25)), s = Math.min(1, (cw - 7) / bw), lh = hasF ? hasF : em * 1.25;
      return { h: n * lh + bh * s + (n > 1 ? 9 : 7), z: s, html: key => `<div class="h two"><span${n > 1 ? ` style="max-width:${(cw - 22).toFixed(1)}mm"` : ''}>${words(txt, f, key)}</span>${z(s, box(f.a, key))}</div>` };
    }
    const s = Math.min(1, (cw - 17) / line); if (s >= .8) return { h: one, z: s, html: key => z(s, `<div class="h"${pad(cw / s, line)}>${words(p, f, key)}</div>`) };
    const q = Math.min(1, (cw - 20) / bw), n = Math.ceil((line * q + bw * q * .4) / (cw - 24));   // a long sentence with the box inside it
    return { h: bh * q + 3 + (n - 1) * Math.max(em * 1.35, hasF) * q + 9, z: q, html: key => z(q, `<div class="h long" style="max-width:${((cw - 20) / q).toFixed(1)}mm">${words(p, f, key)}</div>`) };
  }

  /* ---- how many columns: the number that holds the most problems, up to the grade's limit */
  function shape(fs, g, space, max) {
    let best = null;
    for (const cols of g === 'G5' ? [2, 3, 4, 1] : [2, 3, 1]) {
      const cw = 186 / cols, q = fs.map(f => fit(f, g, cw)), bad = q.filter(x => x.z < .8).length / fs.length; if (bad > .1 && cols > 1) continue;
      if (g === 'G5' && cols > 2 && q.filter(x => x.h > 21).length > fs.length * .3) continue;
      const mean = q.reduce((t, x) => t + x.h, 0) / q.length, hi = q.map(x => x.h).sort((a, b) => a - b)[Math.floor((q.length - 1) * .9)];
      const n = Math.min(max, cols * Math.max(1, Math.floor(space / ((mean + hi) / 2))));
      if (!best || n > best.n) best = { cols, cw, n, hi, max: Math.max(...q.map(x => x.h)) };
    }
    return best;
  }
  // rows from a list, each as tall as its tallest problem; problems of one height stand together, so no row wastes room
  function rowsOf(list, g, cols, cw, space, max) {
    const q = list.map(f => ({ f, x: fit(f, g, cw) })), rows = []; let sum = 0, n = 0;
    while (q.length && n < max) {
      const row = [q.shift()];
      while (row.length < cols && q.length) { let j = 0, c = Infinity; q.slice(0, 8).forEach((y, i) => { const e = Math.abs(y.x.h - row[0].x.h) > 4 ? 50 + i : i; if (e < c) { c = e; j = i; } }); row.push(q.splice(j, 1)[0]); }
      const h = Math.max(...row.map(y => y.x.h)); if (sum + h > space && rows.length) { if (h < 40) break; continue; }
      rows.push({ row, h }); sum += h; n += row.length;
    }
    if (rows.length > 1 && rows[rows.length - 1].row.length < cols && list.length >= max) rows.pop();
    return rows;
  }
  // the next set of a packet: the same places, new numbers (the fact least used on this sheet, then on the days before)
  function twin(shp, pools, g, cw, r, avoid) {
    const was = new Map(); avoid.forEach(k => was.set(k, (was.get(k) || 0) + 1)); let last = null;
    const P = pools.map(p => K.shuffle(p, r));
    return shp.map(o => ({ h: o.h, row: o.ks.map(k => {
      let best = null, low = Infinity; for (const f of P[k] || P[0]) { const x = fit(f, g, cw), key = K.keyOf(f); if (K.uses(key) >= K.REP) continue; const c = (x.h > o.h + .5 ? 1e6 : 0) + K.uses(key) * 1e4 + (last && last.a === f.a ? 500 : 0) + (last && K.keyOf(last) === key ? 1e5 : 0) + (was.get(key) || 0) * 50 + Math.abs(x.h - o.h); if (c < low) { low = c; best = { f, x }; } }
      if (!best || low >= 1e6) return null; K.use(K.keyOf(best.f)); last = best.f; return best;
    }).filter(Boolean) })).filter(o => o.row.length);
  }
  const shapeOf = rows => rows.map(o => ({ h: o.h, ks: o.row.map(y => y.f.k || 0) }));
  // the grid of a set of rows; one-line problems stand in line: the = signs and the boxes under each other
  function gridOf(rows, g, cols, from, space, key, more) {
    const L = rows.flatMap(o => o.row).filter(y => y.x.line), pw = Math.max(0, ...L.map(y => y.x.tw)) + 1, bw = Math.max(0, ...L.map(y => y.x.bw)) + 1, al = L.length > 2 && pw + bw + 12 <= 186 / cols;
    const sum = rows.reduce((t, o) => t + o.h, 0), k = Math.min(1.6, space / sum); let n = from;
    const cells = rows.flatMap(o => o.row.map(y => K.cell(++n, y.x.line && al ? `<div class="h al"${pad(186 / cols, pw + bw + 1.5)}><span style="width:${pw.toFixed(1)}mm">${words(y.x.txt, y.f, key)}</span><span style="width:${bw.toFixed(1)}mm">${box(y.f.a, key)}</span></div>` : y.x.html(key))));
    return K.grid(cols, cells, rows.map(o => k >= 1.6 ? o.h * 1.6 : o.h + 'fr'), cls(g) + (more || ''), false);
  }

  /* ---- words on the page */
  const short = t => { const s = t.replace(/\s*\([^()]*\)\s*$/, ''); return s.length > 5 ? s : t; };
  const ttl = ctx => ctx.one ? (/^Level \d+$/.test(ctx.names[0]) ? 'Fluency facts' : short(ctx.names[0])) : 'Mixed review';
  // a long title or many skill names take a line of their own
  const room = (picks, opt, space) => { const n = picks.map(p => p.name), t = n.length === 1 ? short(n[0]) : ''; return space - (t.length > 34 ? 8 : 0) - (n.length > 1 && n.join('').length > 58 ? 8 : 0); };
  function write(list) {
    if (list.every(f => f.p || f.d)) return 'Count. Write the number.';
    if (list.every(f => /^(odd|even)$/.test(f.a))) return 'Write odd or even in each box.';
    if (list.every(K.isCmp)) return 'Write &lt;, &gt; or = in each circle.';
    if (list.every(f => f.g && f.g.k === 'clock')) return 'Look at the clock. Write the time.';
    if (list.some(K.isCmp)) return 'Solve. Write each answer.';
    return 'Write one digit in each box.';
  }
  const head = (ctx, list, t, tag) => ({ title: t || ttl(ctx), instr: write(list) + ctx.go, foot: ctx.one ? ctx.names[0] : 'Mixed review', tags: (tag ? [tag] : []).concat(ctx.tags) });
  const poolsOf = (picks, ok) => picks.map(p => (p.facts || []).filter(ok || (() => true))).filter(p => p.length);
  const NONE = { ok: false, why: 'Pick a skill first.' };

  /* ---- Practice sheet */
  NP.big('across', {
    plan(picks, opt) {
      const fs = picks.flatMap(p => p.facts || []); if (!fs.length) return NONE;
      const g = young(picks), sp = room(picks, opt, K.BODY - K.xH('across', opt)), s = shape(fs, g, sp, MAX[g]);
      return Object.assign({ ok: true, g, sp }, s, { n: Math.min(s.n, K.capOf(fs)) });
    },
    build(ctx) {
      const pl = ctx.pl, pools = poolsOf(ctx.picks); let rows;
      if (ctx.opt.shape) rows = twin(ctx.opt.shape, pools, pl.g, pl.cw, ctx.r, ctx.avoid);
      else { let L = K.draw(pools, MAX[pl.g], ctx.r, ctx.avoid); if (pools.length > 1) L = K.shuffle(L, ctx.r); rows = rowsOf(K.parted(L), pl.g, pl.cols, pl.cw, pl.sp, MAX[pl.g]); }
      const list = rows.flatMap(o => o.row.map(y => y.f));
      return { o: head(ctx, list), used: list, shape: shapeOf(rows), mk: key => gridOf(rows, pl.g, pl.cols, 0, pl.sp, key) };
    },
  });

  /* ---- By skill: a band for each pick, each with the boxes of its own grade */
  // the parts of one page: rows are added in turn while they fit
  function bands(P, sp0, most) {
    const sp = sp0 - P.length * 11.5, S = P.map(p => { const g = G.includes(p.grade) ? p.grade : 'G5', s = shape(p.facts, g, sp, MAX[g]); return Object.assign({ g, p, rows: 1, top: Math.ceil(Math.min(K.capOf(p.facts), MAX[g]) / s.cols) }, s, { h: s.max }); });
    const sum = () => S.reduce((t, s) => t + s.rows * s.h, 0); if (sum() > sp) return null;
    for (let grew = true; grew;) { grew = false; for (const s of S) { s.rows++; if (s.rows > s.top || sum() > sp || S.reduce((t, x) => t + x.rows * x.cols, 0) > most) s.rows--; else grew = true; } }
    return { S, sp };
  }
  NP.big('sections', {
    plan(picks, opt) {
      const P = picks.filter(p => (p.facts || []).length); if (P.length < 2) return { ok: false, why: 'Needs two or more skills.' };
      const sp = room(picks, opt, K.BODY - K.xH('sections', opt)), most = MAX[young(P)] + 6;
      for (let n = 1; n <= 3; n++) {   // too many skills for one page: two pages, or three
        const per = Math.ceil(P.length / n), pages = []; for (let i = 0; i < P.length; i += per) pages.push(bands(P.slice(i, i + per), sp, most));
        if (pages.every(Boolean)) return { ok: true, pages, n: pages.reduce((t, q) => t + q.S.reduce((a, s) => a + s.rows * s.cols, 0), 0) };
      }
      return { ok: false, why: 'These skills are too big to share a page. Take one out, or print a page for each skill.' };
    },
    build(ctx) {
      const pl = ctx.pl; let at = 0, k0 = 0;
      const pages = pl.pages.map(q => { const from0 = at, parts = q.S.map(s => { const f = [s.p.facts], from = at, i = k0++;
        const rows = ctx.opt.shape ? twin(ctx.opt.shape[i], f, s.g, s.cw, ctx.r, ctx.avoid) : rowsOf(K.draw(f, s.rows * s.cols, ctx.r, ctx.avoid), s.g, s.cols, s.cw, s.rows * s.h + .1, s.rows * s.cols);
        const list = rows.flatMap(o => o.row.map(y => y.f)); at += list.length; return { s, rows, list, from, name: s.p.name, hint: s.p.hint, L: 'ABCDEF'[i], h: rows.reduce((t, o) => t + o.h, 0) }; });
        return { sp: q.sp, parts, n: at - from0, h: parts.reduce((t, p) => t + p.h, 0) }; });
      const all = pages.flatMap(q => q.parts), list = all.flatMap(p => p.list), byS = all.every(p => p.hint), many = pages.length > 1;
      const o = { title: byS ? 'Strategy sections' : 'By skill', instr: (byS ? 'Read the example at the top. Then use it.' : 'Do one part at a time.') + ctx.go, foot: 'By skill', tags: ctx.tags, npages: pages.length };
      const body = (q, key) => { const k = Math.min(1.6, q.sp / q.h); return q.parts.map(p => K.sec(p.L, p.name, p.hint || write(p.list).replace('&lt;', '<').replace('&gt;', '>'), p.list.length, k >= 1.6 ? 0 : p.h + 9, gridOf(p.rows, p.s.g, p.s.cols, p.from, k >= 1.6 ? 1e4 : p.h, key, ' insec'))).join(''); };
      return { o, used: list, raw: many, shape: all.map(p => shapeOf(p.rows)), secs: all.map(p => ({ L: p.L, name: p.name, from: p.from, to: p.from + p.list.length })),
        mk: key => !many ? body(pages[0], key) : pages.map((q, i) => K.sheet(Object.assign({}, o, { pg: o.pg + i, total: q.n, time: ctx.time, tags: o.tags.concat('Page ' + (i + 1) + ' of ' + pages.length) }), ctx.sprint + body(q, key), key)).join('') };
    },
  });

  /* ---- Stacked: numbers one above the other, a box for each digit of the answer */
  const VLEN = f => { const m = K.VERT.exec(f.t); return Math.max(digs(m[1]), digs(m[3]), digs(f.a)); };
  function vert(f, g, key, s) {
    const m = K.VERT.exec(f.t), k = VLEN(f), r = v => { const d = v.replace(/,/g, '').split(''); return '<b></b>'.repeat(k - d.length) + d.map(x => `<b>${x}</b>`).join(''); };
    return z(s, `<div class="nst" style="--k:${k}"><b></b>${r(m[1])}<b class="op">${m[2]}</b>${r(m[3])}<span class="rule"></span><span class="an">${box(f.a, key)}</span></div>`);
  }
  NP.big('stacked', {
    plan(picks, opt) {
      const v = poolsOf(picks, K.isVert).flat(), g = young(picks); if (/^(PK|K)$/.test(g)) return { ok: false, why: 'Stacked numbers start in Grade 1.' };
      if (new Set(v.map(K.keyOf)).size < 3) return { ok: false, why: 'Needs problems like 34 + 25 or 6 × 4. This skill has too few.' };
      const sp = room(picks, opt, K.BODY - K.xH('stacked', opt)), len = v.map(VLEN).sort((a, b) => a - b)[Math.floor((v.length - 1) * .95)], need = W(g) * len + 16;
      const cols = Math.max(1, Math.min(g === 'G5' ? 5 : 4, Math.floor(186 / need))), h = H(g) + 2 * ((T[g] + 2) * .3528 + 1.4) + 12, rows = Math.min(Math.floor(sp / h), Math.ceil(MAX[g] / cols));
      return { ok: true, g, sp, cols, h, n: Math.min(rows * cols, MAX[g], K.capOf(v)) };
    },
    build(ctx) {
      const pl = ctx.pl, list = K.draw(poolsOf(ctx.picks, K.isVert), pl.n, ctx.r, ctx.avoid, ctx.opt.order), rows = Math.ceil(list.length / pl.cols), cw = 186 / pl.cols, two = new Set(list.map(f => K.VERT.exec(f.t)[2])).size > 1;
      const o = head(ctx, list, ctx.one && !/^Level \d+$/.test(ctx.names[0]) ? '' : 'Stacked facts', 'Stacked'); o.instr = (two ? 'Look at the sign. ' : '') + 'Write one digit in each box.' + ctx.go;
      return { o, used: list, mk: key => K.grid(pl.cols, list.map((f, i) => K.cell(i + 1, vert(f, pl.g, key, Math.min(1, (cw - 5) / (VLEN(f) * W(pl.g) + 12))))), Array(rows).fill(Math.min(pl.sp / rows, pl.h * 1.6)), cls(pl.g), false) };
    },
  });

  /* ---- Room to work: the problem, its box, and squares */
  const size = f => Math.max(...((f.t + ' ' + f.a).match(/\d[\d,]*(\.\d+)?/g) || ['0']).map(s => +s.replace(/,/g, '')));
  const jot = f => !f.g && !f.p && !f.d && f.f !== 'bracket' && !K.isCmp(f) && !/^(odd|even)$/.test(f.a);
  NP.big('eight', {
    plan(picks, opt) {
      const g = young(picks); if (/^(PK|K)$/.test(g)) return { ok: false, why: 'Written work starts in Grade 1.' };
      const pools = poolsOf(picks, f => jot(f) && fit(f, g, 93).z >= .8 && fit(f, g, 93).h < H(g) * 1.4 + 14).map(p => p.slice().sort((a, b) => size(b) - size(a)).slice(0, Math.max(8, Math.ceil(p.length / 2))));
      const n = { G4: 6, G5: 8 }[g] || 4; if (new Set(pools.flat().map(K.keyOf)).size < 3) return { ok: false, why: 'Needs problems with some work to show. This skill has too few.' };
      return { ok: true, g, pools, sp: room(picks, opt, K.BODY - K.xH('eight', opt)), n: Math.min(n, K.capOf(pools.flat())) };
    },
    build(ctx) {
      const pl = ctx.pl, list = K.draw(pl.pools, pl.n, ctx.r, ctx.avoid, ctx.opt.order), X = list.map(f => fit(f, pl.g, 93)), top = Math.max(...X.map(x => x.h)) - 1, rows = Math.ceil(list.length / 2);
      const o = head(ctx, list, '', 'Room to work'); o.instr = 'Show your work in the squares. ' + write(list);
      return { o, used: list, mk: key => K.grid(2, list.map((f, i) => K.cell(i + 1, `<div class="ntop" style="height:${top.toFixed(1)}mm">${X[i].html(key)}</div><div class="nwk" style="top:${(top + 1).toFixed(1)}mm"></div>`)), Array(rows).fill('1fr'), cls(pl.g), false) };
    },
  });

  /* ---- Homework: two copies on a page, to cut apart */
  const CUT = '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2 20 20M8.2 15.8 20 4"/></svg>';
  NP.big('hwhalf', {
    plan(picks, opt) {
      const g = young(picks), sp = (opt.fold ? 76 : 88) - (picks.length === 1 && short(picks[0].name).length > 38 ? 6 : 0), fs0 = picks.flatMap(p => p.facts || []); if (!fs0.length) return NONE;
      const s = shape(fs0, g, sp, { PK: 2, K: 4, G4: 6, G5: 12 }[g] || 4), ok = f => fit(f, g, s.cw).h <= sp;
      const pools = poolsOf(picks, ok); if (new Set(pools.flat().map(K.keyOf)).size < 3) return { ok: false, why: 'These problems are too big for half a page.' };
      return Object.assign({ ok: true, g, sp, pools }, s, { n: Math.min(s.n, K.capOf(pools.flat())) });
    },
    build(ctx) {
      const pl = ctx.pl, rows = ctx.opt.shape ? twin(ctx.opt.shape, pl.pools, pl.g, pl.cw, ctx.r, ctx.avoid) : rowsOf(K.draw(pl.pools, pl.n + 4, ctx.r, ctx.avoid), pl.g, pl.cols, pl.cw, pl.sp, pl.n), list = rows.flatMap(o => o.row.map(y => y.f));
      const t = ttl(ctx), o = { title: t === 'Mixed review' || t === 'Fluency facts' ? 'Homework' : 'Homework: ' + t, instr: write(list), foot: 'Homework', time: '', tags: ctx.tags.filter(x => /Level|^Set |day$|^Day /.test(x)) };
      if (o.title.length > 38) o.title = t;
      const half = key => `<div class="half nhf">${K.head(o, key)}${gridOf(rows, pl.g, pl.cols, 0, pl.sp, key)}${ctx.opt.fold && !key ? `<div class="fold"><span class="fl">Fold this strip under, then check your answers</span><div class="fa">${list.map((f, i) => `<span><b>${i + 1}</b> ${K.esc(f.a)}</span>`).join('')}</div></div>` : ''}<div class="adult"><div>${key ? '' : 'An adult at home saw this: <i class="ln"></i>'}</div><span>Number Fluency · code ${K.esc(o.code)}${key ? ' · answer key' : ''}</span></div></div>`;
      return { o, used: list, shape: shapeOf(rows), raw: true, sprint: '', mk: key => `<section class="sheet halves${key ? ' key' : ''}">${half(key)}<div class="cut"><i>${CUT}</i>cut here · 2 students for each page</div>${half(key)}</section>` };
    },
  });

  /* ---- With pictures: a band for each kind of picture */
  NP.big('pics', {
    not5: true,
    plan(picks, opt) {
      const p0 = NP.plan('pics', picks, Object.assign({}, opt, { big: false })); if (!p0.ok) return p0;
      const g = young(picks), sp = room(picks, opt, K.BODY - K.xH('pics', opt)), h = 26 + H(g) + 10, kinds = p0.kinds.slice(0, Math.max(1, Math.min(3, Math.floor(sp / (h + 11.5)))));
      const cap = kinds.map(k => Math.ceil(K.capOf(p0.by[k[0]]) / 2)), rows = kinds.map(() => 1), sum = () => rows.reduce((t, x) => t + x * h, 0) + rows.length * 11.5;
      for (let grew = true; grew;) { grew = false; for (let i = 0; i < rows.length; i++) { rows[i]++; if (rows[i] > cap[i] || sum() > sp || rows.reduce((a, b) => a + b, 0) * 2 > MAX[g]) rows[i]--; else grew = true; } }
      return { ok: true, g, sp, h, kinds, rows, by: p0.by, n: kinds.reduce((t, k, i) => t + Math.min(rows[i] * 2, K.capOf(p0.by[k[0]])), 0) };
    },
    build(ctx) {
      const pl = ctx.pl; let at = 0;
      const parts = pl.kinds.map((k, i) => { const list = K.draw([pl.by[k[0]]], pl.rows[i] * 2, ctx.r, ctx.avoid), from = at; at += list.length; return { k, list, from, rows: Math.max(1, Math.ceil(list.length / 2)), L: 'ABC'[i] }; });
      const one = (f, key) => { if (f.kind === 'count') return fit(f, pl.g, 93).html(key); const t = f.kind === 'double' && /^Double/.test(f.t) ? f.t.replace(/^Double (\d+)$/, '$1 + $1') : f.t; return `<div class="pic">${K.picture(f, f.kind)}<div class="h">${words(K.promptOf(Object.assign({}, f, { t })), f, key)}</div></div>`; };
      return { o: { title: 'Picture facts', instr: 'Look at the picture. Then write the number.' + ctx.go, foot: 'Picture facts', tags: ctx.tags }, used: parts.flatMap(p => p.list), secs: parts.map(p => ({ L: p.L, name: p.k[1], from: p.from, to: p.from + p.list.length })),
        mk: key => parts.map(p => K.sec(p.L, p.k[1], p.k[2], p.list.length, p.rows * pl.h + 9, K.grid(2, p.list.map((f, j) => K.cell(p.from + j + 1, one(f, key))), Array(p.rows).fill('1fr'), cls(pl.g) + ' insec', false))).join('') };
    },
  });

  /* ---- Division three ways */
  const WAYS = [['A', 'With the ÷ sign', 'Divide.'], ['B', 'With the bracket', 'Write the answer on top.'], ['C', 'With the fraction bar', 'The bar means divide.']];
  const way = (x, j) => Object.assign({ t: x[0] + ' ÷ ' + x[1], a: x[2] }, j ? { f: j === 1 ? 'bracket' : 'bar', x: [x[0], x[1]] } : {});
  NP.big('div3', {
    not5: true,
    plan(picks, opt) {
      const p0 = NP.plan('div3', picks, Object.assign({}, opt, { big: false })); if (!p0.ok) return p0;
      const g = young(picks), sp = room(picks, opt, K.BODY - K.xH('div3', opt)) - 34.5;
      for (const cols of [3, 2]) {
        const cw = 186 / cols, div = p0.div.filter(x => [0, 1, 2].every(j => fit(way(x, j), g, cw).z >= .85)); if (div.length < p0.div.length * .8 || div.length < 3) continue;
        const h = [0, 1, 2].map(j => Math.max(...div.map(x => fit(way(x, j), g, cw).h))), rows = [1, 1, 1], sum = () => h.reduce((t, x, j) => t + x * rows[j], 0); if (sum() > sp) continue;
        const cap = Math.floor(K.capOf(div.map(x => way(x, 0))) / cols);
        for (let grew = true; grew;) { grew = false; for (let j = 0; j < 3; j++) { rows[j]++; if (sum() > sp || rows[0] + rows[1] + rows[2] > cap || (rows[0] + rows[1] + rows[2]) * cols > MAX[g] + 6) rows[j]--; else grew = true; } }
        return { ok: true, g, cols, cw, div, h, rows, n: cols * (rows[0] + rows[1] + rows[2]) };
      }
      return { ok: false, why: 'These numbers are too long for three ways on one page with big boxes.' };
    },
    build(ctx) {
      const pl = ctx.pl, L = K.draw([pl.div.map(x => Object.assign(way(x, 0), { x0: x }))], pl.n, ctx.r, ctx.avoid); let at = 0;
      const parts = WAYS.map((w, j) => { const list = L.slice(at, at + pl.rows[j] * pl.cols).map(f => way(f.x0, j)), from = at; at += list.length; return { w, j, list, from }; }).filter(p => p.list.length);
      return { o: { title: 'Division three ways', instr: 'Every problem is a division. It can be written three ways.' + ctx.go, foot: 'Division three ways', tags: ctx.tags }, used: parts.flatMap(p => p.list), secs: parts.map(p => ({ L: p.w[0], name: p.w[1], from: p.from, to: p.from + p.list.length })),
        mk: key => parts.map(p => { const r = Math.ceil(p.list.length / pl.cols); return K.sec(p.w[0], p.w[1], p.w[2], p.list.length, r * pl.h[p.j] + 9, K.grid(pl.cols, p.list.map((f, i) => K.cell(p.from + i + 1, fit(f, pl.g, pl.cw).html(key))), Array(r).fill('1fr'), cls(pl.g) + ' insec', false)); }).join('') };
    },
  });

  /* ---- Ladder: easiest at the bottom */
  NP.big('ladder20', {
    not5: true,
    plan(picks, opt) {
      const g = young(picks); if (/^(PK|K)$/.test(g)) return { ok: false, why: 'Ladders start in Grade 1.' };
      const sp = room(picks, opt, K.BODY - K.xH('ladder20', opt)) - 8, half = Math.floor(sp / (H(g) + 11)), rh = sp / half;
      const pools = poolsOf(picks, f => { if (f.g || f.p || f.d || f.f === 'bracket') return false; const x = fit(f, g, 82); return x.z >= .85 && x.h <= rh; });
      const cap = new Set(pools.flat().map(K.keyOf)).size; if (cap < 6) return { ok: false, why: 'Needs 6 or more short problems.' };
      const n = Math.min(half * 2, cap); return { ok: true, g, pools, n, half: Math.ceil(n / 2) };
    },
    build(ctx) {
      const pl = ctx.pl, L = K.draw(pl.pools, pl.n, ctx.r, ctx.avoid, ctx.opt.order).map((f, j) => ({ f, j })).sort((a, b) => (ctx.picks[a.f.k] ? ctx.picks[a.f.k].level || 0 : 0) - (ctx.picks[b.f.k] ? ctx.picks[b.f.k].level || 0 : 0) || size(a.f) - size(b.f) || a.j - b.j).map(x => x.f), h = pl.half;
      const col = (from, key) => `<div class="lcol">${L.slice(from, from + h).map((f, i) => `<div class="rung"><b class="n">${from + i + 1}</b>${fit(f, pl.g, 82).html(key)}</div>`).join('')}</div>`;
      return { o: { title: 'Ladder: ' + L.length + ' steps', instr: 'Start at step 1 at the bottom and climb.', foot: 'Ladder: ' + L.length + ' steps', tags: ctx.tags }, used: L,
        mk: key => `<div class="ladder ${cls(pl.g)}"><div class="lwrap"><div class="lcap">Steps 1 to ${Math.min(h, L.length)} <small>start at the bottom</small></div>${col(0, key)}</div>${L.length > h ? `<div class="lwrap"><div class="lcap">Steps ${h + 1} to ${L.length} <small>then climb here</small></div>${col(h, key)}</div>` : ''}</div>` };
    },
  });

  /* ---- Four-box cards to cut out */
  NP.big('fourcards', {
    not5: true,
    plan(picks, opt) {
      const g = young(picks), across = 1, cards = 2, cw = (186 / across - 8) / 2;
      const P = picks.map(p => Object.assign({}, p, { pool: (p.facts || []).filter(f => { if (f.g || f.p || f.d || f.f) return false; const x = fit(f, g, cw); return x.z >= .85 && x.h <= 43; }) })).filter(p => new Set(p.pool.map(K.keyOf)).size >= 4);
      if (!P.length) return { ok: false, why: 'Needs 4 or more short problems written in numbers.' };
      const n = Math.max(1, Math.min(cards, Math.floor(K.capOf(P.flatMap(p => p.pool)) / 4))); return { ok: true, g, across, cards: n, cw, P, n: n * 4 };
    },
    build(ctx) {
      const pl = ctx.pl, C = Array.from({ length: pl.cards }, (_, c) => { const p = pl.P[c % pl.P.length]; return { p, list: [] }; });
      C.forEach(c => { for (let t = 0; c.list.length < 4 && t < 40; t++) { const [f] = K.draw([c.p.pool], 1, ctx.r, ctx.avoid.concat(C.flatMap(x => x.list.map(K.keyOf)))); if (!f) break; if (!c.list.some(x => K.keyOf(x) === K.keyOf(f))) c.list.push(f); } });
      const ok = C.filter(c => c.list.length === 4), CK = NP.chainKit; if (!ok.length) return null;
      const card = (c, i, key) => `<div class="nbfc"><div class="nbfh"><b>${i + 1}</b><span>${K.esc(/^Level \d+$/.test(c.p.name) ? 'Four facts' : short(c.p.name))}</span>${CK.lvTag(c.p) ? `<em>${CK.lvTag(c.p)}</em>` : ''}</div><div class="nbfn">Name: <i class="ln"></i><span class="sc"><u>${key ? 4 : ''}</u> / 4</span></div>${K.grid(2, c.list.map((f, j) => K.cell(j + 1, fit(f, pl.g, pl.cw).html(key))), ['1fr', '1fr'], cls(pl.g), false)}</div>`;
      const o = { title: 'Four-box cards', instr: 'Cut on the dashed lines. One card for each student.', foot: 'Four-box cards', tags: [ok.length + (ok.length > 1 ? ' cards' : ' card') + ' to cut out'].concat(ctx.tags) };
      return { o, raw: true, used: ok.flatMap(c => c.list), secs: ok.map((c, i) => ({ L: String(i + 1), name: 'Card ' + (i + 1), from: i * 4, to: i * 4 + 4 })),
        mk: key => K.sheet(Object.assign({}, o, { total: 4 }), `<div class="nbfb" style="grid-template-columns:repeat(${pl.across},minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr))">${ok.map((c, i) => card(c, i, key)).join('')}</div>`, key).replace('<section class="sheet', '<section class="sheet nbcards') };
    },
  });

  /* ---- Number chains: five steps, one wide box after each */
  NP.big('chains', {
    not5: true,
    plan(picks, opt) {
      const CK = NP.chainKit, g = young(picks), all = picks.flatMap(p => p.facts || []); if (/^(PK|K)$/.test(g)) return { ok: false, why: 'Chains start in Grade 1.' };
      const S = CK.stepsOf(all), len = 5; if (!CK.hasSteps(S)) return { ok: false, why: 'Needs whole-number facts like 7 + 5, 6 × 4, double or half.' };
      const sw = Math.max(20, digs(S.max) * W(g) * .8 + 4), aw = 14 + 2.6 * Math.min(6, digs(S.max) + 1), per = Math.min(5, Math.floor(160 / (sw + aw))); if (per < 1) return { ok: false, why: 'These numbers are too long for a chain with big boxes.' };
      const rows = Math.ceil(len / per), h = 9 + rows * (H(g) + 7) + 3.5, C = Math.min(3, Math.floor(K.BODY / h)); if (!C) return { ok: false, why: 'These numbers are too long for a chain with big boxes.' };
      const cnt = new Map(); for (let k = 0; k < C; k++) if (!tryC(all, len, k, cnt)) return { ok: false, why: 'These facts do not make a chain with only their own signs and numbers.' };
      return { ok: true, g, len, sw, aw, per, C, h, all, n: C * len };
    },
    build(ctx) {
      const pl = ctx.pl, CK = NP.chainKit, one = key0 => { const cnt = new Map(), L = []; for (let k = 0; k < pl.C; k++) { const c = key0 ? tryC(pl.all, pl.len, k, cnt) : NP.chainFor(pl.all, pl.len, ctx.r, cnt) || tryC(pl.all, pl.len, k, cnt); if (!c) return null; L.push(c); } return L; };
      const C = one(false) || one(true); if (!C) return null; const used = [], secs = [];
      C.forEach((c, i) => { let v = c.start; secs.push({ L: 'ABC'[i], name: 'Chain ' + 'ABC'[i], from: used.length, to: used.length + pl.len }); c.steps.forEach(s => { used.push({ t: CK.stepT(v, s), a: CK.fmt(s.x) }); v = s.x; }); });
      const st = (s, i, key) => `<div class="nbst ncs"><span class="nca" style="width:${pl.aw.toFixed(1)}mm"><b>${K.esc(CK.opText(s))}</b><i></i></span><span class="ncb${i === pl.len - 1 ? ' end' : ''}" style="width:${pl.sw.toFixed(1)}mm">${key ? CK.fmt(s.x) : ''}</span></div>`;
      return { o: { title: 'Number chains', instr: 'Start at the circle. Each answer starts the next step.', foot: 'Number chains · ' + pl.len + ' steps', tags: ctx.tags }, used, secs, sprint: '',
        mk: key => `<div class="nbch ${cls(pl.g)}">${C.map((c, i) => `<div class="nbc" style="flex:0 1 ${Math.min(224 / pl.C - 4, pl.h * 1.35).toFixed(1)}mm"><div class="nbchh"><b>Chain ${'ABC'[i]}</b><span>${K.esc(CK.opsLine(c.steps))}</span><span class="sc"><u>${key ? pl.len : ''}</u> / ${pl.len}</span></div><div class="ncr"><span class="nbstart${CK.fmt(c.start).length > 4 ? ' lg' : ''}"><small>Start</small>${CK.fmt(c.start)}</span><div class="ncf" style="grid-template-columns:repeat(${pl.per},auto)">${c.steps.map((s, j) => st(s, j, key)).join('')}</div></div></div>`).join('')}</div>` };
    },
  });
  // fixed seeds, so the plan and the page find the same chains
  function tryC(all, len, k, cnt) { let c = null; for (let t = 0; !c && t < 25; t++) c = NP.chainFor(all, len, K.rng(t * 7919 + k * 131 + len), cnt); return c; }

  /* ---- sizes: every grade's own class, so one page can hold two grades */
  NP.css(G.map(g => { const w = W(g), h = H(g), d = 15 + 13 * (F[g] - 1), c = h * .8, tf = TF(g), s = '.nb' + g; return `
${s} .db i{width:${w}mm;height:${h}mm;font:700 ${d}pt/${h - .4}mm Andika}${s} .db b.co{font:700 ${d}pt/${h - .4}mm Andika;padding:0 ${(.4 + F[g] * .15).toFixed(2)}mm}${s} .db.t{min-width:${wordW(g)}mm}${s} .db.t i{width:auto}
${s} .cmp{width:${c}mm;height:${c}mm;font:700 ${d}pt/${c - 1}mm Andika}${s} .h{font-size:${T[g]}pt}${s} .nst{grid-template-columns:9mm repeat(var(--k),${w}mm);font-size:${T[g] + 2}pt}${s} .nld{font-size:${T[g]}pt}
${s} .tf{grid-template-columns:repeat(5,${tf}mm)}${s} .tf i{width:${tf}mm;height:${tf}mm}${s}.ladder .rung .h,.nbfc .g${s} .h{font-size:${T[g] * .92}pt}.nbfc .g${s} .h .db i{width:${w}mm;height:${h}mm;font:700 ${d}pt/${h - .4}mm Andika}.nbfc .g${s} .cmp{width:${c}mm;height:${c}mm;font:700 ${d}pt/${c - 1}mm Andika}${s} .ncb{height:${h}mm;font:700 ${d}pt/${h - 1}mm Andika}${s} .nwk{background-size:${Math.min(w, 10.5)}mm ${Math.min(w, 10.5)}mm}`; }).join('') + `
.nb .db{border-width:2.2px}.nbG5 .db{border-width:2px}.nb .h{padding:2mm 0 0;line-height:1.2}.nb .h.al{display:flex;align-items:center;gap:1.5mm}.nb .h.al span:first-child{text-align:right}.nb .h.al>span:last-child{text-align:left}.nb .h.al .db{margin:0}
.nb .h.two{display:flex;flex-direction:column;align-items:center;gap:1.6mm;padding-top:1.5mm}.nb .h.two>span{white-space:normal;text-wrap:balance}.nb .h.two .db{margin:0}.nb .h.long{white-space:normal;line-height:1.3;padding-top:3mm}
.nb .n{width:8.2mm;height:8.2mm;font-size:12pt;line-height:8.2mm}.nbG5 .n{width:7mm;height:7mm;font-size:10pt;line-height:7mm}
.nb .pic{padding-top:2mm;gap:2.4mm;box-sizing:border-box}.nb .pic .svg{max-width:calc(100% - 19mm);display:flex;justify-content:center}.nb .pic .h{padding:0}.nb .pic .svg svg{height:24mm;max-width:100%}.nb .pic .svg.own svg{width:100%!important;height:auto!important;max-width:none}.nb .dice{grid-template-columns:repeat(3,5.4mm);gap:1.2mm;padding:1.8mm}.nb .dice i{width:5.4mm;height:5.4mm}
.nb .pic.side{flex-direction:row;gap:7mm}.nb .pic.side .svg svg{height:26mm;width:auto;max-width:42mm}.nb .pic.side .svg svg.bar{height:auto;width:42mm}.nb .pic.gp.clock .svg svg{width:42mm;height:42mm;max-width:none}.nb .pic.gp.money{flex-direction:column;gap:2.4mm;padding-top:8mm}.nb .pic.gp.money .svg{max-width:100%}
.nb .fr.fb b{padding:.8mm 1mm}.nst{display:grid;justify-items:center;align-items:center;line-height:1;margin-top:1.5mm}.nst b{font-weight:400;padding:.7mm 0}.nst .op{font-weight:700}.nst .rule{grid-column:1/-1;width:100%;border-top:2.6px solid var(--ink);margin:.6mm 0 1.6mm}.nst .an{grid-column:2/-1;justify-self:end}.nst .db{margin-right:-.6mm}
.nld{display:grid;grid-template-columns:auto auto;align-items:center;padding:2mm 0 0 6mm}.nld .q{justify-self:end;margin-bottom:1.2mm;line-height:0}.nld .dv{padding-right:1.8mm}.nld .dd{border-top:2.4px solid var(--ink);border-left:2.4px solid var(--ink);border-radius:0 0 0 2.5mm/0 0 0 6mm;padding:.6mm 1.5mm 0 2.6mm;text-align:right}
.ntop{align-self:flex-start;display:flex;align-items:center;justify-content:center;width:100%}.nwk{position:absolute;left:3mm;right:3mm;bottom:3mm;border:1px solid #C9D6EA;background-image:linear-gradient(#C9D6EA .8px,transparent .8px),linear-gradient(90deg,#C9D6EA .8px,transparent .8px)}
.nb.ladder .rung .h{padding:0 0 0 11mm}.nb.ladder .rung .h.two{padding:0 0 0 11mm}.nb.ladder .rung .n{top:50%;margin-top:-4.1mm}
.nbfc .g.nb .h{padding:1.5mm 0 0;white-space:nowrap}.nbfc .g.nb .h.two>span,.nbfc .g.nb .h.long{white-space:normal}
.ncr{flex:1;display:flex;align-items:center;gap:1mm;padding:0 3mm}.ncf{display:grid;gap:4mm 0;flex:1;justify-content:center}.ncs{flex:none}.nca{display:flex;flex-direction:column;align-items:center;gap:1mm}.nca b{font:700 15pt Andika;white-space:nowrap}.nca i{width:calc(100% - 5mm);border-top:2.2px solid var(--ink);position:relative}.nca i:after{content:'';position:absolute;right:-1.6mm;top:-2.4mm;border:2mm solid transparent;border-left:3mm solid var(--ink);border-right:0}
.ncb{border:2.2px solid var(--ink);border-radius:1.8mm;background:#fff;text-align:center;color:var(--red);flex:none}.ncb.end{border-width:3.4px;border-color:var(--blue)}
.nb .arr2{gap:1.4mm}.nhf .instr{padding:1.4mm 0}.nhf .g{flex:1}`);
  NP.bigSize = { F, T, MAX, W, H, G, young, fit, box, boxW, gridOf, rowsOf, twin, shape, shapeOf, head, write, room, short, ttl, poolsOf, vert, cls };
})();
