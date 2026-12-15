/* per-lesson data from one file per lesson: the source and notes are in lessons/player/databundles.js */
/* databundles:start */
(function () {
  'use strict';
  if (typeof window === 'undefined' || window.__awsajBundles || !window.fetch) return;
  window.__awsajBundles = true;
  var real = window.fetch, pending = {}, data = {};
  var G = '((?:pk|k|g[1-5])-[^/]+)';
  var RULES = [   // [path pattern, the key in the lesson's file]
    [new RegExp('/lessons/papers/' + G + '/([a-z0-9-]+)\\.json$'), function (m) { return 'papers/' + m[2]; }],
    [new RegExp('/lessons/guide3/' + G + '\\.json$'), function () { return 'guide3'; }],
    [new RegExp('/lessons/player/res/' + G + '\\.json$'), function () { return 'res'; }],
    [new RegExp('/lessons/player/paper_matches/' + G + '\\.json$'), function () { return 'paper_matches'; }]
  ];
  // tiny-inflate 1.0.3 (MIT, (c) 2015-present Devon Govett, https://github.com/foliojs/tiny-inflate), comments taken out
  var TINF_OK = 0;
  var TINF_DATA_ERROR = -3;
  function Tree() {
    this.table = new Uint16Array(16);   
    this.trans = new Uint16Array(288);  
  }
  function Data(source, dest) {
    this.source = source;
    this.sourceIndex = 0;
    this.tag = 0;
    this.bitcount = 0;
    this.dest = dest;
    this.destLen = 0;
    this.ltree = new Tree();  
    this.dtree = new Tree();  
  }
  var sltree = new Tree();
  var sdtree = new Tree();
  var length_bits = new Uint8Array(30);
  var length_base = new Uint16Array(30);
  var dist_bits = new Uint8Array(30);
  var dist_base = new Uint16Array(30);
  var clcidx = new Uint8Array([
    16, 17, 18, 0, 8, 7, 9, 6,
    10, 5, 11, 4, 12, 3, 13, 2,
    14, 1, 15
  ]);
  var code_tree = new Tree();
  var lengths = new Uint8Array(288 + 32);
  function tinf_build_bits_base(bits, base, delta, first) {
    var i, sum;
    for (i = 0; i < delta; ++i) bits[i] = 0;
    for (i = 0; i < 30 - delta; ++i) bits[i + delta] = i / delta | 0;
    for (sum = first, i = 0; i < 30; ++i) {
      base[i] = sum;
      sum += 1 << bits[i];
    }
  }
  function tinf_build_fixed_trees(lt, dt) {
    var i;
    for (i = 0; i < 7; ++i) lt.table[i] = 0;
    lt.table[7] = 24;
    lt.table[8] = 152;
    lt.table[9] = 112;
    for (i = 0; i < 24; ++i) lt.trans[i] = 256 + i;
    for (i = 0; i < 144; ++i) lt.trans[24 + i] = i;
    for (i = 0; i < 8; ++i) lt.trans[24 + 144 + i] = 280 + i;
    for (i = 0; i < 112; ++i) lt.trans[24 + 144 + 8 + i] = 144 + i;
    for (i = 0; i < 5; ++i) dt.table[i] = 0;
    dt.table[5] = 32;
    for (i = 0; i < 32; ++i) dt.trans[i] = i;
  }
  var offs = new Uint16Array(16);
  function tinf_build_tree(t, lengths, off, num) {
    var i, sum;
    for (i = 0; i < 16; ++i) t.table[i] = 0;
    for (i = 0; i < num; ++i) t.table[lengths[off + i]]++;
    t.table[0] = 0;
    for (sum = 0, i = 0; i < 16; ++i) {
      offs[i] = sum;
      sum += t.table[i];
    }
    for (i = 0; i < num; ++i) {
      if (lengths[off + i]) t.trans[offs[lengths[off + i]]++] = i;
    }
  }
  function tinf_getbit(d) {
    if (!d.bitcount--) {
      d.tag = d.source[d.sourceIndex++];
      d.bitcount = 7;
    }
    var bit = d.tag & 1;
    d.tag >>>= 1;
    return bit;
  }
  function tinf_read_bits(d, num, base) {
    if (!num)
      return base;
    while (d.bitcount < 24) {
      d.tag |= d.source[d.sourceIndex++] << d.bitcount;
      d.bitcount += 8;
    }
    var val = d.tag & (0xffff >>> (16 - num));
    d.tag >>>= num;
    d.bitcount -= num;
    return val + base;
  }
  function tinf_decode_symbol(d, t) {
    while (d.bitcount < 24) {
      d.tag |= d.source[d.sourceIndex++] << d.bitcount;
      d.bitcount += 8;
    }
    var sum = 0, cur = 0, len = 0;
    var tag = d.tag;
    do {
      cur = 2 * cur + (tag & 1);
      tag >>>= 1;
      ++len;
      sum += t.table[len];
      cur -= t.table[len];
    } while (cur >= 0);
    d.tag = tag;
    d.bitcount -= len;
    return t.trans[sum + cur];
  }
  function tinf_decode_trees(d, lt, dt) {
    var hlit, hdist, hclen;
    var i, num, length;
    hlit = tinf_read_bits(d, 5, 257);
    hdist = tinf_read_bits(d, 5, 1);
    hclen = tinf_read_bits(d, 4, 4);
    for (i = 0; i < 19; ++i) lengths[i] = 0;
    for (i = 0; i < hclen; ++i) {
      var clen = tinf_read_bits(d, 3, 0);
      lengths[clcidx[i]] = clen;
    }
    tinf_build_tree(code_tree, lengths, 0, 19);
    for (num = 0; num < hlit + hdist;) {
      var sym = tinf_decode_symbol(d, code_tree);
      switch (sym) {
        case 16:
          var prev = lengths[num - 1];
          for (length = tinf_read_bits(d, 2, 3); length; --length) {
            lengths[num++] = prev;
          }
          break;
        case 17:
          for (length = tinf_read_bits(d, 3, 3); length; --length) {
            lengths[num++] = 0;
          }
          break;
        case 18:
          for (length = tinf_read_bits(d, 7, 11); length; --length) {
            lengths[num++] = 0;
          }
          break;
        default:
          lengths[num++] = sym;
          break;
      }
    }
    tinf_build_tree(lt, lengths, 0, hlit);
    tinf_build_tree(dt, lengths, hlit, hdist);
  }
  function tinf_inflate_block_data(d, lt, dt) {
    while (1) {
      var sym = tinf_decode_symbol(d, lt);
      if (sym === 256) {
        return TINF_OK;
      }
      if (sym < 256) {
        d.dest[d.destLen++] = sym;
      } else {
        var length, dist, offs;
        var i;
        sym -= 257;
        length = tinf_read_bits(d, length_bits[sym], length_base[sym]);
        dist = tinf_decode_symbol(d, dt);
        offs = d.destLen - tinf_read_bits(d, dist_bits[dist], dist_base[dist]);
        for (i = offs; i < offs + length; ++i) {
          d.dest[d.destLen++] = d.dest[i];
        }
      }
    }
  }
  function tinf_inflate_uncompressed_block(d) {
    var length, invlength;
    var i;
    while (d.bitcount > 8) {
      d.sourceIndex--;
      d.bitcount -= 8;
    }
    length = d.source[d.sourceIndex + 1];
    length = 256 * length + d.source[d.sourceIndex];
    invlength = d.source[d.sourceIndex + 3];
    invlength = 256 * invlength + d.source[d.sourceIndex + 2];
    if (length !== (~invlength & 0x0000ffff))
      return TINF_DATA_ERROR;
    d.sourceIndex += 4;
    for (i = length; i; --i)
      d.dest[d.destLen++] = d.source[d.sourceIndex++];
    d.bitcount = 0;
    return TINF_OK;
  }
  function tinf_uncompress(source, dest) {
    var d = new Data(source, dest);
    var bfinal, btype, res;
    do {
      bfinal = tinf_getbit(d);
      btype = tinf_read_bits(d, 2, 0);
      switch (btype) {
        case 0:
          res = tinf_inflate_uncompressed_block(d);
          break;
        case 1:
          res = tinf_inflate_block_data(d, sltree, sdtree);
          break;
        case 2:
          tinf_decode_trees(d, d.ltree, d.dtree);
          res = tinf_inflate_block_data(d, d.ltree, d.dtree);
          break;
        default:
          res = TINF_DATA_ERROR;
      }
      if (res !== TINF_OK)
        throw new Error('Data error');
    } while (!bfinal);
    if (d.destLen < d.dest.length) {
      if (typeof d.dest.slice === 'function')
        return d.dest.slice(0, d.destLen);
      else
        return d.dest.subarray(0, d.destLen);
    }
    return d.dest;
  }
  tinf_build_fixed_trees(sltree, sdtree);
  tinf_build_bits_base(length_bits, length_base, 4, 3);
  tinf_build_bits_base(dist_bits, dist_base, 2, 1);
  length_bits[28] = 0;
  length_base[28] = 258;
  // a lesson file is "AWZ1", the JSON's byte length (4 bytes, little-endian), then the JSON deflated (raw deflate)
  function decode(bytes) {
    if (bytes.length > 8 && bytes[0] === 65 && bytes[1] === 87 && bytes[2] === 90 && bytes[3] === 49) {
      var n = bytes[4] | (bytes[5] << 8) | (bytes[6] << 16) | (bytes[7] << 24) >>> 0, out = new Uint8Array(n);
      bytes = tinf_uncompress(bytes.subarray(8), out);
    }
    return JSON.parse(new TextDecoder('utf-8').decode(bytes));
  }
  function load(url) {
    if (data[url]) return Promise.resolve(data[url]);
    if (!pending[url]) pending[url] = real.call(window, url).then(function (r) { return r.ok ? r.arrayBuffer() : null; })
      .then(function (b) { return (data[url] = b ? decode(new Uint8Array(b)) : {}); })
      .catch(function () { delete pending[url]; return {}; });
    return pending[url];
  }
  function loadSync(url) {
    if (!data[url]) {
      var x = new XMLHttpRequest(); x.open('GET', url, false); x.overrideMimeType('text/plain; charset=x-user-defined'); x.send();
      if (x.status !== 200) return (data[url] = {});
      var s = x.responseText, b = new Uint8Array(s.length);
      for (var i = 0; i < s.length; i++) b[i] = s.charCodeAt(i) & 255;
      data[url] = decode(b);
    }
    return data[url];
  }
  function match(url) {
    var u = new URL(url, location.href);
    if (u.origin !== location.origin || u.search) return null;
    var p = decodeURIComponent(u.pathname);
    for (var i = 0; i < RULES.length; i++) {
      var m = RULES[i][0].exec(p);
      if (m) return { bundle: new URL(p.slice(0, m.index) + '/lessons/bundles/' + m[1] + '.z', u.href).href, key: RULES[i][1](m) };
    }
    return null;
  }
  // the same answer for code that must read synchronously (the paper player's print view): the lesson's JSON text,
  // or null when it is not in the lesson's file (then read the per-lesson path as before)
  window.awsajBundleText = function (url) {
    try {
      var t = match(url); if (!t) return null;
      var d = loadSync(t.bundle);
      return Object.prototype.hasOwnProperty.call(d, t.key) ? JSON.stringify(d[t.key]) : null;
    } catch (e) { return null; }
  };
  window.fetch = function (input, init) {
    try {
      var t = match(typeof input === 'string' ? input : (input && input.url) || String(input)), args = arguments, self = this;
      if (t) return load(t.bundle).then(function (d) {
        if (d && Object.prototype.hasOwnProperty.call(d, t.key))
          return new Response(JSON.stringify(d[t.key]), { status: 200, headers: { 'Content-Type': 'application/json' } });
        return real.apply(self, args);
      });
    } catch (e) { }
    return real.apply(this, arguments);
  };
})();
/* databundles:end */
/* offline:start: keep pages working when the school network drops the connection; see sw.js at the site root */
(function () {
  'use strict';
  try {
    if (typeof navigator === 'undefined' || !('serviceWorker' in navigator) || !window.isSecureContext) return;
    if (window.__awsajSW || /[?&]nosw\b/.test(location.search)) return;
    window.__awsajSW = true;
    var s = document.currentScript && document.currentScript.src;
    var m = s && s.match(/^(.*\/)(?:lessons\/player\/player|home\/home|lessons\/paper\/paper)\.js(?:[?#].*)?$/);
    if (!m) return;
    var go = function () { navigator.serviceWorker.register(m[1] + 'sw.js', { scope: m[1] }).catch(function () {}); };
    if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
  } catch (e) {}
})();
/* offline:end */
/* The home app's class setup, Today and This week (Tim, 4 Dec, "Simplify" 1, 4, 5 and 10; handoff/SPED_ELL_DECISIONS.md).
   Loaded by index.html before the app. It only defines things; they are used when the app renders, so the app's globals
   (React, PAC, GRADES, maGradePlan, customLesson, trkCurrentWeek, MaIc, MA_B, MA_PRI) are read at render time.
   My class: grade, pacing for each pathway and the assessments included, saved on this device (localStorage "awsaj_class").
   "Copy my setup link" puts the setup in the URL hash (#setup&grade=G3&pace=Standard...) so another device can restore it.
   No logins and no student data: the setup is only a grade, pacings, a strand and rung, a week and five switches.
   Sign up (Tim, 6 Dec): a teacher signs up with just a name and the grade or grades they teach (some teach several);
   the name greets them on Today, and each grade keeps its own setup (localStorage "awsaj_class_by_grade"), so a chip on
   Today switches class. The site opens on Today (Tim, 6 Dec, "today's lesson always"): a NEW visit (a new tab or window)
   starts on the home page's Today, not on the page last open; the lesson's Back ("awsajBack"), a reload in the same tab
   and a full-screen link (?st=) still go back to where the teacher was. */
(function () {
  "use strict";
  var KEY = "awsaj_class", PACE_KEY = "awsajAssess:pace";
  var PACES = ["Standard", "Priority", "Essential"];
  var PACE_HELP = { Standard: "every lesson", Priority: "a shorter path", Essential: "the shortest path" };
  var ASSESS = [["strand", "Strand assessments", "Before each unit, Form A or Form B"], ["unit", "Unit assessments", "Pre-assessment on the first day, post-assessment on the last day"],
    ["intervention", "Intervention assessments", "The Grade N Intervention pre- and post-assessments"], ["quiz", "Weekly quizzes", "One a week, for the pacing you teach"],
    ["ccss", "CCSS domain assessments", "At the end of each domain"]];
  var GRADE_IDS = ["PK", "K", "G1", "G2", "G3", "G4", "G5"];
  // groups in the class: the lesson Guide shows the support lines for these (simplify-player reads awsaj_class.groups)
  var GROUPS = [["ell", "ELL", "English language learners"], ["tier23", "Tier 2-3", "Students who need more support (Tier 2 and Tier 3)"]];

  function get(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { } }
  // ---------- open on Today (Tim, 6 Dec): a new visit drops the page that was last open; runs before the app reads it
  (function () {
    var back = false, seen = false;
    try { back = sessionStorage.getItem("awsajBack") === "1"; sessionStorage.removeItem("awsajBack"); seen = sessionStorage.getItem("awsajSeen") === "1"; sessionStorage.setItem("awsajSeen", "1"); } catch (e) { return; }
    if (back || seen || window.AwsajStRestored || /[?&]st=/.test(location.search)) return;   // a full-screen link (fullscreen-link.js has already taken ?st= off the URL)
    put("awsaj_route", null);
    put("awsaj_landing", "0");           // the old sign-in page (My Teaching) is being retired: Today is the landing page
  })();
  function paceOf(v) { v = String(v || ""); v = v.charAt(0).toUpperCase() + v.slice(1).toLowerCase(); return PACES.indexOf(v) >= 0 ? v : "Standard"; }
  function wk(v) { return /^W\d\d$/.test(String(v || "")) ? v : ""; }

  // ---------- the setup: read, clean, save
  function blank() {
    return { name: "", grades: [], grade: "", pace: paceOf(get(PACE_KEY, "Standard")), iv: { strand: "", rung: "", pace: "Standard", start: "" },
      assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true }, groups: [], taught: { grade: null, iv: null }, teach: "grade", ivg: {} };
  }
  // the intervention group of a grade level class (Tim, 4 Dec, "Intervention tracker look", B2): per strand, the start level
  // (from the pre-assessment), prerequisite lessons on or off, the level it is at now, and its days done in the current unit
  var TEACH = [["grade", "Grade level", "the whole class on grade level"], ["group", "Grade level with an intervention group", "a line on Today shows the group's plan"], ["iv", "Intervention only", "an intervention class"]];
  function cleanG(g) {
    if (!g || GRADE_IDS.indexOf(g.lv) < 0) return null;
    var o = { lv: g.lv, pre: !!g.pre, now: GRADE_IDS.indexOf(g.now) >= 0 ? g.now : "", unit: /^[A-Z0-9.]{3,20}$/.test(g.unit || "") ? g.unit : "", done: g.done == null || g.done === "" ? null : Math.max(0, parseInt(g.done, 10) || 0),
      skip: Array.isArray(g.skip) ? g.skip.filter(function (x) { return /^[a-z0-9-]{3,80}$/.test(x); }).slice(0, 20) : [] };
    return o;
  }
  // the last lesson this teacher taught on a pathway (Tim, 4 Dec, "When a class falls behind"): its week, its place in the
  // week's list (j of n) and its lesson folder; the next lesson in the class's pathway and pacing is Today
  function cleanT(t) {
    if (!t || !wk(t.wk)) return null;
    var j = parseInt(t.j, 10), n = parseInt(t.n, 10), path = /^lessons\/[a-z0-9-]+\/$/.test(t.path || "") ? t.path : "";
    return j >= 0 && n > j && n < 30 ? { wk: t.wk, j: j, n: n, path: path } : null;
  }
  function tStr(t) { return t ? [t.wk, t.j, t.n, t.path.replace(/^lessons\/|\/$/g, "")].join(".") : ""; }
  function tParse(v) { var a = String(v || "").split("."); return a.length >= 3 ? cleanT({ wk: a[0], j: a[1], n: a[2], path: a[3] ? "lessons/" + a[3] + "/" : "" }) : null; }
  function clean(x) {
    var c = blank(); x = x || {};
    if (GRADE_IDS.indexOf(x.grade) >= 0) c.grade = x.grade;
    c.name = String(x.name || "").replace(/[<>{}\\]/g, "").replace(/\s+/g, " ").trim().slice(0, 60);
    var gs = Array.isArray(x.grades) ? x.grades : [];
    c.grades = GRADE_IDS.filter(function (id) { return gs.indexOf(id) >= 0 || id === c.grade; });
    if (x.pace) c.pace = paceOf(x.pace);
    var iv = x.iv || {};
    c.iv.strand = /^[a-z-]{3,60}$/.test(iv.strand || "") ? iv.strand : "";
    c.iv.rung = GRADE_IDS.indexOf(iv.rung) >= 0 ? iv.rung : "";
    c.iv.pace = paceOf(iv.pace); c.iv.start = wk(iv.start);
    if (Array.isArray(x.groups)) c.groups = GROUPS.map(function (g) { return g[0]; }).filter(function (g) { return x.groups.indexOf(g) >= 0; });
    if (x.assess) ASSESS.forEach(function (a) { if (a[0] in x.assess) c.assess[a[0]] = !!x.assess[a[0]]; });
    if (x.taught) { c.taught.grade = cleanT(x.taught.grade); c.taught.iv = cleanT(x.taught.iv); }
    if (TEACH.some(function (t) { return t[0] === x.teach; })) c.teach = x.teach;
    if (x.ivg) Object.keys(x.ivg).forEach(function (k) { var g = /^[a-z-]{3,60}$/.test(k) ? cleanG(x.ivg[k]) : null; if (g) c.ivg[k] = g; });
    return c;
  }
  // ---------- several grades (Tim, 6 Dec): each grade keeps its own setup; the name and the list of grades are shared
  var BY = "awsaj_class_by_grade";
  function byGrade() { try { var v = JSON.parse(get(BY, "{}")); return v && typeof v === "object" ? v : {}; } catch (e) { return {}; } }
  function switchGrade(id, base) {
    var cur = base || load(); if (GRADE_IDS.indexOf(id) < 0) return cur;
    var all = byGrade();
    if (cur && cur.grade) all[cur.grade] = cur;
    var name = cur ? cur.name : "", grades = cur ? cur.grades.slice() : [];
    if (grades.indexOf(id) < 0) grades.push(id);
    var t = all[id] ? clean(all[id]) : clean(Object.assign({}, cur || {}, { grade: id, taught: null, ivg: {}, iv: {}, teach: "grade" }));
    t.grade = id; t.name = name; t.grades = grades;
    put(BY, JSON.stringify(all));
    return save(t);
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
    if (c.grades.length > 1) q.push("grades=" + c.grades.join(","));
    if (c.iv.strand) q.push("strand=" + c.iv.strand, "level=" + c.iv.rung, "ivpace=" + c.iv.pace, "start=" + c.iv.start);
    q.push("groups=" + c.groups.join(","));
    if (c.teach !== "grade") q.push("teach=" + c.teach);
    var gk = Object.keys(c.ivg); if (gk.length) q.push("ivg=" + gk.map(function (k) { return k + ":" + c.ivg[k].lv + ":" + (c.ivg[k].pre ? 1 : 0); }).join(","));
    if (c.taught.grade) q.push("tg=" + tStr(c.taught.grade));
    if (c.taught.iv) q.push("ti=" + tStr(c.taught.iv));
    q.push("assess=" + ASSESS.filter(function (a) { return c.assess[a[0]]; }).map(function (a) { return a[0]; }).join(","));
    return "#setup&" + q.join("&");
  }
  function fromHash(h) {
    if (!/^#setup(&|$)/.test(h || "")) return null;
    var p = {}; String(h).slice(7).split("&").forEach(function (kv) { var i = kv.indexOf("="); if (i > 0) p[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });
    if (GRADE_IDS.indexOf(p.grade) < 0) return null;
    var on = String(p.assess || "").split(",");
    var as = {}; ASSESS.forEach(function (a) { as[a[0]] = p.assess == null ? true : on.indexOf(a[0]) >= 0; });
    var groups = String(p.groups || "").split(",").filter(Boolean);
    var ivg = {}; String(p.ivg || "").split(",").forEach(function (x) { var a = x.split(":"); if (a.length >= 2) ivg[a[0]] = { lv: a[1], pre: a[2] === "1" }; });
    return clean({ grade: p.grade, grades: String(p.grades || "").split(","), pace: p.pace, groups: groups, teach: p.teach, ivg: ivg, taught: { grade: tParse(p.tg), iv: tParse(p.ti) }, iv: { strand: p.strand, rung: p.level || p.rung, pace: p.ivpace, start: p.start }, assess: as });
  }
  function link(c) { return location.href.split("#")[0] + toHash(c); }
  // a setup link opened on this device: used at once when there is no setup yet, otherwise the home page asks first
  var pending = null;
  function takeLink() {
    if (/^#setup$/.test(location.hash)) {                 // index.html#setup: open My class (the lesson Guide's "change" link)
      try { history.replaceState(null, "", location.href.split("#")[0]); } catch (e) { }
      var tries = 0, t = setInterval(function () { if (window.ReactDOM && document.getElementById("maTop") || ++tries > 100) { clearInterval(t); if (window.ReactDOM) openSetup(); } }, 100);
      return;
    }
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
    // a grade tapped: on or off the list; the first grade on the list is Today's; taking off Today's grade moves Today to the next one
    var toggleGrade = function (id) {
      var gs = c.grades.slice(), on = gs.indexOf(id) >= 0;
      if (on) { gs = gs.filter(function (x) { return x !== id; }); }
      else gs.push(id);
      if (!c.grade || (on && id === c.grade)) {
        var next = on ? gs[0] : id;
        if (!next) { var n0 = clean(Object.assign({}, c, { grade: "", grades: [] })); setC(n0); put(KEY, null); window.dispatchEvent(new Event("awsaj-class")); return; }
        var base = c.grade ? Object.assign({}, c, { grades: gs }) : clean(Object.assign({}, c, { grade: next, grades: gs }));
        setC(switchGrade(next, base)); return;
      }
      upd(function (n) { n.grades = gs; });
    };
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
        sec("Your name", "Shown only on this device, to greet you on Today.", h("input", { type: "text", className: "hm-name", "data-set-name": 1, value: c.name, maxLength: 60, placeholder: "e.g. Ms Sara",
          "aria-label": "Your name", onChange: function (e) { var v = e.target.value; upd(function (n) { n.name = v; }); } })),
        sec("Grades I teach", "Tap every grade you teach. Today opens on the grade that is ringed; switch with the chips on Today.", h("div", { className: "hm-grades", role: "group", "aria-label": "Grades I teach" }, GRADE_IDS.map(function (id) {
          var g = gradeOf(id), inList = c.grades.indexOf(id) >= 0;
          return h("button", { key: id, type: "button", "data-set-grade": id, "aria-pressed": inList, "data-active": c.grade === id ? 1 : null, "aria-label": g.name + (c.grade === id ? " (Today shows this grade)" : ""), title: g.name,
            onClick: function () { toggleGrade(id); }, style: { background: g.color, color: g.tone } }, short(id));
        }))),
        sec("Grade level pathway: pacing", "Standard has every lesson; Priority and Essential are shorter paths for students who need more time. All three finish each domain together.",
          h(Seg, { label: "Grade level pacing", value: c.pace, items: PACES.map(function (p) { return [p, p, PACE_HELP[p]]; }), onChange: function (v) { upd(function (n) { n.pace = v; }); },
            attr: function (v) { return { "data-gl-pace": v }; } })),
        sec("Intervention pathway", "For an intervention group: the strand, the Grade Intervention level you start on, the pacing and the week you start. Leave the strand empty if you have no intervention group.",
          h(React.Fragment, null, h("div", { className: "hm-iv" },
            h("label", null, h("span", null, "Strand"), h("select", { "data-iv": "strand", value: c.iv.strand, onChange: function (e) { var v = e.target.value; upd(function (n) {
              n.iv.strand = v; var s2 = strands.find(function (s) { return s.id === v; }); var rs = s2 ? s2.rungs.map(function (r) { return r.grade; }) : [];
              if (rs.indexOf(n.iv.rung) < 0) n.iv.rung = rs.indexOf(n.grade) >= 0 ? n.grade : (rs[0] || ""); if (v && !n.iv.start) n.iv.start = curWeek(); }); } },
              h("option", { value: "" }, "No intervention group"), strands.map(function (s) { return h("option", { key: s.id, value: s.id }, s.name); }))),
            c.iv.strand ? h(React.Fragment, null,
              h("label", null, h("span", null, "Level"), h("select", { "data-iv": "rung", value: c.iv.rung, onChange: function (e) { var v = e.target.value; upd(function (n) { n.iv.rung = v; }); } },
                rungs.map(function (r) { return h("option", { key: r, value: r }, gradeOf(r).name + " Intervention"); }))),
              h("label", null, h("span", null, "Started in"), h("select", { "data-iv": "start", value: c.iv.start, onChange: function (e) { var v = e.target.value; upd(function (n) { n.iv.start = v; }); } },
                wks.map(function (w) { return h("option", { key: w, value: w }, w + (w === curWeek() ? " (this week)" : "")); })))) : null),
          c.iv.strand ? h(Seg, { label: "Intervention pacing", value: c.iv.pace, items: PACES.map(function (p) { return [p, p, PACE_HELP[p]]; }), onChange: function (v) { upd(function (n) { n.iv.pace = v; }); },
            attr: function (v) { return { "data-iv-pace": v }; } }) : null)),
        sec("I teach", null, h(Seg, { label: "I teach", value: c.teach, items: TEACH, onChange: function (v) { upd(function (n) { n.teach = v; }); }, attr: function (v) { return { "data-teach": v }; } })),
        c.teach === "group" ? sec("Intervention group: where it starts", "For each strand, the level the group starts at (from the pre-assessment). Grade level: the group is with the class for that strand.",
          h("div", { className: "hm-ivg" }, strands.map(function (S2) {
            var g = c.ivg[S2.id] || null, lvls = GRADE_IDS.slice(0, Math.max(0, GRADE_IDS.indexOf(c.grade)));
            return h("div", { key: S2.id, className: "hm-ivgrow", "data-ivg": S2.id },
              h("b", null, S2.name),
              h("select", { "aria-label": S2.name + ": start level", "data-ivg-lv": S2.id, value: g ? g.lv : "", onChange: function (e) { var v = e.target.value; upd(function (n) { if (v) n.ivg[S2.id] = { lv: v, pre: g ? g.pre : false }; else delete n.ivg[S2.id]; }); } },
                h("option", { value: "" }, "Grade level"), lvls.map(function (l) { return h("option", { key: l, value: l }, gradeOf(l).name + " Intervention"); })),
              g ? h("button", { type: "button", role: "switch", "aria-checked": !!g.pre, "data-ivg-pre": S2.id, className: "hm-mini", onClick: function () { upd(function (n) { n.ivg[S2.id].pre = !g.pre; n.ivg[S2.id].unit = ""; }); } },
                h("i", { "aria-hidden": "true" }, g.pre ? "✓" : ""), "Include prerequisite lessons") : h("span", { className: "hm-sub2", style: { margin: 0 } }, "with the class"));
          }))) : null,
        sec("Groups in my class", "The lesson Guide shows the support lines for the groups you choose. Choose none to see them all.",
          h("div", { className: "hm-checks" }, GROUPS.map(function (g) {
            var on = c.groups.indexOf(g[0]) >= 0;
            return h("button", { key: g[0], type: "button", role: "switch", "aria-checked": on, "data-group-set": g[0], onClick: function () { upd(function (n) { n.groups = on ? n.groups.filter(function (x) { return x !== g[0]; }) : n.groups.concat(g[0]); }); } },
              h("i", { "aria-hidden": "true" }, on ? "✓" : ""), h("span", null, h("b", null, g[1]), h("small", null, g[2])));
          }))),
        sec("Assessments included", "Today and This week show only the ones switched on.",
          h("div", { className: "hm-checks" }, ASSESS.map(function (a) {
            var on = !!c.assess[a[0]];
            return h("button", { key: a[0], type: "button", role: "switch", "aria-checked": on, "data-assess": a[0], onClick: function () { upd(function (n) { n.assess[a[0]] = !on; }); } },
              h("i", { "aria-hidden": "true" }, on ? "✓" : ""), h("span", null, h("b", null, a[1]), h("small", null, a[2])));
          }))),
        sec("Another device", "The link holds this setup only (grade, pacing, groups, assessments; no student data). Open it on another device to use the same setup there.",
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
  function ClassCard(props) {
    var c = useClass();
    var pd = React.useState(pending), p = pd[0], setP = pd[1];
    React.useEffect(function () { var f = function () { setP(pending); }; window.addEventListener("awsaj-setup-link", f); return function () { window.removeEventListener("awsaj-setup-link", f); }; }, []);
    var banner = p ? h("div", { className: "hm-banner", "data-setup-link": p.done ? "used" : "ask" }, Ic("info", 20),
      p.done ? h("span", null, h("b", null, "Setup restored from your link: "), gradeOf(p.c.grade).name + " · " + p.c.pace + " pacing.")
        : h("span", null, h("b", null, "This link has a different class setup: "), gradeOf(p.c.grade).name + " · " + p.c.pace + " pacing. Use it on this device?"),
      p.done ? h("button", { type: "button", className: "hm-btn", onClick: function () { pending = null; setP(null); } }, "OK")
        : h(React.Fragment, null, h("button", { type: "button", className: "hm-btn pri", "data-act": "uselink", onClick: function () { save(p.c); pending = null; setP(null); } }, "Use it"),
          h("button", { type: "button", className: "hm-btn", "data-act": "keepmine", onClick: function () { pending = null; setP(null); } }, "Keep mine"))) : null;
    if (!c) return h("section", { id: "maClass", className: "hm-wrap", "data-class": "none" }, banner, h(QuickStart, null));
    return h("section", { id: "maClass", className: "hm-wrap", "data-class": c.grade }, banner, h(Today, { c: c, onGo: props.onGo }));
  }

  // ---------- sign up (Tim, 6 Dec): a name and the grade or grades taught, then Today. Nothing leaves this device.
  function QuickStart() {
    var ns = React.useState(""), name = ns[0], setName = ns[1];
    var gs = React.useState([]), grades = gs[0], setGrades = gs[1];
    var toggle = function (id) { setGrades(grades.indexOf(id) >= 0 ? grades.filter(function (x) { return x !== id; }) : grades.concat(id)); };
    var start = function (e) {
      if (e) e.preventDefault(); if (!grades.length) return;
      var list = GRADE_IDS.filter(function (id) { return grades.indexOf(id) >= 0; });
      save(clean({ name: name, grade: list[0], grades: list }));
    };
    return h("form", { className: "hm-setupcard hm-signup", "data-act": "signup", onSubmit: start },
      h("div", { className: "hm-su-t" }, h("h2", { className: "serif" }, "Welcome! Sign up in 10 seconds"),
        h("p", null, "Your name and the grades you teach. The site then opens on today's lesson every time. It stays on this device: no password, no student data.")),
      h("label", { className: "hm-su-name" }, h("span", null, "Your name"),
        h("input", { type: "text", className: "hm-name", "data-signup-name": 1, value: name, maxLength: 60, placeholder: "e.g. Ms Sara", onChange: function (e) { setName(e.target.value); } })),
      h("div", { className: "hm-su-g" }, h("span", null, "Grades I teach ", h("small", null, "(tap one or more)")),
        h("div", { className: "hm-grades", role: "group", "aria-label": "Grades I teach" }, GRADE_IDS.map(function (id) {
          var g = gradeOf(id);
          return h("button", { key: id, type: "button", "data-signup-grade": id, "aria-pressed": grades.indexOf(id) >= 0, "aria-label": g.name, title: g.name, onClick: function () { toggle(id); },
            style: { background: g.color, color: g.tone } }, short(id));
        }))),
      h("div", { className: "hm-su-go" },
        h("button", { type: "submit", className: "hm-btn pri", "data-act": "signup-go", disabled: !grades.length }, grades.length ? "Start: today's lesson" : "Tap a grade first"),
        h("button", { type: "button", className: "hm-link-btn", "data-act": "setup", onClick: openSetup }, "More settings")));
  }

  // ---------- Today + This week (Tim, 4 Dec, Simplify 1): today's lesson for each pathway the class has, one big Teach button
  var DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function iso(d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function dayName(s) { var d = new Date(s + "T00:00:00"); return DAYS[d.getDay()] + " " + d.getDate() + " " + MONTHS[d.getMonth()]; }
  // where today falls in the pacing calendar: the week (trkCurrentWeek, as the lesson list's "This week"), the school day in it
  function when() {
    var wd = (window.PACING || {}).weekDates || {}, w = curWeek(), W = wd[w] || {}, t = iso(new Date());
    var days = W.days || 5, inWeek = W.start && W.start <= t && t <= W.end;
    var d = inWeek ? Math.round((new Date(t + "T00:00:00") - new Date(W.start + "T00:00:00")) / 864e5) : 0;
    return { wk: w, start: W.start, end: W.end, days: days, inWeek: !!inWeek, day: Math.max(0, Math.min(days - 1, d)), today: t,
      head: inWeek ? "Today · " + dayName(t) : "This week starts " + (W.start ? dayName(W.start) : "soon") };
  }
  // the lesson for the school day: the week's lessons spread over its days in order
  function dayLesson(n, w) { return n ? Math.min(n - 1, Math.floor(w.day * n / w.days)) : -1; }
  function useIU() {
    var s = React.useState(null);
    React.useEffect(function () { var on = true; if (window.AwsajAssess) window.AwsajAssess.load("").then(function (x) { if (on) s[1](x || {}); }, function () { if (on) s[1]({}); }); else s[1]({}); return function () { on = false; }; }, []);
    return s[0];
  }
  // the grade level pathway: the week's lessons for the class's grade and pacing, as the lesson list shows them
  function gradeWeek(c, w, as) {
    var pg = (window.PACING || {}).grades && PACING.grades[c.grade]; if (!pg || typeof maGradePlan !== "function") return [];
    var IU = (as && as.IU) || {}, LU = (IU.lesson_unit || {})[c.grade] || {}, UN = IU.units || {};
    var plan = maGradePlan(pg, c.pace.toLowerCase(), LU, UN), out = [];
    plan.order.forEach(function (b) {
      var B = plan.blocks[b], u = B.u;
      B.rows.forEach(function (r) {
        if (r.wk !== w.wk) return;
        var st = r.st, cl = typeof customLesson === "function" ? customLesson(st.g || c.grade, st.n, u.kind ? (st.b == null ? undefined : st.b) : b, st.s, st.wk) : null;
        var bits = []; if (r.id) bits.push("Unit: " + ((UN[r.id] || {}).name || r.id)); (st.c || []).forEach(function (x) { bits.push(x); }); if (st.rv) bits.push("Review"); if (u.n) bits.push(u.n);
        out.push({ st: st, kind: "grade", wk: w.wk, grade: c.grade, title: st.n, sub: bits, unitName: r.id ? (UN[r.id] || {}).name || "" : "", path: cl ? cl.path : "", sheet: cl ? cl.sheet : "", extra: cl ? cl.extra : "", why: r.other ? r.why : st.rv ? "Review" : "", other: !!r.other, unit: r.id || "", block: b });
      });
    });
    return out;
  }
  // the Intervention pathway: no rung calendar yet, so the rung's core steps for the pacing, 2 lessons a week, from the start week
  var RUNG_PER_WEEK = 2;
  function rungWeek(c, w, pw, ix) {
    if (!c.iv.strand || !pw) return { n: 0, list: [] };
    var S = (pw.strands || []).find(function (s) { return s.id === c.iv.strand; }), R = S && S.rungs.find(function (r) { return r.grade === c.iv.rung; });
    if (!R) return { n: 0, list: [] };
    var p = c.iv.pace.toLowerCase(), steps = R.steps.filter(function (st) { return st.kind === "core" && (!st.pacings || st.pacings.indexOf(p) >= 0); });
    var wks = weeks(), n = Math.max(1, wks.indexOf(w.wk) - Math.max(0, wks.indexOf(c.iv.start || w.wk)) + 1);
    var list = steps.slice((n - 1) * RUNG_PER_WEEK, n * RUNG_PER_WEEK).map(function (st) {
      var L = (st.lessons || []).map(function (id) { return ix[id]; }).filter(Boolean)[0] || {};
      return { wk: w.wk, kind: "intervention", grade: c.iv.rung, title: st.title, sub: [st.unit_name ? "Unit: " + st.unit_name : "", st.ccss || ""].filter(Boolean), path: L.path || "", sheet: L.sheet || "", extra: L.extra || "", step: st.step };
    });
    return { n: n, of: Math.ceil(steps.length / RUNG_PER_WEEK), list: list, strand: S.name, rung: gradeOf(R.grade).name };
  }
  // ---------- the teacher's place (Tim, 4 Dec, "When a class falls behind"): each pathway's lessons for the year in order,
  // the last lesson taught (My class, taught), and where the calendar is today
  var SEQ = {};
  function gradeSeq(c, as, pace) {
    pace = pace || c.pace; var k = "g|" + c.grade + "|" + pace + "|" + (as && as.IU ? 1 : 0);
    if (!SEQ[k]) { var cc = Object.assign({}, c, { pace: pace }), out = [];
      weeks().forEach(function (w) { var l = gradeWeek(cc, { wk: w }, as); l.forEach(function (x, j) { x.j = j; x.n = l.length; out.push(x); }); });
      SEQ[k] = out; }
    return SEQ[k];
  }
  function ivSeq(c, pw, ix, pace) {
    pace = pace || c.iv.pace; var k = "i|" + c.iv.strand + "|" + c.iv.rung + "|" + pace + "|" + c.iv.start;
    if (!SEQ[k]) { var cc = Object.assign({}, c, { iv: Object.assign({}, c.iv, { pace: pace }) }), out = [], wks = weeks(), i0 = Math.max(0, wks.indexOf(c.iv.start || curWeek()));
      for (var i = i0; i < wks.length; i++) { var r = rungWeek(cc, { wk: wks[i] }, pw, ix), l = r.list; if (!l.length) break;
        l.forEach(function (x, j) { x.j = j; x.n = l.length; x.ivWeek = r.n; x.ivOf = r.of; out.push(x); }); }
      SEQ[k] = out; }
    return SEQ[k];
  }
  // the index of the last taught lesson in seq (-1: none); a mark from another pacing maps to the same place in its week
  function taughtAt(seq, t) {
    if (!t) return -1;
    var k = seq.findIndex(function (e) { return e.wk === t.wk && e.path && e.path === t.path; }); if (k >= 0) return k;
    var ix = []; seq.forEach(function (e, i) { if (e.wk === t.wk) ix.push(i); });
    if (ix.length) return ix[Math.max(0, Math.min(ix.length, Math.ceil((t.j + 1) * ix.length / (t.n || ix.length))) - 1)];
    k = -1; seq.forEach(function (e, i) { if (e.wk < t.wk) k = i; }); return k;
  }
  // the calendar's lesson today (the week's lessons spread over its school days)
  function calAt(seq, w) {
    var ix = []; seq.forEach(function (e, i) { if (e.wk === w.wk) ix.push(i); });
    if (ix.length) return ix[dayLesson(ix.length, w)];
    var k = seq.findIndex(function (e) { return e.wk > w.wk; }); return k < 0 ? seq.length : k;
  }
  // where the teacher is: next (Today), cal (the calendar's lesson), lag (> 0 behind, < 0 ahead)
  function place(seq, t, w) {
    var cal = calAt(seq, w), last = taughtAt(seq, t), next = t ? last + 1 : cal;
    return { seq: seq, next: next, cal: cal, lag: cal - next, marked: !!t };
  }
  function tOf(e) { return e ? { wk: e.wk, j: e.j, n: e.n, path: e.path || "" } : null; }
  function setTaught(key, t) { var c = load(); if (!c) return; c.taught[key] = t; save(c); ["grade", "intervention"].forEach(function (id) { put("awsaj_today_" + id, null); }); }

  var IX = null;
  function useLessonIndex() {
    var s = React.useState(null);
    React.useEffect(function () { var on = true; if (!IX) IX = fetch("lessons/index.json").then(function (r) { return r.ok ? r.json() : { lessons: [] }; }).catch(function () { return { lessons: [] }; })
      .then(function (d) { var by = {}; (d.lessons || []).forEach(function (l) { by[l.id] = l; }); return by; });
      IX.then(function (x) { if (on) s[1](x); }); return function () { on = false; }; }, []);
    return s[0];
  }
  // a lesson picked from This week stays on the Today card for the rest of the day
  function usePick(key, today) {
    var k = "awsaj_today_" + key;
    var s = React.useState(function () { try { var v = JSON.parse(get(k, "null")); return v && v.d === today ? v.i : null; } catch (e) { return null; } });
    return [s[0], function (i) { s[1](i); put(k, i == null ? null : JSON.stringify({ d: today, i: i })); }];
  }
  function TodayCard(props) {
    var list = props.list, w = props.w, pk = usePick(props.id, w.today), auto = props.idx != null ? props.idx : dayLesson(list.length, w);
    var i = pk[0] != null && pk[0] < list.length ? pk[0] : auto, L = list[i];
    return h("article", { className: "hm-today", "data-today": props.id, "data-week": w.wk },
      h("div", { className: "hm-big", style: { background: props.color, color: props.tone } }, h("span", null, props.big), h("small", null, props.bigSub)),
      h("div", { className: "hm-main" },
        h("p", { className: "hm-k" }, props.kicker),
        props.track || null,
        h("div", { className: "hm-pills" }, props.pills.map(function (x, j) { return h("span", { key: j, className: "hm-pill" + (/pacing$/.test(x) ? " pace" : /^Intervention week/.test(x) ? " now" : "") }, x); }),
          L ? h("span", { className: "hm-pill now" }, "Week " + parseInt(w.wk.slice(1), 10) + " · lesson " + (i + 1) + " of " + list.length) : null),
        L ? h(React.Fragment, null,
          h("h2", { className: "hm-title" }, h("span", { "data-today-title": 1 }, L.title), L.st && typeof ResBadge === "function" ? h("span", { className: "hm-clip", "data-clip": 1 },
            h(ResBadge, { gradeId: L.st.g || L.grade, block: L.st.f === "committee" || L.st.b == null ? undefined : L.st.b, unitName: L.st.b == null && L.st.f !== "committee" ? " " : undefined, step: L.st.s, title: L.st.n, flag: L.st.f === "committee" ? "committee" : undefined })) : null),
          h("p", { className: "hm-sub2" }, L.sub.map(function (x, j) { return h(React.Fragment, { key: j }, j ? " · " : "", j === 0 && /^Unit: /.test(x) ? h("b", null, x) : x); })),
          h("div", { className: "hm-acts" },
            h("div", { className: "hm-teachcol" },
              h("div", { className: "hm-tp" }, h(TeachParts, { L: L, big: true, onTeach: props.onTeach })),
              props.onTaught ? h("button", { type: "button", className: "hm-btn hm-taught", "data-act": "taught", onClick: function () { pk[1](null); props.onTaught(L); }, title: "Mark this lesson taught: Today moves to the next lesson" }, Ic("check", 20), "Mark taught") : null,
              h("button", { type: "button", className: "hm-link-btn", "data-act": "choose", onClick: props.onChoose }, "Choose another lesson")),
            props.extra ? props.extra(L, list) : null),
          props.year ? (function () { var d = posDay(i, list.length, w.days), A = props.year.filter(function (e) { return e.wk === w.wk && e.day === d && e.path === props.id; });
            return A.length ? h("div", { className: "hm-todayas", "data-today-assess": props.id }, h("p", { className: "hm-k" }, "Assessment" + (A.length > 1 ? "s" : "") + " on this day"),
              h("ul", null, A.map(function (e, k) { return h(AssessRow, { key: k, e: e }); }))) : null; })() : null)
          : h("p", { className: "hm-sub2", "data-today-none": 1 }, props.empty || "No lessons this week."),
        list.length ? h("div", { className: "hm-week", "data-this-week": props.id },
          h("p", { className: "hm-k" }, "This week"),
          h("div", { className: "hm-chips" }, list.map(function (x, j) {
            return h("div", { key: j, className: "hm-chipw" + (j === i ? " on" : "") },
              h("button", { type: "button", className: "hm-chip", "aria-pressed": j === i, "data-week-lesson": j, title: x.title, onClick: function () { pk[1](j === auto ? null : j); } },
                h("b", null, "Lesson " + (j + 1)), " · " + x.title + (x.why ? " (" + x.why.toLowerCase() + ")" : ""),
                j === auto ? h("span", { className: "hm-tag" }, props.marked ? "next" : "today") : null,
                props.calJ === j && j !== auto ? h("span", { className: "hm-tag cal" }, "calendar") : null),
              h("span", { className: "hm-chipacts" }, h(TeachParts, { L: x })));
          }))) : null,
        props.after || null));
  }
  // ---------- Print today's pack (Tim, 4 Dec, Simplify 4; mockup handoff/simplify/04-print-pack.png): one PDF of the parts
  // set once (remembered on this device, changeable right here); "Print this week's pack" uses the same parts (home/pack.js)
  function usePackParts() {
    var P = window.AwsajPack, s = React.useState(function () { return P ? P.getParts() : []; });
    React.useEffect(function () { var f = function () { s[1](P ? P.getParts() : []); }; window.addEventListener("awsaj-pack", f); return function () { window.removeEventListener("awsaj-pack", f); }; }, []);
    return [s[0], function (v) { if (P) P.setParts(v); s[1](P ? P.getParts() : v); window.dispatchEvent(new Event("awsaj-pack")); }];
  }
  function PrintPack(props) {
    var P = window.AwsajPack; if (!P) return null;
    var pp = usePackParts(), parts = pp[0], setParts = pp[1], b = React.useState(""), busy = b[0], setBusy = b[1];
    var L = props.L, week = props.list.filter(function (x) { return x.path; });
    var go = function (which, lessons) {
      if (busy || !parts.length) return; setBusy(which);
      P.build(lessons.map(function (x) { return { path: x.path, sheet: x.sheet, extra: x.extra, title: x.title }; }), parts, { support: ((load() || {}).groups || []).indexOf("tier23") >= 0 }).then(function () { setBusy(""); }, function () { setBusy(""); });
    };
    var n = parts.length, word = n === 1 ? "part" : "parts";
    return h("div", { className: "hm-pack", "data-pack": props.id },
      h("p", { className: "hm-packh" }, Ic("print", 20), h("b", null, "Print today's pack")),
      h("p", { className: "hm-sub2" }, L.title + " · one PDF, in teaching order"),
      h("div", { className: "hm-packparts", role: "group", "aria-label": "Parts in the pack" }, P.parts.map(function (x) {
        var on = parts.indexOf(x.id) >= 0;
        return h("button", { key: x.id, type: "button", role: "checkbox", "aria-checked": on, "data-pack-part": x.id,
            onClick: function () { setParts(on ? parts.filter(function (y) { return y !== x.id; }) : parts.concat(x.id)); } },
          h("i", { "aria-hidden": "true" }, on ? "✓" : ""), h("span", null, h("b", null, x.label), h("small", null, x.sub)));
      })),
      h("button", { type: "button", className: "hm-btn pri hm-packgo", "data-act": "printpack", disabled: !L.path || !n || !!busy, onClick: function () { go("today", [L]); } },
        Ic("print", 20), busy === "today" ? "Making the PDF…" : n ? "Print " + n + " " + word : "Pick a part to print"),
      week.length > 1 ? h("button", { type: "button", className: "hm-link-btn", "data-act": "printweek", disabled: !n || !!busy, onClick: function () { go("week", week); } },
        busy === "week" ? "Making the week's PDF…" : "Print this week's pack (" + week.length + " lessons)") : null);
  }
  // the gentle line under the kicker: on track, N behind (opens catch-up), or N ahead
  function Track(props) {
    var P = props.P, o = React.useState(false), open = o[0], setOpen = o[1], n = Math.abs(P.lag), L = function (k) { return k + (k === 1 ? " lesson" : " lessons"); };
    if (P.lag <= 0) return h("p", { className: "hm-track", "data-track": P.lag < 0 ? "ahead" : "ontrack" }, P.lag < 0 ? L(n) + " ahead of the calendar" : "On track with the calendar");
    var pace = props.pace, lighter = pace === "Standard" ? "Priority" : pace === "Priority" ? "Essential" : "";
    var back = P.seq.slice(P.next, P.cal), lite = lighter ? props.seqFor(lighter) : [], liteSet = {};
    lite.forEach(function (e) { liteSet[(props.anyWeek ? "" : e.wk) + "|" + e.path + "|" + e.title] = 1; });
    var skip = lighter ? back.filter(function (e) { return !liteSet[(props.anyWeek ? "" : e.wk) + "|" + e.path + "|" + e.title]; }) : [];
    var calL = P.seq[P.cal];
    return h("div", { className: "hm-trackw" },
      h("button", { type: "button", className: "hm-track behind", "data-track": "behind", "data-lag": n, "aria-expanded": open, onClick: function () { setOpen(!open); } }, L(n) + " behind the calendar", Ic(open ? "down" : "right", 18)),
      open ? h("div", { className: "hm-catch", "data-catchup": props.id },
        h("p", { className: "hm-k" }, "Ways to catch up"),
        h("div", { className: "hm-csec", "data-catch": "skip" }, h("b", null, "Safe to combine or skip"),
          lighter ? (skip.length ? h("ul", null, skip.map(function (e, k) { return h("li", { key: k, "data-skip": e.path || e.title }, e.title, h("small", null, " · Week " + parseInt(e.wk.slice(1), 10) + " · " + lighter + " pacing leaves this out")); }))
            : h("p", { className: "hm-sub2" }, "None: " + lighter + " pacing teaches every one of these " + L(back.length) + "."))
            : h("p", { className: "hm-sub2" }, "Essential is the shortest pacing: every lesson on it is needed.")),
        lighter ? h("div", { className: "hm-csec" }, h("b", null, "Switch to " + lighter + " pacing"), h("p", { className: "hm-sub2" }, "A shorter path for this class. All pacings finish each domain together."),
          h("button", { type: "button", className: "hm-btn", "data-act": "switchpace", "data-pace-to": lighter, onClick: function () { props.onPace(lighter); setOpen(false); } }, "Switch to " + lighter)) : null,
        calL ? h("div", { className: "hm-csec" }, h("b", null, "Jump to the calendar lesson"), h("p", { className: "hm-sub2" }, calL.title + " · Week " + parseInt(calL.wk.slice(1), 10)),
          h("button", { type: "button", className: "hm-btn", "data-act": "jump", onClick: function () { props.onJump(); setOpen(false); } }, "Jump to " + calL.title)) : null) : null);
  }
  // Teach pressed on the Today card: when the teacher comes back and the lesson reached its Exit part (the player keeps each
  // lesson's slide in localStorage "lesson:<id>:pos"), the lesson is marked taught
  function noteTeach(key, L) { put("awsaj_teaching", JSON.stringify({ key: key, wk: L.wk, j: L.j, n: L.n, path: L.path, d: iso(new Date()) })); }
  function checkTaught(ix, seqs) {
    var t; try { t = JSON.parse(get("awsaj_teaching", "null")); } catch (e) { t = null; } if (!t || !t.path || !ix) return;
    var id = Object.keys(ix).find(function (k) { return ix[k].path === t.path; }); if (!id) return;
    var pos; try { pos = JSON.parse(localStorage.getItem("lesson:" + id + ":pos")); } catch (e) { pos = null; } if (pos == null) return;
    sections(t.path).then(function (sec) {
      if (!sec || !sec.Exit || pos + 1 < sec.Exit) return;
      put("awsaj_teaching", null);
      var c = load(), seq = seqs[t.key]; if (!c || !seq) return;
      var at = taughtAt(seq, cleanT(t)), cur = taughtAt(seq, c.taught[t.key]);
      if (at > cur) setTaught(t.key, cleanT(t));     // never moves the mark back
    });
  }
  // ---------- the intervention group's line (Tim, 4 Dec, B2): one plain line and a dot per day of the grade level unit.
  // The plan: from the group's level, each level's lessons (core; optional too with prerequisite lessons on; one a day),
  // then that level's assessment day, then the next level, until the unit's days run out (the rest carries into the
  // strand's next unit) or the group reaches the class's grade (back with the class).
  var SHORT_MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function dayStr(d) { var x = new Date(d + "T00:00:00"); return SHORT_DAY[x.getDay()] + " " + x.getDate() + " " + SHORT_MON[x.getMonth()]; }
  function nextSchoolDay(d) { var x = new Date(d + "T00:00:00"); do { x.setDate(x.getDate() + 1); } while (x.getDay() === 5 || x.getDay() === 6); return iso(x); }
  function lessonDate(e) { var W = weekInfo(e.wk); if (!W.start) return ""; var x = new Date(W.start + "T00:00:00"); x.setDate(x.getDate() + posDay(e.j, e.n, W.days)); return iso(x); }
  // each lesson takes days_per_step days (intervention_units.json, 2); when a level would end exactly on the unit's last
  // day, its last lesson gives up a day so the level's assessment still fits in the unit
  function groupPlan(c, U, g, N, dps) {
    dps = dps || 2;
    var top = GRADE_IDS.indexOf(c.grade), lv = GRADE_IDS.indexOf(g.now || g.lv), slots = [], carry = 0, back = false;
    for (; lv >= 0 && lv < top; lv++) {
      var R = (U.rungs || []).find(function (r) { return r.grade === GRADE_IDS[lv]; }); if (!R) continue;
      var st = R.steps.filter(function (x) { return (x.kind === "core" || (g.pre && x.kind !== "core")) && g.skip.indexOf(x.step) < 0; });
      for (var i = 0; i < st.length; i++) {
        if (slots.length >= N) { carry += st.length - i; break; }
        var nd = dps; if (i === st.length - 1 && slots.length + nd === N && nd > 1) nd--;
        for (var dd = 0; dd < nd && slots.length < N; dd++) slots.push({ k: "l", lv: GRADE_IDS[lv], title: st[i].title + (nd > 1 ? " (day " + (dd + 1) + ")" : ""), step: st[i].step, opt: st[i].kind !== "core", path: st[i].path, first: dd === 0 });
      }
      if (carry) break;
      if (slots.length >= N) { carry = 1; break; }      // the level's assessment goes to the next unit
      slots.push({ k: "a", lv: GRADE_IDS[lv], title: gradeOf(GRADE_IDS[lv]).name + " Intervention assessment" });
    }
    if (!carry && lv >= top) back = true;
    return { slots: slots, carry: carry, back: back };
  }
  function GroupLine(props) {
    var c = props.c, as = props.as, L = props.L, seq = props.seq, IU = (as && as.IU) || {}, UN = IU.units || {};
    var o = React.useState(false), open = o[0], setOpen = o[1];
    if (!L || !seq) return null;
    var uid = L.unit || ""; if (!uid) { var k0 = seq.indexOf(L); for (var q = k0; q >= 0 && !uid; q--) uid = seq[q].unit || ""; }
    var U = UN[uid], slug = U && U.strand_slug, g = slug ? c.ivg[slug] : null;
    if (!U || !g) return null;
    if (g.unit === uid && g.now === c.grade) return h("div", { className: "hm-group", id: "maGroup", "data-group-strand": slug, "data-group-unit": uid, "data-lag": 0 },
      h("div", { className: "hm-gline" }, h("span", null, "Intervention group \u00b7 back with the class for this unit."),
        h("button", { type: "button", className: "hm-link-btn", "data-act": "groupundo", onClick: function () { var x = load(); if (x && x.ivg[slug]) { x.ivg[slug].now = ""; save(x); } } }, "Undo")));
    // the group's days in this unit (intervention_units.json "days"), spread over the unit's lesson dates on the class's
    // pacing, the last one on the unit's last day
    var ud = seq.filter(function (e) { return e.unit === uid && !e.other; }).map(lessonDate).filter(Boolean); if (!ud.length) return null;
    var N = Math.max(1, U.days || ud.length), dates = []; for (var di = 0; di < N; di++) dates.push(ud[Math.min(ud.length - 1, Math.ceil((di + 1) * ud.length / N) - 1)]);
    g = Object.assign({}, g); if (g.unit !== uid) { g.done = null; g.skip = []; g.now = ""; }
    var P = groupPlan(c, U, g, N, IU.days_per_step), Ld = lessonDate(L) || iso(new Date());
    var t = dates.findIndex(function (d) { return d >= Ld; }); if (t < 0) t = N - 1;
    var pos = g.done == null ? t : Math.min(N, g.done), lag = t - pos, S = P.slots[Math.min(pos, P.slots.length - 1)] || {};
    var aIdx = P.slots.findIndex(function (x, i) { return x.k === "a" && i >= pos; });
    var lvName = function (lv) { return gradeOf(lv).name + " Intervention"; };
    var back = P.back ? (P.slots.length ? nextSchoolDay(P.slots.length >= N ? ud[ud.length - 1] : dates[P.slots.length - 1]) : Ld) : "";
    var done = P.back && pos >= P.slots.length;       // the group finished its levels in this unit: back with the class
    var nextU = U.next_unit_name || "";
    var save1 = function (f) { var x = load(); if (!x) return; var gg = Object.assign({ skip: [] }, x.ivg[slug]); if (gg.unit !== uid) { gg.unit = uid; gg.done = null; gg.skip = []; gg.now = ""; } f(gg); x.ivg[slug] = gg; save(x); };
    var line = done ? ["Back with the class since ", h("b", { key: "b" }, dayStr(back)), "."] : [h("b", { key: "l" }, S.lv ? lvName(S.lv) : "Intervention group"), ": ", h("b", { key: "d" }, "day " + Math.min(pos + 1, N) + " of " + N), ". ",
      aIdx >= 0 ? ["Assessment ", h("b", { key: "a" }, dayStr(dates[aIdx])), ". "] : "Assessment in the next unit. ",
      P.back ? ["Back with the class ", h("b", { key: "b" }, back ? dayStr(back) : "after this unit"), "."] : "Continues in the next " + (U.strand || "strand") + " unit."];
    // one suggestion when behind: leave out an optional lesson ahead, else teach two lessons in one day
    var rest = P.slots.slice(pos).filter(function (x) { return x.k === "l" && x.first; }), opt = rest.find(function (x) { return x.opt; });
    rest = rest.map(function (x) { return Object.assign({}, x, { title: x.title.replace(/ \(day \d\)$/, "") }); }); if (opt) opt = Object.assign({}, opt, { title: opt.title.replace(/ \(day \d\)$/, "") });
    var sug = opt ? { text: "Leave out \u201c" + opt.title + "\u201d (an optional lesson)" + (aIdx >= 0 ? ", so the assessment stays on " + dayStr(dates[aIdx]) : "") + ".", act: function () { save1(function (gg) { gg.skip = gg.skip.concat(opt.step); }); } }
      : rest.length > 1 ? { text: "Teach \u201c" + rest[0].title + "\u201d and \u201c" + rest[1].title + "\u201d in one day" + (aIdx >= 0 ? ", so the assessment stays on " + dayStr(dates[aIdx]) : "") + ".", act: function () { save1(function (gg) { gg.done = pos + 1; }); } } : null;
    var lvs = []; for (var li = GRADE_IDS.indexOf(g.lv); li < GRADE_IDS.indexOf(c.grade); li++) lvs.push(GRADE_IDS[li]);
    var upTo = GRADE_IDS[GRADE_IDS.indexOf(S.lv || g.lv) + 1];
    return h("div", { className: "hm-group", id: "maGroup", "data-group-strand": slug, "data-group-unit": uid, "data-lag": lag },
      h("div", { className: "hm-gline" }, h("span", null, "Intervention group \u00b7 ", line),
        lag > 0 ? h("button", { type: "button", className: "hm-track behind", "data-act": "groupbehind", "aria-expanded": open, onClick: function () { setOpen(!open); } }, lag + (lag === 1 ? " day" : " days") + " behind", Ic(open ? "down" : "right", 18))
          : h("button", { type: "button", className: "hm-link-btn", "data-act": "groupdone", title: "The group's lesson today is done", onClick: function () { save1(function (gg) { gg.done = pos + 1; }); } }, "Group lesson done")),
      h("div", { className: "hm-dots", "aria-label": "The group's days in this unit" }, P.slots.slice(0, N).map(function (x, i) {
        return h("i", { key: i, title: (dates[i] ? dayStr(dates[i]) + ": " : "") + x.title, "data-dot": x.k, className: (x.k === "a" ? "a" : i < pos ? "d" : "") + (i === t ? " c" : "") + (i && P.slots[i - 1].lv !== x.lv ? " gap" : "") });
      }), h("span", null, pos + (pos === 1 ? " day" : " days") + " done \u00b7 " + (P.carry ? P.carry + " more in the next unit" : P.back ? "then back with the class" : ""))),
      open && lag > 0 ? h("div", { className: "sb-open hm-gopen", "data-group-catchup": 1 },
        sug ? h("p", null, h("b", null, "To catch up: "), sug.text) : h("p", null, "The group is " + lag + " behind. Teach the next lessons in order; the plan moves its dates."),
        h("div", { className: "btns" }, sug ? h("button", { type: "button", className: "hm-btn pri", "data-act": "groupdo", onClick: function () { sug.act(); setOpen(false); } }, "Do that") : null,
          upTo && GRADE_IDS.indexOf(upTo) <= GRADE_IDS.indexOf(c.grade) ? h("button", { type: "button", className: "hm-btn", "data-act": "moveup", onClick: function () { save1(function (gg) { gg.now = upTo; }); setOpen(false); } }, upTo === c.grade ? "Back with the class now" : "Move up to " + lvName(upTo)) : null,
          h("button", { type: "button", className: "hm-btn", "data-act": "groupontrack", onClick: function () { save1(function (gg) { gg.done = null; }); setOpen(false); } }, "We are on day " + (t + 1))),
        h("small", null, "Levels: ", lvs.map(function (l, i) { return h(React.Fragment, { key: l }, i ? " \u203a " : "", l === S.lv ? h("b", null, lvName(l)) : lvName(l)); }), " \u203a back with the class")) : null);
  }
  function Today(props) {
    var c = props.c, w = when(), as = useIU(), pw = usePathways(), ix = useLessonIndex(), year = useYear(c);
    var g = gradeOf(c.grade), hr = new Date().getHours();
    var gS = as ? gradeSeq(c, as) : null, iS = c.iv.strand && pw && ix ? ivSeq(c, pw, ix) : null;
    var gP = gS ? place(gS, c.taught.grade, w) : null, iP = iS ? place(iS, c.taught.iv, w) : null;
    React.useEffect(function () { if (ix && gS) checkTaught(ix, { grade: gS, iv: iS }); }, [!!ix, !!gS, !!iS]);
    // the teacher's week on a pathway: the lessons of the week of Today's lesson
    var wkOf = function (P) { var e = P.seq[Math.min(P.next, P.seq.length - 1)]; if (!e) return null; var W = weekInfo(e.wk);
      return { wk: e.wk, days: W.days, day: posDay(e.j, e.n, W.days), today: w.today, inWeek: w.inWeek && e.wk === w.wk, list: P.seq.filter(function (x) { return x.wk === e.wk; }), idx: P.next < P.seq.length ? e.j : null,
        calJ: P.seq[P.cal] && P.seq[P.cal].wk === e.wk ? P.seq[P.cal].j : null }; };
    var gW = gP ? wkOf(gP) : null, iW = iP ? wkOf(iP) : null;
    var gl = gW ? gW.list : gS ? [] : null, iv = iS ? (iW ? { list: iW.list, n: iW.list[0] ? iW.list[0].ivWeek : 0, of: iW.list[0] ? iW.list[0].ivOf : 0 } : { list: [], n: 0, of: 0 }) : null;
    if (iv && pw) { var S0 = (pw.strands || []).find(function (s) { return s.id === c.iv.strand; }); iv.strand = S0 ? S0.name : ""; iv.rung = gradeOf(c.iv.rung).name; }
    var setPace = function (key, v) { var x = load(); if (!x) return; if (key === "grade") x.pace = v; else x.iv.pace = v; save(x); };
    var jump = function (key, P) { setTaught(key, P.cal > 0 ? tOf(P.seq[P.cal - 1]) : null); };
    var choose = function (gid) { if (typeof maOpenGrade === "function" && props.onGo) maOpenGrade(props.onGo, gid); };
    var chooseIv = function () { put("awsaj_pathway", "intervention"); put("awsaj_strand", c.iv.strand); window.dispatchEvent(new Event("awsaj-pathway"));
      setTimeout(function () { var e = document.getElementById("maLessons"); if (e) e.scrollIntoView({ block: "start" }); }, 80); };
    return h("div", { id: "maToday" },
      h("div", { className: "hm-head" },
        h("div", null, h("p", { className: "hm-k" }, (hr < 12 ? "Good morning" : hr < 17 ? "Good afternoon" : "Good evening") + (c.name ? ", " + c.name : "")), h("h2", { className: "serif" }, "Today")),
        c.grades.length > 1 ? h("div", { className: "hm-gchips", role: "group", "aria-label": "My classes" }, c.grades.map(function (id) {
          var gg = gradeOf(id);
          return h("button", { key: id, type: "button", "data-class-chip": id, "aria-pressed": id === c.grade, title: "Today for " + gg.name, onClick: function () { if (id !== c.grade) switchGrade(id); },
            style: { background: gg.color, color: gg.tone } }, short(id));
        })) : null,
        h("p", { className: "hm-classline" }, h("span", null, w.head + " · Week " + parseInt(w.wk.slice(1), 10) + " · My class: ", h("b", null, g.name), " · " + c.pace + " pacing"),
          h("button", { type: "button", className: "hm-link-btn", "data-act": "setup", onClick: openSetup }, "change"))),
      c.teach === "group" && gW && gS ? h(GroupLine, { c: c, as: as, seq: gS, L: gS[gP.next] || null }) : null,
      c.teach === "iv" ? null : gl == null ? h("p", { className: "hm-sub2" }, "Loading today's lesson…")
        : h(TodayCard, { id: "grade", w: gW || w, marked: !!(gP && gP.marked), idx: gW ? gW.idx : null, calJ: gW ? gW.calJ : null, year: year, list: gl,
          track: gP ? h(Track, { id: "grade", P: gP, pace: c.pace, seqFor: function (p) { return gradeSeq(c, as, p); }, onPace: function (v) { setPace("grade", v); }, onJump: function () { jump("grade", gP); } }) : null,
          onTaught: function (L) { setTaught("grade", tOf(L)); }, onTeach: function (L) { noteTeach("grade", L); }, big: short(c.grade), bigSub: "My class", color: g.color, tone: g.tone, kicker: "Grade level pathway", pills: [g.name, c.pace + " pacing"],
          onChoose: function () { choose(c.grade); }, empty: "No lessons on this pacing this week.", extra: function (L, list) { return h(PrintPack, { id: "grade", L: L, list: list }); }, after: props.after && props.after.grade }),
      c.iv.strand ? (iv == null ? h("p", { className: "hm-sub2" }, "Loading the intervention lesson…")
        : h(TodayCard, { id: "intervention", w: iW || w, marked: !!(iP && iP.marked), idx: iW ? iW.idx : null, calJ: iW ? iW.calJ : null, year: year, list: iv.list,
          track: iP ? h(Track, { id: "intervention", P: iP, pace: c.iv.pace, anyWeek: true, seqFor: function (p) { return ivSeq(c, pw, ix, p); }, onPace: function (v) { setPace("iv", v); }, onJump: function () { jump("iv", iP); } }) : null,
          onTaught: function (L) { setTaught("iv", tOf(L)); }, onTeach: function (L) { noteTeach("iv", L); }, big: short(c.iv.rung), bigSub: "Intervention", color: "#6B4FBB", tone: "#fff", kicker: "Intervention pathway · " + (iv.strand || ""),
          pills: [(iv.rung || "") + " Intervention", c.iv.pace + " pacing", "Intervention week " + iv.n + (iv.of ? " of " + iv.of : "")], onChoose: chooseIv,
          empty: iv.of && iv.n > iv.of ? "This level's lessons are done. Give the post-assessment, then choose the next Grade Intervention level in My class." : "No lessons at this level yet.",
          extra: function (L, list) { return h(PrintPack, { id: "intervention", L: L, list: list }); }, after: props.after && props.after.intervention })) : null,
      h(WeekAssessments, { c: c, w: w, gW: gW, iW: iW, gP: gP, iP: iP }));
  }

  // ---------- Assessments (Tim, 4 Dec, Simplify 5; mockup handoff/simplify/05-assessment-week.png): by day, only the types
  // the class includes; the name, the type in small gray, and Print plus Key (papers) or Slides (weekly quizzes).
  // Files come from lessons/tests/assess.js (index.json) and the weekly quiz lists (papers built in the player, lessons/paper/).
  var QUIZ_LISTS = ["lessons/tests/quiz-cpv-list/index.json"];   // one list per strand as the quizzes are built
  var QZ = null;
  function loadQuizzes() {
    if (!QZ) QZ = Promise.all(QUIZ_LISTS.map(function (u) { return fetch(u).then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; }); }))
      .then(function (a) { return [].concat.apply([], a.map(function (d) { return d.quizzes || []; })); });
    return QZ;
  }
  function useQuizzes() { var s = React.useState(null); React.useEffect(function () { var on = true; loadQuizzes().then(function (q) { if (on) s[1](q); }); return function () { on = false; }; }, []); return s[0]; }
  var SHORT_DAY = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  function weekInfo(wkKey) { var W = ((window.PACING || {}).weekDates || {})[wkKey] || {}; return { start: W.start, days: W.days || 5 }; }
  function dayOf(wkKey, d) { var W = weekInfo(wkKey); if (!W.start) return { d: d, label: "Day " + (d + 1) }; var x = new Date(W.start + "T00:00:00"); x.setDate(x.getDate() + d); return { d: d, label: SHORT_DAY[x.getDay()], date: iso(x) }; }
  // the school day a lesson falls on: lesson pos of n, spread over the week's days (the inverse of dayLesson)
  function posDay(pos, n, days) { return n ? Math.min(days - 1, Math.ceil(pos * days / n)) : 0; }
  function quizHref(q, key, print) { var src = q.paper; return "lessons/paper/?src=" + encodeURIComponent(src) + (key ? "&view=key" : "") + (print ? "&print=sheet.html" : ""); }
  function wkKey(n) { return "W" + String(n).padStart(2, "0"); }
  // every included assessment of the year for the class: [{wk, day, path, type, name, links}]
  function yearAssessments(c, as, quizzes, pw) {
    var out = [], A = window.AwsajAssess, T = (as && as.T) || {}, IU = (as && as.IU) || {}, UN = IU.units || {}, inc = c.assess;
    var add = function (e) { e.links = (e.links || []).filter(function (l) { return l.href; }); out.push(e); };
    var pg = (window.PACING || {}).grades && PACING.grades[c.grade];
    if (pg && typeof maGradePlan === "function" && A) {
      var LU = (IU.lesson_unit || {})[c.grade] || {}, pace = c.pace, plan = maGradePlan(pg, pace.toLowerCase(), LU, UN), byWk = {};
      plan.order.forEach(function (b) { plan.blocks[b].rows.forEach(function (r) { (byWk[r.wk] = byWk[r.wk] || []).push(r); }); });
      var at = function (b, j) { var r = plan.blocks[b].rows[j], L = byWk[r.wk] || [], W = weekInfo(r.wk); return { wk: r.wk, day: posDay(L.indexOf(r), L.length, W.days) }; };
      var formN = {};
      Object.keys(plan.unitInfo).forEach(function (id) {
        var I = plan.unitInfo[id], u = UN[id] || {}, nm = u.name || id, f = A.pick(((A.unitTests(T, id, pace)[0]) || {}).links || []);
        var s0 = at(I.first.b, I.first.j), s1 = at(I.end.b, I.end.j);
        if (inc.strand && u.strand_slug) {
          var k = formN[u.strand_slug] = (formN[u.strand_slug] || 0) + 1, F = k % 2 ? "A" : "B", sf = A.pick(A.strandTest(T, u.strand_slug));
          add({ wk: s0.wk, day: s0.day, path: "grade", type: "Strand assessment, Form " + F, name: (u.strand || u.strand_slug) + " (before Unit: " + nm + ")", order: 0,
            links: [{ label: "Print", href: sf[F] }, { label: "Key", href: sf[F + "Key"] }] });
        }
        if (inc.unit) {
          add({ wk: s0.wk, day: s0.day, path: "grade", type: "Unit pre-assessment · " + pace, name: nm, order: 1, links: [{ label: "Print", href: f.pre }, { label: "Key", href: f.preKey }] });
          add({ wk: s1.wk, day: s1.day, path: "grade", type: "Unit post-assessment · " + pace, name: nm, order: 3, links: [{ label: "Print", href: f.post }, { label: "Key", href: f.postKey }] });
        }
      });
      if (inc.ccss) (pg.weeks || []).forEach(function (w) {
        if (!w.exam || !w.exam.t) return;
        add({ wk: w.wk, day: weekInfo(w.wk).days - 1, path: "grade", type: "CCSS domain assessment", name: String(w.exam.n || "Domain assessment").replace(/^domain exam:?\s*/i, ""), order: 4,
          links: [{ label: "Print", href: "https://drive.google.com/file/d/" + w.exam.t[1] + "/view" }] });
      });
      if (inc.quiz) (quizzes || []).forEach(function (q) {
        if (q.quiz_of !== "unit" || q.grade !== c.grade || q.version !== pace.toLowerCase()) return;
        var wk = wkKey(q.week);
        add({ wk: wk, day: weekInfo(wk).days - 1, path: "grade", type: "Weekly quiz · " + pace, name: wk + ": " + ((UN[q.unit] || {}).name || q.unit), order: 2,
          links: [{ label: "Print", href: quizHref(q, false, true) }, { label: "Slides", href: quizHref(q, false, false) }] });
      });
    }
    // the Intervention pathway: from the start week, 2 rung lessons a week (rungWeek)
    var S = c.iv.strand && pw ? (pw.strands || []).find(function (x) { return x.id === c.iv.strand; }) : null, R = S ? S.rungs.find(function (r) { return r.grade === c.iv.rung; }) : null;
    if (R && A) {
      var p = c.iv.pace.toLowerCase(), nSteps = R.steps.filter(function (st) { return st.kind === "core" && (!st.pacings || st.pacings.indexOf(p) >= 0); }).length;
      var wks = weeks(), i0 = Math.max(0, wks.indexOf(c.iv.start || curWeek())), nW = Math.max(1, Math.ceil(nSteps / RUNG_PER_WEEK)), rn = gradeOf(R.grade).name + " Intervention";
      var wEnd = wks[Math.min(wks.length - 1, i0 + nW - 1)], rf = A.pick(A.rungTests(T, S.id, R.grade, S.name));
      if (inc.strand) { var sf2 = A.pick(A.strandTest(T, S.id)); add({ wk: wks[i0], day: 0, path: "intervention", type: "Strand assessment, Form A", name: S.name + " (where to start each student)", order: 0, links: [{ label: "Print", href: sf2.A }, { label: "Key", href: sf2.AKey }] }); }
      if (inc.intervention) {
        add({ wk: wks[i0], day: 0, path: "intervention", type: "Intervention pre-assessment", name: S.name + ", " + rn, order: 1, links: [{ label: "Print", href: rf.pre || rf.one }, { label: "Key", href: rf.preKey || rf.oneKey }] });
        add({ wk: wEnd, day: weekInfo(wEnd).days - 1, path: "intervention", type: "Intervention post-assessment", name: S.name + ", " + rn, order: 3, links: [{ label: "Print", href: rf.post || rf.one }, { label: "Key", href: rf.postKey || rf.oneKey }] });
      }
      if (inc.quiz) (quizzes || []).forEach(function (q) {
        if (q.quiz_of !== "rung" || q.strand !== S.id || q.grade !== R.grade || q.week > nW) return;
        var wk = wks[i0 + q.week - 1]; if (!wk) return;
        add({ wk: wk, day: weekInfo(wk).days - 1, path: "intervention", type: "Weekly quiz · " + c.iv.pace, name: rn + ", week " + q.week, order: 2,
          links: [{ label: "Print", href: quizHref(q, false, true) }, { label: "Slides", href: quizHref(q, false, false) }] });
      });
    }
    out.sort(function (a, b) { return a.wk < b.wk ? -1 : a.wk > b.wk ? 1 : a.day - b.day || (a.path === b.path ? 0 : a.path === "grade" ? -1 : 1) || a.order - b.order; });
    return out;
  }
  function AssessRow(props) {
    var e = props.e, D = dayOf(e.wk, e.day);
    return h("li", { className: "hm-arow" + (e.due ? " due" : ""), "data-assess-row": e.path + ":" + e.type, "data-day": D.label, "data-due": e.due ? 1 : undefined },
      h("b", { className: "hm-aday" }, e.due ? h("span", { className: "hm-due" }, "due") : null, e.due && e.wk !== props.wk ? "W" + parseInt(e.wk.slice(1), 10) + " " : "", D.label),
      h("span", { className: "hm-aname" }, h("small", null, (e.path === "intervention" ? "Intervention · " : "") + e.type), h("span", null, e.name)),
      h("span", { className: "hm-alinks" }, e.links.length ? e.links.map(function (l) { return h("a", { key: l.label, href: l.href, target: "_blank", rel: "noreferrer", "data-alink": l.label }, l.label); })
        : h("small", null, "not built yet")));
  }
  function useYear(c) {
    var as = useIU(), qz = useQuizzes(), pw = usePathways();
    if (!c) return null;
    var need = !!c.iv.strand;
    return as && qz && (!need || pw) ? yearAssessments(c, as, qz, pw) : null;
  }
  function WeekAssessments(props) {
    var c = props.c, w = props.w, all = useYear(c);
    if (!all) return h("p", { className: "hm-sub2" }, "Loading this week's assessments…");
    // each pathway's own week (where the teacher is); behind the calendar, what the calendar has reached shows as due
    var at = { grade: props.gW, intervention: props.iW }, P = { grade: props.gP, intervention: props.iP };
    var key = function (wk, d) { return wk + ":" + d; };
    var list = all.filter(function (e) { var W = at[e.path]; return W ? e.wk === W.wk : e.wk === w.wk; }).map(function (e) { return Object.assign({}, e); });
    all.forEach(function (e) {
      var W = at[e.path], p = P[e.path]; if (!W || !p || p.lag <= 0) return;
      var mine = key(W.wk, W.day), cal = key(w.wk, w.inWeek ? w.day : 0), here = key(e.wk, e.day);
      if (here > mine && here <= cal && e.wk !== W.wk) list.push(Object.assign({}, e, { due: true }));
      else if (e.wk === W.wk && here > mine && here <= cal) { var x = list.find(function (y) { return y.wk === e.wk && y.day === e.day && y.type === e.type && y.name === e.name; }); if (x) x.due = true; }
    });
    var on = ASSESS.filter(function (a) { return c.assess[a[0]]; }), hw = props.gW ? props.gW.wk : w.wk;
    return h("section", { className: "hm-assess", id: "maWeekAssess", "data-week": w.wk },
      h("div", { className: "hm-ahead" }, h("p", { className: "hm-k" }, "This week · Week " + parseInt(hw.slice(1), 10)), h("span", { className: "hm-sub2" }, "assessments for this class" + (hw !== w.wk ? " (calendar: Week " + parseInt(w.wk.slice(1), 10) + ")" : "")),
        h("button", { type: "button", className: "hm-link-btn", "data-act": "calendar", onClick: openCalendar }, "Assessment calendar")),
      list.length ? h("ul", null, list.sort(function (a, b) { return a.wk < b.wk ? -1 : a.wk > b.wk ? 1 : a.day - b.day || (a.order || 0) - (b.order || 0); }).map(function (e, i) { return h(AssessRow, { key: i, e: e, wk: hw }); }))
        : h("p", { className: "hm-sub2", "data-assess-none": 1 }, on.length ? "No assessments this week." : "No assessment types are switched on in My class."));
  }
  function Calendar(props) {
    var c = useClass(), all = useYear(c), ref = React.useRef(null), now = curWeek();
    React.useEffect(function () { var k = function (e) { if (e.key === "Escape") props.onClose(); }; document.addEventListener("keydown", k); return function () { document.removeEventListener("keydown", k); }; }, []);
    React.useEffect(function () { if (!all || !ref.current) return; var e = ref.current.querySelector("[data-cal-week=" + now + "]"); if (e) e.scrollIntoView({ block: "start" }); }, [!!all]);
    var wd = (window.PACING || {}).weekDates || {};
    var fmt = function (s) { var d = new Date(s + "T00:00:00"); return d.getDate() + " " + MONTHS[d.getMonth()].slice(0, 3); };
    return h("div", { id: "maCalendar", role: "dialog", "aria-modal": "true", "aria-label": "Assessment calendar", className: "hm-cal" },
      h("div", { className: "hm-ph" }, Ic("cal", 22), h("b", null, "Assessment calendar"),
        c ? h("span", { className: "hm-sub2", style: { margin: 0 } }, gradeOf(c.grade).name + " · " + c.pace + " pacing" + (c.iv.strand ? " · " + gradeOf(c.iv.rung).name + " Intervention, " + c.iv.pace : "")) : null,
        h("button", { type: "button", className: "hm-btn", "data-act": "printcal", onClick: function () { window.print(); } }, Ic("print", 20), "Print"),
        h("button", { type: "button", onClick: props.onClose, "aria-label": "Close", "data-close": 1, className: "hm-x" }, Ic("x"))),
      h("div", { className: "hm-calb", ref: ref }, !c ? h("p", null, "Set up your class first.") : !all ? h("p", { className: "hm-sub2" }, "Loading the year…")
        : weeks().map(function (k) {
          var L = all.filter(function (e) { return e.wk === k; }), W = wd[k] || {};
          return h("section", { key: k, className: "hm-calwk" + (k === now ? " now" : ""), "data-cal-week": k },
            h("div", { className: "hm-calrail" }, h("b", { className: "mono" }, k), h("small", null, (k === now ? "This week · " : "") + (W.start ? fmt(W.start) + " to " + fmt(W.end) : ""))),
            L.length ? h("ul", null, L.map(function (e, i) { return h(AssessRow, { key: i, e: e }); })) : h("p", { className: "hm-sub2" }, "No assessments"));
        })));
  }
  var calHost = null, calRoot = null;
  function openCalendar() {
    if (!calHost) { calHost = document.createElement("div"); calHost.id = "maCalHost"; document.body.appendChild(calHost); calRoot = ReactDOM.createRoot(calHost); }
    var back = document.activeElement; document.documentElement.classList.add("hm-cal-open");
    calRoot.render(h(Calendar, { onClose: close }));
    function close() { calRoot.render(null); document.documentElement.classList.remove("hm-cal-open"); try { if (back && back.focus) back.focus(); } catch (e) { } }
  }

  // ---------- Teach and Parts (Tim, 4 Dec, SPED_ELL_DECISIONS "Teach and Parts buttons"): on every lesson, Teach opens the
  // slides at once; Parts opens a pop-up: Warm-up, Lesson, Exit ticket, Homework, Practice and the day's Assessment, each
  // with Slides, PDF and Print. Paper parts come from lessons/papers/<slug>/parts.json (papers-in-player); a part that is
  // not there yet shows "coming".
  var PJ = {}, SEC = {};
  function slugOf(path) { return String(path || "").replace(/\/$/, "").split("/").pop(); }
  function partsJson(path) { var k = slugOf(path); if (!(k in PJ)) PJ[k] = fetch("lessons/papers/" + k + "/parts.json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); return PJ[k]; }
  // the slide number where each section starts (data-sec on the lesson's slides): {"Warm-up": 2, "Exit": 25, ...}
  function sections(path) {
    if (!(path in SEC)) SEC[path] = fetch(path + "index.html").then(function (r) { return r.ok ? r.text() : ""; }).then(function (t) {
      var out = {}, re = /data-sec="([^"]+)"/g, m, i = 0; while ((m = re.exec(t))) { i++; if (!(m[1] in out)) out[m[1]] = i; } return out; }).catch(function () { return {}; });
    return SEC[path];
  }
  function paperLink(src, print) { return "lessons/paper/?src=" + encodeURIComponent(src) + (print ? "&print=sheet.html" : ""); }
  function openUrl(u) { var w = window.open(u, "_blank"); if (!w) location.href = u; }
  function printPdf(u) {        // print a PDF without leaving the page (a hidden frame), or open it when the browser will not
    var f = document.createElement("iframe"); f.style.cssText = "position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0"; f.src = u;
    f.onload = function () { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { openUrl(u); } setTimeout(function () { f.remove(); }, 60000); };
    document.body.appendChild(f);
  }
  function packPart(L, part, print, support) {
    var P = window.AwsajPack; if (!P) return Promise.resolve();
    var tab = print ? null : window.open("", "_blank");
    return P.build([{ path: L.path, sheet: L.sheet, extra: L.extra, title: L.title }], [part], { open: false, support: !!support }).then(function (r) {
      if (!r.url) { if (tab) tab.close(); return r; }
      if (print) printPdf(r.url); else if (tab) tab.location.href = r.url; else openUrl(r.url);
      return r;
    });
  }
  // the school day a lesson falls on in its week, for the class (to find that day's assessments)
  function lessonDay(c, L, as, pw, ix) {
    if (!c || !L.wk) return -1; var w = { wk: L.wk }, list = [];
    if (L.kind !== "intervention" && (!L.grade || L.grade === c.grade)) list = gradeWeek(c, w, as);
    if (!list.some(function (x) { return x.path === L.path; }) && c.iv.strand && pw && ix) list = rungWeek(c, w, pw, ix).list;
    var i = list.findIndex(function (x) { return x.path === L.path; });
    return i < 0 ? -1 : posDay(i, list.length, weekInfo(L.wk).days);
  }
  function PartsDialog(props) {
    var L = props.L, c = useClass(), as = useIU(), pw = usePathways(), ix = useLessonIndex(), year = useYear(c);
    var st = React.useState(null), pj = st[0], setPj = st[1], sc = React.useState(null), secs = sc[0], setSecs = sc[1], bz = React.useState(""), busy = bz[0], setBusy = bz[1];
    var ref = React.useRef(null);
    React.useEffect(function () {
      partsJson(L.path).then(function (x) { setPj(x || {}); }); sections(L.path).then(setSecs);
      var k = function (e) { if (e.key === "Escape") props.onClose(); }; document.addEventListener("keydown", k);
      if (ref.current) { var b = ref.current.querySelector("[data-close]"); if (b) b.focus(); }
      return function () { document.removeEventListener("keydown", k); };
    }, []);
    var support = !!(c && (c.groups || []).indexOf("tier23") >= 0);
    var paper = function (key) { var pt = ((pj && pj.parts) || []).find(function (x) { return x.key === key; }); return pt && pt.levels ? pt.levels.core || "" : ""; };
    var slide = function (sec) { return secs && secs[sec] ? L.path + "#slide=" + secs[sec] + "&slides" : ""; };
    var act = function (id, label, fn) { return { id: id, label: label, fn: fn }; };
    var go = function (id, f) { if (busy) return; setBusy(id); Promise.resolve(f()).then(function () { setBusy(""); }, function () { setBusy(""); }); };
    var link = function (u) { return u ? function () { openUrl(u); } : null; };
    var rows = [];
    var wu = paper("warmup"), hw = paper("homework");
    rows.push({ k: "warmup", name: "Warm-up", sub: wu ? "The warm-up paper" : "The lesson's warm-up page",
      a: [act("slides", "Slides", wu ? link(paperLink(wu)) : link(slide("Warm-up") || L.path + "#slides")), act("pdf", "PDF", function () { return packPart(L, "warmup", false, support); }),
        act("print", "Print", wu ? link(paperLink(wu, true)) : function () { return packPart(L, "warmup", true, support); })] });
    rows.push({ k: "lesson", name: "Lesson", sub: "I Do, We Do, You Do", a: [act("slides", "Slides", link(L.path + "#slides")), act("pdf", "PDF", function () { return packPart(L, "sheet", false); }), act("print", "Print", function () { return packPart(L, "sheet", true); })] });
    rows.push({ k: "exit", name: "Exit ticket", sub: "The last check, one per student", a: [act("slides", "Slides", link(slide("Exit"))), act("pdf", "PDF", function () { return packPart(L, "exit", false); }), act("print", "Print", function () { return packPart(L, "exit", true); })] });
    rows.push({ k: "homework", name: "Homework", sub: hw ? "Core" + (support ? " and Support" : "") + ", to take home" : "To take home",
      a: hw ? [act("slides", "Slides", link(paperLink(hw))), act("pdf", "PDF", function () { return packPart(L, "homework", false, support); }), act("print", "Print", link(paperLink(hw, true)))] : null });
    var ex = L.extra || (L.path ? L.path + "extra.pdf" : "");
    rows.push({ k: "practice", name: "Practice", sub: "Extra Practice: more problems for early finishers or another day",
      a: L.extra ? [act("slides", "Slides", link(L.path + "#extra")), act("pdf", "PDF", link(ex)), act("print", "Print", function () { printPdf(ex); })] : null });
    var day = year ? lessonDay(c, L, as, pw, ix) : -1;
    (year && day >= 0 ? year.filter(function (e) { return e.wk === L.wk && e.day === day; }) : []).forEach(function (e, i) {
      var pr = (e.links.find(function (l) { return l.label === "Print"; }) || {}).href || "", sl = (e.links.find(function (l) { return l.label === "Slides"; }) || {}).href || "";
      var isQuiz = /^lessons\/paper\//.test(pr), A = window.AwsajAssess;
      if (!sl && pr && A && A.slidesHref) sl = A.slidesHref(pr);
      rows.push({ k: "assess" + i, name: "Assessment", sub: e.type + ": " + e.name,
        a: pr ? [act("slides", "Slides", link(sl)), act("pdf", "PDF", isQuiz ? null : link(pr)), act("print", "Print", isQuiz ? link(pr) : /\.pdf$/i.test(pr) ? function () { printPdf(pr); } : link(pr))] : null });
    });
    return h("div", { id: "maParts", ref: ref, role: "dialog", "aria-modal": "true", "aria-label": "Parts: " + L.title, className: "hm-parts" },
      h("div", { className: "hm-ph" }, Ic("sheet", 22), h("span", { className: "hm-pt" }, h("b", null, "Parts"), h("small", null, L.title)),
        window.AwsajStations ? h("button", { type: "button", className: "hm-btn", "data-act": "stations", onClick: function () { props.onClose(); AwsajStations.open(L); } }, Ic("group", 20), "Stations") : null,
        h("button", { type: "button", onClick: props.onClose, "aria-label": "Close", "data-close": 1, className: "hm-x" }, Ic("x"))),
      h("ul", { className: "hm-plist" }, rows.map(function (r) {
        return h("li", { key: r.k, "data-part-row": r.k },
          h("span", { className: "hm-pn" }, h("b", null, r.name), h("small", null, r.sub)),
          r.a ? r.a.map(function (x) {
            var id = r.k + ":" + x.id;
            return x.fn ? h("button", { key: x.id, type: "button", className: "hm-pb2" + (x.id === "slides" ? " pri" : ""), "data-part-act": x.id, disabled: !!busy, onClick: function () { go(id, x.fn); } }, busy === id ? "…" : x.label)
              : h("span", { key: x.id, className: "hm-coming" }, "coming");
          }) : h("span", { className: "hm-coming wide", "data-coming": 1 }, "coming"));
      })),
      pj == null ? h("p", { className: "hm-sub2", style: { padding: "0 20px" } }, "Checking the papers…") : null);
  }
  var partsHost = null, partsRoot = null, partsL = null;      // partsL: the lesson whose Parts are open (home/fulllink.js)
  function openParts(L) {
    if (!partsHost) { partsHost = document.createElement("div"); partsHost.id = "maPartsHost"; document.body.appendChild(partsHost); partsRoot = ReactDOM.createRoot(partsHost); }
    var back = document.activeElement; partsL = L;
    var close = function () { partsL = null; partsRoot.render(null); try { if (back && back.focus) back.focus(); } catch (e) { } };
    partsRoot.render(h(React.Fragment, null, h("div", { className: "hm-scrim", onClick: close }), h(PartsDialog, { key: L.path + "|" + Date.now(), L: L, onClose: close })));
    // a few lessons are listed with an extra practice PDF that is not built (lessons/index.json is older than the lesson,
    // whose problems all fit on the sheet): then Practice shows "coming" instead of a link that does not open
    if (L.extra && window.fetch) fetch(L.extra, { method: "HEAD" }).then(function (r) {
      if (!r.ok && partsL === L) { var L2 = Object.assign({}, L, { extra: "" }); partsL = L2; partsRoot.render(h(React.Fragment, null, h("div", { className: "hm-scrim", onClick: close }), h(PartsDialog, { key: L.path + "|x", L: L2, onClose: close }))); }
    }).catch(function () { });
  }
  // Teach + Parts for one lesson; big on the Today card, normal in lists (class ll-b, the lesson rows' buttons)
  function TeachParts(props) {
    var L = props.L, big = props.big;
    if (!L.path) return h("span", { className: big ? "hm-none" : "ll-none" }, "Not built yet");
    return h(React.Fragment, null,
      h("a", { className: big ? "hm-teach" : "ll-b pri", href: L.path + "#slides", target: "_blank", rel: "noreferrer", "data-open-lesson": L.path, "data-act": "teach", onClick: props.onTeach ? function () { props.onTeach(L); } : undefined, title: "Teach: the lesson slides, with pens, tools and teacher notes" }, Ic("play", big ? 26 : 18), "Teach"),
      h("button", { type: "button", className: big ? "hm-btn hm-partsbig" : "ll-b", "data-parts": L.path, "aria-haspopup": "dialog", title: "Parts: warm-up, lesson, exit ticket, homework, practice, assessment", onClick: function () { openParts(L); } }, Ic("sheet", big ? 22 : 18), "Parts"),
      big && window.AwsajStations ? h("button", { type: "button", className: "hm-btn hm-stations", "data-act": "stations", "aria-haspopup": "dialog", title: "Stations: lesson, small group instruction, independent practice, with the rotation and a timer", onClick: function () { AwsajStations.open(L); } }, Ic("group", 22), "Stations") : null);
  }

  window.AwsajHome = { switchGrade: switchGrade, load: load, save: save, clean: clean, toHash: toHash, fromHash: fromHash, link: link, openSetup: openSetup, useClass: useClass, PaceChip: PaceChip, ClassCard: ClassCard, Today: Today, when: when, gradeWeek: gradeWeek, rungWeek: rungWeek, dayLesson: dayLesson, yearAssessments: yearAssessments, loadQuizzes: loadQuizzes, openCalendar: openCalendar, openParts: openParts, partsLesson: function () { return partsL; }, TeachParts: TeachParts, gradeSeq: gradeSeq, ivSeq: ivSeq, place: place, taughtAt: taughtAt, groupPlan: groupPlan, PACES: PACES, ASSESS: ASSESS, GROUPS: GROUPS };
})();
