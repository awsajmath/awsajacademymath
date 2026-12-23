"""G4 · Find emergent features (e.g., units digit cycle) (custom CCSS lesson #36, 4.OA.C.5).
No White Rose step teaches this. Sources: CCSS 4.OA.C.5 ("identify apparent features of the pattern that were not
explicit in the rule itself", e.g. "add 3" from 1 alternates odd and even) and its Essential Element M.EE.4.OA.5
("use repeating patterns to make predictions"), with the MW4K growing-pattern series the site lists for it, reworded
and redrawn: pattern tracks with the units digit in orange and a second track to write O / E or the units digit."""
from lessons import BOX, SBOX, choices, yes_no, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import strack, row, col

P = lambda *s: col(*s, gap=6)


def two(cells, rule, under=None, cw=64, gap=10, lab="O or E", fs=28):
    """a pattern track (units digit in orange) with a write-in row under it (O / E or units digits)."""
    n = len(cells)
    top = strack(cells, rule=rule, cw=cw, gap=gap, units=True, fs=fs, label=" ", lw=74)
    bot = strack(under or [None] * n, cw=cw, ch=52, gap=gap, fs=fs - 4, label=lab, lw=74)
    return P(top, bot)


OE = ["Alternate", "All odd", "All even"]

L = dict(
    id="G4_Find_emergent_features", warm_h=30, check_h=46,
    tools=["hundred", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Find emergent features (e.g., units digit cycle)",
    ican="I can spot features of a pattern that the rule does not say.",
    ccss="4.OA.C.5",
    wrm="Custom CCSS lesson · #36",
    warm_domains=["Fractions", "Money", "Shapes", "Measure"],
    warm=[
        dict(low=dict(q=f'8 equal slices. 3 are eaten. What fraction is eaten?<p class="big">{SBOX}</p>', a="3/8", slide="8 equal slices. 3 are eaten. What fraction is eaten? ___"),
             high=dict(q=f'10 equal slices. 4 are eaten. What fraction is left?<p class="big">{SBOX}</p>', a="6/10", slide="10 equal slices. 4 are eaten. What fraction is left? ___")),
        dict(low=dict(q=f'2 quarters + 3 dimes =<p class="big">{SBOX}¢</p>', a="80¢", slide="2 quarters + 3 dimes = ___¢"),
             high=dict(q=f'Pay $1 for a 65¢ pen. How much change?<p class="big">{SBOX}¢</p>', a="35¢", slide="Pay $1 for a 65¢ pen. How much change? ___¢")),
        dict(low=dict(q=f'Sides in all: 1 triangle and 1 square.<p class="big">{SBOX}</p>', a="7", slide="Sides in all: 1 triangle and 1 square. ___"),
             high=dict(q=f'Vertices in all: 2 pentagons and 1 hexagon.<p class="big">{SBOX}</p>', a="16 (5 + 5 + 6)", slide="Vertices in all: 2 pentagons and 1 hexagon. ___")),
        dict(low=dict(q=f'A rectangle is 7 cm by 5 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="24 cm", slide="A rectangle is 7 cm by 5 cm. Perimeter = ___ cm"),
             high=dict(q=f'A triangle has sides of 13 cm, 9 cm and 9 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="31 cm", slide="A triangle has sides of 13 cm, 9 cm and 9 cm. Perimeter = ___ cm")),
    ],
    prereq=[
        dict(q=f'Circle. Is 36 odd or even?{choices(["Odd", "Even"])}', a="Even (ends in 6)", slide="Is 36 odd or even?"),
        dict(q=f'Write the units digit of 274.<p class="big">{SBOX}</p>', a="4", slide="What is the units digit of 274?"),
        dict(q=f'Start at 1. Add 3. Write the next number. {strack(["1", "4", "7", None], rule="+ 3", cw=56, ch=52, fs=24, gap=10)}', a="10", slide="Start at 1. Add 3: 1, 4, 7, ___"),
    ],
    intro=dict(
        vocab=[("feature", "something you notice that the rule does not say"), ("units digit", "the ones digit: 4 in 274"),
               ("alternate", "take turns: odd, even, odd, even")],
        svg=two(["1", "4", "7", "10", "13", "16"], "+ 3", ["O", "E", "O", "E", "O", "E"]),
        rule="Extend the pattern. Look at the units digits. Look at odd and even. Say what repeats.",
        stem="I notice the numbers ___. The rule does not say this.",
    ),
    ido=[
        dict(prompt="Start at 1. Add 3. Write O (odd) or E (even).", svg=two(["1", "4", "7", "10", "13", "16"], "+ 3"),
             a="O, E, O, E, O, E: odd and even alternate",
             notes="SAY: 'The rule is add 3. The rule says nothing about odd and even.' Look at each units digit: 1 odd, 4 even… THINK ALOUD: 'Odd + 3 is even, even + 3 is odd. They take turns.' SAY: 'I notice the numbers alternate odd and even.'"),
        dict(prompt="Start at 2. Add 4. Write the units digits.", svg=two(["2", "6", "10", "14", "18", "22", "26"], "+ 4", lab="units", cw=60),
             a="2, 6, 0, 4, 8, 2, 6: the units digits repeat every 5 numbers",
             notes="Point to the orange digits. Write them: 2, 6, 0, 4, 8. ASK: 'What comes after 8?' (2 again.) SAY: 'The units digits make a cycle: 2, 6, 0, 4, 8, then again. All the numbers are even.'"),
        dict(prompt="Start at 5. Add 5. Write the units digits.", svg=two(["5", "10", "15", "20", "25", "30"], "+ 5", lab="units"),
             a="5, 0, 5, 0, 5, 0: the units digit is always 5 or 0",
             notes="SAY: 'Adding 5 twice adds 10. So the units digit goes 5, 0, 5, 0.' ASK: 'Will 47 be in this pattern?' (No: it ends in 7.)"),
    ],
    wedo=[
        dict(prompt="Start at 3. Add 2. Odd or even?", svg=two(["3", "5", "7", None, None, None], "+ 2"), work=choices(OE),
             a="9, 11, 13. All odd.",
             notes="Partner A extends; partner B writes O or E. ASK: 'Why all odd?' (Odd + 2 is odd: 2 is even.)"),
        dict(prompt="Start at 4. Add 6. Write the units digits.", svg=two(["4", "10", "16", None, None, None], "+ 6", lab="units"),
             a="22, 28, 34. Units: 4, 0, 6, 2, 8, 4. All even; the units digits repeat.",
             notes="ASK: 'Which units digits do we get?' Write them. 'After 8 comes 4 again: a cycle of 5.' 'Can we ever get an odd number?' (No: even + even.)"),
        dict(prompt="Start at 7. Add 5. What do you notice?", svg=two(["7", "12", "17", None, None, None], "+ 5", lab="units"),
             work=f'<p class="frame">The units digits go {BOX}, {BOX}, {BOX}, {BOX}</p>', a="22, 27, 32. Units 7, 2, 7, 2: odd and even alternate.",
             notes="SAY: 'Add 5: units 7, then 2, then 7.' ASK: 'Odd or even?' (Odd, even, odd: they alternate.)"),
        dict(prompt="Amal says, “Start at 1, add 3. The 8th number will be even.” Is Amal right?", svg=two(["1", "4", "7", "10", "13", "16", "19", None], "+ 3", cw=54, gap=8, fs=26),
             work=yes_no() + f'<p class="frame">The 8th number is {BOX}</p>', a="Yes. 22 is even: the 2nd, 4th, 6th, 8th numbers are even.",
             notes="ASK: 'Which numbers are even: the 1st, 2nd, 3rd…?' (2nd, 4th, 6th.) 'So the 8th?' (Even.) Check: 19 + 3 = 22."),
    ],
    youdo=[
        dict(stars=1, prompt="Start at 2. Add 2. Odd or even?", svg=two(["2", "4", None, None, None], "+ 2"), work=choices(OE), a="6, 8, 10. All even."),
        dict(stars=1, prompt="Start at 1. Add 2. Odd or even?", svg=two(["1", "3", None, None, None], "+ 2"), work=choices(OE), a="5, 7, 9. All odd."),
        dict(stars=1, prompt="Start at 10. Add 5. Write the units digits.", svg=two(["10", "15", None, None, None], "+ 5", lab="units"), a="20, 25, 30. Units 0, 5, 0, 5, 0."),
        dict(stars=2, prompt="Start at 1. Add 4. Odd or even?", svg=two(["1", "5", "9", None, None, None], "+ 4"), work=choices(OE), a="13, 17, 21. All odd."),
        dict(stars=2, prompt="Start at 3. Add 3. Odd or even?", svg=two(["3", "6", "9", None, None, None], "+ 3"), work=choices(OE), a="12, 15, 18. Odd, even, odd, even."),
        dict(stars=2, prompt="Start at 6. Add 4. Write the units digits. What units digit comes next?", svg=two(["6", "10", "14", None, None, None], "+ 4", lab="units"),
             work=f'<p class="frame">Next units digit: {BOX}</p>', a="18, 22, 26. Units 6, 0, 4, 8, 2, 6. Next: 0 (30)."),
        dict(stars=3, prompt="Start at 2. Add 4. Will 47 be in the pattern?", svg=strack(["2", "6", "10", "14", "18", "22"], rule="+ 4", cw=58, gap=10, units=True, fs=26),
             work=yes_no() + f'<p class="frame">because {BOX}</p>', a="No. Every number is even (units 2, 6, 0, 4, 8), and 47 is odd."),
        dict(stars=3, prompt="Start at 5. Add 10. Will you ever get an even number?", svg=strack(["5", "15", "25", "35"], rule="+ 10", cw=66, gap=12, units=True),
             work=yes_no() + f'<p class="frame">because {BOX}</p>', a="No. The units digit is always 5, so every number is odd."),
    ],
    exit=[
        dict(wide=True, work=choices(OE), prompt="Start at 2. Add 3. Write O or E. What do you notice?", svg=two(["2", "5", "8", None, None], "+ 3"),
             a="11, 14. E, O, E, O, E: odd and even alternate."),
        dict(wide=True, work="", prompt="Start at 4. Add 4. Write the units digits.", svg=two(["4", "8", None, None, None], "+ 4", lab="units"),
             a="12, 16, 20. Units 4, 8, 2, 6, 0: then they repeat."),
    ],
)

# ---------- Custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.OA.C.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When we extend a pattern, we can spot features the rule does not say, such as odd and even taking turns or a units digit cycle: “I notice the numbers ___. The rule does not say this.”</p>
<div class="dnm"><b>Do not miss:</b> “add 3” from 1 alternates odd and even. Adding an even number keeps odd or even the same.</div>
<h4>Key model</h4><p>A pattern track with the units digit in orange, and a row underneath to write O / E or the units digit.</p>
<h4>Avoid</h4><p>Explaining with algebra. Long patterns before the routine is secure.</p>
<h4>SPED access (M.EE.4.OA.5)</h4><p>Use repeating patterns to predict: say the ABAB pattern (odd, even, odd, even) and what comes next.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, money, shapes, measure.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Odd or even from the units digit.</li><li>Name the units digit.</li><li>Extend “add 3”.</li></ul>
<div class="dnm"><b>Gate:</b> if odd and even are not secure, stay here. Sort 0 to 9 into odd and even with counters in pairs.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>feature</b> = something you notice that the rule does not say</li><li><b>units digit</b> = the ones digit</li><li><b>alternate</b> = take turns</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the orange digits. What do you notice?”</li><li>“Odd or even? Is there a pattern?”</li><li>“What repeats? When does it start again?”</li></ul>
<h4>Routine</h4><p>Extend, write the units digit or O / E, look for what repeats, say the feature, predict.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add 3 from 1: odd and even alternate.</li><li>Add 4 from 2: units digits cycle 2, 6, 0, 4, 8.</li><li>Add 5 from 5: units 5, 0, 5, 0.</li></ol>
<h4>Watch for</h4><ul><li><b>Looks at the whole number, not the units digit:</b> “Only the ones digit tells odd or even.”</li><li><b>Repeats the rule as the feature:</b> “The rule says add 3. What else do you notice?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A extends; partner B writes O / E or units digits; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>“All odd because it started odd”:</b> test with add 3.</li><li><b>Amal's 8th number:</b> use the alternating pattern, then check.</li></ul>
<h4>If stuck</h4><p>A hundred square: color the pattern and look down the columns.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred squares on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: odd / even features. Leave units digit cycles and the ★★★ predictions until O / E is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Add 3 from 2: alternates. Shows: spots odd and even.</li><li>Add 4 from 4: 4, 8, 2, 6, 0. Shows: spots a units digit cycle.</li></ul>
<h4>Show call</h4><p>“Start at 5, add 2. Will you ever get an even number?” (No.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I notice the numbers ___. The rule does not say this.”</p><h4>Support</h4><p>Hundred square and counters to pair up.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins for the money row.")
L["learn_guide"] = _gd(point="Extend, then look at the units digit for what repeats.",
                       ell="Pre-teach 3 words: feature, units digit, alternate. Clap “odd, even” to show taking turns.",
                       student="“I notice the numbers ___. The rule does not say this.” Rehearse: choral, partner, alone.",
                       tier2="Say the ABAB pattern aloud: odd, even, odd, even (M.EE.4.OA.5).")
for p, g in zip(L["prereq"], [
    _gd(point="Odd or even from the units digit.", say="“Look at the last digit: 6.”",
        ell="Frame: “36 is even because it ends in 6.”", tier2="Pair 6 counters: no one left over.",
        watch="Saying odd because 3 is odd. Response: “Only the ones digit tells you.”",
        stuck="Gate: if odd and even are not secure, sort 0 to 9 with counters first."),
    _gd(point="Name the units digit.", say="“The ones digit is the last one.”",
        ell="Point to the place value chart: ones.", tier2="Cover the hundreds and tens.",
        watch="Writing 2. Response: “The units digit is on the right.”"),
    _gd(point="Extend an add rule.", say="“7 + 3.”",
        ell="Frame: “7 plus 3 is ___.”", tier2="Jump on a number line.",
        watch="Writing 9. Response: “The rule is add 3.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Add 3 from 1: odd and even alternate.", say="“The rule says add 3. What else do you notice?”",
        student="“I notice the numbers alternate odd and even.”",
        ell="Clap and say “odd, even” along the row.", tier2="Pair counters for each number.",
        steps="1. Extend. 2. Look at the orange digit. 3. Write O or E. 4. Say what repeats.",
        watch="Writing O for 10. Response: “10 ends in 0: even.”"),
    _gd(point="Units digits can cycle.", say="“What comes after 8?”",
        student="“The units digits go 2, 6, 0, 4, 8, then repeat.”",
        ell="Pre-teach “cycle” with a circle gesture.", tier2="Write the units digits on a circle card.",
        steps="1. Extend. 2. Copy each orange digit below. 3. Find where it starts again.",
        watch="Writing 10 as the units digit. Response: “Only the last digit: 0.”"),
    _gd(point="Add 5: units 5, 0, 5, 0.", say="“Two jumps of 5 make 10.”",
        student="“The units digit is always 5 or 0.”",
        ell="Frame: “The units digit is always ___.”", tier2="Hundred square: color the 5s.",
        steps="1. Extend. 2. Write the units digits. 3. Spot 5, 0, 5, 0.",
        watch="Thinking 47 could be in it. Response: “Does 47 end in 5 or 0?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add 2 from odd: all odd.", say="“Why all odd?”", student="“Odd plus 2 is still odd.”",
        ell="Partner A extends, partner B writes O / E.", tier2="Pair counters.",
        watch="Choosing alternate. Response: “Check each one: 9, 11, 13.”"),
    _gd(point="Add 6 from 4: all even, units cycle.", say="“Which units digits do we get?”", student="“All even. The units digits repeat.”",
        ell="Frame: “The units digits go ___.”", tier2="Write units digits on a circle card.",
        watch="Writing O for 22. Response: “22 ends in 2: even.”"),
    _gd(point="Add 5 from 7: units 7, 2, 7, 2.", say="“Odd or even each time?”", student="“The units digits go 7, 2, 7, 2. Odd and even alternate.”",
        ell="Frame: “I notice ___.”", tier2="Jump on a number line.",
        watch="Writing 22 + 5 = 28. Response: “2 + 5 = 7: 27.”"),
    _gd(point="Use a feature to predict (Amal).", say="“Which numbers are even: 1st, 2nd, 3rd…?”", student="“Yes. Every 2nd number is even, so the 8th is even.”",
        ell="Frame: “The 8th number is ___ because ___.”", tier2="Point and count the positions.",
        watch="Guessing without the pattern. Response: “Use the pattern: 2nd, 4th, 6th, 8th.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Add 2 from even: all even.",
        steps="1. Extend: + 2. 2. Write O or E. 3. Choose what you notice.",
        tell="“Look at the orange digit only.”", ell="Frame: “I notice the numbers are ___.”",
        tier2="Pair counters.", watch="Writing O for 10. Response: “0 is even.”"),
    _gd(point="Add 2 from odd: all odd.",
        steps="1. Extend. 2. Write O or E. 3. Choose.",
        tell="“Start odd, add 2: what happens?”", ell="Frame: “They are all ___.”",
        tier2="Pair counters.", watch="Choosing alternate. Response: “Check each one.”"),
    _gd(point="Add 5 from 10: units 0, 5.",
        steps="1. Extend. 2. Copy each orange digit below.",
        tell="“Write only the last digit.”", ell="Frame: “The units digits go ___.”",
        tier2="Hundred square.", watch="Writing 20 in the units row. Response: “Only the 0.”"),
    _gd(point="★★ Add 4 from odd: all odd.",
        steps="1. Extend. 2. Write O or E. 3. Choose.",
        tell="“Adding an even number: does odd or even change?”", ell="Frame: “They are all ___.”",
        tier2="Number line.", watch="Writing 13 + 4 = 16. Response: “3 + 4 = 7: 17.”"),
    _gd(point="★★ Add 3: alternate.",
        steps="1. Extend. 2. Write O or E. 3. Choose.",
        tell="“Adding an odd number: does it change?”", ell="Frame: “They alternate ___.”",
        tier2="Clap odd, even.", watch="Choosing all odd. Response: “Is 6 odd?”"),
    _gd(point="★★ Use the units cycle to predict.",
        steps="1. Extend. 2. Write the units digits. 3. Find the cycle. 4. Say the next one.",
        tell="“When does the units digit start again?”", ell="Frame: “The next units digit is ___.”",
        tier2="Units digits on a circle card.", watch="Saying 30 instead of 0. Response: “Only the units digit.”"),
    _gd(point="★★★ Predict with the cycle.", student="“No. All the numbers are even, and 47 is odd.”",
        steps="1. Find the units digits: 2, 6, 0, 4, 8. 2. Are they odd or even? 3. 47 ends in 7. 4. Explain.",
        tell="“Can a number ending in 7 ever appear?”", ell="Frame: “No, because ___.”",
        tier2="Extend on a hundred square.", watch="Saying yes because 47 is close to 46. Response: “46 + 4 = 50. Is 47 a term?”",
        reveals="Uses a feature to predict."),
    _gd(point="★★★ A feature that never changes.", student="“No. It always ends in 5, so it is always odd.”",
        steps="1. Look at the units digits. 2. Always 5. 3. 5 is odd. 4. Explain.",
        tell="“Look at the orange digits. Do they ever change?”", ell="Frame: “No, because ___.”",
        tier2="Extend 3 more terms.", watch="Saying yes eventually. Response: “Adding 10 never changes the ones.”",
        reveals="Explains why a feature holds."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Spot odd and even alternating.", ell="Read the prompt aloud. Frame: “I notice ___.”",
        tier2="Allow counters.", watch="Choosing all even. Response: “Is 5 even?”",
        reveals="Spots alternating odd and even."),
    _gd(point="Spot a units digit cycle.", ell="Frame: “The units digits go ___.”",
        tier2="Allow a hundred square.", watch="Writing whole numbers below. Response: “Only the units digit.”",
        reveals="Finds 4, 8, 2, 6, 0."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from defs._yb28 import upgrade28, swap, Wm, calc, fr, mc, circ, fillpics

JL = lambda start, step, n=5, top=None: {"k": "numberline", "from": 0, "to": top or start + step * n,
                                         "jumps": [[start + step * i, start + step * (i + 1), f"+ {step}"] for i in range(n)]}
HS = lambda **k: dict(k="hundred", **k)
swap(L, "youdo", 1, dict(stars=1, prompt="Start at 3. Add 5. Circle all the numbers in the pattern.",
                          svg=strack(["3", "8", None, None, None], rule="+ 5", cw=60, gap=10, units=True, fs=26),
                          work=circ(["13", "15", "18", "20", "23"]), a="13, 18, 23 (3, 8, 13, 18, 23: units digits 3 and 8)", wide=True),
     intro="In this problem we circle every number that is in the pattern.", point="★ Adding 5 makes the units digit go 3, 8, 3, 8: 13, 18 and 23 are in, 15 and 20 are not.",
     steps="1. Continue: 3, 8, 13, 18, 23. 2. Look at each number. 3. Is it in the list? Circle it.",
     tell="“Circle ALL the numbers that fit. There can be more than 1.”", ell="Teach “circle all”. Frame: “___ is in the pattern.”",
     tier2="Hundred square: shade 3, 8, 13, 18, 23.", watch="Circling only 13. Response: “Check every number. Is 18 in your list?”",
     tools=[JL(3, 5, 4), HS(shade=[3, 8, 13, 18, 23], window=[1, 30])])
swap(L, "youdo", 2, dict(stars=1, prompt="Start at 4. Add 10. What is the units digit of every number? Circle it.",
                          svg=strack(["4", "14", "24", None, None], rule="+ 10", cw=60, gap=10, units=True, fs=26),
                          work=mc(["0", "4", "5", "1"]), a="b) 4 (4, 14, 24, 34, 44)"),
     intro="In this problem we find the units digit that repeats.", point="★ Adding 10 changes the tens, not the ones: the units digit stays 4.",
     steps="1. Continue: 34, 44. 2. Look at the orange units digits. 3. Circle the digit you see every time.",
     tell="“Look only at the last digit.”", ell="Point to the units digit. Frame: “The units digit is always ___.”",
     tier2="Hundred square: 4, 14, 24 go straight down one column.", watch="Circling 1 (the tens of 14). Response: “The units digit is the last digit.”",
     tools=[JL(4, 10, 4, 50), HS(shade=[4, 14, 24, 34, 44], window=[1, 50])])

upgrade28(L,
    warm4=[
        Wm(calc("8 × 7 ="), "56", "8 × 7 = ___", "Times facts", "fluency", calc=True),
        Wm(calc("350 ÷ 10 ="), "35", "350 ÷ 10 = ___", "Divide by 10", "last week", calc=True),
        Wm(f'Round 3,749 to the nearest 10.{fr("{B}")}', "3,750", "Round 3,749 to the nearest 10.", "Rounding", "last month"),
        Wm(f'A rectangle is 7 cm long and 5 cm wide. Find its perimeter.{fr("{B} cm")}', "24 cm",
           "A rectangle is 7 cm by 5 cm. Find its perimeter.", "Perimeter", "last term"),
    ],
    student_intro="In this lesson we will continue patterns. We look at odd and even and at the units digits. We say what repeats.",
    warm_tier2="Multiplication chart for box 1; place value chart for box 2; number line for box 3; grid paper for box 4.",
    intros=dict(
        prereq=["In this problem we say if 36 is odd or even.", "In this problem we find the units digit of 274.", "In this problem we add 3 to continue."],
        ido=["In this problem we write O or E for each number.", "In this problem we write the units digits for + 4.", "In this problem we write the units digits for + 5."],
        wedo=["In this problem we continue + 2 and say odd or even.", "In this problem we write the units digits for + 6.",
              "In this problem we find what repeats for + 5 from 7.", "In this problem we check Amal's idea about the 8th number."],
        youdo=["In this problem we continue + 2 and say odd or even.", "", "", "In this problem we continue + 4 from 1.",
               "In this problem we continue + 3 from 3.", "In this problem we find the next units digit.",
               "In this problem we decide if 47 is in the pattern.", "In this problem we decide if we get an even number."],
        exit=["In this problem we write O or E and say what we notice.", "In this problem we write the units digits for + 4."]),
    tools=dict(
        prereq=[[HS(window=[31, 40])], [{"k": "pvchart", "digits": "274"}], [JL(1, 3, 3, 12)]],
        ido=[[JL(1, 3, 5, 18), HS(shade=[1, 4, 7, 10, 13, 16], window=[1, 20])], [JL(2, 4, 6, 28), HS(shade=[2, 6, 10, 14, 18, 22, 26], window=[1, 30])],
             [JL(5, 5, 5, 30), HS(multiples=5, window=[1, 30])]],
        wedo=[[JL(3, 2, 5, 14)], [JL(4, 6, 5, 36), HS(shade=[4, 10, 16, 22, 28, 34], window=[1, 40])], [JL(7, 5, 5, 34)],
              [JL(1, 3, 7, 24), HS(shade=[1, 4, 7, 10, 13, 16, 19, 22], window=[1, 30])]],
        youdo=[[JL(2, 2, 4, 12)], None, None, [JL(1, 4, 5, 22)], [JL(3, 3, 5, 20)], [JL(6, 4, 6, 32), HS(shade=[6, 10, 14, 18, 22, 26, 30], window=[1, 40])],
               [HS(shade=[2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50], window=[1, 50])], [HS(shade=[5, 15, 25, 35, 45, 55], window=[1, 60])]],
        exit=[[JL(2, 3, 4, 15)], [JL(4, 4, 4, 22)]]))
fillpics(L)
from lessons import lines as _lines
L["wedo"][2]["wide"] = True
L["wedo"][3]["wide"] = True
for _i in (6, 7):
    L["youdo"][_i]["work"] = yes_no() + _lines(1)
    L["youdo"][_i]["prompt"] += " Explain why."


# ---------- QA qw5 b03 (27 Nov): Visual / concrete support card on every problem, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def OEP(start, step, n, extra=""):
    """odd / even support: pair counters for each number on a number line."""
    nums = [start + step * i for i in range(n)]
    return SP([f"Make each number with counters: {', '.join(map(str, nums[:4]))} …", "Put the counters in pairs.", "1 left over: odd. None left over: even."],
              [f"Jump + {step} on a number line from {start}.", "Write O or E under each landing number." + extra],
              f"“Adding {step} {'keeps odd or even the same' if step % 2 == 0 else 'swaps odd and even'}, because {step} is {'even' if step % 2 == 0 else 'odd'}.”",
              [JL(start, step, n - 1), {"k": "counters", "n": start, "rows": 2}])


def UNITS(start, step, n):
    nums = [start + step * i for i in range(n)]
    return SP(["Jump a counter along a 100 square, + " + str(step) + " each time.", "Read only the ones digit of each square you land on."],
              [f"Shade {', '.join(map(str, nums))} on a 100 square.", "Look down the columns: the same columns come back."],
              "“The units digit repeats because adding " + str(step) + " moves the same way along each row of 10.”",
              [HS(shade=nums, window=[1, (max(nums) // 10 + 1) * 10]), JL(start, step, n - 1)])


SUPP = {
    "prereq": [SP(["Make 36 with counters in pairs.", "None left over: even."], ["Look at the last digit: 6 is even."], "“Only the ones digit tells odd or even.”", [{"k": "counters", "n": 36, "rows": 2}]),
               SP(["Build 274 with place value counters.", "The ones column has 4."], ["Write 274 in a chart. Circle the ones digit."], "“The units digit is the ones digit.”", [{"k": "pvchart", "digits": "274"}]),
               SP(["Jump a counter on a number track: 1, 4, 7.", "Jump 3 more: 10."], ["Draw jumps of + 3 on a number line."], "“Add 3 each time.”", [JL(1, 3, 3, 12)])],
    "ido": [OEP(1, 3, 6), UNITS(2, 4, 7), UNITS(5, 5, 6)],
    "wedo": [OEP(3, 2, 6), UNITS(4, 6, 6), UNITS(7, 5, 6),
             SP(["Make the pattern with counters: 1, 4, 7 …", "Put a red counter on every even number: 2nd, 4th, 6th."], ["Write O E O E O E O E under the 8 boxes.", "The 8th is E: 22."], "“Every 2nd number is even, so the 8th is even.”", [JL(1, 3, 7, 24), HS(shade=[4, 10, 16, 22], window=[1, 30])])],
    "youdo": [OEP(2, 2, 5),
              SP(["Jump a counter on a 100 square: 3, 8, 13, 18, 23.", "Put a cube on each one."], ["Write the units digits: 3, 8, 3, 8, 3.", "15 and 20 end in 5 and 0: not in."], "“The units digit is always 3 or 8.”", [JL(3, 5, 4), HS(shade=[3, 8, 13, 18, 23], window=[1, 30])]),
              SP(["Jump + 10 on a 100 square from 4.", "You go straight down the same column."], ["Shade 4, 14, 24, 34, 44. One column."], "“Adding 10 changes the tens, not the ones.”", [HS(shade=[4, 14, 24, 34, 44], window=[1, 50]), {"k": "pvchart", "digits": "44"}]),
              OEP(1, 4, 6), OEP(3, 3, 6), UNITS(6, 4, 7),
              SP(["Jump + 4 on a 100 square from 2.", "You only land on even numbers."], ["Shade the pattern to 50. Is 47 shaded?", "All units digits are 2, 6, 0, 4, 8."], "“Even + 4 is always even, so odd 47 never comes.”", [HS(shade=[2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50], window=[1, 50])]),
              SP(["Jump + 10 on a 100 square from 5.", "Same column every time: ends in 5."], ["Shade 5, 15, 25, 35, 45, 55."], "“Adding 10 never changes the 5, so every number is odd.”", [HS(shade=[5, 15, 25, 35, 45, 55], window=[1, 60])])],
    "exit": [OEP(2, 3, 5), UNITS(4, 4, 5)],
}
for sec, cards in SUPP.items():
    assert len(cards) == len(L[sec])
    for p, c in zip(L[sec], cards):
        p["guide"] = p["guide"] + _gd(support=c)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 by 7.", steps=["Think 8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."], point="7 is 5 + 2, so 8 × 7 is 8 fives and 8 twos.",
        ell="Frame: “8 groups of 7 is ___.”", tier2="Multiplication chart, column 7.", watch="Writing 54 or 63. Response: “8 × 5 = 40, add 8 × 2.”",
        tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}],
        support=SP(["Make 8 rows of 7 counters.", "Split each row into 5 and 2."], ["Draw an 8 by 7 array with a line after 5 columns.", "40 + 16 = 56."], "“8 sevens is 8 fives and 8 twos.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5}])),
    _gd(intro="In this box we divide 350 by 10.", steps=["350 is 35 tens.", "35 tens ÷ 10 = 35."], point="÷ 10 makes each digit 10 times smaller: it moves 1 place right.",
        ell="Frame: “350 is ___ tens.”", tier2="Place value chart.", watch="Writing 3,500 or 3.5. Response: “How many tens in 350?”",
        tools=[{"k": "pvchart", "digits": 350, "cols": ["H", "T", "O"]}],
        support=SP(["Build 350: 3 hundreds and 5 tens.", "Swap each piece for one 10 times smaller: 3 tens and 5 ones."], ["Draw the chart. Arrows move 3 and 5 one place right."], "“÷ 10: the digits move right.”", [{"k": "pvchart", "digits": 350, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 35, "cols": ["H", "T", "O"]}])),
    _gd(intro="In this box we round 3,749 to the nearest 10.", steps=["3,749 is between 3,740 and 3,750.", "Halfway is 3,745.", "3,749 is past halfway: 3,750."], point="Round to the ten that is closer on the number line.",
        ell="Frame: “3,749 is closer to ___.”", tier2="Number line 3,740 to 3,750.", watch="Writing 3,740 or 3,700. Response: “Which ten is closer?”",
        tools=[{"k": "numberline", "from": 3740, "to": 3750, "step": 1, "labels": [3740, 3745, 3750], "marks": [3749]}],
        support=SP(["Build 3,749 with place value counters.", "9 ones is more than half a ten."], ["Draw 3,740 to 3,750. Mark 3,745 and 3,749."], "“Past halfway, so it rounds up.”", [{"k": "numberline", "from": 3740, "to": 3750, "step": 1, "labels": "all", "marks": [3749]}])),
    _gd(intro="In this box we find the perimeter of a 7 cm by 5 cm rectangle.", steps=["Sides: 7, 5, 7, 5.", "7 + 5 = 12. 12 + 12 = 24 cm."], point="Perimeter is the distance all the way around: add all 4 sides.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Trace the sides with a finger.", watch="Writing 35 (area) or 12 (2 sides). Response: “Go all the way around.”",
        tools=[{"k": "grid", "cols": 7, "rows": 5}],
        support=SP(["Make the rectangle with 7 cm and 5 cm strips.", "Walk a finger around: 7, 5, 7, 5."], ["Draw it on squared paper. Label all 4 sides."], "“Around the outside: 7 + 5 + 7 + 5 = 24.”", [{"k": "grid", "cols": 7, "rows": 5}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "pvchart", "digits": 350, "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 350, "split": True}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [350]}],
        [{"k": "numberline", "from": 3740, "to": 3750, "step": 1, "labels": [3740, 3745, 3750], "marks": [3749]}, {"k": "pvchart", "digits": 3749}],
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 5}],
    ],
    "prereq": [
        [{"k": "hundred", "window": [31, 40]}, {"k": "counters", "n": 36, "rows": 2}],
        [{"k": "pvchart", "digits": "274"}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [274]}, {"k": "arrowcards", "n": 274, "split": True}],
        [{"k": "numberline", "from": 0, "to": 12, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [1, 4, 7], "outputs": [4, 7, 10]}, {"k": "hundred", "end": 100, "shade": [1, 4, 7, 10], "window": [1, 10]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 18, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [1, 4, 7, 10, 13], "outputs": [4, 7, 10, 13, 16]}, {"k": "hundred", "shade": [1, 4, 7, 10, 13, 16], "window": [1, 20]}],
        [{"k": "numberline", "from": 0, "to": 28, "jumps": [[2, 6, "+ 4"], [6, 10, "+ 4"], [10, 14, "+ 4"], [14, 18, "+ 4"], [18, 22, "+ 4"], [22, 26, "+ 4"]]}, {"k": "ruletable", "rule": "+ 4", "inputs": [2, 6, 10, 14, 18, 22], "outputs": [6, 10, 14, 18, 22, 26]}, {"k": "hundred", "shade": [2, 6, 10, 14, 18, 22, 26], "window": [1, 30]}],
        [{"k": "numberline", "from": 0, "to": 30, "jumps": [[5, 10, "+ 5"], [10, 15, "+ 5"], [15, 20, "+ 5"], [20, 25, "+ 5"], [25, 30, "+ 5"]]}, {"k": "ruletable", "rule": "+ 5", "inputs": [5, 10, 15, 20, 25], "outputs": [10, 15, 20, 25, 30]}, {"k": "hundred", "multiples": 5, "window": [1, 30]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 14, "jumps": [[3, 5, "+ 2"], [5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"], [11, 13, "+ 2"]]}, {"k": "ruletable", "rule": "+ 2", "inputs": [3, 5, 7, 9, 11], "outputs": [5, 7, 9, 11, 13]}, {"k": "hundred", "end": 100, "shade": [3, 5, 7, 9, 11, 13], "window": [1, 20]}],
        [{"k": "numberline", "from": 0, "to": 36, "jumps": [[4, 10, "+ 6"], [10, 16, "+ 6"], [16, 22, "+ 6"], [22, 28, "+ 6"], [28, 34, "+ 6"]]}, {"k": "ruletable", "rule": "+ 6", "inputs": [4, 10, 16, 22, 28], "outputs": [10, 16, 22, 28, 34]}, {"k": "hundred", "shade": [4, 10, 16, 22, 28, 34], "window": [1, 40]}],
        [{"k": "numberline", "from": 0, "to": 34, "jumps": [[7, 12, "+ 5"], [12, 17, "+ 5"], [17, 22, "+ 5"], [22, 27, "+ 5"], [27, 32, "+ 5"]]}, {"k": "ruletable", "rule": "+ 5", "inputs": [7, 12, 17, 22, 27], "outputs": [12, 17, 22, 27, 32]}, {"k": "hundred", "shade": [7, 12, 17, 22, 27, 32], "window": [1, 40]}],
        [{"k": "numberline", "from": 0, "to": 24, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"], [16, 19, "+ 3"], [19, 22, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [1, 4, 7, 10, 13, 16, 19], "outputs": [4, 7, 10, 13, 16, 19, 22]}, {"k": "hundred", "shade": [1, 4, 7, 10, 13, 16, 19, 22], "window": [1, 30]}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 12, "jumps": [[2, 4, "+ 2"], [4, 6, "+ 2"], [6, 8, "+ 2"], [8, 10, "+ 2"]]}, {"k": "ruletable", "rule": "+ 2", "inputs": [2, 4, 6, 8], "outputs": [4, 6, 8, 10]}, {"k": "hundred", "end": 100, "shade": [2, 4, 6, 8, 10], "window": [1, 10]}],
        [{"k": "numberline", "from": 0, "to": 23, "jumps": [[3, 8, "+ 5"], [8, 13, "+ 5"], [13, 18, "+ 5"], [18, 23, "+ 5"]]}, {"k": "ruletable", "rule": "+ 5", "inputs": [3, 8, 13, 18], "outputs": [8, 13, 18, 23]}, {"k": "hundred", "shade": [3, 8, 13, 18, 23], "window": [1, 30]}],
        [{"k": "numberline", "from": 0, "to": 50, "jumps": [[4, 14, "+ 10"], [14, 24, "+ 10"], [24, 34, "+ 10"], [34, 44, "+ 10"]]}, {"k": "ruletable", "rule": "+ 10", "inputs": [4, 14, 24, 34], "outputs": [14, 24, 34, 44]}, {"k": "hundred", "shade": [4, 14, 24, 34, 44], "window": [1, 50]}],
        [{"k": "numberline", "from": 0, "to": 22, "jumps": [[1, 5, "+ 4"], [5, 9, "+ 4"], [9, 13, "+ 4"], [13, 17, "+ 4"], [17, 21, "+ 4"]]}, {"k": "ruletable", "rule": "+ 4", "inputs": [1, 5, 9, 13, 17], "outputs": [5, 9, 13, 17, 21]}, {"k": "hundred", "end": 100, "shade": [1, 5, 9, 13, 17, 21], "window": [1, 30]}],
        [{"k": "numberline", "from": 0, "to": 20, "jumps": [[3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [3, 6, 9, 12, 15], "outputs": [6, 9, 12, 15, 18]}, {"k": "hundred", "end": 100, "shade": [3, 6, 9, 12, 15, 18], "window": [1, 20]}],
        [{"k": "numberline", "from": 0, "to": 32, "jumps": [[6, 10, "+ 4"], [10, 14, "+ 4"], [14, 18, "+ 4"], [18, 22, "+ 4"], [22, 26, "+ 4"], [26, 30, "+ 4"]]}, {"k": "ruletable", "rule": "+ 4", "inputs": [6, 10, 14, 18, 22, 26], "outputs": [10, 14, 18, 22, 26, 30]}, {"k": "hundred", "shade": [6, 10, 14, 18, 22, 26, 30], "window": [1, 40]}],
        [{"k": "hundred", "shade": [2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50], "window": [1, 50]}, {"k": "ruletable", "rule": "+ 4", "inputs": [2, 6, 10, 14]}, {"k": "numberline", "from": 0, "to": 50, "step": 1, "labels": [0, 2, 6, 10, 14, 18, 22], "jumps": [[2, 6, "+4"], [6, 10, "+4"], [10, 14, "+4"], [14, 18, "+4"], [18, 22, "+4"]]}],
        [{"k": "hundred", "shade": [5, 15, 25, 35, 45, 55], "window": [1, 60]}, {"k": "ruletable", "rule": "+ 10", "inputs": [5, 15, 25, 35]}, {"k": "numberline", "from": 0, "to": 55, "step": 1, "labels": [0, 5, 15, 25, 35, 45, 55], "jumps": [[5, 15, "+10"], [15, 25, "+10"], [25, 35, "+10"], [35, 45, "+10"], [45, 55, "+10"]]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 15, "jumps": [[2, 5, "+ 3"], [5, 8, "+ 3"], [8, 11, "+ 3"], [11, 14, "+ 3"]]}, {"k": "ruletable", "rule": "+ 3", "inputs": [2, 5, 8, 11], "outputs": [5, 8, 11, 14]}, {"k": "hundred", "end": 100, "shade": [2, 5, 8, 11, 14], "window": [1, 20]}],
        [{"k": "numberline", "from": 0, "to": 22, "jumps": [[4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"]]}, {"k": "ruletable", "rule": "+ 4", "inputs": [4, 8, 12, 16], "outputs": [8, 12, 16, 20]}, {"k": "hundred", "shade": [4, 8, 12, 16, 20], "window": [1, 30]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5}, {"k": "array", "rows": 8, "cols": 7, "split": 5}),
        ({"k": "pvchart", "digits": 350, "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 350, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 3749}, {"k": "numberline", "from": 3740, "to": 3750, "step": 1, "labels": "all", "marks": [3749]}),
        ({"k": "grid", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
    ],
    "prereq": [
        ({"k": "counters", "n": 36, "rows": 2}, {"k": "hundred", "window": [31, 40]}),
        ({"k": "pvchart", "digits": "274"}, {"k": "pvchart", "digits": "274"}),
        ({"k": "numberline", "from": 0, "to": 12, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"]]}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"]]}),
    ],
    "ido": [
        ({"k": "counters", "n": 1, "rows": 2}, {"k": "numberline", "from": 0, "to": 16, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"]]}),
        ({"k": "hundred", "shade": [2, 6, 10, 14, 18, 22, 26], "window": [1, 30]}, {"k": "hundred", "shade": [2, 6, 10, 14, 18, 22, 26], "window": [1, 30]}),
        ({"k": "hundred", "shade": [5, 10, 15, 20, 25, 30], "window": [1, 40]}, {"k": "hundred", "shade": [5, 10, 15, 20, 25, 30], "window": [1, 40]}),
    ],
    "wedo": [
        ({"k": "counters", "n": 3, "rows": 2}, {"k": "numberline", "from": 0, "to": 13, "jumps": [[3, 5, "+ 2"], [5, 7, "+ 2"], [7, 9, "+ 2"], [9, 11, "+ 2"], [11, 13, "+ 2"]]}),
        ({"k": "hundred", "shade": [4, 10, 16, 22, 28, 34], "window": [1, 40]}, {"k": "hundred", "shade": [4, 10, 16, 22, 28, 34], "window": [1, 40]}),
        ({"k": "hundred", "shade": [7, 12, 17, 22, 27, 32], "window": [1, 40]}, {"k": "hundred", "shade": [7, 12, 17, 22, 27, 32], "window": [1, 40]}),
        ({"k": "numberline", "from": 0, "to": 24, "jumps": [[1, 4, "+ 3"], [4, 7, "+ 3"], [7, 10, "+ 3"], [10, 13, "+ 3"], [13, 16, "+ 3"], [16, 19, "+ 3"], [19, 22, "+ 3"]]}, {"k": "hundred", "shade": [4, 10, 16, 22], "window": [1, 30]}),
    ],
    "youdo": [
        ({"k": "counters", "n": 2, "rows": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[2, 4, "+ 2"], [4, 6, "+ 2"], [6, 8, "+ 2"], [8, 10, "+ 2"]]}),
        ({"k": "hundred", "shade": [3, 8, 13, 18, 23], "window": [1, 30]}, {"k": "numberline", "from": 0, "to": 23, "jumps": [[3, 8, "+ 5"], [8, 13, "+ 5"], [13, 18, "+ 5"], [18, 23, "+ 5"]]}),
        ({"k": "hundred", "shade": [4, 14, 24, 34, 44], "window": [1, 50]}, {"k": "pvchart", "digits": "44"}),
        ({"k": "counters", "n": 1, "rows": 2}, {"k": "numberline", "from": 0, "to": 21, "jumps": [[1, 5, "+ 4"], [5, 9, "+ 4"], [9, 13, "+ 4"], [13, 17, "+ 4"], [17, 21, "+ 4"]]}),
        ({"k": "counters", "n": 3, "rows": 2}, {"k": "numberline", "from": 0, "to": 18, "jumps": [[3, 6, "+ 3"], [6, 9, "+ 3"], [9, 12, "+ 3"], [12, 15, "+ 3"], [15, 18, "+ 3"]]}),
        ({"k": "hundred", "shade": [6, 10, 14, 18, 22, 26, 30], "window": [1, 40]}, {"k": "hundred", "shade": [6, 10, 14, 18, 22, 26, 30], "window": [1, 40]}),
        ({"k": "hundred", "shade": [2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50], "window": [1, 50]}, {"k": "numberline", "from": 0, "to": 50, "step": 1, "labels": [0, 2, 6, 10, 14, 18, 22], "jumps": [[2, 6, "+4"], [6, 10, "+4"], [10, 14, "+4"], [14, 18, "+4"], [18, 22, "+4"]]}),
        ({"k": "hundred", "shade": [5, 15, 25, 35, 45, 55], "window": [1, 60]}, {"k": "numberline", "from": 0, "to": 55, "step": 1, "labels": [0, 5, 15, 25, 35, 45, 55], "jumps": [[5, 15, "+10"], [15, 25, "+10"], [25, 35, "+10"], [35, 45, "+10"], [45, 55, "+10"]]}),
    ],
    "exit": [
        ({"k": "counters", "n": 2, "rows": 2}, {"k": "numberline", "from": 0, "to": 14, "jumps": [[2, 5, "+ 3"], [5, 8, "+ 3"], [8, 11, "+ 3"], [11, 14, "+ 3"]]}),
        ({"k": "hundred", "shade": [4, 8, 12, 16, 20], "window": [1, 30]}, {"k": "hundred", "shade": [4, 8, 12, 16, 20], "window": [1, 30]}),
    ],
})
# ---- end best tools ----
