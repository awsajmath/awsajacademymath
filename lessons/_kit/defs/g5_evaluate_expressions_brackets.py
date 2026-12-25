"""G5 · Evaluate expressions with parentheses, brackets and braces. Custom CCSS lesson #54 (5.OA.A.1).
No White Rose step exists. Sources: the CCSS standard, MW4K order-of-operations sheets (nested parentheses,
parentheses / brackets / braces, comparing quantities) reworded and redrawn, and problems made for this class.
Pictures: each grouping layer has its own color (( ) blue inside, [ ] green middle, { } purple outside), with a tinted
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
    return "; ".join(f"{o} {OPEN[o]} = {v}" for o, v in groups(s)) + f"; Answer {ev(s)}"   # picture fixes (G5): ";" not "·" (reads as times)


def steps_blank(s):
    return [(i, None) for i, x in enumerate(tokens(s)) if x in "+−×÷"]


L = dict(
    id="G5_Evaluate_expressions_with_brackets", warm_h=30, check_h=48,
    tools=["counters", "multchart", "numberline", "grid"],
    grade="Grade 5",
    title="Evaluate expressions with parentheses, brackets and braces",
    ican="I can work out expressions with ( ), [ ] and { }, from the inside out.",
    ccss="5.OA.A.1",
    wrm="Custom CCSS lesson · #54",
    warm_domains=["Number", "Add", "Geometry", "Fractions"],
    warm=[
        dict(low=dict(q=f'What is the value of the 6?<p class="big">36,250 → {BOX}</p>', a="6,000", slide="What is the value of the 6 in 36,250?"),
             high=dict(q=f'Round to 1 decimal place.<p class="big">5.73 → {BOX}</p>', a="5.7", slide="Round 5.73 to 1 decimal place.")),
        dict(low=dict(q=f'<p class="big">3,640 + 2,260 = {BOX}</p>', a="5,900", slide="3,640 + 2,260 = ___"),
             high=dict(q=f'<p class="big">9,100 − 4,350 = {BOX}</p>', a="4,750", slide="9,100 − 4,350 = ___")),
        dict(low=dict(q=f'How many lines of symmetry does a square have?<p class="big">{BOX}</p>', a="4", slide="How many lines of symmetry does a square have?"),
             high=dict(q=f'How many lines of symmetry does a regular octagon have?<p class="big">{BOX}</p>', a="8", slide="How many lines of symmetry does a regular octagon have?")),
        dict(low=dict(q=f'<p class="big">⅙ of 42 = {BOX}</p>', a="7", slide="⅙ of 42 = ___"),
             high=dict(q=f'<p class="big">⅜ of 32 = {BOX}</p>', a="12", slide="⅜ of 32 = ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">3 + 4 × 2 = {SBOX}</p>', a="11", slide="3 + 4 × 2 = ___"),
        dict(q=f'<p class="big">(3 + 4) × 2 = {SBOX}</p>', a="14", slide="(3 + 4) × 2 = ___"),
        dict(q=f'<p class="big">12 − 6 ÷ 2 = {SBOX}</p>', a="9", slide="12 − 6 ÷ 2 = ___"),
    ],
    intro=dict(
        vocab=[("parentheses", "( ) the inside layer"), ("brackets", "[ ] the middle layer"), ("braces", "{ } the outside layer")],
        svg=vstack(key(), expr("{20 − [2 × (3 + 1)]} ÷ 4", steps=True), gap=14),
        rule="Work from the inside out: ( ) first, then [ ], then { }. Inside each layer: × and ÷ before + and −. Write the value of each layer in its color box.",
        stem="First I work out the ( ): ___. Then the [ ]: ___. Then the { }: ___.",
    ),
    ido=[
        dict(wide=True, prompt="Work from the inside out. Rewrite the line after each step.", svg=MODEL("2 × [3 + (10 − 4)]"), work="",
             a="2 × [3 + 6]; 2 × 9; 18",
             notes="Point to the colors: blue ( ) is inside, green [ ] is around it. SAY: 'Inside out. The blue parentheses first: 10 − 4 = 6.' Rewrite: 2 × [3 + 6]. 'Now the green brackets: 3 + 6 = 9.' Rewrite: 2 × 9. 'Last: 18.' One step on each line, and copy everything you did not use."),
        dict(wide=True, prompt="Three layers. Rewrite the line after each step.", svg=MODEL("{20 − [2 × (3 + 1)]} ÷ 4"), work="",
             a="{20 − [2 × 4]} ÷ 4; {20 − 8} ÷ 4; 12 ÷ 4; 3",
             notes="SAY: 'Blue first: 3 + 1 = 4. Green next: 2 × 4 = 8. Purple next: 20 − 8 = 12. Then what is left: 12 ÷ 4 = 3.' Students point to each color as you say it. Watch for 20 − 2 = 18 (starting on the left)."),
    ],
    wedo=[
        dict(prompt="Work from the inside out. Write the value of each layer.", svg=LAD("[(6 + 4) × 3] − 5"), work="",
             a=A("[(6 + 4) × 3] − 5"),
             notes="Partner A says which layer is next (blue, green, then outside). Partner B writes the new line. Swap each line. 'First I work out the ( ): 10. Then the [ ]: 30.'"),
        dict(prompt="Work from the inside out. Write the value of each layer.", svg=LAD("40 ÷ [2 × (7 − 2)]"), work="",
             a=A("40 ÷ [2 × (7 − 2)]"),
             notes="ASK: 'Can we start with 40 ÷ 2?' (No: the parentheses are first.) 7 − 2 = 5, 2 × 5 = 10, 40 ÷ 10 = 4. Check left-to-right error: 40 ÷ 2 = 20 … gives a different answer."),
        dict(prompt="Work out both. Are they equal? Circle = or ≠.",
             svg=vstack(expr("(12 − 4) × 2", blank_answer=True, steps=True), expr("12 − 4 × 2", blank_answer=True, steps=True), gap=14),
             work=f'<p class="frame">(12 − 4) × 2 &nbsp; <b>=</b> &nbsp; or &nbsp; <b>≠</b> &nbsp; 12 − 4 × 2</p>', a="16 and 4. ≠ (not equal)",
             notes="Same numbers, same signs. ASK: 'What is different?' (the parentheses). Top: 8 × 2 = 16. Bottom: × first, 4 × 2 = 8, 12 − 8 = 4. Teach ≠: 'is not equal to'."),
        dict(prompt="Jaber says 3 × [2 + (8 − 6)] = 8. Is Jaber correct?", svg=LAD("3 × [2 + (8 − 6)]"),
             work=choices(["Yes", "No"]), a="No. " + A("3 × [2 + (8 − 6)]") + ". Jaber did 3 × 2 + 2 (left to right).",
             notes="Work it out together on the lines: 8 − 6 = 2, 2 + 2 = 4, 3 × 4 = 12. ASK: 'How did Jaber get 8?' (3 × 2 = 6, + 2 = 8: started on the left and ignored the parentheses.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Work it out. Write the value of each layer.", svg=LAD("(5 + 3) × 2"), work="", a=A("(5 + 3) × 2")),
        dict(stars=1, prompt="Work from the inside out.", svg=LAD("[10 − (2 + 3)] × 4"), work="", a=A("[10 − (2 + 3)] × 4")),
        dict(stars=1, prompt="Work from the inside out.", svg=LAD("2 × [12 − (4 + 5)]"), work="", a=A("2 × [12 − (4 + 5)]")),
        dict(stars=2, prompt="Work from the inside out.", svg=LAD("[(9 − 3) × 5] ÷ 3"), work="", a=A("[(9 − 3) × 5] ÷ 3")),
        dict(stars=2, prompt="Three layers. Work from the inside out.", svg=LAD("{50 − [4 × (2 + 3)]} ÷ 3", fs=32), work="",
             a=A("{50 − [4 × (2 + 3)]} ÷ 3")),
        dict(stars=2, prompt="Work out both. Are they equal? Circle = or ≠.",
             svg=vstack(expr("(18 − 6) ÷ 3", blank_answer=True, step_nums=steps_blank("(18 − 6) ÷ 3")), expr("2 × (5 − 3)", blank_answer=True, step_nums=steps_blank("2 × (5 − 3)")), gap=14),
             work=f'<p class="frame"><b>=</b> &nbsp; or &nbsp; <b>≠</b></p>', a="4 and 4. = (equal)"),
        dict(stars=3, prompt="Three layers. Work from the inside out.", svg=LAD("{[(3 + 5) × 2] − 6} × 5", fs=32), work="",
             a=A("{[(3 + 5) × 2] − 6} × 5")),
        dict(stars=3, prompt="Draw ( ) and [ ] to make it true.", svg=expr("2 × 3 + 4 − 1 = 12", fs=40, bands=False).replace("<svg ", '<svg data-write="1" ', 1),
             work=f'<p class="frame">Check: {WB}</p>', a="2 × [(3 + 4) − 1] = 2 × [7 − 1] = 2 × 6 = 12 (2 × (3 + 4 − 1) also works)"),
    ],
    exit=[
        dict(wide=True, prompt="Work from the inside out: [(8 + 2) × 3] − 4", svg=LAD("[(8 + 2) × 3] − 4"), work="", a=A("[(8 + 2) × 3] − 4")),
        dict(wide=True, prompt="Work from the inside out: {24 ÷ [2 × (1 + 2)]} + 5", svg=LAD("{24 ÷ [2 × (1 + 2)]} + 5", fs=32), work="",
             a=A("{24 ÷ [2 × (1 + 2)]} + 5")),
    ],
)

# ---------- Our custom guide in Guide D format (5.OA.A.1), keyed to problem types ----------
L["guide_src"] = "Our custom guide (Guide D format) · 5.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Grouping symbols tell us what to do first: work from the inside out, ( ) then [ ] then { }, using × ÷ before + − inside each layer, and write one step in each box.</p>
<div class="dnm"><b>Do not miss:</b> the innermost group is always first, whatever symbol it uses. After each step, rewrite the whole expression: copy everything you did not use.</div>
<h4>Key model</h4><p>Color layers: ( ) blue inside, [ ] green middle, { } purple outside, with a tinted band behind each layer. The working ladder: one shorter expression per line.</p>
<h4>Standard</h4><p>CCSS 5.OA.A.1: use parentheses, brackets, or braces in numerical expressions, and evaluate expressions with these symbols. Builds on Order of operations (WRM Y6 Aut B2 Step 15).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, geometry, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× before +: 3 + 4 × 2 = 11.</li><li>Parentheses first: (3 + 4) × 2 = 14.</li><li>÷ before −: 12 − 6 ÷ 2 = 9.</li></ul>
<div class="dnm"><b>Gate:</b> if one layer of parentheses is not secure (B), stay with one layer today: the ★ problems and the ( ) lines of each ladder. Use counters to show (3 + 4) × 2 as 2 rows of 7.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>parentheses</b> = ( ), the inside layer</li><li><b>brackets</b> = [ ], the middle layer</li><li><b>braces</b> = { }, the outside layer</li></ul>
<h4>Teacher words</h4><ul><li>“Which layer is inside? Start there.”</li><li>“Work it out, then rewrite the whole line.”</li><li>“What did you not use? Copy it down.”</li><li>“Which color is next?”</li></ul>
<h4>Routine</h4><p>Read it, find the inside layer (blue), work it out, rewrite the line, next layer, repeat. Check: one number left.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show the color key: blue inside, green middle, purple outside.</li><li>Two layers: 2 × [3 + (10 − 4)], one step per box.</li><li>Three layers: {20 − [2 × (3 + 1)]} ÷ 4.</li><li>Then We Do: compare with and without parentheses (= or ≠), and fix an error.</li></ol>
<h4>Watch for</h4><ul><li><b>Starting on the left:</b> “Which layer is inside?”</li><li><b>Dropping numbers when rewriting:</b> “Copy everything you did not use.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the next layer and its calculation, partner B writes the new line; swap. Stem: “First I work out the ( ): ___. Then the [ ]: ___.”</p>
<h4>Watch for</h4><ul><li><b>Treating [ ] as a different operation:</b> brackets are grouping, like parentheses, just the next layer out.</li><li><b>Removing brackets too early:</b> keep [ ] until there is one number inside.</li></ul>
<h4>If stuck</h4><p>Cover all but the blue layer with a finger. Work only that, then uncover the next layer.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Colored pencils (blue, green, purple) help students trace each layer.</p>
<h4>Skip if overloaded</h4><p>Protect: one and two layers, inside out, one step per box. Reduce or skip: the three-layer ★★★ problem and drawing parentheses.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>[(8 + 2) × 3] − 4 = 26. Shows: two layers, inside out.</li><li>{24 ÷ [2 × (1 + 2)]} + 5 = 9. Shows: three layers, and ÷ inside a group.</li></ul>
<h4>Show call</h4><p>Show Jaber's working for 4 × [5 − (3 − 1)]: 4 × 5 = 20, 20 − 3 = 17, 17 − 1 = 16. “Where did Jaber start? Where should Jaber start?” (The blue layer: 3 − 1 = 2, then 5 − 2 = 3, then 4 × 3 = 12.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I work out the ( ): ___. Then the [ ]: ___. Then the { }: ___.”</p><h4>Support</h4><p>Each ladder gives one box per step. The color key is on the Learn page.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a place value chart and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="× before + (yesterday's order of operations).", say="“× or + first?”",
        ell="Point to × and say “times first”. Frame: “First I do ___, then ___.”",
        tier2="Draw a ring around 4 × 2 before working. Counters: 4 × 2 as 2 rows of 4, then add 3.",
        watch="3 + 4 = 7, × 2 = 14. Say: “Which goes first, × or +?”"),
    _gd(point="Parentheses first.", say="“What is inside the parentheses?”",
        ell="Pre-teach “parentheses” with a gesture: cup two hands around the 3 + 4.",
        tier2="Counters: (3 + 4) × 2 as 2 rows of 7.",
        watch="Writing 11 (doing × first). Say: “Parentheses beat ×. What is inside?”",
        stuck="Gate: if this is not secure, stay with one layer today."),
    _gd(point="÷ before −.", say="“÷ or − first?”",
        ell="Point to ÷ and say “divide first”. Choral: “Divide before subtract.”",
        tier2="Ring 6 ÷ 2 first and write 3 under it, then do 12 − 3.",
        watch="12 − 6 = 6, ÷ 2 = 3. Say: “Ring the ÷ first. What is 6 ÷ 2?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Grouping symbols are layers. Work from the inside out: ( ), then [ ], then { }.",
                       ell="Pre-teach 3 words only: parentheses, brackets, braces. Point to each color as you say the word: blue inside, green middle, purple outside.",
                       student="“First I work out the ( ): ___. Then the [ ]: ___. Then the { }: ___.” Rehearse: choral, partner, on your own.",
                       tier2="Access (EE-style): show layers with real cups: a small cup inside a bigger cup inside a box. Open the smallest first. One step per box, with a box for each line.")
for p, g in zip(L["ido"], [
    _gd(point="Two layers: ( ) inside [ ]. Inside out, one step per box.", say="“Blue first. Work it out. Rewrite the whole line.”", student="“First I work out the ( ): 6. Then the [ ]: 9.”",
        ell="Point to each color before you say it.",
        tier2="Nesting cups: open the small blue cup (10 − 4) first, then the green one.",
        watch="2 × 3 = 6 first (starting on the left). Say: “Which layer is inside?”"),
    _gd(point="Three layers: ( ) inside [ ] inside { }, then the ÷ outside.", say="“Which color is next?”",
        ell="Students point and say the color word with you: “blue, green, purple”.",
        tier2="Cover all but the blue layer, then uncover.",
        watch="Dropping the ÷ 4 when rewriting: “Copy everything you did not use.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Parentheses inside brackets, then − outside.", student="“First I work out the ( ): 10. Then the [ ]: 30. Then 30 − 5 = 25.”", ell="Partner A says the layer, partner B writes.",
        tier2="Trace the blue layer in blue pencil, the green layer in green, before working.",
        watch="Doing 3 − 5 inside the brackets. Say: “The − 5 is outside. Finish the [ ] first.”"),
    _gd(point="The ÷ waits outside until the parentheses are one number.", say="“Can we start with 40 ÷ 2?”",
        ell="Frame: “The ÷ waits because ___.” Pre-teach “wait”.",
        tier2="Cover 40 ÷ with a card until the parentheses are one number.",
        watch="40 ÷ 2 = 20 first (left to right). Say: “Is the [ ] one number yet?”"),
    _gd(point="Parentheses change the value: 16 ≠ 4.", say="“What is different? Prove it.”", ell="Teach ≠ as “is not equal to”.",
        tier2="Counters: (12 − 4) × 2 as 2 rows of 8; then 12 take away 2 rows of 4.",
        watch="Circling = because the numbers and signs are the same. Say: “Work both out first. Then decide.”",
        reveals="Understands grouping changes the order, so the value."),
    _gd(point="Find the error: Jaber ignored the parentheses.", say="“How did Jaber get 8?”", student="“Jaber is wrong. The ( ) is first, so it is 12.”",
        ell="Frame: “Jaber is wrong because Jaber started ___.” Partners rehearse.",
        tier2="Forced choice: “Did Jaber start with the blue layer or with 3 × 2?”",
        watch="Agreeing with Jaber after doing 3 × 2 first themselves. Say: “Find the blue layer. Start there.”",
        reveals="Can explain the inside-out rule."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ One layer: parentheses first.",
        steps="1. Find the ( ): 5 + 3 = 8. 2. Rewrite: 8 × 2. 3. Work it out: 16.",
        tell="“Find the parentheses first. Look out: × does not go first here.”",
        ell="Point and say “parentheses first”. Frame: “First I work out the ( ): ___.”",
        tier2="Counters: 2 rows of 8.",
        watch="5 + 6 = 11 (× first, ignoring parentheses). Say: “What is inside the ( )?”"),
    _gd(point="★ Two layers: ( ) inside [ ].",
        steps="1. Blue ( ): 2 + 3 = 5. 2. Green [ ]: 10 − 5 = 5. 3. Outside: 5 × 4 = 20.",
        tell="“Start in the middle with the blue layer. Then work out to the green.”",
        ell="Say the colors as you go: “blue, green, outside”.",
        watch="10 − 2 = 8 first, giving [8 + 3]. Say: “Which layer is inside?”",
        tier2="Trace the blue layer with a blue pencil first."),
    _gd(point="★ Two layers with − inside the parentheses.",
        steps="1. Blue ( ): 4 + 5 = 9. 2. Green [ ]: 12 − 9 = 3. 3. Outside: 2 × 3 = 6.",
        tell="“The 2 × waits outside. Look out: do not start with 2 × 12.”",
        ell="Frame: “First I work out the ( ): 9. Then the [ ]: 3.”",
        tier2="Cover the 2 × with a finger until the parentheses are one number.",
        watch="2 × 12 first. Say: “Is the [ ] one number yet?”"),
    _gd(point="★★ Two layers then ÷ outside.",
        steps="1. Blue ( ): 9 − 3 = 6. 2. Green [ ]: 6 × 5 = 30. 3. Outside: 30 ÷ 3 = 10.",
        tell="“After the parentheses, check for a sign outside. There is still ÷ 3 to do.”",
        ell="Point to the ÷ 3 and say “still to do”.",
        tier2="Times table square for 6 × 5 and 30 ÷ 3.",
        watch="Forgetting the ÷ 3 and writing 30. Say: “Is there one number left, or more to do?”"),
    _gd(point="★★ Three layers, then ÷.",
        steps="1. Blue ( ): 2 + 3 = 5. 2. Green [ ]: 4 × 5 = 20. 3. Purple { }: 50 − 20 = 30. 4. Outside: 30 ÷ 3 = 10.",
        tell="“Three layers: blue, green, purple, then outside. Copy everything you did not use.”",
        ell="Students say the layer word as they work: “parentheses, brackets, braces”.",
        tier2="Real nesting cups on the table, or the three colored pencils.",
        watch="Dropping a number when rewriting.", stuck="Cover all but the blue layer."),
    _gd(point="★★ Compare two expressions: both are 4, so =.",
        steps="1. Top: 18 − 6 = 12, 12 ÷ 3 = 4. 2. Bottom: 5 − 3 = 2, 2 × 2 = 4. 3. Compare 4 and 4. 4. Circle =.",
        tell="“Work out both before you circle. Look out: different numbers can give the same value.”",
        tier2="Forced choice after working: “Are 4 and 4 the same? Circle = or ≠.”",
        watch="Circling ≠ because the expressions look different. Say: “Compare the answers, not the numbers.”",
        reveals="Different expressions can have the same value.", ell="= is equal, ≠ is not equal."),
    _gd(point="★★★ Three layers, then × outside.",
        steps="1. Blue ( ): 3 + 5 = 8. 2. Green [ ]: 8 × 2 = 16. 3. Purple { }: 16 − 6 = 10. 4. Outside: 10 × 5 = 50.",
        tell="“The braces are the outside layer. Keep them until there is one number inside.”",
        ell="Frame: “First the ( ): 8. Then the [ ]: 16. Then the { }: 10.”",
        tier2="Skip if overloaded.", watch="Removing the braces before they hold one number."),
    _gd(point="★★★ Insert grouping symbols to make a target.",
        steps="1. Ask: “What times 2 makes 12?” (6). 2. Can 3 + 4 − 1 make 6? 3. Draw ( ) round 3 + 4 and [ ] round (3 + 4) − 1. 4. Check: 2 × 6 = 12.",
        tell="“Try a place, then check by working it out. Look out: without parentheses it is 2 × 3 + 4 − 1 = 9.”",
        ell="Pre-teach “draw” and “make it true”. Frame: “I put the ( ) round ___.”",
        watch="Putting ( ) round 2 × 3 (gives 9). Say: “Work it out. Is it 12?”",
        say="“Try it, then check by working it out.”", reveals="Uses grouping to control the order (5.OA.A.1 “use parentheses”).", tier2="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Two layers: 10, 30, 26.",
        ell="Point to the color key once: “blue, green, outside”.",
        tier2="Allow colored pencils to trace each layer.",
        watch="Starting with 2 × 3, or forgetting the − 4. Note it for the pre-teach.",
        reveals="Works inside out. Students who write 10 did 2 × 3 first (8 + 6 − 4) and ignored the grouping."),
    _gd(point="Three layers with ÷ inside a group: 3, 6, 4, 9.",
        ell="Read the expression aloud once with the layer words.",
        tier2="Cover all but the blue layer to start.",
        watch="24 ÷ 2 = 12 first (left to right inside the braces). Note who does this.",
        reveals="Handles three layers. Students who stop at 4 forgot the + 5 outside."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">12 × 6 =</p>', a="72", slide="12 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Circle a common multiple of 4 and 6.{choices([16, 18, 24])}', a="24", slide="Circle a common multiple of 4 and 6: 16, 18, 24.",
         strand="Multiples", when="last week", calc=False),
    dict(q='<p class="big">4,312 − 1,856 =</p>', a="2,456", slide="4,312 − 1,856 = ___", strand="Subtract", when="last month", calc=True),
    dict(q=f'Round 248,615 to the nearest 10,000.<p class="frame">{BOX}</p>', a="250,000", slide="Round 248,615 to the nearest 10,000.",
         strand="Rounding", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will work out expressions with ( ), [ ] and { }. We work from the inside out."
warm_guide(L, ["multiply", "common multiples", "subtract", "rounding"])
intros(L,
    learn="In this part we learn 3 words: parentheses, brackets and braces.",
    prereq=["In this problem we multiply before we add.", "In this problem we work out the parentheses first.",
            "In this problem we divide before we subtract."],
    ido=["In this problem we work from the inside out with 2 layers.", "In this problem we work from the inside out with 3 layers."],
    wedo=["In this problem we write the value of each layer.", "In this problem we write the value of each layer.",
          "In this problem we compare two expressions.", "In this problem we check what Jaber says."],
    youdo=["In this problem we work out one layer.", "In this problem we work from the inside out.", "In this problem we work from the inside out.",
           "In this problem we work from the inside out.", "In this problem we work out 3 layers.", "In this problem we compare two expressions.",
           "In this problem we work out 3 layers.", "In this problem we draw ( ) and [ ] to make it true."],
    exit=["In this problem we work from the inside out.", "In this problem we work out 3 layers."])
fit_boxes(L)

for _p in L["prereq"]:
    _p["calc"] = False
    _p["q"] = _p["q"].replace('<p class="big">', '<p class="frame" style="white-space:nowrap">')          # keep each expression on one line (the 3 narrow grid cells split "3 + 4 × 2")

# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
EG = lambda g, e, **k: dict({"k": "equalgroups", "groups": g, "each": e, "total": g * e}, **k)
NL = lambda a, b, st, **k: dict({"k": "numberline", "from": a, "to": b, "step": st}, **k)
CUPS = "Nest 3 cups: blue cup inside a green cup inside a purple box. Put the inside numbers in each."
def _LY(expr_, steps, tools, say="“Open the inside layer first.”"):
    return _S(["Write each layer on a card in its color: blue ( ), green [ ], purple { }.", "Stack the cards: the blue card on top.", "Work out the top card with counters, then the next: " + steps],
              ["Trace each layer in its color.", "Write each value in its color box under the expression.", "Rewrite the line after each step."], say, tools)
_SUP = {
    "prereq": [
        _S(["Make 4 × 2 as 2 groups of 4 counters: 8.", "Add 3 more counters: 11."], ["Ring 4 × 2 and write 8 under it.", "Then 3 + 8 = 11."], "“× before +.”", [EG(2, 4)]),
        _S(["Make 3 + 4 = 7 counters in a cup (the parentheses).", "Make 2 cups of 7: 14."], ["Draw 2 rows of 7.", "Count: 14."], "“The parentheses are a group: do them first.”", [EG(2, 7)]),
        _S(["Share 6 counters into 2 groups: 3.", "Take 3 away from 12: 9."], ["Ring 6 ÷ 2 and write 3.", "Number line: 12 back 3 to 9."], "“÷ before −.”", [EG(2, 3), NL(0, 12, 1, marks=[9, 12])]),
    ],
    "ido": [
        _LY("2 × [3 + (10 − 4)]", "10 − 4 = 6, 3 + 6 = 9, 2 × 9 = 18.", [EG(2, 9)]),
        _LY("{20 − [2 × (3 + 1)]} ÷ 4", "3 + 1 = 4, 2 × 4 = 8, 20 − 8 = 12, 12 ÷ 4 = 3.", [EG(2, 4), {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}]),
    ],
    "wedo": [
        _LY("[(6 + 4) × 3] − 5", "6 + 4 = 10, 10 × 3 = 30, 30 − 5 = 25.", [EG(3, 10)]),
        _LY("40 ÷ [2 × (7 − 2)]", "7 − 2 = 5, 2 × 5 = 10, 40 ÷ 10 = 4.", [EG(2, 5), {"k": "barmodel", "mode": "share", "total": 40, "groups": 10, "each": 4}], "“The ÷ waits until the [ ] is one number.”"),
        _S(["Make (12 − 4) × 2: 8 counters, 2 times: 16.", "Make 12 − 4 × 2: 12 counters, take away 2 groups of 4: 4."], ["Draw 2 rows of 8.", "Draw 12, cross out 2 rows of 4."],
           "“Same numbers, different order, different value.”", [EG(2, 8), EG(2, 4)]),
        _LY("3 × [2 + (8 − 6)]", "8 − 6 = 2, 2 + 2 = 4, 3 × 4 = 12 (not 8).", [EG(3, 4)], "“Where did Jaber start? Start at the blue layer.”"),
    ],
    "youdo": [
        _LY("(5 + 3) × 2", "5 + 3 = 8, 8 × 2 = 16.", [EG(2, 8)]),
        _LY("[10 − (2 + 3)] × 4", "2 + 3 = 5, 10 − 5 = 5, 5 × 4 = 20.", [EG(4, 5)]),
        _LY("2 × [12 − (4 + 5)]", "4 + 5 = 9, 12 − 9 = 3, 2 × 3 = 6.", [EG(2, 3), NL(0, 12, 1, marks=[3, 12])]),
        _LY("[(9 − 3) × 5] ÷ 3", "9 − 3 = 6, 6 × 5 = 30, 30 ÷ 3 = 10.", [EG(5, 6), {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": 10}]),
        _LY("{50 − [4 × (2 + 3)]} ÷ 3", "2 + 3 = 5, 4 × 5 = 20, 50 − 20 = 30, 30 ÷ 3 = 10.", [EG(4, 5), {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": 10}]),
        _S(["Make (18 − 6) ÷ 3: 12 counters shared into 3 groups: 4.", "Make 2 × (5 − 3): 2 groups of 2: 4."], ["Draw both. Write 4 and 4."], "“Compare the values, not the numbers.”",
           [{"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": 4}, EG(2, 2)]),
        _LY("{[(3 + 5) × 2] − 6} × 5", "3 + 5 = 8, 8 × 2 = 16, 16 − 6 = 10, 10 × 5 = 50.", [EG(2, 8), EG(5, 10)]),
        _S(["Write 2, ×, 3, +, 4, −, 1 on cards.", "Put a cup over 3 + 4 − 1: 6. Then 2 × 6 = 12."], ["Draw ( ) round 3 + 4 and [ ] round (3 + 4) − 1.", "Check: 2 × 6 = 12."],
           "“What times 2 makes 12? Make the parentheses give 6.”", [EG(2, 6)]),
    ],
    "exit": [
        _LY("[(8 + 2) × 3] − 4", "8 + 2 = 10, 10 × 3 = 30, 30 − 4 = 26.", [EG(3, 10)]),
        _LY("{24 ÷ [2 × (1 + 2)]} + 5", "1 + 2 = 3, 2 × 3 = 6, 24 ÷ 6 = 4, 4 + 5 = 9.", [EG(2, 3), {"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": 4}]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 12 by 6.", steps=["Split 12 into 10 and 2.", "10 × 6 = 60, 2 × 6 = 12.", "60 + 12 = 72."], point="12 sixes is 10 sixes and 2 sixes.",
          ell="Frame: “12 times 6 is ___.”", tier2="Multiplication chart, row 12.", watch="Writing 62. Response: “What is 2 × 6?”",
          tools=[{"k": "array", "rows": 6, "cols": 12, "split": 10}, {"k": "multchart", "col": 6}],
          support=_S(["Make 6 rows of 12 counters.", "Split each row after 10.", "60 and 12: 72."], ["Draw a 6 by 12 array split at 10."], "“10 sixes and 2 sixes.”",
                     [{"k": "array", "rows": 6, "cols": 12, "split": 10}])),
    _gd26(intro="In this box we find a common multiple of 4 and 6.", steps=["Count in 4s: 4, 8, 12, 16, 20, 24.", "Count in 6s: 6, 12, 18, 24.", "24 is in both lists."],
          point="A common multiple is in both times tables; 16 is only a multiple of 4 and 18 only of 6.", ell="Frame: “24 is a multiple of 4 and of 6.”", tier2="Hundred square: shade 4s and 6s.",
          watch="Circling 16 or 18. Response: “Is it in BOTH lists?”", tools=[{"k": "hundred", "multiples": 4, "window": [1, 30]}, {"k": "hundred", "multiples": 6, "window": [1, 30]}],
          support=_S(["Make jumps of 4 and of 6 with 2 colors of cubes on a number track.", "Find where both land: 12, 24."], ["Number line: jumps of 4 above, jumps of 6 below.", "Ring the numbers both hit."],
                     "“Both jumps land on 24.”", [NL(0, 24, 2, jumps=[[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"]], marks=[12, 24])])),
    _gd26(intro="In this box we subtract 1,856 from 4,312.", steps=["Line up the places.", "Exchange where the top digit is smaller.", "Subtract each place: 2,456."],
          point="When a place has too few, we exchange 1 from the next place for 10.", ell="Frame: “4,312 take away 1,856 is ___.”", tier2="Place value counters.",
          watch="Writing 3,544 (took smaller from bigger). Response: “Top minus bottom. Exchange.”", tools=[{"k": "column", "op": "-", "a": "4,312", "b": "1,856"}],
          support=_S(["Make 4,312 with place value counters.", "Exchange 1 ten for 10 ones, 1 hundred for 10 tens, 1 thousand for 10 hundreds.", "Take away 1,856. Count: 2,456."],
                     ["Number line: count on from 1,856 to 2,000 (144), to 4,000 (2,000), to 4,312 (312).", "144 + 2,000 + 312 = 2,456."], "“Count on to find the difference.”",
                     [{"k": "pvchart", "digits": "4,312", "cols": ["Th", "H", "T", "O"]}, NL(1500, 4500, 500, marks=[1856, 2000, 4000, 4312])])),
    _gd26(intro="In this box we round 248,615 to the nearest 10,000.", steps=["It is between 240,000 and 250,000.", "Look at the thousands digit: 8.", "8 rounds up: 250,000."],
          point="248,615 is past the halfway point 245,000, so it is closer to 250,000.", ell="Frame: “It rounds to ___.”", tier2="Number line 240,000 to 250,000.",
          watch="Writing 240,000 or 249,000. Response: “Nearest 10,000: which ten thousands is it between?”", tools=[NL(240000, 250000, 1000, labels="ends", marks=[245000, 248615])],
          support=_S(["Put 248,615 on a place value chart.", "Cover the digits after the ten thousands.", "Look at the thousands: 8, round up."], ["Number line 240,000 to 250,000.", "Mark halfway and 248,615."],
                     "“Which ten thousand is it closer to?”", [{"k": "pvchart", "digits": "248,615"}, NL(240000, 250000, 1000, labels="ends", marks=[245000, 248615])])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# expression equalgroups barmodel numberline array (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 12, "split": 10}, {"k": "multchart", "col": 6}, {"k": "areamodel", "a": 12, "b": 6, "split": "place"}],
        [{"k": "hundred", "multiples": 4, "window": [1, 30]}, {"k": "multchart", "col": 4}],
        [{"k": "column", "op": "-", "a": "4,312", "b": "1,856"}, {"k": "pvchart", "digits": "4,312", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 4312, "b": 1856, "op": "-"}],
        [{"k": "numberline", "from": 240000, "to": 250000, "step": 1000, "labels": "ends", "marks": [245000, 248615]}, {"k": "pvchart", "digits": "248,615"}, {"k": "zoomline", "n": "248,615", "round": "10000"}],
    ],
    "prereq": [
        [{"k": "expression", "expr": "3 + 4 × 2", "steps": True, "model": True}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "numberline", "open": True, "from": 3, "to": 7, "jumps": [[3, 7, "+4"]]}],
        [{"k": "expression", "expr": "(3 + 4) × 2", "steps": True, "model": True}, {"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "numberline", "open": True, "from": 3, "to": 7, "jumps": [[3, 7, "+4"]]}],
        [{"k": "expression", "expr": "12 − 6 ÷ 2", "steps": True, "model": True}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [9, 12]}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 18, "groups": 2, "mode": "share"}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 3, "each": 10, "total": 30}, {"k": "array", "rows": 3, "cols": 10, "showTotal": True}, {"k": "sharemat", "total": 30, "groups": 3, "mode": "share"}],
        [{"k": "barbuilder", "story": "Work from the inside out. Write the value of each layer.", "target": {"mode": "share", "total": 40, "groups": 10, "each": 4, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 10, "each": 4}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
        [{"k": "expression", "expr": "(12 − 4) × 2", "steps": True, "model": True}, {"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "numberline", "open": True, "from": 8, "to": 12, "jumps": [[12, 8, "−4"]]}],
        [{"k": "expression", "expr": "2 + (8 − 6)", "steps": True, "model": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "numberline", "open": True, "from": 2, "to": 8, "jumps": [[8, 2, "−6"]]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}],
        [{"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [3, 12]}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}],
        [{"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": 10}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": 10}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        [{"k": "equalgroups", "groups": 2, "each": 2, "total": 4}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": 4}, {"k": "array", "rows": 2, "cols": 2, "showTotal": True}],
        [{"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}],
    ],
    "exit": [
        [{"k": "expression", "expr": "(8 + 2) × 3", "steps": True, "model": True}, {"k": "equalgroups", "groups": 3, "each": 10, "total": 30}, {"k": "numberline", "open": True, "from": 8, "to": 10, "jumps": [[8, 10, "+2"]]}],
        [{"k": "expression", "expr": "2 × (1 + 2)", "steps": True, "model": True}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 12}, {"k": "array", "rows": 6, "cols": 12, "split": 10}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 2, "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"]], "marks": [12, 24]}, {"k": "hundred", "multiples": 4, "window": [1, 30]}),
        ({"k": "pvchart", "digits": "4,312", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1500, "to": 4500, "step": 500, "marks": [1856, 2000, 4000, 4312]}),
        ({"k": "pvchart", "digits": "248,615"}, {"k": "numberline", "from": 240000, "to": 250000, "step": 1000, "labels": "ends", "marks": [245000, 248615]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}),
        ({"k": "sharemat", "total": 14, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 7, "total": 14}),
        ({"k": "sharemat", "total": 6, "groups": 2, "mode": "share"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [9, 12]}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 3, "each": 10, "total": 30}, {"k": "array", "rows": 3, "cols": 10, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 10, "each": 4}),
        ({"k": "sharemat", "total": 16, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 8, "total": 16}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "numberline", "open": True, "from": 2, "to": 8, "jumps": [[8, 2, "−6"]]}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [3, 12]}),
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": 10}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": 10}),
        ({"k": "sharemat", "total": 12, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": 4}),
        ({"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 3, "each": 10, "total": 30}, {"k": "numberline", "open": True, "from": 8, "to": 10, "jumps": [[8, 10, "+2"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": 4}),
    ],
})
