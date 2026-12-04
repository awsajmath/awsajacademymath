// Independent checker for the MATCHING family (lessons/regen/types/match.js).
// Each solver reads the target from the page (the frame text or the blocks picture), works out the number
// every choice shows, and returns the indexes of every choice that shows the target.
'use strict';

const PLACES = { one: 1, ones: 1, ten: 10, tens: 10, hundred: 100, hundreds: 100, thousand: 1000, thousands: 1000,
  'ten thousand': 10000, 'ten thousands': 10000, 'hundred thousand': 100000, 'hundred thousands': 100000 };

// what number a choice (or a frame) shows: a numeral, an expanded form, place value parts or number words
function kindOf(s) {
  if (/^[\d,]+$/.test(s)) return 'num';
  if (/^[\d,]+( \+ [\d,]+)+$/.test(s)) return 'expanded';
  if (/^\d+ (ten thousands?|hundred thousands?|thousands?|hundreds?|tens?|ones?)\b/.test(s)) return 'parts';
  if (/^[a-z ,-]+$/.test(s)) return 'words';
  return 'other';
}
function valueOf(s, H) {
  const k = kindOf(s);
  if (k === 'num') return H.num(s);
  if (k === 'expanded') return s.split(' + ').reduce((a, x) => a + H.num(x), 0);
  if (k === 'parts') {
    let total = 0, seen = 0;
    for (const m of s.matchAll(/(\d+) (hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?)\b/g)) { total += +m[1] * PLACES[m[2]]; seen++; }
    H.ok(seen === s.split(/,| and /).length, 'match: place value parts read in full');
    return total;
  }
  if (k === 'words') return H.parseWords(s);
  throw new Error('match: cannot read choice ' + s);
}
// the target text on a word card picture: every line of the card, read in order
function card(p, H) {
  H.ok(/aria-label="word card"/.test(p.picture) && !p.frame, 'match: the target is on a word card');
  return H.svgTexts(p.picture).join(' ');
}
function band(n) { const D = String(n).length; return n <= 5 ? 0 : n <= 10 ? 1 : n <= 19 ? 2 : n <= 99 ? 3 : D + 1; }
function zero(n, H) { return String(n).length >= 3 && H.innerZero(n) ? 1 : 0; }

function answer(p, H, n, what, wantKinds) {
  const items = p.choices.items, vals = items.map((s) => valueOf(s, H));
  if (wantKinds) H.ok(items.every((s) => wantKinds.indexOf(kindOf(s)) >= 0), what + ': choices are the asked form');
  const correct = vals.map((v, i) => (v === n ? i : -1)).filter((i) => i >= 0);
  return { answer: correct.map((i) => items[i]), correct, score: [band(n), zero(n, H)] };
}

const solve = {
  match_words(p, H) {
    H.ok(p.prompt === 'Which shows this number in words?' && kindOf(p.frame) === 'num', 'match_words: a numeral to match');
    return answer(p, H, H.num(p.frame), 'match_words', ['words']);
  },
  match_numeral(p, H) {
    const w = card(p, H);
    H.ok(p.prompt === 'Which number is ' + w + '?' && kindOf(w) === 'words', 'match_numeral: the question names the words on the card');
    return answer(p, H, H.parseWords(w), 'match_numeral', ['num']);
  },
  match_parts(p, H) {
    const w = card(p, H);
    H.ok(p.prompt === 'Which number has ' + w + '?' && kindOf(w) === 'parts', 'match_parts: the question names the parts on the card');
    const n = valueOf(w, H);
    // the parts name every place, biggest first, with no place over 9
    const counts = [...w.matchAll(/(\d+) /g)].map((m) => +m[1]);
    H.ok(counts.every((c) => c <= 9) && counts.length === String(n).length, 'match_parts: one count per place');
    return answer(p, H, n, 'match_parts', ['num']);
  },
  match_expanded(p, H) {
    H.ok(p.prompt === 'Which is equal to this number?' && kindOf(p.frame) === 'num', 'match_expanded: a numeral to match');
    const n = H.num(p.frame);
    H.ok(n % 10 !== 0 || String(n).length > 2, 'match_expanded: the number is not its own expanded form');
    return answer(p, H, n, 'match_expanded', ['expanded', 'num']);
  },
  match_ways(p, H) {
    H.ok(p.prompt === 'Which is the same as this number?' && kindOf(p.frame) === 'num', 'match_ways: a numeral to match');
    const n = H.num(p.frame);
    const s = answer(p, H, n, 'match_ways', ['expanded', 'words', 'parts', 'num']);
    H.ok(p.choices.items.every((x) => x !== p.frame), 'match_ways: the number itself is not a choice');
    return s;
  },
  match_blocks(p, H) {
    const n = H.readBlocks(p.picture), words = /Which word matches\?$/.test(p.prompt);
    // the question names only what is drawn
    const drawn = n > 999 ? ['counters'] : ['flats', 'rods', 'cubes'].filter((x, i) => Math.floor(n / Math.pow(10, 2 - i)) % 10);
    H.ok(new RegExp('^Count the ' + drawn.join('(, | and )') + '\\. Which (number is shown|word matches)\\?$').test(p.prompt), 'match_blocks: the question names what to count');
    H.ok(n > 0 && /<svg/.test(p.picture), 'match_blocks: the blocks are drawn');
    return answer(p, H, n, 'match_blocks', [words ? 'words' : 'num']);
  }
};

const PARAMS = {
  match_words: [{}], match_numeral: [{}], match_parts: [{}], match_expanded: [{}], match_ways: [{}],
  match_blocks: [{}, { as: 'words' }]
};

// the demo entries: each lesson problem (Original) is built and solved, and its source is named
function extra(H, R) {
  for (const t of Object.keys(solve)) {
    const def = R.TYPES[t];
    H.ok(Array.isArray(def.demo) && def.demo.length >= 2, t + ': demo entries');
    for (const d of def.demo || []) {
      const p = R.build(t, d.params, d.values), s = solve[t](p, H);
      H.ok(s.correct.length === 1 && s.correct[0] === p.choices.right, t + ': demo Original has one right choice');
      H.ok(p.choices.items.length >= 3 && new Set(p.choices.items).size === p.choices.items.length, t + ': demo choices all different');
      H.ok(/Grade|KG/.test(d.src), t + ': demo names its lesson');
      if (d.params.tier != null) {  // the demo's tier makes numbers of the lesson number's size and kind (a 0 inside or not)
        const q = R.generate(t, d.params, 'same', 1), m = q.meta.n, n = d.values.n;
        H.ok(band(m) === band(n) && zero(m, H) === zero(n, H), t + ': demo tier fits its number (' + n + ')');
      }
    }
  }
}

module.exports = { solve, PARAMS, extra };
