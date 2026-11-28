/* UI audit checks (UI_AUDIT.md): every kit tool's chrome and controls, in the A+ deck tab (narrow, ~450 px), as an A+
   floating window and in the classic player (floating), light and dark.
     node lessons/_kit/handoff/team/tests/ui_audit_test.js PORT [--keys counters,clock] [--sizes 1366] [--v]
   (serve the repo root: python3 -m http.server PORT)
   For every visible, enabled button in a tool window (title bar, header, toolbar, tool body) and in its popups:
     - target: >= 56 px (>= 44 px in the title bar and the A+ title bar, where that size is established)
     - text contrast >= 4.5:1 (>= 3:1 for bold text >= 18.66 px), icon (svg stroke / fill) contrast >= 3:1, against the
       button's own background (or what is behind it)
     - label text >= 13 px; no label clipped (text wider than its box)
     - one icon set: no text glyphs or emoji standing in for icons in the chrome (⤢ ⤡ ⇱ ⇲ ▾ ⊟ ✕ ⧉ ◫ 🔍 ⇆ 💬 A− A+);
       the tool's own identity emoji in its title stays
     - a toolbar button (Undo, Start again, Show answer) shows a word unless the window is under 360 px wide
   Exit 1 on any failure. */
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const argv = process.argv.slice(2), arg = n => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : null; };
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const VERBOSE = argv.includes('--v');
const ONLYK = arg('--keys') ? arg('--keys').split(',') : null;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

async function page(b, W, H, theme, lay) {
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await ctx.addInitScript(([theme, lay]) => {
    try { if (sessionStorage.getItem('uaInit')) return; sessionStorage.setItem('uaInit', '1');
      localStorage.setItem('awsajPlayer:layout', lay); localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(theme));
      localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { }
  }, [theme, lay]);
  const pg = await ctx.newPage(); pg.errs = [];
  pg.on('pageerror', e => pg.errs.push(String(e)));
  await pg.route(/workers\.dev|\/api\//, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{}' }));
  await pg.goto(`${BASE}/lessons/g3-area-as-multiplication/index.html`);
  if (lay === 'aplus') await pg.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 15000 });
  await pg.waitForTimeout(900);
  return pg;
}

// runs in the page: the audit of one tool window
const AUDIT = sel => {
  const p = document.querySelector(sel); if (!p) return { none: true };
  const parse = c => { const m = String(c).match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return [v[0], v[1], v[2], v.length > 3 ? v[3] : 1]; };
  const lum = c => { const f = x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const over = (top, bot) => { const a = top[3]; return [top[0] * a + bot[0] * (1 - a), top[1] * a + bot[1] * (1 - a), top[2] * a + bot[2] * (1 - a), 1]; };
  const bgOf = el => {           // the colour behind el: its own background blended over its ancestors'
    const stack = []; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const c = parse(getComputedStyle(e).backgroundColor); if (c && c[3] > 0) { stack.push(c); if (c[3] >= 1) break; } }
    let c = [255, 255, 255, 1]; for (let i = stack.length - 1; i >= 0; i--) c = over(stack[i], c); return c;
  };
  const opac = el => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= +getComputedStyle(e).opacity; return o; };
  const vis = el => { const r = el.getBoundingClientRect(); if (!r.width || !r.height) return false; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return false; } return true; };
  const GLYPH = /[⤢⤡⇱⇲▾⊟✕⧉◫🔍⇆💬]|A[−-]|A\+/;
  const out = [], W = p.getBoundingClientRect().width;
  const btns = [...p.querySelectorAll('button')].concat([...document.querySelectorAll('.wy-pop button, .wy-coach button')]).filter(vis);
  for (const b of btns) {
    const r = b.getBoundingClientRect(), cs = getComputedStyle(b), name = (b.getAttribute('aria-label') || b.title || b.textContent || b.className).trim().slice(0, 28);
    const inBar = !!b.closest('.ph, .wy-mbar'), dis = b.disabled || b.getAttribute('aria-disabled') === 'true';
    const min = inBar ? 44 : 56;
    // a counter on a mat, a tile, a cell: the tool's material is not chrome (the w-tests check its own sizes)
    const material = !!b.closest('.wy-svg, svg, .wy-main [data-ctr], .wy-cells') && !b.closest('.wy-head, .wy-top, .wy-bar');
    if (!material && (r.width < min - 0.5 || r.height < min - 0.5)) out.push(`target ${Math.round(r.width)}x${Math.round(r.height)} < ${min}: ${name}`);
    if (dis) continue;
    const bg = bgOf(b), o = opac(b);
    // text
    const tn = [...b.querySelectorAll('*')].concat([b]).filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && vis(e));
    for (const t of tn) {
      const ts = getComputedStyle(t), fg = parse(ts.color), fs = parseFloat(ts.fontSize), bold = +ts.fontWeight >= 600;
      const txt = [...t.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
      if (/^[\p{Extended_Pictographic}️‍\s]+$/u.test(txt)) continue;      // an emoji picture, not a word
      if (fg) { const c = ratio(over([fg[0], fg[1], fg[2], fg[3] * o], bgOf(t)), bgOf(t)); const need = (fs >= 18.66 && bold) || fs >= 24 ? 3 : 4.5; if (c < need - 0.05) out.push(`text contrast ${c.toFixed(2)} < ${need}: ${name} "${txt.slice(0, 16)}"`); }
      if (fs < 12.95 && txt.length > 1) out.push(`label ${fs}px < 13: ${name} "${txt.slice(0, 16)}"`);
      if (t.scrollWidth > t.clientWidth + 2 && ts.overflow !== 'visible' && ts.display !== 'inline') out.push(`clipped label: ${name} "${txt.slice(0, 16)}"`);
    }
    // icons
    for (const s of b.querySelectorAll('svg.ic')) { if (!vis(s)) continue; const st = parse(getComputedStyle(s).stroke) || parse(getComputedStyle(s).color); if (st) { const c = ratio(over([st[0], st[1], st[2], st[3] * o], bg), bg); if (c < 2.95) out.push(`icon contrast ${c.toFixed(2)} < 3: ${name}`); } }
    // one icon set in the chrome
    if (inBar && !b.querySelector('svg') && GLYPH.test(b.textContent)) out.push(`text glyph as icon: ${name} "${b.textContent.trim()}"`);
    // toolbar words
    if (b.matches('.wy-tb, .wy-eye') && W >= 360) { const sp = [...b.querySelectorAll('span, small')].filter(vis); if (!sp.length) out.push(`toolbar button with no word at ${Math.round(W)} px: ${name}`); }
    // focus ring rule present (the kit's :focus-visible)
  }
  // small grey labels in the tool (Tray, Bank ...): any text in the panel under 13 px that is not inside the SVG picture
  for (const e of p.querySelectorAll('.wyt *:not(svg):not(svg *)')) {
    if (!vis(e) || e.closest('svg') || e.closest('button')) continue;
    const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim(); if (own.length < 2) continue;
    const ts = getComputedStyle(e), fs = parseFloat(ts.fontSize);
    if (fs < 12.95) out.push(`small text ${fs}px: "${own.slice(0, 20)}"`);
    const fg = parse(ts.color); if (fg) { const bg = bgOf(e), c = ratio(over([fg[0], fg[1], fg[2], fg[3] * opac(e)], bg), bg); if (c < 4.45) out.push(`text contrast ${c.toFixed(2)}: "${own.slice(0, 20)}"`); }
  }
  // the focus ring rule
  return { out: [...new Set(out)], W: Math.round(W) };
};

(async () => {
  const b = await chromium.launch();
  const sizes = (arg('--sizes') || '1366').split(',').map(Number);
  const H = { 1160: 720, 1366: 768, 1920: 1080 };
  const runs = [];
  for (const W of sizes) for (const theme of ['light', 'dark']) for (const mode of ['tab', 'float', 'classic']) runs.push([W, theme, mode]);
  for (const [W, theme, mode] of runs) {
    const pg = await page(b, W, H[W] || 768, theme, mode === 'classic' ? 'classic' : 'aplus');
    let keys = await pg.evaluate(() => Object.keys(window.AwsajTK.defs).filter(k => window.AwsajTK.defs[k].key === k));
    if (ONLYK) keys = keys.filter(k => ONLYK.includes(k));
    let n = 0;
    for (const k of keys) {
      await pg.evaluate(() => { window.AwsajTK.closePops(); document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }); });
      await pg.evaluate(k => { const A = window.AwsajAplus; if (A && A.openTool) A.openTool({ k }); else window.AwsajPlayer.TOOLS[k][1]({ k }); }, k);
      await pg.waitForTimeout(350);
      // a tool that opens only with a set-up (grid on this lesson): open it with one
      if (!(await pg.$(`.panel.wyp[data-tk="${k}"]`))) { await pg.evaluate(k => { const A = window.AwsajAplus; const c = Object.assign({ k }, { grid: { cols: 8, rows: 5 } }[k] || { n: 5 }); if (A && A.openTool) A.openTool(c); else window.AwsajPlayer.TOOLS[k][1](c); }, k); await pg.waitForTimeout(350); }
      if (mode !== 'classic') {
        // tab: bring the tool into its deck tab (a band / split tool too); float: pop it out
        await pg.evaluate(([k, mode]) => { const A = window.AwsajAplus, w = Object.values(A.W).find(w => w.k === k); if (!w) return; if (mode === 'float') A.popOut(w.id); else if (w.where !== 'tab') A.toTab(w.id); }, [k, mode]);
        await pg.waitForTimeout(350);
      }
      const r = await pg.evaluate(AUDIT, `.panel.wyp[data-tk="${k}"]`);
      if (r.none) { ok(false, `${W} ${theme} ${mode} ${k}: no window`); continue; }
      n++;
      ok(!r.out.length, `${W} ${theme} ${mode} ${k} (${r.W} px):\n      ${r.out.join('\n      ')}`);
      if (VERBOSE && !r.out.length) console.log(`  ok ${W} ${theme} ${mode} ${k}`);
    }
    ok(!pg.errs.length, `${W} ${theme} ${mode}: no page errors ${pg.errs.slice(0, 2)}`);
    console.log(`${W} ${theme} ${mode}: ${n} tools`);
    await pg.context().close();
  }
  // popups once (counters): bubble, keypad, help, ink bar, coach
  for (const theme of ['light', 'dark']) {
    const pg = await page(b, 1366, 768, theme, 'classic');
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.counters[1]({ k: 'counters', n: 8 })); await pg.waitForTimeout(500);
    const P = '.panel.wyp[data-tk="counters"]';
    const chk = async lab => { const r = await pg.evaluate(AUDIT, P); ok(!r.out.length, `popup ${theme} ${lab}:\n      ${(r.out || []).join('\n      ')}`); };
    await pg.click(`${P} [data-ctr]`, { force: true }).catch(() => { }); await pg.waitForTimeout(200); await chk('bubble');
    await pg.evaluate(() => window.AwsajTK.closePops());
    const q = await pg.$(`${P} .wy-f button`); if (q) { await q.click(); await pg.waitForTimeout(150); const q2 = await pg.$(`${P} .wy-f button`); if (q2) await q2.click(); await pg.waitForTimeout(200); await chk('keypad'); }
    await pg.evaluate(() => window.AwsajTK.closePops());
    await pg.click(`${P} .wyhelp`); await pg.waitForTimeout(250); await chk('help');
    await pg.evaluate(() => window.AwsajTK.closePops());
    await pg.click(`${P} .wyink`); await pg.waitForTimeout(200); await chk('ink bar');
    ok(await pg.evaluate(() => [...document.styleSheets].some(s => { try { return [...s.cssRules].some(r => /\.wy :focus-visible/.test(r.selectorText || '') && /outline/.test(r.cssText)); } catch (e) { return false; } })), `${theme}: the kit's focus ring rule is there`);
    await pg.context().close();
  }
  await b.close();
  console.log(`\nui audit: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
