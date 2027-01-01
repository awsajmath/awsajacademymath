/* The Extra practice sheet (Tim, 13 Dec: "when a short lesson cuts problems, students get an extra sheet for homework or
   independent work"; /mnt/project-files/short-homework/PLAN.md). Built with the Regenerate engine (lessons/regen/regen.js,
   ladder.js) from the lesson's TAUGHT problem types: the I Do, We Do and You Do problems that regen_matches.json matches
   (no warm-up or Check types; a lesson with none of those uses its Exit types).
   - Up to 3 problem types (the ones the lesson uses most), about 8 new problems, easy to hard (1, 2, 3 stars like the
     sheet). Core: the level below the lesson's own, the lesson's own, the level above (never an Enrichment level, never
     another type or model). Support: two levels below, one below, the lesson's own.
   - Every problem keeps to the LESSON'S SKILL (lessons/regen/skillfit.js; the signatures in xpsheet_skills.json, built by
     lessons/regen/build_xpskills.js from the lesson's own I Do, We Do and You Do problems, title and I can line): the
     same operation and key feature (adds 10s across a 100, 2-digit by 2-digit, 3-digit by 1-digit), easier = smaller
     numbers with that feature, harder = bigger. Only the levels whose problems pass are used. A lesson with fewer than 6
     problems on its skill (Core or Support) has no sheet: available() is false.
   - The same lesson and level always give the same problems, so the sheet and its key always agree.
   - A4 portrait pages like the lesson sheet: Name / Date, a blue title bar "Extra practice (for homework or independent
     work)", the lesson title under it, each problem in a box with a big blue circled number, big pictures, room to write.
     Key pages: the same pages, answers filled in bold, title "Extra practice (for homework or independent work): answer key".
   - The pages are laid out and fitted here (a hidden frame with the sheet's own CSS), so they print the same anywhere.
   API (short.js and shortprint.js use it; xpsheet_preview.html shows it):
     window.AwsajXpSheet = {
       available() -> Promise<bool>        does this lesson (window.LESSON) have 6 or more problems on its skill?
       build({ level: 'core'|'support', count? }) -> Promise<{ title, pages: [html], keyPages: [html], css, problems, report }>
     }
   The planner (no DOM) also runs in node for the audits: require('lessons/player/xpsheet.js').plan(Regen, matches, specs, opts). */
(function (root) {
  'use strict';
  var NODE = typeof window === 'undefined';
  if (!NODE && window.AwsajXpSheet) return;

  /* ------------------------------------------------------------------ the plan (no DOM: node and the browser) */
  var TAUGHT = ['ido', 'wedo', 'youdo'], PREFER = { youdo: 0, wedo: 1, ido: 2, exit: 3 };
  var TITLE = 'Extra practice (for homework or independent work)';
  var stableKey = function (type, params) {
    var P = {}; Object.keys(params || {}).sort().forEach(function (k) { if (k !== 'tier' && k !== 'lead') P[k] = params[k]; });
    return type + '|' + JSON.stringify(P);
  };
  // the lesson's taught types: [{ type, params, lad, n (how many lesson problems), first (lesson order) }], at most max
  function taught(ms, max) {
    var t = (ms || []).filter(function (m) { return TAUGHT.indexOf(m[0]) >= 0; });
    if (!t.length) t = (ms || []).filter(function (m) { return m[0] === 'exit'; });
    var groups = {}, order = [];
    t.forEach(function (m, i) {
      var k = stableKey(m[2], m[3]), g = groups[k];
      if (!g) { g = groups[k] = { key: k, type: m[2], params: m[3], lad: m[5] || null, part: m[0], n: 0, first: i, tiers: [] }; order.push(g); }
      g.n++; if (g.tiers.indexOf(m[3].tier) < 0) g.tiers.push(m[3].tier);
      // the You Do problem is the one students do on their own: its level is the sheet's level
      if (PREFER[m[0]] < PREFER[g.part]) { g.type = m[2]; g.params = m[3]; g.lad = m[5] || null; g.part = m[0]; }
    });
    var top = order.slice().sort(function (a, b) { return (b.n - a.n) || (a.first - b.first); }).slice(0, max || 3);
    return order.filter(function (g) { return top.indexOf(g) >= 0; });
  }
  // a group's levels: the same type and model, the lesson's own level and its neighbours (no Enrichment, no other type)
  function levelsOf(Rg, g, specs) {
    var Ld = null;
    if (g.lad && Rg.ladder) { try { Ld = Rg.ladder.levels(g.type, g.params, g.lad, specs || []); } catch (e) { Ld = null; } }
    if (!Ld && Rg.ladder) {
      var c = Rg.ladder.core(g.type, g.params);
      Ld = { levels: c.tiers.map(function (t) { return { type: g.type, params: Object.assign({}, g.params, { tier: t }), kind: 'core', label: '' }; }), at: c.at };
    }
    // a small level runs out of new problems: the type's other tiers with the same model (ladder.js core) and the tiers of the
    // lesson's other problems of this type come after the ladder, used only when the ladder's own levels have none left
    var have = {}; Ld.levels.forEach(function (x) { if (x.kind === 'core' && x.type === g.type) have[x.params.tier] = 1; });
    var more = [];
    try { more = Rg.ladder.core(g.type, g.params).tiers.slice(); } catch (e) { }
    // (a size tag in the params, s: the lesson's own size, keeps the core to that size: the other sizes too)
    if (g.params.s != null) try { var P0 = Object.assign({}, g.params); delete P0.s; Rg.ladder.core(g.type, P0).tiers.forEach(function (t) { if (more.indexOf(t) < 0) more.push(t); }); } catch (e) { }
    (g.tiers || []).forEach(function (t) { if (more.indexOf(t) < 0) more.push(t); });
    Ld = { levels: Ld.levels.slice(), at: Ld.at };
    more.forEach(function (t) { if (t != null && !have[t]) { have[t] = 1; Ld.levels.push({ type: g.type, params: Object.assign({}, g.params, { tier: t }), kind: 'core', label: '', extra: true }); } });
    var own = Ld.levels[Ld.at];
    var ok = function (j) { var x = Ld.levels[j]; return !!x && x.kind === 'core' && x.type === own.type && !/^Enrichment/.test(x.label || ''); };
    var step = function (j, d, k) { for (var i = 0; i < k && ok(j + d) && !Ld.levels[j + d].extra; i++) j += d; return j; };
    return { Ld: Ld, at: Ld.at, step: step, ok: ok };
  }
  // the skill fit (lessons/regen/skillfit.js, Tim 13 Dec: "every problem practices the lesson's skill"): a group's levels are
  // the type's tiers whose problems fit the lesson's skill (fit(p).ok for most of a few tries, and in the grade's numbers),
  // easy to hard by size. The lesson's own model (blocks, a number line ...) is kept when two or more of its tiers fit; else
  // the fitting tiers of any model. The lesson's own level is its own tier when it fits, else the fitting tier nearest in size.
  var SKIPK = { grade: 1, story: 1, avoid: 1, form: 1, which: 1, tier: 1, af: 1, lead: 1, s: 1 };
  function fitLevelsOf(Rg, g, specs, fit, cache) {
    var key = g.key + '|fit';
    if (cache && cache[key]) return cache[key];
    var base = levelsOf(Rg, g, specs), own = base.Ld.levels[base.at], LD = Rg.ladder;
    var list = []; try { list = Rg.tiers(g.type, g.params) || []; } catch (e) { list = []; }
    var ownP = null; try { ownP = Rg.generate(own.type, own.params, 'same', 'v1'); } catch (e) { }
    var ownModel = ownP ? LD.modelOf(ownP).split('+')[0] : '', ownSize = { max: 0, dp: 0, sum: 0 };
    // the lesson's own size: its own tier's numbers (a few tries)
    for (var o = 1; o <= 4; o++) try { var om = LD.measure(Rg.generate(own.type, own.params, 'same', 'v' + o)); ownSize.max = Math.max(ownSize.max, om.max); ownSize.dp = Math.max(ownSize.dp, om.dp); ownSize.sum += om.max; } catch (e) { }
    ownSize.avg = ownSize.sum / 4;
    var kind = function (i) { return Object.keys(g.params).every(function (k) { return SKIPK[k] || list[i][k] == null || list[i][k] === g.params[k]; }); };
    // a size: the band of the biggest number and the decimal places, then the numbers' typical size (log10 of the mean biggest)
    var sz = function (m) { return LD.band(m.max) * 10 + m.dp + Math.min(0.9, Math.log(1 + (m.avg != null ? m.avg : m.max)) / Math.LN10 / 10); };
    var fits = [];
    for (var i = 0; i < list.length; i++) {
      if (!kind(i)) continue;
      var good = 0, tried = 0, mx = { max: 0, dp: 0, sum: 0 }, model = '';
      for (var s = 0; s < 12; s++) {
        try {
          var p = Rg.generate(g.type, Object.assign({}, g.params, { tier: i, story: true }), 'same', 'v' + (fnv(g.type + '|' + i + '|' + s) % 1000000));
          tried++; model = model || LD.modelOf(p).split('+')[0];
          if (!LD.within(p, g.params.grade, ownP) || !fit(p).ok) continue;
          good++; var m = LD.measure(p); mx = { max: Math.max(mx.max, m.max), dp: Math.max(mx.dp, m.dp), sum: mx.sum + m.max };
        } catch (e) { }
      }
      if (tried && good >= 2) fits.push({ tier: i, size: sz({ max: mx.max, dp: mx.dp, avg: mx.sum / good }), model: model });
    }
    var same = fits.filter(function (f) { return f.model === ownModel; });
    if (same.length >= 2) fits = same;
    if (!(Rg.TYPES[g.type] || {}).formLadder && !(Rg.TYPES[g.type] || {}).ownOrder) fits.sort(function (a, b) { return (a.size - b.size) || (a.tier - b.tier); });
    var at = -1;
    fits.forEach(function (f, j) { if (f.tier === own.params.tier) at = j; });
    if (at < 0 && fits.length) {
      var os = sz(ownSize), best = 1e9;
      fits.forEach(function (f, j) { var d = Math.abs(f.size - os) - (f.size >= os ? 0.5 : 0); if (d < best) { best = d; at = j; } });
    }
    var levels = fits.map(function (f) { return { type: g.type, params: Object.assign({}, g.params, { tier: f.tier }), kind: 'core', label: '' }; });
    var ok = function (j) { return j >= 0 && j < levels.length; };
    var step = function (j, d, k) { for (var n = 0; n < k && ok(j + d); n++) j += d; return j; };
    var out = { Ld: { levels: levels, at: at }, at: at, step: step, ok: ok, fit: true };
    if (cache) cache[key] = out;
    return out;
  }
  var fnv = function (s) { var h = 0x811c9dc5; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193); } return h >>> 0; };
  // opts: { level: 'core'|'support', count (6 to 12, default 8), id (the lesson id: the seed), seed?, grade? }
  // -> { problems: [p with number, stars, group, levelIndex], groups, level, count, code }
  function plan(Rg, ms, specs, opts) {
    opts = opts || {};
    var level = opts.level === 'support' ? 'support' : 'core';
    var count = Math.max(6, Math.min(12, +opts.count || 8));
    var fit = opts.fit || null, fcache = {};
    var groups = taught(ms, fit ? 8 : 3).filter(function (g) { return Rg.TYPES[g.type]; });
    // (sheet only) a type the lesson's matches do not have, that makes the lesson's skill (xpsheet_skills.json "extra")
    // (a third value "only": the sheet has this type alone, because the lesson's own type takes a whole page a problem)
    if (fit && fit.extra && fit.extra.some(function (x) { return x[2] === 'only'; })) groups = [];
    if (fit && fit.extra) fit.extra.forEach(function (x, i) {
      if (Rg.TYPES[x[0]]) groups.push({ key: stableKey(x[0], x[1]), type: x[0], params: x[1], lad: null, part: 'youdo', n: 1, first: 1000 + i, tiers: [x[1].tier] });
    });
    // (the skill fit may keep a type's params on the lesson's skill: a times-table fact type makes the lesson's table)
    if (fit && fit.adjust) groups = groups.map(function (g) {
      var P = fit.adjust(g.type, g.params);
      return JSON.stringify(P) === JSON.stringify(g.params) ? g : Object.assign({}, g, { params: P, key: g.key + '|' + JSON.stringify(P) });
    });
    // with the skill fit: only the types that have levels on the lesson's skill (the 3 the lesson uses most)
    if (fit) groups = groups.filter(function (g) { return fitLevelsOf(Rg, g, specs, fit, fcache).Ld.levels.length > 0; })
      .map(function (g, i) { g._o = i; return g; }).sort(function (a, b) { return (b.n - a.n) || (a._o - b._o); }).slice(0, 3).sort(function (a, b) { return a._o - b._o; });
    if (!groups.length) return { problems: [], groups: [], level: level, count: 0, code: '' };
    var code = 'v' + (fnv([opts.id || '', level, count, opts.seed || 1].join('|')) % 1000000);
    var lv = groups.map(function (g) { return fit ? fitLevelsOf(Rg, g, specs, fit, fcache) : levelsOf(Rg, g, specs); });
    // stars: a quarter 1 star, a quarter 3 stars, the rest 2 stars (like the Practice page: 2, 4, 2)
    var q = Math.max(1, Math.round(count / 4)), stars = [];
    for (var i = 0; i < count; i++) stars.push(i < q ? 1 : i >= count - q ? 3 : 2);
    // the level of each star: Core = one below, own, one above; Support = two below, one below, own
    var shift = level === 'support' ? { 1: -2, 2: -1, 3: 0 } : { 1: -1, 2: 0, 3: 1 };
    // the types take turns, and inside one star band the problems keep the lesson's order of types
    var slots = [], k = 0;
    [1, 2, 3].forEach(function (s) {
      var band = stars.filter(function (x) { return x === s; }).map(function () { return groups.length > 1 ? (k++) % groups.length : 0; });
      band.sort(function (a, b) { return a - b; }).forEach(function (gi) { slots.push({ s: s, gi: gi }); });
    });
    // the lesson's own problem at its own level: a harder level may not go past the grade's numbers or past it (ladder.js within)
    var own = lv.map(function (L) { try { return Rg.generate(L.Ld.levels[L.at].type, L.Ld.levels[L.at].params, 'same', 'v1'); } catch (e) { return null; } });
    var wrongOk = function (p, o, g) {
      if (!/^check_/.test(p.type) || !p.choices || p.choices.right !== 1 || !Rg.ladder.measure) return o;
      var k = Rg.ladder.measure(o), r = Rg.ladder.rangeOf(g), dp = Math.max(k.dp, r.dp) + 1;
      return { story: '', prompt: '', frame: k.max + ' 0.' + new Array(dp).join('0') + '1', answer: '' };
    };
    var seen = [], problems = [];
    var make = function (L, gi, j, idx, a) {
      var x = L.Ld.levels[j];
      for (var t = 0; t < (fit ? 40 : 12); t++) {
        try {
          var P = Object.assign({}, x.params, { avoid: seen.slice(), story: true });
          var p = Rg.generate(x.type, P, 'same', 'v' + (fnv(code + '|' + idx + '|' + a + '|' + t) % 1000000));
          if (seen.indexOf(Rg.signature(p)) >= 0) continue;
          // the grade's numbers (CCSS), or the lesson's own size when the lesson goes further
          // (a "Is it right?" sentence that is not right shows the mistake's number, which may have one more decimal place:
          // 1.8 + 0.6 = 1.14, wrote 14 tenths; that number is the mistake to spot, so one more place is allowed there)
          if (Rg.ladder && own[gi] && !Rg.ladder.within(p, groups[gi].params.grade, wrongOk(p, own[gi], groups[gi].params.grade))) continue;
          // the lesson's skill (skillfit.js): the operation, the key feature, the size, the units
          if (fit && !fit(p).ok) continue;
          // no pattern to guess: when this type's answers so far are all the same (all <, all A), a different answer first
          var prev = problems.filter(function (q) { return q.group === gi; }).map(function (q) { return String(q.answer); });
          // (with the skill fit fewer problems pass: more tries for a different answer)
          if (t < (fit ? 30 : 10) && prev.length >= 2 && prev.every(function (x) { return x === prev[0]; }) && String(p.answer) === prev[0]) continue;
          // and no answer more than twice for one type (count to 5: not four 1s)
          if (t < (fit ? 30 : 10) && prev.filter(function (x) { return x === String(p.answer); }).length >= 2) continue;
          p.levelIndex = j; return p;
        } catch (e) { }
      }
      return null;
    };
    slots.forEach(function (sl, idx) {
      var L = lv[sl.gi], d = shift[sl.s], j = L.step(L.at, d < 0 ? -1 : 1, Math.abs(d));
      // a level that has no new problem left (a small level: count to 5, a half of a shape): the next one toward the
      // lesson's own level, the lesson's own, then the nearest other level of the same type (below first for few stars)
      var tries = [], add = function (x) { if (tries.indexOf(x) < 0 && L.ok(x) || x === L.at && tries.indexOf(x) < 0) tries.push(x); };
      add(j); if (j !== L.at) add(L.step(j, j < L.at ? 1 : -1, 1)); add(L.at);
      L.Ld.levels.map(function (x, i) { return i; }).filter(L.ok).sort(function (a, b) { return (Math.abs(a - j) - Math.abs(b - j)) || (sl.s < 3 ? a - b : b - a); }).forEach(add);
      var p = null;
      for (var a = 0; a < tries.length && !p; a++) p = make(L, sl.gi, tries[a], idx, a);
      // still none: another taught type at its own level
      for (var g2 = 0; g2 < lv.length && !p; g2++) if (g2 !== sl.gi) { p = make(lv[g2], g2, lv[g2].at, idx, 50 + g2); if (p) sl = { s: sl.s, gi: g2 }; }
      if (!p) return;                                  // this slot is left out (the audit counts it)
      p.stars = sl.s; p.group = sl.gi; p.at = lv[sl.gi].at; p.code = code;
      seen.push(Rg.signature(p)); problems.push(p);
    });
    // a level used out of turn can break easy to hard inside one star band: sort each type's problems by level, keeping the slots
    [1, 2, 3].forEach(function (s) {
      var idxs = problems.map(function (p, i) { return p.stars === s ? i : -1; }).filter(function (i) { return i >= 0; });
      var ps = idxs.map(function (i) { return problems[i]; }).sort(function (a, b) { return (a.levelIndex - b.levelIndex) || (a.group - b.group); });
      idxs.forEach(function (i, k) { problems[i] = ps[k]; });
    });
    // per type, the levels never go down as the stars go up (a fallback level can be above a later star's level)
    groups.forEach(function (g, gi) {
      var mine = problems.map(function (p, i) { return p.group === gi ? i : -1; }).filter(function (i) { return i >= 0; });
      var lvls = mine.map(function (i) { return problems[i].levelIndex; }).sort(function (a, b) { return a - b; });
      var sorted = mine.map(function (i) { return problems[i]; }).sort(function (a, b) { return a.levelIndex - b.levelIndex; });
      var st = mine.map(function (i) { return problems[i].stars; });
      mine.forEach(function (i, k) { problems[i] = sorted[k]; problems[i].stars = st[k]; });
      void lvls;
    });
    problems.forEach(function (p, i) { p.number = i + 1; });
    return { problems: problems, groups: groups, level: level, count: problems.length, code: code };
  }
  if (NODE) { module.exports = { plan: plan, taught: taught, levelsOf: levelsOf, fitLevelsOf: fitLevelsOf, TITLE: TITLE, MIN: 6 }; return; }

  /* ------------------------------------------------------------------ the browser */
  var HERE = (document.currentScript && document.currentScript.src) || '';
  var DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : new URL('../player/', location.href).href;
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var loadScript = function (src) { return new Promise(function (res) { var s = document.createElement('script'); s.src = src; s.onload = function () { res(true); }; s.onerror = function () { res(false); }; document.head.appendChild(s); }); };
  var LES = function () { return window.LESSON || {}; };
  var matchesP = null;
  function matches() {
    return matchesP || (matchesP = fetch(DIR + 'regen_matches.json').then(function (r) { if (!r.ok) throw new Error('no matches'); return r.json(); }).catch(function (e) { matchesP = null; throw e; }));
  }
  // the engine: the one regenbtns.js loads (the lesson player has it); else regenbtns.js is loaded for it
  function engine() {
    var go = function () { return window.AwsajRegen && window.AwsajRegen.engine ? window.AwsajRegen.engine() : Promise.reject(new Error('The problem maker did not load.')); };
    if (window.AwsajRegen && window.AwsajRegen.engine) return go();
    return loadScript(DIR + 'regenbtns.js').then(go);
  }
  // the lesson's skill (lessons/regen/build_xpskills.js): its signature, and whether its sheet has 6 or more problems on it
  var skillsP = null;
  function skills() {
    return skillsP || (skillsP = fetch(DIR + 'xpsheet_skills.json').then(function (r) { if (!r.ok) throw new Error('no skills'); return r.json(); }).catch(function (e) { skillsP = null; throw e; }));
  }
  function skillFit() {
    if (window.SkillFit) return Promise.resolve(window.SkillFit);
    return loadScript(DIR + '../regen/skillfit.js').then(function () { if (!window.SkillFit) throw new Error('The skill check did not load.'); return window.SkillFit; });
  }
  // the fit: a made problem keeps to the lesson's skill (its operation, key feature, size, units)
  function fitOf(SF, rec) {
    var fit = function (p) { return SF.check(rec.sig, p); };
    fit.adjust = function (t, P) { return SF.adjust(rec.sig, t, P); };
    if (rec.extra) fit.extra = rec.extra;
    return fit;
  }
  function available() {
    var L = LES();
    if (!L.id || L.paper) return Promise.resolve(false);
    // no sheet when fewer than 6 problems keep to the lesson's skill (or the skill list did not load)
    return Promise.all([matches(), skills()]).then(function (a) {
      var rec = ((a[1] && a[1].lessons) || {})[L.id];
      return !!(rec && rec.show) && taught(((a[0] && a[0].lessons) || {})[L.id] || [], 3).length > 0;
    }).catch(function () { return false; });
  }

  /* ------------------------------------------------------------------ the pages */
  var GRADE = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  var MM = 96 / 25.4;
  // the page: 297 mm high; the problems' space under the header
  var BODY = 236;
  // a problem's room (row heights in mm; a fuller page shares out its space). Half width, two side by side: "small" (no
  // picture: the numbers are the question), "half" (a picture up to 420 wide, printed at 75 % or more). The full width:
  // "wide" (a short wide picture: a number line, a ruler, a long track), "big" (a chart, a bar of objects, a long line),
  // "tall" and "full" (a problem that needs more room once it is laid out), "wp" (a word problem: Read, Circle, Draw,
  // Write, Solve). A problem that does not fit its box at a good size moves up one (build: up to 5 rounds).
  var ROWH = { small: 70, half: 112, one: 90, wide: 72, big: 90, tall: 120, full: 200, wp: 112 };
  var SQUEEZE = 0.82, HALF = { small: 1, half: 1 }, UP = { small: 'half', half: 'big', one: 'big', wide: 'big', big: 'tall', tall: 'full', wp: 'tall', full: 'full' };
  function baseKind(p) {
    if (p.meta && p.meta.wp) return 'wp';
    var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(String(p.picture || '')), w = m ? +m[1] : 0, h = m ? +m[2] : 0;
    if (p.choices && p.choices.style === 'rows') return 'big';
    // match the clocks, choose (clock_match A/B/C): the digital card on top, 3 clocks in one row: always half a page
    if (p.type === 'clock_match' && p.choices) return 'tall';
    if (w > 420) return w / Math.max(1, h) >= 2.4 ? 'wide' : 'big';
    if (String(p.frame || '').replace(/\[\]/g, '').length > 46 || String(p.prompt || '').length + String(p.story || '').length > 140) return 'big';
    if (p.choices && p.choices.style === 'list' && p.choices.items.join('').length > 60) return 'big';
    // a story over a sum in columns with 5 or more places: on half a page its TTh, Th, H, T, O would print too small to read
    if (p.type === 'addsub_column' && p.story && w >= 200 && /TTh/.test(p.picture)) return 'big';
    if (!p.picture && String(p.frame || '').indexOf('\n') < 0) return 'small';
    return 'half';
  }
  function kindOf(p) { return p._kind || baseKind(p); }
  // inside one star band the problems may change places so two half-width problems share a row; then they are numbered again
  function arrange(problems) {
    var out = [];
    [1, 2, 3].forEach(function (s) {
      var band = problems.filter(function (p) { return p.stars === s; });
      var halves = band.filter(function (p) { return HALF[kindOf(p)]; }), rest = band.filter(function (p) { return !HALF[kindOf(p)]; });
      // the two of a pair alike (small with small) where it can be
      halves.sort(function (x, y) { return (kindOf(x) === 'small') - (kindOf(y) === 'small'); });
      out = out.concat(halves.length % 2 && rest.length ? halves.slice(0, -1).concat(rest, halves.slice(-1)) : halves.concat(rest));
    });
    out.forEach(function (p, i) { p.number = i + 1; });
    return out;
  }
  function paginate(problems) {
    var rows = [];
    for (var i = 0; i < problems.length; i++) {
      var p = problems[i], k = kindOf(p), q = problems[i + 1];
      if (HALF[k] && q && HALF[kindOf(q)]) { rows.push({ k: k === 'half' || kindOf(q) === 'half' ? 'half' : 'small', ps: [p, q] }); i++; }
      else rows.push({ k: k === 'half' ? 'one' : k, ps: [p] });
    }
    // a page takes rows while they fit at 82 % of their height or more (one page fewer, a little less room each); a
    // match-the-clocks row is never squeezed (its clocks stay at least 4.5 cm across)
    var pages = [[]], used = 0;
    rows.forEach(function (r) {
      var h = fixedRow(r) ? rowH(r) : ROWH[r.k] * SQUEEZE;
      if (pages[pages.length - 1].length && used + h + 4 * pages[pages.length - 1].length > BODY + 1) { pages.push([]); used = 0; }
      pages[pages.length - 1].push(r); used += h;
    });
    return pages;
  }
  // a row with a match-the-clocks problem (clock_match: choose, write, draw) keeps its own height on every page, never
  // squeezed and never stretched, so its clocks are the same size wherever it falls (Tim's clock rule: big clocks)
  // (a choose problem: half the page, 116 mm, so two share a page)
  function fixedRow(r) { return r.ps.some(function (p) { return p.type === 'clock_match'; }); }
  function rowH(r) { return fixedRow(r) && r.k === 'tall' ? (BODY - 4) / 2 : ROWH[r.k]; }
  function paperClocks(p) {
    return Object.assign({}, p, { picture: p.meta.paperPicture, choices: Object.assign({}, p.choices, { style: 'picture' }),
      meta: Object.assign({}, p.meta, { keyPicture: p.meta.paperKeyPicture }) });
  }
  function cellHTML(p, key, full) {
    var V = window.AwsajRegenView, wp = p.meta && p.meta.wp;
    var stars = '<span class="xps-st" aria-label="' + p.stars + ' star' + (p.stars > 1 ? 's' : '') + '">' + '★'.repeat(p.stars) + '</span>';
    // match the clocks, choose: on paper the digital card on top and the 3 clocks in one row (meta.paperPicture); the
    // child circles the clock itself (its big letter is under it), so there is no second A B C row; the key loops the
    // right clock in red (meta.paperKeyPicture)
    if (p.type === 'clock_match' && p.choices && p.meta && p.meta.paperPicture) p = paperClocks(p);
    var body = wp ? V.problemHTML(p, { key: key, paper: true, scale: 0.9, number: p.number })
      : V.problemHTML(Object.assign({}, p, { title: '' }), { key: key, paper: true, scale: 1, avail: (full ? 640 : 290) * (p.boxes && p.boxes.length >= 5 ? 1.8 : 1) });
    // (an answer of 5 or more parts would get boxes too small to write in: drawn bigger, its line wraps after layout)
    return '<div class="xps-q' + (wp ? ' xps-wpq' : '') + '" data-xq="' + p.number + '" data-type="' + esc(p.type) + '" data-stars="' + p.stars + '" data-kind="' + kindOf(p) + '" data-answer="' + esc(p.answer) + '">' +
      (wp ? stars : '<div class="xps-h"><span class="xps-n">' + p.number + '</span><div class="xps-t"></div>' + stars + '</div>') + '<div class="xps-b">' + body + '</div></div>';
  }
  function pagesHTML(layout, meta, key) {
    var n = layout.length;
    return layout.map(function (rows, i) {
      var fixed = rows.reduce(function (a, r) { return a + (fixedRow(r) ? rowH(r) : 0); }, 0);
      var used = rows.reduce(function (a, r) { return a + (fixedRow(r) ? 0 : ROWH[r.k]); }, 0), grow = (BODY - 4 * (rows.length - 1) - fixed) / Math.max(used, 1);
      return '<div class="page xps-page' + (key ? ' xps-key' : '') + '" data-page="' + (i + 1) + '">' +
        '<div class="xps-top"><span>Name</span><span class="xps-l"></span><span>Date</span><span class="xps-d"></span></div>' +
        '<div class="bar xps-bar">' + esc(key ? TITLE + ': answer key' : TITLE) + '</div>' +
        '<div class="xps-sub"><b>' + esc(meta.lesson) + '</b>' + (meta.grade ? ' · ' + esc(meta.grade) : '') + (n > 1 ? ' · page ' + (i + 1) + ' of ' + n : '') + '</div>' +
        '<div class="xps-body">' + rows.map(function (r) {
          // a short last page keeps the problems' own size; a fuller page shares out its space
          var h = fixedRow(r) ? rowH(r) : ROWH[r.k] * Math.max(SQUEEZE, Math.min(grow, 1.3));
          return '<div class="xps-row xps-' + r.k + '" style="height:' + h.toFixed(1) + 'mm">' + r.ps.map(function (p) { return cellHTML(p, key, r.ps.length === 1); }).join('') + '</div>';
        }).join('') + '</div>' +
        '<div class="xps-foot"><span>' + (key ? 'Answer key · ' : '') + esc(meta.levelName) + ' · ' + meta.count + ' problems, easy to hard · version ' + esc(meta.code) + '</span></div></div>';
    });
  }
  var CSS = [
    '.xps-page{width:210mm;height:297mm;box-sizing:border-box;background:#fff;padding:9mm 11mm 10mm;position:relative;display:flex;flex-direction:column;overflow:hidden;font-family:Andika,sans-serif;color:#111;line-height:normal;text-align:left}',
    '.xps-page *{box-sizing:border-box}',
    // the engine's colors (regenview.css sets them on its own card and page only): the key's red circles and digits
    '.xps-page{--navy:#1F4E8C;--purple:#6A3FA0;--orange:#C45500;--red:#C62828;--ink:#111}',
    '.xps-top{display:flex;align-items:flex-end;gap:2mm;font:400 16px Andika,sans-serif;padding-right:40mm;height:8mm}',
    '.xps-top .xps-l{flex:1;border-bottom:1.5px solid #111;margin-right:6mm;height:6mm}.xps-top .xps-d{width:42mm;border-bottom:1.5px solid #111;height:6mm}',
    '.xps-bar{background:#1f4e8c;color:#fff;border:2px solid #1f4e8c;font:700 19px Lexend,Andika,sans-serif;padding:1.6mm 3.5mm;margin:3mm 0 1.5mm;line-height:1.25}',
    '.xps-key .xps-bar{background:#444;border-color:#444}',
    '.xps-sub{font-size:16px;color:#222;margin:0 0 3mm}',
    '.xps-body{flex:1;display:flex;flex-direction:column;gap:4mm;min-height:0}',
    '.xps-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4mm;flex:none;min-height:0}',
    '.xps-row.xps-wide,.xps-row.xps-big,.xps-row.xps-tall,.xps-row.xps-full,.xps-row.xps-wp,.xps-row.xps-one{grid-template-columns:minmax(0,1fr)}',
    '.xps-row.xps-small:has(>.xps-q:only-child){grid-template-columns:minmax(0,1fr)}',
    '.xps-q{border:1.6px solid #1f4e8c;padding:3mm 4mm 3mm;position:relative;display:flex;flex-direction:column;min-height:0;overflow:hidden;background:#fff}',
    '.xps-h{display:flex;align-items:flex-start;gap:3mm;flex:none;padding-right:12mm;margin-bottom:1.5mm}',
    '.xps-n{flex:none;display:inline-flex;align-items:center;justify-content:center;width:11mm;height:11mm;border-radius:50%;background:#1f4e8c;color:#fff;font:700 22px Lexend,Andika,sans-serif}',
    '.xps-t{flex:1;min-width:0;padding-top:.6mm}',
    '.xps-t .rg-story{margin:0 0 .5mm}',
    '.xps-b .rg-prompt.xps-after{text-align:center;margin:1mm 0 2mm}',
    '.xps-st{position:absolute;right:3mm;top:2.5mm;color:#1f4e8c;font-size:15px;letter-spacing:1px;font-family:"DejaVu Sans",sans-serif}',
    '.xps-b{flex:1;display:flex;flex-direction:column;min-height:0;overflow:hidden}',
    '.xps-q .rg-prompt{font-size:21px;line-height:1.25;font-weight:700}.xps-q .rg-story{font-size:18px;line-height:1.3;color:#222}',
    '.xps-b .rg-pic{flex:1 1 0;min-height:24mm}',
    '.xps-b .rg-pic.rg-focus{flex:1 1 auto;min-height:0}',
    '.xps-b .rg-frame{font-size:calc(26px * var(--fs, 1));margin:2mm 0}',
    '.xps-b .rg-frame.rg-words{font-size:20px}.xps-row:not(.xps-half):not(.xps-small) .xps-b .rg-frame.rg-words{font-size:24px}',
    '.xps-b .rg-ans{font-size:24px;padding-top:2mm}',
    // a full-width problem with a picture: its lettered choices sit side by side, so the picture keeps the height
    '.xps-row:not(.xps-small):not(.xps-half) .xps-q:has(.rg-pic) .rg-choices{flex-direction:row;flex-wrap:wrap;gap:.4em 1.2em;justify-content:center}',
    '.xps-b .rg-keynote{font-size:12px;line-height:1.2}',
    '.xps-key .rg-jb .rg-dc,.xps-key .rg-ci.key,.xps-key .rg-wp-key,.xps-key .rg-choices .rg-ch.right>span:last-child{font-weight:700}',
    // a word problem: its own number (bigger), its rows
    '.xps-wpq{padding:3mm 4mm}',
    '.xps-q .rg-n.rg-wp-n{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;color:#fff;width:11mm!important;height:11mm!important;font:700 22px Lexend,Andika,sans-serif!important;background:#1f4e8c!important;border:0}',
    '.xps-q .rg-wp{gap:2.5mm}.xps-q .rg-wp-story{font-size:19px;line-height:1.3}.xps-q .rg-wp-do{font-size:16px}.xps-q .rg-wp-tag{font-size:14px;width:60px}',
    '.xps-q .rg-wp-grid{gap:3mm 6mm}.xps-q .rg-wp-bar{min-height:30mm}',
    '.xps-foot{position:absolute;left:11mm;right:11mm;bottom:3.5mm;font-size:11px;color:#777;display:flex;justify-content:space-between}',
    '.xps-page::after{content:"\u00a9 2027 Cultivating the Digital";position:absolute;left:0;right:0;bottom:1.2mm;text-align:center;font:6pt Arial,"Liberation Sans",sans-serif;color:#666;pointer-events:none}'
  ].join('\n');
  var cssP = null;
  function css() {
    return cssP || (cssP = fetch(DIR + 'regenview.css').then(function (r) { return r.text(); }).catch(function () { return ''; })
      .then(function (t) { return t.replace(/@font-face\s*\{[^}]*\}/g, '') + '\n' + CSS; }));
  }
  var FONTS = '@font-face{font-family:Lexend;src:url(' + DIR + 'fonts/lexend-400.woff) format("woff");font-weight:400}@font-face{font-family:Lexend;src:url(' + DIR + 'fonts/lexend-700.woff) format("woff");font-weight:700}' +
    '@font-face{font-family:Andika;src:url(' + DIR + 'fonts/andika-400.woff) format("woff");font-weight:400}@font-face{font-family:Andika;src:url(' + DIR + 'fonts/andika-700.woff) format("woff");font-weight:700}';

  // fitting, in a hidden frame with only the sheet's CSS: pictures fill their box (up to 2.2 times their drawn size),
  // equation lines stay on one line, and a problem too tall for its box shrinks as a whole (never below 60 %)
  function kidsOf(box) {
    var out = [];
    [].slice.call(box.children).forEach(function (k) { if (getComputedStyle(k).display === 'contents') out = out.concat(kidsOf(k)); else out.push(k); });
    return out;
  }
  // a part of the problem reaches past the box's bottom, or a part that is not a picture (a frame, a list of choices in the
  // flexed space) holds more than its own height (a picture's drawing may reach past its frame: that is not counted)
  function tooTall(b, slack) {
    var br = b.getBoundingClientRect(), s = slack || 0;
    return kidsOf(b).some(function (k) {
      var r = k.getBoundingClientRect();
      if (r.bottom > br.bottom + 1.5 + s) return true;
      // a flexed space with no picture of its own (the numbers as the question, a side-by-side picture and lines)
      if (!k.matches('.rg-focus, .rg-side') || (k.matches('.rg-focus') && k.querySelector(':scope > svg'))) return false;
      return k.scrollHeight > k.clientHeight + 2 + s;
    });
  }
  function fitCell(c) {
    var b = c.querySelector('.xps-b'), t = c.querySelector('.xps-t'); if (!b) return 1;
    var kids = kidsOf(b).concat(t ? [t] : []); kids.forEach(function (k) { k._z0 = +k.style.zoom || 1; });
    // too tall: a part of the problem reaches past the box's bottom, or holds more than its own height (a frame in a flexed space)
    var over = function () { return tooTall(b); };
    var z = 1;
    for (var i = 0; over() && z > 0.6 && i < 20; i++) { z *= 0.95; kids.forEach(function (k) { k.style.zoom = (k._z0 * z).toFixed(3); }); }
    // too wide: a part wider than the box (circled numbers, a long line of boxes) shrinks to the box's width
    var bw = b.clientWidth;
    kidsOf(b).forEach(function (k) { var w = k.scrollWidth; if (w > bw + 1) { var kz = (+k.style.zoom || 1) * bw / w; k.style.zoom = kz.toFixed(3); z = Math.min(z, kz); } });
    c.dataset.zoom = z.toFixed(2);
    return z;
  }
  // what the audit and the test read: per problem its box, overflow and smallest text; per page its overflow
  function measure(doc) {
    var out = { pages: [], cells: [] };
    [].forEach.call(doc.querySelectorAll('.xps-page'), function (pg, pi) {
      var pr = pg.getBoundingClientRect(), body = pg.querySelector('.xps-body').getBoundingClientRect();
      var rows = [].slice.call(pg.querySelectorAll('.xps-row')), last = rows.length ? rows[rows.length - 1].getBoundingClientRect().bottom : body.top;
      out.pages.push({ page: pi + 1, key: pg.classList.contains('xps-key'), over: last > body.bottom + 1 || last > pr.bottom - 8 * MM });
      [].forEach.call(pg.querySelectorAll('.xps-q'), function (c) {
        var r = c.getBoundingClientRect(), b = c.querySelector('.xps-b'), bad = [];
        if (tooTall(b, 1)) bad.push('taller than its box');
        // anything drawn outside the box (a picture, a digit box, a word)
        [].forEach.call(c.querySelectorAll('.xps-b *'), function (e) {
          if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') return;
          var q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
          if (q.left < r.left - 1 || q.right > r.right + 1 || q.bottom > r.bottom + 1) bad.push('outside: ' + (e.className && e.className.baseVal !== undefined ? 'svg' : e.className || e.tagName));
        });
        // labels of a drawing that run into each other (865,300 865,350 865,400 on a narrow number line)
        [].forEach.call(c.querySelectorAll('.xps-b svg'), function (sv) {
          var ts = [].slice.call(sv.querySelectorAll('text')).map(function (x) { return x.getBoundingClientRect(); }).filter(function (q) { return q.width > 0; });
          for (var i = 0; i < ts.length; i++) for (var j = i + 1; j < ts.length; j++) {
            var A = ts[i], B = ts[j], ow = Math.min(A.right, B.right) - Math.max(A.left, B.left), oh = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
            var hm = Math.min(A.height, B.height);
            // on one line (the same top), closer than about a third of a digit; or any two that really cover each other
            if ((Math.abs(A.top - B.top) < 0.2 * hm && ow > -0.12 * hm) || (ow > 0.25 * hm && oh > 0.5 * hm)) { bad.push('labels overlap'); return; }
          }
        });
        // the smallest text, with every zoom on the way
        var min = 99, minSvg = 99, tw = doc.createTreeWalker(c, NodeFilter.SHOW_TEXT), t;
        while ((t = tw.nextNode())) {
          if (!t.nodeValue.trim() || !t.parentElement || t.parentElement.closest('.rg-keynote, .xps-st, .xps-n')) continue;
          var el = t.parentElement, z = 1;
          for (var a = el; a && a !== c; a = a.parentElement) z *= +(a.style && a.style.zoom) || 1;
          var fs = parseFloat(getComputedStyle(el).fontSize) * z;
          if (el.closest('svg')) { var sv = el.closest('svg'), vb = sv.viewBox && sv.viewBox.baseVal, sr = sv.getBoundingClientRect(); if (vb && vb.width) fs = parseFloat(el.getAttribute('font-size') || getComputedStyle(el).fontSize) * Math.min(sr.width / vb.width, vb.height ? sr.height / vb.height : 9); }
          if (fs < min) min = fs;
          if (el.closest('svg') && fs < minSvg) minSvg = fs;
        }
        var pic = c.querySelector('.rg-pic > svg, .rg-wp-bar > svg'), pq = pic ? pic.getBoundingClientRect() : null, pvb = pic && pic.viewBox && pic.viewBox.baseVal;
        // the drawing's own size inside its frame (the frame may be wider than the drawing)
        var psc = pq && pvb && pvb.width ? Math.min(pq.width / pvb.width, pq.height / pvb.height) : 0;
        out.cells.push({ page: pi + 1, key: pg.classList.contains('xps-key'), n: +c.dataset.xq, type: c.dataset.type, stars: +c.dataset.stars, zoom: +c.dataset.zoom || 1,
          w: Math.round(r.width / MM), h: Math.round(r.height / MM), minText: Math.round(min * 10) / 10, minSvg: Math.round(minSvg * 10) / 10, pic: pq ? [Math.round(pvb && pvb.width ? pvb.width * psc / MM : pq.width / MM), Math.round(pvb && pvb.width ? pvb.height * psc / MM : pq.height / MM), Math.round(psc * 100) / 100] : null,
          bad: bad.filter(function (x, i, a) { return a.indexOf(x) === i; }).slice(0, 4) });
      });
    });
    return out;
  }
  var frame = null;
  function fitFrame(cssText) {
    if (frame && frame.isConnected) return Promise.resolve(frame);
    frame = document.createElement('iframe');
    frame.setAttribute('aria-hidden', 'true'); frame.tabIndex = -1;
    frame.style.cssText = 'position:fixed;left:-3000px;top:0;width:230mm;height:320mm;border:0;visibility:hidden;pointer-events:none';
    document.body.appendChild(frame);
    var d = frame.contentDocument;
    d.open(); d.write('<!doctype html><html><head><meta charset="utf-8"><style>' + FONTS + '</style><style>html,body{margin:0;background:#fff}</style><style id="xpcss"></style></head><body><div class="xpw" id="xpw"></div></body></html>'); d.close();
    d.getElementById('xpcss').textContent = cssText;
    var f = d.fonts;
    return Promise.all(['400 16px Andika', '700 16px Andika', '700 16px Lexend', '400 16px Lexend'].map(function (s) { return f && f.load ? f.load(s).catch(function () { }) : null; }))
      .then(function () { return frame; });
  }
  // one sheet at a time in the frame (two builds at once would share it)
  var queue = Promise.resolve();
  function layOut(html, cssText) {
    var job = queue.then(function () { return layOut1(html, cssText); });
    queue = job.catch(function () { });
    return job;
  }
  function layOut1(html, cssText) {
    return fitFrame(cssText).then(function (fr) {
      var d = fr.contentDocument, w = d.getElementById('xpw');
      w.innerHTML = html.join('');
      // the problem's words (its story and question) go up next to its number, so the picture gets the room
      [].forEach.call(w.querySelectorAll('.xps-q:not(.xps-wpq)'), function (c) {
        var t = c.querySelector('.xps-t'), b = c.querySelector('.xps-b');
        var words = [].slice.call(b.querySelectorAll('.rg-story, .rg-prompt')).filter(function (e) { return !e.closest('.rg-pic, .rg-ans, .rg-side'); }).slice(0, 2);
        var st = words[0] && words[0].matches('.rg-story') ? words[0] : null, q = words.filter(function (e) { return e.matches('.rg-prompt'); })[0];
        // "Sara says:" ... "Is Sara right?": the question comes after what Sara says (the line under it), not before it
        if (st && /:\s*$/.test(st.textContent) && q) {
          t.appendChild(st);
          var claim = [].slice.call(b.querySelectorAll('.rg-pic.rg-focus, .rg-frame')).filter(function (e) { return !e.closest('.rg-ans'); })[0];
          if (claim) { var top = claim; while (top.parentElement && top.parentElement !== b && !top.parentElement.matches('.rgs-in')) top = top.parentElement; top.parentNode.insertBefore(q, top.nextSibling); q.classList.add('xps-after'); }
          else t.appendChild(q);
        } else words.forEach(function (e) { t.appendChild(e); });
        // an empty picture frame (the sum is in the question's words) would only push the answer down
        [].forEach.call(b.querySelectorAll('.rg-pic.rg-focus'), function (f) { if (!f.children.length && !f.textContent.trim()) f.parentNode.removeChild(f); });
      });
      try { window.AwsajRegenView.fit(w); } catch (e) { }
      // a line of 5 or more answer parts (3,887,883 = [] + [] + ... ): it wraps onto two or three lines, boxes big enough to write in
      [].forEach.call(w.querySelectorAll('.xps-b .rg-frame'), function (f) {
        if (f.querySelectorAll(':scope > .rg-jb').length < 5) return;
        [].slice.call(f.childNodes).forEach(function (n) { if (n.nodeType === 3 && n.nodeValue.trim()) { var sp = d.createElement('span'); sp.textContent = n.nodeValue; f.replaceChild(sp, n); } });
        f.style.zoom = ''; f.style.flexWrap = 'wrap'; f.style.justifyContent = 'center'; f.style.rowGap = '4mm'; f.style.columnGap = '2mm'; f.style.whiteSpace = 'normal';
      });
      [].forEach.call(w.querySelectorAll('.xps-q'), fitCell);
      var rep = measure(d);
      var out = [].slice.call(w.querySelectorAll('.xps-page')).map(function (p) { return p.outerHTML; });
      w.innerHTML = '';
      return { pages: out, report: rep };
    });
  }

  var cache = {};
  function build(opts) {
    opts = opts || {};
    var L = LES(), level = opts.level === 'support' ? 'support' : 'core', count = +opts.count || 8;
    var ck = [L.id, level, count, opts.seed || 1].join('|');
    if (cache[ck]) return cache[ck];
    var P = cache[ck] = Promise.all([engine(), matches(), css(), skills(), skillFit()]).then(function (a) {
      var Rg = a[0], d = a[1], cssText = a[2], rec = ((a[3] && a[3].lessons) || {})[L.id];
      var ms = ((d && d.lessons) || {})[L.id] || [];
      if (!rec || !rec.show) throw new Error('The problem maker cannot make enough problems on this lesson\'s skill.');
      var pl = plan(Rg, ms, d.specs || [], { level: level, count: count, id: L.id, seed: opts.seed, fit: fitOf(a[4], rec) });
      if (pl.problems.length < 6) throw new Error('The problem maker cannot make enough problems on this lesson\'s skill.');
      var meta = { lesson: L.title || '', grade: GRADE[L.grade] || '', levelName: level === 'support' ? 'Support' : 'Core', count: pl.problems.length, code: pl.code };
      // lay out, look, give more room to a problem that did not fit at a good size, and again (at most 5 rounds)
      var round = function (k) {
        pl.problems = arrange(pl.problems);
        var layout = paginate(pl.problems);
        return layOut(pagesHTML(layout, meta, false), cssText).then(function (S) {
          return layOut(pagesHTML(layout, meta, true), cssText).then(function (K) {
            var up = {};
            var tiny = function (c) { return c.pic && ((c.pic[2] < 0.6 && Math.max(c.pic[0], c.pic[1]) < 30) || (c.pic[2] < 0.5 && Math.max(c.pic[0], c.pic[1]) < 80)); };
            S.report.cells.forEach(function (c) { if (c.bad.length || c.zoom < 0.85 || c.minText < 12 || c.minSvg < 14 || tiny(c)) up[c.n] = 1; });
            K.report.cells.forEach(function (c) { if (c.bad.length || c.zoom < 0.7 || tiny(c)) up[c.n] = 1; });
            // (the last round's layout is the one kept: no kind changes after it, so the problems match their pages)
            if (k >= 4) return { S: S, K: K };
            var moved = 0;
            pl.problems.forEach(function (p) { if (up[p.number]) { var u = UP[kindOf(p)]; if (u !== kindOf(p)) { p._kind = u; moved++; } } });
            return moved ? round(k + 1) : { S: S, K: K };
          });
        });
      };
      return round(0).then(function (R) {
        var S = R.S, K = R.K;
        return { title: TITLE, lesson: L.title || '', level: level, pages: S.pages, keyPages: K.pages, css: cssText,
            problems: pl.problems.map(function (p) { return { number: p.number, stars: p.stars, type: p.type, answer: p.answer, prompt: p.prompt, story: p.story, frame: p.frame, tier: p.tier, levelIndex: p.levelIndex, at: p.at, grade: p.grade, kind: kindOf(p), vb: (/viewBox="0 0 ([\d.]+ [\d.]+)"/.exec(p.picture || '') || [])[1] || '' }; }),
            types: pl.groups.map(function (g) { return { type: g.type, part: g.part, label: (Rg.TYPES[g.type] || {}).label || g.type }; }),
            report: { sheet: S.report, key: K.report }, code: pl.code };
      });
    });
    P.catch(function () { delete cache[ck]; });
    return P;
  }

  window.AwsajXpSheet = { available: available, build: build, title: TITLE, _plan: plan, _taught: taught, _skills: skills };
})(typeof window !== 'undefined' ? window : this);
