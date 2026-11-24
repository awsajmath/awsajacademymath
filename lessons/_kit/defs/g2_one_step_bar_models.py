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
        dict(q=f'“How many altogether?”<p class="frame">{pick("add", "subtract")}</p>', a="add", slide="How many altogether? Add or subtract?"),
        dict(q=f'Find the missing number.<p class="big">35 + {SBOX} = 55</p>', a="20", slide="35 + ___ = 55"),
    ],
    intro=dict(
        vocab=[("bar model", "a picture of the story"), ("whole", "all of it"), ("part", "a piece")],
        svg=bm("?", [24, 15], W=320, h=64),
        rule="Draw the bar. Put ? on the unknown. Whole missing: add. Part missing: subtract.",
        stem="The whole is ___. The parts are ___ and ___.",
    ),
    ido=[
        dict(prompt="There are 24 red apples and 15 green apples. How many apples altogether?", svg=bm("?", [24, 15], W=320, h=64),
             work=EQ(24, "+", 15, "?", u="apples"), a="24 + 15 = ? · ? = 39 apples",
             notes="DO: Read it twice. ASK: 'What do we know?' (24 red, 15 green.) 'What do we want?' (altogether.) Draw the whole bar with ?, the parts 24 and 15. SAY: 'The whole is missing, so I add. 24 + 15 = 39.' Check: 39 − 15 = 24."),
        dict(prompt="There are 48 balloons. 23 pop. How many balloons are left?", svg=bm(48, [23, "?"], W=320, h=64),
             work=EQ(48, "−", 23, "?", u="balloons"), a="48 − 23 = ? · ? = 25 balloons",
             notes="ASK: 'Is 48 the whole or a part?' (whole: all the balloons at the start.) Draw 48 on top, 23 popped as one part, ? as the other. SAY: 'A part is missing, so I subtract.' Check: 25 + 23 = 48."),
        dict(prompt="Sam has 36 stickers. Ana has 52 stickers. How many more stickers does Ana have?", svg=cmp("Sam", 36, "Ana", 52, diff="?"),
             work=EQ(52, "−", 36, "?", u="stickers"), a="52 − 36 = ? · ? = 16 more stickers",
             notes="SAY: 'Compare: two bars, one for each child.' Ana's bar is longer. ASK: 'Where is the extra bit?' (the dashed gap.) SAY: 'How many more is the difference. I subtract: 52 − 36 = 16.'"),
    ],
    wedo=[
        dict(prompt="27 children are on a bus. 18 more get on. How many children are on the bus now?", svg=bm("?", [27, 18], W=320),
             work=EQ(27, "+", 18, "?", u="children"), a="27 + 18 = ? · ? = 45",
             notes="Partners: A reads, B points to the ?. ASK: 'Whole or part missing?' (whole.) Add. Watch for 27 − 18 because of 'more'."),
        dict(prompt="Jo had 30 cards. Then Jo got some more. Now Jo has 47. How many cards did Jo get?", svg=bm(47, [30, "?"], W=320),
             work=eqn("30 + ? = 47") + eqn("? = {B}"), a="30 + ? = 47 · ? = 17",
             notes="SAY: 'The ? is in the middle of the story.' ASK: 'Is 47 the whole?' (yes: now Jo has 47.) 'A part is missing, so subtract: 47 − 30 = 17.' Check: 30 + 17 = 47."),
        dict(prompt="Some birds are in a tree. 12 fly away. 25 are left. How many birds were there at first?", svg=bm("?", [12, 25], W=320),
             work=eqn("? − 12 = 25") + eqn("? = {B}"), a="? − 12 = 25 · ? = 37 birds",
             notes="SAY: 'We do not know the start.' ASK: 'The birds that flew and the birds left: are they parts?' (yes.) 'The whole is missing, so add: 12 + 25 = 37.' Check: 37 − 12 = 25."),
        dict(prompt="A toy costs 65 dirhams. Lee has 40 dirhams. How many more dirhams does Lee need?", svg=cmp("Lee", 40, "Toy", 65, diff="?"),
             work=EQ(65, "−", 40, "?", u="dirhams"), a="65 − 40 = ? · ? = 25 dirhams",
             notes="SAY: 'Compare Lee's money with the price.' ASK: 'Which bar is longer?' (the toy.) 'The gap is what Lee needs. Subtract: 65 − 40 = 25 dirhams.'"),
    ],
    youdo=[
        dict(stars=1, prompt="There are 34 cats and 25 dogs. How many animals altogether?", svg=bm("?", [34, 25], W=300),
             work=EQ(34, "+", 25, "?"), a="34 + 25 = ? · ? = 59"),
        dict(stars=1, prompt="There are 56 pencils. 31 are used. How many are left? True or false: 56 − 31 = ? matches the story.", svg=bm(56, [31, "?"], W=300),
             work=TF + eqn("? = {B}"), a="True: 56 is the whole, 31 is a part, so subtract. 56 − 31 = ? · ? = 25"),
        dict(stars=1, prompt="23 boys and 14 girls are in a class. How many children? Fill in the bar.", svg=bm(None, [None, None], W=300),
             work=eqn("{B} + {B} = ?") + eqn("? = {B}"), a="Bar: ? on top, 23 and 14 below. 23 + 14 = ? · ? = 37"),
        dict(stars=2, prompt="Max has 72 marbles. Max gives 35 away. How many are left? Circle the number sentence.", svg=bm(72, [35, "?"], W=300),
             work=mc(["72 + 35 = ?", "72 − 35 = ?", "35 − 72 = ?"]) + eqn("? = {B}"), a="72 − 35 = ? · ? = 37"),
        dict(stars=2, prompt="A red ribbon is 45 cm. A blue ribbon is 28 cm. How much longer is the red ribbon?", svg=cmp("blue", 28, "red", 45, diff="?"),
             work=eqn("{B} − {B} = ?") + eqn("? = {B}"), a="45 − 28 = ? · ? = 17 cm"),
        dict(stars=2, prompt="There were 38 cars. More cars came. Now there are 60 cars. How many came? Circle all the number sentences that match.", svg=bm(60, [38, "?"], W=300),
             work=mc(["38 + ? = 60", "60 − 38 = ?", "38 + 60 = ?", "60 + 38 = ?"]) + eqn("? = {B}"), a="38 + ? = 60 and 60 − 38 = ? · ? = 22"),
        dict(stars=3, prompt="Pia spent 26 dirhams. Now Pia has 48 dirhams. How many dirhams did Pia have at first? Fill in the bar.", svg=bm(None, [None, None], W=300),
             work=eqn("? − 26 = 48") + eqn("? = {B}"), a="Bar: ? on top, 26 and 48 below. ? = 74 dirhams"),
        dict(stars=3, prompt="Kay has 44 books. Tom has 19 more books than Kay. How many books does Tom have? Explain why you add.", svg=cmp("Kay", 44, "Tom", "?", diff=19, wa=44, wb=63),
             work=eqn("{B} + {B} = ?") + eqn("? = {B}") + frame("I add because") + lines(1), a="44 + 19 = ? · ? = 63 books. Tom has more, so Tom's bar is Kay's bar and 19 more: the whole is missing, so I add."),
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
<h4>Avoid</h4><p>Key-word tricks on their own. Large numbers before the bar is secure.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, shapes, mass, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A missing part in a bar.</li><li>“Altogether” means add.</li><li>Add a multiple of 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot find a missing part to 10 with a bar, stay with objects and numbers within 20 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bar model</b> = a picture of the story</li><li><b>whole</b> = all of it</li><li><b>part</b> = a piece of the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What do we know? What do we want to find?”</li><li>“Is the ? the whole or a part?”</li><li>“Whole missing: add. Part missing: subtract.”</li></ul>
<h4>Routine</h4><p>Read it twice, draw the bar, put the ?, write the equation, solve, check with the inverse.</p>""",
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
    _gd(point="Altogether means the whole: add.", say="“Altogether means all of it.”",
        ell="Gesture: hands come together.",
        tier2="Push two piles of cubes together.",
        watch="Circling subtract. Response: “Put them together: add.”"),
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
        student="“Ana has 16 more than Sam.”",
        ell="Teach “how many more” = the difference. Use two cube towers.",
        tier2="Line up 36 and 52 cubes side by side; count the extra.",
        steps="1. Draw a bar for each child. 2. Find the gap. 3. Subtract: bigger − smaller.",
        watch="Adding 52 + 36 because of “more”. Response: “More here means the gap. Subtract.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add to: the result is missing.", say="“More get on. Whole or part missing?”",
        student="“The whole is missing, so I add.”",
        ell="Act it out: children join a line. Frame: “Now there are ___.”",
        tier2="Cube trains of 27 and 18.",
        watch="Subtracting. Response: “More got on. Are there more or fewer now?”"),
    _gd(point="Change unknown: the ? is in the middle.", say="“Is 47 the whole?”",
        student="“30 + ? = 47. ? = 17.”",
        ell="Teach “some more” = we do not know how many. Frame: “Jo got ___ cards.”",
        tier2="Count on from 30 to 47 on a number line.",
        watch="Adding 30 + 47. Response: “47 is the whole. A part is missing.”"),
    _gd(point="Start unknown: the whole is missing.", say="“The birds that flew and the birds left are parts.”",
        student="“? − 12 = 25. 12 + 25 = 37.”",
        ell="Teach “at first” = the start. Act it out with counters.",
        tier2="Give 12 red and 25 blue counters: how many altogether?",
        watch="Subtracting 25 − 12 = 13. Response: “Did the tree have fewer birds at first, or more?”"),
    _gd(point="Compare money: how much more is needed.", say="“Which bar is longer?”",
        student="“Lee needs 25 more dirhams.”",
        ell="Teach “costs” and “need”. Frame: “Lee needs ___ more.”",
        tier2="Play dirham coins: count on from 40 to 65.",
        watch="Adding 65 + 40. Response: “The gap is what Lee needs. Subtract.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Put together: add.",
        steps="1. Read. 2. The ? is the whole. 3. Add 34 + 25.",
        tell="“The ? is on top. Top means add.”",
        ell="Frame: “There are ___ animals altogether.”",
        tier2="Base 10: tens first, then ones.",
        watch="Subtracting. Response: “Where is the ? on the bar?”"),
    _gd(point="Take from: subtract.",
        steps="1. 56 is the whole. 2. 31 are used. 3. Subtract.",
        tell="“Used means taken away.”",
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
        watch="Writing ? on top. Response: “Did Max have all 72 at the start?”"),
    _gd(point="Compare lengths: subtract.",
        steps="1. Find the longer ribbon. 2. Find the gap. 3. Subtract 45 − 28.",
        tell="“How much longer means the gap.”",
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
        tell="“At first means before Pia spent. That is the whole.”",
        ell="Teach “spent” and “at first”.",
        tier2="Play dirham coins: 26 dirhams and 48 dirhams together.",
        watch="Subtracting 48 − 26 = 22. Response: “Did Pia have more at first, or less?”",
        reveals="Solves a start-unknown problem."),
    _gd(point="Compare: the bigger amount is missing, so add.",
        steps="1. Kay's bar: 44. 2. Tom's bar: 44 and 19 more. 3. Add.",
        tell="“Tom has MORE, so Tom's bar is longer.”",
        ell="Frame: “Tom has ___ books.”",
        tier2="Cube towers: 44, then add 19.",
        watch="Subtracting 44 − 19. Response: “Does Tom have more or fewer than Kay?”",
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
    Wm('A pentagon has how many vertices?<p class="frame">' + BOX + ' vertices</p>', "5", "A pentagon has ___ vertices.", "Shapes", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find a missing part.", steps=["The whole is 10.", "One part is 6.", "6 and 4 make 10. Write 4."],
             tools=[PW(10, [6, "?"])], point="The parts make the whole, so the missing part is 10 take away 6."),
        dict(intro="In this problem we choose add or subtract.", steps=["Read “altogether”.", "Altogether means all of it: the whole.", "Circle add."],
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
        dict(intro="In this problem we compare stickers.", tools=[CP("Sam", 36, "Ana", 52, "stickers"), COL(52, 36, "-")],
             point="How many more is the gap between the two bars. The gap is the difference, so we subtract."),
    ],
    "wedo": [
        dict(intro="In this problem more children get on a bus.", steps=["The ? is the whole.", "Add: 27 + 18.", "Write 45 children."],
             tools=[PW("?", [27, 18], "children"), COL(27, 18, "+")]),
        dict(intro="In this problem Jo gets some cards.", steps=["47 is the whole.", "30 is a part.", "Subtract: 47 − 30 = 17."],
             tools=[PW(47, [30, "?"], "cards"), NLJ(30, 47)]),
        dict(intro="In this problem we find the birds at first.", steps=["Flew away and left are parts.", "The ? is the whole.", "Add: 12 + 25 = 37."],
             tools=[PW("?", [12, 25], "birds")]),
        dict(intro="In this problem Lee needs more dirhams.", steps=["Draw 2 bars: Lee and the toy.", "The gap is what Lee needs.", "Subtract: 65 − 40 = 25 dirhams."],
             tools=[CP("Lee", 40, "Toy", 65, "dirhams"), {"k": "coins", "coins": [25, 10, 5], "price": "65 dh"}]),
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
             steps="1. 72 is the whole. 2. 35 is a part. 3. Circle 72 − 35 = ?. 4. Work it out: 37.",
             tell="“Find the whole first. The whole goes first when we subtract.”", ell="Frame: “The whole is ___, so I circle ___.”",
             tier2="Cover the wrong sentences one at a time: “Does this match the bar?”", watch="Circling 35 − 72. Response: “Can we take 72 from 35? Start with the whole.”",
             tools=[PW(72, [35, "?"], "marbles"), COL(72, 35, "-")]),
        dict(intro="In this problem we compare 2 ribbons.", point="How much longer is the gap between the bars. The gap is the difference, so we subtract: 45 − 28 = 17 cm.",
             tools=[CP("blue", 28, "red", 45, "cm"), COL(45, 28, "-")]),
        dict(intro="In this problem we circle every number sentence that matches.", point="60 is the whole and 38 is a part. Both 38 + ? = 60 and 60 − 38 = ? find the missing part: 22.",
             steps="1. 60 is the whole. 2. 38 is a part. 3. Circle each sentence with ? as the missing part. 4. Work it out: 22.",
             tell="“There can be more than 1 answer. Check every sentence.”", ell="Teach “all”: more than 1. Frame: “___ matches because ___.”",
             tier2="Count on from 38 to 60 on a number line: +2, +20.", watch="Circling only one sentence. Response: “Check them all. Is 60 − 38 = ? the same story?”",
             tools=[PW(60, [38, "?"], "cars"), NLJ(38, 60)], reveals="Sees that an addition and a subtraction can match the same bar."),
        dict(intro="In this problem we find what Pia had at first.", tools=[PW("?", [26, 48], "dirhams")]),
        dict(intro="In this problem we find Tom's books and explain why we add.", point="Tom's bar is Kay's bar and 19 more. The ? is the whole of Tom's bar, so we add: 63.",
             tell="“Tom has MORE, so Tom's bar is longer. Explain with the bar.”", ell="Frame: “I add because Tom has ___ more than Kay.”",
             tools=[CP("Kay", 44, "Tom", 63, "books"), COL(44, 19, "+")]),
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
