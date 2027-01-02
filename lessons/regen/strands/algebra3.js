/* Grade 3 patterns and two-step problems: the problem kinds of 4 lessons (Find the rule, Patterns on the multiplication
 * table, Properties of multiplication, Two-step word problems). Every kind starts with multdiv_, so build_regen_matches.py
 * gives it the multiplication ladder.
 *
 *   multdiv_rule   In and Out table: find the rule and the missing output; use the rule; go back to the input; is the rule right?
 *   multdiv_col    a part of the multiplication table with missing numbers in 1 column
 *   multdiv_coldouble the 10 column is double the 5 column: Yes or No
 *   multdiv_eo     is the product even or odd? (1 fact, or 3 facts)
 *   multdiv_prop   turn a fact around, times 1, split rows, name the property
 *   multdiv_two    two steps: add then share, buy then money left, share then add, does it make sense?
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen) throw new Error('algebra3.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, storyName = K.storyName, D = {};
  function st(text, change, say) { return { text: text, change: String(change), say: say }; }
  function cell(x, y, w, h, fill, text, color) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '" stroke="#333" stroke-width="2"/>' +
      (text === '' ? '' : '<text x="' + (x + w / 2) + '" y="' + (y + h / 2 + 9) + '" font-size="25" font-weight="700" text-anchor="middle" fill="' + (color || '#222') + '">' + text + '</text>');
  }
  var YELLOW = '#fff3b0';

  // ================================================================ 1. the In and Out table
  // params.op: add | sub | mul | div; params.ask: find (default) | out (rule given) | in (rule given, go back) | say (is the rule right?)
  var WORD = { add: 'add', sub: 'subtract', mul: 'multiply by', div: 'divide by' }, SIGN = { add: '+', sub: '−', mul: '×', div: '÷' }, BACK = { add: 'sub', sub: 'add', mul: 'div', div: 'mul' };
  function run(op, x, k) { return op === 'add' ? x + k : op === 'sub' ? x - k : op === 'mul' ? x * k : x / k; }
  function rule(op, k) { return WORD[op] + ' ' + k; }
  // tiers: the rule numbers (ks) and the small side of the table (lo to hi)
  var R_TIERS = {
    add: [{ c: 0, ks: [2, 3, 4, 5], lo: 1, hi: 6 }, { c: 1, ks: [6, 7, 8, 9, 10], lo: 1, hi: 12 }, { c: 2, ks: [11, 12, 15, 20, 25], lo: 11, hi: 40 }],
    mul: [{ c: 0, ks: [2, 5, 10], lo: 1, hi: 5 }, { c: 1, ks: [3, 4, 6], lo: 2, hi: 8 }, { c: 2, ks: [7, 8, 9], lo: 3, hi: 10 }]
  };
  R_TIERS.sub = R_TIERS.add; R_TIERS.div = R_TIERS.mul;
  Object.keys(R_TIERS).forEach(function (k) { R_TIERS[k].forEach(function (t) { t.simple = 1; }); });
  function opOf(P) { return WORD[P.op] ? P.op : 'add'; }
  function rulePic(v, head, ruleText) {
    var W = 62, H = 46, L = 74, s = '', n = v.xs.length;
    s += cell(2, 2, L, H, '#cfe3f7', 'In') + cell(2, 2 + H, L, H, '#fbdcbf', 'Out');
    v.xs.forEach(function (x, i) {
      var hideIn = v.hideIn.indexOf(i) >= 0, hideOut = v.hideOut.indexOf(i) >= 0;
      s += cell(2 + L + i * W, 2, W, H, hideIn ? YELLOW : '#fff', hideIn ? '' : x) + cell(2 + L + i * W, 2 + H, W, H, hideOut ? YELLOW : '#fff', hideOut ? '' : v.ys[i]);
    });
    var w = L + n * W + 4;
    if (ruleText) s += '<text x="' + w / 2 + '" y="' + (2 * H + 36) + '" font-size="25" font-weight="700" text-anchor="middle" fill="#222">Rule: ' + ruleText + '</text>';
    return svgWrap(w, 2 * H + (ruleText ? 48 : 6), s, head);
  }
  // another rule that works for the first pair only: 1 to 5 is "add 4", and it is "multiply by 5"
  function wrongRules(op, k, x, y) {
    var out = [];
    if (op === 'mul' || op === 'add') {
      if (op === 'mul') out.push([rule('add', y - x), 'it works for the first pair only']);
      else if (y % x === 0 && y / x > 1) out.push([rule('mul', y / x), 'it works for the first pair only']);
      out.push([rule('sub', k), 'the output is bigger, so we do not subtract']);
      out.push([rule(op, k + 1), 'check the first pair again']);
    } else {
      if (op === 'div') out.push([rule('sub', x - y), 'it works for the first pair only']);
      else if (x % y === 0 && y > 1) out.push([rule('div', x / y), 'it works for the first pair only']);
      out.push([rule('add', k), 'the output is smaller, so we do not add']);
      out.push([rule(op, k + 1), 'check the first pair again']);
    }
    return out.slice(0, 2);
  }
  D.multdiv_rule = {
    label: 'In and Out table: the rule', grades: ['G3'], defaults: { G3: 1 },
    tiers: function (P) { return R_TIERS[P.ask === 'say' ? 'mul' : opOf(P)]; },
    pick: function (r, t, P) {
      var op = P.ask === 'say' ? 'mul' : opOf(P);
      for (var i = 0; i < 500; i++) {
        var k = pick(r, t.ks), a = [], g = 0;
        while (a.length < 4 && g++ < 60) { var x = ri(r, t.lo, t.hi); if (a.indexOf(x) < 0) a.push(x); }
        if (a.length < 4) continue;
        a.sort(function (p, q) { return p - q; });
        // the small side is a; adding and multiplying start from it, subtracting and dividing end on it
        var up = op === 'add' || op === 'mul', b = a.map(function (s) { return up ? run(op, s, k) : run(BACK[op], s, k); }), xs = up ? a : b, ys = up ? b : a;
        if (op === 'mul' && ys[0] === xs[0] + k) continue;      // 2 × 2 and 2 + 2 look the same
        if ((op === 'mul' || op === 'div') && a[0] === a[1]) continue;
        if (P.ask === 'say' && xs[0] * (k - 1) < 1) continue;
        var ask = ['out', 'in', 'say'].indexOf(P.ask) >= 0 ? P.ask : 'find';
        return { op: op, k: k, xs: xs, ys: ys, ask: ask, name: ask === 'say' ? K.mistakeName(String(r())) : '', ord: ri(r, 0, 5), at: ri(r, 1, 2),
          hideIn: ask === 'in' ? [1, 3] : [], hideOut: ask === 'find' ? [3] : ask === 'out' ? [2, 3] : [] };
      }
      throw new Error('multdiv_rule');
    },
    build: function (v) {
      var op = v.op, k = v.k, xs = v.xs, ys = v.ys, sg = SIGN[op], R = rule(op, k), back = SIGN[BACK[op]], big = Math.max.apply(null, xs.concat(ys));
      var line = function (i) { return xs[i] + ' ' + sg + ' ' + k + ' = ' + ys[i]; };
      if (v.ask === 'out') return {
        prompt: 'The rule is ' + R + '. Write the missing outputs.', picture: rulePic(v, 'In and Out table', R),
        frame: xs[2] + ' ' + sg + ' ' + k + ' = []\n' + xs[3] + ' ' + sg + ' ' + k + ' = []', ans: [String(ys[2]), String(ys[3])], join: ', ', leak: 'joined',
        steps: [st('Read the rule.', R, 'We do the same to every input.'), st('Use the rule on ' + xs[2] + '.', line(2), 'In is ' + xs[2] + '. Out is ' + ys[2] + '.'), st('Use the rule on ' + xs[3] + '.', line(3), 'In is ' + xs[3] + '. Out is ' + ys[3] + '.')],
        mistake: 'Looking at the next output only. Use the rule on the input.', meta: { max: big } };
      if (v.ask === 'in') return {
        prompt: 'The rule is ' + R + '. Write the missing inputs.', picture: rulePic(v, 'In and Out table', R),
        frame: '[] ' + sg + ' ' + k + ' = ' + ys[1] + '\n[] ' + sg + ' ' + k + ' = ' + ys[3], ans: [String(xs[1]), String(xs[3])], join: ', ', leak: 'joined',
        steps: [st('We know the output. Go back to the input.', 'Out to In', 'Going back is the opposite of the rule.'), st('The opposite of ' + R + ' is ' + rule(BACK[op], k) + '.', ys[1] + ' ' + back + ' ' + k + ' = ' + xs[1], 'Check: ' + line(1) + '.'), st('Do it again.', ys[3] + ' ' + back + ' ' + k + ' = ' + xs[3], 'Check: ' + line(3) + '.')],
        mistake: 'Using the rule on the output. Go back to the input.', meta: { max: big } };
      if (v.ask === 'say') {     // the named rule works for the first pair only; the student checks the second pair
        var add = ys[0] - xs[0], j = 1, got = xs[j] + add;
        return {
          prompt: v.name + ' says, “The rule is add ' + add + '.” Circle Yes or No. Then complete.', picture: rulePic(v, 'In and Out table', ''),
          frame: xs[j] + ' + ' + add + ' = []', ans: [String(got)],
          choices: { style: 'circle', items: ['Yes', 'No'], right: 1, why: ['add ' + add + ' works for the first pair only', ''], boxes: 1 },
          steps: [st('Check the first pair.', xs[0] + ' + ' + add + ' = ' + ys[0], 'It works for the first pair.'), st('Check the next pair.', xs[j] + ' + ' + add + ' = ' + got, 'The table says ' + ys[j] + ', not ' + got + '.'), st('The rule must work for every pair.', 'No: ' + got + ' is not ' + ys[j], 'The rule is ' + R + '.')],
          mistake: 'Checking the first pair only.', meta: { max: big } };
      }
      var w = wrongRules(op, k, xs[0], ys[0]), items = [[R, '']].concat(w);
      items = [[0, 1, 2], [1, 0, 2], [1, 2, 0], [0, 2, 1], [2, 0, 1], [2, 1, 0]][v.ord].map(function (i) { return items[i]; });
      return {
        prompt: 'Find the rule. Circle it. Then write the missing output.', picture: rulePic(v, 'In and Out table', ''),
        frame: 'In ' + xs[3] + ' → Out []', ans: [String(ys[3])],
        choices: { style: 'circle', items: items.map(function (x) { return x[0]; }), right: items.map(function (x) { return x[0]; }).indexOf(R), why: items.map(function (x) { return x[1]; }), boxes: 1 },
        steps: [st('Look at the first pair.', xs[0] + ' → ' + ys[0], 'What do we do to ' + xs[0] + ' to make ' + ys[0] + '?'), st('Check the rule on the next pairs.', line(1) + ', ' + line(2), 'The rule must work for every pair.'), st('Use the rule.', line(3), 'The rule is ' + R + '. The output is ' + ys[3] + '.')],
        mistake: 'Checking the first pair only.', meta: { max: big } };
    }
  };

  // ================================================================ 2. missing numbers in a column of the multiplication table
  // params.n: how many are missing (2 or 3)
  function colPic(v) {
    var W = 54, H = 42, s = cell(2, 2, W, H, '#d9d9d9', '×');
    v.cols.forEach(function (c, i) { s += cell(2 + W * (i + 1), 2, W, H, '#cfe3f7', c); });
    v.rows.forEach(function (q, j) {
      s += cell(2, 2 + H * (j + 1), W, H, '#cfe3f7', q);
      v.cols.forEach(function (c, i) { var hide = c === v.c && v.hide.indexOf(j) >= 0; s += cell(2 + W * (i + 1), 2 + H * (j + 1), W, H, hide ? YELLOW : '#fff', hide ? '' : c * q); });
    });
    return svgWrap(W * (v.cols.length + 1) + 4, H * (v.rows.length + 1) + 4, s, 'part of the multiplication table');
  }
  D.multdiv_col = {
    label: 'Missing numbers on the multiplication table', grades: ['G3'], defaults: { G3: 1 },
    tiers: function () { return [{ c: 0, cs: [2, 5, 10], simple: 1 }, { c: 1, cs: [3, 4], simple: 1 }, { c: 2, cs: [6, 7, 8, 9], simple: 1 }, { c: 3, cs: [11, 12], simple: 1 }]; },
    pick: function (r, t, P) {
      var c = pick(r, t.cs), n = P.n === 3 ? 3 : 2, at = ri(r, 0, 3), q0 = ri(r, 1, 6), c0 = Math.max(1, Math.min(8, c - at)), cols = [], rows = [], hide = [], i;
      for (i = 0; i < 5; i++) cols.push(c0 + i);
      for (i = 0; i < 4; i++) rows.push(q0 + i);
      if (n === 3) hide = [1, 2, 3]; else hide = pick(r, [[1, 2], [2, 3]]);
      return { c: c, cols: cols, rows: rows, hide: hide };
    },
    build: function (v) {
      var c = v.c, a = v.hide.map(function (j) { return c * v.rows[j]; }), p0 = c * v.rows[v.hide[0] - 1], steps = [st('Look down the ' + c + ' column.', p0, 'Each number is ' + c + ' more than the number above.')];
      v.hide.forEach(function (j, i) { var b = a[i] - c; steps.push(st('Add ' + c + '.', b + ' + ' + c + ' = ' + a[i], v.rows[j] + ' × ' + c + ' is ' + a[i] + '.')); });
      return { prompt: 'Write the missing numbers in the ' + c + ' column.', picture: colPic(v), frame: v.hide.map(function (j) { return v.rows[j] + ' × ' + c + ' = []'; }).join('\n'), ans: a.map(String), join: ', ', leak: 'joined',
        steps: steps, mistake: (p0 + 1) + ' = counted on 1, not ' + c + '.', meta: { c: c, max: a[a.length - 1] } };
    }
  };

  // ================================================================ 3. one column is double another
  D.multdiv_coldouble = {
    label: 'Is one column double the other?', grades: ['G3'], defaults: { G3: 1 },
    tiers: function () { return [{ c: 0, hs: [1, 2], lo: 2, hi: 5, simple: 1 }, { c: 1, hs: [3, 4, 5], lo: 3, hi: 9, simple: 1 }, { c: 2, hs: [6, 7, 8], lo: 3, hi: 9, simple: 1 }]; },
    pick: function (r, t) {
      var h = pick(r, t.hs), yes = r() < 0.5, b = yes || h === 1 ? 2 * h : pick(r, [2 * h - 1, 2 * h + 1]);
      return { h: h, b: b, q: ri(r, t.lo, t.hi), name: K.mistakeName(String(r())) };
    },
    build: function (v) {
      var h = v.h, b = v.b, q = v.q, yes = b === 2 * h, p = h * q;
      return { prompt: v.name + ' says, “The ' + b + ' column is double the ' + h + ' column.” Circle Yes or No. Then complete.',
        frame: h + ' × ' + q + ' = ' + p + '\n' + b + ' × ' + q + ' = []', ans: [String(b * q)],
        choices: { style: 'circle', items: ['Yes', 'No'], right: yes ? 0 : 1, why: yes ? ['', b + ' is double ' + h] : [b + ' is not double ' + h, ''], boxes: 1 },
        steps: [st('Is ' + b + ' double ' + h + '?', h + ' + ' + h + ' = ' + 2 * h, yes ? 'Yes. ' + b + ' is double ' + h + '.' : 'No. Double ' + h + ' is ' + 2 * h + '.'), st('Double ' + p + '.', p + ' + ' + p + ' = ' + 2 * p, 'This is what double looks like.'), st('Find ' + b + ' × ' + q + '.', b + ' × ' + q + ' = ' + b * q, yes ? 'It is double. Circle Yes.' : 'It is not double. Circle No.')],
        mistake: 'Adding 2 is not double.', meta: { max: b * q } };
    }
  };

  // ================================================================ 4. is the product even or odd?   params.form: rows (3 facts)
  function eo(n) { return n % 2 ? 'odd' : 'even'; }
  D.multdiv_eo = {
    label: 'Is the product even or odd?', grades: ['G3'], defaults: { G3: 1 },
    tiers: function () { return [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 5, hi: 9, simple: 1 }, { c: 2, lo: 11, hi: 30, simple: 1 }]; },
    pick: function (r, t, P) {
      for (var i = 0; i < 500; i++) {
        var f = [], n = P.form === 'rows' ? 3 : 1;
        while (f.length < n) f.push([ri(r, t.lo, t.hi), ri(r, t.c === 2 ? 3 : t.lo, t.c === 2 ? 9 : t.hi)]);
        var s = f.map(function (x) { return x[0] * x[1]; }), od = s.filter(function (x) { return x % 2; }).length;
        if (f.some(function (x) { return x[0] === x[1]; }) || (n === 3 && (od === 0 || od === 3 || s[0] === s[1] || s[1] === s[2] || s[0] === s[2]))) continue;
        if (n === 1 && P.both && (f[0][0] % 2 === 0) && r() < 0.5) continue;
        return { f: f };
      }
      throw new Error('multdiv_eo');
    },
    build: function (v) {
      var W = ['even', 'odd'], big = Math.max.apply(null, v.f.map(function (x) { return x[0] * x[1]; }));
      var why = function (x) { var e = x[0] % 2 === 0 ? x[0] : x[1] % 2 === 0 ? x[1] : 0; return e ? e + ' is even, so the product is even' : x[0] + ' and ' + x[1] + ' are odd, so the product is odd'; };
      if (v.f.length === 3) {
        var ws = v.f.map(function (x) { return eo(x[0] * x[1]); });
        return { prompt: 'Is the product even or odd? Circle.', ans: ws,
          choices: { style: 'rows', items: W, rows: v.f.map(function (x, i) { return { text: x[0] + ' × ' + x[1] + ' is', right: W.indexOf(ws[i]), why: why(x) }; }) },
          steps: v.f.map(function (x, i) { return st('Line ' + (i + 1) + ': look at ' + x[0] + ' and ' + x[1] + '.', x[0] + ' × ' + x[1] + ' is ' + ws[i], why(x) + '.'); }),
          mistake: 'Looking at 1 number only. 1 even number makes the product even.', meta: { max: big } };
      }
      var a = v.f[0][0], b = v.f[0][1], w = eo(a * b), right = W.indexOf(w), y = ['', '']; y[1 - right] = why(v.f[0]);
      return { prompt: 'Is the product even or odd? Circle.', story: a + ' × ' + b, ans: [w], choices: { style: 'circle', items: W, right: right, why: y },
        steps: [st('Look at the 2 numbers.', a + ' is ' + eo(a) + ', ' + b + ' is ' + eo(b), 'Even numbers make pairs. Odd numbers have 1 left.'), st('Is 1 of them even?', a % 2 && b % 2 ? 'no' : 'yes', why(v.f[0]) + '.'), st('Check the product.', a + ' × ' + b + ' = ' + a * b + ', ' + w, a * b + ' is ' + w + '.')],
        mistake: '', meta: { max: a * b } };
    }
  };

  // ================================================================ 5. properties of multiplication
  // params.kind: turn (default; one: 1 adds a times 1 line) | both | one (side: 'a' n × 1 = [], 'b' [] × 1 = n) | dist | name
  var NAMES = ['commutative', 'identity', 'distributive'];
  D.multdiv_prop = {
    label: 'Properties of multiplication', grades: ['G3'], defaults: { G3: 1 },
    tiers: function (P) { return P.kind === 'one' ? [{ c: 0, lo: 2, hi: 10, simple: 1 }, { c: 1, lo: 11, hi: 99, simple: 1 }, { c: 2, lo: 101, hi: 999, simple: 1 }]
      : [{ c: 0, lo: 2, hi: 5, simple: 1 }, { c: 1, lo: 6, hi: 9, simple: 1 }, { c: 2, lo: 11, hi: 12, simple: 1 }]; },
    pick: function (r, t, P) {
      var kind = ['both', 'one', 'dist', 'name'].indexOf(P.kind) >= 0 ? P.kind : 'turn', big = ri(r, t.lo, t.hi), a, g = 0;
      if (kind === 'one') return { kind: kind, a: big, side: P.side === 'b' ? 'b' : 'a' };
      do { a = ri(r, 2, kind === 'dist' ? 6 : 9); } while ((a === big || a > t.hi) && g++ < 99);
      if (kind === 'dist') { var x = ri(r, 1, big - 1); return { kind: kind, a: a === big ? big + 1 : a, b: big, x: x }; }
      var turned = r() < 0.5;
      return { kind: kind, a: turned ? big : a, b: turned ? a : big, what: ri(r, 0, 2), x: ri(r, 1, Math.max(1, a - 1)), one: P.one ? ri(r, 11, 99) : 0 };
    },
    build: function (v) {
      var a = v.a, b = v.b, p = a * b;
      if (v.kind === 'one') return { prompt: 'Complete.', frame: v.side === 'b' ? '[] × 1 = ' + a : a + ' × 1 = []', ans: [String(a)], leak: 'given',
        steps: [st('Times 1 is 1 group.', '1 group of ' + a, 'Times 1 does not change the number.'), st('Write the same number.', a + ' × 1 = ' + a, a + ' times 1 is ' + a + '.')],
        mistake: a + 1 + ' = added 1, not times 1.', meta: { max: a } };
      if (v.kind === 'dist') { var y = b - v.x; return { prompt: a + ' × (' + v.x + ' + ' + y + ') = ' + p + '. Complete. Do not multiply.', frame: '(' + a + ' × ' + v.x + ') + (' + a + ' × ' + y + ') = []', ans: [String(p)], leak: 'given',
        steps: [st('Both lines have ' + a + ' groups.', v.x + ' + ' + y + ' = ' + b, 'The ' + b + ' is split into ' + v.x + ' and ' + y + '.'), st('The total is the same.', 'the same as ' + a + ' × (' + v.x + ' + ' + y + ')', 'We split it. We did not add more.'), st('Write the total.', p, 'The answer is ' + p + '.')],
        mistake: a * v.x + ' = found 1 part only.', meta: { max: p } }; }
      if (v.kind === 'name') {
        var s = Math.min(a, b) === a ? [a, b] : [b, a], n = s[1], x = v.x, z = s[0] - x, w = v.what === 2 && z < 1 ? 0 : v.what;
        var eq = w === 0 ? a + ' × ' + b + ' = ' + b + ' × ' + a : w === 1 ? n + ' × 1 = ' + n : s[0] + ' × ' + n + ' = (' + x + ' × ' + n + ') + (' + z + ' × ' + n + ')';
        var say = ['The order changes. The product stays the same.', 'Times 1 does not change the number.', 'The rows are split into 2 parts.'];
        return { prompt: 'Circle the property.', story: eq, ans: [NAMES[w]], choices: { style: 'circle', items: NAMES, right: w, why: NAMES.map(function (q, i) { return i === w ? '' : ['the order does not change', 'there is no times 1', 'nothing is split'][i]; }) },
          steps: [st('What changes?', eq, say[w]), st('Name it.', NAMES[w], 'This is the ' + NAMES[w] + ' property.')], mistake: '', meta: { what: w, max: p } };
      }
      if (v.kind === 'both') return { prompt: 'Find both products.', frame: a + ' × ' + b + ' = []\n' + b + ' × ' + a + ' = []', ans: [String(p), String(p)], join: ', ', leak: 'joined',
        steps: [st('Find the first product.', a + ' × ' + b + ' = ' + p, a + ' rows of ' + b + ' is ' + p + '.'), st('Turn it around.', b + ' × ' + a + ' = ' + p, 'The order changes. The product stays the same.')], mistake: a + b + ' = added, not multiplied.', meta: { max: p } };
      var steps = [st('Look at the numbers.', a + ' and ' + b, 'They are the same 2 numbers, turned around.'), st('The product stays the same.', b + ' × ' + a + ' = ' + p, 'We do not work it out again.')];
      if (v.one) steps.push(st('Times 1 does not change the number.', v.one + ' × 1 = ' + v.one, v.one + ' times 1 is ' + v.one + '.'));
      return { prompt: a + ' × ' + b + ' = ' + p + '. Complete.', frame: b + ' × ' + a + ' = []' + (v.one ? '\n' + v.one + ' × 1 = []' : ''), ans: v.one ? [String(p), String(v.one)] : [String(p)], join: ', ', leak: 'given',
        steps: steps, mistake: a + b + ' = added, not multiplied.', meta: { max: p } };
    }
  };

  // ================================================================ 6. two steps in a word problem
  // params.kind: addshare (default) | money | shareadd | sense
  var TWO = {
    addshare: [{ c: 0, ks: [2, 5, 10], lo: 2, hi: 5 }, { c: 1, ks: [3, 4], lo: 4, hi: 9 }, { c: 2, ks: [6, 7, 8, 9], lo: 5, hi: 10 }],
    shareadd: [{ c: 0, ks: [2, 5, 10], lo: 2, hi: 5 }, { c: 1, ks: [3, 4], lo: 4, hi: 9 }, { c: 2, ks: [6, 7, 8, 9], lo: 5, hi: 10 }],
    money: [{ c: 0, es: [2, 5, 10], ns: [2, 3] }, { c: 1, es: [6, 7, 8, 9, 15, 25], ns: [2, 3] }, { c: 2, es: [12, 14, 16, 18, 24], ns: [3, 4] }],
    sense: [{ c: 0, ks: [2, 5, 10], lo: 2, hi: 5 }, { c: 1, ks: [3, 4, 6, 7, 8, 9], lo: 3, hi: 9 }, { c: 2, ks: [11, 12, 15, 20], lo: 3, hi: 9 }]
  };
  Object.keys(TWO).forEach(function (k) { TWO[k].forEach(function (t) { t.simple = 1; }); });
  var BUY = ['books', 'caps', 'toys', 'balls'], BOX = [['boxes', 'pens'], ['trays', 'eggs'], ['bags', 'dates'], ['boxes', 'crayons']], SHELF = [['books', 'shelves', 'shelf'], ['cups', 'trays', 'tray'], ['pencils', 'boxes', 'box']];
  D.multdiv_two = {
    label: 'Two-step word problems', grades: ['G3'], defaults: { G3: 1 },
    tiers: function (P) { return TWO[P.kind] || TWO.addshare; },
    pick: function (r, t, P) {
      var kind = TWO[P.kind] ? P.kind : 'addshare', i, k, q;
      for (i = 0; i < 500; i++) {
        if (kind === 'money') { var e = pick(r, t.es), n = pick(r, t.ns), h = pick(r, [20, 30, 40, 50, 60, 80, 100]); if (e === n || h - e * n < 3 || h - e * n > 50 || h - e * n === e * n) continue; return { kind: kind, e: e, n: n, h: h, o: ri(r, 0, BUY.length - 1), name: storyName(r) }; }
        k = pick(r, t.ks); q = ri(r, t.lo, t.hi); var p = k * q; if (k === q) continue;
        if (kind === 'addshare') { var b = ri(r, 2, Math.min(p - 2, 20)); if (b === p - b || b === k || p - b === k || b === q) continue; return { kind: kind, a: p - b, b: b, k: k, o: ri(r, 0, 1) }; }
        if (kind === 'shareadd') { var m = ri(r, 2, 9); if (m === k || m === q) continue; return { kind: kind, t: p, k: k, m: m, o: ri(r, 0, SHELF.length - 1), name: storyName(r) }; }
        var c = ri(r, 2, Math.min(9, p - 2)); if (c === k || c === q || p - c === c) continue;
        return { kind: kind, n: q, k: k, c: c, good: r() < 0.5, o: ri(r, 0, BOX.length - 1), name: K.mistakeName(String(r())) };
      }
      throw new Error('multdiv_two');
    },
    build: function (v) {
      var p, a;
      if (v.kind === 'money') { var o = BUY[v.o]; p = v.e * v.n; a = v.h - p; return {
        story: v.name + ' has QR ' + v.h + '. ' + v.name + ' buys ' + v.n + ' ' + o + ' at QR ' + v.e + ' each.', prompt: 'Find the money left.', frame: v.n + ' × ' + v.e + ' = []\n' + v.h + ' − [] = []', ans: [String(p), String(p), String(a)], join: ', ', leak: 'joined',
        steps: [st('Find the cost of ' + v.n + ' ' + o + '.', v.n + ' × ' + v.e + ' = ' + p, 'The ' + o + ' cost QR ' + p + '.'), st('Take the cost away from QR ' + v.h + '.', v.h + ' − ' + p + ' = ' + a, 'The money left is QR ' + a + '.')],
        mistake: p + ' = stopped after the first step.', meta: { max: v.h } }; }
      if (v.kind === 'shareadd') { var s = SHELF[v.o], q = v.t / v.k; a = q + v.m; return {
        story: v.name + ' puts ' + v.t + ' ' + s[0] + ' equally on ' + v.k + ' ' + s[1] + '. Then ' + v.name + ' adds ' + v.m + ' ' + s[0] + ' to each ' + s[2] + '.', prompt: 'Find the ' + s[0] + ' on each ' + s[2] + '.', frame: v.t + ' ÷ ' + v.k + ' = []\n[] + ' + v.m + ' = []', ans: [String(q), String(q), String(a)], join: ', ', leak: 'joined',
        steps: [st('Share ' + v.t + ' equally.', v.t + ' ÷ ' + v.k + ' = ' + q, 'There are ' + q + ' on each ' + s[2] + '.'), st('Add ' + v.m + ' more.', q + ' + ' + v.m + ' = ' + a, 'Now there are ' + a + ' on each ' + s[2] + '.')],
        mistake: q + ' = stopped after the first step.', meta: { max: v.t } }; }
      if (v.kind === 'sense') {
        var b = BOX[v.o]; p = v.n * v.k; var said = v.good ? p - v.c : p + v.c, IT = ['makes sense', 'does not make sense']; return {
        story: v.n + ' ' + b[0] + ' have ' + v.k + ' ' + b[1] + ' each. ' + v.c + ' ' + b[1] + ' are used. ' + v.name + ' says, “' + said + ' ' + b[1] + ' are left.”', prompt: 'Does it make sense? Circle. Then complete.', frame: v.n + ' × ' + v.k + ' = []', ans: [String(p)],
        choices: { style: 'circle', items: IT, right: v.good ? 0 : 1, why: v.good ? ['', said + ' is less than ' + p + ', and ' + p + ' − ' + v.c + ' = ' + said] : [said + ' is more than ' + p, ''], boxes: 1 },
        steps: [st('Some are used. What happens to the number?', 'fewer are left', 'The number left is less than the start.'), v.good ? st('Take ' + v.c + ' away.', p + ' − ' + v.c + ' = ' + said, 'It makes sense.') : st('Look at ' + said + '.', said + ' is more than ' + p, 'It does not make sense.'), st('The start is the product.', v.n + ' × ' + v.k + ' = ' + p, 'There were ' + p + ' ' + b[1] + ' at the start.')],
        mistake: 'Adding ' + v.c + '. Used means take away.', meta: { max: p } }; }
      p = v.a + v.b; a = p / v.k; return {
        story: v.o ? v.a + ' boys and ' + v.b + ' girls make teams of ' + v.k + '.' : v.a + ' students go on a trip. ' + v.b + ' more come. ' + v.k + ' sit in each car.', prompt: v.o ? 'Find how many teams there are.' : 'Find how many cars.', frame: v.a + ' + ' + v.b + ' = []\n[] ÷ ' + v.k + ' = []', ans: [String(p), String(p), String(a)], join: ', ', leak: 'joined',
        steps: [st('Find how many students in all.', v.a + ' + ' + v.b + ' = ' + p, 'There are ' + p + ' students.'), st('Make groups of ' + v.k + '.', p + ' ÷ ' + v.k + ' = ' + a, 'There are ' + a + (v.o ? ' teams.' : ' cars.'))],
        mistake: p + ' = stopped after the first step.', meta: { max: p } };
    }
  };

  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'algebra3', strandId: 'multiplication-division-operations', types: Object.keys(D), defs: D };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.algebra3 = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
