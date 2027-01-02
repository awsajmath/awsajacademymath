/* My Teaching (Tim, 16 Dec): the teacher's groups, saved in THIS BROWSER ONLY. No sign-in, no database, no student names.
   Design: /mnt/project-files/progress-page/simple/ (10 questions + mockups). In short:
   - Set-up ("My groups"): a name, the grades I teach, and instructional groups. A group is on ONE pathway: the grade level
     pathway (grade + Standard / Priority / Essential) or the Intervention pathway (strand + starting grade + the grade
     whose calendar it follows, so the strand knows when to stop).
   - The core calendar (PACING.weekDates, the Lessons tab) never changes. A group moves with "Taught | Skip" on its day
     blocks and on its lesson rows (the site's shared row, MaLessonRow). The card says how many days behind it is.
   - Test days come from the calendar and do not move unless the teacher moves one for a group. Each strand assessment is
     on the day its strand is first taught in the domain (strandDay; often day 1, not always); at the end the domain test is a
     must. The strand assessment again is suggested for grade level groups and a must for Intervention groups (Tim, 25 Dec:
     "Both tests"): the strand retest (Form B) on the school day before, then the grade level domain test.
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
    for (var x = toD(d.start), z = toD(d.end || d.start), i = 0; x <= z && i < 7; x.setDate(x.getDate() + 1), i++) if ((d.off || []).indexOf(ymd(x)) < 0) out.push(ymd(x));   // off: closed days inside the week
    // a short week (weekDates "days": 4, 1, ...) has only its first N school days, as Home's Today counts them (home.js weekInfo / dayOf)
    if (typeof d.days === "number" && d.days >= 0 && d.days < out.length) out = out.slice(0, d.days);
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
    if (Array.isArray(c.was)) g.was = c.was.slice(-12).filter(function (w) { return w && okDay(w.u); }).map(function (w) { return { u: w.u, path: w.path === "iv" ? "iv" : "grade", grade: ORDER.indexOf(w.grade) >= 0 ? w.grade : "",
      pace: PACES.indexOf(w.pace) >= 0 ? w.pace : "Standard", strand: okKey(w.strand) ? w.strand : "", start: ORDER.indexOf(w.start) >= 0 ? w.start : "", follow: ORDER.indexOf(w.follow) >= 0 ? w.follow : "" }; });
    if (/^(catch|short|full)$/.test(c.way || "")) g.way = c.way;   // the Intervention path the teacher picked (home/nextstep.js)
    // home/nextstep.js: step checks not passed yet; and, on a group that left the Intervention pathway, its tests still to give and the group it joined
    if (c.chk && typeof c.chk === "object") Object.keys(c.chk).slice(0, 200).forEach(function (k) { var m = c.chk[k]; if (okKey(k) && Array.isArray(m) && m[0] > 0) (g.chk = g.chk || {})[k] = [Math.min(99, Math.floor(m[0])), m[1] ? 1 : 0, okDay(m[2]) ? m[2] : ""]; });
    if (g.path !== "iv" && Array.isArray(c.still)) { var sl = c.still.slice(0, 12).filter(function (x) { return x && okKey(x.s) && okKey(x.b) && ORDER.indexOf(x.f) >= 0 && okKey(x.r); }).map(function (x) { return { s: x.s, b: x.b, f: x.f, r: x.r, e: okKey(x.e) ? x.e : "" }; }); if (sl.length) g.still = sl; }
    if (g.path !== "iv" && okKey(c.join)) g.join = c.join;
    if (c.moved && typeof c.moved === "object") Object.keys(c.moved).forEach(function (k) { if (okKey(k) && okDay(c.moved[k])) g.moved[k] = c.moved[k]; });
    return g;
  }
  // A group's earlier settings (was: [{u, path, grade, pace, strand, start, follow}], oldest first): what it was set to BEFORE day u.
  // The tests at the end of a domain ask for the strand the group was taught in that domain, not the one it is on now.
  var SETS = ["path", "grade", "pace", "strand", "start", "follow"];
  function logged(old, g) {
    if (!old || !old.id || !g || !SETS.some(function (k) { return (old[k] || "") !== (g[k] || ""); })) return g;
    var a = (old.was || []).slice(), t = today(), w = { u: t }; SETS.forEach(function (k) { w[k] = old[k] || ""; });
    if (old.since < t && !(a.length && a[a.length - 1].u === t)) a.push(w);   // two changes on one day: the settings before the first one count
    if (a.length || old.was) g.was = a.slice(-12);
    // moved to the grade level pathway in My groups after its strand began: the strand retest and the domain assessment stay on its card
    if (old.path === "iv" && g.path !== "iv" && !g.still && window.AwsajNext && AwsajNext.owes && (Object.keys(old.marks || {}).length || Object.keys(AwsajNext.passOf(old)).length || Object.keys(old.given || {}).some(function (k) { return k.indexOf("strand:" + old.strand + ":") === 0; }))) { var ow = AwsajNext.owes(old); if (ow.length) g.still = ow; }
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
        var g = logged(was, cleanGroup(Object.assign({}, was, c), i)); if (g) { if (!was.id && !g.was) g.was = []; out.groups.push(g); } });
      S = out; save();
    },
    mark: function (id, key, state) { var g = grp(id); if (!g || !okKey(key)) return; if (state === "t" || state === "s") g.marks[key] = [state, today()]; else { delete g.marks[key]; if (window.AwsajNext && AwsajNext.on(g)) AwsajNext.setPass(g, key, ""); } save(); },
    give: function (id, key, state) { var g = grp(id); if (!g || !okKey(key)) return; if (state === "g" || state === "x") g.given[key] = state; else delete g.given[key]; save(); },
    move: function (id, key, day) { var g = grp(id); if (!g || !okKey(key)) return; if (okDay(day)) g.moved[key] = day; else delete g.moved[key]; save(); },
    flag: function (id, what, key, on) { var g = grp(id); if (!g || !okKey(key) || ["keep", "stop", "ok"].indexOf(what) < 0) return; if (on) g[what][key] = 1; else delete g[what][key]; save(); },
    patch: function (id, o) { var g = grp(id); if (!g) return; var i = load().groups.indexOf(g); S.groups[i] = logged(g, cleanGroup(Object.assign({}, g, o), i)) || g; save(); }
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

  // a week's school days; a week with lessons and no school day (Pre-K, week 39) gives them to the last school week before it, so
  // the last blocks of the year are never left out
  function daysFor(wk) { var d = daysOf(wk), n = wn(wk || ""); for (var k = n - 1; !d.length && wk && k > 0; k--) d = daysOf("W" + (k < 10 ? "0" : "") + k); return d; }
  // a grade's domain blocks in calendar order, each with its first and last school day
  function calLists(grade, pace, D) {
    return setRetests((PP().gradeLists ? PP().gradeLists(grade, pace || "Standard", D) : []).map(function (L) {
      if (L.a === undefined) {
        var wks = []; L.lessons.forEach(function (x) { if (x.wk && wks.indexOf(x.wk) < 0) wks.push(x.wk); });
        wks.sort(function (a, b) { return wn(a) - wn(b); });
        var da = daysFor(wks[0] || ""), dz = daysFor(wks[wks.length - 1] || "");
        L.wks = wks; L.a = da[0] || ""; L.z = dz[dz.length - 1] || "";
      }
      return L;
    }).filter(function (L) { return L.a && L.z && L.lessons.length; }).map(edge));
  }
  // Two domains can share a school week. The new one starts on its own first day there (its start assessment or its first
  // lesson), after the last lesson and the domain assessment of the one before; the one before ends the day before that.
  function edge(L, i, A) {
    var P = A[i - 1]; if (!P || L.edged || !AW() || !AW().nextSchoolDay) return L; L.edged = 1;
    var ds = sched(L).map(function (q) { return q.date; }).filter(Boolean).sort(), f = ds[0] || L.a, x = P.end && P.end.length ? examDay(P) : "";
    var st = Object.keys(L.tAt || {}).filter(function (k) { return /^(strand|upre):/.test(k); }).map(function (k) { return tDate(L, k); }).filter(Boolean).sort()[0] || f;
    var pe = sched(P).reduce(function (m, q) { return q.date > m ? q.date : m; }, "");
    if (x > pe && AW().daysBefore(L.a, x) <= 5) pe = x;   // not G3 Base Ten: its domain assessment comes long after its lessons
    if (st > f) st = f;
    if (P.z < L.a && pe < L.a && st >= L.a) return L;
    var a = pe >= f ? f : st > pe ? st : AW().nextSchoolDay(pe);
    if (a <= P.a) return L;
    L.a = a; if (P.z >= a || pe < a) P.z = AW().prevSchoolDay(a);
    return L;
  }
  function calGrade(g) { return g.path === "iv" ? g.follow : g.grade; }
  function strandOf(L) { var a = (L && L.start && L.start[0] && L.start[0].key) || ""; return a.indexOf("strand:") === 0 ? a.slice(7) : ""; }
  function byCalendar(lists, day) { var c = lists[0] || null; lists.forEach(function (L) { if (L.a <= day) c = L; }); return c; }   // the block that started last
  // the day of step si of week wk on the block's pacing (index.html maStepDay): its own school day; "" when not known
  function stepDate(L, wk, si) { var d = daysOf(wk || ""); if (!d.length || !L || !L.tr || si == null || typeof maStepDay !== "function") return ""; var i = maStepDay(L.grade, L.tr, wk, si, d.length); return i >= 0 ? d[i] : ""; }
  // a block's assessment on its own day in the pacing: key "exam", "strand:<slug>", "upre:<unit>", "upost:<unit>"
  function tDate(L, key) { var a = L && L.tAt && L.tAt[key]; return a ? stepDate(L, a.wk, a.si) : ""; }
  // a block's lessons on the calendar: [{x, key, date}] (a week's lessons spread over that week's school days)
  function sched(L) {
    if (L.sch) return L.edged || !L.z ? inside(L) : L.sch;
    var byWk = {}; L.lessons.forEach(function (x) { (byWk[x.wk] = byWk[x.wk] || []).push(x); });
    var seen = {};   // two calendar rows can share one built lesson: it is one lesson here
    return (L.sch = L.lessons.map(function (x) { var w = byWk[x.wk], d = daysFor(x.wk), i = w.indexOf(x);
      // Tim, 17 Dec: assessments take their own day, so a lesson is on its own step's day (index.html maStepDay)
      return { x: x, key: kOf(x), date: stepDate(L, x.wk, x.si) || (d.length ? d[Math.min(d.length - 1, Math.ceil(i * d.length / w.length))] : "") }; })   // the first day of lesson i, as Home spreads a week's lessons (home.js posDay)
      .filter(function (q) { if (seen[q.key]) return false; seen[q.key] = 1; return true; }));
  }
  // Two blocks can meet on one school day (Pre-K week 24 has only Sunday 7 March): that day belongs to the new block, so the old
  // block's last lessons move back, one a day, and stay inside it.
  function inside(L) {
    var S = L.sch, top = L.z, i = S.length - 1; if (!S.length || !(S[i].date > top) || !AW() || !AW().prevSchoolDay) return S;
    for (; i >= 0 && S[i].date > top; i--) { S[i].date = top; top = AW().prevSchoolDay(top); }
    return S;
  }
  // the lessons of a block this group still has to teach. Lessons dated before the group was set up do not count:
  // a new group starts where the calendar is (Tim: the current unit follows the calendar unless changed by hand)
  function left(g, L) { return sched(L).filter(function (q) { return !g.marks[q.key] && q.date >= g.since && !added(q) && !gone(q); }); }
  // a review lesson with its own day (step key on: PK4's first week back) does not wait: after its week the group goes on
  function ownDay(x) { var st = x.L && x.L.st; return !!(st && st.rv && st.on != null); }
  // "Review · first taught 24 Nov" for such a lesson, from this grade's own calendar; "" for every other lesson
  function reviewNote(q) { return (q && q.x && q.x.rvn) || ""; }
  function noteReviews(lists, seq) {
    seq.forEach(function (q) { if (!ownDay(q.x)) return; var k = q.key.split(".")[0], d = "";
      lists.forEach(function (L) { sched(L).forEach(function (o) { if (!d && o.key === k) d = o.date; }); });
      q.x.rvn = "Review" + (d && d < q.date ? " \u00b7 first taught " + nice(d).replace(/^\w+ /, "") : ""); });
  }
  // a week that only repeats lessons has no weekly quiz
  function noQuiz(C, wk) { var w = C.lessons.filter(function (x) { return x.wk === wk; }); return w.length > 0 && w.every(ownDay); }
  function gone(q) { return !!(ownDay(q.x) && AW() && q.date < (daysOf(AW().weekOf(today()))[0] || "")); }
  // a lesson added to the pacing after its day had passed (step key ad, lessons/_kit/pacing_priority.py): it never makes a
  // group late, it waits in "lessons to come back to"
  function added(q) { var st = q.x.L && q.x.L.st; return !!(st && st.ad && q.date && q.date < st.ad); }
  // The domain assessment's day: the last school day of the block, as Home's Today and the Assessments panel put it
  // (home.js yearAssessments). domain-exams.json's post_week is NOT used: it can lag the pacing calendar (G3 OA says
  // W05-W16 while the calendar teaches OA in W05-W15 and starts NF in W16), which put the test a week late on My Teaching.
  function examDay(L) { return tDate(L, "exam") || L.z; }
  // re-audit 20 Dec: the unit + domain line under every assessment name ("Grade 3 · Operations & Algebraic Thinking · Unit: ...")
  // the day strand sl is first taught in block L (Tim, 20 Dec: the strand assessment goes BEFORE the strand is first taught,
  // often day 1 of the domain but not always: G3 OA teaches Operations and Algebra from W14): the first day of the first
  // lesson whose unit is in that strand; else the block's day 1. Intervention groups teach their strand from day 1 of the window.
  function strandDay(L, sl, D) {
    var t0 = tDate(L, "strand:" + sl); if (t0) return t0;   // its own step in the pacing (Tim, 17 Dec: tests take their own day)
    var UN = (D && D.as && D.as.IU && D.as.IU.units) || {}, q = sched(L).find(function (q) { return q.date && q.x.unit && (UN[q.x.unit] || {}).strand_slug === sl; });
    return q ? q.date : L.a;
  }
  function unitOfStrand(L, sl, D) { var UN = (D && D.as && D.as.IU && D.as.IU.units) || {}, r = (L.rows || []).find(function (r) { return r.id !== "_" && (UN[r.id] || {}).strand_slug === sl; }); return r ? r.name : ""; }
  function whereOf(g, L, D, o) {
    var G = calGrade(g); if (!AW()) return "";
    if (L.own) return AW().whereLine({ iv: "Intervention pathway", strand: L.name });
    if (g.path === "iv") return AW().whereLine({ iv: GN[G] + " calendar", dom: L.name, strand: strandName(D, g.strand) });
    return AW().whereLine({ grade: G, dom: L.name, unit: o.kind === "domain" || o.kind === "strand2" ? "" : o.kind === "strand" ? unitOfStrand(L, o.slug, D) : o.uname || "" });
  }
  // the grade level block that comes before L on the group's calendar
  function prevBlock(g, L, D) { var S = calLists(calGrade(g), g.pace, D); return S[S.findIndex(function (x) { return x.id === L.id; }) - 1] || null; }
  // the two days at the end of a domain that an Intervention group keeps for its tests: the strand retest, then the domain test
  // A block with no domain assessment (Pre-K, Enrichment, the Intervention pathway itself): the strand retest is on its last day.
  function hasEnd(L) { return !!(L.end && L.end.length); }
  function retestDay(L) { var xd = examDay(L), a = AW() && AW().prevSchoolDay ? AW().prevSchoolDay(xd) : ""; return !hasEnd(L) ? L.z : L.rt || (a && a > L.a ? a : xd); }
  function endDays(L) { if (!hasEnd(L)) return [L.z]; var q = retestDay(L), x = examDay(L); return q === x ? [x] : [q, x]; }
  // a domain assessment long after its lessons (G3 Base Ten): its retest goes before the end assessments of the domain in between
  function setRetests(S) {
    S.forEach(function (L) { if (L.rt !== undefined || !AW()) return; L.rt = ""; if (!hasEnd(L) || examDay(L) <= L.z) return;
      var d = AW().prevSchoolDay(examDay(L)), k = 0, no = []; S.forEach(function (P) { if (P !== L && hasEnd(P)) no.push(examDay(P), AW().prevSchoolDay(examDay(P))); });
      while (k++ < 6 && no.indexOf(d) >= 0) d = AW().prevSchoolDay(d); L.rt = d; });
    return S;
  }
  // a group changed in the middle of block L (My groups, Change): the day it began what it teaches now; "" when it did not change.
  // all: a new starting place counts too (its lessons begin again that day, but it needs no new strand assessment)
  function changed(g, L, all) {
    var w = g.was || [], now = g, u = "";
    for (var i = w.length - 1; i >= 0 && w[i].u > L.a; i--) { if (w[i].path !== now.path || w[i].strand !== now.strand || (all && w[i].start !== now.start)) { u = w[i].u; break; } now = w[i]; }
    return u && u <= L.z && g.path === "iv" ? u : "";
  }
  // the first day of a block that no earlier block's domain assessment takes (G3: Base Ten's is on day 1 of Fractions)
  function startDay(g, L, D) {
    if (L.own) return L.a; var S = calLists(calGrade(g), g.pace, D), d = changed(g, L) || L.a, k = 0;
    if (AW() && !AW().isSchool(d)) d = AW().nextSchoolDay(d);   // changed in a school break: the first school day after it (the same rule as home/nextstep.js)
    while (k++ < 5 && AW() && S.some(function (P) { return P.a < L.a && hasEnd(P) && examDay(P) === d; })) d = AW().nextSchoolDay(d);
    return d;
  }
  // the group as it was set in block P: its settings the day before P's end tests. A group moved before the site kept its earlier
  // settings (no "was"): the strand comes from its marks; "" when it cannot be known (then no strand retest is asked).
  function groupIn(g, P, D) {
    if (P.own) return Object.assign({}, g, { strand: P.strand });
    var e = retestDay(P), d = AW() ? AW().prevSchoolDay(e) : e; if (P.z < d) d = P.z;   // G3 Base Ten: its tests come long after its lessons
    var w = (g.was || []).find(function (x) { return x.u > d; });
    if (w) return Object.assign({}, g, w);
    if (g.was || g.path !== "iv") return g;
    var sl = Object.keys(g.given).map(function (k) { return k.indexOf("strand:") === 0 && k.slice(-P.id.length - 1) === ":" + P.id ? k.slice(7, -P.id.length - 1) : ""; }).filter(Boolean)[0] || "", best = 0;
    if (!sl && PP().strandList) strands(D).forEach(function (s) { var L = PP().strandList(s.id, D, null), n = L ? L.lessons.filter(function (x) { var m = g.marks[kOf(x)]; return m && m[1] >= P.a && m[1] <= P.z; }).length : 0; if (n > best || (n && n === best && s.id === g.strand)) { best = n; sl = s.id; } });
    if (!sl) { var UN = (D && D.as && D.as.IU && D.as.IU.units) || {}; if (P.lessons.some(function (x) { return x.unit && (UN[x.unit] || {}).strand_slug === g.strand; })) sl = g.strand; }
    return sl === g.strand ? g : Object.assign({}, g, { strand: sl });
  }
  // Does an Intervention group need the start assessment (Form A) of its strand in block L? Not when it was on the same strand in the
  // domain before: that domain's strand retest is its new starting place (given, or still to give). A skipped retest does not count.
  function needsStart(g, L, D) {
    if (L.own) return true;
    var P = prevBlock(g, L, D); if (!P) return true; var r = g.given["strand2:" + g.strand + ":" + P.id];
    if (r) return r !== "g"; if (P.z < g.since || !(P.end && P.end.length)) return true;
    var o = groupIn(g, P, D); return !(o.path === "iv" && o.strand === g.strand && calGrade(o) === calGrade(g));
  }
  // nx: the next block (its strand assessment days are required, so "strand assessment again" goes around them)
  function testsOf(g, L, D, seq, prev, nx) {
    var iv = g.path === "iv", G = calGrade(g), out = [], sls = iv ? [g.strand].filter(Boolean) : (L.start || []).map(function (i) { return String(i.key).indexOf("strand:") === 0 ? i.key.slice(7) : ""; }).filter(Boolean);
    // a group that came from the Intervention pathway in this domain still takes that strand's retest, before the domain assessment
    var owe = !iv && Array.isArray(g.still) ? g.still.filter(function (x) { return x.b === L.id && x.f === G; }).map(function (x) { return x.s; }) : [];
    var T = function (o) { o.prev = !!prev; o.where = whereOf(g, L, D, o); out.push(o); };
    var xd = examDay(L);
    if (!prev && (!iv || needsStart(g, L, D))) sls.forEach(function (sl) { T({ key: "strand:" + sl + ":" + L.id, kind: "strand", name: "Strand assessment · " + strandName(D, sl), sub: AW() ? AW().WHEN_STRAND + " · places students" : "Places students", cal: iv ? startDay(g, L, D) : tDate(L, "strand:" + sl) || strandDay(L, sl, D), must: true, slug: sl }); });
    if (!prev && !iv) L.rows.forEach(function (r) { var post = r.items.filter(function (i) { return i.t === "a" && i.cls === "post"; })[0]; if (!post) return;
      var ls = r.items.filter(function (i) { return i.t === "l"; }), last = ls.length && seq.filter(function (q) { return q.x === ls[ls.length - 1]; })[0];
      var ex = L.tAt && L.tAt.exam, own = L.tAt && L.tAt["upost:" + r.id];
      // Tim, 23 Dec (S01 B): the domain assessment sits on the last school day of its domain and takes the place of the
      // unit assessment that would have been there, so a unit with no own step that ends in the exam's week has none.
      if (!own && ex && last && last.x.wk === ex.wk) return;
      var pd = tDate(L, "upost:" + r.id) || (last && last.date);
      if (pd) T({ key: post.key, kind: "unit", name: "End of unit assessment", sub: r.name, cal: pd, must: true, unit: r.id, uname: r.name }); });
    if (L.end && L.end.length) T({ key: L.end[0].key, kind: "domain", name: "Domain assessment", full: "Domain assessment · " + L.name, sub: iv ? L.name + " · the " + GN[G] + " test. Intervention groups take it too." : L.name + " · every " + GN[G] + " group", cal: xd, must: true, dom: L.dom, grade: G });
    // a group that came to its strand on or after the retest day has nothing to retest yet
    if (!(iv && !prev && !L.own && changed(g, L) >= retestDay(L))) sls.concat(owe.filter(function (x) { return sls.indexOf(x) < 0; })).forEach(function (sl) { var iv = g.path === "iv" || owe.indexOf(sl) >= 0; T({ key: "strand2:" + sl + ":" + L.id, kind: "strand2", owe: owe.indexOf(sl) >= 0, name: (iv ? "Strand retest (Form B) · " : "Strand assessment again · ") + strandName(D, sl), sub: iv ? "Compare it with the first strand assessment to see growth, then check the group's pathway." : "Shows growth since the first strand assessment. Give it or skip it.", cal: xd, must: iv, slug: sl }); });
    // R02: required = each strand assessment before its strand is first taught + the domain assessment at the end; the rest
    // are suggested and spread out (home/when.js arrange: a display rule). The teacher's own moved day stays on top.
    var busy = nx && !iv && nx.kind !== "enrich" ? (nx.start || []).map(function (i) { var sl = String(i.key).indexOf("strand:") === 0 ? i.key.slice(7) : ""; return sl ? strandDay(nx, sl, D) : ""; }) : nx && iv ? [nx.a] : [];
    if (AW()) AW().arrange(out, { domainDay: xd, busy: busy.filter(function (d) { return d && d > xd; }), iv: iv });
    out.forEach(function (o) { if (o.kind === "strand2" && (iv || o.owe)) { o.cal = retestDay(L); o.req = true; } });
    out.forEach(function (o) { if (o.req == null) o.req = o.kind === "strand" || o.kind === "domain" || (iv && o.kind === "strand2"); stamp(g, o); });
    return out;
  }

  // The first school week after a break, with no new lesson on this pacing (PK4, 4 to 7 January 2027: review lessons only): a group that has not taken the
  // strand assessment of the domain it is on takes it on the first day back, so its groups are ready when the lessons start.
  function isReview(x) { var s = x.L && x.L.st; return !!(s && s.rv); }
  function backWeek(g, C, tests, t) {
    var W = AW(); if (!W || !W.weekOf || !C) return; var wk = W.weekOf(t), d = daysOf(wk), p = d.length ? W.prevSchoolDay(d[0]) : ""; if (!p || p >= d[0]) return;
    if ((new Date(d[0] + "T12:00:00") - new Date(p + "T12:00:00")) / 864e5 < 8 || C.lessons.some(function (x) { return x.wk === wk && !isReview(x); }) || !C.lessons.some(function (x) { return wn(x.wk) > wn(wk); })) return;
    tests.forEach(function (x) { if (x.kind === "strand" && !x.state && !x.moved && x.cal < d[0]) { x.cal = d[0]; stamp(g, x); } });
  }

  /* Everything one group card needs: { g, lists, C (the block it is on), cal (the block the calendar is on), seq: [{x, key, date, pre}],
     tests, due, behind, back (lessons to come back to), ended (a block that stopped with lessons left: ask), next (a new block: confirm) } */
  function view(g, D) {
    // audit #42: a group with the one next step takes its domain, strand and lessons from home/nextstep.js, so this page and the card agree
    var ns = window.AwsajNext && AwsajNext.stepOf ? AwsajNext.stepOf(g) : null; if (ns) g = AwsajNext.viewGroup(g, ns);
    var own = ownPath(), t = today(), lists = own ? ownLists(g, D) : calLists(calGrade(g), g.pace, D); if (!lists.length) return { g: g, lists: [], C: null, seq: [], tests: [], due: [], back: [], behind: 0 };
    // a group made on a day with no school (a holiday, the PD day of 3 January 2027) starts on the next school day, so it belongs
    // to the block of that day: no "unit finished" for a block it never had, no "new domain" question on its first day
    var s0 = schoolDays().find(function (d) { return d >= g.since; }) || g.since;
    var cal = byCalendar(lists, s0 > t ? s0 : t), iv = g.path === "iv";
    var keep = !iv && lists.find(function (L) { return L.z < t && L !== cal && g.keep[L.id] && left(g, L).length; });
    if (own) cal = lists.find(function (L) { return L.strand === g.strand && L.z >= t; }) || cal;
    var C = (ns && lists.find(function (L) { return L.id === ns.cur; })) || (own && lists.find(function (L) { return L.strand === g.strand; })) || (g.dom && lists.find(function (L) { return L.id === g.dom; })) || keep || cal;
    // a block whose lessons ended while this group was on it, with lessons left, and the teacher has not chosen yet
    var ended = null;
    if (!iv && !g.dom) lists.forEach(function (L) { if (L.z < t && L.z >= g.since && !g.stop[L.id] && !g.keep[L.id] && left(g, L).length) ended = L; });
    var next = !ns && !keep && !ended && cal.a <= t && cal.a > s0 && !g.ok[cal.id] && !(own && cal === C) ? cal : null;
    var seq = [];
    if (!iv) { seq = sched(C).map(function (q) { return { x: q.x, key: q.key, date: q.date, pre: (q.date < g.since || added(q) || gone(q)) && !g.marks[q.key] }; }); noteReviews(lists, seq); }
    else {
      var SL = PP().strandList ? PP().strandList(g.strand, D, g.start || null) : null, all = ns ? AwsajNext.rowsOf(g, ns) : SL ? SL.lessons : [];
      var days = []; C.wks.forEach(function (w) { var d = daysOf(w); days = days.concat(d.length > 4 ? d.slice(0, d.length - 1) : d); });   // the last day of a full week is the review day
      var ends = endDays(C);   // no new lesson on the test days at the end of the domain
      if (!C.own) lists.forEach(function (P0) { if (P0.a < C.a && hasEnd(P0)) ends = ends.concat(endDays(P0)); });   // nor on those of a domain before, when they fall in this window
      if (needsStart(g, C, D)) ends = ends.concat([startDay(g, C, D)], ns && ns.order[0].date ? [ns.order[0].date] : []);   // nor on the day of the start assessment
      var a0 = changed(g, C, true) || C.a;
      days = days.filter(function (d) { return d >= g.since && d >= a0 && d <= C.z && ends.indexOf(d) < 0; });
      var from = a0 > g.since ? a0 : g.since, p0 = 0; if (ns) all = all.filter(function (x) { var m = g.marks[kOf(x)]; return !(m && m[1] < from); }); else all.forEach(function (x) { var m = g.marks[kOf(x)]; if (m && m[1] && m[1] < from) p0++; });
      // a group that is ahead still has a lesson for each day left (one next step): more = beyond the calendar's own days
      var nd = ns ? Math.max(days.length, all.filter(function (x) { return g.marks[kOf(x)]; }).length + days.filter(function (d) { return d >= t; }).length + 1) : days.length;
      all.slice(p0, p0 + nd).forEach(function (x, i) { seq.push({ x: x, key: kOf(x), date: days[i] || days[days.length - 1] || C.z, more: i >= days.length }); });
      seq.later = Math.max(0, all.length - p0 - nd);
    }
    var live = seq.filter(function (q) { return !q.pre; });
    var over = !iv && C.z < t && left(g, C).length > 0, stopped = over && !!g.stop[C.id], going = !!keep || (over && !!g.keep[C.id]);
    var done = live.filter(function (q) { return g.marks[q.key]; }).length, due0 = 0;
    var tests = testsOf(g, C, D, seq, false, lists[lists.indexOf(C) + 1]); if (!iv && !own) backWeek(g, C, tests, t);
    var pi = lists.indexOf(C) - 1, P = pi >= 0 ? lists[pi] : null;
    if (own) { var pw = (g.was || []).filter(function (x) { return x.path === "iv" && x.strand && x.strand !== g.strand; }).pop(); P = pw ? ownLists(Object.assign({}, g, pw, { was: g.was.slice(0, g.was.indexOf(pw)) }), D).find(function (L) { return L.strand === pw.strand; }) : null;
      if (P && P.z >= pw.u && AW()) P.z = AW().prevSchoolDay(pw.u); if (P && P.z < P.a) P = null; }   // left early: its retest is on its last day there
    // the block before: its end tests stay until given or skipped; an earlier block whose domain assessment is still to come
    // (G3 Base Ten: after the OA block, Tim 15 Dec) keeps its domain assessment too
    var G0 = P ? groupIn(g, P, D) : g, old = P && P.z >= g.since && (own || calGrade(G0) === calGrade(g)) ? testsOf(G0, P, D, [], true, C) : [];
    if (!own) lists.slice(0, Math.max(0, pi + (old.length ? 0 : 1))).forEach(function (L) { if (L.end && L.end.length && examDay(L) >= g.since && examDay(L) > L.z) old = old.concat(testsOf(groupIn(g, L, D), L, D, [], true, lists[lists.indexOf(L) + 1]).filter(function (x) { return x.kind === "domain" || (!iv && x.kind === "strand2"); })); });
    var due = old.concat(tests).filter(function (x) { return x.date <= t && x.date >= g.since && !x.state && x.req; });
    var back = [];
    if (!iv) lists.forEach(function (L) { if ((L !== C || stopped) && L.z < t && L.z >= g.since) sched(L).forEach(function (q) { var m = g.marks[q.key]; if (q.date >= g.since && !gone(q) && (!m || m[0] === "s")) back.push({ x: q.x, key: q.key, from: m ? "skipped" : added(q) ? "added" : L.name }); }); });
    if (!stopped) seq.forEach(function (q) { var m = g.marks[q.key]; if (!m && q.date >= g.since && added(q)) back.push({ x: q.x, key: q.key, from: "added" }); if (m && m[0] === "s") back.push({ x: q.x, key: q.key, from: "skipped" }); });
    var v = { g: g, lists: lists, C: C, cal: cal, keep: going, stopped: stopped, ended: ended, next: next, seq: seq, live: live, done: done, expected: due0, behind: Math.max(0, due0 - done), tests: tests, old: old, due: due, back: back, iv: iv, ns: ns };
    // the step is a test of an earlier domain (Grade 3 Base Ten: its assessment comes long after its lessons)
    if (ns && /retest|domain/.test(ns.kind) && !old.concat(tests).some(function (x) { return x.key === ns.key; })) lists.forEach(function (L) { if (L === C || own) return;
      testsOf(Object.assign({}, g, { strand: ns.strand }), L, D, [], true, lists[lists.indexOf(L) + 1]).forEach(function (x) { if (x.key === ns.key) old.push(x); }); });
    if (ns && ns.key && !ns.lesson) v.nst = old.concat(tests).find(function (x) { return x.key === ns.key; }) || (ns.kind === "check" ? { key: ns.key, kind: "quiz", name: "Step check · " + GN[ns.grade], req: !!ns.req, state: "", date: t } : null);
    if (v.nst && ns.kind === "start" && v.nst.date !== ns.date) v.nst.date = ns.date;   // a group made in the middle of a domain: its first day
    if (iv && next && !own) v.tests = v.tests.filter(function (x) { return x.kind !== "strand"; });   // the new domain's strand is not confirmed yet
    v.nb = newStrands(v, D); var on = onTime(v);
    v.share = on.share; v.expected = on.days.filter(function (d) { return d < t; }).length; v.behind = Math.max(0, v.expected - done); return v;
  }

  // ---------- the Intervention pathway's own calendar (set-up step 2, "The Intervention pathway itself"). Tim, 21 Dec: if ALL
  // students are on Intervention, teach until that strand's own schedule ends. It counts only when every group is on Intervention.
  function ownPath() { var s = window.AwsajPath ? AwsajPath.setup() : {}, G = load().groups; return s.sched === "pathway" && G.length > 0 && G.every(function (g) { return g.path === "iv"; }); }
  // each strand's block of the year (home/when.js slotOf, the same days as the strand page). from: the day this group began the strand it is on:
  // a group that begins a strand after its weeks are over gets the same number of school days from there
  function ownLists(g, D) {
    var S = (D && D.pw && D.pw.strands) || [], days = schoolDays(); if (!S.length || !AW() || !AW().slotOf || !days.length) return [];
    return S.map(function (s) {
      var o = AW().ownSlot(g, s, S, days), a = o.a, z = o.z;
      var wks = []; days.forEach(function (d) { if (d >= a && d <= z) { var x = weekOf(d); if (wks.indexOf(x) < 0) wks.push(x); } });
      return { id: "p:" + s.id, own: 1, strand: s.id, kind: "domain", name: s.name, a: a, z: z, wks: wks, start: [{ t: "a", key: "strand:" + s.id }], end: [], rows: [], lessons: [], tAt: {} };
    });
  }

  // ---------- small pieces
  // The two-halves button (Tim, 16 Dec): "Taught | Skip". Taught = sunny yellow with a glow, Skipped = red with a glow; tap it again to undo.
  function TS(props) {
    var g = props.g, m = g.marks[props.k], st = m ? m[0] : "";
    var stop = function (f) { return function (e) { e.preventDefault(); e.stopPropagation(); f(); }; };
    if (st) return h("button", { type: "button", className: "mt-ts " + (st === "t" ? "taught" : "skipped"), "data-mt-mark": props.k, "data-mt-state": st, "aria-pressed": "true",
      title: (st === "t" ? "Taught" : "Skipped") + (m[1] ? " on " + nice(m[1]) : "") + ". Tap to undo.", onClick: stop(function () { Store.mark(g.id, props.k, ""); }) }, st === "t" ? "✓ Taught" : "Skipped", m[1] === today() ? h("span", { className: "mt-undo" }, "Undo") : null);
    return h("span", { className: "mt-ts two", role: "group", "aria-label": "Taught or skip", "data-mt-mark": props.k, "data-mt-state": "" },
      h("button", { type: "button", "data-mt-do": "t", title: "Mark this lesson taught for " + g.name, onClick: stop(function () { Store.mark(g.id, props.k, "t"); }) }, "✓ Taught"),
      h("button", { type: "button", "data-mt-do": "s", title: "Skip this lesson for " + g.name + ". It goes on the list to come back to.", onClick: stop(function () { Store.mark(g.id, props.k, "s"); }) }, "Skip"));
  }
  function clOf(x) { return x.path ? (typeof maClBySlug === "function" && x.key ? maClBySlug(x.key.split(".")[0]) : { path: x.path, sheet: (x.L && x.L.sheet) || "" }) : null; }
  function Row(props) {   // the site's shared lesson row, with Taught | Skip in front
    var x = props.q.x, L = x.L || {}, st = L.st || { n: x.title, g: L.grade };
    var meta = [props.q.date ? "On the calendar: " + nice(props.q.date) : null, reviewNote(props.q) || null, props.note || null].filter(Boolean).join(" · ");
    if (typeof MaLessonRow !== "function") return h("div", { className: "ll-ls" }, h("div", { className: "t" }, h("b", null, x.title)), h("div", { className: "ll-lb" }, h(TS, { g: props.g, k: props.q.key })));
    return h(MaLessonRow, { gid: L.grade || props.g.grade, st: st, cl: clOf(x), meta: meta ? [meta] : null, lead: h(TS, { key: "ts", g: props.g, k: props.q.key }), attrs: { "data-mt-row": props.q.key } });
  }
  function Dialog(props) {
    React.useEffect(function () { var k = function (e) { if (e.key === "Escape" && props.onClose) { e.preventDefault(); props.onClose(); } }; document.addEventListener("keydown", k); return function () { document.removeEventListener("keydown", k); }; }, []);
    return h("div", { className: "mt-veil", "data-mt-dialog": props.id }, h("div", { className: "mt-dlg" + (props.wide ? " wide" : ""), role: "dialog", "aria-modal": "true", "aria-label": props.title },
      props.kicker ? h("div", { className: "mt-k mono" }, props.kicker) : null, h("h3", { className: "serif" }, props.title), props.sub ? h("p", { className: "mt-sub" }, props.sub) : null, props.children));
  }
  function Sel(props) {
    return h("label", { className: "mt-f" + (props.need ? " need" : "") }, h("span", null, props.label),
      h("select", { value: props.value || "", "data-mt-f": props.name, onChange: function (e) { props.onChange(e.target.value); } },
        props.ask ? h("option", { value: "" }, props.ask) : null, props.options.map(function (o) { return h("option", { key: o[0], value: o[0] }, o[1]); })),
      props.note ? h("small", null, props.note) : null);
  }

  // ---------- the bold look (UX redesign 19 Dec, mockups 36 B, 37 and 38): each group is a band with a colour header
  // (the pathway colour), a full-width Upcoming assessment strip, "This week" (one big today tile + the other days) and
  // "Lessons to the end" (numbered milestones on a black band). Groups fold, open and pin; that is saved on this device.
  var UKEY = "awsaj_my_teaching_ui_v1", UEV = "awsaj-teaching-ui";
  function uiGet() { try { var o = JSON.parse(localStorage.getItem(UKEY) || "null") || {}; return { open: flags(o.open), fold: flags(o.fold), pin: flags(o.pin) }; } catch (e) { return { open: {}, fold: {}, pin: {} }; } }
  function uiSet(u) { try { localStorage.setItem(UKEY, JSON.stringify(u)); } catch (e) { } try { window.dispatchEvent(new Event(UEV)); } catch (e) { } }
  function useUi() { var s = React.useState(0); React.useEffect(function () { var f = function () { s[1](function (v) { return v + 1; }); }; window.addEventListener(UEV, f); return function () { window.removeEventListener(UEV, f); }; }, []); return uiGet(); }
  // a pinned group is always open; otherwise the teacher's last choice; at first only the first group is open
  function isOpen(u, id, i) { return !!(u.pin[id] || u.open[id] || (!u.fold[id] && i === 0)); }
  function setOpen(id, on) { var u = uiGet(); if (on) { u.open[id] = 1; delete u.fold[id]; } else { u.fold[id] = 1; delete u.open[id]; } uiSet(u); }
  function setPin(id, on) { var u = uiGet(); if (on) { u.pin[id] = 1; u.open[id] = 1; delete u.fold[id]; } else delete u.pin[id]; uiSet(u); }
  function setAll(ids, on) { var u = uiGet(); ids.forEach(function (id) { if (on) { u.open[id] = 1; delete u.fold[id]; } else if (!u.pin[id]) { u.fold[id] = 1; delete u.open[id]; } }); uiSet(u); }

  // ---------- school days, from the calendar
  var sdMemo = null;
  function schoolDays() {
    if (sdMemo) return sdMemo; var out = [];
    Object.keys(WD()).filter(function (k) { return WD()[k] && WD()[k].start && !WD()[k].extra; }).sort(function (a, b) { return wn(a) - wn(b); }).forEach(function (k) { out = out.concat(daysOf(k)); });
    return (sdMemo = out);
  }
  // re-audit 20 Dec (R01): every page counts the school days BEFORE a day the same way (home/when.js daysBefore: today
  // counts when it is a school day, the day itself does not: Sun 20 Dec or Mon 4 Jan -> Thu 7 Jan = 3)
  function AW() { return window.AwsajWhen; }
  function sdBetween(a, b) { if (AW()) return AW().daysBefore(a, b); var n = 0; schoolDays().forEach(function (s) { if (s >= a && s < b) n++; }); return n; }
  function whenTxt(d) { if (AW()) return AW().whenTxt(d); var t = today(); if (!d) return ""; if (d === t) return "today"; if (d > t) return "in " + plural(Math.max(1, sdBetween(t, d)), "school day"); return plural(Math.max(1, sdBetween(d, t)), "school day") + " ago"; }
  function dParts(d) { var x = toD(d); return { dw: DAY[x.getDay()].toUpperCase(), n: x.getDate(), m: MON[x.getMonth()].toUpperCase() }; }
  function pathCol(v) {   // the band colour: the strand colour (Intervention) or the domain colour (grade level)
    try { if (v.iv) { var s = (window.AwsajStrandCol || {})[v.g.strand]; if (s && s[0]) return s[0]; }
      else if (typeof MA_DOM_COL !== "undefined" && v.C && MA_DOM_COL[v.C.dom]) return MA_DOM_COL[v.C.dom]; } catch (e) { }
    return v.g.color || "#F6C96A";
  }
  // R01: "Week 15 · lesson 38 of 40 · Operations and Algebra, lesson 2 of 4" (home/when.js lessonLine): the week of the day the
  // lesson is shown on, its place among the domain's lessons, and its place in its unit
  function placeOf(v, q, day) {
    var o = { wk: day || q.date ? weekOf(day || q.date) : "", i: v.seq.indexOf(q) + 1, n: v.seq.length };
    if (!v.iv && AW() && q.x.unit) { var r = (v.C.rows || []).find(function (r) { return r.id === q.x.unit; }), p = AW().placeIn(v.seq.map(function (s) { return { key: s.key, unit: s.x.unit }; }), q.key, q.x.unit);
      if (r) { o.unit = r.name; o.ui = p.ui; o.un = p.un; } }
    return o;
  }
  function lessonWords(v, q, day, cap) { var o = placeOf(v, q, day); return AW() ? AW().lessonLine(o, { cap: cap }) : "Lesson " + o.i + " of " + o.n; }

  // ---------- one group's assessments: the calendar's (testsOf) plus the weekly quizzes, each with its files
  var TAGS = { strand: "Strand", strand2: "Strand", unit: "Unit", domain: "Domain", quiz: "Weekly quiz" };
  function aLinks(x, D) {   // {paper, key, board}: board = the paper one question per slide (lessons/paper/), when it has one
    var A = window.AwsajAssess, o = { paper: "", key: "", board: "" }; if (!A || !D || !D.as) return o;
    try {
      if (x.kind === "strand" || x.kind === "strand2") { var f = A.pick(A.strandTest(D.as.T || {}, x.slug)); if (x.kind === "strand") { o.paper = f.A || ""; o.key = f.AKey || ""; } else { o.paper = f.B || f.A || ""; o.key = f.BKey || f.AKey || ""; } }
      else if (x.kind === "domain") { var e = A.domainExam(D.as.D, x.grade, x.dom); if (e) { o.paper = e.pre || e.post || ""; o.key = (e.pre ? e.preKey : e.postKey) || ""; o.min = (e.min || {}).A || ""; o.minKey = (e.min || {}).AKey || ""; } }
      else if (x.kind === "unit") { var u = A.unitTests(D.as.T || {}, x.unit, x.pace)[0] || A.unitTests(D.as.T || {}, x.unit)[0], p = A.pick(u ? u.links : []); o.paper = p.post || p.one || ""; o.key = p.postKey || p.oneKey || ""; }
      else if (x.kind === "quiz") { o.paper = x.paper || ""; o.key = x.qkey || ""; }
      o.board = o.paper && A.slidesHref ? A.slidesHref(o.paper) || "" : "";
    } catch (err) { }
    return o;
  }
  function stamp(g, o) { o.date = g.moved[o.key] || o.cal; o.moved = !!g.moved[o.key] && g.moved[o.key] !== o.cal; o.state = g.given[o.key] || ""; return o; }
  function quizzesOf(v, D) {
    var g = v.g, C = v.C, A = window.AwsajAssess, W = D && D.as && D.as.W, out = []; if (!C || !C.wks) return out;
    var qs = {}, used = {};
    C.wks.forEach(function (wk) {
      var d = daysOf(wk); if (!d.length) return; var day = d[d.length - 1]; if (day < g.since) return;
      if (!v.iv) { if (noQuiz(C, wk)) return; var q = A && A.weeklyQuiz ? A.weeklyQuiz(W, g.grade, g.pace, wn(wk)) : null;
        if (!q && W && (W.quizzes || []).length) return;   // no quiz was made for this week at this pacing: no row
        var wu = v.seq.filter(function (s) { return s.date && daysOf(wk).indexOf(s.date) >= 0 && s.x.unit; }).pop(), wr = wu && (C.rows || []).find(function (r) { return r.id === wu.x.unit; });
        out.push(stamp(g, { key: "wq:" + g.grade + ":" + wk, kind: "quiz", name: "Weekly quiz · Week " + wn(wk) + (q && q.topic ? ": " + q.topic : ""), sub: g.pace + (q && q.questions ? " · " + plural(q.questions, "question") : "") + " · covers this week's lessons", cal: day, must: true, req: false, paper: q && q.paper, qkey: q && q.key,
          where: AW() ? AW().whereLine({ grade: g.grade, dom: C.name, unit: wr ? wr.name : "" }) : "" }));
        return; }
      if (d.length < 5) return;   // an intervention group's weekly quiz is on the review day: the last day of a full week
      var at = v.seq.filter(function (s) { return s.date && s.date <= day; }).pop(), G = (at && at.x.L && at.x.L.grade) || g.start || "";
      if (!qs[G]) qs[G] = A && A.pathQuizzes ? A.pathQuizzes(W, g.strand, G) : [];
      used[G] = (used[G] || 0) + 1; var n = used[G], pq = qs[G][Math.min(qs[G].length - 1, n - 1)] || null;
      out.push(stamp(g, { key: "quiz:" + g.strand + ":" + G + ":" + n, kind: "quiz", name: "Weekly pathway quiz · Week " + n + (pq && pq.topic ? ": " + pq.topic : ""), sub: (GN[G] || "") + " · review day", cal: day, must: true, req: false, paper: pq && pq.paper, qkey: pq && pq.key,
        where: AW() ? AW().whereLine({ iv: GN[calGrade(g)] + " calendar", dom: C.name, strand: strandName(D, g.strand) }) : "" }));
    });
    return out;
  }
  var KORD = { strand: 0, unit: 1, quiz: 2, domain: 3, strand2: 4 };
  // the next domain's strand assessments (required, each before its strand is first taught), so Coming up shows "New strand
  // assessment" with its domain and unit
  function newStrands(v, D) {
    var g = v.g, C = v.C, nx = v.lists[v.lists.indexOf(C) + 1]; if (!C || !nx || v.iv || nx.kind === "enrich") return [];
    return (nx.start || []).map(function (i) { var sl = String(i.key).indexOf("strand:") === 0 ? i.key.slice(7) : ""; if (!sl) return null;
      return stamp(g, { key: "strand:" + sl + ":" + nx.id, kind: "strand", name: "New strand assessment · " + strandName(D, sl), sub: (AW() ? AW().WHEN_STRAND : "Before the strand is first taught") + " · " + nx.name, cal: strandDay(nx, sl, D), must: true, req: true, slug: sl, nb: true,
        where: AW() ? AW().whereLine({ grade: g.grade, dom: nx.name, unit: unitOfStrand(nx, sl, D) }) : "" }); }).filter(Boolean);
  }
  function assessOf(v, D) {
    if (!v.C) return { all: [], up: null, sug: null, first: null, late: [], next: [], past: [] };
    var g = v.g, t = today(), all = (v.old || []).concat(v.tests, quizzesOf(v, D), v.nb || []);
    // one assessment a day: a "strand assessment again" (suggested, grade level groups) moves past days that already hold another assessment
    // (with assessments on their own days, two blocks' assessments can meet: G3's OA and Base Ten domain assessments)
    if (AW() && AW().nextSchoolDay) { var all0 = all, busy = {};
      all0.forEach(function (x) { if ((x.kind !== "strand2" || x.req) && x.kind !== "quiz" && x.date) busy[x.date] = 1; });
      all0.filter(function (x) { return x.kind === "strand2" && !x.req && !x.moved; }).sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; }).forEach(function (x) {
        var d = x.date, guard = 0; while (busy[d] && guard++ < 40) d = AW().nextSchoolDay(d); x.date = x.cal = d; busy[d] = 1; }); }
    all.forEach(function (x) { x.tag = TAGS[x.kind] || ""; x.files = aLinks(Object.assign({ pace: g.pace }, x), D); });
    all.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : KORD[a.kind] - KORD[b.kind]; });
    if (AW()) AW().quizWeeks(all);   // R02: a weekly quiz in a week with a unit or domain assessment is skipped there
    // R02: Upcoming = the next one not given and not skipped (a late REQUIRED one first); a suggested one waits in Past assessments
    var late = all.filter(function (x) { return !x.state && x.req && x.date < t && x.date >= g.since; });
    var soon = all.filter(function (x) { return !x.state && !x.wkSkip && x.date >= t; });
    // S02 A (23 Dec): the next REQUIRED one is always on top (a suggested one by date no longer hides it); the next
    // suggested one waits under it as a small line (sug) with Paper and Skip. first = the next one by date (Your path's step)
    var first = late[0] || soon[0] || null, rq = late[0] || soon.filter(function (x) { return x.req; })[0] || null;
    var up = rq || soon[0] || null, sug = up && up.req ? soon.filter(function (x) { return !x.req; })[0] || null : null;
    if (v.nst && v.nst.date <= t && all.indexOf(v.nst) >= 0) up = v.nst;   // the same one as the next step card
    var next = soon.filter(function (x) { return x !== up && x !== sug; }).slice(0, 3);
    var past = all.filter(function (x) { return x !== up && x !== sug && next.indexOf(x) < 0 && (x.date < t || x.state); }).reverse();
    return { all: all, up: up, sug: sug, first: first, late: late, next: next, past: past };
  }

  // ---------- the three-part button (PRINT Paper | SHOW On the board | CHECK Key). Local `mt-` version in Team 1's look,
  // so the lead can swap it for the shared one.
  function Three(props) {
    var f = props.f || {}, part = function (k, href, word, lab, icon, why) {
      return href ? h("a", { key: k, className: "mt-3p " + k, href: href, target: "_blank", rel: "noreferrer", title: why }, h("span", { className: "mt-3i", "aria-hidden": "true" }, icon), h("span", { className: "mt-3w" }, h("small", null, word), h("b", null, lab)))
        : h("span", { key: k, className: "mt-3p " + k + " off", title: "Not ready yet" }, h("span", { className: "mt-3i", "aria-hidden": "true" }, icon), h("span", { className: "mt-3w" }, h("small", null, word), h("b", null, lab)));
    };
    return h("span", { className: "mt-3b" + (props.small ? " small" : ""), role: "group", "aria-label": "Paper, on the board, or key" },
      part("p", f.paper, "Print", "Paper", "▤", "The paper (PDF) to print"),
      part("b", f.board, "Show", "On the board", "▶", "Show the questions one at a time on the board, with no answers"),
      part("k", f.key, "Check", "Key", "✓", "The answer key (PDF)"));
  }
  function GiveBtn(props) {
    var x = props.x, g = props.g;
    return h("button", { type: "button", className: "mt-given" + (x.state === "g" ? " on" : ""), "aria-pressed": x.state === "g", "data-mt-give": x.key, onClick: function (e) { e.stopPropagation(); Store.give(g.id, x.key, x.state === "g" ? "" : "g"); } }, x.state === "g" ? "✓ Given" : "✓ Mark given");
  }
  function MoveDate(props) {
    var x = props.x, g = props.g, ed = React.useState(false);
    return x.moved ? h("div", { className: "mt-moved" }, "You moved this. Calendar says " + nice(x.cal) + ". ", h("button", { type: "button", className: "mt-link", onClick: function () { Store.move(g.id, x.key, ""); } }, "Put it back"))
      : ed[0] ? h("label", { className: "mt-mv" }, "New date ", h("input", { type: "date", defaultValue: x.date, onChange: function (e) { if (e.target.value) { Store.move(g.id, x.key, e.target.value); ed[1](false); } } }))
        : h("button", { type: "button", className: "mt-link", onClick: function () { ed[1](true); } }, "Change the date for this group");
  }
  function Tag(props) { return h("em", { className: "mt-tag2 " + props.k }, props.children); }
  // R02: the bold black REQUIRED / quiet outlined SUGGESTED tag (home/when.js), and the unit + domain line
  function RQ(props) { var x = props.x; return AW() ? AW().Tag(h, !!x.req, x.wkSkip ? "skipped in an assessment week" : x.state === "x" ? "skipped" : "") : null; }
  function WhereL(props) { return props.x && props.x.where && AW() ? AW().Where(h, props.x.where) : null; }
  function printIt(href) { return function () { try { if (window.AwsajAssess && AwsajAssess.printPdf) AwsajAssess.printPdf(href); else window.open(href, "_blank"); } catch (e) { } }; }
  function AssessActs(props) {   // Paper | On the board | Key, Print, Mark given (and Skip it when optional)
    var x = props.x, g = props.g;
    return h("div", { className: "mt-aacts" }, h(Three, { f: x.files }),
      x.files.paper ? h("button", { type: "button", className: "ll-b", onClick: printIt(x.files.paper), title: "Print the paper" }, Ic("print"), "Print") : null,
      // a domain assessment's second choice (Tim, 25 Dec): only the problems, with room to work
      x.files.min ? h("span", { className: "ab3-min", "data-mt-min": x.key }, h("b", null, "Minimal help"), h("a", { href: x.files.min, target: "_blank", rel: "noreferrer", title: "Only the problems, with room to work (PDF)" }, "Paper"),
        x.files.minKey ? h("a", { className: "k", href: x.files.minKey, target: "_blank", rel: "noreferrer", title: "The answer key of the minimal help paper (PDF)" }, "Key") : null,
        window.AwsajAssign && AwsajAssign.testOf(x.files.min) ? h("button", { type: "button", className: "asg-mb", "data-assign-test": AwsajAssign.testOf(x.files.min), title: "Assign the minimal help paper: Seesaw, Google Classroom or a Google Form with scores" }, "Assign") : null) : null,
      h(GiveBtn, { x: x, g: g }),
      !x.req ? h("button", { type: "button", className: "aw-skip", "data-mt-skip": x.key, "aria-pressed": x.state === "x", title: "Suggested: you can skip it. A skipped one stops showing as Upcoming.", onClick: function (e) { e.stopPropagation(); Store.give(g.id, x.key, x.state === "x" ? "" : "x"); } }, x.state === "x" ? "Skipped · undo" : "Skip") : null);
  }

  // S02 A: the next suggested assessment as a small line under the required one: SUGGESTED name · day, Paper and Skip.
  // Shared by Home (group cards) and My Teaching (Upcoming strip, folded band). x: an assess() item, g: its group
  function SugLine(props) {
    var x = props.x, g = props.g; if (!x || !g) return null;
    var t = today(), when = nice(x.date) + (x.date === t ? " (today)" : "");
    return h("div", { className: "aw-sugl", "data-aw-sug": x.key },
      h("span", { className: "aw-sugt" }, AW() ? AW().Tag(h, false) : null, h("b", null, x.name), " \u00b7 ", h("span", { className: "aw-sugd" }, when)),
      x.files && x.files.paper ? h("a", { className: "ll-b ll-pdf aw-sugp", href: x.files.paper, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print" }, Ic("play", 14), "Paper") : null,
      h("button", { type: "button", className: "aw-skip", "data-aw-sug-skip": x.key, "data-mt-skip": props.mt ? x.key : null, title: "Suggested: you can skip it. A skipped one stops showing here.",
        onClick: function (e) { e.stopPropagation(); Store.give(g.id, x.key, "x"); } }, "Skip"));
  }

  // ---------- pop-ups on the line and the day tiles (mockup 38): hover shows one, a click keeps it open
  // the page is zoomed (html 90%, A- / A+ on the body): rects are on the screen's scale, our px are zoomed
  function zoomOf() { return [document.documentElement, document.body].reduce(function (z, e) { return z * (parseFloat(getComputedStyle(e).zoom) || 1); }, 1); }
  function usePop(boxRef) {
    var s = React.useState(null), pop = s[0], tm = React.useRef(0);
    var show = function (o, el, pin) {
      clearTimeout(tm.current);
      if (pin && pop && pop.pin && pop.id === o.id) { s[1](null); return; }
      var B = boxRef.current && boxRef.current.getBoundingClientRect(), R = el.getBoundingClientRect(), z = zoomOf(), bw = B ? B.width / z : 700, w = Math.min(660, bw - 16);
      var left = B ? Math.max(8, Math.min((R.left - B.left) / z, bw - w - 8)) : 0;
      s[1](Object.assign({}, o, { pin: !!pin, top: B ? (R.bottom - B.top) / z + 6 : 0, left: left, w: w }));
    };
    var leave = function () { clearTimeout(tm.current); tm.current = setTimeout(function () { s[1](function (p) { return p && p.pin ? p : null; }); }, 220); };
    var stay = function () { clearTimeout(tm.current); };
    React.useEffect(function () {
      if (!pop) return;
      var k = function (e) { if (e.key === "Escape") { e.preventDefault(); s[1](null); } };
      var d = function (e) { if (pop.pin && !e.target.closest("[data-mt-pop]") && !e.target.closest("[data-mt-popat]")) s[1](null); };
      document.addEventListener("keydown", k); document.addEventListener("mousedown", d);
      return function () { document.removeEventListener("keydown", k); document.removeEventListener("mousedown", d); };
    }, [pop]);
    React.useEffect(function () { return function () { clearTimeout(tm.current); }; }, []);
    var at = function (o) { return { "data-mt-popat": o.id, onMouseEnter: function (e) { if (!pop || !pop.pin) show(o, e.currentTarget, false); }, onMouseLeave: leave,
      onClick: function (e) { show(o, e.currentTarget, true); }, "aria-haspopup": "dialog", "aria-expanded": !!(pop && pop.id === o.id) }; };
    return { pop: pop, at: at, stay: stay, leave: leave, close: function () { s[1](null); } };
  }
  function Pop(props) {
    var P = props.P, p = P.pop, v = props.v, g = v.g; if (!p) return null;
    var head, body;   // look the item up again: a mark, Mark given or a new date re-renders the pop-up with fresh data
    if (p.q) {
      var q = v.seq.find(function (y) { return y.key === p.q.key; }) || p.q, i = v.seq.indexOf(q);
      head = [[lessonWords(v, q, q.date, true), q.date ? nice(q.date) : ""].filter(Boolean).join(" · "), h("b", null, q.x.title)];
      body = h("div", { className: "mt-poprow" }, h(Row, { q: q, g: g }));
    } else {
      var x = (props.A.all || []).find(function (y) { return y.key === p.x.key; }) || p.x;
      head = [nice(x.date) + " · " + whenTxt(x.date), h("b", null, h(RQ, { x: x }), h(Tag, { k: x.kind }, x.tag), " ", x.name, h(WhereL, { x: x }))];
      body = h("div", { className: "mt-popa" }, h("div", { className: "mt-popl mono" }, "Give it"), h(AssessActs, { x: x, g: g }),
        h("p", { className: "mt-fine" }, x.sub), h(MoveDate, { x: x, g: g }));
    }
    return h("div", { className: "mt-pop", role: "dialog", "aria-label": p.q ? p.q.x.title : p.x.name, "data-mt-popkind": p.q ? "lesson" : "assessment", "data-mt-pop": p.id, style: { top: p.top, left: p.left, width: p.w }, onMouseEnter: P.stay, onMouseLeave: function () { if (!p.pin) P.leave(); } },
      h("div", { className: "mt-poph" }, h("div", null, h("span", { className: "mono" }, head[0]), head[1]),
        h("button", { type: "button", className: "mt-close", onClick: P.close, "aria-label": "Close" }, "Close ×")),
      body, !p.pin ? h("div", { className: "mt-pophint" }, "Click to keep this open.") : null);
  }

  // ---------- the day plan (one plan for This week, Lessons to the end, Home and "Get this week ready")
  // the assessment that takes day d for itself: a required one (strand, domain, an Intervention group's strand retest) not
  // skipped, or a unit assessment on a day the calendar keeps for it. Weekly quizzes and a suggested strand assessment share a day.
  function dayTest(v, d) {
    var t = today();
    // the one next step is an assessment whose day has come: it takes the first school day from today
    if (v.nst && v.nst.date <= t && d === schoolDays().find(function (x) { return x >= t; })) return v.nst;
    return (v.old || []).concat(v.tests || [], v.nb || []).filter(function (x) {
      if (x.date !== d || x.state === "x" || (x.state === "g" && d > t)) return false;
      return x.req || (x.kind === "unit" && !(v.seq || []).some(function (q) { return q.date === d && !q.pre; })); })
      .sort(function (a, b) { return (b.req ? 1 : 0) - (a.req ? 1 : 0); })[0] || null;
  }
  // the days of a teacher who is on time: each lesson on its calendar day, or on the next free day when an assessment has that day.
  // When a domain has more lessons than free days left, a lesson and an assessment share the day (share), so none falls off the end.
  function onTime(v) {
    var out = { days: [], share: {} }, C = v.C, Q = (v.live || []).filter(function (q) { return q.date && !q.more; }).map(function (q) { return q.date; }).sort(); if (!C) return out;
    var T = {}; (v.old || []).concat(v.tests || [], v.nb || []).forEach(function (x) { if (x.date && x.state !== "x" && (x.req || (x.kind === "unit" && Q.indexOf(x.date) < 0))) T[x.date] = 1; });
    var S = schoolDays().filter(function (d) { return d >= C.a && d <= C.z && d >= v.g.since; });
    S.forEach(function (d, i) { if (!Q.length || Q[0] > d) return;
      if (T[d]) { if (S.slice(i + 1).filter(function (e) { return !T[e]; }).length >= Q.length) return; out.share[d] = 1; }
      Q.shift(); out.days.push(d); });
    return out;
  }
  // from today: the lessons not marked yet, in order, one a school day. An assessment keeps its day and a lesson never comes
  // before its day on the calendar; lessons the group is behind with go on the free days. A lesson marked today keeps today.
  // { on: {day: q}, at: {key: day} }
  // (a group with the one next step goes on to the next lesson when it is ahead; only the review day, the last day of a full week, stays free)
  function reviewDay(d) { var w = daysOf(weekOf(d)); return w.length > 4 && w[w.length - 1] === d; }
  function plan(v) {
    if (v.plan) return v.plan; var g = v.g, t = today(), P = { on: {}, at: {} };
    var queue = v.stopped ? [] : v.seq.filter(function (q) { return !g.marks[q.key] && !q.pre; });
    var busy = v.seq.some(function (q) { var m = g.marks[q.key]; return m && m[1] === t; });
    schoolDays().some(function (d) { if (!queue.length) return true; if (d < t || (d === t && busy) || (dayTest(v, d) && !(v.share || {})[d]) || (queue[0].date && queue[0].date > d && (!v.ns || reviewDay(d)))) return false;
      var q = queue.shift(); P.on[d] = q; P.at[q.key] = d; return false; });
    return (v.plan = P);
  }
  // the first lesson after day d: { q, d }, or null
  function nextLesson(v, d) { var P = plan(v), k = Object.keys(P.on).sort().find(function (x) { return x > d; }); return k ? { q: P.on[k], d: k } : null; }
  // what an empty day is: the next domain's first days, or a catch-up day
  function freeWords(v, d) { if (v.ns && /start|place/.test(v.ns.kind)) return "Lessons start after the strand assessment and the start grade."; if (v.next) return "New domain: " + v.next.name + ". Check this group in My Teaching."; var n = v.lists[v.lists.indexOf(v.C) + 1]; return n && !v.C.own && d >= n.a ? "New domain: " + n.name + " starts." : "No new lesson. Catch up, or practice what was hard."; }
  // ---------- one group's band
  function weekBlocks(v) {   // this week's school days: past days show what was marked that day; from today on, the day plan
    var g = v.g, t = today(), wk = weekOf(t), days = daysOf(wk), P = plan(v), shown = [];
    var blocks = days.map(function (d) {
      var seen = {}, items = v.seq.filter(function (q) { var m = g.marks[q.key]; if (!m || m[1] !== d || seen[q.key]) return false; seen[q.key] = 1; return true; });   // two calendar rows can share one built lesson
      if (d >= t && !items.length && P.on[d]) items = [P.on[d]];
      items.forEach(function (q) { if (!shown.some(function (y) { return y.key === q.key; })) shown.push(q); });
      return { d: d, items: items, test: d >= t ? dayTest(v, d) : null };
    });
    // marked on a day with no school (a weekend, a holiday): no day of this week has it, so it is kept apart (off), for its Undo
    var S = schoolDays(), last = S.filter(function (d) { return d < t; }).pop() || "", ks = {}, off = S.indexOf(t) >= 0 ? [] : v.seq.filter(function (q) { var m = g.marks[q.key]; if (!m || !m[1] || m[1] <= last || m[1] > t || ks[q.key]) return false; return (ks[q.key] = 1); });
    return { wk: wk, days: days, blocks: blocks, shown: shown, off: off };
  }
  function status(v) {
    var g = v.g, C = v.C;
    if (v.ns && (v.ns.late || !v.ns.set)) return v.ns.late ? ["Assessment to give", "late"] : ["Next: " + (v.ns.kind === "place" ? "choose the start grade and path" : v.ns.kind === "start" ? "strand assessment" : v.ns.kind === "wait" ? "a new domain" : "assessment"), "ok"];
    return v.stopped ? ["Stopped with the grade · " + plural(v.back.length, "lesson") + " to come back to", "late"] : v.keep ? [plural(left(g, C).length, "lesson") + " left · still teaching", "late"]
      : v.behind ? [plural(v.behind, "day") + " behind", "late"] : v.done > v.expected ? [plural(v.done - v.expected, "lesson") + " ahead", "ok"] : ["On the calendar", "ok"];
  }
  function pathSteps(v) {   // Your path: the units of the domain (grade level) or the grades of the strand window (Intervention), then the assessments
    var g = v.g, first = v.seq.filter(function (q) { return !g.marks[q.key] && !q.pre; })[0], names = [], cur = -1;
    if (!v.iv) { (v.C.rows || []).forEach(function (r) { if (r.id !== "_" && v.seq.some(function (q) { return q.x.unit === r.id; })) names.push([r.id, r.name]); });
      if (first) cur = names.findIndex(function (n) { return n[0] === first.x.unit; }); }
    else { v.seq.forEach(function (q) { var G = q.x.L && q.x.L.grade; if (G && !names.some(function (n) { return n[0] === G; })) names.push([G, GN[G] + " steps"]); });
      if (first) cur = names.findIndex(function (n) { return n[0] === (first.x.L && first.x.L.grade); }); }
    if (cur < 0) cur = names.length;
    names.push(["_a", v.iv ? "Step check, strand retest and domain assessment" : "Unit and domain assessments"]);
    var now = names[cur] || names[names.length - 1], nx = names[cur + 1];
    return { names: names, cur: cur, now: cur >= names.length - 1 ? "Give the assessments" : (v.iv ? "Teach the steps" : "Teach the unit"), next: nx ? "Next: " + (nx[0] === "_a" ? (v.iv ? "give the step check, the strand retest and the domain assessment" : "give the unit and domain assessments") : nx[1]) : "", label: now[1] };
  }
  function Folded(props) {
    var v = props.v, g = v.g, A = props.A, i = props.i, u = props.u, wb = weekBlocks(v), t = today(), st = status(v);
    var tb = wb.blocks.find(function (b) { return b.d >= t; }), q = tb && tb.items[0], ty = !q && tb && tb.test, nl = !q && tb ? nextLesson(v, tb.d) : null, cl = q ? clOf(q.x) : null, x = A.up;
    return h("section", { className: "mt-band folded", style: { "--pc": pathCol(v), "--gc": g.color }, "data-mt-group": g.id, "data-cal-grade": v.iv ? null : g.grade, "data-mt-folded": 1 },
      h("div", { className: "mt-fhead" }, h("span", { className: "mono" }, "Group " + (i + 1) + " · " + (v.iv ? "Intervention" : "Grade level")), h("h3", null, g.name), h("span", { className: "mt-pill " + st[1], "data-mt-status": 1 }, st[0])),
      x ? h("div", { className: "mt-dtile" + (x.date === t ? " now" : "") }, h("small", null, dParts(x.date).dw), h("b", null, dParts(x.date).n), h("small", null, dParts(x.date).m)) : h("div", { className: "mt-dtile none" }, "—"),
      v.ns ? h("div", { className: "mt-fcol mt-fns", "data-mt-ns": v.ns.kind }, h("div", { className: "mt-fk mono" }, "Next step" + (v.ns.date ? " · " + nice(v.ns.date) : "")), h("b", { "data-ns-title": 1 }, v.ns.title), h("small", null, v.ns.why)) : h(React.Fragment, null,
      h("div", { className: "mt-fcol" }, h("div", { className: "mt-fk mono" }, h("span", null, "Upcoming assessment"), x ? h("span", { className: "mt-when" }, whenTxt(x.date)) : null),
        x ? h(React.Fragment, null, h("b", null, x.name), h(WhereL, { x: x }), h("div", { className: "mt-frow" }, h(RQ, { x: x }), h(Tag, { k: x.kind }, x.tag),
          x.files.paper ? h("a", { className: "ll-b ll-pdf mt-paper", href: x.files.paper, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print" }, Ic("play"), "Paper") : null)) : h("small", null, "None coming up in this " + (v.iv ? "window." : "domain."))),
      h("div", { className: "mt-fcol today" }, h("div", { className: "mt-fk mono" }, (tb && tb.d === t ? "Today · " : "Next · ") + (tb ? nice(tb.d) : "") + (q ? " · " + lessonWords(v, q, tb.d) : "")),
        q ? h(React.Fragment, null, h("b", null, q.x.title), h("div", { className: "mt-frow" }, cl && typeof maRowBtns === "function" ? maRowBtns(cl, ["sheet", "open", "group"]) : null)) : h(React.Fragment, null, ty ? h("b", { "data-mt-testday": 1 }, ty.name) : h("small", null, tb ? freeWords(v, tb.d) : "No school days this week."), nl ? h("small", { "data-mt-nextl": 1 }, "Next lesson " + nice(nl.d) + ": " + nl.q.x.title) : null))),
      h("div", { className: "mt-facts" },
        h("button", { type: "button", className: "mt-ob", "data-mt-open": g.id, "aria-expanded": "false", onClick: function () { setOpen(g.id, true); } }, "Open ▾"),
        h("button", { type: "button", className: "mt-pin", "data-mt-pin": g.id, "aria-pressed": "false", onClick: function () { setPin(g.id, true); } }, "📌 Pin open")));
  }
  function Band(props) {
    var v = props.v, g = v.g, D = props.D, i = props.i, u = props.u, t = today(), C = v.C, A = props.A;
    var box = React.useRef(null), P = usePop(box), pastS = React.useState(false), allS = React.useState(false), backS = React.useState(false), moreS = React.useState(false);
    if (!C) return h("section", { className: "mt-band", style: { "--pc": g.color }, "data-mt-group": g.id }, h("div", { className: "mt-bhead" }, h("div", null, h("h3", null, g.name))), h("p", { className: "mt-fine mt-pad" }, "This group's pathway is not set yet. Open My groups to finish it."));
    var st = status(v), pin = !!u.pin[g.id], ps = pathSteps(v), wb = weekBlocks(v), PI = window.AwsajPath ? AwsajPath.info(g, v, A) : null;
    var sub = v.iv ? [strandName(D, g.strand), v.ns && !v.ns.set ? "start grade not chosen yet" : "starts at " + GN[g.start || "PK"], C.own ? "follows the Intervention pathway" : "follows the " + GN[g.follow] + " calendar"] : [GN[g.grade], g.pace, C.name];
    return h("section", { className: "mt-band", ref: box, style: { "--pc": pathCol(v), "--gc": g.color }, "data-mt-group": g.id, "data-cal-grade": v.iv ? null : g.grade, "data-mt-open-band": 1 },
      // the colour header + Your path
      h("div", { className: "mt-bhead" },
        h("div", { className: "mt-bh1" }, h("span", { className: "mono" }, "Group " + (i + 1) + " · " + (v.iv ? "Intervention pathway" : "Grade level pathway")),
          h("div", { className: "mt-bname" }, h("h3", null, g.name), h("span", { className: "mt-what" }, sub.join(" · "))),
          h("div", { className: "mt-bh2" }, h("span", { className: "mt-pill " + st[1], "data-mt-status": 1 }, st[1] === "ok" ? "✓ " + st[0] : st[0]),
            h("button", { type: "button", className: "mt-link", onClick: props.onSetup }, "Change"),
            h("button", { type: "button", className: "mt-link", "data-mt-how": g.id, onClick: props.onGuide }, "How grouping works"))),
        // re-audit 20 Dec (R05 A): the same 6-step Your path as Home (home/path.js); the old 4-step path is gone
        v.ns ? null : window.AwsajPath ? h("div", { className: "mt-path", "data-mt-path": 1, title: ps.label }, AwsajPath.Card(h, PI, { dark: true }))
          : h("div", { className: "mt-path", "data-mt-path": 1 }, h("div", { className: "mt-pk mono" }, h("span", null, "Your path"), h("span", { className: "gold" }, "Step " + Math.min(ps.cur + 1, ps.names.length) + " of " + ps.names.length)),
          h("div", { className: "mt-pdots" }, h("span", { className: "mt-dots" }, ps.names.map(function (n, k) { return h("i", { key: n[0], className: k < ps.cur ? "done" : k === ps.cur ? "now" : "", title: n[1] }, k < ps.cur ? "✓" : k + 1); })),
            h("span", { className: "mt-pt" }, h("b", null, ps.now), h("small", null, ps.label + (ps.next ? ". " + ps.next : ""))))),
        h("div", { className: "mt-bacts" },
          h("button", { type: "button", className: "mt-ob", "data-mt-fold": g.id, "aria-expanded": "true", disabled: pin, title: pin ? "Pinned open: unpin it to fold it" : "Fold this group", onClick: function () { setOpen(g.id, false); } }, "Fold ▴"),
          h("button", { type: "button", className: "mt-pin" + (pin ? " on" : ""), "data-mt-pin": g.id, "aria-pressed": pin, onClick: function () { setPin(g.id, !pin); } }, pin ? "📌 Pinned open" : "📌 Pin open"))),
      h("div", { className: "mt-bbody" },
        PI && !v.ns ? AwsajPath.Todo(h, PI, { "data-mt-todo": g.id }) : null,   // R04: "Strand assessment not given yet · Paper ›"
        !v.iv && window.AwsajNext && AwsajNext.note(g) ? h("div", { className: "mt-ns", "data-mt-still": g.id }, h(AwsajNext.Card, { id: g.id, flat: true })) : null,   // it came from Intervention: the tests still to give
        v.ns ? h(OneStep, { v: v, A: A, openS: pastS }) : h(Upcoming, { v: v, A: A, P: P, pastS: pastS, D: D }),
        h(Week, { v: v, A: A, P: P, wb: wb, moreS: moreS }),
        v.ns && !v.ns.set ? null : h(ToEnd, { v: v, A: A, P: P, allS: allS, D: D }),
        v.back.length ? h("div", { className: "mt-sec" }, h("button", { type: "button", className: "mt-fold", "aria-expanded": backS[0], onClick: function () { backS[1](!backS[0]); } }, h("span", { className: "mt-car" + (backS[0] ? " up" : ""), "aria-hidden": "true" }, "▾"), (backS[0] ? "Hide " : "Show ") + "lessons to come back to (" + v.back.length + ")"),
          backS[0] ? h("div", { className: "mt-rows", "data-mt-back-rows": 1 }, v.back.map(function (q) { return h(Row, { key: "b" + q.key, q: q, g: g, note: q.from === "skipped" ? "skipped" : q.from === "added" ? "catch-up: new on this pacing" : "not reached in " + q.from }); })) : null) : null),
      h(Pop, { P: P, v: v, A: A }));
  }
  // audit #42: the one next step (home/nextstep.js), the same card as Home and the strand page. Under it, folded: every
  // assessment of the domain, to change its day or to undo a "Given"
  function OneStep(props) {
    var v = props.v, g = v.g, A = props.A, o = props.openS, L = A.all.filter(function (x) { return x.kind !== "quiz"; }).concat(A.all.filter(function (x) { return x.kind === "quiz"; }));
    return h("div", { className: "mt-ns", "data-mt-ns": v.ns.kind }, h(AwsajNext.Card, { id: g.id, flat: true }),
      h("button", { type: "button", className: "mt-pastb", "aria-expanded": o[0], "data-mt-past": 1, onClick: function () { o[1](!o[0]); } }, "All assessments: change a day, or undo (" + L.length + ") " + (o[0] ? "▴" : "›")),
      o[0] ? h("div", { className: "mt-past", "data-mt-past-list": 1 }, L.map(function (y) {
        return h("div", { key: y.key, className: "mt-pi" + (y.state ? " " + (y.state === "g" ? "given" : "skipt") : ""), "data-mt-test": y.key },
          h("span", { className: "mono" }, nice(y.date)), h(RQ, { x: y }), h(Tag, { k: y.kind }, y.tag), h("b", null, y.name + (y.prev ? " (the last domain)" : "")), h(WhereL, { x: y }),
          h(AssessActs, { x: y, g: g }), h(MoveDate, { x: y, g: g })); })) : null);
  }
  function Upcoming(props) {
    var v = props.v, g = v.g, A = props.A, P = props.P, x = A.up, t = today(), pastS = props.pastS;
    var many = A.late.length > 1 ? A.late.length : 0;
    return h("div", { className: "mt-up" + (x && x.date <= t ? " due" : ""), "data-mt-up": 1 },
      x ? h("div", { className: "mt-bigd" }, h("small", null, dParts(x.date).dw), h("b", null, dParts(x.date).n), h("small", null, dParts(x.date).m)) : null,
      h("div", { className: "mt-upm", "data-mt-due": x && x.date <= t ? 1 : null },
        h("span", { className: "mt-lbl" }, x && x.date < t ? "Upcoming assessment · not marked given yet" : "Upcoming assessment"),
        x ? h("div", { "data-mt-test": x.key }, h("div", { className: "mt-upt" }, h(RQ, { x: x }), h(Tag, { k: x.kind }, x.tag), h("strong", null, x.name + (x.prev ? " (the last domain)" : ""))),
          h(WhereL, { x: x }),
          h("div", { className: "mt-upw" }, h("b", null, whenTxt(x.date)), " · " + nice(x.date)),
          h("small", null, x.sub), h(AssessActs, { x: x, g: g }), h(MoveDate, { x: x, g: g }),
          A.sug ? h(SugLine, { x: A.sug, g: g, mt: 1 }) : null,
          many ? h("p", { className: "mt-fine red" }, plural(many - 1, "more assessment") + " not marked given: see Past assessments.") : null)
          : h("p", { className: "mt-fine" }, "No assessment coming up in this " + (v.iv ? "strand window." : "domain."))),
      h("div", { className: "mt-coming" }, h("span", { className: "mt-lbl" }, "Coming up"), AW() ? AW().Rule(h) : null,
        h("div", { className: "mt-cl" }, A.next.length ? A.next.map(function (y) {
          return h("button", Object.assign({ key: y.key, type: "button", className: "mt-ci", "data-mt-test": y.key }, P.at({ id: "a:" + y.key, x: y })),
            h("span", { className: "mono" }, nice(y.date)), h(RQ, { x: y }), h(Tag, { k: y.kind }, y.tag), h("b", null, y.name), h(WhereL, { x: y }), h("small", null, y.sub)); }) : h("small", null, "Nothing else in this " + (v.iv ? "window." : "domain."))),
        h("button", { type: "button", className: "mt-pastb", "aria-expanded": pastS[0], "data-mt-past": 1, onClick: function () { pastS[1](!pastS[0]); } }, "Past assessments (" + A.past.length + ") " + (pastS[0] ? "▴" : "›"))),
      pastS[0] ? h("div", { className: "mt-past", "data-mt-past-list": 1 }, A.past.length ? A.past.map(function (y) {
        return h("div", { key: y.key, className: "mt-pi" + (y.state ? " " + (y.state === "g" ? "given" : "skipt") : ""), "data-mt-test": y.key },
          h("span", { className: "mono" }, nice(y.date)), h(RQ, { x: y }), h(Tag, { k: y.kind }, y.tag), h("b", null, y.name + (y.prev ? " (the last domain)" : "")), h(WhereL, { x: y }),
          h(AssessActs, { x: y, g: g }), h(MoveDate, { x: y, g: g })); }) : h("small", null, "No past assessments.")) : null);
  }
  function Week(props) {
    var v = props.v, g = v.g, A = props.A, P = props.P, wb = props.wb, t = today(), moreS = props.moreS;
    var tIdx = wb.blocks.findIndex(function (b) { return b.d >= t; }); if (tIdx < 0) tIdx = wb.blocks.length - 1;
    var big = wb.blocks[tIdx], rest = wb.blocks.filter(function (b, k) { return k !== tIdx; });
    var testsOn = function (d) { return A.all.filter(function (x) { return x.date === d; }); };
    var rows = (wb.off || []).concat(wb.shown), nShow = moreS[0] ? rows.length : Math.min(2 + (wb.off || []).length, rows.length);
    var taught = rows.filter(function (q) { var m = g.marks[q.key]; return m && m[0] === "t"; }).length;
    var lessonAt = function (q, d) { return lessonWords(v, q, d, true); };
    var aChip = function (x) { return h("button", Object.assign({ key: x.key, type: "button", className: "mt-achip " + x.kind + (x.state === "g" ? " given" : "") + (x.wkSkip || x.state === "x" ? " skipt" : "") }, P.at({ id: "a:" + x.key, x: x })), h(RQ, { x: x }), h(Tag, { k: x.kind }, x.tag), h("span", null, x.name + (x.state === "g" ? " · given" : "")), h(WhereL, { x: x })); };
    // an assessment has its own day: it is the big tile, with its paper, Mark given, and the day of the next lesson
    var nextL = function (d) { var n = nextLesson(v, d); if (!n) return null;
      return h("small", { className: "mt-nextl", "data-mt-nextl": n.q.key }, "Next lesson " + nice(n.d) + ": ", h("button", Object.assign({ type: "button", className: "mt-link", title: "Teach it early: open it and press Taught" }, P.at({ id: "l:" + n.q.key, q: n.q })), n.q.x.title)); };
    var testTile = function (b) { var x = A.all.find(function (y) { return y.key === b.test.key; }) || Object.assign({ files: {} }, b.test);
      return h("div", { className: "mt-dl", "data-mt-testday": x.key }, h("div", { className: "mt-upt" }, h(RQ, { x: x }), h(Tag, { k: x.kind }, x.tag)),
        h("button", Object.assign({ type: "button", className: "mt-tt" }, P.at({ id: "a:" + x.key, x: x })), x.name + (x.prev ? " (the last domain)" : "")), h(WhereL, { x: x }),
        h(AssessActs, { x: x, g: g }), h("small", null, x.state === "g" ? "Given." : "No lesson today. Press Mark given after the assessment."), nextL(b.d)); };
    return h("div", { className: "mt-sec mt-week", "data-mt-week": 1 },
      h("div", { className: "mt-sech" }, h("span", { className: "serif" }, "This week"), h("span", { className: "mono" }, (WD()[wb.wk] && typeof maWkDate === "function" ? maWkDate(wb.wk) : wb.wk) + " · Week " + wn(wb.wk)),
        h("span", { className: "mt-sr" }, "Taught " + taught + " of " + plural(rows.length, "lesson"))),
      big ? h("div", { className: "mt-wgrid" },
        h("div", { className: "mt-today" + (big.d === t ? "" : " next"), "data-mt-day": big.d, "data-mt-today": 1 },
          h("div", { className: "mt-tdate" }, h("em", null, big.d === t ? "Today" : "Next"), h("small", null, dParts(big.d).dw), h("b", null, dParts(big.d).n), h("small", null, dParts(big.d).m)),
          h("div", { className: "mt-tmain" }, big.items.length ? big.items.map(function (q) { var cl = clOf(q.x), m = g.marks[q.key];
            return h("div", { key: q.key, className: "mt-dl" }, h("span", { className: "mono", "data-mt-lline": 1 }, lessonAt(q, big.d)),
              h("button", Object.assign({ type: "button", className: "mt-tt" }, P.at({ id: "l:" + q.key, q: q })), q.x.title),
              reviewNote(q) ? h("small", { className: "mt-rvn", "data-mt-review": q.key }, reviewNote(q)) : null,
              m ? h("span", { className: "mt-tag " + (m[0] === "t" ? "taught" : "skipped") }, m[0] === "t" ? "✓ Taught" : "Skipped") : null,
              h("div", { className: "mt-db ll-lb" }, cl && typeof maRowBtns === "function" ? maRowBtns(cl, ["sheet", "open", "group"]) : null),
              h("div", { className: "mt-tsr" }, h(TS, { g: g, k: q.key }), h("small", null, "Press Taught after the lesson."))); })
            : big.test ? testTile(big) : h("div", { className: "mt-dl", "data-mt-free": 1 }, h("span", { className: "mono" }, "Catch-up day"), h("p", { className: "mt-fine" }, freeWords(v, big.d)), nextL(big.d)),
            testsOn(big.d).some(function (x) { return big.items.length || !big.test || x.key !== big.test.key; }) ? h("div", { className: "mt-dtests" }, testsOn(big.d).filter(function (x) { return big.items.length || !big.test || x.key !== big.test.key; }).map(aChip)) : null)),
        h("div", { className: "mt-days2" }, rest.map(function (b) {
          var ts = testsOn(b.d), past = b.d < t, empty = !b.items.length && !ts.length;
          return h("div", { key: b.d, className: "mt-day2" + (past ? " past" : "") + (empty && !past ? " free" : "") + (ts.some(function (x) { return x.kind !== "quiz"; }) ? " exam" : ts.length ? " quiz" : ""), "data-mt-day": b.d },
            h("div", { className: "mt-dd" }, h("small", null, dParts(b.d).dw), h("b", null, dParts(b.d).n)),
            h("div", { className: "mt-dm" },
              b.items.map(function (q) { var m = g.marks[q.key], cl = clOf(q.x);
                return h("div", { key: q.key, className: "mt-dl" }, h("span", { className: "mono" }, "Lesson " + (v.seq.indexOf(q) + 1)),
                  h("button", Object.assign({ type: "button", className: "mt-tt small" }, P.at({ id: "l:" + q.key, q: q })), q.x.title),
                  m ? h("span", { className: "mt-tag " + (m[0] === "t" ? "taught" : "skipped") }, m[0] === "t" ? "✓ Taught" : "Skipped") : null,
                  !m ? h("span", { className: "mt-db ll-lb" }, cl && typeof maRowBtns === "function" ? maRowBtns(cl, ["sheet", "open", "group"]) : null) : null); }),
              ts.length ? h("div", { className: "mt-dtests" }, ts.map(aChip)) : null,
              empty ? h("small", null, past ? "Nothing marked" : freeWords(v, b.d)) : null));
        }))) : h("p", { className: "mt-fine mt-pad" }, "No school days this week."),
      // this week's lessons: the site's shared lesson row with Taught | Skip
      rows.length ? h("div", { className: "mt-wl" }, h("div", { className: "mt-wlh" }, h("b", null, "This week's lessons"), h("small", null, plural(rows.length, "lesson") + " · Week " + wn(wb.wk)), h("span", { className: "mt-sr" }, "Taught " + taught + " of " + rows.length)),
        h("div", { className: "mt-rows", "data-mt-week-rows": 1 }, rows.slice(0, nShow).map(function (q) { return h(Row, { key: q.key, q: q, g: g }); })),
        rows.length > nShow || moreS[0] ? h("button", { type: "button", className: "mt-fold", "aria-expanded": moreS[0], onClick: function () { moreS[1](!moreS[0]); } }, h("span", { className: "mt-car" + (moreS[0] ? " up" : ""), "aria-hidden": "true" }, "▾"), moreS[0] ? "Show fewer" : "Show all " + rows.length + " lessons") : null) : null);
  }
  function ToEnd(props) {   // "Lessons to the end": numbered milestones on a black band (mockup 37 Option 2)
    var v = props.v, g = v.g, A = props.A, P = props.P, allS = props.allS, t = today(), C = v.C;
    var live = v.seq.filter(function (q) { return !q.pre; }), u = live.findIndex(function (q) { return !g.marks[q.key]; }); if (u < 0) u = live.length;
    var nLeft = live.filter(function (q) { return !g.marks[q.key]; }).length, taught = live.filter(function (q) { var m = g.marks[q.key]; return m && m[0] === "t"; }).length;
    var tq = live[u];
    var ms = [];
    if (u > 0) ms.push({ id: "done", kind: "done", title: "L" + (v.seq.indexOf(live[0]) + 1) + " to " + (v.seq.indexOf(live[u - 1]) + 1), sub: "Taught", n: "✓" });
    // the lessons left go one a school day from today, as This week shows them (a marked one keeps its day)
    var end = C.z, evs = [], at = plan(v).at, lastD = t;
    live.slice(u).forEach(function (q) { var m = g.marks[q.key], d = m ? (m[1] || q.date) : at[q.key] || (q.date > lastD ? q.date : lastD); if (!m && d > lastD) lastD = d; evs.push({ d: d, q: q }); });
    var lastL = evs.length ? evs[evs.length - 1].d : t;
    A.all.forEach(function (x) { if (x.date >= t && !x.prev && (x.date <= end || x.kind === "domain" || x.kind === "strand2")) evs.push({ d: x.date, x: x }); });
    // school days from today to the end with nothing on them: catch-up days
    schoolDays().forEach(function (d) { if (d >= t && d <= end && !(d === t && live.some(function (q) { var m = g.marks[q.key]; return m && m[1] === t; })) && !evs.some(function (e) { return e.d === d; })) evs.push({ d: d, free: 1 }); });
    evs.sort(function (a, b) { return a.d < b.d ? -1 : a.d > b.d ? 1 : (a.q ? 0 : a.x ? 1 : 2) - (b.q ? 0 : b.x ? 1 : 2); });
    // merge runs of catch-up days; keep at most 10 milestones: later lessons fold into one "+N lessons"
    var ev2 = []; evs.forEach(function (e) { var p = ev2[ev2.length - 1]; if (e.free && p && p.free) p.z = e.d; else ev2.push(Object.assign({}, e)); });
    var nOther = ev2.filter(function (e) { return !e.q; }).length, budget = Math.max(2, 10 - ms.length - nOther - 1), kept = 0, more = null;
    ev2.forEach(function (e) {
      if (e.q) { if (kept < budget) { kept++; ms.push({ id: "l:" + e.q.key, q: e.q, kind: g.marks[e.q.key] ? (g.marks[e.q.key][0] === "t" ? "done" : "skip") : e.q === tq ? "today" : "lesson", title: "L" + (v.seq.indexOf(e.q) + 1), sub: e.q.x.title, d: e.d }); }
        else { if (!more) { more = { id: "more", kind: "more", n0: v.seq.indexOf(e.q) + 1, c: 0, d: e.d }; ms.push(more); } more.c++; more.n1 = v.seq.indexOf(e.q) + 1; more.z = e.d; } }
      else if (e.x) ms.push({ id: "a:" + e.x.key, x: e.x, kind: e.x.kind, title: e.x.kind === "quiz" ? "Weekly quiz" : e.x.kind === "unit" ? "Unit" : e.x.kind === "domain" ? "Domain" : "Strand", sub: e.x.kind === "quiz" ? "" : "assessment", d: e.d, stop: e.x.kind === "domain" });
      else if (e.free) ms.push({ id: "f:" + e.d, kind: "free", title: e.z ? "Catch-up days" : "Catch-up", sub: "", d: e.d, z: e.z });
    });
    var range = function (m) { return m.z && m.z !== m.d ? nice(m.d) + " to " + nice(m.z) : nice(m.d); };
    var onPace = !v.behind;
    return h("div", { className: "mt-sec mt-end", "data-mt-end": 1 },
      h("div", { className: "mt-endl" }, h("span", { className: "mono" }, v.iv ? "Lessons to the end of this strand window" : "Lessons to the end of this domain"),
        h("div", { className: "mt-endn" }, h("b", null, nLeft), h("span", { className: "serif" }, nLeft === 1 ? "lesson left" : "lessons left")),
        h("small", null, (tq ? "Lesson " + (v.seq.indexOf(tq) + 1) + " of " + v.seq.length + " in this " + (v.iv ? "window" : "domain") + (tq && at[tq.key] === t ? " today" : " next") + " · " : "") + taught + " taught"),
        h("span", { className: "mt-pill " + (onPace ? "ok" : "late") }, onPace ? "✓ On pace" : plural(v.behind, "day") + " behind")),
      h("div", { className: "mt-endr" },
        h("div", { className: "mt-endk" }, h("span", { className: "mono gold" }, (v.iv ? strandName(props.D || {}, g.strand) + " · from " + GN[g.start || "PK"] : C.name + " · " + GN[g.grade] + " " + g.pace)),
          h("button", { type: "button", className: "mt-allb", "aria-expanded": allS[0], onClick: function () { allS[1](!allS[0]); } }, (allS[0] ? "Hide every lesson to the end" : "Show every lesson to the end") + " (" + v.seq.length + ") ›")),
        h("ol", { className: "mt-ms", "aria-label": nLeft + " lessons left" }, ms.map(function (m, k) {
          var inner = [h("i", { key: "c", className: "mt-mc " + m.kind }, m.kind === "done" ? "✓" : k + 1),
            h("b", { key: "t" }, m.kind === "more" ? "+" + plural(m.c, "lesson") : m.title), m.kind === "more" ? h("small", { key: "s" }, "L" + m.n0 + " to L" + m.n1) : m.sub ? h("small", { key: "s" }, m.sub) : null,
            m.kind === "today" ? h("em", { key: "e", className: "mt-tod" }, t === m.d ? "Today" : "Next") : m.stop ? h("em", { key: "e", className: "mt-tod" }, "Stop day") : null,
            m.d ? h("span", { key: "d", className: "mono" }, m.kind === "more" ? range({ d: m.d, z: m.z }) : range(m)) : m.kind === "done" ? h("span", { key: "d", className: "mono" }, "Taught") : null];
          return h("li", { key: m.id, className: "mt-m " + m.kind }, (m.q || m.x) ? h("button", Object.assign({ type: "button", className: "mt-mb" }, P.at({ id: m.id, q: m.q, x: m.x })), inner) : h("div", { className: "mt-mb" }, inner));
        })),
        h("div", { className: "mt-fine light" }, "This " + (v.iv ? "window" : "domain") + " ends " + nice(C.z) + "." + (v.iv && v.seq.later ? " " + plural(v.seq.later, "more lesson") + " in the strand after this window." : "") + " Hover or click a lesson or an assessment for its buttons.")),
      allS[0] ? h("div", { className: "mt-rows mt-allrows", "data-mt-all-rows": 1 }, v.seq.map(function (q) { return h(Row, { key: q.key, q: q, g: g }); })) : null);
  }

  // ---------- after the strand assessment: how to group (mockup 10c, Tim's guidance wording)
  function GuidePop(props) {
    return h(Dialog, { id: "guide", wide: true, title: "How grouping works", onClose: props.onClose },
      h("div", { className: "mt-gd" },
        h("div", { className: "mt-gdh" }, h("div", { className: "mt-gdl" }, h("span", { className: "mono" }, "After the strand assessment · 3 steps"), h("b", null, "Make 1 to 3 groups"), h("em", { className: "serif" }, "from what you see in your class.")),
          h("div", { className: "mt-gdr" }, h("span", { className: "mono" }, "The guide"), h("b", null, "2 missed grades in a row"), h("p", null, "Missed = 0 or 1 right. It is generally best to stop there and start at the first of the two."))),
        h("div", { className: "mt-gd3" }, [["Look at your class", ["It helps to put the marked papers in order of starting place. ", h("b", { key: "b" }, "Look for natural groupings:"), " students whose starting places sit close together."]],
          ["Think about class dynamics", ["Scores are one part. ", h("b", { key: "b" }, "Balance them with how your students work together."), " Whole-group learning is generally best when possible: it gives the most direct teaching time."]],
          ["Choose each group's pathway", ["The guide below can help. Then set each group's pathway and starting place. ", h("b", { key: "b" }, "You can change groups and pathways at any time.")]]].map(function (s, k) {
            return h("div", { key: k, className: "mt-gdc" }, h("div", { className: "mt-gdch" }, h("i", null, k + 1), s[0]), h("p", null, s[1])); })),
        h("div", { className: "mt-gd2" },
          h("div", { className: "mt-gdc gl" }, h("div", { className: "mt-gdch" }, "Grade level pathway", h("span", { className: "mono" }, "Generally best when students can access it")), h("p", null, "A good fit for students who ", h("b", null, "can access the grade level lessons"), ", even if they are low. Priority or Essential pacing and the support lessons can help.")),
          h("div", { className: "mt-gdc iv" }, h("div", { className: "mt-gdch" }, "Intervention pathway"), h("p", null, "Designed for students who are ", h("b", null, "more than 2 years behind"), " ", h("em", { className: "mt-and" }, "and"), " ", h("b", null, "cannot access the grade level curriculum"), ". Generally, look for both."))),
        h("div", { className: "mt-acts" }, h("button", { type: "button", className: "pg-btn pri mt-gold", "data-mt-guide-setup": 1, onClick: props.onSetup }, "Set my groups and starting places ›"),
          h("span", { className: "mt-fine" }, "Opens My groups. This is guidance, not a rule. You know your class best."),
          h("button", { type: "button", className: "pg-btn", onClick: props.onClose }, "Close"))));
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
        h("span", { className: "mt-fine" }, ok ? "Saved on this computer only. No student names." : !groups.length ? (s0.groups.length ? "To take every group off, tap Delete my groups." : "Add a group to start.") : "Save wakes up when " + (groups[bad.findIndex(Boolean)] && txt(groups[bad.findIndex(Boolean)].name) || "each group") + " has " + (bad.find(Boolean) || "a name") + ".")),
      window.AwsajHome && AwsajHome.DeleteGroups ? h(AwsajHome.DeleteGroups, { onDone: props.onClose }) : null);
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
        h("p", null, g.name + " teaches the " + plural(n, "lesson") + " first. Its assessments and its next domain start later than the other groups."),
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
          h("div", { className: "mt-nh" }, h("b", null, g.name), h("small", null, (v.next.own ? "The Intervention pathway" : GN[calGrade(g)]) + " starts " + v.next.name + " on " + nice(v.next.a))),
          h("div", { className: "mt-seg", role: "group", "aria-label": "Pathway for " + g.name }, segs.map(function (s) { return h("button", { key: s[0], type: "button", className: c.path === s[0] ? "on" : "", "aria-pressed": c.path === s[0], "data-mt-path": s[0], onClick: function () { set(g.id, { path: s[0] }); } }, s[1]); })),
          c.path === "grade" ? h(React.Fragment, null,
            h(Sel, { label: "Grade", name: "grade", value: c.grade, options: ORDER.map(function (G) { return [G, GN[G]]; }), onChange: function (x) { set(g.id, { grade: x }); } }),
            h(Sel, { label: "Pacing", name: "pace", value: c.pace, options: PACES.map(function (p) { return [p, p]; }), onChange: function (x) { set(g.id, { pace: x }); } }))
            : h(React.Fragment, null,
              h(Sel, { label: "Strand", name: "strand", value: c.strand, ask: "Choose…", need: !c.strand, options: SL.map(function (x) { return [x.id, x.name]; }), onChange: function (x) { set(g.id, { strand: x }); } }),
              h(Sel, { label: "Start grade", name: "start", value: c.start, options: (sr ? sr.grades : ORDER).map(function (G) { return [G, GN[G]]; }), onChange: function (x) { set(g.id, { start: x }); } })),
          c.path === "iv" && c.strand && (c.strand !== g.strand || !was) ? h("p", { className: "mt-fine", "data-mt-newstrand": 1 }, h("b", null, "New strand: give its strand assessment (Form A) first."), " Then check the start grade here.") : null,
          c.path !== g.path ? h("div", { className: "mt-moved" }, "Changed: " + g.name + " moves to the " + (c.path === "iv" ? "intervention" : "grade level") + " pathway.") : null);
      }),
      h("div", { className: "mt-acts" },
        h("button", { type: "button", className: "pg-btn pri", "data-mt-confirm": 1, disabled: vs.some(function (v) { var c = f[v.g.id]; return c.path === "iv" && !c.strand; }),
          onClick: function () { vs.forEach(function (v) { var c = f[v.g.id], ok = Object.assign({}, v.g.ok); ok[v.next.id] = 1; if (c.path === "iv") ok["pop:" + v.next.id] = 1;   // the start grade here is a guess: the card asks again after Form A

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
    useStore(); var u = useUi(), D = useData(), s = load();
    var setupS = React.useState(false), shareS = React.useState(false), guideS = React.useState(false), laterS = React.useState({}), inS = React.useState(incoming);
    var nD = window.AwsajNext ? AwsajNext.useData() : 1;   // drawn again when a Catch-up mark changes
    if (!D || (!nD && s.groups.some(AwsajNext.on))) return h("div", { className: "pg-page", "data-mt-page": 1 }, h("p", { className: "pg-none" }, "Loading…"));
    var vs = s.groups.map(function (g) { return view(g, D); }), As = vs.map(function (v) { return assessOf(v, D); });
    var stop = !setupS[0] && vs.find(function (v) { return v.ended && !laterS[0]["s" + v.g.id]; });
    var nexts = !setupS[0] && !stop && !laterS[0].next ? vs.filter(function (v) { return v.next; }) : [];
    var later = function (k) { return function () { var o = Object.assign({}, laterS[0]); o[k] = 1; laterS[1](o); }; };
    var t = today(), wk = weekOf(t), nWk = Object.keys(WD()).filter(function (k) { return WD()[k] && !WD()[k].extra; }).length;
    // the poster: the soonest assessment of all the groups
    var soon = vs.map(function (v, i) { return { v: v, x: As[i].up }; }).filter(function (o) { return o.x; }).sort(function (a, b) { return a.x.date < b.x.date ? -1 : a.x.date > b.x.date ? 1 : 0; });
    var s0 = soon[0], n0 = s0 ? (s0.x.date <= t ? 0 : sdBetween(t, s0.x.date)) : null;
    var ids = s.groups.map(function (g) { return g.id; }), nOpen = s.groups.filter(function (g, i) { return isOpen(u, g.id, i); }).length, nPin = ids.filter(function (id) { return u.pin[id]; }).length;
    var foldTxt = !s.groups.length ? "" : nOpen === 0 ? "All " + plural(s.groups.length, "group") + " folded" : nOpen === s.groups.length ? "All " + plural(s.groups.length, "group") + " open" : nOpen + " open · " + (s.groups.length - nOpen) + " folded";
    var openSetup = function () { guideS[1](false); setupS[1](true); };
    return h("div", { className: "pg-page mt-page", "data-mt-page": 1 },
      h("div", { className: "mt-poster" },
        h("div", { className: "mt-pl" }, h("span", { className: "mono" }, [s.name, WD()[wk] ? "Week " + wn(wk) + " of " + nWk : "", typeof maWkDate === "function" ? maWkDate(wk).replace(/ · Q\d$/, "") : ""].filter(Boolean).join(" · ")),
          h("h2", null, "My teaching"), h("em", { className: "serif" }, "this week."),
          s.groups.length ? h("div", { className: "mt-gchips" }, vs.map(function (v) { return h("span", { key: v.g.id, style: { "--pc": pathCol(v) } }, h("i", null), v.g.name); })) : null),
        h("div", { className: "mt-pr" },
          h("span", { className: "mono" }, "Soonest assessment · " + (s.groups.length > 1 ? "all " + s.groups.length + " groups" : "my group")),
          s0 ? h("div", { className: "mt-soon", "data-mt-days": n0 }, n0 === 0 ? h("b", { className: "w" }, "Today.") : h(React.Fragment, null, h("b", null, n0), h("em", { className: "serif" }, (n0 === 1 ? "school day" : "school days") + " before the assessment."))) : h("div", { className: "mt-soon" }, h("em", { className: "serif" }, s.groups.length ? "None coming up." : "Set up your groups.")),
          soon.map(function (o, k) { return h("div", { key: o.v.g.id, className: "mt-sl" + (k ? "" : " first") }, h("b", null, o.v.g.name), " ", h(RQ, { x: o.x }), o.x.name + " · " + nice(o.x.date), h(WhereL, { x: o.x })); }),
          h("div", { className: "mt-pacts" },
            h("button", { type: "button", className: "pg-btn", "data-mt-open-setup": 1, onClick: function () { setupS[1](true); } }, Ic("gear"), "My groups"),
            s.groups.length ? h("button", { type: "button", className: "pg-btn", "data-mt-open-share": 1, onClick: function () { shareS[1](true); } }, "Use on another computer") : null,
            h("span", { className: "pg-saved" }, Ic("check", 16), "Saved on this computer only")))),
      inS[0] ? h("div", { className: "mt-in", "data-mt-incoming": 1 }, h("b", null, "This link carries " + (inS[0].name || "a set-up") + " with " + plural(inS[0].groups.length, "group") + "."), " This computer already has groups. ",
        h("button", { type: "button", className: "pg-btn pri", onClick: function () { Store.replace(inS[0]); incoming = null; inS[1](null); } }, "Use the link's groups here"),
        h("button", { type: "button", className: "pg-btn", onClick: function () { incoming = null; inS[1](null); } }, "Keep what is here")) : null,
      !s.groups.length ? h("div", { className: "pg-empty" }, h("h3", { className: "serif" }, "Set up your groups"),
        h("p", null, "Type your name, check off the grades you teach, and make your instructional groups. Each group follows the grade level pathway or an intervention strand. This page then shows each group's week, how far it is, and its assessment days."),
        h("p", null, "Everything is saved in this browser only. There is no sign-in, and no student names are kept."),
        h("div", { className: "mt-acts" }, h("button", { type: "button", className: "pg-btn pri big", "data-mt-start": 1, onClick: function () { setupS[1](true); } }, "Set up my groups"),
          h("button", { type: "button", className: "pg-btn", "data-mt-how": "start", onClick: function () { guideS[1](true); } }, "How grouping works")))
        : h(React.Fragment, null,
          h("div", { className: "mt-gbar", "data-mt-gbar": 1 }, h("span", { className: "mono" }, "Groups"),
            h("button", { type: "button", className: "mt-ob", "data-mt-fold-all": 1, onClick: function () { setAll(ids, false); } }, "▴ Fold all"),
            h("button", { type: "button", className: "mt-ob", "data-mt-open-all": 1, onClick: function () { setAll(ids, true); } }, "▾ Open all"),
            h("span", { className: "mt-gtxt" }, foldTxt + (nPin ? " · " + nPin + " pinned" : "")),
            h("span", { className: "mt-gpin" }, "📌 Pinned groups stay open")),
          vs.map(function (v, i) { var o = isOpen(u, v.g.id, i);
            return o ? h(Band, { key: v.g.id, v: v, A: As[i], D: D, i: i, u: u, onSetup: function () { setupS[1](true); }, onGuide: function () { guideS[1](true); } })
              : h(Folded, { key: v.g.id, v: v, A: As[i], D: D, i: i, u: u }); })),
      setupS[0] ? h(Setup, { D: D, onClose: function () { setupS[1](false); } }) : null,
      shareS[0] ? h(SharePop, { onClose: function () { shareS[1](false); } }) : null,
      guideS[0] ? h(GuidePop, { onClose: function () { guideS[1](false); }, onSetup: openSetup }) : null,
      stop ? h(StopPop, { key: stop.g.id, v: stop, onLater: later("s" + stop.g.id) }) : null,
      nexts.length ? h(NextPop, { vs: nexts, D: D, onLater: later("next") }) : null);
  }

  window.AwsajTeaching = { Page: Page, SugLine: SugLine, store: Store, view: view, assess: assessOf, strandDay: strandDay, ui: { get: uiGet, open: setOpen, pin: setPin, all: setAll }, shareLink: shareLink, unpack: unpack, KEY: KEY,
    week: weekBlocks, plan: plan, dayTest: dayTest, nextLesson: nextLesson, freeWords: freeWords, ownPath: ownPath, lists: calLists, examDay: examDay, tDate: tDate, sched: sched, reviewNote: reviewNote, placeOf: placeOf, lessonWords: lessonWords, clOf: clOf, Row: Row, pathCol: pathCol, today: today, nice: nice, sdBetween: sdBetween };   // used by Home (home.js, wave 2)
})();
