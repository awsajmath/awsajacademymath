/* Elementary Math: Regenerate engine, Measurement strand, HEAVIER / LIGHTER WITHOUT A BALANCE (PK and K, L4 round 3):
 * which is heavy (light)? two pictures to circle, or a child holding one thing in each hand.
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types (params from lessons/regen/strands/heavy_params.py, read from the lesson problem's words and picture):
 *   hv_pics   two pictures side by side: "Circle the heavy one." / "Circle the light one."           PK K
 *   hv_hands  a child holding one thing in each hand, the heavy hand down: "Which is heavier?"         PK
 *
 * Tim's decisions (L4 round 3, 13 Dec; mockup l4c-heavy-mockup.png, survey.md group 3):
 *  - The answer is "circle the picture" at every level (choices style 'picture', as compare.js): PK circles the thing
 *    itself, K (and the PK spring lesson's lettered boxes) circles a letter. The key loops the right one
 *    (meta.keyPicture).
 *  - Each problem copies its lesson's own picture: look 'k' (K_Heavier_and_lighter: _yb38.pics, rounded boxes with
 *    A / B under them, the _yb38.thing drawings), 'pkab' (PK_Compare_mass_spring: _pk_a.card boxes with a circled gray
 *    letter beside each), 'pk' (PK_Compare_mass: _pk_a.side, the things side by side, no boxes); hv_hands copies
 *    _pk_b1.held (the arms, the red arrow beside the heavy hand, the _pk_a.pkpic drawings hanging from the hands).
 *  - How the answer is known: a fixed heavy-to-light list. K (Tim's list): car, melon, bucket of water, book, can,
 *    apple, crayon, clip, balloon. PK (the PK lessons' own things; real weights, 22 Dec): suitcase, melon, bucket of apples, brick, stone,
 *    book, apple, teddy, key, (an empty box), letter, leaf, feather, balloon. Pairs are only drawn far apart on the
 *    list (3 places or more: never "book or can?"). In the hands picture the heavy thing's hand is down.
 *  - The ladder lives in the pictures:
 *      Easier = two things very far apart on the list (K 5 places or more, PK 7 or more); hands: the red arrow stays;
 *      Same   = a closer pair (3 to 4 places K, 3 to 5 PK); hands: no arrow (look at the hands);
 *      Harder = mixed by the problem's own code: A big-but-light (a big balloon or an empty box drawn about twice as
 *               big as a small heavy thing: "Big or heavy? Circle the heavy one."; hands: the big light box in the
 *               hand that is UP, the small heavy stone in the hand that is down) or B 3 things, circle the heaviest
 *               (lightest) (K boxes A / B / C; hands: 3 things in a row).
 *  - The lesson's own words ("Circle the heavy one.", "Circle the light one.", "Which is heavier?", "Which is
 *    lighter?"); Harder A adds the lesson's "Big or heavy?" (PK_Compare_mass_spring We Do 3).
 *
 * Solvers (heavy_test.js) READ THE PICTURE: each thing is a <g data-obj="i" data-kind="melon"> group; the solver ranks
 * the kinds on its own copy of the list; in the hands picture it reads the two arm lines (data-arm) and which hand is
 * lower, and which thing hangs under which hand; a big-but-light pair is read from the drawn scales. Never the engine's
 * values.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('heavy.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle;
  var INK = '#222', RED = '#d62828', KEY = '#c62828', FONT = 'font-family="Andika, sans-serif"';

  function r1(x) { return Math.round(x * 10) / 10; }
  function svg(w, h, body) { return K.svgWrap(Math.ceil(w), Math.ceil(h), body, 'things to compare'); }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  // ================================================================ the lessons' own drawings (size 100)
  // OBJ.pk: _pk_a.pkpic(kind, 0, 0, 100) (PK lessons, _pk_b1.held); OBJ.k: _yb38.thing(kind, 0, 0, 100) (K boxes).
  // BOX: each drawing's box [x0, y0, x1, y1] at size 100 (measured in a browser).
  var OBJ = {
   "pk": {
    "suitcase": "<rect x=\"-12.5\" y=\"-40.0\" width=\"25.0\" height=\"15.0\" rx=\"4.0\" fill=\"none\" stroke=\"#222\" stroke-width=\"5.0\"/><rect x=\"-47.5\" y=\"-27.5\" width=\"95.0\" height=\"70.0\" rx=\"7.5\" fill=\"#c98b4a\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"-25.0\" y1=\"-27.5\" x2=\"-25.0\" y2=\"42.5\" stroke=\"#222\" stroke-width=\"2\"/><line x1=\"25.0\" y1=\"-27.5\" x2=\"25.0\" y2=\"42.5\" stroke=\"#222\" stroke-width=\"2\"/>",
    "brick": "<rect x=\"-45.0\" y=\"-22.5\" width=\"90.0\" height=\"45.0\" rx=\"3\" fill=\"#c4552d\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"-45.0\" y1=\"0\" x2=\"45.0\" y2=\"0\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/><line x1=\"0\" y1=\"-22.5\" x2=\"0\" y2=\"0\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/><line x1=\"-22.5\" y1=\"0\" x2=\"-22.5\" y2=\"22.5\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/><line x1=\"22.5\" y1=\"0\" x2=\"22.5\" y2=\"22.5\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/>",
    "stone": "<path d=\"M-42.5,10.0 Q-40.0,-25.0 -5.0,-27.5 Q37.5,-27.5 42.5,5.0 Q40.0,27.5 0,27.5 Q-42.5,30.0 -42.5,10.0 Z\" fill=\"#b8bcc2\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-20.0,-10.0 Q-5.0,-17.5 10.0,-12.5\" fill=\"none\" stroke=\"white\" stroke-width=\"2.4\"/>",
    "melon": "<ellipse cx=\"0\" cy=\"0\" rx=\"47.5\" ry=\"37.5\" fill=\"#3f9b3a\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-22.5,-36.0 Q-30.38,0 -22.5,36.0\" fill=\"none\" stroke=\"#1f6b1f\" stroke-width=\"3\"/><path d=\"M0.0,-36.0 Q0.0,0 0.0,36.0\" fill=\"none\" stroke=\"#1f6b1f\" stroke-width=\"3\"/><path d=\"M22.5,-36.0 Q30.38,0 22.5,36.0\" fill=\"none\" stroke=\"#1f6b1f\" stroke-width=\"3\"/>",
    "bucket": "<path d=\"M-30.0,-22.5 Q0,-57.5 30.0,-22.5\" fill=\"none\" stroke=\"#222\" stroke-width=\"2.4\"/><circle cx=\"-18.0\" cy=\"-27.5\" r=\"12.0\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"-18.0\" y1=\"-39.0\" x2=\"-15.5\" y2=\"-45.0\" stroke=\"#6b3f17\" stroke-width=\"2\"/><circle cx=\"0.0\" cy=\"-27.5\" r=\"12.0\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"0.0\" y1=\"-39.0\" x2=\"2.5\" y2=\"-45.0\" stroke=\"#6b3f17\" stroke-width=\"2\"/><circle cx=\"18.0\" cy=\"-27.5\" r=\"12.0\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"18.0\" y1=\"-39.0\" x2=\"20.5\" y2=\"-45.0\" stroke=\"#6b3f17\" stroke-width=\"2\"/><path d=\"M-35.0,-22.5 L35.0,-22.5 L27.5,42.5 L-27.5,42.5 Z\" fill=\"#9aa3ad\" stroke=\"#222\" stroke-width=\"1.8\"/>",
    "book": "<rect x=\"-37.5\" y=\"-45.0\" width=\"75.0\" height=\"90.0\" rx=\"4\" fill=\"#2f6fd1\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-37.5\" y=\"-45.0\" width=\"12.5\" height=\"90.0\" fill=\"#1d4f9e\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-12.5\" y=\"-25.0\" width=\"40.0\" height=\"20.0\" fill=\"white\" stroke=\"#222\" stroke-width=\"1.8\"/>",
    "teddy": "<ellipse cx=\"0\" cy=\"21.0\" rx=\"25.0\" ry=\"25.0\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"24.0\" rx=\"13.0\" ry=\"15.0\" fill=\"#e8c9a0\"/><ellipse cx=\"-26.0\" cy=\"15.0\" rx=\"8.0\" ry=\"15.0\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"26.0\" cy=\"15.0\" rx=\"8.0\" ry=\"15.0\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"-15.0\" cy=\"44.0\" rx=\"11.0\" ry=\"6.5\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"15.0\" cy=\"44.0\" rx=\"11.0\" ry=\"6.5\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"-18.0\" cy=\"-36.0\" r=\"9.0\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"18.0\" cy=\"-36.0\" r=\"9.0\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"0\" cy=\"-20.0\" r=\"21.0\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"-14\" rx=\"9.0\" ry=\"6.5\" fill=\"#e8c9a0\"/><circle cx=\"0\" cy=\"-16.5\" r=\"3.0\" fill=\"#222\"/><circle cx=\"-7.5\" cy=\"-25.0\" r=\"2.5\" fill=\"#222\"/><circle cx=\"7.5\" cy=\"-25.0\" r=\"2.5\" fill=\"#222\"/>",
    "apple": "<circle cx=\"0\" cy=\"5.0\" r=\"39.0\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"0\" y1=\"-30.0\" x2=\"5.0\" y2=\"-47.5\" stroke=\"#5a3b1a\" stroke-width=\"2.5\"/><ellipse cx=\"16.0\" cy=\"-41.0\" rx=\"12.5\" ry=\"6.0\" fill=\"#3f9b3a\"/>",
    "key": "<circle cx=\"-25.0\" cy=\"0\" r=\"20.0\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"-25.0\" cy=\"0\" r=\"7\" fill=\"white\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-6.0\" y=\"-5.0\" width=\"52.5\" height=\"10.0\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"27.5\" y=\"5.0\" width=\"7\" height=\"12.5\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"37.5\" y=\"5.0\" width=\"7\" height=\"16.0\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/>",
    "gift": "<rect x=\"-45.0\" y=\"-30.0\" width=\"75.0\" height=\"75.0\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"-45.0,-30.0 -30.0,-45.0 45.0,-45.0 30.0,-30.0\" fill=\"#fde2a5\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"30.0,-30.0 45.0,-45.0 45.0,30.0 30.0,45.0\" fill=\"#d9a85b\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-12.5\" y=\"-30.0\" width=\"10.0\" height=\"75.0\" fill=\"#d62828\"/><path d=\"M-7.5,-37.5 q-20.0,-20.0 -15.0,0 z M-7.5,-37.5 q20.0,-20.0 15.0,0 z\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/>",
    "letter": "<rect x=\"-45.0\" y=\"-27.5\" width=\"90.0\" height=\"55\" fill=\"#fbeed0\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-45.0,-27.5 L0,5.0 L45.0,-27.5\" fill=\"none\" stroke=\"#222\" stroke-width=\"2\"/>",
    "leaf": "<path d=\"M-45.0,25.0 Q-30.0,-40.0 42.5,-30.0 Q30.0,40.0 -45.0,25.0 Z\" fill=\"#3f9b3a\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-45.0,25.0 L30.0,-22.5\" stroke=\"#222\" stroke-width=\"1.6\"/>",
    "feather": "<path d=\"M-37.5,37.5 Q-30.0,-25.0 37.5,-37.5 Q25.0,27.5 -37.5,37.5 Z\" fill=\"#9fd3f0\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"-42.5\" y1=\"42.5\" x2=\"30.0\" y2=\"-30.0\" stroke=\"#222\" stroke-width=\"1.6\"/>",
    "balloon": "<ellipse cx=\"0\" cy=\"-10.0\" rx=\"30.0\" ry=\"36.0\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"0,25.0 -5.0,31.0 5.0,31.0\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M0,31.0 q7.5,10.0 0,19.0\" fill=\"none\" stroke=\"#222\" stroke-width=\"1.5\"/>"
   },
   "k": {
    "car": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><path d=\"M8 66 L14 46 L32 44 L42 30 L70 30 L82 46 L94 50 L94 70 L8 70 Z\" fill=\"#5b8fd6\" stroke=\"#222\" stroke-width=\"2.5\"/><circle cx=\"28\" cy=\"72\" r=\"10\" fill=\"#222\"/><circle cx=\"76\" cy=\"72\" r=\"10\" fill=\"#222\"/></g></svg>",
    "melon": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><ellipse cx=\"50\" cy=\"55\" rx=\"46\" ry=\"34\" fill=\"#4f9a3c\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M30 24 C22 45 22 66 30 87\" fill=\"none\" stroke=\"#2d6b22\" stroke-width=\"5\"/><path d=\"M50 24 C42 45 42 66 50 87\" fill=\"none\" stroke=\"#2d6b22\" stroke-width=\"5\"/><path d=\"M70 24 C62 45 62 66 70 87\" fill=\"none\" stroke=\"#2d6b22\" stroke-width=\"5\"/></g></svg>",
    "bucket": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><path d=\"M18 34 L82 34 L74 92 L26 92 Z\" fill=\"#5fb0e0\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M18 34 C18 4 82 4 82 34\" fill=\"none\" stroke=\"#222\" stroke-width=\"3\"/><ellipse cx=\"50\" cy=\"34\" rx=\"32\" ry=\"6\" fill=\"#bfe2f5\" stroke=\"#222\" stroke-width=\"2\"/></g></svg>",
    "book": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><rect x=\"20\" y=\"18\" width=\"62\" height=\"74\" rx=\"4\" fill=\"#5b8fd6\" stroke=\"#222\" stroke-width=\"2.5\"/><rect x=\"20\" y=\"18\" width=\"12\" height=\"74\" fill=\"#3f6fb5\" stroke=\"#222\" stroke-width=\"2.5\"/><rect x=\"42\" y=\"34\" width=\"30\" height=\"12\" fill=\"white\"/></g></svg>",
    "can": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><rect x=\"30\" y=\"22\" width=\"40\" height=\"66\" rx=\"6\" fill=\"#e04b3c\" stroke=\"#222\" stroke-width=\"2.5\"/><ellipse cx=\"50\" cy=\"24\" rx=\"20\" ry=\"5\" fill=\"#c9d3de\" stroke=\"#222\" stroke-width=\"2\"/><rect x=\"30\" y=\"44\" width=\"40\" height=\"18\" fill=\"white\"/></g></svg>",
    "apple": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><circle cx=\"40\" cy=\"58\" r=\"30\" fill=\"#e04b3c\" stroke=\"#222\" stroke-width=\"2.5\"/><circle cx=\"60\" cy=\"58\" r=\"30\" fill=\"#e04b3c\" stroke=\"#222\" stroke-width=\"2.5\"/><ellipse cx=\"50\" cy=\"58\" rx=\"26\" ry=\"28\" fill=\"#e04b3c\"/><path d=\"M50 30 L54 14\" stroke=\"#6b4a2b\" stroke-width=\"4\"/><path d=\"M54 20 C66 10 76 16 78 20 C68 26 60 24 54 20 Z\" fill=\"#5fae4a\" stroke=\"#222\" stroke-width=\"1.5\"/></g></svg>",
    "crayon": "<rect x=\"-9.0\" y=\"-78.8\" width=\"18.0\" height=\"54.0\" rx=\"2.2\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/><rect x=\"-9.0\" y=\"-69.8\" width=\"18.0\" height=\"32.4\" fill=\"#e88989\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/><rect x=\"-9.0\" y=\"-66.6\" width=\"18.0\" height=\"3.6\" fill=\"#9a1d1d\"/><rect x=\"-9.0\" y=\"-44.1\" width=\"18.0\" height=\"3.6\" fill=\"#9a1d1d\"/><path d=\"M-5.4,-54.0 q2.7,-3.6 5.4,0 t5.4,0\" fill=\"none\" stroke=\"#9a1d1d\" stroke-width=\"1.8\"/><polygon points=\"-9.0,-24.8 9.0,-24.8 2.9,-5.4 -2.9,-5.4\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/>",
    "clip": "<svg x=\"-50.0\" y=\"-92.0\" width=\"100.0\" height=\"100.0\" viewBox=\"0 0 100.0 100.0\"><g transform=\"scale(1)\"><path d=\"M35 80 L35 28 C35 14 60 14 60 28 L60 72 C60 82 45 82 45 72 L45 34\" fill=\"none\" stroke=\"#6d7b88\" stroke-width=\"5\" stroke-linecap=\"round\"/></g></svg>",
    "balloon": "<ellipse cx=\"0\" cy=\"-54.0\" rx=\"27.0\" ry=\"32.4\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"0,-22.5 -4.5,-17.1 4.5,-17.1\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M0,-17.1 q6.75,9.0 0,17.1\" fill=\"none\" stroke=\"#222\" stroke-width=\"1.5\"/>"
   }
  };
  var BOX = {"pk": {"suitcase": [-47.5, -40, 47.5, 42.5],
     "brick": [-45, -22.5, 45, 22.5],
     "stone": [-42.5, -27.5, 42.5, 27.8],
     "melon": [-47.5, -37.5, 47.5, 37.5],
     "bucket": [-35, -45, 35, 42.5],
     "book": [-37.5, -45, 37.5, 45],
     "teddy": [-34, -45, 34, 50.5],
     "apple": [-39, -47.5, 39, 44],
     "key": [-45, -20, 46.5, 21],
     "gift": [-45, -47.5, 45, 45],
     "letter": [-45, -27.5, 45, 27.5],
     "leaf": [-45, -31.3, 42.5, 27.6],
     "feather": [-42.5, -37.5, 37.5, 42.5],
     "balloon": [-30, -46, 30, 50]}, "k": {"car": [-42, -62, 44, -10],
     "melon": [-46, -71, 46, -3],
     "bucket": [-32, -80.5, 32, 0],
     "book": [-30, -74, 32, 0],
     "can": [-20, -73, 20, -4],
     "apple": [-40, -78, 40, -4],
     "crayon": [-9, -78.8, 9, -5.4],
     "clip": [-15, -74.5, 10, -12],
     "balloon": [-27, -86.4, 27, 0]}};
  // the heavy-to-light lists (rank 0 is the heaviest). 'gift' (a box: full or empty?) is not used in a problem
  var LIST = {
    k: ['car', 'melon', 'bucket', 'book', 'can', 'apple', 'crayon', 'clip', 'balloon'],
    pk: ['suitcase', 'melon', 'bucket', 'brick', 'stone', 'book', 'apple', 'teddy', 'key', 'gift', 'letter', 'leaf', 'feather', 'balloon']
  };
  var EASY = { k: 5, pk: 7 }, NEAR = { k: [3, 4], pk: [3, 5] };
  // Harder A: a big light thing beside a small heavy thing
  var TRAP = { k: { big: ['balloon'], small: ['can', 'apple', 'book'] }, pk: { big: ['balloon'], small: ['stone', 'brick'] } };
  var NAME = { k: { bucket: 'bucket of water' }, pk: { bucket: 'bucket of apples', gift: 'big box' } };
  function rank(L, kind) { return LIST[L].indexOf(kind); }
  function nameOf(L, kind) { return 'the ' + (NAME[L][kind] || kind); }
  function pool(L) { return LIST[L].filter(function (k) { return k !== 'gift'; }); }

  // an object of size s (about s wide) whose box center sits at (cx, cy)
  function place(L, kind, cx, cy, s, i) {
    var b = BOX[L][kind], k = s / 100, mx = (b[0] + b[2]) / 2, my = (b[1] + b[3]) / 2;
    return '<g data-obj="' + i + '" data-kind="' + kind + '" data-lib="' + L + '" transform="translate(' + r1(cx - mx * k) + ',' + r1(cy - my * k) + ') scale(' + (Math.round(k * 1000) / 1000) + ')">' + OBJ[L][kind] + '</g>';
  }
  function boxOf(L, kind, cx, cy, s) { var b = BOX[L][kind], k = s / 100, mx = (b[0] + b[2]) / 2, my = (b[1] + b[3]) / 2; return [cx + (b[0] - mx) * k, cy + (b[1] - my) * k, cx + (b[2] - mx) * k, cy + (b[3] - my) * k]; }
  function txt(x, y, s, fs, fill) { return '<text x="' + r1(x) + '" y="' + r1(y) + '" ' + FONT + ' font-size="' + fs + '" font-weight="700" fill="' + (fill || INK) + '" text-anchor="middle">' + s + '</text>'; }

  // the key: a loose red loop round the right picture
  function loop(b, W, H) {
    var x0 = Math.max(2, b[0] - 8), y0 = Math.max(2, b[1] - 8), x1 = Math.min(W - 2, b[2] + 8), y1 = Math.min(H - 2, b[3] + 8);
    return '<rect data-key="1" x="' + r1(x0) + '" y="' + r1(y0) + '" width="' + r1(x1 - x0) + '" height="' + r1(y1 - y0) + '" rx="' + r1(Math.min(24, (y1 - y0) / 2, (x1 - x0) / 2)) + '" fill="none" stroke="' + KEY + '" stroke-width="4"/>';
  }
  // (the K drawings hold nested <svg>s: the loop goes before the last </svg>)
  function withKey(pic, box) { var m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(pic), j = pic.lastIndexOf('</svg>'); return pic.slice(0, j) + loop(box, +m[1], +m[2]) + pic.slice(j); }

  // ================================================================ the three looks of two (three) pictures
  // items: [{ kind, sz }] (sz: 1 = the usual size; Harder A draws one big and one small)
  function rowPic(items, look) {
    var L = look === 'k' ? 'k' : 'pk', body = '', boxes = [], W, H;
    if (look === 'k') {
      // _yb38.pics: s 110, rounded boxes s + 20 wide, gap 40, a letter under each (font 28)
      var s = 110, B = s + 20, x = 4;
      items.forEach(function (it, i) {
        body += '<rect x="' + x + '" y="4" width="' + B + '" height="' + B + '" rx="16" fill="white" stroke="#888" stroke-width="2"/>';
        body += place(L, it.kind, x + B / 2, 4 + B / 2, s * 0.9 * it.sz, i);
        body += txt(x + B / 2, s + 24 + 28 + 6, 'ABC'[i], 28);
        boxes.push([x, 4, x + B, 4 + B]);
        x += B + 40;
      });
      W = x - 40 + 4; H = s + 30 + 40;
    } else if (look === 'pkab') {
      // _pk_a.card in a row with a circled gray letter beside each (PK_Compare_mass_spring): box 134, letter r 21.4
      var bx = 0, cb = 134;
      items.forEach(function (it, i) {
        body += '<circle data-letter="' + 'ABC'[i] + '" cx="' + r1(bx + 24.4) + '" cy="67" r="21.4" fill="white" stroke="#333" stroke-width="2.4"/>' + txt(bx + 24.4, 75.2, 'ABC'[i], 22.5, '#8a94a0');
        var x0 = bx + 56.9;
        body += '<rect x="' + r1(x0 + 3) + '" y="3" width="128" height="128" rx="14" fill="#fffffe" stroke="#777" stroke-width="2.4"/>';
        body += place(L, it.kind, x0 + cb / 2, cb / 2, 96 * it.sz, i);
        boxes.push([x0 + 3, 3, x0 + 131, 131]);
        bx += 56.9 + cb + 40;
      });
      W = bx - 40; H = cb;
    } else {
      // _pk_a.side: the things side by side, no boxes (about 120 wide, gap 60)
      var slot = 150, x2 = 6;
      var tall = Math.max.apply(null, items.map(function (it) { var b = BOX.pk[it.kind]; return (b[3] - b[1]) * 1.2 * it.sz; }));
      H = Math.max(140, tall + 20);
      items.forEach(function (it, i) {
        var s2 = 120 * it.sz, wd = Math.max(slot, (BOX.pk[it.kind][2] - BOX.pk[it.kind][0]) * s2 / 100 + 20);
        body += place(L, it.kind, x2 + wd / 2, H / 2, s2, i);
        boxes.push(boxOf(L, it.kind, x2 + wd / 2, H / 2, s2));
        x2 += wd + 50;
      });
      W = x2 - 50 + 6;
    }
    return { pic: svg(W, H, body), boxes: boxes };
  }

  // ================================================================ the child holding two things (_pk_b1.held)
  var SKIN = ['#f2c9a0', '#c68a5a', '#8d5a3b'];
  function line(x1, y1, x2, y2, col, w, extra) { return '<line x1="' + r1(x1) + '" y1="' + r1(y1) + '" x2="' + r1(x2) + '" y2="' + r1(y2) + '" stroke="' + col + '" stroke-width="' + w + '" stroke-linecap="round"' + (extra || '') + '/>'; }
  // left, right: { kind, sz }; heavy 'left' | 'right'; arrow: the red arrow beside the heavy hand
  function heldPic(left, right, heavy, arrow, skin) {
    var s = 110, W = s * 4.2, cx = W / 2, top = 8, hr = s * 0.32, hy = top + hr, sy = hy + hr + s * 0.12, drop = s * 0.42;
    var ly = sy + (heavy === 'left' ? drop : -s * 0.05), ry = sy + (heavy === 'right' ? drop : -s * 0.05), lx = cx - s * 1.25, rx = cx + s * 1.25;
    var sk = SKIN[skin % 3], aw = s * 0.16, b = '';
    b += line(cx - s * 0.3, sy + 8, lx, ly, INK, r1(aw + 3)) + line(cx - s * 0.3, sy + 8, lx, ly, sk, r1(aw), ' data-arm="left"');
    b += line(cx + s * 0.3, sy + 8, rx, ry, INK, r1(aw + 3)) + line(cx + s * 0.3, sy + 8, rx, ry, sk, r1(aw), ' data-arm="right"');
    b += '<rect x="' + r1(cx - s * 0.22) + '" y="' + r1(sy + s * 0.9) + '" width="' + r1(s * 0.16) + '" height="' + r1(s * 0.55) + '" fill="#3b3f46" stroke="#222" stroke-width="1.8"/>';
    b += '<rect x="' + r1(cx + s * 0.06) + '" y="' + r1(sy + s * 0.9) + '" width="' + r1(s * 0.16) + '" height="' + r1(s * 0.55) + '" fill="#3b3f46" stroke="#222" stroke-width="1.8"/>';
    b += '<path d="M' + r1(cx - s * 0.36) + ',' + r1(sy) + ' L' + r1(cx + s * 0.36) + ',' + r1(sy) + ' L' + r1(cx + s * 0.3) + ',' + r1(sy + s * 0.95) + ' L' + r1(cx - s * 0.3) + ',' + r1(sy + s * 0.95) + ' Z" fill="#2f6fd1" stroke="#222" stroke-width="1.8"/>';
    b += '<circle cx="' + r1(cx) + '" cy="' + r1(hy) + '" r="' + r1(hr) + '" fill="' + sk + '" stroke="#222" stroke-width="1.8"/>';
    b += '<path d="M' + r1(cx - hr) + ',' + r1(hy - hr * 0.1) + ' Q' + r1(cx - hr * 0.9) + ',' + r1(hy - hr * 1.25) + ' ' + r1(cx) + ',' + r1(hy - hr) + ' Q' + r1(cx + hr * 0.9) + ',' + r1(hy - hr * 1.25) + ' ' + r1(cx + hr) + ',' + r1(hy - hr * 0.1) +
      ' Q' + r1(cx + hr * 0.6) + ',' + r1(hy - hr * 0.6) + ' ' + r1(cx) + ',' + r1(hy - hr * 0.62) + ' Q' + r1(cx - hr * 0.6) + ',' + r1(hy - hr * 0.6) + ' ' + r1(cx - hr) + ',' + r1(hy - hr * 0.1) + ' Z" fill="#2a1d14"/>';
    b += '<circle cx="' + r1(cx - hr * 0.36) + '" cy="' + r1(hy + hr * 0.05) + '" r="' + r1(hr * 0.1) + '" fill="#222"/><circle cx="' + r1(cx + hr * 0.36) + '" cy="' + r1(hy + hr * 0.05) + '" r="' + r1(hr * 0.1) + '" fill="#222"/>';
    b += '<path d="M' + r1(cx - hr * 0.35) + ',' + r1(hy + hr * 0.45) + ' Q' + r1(cx) + ',' + r1(hy + hr * 0.7) + ' ' + r1(cx + hr * 0.35) + ',' + r1(hy + hr * 0.45) + '" fill="none" stroke="#222" stroke-width="2"/>';
    // the things hang under (and cover) the hands that hold them
    var boxes = [], H = 0;
    [[lx, ly, left], [rx, ry, right]].forEach(function (h, i) {
      var sz = s * 0.95 * h[2].sz, bb = BOX.pk[h[2].kind], k = sz / 100, cy = h[1] + s * 0.42;
      // a big thing hangs a little lower, so the hand still holds its top
      if (h[2].sz > 1) cy = h[1] + (bb[3] - bb[1]) * k / 2 - s * 0.12;
      b += place('pk', h[2].kind, h[0], cy, sz, i);
      var bx = boxOf('pk', h[2].kind, h[0], cy, sz);
      boxes.push(bx); H = Math.max(H, bx[3]);
    });
    if (arrow) {
      var ax = heavy === 'left' ? lx - s * 0.72 : rx + s * 0.72, ay = (heavy === 'left' ? ly : ry) + s * 0.05;
      b += '<g data-arrow="1">' + line(ax, ay, ax, ay + s * 0.55, RED, 5) + '<polygon points="' + r1(ax - 11) + ',' + r1(ay + s * 0.5) + ' ' + r1(ax + 11) + ',' + r1(ay + s * 0.5) + ' ' + r1(ax) + ',' + r1(ay + s * 0.72) + '" fill="' + RED + '"/></g>';
    }
    H = Math.max(H + 8, Math.max(ly, ry) + s * 0.95 + 8, sy + s * 1.5 + 6);
    return { pic: svg(W, H, b), boxes: boxes };
  }

  // ================================================================ the ladder
  // af names the rung (as compare.js): a lesson problem's params carry af 'small' (heavy_params.py), so the size-key
  // tier search keeps the lesson's rung; the ladder audit skips af (ladder.js SKIP)
  function tiers() { return [{ lv: 0, af: 'big', simple: 1 }, { lv: 1, af: 'small', simple: 1 }, { lv: 2, af: 'hard', simple: 1 }]; }
  function pairOf(r, L, lv) {
    var P = pool(L), out = [];
    for (var i = 0; i < P.length; i++) for (var j = i + 1; j < P.length; j++) {
      var g = rank(L, P[j]) - rank(L, P[i]);
      if (!close([P[i], P[j]]) && (lv === 0 ? g >= EASY[L] : g >= NEAR[L][0] && g <= NEAR[L][1])) out.push([P[i], P[j]]);
    }
    return pick(r, out);      // [heavier, lighter]
  }
  // 3 things: the one asked for is 3 places or more from the next one, the other two 2 places or more apart
  // a stone and a teddy can weigh the same in real life: never in one problem
  function close(a) { return a.indexOf('stone') >= 0 && a.indexOf('teddy') >= 0; }
  function threeOf(r, L, light) {
    var P = pool(L), out = [];
    for (var i = 0; i < P.length; i++) for (var j = i + 1; j < P.length; j++) for (var k = j + 1; k < P.length; k++) {
      var a = rank(L, P[i]), b = rank(L, P[j]), c = rank(L, P[k]);
      if (light ? c - b >= 3 && b - a >= 2 : b - a >= 3 && c - b >= 2) if (!close([P[i], P[j], P[k]])) out.push([P[i], P[j], P[k]]);
    }
    return pick(r, out);
  }
  function harderKind(r) { return r() < 0.5 ? 'trap' : 'three'; }
  function itemsFor(r, L, lv, light) {
    var k3 = lv === 2 ? harderKind(r) : 'two', its;
    if (k3 === 'trap') {
      var T = TRAP[L], big = pick(r, T.big), small = pick(r, T.small);
      its = [{ kind: big, sz: L === 'k' ? 1.2 : 1.3 }, { kind: small, sz: 0.55 }];
    } else if (k3 === 'three') its = threeOf(r, L, light).map(function (k) { return { kind: k, sz: 1 }; });
    else its = pairOf(r, L, lv).map(function (k) { return { kind: k, sz: 1 }; });
    return { k3: k3, items: shuffle(r, its) };
  }

  // the right one and the mistake behind each wrong one
  function rightOf(L, items, light) {
    var rs = items.map(function (it) { return rank(L, it.kind); }), best = light ? Math.max.apply(null, rs) : Math.min.apply(null, rs);
    return rs.indexOf(best);
  }
  var SIDE2 = ['left', 'right'], SIDE3 = ['left', 'middle', 'right'];
  function finish(o) {
    var why = o.items.map(function (x, i) { return i === o.right ? '' : o.why[i]; }), ans = o.items[o.right];
    o.steps.push({ text: 'Circle it.', change: ans, say: cap(o.names[o.right]) + ' is ' + o.sayEnd + '.' });
    return { prompt: o.prompt, picture: o.pic.pic, steps: o.steps, ans: [ans], choices: { style: 'picture', items: o.items, right: o.right, why: why },
      mistake: '', meta: { keyPicture: withKey(o.pic.pic, o.pic.boxes[o.right]), kind: o.k3 } };
  }
  function whyOf(L, items, right, light, k3) {
    return items.map(function (it, i) {
      if (i === right) return '';
      if (k3 === 'trap') return light ? 'it is small, but heavy' : 'it is bigger, but light';
      var rs = items.map(function (x) { return rank(L, x.kind); }), r0 = rank(L, it.kind);
      if (items.length === 3 && r0 !== (light ? Math.min : Math.max).apply(null, rs)) return light ? 'lighter than ' + nameOf(L, items[rs.indexOf(Math.min.apply(null, rs))].kind) + ', but not the lightest' : 'heavier than ' + nameOf(L, items[rs.indexOf(Math.max.apply(null, rs))].kind) + ', but not the heaviest';
      return light ? nameOf(L, it.kind) + ' is heavy' : nameOf(L, it.kind) + ' is light';
    });
  }

  // ---------------------------------------------------------------- hv_pics
  function picsPick(r, t, P) {
    var look = P.look === 'k' || P.look === 'pkab' ? P.look : 'pk', L = look === 'k' ? 'k' : 'pk', light = P.ask === 'light';
    var x = itemsFor(r, L, t.lv, light);
    return { look: look, ask: light ? 'light' : 'heavy', k3: x.k3, items: x.items };
  }
  function picsBuild(v) {
    var L = v.look === 'k' ? 'k' : 'pk', light = v.ask === 'light', n = v.items.length, pic = rowPic(v.items, v.look);
    var right = rightOf(L, v.items, light), letters = v.look !== 'pk';
    var names = v.items.map(function (it) { return nameOf(L, it.kind); });
    var items = v.items.map(function (it, i) { return letters ? 'ABC'[i] : names[i] + ' (' + (n === 3 ? SIDE3 : SIDE2)[i] + ')'; });
    var word = n === 3 ? (light ? 'lightest' : 'heaviest') : light ? 'light' : 'heavy';
    var prompt = 'Circle the ' + word + ' one.';
    if (v.k3 === 'trap') prompt = 'Big or heavy? ' + prompt;
    var steps = [{ text: 'Look at each thing.', change: names.map(function (nm, i) { return letters ? 'ABC'[i] + ': ' + nm : nm; }).join(', ') + '.', say: 'Think: is it heavy to carry, or light?' }];
    if (v.k3 === 'trap') steps.push({ text: 'Do not look at the size.', change: cap(names[right]) + ' is ' + (light ? 'big, but light.' : 'small, but heavy.'), say: 'Big is not always heavy. A balloon is big and light.' });
    else steps.push({ text: 'Find the ' + word + ' one.', change: cap(names[right]) + ' is ' + (n === 3 ? 'the ' : '') + word + '.', say: light ? 'Which one would feel light in your hand?' : 'Which one would pull your hand down?' });
    return finish({ items: items, names: names, right: right, why: whyOf(L, v.items, right, light, v.k3), steps: steps, prompt: prompt, pic: pic, k3: v.k3,
      sayEnd: n === 3 ? 'the ' + word : word });
  }

  // ---------------------------------------------------------------- hv_hands
  function handsPick(r, t, P) {
    var light = P.ask === 'lighter', x = itemsFor(r, 'pk', t.lv, light);
    return { ask: light ? 'lighter' : 'heavier', k3: x.k3, items: x.items, arrow: t.lv === 0, skin: ri(r, 0, 2) };
  }
  function handsBuild(v) {
    var light = v.ask === 'lighter', n = v.items.length, right = rightOf('pk', v.items, light), pic, names = v.items.map(function (it) { return nameOf('pk', it.kind); });
    var heavy = rank('pk', v.items[0].kind) < rank('pk', v.items[1] ? v.items[1].kind : '') ? 'left' : 'right';
    if (n === 2) pic = heldPic(v.items[0], v.items[1], heavy, v.arrow, v.skin || 0);
    else pic = rowPic(v.items, 'pk');
    var items = names.map(function (nm, i) { return nm + ' (' + (n === 3 ? SIDE3 : SIDE2)[i] + ')'; });
    var prompt = n === 3 ? (light ? 'Circle the lightest.' : 'Circle the heaviest.') : light ? 'Which is lighter?' : 'Which is heavier?';
    if (v.k3 === 'trap') prompt = 'Big or heavy? ' + prompt;
    var steps = [];
    if (n === 3) {
      steps.push({ text: 'Look at each thing.', change: names.join(', ') + '.', say: 'Think: is it heavy to carry, or light?' });
      steps.push({ text: 'Find the ' + (light ? 'lightest' : 'heaviest') + ' one.', change: cap(names[right]) + ' is the ' + (light ? 'lightest' : 'heaviest') + '.', say: light ? 'Which one would feel lightest in your hand?' : 'Which one would pull your hand down the most?' });
    } else {
      steps.push({ text: 'Look at the hands.', change: 'The ' + heavy + ' hand is down.', say: v.arrow ? 'The red arrow shows the hand going down.' : 'The heavy thing pulls its hand down.' });
      if (v.k3 === 'trap') steps.push({ text: 'Do not look at the size.', change: 'The big ' + (NAME.pk[v.items[heavy === 'left' ? 1 : 0].kind] || v.items[heavy === 'left' ? 1 : 0].kind).replace(/^big /, '') + ' is light: its hand is up.', say: 'Big is not always heavy.' });
      steps.push({ text: light ? 'Find the hand that is up.' : 'Find the hand that is down.', change: cap(names[right]) + ' is ' + (light ? 'lighter' : 'heavier') + '.', say: light ? 'The light thing does not pull its hand down.' : 'It pulls the hand down: it is heavier.' });
    }
    var why = v.items.map(function (it, i) {
      if (i === right) return '';
      if (n === 3) return whyOf('pk', v.items, right, light, 'three')[i];
      if (v.k3 === 'trap') return light ? 'it is small, but heavy: its hand is down' : 'it is bigger, but light: its hand is up';
      return light ? 'heavier: its hand is down' : 'lighter: its hand is up';
    });
    return finish({ items: items, names: names, right: right, why: why, steps: steps, prompt: prompt, pic: pic, k3: v.k3,
      sayEnd: n === 3 ? 'the ' + (light ? 'lightest' : 'heaviest') : light ? 'lighter' : 'heavier' });
  }

  var D = {};
  D.hv_pics = {
    label: 'Heavy or light (no balance): Circle the heavy one.', grades: ['PK', 'K'], defaults: { PK: 1, K: 1 }, tiers: tiers,
    pick: picsPick, build: picsBuild,
    demo: [{ label: 'K Circle the heavy one. (melon, clip)', params: { grade: 'K', look: 'k', ask: 'heavy', tier: 1, af: 'small' },
      values: { look: 'k', ask: 'heavy', k3: 'two', items: [{ kind: 'melon', sz: 1 }, { kind: 'clip', sz: 1 }] },
      src: 'K_Heavier_and_lighter, Check 1: Circle the heavy one. A melon, B clip (A)' },
    { label: 'PK Circle the heavy one. (suitcase, feather)', params: { grade: 'PK', look: 'pk', ask: 'heavy', tier: 1, af: 'small' },
      values: { look: 'pk', ask: 'heavy', k3: 'two', items: [{ kind: 'suitcase', sz: 1 }, { kind: 'feather', sz: 1 }] },
      src: 'PK_Compare_mass, Check 2: Circle the heavy one. (the suitcase)' },
    { label: 'PK Circle the heavy one. (A feather, B brick)', params: { grade: 'PK', look: 'pkab', ask: 'heavy', tier: 1, af: 'small' },
      values: { look: 'pkab', ask: 'heavy', k3: 'two', items: [{ kind: 'feather', sz: 1 }, { kind: 'brick', sz: 1 }] },
      src: 'PK_Compare_mass_spring, Check 1: Circle the heavy one. A feather, B brick (B)' }]
  };
  D.hv_hands = {
    label: 'Heavier or lighter in the hands: Which is heavier?', grades: ['PK'], defaults: { PK: 1 }, tiers: tiers,
    pick: handsPick, build: handsBuild,
    demo: [{ label: 'PK Which is heavier? (bucket of apples, teddy)', params: { grade: 'PK', ask: 'heavier', tier: 1, af: 'small' },
      values: { ask: 'heavier', k3: 'two', items: [{ kind: 'bucket', sz: 1 }, { kind: 'teddy', sz: 1 }], arrow: true, skin: 0 },
      src: 'PK_Compare_mass, I Do 1: Which is heavier? (the bucket of apples: its hand is down)' }]
  };
  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'heavy', strandId: 'measurement', types: Object.keys(D), defs: D, util: { LIST: LIST } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.heavy = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
