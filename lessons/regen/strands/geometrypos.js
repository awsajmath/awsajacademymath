/* Elementary Math: Regenerate engine, Geometry strand, part 4 of 4: position, moves, coordinates and patterns.
 * Needs geometry.js, geometry2d.js and geometry3d.js.
 *   geo_side      left or right, above or below, between: circle the word, True or False, or circle the shape
 *   geo_move      a car or a shape moves along a track: how many squares, which way, draw where it stops
 *   geo_gridmove  a counter moves on a grid
 *   geo_ord       1st, 2nd, 3rd: circle the one in that place, or say the place
 *   geo_coord     coordinates: read, find, plot, the 4th corner of a rectangle
 *   geo_pat       repeating patterns: what comes next, what is missing, the 8th one, the part that repeats, the mistake
 * Solvers: geometrypos_test.js.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? (require('./geometry3d.js'), require('../regen.js')) : null);
  if (!Regen || !Regen.geoKit || !Regen.geoKit.solid) throw new Error('geometrypos.js: load the other geometry files first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, G = Regen.geoKit, reg = G.reg, f1 = G.f1, line = G.line, txt = G.txt, dot = G.dot, RED = G.RED, BLUE = G.BLUE, INK = G.INK, an = G.an, cap = G.cap;

  // ================================================================ the things (each fits a w x w box)
  var COLOR = { circle: '#4f97dd', square: '#5cb85c', triangle: '#f2c418', star: '#f28c28', heart: '#e8609a', hexagon: '#9473d0', rectangle: '#2bb3a6' };
  function thing(k, w, c) {
    c = c || COLOR[k] || '#4f97dd'; var b;
    if (/^s-/.test(k)) b = G.solid(k.slice(2), w, w, c);
    else if (k === 'heart') { var s = w / 100; b = '<path d="M' + f1(50 * s) + ',' + f1(88 * s) + ' C' + f1(-14 * s) + ',' + f1(46 * s) + ' ' + f1(18 * s) + ',' + f1(-4 * s) + ' ' + f1(50 * s) + ',' + f1(28 * s) + ' C' + f1(82 * s) + ',' + f1(-4 * s) + ' ' + f1(114 * s) + ',' + f1(46 * s) + ' ' + f1(50 * s) + ',' + f1(88 * s) + ' Z" fill="' + c + '" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>'; }
    else b = G.drawShape({ k: k, v: 0, t: 0, c: c }, w, w);
    return b;
  }
  function put(k, x, y, w, c, at) { return '<g data-thing="' + k + '" transform="translate(' + f1(x) + ',' + f1(y) + ')"' + (at || '') + '>' + thing(k, w, c) + '</g>'; }
  function nameT(k) { return /^s-/.test(k) ? G.solidName(k.slice(2)) : k; }
  function box(x, y, w, h, at) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="#fff" stroke="#5b6b7a" stroke-width="2.5"' + (at || '') + '/>'; }
  var SHAPES = ['circle', 'square', 'triangle', 'star', 'heart', 'hexagon'];
  function pl(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
  var ORD = ['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th', '13th', '14th', '15th', '16th'];

  // ================================================================ geo_side
  // params: ax lr | ab; form word | tf | pick | between
  reg('geo_side', {
    label: 'Where is it?', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function (P) { return P.form === 'pick' || P.form === 'between' ? [{ n: 3 }, { n: 4 }, { n: 5 }] : [{ n: 2 }, { n: 3 }, { n: 5 }]; },
    pick: function (r, t, P) {
      var n = t.n, s = shuffle(r, SHAPES).slice(0, n), i = ri(r, 0, n - 1), j;
      if (P.form === 'between') { i = ri(r, 1, n - 2); return { s: s, i: i, n: n }; }
      if (P.form === 'pick') { var d = pick(r, [-1, 1]); i = d < 0 ? ri(r, 1, n - 1) : ri(r, 0, n - 2); return { s: s, i: i, d: d, n: n }; }
      do { j = ri(r, 0, n - 1); } while (j === i || (n === 5 && Math.abs(i - j) < 2)); return { s: s, i: i, j: j, n: n, yes: ri(r, 0, 1) };
    },
    build: function (v, P) {
      var ab = P.ax === 'ab', w = 64, g = 8, n = v.n, b = '', form = P.form || 'word', letters = P.letters == null ? P.grade !== 'PK' : P.letters, pos = [];
      v.s.forEach(function (k, i) { var x = ab ? 70 : g + i * (w + 4), y = ab ? g + i * (w + 4) : (form === 'pick' || form === 'between') && letters ? 34 : 8; pos.push([x, y]); b += box(x, y, w, w) + put(k, x + 5, y + 5, w - 10); if ((form === 'pick' || form === 'between') && letters) b += txt(ab ? x - 22 : x + w / 2, ab ? y + 42 : 24, 'ABCDE'[i], { tool: 1, s: 23 }); });
      var W = ab ? 200 : 2 * g + n * (w + 4) - 4, H = ab ? 2 * g + n * (w + 4) - 4 : pos[0][1] + w + 34;
      if (!ab) b += txt(4, H - 6, '← left', { anchor: 'start', s: 19, c: '#5b6b7a', n: 1 }) + txt(W - 4, H - 6, 'right →', { anchor: 'end', s: 19, c: '#5b6b7a', n: 1 });
      var pic = svgWrap(W, H, b, 'shapes in a line'), wd = ab ? ['above', 'below'] : ['left', 'right'], phr = function (q) { return ab ? wd[q] : 'to the ' + wd[q] + ' of'; }, back = 'Started from the wrong shape.';
      if (form === 'between' || form === 'pick') {
        var names = letters ? 'ABCDE'.slice(0, n).split('') : v.s.map(function (k) { return 'the ' + k; }), right, prompt, st;
        if (form === 'between') { right = v.i; prompt = 'Circle the shape between the ' + v.s[v.i - 1] + ' and the ' + v.s[v.i + 1] + '.'; st = [{ text: 'Find the ' + v.s[v.i - 1] + ' and the ' + v.s[v.i + 1] + '.', change: v.s[v.i - 1] + ', ' + v.s[v.i + 1], say: 'Put a finger on each one.' }, { text: 'Between means in the middle of them.', change: names[right] + ': the ' + v.s[right], say: 'The ' + v.s[right] + ' is between them.' }]; }
        else { right = v.i + v.d; var q = v.d < 0 ? 0 : 1; prompt = 'Circle the shape just ' + phr(q) + ' the ' + v.s[v.i] + '.'; st = [{ text: 'Find the ' + v.s[v.i] + '. Start there.', change: 'the ' + v.s[v.i], say: 'Put a finger on the ' + v.s[v.i] + '.' }, { text: 'Move 1 square ' + (ab ? (q ? 'down' : 'up') : 'to the ' + wd[q]) + '.', change: names[right] + ': the ' + v.s[right], say: 'The ' + v.s[right] + ' is just ' + phr(q) + ' the ' + v.s[v.i] + '.' }]; }
        var ch = G.pictureChoices(n, [right], names, v.s.map(function (_, i) { return i === v.i ? 'that is the start' : 'it is in another place'; }));
        if (n > 4) { var keep = [right]; for (var z = 0; z < n && keep.length < 4; z++) if (z !== right) keep.push(z); keep.sort(); ch = { style: 'picture', items: keep.map(function (i) { return names[i]; }), right: keep.indexOf(right), why: keep.map(function (i) { return i === right ? '' : i === v.i ? 'that is the start' : 'it is in another place'; }) }; }
        return { prompt: prompt, picture: pic, ans: ['1'], choices: ch, steps: st, mistake: back, meta: { max: 0, keyPicture: G.addTo(pic, G.loop(pos[right][0] - 4, pos[right][1] - 4, w + 8, w + 8)) } };
      }
      var side = v.i < v.j ? 0 : 1, A = v.s[v.i], B = v.s[v.j], steps = [{ text: 'Find the ' + B + '. Start there.', change: 'the ' + B, say: 'Put a finger on the ' + B + '.' }];
      if (form === 'tf') { var c = v.yes ? side : 1 - side; steps.push({ text: 'Which way is the ' + A + '?', change: 'the ' + A + ' is ' + phr(side) + ' the ' + B + ': ' + (v.yes ? 'True' : 'False'), say: 'The ' + A + ' is ' + phr(side) + ' the ' + B + '.' }); return { prompt: 'Tiny says: “The ' + A + ' is ' + phr(c) + ' the ' + B + '.” Circle True or False.', picture: pic, ans: ['1'], choices: G.trueFalse(v.yes, 'the ' + A + ' is ' + phr(side) + ' the ' + B), steps: steps, mistake: back, meta: { max: 0 } }; }
      steps.push({ text: 'Move your finger to the ' + A + '.', change: (ab ? '' : 'to the ') + wd[side], say: 'The ' + A + ' is ' + phr(side) + ' the ' + B + '.' });
      return { prompt: 'The ' + A + ' is ' + (ab ? '___ the ' : 'to the ___ of the ') + B + '. Circle the word.', picture: pic, ans: ['1'], choices: { style: 'circle', items: wd, right: side, why: wd.map(function (x, i) { return i === side ? '' : 'started from the ' + A + ', not from the ' + B; }) }, steps: steps, mistake: back, meta: { max: 0 } };
    }
  });

  // ================================================================ geo_move: a track of squares
  function car(x, y, w, face, c) {   // a car seen from the side; face 1 right, -1 left
    var s = w / 100, X = function (a) { return f1(x + (face > 0 ? a : 100 - a) * s); }, Y = function (a) { return f1(y + a * s); };
    return '<g data-car="' + (face > 0 ? 'right' : 'left') + '"><path d="M' + X(4) + ',' + Y(70) + ' L' + X(4) + ',' + Y(50) + ' L' + X(20) + ',' + Y(46) + ' L' + X(32) + ',' + Y(26) + ' L' + X(62) + ',' + Y(26) + ' L' + X(76) + ',' + Y(46) + ' L' + X(96) + ',' + Y(52) + ' L' + X(96) + ',' + Y(70) + ' Z" fill="' + c + '" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/><path d="M' + X(50) + ',' + Y(32) + ' L' + X(60) + ',' + Y(32) + ' L' + X(69) + ',' + Y(46) + ' L' + X(50) + ',' + Y(46) + ' Z" fill="#fff"/><circle cx="' + X(26) + '" cy="' + Y(72) + '" r="' + f1(10 * s) + '" fill="#222"/><circle cx="' + X(74) + '" cy="' + Y(72) + '" r="' + f1(10 * s) + '" fill="#222"/><circle data-light="1" cx="' + X(91) + '" cy="' + Y(57) + '" r="' + f1(5 * s) + '" fill="#f2c418"/></g>';
  }
  // params: who car | shape; form count (the direction is given) | dir (circle the direction) | both | dot (draw it: teacher)
  reg('geo_move', {
    label: 'Move along the track', grades: ['K', 'G1'],
    tiers: function () { return [{ lo: 1, hi: 2 }, { lo: 3, hi: 4 }, { lo: 5, hi: 6 }]; },
    pick: function (r, t, P) { var n = ri(r, t.lo, t.hi), d = pick(r, [1, -1]), N = 8, a = d > 0 ? ri(r, 1, N - n) : ri(r, 1 + n, N); return { n: n, d: d, a: a, f: pick(r, [1, 1, -1]), k: pick(r, ['star', 'heart', 'circle', 'triangle', 'square']), c: pick(r, ['#dd4b45', '#4f97dd', '#5cb85c', '#f28c28']) }; },
    build: function (v, P) {
      var isCar = (P.who || 'car') === 'car', w = 54, N = 8, i, b = '', form = P.form || 'count', at = function (q) { return 6 + (q - 1) * w; }, end = v.a + v.d * v.n;
      for (i = 1; i <= N; i++) b += box(at(i), 6, w, w, ' data-sq="' + i + '"');
      b += isCar ? car(at(v.a) + 2, 6, w - 4, v.f, v.c) : put(v.k, at(v.a) + 5, 11, w - 10);
      if (!isCar) b += txt(8, w + 34, '← left', { anchor: 'start', s: 20, c: '#5b6b7a', n: 1 }) + txt(at(N) + w - 2, w + 34, 'right →', { anchor: 'end', s: 20, c: '#5b6b7a', n: 1 });
      var D = dot([at(end) + w / 2, 6 + w / 2], 9, RED, ' data-stop="1"'), H = isCar ? w + 14 : w + 42, wrap = function (x) { return svgWrap(N * w + 12, H, x, 'a track of squares'); };
      var fb = v.d === v.f ? 'forward' : 'backward', lr = v.d > 0 ? 'right' : 'left', dw = isCar ? fb : 'to the ' + lr, who = isCar ? 'The car' : 'The ' + v.k, pic = wrap(b + D), sq = pl(v.n, 'square'), mk = v.n + 1 + ': counted the square it starts on.';
      var st = [{ text: 'Do not count the square it starts on.', change: 'start', say: 'The first jump goes to the next square.' }, { text: 'Count each jump to the dot.', change: Array.apply(null, Array(v.n)).map(function (_, j) { return j + 1; }).join(', ') + ': ' + sq, say: 'It moves ' + sq + ' ' + dw + '.' }];
      if (form === 'dot') {
        st[1].text = 'Count the jumps. Draw a dot.'; var ord = 'square ' + end;
        st[1].change = sq + ' ' + dw + ': a dot in ' + ord;
        return { prompt: who + ' moves ' + sq + ' ' + dw + '. Draw a dot where it stops.', picture: wrap(b), ans: [], steps: st, mistake: 'Counted the square it starts on.', meta: { check: 'teacher', answerText: 'a dot in ' + ord, checkNote: 'Teacher check: the dot is in ' + ord + ', counted from the left.', keyPicture: pic, max: 8 } };
      }
      var items = isCar ? ['forward', 'backward'] : ['left', 'right'], right = isCar ? (fb === 'forward' ? 0 : 1) : v.d > 0 ? 1 : 0, dirStep = { text: isCar ? 'Look at the front of the car.' : 'Which way does it go?', change: isCar ? 'the front points ' + (v.f > 0 ? 'right' : 'left') : lr, say: isCar ? 'Forward is the way the front points.' : 'Follow the squares to the dot.' }, why = isCar ? ['the front of the car points the other way', 'the front of the car points to the dot'] : ['the dot is on the other side', 'the dot is on the other side'];
      if (form === 'dir') return { prompt: who + ' moves to the dot. Circle the word.', picture: pic, ans: ['1'], choices: { style: 'circle', items: items, right: right, why: why }, steps: [dirStep, { text: 'Is the dot on that side?', change: items[right], say: 'It moves ' + dw + '.' }], mistake: 'Forward is not always to the right.', meta: { max: 0 } };
      if (form === 'both') return { prompt: who + ' moves to the dot. Circle the word. Write the squares.', picture: pic, frame: '[] squares', ans: [String(v.n)], choices: { style: 'circle', boxes: true, items: items, right: right, why: why }, steps: [dirStep].concat(st), mistake: mk, meta: { format: 'number', max: v.n, picSig: 1 } };
      return { prompt: who + ' moves ' + dw + ' to the dot. How many squares?', picture: pic, frame: '[] squares', ans: [String(v.n)], steps: st, mistake: mk, meta: { format: 'number', max: v.n, picSig: 1 } };
    }
  });

  // ================================================================ geo_gridmove
  // params: form one (squares and the direction) | two (2 moves) | dot (draw where it stops)
  var DV = { right: [1, 0], left: [-1, 0], up: [0, -1], down: [0, 1] };
  reg('geo_gridmove', {
    label: 'Move on the grid', grades: ['K', 'G1', 'G2'],
    tiers: function (P) { return P.form === 'two' ? [{ a: 1, b: 1, s: 3 }, { a: 2, b: 1, s: 5 }, { a: 3, b: 2, s: 9 }] : P.form === 'dot' ? [{ a: 1, b: 0, s: 2 }, { a: 1, b: 1, s: 4 }, { a: 2, b: 2, s: 9 }] : [{ a: 1, b: 0, s: 2 }, { a: 3, b: 0, s: 3 }, { a: 4, b: 0, s: 5 }]; },
    pick: function (r, t, P) {
      return G.tryPick('geo_gridmove', function () {
        var h = pick(r, ['left', 'right']), u = pick(r, ['up', 'down']), one = !t.b, d1 = one ? pick(r, ['left', 'right', 'up', 'down']) : h, a = ri(r, t.a, Math.min(t.s, 5)), b = one ? 0 : ri(r, t.b, 3), x = ri(r, 0, 6), y = ri(r, 0, 4), ex = x + DV[d1][0] * a + (one ? 0 : 0), ey = y + DV[d1][1] * a + (one ? 0 : DV[u][1] * b);
        if (a + b > t.s || (t.s === 9 && a + b < 6 && P.form === 'two') || (t.s === 9 && P.form === 'dot' && a + b < 5) || (t.s === 5 && t.b && a + b < 4) || (t.s === 4 && a + b < 3)) return null;
        return ex >= 0 && ex < 7 && ey >= 0 && ey < 5 && { x: x, y: y, ex: ex, ey: ey, d1: d1, d2: one ? '' : u, a: a, b: b };
      });
    },
    build: function (v, P) {
      var z = 46, b = '', i, j, form = P.form || 'one', C = function (q) { return 6 + q * z; };
      for (j = 0; j < 5; j++) for (i = 0; i < 7; i++) b += box(C(i), C(j), z, z);
      var me = '<circle data-me="1" cx="' + (C(v.x) + z / 2) + '" cy="' + (C(v.y) + z / 2) + '" r="15" fill="#dd4b45" stroke="' + INK + '" stroke-width="3"/>', star = '<g data-star="1" transform="translate(' + (C(v.ex) + 4) + ',' + (C(v.ey) + 4) + ')">' + thing('star', z - 8) + '</g>', wrap = function (x) { return svgWrap(7 * z + 12, 5 * z + 12, b + x, 'a grid of squares'); }, sq = function (n) { return pl(n, 'square'); }, to = function (d) { return /left|right/.test(d) ? 'to the ' + d : d; };
      var st = [{ text: 'Start on the next square. Count the jumps.', change: sq(v.a) + ' ' + v.d1, say: 'Do not count the square it starts on.' }].concat(v.b ? [{ text: 'Now count the jumps ' + v.d2 + '.', change: sq(v.b) + ' ' + v.d2, say: 'Turn and count again.' }] : []);
      if (form === 'dot') {
        var key = 'a dot ' + sq(v.a) + ' ' + v.d1 + (v.b ? ' and ' + sq(v.b) + ' ' + v.d2 : ''); st.push({ text: 'Draw a dot where it stops.', change: key, say: 'The dot goes in the last square.' });
        return { prompt: 'Move the counter ' + sq(v.a) + ' ' + to(v.d1) + (v.b ? '. Then move it ' + sq(v.b) + ' ' + to(v.d2) : '') + '. Draw a dot where it stops.', picture: wrap(me), ans: [], steps: st, mistake: 'Counted the square it starts on.', meta: { check: 'teacher', answerText: key, checkNote: 'Teacher check: ' + key + ' from the counter.', max: 5, keyPicture: wrap(me + dot([C(v.ex) + z / 2, C(v.ey) + z / 2], 10, RED, ' data-stop="1"')) } };
      }
      if (form === 'two') return { prompt: 'The counter moves to the star. Complete the moves.', picture: wrap(me + star), frame: '[] squares ' + v.d1 + '\n[] squares ' + v.d2, ans: [String(v.a), String(v.b)], steps: st, mistake: (v.a + 1) + ': counted the square it starts on.', meta: { format: 'number', max: 5, picSig: 1 } };
      var hv = /left|right/.test(v.d1), items = hv ? ['left', 'right'] : ['up', 'down'], ix = items.indexOf(v.d1);
      st.push({ text: 'Which way does it go?', change: sq(v.a) + ' ' + v.d1, say: 'It moves ' + v.d1 + '.' });
      return { prompt: 'The counter moves to the star. Write the squares. Circle the direction.', picture: wrap(me + star), frame: '[] squares', ans: [String(v.a)], choices: { style: 'circle', boxes: true, items: items, right: ix, why: ['the star is on the other side', 'the star is on the other side'] }, steps: st, mistake: (v.a + 1) + ': counted the square it starts on.', meta: { format: 'number', max: 5, picSig: 1 } };
    }
  });

  // ================================================================ geo_ord
  var CN = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'pink', 'teal'], CH = { red: '#dd4b45', blue: '#4f97dd', green: '#5cb85c', yellow: '#f2c418', orange: '#f28c28', purple: '#9473d0', pink: '#e8609a', teal: '#2bb3a6' };
  // params: form pick (circle the 3rd one) | what (what position is the red cube); it cube | ball | shape
  reg('geo_ord', {
    label: '1st, 2nd, 3rd', grades: ['K', 'G1'],
    tiers: function () { return [{ n: 3, lo: 1, hi: 2 }, { n: 5, lo: 3, hi: 4 }, { n: 8, lo: 5, hi: 7 }]; },
    pick: function (r, t) { return { n: t.n, p: ri(r, t.lo, t.hi), c: shuffle(r, CN).slice(0, t.n), front: ri(r, 0, 1), sh: shuffle(r, [0, 1, 2]) }; },
    build: function (v, P) {
      var w = 58, top = 34, b = '', i, L = v.front === 0, X = function (q) { return 8 + (L ? q - 1 : v.n - q) * (w + 6); }, it = P.it || 'cube', what = P.form === 'what';   // q: the place, 1 is the front
      for (i = 1; i <= v.n; i++) b += '<g data-place="1" data-c="' + v.c[i - 1] + '" transform="translate(' + X(i) + ',' + top + ')">' + (it === 'ball' ? thing('circle', w, CH[v.c[i - 1]]) : G.solid('cube', w, w, CH[v.c[i - 1]])) + '</g>';
      b += txt(X(1) + w / 2, 22, 'front', { s: 21, c: BLUE }); var W = 10 + v.n * (w + 6), pic = svgWrap(W, top + w + 8, b, 'a line of things');
      var cnt = ORD.slice(1, v.p + 1).join(', '), st = [{ text: 'Find the front. That one is 1st.', change: '1st: ' + v.c[0], say: 'Start at the front of the line.' }], key = G.addTo(pic, G.loop(X(v.p) - 3, top - 2, w + 6, w + 6));
      if (what) { var ps = [v.p, v.p + 1, v.p - 1 || v.p + 2].sort(function (a, c) { return a - c; }), ix = ps.indexOf(v.p); st.push({ text: 'Count along to the ' + v.c[v.p - 1] + ' ' + it + '.', change: cnt, say: 'The ' + v.c[v.p - 1] + ' ' + it + ' is ' + ORD[v.p] + '.' }); return { prompt: 'What position is the ' + v.c[v.p - 1] + ' ' + it + '?', picture: pic, ans: ['1'], choices: { items: ps.map(function (q) { return ORD[q]; }), right: ix, why: ps.map(function (q) { return q === v.p ? '' : 'miscounted by 1'; }) }, steps: st, mistake: 'Did not start at the front.', meta: { max: v.p } }; }
      var cand = [v.p], q0 = [v.n + 1 - v.p, v.p + 1, v.p - 1, 1, v.n]; q0.forEach(function (q) { if (cand.length < 4 && q >= 1 && q <= v.n && cand.indexOf(q) < 0) cand.push(q); }); var nm = function (q) { return 'the ' + v.c[q - 1] + ' ' + it; };
      st.push({ text: 'Count along the line. Stop at ' + ORD[v.p] + '.', change: cnt + ': ' + nm(v.p), say: 'The ' + ORD[v.p] + ' one is ' + v.c[v.p - 1] + '. Circle only that one.' });
      return { prompt: 'Start at the front. Circle the ' + ORD[v.p] + ' ' + it + '.', picture: pic, ans: ['1'], choices: { style: 'picture', items: cand.map(nm), right: 0, why: cand.map(function (q, i) { return i ? (q === v.n + 1 - v.p ? 'started at the back' : 'that is the ' + ORD[q] + ' one') : ''; }) }, steps: st, mistake: 'Did not start at the front.', meta: { max: v.p, keyPicture: key } };
    }
  });

  // ================================================================ geo_coord
  // params: form read | letter | plot | corner; axis 1 (points on an axis); k (how many points); two forms of n
  function cgrid(n, pts, o) {
    var z = n > 8 ? 28 : n > 6 ? 33 : 40, m = 40, W = n * z + m + 34, H = n * z + m + 30, X = function (x) { return m + x * z; }, Y = function (y) { return 30 + (n - y) * z; }, b = '', i; o = o || {};
    for (i = 0; i <= n; i++) b += line([X(i), Y(0)], [X(i), Y(n)], { c: '#c3cdd6', w: 1.5, cap: 'butt' }) + line([X(0), Y(i)], [X(n), Y(i)], { c: '#c3cdd6', w: 1.5, cap: 'butt' });
    b += G.arrow([X(0), Y(0)], [X(n) + 20, Y(0)], { w: 3, h: 11 }) + G.arrow([X(0), Y(0)], [X(0), Y(n) - 20], { w: 3, h: 11 }) + txt(X(n) + 27, Y(0) + 6, 'x', { s: 20, c: BLUE }) + txt(X(0) - 16, Y(n) - 12, 'y', { s: 20, c: RED });
    for (i = 0; i <= n; i++) { if (i) b += txt(X(i), Y(0) + 24, i, { tool: 1, s: 17, c: BLUE }) + txt(X(0) - 14, Y(i) + 6, i, { tool: 1, s: 17, c: RED }); else b += txt(X(0) - 12, Y(0) + 22, 0, { tool: 1, s: 17 }); }
    var P = function (p, c, at) { var up = p.y > n - 1; return dot([X(p.x), Y(p.y)], 7, c || BLUE, at) + txt(X(p.x) + 15, Y(p.y) + (up ? 21 : -9), p.l, { s: 23, c: c || INK, at: ' data-lab="' + p.l + '"' }); };
    pts.forEach(function (p) { b += P(p, null, ' data-pt="' + p.l + '" data-u="' + z + '" data-n="' + n + '"'); });
    var svg = svgWrap(W, H, b, 'coordinate grid'); return { svg: svg, add: function (q, c) { return G.addTo(svg, q.map(function (p) { return P(p, RED, ' data-ans="' + p.l + '" data-u="' + z + '" data-n="' + n + '"'); }).join('') + (c || '')); }, X: X, Y: Y };
  }
  function xy(p) { return '(' + p.x + ', ' + p.y + ')'; }
  reg('geo_coord', {
    label: 'Coordinates', grades: ['G4', 'G5'],
    tiers: function (P) { return P.form === 'corner' ? [{ n: 6, k: 3 }, { n: 8, k: 3 }, { n: 10, k: 3 }] : P.form === 'letter' ? [{ n: 6, k: 3 }, { n: 8, k: 4 }, { n: 10, k: 4 }] : [{ n: 6, k: 1 }, { n: 10, k: 1 }, { n: 10, k: 2 }, { n: 10, k: 3 }]; },
    pick: function (r, t, P) {
      var n = t.n, F = P.form || 'read', L = shuffle(r, ['A', 'B', 'C', 'D']).slice(0, 4).sort();
      return G.tryPick('geo_coord', function () {
        var pts = [], i, p;
        if (F === 'corner') { var a = ri(r, 1, n - 2), b = ri(r, 1, n - 2), c = ri(r, a + 2, n), d = ri(r, b + 1, n), all = [{ x: a, y: b }, { x: c, y: b }, { x: c, y: d }, { x: a, y: d }], miss = ri(r, 0, 3); if (n === 8 ? Math.max(c, d) < 7 : n === 10 ? Math.max(c, d) < 9 : false) return null; if (c - a < 2 || a === b || c === d || a === d || b === c) return null; return { n: n, F: F, all: all, miss: miss }; }
        if (F === 'letter') { p = { x: ri(r, 1, n), y: ri(r, 1, n) }; if (p.x === p.y || (n > 6 && Math.max(p.x, p.y) < n - 1)) return null; pts = [p, { x: p.y, y: p.x }, { x: p.x, y: (p.y + 2) % (n + 1) }, { x: (p.x + 3) % (n + 1), y: p.y }].slice(0, t.k); }
        else for (i = 0; i < t.k; i++) { p = { x: ri(r, 0, n), y: ri(r, 0, n) }; if (P.axis) { if (ri(r, 0, 1)) p.x = 0; else p.y = 0; } else { p.x = Math.max(1, p.x); p.y = Math.max(1, p.y); } pts.push(p); }
        for (i = 0; i < pts.length; i++) { if (!pts[i].x && !pts[i].y) return null; if (F !== 'letter' && pts[i].x === pts[i].y) return null; for (var j = 0; j < i; j++) if (Math.abs(pts[i].x - pts[j].x) + Math.abs(pts[i].y - pts[j].y) < 2 || (F === 'letter' && pts[i].x === pts[j].x && pts[i].y === pts[j].y)) return null; }
        if (F !== 'letter' && n === 10 && t.k === 1 && Math.max(pts[0].x, pts[0].y) < 7) return null;
        var o = F === 'letter' ? shuffle(r, pts.map(function (_, i) { return i; })) : pts.map(function (_, i) { return i; }), q = o.map(function (i, j) { return { x: pts[i].x, y: pts[i].y, l: (F === 'letter' ? 'ABCD'[j] : L[j]) }; });
        return { n: n, F: F, pts: q, t: F === 'letter' ? o.indexOf(0) : 0 };
      });
    },
    build: function (v, P) {
      var st = [{ text: 'Start at 0. Go across first.', change: '', say: 'The x-coordinate is how far across.' }, { text: 'Then go up.', change: '', say: 'The y-coordinate is how far up.' }], g, mk, M = { format: 'number', max: v.n };
      if (v.F === 'corner') {
        var k = v.all.map(function (p, i) { return Object.assign({ l: '' }, p); }).filter(function (_, i) { return i !== v.miss; }), A = v.all[v.miss]; k.forEach(function (p, i) { p.l = 'ABC'[i]; }); g = cgrid(v.n, k); A = { x: A.x, y: A.y, l: 'D' };
        var z = v.all, X = g.X, Y = g.Y; M.keyPicture = g.add([A], '<polygon points="' + G.pts(z.map(function (p) { return [X(p.x), Y(p.y)]; })) + '" fill="none" stroke="' + RED + '" stroke-width="3" stroke-dasharray="7 6"/>');
        return { prompt: '3 corners of a rectangle are plotted. Find the 4th corner.', picture: g.svg, frame: '( [] , [] )', ans: [String(A.x), String(A.y)], leak: 'joined', join: ', ', meta: M, mistake: '(' + A.y + ', ' + A.x + '): wrote the up number first.', steps: [{ text: 'Opposite sides are the same length.', change: 'finish the rectangle', say: 'Draw the 2 missing sides.' }, { text: 'Read across, then up.', change: 'across ' + A.x + ', up ' + A.y, say: 'The 4th corner is at ' + A.x + ', ' + A.y + '.' }] };
      }
      if (v.F === 'letter') {
        var T = v.pts[v.t]; g = cgrid(v.n, v.pts); st[0].change = 'across ' + T.x; st[1].change = 'up ' + T.y + ': ' + T.l;
        return { prompt: 'Find the point at ' + xy(T) + '. Circle its letter.', picture: g.svg, ans: ['1'], choices: { style: 'circle', items: v.pts.map(function (p) { return p.l; }), right: v.t, why: v.pts.map(function (p, i) { return i === v.t ? '' : p.x === T.y && p.y === T.x ? 'went up first, then across' : 'this point is at ' + xy(p); }) }, steps: st, mistake: 'Went up first, then across.', meta: M };
      }
      var names = v.pts.map(function (p) { return p.l; }), ls = v.pts.map(function (p) { return p.l + ' ' + xy(p); }), f = v.pts[0], many = v.pts.length > 1;
      if (v.F === 'plot') {
        g = cgrid(v.n, []); M.check = 'teacher'; M.answerText = ls.join(', '); M.checkNote = 'Teacher check: ' + ls.join(', ') + '.'; M.keyPicture = g.add(v.pts);
        return { prompt: 'Plot and label ' + G.setName(v.pts.map(function (_, i) { return i; }), ls) + '.', picture: g.svg, ans: [], meta: M, mistake: 'Went up first, then across.', steps: [{ text: 'Start at 0. Go across first.', change: f.l + ': across ' + f.x, say: 'The first number is how far across.' }, { text: 'Then go up. Draw a dot.', change: f.l + ': up ' + f.y, say: 'The second number is how far up.' }, { text: many ? 'Label it. Do the same for each point.' : 'Label the dot.', change: ls.join(', '), say: 'Write the letter next to the dot.' }] };
      }
      g = cgrid(v.n, v.pts); st[0].change = v.pts.map(function (p) { return p.l + ': across ' + p.x; }).join('; '); st[1].change = v.pts.map(function (p) { return p.l + ': up ' + p.y; }).join('; ');
      st.push({ text: 'Write across first, then up.', change: ls.join(', '), say: 'Across comes first, then up.' });
      return { prompt: 'Write the coordinates of ' + G.setName(v.pts.map(function (_, i) { return i; }), names) + '.', picture: g.svg, frame: v.pts.map(function (p) { return p.l + ' ( [] , [] )'; }).join('\n'), ans: [].concat.apply([], v.pts.map(function (p) { return [String(p.x), String(p.y)]; })), join: ', ', leak: 'joined', steps: st, mistake: '(' + f.y + ', ' + f.x + '): wrote the up number first.', meta: M };
    }
  });

  // ================================================================ geo_pat
  var SETP = { shape: ['circle', 'square', 'triangle', 'star', 'heart', 'hexagon'], solid: ['s-cube', 's-sphere', 's-cylinder', 's-cone'], color: ['red', 'blue', 'green', 'yellow', 'orange', 'purple'] };
  var UNIT = [['AB'], ['ABC', 'ABB', 'AAB'], ['AABB', 'ABCC', 'ABBC', 'AABC']];
  function pthing(k, set, x, y, w) { return set === 'color' ? '<g data-thing="' + k + '" transform="translate(' + f1(x) + ',' + f1(y) + ')">' + G.drawShape({ k: 'circle', c: CH[k] }, w, w) + '</g>' : put(k, x, y, w); }
  function qbox(x, y, w) { return '<rect data-gap="1" x="' + f1(x + 3) + '" y="' + f1(y + 3) + '" width="' + (w - 6) + '" height="' + (w - 6) + '" rx="9" fill="#fff" stroke="' + INK + '" stroke-width="3" stroke-dasharray="9 7"/>' + txt(x + w / 2, y + w * 0.7, '?', { s: w * 0.6, c: '#8a96a3' }); }
  // params: ask next | miss | nth | rep | err; look shape | solid | color; ans word | pic (cards under the pattern)
  reg('geo_pat', {
    label: 'Repeating patterns', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: function (P) { return [{ u: 0 }, { u: 1 }, { u: 2 }]; },
    pick: function (r, t, P) {
      var set = SETP[P.look || 'shape'], u = pick(r, UNIT[t.u]), th = shuffle(r, set).slice(0, 3), U = u.split('').map(function (c) { return th['ABC'.indexOf(c)]; }), ask = P.ask || 'next', L = U.length, n = ask === 'err' ? 3 * L + (L === 2 ? ri(r, 0, 1) : 0) : ask === 'rep' ? 2 * L + (L < 4 ? L : 0) : 2 * L + ri(r, L === 2 ? 1 : 0, Math.min(L - 1, 2)), at = ask === 'miss' ? ri(r, L, n - 2) : ask === 'err' ? ri(r, L, n - 2) : 0;
      return { U: U, n: n, at: at, set: P.look || 'shape', nth: n + ri(r, 1, L + 1), x: pick(r, set.filter(function (k) { return U.indexOf(k) < 0; })), o: shuffle(r, [0, 1, 2]) };
    },
    build: function (v, P) {
      var L = v.U.length, ask = P.ask || 'next', w = 56, sp = 60, per = 9, b = '', i, S = [], nT = function (k) { return v.set === 'color' ? k : nameT(k); }, T = function (i) { return v.U[i % L]; }, letters = P.letters == null ? P.grade !== 'PK' : P.letters, uN = v.U.map(nT).join(', '), pos = [];
      for (i = 0; i < v.n; i++) S.push(T(i)); var len = v.n + (ask === 'next' ? 1 : 0); if (ask === 'err') { var o = v.U.filter(function (k) { return k !== T(v.at); }); S[v.at] = o[0]; }
      per = len <= 10 ? 10 : 2 * L; for (i = 0; i < len; i++) { var x = 6 + (i % per) * sp, y = 6 + Math.floor(i / per) * (w + 10); pos.push([x, y]); b += i === v.n || (ask === 'miss' && i === v.at) ? qbox(x, y, w) : pthing(S[i], v.set, x, y, w); if (ask === 'nth') b += txt(x + w / 2, y + w + 20, i + 1, { s: 18, n: 1 }); }
      var rows = Math.ceil(len / per), W = 12 + Math.min(len, per) * sp, H = 12 + rows * (w + 10) + (ask === 'nth' ? 16 : 0), st = [{ text: 'Say the pattern. Find the part that repeats.', change: uN, say: 'The part ' + uN + ' comes again and again.' }], out = { mistake: 'Looked only at the last one, not at the repeating part.', ans: ['1'], meta: { max: 0 } };
      if (ask === 'err') {
        var cand = [v.at]; [v.at - 1, v.at + 1, v.at - 2, v.at + 2, 0].forEach(function (q) { if (cand.length < 4 && q >= 0 && q < v.n && cand.indexOf(q) < 0) cand.push(q); }); var pic = svgWrap(W, H, b, 'a pattern'), nm = function (q) { return 'the ' + ORD[q + 1] + ' one'; };
        st.push({ text: 'Check each one against that part.', change: nm(v.at) + ': it should be ' + (v.set === 'color' ? T(v.at) : an(nT(T(v.at)))), say: 'Say the pattern and point. Stop where it does not match.' });
        return Object.assign(out, { prompt: 'Circle the mistake in the pattern.', picture: pic, choices: { style: 'picture', items: cand.map(nm), right: 0, why: cand.map(function (q, i) { return i ? 'this one fits the pattern' : ''; }) }, steps: st, meta: { max: 0, keyPicture: G.addTo(pic, G.loop(pos[v.at][0] - 4, pos[v.at][1] - 4, w + 8, w + 8)) } });
      }
      if (ask === 'rep') {   // cards: the unit, one too short, one too long
        var CD = [v.U, v.U.slice(0, L - 1), v.U.concat([v.U[0]])]; if (L === 2) CD[1] = [v.U[0], v.U[0]]; var body = b, cx = 6, cy = H + 26, at = [], cw = 40;
        v.o.forEach(function (q, j) { var c = CD[q], ww = c.length * cw + 14; at.push([cx - 3, cy - 3, ww + 6, cw + 18]); body += (letters ? txt(cx + ww / 2, cy - 7, 'ABC'[j], { tool: 1, s: 22 }) : '') + '<g data-card="' + j + '"><rect x="' + cx + '" y="' + cy + '" width="' + ww + '" height="' + (cw + 12) + '" rx="8" fill="#f6f8fa" stroke="#8a96a3" stroke-width="2"/>' + c.map(function (k, m) { return pthing(k, v.set, cx + 7 + m * cw, cy + 6, cw); }).join('') + '</g>'; cx += ww + 22; });
        var P2 = svgWrap(Math.max(W, cx - 10), cy + cw + 20, body, 'a pattern and cards'), rx = v.o.indexOf(0), nmc = letters ? ['A', 'B', 'C'] : v.o.map(function (q, j) { return 'the ' + ['left', 'middle', 'right'][j] + ' card'; });
        st = [{ text: 'Say the pattern out loud.', change: S.slice(0, L + 2).map(nT).join(', ') + ' ...', say: 'Listen for the part that comes again.' }, { text: 'Stop when it starts again.', change: nmc[rx] + ': ' + uN, say: 'The part that repeats is ' + uN + '.' }];
        return Object.assign(out, { prompt: 'Circle the part that repeats.', picture: P2, choices: { style: 'picture', items: nmc, right: rx, why: v.o.map(function (q) { return ['', L === 2 ? 'this does not match the pattern' : 'it stops too soon', 'it goes on too long'][q]; }) }, steps: st, mistake: 'Stopped before the part was complete.', meta: { max: 0, keyPicture: G.addTo(P2, G.loop.apply(null, at[rx])) } });
      }
      var q = ask === 'nth' ? v.nth - 1 : ask === 'miss' ? v.at : v.n, a = T(q), opt = v.U.filter(function (k, i, z) { return z.indexOf(k) === i && k !== a; }); if (opt.length < 2) opt.push(v.x); var its = [a].concat(opt.slice(0, 2)), its3 = v.o.map(function (i) { return its[i]; }), ri0 = its3.indexOf(a), whyT = its3.map(function (k) { return k === a ? '' : v.U.indexOf(k) < 0 ? 'it is not in the pattern' : 'it does not fit the repeating part'; });
      var prompt = ask === 'nth' ? 'What is the ' + ORD[v.nth] + ' shape? Circle its name.' : ask === 'miss' ? 'Find the missing shape.' : 'What comes next?'; if (v.set === 'color') prompt = prompt.replace('missing shape', 'missing color').replace('shape', 'one');
      st.push(ask === 'nth' ? { text: 'Go on with the pattern. Count to ' + v.nth + '.', change: ORD[v.nth] + ': ' + nT(a), say: 'Say the pattern and count. The ' + ORD[v.nth] + ' one is ' + (v.set === 'color' ? a : an(nT(a))) + '.' } : { text: ask === 'miss' ? 'Say the part. Which one is missing?' : 'Say the part again. What comes next?', change: '', say: (ask === 'miss' ? 'The missing one is ' : 'Next comes ') + (v.set === 'color' ? a : an(nT(a))) + '.' });
      if ((P.ans || 'word') === 'word') { var s1 = st[st.length - 1]; if (!s1.change) s1.change = nT(a); return Object.assign(out, { prompt: prompt + (ask === 'nth' ? '' : v.set === 'color' ? ' Circle the color.' : ' Circle its name.'), picture: svgWrap(W, H, b, 'a pattern'), choices: { style: 'circle', items: its3.map(nT), right: ri0, why: whyT }, steps: st }); }
      var cards = '', cy2 = H + (letters ? 32 : 14), at2 = [], cs = 66, x0 = Math.max(6, W / 2 - 1.5 * (cs + 24)); its3.forEach(function (k, j) { var X = x0 + j * (cs + 24); at2.push([X - 5, cy2 - 5, cs + 10, cs + 10]); cards += (letters ? txt(X + cs / 2, cy2 - 8, 'ABC'[j], { tool: 1, s: 22 }) : '') + '<g data-card="' + j + '">' + pthing(k, v.set, X, cy2, cs) + '</g>'; });
      var P3 = svgWrap(Math.max(W, x0 + 3 * (cs + 24)), cy2 + cs + 10, b + cards, 'a pattern and cards'), nn = letters ? ['A', 'B', 'C'] : its3.map(function (k) { return 'the ' + (v.set === 'color' ? k + ' one' : nT(k)); });
      st[st.length - 1].change = nn[ri0] + (letters ? ': ' + nT(a) : ''); return Object.assign(out, { prompt: ask === 'miss' ? 'Circle the missing one.' : 'Circle what comes next.', picture: P3, choices: { style: 'picture', items: nn, right: ri0, why: whyT }, steps: st, meta: { max: 0, keyPicture: G.addTo(P3, G.loop.apply(null, at2[ri0])) } });
    }
  });
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'geometrypos' };
})(typeof window !== 'undefined' ? window : this);
