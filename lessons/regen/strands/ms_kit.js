/* Shared helpers for the second round of measurement problems (area2.js, units2.js, time2.js, money2.js ...).
 *
 * ms.fam(type, def) registers a type whose tiers each hold one size of numbers:
 *   def = { label, grades, tiers: [{ hi, ... }], make(r, t, P, ms) }
 * make() works everything out from the seeded r(), so the same code always gives the same problem.
 * The lesson problem's own size is P.mx (its biggest given number, from measure2_params.py): Same is the first tier that
 * reaches it, but never the first or the last tier, so Easier, Same and Harder are always there.
 * P.q is the lesson's own words with {names} where its numbers were: ms.say(P.q, values) puts the new numbers in.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('ms_kit.js: load regen.js first');
  var K = Regen.kit, FONT = 'font-family="Andika, sans-serif"', INK = '#222', RED = '#d12f2f';
  function r1(x) { return Math.round(x * 10) / 10; }
  var ms = {
    K: K, ri: K.ri, pick: K.pick, shuffle: K.shuffle, fmt: K.fmt, r1: r1, INK: INK, RED: RED, MINUS: '−',
    BLUE: '#9ecae8', CREAM: '#fdf0c8', SKY: '#dceaf8', ORANGE: '#f4b066',
    txt: function (x, y, s, fs, extra) {
      return '<text x="' + r1(x) + '" y="' + r1(y) + '" ' + FONT + ' font-size="' + r1(fs || 18) + '" text-anchor="middle"' + (extra || '') + '>' + s + '</text>';
    },
    left: function (x, y, s, fs, extra) { return ms.txt(x, y, s, fs, extra).replace('text-anchor="middle"', 'text-anchor="start"'); },
    // a number of a scale: the child reads from it, so it is no answer shown by mistake (regen.js leaks)
    num: function (x, y, s, fs, extra) { return ms.txt(x, y, s, fs, ' data-scale="1"' + (extra || '')); },
    line: function (a, b, c, d, extra) { return '<line x1="' + r1(a) + '" y1="' + r1(b) + '" x2="' + r1(c) + '" y2="' + r1(d) + '" ' + (extra || 'stroke="' + INK + '" stroke-width="2"') + '/>'; },
    rect: function (x, y, w, h, fill, extra) { return '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + r1(w) + '" height="' + r1(h) + '" fill="' + fill + '" ' + (extra || 'stroke="' + INK + '" stroke-width="2"') + '/>'; },
    poly: function (pts, fill, extra) { return '<polygon points="' + pts.map(function (p) { return r1(p[0]) + ',' + r1(p[1]); }).join(' ') + '" fill="' + fill + '" ' + (extra || 'stroke="' + INK + '" stroke-width="2.4" stroke-linejoin="round"') + '/>'; },
    part: function (name, body, extra) { return '<g data-part="' + name + '"' + (extra || '') + '>' + body + '</g>'; },
    svg: function (w, h, body, label) { return K.svgWrap(Math.round(w), Math.round(h), body, label || ''); },
    say: function (q, v) { return String(q).replace(/\{(\w+)\}/g, function (m, k) { if (v[k] == null) throw new Error('ms: no value for ' + m); return typeof v[k] === 'number' ? K.fmt(v[k]) : v[k]; }); },
    // choices: the right one first, then [text, mistake] pairs; 2 to n of them, in the problem's own order
    choices: function (r, right, wrong, n, style) {
      var seen = {}, it = [[String(right), '']]; seen[right] = 1;
      wrong.forEach(function (w) { if (w && w[0] != null && !seen[w[0]] && it.length < (n || 4)) { seen[w[0]] = 1; it.push([String(w[0]), w[1]]); } });
      if (it.length < 2) throw new Error('ms: no wrong choice');
      var o = K.shuffle(r, it.map(function (x, i) { return i; }));
      var c = { items: o.map(function (i) { return it[i][0]; }), right: o.indexOf(0), why: o.map(function (i) { return it[i][1]; }) };
      if (style) c.style = style;
      return c;
    },
    fam: function (type, def) {
      var tiers = function (P) { return (typeof def.tiers === 'function' ? def.tiers(P) : def.tiers).map(function (t, i) { return Object.assign({ simple: 1, k: i }, t); }); };
      Regen.register(type, {
        label: def.label, grades: def.grades, defaults: {}, ownOrder: 'all', formLadder: 1,
        tiers: tiers,
        defaultTier: function (P, list) {
          var i = 0;
          if (P.mx == null) return Math.min(1, list.length - 2);
          while (i < list.length - 1 && list[i].hi < P.mx) i++;
          return Math.max(1, Math.min(list.length - 2, i));
        },
        pick: function (r, t) { return { s: Math.floor(r() * 1e9), t: t.k }; },
        build: function (v, P) {
          var r = K.mulberry(v.s), t = tiers(P)[v.t], c;
          for (var i = 0; i < 4000; i++) { c = def.make(r, t, P, ms); if (c) break; }
          if (!c) throw new Error(type + ': no problem at this size ' + JSON.stringify(P));
          c.meta = Object.assign({}, c.meta); c.ans = c.ans || []; c.prompt = c.prompt.replace(/([ap]\.m\.)\.(?!\.)/g, '$1');
          return c;
        }
      });
    },
    st: function (text, change, say) { return { text: text, change: String(change), say: say }; }
  };
  if (root) root.RegenMs = ms;
  if (typeof module !== 'undefined' && module.exports) module.exports = ms;
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
