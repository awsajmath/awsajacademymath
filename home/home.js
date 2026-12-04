/* The home app's class setup, Today and This week (Tim, 4 Dec, "Simplify" 1, 4, 5 and 10; handoff/SPED_ELL_DECISIONS.md).
   Loaded by index.html before the app. It only defines things; they are used when the app renders, so the app's globals
   (React, PAC, GRADES, maGradePlan, customLesson, trkCurrentWeek, MaIc, MA_B, MA_PRI) are read at render time.
   My class: grade, pacing for each pathway and the assessments included, saved on this device (localStorage "awsaj_class").
   "Copy my setup link" puts the setup in the URL hash (#setup&grade=G3&pace=Standard...) so another device can restore it.
   No logins and no student data: the setup is only a grade, pacings, a strand and rung, a week and five switches. */
(function () {
  "use strict";
  var KEY = "awsaj_class", PACE_KEY = "awsajAssess:pace";
  var PACES = ["Standard", "Priority", "Essential"];
  var PACE_HELP = { Standard: "every lesson", Priority: "a shorter path", Essential: "the shortest path" };
  var ASSESS = [["strand", "Strand assessments", "Before each unit, Form A or Form B"], ["unit", "Unit assessments", "Pre-assessment on the first day, post-assessment on the last day"],
    ["intervention", "Intervention assessments", "The rung assessments on the Intervention pathway"], ["quiz", "Weekly quizzes", "One a week, for the pacing you teach"],
    ["ccss", "CCSS domain assessments", "At the end of each domain"]];
  var GRADE_IDS = ["PK", "K", "G1", "G2", "G3", "G4", "G5"];

  function get(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { } }
  function paceOf(v) { v = String(v || ""); v = v.charAt(0).toUpperCase() + v.slice(1).toLowerCase(); return PACES.indexOf(v) >= 0 ? v : "Standard"; }
  function wk(v) { return /^W\d\d$/.test(String(v || "")) ? v : ""; }

  // ---------- the setup: read, clean, save
  function blank() {
    return { grade: "", pace: paceOf(get(PACE_KEY, "Standard")), iv: { strand: "", rung: "", pace: "Standard", start: "" },
      assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true } };
  }
  function clean(x) {
    var c = blank(); x = x || {};
    if (GRADE_IDS.indexOf(x.grade) >= 0) c.grade = x.grade;
    if (x.pace) c.pace = paceOf(x.pace);
    var iv = x.iv || {};
    c.iv.strand = /^[a-z-]{3,60}$/.test(iv.strand || "") ? iv.strand : "";
    c.iv.rung = GRADE_IDS.indexOf(iv.rung) >= 0 ? iv.rung : "";
    c.iv.pace = paceOf(iv.pace); c.iv.start = wk(iv.start);
    if (x.assess) ASSESS.forEach(function (a) { if (a[0] in x.assess) c.assess[a[0]] = !!x.assess[a[0]]; });
    return c;
  }
  function load() { try { var v = JSON.parse(get(KEY, "null")); return v && v.grade ? clean(v) : null; } catch (e) { return null; } }
  function save(c) {
    c = clean(c); put(KEY, JSON.stringify(c));
    put(PACE_KEY, c.pace);                       // the lesson list and the assessment strips read the pacing from here
    window.dispatchEvent(new Event("awsaj-class"));
    return c;
  }

  // ---------- the setup link: #setup&grade=G3&pace=Standard&strand=...&rung=G1&ivpace=Essential&start=W13&assess=strand,unit
  function toHash(c) {
    var q = ["grade=" + c.grade, "pace=" + c.pace];
    if (c.iv.strand) q.push("strand=" + c.iv.strand, "rung=" + c.iv.rung, "ivpace=" + c.iv.pace, "start=" + c.iv.start);
    q.push("assess=" + ASSESS.filter(function (a) { return c.assess[a[0]]; }).map(function (a) { return a[0]; }).join(","));
    return "#setup&" + q.join("&");
  }
  function fromHash(h) {
    if (!/^#setup(&|$)/.test(h || "")) return null;
    var p = {}; String(h).slice(7).split("&").forEach(function (kv) { var i = kv.indexOf("="); if (i > 0) p[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });
    if (GRADE_IDS.indexOf(p.grade) < 0) return null;
    var on = String(p.assess || "").split(",");
    var as = {}; ASSESS.forEach(function (a) { as[a[0]] = p.assess == null ? true : on.indexOf(a[0]) >= 0; });
    return clean({ grade: p.grade, pace: p.pace, iv: { strand: p.strand, rung: p.rung, pace: p.ivpace, start: p.start }, assess: as });
  }
  function link(c) { return location.href.split("#")[0] + toHash(c); }
  // a setup link opened on this device: used at once when there is no setup yet, otherwise the home page asks first
  var pending = null;
  function takeLink() {
    var c = fromHash(location.hash); if (!c) return;
    try { history.replaceState(null, "", location.href.split("#")[0]); } catch (e) { }
    var mine = load();
    if (!mine || toHash(mine) === toHash(c)) { save(c); pending = { done: true, c: c }; } else pending = { c: c };
    window.dispatchEvent(new Event("awsaj-setup-link"));
  }
  takeLink();
  window.addEventListener("hashchange", takeLink);     // a link pasted into a tab already on the site

  // ---------- React helpers (read at render time)
  function h() { return React.createElement.apply(React, arguments); }
  function useClass() {
    var s = React.useState(load), c = s[0], set = s[1];
    React.useEffect(function () { var f = function () { set(load()); }; window.addEventListener("awsaj-class", f); return function () { window.removeEventListener("awsaj-class", f); }; }, []);
    return c;
  }
  function gradeOf(id) { return (typeof GRADES !== "undefined" ? GRADES : []).find(function (g) { return g.id === id; }) || { id: id, name: id, color: "#E8DFCB", tone: "#1A1614" }; }
  function short(id) { return id === "PK" ? "PK4" : id === "K" ? "K" : id.slice(1); }
  function weeks() { var wd = (window.PACING || {}).weekDates || {}; return Object.keys(wd).filter(function (w) { return !wd[w].extra; }).sort(); }
  function curWeek() { return typeof trkCurrentWeek === "function" ? trkCurrentWeek() : "W01"; }
  var PW = null;
  function loadPathways() { if (!PW) PW = fetch("lessons/intervention/pathways.json").then(function (r) { if (!r.ok) throw new Error("pathways " + r.status); return r.json(); }); return PW; }
  function usePathways() {
    var s = React.useState(null); React.useEffect(function () { var on = true; loadPathways().then(function (d) { if (on) s[1](d); }).catch(function () { }); return function () { on = false; }; }, []);
    return s[0];
  }
  function Ic(n, sz) { return typeof MaIc === "function" ? h(MaIc, { n: n, s: sz || 20 }) : null; }

  // ---------- the My class panel
  function Seg(props) {  // a row of big buttons, one pressed
    return h("div", { role: "group", "aria-label": props.label, className: "hm-seg" }, props.items.map(function (it) {
      var v = it[0], on = props.value === v;
      return h("button", Object.assign({ key: v, type: "button", "aria-pressed": on, onClick: function () { props.onChange(v); } }, props.attr ? props.attr(v) : null),
        h("b", null, it[1]), it[2] ? h("small", null, it[2]) : null);
    }));
  }
  function SetupPanel(props) {
    var saved = load();
    var st = React.useState(function () { return saved || clean({ grade: "" }); }), c = st[0], setC = st[1];
    var cp = React.useState(""), copied = cp[0], setCopied = cp[1];
    var pw = usePathways();
    var ref = React.useRef(null);
    React.useEffect(function () {
      var k = function (e) { if (e.key === "Escape") props.onClose(); };
      document.addEventListener("keydown", k);
      if (ref.current) { var b = ref.current.querySelector("[data-close]"); if (b) b.focus(); }
      return function () { document.removeEventListener("keydown", k); };
    }, []);
    var upd = function (f) { var n = clean(JSON.parse(JSON.stringify(c))); f(n); n = clean(n); setC(n); setCopied(""); if (n.grade) save(n); else { put(PACE_KEY, n.pace); window.dispatchEvent(new Event("awsaj-class")); } };
    var strands = pw ? pw.strands || [] : [], S = strands.find(function (s) { return s.id === c.iv.strand; });
    var rungs = S ? S.rungs.map(function (r) { return r.grade; }) : [];
    var wks = weeks();
    var sec = function (title, sub, body, attrs) { return h("section", Object.assign({ className: "hm-sec" }, attrs), h("h3", null, title), sub ? h("p", { className: "hm-sub" }, sub) : null, body); };
    var copy = function () {
      var u = link(c), done = function () { setCopied(u); };
      try { navigator.clipboard.writeText(u).then(done, done); } catch (e) { done(); }
    };
    return h("div", { id: "maSetup", ref: ref, role: "dialog", "aria-modal": "true", "aria-label": "My class", className: "hm-panel" },
      h("div", { className: "hm-ph" }, Ic("user", 22), h("b", null, "My class"),
        h("button", { type: "button", onClick: props.onClose, "aria-label": "Close", "data-close": 1, className: "hm-x" }, Ic("x"))),
      h("div", { className: "hm-pb" },
        h("p", { className: "hm-sub" }, "Set this once. It is saved on this device, and each change is saved as you make it."),
        sec("Grade", null, h("div", { className: "hm-grades", role: "group", "aria-label": "Grade" }, GRADE_IDS.map(function (id) {
          var g = gradeOf(id);
          return h("button", { key: id, type: "button", "data-set-grade": id, "aria-pressed": c.grade === id, "aria-label": g.name, title: g.name, onClick: function () { upd(function (n) { n.grade = id; }); },
            style: { background: g.color, color: g.tone } }, short(id));
        }))),
        sec("Grade level pathway: pacing", "Standard has every lesson; Priority and Essential are shorter paths for students who need more time. All three finish each domain together.",
          h(Seg, { label: "Grade level pacing", value: c.pace, items: PACES.map(function (p) { return [p, p, PACE_HELP[p]]; }), onChange: function (v) { upd(function (n) { n.pace = v; }); },
            attr: function (v) { return { "data-gl-pace": v }; } })),
        sec("Intervention pathway", "For an intervention group: the strand, the rung (level) you start on, the pacing and the week you start. Leave the strand empty if you have no intervention group.",
          h(React.Fragment, null, h("div", { className: "hm-iv" },
            h("label", null, h("span", null, "Strand"), h("select", { "data-iv": "strand", value: c.iv.strand, onChange: function (e) { var v = e.target.value; upd(function (n) {
              n.iv.strand = v; var s2 = strands.find(function (s) { return s.id === v; }); var rs = s2 ? s2.rungs.map(function (r) { return r.grade; }) : [];
              if (rs.indexOf(n.iv.rung) < 0) n.iv.rung = rs.indexOf(n.grade) >= 0 ? n.grade : (rs[0] || ""); if (v && !n.iv.start) n.iv.start = curWeek(); }); } },
              h("option", { value: "" }, "No intervention group"), strands.map(function (s) { return h("option", { key: s.id, value: s.id }, s.name); }))),
            c.iv.strand ? h(React.Fragment, null,
              h("label", null, h("span", null, "Rung"), h("select", { "data-iv": "rung", value: c.iv.rung, onChange: function (e) { var v = e.target.value; upd(function (n) { n.iv.rung = v; }); } },
                rungs.map(function (r) { return h("option", { key: r, value: r }, gradeOf(r).name); }))),
              h("label", null, h("span", null, "Started in"), h("select", { "data-iv": "start", value: c.iv.start, onChange: function (e) { var v = e.target.value; upd(function (n) { n.iv.start = v; }); } },
                wks.map(function (w) { return h("option", { key: w, value: w }, w + (w === curWeek() ? " (this week)" : "")); })))) : null),
          c.iv.strand ? h(Seg, { label: "Intervention pacing", value: c.iv.pace, items: PACES.map(function (p) { return [p, p, PACE_HELP[p]]; }), onChange: function (v) { upd(function (n) { n.iv.pace = v; }); },
            attr: function (v) { return { "data-iv-pace": v }; } }) : null)),
        sec("Assessments included", "Today and This week show only the ones switched on.",
          h("div", { className: "hm-checks" }, ASSESS.map(function (a) {
            var on = !!c.assess[a[0]];
            return h("button", { key: a[0], type: "button", role: "switch", "aria-checked": on, "data-assess": a[0], onClick: function () { upd(function (n) { n.assess[a[0]] = !on; }); } },
              h("i", { "aria-hidden": "true" }, on ? "✓" : ""), h("span", null, h("b", null, a[1]), h("small", null, a[2])));
          }))),
        sec("Another device", "The link holds this setup only (grade, pacing, assessments). Open it on another device to use the same setup there.",
          h("div", null,
            h("button", { type: "button", "data-act": "copysetup", disabled: !c.grade, onClick: copy, className: "hm-btn" }, copied ? "Copied" : "Copy my setup link"),
            copied ? h("input", { readOnly: true, value: copied, "aria-label": "Setup link", className: "hm-link", onFocus: function (e) { e.target.select(); } }) : null,
            !c.grade ? h("p", { className: "hm-sub" }, "Choose a grade first.") : null), { style: { borderBottom: 0 } })),
      h("div", { className: "hm-pf" }, h("button", { type: "button", "data-act": "setupdone", disabled: !c.grade, onClick: props.onClose, className: "hm-btn pri" }, c.grade ? "Done" : "Choose a grade first")));
  }
  var host = null, root = null;
  function openSetup() {
    if (!host) { host = document.createElement("div"); host.id = "maSetupHost"; document.body.appendChild(host); root = ReactDOM.createRoot(host); }
    var back = document.activeElement;
    root.render(h(React.Fragment, null, h("div", { className: "hm-scrim", onClick: function () { close(); } }), h(SetupPanel, { onClose: function () { close(); } })));
    function close() { root.render(null); try { if (back && back.focus) back.focus(); } catch (e) { } }
  }

  // ---------- the pacing chip on a lesson list (the pacing tabs are gone: the class's pacing, one tap to change)
  function PaceChip(props) {
    return h("div", { className: "hm-pacechip", "data-pace": props.pace },
      h("span", null, "pacing: ", h("b", null, props.pace), props.count != null ? h("span", { "data-pace-count": props.pace }, " · " + props.count + (props.count === 1 ? " lesson" : " lessons")) : null),
      h("button", { type: "button", "data-pace-change": 1, onClick: openSetup, title: "Change the pacing for my class" }, "change"));
  }

  // ---------- the home page: the class card (no setup yet: a short setup card)
  function ClassCard() {
    var c = useClass();
    var pd = React.useState(pending), p = pd[0], setP = pd[1];
    React.useEffect(function () { var f = function () { setP(pending); }; window.addEventListener("awsaj-setup-link", f); return function () { window.removeEventListener("awsaj-setup-link", f); }; }, []);
    var banner = p ? h("div", { className: "hm-banner", "data-setup-link": p.done ? "used" : "ask" }, Ic("info", 20),
      p.done ? h("span", null, h("b", null, "Setup restored from your link: "), gradeOf(p.c.grade).name + " · " + p.c.pace + " pacing.")
        : h("span", null, h("b", null, "This link has a different class setup: "), gradeOf(p.c.grade).name + " · " + p.c.pace + " pacing. Use it on this device?"),
      p.done ? h("button", { type: "button", className: "hm-btn", onClick: function () { pending = null; setP(null); } }, "OK")
        : h(React.Fragment, null, h("button", { type: "button", className: "hm-btn pri", "data-act": "uselink", onClick: function () { save(p.c); pending = null; setP(null); } }, "Use it"),
          h("button", { type: "button", className: "hm-btn", "data-act": "keepmine", onClick: function () { pending = null; setP(null); } }, "Keep mine"))) : null;
    if (!c) return h("section", { id: "maClass", className: "hm-wrap", "data-class": "none" }, banner,
      h("div", { className: "hm-setupcard" },
        h("div", null, h("h2", { className: "serif" }, "Set up my class"),
          h("p", null, "Choose your grade, your pacing and the assessments you give, once. Then the home page opens on today's lesson.")),
        h("button", { type: "button", className: "hm-btn pri", "data-act": "setup", onClick: openSetup }, Ic("gear", 20), "Set up my class")));
    return h("section", { id: "maClass", className: "hm-wrap", "data-class": c.grade }, banner,
      h("div", { className: "hm-classline" }, h("span", null, "My class: ", h("b", null, gradeOf(c.grade).name), " · " + c.pace + " pacing" + (c.iv.strand ? " · Intervention: " + gradeOf(c.iv.rung).name + " rung" : "")),
        h("button", { type: "button", className: "hm-link-btn", "data-act": "setup", onClick: openSetup }, "change")));
  }

  window.AwsajHome = { load: load, save: save, clean: clean, toHash: toHash, fromHash: fromHash, link: link, openSetup: openSetup, useClass: useClass, PaceChip: PaceChip, ClassCard: ClassCard, PACES: PACES, ASSESS: ASSESS };
})();
