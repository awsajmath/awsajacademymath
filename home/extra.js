/* Two pages that were four (second audit #34; Tim, 26 Dec: "Two pages, all files kept"):
   Extra files  = the old Fluency Up!, Power Up! and Common Core coverage pages: every file, by US grade.
   How we teach = the same page in today's words (pacing, pathways, groups, assessments: as in home/help-words.js).
   Loaded before the app in index.html, so an old address (awsaj_route { p: "fluency" | "boost" | "flashback" | "ccss" }) opens
   Extra files. The app's GlobalPage draws AwsajExtra.Page and AwsajExtra.HowWeTeach. The file lists (FLUENCY, FLUBOOST, BOOST, CPD)
   are in the app's data. Test: lessons/_kit/handoff/team/tests/extra_files_test.js. */
(function () {
  'use strict';
  if (window.AwsajExtra) return;
  var h = function () { return React.createElement.apply(React, arguments); };
  var OLD = { fluency: 'bee', boost: 'unit', flashback: 'unit', ccss: 'cc' };
  // an old page address becomes { p: "extra", at: the part of the page that has its files }
  function route(r) { return r && r.p && OLD[r.p] ? { p: 'extra', at: OLD[r.p] } : r; }
  try { var r0 = JSON.parse(localStorage.getItem('awsaj_route') || 'null'), r1 = route(r0); if (r1 !== r0) localStorage.setItem('awsaj_route', JSON.stringify(r1)); } catch (e) { }

  var GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  var gname = function (g) { return g === 'PK' ? 'PK4' : g === 'K' ? 'Kindergarten' : 'Grade ' + g.slice(1); };
  // White Rose names its files by UK year: Year 1 is our Kindergarten
  var YEAR = { 'Year 1': 'K', 'Year 2': 'G1', 'Year 3': 'G2', 'Year 4': 'G3', 'Year 5': 'G4', 'Year 6': 'G5' };
  var BEE = { K: 'Year 1', G1: 'Year 2', G2: 'Year 3', G3: 'Year 4' };
  var file = function (id) { return 'https://drive.google.com/file/d/' + id + '/view'; }, dir = function (id) { return 'https://drive.google.com/drive/folders/' + id; }, sheet = function (id) { return 'https://docs.google.com/spreadsheets/d/' + id + '/edit'; };
  var A = function (href, label, cls, tip) { return h('a', { key: href + label, className: 'xf-b' + (cls ? ' ' + cls : ''), href: href, target: '_blank', rel: 'noopener noreferrer', title: tip || undefined }, label); };
  var Num = function (n) { return h('span', { className: 'xf-n', 'aria-hidden': 'true' }, n); };
  function Sec(id, n, title, note, body) {
    return h('section', { className: 'xf-sec', id: 'xf-' + id, 'data-xf': id }, h('h3', null, Num(n), title), note ? h('p', { className: 'xf-note' }, note) : null, body);
  }

  // ---------- Fluency Bee: a grade's stages, blocks and steps
  function steps(files) {
    var slides = [], by = {}, order = [];
    files.forEach(function (f) {
      if (/teaching slides/i.test(f.n)) { slides.push(f); return; }
      var m = f.n.match(/^(\d+)\s+(?:Step\s+\d+\s+)?(.*?)(?:\s*-\s*(Worksheet|Answers))?\.(pdf|pptx|docx)$/i), t = m ? m[2] : f.n, k = (m ? m[1] : '') + t;
      if (!by[k]) { by[k] = { t: t, files: [] }; order.push(k); }
      by[k].files.push(f);
    });
    order.sort(function (a, b) { return a.localeCompare(b, undefined, { numeric: true }); });
    return { slides: slides, steps: order.map(function (k) { return by[k]; }) };
  }
  var kind = function (f) { return /answers/i.test(f.n) ? 'Answers' : /worksheet/i.test(f.n) ? 'Sheet' : (f.n.match(/\.(\w+)$/) || [0, 'File'])[1].toUpperCase(); };
  function Bee(props) {
    var F = window.FLUENCY || { years: [] }, y = F.years.filter(function (x) { return x.y === BEE[props.g]; })[0];
    var tr = ((F.trackers || {}).files || []), G = props.g === 'K' ? 'KG' : props.g, mine = tr.filter(function (f) { return f.n.indexOf('\u2014 ' + G + ' ') >= 0; }), all = tr.filter(function (f) { return f.n.indexOf('\u2014') < 0; });
    var top = [];
    if (y) y.blocks.forEach(function (b) { if (/supporting materials/i.test(b.n)) b.files.forEach(function (f) { top.push(A(file(f.id), /prelim|guidance|overview/i.test(f.n) ? 'How to run it' : f.n.replace(/\.\w+$/, ''), 'pri')); }); });
    mine.forEach(function (f) { top.push(A(file(f.id), 'Calendar and tracker')); });
    all.forEach(function (f) { top.push(A(file(f.id), 'Tracker, all grades')); });
    if (y) top.push(A(dir(y.id), 'Folder in Drive'));
    var stages = {}; if (y) y.blocks.forEach(function (b) { var m = b.n.match(/Stage (\d+) Block (\d+)/); if (m) (stages[m[1]] = stages[m[1]] || []).push({ b: b, k: m[2] }); });
    return h('div', null, h('div', { className: 'xf-row' }, top),
      y ? null : h('p', { className: 'xf-say' }, props.g === 'PK' ? 'Fluency Bee starts in Kindergarten. ' : 'Fluency Bee stops at Grade 3. ', h('button', { type: 'button', className: 'xf-lk', onClick: function () { props.pick(props.g === 'PK' ? 'K' : 'G3'); } }, props.g === 'PK' ? 'See the Kindergarten files' : 'See the Grade 3 files')),
      Object.keys(stages).map(function (s) { return h('details', { key: props.g + s, className: 'xf-st', 'data-xf-stage': s }, h('summary', null, h('b', null, 'Stage ' + s), h('span', null, stages[s].length + ' blocks')),
        stages[s].map(function (x) { var P = steps(x.b.files);
          return h('details', { key: x.b.id, className: 'xf-bl' }, h('summary', null, h('b', null, 'Block ' + x.k), h('span', null, P.steps.length ? 'Starts with: ' + P.steps[0].t : '')),
            h('div', { className: 'xf-row' }, P.slides.map(function (f) { return A(file(f.id), 'Slides', 'pri'); }), A(dir(x.b.id), 'Folder in Drive')),
            h('ol', null, P.steps.map(function (st, i) { return h('li', { key: i }, h('span', null, st.t), h('span', { className: 'xf-row' }, st.files.slice().sort(function (a, b) { return (kind(a) === 'Answers') - (kind(b) === 'Answers'); }).map(function (f) { return A(file(f.id), kind(f)); }))); }))); })); }));
  }
  function FactTools() {
    var keys = typeof FLUENCY_TOOL_KEYS === 'undefined' ? [] : FLUENCY_TOOL_KEYS, T = typeof TOOL_DEFS === 'undefined' ? {} : TOOL_DEFS;
    return h('details', { className: 'xf-st' }, h('summary', null, h('b', null, 'Board tools and IXL for facts'), h('span', null, 'All grades')),
      h('div', { className: 'xf-row' }, keys.map(function (k) { return T[k] ? A(T[k].u, T[k].l) : null; }), A('https://whiteroseeducation.com/account/resources', 'White Rose sign-in')),
      h('div', { className: 'xf-row' }, [1, 2, 3, 4].map(function (n) { return A('https://www.ixl.com/math/grade-' + n + '/fluency-zone', 'IXL facts, Grade ' + n); })));
  }

  // ---------- the unit files: one row for each White Rose unit
  function Units(props) {
    var g = props.g, B = (window.BOOST || {})[g] || [], FB = (window.FLUBOOST || {})[g] || [];
    if (!B.length) return h('p', { className: 'xf-say' }, 'White Rose has no unit files for ' + gname(g) + '.');
    var cell = function (fs, lab) { return h('td', null, fs && fs.length ? h('span', { className: 'xf-row' }, fs.map(function (f, i) { return A(file(f.id), typeof lab === 'string' ? lab : lab(f), '', f.n); })) : h('span', { className: 'xf-no' }, 'None')); };
    var list = B.slice(); FB.forEach(function (f) { if (!B.some(function (r) { return r.b === f.b; })) list.push({ b: f.b, n: 'Unit ' + f.b, fb4: [], reason: [], stretch: [] }); });
    return h('div', null,
      h('div', { className: 'xf-scroll' }, h('table', { className: 'xf-t' },
        h('thead', null, h('tr', null, h('th', { scope: 'col' }, 'White Rose unit'), [['Flashback 4', '4 review questions a day'], ['Reasoning', 'Explain and solve'], ['Stretch', 'Harder, same topic'], ['Fluency Boost', 'Facts for the unit']].map(function (c) { return h('th', { key: c[0], scope: 'col' }, c[0], h('small', null, c[1])); }))),
        h('tbody', null, list.map(function (r) { return h('tr', { key: r.b }, h('th', { scope: 'row' }, r.b + '. ' + r.n), cell(r.fb4, 'Slides'), cell(r.reason, 'Questions'), cell(r.stretch, function (f) { return /display/i.test(f.l) ? 'Board' : /stretch/i.test(f.l) ? 'Paper' : f.l; }), cell(FB.filter(function (f) { return f.b === r.b; }), 'Slides')); })))),
      typeof IxlInline === 'function' ? h('details', { className: 'xf-st', key: g }, h('summary', null, h('b', null, 'IXL and board tools for these units'), h('span', null, gname(g))),
        h('div', { className: 'xf-ixl' }, list.map(function (r) { return h('div', { key: r.b }, h('b', null, r.n), typeof BlockToolsInline === 'function' ? h(BlockToolsInline, { gid: g, name: r.n }) : null, h(IxlInline, { gid: g, name: r.n })); }))) : null);
  }

  var LISTS = 'preview/docs/', LIST = function (g) { return LISTS + (g === 'K' ? 'Kindergarten' : 'Grade-' + g.slice(1)) + '-CCSS-Build-Lessons-2026-27.pdf'; };
  function Core(props) {
    return h('div', null,
      h('h4', null, 'See every standard and its lessons'), h('div', { className: 'xf-row' }, GR.map(function (g) { return h('button', { key: g, type: 'button', className: 'xf-b', 'data-xf-std': g, onClick: function () { try { localStorage.setItem('awsaj_grade_sub_' + g, JSON.stringify('ccss')); } catch (e) { } props.onGo({ g: g }); } }, gname(g)); })),
      h('h4', null, 'Mapping sheets'), h('div', { className: 'xf-row' },
        A(sheet('13w-fpwh0mrlXPC6qJ4Y8ZcNIcdWtRM1AbQa5Smh4ygs'), 'Full mapping sheet'), A(sheet('11LMdZVoBNHJNU43dPVMtcZUk-iXO-aThuk6mZUcHI7M'), 'Short mapping sheet'), A(sheet('1qA3d97noQbF1w7tV4CHeRqBYYknc0hLzAe_psE1RF4s'), 'Power standards'), A(LISTS + 'Awsaj-Domain-Sequence-K-5-2026-27.xlsx', 'K to 5 domain order (Excel)')),
      h('h4', null, 'Lessons we wrote for the Common Core'), h('p', { className: 'xf-note' }, 'These lists are from November and say \u201cto build\u201d. Every lesson on them is now on the site.'),
      h('div', { className: 'xf-row' }, GR.slice(1).map(function (g) { return A(LIST(g), gname(g) + ' (PDF)'); })));
  }

  function grade0() {
    try { var g = localStorage.getItem('awsaj_extra_g'); if (GR.indexOf(g) >= 0) return g; g = (JSON.parse(localStorage.getItem('awsaj_class') || 'null') || {}).grade; if (GR.indexOf(g) >= 0) return g; } catch (e) { }
    return 'K';
  }
  function Page(props) {
    var s = React.useState(grade0), g = s[0], pick = function (x) { s[1](x); try { localStorage.setItem('awsaj_extra_g', x); } catch (e) { } };
    // an old address opens at its own files, once
    React.useEffect(function () {
      if (!props.at) return;
      var t = setTimeout(function () { try { localStorage.setItem('awsaj_route', JSON.stringify({ p: 'extra' })); } catch (x) { } if (props.at === 'bee') return; var e = document.getElementById('xf-' + props.at); if (e) e.scrollIntoView({ block: 'start' }); }, 80); return function () { clearTimeout(t); };
    }, [props.at]);
    return h('div', { className: 'xf', id: 'xfPage' },
      h('h2', null, 'Extra files'), h('p', { className: 'xf-lead' }, 'More White Rose files for practice, review and challenge. You do not need them to teach a lesson.'),
      h('div', { className: 'xf-gr', role: 'group', 'aria-label': 'Grade' }, GR.map(function (x) { var G = typeof GRADE_BY_ID === 'undefined' ? null : GRADE_BY_ID[x];
        return h('button', { key: x, type: 'button', 'data-xf-g': x, 'aria-pressed': g === x, 'aria-label': gname(x), onClick: function () { pick(x); }, style: G ? { background: G.color, color: G.tone } : null }, x === 'PK' ? 'PK4' : x.replace('G', '')); }), h('b', null, gname(g))),
      Sec('bee', 1, 'Fluency Bee', h('span', null, 'Number facts, 10 to 15 minutes. Start where your students need it. For 2 minutes a day, use ', h('a', { href: 'number-fluency.html' }, 'Number Fluency'), '.'), h('div', null, h(Bee, { g: g, pick: pick, key: g }), h(FactTools))),
      Sec('unit', 2, 'Files for each unit', 'The names are the White Rose units, so the order is not the same as our calendar.', h(Units, { g: g })),
      Sec('cc', 3, 'Common Core files', null, h(Core, { onGo: props.onGo })));
  }

  // ---------- How we teach, in today's words
  var PACE = [['Standard', 'All the lessons. About 4 a week.', '#1565C0'], ['Priority', 'The important lessons. About 3 a week.', '#00707F'], ['Essential', 'Only the most important. About 2 a week.', '#6A1B9A']];
  var B = function (t) { return h('b', null, t); };
  var IDEAS = [
    ['Two pathways', [B('Grade level'), ' is for most students, even if they are low. ', B('Intervention'), ' is for students more than 2 years behind who cannot access grade level lessons. It has 8 strands, taught from the first skill.']],
    ['1 to 3 groups', ['The whole class together is best when it works. Look at the assessment and at how your class works together. You can change groups and pathways any time.']],
    ['One shape for every lesson', [B('I Do'), ': you show it. ', B('We Do'), ': do it together. ', B('You Do'), ': students do it. ', B('Exit'), ': a quick check. The warm-up is for when you have time.']],
    ['Objects, pictures, numbers', ['New ideas start with real objects, move to pictures, and end with numbers. Teach one small step at a time. Give a lot of help first, then less.']],
    ['Learned means later, too', ['A student has learned a skill when they can do it alone, days later. Warm-ups, homework and ', B('Advanced Practice'), ' bring old skills back.']],
    ['Number Fluency', ['Practice facts for ', B('2 minutes a day'), '. Start at the level where your students need help, not at their grade.']],
    ['Help for ELL and SPED students', ['Open the ', B('Support'), ' part of the Guide: key words with Arabic, simpler tasks, and ways to answer without writing. In ', B('Class echo'), ', you say a short line and the class says it back.']],
    ['Assessments', [B('Required'), ': the strand assessment before a strand is first taught, and the domain assessment at the end of each domain. Intervention groups also take the strand retest. ', B('Suggested'), ': all the others.']]];
  var DOCS = [
    ['Words for each grade', 'Every math word, PK4 to Grade 5, and when it first appears.', [['All grades', '1AUJqd-ku4dhf7RGXyjRrOoovxi8M1RuG']]],
    ['Methods for each grade', 'The same models and methods in every room.', [['All grades', '1GiX9bOJeDvlCkUqWwzDhaIGfZJJUJjyG'], ['PK4', '1bO2YPsAqxW6zz-DhZaA7_ZGExBX3CnQG'], ['K', '1s-v_Husn663_MebwNpF1OSt_yJBk2lze'], ['1', '1fdPQX6aNqWYqe60xmPGlRLtXaVslg9KU'], ['2', '1DfWvGbje4wX_NlyPPLILeRkqM5qgOJ0E'], ['3', '1lWRrwKuAU7wSnRky2jNBPTqvUnqGe0Jn'], ['4', '1Y_Iqnph4PbM1r79eCNLWXYydcQnH1O08'], ['5', '1BN4pWJ32mHOKJJd5p7_CO31zevkze3ZH']]],
    ['Models and symbols', 'What each picture and symbol means, and how to draw it.', [['Symbols guide', '1-x_Meh9X03tWbjTr2GOCf8xxYjQzybQ4'], ['STEM calendar', '1FccT6cxtH7e4Jspt_mPCwb-rwqI28l5N']]],
    ['Where White Rose comes from', 'How White Rose matches the English curriculum. We follow the Common Core.', [['UK curriculum mapping', '1hpP172DJA6aDPRZqZWJWDXgT_F7umSpR'], ['All guidance files', '1YXrezn0t-AuWNc8y-rtkEy9IWnE0BIQ2', 1]]]];
  function Videos() {
    var C = window.CPD || []; if (!C.length || typeof cpdUrlFor !== 'function') return null;
    var Row = function (c) { return h('details', { key: c.k, className: 'xf-st' }, h('summary', null, h('b', null, YEAR[c.k] ? gname(YEAR[c.k]) : c.n), h('span', null, c.items.length + ' videos')),
      h('div', { className: 'xf-row' }, c.items.map(function (it) { var u = cpdUrlFor(it.v); return A(u, it.t, '', cpdDirect(u) ? '' : 'Opens the course in your White Rose account. Pick this video there: ' + it.t); }))); };
    return h('section', { className: 'xf-sec' }, h('h3', null, 'White Rose videos for teachers'), h('p', { className: 'xf-note' }, 'Some videos open in your ', h('a', { href: 'https://whiteroseeducation.com/account/courses', target: '_blank', rel: 'noopener noreferrer' }, 'White Rose account'), '. Sign in once.'),
      h('h4', null, 'Teaching methods'), C.filter(function (c) { return !YEAR[c.k]; }).map(Row), h('h4', null, 'Grade by grade'), C.filter(function (c) { return YEAR[c.k]; }).map(Row));
  }
  function HowWeTeach() {
    return h('div', { className: 'xf', id: 'xfHow' },
      h('h2', null, 'How we teach'), h('p', { className: 'xf-lead' }, 'Teach one domain at a time, one unit at a time. Give every class the time it needs.'),
      h('section', { className: 'xf-sec' }, h('h3', null, 'Three pacings, one calendar'),
        h('div', { className: 'xf-3' }, PACE.map(function (p) { return h('div', { key: p[0], style: { borderTopColor: p[2] } }, h('b', null, p[0]), h('span', null, p[1])); })),
        h('p', { className: 'xf-note' }, 'All three finish each domain together, so you can change your pacing. The start of a new unit is the easiest time.')),
      h('div', { className: 'xf-2' }, IDEAS.map(function (x) { return h('section', { key: x[0], className: 'xf-sec' }, h('h3', null, x[0]), h.apply(null, ['p', null].concat(x[1]))); })),
      h('h2', { className: 'xf-h' }, 'Files for every grade'),
      h('div', { className: 'xf-2' }, DOCS.map(function (d) { return h('section', { key: d[0], className: 'xf-sec' }, h('h3', null, d[0]), h('p', { className: 'xf-note' }, d[1]), h('div', { className: 'xf-row' }, d[2].map(function (f) { return A(f[2] ? dir(f[1]) : file(f[1]), f[0]); }))); })),
      h(Videos),
      window.HOWTO_GUIDE_PDF && typeof openHowToGuide === 'function' ? h('section', { className: 'xf-sec' }, h('h3', null, 'Using a White Rose Teaching Guide'), h('p', { className: 'xf-note' }, 'Two pages on what each part of the guide is for, and how to read it fast.'), h('button', { type: 'button', className: 'xf-b pri', 'data-xf-companion': 1, onClick: openHowToGuide }, 'Open the two pages')) : null);
  }
  window.AwsajExtra = { Page: Page, HowWeTeach: HowWeTeach, route: route, OLD: OLD };
})();
