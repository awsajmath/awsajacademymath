/* Regenerate engine, CPV family: TINY'S MISTAKES (spot and fix the error).
 *
 * Tiny (the class character) gives a wrong answer that shows a real, common mistake.
 * The student writes the right answer in the joined digit boxes (no choices).
 * Tiny's wrong answer is on the page; the right answer never is.
 *
 *   tiny_moreless   Tiny says 1 more than 459 is 4,510.        (K to G5, params delta, dir)
 *   tiny_tensones   Tiny says the blocks show 34.               (K to G5)
 *   tiny_partition  Tiny says 435 = 4 + 3 + 5.                  (K to G3)
 *   tiny_round      Tiny says 523 to the nearest 100 is 520.   (G2 to G5, param place)
 *   tiny_numberline Tiny says the arrow points to 50.           (PK to G5)
 *   tiny_compare    Tiny says 7,489 > 74,890 because 7 > 4.     (K to G5)
 *   tiny_count      Tiny counts 87, 88, 89, 91, 92 (missed one). (PK to G2, param step)
 *
 * params.ask 'tf' or 'yesno' (11 Dec, the lesson's own question, like the check_* family): the lesson asks
 * "Tiny says: 1 more than 5 is 4. Circle True or False." or "Is Tiny right? Circle Yes or No." Then the problem
 * keeps that form: Tiny's claim, A True B False (or A Yes B No), and Tiny is right or wrong about evenly by the
 * seed (a wrong claim is the same real mistake as above). Without params.ask Tiny is wrong and the student writes
 * the right answer.
 *
 * The number problems (moreless, tensones, round, numberline) use the base types' own tiers and
 * number picks, so their Easier / Same / Harder ladders match the base types exactly.
 * The checker is lessons/regen/types/tiny_solve.js.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, T = Regen.TYPES;
  var ri = K.ri, pick = K.pick, fmt = K.fmt, nd = K.nd, digitAt = K.digitAt, PLACE = K.PLACE, PLACE1 = K.PLACE1;

  function lead(text, change, say) { return { text: text, change: change, say: say }; }
  // the key's mistake line: "Tiny wrote the digits, not their values (43 = 4 + 3)."
  function said(claim, why) { return 'Tiny ' + why.replace(/\.$/, '') + ' (' + claim + ').'; }
  function tinyStep(wrong) { return lead('Tiny wrote ' + wrong + '. Find the mistake.', wrong + ' is wrong', 'Tiny made a mistake. Let us fix it.'); }

  // ------------------------------------------------------------ the lesson's own question (params.ask)
  var TF = ['True', 'False'], YN = ['Yes', 'No'];
  function asks(P) { return P && (P.ask === 'tf' || P.ask === 'yesno'); }
  // drawn after the numbers, so the numbers of a code stay the same; about half of Tiny's claims are right
  function drawTruth(r, P, v) { if (asks(P)) v.truth = r() < 0.5; return v; }
  // the choice problem: Tiny's claim (story), the question, A True B False (A Yes B No); work = the steps that work the
  // problem out (no "Tiny wrote ..." step); claim = what Tiny says; right = the right claim's text (for the key)
  function askForm(P, v, base, claim, work, rightText, why) {
    var yn = P.ask === 'yesno', items = yn ? YN : TF, right = v.truth ? 0 : 1, it = items[right], whys = ['', ''];
    whys[1 - right] = v.truth ? 'Checking too fast: ' + rightText + ' is right.' : 'Tiny ' + why.replace(/\.$/, '') + '.';
    var steps = work.slice();
    while (steps.length > 5) steps.splice(steps.length - 2, 1);   // the first and the last working step stay
    steps.push(lead(yn ? (v.truth ? 'So Tiny is right.' : 'So Tiny is not right.') : (v.truth ? 'So it is true.' : 'So it is false.'),
      it, (v.truth ? 'It matches. ' : 'It does not match. ') + 'Circle ' + it + '.'));
    return {
      // Tiny says: "1 more than 5 is 4." then the question, in the lessons' own order; a count is in the picture
      story: base.story || ('Tiny says: \u201c' + claim.charAt(0).toUpperCase() + claim.slice(1) + '.\u201d'),
      prompt: base.askPrompt || (yn ? 'Is Tiny right?' : 'True or False?'), frame: '',
      picture: base.picture || '', focus: '', ans: [it], choices: { items: items.slice(), right: right, why: whys }, steps: steps,
      mistake: v.truth ? 'Choosing ' + items[1] + ' without checking: ' + rightText + (/^the count \d/.test(rightText) ? ' is right.' : '.') : said(claim, why) + ' Right: ' + rightText + '.',
      meta: Object.assign({ truth: !!v.truth }, base.meta)
    };
  }

  // ------------------------------------------------------------ 1. more and less
  // mistakes: the opposite way, the wrong place changed, no exchange (wrote 10 in one place, or forgot the next place)
  function mlWrong(r, n, delta, dir, cross) {
    var k = Math.round(Math.log10(delta)), right = dir === 'more' ? n + delta : n - delta, s = String(n), i = s.length - 1 - k;
    if (cross && dir === 'more') {
      var cat = Number(s.slice(0, i) + '10' + s.slice(i + 1));
      if (cat !== right) return { w: cat, why: 'wrote 10 in the ' + PLACE[k] + ' place, no exchange.' };
      return { w: n - 9 * delta, why: 'made 9 ' + PLACE[k] + ' into 0 but did not add 1 ' + PLACE1[k + 1] + '.' };
    }
    if (cross) return { w: n + 9 * delta, why: 'made 0 ' + PLACE[k] + ' into 9 but did not take 1 ' + PLACE1[k + 1] + '.' };
    var opts = [{ w: dir === 'more' ? n - delta : n + delta, why: 'found ' + fmt(delta) + ' ' + (dir === 'more' ? 'less' : 'more') + ', not ' + fmt(delta) + ' ' + dir + '.' }];
    var up = dir === 'more' ? n + delta * 10 : n - delta * 10;
    if (n >= 10 * delta && up >= 0 && !(dir === 'more' ? digitAt(n, k + 1) === 9 : digitAt(n, k + 1) === 0)) opts.push({ w: up, why: 'changed the ' + PLACE[k + 1] + ', not the ' + PLACE[k] + '.' });
    return pick(r, opts);
  }
  Regen.register('tiny_moreless', {
    label: "Find the mistake: more or less", grades: T.moreless.grades, defaults: T.moreless.defaults,
    tiers: function (P) { return T.moreless.tiers(P); },
    defaultTier: function (P, list) { return T.moreless.defaultTier(P, list); },
    pick: function (r, t, P) {
      var v = T.moreless.pick(r, t, P), dir = P.dir || 'more', k = Math.round(Math.log10(P.delta || 1));
      var cross = dir === 'more' ? digitAt(v.n, k) === 9 : digitAt(v.n, k) === 0;
      var m = mlWrong(r, v.n, P.delta || 1, dir, cross);
      v.wrong = m.w; v.why = m.why;
      return drawTruth(r, P, v);
    },
    build: function (v, P) {
      var d = P.delta || 1, dir = P.dir || 'more', base = T.moreless.build(v, Object.assign({}, P, { story: false }));
      if (asks(P)) {
        var q = fmt(d) + ' ' + dir + ' than ' + fmt(v.n) + ' is ';
        return askForm(P, v, base, q + fmt(v.truth ? v.m : v.wrong), base.steps, q + fmt(v.m), v.why);
      }
      var steps = [tinyStep(fmt(v.wrong))].concat(base.steps);
      return {
        story: 'Tiny says ' + fmt(d) + ' ' + dir + ' than ' + fmt(v.n) + ' is ' + fmt(v.wrong) + '.',
        prompt: 'Tiny is wrong. What is ' + fmt(d) + ' ' + dir + ' than ' + fmt(v.n) + '?',
        picture: base.picture, focus: base.focus, ans: [fmt(v.m)], steps: steps,
        mistake: said(fmt(v.wrong), v.why), meta: Object.assign({ wrong: v.wrong }, base.meta)
      };
    },
    demo: [
      { label: 'K, 1 more (found 1 less)', params: { grade: 'K', delta: 1, dir: 'more', tier: 1 }, values: { n: 5, m: 6, pic: true, wrong: 4, why: 'found 1 less, not 1 more.' }, src: 'KG · 1 more · We Do 4: "Luay says: 1 more than 5 is 4." (exact)' },
      { label: 'K, 1 less (found 1 more)', params: { grade: 'K', delta: 1, dir: 'less', tier: 1 }, values: { n: 6, m: 5, pic: true, wrong: 7, why: 'found 1 more, not 1 less.' }, src: 'KG · 1 less · We Do 5: "Jaber says: 1 less than 6 is 7." (exact)' },
      { label: 'G2, 1 more with an exchange', params: { grade: 'G2', delta: 1, dir: 'more' }, values: { n: 459, m: 460, pic: false, wrong: 4510, why: 'wrote 10 in the ones place, no exchange.' }, src: 'Grade 2 · Find 1, 10 or 100 more or less · You Do 8: "Lulwa says: 1 more than 459 is 4510." (exact)' },
      { label: 'G4, 100 less with an exchange', params: { grade: 'G4', delta: 100, dir: 'less' }, values: { n: 2062, m: 1962, pic: false, wrong: 2962, why: 'made 0 hundreds into 9 but did not take 1 thousand.' }, src: 'Grade 4 · 10, 100, 1,000 ... more or less · We Do 4: "Faisal says: 100 less than 2,062 is 2,962." (exact)' }]
  });

  // ------------------------------------------------------------ 2. tens and ones (the number shown)
  function toWrong(r, n, zero) {
    var s = String(n), D = s.length, rev = Number(s.split('').reverse().join('')), opts = [];
    if (zero) { var j = s.slice(1).indexOf('0') + 1; return { w: Number(s.slice(0, j) + s.slice(j + 1)), why: 'left out the 0 that holds the ' + PLACE[D - 1 - j] + ' place.' }; }
    if (D === 2 && n < 20) opts.push({ w: Number('10' + s[1]), why: 'wrote 10 and then the ones.' });
    if (D === 2 && n > 20) opts.push({ w: Math.floor(n / 10) + n % 10, why: 'counted the tens as ones.' });
    if (rev !== n && D <= 3) opts.push({ w: rev, why: 'wrote the places the wrong way around.' });
    if (rev !== n && D > 3) opts.push({ w: rev, why: 'read the columns from the wrong end.' });
    return opts.length ? pick(r, opts) : null;
  }
  Regen.register('tiny_tensones', {
    label: "Find the mistake: the number shown", grades: T.tensones.grades, defaults: T.tensones.defaults,
    tiers: function (P) { return T.tensones.tiers(P); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 200; tries++) {
        var v = T.tensones.pick(r, t, P), m = toWrong(r, v.n, t.zero);
        if (!m || m.w === v.n) continue;
        v.wrong = m.w; v.why = m.why;
        return drawTruth(r, P, v);
      }
      throw new Error('tiny_tensones');
    },
    build: function (v, P) {
      var base = T.tensones.build(v, P), steps = [tinyStep(fmt(v.wrong))].concat(base.steps);
      if (asks(P)) return askForm(P, v, base, 'this shows ' + fmt(v.truth ? v.n : v.wrong), base.steps, 'it shows ' + fmt(v.n), v.why);
      if (steps.length > 6) steps.splice(1, steps.length - 6);
      return {
        story: 'Tiny says this shows ' + fmt(v.wrong) + '.', prompt: 'Tiny is wrong. Write the number shown.',
        picture: base.picture, ans: [fmt(v.n)], steps: steps, mistake: said(fmt(v.wrong), v.why),
        meta: Object.assign({ wrong: v.wrong }, base.meta)
      };
    },
    demo: [
      { label: 'K, 1 ten and 3 ones', params: { grade: 'K', tier: 0 }, values: { n: 13, wrong: 103, why: 'wrote 10 and then the ones.' }, src: 'KG · Understand 11, 12 and 13 · We Do 5: "Bilal says: 1 ten and 3 ones is 103." (exact)' },
      { label: 'G1, tens counted as ones', params: { grade: 'G1' }, values: { n: 81, wrong: 9, why: 'counted the tens as ones.' }, src: 'KG · Tens to 100 · You Do 8: "Faisal says there are 9 straws." (8 tens and 1 one, drawn with blocks)' },
      { label: 'G2, places swapped', params: { grade: 'G2', tier: 2 }, values: { n: 43, wrong: 34, why: 'wrote the places the wrong way around.' }, src: 'Grade 2 · Represent numbers to 100 · We Do 5: "Khadija says: This shows 34." (exact)' },
      { label: 'G2, the 0 left out', params: { grade: 'G2', tier: 4 }, values: { n: 501, wrong: 51, why: 'left out the 0 that holds the tens place.' }, src: 'Grade 2 · Hundreds, tens and ones · You Do 7: "Hamad says: My number is 51." (exact)' },
      { label: 'G4, the 0 left out', params: { grade: 'G4', tier: 10 }, values: { n: 403210, wrong: 43210, why: 'left out the 0 that holds the ten thousands place.' }, src: 'Grade 4 · Numbers to 1,000,000 · We Do 2: "Khadija says: The number is 43,210." (exact)' }]
  });

  // ------------------------------------------------------------ 3. partition (Tiny writes the digits, not their values)
  Regen.register('tiny_partition', {
    label: "Find the mistake: break apart", grades: ['K', 'G1', 'G2', 'G3'],
    defaults: { K: 1, G1: 1, G2: 1, G3: 3 },
    tiers: function () {
      return [{ D: 2, lo: 11, hi: 19, kind: 'digits', simple: 1 }, { D: 2, lo: 21, hi: 99, kind: 'digits', simple: 1 }, { D: 2, lo: 21, hi: 99, kind: 'flex' },
        { D: 3, kind: 'digits', simple: 1 }, { D: 3, kind: 'zero' }, { D: 4, kind: 'digits', simple: 1 }, { D: 4, kind: 'zero' }];
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 400; tries++) {
        var n = t.lo ? ri(r, t.lo, t.hi) : K.randD(r, t.D), s = String(n), inner = s.slice(1, -1).indexOf('0') >= 0;
        if (n % 10 === 0) continue;
        if (t.kind === 'flex' && n < 20) continue;
        if (t.kind === 'zero' ? !inner : inner) continue;
        return drawTruth(r, P, { n: n, kind: t.kind, pic: t.D <= 3 && t.kind !== 'flex' });
      }
      throw new Error('tiny_partition');
    },
    build: function (v, P) {
      var D = nd(v.n), parts = [], digs = [];
      for (var k = D - 1; k >= 0; k--) { var d = digitAt(v.n, k); if (d) { parts.push(d * Math.pow(10, k)); digs.push(d); } }
      var steps = [], tiny, frame, ans, why, o = v.n % 10;
      if (v.kind === 'flex') {
        var tens = v.n - o;
        tiny = fmt(v.n) + ' = ' + fmt(tens - 10) + ' + ' + o;
        frame = fmt(v.n) + ' = ' + fmt(tens - 10) + ' + ?'; ans = [fmt(10 + o)];
        why = 'took 1 ten from the tens but did not add it to the ones.';
        steps.push(tinyStep(fmt(tens - 10) + ' + ' + o));
        steps.push(lead(fmt(tens - 10) + ' + ' + o + ' is only ' + fmt(tens - 10 + o) + '.', 'not ' + fmt(v.n), 'Add Tiny\'s parts. Is it the whole?'));
        steps.push(lead('1 ten moved to the ones.', '10 + ' + o, 'The ten we took goes to the ones.'));
        steps.push(lead('Write the new ones part.', fmt(v.n) + ' = ' + fmt(tens - 10) + ' + ' + fmt(10 + o), fmt(tens - 10) + ' and ' + (10 + o) + ' make ' + fmt(v.n) + '.'));
      } else {
        tiny = fmt(v.n) + ' = ' + digs.join(' + ');
        frame = fmt(v.n) + ' = ' + parts.map(function (p, i) { return i === parts.length - 1 ? String(p) : '?'; }).join(' + ');
        ans = parts.slice(0, -1).map(fmt);
        why = 'wrote the digits, not their values.';
        steps.push(tinyStep(digs.join(' + ')));
        steps.push(lead(digs.join(' + ') + ' is only ' + digs.reduce(function (a, b) { return a + b; }) + '.', 'not ' + fmt(v.n), 'Add Tiny\'s parts. Is it the whole?'));
        steps.push(lead('Say the value of each digit.', parts.map(fmt).join(', '), 'Each digit is worth its place.'));
        if (v.kind === 'zero') steps.push(lead('A 0 has no part.', 'skip the 0', 'Zero: we do not write a part.'));
        steps.push(lead('Write the parts with +.', fmt(v.n) + ' = ' + parts.map(fmt).join(' + '), fmt(v.n) + ' = ' + parts.map(fmt).join(' + ') + '.'));
      }
      if (asks(P)) {
        // the right partition: the place value parts, or (flex) 1 ten moved to the ones
        var good = fmt(v.n) + ' = ' + (v.kind === 'flex' ? fmt(v.n - o - 10) + ' + ' + (10 + o) : parts.map(fmt).join(' + '));
        var work = [lead('Say the value of each digit.', parts.map(fmt).join(', '), 'Each digit is worth its place.')];
        if (v.kind === 'flex') work.push(lead('Take 1 ten from the tens. Put it with the ones.', fmt(v.n - o - 10) + ' + ' + (10 + o), 'The ten we took goes to the ones.'));
        if (v.kind === 'zero') work.push(lead('A 0 has no part.', 'skip the 0', 'Zero: we do not write a part.'));
        work.push(lead('Add the parts. Is it the whole?', good, 'The parts must make ' + fmt(v.n) + '.'));
        return askForm(P, v, { picture: v.pic ? K.numPicture(v.n) : '', meta: { n: v.n, kind: v.kind, max: v.n, pic: !!v.pic } },
          v.truth ? good : tiny, work, good, why);
      }
      return {
        story: 'Tiny says ' + tiny + '.', prompt: 'Tiny is wrong. Write the missing part' + (ans.length > 1 ? 's.' : '.'),
        frame: frame, picture: v.pic ? K.numPicture(v.n) : '', ans: ans, join: ', ', steps: steps,
        mistake: said(tiny, why), meta: { n: v.n, kind: v.kind, max: v.n, pic: !!v.pic }
      };
    },
    demo: [
      { label: 'K, the parts of 32', params: { grade: 'K' }, values: { n: 32, kind: 'digits', pic: true }, src: 'KG · Break apart into tens and ones · We Do 4: "Talal says: The parts of 32 are 3 and 2." (exact)' },
      { label: 'G1, 56 = 40 + ?', params: { grade: 'G1', tier: 2 }, values: { n: 56, kind: 'flex', pic: false }, src: 'Grade 1 · Break apart numbers to 100 in different ways · We Do 4: "Bilal says: 56 = 40 + 6." (exact)' },
      { label: 'G2, 43 = 4 + 3', params: { grade: 'G2' }, values: { n: 43, kind: 'digits', pic: true }, src: 'Grade 2 · Break apart numbers to 100 · We Do 5: "Talal says: 43 = 4 + 3." (exact)' },
      { label: 'G3, 435 = 4 + 3 + 5', params: { grade: 'G3' }, values: { n: 435, kind: 'digits', pic: true }, src: 'Grade 3 · Break apart numbers to 1,000 · You Do 8: "Nasser says 435 = 4 + 3 + 5." (exact)' }]
  });

  // ------------------------------------------------------------ 4. round
  function roundWrong(r, n, p, ans) {
    var roundTo = K.roundTo, lo = Math.floor(n / p) * p, opts = [{ w: ans === lo ? lo + p : lo, why: 'rounded the wrong way.' }];
    var other = p >= 100 ? p / 10 : p * 10, wp = roundTo(n, other);
    if (wp !== ans && wp !== n && wp > 0) opts.push({ w: wp, why: 'rounded to the nearest ' + fmt(other) + ', not ' + fmt(p) + '.' });
    var kept = ans + n % (p / 10);
    if (p >= 100 && kept !== ans && kept !== n) opts.push({ w: kept, why: 'kept the other digits; a multiple of ' + fmt(p) + ' ends in ' + String(p).slice(1) + '.' });
    return pick(r, opts);
  }
  Regen.register('tiny_round', {
    label: "Find the mistake: round", grades: T.round.grades, defaults: T.round.defaults,
    tiers: function (P) { return T.round.tiers(P); },
    defaultTier: function (P, list) { return T.round.defaultTier(P, list); },
    pick: function (r, t, P) {
      var v = T.round.pick(r, t, P), m = roundWrong(r, v.n, P.place || 10, v.ans);
      v.wrong = m.w; v.why = m.why;
      return drawTruth(r, P, v);
    },
    build: function (v, P) {
      var p = P.place || 10, base = T.round.build(v, Object.assign({}, P, { noline: 1 }));
      if (asks(P)) {
        var q = fmt(v.n) + ' rounded to the nearest ' + fmt(p) + ' is ';
        return askForm(P, v, Object.assign({}, base, { picture: '', focus: fmt(v.n) }), q + fmt(v.truth ? v.ans : v.wrong), base.steps, q + fmt(v.ans), v.why);
      }
      return {
        story: 'Tiny says ' + fmt(v.n) + ' rounded to the nearest ' + fmt(p) + ' is ' + fmt(v.wrong) + '.',
        prompt: 'Tiny is wrong. Round ' + fmt(v.n) + ' to the nearest ' + fmt(p) + '.', picture: '', focus: fmt(v.n),
        ans: [fmt(v.ans)], steps: [tinyStep(fmt(v.wrong))].concat(base.steps),
        mistake: said(fmt(v.wrong), v.why), meta: Object.assign({ wrong: v.wrong }, base.meta)
      };
    },
    demo: [
      { label: 'G3, nearest 100 (rounded to the nearest 10)', params: { grade: 'G3', place: 100 }, values: { n: 523, ans: 500, wrong: 520, why: 'rounded to the nearest 10, not 100.' }, src: 'Grade 3 · Round to the nearest 100 · We Do 5: "Dhiyab says 523 rounded to the nearest 100 is 520." (exact)' },
      { label: 'G4, nearest 1,000 (kept the other digits)', params: { grade: 'G4', place: 1000 }, values: { n: 4725, ans: 5000, wrong: 5025, why: 'kept the other digits; a multiple of 1,000 ends in 000.' }, src: 'Grade 4 · Round to the nearest 10, 100 or 1,000 · We Do 4: "Fatima says 4,725 rounds to 5,025 (nearest 1,000)." (exact)' },
      { label: 'G4, nearest 10,000 (rounded the wrong way)', params: { grade: 'G4', place: 10000 }, values: { n: 24555, ans: 20000, wrong: 30000, why: 'rounded the wrong way.' }, src: 'Grade 4 · Round within 100,000 · You Do 7: "Esraa says: 24,555 rounds to 30,000 (nearest 10,000)." (exact)' }]
  });

  // ------------------------------------------------------------ 5. number line (the number at the arrow)
  function nlWrong(r, v) {
    var val = v.a + v.at * v.step;
    if (v.a > 0) return { w: v.at * v.step, why: 'counted from 0, not from ' + fmt(v.a) + '.' };
    if (v.step > 1) return { w: v.a + v.at, why: 'counted each jump as 1, not ' + fmt(v.step) + '.' };
    return { w: val - 1, why: 'counted the jumps from 1, not 0.' };
  }
  Regen.register('tiny_numberline', {
    label: "Find the mistake: the number at the arrow", grades: T.numberline.grades, defaults: T.numberline.defaults,
    tiers: function (P) { return T.numberline.tiers(P); },
    pick: function (r, t, P) { var v = T.numberline.pick(r, t, P), m = nlWrong(r, v); v.wrong = m.w; v.why = m.why; return drawTruth(r, P, v); },
    build: function (v, P) {
      var base = T.numberline.build(v, P);
      if (asks(P)) return askForm(P, v, base, 'the arrow points to ' + fmt(v.truth ? v.a + v.at * v.step : v.wrong), base.steps, 'the arrow points to ' + base.ans[0], v.why);
      return {
        story: 'Tiny says the arrow points to ' + fmt(v.wrong) + '.', prompt: 'Tiny is wrong. What number is the arrow pointing to?',
        picture: base.picture, ans: base.ans, steps: [tinyStep(fmt(v.wrong))].concat(base.steps),
        mistake: said(fmt(v.wrong), v.why), meta: Object.assign({ wrong: v.wrong }, base.meta)
      };
    },
    demo: [
      { label: 'K, 0 to 10', params: { grade: 'K', tier: 1 }, values: { a: 0, step: 1, count: 10, labels: [0, 5, 10], at: 9, wrong: 8, why: 'counted the jumps from 1, not 0.' }, src: 'KG · Use a number line to 20 · We Do 5: "Khadija says the arrow points to 7." (modeled: Khadija counted from 1)' },
      { label: 'G1, the line starts at 40', params: { grade: 'G1', tier: 3 }, values: { a: 40, step: 1, count: 10, labels: [0, 10], at: 3, wrong: 3, why: 'counted from 0, not from 40.' }, src: 'Grade 1 · 10s on the number line to 100 · We Do 4: "Laith says: The arrow is on 50." (modeled: Laith did not start at the first number)' },
      { label: 'G1, jumps of 10 read as 1s', params: { grade: 'G1' }, values: { a: 0, step: 10, count: 10, labels: [0, 10], at: 6, wrong: 6, why: 'counted each jump as 1, not 10.' }, src: 'Grade 1 · 10s and 1s on the number line to 100 · You Do 9 (modeled)' },
      { label: 'G4, 0 to 1,000,000', params: { grade: 'G4', tier: 14 }, values: { a: 0, step: 100000, count: 10, labels: [0, 10], at: 6, wrong: 6, why: 'counted each jump as 1, not 100,000.' }, src: 'Grade 4 · Number line to 1,000,000 · We Do 4: "Eman says: The arrow points to 750,000." (modeled: the arrow is at 600,000)' }]
  });

  // ------------------------------------------------------------ 6. compare (Tiny looks at the wrong digits)
  // the two numbers, big, with an empty circle between them for the sign (an SVG, so it scales to the card);
  // 64 high: the circle's outline (to 61.3) and a comma (to 58.8) are the lowest ink
  function pair(a, b) {
    var A = fmt(a), B = fmt(b), cw = 25, wa = A.length * cw, wb = B.length * cw, g = 90, W = wa + wb + g + 8;
    return K.svgWrap(W, 64, '<text x="' + (4 + wa / 2) + '" y="50" text-anchor="middle" font-size="44" font-weight="700" font-family="Andika,sans-serif">' + A + '</text>' +
      '<circle cx="' + (4 + wa + g / 2) + '" cy="35" r="25" fill="#fff" stroke="#1F4E8C" stroke-width="2.5" stroke-dasharray="6 5"/>' +
      '<text x="' + (4 + wa + g + wb / 2) + '" y="50" text-anchor="middle" font-size="44" font-weight="700" font-family="Andika,sans-serif">' + B + '</text>', 'two numbers to compare');
  }
  Regen.register('tiny_compare', {
    label: "Find the mistake: compare", grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 1, G1: 1, G2: { D: 3, kind: 'lead' }, G3: { D: 3, kind: 'inner' }, G4: { D: 5, kind: 'digits' }, G5: { D: 6, kind: 'digits' } },
    tiers: function () {
      var list = [{ D: 2, kind: 'digits', simple: 1 }, { D: 2, kind: 'lead' }];
      for (var D = 3; D <= 7; D++) { list.push({ D: D, kind: 'digits', simple: 1 }); list.push({ D: D, kind: 'lead' }); list.push({ D: D, kind: 'inner' }); }
      return list;
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 600; tries++) {
        var a, b, sa, sb;
        if (t.kind === 'digits') {
          a = K.randD(r, t.D); b = K.randD(r, t.D - 1); sa = String(a); sb = String(b);
          if (sb[0] <= sa[0]) continue;   // Tiny compares the first digits: the shorter number looks greater
        } else {
          a = K.randD(r, t.D); sa = String(a);
          var j = t.kind === 'lead' ? 0 : ri(r, 1, t.D - 2);
          sb = sa.slice(0, j) + String(K.randD(r, t.D)).slice(j); b = Number(sb);
          if (t.kind === 'lead' && sb[0] === '0') continue;
          if (sb[j] === sa[j]) continue;
          var L = t.D - 1;   // Tiny compares the ones: they must point the other way
          if (sa[L] === sb[L] || (sa[j] > sb[j]) === (sa[L] > sb[L])) continue;
        }
        if (r() < 0.5) { var x = a; a = b; b = x; }
        return drawTruth(r, P, { a: a, b: b, kind: t.kind });
      }
      throw new Error('tiny_compare');
    },
    build: function (v, P) {
      var sa = String(v.a), sb = String(v.b), sym = v.a > v.b ? '>' : '<', wrong = sym === '>' ? '<' : '>', steps = [], da, db, why;
      if (v.kind === 'digits') { da = sa[0]; db = sb[0]; why = 'compared the first digits, not the number of digits.'; }
      else { da = sa[sa.length - 1]; db = sb[sb.length - 1]; why = 'compared the ones, not the biggest place.'; }
      var tiny = fmt(v.a) + ' ' + wrong + ' ' + fmt(v.b);
      steps.push(tinyStep(tiny));
      if (sa.length !== sb.length) steps.push(lead('Count the digits.', sa.length + (sa.length === 1 ? ' digit' : ' digits') + ' and ' + sb.length + (sb.length === 1 ? ' digit' : ' digits'), 'More digits means a greater number.'));
      else {
        var j = 0; while (sa[j] === sb[j]) j++;
        var k = sa.length - 1 - j;
        steps.push(lead('Start with the biggest place.', 'not the ones', 'The ones come last.'));
        if (j > 0) steps.push(lead('The same ' + PLACE.slice(k + 1, sa.length).reverse().join(', ') + '.', 'look further', 'These are the same, so we look at the next place.'));
        steps.push(lead('Compare the ' + PLACE[k] + '.', sa[j] + ' and ' + sb[j], (sa[j] > sb[j] ? sa[j] + ' is greater than ' + sb[j] : sa[j] + ' is less than ' + sb[j]) + '.'));
      }
      steps.push(lead('Write the sign.', fmt(v.a) + ' ' + sym + ' ' + fmt(v.b), fmt(v.a) + (sym === '>' ? ' is greater than ' : ' is less than ') + fmt(v.b) + '.'));
      if (asks(P)) {
        // a right claim gives a true reason: the place that decides (7,489 < 74,890 because 74,890 has more digits)
        var good = fmt(v.a) + ' ' + sym + ' ' + fmt(v.b), j2 = 0;
        if (sa.length === sb.length) { while (sa[j2] === sb[j2]) j2++; good += ' because ' + sa[j2] + ' ' + sym + ' ' + sb[j2]; }
        else good += ' because ' + fmt(Math.max(v.a, v.b)) + ' has more digits';
        return askForm(P, v, { picture: pair(v.a, v.b), meta: { a: v.a, b: v.b, max: Math.max(v.a, v.b), kind: v.kind } },
          v.truth ? good : tiny + ' because ' + da + ' ' + wrong + ' ' + db, steps.slice(1), good.split(' because ')[0], why);
      }
      return {
        story: 'Tiny says ' + tiny + ' because ' + da + ' ' + wrong + ' ' + db + '.', prompt: 'Tiny is wrong. Compare ' + fmt(v.a) + ' and ' + fmt(v.b) + '. Write <, > or =.',
        picture: pair(v.a, v.b), ans: [sym], steps: steps,
        mistake: said(tiny, why), meta: { a: v.a, b: v.b, max: Math.max(v.a, v.b), kind: v.kind }
      };
    },
    demo: [
      { label: 'K, 19 and 20', params: { grade: 'K' }, values: { a: 19, b: 20, kind: 'lead' }, src: 'KG · 20, 30, 40 and 50 · We Do 5: "Hamad says: 19 is greater than 20, because 9 is greater than 0." (exact)' },
      { label: 'G1, 18 and 81', params: { grade: 'G1' }, values: { a: 18, b: 81, kind: 'lead' }, src: 'Grade 1 · Compare numbers · I Do 2: "Wafa says: 18 is greater than 81, because 8 ones is more than 1 one." (exact)' },
      { label: 'G4, 8,489 and 74,890', params: { grade: 'G4' }, values: { a: 8489, b: 74890, kind: 'digits' }, src: 'Grade 4 · Compare and order numbers to 1,000,000 · We Do 5: "Dana says: 7,489 > 74,890 because 7 > 4." (modeled: Dana compares the first digits)' },
      { label: 'G5, 73,421 and 132,812', params: { grade: 'G5' }, values: { a: 73421, b: 132812, kind: 'digits' }, src: 'Grade 5 · Compare and order any integers · I Do 1: "Laith says: 73,421 > 132,812 because 7 > 1." (exact)' }]
  });

  // ------------------------------------------------------------ 7. count on or back (Tiny misses a number)
  var CAP = { PK: 20, K: 100, G1: 120, G2: 1000 }, OK = {};
  function unitOf(s) { return s < 10 ? 10 : s < 100 ? 100 : 1000; }
  function crossAt(m, s) { return m % unitOf(s) < s; }
  // params.back: the lesson counts back ("Tiny counts back: 6, 5, 3, 2."), so every level does
  var BACK_TIERS = [{ small: true, back: true, cross: false, simple: 1 }, { small: false, back: true, cross: false, simple: 1 }, { back: true, cross: true }];
  var FORTH_TIERS = [{ small: true, back: false, cross: false, simple: 1 }, { small: false, back: false, cross: false, simple: 1 },
    { back: false, cross: true }, { back: true, cross: false }, { back: true, cross: true }];
  Regen.register('tiny_count', {
    label: "Find the mistake: the missing number", grades: ['PK', 'K', 'G1', 'G2'],
    defaults: { PK: { small: false, back: false, cross: false }, K: { back: false, cross: true }, G1: { back: false, cross: true }, G2: { back: false, cross: true } },
    // counting in 10s or more, a miss at a new hundred has few numbers to choose from, so Same misses inside a hundred
    defaultTier: function (P, list) {
      var want = (P.step || 1) >= 10 ? { small: false, back: false, cross: false } : this.defaults[P.grade];
      for (var i = 0; i < list.length; i++) if (Object.keys(want).every(function (k) { return list[i][k] === want[k]; })) return i;
      return 1;
    },
    tiers: function (P) {
      var key = P.grade + '|' + (P.step || 1) + (P.back ? '|back' : ''), def = Regen.TYPES.tiny_count, COUNT_TIERS = P.back ? BACK_TIERS : FORTH_TIERS;
      if (!OK[key]) OK[key] = COUNT_TIERS.map(function (t) { try { def.pick(K.mulberry(7), t, P); return true; } catch (e) { return false; } });
      return COUNT_TIERS.filter(function (t, i) { return OK[key][i]; });
    },
    pick: function (r, t, P) {
      var s = P.step || 1, cap = Math.max(s * 20, CAP[P.grade]), len = 6;
      for (var tries = 0; tries < 800; tries++) {
        var k0 = t.small ? ri(r, 0, 4) : ri(r, 0, Math.floor(cap / s) - len + 1), seq = [];
        for (var i = 0; i < len; i++) seq.push((k0 + i) * s);
        var top = seq[len - 1];
        if (top > cap) continue;
        if (t.small === true && top >= 10 * s) continue;
        if (t.small === false && top < 10 * s) continue;
        if (t.back) seq.reverse();
        var gap = ri(r, 1, len - 2), m = seq[gap];
        if (crossAt(m, s) !== t.cross) continue;
        var v = drawTruth(r, P, { seq: seq, gap: gap, back: t.back, step: s });
        // a right count shows every number: it goes to a new ten (hundred) inside the count only on a crossing tier
        if (v.truth && !t.cross && seq.slice(1, len - 1).some(function (x) { return crossAt(x, s); })) continue;
        return v;
      }
      throw new Error('tiny_count');
    },
    build: function (v, P) {
      var s = v.step, m = v.seq[v.gap], shown = v.seq.filter(function (x, i) { return i !== v.gap; });
      var a = v.seq[v.gap - 1], b = v.seq[v.gap + 1], cross = crossAt(m, s), sgn = v.back ? '− ' : '+ ';
      var how = s === 1 ? (v.back ? 'counts back' : 'counts on') : 'counts ' + (v.back ? 'back ' : '') + 'in ' + fmt(s) + 's';
      var steps = [
        tinyStep(shown.map(fmt).join(', ')),
        lead('Find the rule.', sgn + fmt(s) + ' each time', 'Look at two numbers next to each other.'),
        lead('Find the big jump.', fmt(a) + ' to ' + fmt(b) + ' is ' + sgn + fmt(2 * s), 'This jump is too big. A number is missing.'),
        lead('Count ' + (v.back ? 'back' : 'on') + ' ' + fmt(s) + ' from ' + fmt(a) + '.', fmt(m), 'The missing number is ' + fmt(m) + '.')];
      if (asks(P)) {
        var all = v.seq.map(fmt).join(', ');
        var cw = v.truth ? [lead('Find the rule.', sgn + fmt(s) + ' each time', 'Look at two numbers next to each other.'),
          lead('Check every jump.', 'all ' + sgn + fmt(s), 'No number is missing.')] : steps.slice(1);
        return askForm(P, v, { story: 'Tiny ' + how + '.', picture: K.track(v.truth ? v.seq : shown), askPrompt: P.ask === 'yesno' ? 'Is Tiny right?' : 'Is Tiny right? True or False?',
          meta: { seq: v.seq, m: m, back: v.back, cross: cross, max: Math.max.apply(null, v.seq) } },
          (v.truth ? v.seq : shown).map(fmt).join(', '), cw, 'the count ' + all, 'missed ' + fmt(m) + '.');
      }
      return {
        story: 'Tiny ' + how + '.', prompt: 'Tiny missed a number. What number did Tiny miss?',
        picture: K.track(shown), ans: [fmt(m)], steps: steps,
        mistake: 'Tiny missed ' + fmt(m) + (cross ? ', where the count goes to a new ' + (unitOf(s) === 10 ? 'ten.' : unitOf(s) === 100 ? 'hundred.' : 'thousand.') : '.'),
        meta: { seq: v.seq, m: m, back: v.back, cross: cross, max: Math.max.apply(null, v.seq) }
      };
    },
    demo: [
      { label: 'PK, 10 to 13', params: { grade: 'PK', step: 1 }, values: { seq: [9, 10, 11, 12, 13, 14], gap: 3, back: false, step: 1 }, src: 'PK4 · Continue patterns beyond 10 · We Do 5: "Eman counts: 10, 11, 13. Fix it." (modeled)' },
      { label: 'K, count back', params: { grade: 'K', step: 1, tier: 3 }, values: { seq: [7, 6, 5, 4, 3, 2], gap: 3, back: true, step: 1 }, src: 'KG · Count backward within 10 · We Do 4: "Majid counts back: 6, 5, 3, 2." (modeled)' },
      { label: 'K, 87 to 92', params: { grade: 'K', step: 1 }, values: { seq: [87, 88, 89, 90, 91, 92], gap: 3, back: false, step: 1 }, src: 'KG · Count from 50 to 100 · We Do 4: "Wafa counts from 87 to 92: 87, 88, 89, 91, 92." (exact)' },
      { label: 'G2, count in 50s', params: { grade: 'G2', step: 50 }, values: { seq: [800, 850, 900, 950, 1000, 1050], gap: 4, back: false, step: 50 }, src: 'Grade 2 · Count in 50s (modeled)' }]
  });
})(typeof window !== 'undefined' ? window : this);
