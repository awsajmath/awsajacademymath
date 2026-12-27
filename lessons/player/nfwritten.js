/* Number Fluency: Written methods, Grades 3 to 5 (Tim, 25 Dec, choice A: on the board and on paper).
   Three column problems a week, no timer (Common Core asks for the right method, not speed):
     Grade 3  add and subtract to 1,000 (3.NBT.A.2)      Grade 4  add and subtract to 1,000,000 (4.NBT.B.4)
     Grade 5  multiply large numbers (5.NBT.B.5)
   - A method comes up only after the class has had the lesson on it. METHODS names the lesson; its day comes from the school
     calendar (home/when.js + home/calendar.js) at the class's own pace, or from the Taught / Skip marks in My Teaching. It
     joins at the start of the NEXT week, so the board and the paper of one week always show the same three problems.
     "We had this lesson" adds it at once (kept on this device, awsajNF:written: method ids only).
   - The problems are made from the grade, the week and the method, so every computer shows the same three.
   - The worked steps are the column method tool's own (toolscol.js build()), so the words match the lessons and tools.
   Shown in Number Fluency > Print > Written methods; loaded by numfluency.js, which hands over what it needs in ctx.
   API: window.AwsajNFWritten = { fits(grade), view(ctx), act(a, d, ctx), key(), reset(), doc(ctx), _t (for tests) } */
(function () {
  'use strict';
  if (window.AwsajNFWritten) return;
  const LS = 'awsajNF:written', MIN = '−', TIMES = '×';
  // op, level (1 easier, 2 harder), the lesson that teaches it, and for a pace without that lesson the next one that does (alt)
  const BARS = 'g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models';
  const METHODS = {
    G3: [
      { id: 'a1', op: '+', lv: 1, name: 'Add, 1 exchange', slug: 'g3-add-two-4-digit-numbers-one-exchange', lesson: 'Add two 3-digit numbers - one exchange' },
      { id: 'a2', op: '+', lv: 2, name: 'Add, 2 exchanges', slug: 'g3-add-two-4-digit-numbers-more-than-one-exchange', lesson: 'Add two 3-digit numbers - more than one exchange', alt: BARS },
      { id: 's1', op: '-', lv: 1, name: 'Subtract, 1 exchange', slug: 'g3-subtract-two-4-digit-numbers-one-exchange', lesson: 'Subtract two 3-digit numbers - one exchange', alt: BARS },
      { id: 's2', op: '-', lv: 2, name: 'Subtract, 2 exchanges', slug: 'g3-subtract-two-4-digit-numbers-more-than-one-exchange', lesson: 'Subtract two 3-digit numbers - more than one exchange', alt: BARS }],
    G4: [
      { id: 'a1', op: '+', lv: 1, name: 'Add 5-digit numbers', slug: 'g4-add-whole-numbers-with-more-than-four-digits', lesson: 'Add whole numbers with more than four digits' },
      { id: 'a2', op: '+', lv: 2, name: 'Add 6-digit numbers', slug: 'g4-add-whole-numbers-with-more-than-four-digits', lesson: 'Add whole numbers with more than four digits' },
      { id: 's1', op: '-', lv: 1, name: 'Subtract 5-digit numbers', slug: 'g4-subtract-whole-numbers-with-more-than-four-digits', lesson: 'Subtract whole numbers with more than four digits' },
      { id: 's2', op: '-', lv: 2, name: 'Subtract 6-digit numbers', slug: 'g4-subtract-whole-numbers-with-more-than-four-digits', lesson: 'Subtract whole numbers with more than four digits' }],
    G5: [
      { id: 'm1', op: 'x', lv: 1, name: 'Multiply a 3-digit by a 2-digit number', slug: 'g4-multiply-a-3-digit-number-by-a-2-digit-number', lesson: 'Multiply a 3-digit number by a 2-digit number' },
      { id: 'm2', op: 'x', lv: 2, name: 'Multiply a 4-digit by a 2-digit number', slug: 'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number', lesson: 'Multiply up to a 4-digit number by a 2-digit number' }],
  };
  const BARS_NAME = 'Solve addition and subtraction word problems within 1,000 using bar models';
  const WHAT = { G3: 'Add and subtract to 1,000', G4: 'Add and subtract to 1,000,000', G5: 'Multiply large numbers' };
  const STD = { G3: '3.NBT.A.2', G4: '4.NBT.B.4', G5: '5.NBT.B.5' };
  const fits = g => !!METHODS[g];
  const get = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* blocked: nothing is kept */ } };
  const fmt = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const SYM = { '+': '+', '-': MIN, x: TIMES };

  /* ---------------------------------------------------------------- the problems */
  function rng(s) {   // the same numbers for the same words, on every computer
    let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619);
    return () => { h = h + 0x6D2B79F5 | 0; let t = Math.imul(h ^ h >>> 15, 1 | h); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }
  const digs = n => String(n).split('').reverse().map(Number);
  function carries(a, b) { const A = digs(a), B = digs(b); let c = 0, n = 0; for (let i = 0; i < Math.max(A.length, B.length); i++) { c = (A[i] || 0) + (B[i] || 0) + c > 9 ? 1 : 0; n += c; } return n; }
  function borrows(a, b) { const A = digs(a), B = digs(b); let c = 0, n = 0; for (let i = 0; i < A.length; i++) { c = A[i] - (B[i] || 0) - c < 0 ? 1 : 0; n += c; } return n; }
  // the size of each number and how many exchanges a problem of this method has
  const SIZE = {
    G3a1: { a: [101, 899], b: [101, 899], top: 999, ex: [1, 1] }, G3a2: { a: [101, 899], b: [101, 899], top: 999, ex: [2, 2] },
    G3s1: { a: [201, 999], b: [101, 899], low: 100, ex: [1, 1] }, G3s2: { a: [201, 999], b: [101, 899], low: 100, ex: [2, 2] },
    G4a1: { a: [10001, 89999], b: [1001, 89999], top: 99999, ex: [2, 3] }, G4a2: { a: [100001, 899999], b: [10001, 899999], top: 999999, ex: [2, 4] },
    G4s1: { a: [20001, 99999], b: [1001, 89999], low: 1000, ex: [2, 3] }, G4s2: { a: [200001, 999999], b: [10001, 899999], low: 10000, ex: [2, 4] },
    G5m1: { a: [112, 989], b: [12, 98] }, G5m2: { a: [1112, 9889], b: [12, 98] },
  };
  function make(g, m, seed) {
    const z = SIZE[g + m.id], r = rng(seed), pick = q => { const lo = String(q[0]).length, hi = String(q[1]).length, n = lo + Math.floor(r() * (hi - lo + 1)), x = Math.max(q[0], 10 ** (n - 1)), y = Math.min(q[1], 10 ** n - 1); return x + Math.floor(r() * (y - x + 1)); };
    for (let k = 0; k < 5000; k++) {
      let a = pick(z.a), b = pick(z.b); if (a % 10 === 0 && m.op !== '-' || b % 10 === 0) continue;
      if (m.op === '+') { if (b > a) [a, b] = [b, a]; const c = carries(a, b); if (a + b > z.top || c < z.ex[0] || c > z.ex[1]) continue; }
      else if (m.op === '-') { if (a - b < z.low) continue; const c = borrows(a, b); if (c < z.ex[0] || c > z.ex[1]) continue; }
      else if (/[01]/.test(String(b)) || /1.*1|0.*0/.test(String(a))) continue;
      return { op: m.op, a, b, id: m.id, ans: m.op === '+' ? a + b : m.op === '-' ? a - b : a * b };
    }
    return null;
  }
  // three slots a week: one easier, then harder ones, and the signs take turns. A slot whose method is not taught yet takes the nearest one that is
  function slots(g, w, on) {
    const s = w % 2 ? ['+', '-', '+'] : ['-', '+', '-'], lv = g === 'G5' ? [1, 1, 2] : [1, 2, 2];
    return [0, 1, 2].map(i => { const op = g === 'G5' ? 'x' : s[i], f = (o, l) => on.find(m => (!o || m.op === o) && (!l || m.lv === l)); return f(op, lv[i]) || f(op) || f(0, lv[i]) || on[0]; });
  }
  const problems = (g, w, on) => { if (!on.length) return []; const seen = {};
    return slots(g, w, on).map((m, i) => { let p, t = 0; do p = make(g, m, [g, w, i, m.id, t].join('.')); while (p && seen[p.a + p.op + p.b] && ++t < 9); if (p) seen[p.a + p.op + p.b] = 1; return p; }).filter(Boolean); };

  /* ---------------------------------------------------------------- which methods this class has had */
  const W = () => window.AwsajWhen, WD = () => (window.AWSAJ_CAL && window.AWSAJ_CAL.weekDates) || {};
  const weeks = () => Object.keys(WD()).filter(k => WD()[k] && WD()[k].start && !WD()[k].extra).sort((a, b) => W().wn(a) - W().wn(b));
  const thisWeek = () => { const ks = weeks(), t = W().today(); return ks.find(k => t <= (WD()[k].end || WD()[k].start)) || ks[ks.length - 1]; };
  // whose class: the group picked on the Number Fluency page when it is on this grade, else this grade's own group
  function group(g) {
    const m = get('awsaj_my_teaching_v1'), G = m && Array.isArray(m.groups) ? m.groups.filter(x => x && x.id) : [], id = get('awsajNF:group');
    const on = G.find(x => String(x.id) === id && (x.path === 'iv' ? (x.start || x.follow) : x.grade) === g);
    return on || G.find(x => x.path !== 'iv' && x.grade === g) || null;
  }
  const paceOf = (g, q) => q && q.path !== 'iv' && q.pace ? q.pace : W().paceFor(g);
  const mine = g => { const q = group(g), o = get(LS) || {}, a = o[(q ? q.id : 'class') + '.' + g]; return Array.isArray(a) ? a : []; };
  function setMine(g, id, on) { const q = group(g), k = (q ? q.id : 'class') + '.' + g, o = get(LS) || {}; o[k] = mine(g).filter(x => x !== id).concat(on ? [id] : []); put(LS, o); }
  // the day the class had (or will have) the lesson; '' = not known, or the calendar day went by without it
  function had(g, m) {
    const q = group(g), iv = q && q.path === 'iv', pace = paceOf(g, q), at = s => { const x = W().lessonAt(s, g, pace); return x && x.pace === pace ? x : null; };
    let slug = m.slug, L = iv ? null : at(slug); if (!iv && !L && m.alt && (L = at(m.alt))) slug = m.alt;
    const o = { slug, lesson: slug === m.slug ? m.lesson : BARS_NAME, wk: L ? W().wn(L.wk) : 0, iv, day: '' }, k = q && q.marks && q.marks[slug], due = L ? L.date : '';
    if (k && k[0] === 't') o.day = due && due < k[1] ? due : k[1];
    else if (k) o.skipped = true;
    else if (due && q && Object.keys(q.marks || {}).length && !(q.since && due < q.since) && due < W().today()) o.late = true;   // this group marks its lessons and this one is still open
    else o.day = due;
    return o;
  }
  // the grade's methods in week k: { m, on, h: had, by: 'you' when the teacher added it }
  function state(g, k) { const start = WD()[k].start, me = mine(g); return METHODS[g].map(m => { const h = had(g, m), y = me.includes(m.id); return { m, h, on: y || !!(h.day && h.day < start), by: y ? 'you' : '' }; }); }
  const firstWeek = (g, m) => weeks().find(k => { const h = had(g, m); return h.day && h.day < WD()[k].start; });

  /* ---------------------------------------------------------------- a problem on squared paper, from the tool's worked model */
  const models = new Map();
  function model(p) { const k = p.a + p.op + p.b; if (!models.has(k)) models.set(k, window.AwsajToolsCol.build({ op: p.op, a: p.a, b: p.b, mode: 'steps' })); return models.get(k); }
  const HEAD = { 6: 'M', 5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O' };
  // k = the step to show (0 = only the problem); o.sign: the + of the second row stands on paper from the start
  function grid(p, k, o) {
    const m = model(p), st = m.steps[k] || {}, at = {}, lines = {}; o = o || {};
    m.items.forEach(x => { if (x.s <= k || (o.sign && x.k === 'sign')) (at[x.r + ',' + x.c] = at[x.r + ',' + x.c] || []).push(x); });
    m.lines.forEach(l => { lines[l.r] = 1; });
    let h = '';
    m.rows.forEach((r, i) => {
      const hd = r.h === 'head';
      h += `<div class="wmr ${hd ? 'hd' : r.h === 'small' ? 'sm' : 'bg'}${lines[i] ? ' ln' : ''}${st.hr === i ? ' hr' : ''}">`;
      for (let c = -1; c < m.ncol; c++) {
        const it = at[i + ',' + c] || [], main = it.filter(x => !x.pre), pre = it.find(x => x.pre), now = k > 0 && it.some(x => x.s === k), hc = !o.key && k > 0 && (st.hc || []).includes(c);
        const cut = x => x.x != null && x.x <= k ? ' cut' : '';
        const t = hd ? (c >= 0 ? `<span class="wmh">${HEAD[m.pv[c]]}</span>` : '') : main.map(x => `<span class="wmd${x.k === 'given' || x.k === 'sign' ? '' : ' wmw'}${cut(x)}">${x.t === '-' ? MIN : x.t}</span>`).join('');
        h += `<div class="wmc${c < 0 ? ' sg' : ''}${hc ? ' hc' : ''}${now ? ' now' : ''}">${pre ? `<span class="wmp${cut(pre)}">1</span>` : ''}${t}</div>`;
      }
      h += '</div>';
    });
    return `<div class="wm fact" role="img" aria-label="${fmt(p.a)} ${SYM[p.op]} ${fmt(p.b)} in columns${k >= m.steps.length - 1 ? ', answer ' + fmt(p.ans) : ''}">${h}</div>`;
  }
  // the words of a step; for adding, "exchange" as the lessons say it
  const PLACES = { ten: 'ones', hundred: 'tens', thousand: 'hundreds', 'ten thousand': 'thousands', 'hundred thousand': 'ten thousands' };
  const say = (p, k) => { const c = model(p).steps[k].cap; return p.op === '+' ? c.replace(/Regroup 1 ([a-z ]+)\./, (_, w) => `Exchange 10 ${PLACES[w]} for 1 ${w}.`).replace('the regrouped', 'the exchanged') : c; };
  // the grid's size in squares (for fitting): wide, high
  const units = p => { const m = model(p); return [m.ncol + 1, m.rows.reduce((s, r) => s + (r.h === 'head' ? 0.6 : r.h === 'small' ? 0.56 : 1), 0) + 0.1]; };
  const WM = `
.nf .wm{display:inline-block;--u:1em;line-height:1;color:#1A1614}
.nf .wmr{display:flex;height:calc(var(--u)*1)}.nf .wmr.sm{height:calc(var(--u)*.56)}.nf .wmr.hd{height:calc(var(--u)*.6)}
.nf .wmc{position:relative;box-sizing:border-box;width:calc(var(--u)*1);height:100%;display:flex;align-items:center;justify-content:center;margin-left:-1px;margin-top:-1px}
.nf .wmr:not(.hd) .wmc:not(.sg){border:1px solid #9DB4D6;background:#fff}
.nf .wmh{color:#5F5547;font-size:.36em}
.nf .wmd{font-size:.68em}.nf .wmr.sm .wmd{font-size:.42em}.nf .wmp{position:absolute;left:.12em;top:.1em;font-size:.36em;color:#0D47A1}
.nf .wmr.ln{position:relative}.nf .wmr.ln::after{content:'';position:absolute;left:calc(var(--u)*.1);right:0;bottom:-.02em;height:.06em;background:currentColor;z-index:1}
.nf .wmd.wmw{color:#0D47A1}
.nf .cut{position:relative}.nf .cut::before{content:'';position:absolute;left:-12%;right:-12%;top:50%;height:.08em;background:#B42318;transform:rotate(-38deg)}`;
  const CSS = WM + `
.nf .wmv{flex:1.6;overflow:auto;display:flex;flex-direction:column}
.nf .wmwk{display:flex;align-items:center;gap:8px}.nf .wmwk b{font:700 20px Lexend;min-width:96px;text-align:center}
.nf .wm3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:14px}
.nf .wmcard{display:flex;flex-direction:column;align-items:center;gap:8px;min-width:0;background:#fff;border:2px solid #1F4E8C;border-radius:12px;padding:12px;color:#1C2733}
.nf .wmcard:hover{background:#E6EEF8}.nf .wmcard>.n{align-self:flex-start}.nf .wmfit{width:100%;container-type:inline-size;text-align:center}.nf .wmcard .wm{font-size:min(var(--s),calc((100cqw - 6px)/var(--w)))}
.nf .wml{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid #DDD8CE}.nf .wml:last-child{border-bottom:0}.nf .wml>div{flex:1;min-width:0}
.nf .wml b{display:block;font:700 17px Lexend}.nf .wml small{display:block;font:400 14.5px/1.35 Lexend;color:#55606C}
.nf .wml .b{margin-top:6px}.nf .wml .dot{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;background:#2E7D32;color:#fff}.nf .wml .dot .ic{width:18px;height:18px;stroke-width:3}.nf .wml.no .dot{background:#fff;color:#55606C;border:2px dashed #8A94A0}
.nf .wmbd{flex:1;min-height:0;display:flex;gap:12px}
.nf .wmbd .pc{flex:1.25}.nf .wmcap{flex:1;min-width:0;background:#fff;border:2px solid #DDD8CE;border-radius:6px;padding:26px 30px;display:flex;flex-direction:column;justify-content:center;gap:14px}
.nf .wmcap .kick{font-size:17px}.nf .wmcap p{margin:0;font:700 36px/1.4 Lexend;color:#1C2733}.nf .wmcap p.q{font-weight:400}
.nf .wmbd .wmr:not(.hd) .wmc.hc{background:#FFF4DC}.nf .wmbd .wmr.hd .wmc.hc{background:#F6C96A}.nf .wmbd .wmc.hc .wmh{color:#1A1614}.nf .wmbd .wmr.hr:not(.hd) .wmc:not(.sg){background:#e6f4ea}
.nf .wmbar{flex:none;display:flex;align-items:center;gap:12px}.nf .wmbar .b{min-height:68px;font-size:21px;padding:0 24px}
.nf .wmbar .b.nx{background:#F6C96A;border-color:#1A1614;color:#1A1614}`;

  /* ---------------------------------------------------------------- the page in Number Fluency > Print */
  let wk = '', B = null, busy = false, failed = false;   // the week shown; the board: { list, i, k }
  function load(ctx) {
    if (window.AwsajToolsCol && W() && window.AWSAJ_CAL) return true;
    if (!busy) { busy = true; const site = new URL('../../', ctx.dir).href;
      const add = (has, src) => has() ? Promise.resolve() : new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.body.appendChild(s); });
      add(() => window.AwsajToolsCol, ctx.dir + 'toolscol.js').then(() => add(W, site + 'home/when.js')).then(() => add(() => window.AWSAJ_CAL, site + 'home/calendar.js'))
        .then(() => { busy = failed = false; ctx.render(); }, () => { busy = false; failed = true; ctx.render(); failed = false; }); }
    return false;
  }
  function style(ctx) { const sr = ctx.root.getRootNode(); if (!sr.querySelector('#nfwCss')) { const s = document.createElement('style'); s.id = 'nfwCss'; s.textContent = CSS; sr.insertBefore(s, sr.querySelector('.nf')); } }
  const now = g => { const S = state(g, wk), on = S.filter(x => x.on).map(x => x.m); return { S, on, list: problems(g, W().wn(wk), on) }; };
  function view(ctx) {
    const { I, esc, GID: g } = ctx; style(ctx);
    if (failed) return `<div class="body"><div class="card" style="flex:1">${ctx.tabs}<div class="h2">Written methods could not load.</div><div class="sub">Check the internet connection, then open this page again.</div></div></div>`;
    if (!load(ctx)) return `<div class="body"><div class="card" style="flex:1">${ctx.tabs}<div class="sub">Loading…</div></div></div>`;
    const ks = weeks(); if (!ks.includes(wk)) wk = thisWeek();
    const i = ks.indexOf(wk), { S, on, list } = now(g), n = W().wn(wk), q = group(g), iv = q && q.path === 'iv';
    const cards = list.map((p, j) => `<button class="wmcard" data-act="wm-go" data-i="${j}" title="Show problem ${j + 1} on the board"><span class="n s44">${j + 1}</span><span class="wmfit" style="--s:${Math.floor(Math.min(68, 330 / units(p)[1]))}px;--w:${units(p)[0]}">${grid(p, 0, { sign: true })}</span></button>`).join('');
    const when = x => { const f = firstWeek(g, x.m), les = '“' + esc(x.h.lesson) + '”';
      if (x.on) return x.by ? 'You said the class had this lesson.' : 'The class had ' + les + '.';
      if (x.h.skipped) return les + ' is marked Skip in My Teaching.';
      if (x.h.late) return les + ' is not marked Taught in My Teaching yet.';
      return f && x.h.wk ? `Comes up in Week ${W().wn(f)}, after ${les} in Week ${x.h.wk}.` : `Comes up after ${les}` + (iv ? ' is marked Taught in My Teaching.' : '.'); };
    const rows = S.map(x => `<div class="wml${x.on ? '' : ' no'}"><span class="dot">${I(x.on ? 'check' : 'clock')}</span><div><b>${esc(x.m.name)}</b><small>${when(x)}</small>${x.by ? `<button class="b sm" data-act="wm-had" data-v="${x.m.id}">Undo</button>` : x.on ? '' : `<button class="b sm" data-act="wm-had" data-v="${x.m.id}" data-on="1">We had this lesson</button>`}</div></div>`).join('');
    return `<div class="body"><div class="card wmv">${ctx.tabs}
      <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap"><div style="flex:1;min-width:260px"><h2 class="h1">Written methods</h2><div class="sub">Three column problems a week. No timer: the right steps matter, not speed.</div></div>
        <div class="wmwk"><button class="b sm" data-act="wm-wk" data-d="-1" aria-label="The week before" ${i <= 0 ? 'disabled' : ''}>${I('left')}</button><b>Week ${n}</b><button class="b sm" data-act="wm-wk" data-d="1" aria-label="The week after" ${i >= ks.length - 1 ? 'disabled' : ''}>${I('right')}</button></div></div>
      ${list.length ? `<div class="wm3">${cards}</div>` : `<div class="mixrow" style="margin-top:16px"><div><b style="font:700 19px Lexend">No column problems in Week ${n} yet.</b><div class="sub">They start after the class has had the first lesson. See the list on the right.</div></div></div>`}</div>
      <div class="side" style="width:430px"><div class="playbox"><div class="gh">${I('monitor')} On the board</div><button class="rdgo" style="margin-top:0" data-act="wm-go" data-i="0" ${list.length ? '' : 'disabled'}><span>${I('play')} Start Week ${n}</span><small>3 problems · step by step · no timer</small></button></div>
      <div class="printbox"><div class="gh">${I('printer')} On paper</div><button class="big w" style="margin-top:0" data-act="wm-print" ${list.length ? '' : 'disabled'}>${I('file')}<span><b>Print the Week ${n} page</b><small>The same 3 problems · answer key on page 2</small></span></button></div>
      <div class="card"><div class="kick">${ctx.gname} · ${STD[g]}</div><div class="h2" style="margin:2px 0 4px">${WHAT[g]}</div>${rows}</div></div></div>`;
  }

  /* ---------------------------------------------------------------- the board: one problem at a time */
  function board(ctx) {
    const { I, root } = ctx, p = B.list[B.i], m = model(p), last = m.steps.length - 1, end = B.k === last, fin = B.i === B.list.length - 1; B.ctx = ctx;
    const cap = B.k ? `<div class="kick">${end ? 'Answer' : 'Step ' + B.k + ' of ' + (last - 1)}</div><p>${ctx.esc(say(p, B.k).replace(/^Answer: /, ''))}</p>` : `<div class="kick">Your turn first</div><p>Work it out on your paper.</p><p class="q">Then we check it together, one step at a time.</p>`;
    root.innerHTML = `<div class="top"><button class="b" data-act="wm-stop">${I('x')} Stop</button>${ctx.TILE(40)}<div class="ttl"><b>Written methods · Week ${W().wn(wk)}</b><small>Problem ${B.i + 1} of ${B.list.length}</small></div><span class="sp"></span>
      <div class="steps">${B.list.map((_, j) => `<button class="n${j === B.i ? ' now' : B.done[j] ? '' : ' todo'}" data-act="wm-go" data-i="${j}" aria-label="Problem ${j + 1}">${j + 1}</button>`).join('')}</div><span class="chip pl" style="font-size:17px;padding:9px 14px">No timer</span><button class="b" data-act="fb" title="Feedback on Number Fluency: tell us what is wrong or what you need">${I('chat')} Feedback</button>${ctx.help ? ctx.help() : ''}</div>
      <div class="stage"><div class="wmbd"><div class="pc"><span class="n s84">${B.i + 1}</span>${grid(p, B.k)}</div><div class="wmcap" aria-live="polite">${cap}</div></div>
      <div class="wmbar"><button class="b" data-act="wm-back" ${B.k ? '' : 'disabled'}>${I('left')} Back</button>${end ? `<button class="b nx" data-act="wm-next">${fin ? I('check') + ' Finish' : 'Next problem ' + I('right')}</button>` : `<button class="b nx" data-act="wm-step">Next step ${I('right')}</button><button class="b" data-act="wm-ans">${I('eye')} Show answer</button>`}</div></div>`;
    fit(); ctx.keys(keys);
  }
  function fit() {
    if (!B || !B.ctx) return; const box = B.ctx.root.querySelector('.wmbd .pc'), g = box && box.querySelector('.wm'); if (!g) return;
    const [w, h] = units(B.list[B.i]); g.style.fontSize = Math.floor(Math.min((box.clientWidth - 232) / w, (box.clientHeight - 36) / h, 190)) + 'px';   // the circled number keeps its corner
  }
  window.addEventListener('resize', fit);
  function keys(e) { const c = B && B.ctx; if (!c) return; const k = e.key, end = B.k === model(B.list[B.i]).steps.length - 1;
    if (k === 'Escape') return act('wm-stop', {}, c); if (k === 'ArrowLeft' || k === 'Backspace') return act('wm-back', {}, c);
    if (k === ' ' || k === 'ArrowRight' || k === 'Enter' || k === 'PageDown') return act(end ? 'wm-next' : 'wm-step', {}, c); }
  function act(a, d, ctx) {
    const ks = weeks(), g = ctx.GID, last = () => model(B.list[B.i]).steps.length - 1;
    if (a === 'wm-wk') { wk = ks[Math.max(0, Math.min(ks.length - 1, ks.indexOf(wk) + +d.d))]; return ctx.render(); }
    if (a === 'wm-had') { setMine(g, d.v, !!d.on); return ctx.render(); }
    if (a === 'wm-print') return ctx.openDoc(doc(ctx));
    if (a === 'wm-go') { if (!B) { const L = now(g).list; if (!L.length) return; B = { list: L, i: 0, k: 0, done: [], n: ++rounds }; ctx.full(true); } B.i = +d.i || 0; B.k = 0; return board(ctx); }
    if (!B) return;
    if (a === 'wm-stop') { B = null; return ctx.full(false); }
    if (a === 'wm-step') B.k = Math.min(last(), B.k + 1);
    if (a === 'wm-back') B.k = Math.max(0, B.k - 1);
    if (a === 'wm-ans') B.k = last();
    if (B.k === last()) B.done[B.i] = 1;
    if (a === 'wm-next') { if (B.i === B.list.length - 1) { B = null; return ctx.full(false); } B.i++; B.k = 0; }
    board(ctx);
  }
  let rounds = 0;

  /* ---------------------------------------------------------------- the paper: one A4 page on its side, then its key */
  function doc(ctx) {
    const { list } = now(ctx.GID), n = W().wn(wk), css = WM.replace(/\.nf /g, '');
    const u = Math.min(...list.map(p => { const [w, h] = units(p); return Math.min(82 / w, 130 / h, 20); })).toFixed(2);   // mm a square, the same for all three
    const page = key => `<div class="sheet${key ? ' key' : ''}"><div class="ph">${key ? '<b class="kt">Answer key</b>' : '<span>Name: <i style="width:80mm"></i></span><span>Date: <i style="width:38mm"></i></span>'}</div>
      <h1>Written methods · Week ${n}</h1><p>${key ? 'Check the answer, then the small exchanged numbers.' : 'Start with the ones. Show every exchange in the small boxes.'}</p>
      <div class="three">${list.map((p, i) => `<div class="cd"><span class="n">${i + 1}</span>${grid(p, key ? model(p).steps.length - 1 : 0, { sign: true, key })}${key ? `<div class="eq">${fmt(p.a)} ${SYM[p.op]} ${fmt(p.b)} = <b>${fmt(p.ans)}</b></div>` : ''}</div>`).join('')}</div></div>`;
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Written methods · Week ${n}</title><style>@font-face{font-family:Lexend;src:url(${ctx.dir}fonts/lexend-400.woff) format('woff');font-weight:400}@font-face{font-family:Lexend;src:url(${ctx.dir}fonts/lexend-700.woff) format('woff');font-weight:700}@font-face{font-family:Andika;src:url(${ctx.dir}fonts/andika-700.woff) format('woff');font-weight:700}
@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;background:#E9E6DF;font-family:Lexend,sans-serif;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.tools{padding:10px;font:15px Lexend,system-ui;text-align:center}.tools button{font:700 16px Lexend,system-ui;padding:10px 18px;border-radius:10px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.sheet{position:relative;width:297mm;height:209.5mm;margin:0 auto 10px;background:#fff;padding:11mm 12mm;overflow:hidden;page-break-after:always}.sheet:last-child{page-break-after:auto}
.sheet:after{content:'© 2027 Cultivating the Digital';position:absolute;left:0;right:0;bottom:4.2mm;text-align:center;font:400 6pt/2.2mm Lexend,sans-serif;color:#666}
.ph{display:flex;gap:14mm;align-items:flex-end;height:8mm;font-size:13pt}.ph i{display:inline-block;border-bottom:1.5px solid #333}.kt{color:#B42318;font-size:15pt}
h1{font:700 21pt Lexend;margin:4mm 0 1mm}p{margin:0 0 4mm;font-size:13pt}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5mm}.cd{position:relative;height:150mm;border:2px solid #1F4E8C;border-radius:4mm;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:12mm}
.cd .n{position:absolute;left:3mm;top:3mm;width:11mm;height:11mm;border-radius:50%;background:#1F4E8C;color:#fff;font:700 17pt Lexend;display:flex;align-items:center;justify-content:center}
.eq{position:absolute;left:0;right:3mm;top:5mm;padding-left:15mm;text-align:center;font-size:13pt}.eq b{color:#0D47A1}
${css}.wm{font:700 ${u}mm/1 Andika,Lexend,sans-serif;--u:${u}mm}
@media print{body{background:#fff}.tools{display:none}.sheet{margin:0}}</style></head><body><div class="tools"><button onclick="print()">Print or save as PDF</button> &nbsp; Page 1 is for students. Page 2 is the answer key. Print on its side (landscape).</div>${page(false)}${page(true)}</body></html>`;
  }

  window.AwsajNFWritten = { fits, view, act, doc, reset: () => { B = null; }, key: () => B ? 'wm' + B.n + '.' + B.i : '', on: () => !!B, _t: { METHODS, make, problems, slots, state, had, model, grid, carries, borrows, weeks, setWeek: k => { wk = k; } } };
})();
