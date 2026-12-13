/* Awsaj Math: a lesson's small data files served as one file per lesson (Tim, 13 Dec: the site must stay under Cloudflare's
   19,000-file limit, so the weekly quizzes fit).

   The builders still write one small file per lesson, and those files stay on GitHub:
     lessons/papers/<slug>/<kind>.json      (parts, exit, warmup-core, warmup-support, homework-core, homework-support)
     lessons/guide3/<slug>.json             (the Guide's SAY / ASK / LOOK FOR lines)
     lessons/player/res/<slug>.json         (the Resources button)
     lessons/player/paper_matches/<slug>.json  (Easier / Same / Harder on paper questions)
   The live site publishes only lessons/bundles/<slug>.json, made from them by `python3 lessons/_kit/publish.py --write`:
     {"papers/<kind>": ..., "guide3": ..., "res": ..., "paper_matches": ...}   (up to 10 files in one; a lesson's page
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
  var real = window.fetch, cache = {};
  var G = '((?:pk|k|g[1-5])-[^/]+)';
  var RULES = [   // [path pattern, the key in the lesson's file]
    [new RegExp('/lessons/papers/' + G + '/([a-z0-9-]+)\\.json$'), function (m) { return 'papers/' + m[2]; }],
    [new RegExp('/lessons/guide3/' + G + '\\.json$'), function () { return 'guide3'; }],
    [new RegExp('/lessons/player/res/' + G + '\\.json$'), function () { return 'res'; }],
    [new RegExp('/lessons/player/paper_matches/' + G + '\\.json$'), function () { return 'paper_matches'; }]
  ];
  function load(url) {
    if (!cache[url]) cache[url] = real.call(window, url).then(function (r) { return r.ok ? r.json() : {}; })
      .catch(function () { delete cache[url]; return {}; });
    return cache[url];
  }
  function match(url) {
    var u = new URL(url, location.href);
    if (u.origin !== location.origin || u.search) return null;
    var p = decodeURIComponent(u.pathname);
    for (var i = 0; i < RULES.length; i++) {
      var m = RULES[i][0].exec(p);
      if (m) return { bundle: new URL(p.slice(0, m.index) + '/lessons/bundles/' + m[1] + '.json', u.href).href, key: RULES[i][1](m) };
    }
    return null;
  }
  // the same answer for code that must read synchronously (the paper player's print view): the lesson's JSON text,
  // or null when it is not in the lesson's file (then read the per-lesson path as before)
  var syncCache = {};
  window.awsajBundleText = function (url) {
    try {
      var t = match(url); if (!t) return null;
      if (!(t.bundle in syncCache)) {
        var x = new XMLHttpRequest(); x.open('GET', t.bundle, false); x.send();
        syncCache[t.bundle] = x.status === 200 ? JSON.parse(x.responseText) : {};
      }
      var d = syncCache[t.bundle];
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
