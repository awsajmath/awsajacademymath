// Checker for the find-the-mistake family (tiny_* types) (lessons/regen/types/tiny.js), run by lessons/regen/regen_test.js.
// Every answer is worked out from the student-facing text and picture only (never p.values or p.meta),
// and each solver also checks that Tiny's shown answer really is wrong.
'use strict';

function readLine(svg, H) {
  const ticks = [...svg.matchAll(/<line x1="([\d.]+)" y1="(\d+(?:\.\d+)?)" x2="\1" y2="([\d.]+)" stroke="#222"/g)].map((m) => +m[1]);
  const labels = [...svg.matchAll(/<text x="([\d.]+)"[^>]*>([\d,]+)<\/text>/g)].map((m) => ({ x: +m[1], v: H.num(m[2]) }));
  const ax = +/<line x1="([\d.]+)" y1="8"/.exec(svg)[1];
  const l0 = labels[0], l1 = labels[labels.length - 1];
  const val = Math.round(l0.v + (ax - l0.x) * (l1.v - l0.v) / (l1.x - l0.x));
  H.ok(ticks.some((x) => Math.abs(x - ax) < 0.01), 'tiny_numberline: the arrow points at a tick mark');
  const intervals = ticks.length - 1, step = (l1.v - l0.v) / intervals;
  return { val, labels, step, intervals, l0, l1 };
}
// what Tiny says, as one sentence: "Tiny says 1 more than 5 is 4." (the choice form has Tiny says: and the claim as its own line)
// the ask form quotes the claim: Tiny says: "1 more than 5 is 4." -> Tiny says 1 more than 5 is 4.
function quoted(p) { return p.choices && /^Tiny says: \u201c.*\u201d$/.test(p.story); }
function claimText(p) { if (!quoted(p)) return p.story; const c = p.story.slice(12, -1); return 'Tiny says ' + c.charAt(0).toLowerCase() + c.slice(1); }
function shownWrong(p, re, H, what) {
  const m = re.exec(claimText(p));
  H.ok(!!m, what + ': the story shows what Tiny says');
  return m ? m : null;
}
const cmp = { '<': (a, b) => a < b, '>': (a, b) => a > b };
// params.ask (the lesson's own question): Tiny's claim, then True or False? (A True, B False) or Is Tiny right? (A Yes,
// B No). The solver works out on its own whether the claim is right; the score is the same as the written form's.
function ask(p, H, what, truth, score) {
  const yn = p.prompt === 'Is Tiny right?', tf = p.prompt === 'True or False?' || p.prompt === 'Is Tiny right? True or False?';
  H.ok(yn || tf, what + ': the question is True or False? or Is Tiny right?');
  H.ok(JSON.stringify(p.choices.items) === JSON.stringify(yn ? ['Yes', 'No'] : ['True', 'False']), what + ': choices are ' + (yn ? 'Yes, No' : 'True, False') + ' (in that order)');
  H.ok(quoted(p) ? /\.\u201d$/.test(p.story) && !p.frame : !p.frame, what + ': Tiny says: "the claim" (or the count in the picture), no answer boxes');
  H.ok(!!p.key.mistake && p.key.mistake.length > 10, what + ': the key names the mistake');
  const right = truth ? 0 : 1;
  return { answer: [['A', 'B'][right]], correct: [right], score };
}

const solve = {
  tiny_moreless(p, H) {
    if (p.choices) {
      const t = shownWrong(p, /^Tiny says ([\d,]+) (more|less) than ([\d,]+) is ([\d,]+)\.$/, H, 'tiny_moreless');
      const d = H.num(t[1]), n = H.num(t[3]), a = t[2] === 'more' ? n + d : n - d, dig = Math.floor(n / d) % 10, cross = t[2] === 'more' ? dig === 9 : dig === 0;
      if (p.picture) H.ok(H.readBlocks(p.picture) === n, 'tiny_moreless: picture shows the start number');
      return ask(p, H, 'tiny_moreless', H.num(t[4]) === a, [H.digits(n), cross ? 1 : 0, p.picture ? 0 : 1, n]);
    }
    const m = /^Tiny is wrong\. What is ([\d,]+) (more|less) than ([\d,]+)\?$/.exec(p.prompt);
    const d = H.num(m[1]), n = H.num(m[3]), a = m[2] === 'more' ? n + d : n - d;
    const t = shownWrong(p, /^Tiny says ([\d,]+) (more|less) than ([\d,]+) is ([\d,]+)\.$/, H, 'tiny_moreless');
    H.ok(t && H.num(t[1]) === d && t[2] === m[2] && H.num(t[3]) === n, 'tiny_moreless: Tiny and the question ask the same thing');
    H.ok(t && H.num(t[4]) !== a, 'tiny_moreless: Tiny is really wrong');
    if (p.picture) H.ok(H.readBlocks(p.picture) === n, 'tiny_moreless: picture shows the start number');
    const dig = Math.floor(n / d) % 10, cross = m[2] === 'more' ? dig === 9 : dig === 0;
    return { answer: [H.fmt(a)], score: [H.digits(n), cross ? 1 : 0, p.picture ? 0 : 1, n] };
  },
  tiny_tensones(p, H) {
    if (p.choices) {
      const n = H.readBlocks(p.picture), t = shownWrong(p, /^Tiny says this shows ([\d,]+)\.$/, H, 'tiny_tensones');
      return ask(p, H, 'tiny_tensones', !!t && H.num(t[1]) === n, [H.digits(n), H.innerZero(n) ? 1 : 0, n]);
    }
    H.ok(p.prompt === 'Tiny is wrong. Write the number shown.', 'tiny_tensones: the question');
    const n = H.readBlocks(p.picture);
    const t = shownWrong(p, /^Tiny says this shows ([\d,]+)\.$/, H, 'tiny_tensones');
    H.ok(t && H.num(t[1]) !== n, 'tiny_tensones: Tiny is really wrong');
    return { answer: [H.fmt(n)], score: [H.digits(n), H.innerZero(n) ? 1 : 0, n] };
  },
  tiny_partition(p, H) {
    if (p.choices) {
      // a partition is right when its parts make the whole (56 = 40 + 16 too); flex: tens part not the number's tens
      const t = shownWrong(p, /^Tiny says ([\d,]+) = (.+)\.$/, H, 'tiny_partition'), n = H.num(t[1]), terms = t[2].split(' + ').map(H.num);
      if (p.picture) H.ok(H.readBlocks(p.picture) === n, 'tiny_partition: picture shows the number');
      const flex = terms.length === 2 && terms[0] % 10 === 0 && terms[0] !== n - n % 10 ? 1 : 0;
      const kind = flex || H.innerZero(Math.floor(n / 10)) ? 1 : 0;
      return ask(p, H, 'tiny_partition', terms.reduce((a, b) => a + b, 0) === n, [H.digits(n), kind, n]);
    }
    const f = /^([\d,]+) = (.+)$/.exec(p.frame), n = H.num(f[1]), terms = f[2].split(' + ');
    const t = shownWrong(p, /^Tiny says ([\d,]+) = (.+)\.$/, H, 'tiny_partition');
    if (t) {
      H.ok(H.num(t[1]) === n, 'tiny_partition: Tiny breaks apart the same number');
      H.ok(t[2].split(' + ').reduce((s, x) => s + H.num(x), 0) !== n, 'tiny_partition: Tiny is really wrong');
    }
    if (p.picture) H.ok(H.readBlocks(p.picture) === n, 'tiny_partition: picture shows the number');
    const s = String(n), parts = [];
    for (let i = 0; i < s.length; i++) if (s[i] !== '0') parts.push(Number(s[i]) * Math.pow(10, s.length - 1 - i));
    const holes = terms.map((x, i) => (x === '?' ? i : -1)).filter((i) => i >= 0);
    let answer, flex = 0;
    if (holes.length === 1 && terms.length === 2 && H.num(terms[0]) % 10 === 0 && terms[1] === '?') {
      // 56 = 40 + ?  (or 43 = ? + 3 below)
      answer = [H.fmt(n - H.num(terms[0]))]; flex = 1;
    } else {
      H.ok(terms.length === parts.length, 'tiny_partition: one term per place value part');
      terms.forEach((x, i) => { if (x !== '?') H.ok(H.num(x) === parts[i], 'tiny_partition: the given parts are right'); });
      answer = holes.map((i) => H.fmt(parts[i]));
    }
    const kind = flex || H.innerZero(Math.floor(n / 10)) ? 1 : 0;
    return { answer, score: [H.digits(n), kind, n] };
  },
  tiny_round(p, H) {
    if (p.choices) {
      const t = shownWrong(p, /^Tiny says ([\d,]+) rounded to the nearest ([\d,]+) is ([\d,]+)\.$/, H, 'tiny_round');
      const n = H.num(t[1]), place = H.num(t[2]), below = n % place, down = n - below, a = below * 2 >= place ? down + place : down;
      const dd = Math.floor(below / (place / 10));
      const kind = dd === 5 && Math.floor(n / place) % 10 !== 9 ? 1 : (a !== down && Math.floor(n / place) % 10 === 9 ? 2 : 0);
      return ask(p, H, 'tiny_round', H.num(t[3]) === a, [H.digits(n), kind]);
    }
    const m = /^Tiny is wrong\. Round ([\d,]+) to the nearest ([\d,]+)\.$/.exec(p.prompt), n = H.num(m[1]), place = H.num(m[2]);
    const below = n % place, down = n - below, a = below * 2 >= place ? down + place : down;
    const t = shownWrong(p, /^Tiny says ([\d,]+) rounded to the nearest ([\d,]+) is ([\d,]+)\.$/, H, 'tiny_round');
    H.ok(t && H.num(t[1]) === n && H.num(t[2]) === place, 'tiny_round: Tiny and the question ask the same thing');
    H.ok(t && H.num(t[3]) !== a, 'tiny_round: Tiny is really wrong');
    const dd = Math.floor(below / (place / 10));
    const kind = dd === 5 && Math.floor(n / place) % 10 !== 9 ? 1 : (a !== down && Math.floor(n / place) % 10 === 9 ? 2 : 0);
    return { answer: [H.fmt(a)], score: [H.digits(n), kind] };
  },
  tiny_numberline(p, H) {
    const L = readLine(p.picture, H);
    const t = shownWrong(p, /^Tiny says the arrow points to ([\d,]+)\.$/, H, 'tiny_numberline');
    if (p.choices) return ask(p, H, 'tiny_numberline', !!t && H.num(t[1]) === L.val, [H.digits(L.l1.v), -L.labels.length, /^10*$/.test(String(L.step)) ? 0 : 1, L.l0.v > 0 ? 1 : 0, L.intervals]);
    H.ok(t && H.num(t[1]) !== L.val, 'tiny_numberline: Tiny is really wrong');
    return { answer: [H.fmt(L.val)], score: [H.digits(L.l1.v), -L.labels.length, /^10*$/.test(String(L.step)) ? 0 : 1, L.l0.v > 0 ? 1 : 0, L.intervals] };
  },
  tiny_compare(p, H) {
    const f = H.svgTexts(p.picture), a = H.num(f[0]), b = H.num(f[1]);
    H.ok(f.length === 2 && (p.choices || !p.frame), 'tiny_compare: the picture shows the two numbers, and nothing else');
    if (p.choices) {
      const sym = a > b ? '>' : '<', sa = String(a), sb = String(b);
      const t = shownWrong(p, /^Tiny says ([\d,]+) ([<>]) ([\d,]+) because (?:(\d) ([<>]) (\d)|([\d,]+) has more digits)\.$/, H, 'tiny_compare');
      H.ok(H.num(t[1]) === a && H.num(t[3]) === b, 'tiny_compare: Tiny compares the numbers drawn');
      // the reason is a true fact that points the same way as the claim
      if (t[4]) H.ok(t[5] === t[2] && cmp[t[5]](+t[4], +t[6]), 'tiny_compare: Tiny\'s reason is a true digit fact');
      else H.ok(H.num(t[7]) === Math.max(a, b) && sa.length !== sb.length && t[2] === sym, 'tiny_compare: the number with more digits is the greater');
      let pre = 0; if (sa.length === sb.length) while (sa[pre] === sb[pre]) pre++;
      return ask(p, H, 'tiny_compare', t[2] === sym, [Math.max(H.digits(a), H.digits(b)), sa.length === sb.length ? 1 : 0, pre]);
    }
    H.ok(p.prompt === 'Tiny is wrong. Compare ' + f[0] + ' and ' + f[1] + '. Write <, > or =.', 'tiny_compare: the question names the numbers drawn');
    const sym = a > b ? '>' : a < b ? '<' : '=';
    const t = shownWrong(p, /^Tiny says ([\d,]+) ([<>]) ([\d,]+) because (\d) ([<>]) (\d)\.$/, H, 'tiny_compare');
    if (t) {
      H.ok(H.num(t[1]) === a && H.num(t[3]) === b, 'tiny_compare: Tiny compares the same numbers');
      H.ok(t[2] !== sym, 'tiny_compare: Tiny is really wrong');
      H.ok(t[5] === t[2] && cmp[t[5]](+t[4], +t[6]), 'tiny_compare: Tiny\'s reason is a true digit fact');
    }
    const sa = String(a), sb = String(b);
    let pre = 0; if (sa.length === sb.length) while (sa[pre] === sb[pre]) pre++;
    return { answer: [sym], score: [Math.max(H.digits(a), H.digits(b)), sa.length === sb.length ? 1 : 0, pre] };
  },
  tiny_count(p, H) {
    const cells = H.svgTexts(p.picture).map(H.num);
    const sm = /in ([\d,]+)s\.$/.exec(p.story), step = sm ? H.num(sm[1]) : 1, back = /back/.test(p.story);
    H.ok(/^Tiny counts (on|back|in [\d,]+s|back in [\d,]+s)\.$/.test(p.story), 'tiny_count: the story says how Tiny counts');
    const dir = back ? -1 : 1, gaps = [];
    for (let i = 1; i < cells.length; i++) {
      const d = (cells[i] - cells[i - 1]) * dir;
      if (d === 2 * step) gaps.push(i); else H.ok(d === step, 'tiny_count: the other jumps follow the rule');
    }
    const U0 = step < 10 ? 10 : step < 100 ? 100 : 1000;
    if (p.choices && !gaps.length) {   // a right count: every number is there (it goes to a new ten inside the count, or not)
      const cr = cells.slice(1, -1).some((x) => x % U0 < step) ? 1 : 0;
      return ask(p, H, 'tiny_count', true, [back ? 1 : 0, cr, Math.max(...cells) >= 10 * step ? 1 : 0]);
    }
    H.ok(gaps.length === 1, 'tiny_count: Tiny missed exactly one number');
    const m = cells[gaps[0] - 1] + dir * step;
    const U = step < 10 ? 10 : step < 100 ? 100 : 1000, cross = m % U < step ? 1 : 0;
    if (p.choices) return ask(p, H, 'tiny_count', false, [back ? 1 : 0, cross, Math.max(...cells, m) >= 10 * step ? 1 : 0]);
    return { answer: [H.fmt(m)], score: [back ? 1 : 0, cross, Math.max(...cells) >= 10 * step ? 1 : 0] };
  }
};

const PARAMS = {
  tiny_moreless: [{ delta: 1, dir: 'more' }, { delta: 1, dir: 'less' }, { delta: 10, dir: 'more' }, { delta: 10, dir: 'less' }, { delta: 100, dir: 'more' },
    { delta: 100, dir: 'less' }, { delta: 1000, dir: 'more' }, { delta: 10000, dir: 'less' }, { delta: 100000, dir: 'more' }],
  tiny_tensones: [{}], tiny_partition: [{}], tiny_numberline: [{}], tiny_compare: [{}],
  tiny_round: [{ place: 10 }, { place: 100 }, { place: 1000 }, { place: 10000 }, { place: 100000 }],
  tiny_count: [{ step: 1 }, { step: 2 }, { step: 3 }, { step: 5 }, { step: 10 }, { step: 50 }, { step: 100 }]
};
// the lesson's own question (params.ask): True or False, and Is Tiny right? Yes / No
PARAMS.tiny_moreless.push({ delta: 1, dir: 'more', ask: 'tf' }, { delta: 1, dir: 'less', ask: 'yesno' }, { delta: 100, dir: 'less', ask: 'tf' }, { delta: 10, dir: 'more', ask: 'yesno' });
PARAMS.tiny_tensones.push({ ask: 'tf' }, { ask: 'yesno' });
PARAMS.tiny_partition.push({ ask: 'tf' }, { ask: 'yesno' });
PARAMS.tiny_numberline.push({ ask: 'tf' }, { ask: 'yesno' });
PARAMS.tiny_compare.push({ ask: 'tf' }, { ask: 'yesno' });
PARAMS.tiny_round.push({ place: 10, ask: 'tf' }, { place: 100, ask: 'yesno' }, { place: 1000, ask: 'tf' });
PARAMS.tiny_count.push({ step: 1, ask: 'tf' }, { step: 1, ask: 'yesno' }, { step: 10, ask: 'tf' });

// demo entries: each one builds, its own numbers make Tiny wrong, and the solver agrees with the key
function extra(H, R) {
  // the lesson's own question (params.ask): Tiny is right about half the time, at every tier
  for (const t of Object.keys(PARAMS)) for (const pr of PARAMS[t].filter((x) => x.ask)) for (const g of R.TYPES[t].grades) {
    const P = Object.assign({ grade: g }, pr);
    R.tiers(t, P).forEach((tier, i) => {
      let rights = 0;
      for (let s = 1; s <= 60; s++) if (R.generate(t, Object.assign({ tier: i }, P), 'same', s).choices.right === 0) rights++;
      H.ok(rights >= 15 && rights <= 45, t + ' ' + g + ' ' + JSON.stringify(pr) + ' tier ' + i + ': Tiny right and wrong mixed about evenly');
    });
  }
  for (const t of Object.keys(PARAMS)) {
    const demo = R.TYPES[t].demo || [];
    H.ok(demo.length >= 2, t + ': has demo entries from real lesson problems');
    for (const d of demo) {
      const p = R.build(t, d.params, d.values), s = solve[t](p, H);
      H.ok(JSON.stringify(s.answer) === JSON.stringify(p.answer.split(p.answerParts.length > 1 ? ', ' : '\u0000')), t + ' demo ' + d.label + ': answer is correct');
      H.ok(!!d.src, t + ' demo: names its lesson');
    }
  }
}

// The problem names its find-the-mistake character with a local name (regen.js nameMistakes); the solvers read the
// text with that name written "Tiny" again, after checking the name is one of the 36 and is used all through.
const NAMES = require('../regen.js').kit.MISTAKE_NAMES;
function canon(p, H, t) {
  const all = JSON.stringify(p);
  H.ok(!/\bTiny\b/.test(all), t + ': no "Tiny" left in the problem');
  const used = NAMES.filter((n) => new RegExp('\\b' + n + '\\b').test(all));
  H.ok(used.length === 1, t + ': one local name all through the problem (' + used.join(', ') + ')');
  if (used.length !== 1) return p;
  const rx = new RegExp('\\b' + used[0] + '\\b', 'g');
  return JSON.parse(all, (k, v) => (typeof v === 'string' ? v.replace(rx, 'Tiny') : v));
}
Object.keys(solve).forEach((t) => { const f = solve[t]; solve[t] = function (p, H, ...rest) { return f.call(this, canon(p, H, t), H, ...rest); }; });
module.exports = { solve, PARAMS, extra };
