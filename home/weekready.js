/* Elementary Math: "Get this week ready" (Tim, 25 Dec: "You pick which parts of the lessons / homework / fluency you want to
   print for each group along with the group foldable, teacher wording etc. And prints as a package for that week").
   A window over Home: one tab for each group, the week's lessons, tick boxes for the parts, then two sets to print (the
   students' and the teacher's), and the week's lessons saved in this browser for when the internet drops.
   Opened by the button on Home's "Your groups" strip (home.js weekReady): AwsajWeekReady.open(button, D, group).
     D = AwsajProgressPage.loadAll()'s data; group = only when the class has no groups yet (the class is then the one tab)
   The pages are made by home/weekpack.js. Ticks are kept for each group in this browser (KEY). The saved lessons are in a
   cache of their own (SAVED), which sw.js looks in, but never empties. */
(function () {
  'use strict';
  if (window.AwsajWeekReady) return;
  var KEY = 'awsaj_week_ready_v1', SAVED = 'awsajweek-v1', LIST = 'awsajweek-list.json';
  // id, name, line under it, ticked at the start, about how many pages (for one lesson; w = for the week; student, teacher)
  var COLS = [
    { h: 'Lesson \u00b7 for students', c: '#1F5FA8', set: 's', parts: [
      ['warmup', 'Warm-up', 'The warm-up paper', 1, 1], ['sheet', 'Lesson sheet', 'I Do, We Do, You Do', 1, 3], ['exit', 'Exit ticket', 'The last check', 1, 1],
      ['extra', 'Extra Practice', 'When they need more', 0, 2], ['mastery', 'Mastery Practice', 'For early finishers', 0, 4]] },
    { h: 'Homework, fluency, quiz', c: '#2E7D32', set: 's', parts: [
      ['homework', 'Homework', 'One paper a lesson', 1, 1, 'hw'], ['fluency', 'Number Fluency sheets', 'A new page each day, with keys', 1, 1, 'nf'],
      ['quiz', 'Weekly quiz', 'Suggested, not required', 0, 0], ['cards', 'Cards and manipulatives', 'To cut out for this week\u2019s lessons', 0, 0]] },
    { h: 'For the teacher \u00b7 1 copy', c: '#6A4C93', set: 't', parts: [
      ['wording', 'Teacher wording', 'What to say for every problem', 1, 13, 'tw'], ['group', 'Small group instruction pages', 'Problem faces the group, your words face you', 1, 5],
      ['keys', 'Answer keys', 'For everything ticked', 1, 0], ['slides', 'Teaching slides', '2 on a page', 0, 5], ['materials', 'Materials list', 'What to get ready, and how many', 1, 0]] }
  ];
  var MENU = { hw: ['Homework level', [['core', 'Core'], ['support', 'Support'], ['both', 'Both']]], nf: ['Days of Number Fluency', [[1, '1 day'], [2, '2 days'], [3, '3 days'], [4, '4 days'], [5, '5 days']]], tw: ['Teacher wording layout', [['cards', 'Cards'], ['table', 'Table']]] };
  var STU = ['warmup', 'sheet', 'exit', 'extra', 'mastery', 'homework', 'fluency', 'quiz', 'cards'], KEYED = ['warmup', 'sheet', 'exit', 'extra', 'mastery', 'homework', 'fluency', 'quiz'];
  var SHORT = { 'counting-place-value': 'Place value', 'addition-subtraction': '+ \u2212', 'multiplication-division-operations': '\u00d7 \u00f7', 'fractions-decimals-percentages': 'Fractions', measurement: 'Measure', geometry: 'Shapes', 'statistics-data': 'Data', 'operations-algebra': 'Algebra' };
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var TICK = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l5 5L19.5 7"/></svg>';
  var PRINT = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 14h12v7H6z"/></svg>';
  var DOWN = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10.5l5 5 5-5M4 20.5h16"/></svg>';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
  function T() { return window.AwsajTeaching; }
  function abs(u) { return new URL(u, document.baseURI).href; }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  /* ---------- the ticks, for each group ---------- */
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function prefs(id) {
    var p = load()[id] || {}, o = { on: {}, hw: p.hw || 'core', nf: p.nf || 5, tw: p.tw || 'cards' };
    COLS.forEach(function (c) { c.parts.forEach(function (x) { o.on[x[0]] = p.on && x[0] in p.on ? !!p.on[x[0]] : !!x[3]; }); });
    return o;
  }
  function keep(id, o) { var s = load(); s[id] = { on: o.on, hw: o.hw, nf: +o.nf, tw: o.tw }; try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { } }
  function both(v) { var s = load(); if (v !== undefined) { s._both = !!v; try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { } } return !!s._both; }

  /* ---------- a group's week ---------- */
  function wn(w) { return parseInt(String(w).replace(/\D/g, ''), 10) || 0; }
  function daysOf(wk) {
    var d = ((window.PACING || {}).weekDates || {})[wk], out = []; if (!d || !d.start) return out;
    var a = d.start.split('-'), x = new Date(+a[0], a[1] - 1, +a[2]);
    for (var i = 0; i < 7; i++) { var s = x.getFullYear() + '-' + ('0' + (x.getMonth() + 1)).slice(-2) + '-' + ('0' + x.getDate()).slice(-2); if (s > (d.end || d.start)) break; out.push(s); x.setDate(x.getDate() + 1); }
    return typeof d.days === 'number' && d.days < out.length ? out.slice(0, Math.max(0, d.days)) : out;
  }
  function nextWeek(wk) { var W = (window.PACING || {}).weekDates || {}; return Object.keys(W).filter(function (k) { return W[k] && W[k].start && wn(k) > wn(wk) && daysOf(k).length; }).sort(function (a, b) { return wn(a) - wn(b); })[0] || ''; }
  // [{ q, day, done }]: this week as Home shows it; next week = the lessons after those, one a school day
  function weekOf(g, D, next) {
    var t = T(), v = t.view(g, D); if (!v.C) return null;
    var w = t.week(v), items = [], out = { v: v, wk: w.wk, items: items };
    if (!next) w.blocks.forEach(function (b) { b.items.forEach(function (q) { if (!items.some(function (y) { return y.q.key === q.key; })) items.push({ q: q, day: b.d, done: !!g.marks[q.key] }); }); });
    else {
      out.wk = nextWeek(w.wk);
      var here = {}; w.shown.forEach(function (q) { here[q.key] = 1; });
      var rest = (v.stopped ? [] : v.seq).filter(function (q) { return !g.marks[q.key] && !q.pre && !here[q.key]; });
      var L = v.next || (v.lists || [])[(v.lists || []).indexOf(v.C) + 1]; if (!v.iv && L && L.lessons) rest = rest.concat(t.sched(L).filter(function (q) { return !g.marks[q.key]; }));
      var test = v.iv ? (v.tests || []).filter(function (x) { return x.kind === 'domain' || x.kind === 'strand2'; }).map(function (x) { return x.date; }) : [];
      daysOf(out.wk).forEach(function (d) { if (test.indexOf(d) < 0 && rest.length) items.push({ q: rest.shift(), day: d, done: false }); });
    }
    out.items = items.filter(function (x) { return x.q.x.path; });
    out.none = items.filter(function (x) { return !x.q.x.path; });       // on the calendar, but not built on the site
    var A = t.assess(v, D), days = daysOf(out.wk);
    var qz = A.all.filter(function (x) { return x.kind === 'quiz' && days.indexOf(x.cal || x.date) >= 0; })[0];
    out.quiz = qz && !qz.wkSkip && qz.files && qz.files.paper ? qz.files : null;
    return out;
  }
  function lessonOf(it) {
    var x = it.q.x, c = T().clOf(x) || {};
    var p = x.path.replace(/\/?$/, '/');
    return { slug: p.replace(/\/$/, '').split('/').pop(), path: p, sheet: c.sheet || (x.L && x.L.sheet) || x.sheet || '', extra: c.extra || '', title: x.title, day: T().nice(it.day) };
  }
  function range(wk) {
    var d = daysOf(wk); if (!d.length) return '';
    var a = T().nice(d[0]).split(' '), z = T().nice(d[d.length - 1]);
    return d.length === 1 ? z : (z.indexOf(a[2]) > 0 ? a[0] + ' ' + a[1] : a.join(' ')) + ' to ' + z;
  }
  function seed(s) { var h = 7; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) % 8999; return h; }

  /* ---------- the look ---------- */
  function style() {
    if (document.getElementById('wkrCss')) return;
    var s = document.createElement('style'); s.id = 'wkrCss';
    s.textContent = '.wkr{position:fixed;inset:0;z-index:2147482000;background:rgba(20,16,12,.45);display:grid;place-items:center;padding:12px;color:#1A1614;font:400 16px/1.3 Archivo,"Helvetica Neue",Arial,sans-serif}.wkr *{box-sizing:border-box}' +
      '.wkr button,.wkr select{font:inherit;color:inherit;cursor:pointer}.wkr-b{width:min(1240px,100%);max-height:100%;display:flex;flex-direction:column;background:#fff;border:2.5px solid #1A1614;border-radius:16px;box-shadow:6px 6px 0 #1A1614;overflow:hidden}' +
      '.wkr-h{flex:none;display:flex;align-items:center;gap:6px 16px;flex-wrap:wrap;background:#1A1614;color:#fff;padding:8px 8px 8px 20px}.wkr-h h2{margin:0;font-size:24px;font-weight:800;line-height:1.2;color:#fff}.wkr-h>span{font-size:17px;color:#EDE4D3}' +
      '.wkr-wk{display:flex;margin-left:auto;border:2px solid #EDE4D3;border-radius:10px;overflow:hidden}.wkr-wk button{min-height:40px;padding:0 14px;border:0;background:none;color:#fff;font-size:16px;font-weight:700}.wkr-wk button[aria-pressed=true]{background:#F6C96A;color:#1A1614}' +
      '.wkr-x{width:46px;height:46px;border:0;border-radius:10px;background:none;color:#fff!important;font-size:22px!important;font-weight:700!important}.wkr-x:hover{background:#3B322A}' +
      '.wkr-t{flex:none;display:flex;gap:10px;flex-wrap:wrap;background:#FBF7EF;border-bottom:2.5px solid #1A1614;padding:10px 18px 0}.wkr-t button{display:flex;align-items:baseline;gap:10px;min-height:46px;padding:9px 18px;margin-bottom:-2.5px;border:2.5px solid #1A1614;border-radius:12px 12px 0 0;background:var(--pc);font-size:20px;font-weight:800}' +
      '.wkr-t button small{font-size:15.5px;font-weight:600}.wkr-t button[aria-selected=false]{background:color-mix(in srgb,var(--pc) 40%,#fff)}.wkr-t button[aria-selected=true]{border-bottom-color:var(--pc)}' +
      '.wkr-c{flex:1;min-height:0;overflow:auto;padding:14px 18px 18px}.wkr-ls{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:12px}.wkr-ls>b{font-size:17px;margin-right:4px}' +
      '.wkr-p{display:inline-flex;align-items:center;gap:7px;max-width:100%;min-height:40px;padding:4px 15px 4px 11px;border:2.5px solid #2E7D32;border-radius:22px;background:#E7F3E8;font-size:16px!important;font-weight:700!important;text-align:left}.wkr-p svg{flex:none;color:#2E7D32}.wkr-p[aria-checked=false]{background:#fff;border-color:#B9AE9B;color:#5A524A}.wkr-p[aria-checked=false] svg{visibility:hidden}' +
      '.wkr-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px 16px;align-items:start}.wkr-col{display:grid;gap:7px}.wkr-col h3{margin:0;padding:6px 14px;border-radius:9px;color:#fff;font-size:18px;font-weight:800}' +
      '.wkr-k{display:flex;align-items:center;gap:8px;border:2.5px solid #D9CFBC;border-radius:11px;background:#fff;padding-right:9px}.wkr-k.on{border-color:#2E7D32;background:#E7F3E8}.wkr-k.no{opacity:.62}' +
      '.wkr-k>button{flex:1;min-width:0;display:flex;align-items:center;gap:12px;min-height:58px;padding:5px 4px 5px 12px;border:0;background:none;text-align:left}.wkr-k i{flex:none;width:27px;height:27px;border:2.5px solid #7C7264;border-radius:7px;display:grid;place-items:center;background:#fff;color:#fff}.wkr-k.on i{background:#2E7D32;border-color:#2E7D32}.wkr-k:not(.on) i svg{display:none}' +
      '.wkr-k b{display:block;font-size:17.5px;font-weight:800;line-height:1.2}.wkr-k small{display:block;font-size:14.5px;color:#3A332D}.wkr-k select{flex:none;min-height:40px;padding:0 6px;border:2.5px solid #1A1614;border-radius:9px;background:#fff;font-size:15.5px;font-weight:700}' +
      '.wkr-f{flex:none;border-top:2.5px solid #1A1614;background:#FBF7EF;padding:12px 18px 14px}.wkr-f3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px 16px}.wkr-a{display:block;min-height:66px;padding:8px 16px;border:2.5px solid #1A1614;border-radius:12px;background:#1A1614;color:#fff!important;text-align:left}.wkr-a:hover{background:#3B322A}' +
      '.wkr-a b{display:flex;align-items:center;gap:9px;font-size:20px;font-weight:800}.wkr-a small{display:block;font-size:15px}.wkr-a.w{background:#fff;color:#1A1614!important}.wkr-a.w:hover{background:#FFF6DD}.wkr-a.w.ok b svg{color:#2E7D32}.wkr-a:disabled{opacity:.45;cursor:default}' +
      '.wkr-o{display:inline-flex;align-items:center;gap:9px;margin-top:8px;min-height:36px;font-size:16px;cursor:pointer}.wkr-o input{width:22px;height:22px;accent-color:#2E7D32}' +
      '.wkr-s{display:flex;align-items:center;gap:10px 16px;flex-wrap:wrap;margin-bottom:12px;padding:10px 14px;border:2.5px solid #1A1614;border-radius:12px;background:#fff;font-size:17px}.wkr-s>div{flex:1 1 300px;min-width:0}.wkr-s.ok{background:#E7F3E8;border-color:#2E7D32}.wkr-s.bad{background:#FFF6DD}' +
      '.wkr-s progress{display:block;width:100%;height:16px;margin-top:6px;accent-color:#2E7D32}.wkr-s button,.wkr-s a{display:inline-flex;align-items:center;min-height:42px;padding:0 15px;border:2.5px solid #1A1614;border-radius:10px;background:#fff;color:#1A1614;font-weight:700;font-size:16px;text-decoration:none}.wkr-s details{font-size:15px;margin-top:4px}.wkr-s summary{cursor:pointer;min-height:32px;line-height:32px;font-weight:700}.wkr-s ul{margin:2px 0 0;padding-left:20px;max-height:110px;overflow:auto}' +
      '.wkr :focus-visible{outline:3px solid #1565C0;outline-offset:2px}.wkr-h :focus-visible{outline-color:#F6C96A}.wkr-empty{padding:26px 4px;font-size:18px}' +
      '@media (max-width:900px){.wkr-g,.wkr-f3{grid-template-columns:1fr}.wkr-b{overflow:auto}.wkr-c{overflow:visible;flex:none}}@media (max-height:760px){.wkr-k>button{min-height:52px}.wkr-c{padding-top:10px}}';
    document.head.appendChild(s);
  }

  /* ---------- the window ---------- */
  var box = null, S = null;                                             // S = what the open window shows
  function open(at, D, one) {
    close(); style();
    var gs = one ? [Object.assign({}, one, { name: 'My class' })] : T().store.get().groups;
    S = { at: at, D: D, gs: gs, i: 0, next: false, off: {}, busy: null, note: null, url: '' };
    box = document.createElement('div'); box.className = 'wkr';
    box.innerHTML = '<div class="wkr-b" role="dialog" aria-modal="true" aria-labelledby="wkrH"></div>';
    box.addEventListener('click', click); box.addEventListener('change', change);
    document.body.appendChild(box); draw(); box.querySelector('.wkr-x').focus({ preventScroll: true });
  }
  function close() {
    if (!box) return;
    if (S.busy) S.busy.stop = true;
    if (S.url) { var u = S.url; setTimeout(function () { URL.revokeObjectURL(u); }, 60000); }
    var at = S.at; box.remove(); box = null; S = null;
    if (at && at.isConnected) at.focus({ preventScroll: true });
  }
  function now() { var g = S.gs[S.i], W = weekOf(g, S.D, S.next); return { g: g, W: W, P: prefs(g.id), off: S.off[g.id + (W && W.wk)] || (S.off[g.id + (W && W.wk)] = {}) }; }
  function picked(N) { return N.W ? N.W.items.filter(function (x) { return N.off[x.q.key] === undefined ? !x.done : !N.off[x.q.key]; }) : []; }
  function able(id, N) { return id === 'quiz' ? !!N.W.quiz : true; }
  function subOf(g) {
    if (g.path !== 'iv') return g.grade ? grade(g.grade) : '';
    return (SHORT[g.strand] || '') + (g.start ? ' from ' + grade(g.start) : '');
  }
  function grade(id) { return id === 'PREK' || id === 'PK' ? 'Pre-K' : id === 'K' ? 'Kindergarten' : 'Grade ' + String(id).replace(/\D/g, ''); }
  // about how many pages (measured on real weeks): so nobody sends 130 pages to the printer by surprise
  function about(N, set, n) {
    var on = N.P.on, sum = 0, F = {}; COLS.forEach(function (c) { c.parts.forEach(function (x) { F[x[0]] = x; }); });
    var each = function (id) { return (F[id][4] || 0) * (id === 'homework' && N.P.hw === 'both' ? 2 : 1); };
    if (set === 'student') { STU.forEach(function (id) { if (on[id] && able(id, N)) sum += id === 'fluency' ? +N.P.nf : id === 'quiz' ? 4 : id === 'cards' ? 6 : each(id) * n; }); return sum; }
    ['wording', 'group', 'slides'].forEach(function (id) { if (on[id]) sum += each(id) * n; });
    if (on.materials) sum += 2;
    if (on.keys && on.sheet) sum += n;                                      // the lesson sheet's key has the warm-up page too
    if (on.keys) KEYED.forEach(function (id) { if (on[id] && able(id, N)) sum += id === 'fluency' ? +N.P.nf : id === 'quiz' ? 4 : each(id) * n; });
    return sum;
  }
  function draw(focus) {
    if (!box) return;
    var N = now(), W = N.W, on = N.P.on, L = picked(N), top = box.querySelector('.wkr-c'), y = top ? top.scrollTop : 0;
    var busy = !!S.busy, stu = L.length && STU.some(function (id) { return on[id] && able(id, N); }), tea = L.length && ['wording', 'group', 'slides', 'materials'].concat(on.keys ? KEYED : []).some(function (id) { return on[id] && able(id, N); });
    var wk = W ? W.wk : '', tx = S.next ? 'next week' : 'this week';
    var h = '<div class="wkr-h"><h2 id="wkrH">Get this week ready</h2><span>' + esc(wk ? 'Week ' + wn(wk) + ' \u00b7 ' + range(wk) : '') + '</span>' +
      '<div class="wkr-wk" role="group" aria-label="Which week">' + [['0', 'This week'], ['1', 'Next week']].map(function (x) { return '<button type="button" data-w="' + x[0] + '" aria-pressed="' + (S.next === (x[0] === '1')) + '"' + (busy ? ' disabled' : '') + '>' + x[1] + '</button>'; }).join('') + '</div>' +
      '<button type="button" class="wkr-x" data-x="1" aria-label="Close">\u2715</button></div>';
    h += '<div class="wkr-t" role="tablist" aria-label="Your groups">' + S.gs.map(function (g, i) {
      var c = g.color || '#F6C96A'; try { var v = T().view(g, S.D); c = (v.C && T().pathCol(v)) || c; } catch (e) { }
      return '<button type="button" role="tab" id="wkrT' + i + '" data-i="' + i + '" aria-controls="wkrP" aria-selected="' + (i === S.i) + '" tabindex="' + (i === S.i ? 0 : -1) + '" style="--pc:' + esc(c) + '"' + (busy ? ' disabled' : '') + '>' + esc(g.name) + '<small>' + esc(subOf(g)) + '</small></button>'; }).join('') + '</div>';
    h += '<div class="wkr-c" id="wkrP" role="tabpanel" aria-labelledby="wkrT' + S.i + '">';
    if (!W) h += '<p class="wkr-empty">This group has no pathway yet. Choose one in Your groups first.</p>';
    else {
      h += '<div class="wkr-ls" role="group" aria-label="Lessons ' + tx + '"><b>Lessons ' + tx + '</b>' + (W.items.length ? W.items.map(function (x) {
        var yes = L.indexOf(x) >= 0; return '<button type="button" class="wkr-p" role="checkbox" aria-checked="' + yes + '" data-l="' + esc(x.q.key) + '" title="' + esc(T().nice(x.day) + (x.done ? ' \u00b7 already marked taught or skipped' : '')) + '"' + (busy ? ' disabled' : '') + '>' + TICK + '<span>' + esc(x.q.x.title) + '</span></button>'; }).join('')
        : '<span>No lessons ' + tx + '.</span>') + '</div>';
      h += '<div class="wkr-g">' + COLS.map(function (c) {
        return '<div class="wkr-col" role="group" aria-label="' + esc(c.h) + '"><h3 style="background:' + c.c + '">' + esc(c.h) + '</h3>' + c.parts.map(function (x) {
          var ok = able(x[0], N), yes = ok && on[x[0]], m = x[5] && MENU[x[5]];
          return '<div class="wkr-k' + (yes ? ' on' : '') + (ok ? '' : ' no') + '"><button type="button" role="checkbox" aria-checked="' + !!yes + '" data-p="' + x[0] + '"' + (busy || !ok ? ' disabled' : '') + '><i>' + TICK + '</i><span><b>' + esc(x[1]) + '</b><small>' + esc(ok ? x[2] : 'No quiz in this week') + '</small></span></button>' +
            (m ? '<select data-m="' + x[5] + '" aria-label="' + esc(m[0]) + '"' + (busy ? ' disabled' : '') + '>' + m[1].map(function (o) { return '<option value="' + o[0] + '"' + (String(N.P[x[5]]) === String(o[0]) ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select>' : '') + '</div>'; }).join('') + '</div>'; }).join('') + '</div>';
    }
    h += '</div><div class="wkr-f">' + strip() + '<div class="wkr-f3">' +
      '<button type="button" class="wkr-a" data-go="student"' + (busy || !stu ? ' disabled' : '') + '><b>' + PRINT + 'Print the student set</b><small>1 copy for each student' + (stu ? ' \u00b7 about ' + about(N, 'student', L.length) + ' pages' : '') + '</small></button>' +
      '<button type="button" class="wkr-a" data-go="teacher"' + (busy || !tea ? ' disabled' : '') + '><b>' + PRINT + 'Print the teacher set</b><small>1 copy' + (tea ? ' \u00b7 about ' + about(N, 'teacher', L.length) + ' pages' : '') + '</small></button>' +
      '<button type="button" class="wkr-a w" data-go="save"' + (busy || !L.length ? ' disabled' : '') + '><b>' + DOWN + 'Save the lessons on this board</b><small>They still open if the internet drops</small></button></div>' +
      '<label class="wkr-o"><input type="checkbox" data-both="1"' + (both() ? ' checked' : '') + (busy ? ' disabled' : '') + '>I print on both sides: start each paper on a new sheet</label></div>';
    var b = box.firstChild, had = focus || (b.contains(document.activeElement) && sel(document.activeElement)); b.innerHTML = h;
    b.querySelector('.wkr-c').scrollTop = y;
    var f = had && b.querySelector(had); if (f && !f.disabled) f.focus({ preventScroll: true }); else if (had) b.querySelector(busy ? '[data-stop]' : '.wkr-x').focus({ preventScroll: true });
    if (L.length && !busy) isSaved(L.map(lessonOf)).then(function (ok) { if (!ok || !box) return; var s = box.querySelector('[data-go=save]'); if (!s || S.busy) return; s.classList.add('ok'); s.innerHTML = '<b>' + TICK + 'Lessons saved on this board</b><small>They still open if the internet drops</small>'; });
  }
  function sel(e) { var a = ['data-p', 'data-l', 'data-m', 'data-i', 'data-w', 'data-go', 'data-x', 'data-both', 'data-stop'].filter(function (k) { return e.hasAttribute(k); })[0]; return a ? '[' + a + '="' + CSS.escape(e.getAttribute(a)) + '"]' : ''; }
  // the line over the buttons: what is being made, or the set that is ready
  function strip() {
    var b = S.busy, n = S.note;
    if (b) return '<div class="wkr-s"><div><b data-s="t">' + esc(b.title) + '</b> <span data-s="w"></span><progress max="1" value="0"></progress></div><button type="button" data-stop="1">Stop</button></div>';
    if (!n) return '';
    if (!n.url) return '<div class="wkr-s ' + (n.ok ? 'ok' : 'bad') + '" role="status"><div>' + n.html + '</div></div>';
    return '<div class="wkr-s ok" role="status"><div>' + n.html + '</div><button type="button" data-again="1">Print again</button><a href="' + esc(n.url) + '" target="_blank" rel="noreferrer">Open the PDF</a></div>';
  }
  function step(b, d, n, w) { if (!box || S.busy !== b) return; var p = box.querySelector('.wkr-s progress'); if (!p) return; p.max = n || 1; p.value = d; box.querySelector('[data-s=w]').textContent = w || ''; }

  /* ---------- the two sets ---------- */
  function pack() { return window.AwsajWeekPack ? Promise.resolve(window.AwsajWeekPack) : new Promise(function (ok, no) { var s = document.createElement('script'); s.src = 'home/weekpack.js'; s.onload = function () { ok(window.AwsajWeekPack); }; s.onerror = function () { s.remove(); no(new Error('a file did not load')); }; document.head.appendChild(s); }); }
  function make(set) {
    var N = now(), L = picked(N), name = set === 'student' ? 'student set' : 'teacher set', b = S.busy = { title: 'Making the ' + name + ' for ' + N.g.name + '\u2026', stop: false };
    var on = {}; Object.keys(N.P.on).forEach(function (k) { on[k] = N.P.on[k] && able(k, N); });
    var job = { group: N.g.name, iv: N.W.v.iv, grade: N.g.grade || N.g.follow, week: 'Week ' + wn(N.W.wk), seed: seed(N.g.id + N.W.wk), lessons: L.map(lessonOf), on: on, hw: N.P.hw, nf: +N.P.nf, tw: N.P.tw, quiz: N.W.quiz ? { paper: N.W.quiz.paper, key: N.W.quiz.key } : null, duplex: both() };
    S.note = null; draw('[data-stop]');
    pack().then(function (K) { return K.build(set, job, function (d, n, t) { step(b, d, n, t ? d + ' of ' + n + ' papers ready' : ''); }, function () { return b.stop; }); }).then(function (r) {
      if (!box || S.busy !== b) return; S.busy = null;
      if (!r || !r.pages) { S.note = r ? { html: '<b>No pages were made.</b> Check the internet connection and try again.' } : null; return draw('[data-go=' + set + ']'); }
      if (S.url) URL.revokeObjectURL(S.url);
      S.url = URL.createObjectURL(new Blob([r.bytes], { type: 'application/pdf' }));
      var miss = r.missing.map(function (m) { return '<li>' + esc(m.part + (m.lesson ? ' \u00b7 ' + m.lesson : '')) + (/not in this lesson/.test(m.why) ? ': this lesson has none' : ': it did not load') + '</li>'; });
      S.note = { url: S.url, html: '<b>The ' + name + ' for ' + esc(N.g.name) + ' is ready: ' + plural(r.pages, 'page') + '.</b>' + (miss.length ? '<details><summary>' + plural(miss.length, 'paper') + ' not in it</summary><ul>' + miss.join('') + '</ul></details>' : '') };
      draw('[data-again]'); send(S.url);
    }).catch(function (e) { if (!box || S.busy !== b) return; S.busy = null; S.note = { html: '<b>The ' + name + ' was not made.</b> Check the internet connection and try again.' }; draw('[data-go=' + set + ']'); if (window.console) console.warn('week ready:', e); });
  }
  function send(u) {
    var f = document.createElement('iframe'); f.title = 'Pages to print'; f.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0'; f.src = u;
    f.onload = function () { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { /* the PDF button is there */ } setTimeout(function () { f.remove(); }, 300000); };
    document.body.appendChild(f);
  }

  /* ---------- the week's lessons saved in this browser ----------
     Each lesson is opened once in a hidden frame; every file it reads is kept, with its papers. sw.js shows a kept file when the
     network fails. The list (LIST, in the same cache) says which files each lesson needs, so "saved" is only said when they are there. */
  function can() { return !!(window.caches && navigator.serviceWorker && window.isSecureContext); }
  function listOf(c) { return c.match(abs(LIST)).then(function (r) { return r ? r.json() : {}; }).catch(function () { return {}; }); }
  function isSaved(L) {
    if (!can()) return Promise.resolve(false);
    return caches.has(SAVED).then(function (y) { return y && caches.open(SAVED).then(function (c) { return Promise.all([listOf(c), c.keys()]).then(function (r) {
      var have = {}; r[1].forEach(function (q) { have[q.url] = 1; });
      return L.every(function (l) { var f = r[0][l.slug]; return f && f.files.every(function (u) { return have[u]; }); }); }); }); }).catch(function () { return false; });
  }
  function here(u) { return u.indexOf(location.origin + '/') === 0 && !/\/sw\.js$/.test(u); }
  function names(w) { return w.performance.getEntriesByType('resource').map(function (e) { return e.name.split('#')[0]; }).filter(here); }
  // open a lesson in a frame until it stops reading files: the addresses it read
  function reads(K, L) {
    return K.frame(abs(L.path)).then(function (f) {
      var w = f.contentWindow, last = -1, same = 0, i = 0;
      try { w.performance.setResourceTimingBufferSize(2000); } catch (e) { }
      return (function again() { return wait(500).then(function () { var n = names(w).length; same = n === last ? same + 1 : 0; last = n; return same < 5 && ++i < 60 ? again() : names(w); }); })()
        .then(function (r) { f.remove(); return r; }, function (e) { f.remove(); throw e; });
    });
  }
  // what a lesson reads only when a teacher opens it: Sheet, Extra Practice, Number Fluency, the Group lesson, Print, the settings
  var LATER = ('vendor/pdf.worker.min.js vendor/qrcode.min.js aplus.js aplus.css aplus_places.js looks.js looks.css sheetkey.js seqbar.js seqbar.css coach.js coach.css flow.css endlesson.js tour.js catchup.js catchup.css catchstore.js ' +
    'xpsheet.js xpsheet_skills.json regenview.js regenview.css manip.js ladders.json standards.json databundles.js hwcheck.js hwcheck.css shortprint.js shortprev.json fluencypage.js nfprint.js nfday.js nfcards.js nfpens.js nfswitch.js nfpages-a.js nfpages-b.js nfpages-c.js fluency/index.json').split(' ');
  function sheets(L) {   // the lesson's sheet pages, with the styles and scripts they ask for
    var x = [abs(L.path + 'sheet.html'), abs(L.path + 'extra.html')];
    return Promise.all(x.map(function (u) { return fetch(u).then(function (r) { return r.ok ? r.text() : ''; }).then(function (t) {
      return [u].concat((t.match(/<(?:link|script|img)\b[^>]*?(?:href|src)="[^"#]+"/g) || []).map(function (m) { return new URL(m.match(/(?:href|src)="([^"]+)"/)[1], u).href; })); }); }))
      .then(function (r) { return r[0].concat(r[1], LATER.map(function (f) { return abs('lessons/player/' + f); }), [abs('lessons/player/fluency/' + L.slug.split('-')[0].toUpperCase() + '.json')]); });
  }
  function put(c, urls, got, b) {
    var q = urls.filter(function (u) { return !got[u]; }), bad = [];
    return Promise.all([0, 1, 2, 3, 4, 5].map(function go() {
      var u = q.shift(); if (!u || b.stop) return null; got[u] = 1;
      return fetch(u).then(function (r) { if (r.ok) return c.put(u, r); if (r.status !== 404) bad.push(u); else got[u] = 404; }, function () { bad.push(u); }).then(go);
    })).then(function () { if (bad.length) { var e = new Error('files'); e.files = bad; throw e; } });
  }
  function saveWeek() {
    var N = now(), L = picked(N).map(lessonOf), wk = N.W.wk, b = S.busy = { title: 'Saving the lessons on this board\u2026', stop: false }, C, K, got = {}, list, back;
    S.note = null; draw('[data-stop]');
    var fail = function (t) { if (!box || S.busy !== b) return; S.busy = null; S.note = { html: t }; draw('[data-go=save]'); };
    if (!can()) return fail('<b>This browser can not save lessons.</b> Open the site in Chrome on the board and try again.');
    Promise.race([navigator.serviceWorker.ready, wait(8000)]).then(function (r) { if (!r) throw new Error('nosw'); return Promise.all([pack(), caches.open(SAVED)]); }).then(function (r) {
      K = r[0]; C = r[1]; back = K.keepNotes();
      return listOf(C);
    }).then(function (l) {
      list = l; step(b, 0, L.length + 1, 'Home');
      return put(C, [location.href.split(/[?#]/)[0]].concat(names(window)).filter(here), got, b);   // Home itself, so the lessons can be found
    }).then(function () {
      return L.reduce(function (p, l, i) { return p.then(function () {
        if (b.stop) return; step(b, i + 1, L.length + 1, (i + 1) + ' of ' + L.length + ' \u00b7 ' + l.title);
        return Promise.all([reads(K, l), sheets(l)]).then(function (r) {
          var files = r[0].concat(r[1], [abs(l.path), abs('lessons/bundles/' + l.slug + '.z'), l.sheet && abs(l.sheet), abs(l.extra || l.path + 'extra.pdf')]).filter(function (u, k, a) { return u && here(u) && a.indexOf(u) === k; });
          return put(C, files, got, b).then(function () { if (!b.stop) list[l.slug] = { wk: wk, files: files.filter(function (u) { return got[u] !== 404; }) }; });
        }); }); }, Promise.resolve());
    }).then(function () {
      // weeks that are over go, so the board does not fill up
      var W = T().week(N.W.v).wk, use = {}, out = {};
      Object.keys(list).forEach(function (s) { if (wn(list[s].wk) >= wn(W)) { out[s] = list[s]; list[s].files.forEach(function (u) { use[u] = 1; }); } });
      return C.put(abs(LIST), new Response(JSON.stringify(out), { headers: { 'Content-Type': 'application/json' } })).then(function () { return C.keys(); })
        .then(function (k) { return Promise.all(k.map(function (q) { return use[q.url] || got[q.url] || q.url === abs(LIST) ? null : C.delete(q); })); });
    }).then(function () { return navigator.storage && navigator.storage.persist ? navigator.storage.persist().catch(function () { }) : 0; }).then(function () {
      if (back) back(); if (!box || S.busy !== b) return; S.busy = null;
      S.note = b.stop ? null : { ok: 1, html: '<b>' + plural(L.length, 'lesson') + ' for ' + esc(N.g.name) + (L.length === 1 ? ' is' : ' are') + ' saved on this board.</b> If the internet drops, open them from Home as always.' }; draw('[data-go=save]');
    }).catch(function (e) {
      if (back) back(); if (window.console) console.warn('week ready:', e);
      fail(e && e.name === 'QuotaExceededError' ? '<b>This board has no room left for the lessons.</b>' : e && e.message === 'nosw' ? '<b>Not ready to save yet.</b> Load this page again, then try once more.' : '<b>Not every lesson was saved.</b> Check the internet connection and try again.');
    });
  }

  /* ---------- taps and keys ---------- */
  function click(e) {
    if (e.target === box && !S.busy) return close();
    var t = e.target.closest('button'); if (!t || t.disabled) return; var N;
    if (t.dataset.x) return close();
    if (t.dataset.stop) { S.busy.stop = true; S.busy = null; return draw('.wkr-x'); }
    if (t.dataset.again) return send(S.url);
    if (t.dataset.go) return t.dataset.go === 'save' ? saveWeek() : make(t.dataset.go);
    if (t.dataset.i) { S.i = +t.dataset.i; S.note = null; return draw(); }
    if (t.dataset.w) { S.next = t.dataset.w === '1'; S.note = null; return draw(); }
    N = now(); S.note = null;
    if (t.dataset.l) { N.off[t.dataset.l] = t.getAttribute('aria-checked') === 'true'; return draw(); }
    if (t.dataset.p) { N.P.on[t.dataset.p] = !N.P.on[t.dataset.p]; keep(N.g.id, N.P); return draw(); }
  }
  function change(e) {
    var d = e.target.dataset;
    if (d.both) { both(e.target.checked); S.note = null; return draw(); }
    if (d.m) { var N = now(); N.P[d.m] = e.target.value; keep(N.g.id, N.P); S.note = null; draw(); }
  }
  window.addEventListener('keydown', function (e) {
    if (!box || document.querySelector('#sfbM.open')) return;   // the Feedback form is over this window
    if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); return close(); }
    if ((e.key === 'ArrowRight' || e.key === 'ArrowLeft') && e.target.getAttribute && e.target.getAttribute('role') === 'tab') {
      e.preventDefault(); S.i = (S.i + (e.key === 'ArrowRight' ? 1 : S.gs.length - 1)) % S.gs.length; S.note = null; return draw('[data-i="' + S.i + '"]'); }
    if (e.key === 'Tab') {                                               // Tab stays in the window
      var a = [].filter.call(box.querySelectorAll('button,select,input,a,summary'), function (x) { return !x.disabled && x.tabIndex >= 0 && x.offsetParent; }), i = a.indexOf(document.activeElement);
      if (i < 0 || (e.shiftKey ? i === 0 : i === a.length - 1)) { e.preventDefault(); a[e.shiftKey ? a.length - 1 : 0].focus(); } }
  }, true);
  window.AwsajWeekReady = { open: open, close: close };
})();
