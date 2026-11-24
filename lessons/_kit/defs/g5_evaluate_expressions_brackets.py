"""G5 · Evaluate expressions with parentheses, brackets and braces. Custom CCSS lesson #25 (5.OA.A.1).
No White Rose step exists. Sources: the CCSS standard, MW4K order-of-operations sheets (nested parentheses,
parentheses / brackets / braces, comparing quantities) reworded and redrawn, and problems made for this class.
Pictures: each grouping layer has its own colour (( ) blue inside, [ ] green middle, { } purple outside), with a tinted
band behind it; orange step badges show the order; a working ladder shows one step per box."""
from lessons import BOX, SBOX, choices, _gd
from defs._g5_expressions import expr, key, ladder_grid, layer_strip, tokens, groups, ev, OPEN
from defs._g5_algebra import vstack

WB = '<span class="box" style="width:40mm"></span>'


def LAD(s, fs=34):
    """the expression, then a box for each layer (innermost first) and the answer: students write each value."""
    return layer_strip(s, fs=fs)


def MODEL(s):
    """teacher model: the expression, then one numbered box per step (rewrite the whole line each time)."""
    return ladder_grid(s, fs=36, per_row=2)


def A(s):
    """answer text for a layer strip: the value of each layer, then the answer."""
    return " · ".join(f"{o} {OPEN[o]} = {v}" for o, v in groups(s)) + f" · Answer {ev(s)}"


def steps_blank(s):
    return [(i, None) for i, x in enumerate(tokens(s)) if x in "+−×÷"]


L = dict(
    id="G5_Evaluate_expressions_with_brackets", warm_h=30, check_h=48,
    tools=["counters", "multchart", "numberline", "grid"],
    grade="Grade 5",
    title="Evaluate expressions with parentheses, brackets and braces",
    ican="I can work out expressions with ( ), [ ] and { }, from the inside out.",
    ccss="5.OA.A.1",
    wrm="Custom CCSS lesson · #25",
    warm_domains=["Number", "Add", "Times", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is the value of the 6?<p class="big">36,250 → {BOX}</p>', a="6,000", slide="What is the value of the 6 in 36,250?"),
             high=dict(q=f'Round to 1 decimal place.<p class="big">5.73 → {BOX}</p>', a="5.7", slide="Round 5.73 to 1 decimal place.")),
        dict(low=dict(q=f'<p class="big">640 + 260 = {BOX}</p>', a="900", slide="640 + 260 = ___"),
             high=dict(q=f'<p class="big">9,100 − 4,350 = {BOX}</p>', a="4,750", slide="9,100 − 4,350 = ___")),
        dict(low=dict(q=f'<p class="big">8 × 7 = {BOX}</p>', a="56", slide="8 × 7 = ___"),
             high=dict(q=f'<p class="big">96 ÷ 8 = {BOX}</p>', a="12", slide="96 ÷ 8 = ___")),
        dict(low=dict(q=f'<p class="big">½ of 50 = {BOX}</p>', a="25", slide="½ of 50 = ___"),
             high=dict(q=f'<p class="big">⅗ of 35 = {BOX}</p>', a="21", slide="⅗ of 35 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">3 + 4 × 2 = {SBOX}</p>', a="11", slide="3 + 4 × 2 = ___"),
        dict(q=f'<p class="big">(3 + 4) × 2 = {SBOX}</p>', a="14", slide="(3 + 4) × 2 = ___"),
        dict(q=f'<p class="big">12 − 6 ÷ 2 = {SBOX}</p>', a="9", slide="12 − 6 ÷ 2 = ___"),
    ],
    intro=dict(
        vocab=[("parentheses", "( ) the inside layer"), ("brackets", "[ ] the middle layer"), ("braces", "{ } the outside layer")],
        svg=vstack(key(), expr("{20 − [2 × (3 + 1)]} ÷ 4", steps=True), gap=14),
        rule="Work from the inside out: ( ) first, then [ ], then { }. Inside each layer: × and ÷ before + and −. Write the value of each layer in its colour box.",
        stem="First I work out the ( ): ___. Then the [ ]: ___. Then the { }: ___.",
    ),
    ido=[
        dict(wide=True, prompt="Work from the inside out. Rewrite the line after each step.", svg=MODEL("2 × [3 + (10 − 4)]"), work="",
             a="2 × [3 + 6] · 2 × 9 · 18",
             notes="Point to the colours: blue ( ) is inside, green [ ] is around it. SAY: 'Inside out. The blue parentheses first: 10 − 4 = 6.' Rewrite: 2 × [3 + 6]. 'Now the green brackets: 3 + 6 = 9.' Rewrite: 2 × 9. 'Last: 18.' One step on each line, and copy everything you did not use."),
        dict(wide=True, prompt="Three layers. Rewrite the line after each step.", svg=MODEL("{20 − [2 × (3 + 1)]} ÷ 4"), work="",
             a="{20 − [2 × 4]} ÷ 4 · {20 − 8} ÷ 4 · 12 ÷ 4 · 3",
             notes="SAY: 'Blue first: 3 + 1 = 4. Green next: 2 × 4 = 8. Purple next: 20 − 8 = 12. Then what is left: 12 ÷ 4 = 3.' Students point to each colour as you say it. Watch for 20 − 2 = 18 (starting on the left)."),
    ],
    wedo=[
        dict(prompt="Work from the inside out. Write the value of each layer.", svg=LAD("[(6 + 4) × 3] − 5"), work="",
             a=A("[(6 + 4) × 3] − 5"),
             notes="Partner A says which layer is next (blue, green, then outside). Partner B writes the new line. Swap each line. 'First I work out the ( ): 10. Then the [ ]: 30.'"),
        dict(prompt="Work from the inside out. Write the value of each layer.", svg=LAD("40 ÷ [2 × (7 − 2)]"), work="",
             a=A("40 ÷ [2 × (7 − 2)]"),
             notes="ASK: 'Can we start with 40 ÷ 2?' (No: the brackets are first.) 7 − 2 = 5, 2 × 5 = 10, 40 ÷ 10 = 4. Check left-to-right error: 40 ÷ 2 = 20 … gives a different answer."),
        dict(prompt="Work out both. Are they equal? Circle = or ≠.",
             svg=vstack(expr("(12 − 4) × 2", blank_answer=True, steps=True), expr("12 − 4 × 2", blank_answer=True, steps=True), gap=14),
             work=f'<p class="frame">(12 − 4) × 2 &nbsp; <b>=</b> &nbsp; or &nbsp; <b>≠</b> &nbsp; 12 − 4 × 2</p>', a="16 and 4. ≠ (not equal)",
             notes="Same numbers, same signs. ASK: 'What is different?' (the parentheses). Top: 8 × 2 = 16. Bottom: × first, 4 × 2 = 8, 12 − 8 = 4. Teach ≠: 'is not equal to'."),
        dict(prompt="Tiny says 3 × [2 + (8 − 6)] = 8. Is Tiny correct?", svg=LAD("3 × [2 + (8 − 6)]"),
             work=choices(["Yes", "No"]), a="No. " + A("3 × [2 + (8 − 6)]") + ". Tiny did 3 × 2 + 2 (left to right).",
             notes="Work it out together on the lines: 8 − 6 = 2, 2 + 2 = 4, 3 × 4 = 12. ASK: 'How did Tiny get 8?' (3 × 2 = 6, + 2 = 8: started on the left and ignored the brackets.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Work it out. Write the value of each layer.", svg=LAD("(5 + 3) × 2"), work="", a=A("(5 + 3) × 2")),
        dict(stars=1, prompt="Work from the inside out.", svg=LAD("[10 − (2 + 3)] × 4"), work="", a=A("[10 − (2 + 3)] × 4")),
        dict(stars=1, prompt="Work from the inside out.", svg=LAD("2 × [12 − (4 + 5)]"), work="", a=A("2 × [12 − (4 + 5)]")),
        dict(stars=2, prompt="Work from the inside out.", svg=LAD("[(9 − 3) × 5] ÷ 3"), work="", a=A("[(9 − 3) × 5] ÷ 3")),
        dict(stars=2, prompt="Three layers. Work from the inside out.", svg=LAD("{50 − [4 × (2 + 3)]} ÷ 3", fs=32), work="",
             a=A("{50 − [4 × (2 + 3)]} ÷ 3")),
        dict(stars=2, prompt="Work out both. Are they equal? Circle = or ≠.",
             svg=vstack(expr("(18 − 6) ÷ 3", blank_answer=True, steps=True), expr("2 × (5 − 3)", blank_answer=True, steps=True), gap=14),
             work=f'<p class="frame"><b>=</b> &nbsp; or &nbsp; <b>≠</b></p>', a="4 and 4. = (equal)"),
        dict(stars=3, prompt="Three layers. Work from the inside out.", svg=LAD("{[(3 + 5) × 2] − 6} × 5", fs=32), work="",
             a=A("{[(3 + 5) × 2] − 6} × 5")),
        dict(stars=3, prompt="Draw ( ) and [ ] to make it true.", svg=expr("2 × 3 + 4 − 1 = 12", fs=40, bands=False),
             work=f'<p class="frame">Check: {WB}</p>', a="2 × [(3 + 4) − 1] = 2 × [7 − 1] = 2 × 6 = 12 (2 × (3 + 4 − 1) also works)"),
    ],
    exit=[
        dict(wide=True, prompt="Work from the inside out: [(8 + 2) × 3] − 4", svg=LAD("[(8 + 2) × 3] − 4"), work="", a=A("[(8 + 2) × 3] − 4")),
        dict(wide=True, prompt="Work from the inside out: {24 ÷ [2 × (1 + 2)]} + 5", svg=LAD("{24 ÷ [2 × (1 + 2)]} + 5", fs=32), work="",
             a=A("{24 ÷ [2 × (1 + 2)]} + 5")),
    ],
)

# ---------- Awsaj custom guide in Guide D format (5.OA.A.1), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Grouping symbols tell us what to do first: work from the inside out, ( ) then [ ] then { }, using × ÷ before + − inside each layer, and write one step in each box.</p>
<div class="dnm"><b>Do not miss:</b> the innermost group is always first, whatever symbol it uses. After each step, rewrite the whole expression: copy everything you did not use.</div>
<h4>Key model</h4><p>Colour layers: ( ) blue inside, [ ] green middle, { } purple outside, with a tinted band behind each layer. The working ladder: one shorter expression per line.</p>
<h4>Standard</h4><p>CCSS 5.OA.A.1: use parentheses, brackets, or braces in numerical expressions, and evaluate expressions with these symbols. Builds on Order of operations (WRM Y6 Aut B2 Step 15).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, times, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× before +: 3 + 4 × 2 = 11.</li><li>Parentheses first: (3 + 4) × 2 = 14.</li><li>÷ before −: 12 − 6 ÷ 2 = 9.</li></ul>
<div class="dnm"><b>Gate:</b> if one layer of parentheses is not secure (B), stay with one layer today: the ★ problems and the ( ) lines of each ladder. Use counters to show (3 + 4) × 2 as 2 rows of 7.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>parentheses</b> = ( ), the inside layer</li><li><b>brackets</b> = [ ], the middle layer</li><li><b>braces</b> = { }, the outside layer</li></ul>
<h4>Teacher words</h4><ul><li>“Which layer is inside? Start there.”</li><li>“Work it out, then rewrite the whole line.”</li><li>“What did you not use? Copy it down.”</li><li>“Which colour is next?”</li></ul>
<h4>Routine</h4><p>Read it, find the inside layer (blue), work it out, rewrite the line, next layer, repeat. Check: one number left.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show the colour key: blue inside, green middle, purple outside.</li><li>Two layers: 2 × [3 + (10 − 4)], one step per box.</li><li>Three layers: {20 − [2 × (3 + 1)]} ÷ 4.</li><li>Then We Do: compare with and without parentheses (= or ≠), and fix an error.</li></ol>
<h4>Watch for</h4><ul><li><b>Starting on the left:</b> “Which layer is inside?”</li><li><b>Dropping numbers when rewriting:</b> “Copy everything you did not use.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the next layer and its calculation, partner B writes the new line; swap. Stem: “First I work out the ( ): ___. Then the [ ]: ___.”</p>
<h4>Watch for</h4><ul><li><b>Treating [ ] as a different operation:</b> brackets are grouping, like parentheses, just the next layer out.</li><li><b>Removing brackets too early:</b> keep [ ] until there is one number inside.</li></ul>
<h4>If stuck</h4><p>Cover all but the blue layer with a finger. Work only that, then uncover the next layer.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Coloured pencils (blue, green, purple) help students trace each layer.</p>
<h4>Skip if overloaded</h4><p>Protect: one and two layers, inside out, one step per box. Reduce or skip: the three-layer ★★★ problem and drawing brackets.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>[(8 + 2) × 3] − 4 = 26. Shows: two layers, inside out.</li><li>{24 ÷ [2 × (1 + 2)]} + 5 = 9. Shows: three layers, and ÷ inside a group.</li></ul>
<h4>Show call</h4><p>Show Tiny's 3 × [2 + (8 − 6)] = 8 beside the correct ladder (12). “Where did Tiny start? Where should he start?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I work out the ( ): ___. Then the [ ]: ___. Then the { }: ___.”</p><h4>Support</h4><p>Each ladder gives one box per step. The colour key is on the Learn page.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a place value chart and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="× before + (yesterday's order of operations).", watch="3 + 4 = 7, × 2 = 14.", say="“× or + first?”"),
    _gd(point="Parentheses first.", say="“What is inside the parentheses?”", stuck="Gate: if this is not secure, stay with one layer today."),
    _gd(point="÷ before −.", watch="12 − 6 = 6, ÷ 2 = 3."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Grouping symbols are layers. Work from the inside out: ( ), then [ ], then { }.",
                       ell="Pre-teach 3 words only: parentheses, brackets, braces. Point to each colour as you say the word: blue inside, green middle, purple outside.",
                       student="“First I work out the ( ): ___. Then the [ ]: ___. Then the { }: ___.” Rehearse: choral, partner, on your own.",
                       tier2="Access (EE-style): show layers with real cups: a small cup inside a bigger cup inside a box. Open the smallest first. One step per box, with a box for each line.")
for p, g in zip(L["ido"], [
    _gd(point="Two layers: ( ) inside [ ]. Inside out, one step per box.", say="“Blue first. Work it out. Rewrite the whole line.”", student="“First I work out the ( ): 6. Then the [ ]: 9.”",
        ell="Point to each colour before you say it.", watch="2 × 3 = 6 first (starting on the left)."),
    _gd(point="Three layers: ( ) inside [ ] inside { }, then the ÷ outside.", say="“Which colour is next?”", tier2="Cover all but the blue layer, then uncover.",
        watch="Dropping the ÷ 4 when rewriting: “Copy everything you did not use.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Parentheses inside brackets, then − outside.", student="“First I work out the ( ): 10. Then the [ ]: 30. Then 30 − 5 = 25.”", ell="Partner A says the layer, partner B writes."),
    _gd(point="The ÷ waits outside until the brackets are one number.", say="“Can we start with 40 ÷ 2?”", watch="40 ÷ 2 = 20 first (left to right)."),
    _gd(point="Parentheses change the value: 16 ≠ 4.", say="“What is different? Prove it.”", ell="Teach ≠ as “is not equal to”.", reveals="Understands grouping changes the order, so the value."),
    _gd(point="Find the error: Tiny ignored the brackets.", say="“How did Tiny get 8?”", student="“Tiny is wrong. The ( ) is first, so it is 12.”", reveals="Can explain the inside-out rule."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ One layer: parentheses first.", watch="5 + 6 = 11 (× first, ignoring parentheses)."),
    _gd(point="★ Two layers: ( ) inside [ ].", tier2="Trace the blue layer with a blue pencil first."),
    _gd(point="★ Two layers with − inside the brackets.", watch="2 × 12 first."),
    _gd(point="★★ Two layers then ÷ outside.", watch="Forgetting the ÷ 3."),
    _gd(point="★★ Three layers, then ÷.", watch="Dropping a number when rewriting.", stuck="Cover all but the blue layer."),
    _gd(point="★★ Compare two expressions: both are 4, so =.", reveals="Different expressions can have the same value.", ell="= is equal, ≠ is not equal."),
    _gd(point="★★★ Three layers, then × outside.", tier2="Skip if overloaded.", watch="Removing the braces before they hold one number."),
    _gd(point="★★★ Insert grouping symbols to make a target.", say="“Try it, then check by working it out.”", reveals="Uses grouping to control the order (5.OA.A.1 “use parentheses”).", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Two layers: 10, 30, 26.", reveals="Works inside out. Students who write 38 (8 + 2 × 3 … ) ignored the grouping."),
    _gd(point="Three layers with ÷ inside a group: 3, 6, 4, 9.", reveals="Handles three layers. Students who stop at 4 forgot the + 5 outside."),
]): p["guide"] = g
