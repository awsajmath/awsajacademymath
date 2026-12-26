/* One next step for an Intervention group (audit 26 Dec, #42; Tim, 26 Dec: "Yes, one Grade 4 group first").
   Home, My Teaching and the strand page all ask THIS file what a group does next, and all draw the same card, so they cannot
   disagree. It works on the strand pages too, which do not load the home app: it only needs
     cal  home/calendar.js (window.AWSAJ_CAL: each grade's domain blocks and test days)
     pw   lessons/intervention/pathways.json      ix  the lessons of lessons/index.json by id
     cu   lessons/intervention/catchup.json       pass  the group's Catch-up marks (lessons/player/catchstore.js)
     g    the group as My Teaching saves it (home/teaching.js, awsaj_my_teaching_v1)     t  today, "YYYY-MM-DD"
   The order (Tim's rules, 20 to 25 Dec): strand assessment (Form A) before the first lesson of a new strand; lessons in order
   from the start grade on the group's path (Catch-up, Short or Full); a suggested step check at the end of a grade; the strand
   retest (Form B) on the school day before the grade's domain assessment; the domain assessment. Then the next domain.
   window.AwsajNext:
     on(g)               is the one next step on for this group? (the sample: Intervention groups on the Grade 4 calendar)
     plan(g, X)          { kind, key, title, why, date, late, req, strand, lesson, order: [4 steps], then } ; X = { cal, pw, ix, cu, pass, t }
     load(root)          the data above -> Promise of X without t
     mount(el, g, o)     draws the card in el and keeps it up to date; o = { root, place: function to pick the start grade }
   kind: start | place | lesson | full | check | practice | retest | domain | wait | end
   No student names or scores: only the group's name and its own marks. */
(function () {
  "use strict";
  if (window.AwsajNext) return;
  var ORDER = ["PK", "K", "G1", "G2", "G3", "G4", "G5"], WAYS = { catch: "Catch-up path", short: "Short path", full: "Full path" };
  var GN = { PK: "PK4", K: "Kindergarten", G1: "Grade 1", G2: "Grade 2", G3: "Grade 3", G4: "Grade 4", G5: "Grade 5" };
  var SAMPLE = { G4: 1 };   // the calendars that have it on: Tim sees the Grade 4 group before the other grades
  function on(g) { return !!g && g.path === "iv" && !!g.strand && !!SAMPLE[g.follow]; }
  function wayOf(g) { return WAYS[g.way] ? g.way : "short"; }
  function slugOf(p) { return String(p || "").replace(/\/+$/, "").split("/").pop(); }
  function W() { return window.AwsajWhen; }

  // ---------- the group's lessons, in order from its start grade: [{ key, title, grade, path, sheet, step }]
  function lessons(g, X) {
    var cat = wayOf(g) === "catch", from = Math.max(0, ORDER.indexOf((cat && X.from) || g.start)), out = [];
    if (cat) {
      var C = ((X.cu || {}).strands || {})[g.strand] || {}, by = {};
      Object.keys(X.ix || {}).forEach(function (id) { by[slugOf(X.ix[id].path)] = X.ix[id]; });
      ORDER.forEach(function (G, i) { if (i >= from) (C[G] || []).forEach(function (s) { var l = by[s] || {}; out.push({ key: s, title: ((X.cu.lessons || {})[s] || {}).t || l.title || s, grade: G, path: l.path || "lessons/" + s + "/", sheet: "" }); }); });
      return out;
    }
    var S = ((X.pw || {}).strands || []).filter(function (s) { return s.id === g.strand; })[0]; if (!S) return out;
    S.rungs.forEach(function (R) { if (ORDER.indexOf(R.grade) < from) return;
      R.steps.forEach(function (st) { if (wayOf(g) === "short" && !st.short) return;
        var l = (st.lessons || []).map(function (x) { return (X.ix || {})[x]; }).filter(Boolean)[0] || null;
        // the same key My Teaching marks a lesson with (home/teaching.js kOf)
        out.push({ key: l ? slugOf(l.path) : "t:" + String(st.title || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").slice(0, 80), title: st.title, grade: R.grade, path: l ? l.path : "", sheet: l ? l.sheet || "" : "", step: st.step }); }); });
    return out;
  }
  function passed(g, X, key) { var m = (X.pass || {})[key]; return Array.isArray(m) ? m[0] : ""; }
  function isDone(g, X, q) { return !!(g.marks || {})[q.key] || (wayOf(g) === "catch" && passed(g, X, q.key) === "p"); }

  // ---------- the grade's domain blocks, each with its two test days
  function blocks(g, X) {
    var S = W().schoolDays(), mv = g.moved || {}, G = (X.cal || {}).grades || {}, L = (G[g.follow + "|" + (g.pace || "Standard")] || []).filter(function (b) { return b.kind !== "enrich"; });
    return L.map(function (b) { var xd = (b.t && S[b.t.exam]) || b.z, B = { id: b.id, name: b.name, a: b.a, z: b.z, s: b.s || [], end: b.end || "", t: b.t || {} };
      B.domain = (b.end && mv[b.end]) || xd; B.retest0 = W().prevSchoolDay(xd); return B; });
  }
  // the strand an Intervention group works on in block b: the group's own strand once the teacher has set it for this block (or
  // when the block teaches it too), else the block's first strand by the day it is taught
  function settled(g, b) { return b.a <= g.since || !!(g.ok || {})[b.id]; }
  function strandIn(g, b) {
    if (settled(g, b) || b.s.indexOf(g.strand) >= 0 || !b.s.length) return g.strand;
    return b.s.slice().sort(function (x, y) { return (b.t["strand:" + x] || 0) - (b.t["strand:" + y] || 0); })[0];
  }
  // the strand it had in an earlier block: saved with the group (was), else from the assessments marked given then, else, just
  // after that block, the group's own strand (the teacher has not set the new one yet). "" = not known: nothing is asked
  function strandWas(g, b, cur, last) {
    if (g.was && g.was[b.id]) return g.was[b.id];
    var hit = Object.keys(g.given || {}).map(function (k) { return k.split(":"); }).filter(function (p) { return /^strand2?$/.test(p[0]) && p.slice(2).join(":") === b.id; })[0];
    if (hit) return hit[1];
    return last && (!settled(g, cur) || (cur.s.indexOf(g.strand) >= 0 && b.s.indexOf(g.strand) >= 0)) ? g.strand : "";
  }

  function plan(g, X) {
    var t = X.t || W().today(), gv = g.given || {}, B = blocks(g, X), sn = (X.cal || {}).sn || {}, nm = function (id) { return sn[id] || id; };
    if (!B.length) return null;
    var c = 0; B.forEach(function (b, i) { if (b.a <= t) c = i; });
    if (g.dom) B.forEach(function (b, i) { if (b.id === g.dom) c = i; });
    var b = B[c], sl = strandIn(g, b), nx = B[c + 1] || null, pv = B[c - 1] || null;
    var retKey = function (s, k) { return "strand2:" + s + ":" + k.id; }, retDay = function (s, k) { return (g.moved || {})[retKey(s, k)] || k.retest0; };
    var again = !!(pv && gv[retKey(sl, pv)] === "g");   // the retest at the end of the domain before already placed the group
    var sKey = "strand:" + sl + ":" + b.id, sGiven = again || !!gv[sKey], rKey = retKey(sl, b), rd = retDay(sl, b), dd = b.domain;
    var A = function (kind, o) { o.kind = kind; o.late = !!(o.date && o.date < t); o.strand = o.strand || sl; o.block = b.name; o.req = o.req == null ? kind === "start" || kind === "retest" || kind === "domain" : o.req; return o; };
    var ret = function (s, k) { return A("retest", { key: retKey(s, k), strand: s, date: retDay(s, k), title: "Give the strand retest (Form B): " + nm(s), why: "Same strand, at the end of the domain. Compare it with Form A to see growth." }); };
    var exam = function (k) { return A("domain", { key: k.end, date: k.domain, dom: k.end.split(":")[2], title: "Give the " + GN[g.follow] + " domain assessment: " + k.name, why: "Intervention groups take it too, the school day after the retest." }); };
    var r = null;
    // 1. an end test of an earlier domain that is still not marked given
    for (var i = 0; i < c && !r; i++) { var k = B[i], ws = strandWas(g, k, b, i === c - 1);
      if (ws && retDay(ws, k) >= g.since && retDay(ws, k) <= t && !gv[retKey(ws, k)]) r = ret(ws, k);
      else if (k.end && k.domain >= g.since && k.domain <= t && !gv[k.end]) r = exam(k); }
    var L = lessons(g, X), q = null, ix = -1, own = sl === g.strand;
    if (own) for (i = 0; i < L.length; i++) if (!isDone(g, X, L[i])) { q = L[i]; ix = i; break; }
    var bothDone = !!gv[rKey] && (!b.end || !!gv[b.end]), sDate = b.a > g.since ? b.a : g.since;
    if (!r) {
      if (t < b.a) r = A("wait", { date: b.a, title: "Wait for " + b.name, why: "The first day is " + W().nice(b.a) + ". The strand assessment comes first.", req: false });
      else if (bothDone || (t > dd && t > b.z && !nx)) r = nx ? A("wait", { date: nx.a, req: false, title: "Domain finished. Next: " + nx.name, why: "It starts " + W().nice(nx.a) + ". " + (nx.s.length && nx.s.indexOf(sl) < 0 ? "Give the strand assessment (Form A) before the first lesson." : "Check the start grade before the first lesson.") })
        : A("end", { req: false, title: "The year's domains are finished", why: "Practice the skills the group still needs." });
      else if (gv[rKey]) r = exam(b);
      else if (t >= rd) r = ret(sl, b);
      else if (!sGiven) r = A("start", { key: sKey, date: sDate, title: "Give the strand assessment (Form A): " + nm(sl), why: (c && b.a > g.since ? nm(sl) + " is a new strand for this group. " : "") + "Form A shows where to start. It comes before the first lesson." });
      else if (!settled(g, b)) r = A("place", { block_id: b.id, req: false, title: "Choose the start grade in " + nm(sl), why: "Use the " + (again ? "retest (Form B)" : "Form A") + " results. Then the lessons start." });
      else {
        var ck = null, last = ix > 0 ? L[ix - 1] : !q && L.length ? L[L.length - 1] : null;
        // the step check closes a grade: only between its last lesson and the next grade's first one, and only until given or skipped
        if (wayOf(g) !== "catch" && last && (!q || last.grade !== q.grade)) { ck = "post:" + g.strand + ":" + last.grade; if (gv[ck]) ck = null; }
        if (ck) r = A("check", { key: ck, grade: last.grade, title: "Give the step check: " + GN[last.grade], why: "The " + GN[last.grade] + " lessons are done. The step check shows if the group is ready to go on." });
        else if (q) { var ny = wayOf(g) === "catch" && passed(g, X, q.key) === "n", gl = L.filter(function (x) { return x.grade === q.grade; });
          r = A(ny ? "full" : "lesson", { key: q.key, lesson: q, title: (ny ? "Teach the full lesson: " : "Teach: ") + q.title,
            why: ny ? "The group did not pass the short check yet. Teach the full lesson, then try the check again." : WAYS[wayOf(g)] + " \u00b7 " + GN[q.grade] + ", lesson " + (gl.indexOf(q) + 1) + " of " + gl.length }); }
        else r = A("practice", { date: rd, title: "Practice until the strand retest", why: "Every lesson on the " + WAYS[wayOf(g)] + " is done. Practice the skills the group missed." });
      }
    }
    var earlier = r.key && (r.kind === "retest" || r.kind === "domain") && r.key !== rKey && r.key !== b.end;
    var at = { start: 0, place: 1, lesson: 1, full: 1, check: 1, practice: 1, retest: 2, domain: 3, wait: 4, end: 4 }[r.kind];
    if (r.kind === "wait" && t < b.a) at = 0;
    var ob = earlier ? B.filter(function (x) { return x.end === r.key || r.key.slice(-x.id.length) === x.id; })[0] || b : b;
    var os = earlier ? (r.kind === "retest" ? r.strand : strandWas(g, ob, b, ob === pv) || sl) : sl;
    r.order = [
      { name: "Assess", sub: again && !earlier ? "Done with the last retest" : "Form A, before lesson 1", date: earlier ? "" : again ? "" : sDate },
      { name: "Teach", sub: WAYS[wayOf(g)] + (own && ((wayOf(g) === "catch" && X.from) || g.start) ? " from " + GN[(wayOf(g) === "catch" && X.from) || g.start] : ""), date: "" },
      { name: "Retest", sub: "Form B, same strand", date: retDay(os, ob) },
      { name: "Domain assessment", sub: GN[g.follow] + ", " + ob.name, date: ob.domain }].map(function (o, i) { o.state = i < at ? "done" : i === at ? "now" : "later"; return o; });
    r.orderOf = nm(os); r.t = t; r.block_id = ob.id;
    return r;
  }

  // ---------- the data
  var dataP = {}, ready = null;
  function json(u, d) { return fetch(u).then(function (r) { return r.ok ? r.json() : d; }).catch(function () { return d; }); }
  function script(src, has) { return has() ? Promise.resolve() : new Promise(function (res) { var s = document.createElement("script"); s.src = src; s.onload = s.onerror = function () { res(); }; document.head.appendChild(s); }); }
  function load(root) {
    root = root || "";
    if (dataP[root]) return dataP[root];
    var PP = window.AwsajProgressPage, home = PP && PP.loadAll ? PP.loadAll() : null;   // the home app has the big lists already
    return (dataP[root] = Promise.all([
      home || Promise.all([json(root + "lessons/intervention/pathways.json", { strands: [] }), json(root + "lessons/index.json", { lessons: [] })]).then(function (a) { var by = {}; (a[1].lessons || []).forEach(function (l) { by[l.id] = l; }); return { pw: a[0], ix: by }; }),
      json(root + "lessons/intervention/catchup.json", {}),
      script(root + "home/when.js", function () { return !!W(); }).then(function () { return script(root + "home/calendar.js", function () { return !!window.AWSAJ_CAL; }); }),
      script(root + "lessons/player/catchstore.js", function () { return !!window.AwsajCatchStore; }),
      script(root + "lessons/tests/assess.js", function () { return !!window.AwsajAssess; }).then(function () { return window.AwsajAssess ? window.AwsajAssess.load(root) : {}; }).catch(function () { return {}; })
    ]).then(function (a) { return { pw: a[0].pw, ix: a[0].ix, cu: a[1], cal: window.AWSAJ_CAL || null, as: a[4] || {}, root: root }; }).then(function (X) { ready = X; return X; }));
  }
  var CKEY = "awsajCatchup:v1", MKEY = "awsaj_my_teaching_v1";
  function read(k) { try { var o = JSON.parse(localStorage.getItem(k) || "null"); return o && typeof o === "object" ? o : {}; } catch (e) { return {}; } }
  function passOf(g) { return (read(CKEY).marks || {})[g.id] || {}; }
  // the Catch-up list's own "Start at" (lessons/player/catchstore.js start): it holds until the group's start grade changes
  function fromOf(g) { var s = (read(CKEY).start || {})[g.id + "|" + g.strand]; return Array.isArray(s) && GN[s[0]] && s[1] === (g.start || "") ? s[0] : ""; }
  function now(g, X) { return plan(g, { cal: X.cal, pw: X.pw, ix: X.ix, cu: X.cu, pass: passOf(g), from: fromOf(g), t: W().today() }); }

  // "Your path" (home/path.js) for this group: the step it is on, from the same plan; null for a group without the one next step
  var STEP = { start: 2, place: 3, lesson: 4, full: 4, check: 4, practice: 4, retest: 5, domain: 5, wait: 1, end: 5 };
  function pathOf(g) { if (!on(g)) return null; var r = ready && ready.cal ? now(g, ready) : null; return { r: r, step: r ? STEP[r.kind] : 4, title: r ? r.title : "" }; }

  // ---------- the marks: My Teaching's own store when it is on the page, else the same saved groups
  function T() { return window.AwsajTeaching && window.AwsajTeaching.store ? window.AwsajTeaching : null; }
  function groupNow(id) { var L = T() ? T().store.get().groups : read(MKEY).groups; return (Array.isArray(L) ? L : []).filter(function (g) { return g && g.id === id; })[0] || null; }
  function groupsOn(strand) { var L = T() ? T().store.get().groups : read(MKEY).groups; return (Array.isArray(L) ? L : []).filter(function (g) { return g && g.name && on(g) && (!strand || g.strand === strand); }); }
  function change(id, f) {   // f(group) edits it
    if (T()) { var g0 = JSON.parse(JSON.stringify(groupNow(id) || null)); if (!g0) return; f(g0); T().store.patch(id, g0); return; }
    var o = read(MKEY), g = (Array.isArray(o.groups) ? o.groups : []).filter(function (x) { return x && x.id === id; })[0]; if (!g) return;
    ["marks", "given", "ok"].forEach(function (k) { g[k] = g[k] && typeof g[k] === "object" ? g[k] : {}; });
    f(g); try { localStorage.setItem(MKEY, JSON.stringify(o)); } catch (e) { }
    try { window.dispatchEvent(new Event("awsaj-teaching-change")); } catch (e) { }
  }
  function setPass(g, slug, v) {
    var o = read(CKEY); o.marks = o.marks || {}; var m = o.marks[g.id] = o.marks[g.id] || {}; if (v) m[slug] = [v, W().today()]; else delete m[slug];
    try { localStorage.setItem(CKEY, JSON.stringify(o)); } catch (e) { } try { window.dispatchEvent(new Event("awsaj-catchup-change")); } catch (e) { }
  }
  function act(g, r, what, val) {
    if (what === "given" || what === "skip") change(g.id, function (x) { x.given[r.key] = what === "skip" ? "x" : "g"; });
    else if (what === "taught" || what === "skipped") change(g.id, function (x) { x.marks[r.key] = [what === "taught" ? "t" : "s", W().today()]; });
    else if (what === "pass") setPass(g, r.key, "p");
    else if (what === "not") setPass(g, r.key, "n");
    else if (what === "again") setPass(g, r.key, "");
    else if (what === "way") change(g.id, function (x) { x.way = val; });
    else if (what === "place") change(g.id, function (x) { x.strand = r.strand; x.start = val; x.ok[r.block_id] = 1; x.dom = ""; });
  }

  // ---------- the card
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  var NEW = ' target="_blank" rel="noreferrer"';
  function files(g, r, X) {   // [[class, small word, name, href, title]]
    var A = window.AwsajAssess, as = X.as || {}, root = X.root || "", o = {}, u = function (h) { return !h ? "" : /^https?:/.test(h) ? h : root + h; };
    if (r.lesson) { var p = r.lesson.path, pw = "&pw=" + encodeURIComponent(g.strand); if (!p) return [];
      if (wayOf(g) === "catch" && r.kind === "lesson") { var q = root + "lessons/intervention/catchup-paper.html?l=" + encodeURIComponent(r.key);
        return [["p", "Print", "Paper", q, "The short lesson's paper"], ["b", "Start", "15 minute lesson", root + p + "#slides" + pw + "&catch=" + encodeURIComponent(g.strand), "Open the short lesson on the board"], ["k", "Check", "Key", q + "&key", "The answers"]]; }
      return [r.lesson.sheet || wayOf(g) === "catch" ? ["p", "Student", "PDF", root + p + "#sheet" + pw, "The student sheet, in the lesson"] : null, ["b", "Teach", "Slides", root + p + "#slides" + pw, "The lesson slides"], ["w", "Small groups", "Group", root + p + "#slides&group" + pw, "The short lesson for 2 or 3 groups"]].filter(Boolean); }
    if (!A) return [];
    try {
      if (r.kind === "start" || r.kind === "retest") { var f = A.pick(A.strandTest(as.T || {}, r.strand)), F = r.kind === "start" ? "A" : "B"; o.p = f[F]; o.k = f[F + "Key"]; }
      else if (r.kind === "domain") { var e = A.domainExam(as.D, g.follow, r.dom); if (e) { o.p = e.pre || e.post; o.k = e.pre ? e.preKey : e.postKey; } }
      else if (r.kind === "check") { var c = A.stepChecks(as.T || {}, g.strand, r.grade)[0]; if (c) { o.p = c.afterA; o.k = c.afterAKey; } }
      o.b = o.p && A.slidesHref ? A.slidesHref(o.p) : "";
    } catch (err) { }
    return [["p", "Print", "Paper", u(o.p), "The paper (PDF) to print"], ["b", "Show", "On the board", u(o.b), "Show the questions one at a time, with no answers"], ["k", "Check", "Key", u(o.k), "The answer key (PDF)"]].filter(function (x) { return x[3]; });
  }
  function html(g, r, X, o) {
    var w = W(), b = function (k, lab, cls) { return '<button type="button" class="ns-do ' + (cls || "") + '" data-ns-do="' + k + '">' + lab + "</button>"; }, L = files(g, r, X), acts = "", catching = wayOf(g) === "catch";
    if (L.length) acts += '<span class="ns-3" role="group" aria-label="Open it">' + L.map(function (x) { return '<a class="' + x[0] + '" href="' + esc(x[3]) + '"' + NEW + ' title="' + esc(x[4]) + '"><small>' + x[1] + "</small><b>" + x[2] + "</b></a>"; }).join("") + "</span>";
    if (/^(start|retest|domain|check)$/.test(r.kind)) acts += b("given", "\u2713 Mark given", "y") + (r.kind === "check" ? b("skip", "Skip") : "");
    else if (r.kind === "full") acts += b("again", "\u2713 Taught. Try the check again", "y");
    else if (r.kind === "lesson") acts += catching ? b("pass", "\u2713 Passed", "y") + b("not", "Not yet") : b("taught", "\u2713 Taught", "y") + b("skipped", "Skip");
    else if (r.kind === "place") { var S = ((X.pw || {}).strands || []).filter(function (s) { return s.id === r.strand; })[0], gs = S ? S.rungs.map(function (x) { return x.grade; }) : ORDER;
      var fi = ORDER.indexOf(g.follow), top = gs.filter(function (x) { return ORDER.indexOf(x) <= fi; });
      acts += '<span class="ns-gr" role="group" aria-label="The start grade">' + (top.length ? top : gs).map(function (x) { return '<button type="button" data-ns-do="place" data-ns-val="' + x + '">' + GN[x] + "</button>"; }).join("") + "</span>"; }
    var way = /^(lesson|full|practice|place)$/.test(r.kind) ? '<label class="ns-way">Path <select data-ns-way>' + Object.keys(WAYS).map(function (k) { return '<option value="' + k + '"' + (k === wayOf(g) ? " selected" : "") + ">" + WAYS[k] + "</option>"; }).join("") + "</select></label>" : "";
    var when = r.date && r.kind !== "wait" ? '<p class="ns-when' + (r.late ? " late" : "") + '"><b>' + esc(w.nice(r.date)) + "</b> \u00b7 " + esc(w.whenTxt(r.date)) + (r.late ? " \u00b7 not marked given yet" : "") + "</p>" : "";
    return '<div class="ns-k"><span>Next step for ' + esc(g.name) + "</span>" + (r.kind === "check" ? w.tagHtml(false) : r.req ? w.tagHtml(true) : "") + "</div>" +
      '<h4 class="ns-t" data-ns-title>' + esc(r.title) + "</h4>" + when + '<p class="ns-w">' + esc(r.why) + "</p>" + (acts || way ? '<div class="ns-a">' + acts + way + "</div>" : "") +
      '<p class="ns-ok">In this order <span>' + esc(r.orderOf) + '</span></p><ol class="ns-o">' + r.order.map(function (x, i) { return '<li class="' + x.state + '"><i>' + (x.state === "done" ? "\u2713" : i + 1) + "</i><b>" + x.name + "</b><small>" + esc(x.sub) + "</small>" + (x.date ? "<em>" + esc(w.nice(x.date)) + "</em>" : "") + "</li>"; }).join("") + "</ol>";
  }
  var CSS = ".ns{background:#fff;color:#1A1614;border:2.5px solid #1A1614;border-radius:12px;box-shadow:inset 0 0 0 3px #fff,inset 0 0 0 5px #F6C96A;padding:18px 20px;font-family:Archivo,system-ui,sans-serif;text-align:left;container-type:inline-size;min-width:0}" +
    ".ns *{box-sizing:border-box}.ns-k{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.ns-k>span:first-child{background:#1A1614;color:#F6C96A;font:700 12px/1 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;padding:6px 8px 5px;border-radius:4px}" +
    ".ns .ns-t{font:800 23px/1.2 Archivo,system-ui,sans-serif;margin:10px 0 4px;color:#1A1614}.ns-w,.ns-when{margin:0 0 4px;font-size:15.5px;line-height:1.4;color:#3B322A}.ns-when.late b{color:#B3261E}" +
    ".ns-a{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:12px 0 2px}.ns-3{display:inline-flex;border:2.5px solid #1A1614;border-radius:8px;overflow:hidden;box-shadow:2px 2px 0 #1A1614;max-width:100%}" +
    ".ns-3 a{display:flex;flex-direction:column;justify-content:center;padding:5px 14px;min-height:46px;text-decoration:none;color:#fff;line-height:1.15}.ns-3 a+a{border-left:2.5px solid #1A1614}.ns-3 .p{background:#2E7D32}.ns-3 .b{background:#1A1614}.ns-3 .k{background:#5B3FA8}.ns-3 .w{background:#fff;color:#1A1614}" +
    ".ns-3 small{font:700 12px/1.2 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:inherit}.ns-3 b{font-size:15.5px;white-space:nowrap}" +
    ".ns-do,.ns-gr button{min-height:46px;padding:0 16px;border-radius:8px;border:2px solid #1A1614;background:#fff;color:#1A1614;font:700 15.5px/1.2 Archivo,system-ui,sans-serif;cursor:pointer}.ns-do.y{background:#FFF1C9}.ns-do:hover,.ns-gr button:hover{background:#F6C96A}" +
    ".ns-gr{display:flex;flex-wrap:wrap;gap:8px}.ns-way{display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:#1A1614}.ns-way select{min-height:44px;font:600 15px Archivo,system-ui,sans-serif;border:2px solid #D6CDBD;border-radius:8px;background:#fff;color:#1A1614;padding:0 8px}" +
    ".ns :focus-visible{outline:3px solid #1F4E8C;outline-offset:2px}" +
    ".ns-ok{font:700 12px/1.2 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#6B4A00;margin:14px 0 6px}.ns-ok span{color:#5A524A;letter-spacing:.02em;text-transform:none}" +
    ".ns-o{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.ns-o li{border:1.5px solid #D6CDBD;border-radius:8px;padding:8px 10px;display:grid;grid-template-columns:auto 1fr;column-gap:8px;align-content:start;color:#1A1614;background:#fff}" +
    ".ns-o i{grid-row:1;width:26px;height:26px;border-radius:50%;border:2px solid #1A1614;display:grid;place-items:center;font:800 14px/1 Archivo,sans-serif;background:#fff}.ns-o b{align-self:center;font-size:15.5px;line-height:1.2}.ns-o small,.ns-o em{grid-column:1/-1;font-size:13.5px;line-height:1.35;color:#3B322A;margin-top:4px;font-style:normal}.ns-o em{font-weight:700;margin-top:1px}" +
    ".ns-o .now{background:#FFF1C9;border:2px solid #1A1614}.ns-o .now i{background:#F6C96A}.ns-o .done i{background:#1A1614;color:#fff}" +
    "@container (max-width:620px){.ns-o{grid-template-columns:1fr 1fr}.ns .ns-t{font-size:20px}}@container (max-width:380px){.ns-3{width:100%}.ns-3 a{flex:1;padding:5px 8px}.ns-3 b{white-space:normal}}" +
    ".ns.flat{border:0;border-radius:0;box-shadow:none;padding:14px 16px}";
  function css() { if (document.getElementById("awNextCss") || !document.head) return; var s = document.createElement("style"); s.id = "awNextCss"; s.textContent = CSS; document.head.appendChild(s); }

  // draw the card in el for the group with this id, and again after every change; o = { root, flat, onStep(r) }. Returns stop()
  function mount(el, id, o) {
    o = o || {}; css(); var X = null, live = true, last = "";
    var draw = function () {
      if (!live) return; var g = groupNow(id), r = g && on(g) && X && X.cal ? now(g, X) : null, h = r ? html(g, r, X, o) : "";
      if (h === last) return; last = h;
      el.className = "ns" + (o.flat ? " flat" : ""); el.hidden = !r; el.innerHTML = h; el.__ns = r;
      if (r) { el.setAttribute("data-ns", id); el.setAttribute("data-ns-kind", r.kind); el.setAttribute("data-ns-key", r.key || ""); }
      if (o.onStep) o.onStep(r, g);
    };
    var click = function (e) {
      var b = e.target.closest("[data-ns-do]"); e.stopPropagation();
      var a = e.target.closest("a"); if (a && el.__ns && el.__ns.lesson && window.AwsajCatchStore) { var g1 = groupNow(id); if (g1) window.AwsajCatchStore.setGroup(g1.strand, id); }
      if (!b || !el.__ns) return; e.preventDefault(); var g = groupNow(id); if (g) act(g, el.__ns, b.getAttribute("data-ns-do"), b.getAttribute("data-ns-val"));
      draw(); var f = el.querySelector("[data-ns-do],a"); if (f) f.focus({ preventScroll: true });
    };
    var pick = function (e) { if (!e.target.matches("[data-ns-way]")) return; var g = groupNow(id); if (g) act(g, el.__ns, "way", e.target.value); draw(); };
    var store = function (e) { if (!e.key || e.key === MKEY || e.key === CKEY) setTimeout(draw, 0); };
    el.addEventListener("click", click); el.addEventListener("change", pick);
    window.addEventListener("awsaj-teaching-change", draw); window.addEventListener("awsaj-catchup-change", draw); window.addEventListener("storage", store);
    el.hidden = true; load(o.root).then(function (x) { X = x; draw(); });
    return function () { live = false; el.removeEventListener("click", click); el.removeEventListener("change", pick); window.removeEventListener("awsaj-teaching-change", draw); window.removeEventListener("awsaj-catchup-change", draw); window.removeEventListener("storage", store); };
  }
  // the React pages (Home, My Teaching): h(AwsajNext.Card, { id, flat })
  function Card(props) {
    var R = window.React, ref = R.useRef(null);
    R.useEffect(function () { return ref.current ? mount(ref.current, props.id, { root: "", flat: props.flat }) : undefined; }, [props.id]);
    return R.createElement("div", { ref: ref, className: "ns" + (props.flat ? " flat" : ""), hidden: true });
  }

  // the data for a React page (null until it is loaded), drawn again when a group or a Catch-up mark changes
  function useData() {
    var R = window.React, s = R.useState(null), n = R.useState(0);
    R.useEffect(function () { var live = true, f = function () { n[1](function (v) { return v + 1; }); }; load("").then(function (x) { if (live) s[1](x); });
      window.addEventListener("awsaj-catchup-change", f); window.addEventListener("awsaj-teaching-change", f); return function () { live = false; window.removeEventListener("awsaj-catchup-change", f); window.removeEventListener("awsaj-teaching-change", f); }; }, []);
    return s[0];
  }

  window.AwsajNext = { on: on, pathOf: pathOf, useData: useData, groupNow: groupNow, plan: plan, now: now, load: load, lessons: lessons, passOf: passOf, fromOf: fromOf, groupsOn: groupsOn, wayOf: wayOf, mount: mount, Card: Card, WAYS: WAYS, SAMPLE: SAMPLE, GN: GN };
})();
