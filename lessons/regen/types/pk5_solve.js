// Independent solvers for lessons/regen/types/pk5.js (fingers, draw to compare, draw for a set). Each counts what the
// pictures draw: the things (data-thing="1") in <g data-part="things|given|drawn">, the fingers up (data-finger="1")
// in <g data-part="hands">; a drawing (meta.check 'teacher') is read from its key picture.
'use strict';

function part(svg, name) {
  const start = svg.indexOf('<g data-part="' + name + '"');
  if (start < 0) return null;
  const i = svg.indexOf('>', start) + 1;
  let depth = 1, m;
  const re = /<g[\s>]|<\/g>/g;
  re.lastIndex = i;
  while ((m = re.exec(svg))) {
    if (m[0] === '</g>') { depth--; if (!depth) return svg.slice(i, m.index); } else depth++;
  }
  return null;
}
const cnt = (svg, attr) => (svg == null ? -1 : (svg.match(new RegExp('data-' + attr + '="1"', 'g')) || []).length);
const pl = (n, one, many) => (n === 1 ? one : many);

module.exports = {
  solve: {
    pk_fingers(p, H) {
      const pr = p.prompt;
      if (p.meta && p.meta.check === 'teacher') {
        const m = /^(?:Look at the (\w+)\. Show how many on your fingers|Show how many (\w+) on your fingers|Count the (\w+)\. Show the number on your fingers|Count the (\w+)\. Show me on your fingers|How many (\w+)\? Show me on your fingers|Show the number on your fingers|Show how many (\w+)\. Do not count|How many (\w+)\? Do not count|How many\? Do not count)\.$/.exec(pr);
        H.ok(!!m, 'pk_fingers: the question');
        const n = cnt(part(p.picture, 'things'), 'thing'), key = p.meta.keyPicture;
        H.ok(n >= 1 && n <= 10, 'pk_fingers: 1 to 10 things to count');
        H.ok(cnt(p.picture, 'finger') === 0 && cnt(part(key, 'things'), 'thing') === n, 'pk_fingers: no hands on the page; the key shows the same things');
        H.ok(cnt(part(key, 'hands'), 'finger') + cnt(part(key, 'hands'), 'fold') === (n > 5 ? 10 : 5), 'pk_fingers: every hand has 5 fingers, up or folded');
        H.ok(cnt(part(key, 'hands'), 'finger') === n, 'pk_fingers: the key hands hold up ' + n + ' fingers');
        if (/Do not count/.test(pr)) {
          const w = (m && (m[7] || m[8])) || 'dots';
          return { answer: [], key: 'There ' + pl(n, 'is ', 'are ') + n + ' ' + (n === 1 ? w.replace(/s$/, '') : w) + ': say ' + n + ' or show ' + n + ' ' + pl(n, 'finger', 'fingers'), score: [n] };
        }
        return { answer: [], key: n + ' ' + pl(n, 'finger', 'fingers') + ' up' + (n > 5 ? ': 5 on one hand and ' + (n - 5) + ' on the other' : ''), score: [n] };
      }
      const f = cnt(part(p.picture, 'hands'), 'finger');
      H.ok(f >= 1 && f <= 10, 'pk_fingers: 1 to 10 fingers up');
      // every hand has 5 fingers: each finger is up or folded (the thumb folded is one more piece)
      const hands = (p.picture.match(/<g transform="translate\([^)]*\)(?: scale\(-1 1\))?">/g) || []).length;
      H.ok(hands === (f > 5 ? 2 : 1) && f + cnt(part(p.picture, 'hands'), 'fold') === hands * 5, 'pk_fingers: 1 hand to 5, 2 hands past 5; 5 fingers on each, up or folded');
      let want = f;
      const fold = /^Show me (\d+) fingers\. Fold 1 down\. How many now\? Circle the number\.$/.exec(pr);
      if (fold) { H.ok(+fold[1] === f, 'pk_fingers: the hands show the fingers in the words'); want = f - 1; }
      else H.ok(/^(?:Count the fingers\.(?: Circle the number\.| How many\?)?|Count all the fingers\. Circle the number\.|How many fingers\? Circle the number\.)$/.test(pr), 'pk_fingers: the question');
      if (p.choices) {
        const correct = p.choices.items.map((x, i) => (+x === want ? i : -1)).filter((i) => i >= 0);
        return { answer: [String(want)], correct, score: [f] };
      }
      return { answer: [String(want)], score: [f] };
    },

    pk_lunch(p, H) {
      // each box: <g data-set="i"> ... the things inside, <g data-item="kind">
      const boxes = [];
      for (let i = 0; i < 4; i++) {
        const g = part(p.picture.replace('<g data-set="' + i + '"', '<g data-part="box' + i + '"'), 'box' + i);
        if (g == null) break;
        boxes.push([...g.matchAll(/data-item="(\w+)"/g)].map((m) => m[1]));
      }
      const SET = ['sandwich', 'apple', 'drink'];
      const isSet = (b) => b.length === 3 && SET.every((x) => b.filter((y) => y === x).length === 1);
      H.ok(boxes.length >= 1 && boxes.every((b) => b.length >= 2 && b.length <= 3), 'pk_lunch: lunch boxes with 2 or 3 things');
      H.ok(p.story === 'A lunch set has a sandwich, an apple and a drink.', 'pk_lunch: the words say what a set is');
      if (/^Is this a lunch set\? Circle Yes or No\.$/.test(p.prompt)) {
        H.ok(boxes.length === 1, 'pk_lunch: one lunch box');
        const want = isSet(boxes[0]) ? 'Yes' : 'No';
        return { answer: [want], correct: p.choices.items.map((x, i) => (x === want ? i : -1)).filter((i) => i >= 0), score: [1, 0] };
      }
      H.ok(p.prompt === 'Circle the lunch box that is a set.' && boxes.length === p.choices.items.length, 'pk_lunch: the question; one name for each box');
      const correct = boxes.map((b, i) => (isSet(b) ? i : -1)).filter((i) => i >= 0);
      const kinds = boxes.filter((b) => !isSet(b)).map((b) => (b.length === 2 ? 0 : b.some((x) => SET.indexOf(x) < 0) ? 1 : 2));
      return { answer: [p.choices.items[correct[0]]], correct, score: [boxes.length, Math.max.apply(null, kinds)] };
    },

    pk_pattern(p, H) {
      // the row of pictures: the shortest part that repeats all along it gives the next picture; one choice shows it
      const row = [...part(p.picture, 'row').matchAll(/data-item="(\w+)"/g)].map((m) => m[1]);
      const ch = [...p.picture.matchAll(/data-choice="(\w+)"/g)].map((m) => m[1]);
      H.ok(p.prompt === 'Circle what comes next.' && row.length >= 4 && ch.length >= 2 && new Set(ch).size === ch.length, 'pk_pattern: a row and different choices');
      H.ok(ch.length === p.choices.items.length && ch.every((c, i) => p.choices.items[i] === 'the ' + c), 'pk_pattern: one name for each choice');
      let u = 1;
      while (!row.every((x, i) => i < u || x === row[i - u])) u++;
      H.ok(u >= 2 && u <= 3 && row.length > u + 1, 'pk_pattern: a part of 2 or 3 pictures repeats');
      const next = row[row.length - u], correct = ch.map((c, i) => (c === next ? i : -1)).filter((i) => i >= 0);
      return { answer: ['the ' + next], correct, score: [u, new Set(row).size, ch.length] };
    },

    pk_turn(p, H) {
      const m = /^The arrow makes a (quarter|half|three-quarter) turn (clockwise|counterclockwise)\. Which way does it face now\? Circle it\.$/.exec(p.prompt);
      const a = [...p.picture.matchAll(/data-arrow="1" transform="rotate\((\d+) /g)].map((x) => +x[1]);
      H.ok(!!m && a.length === 1 && a[0] % 90 === 0, 'pk_turn: the question; one arrow');
      const deg = { quarter: 90, half: 180, 'three-quarter': 270 }[m[1]] * (m[2] === 'clockwise' ? 1 : -1);
      const want = { 0: 'N', 90: 'E', 180: 'S', 270: 'W' }[(a[0] + deg + 360) % 360];
      return { answer: [want], correct: p.choices.items.map((x, i) => (x === want ? i : -1)).filter((i) => i >= 0), score: [m[1] === 'quarter' && deg > 0 ? 0 : m[1] === 'half' ? 1 : deg < 0 ? 2 : 3] };
    },

    pv_cmpexpr(p, H) {
      H.ok(p.prompt === 'Write <, > or =.', 'pv_cmpexpr: the question');
      const U = { one: 1, ones: 1, ten: 10, tens: 10, hundred: 100, hundreds: 100 };
      const val = (side) => {
        let v = 0, n = 0;
        for (const m of side.matchAll(/(\d[\d,]*)(?: (ones?|tens?|hundreds?)\b)?/g)) { v += H.num(m[1]) * (m[2] ? U[m[2]] : 1); n++; }
        H.ok(n >= 1 && /^[\d, +]+$|^(\d+ (ones?|tens?|hundreds?) ?)+$/.test(side.trim()), 'pv_cmpexpr: a side reads ' + side);
        return v;
      };
      const lines = p.frame.split('\n').map((l) => l.split(' [] '));
      H.ok(lines.length >= 1 && lines.length <= 3 && lines.every((x) => x.length === 2), 'pv_cmpexpr: 1 to 3 lines, one box each');
      const signs = lines.map(([a, b]) => { const x = val(a), y = val(b); return x < y ? '<' : x > y ? '>' : '='; });
      const big = Math.max(...lines.map(([a, b]) => Math.max(val(a), val(b))));
      const near = lines.some(([a, b]) => Math.abs(val(a) - val(b)) === 1 && String(val(a)).length !== String(val(b)).length) ? 1 : 0;
      const mid = lines.some(([a, b]) => { const x = Math.max(val(a), val(b)); return Math.abs(val(a) - val(b)) === 1 && x % 10 === 0 && String(x).replace(/0+$/, '').length >= 2; }) ? 1 : 0;
      return { answer: signs, score: [String(big).length, big > 50 ? 1 : 0, near, mid, lines.some(([a, b]) => [val(a), val(b)].some((x) => /0/.test(String(x).slice(1)))) ? 1 : 0] };
    },

    pk_drawcmp(p, H) {
      const pr = p.prompt, key = p.meta.keyPicture;
      const giv = part(p.picture, 'given'), n = cnt(giv, 'thing'), m = cnt(part(key, 'drawn'), 'thing');
      H.ok(n >= 1 && cnt(part(p.picture, 'drawn'), 'thing') === 0 && cnt(part(key, 'given'), 'thing') === n, 'pk_drawcmp: a group given and an empty box; the key keeps the group');
      let mm, rel, obj;
      if ((mm = /^([A-Z][a-z]+) has (\d+) (\w+)\. Draw (more|fewer) (\w+)(?: for (you|[A-Z][a-z]+))?\.$/.exec(pr))) {
        H.ok(+mm[2] === n && H.svgTexts(p.picture)[0] === mm[1], 'pk_drawcmp: the number and the name by the group');
        if (mm[6] && mm[6] !== 'you') H.ok(mm[6] !== mm[1], 'pk_drawcmp: 2 different names');
        rel = mm[4]; obj = mm[5];
      } else if (/^Draw a group with more dots than this group\.$/.test(pr)) { rel = 'more'; obj = 'dots'; }
      else if ((mm = /^Draw the same (?:amount of (\w+)|number of dots as the dice)\.$/.exec(pr))) { rel = 'same'; obj = mm[1] || 'dots'; }
      else { H.ok(false, 'pk_drawcmp: the question ' + pr); return { answer: [], key: '', score: [0] }; }
      H.ok(rel === 'more' ? m > n : rel === 'fewer' ? m < n && m >= 1 : m === n, 'pk_drawcmp: the key draws ' + rel);
      const w = (k) => (k === 1 ? obj.replace(/ies$/, 'y').replace(/s$/, '') : obj);
      const txt = rel === 'same' ? n + ' ' + w(n) + ' drawn' : (rel === 'more' ? 'more than ' : 'fewer than ') + n + ' ' + w(n) + ', for example ' + m + ' ' + w(m);
      return { answer: [], key: txt, score: [n] };
    },

    pk_drawfor(p, H) {
      const pr = p.prompt, key = p.meta.keyPicture;
      const drawn = cnt(part(key, 'drawn'), 'thing');
      H.ok(cnt(part(p.picture, 'drawn'), 'thing') === 0, 'pk_drawfor: the place to draw is empty');
      let m;
      if ((m = /^Draw (\d+) candles? on the cake\.$/.exec(pr))) {
        const n = +m[1];
        H.ok(drawn === n, 'pk_drawfor: the key draws the candles');
        return { answer: [], key: n + ' ' + pl(n, 'candle', 'candles') + ' drawn on the cake', score: [n] };
      }
      if ((m = /^Draw 1 (worm|ball) for each (bird|cat)\.$/.exec(pr))) {
        const n = cnt(part(p.picture, 'things'), 'thing');
        H.ok(n >= 2 && drawn === n && (part(p.picture, 'drawn').match(/<rect/g) || []).length === n, 'pk_drawfor: an empty place under each one; the key draws 1 for each');
        return { answer: [], key: n + ' ' + m[1] + 's, 1 under each ' + m[2], score: [n] };
      }
      if ((m = /^(?:There are|[A-Z][a-z]+ has) (\d+) (\w+)\. Draw (\d+) counters\.$/.exec(pr))) {
        const n = cnt(part(p.picture, 'things'), 'thing');
        H.ok(+m[1] === n && +m[3] === n && drawn === n && n <= 10, 'pk_drawfor: the things, and the key fills the frame with the same number');
        return { answer: [], key: n + ' counters' + (n > 5 ? ': 5 on top, ' + (n - 5) + ' below' : ' in the top row'), score: [n] };
      }
      H.ok(false, 'pk_drawfor: the question ' + pr);
      return { answer: [], key: '', score: [0] };
    }
  },
  PARAMS: {
    pk_fingers: [{ ask: 'show' }, { ask: 'show', obj: 'candles', q: 'how' }, { ask: 'show', q: 'countnum' }, { ask: 'show', obj: 'cars', q: 'countme' }, { ask: 'show', q: 'howmany' }, { ask: 'show', obj: 'cubes', q: 'num' }, { ask: 'show', q: 'flash' }, { ask: 'show', q: 'flashhow' }, { ask: 'show', q: 'flashq', lay: 'frame' },
      { ask: 'count', form: 'circle' }, { ask: 'count', form: 'circle', q: 'all' }, { ask: 'count', form: 'circle', q: 'how' }, { ask: 'fold' }],
    pk_drawcmp: [{ q: 'more' }, { q: 'you' }, { q: 'fewer' }, { q: 'moredots' }, { q: 'same' }, { q: 'dice' }, { q: 'more', obj: 'cubes' }, { q: 'fewer', obj: 'counters' }],
    pk_lunch: [{ q: 'pick' }],
    pk_pattern: [{}],
    pk_turn: [{}],
    pv_cmpexpr: [{ kinds: 'sn uu', grades: 'G1' }, { kinds: 'ns sn ss', grades: 'G1' }, { kinds: 'ns', grades: 'G2' }, { kinds: 'sn' }, { kinds: 'nn sn', grades: 'G4' }, { kinds: 'nn sn', x: 1, grades: 'G4' }],
    pk_drawfor: [{ q: 'cake' }, { q: 'each', pair: 'bird' }, { q: 'each', pair: 'cat' }, { q: 'story', obj: 'cars' }, { q: 'story', obj: 'candies', lead2: 'has' }]
  }
};
