/* One next step for an Intervention group (audit 26 Dec, #42; every grade, Tim 26 Dec).
   Home, My Teaching and the strand page all ask THIS file what a group does next, and all draw the same card, so they cannot
   disagree. It works on the strand pages too, which do not load the home app: it only needs
     cal  home/calendar.js (window.AWSAJ_CAL: each grade's domain blocks and test days)
     pw   lessons/intervention/pathways.json      ix  the lessons of lessons/index.json by id
     cu   lessons/intervention/catchup.json       pass  the group's Catch-up marks (lessons/player/catchstore.js)
     g    the group as My Teaching saves it (home/teaching.js, awsaj_my_teaching_v1)     t  today, "YYYY-MM-DD"
   The order (Tim's rules, 20 to 25 Dec): strand assessment (Form A) before the first lesson of a new strand; lessons in order
   from the start grade on the group's path (Catch-up, Short or Full); a suggested step check at the end of a grade; the strand
   retest (Form B) on the school day before the grade's domain assessment; the domain assessment. Then the next domain.
   Audit 3 (Tim, 27 Dec), three rules:
     1. After every Form A the card asks for the start grade, then the path. Suggested: Catch-up path for 0, 1 or 2 grades below the
        group's own grade (follow), Short path for 3 or more. (pick below: the choice is kept in the card until "Start".)
     2. A group that started 3 or more grades below must PASS the step check at the end of each grade. Not yet: the Full path's
        lessons of that grade it has not had, then the check again on the other form. No lessons left: teach again, then the check.
     3. The lessons stop at the group's own grade. Then: move to the grade level pathway, join a grade level group, or not now. The
        strand retest and the domain assessment are ALWAYS given: after a move they stay on the group's card (noteHtml).
        "The Intervention pathway itself" follows no grade, so it has none of these three.
   Saved in the group (home/teaching.js cleanGroup keeps them; an older group has none of them and works as before):
     given["post:<strand>:<grade>"] "g" given or passed, "x" skipped     chk[the same key] [times not passed, 1 = the check comes next, day]
     ok["stay:<strand>:<block>"] "Not now"     still [{ s strand, b block, f own grade, r retest key, e domain assessment key }]
     join  the id of the grade level group it joined     (still and join only on a grade level group)
   window.AwsajNext:
     stepOf(g)           the plan for today, once the data is loaded (else null); viewGroup, rowsOf: the same for My Teaching's lists
     on(g)               does this group have the one next step? (every Intervention group with a strand and a calendar)
     plan(g, X)          { kind, key, title, why, date, late, req, strand, lesson, order: [4 steps], then } ; X = { cal, pw, ix, cu, pass, t }
     load(root)          the data above -> Promise of X without t
     mount(el, g, o)     draws the card in el and keeps it up to date; o = { root, place: function to pick the start grade }
     note(g)             does a group on the grade level pathway still have something to say here (tests to give, or it joined a group)?
   kind: start | place | lesson | full | check | reteach | move | practice | retest | domain | wait | end
   r.extra: a lesson of the Full path after a step check that is not passed yet
   No student names or scores: only the group's name and its own marks. */
(function () {
  "use strict";
  if (window.AwsajNext) return;
  var ORDER = ["PK", "K", "G1", "G2", "G3", "G4", "G5"], WAYS = { catch: "Catch-up path", short: "Short path", full: "Full path" };
  var GN = { PK: "PK4", K: "Kindergarten", G1: "Grade 1", G2: "Grade 2", G3: "Grade 3", G4: "Grade 4", G5: "Grade 5" };
  // the same words for the three paths on every page (home/help-words.js, home/howto.js and lessons/intervention/pathway.js say them too)
  var SAY = { catch: "Short version of each lesson, about 15 minutes", short: "Whole lessons, key ones only", full: "Every lesson" };
  var FIT = { catch: "For 1 or 2 grades behind.", short: "For 3 or more grades behind.", full: "After a step check that is not passed yet." };
  function n_(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
  function on(g) { return !!g && g.path === "iv" && !!g.strand && (!!GN[g.follow] || ownOn()); }
  function wayOf(g) { return WAYS[g.way] ? g.way : "short"; }
  function slugOf(p) { return String(p || "").replace(/\/+$/, "").split("/").pop(); }
  function W() { return window.AwsajWhen; }

  // ---------- the group's lessons, in order from its start grade to its own grade: [{ key, title, grade, path, sheet, step, extra }]
  function ownX(X) { return X.own == null ? ownOn() : !!X.own; }
  function fromG(g, X) { return (wayOf(g) === "catch" && X.from) || g.start; }
  // how many grades the start is below the group's own grade; 0 on the Intervention pathway's own dates (no grade to follow)
  function behind(g, X, st) { var i = ORDER.indexOf(st || fromG(g, X)), f = ORDER.indexOf(g.follow); return ownX(X) || f < 0 ? 0 : Math.max(0, f - Math.max(0, i)); }
  function fits(n) { return n >= 3 ? "short" : "catch"; }
  function ckOf(g, G) { return "post:" + g.strand + ":" + G; }
  function missed(g, k) { var m = (g.chk || {})[k]; return Array.isArray(m) ? +m[0] || 0 : 0; }
  // two lessons of one grade with the same title (Lines of symmetry, from Grade 3 and from Grade 4): a few words tell them apart
  function twins(pw, ix) {
    if (!pw || pw.twins || !Object.keys(ix || {}).length) return; pw.twins = 1;
    var home = function (st) { var l = ix[(st.lessons || [])[0]]; return l ? l.grade : ""; };
    (pw.strands || []).forEach(function (s) { s.rungs.forEach(function (R) { var by = {};
      R.steps.forEach(function (st) { var k = String(st.title).toLowerCase(); (by[k] = by[k] || []).push(st); });
      Object.keys(by).forEach(function (k) { var L = by[k], gs = L.map(home); if (L.length < 2) return;
        L.forEach(function (st, i) { st.tell = gs.every(function (x, j) { return x && gs.indexOf(x) === j; }) ? "(from " + GN[gs[i]] + ")" : "(" + (i + 1) + " of " + L.length + ")"; }); }); }); });
  }
  // a grade with no Catch-up lesson in this strand (PK4 in Statistics and Data) uses the Short path there
  function noCatch(g, X, G) { var S = ((X.pw || {}).strands || []).filter(function (s) { return s.id === g.strand; })[0], c = ((X.cu || {}).strands || {})[g.strand];
    return !!c && !(c[G] || []).length && !!S && S.rungs.some(function (R) { return R.grade === G && R.steps.some(function (st) { return st.short; }); }); }
  function steps(g, X, G, w) {   // one grade's lessons on path w
    twins(X.pw, X.ix);
    if (w === "catch" && noCatch(g, X, G)) return steps(g, X, G, "short").map(function (q) { q.whole = 1; return q; });
    if (w === "catch") {
      if (!X.by) { X.by = {}; Object.keys(X.ix || {}).forEach(function (id) { X.by[slugOf(X.ix[id].path)] = X.ix[id]; }); }
      return ((((X.cu || {}).strands || {})[g.strand] || {})[G] || []).map(function (s) { var l = X.by[s] || {}; return { key: s, title: ((X.cu.lessons || {})[s] || {}).t || l.title || s, grade: G, path: l.path || "lessons/" + s + "/", sheet: "" }; });
    }
    var S = ((X.pw || {}).strands || []).filter(function (s) { return s.id === g.strand; })[0], out = [];
    if (S) S.rungs.forEach(function (R) { if (R.grade !== G) return;
      R.steps.forEach(function (st) { if (w === "short" && !st.short) return;
        var l = (st.lessons || []).map(function (x) { return (X.ix || {})[x]; }).filter(Boolean)[0] || null;
        // the same key My Teaching marks a lesson with (home/teaching.js kOf)
        out.push({ key: l ? slugOf(l.path) : "t:" + String(st.title || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").slice(0, 80), title: st.title + (st.tell ? " " + st.tell : ""), grade: G, path: l ? l.path : "", sheet: l ? l.sheet || "" : "", step: st.step }); }); });
    return out;
  }
  function lessons(g, X) {
    var from = Math.max(0, ORDER.indexOf(fromG(g, X))), to = ownX(X) || ORDER.indexOf(g.follow) < 0 ? ORDER.length - 1 : Math.max(from, ORDER.indexOf(g.follow)), out = [], need = behind(g, X) >= 3;
    for (var i = from; i <= to; i++) {
      var G = ORDER[i], L = steps(g, X, G, wayOf(g)), k = ckOf(g, G);
      if (need && missed(g, k)) {   // the step check is not passed yet: the Full path's lessons of this grade too (after it is passed: only those it had)
        var have = {}, open = !(g.given || {})[k]; L.forEach(function (q) { have[q.key] = 1; });
        L = L.concat(steps(g, X, G, "full").filter(function (q) { return !have[q.key] && (open || (g.marks || {})[q.key]); }));
        if (open) L.forEach(function (q) { q.extra = 1; });
      }
      out = out.concat(L);
    }
    return out;
  }
  // has the group begun this strand's lessons? (any path, any grade)
  function begun(g, X) { return ORDER.some(function (G) { return steps(g, X, G, "full").concat(steps(g, X, G, "catch")).some(function (q) { return (g.marks || {})[q.key] || passed(g, X, q.key); }); }); }
  function passed(g, X, key) { var m = (X.pass || {})[key]; return Array.isArray(m) ? m[0] : ""; }
  function isDone(g, X, q) { return !!(g.marks || {})[q.key] || (wayOf(g) === "catch" && passed(g, X, q.key) === "p"); }

  // ---------- the grade's domain blocks, each with its two test days
  function blocks(g, X) {
    if (X.own) return ownBlocks(g, X);
    var S = W().schoolDays(), mv = g.moved || {}, G = (X.cal || {}).grades || {}, L = (G[g.follow + "|" + (g.pace || "Standard")] || []).filter(function (b) { return b.kind !== "enrich"; });
    var O = L.map(function (b) { var xd = (b.t && S[b.t.exam]) || b.z, B = { id: b.id, name: b.name, a: b.a, z: b.z, s: b.s || [], end: b.end || "", t: b.t || {} };
      B.domain = (b.end && mv[b.end]) || xd; /* no domain assessment (PK4): the retest is on the last day */ B.x = xd; B.retest0 = b.end ? W().prevSchoolDay(xd) : b.z; return B; });
    // a domain assessment long after its lessons (Grade 3 Base Ten): its retest goes before the end assessments of the domain in between
    O.forEach(function (B) { if (!B.end || B.x <= B.z) return; var no = [], k = 0; O.forEach(function (P) { if (P !== B && P.end) no.push(P.x, W().prevSchoolDay(P.x)); });
      while (k++ < 6 && no.indexOf(B.retest0) >= 0) B.retest0 = W().prevSchoolDay(B.retest0); });
    return O;
  }
  // "The Intervention pathway itself" (set-up step 2, every group on Intervention): each strand has its own weeks (when.js slotOf),
  // the start assessment on the first day and the retest on the last; no grade's domain assessment. A strand begun late gets the
  // same number of school days from its first day (the same rule as home/teaching.js ownLists)
  function ownOn() {
    var s = read("awsaj_setup_v2"), L = T() ? T().store.get().groups : read(MKEY).groups;
    return s.sched === "pathway" && Array.isArray(L) && L.length > 0 && L.every(function (g) { return g && g.path === "iv"; });
  }
  function ownBlocks(g, X) {
    var S = W().schoolDays(), all = (X.pw || {}).strands || [], w = g.was || [], from = g.since, k = w.length - 1;
    if (k >= 0) { while (k > 0 && w[k].path === "iv" && w[k].strand === g.strand) k--; if (w[k].strand !== g.strand || w[k].path !== "iv") from = w[k].u; }
    return all.map(function (s) {
      var o = W().slotOf(s, all, S), a = o.a, z = o.z;
      if (s.id === g.strand) { var i = S.findIndex(function (d) { return d >= from; }), n = S.indexOf(z) - S.indexOf(a); if (i >= 0 && z < from) { a = S[i]; z = S[Math.min(S.length - 1, i + n)]; } else if (i >= 0 && a > from) a = S[i]; }
      return { id: "p:" + s.id, name: s.name, a: a, z: z, s: [s.id], end: "", t: {}, own: 1, domain: z, retest0: z };
    });
  }
  // the strand an Intervention group works on in block b: the group's own strand once the teacher has set it for this block (or
  // when the block teaches it too), else the block's first strand by the day it is taught
  function settled(g, b) {
    if (b.own) return b.s[0] === g.strand;
    return b.a <= g.since || !!(g.ok || {})[b.id] || (g.was || []).some(function (w) { return w.u >= b.a && w.strand !== g.strand; });
  }
  function strandIn(g, b) {
    if (settled(g, b) || b.s.indexOf(g.strand) >= 0 || !b.s.length) return g.strand;
    return b.s.slice().sort(function (x, y) { return (b.t["strand:" + x] || 0) - (b.t["strand:" + y] || 0); })[0];
  }
  // the strand it had in an earlier block: the group's settings the day before that block's retest (was: [{ u, ...settings before
  // day u }], home/teaching.js logged), else from the assessments marked given then, else, just
  // after that block, the group's own strand (the teacher has not set the new one yet). "" = not known: nothing is asked
  function strandWas(g, b, cur, last) {
    var w = Array.isArray(g.was) ? g.was : null;
    if (b.own) return b.s[0] === g.strand || (w || []).some(function (x) { return x.path === "iv" && x.strand === b.s[0]; }) ? b.s[0] : "";
    var tests = Object.keys(g.given || {}).map(function (k) { return k.split(":"); }).filter(function (p) { return /^strand2?$/.test(p[0]) && p.slice(2).join(":") === b.id; });
    var gave = tests.filter(function (p) { return p[0] === "strand2"; })[0]; if (gave) return gave[1];
    var d = W().prevSchoolDay(b.retest0); if (b.z < d) d = b.z;   // Grade 3 Base Ten: its tests come long after its lessons
    var x = (w || []).filter(function (y) { return y.u > d; })[0];
    if (x) return x.path === "iv" && x.follow === g.follow ? x.strand : "";
    if (w) return g.strand;
    var hit = tests[0]; if (hit) return hit[1];
    return last && (!settled(g, cur) || (cur.s.indexOf(g.strand) >= 0 && b.s.indexOf(g.strand) >= 0)) ? g.strand : "";
  }

  // the start assessment's day in block B[c]: its first day (or the day the group was made, or got this strand), never on the
  // day of an earlier domain's assessment (Grade 3 Base Ten's is on day 1 of Fractions). The same rule as home/teaching.js startDay
  function startDay(g, B, c) {
    var b = B[c], d = b.a > g.since ? b.a : g.since, w = g.was || [], u = "";
    for (var i = w.length - 1; i >= 0 && w[i].u > b.a; i--) if (w[i].path !== g.path || w[i].strand !== g.strand) { u = w[i].u; break; }
    if (u && u <= b.z && u > d && settled(g, b)) d = u;
    if (!W().isSchool(d)) d = W().nextSchoolDay(d);   // a group made in a school break or on a weekend: the first school day after it
    for (var n = 0; n < 5 && B.some(function (k, j) { return j < c && k.end && k.domain === d; }); n++) d = W().nextSchoolDay(d);
    return d;
  }

  function plan(g, X) {
    var t = X.t || W().today(), gv = g.given || {}, B = blocks(g, X), sn = (X.cal || {}).sn || {}, nm = function (id) { return sn[id] || id; };
    if (!B.length) return null;
    var c = 0; B.forEach(function (b, i) { if (b.a <= t) c = i; });
    if (X.own) { var at0 = B.findIndex(function (b) { return b.s[0] === g.strand; }); if (at0 >= 0 && B[at0].z >= t) c = at0; }
    if (g.dom) B.forEach(function (b, i) { if (b.id === g.dom) c = i; });
    var b = B[c], sl = strandIn(g, b), nx = B[c + 1] || null, pv = B[c - 1] || null;
    var retKey = function (s, k) { return "strand2:" + s + ":" + k.id; }, retDay = function (s, k) { return (g.moved || {})[retKey(s, k)] || k.retest0; };
    var again = !!(pv && gv[retKey(sl, pv)] === "g");   // the retest at the end of the domain before already placed the group
    // the same strand goes on from a domain whose retest is still to come (Grade 3 Base Ten): already placed, no new Form A
    var goesOn = !!pv && !b.own && !gv[retKey(sl, pv)] && !!pv.end && pv.z >= g.since && retDay(sl, pv) > t && strandWas(g, pv, b, true) === sl, set = settled(g, b) || goesOn;
    again = again || goesOn;
    var sKey = "strand:" + sl + ":" + b.id, sGiven = again || !!gv[sKey], rKey = retKey(sl, b), rd = retDay(sl, b), dd = b.domain;
    var A = function (kind, o) { o.kind = kind; o.late = !!(o.date && o.date < t); o.strand = o.strand || sl; o.block = b.name; o.req = o.req == null ? kind === "start" || kind === "retest" || kind === "domain" : o.req; return o; };
    // no Form A for this group in strand s (a group made in the last days of a domain): Form B is its first score, with nothing to compare
    var hadA = function (s, k) { return s === sl && k === b ? sGiven && gv[sKey] !== "x" : Object.keys(gv).some(function (x) { return gv[x] === "g" && (x.indexOf("strand:" + s + ":") === 0 || x.indexOf("strand2:" + s + ":") === 0) && x !== retKey(s, k); }); };
    var ret = function (s, k) { return A("retest", { key: retKey(s, k), strand: s, date: retDay(s, k), title: "Give the strand retest (Form B): " + nm(s), why: "Same strand, " + (k.own ? "on the last day of its weeks" : "at the end of the domain") + ". " + (hadA(s, k) ? "Compare it with Form A to see growth." : "No Form A is marked given for this group. Use this score as its start.") }); };
    var exam = function (k) { return A("domain", { key: k.end, date: k.domain, dom: k.end.split(":")[2], title: "Give the " + GN[g.follow] + " domain assessment: " + k.name, why: "Intervention groups take it too, the school day after the retest." }); };
    var r = null;
    var L = lessons(g, X);
    // a group made in the middle of a domain: "I have given it" in the set-up counts, and so do lessons it was already taught
    if (!sGiven && b.a <= g.since && sl === g.strand && (X.gave || (b.a < g.since && L.some(function (q) { return (g.marks || {})[q.key]; })))) { sGiven = true; var preset = sKey; }
    // 1. an end test of an earlier domain that is still not marked given
    for (var i = 0; i < c && !r; i++) { var k = B[i], ws = strandWas(g, k, b, i === c - 1);
      if (ws && retDay(ws, k) >= g.since && retDay(ws, k) <= t && !gv[retKey(ws, k)]) r = ret(ws, k);
      else if (k.end && k.domain >= g.since && k.domain <= t && !gv[k.end]) r = exam(k); }
    // the start grade is asked after Form A, also the first time (the one in the set-up was a guess). Not when its lessons have begun, or
    // when the set-up says Form A was given before (its grade is then from the results) and the path is chosen too
    var asked = !!(g.ok || {})[b.id] && !(g.ok || {})["pop:" + b.id], ask = own0() && sGiven && !again && !asked && !(preset && g.way) && !begun(g, X);
    function own0() { return sl === g.strand; }
    var q = null, ix = -1, own = sl === g.strand;
    if (own) for (i = 0; i < L.length; i++) if (!isDone(g, X, L[i])) { q = L[i]; ix = i; break; }
    var bothDone = !!gv[rKey] && (!b.end || !!gv[b.end]), sDate = (g.moved || {})[sKey] || startDay(g, B, c);
    if (!r) {
      if (t < b.a) r = A("wait", { date: b.a, title: "Wait for " + b.name, why: "The first day is " + W().nice(b.a) + ". The strand assessment comes first.", req: false });
      else if (bothDone || (t > dd && t > b.z && !nx)) r = nx ? A("wait", { date: nx.a, req: false, title: (b.own ? "Strand" : "Domain") + " finished. Next: " + nx.name, why: "It starts " + W().nice(nx.a) + ". " + (nx.s.length && nx.s.indexOf(sl) < 0 ? "Give the strand assessment (Form A) before the first lesson." : "Check the start grade before the first lesson.") })
        : A("end", { req: false, title: "The year's " + (b.own ? "strands" : "domains") + " are finished", why: "Practice the skills the group still needs." });
      else if (gv[rKey]) r = exam(b);
      else if (t >= rd) r = ret(sl, b);
      else if (!sGiven) r = A("start", { key: sKey, date: sDate, title: "Give the strand assessment (Form A): " + nm(sl), why: (c && b.a > g.since ? nm(sl) + " is a new strand for this group. " : "") + "Form A shows where to start. It comes before the first lesson." });
      else if (!set || ask) r = A("place", { block_id: b.id, req: false, title: "Choose the start grade in " + nm(sl), why: "Use the " + (again ? "retest (Form B)" : "Form A") + " results.", first: X.from || (preset ? g.start : "") });
      else {
        var ck = null, last = ix > 0 ? L[ix - 1] : !q && L.length ? L[L.length - 1] : null, far = behind(g, X), must = far >= 3, G0 = GN[g.follow], way = WAYS[wayOf(g)];
        // the step check closes a grade: only between its last lesson and the next grade's first one, and only until given or skipped.
        // 3 or more grades behind: on every path, and until it is passed
        if ((must || wayOf(g) !== "catch") && last && (!q || last.grade !== q.grade)) { ck = ckOf(g, last.grade); if (gv[ck]) ck = null; }
        var un = ck ? missed(g, ck) : 0, form = un % 2 ? "B" : "A", LG = last ? GN[last.grade] : "", up = q ? "moves up to " + GN[q.grade] : ownX(X) ? "goes on" : "moves to the grade level lessons";
        if (ck && must && un && !(+g.chk[ck][1])) r = A("reteach", { key: ck, grade: last.grade, gate: last.grade, title: "Teach " + LG + " again, then give the step check", lead: "The group had every " + LG + " lesson.",
          why: "The group had every " + LG + " lesson. Teach again the lessons the group found hard. Then give the step check again (Form " + form + ")." });
        else if (ck && must) r = A("check", { key: ck, grade: last.grade, gate: last.grade, req: true, must: 1, form: form, title: un ? "Give the step check again: " + LG + " (Form " + form + ")" : "Give the step check: " + LG,
          why: "This group started " + far + " grades behind. It passes the check before it " + up + "." });
        else if (ck) r = A("check", { key: ck, grade: last.grade, form: "A", title: "Give the step check: " + LG, why: "The " + LG + " lessons are done. The step check shows if the group is ready to go on." });
        else if (q && q.extra) { var left = L.filter(function (x) { return x.grade === q.grade && !isDone(g, X, x); }).length;
          r = A("lesson", { key: q.key, lesson: q, extra: 1, gate: q.grade, title: "Teach: " + q.title, lead: "Full path for " + GN[q.grade] + ".",
            why: "Full path for " + GN[q.grade] + ". " + (left === 1 ? "This is the 1 lesson" : "These are the " + left + " lessons") + " the group has not had. Then give the step check again (Form " + (missed(g, ckOf(g, q.grade)) % 2 ? "B" : "A") + "). When it is passed, the group goes " + (!steps(g, X, ORDER[ORDER.indexOf(q.grade) + 1], wayOf(g)).length || (!ownX(X) && q.grade === g.follow) ? "on to the next step." : "back to the " + way + ".") }); }
        else if (q) { var ny = wayOf(g) === "catch" && passed(g, X, q.key) === "n", gl = L.filter(function (x) { return x.grade === q.grade; }), ps = must && last && last.grade !== q.grade && gv[ckOf(g, last.grade)] === "g";
          r = A(ny ? "full" : "lesson", { key: q.key, lesson: q, title: (ny ? "Teach the full lesson: " : "Teach: ") + q.title,
            why: ny ? "The group did not pass the short check yet. Teach the full lesson, then try the check again." : (q.whole ? GN[q.grade] + " has no Catch-up lessons in this strand, so it uses the Short path. " : "") + (ps ? GN[last.grade] + " is passed. " : "") + (q.whole ? WAYS.short : way) + " \u00b7 " + GN[q.grade] + ", lesson " + (gl.indexOf(q) + 1) + " of " + gl.length }); }
        else { var ownEnd = !ownX(X) && L.length && !!G0, short = ownEnd && last.grade !== g.follow, stay = "stay:" + sl + ":" + b.id;   // short: a strand that stops before the group's own grade
          if (ownEnd && !(g.ok || {})[stay]) r = A("move", { stay: stay, title: (short ? "This strand" : G0) + " is done. Move to the grade level lessons",
            why: g.name + " finished " + (short ? "every lesson" : "their own grade") + " in " + nm(sl) + ". They can join the " + G0 + " group now." });
          else r = A("practice", { date: rd, stay: ownEnd ? stay : "", title: "Practice until the strand retest", why: "Every lesson " + (ownEnd ? "up to " + GN[last.grade] : "on the " + way) + " is done. Practice the skills the group missed." }); }
      }
    }
    var earlier = r.key && (r.kind === "retest" || r.kind === "domain") && r.key !== rKey && r.key !== b.end;
    var at = { start: 0, place: 1, lesson: 1, full: 1, check: 1, reteach: 1, move: 1.5, practice: 1, retest: 2, domain: 3, wait: 4, end: 4 }[r.kind];
    if (r.kind === "wait" && t < b.a) at = 0;
    var ob = earlier ? B.filter(function (x) { return x.end === r.key || r.key.slice(-x.id.length) === x.id; })[0] || b : b;
    var os = earlier ? (r.kind === "retest" ? r.strand : strandWas(g, ob, b, ob === pv) || sl) : sl;
    r.order = [
      { name: "Assess", sub: again && !earlier ? (goesOn ? "Same strand as before" : "Done with the last retest") : "Form A, before lesson 1", date: earlier ? "" : again ? "" : sDate },
      { name: "Teach", sub: WAYS[wayOf(g)] + (own && r.kind !== "place" && fromG(g, X) ? " from " + GN[fromG(g, X)] : ""), date: "" },
      { name: "Retest", sub: "Form B, same strand", date: retDay(os, ob) },
      { name: "Domain assessment", sub: GN[g.follow] + ", " + ob.name, date: ob.domain }].slice(0, ob.end ? 4 : 3).map(function (o, i) { o.state = i < at ? "done" : i === at ? "now" : "later"; return o; });
    // a step the group never had keeps its number: no tick
    if (at >= 2) {
      if (!hadA(os, ob)) { r.order[0].state = "later"; r.order[0].sub = "Form A is not marked given"; r.order[0].date = ""; }
      if (!begun(os === g.strand ? g : Object.assign({}, g, { strand: os }), X)) { r.order[1].state = "later"; r.order[1].sub = "No lessons marked taught"; }
      if (at >= 3 && gv[retKey(os, ob)] !== "g") { r.order[2].state = "later"; r.order[2].sub = "Form B is not marked given"; }
    }
    r.orderOf = nm(os); r.t = t; r.block_id = ob.id;
    r.cur = b.id; r.curA = b.a; r.sl = sl; r.set = set && !ask; r.preset = preset || "";   // for My Teaching: the block, its strand, and whether the teacher has set it
    return r;
  }

  // ---------- a group that left the Intervention pathway: the tests it still has to take. Every group takes the strand retest and
  // the domain assessment, however late it began. owes: worked out on the day it moves, from the settings it had
  function owes(g, X) {
    X = X || ready; if (!X || !X.cal || !g || g.path !== "iv" || !g.strand || ownX(X)) return [];
    var t = W().today(), B = blocks(g, X), c = 0, gv = g.given || {}, out = []; B.forEach(function (b, i) { if (b.a <= t) c = i; }); if (g.dom) B.forEach(function (b, i) { if (b.id === g.dom) c = i; });
    B.slice(0, c + 1).forEach(function (k, i) {
      var s = i === c ? strandIn(g, k) : strandWas(g, k, B[c], i === c - 1), rk = "strand2:" + s + ":" + k.id, d = (g.moved || {})[rk] || k.retest0;
      if (s && (i === c || d >= g.since || (k.end && k.domain >= g.since)) && (!gv[rk] || (k.end && !gv[k.end]))) out.push({ s: s, b: k.id, f: g.follow, r: rk, e: k.end || "" });
    });
    return out;
  }
  function stillOf(g) { return g && g.path !== "iv" && Array.isArray(g.still) ? g.still.filter(function (x) { return !(g.given || {})[x.r] || (x.e && !(g.given || {})[x.e]); }) : []; }
  function note(g) { return !!g && g.path !== "iv" && (stillOf(g).length > 0 || !!(g.join && groupNow(g.join))); }
  // [{ kind, key, strand, dom, date, late, name }] in the order of their days
  function owed(g, X) {
    var t = X.t || W().today(), out = [], sn = (X.cal || {}).sn || {};
    stillOf(g).forEach(function (x) {
      var B = blocks(Object.assign({}, g, { follow: x.f }), Object.assign({}, X, { own: false })), k = B.filter(function (b) { return b.id === x.b; })[0], gv = g.given || {}, two = stillOf(g).length > 1; if (!k) return;
      if (!gv[x.r]) out.push({ kind: "retest", key: x.r, strand: x.s, date: (g.moved || {})[x.r] || k.retest0, name: "Strand retest (Form B)" + (two ? ": " + (sn[x.s] || x.s) : "") });
      if (x.e && !gv[x.e]) out.push({ kind: "domain", key: x.e, dom: x.e.split(":")[2], f: x.f, date: k.domain, name: GN[x.f] + " domain assessment" + (two ? ": " + k.name : "") });
    });
    out.forEach(function (o) { o.late = o.date < t; }); return out.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; });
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
  function now(g, X) { return plan(g, { cal: X.cal, pw: X.pw, ix: X.ix, cu: X.cu, pass: passOf(g), from: fromOf(g), own: ownOn(), gave: read("awsaj_setup_v2").a === "given", t: W().today() }); }
  function stepOf(g) { return on(g) && ready && ready.cal ? now(g, ready) : null; }   // null until the data is loaded

  // "Your path" (home/path.js) for this group: the step it is on, from the same plan; null for a group without the one next step
  var STEP = { start: 2, place: 3, lesson: 4, full: 4, check: 4, reteach: 4, move: 4, practice: 4, retest: 5, domain: 5, wait: 1, end: 5 };
  function pathOf(g) { if (!on(g)) return null; var r = stepOf(g); return { r: r, step: r ? STEP[r.kind] : 4, title: r ? r.title : "" }; }

  // ---------- the marks: My Teaching's own store when it is on the page, else the same saved groups
  function T() { return window.AwsajTeaching && window.AwsajTeaching.store ? window.AwsajTeaching : null; }
  function groupNow(id) { var L = T() ? T().store.get().groups : read(MKEY).groups; return (Array.isArray(L) ? L : []).filter(function (g) { return g && g.id === id; })[0] || null; }
  function groupsOn(strand) { var L = T() ? T().store.get().groups : read(MKEY).groups; return (Array.isArray(L) ? L : []).filter(function (g) { return g && g.name && on(g) && (!strand || g.strand === strand); }); }
  var SETS = ["path", "grade", "pace", "strand", "start", "follow"];
  function change(id, f) {   // f(group) edits it
    if (T()) { var g0 = JSON.parse(JSON.stringify(groupNow(id) || null)); if (!g0) return; f(g0); T().store.patch(id, g0); return; }
    var o = read(MKEY), g = (Array.isArray(o.groups) ? o.groups : []).filter(function (x) { return x && x.id === id; })[0]; if (!g) return;
    ["marks", "given", "ok"].forEach(function (k) { g[k] = g[k] && typeof g[k] === "object" ? g[k] : {}; });
    var w = { u: W().today() }, since = g.since; SETS.forEach(function (k) { w[k] = g[k] || ""; }); f(g);
    // keep the earlier settings, the same way as home/teaching.js logged()
    if (SETS.some(function (k) { return (g[k] || "") !== w[k]; })) { var a = Array.isArray(g.was) ? g.was : []; if (since < w.u && !(a.length && a[a.length - 1].u === w.u)) a.push(w); if (a.length || g.was) g.was = a.slice(-12); }
    try { localStorage.setItem(MKEY, JSON.stringify(o)); } catch (e) { }
    try { window.dispatchEvent(new Event("awsaj-teaching-change")); } catch (e) { }
  }
  function setPass(g, slug, v) {
    var o = read(CKEY); if (!v && !((o.marks || {})[g.id] || {})[slug]) return; o.marks = o.marks || {}; var m = o.marks[g.id] = o.marks[g.id] || {}; if (v) m[slug] = [v, W().today()]; else delete m[slug];
    try { localStorage.setItem(CKEY, JSON.stringify(o)); } catch (e) { } try { window.dispatchEvent(new Event("awsaj-catchup-change")); } catch (e) { }
  }
  function act(g, r, what, val) {
    if (what === "given" || what === "skip") change(g.id, function (x) { x.given[r.key] = what === "skip" ? "x" : "g"; });
    else if (what === "owed") change(g.id, function (x) { x.given[val] = "g"; });
    else if (what === "taught" || what === "skipped") change(g.id, function (x) { x.marks[r.key] = [what === "taught" ? "t" : "s", W().today()]; });
    else if (what === "pass") setPass(g, r.key, "p");
    else if (what === "not") setPass(g, r.key, "n");
    else if (what === "again") setPass(g, r.key, "");
    else if (what === "way") change(g.id, function (x) { x.way = val; });
    else if (what === "place") {   // val: "<grade> <path>"
      var v = String(val).split(" ");
      change(g.id, function (x) { x.strand = r.strand; x.start = v[0]; if (WAYS[v[1]]) x.way = v[1]; x.ok[r.block_id] = 1; delete x.ok["pop:" + r.block_id]; x.dom = ""; });
      // the Catch-up list's own "Start at" was picked before this: the new start grade counts
      var o = read(CKEY), sk = g.id + "|" + r.strand; if ((o.start || {})[sk]) { delete o.start[sk]; try { localStorage.setItem(CKEY, JSON.stringify(o)); } catch (e) { } try { window.dispatchEvent(new Event("awsaj-catchup-change")); } catch (e) { } }
    }
    else if (what === "ckpass") change(g.id, function (x) { x.given[r.key] = "g"; });
    else if (what === "ckundo") change(g.id, function (x) { delete x.given[r.key]; });   // Undo on the Catch-up path (lessons/intervention/catchup.js)
    else if (what === "cknot") change(g.id, function (x) {   // the lessons it has not had: the rest of the Full path, and the ones that were skipped
      var X = Object.assign({}, ready, { from: fromOf(g), own: false, pass: passOf(g) }), all = steps(g, X, r.grade, "full").concat(steps(g, X, r.grade, wayOf(g)));
      all.forEach(function (q) { if ((x.marks[q.key] || [])[0] === "s") delete x.marks[q.key]; });
      x.chk = x.chk && typeof x.chk === "object" ? x.chk : {}; x.chk[r.key] = [missed(x, r.key) + 1, all.some(function (q) { return !x.marks[q.key] && passed(g, X, q.key) !== "p"; }) ? 1 : 0, W().today()]; });
    else if (what === "ready") change(g.id, function (x) { x.chk[r.key][1] = 1; });
    else if (what === "stay") change(g.id, function (x) { x.ok[r.stay] = 1; });
    else if (what === "unstay") change(g.id, function (x) { delete x.ok[r.stay]; });
    else if (what === "move" || what === "join") { var J = what === "join" ? groupNow(val) : null, S = owes(g);
      // it starts where the grade's calendar is today; its earlier settings stay in "was"
      change(g.id, function (x) { x.path = "grade"; x.grade = J ? J.grade : g.follow; if (J) { x.pace = J.pace || "Standard"; x.join = J.id; } else delete x.join; x.still = S; x.since = W().today(); x.dom = ""; }); }
  }

  // ---------- My Teaching's own lists for this group (home/teaching.js view), so its week shows the same lessons as the card
  // the group as the step sees it: the strand of the domain now, and on the Catch-up path a passed lesson counts as taught
  function viewGroup(g, r) {
    var o = Object.assign({}, g, { strand: r.sl, start: r.set ? (wayOf(g) === "catch" && fromOf(g)) || g.start : "" });
    if (r.preset) { o.given = Object.assign({}, g.given); o.given[r.preset] = "g"; }
    if (r.sl !== g.strand) { var w = { u: r.curA > g.since ? r.curA : r.t }; SETS.forEach(function (k) { w[k] = g[k] || ""; }); if (g.was || ownOn()) o.was = (g.was || []).concat([w]); }
    if (wayOf(g) === "catch") { o.marks = Object.assign({}, g.marks); var P = passOf(g); Object.keys(P).forEach(function (k) { if (P[k][0] === "p" && !o.marks[k]) o.marks[k] = ["t", P[k][1] || ""]; }); }
    return o;
  }
  // the lessons of the path the group is on, as rows for My Teaching; [] while the new strand is not set
  function rowsOf(g, r) {
    if (!r.set || !ready) return [];
    var gi = ORDER.indexOf(r.gate);   // a step check to pass first: no lessons of the next grade in the week
    return lessons(g, Object.assign({}, ready, { from: fromOf(g) })).filter(function (q) { return gi < 0 || ORDER.indexOf(q.grade) <= gi; }).map(function (q) { var st = q.step || "";
      return { t: "l", key: /^t:/.test(q.key) ? "" : q.key, title: q.title, path: q.path, strand: g.strand, L: { wk: "", kind: "intervention", grade: q.grade, title: q.title, sub: [], path: q.path, sheet: q.sheet, step: st } }; });
  }

  // ---------- the card
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  var NEW = ' target="_blank" rel="noreferrer"';
  function files(g, r, X) {   // [[class, small word, name, href, title]]
    var A = window.AwsajAssess, as = X.as || {}, root = X.root || "", o = {}, u = function (h) { return !h ? "" : /^https?:/.test(h) ? h : root + h; };
    if (r.lesson) { var p = r.lesson.path, pw = "&pw=" + encodeURIComponent(g.strand); if (!p) return [];
      if (wayOf(g) === "catch" && r.kind === "lesson" && !r.extra && !r.lesson.whole) { var q = root + "lessons/intervention/catchup-paper.html?l=" + encodeURIComponent(r.key);
        return [["p", "Print", "Paper", q, "The short lesson's paper"], ["b", "Start", "15 minute lesson", root + p + "#slides" + pw + "&catch=" + encodeURIComponent(g.strand), "Open the short lesson on the board"], ["k", "Check", "Key", q + "&key", "The answers"]]; }
      return [r.lesson.sheet || wayOf(g) === "catch" ? ["p", "Student", "PDF", root + p + "#sheet" + pw, "The student sheet, in the lesson"] : null, ["b", "Teach", "Slides", root + p + "#slides" + pw, "The lesson slides"], ["w", "Small groups", "Group", root + p + "#slides&group" + pw, "The short lesson for 2 or 3 groups"]].filter(Boolean); }
    if (!A) return [];
    try {
      if (r.kind === "start" || r.kind === "retest") { var f = A.pick(A.strandTest(as.T || {}, r.strand)), F = r.kind === "start" ? "A" : "B"; o.p = f[F]; o.k = f[F + "Key"]; }
      // the calendar's key has the block's number, not the domain's letters
      else if (r.kind === "domain") { var eg = r.f || g.follow, bl = ((as.D || {}).exams || []).filter(function (x) { return A.gname(x.grade) === GN[eg] && (x.blocks || []).some(function (y) { return String(y.id) === r.dom; }); })[0], e = A.domainExam(as.D, eg, bl ? bl.domain : r.dom); if (e) { o.p = e.pre || e.post; o.k = e.pre ? e.preKey : e.postKey; } }
      else if (r.kind === "check") { var c = A.stepChecks(as.T || {}, g.strand, r.grade)[r.part || 0]; if (c) { var B = r.form === "B" && c.afterB; o.p = B ? c.afterB : c.afterA; o.k = B ? c.afterBKey : c.afterAKey; } }
      o.b = o.p && A.slidesHref ? A.slidesHref(o.p) : "";
    } catch (err) { }
    return [["p", "Print", "Paper", u(o.p), "The paper (PDF) to print"], ["b", "Show", "On the board", u(o.b), "Show the questions one at a time, with no answers"], ["k", "Check", "Key", u(o.k), "The answer key (PDF)"]].filter(function (x) { return x[3]; });
  }
  var TIP = { given: "Press after the assessment. The next step then shows.", skip: "Suggested: you can skip it", taught: "Press after the lesson. The next lesson then shows.", skipped: "Skip this lesson. It goes on the list to come back to.",
    pass: "Most of the group got both check questions right", not: "Teach the full lesson, then try the check again", again: "The full lesson is taught. Back to the short check.",
    ckpass: "The group passed the step check. It goes on.", cknot: "Not passed yet. The group gets the lessons of this grade it has not had. Then the check comes again.", ready: "The lessons are taught again. Show the step check.",
    move: "The group moves to the grade level pathway. Its marks stay, and both tests stay on its card.", stay: "Practice until the strand retest. You can move the group later.", unstay: "Show the choices again: move the group, or join a group" };
  function html(g, r, X, o, pk) {
    var w = W(), b = function (k, lab, cls) { return '<button type="button" class="ns-do ' + (cls || "") + '" data-ns-do="' + k + '" title="' + esc(TIP[k] || "") + '">' + lab + "</button>"; }, L = files(g, r, X), acts = "", teach = "", catching = wayOf(g) === "catch" && !r.extra && !(r.lesson || {}).whole, plan2 = "";
    if (L.length) acts += '<span class="ns-3" role="group" aria-label="Open it">' + L.map(function (x) { return '<a class="' + x[0] + '" href="' + esc(x[3]) + '"' + NEW + ' title="' + esc(x[4]) + '"><small>' + x[1] + "</small><b>" + x[2] + "</b></a>"; }).join("") + "</span>";
    // Fractions in Grades 4 and 5: the step check has a second paper (decimals and percents)
    var L2 = r.kind === "check" ? files(g, Object.assign({}, r, { part: 1 }), X) : [];
    if (L2.length) acts += '<span class="ns-3" role="group" aria-label="Part 2: decimals and percents">' + L2.map(function (x) { return '<a class="' + x[0] + '" href="' + esc(x[3]) + '"' + NEW + ' title="' + esc("Part 2, decimals and percents. " + x[4]) + '"><small>Part 2</small><b>' + x[2] + "</b></a>"; }).join("") + "</span>";
    if (r.must) acts += b("ckpass", "\u2713 Passed", "y") + b("cknot", "Not yet");
    else if (r.kind === "reteach") acts += b("ready", "Give the step check again", "y");
    else if (r.kind === "move") acts += b("move", "Move to the " + GN[g.follow] + " pathway", "y") + joinable(g).map(function (x) { return '<button type="button" class="ns-do" data-ns-do="join" data-ns-val="' + esc(x.id) + '" title="' + esc("Teach " + g.name + " together with " + x.name + ". " + g.name + " keeps its own card until both tests are given.") + '">Join my group: ' + esc(x.name) + "</button>"; }).join("") + b("stay", "Not now");
    else if (r.kind === "practice") acts += r.stay ? b("unstay", "Move to the grade level lessons") : "";
    else if (/^(start|retest|domain|check)$/.test(r.kind)) acts += b("given", "\u2713 Mark given", "y") + (r.kind === "check" ? b("skip", "Skip") : "");
    else if (r.kind === "full") acts += b("again", "\u2713 Taught. Try the check again", "y");
    else if (r.kind === "lesson") acts += catching ? b("pass", "\u2713 Passed", "y") + b("not", "Not yet") : b("taught", "\u2713 Taught", "y") + b("skipped", "Skip");
    else if (r.kind === "place") { var S = ((X.pw || {}).strands || []).filter(function (s) { return s.id === r.strand; })[0], gs = S ? S.rungs.map(function (x) { return x.grade; }) : ORDER;
      var fi = ORDER.indexOf(g.follow), top = gs.filter(function (x) { return ORDER.indexOf(x) <= fi; });
      top = top.length ? top : gs; pk = pk || {}; var G1 = top.indexOf(pk.g) >= 0 ? pk.g : top.indexOf(r.first) >= 0 ? r.first : "";
      acts += '<span class="ns-gr" role="group" aria-label="The start grade">' + top.map(function (x) { return '<button type="button" class="' + (x === G1 ? "on" : "") + '" aria-pressed="' + (x === G1) + '" data-ns-do="grade" data-ns-val="' + x + '" title="' + GN[x] + ' is the start grade in this strand">' + (x === G1 ? "\u2713 " : "") + GN[x] + "</button>"; }).join("") + "</span>";
      if (G1) { var free = ownX(X) || fi < 0, n = behind(g, X, G1), fit = free ? "" : fits(n), w1 = WAYS[pk.way] ? pk.way : fit || wayOf(g);
        plan2 = '<p class="ns-w ns-fit">' + (free ? "Choose the path." : "<b>" + GN[G1] + (n ? " is " + n_(n, "grade") + " behind " + GN[g.follow] : " is the group\u2019s own grade") + ".</b> The " + WAYS[fit] + " fits best. You can change it.") + "</p>" +
          '<div class="ns-pw" role="group" aria-label="The path">' + Object.keys(WAYS).map(function (k) { return '<button type="button" class="' + (k === w1 ? "on" : "") + '" aria-pressed="' + (k === w1) + '" data-ns-do="pway" data-ns-val="' + k + '"><b>' + WAYS[k] + "</b>" + (k === fit ? "<em>Suggested</em>" : "") + "<small>" + SAY[k] + ". " + FIT[k] + "</small></button>"; }).join("") + "</div>" +
          '<div class="ns-a"><button type="button" class="ns-do y" data-ns-do="place" data-ns-val="' + G1 + " " + w1 + '" title="The lessons start here">Start: ' + GN[G1] + ", " + WAYS[w1] + "</button></div>"; }
      // step 2 of the order names the grade and the path chosen above it, not the path the group had before
      teach = G1 ? WAYS[w1] + " from " + GN[G1] : g.way ? WAYS[wayOf(g)] : "Choose the grade and the path"; }
    var way = /^(lesson|full|practice)$/.test(r.kind) ? '<label class="ns-way">Path <select data-ns-way title="' + esc("The path this group follows. " + Object.keys(WAYS).map(function (k) { return WAYS[k] + ": " + SAY[k].toLowerCase() + "."; }).join(" ")) + '">' + Object.keys(WAYS).map(function (k) { return '<option value="' + k + '"' + (k === wayOf(g) ? " selected" : "") + ">" + WAYS[k] + "</option>"; }).join("") + "</select></label>" : "";
    var when = r.date && r.kind !== "wait" ? '<p class="ns-when' + (r.late ? " late" : "") + '"><b>' + esc(w.nice(r.date)) + "</b> \u00b7 " + esc(w.whenTxt(r.date)) + (r.late ? " \u00b7 not marked given yet" : "") + "</p>" : "";
    return '<div class="ns-k"><span>Next step for ' + esc(g.name) + "</span>" + (r.kind === "check" && !r.must ? w.tagHtml(false) : r.req ? w.tagHtml(true) : "") + "</div>" +
      '<h4 class="ns-t" data-ns-title>' + esc(r.title) + "</h4>" + when + '<p class="ns-w">' + (r.lead && r.why.indexOf(r.lead) === 0 ? "<b>" + esc(r.lead) + "</b>" + esc(r.why.slice(r.lead.length)) : esc(r.why)) + "</p>" + (acts || way ? '<div class="ns-a">' + acts + way + "</div>" : "") + plan2 +
      '<p class="ns-ok">In this order <span>' + esc(r.orderOf) + '</span></p><ol class="ns-o">' + r.order.map(function (x, i) { return '<li class="' + x.state + '"><i>' + (x.state === "done" ? "\u2713" : i + 1) + "</i><b>" + x.name + "</b><small>" + esc(teach && i === 1 ? teach : x.sub) + "</small>" + (x.date ? "<em>" + esc(w.nice(x.date)) + "</em>" : "") + "</li>"; }).join("") + "</ol>";
  }
  // the teacher's groups on the grade level pathway of this group's own grade
  function joinable(g) { var L = T() ? T().store.get().groups : read(MKEY).groups; return (Array.isArray(L) ? L : []).filter(function (x) { return x && x.id !== g.id && x.name && x.path !== "iv" && x.grade === g.follow && !x.join; }); }
  // a group that moved to the grade level pathway, or joined a group: what happened, and the tests still to give
  function noteHtml(g, X, o) {
    var w = W(), L = owed(g, X), J = g.join ? groupNow(g.join) : null, n = esc(g.name);
    var top = J ? '<p class="ns-w"><b>' + n + " joined " + esc(J.name) + ".</b> Teach them together: use the lessons on the " + esc(J.name) + " card. " + (L.length ? n + " keeps this card until both tests are given." : "Both tests are given. You can remove " + n + " in My groups.") + "</p>"
      : o.flat ? "" : '<p class="ns-w"><b>' + n + " is on the " + GN[g.grade] + " pathway now.</b> The lessons are in My Teaching.</p>";
    return (o.flat ? "" : '<div class="ns-k"><span>' + n + "</span></div>") + top + (L.length ? '<h4 class="ns-sh">Still to give</h4><ul class="ns-sl">' + L.map(function (x) { var f = files(g, x, X)[0];
      return '<li data-ns-still="' + esc(x.key) + '">' + w.tagHtml(true) + '<span class="ns-sn' + (x.late ? " late" : "") + '">' + esc(x.name) + " \u00b7 <b>" + esc(w.nice(x.date)) + "</b>" + (x.late ? " \u00b7 not marked given yet" : "") + "</span>" +
        '<span class="ns-sb">' + (f && f[0] === "p" ? '<a class="ns-pa" href="' + esc(f[3]) + '"' + NEW + ' title="' + esc(f[4]) + '">Paper</a>' : "") + '<button type="button" class="ns-do y" data-ns-do="owed" data-ns-val="' + esc(x.key) + '" title="Press after the assessment. It then leaves this list.">\u2713 Mark given</button></span></li>'; }).join("") + "</ul>" : "");
  }
  var CSS = ".ns{background:#fff;color:#1A1614;border:2.5px solid #1A1614;border-radius:12px;box-shadow:inset 0 0 0 3px #fff,inset 0 0 0 5px #F6C96A;padding:18px 20px;font-family:Archivo,system-ui,sans-serif;text-align:left;container-type:inline-size;min-width:0}" +
    ".ns *{box-sizing:border-box}.ns-k{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.ns-k>span:first-child{background:#1A1614;color:#F6C96A;font:700 12px/1 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;padding:6px 8px 5px;border-radius:4px}" +
    ".ns .ns-t{font:800 23px/1.2 Archivo,system-ui,sans-serif;margin:10px 0 4px;color:#1A1614}.ns-w,.ns-when{margin:0 0 4px;font-size:15.5px;line-height:1.4;color:#3B322A}.ns-when.late b{color:#B3261E}" +
    ".ns-a{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:12px 0 2px}.ns-3{display:inline-flex;border:2.5px solid #1A1614;border-radius:8px;overflow:hidden;box-shadow:2px 2px 0 #1A1614;max-width:100%}" +
    ".ns-3 a{display:flex;flex-direction:column;justify-content:center;padding:5px 14px;min-height:46px;text-decoration:none;color:#fff;line-height:1.15}.ns-3 a+a{border-left:2.5px solid #1A1614}.ns-3 .p{background:#2E7D32}.ns-3 .b{background:#1A1614}.ns-3 .k{background:#5B3FA8}.ns-3 .w{background:#fff;color:#1A1614}" +
    ".ns-3 small{font:700 12px/1.2 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:inherit}.ns-3 b{font-size:15.5px;white-space:nowrap}" +
    ".ns-do,.ns-gr button{min-height:46px;padding:0 16px;border-radius:8px;border:2px solid #1A1614;background:#fff;color:#1A1614;font:700 15.5px/1.2 Archivo,system-ui,sans-serif;cursor:pointer}.ns-do.y{background:#FFF1C9}.ns-do:hover,.ns-gr button:hover{background:#F6C96A}" +
    ".ns-gr{display:flex;flex-wrap:wrap;gap:8px}.ns-way{display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:#1A1614}.ns-way select{min-height:44px;font:600 15px Archivo,system-ui,sans-serif;border:2px solid #D6CDBD;border-radius:8px;background:#fff;color:#1A1614;padding:0 8px}" +
    ".ns-gr .on{background:#FFF1C9}.ns-fit{margin-top:12px}.ns-pw{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:10px 0 12px}.ns-pw button{position:relative;display:flex;flex-wrap:wrap;align-items:center;align-content:center;gap:4px 10px;min-height:62px;padding:10px 14px;border:2px solid #D6CDBD;border-radius:8px;background:#fff;color:#1A1614;text-align:left;font-family:Archivo,system-ui,sans-serif;cursor:pointer}" +
    ".ns-pw button:hover{border-color:#1A1614}.ns-pw .on{border:3px solid #1A1614;background:#FFF1C9;padding:9px 13px}.ns-pw b{font-size:16px;line-height:1.2}.ns-pw small{flex-basis:100%;font-size:14.5px;line-height:1.35;color:#3B322A}.ns-pw em{margin-left:auto;background:#1A1614;color:#F6C96A;font:700 12px/1 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;padding:5px 7px 4px;border-radius:4px}" +
    ".ns .ns-sh{font:800 17px/1.2 Archivo,system-ui,sans-serif;margin:10px 0 6px;color:#1A1614}.ns-sl{list-style:none;margin:0;padding:0}.ns-sl li{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;padding:7px 0;border-top:1.5px solid #D6CDBD}.ns-sn{flex:1 1 230px;font-size:15.5px;line-height:1.35}.ns-sn.late b{color:#B3261E}.ns-sb{display:inline-flex;gap:8px}" +
    ".ns-pa{display:inline-flex;align-items:center;min-height:46px;padding:0 16px;border-radius:8px;border:2px solid #1A1614;background:#2E7D32;color:#fff;font-weight:700;font-size:15.5px;text-decoration:none}" +
    ".ns :focus-visible{outline:3px solid #1F4E8C;outline-offset:2px}" +
    ".ns-ok{font:700 12px/1.2 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#6B4A00;margin:14px 0 6px}.ns-ok span{color:#5A524A;letter-spacing:.02em;text-transform:none}" +
    ".ns-o{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.ns-o li{border:1.5px solid #D6CDBD;border-radius:8px;padding:8px 10px;display:grid;grid-template-columns:auto 1fr;column-gap:8px;align-content:start;color:#1A1614;background:#fff}" +
    ".ns-o i{grid-row:1;width:26px;height:26px;border-radius:50%;border:2px solid #1A1614;display:grid;place-items:center;font:800 14px/1 Archivo,sans-serif;background:#fff}.ns-o b{align-self:center;font-size:15.5px;line-height:1.2}.ns-o small,.ns-o em{grid-column:1/-1;font-size:13.5px;line-height:1.35;color:#3B322A;margin-top:4px;font-style:normal}.ns-o em{font-weight:700;margin-top:1px}" +
    ".ns-o .now{background:#FFF1C9;border:2px solid #1A1614}.ns-o .now i{background:#F6C96A}.ns-o .done i{background:#1A1614;color:#fff}" +
    "@container (max-width:760px){.ns-pw{grid-template-columns:1fr}}@container (max-width:620px){.ns-o{grid-template-columns:1fr 1fr}.ns .ns-t{font-size:20px}}@container (max-width:380px){.ns-3{width:100%}.ns-3 a{flex:1;padding:5px 8px}.ns-3 b{white-space:normal}}" +
    ".ns.flat{border:0;border-radius:0;box-shadow:none;padding:14px 16px}";
  function css() { if (document.getElementById("awNextCss") || !document.head) return; var s = document.createElement("style"); s.id = "awNextCss"; s.textContent = CSS; document.head.appendChild(s); }

  // draw the card in el for the group with this id, and again after every change; o = { root, flat, onStep(r) }. Returns stop()
  function mount(el, id, o) {
    o = o || {}; css(); var X = null, live = true, last = "", pk = {};   // pk: the start grade and the path marked in the card, before "Start"
    var draw = function () {
      if (!live) return; var g = groupNow(id), r = g && on(g) && X && X.cal ? now(g, X) : null, nt = !r && g && X && X.cal && note(g), h = r ? html(g, r, X, o, pk) : nt ? noteHtml(g, X, o) : "";
      if (h === last) return; last = h;
      el.className = "ns" + (o.flat ? " flat" : ""); el.hidden = !h; el.innerHTML = h; el.__ns = r || (nt ? { kind: "note" } : null);
      if (r) { el.setAttribute("data-ns", id); el.setAttribute("data-ns-kind", r.kind); el.setAttribute("data-ns-key", r.key || ""); }
      else if (nt) { el.setAttribute("data-ns-note", id); el.removeAttribute("data-ns"); el.removeAttribute("data-ns-kind"); el.removeAttribute("data-ns-key"); }
      if (o.onStep) o.onStep(r, g);
    };
    var click = function (e) {
      var b = e.target.closest("[data-ns-do]"); e.stopPropagation();
      var a = e.target.closest("a"); if (a && el.__ns && el.__ns.lesson && window.AwsajCatchStore) { var g1 = groupNow(id); if (g1) window.AwsajCatchStore.setGroup(g1.strand, id); }
      if (!b || !el.__ns) return; e.preventDefault(); var g = groupNow(id), k = b.getAttribute("data-ns-do"), v = b.getAttribute("data-ns-val"), f = null;
      if (k === "grade") pk = { g: v }; else if (k === "pway") pk = { g: pk.g || (el.__ns || {}).first, way: v }; else { pk = {}; if (g) act(g, el.__ns, k, v); }
      draw(); if (k === "grade" || k === "pway") f = el.querySelector('[data-ns-do="' + k + '"][data-ns-val="' + v + '"]'); f = f || el.querySelector("[data-ns-do],a"); if (f) f.focus({ preventScroll: true });
    };
    var pick = function (e) { if (!e.target.matches("[data-ns-way]")) return; var g = groupNow(id); if (g) act(g, el.__ns, "way", e.target.value); draw(); };
    var store = function (e) { if (!e.key || e.key === MKEY || e.key === CKEY) setTimeout(draw, 0); };
    el.addEventListener("click", click); el.addEventListener("change", pick);
    window.addEventListener("awsaj-teaching-change", draw); window.addEventListener("awsaj-setup2", draw); window.addEventListener("awsaj-catchup-change", draw); window.addEventListener("storage", store);
    el.hidden = true; load(o.root).then(function (x) { X = x; draw(); });
    return function () { live = false; el.removeEventListener("click", click); el.removeEventListener("change", pick); window.removeEventListener("awsaj-teaching-change", draw); window.removeEventListener("awsaj-setup2", draw); window.removeEventListener("awsaj-catchup-change", draw); window.removeEventListener("storage", store); };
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
    R.useEffect(function () { var live = true, f = function (e) { if (!e || !e.key || e.key === CKEY) n[1](function (v) { return v + 1; }); }; load("").then(function (x) { if (live) s[1](x); });
      window.addEventListener("storage", f); window.addEventListener("awsaj-catchup-change", f); window.addEventListener("awsaj-teaching-change", f); window.addEventListener("awsaj-setup2", f); return function () { live = false; window.removeEventListener("storage", f); window.removeEventListener("awsaj-catchup-change", f); window.removeEventListener("awsaj-teaching-change", f); window.removeEventListener("awsaj-setup2", f); }; }, []);
    return s[0];
  }

  window.AwsajNext = { on: on, note: note, owes: owes, stillOf: stillOf, owed: owed, act: act, cardHtml: html, noteHtml: noteHtml, SAY: SAY, FIT: FIT, pathOf: pathOf, useData: useData, groupNow: groupNow, stepOf: stepOf, viewGroup: viewGroup, rowsOf: rowsOf, setPass: setPass, ownOn: ownOn, plan: plan, now: now, load: load, lessons: lessons, passOf: passOf, fromOf: fromOf, groupsOn: groupsOn, wayOf: wayOf, mount: mount, Card: Card, WAYS: WAYS, GN: GN };
})();
