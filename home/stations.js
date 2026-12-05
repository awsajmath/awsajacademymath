/* Stations (Tim, 4-5 Dec; SPED_ELL_DECISIONS "Station rotation" and "Stations timing"; mockup A picked):
   a lesson's three stations side by side, with the rotation table and a working round timer under them.
   1 Lesson (teacher): today's new learning, the lesson's own wording. New learning only here.
   2 Small group instruction (instructional assistant): the lesson taught just before it on the class's pacing, with that
     lesson's SAY lines.
   3 Independent practice (on their own): the same 3 steps every day, get it, answer, check. Default work: the warm-up on
     the front and a full page of fluency on the back (the grade's fluency ladder at the lesson's level); the lesson
     sheet, the homework or IXL are teacher options.
   About 45 minutes: 3 groups x 15 (15 / 18 / 20), or 2 groups x about 22. Opened from Today and Parts (AwsajHome) and
   by the link index.html#stations=<lesson folder>. Settings are kept on this device (localStorage "awsaj_stations"). */
(function () {
  "use strict";
  var KEY = "awsaj_stations";
  function h() { return React.createElement.apply(React, arguments); }
  function get(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, v); } catch (e) { } }
  function opts() { var o = {}; try { o = JSON.parse(get(KEY, "{}")) || {}; } catch (e) { } return { groups: o.groups === 2 ? 2 : 3, min: [15, 18, 20, 22].indexOf(o.min) >= 0 ? o.min : 15, work: ["warmup", "sheet", "homework", "ixl"].indexOf(o.work) >= 0 ? o.work : "warmup" }; }
  function Ic(n, s) { return typeof MaIc === "function" ? h(MaIc, { n: n, s: s || 18 }) : null; }
  var COL = { L: "#1A1614", S: "#0F7C7A", I: "#6B4FBB" };
  var NAME = { L: "Lesson", S: "Small group instruction", I: "Independent practice" };
  var ROT = { 3: [["L", "S", "I"], ["I", "L", "S"], ["S", "I", "L"]], 2: [["L", "I"], ["I", "L"]] };

  // ---------- data: a lesson's page (window.LESSON), its papers, the lesson before it, the fluency ladder
  var CACHE = {};
  function once(k, f) { if (!(k in CACHE)) CACHE[k] = f(); return CACHE[k]; }
  function lessonData(path) {
    return once("L" + path, function () {
      return fetch(path + "index.html").then(function (r) { return r.ok ? r.text() : ""; }).then(function (t) {
        var m = /window\.LESSON\s*=\s*(\{[\s\S]*?\});\s*<\/script>/.exec(t); try { return m ? JSON.parse(m[1]) : null; } catch (e) { return null; } }).catch(function () { return null; });
    });
  }
  function papers(path) { var k = String(path).replace(/\/$/, "").split("/").pop(); return once("P" + k, function () { return fetch("lessons/papers/" + k + "/parts.json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); }); }
  function ladder(gid) { return once("F" + gid, function () { return fetch("lessons/papers/fluency/" + gid + ".json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); }); }
  var strip = function (s) { return String(s || "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim(); };
  // the SAY lines of a lesson: the quoted lines in its guide (lesson in one sentence, I Do, We Do) and slide guides, without repeats
  function sayLines(Ld, n) {
    var out = [];
    var G = (Ld && Ld.guide) || {}, src = [G.Title, G["I Do"], G["We Do"]].concat((Ld && Ld.guideSlides || []).slice(5));   // the lesson's own words first, then its slides after the warm-up and check
    src.forEach(function (g) { var t = String(g || ""); t.replace(/\u201c([^\u201d]{6,140})\u201d/g, function (_, q, at) {
      var before = strip(t.slice(Math.max(0, at - 80), at)).toLowerCase();       // not the words a guide says to avoid
      q = strip(q); if (out.indexOf(q) < 0 && !/___/.test(q) && !/(not|never|avoid|instead of|don.t|rather than)\b[^.]{0,40}$/.test(before)) out.push(q); return _; }); });
    return out.slice(0, n || 4);
  }
  function guideText(Ld, k) { return strip(((Ld && Ld.guide) || {})[k] || ""); }
  function ifStuck(Ld) { var t = guideText(Ld, "We Do"), m = /If stuck\s*(.{8,140}?)(?:\.|$)/i.exec(t); return m ? m[1].trim() + "." : "Point to the first step and say it together."; }
  // the lesson before this one on the class's pacing (the plan the lesson lists use), or the grade's Standard pacing
  function prevLesson(L) {
    var H = window.AwsajHome; if (!H || !L.grade || !window.AwsajAssess) return Promise.resolve(null);
    return window.AwsajAssess.load("").then(function (as) {
      var c = H.load(), cls = c && c.grade === L.grade ? c : { grade: L.grade, pace: "Standard", iv: {}, taught: {}, ivg: {} };
      var seq = H.gradeSeq(cls, as), i = seq.findIndex(function (e) { return e.path === L.path; });
      for (var k = i - 1; k >= 0; k--) if (seq[k].path && seq[k].path !== L.path) return seq[k];
      return null;
    });
  }

  // ---------- the fluency page (the back of the independent paper): the ladder level's facts with joined digit boxes,
  // and an answer card page; one A4 page each, sized to fill the station
  var BOX = { PK: 20, K: 20, G1: 15, G2: 15, G3: 12, G4: 12, G5: 12 };
  function fluencyPage(gid, slug, title) {
    var w = window.open("", "_blank");
    ladder(gid).then(function (F) {
      if (!F || !w) { if (w) w.close(); return; }
      var lv = (F.lessons || {})[slug] || 1, L = (F.levels || []).find(function (x) { return x.level === lv; }) || (F.levels || [])[0];
      var items = (L.items || []).slice(0, 40), mm = BOX[gid] || 12;
      var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
      var box = function (n, a) { var s = ""; for (var i = 0; i < n; i++) s += '<span class="d"' + (i ? ' style="border-left:2px dashed #888"' : "") + ">" + (a ? esc(String(a).padStart(n, " ").charAt(i)) : "") + "</span>"; return '<span class="bx">' + s + "</span>"; };
      var grid = function (key) { return items.map(function (it) { return '<div class="it"><b>' + it.n + '</b><span class="p">' + esc(it.prompt) + "</span>" + box(it.boxes || String(it.answer || "").length || 2, key ? it.paper_answer || it.answer : "") + "</div>"; }).join(""); };
      var head = function (k) { return '<div class="hd"><span>Name: ____________________</span><b>Fluency' + (k ? ": answer card" : "") + "</b><span>" + esc(title) + " · Level " + lv + "</span></div>"; };
      w.document.write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Fluency · ' + esc(title) + '</title><style>' +
        '@page{size:A4;margin:10mm}body{margin:0;font-family:Lexend,Andika,system-ui,sans-serif;color:#111}.pg{page-break-after:always;padding:4mm}.pg:last-child{page-break-after:auto}' +
        '.hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:2mm;margin-bottom:3mm;font-size:12pt}.hd b{font-size:15pt}' +
        '.g{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm 8mm}.it{display:flex;align-items:center;gap:3mm;font-size:15pt;min-height:' + (mm + 0.5) + 'mm}.it b{font-size:10pt;color:#555;width:7mm}.p{flex:1}' +
        '.bx{display:inline-flex;border:2.5px solid #111;border-radius:3px}.d{width:' + mm + 'mm;height:' + mm + 'mm;display:inline-grid;place-items:center;font-size:14pt;font-weight:700}' +
        '.key .d{color:#c00}.ft{margin-top:3mm;font-size:10pt;color:#444}.tools{padding:8px;font:14px system-ui}@media print{.tools{display:none}}</style></head><body>' +
        '<div class="tools"><button onclick="print()">Print or save as PDF</button> Print double-sided: the warm-up on the front, this page on the back. The answer card is page 2.</div>' +
        '<div class="pg">' + head(false) + '<div class="g">' + grid(false) + '</div><div class="ft">Get it. Answer. Check with the answer card.</div></div>' +
        '<div class="pg key">' + head(true) + '<div class="g">' + grid(true) + "</div></div></body></html>");
      w.document.close();
    });
  }

  // ---------- the view
  function useAll(L) {
    var s = React.useState(null), st = s[0], set = s[1];
    React.useEffect(function () {
      var on = true;
      Promise.all([lessonData(L.path), papers(L.path), prevLesson(L)]).then(function (r) {
        var P = r[2]; return (P ? Promise.all([lessonData(P.path), papers(P.path)]) : Promise.resolve([null, null])).then(function (q) { if (on) set({ Ld: r[0], pj: r[1], P: P, Pd: q[0] }); });
      });
      return function () { on = false; };
    }, [L.path]);
    return st;
  }
  function paper(pj, key, level) { var pt = ((pj && pj.parts) || []).find(function (x) { return x.key === key; }); return pt && pt.levels ? pt.levels[level || "core"] || "" : ""; }
  var plink = function (src, key) { return "lessons/paper/?src=" + encodeURIComponent(src) + (key ? "&view=key" : "") + "&print=sheet.html"; };
  function Btn(p) {
    if (!p.href && !p.onClick) return h("span", { className: "sx-btn off", "data-sx-mat": p.k }, p.label + " · coming");
    return p.href ? h("a", { className: "sx-btn" + (p.pri ? " pri" : ""), href: p.href, target: "_blank", rel: "noreferrer", "data-sx-mat": p.k }, p.label)
      : h("button", { type: "button", className: "sx-btn" + (p.pri ? " pri" : ""), onClick: p.onClick, "data-sx-mat": p.k }, p.label);
  }
  function Say(p) { return h("div", { className: "sx-say" }, p.lines.length ? p.lines.map(function (x, i) { return h("p", { key: i }, "“" + x + "”"); }) : h("p", null, "The slide guide has this lesson's words.")); }
  function Rt(p) { return h("ol", { className: "sx-rt" }, p.steps.map(function (x, i) { return h("li", { key: i }, h("b", null, x[0]), h("span", null, x[1])); })); }
  function fmt(s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); }

  function Stations(props) {
    var L = props.L, d = useAll(L), o0 = React.useState(opts), o = o0[0], setO = o0[1];
    var set = function (k, v) { var n = Object.assign({}, o); n[k] = v; if (k === "groups" && v === 3 && n.min === 22) n.min = 15; if (k === "groups" && v === 2 && n.min === 15) n.min = 22; setO(n); put(KEY, JSON.stringify(n)); reset(); };
    // the timer: Start counts down the round; at 0 "Time is up", and the rotation moves to the next round
    var t0 = React.useState({ round: 0, left: o.min * 60, run: false, up: false }), T = t0[0], setT = t0[1];
    var tick = React.useRef(null), endAt = React.useRef(0);
    var reset = function () { clearInterval(tick.current); setT({ round: 0, left: opts().min * 60, run: false, up: false }); };
    var start = function () {
      clearInterval(tick.current);
      var left = T.up ? o.min * 60 : T.left; endAt.current = Date.now() + left * 1000;
      setT(function (x) { return Object.assign({}, x, { run: true, up: false, left: left }); });
      tick.current = setInterval(function () {
        var l = (endAt.current - Date.now()) / 1000;
        if (l <= 0) { clearInterval(tick.current); setT(function (x) { var last = x.round >= o.groups - 1; return { round: last ? x.round : x.round + 1, left: o.min * 60, run: false, up: true, done: last }; }); }
        else setT(function (x) { return Object.assign({}, x, { left: l }); });
      }, 250);
    };
    var pause = function () { clearInterval(tick.current); setT(function (x) { return Object.assign({}, x, { run: false }); }); };
    React.useEffect(function () { return function () { clearInterval(tick.current); }; }, []);
    React.useEffect(function () { var k = function (e) { if (e.key === "Escape") props.onClose(); }; document.addEventListener("keydown", k); return function () { document.removeEventListener("keydown", k); }; }, []);
    var Ld = d && d.Ld, P = d && d.P, Pd = d && d.Pd, pj = d && d.pj, gid = L.grade || (Ld && Ld.grade) || "";
    var slug = String(L.path).replace(/\/$/, "").split("/").pop();
    // the stations' materials, scripts and routines, from the lessons' own data
    var lessonSay = Ld ? [Ld.studentIntro].concat(sayLines(Ld, 3)).filter(Boolean).slice(0, 4) : [];
    var words = Ld && Ld.keyWords && Ld.keyWords.length ? Ld.keyWords.map(function (k) { return k.w; }).join(", ") : "";
    var lessonRt = [["Start", "Warm-up on the board, about 4 minutes"], ["Learn", "I Do with the model" + (words ? "; words: " + words : "")], ["Together", "We Do: partners take turns, say the stem"], ["Alone", "You Do: check each first ★ problem"], ["Check", "Exit ticket"], ["Done", "Collect the exit tickets: they sort tomorrow's groups"]];
    var smallSay = Pd ? sayLines(Pd, 4) : [];
    var smallRt = [["Start", "Sit at the table. Whiteboards and pens out."], ["Model", "Do one problem with the slides. Read the SAY lines."], ["Together", "3 problems: each child says the stem, then writes."], ["Alone", "2 problems each, on whiteboards."], ["Stuck", Pd ? ifStuck(Pd) : "Point to the first step and say it together."], ["Done", "Tick the group page: got it / not yet."]];
    var wu = paper(pj, "warmup"), hw = paper(pj, "homework");
    var ixl = typeof ixlForLesson === "function" && gid ? ixlForLesson(gid, L.title).slice(0, 2) : [];
    var WORK = {
      warmup: { label: "Warm-up and fluency", sub: "Front: the warm-up. Back: a full page of fluency.", mats: [{ k: "front", label: "Warm-up (front)", href: wu ? plink(wu) : "", pri: true }, { k: "back", label: "Fluency (back)", onClick: function () { fluencyPage(gid, slug, L.title); } }, { k: "key", label: "Answer card", href: wu ? plink(wu, true) : "" }] },
      sheet: { label: "Lesson sheet", sub: "This lesson's You Do page, after the lesson station.", mats: [{ k: "sheet", label: "Sheet", href: L.path + "#sheet", pri: true }, { k: "print", label: "Print", href: L.path + "#print" }] },
      homework: { label: "Homework", sub: "The homework paper, done in class.", mats: [{ k: "hw", label: "Homework", href: hw ? plink(hw) : "", pri: true }, { k: "hwkey", label: "Answer card", href: hw ? plink(hw, true) : "" }] },
      ixl: { label: "IXL", sub: "On a device. IXL checks each answer.", mats: ixl.map(function (x, i) { return { k: "ixl" + i, label: String(x.n).replace(/^Search IXL: /, "IXL: "), href: x.u, pri: !i }; }) }
    };
    var W = WORK[o.work];
    var flow = [["📄", "1. Get it", o.work === "ixl" ? "Open IXL" : "Get your paper"], ["✏️", "2. Answer", "Try every question"], ["✅", "3. Check", o.work === "ixl" ? "IXL shows right or wrong" : "Use the answer card"]];
    var card = function (k, who, title, sub, body) { return h("section", { className: "sx-card", style: { "--c": COL[k] }, "data-station": k },
      h("div", { className: "sx-who" }, ({ L: "1", S: "2", I: "3" })[k] + " · " + NAME[k] + " · " + who), h("h3", null, title, sub ? h("small", null, sub) : null), h("span", { className: "sx-timer" }, "⏱ " + o.min + " min"), body); };
    var rot = ROT[o.groups];
    return h("div", { id: "maStations", role: "dialog", "aria-modal": "true", "aria-label": "Stations: " + L.title, className: "sx" },
      h("div", { className: "sx-top" },
        h("div", { className: "sx-title" }, h("b", null, "Stations"), h("span", null, (gid ? gid.replace(/^G/, "Grade ").replace(/^PK$/, "PK4").replace(/^K$/, "Kindergarten") + " · " : "") + L.title)),
        h("div", { className: "sx-opts" }, h("span", { className: "sx-lab" }, "Groups"),
          h("span", { className: "sx-seg", role: "group", "aria-label": "Groups" }, [2, 3].map(function (n) { return h("button", { key: n, type: "button", "aria-pressed": o.groups === n, "data-sx-groups": n, onClick: function () { set("groups", n); } }, n); })),
          h("span", { className: "sx-lab" }, "Minutes per station"),
          h("span", { className: "sx-seg", role: "group", "aria-label": "Minutes per station" }, (o.groups === 2 ? [15, 18, 20, 22] : [15, 18, 20]).map(function (n) { return h("button", { key: n, type: "button", "aria-pressed": o.min === n, "data-sx-min": n, onClick: function () { set("min", n); } }, n); })),
          h("button", { type: "button", "aria-label": "Close", "data-close": 1, className: "hm-x", onClick: props.onClose }, Ic("x", 20)))),
      !d ? h("p", { className: "sx-note", style: { padding: "0 24px" } }, "Loading the stations…") : h("div", { className: "sx-body" },
        h("div", { className: "sx-cols" },
          card("L", "Teacher", L.title, "New learning: only at this table",
            h(React.Fragment, null, h("div", { className: "sx-mats" }, h(Btn, { k: "slides", label: "Slides", href: L.path + "#slides", pri: true }), h(Btn, { k: "sheet", label: "Sheet", href: L.path + "#sheet" }), h(Btn, { k: "print", label: "Print", href: L.path + "#print" })),
              h("p", { className: "sx-k" }, "Script"), h(Say, { lines: lessonSay }), h("p", { className: "sx-k" }, "Routine"), h(Rt, { steps: lessonRt }))),
          card("S", "Instructional assistant", P ? P.title : "Small group instruction", P ? "Taught before today. Practice only, nothing new." : "The first lesson: no lesson before it. Practice today's warm-up.",
            h(React.Fragment, null, h("div", { className: "sx-mats" }, h(Btn, { k: "group", label: "Group page", href: P ? P.path + "group.html" : "", pri: true }), h(Btn, { k: "pslides", label: "Slides", href: P ? P.path + "#slides" : "" }), h(Btn, { k: "pprint", label: "Print", href: P ? P.path + "#print" : "" })),
              h("p", { className: "sx-k" }, "Script (the guide's SAY lines)"), h(Say, { lines: smallSay }), h("p", { className: "sx-k" }, "Routine"), h(Rt, { steps: smallRt }))),
          card("I", "On their own", W.label, W.sub,
            h(React.Fragment, null,
              h("div", { className: "sx-seg sx-work", role: "group", "aria-label": "Independent work" }, [["warmup", "Warm-up + fluency"], ["sheet", "Sheet"], ["homework", "Homework"], ["ixl", "IXL"]].map(function (x) { return h("button", { key: x[0], type: "button", "aria-pressed": o.work === x[0], "data-sx-work": x[0], onClick: function () { set("work", x[0]); } }, x[1]); })),
              h("div", { className: "sx-mats" }, W.mats.length ? W.mats.map(function (m) { return h(Btn, Object.assign({ key: m.k }, m)); }) : h(Btn, { k: "none", label: "IXL" })),
              h("p", { className: "sx-k" }, "Script (to start the station)"), h(Say, { lines: ["Get it. Answer. Check.", o.work === "ixl" ? "Open IXL and answer every question." : "Check each answer with the answer card.", "Stuck? Put a dot on it and go on."] }),
              h("p", { className: "sx-k" }, "Routine: the same 3 steps every day"),
              h("div", { className: "sx-flow", "data-sx-flow": 1 }, flow.map(function (x, i) { return h("div", { key: i }, h("b", { "aria-hidden": "true" }, x[0]), h("strong", null, x[1]), h("span", null, x[2])); }))))),
        h("div", { className: "sx-under" },
          h("table", { className: "sx-rot", "data-sx-round": T.round }, h("thead", null, h("tr", null, h("th", null), rot[0].map(function (_, r) { return h("th", { key: r, className: r === T.round ? "now" : "" }, "Round " + (r + 1) + " · " + o.min + " min"); }))),
            h("tbody", null, rot.map(function (row, g) { return h("tr", { key: g }, h("td", { className: "g" }, h("b", null, "Group " + (g + 1))), row.map(function (k, r) { return h("td", { key: r, className: r === T.round ? "now" : r < T.round ? "past" : "", style: { background: COL[k] } }, NAME[k]); })); }))),
          h("div", { className: "sx-clock" + (T.up ? " up" : ""), "aria-live": "polite", "data-sx-clock": T.up ? "up" : T.run ? "run" : "stop" },
            h("span", { className: "sx-time" }, T.up ? (T.done ? "Rotation done" : "Time is up: rotate") : fmt(T.left)),
            h("span", { className: "sx-round" }, "Round " + (T.round + 1) + " of " + o.groups + " · " + (o.groups * o.min) + " minutes in all"),
            h("span", { className: "sx-cbtns" },
              T.run ? h("button", { type: "button", className: "hm-btn", "data-sx-act": "pause", onClick: pause }, "Pause") : h("button", { type: "button", className: "hm-btn pri", "data-sx-act": "start", disabled: !!T.done, onClick: start }, T.up ? "Start round " + (T.round + 1) : "Start"),
              h("button", { type: "button", className: "hm-btn", "data-sx-act": "reset", onClick: reset }, "Reset"))),
          h("p", { className: "sx-note" }, h("b", null, "First day of a unit: "), "a 5-minute whole-class launch first, or the instructional assistant does a hands-on preview instead of practice."),
          o.groups === 2 ? h("p", { className: "sx-note" }, h("b", null, "2 groups: "), "no small group station; the instructional assistant helps at independent practice.") : null)));
  }
  var host = null, root = null;
  function openStations(L) {
    if (!L || !L.path) return;
    if (!host) { host = document.createElement("div"); host.id = "maStationsHost"; document.body.appendChild(host); root = ReactDOM.createRoot(host); }
    var back = document.activeElement; document.documentElement.classList.add("sx-open");
    var close = function () { root.render(null); document.documentElement.classList.remove("sx-open"); try { history.replaceState(null, "", location.href.split("#")[0]); } catch (e) { } try { if (back && back.focus) back.focus(); } catch (e) { } };
    root.render(h(Stations, { key: L.path + Date.now(), L: L, onClose: close }));
  }
  // index.html#stations=lessons/<folder>/ opens a lesson's stations
  function fromHash() {
    var m = /^#stations=(lessons\/[a-z0-9-]+\/?)$/.exec(location.hash || ""); if (!m) return;
    var path = m[1].replace(/\/?$/, "/");
    var tries = 0, t = setInterval(function () {
      if (!(window.ReactDOM && document.getElementById("maTop") && window.AwsajAssess)) { if (++tries > 100) clearInterval(t); return; }
      clearInterval(t);
      fetch("lessons/index.json").then(function (r) { return r.ok ? r.json() : { lessons: [] }; }).catch(function () { return { lessons: [] }; }).then(function (ix) {
        var e = (ix.lessons || []).find(function (x) { return x.path === path; }) || {};
        openStations({ path: path, title: e.title || path, grade: e.grade || "", sheet: e.sheet, extra: e.extra });
      });
    }, 100);
  }
  fromHash(); window.addEventListener("hashchange", fromHash);
  window.AwsajStations = { open: openStations, fluencyPage: fluencyPage, prevLesson: prevLesson, sayLines: sayLines };
})();
