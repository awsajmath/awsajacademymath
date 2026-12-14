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
        return { t: "l", key: cl ? slugOf(cl.path) : "", title: st.n, path: cl ? cl.path : "", crit: !!st.p, wk: r.wk, unit: r.other ? "" : r.id, L: L };
      });
      var lastOfWk = {}; ls.forEach(function (x, i) { lastOfWk[x.wk] = i; });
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
      var end = typeof maBlockExam === "function" && maBlockExam(pg, u) ? [{ t: "a", key: "exam:" + grade + ":" + b, label: "Domain exam", full: "CCSS domain exam: " + u.n, cls: "ccss" }] : [];
      return { id: "d:" + b, b: b, kind: u.kind === "enrich" ? "enrich" : "domain", pathway: "grade", name: u.n || "Block " + (B.bi + 1), sub: (u.kind === "enrich" ? "Enrichment" : "Domain " + nDom) + " · " + GNAME[grade] + " · " + u.a + " to " + u.z,
        color: DOM_COL[u.dom] || "#F6C96A", start: start, rows: rows, end: end, lessons: ls, href: null, grade: grade };
    });
    if (D.as && D.as.IU) memo[k] = out;
    return out;
  }
  function strandList(id, D, startG) {
    var S = (D.pw.strands || []).find(function (s) { return s.id === id; }); if (!S) return null;
    var rows = S.rungs.map(function (R) {
      var steps = R.steps.filter(function (st) { return st.kind === "core"; }), items = [], n = 0;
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

  // ---------- small pieces
  function Bar(props) {   // a thin bar: done of n
    var pct = props.n ? Math.round(100 * props.done / props.n) : 0;
    return h("div", { className: "pg-thin", role: "img", "aria-label": props.done + " of " + props.n + " lessons taught", style: { "--sf": props.color } }, h("i", { style: { width: pct + "%" } }));
  }
  function LessonActs(props) {   // Teach / Parts / Stations (the home page's own buttons) + Mark taught for this class
    var x = props.x, c = props.c, P = AP(), on = P.isTaught(c.id, x.key), TP = window.AwsajHome && AwsajHome.TeachParts;
    return h("div", { className: "pg-acts" },
      TP ? h(TP, { L: x.L }) : x.path ? h("a", { className: "ll-b pri", href: x.path + "#slides", target: "_blank", rel: "noreferrer" }, "Teach") : null,
      x.key && !props.noMark ? h("button", { type: "button", className: "ll-b pg-mark" + (on ? " on" : ""), "data-pg-mark": x.key, "aria-pressed": on, title: on ? "Taught for " + c.name + ". Tap to undo." : "Mark taught for " + c.name,
        onClick: function () { P.mark(c.id, x.key, !on); } }, Ic("check", 18), on ? "Taught" : "Mark taught") : null);
  }
  function TodayRows(props) {
    var c = props.c, T = props.today;
    if (!T.length) return h("p", { className: "pg-none", "data-pg-today-none": 1 }, props.empty || "Every lesson in this group's lists is marked taught.");
    return h("div", { className: "pg-today", "data-pg-today": c.id }, T.map(function (t) {
      var line = function (kind, x) { return h("div", { className: "pg-tl", key: kind, "data-pg-line": kind },
        h("span", { className: "pg-tag mono " + kind.toLowerCase() }, kind), h("div", { className: "pg-tt" }, h("b", null, x.title), h("small", null, (x.L.sub || []).join(" · "))),
        h(LessonActs, { x: x, c: c, noMark: kind === "Review" })); };
      return h("article", { key: t.id, className: "pg-trow", "data-pg-pathway": t.id, style: { "--sf": t.list.color } },
        h("div", { className: "pg-tk" }, h("span", { className: "mono" }, t.label), h("b", null, t.list.name), t.id === "iv" && t.teach.L.grade ? h("small", null, GNAME[t.teach.L.grade]) : null),
        h("div", { className: "pg-tls" }, t.review ? line("Review", t.review) : null, line("Teach", t.teach)));
    }));
  }

  // ---------- one list's bars (B2): one row per unit or grade, one block per lesson, the tests between
  function Bars(props) {
    var l = props.l, c = props.c, P = AP(), popS = React.useState(null), pop = popS[0], setPop = popS[1], peekS = React.useState(false), n = 0;
    var Pop = typeof MaGlancePop === "function" ? MaGlancePop : null;
    var tap = function (x, src) { return function (e) { var at = e.currentTarget; setPop(pop && pop.src === src ? null : { x: x, src: src, at: at }); }; };
    var test = function (x, i) { var on = P.isGiven(c.id, x.key), src = x.key;
      return h("button", { key: "a" + i + x.key, type: "button", className: "gb-as k-" + x.cls + (on ? " pg-given" : ""), "data-pg-test": x.key, "data-glance-pop": "pg", "aria-haspopup": "dialog", "aria-expanded": pop && pop.src === src ? "true" : "false",
        "aria-label": x.full + (on ? ", given" : ", not given yet"), onClick: tap(x, src) }, on ? h("span", { className: "pg-ck", "aria-hidden": true }, "✓") : null, x.label); };
    var block = function (x) { n++; var on = !!(x.key && P.isTaught(c.id, x.key)), src = "l" + n + x.key, num = n;
      return h("button", { key: src, type: "button", className: "gb-c" + (on ? " done" : "") + (x.key ? "" : " nb"), "data-pg-block": x.key, "data-glance-pop": "pg", "aria-haspopup": "dialog", "aria-expanded": pop && pop.src === src ? "true" : "false",
        "aria-label": "Lesson " + num + ": " + x.title + (x.crit ? ", critical" : "") + (x.key ? "" : ", not built yet") + (on ? ", taught" : ""), onClick: tap(Object.assign({ num: num }, x), src) }, num, x.crit ? h("i", { className: "gb-dot" }) : null); };
    var off = l.rows.filter(function (r) { return r.off; }), longest = Math.max.apply(null, [1].concat(l.rows.map(function (r) { return r.items.length; })));
    var x = pop && pop.x, on = x && (x.t === "l" ? P.isTaught(c.id, x.key) : P.isGiven(c.id, x.key));
    return h("section", { className: "ll-map gb pg-bars", "data-pg-bars": l.id, style: Object.assign({ "--gb-n": Math.min(longest, 24) }, vars(l.color)) },
      l.start.length ? h("div", { className: "gb-srow" }, h("span", { className: "pwg-lab" }, "Start"), l.start.map(test), h("small", null, "it shows where each student starts")) : null,
      off.length ? h("div", { className: "sg-fold pg-fold", "data-pg-fold": peekS[0] ? "shown" : "hidden" }, h("span", null, h("b", null, off.map(function (r) { return r.name; }).join(", ")), peekS[0] ? " shown faded: below this group's start (" + GNAME[l.startG] + ")" : " hidden (starting at " + GNAME[l.startG] + ")"),
        h("button", { type: "button", "aria-expanded": peekS[0], onClick: function () { peekS[1](!peekS[0]); } }, peekS[0] ? "Hide" : "Show")) : null,
      l.rows.map(function (r) {
        if (r.off && !peekS[0]) return null;
        var ls = r.items.filter(function (i) { return i.t === "l"; }), d = ls.filter(function (i) { return i.key && P.isTaught(c.id, i.key); }).length;
        var first = r.items[0], last = r.items[r.items.length - 1], mid = r.items.filter(function (i, k) { return !((k === 0 && i.cls === "pre") || (k === r.items.length - 1 && i.cls === "post")); });
        return h("div", { key: r.id, className: "gb-unit" + (r.off ? " pg-faded" : ""), "data-pg-row": r.id },
          h("div", { className: "gb-uh" }, h("strong", null, r.name), h("span", null, plural(ls.length, "lesson")), h("em", null, d + " of " + ls.length + " taught")),
          h("div", { className: "gb-line" }, first && first.cls === "pre" ? test(first, 0) : null,
            h("div", { className: "gb-ls" }, mid.map(function (i, k) { return i.t === "l" ? block(i) : test(i, k); })),
            last && last.cls === "post" ? test(last, 1) : null));
      }),
      l.end.length ? h("div", { className: "gb-srow end" }, h("span", { className: "pwg-lab" }, "End"), l.end.map(test)) : null,
      h("p", { className: "gb-srow gb-key", "aria-hidden": true }, h("span", null, h("i", { className: "gb-sw t" }), h("b", null, "Taught")), h("span", null, h("i", { className: "gb-sw n" }), "Not taught yet"),
        h("span", null, h("i", { className: "gb-dot" }), "Critical lesson"), h("span", null, h("i", { className: "gb-sw nb" }), "Not built yet"), h("span", null, h("b", null, "✓"), " on a test = given")),
      pop && Pop ? h(Pop, { at: pop.at, cls: "gb-pop", kicker: x.t === "l" ? "Lesson " + x.num + " · " + c.name : "Assessment · " + c.name, title: x.t === "l" ? x.title : x.full, onClose: function () { setPop(null); } },
        h("div", { className: "pwl-pb gb-mark", "data-pg-pop": x.key || "none" },
          x.t === "l" && x.L.sub && x.L.sub.length ? h("p", { className: "gb-cd" }, x.L.sub.join(" · ")) : null,
          x.t === "l" && x.crit ? h("p", { className: "gb-why" }, h("i", { className: "gb-dot" }), h("span", null, h("b", null, "Critical lesson."), " Later lessons build on it.")) : null,
          h("div", { className: "gb-bt" },
            x.t === "l" ? (x.key ? h("button", { type: "button", className: "gb-mk" + (on ? " on" : ""), "data-pg-pop-mark": 1, "aria-pressed": !!on, onClick: function () { P.mark(c.id, x.key, !on); } }, on ? "Taught ✓" : "Mark as taught") : h("span", { className: "ll-b ll-off", "aria-disabled": true }, "Not built yet"))
              : h("button", { type: "button", className: "gb-mk" + (on ? " on" : ""), "data-pg-pop-give": 1, "aria-pressed": !!on, onClick: function () { P.give(c.id, x.key, !on); } }, on ? "Given ✓" : "Mark as given"),
            x.t === "l" && x.path ? h("a", { className: "ll-b gb-open", href: x.path + "#slides" + (x.strand ? "&pw=" + encodeURIComponent(x.strand) : ""), target: "_blank", rel: "noreferrer", "data-open-lesson": x.path }, "Open lesson") : null,
            x.t === "a" && l.href ? h("a", { className: "ll-b gb-open", href: l.href, target: "_blank", rel: "noreferrer" }, "Open the strand's tests") : null),
          h("p", { className: "gb-fine", role: "status" }, x.t === "l" ? (on ? "Taught for " + c.name + ". It shows on every page that lists this lesson." : "Marks it for " + c.name + " only.") : (on ? "Ticked as given for " + c.name + "." : "Only a tick: no dates and no scores are kept.")))) : null);
  }

  // ---------- the open list's lessons under its bars (Tim, 14 Dec: "show the lessons below just like the pathway"): one
  // card per unit or grade, one row per lesson with the lesson list's own buttons; a test is a slim line with its tick.
  // Mark taught marks THIS class (data-awp-own: the store's which-class Taught button stays off these rows).
  function Lessons(props) {
    var l = props.l, c = props.c, P = AP(), n = 0;
    var lb = function (href, icon, label, pri, title) { return h("a", { className: "ll-b" + (pri ? " pri" : ""), href: href, target: "_blank", rel: "noreferrer", title: title }, Ic(icon, 18), label); };
    return h("div", { className: "pg-lessons", "data-pg-lessons": l.id, style: vars(l.color) }, l.rows.map(function (r) {
      if (r.off) return null;
      var ls = r.items.filter(function (i) { return i.t === "l"; }), d = ls.filter(function (i) { return i.key && P.isTaught(c.id, i.key); }).length;
      return h("section", { key: r.id, className: "pg-lcard", "data-pg-lrow": r.id },
        h("h4", null, h("b", null, r.name), h("span", null, plural(ls.length, "lesson")), h("em", null, d + " of " + ls.length + " taught")),
        r.items.map(function (x, k) {
          if (x.t === "a") { var gv = P.isGiven(c.id, x.key);
            return h("div", { key: "a" + k, className: "pg-arow" + (gv ? " on" : "") }, h("span", { className: "mono" }, x.label), h("span", null, x.full),
              h("button", { type: "button", className: "ll-b pg-mark" + (gv ? " on" : ""), "aria-pressed": gv, "data-pg-give": x.key, onClick: function () { P.give(c.id, x.key, !gv); } }, Ic("check", 18), gv ? "Given" : "Mark given")); }
          n++; var on = !!(x.key && P.isTaught(c.id, x.key)), sub = (x.L.sub || []).join(" · ");
          return h("div", { key: "l" + k, className: "ll-ls pg-lrow" + (on ? " done" : ""), "data-pg-lesson": x.key },
            h("span", { className: "pg-num" + (on ? " on" : "") }, n, x.crit ? h("i", { className: "gb-dot" }) : null),
            h("div", { className: "t" }, h("b", null, x.title), sub ? h("small", null, sub) : null),
            x.path ? h("div", { className: "ll-lb", "data-awp-own": 1 },
              h("button", { type: "button", className: "ll-b pg-mark" + (on ? " on" : ""), "aria-pressed": on, "data-pg-mark": x.key, title: on ? "Taught for " + c.name + ". Tap to undo." : "Mark taught for " + c.name, onClick: function () { P.mark(c.id, x.key, !on); } }, Ic("check", 18), "Taught"),
              x.L.sheet ? lb(x.L.sheet, "sheet", "Sheet", false, "The student sheet") : null,
              lb(x.path + "#slides" + (x.strand ? "&pw=" + encodeURIComponent(x.strand) : ""), "play", "Slides", true, "The lesson slides, with pens, tools and teacher notes"),
              window.AwsajHome && AwsajHome.openParts ? h("button", { type: "button", className: "ll-b", "aria-haspopup": "dialog", title: "Parts: warm-up, lesson, exit ticket, homework, practice, assessment", onClick: function () { AwsajHome.openParts(x.L); } }, Ic("sheet", 18), "Parts") : null)
              : h("span", { className: "ll-none" }, "Not built yet"));
        }));
    }));
  }
  // ---------- the picker: make a class, or change what it works on
  function Picker(props) {
    var P = AP(), D = props.D, c = props.c, pk0 = c ? P.picks(c.id) : { grade: "", pace: "Standard", domains: null, strands: [] };
    var nameS = React.useState(c ? c.name : ""), gS = React.useState(pk0.grade), paceS = React.useState(pk0.pace), domS = React.useState(pk0.domains), strS = React.useState(pk0.strands), errS = React.useState(""), delS = React.useState(false);
    // where the class starts in each ticked strand (Tim, 14 Dec): picked right here, changeable any time; "" = all grades
    var stS = React.useState(function () { var o = {}; if (c) pk0.strands.forEach(function (id) { o[id] = P.startGrade(c.id, id) || ""; }); return o; });
    var ref = React.useRef(null);
    React.useEffect(function () { var k = function (e) { if (e.key === "Escape") { e.stopPropagation(); props.onClose(); } }; window.addEventListener("keydown", k, true); var f = ref.current && ref.current.querySelector("input"); if (f) f.focus();
      return function () { window.removeEventListener("keydown", k, true); }; }, []);
    var blocks = gS[0] ? gradeLists(gS[0], paceS[0], D) : [], domOn = function (b) { return !domS[0] || domS[0].indexOf(b) >= 0; };
    var toggleDom = function (b) { var all = blocks.map(function (x) { return x.b; }), cur = domS[0] || all, nx = cur.indexOf(b) >= 0 ? cur.filter(function (x) { return x !== b; }) : cur.concat([b]); domS[1](nx.length === all.length ? null : nx); };
    var toggleStr = function (id) { strS[1](strS[0].indexOf(id) >= 0 ? strS[0].filter(function (x) { return x !== id; }) : strS[0].concat([id])); };
    var save = function () {
      var name = nameS[0].replace(/\s+/g, " ").trim();
      if (!name) { errS[1]("Give the group a name first."); return; }
      if (!gS[0] && !strS[0].length) { errS[1]("Tick at least one thing this group works on."); return; }
      if (gS[0] && domS[0] && !domS[0].length && !strS[0].length) { errS[1]("Tick at least one domain or strand."); return; }
      var picks = { grade: gS[0], pace: paceS[0], domains: gS[0] ? domS[0] : null, strands: strS[0] };
      var cid = c ? c.id : P.addClass(name, picks);
      if (!cid) { errS[1]("This browser already holds 12 groups. Remove one first."); return; }
      if (c) { P.renameClass(c.id, name); P.setPicks(c.id, picks); }
      strS[0].forEach(function (id) { if ((P.startGrade(cid, id) || "") !== (stS[0][id] || "")) P.setStartGrade(cid, id, stS[0][id] || null); });
      props.onClose(true);
    };
    var chip = function (on, label, onClick, key, extra) { return h("button", Object.assign({ key: key, type: "button", className: "pg-chip" + (on ? " on" : ""), "aria-pressed": on, onClick: onClick }, extra || {}), label); };
    return h("div", { className: "pg-dlg", "data-pg-picker": c ? c.id : "new", onPointerDown: function (e) { if (e.target === e.currentTarget) props.onClose(); } },
      h("div", { className: "pg-box", role: "dialog", "aria-modal": true, "aria-labelledby": "pgPickH", ref: ref },
        h("header", null, h("small", { className: "mono" }, c ? "Change this instructional group" : "Add an instructional group"), h("b", { id: "pgPickH" }, c ? "What does " + c.name + " work on?" : "Make an instructional group")),
        h("div", { className: "pg-bd" },
          h("label", { className: "pg-f" }, h("span", null, "Instructional group name"), h("input", { type: "text", value: nameS[0], maxLength: 40, placeholder: "For example: Tigers, or Blue group", "data-pg-name": 1, onChange: function (e) { nameS[1](e.target.value); errS[1](""); } }),
            h("small", null, "Any name you like. Change it any time. Please do not use a student's name.")),
          h("p", { className: "pg-h mono" }, "Grade level pathway"),
          h("div", { className: "pg-chips", role: "group", "aria-label": "Grade" }, chip(!gS[0], "None", function () { gS[1](""); domS[1](null); }, "none"),
            ORDER.map(function (g) { return chip(gS[0] === g, g === "PK" ? "PK4" : g === "K" ? "K" : "Grade " + g.slice(1), function () { gS[1](g); domS[1](null); }, g, { "data-pg-grade": g }); })),
          gS[0] ? h(React.Fragment, null,
            h("p", { className: "pg-lab" }, "Which pacing?"), h("div", { className: "pg-chips", role: "group", "aria-label": "Pacing", "data-pg-pace": 1 }, AP().PACES.map(function (p) { return chip(paceS[0] === p, p + " pacing", function () { paceS[1](p); domS[1](null); }, p); })),
            h("p", { className: "pg-lab" }, "Which domains?"),
            h("div", { className: "pg-ticks", role: "group", "aria-label": "Domains" }, blocks.map(function (b) { return h("label", { key: b.b }, h("input", { type: "checkbox", checked: domOn(b.b), "data-pg-dom": b.b, onChange: function () { toggleDom(b.b); } }),
              h("i", { style: { background: b.color } }), h("span", null, b.name), h("small", null, plural(b.lessons.length, "lesson"))); }))) : null,
          h("p", { className: "pg-h mono" }, "Intervention pathway"),
          h("div", { className: "pg-ticks", role: "group", "aria-label": "Strands" }, (D.pw.strands || []).map(function (s) { return h("label", { key: s.id }, h("input", { type: "checkbox", checked: strS[0].indexOf(s.id) >= 0, "data-pg-strand": s.id, onChange: function () { toggleStr(s.id); } }),
            h("i", { style: { background: strandCol(s.id) } }), h("span", null, s.name),
            strS[0].indexOf(s.id) >= 0 ? h("select", { className: "pg-st", "aria-label": "Starting grade for " + s.name, "data-pg-pick-start": s.id, value: stS[0][s.id] || "", onClick: function (e) { e.preventDefault ? null : null; },
              onChange: function (e) { var o = Object.assign({}, stS[0]); o[s.id] = e.target.value; stS[1](o); } },
              h("option", { value: "" }, "Start: all grades"), s.rungs.filter(function (r) { return r.steps.some(function (x) { return x.kind === "core"; }); }).map(function (r) { return h("option", { key: r.grade, value: r.grade }, "Start: " + (GNAME[r.grade] || r.grade)); })) : null); })),
          errS[0] ? h("p", { className: "pg-err", role: "alert" }, errS[0]) : null,
          h("div", { className: "pg-bt" }, h("button", { type: "button", className: "pri", "data-pg-save": 1, onClick: save }, c ? "Save" : "Make the group"), h("button", { type: "button", onClick: function () { props.onClose(); } }, "Cancel"),
            c ? h("span", { style: { flex: 1 } }) : null,
            c && !delS[0] ? h("button", { type: "button", className: "del", "data-pg-del": 1, onClick: function () { delS[1](true); } }, "Remove this group") : null,
            c && delS[0] ? h("button", { type: "button", className: "del sure", "data-pg-del-sure": 1, onClick: function () { P.removeClass(c.id); props.onClose(true); } }, "Yes, remove it and its marks") : null),
          h("p", { className: "pg-fine" }, "Saved in this browser on this device. The page shows only what you tick; change it any time."))));
  }

  // ---------- one class's page
  // the way out of the Progress page: a strand list opens its strand page, a grade-level list opens that grade's pathway
  function OpenLink(props) {
    var l = props.l, full = props.full;
    if (l.kind === "strand" && l.href) return h("a", { className: "pg-btn", href: l.href, "data-pg-open": "strand" }, Ic("right", 16), full ? "Open strand page: " + l.name : "Open strand page");
    if (l.grade && window.__goto) return h("button", { type: "button", className: "pg-btn", "data-pg-open": "grade", onClick: function () { window.__goto({ g: l.grade }); window.scrollTo(0, 0); } }, Ic("right", 16), full ? "Open grade-level pathway: " + (GNAME[l.grade] || l.grade) : "Open grade-level pathway");
    return null;
  }

  function ClassPage(props) {
    var c = props.c, D = props.D, P = AP(), lists = listsOf(c, D), today = todayOf(c, lists);
    var openS = React.useState(null), open = lists.some(function (l) { return l.id === openS[0]; }) ? openS[0] : null;
    return h("div", { className: "pg-class", "data-pg-class": c.id, style: { "--cc": c.color } },
      h("section", { className: "pg-sec" }, h("h3", { className: "pg-sh" }, h("span", { className: "mono" }, "Today's lessons"), h("small", null, "from both pathways: what " + c.name + " is taught next")),
        h(TodayRows, { c: c, today: today, empty: lists.length ? null : "Nothing ticked yet. Press Change to pick what this group works on." })),
      h("section", { className: "pg-sec" }, h("h3", { className: "pg-sh" }, h("span", { className: "mono" }, "Working on"),
        h("button", { type: "button", className: "pg-btn", "data-pg-change": 1, onClick: props.onChange }, Ic("gear", 18), "Change"),
        lists.length ? h("div", { className: "pg-links", "data-pg-links": 1 }, lists.filter(function (l, i) { return l.kind === "strand" || lists.findIndex(function (x) { return x.kind !== "strand"; }) === i; }).map(function (l) { return h(OpenLink, { key: l.id, l: l, full: true }); })) : null),
        h("div", { className: "pg-cards" }, lists.map(function (l) { var s = stats(c, l);
          return h("button", { key: l.id, type: "button", className: "pg-card" + (open === l.id ? " on" : ""), "data-pg-card": l.id, "aria-expanded": open === l.id, style: { "--sf": l.color }, onClick: function () { openS[1](open === l.id ? null : l.id); } },
            h("span", { className: "pg-ck2" }, h("i"), h("b", null, l.name)), h("small", null, l.sub),
            h("span", { className: "pg-cnt" }, h("b", null, s.done), " of " + s.n + " taught"), h(Bar, { done: s.done, n: s.n, color: l.color }),
            h("span", { className: "pg-next" }, s.next ? h(React.Fragment, null, h("span", { className: "mono" }, "Next"), " " + s.next.title) : s.n ? "All taught" : "No lessons"),
            h("span", { className: "pg-more" }, open === l.id ? "Hide the lessons" : "Show the lessons", Ic("down", 16))); }))),
      lists.map(function (l) { return open === l.id ? h("section", { key: l.id, className: "pg-sec pg-list", "data-pg-list": l.id },
        h("h3", { className: "pg-sh" }, h("span", { className: "mono" }, l.name), h("small", null, "one block per lesson, in order. Tap a block to mark it or open the lesson."),
          l.kind === "strand" ? h("label", { className: "pg-start", title: "Where this group starts in this strand. Grades below it are folded away, never deleted." }, "Starting at",
            h("select", { value: l.startG || "", "data-pg-start": l.strand, onChange: function (e) { P.setStartGrade(c.id, l.strand, e.target.value || null); } },
              h("option", { value: "" }, "all grades"), l.rows.map(function (r) { return h("option", { key: r.id, value: r.id }, r.name); }))) : null,
          h(OpenLink, { l: l })),
        h(Bars, { l: l, c: c }), h(Lessons, { l: l, c: c })) : null; }));
  }

  // ---------- All classes: Today's lessons under each class's name, then one progress card per class
  function AllClasses(props) {
    var D = props.D, L = props.classes;
    return h("div", { className: "pg-all", "data-pg-all": 1 },
      h("section", { className: "pg-sec" }, h("h3", { className: "pg-sh" }, h("span", { className: "mono" }, "Today's lessons"), h("small", null, "every group, from both pathways")),
        L.map(function (c) { var lists = listsOf(c, D); return h("div", { key: c.id, className: "pg-band", style: { "--cc": c.color } }, h("h4", null, h("i"), c.name), h(TodayRows, { c: c, today: todayOf(c, lists), empty: lists.length ? null : "Nothing ticked yet for this group." })); })),
      h("section", { className: "pg-sec" }, h("h3", { className: "pg-sh" }, h("span", { className: "mono" }, "Progress"), h("small", null, "one card per group")),
        h("div", { className: "pg-cards wide" }, L.map(function (c) { var lists = listsOf(c, D);
          return h("div", { key: c.id, className: "pg-card cls", "data-pg-classcard": c.id, style: { "--cc": c.color } },
            h("span", { className: "pg-ck2" }, h("i", { style: { background: c.color } }), h("b", null, c.name)),
            lists.map(function (l) { var s = stats(c, l); return h("div", { key: l.id, className: "pg-mini" }, h("span", null, l.name), h("em", null, s.done + " of " + s.n), h(Bar, { done: s.done, n: s.n, color: l.color })); }),
            lists.length ? null : h("small", null, "Nothing ticked yet."),
            h("button", { type: "button", className: "pg-btn", onClick: function () { props.onOpen(c.id); } }, "Open " + c.name)); }))));
  }

  // ---------- sign in (first name, last initial, class, 4-digit PIN): the same groups and marks on every computer
  function SignChip(props) {
    var P = AP(), SY = P.sync, w = SY && SY.who();
    if (!SY) return null;
    if (!w) return h("span", { className: "pg-sign" }, h("span", { className: "pg-saved" }, Ic("check", 16), "Saved on this computer only"),
      h("button", { type: "button", className: "pg-btn pri", "data-pg-signin": 1, onClick: props.onSign, title: "Sign in with your first name, last initial, class and PIN. Then your groups are saved and open on any computer." }, "Sign in to save"));
    return h("span", { className: "pg-sign", "data-pg-hello": 1 }, h("b", { className: "pg-hello" }, "Hello, " + w.first), h("span", { className: "pg-saved", "data-pg-sync": 1 }, Ic("check", 16), SY.status()),
      w.admin ? h("button", { type: "button", className: "pg-btn", "data-pg-admin": 1, onClick: props.onAdmin }, "Teacher sign-ins") : null,
      h("button", { type: "button", className: "pg-btn", "data-pg-signout": 1, title: "Your groups stay saved. This computer is cleared for the next teacher.", onClick: function () { SY.signOut(); } }, "Sign out"));
  }
  function SignIn(props) {
    var P = AP(), SY = P.sync, st = React.useState({ first: "", initial: "", klass: "", pin: "", again: "" }), f = st[0];
    var stepS = React.useState("in"), errS = React.useState(null), busyS = React.useState(false);
    var set = function (k, v) { var o = Object.assign({}, f); o[k] = v; st[1](o); errS[1](null); };
    var letters = function (v) { return v.replace(/[^\p{L}' -]/gu, ""); }, digits = function (v) { return v.replace(/\D/g, "").slice(0, 4); };
    var go = function (e) { e.preventDefault(); if (busyS[0]) return;
      if (!f.first.trim()) return errS[1]({ t: "Type your first name." });
      if (!f.initial) return errS[1]({ t: "Type the first letter of your last name." });
      if (!f.klass.trim()) return errS[1]({ t: "Type your class, like 5T." });
      if (f.pin.length !== 4) return errS[1]({ t: "The PIN is 4 digits." });
      if (stepS[0] !== "in" && f.again !== f.pin) return errS[1]({ t: "The two PINs are not the same. Type them again." });
      busyS[1](true);
      SY.signIn({ first: f.first, initial: f.initial, klass: f.klass, pin: f.pin, again: stepS[0] === "in" ? undefined : f.again }).then(function (r) { busyS[1](false);
        if (r.ok) return props.onClose(r);
        if (r.need) return stepS[1](r.made ? "new" : "reset");
        errS[1]({ t: r.error, wrong: r.wrong }); }); };
    var inp = function (lab, k, w, o) { o = o || {}; return h("label", { className: "pg-f", style: { flex: w } }, h("span", null, lab),
      h("input", Object.assign({ value: f[k], "data-pg-si": k, autoComplete: "off", onChange: function (e) { set(k, o.fix ? o.fix(e.target.value) : e.target.value); } }, o.p || {}))); };
    var again = stepS[0] !== "in";
    return h("div", { className: "pg-dlg", "data-pg-signbox": 1, role: "dialog", "aria-modal": "true", "aria-label": "Sign in" }, h("form", { className: "pg-box pg-sbox", onSubmit: go },
      h("header", null, h("small", { className: "mono" }, "Sign in"), h("b", null, "Save your groups")),
      h("div", { className: "pg-bd" },
        h("div", { className: "pg-row3" }, inp("First name", "first", 3, { fix: function (v) { return letters(v).slice(0, 30); }, p: { autoFocus: true, placeholder: "Tim" } }),
          inp("Last initial", "initial", 1, { fix: function (v) { return v.replace(/[^\p{L}]/gu, "").slice(0, 1).toUpperCase(); }, p: { maxLength: 1, placeholder: "M", title: "One letter only" } }),
          inp("Class", "klass", 2, { fix: function (v) { return v.slice(0, 20); }, p: { placeholder: "5T" } })),
        h("div", { className: "pg-row3" }, inp("4-digit PIN", "pin", 1, { fix: digits, p: { type: "password", inputMode: "numeric", maxLength: 4 } }),
          again ? inp("Type the PIN again", "again", 1, { fix: digits, p: { type: "password", inputMode: "numeric", maxLength: 4, autoFocus: true } }) : h("span", { style: { flex: 1 } })),
        again ? h("p", { className: "pg-fine", "data-pg-si-new": stepS[0] }, stepS[0] === "new" ? "This is a new sign-in. Type the PIN one more time and it is yours." : "Your PIN was reset. Type the new PIN one more time and it is yours.") : null,
        errS[0] ? h("p", { className: "pg-err", role: "alert", "data-pg-si-err": 1 }, errS[0].t) : null,
        errS[0] && errS[0].wrong ? h("p", { className: "pg-fine" }, h("b", null, "Forgot your PIN? "), "Ask Mr Tim to reset it. Then the next PIN you type becomes yours. Your groups and marks stay.") : null,
        h("div", { className: "pg-bt" }, h("button", { type: "submit", className: "pri", "data-pg-si-go": 1, disabled: busyS[0] }, busyS[0] ? "Signing in…" : again ? "Make my sign-in" : "Sign in"),
          h("button", { type: "button", onClick: function () { props.onClose(null); } }, "Not now")),
        again ? null : h("p", { className: "pg-fine" }, "First time? Type your first name, last initial, class and a PIN. It makes your sign-in. Capital letters and spaces do not matter."))));
  }
  // after the first sign-in on a computer that already had groups: they are all in the sign-in now
  function SavedBox(props) {
    return h("div", { className: "pg-dlg", "data-pg-savedbox": 1, role: "dialog", "aria-modal": "true" }, h("div", { className: "pg-box pg-sbox" },
      h("header", null, h("small", { className: "mono" }, "Hello, " + props.res.first), h("b", null, "Your groups are saved")),
      h("div", { className: "pg-bd" }, h("p", { className: "pg-fine", style: { margin: "0 0 8px" } }, "The groups that were on this computer are now in your sign-in, with their taught marks."),
        props.res.added.map(function (n, i) { return h("div", { key: i, className: "pg-arow2" }, Ic("check", 18), h("b", null, n)); }),
        h("div", { className: "pg-bt" }, h("button", { type: "button", className: "pri", autoFocus: true, onClick: props.onClose }, "OK")),
        h("p", { className: "pg-fine" }, "You can rename or remove a group any time with Change."))));
  }
  // admin: every teacher sign-in, with Reset PIN (the PIN only; groups and marks stay)
  function AdminBox(props) {
    var SY = AP().sync, itS = React.useState(null), errS = React.useState(null), doneS = React.useState({});
    var load = function () { SY.adminList().then(itS[1], function (e) { errS[1](e.message); }); };
    React.useEffect(load, []);
    return h("div", { className: "pg-dlg", "data-pg-adminbox": 1, role: "dialog", "aria-modal": "true" }, h("div", { className: "pg-box", style: { width: "min(600px,100%)" } },
      h("header", null, h("small", { className: "mono" }, "Admin"), h("b", null, "Teacher sign-ins")),
      h("div", { className: "pg-bd" }, errS[0] ? h("p", { className: "pg-err" }, errS[0]) : !itS[0] ? h("p", { className: "pg-fine" }, "Loading…") :
        itS[0].map(function (t) { return h("div", { key: t.key, className: "pg-arow2", "data-pg-teacher": t.key }, h("b", { style: { flex: 1 } }, t.first + " " + t.initial, h("span", null, " · " + t.klass)),
          h("small", null, t.groups + (t.groups === 1 ? " group" : " groups")),
          !t.pin || doneS[0][t.key] ? h("small", { className: "pg-reset" }, "PIN reset: the next PIN they type is theirs") :
            h("button", { type: "button", className: "pg-btn", "data-pg-reset": t.key, onClick: function () { SY.adminReset(t.key).then(function () { var o = Object.assign({}, doneS[0]); o[t.key] = 1; doneS[1](o); }, function (e) { errS[1](e.message); }); } }, "Reset PIN")); }),
        h("p", { className: "pg-fine" }, "Reset PIN clears the PIN only. The teacher's next sign-in sets a new one. Groups and marks stay."),
        h("div", { className: "pg-bt" }, h("button", { type: "button", className: "pri", onClick: props.onClose }, "Close")))));
  }

  // ---------- the page
  function Page() {
    useStore(); var D = useData(), P = AP(), tabS = React.useState("class"), pickS = React.useState(null), signS = React.useState(null);
    if (!P || !P.real) return h("p", { style: { padding: "40px", fontSize: 16 } }, "The Progress page could not load. Please reload the page.");
    var L = P.classes(), cur = L.find(function (c) { return c.id === P.current(); }) || L[0] || null, tab = L.length > 1 && tabS[0] === "all" ? "all" : "class";
    var head = h("div", { className: "pg-head" }, h("div", null, h("div", { className: "mono pg-k" }, "My Teaching"), h("h2", { className: "serif" }, "Progress", cur && tab === "class" ? h("span", null, " · " + cur.name) : null)),
      h("span", { style: { flex: 1 } }), h(SignChip, { onSign: function () { signS[1]("in"); }, onAdmin: function () { signS[1]("admin"); } }));
    var body;
    if (!D) body = h("p", { className: "pg-none" }, "Loading…");
    else if (!L.length) body = h("div", { className: "pg-empty", "data-pg-empty": 1 }, h("h3", { className: "serif" }, "Make your first instructional group."),
      h("p", null, "An instructional group is one group you teach. Give it any name, tick what it works on, and this page shows what is taught and what comes next. Marks you make on any lesson show here too."),
      h("button", { type: "button", className: "pg-btn pri big", "data-pg-add": 1, onClick: function () { pickS[1]("new"); } }, "+ Make a group"));
    else body = h(React.Fragment, null,
      h("div", { className: "pg-tabs" + (L.length > 1 ? "" : " one"), role: "tablist", "aria-label": "Instructional groups" },
        L.length > 1 ? h("button", { type: "button", role: "tab", "aria-selected": tab === "all", className: "pg-tab" + (tab === "all" ? " on" : ""), "data-pg-tab": "all", onClick: function () { tabS[1]("all"); } }, "All groups") : null,
        L.length > 1 ? L.map(function (c) { var on = tab === "class" && cur.id === c.id; return h("button", { key: c.id, type: "button", role: "tab", "aria-selected": on, className: "pg-tab" + (on ? " on" : ""), "data-pg-tab": c.id, style: { "--cc": c.color }, onClick: function () { P.setCurrent(c.id); tabS[1]("class"); } }, h("i"), c.name); }) : null,
        h("button", { type: "button", className: "pg-tab add", "data-pg-add": 1, onClick: function () { pickS[1]("new"); } }, "+ Add a group")),
      tab === "all" ? h(AllClasses, { D: D, classes: L, onOpen: function (id) { P.setCurrent(id); tabS[1]("class"); window.scrollTo(0, 0); } })
        : h(ClassPage, { key: cur.id, c: cur, D: D, onChange: function () { pickS[1](cur.id); } }));
    return h("div", { className: "pg-page", "data-pg-page": 1 }, head, body,
      signS[0] === "in" ? h(SignIn, { onClose: function (res) { signS[1](res && res.added && res.added.length ? { added: res.added, first: res.first } : null); } }) : null,
      signS[0] === "admin" ? h(AdminBox, { onClose: function () { signS[1](null); } }) : null,
      signS[0] && signS[0].added ? h(SavedBox, { res: signS[0], onClose: function () { signS[1](null); } }) : null,
      pickS[0] && D ? h(Picker, { D: D, c: pickS[0] === "new" ? null : L.find(function (c) { return c.id === pickS[0]; }) || null, onClose: function (saved) { if (saved && pickS[0] === "new") tabS[1]("class"); pickS[1](null); } }) : null);
  }
  // the top bar's button: Progress, with the open class beside it
  function TopBtn(props) {
    useStore(); var P = AP(), c = P && P.real ? P.classes().find(function (x) { return x.id === P.current(); }) : null, on = props.on;
    return h("button", { type: "button", onClick: props.onClick, "data-nav": "progress", "aria-current": on ? "page" : undefined, title: "Progress: what each of your instructional groups has been taught, and what comes next",
      className: "pg-top" + (on ? " on" : "") }, Ic("check", 20), "Progress", c ? h("span", { className: "pg-topc", "data-pg-topclass": c.id }, h("i", { style: { background: c.color } }), c.name) : null);
  }
  window.AwsajProgressPage = { Page: Page, TopBtn: TopBtn, listsOf: listsOf, todayOf: todayOf, loadAll: loadAll };
})();
