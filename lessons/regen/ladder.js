/* Elementary Math: Regenerate engine, the difficulty ladder (Tim, 5 Dec: "Easier / Harder: a full ladder for every problem").
 *
 * Every problem with Regenerate buttons climbs a ladder of levels, one level per press:
 *   Prerequisite levels  the skills this one builds on (the pathway's "Builds on" chain, the lesson's own Check), easiest first
 *   core levels          the type's own tiers that keep the SAME MODEL (blocks stay blocks, counters stay counters) and
 *                        the lesson's own kind (its op, 1 / 10 / 100 more ...), in the type's order, easy to hard
 *   Enrichment levels    reasoning with the same model ("Is Tiny right?"), the next lessons in the chain, and for Grade 5
 *                        and the top of a strand Grade 6 CCSS (6.NS, 6.RP, 6.EE, 6.G, 6.SP)
 * Same keeps the level; Easier / Harder move exactly one level; the level shows as "Level n of N".
 * The Prerequisite and Enrichment levels are chosen when the player's data is built (lessons/player/build_regen_matches.py);
 * the core levels come from Regen.ladder.core(type, params) here, so the player, the build and the audits agree.
 *
 *   Regen.ladder.modelOf(p)                 -> the problem's model ('base ten blocks', 'number line', 'none+circle' ...)
 *   Regen.ladder.core(type, params)         -> { tiers: [tier index ...], at: index of the lesson's own tier, model }
 *   Regen.ladder.measure(p)                 -> { max, dp }: the problem's biggest number and most decimal places
 *   Regen.ladder.within(p, grade, own)      -> is it in the grade's number range (CCSS: G3 to 1,000), or no bigger than
 *                                              the lesson problem's own Same (own) when the lesson itself goes further?
 *   Regen.ladder.gradeFor(p)                -> the lowest grade whose range holds the problem ('G4' ... 'G6')
 *   Regen.ladder.problem(level, level, seed) -> a problem at a ladder level ({type, params} with params.tier set)
 *   Regen.ladder.page(levels, at, opts, seed) -> a practice page CENTRED on level `at`: 8 problems, 2 from the level below,
 *                                              4 at the level, 2 from the level above (a neighbour only when it is the same
 *                                              type and model, or a word problem's edge tier; otherwise the level itself),
 *                                              easy to hard, with its key.
 */
(function (root) {
  'use strict';
  var R = (typeof module !== 'undefined' && module.exports) ? require('./regen.js') : root.Regen;
  if (R.ladder) return;

  // the model a problem is drawn with: its picture's name (aria-label, numbers dropped) and how it is answered
  function modelOf(p) {
    var m = /aria-label="([^"]*)"/.exec(p.picture || ''), s = 'none';
    if (m) s = m[1].replace(/\s*[\d,.]+.*$/, '').replace(/ from .*$/, '').trim() || 'picture';
    if (p.choices) s += '+' + p.choices.style;
    return s;
  }

  var SKIP = { grade: 1, story: 1, avoid: 1, form: 1, which: 1, tier: 1, af: 1 };   // af: the answer form of a formLadder tier
  var CORE = {};
  // the tiers of the lesson's own kind whose problems keep the lesson problem's model (3 codes each)
  function core(type, params) {
    var P = Object.assign({}, params), key = type + '|' + JSON.stringify(Object.keys(P).sort().map(function (k) { return [k, P[k]]; }));
    if (CORE[key]) return CORE[key];
    var list = R.tiers(type, P), same = R.generate(type, P, 'same', 'v1'), at = same.tier, model = modelOf(same);
    var kind = function (i) { return Object.keys(P).every(function (k) { return SKIP[k] || list[i][k] == null || list[i][k] === P[k]; }); };
    var tiers = [], size = {};
    for (var i = 0; i < list.length; i++) {
      if (i !== at && !kind(i)) continue;
      var good = true, mx = 0, dp = 0;
      for (var s = 1; s <= 3 && good; s++) {
        try {
          var q = R.generate(type, Object.assign({}, P, { tier: i }), 'same', 'v' + s), k = measure(q);
          // a type whose tiers step through answer forms (def.formLadder: lettered choices, digit boxes, a writing line)
          // keeps its model when only the answer form changes
          if (i !== at && (R.TYPES[type].formLadder ? modelOf(q).split('+')[0] !== model.split('+')[0] : modelOf(q) !== model)) good = false;
          mx = Math.max(mx, k.max); dp = Math.max(dp, k.dp);
        } catch (e) { good = false; }
      }
      if (good || i === at) { tiers.push(i); size[i] = { max: mx, dp: dp }; }
    }
    // easy to hard by size (the band of the biggest number, then decimal places), the type's own order within a band;
    // a level below the lesson's own that is bigger than the grade (and the lesson problem) is not an easier level: left out
    var b = function (i) { return band(size[i].max) * 10 + size[i].dp; };
    // (def.formLadder: the type's own tier order is already easy to hard, form by form)
    // (def.ownOrder: so are the estimate types: line by line, then how close the choices are; audit, 22 Dec)
    // (def.ladderOrder: the type puts its tiers in order, easy to hard, and leaves out the ones that are not the lesson's kind)
    if (R.TYPES[type].ladderOrder) tiers = R.TYPES[type].ladderOrder(P, tiers, at);
    else if (!R.TYPES[type].formLadder && !R.TYPES[type].ownOrder) tiers.sort(function (x, y) { return (b(x) - b(y)) || (x - y); });
    var r = rangeOf(P.grade), own = size[at] || { max: 0, dp: 0 };
    var ai = tiers.indexOf(at);
    // (ownOrder 'all', the fraction types: every tier stays, 1/2 of 900 ml is easier than 3/8 of QR 320)
    if (R.TYPES[type].ownOrder !== 'all') tiers = tiers.filter(function (i, j) { return j >= ai || (size[i].max <= Math.max(r.max, own.max) && size[i].dp <= Math.max(r.dp, own.dp) && size[i].max <= Math.max(own.max, 10) * 10); });
    return (CORE[key] = { tiers: tiers, at: tiers.indexOf(at), model: model });
  }

  // grade number ranges (CCSS): the biggest whole number and the most decimal places a grade works with
  var GMAX = { PK: 20, K: 100, G1: 120, G2: 1000, G3: 1000, G4: 1000000, G5: 10000000 };
  var GDP = { PK: 0, K: 0, G1: 0, G2: 0, G3: 1, G4: 2, G5: 3 };
  var ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  function band(n) { n = Math.abs(n); return n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : n <= 99 ? 3 : 2 + String(Math.floor(n)).length; }
  // the size of a problem: its biggest number and its most decimal places, in the words, the frame and the answer
  var NUM = /\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?/g;
  function measure(p) {
    var t = [p.story, p.prompt, p.frame, p.answer].concat(p.choices && p.choices.rows ? p.choices.rows.map(function (x) { return x.text; }) : []).join(' ');
    t = t.replace(/\b[1-5]\.(?:NBT|NF|OA|MD|G|CC|NS|RP|EE|SP)\b[.\w]*/g, ' ');
    var mx = 0, dp = 0;
    (t.match(NUM) || []).forEach(function (x) { var v = Number(x.replace(/,/g, '')), i = x.indexOf('.'); if (v > mx) mx = v; if (i >= 0) dp = Math.max(dp, x.length - i - 1); });
    return { max: mx, dp: dp };
  }
  function rangeOf(g) { return { max: GMAX[g] || 1e7, dp: GDP[g] == null ? 3 : GDP[g] }; }
  // is the problem within the grade's range (or the lesson problem's own size, when the lesson goes further)?
  function within(p, g, own) {
    var k = measure(p), r = rangeOf(g), o = own ? measure(own) : { max: -1, dp: -1 };
    return k.max <= Math.max(r.max, o.max) && k.dp <= Math.max(r.dp, o.dp);
  }
  function gradeFor(p) {
    var k = measure(p);
    for (var i = 0; i < ORDER.length; i++) { var r = rangeOf(ORDER[i]); if (k.max <= r.max && k.dp <= r.dp) return ORDER[i]; }
    return 'G6';
  }

  function problem(level, seed) {
    return R.generate(level.type, Object.assign({}, level.params), 'same', seed);
  }

  // practice page centred on one ladder level
  function page(levels, at, opts, seed) {
    opts = opts || {};
    var count = opts.count || 8, code = R.codeOf(seed == null ? 1 : seed), L = levels[at];
    // a word problem's edge tiers (wp_*: K within 3 and 5, Grade 6 above Grade 5) are the same type and routine: they are neighbours too
    var ok = function (j) { var x = levels[j]; return x && x.type === L.type && (x.kind === 'core' && L.kind === 'core' || /^wp_/.test(L.type)); };
    var below = ok(at - 1) ? at - 1 : at, above = ok(at + 1) ? at + 1 : at;
    var q = Math.max(1, Math.round(count / 4)), plan = [];
    for (var i = 0; i < count; i++) plan.push(i < q ? below : i >= count - q ? above : at);
    var problems = [], seen = [];
    plan.forEach(function (j, idx) {
      // the slot's own level, a new problem; then (a level with only a few problems: count to 5, a half of a shape ...)
      // a problem may come again on the page; only then the lesson's level
      var tries = [[j, true, 10], [j, false, 3]].concat(j === at ? [] : [[at, true, 6]]), p = null, err = null;
      for (var a = 0; a < tries.length && !p; a++) {
        var lv = levels[tries[a][0]];
        for (var t = 0; t < tries[a][2] && !p; t++) {
          try {
            var P = Object.assign({}, lv.params, tries[a][1] ? { avoid: seen.slice() } : {});
            p = R.generate(lv.type, P, 'same', 'v' + (R.util.fnv(code + '|' + idx + '|' + a + '|' + t) % 1000000));
            p.ladderLevel = tries[a][0];
          } catch (e) { err = e; p = null; }
        }
      }
      if (!p) throw err || new Error('Could not make the practice page');
      p.number = idx + 1; p.section = 0; p.stars = p.ladderLevel < at ? 1 : p.ladderLevel > at ? 3 : 2; p.code = code;
      seen.push(R.signature(p)); problems.push(p);
    });
    return {
      code: code, count: count, layout: 'mixed', level: 'ladder', at: at, problems: problems,
      key: problems.map(function (p) { return { number: p.number, answer: p.answer, parts: p.answerParts, boxes: p.boxes, mistake: p.key.mistake }; })
    };
  }

  // the whole ladder of one lesson problem, from its regen_matches.json entry:
  //   lad = { p: [spec index ...] Prerequisite levels, easiest first; c: [tier ...] core tiers; a: the lesson's own core
  //           level; g: [grade ...] the grade each core tier's numbers belong to; e: [spec index ...] Enrichment levels }
  //   specs[i] = [type, params, kind 'pre' | 'enr', label, grade, standard]
  // -> { levels: [{ type, params, kind: 'pre' | 'core' | 'enr', label, grade, std }], at }
  var GNAME = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5', G6: 'Grade 6' };
  function levels(type, params, lad, specs) {
    var out = [], g0 = params.grade, gi = function (g) { return ORDER.indexOf(g) < 0 ? 7 : ORDER.indexOf(g); };
    var spec = function (i) {
      var s = specs[i];
      return { type: s[0], params: s[1], kind: s[2], label: s[3], grade: s[4] || s[1].grade, std: s[5] || '' };
    };
    (lad.p || []).forEach(function (i) { out.push(spec(i)); });
    var at = out.length + (lad.a || 0);
    (lad.c || []).forEach(function (t, j) {
      var g = (lad.g || [])[j] || g0;
      out.push({ type: type, params: Object.assign({}, params, { tier: t }), kind: 'core', grade: g,
        label: gi(g) > gi(g0) ? 'Enrichment: ' + GNAME[g] + ' numbers' : '' });
    });
    (lad.e || []).forEach(function (i) { out.push(spec(i)); });
    return { levels: out, at: at };
  }
  // the words for a level: "Level 3 of 9", and its label ("Prerequisite: Count objects", "Enrichment: 6.RP.A.3c ...")
  function levelName(L, j) { return 'Level ' + (j + 1) + ' of ' + L.levels.length; }

  R.ladder = { modelOf: modelOf, core: core, rangeOf: rangeOf, within: within, measure: measure, gradeFor: gradeFor, band: band, problem: problem, page: page,
    levels: levels, levelName: levelName, GMAX: GMAX, GDP: GDP, GNAME: GNAME };
  if (typeof module !== 'undefined' && module.exports) module.exports = R.ladder;
})(typeof window !== 'undefined' ? window : this);
