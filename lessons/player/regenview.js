/* Drawing a Regenerate engine problem in the lesson player (regenbtns.js uses it): the problem card and the printable
   practice page. PORTED from the engine's demo pages, which are the only place the engine's problems are drawn:
     lessons/regen/demo.html          (Counting and Place Value types and the problem families): boxHTML, choicesHTML,
                                      LOOP, circleHTML, answerHTML, kindOf, frameHTML, inFrame, problemHTML, pageHTML,
                                      fitPictures, and its CSS (regenview.css)
     lessons/regen/demo_strands.html  (the strand plug-ins: fractions, mixed numbers, factor pairs, fact families):
                                      its own boxHTML, answerHTML, fracHTML, textHTML, frameHTML, inFrame, problemHTML,
                                      fitLines, fitCells
   The look is kept (lettered choices option 5, circle in place, joined digit boxes, stacked fractions); only the class
   names have an rg- prefix (so the lesson slide's own .prompt, .frame ... styles never reach the card) and the code
   is plain ES5-style functions. A type registered by a strand file is drawn the demo_strands way, every other type the
   demo.html way (AwsajRegenView.strand(type)).
     AwsajRegenView.problemHTML(p, {key, scale, avail, paper})   -> the card body (HTML)
     AwsajRegenView.pageHTML(pg, {title, sub, grade}, key)        -> the A4 practice page (HTML; 2 pages or more when its
                                                                     pictures are wide: one column, 3 to a page)
     AwsajRegenView.fit(root)                                     -> after it is in the page: pictures, lines, cells fit
   Needs window.Regen only for problemHTML (kindOf, the strand types); fit() works without it (the practice page tab). */
(function () {
  'use strict';
  if (window.AwsajRegenView) return;
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); };
  var STRAND = {};                         // types registered by lessons/regen/strands/*.js (regenbtns.js fills it)

  /* ================================================================ demo.html (CPV and the problem families) */
  // joined digit boxes (one per number), sized for the grade, shrunk only to fit one line
  function boxHTML(b, fill, cm, key) {
    if (b.symbol) return '<span class="rg-jb rg-sym" style="font-size:' + cm * 0.62 + 'cm"><span class="rg-dc" style="width:' + cm + 'cm;height:' + cm * 1.15 + 'cm">' + (key ? esc(fill) : '') + '</span></span>';
    var h = '<span class="rg-jb" style="font-size:' + cm * 0.62 + 'cm">';
    for (var i = 0; i < b.n; i++) {
      var mark = '';
      if (i > 0 && b.commas.indexOf(i - 1) >= 0) mark += '<span class="rg-cm">,</span>';
      if (i > 0 && b.point) mark += '<span class="rg-pc' + (key && b.pointAt === i - 1 ? ' on' : '') + '"></span>';
      h += '<span class="rg-dc" style="width:' + cm + 'cm;height:' + cm * 1.15 + 'cm">' + mark + (key ? esc(fill[i]) : '') + '</span>';
    }
    return h + '</span>';
  }
  // lettered choices (DESIGN_RULES 2, option 5): blue letter circles, the bare choice, one per line at the bottom
  function choicesHTML(p, key, cm) {
    return '<div class="rg-choices" style="font-size:' + (cm * 22).toFixed(1) + 'px">' + p.choices.items.map(function (it, i) {
      return '<div class="rg-ch' + (key && i === p.choices.right ? ' right' : '') + '"><span class="rg-lt">' + p.choices.letters[i] + '</span><span>' + esc(it) + '</span></div>'; }).join('') + '</div>';
  }
  // a loose pencil loop, not a perfect ellipse: it starts top left, goes round, and overlaps where it began
  var LOOP = '<svg class="rg-loop" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M30 9 C58 1 95 10 97 46 C99 80 70 97 45 95 C16 93 2 74 4 49 C6 25 22 10 52 7 C60 6 66 8 70 10" fill="none" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>';
  // circle items: one line, the same font size, even gaps between them; shrunk only so the row still fits the width
  function circleHTML(p, key, cm, avail, tap, paper) {
    var it = p.choices.items, n = it.length;
    var top = cm * 37.8 * 0.62 * (p.picture ? (paper ? 0.95 : 1.25) : 2.0), w = (avail || 300) * 0.96;
    var ems = function (pad, gap) { return it.reduce(function (a, x) { return a + Math.max(1.7, x.length * 0.56 + pad); }, 0) + (n - 1) * gap; };
    var pad = 1.0, gap = 1.1, fs = Math.min(top, w / ems(pad, gap));
    var tight = Math.min(top, w / ems(0.6, 0.5));
    if (tight > fs * 1.15) { pad = 0.6; gap = 0.5; fs = tight; }
    fs = Math.max(13, fs);
    var ch = p.choices;
    if (ch.pre != null || ch.post != null) {
      // circle a word in a printed sentence: the words around the items sit on the same line ("The melon is heavier / lighter than the apple.")
      var len = (ch.pre || '').length + (ch.post || '').length + it.join(' / ').length + 4;
      var sfs = Math.max(13, Math.min(cm * 37.8 * 0.62, w / (len * 0.55)));
      return '<div class="rg-circ' + (tap && !key ? ' tap' : '') + '" role="group" aria-label="Circle one" style="font-size:' + sfs.toFixed(1) + 'px;--cg:.35em;flex-wrap:wrap;font-weight:400">' +
        (ch.pre ? '<span>' + esc(ch.pre) + '</span>' : '') + it.map(function (x, i) {
          return (i ? '<span>/</span>' : '') + '<span class="rg-ci' + (key && i === ch.right ? ' key' : '') + '"' + (tap && !key ? ' tabindex="0" role="button" aria-pressed="false"' : '') +
            ' style="padding:.15em .3em;font-weight:700">' + esc(x) + LOOP + '</span>'; }).join('') + (ch.post ? '<span>' + esc(ch.post) + '</span>' : '') + '</div>';
    }
    return '<div class="rg-circ' + (tap && !key ? ' tap' : '') + '" role="group" aria-label="Circle one" style="font-size:' + fs.toFixed(1) + 'px;--cg:' + gap + 'em">' +
      it.map(function (x, i) {
        return '<span class="rg-ci' + (key && i === p.choices.right ? ' key' : '') + '"' + (tap && !key ? ' tabindex="0" role="button" aria-pressed="false"' : '') +
          ' style="width:' + Math.max(1.7, x.length * 0.56 + pad).toFixed(2) + 'em">' + esc(x) + LOOP + '</span>'; }).join('') + '</div>';
  }
  function answerHTML(p, key, scale, avail) {
    if (p.choices && p.choices.style === 'circle') return circleHTML(p, key, p.boxSize * (scale || 1), avail, true);
    if (p.choices) return choicesHTML(p, key, p.boxSize * (scale || 1) / 1.2);
    var total = p.boxes.reduce(function (a, b) { return a + b.n; }, 0) + (p.boxes.length - 1) * 0.8;
    var cm = p.boxSize * (scale || 1);
    if (avail) cm = Math.min(cm, avail / total / 37.8);
    var join = kindOf(p) === 'partition' ? '+' : ',';
    return p.boxes.map(function (b, i) { return boxHTML(b, p.answerParts[i], cm, key); }).join('<span class="rg-plus">' + join + '</span>');
  }
  // a story type draws like its base type (story_compare is a compare)
  function kindOf(p) { var T = window.Regen && window.Regen.TYPES[p.type]; return (T && T.base) || p.type; }
  function frameHTML(p, key, cm, avail) {
    if (!p.frame) return '';
    p = Object.assign({}, p, { type: kindOf(p) });
    if (p.type === 'numwords') return '<div class="rg-frame rg-words">' + esc(p.frame) + '</div>';
    if (p.type === 'partition' || p.type === 'compare' || p.type === 'times10') {
      // the answer boxes sit inside the frame line
      var left = p.frame.split('[]')[0].replace(/=\s*$/, '= ');
      var textW = (p.type === 'compare' ? p.frame.replace('[]', '').length : left.length + (p.boxes.length - 1) * 2) * 15 * cm;
      var room = avail ? avail - textW : null;
      if (p.type === 'compare') return '<div class="rg-frame">' + esc(p.frame.split('[]')[0]) + answerHTML(p, key, cm, room) + esc(p.frame.split('[]')[1]) + '</div>';
      // a big number (1,379,466) has too many boxes for one line: they go on lines of their own, about 3 parts to a line
      var cells = p.boxes.reduce(function (n, b) { return n + b.n; }, 0) + (p.boxes.length - 1) * 0.8;
      if (p.type === 'partition' && avail && p.boxes.length > 3 && room / cells / 37.8 < p.boxSize * cm * 0.55) {
        var wide = Math.max.apply(null, p.boxes.map(function (b) { return b.n; })), bc = Math.min(p.boxSize * cm, (avail * 0.94) / (wide * 3 + 1) / 37.8);
        var part = function (b, i) { return boxHTML(b, p.answerParts[i], bc, key) + (i < p.boxes.length - 1 ? '<span>+</span>' : ''); }, lines = ['<span>' + esc(left) + '</span>'];
        [0, 3].forEach(function (at) { lines.push(p.boxes.slice(at, at ? undefined : 3).map(function (b, k) { return part(b, at + k); }).join('')); });
        return '<div class="rg-flines">' + lines.map(function (l) { return '<div class="rg-fl"><div class="rg-frame">' + l + '</div></div>'; }).join('') + '</div>';
      }
      return '<div class="rg-frame">' + esc(left) + answerHTML(p, key, cm, room) + '</div>';
    }
    var spread = function (fs) { return '<div class="rg-frame" style="gap:.9em;font-size:calc(' + fs + 'px * var(--fs, 1))">' + p.frame.split(/\s{2,}/).map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>'; };
    if (p.type === 'order') return spread(p.frame.length > 22 ? 18 : 26);
    // a group answer (sort): the numbers big and centered, wrapping onto 2 or 3 rows
    if (p.leak === 'joined') return '<div class="rg-frame" style="gap:.5em 1.1em;flex-wrap:wrap;white-space:normal;font-size:calc(' + (p.frame.length > 40 ? 18 : 24) + 'px * var(--fs, 1))">' + p.frame.split(/\s{2,}/).map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>';
    // a statement to judge (true or false) is the focus: big and centered, wrapping onto a second line if long
    if (p.choices) return '<div class="rg-frame" style="white-space:normal;flex-wrap:wrap;max-width:100%">' + esc(p.frame).replace(/(\d) (?=\d+\/\d)/g, '$1\u00a0') + '</div>';
    return '<div class="rg-frame">' + esc(p.frame) + '</div>';
  }
  function inFrame(p) { return ['partition', 'compare', 'times10'].indexOf(kindOf(p)) >= 0; }
  // True or False for each one (choices.style 'rows'): one table, a line per sentence with its own items to circle
  // (tap one per line on screen, pencil on paper); the key circles each line's answer in red and names every mistake
  function rowsHTML(p, opts) {
    var c = p.choices, key = opts.key, tap = !opts.paper && !key;
    var cells = c.rows.map(function (r, i) {
      return '<span class="rg-tfn">' + (i + 1) + '</span><span class="rg-tfs">' + esc(r.text.replace(/\.$/, '')) + '</span>' +
        c.items.map(function (it, j) {
          return '<span class="rg-ci' + (key && j === r.right ? ' key' : '') + '" data-row="' + i + '"' + (tap ? ' tabindex="0" role="button" aria-pressed="false"' : '') + '>' + esc(it) + LOOP + '</span>';
        }).join('');
    }).join('');
    return (p.story ? '<div class="rg-story">' + esc(p.story) + '</div>' : '') + '<div class="rg-prompt">' + esc(p.prompt) + '</div>' +
      // the question names a picture ("Look at the counters"): it is drawn above the sentences. Any other picture is only of one line, so it stays out
      (p.picture && /\b(look at|use) the\b/i.test(p.prompt) ? '<div class="rg-pic rg-tfpic">' + p.picture + '</div>' : '') +
      '<div class="rg-pic rg-focus" style="--fs:1.6"><div class="rg-frame rg-tf' + (tap ? ' rg-tftap' : '') + '" role="group" aria-label="Circle one on each line">' + cells + '</div></div>' +
      (key && p.key.mistake ? '<div class="rg-keynote">Key: ' + esc(p.key.mistake) + '</div>' : '');
  }
  /* ================================================================ the word-problem bank (lessons/regen/types/wp.js; L1, Tim 11 Dec)
     Read, Circle, Draw, Write, Solve at EVERY level: easy, medium, hard and the edge tiers (Tim, 11 Dec: "we want to follow
     the same Read, Circle, Write, Draw (using bar models) and Solve"; no fade). Laid out for students with room to work:
     Read and Circle side by side, then Draw with a clear bar area, then Write and Solve side by side. The vocabulary line ("How many more: find the difference.") shows
     on screen and in the key, never on the printed student page. The key circles the numbers and the unit in red, fills
     the bar, the number sentence and the answer, and names the common mistake. K: the teacher reads aloud; the objects
     are the picture. */
  function wpStory(p, key) {
    var w = p.meta.wp, t = esc((p.story ? p.story + ' ' : '') + p.prompt);
    if (!key) return t;
    var done = {};
    w.known.forEach(function (n) {                   // circle each number once, where the story gives it
      if (done[n]) return; done[n] = 1;
      t = t.replace(new RegExp('(^|[^\\d,.])(' + n.replace(/[.,]/g, '\\$&') + ')(?![\\d,]|\\.\\d)'), '$1<span class="rg-wp-c">$2</span>');
    });
    var u = esc(w.unit), i = t.lastIndexOf(u);       // and the unit in the question
    return i >= 0 ? t.slice(0, i) + '<span class="rg-wp-c">' + u + '</span>' + t.slice(i + u.length) : t;
  }
  function wpHTML(p, opts) {
    var w = p.meta.wp, key = !!opts.key, paper = !!opts.paper, K = w.grade === 'K', pics = K || !!w.pics;
    var row = function (tag, body, cls) { return '<div class="rg-wp-row rg-wp-' + cls + '"><span class="rg-wp-tag">' + tag + '</span>' + body + '</div>'; };
    var blankEq = '<span class="rg-wp-eq"><span class="rg-wp-ln"></span><span class="rg-wp-op"></span><span class="rg-wp-ln"></span><span>=</span><span class="rg-wp-ln"></span></span>';
    var eq = key ? '<span class="rg-wp-eq rg-wp-key">' + esc(w.eq) + '</span>' : blankEq;
    var cm = p.boxSize * (opts.scale || 1) * (paper ? 0.95 : 1);
    var ans = '<span class="rg-ans rg-wp-ans">' + p.boxes.map(function (b, i) { return boxHTML(b, p.answerParts[i], cm, key); }).join('') + '<span class="rg-wp-unit">' + esc(w.unit) + '</span></span>';
    // the Draw space: on screen the bar with its numbers and ?; on the student page an outline (easy) or an empty box
    // (medium and hard); the key fills it. K and the Grade 1 style edge tier: the objects everywhere.
    var pic = pics ? p.picture : key ? w.pictureKey : !paper ? p.picture : w.band === 0 && !/^g6/.test(w.edge || '') ? w.pictureBlank : '';
    var read = K ? 'Teacher reads it two times. Class says it back.' : w.grade === 'G1' ? 'Read it two times. Class echo.' : 'Read it two times.';
    var draw = w.draw || (K ? 'Show it with counters.' : 'Draw ' + (/^[AEIOU]/.test(w.schema) ? 'an ' : 'a ') + w.schema + ' bar.');
    // a long answer (Grade 6: 6 digits and more) gets Write and Solve on rows of their own, so the boxes and the unit fit
    var long = String(p.answer).replace(/[^0-9]/g, '').length >= (paper ? 6 : 5);
    // on screen the boxes and the unit must fit beside the Solve tag: if not, the same rows of their own
    var nar = !!(opts.avail && opts.avail < 600 && !paper);
    if (!paper && opts.avail) {
      var need = p.boxes.reduce(function (n, b) { return n + b.n; }, 0) * cm * 37.8 + String(w.unit).length * (nar ? 10 : 13);
      if (need > (nar ? 150 : opts.avail / 2 - 100)) long = true;
    }
    var h = '<div class="rg-wp' + (long ? ' rg-wp-long' : '') + (K ? ' rg-wp-k' : '') + (nar ? ' rg-wp-nar' : '') + (pics ? ' rg-wp-pics' : '') + (paper ? ' rg-wp-paper' : '') + '">' +
      '<div class="rg-wp-head">' + (opts.number != null ? '<span class="rg-n rg-wp-n">' + opts.number + '</span>' : '') +
      '<div class="rg-wp-story">' + (K ? '<span class="rg-wp-ra">Teacher reads aloud.</span> ' : '') + wpStory(p, key) + '</div></div>' +
      (!paper || key ? '<div class="rg-wp-vocab">' + esc(w.vocab) + '</div>' : '');
    h += '<div class="rg-wp-grid">' +
      row('Read', '<span class="rg-wp-do">' + read + '</span><span class="rg-wp-tick"></span><span class="rg-wp-tick"></span>', 'read') +
      row('Circle', '<span class="rg-wp-do">Circle the numbers and the unit.</span>', 'circle') +
      '<div class="rg-wp-draw"><div class="rg-wp-drawl"><span class="rg-wp-tag">Draw</span><span class="rg-wp-do">' + esc(draw) + '</span></div>' +
      '<div class="rg-wp-bar' + (pic ? '' : ' rg-wp-empty') + '">' + pic + '</div></div>' +
      row('Write', eq, 'write') + row('Solve', ans, 'solve') + '</div>';
    if (key) h += '<div class="rg-keynote">' + (p.key.mistake ? 'Common mistake: ' + esc(p.key.mistake) + ' ' : '') + esc(w.why) + '</div>';
    return h + '</div>';
  }
  // a row to circle AND answer boxes (choices.boxes, regen.js choiceAnswer; round 8): the claim, the question and the row
  // to circle first (drawn as a circle problem with no frame), then the frame with its boxes in place (drawn the
  // demo_strands way, as a boxed problem with no story, prompt or picture); the key circles the item and fills the boxes
  function bothHTML(p, opts) {
    var item = p.choices.items[p.choices.right];
    // the row to circle is drawn a little smaller than a circle problem's own row, so the boxes below keep their room
    var top = problemHTML(Object.assign({}, p, { choices: Object.assign({}, p.choices, { boxes: false }), frame: '', boxes: [], answerParts: [item], answer: item, key: Object.assign({}, p.key, { mistake: '' }) }),
      Object.assign({}, opts, { scale: (opts.scale || 1) * 0.55 }));
    var rest = S.problemHTML(Object.assign({}, p, { choices: null, story: '', prompt: '', picture: '', focus: '', answer: p.answer.slice(item.length + 2),
      meta: Object.assign({}, p.meta, { keyPicture: null, slots: null, check: null }) }), opts);
    return top + rest.replace('<div class="rg-prompt"></div>', '');
  }
  // which problems draw the strand way: the strand types, and any other type whose answer boxes sit in its sentence
  // ("[] ten and [] ones"), or that has a drawing to check, a key picture, boxes in the picture, an open answer or a writing line
  // (Write 37,206 in words: the plain way left out the line and, on the key, the answer).
  // The demo.html way knows none of these: it printed "[]" as it is and left the drawing out of the key.
  function boxedWay(p) {
    if (STRAND[p.type]) return true;
    var m = p.meta || {};
    if (m.wp || inFrame(p)) return false;
    return !!p.line || String(p.frame || '').indexOf('[]') >= 0 || !!(m.check || m.keyPicture || m.slots || m.keyNote) || !!(p.choices && p.choices.style === 'picture');
  }
  function problemHTML(p, opts) {
    if (p.meta && p.meta.wp) return wpHTML(p, opts || {});
    if (p.choices && p.choices.boxes) return bothHTML(p, opts || {});
    if (p.choices && p.choices.style === 'rows') return rowsHTML(p, opts || {});
    if (boxedWay(p) && !(p.choices && p.choices.style === 'circle')) return S.problemHTML(p, opts);  // a boxed type's circle form draws the circle way
    opts = opts || {};
    if (opts.key && p.meta && p.meta.keyPicture) p = Object.assign({}, p, { picture: p.meta.keyPicture });   // the key shows the finished drawing
    var cm = opts.scale || 1;
    // with no picture, the numbers are the focus: big and centered (DESIGN_RULES 3)
    var big = !p.picture;
    var fr = frameHTML(p, opts.key, cm * (big ? 1.25 : 1), opts.avail);
    // circle in place: with no picture the items are the focus, in the middle of the card; under a picture they sit centered below it
    var circ = p.choices && p.choices.style === 'circle', ci = circ ? circleHTML(p, opts.key, p.boxSize * cm * (big ? 1.6 : 1), opts.avail, !opts.paper, opts.paper) : '';
    return (p.story ? '<div class="rg-story">' + esc(p.story) + '</div>' : '') +
      '<div class="rg-prompt">' + esc(p.prompt) + '</div>' + (big ? '' : fr) +
      (p.picture ? '<div class="rg-pic">' + p.picture + '</div>' : '<div class="rg-pic rg-focus" style="--fs:1.6">' + fr + (p.focus ? '<div class="rg-frame">' + esc(p.focus) + '</div>' : '') + (circ ? ci : '') + '</div>') +
      (circ ? (p.picture ? '<div class="rg-ans rg-circrow">' + ci + '</div>' : '') :
        inFrame(p) && !p.choices ? '' : '<div class="rg-ans' + (p.choices ? ' rg-list' : '') + '">' + answerHTML(p, opts.key, cm, opts.avail) + '</div>') +
      (opts.key && p.key.mistake ? '<div class="rg-keynote">Common mistake: ' + esc(p.key.mistake) + '</div>' : '');
  }

  /* ================================================================ demo_strands.html (the strand plug-ins) */
  var S = (function () {
    function boxS(b, fill, cm, key) { return boxHTML(b, fill, cm, key); }   // the same joined box (its comma sits a little lower: regenview.css .rgs)
    function fmtOf(p) { return (p.meta && p.meta.format) || 'number'; }
    function fracHTML(p, i, cm, key) {
      return '<span class="rg-fr">' + boxS(p.boxes[i], p.answerParts[i], cm, key) + '<span class="rg-bar2"></span>' + boxS(p.boxes[i + 1], p.answerParts[i + 1], cm, key) + '</span>';
    }
    function answerS(p, key, scale, avail) {
      var f = fmtOf(p), cm = p.boxSize * (scale || 1), i;
      if (f === 'fraction' || f === 'mixed') {
        var wide = Math.max(p.boxes[p.boxes.length - 1].n, p.boxes[p.boxes.length - 2].n) + (f === 'mixed' ? p.boxes[0].n + 0.4 : 0);
        if (avail) cm = Math.min(cm, avail / wide / 37.8);
        return f === 'fraction' ? fracHTML(p, 0, cm, key) : '<span class="rg-mixed">' + boxS(p.boxes[0], p.answerParts[0], cm, key) + fracHTML(p, 1, cm, key) + '</span>';
      }
      if (f === 'pairs') { // multdiv G5 factor pairs: one "[] × []" row per pair, top to bottom (2 columns past 3 rows)
        var rows = p.boxes.length / 2, cols = rows > 3 ? 2 : 1, h = '';
        for (i = 0; i < p.boxes.length; i += 2) h += '<span style="display:flex;align-items:center;gap:.25em">' + boxS(p.boxes[i], p.answerParts[i], cm, key) + '<span class="rg-plus">×</span>' + boxS(p.boxes[i + 1], p.answerParts[i + 1], cm, key) + '</span>';
        return '<span style="display:inline-grid;grid-auto-flow:column;grid-template-rows:repeat(' + Math.ceil(rows / cols) + ',auto);gap:.3em 1.2em">' + h + '</span>';
      }
      if (f === 'fractions') { // a list of fractions: meta.groups = [[numerator index, denominator index], ...]
        var groups = p.meta.groups || p.boxes.map(function (b, k) { return [2 * k, 2 * k + 1]; }).slice(0, p.boxes.length / 2);
        return groups.map(function (g) { return fracHTML(p, g[0], cm, key); }).join('<span class="rg-plus">,</span>');
      }
      var total = p.boxes.reduce(function (a, b) { return a + b.n; }, 0) + (p.boxes.length - 1) * 0.8;
      if (avail) cm = Math.min(cm, avail / total / 37.8);
      var join = (p.meta && p.meta.join) || (p.answer.indexOf(' + ') >= 0 ? '+' : ',');
      return p.boxes.map(function (b, k) { return boxS(b, p.answerParts[k], cm, key); }).join('<span class="rg-plus">' + esc(join) + '</span>');
    }
    // a fraction written a/b in the frame text is drawn stacked (a comma right after it sits low, by the denominator)
    function textHTML(s) {
      return s ? '<span class="rg-tx">' + esc(s).replace(/(\d+)\/(\d+)(,?)/g, function (m, a, b, c) {
        return '<span class="rg-ftext"><span>' + a + '</span><i>' + b + '</i></span>' + (c ? '<span class="rg-fcm">,</span>' : ''); }) + '</span>' : '';
    }
    function frameS(p, key, cm, avail) {
      if (!p.frame) return '';
      // several lines (a fact family): each line is its own equation; its [] take the next boxes in order
      if (p.frame.indexOf('\n') >= 0) {
        var k = 0;
        return '<div class="rg-flines">' + p.frame.split('\n').map(function (line) {
          var h = line.split('[]').length - 1;
          var sub = Object.assign({}, p, { frame: line, boxes: p.boxes.slice(k, k + h), answerParts: p.answerParts.slice(k, k + h), answer: '', meta: Object.assign({}, p.meta, { format: 'number' }) });
          k += h;
          // a line with no box (the sum above its answer line: "QR 3 and 60 dh + QR 3 and 10 dh =") keeps the frame's size
          return '<div class="rg-fl">' + (h ? frameS(sub, key, cm, avail) : '<div class="rg-frame">' + textHTML(line) + '</div>') + '</div>';
        }).join('') + '</div>';
      }
      var holes = p.frame.split('[]').length - 1, bits;
      // a box written as part of a fraction in the frame ("[]/6", "3/[]") is drawn stacked
      var stackHole = function (bits, i, box) {
        var after = /^\/(\d+)/.exec(bits[i + 1]), before = /(\d+)\/$/.exec(bits[i]);
        if (after) { bits[i + 1] = bits[i + 1].slice(after[0].length); return '<span class="rg-fr">' + box + '<span class="rg-bar2"></span><span class="rg-fnum">' + after[1] + '</span></span>'; }
        if (before) { bits[i] = bits[i].slice(0, -before[0].length); return '<span class="rg-fr"><span class="rg-fnum">' + before[1] + '</span><span class="rg-bar2"></span>' + box + '</span>'; }
        return box;
      };
      if (holes === 1) {
        bits = p.frame.split('[]');
        var box = stackHole(bits, 0, answerS(p, key, cm, null));
        return '<div class="rg-frame">' + textHTML(bits[0]) + box + textHTML(bits[1]) + '</div>';
      }
      if (holes > 1 && holes === p.boxes.length) {
        bits = p.frame.split('[]');
        var boxes = bits.slice(0, holes).map(function (t, i) { return stackHole(bits, i, answerS(Object.assign({}, p, { boxes: [p.boxes[i]], answerParts: [p.answerParts[i]], answer: '' }), key, cm, null)); });
        return '<div class="rg-frame">' + bits.map(function (t, i) { return i < holes ? '<span style="display:inline-flex;align-items:center;gap:8px;flex:none">' + textHTML(t) + boxes[i] + '</span>' : textHTML(t); }).join('') + '</div>';
      }
      // each [] is a whole fraction (0.12 = []    0.337 = []): it takes 2 boxes, one on the other; more than 2 go on lines of their own
      var gs = fmtOf(p) === 'fractions' && holes > 1 ? p.meta.groups || (p.boxes.length === 2 * holes ? p.boxes.slice(0, holes).map(function (b, i) { return [2 * i, 2 * i + 1]; }) : null) : null;
      if (gs && gs.length === holes) {
        var g = 0, items = p.frame.split(/\s{2,}/).map(function (t) {
          bits = t.split('[]');
          return '<span style="display:inline-flex;align-items:center;gap:8px;flex:none">' + bits.map(function (b, i) { return textHTML(b) + (i < bits.length - 1 ? fracHTML(p, gs[g++][0], cm * (holes > 2 ? 0.62 : 0.8), key) : ''); }).join('') + '</span>'; });
        return '<div class="rg-frame" style="flex-wrap:wrap;gap:.35em 1.4em">' + items.join('') + '</div>';
      }
      return '<div class="rg-frame' + (p.frame.length > 28 ? ' rg-words' : '') + '">' + textHTML(p.frame) + '</div>';
    }
    // a writing line (the Harder rung of the answer-style ladder: p.line.accept = every right way to write it); the key
    // writes the usual way on the line and lists the other right ways under it
    function lineHTML(p, key, cm) {
      var a = p.line.accept, fs = (p.boxSize * cm * 22).toFixed(1), long = a[0].length > 26, rule = '<div style="border-bottom:2px solid #1f2d3d;min-height:1.5em;text-align:center;line-height:1.5em;white-space:normal';
      // (a long answer, a 5-digit number in words, gets a longer line, and the student a second one)
      return '<div class="rg-ans rg-wline" style="display:block;width:100%;max-width:' + (long ? 24 : 14) + 'em;margin:.5em auto 0;font-size:' + fs + 'px">' +
        rule + (key ? ';color:#c62828;font-weight:700' : '') + '">' + (key ? esc(a[0]) : '&nbsp;') + '</div>' + (long && !key ? rule + '">&nbsp;</div>' : '') +
        (key && a.length > 1 ? '<div class="rg-keynote" style="font-size:.6em;text-align:center;white-space:normal">Also right: ' + a.slice(1).map(esc).join(' · ') + '</div>' : '') + '</div>';
    }
    function inFrameS(p) { var h = p.frame ? p.frame.split('[]').length - 1 : 0; return h === 1 || (h > 1 && (h === p.boxes.length || (fmtOf(p) === 'fractions' && 2 * h === p.boxes.length))); }
    function problemS(p, opts) {
      opts = opts || {};
      if (opts.key && p.meta && p.meta.keyPicture) p = Object.assign({}, p, { picture: p.meta.keyPicture });
      var cm = opts.scale || 1, big = !p.picture;
      // answer boxes that sit in the picture (meta.slots): <foreignObject data-slot="i"> gets answer box i, sized to the slot
      var slotted = !!(p.meta && p.meta.slots);
      if (slotted) p = Object.assign({}, p, { picture: p.picture.replace(/<foreignObject data-slot="(\d+)"([^>]*?)width="([\d.]+)" height="([\d.]+)"([^>]*)><\/foreignObject>/g, function (m0, i, a, w, h, b) {
        return '<foreignObject data-slot="' + i + '"' + a + 'width="' + w + '" height="' + h + '"' + b + '><div xmlns="http://www.w3.org/1999/xhtml" class="rg-slot">' +
          boxS(p.boxes[+i], p.answerParts[+i], Math.min((+h - 8) / 1.15, (+w - 8) / p.boxes[+i].n) / 37.8, opts.key) + '</div></foreignObject>'; }) });
      var fr = frameS(p, opts.key, cm * (big ? 1.25 : 1), opts.avail), side = !big && !slotted && String(p.frame).indexOf('\n') >= 0 && !(opts.avail && opts.avail < 600 && !opts.paper && p.frame.split('\n').length < 3) && !((!opts.paper || opts.roomy) && p.frame.split('\n').length < 3 && picShape(p) > 2.4);   // a small card stacks 2 lines over the picture, so the picture stays big
      return '<div class="rgs-in">' + (p.story ? '<div class="rg-story">' + esc(p.story) + '</div>' : '') +
        '<div class="rg-prompt">' + esc(p.prompt) + '</div>' +
        // several lines of facts with a picture (a fact family and its part-whole model): lines left, picture right, both big
        (side ? '<div class="rg-side">' + fr + '<div class="rg-pic">' + p.picture + '</div></div>' : (big ? '' : fr) +
        (p.picture ? '<div class="rg-pic">' + p.picture + '</div>' : '<div class="rg-pic rg-focus" style="--fs:1.6">' + fr + (p.focus ? '<div class="rg-frame">' + textHTML(p.focus) + '</div>' : '') + '</div>')) +
        // a drawing (meta.check 'teacher': draw the hands): no boxes; the key draws the right clock and the teacher checks
        // circle the picture (choices.style 'picture', strands/compare.js): the things drawn are the choices; no answer
        // row; the key's picture (meta.keyPicture) loops the right one in red
        (p.meta && p.meta.check === 'teacher' ? (opts.key ? '<div class="rg-keynote">' + esc(p.meta.checkNote || 'Teacher check: the drawing matches this one.') + '</div>' : '') :
          p.choices && p.choices.style === 'picture' ? '' : p.choices ? '<div class="rg-ans rg-list">' + choicesHTML(p, opts.key, p.boxSize * cm / 1.2) + '</div>' : p.line ? lineHTML(p, opts.key, cm) :
          inFrameS(p) || slotted ? '' : '<div class="rg-ans">' + answerS(p, opts.key, cm, null) + '</div>') +
        // an open answer (meta.keyNote, round 10): the box shows one right answer; the note says it is an example and lists every right one
        (opts.key && p.meta && p.meta.keyNote ? '<div class="rg-keynote">' + esc(p.meta.keyNote) + '</div>' : '') +
        (opts.key && p.key.mistake ? '<div class="rg-keynote">Common mistake: ' + esc(p.key.mistake) + '</div>' : '') + '</div>';
    }
    return { problemHTML: problemS };
  })();

  /* ================================================================ the practice page (demo.html pageHTML) */
  var LEVEL_NAME = { same: 'Same', easier: 'Easier', harder: 'Harder' };
  // a wide picture (a number line, a long track): it gets the page's full width, so it prints at its full drawn size
  // (Tim, 6 Dec), 3 problems to a page in one column
  var WIDE = 330, WIDE_PER = 3;
  // how many times as wide as it is tall: 2 lines go over a wide picture, not beside it, so it is drawn (and prints) big
  function picShape(p) { var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(String(p.picture || '')); return m ? m[1] / m[2] : 0; }
  function picWidth(p) { var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(String((p && p.picture) || '')); return m ? +m[1] : 0; }
  // word problems (meta.wp): one column, 3 to a page, every problem with all its rows and room to write (Tim, 11 Dec)
  var WP_PER = 3;
  function wpSheets(ps) {
    var out = [];
    for (var i = 0; i < ps.length; i += WP_PER) out.push(ps.slice(i, i + WP_PER));
    return out;
  }
  // How many problems go on a page. The page starts at its usual size (2 columns, or 1 column of 3 for a wide picture). When a
  // picture would print small there (a long question and choices A B C D push it down to almost nothing), the same problems go on
  // more pages with bigger boxes. It is measured in a hidden copy of the page and its key, so both always get the same plan.
  var PIC_MIN = 0.6, TEXT_MIN = 9, PLANS = typeof WeakMap === 'function' ? new WeakMap() : null;
  function plansFor(pg, wide) {
    var out = [];
    if (!wide) for (var r = Math.ceil(pg.count / 2); r >= 2; r--) out.push({ cols: 2, rows: r });
    if (!out.length || pg.count > 2) out.push({ cols: 1, rows: WIDE_PER }, { cols: 1, rows: 2 });
    return out;
  }
  function pageScore(pg, meta, plan, host) {
    host.innerHTML = sheetsHTML(pg, meta, false, plan) + sheetsHTML(pg, meta, true, plan);
    fitPictures(host); fitLines(host); fitCells(host);
    var s = 1;
    host.querySelectorAll('.rg-pic svg').forEach(function (g) {
      var v = g.viewBox.baseVal, b = g.getBoundingClientRect(); if (!v || !v.width || !v.height || (g.parentNode.closest && g.parentNode.closest('svg'))) return;
      var z = Math.min(b.width / v.width, b.height / v.height); s = Math.min(s, z / PIC_MIN);
      g.querySelectorAll('text').forEach(function (t) { s = Math.min(s, parseFloat(getComputedStyle(t).fontSize) * z / TEXT_MIN); });
    });
    host.querySelectorAll('.rg-pc2').forEach(function (c) { if (c.scrollHeight > c.clientHeight + 1) s = Math.min(s, 0.9 * c.clientHeight / c.scrollHeight); });
    return s;
  }
  function planFor(pg, meta) {
    var wide = pg.problems.some(function (p) { return picWidth(p) > WIDE; }), plans = plansFor(pg, wide);
    if (typeof document === 'undefined' || !document.body || !document.body.getBoundingClientRect || !pg.problems.some(function (p) { return p.picture; })) return plans[0];
    if (PLANS && PLANS.has(pg)) return PLANS.get(pg);
    var host = document.createElement('div'), best = null, bs = -1;
    host.setAttribute('aria-hidden', 'true');
    host.style.cssText = 'position:absolute;left:-12000px;top:0;width:900px;visibility:hidden;pointer-events:none;--s:1';
    document.body.appendChild(host);
    try {
      for (var i = 0; i < plans.length; i++) {
        var s = pageScore(pg, meta, plans[i], host);
        if (s > bs * 1.1) { bs = s; best = plans[i]; }   // more paper only when the picture gets clearly bigger
        if (s >= 1) break;
      }
    } finally { host.remove(); }
    best = best || plans[0];
    if (PLANS) PLANS.set(pg, best);
    return best;
  }
  function pageHTML(pg, meta, key) {
    if (pg.problems[0] && pg.problems[0].meta && pg.problems[0].meta.wp) {
      var ws = wpSheets(pg.problems);
      return ws.map(function (ps, si) {
        var of = ws.length > 1 ? ' · page ' + (si + 1) + ' of ' + ws.length : '';
        return '<div class="rg-pagewrap"><div class="rg-page rg-wpp">' +
          '<div class="rg-top">Name:<span class="rg-l"></span>Date:<span class="rg-d"></span></div>' +
          (key ? '<span class="rg-keytag">Key</span>' : '') + '<span class="rg-lvl">' + esc(pg.level === 'mixed' ? 'Mixed' : pg.level === 'ladder' ? (meta.level || 'Level') : LEVEL_NAME[pg.level]) + '</span>' +
          '<h2>' + esc(meta.heading || 'Practice page') + '</h2><div class="rg-sub">' + esc(meta.title) + (meta.sub ? ' · ' + esc(meta.sub) : '') + ' · ' + pg.count + ' problems, easy to hard' + esc(of) + '</div>' +
          '<div class="rg-rule"></div><div class="rg-grid" style="grid-template-columns:1fr;grid-template-rows:repeat(' + WP_PER + ',minmax(0,1fr))">' +   // a short last page keeps the same cell size
          ps.map(function (p) { return '<div class="rg-wpc"><span class="rg-stars">' + '★'.repeat(p.stars) + '</span>' + wpHTML(p, { key: key, paper: true, scale: 0.85, number: p.number }) + '</div>'; }).join('') +
          '</div><div class="rg-foot"><span>' + esc(meta.grade || '') + ' · ' + esc(meta.heading || 'Practice page') + (key ? ' · Key' : '') + esc(of) + ' · version ' + esc(pg.code) + '</span></div></div></div>';
      }).join('');
    }
    return sheetsHTML(pg, meta, key, planFor(pg, meta));
  }
  function sheetsHTML(pg, meta, key, plan) {
    var wide = plan.cols === 1, per = plan.cols * plan.rows, sheets = [];
    for (var i = 0; i < pg.problems.length; i += per) sheets.push(pg.problems.slice(i, i + per));
    return sheets.map(function (ps, si) {
      var of = sheets.length > 1 ? ' · page ' + (si + 1) + ' of ' + sheets.length : '';
      return '<div class="rg-pagewrap"><div class="rg-page' + ((pg.problems[0] && boxedWay(pg.problems[0])) ? ' rgs' : '') + (wide ? ' rg-wide' : '') + '">' +
        '<div class="rg-top">Name:<span class="rg-l"></span>Date:<span class="rg-d"></span></div>' +
        (key ? '<span class="rg-keytag">Key</span>' : '') + '<span class="rg-lvl">' + esc(pg.level === 'mixed' ? 'Mixed' : pg.level === 'ladder' ? (meta.level || 'Level') : LEVEL_NAME[pg.level]) + '</span>' +
        '<h2>' + esc(meta.heading || 'Practice page') + '</h2><div class="rg-sub">' + esc(meta.title) + (meta.sub ? ' · ' + esc(meta.sub) : '') + ' · ' + pg.count + (meta.heading ? ' problems' : ' problems, easy to hard') + esc(of) + '</div>' +
        (meta.levelLabel ? '<div class="rg-sub rg-lvlname">' + esc(meta.levelLabel) + '</div>' : '') + '<div class="rg-rule"></div>' +
        '<div class="rg-grid" style="grid-template-rows:repeat(' + plan.rows + ',minmax(0,1fr))">' +
        ps.map(function (p) { return '<div class="rg-pc2"><span class="rg-n">' + p.number + '</span><span class="rg-stars">' + '★'.repeat(p.stars) + '</span>' + problemHTML(p, { key: key, scale: wide ? 0.85 : 0.7, avail: wide ? 680 : 300, paper: true, roomy: wide && plan.rows < WIDE_PER }) + '</div>'; }).join('') +
        '</div><div class="rg-foot"><span>' + esc(meta.grade || '') + ' · ' + esc(meta.heading || 'Practice page') + (key ? ' · Key' : '') + esc(of) + ' · version ' + esc(pg.code) + '</span></div></div></div>';
    }).join('');
  }

  /* ================================================================ fitting (after the HTML is in the page) */
  // the focus picture fills its space (DESIGN_RULES 3), up to 2.2 times its drawn size (demo.html fitPictures)
  function fitPictures(root) {
    root.querySelectorAll('.rg-pic > svg').forEach(function (svg) {
      var w = +svg.getAttribute('width'), h = +svg.getAttribute('height');
      if (w && h) { svg.style.maxWidth = (w * 2.2) + 'px'; svg.style.maxHeight = (h * 2.2) + 'px'; }
    });
  }
  // every equation line and answer row stays on one line inside its card (demo_strands.html fitLines)
  function fitLines(root) {
    root.querySelectorAll('.rg-frame:not(.rg-words), .rg-ans').forEach(function (el) {
      el.style.zoom = ''; el.style.flexWrap = 'nowrap';
      var par = el.parentElement;
      while (par.parentElement && getComputedStyle(par).display === 'contents') par = par.parentElement;   // .rgs-in has no box of its own
      var cs = getComputedStyle(par);
      var avail = par.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 2;
      var kids = [].slice.call(el.children);
      if (!kids.length || avail <= 0) return;
      var L = Math.min.apply(null, kids.map(function (k) { return k.offsetLeft; })), R = Math.max.apply(null, kids.map(function (k) { return k.offsetLeft + k.offsetWidth; }));
      var need = R - L;
      if (need <= avail) return;
      var z = avail / need, minZ = el.classList.contains('rg-ans') ? 0.7 : 0.55;
      if (z < minZ && (el.classList.contains('rg-ans') || el.querySelector('.rg-jb'))) {
        el.style.flexWrap = 'wrap'; el.style.rowGap = el.querySelector('.rg-cm') ? '26px' : '10px';
        z = Math.min(1, avail / Math.max.apply(null, kids.map(function (k) { return k.offsetWidth; })), Math.max(minZ, z));
      }
      el.style.zoom = z.toFixed(3);
    });
  }
  // a practice-page cell is a fixed share of the page: a problem too tall for it shrinks its answer row (demo_strands.html fitCells)
  function fitCells(root) {
    var pages = [].slice.call(root.querySelectorAll('.rg-page')).map(function (pg) { return [].slice.call(pg.querySelectorAll('.rg-pc2')); });
    var rowOf = function (c) { if (c.querySelector('.rg-side')) return null; return c.querySelector('.rg-ans') || c.querySelector('.rg-flines') || (c.querySelector('.rg-frame .rg-jb') && c.querySelector('.rg-frame .rg-jb').closest('.rg-frame')); };
    var fit = function (c) {
      kidsOf(c, ['rg-n', 'rg-stars']).concat([].slice.call(c.querySelectorAll('.rg-flines'))).forEach(function (k) {
        if (!k.matches('.rg-frame, .rg-ans')) k.style.zoom = '';   // fitLines has just reset the lines; the rest starts fresh too
      });
      var a = rowOf(c); if (!a) return 1;
      var z = +a.style.zoom || 1;
      for (var i = 0; c.scrollHeight > c.clientHeight + 1 && i < 8; i++) { z *= 0.9; a.style.zoom = z.toFixed(3); }
      return z;
    };
    // a problem and its key are twins: page k of the problems goes with page k of the keys
    var els = [].slice.call(root.querySelectorAll('.rg-page')), isKey = function (e) { return !!e.querySelector('.rg-keytag'); };
    var keys = pages.filter(function (c, k) { return isKey(els[k]); }), plain = pages.filter(function (c, k) { return !isKey(els[k]); }), pairs = [];
    (plain.length ? plain : keys).forEach(function (cells, k) { cells.forEach(function (c, i) { pairs.push([c].concat(plain.length && keys[k] && keys[k][i] ? [keys[k][i]] : [])); }); });
    pairs.forEach(function (twins) {
      var z = Math.min.apply(null, twins.map(fit));
      twins.forEach(function (t) { var a = rowOf(t); if (a) a.style.zoom = z.toFixed(3); });
      // still too tall (several lines of boxes, a tall picture): the whole problem shrinks, the same in both twins
      var zz = Math.min.apply(null, twins.map(function (t) { return shrinkAll(t, ['rg-n', 'rg-stars', 'rg-story', 'rg-prompt'], 0.4); }));
      twins.forEach(function (t) { setAll(t, zz); });
    });
  }
  // shrink every part of a box together until it fits its height (the big view's card body, a practice-page cell).
  // Each part keeps its own width fit (fitLines) as its base, so fitting again never shrinks twice.
  function kidsOf(box, skip) {
    var out = [];
    [].slice.call(box.children).forEach(function (k) {
      if (skip.some(function (c) { return k.classList.contains(c); })) return;
      if (getComputedStyle(k).display === 'contents') out = out.concat(kidsOf(k, skip)); else out.push(k);   // .rgs-in is display: contents
    });
    return out;
  }
  function setAll(box, z) { (box._kids || []).forEach(function (k) { k.style.zoom = k._z0 * z === 1 ? '' : (k._z0 * z).toFixed(3); }); }
  function shrinkAll(box, skip, minZ) {
    var kids = box._kids = kidsOf(box, skip), z = 1;
    kids.forEach(function (k) { k._z0 = +k.style.zoom || 1; });
    for (var i = 0; box.scrollHeight > box.clientHeight + 1 && z > minZ && i < 16; i++) { z *= 0.92; setAll(box, z); }
    return z;
  }
  // a word-problem cell (pageHTML, meta.wp): the whole problem shrinks together until it fits its share of the page
  function fitWP(root) {
    root.querySelectorAll('.rg-wpc').forEach(function (c) {
      var w = c.querySelector('.rg-wp'); if (!w) return;
      w.style.zoom = ''; var z = 1;
      for (var i = 0; c.scrollHeight > c.clientHeight + 1 && i < 12; i++) { z *= 0.95; w.style.zoom = z.toFixed(3); }
    });
  }
  function fitBodies(root) {
    root.querySelectorAll('.rgv .rg-body').forEach(function (b) {
      kidsOf(b, []).forEach(function (k) { if (!k.matches('.rg-frame, .rg-ans')) k.style.zoom = ''; });
      shrinkAll(b, [], 0.4);
    });
  }
  // tap (or Enter / Space) to circle an item; tap it again to clear. One circle at a time, like a pencil answer (demo.html)
  function tapCircle(el) {
    var on = !el.classList.contains('on');
    // one circle per line: a True or False table (.rg-tf) has a line per data-row
    el.parentNode.querySelectorAll('.rg-ci' + (el.dataset.row != null ? '[data-row="' + el.dataset.row + '"]' : '')).forEach(function (x) { x.classList.remove('on'); x.setAttribute('aria-pressed', 'false'); });
    if (on) { el.classList.add('on'); el.setAttribute('aria-pressed', 'true'); }
  }
  document.addEventListener('click', function (e) { var el = e.target.closest && e.target.closest('.rg-circ.tap .rg-ci, .rg-tftap .rg-ci'); if (el) tapCircle(el); });
  window.AwsajRegenView = {
    problemHTML: problemHTML, pageHTML: pageHTML,
    strand: function (t, on) { if (on !== undefined) STRAND[t] = !!on; return !!STRAND[t]; },
    fit: function (root) { root = root || document; fitPictures(root); fitLines(root); fitCells(root); fitWP(root); fitBodies(root); }
  };
})();
