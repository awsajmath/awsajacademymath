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
    [new RegExp('/lessons/player/paper_matches/' + G + '\\.json$'), function () { return 'paper_matches'; }],
    [new RegExp('/lessons/steps-write/' + G + '\\.json$'), function () { return 'steps-write'; }],
    // assessments (lessons/_kit/publish.py bundle_files): the help of a folder's questions; a weekly quiz folder's question list and pages
    [new RegExp('/lessons/tests/help/([^/]+)\\.json$'), function () { return 'help'; }, 'help-'],
    [new RegExp('/lessons/tests/(quiz-[^/]+)/(items\\.json|(?!.*-key\\.html)[^/]+\\.html)$'), function (m) { return m[2]; }]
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
  // a lesson page's data on the live site (publish.py --stage + compress_lessons.py; the repo's pages stay plain):
  // window.LESSON = __awz("<base64>") gives the first object, Object.assign(window.LESSON, __awz(1)) the second.
  // Packed: the JSON's byte length (4 bytes), then raw deflate of a list of pieces: text, or [start, length] of earlier text.
  var rest = null;
  function unpackText(b64) {
    var s = atob(b64), b = new Uint8Array(s.length), i;
    for (i = 0; i < s.length; i++) b[i] = s.charCodeAt(i);
    var n = (b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)) >>> 0, t = '';
    JSON.parse(new TextDecoder('utf-8').decode(tinf_uncompress(b.subarray(4), new Uint8Array(n)))).forEach(function (p) {
      t += typeof p === 'string' ? p : t.substr(p[0], p[1]); });
    return t;
  }
  function unpack(b64) { return JSON.parse(unpackText(b64)); }
  // the slides of a lesson page on the live site: <script>__awzw("<base64>");</script> stands where they were and writes them
  // there while the page loads. window.awsajPageOf(html) puts them back in another lesson page's text; fetch() below does it by
  // itself, so code that fetches a lesson page gets its slides as before.
  // A student sheet, an Extra Practice page and an assessment page are packed the same way (1 Jan 2027), with a 1 after the text:
  // then this script and the decoder's own tag go away again, so the page holds exactly what the plain page holds.
  window.__awzw = function (z, own) {
    var s = own && document.currentScript, d = s && s.previousElementSibling;
    document.write(unpackText(z));
    if (s) { if (d && /databundles\.js\?v=3$/.test(d.src || '')) d.remove(); s.remove(); }
  };
  window.awsajPageOf = function (html) {
    return String(html || '').replace(/(?:<script src="[^"]*databundles\.js\?v=3"><\/script>)?<script>__awzw\("([^"]*)"(?:,1)?\);<\/script>/, function (m, z) { try { return unpackText(z); } catch (e) { return m; } });
  };
  window.__awz = function (z) {
    if (z === 1) { var r = rest; rest = null; return r; }
    var two = unpack(z); rest = two[1]; return two[0];
  };
  // the lesson data in another lesson page's text (packed or plain), or null: use this, not a pattern of your own
  window.awsajLessonOf = function (html) {
    html = String(html || '');
    try {
      var z = /<script>window\.LESSON = __awz\("([^"]*)"\);<\/script>/.exec(html);
      if (z) { var two = unpack(z[1]); return Object.assign(two[0], two[1]); }
    } catch (e) { return null; }
    var o = null;
    var a = /<script>window\.LESSON = (\{.*\});<\/script>/.exec(html), b = /<script>Object\.assign\(window\.LESSON, (\{.*\})\);<\/script>/.exec(html);
    try { if (a) o = JSON.parse(a[1]); } catch (e) { }
    try { if (b) o = Object.assign(o || {}, JSON.parse(b[1])); } catch (e) { }
    return o;
  };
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
      if (m) return { bundle: new URL(p.slice(0, m.index) + '/lessons/bundles/' + (RULES[i][2] || '') + m[1] + '.z', u.href).href, key: RULES[i][1](m) };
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
  var PAGE = new RegExp('/lessons/(?:' + G + '/(?:(?:index|sheet|extra)\\.html)?|tests/(?!quiz-).+\\.html)$');
  window.fetch = function (input, init) {
    try {
      var pu = new URL(typeof input === 'string' ? input : (input && input.url) || String(input), location.href);
      if (pu.origin === location.origin && PAGE.test(decodeURIComponent(pu.pathname)) && !(init && /^head$/i.test(init.method || '')))
        return real.apply(this, arguments).then(function (r) {
          return !r.ok ? r : r.text().then(function (h) {
            return new Response(window.awsajPageOf(h), { status: 200, headers: { 'Content-Type': 'text/html' } }); });
        });
      var t = match(typeof input === 'string' ? input : (input && input.url) || String(input)), args = arguments, self = this;
      if (t) return load(t.bundle).then(function (d) {
        if (d && Object.prototype.hasOwnProperty.call(d, t.key))
          return typeof d[t.key] === 'string' ? new Response(d[t.key], { status: 200, headers: { 'Content-Type': 'text/html' } })
            : new Response(JSON.stringify(d[t.key]), { status: 200, headers: { 'Content-Type': 'application/json' } });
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
  var ASSESS = [["strand", "Strand assessments", "At the start of each strand's first unit in a domain, Form A or Form B"], ["unit", "Unit assessments", "Pre-assessment on the first day, post-assessment on the last day"],
    ["intervention", "Step checks", "On the pathway: Before, After A and After B (only for students who missed After A)"], ["quiz", "Weekly quizzes", "One a week, for the pacing you teach (on the pathway: each review day)"],
    ["ccss", "Domain assessments", "At the end of each domain: Version A for everyone, Version B to retake"]];
  var GRADE_IDS = ["PK", "K", "G1", "G2", "G3", "G4", "G5"];
  // groups in the class: the lesson Guide shows the support lines for these (simplify-player reads awsaj_class.groups)
  var GROUPS = [["ell", "ELL", "English language learners"], ["tier23", "Tier 2-3", "Students who need more support (Tier 2 and Tier 3)"]];

  function get(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { } }
  // ---------- open on Today (Tim, 6 Dec): a new visit drops the page that was last open; runs before the app reads it
  (function () {
    var back = false, seen = false;
    try { back = sessionStorage.getItem("awsajBack") === "1"; sessionStorage.removeItem("awsajBack"); window.AwsajBackNav = back; seen = sessionStorage.getItem("awsajSeen") === "1"; sessionStorage.setItem("awsajSeen", "1"); } catch (e) { return; }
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
      try { history.replaceState(history.state, "", location.href.split("#")[0]); } catch (e) { }
      var tries = 0, t = setInterval(function () { if (window.ReactDOM && document.getElementById("maTop") || ++tries > 100) { clearInterval(t); if (window.ReactDOM) openSetup(); } }, 100);
      return;
    }
    var c = fromHash(location.hash); if (!c) return;
    try { history.replaceState(history.state, "", location.href.split("#")[0]); } catch (e) { }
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
        sec("Intervention pathway", "Add this after a unit's strand assessment, once you and the grade band teacher leaders have decided on an intervention group: the strand, the Grade Intervention level it starts on, the pacing and the week it starts. It can change every unit, and each grade you teach keeps its own. Leave the strand empty if you have no intervention group.",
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
    function close() { root.render(null); try { if (back && back.focus) back.focus({ preventScroll: true }); } catch (e) { } }
  }

  // ---------- the pacing chip on a lesson list (the pacing tabs are gone: the class's pacing, one tap to change)
  function PaceChip(props) {
    return h("div", { className: "hm-pacechip", "data-pace": props.pace },
      h("span", null, "pacing: ", h("b", null, props.pace), props.count != null ? h("span", { "data-pace-count": props.pace }, " · " + props.count + (props.count === 1 ? " lesson" : " lessons")) : null),
      h("button", { type: "button", "data-pace-change": 1, onClick: openSetup, title: "Change the pacing for my class" }, "change"));
  }

  // ---------- the home page: the class card (no setup yet: a short setup card)
  var lastGo = null;   // the page's navigation, for code outside Home's tree (AwsajHome.go)
  function ClassCard(props) {
    var c = useClass(); lastGo = props.onGo;
    var pd = React.useState(pending), p = pd[0], setP = pd[1], view = useHomeView();
    React.useEffect(function () { var f = function () { setP(pending); }; window.addEventListener("awsaj-setup-link", f); return function () { window.removeEventListener("awsaj-setup-link", f); }; }, []);
    var banner = p ? h("div", { className: "hm-banner", "data-setup-link": p.done ? "used" : "ask" }, Ic("info", 20),
      p.done ? h("span", null, h("b", null, "Setup restored from your link: "), gradeOf(p.c.grade).name + " · " + p.c.pace + " pacing.")
        : h("span", null, h("b", null, "This link has a different class setup: "), gradeOf(p.c.grade).name + " · " + p.c.pace + " pacing. Use it on this device?"),
      p.done ? h("button", { type: "button", className: "hm-btn", onClick: function () { pending = null; setP(null); } }, "OK")
        : h(React.Fragment, null, h("button", { type: "button", className: "hm-btn pri", "data-act": "uselink", onClick: function () { save(p.c); pending = null; setP(null); } }, "Use it"),
          h("button", { type: "button", className: "hm-btn", "data-act": "keepmine", onClick: function () { pending = null; setP(null); } }, "Keep mine"))) : null;
    // wave 2 (20 Dec): Your path + Current groups (or Today) on top, then both pathway panels (id maLessons) and the footer.
    // index.html's own lesson navigation steps aside (MaLessonNav reads AwsajHome.ownsLessons) and its poster below is hidden
    // by home.css (.hm2 ~ section); the poster's links live on in the panels and the footer
    // 22 Dec (Tim, mockup B): the pathway tiles are always on the first screen, under a glowing "Your groups today" row; the full
    // group cards are one tap away ("groups" view, HV below)
    return h(React.Fragment, null, h(HomeTop, { c: c, banner: banner, onGo: props.onGo, view: view }), view === "groups" ? null : h(Panels, { onGo: props.onGo }), h(Foot, { onGo: props.onGo }));
  }

  // ---------- Home's two views: "" = the groups row + both pathways (always first), "groups" = what each group needs today.
  // The browser's Back closes "groups"; coming Back from a lesson opened there returns there (sessionStorage), a new visit never does.
  var HVK = "awsajHomeView", HVE = "awsaj-home-view", hv = "";
  try { if (window.AwsajBackNav && sessionStorage.getItem(HVK) === "groups") hv = "groups"; else sessionStorage.removeItem(HVK); } catch (e) { }
  function setHomeView(v) {
    if (hv === v) return; hv = v;
    try { if (v) sessionStorage.setItem(HVK, v); else sessionStorage.removeItem(HVK); } catch (e) { }
    window.dispatchEvent(new Event(HVE));
  }
  // a groups entry left behind (Home pressed, or a reload) is wiped first, so Back always lands on the tiles
  function openGroupsView() { try { if (history.state && history.state.awsajHome) history.replaceState({ maRoute: null }, ""); history.pushState({ awsajHome: "groups", maRoute: null }, ""); } catch (e) { } setHomeView("groups"); window.scrollTo(0, 0); }
  function closeGroupsView() { if (history.state && history.state.awsajHome === "groups") history.back(); else setHomeView(""); window.scrollTo(0, 0); }
  window.addEventListener("popstate", function (e) { setHomeView(e.state && e.state.awsajHome === "groups" ? "groups" : ""); });
  window.addEventListener("awsaj-pathway", function () { setHomeView(""); });   // the top bar's pathway switch shows that panel
  document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest("[data-nav=home]")) setHomeView(""); }, true);
  function useHomeView() {
    var s = React.useState(hv);
    React.useEffect(function () { var f = function () { s[1](hv); }; window.addEventListener(HVE, f); f(); return function () { window.removeEventListener(HVE, f); }; }, []);
    return s[0];
  }

  // (the old "Welcome! Sign up in 10 seconds" card, QuickStart, gave way to step 1 of Your path: BigPath below, wave 2)

  // ---------- Today + This week (Tim, 4 Dec, Simplify 1): today's lesson for each pathway the class has, one big Teach button
  var DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function iso(d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function dayName(s) { var d = new Date(s + "T00:00:00"); return DAYS[d.getDay()] + " " + d.getDate() + " " + MONTHS[d.getMonth()]; }
  // where today falls in the pacing calendar: the week (trkCurrentWeek, as the lesson list's "This week"), the school day in it
  function when() {
    var wd = (window.PACING || {}).weekDates || {}, w = curWeek(), W = wd[w] || {}, t = iso(new Date());
    var days = W.days || 5, inWeek = W.start && W.start <= t && t <= W.end;
    var d = inWeek ? Math.round((new Date(t + "T00:00:00") - new Date(W.start + "T00:00:00")) / 864e5) - (W.off || []).filter(function (x) { return x < t; }).length : 0;   // off: closed days inside the week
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
        var bits = []; if (r.id) bits.push("Unit: " + ((UN[r.id] || {}).name || r.id)); if (st.rv && r.why !== "New lesson") bits.push("Review"); if (u.n) bits.push(u.n);
        out.push({ st: st, d: typeof maStepDay === "function" ? maStepDay(c.grade, c.pace, w.wk, st.si, weekInfo(w.wk).days) : -1, kind: "grade", wk: w.wk, grade: c.grade, title: st.n, sub: bits, unitName: r.id ? (UN[r.id] || {}).name || "" : "", path: cl ? cl.path : "", sheet: cl ? cl.sheet : "", extra: cl ? cl.extra : "", why: r.other ? r.why : st.rv ? "Review" : "", other: !!r.other, unit: r.id || "", block: b });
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
    var p = c.iv.pace.toLowerCase(), steps = R.steps.filter(function (st) { return st.short; });
    var wks = weeks(), n = Math.max(1, wks.indexOf(w.wk) - Math.max(0, wks.indexOf(c.iv.start || w.wk)) + 1);
    var list = steps.slice((n - 1) * RUNG_PER_WEEK, n * RUNG_PER_WEEK).map(function (st) {
      var L = (st.lessons || []).map(function (id) { return ix[id]; }).filter(Boolean)[0] || {};
      return { wk: w.wk, kind: "intervention", grade: c.iv.rung, title: st.title, sub: [st.unit_name ? "Unit: " + st.unit_name : ""].filter(Boolean), path: L.path || "", sheet: L.sheet || "", extra: L.extra || "", step: st.step };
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
    if (ix.length) { var wl = ix.map(function (i) { return seq[i]; });
      if (!wl.some(function (e) { return e.d != null && e.d >= 0; })) return ix[dayLesson(ix.length, w)];
      var k0 = lessonOnDay(wl, w.day, w.days); if (k0 >= 0) return ix[k0];   // after the week's last lesson: the next week's first
    }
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
    var list = props.list, w = props.w, pk = usePick(props.id, w.today), auto = props.idx != null ? props.idx : list.some(function (e) { return e.d != null && e.d >= 0; }) ? (function (k) { return k < 0 ? list.length - 1 : k; })(lessonOnDay(list, w.day, w.days)) : dayLesson(list.length, w);
    var i = pk[0] != null && pk[0] < list.length ? pk[0] : auto, L = list[i];
    return h("article", { className: "hm-today", "data-today": props.id, "data-week": w.wk },
      h("div", { className: "hm-big" + (props.group ? " named" : ""), style: { background: props.color, color: props.tone } }, h("span", { "data-group-name": props.group ? props.group.name : undefined }, props.group ? props.group.name : props.big), h("small", null, props.group ? "Instructional group" : props.bigSub)),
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
          props.year ? (function () { var d = dIx(list[i], i, list.length, w.days), A = props.year.filter(function (e) { return e.wk === w.wk && e.day === d && e.path === props.id; }), isT = w.inWeek && d === w.day;
            return A.length ? h("div", { className: "hm-todayas", "data-today-assess": props.id }, h("p", { className: "hm-k" }, "Assessment" + (A.length > 1 ? "s" : "") + (isT ? " today" : " on this day")),
              h("ul", null, A.map(function (e, k) { return h(AssessRow, { key: k, e: e, group: props.group, noPath: true }); }))) : null; })() : null)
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
          }), (props.year || []).filter(function (e) { return e.kind === "quiz" && e.path === props.id && e.wk === w.wk; }).map(function (e, k) {
            var pr = (e.links[0] || {}).href, D = dayOf(e.wk, e.day), on = givenBy(e.key).length;
            // the weekly quiz sits with the lessons (v4): a chip like a lesson chip, marked by the black circled Q, never by colour alone
            return h("div", { key: "q" + k, className: "hm-chipw hm-qchip", "data-week-quiz": e.key },
              pr ? h("a", { className: "hm-chip", href: pr, target: "_blank", rel: "noreferrer", title: e.name + " (" + e.type + ")" }, h(QBadge), props.id === "intervention" ? "Review day · " : "", h("b", null, "Weekly quiz"), (e.topic ? ": " + e.topic : "") + " · " + D.label, on ? " ✓" : "")
                : h("span", { className: "hm-chip" }, h(QBadge), h("b", null, "Weekly quiz"), " · " + D.label + " · not built yet"));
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
  function lessonDate(e) { var W = weekInfo(e.wk); if (!W.start) return ""; return dateAt(W, dIx(e, e.j, e.n, W.days)); }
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
    var g = gradeOf(c.grade), hr = new Date().getHours(), tick = useProgressTick(), grpG = c.teach === "iv" ? null : groupFor(c, "grade"), grpI = c.iv.strand ? groupFor(c, "intervention") : null;
    var gNames = [grpG, grpI].filter(function (x, i, a) { return x && a.findIndex(function (y) { return y && y.id === x.id; }) === i; }).map(function (x) { return x.name; });
    var gS = as ? gradeSeq(c, as) : null, iS = c.iv.strand && pw && ix ? ivSeq(c, pw, ix) : null;
    var gP = gS ? place(gS, c.taught.grade, w) : null, iP = iS ? place(iS, c.taught.iv, w) : null;
    React.useEffect(function () { if (ix && gS) checkTaught(ix, { grade: gS, iv: iS }); }, [!!ix, !!gS, !!iS]);
    // the teacher's week on a pathway: the lessons of the week of Today's lesson
    var wkOf = function (P) { var e = P.seq[Math.min(P.next, P.seq.length - 1)]; if (!e) return null; var W = weekInfo(e.wk);
      return { wk: e.wk, days: W.days, day: dIx(e, e.j, e.n, W.days), today: w.today, inWeek: w.inWeek && e.wk === w.wk, list: P.seq.filter(function (x) { return x.wk === e.wk; }), idx: P.next < P.seq.length ? e.j : null,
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
        h("p", { className: "hm-classline" }, gNames.length ? h("span", null, w.head + " · Week " + parseInt(w.wk.slice(1), 10) + " · My instructional group" + (gNames.length > 1 ? "s" : "") + ": ", gNames.map(function (n, k) { return h(React.Fragment, { key: k }, k ? " and " : "", h("b", null, n)); }))
          : h("span", null, w.head + " · Week " + parseInt(w.wk.slice(1), 10) + " · My class: ", h("b", null, g.name), " · " + c.pace + " pacing"),
          h("button", { type: "button", className: "hm-link-btn", "data-act": "setup", onClick: openSetup }, "change"))),
      c.teach === "group" && gW && gS ? h(GroupLine, { c: c, as: as, seq: gS, L: gS[gP.next] || null }) : null,
      c.teach === "iv" ? null : gl == null ? h("p", { className: "hm-sub2" }, "Loading today's lesson…")
        : h(TodayCard, { id: "grade", group: grpG, w: gW || w, marked: !!(gP && gP.marked), idx: gW ? gW.idx : null, calJ: gW ? gW.calJ : null, year: year, list: gl,
          track: gP ? h(Track, { id: "grade", P: gP, pace: c.pace, seqFor: function (p) { return gradeSeq(c, as, p); }, onPace: function (v) { setPace("grade", v); }, onJump: function () { jump("grade", gP); } }) : null,
          onTaught: function (L) { setTaught("grade", tOf(L)); }, onTeach: function (L) { noteTeach("grade", L); }, big: short(c.grade), bigSub: "My class", color: g.color, tone: g.tone, kicker: "Grade level pathway", pills: [g.name, c.pace + " pacing"],
          onChoose: function () { choose(c.grade); }, empty: "No lessons on this pacing this week.", extra: function (L, list) { return h(PrintPack, { id: "grade", L: L, list: list }); }, after: props.after && props.after.grade }),
      c.iv.strand ? (iv == null ? h("p", { className: "hm-sub2" }, "Loading the intervention lesson…")
        : h(TodayCard, { id: "intervention", group: grpI, w: iW || w, marked: !!(iP && iP.marked), idx: iW ? iW.idx : null, calJ: iW ? iW.calJ : null, year: year, list: iv.list,
          track: iP ? h(Track, { id: "intervention", P: iP, pace: c.iv.pace, anyWeek: true, seqFor: function (p) { return ivSeq(c, pw, ix, p); }, onPace: function (v) { setPace("iv", v); }, onJump: function () { jump("iv", iP); } }) : null,
          onTaught: function (L) { setTaught("iv", tOf(L)); }, onTeach: function (L) { noteTeach("iv", L); }, big: short(c.iv.rung), bigSub: "Intervention", color: "#6B4FBB", tone: "#fff", kicker: "Intervention pathway · " + (iv.strand || ""),
          pills: [(iv.rung || "") + " Intervention", c.iv.pace + " pacing", "Intervention week " + iv.n + (iv.of ? " of " + iv.of : "")], onChoose: chooseIv,
          empty: iv.of && iv.n > iv.of ? "This level's lessons are done. Give the post-assessment, then choose the next Grade Intervention level in My class." : "No lessons at this level yet.",
          extra: function (L, list) { return h(PrintPack, { id: "intervention", L: L, list: list }); }, after: props.after && props.after.intervention })) : null,
      h(WeekAssessments, { c: c, w: w, gW: gW, iW: iW, gP: gP, iP: iP }));
  }

  // ---------- Assessments (Tim, 4 Dec, Simplify 5; rebuilt 13 Dec, v4): by day, only the types the class includes; the name,
  // the type in small gray, the CCSS codes, Print plus Key, and "Mark given". Files come from lessons/tests/assess.js
  // (index.json, weekly-quizzes.json, domain-exams.json): one PDF per weekly quiz (Tim, 13 Dec).
  function loadQuizzes() { var A = window.AwsajAssess; return A ? A.load("").then(function (x) { return ((x && x.W) || {}).quizzes || []; }) : Promise.resolve([]); }
  var SHORT_DAY = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  function weekInfo(wkKey) { var W = ((window.PACING || {}).weekDates || {})[wkKey] || {}; return { start: W.start, days: W.days || 5, off: W.off || [] }; }
  // the date of school day d of a week: the closed days inside the week (off, as Tue 9 Feb 2027) are not counted
  function dateAt(W, d) { var x = new Date(W.start + "T00:00:00"); for (var i = 0; ; x.setDate(x.getDate() + 1)) { if (W.off.indexOf(iso(x)) >= 0) continue; if (i++ >= d) return iso(x); } }
  function dayOf(wkKey, d) { var W = weekInfo(wkKey); if (!W.start) return { d: d, label: "Day " + (d + 1) }; var s = dateAt(W, d), x = new Date(s + "T00:00:00"); return { d: d, label: SHORT_DAY[x.getDay()], date: s }; }
  // the school day a lesson falls on: lesson pos of n, spread over the week's days (the inverse of dayLesson)
  function posDay(pos, n, days) { return n ? Math.min(days - 1, Math.ceil(pos * days / n)) : 0; }
  // the school day of lesson e (j of n in its week): its own step's day on the pacing when known (Tim, 17 Dec: assessments
  // take their own day, so lessons are not spread over them; index.html maStepDay), else spread over the week
  function dIx(e, j, n, days) { return e && e.d != null && e.d >= 0 ? Math.min(days - 1, e.d) : posDay(j, n, days); }
  // the lesson for school day d of a week's list: the one on that day, else the next one (a day with an assessment), else -1
  function lessonOnDay(list, d, days) { var k = -1; list.forEach(function (e, i) { if (k < 0 && dIx(e, i, list.length, days) >= d) k = i; }); return k; }
  function wkKey(n) { return "W" + String(n).padStart(2, "0"); }
  // ---------- the rebuilt assessments (Tim, 13 Dec, v4 approved: handoff/mockups/decisions/4-daily-panel-assessments-before-after-v4.png;
  // decisions in handoff/mockups/assess-wiring/README.md). Grade level: the CCSS domain assessment (pre on day 1 of the domain,
  // post at its end), the unit pre-assessment (first day of the unit, day 2 when the domain pre is on day 1) and post-assessment
  // (last day), the weekly quiz (last day of each week), the placement check once per strand (the first unit of the strand).
  // Pathway: the placement check at the start, the step check Before (first day), a weekly quiz on each review day, After A
  // (last day) and After B (only for students who missed After A). Results stay on paper: the site keeps only "Given", per
  // instructional group, in the class Progress store (window.AwsajProgress: give / isGiven; keys as home/progress.js).
  // A file that is not built yet shows "not built yet".
  var WQ_LESSONS = 3;       // a pathway review-day quiz covers 3 new lessons
  // every included assessment of the year: [{wk, day, path, kind, type, name, links, key, ccss | src, order}]
  function yearAssessments(c, as, quizzes, pw) {
    var out = [], A = window.AwsajAssess, T = (as && as.T) || {}, IU = (as && as.IU) || {}, UN = IU.units || {}, W = (as && as.W) || {}, D = (as && as.D) || {}, inc = c.assess;
    var add = function (e) { e.links = (e.links || []).filter(function (l) { return l.href; });
      // one assessment step in the pacing can be found from two blocks (G4's Geometry strand assessment): list it once
      if (e.key && out.some(function (o) { return o.key === e.key && o.wk === e.wk && o.day === e.day && o.path === e.path; })) return;
      out.push(e); };
    var lk = function (a, b, c2, d) { return [{ label: a, href: b }, { label: c2, href: d }]; };
    var pg = (window.PACING || {}).grades && PACING.grades[c.grade];
    if (pg && typeof maGradePlan === "function" && A) {
      var LU = (IU.lesson_unit || {})[c.grade] || {}, pace = c.pace, plan = maGradePlan(pg, pace.toLowerCase(), LU, UN), byWk = {};
      plan.order.forEach(function (b) { plan.blocks[b].rows.forEach(function (r) { (byWk[r.wk] = byWk[r.wk] || []).push(r); }); });
      var at = function (b, j) { var r = plan.blocks[b].rows[j], L = byWk[r.wk] || [], W0 = weekInfo(r.wk), sd = typeof maStepDay === "function" && r.st ? maStepDay(c.grade, pace, r.wk, r.st.si, W0.days) : -1;
        return { wk: r.wk, day: sd >= 0 ? sd : posDay(L.indexOf(r), L.length, W0.days) }; };
      // Tim, 17 Dec: each assessment on its own step in the pacing (index.html maBlockTests); null when the pacing has none
      var TA = {}; if (typeof maBlockTests === "function") plan.order.forEach(function (b) { var t = maBlockTests(pg, c.grade, pace, b, plan.blocks[b].main || []); Object.keys(t).forEach(function (k) { TA[k === "exam" ? "exam:" + b : k.indexOf("strand:") === 0 ? k + "@" + b : k] = t[k]; }); });
      var tAt = function (k) { var a = TA[k]; return a ? { wk: a.wk, day: maStepDay(c.grade, pace, a.wk, a.si, weekInfo(a.wk).days) } : null; };
      // the CCSS domain assessments: pre on the first day of the domain's first block, post on the last day of the block with its exam
      var preAt = {}, doms = {}, sDay = {};
      plan.order.forEach(function (b) { var u = plan.blocks[b].u; if (u.kind === "domain" && u.dom) (doms[u.dom] = doms[u.dom] || []).push(b); });
      Object.keys(doms).forEach(function (dom) {
        var bs = doms[dom].filter(function (b) { return plan.blocks[b].rows.length; }); if (!bs.length) return;
        var ex = A.domainExam ? A.domainExam(D, c.grade, dom) : null, b0 = bs[0], bE = bs.filter(function (b) { return typeof maBlockExam === "function" && maBlockExam(pg, plan.blocks[b].u); })[0] || bs[bs.length - 1];
        var nm = (ex && ex.name) || (typeof DOMAINS !== "undefined" && (DOMAINS[dom] || {}).name) || dom, p0 = at(b0, 0), rE = plan.blocks[bE].rows, p1 = at(bE, rE.length - 1);
        // the domain assessment on its own day in the pacing (as My Teaching and the strand pages: teaching.js examDay);
        // without one, the block's last school day
        var lwE = rE.length ? rE[rE.length - 1].wk : p1.wk; p1 = tAt("exam:" + bE) || { wk: lwE, day: weekInfo(lwE).days - 1 };
        preAt[b0] = 1;
        // Tim, 17 Dec: day 1 of the domain = the strand assessment of each strand the domain teaches; the domain assessment at the end
        // Tim, 17 Dec (card): each strand's placement test at the start of its first unit in the domain; the domain assessment at the end
        if (inc.strand) { var seen = {};
          bs.forEach(function (b) { plan.blocks[b].rows.forEach(function (r, j) { var u = r.other || !r.id ? {} : UN[r.id] || {}, sl = u.strand_slug; if (!sl || seen[sl]) return; seen[sl] = 1;
            var sf = A.pick(A.strandTest(T, sl)), p = tAt("strand:" + sl + "@" + b) || at(b, j); if (plan.unitInfo[r.id] && plan.unitInfo[r.id].first.b === b && plan.unitInfo[r.id].first.j === j) sDay[r.id] = 1;
            add({ wk: p.wk, day: p.day, path: "grade", kind: "placement", type: "Strand assessment · start of the unit · Form A or Form B", name: u.strand || sl, order: 0, key: "strand:" + sl,
              links: [{ label: "Form A", href: sf.A }, { label: "Form B", href: sf.B }, { label: "Key A", href: sf.AKey }, { label: "Key B", href: sf.BKey }] }); }); }); }
        if (!inc.ccss) return;
        add({ wk: p1.wk, day: p1.day, path: "grade", kind: "exam", type: "Domain assessment · end of the domain · Version A for everyone, Version B to retake", name: nm, order: 5, key: "exam:" + c.grade + ":" + bE, ccss: ex ? ex.ccss : [],
          links: ex ? [{ label: "Version A", href: ex.pre }, { label: "Key A", href: ex.preKey }, { label: "Version B", href: ex.post }, { label: "Key B", href: ex.postKey }] : [],
          min: ex && ex.min ? [{ label: "Version A", href: ex.min.A }, { label: "Key A", href: ex.min.AKey }, { label: "Version B", href: ex.min.B }, { label: "Key B", href: ex.min.BKey }] : null });
      });
      Object.keys(plan.unitInfo).sort(function (x, y) { var X = plan.unitInfo[x].first, Y = plan.unitInfo[y].first; return X.wk < Y.wk ? -1 : X.wk > Y.wk ? 1 : plan.order.indexOf(X.b) - plan.order.indexOf(Y.b) || X.j - Y.j; }).forEach(function (id) {
        var I = plan.unitInfo[id], u = UN[id] || {}, nm = u.name || id, f = A.pick(((A.unitTests(T, id, pace)[0]) || {}).links || []);
        var day2 = sDay[id] && plan.blocks[I.first.b].rows.length > I.first.j + 1;    // the strand assessment is on the unit's first day
        var s0 = at(I.first.b, I.first.j), s0b = day2 ? at(I.first.b, I.first.j + 1) : s0, s1 = at(I.end.b, I.end.j);
        if (s0b.wk === s0.wk && s0b.day === s0.day && day2) s0b = { wk: s0.wk, day: Math.min(weekInfo(s0.wk).days - 1, s0.day + 1) };
        s0b = tAt("upre:" + id) || s0b;
        // Tim, 23 Dec (S01 B): the domain assessment on the domain's last day takes the place of the unit assessment there
        var xE = TA["exam:" + I.end.b], noPost = !tAt("upost:" + id) && xE && xE.wk === s1.wk;
        s1 = tAt("upost:" + id) || s1;
        if (inc.unit) {
          add({ wk: s0b.wk, day: s0b.day, path: "grade", kind: "unit", type: "Unit pre-assessment · " + pace + " · first day of the unit", name: "Unit: " + nm, order: 2, key: "upre:" + id, src: f.pre, links: lk("Print", f.pre, "Key", f.preKey) });
          if (!noPost) add({ wk: s1.wk, day: s1.day, path: "grade", kind: "unit", type: "Unit post-assessment · " + pace + " · last day of the unit", name: "Unit: " + nm, order: 4, key: "upost:" + id, src: f.post, links: lk("Print", f.post, "Key", f.postKey) });
        }
      });
      if (inc.quiz && A.weeklyQuiz) Object.keys(byWk).sort().forEach(function (wk) {
        if (byWk[wk].length && byWk[wk].every(function (l) { return l.st && l.st.rv && l.st.on != null; })) return;   // a week that only repeats lessons (PK4, W15) has no quiz
        var q = A.weeklyQuiz(W, c.grade, pace, parseInt(wk.slice(1), 10));
        if (!q && W && (W.quizzes || []).length) return;   // no quiz was made for this week
        add({ wk: wk, day: weekInfo(wk).days - 1, path: "grade", kind: "quiz", type: "Weekly quiz · " + pace, name: "Week " + parseInt(wk.slice(1), 10) + " quiz" + (q && q.topic ? ": " + q.topic : ""), topic: q ? q.topic : "", order: 3, key: "wq:" + c.grade + ":" + wk,
          ccss: q ? q.ccss : [], links: q ? lk("Print", q.paper, "Key", q.key) : [] });
      });
    }
    // the pathway (Intervention): from the start week, RUNG_PER_WEEK lessons a week (rungWeek)
    var S = c.iv.strand && pw ? (pw.strands || []).find(function (x) { return x.id === c.iv.strand; }) : null, R = S ? S.rungs.find(function (r) { return r.grade === c.iv.rung; }) : null;
    if (R && A) {
      var p = c.iv.pace.toLowerCase(), nSteps = R.steps.filter(function (st) { return st.short; }).length;
      var wks = weeks(), i0 = Math.max(0, wks.indexOf(c.iv.start || curWeek())), nW = Math.max(1, Math.ceil(nSteps / RUNG_PER_WEEK)), gn = gradeOf(R.grade).name;
      var wEnd = wks[Math.min(wks.length - 1, i0 + nW - 1)], wB = wks[Math.min(wks.length - 1, i0 + nW)];
      if (inc.strand) { var sf2 = A.pick(A.strandTest(T, S.id));
        add({ wk: wks[i0], day: 0, path: "intervention", kind: "placement", type: "Strand assessment · once per strand · Form A or Form B", name: S.name + " (where each student starts)", order: 0, key: "strand:" + S.id,
          links: [{ label: "Form A", href: sf2.A }, { label: "Form B", href: sf2.B }, { label: "Key A", href: sf2.AKey }, { label: "Key B", href: sf2.BKey }] });
        // Tim, 25 Dec ("Both tests"): the strand retest (Form B), on the school day before the grade's domain assessment that ends this work
        var ex2 = out.filter(function (e) { return e.kind === "exam" && e.wk >= wks[i0]; }).sort(function (a, b) { return a.wk < b.wk ? -1 : a.wk > b.wk ? 1 : a.day - b.day; })[0];
        if (ex2) { var w2 = ex2.wk, d2 = ex2.day - 1; if (d2 < 0) { var j2 = wks.indexOf(w2) - 1; while (j2 >= 0 && !(weekInfo(wks[j2]).days > 0)) j2--; if (j2 >= 0) { w2 = wks[j2]; d2 = weekInfo(w2).days - 1; } else d2 = 0; }
          add({ wk: w2, day: d2, path: "intervention", kind: "placement", type: "Strand retest · Form B · the school day before the domain assessment", name: S.name + " (growth)", order: 4.8, key: "strand2:" + S.id + ":" + ex2.key,
            links: [{ label: "Form B", href: sf2.B }, { label: "Key B", href: sf2.BKey }] }); } }
      if (inc.intervention) {
        var parts = A.stepChecks ? A.stepChecks(T, S.id, R.grade) : [];
        if (!parts.length) parts = [{ slug: S.id, name: S.name }];
        parts.forEach(function (P0, k) {
          var two = parts.length > 1, nm = (two ? "Part " + (k + 1) + ": " + P0.name + " · " : "") + S.name + ", " + gn, ky = ":" + P0.slug + ":" + R.grade;
          add({ wk: wks[i0], day: 0, path: "intervention", kind: "step", type: "Step check · Before · " + gn + " · first day", name: nm, order: 1 + k / 10, key: "pre" + ky, src: P0.before, items: P0.items, links: lk("Print", P0.before, "Key", P0.beforeKey) });
          add({ wk: wEnd, day: weekInfo(wEnd).days - 1, path: "intervention", kind: "step", type: "Step check · After A · " + gn + " · last day", name: nm, order: 4 + k / 10, key: "post" + ky, src: P0.afterA, items: P0.items, links: lk("Print", P0.afterA, "Key", P0.afterAKey) });
          add({ wk: wB, day: wB === wEnd ? weekInfo(wEnd).days - 1 : 0, path: "intervention", kind: "step", afterB: true, type: "Step check · After B · " + gn + " · only for students who missed After A", name: nm, order: 4.5 + k / 10, key: "postb" + ky, src: P0.afterB, items: P0.items, links: lk("Print", P0.afterB, "Key", P0.afterBKey) });
        });
      }
      if (inc.quiz && A.pathQuizzes) A.pathQuizzes(W, S.id, R.grade).forEach(function (q) {
        var wk = wks[i0 + Math.min(nW - 1, Math.floor((q.week * WQ_LESSONS - 1) / RUNG_PER_WEEK))]; if (!wk) return;
        add({ wk: wk, day: weekInfo(wk).days - 1, path: "intervention", kind: "quiz", type: "Weekly quiz · Pathway · review day", name: gn + ", week " + q.week + " quiz" + (q.topic ? ": " + q.topic : ""), topic: q.topic, order: 3, key: "quiz:" + S.id + ":" + R.grade + ":" + q.week,
          ccss: q.ccss, links: lk("Print", q.paper, "Key", q.key) });
      });
    }
    out.sort(function (a, b) { return a.wk < b.wk ? -1 : a.wk > b.wk ? 1 : a.day - b.day || (a.path === b.path ? 0 : a.path === "grade" ? -1 : 1) || a.order - b.order; });
    return out;
  }
  // the instructional groups (class Progress store) and "Given"
  function AP() { return window.AwsajProgress || null; }
  function groupsAll() { var P = AP(); try { return P ? P.classes() || [] : []; } catch (e) { return []; } }
  function picksOf(g) { var P = AP(); try { return P && P.picks ? P.picks(g.id) : {}; } catch (e) { return {}; } }
  // the instructional group that works on this pathway: the grade (grade level) or the strand (pathway); the open group first
  function groupFor(c, path) {
    var L = groupsAll(), P = AP(), cur = P && P.current ? P.current() : null;
    var fit = L.filter(function (g) { var k = picksOf(g); return path === "intervention" ? (k.strands || []).indexOf(c.iv.strand) >= 0 : k.grade === c.grade; });
    return fit.find(function (g) { return g.id === cur; }) || fit[0] || null;
  }
  function givenBy(key) { var P = AP(); if (!P || !key || typeof P.isGiven !== "function") return []; return groupsAll().filter(function (g) { try { return P.isGiven(g.id, key); } catch (e) { return false; } }); }
  function useProgressTick() { var s = React.useState(0); React.useEffect(function () { var f = function () { s[1](function (n) { return n + 1; }); }; window.addEventListener("awsaj-progress-change", f); return function () { window.removeEventListener("awsaj-progress-change", f); }; }, []); return s[0]; }
  var CCQ = {};
  function useCcss(e) {
    var A = window.AwsajAssess, k = e.src || "";
    var s = React.useState(function () { return e.ccss || (k && CCQ[k]) || null; });
    React.useEffect(function () { var on = true; if (e.ccss || !k || !A || !A.ccssOf) return; A.ccssOf(k, e.items).then(function (L) { CCQ[k] = L; if (on) s[1](L); }); return function () { on = false; }; }, [k]);
    return e.ccss || s[0] || [];
  }
  function QBadge() { return h("i", { className: "hm-q", "aria-hidden": "true" }, "Q"); }
  // "Mark given" (like "Mark taught"): "Given for which instructional group?", tick one or more, Save
  function GiveBox(props) {
    var e = props.e, P = AP(), o = React.useState(false), open = o[0], setOpen = o[1], L = groupsAll(), on = givenBy(e.key);
    var ck = React.useState({}), pick = ck[0], setPick = ck[1], bz = React.useState(""), msg = bz[0], setMsg = bz[1];
    useProgressTick();
    if (!P || typeof P.give !== "function" || !e.key) return null;
    var mine = props.group, start = function () { var d = {}; L.forEach(function (g) { d[g.id] = on.length ? on.some(function (x) { return x.id === g.id; }) : !!(mine && g.id === mine.id) || (!mine && L.length === 1); }); setPick(d); setMsg(""); setOpen(true); };
    var save = function () { var jobs = L.filter(function (g) { return !!pick[g.id] !== on.some(function (x) { return x.id === g.id; }); }).map(function (g) { return P.give(g.id, e.key, !!pick[g.id]); });
      Promise.all(jobs).then(function () { setOpen(false); }, function () { setMsg("Could not save. Please try again."); }); };
    var cur = P.current ? P.current() : null;
    return h(React.Fragment, null,
      on.length ? h("button", { type: "button", className: "hm-given on", "data-give": e.key, "aria-pressed": true, "aria-expanded": open, onClick: function () { open ? setOpen(false) : start(); }, title: "Given. Tap to undo or change the group" },
          "Given ✓", on.map(function (g) { return h("span", { key: g.id, className: "hm-gname" }, g.name); }))
        : h("button", { type: "button", className: "hm-given", "data-give": e.key, "aria-pressed": false, "aria-expanded": open, onClick: function () { open ? setOpen(false) : start(); } }, "Mark given"),
      open ? h("div", { className: "hm-givebox", "data-give-box": e.key, role: "group", "aria-label": "Given for which instructional group?" },
        L.length ? h(React.Fragment, null,
          h("p", { className: "hm-gq" }, "Given for which instructional group?"),
          h("div", { className: "hm-gcl" }, L.map(function (g) { return h("label", { key: g.id }, h("input", { type: "checkbox", checked: !!pick[g.id], value: g.id, onChange: function (ev) { var d = Object.assign({}, pick); d[g.id] = ev.target.checked; setPick(d); } }),
            h("span", null, g.name), g.id === cur ? h("small", null, "open now") : null); })),
          h("div", { className: "hm-gbt" }, h("button", { type: "button", className: "hm-btn pri", "data-give-save": 1, onClick: save }, "Save"), h("button", { type: "button", className: "hm-btn", onClick: function () { setOpen(false); } }, "Cancel")),
          h("p", { className: "hm-gfine", role: "status" }, msg || "Check one or more. Untick a group to undo. Only “given” is kept: no names, no scores."))
          : h(React.Fragment, null, h("p", { className: "hm-gq" }, "Make an instructional group first."),
            h("p", { className: "hm-gfine" }, "An instructional group is one group you teach. Give it a name on the Progress page; then each assessment you mark shows there."),
            h("div", { className: "hm-gbt" }, P.pageUrl ? h("a", { className: "hm-btn pri", href: P.pageUrl() }, "Open the Progress page") : null, h("button", { type: "button", className: "hm-btn", onClick: function () { setOpen(false); } }, "OK")))) : null);
  }
  function AssessRow(props) {
    var e = props.e, D = dayOf(e.wk, e.day), cc = useCcss(e), quiz = e.kind === "quiz", today = props.today && D.date === props.today;
    return h("li", { className: "hm-arow" + (e.due ? " due" : "") + (quiz ? " quiz" : "") + (e.afterB ? " afterb" : ""), "data-assess-row": e.path + ":" + e.type, "data-assess-kind": e.kind || "", "data-day": D.label, "data-due": e.due ? 1 : undefined, "data-is-today": today ? 1 : undefined },
      h("b", { className: "hm-aday" }, today ? h("span", { className: "hm-tag hm-atoday" }, "today") : null, e.due ? h("span", { className: "hm-due" }, "due") : null, e.due && e.wk !== props.wk ? "W" + parseInt(e.wk.slice(1), 10) + " " : "", D.label),
      h("span", { className: "hm-aname" }, h("small", null, quiz ? h(QBadge) : null, (props.noPath ? "" : e.path === "intervention" ? "Pathway · " : "") + e.type), h("span", null, e.name),
        cc.length ? h("code", { className: "hm-accss", "data-ccss": 1 }, cc.join(" · ")) : null),
      h("span", { className: "hm-alinks" }, e.links.length ? e.links.map(function (l) { return h("a", { key: l.label, href: l.href, target: "_blank", rel: "noreferrer", "data-alink": l.label }, l.label); })
        : h("small", null, "not built yet"),
        // a domain assessment's second choice (Tim, 25 Dec): the minimal help paper, on its own line
        e.min ? h("span", { className: "hm-amin" }, h("small", null, "Minimal help"), e.min.map(function (l) { return h("a", { key: l.label, href: l.href, target: "_blank", rel: "noreferrer", "data-amin": l.label }, l.label); }),
          window.AwsajAssign ? e.min.filter(function (l) { return AwsajAssign.testOf(l.href) && !/key/i.test(l.label); }).map(function (l) { return h("button", { key: "a" + l.label, type: "button", className: "asg-mb", "data-assign-test": AwsajAssign.testOf(l.href), title: "Assign the minimal help paper: Seesaw, Google Classroom or a Google Form with scores" }, l.label.replace("Version", "Assign")); }) : null) : null),
      h("span", { className: "hm-agive" }, h(GiveBox, { e: e, group: props.group })));
  }
  function useYear(c) {
    var as = useIU(), pw = usePathways();
    if (!c) return null;
    var need = !!c.iv.strand;
    return as && (!need || pw) ? yearAssessments(c, as, null, pw) : null;
  }
  function WeekAssessments(props) {
    var c = props.c, w = props.w, all = useYear(c), pw0 = usePathways();
    useProgressTick();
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
    var paths = (c.teach === "iv" ? [] : ["grade"]).concat(c.iv.strand ? ["intervention"] : []);
    var grp = {}; paths.forEach(function (p) { grp[p] = groupFor(c, p); });
    var names = paths.map(function (p) { return grp[p] && grp[p].name; }).filter(function (x, i, a) { return x && a.indexOf(x) === i; });
    var S = c.iv.strand ? ((pw0 || {}).strands || []).find(function (s) { return s.id === c.iv.strand; }) : null;
    var sorted = list.sort(function (a, b) { return a.wk < b.wk ? -1 : a.wk > b.wk ? 1 : a.day - b.day || (a.order || 0) - (b.order || 0); });
    var section = function (p) {
      var L = sorted.filter(function (e) { return e.path === p; }), g = grp[p], cnt = L.filter(function (e) { return e.key && !e.afterB; }), done = g ? cnt.filter(function (e) { return givenBy(e.key).some(function (x) { return x.id === g.id; }); }).length : 0;
      var label = p === "grade" ? "Grade level · " + gradeOf(c.grade).name + " · " + c.pace + " pacing" : "Pathway group · " + (S ? S.name : "") + " · " + gradeOf(c.iv.rung).name;
      return h("div", { key: p, className: "hm-agrp", "data-assess-group": p },
        h("div", { className: "hm-agh" + (p === "intervention" ? " iv" : "") }, h("b", { className: "hm-gname big" }, g ? g.name : p === "grade" ? short(c.grade) : "Pathway"), h("span", null, label),
          g && cnt.length ? h("small", { "data-given-count": 1 }, done + " of " + cnt.length + " given" + (L.some(function (e) { return e.afterB; }) ? " · After B only if needed" : "")) : null),
        L.length ? h("ul", null, L.map(function (e, i) { return h(AssessRow, { key: i, e: e, wk: hw, today: w.inWeek ? w.today : "", group: g, noPath: true }); }))
          : h("p", { className: "hm-sub2", "data-assess-none": 1 }, "No assessments this week."));
    };
    return h("section", { className: "hm-assess", id: "maWeekAssess", "data-week": w.wk },
      h("div", { className: "hm-ahead" }, h("p", { className: "hm-k" }, "Assessments this week · Week " + parseInt(hw.slice(1), 10)),
        h("span", { className: "hm-sub2" }, (names.length ? "for my instructional groups: " + names.join(" and ") : "assessments for this class") + (hw !== w.wk ? " (calendar: Week " + parseInt(w.wk.slice(1), 10) + ")" : "")),
        h("button", { type: "button", className: "hm-link-btn", "data-act": "calendar", onClick: openCalendar }, "Assessment calendar")),
      !on.length ? h("p", { className: "hm-sub2", "data-assess-none": 1 }, "No assessment types are switched on in My class.")
        : !list.length ? h("p", { className: "hm-sub2", "data-assess-none": 1 }, "No assessments this week.")
        : paths.map(section));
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
    function close() { calRoot.render(null); document.documentElement.classList.remove("hm-cal-open"); try { if (back && back.focus) back.focus({ preventScroll: true }); } catch (e) { } }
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
    return i < 0 ? -1 : dIx(list[i], i, list.length, weekInfo(L.wk).days);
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
    var close = function () { partsL = null; partsRoot.render(null); try { if (back && back.focus) back.focus({ preventScroll: true }); } catch (e) { } };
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


  // ===================================================================================================================
  // Wave 2 of the UX redesign (Tim, 19-20 Dec; mockups 01, 03 v4, 10c, 34 A, 34d, 34e): "Your path" (6 steps), "Current
  // groups" (up to three group areas from My Teaching's groups), both pathways in two cream panels, and the step by step
  // set-up. The groups live in My Teaching's store (localStorage awsaj_my_teaching_v1, home/teaching.js); the schedule
  // comes from teaching.js (view, assess, week): Home does not keep a third calendar. The old "awsaj_class" is kept in sync.
  var SKEY = "awsaj_setup_v2", SEV = "awsaj-setup2";
  function sGet() { try { var o = JSON.parse(get(SKEY, "null")); return o && typeof o === "object" ? o : {}; } catch (e) { return {}; } }
  function sSet(o) { put(SKEY, JSON.stringify(Object.assign(sGet(), o))); window.dispatchEvent(new Event(SEV)); }
  function useEvents(names) {
    var s = React.useState(0);
    React.useEffect(function () { var f = function () { s[1](function (n) { return n + 1; }); }; names.forEach(function (n) { window.addEventListener(n, f); });
      return function () { names.forEach(function (n) { window.removeEventListener(n, f); }); }; }, []);
    return s[0];
  }
  function TT() { return window.AwsajTeaching || null; }
  function mtGet() { var t = TT(); try { return t ? t.store.get() : { name: "", grades: [], groups: [] }; } catch (e) { return { name: "", grades: [], groups: [] }; } }
  function useMtData() {
    var s = React.useState(null);
    React.useEffect(function () { var on = true, P = window.AwsajProgressPage; if (P && P.loadAll) P.loadAll().then(function (d) { if (on) s[1](d); }, function () { if (on) s[1]({}); }); return function () { on = false; }; }, []);
    return s[0];
  }
  function tday() { var t = TT(); return t && t.today ? t.today() : iso(new Date()); }
  function niceD(d) { var t = TT(); return d ? (t && t.nice ? t.nice(d) : dayStr(d)) : ""; }
  function strandNm(D, id) { var S = ((D && D.pw && D.pw.strands) || []).find(function (s) { return s.id === id; }); return S ? S.name : id; }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  var STEPS = window.AwsajPath.STEPS;   // home/path.js: one Your path for Home and My Teaching
  // the short guidance panel each step opens (guidance language: "it helps to", "generally best"; never "must")
  var STEP_HELP = [
    ["Your name and the grades you teach. They stay on this device. No student names are kept: only your name and the names you give your groups.",
      "When a unit ends, this step comes back as \u201cCheck my groups\u201d: a quick look that each group is still on the right pathway."],
    ["The site follows the school calendar: 38 school weeks, one domain at a time. This step shows the week, the domain you are in, its domain assessment day and the domain that comes next.",
      "Schedule by: the grade level pathway is highly recommended when any students are on it, because every strand is assessed at each transition."],
    ["Required: the strand assessment before a strand is first taught (often day 1 of a domain), and the domain assessment at the end of each domain. Intervention groups also take the strand retest (Form B) at the end of the domain. The rest are suggested. Give the strand assessment to the whole class. How to read the results: 0 or 1 right is a missed grade. It is a guide: after 2 missed grades in a row you can stop, and start at the first of the two. Use your judgment.",
      "It helps to give it before you make groups, so the groups come from what you see. You can give it later and come back to this step."],
    ["Look for natural groupings: students whose starting places sit close together. Balance scores with how your students work together.",
      "It is recommended to form 1 to 3 groups. Whole-group learning is generally best when possible: it gives the most direct teaching time.",
      "The Intervention pathway is for students who are more than 2 years behind AND cannot access the grade level curriculum. Students who are low but can access it generally stay on grade level.",
      "This is guidance, not a rule. You can change the number of groups and their pathways at any time."],
    ["Teach each group's lessons day by day. My Teaching shows each group's week; mark lessons Taught or Skip there and the site keeps your place.",
      "Intervention groups: teach the strand's lessons in order until the grade level group finishes its domain, then give the strand retest (Form B) and the domain assessment: both are required. If every group is on the Intervention pathway, teach until the pathway's schedule for that strand ends.",
      "When a group falls behind, My Teaching suggests ways to catch up."],
    ["Give the unit assessments and, on the domain's last school day, the domain assessment. Intervention groups take the strand retest (Form B) the school day before. Mark each one given in My Teaching.",
      "Then a new domain starts: the path loops back to step 2. Where are we in the year, give the next strand assessment, check your groups."]];

  // ---------- one group, as Home shows it: its block, today's lesson, the upcoming assessment and its step on Your path
  function gInfo(g, D, s) {
    var t = TT(), v = t.view(g, D), A = t.assess(v, D), td = tday();
    var wb = t.week && v.C ? t.week(v) : null, tb = wb ? wb.blocks.find(function (b) { return b.d >= td; }) : null, q = tb ? tb.items[0] || null : null;
    // no lesson that day: its assessment (test) or a catch-up day (free: the words), and the next lesson with its day (nl)
    var test = !q && tb ? tb.test || null : null, nl = !q && tb && t.nextLesson ? t.nextLesson(v, tb.d) : null, free = !q && !test ? (tb && t.freeWords ? t.freeWords(v, tb.d) : "No school days this week.") : "";
    // re-audit 20 Dec (R05): the step, the Next line and "step 3 to do" come from home/path.js, the same as My Teaching
    var PI = window.AwsajPath.info(g, v, A, s);
    var ix = q ? v.seq.indexOf(q) : -1, wkItems = tb && wb ? wb.blocks.reduce(function (a, b) { return a.concat(b.items || []); }, []) : [];
    return { g: g, v: v, A: A, q: q, qday: tb ? tb.d : "", test: test, nl: nl, free: free, qi: ix, left: PI.left, ended: PI.ended, ckey: PI.ckey, step: PI.step, next: PI.next, due: PI.due, later: PI.later, todo: PI.todo, name: PI.name, one: PI.one || null, wkItems: wkItems, col: PI.one && (window.AwsajStrandCol || {})[PI.one.strand] ? window.AwsajStrandCol[PI.one.strand][0] : t.pathCol ? t.pathCol(v) : g.color };
  }

  // ---------- Your path: 6 joined dots (black done, gold now, pale later)
  function Dots(props) { return window.AwsajPath.Dots(h, props); }
  function StepHelp(props) {
    var k = props.k, ref = React.useRef(null);
    React.useEffect(function () { var f = function (e) { if (e.key === "Escape") { e.preventDefault(); props.onClose(); } }; document.addEventListener("keydown", f); if (ref.current) ref.current.focus(); return function () { document.removeEventListener("keydown", f); }; }, []);
    return h(React.Fragment, null, h("div", { className: "hm-scrim", onClick: props.onClose }),
      h("div", { className: "hm2-help", role: "dialog", "aria-modal": "true", "aria-label": "Step " + (k + 1) + ": " + STEPS[k], "data-hm2-help": k + 1 },
        h("div", { className: "hm2-helph" }, h("i", null, k + 1), h("b", null, STEPS[k]), h("button", { type: "button", ref: ref, className: "hm2-x", onClick: props.onClose, "aria-label": "Close" }, "Close \u00d7")),
        h("div", { className: "hm2-helpb" }, STEP_HELP[k].map(function (p, j) { return h("p", { key: j }, p); }),
          k <= 3 ? h("button", { type: "button", className: "hm2-gold", "data-hm2-help-go": k + 1, onClick: function () { props.onClose(); openSetup2(k); } }, k === 0 ? "Open step 1 of the set-up \u203a" : "Open this step of the set-up \u203a") : null,
          k >= 4 ? h("button", { type: "button", className: "hm2-gold", onClick: function () { props.onClose(); if (props.onGo) props.onGo({ p: "track" }); } }, "Open My Teaching \u203a") : null)));
  }
  function useHelp(onGo) {
    var s = React.useState(-1);
    return [function (k) { s[1](k); }, s[0] >= 0 ? h(StepHelp, { k: s[0], onGo: onGo, onClose: function () { s[1](-1); } }) : null];
  }

  // the big strip: opened from the slim line, or a unit just ended (step 1 = "Check my groups")
  function BigPath(props) {
    var mode = props.mode, cur = props.cur, help = useHelp(props.onGo);
    var title = mode === "ended" ? h(React.Fragment, null, h("b", null, "New unit. "), props.endTxt || "A unit is finished.", " Steps 1 to 4 come back.")
      : h(React.Fragment, null, "Step " + (cur + 1) + " of 6. ", h("button", { type: "button", className: "hm2-lk", onClick: props.onFold }, "Fold the steps \u25b4"));
    return h("div", { className: "hm2-path big", "data-hm2-path": mode },
      h("div", { className: "hm2-pk" }, h("span", { className: "mono" }, "Your path" + (mode === "ended" ? " \u00b7 new unit" : "")), h("span", { className: "hm2-pt" }, title),
        h("button", { type: "button", className: "aw-how awg-gb", "data-act": "guides", title: "Guides: groups, units and when to give assessments, step by step", onClick: function (e) { if (window.AwsajGuides) window.AwsajGuides.open("groups", 0, e.currentTarget); else location.href = "guides.html"; } }, "Guides")),
      h("ol", { className: "hm2-steps" }, STEPS.map(function (n, k) {
        var st = k < cur ? "done" : k === cur ? "now" : "";
        var name = k === 0 && mode === "ended" ? "Check my groups" : n;
        if (k === 2 && st === "done" && props.later) st = "todo";   // R04: "I will give it later" is not done
        return h("li", { key: k, className: "hm2-step " + st, "data-aw-todo": st === "todo" ? 1 : null },
          h("button", { type: "button", "data-hm2-step": k + 1, onClick: function () { help[0](k); }, title: "What step " + (k + 1) + " is about" },
            h("span", { className: "hm2-sn" }, h("i", null, st === "done" ? "\u2713" : k + 1), h("b", null, name)),
            st === "todo" ? window.AwsajPath.TodoTag(h) : null,
            k === 0 && mode === "ended" && props.who ? h("small", null, props.who) : null),
          k === 0 && mode === "ended" ? h("button", { type: "button", className: "hm2-black", "data-act": "checknow", onClick: function () { openSetup2(0, "check"); } }, "Check now") : null);
      })),
      h("p", { className: "hm2-loop" }, "\u21bb At each new domain the path goes back to step 2: where we are, the strand assessment, check the groups."),
      help[1]);
  }
  // the slim line while teaching (mockup 01 moment 2): the step and how far the unit is; "Show steps" opens the strip
  function SlimPath(props) {
    var help = useHelp(props.onGo);
    return h("div", { className: "hm2-path slim", "data-hm2-path": "slim" },
      h("span", { className: "mono hm2-slk" }, "Your path"),
      h(Dots, { cur: props.cur, later: props.later }),
      h("button", { type: "button", className: "hm2-slimt", "data-hm2-step": props.cur + 1, onClick: function () { help[0](props.cur); } }, h("b", null, "Step " + (props.cur + 1) + " of 6: " + (props.cur === 0 && props.ended ? "Check my groups" : STEPS[props.cur]))),
      props.later && props.cur > 2 ? window.AwsajPath.TodoTag(h) : null,
      props.sub ? h("span", { className: "hm2-slims" }, props.sub) : null,
      props.go ? h("button", { type: "button", className: "hm2-black", "data-act": "setup2", onClick: function () { openSetup2(props.cur); } }, props.go) : null,
      h("button", { type: "button", className: "hm2-lk", "data-act": "showsteps", "aria-expanded": "false", onClick: props.onOpen }, "Show steps \u25be"),
      h("button", { type: "button", className: "aw-how awg-gb", "data-act": "guides", title: "Guides: groups, units and when to give assessments, step by step", onClick: function (e) { if (window.AwsajGuides) window.AwsajGuides.open("groups", 0, e.currentTarget); else location.href = "guides.html"; } }, "Guides"),
      help[1]);
  }

  // ---------- Current groups: up to three group areas side by side (mockups 01-current-groups, 01-three-groups A, 01-path-hierarchy A)
  // scroll so an element sits just under the top bar (no smooth scroll: a second smooth scroll would cancel the first)
  function toTop(e) { var bar = document.getElementById("maTop"), r = bar ? bar.getBoundingClientRect() : null, off = r && r.bottom > 0 && r.bottom < 200 ? r.bottom + 12 : 12;
    window.scrollTo({ top: Math.max(0, e.getBoundingClientRect().top + window.scrollY - off), behavior: "auto" }); }
  function openGroup(onGo, id) {
    var t = TT(); if (t && t.ui) t.ui.open(id, true);
    if (onGo) onGo({ p: "track" });
    // wait until the group's band is there and the page has settled (the route change scrolls to the top), then scroll to it
    var n = 0, last = null, same = 0, iv = setInterval(function () { var e = document.querySelector('[data-mt-group="' + id + '"]'), y = e ? e.getBoundingClientRect().top + window.scrollY : null;
      same = e && y === last ? same + 1 : 0; last = y;
      if (same >= 3 || ++n > 100) { clearInterval(iv); if (e) toTop(e); } }, 100);
  }
  function GroupArea(props) {
    var I = props.I, g = I.g, v = I.v, x = I.A.up, q = I.q, t = TT(), td = tday(), cl = q && t.clOf ? t.clOf(q.x) : null;
    var sub = v.iv ? ["Intervention", strandNm(props.D, I.one ? I.one.strand : g.strand)] : ["Grade level", gradeOf(g.grade).name, g.pace];
    var cls = !!props.cls;   // R08 B: "Your class (no groups yet)", the same card before any group is saved
    var go = function (e) { if (cls || e.target.closest("a,button,input,select,summary,details")) return; openGroup(props.onGo, g.id); };
    var ns = !cls && window.AwsajNext && window.AwsajNext.on(g), ring = !cls && !ns && (I.due || I.ended);
    var mk = cls ? h("button", { type: "button", className: "hm2-black hm2-mkg", "data-act": "makegroups", onClick: function () { openSetup2(3); } }, "Make groups \u203a") : null;
    return h("article", { className: "hm2-area" + (ring ? " ring" : "") + (cls ? " cls" : ""), "data-hm2-group": cls ? null : g.id, "data-hm2-class": cls ? g.grade : null, "data-cal-grade": v.iv ? null : g.grade, onClick: go, style: { "--pc": I.col } },
      h("div", { className: "hm2-ah" }, h("b", null, g.name), h("small", null, sub.filter(Boolean).join(" \u00b7 "))),
      // audit #42: a group with the one next step shows only that card (home/nextstep.js), the same as My Teaching and its strand page
      ns ? h(window.AwsajNext.Card, { id: g.id, flat: true }) : h(React.Fragment, null,
      !cls && !v.iv && window.AwsajNext && window.AwsajNext.note(g) ? h("div", { style: { borderBottom: "2px solid #D6CDBD" }, "data-hm2-still": g.id }, h(window.AwsajNext.Card, { id: g.id, flat: true })) : null,   // it came from Intervention: the tests still to give
      h("div", { className: "hm2-ap" }, window.AwsajPath.Card(h, I, { after: mk ? h("div", { className: "hm2-mkw" }, mk) : null })),
      window.AwsajPath.Todo(h, I),
      I.ended ? h("div", { className: "hm2-asec" }, h("p", { className: "mono hm2-ak" }, "Unit finished" + (v.C ? ": " + v.C.name : "")),
          h("button", { type: "button", className: "hm2-black", "data-act": "checkgroups", onClick: function () { openSetup2(0, "check"); } }, "Check my groups"),
          h("small", null, "Steps 1 to 4 come back."))
        : h("div", { className: "hm2-asec", "data-hm2-today": 1 },
          h("p", { className: "mono hm2-ak" }, I.qday ? (I.qday === td ? "Today" : "Next") + " \u00b7 " + niceD(I.qday) + (window.AwsajWhen ? " \u00b7 " + AwsajWhen.weekWord(I.qday) : "") : "Today"),
          q ? h(React.Fragment, null, h("b", { className: "hm2-at", "data-hm2-lesson": 1 }, q.x.title),
              t.reviewNote && t.reviewNote(q) ? h("small", { className: "hm2-lline", "data-hm2-review": q.key }, t.reviewNote(q)) : null,
              // re-audit 20 Dec (R01): the same numbers as My Teaching, the grade page and the lesson player (home/when.js)
              t.placeOf && window.AwsajWhen ? h("small", { className: "hm2-lline", "data-hm2-lline": 1 }, AwsajWhen.lessonLine(t.placeOf(v, q, I.qday), { noWeek: true, cap: true, inDomain: !v.iv })) : null,
              h("div", { className: "hm2-abtns" }, cl && typeof maRowBtns === "function" ? maRowBtns(cl, ["sheet", "open", "group"]) : null))
            : !v.C ? h("small", null, "This group's pathway is not set yet.") : h(React.Fragment, null,
              I.test ? h(React.Fragment, null, h("b", { className: "hm2-at", "data-hm2-testday": I.test.key }, I.test.name),
                  I.test.files && I.test.files.paper ? h("div", { className: "hm2-abtns" }, h("a", { className: "ll-b ll-pdf", "data-hm2-testpaper": I.test.key, href: I.test.files.paper, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print: " + I.test.name }, Ic("play", 16), "Paper")) : null) : h("small", { "data-hm2-free": 1 }, I.free),
              I.nl ? h("small", { className: "hm2-lline", "data-hm2-nextl": I.nl.q.key }, "Next lesson " + niceD(I.nl.d) + ": " + I.nl.q.x.title) : null)),
      h("div", { className: "hm2-asec up", "data-hm2-up": 1 },
        h("p", { className: "mono hm2-ak" }, "Upcoming assessment"),
        x ? h("div", { className: "hm2-aup" }, h("span", null, window.AwsajWhen ? AwsajWhen.Tag(h, !!x.req) : null, h("b", null, x.name), " \u00b7 " + niceD(x.date) + (x.date < td ? " (not marked given yet)" : x.date === td ? " (today)" : ""),
              window.AwsajWhen ? AwsajWhen.Where(h, x.where) : null),
            x.files && x.files.paper ? h("a", { className: "ll-b ll-pdf", href: x.files.paper, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print" }, Ic("play", 16), "Paper") : null)
          : h("small", null, "None coming up in this " + (v.iv ? "window." : "domain.")),
        // S02 A: required on top; the next suggested one waits under it as a small line with Paper and Skip
        x && I.A.sug && t.SugLine ? h(t.SugLine, { x: I.A.sug, g: g }) : null)),
      // R08: Print today's pack lives on the class card (folded), for the next lesson and its week
      cls && q && q.x.path ? h("details", { className: "hm2-asec hm2-packd", "data-hm2-pack": 1 }, h("summary", null, Ic("print", 18), "Print today's pack \u203a"),
        h(PrintPack, { id: "class", L: { path: q.x.path, sheet: (q.x.L && q.x.L.sheet) || q.x.sheet || "", title: q.x.title }, list: (I.wkItems || []).map(function (y) { return { path: y.x.path, sheet: (y.x.L && y.x.L.sheet) || y.x.sheet || "", title: y.x.title }; }) })) : null,
      cls ? h("button", { type: "button", className: "hm2-afoot", "data-hm2-open-grade": g.grade, onClick: function () { if (typeof maOpenGrade === "function") maOpenGrade(props.onGo, g.grade); } }, "Open the " + gradeOf(g.grade).name + " week \u203a")
        : h("button", { type: "button", className: "hm2-afoot", "data-hm2-open": g.id, title: "This group's week, lessons and assessments in My Teaching", onClick: function () { openGroup(props.onGo, g.id); } }, g.name + " in My Teaching \u203a"));
  }
  function CurrentGroups(props) {
    var Is = props.Is, c = props.c, hr = new Date().getHours(), more = props.total - Is.length;
    return h("div", { id: "hm2Groups", className: "hm2-groups" },
      h("div", { className: "hm2-gh" }, h("div", null, h("p", { className: "hm-k" }, (hr < 12 ? "Good morning" : hr < 17 ? "Good afternoon" : "Good evening") + (props.name ? ", " + props.name : "")),
        h("h2", { className: "serif" }, props.cls ? "Your class" : "Your groups")),
        h("div", { className: "hm2-gacts" }, h("button", { type: "button", className: "hm-link-btn", "data-act": "mygroups", onClick: function () { openSetup2(3); } }, props.cls ? "Make groups" : "Change my groups"),
          h("button", { type: "button", className: "hm-link-btn", "data-act": "setup", onClick: openSetup }, "More settings"))),
      props.cls ? h("div", { className: "hm2-areas n2", "data-hm2-noclass": 1 }, h(GroupArea, { I: props.cls, D: props.D, onGo: props.onGo, cls: true }),
          h("div", { className: "hm2-slot", "data-hm2-slot": 1 }, h("b", null, "+ Make groups"), h("p", null, "Up to 3 groups. Each one gets its own card, path and lessons. Your class card then goes away."),
            h("button", { type: "button", className: "hm2-white", "data-act": "makegroups2", onClick: function () { openSetup2(3); } }, "Make groups \u203a")))
        : h("div", { className: "hm2-areas n" + Is.length }, Is.map(function (I) { return h(GroupArea, { key: I.g.id, I: I, D: props.D, onGo: props.onGo }); })),
      more > 0 ? h("p", { className: "hm2-more" }, plural(more, "more group") + " in ", h("button", { type: "button", className: "hm-link-btn", onClick: function () { props.onGo({ p: "track" }); } }, "My Teaching")) : null);
  }

  // ---------- the glowing row on top of Home (Tim 22 Dec, mockup B): each group's lesson today in one line. "Lesson" opens a
  // pop-up with that lesson's full standard row (Taught | Skip for a group) and a link to its place in the Lessons list; the
  // group's name and "Open all groups" open the full group cards.
  function StartRow(props) {   // no groups and no class yet
    return h("div", { id: "hm2Row", className: "hm2-row start", "data-hm2-start": 1 },
      h("div", null, h("b", null, "Set up my groups"), h("span", null, "4 short steps: your name, the week, the strand assessment, your groups")),
      h("button", { type: "button", className: "hm2-lk", "data-act": "setup", title: "All the settings for my class on one panel", onClick: openSetup }, "More settings"),
      h("button", { type: "button", className: "hm2-black big", "data-act": "setup2", onClick: function () { openSetup2(props.step); } }, props.step ? "Continue the set-up \u203a" : "Start \u203a"));
  }
  // the lesson in the Lessons list: its grade page row, or its step on the strand page
  function goLesson(I, q, onGo) {
    if (I.v.iv) { location.href = "lessons/intervention/" + (q.x.strand || I.g.strand) + "/" + (q.x.L && q.x.L.step ? "#step-" + encodeURIComponent(q.x.L.step) : ""); return; }
    maOpenGrade(onGo, I.g.grade);
    var n = 0, iv = setInterval(function () { var a = document.querySelector('#maLessonList [data-open-lesson="' + q.x.path + '"]'), e = a && a.closest("[data-lesson-row]");
      if (!e && n % 5 === 0 && window.__maShowLesson) window.__maShowLesson(q.x.path);   // its unit is not the open one (home/pacing.js)
      if (e) { clearInterval(iv); e.scrollIntoView({ block: "center", behavior: "instant" }); e.classList.add("sp-flash"); setTimeout(function () { e.classList.remove("sp-flash"); }, 2400); } else if (++n > 60) clearInterval(iv); }, 100);
  }
  function LessonPop(props) {
    var I = props.I, q = props.q, g = I.g, t = TT(), cls = props.cls, Row = !cls && t.Row;
    var day = props.day || I.qday, line = [cls ? "Your class" : g.name, niceD(day), window.AwsajWhen && t.placeOf ? AwsajWhen.lessonLine(t.placeOf(I.v, q, day), { noWeek: true, cap: true, inDomain: !I.v.iv }) : ""].filter(Boolean).join(" \u00b7 ");
    var fresh = !cls && mtGet().groups.find(function (x) { return x.id === g.id; }) || g;   // Taught | Skip shows its new state
    return h(MaGlancePop, { at: props.at, cls: "hm2-lpop", kicker: line, title: q.x.title, onClose: props.onClose },
      h("div", { "data-cal-grade": I.v.iv ? null : g.grade }, Row ? h(Row, { q: { x: q.x, key: q.key }, g: fresh }) : h(MaLessonRow, { gid: g.grade, st: (q.x.L && q.x.L.st) || { n: q.x.title, g: g.grade }, cl: t.clOf(q.x) })),
      h("button", { type: "button", className: "hm2-lk", "data-hm2-golesson": q.key, onClick: function () { props.onClose(); goLesson(I, q, props.onGo); } }, "See it in the Lessons list \u203a"));
  }
  // S07 A: an Intervention group's strand in a short name for the small name box on Home ("× ÷ from Grade 2")
  var STRAND_SHORT = { "counting-place-value": "Place value", "addition-subtraction": "+ \u2212", "multiplication-division-operations": "\u00d7 \u00f7",
    "fractions-decimals-percentages": "Fractions", "measurement": "Measure", "geometry": "Shapes", "statistics-data": "Data", "operations-algebra": "Algebra" };
  // "Get this week ready": the window is a file of its own, read on the first tap
  function weekReady(at, D, g) {
    if (window.AwsajWeekReady) return window.AwsajWeekReady.open(at, D, g);
    if (at.disabled) return; at.disabled = true;
    var sc = document.createElement("script"); sc.src = "home/weekready.js";
    sc.onload = function () { at.disabled = false; window.AwsajWeekReady.open(at, D, g); };
    sc.onerror = function () { at.disabled = false; sc.remove(); at.lastChild.textContent = "Not loaded. Tap again"; };
    document.head.appendChild(sc);
  }
  function GroupsRow(props) {
    var cls = props.cls, Is = cls ? [cls] : props.Is, td = tday(), more = props.total - Is.length, ps = React.useState(null), pop = ps[0];
    var NX = window.AwsajNext, nX = NX ? NX.useData() : null;   // audit #42: the one next step (home/nextstep.js)
    var days = Is.map(function (I) { return I.qday; }).filter(Boolean).sort(), today = days.indexOf(td) >= 0, day = today ? td : days[0] || td;
    var close = function (back) { ps[1](null); if (back && pop && pop.at) pop.at.focus({ preventScroll: true }); };
    return h("div", { id: "hm2Row", className: "hm2-row", "data-hm2-row": cls ? "class" : "groups" },
      // S06 A: one name, "Your groups", on the strip, its button and the full view (the date says today or the next day)
      h("div", { className: "hm2-rh" }, h("b", null, cls ? "Your class" : "Your groups"),
        h("span", null, niceD(day) + (window.AwsajWhen ? " \u00b7 " + AwsajWhen.weekWord(day) : "")),
        Is.some(function (I) { return I.v.C; }) ? h("button", { type: "button", className: "hm2-wkr", "data-act": "weekready", "aria-haspopup": "dialog", title: "Pick what to print for each group, and print it as one package for the week",
          onClick: function (e) { weekReady(e.currentTarget, props.D, cls ? cls.g : null); } }, h("svg", { viewBox: "0 0 24 24", width: 18, height: 18, "aria-hidden": "true", fill: "none", stroke: "currentColor", strokeWidth: 2.8, strokeLinecap: "round", strokeLinejoin: "round" }, h("path", { d: "M12 3v12M7 10.5l5 5 5-5M4 20.5h16" })), h("span", null, "Get this week ready")) : null,
        h("button", { type: "button", className: "hm2-lk", "data-act": "opengroups", title: "Each group\u2019s full card: today\u2019s lesson, the next assessment and Your path", onClick: openGroupsView }, cls ? "Open my class \u203a" : "Open Your groups" + (more > 0 ? " (" + props.total + ")" : "") + " \u203a")),
      h("div", { className: "hm2-rcs n" + Is.length }, Is.map(function (I) {
        var g = I.g, q = I.q, x = I.A.up, due = x && x.date <= td, sub = cls ? gradeOf(g.grade).name : I.v.iv ? "Intervention" : gradeOf(g.grade).name;
        // an assessment day: its name on top, once; "Next" is then the next lesson, and the button opens the paper
        var ad = !cls && !I.ended && I.test && x && I.test.key === x.key, pap = ad && x.files && x.files.paper;
        // the day's own assessment is not the next required one (a unit assessment, or a class with no groups): its name is on top, so the button opens ITS paper; the next lesson stays in the line under it
        var own = !ad && !I.ended && !q && I.test && I.test.files && I.test.files.paper ? I.test : null;
        var note = I.ended ? "" : [q && TT().reviewNote ? TT().reviewNote(q) : "", ad ? (x.req ? "Required \u00b7 " : "") + niceD(x.date) + (x.date === td ? " (today)" : "") : own ? (own.req ? "Required" : "Suggested") + " \u00b7 " + niceD(I.qday) + (I.qday === td ? " (today)" : "") : (q || I.test) && I.qday !== day ? niceD(I.qday) : "", I.nl && !ad ? "Next lesson " + niceD(I.nl.d) + ": " + I.nl.q.x.title : "", due && !ad && !(own && (own.key === x.key || !cls)) && (cls || x.date !== td) ? (x.date === td ? "Today: " : "To give: ") + nmOf(x) : I.later ? "Strand assessment not given yet" : ""].filter(Boolean).join(" \u00b7 ");
        // S07 A: Intervention = the strand's short name + the starting grade, on the strand colour; the full words in the hover tip
        var ivs = !cls && I.v.iv && g.strand, from = ivs && g.start ? gradeOf(g.start).name : "", sfull = ivs ? strandNm(props.D, g.strand) : "";
        var tip = ivs ? g.name + " \u00b7 Intervention \u00b7 " + sfull + (from ? ", from " + from : "") : "Open the full card: today's lesson, the next assessment and Your path";
        // S06 A: each row's next assessment (S02: the next REQUIRED one), with its tag, day and Paper
        var xd = niceD(x && x.date) + (x && x.date < td ? " (not marked given yet)" : "");
        var nx = ad ? (I.nl ? h("div", { className: "hm2-rnx one", "data-hm2-rnl": I.nl.q.key, title: "Next lesson " + niceD(I.nl.d) + ": " + I.nl.q.x.title }, "Next: ", h("b", null, I.nl.q.x.title), " \u00b7 " + niceD(I.nl.d)) : null) : !cls && !I.ended && x ? h("div", { className: "hm2-rnx" + (x.date < td ? " late" : nmOf(x).length > 24 ? " long" : ""), "data-hm2-rnx": g.id, title: "Next assessment: " + (x.req ? "required" : "suggested") + ", " + nmOf(x) + " \u00b7 " + xd },
          h("span", { className: "hm2-rnxk" }, x.date === td ? "Today" : "Next", x.date === td ? null : h("span", { className: "hm2-rnxw" }, " assessment"), ":"),
          window.AwsajWhen ? AwsajWhen.Tag(h, !!x.req) : null, h("span", { className: "hm2-rnxt" }, h("b", null, nmOf(x)), h("span", { className: "hm2-rnxs" }, "\u00b7"), h("span", { className: "hm2-rnxd" }, xd)),
          x.files && x.files.paper ? h("a", { className: "hm2-rnxp", href: x.files.paper, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print" }, Ic("play", 13), "Paper") : null) : null;
        var ns = !cls && NX && NX.on(g), st = ns && nX ? NX.now(NX.groupNow(g.id) || g, nX) : null;
        // the row says the same step as the card; its button opens the paper, the lesson, or (start grade, step check) the card
        if (ns) { var sx = st && I.v.nst && I.v.nst.key === st.key ? I.v.nst : null, sp = sx && st.req && sx.files && sx.files.paper, sq = st && st.lesson && (NX.wayOf(g) !== "catch" || st.lesson.whole) ? I.v.seq.find(function (y) { return y.key === st.key; }) : null;
          var say = !st ? "" : st.date && st.kind !== "wait" ? (st.req ? "Required \u00b7 " : "") + niceD(st.date) + (st.date === td ? " (today)" : st.late ? " (not marked given yet)" : "") : st.why;
          return h("article", { key: g.id, className: "hm2-rc", "data-hm2-rc": g.id, "data-ns-row": st ? st.kind : "", style: { "--pc": I.col } },
          h("button", { type: "button", className: "hm2-rn", title: tip, "aria-label": tip + ". Open the full card", onClick: openGroupsView }, h("b", null, g.name),
            h("small", { className: "hm2-rstr", "data-hm2-rstr": g.strand }, h("i", null, STRAND_SHORT[st ? st.strand : g.strand] || sfull), from && (!st || st.strand === g.strand) ? " from " + from : "")),
          h("div", { className: "hm2-rl" }, h("b", { "data-ns-title": 1, title: st ? st.title : "" }, st ? st.title : "\u2026"), say ? h("small", { className: st.date && st.date <= td ? "" : "calm" }, say) : null, st && (st.lesson || (ad && I.v.ns && I.v.ns.set)) ? nx : null),
          sp ? h("a", { className: "hm2-black", "data-hm2-paper": g.id, href: sp, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print: " + sx.name }, "Paper")
            : sq ? h("button", { type: "button", className: "hm2-black", "data-hm2-lessonbtn": g.id, "data-glance-pop": 1, "aria-haspopup": "dialog", "aria-expanded": !!(pop && pop.I.g.id === g.id), title: "This lesson's PDF, Slides, practice and help",
              onClick: function (e) { var at = e.currentTarget; ps[1](pop && pop.I.g.id === g.id ? null : { at: at, I: I, q: sq, day: q && q.key === sq.key ? I.qday : I.nl ? I.nl.d : I.qday }); } }, "Lesson")
            : h("button", { type: "button", className: "hm2-black", "data-ns-open": g.id, title: "Open this step, and its place in the order", onClick: openGroupsView }, "Open")); }
        return h("article", { key: g.id, className: "hm2-rc", "data-hm2-rc": g.id, style: { "--pc": I.col } },
          h("button", { type: "button", className: "hm2-rn", title: tip, "aria-label": ivs ? tip + ". Open the full card" : null, onClick: openGroupsView }, h("b", null, cls ? "My class" : g.name),
            ivs ? h("small", { className: "hm2-rstr", "data-hm2-rstr": g.strand }, h("i", null, STRAND_SHORT[g.strand] || sfull), from ? " from " + from : "") : h("small", null, sub)),
          h("div", { className: "hm2-rl" }, h("b", null, I.ended ? "Unit finished: check my groups" : q ? q.x.title : I.test ? nmOf(I.test) : I.v.C ? I.free : "Pathway not set yet"), note ? h("small", null, note) : null, nx),
          I.ended ? h("button", { type: "button", className: "hm2-black", "data-act": "checkgroups", onClick: function () { openSetup2(0, "check"); } }, "Check")
            : pap ? h("a", { className: "hm2-black", "data-hm2-paper": g.id, href: pap, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print: " + nmOf(x) }, "Paper")
            : own ? h("a", { className: "hm2-black", "data-hm2-paper": g.id, href: own.files.paper, target: "_blank", rel: "noreferrer", title: "The paper (PDF) to print: " + nmOf(own) }, "Paper")
            : q || I.nl ? h("button", { type: "button", className: "hm2-black", "data-hm2-lessonbtn": g.id, "data-glance-pop": 1, "aria-haspopup": "dialog", "aria-expanded": !!(pop && pop.I.g.id === g.id), title: "This lesson's PDF, Slides, practice and help",
              onClick: function (e) { var at = e.currentTarget; ps[1](pop && pop.I.g.id === g.id ? null : { at: at, I: I, q: q || I.nl.q, day: q ? I.qday : I.nl.d }); } }, q ? "Lesson" : "Next lesson") : null);
      }), cls ? h("button", { type: "button", className: "hm2-rc hm2-radd", "data-act": "makegroups", onClick: function () { openSetup2(props.step); } }, h("b", null, props.step === 3 ? "+ Make groups" : "Continue the set-up \u203a"), h("small", null, "Up to 3 groups, each with its own lessons")) : null),
      pop ? h(LessonPop, { at: pop.at, I: pop.I, q: pop.q, day: pop.day, cls: !!cls, onGo: props.onGo, onClose: close }) : null);
  }

  // ---------- both pathways at once, in two cream panels with black heading bars (mockup 03 v4, choice 1)
  var lastPw = 0;
  window.addEventListener("awsaj-pathway", function () { lastPw = Date.now(); });
  function Panels(props) {
    // the top bar's Grade level | Intervention switch: on Home it brings that panel into view
    React.useEffect(function () {
      var go = function () { setTimeout(function () { var e = document.getElementById(get("awsaj_pathway", "grade") === "intervention" ? "hm2Iv" : "hm2Grade"); if (e) toTop(e); }, 40); };
      if (Date.now() - lastPw < 900) go();
      window.addEventListener("awsaj-pathway", go); return function () { window.removeEventListener("awsaj-pathway", go); };
    }, []);
    return h("div", { className: "hm2-lessons", id: "maLessons" },
      h("section", { className: "hm2-panel", id: "hm2Grade", "data-hm2-panel": "grade", "aria-label": "Grade level pathway" },
        h("div", { className: "hm2-ph" }, h("b", null, "Grade level pathway"), h("span", null, "today's curriculum, grade by grade"),
          h("span", { className: "hm2-phr" },
            h("button", { type: "button", "data-act": "guides", title: "Guides: groups, units and when to give assessments, step by step", onClick: function (e) { if (window.AwsajGuides) window.AwsajGuides.open("groups", 0, e.currentTarget); else location.href = "guides.html"; } }, "Guides"))),
        h("div", { className: "hm2-pb" }, typeof MaGradeTiles === "function" ? h(MaGradeTiles, { onGo: props.onGo }) : null)),
      h("section", { className: "hm2-panel", id: "hm2Iv", "data-hm2-panel": "intervention", "aria-label": "Intervention pathway" },
        h("div", { className: "hm2-ph" }, h("b", null, "Intervention pathway"),
          h("div", { id: "maBanner", className: "hm2-phrule" }, window.AwsajWhen ? AwsajWhen.Rule(h) : null),
          h("span", { className: "hm2-phr" }, h("a", { href: "lessons/intervention/", "data-act": "allstrands" }, "All strands as a page"))),
        h("div", { className: "hm2-pb" }, typeof MaIntervention === "function" ? h(MaIntervention, { home: true }) : null)));   // re-audit 20 Dec (R07): the stray "Pick a grade or a strand" line is gone
  }
  // the footer: the old "Across the whole curriculum" tiles live on here as links, with About this site
  function Foot(props) {
    var P = [["howto", "How we teach"], ["extra", "Extra files"], ["assess", "Assessments"], ["track", "My Teaching"]];
    return h("footer", { className: "hm2-foot", "data-hm2-foot": 1 },
      h("span", { className: "hm2-fa" }, h("i", null, "E"), h("span", { className: "mono" }, "Elementary Math \u00b7 Doha \u00b7 SPED / ELL \u00b7 2026-2027")),
      h("nav", { "aria-label": "Across the whole curriculum" }, P.map(function (x) { return h("button", { key: x[0], type: "button", "data-hm2-page": x[0], onClick: function () { props.onGo({ p: x[0] }); window.scrollTo(0, 0); } }, x[1]); }),
        h("a", { href: "about.html", className: "hm2-about", "data-hm2-about": 1 }, "About this site \u203a")),
      h("small", { className: "hm2-copy" }, "\u00a9 2027 Cultivating the Digital"));
  }

  // ---------- the set-up writes: My Teaching's store, and the old awsaj_class kept in sync for older code
  function saveWho(name, grades) {
    var t = TT(), s = mtGet();
    if (t) t.store.setUp(name, grades, s.groups.map(function (g) { return Object.assign({}, g); }));
    var c = load();
    if (c) { c.name = name; c.grades = GRADE_IDS.filter(function (id) { return grades.indexOf(id) >= 0 || id === c.grade; }); if (grades.length && grades.indexOf(c.grade) < 0) c.grade = grades[0]; save(c); }
    else if (grades.length) save(clean({ name: name, grade: grades[0], grades: grades }));
    sSet({ s1: 1 });
  }
  function syncClass(name, grades, groups) {
    var c = load() || clean({}), gl = groups.filter(function (g) { return g.path !== "iv"; }), iv = groups.filter(function (g) { return g.path === "iv"; });
    c.name = name; var G = gl[0] ? gl[0].grade : iv[0] ? iv[0].follow : grades[0];
    c.grades = GRADE_IDS.filter(function (id) { return grades.indexOf(id) >= 0 || id === G; });
    if (G && G !== c.grade) { c.grade = G; c.taught = { grade: null, iv: null }; }
    if (gl[0]) c.pace = gl[0].pace || "Standard";
    if (iv[0]) { if (c.iv.strand !== iv[0].strand || c.iv.rung !== iv[0].start) c.iv = { strand: iv[0].strand, rung: iv[0].start, pace: c.iv.pace || "Standard", start: c.iv.start || curWeek() }; }
    else c.iv = { strand: "", rung: "", pace: "Standard", start: "" };
    c.teach = gl.length ? "grade" : iv.length ? "iv" : c.teach;
    if (c.grade) save(c);
  }

  // Ana, 31 Dec 2026: groups are made again for each domain or strand, after the strand assessment, and teachers practice making
  // them at the PD. This takes every group off this computer; the class stays, and Your path goes back to the strand assessment.
  // The button stands in the set-up (step 4) and in My groups (home/teaching.js), and asks first, with the names of the groups.
  function deleteGroups() {
    var t = TT(), s = mtGet(), c = load(); if (!t) return;
    t.store.setUp(s.name, s.grades, []); syncClass(s.name, s.grades, []);
    if (c && c.pace !== "Standard") { c = load(); c.pace = "Standard"; save(c); }   // the pace was a group's
    sSet({ a: "", aDom: "", s4: 0, chk: {} });
  }
  function DeleteGroups(props) {
    var ask = React.useState(false), gs = mtGet().groups, n = gs.length; if (!n) return null;
    var names = gs.map(function (g) { return g.name; }), list = n === 1 ? names[0] : names.slice(0, -1).join(", ") + " and " + names[n - 1];
    var k = gs.reduce(function (a, g) { return a + Object.keys(g.marks).filter(function (x) { return g.marks[x][0] === "t"; }).length; }, 0);
    return h("div", { className: "hm2-delg", "data-hm2-del": ask[0] ? "ask" : "off" }, !ask[0]
      ? h("button", { type: "button", className: "hm2-delb", "data-act": "delgroups", onClick: function () { ask[1](true); } }, "Delete my groups")
      : h("div", { role: "alertdialog", "aria-label": "Delete my groups" }, h("p", null, h("b", null, "Delete " + list + "?"), " " + (k ? "Their " + plural(k, "lesson") + " marked Taught " + (k === 1 ? "goes" : "go") + " too. " : "") + "This cannot be undone. After the next strand assessment, make new groups."),
        h("button", { type: "button", className: "hm2-delb yes", "data-act": "delgroupsyes", onClick: function () { deleteGroups(); props.onDone(); } }, "Yes, delete them"),
        h("button", { type: "button", className: "hm2-delb", "data-act": "delgroupsno", autoFocus: true, onClick: function () { ask[1](false); } }, "Keep them")));
  }

  // ---------- the set-up, step by step (34 A): one screen per step, in the bold look
  function yearOf(grade, D) {
    var t = TT(), td = tday(); if (!t || !t.lists || !D) return null;
    var L = t.lists(grade, "Standard", D); if (!L.length) return null;
    var cur = L[0]; L.forEach(function (x) { if (x.a <= td) cur = x; });
    var i = L.indexOf(cur), nx = L[i + 1] || null, xd = t.examDay ? t.examDay(cur) : cur.z, days = t.sdBetween ? t.sdBetween(td, xd) : 0;   // xd: the domain assessment's own day (Tim 23 Dec: every page shows the same day)
    var slugs = function (B) { return B ? (B.start || []).map(function (s) { return String(s.key).indexOf("strand:") === 0 ? s.key.slice(7) : ""; }).filter(Boolean) : []; };
    // the strand assessment to give: the domain now, or the next one when this domain has 10 school days or fewer left
    var aB = nx && slugs(nx).length && (cur.z < td || days <= 10) ? nx : cur;
    // the strand assessments of a domain that the calendar gives now: each comes before its strand is first taught, so a strand of a
    // later month (Statistics and Data, in Grades 1 and 2) waits. now: taught already, or in the next 10 school days; later: [[strand, day]]
    var split = function (B) {
      var A = slugs(B).map(function (sl) { return [sl, t.strandDay ? t.strandDay(B, sl, D) || B.a : B.a]; }), near = A.filter(function (x) { return x[1] <= td || !t.sdBetween || t.sdBetween(td, x[1]) <= 10; });
      if (!near.length && A.length) { var d0 = A.map(function (x) { return x[1]; }).sort()[0]; near = A.filter(function (x) { return x[1] === d0; }); }
      return { now: near.map(function (x) { return x[0]; }), later: A.filter(function (x) { return near.indexOf(x) < 0; }) };
    };
    // the day of a domain's first lesson: its strand assessment can take the days before it
    var first = function (B) { var q = B && t.sched ? t.sched(B)[0] : null; return q ? q.date : ""; };
    return { L: L, cur: cur, next: nx, xd: xd, left: days, aB: aB, slugs: slugs(aB), slugsOf: slugs, split: split, first: first };
  }
  var WK_ALL = function () { return weeks().length; };
  // an assessment's name on a Home card: a domain assessment says which domain (two can come in one week: Grade 3, 7 and 10 January)
  function nmOf(x) { return x ? x.full || x.name : ""; }
  function Seg2(props) {
    return h("div", { className: "hm2-seg", role: "group", "aria-label": props.label }, props.items.map(function (it) {
      return h("button", { key: it[0], type: "button", "aria-pressed": props.value === it[0], "data-hm2-seg": it[0], onClick: function () { props.onChange(it[0]); } }, it[1]); }));
  }
  // S05 A (23 Dec): "How to read the results" in 3 small steps (no second "rule": the RULE chip is about when to give it),
  // and Tim's note: the stop rule is a guide for the teacher's judgement, not a rule
  var JUDGE = "Stopping after 2 missed grades in a row is a guide. Use your judgment. A student can miss one grade and then pass the next, so always try the next grade. Ask: can they access grade level work? Think about class dynamics and resources too.";
  function ReadResults() {
    return h("div", { className: "hm2-read", "data-hm2-read": 1 }, h("b", { className: "hm2-readh" }, "How to read the results"),
      h("ol", { className: "hm2-read3" }, [["Give it", "Whole class, on Paper or On the board."], ["Mark it", "Use the Key. Count right answers per grade."],
        ["2 missed grades in a row: you can stop", "Missed = 0 or 1 right. Start at the first of the two. It is a guide: use your judgment."]].map(function (x, k) {
          return h("li", { key: k, className: k === 2 ? "stop" : null }, h("span", { className: "hm2-readn" }, h("i", null, k + 1), h("b", null, x[0])), h("small", null, x[1])); })));
  }
  function Guide10c() {
    return h("div", { className: "hm2-guide", "data-hm2-guide": 1 },
      h("p", { className: "hm2-judge", "data-hm2-judge": 4 }, h("b", null, "How to read the results: "), JUDGE),
      h("div", { className: "hm2-g3" }, [["Look at your class", ["It helps to put the marked papers in order of starting place. ", h("b", { key: 1 }, "Look for natural groupings:"), " students whose starting places sit close together."]],
        ["Think about class dynamics", ["Scores are one part. ", h("b", { key: 1 }, "Balance them with how your students work together."), " Whole-group learning is generally best when possible: it gives the most direct teaching time."]],
        ["Choose each group's pathway", ["It is recommended to form 1 to 3 groups. ", h("b", { key: 1 }, "You can change the number of groups and their pathways at any time.")]]].map(function (x, k) {
          return h("div", { key: k, className: "hm2-gc" }, h("div", { className: "hm2-gch" }, h("i", null, k + 1), x[0]), h("p", null, x[1])); })),
      h("div", { className: "hm2-g2" },
        h("div", { className: "hm2-gc gl" }, h("div", { className: "hm2-gch" }, "Grade level pathway", h("span", { className: "mono" }, "Generally best when students can access it")),
          h("p", null, "A good fit for students who ", h("b", null, "can access the grade level lessons"), ", even if they are low. Priority or Essential pacing and the support lessons can help.")),
        h("div", { className: "hm2-gc iv" }, h("div", { className: "hm2-gch" }, "Intervention pathway"),
          h("p", null, "Designed for students who are ", h("b", null, "more than 2 years behind"), " ", h("em", { className: "hm2-and" }, "and"), " ", h("b", null, "cannot access the grade level curriculum"), ". Generally, look for both."))),
      h("p", { className: "hm2-fine" }, "This is guidance, not a rule. You know your class best."));
  }
  var GCOL = ["#E86A5C", "#1F4E8C", "#2E8B57", "#8B7FC0", "#F2A24F", "#7FBFB4"];
  function Setup2(props) {
    var D = useMtData(), s0 = mtGet(), c0 = load(), ss = sGet();
    var st = React.useState(props.step || 0), step = st[0], setStep = st[1];
    var fs = React.useState(function () {
      var grades = s0.grades.length ? s0.grades.slice() : c0 ? c0.grades.slice() : [];
      return { name: s0.name || (c0 ? c0.name : ""), grades: grades, grade: (c0 && grades.indexOf(c0.grade) >= 0 ? c0.grade : grades[0]) || "", sched: ss.sched || "grade", aDom: "",
        groups: s0.groups.length ? s0.groups.map(function (g) { return Object.assign({}, g); }) : [] };
    }), f = fs[0];
    var set = function (o) { fs[1](Object.assign({}, f, o)); };
    var ref = React.useRef(null);
    React.useEffect(function () { var k = function (e) { if (e.key === "Escape" && !e.defaultPrevented) { e.preventDefault(); props.onClose(); } }; document.addEventListener("keydown", k); return function () { document.removeEventListener("keydown", k); }; }, []);
    React.useEffect(function () { if (ref.current) { ref.current.scrollTop = 0; var b = ref.current.querySelector("[data-hm2-focus]"); if (b) b.focus({ preventScroll: true }); } }, [step]);
    var G = f.grade || f.grades[0] || "", Y = G && D ? yearOf(G, D) : null, w = when(), nW = WK_ALL(), wN = parseInt(w.wk.slice(1), 10);
    var aB = Y ? (f.aDom && Y.L.find(function (x) { return x.id === f.aDom; })) || Y.aB : null, aTwo = Y && aB ? Y.split(aB) : { now: [], later: [] }, aSl = aTwo.now;
    var who = (f.name || "You") + (G ? " \u00b7 " + gradeOf(G).name : "");
    var go = function (k) {
      if (step === 0 && k > 0) { if (!f.grades.length) return; saveWho(f.name, f.grades); }
      if (step === 1 && k > 1) sSet({ s2: 1, sched: f.sched });
      setStep(k);
    };
    var gradeLabel = function (id) { return gradeOf(id).name; };
    // the poster for each step: [kicker, title, italic line, black block]
    var bb = [
      [h("span", { className: "mono" }, "Saved on this device"), h("div", { className: "hm2-big" }, h("b", null, "0"), h("em", { className: "serif" }, "student names.")), h("p", null, "Only your name and the names you give your groups.")],
      [h("span", { className: "mono" }, G ? gradeLabel(G) + " \u00b7 today " + niceD(w.today) : "The school year"), h("div", { className: "hm2-big" }, h("b", null, wN), h("em", { className: "serif" }, "of " + nW + " weeks.")), h("p", null, "Week " + wN + (typeof maWkDate === "function" ? " \u00b7 " + maWkDate(w.wk).replace(/ \u00b7 Q\d$/, "") : "") + ". From the school calendar.")],
      [h("span", { className: "mono" }, "How to read the results"), h("div", { className: "hm2-big" }, h("b", null, "2"), h("em", { className: "serif" }, "missed grades in a row? You can stop.")), h("p", null, "Missed = 0 or 1 right. Start at the first of the two. It is a guide. Give it before you make groups.")],
      [h("span", { className: "mono" }, "The guide"), h("div", { className: "hm2-big" }, h("b", null, "1"), h("em", { className: "serif" }, "to"), h("b", null, "3"), h("em", { className: "serif" }, "groups.")), h("p", null, "Recommended. You can change the number of groups and their pathways at any time.")]][step];
    var titles = [["Who you are", "your name and grades."], ["Where we are", "in the year."], ["Give the assessment", "before you make groups."], ["Make 1 to 3 groups", "from what you see in your class."]][step];
    var subs = [who, "Week " + wN + " of " + nW, ss.a === "given" ? "Given" : ss.a === "later" ? "Later \u00b7 To do" : "To do", ""];
    var check = props.mode === "check";
    // --- the step bodies
    var body;
    if (step === 0) body = h("div", { className: "hm2-sp one" },
      h("div", { className: "hm2-card" }, h("div", { className: "hm2-ch" }, h("i", null, 1), "Who you are", check ? h("span", { className: "hm2-chs" }, "Check my groups: is this still right?") : null),
        h("div", { className: "hm2-cb" },
          h("label", { className: "hm2-f" }, h("span", null, "Your name"), h("input", { type: "text", "data-hm2-focus": 1, "data-hm2-f": "name", value: f.name, maxLength: 40, placeholder: "e.g. Ms Noor", onChange: function (e) { set({ name: e.target.value }); } })),
          h("div", { className: "hm2-f" }, h("span", null, "Grades you teach (tap one or more)"),
            h("div", { className: "hm-grades", role: "group", "aria-label": "Grades you teach" }, GRADE_IDS.map(function (id) { var g = gradeOf(id), on = f.grades.indexOf(id) >= 0;
              return h("button", { key: id, type: "button", "data-hm2-grade": id, "aria-pressed": on, "aria-label": g.name, onClick: function () { var gs = on ? f.grades.filter(function (x) { return x !== id; }) : f.grades.concat(id); gs = GRADE_IDS.filter(function (x) { return gs.indexOf(x) >= 0; }); set({ grades: gs, grade: gs.indexOf(f.grade) >= 0 ? f.grade : gs[0] || "" }); }, style: { background: g.color, color: g.tone } }, short(id)); }))),
          h("p", { className: "hm2-fine" }, "No student names, ever. The site keeps group names only."))));
    else if (step === 1) {
      var tot = Y ? Y.L.reduce(function (a, B) { return a + B.wks.length; }, 0) : 0;
      body = h("div", { className: "hm2-sp" },
        f.grades.length > 1 ? h("div", { className: "hm2-gpick" }, h("span", null, "Show the year for"), h(Seg2, { label: "Grade", value: G, items: f.grades.map(function (id) { return [id, gradeLabel(id)]; }), onChange: function (v) { set({ grade: v, aDom: "" }); } })) : null,
        !Y ? h("p", { className: "hm2-fine" }, D ? "No calendar for this grade yet." : "Loading the calendar\u2026") : h(React.Fragment, null,
          h("div", { className: "hm2-year", "data-hm2-year": G, role: "list", "aria-label": gradeLabel(G) + ": the year" }, Y.L.map(function (B) {
            var now = B === Y.cur, col = typeof MA_DOM_COL !== "undefined" && MA_DOM_COL[B.dom] || "#E8DFCB";
            return h("div", { key: B.id, role: "listitem", className: "hm2-yb" + (now ? " now" : ""), style: { flex: B.wks.length + " 1 0", background: col } },
              h("b", null, B.name), h("small", null, B.wks[0] + (B.wks.length > 1 ? " to " + B.wks[B.wks.length - 1] : "")), now ? h("em", null, "You are here \u00b7 W" + String(wN).padStart(2, "0")) : null); })),
          h("div", { className: "hm2-y3" },
            h("div", { className: "hm2-card" }, h("div", { className: "hm2-ch" }, "Domain now"), h("div", { className: "hm2-cb" }, h("b", { className: "hm2-yn", "data-hm2-dom": Y.cur.id }, Y.cur.name), h("small", null, Y.cur.wks[0] + " to " + Y.cur.wks[Y.cur.wks.length - 1] + " \u00b7 " + niceD(Y.cur.a) + " to " + niceD(Y.cur.z) + (Y.first(Y.cur) > Y.cur.a ? ". It starts with the assessments. First lesson: " + niceD(Y.first(Y.cur)) + "." : "")))),
            h("div", { className: "hm2-card red" }, h("div", { className: "hm2-ch" }, "Domain assessment"), h("div", { className: "hm2-cb" }, h("b", { className: "hm2-yd", "data-hm2-exam": Y.xd }, niceD(Y.xd)), h("small", null, (Y.xd > Y.cur.z ? "The first school day after the last lesson of " : "The last school day of ") + Y.cur.name + (Y.left > 0 ? " \u00b7 in " + plural(Y.left, "school day") : Y.xd === tday() ? " \u00b7 today" : "")))),
            h("div", { className: "hm2-card" }, h("div", { className: "hm2-ch" }, "Next domain"), h("div", { className: "hm2-cb" }, Y.next ? h(React.Fragment, null, h("b", { className: "hm2-yn" }, Y.next.name), h("small", null, "Starts " + niceD(Y.next.a) + (Y.first(Y.next) > Y.next.a ? " with the assessments. First lesson: " + niceD(Y.first(Y.next)) : "") + ". Its strand assessment comes in step 3.")) : h("small", null, "This is the last domain of the year."))))),
        h("div", { className: "hm2-card" }, h("div", { className: "hm2-ch" }, "Schedule by", h("span", { className: "hm2-chs" }, "the stop day and test day for each group")),
          h("div", { className: "hm2-cb" }, h("div", { className: "hm2-sched", role: "group", "aria-label": "Schedule by" }, [["grade", "The grade level pathway", "Highly recommended"], ["pathway", "The Intervention pathway itself", ""], ["own", "My own dates", ""]].map(function (o) {
            return h("button", { key: o[0], type: "button", "aria-pressed": f.sched === o[0], "data-hm2-sched": o[0], onClick: function () { set({ sched: o[0] }); } }, h("b", null, o[1]), o[2] ? h("em", { className: "mono" }, o[2]) : null); })),
            h("p", { className: "hm2-fine" }, "The grade level pathway is highly recommended when any students are on it, because every strand is assessed at each transition. The Intervention pathway itself works when every group is on Intervention: teach each strand until its own weeks end, then give the strand retest. My own dates: set them on the strand page."))));
    } else if (step === 2) {
      var A = window.AwsajAssess, T = D && D.as ? D.as.T || {} : {};
      body = h("div", { className: "hm2-sp two" },
        h("div", { className: "hm2-card" }, h("div", { className: "hm2-ch" }, h("i", null, 3), "Strand assessment", aSl.length ? h("span", { className: "hm2-chs gold" }, aSl.map(function (sl) { return strandNm(D, sl); }).join(" \u00b7 ")) : null),
          h("div", { className: "hm2-cb" },
            Y && aB ? h("p", null, h("b", null, "Why this assessment now: "), aB === Y.cur ? Y.cur.name + " is the domain now, so give its strand assessment to the whole class."
              : Y.cur.name + " ends with the domain assessment on " + niceD(Y.xd) + ". Next is " + aB.name + ", so give its strand assessment to the whole class.") : h("p", { className: "hm2-fine" }, D ? "Choose a grade in step 1 to see which strand assessment to give." : "Loading\u2026"),
            Y && Y.next && Y.slugsOf(Y.next).length && Y.slugsOf(Y.cur).length ? h("div", { className: "hm2-gpick" }, h("span", null, "For the domain"), h(Seg2, { label: "Which domain", value: aB.id, items: [[Y.cur.id, "Now: " + Y.cur.name], [Y.next.id, "Next: " + Y.next.name]], onChange: function (v) { set({ aDom: v }); } })) : null,
            aSl.map(function (sl) { var p = A ? A.pick(A.strandTest(T, sl)) : {};
              return h("div", { key: sl, className: "hm2-sa", "data-hm2-strand": sl }, h("b", null, strandNm(D, sl)),
                A && A.block3 ? h("div", { dangerouslySetInnerHTML: { __html: A.block3([["Form A", p.A, p.AKey], ["Form B", p.B, p.BKey]]) } }) : null); }),
            aTwo.later.length ? h("p", { className: "hm2-fine", "data-hm2-slater": 1 }, h("b", null, "Later in this domain: "), aTwo.later.map(function (x) { return strandNm(D, x[0]) + ", " + niceD(x[1]); }).join(" \u00b7 ") + ". Give it then, before that strand is first taught.") : null,
            window.AwsajWhen ? AwsajWhen.Rule(h) : null,
            h(ReadResults, null),
            h("div", { className: "hm2-ex", "aria-label": "Example" }, h("span", { className: "mono" }, "Example"),
              [["K", "Go on", 1], ["1", "Go on", 1], ["2", "Missed \u00b7 start here", 2], ["3", "Missed \u00b7 stop", 2], ["4", "Not given", 0], ["5", "", 0]].map(function (x, k) {
                var g = gradeOf(GRADE_IDS[k + 1]);
                return h("span", { key: k, className: "hm2-exg s" + x[2] }, h("i", { style: { background: g.color, color: g.tone } }, x[0]), h("small", null, x[2] === 1 ? "\u2713 " + x[1] : x[1])); }),
              h("span", { className: "hm2-exr" }, h("small", null, "Starting place:"), h("b", null, "Grade 2"))),
            h("p", { className: "hm2-judge", "data-hm2-judge": 3 }, JUDGE),
            h("p", { className: "hm2-fine" }, "After the assessment: mark each paper and note each student's starting grade. You use these in step 4."),
            h("div", { className: "hm2-acts" },
              h("button", { type: "button", className: "hm2-black big" + (ss.a === "given" ? " on" : ""), "data-hm2-given": 1, "data-hm2-focus": 1, onClick: function () { sSet({ a: "given", aDom: aB ? G + ":" + aB.id : "" }); setStep(3); } }, "\u2713 I have given it"),
              h("button", { type: "button", className: "hm2-white big" + (ss.a === "later" ? " on" : ""), "data-hm2-later": 1, onClick: function () { sSet({ a: "later" }); setStep(3); } }, "I will give it later")))),
        h("div", { className: "hm2-card soft" }, h("div", { className: "hm2-ch" }, h("i", null, 4), "Make 1 to 3 groups"),
          h("div", { className: "hm2-cb" }, h("div", { className: "hm2-rec" }, h("b", null, "\u2713 Recommended: give the strand assessment first, then make 1 to 3 groups."), " Already know your groups? You can make them now. You can change the number of groups and their pathways at any time."),
            h("button", { type: "button", className: "hm2-white", "data-hm2-to4": 1, onClick: function () { if (ss.a !== "given") sSet({ a: "later" }); setStep(3); } }, "Make my groups now \u203a"))));
    } else {
      var SL = ((D && D.pw && D.pw.strands) || []);
      // Tim, 21 Dec: an Intervention group's strand follows the grade calendar it paces with: the unit that calendar teaches
      // now (or next), its strand picked for you and named in a short note. { unit, strand } or null
      var nowOf = function (gr) { var t = TT(); if (!gr || !t || !t.lists || !t.sched || !D) return null;
        try { var day = t.today(), L = t.lists(gr, "Standard", D).filter(function (x) { return x.kind !== "enrich"; }), UN = (D.as && D.as.IU && D.as.IU.units) || {};
          for (var k = 0; k < L.length; k++) { if (L[k].z < day) continue; var q = t.sched(L[k]).find(function (q) { return q.date >= day && q.x.unit && UN[q.x.unit]; });
            if (q) { var u = UN[q.x.unit], stop = (t.examDay ? t.examDay(L[k]) : "") || L[k].z, AWn = window.AwsajWhen;
              return { unit: u.name || q.x.unit, strand: u.strand_slug || "", dom: L[k].name, stop: stop, exam: !!(L[k].end && L[k].end.length),
                n: AWn && AWn.daysBefore ? AWn.daysBefore(day, stop) : null }; } }
        } catch (e) { } return null; };
      var ivFill = function (g, follow) { var n = nowOf(follow), o = { follow: follow };
        if (n && n.strand && (!g.strand || g.strandAuto)) { o.strand = n.strand; o.strandAuto = 1;
          var sr = SL.find(function (x) { return x.id === n.strand; }); if (g.start && sr && !sr.rungs.some(function (r) { return r.grade === g.start; })) o.start = ""; }
        return o; };
      var groups = f.groups, setG = function (i, o) { var a = groups.slice(); a[i] = Object.assign({}, a[i], o); set({ groups: a }); };
      var miss = function (g) { return !String(g.name || "").trim() ? "a name" : g.path === "iv" ? (!g.strand ? "a strand" : !g.start ? "a starting grade" : !g.follow ? "a calendar grade" : "") : (!g.grade ? "a grade" : ""); };
      var bad = groups.map(miss), ok = groups.length > 0 && bad.every(function (b) { return !b; });
      var gradesFor = f.grades.length ? f.grades : GRADE_IDS;
      var add = function () { set({ groups: groups.concat([{ id: "n" + Date.now().toString(36), name: "", path: "grade", grade: G, pace: "Standard", follow: G, color: GCOL[groups.length % GCOL.length] }]) }); };
      var saveAll = function () {
        var t = TT(), gs = groups.map(function (g) { var o = Object.assign({}, g, { id: /^n[0-9a-z]+$/.test(g.id || "") ? "" : g.id }); if (o.path !== "iv") delete o.follow; return o; });
        if (t) t.store.setUp(f.name, f.grades, gs);
        syncClass(f.name, f.grades, groups);
        var s = mtGet(), chk = Object.assign({}, sGet().chk || {});
        if (D && t) s.groups.forEach(function (g) { try { var v = t.view(g, D); chk[g.id + "|" + (v.cal ? v.cal.id : "") + "|" + (v.C ? v.C.id : "")] = 1;
          if (v.next && !g.ok[v.next.id]) { var okk = Object.assign({}, g.ok); okk[v.next.id] = 1; if (g.path === "iv") okk["pop:" + v.next.id] = 1; t.store.patch(g.id, { ok: okk }); } } catch (e) { } });
        sSet({ s1: 1, s2: 1, s4: 1, sched: f.sched, chk: chk });
        props.onClose(true);
      };
      body = h("div", { className: "hm2-sp two wide4" },
        h("div", { className: "hm2-card" }, h("div", { className: "hm2-ch" }, h("i", null, 4), "Make 1 to 3 groups and choose pathways"),
          h("div", { className: "hm2-cb" },
            h("div", { className: "hm2-rec", "data-hm2-rec": 1 }, h("b", null, "\u2713 Recommended: give the strand assessment first, then make 1 to 3 groups."), " Already know your groups? You can make them now. You can change the number of groups and their pathways at any time."),
            groups.map(function (g, i) { var sr = SL.find(function (x) { return x.id === g.strand; }), rungs = sr ? sr.rungs.map(function (r) { return r.grade; }) : GRADE_IDS;
              return h("div", { key: g.id || i, className: "hm2-grow", style: { "--gc": g.color || GCOL[i % GCOL.length] }, "data-hm2-group-row": i },
                h("div", { className: "hm2-gr1" },
                  h("label", { className: "hm2-f" }, h("span", null, "Group name"), h("input", { type: "text", value: g.name || "", maxLength: 40, placeholder: i === 0 ? "like Tigers" : i === 1 ? "like Falcons" : "like Lions", "data-hm2-f": "gname", "data-hm2-focus": i === 0 && !g.name ? 1 : null, onChange: function (e) { setG(i, { name: e.target.value }); } })),
                  h("div", { className: "hm2-f" }, h("span", null, "Pathway"), h(Seg2, { label: "Pathway for group " + (i + 1), value: g.path === "iv" ? "iv" : "grade", items: [["grade", "Grade level"], ["iv", "Intervention"]], onChange: function (v) { setG(i, v === "iv" ? Object.assign({ path: "iv" }, ivFill(g, g.follow || g.grade || G)) : { path: "grade", grade: g.grade || g.follow || G }); } })),
                  h("button", { type: "button", className: "hm2-x", "aria-label": "Remove group " + (g.name || i + 1), title: "Remove this group", onClick: function () { set({ groups: groups.filter(function (_, j) { return j !== i; }) }); } }, "\u00d7")),
                g.path !== "iv" ? h("div", { className: "hm2-gr2" },
                  h("label", { className: "hm2-f" }, h("span", null, "Grade"), h("select", { value: g.grade || "", "data-hm2-f": "grade", onChange: function (e) { setG(i, { grade: e.target.value }); } }, h("option", { value: "" }, "Choose\u2026"), gradesFor.map(function (id) { return h("option", { key: id, value: id }, gradeLabel(id)); }))),
                  h("div", { className: "hm2-f" }, h("span", null, "Pacing"), h(Seg2, { label: "Pacing", value: g.pace || "Standard", items: PACES.map(function (p) { return [p, p]; }), onChange: function (v) { setG(i, { pace: v }); } })))
                  : h("div", { className: "hm2-gr2" },
                    h("label", { className: "hm2-f" }, h("span", null, "Strand"), h("select", { value: g.strand || "", "data-hm2-f": "strand", onChange: function (e) { setG(i, { strand: e.target.value, strandAuto: 0 }); } }, h("option", { value: "" }, "Choose\u2026"), SL.map(function (x) { return h("option", { key: x.id, value: x.id }, x.name); }))),
                    h("label", { className: "hm2-f" }, h("span", null, "Starting grade"), h("select", { value: g.start || "", "data-hm2-f": "start", onChange: function (e) { setG(i, { start: e.target.value }); } }, h("option", { value: "" }, "Choose\u2026"), rungs.map(function (id) { return h("option", { key: id, value: id }, gradeLabel(id)); }))),
                    h("label", { className: "hm2-f" }, h("span", null, "Pacing with"), h("select", { value: g.follow || "", "data-hm2-f": "follow", onChange: function (e) { setG(i, ivFill(g, e.target.value)); } }, h("option", { value: "" }, "Choose\u2026"), gradesFor.map(function (id) { return h("option", { key: id, value: id }, gradeLabel(id) + " calendar"); }))),
                    (function () { var n = nowOf(g.follow); if (!n) return null; var sn = (SL.find(function (x) { return x.id === n.strand; }) || {}).name || n.strand, same = g.strand === n.strand;
                      return h("p", { className: "hm2-now", "data-hm2-now": i }, h("b", null, gradeLabel(g.follow) + " calendar now: "), "Unit: " + n.unit + " \u00b7 Strand: " + sn + ". ",
                        n.stop ? h("span", { "data-hm2-stop": i }, h("b", null, "Stops: "), (n.exam ? "domain assessment " : "last lesson day ") + niceD(n.stop) + (n.n != null ? " (" + n.n + (n.n === 1 ? " school day" : " school days") + " from today)" : "") + ". ") : null,
                        same ? h("span", null, "Strand picked to match.") : h("button", { type: "button", className: "hm-link-btn", "data-hm2-usenow": i, onClick: function () { setG(i, { strand: n.strand, strandAuto: 1 }); } }, "Use this strand")); })()));
            }),
            h("div", { className: "hm2-acts" },
              groups.length < 3 ? h("button", { type: "button", className: "hm2-white", "data-hm2-add": 1, onClick: add }, "+ Add a group (up to 3)") : null,
              h("button", { type: "button", className: "hm2-gold", "data-hm2-save": 1, disabled: !ok, onClick: saveAll }, "Save and start teaching \u203a"),
              h("span", { className: "hm2-fine" }, ok ? "Saved on this computer only. No student names." : groups.length ? "Save wakes up when " + (String((groups[bad.findIndex(Boolean)] || {}).name || "").trim() || "each group") + " has " + bad.find(Boolean) + "." : s0.groups.length ? "To take every group off, tap Delete my groups." : "Add a group to start.")),
            h(DeleteGroups, { onDone: function () { props.onClose(true); } }))),
        h("div", { className: "hm2-card soft" }, h("div", { className: "hm2-ch" }, "After the strand assessment: how to group"), h("div", { className: "hm2-cb" }, h(Guide10c, null))));
    }
    var canNext = step === 0 ? f.grades.length > 0 : true;
    return h("div", { className: "hm2-setup", ref: ref, role: "dialog", "aria-modal": "true", "aria-label": "Set-up: " + titles[0] + ". Your path, step " + (step + 1) + " of 6", "data-hm2-setup": step + 1 },
      h("div", { className: "hm2-sbar" }, h("button", { type: "button", className: "hm2-lk", "data-hm2-close": 1, onClick: function () { props.onClose(); } }, "\u2039 Back to Home"), h("span", { className: "mono" }, "Set-up \u00b7 saved on this computer only")),
      h("div", { className: "hm2-poster" },
        h("div", { className: "hm2-pl" }, h("span", { className: "mono", "data-hm2-kicker": 1 }, "Set-up" + (f.name ? " \u00b7 " + f.name : "") + (G ? (f.name ? ", " : " \u00b7 ") + gradeLabel(G) : "")),   // S04 A: one counter, on Your path below
          h("h2", null, titles[0]), h("em", { className: "serif" }, titles[1])),
        h("div", { className: "hm2-pr" }, bb)),
      h("div", { className: "hm2-pathbar" }, h("div", { className: "hm2-pbk mono" }, h("span", null, "Your path"), h("span", { className: "gold" }, "Step " + (step + 1) + " of 6")),
        // S04 A: a bracket over steps 1 to 4 (the set-up); steps 5 and 6 come after set-up (dashed)
        h("div", { className: "hm2-pbw" }, h("div", { className: "hm2-pbr", "aria-hidden": "true" }, h("span", { className: "su", "data-hm2-bracket": "setup" }, h("em", { className: "mono" }, "Set-up: steps 1 to 4")),
          h("span", { className: "af", "data-hm2-bracket": "after" }, h("em", { className: "mono" }, "After set-up"))),
        h("ol", null, STEPS.map(function (n, k) { var cls = (k < step ? (k === 2 && ss.a !== "given" ? "todo" : "done") : k === step ? "now" : "") + (k >= 4 ? " after" : "");   // R04: "later" is not done; nor is a step 3 that was passed over
          return h("li", { key: k, className: cls.trim(), title: k >= 4 ? "After set-up" : null }, k < 4 ? h("button", { type: "button", "data-hm2-goto": k + 1, onClick: function () { if (k <= 1 || f.grades.length) go(k); } }, h("i", null, cls === "done" ? "\u2713" : k + 1), h("b", null, k === 0 && check ? "Check my groups" : n), subs[k] && k < step ? h("small", null, subs[k]) : null)
            : h("span", null, h("i", null, k + 1), h("b", null, n))); }))),
        h("p", { className: "hm2-loopn" }, "\u21bb New domain: back to step 2. Assess again, check the groups.")),
      h("div", { className: "hm2-sbody" }, body,
        h("div", { className: "hm2-nav" },
          step > 0 ? h("button", { type: "button", className: "hm2-white", "data-hm2-back": 1, onClick: function () { setStep(step - 1); } }, "\u2039 Back") : h("span", null),
          step === 0 ? h("button", { type: "button", className: "hm2-gold", "data-hm2-next": 1, disabled: !canNext, onClick: function () { go(1); } }, canNext ? "Next: where we are in the year \u203a" : "Tap a grade first")
            : step === 1 ? h("button", { type: "button", className: "hm2-gold", "data-hm2-next": 1, onClick: function () { go(2); } }, "Next: the strand assessment \u203a")
              : step === 2 ? h("span", { className: "hm2-fine" }, "Press \u201cI have given it\u201d or \u201cI will give it later\u201d to go on.") : h("span", null))));
  }
  var host2 = null, root2 = null;
  function openSetup2(step, mode) {
    if (!host2) { host2 = document.createElement("div"); host2.id = "hm2SetupHost"; document.body.appendChild(host2); root2 = ReactDOM.createRoot(host2); }
    var back = document.activeElement, y = window.scrollY;
    document.documentElement.classList.add("hm2-lock");
    root2.render(h(Setup2, { key: Date.now(), step: step || 0, mode: mode || "", onClose: function (saved) { close(saved); } }));
    function close(saved) {
      root2.render(null); document.documentElement.classList.remove("hm2-lock");
      if (saved) setTimeout(function () { var e = document.getElementById("hm2Row") || document.getElementById("hm2Groups"); if (e) toTop(e); }, 120);
      else { window.scrollTo(0, y); try { if (back && back.focus) back.focus({ preventScroll: true }); } catch (e) { } }
    }
  }

  // ---------- the top of Home: Your path (one of the three moments), then Current groups or Today
  function HomeTop(props) {
    var c = props.c, banner = props.banner;
    useEvents([SEV, "awsaj-teaching-change"]);
    if (window.AwsajNext) window.AwsajNext.useData();   // drawn again when the one next step is ready
    var D = useMtData(), s = sGet(), mt = mtGet(), groups = mt.groups;
    var os = React.useState(false), open = os[0], setOpen = os[1];
    var t = TT();
    var Is = groups.length && D && t ? groups.map(function (g) { try { return gInfo(g, D, s); } catch (e) { return null; } }).filter(Boolean) : [];
    var name = mt.name || (c ? c.name : "");
    var path;
    var fresh = !groups.length && !c && !mt.name && !mt.grades.length, ended = false;
    if (!groups.length) {
      if (!fresh) { var cur = s.s2 ? (s.a ? 3 : 2) : 1, lat = s.a === "later";
        path = open ? h(BigPath, { mode: "open", cur: cur, later: lat, onGo: props.onGo, onFold: function () { setOpen(false); } })
          : h(SlimPath, { cur: cur, later: lat, onGo: props.onGo, onOpen: function () { setOpen(true); }, sub: cur === 2 ? "Give it before you make groups." : cur === 3 ? "Then each group shows here." : "The set-up has 4 short steps.", go: "Continue the set-up \u203a" }); }
    } else if (Is.length) {
      var E = Is.filter(function (I) { return I.ended; });
      if (E.length) {
        ended = true; var e0 = E[0], Y = yearOf(e0.v.iv ? e0.g.follow : e0.g.grade, D);
        path = h(BigPath, { mode: "ended", cur: 0, onGo: props.onGo, who: E.map(function (I) { return I.g.name; }).join(", "),
          endTxt: (e0.v.C ? e0.v.C.name + " is finished. " : "") + (Y && Y.next && Y.next !== e0.v.C ? "Next unit: " + Y.next.name + "." : "") });
      } else {
        var I0 = Is[0], C = I0.v.C, latG = Is.some(function (I) { return I.later; });
        path = open ? h(BigPath, { mode: "open", cur: I0.step, later: latG, onGo: props.onGo, onFold: function () { setOpen(false); } })
          : h(SlimPath, { cur: I0.step, later: latG, onGo: props.onGo, onOpen: function () { setOpen(true); }, sub: [C ? C.name : "", I0.left ? plural(I0.left, "lesson") + " left" : ""].filter(Boolean).join(" \u00b7 ") + (Is.length > 1 ? " (" + I0.g.name + ")" : "") });
      }
    }
    // R08 B: before any group is saved, "Current groups" shows one card for the class in the same style (the old Today card is gone
    // from Home; Print today's pack sits folded on this card)
    var CI = null;
    if (!groups.length && c && c.grade && D && t) { try {
      var pg = { id: "_class", name: "Your class (no groups yet)", path: "grade", grade: c.grade, pace: PACES.indexOf(c.pace) >= 0 ? c.pace : "Standard", since: tday(), dom: "",
        marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {}, color: gradeOf(c.grade).color };
      var cur0 = s.s2 ? (s.a ? 3 : 2) : 1;
      CI = Object.assign(gInfo(pg, D, s), { step: cur0, ended: false, due: false, name: STEPS[cur0],
        next: cur0 === 3 ? "Next: make 1 to 3 groups and choose pathways" : cur0 === 2 ? "Next: give the strand assessment, then make groups" : "Next: where we are in the year" });
      if (s.a !== "later") { CI.later = false; CI.todo = []; }
    } catch (e) { CI = null; } }
    var main = groups.length ? (Is.length ? h(CurrentGroups, { Is: Is.slice(0, 3), total: groups.length, D: D, c: c, name: name, onGo: props.onGo }) : h("p", { className: "hm2-fine", style: { padding: "12px 0" } }, "Loading your groups\u2026"))
      : c ? (CI ? h(CurrentGroups, { Is: [], cls: CI, total: 0, D: D, c: c, name: name, onGo: props.onGo }) : h("p", { className: "hm2-fine", style: { padding: "12px 0" } }, D ? "No calendar for this grade yet." : "Loading your class\u2026")) : null;
    var A = { id: "maClass", className: "hm-wrap hm2", "data-class": c ? c.grade : "none", "data-hm2-groups": groups.length };
    if (props.view === "groups" && !fresh) return h("section", A, banner,
      h("button", { type: "button", className: "hm2-white hm2-back", "data-act": "homeback", onClick: closeGroupsView }, "\u2039 Back to all grades and strands"),
      ended ? path : null, main, ended ? null : h("div", { className: "hm2-pathw" }, path));
    var row = fresh ? h(StartRow, { step: 0 }) : groups.length ? (Is.length ? h(GroupsRow, { Is: Is.slice(0, 3), total: groups.length, D: D, onGo: props.onGo }) : h("div", { className: "hm2-row wait" }, "Loading your groups\u2026"))
      : CI ? h(GroupsRow, { Is: [], cls: CI, total: 0, D: D, onGo: props.onGo, step: CI.step }) : c && !D ? h("div", { className: "hm2-row wait" }, "Loading your class\u2026") : h(StartRow, { step: s.s2 ? (s.a ? 3 : 2) : 1 });
    return h("section", A, banner, row);
  }

  // a lesson opened from a class's calendar takes that grade with it (?cg=G4), so its title slide shows the class's grade
  // (lessons/player/seqbar.js titleLine). A support lesson is not on the calendar: it takes none.
  ["pointerdown", "click"].forEach(function (ev) { document.addEventListener(ev, function (e) {
    var a = e.target && e.target.closest && e.target.closest("a[href]"), c = a && a.closest("[data-cal-grade]"), m = a && /^(lessons\/[^\/?#]+\/(?:[a-z]+\.html)?)(\?[^#]*)?(#.*)?$/.exec(a.getAttribute("href") || "");
    if (!c || !m || /^lessons\/(paper|papers|tests|intervention|fluency|player)\//.test(m[1]) || a.closest("[data-support-row]") || /[?&]cg=/.test(m[2] || "")) return;
    var row = a.closest("[data-std-lesson-row]"); if (row && !row.getAttribute("data-week")) return;   // Standards: a lesson not on this year's calendar
    a.setAttribute("href", m[1] + (m[2] ? m[2] + "&" : "?") + "cg=" + c.getAttribute("data-cal-grade") + (m[3] || ""));
  }, true); });

  window.AwsajHome = { DeleteGroups: DeleteGroups, switchGrade: switchGrade, load: load, save: save, clean: clean, toHash: toHash, fromHash: fromHash, link: link, openSetup: openSetup, useClass: useClass, PaceChip: PaceChip, ClassCard: ClassCard, Today: Today, when: when, gradeWeek: gradeWeek, rungWeek: rungWeek, dayLesson: dayLesson, yearAssessments: yearAssessments, loadQuizzes: loadQuizzes, openCalendar: openCalendar, openParts: openParts, partsLesson: function () { return partsL; }, TeachParts: TeachParts, gradeSeq: gradeSeq, ivSeq: ivSeq, place: place, taughtAt: taughtAt, groupPlan: groupPlan, ownsLessons: true, openSetup2: openSetup2, setupState: sGet, go: function (o) { if (lastGo) lastGo(o); }, STEPS: STEPS, PACES: PACES, ASSESS: ASSESS, GROUPS: GROUPS };
})();
