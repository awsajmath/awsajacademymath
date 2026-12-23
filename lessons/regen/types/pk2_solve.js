// Independent solvers for lessons/regen/types/pk2.js. Each works the answer out from the prompt, the frame, the choices'
// words and the picture only: it counts the dots, lesson objects (data-obj), cubes (data-cube), buttons (their fill, size,
// shape and holes), bags and place value pieces drawn, and reads the number line's labels.
'use strict';

function part(svg, name) {
  const start = svg.indexOf('<g data-part="' + name + '"');
  if (start < 0) return null;
  return inner(svg, start);
}
function inner(svg, start) {
  let i = svg.indexOf('>', start) + 1, depth = 1;
  const re = /<g[\s>]|<\/g>/g;
  re.lastIndex = i;
  let m;
  while ((m = re.exec(svg))) {
    if (m[0] === '</g>') { depth--; if (!depth) return svg.slice(i, m.index); } else depth++;
  }
  return null;
}
// every <g ATTR...> block's inside, in order
function blocks(svg, attr) {
  const out = [], re = new RegExp('<g ' + attr + '="[^"]*"', 'g');
  let m;
  while ((m = re.exec(svg))) out.push(inner(svg, m.index));
  return out;
}
function sets(svg) {
  const out = [];
  for (let i = 0; i < 12; i++) { const at = svg.indexOf('<g data-set="' + i + '"'); if (at < 0) break; out.push(inner(svg, at)); }
  return out;
}
function count(H, svg) {
  if (svg == null) return -1;
  const objs = H.lessonObjs(svg);
  if (objs.some((o) => !o.real)) return -1;
  return objs.length + (svg.match(/data-dot="1"/g) || []).length + (svg.match(/data-cube="1"/g) || []).length;
}
const has = (s, re) => re.test(s);
const COLOR = { '#e04a3a': 'red', '#2f6fbd': 'blue', '#f2c300': 'yellow', '#3f9b3a': 'green' };
// a button read from its drawing: the body (circle = round, rect = square), its size, fill and holes
function btn(svg) {
  const c = /<circle cx="[\d.]+" cy="[\d.]+" r="([\d.]+)" fill="(#[0-9a-f]+)" stroke="#333" stroke-width="2.5"/.exec(svg);
  const q = /<rect x="[\d.-]+" y="[\d.-]+" width="([\d.]+)" height="[\d.]+" rx="5" fill="(#[0-9a-f]+)"/.exec(svg);
  const R = c ? +c[1] : q ? +q[1] / 2 : 0, fill = c ? c[2] : q ? q[2] : '';
  return { color: COLOR[fill], size: R >= 25 ? 'big' : 'small', shape: c ? 'round' : 'square', holes: String((svg.match(/data-hole="1"/g) || []).length) };
}
const ATTRS = ['color', 'size', 'shape', 'holes'];
const CATS = { fruit: ['apple', 'orange', 'banana', 'strawberry', 'date'], animal: ['fish', 'frog', 'duck', 'chick', 'bird', 'camel', 'sheep', 'cow'], toy: ['car', 'ball', 'balloon'] };
const catOf = (k) => Object.keys(CATS).find((c) => CATS[c].includes(k));
const keyedSets = (svg) => sets(svg).map((s, i) => (/data-key="1"/.test(s) ? i : -1)).filter((i) => i >= 0);
const ticks = (svg) => [...svg.matchAll(/data-tick="(\d+)"/g)].map((m) => +m[1]);

module.exports = {
  solve: {
    pk_plates(p, H) {
      const c = sets(p.picture).map((s) => count(H, s)), N = +/make (\d+)\./.exec(p.prompt)[1], pairs = [];
      for (let i = 0; i < c.length; i++) for (let j = i + 1; j < c.length; j++) if (c[i] + c[j] === N) pairs.push([i, j]);
      H.ok(pairs.length === 1 && c.length >= 4, 'pk_plates: exactly 1 pair of plates makes the number');
      H.ok(JSON.stringify(keyedSets(p.meta.keyPicture)) === JSON.stringify(pairs[0]), 'pk_plates: the key circles that pair');
      const key = c[pairs[0][0]] + ' and ' + c[pairs[0][1]];
      return { answer: [key], key, score: [N, c.length] };
    },

    pk_side(p, H) {
      const t = ticks(p.picture), lo = Math.min(...t), hi = Math.max(...t), num = (s) => +String(s).replace(/,/g, '');
      if (p.choices.style === 'rows') {
        const half = num(/Halfway is ([\d,]+)\./.exec(p.prompt)[1]);
        H.ok(half === (lo + hi) / 2, 'pk_side: halfway is the middle of the line');
        const ns = p.choices.rows.map((r) => num(/^([\d,]+) is to the$/.exec(r.text)[1]));
        const correct = ns.map((n) => p.choices.items.indexOf(n < half ? 'left' : 'right'));
        return { answer: [ns.map((n, i) => (i + 1) + ' ' + (n < half ? 'left' : 'right')).join(', ')], correct, score: [hi > 100 ? 1 : 0, ns.every((n) => Math.abs(n - half) < (hi - lo) / 10) ? 1 : 0] };
      }
      const n = num(/^([\d,]+) (?:goes|is)/.exec(p.choices.pre)[1]), its = p.choices.items;
      let ref, score;
      if (/middle/.test(p.prompt)) { ref = (lo + hi) / 2; H.ok(num(/0 to ([\d,]+) line/.exec(p.prompt)[1]) === hi, 'pk_side: the line in the words'); score = [hi > 10 ? 1 : 0, Math.abs(n - ref) < (hi - lo) / 10 ? 1 : 0]; }
      else {
        ref = num(/^of ([\d,]+)\.$/.exec(p.choices.post)[1]);
        H.ok(t.includes(ref) && t.includes(n) === /left or right/.test(p.prompt), 'pk_side: the number to compare is labeled on the line');
        score = /left or right/.test(p.prompt) ? [lo > 0 ? 1 : 0, Math.abs(n - ref) <= 2 ? 1 : 0] : [lo > 0 ? 1 : 0, Math.abs(n - ref) === 1 ? 1 : 0];
      }
      H.ok(n > lo && n < hi && n !== ref, 'pk_side: the number is on the line');
      const w = n < ref ? (its.includes('before') ? 'before' : 'left') : (its.includes('after') ? 'after' : 'right');
      return { answer: [w], correct: [its.indexOf(w)], score };
    },

    pk_counton(p, H) {
      const m = /^Start at (\d+)\. Count on (\d+)\./.exec(p.prompt), s = +m[1], k = +m[2], e = s + k;
      H.ok(H.svgTexts(p.picture).includes(String(s)) && count(H, part(p.picture, 'on')) === k, 'pk_counton: the card shows the start; the dots are the count on');
      const score = p.grade === 'K' ? [e > 10 ? 1 : 0, k >= 3 ? 1 : 0] : [e > 50 ? 1 : 0, e > 100 ? 1 : 0];
      if (p.choices) return { answer: [String(e)], correct: p.choices.items.map((x, i) => (+x === e ? i : -1)).filter((i) => i >= 0), score };
      H.ok(/^I (end at|land on) \[\]\.$/.test(p.frame), 'pk_counton: the frame');
      return { answer: [String(e)], score };
    },

    pk_groups(p, H) {
      const pr = p.prompt, pic = p.picture;
      if (p.choices) {   // who has more
        const ss = sets(pic), names = p.choices.items, nums = ss.map((s) => count(H, s));
        H.ok(ss.length === 2 && names.every((n) => H.svgTexts(pic).includes(n)), 'pk_groups: 2 named sets');
        ss.forEach((s, i) => {
          const g = blocks(s, 'data-group').map((b) => count(H, b));
          H.ok(g.every((x) => x === 10) && count(H, part(s, 'loose')) === nums[i] - 10 * g.length, 'pk_groups: each set is tens and ones');
        });
        const few = /fewer/.test(pr), best = few ? Math.min(...nums) : Math.max(...nums);
        H.ok(nums[0] !== nums[1], 'pk_groups: 2 different numbers');
        return { answer: [names[nums.indexOf(best)]], correct: [nums.indexOf(best)], score: [Math.max(...nums) > 20 ? 1 : 0, Math.floor(nums[0] / 10) === Math.floor(nums[1] / 10) ? 1 : 0] };
      }
      const fmt = H.fmt;
      if (/data-bag="1"/.test(pic)) {
        const z = +/has (\d+) |There are (\d+) /.exec(pr).slice(1).find(Boolean), bags = blocks(pic, 'data-bag');
        H.ok(bags.every((b) => H.svgTexts(b).join() === String(z)), 'pk_groups: each bag shows its number');
        return { answer: [fmt(bags.length * z)], score: [bags.length] };
      }
      const sk = / in (\d+)s\.$/.exec(pr);
      if (sk) {
        const z = +sk[1], gs = blocks(pic, 'data-group').map((b) => count(H, b));
        H.ok(gs.length >= 3 && gs.every((x) => x === z), 'pk_groups: groups of the same size');
        const list = gs.map((x, i) => (i + 1) * z);
        if (p.frame === '[] in all.') return { answer: [String(list[list.length - 1])], score: [gs.length] };
        H.ok(p.frame === z + ', ' + list.slice(1).map(() => '[]').join(', '), 'pk_groups: the frame starts at the first group');
        return { answer: list.slice(1).map(String), score: [gs.length] };
      }
      const gs = blocks(pic, 'data-group').concat(blocks(pic, 'data-row')).map((b) => count(H, b)), o = count(H, part(pic, 'loose')), g = gs.length, tot = 10 * g + o;
      H.ok(g >= 1 && gs.every((x) => x === 10) && o >= 0, 'pk_groups: groups of ten and loose ones');
      if (/data-row="10"/.test(pic)) H.ok((p.meta.keyPicture.match(/data-key="1"/g) || []).length === g, 'pk_groups: the key loops each ten');
      const f = p.frame;
      let answer;
      if (/^\[\] tens? and \[\] ones?\. \[\] in all\.$/.test(f)) answer = [g, o, tot];
      else if (f === '[] tens') answer = [g];
      else if (f === '[] ten [] ones' || f === '[] ten and [] ones') { H.ok(g === 1 && o >= 1, 'pk_groups: a teen number'); answer = [g, o]; }
      else if (f === '[] groups of 10. [] in all.') answer = [g, tot];
      else { H.ok(f === '[] in all.', 'pk_groups: a known frame'); answer = [tot]; }
      return { answer: answer.map(String), score: [tot] };
    },

    pk_sort(p, H) {
      const pr = p.prompt, pic = p.picture;
      let m;
      if ((m = /^Count only the (red|yellow|blue) (cubes|counters)\.$/.exec(pr))) {
        const hex = Object.keys(COLOR).find((h) => COLOR[h] === m[1]), all = (pic.match(/data-col="1"/g) || []).length;
        const n = (pic.match(new RegExp('data-col="1"[^>]*fill="' + hex + '"', 'g')) || []).length;
        H.ok(n >= 1 && all > n, 'pk_sort: some of the things are the color');
        return { answer: [String(n)], score: [n] };
      }
      if (/^Circle the rule\.|sorted\? Circle\.$/.test(pr)) {
        const A = blocks(part(pic, 'hoop0'), 'data-btn').map(btn), B = blocks(part(pic, 'hoop1'), 'data-btn').map(btn);
        const splits = (k) => new Set(A.map((b) => b[k])).size === 1 && new Set(B.map((b) => b[k])).size === 1 && A[0][k] !== B[0][k];
        const correct = p.choices.items.map((w, i) => (splits(w) ? i : -1)).filter((i) => i >= 0);
        H.ok(ATTRS.filter(splits).length === 1, 'pk_sort: one rule sorts the hoops');
        return { answer: [p.choices.items[correct[0]]], correct, score: [A.length + B.length] };
      }
      const bs = sets(pic).map((s) => (/data-btn/.test(s) ? btn(s) : null));
      const vary = (list, but) => ATTRS.filter((k) => k !== but && new Set(list.map((b) => b[k])).size > 1).length;
      if ((m = /^My rule is: all (?:have (\d) holes|(\w+))\. Circle the one that (belongs|does not belong)\.$/.exec(pr))) {
        const attr = m[1] ? 'holes' : ATTRS.find((k) => ['red', 'blue', 'yellow', 'green', 'big', 'small', 'round', 'square'].includes(m[2]) && (k === 'color' ? ['red', 'blue', 'yellow', 'green'] : k === 'size' ? ['big', 'small'] : k === 'shape' ? ['round', 'square'] : []).includes(m[2]));
        const val = m[1] || m[2], inQ = m[3] === 'belongs';
        const correct = bs.map((b, i) => ((b[attr] === val) === inQ ? i : -1)).filter((i) => i >= 0);
        return { answer: [p.choices.items[correct[0]]], correct, score: [bs.length, vary(bs, attr)] };
      }
      if (/^Circle the (odd one out|one that does not belong)\.$/.test(pr)) {
        if (bs.every(Boolean)) {   // buttons: the one alone on an attribute the other 3 share
          const correct = bs.map((b, i) => (ATTRS.some((k) => bs.filter((c, j) => j !== i).every((c) => c[k] !== b[k] && c[k] === bs[(i + 1) % bs.length][k])) ? i : -1)).filter((i) => i >= 0);
          return { answer: [p.choices.items[correct[0]]], correct, score: [bs.length, 1] };
        }
        const kinds = sets(pic).map((s) => { const o = H.lessonObjs(s); H.ok(o.length === 1 && o[0].real, 'pk_sort: one thing each'); return o[0].kind; });
        const cats = kinds.map(catOf), correct = cats.map((c, i) => (cats.filter((x) => x === c).length === 1 ? i : -1)).filter((i) => i >= 0);
        H.ok(cats.filter((c) => c === cats[(correct[0] + 1) % cats.length]).length === kinds.length - 1, 'pk_sort: all the others are one kind');
        H.ok(p.choices.items[correct[0]] === 'the ' + H.OBJ[kinds[correct[0]]].one, 'pk_sort: the choice names the thing');
        return { answer: [p.choices.items[correct[0]]], correct, score: [kinds.length, 0] };
      }
      m = /^Circle all the (?:buttons with (\d) holes|(\w+) buttons)\.$/.exec(pr);
      const attr = m[1] ? 'holes' : ['red', 'blue', 'yellow', 'green'].includes(m[2]) ? 'color' : ['big', 'small'].includes(m[2]) ? 'size' : 'shape', val = m[1] || m[2];
      const right = bs.map((b, i) => (b[attr] === val ? i : -1)).filter((i) => i >= 0);
      H.ok(right.length >= 2 && right.length < bs.length, 'pk_sort: some buttons fit');
      H.ok(JSON.stringify(keyedSets(p.meta.keyPicture)) === JSON.stringify(right), 'pk_sort: the key circles every one that fits');
      const key = 'the ' + right.length + ' ' + (attr === 'holes' ? 'buttons with ' + val + ' holes' : val + ' buttons');
      return { answer: [key], key, score: [bs.length] };
    },

    pk_shows(p, H) {
      const pr = p.prompt, n = +/(?:show|shows|with) (\d+)\b/.exec(pr)[1];
      const vals = sets(p.picture).map((s) => { const t = H.svgTexts(s); return t.length ? +t[0] : count(H, s); });
      const right = vals.map((v, i) => (v === n ? i : -1)).filter((i) => i >= 0);
      H.ok(right.length >= 2 && right.length < vals.length && vals.every((v) => v >= 1), 'pk_shows: some cards show the number');
      if (/Circle the 2 plates/.test(pr)) H.ok(right.length === 2, 'pk_shows: exactly 2 plates');
      H.ok(JSON.stringify(keyedSets(p.meta.keyPicture)) === JSON.stringify(right), 'pk_shows: the key circles every right card');
      const letters = H.svgTexts(p.picture).filter((x) => /^[A-F]$/.test(x));
      const plates = /plates/.test(pr);
      const key = letters.length ? right.map((i) => letters[i]).join(' and ') : 'the ' + right.length + ' ' + (plates ? 'plates' : 'cards') + ' that show ' + n;
      return { answer: [key], key, score: [n] };
    },

    pk_toframe(p, H) {
      const n = count(H, part(p.picture, 'given')), k = part(p.meta.keyPicture, 'frame');
      H.ok(count(H, part(p.picture, 'frame')) === 0 && count(H, k) === n, 'pk_toframe: an empty frame; the key shows the dots');
      const key = n > 5 ? n + ': 5 on top and ' + (n - 5) + ' more' : n + ' on the top row';
      return { answer: [key], key, score: [n] };
    },

    pk_tower(p, H) {
      const ss = sets(p.picture), c = ss.map((s) => (/data-gap="1"/.test(s) ? null : count(H, s))), g = c.indexOf(null);
      H.ok(g > 0 && g < c.length - 1 && c.filter((x) => x === null).length === 1, 'pk_tower: one gap inside the staircase');
      c.forEach((x, i) => { if (i && x !== null && c[i - 1] !== null) H.ok(x === c[i - 1] + 1, 'pk_tower: 1 more each time'); });
      const m = c[g - 1] + 1;
      H.ok(c[g + 1] === m + 1, 'pk_tower: the gap fits between');
      return { answer: [String(m)], correct: p.choices.items.map((x, i) => (+x === m ? i : -1)).filter((i) => i >= 0), score: [m] };
    },

    pk_matchlines(p, H) {
      const pr = p.prompt, all = sets(p.picture), key = p.meta.keyPicture, k = all.length / 2;
      H.ok(Number.isInteger(k) && k >= 2 && k <= 4, 'pk_matchlines: as many on the left as on the right');
      const val = (s) => { const t = H.svgTexts(s); return t.length ? +t[0] : count(H, s); };
      const L = all.slice(0, k).map(val), R = all.slice(k).map(val), bond = /^Match the parts that make (\d+)\.$/.exec(pr), less = /1 less/.test(pr);
      const want = (x) => (bond ? +bond[1] - x : less ? x - 1 : x);
      H.ok(new Set(R).size === k && L.every((x) => R.filter((y) => y === want(x)).length === 1), 'pk_matchlines: each card has exactly one match');
      const lines = [...key.matchAll(/<line data-key="1" data-l="(\d+)" data-r="(\d+)"/g)].map((m) => [+m[1], +m[2]]);
      H.ok(lines.length === k && lines.every(([i, j]) => R[j] === want(L[i])), 'pk_matchlines: the key draws a line from each card to its match');
      H.ok(!lines.every(([i, j]) => i === j), 'pk_matchlines: the lines are not all straight across');
      const frameR = /^Match the plate to the ten frame\.$/.test(pr), sideL = all.slice(0, k), sideR = all.slice(k);
      const name = (s, x) => (H.svgTexts(s).length ? String(x) : x > 10 ? '10 and ' + (x - 10) : (() => { const o = H.lessonObjs(s); return x + ' ' + (o.length ? H.OBJ[o[0].kind][x === 1 ? 'one' : 'many'] : /<rect x="[^"]*" y="[^"]*" width="[\d.]+" height="[\d.]+" fill="#fff" stroke="#333"/.test(s) ? (x === 1 ? 'counter' : 'counters') : (x === 1 ? 'dot' : 'dots')); })());
      const txt = lines.slice().sort((a, b) => a[0] - b[0]).map(([i, j]) => (frameR ? 'the plate of ' + L[i] + ' to the ten frame of ' + R[j] : name(sideL[i], L[i]) + ' to ' + name(sideR[j], R[j]))).join('; ');
      H.ok(!/plate/.test(pr) || L.every((x) => x <= 10) && sideL.every((s) => /<circle[^>]*fill="#fff"/.test(s)), 'pk_matchlines: the words say plate only when plates are drawn');
      H.ok(p.meta.check === 'teacher', 'pk_matchlines: a teacher check');
      return { answer: [txt], key: txt, score: [bond ? +bond[1] : Math.max(...L, ...R), k] };
    },
    pv_orderpic(p, H) {
      H.ok(p.prompt === 'Count each group. Write the numbers from smallest to greatest.' && p.frame === '[], [], []', 'pv_orderpic: the question and 3 boxes');
      const vals = sets(p.picture).map((s) => 10 * (s.match(/data-pv="10"/g) || []).length + (s.match(/data-pv="1"/g) || []).length);
      H.ok(vals.length === 3 && new Set(vals).size === 3 && vals.every((x) => x >= 11 && x <= 99), 'pv_orderpic: 3 different 2-digit groups');
      const sorted = vals.slice().sort((a, b) => a - b);
      H.ok(vals.join() !== sorted.join(), 'pv_orderpic: not in order already');
      const mx = sorted[2];
      return { answer: sorted.map(String), score: [mx < 20 ? 0 : mx < 30 ? 1 : mx < 50 ? 2 : mx < 70 ? 3 : 4] };
    },
    pv_shows(p, H) {
      const pr = p.prompt, m = /show (\d+)\b/.exec(pr), n = +m[1];
      const vals = sets(p.picture).map((s) => 10 * (s.match(/data-pv="10"/g) || []).length + (s.match(/data-pv="1"/g) || []).length);
      const right = vals.map((v, i) => (v === n ? i : -1)).filter((i) => i >= 0);
      H.ok(vals.length >= 3 && vals.length <= 4 && right.length >= 2 && right.length <= 3 && right.length < vals.length, 'pv_shows: 3 or 4 pictures, 2 or 3 show the number');
      H.ok(JSON.stringify(keyedSets(p.meta.keyPicture)) === JSON.stringify(right), 'pv_shows: the key circles every right picture');
      const letters = H.svgTexts(p.picture).filter((x) => /^[A-D]$/.test(x));
      H.ok(letters.join('') === 'ABCD'.slice(0, vals.length), 'pv_shows: lettered pictures');
      const L = right.map((i) => letters[i]), key = L.length === 3 ? L[0] + ', ' + L[1] + ' and ' + L[2] : L.join(' and ');
      const flex = sets(p.picture).some((s) => (s.match(/data-pv="1"/g) || []).length >= 10) ? 1 : 0;
      const sig = sets(p.picture).filter((s, i) => right.includes(i)).map((s) => s.replace(/x="[\d.]+"|y="[\d.]+"|cx="[\d.]+"|cy="[\d.]+"/g, ''));
      H.ok(new Set(sig).size === sig.length, 'pv_shows: the right pictures are not the same picture');
      H.ok(p.meta.check === 'teacher', 'pv_shows: a teacher check');
      return { answer: [key], key, score: [flex, right.length, n % 10 === 0 ? vals.filter((v) => v !== n && Math.abs(v - n) <= 1).length : 0, n % 10 === 0 ? Math.floor(n / 10) : n > 50 ? 2 : n > 20 ? 1 : 0] };
    },
    pk_drawpv(p, H) {
      const mm = /show (\d+)|^Draw (\d+)/.exec(p.prompt), n = +(mm[1] || mm[2]), key = p.meta.keyPicture;
      H.ok(!/data-pv=/.test(p.picture), 'pk_drawpv: the chart is empty');
      const c = { 100: 0, 10: 0, 1: 0 };
      for (const m of key.matchAll(/data-pv="(\d+)"/g)) c[m[1]]++;
      H.ok(100 * c[100] + 10 * c[10] + c[1] === n && c[10] <= 9 && c[1] <= 9, 'pk_drawpv: the key draws the number');
      if (p.frame && /\[\] \+ \[\]$|^\[\] and \[\]$/.test(p.frame)) {
        H.ok(p.frame === '[] and []' || p.frame === n + ' = [] + []', 'pk_drawpv: the parts frame names the number');
        H.ok(c[1] > 0 && c[10] > 0, 'pk_drawpv: 2 parts, tens and ones');
        return { answer: [String(10 * c[10]), String(c[1])], score: [n] };
      }
      if (p.frame) { H.ok(p.frame === '[] ' + (c[10] === 1 ? 'ten' : 'tens') + ' and [] ' + (c[1] === 1 ? 'one' : 'ones'), 'pk_drawpv: the frame'); return { answer: [String(c[10]), String(c[1])], score: [n] }; }
      const how = /counters/.test(p.prompt) ? 'c' : /lines and dots/.test(p.prompt) ? 'l' : /base 10/.test(p.prompt) ? 'b' : 't';
      const W = how === 'b' ? ['flat', 'rod', 'cube'] : how === 'l' ? ['', 'line', 'dot'] : ['hundred', 'ten', 'one'];
      const say = (x, w) => x + ' ' + w + (x === 1 ? '' : 's');
      const bits = (n >= 100 ? [say(c[100], W[0])] : []).concat([say(c[10], W[1]), say(c[1], W[2])]);
      const k = bits.length === 3 ? bits[0] + ', ' + bits[1] + ' and ' + bits[2] : bits.join(' and ');
      return { answer: [k], key: k, score: [n] };
    }
  },
  PARAMS: {
    pk_plates: [{}, { q: 'circle' }, { q: 'findc' }],
    pk_side: [{}, { ask: 'lr' }, { ask: 'rows', grades: 'G2' }, { ask: 'ba', grades: 'K G1' }],
    pk_counton: [{}, { q: 'land', grades: 'G1' }, { q: 'circle', grades: 'G1' }],
    pk_groups: [{}, { q: 'circle' }, { q: 'pack', obj: 'pencils' }, { q: 'rod' }, { q: 'counters' }, { q: 'total' }, { ask: 'tensall' }, { ask: 'tens' }, { ask: 'teen', grades: 'K' }, { ask: 'teen', q: 'complete', grades: 'K' },
      { ask: 'gall', obj: 'stars', grades: 'G1' }, { ask: 'gall', q: 'circle', grades: 'G1' }, { ask: 'bags', obj: 'candies', q: 'there', grades: 'K' },
      { ask: 'bags', size: 50, obj: 'cards', grades: 'G2' }, { ask: 'bags', size: 100, obj: 'pencils', bag: 'box', q: 'each', grades: 'G2' },
      { ask: 'skip', size: 2, grades: 'G1' }, { ask: 'skip', size: 3, grades: 'G1' }, { ask: 'skip', size: 5, grades: 'G1' }, { ask: 'skip', size: 10, grades: 'G1' },
      { ask: 'skip', size: 2, obj: 'cubes', q: 'total', grades: 'G1' }, { ask: 'who', grades: 'K G1' }, { ask: 'who', q: 'more', obj: 'marbles', grades: 'G1' }, { ask: 'who', q: 'fewer', grades: 'G1' }],
    pk_sort: [{}, { attr: 'size', val: 'big' }, { attr: 'holes', val: '2' }, { attr: 'shape', val: 'round' }, { ask: 'odd' }, { ask: 'odd', q: 'not' }, { ask: 'rule', val: 'red' },
      { ask: 'rule', attr: 'shape', val: 'round', q: 'in' }, { ask: 'hoops' }, { ask: 'hoops', attr: 'holes' }, { ask: 'hoops', attr: 'size', q: 'how' }, { ask: 'count' }, { ask: 'count', val: 'yellow', obj: 'counters' }],
    pk_shows: [{}, { q: 'circle' }, { q: 'every' }, { q: 'plates' }, { q: 'two' }, { lt: 1, grades: 'K' }, { lt: 1, hw: 'sets', grades: 'K' }],
    pk_toframe: [{}],
    pk_tower: [{}, { q: 'which' }],
    pk_matchlines: [{}, { say: 'Match the numbers to the dot plates.', look: 'plate', k: 3 }, { say: 'Match each picture to its number.' }, { say: 'Match the plates to the numbers.', look: 'plate', d: 12 }, { to: 'frame' }, { to: 'less', obj: 'frogs' }, { to: 'bond' }, { k: 3, d: 3 }],
    pv_shows: [{ q: 'which', grades: 'K' }, { q: 'models', grades: 'G1' }, { q: 'all', k: 3, grades: 'G2' }, { q: 'models', flex: 1, d: 45, grades: 'G1' }, { q: 'models', flex: 1, r3: 1, d: 45, grades: 'G1' }],
    pk_drawpv: [{}, { how: 'counters' }, { how: 'lines' }, { how: 'tens', box: 1 }, { how: 'lines', box: 1 }, { how: 'tens', box: 'plus', q: 'with' }, { how: 'tens', box: 'and', q: 'parts' }]
  }
};
