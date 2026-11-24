"""G2 · Solve two-step word problems identifying both operations (custom CCSS lesson, 2.OA.A.1).
No White Rose step: written from the standard. Each story is split into Step 1 and Step 2, each with its own bar
model and its own operation (circle + or −); the Step 1 answer goes into Step 2. Within 100, Qatari dirhams."""
from lessons import BOX, SBOX, coins_svg, lines
from defs._yb24 import gd as _gd, upgrade, calc as wcalc, Wm, wq, finish, choices as mc
import svg as _S
from defs._g2_w09 import bm, cmp, steps2, frame, eqn, vis, pick

S1 = lambda t="{B} {S} {B} = {B}": eqn("Step 1: " + t)
S2 = lambda t="{B} {S} {B} = {B}": eqn("Step 2: " + t)
OPS = lambda: frame("Step 1 " + pick("+", "−") + " &nbsp; Step 2 " + pick("+", "−"))

L = dict(
    id="G2_Two_step_word_problems", warm_h=30, check_h=46,
    tools=["numberline", "pv10", "counters", "hundred"],
    grade="Grade 2",
    title="Solve two-step word problems identifying both operations",
    ican="I can solve a word problem in two steps and name each operation.",
    ccss="2.OA.A.1",
    wrm="Custom CCSS lesson · #11",
    warm_domains=["Number", "Fractions", "Length", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">10 more than 46 = {SBOX}</p>', a="56", slide="10 more than 46 = ___"),
             high=dict(q=f'<p class="big">10 less than 403 = {SBOX}</p>', a="393", slide="10 less than 403 = ___")),
        dict(low=dict(q=f'2 halves = {SBOX} whole', a="1", slide="2 halves = ___ whole"),
             high=dict(q=f'A quarter of 8 = {SBOX}', a="2", slide="A quarter of 8 = ___")),
        dict(low=dict(q=f'A spoon is 18 {SBOX} long. cm or m?', a="cm", slide="A spoon is 18 ___ long. cm or m?"),
             high=dict(q=f'A car is 4 {SBOX} long. cm or m?', a="m", slide="A car is 4 ___ long. cm or m?")),
        dict(low=dict(q=f'<p class="big">1 day = {SBOX} hours</p>', a="24", slide="1 day = ___ hours"),
             high=dict(q=f'Quarter to 9 is 8:{SBOX}', a="45", slide="Quarter to 9 is 8:___")),
    ],
    prereq=[
        dict(q=f'<div class="vis">{bm("?", [40, 25], W=220, h=40)}</div><p class="big">? = {SBOX}</p>', a="65", slide="The parts are 40 and 25. What is the whole?"),
        dict(q=f'“How many are left?”<p class="frame">{pick("add", "subtract")}</p>', a="subtract", slide="How many are left? Add or subtract?"),
        dict(q=f'<p class="big">70 − 30 = {SBOX}</p>', a="40", slide="70 − 30 = ___"),
    ],
    intro=dict(
        vocab=[("two-step", "two jobs, two calculations"), ("first", "step 1: do this before"), ("then", "step 2: use the first answer")],
        svg=steps2(bm("?", [28, 15], W=240, h=40), bm(43, [9, "?"], W=240, h=40)),
        rule="Find step 1 first. Use that answer in step 2. Name the operation for each step.",
        stem="First I ___ because ___. Then I ___ because ___.",
    ),
    ido=[
        dict(prompt="28 children are on a bus. 15 get on. Then 9 get off. How many are on the bus now?",
             svg=steps2(bm("?", [28, 15], W=240, h=40), bm(43, [9, "?"], W=240, h=40)),
             work=S1("28 + 15 = {B}") + S2("{B} − 9 = {B}"), a="Step 1: add, 28 + 15 = 43. Step 2: subtract, 43 − 9 = 34",
             notes="DO: Read the whole story. Cover the last sentence. SAY: 'First, 15 get on. More, so the whole is missing: I add. 28 + 15 = 43.' Uncover. 'Then 9 get off. 43 is the new whole. I subtract: 34.' Say both: 'First I add, then I subtract.'"),
        dict(prompt="Mia has 50 dirhams. Mia buys a pencil for 15 dirhams and an eraser for 20 dirhams. How many dirhams are left?",
             svg=steps2(bm("?", [15, 20], W=240, h=40), bm(50, [35, "?"], W=240, h=40)),
             work=S1("15 + 20 = {B}") + S2("50 − {B} = {B}"), a="Step 1: add, 35 dirhams spent. Step 2: subtract, 50 − 35 = 15 dirhams",
             notes="ASK: 'What do we need first?' (how much Mia spends.) Add the two prices: 35 dirhams. Then 'left' means subtract from 50: 15 dirhams. Show it also works as 50 − 15 − 20."),
    ],
    wedo=[
        dict(prompt="A shop has 45 apples. It sells 18 in the morning and 12 in the afternoon. How many are left?", svg="",
             work=OPS() + S1("45 − 18 = {B}") + S2("{B} − 12 = {B}"), a="subtract, subtract · 27 · 15",
             notes="Partners: A reads step 1, B reads step 2. ASK: 'Sells: add or subtract?' Both steps subtract. Draw a bar of 45 cut into 18, 12 and ?."),
        dict(prompt="There are 32 red and 26 blue beads. Kim uses 20 beads. How many beads are left?", svg="",
             work=OPS() + S1("32 + 26 = {B}") + S2("{B} − 20 = {B}"), a="+, − · 58 · 38",
             notes="ASK: 'What must we find first?' (all the beads.) Add, then 'uses' means subtract. SAY: 'First I add because I need all the beads. Then I subtract because Kim uses some.'"),
        dict(prompt="Ben has 24 cards. Sam has 13 more than Ben. How many cards do they have altogether?",
             svg=steps2(cmp("Ben", 24, "Sam", "?", diff=13, wa=24, wb=37, W=230, h=36, lw=60), bm("?", [24, None], widths=[24, 37], W=240, h=40)),
             work=S1("24 + 13 = {B}") + S2("24 + {B} = {B}"), a="Step 1: add, Sam has 37. Step 2: add, 24 + 37 = 61",
             notes="SAY: 'Step 1: find Sam's cards. More than Ben: Sam's bar is longer. 24 + 13 = 37.' 'Step 2: altogether: Ben's and Sam's: 24 + 37 = 61.' ASK: 'Why is 37 not the answer?'"),
        dict(prompt="Jo has 36 shells. Jo finds 17 more. Then Jo gives 20 away. How many shells now?", svg="",
             work=OPS() + S1() + S2(), a="+, − · 36 + 17 = 53 · 53 − 20 = 33",
             notes="Now students write the whole number sentences. ASK: 'Which numbers go in step 1?' (36, 17.) 'What goes first in step 2?' (the step 1 answer, 53)."),
    ],
    youdo=[
        dict(stars=1, prompt="21 boys and 14 girls are in the gym. Then 10 children leave. How many are left?",
             svg=steps2(bm("?", [21, 14], W=220, h=38), bm(None, [10, "?"], widths=[10, 25], W=220, h=38)),
             work=S1("21 + 14 = {B}") + S2("{B} − 10 = {B}"), a="35 · 25"),
        dict(stars=1, prompt="There are 50 cookies. We eat 12. Then we bake 20 more. How many cookies now?", svg="",
             work=OPS() + S1("50 − 12 = {B}") + S2("{B} + 20 = {B}"), a="−, + · 38 · 58"),
        dict(stars=1, prompt="A shop has 30 hats. It gets 20 more. Then it sells 15. How many hats now?", svg="",
             work=OPS() + S1("30 + 20 = {B}") + S2("{B} − 15 = {B}"), a="+, − · 50 · 35"),
        dict(stars=2, prompt="Lily has 75 dirhams. Lily spends 20 dirhams. Then Lily spends 35 dirhams. How many dirhams are left?", svg="",
             work=OPS() + S1() + S2(), a="−, − · 75 − 20 = 55 · 55 − 35 = 20 dirhams (or 20 + 35 = 55, 75 − 55 = 20 dirhams)"),
        dict(stars=2, prompt="Tom has 18 marbles. Kim has 9 more than Tom. How many do they have altogether?",
             svg=cmp("Tom", 18, "Kim", "?", diff=9, wa=18, wb=27, W=260, h=38, lw=60),
             work=OPS() + S1() + S2(), a="+, + · 18 + 9 = 27 · 18 + 27 = 45"),
        dict(stars=2, prompt="62 people are on a train. 25 get off. Then 14 get on. How many are on the train now?", svg="",
             work=OPS() + S1() + S2(), a="−, + · 62 − 25 = 37 · 37 + 14 = 51"),
        dict(stars=3, prompt="A hall has 90 seats. 38 children and 27 adults sit down. How many seats are empty?", svg="",
             work=OPS() + S1() + S2(), a="+, − · 38 + 27 = 65 · 90 − 65 = 25"),
        dict(stars=3, prompt="Some birds are on a roof. 16 more come. Then 20 fly away. Now there are 41. How many were there at first?", svg="",
             work=frame("Work back from 41.") + S1("41 + 20 = {B}") + S2("{B} − 16 = {B}"), a="41 + 20 = 61 · 61 − 16 = 45 birds at first"),
    ],
    exit=[
        dict(wide=True, prompt="46 books are on a shelf. 18 are taken. Then 25 are put back. How many books are on the shelf now?",
             work=OPS() + S1() + S2(), a="−, + · 46 − 18 = 28 · 28 + 25 = 53"),
        dict(wide=True, prompt="Sara has 34 beads. Amy has 15 more than Sara. How many beads do they have altogether?",
             work=OPS() + S1() + S2(), a="+, + · 34 + 15 = 49 · 34 + 49 = 83"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Split a two-step story into Step 1 and Step 2, name the operation for each, and use the Step 1 answer in Step 2: “First I ___ because ___. Then I ___ because ___.”</p>
<div class="dnm"><b>Do not miss:</b> the Step 1 answer is not the final answer. Re-read the question after Step 1.</div>
<h4>Key model</h4><p>Two bar models, one under the other, labeled Step 1 and Step 2.</p>
<h4>Avoid</h4><p>Adding every number in the story. Big numbers before the two-step routine is secure.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, fractions, length, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a whole from a bar.</li><li>“Left” means subtract.</li><li>Subtract tens.</li></ul>
<div class="dnm"><b>Gate:</b> if one-step problems with a bar are not secure, stay on one step (lesson #10) before two steps.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>two-step</b> = two jobs, two calculations</li><li><b>first</b> = step 1</li><li><b>then</b> = step 2, use the first answer</li></ul>
<h4>Teacher words</h4><ul><li>“What do we need to find first?”</li><li>“Add or subtract? How do you know?”</li><li>“Where does the step 1 answer go?”</li></ul>
<h4>Routine</h4><p>Read it all, cover the end, do step 1, uncover, do step 2, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>+ then −: on the bus.</li><li>+ then −: money spent.</li></ol>
<h4>Watch for</h4><ul><li><b>Stops after step 1:</b> “Read the question again. Is that what it asks?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads and names step 1; B names step 2. Both say “First I ___, then I ___.”</p>
<h4>Watch for</h4><ul><li><b>Wrong order:</b> “Which happens first in the story?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and blank bar strips out.</p>
<h4>Skip if overloaded</h4><p>Protect: the ★ problems where the steps are written. Leave the ★★★ problems (empty seats, working back) until the routine is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>−, +: 28, then 53. Shows: names both operations and keeps the order.</li><li>+, +: 49, then 83. Shows: “more than” then altogether.</li></ul>
<h4>Show call</h4><p>New story: “Ali has 20 cards. Omar has 6 more. How many altogether?” Show a student who stopped at 26. “Is 26 what the question asks?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I ___ because ___. Then I ___ because ___.” “The step 1 answer is ___.”</p><h4>Support</h4><p>Base 10, counters, coins and blank bar strips.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a hundred square, 8 counters, a ruler and a clock on the table.")
L["learn_guide"] = _gd(point="Two steps: do step 1, then use its answer in step 2.",
                       ell="Pre-teach first, then, two-step. Hold up 1 finger for step 1, 2 for step 2.",
                       student="“First I ___ because ___. Then I ___ because ___.” Choral, partner, alone.",
                       tier2="EE access: act each step out with objects; numbers within 20 first. Cover step 2 with a card while doing step 1.")
for p, g in zip(L["prereq"], [
    _gd(point="Find the whole from two parts.", say="“The whole is missing. Add.”",
        ell="Frame: “The whole is ___.”",
        tier2="Base 10: 4 tens and 2 tens 5 ones.",
        watch="Writing 15 (subtracting). Response: “The ? is on top: add.”",
        stuck="Gate: if one-step bars are not secure, teach lesson #10 first."),
    _gd(point="Left means subtract.", say="“Left: what stays after some go.”",
        ell="Gesture: wave goodbye for “left”.",
        tier2="Take counters away and count what stays.",
        watch="Circling add. Response: “Some went away. Fewer now.”"),
    _gd(point="Subtract tens.", say="“7 tens take away 3 tens.”",
        ell="Frame: “70 − 30 = ___.”",
        tier2="Take 3 rods from 7.",
        watch="Writing 4. Response: “4 tens: 40.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Step 1 add, step 2 subtract.", say="“First 15 get on. Then 9 get off.”",
        student="“First I add because more get on. Then I subtract because some get off.”",
        ell="Act it out: students join and leave a line. Point to “then”.",
        tier2="Cover the last sentence while doing step 1.",
        steps="1. Read it all. 2. Cover the end. 3. Step 1: add. 4. Uncover. 5. Step 2: subtract from 43.",
        watch="Answering 43. Response: “Then 9 get off. Is the story finished?”"),
    _gd(point="Add the prices, then subtract from the money.", say="“What do we need first?”",
        student="“First I add the prices. Then I subtract from 50 dirhams.”",
        ell="Teach “buys” and “left”. Frame: “Mia has ___ left.”",
        tier2="Use play dirham coins (10 dh, 5 dh) to pay.",
        steps="1. Add 15 + 20 dirhams. 2. Subtract that from 50 dirhams.",
        watch="Adding all three: 85. Response: “Can Mia spend more than 50 dirhams?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Two take-aways.", say="“Sells: add or subtract?”",
        student="“First I subtract. Then I subtract again.”",
        ell="Teach “morning” and “afternoon” as first and then.",
        tier2="Base 10: take 18 away, then 12.",
        watch="Adding 18 + 12 and stopping at 30. Response: “That is how many sold. How many left?”"),
    _gd(point="Add to find all, then subtract.", say="“What must we find first?”",
        student="“First I add the beads. Then I subtract the ones Kim uses.”",
        ell="Teach “uses”. Frame: “There are ___ beads left.”",
        tier2="Red and blue cube trains, then remove 20.",
        watch="Subtracting 26 − 20 first. Response: “Find all the beads first.”"),
    _gd(point="Compare, then altogether.", say="“Find Sam's cards first.”",
        student="“First I add 13 to find Sam's. Then I add both.”",
        ell="Teach “more than”. Frame: “Sam has ___ cards.”",
        tier2="Cube towers: Ben 24, Sam 24 and 13.",
        steps="1. Sam = 24 + 13. 2. Altogether = 24 + Sam.",
        watch="Answering 37. Response: “That is Sam. Altogether means both children.”"),
    _gd(point="Write both number sentences.", say="“Which numbers go in step 1?”",
        student="“36 + 17 = 53. 53 − 20 = 33.”",
        ell="Frame: “Step 1: ___. Step 2: ___.”",
        tier2="Give the operations; students write the numbers.",
        watch="Putting 36 in step 2. Response: “Step 2 starts with the step 1 answer.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Add, then subtract (bars given).",
        steps="1. Step 1: 21 + 14. 2. Write it in step 2. 3. Take away 10.",
        tell="“The step 1 answer goes in the first box of step 2.”",
        ell="Frame: “First I add. Then I subtract.”",
        tier2="Counters on the bars.",
        watch="Answering 35. Response: “10 leave. Do step 2.”"),
    _gd(point="Subtract, then add.",
        steps="1. Circle − then +. 2. 50 − 12. 3. Add 20.",
        tell="“Eat means fewer. Bake more means more.”",
        ell="Teach “bake”. Point to “then”.",
        tier2="Base 10 for each step.",
        watch="Circling + for “eat”. Response: “Do we have more or fewer after eating?”"),
    _gd(point="Add, then subtract.",
        steps="1. Circle + then −. 2. 30 + 20. 3. Subtract 15.",
        tell="“Gets more: add. Sells: subtract.”",
        ell="Frame: “First I ___ because ___.”",
        tier2="Base 10.",
        watch="Stopping at 50. Response: “Then it sells 15.”"),
    _gd(point="Two spends: subtract twice.",
        steps="1. 75 − 20. 2. Take 35 from that.",
        tell="“Spends twice: take away twice.”",
        ell="Teach “spends”.",
        tier2="Play dirham coins: pay 20, then 35.",
        watch="Adding everything: 130 dirhams. Response: “Spending makes it less.”"),
    _gd(point="Compare, then altogether.",
        steps="1. Kim = 18 + 9. 2. Altogether = 18 + Kim.",
        tell="“Find Kim first. The answer is both children.”",
        ell="Frame: “Kim has ___. Altogether ___.”",
        tier2="Cube towers.",
        watch="Answering 27. Response: “That is Kim. Altogether?”"),
    _gd(point="Subtract, then add.",
        steps="1. 62 − 25. 2. Add 14.",
        tell="“Get off: fewer. Get on: more.”",
        ell="Act it out with chairs.",
        tier2="Base 10, exchange a ten for 62 − 25.",
        watch="Writing 62 − 14 first. Response: “Who moves first in the story?”"),
    _gd(point="Add the people, then subtract from the seats.",
        steps="1. 38 + 27 people. 2. 90 − people = empty seats.",
        tell="“Empty seats: seats with nobody.”",
        ell="Teach “empty”. Frame: “___ seats are empty.”",
        tier2="Draw a bar of 90 cut into 38, 27 and ?.",
        watch="Answering 65. Response: “That is people sitting. How many seats are empty?”",
        reveals="Plans two steps with a different first step."),
    _gd(point="Work back: undo each step.",
        steps="1. Undo “20 fly away”: + 20. 2. Undo “16 come”: − 16.",
        tell="“Go backwards: do the opposite.”",
        ell="Teach “at first” and “work back”.",
        tier2="Act it out backwards with counters.",
        watch="Doing 41 + 16 − 20. Response: “Undo the last step first.”",
        reveals="Uses inverse operations to find the start."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Name both operations: − then +.",
        ell="Read aloud. Point to “taken” and “put back”.",
        tier2="Allow base 10.",
        watch="Stopping at 28. Response: “Then 25 are put back.”",
        reveals="Names both operations and keeps the order."),
    _gd(point="Compare, then altogether.",
        ell="Frame: “Amy has ___. Altogether ___.”",
        tier2="Allow cube towers.",
        watch="Answering 49. Response: “Altogether means both children.”",
        reveals="Finds the hidden first step."),
]): p["guide"] = g


# ---------- Year build yb27 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools, Qatari dirhams,
# every two-step problem students solve (We Do, You Do, exit) gets its own grid paper (work=True, multistep=True:
# the step frames go, the working goes on the grid), a picture strip to circle the operation of each step, test
# formats (choose the operations, true or false, explain why) ----------
_F = 'font-family="Andika, sans-serif"'


def opstrip(extra=None):
    """Step 1 (+) (−) / Step 2 (+) (−): circles to circle the operation of each step (a picture, nothing to write)."""
    b = ""
    for r, lab in enumerate(("Step 1", "Step 2")):
        y = 8 + r * 64
        b += f'<text x="6" y="{y+36}" {_F} font-size="26" font-weight="700">{lab}</text>'
        for c, op in enumerate(("+", "−")):
            cx = 150 + c * 76
            b += (f'<circle data-cell="0" cx="{cx}" cy="{y+26}" r="26" fill="white" stroke="#333" stroke-width="2.5"/>'
                  f'<text x="{cx}" y="{y+38}" {_F} font-size="34" font-weight="700" text-anchor="middle">{op}</text>')
    return _S._svg(270, 136, b)


def pills(words, w=110):
    """answer choices drawn as rounded boxes (a picture beside a grid work area): circle one."""
    b = ""
    for i, t in enumerate(words):
        x = 4 + i * (w + 16)
        b += (f'<rect data-cell="0" x="{x}" y="4" width="{w}" height="52" rx="14" fill="white" stroke="#333" stroke-width="2.5"/>'
              f'<text x="{x+w/2}" y="40" {_F} font-size="26" font-weight="700" text-anchor="middle">{t}</text>')
    return _S._svg(4 + len(words) * (w + 16), 60, b)


MS = dict(work=True, multistep=True)
L["prereq"][2]["q"] = f'Find the missing number.<p class="big">70 − {SBOX} = 40</p>'
L["prereq"][2].update(a="30", slide="70 − ___ = 40")
L["intro"]["vocab"] = [("two-step", "two jobs, two calculations"), ("operation", "add (+) or subtract (−)"), ("bar model", "a picture of each step")]
L["intro"]["stem"] = "First I ___ because ___. Then I ___ because ___."
for p in L["wedo"]:
    p.update(MS)
    if not p.get("svg"): p["svg"] = opstrip()
L["wedo"][2]["prompt"] = "Ben has 24 cards. Sam has 13 more than Ben. How many cards do they have altogether? Use the bars."
Y = L["youdo"]
for i in (0, 1, 3, 4, 5, 6, 7):
    Y[i].update(MS)
    if not Y[i].get("svg"): Y[i]["svg"] = opstrip()
Y[2] = dict(stars=1, prompt="A shop has 30 hats. It gets 20 more. Then it sells 15. Circle the operations for step 1 and step 2.",
            work=mc(["+ then −", "− then +", "+ then +", "− then −"]), a="+ then − (30 + 20 = 50, 50 − 15 = 35 hats)")
Y[5]["prompt"] = "62 people are on a train. 25 get off. Then 14 get on. Sara says 51 people are on the train now. True or false? Show your work."
Y[5]["svg"] = pills(["True", "False"])
Y[5]["a"] = "True: 62 − 25 = 37, then 37 + 14 = 51"
Y[7]["prompt"] = "Some birds are on a roof. 16 more come. Then 20 fly away. Now there are 41. How many were there at first? Explain how you know."
Y[7]["a"] = "41 + 20 = 61 · 61 − 16 = 45 birds at first. I work back: I add the 20 that flew away, then take away the 16 that came."
for p in L["exit"]:
    p.update(MS); p["svg"] = opstrip(); p.pop("wide", None)

PW = lambda whole, parts, unit="": {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": unit}
CP = lambda n1, a, n2, b, unit="": {"k": "barmodel", "mode": "compare", "bars": [{"label": n1, "value": a}, {"label": n2, "value": b}], "diff": "?", "unit": unit}
COL = lambda a, b, op: {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}
WARM4 = [
    wcalc("2 × 6 =", "12", "Multiply", "fluency"),
    Wm('<p class="frame">10 more than 46</p><p class="frame">= ' + BOX + '</p>', "56", "10 more than 46 = ___", "Place value", "last month"),
    Wm('Count the money.' + f'<div class="vis">{coins_svg([50, 10, 10, 5], grade="Grade 2")}</div>' + '<p class="frame">' + BOX + ' dirhams</p>',
       "75 dirhams", "Count the money: 50 dh, 10 dh, 10 dh, 5 dh. ___ dirhams", "Money", "last term"),
    Wm('Circle the shape cut into quarters.' + f'<div class="vis">{_S._svg(250, 84, "".join(f"""<rect data-cell="0" x="{4+k*128}" y="4" width="110" height="76" fill="white" stroke="#333" stroke-width="2.5"/>""" + ("".join(f"""<line x1="{4+k*128+110*j/n}" y1="4" x2="{4+k*128+110*j/n}" y2="80" stroke="#333" stroke-width="2.5"/>""" for j in range(1, n))) for k, n in enumerate((3, 4))))}</div>',
       "the second shape (4 equal parts)", "Circle the shape cut into quarters.", "Fractions", "last week"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find the whole.", steps=["The parts are 40 and 25.", "The whole is missing: add.", "40 + 25 = 65."], tools=[PW("?", [40, 25])],
             point="The whole is the two parts together, so we add them."),
        dict(intro="In this problem we choose add or subtract.", steps=["Read “left”.", "Left means some went away.", "Circle subtract."], tools=[PW(10, [4, "?"])]),
        dict(intro="In this problem we find how many tens to take away.", steps=["Start at 70.", "Count back in tens to 40: 60, 50, 40.", "3 tens: write 30."],
             tools=[{"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}],
             say="“70 take away how many is 40?”", ell="Frame: “70 subtract ___ is equal to 40.”", watch="Writing 3. Response: “3 jumps of 10. How much?”",
             point="Only the tens change: 7 tens take away 3 tens is 4 tens, so we took away 30."),
    ],
    "ido": [
        dict(intro="In this problem children get on and off a bus.", tools=[PW("?", [28, 15], "children"), PW(43, [9, "?"], "children")],
             point="Step 1 makes a new whole (43). Step 2 starts from that new whole, so the step 1 answer is used again."),
        dict(intro="In this problem Mia buys 2 things.", tools=[PW("?", [15, 20], "dirhams"), PW(50, [35, "?"], "dirhams"), {"k": "coins", "coins": [25, 25], "price": "50 dh"}],
             point="We find what Mia spends first, because we take the whole cost away from 50 dirhams."),
    ],
    "wedo": [
        dict(intro="In this problem a shop sells apples twice.", steps=["Circle − and −.", "Step 1: 45 − 18 = 27.", "Step 2: 27 − 12 = 15."],
             tools=[PW(45, [18, 12, "?"], "apples"), COL(45, 18, "-")]),
        dict(intro="In this problem Kim uses some beads.", steps=["Circle + then −.", "Step 1: 32 + 26 = 58 beads.", "Step 2: 58 − 20 = 38."],
             tools=[PW("?", [32, 26], "beads"), COL(32, 26, "+")]),
        dict(intro="In this problem we compare, then find altogether.", steps=["Step 1: Sam = 24 + 13 = 37.", "Step 2: 24 + 37 = 61.", "Write 61 cards."],
             tools=[CP("Ben", 24, "Sam", 37, "cards"), COL(24, 37, "+")]),
        dict(intro="In this problem Jo finds shells, then gives some away.", steps=["Circle + then −.", "Step 1: 36 + 17 = 53.", "Step 2: 53 − 20 = 33."],
             tools=[COL(36, 17, "+"), COL(53, 20, "-")]),
    ],
    "youdo": [
        dict(intro="In this problem children leave the gym.", tools=[PW("?", [21, 14], "children"), PW(35, [10, "?"], "children")]),
        dict(intro="In this problem we eat cookies, then bake more.", tools=[COL(50, 12, "-"), COL(38, 20, "+")]),
        dict(intro="In this problem we choose the operations.", point="Gets more makes the number bigger: add. Sells makes it smaller: subtract. So + then −.",
             steps="1. Read step 1: gets 20 more. 2. More: add. 3. Read step 2: sells 15. 4. Sells: subtract. 5. Circle + then −.",
             tell="“Read each step. Does the number get bigger or smaller?”", ell="Teach “gets” and “sells” with a gesture. Frame: “First I ___ because ___.”",
             tier2="Act it out with cubes: add 20 cubes, then take 15.", watch="Circling − then + (the order mixed up). Response: “What happens first in the story?”",
             tools=[PW("?", [30, 20], "hats"), PW(50, [15, "?"], "hats")], reveals="Names both operations in order."),
        dict(intro="In this problem Lily spends dirhams twice.", tools=[{"k": "coins", "coins": [50, 25], "price": "75 dh"}, COL(75, 20, "-")]),
        dict(intro="In this problem we compare, then find altogether.", tools=[CP("Tom", 18, "Kim", 27, "marbles"), COL(18, 27, "+")]),
        dict(intro="In this problem we check Sara's answer.", point="Work it out first: 62 − 25 = 37, then 37 + 14 = 51. Sara is right, so it is true.",
             steps="1. Step 1: 62 − 25 = 37. 2. Step 2: 37 + 14 = 51. 3. Compare with 51. 4. Circle True.",
             tell="“Work it out first. Then check Sara's answer.”", ell="Pre-teach “true” (right) and “false” (wrong): thumbs up, thumbs down.",
             tier2="Base 10: exchange a ten for 62 − 25.", watch="Circling False without working. Response: “Show both steps on the grid first.”",
             tools=[COL(62, 25, "-"), COL(37, 14, "+")]),
        dict(intro="In this problem we find the empty seats.", tools=[PW(90, [38, 27, "?"], "seats"), COL(38, 27, "+")]),
        dict(intro="In this problem we work back and explain.", tell="“Go backwards. Undo the last step first. Then say why.”",
             ell="Frame: “I add 20 because ___. I subtract 16 because ___.”",
             tools=[{"k": "numberline", "from": 40, "to": 65, "step": 1, "labels": "ends", "open": True, "jumps": [[41, 61, "+20"], [61, 45, "−16"]]}]),
    ],
    "exit": [
        dict(intro="In this problem books are taken, then put back.", steps=["Circle − then +.", "Step 1: 46 − 18 = 28.", "Step 2: 28 + 25 = 53."],
             tools=[COL(46, 18, "-"), COL(28, 25, "+")]),
        dict(intro="In this problem we compare, then find altogether.", steps=["Step 1: Amy = 34 + 15 = 49.", "Step 2: 34 + 49 = 83."],
             tools=[CP("Sara", 34, "Amy", 49, "beads"), COL(34, 49, "+")]),
    ],
}, WARM4, "In this lesson we will solve word problems in two steps. We name the operation for each step.",
   "Read every box aloud. Have a multiplication chart, base 10, play dirham coins and paper shapes to fold.",
   learn=dict(intro="In this part we learn 3 words: two-step, operation, bar model.",
              point="Step 1 makes a new number. Step 2 starts from that new number. We decide add or subtract from what happens in the story, not from one word."))
finish(L)
