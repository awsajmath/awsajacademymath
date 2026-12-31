/* The live part of the PD, shared by the book (my-book.js) and the presenter's Live page (live.html). The store is pd/live/worker.js.
   here: only on the site's own address, where the store is. Everything else works without it. */
window.AwsajPdLive = (function () {
  'use strict';
  var BASE = location.origin + '/pd-live/', here = /^(awsajmath\.cultivatingthedigital\.org|localhost|127\.0\.0\.1)$/.test(location.hostname);
  function call(m, p, b, key) {
    var c = new AbortController(), t = setTimeout(function () { c.abort(); }, 9000), h = {}; if (key) h.authorization = 'Bearer ' + key; if (b) h['content-type'] = 'application/json';
    return fetch(BASE + p, { method: m, headers: h, body: b ? JSON.stringify(b) : undefined, signal: c.signal, cache: 'no-store' }).then(function (r) { clearTimeout(t); if (!r.ok) throw r.status; if (!/json/.test(r.headers.get('content-type') || '')) throw 0; return r.json(); });
  }
  return { here: here,
    // the activity number of each page of the book, as on the slides
    no: { today: '0', a1: '1a', a1b: '1b', a2: '2', a4: '2b', a3: '3', a3b: '3b', s2: '↺', a4b: '4a', a4t: '4b', a4s: '4c', a4c: '4d', a5: '5', a5b: '5', a6: '6', a7: '7', a8: '8', exit: '✓' },
    // sent: the ticks and answers of the activity pages. Never sent: names, notes, their own class, a student they think of, and what one partner says about the other (the store refuses them too)
    secret: function (k) { return !/^(today|a1|a1b|a2|a3|a3b|a4|a4b|a4t|a4s|a4c|a5|a6|a7|a8|s2|exit)-/.test(k) || /notes$|who-|group-name$|-row-\d-group$|^a1b-student-|^a4s-this-student|^a4s-what-i-will-say|^a4c-(i-liked|next-time|said|asked|used|showed)/.test(k); },
    open: function () { return call('POST', 'open', {}); }, check: function (r) { return call('GET', 'r/' + r).then(function (x) { return !!x.live; }); }, look: function (r) { return call('GET', 'r/' + r); }, start: function (r, k, p, team) { return call('PUT', 'r/' + r + '/at', { p: p, team: team || '', ask: typeof team === 'string', w: team === null }, k); }, put: function (r, b) { return call('PUT', 'r/' + r + '/book', b); },
    all: function (r, k) { return call('GET', 'r/' + r + '/all', null, k); }, end: function (r, k) { return call('DELETE', 'r/' + r, null, k); } };
})();
