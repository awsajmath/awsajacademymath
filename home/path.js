/* Your path, one renderer for Home and My Teaching (re-audit 20 Dec, R04 A + R05 A).
   window.AwsajPath:
     STEPS                     the 6 steps
     setup()                   the saved set-up state (localStorage awsaj_setup_v2)
     info(g, v, A, s)          a group's step on Your path: { step, next, due, ended, ckey, left, later, todo }
                               (g: a My Teaching group, v: AwsajTeaching.view, A: AwsajTeaching.assess, s: setup())
     laterOf(g, A, s)          the strand assessment items of this domain still to give when set-up step 3 said "later"
     Dots(h, {cur, later})     6 joined dots: black done, gold now, pale later; step 3 an open gold ring while "later"
     Card(h, I, {dark})        the kicker "Your path · Step N of 6", the dots, the bold step name and the Next line
     Todo(h, I, attrs)         "Strand assessment not given yet · Paper ›" (only while I.later)
   "I will give it later" (set-up step 3, a:"later") is NOT done: step 3 stays an open gold ring with a "To do" tag until the
   group's strand assessment is marked given (My Teaching "Mark given") or step 3 is changed to "I have given it". */
(function () {
  "use strict";
  var STEPS = ["Who you are", "Where we are in the year", "Give the strand assessment", "Make 1 to 3 groups and choose pathways", "Teach the unit", "Unit and domain assessments"];
  var SKEY = "awsaj_setup_v2";
  function setup() { try { var o = JSON.parse(localStorage.getItem(SKEY) || "null"); return o && typeof o === "object" ? o : {}; } catch (e) { return {}; } }
  function T() { return window.AwsajTeaching || null; }
  function today() { var t = T(); if (t && t.today) return t.today(); var d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function nice(d) { var t = T(); return d && t && t.nice ? t.nice(d) : d || ""; }

  // the strand assessment items of the group's domain now (not the next domain's "New strand assessment") not marked given yet;
  // only those whose day has come (20 Dec: a strand first taught later in the domain, like G3 Operations and Algebra in W14,
  // is not "to do" before then)
  function laterOf(g, A, s) {
    s = s || setup(); if (s.a !== "later" || !A || !A.all) return [];
    var td = today(), its = A.all.filter(function (x) { return x.kind === "strand" && !x.nb && !x.prev; });
    if (its.some(function (x) { return x.state === "g"; })) return [];
    return its.filter(function (x) { return !x.date || x.date <= td; });
  }
  function stepName(step, ended, iv) { return step === 0 && ended ? "Check my groups" : step === 5 ? (iv ? "Give the strand retest and the domain assessment" : "Give the unit and domain assessments") : STEPS[step]; }
  function info(g, v, A, s) {
    s = s || setup();
    var td = today(), left = v.seq.filter(function (x) { return !g.marks[x.key] && !x.pre; }).length;
    var dGiven = A.all.some(function (x) { return x.kind === "domain" && !x.prev && x.state === "g"; });
    var ckey = g.id + "|" + (v.cal ? v.cal.id : "") + "|" + (v.C ? v.C.id : "");
    var ended = !!v.C && (v.C.z < td || dGiven || !!v.next) && !((s.chk || {})[ckey]);
    // S02: the step goes by the next one by date (A.first, a suggested unit assessment due today too); the Next line names the
    // next REQUIRED one (A.up, required on top)
    var up = A.up, f1 = A.first || up, due = !!(f1 && f1.date <= td && f1.kind !== "quiz");
    var step = ended ? 0 : (due && /unit|domain|strand2/.test(f1.kind)) || (!left && v.C) ? 5 : 4;
    var next = step === 0 ? "Next: where we are in the year, then the strand assessment"
      : step === 5 ? "Next: a new domain. Back to step 2."
      : up ? "Next: " + up.name + " \u00b7 " + nice(up.date) : !A.all.some(function (x) { return !x.prev && !x.state && /unit|domain|strand2/.test(x.kind); }) ? (left ? "Next: the lessons that are left" : "Next: a new domain. Back to step 2.") : v.iv ? "Next: the strand retest and the domain assessment" : "Next: the unit and domain assessments";
    // audit #42: a group with the one next step (home/nextstep.js) takes its step from there, so Your path cannot say something else
    var one = window.AwsajNext && window.AwsajNext.pathOf(g);
    if (one) return { step: one.step, next: one.title ? "Next: " + one.title : "", due: !!(one.r && one.r.date && one.r.date <= td && one.r.key), ended: false, ckey: ckey, left: left, later: false, todo: [], name: stepName(one.step, false, true), one: one.r };
    var todo = laterOf(g, A, s);
    return { step: step, next: next, due: due, ended: ended, ckey: ckey, left: left, later: todo.length > 0, todo: todo, name: stepName(step, ended, v.iv) };
  }

  function Dots(h, props) {
    var later = !!props.later;
    return h("span", { className: "hm2-dots" + (props.big ? " big" : ""), "aria-label": "Step " + (props.cur + 1) + " of 6" + (later && props.cur > 2 ? ". Step 3 is still to do" : "") }, STEPS.map(function (n, k) {
      var todo = later && k === 2 && k < props.cur;
      return h("i", { key: k, title: (k + 1) + ". " + n + (todo ? " (to do)" : ""), "data-aw-todo": todo ? 1 : null, className: todo ? "todo" : k < props.cur ? "done" : k === props.cur ? "now" : "" }, todo ? k + 1 : k < props.cur ? "\u2713" : k + 1);
    }));
  }
  function TodoTag(h) { return h("span", { className: "aw-todo", "data-aw-todo-tag": 1 }, "Step 3 to do"); }
  // I: info() (or anything with step, name, next, later)
  function Card(h, I, o) {
    o = o || {};
    return h("div", { className: "aw-path" + (o.dark ? " aw-dark" : ""), "data-aw-path": I.step + 1, "data-aw-later": I.later ? 1 : null },
      h("div", { className: "hm2-apk mono" }, h("span", null, "Your path"), h("span", { className: "gold" }, "Step " + (I.step + 1) + " of 6")),
      h("div", { className: "hm2-apb" }, Dots(h, { cur: I.step, later: I.later }),
        h("b", { className: "hm2-asn" }, I.name || stepName(I.step, I.ended), I.later && I.step > 2 ? TodoTag(h) : null),
        I.next ? h("small", null, I.next) : null),
      o.after || null);
  }
  function Todo(h, I, attrs) {
    if (!I || !I.later) return null;
    var x = I.todo && I.todo[0], paper = x && x.files && x.files.paper;
    return h("div", Object.assign({ className: "aw-todol", "data-aw-todo-line": 1 }, attrs || {}),
      h("b", null, "Strand assessment not given yet"),
      paper ? h("a", { href: paper, target: "_blank", rel: "noreferrer", "data-aw-todo-paper": 1, title: "The strand assessment paper (PDF) to print" + (x && x.name ? ": " + x.name : "") }, "Paper \u203a") : null);
  }

  var CSS = ".hm2-dots i.todo{background:#FFF6DD;border-color:#E0A526;color:#6B4A00;box-shadow:0 0 0 2px rgba(246,201,106,.55)}" +
    ".hm2-dots i.todo::before{background:#1A1614}" +
    ".aw-todo{display:inline-block;margin-left:8px;vertical-align:2px;font:700 12px/1 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;padding:3px 6px 2px;border-radius:3px;border:1.5px solid #E0A526;background:#FFF6DD;color:#6B4A00;white-space:nowrap}" +
    ".aw-todol{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#FFF6DD;border-top:2px solid #E0A526;border-bottom:2px solid #E0A526;padding:7px 12px;font-size:15px;color:#4A3300}" +
    ".aw-todol a{font-weight:800;color:#2E7D32;text-decoration:underline;white-space:nowrap;min-height:28px;display:inline-flex;align-items:center}" +
    ".aw-dark .hm2-apk{background:none;padding:0 0 6px;color:#CFC6B8}" +
    ".aw-dark .hm2-apb{padding:0;border:0;gap:4px}" +
    ".aw-dark .hm2-dots i{background:#1A1614;border-color:#8A8178;color:#CFC6B8}" +
    ".aw-dark .hm2-dots i:not(:first-child)::before{background:#8A8178}" +
    ".aw-dark .hm2-dots i.done{background:#fff;border-color:#fff;color:#1A1614}" +
    ".aw-dark .hm2-dots i.done::before,.aw-dark .hm2-dots i.now::before,.aw-dark .hm2-dots i.todo::before{background:#fff}" +
    ".aw-dark .hm2-dots i.now{background:#F6C96A;border-color:#F6C96A;color:#1A1614}" +
    ".aw-dark .hm2-dots i.todo{background:#1A1614;border-color:#F6C96A;color:#F6C96A}" +
    ".aw-dark .hm2-asn{color:#F6C96A;font-size:17px}" +
    ".aw-dark .hm2-apb small{color:#E8E1D6;font-size:13.5px}" +
    ".aw-dark .aw-todo{background:none;color:#F6C96A;border-color:#F6C96A}";
  function css() { if (document.getElementById("awPathCss") || !document.head) return; var s = document.createElement("style"); s.id = "awPathCss"; s.textContent = CSS; document.head.appendChild(s); }
  css(); if (!document.getElementById("awPathCss")) document.addEventListener("DOMContentLoaded", css);

  window.AwsajPath = { STEPS: STEPS, setup: setup, info: info, laterOf: laterOf, stepName: stepName, Dots: Dots, Card: Card, Todo: Todo, TodoTag: TodoTag };
})();
