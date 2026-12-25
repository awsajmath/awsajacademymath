"""G5 · Divide a whole number by a unit fraction. Custom CCSS lesson (5.NF.B.7, 5.NF.B.7.B, 5.NF.B.7.C), batch 5.
No White Rose step. Sources: the CCSS standard (interpret division of a whole number by a unit fraction, e.g. 4 ÷ (1/5)
with a visual fraction model; use the relationship between multiplication and division: 4 ÷ (1/5) = 20 because
20 × (1/5) = 4; solve real-world problems, e.g. how many 1/3-cup servings are in 2 cups of raisins). The site data
refers to M.EE.7.NS.2.b for access ideas; Tier 2 notes use bars cut into unit fractions and counting.
Pictures: whole bars cut into equal parts and a number line with jumps of a unit fraction, our own."""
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
        dict(q=f'Round 6,482 to the nearest hundred.<p class="big">{BOX}</p>', a="6,500", slide="Round 6,482 to the nearest hundred.", strand="Place value", when="last term"),
        dict(q=f'How many minutes from 1:50 to 2:35?<p class="frame">{BOX} minutes</p>', a="45 minutes", slide="How many minutes from 1:50 to 2:35?", strand="Time", when="last term"),
        dict(q=f'A rectangle is 9 cm long and 4 cm wide. Find the perimeter.<p class="frame">{BOX} cm</p>', a="26 cm",
             slide="A rectangle is 9 cm long and 4 cm wide. Find the perimeter.", strand="Measurement", when="last term"),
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
        dict(prompt="Find how many quarters are in 3. Then check.", svg=whole_bars(3, 4), work=frame(f'3 ÷ 1/4 = {BOX}') + frame(f'{BOX} × 1/4 = 3'), a="12; 12 × 1/4 = 3"),
        dict(prompt="Count the jumps of 1/5 from 0 to 2.", svg=num_line_frac(2, 5), work=frame(f'2 ÷ 1/5 = {BOX}'), a="10"),
    ],
    wedo=[
        dict(prompt="Find how many halves are in 4.", svg=whole_bars(4, 2), work=frame(f'4 ÷ 1/2 = {BOX}'), a="8"),
        dict(prompt="Find how many thirds are in 3.", svg=whole_bars(3, 3), work=frame(f'3 ÷ 1/3 = {BOX}'), a="9"),
        dict(prompt="There are 2 cups of rice. Each person eats 1/4 cup. Find the number of people.", svg=whole_bars(2, 4, W=560, h=80),
             work=frame(f'{BOX} people'), a="8 people (2 ÷ 1/4 = 8)"),
        dict(prompt="Complete. Then check.", work=frame(f'5 ÷ 1/2 = {BOX}') + frame(f'{BOX} × 1/2 = 5'), a="10; 10 × 1/2 = 5"),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many fifths are in 1.", svg=whole_bars(1, 5), work=frame(f'1 ÷ 1/5 = {BOX}'), a="5"),
        dict(stars=1, prompt="Find how many quarters are in 2.", svg=whole_bars(2, 4), work=frame(f'2 ÷ 1/4 = {BOX}'), a="8"),
        dict(stars=1, prompt="Find how many halves are in 3.", svg=whole_bars(3, 2), work=frame(f'3 ÷ 1/2 = {BOX}'), a="6"),
        dict(stars=2, wide=True, prompt="Count the jumps of 1/3 from 0 to 4.", svg=num_line_frac(4, 3, W=720), work=frame(f'4 ÷ 1/3 = {BOX}'), a="12"),
        dict(stars=2, prompt="Complete.", work=f'<p class="big">6 ÷ 1/2 = {BOX}</p>', a="12"),
        dict(stars=2, prompt="A ribbon is 3 m long. Each piece is 1/5 m long. Find the number of pieces.", work=frame(f'{BOX} pieces'),
             a="15 pieces (3 ÷ 1/5 = 15)"),
        dict(stars=3, prompt="Lina has 4 liters of juice. Each cup holds 1/6 liter. Find the number of cups.", work=frame(f'{BOX} cups'),
             a="24 cups (4 ÷ 1/6 = 24)"),
        dict(stars=3, prompt="1. Complete. 2. Circle the greater answer.", work=frame(f'5 ÷ 1/2 = {BOX}') + frame(f'5 ÷ 1/3 = {BOX}') + choices(["5 ÷ 1/2", "5 ÷ 1/3"]),
             a="5 ÷ 1/3 (15 is greater than 10: thirds are smaller, so more fit)"),
        dict(stars=2, wide=True, prompt="Count the jumps of 1/8 from 0 to 2.", svg=num_line_frac(2, 8, W=720), work=frame(f'2 ÷ 1/8 = {BOX}'), a="16"),
        dict(stars=3, wide=True, prompt="There are 6 cups of rice. Each bowl gets 1/3 cup. Find the number of bowls.", work=frame(f'{BOX} bowls'),
             a="18 bowls (6 ÷ 1/3 = 18)"),
    ],
    exit=[
        dict(prompt="Find how many fifths are in 3.", svg=whole_bars(3, 5, W=560, h=50), work=frame(f'3 ÷ 1/5 = {BOX}'), a="15"),
        dict(prompt="Omar has 4 m of rope. Each piece is 1/3 m long. Find the number of pieces.", work=frame(f'{BOX} pieces'), a="12 pieces (4 ÷ 1/3 = 12)"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 5.NF.B.7.B, 5.NF.B.7.C"
L["guide_url"] = ""
L["guide"] = guide(
    one="Dividing a whole number by a unit fraction asks how many of that fraction fit: 3 ÷ 1/4 = 12 because 1 whole has 4 quarters.",
    dnm="read ÷ 1/4 as “how many quarters in”. The answer is greater than the whole number. Check with multiplication: 12 × 1/4 = 3.",
    model="Whole bars side by side, each cut into equal parts; count the parts. Then a number line with jumps of the unit fraction.",
    avoid="“Dividing always makes smaller.” Halving instead (3 ÷ 1/2 is not 1 1/2).",
    strands=["multiply facts", "place value", "time", "measurement"],
    checks=["1 = 4/4.", "3 thirds make 1 whole.", "5 × 3 = 15."],
    gate="if students cannot say how many unit fractions make 1 whole, fold paper strips into halves, thirds and quarters first.",
    vocab=[("divide", "split into equal groups"), ("unit fraction", "a fraction with numerator 1"), ("how many in", "how many groups fit")],
    words=["“How many quarters in 1 whole? In 3 wholes?”", "“Is the answer greater or less than 3? Why?”", "“Check: multiply.”"],
    routine="Read it as “how many ___ in ___?”. Count the parts in 1 whole. Multiply by the wholes. Check with ×.",
    route=["2 ÷ 1/3: count the thirds in 2 bars.", "3 ÷ 1/4: 3 × 4 = 12, check 12 × 1/4 = 3.", "2 ÷ 1/5 on a number line: count the jumps."],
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
L["warm_guide"] = warm_guide(["multiply facts", "place value", "time", "measurement"], "Give a multiplication chart for box 1, a number line for box 2, a clock for box 3 and grid paper for box 4.")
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
        N("We count jumps of 1/5 from 0 to 2.", "Each whole is 5 jumps of 1/5, so 2 wholes are 10 jumps.", ["Count the jumps to 1: 5.", "Count on to 2: 10.", "2 ÷ 1/5 = 10."],
          "Point to each jump and count aloud.", "Put a counter on each jump.", "Counting the tick marks (11). Response: “Count the jumps, not the lines.”",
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
        N("We count jumps of 1/3 from 0 to 4.", "★★ 3 jumps to each whole: 12.", ["Jumps to 1: 3.", "4 wholes: 4 × 3 = 12."],
          "Point and count the jumps.", "Put a counter on each jump.", "Counting tick marks (13). Response: “Count the jumps.”",
          tell="“Count the jumps, not the lines.”", tools=[NL(4, 3)]),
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
        N("We count jumps of 1/8 from 0 to 2.", "★★ Each whole is 8 jumps of 1/8, so 2 wholes are 2 × 8 = 16 jumps.", ["Jumps to 1: 8.", "2 wholes: 2 × 8 = 16."],
          "Point and count the jumps. Frame: “There are ___ eighths in 2.”", "Put a counter on each jump.", "Counting the tick marks (17). Response: “Count the jumps, not the lines.”",
          tell="“Count the jumps to 1 first.”", tools=[NL(2, 8)]),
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


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))
_sup(L, {
    "prereq": [
        (None, ["Fold a paper strip into 4 equal parts.", "Count the parts: 4 quarters.", "4 quarters cover the whole strip."],
         ["Draw a bar cut into 4 equal parts.", "Label each part one quarter. Count: 4."], "“1 whole is 4 quarters: 4 equal parts.”"),
        (None, ["Fold a strip into 3 equal parts.", "Touch and count each third: 3."], ["Draw a bar in 3 equal parts.", "Count the parts: 3."], "“3 thirds make 1 whole.”"),
        (None, ["Make 5 groups of 3 cubes.", "Count in 3s: 3, 6, 9, 12, 15."], ["Draw an array 5 rows of 3.", "Count the dots: 15."], "“5 × 3 is 5 equal groups of 3.”"),
    ],
    "ido": [
        (None, ["Take 2 strips. Fold each into 3 equal parts.", "Count all the thirds: 3, then 6."], ["Draw 2 bars, each cut into 3.", "Number the parts 1 to 6."], "“Division asks: how many thirds fit in 2? 6 fit.”"),
        (None, ["Take 3 strips. Fold each into 4.", "Count the quarters in 4s: 4, 8, 12.", "Put 12 quarters back: they make 3 wholes."], ["Draw 3 bars cut into quarters.", "Write 4 under each bar: 4 + 4 + 4 = 12."], "“Each whole holds 4 quarters. 3 wholes hold 12. Check: 12 quarters is 3.”"),
        (None, ["Lay 2 paper strips of 1 m end to end on the floor.", "Step in steps of one fifth; count the steps: 10."], ["Draw a number line 0 to 2 in fifths.", "Draw a jump for each fifth. Count the hops: 10."], "“5 jumps make 1 whole. 2 wholes is 10 jumps.”"),
    ],
    "wedo": [
        (None, ["Take 4 strips. Fold each in half.", "Count the halves: 2, 4, 6, 8."], ["Draw 4 bars, each cut in 2.", "Count the parts: 8."], "“Not half of 4. How many halves fit IN 4? 8.”"),
        (None, ["Take 3 strips. Fold each into thirds.", "Count in 3s: 3, 6, 9."], ["Draw 3 bars in thirds.", "Count the parts: 9."], "“3 thirds in each whole. 3 wholes: 9 thirds.”"),
        (None, ["Use 2 real cups and a quarter-cup scoop with rice or sand.", "Scoop each cup out: 4 scoops a cup.", "Count the scoops: 8 people."], ["Draw 2 bars (cups), each cut into 4.", "Each part is one person: 8."], "“Each person eats one quarter. 2 cups have 8 quarters, so 8 people.”"),
        ([BG(5, 2), FB(2, 10, 5)], ["Take 5 strips. Fold each in half.", "Count the halves: 10.", "Put 10 halves together: 5 wholes. Check done."], ["Draw 5 bars cut in 2.", "Count: 10. Then 10 × one half = 5."], "“Multiplication checks division: 10 halves make 5.”"),
    ],
    "youdo": [
        (None, ["Fold a strip into 5 equal parts.", "Count the fifths: 5."], ["Draw a bar in 5 parts.", "Count the parts."], "“5 fifths fill 1 whole.”"),
        (None, ["Fold 2 strips into quarters.", "Count: 4, 8."], ["Draw 2 bars in quarters.", "Count the parts: 8."], "“4 quarters in each whole, 2 wholes: 8.”"),
        (None, ["Fold 3 strips in half.", "Count the halves: 6."], ["Draw 3 bars cut in 2.", "Count the parts: 6."], "“How many halves fit in 3? 6.”"),
        (None, ["Lay 4 strips in a line, each folded in 3.", "Put a counter on each third: 12 counters."], ["Number line 0 to 4 in thirds.", "Jump and count: 3, 6, 9, 12."], "“3 jumps to each whole. 4 wholes: 12 jumps.”"),
        ([BG(6, 2), FB(2, 12, 6)], ["Take 6 strips. Fold each in half.", "Count the halves: 12."], ["Draw 6 bars cut in 2.", "Count in 2s: 2, 4 ... 12."], "“2 halves in each whole. 6 wholes: 12 halves.”"),
        ([BG(3, 5, "m"), FB(5, 15, 3)], ["Take 3 strips of 1 m (or 3 paper strips).", "Fold each into 5 equal pieces.", "Count the pieces: 15."], ["Draw 3 bars, 1 m each, cut into 5.", "Count: 5, 10, 15."], "“Each meter makes 5 pieces. 3 meters make 15.”"),
        ([BG(4, 6, "L"), FB(6, 24, 4)], ["Use 4 bottles of 1 liter and small cups of one sixth of a liter (or 4 strips folded into 6).", "Count the cups from 1 liter: 6.", "4 liters: 6, 12, 18, 24."], ["Draw 4 bars cut into 6.", "Count in 6s: 24."], "“Each liter fills 6 cups. 4 liters fill 24.”"),
        ([BG(5, 2), BG(5, 3), {"k": "fractionlines", "dens": [2, 3]}], ["Fold 5 strips in halves: 10 parts.", "Fold 5 strips in thirds: 15 parts.", "Compare: thirds are smaller, so more fit."], ["Draw a bar in halves and a bar in thirds.", "The thirds are smaller parts."], "“Smaller parts: more fit. 15 is greater than 10.”"),
        (None, ["Lay 2 strips in a line, each folded in 8.", "Put a counter on each eighth: 16."], ["Number line 0 to 2 in eighths.", "Jump and count: 8, then 16."], "“8 jumps to each whole. 2 wholes: 16 jumps.”"),
        ([BG(6, 3, "cups"), FB(3, 18, 6)], ["Use 6 cups and a third-cup scoop (or 6 strips folded in 3).", "3 scoops from each cup.", "Count: 3, 6 ... 18 bowls."], ["Draw 6 bars cut into 3.", "Count in 3s: 18."], "“Each cup fills 3 bowls. 6 cups fill 18.”"),
    ],
    "exit": [
        ([BG(3, 5), FB(5, 15, 3)], ["Fold 3 strips into fifths.", "Count the fifths: 5, 10, 15."], ["Draw 3 bars cut into 5.", "Count the parts: 15."], "“5 fifths in each whole. 3 wholes: 15.”"),
        ([BG(4, 3, "m"), FB(3, 12, 4)], ["Take 4 strips (4 m of rope).", "Fold each into 3 pieces.", "Count the pieces: 12."], ["Draw 4 bars, 1 m each, cut into 3.", "Count in 3s: 12."], "“Each meter makes 3 pieces. 4 meters make 12.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 7 × 6.", ["Think 5 × 6 = 30.", "Add 2 × 6 = 12.", "Write 42."],
       "7 groups of 6 is 5 groups of 6 and 2 more groups of 6.", "Frame: “7 times 6 is ___.”", "Multiplication chart: column 6, down to row 7.",
       "Writing 36 or 48. Response: “5 sixes is 30. 2 more sixes?”", [{"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "array", "rows": 7, "cols": 6}],
       (["Make 7 rows of 6 counters.", "Count in 6s: 6, 12 ... 42."], ["Draw an array 7 rows of 6.", "Split it: 5 rows (30) and 2 rows (12)."], "“7 × 6 is 7 equal groups of 6.”")),
    _W("In this box we round 6,482 to the nearest hundred.", ["Find the hundreds before and after: 6,400 and 6,500.", "Look at the tens: 8 tens.", "Closer to 6,500. Write 6,500."],
       "6,482 is between 6,400 and 6,500. It is closer to 6,500, because 82 is more than half of 100.", "Frame: “6,482 is closer to ___.”", "Number line 6,400 to 6,500.",
       "Writing 6,400 or 6,480. Response: “Hundreds only. Which hundred is closer?”",
       [{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6482]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6482}],
       (["Show 6,482 with place value counters.", "Ask: 64 hundreds or 65 hundreds? 82 is more than 50."], ["Draw a line from 6,400 to 6,500 with 6,450 in the middle.", "Mark 6,482: past the middle."], "“Past the middle, so we round up to 6,500.”")),
    _W("In this box we find the time from 1:50 to 2:35.", ["Count on from 1:50 to 2:00: 10 minutes.", "Count on from 2:00 to 2:35: 35 minutes.", "Add: 45 minutes."],
       "We bridge to the hour because an hour has 60 minutes, not 100.", "Frame: “From 1:50 to 2:35 is ___ minutes.”", "A clock and a time number line.",
       "Writing 85 (2:35 − 1:50 as numbers). Response: “Stop at 2:00 first.”",
       [{"k": "clock", "time": "1:50", "to": "2:35"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[0, 10, "to 2:00"], [10, 45, "to 2:35"]]}],
       (["Set a clock to 1:50.", "Move the minute hand to 2:00: 10 minutes.", "Move on to 2:35: 35 more. 45 in all."], ["Draw a time line 1:50, 2:00, 2:35.", "Label the jumps 10 and 35."], "“Jump to the hour first, then on.”")),
    _W("In this box we find the perimeter of a rectangle.", ["The sides are 9, 4, 9 and 4 cm.", "Add: 9 + 4 + 9 + 4 = 26.", "Write 26 cm."],
       "Perimeter is the distance all the way around. A rectangle has 2 long sides and 2 short sides.", "Frame: “The perimeter is ___ cm.”", "Draw the rectangle on grid paper and label all 4 sides.",
       "Writing 36 (the area) or 13 (only 2 sides). Response: “Walk your finger around. How many sides?”",
       [{"k": "grid", "cols": 11, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 4, 9, 4], "answer": 26, "unit": "cm"}],
       (["Make the rectangle with straws: 9 cm, 4 cm, 9 cm, 4 cm.", "Lay the straws in a line and measure: 26 cm."], ["Draw a 9 by 4 rectangle on grid paper.", "Write each side length and add."], "“Perimeter is all 4 sides added.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar barmodel numberline paperfold fractionlines (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "array", "rows": 7, "cols": 6}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}],
        [{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6482]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6482}, {"k": "zoomline", "n": "6482", "round": "100"}],
        [{"k": "clock", "time": "1:50", "to": "2:35"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[0, 10, "to 2:00"], [10, 45, "to 2:35"]]}, {"k": "timeline", "start": "1:50", "end": "2:35", "ticks": 5}],
        [{"k": "grid", "cols": 11, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [9, 4, 9, 4], "answer": 26, "unit": "cm"}, {"k": "array", "rows": 6, "cols": 11, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4", "show": "?", "answer": "4/4"}]}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}],
        [{"k": "fractionbar", "den": 3, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "3/3", "show": "?", "answer": "3/3"}]}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3}],
        [{"k": "multchart", "col": 5, "row": 3}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}, {"k": "barmodel", "mode": "group", "total": 2, "each": "1/3", "groups": "?", "unit": "", "answer": 6}, {"k": "numberline", "from": 0, "to": 2, "den": 3, "labels": "ends", "marks": [{"at": "6/3", "show": "?", "answer": "6/3"}]}],
        [{"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/4", "groups": "?", "unit": "", "answer": 12}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "12/4", "show": "?", "answer": "12/4"}]}],
        [{"k": "fractionbar", "den": 5, "shaded": 10, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""], [0.6, 0.8, ""], [0.8, 1.0, ""], [1.0, 1.2, ""], [1.2, 1.4, ""], [1.4, 1.6, ""], [1.6, 1.8, ""], [1.8, 2.0, ""]]}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 2, "shaded": 8, "bars": 4}, {"k": "barmodel", "mode": "group", "total": 4, "each": "1/2", "groups": "?", "unit": "", "answer": 8}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "labels": "ends", "marks": [{"at": "8/2", "show": "?", "answer": "8/2"}]}],
        [{"k": "fractionbar", "den": 3, "shaded": 9, "bars": 3}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/3", "groups": "?", "unit": "", "answer": 9}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "9/3", "show": "?", "answer": "9/3"}]}],
        [{"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}, {"k": "barmodel", "mode": "group", "total": 2, "each": "1/4", "groups": "?", "unit": "cups", "answer": 8}, {"k": "barbuilder", "target": {"mode": "group", "total": 2, "each": "1/4", "groups": "?", "unit": "cups", "answer": 8, "k": "barmodel"}}],
        [{"k": "fractionbar", "den": 2, "shaded": 10, "bars": 5}, {"k": "barmodel", "mode": "group", "total": 5, "each": "1/2", "groups": "?", "unit": "", "answer": 10}, {"k": "paperfold", "shape": "strip", "parts": 2}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 5, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "5/5", "show": "?", "answer": "5/5"}]}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 5}],
        [{"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "8/4", "show": "?", "answer": "8/4"}]}, {"k": "paperfold", "shape": "strip", "parts": 4}],
        [{"k": "fractionbar", "den": 2, "shaded": 6, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 2, "labels": "ends", "marks": [{"at": "6/2", "show": "?", "answer": "6/2"}]}, {"k": "paperfold", "shape": "strip", "parts": 2}],
        [{"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3, "jumps": [[0.0, 0.3333333333333333, ""], [0.3333333333333333, 0.6666666666666666, ""], [0.6666666666666666, 1.0, ""], [1.0, 1.3333333333333333, ""], [1.3333333333333333, 1.6666666666666667, ""], [1.6666666666666667, 2.0, ""], [2.0, 2.3333333333333335, ""], [2.3333333333333335, 2.6666666666666665, ""], [2.6666666666666665, 3.0, ""], [3.0, 3.3333333333333335, ""], [3.3333333333333335, 3.6666666666666665, ""], [3.6666666666666665, 4.0, ""]]}],
        [{"k": "fractionbar", "den": 2, "shaded": 12, "bars": 6}, {"k": "barmodel", "mode": "group", "total": 6, "each": "1/2", "groups": "?", "unit": "", "answer": 12}, {"k": "paperfold", "shape": "strip", "parts": 2}],
        [{"k": "fractionbar", "den": 5, "shaded": 15, "bars": 3}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/5", "groups": "?", "unit": "m", "answer": 15}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "15/5", "show": "?", "answer": "15/5"}]}],
        [{"k": "fractionbar", "den": 6, "shaded": 24, "bars": 4}, {"k": "barmodel", "mode": "group", "total": 4, "each": "1/6", "groups": "?", "unit": "L", "answer": 24}, {"k": "numberline", "from": 0, "to": 4, "den": 6, "labels": "ends", "marks": [{"at": "24/6", "show": "?", "answer": "24/6"}]}],
        [{"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "barmodel", "mode": "group", "total": 5, "each": "1/2", "groups": "?", "unit": "", "answer": 10}, {"k": "fractionlines", "dens": [2, 3]}],
        [{"k": "fractionbar", "den": 8, "shaded": 16, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "jumps": [[0.0, 0.125, ""], [0.125, 0.25, ""], [0.25, 0.375, ""], [0.375, 0.5, ""], [0.5, 0.625, ""], [0.625, 0.75, ""], [0.75, 0.875, ""], [0.875, 1.0, ""], [1.0, 1.125, ""], [1.125, 1.25, ""], [1.25, 1.375, ""], [1.375, 1.5, ""], [1.5, 1.625, ""], [1.625, 1.75, ""], [1.75, 1.875, ""], [1.875, 2.0, ""]]}],
        [{"k": "fractionbar", "den": 3, "shaded": 18, "bars": 6}, {"k": "barmodel", "mode": "group", "total": 6, "each": "1/3", "groups": "?", "unit": "cups", "answer": 18}, {"k": "paperfold", "shape": "strip", "parts": 3}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 5, "shaded": 15, "bars": 3}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/5", "groups": "?", "unit": "", "answer": 15}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "15/5", "show": "?", "answer": "15/5"}]}],
        [{"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, {"k": "barmodel", "mode": "group", "total": 4, "each": "1/3", "groups": "?", "unit": "m", "answer": 12}, {"k": "numberline", "from": 0, "to": 4, "den": 3, "labels": "ends", "marks": [{"at": "12/3", "show": "?", "answer": "12/3"}]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 42, "rows": 6}, {"k": "array", "rows": 7, "cols": 6}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6482}, {"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": [6400, 6450, 6500], "marks": [6482]}),
        ({"k": "clock", "time": "1:50", "to": "2:35"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[0, 10, "to 2:00"], [10, 45, "to 2:35"]]}),
        ({"k": "areatiles", "cols": 11, "rows": 6}, {"k": "grid", "cols": 11, "rows": 6}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "fractionbar", "den": 4, "shaded": 4}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 3}, {"k": "fractionbar", "den": 3, "shaded": 3}),
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "barmodel", "mode": "group", "total": 2, "each": "1/3", "groups": "?", "unit": "", "answer": 6}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/4", "groups": "?", "unit": "", "answer": 12}),
        ({"k": "fractionbar", "den": 5, "shaded": 10, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""], [0.6, 0.8, ""], [0.8, 1.0, ""], [1.0, 1.2, ""], [1.2, 1.4, ""], [1.4, 1.6, ""], [1.6, 1.8, ""], [1.8, 2.0, ""]]}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "barmodel", "mode": "group", "total": 4, "each": "1/2", "groups": "?", "unit": "", "answer": 8}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/3", "groups": "?", "unit": "", "answer": 9}),
        ({"k": "barmodel", "mode": "group", "total": 2, "each": "1/4", "groups": "?", "unit": "cups", "answer": 8}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "barmodel", "mode": "group", "total": 5, "each": "1/2", "groups": "?", "unit": "", "answer": 10}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 5}, {"k": "fractionbar", "den": 5, "shaded": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "fractionbar", "den": 2, "shaded": 6, "bars": 3}),
        ({"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3, "jumps": [[0.0, 0.3333333333333333, ""], [0.3333333333333333, 0.6666666666666666, ""], [0.6666666666666666, 1.0, ""], [1.0, 1.3333333333333333, ""], [1.3333333333333333, 1.6666666666666667, ""], [1.6666666666666667, 2.0, ""], [2.0, 2.3333333333333335, ""], [2.3333333333333335, 2.6666666666666665, ""], [2.6666666666666665, 3.0, ""], [3.0, 3.3333333333333335, ""], [3.3333333333333335, 3.6666666666666665, ""], [3.6666666666666665, 4.0, ""]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "barmodel", "mode": "group", "total": 6, "each": "1/2", "groups": "?", "unit": "", "answer": 12}),
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/5", "groups": "?", "unit": "m", "answer": 15}),
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "barmodel", "mode": "group", "total": 4, "each": "1/6", "groups": "?", "unit": "L", "answer": 24}),
        ({"k": "fractionstrips", "dens": [1, 2, 3]}, {"k": "barmodel", "mode": "group", "total": 5, "each": "1/2", "groups": "?", "unit": "", "answer": 10}),
        ({"k": "fractionbar", "den": 8, "shaded": 16, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "jumps": [[0.0, 0.125, ""], [0.125, 0.25, ""], [0.25, 0.375, ""], [0.375, 0.5, ""], [0.5, 0.625, ""], [0.625, 0.75, ""], [0.75, 0.875, ""], [0.875, 1.0, ""], [1.0, 1.125, ""], [1.125, 1.25, ""], [1.25, 1.375, ""], [1.375, 1.5, ""], [1.5, 1.625, ""], [1.625, 1.75, ""], [1.75, 1.875, ""], [1.875, 2.0, ""]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "barmodel", "mode": "group", "total": 6, "each": "1/3", "groups": "?", "unit": "cups", "answer": 18}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "barmodel", "mode": "group", "total": 3, "each": "1/5", "groups": "?", "unit": "", "answer": 15}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "barmodel", "mode": "group", "total": 4, "each": "1/3", "groups": "?", "unit": "m", "answer": 12}),
    ],
})
