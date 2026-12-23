// Independent solvers for lessons/regen/types/pk.js (PK and K picture problems). Each one works the answer out from the
// prompt, the frame, the choices' words and the picture only: it counts the things drawn in each set (<g data-set="i">)
// or part (<g data-part="name">): lesson objects (data-obj), dots and counters (data-dot="1") and cubes (data-cube="1").
// A drawing (meta.check 'teacher') is read from its key picture (meta.keyPicture): the solver counts what the key draws
// in the empty place and writes the key's words itself (s.key).
'use strict';

// the SVG inside <g data-part="NAME"> ... its matching </g>
function part(svg, name) {
  const start = svg.indexOf('<g data-part="' + name + '"');
  if (start < 0) return null;
  let i = svg.indexOf('>', start) + 1, depth = 1;
  const re = /<g[\s>]|<\/g>/g;
  re.lastIndex = i;
  let m;
  while ((m = re.exec(svg))) {
    if (m[0] === '</g>') { depth--; if (!depth) return svg.slice(i, m.index); } else depth++;
  }
  return null;
}
function count(H, svg) {
  if (svg == null) return -1;
  const objs = H.lessonObjs(svg);
  if (objs.some((o) => !o.real)) return -1;
  return objs.length + (svg.match(/data-dot="1"/g) || []).length + (svg.match(/data-cube="1"/g) || []).length;
}
function sets(H, svg) {
  const out = [];
  for (let i = 0; i < 4; i++) { const s = part(svg.replace(new RegExp('<g data-set="' + i + '"'), '<g data-part="set' + i + '"'), 'set' + i); if (s == null) break; out.push(count(H, s)); }
  return out;
}
function numOf(H, w) { return /^\d+$/.test(w) ? +w : H.parseWords(w); }
function keyed(p) { return !!(p.meta && p.meta.keyPicture && /data-key="1"/.test(p.meta.keyPicture)); }

module.exports = {
  solve: {
    pk_setpick(p, H) {
      const c = sets(H, p.picture), its = p.choices.items, pr = p.prompt;
      H.ok(c.length >= 2 && c.length <= 3 && c.length === its.length && c.every((x) => x >= 0), 'pk_setpick: 2 or 3 sets of real things, one name each');
      H.ok(p.choices.style === 'picture' && keyed(p), 'pk_setpick: circle the picture; the key loops the right set');
      if (/^[ABC]$/.test(its[0])) H.ok(JSON.stringify(H.svgTexts(p.picture)) === JSON.stringify(its), 'pk_setpick: the letters by the sets');
      let correct, score;
      const n = /(?:with|shows) (\d+)\b/.exec(pr);
      if (/zero|none/.test(pr)) { correct = c.map((x, i) => (x === 0 ? i : -1)); score = [c.length, c.includes(1) ? 1 : 0]; }
      else if (n) { correct = c.map((x, i) => (x === +n[1] ? i : -1)); const v = +n[1]; score = [v <= 3 ? 0 : v <= 5 ? 1 : v <= 8 ? 2 : v <= 10 ? 3 : 4]; }
      else {
        const few = /fewer|fewest|smallest/.test(pr), best = few ? Math.min(...c) : Math.max(...c);
        H.ok(c.filter((x) => x === best).length === 1, 'pk_setpick: one set has the most (fewest)');
        correct = c.map((x, i) => (x === best ? i : -1));
        const rest = c.filter((x) => x !== best), gap = Math.min(...rest.map((x) => Math.abs(x - best)));
        score = [Math.max(...c) > 5 ? 1 : 0, gap === 1 ? 1 : 0, c.length === 3 ? 1 : 0];
      }
      correct = correct.filter((i) => i >= 0);
      return { answer: [its[correct[0]]], correct, score };
    },

    pk_draw(p, H) {
      const pr = p.prompt, key = p.meta.keyPicture, drawn = (name) => count(H, part(key, name)), blank = (name) => count(H, part(p.picture, name));
      let m, n, txt, ans = null, score;
      if ((m = /^Draw (\w+) (counters?|dots?|[a-z]+) ?(on the plate|on the five frame|on the ten frame)?\.( Fill the top row first\.)?$/.exec(pr)) && !/^Draw 1 (more|less)\b/.test(pr)) {
        n = numOf(H, m[1]);
        H.ok(blank('drawn') <= 0 && drawn('drawn') === n, 'pk_draw: an empty place; the key draws the number');
        txt = n + ' ' + m[2] + ' drawn' + (m[3] === 'on the ten frame' && n > 5 ? ': 5 on top and ' + (n - 5) + ' below' : '');
        score = [n];
      } else if ((m = /^Color (\d+)(?: ([a-z]+))?\.( Fill the top row first\.)?$/.exec(pr))) {
        n = +m[1];
        const slots = (part(p.picture, 'drawn').match(/data-slot="1"|<rect /g) || []).length;
        H.ok(blank('drawn') === 0 && drawn('drawn') === n && slots > n, 'pk_draw: color some of the empty shapes');
        txt = m[3] ? n + ' colored' + (n > 5 ? ': the top row and ' + (n - 5) + ' below' : ' in the top row') : n + ' colored, ' + (slots - n) + ' left white';
        score = [n];
      } else if ((m = /^Draw 1 counter for each ([a-z ]+)\.$/.exec(pr))) {
        n = blank('given');
        H.ok(H.lessonObjs(part(p.picture, 'given')).every((o) => H.OBJ[o.kind].one === m[1]) && drawn('drawn') === n, 'pk_draw: one counter for each thing drawn');
        if (p.frame) { H.ok(p.frame === 'I need [] counters.', 'pk_draw: the frame asks how many counters'); ans = String(n); } else txt = n + (n === 1 ? ' counter' : ' counters');
        score = [n];
      } else if ((m = /^Draw 1 more ([a-z ]+)\.$/.exec(pr))) {
        n = blank('given');
        if (p.frame) { const f = /^1 more than (\d+) is \[\]\.$/.exec(p.frame); H.ok(!!f && +f[1] === n, 'pk_draw: the frame names the counters drawn'); ans = String(n + 1); }
        else { H.ok(drawn('drawn') === 1, 'pk_draw: the key draws 1 more'); txt = '1 drawn: now there are ' + (n + 1); }
        score = [n];
      } else if (/^Draw (1 less dot than this|the same number of dots)\.$/.test(pr)) {
        n = blank('given');
        const want = /less/.test(pr) ? n - 1 : n;
        H.ok(blank('drawn') === 0 && drawn('drawn') === want, 'pk_draw: an empty plate; the key draws the right number');
        txt = want + (want === 1 ? ' dot' : ' dots') + ' drawn';
        score = [n];
      } else if (/^Draw counters to (make 10|fill the ten frame)\.$/.test(pr)) {
        const f = p.picture.match(/data-dot="1"/g) || [], given = f.length, d = 10 - given;
        H.ok((key.match(/data-dot="1"/g) || []).length === 10, 'pk_draw: the key fills the ten frame');
        if (p.frame) { const fr = /^(\d+) and \[\] make 10\.$/.exec(p.frame); H.ok(!!fr && +fr[1] === given, 'pk_draw: the frame names the counters drawn'); ans = String(d); }
        else txt = d + (d === 1 ? ' counter' : ' counters') + ' drawn: the ten frame is full';
        score = [d];
      } else if ((m = /^Make (\d+)\. Draw more counters\.$/.exec(pr))) {
        n = +m[1];
        const given = (p.picture.match(/data-dot="1"/g) || []).length, d = n - given;
        H.ok(given >= 1 && d >= 1 && (key.match(/data-dot="1"/g) || []).length === n, 'pk_draw: some counters given; the key makes the number');
        txt = d + (d === 1 ? ' counter' : ' counters') + ' drawn: ' + given + ' and ' + d + ' make ' + n;
        score = [n];
      } else if ((m = /^Draw (?:the counters for (\d+)|(\d+) ([a-z-]+) in the empty box\. Make (\d+))\.$/.exec(pr))) {
        n = +(m[1] || m[4]);
        const given = blank('given'), add = drawn('drawn');
        H.ok(given === 10 && blank('drawn') <= 0 && add === n - 10 && (!m[2] || +m[2] === add), 'pk_draw: a full ten given; the key draws the ones to make the number');
        txt = add + ' ' + (m[3] ? (add === 1 ? m[3].replace(/s$/, '') : m[3]) : add === 1 ? 'counter' : 'counters') + ' drawn in the empty ' + (m[3] ? 'box' : 'frame') + ': 10 and ' + add + ' is ' + n;
        score = [n];
      } else if ((m = /^Draw (?:counters to show (\d+)|(\d+)\. Fill the first ten frame\. Draw the ones in the next frame)\.$/.exec(pr))) {
        n = +(m[1] || m[2]);
        H.ok(blank('frames') === 0 && drawn('frames') === n, 'pk_draw: 2 empty ten frames; the key shows the number');
        if (p.frame) { const fr = /^(\d+) (?:has 1 ten and \[\] ones|is 10 and \[\])\.$/.exec(p.frame); H.ok(!!fr && +fr[1] === n && n < 20, 'pk_draw: the frame names the number'); ans = String(n - 10); }
        else txt = '10 in the first frame and ' + (n - 10) + ' in the second';
        score = [n];
      } else { H.ok(false, 'pk_draw: a prompt the solver knows: ' + pr); return { answer: [''], score: [0] }; }
      if (ans != null) return { answer: [ans], score };
      H.ok(p.meta.check === 'teacher', 'pk_draw: a drawing is a teacher check');
      return { answer: [], key: txt, score };
    },

    // a set number in each color: the solver reads the numbers and colors from the prompt, then counts the key's colored
    // counters (cubes) in each part and checks their fill
    pk_colors(p, H) {
      const pr = p.prompt, HEX = { red: '#e04a3a', blue: '#2f6fbd', yellow: '#f2b705', green: '#3f9b3a' }, key = p.meta.keyPicture;
      let want = [], m;
      if ((m = /^Draw (.+)\.$/.exec(pr))) want = m[1].split(' and ').map((x) => { const q = /^(\d+) ([a-z]+) dots?$/.exec(x); return q ? [+q[1], q[2]] : null; });
      else if ((m = /^Color (\d+ [a-z]+(?:, \d+ [a-z]+)+)\.$/.exec(pr))) want = m[1].split(', ').map((x) => { const q = /^(\d+) ([a-z]+)$/.exec(x); return [+q[1], q[2]]; });
      else want = pr.split(/(?<=\.) /).map((x) => { const q = /^Color (\d+) (?:cubes? )?([a-z]+)\.$/.exec(x); return q ? [+q[1], q[2]] : null; });
      H.ok(want.length >= 2 && want.every((x) => x && HEX[x[1]] && x[0] >= 1) && new Set(want.map((x) => x[1])).size === want.length, 'pk_colors: the prompt names a number for each color');
      if (!want.every((x) => x && HEX[x[1]])) return { answer: [], key: '', score: [0] };
      const w = want.reduce((a, x) => a + x[0], 0), cubes = /cubes?/.test(pr);
      want.forEach((x, i) => {
        const g = part(key, 'c' + i) || '';
        const fills = [...g.matchAll(/fill="(#[0-9a-f]{6})"/g)].map((q) => q[1]);
        H.ok(count(H, g) === x[0] && fills.length === x[0] && fills.every((f) => f === HEX[x[1]]), 'pk_colors: the key colors ' + x[0] + ' ' + x[1]);
      });
      if (/^Draw/.test(pr)) H.ok(count(H, p.picture) === 0, 'pk_colors: an empty box to draw in');
      else {
        H.ok((p.picture.match(/data-slot="1"/g) || []).length === w && count(H, p.picture) === 0, 'pk_colors: as many empty counters as the whole');
        if (cubes) H.ok(want[0][0] === 10 && (p.picture.match(/<rect data-slot/g) || []).length === w, 'pk_colors: cubes, 10 in the first color');
      }
      H.ok(p.meta.check === 'teacher', 'pk_colors: a drawing is a teacher check');
      const each = want.map((x) => x[0] + ' ' + x[1]);
      return { answer: [], key: (each.length === 2 ? each.join(' and ') : each.slice(0, -1).join(', ') + ' and ' + each[each.length - 1]) + ': ' + w + ' in all', score: [w, want.length] };
    },

    // any 2 parts of a whole: the key shows one split (both parts 1 or more, as many as the whole in all)
    pk_split(p, H) {
      const pr = p.prompt, key = p.meta.keyPicture, HEX = { red: '#e04a3a', blue: '#2f6fbd', yellow: '#f2b705', green: '#3f9b3a' };
      let m, w, cols = null;
      if ((m = /^Draw (\d+) ([a-z]+) in the 2 (hoops|fields)\.$/.exec(pr))) w = +m[1];
      else if ((m = /^Draw dots on both sides\. Show (\d+)\.$/.exec(pr))) w = +m[1];
      else if ((m = /^Color 2 parts: one ([a-z]+), one ([a-z]+)\. Show (\d+)\.$/.exec(pr))) { w = +m[3]; cols = [m[1], m[2]]; }
      else if ((m = /^The whole is (\d+)\. Color 2 parts\.$/.exec(pr))) w = +m[1];
      else if ((m = /^Show 2 parts of (\d+)\. Color some ([a-z]+)\. Color the rest ([a-z]+)\.$/.exec(pr))) { w = +m[1]; cols = [m[2], m[3]]; }
      else if ((m = /^Color the (five frame|counters) ([a-z]+) and ([a-z]+)\.$/.exec(pr))) { cols = [m[2], m[3]]; w = m[1] === 'five frame' ? 5 : (p.picture.match(/data-slot="1"/g) || []).length; }
      else { H.ok(false, 'pk_split: a prompt the solver knows: ' + pr); return { answer: [], key: '', score: [0] }; }
      const a = count(H, part(key, 'a')), b = count(H, part(key, 'b'));
      H.ok(a >= 1 && b >= 1 && a + b === w, 'pk_split: the key shows 2 parts that make the whole');
      if (/^Draw/.test(pr)) H.ok(count(H, p.picture) === 0, 'pk_split: nothing drawn yet');
      else H.ok((p.picture.match(/data-slot="1"/g) || []).length === w && count(H, p.picture) === 0, 'pk_split: as many empty counters as the whole');
      if (cols) {
        const fa = [...part(key, 'a').matchAll(/fill="(#[0-9a-f]{6})"/g)].map((q) => q[1]), fb = [...part(key, 'b').matchAll(/fill="(#[0-9a-f]{6})"/g)].map((q) => q[1]);
        H.ok(fa.every((f) => f === HEX[cols[0]]) && fb.every((f) => f === HEX[cols[1]]), 'pk_split: each part in its color');
      }
      H.ok(p.meta.check === 'teacher' && /for example/.test(p.meta.answerText), 'pk_split: a teacher check; the answer says "for example"');
      const ex = m && /^Draw (\d+) ([a-z]+) in the 2 (hoops|fields)\.$/.test(pr) ? w + ' ' + m[2] + ' in all, for example ' + a + ' in one ' + m[3].replace(/s$/, '') + ' and ' + b + ' in the other'
        : 'any 2 parts that make ' + w + ', for example ' + (cols ? a + ' ' + cols[0] + ' and ' + b + ' ' + cols[1] : a + ' and ' + b);
      return { answer: [], key: ex, score: [w] };
    },

    pk_towers(p, H) {
      const m = /^Draw (?:towers|a picture) to show (\d+) is (less than|greater than|equal to) (\d+)\.$/.exec(p.prompt);
      H.ok(!!m, 'pk_towers: the question');
      if (!m) return { answer: [], key: '', score: [0] };
      const a = +m[1], b = +m[3], key = p.meta.keyPicture;
      H.ok(m[2] === 'less than' ? a < b : m[2] === 'greater than' ? a > b : a === b, 'pk_towers: the sentence is true');
      H.ok(count(H, part(key, 'a')) === a && count(H, part(key, 'b')) === b && count(H, part(p.picture, 'a')) === 0 && count(H, part(p.picture, 'b')) === 0, 'pk_towers: empty places; the key draws the 2 towers');
      H.ok(!p.frame && [p.picture, key].every((pic) => (pic.match(/>(\d+)<\/text>/g) || []).map((x) => parseInt(x.slice(1), 10)).join(' ') === a + ' ' + b), 'pk_towers: the numbers under the towers');
      const c = (n) => n + (n === 1 ? ' cube' : ' cubes'), sign = { 'less than': '<', 'greater than': '>', 'equal to': '=' }[m[2]];
      return { answer: [], key: 'a tower of ' + c(a) + ' and a tower of ' + c(b) + ': ' + a + ' ' + sign + ' ' + b, score: [Math.max(a, b)] };
    },

    pk_parts(p, H) {
      const a = count(H, part(p.picture, 'a')), b = count(H, part(p.picture, 'b')), pr = p.prompt;
      const kb = count(H, part(p.meta.keyPicture, 'b'));
      H.ok(a >= 1 && b >= 0, 'pk_parts: the parts are drawn');
      const W = /(?:The whole is|There are|Make) (\d+)\b|^(\d+) (?:beanbags|frogs)\./.exec(pr), whole = W ? +(W[1] || W[2]) : a + b;
      const where = { 'on the log': 'a', 'in the pool': 'b', inside: 'a', outside: 'b', 'on this wing': 'a', 'on the other wing': 'b', 'on the other plate': 'b' };
      let m, out;
      if (/How many are (in the pool|outside|on the other wing)\?$/.test(pr) && p.frame) {
        H.ok(a + b === whole, 'pk_parts: both parts make the whole');
        return { answer: [String(a), String(b)], score: [whole] };
      }
      if ((m = /^Count the (\w+) (on the log|in the pool|inside|outside)\. Circle the number\.$/.exec(pr))) {
        const t = where[m[2]] === 'a' ? a : b;
        out = { answer: [String(t)] };
      } else if (/^Draw|Draw the/.test(pr) || /Draw (the )?(other part|\w+ (in the pool|outside|on the other wing))/.test(pr)) {
        const mk = /^Draw (\d+) \w+ on the other wing\. Make (\d+)\.$|^Draw (\d+) \w+ (?:on the other plate|outside|in the pool)\. Make (\d+)\.$/.exec(pr);
        const need = whole - a;
        if (mk) H.ok(+(mk[1] || mk[3]) === need, 'pk_parts: the number to draw makes the whole');
        H.ok(b === 0 && kb === need, 'pk_parts: the other part is empty; the key draws it');
        const thing = /frogs|beanbags|spots|dots/.exec(pr) ? /frogs|beanbags|spots|dots/.exec(pr)[0] : (/data-obj="frog"/.test(p.picture) ? 'frogs' : /data-obj="beanbag"/.test(p.picture) ? 'beanbags' : /ellipse[^>]*#e53935/.test(p.picture) ? 'spots' : 'dots');
        const wh = thing === 'frogs' ? 'in the pool' : thing === 'beanbags' ? 'outside' : thing === 'spots' ? 'on the other wing' : 'on the other plate';
        return { answer: [], key: need + ' ' + (need === 1 ? thing.replace(/s$/, '') : thing) + ' ' + wh, score: [whole] };
      } else {
        // the missing part: whole minus the part given
        H.ok(!!W && whole > a, 'pk_parts: the whole is given');
        const given = /(\d+) (?:is|are) (on the log|inside)/.exec(pr);
        if (given) H.ok(+given[1] === a, 'pk_parts: the part said is the part drawn');
        if (p.frame) H.ok(b === 0 && kb === whole - a, 'pk_parts: the other part is empty; the key draws it');
        else H.ok(a + b === whole, 'pk_parts: the picture shows the whole');
        out = { answer: [String(whole - a)] };
      }
      if (p.choices) out.correct = p.choices.items.map((x, i) => (x === out.answer[0] ? i : -1)).filter((i) => i >= 0);
      out.score = [a + b > whole ? a + b : whole];
      return out;
    },

    pk_double(p, H) {
      const pr = p.prompt;
      const pot = /^Put (\d+) (\w+) into the doubling pot\. What comes out\?$/.exec(pr);
      if (pot) {   // round 4: the things that go in are drawn; the box is the double
        const n = count(H, part(p.picture, 'in'));
        H.ok(n === +pot[1] && p.frame === 'Double ' + n + ' is [].', 'pk_double: the pot gets the things said');
        return { answer: [String(2 * n)], score: [n] };
      }
      if (p.choices && p.choices.style === 'picture') {
        const prs = [0, 1, 2].map((i) => {
          const s = part(p.picture.replace(new RegExp('<g data-set="' + i + '"'), '<g data-part="set' + i + '"'), 'set' + i);
          return s == null ? null : [count(H, part(s, 'l')), count(H, part(s, 'r'))];
        }).filter(Boolean);
        H.ok(prs.length === p.choices.items.length && keyed(p), 'pk_double: one name per domino; the key loops one');
        const correct = prs.map((x, i) => (x[0] === x[1] ? i : -1)).filter((i) => i >= 0);
        const h = correct.length ? prs[correct[0]][0] : 0;
        return { answer: [p.choices.items[correct[0]]], correct, score: [h] };
      }
      const l = count(H, part(p.picture, 'l')), r = count(H, part(p.picture, 'r'));
      if (/^Double or not double\?/.test(pr)) {
        const w = l === r ? 'double' : 'not double';
        return { answer: [w], correct: p.choices.items.map((x, i) => (x === w ? i : -1)).filter((i) => i >= 0), score: [l] };
      }
      if (p.choices) {
        const m = /double (\d+)|^Put (\d+) in/.exec(pr), h = m ? +(m[1] || m[2]) : l;
        H.ok(l === h && r === h, 'pk_double: the picture shows the double');
        if (p.choices.pre != null) H.ok(p.choices.pre === 'Double ' + h + ' is', 'pk_double: the sentence names the double');
        const t = String(2 * h);
        return { answer: [t], correct: p.choices.items.map((x, i) => (x === t ? i : -1)).filter((i) => i >= 0), score: [h] };
      }
      const kr = count(H, part(p.meta.keyPicture, 'r')), m = /double (\d+)/.exec(pr);
      H.ok(r === 0 && kr === l && (!m || +m[1] === l), 'pk_double: one side to copy; the key draws the same');
      if (p.frame) { H.ok(p.frame === 'Double ' + l + ' is [].', 'pk_double: the box names the double'); return { answer: [String(2 * l)], score: [l] }; }
      return { answer: [], key: l + ' drawn: double ' + l + ' is ' + 2 * l, score: [l] };
    },

    pk_pairs(p, H) {
      const pr = p.prompt;
      if (/^Circle the group where everyone has a partner\.$/.test(pr)) {
        const c = sets(H, p.picture), correct = c.map((x, i) => (x % 2 === 0 ? i : -1)).filter((i) => i >= 0);
        H.ok(c.length === 2 && keyed(p), 'pk_pairs: 2 groups; the key loops one');
        const mn = Math.min(...c);
        return { answer: [p.choices.items[correct[0]]], correct, score: [mn <= 3 ? 0 : mn <= 7 ? 1 : mn <= 10 ? 2 : 3] };
      }
      const n = count(H, p.picture);
      const sc = [n <= 3 ? 0 : n <= 7 ? 1 : n <= 10 ? 2 : 3];
      if (/with no partner\.$/.test(pr)) {
        H.ok(n % 2 === 1 && keyed(p), 'pk_pairs: an odd number; the key circles the one left over');
        const correct = p.choices.items.map((x, i) => (/on its own/.test(x) ? i : -1)).filter((i) => i >= 0);
        return { answer: [p.choices.items[correct[0]]], correct, score: [n <= 3 ? 0 : n <= 9 ? 1 : 2] };
      }
      if (/^Draw a loop around each pair\.$/.test(pr)) {
        const loops = (p.meta.keyPicture.match(/<rect data-key="1"/g) || []).length;
        H.ok(loops === Math.floor(n / 2), 'pk_pairs: the key loops each pair');
        return { answer: [], key: loops + (loops === 1 ? ' loop' : ' loops') + (n % 2 ? ' and 1 left over' : ''), score: sc };
      }
      const said = /^(\d+) \w+\. /.exec(pr);
      if (said) H.ok(+said[1] === n, 'pk_pairs: the number said is the number drawn');
      if (p.frame) { H.ok(p.frame === '[] pairs. [] left over.', 'pk_pairs: the frame'); return { answer: [String(Math.floor(n / 2)), String(n % 2)], score: sc }; }
      const w = n % 2 ? 'odd' : 'even';
      return { answer: [w], correct: p.choices.items.map((x, i) => (x === w ? i : -1)).filter((i) => i >= 0), score: sc };
    },

    pk_match(p, H) {
      const A = H.lessonObjs(part(p.picture, 'a')), B = H.lessonObjs(part(p.picture, 'b'));
      H.ok(A.length >= 2 && B.length >= 1 && A.every((o) => o.real) && B.every((o) => o.real), 'pk_match: 2 rows of real things');
      const a1 = H.OBJ[A[0].kind].one, b1 = H.OBJ[B[0].kind].one;
      H.ok(new RegExp('[Ee]ach ' + a1 + ' (?:can )?have an? ' + b1 + '\\b').test(p.prompt), 'pk_match: the words name the things drawn');
      const w = B.length >= A.length ? 'Yes' : 'No';
      const spread = B.length > 1 && B[1].x - B[0].x > 60 ? 1 : 0, close = Math.abs(A.length - B.length) <= 1 ? 1 : 0;
      return { answer: [w], correct: p.choices.items.map((x, i) => (x === w ? i : -1)).filter((i) => i >= 0), score: [spread, close, A.length] };
    },

    pk_words(p, H) {
      const c = p.choices;
      let m, w;
      if ((m = /^(\w+) has (\d+) \w+\. (\w+) has (\d+) \w+\. Circle the word\.$/.exec(p.prompt))) {
        const x = +m[2], y = +m[4];
        if (/ and .* have the$/.test(c.pre)) { H.ok(x === y, 'pk_words: "the same" only when they are the same'); w = 'same'; }
        else {
          const who = /^(\w+) has$/.exec(c.pre)[1], mine = who === m[1] ? x : y, other = who === m[1] ? y : x;
          w = mine === other ? 'same' : mine < other ? 'fewer' : 'more';
        }
        return { answer: [w], correct: c.items.map((x2, i) => (x2 === w ? i : -1)).filter((i) => i >= 0), score: [Math.max(x, y)] };
      }
      const x = +/^(\d+) is$/.exec(c.pre)[1], y = +/^(\d+)\.$/.exec(c.post)[1];
      w = x < y ? 'less than' : x > y ? 'greater than' : 'equal to';
      return { answer: [w], correct: c.items.map((x2, i) => (x2 === w ? i : -1)).filter((i) => i >= 0), score: [Math.max(x, y)] };
    }
  },
  PARAMS: {
    pk_setpick: [{}, { which: 'fewer' }, { which: 'n' }, { which: 'zero' }, { look: 'frame', which: 'n', q: 'shows' }, { look: 'dots', which: 'n', hw: 'plate' },
      { look: 'tower', named: 1, hw: 'tower' }, { lt: 1, named: 1, hw: 'box', grades: 'K' }, { lt: 1, k3: 1, q: 'greatest', grades: 'K' }, { which: 'zero', hw: 'plate', obj: 'dates', named: 1 },
      { look: 'frame', which: 'fewer', hw: 'ten frame' }, { which: 'n', lt: 1, k3: 1, hw: 'group', grades: 'K' }, { q: 'find', hw: 'group' }],
    pk_draw: [{}, { holder: 'plate' }, { holder: 'frame5' }, { holder: 'frame10', top: 1 }, { word: 1, grades: 'K' }, { obj: 'spoons' }, { ask: 'color', obj: 'circles' }, { ask: 'color', holder: 'frame10' },
      { ask: 'each', obj: 'bird' }, { ask: 'each', box: 1, grades: 'K' }, { ask: 'more', obj: 'date' }, { ask: 'more', box: 1, grades: 'K' }, { ask: 'less' }, { ask: 'same' },
      { ask: 'make10' }, { ask: 'make10', box: 1, grades: 'K' }, { ask: 'makeN' }, { ask: 'teen' }, { ask: 'teen', box: 1, grades: 'K' },
      { ask: 'teen', box: 'is10', grades: 'K' }, { ask: 'teen', q: 'fill', grades: 'K' }, { ask: 'teen10', q: 'for' }, { ask: 'teen10', q: 'make', obj: 'pom-poms' }],
    pk_colors: [{ q: 'color', c1: 'red', c2: 'blue' }, { q: 'color', c1: 'red', c2: 'yellow' }, { q: 'draw', c1: 'red', c2: 'blue' }, { q: 'list', c1: 'red', c2: 'yellow', c3: 'blue' }, { q: 'cubes', c1: 'yellow', c2: 'blue' }],
    pk_split: [{ q: 'hoops' }, { q: 'hoops', obj: 'sheep', place: 'fields' }, { q: 'sides' }, { q: 'counters', c1: 'red', c2: 'yellow' }, { q: 'counters', hw: 'frame5', c1: 'red', c2: 'yellow', d: 5 }, { q: 'show', c1: 'red', c2: 'blue' }, { q: 'whole' }, { q: 'some', c1: 'red', c2: 'yellow' }],
    pk_towers: [{ rel: 'lt' }, { rel: 'gt' }, { rel: 'eq' }],
    pk_parts: [{ ask: 'both' }, { ask: 'both', scene: 'bug' }, { ask: 'both', scene: 'hoop' }, {}, { part: 'a' }, { scene: 'hoop' }, { scene: 'hoop', part: 'a' }, { ask: 'missing' }, { ask: 'missing', scene: 'hoop' }, { ask: 'missing', scene: 'bug' },
      { ask: 'draw' }, { ask: 'draw', scene: 'hoop' }, { ask: 'draw', scene: 'bug', q: 'make' }, { ask: 'draw', scene: 'plates', q: 'other' }, { ask: 'draw', scene: 'bug', q: 'other' }],
    pk_double: [{ ask: 'is' }, { ask: 'is', look: 'bug' }, { ask: 'pick' }, { ask: 'find' }, { ask: 'find', q: 'count', look: 'domino' }, { ask: 'find', q: 'pot' }, { ask: 'find', q: 'potobj', obj: 'cubes' }, { ask: 'find', q: 'potobj', obj: 'dots' }, { ask: 'find', q: 'potobj', obj: 'strawberries' }, { ask: 'draw', q: 'show' }, { ask: 'draw', q: 'showis' },
      { ask: 'draw' }, { ask: 'draw', q: 'wing', look: 'bug' }, { ask: 'draw', q: 'more' }, { ask: 'draw', q: 'side', look: 'domino' }],
    pk_pairs: [{}, { q: 'pairs' }, { q: 'npairs' }, { q: 'noe' }, { q: 'noe2' }, { q: 'circle', obj: 'apples' }, { ask: 'alone', obj: 'apple' }, { ask: 'group' }, { ask: 'loops' }],
    pk_match: [{}, { claim: 1 }, { a: 'bird', b: 'apple' }],
    pk_words: [{ ask: 'fms' }, { ask: 'fms', same: 1 }, { ask: 'lgt' }, { ask: 'lgt', eq: 1, lead: 'Count. Circle the words.' }]
  }
};
