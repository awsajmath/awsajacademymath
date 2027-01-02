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
/* Paper player (Tim, 4 Dec): any paper a teacher goes over on the board (unit, rung and strand assessments, short
   pre-assessments, weekly quizzes, warm-ups, homework, review lesson sheets) opens in the lesson player, one question
   per slide, with the same options as lesson problems. This file is only an adapter: it reads the paper's items
   (handoff/assessment-player/PAPER_ITEM_FORMAT.md), writes the slides and window.LESSON in the lesson format, then
   loads the lesson player (player.js, nav.js; A+ is the default layout as in every lesson).
     lessons/paper/?pdf=lessons/tests/g5-operations-and-algebra/standard-pre.pdf        the paper (items.json in the same folder)
     lessons/paper/?pdf=lessons/tests/g5-operations-and-algebra/standard-pre-key.pdf    its key (the key view)
     lessons/paper/?src=<file.json>&form=standard/pre[&view=key]
   Student view: no answer is ever written into the page or window.LESSON (only fields the format marks for all are
   copied). Key view: the Answer button shows the answer one step at a time (Show answer), then hides it.
   Read-aloud: no play button (Tim, 4 Dec, "Paper player answers" 2); the read-aloud line is teacher wording only.
   Cut-outs (the paper folder of each assessment) are left out of the live site (lessons/_kit/publish.py), so they load from
   RAW_BASE on GitHub. Nothing is stored or sent, apart from what the lesson player itself keeps. */
(function () {
  'use strict';
  const HERE = (document.currentScript && document.currentScript.src) || location.href;
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);              // .../lessons/paper/
  const ROOT = new URL('../../', DIR).href;                           // the site root
  const PLAYER = new URL('../player/', DIR).href;
  const Q = new URLSearchParams(location.search);
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // a paper's choice in words: its fractions stay "3 4/5" (their digits alone would read 345), and are drawn as fractions again
  const chText = x => { const c = x.cloneNode(true); c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd');
    if (n && d) f.replaceWith((f.previousSibling && /\d$/.test(f.previousSibling.textContent) ? ' ' : '') + n.textContent.trim() + '/' + d.textContent.trim()); }); return c.textContent.replace(/\s+/g, ' ').trim(); };
  const chLine = x => esc(x).replace(/(?:(\d+) )?(\d+)\/(\d+)/g, (m, w, n, d) => `<span class="pp-fr">${w || ''}<span class="frac"><i>${n}</i><u>${d}</u></span></span>`);
  const site = p => (!p ? '' : /^https?:/.test(p) ? p : ROOT + String(p).replace(/^\/+/, ''));
  // the same address as RAW_BASE in lessons/_kit/publish.py: the Form cut-outs are not on the live site
  const RAW_BASE = 'https://raw.githubusercontent.com/timjmills/awsajacademymath/main/';
  const cutSrc = p => /^\/?lessons\/tests\/[^/]+\/paper\//.test(p || '') ? RAW_BASE + String(p).replace(/^\/+/, '') : site(p);
  const rel = p => String(p || '').replace(/^\/+/, '').replace(/^lessons\/tests\//, '');
  // shown text: "assessment", never "test" (Tim, 30 Nov); the data's form names say "Pre-test"
  const words = t => String(t || '').replace(/\bPre-tests?\b/g, 'Pre-assessment').replace(/\bPost-tests?\b/g, 'Post-assessment')
    .replace(/\btests\b/g, 'assessments').replace(/\btest\b/g, 'assessment').replace(/\bTests\b/g, 'Assessments').replace(/\bTest\b/g, 'Assessment');
  const GNAME = { PK: 'PK4', K: 'Kindergarten' };
  const gname = g => { g = String(g || '').toUpperCase(); return GNAME[g] || (/^G\d$/.test(g) ? 'Grade ' + g.slice(1) : g); };
  const KEY = /-key\.pdf$/i;

  /* ---------------------------------------------------------------- 1. read the paper */
  function fail(msg) {
    document.title = 'Paper player';
    document.body.innerHTML = `<main class="pp-fail"><h1>This paper could not be opened</h1><p>${esc(msg)}</p><p><a href="${esc(ROOT)}">Back to the website</a></p></main>`;
  }
  async function getJSON(u) { const r = await fetch(u, { cache: 'no-cache' }); if (!r.ok) throw new Error('not found: ' + u.replace(ROOT, '')); return r.json(); }

  // every form in a file: [{id, name, version, paper, key, items:[{...item, section}]}]
  // a domain assessment's list says domain-pre.pdf; its files are pre.pdf and post.pdf
  const domPdf = p => String(p || '').replace(/(^|\/)domain-(pre|post)(-key)?\.pdf$/, '$1$2$3.pdf');
  // a warm-up or homework of a lesson the class's calendar borrows from another grade's folder: the class's grade, so its
  // quick facts and its name are the class's (../player/classgrade.js)
  function classGrade(p) {
    const s = (String(p.lesson || '').match(/lessons\/([a-z0-9-]+)/) || [])[1], own = String(p.grade || '').toUpperCase();
    if (!s || !window.AwsajClassGrade || !/warm|home/i.test(p.kind || p.title || '')) return p;
    const g = window.AwsajClassGrade(s);
    return !/^(PK|K|G[1-5])$/.test(g) || g === own ? p : Object.assign({}, p, { grade: g, fluency: null, fluency_week: 0 });
  }
  // a sum in a question stays on one line ("72,000 ÷ 1,000 ="): up to 22 signs; a longer one starts a new line and breaks there.
  // In a quick fact, whose card is narrow, a longer sum is a little smaller (paper.js print CSS: .pp-ns)
  function oneLine(h, fact) {
    const N = '(?:\\?|_{2,}|\\d[\\d,]*(?:\\.\\d+)?(?:\\/\\d+)?(?:(?:[ \\u00a0]|&nbsp;)(?:cm|mm|km|m|kg|g|mL|L|tens|ones|tenths|hundredths)\\b)?)';
    const re = new RegExp(N + '(?:(?:[ \\u00a0]|&nbsp;)[+−–×÷=](?:[ \\u00a0]|&nbsp;)' + N + ')*(?:(?:[ \\u00a0]|&nbsp;)[+−–×÷=](?:[ \\u00a0]|&nbsp;)' + N + '|(?:[ \\u00a0]|&nbsp;)[+−×÷]? ?=)(?![\\w])', 'g');
    return h.split(/(<[^>]*>)/).map(t => t[0] === '<' ? t : t.replace(re, m => { const n = m.replace(/&nbsp;/g, ' ').length; return `<span class="pp-ns${n > 22 ? ' pp-nb' : fact && n > 13 ? ' pp-n2' : fact && n > 11 ? ' pp-n1' : ''}">${m}</span>`; })).join('');
  }
  // a key's short answer (paper_answer) is cut on some questions: only the last box ("95" for 52 and 95), or only up to the first
  // full stop or bracket ("4 ×" for "4 × (8 + 5)"). The whole answer is in answer_full, or in answer: it is used then.
  function wholeAnswer(it) {
    const p = it.paper_answer, ch = Array.isArray(it.choices) && it.choices.length;
    if (p == null || p === '' || ch || typeof p !== 'string') return it;
    const n = s => String(s == null ? '' : s).toLowerCase().replace(/&[lg]t;/g, m => (m === '&lt;' ? '<' : '>')).replace(/\band\b|qr/g, '').replace(/[\s,.;:·*x×]/g, '');
    const full = String(it.answer_full || it.answer || '').trim(), forms = [it.answer].concat(it.accept || []).filter(x => x != null && x !== '');
    if (!full || n(full) === n(p) || n(full).length <= n(p).length || forms.some(a => n(a) === n(p))) return it;
    const open = (p.match(/[“(]/g) || []).length !== (p.match(/[”)]/g) || []).length || /(^|\s)e\.g$|[+\-−×÷=]$/.test(p);
    if (!open && n(full.replace(/\s*\([^)]*\)\.?$/, '')) === n(p)) return it;       // only a note in brackets is left out: "the mug card (middle)"
    if (!open && forms.some(a => n(a) && n(p).includes(n(a)))) return it;   // it holds the whole answer already
    return Object.assign({}, it, { paper_answer: full.replace(/\.$/, '') });
  }
  function forms(d) {
    const out = [], done = () => out.map(F => Object.assign(F, { items: F.items.map(wholeAnswer) }));
    if (d.format === 'awsaj-paper/1' || (d.paper && typeof d.paper === 'object' && !d.forms && (d.items || d.sections))) {
      const p = classGrade(d.paper || {}), items = [];
      (d.sections || [{ items: d.items || [] }]).forEach(s => (s.items || []).forEach(it => items.push(Object.assign({}, it, { _sec: s.title || '', _col: s.color || '', _extra: !!s.extra }))));
      out.push({ id: '', name: p.title || '', paper: p.pdf || '', key: p.key_pdf || '', items, generic: p });
      return done();
    }
    if (d.versions) Object.keys(d.versions).forEach(v => { const V = d.versions[v] || {};
      Object.keys(V.forms || {}).forEach(f => { const F = V.forms[f];
        // a unit's Before form opens with Part 1 (the key skills at earlier grades), as its paper does; Part 2 numbers on from it
        const p1 = f === 'pre' && d.part1 && Array.isArray(d.part1.items) ? d.part1.items : [];
        out.push({ id: v + '/' + f, name: F.name, version: V.name, paper: domPdf(F.paper), key: domPdf(F.key), minutes: F.minutes, upTo: !!p1.length,
          items: p1.map(x => Object.assign({}, x, { _sec: 'Part 1' })).concat((F.items || []).map((x, i) => Object.assign({}, x, p1.length ? { _sec: 'Part 2', n: p1.length + i + 1 } : {}))) }); }); });
    if (d.forms && !d.versions) Object.keys(d.forms).forEach(f => { const F = d.forms[f] || {}, items = [], secs = F.sections || [{ items: F.items || [] }];
      secs.forEach(s => (s.items || []).forEach(it => items.push(Object.assign({}, it, { _sec: secs.length > 1 ? s.title || '' : '' }))));
      const paper = F.paper || (d.paper && typeof d.paper === 'object' ? d.paper[f] : '') || '';
      out.push({ id: f, name: F.name || 'Form ' + f, paper, key: F.key || (paper ? paper.replace(/\.pdf$/i, '-key.pdf') : ''), items }); });
    return done();
  }
  // the time for the whole paper. Part 1 has a stop rule, so with a Part 1 it is the longest time (the same words on the key: render_unit_test.py about_minutes)
  const timeOf = x => x.minutes ? (x.upTo ? 'up to about ' : 'about ') + x.minutes + ' minutes' : '';
  // a paper's kind and names, for the title slide and the default teacher wording
  function about(d, F, isKey) {
    const g = F.generic;
    if (g) return { kind: g.kind || 'paper', title: words(g.title || 'Paper'), sub: words(g.subtitle || ''), grade: g.grade || '', minutes: g.minutes, teacher: g.teacher || {} };
    const form = words(F.name || ''), kind = /weekly/i.test(d.about || '') || d.kind === 'quiz' ? 'weekly-quiz' : 'assessment';
    if (d.forms && !d.versions) return { kind, title: words(d.strand || d.name || '') + ' strand assessment', sub: form, grade: '', teacher: {} };
    const title = words((d.name || d.unit || 'Assessment') + (form ? ': ' + form : ''));
    const sub = [d.kind === 'rung' ? 'Intervention rung' : d.unit, words(F.version || ''), timeOf(F)].filter(Boolean).join(' · ');
    return { kind, title, sub, grade: d.grade || '', minutes: F.minutes, upTo: F.upTo, teacher: {} };
  }

  /* the fluency level switch (Tim, 4 Dec, "Fluency level switch"): Easier, Same, Harder for a warm-up's or homework's
     fluency row only. Each press moves one more level on the grade's ladder (paper.fluency = {ladder, level}; ladder:
     awsaj-fluency/1, levels[].items); Same goes back to the lesson's own level. Remembered on this device for the grade
     and class (&class=, else "my class"). The row's items are swapped for as many from that level, in a fixed order for
     this paper; nothing else on the page changes, and the page is fitted again. */
  const FKEY = g => 'awsajFluency:' + g + ':' + (Q.get('class') || 'my class');
  const fOffset = g => { try { return parseInt(localStorage.getItem(FKEY(g)) || '0', 10) || 0; } catch (e) { return 0; } };
  // the level a lesson's homework was last opened or printed at (Tim, 23 Dec: yesterday's homework, checked today, has the facts
  // that went home, also when the class has moved to another level since): lesson -> steps from its own level, on this device
  const HKEY = () => 'awsajHwLevel:' + (Q.get('class') || 'my class'), CHECK = Q.get('hwcheck') === '1';
  const hwLevels = () => { try { return JSON.parse(localStorage.getItem(HKEY()) || '{}') || {}; } catch (e) { return {}; } };
  const lessonSlug = F => (String((F.generic || {}).lesson || '').match(/lessons\/([a-z0-9-]+)/) || [])[1] || '';
  function hwGiven(slug, g) { if (!slug || CHECK) return; const m = hwLevels(), v = fOffset(g); if (m[slug] === v) return; m[slug] = v; try { localStorage.setItem(HKEY(), JSON.stringify(m)); } catch (e) { } }
  const hwOffset = (g, slug) => { const v = CHECK ? hwLevels()[slug] : null; return Number.isInteger(v) ? v : fOffset(g); };
  // the grade's ladder: paper.fluency.ladder, else lessons/papers/fluency/<grade>.json (warmups-all, awsaj-fluency/1) for a
  // warm-up or homework with a fluency row
  function ladderUrl(F) {
    const g = F.generic; if (!g || !F.items.some(it => it.fluency)) return '';
    if (g.fluency && g.fluency.ladder) return g.fluency.ladder;
    return /^(PK|K|G[1-5])$/i.test(g.grade || '') && /warm|home/i.test(g.kind || g.title || '') ? 'lessons/papers/fluency/' + String(g.grade).toUpperCase() + '.json' : '';
  }
  function applyFluency(F, ladder) {
    const P = F.generic || {}; if (!ladder || !Array.isArray(ladder.levels) || !ladder.levels.length) return null;
    const max = ladder.levels.length, slug = lessonSlug(F);
    // the lesson's own level: paper.fluency.level, else the ladder's lessons map, else from the paper's fluency week
    const own = (P.fluency && +P.fluency.level) || (ladder.lessons && slug && +ladder.lessons[slug]) || (P.fluency_week && Math.ceil(P.fluency_week / 2)) || 0;
    if (!own) return null;
    const g = String(ladder.grade || P.grade || ''), base = Math.max(1, Math.min(max, own));
    const lv = Math.max(1, Math.min(max, base + hwOffset(g, slug))), L = ladder.levels[lv - 1] || {};
    const info = { grade: g, base, level: lv, max, name: L.name || '' };
    const row = F.items.map((it, i) => it.fluency ? i : -1).filter(i => i >= 0);
    // Support keeps the Support pool (its pictures and number ranges)
    const src = /support/i.test(P.level || '') && (L.items_support || []).length ? L.items_support : L.items || [];
    // a Common Core ladder (build_nf_ccss.py: skill_info) swaps the row at the lesson's own level too: the papers were
    // built from the old White Rose year plan (11s, 12s), the ladder is the new order (20 Dec)
    if ((lv === base && !ladder.skill_info) || !row.length || !src.length) return info;
    // a fixed order for this paper (a small seeded shuffle), then as many as the row has
    let seed = [...String(F.generic.title || '') + String(F.generic.subtitle || '') + lv].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7);
    const pool = src.slice(); for (let i = pool.length - 1; i > 0; i--) { seed = (seed * 1103515245 + 12345) >>> 0; const j = seed % (i + 1); [pool[i], pool[j]] = [pool[j], pool[i]]; }
    row.forEach((ix, k) => { const old = F.items[ix], nw = pool[k % pool.length];
      F.items[ix] = Object.assign({}, nw, { n: old.n, id: (old.id || 'f') + '-L' + lv, _sec: old._sec, _col: old._col, fluency: nw.fluency || { stage: L.stages && L.stages[0] } }); });
    return info;
  }
  const fluencyBar = (info, print, small) => !info ? '' : `<div class="pp-flu${print ? ' ptools-flu' : ''}${small ? ' pp-flu-s' : ''}" data-grade="${esc(info.grade)}" data-base="${info.base}" data-level="${info.level}" data-max="${info.max}">` +
    `<span>${small ? `Level ${info.level}` : `<b>Fluency row</b> level ${info.level} of ${info.max}`}${small ? '' : info.level === info.base ? ' (the lesson\'s level)' : ` (${Math.abs(info.level - info.base)} ${info.level < info.base ? 'easier' : 'harder'})`}</span>` +
    (CHECK ? '</div>' : `<button type="button" data-flu="-1"${info.level <= 1 ? ' disabled' : ''}>Easier</button><button type="button" data-flu="0"${info.level === info.base ? ' disabled' : ''}>Same</button>` +
    `<button type="button" data-flu="1"${info.level >= info.max ? ' disabled' : ''}>Harder</button></div>`);
  // a press: one more level (from where it is now), or back to the lesson's level; then the page is built and fitted again
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-flu]'); if (!b) return;
    const bar = b.closest('.pp-flu'), g = bar.dataset.grade, step = +b.dataset.flu, base = +bar.dataset.base, max = +bar.dataset.max;
    const now = +bar.dataset.level, next = step ? Math.max(1, Math.min(max, now + step)) : base;
    try { localStorage.setItem(FKEY(g), String(next - base)); } catch (x) { }
    e.preventDefault(); e.stopPropagation(); location.reload(); }, true);

  /* ---------------------------------------------------------------- 1b. the paper's own question, laid out for the slide
     The cut-outs are portrait cards, small on a 16:9 slide. When the paper has its HTML twin (standard-pre.html, A.html,
     rung-pre.html), each question is rebuilt from it in the paper's order: its drawings (.vis, drawn as big as the room
     allows), its answer lines (.ans, with the joined digit box) and its choices to circle. The paper's answers (data-an)
     only give the number of digit spaces in the student view; the key view writes them in red, shown on the last step.
     26 Dec: its other lines too: words to circle in a line (.frame .pick), a calculation (.cq, .big), lettered choices (.chl5),
     a line to write on (.wline), a box to draw in, a drawing on its own. 327 questions made only of these had no parts and fell
     back to the cut-out, which the live site does not have: a blank slide. 839 more showed without their "Yes No" or answer box.
     No twin, or a different number of questions: the cut-out picture. */
  const LINES = '.vis, .ans, .choices, .chl5, .frame, .cq, .big, .wline, .drawbox, svg, p';
  async function paperCells(F, n, isKey) {
    const h = String(F.paper || '').replace(/\.pdf$/i, '.html');
    if (!/\.html$/.test(h)) return null;
    let txt; try { const r = await fetch(site(/^lessons\//.test(h) ? h : 'lessons/tests/' + h), { cache: 'no-cache' }); if (!r.ok) return null; txt = await r.text(); } catch (e) { return null; }
    const doc = new DOMParser().parseFromString(txt, 'text/html');
    const cells = [...doc.querySelectorAll('.cell[data-q]')];
    if (cells.length !== n) return null;
    // the paper's next line in this question already has a box or choices for the answer
    const answerAfter = el => { const l = [...el.closest('.cell').querySelectorAll('.ans, .frame, .choices, .chl5, .drawbox, svg')]; return l.some(x => el.compareDocumentPosition(x) & 4 && (!x.matches('.frame, .ans') || x.querySelector('.box, .pick'))); };
    // the key: the words to circle that the paper's own key rings in red (_kit/tests/key_rings.py writes rings.json)
    const PICK = '.pick, span[style*="border:1px solid"]';
    let rings = null;
    if (isKey && cells.some(c => c.querySelector(PICK))) try { rings = (await getJSON(site('lessons/paper/rings.json')))[h.replace(/^lessons\/tests\//, '').replace(/\.html$/, '')]; } catch (e) { rings = null; }
    const numOf = c => { const x = c.querySelector('.qh .num, .num'); return x ? x.textContent.trim() : ''; };
    return cells.map((c, ci) => {
      const parts = [], mine = [...c.querySelectorAll(PICK)], ring = rings && rings[ci + 1];
      if (ring && ring[0] === mine.map(x => x.textContent.trim()).join('|')) ring[1].forEach(i => mine[i].setAttribute('data-ring', ''));
      c.querySelectorAll(LINES).forEach(el => {
        const up = el.parentElement.closest(LINES);
        if ((up && c.contains(up)) || el.closest('.qh, .prompt, .cpr')) return;
        if (el.matches('.vis, svg')) (el.matches('svg') ? [el] : [...el.querySelectorAll('svg')]).filter(sv => !sv.parentElement.closest('svg')).forEach(sv => {
          const f = fitSvg(sv); if (f) parts.push(f);
        });
        else if (el.matches('.wline')) parts.push({ t: 'wl' });
        else if (el.matches('.drawbox')) parts.push({ t: 'draw' });
        else if (el.matches('.choices, .chl5')) parts.push({ t: 'chs', list: [...el.querySelectorAll('.ch')].map(chText) });
        else {
          if (!el.textContent.trim() && !el.querySelector('.box, .wl')) return;
          const cl = el.cloneNode(true);
          cl.querySelectorAll('.box').forEach(b => {
            const an = (b.getAttribute('data-an') || '').trim(), dg = isDigits(an) ? an.replace(/,/g, '').length : 0;
            const t = doc.createElement('span'); t.innerHTML = dg ? digitBox(dg, isKey ? an : null, true) : wideBox(isKey ? an : null);
            b.replaceWith(...t.childNodes);
          });
          cl.querySelectorAll('svg').forEach(x => x.remove());
          // words to circle: .pick, or a word or sign with its own border ("50 (+) / (−) 16")
          cl.querySelectorAll(PICK).forEach(x => { x.className = 'pp-pick' + (x.hasAttribute('data-ring') ? ' pp-right' : ''); x.removeAttribute('data-ring'); });
          cl.querySelectorAll('.wl').forEach(x => { x.className = 'pp-wl'; });
          // a calculation the paper leaves room under ("85 cm − 13 cm =") gets its answer box on the slide
          if (/=\s*$/.test(cl.textContent) && !cl.querySelector('.pp-box') && !answerAfter(el)) cl.insertAdjacentHTML('beforeend', ' ' + wideBox(null));
          cl.querySelectorAll('*').forEach(x => { x.removeAttribute('style'); x.removeAttribute('data-an'); });
          parts.push({ t: 'ans', h: cl.innerHTML });
        }
      });
      return { num: numOf(c), parts };
    });
  }

  // a drawing, ready to scale: no inline size, a viewBox, its own size as width/height (the aspect for the layout)
  function fitSvg(sv) {
    const vb = (sv.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
    sv.removeAttribute('style'); sv.querySelectorAll('[data-an]').forEach(x => x.removeAttribute('data-an'));
    if (vb.length === 4 && vb[2] > 0) { sv.setAttribute('width', vb[2]); sv.setAttribute('height', vb[3]); }
    else { const w = +sv.getAttribute('width'), hh = +sv.getAttribute('height'); if (!(w > 0 && hh > 0)) return null; sv.setAttribute('viewBox', `0 0 ${w} ${hh}`); }
    return { t: 'fig', h: sv.outerHTML, ar: (+sv.getAttribute('width')) / (+sv.getAttribute('height') || 1) };
  }
  /* a generic item's answer area as the paper prints it (item.work, PAPER_ITEM_FORMAT.md): answer lines with joined
     digit boxes (data-n digit spaces; 0 = a box for a word or sign), words to circle in place (.pick), choices to circle
     (.choices .ch), write lines (.wline) and drawings (.vis svg), in the paper's order, after the focus drawing (svg).
     Key view only: box_answers fill the boxes (red, shown at the last step), pick_answers mark the right words.
     The words between the blocks are part of the question too (5 Dec: only the elements were read, so the text between
     them was dropped, and a fraction or a box outside a block lost its own element: "Is 1 2" with no bar and no
     "shaded? Circle.", "A hexagon has" with no box and no "sides."). An item's prompt may run on into its work:
       - its run-on words before the work's first block, with no answer box, word to circle or drawing in them
         ("Write 7 tenths" <br> "as a decimal.", "Is" "1/2 shaded? Circle.", "What number is" "IV?") finish the question
         line: they are returned as lead, the HTML the card writes after the prompt (a <br> before them kept);
       - any other run of words (text, inline elements, a box, a fraction; "<box> sides.") is one answer line of its own,
         in its place, whole, a <br> at either end dropped.
     Returns {parts, lead}. lessons/_kit/tests/check_prompt_text.js checks every landed item; warmup/fit.py models it. */
  const BLOCK = /^(p|div|ul|ol|table|h[1-6]|svg)$/i;
  function workParts(o, isKey) {
    const parts = [], BA = (isKey && o.box_answers) || [], PA = (isKey && o.pick_answers) || [];
    const doc = new DOMParser().parseFromString(`<div id="w">${o.svg ? `<div class="vis">${o.svg}</div>` : ''}${o.work || ''}</div>`, 'text/html');
    const W = doc.getElementById('w'), pic = o.svg ? W.firstElementChild : null;      // the item's drawing, before its work
    let bi = 0, pi = 0, run = null, lead = '';
    const blocks = [], isBr = n => !!n && n.nodeType === 1 && n.tagName.toLowerCase() === 'br';
    const endRun = () => {
      const r = run; run = null;
      if (!r) return;
      const br = isBr(r.firstChild);
      while (isBr(r.firstChild)) r.firstChild.remove();
      while (isBr(r.lastChild)) r.lastChild.remove();
      if (!r.textContent.trim() && !r.querySelector('*')) return;
      if (blocks.every(b => b === pic) && !r.querySelector('.box, .pick, svg')) { lead = (br ? '<br>' : ' ') + r.innerHTML; return; }
      blocks.push(r);
    };
    [...W.childNodes].forEach(n => {
      if (n.nodeType === 1 && BLOCK.test(n.tagName)) { endRun(); blocks.push(n); return; }
      if (n.nodeType !== 1 && n.nodeType !== 3) return;                 // a comment
      if (!run) run = doc.createElement('p');
      run.appendChild(n);
    });
    endRun();
    // M13: a sequence line followed by a line with only its box ("2, 4, 6," / [box], data from before 10 Dec): one line
    for (let i = 0; i + 1 < blocks.length; i++) { const a = blocks[i], b = blocks[i + 1];
      if (a === pic || b === pic || a.tagName !== 'P' || b.tagName !== 'P' || !/(?:\d[\d,.]*\s*,\s*){2,}$/.test(a.textContent.trim())) continue;
      if (!b.querySelector('.box') || b.textContent.trim() || [...b.children].some(c => !c.matches('.box'))) continue;
      a.appendChild(doc.createTextNode(' ')); while (b.firstChild) a.appendChild(b.firstChild); a.normalize(); blocks.splice(i + 1, 1); }
    blocks.forEach(el => {
      if (el.matches('.vis') || el.matches('svg')) { (el.matches('svg') ? [el] : [...el.querySelectorAll('svg')].filter(sv => !sv.parentElement.closest('svg'))).forEach(sv => { const f = fitSvg(sv); if (f) parts.push(f); }); return; }
      if (el.matches('.choices')) { parts.push({ t: 'chs', list: [...el.querySelectorAll('.ch')].map(chText) }); return; }
      if (el.matches('.wline')) { parts.push({ t: 'wl' }); return; }
      const cl = el.cloneNode(true);
      seqWrapDom(cl, '.box');                       // M13: a sequence and its box in the missing place stay on one line
      cl.querySelectorAll('.box').forEach(b => {
        const n = +b.getAttribute('data-n') || 0, an = isKey ? String(BA[bi] || '') : null; bi++;
        const t = doc.createElement('span'); t.innerHTML = n ? digitBox(n, an || null, true) : wideBox(an || null);
        b.replaceWith(...t.childNodes);
      });
      cl.querySelectorAll('.pick').forEach(x => { x.className = 'pp-pick' + (PA.indexOf(pi) >= 0 ? ' pp-right' : ''); pi++; });
      cl.querySelectorAll('svg').forEach(sv => { const f = fitSvg(sv); if (f) { const t = doc.createElement('span'); t.className = 'pp-isvg'; t.innerHTML = f.h; sv.replaceWith(t); } });
      parts.push({ t: 'ans', h: cl.innerHTML });
    });
    return { parts, lead };
  }

  /* the shared clock (Tim, 4 Dec: one clock drawing everywhere; hour hand blue and short, minute hand red, numbers
     never hidden): an older clock drawing in a paper (a face with 12, 3, 6 and 9, and two hands from the centre) is
     read for its time and drawn again with window.AwsajClock.clockSVG (lessons/paper/clock.js) */
  const isClockSvg = h => /<circle/.test(h) && ['12', '3', '6', '9'].every(n => h.indexOf('>' + n + '<') >= 0);
  function newClock(sv) {
    if (!window.AwsajClock || !isClockSvg(sv) || /class="aclock"/.test(sv)) return sv;
    const c = sv.match(/<circle[^>]*\bcx="([\d.]+)"[^>]*\bcy="([\d.]+)"/); if (!c) return sv;
    const cx = +c[1], cy = +c[2], hands = [];
    sv.replace(/<line\b[^>]*>/g, ln => { const g = k => { const m = ln.match(new RegExp('\\b' + k + '="([-\\d.]+)"')); return m ? +m[1] : NaN; };
      let [x1, y1, x2, y2] = ['x1', 'y1', 'x2', 'y2'].map(g); if (Math.hypot(x2 - cx, y2 - cy) < Math.hypot(x1 - cx, y1 - cy)) [x1, y1, x2, y2] = [x2, y2, x1, y1];
      if (Math.hypot(x1 - cx, y1 - cy) < 1.5) hands.push({ len: Math.hypot(x2 - cx, y2 - cy), w: g('stroke-width') || 1, ang: (Math.atan2(x2 - cx, cy - y2) * 180 / Math.PI + 360) % 360 });
      return ln; });
    if (hands.length !== 2) return sv;
    hands.sort((a, b) => a.len - b.len);                     // the hour hand is the shorter one
    const m = Math.round(hands[1].ang / 6) % 60; let h = Math.round((hands[0].ang - m * 0.5) / 30) % 12; if (h <= 0) h += 12;
    return window.AwsajClock.clockSVG(h, m, { size: 200 });
  }
  const clocksIn = x => String(x == null ? '' : x).replace(/<svg\b[\s\S]*?<\/svg>/g, newClock);
  /* small grids, graphs and charts on cards (Tim, 4 Dec, mockup handoff/mockups/coord-grid/C-question-left.png): the
     question and its answer boxes in a left column, the drawing big on the right at the card's full height; the x axis
     blue (#1565C0), the y axis red (#D32F2F), as in the Grid map tool; axis labels at least the answer digits' size
     (sizeAxisLabels, once the slide or page is laid out). A grid: 6 or more light grid lines and two axes; a graph or
     chart: two axes and bars, or a prompt about a graph, chart or what people chose. */
  const XC = '#1565C0', YC = '#D32F2F';
  function chartSvg(sv, prompt) {
    if (!/^\s*<svg[\s>]/i.test(sv || '') || isClockSvg(sv)) return null;
    const doc = new DOMParser().parseFromString(sv, 'image/svg+xml'), root = doc.documentElement;
    if (!root || root.nodeName !== 'svg') return null;
    const num = (e, k) => parseFloat(e.getAttribute(k));
    const lines = [...root.querySelectorAll('line')], dark = l => /^#(222|000|111|333)/i.test(l.getAttribute('stroke') || '') && num(l, 'stroke-width') >= 1.8;
    const hx = lines.filter(l => dark(l) && Math.abs(num(l, 'y1') - num(l, 'y2')) < 0.5 && Math.abs(num(l, 'x2') - num(l, 'x1')) > 60);
    const vy = lines.filter(l => dark(l) && Math.abs(num(l, 'x1') - num(l, 'x2')) < 0.5 && Math.abs(num(l, 'y2') - num(l, 'y1')) > 60);
    const light = lines.filter(l => /#c9d3de|#ccc|#ddd|#d0d7e1/i.test(l.getAttribute('stroke') || '')).length;
    const bars = root.querySelectorAll('rect').length, about = /graph|chart|chose|(?:pictogram|picture graph)|tally|table/i.test(prompt || '') && !/place.value/i.test(prompt || '');
    // a table chart (tally, pictogram) has no axes: the same layout, nothing to colour
    if (!hx.length || !vy.length) return about && bars >= 2 ? new XMLSerializer().serializeToString(root) : null;
    const isGrid = light >= 6, isChart = bars >= 2 || about;
    if (!isGrid && !isChart) return null;
    // the axes: the lowest long horizontal line (x) and the leftmost long vertical line (y)
    const X = hx.sort((a, b) => num(b, 'y1') - num(a, 'y1'))[0], Y = vy.sort((a, b) => num(a, 'x1') - num(b, 'x1'))[0];
    const ax = num(X, 'y1'), ay = num(Y, 'x1');
    X.setAttribute('stroke', XC); X.setAttribute('stroke-width', Math.max(3.5, num(X, 'stroke-width') * 1.4));
    Y.setAttribute('stroke', YC); Y.setAttribute('stroke-width', Math.max(3.5, num(Y, 'stroke-width') * 1.4));
    // arrowheads at the axes' ends take their axis's colour
    root.querySelectorAll('polygon').forEach(pg => { const pts = (pg.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number);
      const ys = pts.filter((v, i) => i % 2), xs = pts.filter((v, i) => !(i % 2));
      if (ys.every(v => Math.abs(v - ax) < 9)) pg.setAttribute('fill', XC); else if (xs.every(v => Math.abs(v - ay) < 9)) pg.setAttribute('fill', YC); });
    // labels: under the x axis blue, left of the y axis red (bold, marked to be sized later)
    root.querySelectorAll('text').forEach(t => { const x = num(t, 'x'), y = num(t, 'y'), w = t.textContent.trim();
      if (!/^-?[\d.,]+$|^[xy]$/i.test(w)) return;
      if (y > ax + 2 && (/^x$/i.test(w) || x >= ay - 2)) { t.setAttribute('fill', XC); t.setAttribute('class', 'pp-axl'); t.setAttribute('font-weight', '700'); }
      else if (x < ay - 2 || /^y$/i.test(w)) { t.setAttribute('fill', YC); t.setAttribute('class', 'pp-axl'); t.setAttribute('font-weight', '700'); } });
    // the axis letters at the axes' ends (clear of the numbers once they grow); a big point
    const xR = Math.max(num(X, 'x1'), num(X, 'x2')), yT = Math.min(num(Y, 'y1'), num(Y, 'y2'));
    root.querySelectorAll('text').forEach(t => { const w = t.textContent.trim();
      if (w === 'x') { t.setAttribute('x', xR + 14); t.setAttribute('y', ax); t.setAttribute('text-anchor', 'start'); t.setAttribute('dominant-baseline', 'central'); }
      if (w === 'y') { t.setAttribute('x', ay); t.setAttribute('y', yT - 14); t.setAttribute('text-anchor', 'middle'); } });
    if (isGrid) root.querySelectorAll('circle').forEach(c => { const r = num(c, 'r'), f = (c.getAttribute('fill') || '').toLowerCase();
      if (r > 0 && r < 12 && f && f !== 'none' && !/^#?fff/.test(f) && f !== 'white') c.setAttribute('r', (r * 1.8).toFixed(1)); });
    return new XMLSerializer().serializeToString(root);
  }
  /* the axis labels at least as big as the answer digits (px on screen), then the drawing's viewBox around its ink so
     the bigger labels are not cut off. digitPx: the rendered height of an answer digit's font. */
  const gapOf = (ts, key) => { const v = ts.map(t => parseFloat(t.getAttribute(key))).sort((a, b) => a - b), d = v.slice(1).map((x, i) => x - v[i]).filter(x => x > 1); return d.length ? Math.min(...d) : 1e9; };
  function sizeAxisLabels(sv, digitPx) {
    const vb = (sv.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number); if (vb.length !== 4 || !digitPx) return;
    for (let k = 0; k < 3; k++) {
      const r = sv.getBoundingClientRect(), v = (sv.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
      const sc = Math.min(r.width / v[2], r.height / v[3]); if (!(sc > 0)) return;
      // never so big that neighbouring numbers touch: at most 85% of the spacing between them
      const lab = [...sv.querySelectorAll('text.pp-axl')].filter(t => /^-?[\d.,]+$/.test(t.textContent.trim()));
      const xs = lab.filter(t => t.getAttribute('fill') === XC), ys = lab.filter(t => t.getAttribute('fill') === YC);
      const cap = t => t.getAttribute('fill') === XC ? (xs.length > 1 ? gapOf(xs, 'x') / Math.max(1, ...xs.map(u => u.textContent.trim().length * 0.6)) : 1e9) : (ys.length > 1 ? gapOf(ys, 'y') : 1e9);
      sv.querySelectorAll('text.pp-axl').forEach(t => { const f = parseFloat(t.getAttribute('font-size')) || 16; const want = Math.min(digitPx / sc, 0.85 * cap(t));
        if (want > f) t.setAttribute('font-size', want.toFixed(1)); });
      try { const b = sv.getBBox(), pad = 4; sv.setAttribute('viewBox', `${(b.x - pad).toFixed(1)} ${(b.y - pad).toFixed(1)} ${(b.width + 2 * pad).toFixed(1)} ${(b.height + 2 * pad).toFixed(1)}`); } catch (e) { return; }
    }
  }

  /* ---------------------------------------------------------------- 2. one item -> the fields a view may show */
  // student view: ONLY the fields the format marks "all" (never answer, paper_answer, answer_full, steps, mistakes,
  // accept, picture_alt); key view adds them
  /* long additions and subtractions as a column problem (Tim, 4 Dec, Practice engine answers 4): "4,527 + 1,386 =" with
     both numbers 3 digits or more, in a grade that has learned the column method (Grade 2 up: White Rose Year 3), not
     in Quick facts (mental): place value headings, the numbers in their columns, the answer row under a line */
  let curGrade = '';
  const COLUMN_GRADES = /^G[2-5]$/;
  const COL_DW = { G2: 12 };   // G2 paper (Tim, 5 Dec): column digits 1.2 cm, so 2 column sums fit one page (warmup/fit.py COL_MM)
  const PVH = [['O', '#e04a3a'], ['T', '#f2b705'], ['H', '#3f9b3a'], ['Th', '#2f6fbd'], ['TTh', '#8e44ad'], ['HTh', '#d35400'], ['M', '#16a085']];
  function columnOf(o) {
    if (!COLUMN_GRADES.test(curGrade) || o.svg || o.image || o.choices.length || (o.work && o.work.trim()) || /fact/i.test(o.sec || '')) return null;
    const m = String(o.prompt).match(/^\s*(\d{1,3}(?:,\d{3})+|\d{3,})\s*([+\-−–])\s*(\d{1,3}(?:,\d{3})+|\d{3,})\s*=\s*\??\s*$/);
    if (!m) return null;
    const a = m[1].replace(/,/g, ''), b = m[3].replace(/,/g, ''); if (a.length < 3 || b.length < 3) return null;
    return { a, b, op: /[+]/.test(m[2]) ? '+' : '−' };
  }
  /* an answer slot in the picture (Tim, 5 Dec, night): one box (rect data-q) or a fraction slot (g data-qf: boxes
     data-qp w / n / d, one dashed space per digit). The key's answer in red, in place (.pp-kd: shown with the answer). */
  function slotKey(svg, ans) {
    const num = (t, a) => { const m = new RegExp('(?:^|\\s)' + a + '="(-?[\\d.]+)"').exec(t); return m ? +m[1] : 0; };
    const txt = (t, v) => { const x = num(t, 'x'), y = num(t, 'y'), w = num(t, 'width'), h = num(t, 'height'), fs = Math.min(h * .72, w / Math.max(1, String(v).length) * 1.5);
      return `<text class="pp-kd" x="${(x + w / 2).toFixed(1)}" y="${(y + h / 2 + fs * .35).toFixed(1)}" font-family="Andika, sans-serif" font-size="${fs.toFixed(1)}" font-weight="700" fill="#C62828" text-anchor="middle">${esc(v)}</text>`; };
    if (/data-qf="/.test(svg)) {
      const m = /^\s*(?:(\d+)\s+)?(\d+)\s*\/\s*(\d+)\s*$/.exec(ans) || [], part = { w: m[1] || '', n: m[2] || '', d: m[3] || '' };
      return svg.replace(/<rect\b[^>]*\bdata-qp="([wnd])"[^>]*\/>/g, (t, k) => t + (part[k] ? txt(t, part[k]) : ''));
    }
    return svg.replace(/<rect\b[^>]*\bdata-q="[^"]*"[^>]*\/>/, t => t + (ans ? txt(t, ans) : ''));
  }
  /* a drawing's labels and bars put right before it is shown (audit 6, 22 Dec):
       - labels in one row that run into each other ("100 g200 g300 g", "+1+1+1") get smaller letters until they fit;
       - a label past the drawing's edge ("ayer 1") widens the drawing's viewBox;
       - a fraction bar whose last cells were moved on their own goes back to one piece. */
  const CHW = { ' ': 0.27, ',': 0.33, '.': 0.35, m: 0.93, '1': 0.605 }, labW = (t, fs) => [...t].reduce((a, c) => a + (CHW[c] || 0.605), 0) * fs;
  function tidySvg(h) {
    if (!/^\s*<svg[\s>]/i.test(h || '') || !/<text|data-bar=/.test(h)) return h;
    const doc = new DOMParser().parseFromString(h, 'image/svg+xml'), root = doc.documentElement; if (!root || root.nodeName !== 'svg') return h;
    let ch = false; const num = (e, k) => parseFloat(e.getAttribute(k)), bars = {};
    const big = () => Math.max(1, ...[...root.querySelectorAll('text')].map(t => num(t, 'font-size') || 0)), f0 = big();
    root.querySelectorAll('g[transform] > rect[data-bar]').forEach(r => { const g = r.parentNode, b = r.dataset.bar, t = g.getAttribute('transform');
      if (!/^translate\([-\d.]+,0\)$/.test(t)) return; if (bars[b] == null) bars[b] = t; else if (bars[b] !== t) { g.setAttribute('transform', bars[b]); ch = true; } });
    [root, ...root.querySelectorAll('svg')].forEach(sv => { const rows = {};
      [...sv.children].forEach(t => { if (t.nodeName !== 'text' || t.children.length || t.hasAttribute('transform') || t.getAttribute('text-anchor') !== 'middle') return;
        const s = t.textContent.trim(), fs = num(t, 'font-size'), x = num(t, 'x'); if (s.length < 2 || !(fs > 0) || isNaN(x)) return;
        const k = t.getAttribute('y') + '|' + fs; (rows[k] = rows[k] || []).push({ t, x, fs, w: labW(s, fs) }); });
      Object.values(rows).forEach(R => { R.sort((a, b) => a.x - b.x);
        const k = Math.min(1, ...R.slice(1).map((b, i) => { const a = R[i], half = (a.w + b.w) / 2; return b.x - a.x < half - 2 ? (b.x - a.x) / (half + 0.3 * a.fs) : 1; }));
        if (k < 1) { ch = true; R.forEach(r => { r.fs *= Math.max(0.55, k); r.w *= Math.max(0.55, k); r.t.setAttribute('font-size', r.fs.toFixed(1)); }); }
        const vb = (root.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number); if (sv !== root || vb.length !== 4) return;
        const l = Math.min(...R.map(r => r.x - r.w / 2)), e = Math.max(...R.map(r => r.x + r.w / 2));
        if (l < vb[0] - 2 || e > vb[0] + vb[2] + 2) { const x0 = Math.min(vb[0], l - 3), x1 = Math.max(vb[0] + vb[2], e + 3); ch = true;
          root.setAttribute('viewBox', [x0, vb[1], x1 - x0, vb[3]].map(v => +v.toFixed(1)).join(' ')); root.setAttribute('width', (x1 - x0).toFixed(1)); } }); });
    const f1 = big(); if (f1 < f0) root.setAttribute('data-labk', (f1 / f0).toFixed(2));
    return ch ? new XMLSerializer().serializeToString(root) : h;
  }
  function pickItem(it, isKey) {
    const ra = it.read_aloud || it.help || '';
    const o = { id: it.id, n: it.n, prompt: plain(it.prompt), image: it.image || '', svg: tidySvg(clocksIn(it.svg || '')), kind: it.kind || '',
      choices: Array.isArray(it.choices) ? it.choices.map(c => isSvg(c) ? tidySvg(clocksIn(c)) : c) : [], boxes: it.boxes || 0, frac_boxes: Array.isArray(it.frac_boxes) ? it.frac_boxes : null, answer_line: it.answer_line || '',
      read_aloud: ra, ccss: it.ccss || [], source_lesson: it.source_lesson || null,
      teacher: it.teacher || {}, supports: it.supports || {}, nowrite: it.nowrite || null, sec: it._sec || '', col: it._col || '',
      work: typeof it.work === 'string' ? it.work : null, pic_mm: +it.pic_mm || 0, pic_span: +it.pic_span || 0, display: it.display || '',
      inline: !!it.inline_answer && /\bdata-(?:qf?|write)="/.test(it.svg || '') };
    if (typeof o.source_lesson === 'string') o.source_lesson = { title: o.source_lesson.replace(/-/g, ' '), url: '/lessons/' + o.source_lesson + '/' };
    // a drawing's key-only parts (class "pp-add": the ten that is added on a step) are left out of the student view
    if (!isKey && o.svg) o.svg = o.svg.replace(/<[a-z]+\b[^>]*\bclass="[^"]*\bpp-add\b[^"]*"[^>]*?(\/>|>[^<]*<\/[a-z]+>)/gi, '');
    if (isKey) Object.assign(o, { answer: it.answer, paper_answer: it.paper_answer, answer_full: it.answer_full, steps: it.steps, mistakes: it.mistakes,
      picture_alt: it.picture_alt || (typeof it.picture === 'string' ? it.picture : ''), box_answers: it.box_answers, pick_answers: it.pick_answers });
    if (o.svg && !o.pic_mm) { const c = chartSvg(o.svg, o.prompt); if (c) { o.svg = c; o.side = true; } }
    // the answer place is in the picture (inline_answer, warmup/slots.py): the key writes the answer into it
    if (isKey && o.inline) o.svg = slotKey(o.svg, String(it.paper_answer != null && it.paper_answer !== '' ? it.paper_answer : it.answer == null ? '' : it.answer));
    o.column = columnOf(o);
    if (o.work != null) { const w = workParts(o, isKey); o.parts = w.parts; o.lead = w.lead; }
    return o;
  }
  // a choice may be words, marked-up words or a drawing (the warm-up builder writes <span> and <svg> choices)
  // a choice that is ONE stacked fraction (data-fr="3/4"; a mixed number may come as data-v="1 4/8" round its .frac):
  // its value, so it reads 1/2, not 12 (and frFace draws it with its bar; 5 Dec: "2 2/8" printed "2&#8202;28")
  const frOf = x => { x = String(x == null ? '' : x); const m = /data-fr="([^"]+)"/.exec(x) || (/class="frac"/.test(x) && /data-v="((?:\d+ )?\d+\/\d+)"/.exec(x)); return m ? m[1] : ''; };
  const plain = x => { const t = plain0(x), fr = frOf(x);
    return fr && t.replace(/\s/g, '') === fr.replace(/[\s/]/g, '') ? fr : t; };
  // strips real tags only (a letter or / after <), so a prompt like "Write <, > or =." keeps its signs (it printed "Write  or =.");
  // a character reference (&#8202;, a hair space) is read as its character, not printed as its letters
  const plain0 = x => String(x == null ? '' : x).replace(/<\/?[a-z][^>]*>/gi, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&#(\d+);/g, (m, d) => String.fromCodePoint(+d)).replace(/&#x([0-9a-f]+);/gi, (m, d) => String.fromCodePoint(parseInt(d, 16))).replace(/&amp;/g, '&').trim();
  // the whole question line as words (the guide's intro, the notes): the prompt and its run-on words (workParts lead)
  const words0 = o => (o.prompt + (o.lead ? ' ' + plain0(o.lead.replace(/<span class="fn">([^<]*)<\/span><span class="fd">([^<]*)<\/span>/g, '$1/$2').replace(/<br>/g, ' ')) : '')).replace(/\s+/g, ' ').trim();
  const isSvg = x => /^\s*<svg[\s>]/i.test(String(x || ''));
  // a stacked fraction choice (data-fr="3/4" or "1 3/4", warm-up banks): drawn with its bar, from the numbers only
  const frFace = x => { const m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(frOf(x)); return m && `<span class="pp-fr">${m[1] ? esc(m[1]) : ''}<span class="frac"><i>${esc(m[2])}</i><u>${esc(m[3])}</u></span></span>`; };
  // a picture WITH its number (Support banks: base-ten blocks or a ten frame, the number under or over it, as
  // <div style=..><svg>..</svg><span>83</span></div>): both, in the bank's order, the picture 12 mm tall on paper (one
  // scale for every choice of a question, so the rods match) and the number at the answer line's size (it printed only
  // the number, 5 Dec). fit.py Card._circle measures it the same way.
  const isPicCh = x => !isSvg(x) && /^\s*<div\b[^>]*>[\s\S]*<svg[\s>]/i.test(String(x || ''));
  const picFace = x => '<span class="pp-chpic">' + String(x).replace(/^\s*<div\b[^>]*>|<\/div>\s*$/gi, '').split(/(<svg\b[\s\S]*?<\/svg>)/i)
    .map(p => /^<svg/i.test(p) ? `<span class="pp-cpic">${p}</span>` : plain(p) ? `<span class="pp-cnum">${esc(plain(p))}</span>` : '').join('') + '</span>';
  const chFace = x => (isSvg(x) ? `<span class="pp-chsvg">${x}</span>` : isPicCh(x) ? picFace(x) : frFace(x) || esc(plain(x)));
  // the right choice: an index (warm-up builder) or the choice's words
  const rightIx = o => typeof o.answer === 'number' ? o.answer : o.choices.findIndex(c => plain(c).toLowerCase() === String(o.answer).toLowerCase());
  // the key's steps: the builder's own steps, else the parts of answer_full (no invented working), then the answer
  function stepsOf(o) {
    const ans = String(o.paper_answer != null && o.paper_answer !== '' ? o.paper_answer : o.answer == null ? '' : o.answer).trim();
    if (Array.isArray(o.steps) && o.steps.length) return o.steps.slice();
    const out = [];
    if (o.choices.length) {
      const i = rightIx(o), M = o.mistakes || {}, circle = o.kind === 'circle';
      if (typeof M === 'string') out.push({ do: 'Watch for', change: M });
      else o.choices.forEach((c, j) => { const w = plain(c); if (j !== i && M[w]) out.push({ do: (circle ? w : String.fromCharCode(65 + j) + ', ' + w) + ' is a mistake', change: M[w] }); });
      const face = i >= 0 && !isSvg(o.choices[i]) ? plain(o.choices[i]) : String(o.paper_answer || o.answer);
      out.push(i >= 0 ? `Answer: ${circle ? face : String.fromCharCode(65 + i) + ', ' + face}` : `Answer: ${o.answer}`);
      return out;
    }
    let parts = String(o.answer_full || '').split(/\s+·\s+/).map(s => s.trim()).filter(Boolean);
    if (parts.length === 1) {
      let m = parts[0].match(/^(.+?)\s*\((.+)\)$/);
      if (m) parts = [m[2].charAt(0).toUpperCase() + m[2].slice(1), m[1]];
      else if (ans && parts[0].indexOf(ans + '. ') === 0 && parts[0].length > ans.length + 2) parts = [parts[0].slice(ans.length + 2), ans];
    }
    out.push(...parts);
    const last = out[out.length - 1] || '';
    if (ans && !/answer/i.test(last) && last !== ans) out.push(ans);
    if (out.length) out[out.length - 1] = /answer/i.test(out[out.length - 1]) ? out[out.length - 1] : 'Answer: ' + out[out.length - 1];
    return out;
  }

  /* ---------------------------------------------------------------- 3. drawing */
  /* M13 (Tim, 10 Dec, option B): in a sequence or counting pattern with a missing number, the answer box sits IN the
     sequence at the missing place ("4,000, 5,000, 6,000, [box]"; "35, [box], 45, 50") and stays on one line with the
     numbers: the run of numbers and blanks is one unbreakable piece (.pp-seq, white-space: nowrap), so the box never
     wraps off alone; a card too narrow for it takes more columns (lay() reads its min-content width), else the run goes
     under the words as a whole. No space between a box and the comma after it ("[box], 45", not "[box] , 45").
     warmup/fit.py Card measures the run the same way (('seq', ...) answer-line items). */
  const SEQ_TOK = '(?:\\d{1,3}(?:,\\d{3})+|\\d+(?:\\.\\d+)?|_{3,})';
  const SEQ_RUN = new RegExp(SEQ_TOK + '(?:\\s*,\\s*' + SEQ_TOK + ')+(?:\\s*,)?', 'g');
  // a line split into [text, is a sequence run with a blank in it]
  const seqSplit = line => { const out = []; let at = 0; String(line).replace(SEQ_RUN, (m, i) => {
    if (!/_{3,}/.test(m)) return m;
    if (i > at) out.push([line.slice(at, i), false]); out.push([m.replace(/(_{3,})\s+(?=,)/g, '$1'), true]); at = i + m.length; return m; });
    if (at < line.length) out.push([line.slice(at), false]); return out; };
  // a quick fact that is a sequence with its blank at the end ("20, 30, 40,": K warm-up facts, warmup/render.py form seq):
  // its line with the blank, drawn in the question line itself (no answer line under it)
  const seqFact = o => !o.choices.length && !o.svg && !o.image && !o.parts && !o.column && o.kind !== 'fraction' &&
    (o.display === 'seq' && /_{3,}/.test(o.answer_line) ? o.answer_line : !o.answer_line && /^(?:\d[\d,.]*\s*,\s*){2,}$/.test(o.prompt) ? o.prompt + ' ___' : '');
  // the same in a work line (the paper's own HTML, workParts): the run of numbers and boxes (boxSel) round each box
  // becomes one span.pp-seq; player.js seqGlue does this on the slides
  const SEQ_NUM = '(?:\\d{1,3}(?:,\\d{3})+|\\d+(?:\\.\\d+)?)';
  const SEQ_BEFORE = new RegExp('(?:' + SEQ_NUM + '\\s*,\\s*)+$'), SEQ_AFTER = new RegExp('^(?:\\s*,\\s*' + SEQ_NUM + ')+(?:\\s*,)?');
  function seqWrapDom(root, boxSel) {
    const isBox = n => !!n && n.nodeType === 1 && n.matches(boxSel), isSep = n => !!n && n.nodeType === 3 && /^\s*,\s*$/.test(n.nodeValue);
    root.querySelectorAll(boxSel).forEach(j => {
      if (j.closest('.pp-seq, svg')) return;
      const run = [j];
      for (let t = j.nextSibling; isSep(t) && isBox(t.nextSibling); t = t.nextSibling.nextSibling) run.push(t, t.nextSibling);
      for (let t = j.previousSibling; isSep(t) && isBox(t.previousSibling); t = t.previousSibling.previousSibling) run.unshift(t.previousSibling, t);
      const pre = run[0].previousSibling, post = run[run.length - 1].nextSibling;
      const mb = pre && pre.nodeType === 3 ? SEQ_BEFORE.exec(pre.nodeValue) : null, ma = post && post.nodeType === 3 ? SEQ_AFTER.exec(post.nodeValue) : null;
      const prev = pre && pre.nodeType === 3 && !pre.nodeValue.trim() && pre.previousSibling && pre.previousSibling.nodeType === 1 && pre.previousSibling.classList.contains('pp-seq') ? pre.previousSibling : null;
      if (!mb && !ma && !prev) return;
      let g = prev;
      if (g) g.appendChild(pre);
      else { g = root.ownerDocument.createElement('span'); g.className = 'pp-seq'; run[0].before(g); }
      if (mb) { pre.nodeValue = pre.nodeValue.slice(0, mb.index); g.appendChild(root.ownerDocument.createTextNode(mb[0])); }
      run.forEach(n => g.appendChild(n));
      if (ma) { post.nodeValue = post.nodeValue.slice(ma[0].length); g.appendChild(root.ownerDocument.createTextNode(ma[0])); }
      g.childNodes.forEach(n => { if (n.nodeType === 3 && isBox(n.previousSibling)) n.nodeValue = n.nodeValue.replace(/^\s+(?=,)/, ''); });
    });
  }
  // the joined answer box (DESIGN_RULES 1, Option 2): one box, dashed dividers, one space per digit; keys in red
  // one space per digit: a decimal point or a clock's colon is written with the digit before it ("0." "0" "5", "7:" "1" "5"),
  // a minus sign with the digit after it (22 Dec: the key left these boxes empty)
  const cells = v => String(v).replace(/,/g, '').match(/[−-]?\d[.:]?|[<>=]/g) || [];
  function digitBox(n, digits, hide) {
    const d = digits == null ? [] : cells(digits);
    n = Math.max(n || d.length || 1, d.length);
    let h = '<span class="pp-box">';
    for (let i = 0; i < n; i++) { const c = d[d.length - n + i] || ''; h += `<i>${hide && c ? `<span class="pp-kd">${esc(c)}</span>` : esc(c)}</i>`; }
    return h + '</span>';
  }
  // a box for a word or expression answer (no digit spaces)
  const wideBox = t => `<span class="pp-box pp-wbox${String(t || '').length > 20 ? ' pp-wlong' : ''}"><i>${t ? `<span class="pp-kd">${esc(t)}</span>` : ''}</i></span>`;
  // the key: a paper whose one box for a word has no answer with it ("It is a [ ].", "hexagon"): the answer goes in the box,
  // when it is a word or two and says nothing the line already says
  const NOBOX = '<span class="pp-box pp-wbox"><i></i></span>';
  function fillWord(o) {
    const a = String(o.paper_answer || o.answer || '').trim().replace(/\.$/, ''), L = o.parts.filter(p => p.t === 'ans' && p.h.includes('pp-box')); if (!/^[a-z]+(?:[ -][a-z]+)?$/i.test(a) || L.length !== 1 || L[0].h.split('class="pp-box').length !== 2) return;
    const said = plain(L[0].h).toLowerCase().split(/[^a-z]+/); if (a.toLowerCase().split(/[ -]/).some(w => said.includes(w))) return;
    L[0].h = L[0].h.replace(NOBOX, wideBox(a));
  }
  const isDigits = s => /^\d[\d,]*$/.test(String(s || '').trim());
  // an answer the digit boxes can hold: a whole number, a decimal, a time, a number below 0, or a sign (<, > or =)
  const fitsBoxes = s => /^(?:[−-]?\d[\d,]*(?:[.:]\d+)?|[<>=])$/.test(String(s || '').trim());
  // the key: the right words to circle ("True" / "False") that the paper's own key does not ring (paperCells), read from the
  // answer: one part of the answer for each line of words, or, for "light, small, short", each word that is a whole part
  function markPicks(o) {
    const L = o.parts.filter(p => p.t === 'ans' && /class="pp-pick/.test(p.h)); if (!L.length || L.some(p => /pp-pick pp-right/.test(p.h))) return;
    const lc = x => plain(x).toLowerCase().replace(/[.\s]+$/, '').trim(), all = String(o.paper_answer != null && o.paper_answer !== '' ? o.paper_answer : o.answer), segs = all.split(/\s*(?:[;·|]|,(?!\d))\s*/).map(lc);
    const has = (a, x) => new RegExp('(^|[^a-z])' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^a-z])').test(a);
    const words = p => [...p.h.matchAll(/<span class="pp-pick">([^<]*)<\/span>/g)].map(m => lc(m[1])).filter(Boolean);
    const mark = (p, ok) => { if (words(p).every(ok)) return; p.h = p.h.replace(/<span class="pp-pick">([^<]*)<\/span>/g, (m, w) => lc(w) && ok(lc(w)) ? m.replace('"pp-pick"', '"pp-pick pp-right"') : m); };
    // one word of a line is named in its part of the answer, and only one: that word
    const one = (p, a) => { const W = words(p), in1 = W.filter(x => a === x || a.indexOf(x + '.') === 0), in2 = W.filter(x => has(a, x) && !W.some(y => y !== x && y.length > x.length && has(y, x) && has(a, y)));
      // "30 + / − 10 = ?" with the answer "30 − 10 = ?": the sign that makes the line in the answer
      const sg = p.h.match(/([\d,.]+)\s*<span class="pp-pick">([+−×÷-])<\/span>\s*\/\s*<span class="pp-pick">([+−×÷-])<\/span>\s*([\d,.]+)/), in3 = sg ? [sg[2], sg[3]].filter(x => a.replace(/\s/g, '').indexOf(sg[1] + x + sg[4]) >= 0) : [];
      const r = in3.length === 1 ? in3[0] : in1.length === 1 ? in1[0] : in2.length === 1 && /[a-z]/.test(in2[0]) ? in2[0] : null; if (r) mark(p, x => x === r); return !!r; };
    if (L.length > 1 && segs.length === L.length) { L.forEach((p, i) => one(p, segs[i])); return; }
    if (segs.length > 1 && L.some(p => words(p).some(x => segs.indexOf(x) >= 0))) { L.forEach(p => mark(p, x => segs.indexOf(x) >= 0)); return; }
    if (L.length === 1) one(L[0], lc(all));
  }
  // a question card drawn from the item (items with no cut-out): number, words, the focus picture, the answer room.
  // Key view only (o.answer is there): the right choice and the box digits are written in, shown at the last step.
  function card(o) {
    const key = o.answer != null, ri = key ? rightIx(o) : -2;
    // "Circle 2 numbers": an answer "550,000 and 1,500,000" (or "12, 24 and 36") rings each of them
    const both = key ? String(o.answer).split(/\s+and\s+|,\s+/).map(x => x.trim().toLowerCase()) : [];
    const right = (c, j) => key && (j === ri || (j == null && (plain(c).toLowerCase() === String(o.answer).toLowerCase() || (both.length > 1 && both.indexOf(plain(c).toLowerCase()) >= 0)))) ? ' class="pp-right"' : '';
    const kd = key && fitsBoxes(o.paper_answer || o.answer) ? String(o.paper_answer || o.answer) : null;
    let ans = '', cls = '';
    if (o.parts) {                                      // the paper's own question: drawings, answer lines, choices, in order
      if (key) { markPicks(o); fillWord(o); }
      const body = o.parts.map(pt => pt.t === 'fig' ? `<div class="pp-fig vis">${pt.h}</div>` : pt.t === 'ans' ? `<div class="pp-aline">${pt.h}</div>`
        : pt.t === 'wl' ? '<div class="pp-wline"></div>' : pt.t === 'draw' ? '<div class="pp-draw"></div>'
        : `<div class="pp-circle pp-chs">${pt.list.map(c => `<span${right(c)}>${chLine(c)}</span>`).join('')}</div>`).join('');
      const figs = o.parts.filter(pt => pt.t === 'fig').length, hasAns = o.parts.some(pt => pt.t !== 'fig');
      // the answer is written in the picture (or nowhere on the paper): the key gives it under the picture
      const ka = key && !hasAns ? (kd ? digitBox(0, kd, true) : wideBox(String(o.paper_answer || o.answer || ''))) : '';
      return `<div class="pp-card pp-wide pp-f${Math.min(figs, 3)}${hasAns ? '' : ' pp-noans'}"><div class="pp-ch"><span class="pp-n">${esc(o.n)}</span><span class="pp-pr">${esc(o.prompt)}${o.lead || ''}</span></div>` +
        body + (ka ? `<div class="pp-aline pp-konly${ka.replace(/<[^>]*>/g, '').length > 14 ? ' klong' : ''}">${ka}</div>` : '') + '</div>';
    }
    // a fraction answer (frac_boxes: digits in the whole number, the top, the bottom): stacked boxes with a fraction bar
    const fb = o.kind === 'fraction' && o.frac_boxes, fk = key ? /^\s*(?:(\d+)\s+)?(\d+)\s*\/\s*(\d+)\s*$/.exec(String(o.paper_answer || o.answer || '')) || [] : [];
    const sqf = seqFact(o);
    if (sqf) ans = '';                                      // a sequence fact (M13): its box is in the question line
    else if (o.inline && !o.choices.length) ans = '';            // the picture holds the answer box: no second box
    else if (fb) ans = `<div class="pp-aline">${fb[0] ? digitBox(fb[0], fk[1], true) : ''}<span class="pp-fbox">${digitBox(fb[1], fk[2], true)}<b></b>${digitBox(fb[2], fk[3], true)}</span></div>`;
    else if (o.column) {
      const C = o.column, kdig = kd ? String(kd).replace(/,/g, '') : '';
      const n = Math.max(C.a.length, C.b.length, Array.isArray(o.boxes) ? 0 : +o.boxes || 0, cells(kdig).length, C.op === '+' ? Math.max(C.a.length, C.b.length) : 0);
      const cell = (d, i) => `<i>${esc(d[d.length - n + i] || '')}</i>`;
      const row = (d, op) => `<div class="pp-crow"><b>${op || ''}</b>${[...Array(n).keys()].map(i => cell(d, i)).join('')}</div>`;
      const heads = [...Array(n).keys()].map(i => { const h = PVH[n - 1 - i] || ['', '#888']; return `<i style="--pv:${h[1]}">${h[0]}</i>`; }).join('');
      ans = `<div class="pp-column"${COL_DW[curGrade] ? ` style="--dw:${COL_DW[curGrade]}mm"` : ''}><div class="pp-crow pp-chead"><b></b>${heads}</div>${row(C.a)}${row(C.b, C.op)}<div class="pp-crule"></div>` +
        `<div class="pp-crow pp-cans"><b></b>${digitBox(n, kdig || null, true)}</div></div>`;
      cls = ' pp-hascol';
    } else if (o.kind === 'circle') { ans = `<div class="pp-circle">${o.choices.map((c, j) => `<span${right(c, j)}>${chFace(c)}</span>`).join('')}</div>`; cls = ' pp-hascircle'; }
    else if (o.choices.length) { ans = `<ol class="pp-choices">${o.choices.map((c, j) => `<li${right(c, j)}><b>${String.fromCharCode(65 + j)}</b>${chFace(c)}</li>`).join('')}</ol>`; cls = ' pp-haschoices'; }
    else if (o.answer_line) {
      // each blank its own joined box (boxes: a count, or one count per blank); the key fills them from the answer's numbers.
      // Coordinates "( ___ , ___ )": the x box blue and the y box red, with "x across" and "y up" under them (Tim, 4 Dec)
      const nb = (o.answer_line.match(/_{3,}/g) || []).length, nums = key ? String(o.paper_answer || o.answer || '').match(/\d[\d,]*/g) || [] : [];
      const xy = nb === 2 && /\(\s*_{3,}\s*,\s*_{3,}\s*\)/.test(o.answer_line);
      let bi = 0;
      const boxes = t => esc(t).replace(/_{3,}/g, () => { const i = bi++;
        const n = Array.isArray(o.boxes) ? o.boxes[i] : i ? 1 : o.boxes, d = nb > 1 ? (nums.length === nb ? nums[i] : null) : kd;
        const b = digitBox(n || (d ? cells(d).length : 1), d, true);
        return xy ? `<span class="pp-xy ${i ? 'pp-y' : 'pp-x'}">${b}<small>${i ? 'y up' : 'x across'}</small></span>` : b; });
      // a sequence with a blank (M13): the run of numbers and boxes is one unbreakable piece, the box in its place
      const segs = xy ? [[o.answer_line, false]] : seqSplit(o.answer_line);
      ans = `<div class="pp-aline${xy ? ' pp-xyline' : ''}">${segs.map(([t, q]) => q ? `<span class="pp-seq">${boxes(t)}</span>` : boxes(t)).join('')}</div>`;
    }
    else ans = `<div class="pp-aline">${digitBox(o.boxes, kd, true)}</div>`;
    if (o.side) cls += ' pp-side';
    if (o.inline && !ans) cls += ' pp-inl';           // the answer is written in the picture: the picture may grow more
    const pr = o.column ? (o.column.op === '+' ? 'Add.' : 'Subtract.') : o.prompt;
    const prH = sqf ? `<span class="pp-seq">${esc(sqf.replace(/(_{3,})\s+(?=,)/g, '$1')).replace(/_{3,}/, () => digitBox(o.boxes, kd, true))}</span>` : oneLine(esc(pr), /fact/i.test(o.sec || ''));
    return `<div class="pp-card${cls}${sqf ? ' pp-seqf' : ''}"${o.svg && o.pic_mm && o.pic_span > 1 ? ` data-span="${Math.round(o.pic_span)}"` : ''}><div class="pp-ch"><span class="pp-n">${esc(o.n)}</span><span class="pp-pr">${prH}</span></div>` +
      // a quick fact's picture (pic_mm: its height): drawn small, so the card stays a quick fact; --pw its width at that
      // height (PK4 to G2 print it beside the answer box when both fit the card's width, else above it: PRINT_CSS .pfside);
      // pic_span 2 (data-span): the fact takes 2 columns of the facts grid, so a wide picture has its box beside it
      (o.svg ? (o.pic_mm ? `<div class="pp-fpic" style="--ph:${o.pic_mm}mm${fpicW(o)}" data-ph="${o.pic_mm}">${o.svg}</div>` : `<div class="pp-fig vis">${o.svg}</div>`) : '') + ans + '</div>';
  }
  // a quick fact's picture width at its printed height (its svg's width and height attributes), as ";--pw:..mm"
  const fpicW = o => { const m = /<svg\b[^>]*?\bwidth="([\d.]+)"[^>]*?\bheight="([\d.]+)"/.exec(o.svg || '');
    return m && +m[2] ? `;--pw:${(o.pic_mm * m[1] / m[2]).toFixed(2)}mm` : ''; };
  /* key view (DESIGN_RULES 4b): Show steps teaches one step at a time, in one fixed numbered column whose room is kept
     from the start (nothing moves); each step says what we do in a few words, with the number change beside it, and
     acts on the picture in the step's color (data: step.light = selectors in the drawing). Earlier steps are dimmed, the
     current one is marked. Next step, Back a step, Start over, "Step 2 of 4". The answer fills the box on the last step.
     Show answer (the player's Answer button) is separate: only the final answer. */
  const SCOL = ['#1F5FA8', '#C0392B', '#2E7D32', '#8E3B8E', '#B8600B', '#0F7C7A'];
  const stepObj = (x, i) => {
    const o = typeof x === 'object' && x ? x : { do: String(x) };
    let what = String(o.do || o.text || ''), chg = String(o.change || '');
    if (!chg) { const m = what.match(/^Answer:\s*(.+)$/); if (m) { what = 'The answer'; chg = m[1]; } }
    return { what, chg, say: o.say || '', light: list(o.light), color: o.color || SCOL[i % SCOL.length] };
  };
  function keyBlock(o) {
    const st = stepsOf(o).map(stepObj);
    if (!st.length) return '';
    const raw = String(o.paper_answer != null && o.paper_answer !== '' ? o.paper_answer : o.answer || '');
    const fin = isDigits(raw) ? digitBox(0, raw) : `<b>${esc(raw)}</b>`;
    return `<div class="pp-kp" data-n="${st.length}" data-k="0" data-steps="${esc(JSON.stringify(st))}"><div class="pp-kh"><b>Show steps</b><span class="pp-of">Step 0 of ${st.length}</span></div>` +
      `<ol class="pp-steps">${st.map((x, i) => `<li class="pp-step" style="--sc:${x.color}"><span class="pp-sn">${i + 1}</span><span class="pp-sw">${esc(x.what)}</span>${x.chg ? `<span class="pp-sc${String(x.chg).length > 22 ? ' pp-long' : ''}">${esc(x.chg)}</span>` : ''}</li>`).join('')}</ol>` +
      `<div class="pp-kb"><button type="button" data-step="back">Back a step</button><button type="button" data-step="next" class="pp-go">Next step</button><button type="button" data-step="start">Start over</button></div>` +
      `<div class="answer pp-ans${raw.length > 32 ? ' pp-longans' : ''}" hidden><span>Answer</span> ${fin}</div></div>`;
  }

  /* ---------------------------------------------------------------- 4. teacher wording (the lesson guide's format) */
  const KIND = {
    assessment: { name: 'assessment', col: '#1E8C80',
      launch: ['Say: "I will read every question. You can point, say or write. Try your best. It is OK not to know yet."'],
      routine: ['Read each question aloud. Point to the picture. Wait.', 'One question at a time. No teaching during the assessment.'],
      access: 'Point, say or write: every answer counts. The adult may write what the student says or shows.',
      going_over: 'Go over the answers after the assessment, never during it. Show answer shows one step at a time.',
      next: ['Mark each question, then enter the paper in the Google Form ("Teacher entered paper copy").', 'A question most of the class missed: reteach its lesson (If stuck, in that question\'s wording).'],
      stuck: 'Say: "Try your best. You can point." Do not teach now; note it.' },
    'weekly-quiz': { name: 'weekly quiz', col: '#1E8C80' },
    preskills: { name: 'short pre-assessment', col: '#1E8C80' },
    'pre-assessment': { name: 'short pre-assessment', col: '#1E8C80' },
    'warm-up': { name: 'warm-up', col: '#D9731A',
      launch: ['Say: "Warm-up time. Quick facts first, then the bigger problems."'],
      routine: ['Students work on the paper. Walk round; note who is stuck.', 'Then go over each problem on the board.'],
      access: 'Point, say or write. A student who cannot write yet points or says; the adult writes it.',
      going_over: 'Go over each problem with Show answer, one step at a time. Students check their own box.',
      next: ['A problem most students missed: reteach it with its lesson (If stuck) before today\'s lesson.'],
      stuck: 'Say or show the first step. Reteach with its lesson if it is still hard.' },
    // a unit's challenge task (lessons/challenge/, made by lessons/_kit/challenge/build.py): one slide that fills the board,
    // no title slide and no question bar (its picture has both)
    challenge: { name: 'challenge task', col: '#6A4C93', full: true,
      launch: ['Say: "This is a challenge. It has more than 1 right answer. Find a way. Then find a new way."'],
      routine: ['Read the task aloud. Look at the first answer together.', 'Students work alone or in pairs. Early finishers can come back to it for several days.', 'Ask: "Can you find a different way? How do you know it is right?"'],
      access: 'Point, say, build or draw. The adult may write what the student says.',
      going_over: 'Students share 1 way each. The answer guide has the answers.',
      next: ['Try Go further.'],
      stuck: 'Say: "Look at the first answer. Change 1 thing."' },
    homework: { name: 'homework', col: '#6A4C93' },
    review: { name: 'review lesson sheet', col: '#2E7D32' },
    // the lesson's Exit ticket as its own short paper (Tim, 4 Dec): half page, key, can feed a Form
    'exit-ticket': { name: 'exit ticket', col: '#444444',
      launch: ['Say: "Exit ticket. Show me what you learned today. Point, say or write."'],
      routine: ['Students work alone, 3 to 5 minutes. Read each question aloud if needed.', 'Collect the tickets, or go over them on the board.'],
      access: 'Point, say or write: every answer counts. The adult writes what the student says or shows.',
      going_over: 'Go over each question with Show steps, then Show answer.',
      next: ['Sort the tickets: got it, nearly, not yet. "Not yet": reteach with the lesson\'s I Do and We Do tomorrow (small group).'],
      stuck: 'Say: "Show me with your finger." Note it; reteach tomorrow.' }
  };
  ['weekly-quiz', 'preskills', 'pre-assessment'].forEach(k => { KIND[k] = Object.assign({}, KIND.assessment, KIND[k]); });
  ['homework', 'review'].forEach(k => { KIND[k] = Object.assign({}, KIND['warm-up'], KIND[k]); });
  const kindOf = k => KIND[k] || KIND.assessment;
  const list = a => (Array.isArray(a) ? a : a ? [a] : []);
  const ul = a => list(a).length ? '<ul>' + list(a).map(x => `<li>${esc(x)}</li>`).join('') + '</ul>' : '';
  function lessonLink(o) {
    const s = o.source_lesson; if (!s || !s.url) return '';
    return `<a href="${esc(site(s.url))}" target="_blank" rel="noopener">${esc(s.title || 'the lesson')}</a>${s.problem ? ' (' + esc(s.problem) + ')' : ''}`;
  }
  function guideFor(o, K, isKey, label) {
    const T = o.teacher || {}, S = o.supports || {};
    let h = `<div class="gq"><div class="gqh">${esc(label)}</div>`;
    h += `<h4>Introduce</h4><p>${esc(T.introduce || 'In this question: ' + o.prompt)}</p>`;
    h += `<h4>Teacher words</h4><p${isKey ? ` class="pp-gsay" data-id="${esc(o.id)}"` : ''}>${esc((o.fact && String(o.read_aloud || '').replace(/^Say:\s*["“](.*)["”]\.?$/, '$1')) || T.say || o.read_aloud || 'Say: "' + o.prompt + '"')}</p>`;
    h += `<h4>ELL access</h4><p>${esc(o.known && o.echo ? 'Students say: "' + o.echo + '"' : T.ell || 'Point to the picture as you read. Students may point, say or write the answer.')}</p>`;
    h += `<h4>Tier 2-3 access</h4><p>${esc(T.tier2 || 'Read it again, slowly. Cover the other questions on the paper so only this one shows.')}</p>`;
    const ll = lessonLink(o);
    h += `<h4>If stuck</h4><p>${esc(T.if_stuck || K.stuck)}${ll ? ' Reteach: ' + ll + '.' : ''}</p>`;
    if (isKey) {
      if (o.picture_alt) h += `<h4>The picture</h4><p>${esc(o.picture_alt)}</p>`;
      h += `<h4>Going over it</h4><ol>${stepsOf(o).map(stepObj).map(x => `<li>${esc(x.what)}${x.chg ? ': ' + esc(x.chg) : ''}</li>`).join('')}</ol>`;
    }
    // Concrete/visual access: the picture way from the start, and the hands-on way (the lesson's support card)
    const vis = list(S.visual).length ? list(S.visual) : ['Point to each part of the picture as you read the question.', 'Students point to the picture to show their thinking.'];
    const con = list(S.concrete).length ? list(S.concrete) : ['Build the numbers in the question with counters or base-ten blocks, then answer.'];
    const tools = Array.isArray(S.tools) && S.tools.length ? `<div class="gtools" data-tools="${esc(JSON.stringify(S.tools))}"></div>` : '';
    h += `<details class="gsupport"><summary>Concrete/visual access</summary>${tools}<h5>Visual</h5><ol>${vis.map(x => `<li>${esc(x)}</li>`).join('')}</ol>` +
      `<h5>Concrete (hands-on)</h5><ol>${con.map(x => `<li>${esc(x)}</li>`).join('')}</ol>${ll ? `<h5>The lesson</h5><p>${ll}: its picture and hands-on ways.</p>` : ''}</details>`;
    // No writing access: point or say, always adult-checked (no key on the board, so nothing gives an answer away)
    const nw = o.nowrite || {}, mode = nw.mode === 'say' || (!nw.mode && o.answer_line && !o.choices.length) ? 'say' : 'point';
    const np = { mode, prompt: nw.prompt || (mode === 'say' ? 'Say your answer.' : o.choices.length ? 'Point to your answer.' : 'Point to the picture, or say your answer.'),
      correct_when: isKey || o.known ? 'The student points to, says or writes: ' + String(o.known || o.paper_answer || o.answer || '') : K.full ? 'The student finds a new way and tells how they know it is right. The answer guide has the answers.' : 'The student points to or says an answer. Write down what they show; mark it with the key later.' };
    if (mode === 'say' && o.answer_line) np.frame = o.answer_line;
    h += `<div class="gnopencil" data-np="${esc(JSON.stringify(np))}"></div>`;
    return h + '</div>';
  }

  /* ---------------------------------------------------------------- 5. build the lesson */
  /* the part bar (Tim's option B; the lesson player draws it): LESSON.partsNav = [{key, name, url, slides, level,
     levels, current}] from lessons/papers/<lesson>/parts.json (format awsaj-parts/1, written by land_papers.py). The
     lesson comes from &back=lessons/<slug>/ or the paper's own paper.lesson. "Lesson" leads back to the lesson. */
  async function partsNav(d, srcPath, isKey) {
    const back = String(Q.get('back') || (d.paper && d.paper.lesson) || '').replace(/^\/+/, '');
    const m = back.match(/^lessons\/([a-z0-9-]+)\/?$/); if (!m) return null;
    let P; try { P = await getJSON(site(`lessons/papers/${m[1]}/parts.json`)); } catch (e) { return null; }
    const open = src => DIR + '?src=' + encodeURIComponent(src) + '&back=' + encodeURIComponent(`lessons/${m[1]}/`) + (isKey ? '&view=key' : '');
    const me = srcPath.replace(/^\/+/, '');
    return [{ key: 'lesson', name: 'Lesson', url: site(`lessons/${m[1]}/`), current: false }].concat((P.parts || []).map(pt => {
      const lv = Object.keys(pt.levels || {}), cur = lv.find(k => pt.levels[k] === me);
      const L = {}; lv.forEach(k => { L[k] = open(pt.levels[k]); });
      return { key: pt.key, name: pt.name, slides: pt.slides, level: cur || lv[0], levels: L, url: L[cur || lv[0]], current: !!cur };
    }));
  }
  /* a warm-up is gone over as the class does it (Tim, 5 Dec, night, "Warm-ups: answer after each problem"): Show answer
     (the player's Answer button) on each question's slide shows that question's answer right there, also in the student
     view; nothing else of the key (no steps, no mistakes). Other papers: the key view only. */
  function wuAnswer(A, it, always) {
    if (!always && !/warm/i.test(A.kind || '')) return '';
    const ch = Array.isArray(it.choices) ? it.choices : [], i = typeof it.answer === 'number' ? it.answer : -1;
    let a = ch[i] != null ? (it.kind === 'circle' && isSvg(ch[i]) ? plain(it.paper_answer || '') : plain(ch[i])) : plain(it.paper_answer != null && it.paper_answer !== '' ? it.paper_answer : it.answer == null ? '' : it.answer);
    if (!a) return '';
    const fr = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(a);
    return `<div class="answer pp-ans pp-wans" hidden><span>Answer</span> ${fr ? `<span class="pp-fr">${fr[1] ? esc(fr[1]) : ''}<span class="frac"><i>${esc(fr[2])}</i><u>${esc(fr[3])}</u></span></span>` : isDigits(a) ? digitBox(0, a) : `<b>${esc(a)}</b>`}</div>`;
  }
  /* the question's corner button (lessons/player/probmenu.js, Tim 5 Dec, night, "One corner button per problem"): the
     player's Steps (probsteps.js) plays the item's own steps (psteps), Easier / Same / Harder / Practice page come from
     lessons/player/paper_matches/<slug>.json by the item's id (pid, regenbtns.js), Feedback names the question */
  function paperProb(it, g) {
    const st = Array.isArray(it.steps_detail) && it.steps_detail.length ? it.steps_detail : Array.isArray(it.steps) && it.steps.length ? it.steps : null;
    const ch = Array.isArray(it.choices) ? it.choices : [], ai = typeof it.answer === 'number' ? it.answer : -1;
    const ans = ch[ai] != null && !isSvg(ch[ai]) ? plain(ch[ai]) : plain(it.paper_answer != null && it.paper_answer !== '' ? it.paper_answer : it.answer == null ? '' : it.answer);
    return Object.assign(g, { pid: it.id || '', pans: ans, pkind: it.kind || '' }, ch.length ? { pix: ai } : {}, st ? { psteps: st } : {}, it.why ? { why: it.why, echo: it.echo || '' } : {});   // why, echo: the reason and the Class echo of its Steps (homework_why.py)
  }
  /* ---------------------------------------------------------------- 1c. help on an assessment (Tim, 23 Dec: "all assessments should be able
     to use tools, show me, and step by step animations for all problems"), &help=1. lessons/tests/help/<folder>.json names
     the lesson problem each question comes from: {"<question id>": {l: "<lesson>", q: "youdo-3"}}. That problem's guide note
     (Best tools, Make it, See it), its written steps (steps-write) and the problem as its lesson shows it are read from
     the lesson itself, so a corrected lesson corrects the assessment too. A question with other numbers than its lesson has
     its own card, write and ask in the file. Built by lessons/_kit/build_assess_help.py. */
  const helpOf = {};
  function lessonHelp(slug) {
    return helpOf[slug] || (helpOf[slug] = Promise.all([
      fetch(site('lessons/' + slug + '/')).then(r => r.ok ? r.text() : ''),
      fetch(site('lessons/steps-write/' + slug + '.json')).then(r => r.ok ? r.json() : {}).catch(() => ({}))
    ]).then(([html, write]) => ({ L: window.awsajLessonOf(html) || {}, doc: new DOMParser().parseFromString(html, 'text/html'), write })).catch(() => null));
  }
  // a You Do or Exit problem on its lesson's slides (as places() in player/probsteps.js finds it)
  function lessonProblem(X, key) {
    const secs = [...X.doc.querySelectorAll('#stage > section')], GP = X.L.guideProblems || {}, lab = (GP[key] || {}).label || '', part = key.split('-')[0];
    const bar = s => { const b = s.querySelector(':scope > .bar'); return b ? b.textContent.trim() : ''; };
    const at = re => { const m = re.exec(lab); return m ? +m[1] - 1 : -1; }, count = re => Object.keys(GP).filter(k => re[0].test(k) && re[1].test(GP[k].label || '')).length;
    let list = [], i = -1, n = 0, at0 = '';
    if (/^Extra Practice \d/.test(lab)) { i = at(/^Extra Practice (\d+)/); n = count([/./, /^Extra Practice \d+/]); list = secs.filter(s => s.dataset.sec === 'You Do' && /^Extra Practice/.test(bar(s))); }
    else if (part === 'youdo') {
      i = at(/^You Do (\d+)/); n = count([/^youdo-/, /^You Do \d+/]);
      const yl = secs.find(s => s.dataset.sec === 'You Do' && s.querySelector('.ylist') && !s.querySelector('.ylist.ans'));
      list = yl ? [...yl.querySelectorAll('.ylist > li')] : []; at0 = '.ylist > li';
      if (list.length !== n) { list = secs.filter(s => s.dataset.sec === 'You Do' && s.querySelector(':scope > .badge.pb') && !/^Extra Practice/.test(bar(s))); at0 = ''; }
    } else if (part === 'exit') { i = at(/^Exit (\d+)/); n = count([/^exit-/, /^Exit \d+/]); const e = secs.find(s => s.dataset.sec === 'Exit'); at0 = '.egrid > .ecell'; list = e ? [...e.querySelectorAll(at0)] : []; }
    else if (part === 'pre') { const c = secs.find(s => s.dataset.sec === 'Check' && s.querySelector('.ccell') && !s.querySelector('.aval')), ks = Object.keys(GP).filter(k => /^pre-/.test(k)).map(k => +k.slice(4)).sort((a, b) => a - b);
      at0 = '.cgrid > .ccell'; list = c ? [...c.querySelectorAll(at0)] : []; n = ks.length; i = ks.indexOf(+key.slice(4)); }
    const e = list.length === n ? list[i] : null;
    return e ? { html: e.closest('section').outerHTML, at: at0, i } : { html: '' };   // its slide, and where the problem is on it
  }
  async function helpFor(src, F) {
    let H; try { H = await getJSON(site(src.replace(/^\/+/, '').replace(/([^/]+)\/items\.json$/, 'help/$1.json'))); } catch (e) { return null; }
    const out = {};
    await Promise.all(F.items.map(async it => {
      const h = H[it.id]; if (!h) return;
      const X = h.l ? await lessonHelp(h.l) : null, g = X && (X.L.guideProblems || {})[h.q];
      const card = h.card || (g && g.html) || ''; if (!card) return;
      const at = X && !h.ask ? lessonProblem(X, h.q) : { html: h.ask || '' };
      out[it.id] = { card, write: h.write || (h.ask ? null : X && X.write[h.q]) || null,
        ask: { id: h.id || (X && X.L.id) || '', grade: h.grade || (X && X.L.grade) || '', title: h.title || (X && X.L.title) || '', slug: h.l || '', q: h.q || '', own: h.ask ? 1 : 0, html: at.html, at: at.at || '', i: at.i || 0 } };
    }));
    return out;
  }
  const paperFile = src => { const m = /(?:^|\/)lessons\/papers\/([^/]+)\/([^/]+)\.json$/.exec(src || ''); return m ? m[1] + '/' + m[2] : ''; };
  // embed (lessons/player/homework.js): only the questions, as slides of the lesson itself: {pfx: their keys' prefix, name}
  function build(d, F, isKey, srcPath, cells, nav, flu, embed, help, ask) {
    const A = about(d, F, isKey), K = kindOf(A.kind), col = K.col;
    const T = Object.assign({}, K, A.teacher || {});
    curGrade = String(A.grade || d.grade || (d.grades && d.grades.length === 1 ? d.grades[0] : '')).toUpperCase();
    const items = F.items.map(it => pickItem(it, isKey));
    const multi = new Set(items.map(o => o.sec)).size > 1;
    // an optional extra page (section "extra": true; Tim, 6 Dec): its questions come last, counted on their own
    const xtra = F.items.map(it => !!it._extra), nMain = xtra.filter(x => !x).length, nX = items.length - nMain;
    const label = (o, i) => embed ? embed.name + ' ' + o.n : (xtra[i] ? 'Extra page · ' : '') + (multi && o.sec ? o.sec + ' · ' : '') + (K.full ? 'Challenge' : 'Question ' + o.n);
    const stage = [], notes = [], GS = [], GI = [], GP = {}, WR = {}, AS = {};
    const grade = A.grade || (d.grades && (d.grades.length === 1 || help) ? d.grades[d.grades.length - 1] : '');   // a strand assessment covers many grades: with help on, the page's is the highest (each question's pictures use its own: L.paper.asks)
    // title slide
    if (!K.full) stage.push(`<section data-sec="Title"><div class="titlebox long" style="background:${col}">${esc(A.title)}</div>` +
      `<div class="ican">${esc(nMain + ' questions' + (A.minutes ? ' · ' + timeOf(A) : '') + (nX ? ` · extra page (optional): ${nX} more` : ''))}</div>` +
      `<div class="pp-view ${isKey ? 'pp-vkey' : ''}">${isKey ? 'Key: for the teacher' : 'Student view: no answers'}</div>` +
      `<div class="meta">${esc([gname(grade), A.sub].filter(Boolean).join(' · '))}</div>${fluencyBar(flu)}</section>`);
    const launch = `<h4>Introduce</h4><p>${esc(K.full ? 'One task with more than 1 right answer.' : 'This ' + K.name + ' has ' + nMain + ' questions.' + (nX ? ` An optional extra page has ${nX} more, for students who finish (it has its own key).` : ''))}</p><h4>Teacher words</h4>${ul(T.launch)}<h4>The routine</h4>${ul(T.routine)}` +
      `<h4>No writing access</h4><p>${esc(T.access)}</p>` + (isKey ? `<h4>Going over the answers</h4><p>${esc(T.going_over)}</p><h4>What to do next</h4>${ul(T.next)}` : '');
    if (!K.full) { notes.push(list(T.launch).concat(list(T.routine)).map(esc).join('<br>')); GS.push(''); GI.push(''); }
    items.forEach((o, i) => {
      // the paper's own number (a strand paper numbers on across its grade sections)
      const pc = cells && cells[i];
      if (pc) { if (pc.num) o.n = pc.num; if (pc.parts.length) o.parts = pc.parts; }
      const k = (embed ? embed.pfx : 'q') + '-' + (i + 1), lab = label(o, i), c = o.col || col;
      // a cut-out loads from GitHub (RAW_BASE); on a copy where it is not on main yet, the site's own file
      const cs = cutSrc(o.image), img = o.image ? `<img src="${esc(cs)}"${cs !== site(o.image) ? ` data-raw="${esc(cs)}" data-local="${esc(site(o.image))}" onerror="if(this.dataset.local){this.src=this.dataset.local;this.removeAttribute('data-local')}"` : ''} alt="${esc('Question ' + o.n + ': ' + o.prompt)}">` : '';
      const vis = o.parts || !o.image ? card(o) : `<div class="pp-pic vis">${img}</div>`;
      stage.push(`<section data-sec="${embed ? embed.name : 'Question'}" data-q="${k}" data-id="${esc(o.id)}"${embed ? ` data-part="${esc(o.sec || '')}"` : ''} class="pp-q${K.full ? ' pp-full' : ''}${isKey ? ' pp-haskey' : ''}${ask && help && help[o.id] ? ' pp-wait' : ''}"><div class="bar" style="background:${embed ? embed.color : c}"><span>${esc(embed ? embed.name : lab)}</span><small>${esc(embed ? lessonOf(A).title : xtra[i] ? `${A.title} · extra page (optional) · ${i - nMain + 1} of ${nX}` : `${A.title} · ${i + 1} of ${nMain}`)}</small>${F.items[i].fluency ? fluencyBar(flu, false, true) : ''}</div>` +
        // in the lesson: its number as on the lesson's own slides (.badge, which every reader of a slide's words leaves out)
        `${embed ? `<b class="badge pb">${esc(o.n)}</b>` : ''}<div class="pp-body">${embed ? vis.replace(/<span class="pp-n">[^<]*<\/span>/, '') : vis}${isKey ? keyBlock(o) : wuAnswer(A, F.items[i], !!embed)}</div></section>`);
      if (embed) o.known = paperProb(F.items[i], {}).pans;     // the lesson's guide names the answer to look for
      if (embed) o.echo = F.items[i].echo;       // and says its Class echo
      if (embed && F.items[i].fluency) o.fact = true;       // a quick fact's note names its skill ("Add 2; subtract 2"): the teacher reads the question
      // the question's own teaching card (Best tools, Make it, See it, Write it), when help is on (lessons/tests/help/)
      const H = help && help[o.id];
      const g = H ? `<div class="gq"><div class="gqh">${esc(lab)}</div>${H.card}</div>` : guideFor(o, T, isKey, lab);
      if (H && H.write) WR[k] = H.write;
      if (H && H.ask) AS[k] = H.ask;
      // opened with &help=ask (every assessment, Tim 23 Dec): the test's own note shows until the question's Show me is pressed
      GS.push(H && ask ? guideFor(o, T, isKey, lab) : g); GI.push(''); GP[k] = isKey || H || /warm|home|exit/i.test(A.kind || '') ? paperProb(H ? Object.assign({}, F.items[i], { steps: null, solution: null }) : F.items[i], { label: lab, sec: 'Question', html: g, intro: words0(o) }) : { label: lab, sec: 'Question', html: g, intro: words0(o) };      // an assessment's student view: no steps, no answers in the page
      notes.push(esc(o.read_aloud || words0(o)));
    });
    if (embed) return { stage: stage.slice(1), notes: notes.slice(1), guides: GS.slice(1), problems: GP, guide: launch, print: printUrl(srcPath, F, false), printKey: printUrl(srcPath, F, true) };
    const L = {
      id: 'paper:' + srcPath + ':' + (F.id || '') + (isKey ? ':key' : ''), grade, gradeName: gname(grade), title: A.title + (isKey ? ' (key)' : ''),
      wrm: A.sub, ccss: '', enrichment: false, tools: ['counters', 'numberline', 'hundred'], notes,
      guide: { Title: launch }, guideSlides: GS, guideIntros: GI, guideProblems: GP,
      guideSrc: (isKey ? 'Key' : 'Student view') + ' · ' + esc(A.title),
      parts: [['Question', 'Questions', 'q']], onePerSlide: ['q'], paper: { kind: A.kind, key: isKey, file: paperFile(srcPath), help: help ? 1 : 0, write: WR, asks: AS },
      studentIntro: ''
    };
    if (nav) L.partsNav = nav;
    // Show answer from the student view (Tim, 5 Dec, night): a warm-up, homework, exit ticket or review paper the teacher
    // shows from the lesson opens its key view at the same question with the answer shown. The student view itself still
    // holds no answer. An assessment or quiz never does this (its key view is opened on purpose).
    if (!isKey && !/assess|quiz|preskills/i.test(A.kind || '') && F.items.some(it => it.answer != null && it.answer !== '')) {
      const ku = new URL(location.href); ku.searchParams.set('view', 'key'); ku.hash = ''; L.paper.keyUrl = ku.pathname + ku.search;
    }
    // the Sheet view and Print: the paper's PDF when it has one; otherwise the printable paper (or key) this player builds
    // from the same file (print view below; the URL ends in sheet.html so the player treats it as an HTML sheet)
    const pf = isKey ? F.key || F.paper : F.paper;
    // a test folder's file names are relative to lessons/tests/ (as in paperCells); the Sheet view showed "Missing PDF"
    if (/\.pdf$/i.test(pf || '')) L.sheet = site(/^(\/?lessons\/|https?:)/.test(pf) ? pf : 'lessons/tests/' + pf);
    else L.sheet = L.sheetHtml = printUrl(srcPath, F, isKey);
    // the page, written the way a lesson page is: the slides, window.LESSON, then the player's scripts in order (tools.js
    // adds its own scripts with document.write, so they must be parsed, not inserted)
    const P = f => esc(PLAYER + f);
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
      `<title>${esc(L.title)}</title>` + ['player.css', 'tools.css', 'tools3d.css', 'toolscol.css', 'nav.css'].map(f => `<link rel="stylesheet" href="${P(f)}">`).join('') +
      `<link rel="stylesheet" href="${esc(DIR + 'paper.css')}"></head><body class="paperplayer nofill ${isKey ? 'pp-keyview' : 'pp-studentview'}">` +
      `<div id="wrap"><div id="stage">${stage.join('')}<div id="paper"></div><div id="manip"></div><canvas id="ink" width="1600" height="900"></canvas></div></div>` +
      `<script>window.LESSON = ${JSON.stringify(L).replace(/</g, '\\u003c')};<\/script>` +
      ['vendor/pdf.min.js', 'tools.js', 'tools3d.js', 'toolscol.js', 'player.js', 'nav.js'].map(f => `<script src="${P(f)}"><\/script>`).join('') +
      `<script src="${esc(DIR + 'paper.js')}" data-after="1"><\/script></body></html>`;
  }

  /* ---------------------------------------------------------------- 6. print view: the paper or key, built from the file
     lessons/paper/?src=<file.json>[&form=<id>][&view=key]&print=sheet.html
     One page where it fits (A4 and Letter: the page is 210 x 279 mm, the size both share; @page margin 0), else two.
     Joined digit boxes at the grade's size (DESIGN_RULES 1), choices and words circled in place, the key's answers in
     red. The drawings share the room left by the words and answer lines. Print or Save as PDF: no PDF is committed. */
  const printUrl = (src, F, isKey) => DIR + '?src=' + encodeURIComponent(src) + (F.id ? '&form=' + encodeURIComponent(F.id) : '') + (isKey ? '&view=key' : '') + (CHECK ? '&hwcheck=1' : '') + '&print=sheet.html';
  const DIGIT_MM = { PK: 20, K: 20, G1: 15, G2: 15, G3: 12, G4: 12, G5: 12 };
  const PRINT_CSS = f => `@font-face{font-family:Andika;src:url(${f}andika-400.woff) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(${f}andika-700.woff) format('woff');font-weight:700}
@font-face{font-family:Lexend;src:url(${f}lexend-400.woff) format('woff');font-weight:400}
@font-face{font-family:Lexend;src:url(${f}lexend-700.woff) format('woff');font-weight:700}
@page{margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#e9ecef;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ptools{font:16px Lexend,sans-serif;display:flex;gap:12px;align-items:center;justify-content:center;padding:10px}
.ptools .pp-flu{display:flex;align-items:center;gap:8px;margin-left:12px}.ptools .pp-flu button{background:#fff;color:#0F7C7A}.ptools .pp-flu button:disabled{opacity:.4;cursor:default}
.ptools button{font:700 16px Lexend,sans-serif;min-height:44px;padding:0 18px;border-radius:8px;border:2px solid #0F7C7A;background:#0F7C7A;color:#fff;cursor:pointer}
.page{width:210mm;height:279mm;margin:0 auto 6mm;padding:9mm 9mm 8mm;background:#fff;position:relative;overflow:hidden;display:flex;flex-direction:column;font-family:Andika,sans-serif;color:#111;box-shadow:0 1px 6px rgba(0,0,0,.3)}
@media print{html,body{background:#fff}.ptools{display:none}.page{margin:0;box-shadow:none;break-after:page}.page:last-child{break-after:auto}}
/* the tiny copyright line under the foot of every sheet (Tim, 24 Dec) */
.page::after{content:"© 2027 Cultivating the Digital";position:absolute;left:0;right:0;bottom:3mm;text-align:center;font:6pt Arial,"Liberation Sans",sans-serif;color:#666;pointer-events:none}
.hdr{display:flex;flex-wrap:nowrap;white-space:nowrap;align-items:flex-end;gap:4mm;font:400 11pt Lexend,sans-serif;margin-bottom:2mm}.hsc{margin-left:auto;display:flex;align-items:center;gap:1.5mm}.hsc .sbox{margin:0}.hdr span{display:inline-block;border-bottom:0.4mm solid #111;margin-left:1.5mm}
.ttl{display:flex;align-items:center;gap:2.5mm;flex-wrap:wrap;font:700 15pt Lexend,sans-serif;border-bottom:1mm solid var(--pc);padding-bottom:1.2mm;margin-bottom:2mm}
.chip{font:700 9pt Lexend,sans-serif;color:#fff;border-radius:3mm;padding:.4mm 2.5mm}.ttl small{flex-basis:100%;font:400 9pt Lexend,sans-serif;color:#555}
.keyc{color:#C62828}
.frac{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.05;margin:0 .15em}.frac i,.frac u{font-style:normal;text-decoration:none;padding:0 .15em}.frac u{border-top:.5mm solid currentColor}.sfrac{display:inline-block;vertical-align:middle;text-align:center;line-height:1.05;margin:0 .08em}.sfrac>.fn,.sfrac>.fd{display:block;padding:0 .12em}.sfrac>.fd{border-top:.5mm solid currentColor}.sfrac .box{display:inline-block}.sfrac.fbox>.fn{padding-bottom:1mm}.sfrac.fbox>.fd{padding-top:1mm;border-top:.6mm solid #111}
.score{display:flex;justify-content:space-between;align-items:center;font:400 10pt Lexend,sans-serif;margin:2mm 0 1mm}.score b{margin-right:2mm}
.sbox{display:inline-block;width:12mm;height:8mm;border:0.5mm solid #111;border-radius:1mm;vertical-align:middle;margin-right:1.5mm}
.pbody{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:flex-start;gap:2mm}
.sbar{font:700 11pt Lexend,sans-serif;color:#fff;background:var(--sc);border-radius:1.5mm;padding:1mm 3mm;margin:0}.sbar span{font-weight:400;margin-left:3mm}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.pbody > .grid.gstretch{flex:1 1 auto;align-content:stretch}.gstretch .pp-card{justify-content:flex-start}.gstretch .pp-card > .pp-ch + *{margin-top:auto}.gstretch .pp-card > :last-child{margin-bottom:auto}
.pp-card[data-fact="1"]{flex-direction:row;flex-wrap:wrap;align-items:center;column-gap:3mm}.pp-card[data-fact="1"] .pp-aline{flex:1;justify-content:flex-start}
.gf{grid-auto-flow:row}.gf .pp-card[data-fact="2"]{grid-column:span 2;flex-direction:column;flex-wrap:nowrap;align-items:stretch;justify-content:center}.gf .pp-card[data-fact="2"] .pp-aline{flex:none;justify-content:flex-start;row-gap:.5mm}
/* G1 to G5 (5 Dec): a Fill in the box fact's sentence sits beside "Fill in the box." when the whole sentence fits there on
   one line, else on its own line under it (the sentence is never broken to stay beside the words). fit.py Card._fact_h. */
body:not(.pyoung) .gf .pp-card[data-fact="2"]{flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:flex-start}body:not(.pyoung) .gf .pp-card[data-fact="2"] .pp-aline{flex:0 1 auto}
.gf .pp-card{flex-direction:row;align-items:center;flex-wrap:wrap;gap:.8mm 2mm;padding:1.2mm 2mm;--dw:var(--fdw)}.gf .pp-box i{height:calc(var(--dw) * 1.05)}.gf .pp-ch{align-items:center}.gf .pp-card .pp-aline{flex:1;justify-content:flex-end}
.pfoot{display:flex;justify-content:space-between;font:400 8pt Lexend,sans-serif;color:#555;border-top:0.3mm solid #bbb;padding-top:1mm;margin-top:1.5mm}
/* the footer stays one line (a long lesson title is cut with an ellipsis): "Page 1 of 1" is filled in after the layout, and a
   footer that then wrapped pushed the last cards past the page body (warmups-all-2) */
.pfoot > span:first-child{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}.pfoot .pn{white-space:nowrap;flex:none;margin-left:3mm}.pfoot .pstd{white-space:nowrap;flex:none;margin-left:4mm;font-weight:700;color:#333}
/* student papers (warm-ups, homework, exit tickets; Tim, 6 Dec, style B; not assessments): the page number alone, big and
   white in a blue circle (lessons/_kit/page_numbers.py); assessments keep "Page n of N".
   S10 (Tim, 9 Dec): the page number at the TOP right: the last thing in the Name / Date line, placed absolutely so nothing
   else moves, its right edge on the cards' right edge and its bottom on the Name / Date line; the score box moves left by
   its width and a small gap. A later page (title only) has it at the top right of its title. The footer keeps a hidden
   copy of the number (.pnslot), so the footer, and so the room for the cards, is exactly as before. */
.pfoot .pnslot{white-space:nowrap;flex:none;margin-left:3mm;visibility:hidden}.pkid .pfoot .pnslot{display:none}
.pkid .pfoot{position:relative;padding-right:14mm}
.phead,.phead .hdr{position:relative}.phead .pn{position:absolute;right:0;bottom:0;margin:0;border:0;white-space:nowrap;font:400 8pt Lexend,sans-serif;color:#555}.phead > .pn{top:0;bottom:auto}
.phead .hdr .hsc{margin-right:calc(14mm + 22px)}.pkid .phead .hdr .hsc{margin-right:calc(12mm + 22px)}
.pkid .phead .pn{bottom:-3px;width:12mm;height:12mm;border-radius:50%;background:#2b6cb0;color:#fff;font:700 7.5mm/12mm Lexend,Arial,sans-serif;text-align:center;letter-spacing:-0.02em;-webkit-print-color-adjust:exact;print-color-adjust:exact}.pkid .phead > .pn{top:0;bottom:auto}
.pp-card{border:0.5mm solid #1F4E8C;border-radius:2mm;padding:2mm 3mm;display:flex;flex-direction:column;gap:1.2mm;break-inside:avoid;min-width:0}
.pp-card.full{grid-column:1 / -1}
.pp-ch{display:flex;align-items:flex-start;gap:2.5mm}
.pp-n{flex:none;width:8mm;height:8mm;border-radius:50%;background:#1F4E8C;color:#fff;font:700 12pt Lexend,sans-serif;display:flex;align-items:center;justify-content:center}
.pp-pr{font:700 var(--pf) Andika,sans-serif;line-height:1.2;padding-top:.5mm}
.pp-ns{white-space:nowrap}.pp-nb{display:inline-block;white-space:normal}.gf .pp-n1{font-size:max(11pt,.9em)}.gf .pp-n2{font-size:max(11pt,.8em)}
.knote{font:700 10pt Lexend,sans-serif;color:#C62828}
.pp-fig{flex:0 0 var(--fh,0);min-height:var(--fh,0);height:var(--fh,0);display:flex;align-items:center;justify-content:center;overflow:hidden}
.pp-fig > svg{width:100%;height:100%;display:block}
/* G1 to G5 (5 Dec, lay() sets .pbside per width): a card that is the question line, one drawing and one answer (an answer
   line, lettered choices in words, words to circle) puts the drawing BESIDE the answer (drawing left, answer right) when
   the drawing at its smallest fits beside the answer kept on one line; the drawing then adds only what it is taller than
   the answer. fit.py Card.beside. */
.pp-card.pbside{flex-direction:row;flex-wrap:wrap;align-items:center;column-gap:3mm;row-gap:1.2mm}.pbside > .pp-ch,.pbside > .knote{flex:0 0 100%}
.pbside > .pp-fig{flex:0 0 auto;width:calc(var(--fh,0px) * var(--far,1))}.pbside > .pp-aline,.pbside > .pp-choices,.pbside > .pp-circle{flex:1 1 0;min-width:0}.pbside > .pp-aline{justify-content:flex-start}
.gstretch .pp-card.pbside{align-content:center}.gstretch .pp-card.pbside > *{margin-top:0;margin-bottom:0}
.pp-aline{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:1mm 2mm;font:400 var(--lf) Andika,sans-serif}
/* M13: a sequence with its box in the missing place is one piece on one line (paper.js seqSplit, seqFact) */
.pp-seq{display:inline-block;white-space:nowrap}.pp-seq .pp-box{margin:0 .3mm}.pp-seqf .pp-ch{align-items:center}
.pp-fbox{display:inline-flex;flex-direction:column;align-items:center;gap:1mm;margin-left:1.5mm;vertical-align:middle}.pp-fbox b{display:block;width:100%;border-top:.6mm solid #111}
/* a quick fact's fraction answer: the two boxes one over the other, a little smaller, so the facts row stays low */
.gf .pp-fbox{gap:.5mm}.gf .pp-fbox .pp-box i{height:calc(var(--dw) * .78)}
/* the same in a problem's own answer line: two boxes at full height pushed a Grade 2 sheet onto a second page */
.sfrac.fbox .pp-box i{height:calc(var(--dw) * .85)}
.pp-box{display:inline-flex;flex:none;border:2.5px solid #111;border-radius:1.6mm;background:#fff;vertical-align:middle}
.pp-box i{font-style:normal;width:var(--dw);height:calc(var(--dw) * 1.12);display:flex;align-items:center;justify-content:center;font:700 calc(var(--dw) * .72) Andika,sans-serif;color:#C62828}
.pp-box i+i{border-left:2px dashed #888}
.pp-wbox i{width:auto;min-width:calc(var(--dw) * 3);padding:0 2mm;font-size:calc(var(--dw) * .55)}.pp-wlong{max-width:100%}.pp-wlong i{height:auto;min-height:var(--dw);padding:1mm 2mm;line-height:1.2;font-size:calc(var(--dw) * .42);text-align:center}
.pp-kd{visibility:hidden}.pkey .pp-kd{visibility:visible}
.pp-konly{display:none}.pkey .pp-konly{display:flex}.pkey .pp-konly.klong{display:none}.pkey .pp-konly .pp-box{border-style:dashed}
.pp-choices{list-style:none;margin:0;padding:0;font:400 var(--lf) Andika,sans-serif}
.pp-choices li{display:flex;align-items:center;gap:3mm;margin:.8mm 0}
.pp-choices b{flex:none;width:7mm;height:7mm;border-radius:50%;border:0.5mm solid #1F4E8C;color:#1F4E8C;font:700 10pt Lexend,sans-serif;display:flex;align-items:center;justify-content:center}
.pp-circle{display:flex;align-items:center;justify-content:space-evenly;font:400 calc(var(--lf) * 1.6) Andika,sans-serif}
.pp-circle{flex-wrap:wrap;gap:2mm;min-width:0}.pp-circle span{padding:0 2mm;min-width:0;max-width:100%;text-align:center}.pp-circle span:has(.pp-chsvg){flex:1 1 0;padding:0}
.pp-chsvg{display:flex;justify-content:center;max-width:100%}.pp-circle span:has(.pp-chsvg){flex:1 0 25mm}.pp-chsvg > svg{min-width:25mm}.pp-circle.pcx{flex-wrap:nowrap}.pp-circle.pcx span:has(.pp-chsvg){flex:0 1 auto}.pp-circle.pcx .pp-chsvg > svg{height:var(--fh);width:auto;min-width:0;max-width:none;max-height:none}
.pp-circle.pcx.p2{display:grid;grid-template-columns:1fr 1fr;justify-items:center;gap:2mm 3mm}.pp-circle.p2 .pp-chsvg > svg{height:calc((var(--fh) - (var(--r) - 1) * 2mm) / var(--r))}.pp-circle.p2 span{flex:none!important}
.pp-circle.pcx.pstack{flex-direction:column;align-items:flex-start;gap:2mm}.pp-circle.pstack .pp-chsvg > svg{height:calc((var(--fh) - (var(--n) - 1) * 2mm) / var(--n))}.pp-circle.pstack span{flex:none!important}.pp-chsvg.clk > svg{flex:none;width:45mm;height:45mm;max-width:none;max-height:none}.pp-circle span:has(.clk){flex:none}.pp-circle:has(.clk){flex-wrap:wrap;gap:1mm}.pp-card:has(.clk){padding-left:1.5mm;padding-right:1.5mm}.pp-circle:has(.clk) span{padding:0}.pp-chsvg > svg{width:100%;max-width:30mm;height:auto;max-height:30mm}
.pp-pick{display:inline-block;border:1.5px solid #8a939d;border-radius:3mm;padding:0 2.6mm;margin:0 .8mm;line-height:1.5;font-weight:700}
.pp-isvg svg{height:12mm;width:auto;vertical-align:middle}
/* a picture with its number (picFace): the picture 12 mm tall, the number under or over it at the answer line's size; the
   choice is a flex box (no line box of the circle's 1.6x font around it), 1 mm padding each side. fit.py Card.ans_h cpic. */
.pp-circle span:has(> .pp-chpic){display:flex;flex:none;padding:0 1mm}.pp-circle .pp-chpic,.pp-circle .pp-chpic span{padding:0}
.pp-chpic{display:flex;flex-direction:column;align-items:center;gap:1mm;max-width:100%;font:400 var(--lf) Andika,sans-serif;line-height:1.15}
.pp-cpic{display:block;max-width:100%}.pp-cpic > svg{height:12mm;width:auto;max-width:100%;display:block}.pp-cnum{white-space:nowrap}
.pp-fpic{flex:none;width:100%;height:var(--ph);display:flex;align-items:center;justify-content:center;min-width:0}.pp-fpic > svg{height:100%;width:auto;max-width:100%;display:block}
/* PK4 to G2 (body.pfside): a quick fact with a picture puts its answer box BESIDE the picture (picture left, box right,
   both centered on one line under the prompt) when both fit the card's width; a picture too wide for that (ten frames,
   a long dot row) keeps its own line above the answer, centered (the auto margins), as before. fit.py Card._fact1. */
.pfside .pp-card[data-fact="1"]:has(> .pp-fpic) > .pp-ch,.pfside .pp-card[data-fact="1"]:has(> .pp-fpic) > .knote{flex:0 0 100%}
.pfside .pp-card[data-fact="1"] > .pp-fpic{width:var(--pw,100%);max-width:100%;margin:0 auto}.pfside .pp-card[data-fact="1"]:has(> .pp-fpic) > .pp-aline{margin:0}
/* a fact on 2 columns (item pic_span 2, data-span; PK4 and K from 5 Dec): its wide picture and its answer box side by
   side, the pair centered under the prompt */
.pfside .gf .pp-card[data-span][data-fact="1"]:has(> .pp-fpic){justify-content:center;column-gap:8mm}.pfside .gf .pp-card[data-span][data-fact="1"] > .pp-fpic{margin:0}.pfside .gf .pp-card[data-span][data-fact="1"]:has(> .pp-fpic) > .pp-aline{flex:none}
.pp-wline{height:10mm;border-bottom:0.4mm solid #333;margin:0 4mm}
.pp-pic img{max-width:100%;max-height:var(--fh,60mm);display:block;margin:0 auto}
/* a column addition or subtraction: headings, the numbers in their columns, a line, the answer row (joined box) */
.pp-column{display:flex;flex-direction:column;align-items:center;font:400 calc(var(--dw) * .72) Andika,sans-serif;margin:1mm auto}
.pp-crow{display:flex;align-items:center}.pp-crow > b{width:calc(var(--dw) * .8);text-align:center;font-weight:700}
.pp-crow > i{font-style:normal;width:var(--dw);text-align:center;line-height:1.15}
.pp-chead > i{font:700 9pt Lexend,sans-serif;color:#fff;background:var(--pv);border-radius:1mm;margin:0 .3mm;width:calc(var(--dw) - .6mm);line-height:1.6}
.pp-crule{align-self:stretch;border-top:0.6mm solid #111;margin:.8mm 0}.pp-cans .pp-box{margin:0}
/* grids, graphs and charts: the question and its boxes on the left, the drawing on the right at the card's full height */
.pp-card.pp-side{display:grid;grid-template-columns:minmax(0,40%) minmax(0,1fr);grid-template-rows:auto auto 1fr;column-gap:4mm;align-items:start}
.pp-side > *{grid-column:1}.pp-side > .pp-fig{grid-column:2;grid-row:1 / span 9;align-self:stretch;height:auto;min-height:var(--fh,0)}
/* the drawing as tall as fitPrint sets it (--fh, 55 mm up to the card's height; 0 while the card is measured), so a tall chart
   does not hold the card at its column's full width (warmups-all-2, 5 Dec) */
.pp-side > .pp-fig > svg{height:var(--fh,0)}
.pp-side .pp-aline{justify-content:flex-start;flex-wrap:wrap}
.pp-xy{display:inline-flex;flex-direction:column;align-items:center;gap:.5mm}.pp-xy small{font:700 9pt Lexend,sans-serif}
.pp-x .pp-box{border-color:#1565C0}.pp-x small{color:#1565C0}.pp-y .pp-box{border-color:#D32F2F}.pp-y small{color:#D32F2F}
.pkey .pp-right{color:#C62828;font-weight:700}
.pkey .pp-circle span.pp-right,.pkey .pp-pick.pp-right{outline:0.6mm solid #C62828;outline-offset:.6mm;border-radius:50%}
.pkey .pp-circle span.pp-right:has(> .pp-chpic){border-radius:2mm}
.pkey .pp-pick.pp-right{border-color:#C62828;border-radius:3mm}
.pans{margin-top:auto;border-top:0.4mm dashed #999;padding-top:1.2mm;font:400 9pt Lexend,sans-serif;color:#444}
.pans div{transform:rotate(180deg);text-align:center;line-height:1.45}.pans b{margin-right:1.5mm}.pans span{white-space:nowrap}
.pkey .pp-choices li.pp-right b{background:#C62828;border-color:#C62828;color:#fff}
/* homework in the style of the lesson's own pages (lessons/styles/extra-*.css): centered title over a black line, square
   section bars and boxes, thin box lines */
.phw .ttl{display:block;text-align:center;font-size:16pt;line-height:1.2;border-bottom:2px solid #111;padding-bottom:1mm}.phw .ttl small{display:block;font:400 9.5pt Andika,sans-serif;line-height:1.3}
.phw .sbar{border-radius:0;font-size:12pt}.phw .sbar span{font:400 10pt Andika,sans-serif}
.phw .pp-card{border:1px solid #1F4E8C;border-radius:0}.phw .pp-n{width:7mm;height:7mm;font-size:11pt}`;

  // a homework paper's lesson and level, from its subtitle ("Add 10s across a 100 · Core")
  function lessonOf(A) { const m = /^(.*) · (Core|Support)$/.exec(A.sub || ''); return { title: m ? m[1] : A.sub || A.title, level: m ? m[2] : '' }; }

  // std: the lesson's standard, for the foot of every page (Tim, 25 Dec)
  function printPage(d, F, isKey, flu, std) {
    const A = about(d, F, isKey), G = F.generic || {};
    const g = String(A.grade || d.grade || '').toUpperCase(), dw = DIGIT_MM[g] || 12, young = /^(PK|K)$/.test(g);
    curGrade = g;
    const items = F.items.map((it, i) => Object.assign(pickItem(it, isKey), { _qi: i + 1 }));      // _qi: the slide key (q-1 ...), the same in the PDF view
    const pc = G.color || '#0F7C7A';
    const cellOf = o => {
      const vis = o.parts || !o.image ? card(o) : `<div class="pp-card"><div class="pp-pic">${o.image ? `<img src="${esc(cutSrc(o.image))}" alt="">` : ''}</div></div>`;
      // the boxes already hold the whole answer in red (kdup): the line may go when the key would need a second page
      const an = String(o.paper_answer || o.answer || '').replace(/,/g, ''), kdup = isKey && !o.answer_full && (fitsBoxes(an) || /^\d+\/\d+$/.test(an)) &&
        (vis.match(/<span class="pp-kd">([^<]*)<\/span>/g) || []).map(plain).join('') === an.replace('/', '');
      const kn = isKey ? `<div class="knote${kdup ? ' kdup' : ''}">Answer: ${esc(o.answer_full || o.paper_answer || o.answer || '')}</div>` : '';
      return vis.replace(/(<\/span><\/div>)/, '$1' + kn).replace('<div class="pp-card', `<div data-q="q-${o._qi}" class="pp-card`);
    };
    // the optional extra page (Tim, 6 Dec): the paper's last questions, on a page of their own with its own score and
    // key; the main paper counts and scores only its own questions (nothing on it says anything is left out)
    const isX = o => !!F.items[o._qi - 1]._extra, mainI = items.filter(o => !isX(o)), xI = items.filter(isX);
    const secsOf = list => { const secs = [];
      list.forEach(o => { const last = secs[secs.length - 1]; if (last && last.t === o.sec) last.items.push(o); else secs.push({ t: o.sec, col: o.col, items: [o] }); }); return secs; };
    // one line: Name, Class, Date and the score box; then the title (the read-aloud note sits on the title line)
    // homework (Tim, 23 Dec: "make the homework in the same style as the rest of the lesson"): the head of the lesson's own
    // pages (Name and Date, the lesson's title in the middle, the grade under it); the read-aloud note goes on the first bar
    const hw = A.kind === 'homework', LS = lessonOf(A), aloud = G.read_aloud_all || young ? 'The teacher reads every question aloud.' : 'You may ask for any question to be read aloud.';
    const headOf = (n, title, sub) => hw ? `<div class="hdr"><div>Name:<span style="width:68mm">&nbsp;</span></div><div>Date:<span style="width:30mm">&nbsp;</span></div><div class="hsc"><b>Score</b><span class="sbox"></span>/ ${n}</div><span class="pn"></span></div>` +
      `<div class="ttl">${esc(LS.title + ': Homework' + (title === A.title ? '' : ', ' + title))}${isKey ? ' <span class="keyc">· ANSWER KEY</span>' : ''}<small>${esc([gname(g), LS.level].filter(Boolean).join(' · '))}</small></div>` : `<div class="hdr"><div>Name:<span style="width:56mm">&nbsp;</span></div><div>Class:<span style="width:16mm">&nbsp;</span></div><div>Date:<span style="width:22mm">&nbsp;</span></div>` +
      `<div class="hsc"><b>Score</b><span class="sbox"></span>/ ${n}</div><span class="pn"></span></div>` +
      `<div class="ttl">${g ? `<span class="chip" style="background:#5B7F95">${esc(gname(g))}</span>` : ''}${esc(title)}${isKey ? ' <span class="keyc">· ANSWER KEY</span>' : ''}` +
      `<small>${esc(sub)} · ${aloud}</small></div>`;
    const head = headOf(mainI.length, A.title, [A.sub, G.unit].filter(Boolean).join(' · '));
    const HINT = { 'This week': 'Show what you learned.', Review: 'Do you remember?' };
    const hintOf = (S, i) => hw ? (i ? '' : aloud) : HINT[S.t] || '';
    const bodyOf = list => secsOf(list).map((S, i) => (S.t ? `<div class="sbar" style="--sc:${esc(S.col || pc)}">${esc(S.t)}${hintOf(S, i) ? `<span>${hintOf(S, i)}</span>` : ''}</div>` : '') +
      `<div class="grid">${S.items.map(cellOf).join('')}</div>`).join('');
    const body = bodyOf(mainI);
    // homework (Tim, 4 Dec, decision 7): the answers printed upside down in a small strip at the bottom, to check at home
    // ("1: 34 · 2: 83 ..."), on the student paper only (the key has them in red already)
    // a choice: the words or number to circle (a picture: "1st", "2nd"...), a lettered list: its letter
    const ansText = it => { const ch = Array.isArray(it.choices) ? it.choices : [], i = typeof it.answer === 'number' ? it.answer : -1;
      if (ch[i] != null) return it.kind === 'circle' ? (isSvg(ch[i]) ? plain(it.paper_answer || String(i + 1)) : plain(ch[i])) : String.fromCharCode(65 + i);
      const a = it.paper_answer != null && it.paper_answer !== '' ? it.paper_answer : it.answer; return a == null ? '' : plain(a); };
    const stripOf = list => A.kind === 'homework' && !isKey ? `<div class="pans" aria-label="Answers (upside down)"><div><b>Answers</b> ${list.map(o => F.items[o._qi - 1]).map(it => `<span>${esc(it.n)}: ${esc(ansText(it))}</span>`).join(' · ')}</div></div>` : '';
    const strip = stripOf(mainI);
    const foot = `<span>${esc([gname(g), A.title, A.sub].filter(Boolean).join(' · '))}</span>${std ? `<span class="pstd">${esc(std)}</span>` : ''}<span class="pnslot" aria-hidden="true"></span>`;
    const xpage = xI.length ? `<div class="page pextra"><div class="phead">${headOf(xI.length, 'Page 2: extra (optional)', [A.title, A.sub].filter(Boolean).join(' · ') + '. Do this page if you have time')}</div>` +
      `<div class="pbody">${bodyOf(xI)}${stripOf(xI)}</div><div class="pfoot">${foot}</div></div>` : '';
    document.title = A.title + (isKey ? ' (key)' : '');
    document.querySelectorAll('link[rel="stylesheet"]').forEach(x => x.remove());      // the slide styles (paper.css) are not for paper
    const st = document.createElement('style');
    st.textContent = PRINT_CSS(PLAYER + 'fonts/') + `\n.page{--pc:${pc};--dw:${dw}mm;--fdw:${young ? 20 : 12}mm;--pf:${young ? 17 : 15}pt;--lf:${young ? 19 : 17}pt}`;
    document.head.appendChild(st);
    document.body.className = 'pprint' + (isKey ? ' pkey' : '') + (young ? ' pyoung' : '') + (/^(PK|K|G1|G2)$/.test(g) ? ' pfside' : '') + (/assess|quiz|preskills/i.test(A.kind || '') ? '' : ' pkid') + (hw ? ' phw' : '');
    document.body.innerHTML = `<div class="ptools"><button type="button" onclick="print()">Print or save as PDF</button><span>${isKey ? 'The key: answers in red.' : 'The student paper.'} A4 or Letter.</span>${fluencyBar(flu, true)}</div>` +
      `<div id="pages"><div class="page"><div class="phead">${head}</div><div class="pbody">${body}${strip}</div><div class="pfoot">${foot}</div></div>${xpage}</div>`;
    fitPrint();
    window.addEventListener('load', fitPrint);
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(() => { fitPrint(); window.__report = { pages: document.querySelectorAll('.page:not(.pextra)').length, extra: document.querySelectorAll('.page.pextra').length }; window.__done = true; });
  }
  /* the print fit (Tim, 4 Dec: homework and warm-ups are ONE page; "Clock size"): fit by layout, not by more pages.
     Quick facts 4 to a row (3 in PK4 and K) with 1.2 cm boxes (2 cm in PK4 and K), on one line with their fact. The other
     cards 2 or 3 to a row, whichever gives the drawings more room. The drawings share the room left on the page, each
     between its minimum (a clock 3.5 cm, any other drawing 15 mm, or its own size if smaller) and its full size; no
     space is spread between the blocks (nothing empty at the top). Only when the minimums cannot fit does the paper go
     onto 2 pages (then 3, 4), split by height so no page is nearly empty. */
  let printOrig = null;
  function fitPrint() {
    const PX = 96 / 25.4, pagesEl = document.getElementById('pages'); if (!pagesEl) return;
    if (printOrig == null) {
      const pg = pagesEl;      // every page (the paper and its optional extra page)
      pg.querySelectorAll('.pp-card').forEach(c => {
        const f = c.querySelector('.pp-fig > svg'), ar = f ? (+f.getAttribute('width')) / (+f.getAttribute('height') || 1) : 0;
        const line = [...c.querySelectorAll('.pp-aline')].reduce((m, x) => Math.max(m, x.textContent.length - [...x.querySelectorAll('.pp-box i')].reduce((s, i) => s + i.textContent.length, 0) + 4 * x.querySelectorAll('.pp-box i').length), 0);
        c.dataset.wide = ar > 2.6 || line > 34 || c.querySelectorAll('.pp-choices li').length > 3 ? 1 : '';
        // a quick fact: one short line (1); a fact with its box inside a sentence ("Fill in the box." 54 + [ ] = 100,
        // warmups-all mental skills): two of the facts' columns (2), so the Facts block stays 4 to a row
        const plain = !c.querySelector('.pp-fig, .pp-pic, .pp-circle, .pp-choices, .pp-wline, .pp-chs, .pp-column');
        const fill = ['Fill in the box.', 'Write <, > or =.'].includes((c.querySelector('.pp-pr') || {}).textContent);
        // G1 to G5 (5 Dec): a fact with a 5- or 6-digit answer box ("85,773 + 1,000 =", "Round 326,966 to the nearest
        // 1,000") is still a quick fact (it spans 2 of the facts' columns); before, it made the whole Facts block 2 cards
        // to a row, about 40 mm taller. PK4 and K keep 18.
        const lmax = document.body.classList.contains('pyoung') ? 18 : 24;
        c.dataset.fact = plain && !fill && line <= lmax ? 1 : plain && fill && line <= 40 ? 2 : '';     // a Fill in the box fact: always 2 columns, so its sentence stays on one line
        // a clock: a circle with 12, 3, 6 and 9 on it
        c.querySelectorAll('.pp-fig').forEach(fg => { const h = fg.innerHTML; fg.dataset.min = isClockSvg(h) ? 45 : +(/<svg[^>]* data-minmm="(\d+)"/.exec(h) || [])[1] || 15;      // data-minmm: a drawing that is measured or read closely (a ruler, a pie chart) keeps at least this height
         
          // its labels' size (the biggest font-size of its text, in drawing units) and its height in drawing units
          const sv = fg.querySelector('svg'), vb = (sv && sv.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
          const fs = Math.max(0, ...[...fg.querySelectorAll('text')].map(t => parseFloat(t.getAttribute('font-size') || (t.getAttribute('style') || '').replace(/.*font-size:\s*([\d.]+).*/, '$1')) || 0));
          fg.dataset.lab = fs && vb.length === 4 ? vb[3] / fs * (+sv.getAttribute('data-labk') || 1) : 0;      // data-labk: labels made smaller by tidySvg, the drawing keeps its height
          // the answer is written in the picture (pp-inl): its answer boxes print at least 7 mm tall, room to write a digit
          if (c.classList.contains('pp-inl') && vb.length === 4) { const bh = Math.min(...[...fg.querySelectorAll('rect[data-q], rect[data-qp]')].map(r => +r.getAttribute('height') || 1e9));
            if (bh < 1e9) { fg.dataset.min0 = fg.dataset.min; const big = Math.min(52, (document.body.classList.contains('pkey') ? 6 : 7) * vb[3] / bh); if (big > 32) fg.dataset.minb = big.toFixed(1); }      // minb: the full 7 mm when the page has the room (audit 6)
            if (bh < 1e9) fg.dataset.min = Math.max(+fg.dataset.min, Math.min(32, (document.body.classList.contains('pkey') ? 6 : 7) * vb[3] / bh)).toFixed(1); } });      // 7 mm, the key 6 mm (nobody writes in it); the drawing at most 32 mm tall for it
      });
      const isClock = h => /<circle/.test(h) && ['12', '3', '6', '9'].every(n => h.includes('>' + n + '<'));
      pg.querySelectorAll('.pp-circle').forEach(x => { const sv = x.querySelectorAll('.pp-chsvg > svg');
        if (sv.length && !isClock(x.innerHTML)) { x.classList.add('pcx'); x.dataset.n = sv.length; x.dataset.min = 15;
          x.dataset.ar = Math.max(...[...sv].map(v => (+v.getAttribute('width') || 1) / (+v.getAttribute('height') || 1)));
          // long thin things to compare (pencils, ribbons): one under the other from the same left edge (DESIGN_RULES 2)
          if (+x.dataset.ar > 4) { x.classList.add('pstack'); x.style.setProperty('--n', sv.length); }
          // four or more roundish pictures: two to a row (a 2 x 2 block fits a half-width card)
          else if (sv.length >= 4 && +x.dataset.ar <= 1.6) { x.classList.add('p2'); x.style.setProperty('--r', Math.ceil(sv.length / 2)); } } });
      pg.querySelectorAll('.pp-chsvg').forEach(x => { if (isClock(x.innerHTML)) { x.classList.add('clk'); } });
      // each card's narrowest width (mm) that keeps its drawings at their minimum size (and labels at 3.5 mm)
      pg.querySelectorAll('.pp-card').forEach(c => { let w = 0, w0 = 0;
        c.querySelectorAll('.pp-fig').forEach(fg => { const sv = fg.querySelector('svg'); if (!sv) return;
          const ar = (+sv.getAttribute('width') || 1) / (+sv.getAttribute('height') || 1), hmin = Math.max(+fg.dataset.min, (+fg.dataset.lab || 0) * 3.5);
          w = Math.max(w, Math.min(hmin * ar, 186));
          w0 = Math.max(w0, Math.min(Math.max(+(fg.dataset.min0 || fg.dataset.min), (+fg.dataset.lab || 0) * 3.5) * ar, 186)); });
        const wf = w; w = 0;
        c.querySelectorAll('.pp-circle').forEach(x => { const n = x.querySelectorAll('.pp-chsvg').length; if (!n) return;
          w = Math.max(w, x.classList.contains('pstack') ? 40 : x.classList.contains('p2') ? 2 * 20 + 3 : x.querySelector('.clk') ? n * 45 + (n - 1) + 3 - 6 : n * 25 + (n - 1) * 3); });   // clocks: 1 mm apart, 1.5 mm card padding
        // pictures with their numbers (picFace): side by side on one line, each 12 mm tall at its own width, 1 mm padding
        // each side, 2 mm apart (at most the page's width; past it they wrap)
        c.querySelectorAll('.pp-circle').forEach(x => { const p = x.querySelectorAll('.pp-chpic'); if (!p.length) return;
          const pw = [...p].map(q => [...q.querySelectorAll('.pp-cpic > svg')].reduce((m, sv) => Math.max(m, 12 * (+sv.getAttribute('width') || 1) / (+sv.getAttribute('height') || 1)), 0) + 2);
          w = Math.max(w, Math.min(pw.reduce((a, b) => a + b, 0) + (p.length - 1) * 2, 186)); });
        if (c.classList.contains('pp-side')) w = Math.max(w, 150);      // question left, drawing right: the full row
        if (c.querySelector('.pp-fig[data-min0]')) c.dataset.minw0 = Math.ceil(Math.max(w0, w) + 6);     // its picture's answer boxes under 7 mm (the last step)
        w = Math.max(w, wf);
        c.dataset.minw = w ? Math.ceil(w + 6) : 0;
        // two pictures with a ruler or scale side by side: wide enough for their numbers to print 2.5 mm tall, when the page has the room
        const cx = c.querySelector('.pp-circle.pcx:not(.pstack):not(.p2)'), cv = cx ? [...cx.querySelectorAll('.pp-chsvg > svg')] : [];
        const per = Math.max(0, ...cv.map(v => { const fs = [...v.querySelectorAll('text.rl, text.sl')].map(t => parseFloat(t.getAttribute('font-size')) || 0); return fs.length ? 2.5 * (+v.getAttribute('width') || 0) / Math.max(1, ...fs) : 0; }));
        if (per > 25 && cv.length * (per + 3) + 3 < 180) c.dataset.minwb = Math.ceil(cv.length * (per + 3) + 3);
        const fb = c.querySelector('.pp-fig[data-minb]'), sb = fb && fb.querySelector('svg');
        if (sb) c.dataset.minwb = Math.ceil(Math.max(w, Math.min(+fb.dataset.minb * (+sb.getAttribute('width') || 1) / (+sb.getAttribute('height') || 1), 180)) + 6);
        // a quick fact's picture: its width at its height, with the card's padding (a facts column it needs)
        c.querySelectorAll('.pp-fpic').forEach(p => { const sv = p.querySelector('svg'); if (!sv) return;
          const ar = (+sv.getAttribute('width') || 1) / (+sv.getAttribute('height') || 1); c.dataset.pw = Math.max(+c.dataset.pw || 0, +p.dataset.ph * ar + 5); }); });
      pg.querySelectorAll('.pbody > .grid').forEach(g => { const cs = [...g.children]; g.classList.toggle('gf', cs.length >= 3 && cs.every(c => c.dataset.fact)); });
      // G1 to G5 (5 Dec): a card that may put its drawing beside its answer (lay() decides at each width): the question
      // line, then one drawing, then one answer line, lettered choices in words or words to circle, and nothing else;
      // --far: the drawing's aspect
      if (!document.body.classList.contains('pyoung')) pg.querySelectorAll('.pp-card:not(.pp-side)').forEach(c => {
        const k = [...c.children].filter(x => !x.matches('.knote, .pp-konly')), sv = k[1] && k[1].querySelector(':scope > svg');
        if (k.length === 3 && k[0].matches('.pp-ch') && k[1].matches('.pp-fig') && sv && (k[2].matches('.pp-aline') ||
            (k[2].matches('.pp-circle:not(.pcx)') && !k[2].querySelector('svg, .pp-chpic')) ||
            (k[2].matches('.pp-choices') && !k[2].querySelector('svg, .pp-fr')))) {
          c.dataset.bs = 1; k[1].style.setProperty('--far', (+sv.getAttribute('width') || 1) / (+sv.getAttribute('height') || 1)); } });
      printOrig = pagesEl.innerHTML;
    }
    pagesEl.innerHTML = printOrig;
    const young = document.body.classList.contains('pyoung');
    const want = c => [...c.querySelectorAll('.pp-fig, .pp-circle.pcx')].map(fg => {
      if (fg.matches('.pstack')) {     // stacked: each as wide as 4 cm to the card's width (at most 15 cm)
        const n = +fg.dataset.n, ar = +fg.dataset.ar || 1, cw = c.clientWidth - 8 * PX;
        return { fg, w: n * Math.min(cw, 150 * PX) / ar + (n - 1) * 2 * PX, m: n * Math.min(cw, 40 * PX) / ar + (n - 1) * 2 * PX, tooNarrow: false }; }
      if (fg.matches('.p2')) {         // two to a row
        const r = Math.ceil(+fg.dataset.n / 2), ar = +fg.dataset.ar || 1, per = (c.clientWidth - 8 * PX - 3 * PX) / 2;
        return { fg, w: r * Math.min(per, 45 * PX) / ar + (r - 1) * 2 * PX, m: r * 20 * PX / ar + (r - 1) * 2 * PX, tooNarrow: false }; }   // roundish: 2 cm each at least
      if (fg.matches('.pcx')) {        // picture choices side by side: each at least 2.5 cm wide, at most 4.5 cm
        const n = +fg.dataset.n, ar = +fg.dataset.ar || 1, per = (c.clientWidth - 8 * PX - (n - 1) * 3 * PX) / n;
        const wmax = Math.min(per, 45 * PX) / ar, wmin = 25 * PX / ar;
        return { fg, w: Math.max(wmax, wmin), m: wmin, tooNarrow: false }; }
      const f = fg.querySelector('svg'), side = c.classList.contains('pp-side');
      const ar = f ? (+f.getAttribute('width')) / (+f.getAttribute('height') || 1) : 1;
      // beside its answer line (.pbside): the width the answer line and the 3 mm gap leave; beside the question (.pp-side): 58% of the card
      const cw8 = c.clientWidth - 8 * PX - (c.classList.contains('pbside') ? 3 * PX + c.__aw : 0);
      const w = Math.min((side ? c.clientWidth * 0.58 : cw8) / (ar || 1), side ? 110 * PX : 75 * PX), m = Math.min((side ? 55 : +fg.dataset.min) * PX, w);
      // labels in a drawing print at least 3.5 mm (about 10 pt): the height that needs; past the card's width: not readable
      const lab = +fg.dataset.lab ? +fg.dataset.lab * 3.5 * PX : 0;
      return { fg, w: Math.max(w, +fg.dataset.min === 45 ? 45 * PX : 0, lab), m: Math.max(+fg.dataset.min === 45 ? 45 * PX : m, lab),
        // too narrow: its labels would print under 3.5 mm, or the card's width leaves it under 10 mm tall
        tooNarrow: lab > cw8 / (ar || 1) + 1 || cw8 / (ar || 1) < 10 * PX }; });
    // lay one page out with `cols` cards to a row (not facts); returns {ok, t}: t = how far the drawings grow (0 min, 1 full)
    const lay = (pg, cols, fcols) => {
      const pb = pg.querySelector('.pbody'), cs = [...pg.querySelectorAll('.pp-card')];
      pb.querySelectorAll(':scope > .gstretch').forEach(g => g.classList.remove('gstretch'));     // measure at natural height
      cs.forEach(c => c.classList.remove('pbside'));
      let gi = 0;
      cs.forEach(c => c.querySelectorAll('.pp-fig, .pp-circle.pcx').forEach(fg => fg.style.setProperty('--fh', '0px')));
      // a card's widest line (mm): its min-content width (the prompt's longest unbreakable run, the widest answer box)
      const minc = c => { if (c.__mc == null) { const w0 = c.style.width; c.style.width = 'min-content'; c.__mc = c.getBoundingClientRect().width / PX; c.style.width = w0; } return c.__mc; };
      pg.querySelectorAll('.pbody > .grid').forEach(g => {
        // cols: one number for every review block, or a list (one per review block)
        const gf = g.classList.contains('gf'), n = gf ? (fcols || (young ? 3 : 4)) : Array.isArray(cols) ? cols[gi++] || 2 : cols; g.style.gridTemplateColumns = `repeat(${n},minmax(0,1fr))`;
        // a card takes the full row only when its drawings cannot keep their minimum size in one column, or its widest
        // line (a 4-digit box, a sum kept on one line) is wider than a column
        const colMM = (pb.clientWidth / PX - (n - 1) * 2) / n, isFull = c => !gf && (+c.dataset.minw > colMM || Math.max(minc(c), +c.dataset.pw || 0) > colMM + .3);
        // a quick fact spans 2 columns (or the row) when its widest line is wider than its own column(s); a fact with
        // data-span (item pic_span) at least that many columns
        const gfSpan = c => { const s = Math.min(Math.max(c.dataset.fact === '2' ? 2 : 1, +c.dataset.span || 1), n), w = Math.max(minc(c), +c.dataset.pw || 0);
          return w <= s * colMM + (s - 1) * 2 + .3 ? (s > 1 ? `span ${s}` : '') : w <= 2 * colMM + 2 + .3 ? 'span 2' : `span ${n}`; };
        let run = 0; [...g.children].forEach((c, i, a) => { const full = isFull(c);
          c.classList.toggle('full', full); if (full) run = 0; else run++;
          // a review card left alone at the end of a row takes the rest of the row; quick facts keep one width (left-aligned)
          const end = i === a.length - 1 || isFull(a[i + 1]);
          c.style.gridColumn = gf ? gfSpan(c) : !full && end && run % n ? `span ${n - (run % n) + 1}` : ''; });
        // quick facts fill their rows (Tim, 5 Dec, night: no empty cells beside a short fact): where the next fact does
        // not fit the rest of a row, or the facts end part way along it, the last fact of the row takes the rest of it
        if (gf) { let col = 0, prev = null; const sp = c => { const m = /span (\d+)/.exec(c.style.gridColumn); return m ? +m[1] : 1; };
          const grow = (c, k) => { if (c && k > 0) c.style.gridColumn = `span ${sp(c) + k}`; };
          [...g.children].forEach(c => { const s = Math.min(n, sp(c)); if (col + s > n) { grow(prev, n - col); col = 0; } col = (col + s) % n; prev = c; });
          if (col) grow(prev, n - col); }
      });
      // the drawing beside its answer line (.pbside) when, at its smallest (15 mm, a clock 45 mm, its labels at 3.5 mm),
      // it fits beside the answer line kept on one line (c.__aw: the line's width on one line, px)
      cs.filter(c => c.dataset.bs).forEach(c => {
        const fg = c.querySelector(':scope > .pp-fig'), al = fg.nextElementSibling, sv = fg.querySelector('svg');
        if (c.__aw == null) { const w0 = al.style.width; al.style.width = 'max-content'; c.__aw = al.getBoundingClientRect().width; al.style.width = w0; }
        const ar = (+sv.getAttribute('width') || 1) / (+sv.getAttribute('height') || 1), hmin = Math.max(+fg.dataset.min, (+fg.dataset.lab || 0) * 3.5);
        c.classList.toggle('pbside', hmin * ar * PX <= c.clientWidth - 8 * PX - 3 * PX - c.__aw - .3 * PX); });
      const used = [...pb.children].reduce((h, x) => h + x.getBoundingClientRect().height, 0) + 2 * PX * Math.max(0, pb.children.length - 1);   // the flex gap
      const rows = {}; cs.forEach(c => { const t = Math.round(c.getBoundingClientRect().top); (rows[t] = rows[t] || []).push(c); });
      let narrow = false;
      // each card: its height without drawings (rest) and its drawings (minimum m, full size w)
      const C = cs.map(c => { const F = want(c); if (F.some(f => f.tooNarrow)) narrow = true;
        // ah: beside its answer line, a drawing adds only what it is taller than the line
        const ah = c.classList.contains('pbside') ? c.querySelector(':scope > .pp-fig').nextElementSibling.getBoundingClientRect().height : -1;
        return { c, rest: c.getBoundingClientRect().height, F, ah, side: c.classList.contains('pp-side'), inl: c.classList.contains('pp-inl') }; });
      const add = (x, v) => x.ah >= 0 ? Math.max(0, v - x.ah) : v;
      const R = Object.values(rows).map(r => r.map(c => C[cs.indexOf(c)]));
      /* the drawings share the room by need (Tim's review, 4 Dec): one common drawing height h for the page, each drawing
         held between its minimum and its full size, and at most about half of its card (its drawings no taller than the
         rest of the card); so small drawings grow first and drawings in a row look alike. Spare room after that goes to
         the drawings up to their full size: never blank space while a drawing could still grow. */
      const figH = (f, h, cap) => Math.max(f.m, Math.min(h, f.w, cap));
      const capOf = (x, f, capped) => x.side ? 1e9 : x.inl ? Math.max(x.rest * 3, f.m) / x.F.length : Math.max(x.rest * (capped ? 1 : 2), f.m) / x.F.length;      // half the card (two thirds when room is left); beside the question: no cap
      const cardH = (x, h, capped) => { const fs = x.F.reduce((s2, f) => s2 + (x.side ? figH(f, h, capOf(x, f, capped)) : add(x, figH(f, h, capOf(x, f, capped)))), 0); return x.side ? Math.max(x.rest, fs + 6 * PX) : x.rest + fs; };
      const total = (h, capped) => used + R.reduce((a, r) => { const h0 = Math.max(...r.map(x => x.rest));
        const h1 = Math.max(...r.map(x => cardH(x, h, capped))); return a + h1 - h0; }, 0);
      const room = pb.clientHeight, fits = total(0, true) <= room + 1;
      const search = capped => { let lo = 0, hi = 400 * PX; for (let k = 0; k < 28; k++) { const mid = (lo + hi) / 2; if (total(mid, capped) <= room) lo = mid; else hi = mid; } return lo; };
      let h = search(true), capped = true;
      if (fits && total(400 * PX, true) <= room - 4 * PX) { h = search(false); capped = false; }       // still room: up to two thirds of the card
      let grown = 0, n = 0;
      C.forEach(x => x.F.forEach(f => { const v = figH(f, h, capOf(x, f, capped)); f.fg.style.setProperty('--fh', v + 'px'); grown += f.w > f.m ? (v - f.m) / (f.w - f.m) : 1; n++; }));
      const gs = [...pb.querySelectorAll(':scope > .grid:not(.gf)')];
      const res = { ok: !narrow && fits && pb.scrollHeight <= pb.clientHeight + 2, t: n ? grown / n : 1, need: total(0, true) / PX, room: room / PX };
      // the spare height goes into the last review block (cards taller, content spread), unless it is most of the page
      // (a page with more after it always fills to its foot: no part-empty page before the last)
      if (gs.length && (room - total(h, capped) < 0.3 * room || (pg.nextElementSibling && pg.nextElementSibling.matches('.page:not(.pextra)')))) gs[gs.length - 1].classList.add('gstretch');
      return res;
    };
    // a wide drawing (a balance, a number line) under 20 mm: cubes too small to count, so the second page stays
    const tiny = pg => [...pg.querySelectorAll('.pbody > .grid:not(.gf) .pp-fig svg')].some(v => { const q = v.getBoundingClientRect(), b = v.viewBox.baseVal, ar = b && b.height ? b.width / b.height : q.width / (q.height || 1); return ar > 1.3 && Math.min(q.width, q.height * ar) < 20 * PX; });
    const best = pg => {           // every mix of 2 or 3 to a row for the review blocks; the one where the drawings grow most
      const nG = pg.querySelectorAll('.pbody > .grid:not(.gf)').length;
      const combos = nG && nG <= 4 ? [...Array(1 << nG).keys()].map(k => [...Array(nG).keys()].map(i => (k >> i) & 1 ? 3 : 2)) : [2, 3];
      // the quick facts 4 to a row, or 3 when their boxes would not fit beside the fact (G1 and G2: 1.5 cm boxes)
      let r = null, c0 = combos[0], f0 = young ? 3 : 4;
      for (const fc of young ? [3] : [4, 3]) for (const c of combos) { const x = lay(pg, c, fc);
        if (!r || (x.ok && (!r.ok || x.t > r.t + 0.02)) || (!x.ok && !r.ok && x.need < r.need - 1)) { r = x; c0 = c; f0 = fc; } }
      // homework that would need a second page: the quick facts 2 to a row (a young class's long facts stand one to a row in 3 columns)
      if (!r.ok && document.body.classList.contains('phw')) for (const c of combos) { const x = lay(pg, c, 2); if (x.ok && !tiny(pg) && (!r.ok || x.t > r.t + 0.02)) { r = x; c0 = c; f0 = 2; } }
      return Object.assign(lay(pg, c0, f0), { cols: (Array.isArray(c0) ? c0.join('') : c0) + (f0 === 3 && !young ? 'f3' : '') }); };
    const first = pagesEl.querySelector('.page');
    /* a last step before a second page (Tim, 4 Dec: "we can make the text slightly smaller to fit if needed"): the
       question text, answer lines and quick fact cards in small steps down to 85% of their size, never under 11 pt (fact
       boxes never under 1 cm); the answer digit boxes keep the grade's size. The first size that fits on one page wins. */
    let tk = 1; const sh = document.getElementById('pshrink'); if (sh) sh.remove();
    // answer boxes in a tall drawing (two number lines): 7 mm when that still fits on the one page, else as before (32 mm tall)
    const bigF = [...first.querySelectorAll('.pp-fig[data-minb]')], bigC = [...first.querySelectorAll('.pp-card[data-minwb]')];
    if (bigF.length || bigC.length) {
      const f0 = bigF.map(x => x.dataset.min), c0 = bigC.map(x => x.dataset.minw);
      bigF.forEach(x => { x.dataset.min = x.dataset.minb; }); bigC.forEach(x => { x.dataset.minw = x.dataset.minwb; });
      if (!best(first).ok) { bigF.forEach((x, i) => { x.dataset.min = f0[i]; }); bigC.forEach((x, i) => { x.dataset.minw = c0[i]; }); }
    }
    /* before the text gets smaller: a fact with its box in the sentence ("Fill in the box." 1/5 × 5/6 = [ ] /30) leaves
       out the words "Fill in the box." (the empty box says it): the sum goes beside its number and the box under it, one
       facts column, like the other facts. A sentence that starts with its box keeps the words */
    const fills = [...first.querySelectorAll('.pbody > .gf > .pp-card[data-fact="2"]')].map(c => {
      const pr = c.querySelector('.pp-pr'), al = c.querySelector('.pp-aline'), t = al && al.firstChild;
      if (!pr || pr.textContent !== 'Fill in the box.' || !t || t.nodeType !== 3 || !t.data.trim()) return null;
      const m = /^(.*=)\s*(\d+)\s*$/.exec(t.data) || [0, t.data.trim(), ''];      // 13 ÷ 9 = 1 [ ] /9: the 1 stays with its fraction
      return { c, pr, t, was: t.data, lead: m[1].replace(/ ([^ ]+) =$/, '\u00a0$1\u00a0=').replace(/ (=|×|÷)$/, '\u00a0$1'), rest: m[2] ? m[2] + ' ' : '' }; }).filter(Boolean);
    const short = on => fills.forEach(x => { x.pr.innerHTML = on ? oneLine(esc(x.lead), true) : 'Fill in the box.'; x.t.data = on ? x.rest : x.was;
      x.c.dataset.fact = on ? 1 : 2; x.c.__mc = null; });
    let one = best(first).ok;
    if (!one && fills.length) { short(true); one = best(first).ok; }
    if (!one) {
      const cs0 = getComputedStyle(first), pf = parseFloat(cs0.getPropertyValue('--pf')) || 15, lf = parseFloat(cs0.getPropertyValue('--lf')) || 17, fdw = parseFloat(cs0.getPropertyValue('--fdw')) || 12;
      const st = document.createElement('style'); st.id = 'pshrink'; document.head.appendChild(st);
      for (const k of [0.97, 0.94, 0.91, 0.88, 0.85, 0.82]) {
        st.textContent = `.page{--pf:${Math.max(11, pf * k).toFixed(2)}pt;--lf:${Math.max(11, lf * k).toFixed(2)}pt;--fdw:${Math.max(10, fdw * k).toFixed(2)}mm}`;
        if (best(first).ok) { tk = k; break; }
      }
      // the last step: a picture that holds its answer boxes (pp-inl) goes back to its own smallest size (its boxes
      // under 7 mm), with the text sizes again from the top
      if (tk === 1 && first.querySelector('.pp-fig[data-min0]')) {
        first.querySelectorAll('.pp-fig[data-min0]').forEach(fg => { fg.dataset.min = fg.dataset.min0; });
        first.querySelectorAll('.pp-card[data-minw0]').forEach(c => { c.dataset.minw = c.dataset.minw0; });
        st.textContent = ''; window.__inlLow = true;
        if (!best(first).ok) for (const k of [0.97, 0.94, 0.91, 0.88, 0.85, 0.82]) {
          st.textContent = `.page{--pf:${Math.max(11, pf * k).toFixed(2)}pt;--lf:${Math.max(11, lf * k).toFixed(2)}pt;--fdw:${Math.max(10, fdw * k).toFixed(2)}mm}`;
          if (best(first).ok) { tk = k; break; }
        }
      }
      // an answer key: without the "Answer: 9" lines that repeat what the boxes say (kdup), when that keeps it on one page
      if (!best(first).ok && first.querySelector('.kdup')) {
        const was = st.textContent, HIDE = '.kdup{display:none}';
        for (const k of [1, 0.97, 0.94, 0.91, 0.88, 0.85]) {
          st.textContent = HIDE + (k < 1 ? `.page{--pf:${Math.max(11, pf * k).toFixed(2)}pt;--lf:${Math.max(11, lf * k).toFixed(2)}pt;--fdw:${Math.max(10, fdw * k).toFixed(2)}mm}` : '');
          if (best(first).ok) { tk = k; break; }
        }
        if (!best(first).ok) st.textContent = was;
      }
      if (tk === 1 && !st.textContent) st.remove();
    }
    if (fills.length && !best(first).ok) short(false);      // it goes onto 2 pages anyway: the words come back
    // no room for a wide card: two rulers stand one under the other, so their numbers still print large enough to read
    const rs = bigC.filter(c => c.dataset.minw !== c.dataset.minwb).map(c => c.querySelector('.pp-circle.pcx:not(.pstack)')).filter(x => x && x.querySelectorAll('.pp-chsvg > svg').length === 2 && x.querySelector('text.rl'));
    if (rs.length && best(first).ok) {
      rs.forEach(x => { x.classList.add('pstack'); x.style.setProperty('--n', 2); });
      if (!best(first).ok) rs.forEach(x => x.classList.remove('pstack'));
    }
    const r1 = best(first); window.__one = { need_mm: Math.round(r1.need), room_mm: Math.round(r1.room), narrow: r1.ok ? false : r1.need <= r1.room + 1 };
    // what the one-page layout measured, block by block and card by card (handoff/warmups-all/cardinfo.html reads it)
    window.__lay1 = { cols: r1.cols, blocks: [...first.querySelectorAll('.pbody > *')].map(b => ({ cls: b.className, h_mm: +(b.getBoundingClientRect().height / PX).toFixed(1),
      cards: [...b.querySelectorAll(':scope > .pp-card')].map(c => ({ n: (c.querySelector('.pp-n, .pp-num') || {}).textContent || '', h_mm: +(c.getBoundingClientRect().height / PX).toFixed(1),
        w_mm: +(c.getBoundingClientRect().width / PX).toFixed(1), minw: +c.dataset.minw || 0, fact: c.dataset.fact || '', full: c.classList.contains('full'),
        figs: [...c.querySelectorAll('.pp-fig, .pp-circle.pcx')].map(f => +(f.getBoundingClientRect().height / PX).toFixed(1)) })) })) };
    if (!r1.ok) {
      // more pages: split by height (each card's height at its minimum drawing size), in order; a section that goes on
      // repeats its bar; every later page has the title line and the footer
      const cards = [...first.querySelectorAll('.pp-card')];
      const hts = cards.map(c => c.getBoundingClientRect().height), total = hts.reduce((a, b) => a + b, 0);
      // pages with the cards cut at `bounds` (card indexes where a new page starts)
      const build = bounds => {
        pagesEl.innerHTML = printOrig;
        const pg1 = pagesEl.querySelector('.page'), cs = [...pg1.querySelectorAll('.pp-card')], B = [0, ...bounds, cs.length], made = [];
        for (let p = 1; p < B.length - 1; p++) {
          const pg = pg1.cloneNode(false);
          pg.innerHTML = `<div class="phead">${pg1.querySelector('.ttl').outerHTML}<span class="pn"></span></div><div class="pbody"></div>${pg1.querySelector('.pfoot').outerHTML}`;
          const pb = pg.querySelector('.pbody');
          [...pg1.querySelectorAll('.pbody > .grid')].forEach(g => {
            const bar = g.previousElementSibling && g.previousElementSibling.matches('.sbar') ? g.previousElementSibling : null;
            const move = [...g.children].filter(c => { const i = cs.indexOf(c); return i >= B[p] && i < B[p + 1]; }); if (!move.length) return;
            if (bar) pb.appendChild(move.length === g.children.length ? bar : bar.cloneNode(true));
            const g2 = document.createElement('div'); g2.className = g.className; move.forEach(c => g2.appendChild(c)); pb.appendChild(g2);
            if (!g.children.length) g.remove();
          });
          made.push(pg);
        }
        const xp = pagesEl.querySelector('.pextra'); made.forEach(pg => pagesEl.insertBefore(pg, xp));
        const sa = pg1.querySelector('.pans'); if (sa && made.length) made[made.length - 1].querySelector('.pbody').appendChild(sa);
        const R = [pg1, ...made].map(best);
        return { ok: R.every(r => r.ok), pages: R, fill: Math.min(...R.map(r => r.need / r.room)) };
      };
      const cut = np => { const at = []; let acc = 0, k = 1;
        hts.forEach((h, i) => { acc += h; if (k < np && acc >= total * k / np && i < cards.length - 1) { at.push(i + 1); k++; } });
        while (at.length < np - 1) at.push(cards.length); return at; };
      // pages filled in order: each page takes as many questions as fit at their minimum sizes (so no page but the last
      // is left part-empty); the drawings then grow into what is left on each page
      const bounds = []; let start = 0, done = false;
      while (!done && bounds.length < 3) {
        let end = cards.length;
        for (; end > start + 1; end--) { const r = build(bounds.concat(end < cards.length ? [end] : [])); if (r.pages[bounds.length].ok) break; }
        if (end >= cards.length) { done = true; break; }
        bounds.push(end); start = end;
      }
      build(bounds); done = true;
    }
    // axis labels at least the answer digits' size (the digit font is 0.72 of the digit space)
    const dmm = parseFloat(getComputedStyle(pagesEl.querySelector('.page')).getPropertyValue('--dw')) || 12;
    pagesEl.querySelectorAll('.pp-side .pp-fig svg').forEach(sv => sizeAxisLabels(sv, 0.72 * dmm * PX));
    const all = pagesEl.querySelectorAll('.page');
    window.__fit = [...all].map(pg => { const r = best(pg); return { cols: r.cols, grow: +r.t.toFixed(2), need_mm: Math.round(r.need), room_mm: Math.round(r.room), text: tk }; });
    // a drawing that holds its answer boxes grows into the empty height left in its own card until the boxes are 7 mm (audit 6)
    pagesEl.querySelectorAll('.pp-card.pp-inl').forEach(c => { const fg = c.querySelector(':scope > .pp-fig'), bs = fg ? [...fg.querySelectorAll('rect[data-q], rect[data-qp]')] : []; if (!bs.length) return;
      const mm = Math.min(...bs.map(b => b.getBoundingClientRect().height)) / PX, h0 = fg.getBoundingClientRect().height; if (!(mm > 0) || mm >= 7) return;
      const cs = getComputedStyle(c), kids = [...c.children], used = kids.reduce((a, k) => a + k.getBoundingClientRect().height, 0) + (parseFloat(cs.rowGap) || 0) * (kids.length - 1) + parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom);
      const slack = c.clientHeight - used - 2 * PX; if (slack > 2) fg.style.setProperty('--fh', Math.min(h0 * 7 / mm, h0 + slack) + 'px'); });
    const mainP = [...all].filter(pg => !pg.matches('.pextra'));
    all.forEach(pg => { const pn = pg.querySelector('.phead .pn'), i = mainP.indexOf(pg); if (!pn) return;
      // a student paper: the number alone (the extra page is 2; its title says it is optional); an assessment: Page n of N
      pn.textContent = document.body.classList.contains('pkid') ? String(i < 0 ? mainP.length + 1 : i + 1) : i < 0 ? 'Page 2: extra (optional)' : `Page ${i + 1} of ${mainP.length}`;
      const slot = pg.querySelector('.pfoot .pnslot'); if (slot) slot.textContent = pn.textContent;
      // the score box moves left by the number's own width and a small gap (S10)
      const sc = pn.parentElement.querySelector(':scope > .hsc'); if (sc) sc.style.marginRight = (pn.getBoundingClientRect().width + 22) + 'px';
      // a later page (title only): the number's bottom on the bottom of the title's first line (it reaches up into the
      // page's top margin), so it stays clear of the line under the title
      const ttl = pn.parentElement.matches('.phead') && pn.parentElement.querySelector(':scope > .ttl');
      if (ttl) { const sm = ttl.querySelector(':scope > small'), ph = pn.parentElement.getBoundingClientRect();
        const line = sm ? sm.getBoundingClientRect().top - parseFloat(getComputedStyle(ttl).rowGap || 0) : ttl.getBoundingClientRect().bottom;
        pn.style.top = (line - ph.top - pn.getBoundingClientRect().height) + 'px';
        // a long title ("... · ANSWER KEY") stays clear of the number: a little smaller, then in from both sides
        const hit = () => { const g = document.createRange(), N = pn.getBoundingClientRect(); g.selectNodeContents(ttl); return [...g.getClientRects()].some(q => q.width && q.right > N.left - 12 && q.left < N.right && q.bottom > N.top + 1 && q.top < N.bottom - 1); };
        for (let k = .95; k > .62 && hit(); k -= .05) ttl.style.fontSize = (16 * k) + 'pt'; } });
  }

  /* ---------------------------------------------------------------- 7. key view: Show steps and Show answer */
  function keyView() {
    const sec = el => el.closest('section');
    const done = S => { const kp = S.querySelector('.pp-kp'), a = S.querySelector('.pp-ans');
      S.classList.toggle('pp-done', !!kp && (+kp.dataset.k === +kp.dataset.n || (a && !a.hidden))); };
    function go(S, k) {
      const kp = S.querySelector('.pp-kp'); if (!kp) return;
      const st = JSON.parse(kp.dataset.steps || '[]'), n = st.length; k = Math.max(0, Math.min(n, k)); kp.dataset.k = k;
      kp.querySelectorAll('.pp-step').forEach((li, i) => { li.classList.toggle('pp-seen', i < k - 1); li.classList.toggle('pp-now', i === k - 1); li.classList.toggle('pp-on', i < k); });
      kp.querySelector('.pp-of').textContent = `Step ${k} of ${n}`;
      kp.querySelector('[data-step="next"]').disabled = k >= n; kp.querySelector('[data-step="back"]').disabled = k <= 0;
      // the picture: each step's parts light up in the step's color; earlier steps' parts stay, softer
      S.querySelectorAll('.pp-lit').forEach(x => { x.classList.remove('pp-lit', 'pp-lit-old'); x.style.removeProperty('--lc'); });
      st.slice(0, k).forEach((x, i) => (x.light || []).forEach(q => { try { S.querySelectorAll('.pp-fig ' + q).forEach(el => { el.classList.add('pp-lit'); el.classList.toggle('pp-lit-old', i < k - 1); el.style.setProperty('--lc', x.color); }); } catch (e) { } }));
      // the Guide's Say line follows the step
      const cur = st[k - 1], id = S.dataset.id;
      document.querySelectorAll('.pp-gsay').forEach(p => { if (p.dataset.id !== id) return; if (!p.dataset.orig) p.dataset.orig = p.textContent;
        p.textContent = cur ? (cur.say || `Say: "${(cur.what + (cur.chg ? ': ' + cur.chg : '')).replace(/[.\s]+$/, '')}."`) : p.dataset.orig; });
      done(S);
    }
    document.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('.pp-kb [data-step]'); if (!b) return;
      e.stopPropagation(); const S = sec(b), kp = S.querySelector('.pp-kp'), k = +kp.dataset.k;
      go(S, b.dataset.step === 'next' ? k + 1 : b.dataset.step === 'back' ? k - 1 : 0);
    }, true);
    document.querySelectorAll('#stage .pp-kp').forEach(kp => go(sec(kp), 0));
    // Show answer (the player's Answer button): only the final answer; the slide changing hides it again
    const mo = new MutationObserver(ms => ms.forEach(m => done(sec(m.target))));
    document.querySelectorAll('#stage .pp-ans').forEach(a => mo.observe(a, { attributes: true, attributeFilter: ['hidden'] }));
    window.AwsajPaper.step = (k, S) => go(S || document.querySelector('#stage section.on'), k);
  }

  /* Show me on each question (Tim, 23 Dec: "it can show on each problem like the show me button"). A question waits (pp-wait):
     the slide is the clean test, no steps, no tools, the test's own note in the Guide. Its Show me button (in the slide's
     bar) opens its animated steps; from then on its Make it / See it / Write it / Know it buttons and its Best tools stay.
     &q=<question id or number>&show=1 (the Paper view's buttons, lessons/tests/view.js) opens that question the same way. */
  const PLAY = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6 4l14 8-14 8z" fill="currentColor"/></svg>';
  function showMe(L) {
    const all = [...document.querySelectorAll('#stage > section')], P = () => (window.AwsajPlayer || {}).nav;
    function open(S) {
      const i = all.indexOf(S), g = (L.guideProblems || {})[S.dataset.q]; if (i < 0 || !g) return;
      S.classList.remove('pp-wait'); S.classList.add('pp-shown'); if (g.html) L.guideSlides[i] = g.html;
      const b = S.querySelector('.pp-show'); if (b) { b.disabled = true; b.lastChild.data = 'Opening…'; }   // the first one can wait for the steps' files
      if (P()) P().go(i);
      let t = 0; (function steps() { const A = window.AwsajSteps; if (A && A.ready !== false && A._item && A._item(S.dataset.q)) { Promise.resolve(A.open(S.dataset.q)).catch(() => {}).then(() => { if (b) b.remove(); }); return; } if (t++ < 100) setTimeout(steps, 100); })();
    }
    all.filter(S => S.classList.contains('pp-wait')).forEach(S => {
      const bar = S.querySelector(':scope > .bar'); if (!bar) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'pp-show'; b.innerHTML = PLAY + 'Show me';
      b.title = 'Show me: the steps for this question, one at a time, with its tools'; b.setAttribute('aria-label', 'Show me how to do this question');
      b.addEventListener('click', e => { e.stopPropagation(); open(S); });
      bar.insertBefore(b, bar.querySelector(':scope > small'));
    });
    const q = Q.get('q'), at = q && all.find(S => S.dataset.id === q || S.dataset.q === 'q-' + q);
    if (at) { let t = 0; (function wait() { if (!(P() && window.AwsajSteps) && t++ < 200) return setTimeout(wait, 50); if (Q.get('show') === '1') open(at); else P().go(all.indexOf(at)); })(); }
    Object.assign(window.AwsajPaper, { showMe: q => { const S = all.find(x => x.dataset.id === q || x.dataset.q === q); if (S) open(S); } });
  }

  // once the player is loaded: the questions' Answer buttons and the size of the charts' labels
  function afterPlayer() {
    // Answer in the question's corner button (lessons/player/probmenu.js): a question with its own answer on the slide
    // (the key view; a warm-up's answer, also in the student view) shows or hides it, as the player's Answer button does
    let tm = 0;
    (function menus() {
      const PM = window.AwsajProbMenu;
      if (!(PM && PM.ready) && tm++ < 300) return setTimeout(menus, 50);
      if (!PM) return;
      document.querySelectorAll('#stage section.pp-q').forEach(S => { if (!S.querySelector('.pp-ans')) return;
        PM.add(PM.get(S, S.dataset.q, 'slide'), 'answer', () => { const b = document.getElementById('ansBtn'); if (b && S.classList.contains('on')) b.click(); }); });
    })();
    // grids and charts: the axis labels at least as big as the answer digits on the shown slide
    const sizeOn = () => { const S = document.querySelector('#stage section.on'); if (!S) return;
      const st = document.getElementById('stage'), k = st ? st.getBoundingClientRect().width / 1600 : 1, d = S.querySelector('.pp-box i');
      const px = (d ? parseFloat(getComputedStyle(d).fontSize) : 76) * k;
      S.querySelectorAll('.pp-side .pp-fig svg').forEach(sv => sizeAxisLabels(sv, px));
      S.querySelectorAll('.pp-card .pp-circle').forEach(spaceOut);
      S.querySelectorAll('.pp-card.pp-wide').forEach(fitWide); };
    // words to circle stand apart, so "flat face" and "corner" do not read as one line; long ones go under each other
    function spaceOut(c) {
      if (c.dataset.fit || c.querySelector('svg, .pp-chpic')) return; c.dataset.fit = 1;
      const px = parseFloat(getComputedStyle(c).fontSize), K = [...c.children], rect = e => e.getBoundingClientRect();
      const bad = () => { const k = rect(c).width / (c.offsetWidth || 1) || 1, fs = parseFloat(getComputedStyle(c).fontSize);
        return K.some((e, i) => { const a = rect(e), n = K[i + 1] && rect(K[i + 1]); return (!e.querySelector('*') && a.height > 2.4 * fs * k) || (n && (n.top >= a.bottom || n.left - a.right < 60 * k)); }); };
      let z = 1; while (bad() && z > 0.62) { z -= 0.06; c.style.fontSize = Math.round(px * z) + 'px'; }
      if (bad()) { c.classList.add('pp-stack'); c.style.fontSize = Math.min(px, 64) + 'px'; }
    }
    // a question with many lines: its words, boxes and choices get smaller together until all of it is in its card and its
    // drawings keep a size the class can read (26 Dec: three "True False" lines ran out of the card)
    function fitWide(c) {
      if (c.dataset.fit) return; c.dataset.fit = 1;
      const kids = [...c.children].filter(e => !e.matches('.pp-fig')), figs = [...c.querySelectorAll(':scope > .pp-fig')];
      const bad = () => { const r = c.getBoundingClientRect(), k = r.width / (c.offsetWidth || 1);
        return c.scrollHeight > c.clientHeight + 2 || c.scrollWidth > c.clientWidth + 2 || [...c.children].some(e => { const b = e.getBoundingClientRect(); return b.top < r.top - 1 || b.bottom > r.bottom + 1; })
          || (figs.length && figs.some(f => f.getBoundingClientRect().height < 230 * k)); };
      for (let z = 0.94; z > 0.42 && bad(); z -= 0.06) kids.forEach(e => { e.style.zoom = (e.matches('.pp-ch') ? Math.max(z, 0.76) : z).toFixed(2); });
    }
    new MutationObserver(() => requestAnimationFrame(sizeOn)).observe(document.getElementById('stage') || document.body, { subtree: true, attributes: true, attributeFilter: ['class'] });
    setTimeout(sizeOn, 300);
  }

  /* ---------------------------------------------------------------- go */
  // the words check (lessons/_kit/tests/check_prompt_text.js, under Node with a small DOM): it gets the functions that
  // build a question's words and nothing else runs. No page sets window.__paperCheck.
  if (typeof window.__paperCheck === 'function') { window.__paperCheck({ forms, pickItem, card, plain }); return; }
  // a lesson page (lessons/player/homework.js): the homework's questions become slides of the lesson; nothing else runs
  if (typeof window.__paperEmbed === 'function') { window.__paperEmbed({ forms, build, applyFluency, ladderUrl, hwOffset, hwGiven, afterPlayer, site }); return; }
  // second run, at the end of the written page: the player is loaded
  if (document.currentScript && document.currentScript.dataset.after) {
    const L = window.LESSON || {};
    window.AwsajPaper = { key: !!(L.paper && L.paper.key), items: (L.guideSlides || []).length - 1 };
    if (L.paper && L.paper.key) keyView();
    if (L.paper && L.paper.help) showMe(L);
    afterPlayer();
    return;
  }
  if (Q.get('print')) {
    const src = Q.get('src') || '', isKey = Q.get('view') === 'key';
    if (!src || /^(https?:)?\/\//i.test(src) || /\.\./.test(src)) return fail('Only papers on this website can be printed.');
    // a lesson's paper comes from its one lesson file on the live site (databundles block at the top of this file)
    let d; try { const bt = window.awsajBundleText && window.awsajBundleText(site(src));
      if (bt) d = JSON.parse(bt); else { const x = new XMLHttpRequest(); x.open('GET', site(src), false); x.send(); if (x.status !== 200) throw new Error('not found'); d = JSON.parse(x.responseText); } }
    catch (e) { return fail('The paper\'s questions were not found (' + src + ').'); }
    const all = forms(d), F = all.find(f => f.id === (Q.get('form') || '')) || (all.length === 1 ? all[0] : null);
    if (!F || !F.items.length) return fail('This paper has no questions yet.');
    let flu = null;
    if (ladderUrl(F)) { try { const x = new XMLHttpRequest(); x.open('GET', site(ladderUrl(F)), false); x.send(); if (x.status === 200) flu = applyFluency(F, JSON.parse(x.responseText)); } catch (e) { flu = null; } }
    if (flu && !isKey && Q.get('seen') !== '0' && /home/i.test((F.generic || {}).kind || '')) hwGiven(lessonSlug(F), flu.grade);
    let std = ''; const sl = (src.match(/lessons\/papers\/([^/]+)\//) || [])[1];      // lessons/player/standards.json, "~" = the nearest standard
    if (sl && !/^(fluency|assess)/.test(sl)) { try { const x = new XMLHttpRequest(); x.open('GET', PLAYER + 'standards.json', false); x.send(); if (x.status === 200) std = JSON.parse(x.responseText)[sl] || ''; } catch (e) { std = ''; } }
    printPage(d, F, isKey, flu, std && (std[0] === '~' ? 'Nearest standard ' + std.slice(1) : 'Standard ' + std));
    return;
  }
  (async function main() {
    const pdf = Q.get('pdf'), view = Q.get('view');
    let src = Q.get('src'), form = Q.get('form') || '', isKey = view === 'key';
    if (!src && !pdf) return fail('No paper was named. Open it from the assessment strip ("Slides").');
    if (!src) src = pdf.replace(/[^/]*$/, '') + 'items.json';
    if (/^(https?:)?\/\//i.test(src) || /\.\./.test(src)) return fail('Only papers on this website can be opened.');
    let d; try { d = await getJSON(site(src)); } catch (e) { return fail('The paper\'s questions were not found (' + e.message + ').'); }
    const all = forms(d);
    let F = null;
    if (pdf) {
      const want = rel(pdf);
      F = all.find(f => rel(f.paper) === want) || all.find(f => rel(f.key) === want);
      if (F && rel(F.key) === want && rel(F.paper) !== want) isKey = true;
      if (!F && KEY.test(want)) { F = all.find(f => rel(f.paper) === want.replace(KEY, '.pdf')); if (F) isKey = true; }
    } else F = all.find(f => f.id === form) || (all.length === 1 ? all[0] : null);
    if (!F) return fail('This paper has no question list yet, so it cannot be shown as slides. Open the PDF instead.');
    if (!F.items.length) return fail('This paper has no questions yet.');
    const cells = F.generic ? null : await paperCells(F, F.items.length, isKey);
    const nav = F.generic ? await partsNav(d, src, isKey) : null;
    let flu = null;
    if (ladderUrl(F)) { try { flu = applyFluency(F, await getJSON(site(ladderUrl(F)))); } catch (e) { flu = null; } }
    const ask = Q.get('help') === 'ask', help = (ask || Q.get('help') === '1') && !F.generic ? await helpFor(src, F) : null;
    const html = build(d, F, isKey, src.replace(/^\/+/, ''), cells, nav, flu, null, help, ask);
    document.open(); document.write(html); document.close();
  })();
})();
