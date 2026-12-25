/* Elementary Math: keep the site working when a school network drops the connection (Tim, 15 Dec 2026).

   On the school Promethean board (Chromebox, QF network) the site often fails with "awsajmath.github.io unexpectedly
   closed the connection" (ERR_CONNECTION_CLOSED): something on the network cuts the link part way. Nothing on a page can
   help once its own HTML fails to load, so this service worker sits between the browser and the network:

   - Network first, always: when the network works, teachers get the newest page, never an old copy.
   - If a request fails, it is tried once more (most cuts are one-off).
   - Every page, script, style, picture and lesson file that loads is kept in the browser's cache. If the network fails
     again, or is stuck for more than 10 seconds, the kept copy is shown. So any lesson opened once on the board keeps
     working on the board.
   - A page never opened before shows a short "Connection dropped" page that tries again by itself every few seconds,
     with a link to the backup copy of the site.

   Only this site's own files (same origin, GET) are touched: sign-in, feedback and My Teaching calls to the tracker
   Worker go straight to the network. To turn it off for one visit, add ?nosw to the address.
   Change VERSION to start a fresh cache. */
'use strict';

var VERSION = 'awsaj-v1';
var MAX_ENTRIES = 800;
var SLOW_MS = 10000;
// The site is on two hosts (Tim, 15 Dec): GitHub Pages and Cloudflare (awsajmath.cultivatingthedigital.org). The
// "Open the backup site" button goes to the other one, so a network that blocks one host can still reach the other.
var GITHUB = 'https://awsajmath.github.io/awsajacademymath/';
var CLOUDFLARE = 'https://awsajmath.cultivatingthedigital.org/';
var BACKUP = /github\.io$/.test(self.location.hostname) ? CLOUDFLARE : GITHUB;
var HERE = new URL('./', self.location.href).pathname;   // this copy's site root: /awsajacademymath/ or /

self.addEventListener('install', function (e) {
  self.skipWaiting();
  e.waitUntil(caches.open(VERSION).then(function (c) {
    return c.add(new Request('./', { cache: 'reload' })).catch(function () {});
  }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k.indexOf('awsaj-') === 0 && k !== VERSION; })
      .map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

var puts = 0;
function keep(req, res) {
  if (!res || res.status !== 200 || res.type !== 'basic') return;
  var copy = res.clone();
  caches.open(VERSION).then(function (c) {
    return c.put(req, copy).then(function () {
      if (++puts % 25) return;
      return c.keys().then(function (keys) {   // oldest first: drop the oldest past the cap
        return Promise.all(keys.slice(0, Math.max(0, keys.length - MAX_ENTRIES)).map(function (k) { return c.delete(k); }));
      });
    });
  }).catch(function () {});
}

function fromNet(req) {
  return fetch(req).catch(function () {
    return new Promise(function (ok) { setTimeout(ok, 700); }).then(function () { return fetch(req); });
  });
}

function kept(req) {
  return caches.match(req).then(function (hit) {
    if (hit || req.mode !== 'navigate') return hit;
    return caches.match(req, { ignoreSearch: true });   // same page with other ?layout=... settings
  });
}

function droppedPage(url) {
  var back = BACKUP;
  try { var p = new URL(url); back = BACKUP + (p.pathname.indexOf(HERE) === 0 ? p.pathname.slice(HERE.length) : p.pathname.replace(/^\//, '')) + p.search; } catch (e) {}
  var html = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<title>Connection dropped · Elementary Math</title><style>' +
    'body{margin:0;font-family:"Segoe UI",Arial,sans-serif;background:#f4f7fb;color:#1f2a44;display:flex;min-height:100vh;align-items:center;justify-content:center}' +
    '.box{background:#fff;border-radius:16px;box-shadow:0 4px 18px rgba(0,0,0,.08);padding:36px 44px;max-width:560px;text-align:center}' +
    'h1{font-size:28px;margin:0 0 12px;color:#1d4ed8}p{font-size:19px;line-height:1.45;margin:10px 0}' +
    'a.btn{display:inline-block;margin:14px 8px 0;padding:12px 22px;border-radius:10px;font-size:18px;font-weight:700;text-decoration:none}' +
    '.go{background:#1d4ed8;color:#fff}.alt{background:#e8eefc;color:#1d4ed8}small{color:#667}</style></head><body><div class="box">' +
    '<h1>The school network dropped the connection</h1>' +
    '<p>Trying again in <b id="n">5</b> seconds&hellip;</p>' +
    '<a class="btn go" href="" onclick="location.reload();return false">Try again now</a>' +
    '<a class="btn alt" target="_blank" rel="noopener" href="' + back.replace(/"/g, '&quot;') + '">Open the backup site</a>' +
    '<p><small>Pages you have opened before on this board keep working, even when the connection drops.</small></p>' +
    '</div><script>var n=5,t=document.getElementById("n");setInterval(function(){n--;if(n<=0){location.reload();}else{t.textContent=n;}},1000);</script>' +
    '</body></html>';
  return new Response(html, { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } });
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || req.headers.has('range')) return;
  var url;
  try { url = new URL(req.url); } catch (err) { return; }
  if (url.origin !== self.location.origin || /[?&]nosw\b/.test(url.search)) return;

  e.respondWith(new Promise(function (resolve, reject) {
    var done = false, timer = null;
    function finish(r) { if (!done) { done = true; clearTimeout(timer); resolve(r); } }
    var net = fromNet(req).then(function (res) { keep(req, res); return res; });
    // stuck network: after SLOW_MS show the kept copy (the network answer still refreshes the cache when it comes)
    timer = setTimeout(function () { kept(req).then(function (hit) { if (hit) finish(hit); }); }, SLOW_MS);
    net.then(finish, function (err) {
      kept(req).then(function (hit) {
        if (hit) finish(hit);
        else if (req.mode === 'navigate') finish(droppedPage(req.url));
        else if (!done) { done = true; clearTimeout(timer); reject(err); }
      });
    });
  }));
});
