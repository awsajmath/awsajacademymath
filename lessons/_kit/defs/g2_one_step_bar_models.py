"""G2 · Solve one-step word problems using bar models (custom CCSS lesson, 2.OA.A.1).
No White Rose step: written from the standard. Every problem is a short story, a bar model (whole on top, parts
below, or two comparison bars) with a red ? for the unknown, and an equation with ? for the unknown. Covers add to,
take from, put together, compare, change unknown and start unknown, within 100. Qatari dirhams and lengths."""
from lessons import BOX, SBOX, coins_svg, lines
from defs._yb24 import gd as _gd, upgrade, calc as wcalc, Wm, wq, finish, choices as mc, TF
from defs._g2_w09 import bm, cmp, frame, eqn, vis, pick

ANS = lambda unit="": frame(f'? = {BOX} {unit}')
EQ = lambda a, op, b, r, u="": eqn(f"{a} {op} {b} = {r}") + eqn("? = {B}")

L = dict(
    id="G2_One_step_word_problems_bar_models", warm_h=30, check_h=46,
    tools=["numberline", "pv10", "counters", "hundred"],
    grade="Grade 2",
    title="Solve one-step word problems using bar models",
    ican="I can draw a bar model to solve a word problem.",
    ccss="2.OA.A.1",
    wrm="Custom CCSS lesson · #10",
    warm_domains=["Number", "Shapes", "Mass", "Money"],
    warm=[
        dict(low=dict(q=f'<p class="big">40 + 7 = {SBOX}</p>', a="47", slide="40 + 7 = ___"),
             high=dict(q=f'<p class="big">300 + 60 + 9 = {SBOX}</p>', a="369", slide="300 + 60 + 9 = ___")),
        dict(low=dict(q=f'A pentagon has {SBOX} vertices.', a="5", slide="A pentagon has ___ vertices."),
             high=dict(q=f'A triangle-based pyramid has {SBOX} faces.', a="4", slide="A triangle-based pyramid has ___ faces.")),
        dict(low=dict(q=f'A watermelon is 3 {SBOX}. g or kg?', a="kg", slide="A watermelon is 3 ___. g or kg?"),
             high=dict(q=f'A banana is 120 {SBOX}. g or kg?', a="g", slide="A banana is 120 ___. g or kg?")),
        dict(low=dict(q=f'5 coins of 10 dh = {SBOX} dirhams', a="50", slide="5 coins of 10 dh = ___ dirhams"),
             high=dict(q=f'3 coins of 25 dh = {SBOX} dirhams', a="75", slide="3 coins of 25 dh = ___ dirhams")),
    ],
    prereq=[
        dict(q=f'Find the part.<div class="vis">{bm(10, [6, "?"], W=220, h=40)}</div><p class="big">? = {SBOX}</p>', a="4", slide="The whole is 10. One part is 6. What is the other part?"),
        dict(q=f'Circle add or subtract. “How many altogether?”<p class="frame">{pick("add", "subtract")}</p>', a="add", slide="How many altogether? Add or subtract?"),
        dict(q=f'Find the missing number.<p class="big">35 + {SBOX} = 55</p>', a="20", slide="35 + ___ = 55"),
    ],
    intro=dict(
        vocab=[("bar model", "a picture of the story"), ("whole", "all of it"), ("part", "a piece")],
        svg=bm("?", [24, 15], W=320, h=64),
        rule="Read, Circle, Draw, Write, Solve.<br>? on the whole: add.<br>? on a part: subtract.",

        stem="The whole is ___. The parts are ___ and ___.",
    ),
    ido=[
        dict(prompt="There are 24 red apples and 15 green apples. How many apples altogether?", svg=bm("?", [24, 15], W=320, h=64),
             work=EQ(24, "+", 15, "?", u="apples"), a="24 + 15 = ? · ? = 39 apples",
             notes="DO: Read it twice. ASK: 'What do we know?' (24 red, 15 green.) 'What do we want?' (altogether.) Draw the whole bar with ?, the parts 24 and 15. SAY: 'The whole is missing, so I add. 24 + 15 = 39.' Check: 39 − 15 = 24."),
        dict(prompt="There are 48 balloons. 23 pop. How many balloons are left?", svg=bm(48, [23, "?"], W=320, h=64),
             work=EQ(48, "−", 23, "?", u="balloons"), a="48 − 23 = ? · ? = 25 balloons",
             notes="ASK: 'Is 48 the whole or a part?' (whole: all the balloons at the start.) Draw 48 on top, 23 popped as one part, ? as the other. SAY: 'A part is missing, so I subtract.' Check: 25 + 23 = 48."),
        dict(prompt="Saad has 36 stickers. Asma has 52 stickers. How many more stickers does Asma have?", svg=cmp("Saad", 36, "Asma", 52, diff="?"),
             work=EQ(52, "−", 36, "?", u="stickers"), a="52 − 36 = ? · ? = 16 more stickers",
             notes="SAY: 'Compare: two bars, one for each child.' Asma's bar is longer. ASK: 'Where is the extra bit?' (the dashed gap.) SAY: 'How many more is the difference. I subtract: 52 − 36 = 16.'"),
    ],
    wedo=[
        dict(prompt="27 children are on a bus. 18 more get on. How many children are on the bus now?", svg=bm("?", [27, 18], W=320),
             work=EQ(27, "+", 18, "?", u="children"), a="27 + 18 = ? · ? = 45",
             notes="Partners: A reads, B points to the ?. ASK: 'Whole or part missing?' (whole.) Add. Watch for 27 − 18 because of 'more'."),
        dict(prompt="Joud had 30 cards. Then Joud got some more. Now Joud has 47. How many cards did Joud get?", svg=bm(47, [30, "?"], W=320),
             work=eqn("30 + ? = 47") + eqn("? = {B}"), a="30 + ? = 47 · ? = 17",
             notes="SAY: 'The ? is in the middle of the story.' ASK: 'Is 47 the whole?' (yes: now Joud has 47.) 'A part is missing, so subtract: 47 − 30 = 17.' Check: 30 + 17 = 47."),
        dict(prompt="Some birds are in a tree. 12 fly away. 25 are left. How many birds were there at first?", svg=bm("?", [12, 25], W=320),
             work=eqn("? − 12 = 25") + eqn("? = {B}"), a="? − 12 = 25 · ? = 37 birds",
             notes="SAY: 'We do not know the start.' ASK: 'The birds that flew and the birds left: are they parts?' (yes.) 'The whole is missing, so add: 12 + 25 = 37.' Check: 37 − 12 = 25."),
        dict(prompt="A toy costs 65 dirhams. Laith has 40 dirhams. How many more dirhams does Laith need?", svg=cmp("Laith", 40, "Toy", 65, diff="?"),
             work=EQ(65, "−", 40, "?", u="dirhams"), a="65 − 40 = ? · ? = 25 dirhams",
             notes="SAY: 'Compare Laith's money with the price.' ASK: 'Which bar is longer?' (the toy.) 'The gap is what Laith needs. Subtract: 65 − 40 = 25 dirhams.'"),
    ],
    youdo=[
        dict(stars=1, prompt="There are 34 cats and 25 dogs. How many animals altogether?", svg=bm("?", [34, 25], W=300),
             work=EQ(34, "+", 25, "?"), a="34 + 25 = ? · ? = 59"),
        dict(stars=1, prompt="There are 56 pencils. 31 are used. Circle True or False: 56 − 31 = ? matches the story. Then find ?.", svg=bm(56, [31, "?"], W=300),
             work=TF + eqn("? = {B}"), a="True: 56 is the whole, 31 is a part, so subtract. 56 − 31 = ? · ? = 25"),
        dict(stars=1, prompt="23 boys and 14 girls are in a class. How many children? Fill in the bar.", svg=bm(None, [None, None], W=300),
             work=eqn("{B} + {B} = ?") + eqn("? = {B}"), a="Bar: ? on top, 23 and 14 below. 23 + 14 = ? · ? = 37"),
        dict(stars=2, prompt="Majid has 72 marbles. Majid gives 35 away. How many are left? Circle the number sentence.", svg=bm(72, [35, "?"], W=300),
             work=mc(["72 + 35 = ?", "72 − 35 = ?", "35 − 72 = ?"]) + eqn("? = {B}"), a="72 − 35 = ? · ? = 37"),
        dict(stars=2, prompt="A red ribbon is 45 cm. A blue ribbon is 28 cm. How much longer is the red ribbon?", svg=cmp("blue", 28, "red", 45, diff="?"),
             work=eqn("{B} − {B} = ?") + eqn("? = {B}"), a="45 − 28 = ? · ? = 17 cm"),
        dict(stars=2, prompt="There were 38 cars. More cars came. Now there are 60 cars. How many came? Circle all the number sentences that match.", svg=bm(60, [38, "?"], W=300),
             work=mc(["38 + ? = 60", "60 − 38 = ?", "38 + 60 = ?", "60 + 38 = ?"]) + eqn("? = {B}"), a="38 + ? = 60 and 60 − 38 = ? · ? = 22"),
        dict(stars=3, prompt="Rania spent 26 dirhams. Now Rania has 48 dirhams. How many dirhams did Rania have at first? Fill in the bar.", svg=bm(None, [None, None], W=300),
             work=eqn("? − 26 = 48") + eqn("? = {B}"), a="Bar: ? on top, 26 and 48 below. ? = 74 dirhams"),
        dict(stars=3, prompt="Khawla has 44 books. Tariq has 19 more books than Khawla. How many books does Tariq have? Explain why you add.", svg=cmp("Khawla", 44, "Tariq", "?", diff=19, wa=44, wb=63),
             work=eqn("{B} + {B} = ?") + eqn("? = {B}") + frame("I add because") + lines(1), a="44 + 19 = ? · ? = 63 books. Tariq has more, so Tariq's bar is Khawla's bar and 19 more: the whole is missing, so I add."),
    ],
    exit=[
        dict(prompt="There are 63 fish in a tank. 28 are sold. How many fish are left? Fill in the bar. Use ? for the unknown.",
             work=vis(bm(None, [None, None], W=300)) + eqn("{B} {S} {B} = ?") + eqn("? = {B}"), a="Bar: 63 on top, 28 and ? below. 63 − 28 = ? · ? = 35"),
        dict(prompt="There were some apples. Mom bought 25 more. Now there are 61. How many apples were there at first?",
             work=vis(bm(61, ["?", 25], W=300)) + eqn("? + 25 = 61") + eqn("? = {B}"), a="? + 25 = 61 · ? = 36"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Draw a bar model for a one-step story, put ? where the unknown is, and choose: whole missing, add; part missing, subtract: “The whole is ___. The parts are ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> decide from the BAR, not from one word. “More” can mean subtract (How many more?).</div>
<h4>Key model</h4><p>Part-whole bar (whole on top, parts below) and comparison bars (two bars, the gap is the difference).</p>
<h4>Avoid</h4><p>Key-word tricks such as “altogether means add”: decide from the bar. Large numbers before the bar is secure.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, shapes, mass, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A missing part in a bar.</li><li>? on the whole of a bar: add.</li><li>Add a multiple of 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot find a missing part to 10 with a bar, stay with objects and numbers within 20 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bar model</b> = a picture of the story</li><li><b>whole</b> = all of it</li><li><b>part</b> = a piece of the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What do we know? What do we want to find?”</li><li>“Is the ? the whole or a part?”</li><li>“Whole missing: add. Part missing: subtract.”</li></ul>
<h4>Routine</h4><p>Read, Circle, Draw, Write, Solve, every word problem. Name the bar: Put together, Take away or Compare. Check with the inverse. End with “Why? Point to ...”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put together: whole missing.</li><li>Take from: part missing.</li><li>Compare: two bars, find the gap.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds every number:</b> “Is the ? the whole? If not, subtract.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads, B points to the ? on the bar and says “whole” or “part”.</p>
<h4>Watch for</h4><ul><li><b>Unknown change or start:</b> “Put the numbers you know in the bar first. Where is the ? now?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and blank bar strips out.</p>
<h4>Skip if overloaded</h4><p>Protect: put together and take from with a bar. Leave the ★★★ start-unknown and compare problems until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>63 − 28 = ? = 35. Shows: draws the bar and subtracts for a missing part.</li><li>? + 25 = 61, ? = 36. Shows: solves a start-unknown with a bar.</li></ul>
<h4>Show call</h4><p>Show a bar with ? on top and one with ? below. “Add or subtract? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is ___. The parts are ___ and ___.” “The ? is the whole, so I add.” “The ? is a part, so I subtract.”</p><h4>Support</h4><p>Counters, cubes, blank bar strips and coins.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base 10, a pyramid shape and coins on the table.")
L["learn_guide"] = _gd(point="A bar shows the story: whole on top, parts below.",
                       ell="Pre-teach 3 words: bar model, whole, part. Act out a story with cubes, then draw it.",
                       student="“The whole is ___. The parts are ___ and ___.” Choral, partner, alone.",
                       tier2="EE access: act it out with objects and numbers within 20 before the bar (cube trains on a bar mat).")
for p, g in zip(L["prereq"], [
    _gd(point="Find a missing part to 10.", say="“6 and what make 10?”",
        ell="Frame: “The other part is ___.”",
        tier2="Ten frame with 6 counters; count the gaps.",
        watch="Writing 16 (adding). Response: “The parts make 10. Is 16 smaller than 10?”",
        stuck="Gate: if parts and wholes to 10 are not secure, use objects within 20 first."),
    _gd(point="Put together: the ? is the whole, so add.", say="“Where is the ? on the bar?”",
        ell="Gesture: hands come together.",
        tier2="Push two piles of cubes together.",
        watch="Circling subtract. Response: “Point to the ?. Is it the whole?”"),
    _gd(point="Add tens: the ones stay.", say="“35 and 2 more tens.”",
        ell="Frame: “35 + 20 = ___.”",
        tier2="Base 10: add 2 rods.",
        watch="Writing 37. Response: “20 is 2 tens, not 2 ones.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Put together: the whole is missing, so add.", say="“What do we know? What do we want?”",
        student="“The whole is missing, so I add. 24 + 15 = 39.”",
        ell="Pre-teach “altogether”. Point to each part as you read it.",
        tier2="Build 24 and 15 with cube trains on the bar.",
        steps="1. Read twice. 2. Draw the bar. 3. Put ? on the whole. 4. Add. 5. Check.",
        watch="Writing 24 − 15. Response: “Is the ? the whole or a part?”"),
    _gd(point="Take from: a part is missing, so subtract.", say="“Is 48 the whole or a part?”",
        student="“48 is the whole. A part is missing, so I subtract.”",
        ell="Teach “pop” and “left” with a gesture. Frame: “There are ___ left.”",
        tier2="48 cubes; take away 23.",
        steps="1. Whole on top: 48. 2. Known part: 23. 3. ? for the other part. 4. Subtract.",
        watch="Adding 48 + 23 = 71. Response: “Can there be more balloons left than at the start?”"),
    _gd(point="Compare: the gap between two bars.", say="“Who has more? Where is the extra bit?”",
        student="“Asma has 16 more than Saad.”",
        ell="Teach “how many more” = the difference. Use two cube towers.",
        tier2="Line up 36 and 52 cubes side by side; count the extra.",
        steps="1. Draw a bar for each child. 2. Find the gap. 3. Subtract: bigger − smaller.",
        watch="Adding 52 + 36 because of “more”. Response: “Point to the gap. We find the gap.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add to: the result is missing.", say="“More get on. Whole or part missing?”",
        student="“The whole is missing, so I add.”",
        ell="Act it out: children join a line. Frame: “Now there are ___.”",
        tier2="Cube trains of 27 and 18.",
        watch="Subtracting. Response: “More got on. Are there more or fewer now?”"),
    _gd(point="Change unknown: the ? is in the middle.", say="“Is 47 the whole?”",
        student="“30 + ? = 47. ? = 17.”",
        ell="Teach “some more” = we do not know how many. Frame: “Joud got ___ cards.”",
        tier2="Count on from 30 to 47 on a number line.",
        watch="Adding 30 + 47. Response: “47 is the whole. A part is missing.”"),
    _gd(point="Start unknown: the whole is missing.", say="“The birds that flew and the birds left are parts.”",
        student="“? − 12 = 25. 12 + 25 = 37.”",
        ell="Teach “at first” = the start. Act it out with counters.",
        tier2="Give 12 red and 25 blue counters: how many altogether?",
        watch="Subtracting 25 − 12 = 13. Response: “Did the tree have fewer birds at first, or more?”"),
    _gd(point="Compare money: how much more is needed.", say="“Which bar is longer?”",
        student="“Laith needs 25 more dirhams.”",
        ell="Teach “costs” and “need”. Frame: “Laith needs ___ more.”",
        tier2="Play dirham coins: count on from 40 to 65.",
        watch="Adding 65 + 40. Response: “The gap is what Laith needs. Subtract.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Put together: add.",
        steps="1. Read. 2. The ? is the whole. 3. Add 34 + 25.",
        tell="“The ? is the whole, so we add.”",
        ell="Frame: “There are ___ animals altogether.”",
        tier2="Base 10: tens first, then ones.",
        watch="Subtracting. Response: “Where is the ? on the bar?”"),
    _gd(point="Take from: subtract.",
        steps="1. 56 is the whole. 2. 31 are used. 3. Subtract.",
        tell="“56 is the whole. Find the part left.”",
        ell="Teach “used”. Frame: “___ are left.”",
        tier2="Count back 3 tens, then 1.",
        watch="Writing 87. Response: “Can more be left than at the start?”"),
    _gd(point="Draw the bar yourself: put together.",
        steps="1. Write 23 and 14 below. 2. Write ? on top. 3. Add.",
        tell="“Boys and girls are the parts. The class is the whole.”",
        ell="Frame: “The parts are ___ and ___.”",
        tier2="Give number cards 23, 14 and ? to place on the bar.",
        watch="Putting 23 on top. Response: “Is 23 all the children?”"),
    _gd(point="Take from: subtract.",
        steps="1. 72 is the whole. 2. 35 is a part. 3. Subtract.",
        tell="“Gives away: the start number is the whole.”",
        ell="Teach “gives away” with a gesture.",
        tier2="Base 10: take away 3 tens, then 5 ones (exchange a ten).",
        watch="Writing ? on top. Response: “Did Majid have all 72 at the start?”"),
    _gd(point="Compare lengths: subtract.",
        steps="1. Find the longer ribbon. 2. Find the gap. 3. Subtract 45 − 28.",
        tell="“Find the gap between the 2 bars.”",
        ell="Teach “longer”. Frame: “The red ribbon is ___ cm longer.”",
        tier2="Two strips of paper; line up the ends.",
        watch="Adding 45 + 28. Response: “Longer by: find the gap.”"),
    _gd(point="Change unknown: subtract to find a part.",
        steps="1. 60 is the whole. 2. 38 is a part. 3. 60 − 38.",
        tell="“Now there are 60: that is the whole.”",
        ell="Frame: “___ cars came.”",
        tier2="Count on from 38 to 60: +2, +20.",
        watch="Writing 98. Response: “Is 60 the whole?”"),
    _gd(point="Start unknown: the whole is missing.",
        steps="1. Spent and left are parts. 2. ? on top. 3. Add 26 + 48.",
        tell="“At first is before Rania spent: the whole.”",
        ell="Teach “spent” and “at first”.",
        tier2="Play dirham coins: 26 dirhams and 48 dirhams together.",
        watch="Subtracting 48 − 26 = 22. Response: “Did Rania have more at first, or less?”",
        reveals="Solves a start-unknown problem."),
    _gd(point="Compare: the bigger amount is missing, so add.",
        steps="1. Khawla's bar: 44. 2. Tariq's bar: 44 and 19 more. 3. Add.",
        tell="“Tariq has MORE, so Tariq's bar is longer.”",
        ell="Frame: “Tariq has ___ books.”",
        tier2="Cube towers: 44, then add 19.",
        watch="Subtracting 44 − 19. Response: “Does Tariq have more or fewer than Khawla?”",
        reveals="Reads “more than” from the bar, not a key word."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Draw the bar and subtract a part.",
        ell="Read aloud. Point to “left”.",
        tier2="Give cards 63, 28 and ? to place.",
        watch="Adding 63 + 28. Response: “Can more fish be left than at the start?”",
        reveals="Draws a bar and writes an equation with ?."),
    _gd(point="Start unknown with a bar.",
        ell="Teach “at first”. Frame: “There were ___ apples.”",
        tier2="Allow counters.",
        watch="Adding 61 + 25. Response: “61 is the whole now. A part is missing.”",
        reveals="Solves with the unknown at the start."),
]): p["guide"] = g


# ---------- Year build yb27 (24 Nov): spaced 4-box warm-up (Qatari dirhams), student line, intro / steps / tools,
# test formats (choose the number sentence, circle all that apply, true or false, explain why), the why behind
# add or subtract (the place of the ? on the bar) ----------
PW = lambda whole, parts, unit="": {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": unit}
CP = lambda n1, a, n2, b, unit="": {"k": "barmodel", "mode": "compare", "bars": [{"label": n1, "value": a}, {"label": n2, "value": b}], "diff": "?", "unit": unit}
COL = lambda a, b, op: {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}
NLJ = lambda a, b: {"k": "numberline", "from": a - (a % 10), "to": b + (10 - b % 10) % 10, "step": 1, "labels": "ends", "open": True, "jumps": [[a, b, f"+{b - a}"]]}
WARM4 = [
    wcalc("3 × 5 =", "15", "Multiply", "fluency"),
    Wm(wq("Write the number.", None, None) + '<p class="frame">3 hundreds, 6 tens, 9 ones</p><p class="frame">= ' + BOX + '</p>',
       "369", "3 hundreds, 6 tens, 9 ones = ___", "Place value", "last month"),
    Wm(wq("Count the money.", coins_svg([25, 25, 10, 5], grade="Grade 2"), None) + '<p class="frame">' + BOX + ' dirhams</p>',
       "65 dirhams", "Count the money: 25 dh, 25 dh, 10 dh, 5 dh. ___ dirhams", "Money", "last term"),
    Wm('Write how many vertices a pentagon has.<p class="frame">' + BOX + ' vertices</p>', "5", "Write how many vertices a pentagon has. ___ vertices", "Shapes", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find a missing part.", steps=["The whole is 10.", "One part is 6.", "6 and 4 make 10. Write 4."],
             tools=[PW(10, [6, "?"])], point="The parts make the whole, so the missing part is 10 take away 6."),
        dict(intro="In this problem we choose add or subtract.", steps=["Draw a Put together bar.", "Find the ?: the whole.", "Circle add."],
             tools=[PW("?", [3, 4])]),
        dict(intro="In this problem we find how many tens to add.", steps=["Start at 35.", "Count on in tens: 45, 55.", "2 tens: write 20."],
             tools=[{"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 45, "+10"], [45, 55, "+10"]]}],
             ell="Frame: “35 add ___ is equal to 55.”", watch="Writing 2. Response: “2 jumps of 10. How much is that?”",
             point="Only the tens digit changes, so we added tens: 2 tens is 20."),
    ],
    "ido": [
        dict(intro="In this problem we find how many apples altogether.", tools=[PW("?", [24, 15], "apples"), COL(24, 15, "+")],
             point="The ? is the whole, and the whole is all the parts together, so we add."),
        dict(intro="In this problem some balloons pop.", tools=[PW(48, [23, "?"], "balloons"), COL(48, 23, "-")],
             point="48 is the whole. A part is missing, and a part is less than the whole, so we subtract."),
        dict(intro="In this problem we compare stickers.", tools=[CP("Saad", 36, "Asma", 52, "stickers"), COL(52, 36, "-")],
             point="How many more is the gap between the two bars. The gap is the difference, so we subtract."),
    ],
    "wedo": [
        dict(intro="In this problem more children get on a bus.", steps=["The ? is the whole.", "Add: 27 + 18.", "Write 45 children."],
             tools=[PW("?", [27, 18], "children"), COL(27, 18, "+")]),
        dict(intro="In this problem Joud gets some cards.", steps=["47 is the whole.", "30 is a part.", "Subtract: 47 − 30 = 17."],
             tools=[PW(47, [30, "?"], "cards"), NLJ(30, 47)]),
        dict(intro="In this problem we find the birds at first.", steps=["Flew away and left are parts.", "The ? is the whole.", "Add: 12 + 25 = 37."],
             tools=[PW("?", [12, 25], "birds")]),
        dict(intro="In this problem Laith needs more dirhams.", steps=["Draw 2 bars: Laith and the toy.", "The gap is what Laith needs.", "Subtract: 65 − 40 = 25 dirhams."],
             tools=[CP("Laith", 40, "Toy", 65, "dirhams"), {"k": "coins", "coins": [25, 10, 5], "price": "65 dh"}]),
    ],
    "youdo": [
        dict(intro="In this problem we find all the animals.", tools=[PW("?", [34, 25], "animals")]),
        dict(intro="In this problem we check a number sentence for the pencils.", point="56 is the whole and a part is missing, so we subtract: 56 − 31 = ? is true. ? = 25.",
             steps="1. 56 is the whole. 2. 31 is a part. 3. Part missing: subtract. 4. Circle True. 5. 56 − 31 = 25.",
             tell="“Look at the bar. Where is the ?”", ell="Pre-teach “true” (right) and “false” (wrong): thumbs up, thumbs down.",
             tier2="56 cubes; take away 31.", watch="Circling False because there is no “take away” word. Response: “Is the ? a part? Then we subtract.”",
             tools=[PW(56, [31, "?"], "pencils"), COL(56, 31, "-")]),
        dict(intro="In this problem we fill in the bar ourselves.", tools=[PW("?", [23, 14], "children")]),
        dict(intro="In this problem we choose the number sentence.", point="72 is the whole and a part is missing, so we subtract: 72 − 35 = 37.",
             steps="1. 72 is the whole. 2. 35 is a part. 3. Circle 72 − 35 = ?. 4. Solve: 72 − 35 = 37.",
             tell="“Find the whole first. The whole goes first when we subtract.”", ell="Frame: “The whole is ___, so I circle ___.”",
             tier2="Cover the wrong sentences one at a time: “Does this match the bar?”", watch="Circling 35 − 72. Response: “Can we take 72 from 35? Start with the whole.”",
             tools=[PW(72, [35, "?"], "marbles"), COL(72, 35, "-")]),
        dict(intro="In this problem we compare 2 ribbons.", point="How much longer is the gap between the bars. The gap is the difference, so we subtract: 45 − 28 = 17 cm.",
             tools=[CP("blue", 28, "red", 45, "cm"), COL(45, 28, "-")]),
        dict(intro="In this problem we circle every number sentence that matches.", point="60 is the whole and 38 is a part. Both 38 + ? = 60 and 60 − 38 = ? find the missing part: 22.",
             steps="1. 60 is the whole. 2. 38 is a part. 3. Circle each sentence with ? as the missing part. 4. Solve: 60 − 38 = 22.",
             tell="“There can be more than 1 answer. Check every sentence.”", ell="Teach “all”: more than 1. Frame: “___ matches because ___.”",
             tier2="Count on from 38 to 60 on a number line: +2, +20.", watch="Circling only one sentence. Response: “Check them all. Is 60 − 38 = ? the same story?”",
             tools=[PW(60, [38, "?"], "cars"), NLJ(38, 60)], reveals="Sees that an addition and a subtraction can match the same bar."),
        dict(intro="In this problem we find what Rania had at first.", tools=[PW("?", [26, 48], "dirhams")]),
        dict(intro="In this problem we find Tariq's books and explain why we add.", point="Tariq's bar is Khawla's bar and 19 more. The ? is the whole of Tariq's bar, so we add: 63.",
             tell="“Tariq has MORE, so Tariq's bar is longer. Explain with the bar.”", ell="Frame: “I add because Tariq has ___ more than Khawla.”",
             tools=[CP("Khawla", 44, "Tariq", 63, "books"), COL(44, 19, "+")]),
    ],
    "exit": [
        dict(intro="In this problem we draw the bar for the fish.", steps=["63 is the whole.", "28 is a part.", "Subtract: 35."], tools=[PW(63, [28, "?"], "fish")]),
        dict(intro="In this problem we find the apples at first.", steps=["61 is the whole now.", "25 is a part.", "Subtract: 61 − 25 = 36."], tools=[PW(61, ["?", 25], "apples")]),
    ],
}, WARM4, "In this lesson we will draw a bar model for a word problem. The bar shows us to add or subtract.",
   "Read every box aloud. Have a multiplication chart, base 10, play dirham coins and a pentagon shape ready.",
   learn=dict(intro="In this part we learn 3 words: bar model, whole, part.",
              point="The whole is all the parts together. Whole missing: add the parts. Part missing: take the known part from the whole. We decide from the bar, not from one word."))
# test order: the circle-all problem first in ★★, so it stays on the sheet (order 3 ★, 3 ★★, 2 ★★★)
_y = L["youdo"]
L["youdo"] = [_y[0], _y[1], _y[2], _y[5], _y[3], _y[4], _y[6], _y[7]]
finish(L)

# the money We Do (Laith and the toy) before the birds, so the Extra Practice cap drops the birds (start unknown is
# practised again in You Do 7 and Exit 2), not the only dirham problem
L["wedo"][2], L["wedo"][3] = L["wedo"][3], L["wedo"][2]

# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gdl(support=s)
JOIN = lambda a, b: [f"Make a cube train of {a} and a cube train of {b} (rods and cubes).", "Join the trains: that is the whole.", "Count the rods, then the cubes."]
TAKE = lambda w, a: [f"Make a cube train of {w} (the whole).", f"Break off {a}.", "Count the part that is left."]
CMPC = lambda a, b: [f"Make cube trains of {a} and {b}.", "Line them up at one end.", "Count the extra cubes on the longer train."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Put 10 counters on a ten frame.", "Cover 6 of them.", "Count the ones you can see: 4."], ["Draw the bar: 10 on top, 6 and ? below.", "10 − 6 = 4."], "“6 and 4 make 10.”", [PW(10, [6, "?"]), {"k": "tenframe", "count": 6}]),
    (["Make 2 piles of counters.", "Push them together: the whole.", "The ? is the whole: add."], ["Draw a bar with ? on top and 2 parts below."], "“The whole is missing, so add.”", [PW("?", [3, 4])]),
    (["Build 35 with rods and cubes.", "Add rods until you have 55.", "Count the rods you added: 2, so 20."], ["Number line from 35.", "Jump in 10s to 55: 2 jumps, 20."], "“35 and 20 make 55.”", [{"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 45, "+10"], [45, 55, "+10"]]}, {"k": "bundles", "tens": 3, "ones": 5}]),
    (JOIN(24, 15), ["Draw the bar: ? on top, 24 and 15 below.", "Tens 30, ones 9: 39."], "“The whole is missing, so I add.”", [PW("?", [24, 15], "apples"), {"k": "bundles", "tens": 3, "ones": 9}]),
    (TAKE(48, 23), ["Draw the bar: 48 on top, 23 and ?.", "48 − 23: tens 20, ones 5: 25."], "“A part is missing, so I subtract.”", [PW(48, [23, "?"], "balloons"), {"k": "bundles", "tens": 4, "ones": 8}]),
    (CMPC(36, 52), ["Draw 2 bars: Saad 36, Asma 52.", "Mark the gap with ?.", "Count on from 36 to 52: 16."], "“How many more: the gap. Subtract.”", [CP("Saad", 36, "Asma", 52, "stickers"), NLJ(36, 52)]),
    (JOIN(27, 18), ["Draw the bar: ? on top, 27 and 18.", "27 + 3 = 30, + 15 = 45."], "“More get on: the whole grows. Add.”", [PW("?", [27, 18], "children"), {"k": "numberline", "from": 20, "to": 50, "step": 1, "labels": "ends", "open": True, "jumps": [[27, 30, "+3"], [30, 45, "+15"]]}]),
    (["Make a train of 30 cubes.", "Add cubes until it is 47.", "Count the cubes you added: 17."], ["Draw the bar: 47 on top, 30 and ?.", "Count on from 30 to 47: 17."], "“The change is a part. Subtract or count on.”", [PW(47, [30, "?"], "cards"), NLJ(30, 47)]),
    (["Put 40 dh in play coins (25 + 10 + 5).", "Put the 65 dh price card beside it.", "Add coins to reach 65: 25 dh more."], ["Draw 2 bars: Laith 40, Toy 65.", "The gap is what Laith needs: 65 − 40 = 25."], "“The gap is what Laith still needs.”", [CP("Laith", 40, "Toy", 65, "dirhams"), {"k": "coins", "coins": [25, 10, 5], "price": "65 dh", "grade": "Grade 2"}]),
    (["Put 25 counters (birds left) and 12 counters (flew away) on the table.", "Put them together: all the birds at first.", "Count: 37."], ["Draw the bar: ? on top, 12 and 25 below.", "12 + 25 = 37."], "“The start is the whole: add the parts.”", [PW("?", [12, 25], "birds")]),
    (JOIN(34, 25), ["Draw the bar: ? on top, 34 and 25.", "Tens 50, ones 9: 59."], "“The ? is the whole: add.”"
, [PW("?", [34, 25], "animals"), {"k": "bundles", "tens": 5, "ones": 9}]),
    (TAKE(56, 31), ["Draw the bar: 56 on top, 31 and ?.", "56 − 31 = 25."], "“56 is the whole, 31 is a part: subtract. True.”", [PW(56, [31, "?"], "pencils")]),
    (JOIN(23, 14), ["Draw the bar: ? on top, 23 and 14 below.", "23 + 14 = 37."], "“Boys and girls are parts. The class is the whole.”", [PW("?", [23, 14], "children")]),
    (["Make a train of 38 cubes.", "Add cubes until it is 60.", "Count the cubes added: 22."], ["Draw the bar: 60 on top, 38 and ?.", "38 + ? = 60 and 60 − 38 = ? both fit."], "“One bar, two number sentences.”", [PW(60, [38, "?"], "cars"), NLJ(38, 60)]),
    (TAKE(72, 35), ["Draw the bar: 72 on top, 35 and ?.", "72 − 35: 72 − 30 = 42, − 5 = 37."], "“Gives away: a part is missing. Subtract.”", [PW(72, [35, "?"], "marbles"), {"k": "numberline", "from": 30, "to": 80, "step": 1, "labels": "ends", "open": True, "jumps": [[72, 42, "−30"], [42, 37, "−5"]]}]),
    (["Cut ribbons 45 cm and 28 cm (or cube trains).", "Line them up at one end.", "Measure the extra on the red ribbon: 17 cm."], ["Draw 2 bars: blue 28, red 45.", "Count on from 28 to 45: 17."], "“How much longer: the gap. Subtract.”", [CP("blue", 28, "red", 45, "cm"), {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 28}]),
    (["Put out 48 dh (what Rania has now) and 26 dh (what Rania spent).", "Put them together: what Rania had at first.", "Count: 74 dh."], ["Draw the bar: ? on top, 26 and 48 below.", "26 + 48 = 74."], "“At first is the whole: add the parts.”", [PW("?", [26, 48], "dirhams"), {"k": "coins", "coins": [25, 25, 10, 10, 1, 1, 1, 1], "grade": "Grade 2"}]),
    (["Make a train of 44 cubes for Khawla.", "Make Tariq's: 44 cubes and 19 more.", "Count Tariq's: 63."], ["Draw 2 bars: Khawla 44, Tariq 44 and 19 more.", "44 + 19 = 63."], "“Tariq has more: his bar is Khawla's bar and 19 more. Add.”", [CP("Khawla", 44, "Tariq", "?", "books"), NLJ(44, 63)]),
    (TAKE(63, 28), ["Draw the bar: 63 on top, 28 and ?.", "63 − 28: 63 − 30 = 33, + 2 = 35."], "“Sold: a part is missing. Subtract.”", [PW(63, [28, "?"], "fish")]),
    (["Make a train of 61 cubes (now).", "Break off the 25 Mom bought.", "Count what is left: 36 at first."], ["Draw the bar: 61 on top, ? and 25.", "61 − 25 = 36."], "“61 is the whole now. The start is a part.”", [PW(61, ["?", 25], "apples")]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gdl(intro="In this box we find 3 × 5.", steps=["3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
         point="3 × 5 means 3 groups of 5; counting in 5s 3 times gives 15.", ell="Frame: “3 groups of 5 is ___.”",
         tier2="Show 3 hands of 5 fingers.", watch="Writing 8 (adds). Response: “3 groups of 5. Count in 5s.”",
         tools=[{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}],
         support=dict(concrete=["Make 3 cups of 5 counters.", "Count in 5s: 15."], visual=["Draw a 3 by 5 array.", "Count in 5s down the rows."],
                      say="“3 fives is 15.”", tools=[{"k": "array", "rows": 3, "cols": 5}])),
    _gdl(intro="In this box we write 3 hundreds, 6 tens and 9 ones.", steps=["3 hundreds: 300.", "6 tens: 60.", "9 ones: 9. Write 369."],
         point="Each digit sits in its place: 3 in hundreds, 6 in tens, 9 in ones makes 369.", ell="Frame: “3 hundreds, 6 tens, 9 ones is ___.”",
         tier2="Build it with flats, rods and cubes.", watch="Writing 30069. Response: “One digit in each place.”",
         tools=[{"k": "pvchart", "digits": 369}],
         support=dict(concrete=["Lay out 3 flats, 6 rods, 9 cubes.", "Count: 100, 200, 300, 310 ... 360, 361 ... 369."], visual=["Draw a place value chart.", "Write 3, 6, 9 in Hundreds, Tens, Ones."],
                      say="“300 and 60 and 9 is 369.”", tools=[{"k": "pvchart", "digits": 369}])),
    _gdl(intro="In this box we count the money.", steps=["Start with the biggest coins: 25, 50.", "Count on 10: 60.", "Count on 5: 65 dirhams."],
         point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
         tier2="Touch each coin as you count on.", watch="Writing 4 (counts coins). Response: “Count the dirhams, not the coins.”",
         tools=[{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}],
         support=dict(concrete=["Lay out play coins: 25, 25, 10, 5 dh.", "Count on: 25, 50, 60, 65."], visual=["Number line 0 to 70.", "Jump 25, 25, 10, 5."],
                      say="“65 dirhams.”", tools=[{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}])),
    _gdl(intro="In this box we write how many vertices a pentagon has.", steps=["Picture a pentagon: 5 sides.", "A vertex is a corner.", "5 corners: write 5."],
         point="A pentagon has 5 sides, and 5 sides meet at 5 vertices.", ell="Frame: “A pentagon has ___ vertices.”",
         tier2="Hold a pentagon shape and touch each corner.", watch="Writing 6. Response: “Touch and count each corner once.”",
         tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}],
         support=dict(concrete=["Make a pentagon on a geoboard.", "Touch each corner peg: 5."], visual=["Draw a pentagon.", "Dot and number each corner."],
                      say="“5 sides, 5 vertices.”", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The bar model first, then the bar builder (students draw it), then the number line or column.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "pvchart", "digits": 369}, {"k": "base10", "a": 369, "op": "show"}, {"k": "arrowcards", "n": 369, "split": True}],
        [{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 65, "step": 5, "labels": [25, 50, 60, 65], "jumps": [[25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": ""}, {"k": "barbuilder", "story": "The whole is 10. One part is 6. What is the other part?", "target": {"mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": ""}}, {"k": "partwhole", "whole": 10, "parts": [6, "?"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": ""}, {"k": "barbuilder", "story": "How many altogether? Add or subtract?", "target": {"mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": ""}}, {"k": "partwhole", "whole": "?", "parts": [3, 4]}],
        [{"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 45, "+10"], [45, 55, "+10"]]}, {"k": "bundles", "tens": 3, "ones": 5}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [24, 15], "unit": "apples"}, {"k": "barbuilder", "story": "There are 24 red apples and 15 green apples. How many apples altogether?", "target": {"mode": "partwhole", "whole": "?", "parts": [24, 15], "unit": "apples"}}, {"k": "numberline", "from": 24, "to": 39, "step": 1, "labels": [24, 34, 39], "jumps": [[24, 34, "+10"], [34, 39, "+5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [23, "?"], "unit": "balloons"}, {"k": "barbuilder", "story": "There are 48 balloons. 23 pop. How many balloons are left?", "target": {"mode": "partwhole", "whole": 48, "parts": [23, "?"], "unit": "balloons"}}, {"k": "numberline", "from": 25, "to": 48, "step": 1, "labels": [25, 28, 48], "jumps": [[48, 28, "−20"], [28, 25, "−3"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Saad", "value": 36}, {"label": "Asma", "value": 52}], "diff": "?", "unit": "stickers"}, {"k": "barbuilder", "story": "Saad has 36 stickers. Asma has 52 stickers. How many more stickers does Asma have?", "target": {"mode": "compare", "bars": [{"label": "Saad", "value": 36}, {"label": "Asma", "value": 52}], "diff": "?", "unit": "stickers"}}, {"k": "numberline", "from": 30, "to": 60, "step": 1, "labels": "ends", "open": True, "jumps": [[36, 52, "+16"]]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [27, 18], "unit": "children"}, {"k": "barbuilder", "story": "27 children are on a bus. 18 more get on. How many children are on the bus now?", "target": {"mode": "partwhole", "whole": "?", "parts": [27, 18], "unit": "children"}}, {"k": "numberline", "from": 20, "to": 50, "step": 1, "labels": "ends", "open": True, "jumps": [[27, 30, "+3"], [30, 45, "+15"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 47, "parts": [30, "?"], "unit": "cards"}, {"k": "barbuilder", "story": "Joud had 30 cards. Then Joud got some more. Now Joud has 47. How many cards did Joud get?", "target": {"mode": "partwhole", "whole": 47, "parts": [30, "?"], "unit": "cards"}}, {"k": "numberline", "from": 30, "to": 50, "step": 1, "labels": "ends", "open": True, "jumps": [[30, 47, "+17"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Laith", "value": 40}, {"label": "Toy", "value": 65}], "diff": "?", "unit": "dirhams"}, {"k": "barbuilder", "story": "A toy costs 65 dirhams. Laith has 40 dirhams. How many more dirhams does Laith need?", "target": {"mode": "compare", "bars": [{"label": "Laith", "value": 40}, {"label": "Toy", "value": 65}], "diff": "?", "unit": "dirhams"}}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "labels": [25, 35, 40], "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 25], "unit": "birds"}, {"k": "barbuilder", "story": "Some birds are in a tree. 12 fly away. 25 are left. How many birds were there at first?", "target": {"mode": "partwhole", "whole": "?", "parts": [12, 25], "unit": "birds"}}, {"k": "partwhole", "whole": "?", "parts": [12, 25]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25], "unit": "animals"}, {"k": "barbuilder", "story": "There are 34 cats and 25 dogs. How many animals altogether?", "target": {"mode": "partwhole", "whole": "?", "parts": [34, 25], "unit": "animals"}}, {"k": "partwhole", "whole": "?", "parts": [34, 25]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 56, "parts": [31, "?"], "unit": "pencils"}, {"k": "barbuilder", "story": "There are 56 pencils. 31 are used. Circle True or False: 56 − 31 = ? matches the story. Then find ?.", "target": {"mode": "partwhole", "whole": 56, "parts": [31, "?"], "unit": "pencils"}}, {"k": "numberline", "from": 20, "to": 60, "step": 10, "labels": [20, 25, 26, 56, 60], "jumps": [[56, 26, "−30"], [26, 25, "−1"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23, 14], "unit": "children"}, {"k": "barbuilder", "story": "23 boys and 14 girls are in a class. How many children? Fill in the bar.", "target": {"mode": "partwhole", "whole": "?", "parts": [23, 14], "unit": "children"}}, {"k": "partwhole", "whole": "?", "parts": [23, 14]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [38, "?"], "unit": "cars"}, {"k": "barbuilder", "story": "There were 38 cars. More cars came. Now there are 60 cars. How many came? Circle all the number sentences that match.", "target": {"mode": "partwhole", "whole": 60, "parts": [38, "?"], "unit": "cars"}}, {"k": "numberline", "from": 30, "to": 60, "step": 1, "labels": "ends", "open": True, "jumps": [[38, 60, "+22"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [35, "?"], "unit": "marbles"}, {"k": "barbuilder", "story": "Majid has 72 marbles. Majid gives 35 away. How many are left? Circle the number sentence.", "target": {"mode": "partwhole", "whole": 72, "parts": [35, "?"], "unit": "marbles"}}, {"k": "numberline", "from": 30, "to": 80, "step": 1, "labels": "ends", "open": True, "jumps": [[72, 42, "−30"], [42, 37, "−5"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 28}, {"label": "red", "value": 45}], "diff": "?", "unit": "cm"}, {"k": "barbuilder", "story": "A red ribbon is 45 cm. A blue ribbon is 28 cm. How much longer is the red ribbon?", "target": {"mode": "compare", "bars": [{"label": "blue", "value": 28}, {"label": "red", "value": 45}], "diff": "?", "unit": "cm"}}, {"k": "numberline", "from": 17, "to": 45, "step": 1, "labels": [17, 25, 45], "jumps": [[45, 25, "−20"], [25, 17, "−8"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 48], "unit": "dirhams"}, {"k": "barbuilder", "story": "Rania spent 26 dirhams. Now Rania has 48 dirhams. How many dirhams did Rania have at first? Fill in the bar.", "target": {"mode": "partwhole", "whole": "?", "parts": [26, 48], "unit": "dirhams"}}, {"k": "numberline", "from": 25, "to": 74, "step": 1, "labels": [25, 50, 60, 70, 71, 72, 73, 74], "jumps": [[25, 50, "+25"], [50, 60, "+10"], [60, 70, "+10"], [70, 71, "+1"], [71, 72, "+1"], [72, 73, "+1"], [73, 74, "+1"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Khawla", "value": 44}, {"label": "Tariq", "value": 63}], "diff": "?", "unit": "books"}, {"k": "barbuilder", "story": "Khawla has 44 books. Tariq has 19 more books than Khawla. How many books does Tariq have? Explain why you add.", "target": {"mode": "compare", "bars": [{"label": "Khawla", "value": 44}, {"label": "Tariq", "value": 63}], "diff": "?", "unit": "books"}}, {"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": "ends", "open": True, "jumps": [[44, 63, "+19"]]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 63, "parts": [28, "?"], "unit": "fish"}, {"k": "barbuilder", "story": "There are 63 fish in a tank. 28 are sold. How many fish are left? Fill in the bar. Use ? for the unknown.", "target": {"mode": "partwhole", "whole": 63, "parts": [28, "?"], "unit": "fish"}}, {"k": "partwhole", "whole": 63, "parts": [28, "?"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 61, "parts": ["?", 25], "unit": "apples"}, {"k": "barbuilder", "story": "There were some apples. Mom bought 25 more. Now there are 61. How many apples were there at first?", "target": {"mode": "partwhole", "whole": 61, "parts": ["?", 25], "unit": "apples"}}, {"k": "partwhole", "whole": 61, "parts": ["?", 25]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}),
        ([{"k": "base10", "a": 369, "op": "show"}, {"k": "pvchart", "digits": 369}], {"k": "pvchart", "digits": 369}),
        ({"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 65, "step": 5, "labels": [25, 50, 60, 65], "jumps": [[25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 6}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": ""}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "unit": ""}, {"k": "partwhole", "whole": "?", "parts": [3, 4]}),
        ({"k": "bundles", "tens": 3, "ones": 5}, {"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 45, "+10"], [45, 55, "+10"]]}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [24, 15], "unit": "apples"}),
        ({"k": "bundles", "tens": 4, "ones": 8}, {"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [23, "?"], "unit": "balloons"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Saad", "value": 36}, {"label": "Asma", "value": 52}], "diff": "?", "unit": "stickers"}, {"k": "numberline", "from": 30, "to": 60, "step": 1, "labels": "ends", "open": True, "jumps": [[36, 52, "+16"]]}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [27, 18], "unit": "children"}, {"k": "numberline", "from": 20, "to": 50, "step": 1, "labels": "ends", "open": True, "jumps": [[27, 30, "+3"], [30, 45, "+15"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 47, "parts": [30, "?"], "unit": "cards"}, {"k": "numberline", "from": 30, "to": 50, "step": 1, "labels": "ends", "open": True, "jumps": [[30, 47, "+17"]]}),
        ({"k": "coins", "coins": [25, 10, 5], "price": "65 dh"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Laith", "value": 40}, {"label": "Toy", "value": 65}], "diff": "?", "unit": "dirhams"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 25], "unit": "birds"}, {"k": "partwhole", "whole": "?", "parts": [12, 25]}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 5, "ones": 9}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25], "unit": "animals"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 56, "parts": [31, "?"], "unit": "pencils"}, {"k": "column", "op": "-", "a": 56, "b": 31, "mode": "steps"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23, 14], "unit": "children"}, {"k": "partwhole", "whole": "?", "parts": [23, 14]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [38, "?"], "unit": "cars"}, {"k": "numberline", "from": 30, "to": 60, "step": 1, "labels": "ends", "open": True, "jumps": [[38, 60, "+22"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [35, "?"], "unit": "marbles"}, {"k": "numberline", "from": 30, "to": 80, "step": 1, "labels": "ends", "open": True, "jumps": [[72, 42, "−30"], [42, 37, "−5"]]}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 28}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 28}, {"label": "red", "value": 45}], "diff": "?", "unit": "cm"}),
        ({"k": "coins", "coins": [25, 25, 10, 10, 1, 1, 1, 1], "grade": "Grade 2"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 48], "unit": "dirhams"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Khawla", "value": 44}, {"label": "Tariq", "value": "?"}], "diff": "?", "unit": "books"}, {"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": "ends", "open": True, "jumps": [[44, 63, "+19"]]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 63, "parts": [28, "?"], "unit": "fish"}, {"k": "partwhole", "whole": 63, "parts": [28, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 61, "parts": ["?", 25], "unit": "apples"}, {"k": "partwhole", "whole": 61, "parts": ["?", 25]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[368, 369, 370], answer=369, correct_when='Shows 369 (number cards, arrow cards or base ten): 369', tool={'k': 'pvchart', 'digits': 369}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['55 dirhams', '65 dirhams', '75 dirhams'], answer='65 dirhams', correct_when='Points to or taps 65 dirhams: 65 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10, 5], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['vertices']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [6, '?'], 'unit': ''}),
        dict(mode='hold_up', card='word', prompt='Show the card: Add or subtract?', choices=['Add', 'subtract'], answer='Add', correct_when='Shows Add: add', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [3, 4], 'unit': ''}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 5, 'labels': 'all', 'jumps': [[35, 45, '+10'], [45, 55, '+10']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 + 15 with your number cards.', choices=[38, 39, 40], answer=39, correct_when='Shows 39 (the number cards): 24 + 15 = ? · ? = 39 apples', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [24, 15], 'unit': 'apples'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 − 23 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 48 − 23 = ? · ? = 25 balloons', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 48, 'parts': [23, '?'], 'unit': 'balloons'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 − 36 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 52 − 36 = ? · ? = 16 more stickers', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Saad', 'value': 36}, {'label': 'Asma', 'value': 52}], 'diff': '?', 'unit': 'stickers'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 27 + 18 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 27 + 18 = ? · ? = 45', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [27, 18], 'unit': 'children'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 30 + ? = 47 · ? = 17', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 47, 'parts': [30, '?'], 'unit': 'cards'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 − 40 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 65 − 40 = ? · ? = 25 dirhams', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Laith', 'value': 40}, {'label': 'Toy', 'value': 65}], 'diff': '?', 'unit': 'dirhams'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): ? − 12 = 25 · ? = 37 birds', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [12, 25], 'unit': 'birds'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 25 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 34 + 25 = ? · ? = 59', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [34, 25], 'unit': 'animals'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: 56 is the whole, 31 is a part, so subtract. 56 − 31 = ? · ? = 25', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 56, 'parts': [31, '?'], 'unit': 'pencils'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 after the steps: Bar: ? on top, 23 and 14 below. 23 + 14 = ? · ? = 37', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [23, 14], 'unit': 'children'}),
        dict(mode='point', prompt='Point to all the number sentences that match.', correct_when='Points to 38 + ? = 60 and 60 − 38 = ? · ? = 22', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 60, 'parts': [38, '?'], 'unit': 'cars'}),
        dict(mode='say', prompt='Tell me the number sentence.', frame='___ − ___ = ?.', correct_when='Says it (or holds up the number cards): 72 − 35 = ? · ? = 37', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 72, 'parts': [35, '?'], 'unit': 'marbles'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 cm after the steps: 45 − 28 = ? · ? = 17 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'blue', 'value': 28}, {'label': 'red', 'value': 45}], 'diff': '?', 'unit': 'cm'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[73, 74, 75], answer=74, correct_when='Shows 74 (the number cards): Bar: ? on top, 26 and 48 below. ? = 74 dirhams', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [26, 48], 'unit': 'dirhams'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when="Says it (or points while the adult says it): 44 + 19 = ? · ? = 63 books. Tariq has more, so Tariq's bar is Khawla's bar and 19 more: the ...", tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Khawla', 'value': 44}, {'label': 'Tariq', 'value': 63}], 'diff': '?', 'unit': 'books'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 after the steps: Bar: 63 on top, 28 and ? below. 63 − 28 = ? · ? = 35', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 63, 'parts': [28, '?'], 'unit': 'fish'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): ? + 25 = 61 · ? = 36', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 61, 'parts': ['?', 25], 'unit': 'apples'}),
    ],
})

# ---------- rewrite-wordprob (Tim, 6 Dec, mockup rewrite-2): Read, Circle, Draw, Write, Solve with the schema name,
# one action per line, ending with a Why prompt answered by pointing; Learn words with a picture first ----------
import defs._wordprob as WP  # noqa: E402
WP.rcdws(L, {
    "ido": ["Put together", "Take away", "Compare"],
    "wedo": ["Put together", "Put together", "Compare", "Take away"],
    "youdo": ["Put together", None, "Put together", None, None, "Compare", ("Take away", "? − 26 = 48 · ? = 74"), "Compare"],
    "exit": ["Take away", "Put together"],
})
WP.vpics(L)
