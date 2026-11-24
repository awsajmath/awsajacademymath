"""G5 · Divide a whole number by a unit fraction. Custom CCSS lesson (5.NF.B.7, 5.NF.B.7.B, 5.NF.B.7.C), batch 5.
No White Rose step. Sources: the CCSS standard (interpret division of a whole number by a unit fraction, e.g. 4 ÷ (1/5)
with a visual fraction model; use the relationship between multiplication and division: 4 ÷ (1/5) = 20 because
20 × (1/5) = 4; solve real-world problems, e.g. how many 1/3-cup servings are in 2 cups of raisins). The site data
refers to M.EE.7.NS.2.b for access ideas; Tier 2 notes use bars cut into unit fractions and counting.
Pictures: whole bars cut into equal parts and a number line with hops of a unit fraction, our own."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import (whole_bars, num_line_frac, frame, vis, finish, warm_guide, N, guide, learn_guide)

FB = lambda den, sh, bars=None: {"k": "fractionbar", "den": den, "shaded": sh, **({"bars": bars} if bars else {})}
NL = lambda w, d: {"k": "numberline", "from": 0, "to": w, "den": d, "jumps": [[i / d, (i + 1) / d, ""] for i in range(w * d)]}
BG = lambda w, d, unit="": {"k": "barmodel", "mode": "group", "total": w, "each": f"1/{d}", "groups": "?", "unit": unit, "answer": w * d}

L = dict(
    id="G5_Divide_whole_by_unit_fraction", warm_h=30, check_h=46,
    tools=["fractionbar", "numberline", "barmodel", "multchart"],
    grade="Grade 5",
    title="Divide a whole number by a unit fraction",
    ican="I can divide a whole number by a unit fraction.",
    ccss="5.NF.B.7, 5.NF.B.7.B, 5.NF.B.7.C",
    wrm="Custom CCSS lesson · #60",
    student_intro="In this lesson we will find how many unit fractions are in a whole number.",
    warm4=[
        dict(q='<p class="big">7 × 6 =</p>', a="42", slide="7 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">2.5 + 1.75 =</p>', a="4.25", slide="2.5 + 1.75 = ___", strand="Decimals", when="last term", calc=True),
        dict(q='<p class="big">(12 − 4) ÷ 2 =</p>', a="4", slide="(12 − 4) ÷ 2 = ___", strand="Expressions", when="last term", calc=True),
        dict(q='<p class="big">1,872 ÷ 8 =</p>', a="234", slide="1,872 ÷ 8 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<p class="big">1 = <span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">4</span></span></p>', a="4", slide="1 whole = ___ quarters"),
        dict(q=f'Count the thirds in 1 whole.<div class="vis">{whole_bars(1, 3, W=220, h=150, label=False)}</div>{frame(BOX)}', a="3",
             slide="How many thirds make 1 whole?"),
        dict(q='<p class="big">5 × 3 =</p>', a="15", slide="5 × 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups"), ("unit fraction", "a fraction with numerator 1"), ("how many in", "how many groups fit")],
        svg=whole_bars(3, 4),
        rule="3 ÷ 1/4 means: how many quarters are in 3? There are 4 quarters in 1 whole, so 3 × 4 = 12. Check: 12 × 1/4 = 3.",
        stem="There are ___ ___s in 1 whole. So there are ___ in ___.",
    ),
    ido=[
        dict(prompt="Find how many thirds are in 2.", svg=whole_bars(2, 3), work=frame(f'2 ÷ 1/3 = {BOX}'), a="6"),
        dict(prompt="Find how many quarters are in 3. Then check.", svg=whole_bars(3, 4), work=frame(f'3 ÷ 1/4 = {BOX}') + frame(f'{BOX} × 1/4 = 3'), a="12 · 12 × 1/4 = 3"),
        dict(prompt="Count the hops of 1/5 from 0 to 2.", svg=num_line_frac(2, 5), work=frame(f'2 ÷ 1/5 = {BOX}'), a="10"),
    ],
    wedo=[
        dict(prompt="Find how many halves are in 4.", svg=whole_bars(4, 2), work=frame(f'4 ÷ 1/2 = {BOX}'), a="8"),
        dict(prompt="Find how many thirds are in 3.", svg=whole_bars(3, 3), work=frame(f'3 ÷ 1/3 = {BOX}'), a="9"),
        dict(prompt="There are 2 cups of rice. Each person eats 1/4 cup. Find the number of people.", svg=whole_bars(2, 4, W=560, h=80),
             work=frame(f'{BOX} people'), a="8 people (2 ÷ 1/4 = 8)"),
        dict(prompt="Complete. Then check.", work=frame(f'5 ÷ 1/2 = {BOX}') + frame(f'{BOX} × 1/2 = 5'), a="10 · 10 × 1/2 = 5"),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many fifths are in 1.", svg=whole_bars(1, 5), work=frame(f'1 ÷ 1/5 = {BOX}'), a="5"),
        dict(stars=1, prompt="Find how many quarters are in 2.", svg=whole_bars(2, 4), work=frame(f'2 ÷ 1/4 = {BOX}'), a="8"),
        dict(stars=1, prompt="Find how many halves are in 3.", svg=whole_bars(3, 2), work=frame(f'3 ÷ 1/2 = {BOX}'), a="6"),
        dict(stars=2, prompt="Count the hops of 1/3 from 0 to 4.", svg=num_line_frac(4, 3), work=frame(f'4 ÷ 1/3 = {BOX}'), a="12"),
        dict(stars=2, prompt="Complete.", work=f'<p class="big">6 ÷ 1/2 = {BOX}</p>', a="12"),
        dict(stars=2, prompt="A ribbon is 3 m long. Each piece is 1/5 m long. Find the number of pieces.", work=frame(f'{BOX} pieces'),
             a="15 pieces (3 ÷ 1/5 = 15)"),
        dict(stars=3, prompt="Lina has 4 liters of juice. Each cup holds 1/6 liter. Find the number of cups.", work=frame(f'{BOX} cups'),
             a="24 cups (4 ÷ 1/6 = 24)"),
        dict(stars=3, prompt="1. Complete. 2. Circle the greater answer.", work=frame(f'5 ÷ 1/2 = {BOX}') + frame(f'5 ÷ 1/3 = {BOX}') + choices(["5 ÷ 1/2", "5 ÷ 1/3"]),
             a="5 ÷ 1/3 (15 is greater than 10: thirds are smaller, so more fit)"),
        dict(stars=2, wide=True, prompt="Count the hops of 1/8 from 0 to 2.", svg=num_line_frac(2, 8), work=frame(f'2 ÷ 1/8 = {BOX}'), a="16"),
        dict(stars=3, wide=True, prompt="There are 6 cups of rice. Each bowl gets 1/3 cup. Find the number of bowls.", work=frame(f'{BOX} bowls'),
             a="18 bowls (6 ÷ 1/3 = 18)"),
    ],
    exit=[
        dict(prompt="Find how many fifths are in 3.", svg=whole_bars(3, 5, W=560, h=50), work=frame(f'3 ÷ 1/5 = {BOX}'), a="15"),
        dict(prompt="Omar has 4 m of rope. Each piece is 1/3 m long. Find the number of pieces.", work=frame(f'{BOX} pieces'), a="12 pieces (4 ÷ 1/3 = 12)"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NF.B.7.B, 5.NF.B.7.C"
L["guide_url"] = ""
L["guide"] = guide(
    one="Dividing a whole number by a unit fraction asks how many of that fraction fit: 3 ÷ 1/4 = 12 because 1 whole has 4 quarters.",
    dnm="read ÷ 1/4 as “how many quarters in”. The answer is greater than the whole number. Check with multiplication: 12 × 1/4 = 3.",
    model="Whole bars side by side, each cut into equal parts; count the parts. Then a number line with hops of the unit fraction.",
    avoid="“Dividing always makes smaller.” Halving instead (3 ÷ 1/2 is not 1 1/2).",
    strands=["multiply facts", "decimals", "expressions", "long division"],
    checks=["1 = 4/4.", "3 thirds make 1 whole.", "5 × 3 = 15."],
    gate="if students cannot say how many unit fractions make 1 whole, fold paper strips into halves, thirds and quarters first.",
    vocab=[("divide", "split into equal groups"), ("unit fraction", "a fraction with numerator 1"), ("how many in", "how many groups fit")],
    words=["“How many quarters in 1 whole? In 3 wholes?”", "“Is the answer greater or less than 3? Why?”", "“Check: multiply.”"],
    routine="Read it as “how many ___ in ___?”. Count the parts in 1 whole. Multiply by the wholes. Check with ×.",
    route=["2 ÷ 1/3: count the thirds in 2 bars.", "3 ÷ 1/4: 3 × 4 = 12, check 12 × 1/4 = 3.", "2 ÷ 1/5 on a number line: count the hops."],
    ido_watch=["<b>Answer less than the whole (3 ÷ 1/4 = 3/4):</b> “How many quarters fit? Count them.”"],
    talk="A reads the problem as “how many ___ in ___?”, B counts the parts. Both check with ×.",
    wedo_watch=["<b>4 ÷ 1/2 = 2 (halving):</b> “Not half of 4. How many halves IN 4?”"],
    stuck="Give paper strips folded into the unit fraction and let students count the parts.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars on the tables.",
    skip="Protect: “how many ___ in ___?” and counting parts. Leave the ★★★ compare problem for later.",
    exits=["3 ÷ 1/5 = 15. Shows: counts unit fractions in wholes.", "4 ÷ 1/3 = 12 pieces. Shows: divides in a story."],
    show="“How many 1/4-cup scoops are in 5 cups?” (20.) “Check: 20 × 1/4 = 5.”",
    stems="“There are ___ ___s in 1 whole. So there are ___ in ___.” “Check: ___ × 1/___ = ___.”",
    support="Fraction bars and paper strips folded into halves, thirds, quarters and fifths.",
)
L["warm_guide"] = warm_guide(["multiply facts", "decimals", "expressions", "long division"], "Give a multiplication chart for boxes 1 and 4 and grid paper for box 2.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find how many unit fractions are in a whole number.",
    point="Divide by a unit fraction: count how many fit. 3 ÷ 1/4 = 12.",
    ell="Pre-teach divide, unit fraction, how many in. Frame: “There are ___ quarters in 1 whole.”",
    student="“How many quarters in 3? 12.” Choral, partner, alone.",
    tier2="Access idea from M.EE.7.NS.2.b (the site's link): use real strips; fold each whole and count the parts aloud.",
    watch="Answers smaller than the whole number. Response: “Small pieces: do many fit or few?”")

finish(L, {
    "prereq": [
        N("We write 1 whole as quarters.", "1 whole cut into 4 equal parts is 4 quarters.", ["1 whole has 4 quarters.", "Write 4."],
          "Frame: “1 whole is ___ quarters.”", "Fold a paper strip into 4.", "Writing 1. Response: “Count the parts in the whole.”",
          tools=[FB(4, 4)], stuck="Gate: fold strips into halves, thirds and quarters."),
        N("We count the thirds in 1 whole.", "3 thirds make 1 whole.", ["Count the parts: 3.", "Write 3."],
          "Frame: “3 thirds make 1 whole.”", "Touch each part as you count.", "Writing 1/3. Response: “How many parts?”", tools=[FB(3, 3)]),
        N("We multiply 5 by 3.", "5 groups of 3.", ["5 groups of 3.", "Write 15."],
          "Frame: “5 times 3 is ___.”", "Multiplication chart, column 5.", "Writing 8 (adding). Response: “Times, not plus.”",
          tools=[{"k": "multchart", "col": 5, "row": 3}]),
    ],
    "ido": [
        N("We find how many thirds are in 2.", "2 wholes, 3 thirds in each: 6.", ["Count the thirds in 1 bar: 3.", "2 bars: 3 + 3 = 6.", "2 ÷ 1/3 = 6."],
          "Frame: “There are 3 thirds in 1 whole. So there are ___ in 2.”", "Touch and count each third.",
          "Writing 2/3. Response: “How many thirds FIT in 2?”", tools=[FB(3, 6, 2), BG(2, 3)], say="“How many thirds in 1 whole? In 2?”"),
        N("We find how many quarters are in 3.", "Each whole has 4 quarters, so 3 wholes have 3 × 4 = 12 quarters.", ["4 quarters in 1 whole.", "3 wholes: 3 × 4 = 12.", "Check: 12 × 1/4 = 3."],
          "Frame: “Check: 12 times 1/4 is 3.”", "Count the quarters on the bars in 4s: 4, 8, 12.",
          "Writing 3/4. Response: “Are the parts small? Do many fit?”", tools=[FB(4, 12, 3), BG(3, 4)], student="“There are 12 quarters in 3.”"),
        N("We count hops of 1/5 from 0 to 2.", "Each whole is 5 hops of 1/5, so 2 wholes are 10 hops.", ["Count the hops to 1: 5.", "Count on to 2: 10.", "2 ÷ 1/5 = 10."],
          "Point to each hop and count aloud.", "Put a counter on each hop.", "Counting the ticks (11). Response: “Count the hops, not the lines.”",
          tools=[NL(2, 5)]),
    ],
    "wedo": [
        N("We find how many halves are in 4.", "2 halves in each whole: 8.", ["Halves in 1 whole: 2.", "4 wholes: 4 × 2 = 8."],
          "Partners: “There are 2 halves in 1 whole. So ___ in 4.”", "Count the halves on the bars.", "Writing 2 (half of 4). Response: “How many halves IN 4?”",
          tools=[FB(2, 8, 4), BG(4, 2)]),
        N("We find how many thirds are in 3.", "Each whole has 3 thirds, so 3 wholes have 3 × 3 = 9 thirds.", ["Thirds in 1 whole: 3.", "3 wholes: 3 × 3 = 9."],
          "Frame: “There are ___ thirds in 3.”", "Count in 3s: 3, 6, 9.", "Writing 1. Response: “Count the thirds.”", tools=[FB(3, 9, 3), BG(3, 3)]),
        N("We find how many people can eat 1/4 cup each from 2 cups.", "Each cup feeds 4 people (4 quarters), so 2 cups feed 2 × 4 = 8.", ["Read: how many quarters in 2?", "4 quarters in 1 cup.", "2 cups: 8."],
          "Pre-teach “cup” with a real cup. Frame: “___ people can eat.”", "Use the bars: 1 bar = 1 cup.", "Writing 1/2. Response: “Each person gets a small part. Many people.”",
          tools=[BG(2, 4, "cups")]),
        N("We find 5 ÷ 1/2 and check.", "Each whole has 2 halves, so 5 wholes have 10 halves. Check: 10 halves = 5.", ["Halves in 1 whole: 2.", "5 wholes: 10.", "Check: 10 × 1/2 = 5."],
          "Frame: “Check: ___ times 1/2 is 5.”", "Draw 5 bars and cut each in 2.", "Writing 2 1/2. Response: “How many halves IN 5?”",
          tools=[BG(5, 2)]),
    ],
    "youdo": [
        N("We find how many fifths are in 1.", "★ 5 fifths in 1 whole.", ["Count the parts: 5.", "Write 5."],
          "Frame: “There are ___ fifths in 1 whole.”", "Touch each part.", "Writing 1/5. Response: “That is one part. How many parts fit in 1 whole?”", tell="“Count the parts in the bar.”", tools=[FB(5, 5)]),
        N("We find how many quarters are in 2.", "★ Each whole has 4 quarters, so 2 wholes have 8.", ["Quarters in 1 whole: 4.", "2 wholes: 8."],
          "Frame: “There are ___ quarters in 2.”", "Count in 4s.", "Writing 2/4. Response: “How many quarters? Count them in both bars.”", tell="“Count the quarters in both bars.”", tools=[FB(4, 8, 2)]),
        N("We find how many halves are in 3.", "★ Each whole has 2 halves, so 3 wholes have 6.", ["Halves in 1 whole: 2.", "3 wholes: 6."],
          "Frame: “There are ___ halves in 3.”", "Count the halves on the bars.", "Writing 1 1/2 (half of 3). Response: “How many halves IN 3?”",
          tell="“÷ 1/2 is not half. Count the halves.”", tools=[FB(2, 6, 3)]),
        N("We count hops of 1/3 from 0 to 4.", "★★ 3 hops to each whole: 12.", ["Hops to 1: 3.", "4 wholes: 4 × 3 = 12."],
          "Point and count the hops.", "Put a counter on each hop.", "Counting ticks (13). Response: “Count the hops.”",
          tell="“Count the hops, not the lines.”", tools=[NL(4, 3)]),
        N("We find 6 ÷ 1/2.", "★★ Each whole has 2 halves, so 6 wholes have 12 halves.", ["Halves in 1 whole: 2.", "6 wholes: 12."],
          "Frame: “There are ___ halves in 6.”", "Draw 6 bars, cut each in 2.", "Writing 3. Response: “Not half of 6. Halves IN 6.”",
          tell="“No picture. Think: how many halves in 1 whole?”", tools=[BG(6, 2)]),
        N("We find how many 1/5 m pieces in 3 m.", "★★ Each meter has 5 pieces of 1/5 m, so 3 meters have 15.", ["Pieces in 1 m: 5.", "3 m: 3 × 5 = 15."],
          "Pre-teach “pieces” with a paper strip. Frame: “There are ___ pieces.”", "Draw 3 bars, cut each in 5.", "Writing 3/5. Response: “Small pieces, so many pieces.”",
          tell="“Draw the ribbon as 3 bars if it helps.”", tools=[BG(3, 5, "m")]),
        N("We find how many cups of 1/6 liter are in 4 liters.", "★★★ Each liter fills 6 cups of 1/6 liter, so 4 liters fill 24.", ["Cups from 1 liter: 6.", "4 liters: 4 × 6 = 24."],
          "Pre-teach “holds” and “liter”. Frame: “Lina fills ___ cups.”", "Draw 4 bars, cut each in 6.", "Writing 4/6. Response: “How many cups from 1 liter?”",
          tell="“Find how many cups from 1 liter first.”", tools=[BG(4, 6, "L")]),
        N("We compare 5 ÷ 1/2 and 5 ÷ 1/3.", "★★★ Thirds are smaller, so more fit: 15 is greater than 10.", ["5 ÷ 1/2 = 10.", "5 ÷ 1/3 = 15.", "Circle 5 ÷ 1/3."],
          "Frame: “Thirds are smaller, so more thirds fit.”", "Fold one strip in halves and one in thirds.", "Circling 5 ÷ 1/2 (1/2 is bigger). Response: “Smaller parts: more fit.”",
          tell="“Work out both. Then compare.”", tools=[BG(5, 2), BG(5, 3)]),
        N("We count hops of 1/8 from 0 to 2.", "★★ Each whole is 8 hops of 1/8, so 2 wholes are 2 × 8 = 16 hops.", ["Hops to 1: 8.", "2 wholes: 2 × 8 = 16."],
          "Point and count the hops. Frame: “There are ___ eighths in 2.”", "Put a counter on each hop.", "Counting the ticks (17). Response: “Count the hops, not the lines.”",
          tell="“Count the hops to 1 first.”", tools=[NL(2, 8)]),
        N("We find how many 1/3-cup bowls are in 6 cups.", "★★★ Each cup fills 3 bowls of 1/3 cup, so 6 cups fill 6 × 3 = 18 bowls.", ["Bowls from 1 cup: 3.", "6 cups: 6 × 3 = 18.", "Check: 18 × 1/3 = 6."],
          "Pre-teach “bowl”. Frame: “There are ___ bowls.”", "Draw 6 bars, cut each in 3.", "Writing 2 (6 ÷ 3). Response: “How many thirds IN 6? Many small parts.”",
          tell="“Find how many bowls from 1 cup first.”", tools=[BG(6, 3, "cups")]),
    ],
    "exit": [
        N("We find how many fifths are in 3.", "Each whole has 5 fifths, so 3 wholes have 15 fifths.", ["Fifths in 1 whole: 5.", "3 wholes: 15."],
          "Remind once: “how many in”.", "Allow the bars.", "Writing 3/5. Response: “How many fifths fit in 3? Count them.” Note who divides the other way.", reveals="Counts unit fractions in wholes."),
        N("We find how many 1/3 m pieces are in 4 m.", "Each meter has 3 pieces of 1/3 m, so 4 meters have 12.", ["Pieces in 1 m: 3.", "4 m: 12."],
          "Read the problem aloud once.", "Allow a drawing.", "Writing 4/3 or 1 1/3. Response: “How many 1/3 m pieces fit in 1 m? In 4 m?” Note who needs the bars.", reveals="Divides by a unit fraction in a story."),
    ],
})
