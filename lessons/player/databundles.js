/* Elementary Math: a lesson's small data files served as one file per lesson (Tim, 13 Dec: the site must stay under Cloudflare's
   19,000-file limit, so the weekly quizzes fit).

   The builders still write one small file per lesson, and those files stay on GitHub:
     lessons/papers/<slug>/<kind>.json      (parts, exit, warmup-core, warmup-support, homework-core, homework-support)
     lessons/guide3/<slug>.json             (the Guide's SAY / ASK / LOOK FOR lines)
     lessons/player/res/<slug>.json         (the Resources button)
     lessons/player/paper_matches/<slug>.json  (Easier / Same / Harder on paper questions)
     lessons/steps-write/<slug>.json        (the words and pictures of the Steps)
   The live site publishes only lessons/bundles/<slug>.z (the JSON, deflated: about 7 times smaller; Tim, 14 Dec, GitHub
   Pages' 1 GB limit), made from them by `python3 lessons/_kit/publish.py --write`:
     {"papers/<kind>": ..., "guide3": ..., "res": ..., "paper_matches": ..., "steps-write": ...}   (up to 11 files in one; a lesson's page
   needs most of them anyway, so a lesson still downloads only its own data. One file per grade was tried first: a
   lesson page then pulled about 1.6 MB of other lessons' papers.)

   This script wraps window.fetch, so every reader keeps asking for the per-lesson path and gets the same JSON back:
   the lesson's file is fetched once per page, and the asked-for part is returned as the response. A part that is not in
   the lesson's file (a local copy without bundles, or a file built after the last --write) falls through to the normal
   fetch, so nothing breaks off the live site. window.awsajBundleText(url) gives the same answer synchronously (the
   paper player's print view reads its paper with a synchronous request).

   Keep this block the same in its three copies: this file is the source. The same code is pasted at the top of
   lessons/player/player.js (lesson pages), lessons/paper/paper.js (the paper player) and home/home.js (home page),
   because those load before any reader asks; lessons/_kit/tests/databundles_test.js checks that they match. */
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
