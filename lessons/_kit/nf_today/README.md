# Today's skill first: how to write a grade file

A fluency round in a lesson starts with a picture card of the lesson's own skill, then 4 quick problems on it with no timer, then the
ladder. Each grade has one file here (`G3.py`) and, when it needs new cards or pictures, one `lessons/player/nftoday-G3.js`.

## The grade file

    from kit import R, add, bond, one, rng, sub
    SPEC = {'g3-multiply-by-10': ('Times 10', ['x10', [4], [6], [7]], times10, ['8 × 10'])}     # name, card, make, exit ticket problems
    SKIP = {'g3-draw-2-d-shapes-on-a-grid': 'drawing, no quick answer'}

`G1.py` is the finished example. Every lesson of `lessons/player/fluency/<grade>.json` ("lessons") must be in SPEC or in SKIP.

- **Read the lesson first** (`lessons/<slug>/index.html`: the I Do, the We Do, the exit ticket). The 4 problems are the lesson's own skill, with
  its number sizes, its words and its way of writing. Never a skill the lesson does not teach.
- `name`: today's skill as the class reads it. Short: 6 words and 30 letters at most.
- `make()`: gives 4 different problems in teaching order, an easy one first. Use `R`, `rng`, `one` (seeded, so a rebuild gives the same file). It must be
  able to give at least 12 different sets. Work the answer out from the numbers in the code; never type answers.
- A problem is `[text, answer]`. `□` is the answer box: `7 + □ = 10`. No box: the round shows "= answer" after it. Signs: `+ − × ÷` with spaces,
  `1/2` draws a fraction, `2 1/4` a mixed number, `1,250` with a comma. Text is 62 letters at most, 40 is better.
- An answer is short: a number, a fraction, a sign (`<`), a time (`3:15`), money, one letter (A, B, C) or one or two words (`odd`, `triangle`). Words do not go
  in a box, so leave `□` out for them.
- **Pictures**: `[text, answer, {'g': {...}}]`. `clock` {h, m}, `money` {v: [riyals], c: [dirhams]}, `frac` {sh: 'bar' | 'rect' | 'circle', n, d} as in
  build_number_fluency's extra files (text `What time is it? □`, `How much money? QR □`, `What fraction is shaded? □`), or `pic` {n: name, v: [arguments], say?, how?}: a picture
  function of nfcards.js (`frame, twoFrames, dots, rows2, line, blocks, bar, parts, grid, table`) or your own. `say` is the Class echo ("There are / □.", □ = the answer), `how` one short line on how to find it.
  With `pic` write the question first and end it with `?`: `How many? □`.
- `exits`: the exit ticket's own problems, so no set repeats one. Read them from the lesson. Sums (`3 + 4`) are also found by the builder.
- Money is QR and dirhams. Names, foods and places fit Qatar. No pork, alcohol, gambling, pounds or dollars.

A lesson goes in SKIP only when no quick question fits (drawing, making, playing, acting). A shape or measure lesson often has one: "How many sides?", "How long is it? □ cm".

## The card

`['way', [numbers], [numbers], [numbers]]`: a way of nfcards.js (list: `grep -n "^    [a-zA-Z0-9]*(" lessons/player/nfcards.js`) with 3 or more examples; the first whose numbers are in no
problem of the round is used. None may be in the exit ticket. If no way shows the lesson's own method, write one in `lessons/player/nftoday-<grade>.js`:

    /* Number Fluency, Grade 3: cards and pictures of today's skill (lessons/_kit/nf_today/README.md) */
    window.AwsajNFCards && window.AwsajNFCards.add(k => { const { E, A, B, O, svg, dots, line } = k; return {
      ways: { g3Area(a, b) { return { t: `${a} × ${b}`, q: 'Area: ' + a + ' by ' + b, echo: 'Rows times columns. / That is the area.', steps: [['See the rows.', dots(...)], [..], [..]] }; } },
      pics: { g3Rect(w, h) { return svg(...); } } }; });

Names start with the grade (`g3...`, `kg...`, `pk...`). A card has 3 steps of at most 46 letters, the picture fits 340 x 180, the last step has the answer in `A()` (blue).
`t` is the example as text (its numbers are compared with the round's); give `k: [numbers]` when t has none. Class echo: chunks split by ` / `, 7 words or fewer each, plain words, no rhymes.
Plain and uncluttered, big, for students who learn English and students with special needs. Pictures must agree with the numbers.

## Check

    python3 lessons/_kit/build_nf_today.py G3
    node lessons/_kit/check_nf_today.js G3                    # reads every sum again; read the answers it lists yourself
    node lessons/_kit/handoff/team/tests/nf_today_look.js 8130 G3 /tmp/look/G3 1366 [names]     # sheets of every card and problem: open and look at each

(the server: `python3 -m http.server 8130` in the repo root)
