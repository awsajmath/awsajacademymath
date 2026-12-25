/* Elementary Math: Regenerate engine, Measurement strand, BALANCES (mass, L4 round 2): "which is heavier / lighter?" on
 * a balance, and "how many cubes balance?".
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types (params from lessons/regen/strands/balance_params.py, read from the lesson problem's words and picture):
 *   bal_heavy  which is heavier (lighter)? one balance, its heavier side down                      PK to G1
 *              ("Circle the heavier one.", "Find the lighter object.", "The car is heavier / lighter than the ball.")
 *   bal_count  how many cubes balance the object? a level balance: "Count the cubes." [] cubes      PK to G1
 *
 * Tim's decisions (L4 round 2, 12 Dec; mockup l4b-balance-mockup.png, row B):
 *  - Each problem COPIES ITS LESSON'S OWN BALANCE: style 'pka' (PK_Compare_mass: _pk_a.balance), 'pkb' (PK spring
 *    lessons: _pk_b3.scale, cube towers), 'k' (K and G1: _yb38.balance with the objects resting in the pans, as
 *    _k_picfix.kbalance), 'plank' (K_Compare_mass: _yb52.cube_scale, a level plank, an object against a cube tower and
 *    "N cubes" under it). The objects are the lessons' own drawings (_pk_a.pkpic for PK, _yb38.thing for K and G1),
 *    copied below as SVG snippets with their boxes at size 100.
 *  - Pictures are honest: the heavier side is down; a level balance only when the two sides are the same mass.
 *    Every pair differs by at least 2 steps on the weight list below (no near ties: a melon beats an apple, a key
 *    beats a balloon).
 *  - bal_heavy climbs the answer ladder (form tiers 'abc', 'word', 'line'):
 *      Easier = one balance and A/B/C choices in the lesson's own words ("Circle the heavier one."); the wrong choices
 *               are real mistakes: the high side, and "the same" although the balance tips;
 *      Same   = one balance, circle the word in a printed sentence ("The melon is heavier / lighter than the apple.");
 *      Harder = TWO balances to link (melon beats apple on A, apple beats clip on B): "Which is the heaviest? Write it."
 *               on a writing line whose key lists every right way ("melon", "the melon", "The melon is the heaviest.").
 *    The plank style (no tipping: the cube numbers say which is heavier) shows A and B planks, and Harder shows three
 *    planks A, B and C (the lesson's own "order from lightest to heaviest" picture).
 *  - bal_count keeps the number ladder: fewer cubes (Easier), more cubes (Harder), number boxes ("[] cubes", "The book
 *    balances [] cubes."); the PK "Count the cubes. Circle the number." circles one of 3 numbers at every level.
 *
 * Solvers (balance_test.js) READ THE PICTURE: the beam's two ends (which side is lower), the objects on each pan
 * (data-obj), the red cubes in each pan or tower, the "N cubes" labels; never the engine's values.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('balance.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle;
  var INK = '#222', RED = '#d62828', CUBE = '#e04f4f', KS = 'stroke="#222" stroke-width="1.8"', FONT = 'font-family="Andika, sans-serif"';

  function r1(x) { return Math.round(x * 10) / 10; }
  function svg(w, h, body, label) { return K.svgWrap(Math.ceil(w), Math.ceil(h), body, label); }
  function txt(x, y, s, fs, extra) { return '<text x="' + r1(x) + '" y="' + r1(y) + '" ' + FONT + ' font-size="' + fs + '" font-weight="700" fill="' + INK + '" text-anchor="middle"' + (extra || '') + '>' + s + '</text>'; }

  // ================================================================ the lessons' own objects (size 100)
  // OBJ.pk: _pk_a.pkpic(kind, 0, 0, 100) (centered on 0, 0); OBJ.k: _yb38.thing(kind, 0, 0, 100) (standing on y = 0).
  // BOX: each drawing's box [x0, y0, x1, y1] at size 100 (measured in a browser).
  var OBJ = {
    "pk": {
      "melon": "<ellipse cx=\"0\" cy=\"0\" rx=\"47.5\" ry=\"37.5\" fill=\"#3f9b3a\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-22.5,-36 Q-30.4,0 -22.5,36\" fill=\"none\" stroke=\"#1f6b1f\" stroke-width=\"3\"/><path d=\"M0,-36 Q0,0 0,36\" fill=\"none\" stroke=\"#1f6b1f\" stroke-width=\"3\"/><path d=\"M22.5,-36 Q30.4,0 22.5,36\" fill=\"none\" stroke=\"#1f6b1f\" stroke-width=\"3\"/>",
      "bucket": "<path d=\"M-30,-25 Q0,-55 30,-25\" fill=\"none\" stroke=\"#222\" stroke-width=\"2.4\"/><path d=\"M-35,-25 L35,-25 L27.5,42.5 L-27.5,42.5 Z\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "book": "<rect x=\"-37.5\" y=\"-45\" width=\"75\" height=\"90\" rx=\"4\" fill=\"#2f6fd1\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-37.5\" y=\"-45\" width=\"12.5\" height=\"90\" fill=\"#1d4f9e\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-12.5\" y=\"-25\" width=\"40\" height=\"20\" fill=\"white\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "car": "<rect x=\"-25\" y=\"-30\" width=\"50\" height=\"25\" rx=\"7.5\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-47.5\" y=\"-7.5\" width=\"95\" height=\"30\" rx=\"7.5\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"-25\" cy=\"25\" r=\"12.5\" fill=\"#333\"/><circle cx=\"25\" cy=\"25\" r=\"12.5\" fill=\"#333\"/>",
      "bottle": "<path d=\"M-6,-47.5 L6,-47.5 L6,-35 Q21,-30 21,-15 L21,45 Q21,49 17,49 L-17,49 Q-21,49 -21,45 L-21,-15 Q-21,-30 -6,-35 Z\" fill=\"#bfe3f7\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-7\" y=\"-50\" width=\"14\" height=\"7\" fill=\"#2f6fd1\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-21\" y=\"0\" width=\"42\" height=\"17.5\" fill=\"white\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "apple": "<circle cx=\"0\" cy=\"5\" r=\"39\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"0\" y1=\"-30\" x2=\"5\" y2=\"-47.5\" stroke=\"#5a3b1a\" stroke-width=\"2.5\"/><ellipse cx=\"16\" cy=\"-41\" rx=\"12.5\" ry=\"6\" fill=\"#3f9b3a\"/>",
      "ball": "<circle cx=\"0\" cy=\"0\" r=\"40\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-40,0 Q0,-25 40,0\" fill=\"none\" stroke=\"#222\" stroke-width=\"1.5\"/>",
      "pencil": "<rect x=\"-10.5\" y=\"-22.5\" width=\"21\" height=\"62.5\" fill=\"#2f6fd1\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-10.5\" y=\"40\" width=\"21\" height=\"10\" fill=\"#f4a6b8\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"-10.5,-22.5 0,-50 10.5,-22.5\" fill=\"#f3d9b1\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"-3.6,-41 0,-50 3.6,-41\" fill=\"#222\"/>",
      "spoon": "<ellipse cx=\"0\" cy=\"-27.5\" rx=\"15\" ry=\"21\" fill=\"#c9ccd1\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-4\" y=\"-7.5\" width=\"8\" height=\"55\" rx=\"4\" fill=\"#c9ccd1\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "feather": "<path d=\"M-37.5,37.5 Q-30,-25 37.5,-37.5 Q25,27.5 -37.5,37.5 Z\" fill=\"#9fd3f0\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"-42.5\" y1=\"42.5\" x2=\"30\" y2=\"-30\" stroke=\"#222\" stroke-width=\"1.6\"/>",
      "balloon": "<ellipse cx=\"0\" cy=\"-10\" rx=\"30\" ry=\"36\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"0,25 -5,31 5,31\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M0,31 q7.5,10 0,19\" fill=\"none\" stroke=\"#222\" stroke-width=\"1.5\"/>",
      "teddy": "<ellipse cx=\"0\" cy=\"21\" rx=\"25\" ry=\"25\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"24\" rx=\"13\" ry=\"15\" fill=\"#e8c9a0\"/><ellipse cx=\"-26\" cy=\"15\" rx=\"8\" ry=\"15\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"26\" cy=\"15\" rx=\"8\" ry=\"15\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"-15\" cy=\"44\" rx=\"11\" ry=\"6.5\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"15\" cy=\"44\" rx=\"11\" ry=\"6.5\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"-18\" cy=\"-36\" r=\"9\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"18\" cy=\"-36\" r=\"9\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"0\" cy=\"-20\" r=\"21\" fill=\"#b0743c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"-14\" rx=\"9\" ry=\"6.5\" fill=\"#e8c9a0\"/><circle cx=\"0\" cy=\"-16.5\" r=\"3\" fill=\"#222\"/><circle cx=\"-7.5\" cy=\"-25\" r=\"2.5\" fill=\"#222\"/><circle cx=\"7.5\" cy=\"-25\" r=\"2.5\" fill=\"#222\"/>",
      "brick": "<rect x=\"-45\" y=\"-22.5\" width=\"90\" height=\"45\" rx=\"3\" fill=\"#c4552d\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"-45\" y1=\"0\" x2=\"45\" y2=\"0\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/><line x1=\"0\" y1=\"-22.5\" x2=\"0\" y2=\"0\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/><line x1=\"-22.5\" y1=\"0\" x2=\"-22.5\" y2=\"22.5\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/><line x1=\"22.5\" y1=\"0\" x2=\"22.5\" y2=\"22.5\" stroke=\"#7a2e14\" stroke-width=\"1.6\"/>",
      "key": "<circle cx=\"-25\" cy=\"0\" r=\"20\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"-25\" cy=\"0\" r=\"7\" fill=\"white\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"-6\" y=\"-5\" width=\"52.5\" height=\"10\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"27.5\" y=\"5\" width=\"7\" height=\"12.5\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><rect x=\"37.5\" y=\"5\" width=\"7\" height=\"16\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "pear": "<ellipse cx=\"0\" cy=\"7.5\" rx=\"31\" ry=\"37.5\" fill=\"#9ccc3c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"0\" cy=\"-17.5\" r=\"21\" fill=\"#9ccc3c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"7.5\" rx=\"30\" ry=\"36\" fill=\"#9ccc3c\"/><line x1=\"0\" y1=\"-30\" x2=\"5\" y2=\"-47.5\" stroke=\"#5a3b1a\" stroke-width=\"2.5\"/><ellipse cx=\"16\" cy=\"-41\" rx=\"12.5\" ry=\"6\" fill=\"#3f9b3a\"/>",
      "crayon": "<rect x=\"-10\" y=\"-37.5\" width=\"20\" height=\"60\" rx=\"2.4\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/><rect x=\"-10\" y=\"-27.5\" width=\"20\" height=\"36\" fill=\"#e88989\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/><rect x=\"-10\" y=\"-24\" width=\"20\" height=\"4\" fill=\"#9a1d1d\"/><rect x=\"-10\" y=\"1\" width=\"20\" height=\"4\" fill=\"#9a1d1d\"/><path d=\"M-6,-10 q3,-4 6,0 t6,0\" fill=\"none\" stroke=\"#9a1d1d\" stroke-width=\"2\"/><polygon points=\"-10,22.5 10,22.5 3.2,44 -3.2,44\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/>",
      "orange": "<circle cx=\"0\" cy=\"5\" r=\"39\" fill=\"#f28c28\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"0\" y1=\"-30\" x2=\"5\" y2=\"-47.5\" stroke=\"#5a3b1a\" stroke-width=\"2.5\"/><ellipse cx=\"16\" cy=\"-41\" rx=\"12.5\" ry=\"6\" fill=\"#3f9b3a\"/>",
      "strawberry": "<path d=\"M0,47.5 C-47.5,10 -40,-31 0,-25 C40,-31 47.5,10 0,47.5 Z\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"-15\" cy=\"-2.5\" rx=\"2.5\" ry=\"4\" fill=\"#ffe680\"/><ellipse cx=\"15\" cy=\"-2.5\" rx=\"2.5\" ry=\"4\" fill=\"#ffe680\"/><ellipse cx=\"0\" cy=\"10\" rx=\"2.5\" ry=\"4\" fill=\"#ffe680\"/><ellipse cx=\"-10\" cy=\"22.5\" rx=\"2.5\" ry=\"4\" fill=\"#ffe680\"/><ellipse cx=\"10\" cy=\"22.5\" rx=\"2.5\" ry=\"4\" fill=\"#ffe680\"/><ellipse cx=\"0\" cy=\"-12.5\" rx=\"2.5\" ry=\"4\" fill=\"#ffe680\"/><polygon points=\"-25,-27.5 -7.5,-36 0,-47.5 7.5,-36 25,-27.5 0,-22.5\" fill=\"#3f9b3a\" stroke=\"#222\" stroke-width=\"1.2\"/>",
      "shell": "<path d=\"M0,35 L-45,-5 Q0,-57.5 45,-5 Z\" fill=\"#f7c59f\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"0\" y1=\"35\" x2=\"-31.3\" y2=\"-5.4\" stroke=\"#b5714a\" stroke-width=\"1.4\"/><line x1=\"0\" y1=\"35\" x2=\"-17.4\" y2=\"-23.5\" stroke=\"#b5714a\" stroke-width=\"1.4\"/><line x1=\"0\" y1=\"35\" x2=\"0\" y2=\"-30\" stroke=\"#b5714a\" stroke-width=\"1.4\"/><line x1=\"0\" y1=\"35\" x2=\"17.4\" y2=\"-23.5\" stroke=\"#b5714a\" stroke-width=\"1.4\"/><line x1=\"0\" y1=\"35\" x2=\"31.3\" y2=\"-5.4\" stroke=\"#b5714a\" stroke-width=\"1.4\"/><rect x=\"-12.5\" y=\"30\" width=\"25\" height=\"12.5\" rx=\"3\" fill=\"#f7c59f\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "button": "<circle cx=\"0\" cy=\"0\" r=\"40\" fill=\"#7b4bb7\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"-11\" cy=\"-11\" r=\"5\" fill=\"white\" stroke=\"#222\" stroke-width=\"1\"/><circle cx=\"11\" cy=\"-11\" r=\"5\" fill=\"white\" stroke=\"#222\" stroke-width=\"1\"/><circle cx=\"-11\" cy=\"11\" r=\"5\" fill=\"white\" stroke=\"#222\" stroke-width=\"1\"/><circle cx=\"11\" cy=\"11\" r=\"5\" fill=\"white\" stroke=\"#222\" stroke-width=\"1\"/>",
      "plum": "<ellipse cx=\"0\" cy=\"5\" rx=\"39\" ry=\"41\" fill=\"#6a2c91\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M0,-30 Q-6,10 0,42.5\" fill=\"none\" stroke=\"#4a1d66\" stroke-width=\"1.6\"/><line x1=\"0\" y1=\"-34\" x2=\"6\" y2=\"-49\" stroke=\"#6b3f17\" stroke-width=\"3\"/><ellipse cx=\"19\" cy=\"-43\" rx=\"13\" ry=\"5.5\" fill=\"#3f9b3a\" stroke=\"#222\" stroke-width=\"1.2\"/>"
    },
    "k": {
      "melon": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><ellipse cx=\"50\" cy=\"55\" rx=\"46\" ry=\"34\" fill=\"#4f9a3c\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M30 24 C22 45 22 66 30 87\" fill=\"none\" stroke=\"#2d6b22\" stroke-width=\"5\"/><path d=\"M50 24 C42 45 42 66 50 87\" fill=\"none\" stroke=\"#2d6b22\" stroke-width=\"5\"/><path d=\"M70 24 C62 45 62 66 70 87\" fill=\"none\" stroke=\"#2d6b22\" stroke-width=\"5\"/></g></svg>",
      "bucket": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><path d=\"M18 34 L82 34 L74 92 L26 92 Z\" fill=\"#5fb0e0\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M18 34 C18 4 82 4 82 34\" fill=\"none\" stroke=\"#222\" stroke-width=\"3\"/><ellipse cx=\"50\" cy=\"34\" rx=\"32\" ry=\"6\" fill=\"#bfe2f5\" stroke=\"#222\" stroke-width=\"2\"/></g></svg>",
      "book": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><rect x=\"20\" y=\"18\" width=\"62\" height=\"74\" rx=\"4\" fill=\"#5b8fd6\" stroke=\"#222\" stroke-width=\"2.5\"/><rect x=\"20\" y=\"18\" width=\"12\" height=\"74\" fill=\"#3f6fb5\" stroke=\"#222\" stroke-width=\"2.5\"/><rect x=\"42\" y=\"34\" width=\"30\" height=\"12\" fill=\"white\"/></g></svg>",
      "car": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><path d=\"M8 66 L14 46 L32 44 L42 30 L70 30 L82 46 L94 50 L94 70 L8 70 Z\" fill=\"#5b8fd6\" stroke=\"#222\" stroke-width=\"2.5\"/><circle cx=\"28\" cy=\"72\" r=\"10\" fill=\"#222\"/><circle cx=\"76\" cy=\"72\" r=\"10\" fill=\"#222\"/></g></svg>",
      "bottle": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><rect x=\"42\" y=\"8\" width=\"16\" height=\"12\" fill=\"#2f7fc0\" stroke=\"#222\" stroke-width=\"2\"/><path d=\"M42 20 L58 20 L58 30 C70 34 70 40 70 46 L70 92 L30 92 L30 46 C30 40 30 34 42 30 Z\" fill=\"#bfe2f5\" stroke=\"#222\" stroke-width=\"2.5\"/><rect x=\"30\" y=\"54\" width=\"40\" height=\"18\" fill=\"white\" stroke=\"#222\" stroke-width=\"1.5\"/></g></svg>",
      "can": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><rect x=\"30\" y=\"22\" width=\"40\" height=\"66\" rx=\"6\" fill=\"#e04b3c\" stroke=\"#222\" stroke-width=\"2.5\"/><ellipse cx=\"50\" cy=\"24\" rx=\"20\" ry=\"5\" fill=\"#c9d3de\" stroke=\"#222\" stroke-width=\"2\"/><rect x=\"30\" y=\"44\" width=\"40\" height=\"18\" fill=\"white\"/></g></svg>",
      "apple": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><circle cx=\"40\" cy=\"58\" r=\"30\" fill=\"#e04b3c\" stroke=\"#222\" stroke-width=\"2.5\"/><circle cx=\"60\" cy=\"58\" r=\"30\" fill=\"#e04b3c\" stroke=\"#222\" stroke-width=\"2.5\"/><ellipse cx=\"50\" cy=\"58\" rx=\"26\" ry=\"28\" fill=\"#e04b3c\"/><path d=\"M50 30 L54 14\" stroke=\"#6b4a2b\" stroke-width=\"4\"/><path d=\"M54 20 C66 10 76 16 78 20 C68 26 60 24 54 20 Z\" fill=\"#5fae4a\" stroke=\"#222\" stroke-width=\"1.5\"/></g></svg>",
      "ball": "<circle cx=\"0\" cy=\"-45\" r=\"36\" fill=\"#f2c300\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M-36,-45 Q0,-67.5 36,-45\" fill=\"none\" stroke=\"#222\" stroke-width=\"1.5\"/>",
      "cup": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><path d=\"M24 30 L72 30 L66 88 L30 88 Z\" fill=\"#f6b26b\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M71 42 C88 42 88 70 68 72\" fill=\"none\" stroke=\"#222\" stroke-width=\"5\"/></g></svg>",
      "pencil": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><rect x=\"12\" y=\"44\" width=\"62\" height=\"16\" fill=\"#fbe17a\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M74 44 L92 52 L74 60 Z\" fill=\"#f3d9b1\" stroke=\"#222\" stroke-width=\"2.5\"/></g></svg>",
      "spoon": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><ellipse cx=\"50\" cy=\"26\" rx=\"14\" ry=\"18\" fill=\"#c9d3de\" stroke=\"#222\" stroke-width=\"2.5\"/><rect x=\"46\" y=\"44\" width=\"8\" height=\"48\" rx=\"4\" fill=\"#c9d3de\" stroke=\"#222\" stroke-width=\"2.5\"/></g></svg>",
      "clip": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><path d=\"M35 80 L35 28 C35 14 60 14 60 28 L60 72 C60 82 45 82 45 72 L45 34\" fill=\"none\" stroke=\"#6d7b88\" stroke-width=\"5\" stroke-linecap=\"round\"/></g></svg>",
      "balloon": "<ellipse cx=\"0\" cy=\"-54\" rx=\"27\" ry=\"32.4\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"0,-22.5 -4.5,-17.1 4.5,-17.1\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\"/><path d=\"M0,-17.1 q6.8,9 0,17.1\" fill=\"none\" stroke=\"#222\" stroke-width=\"1.5\"/>",
      "bag": "<svg x=\"-50\" y=\"-92\" width=\"100\" height=\"100\" viewBox=\"0 0 100 100\"><g transform=\"scale(1)\"><rect x=\"18\" y=\"34\" width=\"64\" height=\"56\" rx=\"10\" fill=\"#6aa86a\" stroke=\"#222\" stroke-width=\"2.5\"/><path d=\"M34 34 C34 12 66 12 66 34\" fill=\"none\" stroke=\"#222\" stroke-width=\"5\"/></g></svg>",
      "candy": "<polygon points=\"-22.5,-45 -45,-63 -45,-27\" fill=\"#e85d9a\" stroke=\"#222\" stroke-width=\"1.8\"/><polygon points=\"22.5,-45 45,-63 45,-27\" fill=\"#e85d9a\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"-45\" rx=\"27.9\" ry=\"20.2\" fill=\"#e85d9a\" stroke=\"#222\" stroke-width=\"1.8\"/>",
      "pear": "<ellipse cx=\"0\" cy=\"-38.2\" rx=\"27.9\" ry=\"33.8\" fill=\"#9ccc3c\" stroke=\"#222\" stroke-width=\"1.8\"/><circle cx=\"0\" cy=\"-60.8\" r=\"18.9\" fill=\"#9ccc3c\" stroke=\"#222\" stroke-width=\"1.8\"/><ellipse cx=\"0\" cy=\"-38.2\" rx=\"27\" ry=\"32.4\" fill=\"#9ccc3c\"/><line x1=\"0\" y1=\"-72\" x2=\"4.5\" y2=\"-87.8\" stroke=\"#5a3b1a\" stroke-width=\"2.5\"/><ellipse cx=\"14.4\" cy=\"-81.9\" rx=\"11.2\" ry=\"5.4\" fill=\"#3f9b3a\"/>",
      "crayon": "<rect x=\"-9\" y=\"-78.8\" width=\"18\" height=\"54\" rx=\"2.2\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/><rect x=\"-9\" y=\"-69.8\" width=\"18\" height=\"32.4\" fill=\"#e88989\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/><rect x=\"-9\" y=\"-66.6\" width=\"18\" height=\"3.6\" fill=\"#9a1d1d\"/><rect x=\"-9\" y=\"-44.1\" width=\"18\" height=\"3.6\" fill=\"#9a1d1d\"/><path d=\"M-5.4,-54 q2.7,-3.6 5.4,0 t5.4,0\" fill=\"none\" stroke=\"#9a1d1d\" stroke-width=\"1.8\"/><polygon points=\"-9,-24.8 9,-24.8 2.9,-5.4 -2.9,-5.4\" fill=\"#d62828\" stroke=\"#222\" stroke-width=\"1.8\" stroke-linejoin=\"round\"/>",
      "orange": "<circle cx=\"0\" cy=\"-40.5\" r=\"35.1\" fill=\"#f28c28\" stroke=\"#222\" stroke-width=\"1.8\"/><line x1=\"0\" y1=\"-72\" x2=\"4.5\" y2=\"-87.8\" stroke=\"#5a3b1a\" stroke-width=\"2.5\"/><ellipse cx=\"14.4\" cy=\"-81.9\" rx=\"11.2\" ry=\"5.4\" fill=\"#3f9b3a\"/>"
    }
  };
  var BOX = {
    "pk": {
      "melon": [-47.5, -37.5, 47.5, 37.5],
      "bucket": [-35, -40, 35, 42.5],
      "book": [-37.5, -45, 37.5, 45],
      "car": [-47.5, -30, 47.5, 37.5],
      "bottle": [-21, -50, 21, 49],
      "apple": [-39, -47.5, 39, 44],
      "ball": [-40, -40, 40, 40],
      "pencil": [-10.5, -50, 10.5, 50],
      "spoon": [-15, -48.5, 15, 47.5],
      "feather": [-42.5, -37.5, 37.5, 42.5],
      "balloon": [-30, -46, 30, 50],
      "teddy": [-34, -45, 34, 50.5],
      "brick": [-45, -22.5, 45, 22.5],
      "key": [-45, -20, 46.5, 21],
      "pear": [-31, -47.5, 31, 45],
      "crayon": [-10, -37.5, 10, 44],
      "orange": [-39, -47.5, 39, 44],
      "strawberry": [-32.9, -47.5, 32.9, 47.5],
      "shell": [-45, -31.2, 45, 42.5],
      "button": [-40, -40, 40, 40],
      "plum": [-39, -49, 39, 46]
    },
    "k": {
      "melon": [-46, -71, 46, -3],
      "bucket": [-32, -80.5, 32, 0],
      "book": [-30, -74, 32, 0],
      "car": [-42, -62, 44, -10],
      "bottle": [-20, -84, 20, 0],
      "can": [-20, -73, 20, -4],
      "apple": [-40, -78, 40, -4],
      "ball": [-36, -81, 36, -9],
      "cup": [-26, -62, 33.4, -4],
      "pencil": [-38, -48, 42, -32],
      "spoon": [-14, -84, 14, 0],
      "clip": [-15, -74.5, 10, -12],
      "balloon": [-27, -86.4, 27, 0],
      "bag": [-32, -74.5, 32, -2],
      "candy": [-45, -65.2, 45, -24.8],
      "pear": [-27.9, -87.8, 27.9, -4.4],
      "crayon": [-9, -78.8, 9, -5.4],
      "orange": [-35.1, -87.8, 35.1, -5.4]
    }
  };
  // how heavy (an everyday order; a pair is only drawn when the two differ by 2 or more)
  var WT = { brick: 9, melon: 9, bucket: 7, bag: 6, book: 6, bottle: 6, car: 6, can: 5, teddy: 4, ball: 4, apple: 3, pear: 3, orange: 3,
    cup: 3, plum: 2, spoon: 2, pencil: 1, crayon: 1, key: 1, candy: 1, strawberry: 1, shell: 1, clip: 0, feather: 0, balloon: 0, button: 0 };
  // the objects each style draws (the lessons' own kinds)
  var SET = {
    pk: ['melon', 'bucket', 'book', 'bottle', 'brick', 'teddy', 'ball', 'apple', 'pear', 'orange', 'pencil', 'spoon', 'key', 'feather', 'balloon', 'strawberry', 'shell', 'button'],
    k: ['melon', 'bucket', 'book', 'car', 'bottle', 'can', 'bag', 'ball', 'apple', 'pear', 'orange', 'cup', 'pencil', 'spoon', 'clip', 'balloon', 'candy', 'crayon']
  };
  function lib(st) { return st === 'pka' || st === 'pkb' ? 'pk' : 'k'; }
  // an object of size s whose bottom middle sits at (x, by)
  function obj(L, kind, x, by, s) {
    var b = BOX[L][kind], k = s / 100, cx = (b[0] + b[2]) / 2;
    return '<g data-obj="' + kind + '" transform="translate(' + r1(x - cx * k) + ',' + r1(by - b[3] * k) + ') scale(' + r1(k * 1000) / 1000 + ')">' + OBJ[L][kind] + '</g>';
  }
  function objH(L, kind, s) { var b = BOX[L][kind]; return (b[3] - b[1]) * s / 100; }
  function objW(L, kind, s) { var b = BOX[L][kind]; return (b[2] - b[0]) * s / 100; }
  function cubeRect(x, y, c, fill) { return '<rect data-cube="1" x="' + r1(x) + '" y="' + r1(y) + '" width="' + r1(c) + '" height="' + r1(c) + '" fill="' + fill + '" stroke="' + INK + '" stroke-width="2"/>'; }

  // ================================================================ the four balances
  // side = { kind } or { cubes: n }; tip 'left' | 'right' | 'level' (that side is down). Each returns { w, h, body }.
  // A <g data-part="balance"> holds one balance: its beam (data-beam), and each pan's contents in <g data-pan="left|right">.
  function beam(lx, ly, rx, ry, sw) { return '<line data-beam="1" x1="' + r1(lx) + '" y1="' + r1(ly) + '" x2="' + r1(rx) + '" y2="' + r1(ry) + '" stroke="' + INK + '" stroke-width="' + sw + '" stroke-linecap="round"/>'; }

  // PK_Compare_mass (_pk_a.balance): gray stand, thin pans, one big object resting in each pan, the front lip drawn again
  function balPKA(left, right, tip, s) {
    var W = s * 3.3, t = tip === 'left' ? s * 0.2 : tip === 'right' ? -s * 0.2 : 0, cx = W / 2, off = W / 2 - s * 0.62 - 6;
    var need = Math.max(objH('pk', left.kind, s), objH('pk', right.kind, s)) + Math.abs(t) - 21 + 6;
    var cy = Math.max(s + Math.abs(t) - 14, need), lx = cx - off, ly = cy + t, rx = cx + off, ry = cy - t;
    var b = '<polygon points="' + r1(cx - 26) + ',' + r1(cy + s * 0.75) + ' ' + r1(cx + 26) + ',' + r1(cy + s * 0.75) + ' ' + r1(cx + 7) + ',' + r1(cy) + ' ' + r1(cx - 7) + ',' + r1(cy) + '" fill="#888" ' + KS + '/>' +
      beam(lx, ly, rx, ry, 6) + '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="8" fill="' + INK + '"/>';
    [[lx, ly, left, 'left'], [rx, ry, right, 'right']].forEach(function (q) {
      var x = q[0], y = q[1], pw = s * 0.62;
      b += '<line x1="' + r1(x) + '" y1="' + r1(y) + '" x2="' + r1(x) + '" y2="' + r1(y + 18) + '" stroke="' + INK + '" stroke-width="2"/>' +
        '<path d="M' + r1(x - pw) + ',' + r1(y + 18) + ' L' + r1(x + pw) + ',' + r1(y + 18) + ' Q' + r1(x) + ',' + r1(y + 42) + ' ' + r1(x - pw) + ',' + r1(y + 18) + ' Z" fill="#c9ccd1" ' + KS + '/>' +
        '<g data-pan="' + q[3] + '">' + obj('pk', q[2].kind, x, y + 27, s) + '</g>' +
        '<path d="M' + r1(x - pw) + ',' + r1(y + 18) + ' Q' + r1(x) + ',' + r1(y + 42) + ' ' + r1(x + pw) + ',' + r1(y + 18) + '" fill="none" stroke="' + INK + '" stroke-width="2.6"/>';
    });
    return { w: W, h: cy + s * 0.75 + 6, body: '<g data-part="balance">' + b + '</g>' };
  }
  // PK spring lessons (_pk_b3.scale): wider pans; an object stands on its pan, cubes stack in a tower (2 columns past 3)
  function pkbItems(side, x, y, s) {
    if (side.kind) return obj('pk', side.kind, x, y + 2, s * 0.9);
    var n = side.cubes, cs = s * 0.42, cols = n <= 3 ? 1 : 2, tx = x - cols * cs / 2, out = '';
    for (var j = 0; j < n; j++) { var c = cols === 2 ? j % 2 : 0, rw = cols === 2 ? Math.floor(j / 2) : j; out += cubeRect(tx + c * cs, y - (rw + 1) * cs, cs, RED); }
    return out;
  }
  function pkbH(side, s) { return side.kind ? objH('pk', side.kind, s * 0.9) : Math.ceil(side.cubes / (side.cubes <= 3 ? 1 : 2)) * s * 0.42; }
  function balPKB(left, right, tip, s) {
    var W = s * 3.6, d = tip === 'left' ? s * 0.22 : tip === 'right' ? -s * 0.22 : 0, cx = W / 2, off = W / 2 - s * 0.75 - 6;
    var top = Math.max(s, pkbH(left, s), pkbH(right, s)) + Math.abs(d) + 10, cy = top + 26;
    var lx = cx - off, ly = cy + d, rx = cx + off, ry = cy - d;
    var b = '<polygon points="' + r1(cx - 30) + ',' + r1(cy + s * 0.8) + ' ' + r1(cx + 30) + ',' + r1(cy + s * 0.8) + ' ' + r1(cx + 8) + ',' + r1(cy) + ' ' + r1(cx - 8) + ',' + r1(cy) + '" fill="#888" ' + KS + '/>' +
      beam(lx, ly, rx, ry, 7) + '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="9" fill="' + INK + '"/>';
    [[lx, ly, left, 'left'], [rx, ry, right, 'right']].forEach(function (q) {
      var x = q[0], y = q[1], pw = s * 0.75;
      b += '<line x1="' + r1(x) + '" y1="' + r1(y) + '" x2="' + r1(x) + '" y2="' + r1(y + 16) + '" stroke="' + INK + '" stroke-width="2.4"/>' +
        '<path d="M' + r1(x - pw) + ',' + r1(y + 16) + ' L' + r1(x + pw) + ',' + r1(y + 16) + ' Q' + r1(x) + ',' + r1(y + 42) + ' ' + r1(x - pw) + ',' + r1(y + 16) + ' Z" fill="#c9ccd1" ' + KS + '/>' +
        '<g data-pan="' + q[3] + '">' + pkbItems(q[2], x, y + 16, s) + '</g>';
    });
    return { w: W, h: cy + s * 0.8 + 6, body: '<g data-part="balance">' + b + '</g>' };
  }
  // K and G1 (_yb38.balance, objects resting in the pans as _k_picfix.kbalance): blue-gray stand, red cubes in rows of 3
  function kItems(side, x, floor, s) {
    if (side.kind) return obj('k', side.kind, x, floor, s);
    var n = side.cubes, c = s * 0.34, per = 3, nn = Math.min(n, per), out = '';
    for (var j = 0; j < n; j++) out += cubeRect(x - nn * c / 2 + (j % per) * c, floor - (Math.floor(j / per) + 1) * c, c, RED);
    return out;
  }
  function kH(side, s) { return side.kind ? objH('k', side.kind, s) : Math.ceil(side.cubes / 3) * s * 0.34; }
  function balK(left, right, tip, s, W) {
    W = W || 360;
    var d = tip === 'left' ? 22 : tip === 'right' ? -22 : 0, cx = W / 2, off = W / 2 - s * 0.82;
    var cy = Math.max(s * 1.05 + 56, kH(left, s) + 30, kH(right, s) + 30);
    var lx = cx - off, ly = cy + d, rx = cx + off, ry = cy - d;
    var b = '<polygon points="' + r1(cx - 34) + ',' + r1(cy + 92) + ' ' + r1(cx + 34) + ',' + r1(cy + 92) + ' ' + r1(cx + 9) + ',' + r1(cy) + ' ' + r1(cx - 9) + ',' + r1(cy) + '" fill="#9aa3ad" stroke="' + INK + '" stroke-width="2"/>' +
      beam(lx, ly, rx, ry, 7) + '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="9" fill="' + INK + '"/>';
    [[lx, ly, left, 'left'], [rx, ry, right, 'right']].forEach(function (q) {
      var x = q[0], y = q[1], pw = s * 0.8;
      b += '<line x1="' + r1(x) + '" y1="' + r1(y) + '" x2="' + r1(x) + '" y2="' + r1(y + 12) + '" stroke="' + INK + '" stroke-width="3"/>' +
        '<path d="M' + r1(x - pw) + ',' + r1(y + 12) + ' L' + r1(x + pw) + ',' + r1(y + 12) + ' Q' + r1(x) + ',' + r1(y + 36) + ' ' + r1(x - pw) + ',' + r1(y + 12) + ' Z" fill="#c9ccd1" stroke="' + INK + '" stroke-width="2"/>' +
        '<g data-pan="' + q[3] + '">' + kItems(q[2], x, y + 22, s) + '</g>' +
        '<path d="M' + r1(x - pw) + ',' + r1(y + 12) + ' Q' + r1(x) + ',' + r1(y + 36) + ' ' + r1(x + pw) + ',' + r1(y + 12) + '" fill="none" stroke="' + INK + '" stroke-width="2.4"/>';
    });
    return { w: W, h: cy + 98, body: '<g data-part="balance">' + b + '</g>' };
  }
  // K_Compare_mass (_yb52.cube_scale): a level plank, the object on the left, a tower of n cubes (columns of 5) on the
  // right, "n cubes" under it (lab). Always level: the cube number is the mass.
  function plank(kind, n, s, W, cube, lab) {
    var fs = 30, cols = Math.max(1, Math.ceil(n / 5)), th = Math.max(objH('k', kind, s), n >= 5 ? 5 * cube : n * cube) + 12, py = th + 6;
    var lx = W * 0.24, rx = W * 0.74, b = '<g data-pan="left">' + obj('k', kind, lx, py, s) + '</g><g data-pan="right">';
    for (var j = 0; j < n; j++) b += cubeRect(rx - cols * cube / 2 + Math.floor(j / 5) * cube, py - (j % 5 + 1) * cube, cube, CUBE);
    b += '</g><rect x="8" y="' + r1(py) + '" width="' + (W - 16) + '" height="12" rx="4" fill="#c98b4a" stroke="' + INK + '" stroke-width="2"/>' +
      '<polygon points="' + r1(W / 2) + ',' + r1(py + 12) + ' ' + r1(W / 2 - 34) + ',' + r1(py + 64) + ' ' + r1(W / 2 + 34) + ',' + r1(py + 64) + '" fill="#9aa3ad" stroke="' + INK + '" stroke-width="2"/>';
    var h = py + 70;
    if (lab) { b += txt(rx, h + fs * 0.9, n + ' cube' + (n === 1 ? '' : 's'), fs, ' data-lab="1"'); h += fs + 14; }
    return { w: W, h: h, plank: 1, body: '<g data-part="balance" data-plank="1">' + b + '</g>' };
  }
  // pictures with a letter each (_yb18.labeled puts them side by side; a card is narrow, so two balances stand one above
  // the other with the letter at the left, and three planks sit two on top and one below, each letter under its plank)
  function labeled(items, gap, fs) {
    fs = fs || 28;
    var b = '', W, Hh;
    if (items.length === 2 && !items[0].plank) {
      var lw = fs + 14, y = 4;
      W = lw + Math.max(items[0].w, items[1].w) + 4;
      items.forEach(function (p, i) {
        b += '<g data-letter="' + 'AB'[i] + '" transform="translate(' + r1(lw) + ',' + r1(y) + ')">' + p.body + '</g>' + txt(fs * 0.55, y + p.h * 0.55, 'AB'[i], fs);
        y += p.h + gap;
      });
      return { w: W, h: y - gap + 4, body: b };
    }
    var rows = items.length === 3 ? [[0, 1], [2]] : [items.map(function (p, i) { return i; })], yy = 4;
    W = Math.max.apply(null, rows.map(function (r) { return r.reduce(function (a, i) { return a + items[i].w; }, 0) + (r.length - 1) * gap; })) + 8;
    rows.forEach(function (r) {
      var H = Math.max.apply(null, r.map(function (i) { return items[i].h; })), rw = r.reduce(function (a, i) { return a + items[i].w; }, 0) + (r.length - 1) * gap, x = (W - rw) / 2;
      r.forEach(function (i) {
        var p = items[i];
        b += '<g data-letter="' + 'ABC'[i] + '" transform="translate(' + r1(x) + ',' + r1(yy + H - p.h) + ')">' + p.body + '</g>' + txt(x + p.w / 2, yy + H + fs + 6, 'ABC'[i], fs);
        x += p.w + gap;
      });
      yy += H + fs + 22;
    });
    Hh = yy - 8;
    return { w: W, h: Hh, body: b };
  }
  function draw(st, left, right, tip, small) {
    if (st === 'pka') return balPKA(left, right, tip, small ? 80 : 100);
    if (st === 'pkb') return balPKB(left, right, tip, small ? 74 : 100);
    return small ? balK(left, right, tip, 76, 300) : balK(left, right, tip, 92, 360);
  }

  // ================================================================ choosing objects
  var NOUN = { clip: 'clip' };
  function noun(k) { return NOUN[k] || k; }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  // n objects from the style's set, heaviest first, each 2 or more steps heavier than the next
  function chain(r, L, n) {
    for (var k = 0; k < 500; k++) {
      var c = shuffle(r, SET[L]).slice(0, n).sort(function (a, b) { return WT[b] - WT[a]; });
      var ok = true;
      for (var i = 0; i + 1 < c.length; i++) if (WT[c[i]] - WT[c[i + 1]] < 2) ok = false;
      if (ok) return c;
    }
    throw new Error('bal: no objects');
  }
  // the two objects in a shuffled order, "the same" always last (as the mockup: A the book, B the clip, C the same)
  function choicesOf(seed, items, right) {
    var order = shuffle(K.mulberry(seed), [0, 1]).concat([2]);
    return { items: order.map(function (i) { return items[i][0]; }), right: order.indexOf(right), why: order.map(function (i) { return items[i][1]; }) };
  }

  // ================================================================ 1. which is heavier / lighter?
  var FORMS = ['abc', 'word', 'line'];
  function heavyQ(P, heavy) {
    // the lesson's own question for the A/B/C rung (it names heavier or lighter); else the K lessons' words
    var q = P.q && /\b(heavier|lighter)\b/.test(P.q) && !/word/i.test(P.q) ? P.q : null;
    if (q) return q.replace(/\b(heavier|lighter)\b/, heavy ? 'heavier' : 'lighter');
    return 'Circle the ' + (heavy ? 'heavier' : 'lighter') + ' one.';
  }
  var D = {};
  D.bal_heavy = {
    label: 'Which is heavier on the balance? Circle the heavier one.', grades: ['PK', 'K', 'G1'],
    defaults: { PK: 1, K: 1, G1: 1 }, formLadder: true,
    tiers: function () { return FORMS.map(function (af) { return { af: af, simple: 1 }; }); },
    pick: function (r, t, P) {
      var st = P.style || (P.grade === 'PK' ? 'pka' : 'k'), L = lib(st), heavy = P.ask !== 'lighter';
      if (t.af === 'line') {
        var c = chain(r, L, 3);
        if (st === 'plank') {
          var n3 = []; for (var z = 0; z < 200 && !n3.length; z++) { var a = ri(r, 6, 9), b = ri(r, 3, a - 2), d = ri(r, 1, b - 2); if (d >= 1) n3 = [a, b, d]; }
          var ord = shuffle(r, [0, 1, 2]);
          return { st: st, af: 'line', heavy: heavy, planks: ord.map(function (i) { return [c[i], n3[i]]; }) };
        }
        // balance 1: the heaviest against the middle one; balance 2: the middle one against the lightest
        var pairs = shuffle(r, [[c[0], c[1]], [c[1], c[2]]]).map(function (p) { return r() < 0.5 ? { L: p[0], R: p[1], tip: 'left' } : { L: p[1], R: p[0], tip: 'right' }; });
        return { st: st, af: 'line', heavy: heavy, bals: pairs };
      }
      var two = chain(r, L, 2);
      if (st === 'plank') {
        var na = ri(r, 4, 9), nb = ri(r, 1, na - 2);
        var sw = r() < 0.5;
        return { st: st, af: t.af, heavy: heavy, planks: sw ? [[two[1], nb], [two[0], na]] : [[two[0], na], [two[1], nb]], first: r() < 0.5 ? 0 : 1 };
      }
      var lt = r() < 0.5;
      return { st: st, af: t.af, heavy: heavy, bal: lt ? { L: two[0], R: two[1], tip: 'left' } : { L: two[1], R: two[0], tip: 'right' }, first: r() < 0.5 ? 0 : 1, q: P.q };
    },
    build: function (v, P) {
      var st = v.st, heavy = v.heavy, word = heavy ? 'heavier' : 'lighter', core = { meta: { style: st } }, pic, H, Lt, sentence;
      if (v.af === 'line') {
        var most = heavy ? 'heaviest' : 'lightest';
        var all, ans;
        if (st === 'plank') {
          var ps = v.planks.map(function (q) { return plank(q[0], q[1], 90, 230, 22, true); });
          H = labeled(ps, 26, 30); pic = svg(H.w, H.h, H.body, 'three level scales with cube towers');
          all = v.planks.slice().sort(function (a, b) { return b[1] - a[1]; });
          ans = heavy ? all[0][0] : all[2][0];
          var mid = all[1][0];
          core.steps = [
            { text: 'Read the cubes on each scale.', change: v.planks.map(function (q, i) { return 'ABC'[i] + ': ' + q[1]; }).join(', '), say: 'Each scale is level. The cubes tell the mass.' },
            { text: 'Find the ' + (heavy ? 'most' : 'fewest') + ' cubes.', change: (heavy ? all[0][1] : all[2][1]) + ' cubes', say: (heavy ? 'More cubes means heavier.' : 'Fewer cubes means lighter.') },
            { text: 'Write the ' + most + '.', change: noun(ans), say: 'The ' + noun(ans) + ' is the ' + most + '.' }];
          core.mistake = noun(mid) + ' = the middle one: ' + noun(ans) + ' has ' + (heavy ? 'more' : 'fewer') + ' cubes.';
        } else {
          var bals = v.bals.map(function (b) { return draw(st, { kind: b.L }, { kind: b.R }, b.tip, true); });
          H = labeled(bals, 14, 30); pic = svg(H.w, H.h, H.body, 'two balance scales, A and B');
          var down = function (b) { return b.tip === 'left' ? b.L : b.R; }, up = function (b) { return b.tip === 'left' ? b.R : b.L; };
          var shared = [v.bals[0].L, v.bals[0].R].filter(function (k) { return k === v.bals[1].L || k === v.bals[1].R; })[0];
          var top = v.bals.map(down).filter(function (k) { return k !== shared; })[0], low = v.bals.map(up).filter(function (k) { return k !== shared; })[0];
          ans = heavy ? top : low;
          core.steps = [
            { text: 'Look at A. Which side is down?', change: cap(noun(down(v.bals[0]))) + ' is heavier than ' + noun(up(v.bals[0])) + '.', say: 'The heavier side goes down.' },
            { text: 'Look at B. Which side is down?', change: cap(noun(down(v.bals[1]))) + ' is heavier than ' + noun(up(v.bals[1])) + '.', say: 'The heavier side goes down.' },
            { text: 'The ' + noun(shared) + ' is on both. Link them.', change: noun(top) + ' > ' + noun(shared) + ' > ' + noun(low), say: 'The ' + noun(top) + ' beats the ' + noun(shared) + ', and the ' + noun(shared) + ' beats the ' + noun(low) + '.' },
            { text: 'Write the ' + most + '.', change: noun(ans), say: 'The ' + noun(ans) + ' is the ' + most + '.' }];
          core.mistake = noun(shared) + ' = looked at one balance only: ' + (heavy ? 'its side is down on one, but the ' + noun(top) + ' beats it' : 'its side is up on one, but the ' + noun(low) + ' is lighter still') + '.';
        }
        core.prompt = 'Which is the ' + most + '? Write it.';
        core.picture = pic;
        core.ans = [noun(ans)];
        core.line = [noun(ans), 'the ' + noun(ans), 'The ' + noun(ans) + ' is the ' + most + '.'];
        return core;
      }
      // one balance (or two planks): the heavier one, the lighter one
      var hv, lt;
      if (st === 'plank') {
        H = labeled(v.planks.map(function (q) { return plank(q[0], q[1], 100, 250, 26, true); }), 30, 30);
        pic = svg(H.w, H.h, H.body, 'two level scales with cube towers, A and B');
        var ab = v.planks[0][1] > v.planks[1][1];
        hv = ab ? v.planks[0][0] : v.planks[1][0]; lt = ab ? v.planks[1][0] : v.planks[0][0];
        var nh = Math.max(v.planks[0][1], v.planks[1][1]), nl = Math.min(v.planks[0][1], v.planks[1][1]);
        core.steps = [{ text: 'Read the cubes for each.', change: noun(v.planks[0][0]) + ' ' + v.planks[0][1] + ', ' + noun(v.planks[1][0]) + ' ' + v.planks[1][1], say: 'Each scale is level. The cubes tell the mass.' },
          { text: 'More cubes means heavier.', change: nh + ' > ' + nl + ': ' + noun(hv) + ' is heavier.', say: 'The ' + noun(hv) + ' needs more cubes.' }];
      } else {
        var b = v.bal;
        hv = b.tip === 'left' ? b.L : b.R; lt = b.tip === 'left' ? b.R : b.L;
        Lt = draw(st, { kind: b.L }, { kind: b.R }, b.tip, false);
        pic = svg(Lt.w, Lt.h, Lt.body, 'a balance scale');
        core.steps = [{ text: 'Find the side that is down.', change: 'The ' + noun(hv) + ' side is down.', say: 'The heavier side goes down. The lighter side goes up.' },
          { text: 'Down is heavier. Up is lighter.', change: cap(noun(hv)) + ' is heavier than ' + noun(lt) + '.', say: 'The ' + noun(lt) + ' side is up, so it is lighter.' }];
      }
      core.picture = pic;
      var right = heavy ? hv : lt, other = heavy ? lt : hv;
      if (v.af === 'abc') {
        core.prompt = heavyQ(Object.assign({}, P, { q: P.q || v.q }), heavy);
        var whyO = st === 'plank' ? (heavy ? 'picked fewer cubes' : 'picked more cubes') : (heavy ? 'picked the side that is up (up is lighter)' : 'picked the side that is down (down is heavier)');
        var whyS = st === 'plank' ? 'the cube numbers are not the same' : 'said the same, but the balance tips';
        core.choices = choicesOf(WT[hv] * 31 + WT[lt] * 7 + hv.length, [['the ' + noun(right), ''], ['the ' + noun(other), whyO], ['the same', whyS]], 0);
        core.ans = ['the ' + noun(right)];
        core.steps.push({ text: 'Circle the ' + word + ' one.', change: 'the ' + noun(right), say: 'The ' + noun(right) + ' is ' + word + '.' });
        core.mistake = 'the ' + noun(other) + ' = ' + whyO + '.';
        return core;
      }
      // word: "The melon is heavier / lighter than the apple." (the sentence names one of the two first)
      var X = v.first ? hv : lt, Y = X === hv ? lt : hv, w = X === hv ? 'heavier' : 'lighter', wn = w === 'heavier' ? 'lighter' : 'heavier';
      core.prompt = 'Circle the word.';
      core.choices = { style: 'circle', items: ['heavier', 'lighter'], right: w === 'heavier' ? 0 : 1, pre: 'The ' + noun(X) + ' is', post: 'than the ' + noun(Y) + '.',
        why: w === 'heavier' ? ['', 'the ' + noun(X) + ' side is down, so it is heavier'] : ['the ' + noun(X) + ' side is up, so it is lighter', ''] };
      if (st === 'plank') core.choices.why = core.choices.why.map(function (s) { return s ? 'the ' + noun(X) + ' has ' + (w === 'heavier' ? 'more' : 'fewer') + ' cubes' : ''; });
      core.ans = [w];
      sentence = 'The ' + noun(X) + ' is ' + w + ' than the ' + noun(Y) + '.';
      core.steps.push({ text: 'Read the sentence. Circle the word.', change: sentence, say: sentence });
      core.mistake = wn + ' = ' + core.choices.why[w === 'heavier' ? 1 : 0] + '.';
      return core;
    }
  };

  // ================================================================ 2. how many cubes balance it?
  var RANGE = { PK: [[1, 2], [3, 5], [6, 7]], K: [[2, 4], [5, 7], [8, 10]], G1: [[2, 4], [5, 7], [8, 10]] };
  var CNT = {
    pk: [['strawberry', 'shell', 'pear', 'apple', 'orange'], ['apple', 'pear', 'orange', 'ball', 'teddy'], ['ball', 'teddy', 'book', 'bottle', 'melon']],
    k: [['apple', 'pear', 'orange', 'cup', 'can', 'ball'], ['ball', 'can', 'cup', 'book', 'car', 'bottle', 'bag'], ['book', 'bottle', 'bag', 'melon', 'bucket', 'car']]
  };
  D.bal_count = {
    label: 'Count the cubes that balance: The book balances [] cubes.', grades: ['PK', 'K', 'G1'],
    defaults: { PK: 1, K: 1, G1: 1 },
    tiers: function (P) { return (RANGE[P.grade] || RANGE.K).map(function (q) { return { lo: q[0], hi: q[1], simple: 1 }; }); },
    pick: function (r, t, P) {
      var st = P.style || (P.grade === 'PK' ? 'pkb' : 'k'), L = lib(st), n = ri(r, t.lo, t.hi);
      var band = n <= 3 ? 0 : n <= 6 ? 1 : 2;
      return { st: st, n: n, kind: pick(r, CNT[L][band].filter(function (k) { return SET[L].indexOf(k) >= 0; })), fr: P.fr || (st === 'pkb' ? 'balances' : 'cubes'), circ: !!P.circ, q: P.q || '' };
    },
    build: function (v) {
      var n = v.n, Lt;
      if (v.st === 'plank') Lt = plank(v.kind, n, 120, 360, 34, false);
      else if (v.st === 'pkb') Lt = balPKB({ kind: v.kind }, { cubes: n }, 'level', 100);
      else Lt = balK({ kind: v.kind }, { cubes: n }, 'level', 92, 360);
      var core = { picture: svg(Lt.w, Lt.h, Lt.body, 'a level balance: an object and cubes'), meta: { max: n, style: v.st } };
      var Q = /Count the cubes/.test(v.q) ? v.q : v.circ ? 'Count the cubes. Circle the number.' : v.st === 'pkb' ? 'Count the cubes. The scale is balanced.' : 'Count the cubes.';
      core.prompt = Q;
      var cnt = []; for (var i = 1; i <= Math.min(n, 10); i++) cnt.push(i);
      core.steps = [{ text: 'Check the scale is level.', change: 'It is level: the same mass.', say: 'Level means the two sides balance.' },
        { text: 'Count the cubes.', change: cnt.join(', '), say: 'Touch each cube as you count.' }];
      var A = n + ' cube' + (n === 1 ? '' : 's');
      if (v.circ) {
        var lo = Math.max(1, n - 1), its = [lo, lo + 1, lo + 2];
        core.choices = { style: 'circle', items: its.map(String), right: its.indexOf(n), why: its.map(function (x) { return x === n ? '' : x < n ? 'missed a cube' : 'counted a cube twice'; }) };
        core.ans = [String(n)];
        core.steps.push({ text: 'Circle the number.', change: String(n), say: 'The ' + v.kind + ' balances ' + A + '.' });
        core.mistake = (n > 1 ? n - 1 : n + 1) + ' = ' + (n > 1 ? 'missed a cube' : 'counted a cube twice') + '.';
        return core;
      }
      core.frame = v.fr === 'balances' ? 'The ' + noun(v.kind) + ' balances [] cubes.' : '[] cubes';
      core.ans = [String(n)];
      core.steps.push({ text: 'Write the number.', change: A, say: 'The ' + noun(v.kind) + ' balances ' + A + '.' });
      core.mistake = (n + 1) + ' = counted a cube twice' + (n > 1 ? '; ' + (n - 1) + ' = missed a cube.' : '.');
      return core;
    }
  };

  // the lessons' own problems (demo_strands.html: Original = Regen.build(type, params, values))
  D.bal_heavy.demo = [
    { label: 'K Circle the word (car, ball)', params: { grade: 'K', style: 'k', ask: 'heavier', q: 'Circle the word.', tier: 1 },
      values: { st: 'k', af: 'word', heavy: true, bal: { L: 'car', R: 'ball', tip: 'left' }, first: 1 },
      src: 'K_Heavier_and_lighter, You Do 4: Circle the word. The car is heavier / lighter than the ball. (heavier)' },
    { label: 'K Circle the heavier one (can, melon)', params: { grade: 'K', style: 'k', ask: 'heavier', q: 'Circle the heavier one.', tier: 1 },
      values: { st: 'k', af: 'abc', heavy: true, bal: { L: 'can', R: 'melon', tip: 'right' }, q: 'Circle the heavier one.' },
      src: 'K_Heavier_and_lighter, We Do 1: Circle the heavier one. can / melon (the melon)' },
    { label: 'PK Circle the heavier one (melon, strawberry)', params: { grade: 'PK', style: 'pka', ask: 'heavier', q: 'Circle the heavier one.', tier: 1 },
      values: { st: 'pka', af: 'abc', heavy: true, bal: { L: 'melon', R: 'strawberry', tip: 'left' }, q: 'Circle the heavier one.' },
      src: 'PK_Compare_mass, You Do 1: Circle the heavier one. (the melon: its side is down)' },
    { label: 'PK Circle the heavier object (bucket, feather)', params: { grade: 'PK', style: 'pkb', ask: 'heavier', q: 'Circle the heavier object.', tier: 1 },
      values: { st: 'pkb', af: 'abc', heavy: true, bal: { L: 'bucket', R: 'feather', tip: 'left' }, q: 'Circle the heavier object.' },
      src: 'PK_Compare_mass_spring, You Do 1: Circle the heavier object. (the bucket: its side is lower)' },
    { label: 'K Circle the heavier one (cube planks)', params: { grade: 'K', style: 'plank', ask: 'heavier', q: 'Circle the heavier one.', tier: 1 },
      values: { st: 'plank', af: 'abc', heavy: true, planks: [['pear', 4], ['crayon', 1]], q: 'Circle the heavier one.' },
      src: 'K_Compare_mass, I Do 2: Circle the heavier one. pear / crayon (4 cubes, 1 cube)' },
    { label: 'K The apple is ___ than the orange (cube planks)', params: { grade: 'K', style: 'plank', ask: 'heavier', q: 'The apple is ___ than the orange. Circle the word.', tier: 1 },
      values: { st: 'plank', af: 'word', heavy: true, planks: [['apple', 5], ['orange', 7]], first: 0 },
      src: 'K_Compare_mass, I Do 1: The apple is ___ than the orange. Circle the word. (5 cubes, 7 cubes: lighter)' }
  ];
  D.bal_count.demo = [
    { label: 'K The scale is level. Count the cubes.', params: { grade: 'K', style: 'k', fr: 'cubes', q: 'The scale is level. Count the cubes.', tier: 0 },
      values: { st: 'k', n: 3, kind: 'apple', fr: 'cubes', circ: false, q: 'The scale is level. Count the cubes.' }, src: 'K_Measure_mass, I Do 1: The scale is level. Count the cubes. [] cubes (3)' },
    { label: 'G1 The book balances [] cubes.', params: { grade: 'G1', style: 'k', fr: 'balances', q: 'Count the cubes.', tier: 1 },
      values: { st: 'k', n: 5, kind: 'book', fr: 'balances', circ: false, q: 'Count the cubes.' }, src: 'G1_Compare_mass, I Do 2: Count the cubes. The book balances [] cubes. (5)' },
    { label: 'PK Count the cubes. The scale is balanced.', params: { grade: 'PK', style: 'pkb', fr: 'balances', q: 'Count the cubes. The scale is balanced.', tier: 1 },
      values: { st: 'pkb', n: 3, kind: 'apple', fr: 'balances', circ: false, q: 'Count the cubes. The scale is balanced.' }, src: 'PK_Find_a_balance, I Do 1: Count the cubes. The scale is balanced. (3 cubes)' }
  ];

  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'balance', strandId: 'measurement', types: Object.keys(D), defs: D, util: { WT: WT, SET: SET } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.balance = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
