/* Regenerate engine: WORD-PROBLEM STORY BANKS (family "story").
 *
 * Four types, each built on a core type with the same steps, answer boxes and picture:
 *   story_moreless  (base moreless)  1 more / 1 less, 10 or 100 more or less, as a story
 *   story_compare   (base compare)   compare two amounts in a story with < or >
 *   story_tensones  (base tensones)  bags of 10, boxes of 100, tens and ones: write the number
 *   story_round     (base round)     round an amount in a story
 *
 * The stories are hand-written banks: lessons/regen/banks/<type>.json, items
 *   { id, grade, band, text, params?, values, answer }
 * An item is drawn with Regen.TYPES[base].build(values, params): the text replaces the story and the
 * question (the last sentence of the text is the question; the sentences before it are the story).
 * Tiers are the bank's difficulty bands within the grade (band 0 easiest), so Same, Easier and Harder
 * pick a story from the band. Every grade listed has bands 0, 1 and 2.
 * node reads the JSON files; the browser reads window.RegenBanks (banks/banks.js, built by
 * banks/build_banks.js). Load banks/banks.js before this file. story_solve.js checks every item.
 */
(function (root) {
  'use strict';
  var NODE = typeof module !== 'undefined' && module.exports;
  var Regen = NODE ? require('../regen.js') : root.Regen;
  var K = Regen.kit;

  function loadBank(name) {
    if (NODE) return require('../banks/' + name + '.json');
    return root.RegenBanks && root.RegenBanks[name];
  }
  // the last sentence is the question; the sentences before it are the story
  function splitText(text) {
    var s = String(text).match(/[^.?!]+[.?!]+/g).map(function (x) { return x.trim(); });
    return { story: s.slice(0, -1).join(' '), prompt: s[s.length - 1] };
  }

  var DEMO = {
    story_moreless: [
      { label: 'K, 1 more (story)', params: { grade: 'K' }, values: { id: 'k-omar-balls' },
        src: 'KG · 1 more and 1 less · I Do: "Omar has 13 balls. He gets 1 more ball. How many balls now?" (exact numbers; place added)' },
      { label: 'K, 1 less (story)', params: { grade: 'K' }, values: { id: 'k-hamad-dates' },
        src: 'KG · 1 more and 1 less · I Do: "Hamad has 11 apples. He eats 1 apple. How many apples are left?" (exact numbers; dates for apples)' },
      { label: 'G2, 10 less (story)', params: { grade: 'G2' }, values: { id: 'g2-aisha-souq' },
        src: 'Grade 2 · Find 1, 10 or 100 more or less (modeled story)' }],
    story_compare: [
      { label: 'G1, compare (story)', params: { grade: 'G1' }, values: { id: 'g1-noor-yousef-stickers' },
        src: 'Grade 1 · Compare objects · We Do: Noor has 34 stickers, Yousef has 28 (exact numbers; asks for the sign, not the name)' },
      { label: 'G2, compare (story)', params: { grade: 'G2' }, values: { id: 'g2-noor-sara-shells' },
        src: 'Grade 2 · Compare numbers to 1,000: 538 and 583 (exact numbers, as a story)' }],
    story_tensones: [
      { label: 'G1, bags of 10 (story)', params: { grade: 'G1' }, values: { id: 'g1-omar-dates' },
        src: 'Grade 1 · Count objects to 100 by making 10s · You Do: "Each bag has 10 dates. There are 6 bags. There are 4 more dates." (exact)' },
      { label: 'G2, hundreds, tens, ones (story)', params: { grade: 'G2' }, values: { id: 'g2-sara-number' },
        src: 'Grade 2 · Hundreds, tens and ones · We Do: "Huda has 3 tens, 8 ones and 4 hundreds. What is Huda\'s number?" (exact numbers)' }],
    story_round: [
      { label: 'G4, nearest 1,000 (story)', params: { grade: 'G4' }, values: { id: 'g4-omar-game' },
        src: 'Grade 4 · Round to the nearest 10, 100 or 1,000 · You Do: "36,482 people come to a match. Round the number of people to the nearest 1,000." (exact)' },
      { label: 'G3, nearest 10 (story)', params: { grade: 'G3' }, values: { id: 'g3-hamad-falcons' },
        src: 'Grade 3 · Round to the nearest 10 (modeled story)' }]
  };

  function storyType(name, label) {
    var bank = loadBank(name);
    if (!bank) { if (typeof console !== 'undefined') console.warn('Regen story: load banks/banks.js before types/story.js (' + name + ' skipped)'); return; }
    var base = bank.base, items = bank.items, grades = [], byId = {};
    items.forEach(function (it) { byId[it.id] = it; if (grades.indexOf(it.grade) < 0) grades.push(it.grade); });
    grades.sort(function (a, b) { return K.gi(a) - K.gi(b); });
    function inGrade(g) { return items.filter(function (it) { return it.grade === g; }); }
    // the signature a story's problem will have (Regen.signature: type | prompt | frame | answer)
    function sigOf(it, P) {
      var core = Regen.TYPES[base].build(it.values, Object.assign({}, P, it.params || {}, { story: false }));
      return name + '|' + splitText(it.text).prompt + '|' + (core.frame || '') + '|' + core.ans.join(core.join || ', ');
    }
    Regen.register(name, {
      label: label, grades: grades, base: base, bank: bank, defaults: {},
      defaultTier: function () { return 1; },
      tiers: function (P) {
        var bands = [];
        inGrade(P.grade).forEach(function (it) { if (bands.indexOf(it.band) < 0) bands.push(it.band); });
        return bands.sort().map(function (b) { return { band: b, simple: 1 }; });
      },
      pick: function (r, t, P) {
        var all = inGrade(P.grade), list = all.filter(function (it) { return it.band === t.band; });
        if (!list.length) throw new Error(name + ': no story for ' + P.grade + ' band ' + t.band);
        // a practice page (P.avoid) uses each story once; when the band runs out, the nearest band lends a story
        if (P.avoid && P.avoid.length) {
          var fresh = all.filter(function (it) { return P.avoid.indexOf(sigOf(it, P)) < 0; });
          var gap = function (it) { return Math.abs(it.band - t.band); };
          if (fresh.length) {
            var g0 = Math.min.apply(null, fresh.map(gap));
            list = fresh.filter(function (it) { return gap(it) === g0; });
          }
        }
        return { id: K.pick(r, list).id };
      },
      build: function (v, P) {
        var it = byId[v.id];
        if (!it) throw new Error(name + ': no story ' + v.id);
        var core = Regen.TYPES[base].build(it.values, Object.assign({}, P, it.params || {}, { story: false }));
        var t = splitText(it.text);
        core.story = t.story; core.prompt = t.prompt;
        core.meta = Object.assign({}, core.meta, { id: it.id, band: it.band });
        return core;
      },
      demo: DEMO[name]
    });
  }

  storyType('story_moreless', 'Story: 1, 10, 100 more or less');
  storyType('story_compare', 'Story: compare with < >');
  storyType('story_tensones', 'Story: tens and ones');
  storyType('story_round', 'Story: round');

  if (NODE) module.exports = { splitText: splitText, DEMO: DEMO };
})(typeof window !== 'undefined' ? window : this);
