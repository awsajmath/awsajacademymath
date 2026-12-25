// Independent solvers for the Addition and Subtraction strand (run by lessons/regen/strands_test.js).
// Each one works the answer out from the prompt, the frame and the picture only, and counts the drawing.
'use strict';
const MINUS = '−';
const calc = (a, op, b) => (op === '+' ? a + b : a - b);
const n = (s) => Number(String(s).replace(/,/g, ''));
const nd = (x) => String(Math.abs(x)).length;
const texts = (svg) => [...String(svg).matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((m) => m[1]);
const countRe = (svg, re) => (String(svg).match(re) || []).length;
const RED = /<circle[^>]*fill="#e63946"/g, YEL = /<circle[^>]*fill="#ffd23f"/g, XS = /<g data-x="1">/g;
const NUM = '([\\d,]+)';

module.exports = {
  strand: 'addsub',
  solve: {
    addsub_objects(p, H) {
      const f = p.frame;
      let m = new RegExp('^' + NUM + ' (\\+|−) ' + NUM + ' = \\[\\]$').exec(f), a, b, op;
      if (m) { a = n(m[1]); op = m[2]; b = n(m[3]); }
      else if ((m = /^(\d+) and (\d+) more$/.exec(f))) { a = +m[1]; b = +m[2]; op = '+'; }
      else { m = /^(\d+), take away (\d+)$/.exec(f); a = +m[1]; b = +m[2]; op = MINUS; }
      const red = H.countFill(p.picture, RED), yel = H.countFill(p.picture, YEL), xs = H.countFill(p.picture, XS);
      if (op === '+') H.ok(red === a && yel === b && xs === 0, 'addsub_objects: picture shows both parts');
      else H.ok(red === a && yel === 0 && xs === b, 'addsub_objects: picture shows the whole and the ones taken away');
      H.ok(p.prompt === (op === '+' ? 'How many in all?' : 'How many are left?'), 'addsub_objects: the question verb matches');
      const ans = op === '+' ? red + yel : red - xs, whole = op === '+' ? a + b : a;
      const cross = op === '+' ? a < 10 && whole > 10 : a > 10 && ans < 10;
      return { answer: [String(ans)], score: [[3, 5, 10, 20].findIndex((x) => whole <= x), cross ? 1 : 0] };
    },
    addsub_bond(p, H) {
      // the forms: 6 + [] = 8, [] + 6 = 8; the whole first 8 = 6 + [] (addsub_bondwf); 6 and [] make 8. (addsub_bondmake)
      let m = /^([\d,]+|\[\]) \+ ([\d,]+|\[\]) = ([\d,]+)$/.exec(p.frame);
      if (!m && (m = /^([\d,]+) = ([\d,]+|\[\]) \+ ([\d,]+|\[\])$/.exec(p.frame))) m = [m[0], m[2], m[3], m[1]];
      if (!m && (m = /^([\d,]+) and \[\] make ([\d,]+)\.$/.exec(p.frame))) m = [m[0], m[1], '[]', m[2]];
      H.ok(p.type !== 'addsub_bondwf' || /^[\d,]+ = /.test(p.frame), 'addsub_bondwf: the whole is first');
      H.ok(p.type !== 'addsub_bondmake' || / make /.test(p.frame), 'addsub_bondmake: the words "and [] make"');
      const w = n(m[3]), known = m[1] === '[]' ? n(m[2]) : n(m[1]);
      const tx = (name) => texts(H.part(p.picture, name))[0];
      H.ok(tx('whole') === H.fmt(w), 'addsub_bond: the whole circle shows the whole');
      H.ok(tx('part1') === (m[1] === '[]' ? '?' : m[1]) && tx('part2') === (m[2] === '[]' ? '?' : m[2]), 'addsub_bond: the parts match the number sentence');
      // the lesson's own instruction (params.lead) names this problem's whole and part
      const pw = /^The whole is ([\d,]+)\. (?:One part is ([\d,]+)|([\d,]+) is a part)\. Find the other part\.$/.exec(p.prompt);
      const pb = /^Find (?:the bond to|the missing bond to|how many more make) ([\d,]+)\.$/.exec(p.prompt);
      H.ok(pw ? n(pw[1]) === w && n(pw[2] || pw[3]) === known : pb ? n(pb[1]) === w : !/\d/.test(p.prompt), 'addsub_bond: the prompt names this whole and part');
      const bucket = w <= 5 ? 0 : w <= 9 ? 1 : w === 10 ? 2 : w <= 20 ? 3 : w <= 100 ? 4 : 5;
      return { answer: [H.fmt(w - known)], score: [bucket, w === 100 && known % 10 ? 1 : 0] };
    },
    addsub_numberline(p, H) {
      const st = /^Start at ([\d,]+)\. Count (on|back) (\d+)\. Where do you end\?$/.exec(p.prompt);
      if (st) {
        // addsub_counton, addsub_countback: the words only, no picture
        const a = n(st[1]), b = +st[3], at = st[2] === 'on' ? a + b : a - b;
        H.ok(p.frame === 'I end at [].' && !p.picture, 'addsub_counton/back: the lesson form, no picture');
        H.ok(p.type === 'addsub_numberline' || (p.type === 'addsub_counton') === (st[2] === 'on'), 'addsub_counton/back: on adds, back takes away');
        const lo = Math.min(a, at), hi = Math.max(a, at), cross = Math.floor(lo / 10) !== Math.floor(hi / 10) && hi % 10 !== 0;
        return { answer: [H.fmt(at)], score: [hi <= 10 ? 0 : hi <= 20 ? 1 : hi <= 99 ? 2 : hi <= 999 ? 3 : 4, cross ? 1 : 0] };
      }
      const m = /^([\d,]+) (\+|−) (\d+) = \[\]$/.exec(p.frame), a = n(m[1]), op = m[2], b = +m[3], u = +((/ Each jump is (10)\./.exec(p.steps.map((s) => s.text).join(' ')) || [])[1] || 1);
      // the lesson's own instruction (params.lead): its numbers and its operation are this problem's
      const lf = /(?:Count on from ([\d,]+)\. )?(?:Find|Work out) ([\d,]+) (\+|−) (\d+)\.$/.exec(p.prompt);
      H.ok(lf ? n(lf[2]) === a && lf[3] === op && +lf[4] === b && (!lf[1] || n(lf[1]) === a) : !/\d/.test(p.prompt) && !(/subtraction|Count back/.test(p.prompt) && op === '+') && !(/addition|Count on/.test(p.prompt) && op === '−'), 'addsub_numberline: the prompt fits the sentence');
      const svg = p.picture;
      const labels = [...svg.matchAll(/<text x="([\d.]+)"[^>]*>([\d,]+)<\/text>/g)].map((x) => ({ x: +x[1], v: n(x[2]) }));
      const l0 = labels[0], l1 = labels[labels.length - 1], val = (x) => l0.v + (x - l0.x) * (l1.v - l0.v) / (l1.x - l0.x);
      const unit = u * (l1.x - l0.x) / (l1.v - l0.v); // one hop
      const ticks = [...svg.matchAll(/<line x1="([\d.]+)" y1="[\d.]+" x2="\1" y2="[\d.]+" stroke="#222"/g)].length;
      H.ok(ticks === (l1.v - l0.v) / u + 1, 'addsub_numberline: one tick mark for each 1 (or each 10)');
      const sx = +/<g data-part="start"><circle cx="([\d.]+)"/.exec(svg)[1];
      H.ok(Math.abs(val(sx) - a) < 0.02 * u, 'addsub_numberline: the dot is on the start number'); // positions are rounded to 0.01 px
      const hops = [...svg.matchAll(/<g data-part="hop"><path d="M([\d.]+) [\d.]+ Q[\d. ]+ ([\d.]+) [\d.]+"[^>]*\/><polygon points="[\d.,]+ [\d.,]+ ([\d.]+),/g)].map((x) => ({ a: +x[1], b: +x[2], tip: +x[3] }));
      H.ok(hops.length === b / u, 'addsub_numberline: one hop for each 1 (or each 10)');
      const dir = op === '+' ? 1 : -1;
      let at = a, okHops = true;
      hops.forEach((h) => {
        if (Math.abs(val(h.a) - at) > 0.2 * u || u * Math.round(val(h.b) / u) !== at + dir * u || Math.abs(h.b - h.tip) > 1e-6) okHops = false;
        if (Math.abs(h.a - h.b) >= unit) okHops = false; // a visible gap between hops
        at += dir * u;
      });
      H.ok(okHops, 'addsub_numberline: hops of 1 from the start, arrow tips on the hop ends');
      H.ok(at === calc(a, op, b) && at >= l0.v && at <= l1.v, 'addsub_numberline: the landing is on the line');
      const lo = Math.min(a, at), hi = Math.max(a, at), cross = Math.floor(lo / (10 * u)) !== Math.floor(hi / (10 * u)) && hi % (10 * u) !== 0;
      return { answer: [H.fmt(at)], score: [hi <= 10 ? 0 : hi <= 20 ? 1 : hi <= 99 ? 2 : hi <= 999 ? 3 : 4, cross ? 1 : 0] };
    },
    addsub_tens(p, H) {
      const m = new RegExp('^Find ' + NUM + ' (\\+|−) ' + NUM + '\\.$').exec(p.prompt), a = n(m[1]), op = m[2], b = n(m[3]);
      H.ok(/^[1-9]0*$/.test(String(b)), 'addsub_tens: a number of 1s, 10s or 100s');
      if (p.picture) H.ok(H.readBlocks(p.picture) === a, 'addsub_tens: the blocks show the start number');
      const k = String(b).length - 1, dm = +String(b)[0], d = Math.floor(a / Math.pow(10, k)) % 10;
      const cross = op === '+' ? d + dm >= 10 : d < dm;
      return { answer: [H.fmt(calc(a, op, b))], score: Math.max(a, calc(a, op, b)) <= 10 ? [0, 0, 0] : [cross ? 1 : 0, Math.max(a, calc(a, op, b)) <= 20 ? 1 : nd(a), dm > 3 ? 1 : 0] };
    },
    addsub_column(p, H) {
      const m = new RegExp('^Work out ' + NUM + ' (\\+|−) ' + NUM + '\\.$').exec(p.prompt), a = n(m[1]), op = m[2], b = n(m[3]);
      H.ok(texts(H.part(p.picture, 'top')).join('') === String(a) && texts(H.part(p.picture, 'bottom')).join('') === String(b), 'addsub_column: the columns show both numbers');
      H.ok(texts(H.part(p.picture, 'op'))[0] === op, 'addsub_column: the sign in the columns');
      let ex = 0, carry = 0;
      for (let k = 0; k < Math.max(nd(a), nd(b)); k++) {
        const x = Math.floor(a / 10 ** k) % 10, y = Math.floor(b / 10 ** k) % 10;
        carry = op === '+' ? (x + y + carry >= 10 ? 1 : 0) : (x - carry < y ? 1 : 0); ex += carry;
      }
      const ans = calc(a, op, b);
      H.ok(ans > 0, 'addsub_column: a positive answer');
      H.ok(!/^G[23]$/.test(p.grade) || nd(Math.max(a, b)) !== 3 || ans < 1000, 'addsub_column: G2 and G3 3-digit sums stay within 1,000');
      return { answer: [H.fmt(ans)], score: [nd(Math.max(a, b)), Math.min(ex, 2)] };
    },
    addsub_missing(p, H) {
      const f = p.frame.replace(/,/g, ''), w = (t) => (t === '[]' ? null : +t);
      const m = /^(\d+|\[\]) (\+|−) (\d+|\[\]) = (\d+)$/.exec(f), x = w(m[1]), op = m[2], y = w(m[3]), z = +m[4];
      let ans, whole, parts;
      if (op === '+') { ans = x == null ? z - y : z - x; whole = z; parts = [x == null ? ans : x, y == null ? ans : y]; }
      else if (x == null) { ans = y + z; whole = ans; parts = [y, z]; }
      else { ans = x - z; whole = x; parts = [ans, z]; }
      // the bar model: labels and widths match the numbers
      const bar = (name) => { const g = H.part(p.picture, name); return { w: +/width="([\d.]+)"/.exec(g)[1], t: texts(g)[0] }; };
      const W = bar('whole'), P1 = bar('p1'), P2 = bar('p2');
      H.ok(Math.abs(P1.w + P2.w - W.w) < 0.05, 'addsub_missing: the parts fill the whole bar');
      H.ok(Math.abs(P1.w / W.w - parts[0] / whole) < 0.002 && Math.abs(P2.w / W.w - parts[1] / whole) < 0.002, 'addsub_missing: bar lengths match the numbers');
      const shown = [W.t, P1.t, P2.t].filter((t) => t !== '?').map(n).sort((a, b) => a - b);
      const want = [whole, parts[0], parts[1]].filter((v) => v !== ans || [whole, parts[0], parts[1]].filter((u) => u === ans).length > 1).sort((a, b) => a - b);
      H.ok([W.t, P1.t, P2.t].filter((t) => t === '?').length === 1 && JSON.stringify(shown) === JSON.stringify(want.slice(0, 2)), 'addsub_missing: the bar shows the known numbers and one ?');
      const D = nd(whole), u = 10 ** (D - 1);
      const kind = D === 1 ? 0 : D === 2 && whole <= 20 ? 0 : whole % u === 0 && parts.every((v) => v % u === 0) ? 1 : 2;
      return { answer: [H.fmt(ans)], score: [D, kind] };
    },
    addsub_compare(p, H) {
      const m = new RegExp('^' + NUM + ' (\\+|−) ' + NUM + ' \\[\\] ' + NUM + ' (\\+|−) ' + NUM + '$').exec(p.frame);
      const L = [n(m[1]), m[2], n(m[3])], R = [n(m[4]), m[5], n(m[6])], lv = calc(...L), rv = calc(...R);
      if (p.picture) {
        const side = (name, s) => { const g = H.part(p.picture, name), red = H.countFill(g, /<rect[^>]*fill="#e63946"/g), yel = H.countFill(g, /<rect[^>]*fill="#ffd23f"/g), xs = H.countFill(g, XS);
          return s[1] === '+' ? red === s[0] && yel === s[2] && !xs : red === s[0] && xs === s[2] && !yel; };
        H.ok(side('left', L) && side('right', R), 'addsub_compare: the cube trains match both sides');
      }
      const big = Math.max(L[0], L[2], R[0], R[2]);
      const shared = L[1] === R[1] && L[0] === R[0] || L[1] === '+' && R[1] === '+' && [L[0], L[2]].some((v) => v === R[0] || v === R[2]);
      return { answer: [lv > rv ? '>' : lv < rv ? '<' : '='], score: [big <= 5 ? 0 : big <= 10 ? 1 : big <= 19 ? 2 : nd(big) + 1, shared ? 1 : 0] };
    },
    addsub_three(p) {
      const nums = p.frame.replace(' = []', '').split(' + ').map(Number);
      let bond = false;
      for (let i = 0; i < nums.length; i++) for (let j = i + 1; j < nums.length; j++) if ((nums[i] + nums[j]) % 10 === 0) bond = true;
      const d = Math.max(...nums.map(nd)), hard = d === 1 ? !bond : nums.some((x) => x % 10);
      return { answer: [String(nums.reduce((a, b) => a + b))], score: [d, nums.length, hard ? 1 : 0] };
    },
    addsub_double(p, H) {
      // the forms: 4 + 4 = []; Double 4 is []. (addsub_doubleis); Double 4 is []. and 4 + 4 = [] (addsub_doubleis2)
      const w = /^Double (\d+) is \[\]\.(?:\n(\d+) \+ (\d+) = \[\])?$/.exec(p.frame);
      const m = w ? [w[0], w[1], w[2] || w[1]] : /^(\d+) \+ (\d+) = \[\]$/.exec(p.frame), a = +m[1];
      if (w && w[2]) H.ok(+w[2] === a && +w[3] === a, 'addsub_doubleis2: the same number in both sentences');
      H.ok(+m[2] === a, 'addsub_double: both numbers the same');
      H.ok(p.type === 'addsub_double' ? !w : p.type === 'addsub_doubleis' ? w && !w[2] : w && !!w[2], 'addsub_double: the lesson form');
      if (w) return { answer: w[2] ? [String(2 * a), String(2 * a)] : [String(2 * a)], score: [[3, 6, 10, 20, 99].findIndex((x) => a <= x)] };
      if (p.picture) H.ok(H.countFill(H.part(p.picture, 'left'), RED) === a && H.countFill(H.part(p.picture, 'right'), YEL) === a, 'addsub_double: two equal groups drawn');
      return { answer: [String(2 * a)], score: [[3, 6, 10, 20, 99].findIndex((x) => a <= x)] };
    },
    addsub_moreless(p, H) {
      const m = /^(1|10|100) (more|less) than ([\d,]+) is \[\]$/.exec(p.frame), d = +m[1], more = m[2] === 'more', N = n(m[3]);
      let ans;
      if (d === 100) {
        H.ok(H.readBlocks(p.picture) === N, 'addsub_moreless: the blocks show the start number');
        ans = more ? N + 100 : N - 100;
      } else {
        // read the hundred square: every numbered cell, the start cell and the "?" cell; the ? cell's number comes from its row
        const cells = [...p.picture.matchAll(/<g data-part="(start|target|cell)"><rect x="([\d.]+)" y="([\d.]+)"[^>]*\/><text[^>]*>([^<]+)<\/text><\/g>/g)]
          .map((x) => ({ kind: x[1], c: Math.round(+x[2] / 46), r: Math.round(+x[3] / 46), t: x[4] }));
        const nums = cells.filter((c) => c.kind !== 'target'), tg = cells.filter((c) => c.kind === 'target'), st = cells.filter((c) => c.kind === 'start');
        H.ok(tg.length === 1 && tg[0].t === '?' && st.length === 1 && n(st[0].t) === N, 'addsub_moreless: one start cell and one ? cell');
        const first = n(nums[0].t) - nums[0].c - 10 * nums[0].r;
        H.ok(first % 10 === 1 && nums.every((c) => n(c.t) === first + c.c + 10 * c.r) && cells.length % 10 === 0, 'addsub_moreless: the hundred square rows count on in ones and tens');
        ans = first + tg[0].c + 10 * tg[0].r;
        H.ok(ans - N === (more ? d : -d), 'addsub_moreless: the ? cell is the right number of steps away');
      }
      const hi = Math.max(N, ans);
      return { answer: [H.fmt(ans)], score: [d === 1 ? 0 : d === 10 ? 1 : 2, d === 1 ? (hi <= 10 ? 0 : hi <= 20 ? 1 : 2) : d === 10 && hi > 100 ? 1 : 0] };
    },
    addsub_lessmore(p, H) {
      const m = /^Find (1|10|100) less and \1 more than ([\d,]+)\.$/.exec(p.prompt), d = +m[1], N = n(m[2]);
      const pic = p.picture;
      H.ok(n(texts(H.part(pic, 'start'))[0]) === N, 'addsub_lessmore: the start number is in the middle of the line');
      H.ok(texts(H.part(pic, 'labless'))[0] === '−' + H.fmt(d) && texts(H.part(pic, 'labmore'))[0] === '+' + H.fmt(d), 'addsub_lessmore: the hops are labelled with the step');
      const hop = (name) => { const g = /data-from="([\d.]+)" data-to="([\d.]+)"/.exec(H.part(pic, name)); return [+g[1], +g[2]]; };
      const slots = [...pic.matchAll(/<foreignObject data-slot="(\d)" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"/g)].map((x) => +x[2] + +x[3] / 2);
      const hl = hop('hopless'), hm = hop('hopmore');
      H.ok(slots.length === 2 && slots[0] === hl[1] && slots[1] === hm[1], 'addsub_lessmore: each answer box sits where its hop lands');
      const mid = +(/<g data-part="start"><text x="([\d.]+)"/.exec(pic)[1]);
      H.ok(hl[0] === mid && hm[0] === mid && hl[1] < mid && hm[1] > mid && Math.abs((mid - hl[1]) - (hm[1] - mid)) < 1, 'addsub_lessmore: both hops start at the middle, the same length, one each way');
      H.ok(/stroke="#C62828"/.test(H.part(pic, 'hopless')) && /stroke="#2E7D32"/.test(H.part(pic, 'hopmore')), 'addsub_lessmore: minus hop red, plus hop green');
      H.ok(p.meta.slots === 2 && p.frame === '', 'addsub_lessmore: the boxes are in the picture');
      const hi = N + d;
      return { answer: [H.fmt(N - d), H.fmt(hi)], score: [d === 1 ? (hi <= 20 ? 0 : 1) : d === 10 && hi <= 100 ? 2 : 3, d === 100 ? 1 : 0, hi <= 10 ? 0 : 1] };
    },
    addsub_pwmodel(p, H) {
      const pic = p.picture, tx = (name) => texts(H.part(pic, name))[0];
      const w = n(tx('whole')), circle = (name) => /<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"/.exec(H.part(pic, name)).slice(1).map(Number);
      const slots = [...pic.matchAll(/<foreignObject data-slot="(\d)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/g)].map((x) => [+x[2] + +x[4] / 2, +x[3] + +x[5] / 2, +x[4], +x[5]]);
      const given = ['part1', 'part2'].map((k) => tx(k)), empty = given.map((g) => g == null);
      H.ok(p.prompt === 'Complete the part-whole model.' && p.frame === '' && p.meta.slots === slots.length, 'addsub_pwmodel: the boxes are in the picture');
      H.ok(slots.length === empty.filter(Boolean).length && slots.length >= 1 && empty[1], 'addsub_pwmodel: one box in each empty part circle');
      ['part1', 'part2'].filter((k, i) => empty[i]).forEach((k, i) => {
        const c = circle(k), sl = slots[i];
        H.ok(Math.abs(sl[0] - c[0]) < 0.5 && Math.abs(sl[1] - c[1]) < 0.5 && Math.hypot(sl[2] / 2, sl[3] / 2) <= c[2], 'addsub_pwmodel: the box sits inside its part circle');
      });
      const wc = circle('whole'), p1 = circle('part1'), p2 = circle('part2');
      H.ok(wc[1] < p1[1] && p1[1] === p2[1] && p1[0] < wc[0] && wc[0] < p2[0], 'addsub_pwmodel: the whole on top, the parts below');
      const unit = w >= 100 ? 100 : 10;
      let ans;
      if (slots.length === 2) ans = [H.fmt(w - w % unit), H.fmt(w % unit)];
      else { const a = n(given[0]); H.ok(a % unit === 0 && a > 0 && a < w, 'addsub_pwmodel: the given part is a whole number of ' + (unit === 100 ? 'hundreds' : 'tens')); ans = [H.fmt(w - a)]; }
      H.ok(ans.every((x) => n(x) > 0), 'addsub_pwmodel: every part is more than 0');
      return { answer: ans, score: [w < 20 ? 0 : w < 100 ? 1 : 2, w < 20 ? slots.length - 1 : 2 - slots.length] };
    },
    addsub_factfamily(p, H) {
      const pm = /^Complete the fact family for ([\d,]+), ([\d,]+) and ([\d,]+)\.$/.exec(p.prompt), a = n(pm[1]), b = n(pm[2]), w = n(pm[3]);
      H.ok(a + b === w, 'addsub_factfamily: the parts make the whole');
      const t = texts(p.picture);
      H.ok(t.map(n).sort((x, y) => x - y).join() === [a, b, w].sort((x, y) => x - y).join() && n(texts(H.part(p.picture, 'whole'))[0]) === w, 'addsub_factfamily: the part-whole model shows the whole and both parts');
      const lines = p.frame.split('\n');
      H.ok(lines.length === 4, 'addsub_factfamily: four facts');
      const ans = lines.map((L) => {
        let m = /^([\d,]+) \+ \[\] = ([\d,]+)$/.exec(L);
        if (m) return n(m[2]) - n(m[1]);
        m = /^([\d,]+) − ([\d,]+) = \[\]$/.exec(L);
        return n(m[1]) - n(m[2]);
      });
      return { answer: ans.map((x) => H.fmt(x)), score: [w <= 5 ? 0 : w <= 10 ? 1 : w <= 20 ? 2 : nd(w) + 1] };
    },
    addsub_estimate(p, H) {
      const m = /^Estimate ([\d,]+) (\+|−) ([\d,]+)\. Round to the nearest ([\d,]+)\.$/.exec(p.prompt), a = n(m[1]), op = m[2], b = n(m[3]), u = n(m[4]);
      H.ok(u === (Math.max(nd(a), nd(b)) <= 2 ? 10 : Math.max(nd(a), nd(b)) === 3 ? 100 : 1000), 'addsub_estimate: rounds to the place the lessons use');
      H.ok(p.frame === '[] ' + op + ' [] = []', 'addsub_estimate: the frame has the sign');
      const rnd = (x) => { const lo = x - (x % u); return x % u >= u / 2 ? lo + u : lo; };
      const ra = rnd(a), rb = rnd(b);
      return { answer: [H.fmt(ra), H.fmt(rb), H.fmt(calc(ra, op, rb))], score: [String(u).length, Math.max(nd(a), nd(b))] };
    },
    addsub_change(p, H) {
      const add = p.prompt === 'How many were added?';
      H.ok(add || p.prompt === 'How many were taken away?', 'addsub_change: the question verb');
      let m = /^(\d+) (\+|−) \[\] = (\d+)$/.exec(p.frame), f, now;
      if (m) { f = +m[1]; now = +m[3]; H.ok((m[2] === '+') === add, 'addsub_change: the sign matches the question'); }
      else { m = /^First (\d+)\. Now (\d+)\.$/.exec(p.frame); f = +m[1]; now = +m[2]; }
      const F1 = H.part(p.picture, 'first'), N1 = H.part(p.picture, 'now');
      const red = (g) => H.countFill(g, RED), yel = (g) => H.countFill(g, YEL), xs = (g) => H.countFill(g, XS);
      H.ok(red(F1) === f && !yel(F1) && !xs(F1), 'addsub_change: the first frame shows the first number');
      let c;
      if (add) { c = yel(N1); H.ok(red(N1) === f && red(N1) + c === now && !xs(N1), 'addsub_change: the now frame keeps the first ones and shows the added ones'); }
      else { c = xs(N1); H.ok(red(N1) === f && !yel(N1) && red(N1) - c === now, 'addsub_change: the now frame crosses out the ones taken away'); }
      return { answer: [String(c)], score: [Math.max(f, now) <= 5 ? 0 : 1, c >= 3 ? 1 : 0] };
    },
    addsub_balance(p, H) {
      const f = p.frame.replace(/,/g, '');
      let m = /^(\d+) (\+|−) (\d+) = (\d+) (\+|−) \[\]$/.exec(f), a, b, op, x;
      if (m) { a = +m[1]; op = m[2]; b = +m[3]; const c = +m[4]; H.ok(m[5] === op, 'addsub_balance: the same sign on both sides'); x = op === '+' ? a + b - c : c - (a - b); }
      else { m = /^(\d+) − (\d+) = \[\] − (\d+)$/.exec(f); a = +m[1]; op = '−'; b = +m[2]; x = a - b + +m[3]; }
      if (p.picture) {
        const w = (name) => +/width="([\d.]+)"/.exec(H.part(p.picture, name))[1], c = +m[4];
        const T = w('top1') + w('top2'), B = w('bottom1') + w('bottom2');
        H.ok(Math.abs(T - B) < 0.05 && Math.abs(w('top1') / T - a / (a + b)) < 0.002 && Math.abs(w('bottom1') / B - c / (a + b)) < 0.002, 'addsub_balance: two equal bars with parts sized by the numbers');
        H.ok(texts(H.part(p.picture, 'bottom2'))[0] === '?' && n(texts(H.part(p.picture, 'top1'))[0]) === a, 'addsub_balance: the bar labels match');
      }
      H.ok(x > 0, 'addsub_balance: a positive missing number');
      return { answer: [H.fmt(x)], score: [nd(a), op === '+' ? 0 : 1] };
    },
    addsub_add(p, H) {
      // a bare calculation (Find 38 + 5.) or "The difference between 7 and 4 is []." (addsub_diffis)
      let m = /^([\d,]+) (\+|−) ([\d,]+) = \[\]$/.exec(p.frame), a, b, op;
      if (m) {
        a = n(m[1]); op = m[2]; b = n(m[3]);
        H.ok(p.prompt === 'Find ' + m[1] + ' ' + op + ' ' + m[3] + '.' && !p.picture, 'addsub_add: the lesson form, one line');
        H.ok(/^addsub_add/.test(p.type) ? op === '+' : op === MINUS, 'addsub_add/sub: the operation of the type');
      } else {
        m = /^The difference between ([\d,]+) and ([\d,]+) is \[\]\.$/.exec(p.frame);
        H.ok(p.type === 'addsub_diffis' && p.prompt === 'Find the difference.', 'addsub_diffis: the lesson form');
        a = Math.max(n(m[1]), n(m[2])); b = Math.min(n(m[1]), n(m[2])); op = MINUS;
      }
      const ans = calc(a, op, b), add = op === '+', top = add ? ans : a, other = add ? Math.min(a, b) : b;
      H.ok(ans >= 0 && b > 0, 'addsub_add: a whole-number answer');
      let rank;
      if (top <= 5) rank = 0; else if (top <= 10) rank = 1;
      else if (top <= 20) { rank = 2; H.ok(add ? a < 10 && b < 10 : a - b < 10, 'addsub_add: a fact within 20 crosses 10'); }
      else if (other < 10) rank = 3 + ((add ? Math.max(a, b) % 10 + other >= 10 : a % 10 < b) ? 1 : 0);
      else if (other % 10 === 0 || add && Math.max(a, b) % 10 === 0) rank = 5;
      else if (Math.max(a, b) > 99) {
        rank = 8;
        const t1 = Math.floor(a / 10) % 10, t2 = Math.floor(b / 10) % 10;
        H.ok(Math.min(a, b) <= 99 && (add ? a % 10 + b % 10 >= 10 && t1 + t2 + 1 < 10 : a % 10 < b % 10 && t1 - 1 >= t2), 'addsub_add: a 3-digit and a 2-digit number, one exchange in the ones');
      } else rank = 6 + ((add ? a % 10 + b % 10 >= 10 : a % 10 < b % 10) ? 1 : 0);
      const fam = p.type.replace(/^addsub_/, '');
      if (/2x?$/.test(fam)) H.ok(rank >= 5, 'addsub_add2: two 2-digit numbers');
      else if (fam !== 'diffis') H.ok(rank <= 4, 'addsub_add: a fact, or a 2-digit number and ones');
      H.ok(Math.max(a, b, ans) <= 999, 'addsub_add: 3-digit numbers at most (bigger ones are column problems)');
      return { answer: [H.fmt(ans)], score: [rank] };
    },
    addsub_whole(p, H) {
      const tx = (name) => texts(H.part(p.picture, name))[0];
      H.ok(tx('whole') === '?', 'addsub_whole: the whole circle shows ?');
      const a = n(tx('part1')), b = n(tx('part2')), w = a + b;
      if (p.type === 'addsub_wholefirst') H.ok(p.frame === '[] = ' + tx('part1') + ' + ' + tx('part2') && p.prompt === 'Put the whole first. Complete.', 'addsub_wholefirst: the whole first, the parts of the picture');
      else if (p.type === 'addsub_wholeparts') H.ok(p.frame === 'The whole is [].' && p.prompt === 'The parts are ' + tx('part1') + ' and ' + tx('part2') + '. Write the whole.', 'addsub_wholeparts: the parts in the words match the picture');
      else H.ok(p.frame === 'The whole is [].' && p.prompt === 'Find the whole.', 'addsub_whole: the lesson form');
      H.ok(a > 0 && b > 0 && a !== b, 'addsub_whole: two different parts');
      const rank = w <= 5 ? 0 : w <= 10 ? 1 : w <= 20 ? 2 : w <= 99 ? 3 : a % 10 === 0 && b % 10 === 0 ? 4 : 5;
      return { answer: [H.fmt(w)], score: [rank] };
    },
    addsub_kcolumn(p, H) {
      const top = texts(H.part(p.picture, 'ctop')), bot = texts(H.part(p.picture, 'cbot')), a = +top[0], op = bot[0], b = +bot[1];
      H.ok(top.length === 1 && bot.length === 2 && (op === '+' || op === MINUS), 'addsub_kcolumn: the column shows a, the sign and b');
      const pic = p.picture.indexOf('data-part="row1"') >= 0;
      H.ok(p.prompt === (pic ? 'Count. Write the answer.' : 'Write the answer.'), 'addsub_kcolumn: the lesson words');
      let ans = calc(a, op, b);
      if (pic) {
        const r1 = H.part(p.picture, 'row1'), r2 = H.part(p.picture, 'row2'), red = H.countFill(r1, RED), xs = H.countFill(r1, XS), yel = H.countFill(r2, YEL);
        H.ok(red === a && (op === '+' ? yel === b && xs === 0 : xs === b && yel === 0), 'addsub_kcolumn: the objects show the column sum');
        ans = op === '+' ? red + yel : red - xs;
      }
      H.ok(Math.max(a, b, ans) <= 5 && ans >= 0, 'addsub_kcolumn: within 5');
      return { answer: [String(ans)], score: [pic ? (Math.max(a, ans) <= 3 ? 0 : 1) : 2] };
    }
  },
  params: {
    addsub_objects: [{ op: '+' }, { op: '−' }],
    addsub_numberline: [{ op: '+' }, { op: '−' }, { op: '+', unit: 10, grades: ['G2'] }, { op: '−', unit: 10, grades: ['G2'] }, { op: '+', tier: 5, grades: ['G2'] }, { op: '−', tier: 5, grades: ['G2'] },
      { op: '−', lead: 'Use the number line. Complete the subtraction.' }, { op: '+', lead: 'Count on from {a}. Find {a} + {b}.' }, { op: '−', lead: 'Use the number line. Find {a} − {b}.' }],
    addsub_bond: [{}, { tier: 5, grades: ['G2'] }, { lead: 'The whole is {w}. One part is {a}. Find the other part.' }, { lead: 'Find how many more make {w}.', tier: 5, grades: ['G2'] }],
    addsub_missing: [{}, { tier: 9, grades: ['G4'] }],
    addsub_three: [{}, { tier: 4, grades: ['G2'] }],
    addsub_compare: [{}, { tier: 1, grades: ['G1'] }],
    addsub_moreless: [{ op: 'more' }, { op: 'less' }],
    addsub_change: [{ op: '+' }, { op: '−' }],
    addsub_estimate: [{ op: '+' }, { op: '−' }],
    addsub_balance: [{}, { op: '+' }, { op: '−' }],
    addsub_tens: [{ op: '+', unit: 1 }, { op: '−', unit: 1 }, { op: '+', unit: 10 }, { op: '−', unit: 10 }, { op: '+', unit: 100, grades: ['G2'] }, { op: '−', unit: 100, grades: ['G2'] }],
    addsub_column: [{ op: '+' }, { op: '−' }, { op: '−', tier: 10, grades: ['G4'] }, { op: '+', tier: 3, grades: ['G3'] }]
  },
  // the common mistake in the key is a different number from the answer (a mistake that gives the answer is no mistake)
  extra(H, runs) {
    const R = H.R;
    for (const type of Object.keys(R.TYPES).filter((t) => /^addsub_/.test(t))) for (const grade of R.TYPES[type].grades) for (const lv of ['easier', 'same', 'harder'])
      for (let seed = 1; seed <= Math.max(5, runs / 3); seed++) {
        const p = R.generate(type, { grade }, lv, seed), m = /^([\d,]+|[<>=])/.exec(p.key.mistake);
        H.ok(!!m && m[1].replace(/,/g, '') !== p.answerParts[p.answerParts.length - 1], type + ': the common mistake differs from the answer');
      }
  },
  pages: [
    [[{ type: 'addsub_objects', params: { grade: 'K', op: '+' } }, { type: 'addsub_bond', params: { grade: 'K' } }], { count: 8, level: 'mixed' }],
    [[{ type: 'addsub_column', params: { grade: 'G3', op: '−' } }], { count: 10, level: 'same' }],
    [[{ type: 'addsub_moreless', params: { grade: 'G1' } }, { type: 'addsub_factfamily', params: { grade: 'G1' } }], { count: 8, level: 'mixed' }],
    [[{ type: 'addsub_change', params: { grade: 'PK' } }], { count: 6, level: 'mixed' }],
    [[{ type: 'addsub_lessmore', params: { grade: 'G1' } }], { count: 6, level: 'mixed' }],
    [[{ type: 'addsub_estimate', params: { grade: 'G4' } }, { type: 'addsub_balance', params: { grade: 'G4' } }], { count: 8, level: 'mixed' }],
    [[{ type: 'addsub_numberline', params: { grade: 'G1', op: '−' } }, { type: 'addsub_missing', params: { grade: 'G1' } }, { type: 'addsub_three', params: { grade: 'G1' } }], { count: 9, layout: 'sections' }]
  ]
};

// ------------------------------------------------------------ round 1 (L2, 11 Dec): the variants share their base's solver
const S = module.exports.solve;
S.addsub_bondwf = S.addsub_bondmake = S.addsub_bond;
S.addsub_doubleis = S.addsub_doubleis2 = S.addsub_double;
S.addsub_counton = S.addsub_countback = S.addsub_numberline;
S.addsub_sub = S.addsub_diffis = S.addsub_add2 = S.addsub_add2x = S.addsub_sub2 = S.addsub_sub2x = S.addsub_add;
S.addsub_wholefirst = S.addsub_wholeparts = S.addsub_whole;

// True or False / Yes or No for a fact said in words (check_asdiff, check_asbond). The solver reads the
// claim and works out whether it is true; the choices (A True, B False or A Yes, B No) must have exactly that one right.
function solveTF(p, H) {
  const f = p.frame;
  let m, truth, score;
  if ((m = /^The difference between ([\d,]+) and ([\d,]+) is ([\d,]+)\.$/.exec(f))) {
    const a = n(m[1]), b = n(m[2]), hi = Math.max(a, b);
    truth = Math.abs(a - b) === n(m[3]); score = [hi <= 10 ? 0 : hi <= 20 ? 1 : 2];
  } else if ((m = /^([\d,]+) and ([\d,]+) (?:are a bond to (5|10)|are complements to (100|1,000))\.$/.exec(f))) {
    const a = n(m[1]), b = n(m[2]), N = n(m[3] || m[4]);
    if (H && H.ok) H.ok(p.steps[0].change === H.fmt(a) + ' + ' + H.fmt(b) + ' = ' + H.fmt(a + b), 'check_asbond: the first step adds the two numbers of the claim');
    truth = a + b === N; score = [N === 5 ? 0 : N === 10 ? 1 : N === 1000 ? 4 : a % 10 === 0 ? 2 : 3];
  } else throw new Error('check_as: unknown claim ' + f);
  const items = p.choices.items, right = items.indexOf(truth ? items[0] : items[1]);
  return { truth, right, answer: [['A', 'B'][right]], correct: [right], score };
}
S.check_asdiff = S.check_asbond = solveTF;
// strands_test.js checkProblem checks choice cards too (solver's right === choices.right); the extra checks below add the card's own rules
Object.assign(module.exports.params, { check_asdiff: [{}, { ask: 'yesno' }], check_asbond: [{}, { ask: 'yesno' }] });
const extra0 = module.exports.extra;
module.exports.extra = function (H, runs) {
  const R = H.R, BANNED = /\btest\b|\bTA\b|—|colour|favourite|centre|metre|litre|grey|behaviour|neighbour/i;
  extra0.call(this, H, runs);
  for (const type of ['check_asdiff', 'check_asbond']) for (const grade of R.TYPES[type].grades) for (const ask of [undefined, 'yesno']) {
    const P = ask ? { grade, ask } : { grade }, what = type + ' ' + grade + ' ' + (ask || 'tf');
    const lv = R.levelTier(type, P, 'same'), nT = R.tiers(type, P).length;
    let truths = 0;
    for (let seed = 1; seed <= runs; seed++) {
      const ps = ['easier', 'same', 'harder'].map((l) => R.generate(type, P, l, seed)), ss = ps.map(solveTF);
      ps.forEach((p, i) => {
        const s = ss[i], c = p.choices;
        H.ok(c.style === 'list' && c.items.join() === (ask ? 'Yes,No' : 'True,False') && c.letters.join() === 'A,B', what + ': A ' + c.items[0] + ', B ' + c.items[1]);
        H.ok(s.right === c.right && p.answer === s.answer[0] && p.boxes.length === 0, what + ': exactly the one right choice');
        H.ok(p.prompt === (ask ? 'Is ' + /^(\w+) says:$/.exec(p.story)[1] + ' right?' : 'True or False?'), what + ': the lesson question');
        H.ok(R.kit.NAMES.some((x) => p.story === x + ' says:'), what + ': a checked Qatar name says it');
        H.ok(c.why[1 - c.right] && !c.why[c.right], what + ': the wrong choice names the mistake');
        H.ok(p.steps.length >= 2 && p.steps.length <= 6 && p.steps.every((st) => st.text.split(' ').length <= 12 && st.say && st.change != null), what + ': short steps with teacher words');
        H.ok(p.steps[p.steps.length - 1].change === c.items[c.right], what + ': the last step gives the answer');
        H.ok(!BANNED.test([p.prompt, p.story, p.frame, p.key.mistake].concat(p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)).join(' ')), what + ': US spelling, no banned words');
        if (i === 1 && s.truth) truths++;
      });
      if (lv.same > 0) H.ok(H.lt(ss[0].score, ss[1].score), what + ': easier is easier than same');
      if (lv.same < nT - 1) H.ok(H.lt(ss[1].score, ss[2].score), what + ': harder is harder than same');
      if (seed <= 5) H.ok(JSON.stringify(R.generate(type, P, 'same', 'v' + seed)) === JSON.stringify(ps[1]), what + ': same code, same problem');
    }
    H.ok(truths > runs * 0.2 && truths < runs * 0.8, what + ': true and false mixed');
    const sigs = new Set(); for (let seed = 1; seed <= 20; seed++) sigs.add(R.signature(R.generate(type, P, 'same', seed)));
    H.ok(sigs.size >= 3, what + ': codes give new problems');
  }
};

// ------------------------------------------------------------ round 3 (job 5b, 18 Dec)
function calcKind(a, op, b) {
  const big = Math.max(a, b), small = Math.min(a, b);
  if (op === '+' ? a + b <= 10 : a <= 10) return 'w10';
  if (op === '+' ? a + b <= 20 : a <= 20) return 'w20';
  if (big <= 99) return small < 10 ? '2d1' : small % 10 === 0 ? '2d10' : '2d2';
  const D = String(big).length;
  if (D >= 5) return '5d';
  if (D === 4) return '4d';
  if (small < 10) return '3d1';
  if (small % 10 === 0 && small < 100) return '3d10';
  return small < 100 ? '3d2' : '3d3';
}
const PICK_K = ['w10', 'w20', '2d1', '2d10', '3d1', '3d10', '2d2', '3d2', '3d3', '4d', '5d'];
function exchCount(a, b, op) {
  let n = 0, c = 0;
  for (let k = 0; k < Math.max(nd(a), nd(b)); k++) {
    const x = Math.floor(a / 10 ** k) % 10, y = Math.floor(b / 10 ** k) % 10;
    if (op === '+') { c = x + y + c >= 10 ? 1 : 0; } else { c = x - c < y ? 1 : 0; }
    n += c;
  }
  return n;
}
Object.assign(S, {
  addsub_sentence(p, H) {
    const pic = p.picture;
    let a, b, take;
    if (/number line/.test(pic)) {
      const labels = [...pic.matchAll(/<text x="([\d.]+)"[^>]*>([\d,]+)<\/text>/g)].map((x) => ({ x: +x[1], v: n(x[2]) }));
      const l0 = labels[0], l1 = labels[labels.length - 1], val = (x) => l0.v + (x - l0.x) * (l1.v - l0.v) / (l1.x - l0.x);
      a = Math.round(val(+/<g data-part="start"><circle cx="([\d.]+)"/.exec(pic)[1]));
      b = (pic.match(/<g data-part="hop">/g) || []).length; take = true;
      H.ok(/jumps/.test(p.prompt), 'addsub_sentence: a number line goes with the jumps');
    } else {
      const red = H.countFill(pic, RED), yel = H.countFill(pic, YEL), xs = H.countFill(pic, XS);
      take = xs > 0;
      if (take) { a = red; b = xs; H.ok(yel === 0, 'addsub_sentence: take away has one color'); } else { a = red; b = yel; }
    }
    const f = p.frame, w = take ? a : a + b;
    H.ok(take ? f === '[] − [] = []' : /^(\[\] \+ \[\] = (\[\]|\d+)|\[\] = \[\] \+ \[\])$/.test(f), 'addsub_sentence: the frame fits the picture');
    let ans;
    if (take) ans = [a, b, a - b];
    else if (f === '[] = [] + []') ans = [w, a, b];
    else if (/= \d+$/.test(f)) { H.ok(+f.split('= ')[1] === w, 'addsub_sentence: the bond whole matches the counters'); ans = [a, b]; }
    else ans = [a, b, w];
    const pn = (p.prompt.match(/\d+/g) || []).map(Number);
    H.ok(!pn.length || (pn[0] === a && pn[1] === b), 'addsub_sentence: the words name the picture numbers');
    return { answer: ans.map(String), score: [w <= 5 ? 0 : w <= 10 ? 1 : 2] };
  },
  addsub_takenow(p, H) {
    const red = H.countFill(p.picture, RED), xs = H.countFill(p.picture, XS), pn = p.prompt.match(/\d+/g).map(Number);
    H.ok(pn[0] === red && pn[1] === xs, 'addsub_takenow: the words and the picture show the same numbers');
    H.ok(p.frame === 'Now there are [].', 'addsub_takenow: the lesson sentence');
    const one = pn[1] === 1;
    H.ok(!/\b1 (?:apples|cookies|balls|counters|frogs|birds|cars)\b|\b1 were\b|\b1 (?:are|fly|jump|get|drive)\b/.test(p.prompt) && (one || !/\b(?:is|flies|jumps|gets|drives|was)\b/.test(p.prompt.replace(/^First there were \d+\. /, ''))), 'addsub_takenow: one or many: the verb agrees');
    return { answer: [String(red - xs)], score: [red <= 5 ? 0 : red <= 10 ? 1 : 2] };
  },
  addsub_exch(p, H) {
    const m = /^([\d,]+) (\+|−) ([\d,]+) = \[\]\nHow many exchanges\? \[\]$/.exec(p.frame), a = n(m[1]), op = m[2], b = n(m[3]);
    const pm = /([\d,]+) (\+|−) ([\d,]+)/.exec(p.prompt);
    H.ok(pm && n(pm[1]) === a && pm[2] === op && n(pm[3]) === b, 'addsub_exch: the words name this calculation');
    H.ok(op === '+' || a > b, 'addsub_exch: a positive answer');
    const k = nd(a) === 2 ? 0 : nd(a) === 3 && nd(b) === 2 ? 1 : nd(a) === 3 ? 2 : 3;
    return { answer: [H.fmt(calc(a, op, b)), String(exchCount(a, b, op))], score: [k] };
  },
  addsub_pick(p, H) {
    let res, k, m;
    if ((m = /([\d,]+) \+ \? = ([\d,]+)/.exec(p.prompt))) { res = n(m[2]) - n(m[1]); k = 10 + String(n(m[2])).length; }
    else if ((m = /difference between ([\d,]+) and ([\d,]+)/.exec(p.prompt))) { const a = n(m[1]), b = n(m[2]); res = Math.abs(a - b); k = PICK_K.indexOf(calcKind(Math.max(a, b), '−', Math.min(a, b))); }
    else { m = /([\d,]+) (\+|−) ([\d,]+)/.exec(p.prompt); const a = n(m[1]), b = n(m[3]); res = calc(a, m[2], b); k = /^100+$/.test(String(a)) && m[2] === '−' ? 10 + String(a).length : PICK_K.indexOf(calcKind(a, m[2], b)); }
    const its = p.choices.items, right = its.indexOf(H.fmt(res));
    H.ok(right >= 0 && its.filter((x) => x === H.fmt(res)).length === 1 && new Set(its).size === its.length, 'addsub_pick: exactly one choice is the answer');
    H.ok(its.every((x) => n(x) > 0), 'addsub_pick: every choice is a whole number');
    return { right, answer: [p.choices.style === 'circle' ? H.fmt(res) : 'ABCD'[right]], score: [k] };
  }
});
module.exports.leak = Object.assign(module.exports.leak || {}, {
  // the words may say the numbers of the picture (7 counters, 2 taken away): only the number worked out must not show
  addsub_sentence(p, text) {
    // (a number line's labels are its scale, data-scale="1": the start or the landing may sit on a label)
    const toks = (text.replace(/<[^>]+>/g, ' ') && [p.story, p.prompt, p.frame.replace(/\[\]/g, ' '), p.picture.replace(/<text[^>]*data-scale="1"[^>]*>[^<]*<\/text>/g, '').replace(/<[^>]+>/g, ' ')].join(' ')).match(/\d+/g) || [];
    return p.meta.res == null ? p.answerParts.some((x) => toks.filter((t) => t === x).length > (p.frame.endsWith(' ' + x) ? 1 : 0)) : toks.includes(String(p.meta.res));
  }
});
Object.assign(module.exports.params, {
  addsub_sentence: [{ form: 'add' }, { form: 'take' }, { form: 'jumps' }, { form: 'wf' }, { form: 'ten' }, { form: 'take', lead: '{a} counters. {b} {are} taken away. Write the subtraction.' }, { form: 'add', lead: 'The parts are {a} and {b}. Write the number sentence.' }],
  addsub_takenow: [{}, { obj: 'frogs' }, { obj: 'apples', form: 'cross' }, { obj: 'cookies', form: 'cross2' }, { form: 'first' }, { obj: 'children on the bus' }],
  addsub_exch: [{ op: '+' }, { op: '−' }, { op: '+', lead: 'Work out {a} + {b}. How many exchanges?' }],
  addsub_pick: [{ op: '−', style: 'circle', nc: 4 }, { op: '−', nc: 4 }, { op: '+', nc: 3 }, { form: 'comp', nc: 4, grades: ['G4'] }, { form: 'from', nc: 4, grades: ['G4'] }, { form: 'diff', nc: 3, grades: ['K', 'G1'] }, { op: '−', lead: 'Find {a} − {b}. Circle the correct answer.' }]
});
module.exports.pages.push(
  [[{ type: 'addsub_sentence', params: { grade: 'K', form: 'add' } }], { count: 8, level: 'same' }],
  [[{ type: 'addsub_takenow', params: { grade: 'K', obj: 'frogs' } }], { count: 8, level: 'same' }],
  [[{ type: 'addsub_exch', params: { grade: 'G2', op: '+' } }], { count: 8, level: 'same' }],
  [[{ type: 'addsub_pick', params: { grade: 'G3', op: '−', nc: 4 } }], { count: 8, level: 'same' }]);

// ------------------------------------------------------------ round 3, part 2
Object.assign(S, {
  addsub_same10(p, H) {
    const ls = p.frame.split('\n').map((l) => /^(\d+) \+ (\d+) is the same as (10|20) \+ \[\]$/.exec(l));
    H.ok(ls.every((m) => m && +m[1] < +m[3] && +m[1] + +m[2] > +m[3]), 'addsub_same10: a number that crosses the 10 (or 20)');
    const a = +ls[0][1], k = a > 10 ? 3 : a === 9 && +ls[0][2] <= 4 ? 0 : a >= 8 ? 1 : 2;
    return { answer: ls.map((m) => String(+m[1] + +m[2] - +m[3])), score: [k] };
  },
  addsub_units(p, H) {
    const m = /^(\d+) (ones|tens|hundreds) (\+|−) (\d+) \2 = \[\] \2$/.exec(p.frame), a = +m[1], op = m[3], b = +m[4], res = calc(a, op, b);
    H.ok(res > 0 && b >= 2, 'addsub_units: a positive answer, numbers of 2 or more (tens, not ten)');
    const top = op === '+' ? res : a;
    return { answer: [String(res)], score: [top <= 9 ? 0 : top <= 19 ? 1 : 2] };
  },
  addsub_nextten(p, H) {
    let m = /([\d,]+)(?: \+ \[\] = ([\d,]+)| is \[\]\.|\.$)/.exec(p.frame + ' ' + p.prompt), a;
    m = /(?:after|^) ?([\d,]+)/.exec(p.frame.indexOf('after') >= 0 ? p.frame : p.frame.indexOf('+') >= 0 ? p.frame : p.prompt.replace('Write the next 10 after ', ''));
    a = n(m[1]);
    const T = (Math.floor(a / 10) + 1) * 10, d = T - a, k = a < 20 ? 0 : a < 100 ? 1 : 2;
    let ans;
    if (p.choices) { const right = p.choices.items.indexOf(String(d)); H.ok(right >= 0 && p.choices.items.filter((x) => x === String(d)).length === 1, 'addsub_nextten: one right choice'); return { right, answer: ['ABC'[right]], score: [k] }; }
    if (p.frame === '[]') ans = [H.fmt(T)];
    else if (/^The next 10 after/.test(p.frame)) ans = [H.fmt(T), String(d), H.fmt(T)];
    else { H.ok(n(/= ([\d,]+)$/.exec(p.frame)[1]) === T, 'addsub_nextten: the frame ends on the next 10'); ans = [String(d)]; }
    return { answer: ans, score: [k] };
  },
  addsub_pair(p, H) {
    const ls = p.frame.split('\n').map((l) => /^([\d,]+) (\+|−) ([\d,]+) = \[\]$/.exec(l)), v = ls.map((m) => [n(m[1]), m[2], n(m[3])]);
    const pm = v[1][1] === '−', swap = !pm && v[0][0] === v[1][2] && v[0][2] === v[1][0];
    if (pm) H.ok(v[0][0] === v[1][0] && v[0][2] === v[1][2], 'addsub_pair: the same numbers, add then subtract');
    const big = Math.max(v[0][0], v[0][2]), small = Math.min(v[0][0], v[0][2]);
    const ex = exchCount(big, small, '+') + (pm ? exchCount(big, small, '−') : 0) + (!pm && !swap ? exchCount(v[1][0], v[1][2], '+') : 0);
    const k = big < 100 ? (small % 10 === 0 ? 0 : ex ? 2 : 1) : ex ? 4 : 3;
    return { answer: v.map((x) => H.fmt(calc(x[0], x[1], x[2]))), score: [k] };
  },
  addsub_greater(p, H) {
    const vals = p.choices.items.map((x) => { const m = /^([\d,]+) (\+|−) ([\d,]+)$/.exec(x); return calc(n(m[1]), m[2], n(m[3])); });
    const mx = Math.max(...vals), right = vals.indexOf(mx);
    H.ok(vals.filter((x) => x === mx).length === 1, 'addsub_greater: one greatest answer');
    return { right, answer: [p.choices.style === 'circle' ? p.choices.items[right] : 'ABC'[right]], score: [nd(n(p.choices.items[0].split(' ')[0]))] };
  },
  addsub_adjust(p, H) {
    const m = /^Find ([\d,]+) (\+|−) ([\d,]+)\. Round and adjust\.$/.exec(p.prompt), a = n(m[1]), op = m[2], b = n(m[3]);
    const f = /^([\d,]+) (\+|−) ([\d,]+) = \[\]\nSo ([\d,]+) (\+|−) ([\d,]+) = \[\]$/.exec(p.frame);
    H.ok(f && n(f[1]) === a && f[2] === op && n(f[3]) === b + 1 && /^9+$/.test(String(b)), 'addsub_adjust: round the 9s to the next power of 10');
    return { answer: [H.fmt(calc(a, op, b + 1)), H.fmt(calc(a, op, b))], score: [String(b).length] };
  },
  addsub_invpick(p, H) {
    const m = /^([\d,]+) − ([\d,]+) = ([\d,]+)\. Circle the addition/.exec(p.prompt), a = n(m[1]), b = n(m[2]), c = n(m[3]);
    H.ok(a - b === c, 'addsub_invpick: the subtraction is true');
    const sums = p.choices.items.map((x) => x.split(' + ').map(n)), right = sums.findIndex((s) => s[0] + s[1] === a && (s[0] === b || s[0] === c));
    H.ok(sums.filter((s) => s[0] + s[1] === a).length === 1, 'addsub_invpick: one addition makes the whole');
    return { right, answer: [p.choices.items[right]], score: [nd(a)] };
  },
  addsub_pattern3(p, H) {
    const ls = p.frame.split('\n').map((l) => /^([\d,]+) (\+|−) ([\d,]+) = \[\]$/.exec(l));
    H.ok(ls.every((m, i) => n(m[1]) === n(ls[0][1]) && n(m[3]) === n(ls[0][3]) * 10 ** i), 'addsub_pattern3: ones, tens, hundreds of the same digit');
    return { answer: ls.map((m) => H.fmt(calc(n(m[1]), m[2], n(m[3])))), score: [ls.length] };
  }
});
const dbl0 = S.addsub_double;
S.addsub_doubleinv = function (p, H) {
  const m = /^Double \[\] is (\d+)\.$/.exec(p.frame), d = +m[1];
  H.ok(d % 2 === 0, 'addsub_doubleinv: an even double');
  if (p.picture) H.ok(H.countFill(p.picture, RED) === d / 2 && H.countFill(p.picture, YEL) === d / 2, 'addsub_doubleinv: two equal groups in the picture');
  const h = d / 2;
  return { answer: [String(h)], score: [[3, 6, 10, 20, 99].findIndex((x) => h <= x)] };
};
void dbl0;
Object.assign(module.exports.params, {
  addsub_doubleinv: [{}, { lead: 'I double a number. I get {d}. Find the number.' }],
  addsub_same10: [{}, { two: 1 }],
  addsub_units: [{ u: 'tens', op: '+' }, { u: 'ones', op: '−' }, { u: 'hundreds', op: '−' }, { u: 'tens', op: '+', lead: 'Add the tens.' }],
  addsub_nextten: [{ form: 'make' }, { form: 'after' }, { form: 'both' }, { form: 'pick' }],
  addsub_pair: [{ form: 'pm' }, { form: 'swap' }, { form: 'two' }, { form: 'pm', lead: 'Use base 10. Read the symbol first.' }],
  addsub_greater: [{ form: 'two', op: '+' }, { form: 'two', op: '−' }, { form: 'three', op: '+' }],
  addsub_adjust: [{ op: '+' }, { op: '−' }],
  addsub_invpick: [{}, { ask: 'checks' }],
  addsub_pattern3: [{ op: '+' }, { op: '−' }]
});
module.exports.pages.push(
  [[{ type: 'addsub_pair', params: { grade: 'G1', form: 'pm' } }, { type: 'addsub_nextten', params: { grade: 'G1', form: 'make' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'addsub_units', params: { grade: 'G2', u: 'tens', op: '−' } }], { count: 8, level: 'same' }],
  [[{ type: 'addsub_greater', params: { grade: 'G4', form: 'two' } }, { type: 'addsub_adjust', params: { grade: 'G4', op: '−' } }], { count: 8, level: 'mixed' }]);

// ------------------------------------------------------------ round 4 (regen-80): Tiny checks, Draw it, Circle, frames
module.exports.names = (module.exports.names || []).concat(['Tiny']);
const num4 = (s) => n(s);
// one statement: true or false, worked out from its own words; the kind and size for the score
function tinyStatement(x, prompt) {
  let m;
  if (/exchange/.test(prompt)) {
    m = /^([\d,]+) (\+|−) ([\d,]+)$/.exec(x); const a = n(m[1]), b = n(m[3]);
    return { truth: m[2] === '+' ? a % 10 + b % 10 >= 10 : a % 10 < b % 10, score: [nd(a) - 2] };
  }
  if ((m = /^Double (\d+) is ([\d,]+)\.$/.exec(x))) {
    const d = 2 * +m[1];
    return { truth: n(m[2]) === d, score: [d <= 4 ? 0 : d <= 10 ? 1 : 2] };
  }
  if ((m = /^(1|10) (more|less) than ([\d,]+) is ([\d,]+)\.$/.exec(x))) {
    const d = +m[1], a = n(m[3]), v = m[2] === 'more' ? a + d : a - d;
    return { truth: n(m[4]) === v, score: [d === 1 ? 0 : Math.floor(a / 100) !== Math.floor(v / 100) ? 2 : 1] };
  }
  if ((m = /^(\d) \+ (\d) = (\d+), so ([\d,]+) \+ ([\d,]+) = ([\d,]+)\.$/.exec(x))) {
    const A = n(m[4]), B = n(m[5]);
    H0.ok(+m[1] + +m[2] === +m[3] && A % 10 === +m[1] % 10 && B % 10 === +m[2] % 10 || A === +m[1] * 10 && B === +m[2] * 10 || A === +m[1] * 100 && B === +m[2] * 100, 'addsub_tiny: the known fact is true and leads to the sum');
    return { truth: A + B === n(m[6]), score: [A % 100 === 0 && B % 100 === 0 ? 2 : A % 10 === 0 && B % 10 === 0 ? 0 : 1] };
  }
  if ((m = /^Do they make ([\d,]+)\?/.exec(prompt))) {
    const N = n(m[1]), s = /^([\d,]+) \+ ([\d,]+)$/.exec(x), a = n(s[1]), b = n(s[2]);
    return { truth: a + b === N, score: [N === 10 ? 0 : N === 100 ? (a % 10 === 0 ? 1 : 2) : 3] };
  }
  if ((m = /^(\d+) is a part\. (\d+) is a part\. The whole is (\d+)\.$/.exec(x)) || (m = /^The whole is (\d+)\. One part is (\d+)\. The other part is (\d+)\.$/.exec(x))) {
    const other = /^The whole/.test(x), w = other ? +m[1] : +m[1] + +m[2];
    const truth = other ? +m[2] + +m[3] === +m[1] : +m[3] === w;
    return { truth, score: [w <= 5 ? 0 : w <= 10 ? 1 : 2] };
  }
  if ((m = /^([\d,]+) = ([\d,]+) \+ ([\d,]+)$/.exec(x))) {
    const w = n(m[1]), a = n(m[2]), b = n(m[3]), whole = Math.abs(w - a - b) <= 1 ? a + b : Math.max(w, a, b);  // a part put first: the biggest is the whole
    return { truth: w === a + b, score: [whole <= 5 ? 0 : whole <= 10 ? 1 : whole <= 20 ? 2 : 3] };
  }
  if ((m = /^([\d,]+) (\+|−) ([\d,]+) = ([\d,]+) (\+|−) ([\d,]+)$/.exec(x))) {
    const L = calc(n(m[1]), m[2], n(m[3])), R2 = calc(n(m[4]), m[5], n(m[6])), D = nd(n(m[1]));
    const k = D >= 4 ? 4 : D === 3 ? 3 : /= 10 \+ \d+$/.test(x) && n(m[1]) < 10 ? 1 : Math.max(n(m[1]), n(m[4])) <= 20 ? 0 : 2;
    return { truth: L === R2, score: [k] };
  }
  if ((m = /^Round to the nearest ([\d,]+)\./.exec(prompt))) {
    const U = n(m[1]), rnd = (x) => Math.round(x / U) * U;
    let q = /^([\d,]+) (\+|−) ([\d,]+) is about ([\d,]+)\.$/.exec(x);
    if (q) return { truth: calc(rnd(n(q[1])), q[2], rnd(n(q[3]))) === n(q[4]), score: [nd(n(q[1]))] };
    q = /^([\d,]+) (\+|−) ([\d,]+) = ([\d,]+)\. So \4 is a good estimate for ([\d,]+) \2 ([\d,]+)\.$/.exec(x);
    H0.ok(calc(n(q[1]), q[2], n(q[3])) === n(q[4]), 'addsub_tiny: the shown estimate is worked right');
    return { truth: n(q[1]) === rnd(n(q[5])) && n(q[3]) === rnd(n(q[6])), score: [nd(n(q[5]))] };
  }
  if (/^(?:Check with|Estimate to check)/.test(prompt)) {
    m = /^([\d,]+) (\+|−) ([\d,]+) = ([\d,]+)$/.exec(x); const c = calc(n(m[1]), m[2], n(m[3])), claim = n(m[4]);
    if (/^Check with/.test(prompt)) H0.ok(prompt.startsWith('Check with ' + (m[2] === '+' ? 'subtraction' : 'addition')), 'addsub_tiny: the check is the inverse');
    else H0.ok(claim === c || Math.abs(claim - c) >= 0.25 * c, 'addsub_tiny: a wrong claim is far from the estimate');
    return { truth: claim === c, score: [nd(n(m[1]))] };
  }
  m = /^([\d,]+) (\+|−) ([\d,]+) = ([\d,]+)$/.exec(x);
  const a = n(m[1]), b = n(m[3]), c = calc(a, m[2], b), top = Math.max(a, c);
  return { truth: c === n(m[4]), score: [b >= 10 && top > 20 ? 9 + nd(a) : top <= 10 ? 0 : top <= 20 && nd(a) <= 2 && a <= 20 ? 1 : nd(a)] };
}
let H0 = null;
S.addsub_tiny = function (p, H) {
  H0 = H;
  const c = p.choices, items = c.items;
  H.ok(JSON.stringify(items) === '["True","False"]' || JSON.stringify(items) === '["Yes","No"]', 'addsub_tiny: True / False or Yes / No');
  H.ok(/Circle True or False\.|Circle Yes or No/.test(p.prompt), 'addsub_tiny: the prompt says what to circle');
  if (c.style === 'rows') {
    const lines = p.frame.split('\n'), res = lines.map((x) => tinyStatement(x, p.prompt));
    H.ok(lines.length === c.rows.length && lines.every((x, i) => x === c.rows[i].text) && new Set(lines).size === lines.length, 'addsub_tiny: one row per line, all different');
    H.ok(res.some((x) => x.truth) && res.some((x) => !x.truth), 'addsub_tiny: right and wrong lines both appear');
    H.ok(c.rows.every((r, i) => r.right === (res[i].truth ? 0 : 1) && (res[i].truth || r.why)), 'addsub_tiny: each wrong line names its mistake');
    return { answer: res.map((x) => items[x.truth ? 0 : 1]), score: res.map((x) => x.score[0]).sort((a, b) => b - a) };
  }
  let st;
  const sm = /^(\d+) (\w+)\. (\d+) (?:more|[\w ]+?)\. (\w+) says (?:(\d+) (?:is|are) left|now there (?:is|are) (\d+))\.$/.exec(p.story);
  if (sm) {
    const a = +sm[1], b = +sm[3], claim = +(sm[5] || sm[6]), take = !/\d+ more\./.test(p.story);
    const red = H.countFill(p.picture, RED), yel = H.countFill(p.picture, YEL), xs = H.countFill(p.picture, XS);
    H.ok(red === a && (take ? xs === b && yel === 0 : yel === b && xs === 0), 'addsub_tiny: the picture shows the story');
    const w = take ? a : a + b;
    st = { truth: claim === (take ? a - b : a + b), score: [w <= 5 ? 0 : w <= 10 ? 1 : 2] };
  } else st = tinyStatement(p.frame, p.prompt);
  const right = st.truth ? 0 : 1;
  H.ok(c.why[1 - right] && !c.why[right], 'addsub_tiny: the wrong choice names the mistake');
  return { right, answer: ['AB'[right]], score: st.score };
};
Object.assign(module.exports.params, {
  addsub_tiny: [{ kind: 'wf', ask: 'yesno', who: 'tiny', verb: 'writes', grades: ['K', 'G1'] }, { kind: 'wf', who: 'none', grades: ['K', 'G1'] },
    { kind: 'two', who: 'none', grades: ['G1', 'G2', 'G4'] }, { kind: 'two', op: '−', who: 'tiny', grades: ['G4'] }, { kind: 'two', op: '+', ask: 'yesno', grades: ['G4'] },
    { kind: 'eq', lines: 2, op: '+', grades: ['G2'] }, { kind: 'eq', lines: 2, op: '−', grades: ['G2'] }, { kind: 'eq', lines: 2, grades: ['G1'] },
    { kind: 'exch', lines: 2, op: '+', grades: ['G1'] }, { kind: 'make', lines: 4, grades: ['G2'] },
    { kind: 'story', op: '−', who: 'tiny', grades: ['K'] }, { kind: 'story', op: '−', who: 'name', grades: ['K'] }, { kind: 'story', op: '+', who: 'tiny', ask: 'yesno', grades: ['K'] },
    { kind: 'parts', who: 'tiny', ask: 'yesno', grades: ['K'] }, { kind: 'parts', pform: 'other', who: 'none', grades: ['K'] },
    { kind: 'dbl', who: 'tiny', grades: ['K', 'G1'] }, { kind: 'ml10', who: 'name', ask: 'yesno', grades: ['G1', 'G2'] }, { kind: 'ml10', op: '−', who: 'tiny', ask: 'yesno', grades: ['G1'] },
    { kind: 'so', who: 'name', ask: 'yesno', grades: ['G1', 'G2'] }, { kind: 'calc', check: 'inv', who: 'name', ask: 'yesno', grades: ['G2', 'G3'] },
    { kind: 'calc', check: 'inv', op: '−', who: 'none', ask: 'yesno', grades: ['G2'] }, { kind: 'calc', check: 'est', who: 'name', ask: 'yesno', grades: ['G2', 'G3', 'G4'] }, { kind: 'calc', who: 'name', op: '−', ask: 'tf', grades: ['G4'] }, { kind: 'about', who: 'none', grades: ['G4'] }, { kind: 'about', form: 'good', op: '−', who: 'none', grades: ['G3', 'G4'] }]
});
module.exports.pages.push([[{ type: 'addsub_tiny', params: { grade: 'G1', kind: 'two', who: 'none' } }], { count: 8, level: 'mixed' }]);

// the column with gaps: each row's digits and gaps by column (data-col); every fill tried, exactly one must work
S.addsub_digits = function (p, H) {
  const pic = p.picture, op = texts(H.part(pic, 'op'))[0], rowsD = [], slotOrder = [];
  for (const name of ['top', 'bottom', 'res']) {
    const g = H.part(pic, name), cells = [];
    for (const m of g.matchAll(/<text data-col="(\d+)"[^>]*>(\d)<\/text>/g)) cells.push([+m[1], +m[2]]);
    for (const m of g.matchAll(/<foreignObject data-slot="(\d+)" data-row="\w+" data-col="(\d+)"/g)) { cells.push([+m[2], null]); slotOrder.push(+m[1]); }
    cells.sort((x, y) => x[0] - y[0]);
    rowsD.push(cells.map((c) => c[1]));
  }
  H.ok(slotOrder.every((s, i) => s === i) && slotOrder.length === p.meta.slots && p.frame === '', 'addsub_digits: one box in each gap, in reading order');
  const gaps = []; rowsD.forEach((row, i) => row.forEach((d, j) => { if (d === null) gaps.push([i, j]); }));
  const cols = new Set(gaps.map(([i, j]) => rowsD[i].length - j)); H.ok(cols.size === gaps.length, 'addsub_digits: at most one gap in a column');
  const sols = [];
  for (let code = 0; code < 10 ** gaps.length; code++) {
    const f = rowsD.map((r) => r.slice()); let c = code;
    gaps.forEach(([i, j]) => { f[i][j] = c % 10; c = Math.floor(c / 10); });
    if (f.some((r) => r.length > 1 && r[0] === 0)) continue;
    const v = f.map((r) => +r.join(''));
    if (calc(v[0], op, v[1]) === v[2]) sols.push({ d: gaps.map(([i, j]) => f[i][j]), v });
  }
  H.ok(sols.length === 1, 'addsub_digits: exactly one way to fill the gaps');
  H.ok(p.prompt === (gaps.length === 1 ? 'Find the missing digit.' : 'Find the missing digits.') || p.prompt === 'What are the missing digits?' && gaps.length > 1, 'addsub_digits: digit or digits');
  const v = sols[0].v;
  return { answer: sols[0].d.map(String), score: [nd(Math.max(v[0], v[2])), exchCount(v[0], v[1], op)] };
};
module.exports.leak = Object.assign(module.exports.leak || {}, { addsub_digits: () => false });  // the other digits are on the page by design: the gaps hold the answer
Object.assign(module.exports.params, { addsub_digits: [{ op: '+', miss: 2 }, { op: '−', miss: 2 }, { op: '+', miss: 1 }, { op: '−', miss: 1 }, { op: '+', miss: 3 }, { op: '−', miss: 3, lead: 'What are the missing digits?' }] });
module.exports.pages.push([[{ type: 'addsub_digits', params: { grade: 'G2', op: '+', miss: 2 } }], { count: 6, level: 'mixed' }]);

// parts and the whole: count the objects in each part (lesson objects data-obj, or counters), read numbers if shown
function kpCount(g, H) {
  const t = texts(g).filter((x) => /^\d+$/.test(x));
  if (t.length) return +t[0];
  return countRe(g, /data-obj="/g) + H.countFill(g, RED) + H.countFill(g, YEL);
}
S.addsub_kparts = function (p, H) {
  const pic = p.picture, a = kpCount(H.part(pic, 'part1'), H), b = kpCount(H.part(pic, 'part2'), H), w = a + b, model = /data-part="whole"/.test(pic);
  if (model) H.ok(!/<circle[^>]*fill="#e63946"|data-obj/.test(H.part(pic, 'whole')) && texts(H.part(pic, 'whole')).length === 0, 'addsub_kparts: the whole is empty');
  if (p.meta.keyPicture) H.ok(H.countFill(H.part(p.meta.keyPicture, 'keywhole'), RED) === w, 'addsub_kparts: the key draws the whole');
  let ans;
  if (p.frame === '[] and []\nThe whole is []') ans = [a, b, w];
  else if (p.frame === '[] is the whole. [] is a part. [] is a part.') ans = [w, a, b];
  else { H.ok(p.frame === 'The whole is []', 'addsub_kparts: a frame for the whole'); ans = [w]; }
  return { answer: ans.map(String), score: [w <= 3 ? 0 : w <= 5 ? 1 : w <= 8 ? 2 : 3] };
};
Object.assign(module.exports.params, { addsub_kparts: [{ form: 'hoops', set: 'fruit' }, { form: 'hoops', set: 'hoop', zero: 1 }, { form: 'hoops', set: 'counters' }, { form: 'rows', set: 'log' }, { form: 'rows', set: 'sky' },
  { form: 'model', orient: 'bottom', show: 'numbers', ask: 'whole' }, { form: 'model', orient: 'side', show: 'numbers', ask: 'whole' }, { form: 'model', set: 'animals', ask: 'whole' }, { form: 'model', draw: 1, ask: 'whole' }, { form: 'model', set: 'fruit', ask: 'all' }] });
module.exports.pages.push([[{ type: 'addsub_kparts', params: { grade: 'K', form: 'hoops', set: 'fruit' } }], { count: 6, level: 'mixed' }]);

// PK: count, draw and circle how many. Counts come from the picture; the numbers the prompt gives are checked against it.
S.addsub_pk = function (p, H) {
  const pic = p.picture, q = p.prompt, red = H.countFill(pic, RED), yel = H.countFill(pic, YEL), xs = H.countFill(pic, XS);
  const objs = countRe(pic, /data-obj="/g), empty = countRe(pic, /data-empty="1"/g), lab = texts(H.part(pic, 'label')).filter((x) => /^\d+$/.test(x)).map(Number);
  H.ok(xs === 0 && !/data-key=/.test(pic), 'addsub_pk: nothing is drawn yet');
  let m, ans, w, key = p.meta.keyPicture;
  if ((m = /^Draw an X on (\d+) \w+\. Circle how many are left\.$/.exec(q))) { w = objs; ans = w - +m[1]; if (key) H.ok(H.countFill(key, XS) === +m[1], 'addsub_pk: the key crosses out'); }
  else if ((m = /^Draw (1 more counter|\d+ more counters)\. Circle how many now\.$/.exec(q))) { H.ok(yel === 0, 'addsub_pk: only the first counters'); ans = w = red + parseInt(m[1], 10); }
  else if ((m = /^Start with (\d+)\. Add (\d+) more\. Circle how many now\.$/.exec(q))) { H.ok(red === +m[1] && yel === 0, 'addsub_pk: the frame shows the start'); ans = w = red + +m[2]; }
  else if (/^Count the yellow counters\. Circle how many were added\.$/.test(q)) { ans = yel; w = red + yel; }
  else if (/^Count the empty circles\. Circle how many were taken away\.$/.test(q)) { ans = empty; w = red + empty; }
  else if (/^Count all the counters\. Circle how many\.$/.test(q)) { ans = w = red + yel; }
  else if ((m = /^There (?:is|are) (\d+) \w+\. Draw more \w+ to make (\d+)\. How many\?$/.exec(q))) {
    H.ok(objs === +m[1] && lab[0] === +m[2], 'addsub_pk: the picture shows the ones there now'); w = +m[2]; ans = w - objs;
    if (key) H.ok(countRe(key, /data-key="1"/g) === ans, 'addsub_pk: the key draws the new ones');
  } else if ((m = /^There (?:is|are) (\d+) \w+\. Draw (\d+) more\. How many\?$/.exec(q))) {
    H.ok(objs === +m[1], 'addsub_pk: the picture shows the ones there now'); ans = w = objs + +m[2];
    if (key) H.ok(countRe(key, /data-key="1"/g) === +m[2], 'addsub_pk: the key draws the new ones');
  } else if ((m = /^First (\d+)\. Now (\d+)\. Color yellow counters to make \2\. How many\?$/.exec(q))) {
    H.ok(red === +m[1] && yel === 0 && lab[0] === +m[2], 'addsub_pk: the frame shows the first ones'); w = +m[2]; ans = w - red;
  } else if ((m = /^First (\d+)\. Now there (?:is|are) (\d+)\. Draw an X on the ones taken away\. How many\?$/.exec(q))) {
    H.ok(red === +m[1] && lab[0] === +m[1], 'addsub_pk: the frame shows the first ones'); w = red; ans = w - +m[2];
    if (key) H.ok(H.countFill(key, XS) === ans, 'addsub_pk: the key crosses out');
  } else H.ok(false, 'addsub_pk: a known prompt');
  H.ok(ans > 0 && w <= 10, 'addsub_pk: within 10');
  const out = { answer: [String(ans)], score: [w <= 5 ? 0 : w <= 8 ? 1 : 2] };
  if (p.choices) {
    const c = p.choices;
    H.ok(c.style === 'circle' && c.items.length === 3 && new Set(c.items).size === 3 && p.frame === '', 'addsub_pk: three different number cards');
    H.ok(c.items.every((x, i) => i === c.items.indexOf(String(ans)) || c.why[i]), 'addsub_pk: each wrong card names its mistake');
    out.right = c.items.indexOf(String(ans));
  } else H.ok(p.frame === '[]', 'addsub_pk: a box for how many');
  return out;
};
Object.assign(module.exports.params, { addsub_pk: [{ form: 'xleft', obj: 'fish' }, { form: 'xleft', obj: 'cookie' }, { form: 'more' }, { form: 'start' }, { form: 'added' }, { form: 'taken' }, { form: 'all' },
  { form: 'tomake', obj: 'duck' }, { form: 'tomake', obj: 'apple' }, { form: 'objmore', obj: 'apple' }, { form: 'color' }, { form: 'xtaken' }] });
module.exports.pages.push([[{ type: 'addsub_pk', params: { grade: 'PK', form: 'xleft', obj: 'apple' } }, { type: 'addsub_pk', params: { grade: 'PK', form: 'taken' } }], { count: 6, level: 'mixed' }]);

// columns: read each small column's digits (top, bottom) and its sign; the hardest kind is the level
const COLS_K = ['w5', 'w10', 'w20', '2d1', '10s', '2d10', '2d2', '3d1', '3d10', '3d2', '3d3', '4d', '5d'];
function colsKind(a, op, b) {
  if (op === '+' ? a + b <= 5 : a <= 5) return 'w5';
  const k = calcKind(a, op, b);
  if ((k === '2d10' || k === '2d2') && (a % 10 === 0 || b % 10 === 0)) return a % 10 === 0 && b % 10 === 0 ? '10s' : '2d10';
  return k;
}
S.addsub_cols = function (p, H) {
  const pic = p.picture, out = [], kinds = [];
  for (let i = 0; ; i++) {
    const g = H.part(pic, 'col' + i);
    if (!g) break;
    const row = (name) => +[...g.matchAll(new RegExp('<text data-row="' + name + '"[^>]*>([^<]*)</text>', 'g'))].map((m) => m[1]).join('');
    const a = row('top'), b = row('bottom'), op = [...g.matchAll(/<text data-row="op"[^>]*>([^<]*)<\/text>/g)][0][1];
    H.ok(new RegExp('data-slot="' + i + '"').test(g), 'addsub_cols: an answer box under each line');
    H.ok(op === '+' || calc(a, op, b) > 0, 'addsub_cols: a real subtraction');
    out.push(H.fmt(calc(a, op, b))); kinds.push(COLS_K.indexOf(colsKind(a, op, b)));
  }
  H.ok(out.length >= 1 && out.length === p.meta.slots && p.frame === '', 'addsub_cols: one slot for each column');
  const ops = texts(pic).filter((x) => x === '+' || x === '−');
  H.ok(p.prompt.startsWith(ops.every((o) => o === '+') ? 'Add.' : ops.every((o) => o === '−') ? 'Subtract.' : 'Add or subtract.'), 'addsub_cols: the prompt names the signs');
  return { answer: out, score: [Math.max(...kinds)] };
};
module.exports.leak = Object.assign(module.exports.leak || {}, { addsub_cols: () => false });  // digits are drawn one by one; an answer can match a number in another column
Object.assign(module.exports.params, { addsub_cols: [{ op: 'mix', cols: 2 }, { op: 'mix', cols: 3 }, { op: '+', cols: 1 }, { op: '−', cols: 1, pv: 1 }, { op: '−', cols: 2 }, { op: '+', cols: 2, pv: 1 }] });
module.exports.pages.push([[{ type: 'addsub_cols', params: { grade: 'G1', op: 'mix', cols: 2 } }], { count: 6, level: 'mixed' }]);

// function machine: the IN number (or a box), each rule, the boxes after each step, the OUT number (or a box)
S.addsub_machine = function (p, H) {
  const pic = p.picture, num = (g) => { const t = texts(g).filter((x) => /^[\d,]+$/.test(x)); return t.length ? n(t[0]) : null; };
  const inV = num(H.part(pic, 'in')), outV = num(H.part(pic, 'out')), rules = [];
  for (let i = 0; H.part(pic, 'rule' + i); i++) { const m = /^(\+|−) ([\d,]+)$/.exec(texts(H.part(pic, 'rule' + i))[0]); rules.push([m[1], n(m[2])]); }
  H.ok((inV === null) !== (outV === null), 'addsub_machine: IN or OUT is given, not both');
  let ans, vals;
  if (inV === null) {
    H.ok(rules.length === 1 && /comes out of the machine\. What number went in\?$/.test(p.prompt) && p.prompt.startsWith(H.fmt(outV)), 'addsub_machine: work back from OUT');
    const a = calc(outV, rules[0][0] === '+' ? '−' : '+', rules[0][1]); vals = [a, outV]; ans = [H.fmt(a)];
  } else {
    H.ok(p.prompt.startsWith(H.fmt(inV) + ' goes into the machine.'), 'addsub_machine: the prompt names IN');
    vals = [inV]; rules.forEach(([op, k]) => vals.push(calc(vals[vals.length - 1], op, k))); ans = vals.slice(1).map(H.fmt);
  }
  H.ok(countRe(pic, /data-slot="/g) === ans.length && p.meta.slots === ans.length, 'addsub_machine: a box for each answer');
  const cross = rules.some(([op, k], i) => { const pl = k >= 100 ? 100 : k >= 10 ? 10 : 1, d = Math.floor(vals[i] / pl) % 10, m = k / pl; return op === '+' ? d + m >= 10 : d < m; });
  const big = Math.max(...rules.map(([, k]) => k)), score = cross ? 3 : rules.length > 1 ? rules.length - 1 : big >= 100 ? 2 : big >= 10 ? 1 : 0;
  return { answer: ans, score: [score] };
};
module.exports.leak = Object.assign(module.exports.leak || {}, { addsub_machine: () => false });
Object.assign(module.exports.params, { addsub_machine: [{ form: 'out' }, { form: 'in' }, { form: 'steps' }, { form: 'out', op: '−' }, { form: 'in', op: '−' }, { form: 'steps', op: '−' }] });
module.exports.pages.push([[{ type: 'addsub_machine', params: { grade: 'G2', form: 'out' } }, { type: 'addsub_machine', params: { grade: 'G2', form: 'in' } }], { count: 6, level: 'mixed' }]);

// ------------------------------------------------------------ round 3 (regen-80, r3-as): fill in the frame
S.addsub_fill = function (p, H) {
  const P = p.prompt, F = p.frame, pic = p.picture || '';
  const T = (pic.match(/<text[^>]*>[^<]*<\/text>/g) || []).map((x) => />([^<]*)</.exec(x)[1]);
  let m;
  if ((m = /^(?:Find|What is) ([\d,]+) (more|less) than ([\d,]+)[.?]$/.exec(P))) {
    const A = n(m[1]), B = n(m[3]), c = m[2] === 'more' ? B + A : B - A;
    H.ok(F === '[]' && c > 0, 'addsub_fill: one box, a positive answer');
    return { answer: [c.toLocaleString('en-US')], score: [nd(Math.max(B, c))] };
  }
  if (/^Swap the parts\. Complete\.$/.test(P)) {
    m = /^(\d+) \+ (\d+) = \[\]$/.exec(F); const b = +m[1], a = +m[2];
    H.ok(/data-tool="1"/.test(pic) && T.includes(a + ' + ' + b + ' = ' + (a + b)), 'addsub_fill swap: the picture gives the fact with the parts the other way');
    H.ok(H.countFill(pic, RED) === a && H.countFill(pic, YEL) === b, 'addsub_fill swap: the counters show the parts');
    const w = a + b; return { answer: [String(w)], score: [w <= 4 ? 0 : w <= 5 ? 1 : w <= 10 ? 2 : 3] };
  }
  if (/^Find the difference\.$/.test(P)) {
    m = /^The difference between (\d+) and (\d+) is \[\]\.\n(\d+) − (\d+) = \[\]$/.exec(F);
    H.ok(m && m[1] === m[3] && m[2] === m[4] && +m[1] > +m[2], 'addsub_fill diff: the same two numbers, bigger first');
    const a = +m[1], d = a - +m[2]; return { answer: [String(d), String(d)], score: [a <= 5 ? 0 : a <= 10 ? 1 : 2] };
  }
  if ((m = /^(?:Count the jumps from (\d+) to (\d+)\.|Draw the jumps from (\d+) back to (\d+)\. Count them\.) Complete\.$/.exec(P))) {
    const a = +(m[1] || m[3]), b = +(m[2] || m[4]), d = a - b, hops = (pic.match(/data-part="hop"/g) || []).length;
    H.ok(F === a + ' − [] = ' + b, 'addsub_fill jumps: the frame matches the words');
    H.ok(m[1] ? hops === d : hops === 0, 'addsub_fill jumps: the hops to count are drawn (none when the student draws them)');
    if (m[3]) H.ok((p.meta.keyPicture.match(/data-part="hop"/g) || []).length === d, 'addsub_fill jumps: the key shows the jumps');
    return { answer: [String(d)], score: [a <= 5 ? 0 : a <= 10 ? 1 : 2] };
  }
  if (/^Find the missing number\. Make both sides the same\.$/.test(P)) {
    m = /^(\d+) \+ (\d+) = (\d+) \+ \[\]$/.exec(F); const s0 = +m[1] + +m[2], d = s0 - +m[3];
    H.ok(d > 0, 'addsub_fill sides: a positive missing number');
    return { answer: [String(d)], score: [s0 <= 10 ? 0 : s0 <= 20 ? 1 : 2] };
  }
  if (/^Complete the sentences\.$/.test(P)) {
    const ls = F.split('\n'), out = [], ks = [];
    for (const l of ls) {
      m = /^(1|10|100) (more|less) than (?:([\d,]+) is \[\]|\[\] is ([\d,]+))$/.exec(l); const d = +m[1], sg = m[2] === 'more' ? 1 : -1;
      const x = m[3] ? n(m[3]) + sg * d : n(m[4]) - sg * d; out.push(H.fmt(x));
      const pair = [x, m[3] ? n(m[3]) : n(m[4])];
      ks.push(d === 1 ? 0 : d === 100 ? 3 : Math.floor(pair[0] / 100) !== Math.floor(pair[1] / 100) ? 2 : 1);
    }
    return { answer: out, score: [Math.max(...ks)] };
  }
  if ((m = /^Find ([\d,]+) \+ (\d)\.$/.exec(P))) {
    const a = n(m[1]), b = +m[2], need = 10 - a % 10, T2 = a + need;
    H.ok(F === m[1] + ' + [] = []\n[] + [] = []' && b > need, 'addsub_fill bridge: the frame, and the number crosses the next 10');
    return { answer: [String(need), H.fmt(T2), H.fmt(T2), String(b - need), H.fmt(a + b)], score: [a < 10 ? 0 : a < 100 ? 1 : 2] };
  }
  const U = ['ones', 'tens', 'hundreds', 'thousands'], U1 = ['one', 'ten', 'hundred', 'thousand'], ui = (w) => Math.max(U.indexOf(w), U1.indexOf(w));
  if ((m = /^How many (\w+) make (\d) (\w+)\?$/.exec(P)) || (m = /^(?:)/.exec('') && null)) {
    const sm = ui(m[1]), bg = ui(m[3]); H.ok(bg === sm + 1 && F === '[] ' + m[1], 'addsub_fill unit: the next unit up');
    return { answer: [H.fmt(+m[2] * 10)], score: [sm, sm === 0 && +m[2] >= 3 ? 1 : 0] };
  }
  if ((m = /^(\d) (\w+) = \[\] (\w+)$/.exec(F))) {
    const bg = ui(m[2]), sm = ui(m[3]); H.ok(bg === sm + 1, 'addsub_fill unit: the next unit up');
    return { answer: [H.fmt(+m[1] * 10)], score: [sm, sm === 0 && +m[1] >= 3 ? 1 : 0] };
  }
  if ((m = /^([\d,]+) = \[\] (tens|hundreds)$/.exec(F))) {
    const v = n(m[1]), u = m[2] === 'tens' ? 10 : 100; H.ok(v % u === 0, 'addsub_fill unit: a whole number of ' + m[2]);
    return { answer: [H.fmt(v / u)], score: [u === 100 ? 2 : v < 100 ? 0 : 1] };
  }
  if ((m = /^([\d,]+) has \[\] (\w+)$/.exec(F)) || (m = /^Write how many (\w+) are in ([\d,]+)\. Look at the \1 digit\.$/.exec(P))) {
    const num = /^\d/.test(m[1]) ? n(m[1]) : n(m[2]), place = ui(/^\d/.test(m[1]) ? m[2] : m[1]);
    if (pic) H.ok(H.readBlocks(pic) === num, 'addsub_fill has: the blocks show the number');
    return { answer: [String(Math.floor(num / 10 ** place) % 10)], score: [num < 20 ? 0 : String(num).length - 1] };
  }
  if ((m = /^(\d+) (\w+) (?:is 1 (\w+) and \[\] \w+|= \[\] (\w+) (?:and|\+) \[\] \w+)$/.exec(F))) {
    const N = +m[1], sm = ui(m[2]), bg = ui(m[3] || m[4]); H.ok(bg === sm + 1 && N > 10 && N < 20, 'addsub_fill regroup: 10 of one unit make the next');
    return { answer: m[3] ? [String(N - 10)] : ['1', String(N - 10)], score: [sm] };
  }
  if ((m = /^Count (back|on|)(?: ?in (tens|hundreds|10s|100s))?(?: from (\d+))?(?:\.|: ([\d, ]+)\. Circle the next number\.)$/.exec(P))) {
    const nums = (m[4] ? m[4] : F.replace(', []', '')).split(', ').map(n), st = nums[1] - nums[0], nx = nums[2] + st;
    H.ok(nums.length === 3 && nums[2] - nums[1] === st && Math.abs(st) === ({ tens: 10, '10s': 10, hundreds: 100, '100s': 100 }[m[2]] || 1) && (m[1] === 'back') === (st < 0) && (m[1] || m[2]), 'addsub_fill seq: the numbers count by the step');
    if (m[3]) H.ok(+m[3] === nums[0], 'addsub_fill seq: counts on from the first number');
    const a = Math.abs(st), top = Math.max(...nums, nx), k = a === 1 ? (top <= 5 ? 0 : top <= 10 ? 1 : 2) : a === 100 ? 5 : Math.floor(nums[2] / 100) !== Math.floor(nx / 100) ? 4 : 3;
    if (p.choices) { const right = p.choices.items.indexOf(H.fmt(nx)); H.ok(right >= 0 && new Set(p.choices.items).size === 3, 'addsub_fill seq: three different numbers, one right'); return { right, answer: [H.fmt(nx)], score: [k] }; }
    return { answer: [H.fmt(nx)], score: [k] };
  }
  throw new Error('addsub_fill: unknown form ' + P + ' | ' + F);
};
module.exports.leak = Object.assign(module.exports.leak || {}, {
  // swap: the given fact is the tool in the picture (data-tool), its whole is the answer by design; everything else is checked
  addsub_fill(p, text, H) {
    const t = [p.story, p.prompt, p.frame.replace(/\[\]/g, ' '), p.picture.replace(/<text[^>]*data-(?:tool|scale)="1"[^>]*>[^<]*<\/text>/g, '').replace(/<[^>]+>/g, ' ')].join(' ');
    const toks = (t.match(/\d[\d,]*/g) || []).map((x) => x.replace(/,/g, ''));
    if (p.leak === 'joined') return t.replace(/\s+/g, ' ').indexOf(p.answer) >= 0;
    return p.answerParts.some((x) => toks.includes(x.replace(/,/g, '')));
  }
});
Object.assign(module.exports.params, {
  addsub_fill: [{ form: 'swap', grades: ['K', 'G1'] }, { form: 'diff', grades: ['K', 'G1'] }, { form: 'jumps', grades: ['K', 'G1'] }, { form: 'jumps', draw: 1, grades: ['K'] },
    { form: 'sides', grades: ['K', 'G1', 'G2'] }, { form: 'more10', grades: ['K', 'G1', 'G2'] }, { form: 'more10', lines: 4, grades: ['G1'] }, { form: 'bridge', grades: ['G1', 'G2'] },
    { form: 'unit', ask: 'how', grades: ['G3'] }, { form: 'unit', ask: 'eq', grades: ['G1', 'G3', 'G4'] }, { form: 'unit', ask: 'num', grades: ['G2'] },
    { form: 'has', place: 'tens', grades: ['G2'] }, { form: 'has', place: 'tens', pic: 1, grades: ['G2'] }, { form: 'has', place: 'hundreds', pic: 1, grades: ['G2'] }, { form: 'has', place: 'ones', ask: 'write', grades: ['G1'] },
    { form: 'regroup', ask: 'and', grades: ['G3'] }, { form: 'regroup', ask: 'two', grades: ['G1', 'G4'] }, { form: 'regroup', ask: 'plus', grades: ['G2'] },
    { form: 'seq', grades: ['K', 'G2'] }, { form: 'seq', dir: 'on', grades: ['K'] }, { form: 'seq', dir: 'on', circle: 1, grades: ['G2'] }]
});
module.exports.pages.push([[{ type: 'addsub_fill', params: { grade: 'G1', form: 'bridge' } }, { type: 'addsub_fill', params: { grade: 'G1', form: 'more10' } }], { count: 6, level: 'mixed' }]);

// circle all: 4 lettered cards, the letters of the right ones on a line (as multdiv_circlex)
S.addsub_circleall = function (p, H) {
  const pr = p.prompt, lines = p.frame.split('\n'), cards = lines.map((l, i) => { const m = /^([a-d])\) (.*)$/.exec(l); H.ok(m && m[1] === 'abcd'[i], 'addsub_circleall: lettered cards'); return m[2]; });
  H.ok(/ Write the letters\.$/.test(pr) && cards.length === 4, 'addsub_circleall: 4 cards, asks for letters');
  const ev = (s) => { const t = s.split(' '); let v = n(t[0]); for (let i = 1; i < t.length; i += 2) v = calc(v, t[i], n(t[i + 1])); return v; };
  const ex = (a, b, op) => { let c = 0, k = 0; while (a > 0 || b > 0) { const x = a % 10, y = b % 10; if (op === '+' ? x + y + k >= 10 : x - k < y) { c++; k = 1; } else k = 0; a = Math.floor(a / 10); b = Math.floor(b / 10); } return c; };
  let m, test, score;
  const D = Math.max(...cards.map((c) => String(n(c.split(' ')[0])).length));
  if (/cross a 10\./.test(pr)) test = (c) => { const [a, op, b] = c.split(' '); return op === '+' ? n(a) % 10 + n(b) >= 10 : n(a) % 10 < n(b); };
  else if (/cross a hundred\./.test(pr)) test = (c) => { const [a, op, b] = c.split(' '); const t = Math.floor(n(a) / 10) % 10; return op === '+' ? t + n(b) / 10 >= 10 : t < n(b) / 10; };
  else if (/need no exchange\./.test(pr)) test = (c) => { const [a, op, b] = c.split(' '); return ex(n(a), n(b), op) === 0; };
  else if (/only the tens digit changes\./.test(pr)) test = (c) => { const [a, , b] = c.split(' '), x = n(a), s = x + n(b); const ch = []; for (let i = 0; i <= 6; i++) if (Math.floor(x / 10 ** i) % 10 !== Math.floor(s / 10 ** i) % 10) ch.push(i); return ch.length === 1 && ch[0] === 1; };
  else if (/that are true\./.test(pr)) test = (c) => { const [l, r] = c.split(' = '); return ev(l) === n(r); };
  else if ((m = /make ([\d,]+)\./.exec(pr))) { const N = n(m[1]); test = (c) => ev(c) === N; score = [N <= 10 ? 1 : N <= 20 ? 2 : 3]; }
  else if ((m = /equal to ([\d,]+)\./.exec(pr))) { const N = n(m[1]); test = (c) => ev(c) === N; score = [N >= 100 ? 4 : cards[0].split(' + ').length === 3 ? 3 : 2]; }
  else if ((m = /(sums|differences) that are (greater|less) than ([\d,]+)\./.exec(pr))) { const N = n(m[3]); H.ok(cards.every((c) => c.includes(m[1] === 'sums' ? ' + ' : ' − ')), 'addsub_circleall: sums or differences as asked'); test = (c) => (m[2] === 'less' ? ev(c) < N : ev(c) > N); score = [String(N).length]; }
  else if ((m = /greater than ([\d,]+ [+−] [\d,]+)\./.exec(pr))) { const B = ev(m[1]); test = (c) => ev(c) > B; score = [String(n(m[1].split(' ')[0])).length]; }
  else throw new Error('addsub_circleall: unknown ' + pr);
  const right = []; cards.forEach((c, i) => { if (test(c)) right.push('abcd'[i]); });
  H.ok(right.length >= 2 && right.length <= 3, 'addsub_circleall: 2 or 3 right, the rest wrong');
  const want = right.join(',');
  const value = (a) => String(a).replace(/ and /g, ', ').split(', ').map((x) => x.trim()).sort().join(',') === want;
  return { answer: [right.join(', ')], value, score: score || [D] };
};
Object.assign(module.exports.params, {
  addsub_circleall: [{ kind: 'cross10', op: '+', right: 3, grades: ['G2'] }, { kind: 'cross10', op: '−', right: 3, grades: ['G2'] }, { kind: 'cross100', op: '−', grades: ['G2'] },
    { kind: 'noexch', op: '−', grades: ['G2'] }, { kind: 'tensonly', grades: ['G2'] }, { kind: 'true', grades: ['G2'] }, { kind: 'make', right: 3, grades: ['G1'] },
    { kind: 'eq', right: 3, grades: ['G2'] }, { kind: 'gt', grades: ['G4'] }, { kind: 'gt', op: '−', dir: 'less', grades: ['G4'] }, { kind: 'cmp', grades: ['G4'] }, { kind: 'cmp', op: '−', right: 3, grades: ['G4'] }]
});
module.exports.pages.push([[{ type: 'addsub_circleall', params: { grade: 'G2', kind: 'cross10', op: '+', right: 3 } }], { count: 6, level: 'mixed' }]);

// ---- addsub_wp2 (two-step word problems): reads the story and the question, works both steps, fills the frame's boxes
S.addsub_wp2 = function (p, H) {
  const st = p.story || p.prompt.replace(/ Find the difference between the numbers\.$/, ''), q = p.prompt, f = p.frame, nums = (st.match(/\d[\d,]*/g) || []).map(n);
  H.ok(/\?$|\.$/.test(q), 'addsub_wp2: a question');
  let m, first, res, kids = [];
  if ((m = /^Two numbers have a total of ([\d,]+)\. One number is ([\d,]+)\.$/.exec(st)) || (m = /^There are ([\d,]+) [a-z]+ at \w+'s [a-z ]+\. ([\d,]+) are (\w+)\. The rest are (\w+)\.$/.exec(st))) {
    const T = n(m[1]), p1 = n(m[2]), o = T - p1; first = o; res = Math.abs(o - p1);
    if (m[3]) H.ok(q === 'How many more ' + (o > p1 ? m[4] + ' than ' + m[3] : m[3] + ' than ' + m[4]) + ' are there?', 'addsub_wp2: asks more of the greater part');
    kids = [o, res];
  } else if ((m = /^(\w+) has (\d+) \w+\. (\w+) has (\d+) (more|fewer) \w+(?: than \1)?\.$/.exec(st)) && /^Find how many \w+ \w+ has\.$/.test(q)) {
    const a = +m[2], d = +m[4]; first = m[5] === 'more' ? a + d : a - d; res = first; kids = [res];
    if (/\[\] = /.test(f) || / = \[\]$/.test(f)) H.ok(f === a + ' ' + (m[5] === 'more' ? '+' : '−') + ' ' + d + ' = []', 'addsub_wp2: the number sentence matches the story');
  } else if ((m = /^(\w+) has (\d+) \w+\. (\w+) has (\d+) \w+\.$/.exec(st))) {
    const a = +m[2], b = +m[4]; first = res = Math.abs(b - a);
    if (/^How many more does (\w+) have\?$/.test(q)) H.ok(q.includes(b > a ? m[3] : m[1]), 'addsub_wp2: more is asked of the one with more');
    if (/^How many fewer does (\w+) have\?$/.test(q)) H.ok(q.includes(b > a ? m[1] : m[3]), 'addsub_wp2: fewer is asked of the one with fewer');
    kids = (f.match(/\[\]/g) || []).map(() => res);
  } else if ((m = /^(\w+) has (\d+) \w+\. \1 has (\d+) more \w+ than (\w+)\.$/.exec(st))) {
    first = res = +m[2] - +m[3]; kids = [res]; H.ok(f.startsWith(m[4] + ' has []'), 'addsub_wp2: the frame names the one asked about');
  } else if ((m = /^(\w+) has (?:QR )?([\d,]+)(?: \w+)?\. (\w+) has (?:QR )?([\d,]+) more (?:\w+ )?than \1\. (\w+) has (?:QR )?([\d,]+) (?:less|fewer \w+) than \1\.$/.exec(st))) {
    first = n(m[2]) + n(m[4]); res = n(m[2]) - n(m[6]); kids = [first, res];
    H.ok(f.startsWith(m[3] + ' has ') && f.includes('\n' + m[5] + ' has '), 'addsub_wp2: one line for each');
  } else if ((m = /^(\w+) has ([\d,]+)\. (\w+) has ([\d,]+) (more|less) than \1\. (\w+) has ([\d,]+) (more|less) than \3\.$/.exec(st))) {
    first = n(m[2]) + (m[5] === 'more' ? 1 : -1) * n(m[4]); res = first + (m[8] === 'more' ? 1 : -1) * n(m[7]); kids = [first, first, res];
    H.ok(q === 'Find ' + m[6] + "'s number.", 'addsub_wp2: asks for the last one');
  } else if ((m = /^(\w+) says, “I (add|subtract) ([\d,]+) (?:to|from) my number\. I get ([\d,]+)\.”$/.exec(st)) || (m = /^(\w+) says, “([\d,]+) (more|less) than my number is ([\d,]+)\.”$/.exec(st)) || (m = /^(\w+) (adds|subtracts) ([\d,]+) (?:to|from) a number\. \1 gets ([\d,]+)\.$/.exec(st))) {
    const up = /add|more/.test(m[2] + m[3]), A = n(/\d/.test(m[2]) ? m[2] : m[3]), B = n(m[4]);
    first = res = up ? B - A : B + A; kids = [res];
    if (/\[\] [+−]/.test(f)) H.ok(f === '[] ' + (up ? '+' : '−') + ' ' + A.toLocaleString('en-US') + ' = ' + B.toLocaleString('en-US'), 'addsub_wp2: the frame is the story forward');
  } else if ((m = /^(\w+) needs (\d+) \w+\. \1 has (\d+), then gets (\d+)\.$/.exec(st))) {
    first = +m[3] + +m[4]; res = +m[2] - first; kids = /\[\] \+ \[\]/.test(f) ? [first, first, res] : [res];
  } else if ((m = /^(\w+) has (?:QR )?([\d,]+)(?: \w+)?\. (\w+) has (?:QR )?([\d,]+) (?:(more|fewer) \w+|(more|less)) than \1\.$/.exec(st)) || (m = /^(\w+) \w+ ([\d,]+) (\w+) on Monday\. On Tuesday \1 \w+ ([\d,]+) \3 (more|fewer)\.$/.exec(st))) {
    const a = n(m[2]), d = n(m[4]), more = (m[5] || m[6]) === 'more'; first = more ? a + d : a - d; res = a + first;
    const lines = f.split('\n').length, boxes = (f.match(/\[\]/g) || []).length;
    kids = boxes === 1 ? [res] : boxes === 2 ? [first, res] : [first, first, res];
    H.ok(lines <= 2, 'addsub_wp2: two lines at most');
  } else if ((m = /^\w+ has (\d+) red, (\d+) blue and (\d+) green \w+\.$/.exec(st)) || /fans come to match 3\.$|eggs on Wednesday\.$/.test(st)) {
    const v = m ? [+m[1], +m[2], +m[3]] : [...st.matchAll(/([\d,]+) (?:fans|eggs) /g)].map((x) => n(x[1]));
    H.ok(v.length === 3, 'addsub_wp2: three numbers');
    first = v[0] + v[1]; res = first + v[2]; kids = /\n/.test(f) ? [first, first, res] : [res];
  } else {
    // chain: start, then a change, then another change (or two days of selling at once)
    const S0 = nums[0], sents = st.split(/\. /).slice(1).join('. ');
    const sign = (s) => (/ (gets|collects|bakes) /.test(s) ? 1 : / (gives away|sells|lends|spends|uses) /.test(s) ? -1 : 0);
    if ((m = / on Monday and ([\d,]+) \w+ on Tuesday\.$/.exec(st))) {
      const A = nums[1], B = nums[2]; H.ok(sign(sents) === -1, 'addsub_wp2: two days taken away'); first = A + B; res = S0 - first;
      kids = /\n/.test(f) ? [first, res] : [res];
    } else {
      const parts = sents.split(/ Then /); H.ok(parts.length === 2, 'addsub_wp2: then ... then');
      const A = n(parts[0].match(/\d[\d,]*/)[0]), B = n(parts[1].match(/\d[\d,]*/)[0]), s1 = sign(parts[0]), s2 = sign(parts[1]);
      H.ok(s1 && s2, 'addsub_wp2: each change adds or takes away');
      first = S0 + s1 * A; res = first + s2 * B;
      if (s1 < 0 && s2 < 0 && !/money/.test(q)) H.ok(/are left\?$/.test(q), 'addsub_wp2: two take aways ask how many are left');
      kids = /\n/.test(f) ? [first, first, res] : [res];
    }
  }
  H.ok(first > 0 && res > 0, 'addsub_wp2: both steps stay positive');
  H.ok((f.match(/\[\]/g) || []).length === kids.length, 'addsub_wp2: one box for each step answer');
  const mx = Math.max(...nums, first, res);
  return { answer: kids.map((x) => x.toLocaleString('en-US')), score: [mx <= 10 ? 0 : mx <= 20 ? 1 : nd(mx), mx] };
};
Object.assign(module.exports.params, {
  addsub_wp2: [{ kind: 'cmp2', d: 10, money: 1, grades: ['G1'] }, { kind: 'cmp2', grades: ['G2'] }, { kind: 'chain', ctx: 'cmp', ops: '−+', grades: ['G1'] }, { kind: 'think', form: 'add', grades: ['G4'] }, { kind: 'think', form: 'sub', frame: 'none', grades: ['G4'] }, { kind: 'think', form: 'less', small: 1, frame: 'eq', grades: ['K'] },
    { kind: 'think', form: 'more', frame: 'none', grades: ['G1'] }, { kind: 'think', form: 'subtracts', frame: 'labels', grades: ['G2'] }, { kind: 'cmp1', ask: 'res', small: 1, grades: ['K'] }, { kind: 'cmp1', ask: 'res', op: '−', small: 1, short: 1, frame: 'none', grades: ['K'] }, { kind: 'cmp1', ask: 'diff', frame: 'both', grades: ['K'] },
    { kind: 'cmp1', ask: 'diff', op: '−', grades: ['K'] }, { kind: 'cmp1', ask: 'diff', find: 1, frame: 'diff', grades: ['K', 'G1'] }, { kind: 'cmp1', ask: 'diff', frame: 'short', grades: ['K'] }, { kind: 'cmp1', ask: 'start', grades: ['K', 'G1'] },
    { kind: 'chain', grades: ['K', 'G1', 'G2'], frame: 'none' }, { kind: 'chain', grades: ['G1'], round: 10 }, { kind: 'chain', u: 1, place: 1, grades: ['G2'] },
    { kind: 'chain', u: 10, money: 1, grades: ['G2'] }, { kind: 'chain', u: 100, place: 1, grades: ['G2'] }, { kind: 'chain', sold: 1, place: 1, grades: ['G3', 'G4'] }, { kind: 'chain', sold: 1, frame: 'none', grades: ['G3'] },
    { kind: 'chain', ops: '−−', grades: ['K'] }, { kind: 'three', frame: 'none', grades: ['G1', 'G2', 'G4'] }, { kind: 'three', grades: ['K'] },
    { kind: 'cmp', op: '+', grades: ['K', 'G1', 'G3'] }, { kind: 'cmp', op: '−', grades: ['G2'] }, { kind: 'cmp', op: '+', frame: 'none', grades: ['G3'] }, { kind: 'cmp', op: '−', money: 1, frame: 'labels', grades: ['G4'] },
    { kind: 'cmp', op: '+', days: 1, frame: 'labels', grades: ['G4'] }, { kind: 'cmp', op: '−', days: 1, frame: 'labels', grades: ['G4'] },
    { kind: 'diff', frame: 'labels', round: 100, grades: ['G4'] }, { kind: 'diff', ctx: 'people', grades: ['G4'] }, { kind: 'need', grades: ['K', 'G1'] }]
});
module.exports.pages.push([[{ type: 'addsub_wp2', params: { grade: 'G2', kind: 'chain' } }, { type: 'addsub_wp2', params: { grade: 'G4', kind: 'diff', frame: 'labels' } }], { count: 6, level: 'mixed' }]);

// ---- addsub_xone: counts the exchanges column by column, ones first
const exColsT = (a, b, op) => { const out = []; let c = 0; const D = Math.max(nd(a), nd(b)); for (let k = 0; k < D; k++) { const x = Math.floor(a / 10 ** k) % 10, y = Math.floor(b / 10 ** k) % 10; c = op === '+' ? (x + y + c >= 10 ? 1 : 0) : (x - c < y ? 1 : 0); out.push(!!c); } return out; };
// the key's words: "1 ten", never "1 tens", for every type of this file
Object.keys(S).filter((t) => /^addsub_/.test(t)).forEach((t) => {
  const f = S[t];
  S[t] = function (p, H) {
    const w = (p.steps || []).map((s) => [s.text, s.change, s.say].join(' | ')).join(' | ');
    H.ok(!/(?:^|[^\d.,/])1 (?:ones|tens|hundreds|thousands|jumps|cards|counters|marbles|shells)\b/.test(w), t + ': 1 one, 1 ten in the steps');
    return f.apply(this, arguments);
  };
});

S.addsub_xone = function (p, H) {
  const c = p.choices, items = c.items, pr = p.prompt, st = p.story || '';
  const parse = (s) => { const m = /^(?:[a-d]\) )?([\d,]+) ([+−]) ([\d,]+)$/.exec(s); return { a: n(m[1]), op: m[2], b: n(m[3]) }; };
  let right, m, D;
  if ((m = /^Which (sum|subtraction) (needs an exchange in the ones|needs an exchange in the tens|has 2 exchanges|needs 2 exchanges|needs no exchange)\? Circle (?:one|it)\.$/.exec(pr))) {
    // the words "needs an exchange in the ones" are true of one card only, a card with two exchanges counted too
    if (/in the/.test(m[2])) H.ok(items.filter((s) => { const q = parse(s); return exColsT(q.a, q.b, q.op)[/ones/.test(m[2]) ? 0 : 1]; }).length === 1, 'addsub_xone: only one card has the exchange asked for');
    const fits = items.map((s) => { const q = parse(s), cols = exColsT(q.a, q.b, q.op), k = cols.filter(Boolean).length; H.ok((q.op === '+') === (m[1] === 'sum'), 'addsub_xone: the cards match the question'); return /ones/.test(m[2]) ? cols[0] && k === 1 : /tens/.test(m[2]) ? cols[1] && k === 1 : /2 exch/.test(m[2]) ? k === 2 : k === 0; });
    H.ok(fits.filter(Boolean).length === 1, 'addsub_xone: exactly one card fits'); right = fits.indexOf(true); D = nd(parse(items[0]).a);
  } else if ((m = /^How many exchanges are in ([\d,]+) ([+−]) ([\d,]+)\? Circle one\.$/.exec(pr))) {
    const k = exColsT(n(m[1]), n(m[3]), m[2]).filter(Boolean).length; right = items.indexOf(String(k)); D = nd(n(m[1]));
  } else if ((m = /^(?:\w+ says |True or false\? )?([\d,]+) ([+−]) ([\d,]+) (has only one exchange|only has an exchange in the ones|has no exchange in the tens)\.$/.exec(st || pr))) {
    const cols = exColsT(n(m[1]), n(m[3]), m[2]), k = cols.filter(Boolean).length;
    const t = /only one/.test(m[4]) ? k === 1 : /in the ones/.test(m[4]) ? cols[0] && k === 1 : !cols[1];
    right = t ? 0 : 1; D = nd(n(m[1])); H.ok(items.join() === 'True,False', 'addsub_xone: True or False');
  } else {
    m = /^Does ([\d,]+) ([+−]) ([\d,]+) need an exchange\? Circle (?:Yes or No|yes or no)\.$/.exec(pr);
    right = exColsT(n(m[1]), n(m[3]), m[2]).some(Boolean) ? 0 : 1; D = nd(n(m[1]));
  }
  H.ok(right >= 0 && c.why.every((w, i) => (i === right) === !w), 'addsub_xone: each wrong choice says why');
  return { right, answer: [items[right]], score: [D] };
};
Object.assign(module.exports.params, {
  addsub_xone: [{ form: 'which', cond: 'tens', grades: ['G3'] }, { form: 'which', cond: 'two', n: 4, grades: ['G3'] }, { form: 'which', cond: 'two', op: '−', letters: 1, it: 1, grades: ['G3'] },
    { form: 'which', cond: 'ones', op: '−', n: 2, grades: ['G2'] }, { form: 'count', grades: ['G3'] }, { form: 'claim', claim: 'one', grades: ['G3'] }, { form: 'claim', claim: 'onesonly', grades: ['G2'] },
    { form: 'claim', claim: 'notens', who: 'none', grades: ['G2'] }, { form: 'need', op: '−', lower: 1, grades: ['G3'] }]
});
module.exports.pages.push([[{ type: 'addsub_xone', params: { grade: 'G3', form: 'which', cond: 'tens' } }, { type: 'addsub_xone', params: { grade: 'G3', form: 'count' } }], { count: 6, level: 'mixed' }]);

module.exports.params.addsub_fill.push({ form: 'nmore', ask: 'what', grades: ['G2'] }, { form: 'nmore', grades: ['G3'] }, { form: 'nmore', op: '−', u: 50, round: 1, grades: ['G3'] });
