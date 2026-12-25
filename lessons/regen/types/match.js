/* Regenerate family: MATCHING (match the number to its words, blocks, place value parts or expanded form).
 *
 * The lessons ask "Match the numerals to the words", "Which number has 8 tens and 1 one?", "Which is equal to 93?",
 * "Circle the number for twelve", "Count the cubes. Circle the word", "Circle all the ways to show 14".
 * A regenerated problem is ONE question: one target (a number, number words, place value parts or a blocks
 * picture) and a lettered list A, B, C (D) of plain-text representations. Exactly one is right; the wrong ones
 * are common mistakes (digits swapped, a 0 placeholder left out, an extra 0, digits added for their values).
 *
 * Types (all lettered choices, DESIGN_RULES 2 option 5):
 *   match_words    target numeral        -> choices in words          K to G5
 *   match_numeral  target number words   -> choices are numerals      K to G5
 *   match_parts    target "4 tens and 7 ones" / "4 hundreds, 0 tens, 7 ones" -> numerals   K to G3
 *   match_expanded target numeral        -> choices in expanded form  G1 to G5
 *   match_ways     target numeral        -> mixed forms (words, expanded, parts), one right   G1 to G4
 *   match_blocks   target blocks picture -> numerals (params.as = 'words': number words)   K to G3
 *
 * Tiers by size: 0 to 5, 6 to 10, 11 to 19, 20 to 99, then 3, 4 ... 7 digits, each without and then with a 0
 * inside the number (the 0 tiers are the harder kind). values = { n, seed } (+ optional wrong: [strings], at: index
 * to rebuild a lesson's own choices exactly).
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, fmt = K.fmt, words = K.words, nd = K.nd, digitAt = K.digitAt, PLACE = K.PLACE, LETTERS = K.LETTERS;

  // ------------------------------------------------------------ tiers
  var BASE = [{ lo: 0, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 19, simple: 1 }, { lo: 20, hi: 99, simple: 1 }];
  function sizeTiers(from, maxD, lo0, noTen) {
    var list = BASE.slice(from).map(function (t) { return Object.assign({}, t, noTen ? { noTen: 1 } : {}); });
    if (lo0 != null && list[0].lo === 0) list[0].lo = lo0;
    for (var D = 3; D <= maxD; D++) { list.push({ D: D, zero: false, simple: 1 }); list.push({ D: D, zero: true }); }
    return list;
  }
  function innerZero(n) { return nd(n) >= 3 && /0/.test(String(n).slice(1)); }
  function pickN(r, t) {
    for (var tries = 0; tries < 400; tries++) {
      var n = t.D ? K.randD(r, t.D) : K.ri(r, t.lo, t.hi);
      if (t.D && innerZero(n) !== t.zero) continue;
      if (t.noTen && n % 10 === 0) continue; // 40 is its own expanded form
      if (t.D && t.zero && /^.0*$/.test(String(n))) continue; // not just 300 or 5,000: keep a digit after the 0
      return n;
    }
    throw new Error('match: no number');
  }
  function pick(r, t) { return { n: pickN(r, t), seed: Math.floor(r() * 1e9) }; }

  // ------------------------------------------------------------ representations
  function parts(n) {
    var D = nd(n), out = [];
    for (var k = D - 1; k >= 0; k--) { var d = digitAt(n, k); if (d) out.push(fmt(d * Math.pow(10, k))); }
    return out;
  }
  function expanded(n) { return parts(n).join(' + '); }
  function digitSum(n) { return String(n).split('').reduce(function (a, c) { return a + Number(c); }, 0); }
  function digitsOnly(n) { return String(n).split('').filter(function (c) { return c !== '0'; }).join(' + '); }
  // "4 tens and 7 ones" (2 digits); "4 hundreds, 0 tens, 7 ones" (3 or 4 digits)
  function partsText(n) {
    var D = nd(n), out = [];
    for (var k = D - 1; k >= 0; k--) { var d = digitAt(n, k); out.push(d + ' ' + K.unitWord(k, d)); }
    if (D === 1) return '0 tens and ' + out[0];
    return D === 2 ? out.join(' and ') : out.join(', ');
  }
  var FORM = { num: fmt, words: words, expanded: expanded, parts: partsText };

  // the target words on a card (like the lessons' word cards), wrapped so long words stay big and inside the card
  function wordCard(text) {
    var lines = [], cur = '';
    text.split(' ').forEach(function (w) {
      if (cur && (cur + ' ' + w).length > 18) { lines.push(cur); cur = w; } else cur = cur ? cur + ' ' + w : w;
    });
    lines.push(cur);
    var long = Math.max.apply(null, lines.map(function (l) { return l.length; }));
    var W = Math.max(150, Math.round(long * 15.5) + 44), Ht = lines.length * 40 + 28, body = '';
    body += '<rect x="2" y="2" width="' + (W - 4) + '" height="' + (Ht - 4) + '" rx="10" fill="#fff" stroke="#2f6fbd" stroke-width="3"/>';
    lines.forEach(function (l, i) {
      body += '<text x="' + W / 2 + '" y="' + (44 + i * 40) + '" text-anchor="middle" font-size="28" font-weight="700" fill="#111" font-family="Andika,sans-serif">' + l + '</text>';
    });
    return K.svgWrap(W, Ht, body, 'word card');
  }

  // ------------------------------------------------------------ common mistakes, as numbers
  function mistakes(n, zeroFirst) {
    var s = String(n), D = s.length, out = [];
    function add(m, why) { if (m >= 0 && m !== n && Math.abs(nd(m) - D) <= 1) out.push({ m: m, why: why }); }
    if (n <= 10) {
      [n + 1, n - 1, n + 2, n - 2, n + 3].forEach(function (m) { add(m, m > n ? 'counted ' + (m - n) + ' too many' : 'counted ' + (n - m) + ' too few'); });
      return out;
    }
    var drops = [];
    for (var i = 1; i < D; i++) if (s[i] === '0') drops.push(Number(s.slice(0, i) + s.slice(i + 1)));
    var rev = s.split('').reverse().join('');
    if (zeroFirst) drops.forEach(function (m) { add(m, 'the 0 placeholder left out'); });
    if (rev[0] !== '0' && D <= 3) add(Number(rev), 'the digits swapped');
    if (D <= 3) add(Number(s[0] + '0' + s.slice(1)), 'an extra 0');
    if (D === 2 && n % 10 > 1 && n < 20) add((n % 10) * 10, 'teen and -ty mixed up');
    for (i = 0; i < D - 1; i++) if (s[i] !== s[i + 1] && !(i === 0 && s[1] === '0')) add(Number(s.slice(0, i) + s[i + 1] + s[i] + s.slice(i + 2)), 'two digits swapped');
    if (!zeroFirst) drops.forEach(function (m) { add(m, 'the 0 placeholder left out'); });
    if (D === 2) { add(n + 10, '1 ten too many'); add(n - 10, '1 ten too few'); }
    var top = Math.pow(10, D - 1);
    if (D > 2) { add(n + top / 10, 'the wrong place counted'); add(n - top / 10, 'the wrong place counted'); }
    add(n + 1, '1 one too many'); add(n - 1, '1 one too few');
    return out;
  }
  // one part of the expanded form moved to the next place down: 60,000 + 3,000 + 200 + 5 -> 60,000 + 300 + 200 + 5
  function shiftedPart(n, r) {
    var D = nd(n), ks = [];
    for (var k = D - 2; k >= 1; k--) if (digitAt(n, k)) ks.push(k);
    if (!ks.length) return null;
    var k0 = K.pick(r, ks), d = digitAt(n, k0), list = [];
    for (k = D - 1; k >= 0; k--) {
      var dk = digitAt(n, k);
      if (!dk) continue;
      list.push(k === k0 ? fmt(d * Math.pow(10, k - 1)) : fmt(dk * Math.pow(10, k)));
    }
    var v = n - d * Math.pow(10, k0) + d * Math.pow(10, k0 - 1);
    return { text: list.join(' + '), v: v, why: 'the ' + d + ' written in the ' + PLACE[k0 - 1] };
  }

  // choose the wrong items: [{text, v, why}], all different from each other and from the right one
  function wrongItems(r, n, forms, count, zero, extra) {
    var seen = {}, out = [], cand = mistakes(n, zero);
    // keep the first (the headline mistake), then a shuffled mix of the rest
    cand = cand.slice(0, 1).concat(K.shuffle(r, cand.slice(1, 6))).concat(cand.slice(6));
    if (extra) cand = extra.concat(cand);
    seen[forms.right] = 1;
    cand.forEach(function (c) {
      if (out.length >= count) return;
      var f = c.text != null ? null : (forms.wrong.length === 1 ? forms.wrong[0] : K.pick(r, forms.wrong));
      if (f === 'expanded' && c.m < 10) return;
      if (f === 'parts' && nd(c.m) > 4) return;
      var text = c.text != null ? c.text : FORM[f](c.m), v = c.text != null ? c.v : c.m;
      if (seen[text] || v === n) return;
      seen[text] = 1;
      out.push({ text: text, v: v, why: c.why });
    });
    if (out.length < count) throw new Error('match: not enough wrong choices for ' + n);
    return out;
  }
  // put the right item among the wrong ones (or the lesson's own list: values.wrong and values.at)
  function choiceList(r, v, rightText, wrong) {
    var ws = v.wrong ? v.wrong.map(function (t) { return { text: t, v: null, why: '' }; }) : wrong;
    var at = v.at != null ? v.at : K.ri(r, 0, ws.length), items = [], why = [];
    ws.forEach(function (w, i) { if (i === at) { items.push(rightText); why.push(''); } items.push(w.text); why.push(w.why ? w.text + ' = ' + w.why : ''); });
    if (at >= ws.length) { items.push(rightText); why.push(''); }
    return { items: items, right: at, why: why };
  }
  function nChoices(n) { return n >= 100 ? 3 : 2; }
  function st(text, change, say) { return { text: text, change: change, say: say }; }
  function lastStep(ch, text, say) { return st(text, LETTERS[ch.right] + ': ' + ch.items[ch.right], say); }
  function mainMistake(ch) { for (var i = 0; i < ch.why.length; i++) if (ch.why[i]) return ch.why[i] + '.'; return ''; }

  // the steps that read a number place by place (shared)
  function valueSteps(n) {
    var out = [], D = nd(n), ps = parts(n);
    if (n <= 20) return out;
    if (D <= 2) {
      out.push(st('Look at the tens digit.', digitAt(n, 1) + ' tens = ' + fmt(digitAt(n, 1) * 10), 'The ' + digitAt(n, 1) + ' is in the tens. It is worth ' + fmt(digitAt(n, 1) * 10) + '.'));
      out.push(st('Look at the ones digit.', digitAt(n, 0) + (digitAt(n, 0) === 1 ? ' one' : ' ones'), 'The ' + digitAt(n, 0) + ' is in the ones.'));
      return out;
    }
    out.push(st('Say the value of each digit.', ps.join(', '), 'Start with the biggest place.'));
    if (innerZero(n)) out.push(st('A 0 holds a place.', 'no ' + zeroPlaces(n).join(', no '), 'Zero holds the place. Look out for it.'));
    return out;
  }
  function zeroPlaces(n) {
    var D = nd(n), out = [];
    for (var k = D - 2; k >= 0; k--) if (!digitAt(n, k)) out.push(PLACE[k]);
    return out;
  }

  // what to count in the blocks picture: "rods and cubes", "flats, rods and cubes", "counters"
  function blockKinds(n) {
    if (n > 999) return 'counters';
    var k = ['flats', 'rods', 'cubes'].filter(function (x, i) { return digitAt(n, 2 - i); });
    return k.length < 3 ? k.join(' and ') : k[0] + ', ' + k[1] + ' and ' + k[2];
  }

  // ------------------------------------------------------------ the types
  Regen.register('match_words', {
    label: 'Match: the number in words', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 1, G1: 3, G2: { D: 3, zero: false }, G3: { D: 3, zero: true }, G4: { D: 5, zero: false }, G5: { D: 6, zero: false } },
    tiers: function () { return sizeTiers(0, 7); },
    pick: pick,
    build: function (v) {
      var r = K.mulberry(v.seed || 1), n = v.n, z = innerZero(n);
      var ch = choiceList(r, v, words(n), wrongItems(r, n, { right: words(n), wrong: ['words'] }, nChoices(n), z));
      var steps = [st('Read the number.', fmt(n), 'Point to the number. Read it with me.')].concat(valueSteps(n).slice(0, 3));
      if (steps.length < 2) steps.push(st('Read each choice.', LETTERS.slice(0, ch.items.length).join(', '), 'Read each word. Look at every letter.'));
      steps.push(lastStep(ch, 'Find the words that say the number.', fmt(n) + ' is ' + words(n) + '.'));
      return {
        prompt: 'Which shows this number in words?', frame: fmt(n), picture: '', ans: [words(n)], steps: steps,
        choices: ch, mistake: mainMistake(ch), meta: { n: n, max: n, zero: z }
      };
    },
    demo: [
      { label: 'KG, numeral to word', params: { grade: 'K', tier: 1 }, values: { n: 7, seed: 1, wrong: ['six', 'ten'], at: 1 },
        src: 'KG · Recognize numbers as words · You Do 8: "Circle the word for 7." (exact)' },
      { label: 'KG, match numerals to words', params: { grade: 'K', tier: 0 }, values: { n: 5, seed: 3 },
        src: 'KG · Recognize numbers as words · I Do 1: "Match the numerals to the words." (one pair: 5 to five)' },
      { label: 'Grade 4, 6 digits with zeros', params: { grade: 'G4', tier: 11 }, values: { n: 608030, seed: 5 },
        src: 'Grade 4 · Read and write numbers to 1,000,000 · You Do 8 number 608,030 (as a choice)' }
    ]
  });

  Regen.register('match_numeral', {
    label: 'Match: the numeral for the words', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 2, G1: 3, G2: { D: 3, zero: false }, G3: { D: 3, zero: true }, G4: { D: 5, zero: false }, G5: { D: 6, zero: false } },
    tiers: function () { return sizeTiers(0, 7); },
    pick: pick,
    build: function (v) {
      var r = K.mulberry(v.seed || 1), n = v.n, z = innerZero(n), w = words(n);
      var ch = choiceList(r, v, fmt(n), wrongItems(r, n, { right: fmt(n), wrong: ['num'] }, nChoices(n), z));
      var steps = [];
      if (n >= 1000) steps.push(st('Read up to the comma first.', w.split(', ')[0], 'Read the biggest group first.'));
      else steps.push(st('Read the words.', w, 'Read the words with me.'));
      if (n > 10) steps.push(st('Write a digit for each place.', String(n).split('').join(' '), 'Say the place for each digit.'));
      if (z) steps.push(st('No word for a place? Write 0.', 'no ' + zeroPlaces(n).join(', no '), 'Zero holds the place.'));
      if (steps.length < 2) steps.push(st('Think of the number for the word.', String(n), w + ' is ' + n + '.'));
      steps.push(lastStep(ch, 'Find the matching number.', w + ' is ' + fmt(n) + '.'));
      return {
        prompt: 'Which number is ' + w + '?', frame: '', picture: wordCard(w), ans: [fmt(n)], steps: steps,
        choices: ch, mistake: mainMistake(ch), meta: { n: n, max: n, zero: z }
      };
    },
    demo: [
      { label: 'KG, forty-one', params: { grade: 'K', tier: 3 }, values: { n: 41, seed: 1, wrong: ['14', '40'], at: 1 },
        src: 'KG · Count from 20 to 50 · We Do 3: "Which number is forty-one? Circle it." (exact)' },
      { label: 'Grade 1, forty-two', params: { grade: 'G1', tier: 3 }, values: { n: 42, seed: 1, wrong: ['402', '24'], at: 1 },
        src: 'Grade 1 · Write numbers to 100 in words · You Do 7: "Which is forty-two?" (exact)' },
      { label: 'Grade 5, millions', params: { grade: 'G5', tier: 13 }, values: { n: 6013030, seed: 1, wrong: ['6,130,030', '6,013,300', '6,300,013'], at: 1 },
        src: 'Grade 5 · Read and write numbers to 10,000,000 · You Do 6: "Which is six million, thirteen thousand, thirty?" (exact)' }
    ]
  });

  Regen.register('match_parts', {
    label: 'Match: tens and ones to the number', grades: ['K', 'G1', 'G2', 'G3'],
    defaults: { K: 1, G1: 1, G2: { D: 3, zero: false }, G3: { D: 3, zero: true } },
    tiers: function () { return sizeTiers(2, 4); },
    pick: pick,
    build: function (v) {
      var r = K.mulberry(v.seed || 1), n = v.n, z = innerZero(n), D = nd(n);
      var ch = choiceList(r, v, fmt(n), wrongItems(r, n, { right: fmt(n), wrong: ['num'] }, nChoices(n), z));
      var cols = [];
      for (var k = D - 1; k >= 0; k--) cols.push(PLACE[k] + ': ' + digitAt(n, k));
      var steps = [st('Each count is one digit.', cols.join(', '), 'The number of ' + PLACE[D - 1] + ' is the first digit.'),
        st('Write the digits in place order.', String(n).split('').join(' | '), 'Biggest place first, ones last.')];
      if (z) steps.push(st('0 ' + zeroPlaces(n)[0] + '? Write 0 there.', '0 holds the place', 'Zero holds the place. Do not leave it out.'));
      steps.push(lastStep(ch, 'Find the matching number.', partsText(n) + ' is ' + fmt(n) + '.'));
      return {
        prompt: 'Which number has ' + partsText(n) + '?', frame: '', picture: wordCard(partsText(n)), ans: [fmt(n)], steps: steps,
        choices: ch, mistake: mainMistake(ch), meta: { n: n, max: n, zero: z }
      };
    },
    demo: [
      { label: 'Grade 1, 8 tens and 1 one', params: { grade: 'G1', tier: 1 }, values: { n: 81, seed: 1, wrong: ['18', '80'], at: 1 },
        src: 'Grade 1 · Use a place value chart · You Do 8: "Which number has 8 tens and 1 one?" (exact)' },
      { label: 'Grade 2, hundreds, tens, ones', params: { grade: 'G2', tier: 2 }, values: { n: 125, seed: 1, wrong: ['152', '521'], at: 0 },
        src: 'Grade 2 · Partition numbers to 1,000 · Warm-up 3: "Circle the number. 1 hundred, 2 tens, 5 ones" (exact)' },
      { label: 'KG, groups of ten', params: { grade: 'K', tier: 1 }, values: { n: 45, seed: 2, wrong: ['405', '54'], at: 1 },
        src: 'KG · Count by making groups of tens · You Do 9: "Circle the number for 4 groups of ten and 5 more." (exact numbers; tens and ones)' }
    ]
  });

  Regen.register('match_expanded', {
    label: 'Match: the number in expanded form', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { G1: 1, G2: { D: 3, zero: false }, G3: { D: 3, zero: true }, G4: { D: 5, zero: true }, G5: { D: 6, zero: false } },
    tiers: function () { return sizeTiers(2, 7, null, true); },
    pick: pick,
    build: function (v) {
      var r = K.mulberry(v.seed || 1), n = v.n, z = innerZero(n), D = nd(n), extra = [];
      if (D <= 3) extra.push({ text: digitsOnly(n), v: digitSum(n), why: 'the digits added, not their values' });
      var sh = D >= 3 ? shiftedPart(n, r) : null;
      if (sh) extra.push(sh);
      extra = K.shuffle(r, extra);
      var ch = choiceList(r, v, expanded(n), wrongItems(r, n, { right: expanded(n), wrong: ['expanded'] }, nChoices(n), z, extra.slice(0, 1)));
      var steps = valueSteps(n);
      if (n <= 20) steps.push(st('Find the value of each digit.', parts(n).join(', '), '1 ten is 10. Then the ones.'));
      steps.push(st('Join the values with +.', expanded(n), fmt(n) + ' = ' + expanded(n) + '.'));
      steps.push(lastStep(ch, 'Find the matching choice.', 'Check the values, not just the digits.'));
      return {
        prompt: 'Which is equal to this number?', frame: fmt(n), picture: '', ans: [expanded(n)], steps: steps,
        choices: ch, mistake: mainMistake(ch), meta: { n: n, max: n, zero: z }
      };
    },
    demo: [
      { label: 'Grade 1, 93', params: { grade: 'G1', tier: 1 }, values: { n: 93, seed: 1, wrong: ['9 + 3', '30 + 9'], at: 1 },
        src: 'Grade 1 · Write numbers to 100 in expanded form · You Do 9: "Which is equal to 93?" (exact)' },
      { label: 'Grade 2, 58', params: { grade: 'G2', tier: 1 }, values: { n: 58, seed: 1, wrong: ['5 + 8', '80 + 5'], at: 1 },
        src: 'Grade 2 · Partition numbers to 100 · You Do 6: "Circle the one that is the same as 58." (3 of its 4 choices)' },
      { label: 'Grade 4, 63,205', params: { grade: 'G4', tier: 7 }, values: { n: 63205, seed: 1, wrong: ['60,000 + 300 + 20 + 5', '6,000 + 3,000 + 200 + 5'], at: 0 },
        src: 'Grade 4 · Break apart numbers to 1,000,000 · You Do 9: "Which is equal to 63,205?" (exact)' }
    ]
  });

  Regen.register('match_ways', {
    label: 'Match: one way to show the number', grades: ['G1', 'G2', 'G3', 'G4'],
    defaults: { G1: 1, G2: { D: 3, zero: false }, G3: { D: 3, zero: true }, G4: { D: 5, zero: true } },
    tiers: function () { return sizeTiers(2, 6, null, true); },
    pick: pick,
    build: function (v) {
      var r = K.mulberry(v.seed || 1), n = v.n, z = innerZero(n), D = nd(n);
      var forms = D <= 4 ? ['words', 'expanded', 'parts'] : ['words', 'expanded'];
      var f = K.pick(r, forms), right = FORM[f](n), extra = [];
      if (D <= 3) extra.push({ text: digitsOnly(n), v: digitSum(n), why: 'the digits added, not their values' });
      var wrong = wrongItems(r, n, { right: right, wrong: forms.concat(D <= 3 ? ['num'] : []) }, nChoices(n), z, K.shuffle(r, extra).slice(0, r() < 0.5 ? 1 : 0));
      var ch = choiceList(r, v, right, wrong);
      var vals = ch.items.map(function (it, i) { return LETTERS[i] + ' is ' + fmt(i === ch.right ? n : (wrong[i < ch.right ? i : i - 1] || {}).v); });
      var steps = valueSteps(n);
      if (!v.wrong) steps.push(st('Find the number each choice shows.', vals.join(', '), 'Read each choice. What number does it show?'));
      if (steps.length < 2) steps.unshift(st('Read the number.', fmt(n), 'Read the number with me.'));
      steps.push(lastStep(ch, 'Only one choice shows the number.', ch.items[ch.right] + ' is ' + fmt(n) + '.'));
      return {
        prompt: 'Which is the same as this number?', frame: fmt(n), picture: '', ans: [right], steps: steps,
        choices: ch, mistake: mainMistake(ch), meta: { n: n, max: n, zero: z, form: f }
      };
    },
    demo: [
      { label: 'Grade 1, ways to show 14', params: { grade: 'G1', tier: 0 }, values: { n: 14, seed: 1, wrong: ['41', '4 + 1'], at: 0 },
        src: 'Grade 1 · Numbers to 20 · You Do 7: "Circle all the ways to show 14." (one right way here)' },
      { label: 'Grade 2, 470', params: { grade: 'G2', tier: 3 }, values: { n: 470, seed: 4, wrong: ['four hundred seven', '4 + 7 + 0'], at: 0 },
        src: 'Grade 2 · Read and write numbers to 1,000 · You Do 11: "Circle the 2 that are the same as 470." (one right here)' },
      { label: 'Grade 4, 45,060', params: { grade: 'G4', tier: 7 }, values: { n: 45060, seed: 2 },
        src: 'Grade 4 · Read and write numbers to 1,000,000 · You Do 7: "Circle all the ways to show 45,060." (one right here)' }
    ]
  });

  Regen.register('match_blocks', {
    label: 'Match: the number shown in blocks', grades: ['K', 'G1', 'G2', 'G3'],
    defaults: { K: 1, G1: 3, G2: { D: 3, zero: false }, G3: { D: 3, zero: true } },
    tiers: function () { return sizeTiers(0, 4, 1); },
    pick: pick,
    build: function (v, P) {
      var r = K.mulberry(v.seed || 1), n = v.n, z = innerZero(n), D = nd(n), asWords = P.as === 'words';
      var right = asWords ? words(n) : fmt(n);
      var ch = choiceList(r, v, right, wrongItems(r, n, { right: right, wrong: [asWords ? 'words' : 'num'] }, nChoices(n), z));
      var steps = [];
      if (n <= 10) steps.push(st('Touch and count the cubes.', '1, 2, 3, ...', 'Touch each cube once. Say one number.'), st('The last number tells how many.', String(n), (n === 1 ? 'There is ' : 'There are ') + n + '.'));
      else if (D <= 3) {
        for (var k = D - 1; k >= 0; k--) {
          var d = digitAt(n, k);
          steps.push(st('Count the ' + ['cubes', 'rods', 'flats'][k] + ': ' + PLACE[k] + '.', d + ' ' + K.unitWord(k, d), ['Each cube is 1.', 'Each rod is 10.', 'Each flat is 100.'][k]));
        }
      } else steps.push(st('Count the counters in each column.', String(n).split('').join(' | '), 'Start with the biggest place.'));
      if (z) steps.push(st('No blocks in a place? Write 0.', '0 holds the place', 'Zero holds the place.'));
      steps.push(lastStep(ch, asWords ? 'Find the words for the number.' : 'Find the matching number.', 'The blocks show ' + fmt(n) + '.'));
      return {
        prompt: 'Count the ' + blockKinds(n) + '. ' + (asWords ? 'Which word matches?' : 'Which number is shown?'), picture: K.numPicture(n), ans: [right], steps: steps.slice(-6),
        choices: ch, mistake: mainMistake(ch), meta: { n: n, max: n, zero: z }
      };
    },
    demo: [
      { label: 'KG, count the cubes (words)', params: { grade: 'K', as: 'words', tier: 1 }, values: { n: 8, seed: 1, wrong: ['six', 'three'], at: 1 },
        src: 'KG · Recognize numbers as words · You Do 7: "Count the cubes. Circle the word." (exact)' },
      { label: 'Grade 3, 406', params: { grade: 'G3', tier: 5 }, values: { n: 406, seed: 1, wrong: ['64', '460'], at: 1 },
        src: 'Grade 3 · Represent numbers to 1,000 · You Do 9: "Mona says 64. Amir says 406. Noor says 460." (blocks, not counters)' },
      { label: 'KG, a teen number', params: { grade: 'K', tier: 2 }, values: { n: 17, seed: 2, wrong: ['71', '107'], at: 1 },
        src: 'KG · Understand 17, 18 and 19 · You Do 7: "Circle the number." 1 rod and 7 cubes (exact)' }
    ]
  });
})(typeof window !== 'undefined' ? window : this);
