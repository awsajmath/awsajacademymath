/* AwsajWhen: ONE calendar for every page (re-audit 20 Dec, fixes R01, R02, R03 and the unit + domain line; Tim).
   Home, My Teaching, the grade page, the strand pages, the lesson player, the End of lesson card and the Assessments pages
   all ask this file the same questions, so they cannot disagree:
   - the school days (PACING.weekDates in the home app, else home/calendar.js AWSAJ_CAL.weekDates; a short week has only its
     first "days" days, not counting its "off" days: closed days inside the week, as Tue 9 Feb 2027; extra weeks are not school days), the school week of a day, and
     daysBefore(from, day): the school days from `from` (counted when it is a school day) up to the day, NOT counting the day
     (Sun 20 Dec or Mon 4 Jan -> Thu 7 Jan = 3: Mon 4, Tue 5, Wed 6);
   - a lesson's place: "Week 15 · lesson 38 of 40 · Operations and Algebra, lesson 2 of 4". The domain count is the
     domain's LESSONS: a lesson the calendar lists twice (G3 OA repeats 4 lessons in W13) counts once, no assessment days;
     lessonAt(slug, grade, pace) finds it in home/calendar.js (made from My Teaching's own calendar by build_calendar.js);
   - REQUIRED vs SUGGESTED (Tim's rule, corrected 20 Dec): required = each strand's assessment BEFORE that strand is first
     taught (the first day of its first lesson in the domain: often day 1 of the domain, not always: G3 Operations & Algebraic
     Thinking teaches Multiplication and Division from W05 and Operations and Algebra from W14) and the domain assessment at
     the END of each domain. Intervention groups take BOTH tests at the end of a domain (Tim, 25 Dec): the strand retest (Form B, kind
     strand2) on the school day before, then the grade level domain assessment. Everything else (unit pre/post, weekly quizzes,
     strand assessment again for grade level groups, step checks) is suggested.
     strandDay(grade, block, slug) finds a strand's day in home/calendar.js (home/teaching.js does the same from its lists).
   - the spread (a display rule: PACING and the assessment files do not change): a unit (post) assessment goes to its last
     lesson day when that is before the domain assessment day, else to the school day before it; a weekly quiz in a week with a
     unit or domain assessment is "Suggested · skipped in an assessment week"; "strand assessment again" goes to the school
     days after the domain assessment, one a day, on days with no required assessment (o.busy: the next domain's strand days).
   - the one rule line (RULE) and the small REQUIRED / SUGGESTED tags, in one look (the CSS below).
   No student data: it only reads the calendar and the teacher's own settings. */
(function () {
  'use strict';
  if (window.AwsajWhen) return;
  var RULE = 'Required: the strand assessment before a strand is first taught (often day 1 of a domain), and the domain assessment at the end of each domain. Intervention groups also take the strand retest (Form B) at the end of the domain. The rest are suggested.';
  var WHEN_STRAND = 'Before the strand is first taught';   // the short label (was "Day 1 of each domain")
  var DAY = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var GN = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  var PACES = ['Standard', 'Priority', 'Essential'];
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function ymd(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function toD(s) { var a = String(s).split('-').map(Number); return new Date(a[0], a[1] - 1, a[2]); }
  function okDay(d) { return typeof d === 'string' && /^\d{4}-\d\d-\d\d$/.test(d); }
  function today() { return okDay(window.AWSAJ_TODAY) ? window.AWSAJ_TODAY : ymd(new Date()); }
  function nice(s) { if (!okDay(s)) return ''; var d = toD(s); return DAY[d.getDay()] + ' ' + d.getDate() + ' ' + MON[d.getMonth()]; }
  function wn(w) { return parseInt(String(w || '').replace(/\D/g, ''), 10) || 0; }
  function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }

  // ---------- the school calendar
  function CAL() { return window.AWSAJ_CAL || null; }
  function WD() { var P = window.PACING; if (P && P.weekDates && Object.keys(P.weekDates).length) return P.weekDates; var C = CAL(); return (C && C.weekDates) || {}; }
  var memo = { src: null };
  function fresh() { var w = WD(); if (memo.src !== w) memo = { src: w, days: {}, all: null, idx: null, wks: null }; return memo; }
  function weekKeys() { var m = fresh(); if (m.wks) return m.wks; var W = WD(); return (m.wks = Object.keys(W).filter(function (k) { return W[k] && W[k].start; }).sort(function (a, b) { return wn(a) - wn(b); })); }
  function daysOf(wk) {
    var m = fresh(); if (m.days[wk]) return m.days[wk];
    var d = WD()[wk], out = []; if (!d || !d.start) return out;
    for (var x = toD(d.start), z = toD(d.end || d.start), i = 0; x <= z && i < 7; x.setDate(x.getDate() + 1), i++) if ((d.off || []).indexOf(ymd(x)) < 0) out.push(ymd(x));
    if (typeof d.days === 'number' && d.days >= 0 && d.days < out.length) out = out.slice(0, d.days);
    return (m.days[wk] = out);
  }
  function schoolDays() {
    var m = fresh(); if (m.all) return m.all; var W = WD(), out = [], idx = {};
    weekKeys().forEach(function (k) { if (!W[k].extra) daysOf(k).forEach(function (d) { idx[d] = out.length; out.push(d); }); });
    m.idx = idx; return (m.all = out);
  }
  function isSchool(d) { schoolDays(); return fresh().idx[d] != null; }
  // the school week of a day (the week it is in, else the next one)
  function weekOf(day) { var ks = weekKeys(), W = WD(); for (var i = 0; i < ks.length; i++) if (day <= (W[ks[i]].end || W[ks[i]].start)) return ks[i]; return ks[ks.length - 1] || ''; }
  function weekWord(day) { var w = weekOf(day); return w ? 'Week ' + wn(w) : ''; }
  // the school days from `from` (counted when it is a school day) up to `day`, NOT counting `day` itself
  function daysBefore(from, day) { if (!okDay(from) || !okDay(day)) return 0; var n = 0; schoolDays().forEach(function (s) { if (s >= from && s < day) n++; }); return n; }
  function nextSchoolDay(d, k) { var S = schoolDays(); k = k || 1; for (var i = 0; i < S.length; i++) if (S[i] > d) return S[Math.min(S.length - 1, i + k - 1)]; return d; }
  function prevSchoolDay(d) { var S = schoolDays(), p = ''; for (var i = 0; i < S.length && S[i] < d; i++) p = S[i]; return p || d; }
  // "in 3 school days" / "today" / "2 school days ago"
  function whenTxt(d) { var t = today(); if (!okDay(d)) return ''; if (d === t) return 'today'; if (d > t) return 'in ' + plural(Math.max(1, daysBefore(t, d)), 'school day'); return plural(Math.max(1, daysBefore(d, t)), 'school day') + ' ago'; }
  function countdownTxt(n, what) { return n === 1 ? '1 school day before ' + what : n + ' school days before ' + what; }

  // ---------- a lesson's place: the domain's lessons (a lesson listed twice counts once) and the unit's lessons
  function distinct(keys) { var seen = {}, out = []; keys.forEach(function (k) { if (k && !seen[k]) { seen[k] = 1; out.push(k); } }); return out; }
  // "Week 15 · lesson 38 of 40 · Operations and Algebra, lesson 2 of 4" (o: {wk, i, n, unit, ui, un}); parts left out when unknown
  function lessonLine(o, opt) {
    if (!o) return ''; opt = opt || {};
    var a = [];
    if (o.wk && !opt.noWeek) a.push('Week ' + wn(o.wk));
    if (o.i && o.n) a.push((opt.cap && !a.length ? 'Lesson ' : 'lesson ') + o.i + ' of ' + o.n + (opt.inDomain ? ' in this domain' : ''));
    if (o.unit && o.ui && o.un) a.push(o.unit + ', lesson ' + o.ui + ' of ' + o.un);
    return a.join(' · ');
  }
  // the place of one lesson in a list of blocks' lessons ({key, unit}, in order): { i, n, ui, un }
  function placeIn(list, key, unit) {
    var keys = distinct(list.map(function (q) { return q.key; })), i = keys.indexOf(key);
    var uk = unit ? distinct(list.filter(function (q) { return q.unit === unit; }).map(function (q) { return q.key; })) : [], j = uk.indexOf(key);
    return { i: i >= 0 ? i + 1 : 0, n: keys.length, ui: j >= 0 ? j + 1 : 0, un: uk.length };
  }
  // from home/calendar.js (pages without the home app: the lesson player): the lesson `slug` on the grade's calendar at this pace
  // -> { grade, pace, wk, date, i, n, unit, ui, un, dom, block } or null (not on the calendar)
  // wk: the week it is wanted in (a lesson can come again on a review day): its day nearest to that week; else its first day
  function lessonAt(slug, grade, pace, wk) {
    var C = CAL(); if (!C || !C.lk || !slug || !grade) return null;
    var ps = [PACES.indexOf(pace) >= 0 ? pace : 'Standard'].concat(PACES.filter(function (p) { return p !== pace; }));
    var keys = C.lk[grade] || [], ki = keys.indexOf(slug), S = schoolDays(); if (ki < 0) return null;
    for (var p = 0; p < ps.length; p++) {
      var B = C.grades[grade + '|' + ps[p]] || [], best = null;
      B.forEach(function (X, x) { (X.l || []).forEach(function (r, j) { if (r[0] !== ki) return;
        var off = wk ? Math.abs(wn(weekOf(S[r[1]] || '')) - wn(wk)) : 0; if (!best || off < best.off) best = { b: x, at: j, off: off }; }); });
      if (best) {
        var b = best.b, L = B[b].l, at = best.at;
        var un = (C.un[grade] || [])[L[at][2]] || null, list = L.map(function (r) { return { key: r[0], unit: r[2] }; }), pl = placeIn(list, ki, L[at][2] >= 0 ? L[at][2] : null);
        var date = S[L[at][1]] || '';
        return { grade: grade, pace: ps[p], wk: date ? weekOf(date) : '', date: date, i: pl.i, n: pl.n, unit: un ? un[1] : '', unitId: un ? un[0] : '', ui: un ? pl.ui : 0, un: un ? pl.un : 0, dom: B[b].name, block: B[b], other: p > 0, off: best.off };
      }
    }
    return null;
  }
  // the lessons before and after `slug` on the grade's calendar at this pace, in day order ("Where we are" in the lesson player):
  // { last, next } (slugs, '' at the two ends of the grade's year), or null when the lesson is not on that pace's calendar
  function around(slug, grade, pace, wk) {
    var c = lessonAt(slug, grade, pace, wk); if (!c || c.other) return null;
    var C = CAL(), S = schoolDays(), keys = C.lk[grade] || [], ki = keys.indexOf(slug), all = [], at = -1;
    (C.grades[grade + '|' + c.pace] || []).forEach(function (X) { (X.l || []).forEach(function (r) { if (at < 0 && X === c.block && r[0] === ki && (S[r[1]] || '') === c.date) at = all.length; all.push(r[0]); }); });
    if (at < 0) return null;
    var near = function (d) { for (var i = at + d; i >= 0 && i < all.length; i += d) if (all[i] !== ki && !/-mixed-review-/.test(keys[all[i]] || '')) return keys[all[i]] || ''; return ''; };      // (a lesson of two days is one lesson; a review day has no card of its own)
    return { last: near(-1), next: near(1) };
  }
  // the teacher's pace for a grade: a grade-level group of that grade (My Teaching), else the class's (Home), else the Assessments pace
  function paceFor(grade) {
    var get = function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
    var m = get('awsaj_my_teaching_v1'), g = m && Array.isArray(m.groups) ? m.groups.find(function (x) { return x && x.path !== 'iv' && x.grade === grade; }) : null;
    if (g && PACES.indexOf(g.pace) >= 0) return g.pace;
    var c = get('awsaj_class'); if (c && c.grade === grade && PACES.indexOf(c.pace) >= 0) return c.pace;
    var a = null; try { a = localStorage.getItem('awsajAssess:pace'); } catch (e) { }
    return PACES.indexOf(a) >= 0 ? a : 'Standard';
  }
  function groupFor(grade) {
    try { var m = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1') || 'null'); return m && Array.isArray(m.groups) ? m.groups.find(function (x) { return x && x.path !== 'iv' && x.grade === grade; }) || null : null; } catch (e) { return null; }
  }

  // ---------- required or suggested, and the spread
  var REQ = { strand: 1, domain: 1 };
  function isReq(kind, iv) { return !!REQ[kind] || (!!iv && kind === 'strand2'); }
  /* arrange(items, o): items are one domain's assessments, each {kind, key, cal (its calendar day), unitLast (unit: its last
     lesson day)}; o = {domainDay, busy (days with a required assessment after it: the next domain's strand days), nextStart
     (old callers: the next domain's day 1, or ''), iv (an Intervention group: its strand retest is required, on the school day
     before the domain assessment)}. Sets x.req and moves x.cal by the spread rule;
     keeps x.cal0 (the day before the rule). The caller then puts the teacher's own moved day on top. */
  function arrange(items, o) {
    o = o || {}; var dd = o.domainDay || '';
    items.forEach(function (x) {
      x.req = isReq(x.kind, o.iv); if (x.cal0 == null) x.cal0 = x.cal;
      if (x.kind === 'unit' && dd && x.cal >= dd) x.cal = prevSchoolDay(dd);
    });
    var again = items.filter(function (x) { return x.kind === 'strand2'; });
    if (o.iv && dd) { again.forEach(function (x) { x.cal = prevSchoolDay(dd); }); again = []; }
    if (again.length && dd) {
      // one a day after the domain assessment, never on a day with a required assessment (this domain's or the next one's)
      var busy = {}; (o.busy || []).concat(o.nextStart ? [o.nextStart] : []).forEach(function (d) { if (okDay(d)) busy[d] = 1; });
      items.forEach(function (x) { if (x.req && okDay(x.cal)) busy[x.cal] = 1; });
      var d = dd, S = schoolDays();
      again.forEach(function (x) { var n = nextSchoolDay(d), guard = 0; while (busy[n] && n !== d && guard++ < S.length) { d = n; n = nextSchoolDay(d); } x.cal = n; busy[n] = 1; d = n; });
    }
    return items;
  }
  // the Intervention pathway's own calendar: a strand's fixed block in the year (Tim, 21 Dec): strands in the pathway's order,
  // each gets its share of the school days S by its key lessons (Short path steps). a: first day (strand assessment), z: last day
  // (retest), next: the next strand and its first day. Used by the strand page (pathway.js), My Teaching and Home (teaching.js).
  function keyLessons(x) { return x.rungs.reduce(function (a, r) { return a + r.steps.filter(function (q) { return q.short; }).length; }, 0); }
  function slotOf(s, strands, S) {
    var sum = function (l) { return l.reduce(function (a, x) { return a + keyLessons(x); }, 0); }, all = sum(strands) || 1, i = Math.max(0, strands.findIndex(function (x) { return x.id === s.id; }));
    var pre = sum(strands.slice(0, i)), n = S.length, ia = Math.min(n - 1, Math.round(pre / all * n)), iz = Math.max(ia, Math.min(n - 1, Math.round((pre + keyLessons(s)) / all * n) - 1));
    return { a: S[ia], z: S[iz], next: strands[i + 1] || null, nextDay: S[Math.min(n - 1, iz + 1)] };
  }
  // a group's own days for its strand on the pathway itself: the strand's weeks, moved when the group began it later
  // (My Teaching, Home and the strand page all read this one)
  function ownSlot(g, s, strands, S) {
    var o = slotOf(s, strands, S), a = o.a, z = o.z; if (!g || g.strand !== s.id) return { a: a, z: z };
    var w = (g.was || []).slice(), from = g.since || "", k = w.length - 1; if (k >= 0) { while (k > 0 && w[k].path === "iv" && w[k].strand === g.strand) k--; if (w[k].strand !== g.strand || w[k].path !== "iv") from = w[k].u; }
    var i = from ? S.findIndex(function (d) { return d >= from; }) : -1, n = S.indexOf(z) - S.indexOf(a);
    if (i >= 0 && z < from) { a = S[i]; z = S[Math.min(S.length - 1, i + n)]; } else if (i >= 0 && a > from) a = S[i];
    return { a: a, z: z };
  }
  // a weekly quiz in a school week with a unit or domain assessment, or a required strand retest (not skipped) is skipped there: x.wkSkip
  function quizWeeks(all) {
    var busy = {};
    all.forEach(function (x) { if ((x.kind === 'unit' || x.kind === 'domain' || (x.kind === 'strand2' && x.req)) && x.state !== 'x' && x.date) busy[weekOf(x.date)] = 1; });
    all.forEach(function (x) { if (x.kind === 'quiz') x.wkSkip = !!(x.date && busy[weekOf(x.date)]) && x.state !== 'g'; });
    return all;
  }
  // the upcoming one: the first not given and not skipped from today (late required ones first)
  function upcoming(all, t, since) {
    t = t || today(); since = since || t;   // a late one counts from the day the group was set up (My Teaching's rule)
    var open = all.filter(function (x) { return !x.state && !x.wkSkip; });
    var late = open.filter(function (x) { return x.req && x.date < t && x.date >= since; }), soon = open.filter(function (x) { return x.date >= t; });
    // S02 A (Tim, 23 Dec): the next REQUIRED assessment is the upcoming one; a suggested one only when no required one is coming
    return late[0] || soon.filter(function (x) { return x.req; })[0] || soon[0] || null;
  }

  // the day a strand is first taught in a block of home/calendar.js (B: a grades["G3|Standard"] block): the first day of its
  // first lesson there (its unit's strand slug, un[grade][i][2]); else the block's day 1
  function strandDay(grade, B, sl) {
    var C = CAL(), un = (C && C.un && C.un[grade]) || [], S = schoolDays(), L = (B && B.l) || [];
    if (B && B.t && S[B.t['strand:' + sl]]) return S[B.t['strand:' + sl]];   // its own step in the pacing (calendar.js t)
    for (var j = 0; j < L.length; j++) { var u = un[L[j][2]]; if (u && u[2] === sl && S[L[j][1]]) return S[L[j][1]]; }
    return (B && B.a) || '';
  }
  // the assessments around today on a grade's calendar (pages without the home app: the End of lesson card), the same keys and
  // names My Teaching uses (home/teaching.js testsOf + quizzesOf), arranged by the rule; g: the teacher's group (given, moved)
  function calTests(grade, pace, g, t) {
    var C = CAL(); t = t || today(); if (!C || !C.grades) return [];
    var B = (C.grades[grade + '|' + pace] || []).filter(function (x) { return x.kind !== 'enrich'; }), S = schoolDays(), un = (C.un || {})[grade] || [], sn = C.sn || {};
    var i = -1; B.forEach(function (x, k) { if (x.a <= t) i = k; }); if (i < 0) i = 0;
    var L = B[i], N = B[i + 1]; if (!L) return [];
    var dom = L.name, W = function (o) { return whereLine(Object.assign({ grade: grade, dom: dom }, o)); };
    var uName = function (ix) { return un[ix] ? un[ix][1] : ''; };
    var firstUnit = function (X, sl) { var r = (X.l || []).find(function (q) { return q[2] >= 0 && (un[q[2]] || [])[2] === sl; }) || (X.l || []).find(function (q) { return q[2] >= 0; }); return r ? uName(r[2]) : ''; };
    var out = [], add = function (o) { out.push(o); };
    (L.s || []).forEach(function (sl) { add({ key: 'strand:' + sl + ':' + L.id, kind: 'strand', name: 'Strand assessment · ' + (sn[sl] || sl), cal: strandDay(grade, L, sl), where: W({ unit: firstUnit(L, sl) }) }); });
    (L.up || []).forEach(function (ui) { var last = ''; (L.l || []).forEach(function (q) { if (q[2] === ui && S[q[1]]) last = S[q[1]]; });
      var own = L.t && un[ui] && S[L.t['upost:' + un[ui][0]]]; if (own) last = own;
      // S01 B (Tim, 23 Dec): the domain assessment on the domain's last day takes the place of a unit assessment that week
      if (!own && last && L.t && S[L.t.exam] && weekOf(S[L.t.exam]) === weekOf(last)) return;
      if (last) add({ key: 'upost:' + (un[ui] ? un[ui][0] : ui), kind: 'unit', name: 'End of unit assessment', cal: last, where: W({ unit: uName(ui) }) }); });
    var wks = []; (L.l || []).forEach(function (q) { var d = S[q[1]], w = d ? weekOf(d) : ''; if (w && !/\.W\d+$/.test(((CAL() || {}).lk || {})[grade] && CAL().lk[grade][q[0]] || '') && wks.indexOf(w) < 0) wks.push(w); });
    wks.forEach(function (w) { var d = daysOf(w); if (d.length) add({ key: 'wq:' + grade + ':' + w, kind: 'quiz', name: 'Weekly quiz · Week ' + wn(w), cal: d[d.length - 1], where: W({}) }); });
    var xd = (L.t && S[L.t.exam]) || L.z;   // the domain assessment on its own day in the pacing (calendar.js t.exam)
    if (L.end) add({ key: L.end, kind: 'domain', name: 'Domain assessment', cal: xd, where: W({}) });
    (L.s || []).forEach(function (sl) { add({ key: 'strand2:' + sl + ':' + L.id, kind: 'strand2', name: 'Strand assessment again · ' + (sn[sl] || sl), cal: xd, where: W({}) }); });
    var nDays = N ? (N.s || []).map(function (sl) { return strandDay(grade, N, sl); }) : [];
    arrange(out, { domainDay: xd, busy: nDays.filter(function (d) { return d > xd; }) });
    if (N) (N.s || []).forEach(function (sl, k) { out.push({ key: 'strand:' + sl + ':' + N.id, kind: 'strand', req: true, name: 'New strand assessment · ' + (sn[sl] || sl), cal: nDays[k], where: whereLine({ grade: grade, dom: N.name, unit: firstUnit(N, sl) }) }); });
    var mv = (g && g.moved) || {}, gv = (g && g.given) || {};
    out.forEach(function (x) { x.date = okDay(mv[x.key]) ? mv[x.key] : x.cal; x.state = gv[x.key] || ''; });
    out.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; });
    return quizWeeks(out);
  }

  // ---------- the words and the look
  // "Grade 5 · Number & Operations: Fractions · Unit: Add and subtract fractions" ({grade, dom, unit, strand, iv})
  function whereLine(o) {
    if (!o) return '';
    return [o.iv ? o.iv : (GN[o.grade] || o.grade || ''), o.dom || '', o.unit ? 'Unit: ' + o.unit : '', o.strand ? 'Strand: ' + o.strand : ''].filter(Boolean).join(' · ');
  }
  function tagHtml(req, extra) { return '<span class="aw-rq ' + (req ? 'req' : 'sug') + '" data-aw-req="' + (req ? 1 : 0) + '">' + (req ? 'Required' : 'Suggested') + '</span>' + (extra ? '<span class="aw-rqx">' + esc(extra) + '</span>' : ''); }
  function ruleHtml(extra) { return '<p class="aw-rule" data-aw-rule="1"><b>Rule</b><span>' + esc(RULE) + '</span></p>' + (extra ? '<p class="aw-rule-x">' + esc(extra) + '</p>' : ''); }
  function whereHtml(s) { return s ? '<small class="aw-where" data-aw-where="1">' + esc(s) + '</small>' : ''; }
  // React versions (pass React.createElement)
  function Tag(h, req, extra) { return h('span', { className: 'aw-tagw' }, h('span', { className: 'aw-rq ' + (req ? 'req' : 'sug'), 'data-aw-req': req ? 1 : 0 }, req ? 'Required' : 'Suggested'), extra ? h('span', { className: 'aw-rqx' }, extra) : null); }
  function Rule(h, key) { return h('p', { className: 'aw-rule', 'data-aw-rule': 1, key: key || 'awrule' }, h('b', null, 'Rule'), h('span', null, RULE)); }
  function Where(h, s) { return s ? h('small', { className: 'aw-where', 'data-aw-where': 1 }, s) : null; }
  var CSS = '.aw-rq{display:inline-block;font:700 12px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;padding:3px 6px 2px;border-radius:3px;vertical-align:middle;white-space:nowrap}' +
    '.aw-rq.req{background:#1A1614;color:#fff;border:1.5px solid #1A1614}.aw-rq.sug{background:transparent;color:#5A524A;border:1.5px solid #8E857A}' +
    '.aw-rqx{font-weight:600;font-size:12px;line-height:1.2;color:#5A524A;margin-left:6px;vertical-align:middle}.aw-tagw{display:inline-flex;align-items:center;gap:0;margin-right:6px;vertical-align:middle}' +
    '.aw-rule{display:inline-flex;align-items:center;gap:8px;margin:6px 0;padding:6px 10px 6px 6px;background:#1A1614;color:#fff;border-radius:6px;font-weight:600;font-size:13px;line-height:1.3;max-width:100%;box-shadow:2px 2px 0 #F6C96A}' +
    '.aw-rule b{background:#F6C96A;color:#1A1614;font:800 12px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;padding:4px 6px 3px;border-radius:3px;flex:none}' +
    '.aw-rule-x{margin:2px 0 6px;font-size:13px;color:#3A332D}' +
    '.aw-where{display:block;font-weight:500;font-size:12px;line-height:1.3;color:#5A524A;margin-top:2px}.aw-dark .aw-where,.aw-where.dk{color:#D9CFBF}' +
    '.aw-dark .aw-rq.req{background:#fff;color:#1A1614;border-color:#fff}.aw-dark .aw-rq.sug{color:#D9CFBF;border-color:#A69C8E}.aw-dark .aw-rule{background:#2A2420;border:1.5px solid #F6C96A;box-shadow:none}' +
    '.aw-skip{font-weight:600;font-size:12px;line-height:1;min-height:32px;background:none;border:0;color:#5A524A;text-decoration:underline;cursor:pointer;padding:4px 6px}.aw-skip[aria-pressed="true"]{color:#1A1614;font-weight:800}';
  function css() { if (document.getElementById('awWhenCss') || !document.head) return; var s = document.createElement('style'); s.id = 'awWhenCss'; s.textContent = CSS; document.head.appendChild(s); }
  css(); if (!document.getElementById('awWhenCss')) document.addEventListener('DOMContentLoaded', css);

  window.AwsajWhen = { RULE: RULE, WHEN_STRAND: WHEN_STRAND, strandDay: strandDay, today: today, nice: nice, wn: wn, okDay: okDay, schoolDays: schoolDays, isSchool: isSchool, daysOf: daysOf, weekOf: weekOf, weekWord: weekWord,
    daysBefore: daysBefore, nextSchoolDay: nextSchoolDay, prevSchoolDay: prevSchoolDay, whenTxt: whenTxt, countdownTxt: countdownTxt,
    distinct: distinct, placeIn: placeIn, lessonLine: lessonLine, lessonAt: lessonAt, around: around, paceFor: paceFor, groupFor: groupFor,
    slotOf: slotOf, ownSlot: ownSlot, keyLessons: keyLessons, isReq: isReq, arrange: arrange, calTests: calTests, quizWeeks: quizWeeks, upcoming: upcoming, whereLine: whereLine,
    tagHtml: tagHtml, ruleHtml: ruleHtml, whereHtml: whereHtml, Tag: Tag, Rule: Rule, Where: Where, GN: GN };
})();
