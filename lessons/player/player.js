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
/* Awsaj lesson player: one shared script for every customized lesson.
   A lesson page holds its slides (<section data-sec="...">) and sets window.LESSON:
     { id, grade, gradeName, title, wrm, ccss, tools: [...], notes: [...per slide],
       guide: { "Title": html, "Warm-up": html, ..., "Sheet": html }, guideSrc, sheet: "sheet.pdf" }
   Slides: arrow keys, pen / highlighter / eraser, maths tools, Answer button, teacher notes (N), Guide D (G).
   Two views, Slides | Sheet (Tim, 28 Nov). Sheet (S): the student sheet (sheet.html, or the sheet PDF page by page when
   a lesson has no sheet.html), to write on with the same pens; Print saves a marked copy; ↗ PDF opens sheet.pdf.
   Feedback (K): a note on the exact slide or sheet page, sent to the site tracker (kept on this device until it can be sent).
   Ink, pieces and sheet marks are saved in this browser only (localStorage). */
(function () {
  'use strict';
  const L = window.LESSON || {};
  const DECK = 'lesson:' + (L.id || location.pathname);
  const TRACKER = 'https://awsaj-math-tracker-api.tjm-my-worker.workers.dev';
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const PLAYER_DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  // the Google Site frame fix (framefix.js, Tim 17 Dec): loaded first thing, so no scroll in the lesson moves the Google Site page
  if (PLAYER_DIR && !window.AwsajFrameFix) { const ff = document.createElement('script'); ff.src = PLAYER_DIR + 'framefix.js'; (document.head || document.documentElement).appendChild(ff); }
  const NOTES = L.notes || [];
  const LESSON_TOOLS = L.tools || ['hundred'];
  const $ = id => document.getElementById(id);
  /* ---------- New layout A+ ("Calm stage with tabs", lessons/_kit/handoff/team/APLUS.md): ON by default; off when chosen in ⚙ Settings
     (remembered on this device) or asked for with ?layout=aplus (?layout=classic turns it off again). aplus.js + aplus.css
     are loaded at the end; until they are ready the old bars stay hidden, so the page does not flash. */
  const APLUS = (() => {
    try {
      const q = (location.search.match(/[?&]layout=(\w+)/) || [])[1];
      if (q) localStorage.setItem('awsajPlayer:layout', q === 'aplus' ? 'aplus' : 'classic');
      const v = localStorage.getItem('awsajPlayer:layout');
      // A+ is the default (Tim, 28 Nov); ⚙ Settings or ?layout=classic keeps the old layout. Automated test browsers
      // (navigator.webdriver) stay classic unless a test asks for A+, so the classic suites keep testing what they test.
      return v ? v === 'aplus' : !navigator.webdriver;
    } catch (e) { return !/[?&]layout=classic\b/.test(location.search) && !navigator.webdriver; }
  })();
  if (APLUS && PLAYER_DIR) {
    document.documentElement.classList.add('aplus', 'aplus-boot');
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'aplus.css'; document.head.appendChild(l);
    if (!window.AwsajLooks) { const lk = document.createElement('script'); lk.src = PLAYER_DIR + 'looks.js'; document.head.appendChild(lk); }   // Light / Dark / Soft lavender (looks.js, wave 3)
  }

  /* ---------- icons: Lucide (vendor/lucide.js, loaded by tools.js; ISC), the one set for every button (lessons/_kit/handoff/ICONS.md) ---------- */
  const LU = (n, cls) => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' + (cls ? ' ' + cls : '') }) : '';
  const LUW = (n, word) => LU(n) + (word ? `<span class="luw">${word}</span>` : '');      // an icon and its word

  // pen colours (Tim, 5 Dec, night): the four pen colours, then every Magic color colour not already there (no two reds,
  // greens or blues). magic.js has the same Magic color list.
  // black and the Magic color palette's colours (magic.js COLORS, Tim 6 Dec)
  const PEN_COLORS = [['#111111', 'Black'], ['#E53935', 'Red'], ['#FB8C00', 'Orange'], ['#FDD835', 'Yellow'], ['#43A047', 'Green'], ['#1E88E5', 'Blue'], ['#D81B60', 'Pink']];
  /* ---------- page furniture (toolbar, panels) ---------- */
  document.body.insertAdjacentHTML('beforeend', `
<div id="sheet"></div>
<div id="notes"></div>
<div id="more"></div>
<div id="guide"><div class="gh"><span id="guideTitle">Guide D</span><span class="gpos" title="Where the guide goes"><button data-p="side" title="Guide at the side">${LU('panel-right')}</button><button data-p="top" title="Guide at the top">${LU('panel-top')}</button><button data-p="bottom" title="Guide at the bottom">${LU('panel-bottom')}</button></span><button id="guideX" title="Hide Guide D (G)">${LU('x')}</button></div><div class="gb" id="guideBody"></div><div class="gsrc" id="guideSrc"></div></div>
<div id="fbm"><div class="box">
  <h3>${LU('message-square')} Feedback</h3>
  <div class="fbscope" id="fbScope" role="tablist" aria-label="What is this feedback about?"><button type="button" data-s="problem">This problem</button><button type="button" data-s="tool">This tool</button><button type="button" data-s="slide">This slide</button><button type="button" data-s="general">General</button></div>
  <div class="where" id="fbWhere"></div>
  <div id="fbOn"><div class="fbon"><span>Feedback on: <b id="fbOnLabel"></b></span></div><div id="fbOnText"></div><div id="fbOnTool"></div></div>
  <div class="fbask" id="fbAsk"></div>
  <div class="fbtags" id="fbTags" role="group" aria-label="What kind?"></div>
  <label>Your note <b class="fbnm">Do not write student names.</b><textarea id="fbText" maxlength="4000" placeholder="What should change? Be as specific as you can."></textarea></label>
  <p class="fbsent" id="fbOnSent"></p>
  <label id="fbNameRow">Teacher name (optional)<input id="fbName" placeholder="So we can ask you about it"></label>
  <div class="fbwait" id="fbWait"></div>
  <div class="row"><button id="fbCancel">Cancel</button><button class="go" id="fbSend">Send</button></div><div class="msg" id="fbMsg"></div>
</div></div>
<div id="toast"></div>
<div id="bar">
  <button id="fs" title="Full screen (F)">${LUW('maximize', 'Full screen')}</button>
  <span class="sep"></span>
  <button id="prev" title="Previous (←)">${LU('chevron-left')}</button><span id="count"></span><button id="next" title="Next (→)">${LU('chevron-right')}</button>
  <span class="pick" title="Pick a problem, even with the pen on (arrow keys)"><button id="pkUp" title="Previous problem (↑)">${LU('chevron-up')}</button><button id="pkDn" title="Next problem (↓)">${LU('chevron-down')}</button><button id="pkBig" title="Show the picked You Do problem big (Enter)">${LU('maximize-2')}</button></span>
  <span class="sep"></span>
  <span class="modeseg" title="Switch between the slides and the student sheet (S)"><button id="modeSlides" class="on">${LUW('presentation', 'Slides')}</button><button id="modeSheet" title="Sheet: the student sheet, to write on (S)">${LUW('file-text', 'Sheet')}</button></span><button id="modeBtn" hidden></button>
  <span class="sep"></span>
  <button data-tool="point" class="on" title="Pointer (Esc)">${LU('pointer')}</button>
  <button data-tool="pen" title="Pen (P)">${LU('pen-line')}</button>
  ${PEN_COLORS.map(([c, n], i) => `<button class="sw${i ? '' : ' on'}" data-col="${c}" title="${n} pen" style="background:${c}"></button>`).join('')}
  <span class="sizes" title="Pencil size ([ and ] keys)"><button class="sz" data-sz="0" title="Thin pencil"><i style="width:4px;height:4px"></i></button><button class="sz" data-sz="1" title="Medium pencil"><i style="width:9px;height:9px"></i></button><button class="sz" data-sz="2" title="Thick pencil"><i style="width:16px;height:16px"></i></button></span>
  <button data-tool="hl" title="Highlighter (H)">${LU('highlighter')}</button>
  <button data-tool="eraser" title="Eraser (E)">${LU('eraser')}</button>
  <button id="undo" title="Undo (Ctrl+Z)">${LU('undo-2')}</button>
  <button id="redo" title="Redo (Ctrl+Y)">${LU('redo-2')}</button>
  <button id="clear" title="Clear ink on this slide or page">${LU('trash-2')}</button>
  <span class="sep"></span>
  <span id="lessonTools" hidden></span>
  <button id="moreBtn" class="toolsbtn" title="Math tools for this lesson and the tool library">${LUW('toolbox', 'Tools')}${LU('chevron-down', 'lu-s')}</button>
  <span class="sep"></span>
  <span class="grp" id="slideBtns"><button id="prtBtn" title="Print: the student sheet, the guide, the checklist">${LUW('printer', 'Print')}</button><button id="ansBtn">${LUW('eye', 'Answer')}</button><button id="notesBtn" hidden title="Teacher notes (N)">${LU('notepad-text')}</button></span>
  <span class="grp" id="sheetBtns" style="display:none"><button id="printBtn" title="Print, or save the marked sheet as a PDF">${LUW('printer', 'Print')}</button><a id="pdfLink" target="_blank" rel="noopener" title="Open the PDF: the blank student sheet, in a new tab"><button>${LUW('file-down', 'Open the PDF')}</button></a></span>
  <button id="xpBtn" hidden title="Extra Practice: the problems that did not fit on the sheet (X)">${LU('plus')}<span class="xl"> Extra</span></button>
  <button id="guideBtn" title="Guide D teaching notes (G)">${LUW('notebook-text', 'Guide')}</button>
  <button id="fbBtn" class="fb" title="Feedback on this slide or page (K)">${LU('message-square')}<span id="fbCt"></span></button>
</div>`);

  const slides = [...document.querySelectorAll('#stage section')];
  // Talk first (We Do 1): its words are two students' answers, not the problem's. They live in a shadow root, so that Steps, Show me,
  // Show answer and the tools read the problem alone, as before
  const TALK_CSS = '.tfq{display:flex;align-items:center;justify-content:space-between;gap:30px;font-size:50px;font-weight:700;line-height:1.15;margin:0 0 12px}.tfq small{font-size:30px;font-weight:400;color:#33473a;background:#e3f0e4;border-radius:30px;padding:8px 24px}.tfr{display:grid;grid-template-columns:1fr 1fr;gap:28px}.tfc{border:5px solid #1F5FA8;border-radius:22px;background:#fff;padding:10px 26px 14px;text-align:center;min-width:0;box-sizing:border-box}.tfc+.tfc{border-color:#C85A00}.tfc i{display:block;font-style:normal;font-weight:700;font-size:34px;line-height:1.2;color:#1a1a1a}.tfc p{margin:2px 0 0;font-size:46px;font-weight:700;line-height:1.2;color:#0D47A1}.tfc p.s1{font-size:38px}.tfc p.s2{font-size:31px}.tfs{margin:14px 96px 0 0;background:#e3f0e4;border-radius:16px;padding:10px 26px;font-size:40px;line-height:1.25}.tfl{display:inline-block;width:190px;height:1em;border-bottom:4px solid #1a1a1a;vertical-align:baseline;margin:0 8px}.tfl.w{width:330px}.tfc.ok{outline:var(--tfok,none);outline-offset:3px}.sfrac{display:inline-block;vertical-align:middle;text-align:center;line-height:1.05;margin:0 .08em}.sfrac>.fn,.sfrac>.fd{display:block;padding:0 .12em}.sfrac>.fd{border-top:.07em solid currentColor}';
  slides.forEach(sec => sec.querySelectorAll(':scope > .talkf').forEach(t => { if (t.shadowRoot || !t.attachShadow) return; const h = t.innerHTML; t.textContent = ''; t.attachShadow({ mode: 'open' }).innerHTML = '<style>' + TALK_CSS + '</style>' + h; }));
  // Talk first hides the line with the boxes or the choices (player.css), so directions about that line go too: "Complete the sentence." with no sentence to complete. The words stay in the page.
  const TALK_GO = /(?:Complete|Complete the (?:sentences?|facts|addition)|Finish the facts)\.\s*/g, TALK_GO2 = /(?:Circle (?:the (?:words?|name|unit|turn)|its name|Yes or No|True or False)|Write (?:the (?:mass|time|answer|new coordinates|number sentence)|<, > or =))\.\s*/g;
  slides.forEach(sec => { if (!sec.classList.contains('tfone') || !sec.querySelector(':scope > .talkf')) return; const pr = sec.querySelector('.prompt, .etxt, .qtxt'); if (!pr) return;
    const cut = (re, all) => { const w = document.createTreeWalker(pr, NodeFilter.SHOW_TEXT), T = []; while (w.nextNode()) T.push(w.currentNode);
      T.forEach(t => { if (t.parentNode.closest('.tfgo, style, svg')) return; re.lastIndex = 0; const m = re.exec(t.data); if (!m || (m.index && !/[.?!”"]\s*$/.test(t.data.slice(0, m.index)))) return; const alone = pr.textContent.trim() === m[0].trim(); if (alone && !all) return;
        const g = t.splitText(m.index); g.splitText(m[0].length); const s = document.createElement('span'); s.className = 'tfgo' + (alone ? ' alone' : ''); g.replaceWith(s); const b = document.createElement('span'); b.append(g); s.append(b); }); };
    cut(TALK_GO, true); cut(TALK_GO2, false); const go = pr.querySelectorAll('.tfgo'); if (go.length && pr.textContent.replace(/\s+/g, '') === [...go].map(g => g.textContent).join('').replace(/\s+/g, '')) go[0].classList.add('alone'); });
  // two or more sums side by side in one line ("45 + 16 = [ ]    45 − 16 = [ ]"): each sum is kept whole, so a full line
  // breaks between the sums, never inside one (final audit, 23 Dec: "45 − 16" ended a line and "= [ ]" began the next)
  (function keepSums() {
    const GAP = /[ \u2002\u2003]*(?:\u00a0[ \u00a0\u2002\u2003]+| [ \u00a0\u2002\u2003]+)/;
    slides.forEach(s => s.querySelectorAll('.frame').forEach(f => {
      if (!GAP.test(f.textContent)) return;
      const runs = [[]];
      [...f.childNodes].forEach(n => {
        if (n.nodeType === 1 && (n.tagName === 'BR' || n.tagName === 'DIV' || n.tagName === 'P')) { runs.push([]); return; }
        while (n.nodeType === 3) {
          const m = n.data.includes('\n') ? null : GAP.exec(n.data); if (!m) break;
          const gap = m.index ? n.splitText(m.index) : n, rest = gap.data.length > m[0].length ? gap.splitText(m[0].length) : null;
          if (gap !== n) runs[runs.length - 1].push(n);
          runs.push([]); if (!rest) return; n = rest;
        }
        runs[runs.length - 1].push(n);
      });
      const sum = r => { const x = r.map(n => n.textContent).join(''); return /[=<>]/.test(x) && x.length < 60 && !r.some(n => n.nodeType === 1 && n.querySelector('svg, img')); };
      if (runs.filter(r => r.length).length < 2) return;
      runs.filter(r => r.length > 1 && sum(r)).forEach(r => { const w = document.createElement('span'); w.className = 'eqkeep'; r[0].before(w); w.append(...r); });
    }));
  })();
  // You Do rows with a drawing: the rendered .q is a flex column (words over the drawing), so each text run and fraction
  // of the words was its own stacked line ("Find / 1/2 / + / 1/4"). Keep the words before the drawing in one line box.
  function yqWrap(root) {
    root.querySelectorAll('.ylist li.ypic > .q, .ylist li.ypicw > .q').forEach(q => {
      const mini = q.querySelector(':scope > .ymini'); if (!mini || q.querySelector(':scope > .yq')) return;
      const lead = []; for (let n = q.firstChild; n && n !== mini; n = n.nextSibling) lead.push(n);
      if (!lead.some(n => n.nodeType === 1 || n.nodeValue.trim())) return;
      const w = document.createElement('span'); w.className = 'yq'; q.insertBefore(w, lead[0]); lead.forEach(n => w.appendChild(n));
    });
  }
  yqWrap(document);
  // You Do rows with 2 or more sums, each with its own True and False: a sum and its choices stay together on one line (.ywr), so
  // a choice never stands beside the wrong sum when the row is too long for one line
  document.querySelectorAll('.ylist .yw').forEach(y => {
    const pick = n => n.nodeType === 1 && n.matches('.spick, .sch'), runs = []; let on = null, seen = false;
    [...y.childNodes].forEach(n => { const gap = n.nodeType === 3 && !n.data.replace(/\u00a0/g, ' ').trim(); if (!on || (seen && !pick(n) && !gap)) { runs.push(on = []); seen = false; } on.push(n); if (pick(n)) seen = true; });
    if (runs.length < 2 || !runs.every(r => r.filter(pick).length > 1 && !pick(r[0]))) return;
    runs.forEach(r => { const w = document.createElement('span'); w.className = 'ywr'; y.insertBefore(w, r[0]); w.append(...r); const t = w.firstChild; if (t.nodeType === 3) t.data = t.data.replace(/^[\s\u00a0]+/, ''); y.insertBefore(document.createTextNode(' '), w); });
  });
  // a drawing made of smaller drawings: the list's own size for a drawing is for the outer one only, the small ones keep theirs
  document.querySelectorAll('.ylist .ymini svg svg').forEach(v => { ['width', 'height'].forEach(a => { const n = parseFloat(v.getAttribute(a)); if (n) v.style[a] = n + 'px'; }); v.style.maxWidth = v.style.maxHeight = 'none'; });
  const stage = $('stage'), ink = $('ink'), ctx = ink.getContext('2d');
  const manip = $('manip'), paper = $('paper');
  let cur = 0, tool = 'point', color = '#111111', scale = 1, mode = 'slides';
  const store = (k, v) => { try { localStorage.setItem(DECK + ':' + k, JSON.stringify(v)); } catch (e) { } };
  const load = (k, d) => { try { const v = localStorage.getItem(DECK + ':' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  let strokes = load('ink', {}), pieces = load('pieces', {}), sheetInk = load('sheet', {});
  // pencil size: thin / medium / thick, for the pen, highlighter and eraser; remembered across every lesson in this browser
  const SIZES = { pen: [4, 8, 14], hl: [20, 32, 48], eraser: [16, 28, 48] };
  let size = (() => { try { const v = +localStorage.getItem('awsajPlayer:penSize'); return v >= 0 && v <= 2 && localStorage.getItem('awsajPlayer:penSize') !== null ? v : 1; } catch (e) { return 1; } })();
  /* the pen bar's two sliders (Tim, 5 Dec, night): Size (the pen's width, 2 to 40) and Transparency (0 to 90 %). Both are
     remembered on this device. The Size slider starts at the Settings size (thin / medium / thick) and goes back to it
     when that size is changed; the eraser grows and shrinks with it. */
  const PEN_W = [2, 40], PEN_T = [0, 90];
  const lsNum = (k, lo, hi) => { try { const v = localStorage.getItem(k); if (v === null || v === '' || isNaN(+v)) return null; return Math.max(lo, Math.min(hi, +v)); } catch (e) { return null; } };
  let penW = lsNum('awsajPlayer:penW', PEN_W[0], PEN_W[1]), penT = lsNum('awsajPlayer:penT', PEN_T[0], PEN_T[1]) || 0;
  const curPenW = () => penW == null ? SIZES.pen[size] : penW;
  const penScale = () => curPenW() / SIZES.pen[size];
  function setPenW(v) {
    penW = Math.max(PEN_W[0], Math.min(PEN_W[1], Math.round(+v) || SIZES.pen[size]));
    try { localStorage.setItem('awsajPlayer:penW', String(penW)); } catch (e) { }
  }
  // the Highlighter has its own color, size and transparency (Tim, 23 Dec: "similar options as to the pen and magic marker")
  const HL_COLS = [['#ffd400', 'Yellow'], ['#3ddc5b', 'Green'], ['#29b6f6', 'Blue'], ['#ff5ca8', 'Pink'], ['#ff9100', 'Orange'], ['#a566ff', 'Purple']], HL_W = [8, 70], HL_T = 65;
  let hlC = (() => { try { const c = localStorage.getItem('awsajPlayer:hlColor'); return HL_COLS.some(x => x[0] === c) ? c : HL_COLS[0][0]; } catch (e) { return HL_COLS[0][0]; } })();
  let hlW = lsNum('awsajPlayer:hlW', HL_W[0], HL_W[1]), hlT = (v => v == null ? HL_T : v)(lsNum('awsajPlayer:hlT', PEN_T[0], PEN_T[1]));
  const curHlW = () => hlW == null ? SIZES.hl[size] : hlW;
  const hlSave = (k, v) => { try { localStorage.setItem('awsajPlayer:' + k, String(v)); } catch (e) { } };
  const HL = { colors: HL_COLS, range: { w: HL_W, t: PEN_T }, color: () => hlC, w: curHlW, t: () => hlT,
    setColor: c => { if (HL_COLS.some(x => x[0] === c)) hlSave('hlColor', hlC = c); },
    setW: v => hlSave('hlW', hlW = Math.max(HL_W[0], Math.min(HL_W[1], Math.round(+v) || curHlW()))),
    setT: v => hlSave('hlT', hlT = Math.max(PEN_T[0], Math.min(PEN_T[1], Math.round(+v) || 0))) };
  function setPenT(v) {
    penT = Math.max(PEN_T[0], Math.min(PEN_T[1], Math.round(+v) || 0));
    try { localStorage.setItem('awsajPlayer:penT', String(penT)); } catch (e) { }
  }
  const toast = t => { const el = $('toast'); el.textContent = t; el.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => el.style.display = 'none', 3200); };
  document.title = (L.title || 'Lesson') + (L.gradeName ? ' · ' + L.gradeName : '');

  /* ---------- the one teacher guide: at the side, the top or the bottom (⚙ or the guide's own buttons; remembered) ---------- */
  let guidePos = (() => { try { const v = localStorage.getItem('awsajPlayer:guidePos'); return ['side', 'top', 'bottom'].includes(v) ? v : 'side'; } catch (e) { return 'side'; } })();
  // the room the open guide takes: w at the side, top / bottom as a band (px, gaps included)
  function guideBox() {
    if (!document.body.classList.contains('guideopen')) return { w: 0, top: 0, bottom: 0, pos: guidePos };
    if (guidePos === 'side') return { w: Math.min(330, window.innerWidth * 0.28) + 10, top: 0, bottom: 0, pos: guidePos };
    const h = Math.round(Math.max(150, Math.min(270, window.innerHeight * 0.27))) + 8;
    return { w: 0, top: guidePos === 'top' ? h : 0, bottom: guidePos === 'bottom' ? h : 0, pos: guidePos };
  }
  function placeGuide() {
    const B = document.body, G = guideBox();
    ['side', 'top', 'bottom'].forEach(k => B.classList.toggle('gpos-' + k, guidePos === k));
    B.style.setProperty('--gband', (G.top || G.bottom) + 'px');
    document.querySelectorAll('#guide .gpos button').forEach(b => b.classList.toggle('on', b.dataset.p === guidePos));
  }
  function setGuidePos(v) {
    if (!['side', 'top', 'bottom'].includes(v)) return;
    guidePos = v; try { localStorage.setItem('awsajPlayer:guidePos', v); } catch (e) { }
    placeGuide(); try { bestTop(); } catch (e) { } fit(); window.dispatchEvent(new Event('resize'));
  }
  function fit() {
    // A+ lays the stage out itself (the free part of the screen, focus on a problem box): its scale comes back
    if (window.AwsajAplus && window.AwsajAplus.fit) { scale = window.AwsajAplus.fit(stage) || scale; if (inkReady) sizeInk(); return; }
    placeGuide();
    const G = guideBox();
    // the tool column (dock.js, "Side by side") also takes its width off the slide area
    const dockW = window.AwsajDock && window.AwsajDock.reserve ? window.AwsajDock.reserve() : 0;
    const w = window.innerWidth - G.w - dockW, h = window.innerHeight - 64 - ((window.AwsajNav && window.AwsajNav.top) || 0) - G.top - G.bottom;   // nav.js top bar
    scale = Math.min(w / 1600, h / 900) * 0.995;
    stage.style.transform = `scale(${scale})`;
    if (inkReady) sizeInk();
  }
  window.addEventListener('resize', fit); fit();

  function secOf(i) { return (slides[i] && slides[i].dataset.sec) || ''; }
  // answer slides: every answer starts hidden, also when the class comes back to the slide (Tim 23 Dec). Only Show answer
  // shows them (Tim 26 Dec: Next, the arrows and a tap never do): the problem in focus, or all of them on the whole slide
  // (magic.js, answer.steps)
  const STEP_SEL = '.aval, .ylist.ans .a';
  function steps() { return [...slides[cur].querySelectorAll(STEP_SEL)]; }
  // picking a problem: slides with several problems (warm-up, check, You Do, exit) glow yellow on the picked one,
  // and its Guide D note glows too. ↑ / ↓ (or the ▲ ▼ buttons) step through problems with any tool on, pen included.
  const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  let pick = -1, pop = -1;
  const probs = i => [...slides[i === undefined ? cur : i].querySelectorAll(PROB_SEL)];
  function setPick(n) {
    const ps = probs(); pick = ps.length ? Math.max(0, Math.min(ps.length - 1, n)) : -1;
    ps.forEach((el, k) => el.classList.toggle('picked', k === pick));
    applyGuidePick(true); syncAns();
    if (pop >= 0 && pick >= 0 && pick !== pop) openPop(pick);
  }
  function applyGuidePick(scroll) {
    const gs = [...document.querySelectorAll('#guideBody .gthis .gq')];
    gs.forEach((g, k) => g.classList.toggle('gpick', mode === 'slides' && k === pick && gs.length === probs().length));
    const g = gs[pick];
    if (scroll && g && g.classList.contains('gpick')) g.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    bestTop();                          // the picked problem's best tools, on top of the guide
    toolOffers();
    try { if (window.AwsajTK && window.AwsajTK.problemChanged) window.AwsajTK.problemChanged(); } catch (e) { }
    g3();                               // SAY, ASK, LOOK FOR follow the picked problem (guide3.js)
  }
  const g3 = () => { try { if (window.AwsajGuide3) window.AwsajGuide3.sched(); } catch (e) { } };
  // an open tool that was set up for one problem, after the teacher moves on to another: it does not silently keep the old
  // numbers; a strip under its title says which problem it shows and offers the new problem's numbers (one tap)
  function toolOffers() {
    const P = currentProblem(), id = P ? (P.key || P.label) : '';
    const box = document.querySelector('#guideBody .gthis .gq.gpick .gtools') || document.querySelector('#guideBody .gthis .gtools');
    let list = []; try { list = JSON.parse((box && box.dataset.tools) || '[]'); } catch (e) { }
    document.querySelectorAll('.panel').forEach(pn => {
      const t = pn._tool, old = pn.querySelector('.pnew');
      if (!t || !t.cfg || !t.q) { if (old) old.remove(); return; }
      const was = t.q.key || t.q.label, k = t.k;
      const nc = list.find(c => c.k === k) || null;
      if (!id || id === was || (nc && JSON.stringify(nc) === JSON.stringify(t.cfg))) { if (old) old.remove(); return; }
      const bar = old || document.createElement('div'); bar.className = 'pnew';
      bar.innerHTML = '';
      const msg = document.createElement('span'); msg.textContent = `This shows ${t.q.label || 'the last problem'}.` + (nc ? '' : ` ${P.label || 'This problem'} has no set-up for this tool.`);
      bar.appendChild(msg);
      if (nc) { const go = document.createElement('button'); go.type = 'button'; go.innerHTML = LU('rotate-ccw'); go.append(` Use ${P.label || 'this problem'}`); go.onclick = e => { e.stopPropagation(); TOOLS[k][1](nc); }; bar.appendChild(go); }
      if (!old) { const ph = pn.querySelector('.ph'); ph.parentNode.insertBefore(bar, ph.nextSibling); }
    });
  }
  function arrowStep(d) {
    if (mode === 'sheet') return SMAP.length ? stepSheetProblem(d) : $(d > 0 ? 'next' : 'prev').click();
    if (pop >= 0) return stepPop(d);
    if (!probs().length) return d > 0 ? $('next').click() : $('prev').click();
    stepProblem(d);
  }
  /* the Short lesson (short.js, Tim 12 Dec): a slide left out of the short path is stepped over by Next, Back and the
     arrows (a jump from Contents still opens it); the count reads "4 / 9" */
  let skipSlide = null, stepFrom = null;   // stepFrom (short.js): where Next goes from a slide outside the group plan
  const nextSlide = d => { const f = stepFrom && stepFrom(d); if (f != null) return f; let j = cur + d; while (skipSlide && j >= 0 && j < slides.length && skipSlide(j)) j += d; return j; };
  const stepSlide = d => { const j = nextSlide(d); if (j >= 0 && j < slides.length) show(j); };
  function countText() {
    if (!skipSlide) return (cur + 1) + ' / ' + slides.length;
    const keep = slides.map((s, k) => k).filter(k => !skipSlide(k)), k = keep.indexOf(cur);
    return (k >= 0 ? k + 1 : '·') + ' / ' + keep.length;
  }
  function stepProblem(d) {
    if (mode === 'sheet') return stepSheetProblem(d);
    if (pop >= 0) return stepPop(d);
    const ps = probs();
    if (ps.length && pick + d >= 0 && pick + d < ps.length) return setPick(pick === -1 ? (d > 0 ? 0 : ps.length - 1) : pick + d);
    if (ps.length && pick === -1) return setPick(d > 0 ? 0 : ps.length - 1);
    const j = nextSlide(d); if (j < 0 || j >= slides.length) return;
    show(j); const n = probs().length; if (n) setPick(d > 0 ? 0 : n - 1);
  }
  function show(i) {
    closePop(true);
    cur = Math.max(0, Math.min(slides.length - 1, i));
    steps().forEach(x => x.classList.add('stephide'));
    slides.forEach((s, k) => s.classList.toggle('on', k === cur));
    if (!slides[cur].dataset.unclip) { slides[cur].dataset.unclip = '1'; unclipSvgs(slides[cur]); fitSvgs(slides[cur]); }
    $('count').textContent = countText();
    const a = slides[cur].querySelector('.answer');
    if (a) { a.hidden = true; const n = a.textContent.length; a.classList.toggle('long', n > 44 && n <= 130); a.classList.toggle('xlong', n > 130); }
    try { if (window.AwsajMagic && window.AwsajMagic.ans) window.AwsajMagic.ans.reset(); } catch (e) { }
    syncAns();
    $('notes').innerHTML = NOTES[cur] || '';   // notes are HTML (stacked fractions)
    pick = -1; slides.forEach(s => s.querySelectorAll('.picked').forEach(x => x.classList.remove('picked')));
    guideWhole = false; fitSlide(slides[cur]); redraw(); renderPieces(); renderGuide(); store('pos', cur);
  }
  /* the whole problem is always visible: a slide (or a problem box on it) whose content runs past its edge is scaled
     down to fit (CSS zoom on a wrapper of its flowing content; badges and answers placed absolutely stay where they are) */
  function zoomWrap(box) {
    let w = box.querySelector(':scope > .fitz');
    if (w) return w;
    const kids = [...box.childNodes].filter(n => n.nodeType !== 1 || (getComputedStyle(n).position !== 'absolute' && n.tagName !== 'TEMPLATE'));
    if (!kids.length) return null;
    w = document.createElement('div'); w.className = 'fitz';
    const cs = getComputedStyle(box);                // keep the box's own layout (a flex row stays a row)
    if (/flex|grid/.test(cs.display)) ['display', 'flexDirection', 'flexWrap', 'alignItems', 'justifyContent', 'gap', 'gridTemplateColumns', 'textAlign'].forEach(k => { w.style[k] = cs[k]; });
    if (/flex/.test(cs.display)) { w.style.width = '100%'; w.style.height = '100%'; }
    box.insertBefore(w, kids[0]); kids.forEach(n => w.appendChild(n));
    return w;
  }
  function fitBox(box, maxH, maxW) {
    const over = () => box.scrollHeight > maxH() + 3 || box.scrollWidth > maxW() + 3;
    const old = box.querySelector(':scope > .fitz'); if (old) old.style.zoom = '';
    if (!over()) return;
    const w = zoomWrap(box); if (!w) return;
    let k = 1;
    for (let n = 0; n < 6 && over() && k > 0.35; n++) {
      k *= Math.max(0.6, Math.min(maxH() / box.scrollHeight, maxW() / box.scrollWidth, 0.98)); w.style.zoom = k;
    }
  }
  /* ---------- slide fill (Tim, 4 Dec, SPED_ELL_DECISIONS "Slide size fix"; approved after the pilot): ON by default; off with
     ?fill=0 (or #...&fill=0, or body.nofill). The problem grows UP to the usable area under the bar (slide margins kept, at most 2x for an instruction, 2.5x for a problem line, 3x for a picture) and is
     centered, the mirror of the shrink-to-fit below; on grid slides (warm-up, check, exit) each problem grows and is centered
     in its own box; a prompt-only problem ("Draw ...", "Explain ...") shows its prompt large over its work space (grid paper for numbers, blank for drawing; no label).
     It shrinks too (never below 0.35x), so nothing is cut off. Off: nothing here runs and the slides are as they were before. */
  const FILL = !/[?&#]fill=0\b/.test(location.search + location.hash) && !document.body.classList.contains('nofill');
  if (FILL) document.body.classList.add('fill');
  // growth caps: an instruction ("Write <, > or =.") 2x, a problem line ("153 ☐ 160") 2.5x, a picture 3x (a very sparse slide)
  const FILL_MAX = 3, FILL_LINE = 2.5, FILL_TEXT = 2, FILL_MIN = 0.35;
  // a drawn picture (svg) may grow to 6x so it can fill the slide's height or width (Tim, 5 Dec, night: the picture fills the
  // height beside the words or the full width under them); a photo or bitmap (img) stays at 3x so it does not blur
  const FILL_PICMAX = 6;
  const picCap = e => e.querySelector('img') && !e.querySelector('svg') ? FILL_MAX : FILL_PICMAX;
  // .wside: a warm-up picture with its choice cards beside it ("Circle the time.": the clock, "9 o'clock", "half past 9"):
  // the picture rule grows them together, so the cards scale with the picture (Tim, 6 Dec)
  const FILL_INSTR = '.prompt, .etxt, .lead, .tick, .rule, .say', FILL_PIC = '.pvis, .evis, .cvis, .wvis, .avis, .lvis, .learn:has(> .lvis), .wside';
  const FILL_CELLS = '.w4grid > .wcell, .agrid > .acell, .cgrid > .ccell, .egrid > .ecell';
  const FILL_SKIP = '.badge, .wtag, .answer, template, style, script, .fillwork, .enrbadge, .talkf';
  // the content's own box (text lines, pictures, answer boxes, table cells), in slide px
  function inkBox(root) {
    const t = stage.getBoundingClientRect(), k = t.width / 1600 || 1; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    const add = r => { if (r.width < 1 || r.height < 1) return; x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); };
    const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      if (!n.nodeValue.trim()) continue; const p = n.parentElement; if (!p || p.closest(FILL_SKIP) || p.closest('svg')) continue;
      const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].forEach(add);
    }
    root.querySelectorAll('aw-why').forEach(e => { if (e.shadowRoot) e.shadowRoot.querySelectorAll('span').forEach(x => add(x.getBoundingClientRect())); });   // the sentence start (whystart.js)
    root.querySelectorAll('img, svg, canvas, aw-more, .sbox, .jbox, td, th').forEach(e => {
      if (e.closest(FILL_SKIP) || (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg'))) return; add(e.getBoundingClientRect()); });
    return x1 < x0 ? null : { x: (x0 - t.left) / k, y: (y0 - t.top) / k, w: (x1 - x0) / k, h: (y1 - y0) / k };
  }
  const slideRect = el => { const t = stage.getBoundingClientRect(), k = t.width / 1600 || 1, r = el.getBoundingClientRect();
    return { x: (r.left - t.left) / k, y: (r.top - t.top) / k, w: r.width / k, h: r.height / k }; };
  /* M13 (Tim, 10 Dec, option B): in a sequence or counting pattern with a missing number, the answer box sits IN the
     sequence and stays on one line with the numbers ("3, 6, 9, [box]", "35, [box], 45, 50"): the run of numbers and
     boxes is one no-wrap piece (.seqglue), so a line may break before the run ("Count in 3s:" / "3, 6, 9, [box]") but
     never inside it; a run too wide for its box shrinks with the box's words (fillBlocks, fillSide). No space between a
     box and the comma after it ("[box], 45", not "[box] , 45"). */
  const SEQ_NUM = '(?:\\d{1,3}(?:,\\d{3})+|\\d+(?:\\.\\d+)?)';
  const SEQ_BEFORE = new RegExp('(?:' + SEQ_NUM + '\\s*,\\s*)+$'), SEQ_AFTER = new RegExp('^(?:\\s*,\\s*' + SEQ_NUM + ')+(?:\\s*,)?');
  function seqGlue(root) {
    const isBox = n => !!n && n.nodeType === 1 && n.matches('.jbox, .sbox'), isSep = n => !!n && n.nodeType === 3 && /^\s*,\s*$/.test(n.nodeValue);
    root.querySelectorAll('.jbox, .sbox').forEach(j => {
      const nx = j.nextSibling;                          // any box: no space before the comma after it
      if (nx && nx.nodeType === 3 && !j.closest('svg')) nx.nodeValue = nx.nodeValue.replace(/^[ \u00a0]+(?=,)/, '');
      if (j.closest('.seqglue, svg, .ylist')) return;
      const run = [j];                                   // the boxes in a row ("[ ], [ ]") and the commas between them
      for (let t = j.nextSibling; isSep(t) && isBox(t.nextSibling); t = t.nextSibling.nextSibling) run.push(t, t.nextSibling);
      for (let t = j.previousSibling; isSep(t) && isBox(t.previousSibling); t = t.previousSibling.previousSibling) run.unshift(t.previousSibling, t);
      const pre = run[0].previousSibling, post = run[run.length - 1].nextSibling;
      const mb = pre && pre.nodeType === 3 ? SEQ_BEFORE.exec(pre.nodeValue) : null, ma = post && post.nodeType === 3 ? SEQ_AFTER.exec(post.nodeValue) : null;
      // a box after a run already glued ("10, 11, [ ], 13, [ ]"): it joins that run
      const prev = pre && pre.nodeType === 3 && !pre.nodeValue.trim() && pre.previousSibling && pre.previousSibling.nodeType === 1 && pre.previousSibling.classList.contains('seqglue') ? pre.previousSibling : null;
      if (!mb && !ma && !prev) return;                   // not a sequence ("12 - 5 = [ ]"): as before
      let g = prev;
      if (g) g.appendChild(pre);
      else { g = document.createElement('span'); g.className = 'seqglue'; g.style.whiteSpace = 'nowrap'; run[0].before(g); }
      if (mb) { pre.nodeValue = pre.nodeValue.slice(0, mb.index); g.appendChild(document.createTextNode(mb[0])); }
      run.forEach(n => g.appendChild(n));
      const m2 = ma || (post && post.nodeType === 3 ? /^[.;:?!)]+/.exec(post.nodeValue) : null);   // the mark after it stays with it
      if (m2) { post.nodeValue = post.nodeValue.slice(m2[0].length); g.appendChild(document.createTextNode(m2[0])); }
      g.childNodes.forEach(n => { if (n.nodeType === 3 && isBox(n.previousSibling)) n.nodeValue = n.nodeValue.replace(/^\s+(?=,)/, ''); });
    });
  }
  /* "1. Count the sides. 2. Circle the shape.": each numbered job starts on its own line */
  function listLines(root) {
    root.querySelectorAll('.prompt, .ctxt, .etxt').forEach(P => {
      if (P.dataset.ll || P.closest('svg, .ylist')) return; P.dataset.ll = '1';
      const all = P.textContent; if (!/(^|\s)1\. \S/.test(all) || !/[.?!”]\s+2\. \S/.test(all)) return;
      [...P.childNodes].forEach(n => {
        if (n.nodeType !== 3) return;
        const parts = n.nodeValue.split(/(?<!QR)\s+(?=[1-9]\. [A-Z“])/); if (parts.length < 2) return;
        const f = document.createDocumentFragment();
        parts.forEach((x, i) => { if (i && !/^\s*★*\s*$/.test(parts[i - 1])) f.append(document.createElement('br')); else if (i) f.append(' '); f.append(x); });
        n.replaceWith(f);
      });
    });
  }
  /* A number is never split over two lines: a mixed number ("2" + "1/3"), a fraction or a box and the mark or the unit right
     after it, and the numbers on both sides of + − × ÷ stay together (.mglue, no wrap). A long sentence may still turn at "=";
     a short one of numbers only ("5 + 3 = 8") stays whole. */
  function mathGlue(root) {
    const NUM = '\\d+(?:,\\d{3}(?!\\d))*(?:\\.\\d+)?', TOK = new RegExp('(' + NUM + '(?:\\s?(?:%|°))?)|([+×÷−=<>]|(?<=\\s)-(?=\\s))|([.,;:?!)\\]”"]+)|([^\\s\\d+×÷−=<>.,;:?!)\\]”"]+|\\S)', 'g'), UNIT = /^(?:(?:mm|cm|km|m|kg|g|L|mL|dh)[²³]?|°|%)$/;
    const isAtom = n => n.nodeType === 1 && n.matches('.jbox, .sbox, .sfrac');
    const hosts = new Set(); root.querySelectorAll('.jbox, .sbox, .sfrac').forEach(e => { if (!e.closest('svg, .ylist, .seqglue, .mglue, .spick, .sch') && !(e.parentElement.closest('.sfrac, .jbox, .sbox'))) hosts.add(e.parentElement); });
    root.querySelectorAll('.prompt, .frame, .wtxt, .ctxt, .etxt').forEach(e => { if (!e.closest('.ylist') && /\d\s*[+×÷−]\s*\d|\(\d+,\s*\d+\)/.test(e.textContent)) hosts.add(e); });
    hosts.forEach(P => {
      const a = [];                                        // the line's pieces, in order: number, box, fraction, sign, mark, word
      P.childNodes.forEach(n => {
        if (n.nodeType === 3) { let m; TOK.lastIndex = 0; while ((m = TOK.exec(n.nodeValue))) a.push({ n, s: m.index, e: m.index + m[0].length, k: m[1] ? 'n' : m[2] ? 'o' : m[3] ? 'p' : 'w', t: m[0], sp: m.index > 0 ? /\s/.test(n.nodeValue[m.index - 1]) : a.length && a[a.length - 1].n !== n && a[a.length - 1].n.nodeType === 3 }); }
        else if (n.nodeType === 1) a.push({ n, k: isAtom(n) ? (n.matches('.sfrac') ? 'f' : 'b') : n.matches('.mixw') ? 'n' : 'x', t: '', len: n.matches('.jbox') ? (n.getAttribute('data-an') || '1').length * 1.6 : 1.5 });
      });
      const val = x => x && /^[nfb]$/.test(x.k), size = x => x.t ? x.t.length + 1 : (x.len || 1) + 1;
      const join = a.map((x, i) => { const y = a[i + 1]; if (!y || x.k === 'x' || y.k === 'x') return false;
        if (x.k === 'n' && (y.k === 'f' || (y.k === 'b' && x.n.nodeType === 1))) return true;                                    // 2 and 1/3
        if (y.k === 'p' && (!y.sp || x.k === 'b' || x.k === 'f') && x.k !== 'w') return true;     // the mark after it ("□ ." too)
        if ((x.k === 'b' || x.k === 'f' || x.k === 'n') && y.k === 'w' && UNIT.test(y.t)) return true;   // the unit
        if (x.k === 'o' && x.t !== '=' && val(y) && val(a[i - 1])) return true;         // + 3
        if (y.k === 'o' && y.t !== '=' && val(x) && val(a[i + 2])) return true;         // 5 +
        return false; });
      a.forEach((x, i) => { const y = a.slice(i, i + 5);      // "(2, 5)", "(□, □)": a point stays whole
        if (x.t === '(' && y.length === 5 && val(y[1]) && y[2].t === ',' && val(y[3]) && /^\)/.test(y[4].t)) for (let q = i; q < i + 4; q++) join[q] = true; });
      a.forEach((x, i) => {                                // "5 + 3 = 8": numbers only and short
        if (x.k !== 'o' || x.t !== '=' || !(a[i - 1] && a[i - 1].k === 'n') || !(a[i + 1] && a[i + 1].k === 'n')) return;
        let s = i - 1, e = i + 1; while (s > 0 && join[s - 1]) s--; while (e < a.length - 1 && join[e]) e++;
        if (a.slice(s, e + 1).every(q => q.t) && a.slice(s, e + 1).reduce((q, y) => q + size(y), 0) <= 16) join[i - 1] = join[i] = true; });
      const runs = []; for (let i = 0; i < a.length; i++) { if (!join[i]) continue; let e = i; while (join[e]) e++; runs.push([i, e]); i = e; }
      runs.reverse().forEach(([s, e]) => {
        const A = a[s], B = a[e]; if (a.slice(s, e + 1).reduce((q, y) => q + size(y), 0) > 34) return;    // too long for one line
        if (a.slice(s, e + 1).some(y => y.n.nodeType === 1 && y.n.closest('.seqglue'))) return;
        const r = document.createRange(); A.n.nodeType === 3 ? r.setStart(A.n, A.s) : r.setStartBefore(A.n); B.n.nodeType === 3 ? r.setEnd(B.n, B.e) : r.setEndAfter(B.n);
        const g = document.createElement('span'); g.className = 'mglue'; g.style.whiteSpace = 'nowrap';
        g.appendChild(r.extractContents()); r.insertNode(g);
      });
    });
  }
  // move the flowing children of box into .fillarea > .fillin (once)
  function fillWrap(box, keep) {
    seqGlue(box);
    let area = box.querySelector(':scope > .fillarea');
    if (area) return area;
    try { listLines(box); } catch (e) { console.warn('listLines', e); }
    try { mathGlue(box); } catch (e) { console.warn('mathGlue', e); }
    const kids = [...box.childNodes].filter(n => n.nodeType === 3 ? n.nodeValue.trim() : n.nodeType === 1 && !n.matches(keep));
    if (!kids.length) return null;
    area = document.createElement('div'); area.className = 'fillarea';
    const inn = document.createElement('div'); inn.className = 'fillin'; area.appendChild(inn);
    kids[0].before(area); kids.forEach(n => inn.appendChild(n));
    return area;
  }
  // each block (instruction, problem line, picture) grows on its own, up to the area's width and its cap; when the blocks
  // do not fit the height together, every block's growth is pulled back by the same share (binary search); still too tall
  // at their own size: everything shrinks (never below 0.35x). Nothing ends up past the area.
  function fillBlocks(area, hShare, wordsCap) {
    const inn = area.querySelector(':scope > .fillin');
    const kids = [...inn.children].filter(e => !e.matches('style, script, template'));
    inn.style.zoom = ''; inn.style.width = ''; kids.forEach(e => { e.style.zoom = ''; e.style.width = ''; e.style.whiteSpace = ''; });
    const A = slideRect(area), W = A.w, H = A.h * (hShare || 1);
    if (!W || !H || !kids.length) return;
    inn.style.width = W + 'px';                              // the blocks line up on the area, never wider than it
    const top = kids.map(e => { const b = inkBox(e); if (!b) return 1;
      const cap = e.matches(FILL_PIC) ? picCap(e) : Math.min(wordsCap || 9, e.matches(FILL_INSTR) ? FILL_TEXT : FILL_LINE);
      return Math.max(1, Math.min(cap, W / b.w, H / Math.max(b.h, slideRect(e).h))); });
    // g: how far the blocks grow (0 their own size, 1 their cap); gp: the pictures' own share (the picture first, Tim 6 Dec:
    // "the picture takes up most of the box"): when they do not fit, the words give up their growth before the picture
    const isPic = kids.map(e => e.matches(FILL_PIC));
    let gp = null;
    const set = (g, f) => kids.forEach((e, i) => { const k = (1 + (top[i] - 1) * (isPic[i] && gp != null ? gp : g)) * f; e.style.zoom = k; e.style.width = (W / k) + 'px'; });
    const over = () => { const r = slideRect(inn), i = inkBox(inn) || r;
      // the box and its ink together (stacked fractions hang past their line box), and nothing past the area's edges
      const span = Math.max(i.y + i.h, r.y + r.h) - Math.min(i.y, r.y), past = Math.max(0, i.y + i.h - (A.y + A.h), A.y - i.y);
      // a picture's own box may be wider than what it draws (an svg sized by fitSvgs before the fill): its ink counts, not
      // its scroll width (Tim, 6 Dec: Check pictures shrank to half size for it)
      return Math.max(span / H, (i.h + 2 * past) / H, i.w / W, kids.some((e, k) => !isPic[k] && e.scrollWidth > e.clientWidth + 2) ? 1.02 : 0); };
    set(1, 1); if (over() <= 1.005) return;
    set(0, 1);
    // a sentence kept on one line (an answer box in it) that is wider than the box even at its own size: it may wrap
    // (between words; the box stays whole) rather than shrink to a size nobody can read
    if (over() > 1.005) { let w = false; kids.forEach(e => { if (getComputedStyle(e).whiteSpace === 'nowrap' && e.scrollWidth > e.clientWidth + 2) { e.style.whiteSpace = 'normal'; w = true; glue(e); } });
      if (w) { set(1, 1); if (over() <= 1.005) return; set(0, 1); } }
    if (over() <= 1.005) {
      if (isPic.some(Boolean) && isPic.some(x => !x)) {      // the picture at its full growth, the words as big as still fits
        gp = 1; set(0, 1);
        if (over() <= 1.005) { let lo = 0, hi = 1;
          for (let n = 0; n < 7; n++) { const m = (lo + hi) / 2; set(m, 1); if (over() <= 1.005) lo = m; else hi = m; }
          set(lo, 1); return; }
        let lo = 0, hi = 1;                                  // the words at their own size: the picture as big as fits
        for (let n = 0; n < 7; n++) { gp = (lo + hi) / 2; set(0, 1); if (over() <= 1.005) lo = gp; else hi = gp; }
        gp = lo; set(0, 1); return;
      }
      let lo = 0, hi = 1;
      for (let n = 0; n < 7; n++) { const m = (lo + hi) / 2; set(m, 1); if (over() <= 1.005) lo = m; else hi = m; }
      set(lo, 1); return;
    }
    let f = 1, big = 1;
    for (let n = 0; n < 8 && f > FILL_MIN; n++) { const o = over(); if (o <= 1.005) break; big = f; f = Math.max(FILL_MIN, f * Math.min(0.97, 1 / o)); set(0, f); }
    // the words take fewer lines once they are smaller, so that size can be far too small: go back up as far as it still fits
    if (f < 0.9 && big > f && over() <= 1.005) { let lo = f, hi = big;
      for (let n = 0; n < 5; n++) { const m = (lo + hi) / 2; set(0, m); if (over() <= 1.005) lo = m; else hi = m; }
      set(0, lo); }
  }
  // a problem box with one picture (a grid, a chart, a clock, a ten frame ...): the words on the left, the picture on the
  // right as big as the box allows (Tim, 4 Dec "Small grids, graphs and charts on cards": question left, picture the full
  // height on the right). Returns the picture's size, or 0 when the side layout does not fit.
  function fillSide(area, wMax, minK) {
    const inn = area.querySelector(':scope > .fillin');
    let kids = [...inn.children].filter(e => !e.matches('style, script, template'));
    // a picture with its choice cards (.wside): the picture alone on the right at the full height, the question and the
    // cards in the words' column (Tim, 6 Dec: wide and short box, words on the left, the picture large)
    const ws = inn.querySelector(':scope > .wside'), wv = ws && ws.querySelector(':scope > .wvis');
    if (wv) { inn.classList.add('wsplit'); ws.style.zoom = ''; ws.style.width = ''; kids = kids.flatMap(e => e === ws ? [...ws.children] : [e]); }
    const pics = kids.filter(e => e.matches(FILL_PIC)), words = kids.filter(e => !e.matches(FILL_PIC));
    if (pics.length !== 1 || !words.length) { unSide(area); return 0; }
    const pic = pics[0];
    inn.classList.add('fillside'); inn.style.zoom = ''; kids.forEach(e => { e.style.zoom = ''; e.style.width = ''; });
    // a sentence kept on one line (an answer box in it) may wrap between words in the words' column (the box stays whole)
    words.forEach(e => { if (getComputedStyle(e).whiteSpace === 'nowrap') { e.style.whiteSpace = 'normal'; glue(e); } });
    const A = slideRect(area), W = A.w, H = A.h, GAP = 28;
    inn.style.width = W + 'px';
    const pb = inkBox(pic); if (!pb || !pb.w || !pb.h) { unSide(area); return 0; }
    // the picture: the full height, at most 60% of the width (the words keep at least 40%; a one-problem slide: 66%)
    let kp = Math.min(picCap(pic), H / pb.h, (W * (wMax || 0.6)) / pb.w);
    // the words: as big as fits their column (never past it), never below 0.35x
    // a picture with its choice cards (.wside): the words' column may be narrower (the cards carry words of their own)
    const fit = (kp) => { const wp = pb.w * kp, Wt = W - wp - GAP; if (Wt < W * (pic.matches('.wside') ? 0.18 : 0.3)) return 0;
      pic.style.zoom = kp; pic.style.width = (wp / kp + 2) + 'px';
      let lo = FILL_MIN, hi = FILL_TEXT, ok = 0;
      const set = k => words.forEach(e => { e.style.zoom = k; e.style.width = (Wt / k) + 'px'; });
      const good = () => { const i = inkBox(inn), r = slideRect(inn); if (!i) return true;
        const hh = Math.max(i.y + i.h, r.y + r.h) - Math.min(i.y, r.y);
        return hh <= H + 1 && i.w <= W + 1 && !words.some(e => e.scrollWidth > e.clientWidth + 2); };
      for (let n = 0; n < 8; n++) { const m = (lo + hi) / 2; set(m); if (good()) { ok = m; lo = m; } else hi = m; }
      if (!ok) { set(FILL_MIN); if (!good()) return 0; ok = FILL_MIN; }
      set(ok); return ok; };
    let kt = fit(kp);
    const want = minK || 0.9;
    for (let n = 0; n < 6 && kt < want && kp > 0.5; n++) { kp *= 0.9; kt = fit(kp); }   // the words too small: give them room
    if (!kt || kt < Math.min(0.75, want)) { unSide(area); return 0; }
    growSmall(words, W - pb.w * kp - GAP, kt, () => { const i = inkBox(inn), r = slideRect(inn); return !i || (Math.max(i.y + i.h, r.y + r.h) - Math.min(i.y, r.y) <= H + 1 && i.w <= W + 1); });
    const r = inkBox(pic); return r ? r.w * r.h : 0;
  }
  // the words' column: a line to fill in or to choose from ("□ kg", "Yes No because ___") came out much smaller than the
  // question above it. It grows up to the question's size while its lines stay as they are and everything still fits.
  function growSmall(words, Wt, k, good) {
    const size = e => { const t = document.createTreeWalker(e, 4, { acceptNode: n => n.nodeValue.trim() && n.parentElement.closest('.jbox, .sbox, .fn, .fd, style, script') === null ? 1 : 3 }).nextNode(); return parseFloat(getComputedStyle(t ? t.parentElement : e).fontSize); };
    const big = Math.max(...words.map(e => size(e) * (+e.style.zoom || 1)));
    words.filter(e => e.matches('.frame, .wtxt, .etxt') && !e.querySelector('svg, img')).forEach(e => {
      const f = size(e), set = z => { e.style.zoom = z; e.style.width = (Wt / z) + 'px'; }, tall = z => slideRect(e).h / z;
      const h = tall(k); let ok = k;
      for (let z = k * 1.12; f * z <= big * 1.01; z *= 1.12) { set(z); if (!good() || tall(z) > h * 1.05 || e.scrollWidth > e.clientWidth + 2) break; ok = z; }
      set(ok); });
  }
  // a full-row warm-up box (wide and short): the words, the picture and its cards in one line, left to right, each as big as
  // the row allows (stacked, they came out too small to read). Returns the picture's size, or 0 when they do not fit so.
  function fillLine(area, least) {
    const inn = area.querySelector(':scope > .fillin'), ws = inn.querySelector(':scope > .wside');
    const kids = [...inn.children].filter(e => !e.matches('style, script, template')).flatMap(e => e === ws ? [...ws.children] : [e]);
    const pics = kids.filter(e => e.matches(FILL_PIC)); if (pics.length !== 1 || kids.length < 2) return 0;
    const A = slideRect(area), W = A.w, H = A.h, GAP = 36; if (ws) { ws.style.zoom = ''; ws.style.width = ''; }
    inn.classList.add('fillline'); inn.style.zoom = ''; inn.style.width = W + 'px'; kids.forEach(e => { e.style.zoom = ''; e.style.width = ''; e.style.whiteSpace = e === pics[0] ? '' : 'nowrap'; });
    const cap = kids.map(e => e === pics[0] ? picCap(e) : FILL_TEXT), pi = kids.indexOf(pics[0]);
    const set = (kw, kp) => kids.forEach((e, i) => { e.style.zoom = Math.min(cap[i], i === pi ? kp : kw); });
    const ok = () => { const b = kids.map(e => inkBox(e)).filter(Boolean), y0 = Math.min(...b.map(r => r.y)), y1 = Math.max(...b.map(r => r.y + r.h));
      return b.reduce((s, r) => s + r.w, 0) + GAP * (b.length - 1) <= W && y1 - y0 <= H + 1; };
    const best = f => { let lo = 0, hi = 3; for (let n = 0; n < 9; n++) { const m = (lo + hi) / 2; f(m); if (ok()) lo = m; else hi = m; } return lo; };
    const k = best(m => set(m, m)); if (k < (least || 0.6)) { unSide(area); return 0; }
    const kp = Math.max(k, best(m => set(Math.min(k, 1.1), m))), kw = Math.max(Math.min(k, 1.1), best(m => set(m, kp)));
    set(kw, kp); if (!ok()) set(k, k);
    const r = inkBox(pics[0]); return r ? r.w * r.h : 0;
  }
  function unSide(area) {
    const inn = area.querySelector(':scope > .fillin'); inn.classList.remove('fillside', 'wsplit', 'fillline');
    [...inn.children].forEach(e => { e.style.zoom = ''; e.style.width = ''; e.style.whiteSpace = ''; });
    inn.querySelectorAll(':scope > .wside > *').forEach(e => { e.style.zoom = ''; e.style.width = ''; e.style.whiteSpace = ''; });
  }
  // the stacked layout, or the side layout when its picture is clearly bigger (and the words still read at full size)
  function fillCellBox(area) {
    fillPicture(area, area.querySelector('.fillin > .wside') ? [0.6, 0.7, 0.8] : [0.6, 0.7]);
    if (area.parentElement && area.parentElement.matches('.cgrid:not(.fillone) > .ccell')) fillStack(area);
    bigSum(area);
  }
  // a narrow Check box (three across) with one picture (Ana, 11 Dec, M3 option A, "the wording on the top"): the words
  // wrap at their own size across the top, the picture fills the box's width under them, the answer box below. The
  // layout fillPicture chose stays only when this one cannot fit.
  function fillStack(area) {
    const inn = area.querySelector(':scope > .fillin'); if (!inn) return;
    const pic = [...inn.children].filter(e => e.matches(FILL_PIC));
    if (pic.length !== 1 || inn.children.length < 2 || pic[0].matches('.wside')) return;
    const P = pic[0], words = [...inn.children].filter(e => e !== P && !e.matches('style, script, template'));
    const save = [inn, ...inn.children].map(e => [e, e.style.cssText]), cls = inn.className;
    const pb0 = inkBox(P);
    const A = slideRect(area), W = A.w, H = A.h; if (!W || !H || !pb0) return;
    inn.classList.remove('fillside', 'wsplit'); inn.style.zoom = ''; inn.style.width = W + 'px';
    words.forEach(e => { e.style.zoom = ''; e.style.width = W + 'px'; if (getComputedStyle(e).whiteSpace === 'nowrap') { e.style.whiteSpace = 'normal'; glue(e); } });
    P.style.zoom = ''; P.style.width = '';
    const fits = () => { const i = inkBox(inn), r = slideRect(inn); if (!i) return true;
      return Math.max(i.y + i.h, r.y + r.h) - Math.min(i.y, r.y) <= H + 1 && i.y >= A.y - 1 && i.y + i.h <= A.y + A.h + 1 && i.w <= W + 1 && !words.some(e => e.scrollWidth > e.clientWidth + 2); };
    const b = inkBox(P); let lo = 0, hi = b ? Math.min(picCap(P), (W * 0.95) / b.w) : 0, ok = 0;
    const set = z => { P.style.zoom = z; P.style.width = (W / z) + 'px'; };
    for (let n = 0; n < 9 && hi > 0; n++) { const m = (lo + hi) / 2 || hi; set(m); if (fits()) { ok = m; lo = m; } else hi = m; }
    const pb = ok ? (set(ok), inkBox(P)) : null;
    if (!pb || !fits()) { save.forEach(([e, c]) => { e.style.cssText = c; }); inn.className = cls; }
  }
  // the picture rule (Tim, 5 Dec, night; replaces "40% of the card"): one picture with words either fills the height
  // beside the words (square and tall pictures) or the full width under them (wide pictures). Each layout is tried (under
  // the words; under them with the words nearer their own size; beside them at the widths given) and the one that meets
  // the rule with the biggest picture is kept; when none meets it, the one that comes closest.
  const FILL_RULE = 0.85;
  function fillPicture(area, wMaxes) {
    unSide(area); fillBlocks(area);
    const inn = area.querySelector(':scope > .fillin'), pic = [...inn.children].filter(e => e.matches(FILL_PIC));
    if (pic.length !== 1 || inn.children.length < 2) return;
    const A = slideRect(area); if (!A.w || !A.h) return;
    const score = () => { const r = inkBox(pic[0].querySelector(':scope > .wvis') || pic[0]); return r ? { s: Math.min(1, Math.max(r.h / A.h, r.w / A.w)), a: r.w * r.h } : { s: 0, a: 0 }; };
    // each try lays the problem out and says whether it could (the side layout cannot when the words would be too small)
    const tries = [() => { unSide(area); fillBlocks(area); return true; }, () => { unSide(area); fillBlocks(area, 1, 1.2); return true; },
      () => { unSide(area); fillBlocks(area, 1, 1); return true; }]
      .concat(wMaxes.map(w => () => fillSide(area, w, 0.75) > 0))
      .concat(area.parentElement.matches('.fillrow') ? [() => { unSide(area); return fillLine(area) > 0; }] : []);
    let best = -1, bs = null;
    tries.forEach((t, i) => { if (i && !t()) return;          // try 0 is the layout already there
      const sc = score(), pass = sc.s >= FILL_RULE - 0.005;
      const better = !bs || (pass && !bs.pass) || (pass === bs.pass && (pass ? sc.a > bs.a * 1.02 : sc.s > bs.s + 0.01));
      if (better) { best = i; bs = Object.assign(sc, { pass }); } });
    if (best !== tries.length - 1 && !(best > 0 && tries[best]())) tries[0]();      // lay out the best again (the last try is still there)
    // a wide and short box where the words over the picture came out too small to read: side by side, the words at least 0.5x
    const small = () => Math.min(...[...inn.children].filter(e => !e.matches('style, script, template') && inkBox(e)).map(e => +e.style.zoom || 1));
    if (small() < 0.5 && A.w > A.h * 3) {
      if (!(fillLine(area, 0.55) > 0) && !(fillSide(area, 0.5, 0.5) > 0)) { unSide(area); fillBlocks(area); } }
  }
  /* the number sentence is at least as big as the directions (Tim, 25 Dec, audit R04-3): after a problem is laid out, a line
     with numbers or answer boxes under or beside the directions ("10 + 7 = 13 + [box]") grows to the directions' size, a
     short one up to a quarter bigger when there is room. It never takes more lines than before. When there is no room the
     picture gives some up (about a quarter), then the directions come down a little to meet it; at the most the picture goes
     to 0.6 of its size and the directions to 34 px. */
  const SUM_PIC = 0.6, SUM_MORE = 1.25, SUM_READ = 34, SUM_WHY = 0.85;   // SUM_WHY: a sentence start (whystart.js) beside a picture may be a little smaller
  function sumSize(e) {      // the size its words are drawn at, before its zoom
    const t = document.createTreeWalker(e, 4, { acceptNode: n => n.nodeValue.trim() && !n.parentElement.closest('.jbox, .sbox, .fn, .fd, style, script') ? 1 : 3 }).nextNode();
    return parseFloat(getComputedStyle(t ? t.parentElement : e).fontSize);
  }
  function bigSum(area) {
    const inn = area.querySelector(':scope > .fillin'); if (!inn || inn.matches('.fillline, .fillearn')) return;
    const kids = [...inn.children].filter(e => !e.matches('style, script, template')), z0 = e => +e.style.zoom || 1;
    const pics = kids.filter(e => e.matches(FILL_PIC)), dirs = kids.filter(e => e.matches('.prompt, .etxt, .ctxt') && e.textContent.trim());
    const sums = kids.filter(e => e.matches('aw-why') || e.matches('.frame') && !e.querySelector('svg, img') && (/\d/.test(e.textContent) || e.querySelector('.jbox, .sbox')));
    if (!dirs.length || !sums.length) return;
    const A = slideRect(area), D = Math.max(...dirs.map(e => sumSize(e) * z0(e))); if (!A.w || !A.h || !D) return;
    const side = inn.classList.contains('fillside'), wide = e => slideRect(e).w, tall = e => slideRect(e).h / z0(e);
    const S = sums.map(e => ({ e, f: sumSize(e), z: z0(e), h: tall(e), r: e.matches('aw-why') && pics.length ? SUM_WHY : 1, talk: e.matches('aw-why') || (e.textContent.match(/[A-Za-z]{2,}/g) || []).length > 6 }));   // talk: a sentence of words, it may wrap
    if (S.every(s => s.f * s.z >= D * s.r * (s.talk ? 1 : SUM_MORE))) return;
    const css = kids.map(e => [e, e.style.cssText]), words = kids.filter(e => !pics.includes(e)), Wt = Math.max(...words.map(wide));
    const P = pics.map(e => ({ e, z: z0(e), w: parseFloat(e.style.width) || 0, v: wide(e) })), Dz = dirs.map(e => [e, z0(e)]);
    const back = () => css.forEach(([e, c]) => { e.style.cssText = c; });
    // pf: the picture's share of its size, df: the directions', m: the number sentence against the directions
    const lay = (pf, df, m) => { back();
      const W = side ? Wt + P.reduce((s, p) => s + p.v, 0) * (1 - pf) : Wt, put = (e, z) => { e.style.zoom = z; e.style.width = (W / z) + 'px'; };
      if (pf < 1) P.forEach(p => { p.e.style.zoom = p.z * pf; if (p.w) p.e.style.width = (side ? p.w : p.w / pf) + 'px'; });
      if (side && pf < 1) words.forEach(e => put(e, z0(e)));
      if (df < 1) Dz.forEach(([e, z]) => put(e, z * df));
      S.forEach(s => put(s.e, Math.max(s.z, D * df * s.r * (s.talk ? Math.min(m, 1) : m) / s.f))); };
    const i0 = inkBox(inn), slack = i0 ? Math.max(1, A.y - i0.y, i0.y + i0.h - A.y - A.h) : 1;
    const fits = () => { const i = inkBox(inn), r = slideRect(inn); if (!i) return true;
      return Math.max(i.y + i.h, r.y + r.h) - Math.min(i.y, r.y) <= A.h + 1 && i.y >= A.y - slack && i.y + i.h <= A.y + A.h + slack && i.w <= A.w + 1 &&
        S.every(s => (s.talk || tall(s.e) <= s.h * 1.05) && s.e.scrollWidth <= s.e.clientWidth + 2) && dirs.every(e => e.scrollWidth <= e.clientWidth + 2); };
    const tryAt = (pf, df, m) => { lay(pf, df, m); return fits(); };
    const more = (pf, df) => { let lo = 1, hi = SUM_MORE; if (tryAt(pf, df, hi)) return;
      for (let n = 0; n < 4; n++) { const m = (lo + hi) / 2; if (tryAt(pf, df, m)) lo = m; else hi = m; } lay(pf, df, lo); };
    // the picture down to 0.75 first, then the directions a little, then more of both; the directions stay readable
    const seen = new Set(), go = (p0, d0) => { for (let df = 1; df >= d0 - 0.001; df -= 0.05) for (let pf = 1; pf >= (P.length ? p0 : 1) - 0.001; pf -= 0.05) {
      const k = pf.toFixed(2) + df.toFixed(2); if (seen.has(k) || (df < 0.999 && D * df < SUM_READ)) continue; seen.add(k);
      if (tryAt(pf, df, 1)) { more(pf, df); return true; } } return false; };
    if (go(0.75, 1) || go(0.75, 0.85) || go(SUM_PIC, 0.7) || go(SUM_PIC, 0.5) || go(SUM_PIC, 0.35)) return;
    back();
  }
  // a box and the mark right after it ("□." "□?") stay on one line when the sentence wraps
  function glue(e) {
    e.querySelectorAll('.jbox').forEach(j => { const n = j.nextSibling; if (!n || n.nodeType !== 3 || j.parentElement.classList.contains('fillglue') || j.closest('.seqglue')) return;
      const m = /^[.,;:?!)]+/.exec(n.nodeValue); if (!m) return;
      const g = document.createElement('span'); g.className = 'fillglue'; g.style.whiteSpace = 'nowrap';
      j.before(g); g.appendChild(j); g.appendChild(document.createTextNode(m[0])); n.nodeValue = n.nodeValue.slice(m[0].length); });
  }
  // the You Do list (and its answers): the rows share the full height, text about 50 px; shrink only if it cannot fit
  function fillList(area) {
    const inn = area.querySelector(':scope > .fillin'), A = slideRect(area);
    let k = 1;
    yqWrap(inn);
    // a no-wrap answer line (.yw) wider than the whole area at full size can never fit by shrinking: let it wrap
    inn.querySelectorAll('.ylist .yw[data-fillws]').forEach(e => { e.style.whiteSpace = ''; delete e.dataset.fillws; });
    inn.querySelectorAll('.ylist > li svg[data-fillmh]').forEach(e => { e.style.maxHeight = ''; delete e.dataset.fillmh; });
    const set = () => { inn.style.zoom = k; inn.style.width = (A.w / k) + 'px'; inn.style.height = (A.h / k) + 'px'; };
    inn.querySelectorAll('.ylist .a[data-fillfs]').forEach(e => { e.style.fontSize = ''; delete e.dataset.fillfs; });
    const rows = [...inn.querySelectorAll('.ylist > li')];
    const over = li => { const i = inkBox(li), r = slideRect(li); return i && i.h > r.h + 4 ? Math.max(.3, r.h / i.h) : 0; };   // a row with only a drawing can have no height at all: too tall as well
    set();
    inn.querySelectorAll('.ylist .yw').forEach(e => { const r = slideRect(e); if (r.w > A.w) { e.style.whiteSpace = 'normal'; e.dataset.fillws = '1'; } });
    // a row whose drawing grows with the row's width (a number line drawn at 100%) never fits by zoom alone: its drawings
    // get a height cap, so the row's words, drawing and answer stay inside the row (nothing runs into the next row)
    const cap = () => rows.forEach(li => { for (let n = 0; n < 3; n++) { const f = over(li); if (!f) break;
      li.querySelectorAll('svg').forEach(sv => { if (sv.parentElement.closest('svg')) return; const h = sv.getBoundingClientRect().height / (stage.getBoundingClientRect().width / 1600 || 1) / k;
        if (h > 8) { sv.style.maxHeight = Math.floor(h * f * 0.94) + 'px'; sv.dataset.fillmh = '1'; } }); } });
    let capped = false; inn.classList.remove('filltight', 'fillrow');
    for (let n = 0; n < 24 && k > FILL_MIN; n++) {
      // too big: a row's ink taller than the row, or the list's ink past the area (ink, not scroll sizes: line boxes overhang)
      const all = inkBox(inn);
      const tall = (all && (all.y + all.h > A.y + A.h + 2 || all.w > A.w + 2 || all.x + all.w > A.x + A.w + 24)) || rows.some(over);
      if (!tall) break;
      // before the words get too small to read from the back of the room: wider answers, and a fair share of the height for
      // the rows with a drawing (their own height counts as 0), then again from full size (final audit, 23 Dec: one
      // drawing shrank the whole answers list to a third of its size)
      if (!capped && (k < 0.66 || rows.some(li => slideRect(li).h < 60))) { capped = true; inn.classList.add('filltight'); k = 1; set(); continue; }
      // one long answer beside a drawing: only that answer gets smaller; the list never goes under half size
      if (capped === 2 && k < 0.5) { rows.forEach(li => { const a = li.querySelector(':scope > .a'); for (let f = 0.92; a && f > 0.5 && inkBox(a) && inkBox(a).h > slideRect(li).h + 2; f *= 0.92) { a.style.fontSize = 42 * f + 'px'; a.dataset.fillfs = '1'; } }); break; }
      if (capped === true && k < 0.5) { capped = 2; k = 0.75; set(); cap(); continue; }   // still too tall: the drawings give way
      k *= 0.93; set();
    }
    cap();
    // drawings still too small to see: the words stand beside the drawing, and the rows with a drawing share the height that
    // the other rows leave (27 Dec: under long words or a long answer a drawing could shrink to nothing)
    const minis = li => [...li.querySelectorAll('.ymini svg, .ymini img')].filter(v => !v.parentElement.closest('svg')), drawn = rows.filter(li => minis(li).length);
    if (!drawn.some(li => minis(li).some(v => { const r = slideRect(v); return r.h < 72 && r.w < 420; }))) return;
    inn.classList.remove('filltight'); inn.classList.add('fillrow');
    const want = Math.min(150, A.h / rows.length * 0.82), INK = 6;
    const meet = () => rows.some((li, i) => { const a = inkBox(li), b = rows[i + 1] && inkBox(rows[i + 1]); return a && (b ? a.y + a.h > b.y + INK : a.y + a.h > A.y + A.h + 2); });
    for (k = 1; ; k *= 0.94) {
      set(); drawn.forEach(li => minis(li).forEach(v => { v.style.maxHeight = '40px'; v.dataset.fillmh = '1'; }));     // first the words alone
      if (k <= 0.42 || ((k <= 0.5 || drawn.every(li => slideRect(li).h >= want)) && !meet())) break;
    }
    drawn.forEach(li => { const h = slideRect(li).h * 0.94, m = li.querySelector('.ymini'), V = minis(li); let c = h / k;
      for (let n = 0; n < 4; n++) { V.forEach(v => { v.style.maxHeight = Math.floor(c) + 'px'; }); const i = inkBox(m); if (!i || i.h <= h + 2) break; c *= h / i.h; } });
  }

  // work space under a prompt-only problem (Tim, 4 Dec): no label, no dashed box. Grid paper (the sheets' faint grid)
  // where students work out numbers; blank for drawing (and for a prompt with no numbers).
  const workGrid = t => !/\b(draw|in words)\b/i.test(t) && /\d/.test(t);
  function fillSlide(sec) {
    if (sec.dataset.ms === 'chart' || sec.dataset.ms === 'finish') return;   // Mastery Practice (mastery.js): its own layout
    if (sec.dataset.sec === 'Homework') return;   // the homework's own cards (homework.js, lessons/paper/paper.css)
    if (sec.dataset.sec === 'Title' || sec.dataset.sec === 'Where we are') return;   // laid out already (Where we are: M15, its own path of cards)
    const cells = [...sec.querySelectorAll(FILL_CELLS)];
    if (cells.length) {
      // grid slides: each problem grows in its own box; one exit problem gets the full width
      const eg = sec.querySelector('.egrid'); if (eg) eg.classList.toggle('fillone', eg.querySelectorAll(':scope > .ecell').length === 1);
      cells.forEach(fillCell);
      fillRows(sec, cells);
      return;
    }
    const area = fillWrap(sec, '.bar, style, script, template, .answer, .badge, .enrbadge, .rgb, .psb, .pm, .ps-layer, .talkf');   // .pm: the problem's corner button (probmenu.js) stays in its corner
    if (!area) return;
    sec.classList.add('fillsec');
    const bar = sec.querySelector(':scope > .bar');
    const top = bar ? slideRect(bar).y + slideRect(bar).h + 14 : 40;
    let side = sec.querySelector(':scope > .badge.pb') ? 110 : 50;
    // the Steps / Regenerate button column on the right: nothing under it (both sides the same, so the problem stays centered)
    const col = btnCol(sec); if (col) side = Math.max(side, Math.ceil(1600 - col + 12));
    sec.dataset.fillcol = col ? Math.round(col) : '';
    Object.assign(area.style, { top: top + 'px', left: side + 'px', right: side + 'px' });
    const talk0 = sec.querySelector(':scope > .talkf'), talk = talk0 && talk0.style.display !== 'none' ? talk0 : null; if (talk0 && !talk) area.style.removeProperty('bottom');      /* put away while the slide has new numbers (newnums.js) */      // Talk first (We Do 1): the problem fills the room over the two answers
    // important: stems.css sets the area's bottom for the "I can" line with !important, which let the Talk first box cover the
    // picture on teachers' screens (Tim, 26 Dec; test browsers have the line off, open a lesson with ?stems=auto to see it)
    if (talk) area.style.setProperty('bottom', Math.ceil(900 - slideRect(talk).y + 16) + 'px', 'important');
    const inn = area.querySelector(':scope > .fillin');
    const onlyPrompt = !talk && inn.querySelector(':scope > .prompt') && !inn.querySelector(':scope > :not(.prompt)');
    sec.classList.toggle('filllist', !!inn.querySelector(':scope > .ylist'));
    if (sec.classList.contains('filllist')) return fillList(area);
    if (onlyPrompt) {               // prompt large, the work space under it (grid paper or blank)
      sec.classList.add('fillprompt');
      if (!area.querySelector('.fillwork')) { const w = document.createElement('div');
        w.className = 'fillwork' + (workGrid(inn.textContent) ? ' fillgrid' : ''); area.appendChild(w); }
      fillBlocks(area, 0.26);
      const w = area.querySelector('.fillwork');            // grid paper: whole squares only
      if (w.classList.contains('fillgrid')) {
        Object.assign(w.style, { flex: '', height: '', width: '', alignSelf: '' }); const r = slideRect(w), SQ = 56;
        Object.assign(w.style, { flex: 'none', height: (Math.floor((r.h - 4) / SQ) * SQ + 4) + 'px', width: (Math.floor((r.w - 4) / SQ) * SQ + 4) + 'px', alignSelf: 'center' });
      }
    } else fillOne(area);
  }
  // one problem box (warm-up, check, exit, answers): its problem grows in the box, clear of its badge, label and answer
  function fillCell(c) {
    c.classList.add('fillcell'); const a = fillWrap(c, '.badge, .wtag, .aval, template, style, script, .rgb, .psb, .pm, .ps-layer'); if (!a) return;
    const av = c.querySelector(':scope > .aval');        // an answer stays pinned at the bottom: the question centers above it
    if (av) {                                            // a long answer ("= the heart (on the right): ...") takes at most 30% of the box
      av.style.zoom = ''; const lim = 0.3 * slideRect(c).h, h = slideRect(av).h;
      if (h > lim) av.style.zoom = Math.max(0.35, lim / h).toFixed(3);
    }
    a.style.top = a.style.bottom = a.style.left = a.style.right = '';
    // the problem starts under the box's number badge and topic label (nothing on top of them; Tim, 5 Dec, night); a box
    // that takes the full row (short and wide) keeps its height: the problem starts right of the badge, under the label
    const cr = slideRect(c), low = r => Math.ceil(r.y + r.h - cr.y + 6);
    const bd = [...c.querySelectorAll(':scope > .badge')].map(slideRect).filter(r => r.w > 1), tg = [...c.querySelectorAll(':scope > .wtag')].map(slideRect).filter(r => r.w > 1);
    const a0 = slideRect(a);
    if (c.classList.contains('fillrow') && bd.length) {
      const top = Math.max(0, ...tg.map(low)); if (top > a0.y - cr.y) a.style.top = top + 'px';
      const left = Math.ceil(Math.max(...bd.map(r => r.x + r.w - cr.x)) + 10); if (left > a0.x - cr.x) a.style.left = left + 'px';
    } else {
      const under = Math.max(0, ...bd.concat(tg).map(low));
      if (under > a0.y - cr.y) a.style.top = under + 'px';
    }
    fillCellBox(a);                                      // centered in the whole box, like the warm-up (the picture beside the words when that makes it bigger)
    if (av) {                                            // only if it would touch the answer: keep clear of its band at the bottom
      const i = inkBox(a), r = slideRect(av);
      const hits = (i, r) => i && i.x < r.x + r.w && i.x + i.w > r.x && i.y < r.y + r.h + 8 && i.y + i.h > r.y - 8;
      if (hits(i, r)) {
        // a band clear of the answer at the bottom; or, when the answer is short and sits in the bottom-right corner
        // (warm-up answers: "= 7"), a column left of it, so the problem keeps the box's full height (M3, 11 Dec: K and
        // PK answer boxes shrank their problem to a third). The layout with the bigger problem is kept.
        const size = () => { const p = a.querySelector(':scope > .fillin > :is(' + FILL_PIC + ')'), b = inkBox(p || a); return b ? b.w * b.h : 0; };
        a.style.bottom = (Math.round(r.h) + (c.matches('.ccell') ? 56 : 30)) + 'px'; fillCellBox(a);
        const ai = inkBox(av) || r, cr2 = slideRect(c);
        if ((c.matches('.nn-ans') || a.querySelector(':scope > .fillin > :is(' + FILL_PIC + ')')) && ai.w < 0.35 * cr2.w && ai.x > cr2.x + 0.5 * cr2.w) {
          const s1 = size(), keepB = a.style.bottom;
          a.style.bottom = ''; a.style.right = Math.ceil(cr2.x + cr2.w - ai.x + 14) + 'px'; fillCellBox(a);
          if (hits(inkBox(a), ai) || size() <= s1 * 1.05) { a.style.right = ''; a.style.bottom = keepB; fillCellBox(a); }
        }
      }
    }
  }
  // warm-up boxes (Tim, 5 Dec, night): a picture problem whose picture cannot fill its half box (a number line, a strip of
  // counters: too wide to fill the height beside the words, too short to fill the width) takes the full row, where it sits
  // beside the words the row's full height; a box left alone in its row takes the full row too (no hole). The rows share
  // the slide's height. Kept only when those pictures come out bigger.
  function fillRows(sec, cells) {
    const g = sec.querySelector(':scope .w4grid, :scope .agrid.w4ans'); if (!g) return;
    const own = cells.filter(c => c.parentElement === g); if (own.length < 2) return;
    if (g.classList.contains('fillrows')) {            // filled again (a new size, the Steps column came): start from the 2 x 2 boxes
      g.classList.remove('fillrows'); g.style.height = ''; own.forEach(c => c.classList.remove('fillrow')); own.forEach(fillCell); }
    const pic = c => { const inn = c.querySelector(':scope > .fillarea > .fillin'); const p = inn ? [...inn.children].filter(e => e.matches(FILL_PIC)) : [];
      return p.length === 1 && inn.children.length > 1 ? p[0] : null; };
    const fit = c => { const p = pic(c), a = c.querySelector(':scope > .fillarea'); if (!p || !a) return null;
      const r = inkBox(p), A = slideRect(a); return r ? { a: r.w * r.h, s: Math.max(r.h / A.h, r.w / A.w), ar: r.w / r.h } : null; };
    const before = own.map(fit);
    const want = own.map((c, i) => !!before[i] && before[i].s < FILL_RULE - 0.005 && before[i].ar > 1.5);
    if (!want.some(Boolean)) return;
    const span = own.map((c, i) => want[i] || c.classList.contains('span2'));
    let rows = 0, col = 0;
    own.forEach((c, i) => { if (span[i]) { if (col === 1) span[i - 1] = true; rows++; col = 0; }
      else if (col === 0) { rows++; col = 1; } else col = 0; });
    if (col === 1) span[own.length - 1] = true;
    const gr = slideRect(g), h = Math.floor(900 - 14 - gr.y);
    const apply = on => { g.classList.toggle('fillrows', on); g.style.height = on ? h + 'px' : ''; g.style.setProperty('--w4n', rows);
      own.forEach((c, i) => c.classList.toggle('fillrow', on && span[i])); own.forEach(fillCell); };
    apply(true);
    const after = own.map(fit), grew = own.every((c, i) => !want[i] || (after[i] && after[i].a >= before[i].a * 1.25));
    if (!grew) apply(false);
  }
  // the left edge (slide px) of a button column on the right of a one-problem slide, or 0. The problem's corner pair
  // (probmenu.js: Feedback and +) sits in the slide's bottom-right corner and keeps its own band at the bottom (--pmh),
  // so it takes no column (Tim, 10 Dec, S2)
  function btnCol(sec) {
    let x = 0;
    sec.querySelectorAll(':scope > .pm:not(.pm-page):not(.pm-slide)').forEach(c => { if (getComputedStyle(c).display === 'none') return;
      const r = slideRect(c); if (r.w > 1 && r.x > 800) x = x ? Math.min(x, r.x) : r.x; });
    return x;
  }
  // one problem on the slide (I Do, We Do, You Do one at a time): a square or tall picture (a grid, a clock, an array, a
  // shape) sits the full height beside the words (words left, picture right) when that makes it bigger; a wide strip
  // (a number line, a bar, a row of counters) stays under the words and grows to the full width (Tim, 4 and 5 Dec)
  function fillOne(area) {
    area.querySelectorAll(':scope > .fillin.fillearn').forEach(e => { e.classList.remove('fillearn', 'learntop'); e.style.zoom = ''; e.style.width = ''; e.querySelectorAll(':scope > .learn').forEach(x => { x.style.maxWidth = ''; }); const v = e.querySelector(':scope > .lvis'), sv = v && [...v.querySelectorAll('svg, img')].find(x => !x.parentElement.closest('svg'));
      if (sv && sv.dataset.ls != null) { sv.style.cssText = sv.dataset.ls; delete sv.dataset.ls; } });
    area.querySelectorAll('.learn > .lvis [data-gl]').forEach(e => { e.style.cssText = e.dataset.gl; delete e.dataset.gl; });   // growLearn's size off first
    fillPicture(area, [0.66, 0.74, 0.8]); growLearn(area); learnSide(area); bigSum(area); }
  // a Learn slide built with the picture as its own block (.learn.lsplit, M8): besides the picture rule's layouts, try the
  // key words beside the picture with the rule and "Say it" lines under both, the picture grown into all the room left.
  // The layout with the bigger picture is kept (the rule's layouts keep the words big, but leave the picture small when
  // there are many key words)
  function learnSide(area) {
    const inn = area.querySelector(':scope > .fillin'), L = inn && inn.querySelector(':scope > .learn.lsplit'), pic = inn && inn.querySelector(':scope > .lvis');
    const sv = pic && [...pic.querySelectorAll('svg, img')].find(e => !e.parentElement.closest('svg')); if (!L || !sv) return;
    const A = slideRect(area); if (!A.w || !A.h) return;
    const size = () => { const r = slideRect(sv); return r.w && r.h ? Math.min(1, Math.max(r.h / A.h, r.w / A.w)) : 0; };
    const s0 = size(), side = [...inn.classList].filter(c => /^fill(side|split)$/.test(c)), z = [...inn.children].map(e => [e, e.style.cssText]), keep = sv.style.cssText;
    unSide(area); inn.classList.add('fillearn'); [...inn.children].forEach(e => { e.style.zoom = ''; e.style.width = ''; });
    inn.style.zoom = ''; inn.style.width = A.w + 'px'; sv.style.maxWidth = 'none'; sv.style.maxHeight = 'none';
    const r0 = sv.getBoundingClientRect(), k = (stage.getBoundingClientRect().width / 1600) || 1, w0 = r0.width / k, h0 = r0.height / k;
    const fits = () => { const i = inkBox(inn); return i && i.y >= A.y - 1 && i.y + i.h <= A.y + A.h + 1 && i.w <= A.w + 1 && !(L.scrollWidth > L.clientWidth + 2); };
    const set = f => { sv.style.width = (w0 * f) + 'px'; sv.style.height = (h0 * f) + 'px'; };
    // the words at their own size, or smaller down to the 0.75x floor; for each, the biggest picture that still fits
    // and the key words' column at half the width, or wider (fewer lines, so more height for the picture)
    const zw = (z, cw) => { inn.style.zoom = z; inn.style.width = (A.w / z) + 'px'; L.style.maxWidth = (A.w * cw / z) + 'px'; };
    // the layouts are scored on the picture AND on how big the key words are: a big picture beside tiny words loses to a
    // smaller picture with words the class can read (full audit, 23 Dec: 1 more). Three layouts are tried: the picture
    // rule's own, the words beside the picture, and the words in a row across the top with the picture under them
    const bw = L.querySelector('.chip b'), wh = () => bw ? bw.getBoundingClientRect().height / k : 1, NEED = 1;
    const tx = [...sv.querySelectorAll('text')].filter(e => e.textContent.trim()), small = () => tx.length ? Math.min(1, Math.min(...tx.map(e => e.getBoundingClientRect().height || 99)) / k / 34) : 1;   // the smallest words in the picture
    const score = (sz, z, t = 1) => sz * Math.pow(Math.min(1, z / NEED), 2) * t;
    zw(1, 0.5); const full = wh() || 1; let best = null;
    const grow = (z, top, cw) => {
      zw(z, cw); set(0.05); if (!fits()) return;
      let lo = 0.05, hi = Math.min(picCap(pic), 6) / z;
      for (let n = 0; n < 9; n++) { const m = (lo + hi) / 2; set(m); if (fits()) lo = m; else hi = m; }
      set(lo); const sz = fits() ? size() : 0, v = score(sz, z, small());
      if (sz && (!best || v > best.v + 0.015)) best = { v, z, cw, lo, top };
    };
    if (w0 && h0) {
      for (const z of [1, 0.9, 0.8, 0.72, 0.65, 0.6, 0.55, 0.5, 0.44, 0.38]) { if (best && (z < 0.55 || score(1, z) <= best.v)) break; for (const cw of [0.5, 0.6, 0.7]) grow(z, false, cw); }
      if (L.querySelectorAll('.chip').length > 1) { inn.classList.add('learntop'); for (const z of [1, 0.9, 0.8, 0.72, 0.65, 0.6]) { if (best && score(1, z) <= best.v) break; grow(z, true, 1); } inn.classList.remove('learntop'); }
    }
    // the picture rule's own layout, scored the same way
    const put = () => { inn.style.zoom = ''; inn.style.width = ''; L.style.maxWidth = ''; inn.classList.remove('fillearn', 'learntop'); side.forEach(c => inn.classList.add(c)); z.forEach(([e, c]) => { e.style.cssText = c; }); sv.style.cssText = keep; };
    const zi = inn.style.cssText; put(); const v0 = score(s0, wh() / full, small());
    if (best && best.v > v0 + 0.01) { unSide(area); inn.classList.add('fillearn'); inn.classList.toggle('learntop', best.top); [...inn.children].forEach(e => { e.style.zoom = ''; e.style.width = ''; }); inn.style.cssText = zi; sv.style.maxWidth = 'none'; sv.style.maxHeight = 'none'; zw(best.z, best.cw); set(best.lo); sv.dataset.ls = keep; }
  }
  // a Learn slide (.learn: key words beside a picture): the block shrinks to fit the words' width, and its picture keeps
  // its own size cap, leaving the slide's lower part empty. The picture grows into the free height and width, as big as
  // still fits with the rule and "Say it" lines (Tim, 6 Dec: "the picture takes up most of the box")
  function growLearn(area) {
    const inn = area.querySelector(':scope > .fillin'), L = inn && inn.querySelector(':scope > .learn'); if (!L) return;
    const pic = L.querySelector(':scope > .lvis'), sv = pic && [...pic.querySelectorAll('svg, img')].find(e => !e.parentElement.closest('svg')); if (!sv) return;
    const A = slideRect(area), r0 = sv.getBoundingClientRect(); if (!r0.width || !r0.height) return;
    const st = stage.getBoundingClientRect(), k = (st.width / 1600 || 1) * (parseFloat(L.style.zoom) || 1);
    const w0 = r0.width / k, h0 = r0.height / k, ar = w0 / h0, keep = sv.style.cssText;
    const fits = () => { const i = inkBox(inn), lr = slideRect(L); return i && i.y >= A.y - 1 && i.y + i.h <= A.y + A.h + 1 && i.w <= A.w + 1 && lr.x + lr.w <= A.x + A.w + 1 && !(L.scrollWidth > L.clientWidth + 2); };
    const set = f => { sv.style.maxWidth = 'none'; sv.style.maxHeight = 'none'; sv.style.width = (w0 * f) + 'px'; sv.style.height = (h0 * f) + 'px'; };
    let lo = 1, hi = Math.min(picCap(pic), 3);
    for (let n = 0; n < 8; n++) { const m = (lo + hi) / 2; set(m); if (fits()) lo = m; else hi = m; }
    if (lo > 1.04) { set(lo); sv.dataset.gl = keep; } else sv.style.cssText = keep;
  }
  function fillAgain(sec) {      // pictures and fonts that arrive late change the size: fill again
    sec.querySelectorAll('img').forEach(im => { if (!im.complete) im.addEventListener('load', () => { if (sec.classList.contains('on')) fitSlide(sec); }, { once: true }); });
    // a font this slide is the first to use starts loading only now (the page's fonts.ready came earlier): the fill was
    // measured with the fallback font, so fill again once it is in (Tim, 6 Dec: Check pictures and words at half size)
    if (document.fonts && document.fonts.status === 'loading') document.fonts.ready.then(() => { if (sec.classList.contains('on')) fitSlide(sec); });
  }
  if (FILL && document.fonts && document.fonts.ready) document.fonts.ready.then(() => { const s = slides[cur]; if (s) fitSlide(s); });

  function fitSlide(sec) {
    if (!sec || !sec.classList.contains('on')) return;
    if (FILL) { try { fillSlide(sec); fillAgain(sec);
      // the first fill of a slide can be measured before its pictures settle (fitSvgs, unclipSvgs on its first show):
      // fill it once more on the next frame (Tim, 6 Dec: Check pictures and words at half size until the slide is revisited)
      if (!sec.dataset.fill2) { sec.dataset.fill2 = '1'; requestAnimationFrame(() => requestAnimationFrame(() => fitSlide(sec))); }
      return; } catch (e) { } }
    try {
      sec.querySelectorAll(PROB_SEL).forEach(c => fitBox(c, () => c.clientHeight, () => c.clientWidth));
      // the slide itself: everything inside 1600 × 900
      const bottom = () => { const t = sec.getBoundingClientRect(), k = t.height / 900 || 1; let m = 0;
        sec.querySelectorAll(':scope > .fitz > *, :scope > *:not(.fitz):not(template)').forEach(e => { const r = e.getBoundingClientRect(); if (r.height) m = Math.max(m, (r.bottom - t.top) / k); }); return m; };
      const w0 = sec.querySelector(':scope > .fitz'); if (w0) w0.style.zoom = '';
      let b = bottom();
      if (b > 902) { const w = zoomWrap(sec); let k = 1;
        for (let n = 0; n < 6 && b > 902 && k > 0.4; n++) { k *= Math.max(0.6, Math.min(0.98, 890 / b)); w.style.zoom = k; b = bottom(); } }
    } catch (e) { }
  }


  /* ---------- You Do pop-up: one problem, big, for the whole class ---------- */
  // Click a problem on the You Do slide (or pick it with ▲ ▼ and press ⤢ or Enter). The pen works on it, with its own ink.
  // ◀ Back and Next ▶ on its title bar, ↑ ↓, the toolbar ◀ ▶ and the arrow keys cycle through the problems (after the last
  // comes the first); ✕ Close or Esc closes it. The yellow glow and Guide D note follow the problem shown.
  const popEl = document.createElement('div'); popEl.id = 'ydpop'; popEl.hidden = true;
  popEl.innerHTML = '<div class="ypb"><div class="ypi"></div></div>';
  // the title bar sits above the ink, so ✕ Close works with the pen on
  const popHead = document.createElement('div'); popHead.id = 'ydhead'; popHead.hidden = true;
  popHead.innerHTML = `<span class="ypt"></span><span class="ypn"><button class="ypp" title="Previous problem (↑ or ←)">${LUW('chevron-left', 'Back')}</button><button class="ypf" title="Next problem (↓ or →)"><span class="luw">Next</span>${LU('chevron-right')}</button><button class="ypx" title="Close (Esc)">${LUW('x', 'Close')}</button></span>`;
  ink.before(popEl); ink.after(popHead);
  const popTpl = () => [...slides[cur].querySelectorAll('template.ypop')];
  // what the big view shows: the You Do templates, or (Tim, 5 Dec) the problem boxes of any slide with several problems
  // (warm-up, check, exit, answers): a tap on a box shows it big
  const popList = () => { const ts = popTpl(); return ts.length ? ts : probs(); };
  function openPop(n) {
    const ts = popList(); if (!ts.length || mode !== 'slides') return false;
    pop = Math.max(0, Math.min(ts.length - 1, n));
    const body = popEl.querySelector('.ypi'), hideAns = r => { const m = MANS(); if (m && m.cellHide) m.cellHide(r); };
    hideAns(body);                      // the next problem in the big view starts with its answer hidden
    const it = ts[pop];
    popEl.classList.remove('yppic', 'ypgen'); popHead.classList.remove('yppic', 'ypgen'); popHead.querySelectorAll('.ypgtools').forEach(x => x.remove());
    if (it.tagName === 'TEMPLATE') { popEl.classList.remove('ypcell'); body.replaceChildren(it.content.cloneNode(true)); }
    else {
      // a copy of the box inside a copy of its grid (the slide's styles are written for "grid > box"), at its own size
      popEl.classList.add('ypcell');
      const grid = document.createElement(it.parentElement.tagName); grid.className = it.parentElement.className; grid.classList.add('ypgrid');
      const c = it.cloneNode(true); c.classList.remove('picked', 'wshow'); hideAns(c); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(x => x.removeAttribute('id'));
      // its size as on the slide (a fill-mode box's own rule is height:auto!important, and its content is placed
      // absolutely: without this the copy collapsed to a thin strip, Tim 6 Dec)
      c.style.width = it.offsetWidth + 'px'; c.style.setProperty('height', it.offsetHeight + 'px', 'important'); c.style.margin = '0';
      // the copied corner button would grow with the box and do nothing: the pop-up gets a small live one (popMenu)
      c.querySelectorAll(':scope > .pm').forEach(x => x.remove()); c.classList.remove('ps-playing');
      grid.style.cssText = `display:block;width:${it.offsetWidth}px;margin:0;padding:0`; grid.appendChild(c);
      body.replaceChildren(grid);
      // the problem fills the big view (Tim, 6 Dec): the copy takes the view's shape (wider or taller than on the slide),
      // then grows its picture and words in it the way the slide fill does
      body.style.transform = ''; popEl.hidden = false;
      const bx = popEl.querySelector('.ypb'), bw = bx.clientWidth - 40, bh = bx.clientHeight - 24;
      if (bw > 0 && bh > 0) {
        let W = it.offsetWidth, H = it.offsetHeight;
        if (W / H > bw / bh) H = Math.round(W * bh / bw); else W = Math.round(H * bw / bh);
        c.style.width = W + 'px'; c.style.setProperty('height', H + 'px', 'important'); grid.style.width = W + 'px';
        if (FILL && c.classList.contains('fillcell')) { try { fillCell(c); } catch (e) { } }
      }
    }
    fitSvgs(body);
    const sec = secOf(cur), name = it.tagName === 'TEMPLATE' ? 'You Do' : (sec === 'Check' ? 'Check' : sec);
    popHead.querySelector('.ypt').textContent = `${name} ${pop + 1} of ${ts.length}`;
    popEl.hidden = false; popHead.hidden = false; document.body.classList.add('popopen');
    popMenu(it.tagName === 'TEMPLATE' ? null : it);
    fitPop(); body.querySelectorAll('img').forEach(im => { if (!im.complete) im.addEventListener('load', fitPop, { once: true }); });
    if (pick !== pop) setPick(pop);
    redraw(); return true;
  }
  // a tap on a picture shows the picture big (Tim, 5 Dec: e.g. the small clock in a warm-up box); the pen works on it with
  // its own ink; ✕, Esc or a tap outside closes it. Back / Next are hidden (one picture).
  const PIC_BASE = 1000;                   // picture views use pop numbers from 1000 (their own ink)
  function picList() { return [...slides[cur].querySelectorAll('img, svg')].filter(isPic); }
  function isPic(e) {
    if (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg')) return false;   // only the outer picture
    if (e.closest('.bar, .badge, .wtag, .titlebox, template, #ydpop, .lu, .np-strip, button')) return false;
    const r = e.getBoundingClientRect(); return r.width > 18 && r.height > 18;
  }
  function openPicture(el) {
    if (mode !== 'slides') return false;
    const list = picList(), i = list.indexOf(el); if (i < 0) return false;
    pop = PIC_BASE + i;
    popEl.classList.remove('ypcell', 'ypgen'); popEl.classList.add('yppic'); popHead.classList.remove('ypgen'); popHead.querySelectorAll('.ypgtools').forEach(x => x.remove());
    const body = popEl.querySelector('.ypi'), c = el.cloneNode(true);
    const r = el.getBoundingClientRect(), k0 = scale || 1;
    c.removeAttribute('id'); c.style.cssText = `width:${r.width / k0}px;height:${r.height / k0}px;display:block`;
    const box = document.createElement('div'); box.className = 'yppicbox'; box.appendChild(c);
    body.replaceChildren(box);
    popHead.querySelector('.ypt').textContent = 'Picture';
    popHead.classList.add('yppic');
    popEl.hidden = false; popHead.hidden = false; document.body.classList.add('popopen');
    fitPop(); redraw(); return true;
  }
  // a generated problem (regenbtns.js: Easier, Same, Harder on a lesson problem): its card big in the same view, with its
  // own ink (cleared for each new problem: a new problem starts clean). node: the card; title: the title bar's words;
  // tools: an element put in the title bar before Close (the card's own buttons). Back / Next are hidden (one problem).
  const GEN_BASE = 2000;
  function openGen(node, title, tools) {
    if (mode !== 'slides') return false;
    pop = GEN_BASE;
    popEl.classList.remove('ypcell', 'yppic'); popEl.classList.add('ypgen');
    popHead.classList.remove('yppic'); popHead.classList.add('ypgen');
    popEl.querySelector('.ypi').replaceChildren(node);
    popHead.querySelector('.ypt').textContent = title || 'New problem';
    popHead.querySelectorAll('.ypgtools').forEach(x => x.remove());
    if (tools) { tools.classList.add('ypgtools'); popHead.querySelector('.ypn').prepend(tools); }
    delete strokes[inkKey()]; store('ink', strokes);
    popEl.hidden = false; popHead.hidden = false; document.body.classList.add('popopen');
    fitPop(); redraw(); return true;
  }
  /* the big view of a box: the box's corner pair (Feedback and +) in the box's top-right corner (Tim, 6 Dec), outside
     the scaled copy so it keeps its size. Its buttons are the box's own (Feedback, and in the + group Steps, Answer,
     Easier, Same, Harder, Practice): a touch closes the big view and runs that button on the slide's box. */
  const POPM = 22, POPW = 2 * POPM + 4;     // one button's size on screen (px), and the pair's width
  let popM = null, popSrc = null;
  function popMenu(src) {
    if (popM) { popM.remove(); popM = null; }
    popSrc = src; const orig = src && src.querySelector(':scope > .pm'); if (!orig || !orig.querySelector('.pm-g [data-pm]')) return;
    popM = orig.cloneNode(true); popM.removeAttribute('id');
    popM.className = 'pm pm-pop pm-at-d'; popM.style.cssText = `--pmu:${(1 / (scale || 1)).toFixed(4)}`;      // the stage is scaled: POPM screen px
    const fb = popM.querySelector(':scope > .pm-fb'); if (fb) fb.onclick = e => { e.stopPropagation(); const t = orig.querySelector(':scope > .pm-fb'); closePop(); if (t) t.click(); };
    popM.querySelector('.pm-b').onclick = e => { e.stopPropagation(); const o = !popM.classList.contains('open'); popM.classList.toggle('open', o); popM.querySelector('.pm-b').setAttribute('aria-expanded', String(o)); };
    popM.querySelectorAll('.pm-g [data-pm]').forEach(b => b.onclick = e => {
      e.stopPropagation(); const k = b.dataset.pm, t = orig.querySelector(`.pm-g [data-pm="${k}"]`);
      closePop(); if (t) t.click(); });
    popEl.querySelector('.ypb').appendChild(popM);
  }
  function placePopMenu() {
    if (!popM) return;
    const c = popEl.querySelector('.ypi .ypgrid > *'), bx = popEl.querySelector('.ypb'); if (!c) return;
    const r = c.getBoundingClientRect(), b = bx.getBoundingClientRect();
    const z = scale || 1; popM.style.setProperty('--pmu', (1 / z).toFixed(4));
    popM.style.top = Math.max(4, (r.top - b.top) / z + 6) + 'px'; popM.style.left = Math.min(b.width / z - POPW / z - 4, (r.right - b.left) / z - POPW / z - 6) + 'px';
  }
  popEl.addEventListener('click', e => { if (popM && popM.classList.contains('open') && !e.target.closest('.pm')) popM.classList.remove('open'); });
  function closePop(quiet) {
    if (popM) { popM.remove(); popM = null; popSrc = null; }
    if (pop < 0) return false;
    pop = -1; popEl.hidden = true; popHead.hidden = true; document.body.classList.remove('popopen'); popEl.classList.remove('yppic', 'ypgen'); popHead.classList.remove('yppic', 'ypgen');
    popHead.querySelectorAll('.ypgtools').forEach(x => x.remove());
    if (!quiet) redraw();
    return true;
  }
  function fitPop() {                       // shrink a tall problem so all of it shows
    const box = popEl.querySelector('.ypb'), body = popEl.querySelector('.ypi');
    body.style.transform = '';
    if (popEl.classList.contains('yppic')) {    // a picture: as big as the view allows (up to 6x), centered
      const g = body.firstElementChild; if (!g) return;
      const k = Math.min(6, (box.clientWidth - 40) / g.offsetWidth, (box.clientHeight - 24) / g.offsetHeight);
      body.style.transform = `translate(${Math.max(0, (box.clientWidth - g.offsetWidth * k) / 2)}px, ${Math.max(0, (box.clientHeight - g.offsetHeight * k) / 2)}px) scale(${k})`;
      return;
    }
    if (popEl.classList.contains('ypgen')) {    // a generated problem's card: as big as the view allows (up to 2.4x), centered
      const g = body.firstElementChild; if (!g) return;
      const k = Math.min(2.4, (box.clientWidth - 40) / g.offsetWidth, (box.clientHeight - 24) / g.offsetHeight);
      body.style.transform = `translate(${Math.max(0, (box.clientWidth - g.offsetWidth * k) / 2)}px, ${Math.max(0, (box.clientHeight - g.offsetHeight * k) / 2)}px) scale(${k})`;
      return;
    }
    if (popEl.classList.contains('ypcell')) {   // a box from the slide: as big as the view allows, centered
      const g = body.firstElementChild; if (!g) return;
      const k = Math.min(2.6, (box.clientWidth - 40) / g.offsetWidth, (box.clientHeight - 24) / g.offsetHeight);
      body.style.transform = `translate(${Math.max(0, (box.clientWidth - g.offsetWidth * k) / 2)}px, ${Math.max(0, (box.clientHeight - g.offsetHeight * k) / 2)}px) scale(${k})`;
      placePopMenu();
      return;
    }
    const k = Math.min(1, (box.clientHeight - 12) / body.scrollHeight);
    if (k < 1) body.style.transform = `scale(${k})`;
  }
  // cycle through the You Do problems without closing: after the last comes the first again
  function stepPop(d) { if (pop >= PIC_BASE) return; const n = popList().length; if (n) setPick((pop + d + n) % n); }
  popHead.querySelector('.ypx').onclick = () => closePop();
  popHead.querySelector('.ypp').onclick = () => stepPop(-1);
  popHead.querySelector('.ypf').onclick = () => stepPop(1);

  /* ---------- ink: pen, highlighter, eraser (finger, stylus or mouse; built for a Promethean touch board) ----------
     Pointer Events with pointer capture and coalesced points (smooth lines), touch-action:none on the canvas while a pen
     tool is on (no page scroll or zoom), palm rejection (one drawing pointer at a time; a stylus beats a finger; a finger
     right after the stylus, or a big contact patch, is ignored; two fingers on the student sheet scroll it).
     Each canvas keeps its logical size (slides 1600 × 900, sheet pages 1240 wide) and draws at the screen's real
     resolution (devicePixelRatio); a resize redraws every stroke from its points, so no ink is lost. */
  const inkKey = () => pop >= 0 ? cur + ':y' + pop : cur;      // the You Do pop-up has its own ink for each problem
  ink._lw = 1600; ink._lh = 900;
  var inkReady = false;
  function DPR() { return Math.min(3, window.devicePixelRatio || 1); }
  function sizeCanvas(cv) {                 // backing store = its size on screen × devicePixelRatio (capped)
    const r = cv.getBoundingClientRect(); if (!r.width || !r.height) return false;
    const k = Math.min(DPR(), 4096 / r.width), W = Math.round(r.width * k), Hh = Math.round(r.height * k);
    if (cv.width === W && cv.height === Hh) return false;
    cv.width = W; cv.height = Hh; return true;
  }
  function paint(cv, list) {
    const c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, cv.width, cv.height);
    c.setTransform(cv.width / cv._lw, 0, 0, cv.height / cv._lh, 0, 0);
    (list || []).forEach(s => { if (s.f) drawInkFill(c, s, list, cv._lw, cv._lh, cv._wall); });     // S13: Magic color fills, under the ink
    (list || []).forEach(s => { if (!s.f) drawStroke(c, s); });
  }
  /* ---------- S13: Magic color inside a closed shape the teacher drew with the pen ----------
     A fill is kept in the ink list as { f: 1, c, a, p: [[x, y]] } (the tap): its area is worked out from the pen strokes
     around it each time it is drawn, so it is tiny to save, and Undo, Redo, Clear and the Eraser treat it as a stroke.
     Gaps in the drawn line up to 2 × INK_GAP are closed (each stroke is drawn INK_GAP fatter on each side, the area is
     flooded inside, then grown back by INK_GAP under the line). A tap where the flood reaches the edge is not inside.
     Tim (10 Dec): a fill is always at least 50 % see-through (INK_A), so what is inside the shape stays in view; the gap
     closed stays small (about 1 cm on the board). Slides, the You Do pop-up and the sheet / PDF view pages. */
  const INK_GAP = 12, INK_Q = 0.5, INK_A = 0.5;    // logical px (a slide is 1600 wide); the area is worked out at half size
  // a sheet page is 1240 wide and its pen is 1240 / 1600 × 1.1 of the slide's: its gap is the same share
  const inkGap = lw => lw === 1600 ? INK_GAP : INK_GAP * 1240 / 1600 * 1.1;
  // a PDF-only sheet page (wall: its picture canvas): the page's own dark lines are walls too, so a tap inside a shape
  // printed on the page fills it (Tim 14 Dec item 7). Worked out once per page at the fill's half size
  function wallOf(base, W, H) {
    if (base._wd && base._wd.W === W) return base._wd.m;
    const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
    g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); g.drawImage(base, 0, 0, W, H);
    const d = g.getImageData(0, 0, W, H).data, m = new Uint8Array(W * H);
    for (let i = 0; i < m.length; i++) if (d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11 < 200) m[i] = 1;
    Object.defineProperty(base, '_wd', { value: { W, m }, writable: true, configurable: true, enumerable: false });
    return m;
  }
  function inkFillMask(list, x, y, lw, lh, wall) {
    const GAP = inkGap(lw);
    const W = Math.round(lw * INK_Q), H = Math.round(lh * INK_Q), lines = list.filter(s => !s.f && !s.hl && s.p.length > 1);
    if (!lines.length && !wall) return null;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const g = cv.getContext('2d'); g.setTransform(INK_Q, 0, 0, INK_Q, 0, 0);
    lines.forEach(s => drawStroke(g, { c: '#000', w: s.w + 2 * GAP, p: s.p }));
    const d = g.getImageData(0, 0, W, H).data, wm = wall ? wallOf(wall, W, H) : null;
    const isWall = j => d[j * 4 + 3] > 100 || (wm && wm[j]);
    const sx = Math.round(x * INK_Q), sy = Math.round(y * INK_Q); if (sx < 0 || sy < 0 || sx >= W || sy >= H) return null;
    if (isWall(sy * W + sx)) return null;                                // on the line
    const reg = new Uint8Array(W * H), st = [sy * W + sx]; reg[st[0]] = 1;
    let x0 = W, y0 = H, x1 = 0, y1 = 0, n = 0;
    while (st.length) {
      const i = st.pop(), px = i % W, py = (i - px) / W;
      if (px === 0 || py === 0 || px === W - 1 || py === H - 1) return null;   // reaches the edge: not a closed shape
      if (wm && ++n > W * H * 0.3) return null;                          // a page's open white space (a frame round the page) is not a shape
      if (px < x0) x0 = px; if (px > x1) x1 = px; if (py < y0) y0 = py; if (py > y1) y1 = py;
      for (const j of [i - 1, i + 1, i - W, i + W]) if (!reg[j] && !isWall(j)) { reg[j] = 1; st.push(j); }
    }
    // grow back under the line (a square of the gap: rows, then columns)
    const r = Math.round(GAP * INK_Q), a = new Uint8Array(W * H), b = new Uint8Array(W * H);
    for (let py = Math.max(0, y0 - 1); py <= Math.min(H - 1, y1 + 1); py++) for (let px = Math.max(0, x0 - 1); px <= Math.min(W - 1, x1 + 1); px++)
      if (reg[py * W + px]) for (let k = Math.max(0, px - r); k <= Math.min(W - 1, px + r); k++) a[py * W + k] = 1;
    for (let px = Math.max(0, x0 - r); px <= Math.min(W - 1, x1 + r); px++) for (let py = Math.max(0, y0 - 1); py <= Math.min(H - 1, y1 + 1); py++)
      if (a[py * W + px]) for (let k = Math.max(0, py - r); k <= Math.min(H - 1, py + r); k++) b[k * W + px] = 1;
    // a page's own line is not crossed: the grown edge stops on the far side of a printed line (only pen lines are grown under)
    if (wm) for (let j = 0; j < b.length; j++) if (b[j] && !reg[j] && !(d[j * 4 + 3] > 100) && !wm[j]) b[j] = 0;
    // bb: the area's box in the page's own units (a new pen line far from it cannot change it)
    return { m: b, W, H, bb: [(x0 - r - 1) / INK_Q, (y0 - r - 1) / INK_Q, (x1 + r + 1) / INK_Q, (y1 + r + 1) / INK_Q] };
  }
  const inkSig = list => list.filter(s => !s.f && !s.hl).map(s => s.p.length).join(',');
  // a pen line's box (kept with it while its points stay the same; not saved)
  function penBox(s) {
    if (s._bb && s._bb.n === s.p.length) return s._bb;
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    s.p.forEach(q => { if (q[0] < x0) x0 = q[0]; if (q[0] > x1) x1 = q[0]; if (q[1] < y0) y0 = q[1]; if (q[1] > y1) y1 = q[1]; });
    Object.defineProperty(s, '_bb', { value: { n: s.p.length, x0, y0, x1, y1 }, writable: true, configurable: true, enumerable: false });
    return s._bb;
  }
  // what a fill's area depends on: the pen lines near it only (Tim, 14 Dec: pen lag). Before, any new line anywhere on
  // the page made every fill work its area out again, on every frame of the stroke.
  function inkSigNear(list, bb, lw) {
    const m = 2 * inkGap(lw) + 2;
    return list.filter(s => !s.f && !s.hl && s.p.length > 1).filter(s => { const b = penBox(s), e = s.w / 2 + m;
      return b.x1 + e >= bb[0] && b.x0 - e <= bb[2] && b.y1 + e >= bb[1] && b.y0 - e <= bb[3]; }).map(s => s.p.length + '@' + s.p[0]).join(',');
  }
  const fillSig = (list, v, lw) => (v ? inkSigNear(list, v.bb, lw) : 'all:' + inkSig(list)) + '|' + lw;
  function inkMaskOf(s, list, lw, lh, wall) {
    if (!s._m || s._m.lw !== lw || s._m.sig !== fillSig(list, s._m.v, lw)) {
      const v = inkFillMask(list, s.p[0][0], s.p[0][1], lw, lh, wall);
      Object.defineProperty(s, '_m', { value: { sig: fillSig(list, v, lw), v, lw }, writable: true, configurable: true, enumerable: false });   // not saved
    }
    return s._m.v;
  }
  // the fill's coloured picture is kept with it (not saved) until its area or colour changes: building it walks every
  // pixel, and the page is redrawn on every frame of a highlighter stroke (Tim, 14 Dec: pen lag with fills on the slide)
  function drawInkFill(c, s, list, lw, lh, wall) {
    const v = inkMaskOf(s, list, lw, lh, wall); if (!v) return;              // its line was rubbed out: the fill waits, unseen
    let cv = s._fc && s._fc.v === v && s._fc.c === s.c ? s._fc.cv : null;
    if (!cv) {
      cv = document.createElement('canvas'); cv.width = v.W; cv.height = v.H;
      const g = cv.getContext('2d'), im = g.createImageData(v.W, v.H), n = parseInt(s.c.slice(1), 16);
      for (let i = 0; i < v.m.length; i++) if (v.m[i]) { im.data[i * 4] = n >> 16 & 255; im.data[i * 4 + 1] = n >> 8 & 255; im.data[i * 4 + 2] = n & 255; im.data[i * 4 + 3] = 255; }
      g.putImageData(im, 0, 0);
      Object.defineProperty(s, '_fc', { value: { v, c: s.c, cv }, writable: true, configurable: true, enumerable: false });
    }
    c.save(); c.globalAlpha = Math.min(INK_A, s.a == null ? 1 : s.a); c.imageSmoothingEnabled = true; c.drawImage(cv, 0, 0, lw, lh); c.restore();
  }
  // the Both view (coach.js) shows the student sheet beside the slide: a point on its side belongs to the sheet
  const bothOn = () => document.documentElement.classList.contains('ly-both');
  function overSheet(x, y) { const e = bothOn() && document.elementFromPoint(x, y); return !!(e && e.closest('#sheet .spage')); }
  // a Magic color tap (magic.js): inside a closed pen shape on the slide, the You Do pop-up or a sheet / PDF view page,
  // fill it (or clear or recolour the fill already there). Returns true when the tap was inside one.
  function inkFillAt(clientX, clientY, col, a) {
    if (rgInk() || (inkOv && !inkOv.cv)) return false;
    let cv, get, set, draw, save;
    // another view's own ink that gives its canvas (board.js: the Board): fills there, inside its closed shapes
    if (inkOv) { const o = inkOv; cv = o.cv; get = () => o.get() || []; set = l => o.set(l); draw = () => o.redraw(); save = () => o.save(); }
    else if (mode === 'sheet' || overSheet(clientX, clientY)) {
      const i = sheetPages.findIndex(pg => { if (!pg || !pg.cv) return false; const r = pg.cv.getBoundingClientRect(); return r.width && clientX >= r.left && clientX <= r.right && clientY >= r.top && clientY <= r.bottom; });
      if (i < 0) return false;
      cv = sheetPages[i].cv; get = () => sheetInk[i] || []; set = l => { sheetInk[i] = l; }; draw = () => redrawSheetPage(i); save = () => store('sheet', sheetInk);
    } else {
      const k = inkKey(); cv = ink; get = () => strokes[k] || []; set = l => { strokes[k] = l; }; draw = redraw; save = () => store('ink', strokes);
    }
    const r = cv.getBoundingClientRect(); if (!r.width || clientX < r.left || clientX > r.right || clientY < r.top || clientY > r.bottom) return false;
    const x = (clientX - r.left) * cv._lw / r.width, y = (clientY - r.top) * cv._lh / r.height;
    const list = get().slice();
    const put = l => { set(l); draw(); save(); };
    const at = list.filter(s => s.f).reverse().find(s => { const v = inkMaskOf(s, list, cv._lw, cv._lh, cv._wall); if (!v) return false;
      const px = Math.round(x * INK_Q), py = Math.round(y * INK_Q); return !!v.m[py * v.W + px]; });
    if (!at && !inkFillMask(list, x, y, cv._lw, cv._lh, cv._wall)) return false;
    const before = list.slice();
    let after;
    if (at && at.c === col) after = list.filter(s => s !== at);                                   // same colour: clear it
    else if (at) after = list.map(s => s === at ? Object.assign({}, at, { c: col, a }) : s);   // recolour
    else after = list.concat([{ f: 1, c: col, a, p: [[Math.round(x * 10) / 10, Math.round(y * 10) / 10]] }]);
    put(after.slice());
    hpush(() => put(before.slice()), () => put(after.slice()));
    return true;
  }
  function redraw() { paint(ink, strokes[inkKey()]); }
  function sizeInk() { if (sizeCanvas(ink)) redraw(); }
  function drawStroke(c, s, from) {
    const P = s.p; if (!P.length) return;
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    c.strokeStyle = s.c; c.lineWidth = s.w; c.globalAlpha = Math.min(1, (s.hl ? 0.35 : 1) * (s.a == null ? 1 : s.a));
    c.beginPath();
    if (P.length < 3) { c.moveTo(P[0][0], P[0][1]); c.lineTo((P[1] || P[0])[0] + (P.length === 1 ? 0.1 : 0), (P[1] || P[0])[1]); }
    else {                                       // smooth: quadratic curves through the midpoints
      const i0 = Math.max(1, from || 1);
      const m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      const st = i0 === 1 ? P[0] : m(P[i0 - 1], P[i0]); c.moveTo(st[0], st[1]);
      for (let i = i0; i < P.length - 1; i++) { const q = m(P[i], P[i + 1]); c.quadraticCurveTo(P[i][0], P[i][1], q[0], q[1]); }
      c.lineTo(P[P.length - 1][0], P[P.length - 1][1]);
    }
    c.stroke(); c.restore();
  }
  function newStroke(p, k) {
    const hl = tool === 'hl', s = { c: hl ? hlC : color, w: (hl ? curHlW() : curPenW()) * k, hl, p: [p] };
    if (hl) { if (hlT !== HL_T) s.a = Math.round((1 - hlT / 100) / 0.35 * 1000) / 1000; return s; }     // a highlighter line is drawn at 35% (drawStroke) times this
    if (penT > 0) s.a = Math.round((1 - penT / 100) * 100) / 100;     // only a see-through stroke keeps an "a"
    return s;
  }
  const eraseR = () => SIZES.eraser[size] * penScale();
  const hit = (list, p, r) => list.filter(s => !s.p.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) < r));
  let penAt = -1e9;                            // last time a stylus touched any canvas (a finger soon after is a palm)
  /* ---------- Undo and Redo (Tim, 6 Dec): one history for the pen, the eraser, Clear and the Magic pen (magic.js pushes
     its marks here too). Each entry belongs to the surface it was made on (this slide, a You Do pop-up, the PDF view, the
     Steps view, the Regenerate pop-up): Undo and Redo act on the surface shown now. One eraser drag or one Clear is one
     entry (its pen ink and its Magic marks together), so one Undo brings it all back. ---------- */
  const H = { u: [], r: [] };
  let hGrp = null;                             // an eraser drag or a Clear: what is pushed meanwhile is one entry
  function hscope() {
    if (inkOv) return inkOv.scope || 'steps';
    if (rgInk()) return 'rg';
    if (mode === 'sheet') return 'sheet';
    return pop >= 0 ? 's' + cur + ':y' + pop : 's' + cur;
  }
  function hpush(undo, redo, live) {
    const sc = hscope(), x = { undo, redo, live }, last = H.u[H.u.length - 1];
    if (hGrp && last && last.grp === hGrp && last.sc === sc) last.list.push(x);
    else H.u.push({ sc, grp: hGrp, list: [x] });
    H.r = H.r.filter(e => e.sc !== sc);        // a new change here: what was undone here can no longer come back
    if (H.u.length > 400) H.u.shift();
  }
  function hstep(back) {
    const from = back ? H.u : H.r, to = back ? H.r : H.u, sc = hscope();
    for (let i = from.length - 1; i >= 0; i--) {
      const e = from[i]; if (e.sc !== sc) continue;
      from.splice(i, 1);
      if (!e.list.some(x => !x.live || x.live())) continue;     // its page or pop-up is gone: the one before it
      const l = back ? e.list.slice().reverse() : e.list;
      l.forEach(x => { if (!x.live || x.live()) { try { (back ? x.undo : x.redo)(); } catch (er) { } } });
      e.grp = null; to.push(e); return true;
    }
    return false;
  }
  const hasHist = back => (back ? H.u : H.r).some(e => e.sc === hscope());
  window.addEventListener('pointerdown', () => { if (tool === 'eraser') hGrp = {}; }, true);
  ['pointerup', 'pointercancel'].forEach(t => window.addEventListener(t, () => { if (hGrp) setTimeout(() => { hGrp = null; }, 0); }));
  // the ink of the surface shown now: { get, set, redraw, save }
  function inkSurf() {
    if (inkOv) { const o = inkOv; return { get: () => o.get() || [], set: l => o.set(l), redraw: () => o.redraw(), save: () => o.save() }; }
    const rg = rgInk(); if (rg) return { get: () => rg._ink, set: l => { rg._ink = l; }, redraw: () => rg._redraw(), save: () => { } };
    if (mode === 'sheet') { const p = lastSheetPage; return { get: () => sheetInk[p] || [], set: l => { sheetInk[p] = l; }, redraw: () => redrawSheetPage(p), save: () => store('sheet', sheetInk) }; }
    const k = inkKey(); return { get: () => strokes[k] || [], set: l => { strokes[k] = l; }, redraw, save: () => store('ink', strokes) };
  }
  function bindInk(cv, getList, setList, redrawFn, k, save) {
    let drawing = null, act = null, raf = 0, drawn = 0;
    const fingers = new Map();                // touch pointers down now (two on the sheet: scroll it)
    const pos = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * cv._lw / r.width, (e.clientY - r.top) * cv._lh / r.height]; };
    const isPalm = e => e.pointerType === 'touch' && (performance.now() - penAt < 1500 || (e.width > 60 && e.height > 60));
    /* Tim (14 Dec): pen lag. Each frame draws only what is new. A see-through stroke (the highlighter, a see-through
       pen) has to be drawn whole each frame so it stays even where it crosses itself: it used to redraw the WHOLE page
       (every stroke, every Magic fill) each frame. Now the page as it was when the stroke began is kept as a picture
       (base) and each frame is that picture plus the one stroke. An opaque pen's first dot no longer redraws the page. */
    let base = null;
    const frame = () => {
      raf = 0; if (!drawing || drawing.erase) return;
      const c = cv.getContext('2d');
      if (drawing.hl || drawing.a != null) {
        if (!base || base.width !== cv.width || base.height !== cv.height) { redrawFn(); drawn = drawing.p.length - 1; return; }
        c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, cv.width, cv.height); c.drawImage(base, 0, 0);
        c.setTransform(cv.width / cv._lw, 0, 0, cv.height / cv._lh, 0, 0); drawStroke(c, drawing); drawn = drawing.p.length - 1; return;
      }
      c.setTransform(cv.width / cv._lw, 0, 0, cv.height / cv._lh, 0, 0);
      if (drawing.p.length < 3) { drawStroke(c, drawing); drawn = drawing.p.length - 1; return; }
      const from = Math.max(1, drawn - 1); drawStroke(c, { c: drawing.c, w: drawing.w, hl: false, p: drawing.p.slice(from - 1) }, 1); drawn = drawing.p.length - 1;
    };
    // the page now, as a picture (before a see-through stroke is added to it)
    const snap = () => {
      try { if (!cv.width || !cv.height) return null; const b = document.createElement('canvas'); b.width = cv.width; b.height = cv.height; b.getContext('2d').drawImage(cv, 0, 0); return b; } catch (x) { return null; }
    };
    const cancel = () => { if (drawing && !drawing.erase) { setList(getList().filter(s => s !== drawing)); redrawFn(); } drawing = null; act = null; base = null; };
    cv.addEventListener('pointerdown', e => {
      if (tool === 'point' || spaceDown) return;           // Space held: the drag moves the page (aplus.js)
      e.preventDefault();
      if (e.pointerType === 'pen') penAt = performance.now();
      if (e.pointerType === 'touch') {
        fingers.set(e.pointerId, { x: e.clientX, y: e.clientY });
        if (fingers.size >= 2) {                // two fingers: no drawing; on the sheet they scroll it
          if (act && act.type === 'touch' && drawing && !drawing.erase && drawing.p.length < 12) cancel();
          return;
        }
        if (isPalm(e)) return;
      }
      if (act) {
        if (act.type === 'pen' || e.pointerType !== 'pen') return;   // one pointer at a time; a stylus takes over from a finger
        cancel();
      }
      try { cv.setPointerCapture(e.pointerId); } catch (x) { }
      act = { id: e.pointerId, type: e.pointerType, t: performance.now() };
      const p = pos(e);
      if (tool === 'eraser') { const before = getList().slice(); setList(hit(getList(), p, eraseR() * k)); redrawFn(); drawing = { erase: true, before }; return; }
      drawing = newStroke(p, k); drawn = 0; base = drawing.hl || drawing.a != null ? snap() : null;
      const l = getList(); l.push(drawing); setList(l); onDraw(cv); frame();
    });
    cv.addEventListener('pointermove', e => {
      if (e.pointerType === 'pen') penAt = performance.now();
      if (e.pointerType === 'touch' && fingers.has(e.pointerId)) {
        const f = fingers.get(e.pointerId), dx = e.clientX - f.x, dy = e.clientY - f.y; f.x = e.clientX; f.y = e.clientY;
        if (fingers.size >= 2) { const sc = cv.closest('#sheet, .ps-scroll'); if (sc) { sc.scrollTop -= dy / fingers.size; sc.scrollLeft -= dx / fingers.size; } return; }
      }
      if (!drawing || !act || e.pointerId !== act.id) return;
      e.preventDefault();
      const evs = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (evs.length ? evs : [e]).forEach(ev => {
        const p = pos(ev);
        if (drawing.erase) { const l = getList(), n = hit(l, p, eraseR() * k); if (n.length !== l.length) { setList(n); redrawFn(); } return; }
        const q = drawing.p[drawing.p.length - 1]; if (Math.abs(q[0] - p[0]) + Math.abs(q[1] - p[1]) >= 0.6) drawing.p.push([Math.round(p[0] * 10) / 10, Math.round(p[1] * 10) / 10]);
      });
      if (!drawing.erase && !raf) raf = requestAnimationFrame(frame);
    });
    const end = e => {
      if (e.pointerType === 'touch') fingers.delete(e.pointerId);
      if (e.pointerType === 'pen') penAt = performance.now();
      if (!act || e.pointerId !== act.id) return;
      if (raf) { cancelAnimationFrame(raf); raf = 0; }
      if (drawing && !drawing.erase) redrawFn();
      act = null; base = null; if (drawing) { const d = drawing; drawing = null; save(); remember(d); }
    };
    // Undo and Redo: a stroke drawn, or the strokes one eraser drag rubbed out
    function remember(d) {
      const put = l => { setList(l); redrawFn(); save(); };
      if (d.erase) { const after = getList().slice(); if (after.length !== d.before.length) hpush(() => put(d.before.slice()), () => put(after.slice())); return; }
      if (!getList().includes(d)) return;
      hpush(() => put(getList().filter(s => s !== d)), () => { const l = getList().filter(s => s !== d); l.push(d); put(l); });
    }
    cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', end);
    cv.addEventListener('lostpointercapture', e => { if (act && e.pointerId === act.id) end(e); });
    // no long-press menu, no browser gestures on the ink
    cv.addEventListener('contextmenu', e => { if (tool !== 'point') e.preventDefault(); });
    cv.addEventListener('touchstart', e => { if (tool !== 'point') e.preventDefault(); }, { passive: false });
    cv.addEventListener('touchmove', e => { if (tool !== 'point') e.preventDefault(); }, { passive: false });
  }
  bindInk(ink, () => strokes[inkKey()] || [], l => strokes[inkKey()] = l, redraw, 1, () => store('ink', strokes));
  inkReady = true;
  let lastSheetPage = 0;
  function onDraw(cv) { if (cv.dataset.page) lastSheetPage = +cv.dataset.page; }
  // no pinch zoom or double-tap zoom of the whole page while a pen tool is on (Safari gestures too)
  ['gesturestart', 'gesturechange'].forEach(ev => document.addEventListener(ev, e => { if (tool !== 'point') e.preventDefault(); }, { passive: false }));

  /* ---------- tools ---------- */
  function setTool(t) {
    tool = t;
    document.querySelectorAll('[data-tool]').forEach(b => b.classList.toggle('on', b.dataset.tool === t));
    ink.classList.toggle('active', t !== 'point');
    document.querySelectorAll('.spage canvas.sink').forEach(c => c.classList.toggle('active', t !== 'point'));
    document.body.classList.toggle('inking', t !== 'point');
    if (typeof syncPal === 'function') syncPal();
  }
  document.querySelectorAll('[data-tool]').forEach(b => b.onclick = () => setTool(b.dataset.tool));
  document.querySelectorAll('.sw').forEach(b => b.onclick = () => {
    color = b.dataset.col; document.querySelectorAll('.sw').forEach(x => x.classList.toggle('on', x === b)); setTool('pen');
  });
  function setSize(n) {
    size = Math.max(0, Math.min(2, n));
    try { localStorage.setItem('awsajPlayer:penSize', String(size)); localStorage.removeItem('awsajPlayer:penW'); } catch (e) { }
    hlW = null; try { localStorage.removeItem('awsajPlayer:hlW'); } catch (e) { }
    penW = null;                              // the Size slider starts again from the Settings size
    try { window.dispatchEvent(new Event('awsaj:pensize')); } catch (e) { }
    document.querySelectorAll('.sz').forEach(b => b.classList.toggle('on', +b.dataset.sz === size));
    if (tool === 'point') setTool('pen'); else if (typeof syncPal === 'function') syncPal();
  }
  document.querySelectorAll('.sz').forEach(b => b.onclick = () => setSize(+b.dataset.sz));
  document.querySelectorAll('.sz').forEach(b => b.classList.toggle('on', +b.dataset.sz === size));
  /* big pen palette for a touch board (every button 60 px): on a touch screen it is always there (folded to one ✏️ while
     the pointer is on); with a mouse it shows while a pen tool is on. ⇆ moves it to the other side (remembered). */
  var pal = document.createElement('div'); pal.id = 'penpal';
  const PCOL = PEN_COLORS.map(c => c[0]);
  pal.innerHTML = `<button data-p="point" title="Pointer: stop drawing (Esc)">${LU('pointer')}</button><button data-p="pen" title="Pen (P)">${LU('pen-line')}</button>
<button data-p="hl" title="Highlighter (H)">${LU('highlighter')}</button><button data-p="eraser" title="Eraser (E)">${LU('eraser')}</button>` +
    PCOL.map(c => `<button class="pc" data-c="${c}" title="Pen color" style="--c:${c}"><i></i></button>`).join('') +
    `<button data-p="size" title="Pen size: thin, medium, thick ([ and ])"><i class="psz"></i></button><button data-p="undo" title="Undo (Ctrl+Z)">${LU('undo-2')}</button>
<button data-p="redo" title="Redo (Ctrl+Y)">${LU('redo-2')}</button><button data-p="clear" title="Clear all the ink and Magic marks here (Undo brings them back)">${LU('trash-2')}</button><button data-p="flip" title="Move this palette to the other side">${LU('arrow-left-right')}</button>`;
  document.body.appendChild(pal);
  const touchy = () => { try { return matchMedia('(any-pointer: coarse)').matches || navigator.maxTouchPoints > 0; } catch (e) { return false; } };
  var palSide = (() => { try { return localStorage.getItem('awsajPlayer:palSide') === 'r' ? 'r' : 'l'; } catch (e) { return 'l'; } })();
  function syncPal() {
    if (!pal) return;
    const on = tool !== 'point';
    pal.classList.toggle('show', on || touchy()); pal.classList.toggle('folded', !on); pal.classList.toggle('right', palSide === 'r');
    pal.querySelectorAll('[data-p]').forEach(b => b.classList.toggle('on', b.dataset.p === tool));
    pal.querySelectorAll('.pc').forEach(b => b.classList.toggle('on', b.dataset.c === color && tool === 'pen'));
    const s = pal.querySelector('.psz'); if (s) { const d = [8, 14, 22][size]; s.style.width = s.style.height = d + 'px'; }
  }
  pal.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.c) { document.querySelector(`#bar .sw[data-col="${b.dataset.c}"]`).click(); return syncPal(); }
    const a = b.dataset.p;
    if (a === 'size') setSize((size + 1) % 3);
    else if (a === 'undo') $('undo').click();
    else if (a === 'redo') $('redo').click();
    else if (a === 'clear') $('clear').click();
    else if (a === 'flip') { palSide = palSide === 'r' ? 'l' : 'r'; try { localStorage.setItem('awsajPlayer:palSide', palSide); } catch (x) { } }
    else setTool(a);
    syncPal();
  });
  pal.addEventListener('pointerdown', e => e.stopPropagation());
  window.addEventListener('pointerdown', e => { if (e.pointerType === 'touch' && !pal.classList.contains('show')) syncPal(); }, true);
  syncPal();
  // another view's own ink (probsteps.js: the steps view keeps its ink per step): Undo and Clear act on it while it is set
  let inkOv = null;
  // the PDF view's Regenerate pop-up (regenbtns.js #rgpop) has its own ink: while it is open, Undo and Clear act on it
  // (Tim, 6 Dec: Clear left its strokes, and asked to clear the sheet page under it instead)
  const rgInk = () => { const o = document.getElementById('rgpop'); return o && !o.hidden && Array.isArray(o._ink) && typeof o._redraw === 'function' ? o : null; };
  // Undo: the last change here (a stroke, an eraser drag, a Clear, a Magic mark); with nothing in the history (ink from
  // before a reload) the last stroke here. Redo: what Undo took back.
  $('undo').onclick = () => {
    if (hstep(true)) return;
    const sf = inkSurf(), l = sf.get(), s = l[l.length - 1]; if (!s) return;
    const put = x => { sf.set(x); sf.redraw(); sf.save(); };
    put(l.slice(0, -1));
    H.r.push({ sc: hscope(), list: [{ undo: () => put(sf.get().filter(x => x !== s)), redo: () => put(sf.get().concat([s])) }] });
  };
  $('redo').onclick = () => { hstep(false); };
  // Clear (the clear basket): everything here goes at once, no question (Tim, 6 Dec); Undo brings it back
  $('clear').onclick = () => {
    hGrp = {}; setTimeout(() => { hGrp = null; }, 0);   // magic.js clears its marks in this same click: one entry
    if (!inkOv && !rgInk() && mode === 'sheet') lastSheetPage = visiblePage();
    const sf = inkSurf(), was = sf.get().slice();
    const k = cur, slide = !inkOv && !rgInk() && mode !== 'sheet' && pop < 0, wasP = slide ? (pieces[k] || []).slice() : [];
    const put = (l, pc) => { sf.set(l); if (slide) { pieces[k] = pc; renderPieces(); store('pieces', pieces); } sf.redraw(); sf.save(); };
    put([], []);
    if (slide && bothOn()) {                 // Both: the sheet page beside the slide is cleared too
      const i = visiblePage(), wasS = (sheetInk[i] || []).slice(), putS = l => { sheetInk[i] = l; redrawSheetPage(i); store('sheet', sheetInk); };
      if (wasS.length) { putS([]); hpush(() => putS(wasS.slice()), () => putS([])); }
    }
    if (was.length || wasP.length) hpush(() => put(was.slice(), wasP.slice()), () => put([], []));
  };
  $('prev').onclick = () => mode === 'sheet' ? scrollToPage(visiblePage() - 1) : pop >= 0 ? stepPop(-1) : stepSlide(-1);
  $('next').onclick = () => mode === 'sheet' ? scrollToPage(visiblePage() + 1) : pop >= 0 ? stepPop(1) : stepSlide(1);
  // a picture view closes on a tap outside it (on the slide area around it)
  window.addEventListener('pointerdown', e => {        // window, capture: before A+'s camera takes the tap
    if (pop < PIC_BASE || tool !== 'point') return;
    if (popEl.contains(e.target) || popHead.contains(e.target)) return;
    // the toolbar, the menus, the top bars and the Guide keep working (the pen, Next, ...) without closing it
    if (e.target.closest('#sbar, #sbMore, #bar, #apbar, #aphdr, #coachRow, #navbar, #apdeck, #guide, .ap-pop, #fbm, #coachPop, #coachPlan, .navpop, #apSet, #apLessonMenu')) return;
    closePop();
  }, true);
  // a click that ends a drag (moving the page) is not a tap: it opens nothing big
  let downAt = null;
  window.addEventListener('pointerdown', e => { downAt = [e.clientX, e.clientY]; }, true);
  const dragged = e => !!downAt && Math.hypot(e.clientX - downAt[0], e.clientY - downAt[1]) > 8;
  // a tap on a picture: the picture big (before the problem's own tap, which would show the whole problem big)
  stage.addEventListener('click', e => {
    if (tool !== 'point' || mode !== 'slides' || pop >= 0 || dragged(e) || /\bmg-(color|answer)\b/.test(document.body.className)) return;
    let pic = e.target.closest('img, svg'); while (pic && pic.parentElement && pic.parentElement.closest('svg')) pic = pic.parentElement.closest('svg');
    if (!pic || !slides[cur].contains(pic) || !isPic(pic)) return;
    const cell = pic.closest(PROB_SEL); if (cell) { const k = probs().indexOf(cell); if (k >= 0) setPick(k); }
    if (openPicture(pic)) e.stopPropagation();
  }, true);
  slides.forEach((sl, si) => sl.querySelectorAll(PROB_SEL).forEach((el, k) => el.addEventListener('click', e => {
    if (tool !== 'point' || si !== cur || /\bmg-(color|answer)\b/.test(document.body.className)) return;   // the magic pens use the tap
    if (dragged(e)) return;
    setPick(k); openPop(k);          // Tim, 5 Dec: a tap on any problem shows it big (You Do, warm-up, check, exit, answers)
  })));
  $('pkUp').onclick = () => stepProblem(-1); $('pkDn').onclick = () => stepProblem(1);
  $('pkBig').onclick = () => { if (pop >= 0) return closePop(); if (!openPop(pick >= 0 ? pick : 0)) toast('The big view is for a slide with several problems: tap a problem there.'); };
  /* Show answer (Tim, 5 Dec, night): the slide's answer line, or (magic.js) the answers of the problems on screen, on any
     slide, the You Do pop-up or a sheet (PDF view) page. Off only where no problem on screen has an answer. */
  function MANS() { return window.AwsajMagic && window.AwsajMagic.ans; }
  function ansHas() { const m = MANS(); try { if (m) return m.has(); } catch (e) { } return mode === 'slides' && !!slides[cur].querySelector('.answer'); }
  function ansShown() { const m = MANS(); try { if (m) return m.shown(); } catch (e) { } const a = slides[cur].querySelector('.answer'); return !!a && !a.hidden; }
  function syncAns() {
    const ab = $('ansBtn'); if (!ab) return;
    const has = ansHas(), on = has && ansShown();
    ab.style.display = has ? '' : 'none';
    const h = on ? LUW('eye-off', 'Hide') : LUW('eye', 'Answer'); if (ab.innerHTML !== h) ab.innerHTML = h;
  }
  function ansToggle() {
    try { if (window.AwsajWarmAns && window.AwsajWarmAns.toggle && window.AwsajWarmAns.toggle()) return; } catch (e) { }      // a Warm-up slide: in each box, as the button does
    const m = MANS();
    if (m) { try { m.toggle(); } catch (e) { console.warn('answer', e); } }
    else { const a = slides[cur].querySelector('.answer'); if (a) a.hidden = !a.hidden; }
    syncAns();
  }
  $('ansBtn').onclick = ansToggle;
  const notesEl = $('notes');
  $('notesBtn').onclick = () => notesEl.style.display = notesEl.style.display === 'block' ? 'none' : 'block';
  // full screen; inside an embed (Google Sites) the browser can refuse it, so the lesson then opens in its own tab
  const ownTab = () => { const w = window.open(location.href, '_blank', 'noopener'); if (!w) toast('Open the lesson in its own tab, then press F.'); };
  window.AwsajFullscreen = () => {
    // inside PD mode (pd-mode.html) the PD mode page goes full screen, so its bar stays (fullscreen-link.js pdHost)
    try { const t = window.top; if (t !== window && t.AwsajPD && typeof t.AwsajPD.fullscreen === 'function') return t.AwsajPD.fullscreen(); } catch (e) { }
    if (document.fullscreenElement) return document.exitFullscreen();
    const el = document.documentElement;
    if (!document.fullscreenEnabled || !el.requestFullscreen) return ownTab();
    el.requestFullscreen().catch(ownTab);
  };
  $('fs').onclick = () => window.AwsajFullscreen();
  $('prtBtn').onclick = () => { const N = window.AwsajNav; if (N && N.openPrint) N.openPrint(); else window.print(); };
  // the classic bar is full at 1366 px: the words "Full screen" and "Print" show when they fit, else the buttons are icon only
  const fitBar = () => {
    const bar = $('bar'); if (!bar) return;
    const ws = ['fs', 'prtBtn'].map(id => $(id) && $(id).querySelector('.luw')).filter(Boolean);
    ws.forEach(w => w.style.display = '');
    for (const w of ws) if (bar.scrollWidth > bar.clientWidth + 1) w.style.display = 'none';
  };
  addEventListener('resize', fitBar); setTimeout(fitBar, 0); setTimeout(fitBar, 1500);

  /* ---------- draggable pieces (per slide) ---------- */
  // in the student sheet view a piece opens in a tool window over the sheet (each click adds one more), so the sheet stays
  // where it was; it used to switch to the slides (Tim 27 Nov: "it does weird things to the lesson")
  const SHEET_PIECES = {}, PIECE_NAME = { rod: 'Ten rods', cube: 'Cubes', red: 'Counters', yellow: 'Counters', tenframe: 'Ten frame',
    flat: 'Hundred flats', p100: 'Place value counters', p10: 'Place value counters', p1: 'Place value counters', pvchart: 'Place value chart', gridp: 'Grid' };
  function addPiece(kind) {
    if (mode === 'sheet') {
      const grp = /^p(100|10|1)$/.test(kind) ? 'pvc' : kind === 'yellow' ? 'red' : kind, l = (SHEET_PIECES[grp] = SHEET_PIECES[grp] || []);
      if (!$('p-pc-m' + grp)) l.length = 0;
      l.push({ k: kind });
      return piecePanel('m' + grp, PIECE_NAME[kind] || 'Pieces', l);
    }
    const np = { k: kind, x: 700 + Math.random() * 200, y: 250 + Math.random() * 150 }; np.o = JSON.stringify(np);
    (pieces[cur] = pieces[cur] || []).push(np);
    store('pieces', pieces); renderPieces(); setTool('point');
  }
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[ch]);
  const PIECE_CLASS = { rod: 'rod', cube: 'cube', red: 'ctr r', yellow: 'ctr y', tenframe: 'tf', flat: 'flat',
    p100: 'pvc h', p10: 'pvc t', p1: 'pvc o', pvchart: 'pvchart', gridp: 'gridp' };
  const PIECE_TIPS = {
    tenframe: 'Tap a box to put a counter in it (tap again to change its color, then to take it out). Drag to move. Drag the corner to resize. Double-click to remove.',
    pvx: 'Tap a column to add a counter. Tap a counter to take it away. Drag to move. Drag the corner to resize. Double-click to remove.',
    gridp: 'Tap a square to shade it. Write on it with the pen. Drag to move. Drag the corner to resize. Double-click to remove.' };
  // place value: column heading -> power of ten and name (Th H T O for whole numbers, O t h for decimals)
  const PV = { M: [6, 'Millions'], HTh: [5, 'Hundred thousands'], TTh: [4, 'Ten thousands'], Th: [3, 'Thousands'], H: [2, 'Hundreds'],
    T: [1, 'Tens'], O: [0, 'Ones'], t: [-1, 'Tenths'], h: [-2, 'Hundredths'], th: [-3, 'Thousandths'] };
  const PVN = {}; Object.keys(PV).forEach(k => { PVN[PV[k][1].toLowerCase()] = PV[k]; });
  const E2C = { 6: 'M', 5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h', '-3': 'th' };
  const PVC = { 6: '#5b2a86', 5: '#a0438f', 4: '#1e8c80', 3: '#1f5fa8', 2: '#3f9b3a', 1: '#f2b705', 0: '#e04a3a', '-1': '#7b4fb0', '-2': '#1e8c80', '-3': '#8a5a2b' };
  const PVL = { 6: '#e2d5f0', 5: '#f0d8ec', 4: '#cfece8', 3: '#d6e4f7', 2: '#d6ecd0', 1: '#fdeebd', 0: '#f8cfca', '-1': '#e7dcf5', '-2': '#cfece8', '-3': '#eadbc8' };
  const pvPlace = h => { const p = PV[h] || PVN[String(h).toLowerCase()]; return p ? { e: p[0], name: p[1] } : null; };
  const pvValue = e => e >= 0 ? String(Math.pow(10, e)) : '0.' + '0'.repeat(-e - 1) + '1';
  const pvW = n => n <= 3 ? 260 : n === 4 ? 230 : n === 5 ? 200 : n === 6 ? 175 : 150;
  // build a piece's element (its look and content); the slide adds dragging, a panel adds nothing more
  function buildPiece(pc) {
    const d = document.createElement('div');
    let cls = PIECE_CLASS[pc.k] || '';
    if (pc.k === 'tenframe') {
      const f = pc.f || [];
      const cells = (o, m) => { let h = ''; for (let i = o; i < o + m; i++) h += `<div data-i="${i}">${f[i] ? `<i class="${f[i] === 2 ? 'y' : 'r'}"></i>` : ''}</div>`; return h; };
      if (f.length > 10) { cls = 'tf2'; d.innerHTML = `<div class="tf">${cells(0, 10)}</div><div class="tf">${cells(10, 10)}</div>`; }
      else d.innerHTML = cells(0, f.length === 5 ? 5 : 10);   // a five frame (PK) is one row of 5
    }
    if (pc.k === 'p100' || pc.k === 'p10' || pc.k === 'p1') d.textContent = pc.k.slice(1);
    if (pc.k === 'pvchart' && !pc.cols) d.innerHTML = '<div>Hundreds</div><div>Tens</div><div>Ones</div><i></i><i></i><i></i>';
    if (pc.k === 'pvchart' && pc.cols) {
      cls = 'pvx';
      const n = pc.cols.length, pl = pc.cols.map(pvPlace);
      d.style.gridTemplateColumns = `repeat(${n}, ${pvW(n)}px)`;
      let h = pc.cols.map((c, i) => { const p = pl[i];
        return `<div class="pvh" style="background:${p ? PVL[p.e] : '#eee'}"><b>${esc(c)}</b>${p ? `<small>${p.name}</small>` : ''}</div>`; }).join('');
      h += pc.cols.map((c, i) => {
        const p = pl[i], k = (pc.n && pc.n[i]) || 0; let s = '';
        if (p) { const t = pvValue(p.e); for (let j = 0; j < k; j++) s += `<i class="pvk${k > 12 ? ' sm' : ''} l${Math.min(5, t.length)}" style="background:${PVC[p.e]};color:${p.e === 1 ? '#111' : '#fff'}">${t}</i>`; }
        return `<div class="pvb${p && p.e === -1 ? ' dp' : ''}" data-i="${i}">${s}</div>`;
      }).join('');
      d.innerHTML = h;
    }
    if (pc.k === 'gridp') {
      const sq = pc.sq || 40, sh = new Set(pc.sh || []);
      d.style.gridTemplateColumns = `repeat(${pc.c}, ${sq}px)`; d.style.gridAutoRows = sq + 'px';
      let h = ''; for (let i = 0; i < pc.c * pc.r; i++) h += `<div class="gc${sh.has(i) ? ' on' : ''}" data-i="${i}"></div>`;
      d.innerHTML = h;
    }
    d.className = 'piece ' + cls;
    return d;
  }
  // a tap (no drag) on a piece: flip a counter, fill a ten-frame box, add or take a place-value counter, shade a grid square
  function tapPiece(pc, t) {
    if (pc.k === 'red' || pc.k === 'yellow') { pc.k = pc.k === 'red' ? 'yellow' : 'red'; return true; }
    if (!t || !t.closest) return false;
    if (pc.k === 'tenframe') {
      const c = t.closest('[data-i]'); if (!c) return false;
      const i = +c.dataset.i; if (!pc.f) pc.f = Array(10).fill(0);
      pc.f[i] = ((pc.f[i] || 0) + 1) % 3; return true;
    }
    if (pc.k === 'pvchart' && pc.cols) {
      const b = t.closest('.pvb'); if (!b) return false;
      const i = +b.dataset.i; pc.n = pc.n || pc.cols.map(() => 0);
      if (t.closest('.pvk')) { pc.n[i] = Math.max(0, (pc.n[i] || 0) - 1); return true; }
      if (pvPlace(pc.cols[i]) && (pc.n[i] || 0) < 20) { pc.n[i] = (pc.n[i] || 0) + 1; return true; }
      return false;
    }
    if (pc.k === 'gridp') {
      const c = t.closest('.gc'); if (!c) return false;
      const i = +c.dataset.i, sh = new Set(pc.sh || []);
      if (sh.has(i)) sh.delete(i); else sh.add(i);
      pc.sh = [...sh]; return true;
    }
    return false;
  }
  function renderPieces() {
    manip.innerHTML = '';
    const chipFor = new Set();                // 💬 ✕ chip: always on the first piece of each tool's set, on hover on the rest
    (pieces[cur] || []).forEach((pc, i) => {
      const d = buildPiece(pc);
      d.style.left = pc.x + 'px'; d.style.top = pc.y + 'px';
      d.style.transform = 'scale(' + (pc.s || 1) + ')';
      d.title = PIECE_TIPS[pc.k === 'pvchart' && pc.cols ? 'pvx' : pc.k] || 'Drag to move. Drag the corner to resize. Double-click to remove. Counters: click to flip color.';
      const rz = document.createElement('b'); rz.className = 'rz'; rz.title = 'Drag to make bigger or smaller'; d.appendChild(rz);
      try { const g = pc.src || PIECE_TOOL[pc.k] || pc.k; if (!chipFor.has(g)) { chipFor.add(g); d.classList.add('pcfirst'); } d.appendChild(pieceChip(pc)); } catch (e) { }
      let rs;
      rz.addEventListener('pointerdown', e => { e.stopPropagation(); rz.setPointerCapture(e.pointerId); const r = d.getBoundingClientRect(); rs = { x: e.clientX, w: r.width, s: pc.s || 1 }; });
      rz.addEventListener('pointermove', e => { if (!rs) return; e.stopPropagation();
        pc.s = Math.max(0.3, Math.min(5, rs.s * (rs.w + e.clientX - rs.x) / rs.w)); d.style.transform = 'scale(' + pc.s + ')'; });
      rz.addEventListener('pointerup', e => { e.stopPropagation(); rs = null; store('pieces', pieces); });
      let sx, sy, ox, oy, moved, downT;
      d.addEventListener('pointerdown', e => { downT = e.target; d.setPointerCapture(e.pointerId); sx = e.clientX; sy = e.clientY; ox = pc.x; oy = pc.y; moved = false; e.stopPropagation(); });
      d.addEventListener('pointermove', e => {
        if (sx === undefined) return;
        const dx = (e.clientX - sx) / scale, dy = (e.clientY - sy) / scale;
        if (Math.abs(dx) + Math.abs(dy) > 3) moved = true;
        pc.x = ox + dx; pc.y = oy + dy; d.style.left = pc.x + 'px'; d.style.top = pc.y + 'px';
      });
      d.addEventListener('pointerup', () => {
        sx = undefined; store('pieces', pieces);
        if (!moved && tapPiece(pc, downT)) { store('pieces', pieces); renderPieces(); }
      });
      d.addEventListener('dblclick', () => { pieces[cur].splice(i, 1); store('pieces', pieces); renderPieces(); });
      manip.appendChild(d);
    });
  }

  /* ---------- floating panels and the tool library ----------
     A tool window (.panel): drag its title bar (or its frame) to MOVE it; it never changes size while dragged.
     Resize only with the round ⇲ handle at its bottom-right corner (or A− / A+). The window is always kept on screen,
     so its ✕ and the other title-bar buttons can always be reached, at any screen size or zoom.
     💬 on the title bar sends feedback about this tool and the problem it was opened for (lesson, slide, problem, tool, values). */
  let pz = 0;
  let toolCtx = null;                         // the tool being opened (key and set-up values), for its window's 💬
  const LAST_TOOL = {};                       // tool key -> the last toolCtx it was opened with (for the 💬 on its pieces)
  const NAV_TOP = () => (window.AwsajNav && window.AwsajNav.top && !document.body.classList.contains('dock-zoom')) ? window.AwsajNav.top : 0;
  // the screen area a tool window may use: below the top bar, above the toolbar
  function panelArea() { if (window.AwsajAplus && window.AwsajAplus.area) return window.AwsajAplus.area(); return { l: 4, t: NAV_TOP() + 4, r: window.innerWidth - 4, b: window.innerHeight - 64 - 4 }; }
  // keep a window on screen: never wider or taller than the screen (its body scrolls instead), title bar always visible
  function keepIn(p) {
    if (!p || !p.isConnected || p.dataset.docked === '1') return;
    const A = panelArea(), body = p.querySelector('.pb2');
    p.style.maxWidth = (A.r - A.l) + 'px'; p.style.maxHeight = (A.b - A.t) + 'px';
    // (the body is CSS-zoomed, which scales its own max-height too: divide by the zoom so the limit is in screen pixels)
    if (body) { const hh = (p.querySelector('.ph') || {}).offsetHeight || 36, zz = parseFloat(body.style.zoom) || 1; body.style.maxHeight = (Math.max(60, A.b - A.t - hh - 4) / zz) + 'px'; }
    const r = p.getBoundingClientRect();
    let x = p.offsetLeft, y = p.offsetTop;
    if (r.right > A.r) x -= r.right - A.r; if (x < A.l) x = A.l;
    if (r.bottom > A.b) y -= r.bottom - A.b; if (y < A.t) y = A.t;
    p.style.left = Math.round(x) + 'px'; p.style.top = Math.round(y) + 'px';
  }
  window.addEventListener('resize', () => document.querySelectorAll('.panel').forEach(p => p._fit ? p._fit(true) : keepIn(p)));
  function panel(id, title, bodyFn, x, y) {
    let p = $(id);
    if (p) { p.remove(); return; }
    p = document.createElement('div'); p.className = 'panel'; p.id = id;
    p.style.left = ((x || 80) + 30 * (pz % 5)) + 'px'; p.style.top = ((y || 70) + 30 * (pz % 5)) + 'px'; p.style.zIndex = 45 + (++pz);
    p.innerHTML = `<div class="ph"><span class="pt">${title}</span><span class="pbtns"><button class="pfb" title="Feedback on this tool: tell us what is wrong or what you need" aria-label="Feedback on this tool">${LU('message-square')}<span class="pfbw">Feedback</span></button><button class="zm" title="Smaller">A−</button><button class="zp" title="Bigger">A+</button><button class="sm" title="Fold">${LU('chevron-down')}</button><button class="x" title="Close">${LU('x')}</button></span></div><div class="pb2"></div><b class="rz" title="Drag to make the tool bigger or smaller">${LU('move-diagonal-2')}</b>`;
    if (toolCtx) { p.dataset.tool = toolCtx.k; p._tool = toolCtx; }
    document.body.appendChild(p);
    const body = p.querySelector('.pb2');
    bodyFn(body);
    let z = PANEL_ZOOM[id] || 1;
    const setZ = v => { z = Math.max(0.3, Math.min(3, v)); body.style.zoom = z; PANEL_ZOOM[id] = z; if (p.isConnected) keepIn(p); };
    // the tool's content always fits the window's width (Tim 27 Nov: the number line 0 to 1,000 was cut off, with a
    // scroll bar inside the window): when the window is as wide as the screen allows, the content is scaled down to fit
    const fitW = () => {
      if (p.dataset.docked === '1' || body.style.display === 'none') return;
      for (let k = 0; k < 4; k++) { const sw = body.scrollWidth, cw = body.clientWidth; if (!cw || sw <= cw + 1) break; setZ(z * cw / sw * 0.995); }
    };
    // ...and on open (and when the screen changes size) its height too, so every control is in view without scrolling
    // inside the window (Tim 27 Nov: the decimal grid's tenths/hundredths switch was below the fold)
    const fitH = () => {
      if (p.dataset.docked === '1' || body.style.display === 'none') return;
      for (let k = 0; k < 4; k++) { const sh = body.scrollHeight, ch = body.clientHeight; if (!ch || sh <= ch + 1) break; setZ(z * ch / sh * 0.995); }
    };
    p._fit = all => { keepIn(p); fitW(); if (all) { keepIn(p); fitH(); } keepIn(p); };
    p._setZ = setZ; p._getZ = () => z;        // A+ fits a tool to its tab or its place on the stage
    setZ(z);
    // a docked tool (side by side) is scaled to fit the column: A+ / A- or the corner handle first let it float again at the
    // size it had in the column, then make it bigger or smaller (so a teacher can enlarge it for the back row)
    const undockHere = () => {
      if (p.dataset.docked !== '1' || !window.AwsajDock) return;
      window.AwsajDock.undock(p);
      const m = /scale\(([\d.]+)\)/.exec(p.style.transform || '');
      if (m) { const r = p.getBoundingClientRect(); p.style.transform = ''; p.style.transformOrigin = ''; setZ(z * parseFloat(m[1])); p.style.left = Math.round(r.left) + 'px'; p.style.top = Math.round(r.top) + 'px'; }
      const ph = p.querySelector('.ph'); if (ph) { ph.style.transform = ''; ph.style.width = ''; ph.style.marginBottom = ''; }
    };
    p.querySelector('.zm').onclick = () => { undockHere(); setZ(z / 1.2); p._fit(); };
    p.querySelector('.zp').onclick = () => { undockHere(); setZ(z * 1.2); p._fit(); };
    // resize: only the corner handle
    const prz = p.querySelector('.rz'); let pr;
    prz.addEventListener('pointerdown', e => { e.stopPropagation(); e.preventDefault(); undockHere(); prz.setPointerCapture(e.pointerId);
      const r = p.getBoundingClientRect(); pr = { dx: r.right - e.clientX, dy: r.bottom - e.clientY, z, ov: body.scrollHeight > body.clientHeight + 1 }; });
    // the corner follows the pointer from where the window is NOW: when the window reaches the screen edge it moves
    // left/up and keeps growing while the pointer is held at the edge, up to the whole screen area (Tim 27 Nov: the number
    // line "would not let me move/expand it more to the right"); never wider or taller than the screen, so ✕ stays reachable
    // held still at the screen's edge, the window keeps growing (a few times a second) until it fills the screen
    let edgeT = 0;
    const atEdge = e => { const A = panelArea(); return e.clientX >= A.r - 6 || e.clientY >= A.b - 6; };
    const edgeGrow = e => { clearInterval(edgeT); edgeT = 0; if (!pr || !atEdge(e)) return;
      let last = -1; edgeT = setInterval(() => { if (!pr) { clearInterval(edgeT); edgeT = 0; return; } const w = p.offsetWidth * 10000 + p.offsetHeight;
        grow(e); if (w === last) { clearInterval(edgeT); edgeT = 0; } last = w; }, 80); };
    prz.addEventListener('pointermove', e => { grow(e); edgeGrow(e); });
    function grow(e) {
      if (!pr) return;
      const r = p.getBoundingClientRect(), A = panelArea();
      // at the screen's edge it grows by a step, and keepIn moves it left / up to make room, up to the whole screen
      const wantW = e.clientX >= A.r - 6 ? Math.min(A.r - A.l, r.width + 40) : Math.min(A.r, e.clientX + pr.dx) - r.left;
      const wantH = e.clientY >= A.b - 6 ? Math.min(A.b - A.t, r.height + 40) : Math.min(A.b, e.clientY + pr.dy) - r.top;
      const k = Math.max(wantW / r.width, wantH / r.height);
      if (!(k > 0) || Math.abs(k - 1) < 0.004) return;
      setZ(z * k); p._fit();
      // growing stops once the window fills the screen's height (the tool would only scroll inside)
      if (k > 1 && !pr.ov && body.scrollHeight > body.clientHeight + 1) setZ(z * body.clientHeight / body.scrollHeight);
      p._fit();
    }
    const rzEnd = () => { clearInterval(edgeT); edgeT = 0; if (pr) { pr = null; p._fit(); } };
    prz.addEventListener('pointerup', rzEnd); prz.addEventListener('pointercancel', rzEnd);
    p.querySelector('.x').onclick = () => p.remove();
    p.querySelector('.sm').onclick = () => { body.style.display = body.style.display === 'none' ? '' : 'none'; keepIn(p); };
    p.querySelector('.pfb').onclick = e => { e.stopPropagation(); openFb({ type: 'tool', tool: p._tool || { k: p.dataset.tool || id.replace(/^p-/, '') }, title: p.querySelector('.pt').textContent }); };
    // move: drag the title bar, or the window's frame (its border and padding); the size never changes while moving
    let sx, sy, ox, oy, mv = null;
    const startMove = e => {
      if (e.button > 0 || (e.target.closest && e.target.closest('button, input, select, textarea, a, .rz'))) return;
      const onBar = e.target.closest && e.target.closest('.ph');
      if (!onBar && e.target !== p && e.target !== body) return;      // inside the tool: the tool's own clicks and drags
      if (p.dataset.docked === '1' && window.AwsajDock) undockHere();
      e.preventDefault(); p.setPointerCapture(e.pointerId); mv = e.pointerId;
      sx = e.clientX; sy = e.clientY; ox = p.offsetLeft; oy = p.offsetTop; p.style.zIndex = 45 + (++pz); p.classList.add('moving');
    };
    p.addEventListener('pointerdown', startMove);
    p.addEventListener('pointermove', e => {
      if (mv !== e.pointerId) return;
      const A = panelArea(), w = p.offsetWidth, hb = (p.querySelector('.ph') || p).offsetHeight;
      p.style.left = Math.max(A.l - w + 120, Math.min(A.r - 120, ox + e.clientX - sx)) + 'px';
      p.style.top = Math.max(A.t, Math.min(A.b - hb, oy + e.clientY - sy)) + 'px';
    });
    const endMove = e => { if (mv !== e.pointerId) return; mv = null; p.classList.remove('moving'); keepIn(p); };
    p.addEventListener('pointerup', endMove); p.addEventListener('pointercancel', endMove);
    if (window.ResizeObserver) new ResizeObserver(() => { if (mv == null && !pr) keepIn(p); }).observe(p);
    p._fit(true);
    // pictures and fonts inside the tool can change its size after it opens: fit again once they are in
    setTimeout(() => p.isConnected && p._fit(true), 60);
  }
  const PANEL_ZOOM = {};
  /* ---------- tools opened already set up with a problem's numbers ----------
     The guide's tool buttons call TOOLS[k][1](cfg) with the problem's setup (cfg.k is the tool key). From the Tools menu a
     tool gets no cfg (or a click event) and opens as before, with its own controls. */
  const cfgOf = c => (c && typeof c === 'object' && typeof c.k === 'string') ? c : null;
  function parseNum(v) {                      // 12, "12", "1,200", "3/4", "1 1/4", "−2"
    if (typeof v === 'number') return v;
    if (typeof v !== 'string') return NaN;
    const s = v.trim().replace(/[−–]/g, '-').replace(/,/g, '');
    let m = s.match(/^(-?)(\d+)\s+(\d+)\/(\d+)$/);
    if (m) return (m[1] ? -1 : 1) * (+m[2] + m[3] / m[4]);
    m = s.match(/^(-?\d*\.?\d+)\/(\d*\.?\d+)$/);
    if (m) return m[1] / m[2];
    return s === '' ? NaN : +s;
  }
  const num = (v, d) => { const x = parseNum(v); return Number.isFinite(x) ? x : d; };
  const int = (v, d) => { const x = parseNum(v); return Number.isFinite(x) ? Math.round(x) : d; };
  const nums = l => (Array.isArray(l) ? l : l == null ? [] : [l]).map(parseNum).filter(x => Number.isFinite(x));
  const clamp = (x, lo, hi) => Math.max(lo, Math.min(hi, x));
  const mod = (x, m) => ((x % m) + m) % m;
  const nice = x => { const p = Math.pow(10, Math.floor(Math.log10(x))), r = x / p; return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 5 ? 5 : 10) * p; };
  const dpl = x => { const s = String(+x); if (/e-/.test(s)) return 6; const i = s.indexOf('.'); return i < 0 ? 0 : s.length - i - 1; };
  // a set-up tool replaces its open panel (keeping where the teacher put it), so the teacher can step through problems
  function openPanel(id, title, bodyFn, x, y, cfg) {
    const old = $(id);
    if (old && cfg) {
      const l = old.style.left, t = old.style.top; old.remove();
      panel(id, title, bodyFn, x, y);
      const p = $(id); if (p) { p.style.left = l; p.style.top = t; }
      return;
    }
    panel(id, title, bodyFn, x, y);
  }
  const placeAt = (w, h) => ({ x: Math.max(20, 1600 - w - 60), y: Math.max(110, 900 - h - 50) });
  // set-up pieces: on the slides they sit under the pen (and replace this tool's last set-up pieces on the slide);
  // in the student sheet view they open in a panel, so the sheet stays in view
  function showPieces(k, list, title, per) {
    list.forEach(pc => { pc.src = k; pc.o = JSON.stringify(pc); });          // pc.o: how it first appeared (Start again)
    if (mode === 'sheet') return piecePanel(k, title, list, per);
    const rest = (pieces[cur] || []).filter(pc => pc.src !== k);
    pieces[cur] = k === 'pvchart' ? list.concat(rest) : rest.concat(list);
    store('pieces', pieces); renderPieces(); setTool('point');
  }
  function piecePanel(k, title, list, per) {
    const id = 'p-pc-' + k;
    if (!PANEL_ZOOM[id]) PANEL_ZOOM[id] = clamp(scale || 1, 0.5, 1);
    openPanel(id, title, b => {
      const box = document.createElement('div'); box.className = 'pcpanel' + (per ? ' ctrs' : '');
      if (per) box.style.gridTemplateColumns = `repeat(${per}, 56px)`;
      const draw = () => { box.innerHTML = ''; list.forEach((pc, i) => { const d = buildPiece(pc); d.dataset.pi = i; box.appendChild(d); }); };
      box.addEventListener('click', e => { const d = e.target.closest && e.target.closest('[data-pi]'); if (d && tapPiece(list[+d.dataset.pi], e.target)) draw(); });
      draw(); b.appendChild(box);
    }, 160, 90, true);
  }
  function pvDigits(d) {
    if (d == null || d === '?') return null;
    const m = String(d).replace(/[,\s]/g, '').replace(/^[−-]/, '').match(/^(\d*)(?:\.(\d*))?$/);
    return m && (m[1] || m[2]) ? { ip: m[1] || '0', fp: m[2] || '' } : null;
  }
  function pvCols(c) {
    if (Array.isArray(c.cols) && c.cols.length) return c.cols.slice(0, 10).map(String);
    const g = pvDigits(c.digits), hi = clamp(g ? g.ip.replace(/^0+/, '').length - 1 : 2, 2, 6), lo = g ? -Math.min(3, g.fp.length) : 0;
    const out = []; for (let e = hi; e >= lo; e--) out.push(E2C[e]); return out;
  }
  function pvCounts(cols, d) {
    const g = pvDigits(d);
    return cols.map(h => { const p = pvPlace(h); if (!g || !p) return 0; return p.e >= 0 ? +(g.ip[g.ip.length - 1 - p.e] || 0) : +(g.fp[-p.e - 1] || 0); });
  }

  /* number line: cfg from, to, step, labels ("all" | "ends" | "none" | [values]), marks ([values] or {at, show:"?", label, answer}),
     jumps ([[from, to, "label", answer?]], shown one at a time), open (no ticks), den (fraction ticks), decimals (places) */
  function numberLine(raw) {
    const c = cfgOf(raw), W = 1000;
    let C = c || {};
    // mark: one mark (another name for marks); step "1/4" (a unit fraction) draws fraction ticks, as den 4 does
    if (C.marks == null && C.mark != null) C = Object.assign({}, C, { marks: [C.mark] });
    const sf = typeof C.step === 'string' && C.step.trim().match(/^1\s*\/\s*(\d+)$/);
    if (sf && C.den == null) C = Object.assign({}, C, { den: +sf[1] });
    const D0 = int(C.den, 0), frac = D0 >= 2, open = !!C.open;
    const jumps = (Array.isArray(C.jumps) ? C.jumps : []).filter(j => Array.isArray(j))
      .map(j => ({ a: parseNum(j[0]), b: parseNum(j[1]), t: j[2] == null ? '' : String(j[2]), ans: j[3] }))
      .filter(j => Number.isFinite(j.a) && Number.isFinite(j.b));
    const marks = (Array.isArray(C.marks) ? C.marks : C.marks == null ? [] : [C.marks])
      .map(m => m && typeof m === 'object' ? { v: parseNum(m.at), q: m.show === '?', t: m.label, ans: m.answer } : { v: parseNum(m) })
      .filter(m => Number.isFinite(m.v));
    // answers [..] go to the "?" marks in order; answer goes to the only "?" mark
    const qm = marks.filter(m => m.q);
    qm.forEach((m, i) => { if (m.ans == null && Array.isArray(C.answers) && C.answers[i] != null) m.ans = C.answers[i]; });
    if (qm.length === 1 && qm[0].ans == null && C.answer != null && !jumps.some(j => j.t === '?')) qm[0].ans = C.answer;
    const setVals = Array.isArray(C.labels) ? nums(C.labels) : null;
    const vs = jumps.reduce((l, j) => l.concat([j.a, j.b]), []).concat(marks.map(m => m.v), setVals || []);
    let a0 = c ? num(C.from, NaN) : 0, z0 = c ? num(C.to, NaN) : 50;
    if (!Number.isFinite(a0)) a0 = vs.length ? Math.min(...vs) : 0;
    if (!Number.isFinite(z0)) z0 = vs.length ? Math.max(...vs) : a0 + 10;
    if (z0 === a0) z0 = a0 + 10;
    const s0 = c ? num(C.step, 1) : 5;
    const fixed = C.decimals != null && Number.isFinite(parseNum(C.decimals)) ? clamp(int(C.decimals, 0), 0, 6) : null;
    const modes = setVals ? ['set', 'all', 'ends', 'none'] : ['all', 'ends', 'none'];
    let lmode = setVals ? 'set' : ['all', 'ends', 'none'].includes(C.labels) ? C.labels : 'all';
    let shown = 0; const rev = new Set(), flip = new Set();
    openPanel('p-nl', 'Number line', b => {
      const anyQ = marks.some(m => m.q) || jumps.some(j => j.t === '?');
      b.innerHTML = '<div class="nlctl">From <input type="number" step="any" class="a"> to <input type="number" step="any" class="z"> ' +
        (frac ? '<span>each whole in <input type="number" min="2" max="60" class="d"> parts</span>'
              : `<span${open ? ' hidden' : ''}>step <input type="number" step="any" class="s"></span>`) +
        ' <button class="go">Draw</button> <button class="lb"></button>' +
        (jumps.length ? ' <button class="nj"></button> <button class="aj" title="Show every jump at once">Show all</button> <button class="hj" title="Hide the jumps and start again">Hide all</button>' : '') +
        '</div><div class="svg nlsvg"></div><div class="nlhint">Tap a number to show or hide it.' + (anyQ ? ' Tap ? to see the answer.' : '') +
        (jumps.length ? ' The jumps are hidden: tap Next jump (or above the line) to show them one by one, or Show all.' : '') + '</div>';
      const q = s => b.querySelector(s), inA = q('.a'), inZ = q('.z'), inS = q('.s'), inD = q('.d'), box = q('.svg');
      inA.value = a0; inZ.value = z0; if (inS) inS.value = s0; if (inD) inD.value = D0;
      const render = () => {
        let a = parseNum(inA.value), z = parseNum(inZ.value);
        if (!Number.isFinite(a)) a = 0; if (!Number.isFinite(z)) z = a + 10;
        if (z < a) { const t = a; a = z; z = t; } if (z === a) z = a + 1;
        let D = 0, s;
        if (frac) { D = clamp(int(inD.value, D0), 2, 60); s = 1 / D; }
        else { s = parseNum(inS ? inS.value : 1); if (!(s > 0)) s = 1; if ((z - a) / s > 400) { s = nice((z - a) / 100); if (inS) inS.value = s; } }
        const n = clamp(Math.round((z - a) / s), 1, 400);
        const N0 = frac ? Math.round(a * D) : 0, aligned = !frac && Math.abs(a / s - Math.round(a / s)) < 1e-6;
        const gIdx = i => frac ? N0 + i : aligned ? Math.round(a / s) + i : i;
        const val = i => frac ? (N0 + i) / D : a + i * s;
        const places = fixed != null ? fixed : Math.min(6, Math.max(dpl(s), dpl(a)));
        const fmt = v => { if (Math.abs(v) < 1e-9) v = 0; return v.toLocaleString('en-US', { minimumFractionDigits: fixed != null ? places : 0, maximumFractionDigits: places }).replace('-', '−'); };
        const fs = open ? 30 : n <= 10 ? 34 : n <= 16 ? 30 : n <= 24 ? 26 : n <= 40 ? 22 : 20;
        const f2 = Math.round(fs * 0.78), LH = frac ? 2 * f2 + 14 : fs + 10;
        const fracTxt = v => { const N = Math.round(Math.abs(v) * D), w = Math.floor(N / D), r = N % D; return w ? (r ? `${w} ${r}/${D}` : String(w)) : `${r}/${D}`; };
        // a label: its width (to thin crowded labels) and its drawing; fractions are stacked, wholes are bigger
        const lab = v => {
          if (!frac) { const t = fmt(v); return { w: t.length * fs * 0.58, svg: (x, y, col = '#111') => `<text x="${x}" y="${y + fs * 0.9}" font-size="${fs}" text-anchor="middle" fill="${col}">${t}</text>` }; }
          const N = Math.round(v * D), sg = N < 0 ? '−' : '', A = Math.abs(N), w = Math.floor(A / D), r = A % D;
          if (!r) { const t = sg + w, F = Math.round(fs * 1.15); return { w: t.length * F * 0.6, svg: (x, y, col = '#111') => `<text x="${x}" y="${y + LH / 2 + F * 0.35}" font-size="${F}" font-weight="700" text-anchor="middle" fill="${col}">${t}</text>` }; }
          const wt = w ? sg + w : sg, ww = wt ? wt.length * fs * 0.6 + 5 : 0, fw = Math.max(String(r).length, String(D).length) * f2 * 0.62 + 10;
          return { w: ww + fw, svg: (x, y, col = '#111') => { const x0 = x - (ww + fw) / 2, fx = x0 + ww + fw / 2;
            return (wt ? `<text x="${x0}" y="${y + LH / 2 + fs * 0.35}" font-size="${fs}" font-weight="700" fill="${col}">${wt}</text>` : '') +
              `<text x="${fx}" y="${y + f2 * 0.95}" font-size="${f2}" text-anchor="middle" fill="${col}">${r}</text>` +
              `<line x1="${fx - fw / 2 + 3}" y1="${y + f2 + 4}" x2="${fx + fw / 2 - 3}" y2="${y + f2 + 4}" stroke="${col}" stroke-width="2.5"/>` +
              `<text x="${fx}" y="${y + 2 * f2 + 7}" font-size="${f2}" text-anchor="middle" fill="${col}">${D}</text>`; } };
        };
        const key = v => String(Math.round(v * 1e6));
        const inR = v => v >= a - 1e-9 && v <= z + 1e-9;
        // the points: every tick, or (open number line) only the jumps' ends, the marks and the labels asked for
        let pts;
        if (open) {
          const m = new Map(), add = v => { if (inR(v)) m.set(key(v), v); };
          jumps.forEach(j => { add(j.a); add(j.b); }); marks.forEach(k => add(k.v)); (setVals || []).forEach(add);
          if (lmode === 'ends') { add(a); add(z); }
          pts = [...m.values()].sort((p, r) => p - r).map((v, i) => ({ i, v }));
        } else { pts = []; for (let i = 0; i <= n; i++) pts.push({ i, v: val(i) }); }
        pts.forEach(p => { p.L = lab(p.v); p.key = key(p.v); });
        const lw = Math.max(20, ...pts.map(p => p.L.w));
        const PX = clamp(lw / 2 + 14, 40, 100), X = v => PX + (v - a) / (z - a) * (W - 2 * PX), u = (W - 2 * PX) / n;
        pts.forEach(p => { p.x = X(p.v); });
        // crowded ticks: label every k-th tick, on round numbers (or on wholes for fractions), and the ends when there is room
        let thin = () => true;
        if (!open) {
          const cand = frac ? [...Array(D).keys()].map(x => x + 1).filter(x => D % x === 0).concat([2, 5, 10, 20, 50].map(x => x * D))
                            : [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
          const k = cand.find(x => x * u >= lw + 12) || cand[cand.length - 1];
          const on = p => mod(gIdx(p.i), k) === 0, gap = Math.ceil((lw + 12) / u);
          let firstOn = -1, lastOn = -1; pts.forEach(p => { if (on(p)) { if (firstOn < 0) firstOn = p.i; lastOn = p.i; } });
          thin = p => on(p) || (p.i === 0 && (firstOn < 0 || firstOn >= gap)) || (p.i === n && (lastOn < 0 || n - lastOn >= gap));
        }
        const qAt = new Set(marks.filter(m => m.q).map(m => key(m.v)));
        const markKeys = new Set(marks.filter(m => !m.q).map(m => key(m.v)));
        const firstA = jumps.length ? key(jumps[0].a) : null, ends = new Set();
        jumps.slice(0, shown).forEach(j => { ends.add(key(j.a)); ends.add(key(j.b)); });
        const base = p => lmode === 'none' ? false
          : lmode === 'ends' ? (Math.abs(p.v - a) < 1e-9 || Math.abs(p.v - z) < 1e-9)
          : lmode === 'set' ? setVals.some(x => Math.abs(x - p.v) < 1e-6)
          : open ? (!jumps.length || p.key === firstA || ends.has(p.key) || markKeys.has(p.key)) : thin(p);
        const vis = p => !qAt.has(p.key) && (base(p) !== flip.has(p.key));
        // layout: jumps above the line, labels below
        const arcs = jumps.map((j, idx) => ({ j, idx, xa: X(j.a), xb: X(j.b) })).filter(r => inR(r.j.a) && inR(r.j.b));
        arcs.forEach(r => { r.h = clamp(Math.abs(r.xb - r.xa) * 0.5, 36, 130); });
        const jfs = 30, top = arcs.length ? Math.max(...arcs.map(r => r.h)) + jfs + 26 : marks.some(m => m.t != null && m.t !== '') ? 44 : 14;
        const lineY = top + 24, y0 = lineY + 30, H = y0 + LH + 22;
        const qBox = (k, cx, y, w, h, L, ans) => {
          const r = rev.has(k);
          let s = `<g data-q="${k}" style="cursor:pointer"><rect x="${cx - w / 2}" y="${y}" width="${w}" height="${h}" rx="8" fill="${r ? '#e6f4ea' : '#fff7d6'}" stroke="${r ? '#1E7B34' : '#C0392B'}" stroke-width="3"${r ? '' : ' stroke-dasharray="8 5"'}/>`;
          if (!r) s += `<text x="${cx}" y="${y + h / 2 + 12}" font-size="34" font-weight="700" text-anchor="middle" fill="#C0392B">?</text>`;
          else if (ans != null && /^[+−-]?\s*(\d+\s+)?\d+\/\d+$/.test(String(ans).trim())) {
            // a fraction answer is drawn stacked (sign and whole number, then numerator over denominator)
            const m = String(ans).trim().match(/^([+−-]?)\s*(?:(\d+)\s+)?(\d+)\/(\d+)$/), pre = m[1] + (m[2] || ''), F = Math.min(20, (h - 8) / 2.3);
            const fw = Math.max(m[3].length, m[4].length) * F * 0.62 + 8, pw = pre ? pre.length * 17 + 4 : 0, x0 = cx - (pw + fw) / 2, fx = x0 + pw + fw / 2, cy = y + h / 2;
            if (pre) s += `<text x="${x0}" y="${cy + 10}" font-size="28" font-weight="700" fill="#1E7B34">${esc(pre)}</text>`;
            s += `<text x="${fx}" y="${cy - 4}" font-size="${F}" font-weight="700" text-anchor="middle" fill="#1E7B34">${m[3]}</text><line x1="${fx - fw / 2 + 2}" y1="${cy}" x2="${fx + fw / 2 - 2}" y2="${cy}" stroke="#1E7B34" stroke-width="2.5"/>` +
              `<text x="${fx}" y="${cy + F + 1}" font-size="${F}" font-weight="700" text-anchor="middle" fill="#1E7B34">${m[4]}</text>`;
          }
          else if (ans != null) s += `<text x="${cx}" y="${y + h / 2 + 11}" font-size="30" font-weight="700" text-anchor="middle" fill="#1E7B34">${esc(ans)}</text>`;
          else s += L.svg(cx, y + 4, '#1E7B34');
          return s + '</g>';
        };
        let g = `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="Andika, sans-serif">`;
        if (jumps.length) g += `<rect data-nj="1" x="0" y="0" width="${W}" height="${lineY - 24}" fill="none" pointer-events="all"/>`;
        g += `<line x1="${X(a) - 14}" y1="${lineY}" x2="${X(z) + 14}" y2="${lineY}" stroke="#222" stroke-width="4" stroke-linecap="round"/>`;
        const hw = open ? 40 : Math.max(24, u);
        pts.forEach(p => {
          const gi = gIdx(p.i);
          const t = open ? 14 : frac ? (mod(gi, D) === 0 ? 22 : D % 2 === 0 && mod(gi, D / 2) === 0 ? 16 : 12)
            : n <= 10 ? 16 : mod(gi, 10) === 0 ? 22 : mod(gi, 5) === 0 ? 16 : 12;
          g += `<line x1="${p.x}" y1="${lineY - t}" x2="${p.x}" y2="${lineY + t}" stroke="#222" stroke-width="${t >= 22 ? 4 : 3}"/>`;
          g += `<rect data-t="${p.key}" x="${p.x - hw / 2}" y="${lineY - 24}" width="${hw}" height="${H - lineY + 24}" fill="none" pointer-events="all"/>`;
          if (vis(p)) g += `<g pointer-events="none">${p.L.svg(p.x, y0)}</g>`;
        });
        marks.forEach((m, mi) => {
          if (!inR(m.v)) return; const x = X(m.v);
          g += `<circle cx="${x}" cy="${lineY}" r="10" fill="#C0392B" pointer-events="none"/>`;
          if (m.t != null && m.t !== '') g += `<text x="${x}" y="${lineY - 20}" font-size="26" font-weight="700" text-anchor="middle" fill="#C0392B" pointer-events="none">${esc(m.t)}</text>`;
          if (m.q) { const L = lab(m.v); g += qBox('m' + mi, x, y0 - 6, Math.max(64, (m.ans != null ? String(m.ans).length * 18 : L.w) + 24), LH + 10, L, m.ans); }
        });
        arcs.forEach(r => {
          if (r.idx >= shown) return;
          const y1 = lineY - 4, xm = (r.xa + r.xb) / 2, cy = y1 - 2 * r.h;
          g += `<path d="M${r.xa} ${y1} Q${xm} ${cy} ${r.xb} ${y1}" fill="none" stroke="#1F5FA8" stroke-width="4" pointer-events="none"/>`;
          let dx = r.xb - xm, dy = y1 - cy; const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
          const bx = r.xb - dx * 16, by = y1 - dy * 16;
          g += `<polygon points="${r.xb},${y1} ${bx - dy * 8},${by + dx * 8} ${bx + dy * 8},${by - dx * 8}" fill="#1F5FA8" pointer-events="none"/>`;
          const d = r.j.b - r.j.a, diff = (d >= 0 ? '+' : '−') + (frac ? fracTxt(d) : fmt(Math.abs(d)));
          if (r.j.t === '?') { const ans = r.j.ans != null ? String(r.j.ans) : diff; g += qBox('j' + r.idx, xm, y1 - r.h - jfs - 22, Math.max(70, ans.length * 18 + 24), jfs + 16, null, ans); }
          else if (r.j.t) g += `<text x="${xm}" y="${y1 - r.h - 10}" font-size="${jfs}" font-weight="700" text-anchor="middle" fill="#1F5FA8" pointer-events="none">${esc(r.j.t)}</text>`;
        });
        box.innerHTML = g + '</svg>';
        const nj = q('.nj'); if (nj) { nj.textContent = `Next jump ▶ (${shown}/${jumps.length})`; nj.disabled = shown >= jumps.length; q('.aj').disabled = shown >= jumps.length; q('.hj').disabled = !shown; }
        q('.lb').textContent = 'Labels: ' + ({ set: 'some', all: 'all', ends: 'ends', none: 'none' })[lmode];
      };
      q('.go').onclick = render;
      [inA, inZ, inS, inD].forEach(x => x && x.addEventListener('keydown', e => { if (e.key === 'Enter') render(); }));
      q('.lb').onclick = () => { lmode = modes[(modes.indexOf(lmode) + 1) % modes.length]; flip.clear(); render(); };
      if (jumps.length) {
        q('.nj').onclick = () => { if (shown < jumps.length) shown++; render(); };
        q('.aj').onclick = () => { shown = jumps.length; render(); };
        q('.hj').onclick = () => { shown = 0; [...rev].forEach(k => { if (k[0] === 'j') rev.delete(k); }); render(); };
      }
      box.addEventListener('click', e => {
        const t = e.target; if (!t || !t.closest) return;
        const qb = t.closest('[data-q]'), tk = t.closest('[data-t]');
        if (qb) { const k = qb.getAttribute('data-q'); if (rev.has(k)) rev.delete(k); else rev.add(k); }
        else if (tk) { const k = tk.getAttribute('data-t'); if (flip.has(k)) flip.delete(k); else flip.add(k); }
        else if (t.closest('[data-nj]') && shown < jumps.length) shown++;
        else return;
        render();
      });
      render();
    }, 120, 120, c);
  }
  // the old multiplication chart (⚙ "New tools (beta)" off)
  function multChart(cfg) {
    const c = cfgOf(cfg), N = c ? clamp(int(c.upTo, 12), 1, 20) : 12;
    openPanel('p-mult', 'Multiplication chart: click a top number to go DOWN its column', b => {
      let t = '<table class="mc"><tr><td class="h">×</td>';
      for (let k = 1; k <= N; k++) t += `<td class="h" data-c="${k}">${k}</td>`;
      t += '</tr>';
      for (let r = 1; r <= N; r++) { t += `<tr><td class="h" data-r="${r}">${r}</td>`; for (let k = 1; k <= N; k++) t += `<td data-rr="${r}" data-cc="${k}">${r * k}</td>`; t += '</tr>'; }
      b.innerHTML = t + '</table>';
      const cells = [...b.querySelectorAll('td[data-rr]')], heads = [...b.querySelectorAll('td.h')];
      const clear = () => { cells.forEach(x => x.className = ''); heads.forEach(h => h.classList.remove('hh')); };
      const head = (a, v) => { const h = b.querySelector(`td[data-${a}="${v}"]`); if (h) h.classList.add('hh'); };
      const colAt = k => { cells.forEach(x => { if (+x.dataset.cc === k) x.className = 'col'; }); head('c', k); };
      const rowAt = r => { cells.forEach(x => { if (+x.dataset.rr === r) x.className = 'row'; }); head('r', r); };
      const hitAt = (r, k) => {
        cells.forEach(y => { if (+y.dataset.cc === k && +y.dataset.rr <= r) y.className = 'col'; if (+y.dataset.rr === r && +y.dataset.cc <= k) y.className = 'row'; });
        const x = cells.find(y => +y.dataset.rr === r && +y.dataset.cc === k); if (x) x.className = 'hit';
        head('c', k); head('r', r);
      };
      b.querySelectorAll('td[data-c]').forEach(h => h.onclick = () => { clear(); colAt(+h.dataset.c); });
      b.querySelectorAll('td[data-r]').forEach(h => h.onclick = () => { clear(); rowAt(+h.dataset.r); });
      cells.forEach(x => x.onclick = () => { clear(); hitAt(+x.dataset.rr, +x.dataset.cc); });
      if (c) {
        const hit = nums(c.hit), col = int(c.col, 0), row = int(c.row, 0);
        if (hit.length >= 2) hitAt(Math.round(hit[0]), Math.round(hit[1]));
        else if (col && row) hitAt(row, col);
        else { if (col) colAt(col); if (row) rowAt(row); }
      }
    }, 60, 40, c);
  }
  const TOOLS = {
    hundred: ['🔢 1 to 100 chart', cfg => {
      if (window.AwsajTK && window.AwsajTK.wants('hundred')) return window.AwsajTK.open('hundred', cfg);   // the kit 100 square (tk/hundred.js)
      const c = cfgOf(cfg), start = c && int(c.start, 1) === 0 ? 0 : 1, rows = c && int(c.end, 100) >= 120 ? 12 : 10;
      const name = rows === 12 ? '120 chart' : start === 0 ? '0 to 99 chart' : '1 to 100 chart';
      openPanel('p-hundred', name + ': pick a color, then click or drag over squares', b => {
        const COLS = ['#ffe08a', '#a8d5a2', '#9cc3f0', '#f4a6a6', '#ffbf80', '#d4b3f0'];
        let pick = COLS[0], down = false, mode = null;
        const shade = new Set(c ? nums(c.shade) : []), hide = new Set(c ? nums(c.hide) : []), mult = c ? int(c.multiples, 0) : 0;
        let r0 = 0, r1 = rows - 1;
        const w = c ? nums(c.window) : [];
        if (w.length >= 2) { const rowOf = v => clamp(Math.floor((v - start) / 10), 0, rows - 1); r0 = rowOf(Math.min(w[0], w[1])); r1 = rowOf(Math.max(w[0], w[1])); }
        let t = '<div class="hpal">' + COLS.map((cc, k) => `<button class="sw${k ? '' : ' on'}" data-c="${cc}" style="background:${cc}"></button>`).join('') +
          '<button class="sw er" data-c="" title="Eraser">⌫</button>' + (hide.size ? '<button class="shw">Show all</button>' : '') + '<button class="clr">Clear all</button></div><table class="hs' + (c ? ' big' : '') + '">';
        for (let r = r0; r <= r1; r++) {
          t += '<tr>';
          for (let k = 0; k < 10; k++) {
            const v = start + r * 10 + k, bg = shade.has(v) ? COLS[0] : mult > 0 && v > 0 && v % mult === 0 ? COLS[2] : '';
            t += `<td data-v="${v}"` + (bg ? ` data-c="${bg}" style="background:${bg}"` : '') + (hide.has(v) ? ' class="hid"></td>' : `>${v}</td>`);
          }
          t += '</tr>';
        }
        b.innerHTML = t + '</table>';
        b.querySelectorAll('.sw').forEach(sw => sw.onclick = () => { pick = sw.dataset.c; b.querySelectorAll('.sw').forEach(x => x.classList.toggle('on', x === sw)); });
        const paint = td => { td.style.background = mode; td.dataset.c = mode; };
        const reveal = td => { td.classList.remove('hid'); td.textContent = td.dataset.v; };
        b.querySelectorAll('td').forEach(td => {
          td.addEventListener('pointerdown', e => { e.preventDefault(); if (td.classList.contains('hid')) return reveal(td); down = true; mode = (td.dataset.c === pick && pick) ? '' : pick; paint(td); });
          td.addEventListener('pointerenter', () => { if (down && !td.classList.contains('hid')) paint(td); });
        });
        document.addEventListener('pointerup', () => down = false);
        b.querySelector('.hs').addEventListener('pointerdown', e => { if (e.target.tagName === 'TD') e.target.releasePointerCapture && e.target.releasePointerCapture(e.pointerId); });
        b.querySelector('.clr').onclick = () => b.querySelectorAll('td').forEach(td => { td.style.background = ''; td.dataset.c = ''; });
        const shw = b.querySelector('.shw'); if (shw) shw.onclick = () => b.querySelectorAll('td.hid').forEach(reveal);
      }, 60, 60, c);
    }],
    // the kit chart (lessons/player/tk/multchart.js) unless ⚙ "New tools (beta)" is off
    multchart: ['✖️ Times chart', cfg => (window.AwsajTK && window.AwsajTK.wants('multchart')) ? window.AwsajTK.open('multchart', cfg) : multChart(cfg)],
    // the kit number line (lessons/player/tk/numberline.js) unless ⚙ "New tools (beta)" is off
    numberline: ['📏 Number line', cfg => (window.AwsajTK && window.AwsajTK.wants('numberline')) ? window.AwsajTK.open('numberline', cfg) : numberLine(cfg)],
    tenframe: ['🔟 Ten frame', cfg => {
      if (window.AwsajTK && window.AwsajTK.wants('tenframe')) return window.AwsajTK.open('tenframe', cfg);   // the kit ten frame (tk/tenframe.js)
      let c = cfgOf(cfg); if (!c) return addPiece('tenframe');
      if (c.count == null && c.n != null) c = Object.assign({}, c, { count: c.n });   // n: another name for count
      if (c.five) {
        const f = Array(5).fill(0); for (let i = 0; i < clamp(int(c.count, 0), 0, 5); i++) f[i] = 1;
        return showPieces('tenframe', [Object.assign({ k: 'tenframe', f }, placeAt(330, 70))], 'Five frame: tap a box to put a counter in it');
      }
      // more than 2 frames (frames 3, or count over 20): one ten frame per 10, filled in order, 2 frames to a row
      const nf = Math.max(int(c.frames, 0), Math.ceil(int(c.count, 0) / 10));
      if (nf > 2 && !Number.isFinite(parseNum(c.count2))) {
        const k = clamp(nf, 3, 10), tot = clamp(int(c.count, 0), 0, k * 10), o = placeAt(680, Math.ceil(k / 2) * 145), list = [];
        for (let i = 0; i < k; i++) { const f = Array(10).fill(0); for (let j = 0; j < clamp(tot - i * 10, 0, 10); j++) f[j] = 1; list.push({ k: 'tenframe', f, x: o.x + (i % 2) * 345, y: o.y + Math.floor(i / 2) * 145 }); }
        return showPieces('tenframe', list, k + ' ten frames: tap a box to put a counter in it');
      }
      const cnt = clamp(int(c.count, 0), 0, 20), has2 = Number.isFinite(parseNum(c.count2));
      const two = int(c.frames, 0) === 2 || has2 || cnt > 10;
      let p = cnt, q = 0; if (has2) { p = Math.min(cnt, 10); q = clamp(int(c.count2, 0), 0, 10); } else if (cnt > 10) { p = 10; q = cnt - 10; }
      const f = Array(two ? 20 : 10).fill(0);
      for (let i = 0; i < Math.min(p, 10); i++) f[i] = 1;
      for (let i = 0; i < q; i++) f[10 + i] = has2 ? 2 : 1;          // a second number gets the other color
      showPieces('tenframe', [Object.assign({ k: 'tenframe', f }, placeAt(330, two ? 290 : 135))], (two ? 'Double ten frame' : 'Ten frame') + ': tap a box to put a counter in it');
    }],
    // rod: n ten rods side by side; with no cfg one rod, as before
    rod: ['▮ Ten rod', cfg => {
      const c = cfgOf(cfg), n = c ? clamp(int(c.n != null ? c.n : c.count, 1), 1, 20) : 0; if (!n) return addPiece('rod');
      const o = placeAt(n * 44, 280), list = []; for (let i = 0; i < n; i++) list.push({ k: 'rod', x: o.x + i * 44, y: o.y });
      showPieces('rod', list, n + (n === 1 ? ' ten rod' : ' ten rods'));
    }],
    // cube: towers [4, 6] (cube towers side by side), or n / count cubes in one tower; with no cfg one cube, as before
    cube: ['▪ One cube', cfg => {
      if (window.AwsajTK && window.AwsajTK.wants('cube')) return window.AwsajTK.open('cube', cfg);   // the kit cubes mat (tk/cube.js)
      const c = cfgOf(cfg); if (!c) return addPiece('cube');
      let tw = nums(c.towers).map(x => clamp(Math.round(x), 0, 20));
      if (!tw.length) { const n = int(c.n != null ? c.n : c.count, 0); if (n > 0) tw = [clamp(n, 1, 30)]; }
      if (!tw.length) return addPiece('cube');
      const S = 28, G = 70, hi = Math.max(1, ...tw), o = placeAt(tw.length * G, hi * S), list = [];
      tw.forEach((h, i) => { for (let j = 0; j < h; j++) list.push({ k: 'cube', x: o.x + i * G, y: o.y + (hi - 1 - j) * S }); });
      showPieces('cube', list, tw.length > 1 ? 'Cube towers: ' + tw.join(' and ') : tw[0] + (tw[0] === 1 ? ' cube' : ' cubes'));
    }],
    // cubes: the cube towers (towers [4, 6], or n)
    cubes: ['▪ Cube towers', cfg => (window.AwsajTK && window.AwsajTK.wants('cubes')) ? window.AwsajTK.open('cubes', cfgOf(cfg) ? cfg : { k: 'cubes', towers: [5, 3] }) : TOOLS.cube[1](cfgOf(cfg) ? cfg : { k: 'cubes', towers: [5, 3] })],
    counters: ['🔴 Counter', cfg => {
      if (window.AwsajTK && window.AwsajTK.wants('counters')) return window.AwsajTK.open('counters', cfg);   // the kit counters mat (tk/counters.js)
      const c = cfgOf(cfg); if (!c) return addPiece('red');
      const n = clamp(int(c.n, 10), 1, 100), col = c.color === 'yellow' ? 'yellow' : 'red';
      const per = clamp(int(c.rows, n <= 5 ? n : n <= 10 ? 5 : 10), 1, 20), g = 60, o = placeAt(per * g, Math.ceil(n / per) * g), list = [];
      for (let j = 0; j < n; j++) list.push({ k: col, x: o.x + (j % per) * g, y: o.y + Math.floor(j / per) * g });
      showPieces('counters', list, n + ' counters: tap one to flip its color', per);
    }],
    flat: ['🟩 Hundred flat', () => addPiece('flat')],
    pv100: ['🟢 100', () => (window.AwsajTK && window.AwsajTK.wants('pvchart')) ? window.AwsajTK.defs.pvchart.piece('pv100') : addPiece('p100')],
    pv10: ['🟡 10', () => (window.AwsajTK && window.AwsajTK.wants('pvchart')) ? window.AwsajTK.defs.pvchart.piece('pv10') : addPiece('p10')],
    pv1: ['🔴 1', () => (window.AwsajTK && window.AwsajTK.wants('pvchart')) ? window.AwsajTK.defs.pvchart.piece('pv1') : addPiece('p1')],
    pvchart: ['▥ Place value chart', cfg => {
      const c = cfgOf(cfg);
      if (!c) { if (mode === 'sheet') return addPiece('pvchart'); (pieces[cur] = pieces[cur] || []).unshift({ k: 'pvchart', x: 380, y: 300 }); store('pieces', pieces); renderPieces(); setTool('point'); return; }
      const d = c.digits != null ? c.digits : c.n != null ? c.n : c.value, g = pvDigits(d);
      let cols = pvCols(Object.assign({}, c, { digits: d }));
      if (g && Array.isArray(c.cols) && c.cols.length) {     // never lose a digit: add the columns the number needs
        const es = cols.map(pvPlace).filter(Boolean).map(p => p.e), ih = clamp(g.ip.replace(/^0+/, '').length - 1, 0, 6), fl = -Math.min(3, g.fp.length);
        if (es.length) { const hi = Math.max(ih, ...es), lo = Math.min(fl, ...es); cols = []; for (let e = hi; e >= lo; e--) cols.push(E2C[e]); }
      }
      const w = cols.length * pvW(cols.length) + 6, h = 376;
      showPieces('pvchart', [{ k: 'pvchart', cols, n: pvCounts(cols, d), x: Math.max(20, (1600 - w) / 2), y: Math.max(110, 900 - h - 40) }],
        'Place value chart: tap a column to add a counter, tap a counter to take it away');
    }],
    timer: ['⏱ Timer', cfg => (window.AwsajTK && window.AwsajTK.wants('timer')) ? window.AwsajTK.open('timer', cfgOf(cfg) || { k: 'timer' }) : panel('p-timer', 'Timer', b => {
      b.innerHTML = '<div class="timer">0:00</div><div class="tbtns"><button data-m="1">1 min</button><button data-m="2">2</button><button data-m="3">3</button><button data-m="5">5</button><button class="stop">Stop</button></div>';
      let left = 0, iv = null; const out = b.querySelector('.timer');
      const tick = () => { out.textContent = Math.floor(left / 60) + ':' + String(left % 60).padStart(2, '0'); out.classList.toggle('done', left === 0 && iv === null); };
      b.querySelectorAll('[data-m]').forEach(x => x.onclick = () => { clearInterval(iv); left = 60 * x.dataset.m; tick(); iv = setInterval(() => { left--; if (left <= 0) { left = 0; clearInterval(iv); iv = null; } tick(); }, 1000); });
      b.querySelector('.stop').onclick = () => { clearInterval(iv); iv = null; };
    }, window.innerWidth - 360, 60)],
    grid: ['▦ Grid paper', cfg => {
      const c = cfgOf(cfg), C = c ? clamp(int(c.cols, 0), 0, 40) : 0, R = c ? clamp(int(c.rows, 0), 0, 30) : 0;
      if (!C && !R && c && window.AwsajTK && window.AwsajTK.wants('grid') && window.AwsajGapSteps && window.AwsajGapSteps.has('grid')) return window.AwsajTK.open('grid', c);   // the problem's row, with written steps: the tool
      if (!C && !R) { paper.className = paper.className === 'grid' ? '' : 'grid'; return; }   // no size: the whole-slide grid paper, on or off
      if (window.AwsajTK && window.AwsajTK.wants('grid')) return window.AwsajTK.open(c.k === 'areatiles' ? 'areatiles' : 'grid', c);   // the kit grid paper / area tiles (tk/grid.js)
      const cc = C || 10, rr = R || 10, sq = clamp(Math.floor(Math.min(64, 1300 / cc, 700 / rr)), 20, 64), sp = clamp(int(c.split, 0), 0, cc);
      const sh = []; if (sp && sp < cc) for (let i = 0; i < cc * rr; i++) if (i % cc < sp) sh.push(i);     // split: the first columns shaded
      showPieces('grid', [Object.assign({ k: 'gridp', c: cc, r: rr, sq, sh }, placeAt(cc * sq + 4, rr * sq + 4))], (c.label ? c.label + ': ' : '') + `Grid paper ${cc} × ${rr}: tap a square to shade it`);
    }],
    // area tiles: a grid of square tiles to shade (cols, rows; 6 × 4 when not given)
    areatiles: ['▦ Area tiles', cfg => { const c = cfgOf(cfg) || {}; TOOLS.grid[1](Object.assign({ cols: c.w != null ? c.w : 6, rows: c.h != null ? c.h : 4 }, c.w == null && c.h == null && c.cols == null && c.rows == null ? { _dflt: 1 } : {}, c, { k: 'areatiles' })); }],   // w, h: other names for cols, rows
    dots: ['⠿ Dot paper', () => { paper.className = paper.className === 'dots' ? '' : 'dots'; }],
  };
  // Lesson-specific tools can be added by a lesson: window.LESSON_TOOLS_EXTRA = { key: [label, fn] }
  Object.assign(TOOLS, window.LESSON_TOOLS_EXTRA || {});
  window.AwsajPlayer = { panel, addPiece, TOOLS, guideBox, setGuidePos, guidePos: () => guidePos, guide: on => toggleGuide(on), currentProblem: () => currentProblem(), feedback: o => openFb(o), probOf: k => probOf(k) };
  // every tool remembers what opened it (its key and set-up values), so its window's 💬 can say which tool and problem
  Object.keys(TOOLS).forEach(k => {
    const f = TOOLS[k][1]; if (typeof f !== 'function' || f._ctx) return;
    const w = function (cfg) {
      if (window.AwsajToolWait && window.AwsajToolWait(() => w.apply(this, arguments))) return;      // the tool kit is still on its way (tk/later.js): it opens when it is here
      const prev = toolCtx; toolCtx = LAST_TOOL[k] = { k, cfg: cfgOf(cfg), q: currentProblem() }; try { return f.apply(this, arguments); } finally { toolCtx = prev; } };
    w._ctx = true; TOOLS[k][1] = w;
  });
  const lt = $('lessonTools');
  LESSON_TOOLS.forEach(k => { if (!TOOLS[k]) return; const b = document.createElement('button'); b.className = 'lt'; b.textContent = TOOLS[k][0]; b.onclick = TOOLS[k][1]; lt.appendChild(b); });
  // one tidy Tools menu: this lesson's tools first, then the whole library
  const more = $('more');
  const addTool = (k, cls) => { const b = document.createElement('button'); b.textContent = TOOLS[k][0]; if (cls) b.className = cls;
    b.onclick = () => { TOOLS[k][1](); more.classList.remove('open'); }; more.appendChild(b); };
  const head = t => { const h = document.createElement('div'); h.className = 'mhead'; h.textContent = t; more.appendChild(h); };
  const mine = LESSON_TOOLS.filter(k => TOOLS[k]);
  if (mine.length) { head('This lesson'); mine.forEach(k => addTool(k, 'mine')); }
  head('All tools'); Object.keys(TOOLS).filter(k => !mine.includes(k)).forEach(k => addTool(k));
  $('moreBtn').onclick = e => { e.stopPropagation(); more.classList.toggle('open'); };
  document.addEventListener('click', e => { if (!more.contains(e.target) && !(e.target.closest && e.target.closest('[data-sb=tools]'))) more.classList.remove('open'); });

  /* ---------- student sheet view ---------- */
  let sheetLoaded = false, sheetPages = [];
  function redrawSheetPage(i) {
    const pg = sheetPages[i]; if (!pg) return;
    sizeCanvas(pg.cv); paint(pg.cv, sheetInk[i]);
  }
  // a sheet page's ink canvas follows its size on screen (sharp at any zoom), redrawing its strokes
  const pageRO = window.ResizeObserver ? new ResizeObserver(es => es.forEach(en => { const i = sheetPages.findIndex(pg => pg && pg.cv === en.target); if (i >= 0 && sizeCanvas(en.target)) redrawSheetPage(i); })) : null;
  function watchPage(i) { const pg = sheetPages[i]; if (pg && pageRO) pageRO.observe(pg.cv); }
  function visiblePage() {
    const box = $('sheet').getBoundingClientRect(); const mid = box.top + box.height / 3;
    let best = 0, bd = 1e9;
    sheetPages.forEach((pg, i) => { const r = pg.el.getBoundingClientRect(); const d = r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid)); if (d < bd) { bd = d; best = i; } });
    return best;
  }
  function scrollToPage(i) {
    i = Math.max(0, Math.min(sheetPages.length - 1, i));
    if (sheetPages[i]) sheetPages[i].el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function updateSheetCount() { try { fbSheetMarks(); } catch (e) { } if (mode === 'sheet' && sheetPages.length) $('count').textContent = 'Page ' + (visiblePage() + 1) + ' / ' + sheetPages.length; }
  let followT;
  $('sheet').addEventListener('scroll', () => { updateSheetCount(); clearTimeout(followT); if ($('sheet').clientWidth === sheetW && performance.now() > anchorHold) noteSheetAnchor();
    followT = setTimeout(() => { const b = $('sheet').getBoundingClientRect();
      // keep the picked problem while any of it is still in view (an arrow key scrolls to it); re-pick only once it has left
      const f = document.querySelector('.sfocus'), fr = f && f.getBoundingClientRect();
      if (fr && fr.bottom > b.top + 8 && fr.top < b.bottom - 8) { followHold = 0; return; }
      if (performance.now() < followHold) return;
      focusSheet(sheetSpotAt(b.top + b.height * 0.4)); }, 120); });
  // a tap on a problem focuses it and zooms in to it; a tap on the problem that is already focused (problem 1 when the
  // PDF view opens on it, or after zooming out) zooms in to it again (Tim, 6 Dec: "clicking the first problem does not
  // focus or magnify it")
  $('sheet').addEventListener('click', e => { if (tool !== 'point' || e.target.closest('.pm')) return;
    const m = sheetSpotAt(e.clientY, e.clientX); if (!m) return;
    if (sheetQ && sheetQ.q === m.q && sheetQ.p === m.p && document.querySelector('.sfocus')) { const A = window.AwsajAplus; if (A && A.refocus) A.refocus(); return; }
    focusSheet(m); });
  async function loadSheet() {
    if (sheetLoaded) return; sheetLoaded = true;
    const box = $('sheet');
    if (!L.sheet) { box.innerHTML = '<div class="sheetmsg">This lesson has no student sheet yet.</div>'; return; }
    // the sheet's HTML twin (sheet.html, saved beside sheet.pdf) is shown when the lesson has one: same pages, same
    // problem map (data-q on every problem), so clicks, arrow keys, the guide and each problem's tools work the same
    const hsrc = L.sheetHtml || (/\.html?$/i.test(L.sheet) ? L.sheet : '');
    if (hsrc) {
      try { await loadHtmlSheet(box, hsrc); } catch (e) { box.innerHTML = `<div class="sheetmsg">The student sheet could not be shown here (${e.message}).<br><a href="${L.sheet}" target="_blank">Open the student sheet</a></div>`; }
      return;
    }
    // no sheet.html: the sheet PDF's pages are shown here instead (the pens write on them; Magic answer is off, Magic color fills pen shapes)
    if (!window.pdfjsLib) { box.innerHTML = `<div class="sheetmsg">The sheet viewer could not load.<br><a href="${L.sheet}" target="_blank">Open the student sheet PDF</a></div>`; return; }
    box.innerHTML = '<div class="sheetmsg">Loading the student sheet…</div>';
    try {
      pdfjsLib.GlobalWorkerOptions.workerSrc = PLAYER_DIR + 'vendor/pdf.worker.min.js';
      const pdf = await pdfjsLib.getDocument(L.sheet).promise;
      box.innerHTML = '<div class="sheetnote">This lesson\'s sheet is a PDF only: you can write on it, and Magic color fills shapes on the page and shapes you draw. Magic answer is off.</div>';
      for (let n = 1; n <= pdf.numPages; n++) {
        const page = await pdf.getPage(n);
        const vp = page.getViewport({ scale: 1240 / page.getViewport({ scale: 1 }).width });
        const el = document.createElement('div'); el.className = 'spage';
        const base = document.createElement('canvas'); base.width = vp.width; base.height = vp.height;
        const cv = document.createElement('canvas'); cv.className = 'sink' + (tool !== 'point' ? ' active' : ''); cv.width = vp.width; cv.height = vp.height; cv.dataset.page = n - 1;
        el.innerHTML = `<span class="plabel">Page ${n} of ${pdf.numPages}</span>`;
        el.appendChild(base); el.appendChild(cv); box.appendChild(el);
        await page.render({ canvasContext: base.getContext('2d'), viewport: vp }).promise;
        const i = n - 1; sheetPages[i] = { el, cv, ctx: cv.getContext('2d') }; cv._lw = vp.width; cv._lh = vp.height; cv._wall = base; watchPage(i);
        bindInk(cv, () => sheetInk[i] || [], l => sheetInk[i] = l, () => redrawSheetPage(i), 1240 / 1600 * 1.1, () => store('sheet', sheetInk));
        redrawSheetPage(i);
      }
      updateSheetCount();
      const b0 = box.getBoundingClientRect(); focusSheet(sheetSpotAt(b0.top + b0.height * 0.4));
    } catch (e) {
      box.innerHTML = `<div class="sheetmsg">The student sheet could not be shown here (${e.message}).<br><a href="${L.sheet}" target="_blank">Open the student sheet PDF</a></div>`;
    }
  }
  // A sheet still waiting for its PDF is a web page (sheet.html, laid out by its own script). Each of its A4 pages is shown
  // in its own frame, with an ink canvas on top, so the pens, page count and Print work as they do for a PDF.
  async function loadHtmlSheet(box, src) {
    src = src || L.sheet;
    box.innerHTML = '<div class="sheetmsg">Loading the student sheet…</div>';
    // Homework (homework.js) is read at the same time; its page is the last one
    const HWP = L.homeworkHtml ? readHtmlPages(L.homeworkHtml).catch(() => null) : null;
    const S = await readHtmlPages(src);
    if (!S.pages.length) throw new Error('no pages');
    // Extra Practice (Tim, 15 Dec): its pages (extra.html) follow the sheet's pages in this view, so the teacher keeps
    // teaching the same lesson; their problems have their own data-q keys (the Extra Practice guide problems)
    let X = null;
    if (L.extraHtml) { try { X = await readHtmlPages(new URL(L.extraHtml, location.href).href); } catch (e) { X = null; } }
    // and Mastery Practice (mastery.js), after them
    let MS = null;
    if (L.masteryHtml) { try { MS = await readHtmlPages(new URL(L.masteryHtml, location.href).href); } catch (e) { MS = null; } }
    const msPage0 = S.pages.length + (X ? X.pages.length : 0);
    const HW = HWP && await HWP, hwPage0 = msPage0 + (MS ? MS.pages.length : 0);
    // the paper names its questions q-1, q-2 ...: here they are hw-1, hw-2 ..., as on the homework slides
    if (HW) HW.pages.forEach(pg => pg.querySelectorAll('[data-q^="q-"]').forEach(el => { el.dataset.q = 'hw-' + el.dataset.q.slice(2); }));
    const all = S.pages.map(pg => ({ pg, R: S })).concat(X ? X.pages.map(pg => ({ pg, R: X, xp: true })) : [], MS ? MS.pages.map(pg => ({ pg, R: MS, ms: true })) : [], HW ? HW.pages.map(pg => ({ pg, R: HW, hw: true })) : []);
    const yd = S.pages.findIndex(pg => pg.querySelector('.sec-youdo'));
    // where each problem sits (as the PDF's map gives it): the arrow keys and the guide follow the sheet's problems
    if (!SMAP.length) S.pages.forEach((pg, pi) => { const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('[data-q]').forEach(el => { const r = el.getBoundingClientRect();
        SMAP.push({ q: el.dataset.q, p: pi, t: (r.top - pr.top) / pr.height, b: (r.bottom - pr.top) / pr.height, l: (r.left - pr.left) / pr.width, r: (r.right - pr.left) / pr.width }); }); });
    // the Extra Practice problems: on the pages after the sheet's (measured again once each page is shown)
    if (X) X.pages.forEach((pg, xi) => { const pr = pg.getBoundingClientRect(), pi = S.pages.length + xi;
      pg.querySelectorAll('[data-q]').forEach(el => { const r = el.getBoundingClientRect();
        SMAP.push({ q: el.dataset.q, p: pi, xp: true, t: (r.top - pr.top) / pr.height, b: (r.bottom - pr.top) / pr.height, l: (r.left - pr.left) / pr.width, r: (r.right - pr.left) / pr.width }); }); });
    if (MS) MS.pages.forEach((pg, mi) => { const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('[data-q]').forEach(el => { const r = qRect(el);
        SMAP.push({ q: el.dataset.q, p: msPage0 + mi, t: (r.top - pr.top) / pr.height, b: (r.bottom - pr.top) / pr.height, l: (r.left - pr.left) / pr.width, r: (r.right - pr.left) / pr.width }); }); });
    if (HW) HW.pages.forEach((pg, hi) => { const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('[data-q]').forEach(el => { const r = el.getBoundingClientRect();
        SMAP.push({ q: el.dataset.q, p: hwPage0 + hi, t: (r.top - pr.top) / pr.height, b: (r.bottom - pr.top) / pr.height, l: (r.left - pr.left) / pr.width, r: (r.right - pr.left) / pr.width }); }); });
    if (yd >= 0) document.querySelectorAll('.slide .lead').forEach(x => { x.innerHTML = x.innerHTML.replace(/Turn to page \d+\./, `Turn to page ${yd + 1}.`); });
    box.innerHTML = '';
    xpPage0 = X ? S.pages.length : -1;
    all.forEach(({ pg, R, xp, ms, hw }, i) => {
      const el = document.createElement('div'); el.className = 'spage hpage' + (xp ? ' xppage' : '');
      el.innerHTML = hw ? `<span class="plabel">Homework · page ${i - hwPage0 + 1} of ${HW.pages.length}</span>` : ms ? `<span class="plabel">Advanced Practice · page ${i - msPage0 + 1} of ${MS.pages.length}</span>` : xp ? `<span class="plabel">Extra Practice · page ${i - S.pages.length + 1} of ${X.pages.length}</span>` : `<span class="plabel">Page ${i + 1} of ${S.pages.length}</span>`;
      const f = document.createElement('iframe'); f.className = 'hframe'; f.tabIndex = -1; f.setAttribute('scrolling', 'no');
      f.srcdoc = `<!doctype html><html${R.hAttr}><head><meta charset="utf-8"><base href="${R.base}">${R.css}<style>html,body{margin:0;padding:0;overflow:hidden;background:#fff}.page{margin:0!important;box-shadow:none!important}</style></head><body${R.lvlAttr}${R.bAttr}>${R.wrapped(pg)}</body></html>`;
      const cv = document.createElement('canvas'); cv.className = 'sink' + (tool !== 'point' ? ' active' : '');
      cv.width = 1240; cv.height = Math.round(1240 * 296.5 / 210); cv.dataset.page = i;
      el.appendChild(f); el.appendChild(cv); box.appendChild(el);
      sheetPages[i] = { el, cv, ctx: cv.getContext('2d') }; cv._lw = 1240; cv._lh = Math.round(1240 * 296.5 / 210); watchPage(i); watchHtmlPage(i, f);
      bindInk(cv, () => sheetInk[i] || [], l => sheetInk[i] = l, () => redrawSheetPage(i), 1240 / 1600 * 1.1, () => store('sheet', sheetInk));
      redrawSheetPage(i);
    });
    S.fr.remove(); if (X) X.fr.remove(); if (MS) MS.fr.remove(); if (HW) HW.fr.remove(); fitHtmlPages(); updateSheetCount();
    // the sheet view may be hidden while it loads, and the guide panel changes its width: fit the pages whenever the box resizes
    if (window.ResizeObserver) new ResizeObserver(() => fitHtmlPages()).observe(box);
  }
  // the first Extra Practice page in the sheet view (-1: none)
  let xpPage0 = -1;
  // an HTML paper's A4 pages, laid out in a hidden frame: its pages, its style and the attributes they need
  async function readHtmlPages(src) {
    const fr = document.createElement('iframe');
    fr.style.cssText = 'position:absolute;left:-10000px;top:0;width:210mm;height:297mm;border:0;visibility:hidden';
    fr.src = src; document.body.appendChild(fr);
    await new Promise((ok, no) => { fr.onload = ok; fr.onerror = () => no(new Error('not found')); });
    const w = fr.contentWindow, d = fr.contentDocument;
    for (let t = 0; t < 150 && !w.__report; t++) await new Promise(r => setTimeout(r, 100));
    const pages = [...d.querySelectorAll('#pages > .page, .page')].filter((x, i, a) => a.indexOf(x) === i);
    if (!pages.length) { fr.remove(); throw new Error('no pages'); }
    // its style blocks and the shared style file it links (lessons/styles/; the frame below has <base href> = the sheet)
    const css = [...d.querySelectorAll('style, link[data-shared-style]')].map(x => x.outerHTML).join('');
    const base = new URL(src, location.href).href, lvl = d.body.dataset.level || '';
    // the sheet's own <body> class and style (e.g. "fillg g2"): its CSS sizes the pictures and answer boxes by them, so a
    // page shown without them lays out differently from the sheet (pictures spilled out of their problem)
    const esc = v => String(v).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
    const bAttr = (d.body.className ? ` class="${esc(d.body.className)}"` : '') + (d.body.getAttribute('style') ? ` style="${esc(d.body.getAttribute('style'))}"` : '');
    const hAttr = (d.documentElement.className ? ` class="${esc(d.documentElement.className)}"` : '') + (d.documentElement.getAttribute('style') ? ` style="${esc(d.documentElement.getAttribute('style'))}"` : '');
    const lvlAttr = d.body.hasAttribute('data-level') ? ` data-level="${esc(lvl)}"` : '';
    // and the page's own wrappers (e.g. <div id="pages" data-level="2">): rules such as div[data-level="2"] .cell .vis size
    // the pictures, so the page goes back inside a copy of each wrapper it sat in
    const wrapped = pg => { let h = pg.outerHTML; for (let a = pg.parentElement; a && a !== d.body && a !== d.documentElement; a = a.parentElement) {
      const c = a.cloneNode(false); ['margin', 'padding', 'border'].forEach(k => c.style.setProperty(k, '0', 'important')); c.innerHTML = '\u0001'; h = c.outerHTML.replace('\u0001', () => h); } return h; };
    return { fr, pages, css, base, bAttr, hAttr, lvlAttr, wrapped };
  }
  let sheetW = 0;
  function fitHtmlPages() {
    document.querySelectorAll('.hpage').forEach(el => { const f = el.querySelector('.hframe'); if (f && f.offsetWidth) f.style.transform = `scale(${el.clientWidth / f.offsetWidth})`; });
    keepSheetPlace();
  }
  // the sheet got wider or narrower (guide opened, a tool docked in a column, window resized): the pages re-fit, so keep
  // the same part of the sheet in view, and the picked problem fully in view when it fits
  function keepSheetPlace() {
    const box = $('sheet'); if (!box || !box.clientWidth || mode !== 'sheet') { sheetW = 0; return; }
    if (sheetW && sheetW !== box.clientWidth && box.scrollHeight) {
      const f = document.querySelector('.sfocus'), b = box.getBoundingClientRect();
      // first put the picked problem back where it was on screen (so docking and undocking a tool come back to the same place)
      let r = f && f.getBoundingClientRect();
      anchorHold = performance.now() + 250;    // the scroll this causes (or a clamp at the top) must not move the anchor
      if (r && r.height && sheetAnchor != null) { box.scrollTop += (r.top - b.top) - sheetAnchor; r = f.getBoundingClientRect(); }
      if (r && r.height) {
        if (r.height <= b.height - 16 && (r.top < b.top + 8 || r.bottom > b.bottom - 8)) box.scrollTop += (r.top + r.height / 2) - (b.top + b.height / 2);
        else if (r.height > b.height - 16 && (r.top > b.top + 8 || r.bottom < b.top + 40)) box.scrollTop += r.top - b.top - 8;
      }
    }
    if (!sheetW) noteSheetAnchor();
    sheetW = box.clientWidth;
  }
  let sheetAnchor = null, anchorHold = 0, followHold = 0, goHold = 0;   // goHold: until this scroll ends (or the teacher moves the sheet by hand), see nav.sheetGoing
  // scroll the picked problem into view; while that smooth scroll runs (it can pause on a busy computer) the sheet does
  // not re-pick the problem under the middle of the view
  function scrollToFocus(f) { followHold = goHold = performance.now() + 2500; f.scrollIntoView({ block: 'center', behavior: 'smooth' }); }      // where the picked problem's frame sits in the sheet view (px from its top), kept as it scrolls
  ['wheel', 'touchmove', 'pointerdown'].forEach(n => $('sheet').addEventListener(n, () => { goHold = 0; }, { passive: true }));
  // a scroll cut short by the next one ends too: only the one that has arrived counts
  $('sheet').addEventListener('scrollend', () => { if (sheetQ && visiblePage() === sheetQ.p) goHold = 0; });
  function noteSheetAnchor() { const f = document.querySelector('.sfocus'), box = $('sheet'); sheetAnchor = f && box && box.clientWidth ? f.getBoundingClientRect().top - box.getBoundingClientRect().top : null; }
  window.addEventListener('resize', fitHtmlPages);
  window.addEventListener('beforeprint', () => document.querySelectorAll('.hframe').forEach(f => f.style.transform = 'none'));
  window.addEventListener('afterprint', fitHtmlPages);
  if (L.sheet && /\.html?$/i.test(L.sheet)) { loadSheet(); const a = $('pdfLink'); a.removeAttribute('download'); a.target = '_blank'; a.title = 'Open the student sheet in a new tab (print it from there)'; a.querySelector('button').innerHTML = LUW('external-link', 'Open the sheet'); }
  function setMode(m) {
    if (m === 'pdf') m = 'sheet';          // the PDF is part of the Sheet view now
    closePop(true); mode = m; document.body.classList.toggle('sheetmode', m === 'sheet');
    $('modeSlides').classList.toggle('on', m !== 'sheet'); $('modeSheet').classList.toggle('on', m === 'sheet');
    $('slideBtns').style.display = m === 'sheet' ? 'none' : '';
    $('sheetBtns').style.display = m === 'sheet' ? '' : 'none';
    if (m === 'sheet') { notesEl.style.display = 'none'; loadSheet().then(() => { fitHtmlPages(); updateSheetCount(); renderGuide(); }); }
    else show(cur);
    renderGuide(); store('mode', m);
  }
  $('modeBtn').onclick = () => setMode(mode === 'sheet' ? 'slides' : 'sheet');
  $('modeSlides').onclick = () => setMode('slides'); $('modeSheet').onclick = () => setMode('sheet');
  if (L.sheet) $('pdfLink').href = L.sheet; else $('pdfLink').style.display = 'none';
  $('printBtn').onclick = () => { if (!sheetPages.length) return toast('The sheet is still loading.'); window.print(); };

  /* ---------- Guide D panel ---------- */
  // Shows, for the current slide: "This problem" (L.guideSlides[i]) then the notes for that part of the lesson
  // (L.guide[section]). "Whole guide" lists every part, with a link to the Guide D PDF.
  const G = L.guide || {}, GS = L.guideSlides || [];
  const ORDER = ['Title', 'Warm-up', 'Where we are', 'Check', 'Learn', 'I Do', 'We Do', 'You Do', 'Exit', 'Sheet'];
  const PART = { Title: 'Lesson snapshot', Sheet: 'Student sheet' };
  let guideWhole = false;
  // sheet view: which problem the guide is showing (follows scrolling, or a click on a problem)
  const GP = L.guideProblems || {}, SMAP = L.sheetMap || [];
  let sheetQ = null;
  function sheetSpot(page, y) {               // y = fraction down the page; returns the map entry there (or the nearest)
    const on = SMAP.filter(m => m.p === page); if (!on.length) return null;
    const hit = on.filter(m => y >= m.t && y <= m.b);
    if (hit.length) return hit[0];
    return on.reduce((a, m) => Math.min(Math.abs(m.t - y), Math.abs(m.b - y)) < Math.min(Math.abs(a.t - y), Math.abs(a.b - y)) ? m : a);
  }
  function sheetSpotAt(cy, cx) {               // screen point -> map entry
    for (let i = 0; i < sheetPages.length; i++) {
      const r = sheetPages[i].el.getBoundingClientRect();
      if (cy >= r.top && cy <= r.bottom) {
        const y = (cy - r.top) / r.height, x = cx === undefined ? null : (cx - r.left) / r.width;
        if (x !== null) { const exact = SMAP.find(m => m.p === i && y >= m.t && y <= m.b && x >= m.l && x <= m.r); if (exact) return exact; }
        return sheetSpot(i, y);
      }
    }
    return null;
  }
  function stepSheetProblem(d) {
    if (!SMAP.length || !sheetPages.length) return;
    // the sheet's own reading order: page by page, then as the problems are numbered on the page (row by row, left to right)
    const order = SMAP.map((m, k) => k).sort((a, b) => SMAP[a].p - SMAP[b].p || a - b);
    let at = sheetQ ? order.findIndex(k => SMAP[k] === sheetQ) : -1;
    at = at === -1 ? (d > 0 ? 0 : order.length - 1) : Math.max(0, Math.min(order.length - 1, at + d));
    const m = SMAP[order[at]]; focusSheet(m);
    const f = document.querySelector('.sfocus'); if (f) scrollToFocus(f);
  }
  function focusSheet(m) {
    if (!m || (sheetQ && sheetQ.q === m.q && sheetQ.p === m.p && sheetQ.l === m.l)) return;
    sheetQ = m;
    document.querySelectorAll('.sfocus').forEach(x => x.remove());
    const pg = sheetPages[m.p]; if (!pg) return;
    const f = document.createElement('div'); f.className = 'sfocus';
    f.dataset.q = m.q; f.dataset.p = m.p; placeFocus(f, m);
    pg.el.appendChild(f); renderGuide(); noteSheetAnchor();
  }
  // the frame sits just OUTSIDE the problem (FOCUS_PAD px each side), so its border never lies on the problem's
  // picture or words (Tim, 27 Nov: "it goes over the problems"); it has no fill and takes no clicks
  const FOCUS_PAD = 7;
  function placeFocus(f, m) {
    f.style.top = `calc(${(m.t * 100).toFixed(3)}% - ${FOCUS_PAD}px)`; f.style.height = `calc(${((m.b - m.t) * 100).toFixed(3)}% + ${2 * FOCUS_PAD}px)`;
    f.style.left = `calc(${(m.l * 100).toFixed(3)}% - ${FOCUS_PAD}px)`; f.style.width = `calc(${((m.r - m.l) * 100).toFixed(3)}% + ${2 * FOCUS_PAD}px)`;
  }
  // HTML sheet: the problem map (L.sheetMap) is measured from the PDF, whose layout can differ from the web page
  // (fonts, pictures that load late). Measure each problem where it really is on the shown page, and again whenever
  // the page re-lays itself out (fonts, pictures, size), then move the frame to match.
  // a problem's place on its page; a Mastery "Finish it" problem has its working space beside it, so both are in the frame
  function qRect(el) {
    const r = el.getBoundingClientRect(), n = el.nextElementSibling; if (!n || !n.matches('.ms-c.wk')) return r;
    const w = n.getBoundingClientRect(); return { top: r.top, bottom: Math.max(r.bottom, w.bottom), left: r.left, right: w.right, height: r.height };
  }
  function remapHtmlPage(i) {
    const pg = sheetPages[i], fr = pg && pg.el.querySelector('.hframe'), d = fr && fr.contentDocument;
    const page = d && d.querySelector('.page'); if (!page) return;
    const pr = page.getBoundingClientRect(); if (!pr.height || !pr.width) return;
    // the map is in shares of the sheet page's box (pg.el: the frame, sheetSpotAt), so each problem is measured where it
    // shows on screen: the frame's scale and offset inside pg.el (Tim, 6 Dec: the K Homework Q6 frame sat ~30 px low)
    const ir = fr.getBoundingClientRect(), hr = pg.el.getBoundingClientRect(), k = fr.offsetWidth ? ir.width / fr.offsetWidth : 0;
    const out = k && hr.width && hr.height;
    let moved = false;
    page.querySelectorAll('[data-q]').forEach(el => {
      const r = qRect(el); if (!r.height) return;
      const q = el.dataset.q, v = out
        ? { t: (ir.top + r.top * k - hr.top) / hr.height, b: (ir.top + r.bottom * k - hr.top) / hr.height, l: (ir.left + r.left * k - hr.left) / hr.width, r: (ir.left + r.right * k - hr.left) / hr.width }
        : { t: (r.top - pr.top) / pr.height, b: (r.bottom - pr.top) / pr.height, l: (r.left - pr.left) / pr.width, r: (r.right - pr.left) / pr.width };
      let m = SMAP.find(x => x.p === i && x.q === q && !x._seen) || SMAP.find(x => x.q === q && !x._seen && !x._html);
      if (!m) { m = { q, p: i }; SMAP.push(m); }
      m._seen = true;
      if (m.p !== i || ['t', 'b', 'l', 'r'].some(k => Math.abs((m[k] || 0) - v[k]) > 0.0005)) moved = true;
      Object.assign(m, v, { p: i, _html: true });
    });
    SMAP.forEach(x => delete x._seen);
    if (moved) try { fbSheetMarks(); } catch (e) { }
    if (moved && sheetQ) { const f = document.querySelector('.sfocus'); if (f) { const pgs = sheetPages[sheetQ.p]; if (pgs && f.parentElement !== pgs.el) pgs.el.appendChild(f); f.dataset.p = sheetQ.p; placeFocus(f, sheetQ); } }
  }
  function watchHtmlPage(i, f) {
    const go = () => remapHtmlPage(i);
    f.addEventListener('load', () => {
      go();
      const w = f.contentWindow, d = f.contentDocument; if (!d) return;
      if (d.fonts && d.fonts.ready) d.fonts.ready.then(go);
      d.querySelectorAll('img').forEach(im => { if (!im.complete) { im.addEventListener('load', go); im.addEventListener('error', go); } });
      if (w && w.ResizeObserver) { const ro = new w.ResizeObserver(go); d.querySelectorAll('.page, .page [data-q]').forEach(x => ro.observe(x)); }
    });
  }
  /* Teacher wording layout (README "Teacher wording layout"): every note shows the student-facing line first
     ("In this lesson we will ...", "In this problem we ..."), then shaded blocks with colored headings, one per kind,
     in the same order in every lesson: The Essential Point, Do, Say, Watch for, ELL / Tier 2, then the Tools row. */
  const GKIND = [
    ['stu', /^(introduce|student line|for the class|in this (lesson|problem))/i, 'For the class'],
    ['pt', /^(teaching points?|this shows|key idea|big idea)/i, 'The Essential Point'],
    ['do', /^(how to do it|steps?|do|model it|if stuck)/i, 'Do'],
    ['say', /^(teacher words|say|students say|tell students|say it)/i, 'Say'],
    ['watch', /^(watch for|misconceptions?)/i, 'Watch for'],
    ['acc', /^(ell|tier 2|sped)/i, 'ELL access / Tier 2-3 access']];
  const GMAIN = /^(introduce|teaching point|how to do it|teacher words|watch for)$/i;   // these need no small label
  const GSUB = { 'ell access': 'ELL access', 'tier 2 access': 'Tier 2-3 access', 'tier 2-3 access': 'Tier 2-3 access', 'sped access': 'SPED' };
  const STU_RE = /^\s*(“|")?\s*in this (lesson|problem|part)\b/i;
  function noteKind(t) { const k = GKIND.find(g => g[1].test(t.trim())); return k ? k : ['oth', null, t.trim()]; }
  function shapeHost(el) {
    const top = [], lead = [], tools = [], blocks = [], sup = []; let part = null;
    const blockOf = (kind, label) => { let b = blocks.find(x => x.kind === kind && (kind !== 'oth' || x.label === label));
      if (!b) { b = { kind, label, parts: [] }; blocks.push(b); } return b; };
    [...el.childNodes].forEach(n => {
      if (n.nodeType === 3 && !n.textContent.trim()) return;
      if (n.nodeType === 1 && n.matches('.gph, .gqh, .gbest, .gnopencil')) return top.push(n);     // best tools: first, under the heading (✋ nopencil.js places its strip)
      if (n.nodeType === 1 && n.matches('.gtools')) return tools.push(n);
      if (n.nodeType === 1 && n.matches('.gsupport, .gnopencil')) return sup.push(n);       // Visual / concrete support card, No-pencil way: last (nav.js moves them to Additional supports)
      if (n.nodeType === 1 && n.tagName === 'H4') {
        const t = n.textContent.trim(), k = noteKind(t);
        const sub = k[0] === 'oth' || GMAIN.test(t) || k[2].toLowerCase() === t.toLowerCase() ? '' : (GSUB[t.toLowerCase()] || t);
        part = { sub, nodes: [] }; blockOf(k[0], k[2]).parts.push(part); return;
      }
      if (part) return part.nodes.push(n);
      // a student-facing line before any heading still goes first
      if (STU_RE.test(n.textContent || '')) { part = null; blockOf('stu', 'For the class').parts.push({ sub: '', nodes: [n] }); return; }
      lead.push(n);
    });
    const ORDER_K = ['stu', 'pt', 'do', 'say', 'watch', 'acc', 'oth'];
    blocks.sort((a, b) => ORDER_K.indexOf(a.kind) - ORDER_K.indexOf(b.kind));
    el.textContent = '';
    top.forEach(n => el.appendChild(n));
    const add = b => {
      const d = document.createElement('div'); d.className = 'gblk k-' + b.kind;
      const h = document.createElement('div'); h.className = 'gbh'; h.textContent = b.label; d.appendChild(h);
      b.parts.forEach(pt => {
        const l = document.createElement('div'); l.className = 'gbl';
        if (pt.sub) { const s = document.createElement('b'); s.className = 'gsub'; s.textContent = pt.sub + ': ';
          const f = pt.nodes[0]; if (f && f.nodeType === 1 && f.tagName === 'P') f.insertBefore(s, f.firstChild); else l.appendChild(s); }
        pt.nodes.forEach(n => l.appendChild(n)); d.appendChild(l);
      });
      el.appendChild(d);
    };
    blocks.filter(b => b.kind === 'stu').forEach(add);
    lead.forEach(n => el.appendChild(n));
    blocks.filter(b => b.kind !== 'stu').forEach(add);
    tools.forEach(n => el.appendChild(n));
    sup.forEach(n => el.appendChild(n));
  }
  function shapeNotes(html) {
    const box = document.createElement('div'); box.innerHTML = html;
    [box, ...box.querySelectorAll('*')].filter(e => [...e.children].some(c => c.tagName === 'H4')).forEach(shapeHost);
    return box.innerHTML;
  }
  // the lesson's student line and its key words (English, Arabic script, English-letter transliteration)
  const vocabList = () => (L.vocab || L.keyWords || []).map(v => {
    const isAr = x => /[؀-ۿ]/.test(x || '');
    if (Array.isArray(v)) return isAr(v[1]) ? { en: v[0], ar: v[1], tr: v[2] } : { en: v[0], m: v[1], ar: v[2], tr: v[3] };
    return v && typeof v === 'object' ? { en: v.en || v.w || v.term || v.word, m: v.m || v.meaning, ar: v.ar || v.arabic, tr: v.tr || v.translit } : { en: String(v) };
  }).filter(v => v.en);
  function lessonCard() {
    const si = L.studentIntro || L.student_intro || '', vs = vocabList();
    let h = si ? `<div class="gblk k-stu"><div class="gbh">For the class</div><div class="gbl"><p>${si}</p></div></div>` : '';
    if (vs.length) h += '<div class="gblk k-kw"><div class="gbh">Key words</div><ul class="gkwl">' + vs.map(v =>
      `<li><b class="kwen">${esc(v.en)}</b>` + (v.ar ? `<span class="kwar" lang="ar" dir="rtl">${esc(v.ar)}</span>` : '') +
      (v.tr ? `<i class="kwtr">${esc(v.tr)}</i>` : '') + (v.m ? `<span class="kwm">${esc(v.m)}</span>` : '') + '</li>').join('') + '</ul></div>';
    return h ? `<div class="glesson">${h}</div>` : '';
  }
  // a problem's student-facing line (L.guideIntros per slide, guideProblems[q].intro) goes first when its note lacks one
  const GI = L.guideIntros || [];
  const withIntro = (html, intro) => {
    if (!intro || /<h4>\s*Introduce/i.test(html)) return html;
    const plain = html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' '), it = String(intro).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    return plain.includes(it) ? html : `<h4>Introduce</h4><p>${intro}</p>` + html;
  };
  /* ---------- Best tools (lessons/_kit/handoff/team/BESTTOOLS.md) ----------
     A problem's note may carry <div class="gbest" data-src="best" data-best='[cfg, ...]' data-meta='{key: {name, why}}'>
     (lessons._gd(best=[...])): its 2-3 best tools, ranked best first, each opening pre-loaded with the problem's values.
     The current problem's row goes at the TOP of the guide (side, top or bottom; one guide only). A note with no best
     uses its first 3 built tools ("Tools"). A planned tool (not built yet) is a grey "coming soon" chip: a tap shows what
     it will do and a 💬 button to ask for it (the feedback dialog, with the tool and problem filled in). */
  /* M18 (11 Dec): 16 of the 32 "coming soon" tool names are jobs a built tool already does. Their set-ups are translated here
     so the chip opens that tool with the problem's numbers (map and checks: handoff/tool-demos/SWAPS.md). A set-up the built
     tool cannot show (a side over 10 pegs, a 3-rule Venn, "draw the other half") stays a coming-soon chip. */
  const SWAP = {
    flashdots: c => c.style === 'fingers' ? { k: 'fingers', n: c.n, flash: c.seconds }
      : Object.assign({ k: 'dotcards', n: c.n, flash: c.seconds }, c.style ? { layout: { tenframe: 'frame', random: 'scatter' }[c.style] || c.style } : {}, c.parts ? { parts: c.parts } : {}),
    percentgrid: c => ({ k: 'decimalgrid', grid: 100, shaded: c.shaded }),
    thousandgrid: c => Object.assign({ k: 'decimalgrid', grid: 1000, shaded: c.shaded }, c.shaded2 != null ? { shaded2: c.shaded2 } : {}),
    estimateline: c => { const f = +c.from, t = +c.to; if (!(t > f)) return null;
      const m = c.n === '?' || c.n == null ? (c.at != null ? { at: c.at, show: '?' } : null) : { at: c.n, label: String(c.n) };
      return Object.assign({ k: 'numberline', from: f, to: t, step: (t - f) / (c.ticks === 'none' ? 2 : 10), labels: 'ends' }, m ? { marks: [m] } : {}); },
    // thermometer: the Thermometer tool now (tk/thermometer.js, tools audit 18 Dec), no longer the number line
    ratiotable: c => { const P = Array.isArray(c.pairs) ? c.pairs : [], R = Array.isArray(c.rows) ? c.rows : [];
      if (!P.length || R.length < 2 || !(+P[0][0])) return null; return { k: 'convert', from: R[0], to: R[1], factor: P[0][1] / P[0][0], rows: P.map(p => p[0]) }; },
    // a rectangle with sides up to 10: the geoboard; any other perimeter set-up, or walk: true: Walk the edge (tk/walkedge.js, Tim 18 Dec)
    perimeter: c => { const S = (c.sides || []).map(Number); if (S.length < 3 || !S.every(x => x > 0)) return null;
      if (S.length !== 4 || S[0] !== S[2] || S[1] !== S[3] || Math.max(...S) > 10 || c.unknown != null || c.walk) return Object.assign({}, c, { k: 'walkedge' });
      const a = S[0], b = S[1], u = typeof c.units === 'string' ? c.units : typeof c.unit === 'string' ? c.unit : null;
      return Object.assign({ k: 'geoboard', shapes: [[[0, 0], [a, 0], [a, b], [0, b]]], show: c.show === 'both' ? ['perimeter', 'area'] : ['perimeter'] }, u ? { unit: u } : {}); },
    // one rule: the Sorter (rule / not rule); 2 or 3 rules or a 2 × 2 grid: Sort circles (tk/sortcircles.js, Tim 17 Dec)
    venn: c => { const R = c.rules || []; if (!Array.isArray(c.items) || !R.length) return null;
      return R.length === 1 ? { k: 'sorter', items: c.items, groups: [R[0], 'not ' + R[0]] } : R.length <= 3 ? { k: 'sortcircles', rules: R, items: c.items, type: c.type } : null; },
    // timeline: the Time line tool now (tk/timeline.js, tools audit 18 Dec), no longer the Clock
    // a total up to 100: the counters share mat; bigger totals and "find the whole": Fraction of an amount (tk/fracamount.js, Tim 18 Dec)
    fractionofset: c => !(+c.den >= 2) ? null : +c.total > 0 && +c.total <= 100 && c.unknown !== 'whole' ? { k: 'sharemat', total: +c.total, groups: +c.den, mode: 'share' } : Object.assign({}, c, { k: 'fracamount' }),
    nets: c => c.shape ? { k: 'shapes3d', shape: c.shape, show: ['net'] } : null,
    // rods alone: cube towers; rods with a train to match: Number rods (tk/rodtrain.js, Tim 18 Dec)
    numrods: c => !Array.isArray(c.rods) ? null : Array.isArray(c.trains) && c.trains.length ? Object.assign({}, c, { k: 'rodtrain' }) : { k: 'cube', towers: c.rods },
    // symmetry: the Symmetry tool now (tk/symmetry.js, tools audit 18 Dec), no longer 2D shapes with its overlay
  };
  const toolSwap = c => { if (!c || TOOLS[c.k] || !SWAP[c.k]) return c; let o = null; try { o = SWAP[c.k](c); } catch (e) { o = null; }
    if (!o || !TOOLS[o.k]) return c; if (c.label) o.label = c.label; o.swapped = c.k; return o; };
  /* The problem's picture is a circle cut into parts (a pie): the fraction tools open as circles too (Tim's feedback #7,
     18 Dec: "the fraction bar tool for this problem does not have circles"). The picture is found from the problem's own
     box on the slide or sheet: the nearest box around its [data-q] marker that holds a picture and no other problem.
     A pie = an svg path with an arc (" A ") and a circle. Only for the Guide of the problem on screen (not Whole guide). */
  function picIsPie(key) {
    if (!key) return false;
    return [...document.querySelectorAll(`[data-q="${CSS.escape(key)}"]`)].some(m => {
      for (let n = m.parentElement; n && n !== document.body; n = n.parentElement) {
        if ([...n.querySelectorAll('[data-q]')].some(o => o.dataset.q !== key)) return false;   // another problem shares this box
        const sv = n.querySelector('svg path[d*=" A "]'); if (sv) return !!sv.closest('svg').querySelector('circle');
        if (n.tagName === 'SECTION') return false;
      }
      return false; });
  }
  const pieSwap = c => {
    if (c.k === 'fractionbar' && !c.models && !(c.bars > 1) && TOOLS.fractioncircles) return Object.assign({ k: 'fractioncircles', den: c.den, shaded: c.shaded != null ? c.shaded : 0 }, c.label ? { label: c.label } : {}, { swapped: 'fractionbar' });
    if (c.k === 'partition' && (!c.shape || c.shape === 'rectangle')) return Object.assign({}, c, { shape: 'circle' });
    return c; };
  /* Tools taken off by the tool check (Tim, 25 Dec: a tool whose Show me does not end on the problem's answer comes off the
     lesson until it does). The list is toolsoff.js, written by lessons/_kit/tool_check.js: {lesson: {mark of the row: [places in
     the row, or "r" for the Rounding tool the player adds]}}. The mark is made from the row's own set-ups, so a row that is
     changed is no longer on the list. */
  const SLUG = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || '';
  const rowMark = t => { let h = 5381; for (let i = 0; i < t.length; i++) h = ((h * 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
  const bestOff = el => { const o = (window.AwsajToolsOff || {})[SLUG]; return (o && o[rowMark(el.dataset.best || '')]) || []; };
  // the same tool twice in a row: the second goes when only its look is different (the tool has a button for that); two set-ups
  // for two numbers or two parts of the problem both stay, and a small line under the name says which is which
  const LOOK = { show: 1, digital: 1, hands: 1, layout: 1, items: 1, color: 1, colors: 1, label: 1, frames: 1 }, TELL = new WeakMap();
  const tells = c => { const n = x => x == null || x === '' || typeof x === 'object' ? '' : typeof x === 'number' ? x.toLocaleString('en-US', { maximumFractionDigits: 6 }) : String(x), l = x => (Array.isArray(x) && x.length && x.every(y => typeof y !== 'object') ? x : null), op = { '-': '−', '+': '+', x: '×', '*': '×', '/': '÷' };
    const sum = a => (a.length > 2 && a.every(x => x === a[0]) ? a.length + ' × ' + a[0] : a.join(' + '));
    const p = l(c.parts), two = (a, o, b) => n(a) && (n(b) && o !== 'show' ? n(a) + ' ' + (op[o] || o || '+') + ' ' + n(b) : n(a));
    return c.k === 'bundles' ? n((+c.tens || 0) * 10 + (+c.ones || 0)) : c.k === 'fractionbar' && c.den ? (c.shaded != null ? c.shaded : 1) + '/' + c.den : c.k === 'decimalgrid' && typeof c.shaded === 'number' ? n(c.shaded / (c.grid || 100))
      : n(c.digits) || (c.a != null && c.k !== 'matchline' ? two(c.a, c.op, c.b) : '') || (c.count != null ? n(c.count) + (c.count2 ? ' and ' + n(c.count2) : '') : '')
      || (p ? p.join(' + ') + (n(c.whole) ? ' = ' + n(c.whole) : '') : '') || (c.groups && c.each ? n(c.groups) + ' groups of ' + n(c.each) : '') || (c.rows && c.cols && typeof c.rows === 'number' ? c.rows + ' × ' + c.cols : '') || n(c.time)
      || (c.k === 'coins' ? [l(c.bills) && 'QR ' + sum(c.bills), l(c.coins) && sum(c.coins) + ' dh'].filter(Boolean).join(', ') : '') || (l(c.towers) ? c.towers.join(' and ') : '')
      || (c.k === 'numberline' && c.from != null ? l((c.jumps || [])[0]) ? n(c.jumps[0][0]) + ' to ' + n(c.jumps[c.jumps.length - 1][1]) : n(c.from) + ' to ' + n(c.to) : '') || (c.k === 'countingstick' && c.step ? 'in ' + n(c.step) + 's' : '') || (c.k === 'jug' && n(c.value) ? n(c.value) + ' ' + String(c.unit || '').replace(/^ml$/, 'mL') : '') || (c.k === 'turns' && typeof c.turn === 'string' ? c.turn + ', ' + (c.dir || '') : '') || n(c.n) || n(c.col) || n(c.total) || ''; };
  const twice = (list, max) => { const on = list.slice(0, max), key = c => JSON.stringify(Object.keys(c).filter(k => !LOOK[k]).sort().map(k => [k, c[k]]));
    const keep = on.filter((c, i) => !on.some((d, j) => j < i && d.k === c.k && key(d) === key(c)));
    keep.forEach(c => { const S = keep.filter(d => d.k === c.k); if (S.length < 2) return; const T = S.map(tells); S.forEach((d, i) => { if (!d.label) TELL.set(d, T.every(Boolean) && new Set(T).size === T.length ? T[i] : (i + 1) + ' of ' + S.length); }); });
    return keep; };
  // all: also the tools that are off, and at = each tool's place in the row (for the check)
  const bestParse = (el, all) => { let list = [], meta = {}, rd = null; const at = new Map(), as = (n, c) => at.set(n, at.get(c)) && n; try { list = JSON.parse(el.dataset.best || '[]'); } catch (e) { }
    try { meta = JSON.parse(el.dataset.meta || '{}') || {}; } catch (e) { }
    list = Array.isArray(list) ? list.filter((c, i) => c && typeof c.k === 'string' && at.set(c, i)).map(c => as(toolSwap(c), c)) : [];
    if (!guideWhole && el.closest('#guideBody, #guide') && list.some(c => c.k === 'fractionbar' || c.k === 'partition')) {
      const cp = currentProblem(); if (cp && picIsPie(cp.key)) list = list.map(c => as(pieSwap(c), c)); }
    // a rounding or an estimating problem: the Rounding tool first (Tim 22 Dec), when it can work through this very problem
    // (tk/rounding.js reads the numbers on screen and its answer is the lesson's). It reads the screen, so nothing is saved
    // in the lessons; a number line stays in the row, the last of more than three tools goes
    if (!guideWhole && !el.closest('.gsupport') && !el.classList.contains('gstool') && TOOLS.rounding && !list.some(c => c.k === 'rounding') && window.AwsajRounding && (rd = window.AwsajRounding.setup(el))) {
      at.set(rd, 'r'); list = [rd].concat(list); if (list.length > 3) { let i = list.length - 1; if (list[i].k === 'numberline' && list.filter(c => c.k === 'numberline').length === 1) i--; list.splice(i, 1); } list = list.slice(0, 3); meta = Object.assign({ rounding: { name: 'Rounding' } }, meta); }
    // a swapped chip that repeats a tool already in the row adds nothing
    list = list.filter((c, i) => !c.swapped || !list.some((d, j) => j !== i && d.k === c.k && (!d.swapped || j < i)));
    if (all) return { list, meta, src: el.dataset.src || 'best', at: list.map(c => at.get(c)) };
    const off = bestOff(el); if (off.length) list = list.slice(0, 3).filter(c => !off.includes(at.get(c)));   // (the first 3 are the ones shown and checked)
    list = twice(list, el.classList.contains('gstool') ? 2 : 3);
    return { list, meta, src: el.dataset.src || 'best' }; };
  // the button names the TOOL (its catalogue name); a set-up label (cfg.label, e.g. "Lunch things: apple, drink") is only
  // the small line under it (Tim, 27 Nov: a label shown as the tool's name)
  const bestName = (cfg, meta) => { const t = TOOLS[cfg.k]; return t ? t[0] : (meta[cfg.k] && meta[cfg.k].name) || cfg.k; };
  function bestPop(el, cfg, m) {
    const old = el.querySelector('.gbpop'); if (old) { old.remove(); if (old.dataset.k === cfg.k) return; }
    const p = document.createElement('div'); p.className = 'gbpop'; p.dataset.k = cfg.k;
    const h = document.createElement('b'); h.textContent = (m.name || cfg.k) + ': coming soon'; p.appendChild(h);
    const t = document.createElement('p'); t.textContent = m.why || 'This tool is planned and not built yet.'; p.appendChild(t);
    const fb = window.AwsajPlayer && window.AwsajPlayer.feedback;
    if (fb) { const f = document.createElement('button'); f.type = 'button'; f.className = 'gbfb'; f.innerHTML = LUW('message-square', 'We need this tool (feedback)');
      f.onclick = () => fb({ type: 'tool', planned: true, tool: { k: cfg.k, cfg: Object.assign({}, cfg), q: currentProblem() }, title: (m.name || cfg.k) + ' (planned, not built yet)' }); p.appendChild(f); }
    const x = document.createElement('button'); x.type = 'button'; x.className = 'gbx'; x.textContent = 'Close'; x.onclick = () => p.remove(); p.appendChild(x);
    el.appendChild(p);
  }
  // the same row inside the Visual / concrete support card: <div class="gstool" data-role="concrete"|"visual" ...>, the
  // tool that matches the hands-on way or the picture way (lessons._gd(support=dict(concrete_tool=..., visual_tool=...)))
  function bestFill(el, label) {          // (re)build one row's buttons from its data
    const { list, meta, src } = bestParse(el), sup = el.classList.contains('gstool'); el._lbl = label;
    el.textContent = ''; if (!sup) el.dataset.src = src;
    const h = document.createElement('div'); h.className = 'gbh2';
    h.textContent = sup ? (el.dataset.role === 'visual' ? '👁 Visual tool' : '✋ Concrete tool') : (src === 'best' ? '★ Best tools for this problem' : 'Tools for this problem') + (label ? ' · ' + label : '');   // M18: the row says what it is
    el.appendChild(h);
    const row = document.createElement('div'); row.className = 'gbrow'; el.appendChild(row);
    list.slice(0, sup ? 2 : 3).forEach((cfg, i) => {
      const t = TOOLS[cfg.k], m = meta[cfg.k] || {}, b = document.createElement('button');
      b.type = 'button'; b.className = 'gbb' + (t ? '' : ' planned'); b.dataset.k = cfg.k; b._cfg = cfg;
      if (!sup) { const n = document.createElement('span'); n.className = 'gbn'; n.textContent = i + 1; b.appendChild(n); }
      const s = document.createElement('span'); s.className = 'gbt'; s.textContent = bestName(cfg, meta); b.appendChild(s);
      if (cfg.label && cfg.label !== s.textContent) { const l = document.createElement('small'); l.className = 'gbsub'; l.textContent = cfg.label; s.appendChild(l); }
      else if (TELL.has(cfg)) { const l = document.createElement('small'); l.className = 'gbsub gbtell'; l.textContent = TELL.get(cfg); s.appendChild(l); }
      if (t) { b.title = 'Open it with this problem' + (cfg.label ? ': ' + cfg.label : ''); b.onclick = () => t[1](cfg); }
      else {
        b.setAttribute('aria-label', bestName(cfg, meta) + ' (coming soon: not built yet)'); b.title = 'Coming soon' + (m.why ? ': ' + m.why : '');
        const c = document.createElement('span'); c.className = 'gbs'; c.textContent = 'coming soon'; b.appendChild(c);
        b.onclick = e => { e.stopPropagation(); bestPop(el, cfg, m); };
      }
      row.appendChild(b);
    });
  }
  // side guide: first in the guide body; guide at the top or bottom (a band of columns): its own strip above the columns
  function bestTop() {                    // the current problem's row, first in the guide
    const gb = $('guideBody'); if (!gb) return;
    const band = /\bgpos-(top|bottom)\b/.test(document.body.className), box = band ? $('guide') : gb;
    const put = el => box.insertBefore(el, band ? gb : gb.firstChild);
    document.querySelectorAll('#guide > .gbest-top[data-copy], #guideBody > .gbest-top[data-copy]').forEach(x => x.remove());
    const mine = document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top');
    if (mine) { if (mine.parentElement !== box) put(mine); try { window.AwsajStems && window.AwsajStems.chip && window.AwsajStems.chip(); } catch (e) { } return; }      // a one-problem note: its own row is already on top
    if (guideWhole) return;
    const th = gb.querySelector('.gthis'); if (!th) return;
    const qs = [...th.querySelectorAll('.gq')];
    let host = th, label = '';
    if (qs.length > 1) {                  // several problems on the slide: the picked one (each keeps its own row too)
      host = th.querySelector('.gq.gpick'); if (!host) return;
      label = ((host.querySelector('.gqh') || {}).textContent || '').replace('💬', '').trim();
    } else if (qs.length === 1) host = qs[0];
    const out = x => !x.closest('.gsupport');
    const own = [...host.querySelectorAll('.gbest')].find(out);
    let el;
    if (own && qs.length <= 1) el = own;
    else if (own) { el = document.createElement('div'); el.className = 'gbest'; el.dataset.best = own.dataset.best; el.dataset.src = own.dataset.src || 'best';
      if (own.dataset.meta) el.dataset.meta = own.dataset.meta; el.dataset.copy = '1'; }
    else {
      // no tools: the row still comes when the problem has a Class echo script (its button is the row's chip, Tim 14 Dec)
      const S = window.AwsajStems, echo = !!(S && S.hasScript && S.hasScript()), al = !!(window.AwsajAlways && window.AwsajAlways.any());      // al: the Column method and the Area model are always there (tk/always.js)
      const g = [...host.querySelectorAll('.gtools')].find(out); if (!g && !echo && !al) return;
      let l = []; try { l = JSON.parse((g && g.dataset.tools) || '[]'); } catch (e) { }
      l = (Array.isArray(l) ? l : []).map(toolSwap).filter(c => c && TOOLS[c.k]).slice(0, 3); if (!l.length && !echo && !al) return;
      el = document.createElement('div'); el.className = 'gbest'; el.dataset.src = 'tools'; el.dataset.best = JSON.stringify(l); el.dataset.copy = '1';
    }
    el.classList.add('gbest-top'); bestFill(el, label); put(el);
    npChip(el, host);
    try { window.AwsajStems && window.AwsajStems.chip && window.AwsajStems.chip(); } catch (e) { }     // Class echo: tool 4
  }
  // the problem has a ✋ No-pencil way: a small chip on its best-tools top row opens it in Additional supports (Tim, 28 Nov)
  function npChip(el, host) {
    const old = el.querySelector('.gbnp'); if (old) old.remove();
    const np = host && (host.querySelector('.gnopencil, .gsi-np') || [...host.querySelectorAll('.gbh, .gsub, h4')].some(x => /no.?pencil|no writing/i.test(x.textContent)));
    if (!np) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'gbnp'; b.dataset.si = 'np';
    b.textContent = '✋ No writing access'; b.title = 'Open No writing access in Additional supports';
    b.onclick = e => { e.stopPropagation(); const N = window.AwsajNav; if (N && N.openSupport) N.openSupport(host, 'np'); };
    (el.querySelector('.gbrow') || el).appendChild(b);
  }
  // the tools that are off for the problem on screen: [{ k, was, name }]. Their old set-ups are not used from anywhere else either
  // (the extra tools after Class echo: guide3.js; the tools menu: tk.js setupFor)
  const offNow = () => { const el = document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top'), off = el ? bestOff(el) : []; if (!off.length) return [];
    let raw = []; try { raw = JSON.parse(el.dataset.best); } catch (e) { } const B = bestParse(el, true);
    return B.list.map((c, i) => ({ c, at: B.at[i] })).filter(x => off.includes(x.at)).map(x => ({ k: x.c.k, was: (raw[x.at] || x.c).k, name: bestName(x.c, B.meta) })); };
  // the other tools of the teacher notes, that join the row after Class echo (guide3.js): each has its own mark, made from its
  // set-up, in the list of the row it joins (so a problem that moves to another place in the lesson keeps its marks). AWSAJ_ALL_TOOLS: the tool check looks at every one of them
  const extraMark = cfg => 'x' + rowMark(JSON.stringify(cfg || {}));
  const extraOff = cfg => { if (!cfg || window.AWSAJ_ALL_TOOLS) return false; const el = document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top'), off = el ? bestOff(el) : []; return off.includes(extraMark(cfg)); };
  Object.assign(window.AwsajPlayer, { bestFill, bestParse, bestOff, offNow, rowMark, toolSwap, extraMark, extraOff });
  // the list can arrive after the guide is drawn: the rows it names are drawn again
  if (PLAYER_DIR && !window.AwsajToolsOff) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'toolsoff.js'; document.head.appendChild(sc);
    sc.onload = () => { let n = 0; document.querySelectorAll('.gbest').forEach(el => { if (el.querySelector('.gbrow') && bestOff(el).length) { bestFill(el, el._lbl); n++; } }); if (n) try { window.AwsajStems.chip(); } catch (e) { } if (n) try { window.AwsajGuide3.sched(); } catch (e) { } }; }
  // the tool kit came after the lesson (tk/later.js): the Rounding tool can now join the best tools row of a rounding problem
  window.addEventListener('awsaj:tools', () => { try {
    if (window.AwsajAlways && window.AwsajAlways.any() && $('guide').classList.contains('open')) { const gb = $('guideBody'), at = gb ? gb.scrollTop : 0; renderGuide(); if (gb) gb.scrollTop = at; return; }
    const R = window.AwsajRounding; if (!R || !TOOLS.rounding || ![...document.querySelectorAll('#guide .gbest')].some(el => bestParse(el).list.some(c => c.k === 'rounding') && !el.querySelector('.gbb[data-k="rounding"]'))) return;
    const gb = $('guideBody'), at = gb ? gb.scrollTop : 0; renderGuide(); if (gb) gb.scrollTop = at;
  } catch (e) { console.error(e); } });
  function renderGuide() {
    if (!$('guide').classList.contains('open')) return;
    const link = L.guideUrl ? ` <a href="${L.guideUrl}" target="_blank" rel="noopener">Open the Guide D PDF ↗</a>` : '';
    const btn = `<button id="gWhole" class="gw">${guideWhole ? LUW('chevron-left', 'Back to this slide') : LUW('book-open', 'Whole guide')}</button>`;
    let html = '';
    if (guideWhole) {
      $('guideTitle').textContent = 'Guide D · whole lesson';
      html = lessonCard() + ORDER.filter(k => G[k]).map(k => `<div class="gpart"><div class="gph">${PART[k] || k}</div>${G[k]}</div>`).join('');
    } else if (mode === 'sheet' && sheetQ && GP[sheetQ.q]) {
      const gq = GP[sheetQ.q];
      $('guideTitle').textContent = 'Guide D · Sheet page ' + (sheetQ.p + 1) + ' · ' + gq.label;
      if (gq.sec === 'Learn') html += lessonCard();
      if (gq.html || gq.intro) html += `<div class="gthis"><div class="gph">This problem: ${gq.label}</div>${withIntro(gq.html || '', gq.intro)}</div>`;
      if (G[gq.sec]) html += `<div class="gpart"><div class="gph">This part of the lesson: ${gq.sec}</div>${G[gq.sec]}</div>`;
      if (G.Sheet) html += `<div class="gpart"><div class="gph">Student sheet</div>${G.Sheet}</div>`;
    } else if (mode === 'sheet') {
      $('guideTitle').textContent = 'Guide D · Student sheet';
      html = lessonCard() + (G.Sheet || '') + (G.Title ? `<div class="gpart"><div class="gph">Lesson snapshot</div>${G.Title}</div>` : '');
    } else {
      const sec = secOf(cur), mine = withIntro(GS[cur] || '', GI[cur]);
      $('guideTitle').textContent = 'Guide D · ' + (sec === 'Title' ? 'Lesson snapshot' : sec + ' · slide ' + (cur + 1));
      if (sec === 'Title' || sec === 'Learn') html += lessonCard();
      if (mine) html += `<div class="gthis"><div class="gph">This problem</div>${mine}</div>`;
      if (G[sec]) html += `<div class="gpart"><div class="gph">${sec === 'Title' ? 'Lesson snapshot' : 'This part of the lesson: ' + sec}</div>${G[sec]}</div>`;
    }
    // key teacher wording (anything in curly quotes) stands out in bold
    html = html.replace(/“([^”<]{2,300})”/g, '<b class="kw">“$1”</b>');
    html = shapeNotes(html);
    document.querySelectorAll('#guide > .gbest-top').forEach(x => x.remove());   // the last problem's best tools strip (guide top / bottom)
    $('guideBody').innerHTML = btn + (html || '<p>No Guide D notes for this slide.</p>');
    // this problem's tools: each button opens the tool already set up with the problem's numbers
    $('guideBody').querySelectorAll('.gtools').forEach(box => {
      let list = []; try { list = JSON.parse(box.dataset.tools || '[]'); } catch (e) { }
      box.innerHTML = '<span class="gtl">Tools:</span>';
      list.map(toolSwap).forEach(cfg => {      // (a set-up of a tool with a new name opens the tool that does it now: percentgrid, venn, perimeter ...)
        const T = (window.AwsajPlayer || {}).TOOLS || {}, t = T[cfg.k], b = document.createElement('button');
        b.className = 'gtb'; b.textContent = t ? t[0] : cfg.k;          // the tool's name; its set-up label as a small line
        if (cfg.label && cfg.label !== b.textContent) { const l = document.createElement('small'); l.className = 'gbsub'; l.textContent = cfg.label; b.appendChild(l); b.title = cfg.label; }
        b._cfg = cfg;                            // (the tool check and guide3.js joinTools read a button's set-up)
        if (t) b.onclick = () => t[1](cfg); else { b.disabled = true; b.title = 'Coming soon'; }
        box.appendChild(b);
      });
    });
    $('guideBody').querySelectorAll('.gbest, .gstool').forEach(el => bestFill(el));   // best tools rows (bestTop puts one on top) + support card tools
    $('gWhole').onclick = () => { guideWhole = !guideWhole; renderGuide(); $('guideBody').scrollTop = 0; };
    applyGuidePick(false);
    try { fbGuideMarks(); } catch (e) { }                 // 💬 on each problem's heading
    $('guideSrc').innerHTML = (L.guideSrc || '') + link;
    if (!guideWhole && mode !== 'sheet') introOnce();
    g3();                                 // SAY, ASK, LOOK FOR + folded More help (guide3.js)
  }
  /* Re-audit 23 Dec (S09, option A "Show it once per lesson"): the lesson's "For the class" line ("In this lesson we will ...",
     L.studentIntro) came back on the title slide twice (the lesson box and This problem), on the Learn slide, and in the notes
     of other slides. It shows on the first slide where it appears, once (the first copy, the lesson box on the title slide);
     every other copy of the same words is left out of the Guide (a This problem block left with nothing in it goes too).
     The whole guide and the sheet view keep everything. */
  const normT = t => String(t || '').replace(/<[^>]+>/g, ' ').replace(/^\s*(?:students|for the class)\s*:?\s*/i, '').replace(/[^a-z0-9]+/gi, ' ').trim().toLowerCase();
  let introAt = null;
  function introFirst(si) {
    if (introAt != null) return introAt;
    const has = i => ['Title', 'Learn'].includes(secOf(i)) || normT(GI[i]).includes(si) || normT(GS[i]).includes(si) || normT((L.notes || [])[i]).includes(si);
    introAt = slides.findIndex((_, i) => has(i));
    return introAt;
  }
  function introOnce() {
    const si = normT(L.studentIntro || L.student_intro); if (!si) return;
    const body = $('guideBody'), keep = cur === introFirst(si);
    const same = e => { const c = e.cloneNode(true); c.querySelectorAll('.tws-stuh, .gbh, .gsub').forEach(x => x.remove()); return normT(c.textContent) === si; };
    const hits = [...body.querySelectorAll('.gblk.k-stu, .tws-stu, .gbl > p, .gblk > p')].filter(e => !hitIn(e) && same(e));
    function hitIn(e) { const a = e.parentElement && e.parentElement.closest('.gblk.k-stu, .tws-stu'); return !!(a && body.contains(a) && same(a)); }
    hits.forEach((e, k) => {
      if (keep && k === 0) return;
      // a lone line inside a "For the class" block: the whole block goes
      const blk = e.closest('.gblk.k-stu') || e.closest('.gblk');
      const gone = blk && blk !== e && blk.contains(e) && same(blk) ? blk : e;
      const th = gone.closest('.gthis'); gone.remove();
      // an "Introduce" heading left with nothing under it goes too
      if (th) { th.querySelectorAll('h4').forEach(h => { if (/^\s*introduce\s*$/i.test(h.textContent) && (!h.nextElementSibling || /^H4$/.test(h.nextElementSibling.tagName))) h.remove(); });
        const rest = th.cloneNode(true); rest.querySelectorAll('.gph').forEach(x => x.remove());
        if (!normT(rest.textContent)) th.remove(); }
    });
  }
  function toggleGuide(on) {
    const g = $('guide'); const open = on === undefined ? !g.classList.contains('open') : on;
    g.classList.toggle('open', open); document.body.classList.toggle('guideopen', open); store('guideOpen', open); fit(); renderGuide();
    window.dispatchEvent(new Event('resize'));
  }
  $('guideBtn').onclick = () => toggleGuide(); $('guideX').onclick = () => toggleGuide(false);
  document.querySelectorAll('#guide .gpos button').forEach(b => b.onclick = () => setGuidePos(b.dataset.p));
  if (!Object.keys(G).length && !GS.some(Boolean)) $('guideBtn').style.display = 'none';

  /* ---------- Extra Practice (the problems that did not fit on the sheet) ----------
     L.extra is the Extra Practice sheet (extra.pdf). On the slides the button goes to the Extra Practice slides at the end
     (press it again to go back); in the student sheet view it opens the Extra Practice sheet in a new tab. */
  const XP0 = slides.findIndex(sl => /Extra Practice/i.test((sl.querySelector('.bar') || {}).textContent || ''));
  let xpBack = null;
  if (L.extra || XP0 >= 0) $('xpBtn').hidden = false;
  function extraPractice() {
    if ($('xpBtn').hidden) return;
    // the sheet view: its Extra Practice pages follow the sheet's (Tim, 15 Dec), so it scrolls to them
    if (mode === 'sheet' && xpPage0 >= 0 && sheetPages[xpPage0]) { const m = SMAP.find(x => x.p === xpPage0); if (m) focusSheet(m); scrollToPage(xpPage0); return; }
    if (mode === 'sheet' || XP0 < 0) {
      if (L.extra) window.open(L.extra, '_blank', 'noopener'); else { setMode('slides'); show(XP0); }
      return;
    }
    if (cur >= XP0) { show(xpBack != null ? xpBack : 0); xpBack = null; }
    else { xpBack = cur; show(XP0); toast('Extra Practice: for early finishers or another day.'); }
  }
  $('xpBtn').onclick = extraPractice;

  /* ---------- feedback (lessons/_kit/TRACKER_FEEDBACK.md) ----------
     💬 everywhere sends one note to the tracker (POST TRACKER/api/feedback). The dialog's scope switch says what it is about:
       problem  a problem (the guide card's 💬, the sheet's 💬 by each problem number, or the bottom bar's 💬)
       tool     a tool: a tool window's 💬 (floating or side by side), the 💬 chip on pieces on the slide (counters, ten
                frames, rods, cubes, place value), the 💬 shown while a magic pen is on, a planned tool's "We need this tool"
       slide    this slide, or this page of the student sheet
       general  the site and the lesson player overall
     Each note: { type, lesson, grade, title, problem, problemLabel, problemText, tool, toolCfg, toolState, view, slide,
       section, page, tags, text, note, kind, name, teacher, teacherId, at, url, ua, device, version, cid }.
     kind / section / note keep the old meaning (tags joined, section · problem, note + context lines) so a tracker that
     only stores the first columns still gets everything. A note that cannot be sent waits in this browser
     (localStorage awsaj_feedback_queue) and is sent on the next load, every 3 minutes, and when the network comes back. */
  const QKEY = 'awsaj_feedback_queue', Q_MAX = 500, FB_DATE = '2026-11-27';
  const queue = () => { try { const q = JSON.parse(localStorage.getItem(QKEY) || '[]'); return Array.isArray(q) ? q : []; } catch (e) { return []; } };
  const setQueue = q => { let ok = true; try { localStorage.setItem(QKEY, JSON.stringify(q.slice(-Q_MAX))); } catch (e) { ok = false; } updateFbCount(); return ok; };   // false: this browser keeps nothing
  const qid = x => x.cid || (x.at + '|' + x.note), sending = new Set();   // sending: notes on their way now, so flush() leaves them alone
  function trkAuth() { try { return JSON.parse(localStorage.getItem('awsaj_trk') || 'null') || {}; } catch (e) { return {}; } }
  function where() {
    if (mode === 'sheet') { const p = visiblePage(); return { view: 'sheet', page: p + 1, label: `Student sheet · page ${p + 1} of ${sheetPages.length || '?'}` }; }
    return { view: 'slide', slide: cur + 1, section: secOf(cur), label: `Slide ${cur + 1} of ${slides.length} · ${secOf(cur)}` };
  }
  // the player's version: its date and a short hash of player.js (read once, from the browser cache)
  let fbVer = 'player ' + FB_DATE;
  const fbVerLoad = () => { if (fbVerLoad.done || !HERE) return; fbVerLoad.done = true;
    fetch(HERE, { cache: 'force-cache' }).then(r => r.ok ? r.text() : '').then(t => { if (!t) return; let h = 0x811c9dc5;
      for (let i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 16777619); } fbVer = 'player ' + FB_DATE + ' #' + (h >>> 0).toString(16).padStart(8, '0'); }).catch(() => { }); };
  // browser, system and the kind of screen (board / laptop / tablet), short
  function uaShort() {
    const u = navigator.userAgent || '', b = u.match(/(Edg|OPR|Firefox|Chrome|Version)\/(\d+)/) || [];
    const name = ({ Edg: 'Edge', OPR: 'Opera', Version: 'Safari' })[b[1]] || b[1] || 'browser';
    const os = /Windows/.test(u) ? 'Windows' : /CrOS/.test(u) ? 'ChromeOS' : /Android/.test(u) ? 'Android' : /iPhone|iPad/.test(u) ? 'iOS' : /Mac/.test(u) ? 'Mac' : /Linux/.test(u) ? 'Linux' : '?';
    const touch = (navigator.maxTouchPoints || 0) > 0, sw = screen.width, sh = screen.height, big = Math.max(sw, sh);
    const device = touch && big >= 1800 ? 'board' : touch && big < 1100 ? 'tablet/phone' : touch ? 'touch laptop' : big >= 1800 ? 'desktop' : 'laptop';
    return { ua: `${name} ${b[2] || ''} · ${os} · ${device} · screen ${sw}x${sh} · window ${innerWidth}x${innerHeight}`.replace(/\s+/g, ' '), device };
  }
// the tracker refuses any field named student, name, id or score (HANDOFF_STREAMS 4.5): the typed name travels as
  // 'teacher', and tool values as JSON text
  // the tracker takes a note of 8,000 letters at most. no: how many times it refused this note; after 5 it is kept here and not sent again
  const wire = it => { const o = Object.assign({}, it); delete o.no; o.note = String(o.note || '').slice(0, 8000); if (o.name && !o.teacher) o.teacher = o.name; delete o.name;
    ['toolCfg', 'toolState'].forEach(k => { if (o[k] != null && typeof o[k] !== 'string') o[k] = JSON.stringify(o[k]); }); return o; };
  async function sendOne(item) {
    const a = trkAuth(); const h = { 'content-type': 'application/json' };
    if (a.token) h.authorization = 'Bearer ' + a.token;
    const body = JSON.stringify(wire(item)), stop = new AbortController(), tm = setTimeout(() => stop.abort(), 20000); // no answer in 20 s (a slow line) counts as not sent; keepalive: the send goes on when the page closes
    const r = await fetch(TRACKER + '/api/feedback', { method: 'POST', headers: h, body, signal: stop.signal, keepalive: body.length < 20000 }).finally(() => clearTimeout(tm));
    if (!r.ok) { const e = new Error('tracker ' + r.status); e.status = r.status; throw e; }
  }
  // send what is waiting, oldest first; stop at the first "not set up / not reachable" (404, 5xx, offline), so the tracker
  // is asked once and not once per note. A note the tracker refuses (400) stays, and the rest still go.
  const refused = e => e.status === 400 || e.status === 413 || e.status === 422, waiting = () => queue().filter(x => !(x.no >= 5));
  let flushing = false;
  async function flush() {
    if (flushing) return; const q = waiting().filter(x => !sending.has(qid(x))); if (!q.length) return;
    flushing = true; const left = []; let stop = false;
    try {
      for (const it of q) {
        if (stop) { left.push(it); continue; }
        try { await sendOne(it); } catch (e) { left.push(it); if (refused(e)) it.no = (it.no || 0) + 1; else stop = true; }
      }
    } finally {
      const was = new Set(q.map(qid));
      setQueue(left.concat(queue().filter(x => !was.has(qid(x)))));      // keep notes added while this ran
      flushing = false;
    }
  }
  function updateFbCount() {
    const n = waiting().length, ct = $('fbCt'); if (!ct) return;
    ct.innerHTML = n ? `<span class="badge-ct" title="${n} feedback note${n === 1 ? '' : 's'} waiting on this device, to be sent when you are online">${n}</span>` : '';
  }
  const clip = (s, n) => { s = String(s || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(); n = n || 160; return s.length > n ? s.slice(0, n - 3) + '…' : s; };
  // a problem by its data-q key (the sheet, the guide): { key, label, text }
  function probOf(key) {
    const nv = window.AwsajNav, toc = (nv && nv.toc) || [], g = GP[key] || {}; let it = null;
    toc.forEach(pt => pt.items.forEach(x => { if (!it && x.key === key) it = x; }));
    return { key, label: g.label || (it && it.label) || key, text: clip((it && it.text) || g.intro || '') };
  }
  // the problem on screen now: { key (data-q id), label ("You Do 3"), text (the problem's words) } or null
  function currentProblem() {
    const nv = window.AwsajNav, toc = (nv && nv.toc) || [];
    if (mode === 'sheet') {
      if (!sheetQ) return null;
      const key = sheetQ.q, g = GP[key] || {}; let it = null;
      toc.forEach(pt => pt.items.forEach(x => { if (!it && (x.key === key || x.sheet === sheetQ)) it = x; }));
      return { key, label: g.label || (it && it.label) || key, text: clip((it && it.text) || g.intro || ''), page: sheetQ.p + 1 };
    }
    return slideProblem(pop >= 0 ? pop : pick);
  }
  // problem k (its order on the slide; -1 = the slide's one problem) on the current slide
  function slideProblem(k) {
    const nv = window.AwsajNav, toc = (nv && nv.toc) || [];
    const part = toc.find(pt => pt.slides.includes(cur));
    const it = part && (part.items.find(x => x.slide === cur && x.pick != null && x.pick === k) || (k < 0 || part.items.every(x => x.pick == null) ? part.items.find(x => x.slide === cur) : null));
    if (!it && part) {      // You Do: each problem has its own slide, before the answers slide that the contents name
      const last = part.items.find(x => x.pick != null), on = last ? part.items.filter(x => x.slide === last.slide) : [], own = last ? part.slides.filter(n => n < last.slide) : [];
      const y = own.length === on.length ? on[own.indexOf(cur)] : null;
      if (y) return { key: y.key || '', label: y.label, text: clip(y.text || ((GP[y.key] || {}).intro) || '') };
    }
    if (!it && k >= 0) { const el = probs()[k]; return { key: '', label: secOf(cur) + ' ' + (k + 1), text: clip(el ? el.textContent : '') }; }
    if (!it) return null;
    return { key: it.key || '', label: it.label, text: clip(it.text || ((GP[it.key] || {}).intro) || '') };
  }
  const cfgText = c => { if (!c) return ''; const o = Object.assign({}, c); delete o.k; delete o.label;
    return Object.keys(o).map(k => k + ': ' + (typeof o[k] === 'object' ? JSON.stringify(o[k]) : o[k])).join(' · ').slice(0, 300); };
  // the words of problem P for the screen: the question only, never its answer (nav.js askOf)
  function askText(P) {
    const nv = window.AwsajNav, all = [].concat(...((nv && nv.toc) || []).map(t => t.items)), same = all.filter(x => P && x.key && x.key === P.key), it = same.find(x => x.label === P.label) || (same.length === 1 ? same[0] : null);
    return it && nv.ask ? clip(nv.ask(it)) : (P && P.text) || '';
  }
  const toolName = (k, title) => { const T = TOOLS[k]; return T ? T[0].replace(/^[^A-Za-z0-9(]+/, '').trim() || T[0] : (title || k); };
  // pieces on the slide -> the tool they come from
  const PIECE_TOOL = { red: 'counters', yellow: 'counters', tenframe: 'tenframe', rod: 'rod', cube: 'cube', flat: 'flat',
    p100: 'pv100', p10: 'pv10', p1: 'pv1', pvchart: 'pvchart', gridp: 'grid' };
  function pieceTool(pc) {
    const k = pc.src || PIECE_TOOL[pc.k] || pc.k, last = LAST_TOOL[k] || null;
    const set = (pieces[cur] || []).filter(x => pc.src ? x.src === pc.src : !x.src && PIECE_TOOL[x.k] === PIECE_TOOL[pc.k]);
    const state = { pieces: set.length };
    if (pc.k === 'tenframe') state.filled = set.reduce((s, x) => s + (x.f || []).filter(Boolean).length, 0);
    if (pc.k === 'red' || pc.k === 'yellow') { state.red = set.filter(x => x.k === 'red').length; state.yellow = set.filter(x => x.k === 'yellow').length; }
    if (pc.k === 'pvchart' && pc.cols) state.counters = pc.cols.reduce((o, c, i) => (o[c] = (pc.n && pc.n[i]) || 0, o), {});
    if (pc.k === 'gridp') state.shaded = (pc.sh || []).length;
    return { k, cfg: pc.src && last ? last.cfg : null, q: (pc.src && last && last.q) || currentProblem(), state };
  }
  // the small 💬 ✕ chip on a piece: feedback on its tool, or take the whole set off the slide
  function pieceChip(pc) {
    const c = document.createElement('span'); c.className = 'pcchip';
    c.innerHTML = `<button type="button" class="pcfb" title="Feedback on this tool: tell us what is wrong or what you need" aria-label="Feedback on this tool">${LU('message-square')}<span>Feedback</span></button><button type="button" class="pcr" title="Start again: put these back as they first appeared">${LU('rotate-ccw')}</button><button type="button" class="pcx" title="Take this tool off the slide">${LU('x')}</button>`;
    ['pointerdown', 'pointerup', 'dblclick'].forEach(t => c.addEventListener(t, e => e.stopPropagation()));
    c.querySelector('.pcfb').onclick = e => { e.stopPropagation(); const t = pieceTool(pc); openFb({ type: 'tool', tool: t, title: toolName(t.k) }); };
    c.querySelector('.pcr').onclick = e => { e.stopPropagation();
      pieces[cur] = (pieces[cur] || []).map(x => ((pc.src ? x.src === pc.src : x === pc) && x.o) ? Object.assign(JSON.parse(x.o), { o: x.o }) : x);
      store('pieces', pieces); renderPieces(); };
    c.querySelector('.pcx').onclick = e => { e.stopPropagation();
      pieces[cur] = (pieces[cur] || []).filter(x => pc.src ? x.src !== pc.src : x !== pc); store('pieces', pieces); renderPieces(); };
    return c;
  }
  // the tool open now (for the bottom bar's 💬): a magic pen, the top tool window, or the last pieces on the slide
  function openTool() {
    const M = window.AwsajMagic, mm = M && M.mode && M.mode();
    if (mm) return { tool: { k: 'magic-' + mm, cfg: mm === 'color' ? { color: M.color() } : null, q: currentProblem() }, title: mm === 'color' ? 'Magic color pen' : 'Magic answer pen' };
    const ps = [...document.querySelectorAll('.panel')].filter(p => p.isConnected && p.offsetParent !== null);
    ps.sort((a, b) => (+b.style.zIndex || 0) - (+a.style.zIndex || 0));
    const p = ps[0];
    if (p) { let t = p._tool || { k: p.dataset.tool || p.id.replace(/^p-/, '') };
      if (p._tk && p._tk.summary) { try { t = Object.assign({}, t, { state: p._tk.summary() }); } catch (e) { /* keep what we have */ } }
      return { tool: t, title: (p.querySelector('.pt') || {}).textContent || '' }; }
    const pl = mode === 'slides' && (pieces[cur] || []).slice(-1)[0];
    if (pl) { const t = pieceTool(pl); return { tool: t, title: toolName(t.k) }; }
    return null;
  }
  /* Two groups on every form (Tim, 22 Dec, mockup feedback-check/contextual, option B): "Something wrong?" with the
     problems most likely for THIS surface, then "What works, or an idea" (the same four everywhere). */
  const FB_TAGS = {
    problem: ['Too hard', 'Too easy', 'Wrong answer', 'Confusing wording', 'Picture problem', 'Layout problem'],
    // tool: keep the same as TOOL_FB_TAGS in tk/tk.js (the kit tools' own form when there is no player)
    tool: ["Doesn't do what I wanted", 'Looks wrong (picture or drawing)', "A button doesn't work", 'Too clunky / too many steps',
      'Too small or too big', 'Wrong numbers', 'Need a feature'],
    slide: ['Mistake/error', 'Confusing wording', 'Picture problem', 'Layout problem', 'Too much on it'],
    general: ['Bug', 'Hard to find', 'Slow', 'Other'] };
  const FB_GOOD = ['Love it', 'Students got it', 'Idea to improve', 'Add more like this'];
  // a panel's own "Something wrong?" chips, by the start of its part name (panelfb.js, guide3.js, numfluency.js, stepsfb)
  const FB_PART_TAGS = [
    [/^Steps\b/, ['Picture is missing', 'Picture is wrong', 'A step is wrong', 'Words are confusing', 'Too many steps', 'Class echo is wrong or stuck', 'Answer is wrong']],
    [/^End of lesson/, ['Exit ticket is wrong', 'Homework link is wrong', 'Next lesson is wrong', 'Missing a step']],
    [/^Guide/, ['Say / Ask line is wrong', 'Arabic is wrong', 'Wrong best tool', 'Materials are wrong', 'Too long to read']],
    [/^Support/, ['Arabic is wrong', 'Support does not fit', 'A support is missing', 'Words too hard for ELL', 'Too long']],
    [/^Word card/, ['Arabic is wrong', 'Picture is wrong', 'English meaning is wrong', 'Sound is wrong']],
    [/^Exit ticket corrections/, ['Wrong answer is missing', 'Reteach does not help', 'Picture is wrong', 'Check problem is wrong', 'Print problem']],
    [/^Catch-up/, ['Too long or too short', 'Wrong problems picked', 'Next lesson is wrong']],
    [/^1 or 2 days/, ['Stops in the wrong place', 'Lesson is too long']],
    [/^Assign/, ["Link doesn't work", 'Wrong parts', 'Google or Seesaw problem', 'Missing an option']],
    [/^Standard/, ['Wrong lessons', 'Wrong standard', 'A lesson is missing']],
    [/^Resources/, ['Link is broken', 'Wrong file for this lesson', 'A resource is missing', 'Hard to find what I need']],
    [/^(Print|Contents)/, ['Wrong size', 'Pages cut off', 'Wrong pages', 'Missing a print option', 'Slow']],
    [/^Board/, ['Pen lags', "Can't rub out", 'Pages lost', 'Too small or too big']],
    [/timer/i, ['Time is wrong', 'Sound problem', 'Hard to set up', 'Groups are wrong']],
    [/^Settings/, ["Setting doesn't stay", "Can't find a setting", 'Confusing words', 'Need a setting']],
    [/^Short lesson/, ['Too short or too long', 'Wrong problems picked', 'Homework problem', 'Print problem']],
    [/^No writing/, ["Doesn't help my students", 'Hard to use', 'Buttons too small', 'Missing an option']],
    [/^Number Fluency/, ['Facts too hard or too easy', 'Timer problem', 'Wrong answer', 'Print problem', 'Screen too busy']]];
  function fbBad(s) {
    // a slide with Arabic on it: no Arabic reader checks it first, corrections come through this box (Tim, 26 Dec)
    if (s === 'problem' && document.querySelector(fb && fb.where.view === 'sheet' ? '.wp-pdf' : '#stage section.on .wp-bs')) return ['Arabic is wrong'].concat(FB_TAGS.problem);   // a word problem with Arabic (wordproblem.js)
    if (s === 'slide' && fb && fb.where.view !== 'sheet' && document.querySelector('#stage section.on [lang="ar"]')) return ['Arabic is wrong'].concat(FB_TAGS.slide);
    if (s === 'general' && fb && fb.part) { const m = FB_PART_TAGS.find(x => x[0].test(fb.part)); if (m) return m[1].concat(['Other']); }
    return FB_TAGS[s] || FB_TAGS.general;
  }
  const fbAll = s => fbBad(s).concat(FB_GOOD);
  // the words over the tags and in the empty note, per scope
  const FB_ASK = { tool: 'What is it about? Pick any that fit.', problem: 'What kind? Pick any that fit.', slide: 'What kind? Pick any that fit.', general: 'What kind? Pick any that fit.' };
  const FB_NOTE = "What's wrong, what you like, or an idea to make it better.";
  const FB_HINT = { tool: 'What were you trying to do, and what happened?', problem: FB_NOTE, slide: FB_NOTE, general: FB_NOTE };
  let fb = null;                              // the open dialog: { where, prob, tool, scope, planned, title }
  function fbScope(s, pre) {
    if (!fb) return; fb.scope = s;
    document.querySelectorAll('#fbScope button').forEach(b => b.classList.toggle('on', b.dataset.s === s));
    const P = fb.prob, T = fb.tool, w = fb.where;
    let lab = '', txt = '', tl = '';
    if (s === 'problem') { lab = P ? P.label : ''; txt = P ? askText(P) : ''; }
    else if (s === 'tool') {
      lab = fb.title || (T ? toolName(T.k) : '');
      tl = T && T.cfg && cfgText(T.cfg) ? 'Settings: ' + cfgText(T.cfg) : '';      // the label already names the tool
      txt = T && T.q ? 'Opened for: ' + T.q.label + (T.q.text ? ' · ' + askText(T.q) : '') : '';
    } else if (s === 'slide') lab = w.label;
    else if (fb.part) { lab = fb.part; txt = /^Steps\b/.test(fb.part) && P && P.text ? askText(P) : 'Problems, likes or ideas about this part of the lesson player.'; }
    else { lab = 'The site and the lesson player overall'; txt = 'Ideas, bugs, or anything that is not about one problem or tool.'; }
    $('fbOnLabel').textContent = lab; $('fbOnText').textContent = txt; $('fbOnTool').textContent = tl;
    const sp = w.view === 'sheet' ? 'page' : 'slide';
    $('fbOnSent').textContent = 'Sent with your note: ' + (s === 'tool' && T ? 'this tool' + (T.cfg ? ', its settings' : '') + (T.state ? ', what it shows now' : '') + ', the lesson, the ' + sp + (T.q ? ', the problem' : '')
      : (s === 'problem' ? 'this problem, ' : '') + 'the lesson, the ' + sp) + ' and your device. Only the site owner reads it.';
    $('fbAsk').textContent = FB_ASK[s] || ''; $('fbText').placeholder = FB_HINT[s] || FB_HINT.general;
    $('fbm').dataset.scope = s;
    const keep = pre || [];
    const chip = t => `<button type="button" data-t="${esc(t)}"${keep.includes(t) ? ' class="on"' : ''}>${esc(t === 'Mistake/error' ? 'Mistake / error' : t)}</button>`;
    $('fbTags').innerHTML = `<div class="fbg fbg-bad">Something wrong?</div>` + fbBad(s).map(chip).join('') +
      `<div class="fbg fbg-good">What works, or an idea</div>` + FB_GOOD.map(chip).join('');
  }
  // opt: { type: 'problem' | 'tool' | 'slide' | 'general', problem: { key, label, text }, tool: { k, cfg, q, state }, title, planned }
  function openFb(opt) {
    opt = opt && typeof opt === 'object' && !(opt instanceof Event) ? opt : {};
    fbVerLoad(); fb = { where: where(), planned: !!opt.planned, title: opt.title || '', part: opt.part || '' };   // part: a panel's name (panelfb.js)
    const ot = opt.tool ? { tool: opt.tool, title: opt.title } : openTool();
    fb.tool = ot ? ot.tool : null; if (!opt.tool && ot) fb.title = ot.title;
    fb.prob = opt.problem || (opt.tool && opt.tool.q) || currentProblem();
    const sheet = fb.where.view === 'sheet';
    $('fbWhere').textContent = (L.gradeName || L.grade || '') + ' · ' + (L.title || '') + ' · ' + fb.where.label;
    document.querySelectorAll('#fbScope button').forEach(b => {
      const s = b.dataset.s; b.hidden = (s === 'problem' && !fb.prob) || (s === 'tool' && !fb.tool);
      if (s === 'slide') b.textContent = sheet ? 'This page' : 'This slide';
      if (s === 'general') b.textContent = fb.part || 'General';
    });
    let type = opt.type || (opt.part ? 'general' : opt.tool ? 'tool' : fb.prob ? 'problem' : 'slide');
    if ((type === 'tool' && !fb.tool) || (type === 'problem' && !fb.prob)) type = 'slide';
    fbScope(type, type === 'tool' && fb.planned ? ['Need a feature'] : []);
    $('fbNameRow').style.display = trkAuth().teacher ? 'none' : '';
    const n = waiting().length;
    $('fbWait').textContent = n ? `${n} note${n === 1 ? ' is' : 's are'} waiting on this device. They will be sent when you are online.` : '';
    $('fbMsg').textContent = ''; $('fbMsg').className = 'msg'; 
    fb.opt = opt; fb.dk = draftKey(); const d = drafts.get(fb.dk); $('fbText').value = d ? d.text : '';      // words that were not sent come back
    if (d) { if (d.scope !== fb.scope && !(document.querySelector('#fbScope [data-s="' + d.scope + '"]') || {}).hidden) fbScope(d.scope); document.querySelectorAll('#fbTags button').forEach(b => b.classList.toggle('on', d.tags.includes(b.dataset.t))); }
    $('fbm').classList.add('open'); setTimeout(() => $('fbText').focus(), 50);
  }
  $('fbScope').addEventListener('click', e => { const b = e.target.closest('button'); if (b && !b.hidden) fbScope(b.dataset.s,
    [...document.querySelectorAll('#fbTags button.on')].map(x => x.dataset.t).filter(t => fbAll(b.dataset.s).includes(t))); });
  $('fbTags').addEventListener('click', e => { const b = e.target.closest('button[data-t]'); if (b) b.classList.toggle('on'); });
  $('fbBtn').onclick = () => openFb();
  /* A form that closes without Send or Cancel (Esc) keeps its words for the same problem, tool or panel (Audit 4, HF-22). */
  const drafts = new Map(), draftKey = () => fb.part || (fb.opt.type === 'tool' && fb.tool ? 'tool ' + fb.tool.k : fb.prob ? fb.prob.key + ' ' + fb.prob.label : fb.where.label);
  function fbClose(drop) {
    const m = $('fbm'); if (!m.classList.contains('open')) return; m.classList.remove('open'); if (!fb) return;
    const text = $('fbText').value, tags = [...document.querySelectorAll('#fbTags button.on')].map(b => b.dataset.t);
    if (drop || !(text.trim() || tags.length)) drafts.delete(fb.dk); else { drafts.set(fb.dk, { text, tags, scope: fb.scope }); if (text.trim()) toast('Your words are kept. Open Feedback here again to finish.'); }
  }
  $('fbCancel').onclick = () => fbClose(true);
  // one note, ready to send (the tracker's columns: TRACKER_FEEDBACK.md)
  function fbItem(note, tags) {
    const a = trkAuth(), s = fb.scope, w = fb.where, U = uaShort(), T = a.teacher || null;
    const P = s === 'problem' ? fb.prob : s === 'tool' ? (fb.tool && fb.tool.q) || null : s === 'general' && /^Steps\b/.test(fb.part) ? fb.prob || null : null;   // Steps: the note names its problem too
    const Tl = s === 'tool' ? fb.tool : null;
    const ctx = [P ? 'Problem: ' + P.label + (P.key ? ' [' + P.key + ']' : '') + (P.text ? ' · ' + P.text : '') : '',
      Tl ? 'Tool: ' + Tl.k + (fb.planned ? ' (planned)' : '') + (Tl.cfg ? ' · ' + JSON.stringify(Tl.cfg) : '') + (Tl.state ? ' · now ' + JSON.stringify(Tl.state) : '') : '',
      s === 'general' ? (fb.part ? 'Part: ' + fb.part : 'General feedback (the site / player)') : ''].filter(Boolean).join('\n');
    const item = Object.assign({ type: s, lesson: L.id || location.pathname, grade: L.grade || null, title: L.title || null,
      kind: tags.join(', ') || 'Other', note: (note || '(no note)') + (ctx ? '\n\n' + ctx : ''),
      name: T ? (T.name || T.email || '') : $('fbName').value.trim(), teacher: T ? (T.name || T.email || null) : null, teacherId: T ? (T.id || null) : null,
      at: new Date().toISOString(), url: location.pathname + location.hash },
      { view: w.view, slide: w.slide || null, section: w.section || null, page: (P && P.page) || w.page || null },
      { tags, text: note, problem: P ? P.key || P.label : null, problemLabel: P ? P.label : null, problemText: P ? P.text : null,
        tool: Tl ? Tl.k : null, toolCfg: Tl && Tl.cfg ? Tl.cfg : null, toolState: Tl && Tl.state ? Tl.state : null, planned: !!(fb.planned && Tl),
        ua: U.ua, device: U.device, version: fbVer, cid: Date.now().toString(36) + Math.random().toString(36).slice(2, 8) });
    if (P) item.section = (w.section ? w.section + ' · ' : '') + P.label;
    return item;
  }
  $('fbSend').onclick = async () => {
    const note = $('fbText').value.trim(), tags = [...document.querySelectorAll('#fbTags button.on')].map(b => b.dataset.t);
    if (!note && !tags.length) { $('fbMsg').textContent = 'Please pick a tag or write a note first.'; $('fbMsg').className = 'msg err'; return; }
    const item = fbItem(note, tags), was = { dk: fb.dk, opt: fb.opt, text: note, tags, scope: fb.scope };
    // saved on this device first, so a page that closes on a slow connection cannot lose it (the tracker takes a note once: cid)
    const kept = setQueue(queue().concat([item])), go = $('fbSend');
    if (kept) { fbClose(true); toast('Saved. Sending…'); }
    else { go.disabled = true; $('fbMsg').textContent = 'Sending…'; $('fbMsg').className = 'msg'; }      // nothing can be saved here: the words stay on the screen until they are sent
    sending.add(item.cid);
    try {
      await sendOne(item); setQueue(queue().filter(x => qid(x) !== item.cid)); if (!kept) fbClose(true);
      toast('Thank you. Your feedback was sent.'); setTimeout(() => flush().catch(() => { }));
    } catch (e) {
      if (refused(e)) {      // the tracker will not take this note: it does not wait, its words come back on the screen
        setQueue(queue().filter(x => qid(x) !== item.cid)); drafts.set(was.dk, was);
        if (kept && !$('fbm').classList.contains('open')) openFb(was.opt);
        if (fb.dk === was.dk) { $('fbMsg').textContent = 'Not sent. Please make the note shorter and press Send again.'; $('fbMsg').className = 'msg err'; } else toast('Your last note was not sent. Its words are kept.');
      } else if (kept) toast('Saved on this device. It will be sent when you are online.');
      else { $('fbMsg').textContent = 'Not sent. Please check the internet and press Send again.'; $('fbMsg').className = 'msg err'; }
    } finally { sending.delete(item.cid); go.disabled = false; }
  };
  // 💬 on each problem's heading in the guide (slides: "This problem", or each problem's own card; sheet: "This problem: ...")
  function fbMark(host, getP, label) {
    if (!host || host.querySelector(':scope > .gqfb')) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'gqfb'; b.innerHTML = LU('message-square'); b.setAttribute('aria-label', 'Feedback');
    b.title = 'Feedback on ' + (label || 'this problem');
    b.onclick = e => { e.stopPropagation(); const P = getP(); openFb(P ? { type: 'problem', problem: P } : { type: 'slide' }); };
    host.appendChild(b);
  }
  function fbGuideMarks() {
    const th = document.querySelector('#guideBody .gthis'); if (!th) return;
    const qs = [...th.querySelectorAll('.gq')];
    if (mode === 'sheet') { const q = sheetQ; fbMark(th.querySelector('.gph'), () => q ? Object.assign(probOf(q.q), { page: q.p + 1 }) : null); }
    else if (qs.length) qs.forEach((g, k) => { const h = g.querySelector('.gqh'), lab = ((h && h.textContent) || '').trim();
      fbMark(h, () => { const P = slideProblem(k) || { key: '', label: lab, text: '' }; if (lab) P.label = lab; return P; }, lab); });
    else fbMark(th.querySelector('.gph'), () => slideProblem(-1) || currentProblem());
  }
  // 💬 by each problem number on the student sheet (on screen only, never printed)
  function fbSheetMarks() {
    if (!SMAP.length) return;
    // the problem's corner button has Feedback (probmenu.js: one corner button per problem, Tim 5 Dec, night)
    if (window.AwsajProbMenu) { document.querySelectorAll('.spage .sqfb').forEach(x => x.remove()); return; }
    const seen = new Set();
    SMAP.forEach(m => {
      const pg = sheetPages[m.p], id = m.p + '|' + m.q; if (!pg || !pg.el || seen.has(id)) return; seen.add(id);
      const was = [...pg.el.querySelectorAll('.sqfb')].find(x => x.dataset.id === id);
      if (was) { was.style.top = (m.b * 100) + '%'; was.style.left = (m.r * 100) + '%'; return; }   // follow the re-measured cell (remapHtmlPage)
      const b = document.createElement('button'); b.type = 'button'; b.className = 'sqfb'; b.dataset.id = id; b.dataset.q = m.q; b.innerHTML = LU('message-square'); b.setAttribute('aria-label', 'Feedback');
      b.title = 'Feedback on ' + probOf(m.q).label;
      b.style.top = (m.b * 100) + '%'; b.style.left = (m.r * 100) + '%';   // inside the cell's bottom-right corner (css)
      ['pointerdown', 'pointerup'].forEach(t => b.addEventListener(t, e => e.stopPropagation()));
      b.onclick = e => { e.stopPropagation(); openFb({ type: 'problem', problem: Object.assign(probOf(m.q), { page: m.p + 1 }) }); };
      pg.el.appendChild(b);
    });
  }
  // while a magic pen (🪄 colour, ✨ answer) is on: a 💬 for it, above the toolbar
  const mgFb = document.createElement('button'); mgFb.type = 'button'; mgFb.id = 'mgFb'; mgFb.hidden = true;
  mgFb.innerHTML = LUW('message-square', 'Magic pen'); mgFb.title = 'Feedback on the magic pen';
  ['pointerdown', 'pointerup'].forEach(t => mgFb.addEventListener(t, e => e.stopPropagation()));
  mgFb.onclick = e => { e.stopPropagation(); const t = openTool(); openFb(t && /^magic-/.test(t.tool.k) ? { type: 'tool', tool: t.tool, title: t.title } : {}); };
  $('bar').appendChild(mgFb);                // in the toolbar (fixed above it), so the magic pens leave it alone
  new MutationObserver(() => { mgFb.hidden = !document.body.classList.contains('mg-on'); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  updateFbCount(); flush().catch(() => { });
  setInterval(() => flush().catch(() => { }), 3 * 60 * 1000);
  window.addEventListener('online', () => flush().catch(() => { }));
  Object.assign(window.AwsajPlayer, { feedbackQueue: queue, feedbackFlush: flush, feedbackClose: fbClose });

  // drawn pictures: when something in a picture reaches past the edge of its drawing (a label, the end of a bar,
  // an axis), grow the drawing's view box to take it in, so nothing is cut off (the picture shrinks a little instead).
  // Things clipped on purpose (clip-path, mask) are left alone. Runs on pictures that are on screen.
  /* <aw-more>: a problem's other pictures (an answer line drawn as a picture: "Each interval is [ ]", an empty table), after
     its first one in the same .pvis or .evis (render_html.py more_pics, 23 Dec: the slide showed only the first picture).
     The picture waits in a <template> and shows in the element's own tree, so everything that reads the problem's picture
     (Steps, tools, Same/Easier/Harder) still finds the first one only. The magic pen looks inside (magic.js slotsOf). */
  if (window.customElements && !customElements.get('aw-more')) customElements.define('aw-more', class extends HTMLElement {
    connectedCallback() {
      if (this.shadowRoot) return;
      const t = this.querySelector('template'); if (!t) { setTimeout(() => { if (this.isConnected) this.connectedCallback(); }, 0); return; }
      const s = this.attachShadow({ mode: 'open' }), st = document.createElement('style');
      st.textContent = ':host{display:block;margin-top:24px;text-align:center}:host(.side){display:inline-block;vertical-align:middle;margin:0 0 0 48px}svg{vertical-align:middle}';
      s.append(st, document.importNode(t.content, true));
    }
  });
  function unclipSvgs(root) {
    root.querySelectorAll('svg').forEach(sv => {
      if (sv.dataset.unclip || sv.parentElement.closest('svg') || !sv.getBoundingClientRect().width) return;
      sv.dataset.unclip = '1';
      const W = +sv.getAttribute('width') || 0, H = +sv.getAttribute('height') || 0;
      const v = sv.viewBox && sv.viewBox.baseVal && sv.viewBox.baseVal.width ? sv.viewBox.baseVal : { x: 0, y: 0, width: W, height: H };
      if (!v.width || !v.height) return;
      const C = sv.getScreenCTM(); if (!C) return;
      const inv = C.inverse(); let x0 = v.x, y0 = v.y, x1 = v.x + v.width, y1 = v.y + v.height, grow = false;
      sv.querySelectorAll('rect, circle, ellipse, line, polyline, polygon, path, text, image, svg').forEach(el => {
        if (el.closest('defs, clipPath, mask, pattern, marker, symbol, [clip-path], [mask]')) return;
        if (el.parentElement.closest('svg') !== sv) return;      // inside a nested picture: the nested picture's box counts
        const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
        const sw = el.tagName === 'text' ? 0 : 1;
        [[r.left, r.top], [r.right, r.bottom]].forEach(([px, py], k) => {
          const p = new DOMPoint(px, py).matrixTransform(inv);
          if (k === 0) { if (p.x < x0 - 1) { x0 = p.x - 3 - sw; grow = true; } if (p.y < y0 - 1) { y0 = p.y - 3 - sw; grow = true; } }
          else { if (p.x > x1 + 1) { x1 = p.x + 3 + sw; grow = true; } if (p.y > y1 + 1) { y1 = p.y + 3 + sw; grow = true; } }
        });
      });
      if (!grow) return;
      sv.setAttribute('viewBox', `${x0.toFixed(1)} ${y0.toFixed(1)} ${(x1 - x0).toFixed(1)} ${(y1 - y0).toFixed(1)}`);
      if (W && H) { sv.setAttribute('width', (W * (x1 - x0) / v.width).toFixed(1)); sv.setAttribute('height', (H * (y1 - y0) / v.height).toFixed(1)); }
    });
  }

  function fitSvgs(root) {
    root.querySelectorAll('section svg[width][height], #ydpop svg[width][height]').forEach(sv => {
      const cs = getComputedStyle(sv), mw = parseFloat(cs.maxWidth), mh = parseFloat(cs.maxHeight);
      const w = +sv.getAttribute('width'), h = +sv.getAttribute('height');
      if (!w || !h || !(mw > 0) || !(mh > 0) || sv.parentElement.closest('svg')) return;
      const more = [...sv.parentElement.children].filter(e => e.tagName === 'AW-MORE'), ms = more.map(e => e.shadowRoot && e.shadowRoot.querySelector('svg')).filter(Boolean);
      const mW = ms.map(m => +m.getAttribute('width') || 0), mH = ms.map(m => +m.getAttribute('height') || 0), beside = more.length && more[0].classList.contains('side'), sum = a => a.reduce((x, y) => x + y, 0);
      const k = Math.min(mw / (beside ? w + sum(mW) + 48 * ms.length : Math.max(w, ...mW)), mh / (beside ? Math.max(h, ...mH) : h + sum(mH) + 24 * ms.length));
      ms.forEach((m, i) => { m.style.width = (mW[i] * k) + 'px'; m.style.height = (mH[i] * k) + 'px'; });
      sv.style.width = (w * k) + 'px'; sv.style.height = (h * k) + 'px';
    });
  }

  /* ---------- keys ---------- */
  // Space: held down, a drag moves the page (the pen stays on; Tim, 6 Dec); tapped, the next slide or page as before
  var spaceDown = false, spaceUsed = false;
  document.addEventListener('keyup', e => {
    if (e.key !== ' ' || !spaceDown) return;
    spaceDown = false; document.body.classList.remove('space-pan'); e.preventDefault();
    if (!spaceUsed && !['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) $('next').click();
  });
  window.addEventListener('blur', () => { spaceDown = false; document.body.classList.remove('space-pan'); });
  document.addEventListener('keydown', e => {
    if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) return;
    if ($('fbm').classList.contains('open')) { if (e.key === 'Escape') fbClose(); return; }
    // all four arrows move through the problems in the student sheet's order (→ ↓ next, ← ↑ back), pen on or off;
    // a slide with no problems moves to the next or last slide. Space, Page Up and Page Down still move a slide or page.
    if (['ArrowRight', 'ArrowDown'].includes(e.key)) { e.preventDefault(); arrowStep(1); }
    else if (['ArrowLeft', 'ArrowUp'].includes(e.key)) { e.preventDefault(); arrowStep(-1); }
    else if (e.key === ' ') { e.preventDefault(); if (!e.repeat) { spaceDown = true; spaceUsed = false; document.body.classList.add('space-pan'); } }
    else if (e.key === 'PageDown') { e.preventDefault(); $('next').click(); }
    else if (e.key === 'PageUp') $('prev').click();
    else if (e.key === 'p') setTool('pen'); else if (e.key === 'h') setTool('hl'); else if (e.key === 'e') setTool('eraser');
    else if (e.key === 'Escape') { if (!closePop()) setTool('point'); }
    else if (e.key === 'Enter' && mode === 'slides' && popList().length) { e.preventDefault(); $('pkBig').click(); }   // N (Teacher notes box) retired 10 Dec: notes live in the Guide panel
    else if (e.key === 'f') $('fs').click(); else if (e.key === 'a') ansToggle();
    else if (e.key === 's') $('modeBtn').click(); else if (e.key === 'g') toggleGuide(); else if (e.key === 'k') openFb(); else if (e.key === 'x') extraPractice();
    else if ((e.key === 'y' || e.key === 'Z') && (e.ctrlKey || e.metaKey)) { e.preventDefault(); $('redo').click(); }
    else if (e.key === 'z' && (e.ctrlKey || e.metaKey)) $('undo').click();
    else if (e.key === '[') setSize(size - 1); else if (e.key === ']') setSize(size + 1);
  });

  const start = parseInt((location.hash.match(/slide=(\d+)/) || [])[1] || load('pos', 0), 10) || 0;
  // drawn (svg) pictures: first let any picture whose content reaches past its edge take that content in (each slide
  // shown for a moment, unseen, to measure it), then scale each one up to fill its picture area, keeping its shape
  slides.forEach(sec => {
    const css = sec.style.cssText; sec.dataset.unclip = '1';
    sec.style.cssText = css + ';display:block!important;visibility:hidden!important;position:absolute!important';
    try { unclipSvgs(sec); } catch (e) { }
    sec.style.cssText = css;
  });
  fitSvgs(document.querySelector('#stage'));
  show(/slide=/.test(location.hash) ? start - 1 : start);
  if (load('guideOpen', true) && $('guideBtn').style.display !== 'none') toggleGuide(true);   // open by default
  // two views, Slides | Sheet: an old "pdf" (a saved view or #view=pdf, #pdf) opens the Sheet
  if (/sheet|pdf/.test(location.hash) || (!/slides/.test(location.hash) && /^(sheet|pdf)$/.test(load('mode', 'slides')))) setMode('sheet');
  // two tools side by side and zoom to the problem (dock.js): loaded here when the page does not load it itself
  if (PLAYER_DIR && !window.AwsajDock && !document.querySelector('script[src*="dock.js"]')) {
    if (!document.querySelector('link[href*="dock.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'dock.css'; document.head.appendChild(l); }
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'dock.js'; document.body.appendChild(sc);
  }
  // 🪄 magic colour and ✨ magic answer pen tools (magic.js, magic.css)
  Object.assign(window.AwsajPlayer, { setTool, tool: () => tool, spaceDown: () => spaceDown, spaceUse: () => { spaceUsed = true; } });
  if (PLAYER_DIR && !window.AwsajMagic) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'magic.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'magic.js'; document.body.appendChild(sc); }
  // the sentence start on "explain" problems (whystart.js)
  if (PLAYER_DIR && !window.AwsajWhy) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'whystart.js'; document.body.appendChild(sc); }
  // nav.js (Contents and Print, lessons/README.md): go to a slide (and pick a problem on it), or to a problem on the sheet
  // A+ (aplus.js) drives the same functions from its own bar, deck and camera
  Object.assign(window.AwsajPlayer, { aplus: APLUS, setMode, show, setPick, step: d => arrowStep(d), pick: () => pick, popOpen: () => pop >= 0,
    openPop, closePop, openGen, fitPop: () => fitPop(), btnCol: sec => btnCol(sec), refit: () => { try { fitSlide(slides[cur]); } catch (e) { } }, unpick: () => { pick = -1; slides.forEach(s => s.querySelectorAll('.picked').forEach(x => x.classList.remove('picked'))); applyGuidePick(false); },
    loadSheet: () => loadSheet().then(() => { try { fitHtmlPages(); updateSheetCount(); } catch (e) { } }),
    probs: () => probs(), slides, guideOpen: () => $('guide').classList.contains('open'), renderGuide: () => renderGuide(), extraPractice,
    hist: { push: hpush, undo: () => hstep(true), redo: () => hstep(false), can: hasHist, scope: hscope },
    inkApi: { bind: bindInk, size: sizeCanvas, paint, override: h => { inkOv = h || null; }, current: () => inkOv, fillAt: inkFillAt, strokes: { get: i => strokes[i] || [], set: (i, l) => { if (l.length) strokes[i] = l; else delete strokes[i]; store('ink', strokes); if (i === cur) redraw(); } } }, sheetPages: () => sheetPages, sheetMap: SMAP, focusSheet: m => focusSheet(m),
    answer: { has: ansHas, shown: ansShown, toggle: ansToggle, steps, sync: () => syncAns() },
    color: () => color, size: () => size, setSize, penW: curPenW, setPenW, penT: () => penT, setPenT, penRange: { w: PEN_W, t: PEN_T }, hl: HL, redraw: () => { redraw(); sheetPages.forEach((pg, i) => redrawSheetPage(i)); } });
  window.AwsajPlayer.skip = (fn, step) => { skipSlide = typeof fn === 'function' ? fn : null; stepFrom = skipSlide && typeof step === 'function' ? step : null; $('count').textContent = countText(); };
  window.AwsajPlayer.nav = { mode: () => mode, cur: () => cur, sheetQ: () => sheetQ,
    sheetGoing: () => mode === 'sheet' && sheetQ && performance.now() < goHold ? sheetQ.p : -1,   /* the page the sheet is still scrolling to, or -1 */ toast, fit,
    // a slide as it fills the screen, for the Print screen: shown, fitted and copied in one go, so nothing is seen, moved or saved
    copyOf: i => {
      const s = slides[i], w = $('wrap'), was = w ? w.getAttribute('style') : null; if (!s) return null;
      slides.forEach(x => x.classList.toggle('on', x === s));
      if (w && getComputedStyle(w).display === 'none') w.style.setProperty('display', 'block', 'important');
      try { if (!s.dataset.unclip) { s.dataset.unclip = '1'; unclipSvgs(s); fitSvgs(s); } fitSlide(s); fitSlide(s); return s.cloneNode(true); }
      finally { slides.forEach((x, k) => x.classList.toggle('on', k === cur)); if (w) { if (was === null) w.removeAttribute('style'); else w.setAttribute('style', was); } } },
    go: (i, n) => { if (mode === 'sheet') setMode('slides'); show(i); if (n != null && n >= 0) setPick(n); },
    sheet: m => { if (mode !== 'sheet') setMode('sheet'); else loadSheet();
      const done = () => { if (!m) return; sheetQ = null; focusSheet(m); const f = document.querySelector('.sfocus'); if (f) scrollToFocus(f); };
      let t = 0; const wait = () => sheetPages.length > (m ? m.p : 0) ? done() : (++t < 150 && setTimeout(wait, 100)); wait(); } };
  // Guide: SAY, ASK, LOOK FOR first, the rest folded under More help, pins remembered (guide3.js, guide3.css)
  if (PLAYER_DIR && !window.AwsajGuide3) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'guide3.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'guide3.js'; document.body.appendChild(sc); }
  // ✋ No-pencil way (nopencil.js, handoff/team/NOPENCIL.md): guide strips, the board's tap-to-answer and the answer cards
  if (PLAYER_DIR && !window.AwsajNopencil) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'nopencil.js'; document.body.appendChild(sc); }
  if (APLUS && PLAYER_DIR && !window.AwsajAplus) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'aplus.js'; document.body.appendChild(sc); }
  // the full-screen link (fullscreen-link.js, Tim 5 Dec): the exact page, slide and view in a new tab
  if (PLAYER_DIR && !window.AwsajFullLink) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'fullscreen-link.js'; document.body.appendChild(sc); }
  // the Catch-up lesson (catchup.js, Tim 25 Dec): the strand page opens a lesson at #slides&catch=<strand>; before short.js
  if (PLAYER_DIR && !window.AwsajCatch && /[#&]catch=[a-z-]+/.test(location.hash)) { const sc = document.createElement('script'); sc.async = false; sc.src = PLAYER_DIR + 'catchup.js'; document.body.appendChild(sc); }
  // the Short lesson (short.js, Tim 12 Dec): a review part and a 9-slide teaching part, the Lesson menu's "Short lesson"
  if (PLAYER_DIR && !window.AwsajShort) { const sc = document.createElement('script'); if (/[#&]catch=[a-z-]+/.test(location.hash)) sc.async = false; sc.src = PLAYER_DIR + 'short.js'; document.body.appendChild(sc); }
  // the station timer (stationtimer.js, Tim 5 Dec): the same rotation timer as the Stations page, a chip in the top bar
  if (PLAYER_DIR && !window.AwsajStationTimer) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'stationtimer.js'; document.body.appendChild(sc); }
  // a Feedback button on every panel that has none (panelfb.js, Tim 14 Dec: feedback everywhere)
  if (PLAYER_DIR && !window.AwsajPanelFb) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'panelfb.js'; document.body.appendChild(sc); }
  // Help on every area (home/help.js, Tim 26 Dec): the panel behind the top bar's Help button, and a "?" in each window
  if (PLAYER_DIR && !window.AwsajHelp && !/\/student\//.test(location.pathname) && !document.querySelector('script[src*="home/help.js"]')) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + '../../home/help.js'; document.body.appendChild(sc); }
  // the simple toolbar (simplebar.js, Tim 4 Dec, Simplify item 3): 7 big buttons + More, over either layout's bar
  if (PLAYER_DIR && !window.AwsajBar) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'simplebar.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'simplebar.js'; document.body.appendChild(sc); }
  // "I can" under the title and the "Say it" stem strip (stems.js, Tim 4 Dec, Simplify item 9)
  if (PLAYER_DIR && !window.AwsajStems) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'stems.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'stems.js'; document.body.appendChild(sc); }
  // one corner button per problem (probmenu.js, Tim 5 Dec, night): Steps, Easier, Same, Harder, Practice page, Feedback
  if (PLAYER_DIR && !window.AwsajProbMenu) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'probmenu.js'; document.body.appendChild(sc); }
  // Easier, Same and Harder on a multiply or divide fact put the new numbers in the slide (newnums.js, Tim 27 Dec)
  if (PLAYER_DIR && !window.AwsajNewNums) { const sc = document.createElement('script'); sc.async = false; sc.src = PLAYER_DIR + 'newnums.js'; document.body.appendChild(sc); }
  // Regenerate on each matched problem: Easier, Same, Harder, Practice page in its corner button (regenbtns.js)
  if (PLAYER_DIR && !window.AwsajRegen) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'regenbtns.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'regenbtns.js'; document.body.appendChild(sc); }
  // Warm-up answers one problem at a time, in each box (warmans.js, Tim 5 Dec)
  if (PLAYER_DIR && !window.AwsajWarmAns) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'warmans.js'; document.body.appendChild(sc); }
  // Steps on each problem: step by step on the problem, in place or in a pop-up (probsteps.js, PROBSTEPS.md)
  if (PLAYER_DIR && !window.AwsajSteps) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'probsteps.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'probsteps.js'; document.body.appendChild(sc); }
  // Make it, See it, Write it: chip row on teacher-led slides, exit-ticket pill, Make it / See it lines (cpa.js, L6, Tim 13 Dec)
  if (PLAYER_DIR && !window.AwsajCPA) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'cpa.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'cpa.js'; document.body.appendChild(sc); }
  // the standard on the opening slide and on every slide's title bar (standard.js, Tim 25 Dec)
  if (PLAYER_DIR && !window.AwsajStandard) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'standard.js'; document.body.appendChild(sc); }
  // "Say the tens first" for Arabic speakers, in the Support tab (tensfirst.js, Tim 25 Dec)
  if (PLAYER_DIR && !window.AwsajTensFirst) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'tensfirst.js'; document.body.appendChild(sc); }
  // Hear it: a sound button beside each key word, English and Arabic (hearit.js, Tim 25 Dec)
  if (PLAYER_DIR && !window.AwsajHear) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'hearit.js'; document.body.appendChild(sc); }
  // Word problems: English and Arabic buttons (wordproblem.js, Tim 26 Dec)
  if (PLAYER_DIR && !window.AwsajWordProblem) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'wordproblem.js'; document.body.appendChild(sc); }
  // the key words on a slide are highlighted and open their word card (wordcards.js, Tim 25 Dec)
  if (PLAYER_DIR && !window.AwsajWords) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'wordcards.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'wordcards.js'; document.body.appendChild(sc); }
  // the lesson part bar in the top bar (partbar.js, Tim 4 Dec, Simplify item 6, option B)
  if (PLAYER_DIR && !window.AwsajParts) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'partbar.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'partbar.js'; document.body.appendChild(sc); }
  // the teacher screen, layout A "Coach panel" (coach.js, Tim 4 Dec): A+ with the simple toolbar, part bar row, pacing timer
  if (PLAYER_DIR && APLUS && !window.AwsajCoach) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'coach.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'coach.js'; document.body.appendChild(sc); }
  // the lesson sequence timeline under the tool bar (seqbar.js, Tim 5 Dec): units, lessons and assessments of the pathway
  if (PLAYER_DIR && APLUS && !window.AwsajSeq) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = PLAYER_DIR + 'seqbar.css'; document.head.appendChild(l);
    const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'seqbar.js'; document.body.appendChild(sc); }
  // a name for each picture, for screen readers (picnames.js, audit #38, 26 Dec)
  if (PLAYER_DIR && !window.AwsajPicNames) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'picnames.js'; document.body.appendChild(sc); }
  // every hover hint in the black tip of the sequence bar, title in gold (tips.js, Tim 12-13 Dec); it loads its own tips.css
  if (PLAYER_DIR && !window.AwsajTips) { const sc = document.createElement('script'); sc.src = PLAYER_DIR + 'tips.js'; document.body.appendChild(sc); }
})();
