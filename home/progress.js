/* The class Progress page (Tim, 13 Dec; design doc "Class Progress page: agreed design"; mockups
   /mnt/project-files/progress-page/mockups/final-progress-page.png and many-classes.png).
   One page per class (a class = one group the teacher made and named). The store is window.AwsajProgress
   (lessons/player/progress_store.js): step 1 saves in this browser; the database sync with name + PIN is step 2.
   Loaded by index.html after home/home.js; the app shows it for the route {p: "progress"} (top bar: Progress).
   It only defines things: the app's globals (React, PACING, GRADES, maGradePlan, customLesson, maBlockExam, MaIc,
   MaGlancePop, AwsajHome, AwsajPathway) are read when it renders.

   The page: class tabs (All classes, one per class, + Add a class; no tabs with one class) · Today's lessons (from BOTH
   pathways: the next grade level lesson, and the pathway strand's Review + Teach) · Working on (the items the teacher
   ticked) + Change · one summary card per item (count, bar, Next lesson) · the lists, folded, one open at a time:
   the B2 progress bars (taught = solid, not taught = outlined, gold dot = critical) with the tests (strand assessment,
   Pre, weekly Quiz, Post: ticked "given" only). On a class's own page a tap marks that class (no which-class pop-up). */
(function () {
  "use strict";
  var EV = "awsaj-progress-change";
  var ORDER = ["PK", "K", "G1", "G2", "G3", "G4", "G5"];
  var GNAME = { PK: "PK4", K: "Kindergarten", G1: "Grade 1", G2: "Grade 2", G3: "Grade 3", G4: "Grade 4", G5: "Grade 5" };
  var DOM_COL = { CC: "#F6C96A", OA: "#F2A99F", NBT: "#B9D2AE", NF: "#DDB9D6", MD: "#AFC4E0", G: "#C4BCE6" };
  var QUIZ_EVERY = 3;     // a pathway week = 3 new lessons + a review day with the weekly quiz
  function h() { return React.createElement.apply(React, arguments); }
  function AP() { return window.AwsajProgress; }
  function Ic(n, s) { return typeof MaIc === "function" ? h(MaIc, { n: n, s: s || 20 }) : null; }
  function slugOf(p) { return String(p || "").replace(/\/$/, "").split("/").pop(); }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
  // index.html#progress (the link from a lesson or a strand page): open the app on this page. After home.js, which
  // starts a new visit on Today.
  if (/^#progress\b/.test(location.hash)) { try { localStorage.setItem("awsaj_route", JSON.stringify({ p: "progress" })); history.replaceState(null, "", location.pathname + location.search); } catch (e) { } }

  // ---------- data: the pathways, the lesson index, the units (loaded once)
  var cache = {};
  function once(k, f) { if (!cache[k]) cache[k] = f(); return cache[k]; }
  function getJson(u, d) { return fetch(u).then(function (r) { return r.ok ? r.json() : d; }).catch(function () { return d; }); }
  function loadAll() {
    return once("all", function () {
      return Promise.all([getJson("lessons/intervention/pathways.json", { strands: [] }),
        getJson("lessons/index.json", { lessons: [] }).then(function (d) { var by = {}; (d.lessons || []).forEach(function (l) { by[l.id] = l; }); return by; }),
        window.AwsajAssess ? window.AwsajAssess.load("").then(function (x) { return x || {}; }, function () { return {}; }) : Promise.resolve({})])
        .then(function (a) { return { pw: a[0], ix: a[1], as: a[2] }; });
    });
  }
  function useData() { var s = React.useState(null); React.useEffect(function () { var on = true; loadAll().then(function (d) { if (on) s[1](d); }); return function () { on = false; }; }, []); return s[0]; }
  function useStore() { var s = React.useState(0); React.useEffect(function () { var f = function () { s[1](function (v) { return v + 1; }); }; window.addEventListener(EV, f); return function () { window.removeEventListener(EV, f); }; }, []); return s[0]; }
  function strandCol(id) { var c = (window.AwsajStrandCol || {})[id]; return c ? c[0] : "#9AA5B4"; }
  function vars(fill) { var GL = (window.AwsajPathway || {}).glance; return { "--sf": fill, "--sd": GL ? GL.darker(fill) : "#4D5B6B", "--st": GL ? GL.tint(fill) : "#EEE" }; }

  // ---------- the lists. A list = {id, kind, name, sub, color, start: [tests], rows: [{id, name, off, items}], end: [tests]}
  // an item = a lesson {t:"l", key, title, path, crit, L} or a test {t:"a", key, label, full, cls}
  var memo = {};
  function gradeLists(grade, pace, D) {
    var k = grade + "|" + pace; if (memo[k]) return memo[k];
    var pg = (window.PACING || {}).grades && PACING.grades[grade]; if (!pg || typeof maGradePlan !== "function") return [];
    var IU = (D.as && D.as.IU) || {}, LU = (IU.lesson_unit || {})[grade] || {}, UN = IU.units || {};
    var plan = maGradePlan(pg, pace.toLowerCase(), LU, UN), nDom = 0;
    var out = plan.order.map(function (b) {
      var B = plan.blocks[b], u = B.u; if (u.kind !== "enrich") nDom++;
      var ls = B.rows.map(function (r) {
        var st = r.st, cl = typeof customLesson === "function" ? customLesson(st.g || grade, st.n, u.kind ? (st.b == null ? undefined : st.b) : b, st.s, st.wk) : null;
        var bits = []; if (r.id) bits.push("Unit: " + ((UN[r.id] || {}).name || r.id)); (st.c || []).forEach(function (x) { bits.push(x); });
        var L = { st: st, kind: "grade", wk: r.wk, grade: grade, title: st.n, sub: bits, path: cl ? cl.path : "", sheet: cl ? cl.sheet : "", extra: cl ? cl.extra : "", unit: r.id || "", block: b };
        // a review lesson with its own day (step key on) is marked on its own: the first time it was taught does not tick it
        return { t: "l", key: cl ? slugOf(cl.path) + (st.rv && st.on != null ? "." + r.wk : "") : "", title: st.n, path: cl ? cl.path : "", crit: !!st.p, wk: r.wk, si: st.si, unit: r.other ? "" : r.id, L: L };
      });
      var lastOfWk = {}; ls.forEach(function (x, i) { if (!(x.L.st.rv && x.L.st.on != null)) lastOfWk[x.wk] = i; });   // a week that only repeats lessons has no quiz
      var withQuiz = function (idx) { var a = []; idx.forEach(function (i) { a.push(ls[i]); if (lastOfWk[ls[i].wk] === i && u.kind !== "enrich") a.push({ t: "a", key: "wq:" + grade + ":" + ls[i].wk, label: "Quiz", full: "Weekly quiz, " + ls[i].wk, cls: "quiz" }); }); return a; };
      var rows = (B.main || []).map(function (id) {
        var idx = []; ls.forEach(function (x, i) { if (x.unit === id) idx.push(i); }); if (!idx.length) return null;
        var I = plan.unitInfo[id] || {}, items = withQuiz(idx), nm = (UN[id] || {}).name || id;
        if (I.first && I.first.b === b) items.unshift({ t: "a", key: "upre:" + id, label: "Pre", full: "Unit pre-assessment: " + nm, cls: "pre" });
        if (I.end && I.end.b === b) items.push({ t: "a", key: "upost:" + id, label: "Post", full: "Unit post-assessment: " + nm, cls: "post" });
        return { id: id, name: nm, items: items };
      }).filter(Boolean);
      var rest = []; ls.forEach(function (x, i) { if (!rows.some(function (r) { return r.id === x.unit; })) rest.push(i); });
      if (rest.length) rows.push({ id: "_", name: rows.length ? "Other lessons in this " + (u.kind === "enrich" ? "block" : "domain") : "Lessons", items: withQuiz(rest) });
      var start = [], seen = {};
      (B.main || []).forEach(function (id) { var sl = (UN[id] || {}).strand_slug, I = plan.unitInfo[id] || {}; if (sl && !seen[sl] && I.first && I.first.b === b) { seen[sl] = 1; start.push({ t: "a", key: "strand:" + sl, label: "Strand assessment: " + ((UN[id] || {}).strand || sl), full: "Strand assessment: " + ((UN[id] || {}).strand || sl), cls: "strand" }); } });
      var end = typeof maBlockExam === "function" && maBlockExam(pg, u) ? [{ t: "a", key: "exam:" + grade + ":" + b, label: "Domain assessment", full: "CCSS domain assessment: " + u.n, cls: "ccss" }] : [];
      return { id: "d:" + b, b: b, kind: u.kind === "enrich" ? "enrich" : "domain", pathway: "grade", name: u.n || "Block " + (B.bi + 1), sub: (u.kind === "enrich" ? "Enrichment" : "Domain " + nDom) + " · " + GNAME[grade] + " · " + u.a + " to " + u.z,
        color: DOM_COL[u.dom] || "#F6C96A", dom: u.dom || "", start: start, rows: rows, end: end, lessons: ls, href: null, grade: grade,
        // the pacing these dates follow and the block's assessments at their own steps (index.html maStepDay / maBlockTests)
        tr: pace, tAt: typeof maBlockTests === "function" ? maBlockTests(pg, grade, pace, b, B.main || []) : {} };
    });
    if (D.as && D.as.IU) memo[k] = out;
    return out;
  }
  function strandList(id, D, startG) {
    var S = (D.pw.strands || []).find(function (s) { return s.id === id; }); if (!S) return null;
    var rows = S.rungs.map(function (R) {
      var steps = R.steps.filter(function (st) { return st.short; }), items = [], n = 0;
      if (!steps.length) return null;
      items.push({ t: "a", key: "pre:" + id + ":" + R.grade, label: "Pre", full: GNAME[R.grade] + " step check, before", cls: "pre" });
      steps.forEach(function (st, i) {
        var l = (st.lessons || []).map(function (x) { return D.ix[x]; }).filter(Boolean)[0] || null;
        var L = { wk: "", kind: "intervention", grade: R.grade, title: st.title, sub: [st.unit_name ? "Unit: " + st.unit_name : "", st.ccss || ""].filter(Boolean), path: l ? l.path : "", sheet: l ? l.sheet : "", extra: l ? l.extra : "", step: st.step };
        items.push({ t: "l", key: l ? slugOf(l.path) : "", title: st.title, path: l ? l.path : "", crit: !!st.critical, L: L, strand: id }); n++;
        if (n % QUIZ_EVERY === 0 && i < steps.length - 1) items.push({ t: "a", key: "quiz:" + id + ":" + R.grade + ":" + (n / QUIZ_EVERY), label: "Quiz", full: GNAME[R.grade] + " weekly quiz " + (n / QUIZ_EVERY), cls: "quiz" });
      });
      items.push({ t: "a", key: "post:" + id + ":" + R.grade, label: "Post", full: GNAME[R.grade] + " step check, after", cls: "post" });
      return { id: R.grade, name: GNAME[R.grade] || R.grade, items: items, off: !!(startG && ORDER.indexOf(R.grade) < ORDER.indexOf(startG)) };
    }).filter(Boolean);
    var ls = []; rows.forEach(function (r) { if (!r.off) r.items.forEach(function (x) { if (x.t === "l") ls.push(x); }); });
    return { id: "s:" + id, strand: id, kind: "strand", pathway: "iv", name: S.name, sub: "Intervention strand" + (startG ? " · starting at " + GNAME[startG] : ""), color: strandCol(id),
      start: [{ t: "a", key: "strand:" + id, label: "Strand assessment", full: "Strand assessment: " + S.name, cls: "strand" }], rows: rows, end: [], lessons: ls, href: "lessons/intervention/" + id + "/", startG: startG || null };
  }
  // the lists a class works on (only what the teacher ticked)
  function listsOf(c, D) {
    var P = AP(), pk = P.picks(c.id), out = [];
    if (pk.grade) gradeLists(pk.grade, pk.pace, D).forEach(function (l) { if (!pk.domains || pk.domains.indexOf(l.b) >= 0) out.push(l); });
    pk.strands.forEach(function (id) { var l = strandList(id, D, P.startGrade(c.id, id)); if (l) out.push(l); });
    return out;
  }
  function stats(c, l) {
    var P = AP(), done = 0, next = null, last = null;
    l.lessons.forEach(function (x) { if (x.key && P.isTaught(c.id, x.key)) { done++; if (!next) last = x; } else if (!next && x.key) next = x; });
    return { done: done, n: l.lessons.length, next: next, last: last };
  }
  // Today's lessons for a class: the next grade level lesson (first not taught, in the ticked domains in order), and for
  // the pathway the strand worked on now (the one marked last, else the first ticked): Review = the lesson before, Teach = the next
  function todayOf(c, lists) {
    var P = AP(), out = [], g = lists.filter(function (l) { return l.pathway === "grade"; }), iv = lists.filter(function (l) { return l.pathway === "iv"; });
    for (var i = 0; i < g.length; i++) { var s = stats(c, g[i]); if (s.next) { out.push({ id: "grade", label: "Grade level", list: g[i], teach: s.next }); break; } }
    if (iv.length) {
      var best = null, when = 0;
      iv.forEach(function (l) { l.lessons.forEach(function (x) { var t = x.key ? P.taughtWhen(c.id, x.key) : 0; if (t > when) { when = t; best = l; } }); });
      var L = best && stats(c, best).next ? best : iv.find(function (l) { return stats(c, l).next; });
      if (L) { var st = stats(c, L); out.push({ id: "iv", label: "Intervention", list: L, teach: st.next, review: st.last }); }
    }
    return out;
  }

  // The page itself is home/teaching.js (My Teaching, browser only: Tim, 16 Dec). This file keeps the lesson lists.
  window.AwsajProgressPage = { gradeLists: gradeLists, strandList: strandList, listsOf: listsOf, todayOf: todayOf, loadAll: loadAll };
})();
