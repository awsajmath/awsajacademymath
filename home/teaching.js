/* My Teaching (Tim, 16 Dec): the teacher's groups, saved in THIS BROWSER ONLY. No sign-in, no database, no student names.
   Design: /mnt/project-files/progress-page/simple/ (10 questions + mockups). In short:
   - Set-up ("My groups"): a name, the grades I teach, and instructional groups. A group is on ONE pathway: the grade level
     pathway (grade + Standard / Priority / Essential) or the Intervention pathway (strand + starting grade + the grade
     whose calendar it follows, so the strand knows when to stop).
   - The core calendar (PACING.weekDates, the Lessons tab) never changes. A group moves with "Taught | Skip" on its day
     blocks and on its lesson rows (the site's shared row, MaLessonRow). The card says how many days behind it is.
   - Test days come from the calendar and do not move unless the teacher moves one for a group. The strand test is on
     day 1; at the end the domain test is a must, the strand test again is optional.
   - On the stop date a group that is behind gets a pop-up: stop with the grade (suggested) or keep going until finished.
     When a new domain starts, ONE pop-up for all groups: continue this pathway or switch, and confirm strand and grade.
   - "Use on another computer": a link that itself carries the set-up and the marks. Nothing is kept on the website.
   Store: localStorage "awsaj_my_teaching_v1". window.AWSAJ_TODAY = "YYYY-MM-DD" pretends it is another day (tests). */
(function () {
  "use strict";
  var KEY = "awsaj_my_teaching_v1", EV = "awsaj-teaching-change";
  var ORDER = ["PK", "K", "G1", "G2", "G3", "G4", "G5"], PACES = ["Standard", "Priority", "Essential"];
  var GN = { PK: "PK4", K: "Kindergarten", G1: "Grade 1", G2: "Grade 2", G3: "Grade 3", G4: "Grade 4", G5: "Grade 5" };
  var GS = { PK: "PK4", K: "K", G1: "1", G2: "2", G3: "3", G4: "4", G5: "5" };
  var COLORS = ["#E86A5C", "#1F4E8C", "#2E8B57", "#8B7FC0", "#F2A24F", "#7FBFB4"];
  var DAY = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function h() { return React.createElement.apply(React, arguments); }
  function Ic(n, s) { return typeof MaIc === "function" ? h(MaIc, { n: n, s: s || 18 }) : null; }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  // ---------- dates (plain "YYYY-MM-DD" text, so they sort and compare as text)
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function ymd(d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function toD(s) { var a = String(s).split("-").map(Number); return new Date(a[0], a[1] - 1, a[2]); }
  function today() { return /^\d{4}-\d\d-\d\d$/.test(window.AWSAJ_TODAY || "") ? window.AWSAJ_TODAY : ymd(new Date()); }
  function nice(s) { if (!s) return ""; var d = toD(s); return DAY[d.getDay()] + " " + d.getDate() + " " + MON[d.getMonth()]; }
  function WD() { return (window.PACING || {}).weekDates || {}; }
  function wn(w) { return parseInt(String(w).replace(/\D/g, ""), 10) || 0; }
  var dayMemo = {};
  function daysOf(wk) {
    if (dayMemo[wk]) return dayMemo[wk];
    var d = WD()[wk], out = []; if (!d || !d.start) return out;
    for (var x = toD(d.start), z = toD(d.end || d.start), i = 0; x <= z && i < 7; x.setDate(x.getDate() + 1), i++) out.push(ymd(x));
    return (dayMemo[wk] = out);
  }
  function weekOf(day) {   // the school week of a day, or the next one
    var ks = Object.keys(WD()).filter(function (k) { return WD()[k] && WD()[k].start; }).sort(function (a, b) { return wn(a) - wn(b); });
    for (var i = 0; i < ks.length; i++) if (day <= (WD()[ks[i]].end || WD()[ks[i]].start)) return ks[i];
    return ks[ks.length - 1] || "";
  }

  // ---------- the store
  var S = null;
  function blank() { return { v: 1, name: "", grades: [], groups: [] }; }
  function txt(n, max) { return String(n == null ? "" : n).replace(/\s+/g, " ").trim().slice(0, max || 40); }
  function okKey(k) { return typeof k === "string" && /^[A-Za-z0-9._:|-]{1,140}$/.test(k); }
  function okDay(d) { return typeof d === "string" && /^\d{4}-\d\d-\d\d$/.test(d); }
  function flags(o) { var out = {}; if (o && typeof o === "object") Object.keys(o).forEach(function (k) { if (okKey(k) && o[k]) out[k] = 1; }); return out; }
  function cleanGroup(c, i) {
    if (!c || typeof c !== "object" || !txt(c.name)) return null;
    var g = { id: okKey(c.id) ? c.id : "g" + Date.now().toString(36) + i, name: txt(c.name), color: /^#[0-9A-Fa-f]{6}$/.test(c.color || "") ? c.color : COLORS[i % COLORS.length],
      path: c.path === "iv" ? "iv" : "grade", grade: ORDER.indexOf(c.grade) >= 0 ? c.grade : "", pace: PACES.indexOf(c.pace) >= 0 ? c.pace : "Standard",
      strand: okKey(c.strand) ? c.strand : "", start: ORDER.indexOf(c.start) >= 0 ? c.start : "", follow: ORDER.indexOf(c.follow) >= 0 ? c.follow : "",
      since: okDay(c.since) ? c.since : today(), dom: okKey(c.dom) ? c.dom : "", marks: {}, given: {}, moved: {}, keep: flags(c.keep), stop: flags(c.stop), ok: flags(c.ok) };
    if (c.marks && typeof c.marks === "object") Object.keys(c.marks).slice(0, 2000).forEach(function (k) { var m = c.marks[k]; if (okKey(k) && Array.isArray(m) && (m[0] === "t" || m[0] === "s")) g.marks[k] = [m[0], okDay(m[1]) ? m[1] : ""]; });
    if (c.given && typeof c.given === "object") Object.keys(c.given).forEach(function (k) { if (okKey(k) && (c.given[k] === "g" || c.given[k] === "x")) g.given[k] = c.given[k]; });
    if (c.moved && typeof c.moved === "object") Object.keys(c.moved).forEach(function (k) { if (okKey(k) && okDay(c.moved[k])) g.moved[k] = c.moved[k]; });
    return g;
  }
  function clean(x) {
    var o = blank(); if (!x || typeof x !== "object") return o;
    o.name = txt(x.name, 40);
    o.grades = ORDER.filter(function (g) { return Array.isArray(x.grades) && x.grades.indexOf(g) >= 0; });
    (Array.isArray(x.groups) ? x.groups : []).slice(0, 6).forEach(function (c, i) { var g = cleanGroup(c, i); if (g && !o.groups.some(function (y) { return y.id === g.id; })) o.groups.push(g); });
    return o;
  }
  function load() { if (S) return S; try { S = clean(JSON.parse(localStorage.getItem(KEY) || "null")); } catch (e) { S = blank(); } return S; }
  function fire() { try { window.dispatchEvent(new Event(EV)); } catch (e) { } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } fire(); }
  window.addEventListener("storage", function (e) { if (e.key === KEY || e.key === null) { S = null; fire(); } });
  function grp(id) { return load().groups.find(function (g) { return g.id === id; }) || null; }
  var Store = {
    get: function () { return load(); },
    replace: function (x) { S = clean(x); save(); },
    setUp: function (name, grades, groups) {   // from My groups: keeps each kept group's marks
      var old = load(), out = blank(); out.name = txt(name); out.grades = ORDER.filter(function (g) { return grades.indexOf(g) >= 0; });
      groups.slice(0, 6).forEach(function (c, i) { var was = old.groups.find(function (g) { return g.id === c.id; }) || {};
        var g = cleanGroup(Object.assign({}, was, c), i); if (g) out.groups.push(g); });
      S = out; save();
    },
    mark: function (id, key, state) { var g = grp(id); if (!g || !okKey(key)) return; if (state === "t" || state === "s") g.marks[key] = [state, today()]; else delete g.marks[key]; save(); },
    give: function (id, key, state) { var g = grp(id); if (!g || !okKey(key)) return; if (state === "g" || state === "x") g.given[key] = state; else delete g.given[key]; save(); },
    move: function (id, key, day) { var g = grp(id); if (!g || !okKey(key)) return; if (okDay(day)) g.moved[key] = day; else delete g.moved[key]; save(); },
    flag: function (id, what, key, on) { var g = grp(id); if (!g || !okKey(key) || ["keep", "stop", "ok"].indexOf(what) < 0) return; if (on) g[what][key] = 1; else delete g[what][key]; save(); },
    patch: function (id, o) { var g = grp(id); if (!g) return; var i = load().groups.indexOf(g); S.groups[i] = cleanGroup(Object.assign({}, g, o), i) || g; save(); }
  };

  // "Use on another computer": the whole store travels inside the link, after "#my=". Nothing goes to a server.
  function pack(o) { return btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
  function unpack(t) { try { t = String(t).replace(/-/g, "+").replace(/_/g, "/"); while (t.length % 4) t += "="; return JSON.parse(decodeURIComponent(escape(atob(t)))); } catch (e) { return null; } }
  function shareLink() { return location.origin + location.pathname + "#my=" + pack(load()); }
  var incoming = null;
  (function () {
    var m = /^#my=([A-Za-z0-9_-]+)$/.exec(location.hash || ""); if (!m) return;
    var x = unpack(m[1]), c = x && clean(x);
    try { history.replaceState(null, "", location.pathname + location.search); localStorage.setItem("awsaj_route", JSON.stringify({ p: "track" })); } catch (e) { }
    if (!c || !c.groups.length) return;
    if (!load().groups.length) Store.replace(c); else incoming = c;   // this computer already has groups: ask first
  })();
  window.addEventListener("hashchange", function () { if (/^#my=/.test(location.hash || "")) location.reload(); });

  // ---------- data
  function PP() { return window.AwsajProgressPage || {}; }
  function useData() { var s = React.useState(null); React.useEffect(function () { var on = true; if (PP().loadAll) PP().loadAll().then(function (d) { if (on) s[1](d); }); return function () { on = false; }; }, []); return s[0]; }
  function useStore() { var s = React.useState(0); React.useEffect(function () { var f = function () { s[1](function (v) { return v + 1; }); }; window.addEventListener(EV, f); return function () { window.removeEventListener(EV, f); }; }, []); return s[0]; }
  function strands(D) { return ((D && D.pw && D.pw.strands) || []).map(function (s) { return { id: s.id, name: s.name, grades: s.rungs.map(function (r) { return r.grade; }) }; }); }
  function strandName(D, id) { var s = strands(D).find(function (x) { return x.id === id; }); return s ? s.name : id; }
  function kOf(x) { return x.key || ("t:" + String(x.title || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").slice(0, 80)); }

  // a grade's domain blocks in calendar order, each with its first and last school day
  function calLists(grade, pace, D) {
    return (PP().gradeLists ? PP().gradeLists(grade, pace || "Standard", D) : []).map(function (L) {
      if (L.a === undefined) {
        var wks = []; L.lessons.forEach(function (x) { if (x.wk && wks.indexOf(x.wk) < 0) wks.push(x.wk); });
        wks.sort(function (a, b) { return wn(a) - wn(b); });
        var da = daysOf(wks[0] || ""), dz = daysOf(wks[wks.length - 1] || "");
        L.wks = wks; L.a = da[0] || ""; L.z = dz[dz.length - 1] || "";
      }
      return L;
    }).filter(function (L) { return L.a && L.z && L.lessons.length; });
  }
  function calGrade(g) { return g.path === "iv" ? g.follow : g.grade; }
  function strandOf(L) { var a = (L && L.start && L.start[0] && L.start[0].key) || ""; return a.indexOf("strand:") === 0 ? a.slice(7) : ""; }
  function byCalendar(lists, day) { var c = lists[0] || null; lists.forEach(function (L) { if (L.a <= day) c = L; }); return c; }   // the block that started last
  // a block's lessons on the calendar: [{x, key, date}] (a week's lessons spread over that week's school days)
  function sched(L) {
    if (L.sch) return L.sch;
    var byWk = {}; L.lessons.forEach(function (x) { (byWk[x.wk] = byWk[x.wk] || []).push(x); });
    var seen = {};   // two calendar rows can share one built lesson: it is one lesson here
    return (L.sch = L.lessons.map(function (x) { var w = byWk[x.wk], d = daysOf(x.wk), i = w.indexOf(x);
      return { x: x, key: kOf(x), date: d.length ? d[Math.min(d.length - 1, Math.floor(i * d.length / Math.max(w.length, d.length)))] : "" }; })
      .filter(function (q) { if (seen[q.key]) return false; seen[q.key] = 1; return true; }));
  }
  // the lessons of a block this group still has to teach. Lessons dated before the group was set up do not count:
  // a new group starts where the calendar is (Tim: the current unit follows the calendar unless changed by hand)
  function left(g, L) { return sched(L).filter(function (q) { return !g.marks[q.key] && q.date >= g.since; }); }
  function examDay(L, G, D) {   // the domain test's day: the end of its week in domain-exams.json, else the block's last day
    try { var e = window.AwsajAssess && D.as && L.dom ? AwsajAssess.domainExam(D.as.D, G, L.dom) : null, d = e && e.postWeek ? daysOf(e.postWeek) : [];
      if (d.length && d[d.length - 1] >= L.z) return d[d.length - 1]; } catch (err) { }
    return L.z;
  }
  function testsOf(g, L, D, seq, prev) {
    var iv = g.path === "iv", G = calGrade(g), out = [], sls = iv ? [g.strand] : (L.start || []).map(function (i) { return String(i.key).indexOf("strand:") === 0 ? i.key.slice(7) : ""; }).filter(Boolean);
    var T = function (o) { o.date = g.moved[o.key] || o.cal; o.moved = !!g.moved[o.key] && g.moved[o.key] !== o.cal; o.state = g.given[o.key] || ""; o.prev = !!prev; out.push(o); };
    var xd = examDay(L, G, D);
    if (!prev) sls.forEach(function (sl) { T({ key: "strand:" + sl + ":" + L.id, kind: "strand", name: "Strand test", sub: strandName(D, sl) + " · day 1 · places students", cal: L.a, must: true, slug: sl }); });
    if (!prev && !iv) L.rows.forEach(function (r) { var post = r.items.filter(function (i) { return i.t === "a" && i.cls === "post"; })[0]; if (!post) return;
      var ls = r.items.filter(function (i) { return i.t === "l"; }), last = ls.length && seq.filter(function (q) { return q.x === ls[ls.length - 1]; })[0];
      if (last && last.date) T({ key: post.key, kind: "unit", name: "End of unit test", sub: r.name, cal: last.date, must: true, unit: r.id }); });
    if (L.end && L.end.length) T({ key: L.end[0].key, kind: "domain", name: "Domain test", sub: L.name + " · every " + GN[G] + " group", cal: xd, must: true, dom: L.dom, grade: G });
    sls.forEach(function (sl) { T({ key: "strand2:" + sl + ":" + L.id, kind: "strand2", name: "Strand test again", sub: strandName(D, sl) + " · shows growth since day 1. Give it or skip it.", cal: xd, must: false, slug: sl }); });
    return out;
  }

  /* Everything one group card needs: { g, lists, C (the block it is on), cal (the block the calendar is on), seq: [{x, key, date, pre}],
     tests, due, behind, back (lessons to come back to), ended (a block that stopped with lessons left: ask), next (a new block: confirm) } */
  function view(g, D) {
    var t = today(), lists = calLists(calGrade(g), g.pace, D); if (!lists.length) return { g: g, lists: [], C: null, seq: [], tests: [], due: [], back: [], behind: 0 };
    var cal = byCalendar(lists, t), iv = g.path === "iv";
    var keep = !iv && lists.find(function (L) { return L.z < t && L !== cal && g.keep[L.id] && left(g, L).length; });
    var C = (g.dom && lists.find(function (L) { return L.id === g.dom; })) || keep || cal;
    // a block whose lessons ended while this group was on it, with lessons left, and the teacher has not chosen yet
    var ended = null;
    if (!iv && !g.dom) lists.forEach(function (L) { if (L.z < t && L.z >= g.since && !g.stop[L.id] && !g.keep[L.id] && left(g, L).length) ended = L; });
    var next = !keep && !ended && cal.a <= t && cal.a > g.since && !g.ok[cal.id] ? cal : null;
    var seq = [];
    if (!iv) seq = sched(C).map(function (q) { return { x: q.x, key: q.key, date: q.date, pre: q.date < g.since && !g.marks[q.key] }; });
    else {
      var SL = PP().strandList ? PP().strandList(g.strand, D, g.start || null) : null, all = SL ? SL.lessons : [];
      var days = []; C.wks.forEach(function (w) { var d = daysOf(w); days = days.concat(d.length > 4 ? d.slice(0, d.length - 1) : d); });   // the last day of a full week is the review day
      days = days.filter(function (d) { return d >= g.since; });
      var from = C.a > g.since ? C.a : g.since, p0 = 0; all.forEach(function (x) { var m = g.marks[kOf(x)]; if (m && m[1] && m[1] < from) p0++; });
      all.slice(p0, p0 + days.length).forEach(function (x, i) { seq.push({ x: x, key: kOf(x), date: days[i] }); });
      seq.later = Math.max(0, all.length - p0 - days.length);
    }
    var live = seq.filter(function (q) { return !q.pre; });
    var over = !iv && C.z < t && left(g, C).length > 0, stopped = over && !!g.stop[C.id], going = !!keep || (over && !!g.keep[C.id]);
    var done = live.filter(function (q) { return g.marks[q.key]; }).length, due0 = live.filter(function (q) { return q.date && q.date < t; }).length;
    var tests = testsOf(g, C, D, seq, false), pi = lists.indexOf(C) - 1, P = pi >= 0 ? lists[pi] : null;
    var old = P && P.z >= g.since ? testsOf(g, P, D, [], true) : [];   // the block before: its end tests stay until given or skipped
    var due = old.concat(tests).filter(function (x) { return x.date <= t && x.date >= g.since && !x.state && x.kind !== "unit"; });
    var back = [];
    if (!iv) lists.forEach(function (L) { if ((L !== C || stopped) && L.z < t && L.z >= g.since) sched(L).forEach(function (q) { var m = g.marks[q.key]; if (q.date >= g.since && (!m || m[0] === "s")) back.push({ x: q.x, key: q.key, from: m ? "skipped" : L.name }); }); });
    if (!stopped) seq.forEach(function (q) { var m = g.marks[q.key]; if (m && m[0] === "s") back.push({ x: q.x, key: q.key, from: "skipped" }); });
    return { g: g, lists: lists, C: C, cal: cal, keep: going, stopped: stopped, ended: ended, next: next, seq: seq, live: live, done: done, expected: due0, behind: Math.max(0, due0 - done), tests: tests, due: due, back: back, iv: iv };
  }

  // ---------- small pieces
  // The two-halves button (Tim, 16 Dec): "Taught | Skip". Taught = sunny yellow with a glow, Skipped = red with a glow; tap it again to undo.
  function TS(props) {
    var g = props.g, m = g.marks[props.k], st = m ? m[0] : "";
    var stop = function (f) { return function (e) { e.preventDefault(); e.stopPropagation(); f(); }; };
    if (st) return h("button", { type: "button", className: "mt-ts " + (st === "t" ? "taught" : "skipped"), "data-mt-mark": props.k, "data-mt-state": st, "aria-pressed": "true",
      title: (st === "t" ? "Taught" : "Skipped") + (m[1] ? " on " + nice(m[1]) : "") + ". Tap to undo.", onClick: stop(function () { Store.mark(g.id, props.k, ""); }) }, st === "t" ? "✓ Taught" : "Skipped");
    return h("span", { className: "mt-ts two", role: "group", "aria-label": "Taught or skip", "data-mt-mark": props.k, "data-mt-state": "" },
      h("button", { type: "button", "data-mt-do": "t", title: "Mark this lesson taught for " + g.name, onClick: stop(function () { Store.mark(g.id, props.k, "t"); }) }, "✓ Taught"),
      h("button", { type: "button", "data-mt-do": "s", title: "Skip this lesson for " + g.name + ". It goes on the list to come back to.", onClick: stop(function () { Store.mark(g.id, props.k, "s"); }) }, "Skip"));
  }
  function clOf(x) { return x.path ? (typeof maClBySlug === "function" && x.key ? maClBySlug(x.key) : { path: x.path, sheet: (x.L && x.L.sheet) || "" }) : null; }
  function Row(props) {   // the site's shared lesson row, with Taught | Skip in front
    var x = props.q.x, L = x.L || {}, st = L.st || { n: x.title, g: L.grade };
    var meta = [props.q.date ? "On the calendar: " + nice(props.q.date) : null, props.note || null].filter(Boolean).join(" · ");
    if (typeof MaLessonRow !== "function") return h("div", { className: "ll-ls" }, h("div", { className: "t" }, h("b", null, x.title)), h("div", { className: "ll-lb" }, h(TS, { g: props.g, k: props.q.key })));
    return h(MaLessonRow, { gid: L.grade || props.g.grade, st: st, cl: clOf(x), meta: meta ? [meta] : null, lead: h(TS, { key: "ts", g: props.g, k: props.q.key }), attrs: { "data-mt-row": props.q.key } });
  }
  function Dialog(props) {
    React.useEffect(function () { var k = function (e) { if (e.key === "Escape" && props.onClose) props.onClose(); }; document.addEventListener("keydown", k); return function () { document.removeEventListener("keydown", k); }; }, []);
    return h("div", { className: "mt-veil", "data-mt-dialog": props.id }, h("div", { className: "mt-dlg" + (props.wide ? " wide" : ""), role: "dialog", "aria-modal": "true", "aria-label": props.title },
      props.kicker ? h("div", { className: "mt-k mono" }, props.kicker) : null, h("h3", { className: "serif" }, props.title), props.sub ? h("p", { className: "mt-sub" }, props.sub) : null, props.children));
  }
  function Sel(props) {
    return h("label", { className: "mt-f" + (props.need ? " need" : "") }, h("span", null, props.label),
      h("select", { value: props.value || "", "data-mt-f": props.name, onChange: function (e) { props.onChange(e.target.value); } },
        props.ask ? h("option", { value: "" }, props.ask) : null, props.options.map(function (o) { return h("option", { key: o[0], value: o[0] }, o[1]); })),
      props.note ? h("small", null, props.note) : null);
  }

  // ---------- test boxes
  function testLinks(x, D) {
    var A = window.AwsajAssess, out = []; if (!A || !D || !D.as) return out;
    try {
      if (x.kind === "strand" || x.kind === "strand2") { var want = x.kind === "strand" ? "Form A" : "Form B"; (A.strandTest(D.as.T || {}, x.slug) || []).forEach(function (l) { if (l.label === want) out.push(l.href); }); }
      else if (x.kind === "domain") { var e = A.domainExam(D.as.D, x.grade, x.dom); if (e && (e.post || e.pre)) out.push(e.post || e.pre); }
    } catch (err) { }
    return out;
  }
  function TestBox(props) {
    var x = props.x, g = props.g, t = today(), ed = React.useState(false), href = testLinks(x, props.D)[0];
    var give = function (s) { return function () { Store.give(g.id, x.key, x.state === s ? "" : s); }; };
    return h("div", { className: "mt-test" + (props.big ? " big" : "") + (x.must ? "" : " opt") + (x.date === t ? " today" : "") + (x.state ? " " + (x.state === "g" ? "given" : "skipt") : ""), "data-mt-test": x.key },
      h("div", { className: "mt-th" }, props.n ? h("b", { className: "mt-num" }, props.n) : null,
        h("div", null, h("span", { className: "mono" }, (x.date === t ? "Today · " : "") + nice(x.date)),
          h("strong", null, x.name + (x.prev ? " (the last domain)" : ""), " ", x.must ? (props.big ? h("em", { className: "must" }, "Must take") : null) : h("em", null, "Optional")))),
      h("small", null, x.sub),
      h("div", { className: "mt-tb ll-lb" },
        href ? h("a", { className: "ll-b ll-pdf", href: href, target: "_blank", rel: "noreferrer", title: "Open the test (PDF)" }, Ic("play"), "PDF")
          : h("button", { type: "button", className: "ll-b", onClick: function () { if (window.__goto) window.__goto({ p: "assess" }); }, title: "Open the Assessments page" }, "Assessments"),
        h("button", { type: "button", className: "mt-given" + (x.state === "g" ? " on" : ""), "aria-pressed": x.state === "g", "data-mt-give": x.key, onClick: give("g") }, x.state === "g" ? "✓ Given" : "Mark given"),
        !x.must ? h("button", { type: "button", className: "ll-b" + (x.state === "x" ? " pri" : ""), "aria-pressed": x.state === "x", onClick: give("x") }, x.state === "x" ? "Skipped" : "Skip it") : null),
      x.moved ? h("div", { className: "mt-moved" }, "You moved this. Calendar says " + nice(x.cal) + ". ", h("button", { type: "button", className: "mt-link", onClick: function () { Store.move(g.id, x.key, ""); } }, "Put it back"))
        : ed[0] ? h("label", { className: "mt-mv" }, "New date ", h("input", { type: "date", defaultValue: x.date, onChange: function (e) { if (e.target.value) { Store.move(g.id, x.key, e.target.value); ed[1](false); } } }))
          : h("button", { type: "button", className: "mt-link", onClick: function () { ed[1](true); } }, "Change the date for this group"));
  }

  // ---------- one group's card
  function Card(props) {
    var v = props.v, g = v.g, D = props.D, t = today(), C = v.C;
    var wkS = React.useState(true), allS = React.useState(false), backS = React.useState(false), lesS = React.useState(false);
    if (!C) return h("section", { className: "mt-card", style: { "--gc": g.color } }, h("header", null, h("h3", null, g.name)), h("p", { className: "mt-fine" }, "This group's pathway is not set yet. Open My groups to finish it."));
    var sub = v.iv ? ["Intervention", strandName(D, g.strand), "starts at " + GN[g.start || "PK"], "follows the " + GN[g.follow] + " calendar"]
      : ["Grade level", GN[g.grade], g.pace, C.name];
    var pill = v.stopped ? ["Stopped with the grade · " + plural(v.back.length, "lesson") + " to come back to", "late"] : v.keep ? [plural(left(g, C).length, "lesson") + " left · still teaching", "late"] : v.behind ? [plural(v.behind, "day") + " behind the calendar", "late"] : v.done > v.expected ? [plural(v.done - v.expected, "lesson") + " ahead of the calendar", "ok"] : ["On the calendar", "ok"];
    // this week's day blocks: past days show what was marked that day; from today on, the next lessons not marked yet
    var wk = weekOf(t), days = daysOf(wk), queue = v.stopped ? [] : v.seq.filter(function (q) { return !g.marks[q.key] && !q.pre; }), qi = 0, shown = [];
    var blocks = days.map(function (d) {
      var seen = {}, items = v.seq.filter(function (q) { var m = g.marks[q.key]; if (!m || m[1] !== d || seen[q.key]) return false; seen[q.key] = 1; return true; });   // two calendar rows can share one built lesson
      if (d >= t && !items.length && qi < queue.length) items = [queue[qi++]];
      items.forEach(function (q) { if (!shown.some(function (y) { return y.key === q.key; })) shown.push(q); });
      return { d: d, items: items, tests: v.tests.filter(function (x) { return x.date === d; }) };
    });
    var big = v.due.length > 0, calAt = v.seq.findIndex(function (q) { return q.date >= t; });
    var fold = function (S2, label, n) { return h("button", { type: "button", className: "mt-fold", "aria-expanded": S2[0], onClick: function () { S2[1](!S2[0]); } }, h("span", { className: "mt-car" + (S2[0] ? " up" : ""), "aria-hidden": "true" }, "▾"), (S2[0] ? "Hide " : "Show ") + label + (n != null ? " (" + n + ")" : "")); };
    return h("section", { className: "mt-card", style: { "--gc": g.color }, "data-mt-group": g.id },
      h("header", null, h("h3", null, g.name), h("span", { className: "mt-what" }, sub.join(" · ")), h("span", { className: "mt-pill " + pill[1], "data-mt-status": 1 }, pill[0]),
        h("button", { type: "button", className: "mt-link", onClick: props.onSetup }, "Change")),
      big ? h("div", { className: "mt-due", "data-mt-due": 1 }, h("div", { className: "mt-lab mono red" }, "Test days for this group:"),
        h("div", { className: "mt-tests" }, v.due.map(function (x, i) { return h(TestBox, { key: x.key, x: x, g: g, D: D, big: true, n: i + 1 }); })),
        fold(lesS, "the lessons")) : null,
      !big || lesS[0] ? h(React.Fragment, null,
        h("div", { className: "mt-lab mono" }, "This week · " + (WD()[wk] && typeof maWkDate === "function" ? maWkDate(wk) : wk)),
        h("div", { className: "mt-days" }, blocks.map(function (b) {
          return h("div", { key: b.d, className: "mt-day" + (b.d === t ? " today" : b.d < t ? " past" : ""), "data-mt-day": b.d },
            h("span", { className: "mono" }, (b.d === t ? "Today · " : "") + nice(b.d)),
            b.tests.map(function (x) { return h("em", { key: x.key, className: "mt-tchip" }, x.name); }),
            b.items.length ? b.items.map(function (q) { var cl = clOf(q.x);
              return h("div", { key: q.key, className: "mt-dl" }, h("b", null, q.x.title), g.marks[q.key] ? h("span", { className: "mt-tag " + (g.marks[q.key][0] === "t" ? "taught" : "skipped") }, g.marks[q.key][0] === "t" ? "✓ Taught" : "Skipped") : null,
                h("div", { className: "mt-db ll-lb" }, cl && typeof maRowBtns === "function" ? maRowBtns(cl, ["sheet", "open"]) : null)); })   // Tim 16 Dec: only PDF + Slides here; Taught | Skip is on the rows below
              : h("small", null, b.d < t ? "Nothing marked" : "No lesson left"));
        })),
        fold(wkS, "this week's lessons", shown.length),
        wkS[0] ? h("div", { className: "mt-rows", "data-mt-week-rows": 1 }, shown.map(function (q) { return h(Row, { key: q.key, q: q, g: g }); })) : null,
        h("div", { className: "mt-lab mono" }, v.iv ? "Lessons to the end of this strand window" : "Lessons to the end of this domain"),
        h("div", { className: "mt-strip", role: "img", "aria-label": v.done + " of " + v.live.length + " lessons taught or skipped" }, v.seq.map(function (q, i) { var m = g.marks[q.key];
          return h("i", { key: q.key + i, className: (m ? (m[0] === "t" ? "taught" : "skipped") : q.pre ? "pre" : "") + (i === calAt ? " cal" : ""), title: q.x.title + (m ? (m[0] === "t" ? " · taught" : " · skipped") : q.pre ? " · before this group was set up" : "") }); })),
        h("div", { className: "mt-fine" }, v.done + " of " + v.live.length + " taught or skipped. " + (calAt >= 0 ? "The calendar is at lesson " + (calAt + 1) + " (▼). " : "") + "This " + (v.iv ? "window" : "domain") + " ends " + nice(C.z) + "."
          + (v.iv && v.seq.later ? " " + plural(v.seq.later, "more lesson") + " in the strand after this window." : "")),
        fold(allS, "every lesson to the end", v.seq.length),
        allS[0] ? h("div", { className: "mt-rows", "data-mt-all-rows": 1 }, v.seq.map(function (q) { return h(Row, { key: q.key, q: q, g: g }); })) : null) : null,
      !big && v.tests.length ? h(React.Fragment, null, h("div", { className: "mt-lab mono red" }, "Test days: these do not move"),
        h("div", { className: "mt-tests" }, v.tests.map(function (x) { return h(TestBox, { key: x.key, x: x, g: g, D: D }); }))) : null,
      v.back.length ? h(React.Fragment, null, fold(backS, "lessons to come back to", v.back.length),
        backS[0] ? h("div", { className: "mt-rows", "data-mt-back-rows": 1 }, v.back.map(function (q) { return h(Row, { key: "b" + q.key, q: q, g: g, note: q.from === "skipped" ? "skipped" : "not reached in " + q.from }); })) : null) : null);
  }

  // ---------- My groups (the set-up)
  function Setup(props) {
    var D = props.D, s0 = load();
    var st = React.useState(function () { return { name: s0.name, grades: s0.grades.slice(), groups: s0.groups.length ? s0.groups.map(function (g) { return Object.assign({}, g); }) : [{ id: "n1", name: "", path: "grade", pace: "Standard", color: COLORS[0] }] }; }), f = st[0];
    var set = function (o) { st[1](Object.assign({}, f, o)); };
    var one = f.grades.length === 1 ? f.grades[0] : "";
    var setG = function (i, o) { var a = groups.slice(); a[i] = Object.assign({}, a[i], o); set({ groups: a }); };   // "groups" = with the filled-in answers, so they are kept
    var gradesFor = f.grades.length ? f.grades : ORDER;
    var fix = function (g) {   // fill in what has only one answer
      var o = Object.assign({}, g);
      if (o.path !== "iv") { if (one) o.grade = o.grade && gradesFor.indexOf(o.grade) >= 0 ? o.grade : one; }
      else { if (one && (!o.follow || gradesFor.indexOf(o.follow) < 0)) o.follow = one; }
      return o;
    };
    var groups = f.groups.map(fix);
    var miss = function (g) { return !txt(g.name) ? "a name" : g.path === "iv" ? (!g.strand ? "a strand" : !g.start ? "a starting place" : !g.follow ? "a calendar grade" : "") : (!g.grade ? "a grade" : ""); };
    var bad = groups.map(miss), ok = groups.length > 0 && bad.every(function (b) { return !b; });
    var SL = strands(D);
    return h(Dialog, { id: "setup", wide: true, kicker: "My teaching · set-up", title: "My groups", onClose: props.onClose },
      h("p", { className: "mt-note", "data-mt-note": 1 }, Ic("info", 18), "Check these settings at every new unit, strand or domain. You can change them at any time."),
      h("div", { className: "mt-top2" },
        h("label", { className: "mt-f" }, h("span", null, "Name"), h("input", { type: "text", value: f.name, maxLength: 40, placeholder: "Your name or class, like Mr Tim · 5T", "data-mt-f": "name", onChange: function (e) { set({ name: e.target.value }); } })),
        h("div", { className: "mt-f" }, h("span", null, "Grades I teach (tap one or more)"),
          h("div", { className: "mt-chips" }, ORDER.map(function (G) { var on = f.grades.indexOf(G) >= 0;
            return h("button", { key: G, type: "button", className: on ? "on" : "", "aria-pressed": on, "data-mt-grade": G, onClick: function () { set({ grades: on ? f.grades.filter(function (x) { return x !== G; }) : f.grades.concat([G]), groups: groups }); } }, (on ? "✓ " : "") + GS[G]); })))),
      groups.map(function (g, i) {
        var sr = SL.find(function (x) { return x.id === g.strand; });
        return h("div", { key: g.id || i, className: "mt-grow", style: { "--gc": g.color || COLORS[i % COLORS.length] }, "data-mt-setup-group": i },
          h("label", { className: "mt-f" }, h("span", null, "Group name"), h("input", { type: "text", value: g.name || "", maxLength: 40, placeholder: "Like Tigers. Not a student's name.", "data-mt-f": "gname", onChange: function (e) { setG(i, { name: e.target.value }); } })),
          h(Sel, { label: "Pathway", name: "path", value: g.path === "iv" ? "iv" : "grade", options: [["grade", "Grade level"], ["iv", "Intervention"]], onChange: function (v) { setG(i, { path: v }); } }),
          g.path !== "iv" ? h(React.Fragment, null,
            h(Sel, { label: "Grade", name: "grade", value: g.grade, ask: "Choose…", need: !g.grade, options: gradesFor.map(function (G) { return [G, GN[G]]; }), onChange: function (v) { setG(i, { grade: v }); } }),
            h(Sel, { label: "Pacing", name: "pace", value: g.pace || "Standard", options: PACES.map(function (p) { return [p, p]; }), onChange: function (v) { setG(i, { pace: v }); } }))
            : h(React.Fragment, null,
              h(Sel, { label: "Strand", name: "strand", value: g.strand, ask: "Choose…", need: !g.strand, options: SL.map(function (x) { return [x.id, x.name]; }), onChange: function (v) { setG(i, { strand: v }); } }),
              h(Sel, { label: "Starting place", name: "start", value: g.start, ask: "Choose…", need: !g.start, options: (sr ? sr.grades : ORDER).map(function (G) { return [G, GN[G]]; }), onChange: function (v) { setG(i, { start: v }); } }),
              h(Sel, { label: "Follows the calendar of", name: "follow", value: g.follow, ask: "Choose a grade…", need: !g.follow, options: gradesFor.map(function (G) { return [G, GN[G]]; }), onChange: function (v) { setG(i, { follow: v }); },
                note: one ? "Filled in: you teach one grade." : !g.follow ? "Choose a grade, so the strand knows when to stop." : "The strand stops when this grade's units stop." })),
          h("button", { type: "button", className: "mt-x", title: "Remove this group", "aria-label": "Remove group " + (g.name || i + 1), onClick: function () { set({ groups: groups.filter(function (_, j) { return j !== i; }) }); } }, "×"));
      }),
      h("div", { className: "mt-acts" },
        h("button", { type: "button", className: "pg-btn pri", disabled: !ok, "data-mt-save": 1, onClick: function () { Store.setUp(f.name, f.grades, groups.map(function (g) { return Object.assign({}, g, { id: /^n\d+$/.test(g.id || "") ? "" : g.id }); })); props.onClose(); } }, "Save"),
        groups.length < 6 ? h("button", { type: "button", className: "pg-btn mt-add", "data-mt-add": 1, onClick: function () { set({ groups: groups.concat([{ id: "n" + (f.groups.length + 1 + Date.now() % 1000), name: "", path: "grade", pace: "Standard", color: COLORS[f.groups.length % COLORS.length] }]) }); } }, "+ Add a group") : null,
        h("button", { type: "button", className: "pg-btn", onClick: props.onClose }, "Cancel"),
        h("span", { className: "mt-fine" }, ok ? "Saved on this computer only. No student names." : "Save wakes up when " + (groups[bad.findIndex(Boolean)] && txt(groups[bad.findIndex(Boolean)].name) || "each group") + " has " + (bad.find(Boolean) || "a name") + ".")));
  }

  // ---------- the pop-ups
  function StopPop(props) {   // a block ended and this group has lessons left (Tim: suggest stopping with the grade)
    var v = props.v, g = v.g, L = v.ended, n = left(g, L).length, nx = v.cal;
    return h(Dialog, { id: "stop", kicker: L.name + " ended on " + nice(L.z), title: g.name + " has " + plural(n, "lesson") + " left",
      sub: GN[calGrade(g)] + (nx && nx !== L ? " is now on " + nx.name + ", from " + nice(nx.a) + "." : " has finished this domain."), onClose: props.onLater },
      h("div", { className: "mt-choice best" }, h("div", null, h("em", null, "Suggested"), h("b", null, "Stop with the grade")),
        h("p", null, "Students reach every domain this year. The " + plural(n, "lesson") + " go on a list to come back to."),
        h("button", { type: "button", className: "pg-btn pri", "data-mt-stop": 1, onClick: function () { Store.flag(g.id, "stop", L.id, true); } }, "Stop with the grade")),
      h("div", { className: "mt-choice" }, h("div", null, h("b", null, "Keep going until finished")),
        h("p", null, g.name + " teaches the " + plural(n, "lesson") + " first. Its tests and its next domain start later than the other groups."),
        h("button", { type: "button", className: "pg-btn", "data-mt-keep": 1, onClick: function () { Store.flag(g.id, "keep", L.id, true); } }, "Keep going")),
      h("p", { className: "mt-fine" }, "You can change this later from My groups."));
  }
  function NextPop(props) {   // a new domain started: ONE pop-up for all the groups (Tim, 16 Dec)
    var vs = props.vs, D = props.D, SL = strands(D);
    var st = React.useState(function () { var o = {}; vs.forEach(function (v) { var g = v.g, sl = strandOf(v.next);
      o[g.id] = { path: g.path, grade: g.grade || g.follow, pace: g.pace, follow: g.follow || g.grade, strand: sl || g.strand, start: g.start || ORDER[Math.max(0, ORDER.indexOf(g.grade || g.follow) - 2)] }; }); return o; }), f = st[0];
    var set = function (id, o) { var n = Object.assign({}, f); n[id] = Object.assign({}, f[id], o); st[1](n); };
    var first = vs[0].next;
    return h(Dialog, { id: "next", wide: true, kicker: "A new domain starts", title: "What does each group do next?",
      sub: "Each group is filled in for you. Check the strand and the grade, then press Confirm.", onClose: props.onLater },
      vs.map(function (v) { var g = v.g, c = f[g.id], was = g.path === "iv", sr = SL.find(function (x) { return x.id === c.strand; });
        var segs = was ? [["iv", "Continue intervention"], ["grade", "Use grade level"]] : [["grade", "Continue grade level"], ["iv", "Assign intervention"]];
        return h("div", { key: g.id, className: "mt-grow next", style: { "--gc": g.color }, "data-mt-next-group": g.id },
          h("div", { className: "mt-nh" }, h("b", null, g.name), h("small", null, GN[calGrade(g)] + " starts " + v.next.name + " on " + nice(v.next.a))),
          h("div", { className: "mt-seg", role: "group", "aria-label": "Pathway for " + g.name }, segs.map(function (s) { return h("button", { key: s[0], type: "button", className: c.path === s[0] ? "on" : "", "aria-pressed": c.path === s[0], "data-mt-path": s[0], onClick: function () { set(g.id, { path: s[0] }); } }, s[1]); })),
          c.path === "grade" ? h(React.Fragment, null,
            h(Sel, { label: "Grade", name: "grade", value: c.grade, options: ORDER.map(function (G) { return [G, GN[G]]; }), onChange: function (x) { set(g.id, { grade: x }); } }),
            h(Sel, { label: "Pacing", name: "pace", value: c.pace, options: PACES.map(function (p) { return [p, p]; }), onChange: function (x) { set(g.id, { pace: x }); } }))
            : h(React.Fragment, null,
              h(Sel, { label: "Strand", name: "strand", value: c.strand, ask: "Choose…", need: !c.strand, options: SL.map(function (x) { return [x.id, x.name]; }), onChange: function (x) { set(g.id, { strand: x }); } }),
              h(Sel, { label: "Start grade", name: "start", value: c.start, options: (sr ? sr.grades : ORDER).map(function (G) { return [G, GN[G]]; }), onChange: function (x) { set(g.id, { start: x }); } })),
          c.path !== g.path ? h("div", { className: "mt-moved" }, "Changed: " + g.name + " moves to the " + (c.path === "iv" ? "intervention" : "grade level") + " pathway.") : null);
      }),
      h("div", { className: "mt-acts" },
        h("button", { type: "button", className: "pg-btn pri", "data-mt-confirm": 1, disabled: vs.some(function (v) { var c = f[v.g.id]; return c.path === "iv" && !c.strand; }),
          onClick: function () { vs.forEach(function (v) { var c = f[v.g.id], ok = Object.assign({}, v.g.ok); ok[v.next.id] = 1;
            Store.patch(v.g.id, c.path === "iv" ? { path: "iv", strand: c.strand, start: c.start, follow: c.follow, ok: ok, dom: "" } : { path: "grade", grade: c.grade, pace: c.pace, ok: ok, dom: "" }); }); } },
          vs.length > 1 ? "Confirm all " + vs.length + " groups" : "Confirm"),
        h("button", { type: "button", className: "pg-btn", onClick: props.onLater }, "Ask me later"),
        h("span", { className: "mt-fine" }, "You can change this any time from My groups.")));
  }
  function SharePop(props) {
    var link = shareLink(), cp = React.useState(false);
    return h(Dialog, { id: "share", kicker: "Use on another computer", title: "Open this link on the other computer", sub: "The link itself carries your name, groups, pathways and marks. Nothing is kept on the website.", onClose: props.onClose },
      h("input", { className: "mt-linkbox", type: "text", readOnly: true, value: link, "data-mt-link": 1, onFocus: function (e) { e.target.select(); } }),
      h("div", { className: "mt-acts" },
        h("button", { type: "button", className: "pg-btn pri", onClick: function () { try { navigator.clipboard.writeText(link).then(function () { cp[1](true); }); } catch (e) { } } }, cp[0] ? "✓ Copied" : "Copy the link"),
        h("a", { className: "pg-btn", href: "mailto:?subject=" + encodeURIComponent("My Teaching link") + "&body=" + encodeURIComponent(link) }, "Email it to myself"),
        h("button", { type: "button", className: "pg-btn", onClick: props.onClose }, "Close")),
      h("p", { className: "mt-fine" }, "Make a new link after you mark more lessons: a link holds the page as it is now. Opening it on the other computer replaces what is saved there."));
  }

  // ---------- the page
  function Page() {
    useStore(); var D = useData(), s = load();
    var setupS = React.useState(false), shareS = React.useState(false), laterS = React.useState({}), inS = React.useState(incoming);
    if (!D) return h("div", { className: "pg-page", "data-mt-page": 1 }, h("p", { className: "pg-none" }, "Loading…"));
    var vs = s.groups.map(function (g) { return view(g, D); });
    var stop = !setupS[0] && vs.find(function (v) { return v.ended && !laterS[0]["s" + v.g.id]; });
    var nexts = !setupS[0] && !stop && !laterS[0].next ? vs.filter(function (v) { return v.next; }) : [];
    var later = function (k) { return function () { var o = Object.assign({}, laterS[0]); o[k] = 1; laterS[1](o); }; };
    return h("div", { className: "pg-page mt-page", "data-mt-page": 1 },
      h("div", { className: "pg-head" },
        h("div", { style: { flex: 1, minWidth: 220 } }, h("div", { className: "pg-k mono" }, "My teaching"), h("h2", { className: "serif" }, s.name || "My groups")),
        h("span", { className: "pg-saved" }, Ic("check", 16), "Saved on this computer only"),
        h("button", { type: "button", className: "pg-btn", "data-mt-open-setup": 1, onClick: function () { setupS[1](true); } }, Ic("gear"), "My groups"),
        s.groups.length ? h("button", { type: "button", className: "pg-btn pri", "data-mt-open-share": 1, onClick: function () { shareS[1](true); } }, "Use on another computer") : null),
      inS[0] ? h("div", { className: "mt-in", "data-mt-incoming": 1 }, h("b", null, "This link carries " + (inS[0].name || "a set-up") + " with " + plural(inS[0].groups.length, "group") + "."), " This computer already has groups. ",
        h("button", { type: "button", className: "pg-btn pri", onClick: function () { Store.replace(inS[0]); incoming = null; inS[1](null); } }, "Use the link's groups here"),
        h("button", { type: "button", className: "pg-btn", onClick: function () { incoming = null; inS[1](null); } }, "Keep what is here")) : null,
      !s.groups.length ? h("div", { className: "pg-empty" }, h("h3", { className: "serif" }, "Set up your groups"),
        h("p", null, "Type your name, tick the grades you teach, and make your instructional groups. Each group follows the grade level pathway or an intervention strand. This page then shows each group's week, how far it is, and its test days."),
        h("p", null, "Everything is saved in this browser only. There is no sign-in, and no student names are kept."),
        h("button", { type: "button", className: "pg-btn pri big", "data-mt-start": 1, onClick: function () { setupS[1](true); } }, "Set up my groups"))
        : vs.map(function (v) { return h(Card, { key: v.g.id, v: v, D: D, onSetup: function () { setupS[1](true); } }); }),
      setupS[0] ? h(Setup, { D: D, onClose: function () { setupS[1](false); } }) : null,
      shareS[0] ? h(SharePop, { onClose: function () { shareS[1](false); } }) : null,
      stop ? h(StopPop, { key: stop.g.id, v: stop, onLater: later("s" + stop.g.id) }) : null,
      nexts.length ? h(NextPop, { vs: nexts, D: D, onLater: later("next") }) : null);
  }

  window.AwsajTeaching = { Page: Page, store: Store, view: view, shareLink: shareLink, unpack: unpack, KEY: KEY };
})();
