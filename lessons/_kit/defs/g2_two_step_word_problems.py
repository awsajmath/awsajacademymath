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
        dict(q=f'10 birds are in a tree. 4 fly away. How many are left? Circle.<p class="frame">{pick("add", "subtract")}</p>', a="subtract", slide="10 birds are in a tree. 4 fly away. How many are left? Add or subtract?"),
        dict(q=f'<p class="big">70 − 30 = {SBOX}</p>', a="40", slide="70 − 30 = ___"),
    ],
    intro=dict(
        vocab=[("two-step", "two jobs, two calculations"), ("first", "step 1: do this before"), ("then", "step 2: use the first answer")],
        svg=steps2(bm("?", [28, 15], W=240, h=40), bm(43, [9, "?"], W=240, h=40)),
        rule="Read, Circle, Draw, Write, Solve.<br>Step 1: find the hidden number.<br>Step 2: use that answer.",
        stem="First I ___ because ___. Then I ___ because ___.",
    ),
    ido=[
        dict(prompt="28 children are on a bus. 15 get on. Then 9 get off. How many are on the bus now?",
             svg=steps2(bm("?", [28, 15], W=240, h=40), bm(43, [9, "?"], W=240, h=40)),
             work=S1("28 + 15 = {B}") + S2("{B} − 9 = {B}"), a="Step 1: add, 28 + 15 = 43. Step 2: subtract, 43 − 9 = 34",
             notes="DO: Read the whole story. Cover the last sentence. SAY: 'First, 15 get on. More, so the whole is missing: I add. 28 + 15 = 43.' Uncover. 'Then 9 get off. 43 is the new whole. I subtract: 34.' Say both: 'First I add, then I subtract.'"),
        dict(prompt="Maha has 50 dirhams. Maha buys a pencil for 15 dirhams and an eraser for 20 dirhams. How many dirhams are left?",
             svg=steps2(bm("?", [15, 20], W=240, h=40), bm(50, [35, "?"], W=240, h=40)),
             work=S1("15 + 20 = {B}") + S2("50 − {B} = {B}"), a="Step 1: add, 35 dirhams spent. Step 2: subtract, 50 − 35 = 15 dirhams",
             notes="ASK: 'What do we need first?' (how much Maha spends.) Add the two prices: 35 dirhams. Then 50 is the whole and 35 is a part: subtract, 15 dirhams. Show it also works as 50 − 15 − 20."),
    ],
    wedo=[
        dict(prompt="A shop has 45 apples. It sells 18 in the morning and 12 in the afternoon. How many are left?", svg="",
             work=OPS() + S1("45 − 18 = {B}") + S2("{B} − 12 = {B}"), a="subtract, subtract · 27 · 15",
             notes="Partners: A reads step 1, B reads step 2. ASK: 'Sold: Put together or Take away?' Both steps subtract. Draw a bar of 45 cut into 18, 12 and ?."),
        dict(prompt="There are 32 red and 26 blue beads. Khadija uses 20 beads. How many beads are left?", svg="",
             work=OPS() + S1("32 + 26 = {B}") + S2("{B} − 20 = {B}"), a="+, − · 58 · 38",
             notes="ASK: 'What must we find first?' (all the beads.) Add, then take the beads Khadija uses from the whole. SAY: 'First I add because I need all the beads. Then I subtract because Khadija uses some.'"),
        dict(prompt="Bilal has 24 cards. Saad has 13 more than Bilal. How many cards do they have altogether?",
             svg=steps2(cmp("Bilal", 24, "Saad", "?", diff=13, wa=24, wb=37, W=230, h=36, lw=60), bm("?", [24, None], widths=[24, 37], W=240, h=40)),
             work=S1("24 + 13 = {B}") + S2("24 + {B} = {B}"), a="Step 1: add, Saad has 37. Step 2: add, 24 + 37 = 61",
             notes="SAY: 'Step 1: find Saad's cards. More than Bilal: Saad's bar is longer. 24 + 13 = 37.' 'Step 2: altogether: Bilal's and Saad's: 24 + 37 = 61.' ASK: 'Why is 37 not the answer?'"),
        dict(prompt="Joud has 36 shells. Joud finds 17 more. Then Joud gives 20 away. How many shells now?", svg="",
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
        dict(stars=2, prompt="Tariq has 18 marbles. Khadija has 9 more than Tariq. How many do they have altogether?",
             svg=cmp("Tariq", 18, "Khadija", "?", diff=9, wa=18, wb=27, W=260, h=38, lw=60),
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
             work=OPS() + S1() + S2() + eqn("Answer: {B} books"), a="−, + · 46 − 18 = 28 · 28 + 25 = 53"),
        dict(wide=True, prompt="Sara has 34 beads. Noor has 15 more than Sara. How many beads do they have altogether?",
             work=OPS() + S1() + S2(), a="+, + · 34 + 15 = 49 · 34 + 49 = 83"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 2.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Split a two-step story into Step 1 and Step 2, name the operation for each, and use the Step 1 answer in Step 2: “First I ___ because ___. Then I ___ because ___.”</p>
<div class="dnm"><b>Do not miss:</b> the Step 1 answer is not the final answer. Re-read the question after Step 1.</div>
<h4>Key model</h4><p>Two bar models, one under the other, labeled Step 1 and Step 2.</p>
<h4>Avoid</h4><p>Adding every number in the story. Big numbers before the two-step routine is secure.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, fractions, length, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a whole from a bar.</li><li>A missing part of a bar: subtract.</li><li>Subtract tens.</li></ul>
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>−, +: 28, then 53. Shows: names both operations and keeps the order.</li><li>+, +: 49, then 83. Shows: a Compare bar, then a Put together bar.</li></ul>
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
    _gd(point="Take away: the ? is a part, so subtract.", say="“Where is the ? on the bar?”",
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
        ell="Teach “buys” and “left”. Frame: “Maha has ___ left.”",
        tier2="Use play dirham coins (10 dh, 5 dh) to pay.",
        steps="1. Add 15 + 20 dirhams. 2. Subtract that from 50 dirhams.",
        watch="Adding all three: 85. Response: “Can Maha spend more than 50 dirhams?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Two take-aways.", say="“Sold: Put together or Take away?”",
        student="“First I subtract. Then I subtract again.”",
        ell="Teach “morning” and “afternoon” as first and then.",
        tier2="Base 10: take 18 away, then 12.",
        watch="Adding 18 + 12 and stopping at 30. Response: “That is how many sold. How many left?”"),
    _gd(point="Add to find all, then subtract.", say="“What must we find first?”",
        student="“First I add the beads. Then I subtract the ones Khadija uses.”",
        ell="Teach “uses”. Frame: “There are ___ beads left.”",
        tier2="Red and blue cube trains, then remove 20.",
        watch="Subtracting 26 − 20 first. Response: “Find all the beads first.”"),
    _gd(point="Compare, then altogether.", say="“Find Saad's cards first.”",
        student="“First I add 13 to find Saad's. Then I add both.”",
        ell="Teach “more than”. Frame: “Saad has ___ cards.”",
        tier2="Cube towers: Bilal 24, Saad 24 and 13.",
        steps="1. Saad = 24 + 13. 2. Altogether = 24 + Saad.",
        watch="Answering 37. Response: “That is Saad. Point to the whole: both children.”"),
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
        tell="“Draw a bar for each step.”",
        ell="Teach “bake”. Point to “then”.",
        tier2="Base 10 for each step.",
        watch="Circling + for “eat”. Response: “Do we have more or fewer after eating?”"),
    _gd(point="Add, then subtract.",
        steps="1. Circle + then −. 2. 30 + 20. 3. Subtract 15.",
        tell="“Draw a bar for each step. Find the ?.”",
        ell="Frame: “First I ___ because ___.”",
        tier2="Base 10.",
        watch="Stopping at 50. Response: “Then it sells 15.”"),
    _gd(point="Take away twice: subtract twice.",
        steps="1. 75 − 20. 2. Take 35 from that.",
        tell="“Spends twice: take away twice.”",
        ell="Teach “spends”.",
        tier2="Play dirham coins: pay 20, then 35.",
        watch="Adding everything: 130 dirhams. Response: “Spending makes it less.”"),
    _gd(point="Compare, then altogether.",
        steps="1. Khadija = 18 + 9. 2. Altogether = 18 + Khadija.",
        tell="“Find Khadija first. The answer is both children.”",
        ell="Frame: “Khadija has ___. Altogether ___.”",
        tier2="Cube towers.",
        watch="Answering 27. Response: “That is Khadija. Altogether?”"),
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
        tell="“Go backward: do the opposite.”",
        ell="Teach “at first” and “work back”.",
        tier2="Act it out backward with counters.",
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
        ell="Frame: “Noor has ___. Altogether ___.”",
        tier2="Allow cube towers.",
        watch="Answering 49. Response: “Point to the whole: both children.”",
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
L["wedo"][2]["prompt"] = "Bilal has 24 cards. Saad has 13 more than Bilal. How many cards do they have altogether? Use the bars."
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
        dict(intro="In this problem we choose add or subtract.", steps=["Draw a Take away bar.", "Find the ?: a part.", "Circle subtract."], tools=[PW(10, [4, "?"])]),
        dict(intro="In this problem we find how many tens to take away.", steps=["Start at 70.", "Count back in tens to 40: 60, 50, 40.", "3 tens: write 30."],
             tools=[{"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}],
             say="“70 take away how many is 40?”", ell="Frame: “70 subtract ___ is equal to 40.”", watch="Writing 3. Response: “3 jumps of 10. How much?”",
             point="Only the tens change: 7 tens take away 3 tens is 4 tens, so we took away 30."),
    ],
    "ido": [
        dict(intro="In this problem children get on and off a bus.", tools=[PW("?", [28, 15], "children"), PW(43, [9, "?"], "children")],
             point="Step 1 makes a new whole (43). Step 2 starts from that new whole, so the step 1 answer is used again."),
        dict(intro="In this problem Maha buys 2 things.", tools=[PW("?", [15, 20], "dirhams"), PW(50, [35, "?"], "dirhams"), {"k": "coins", "coins": [25, 25], "price": "50 dh"}],
             point="We find what Maha spends first, because we take the whole cost away from 50 dirhams."),
    ],
    "wedo": [
        dict(intro="In this problem a shop sells apples twice.", steps=["Circle − and −.", "Step 1: 45 − 18 = 27.", "Step 2: 27 − 12 = 15."],
             tools=[PW(45, [18, 12, "?"], "apples"), COL(45, 18, "-")]),
        dict(intro="In this problem Khadija uses some beads.", steps=["Circle + then −.", "Step 1: 32 + 26 = 58 beads.", "Step 2: 58 − 20 = 38."],
             tools=[PW("?", [32, 26], "beads"), COL(32, 26, "+")]),
        dict(intro="In this problem we compare, then find altogether.", steps=["Step 1: Saad = 24 + 13 = 37.", "Step 2: 24 + 37 = 61.", "Write 61 cards."],
             tools=[CP("Bilal", 24, "Saad", 37, "cards"), COL(24, 37, "+")]),
        dict(intro="In this problem Joud finds shells, then gives some away.", steps=["Circle + then −.", "Step 1: 36 + 17 = 53.", "Step 2: 53 − 20 = 33."],
             tools=[COL(36, 17, "+"), COL(53, 20, "-")]),
    ],
    "youdo": [
        dict(intro="In this problem children leave the gym.", tools=[PW("?", [21, 14], "children"), PW(35, [10, "?"], "children")]),
        dict(intro="In this problem we eat cookies, then bake more.", tools=[COL(50, 12, "-"), COL(38, 20, "+")]),
        dict(intro="In this problem we choose the operations.", point="Gets more makes the number bigger: add. Sells makes it smaller: subtract. So + then −.",
             steps=["Read it two times.", "Circle 30, 20 and 15.", "Draw a Put together bar: 30 and 20.", "Draw a Take away bar: take 15.", "Circle + then −.", "Why? Point to the ? on each bar."],
             tell="“Read each step. Does the number get bigger or smaller?”", ell="Teach “gets” and “sells” with a gesture. Frame: “First I ___ because ___.”",
             tier2="Act it out with cubes: add 20 cubes, then take 15.", watch="Circling − then + (the order mixed up). Response: “What happens first in the story?”",
             tools=[PW("?", [30, 20], "hats"), PW(50, [15, "?"], "hats")], reveals="Names both operations in order."),
        dict(intro="In this problem Lily spends dirhams twice.", tools=[{"k": "coins", "coins": [50, 25], "price": "75 dh"}, COL(75, 20, "-")]),
        dict(intro="In this problem we compare, then find altogether.", tools=[CP("Tariq", 18, "Khadija", 27, "marbles"), COL(18, 27, "+")]),
        dict(intro="In this problem we check Sara's answer.", point="Work it out first: 62 − 25 = 37, then 37 + 14 = 51. Sara is right, so it is true.",
             steps="1. Step 1: 62 − 25 = 37. 2. Step 2: 37 + 14 = 51. 3. Compare with 51. 4. Circle True.",
             tell="“Work it out first. Then check Sara's answer.”", ell="Pre-teach “true” (right) and “false” (wrong): thumbs up, thumbs down.",
             tier2="Base 10: exchange a ten for 62 − 25.", watch="Circling False without working. Response: “Show both steps on the grid first.”",
             tools=[COL(62, 25, "-"), COL(37, 14, "+")]),
        dict(intro="In this problem we find the empty seats.", tools=[PW(90, [38, 27, "?"], "seats"), COL(38, 27, "+")]),
        dict(intro="In this problem we work back and explain.", tell="“Go backward. Undo the last step first. Then say why.”",
             ell="Frame: “I add 20 because ___. I subtract 16 because ___.”",
             tools=[{"k": "numberline", "from": 40, "to": 65, "step": 1, "labels": "ends", "open": True, "jumps": [[41, 61, "+20"], [61, 45, "−16"]]}]),
    ],
    "exit": [
        dict(intro="In this problem books are taken, then put back.", steps=["Circle − then +.", "Step 1: 46 − 18 = 28.", "Step 2: 28 + 25 = 53."],
             tools=[COL(46, 18, "-"), COL(28, 25, "+")]),
        dict(intro="In this problem we compare, then find altogether.", steps=["Step 1: Noor = 34 + 15 = 49.", "Step 2: 34 + 49 = 83."],
             tools=[CP("Sara", 34, "Noor", 49, "beads"), COL(34, 49, "+")]),
    ],
}, WARM4, "In this lesson we will solve word problems in two steps. We name the operation for each step.",
   "Read every box aloud. Have a multiplication chart, base 10, play dirham coins and paper shapes to fold.",
   learn=dict(intro="In this part we learn 3 words: two-step, operation, bar model.",
              point="Step 1 makes a new number. Step 2 starts from that new number. We decide add or subtract from what happens in the story, not from one word."))
finish(L)

# ---------------------------------------------------------------- qw3 (27 Nov): every problem on paper
# The renderer left We Do 3 (Bilal and Saad) and We Do 4 (Joud's shells) on the slides only (Extra Practice full: every
# two-step problem has its own grid). Taken out instead: You Do ★ cookies (− then +, the same as the exit) and ★★ Lily
# (− then −, the same as We Do 1 apples).
L["youdo"].pop(3)
L["youdo"].pop(1)

# ---------------------------------------------------------------- qw3 (27 Nov): why on the brief teaching points
from defs._yb03 import add_note as _why
for p, w in [
    (L["prereq"][1], "Some went away, so the number left is smaller: we subtract."),
    (L["wedo"][0], "Selling takes apples away, so the number gets smaller twice: subtract, then subtract the second sale from what is left."),
    (L["wedo"][1], "We cannot take 20 away until we know how many beads there are, so first add the red and the blue."),
    (L["wedo"][2], "Saad's number is not in the story, so we find it first (more than: add 13), then add both children."),
    (L["wedo"][3], "Finding more makes the number bigger (add); giving away makes it smaller (subtract), in the order of the story."),
    (L["youdo"][0], "The boys and girls together make the whole in the gym; then 10 leave, so we take them from that whole."),
    (L["youdo"][2], "Khadija's number is hidden: Khadija's bar is Tariq's bar and 9 more, so add 9 first; then put both children together."),
    (L["youdo"][4], "The empty seats are the seats left after the people sit down, so we need all the people first."),
    (L["youdo"][5], "Working back undoes each step: 20 flew away, so add 20 back; 16 came, so take 16 away."),
    (L["exit"][0], "Taken makes the books fewer (subtract); put back makes them more (add), in the order of the story."),
    (L["exit"][1], "Noor's number is hidden: Noor's bar is Sara's bar and 15 more, so add first; then put both girls together."),
]:
    p["guide"] = _why(p["guide"], None, w)

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


def _two(a, op1, b, op2, c, what):
    r1 = a + b if op1 == "+" else a - b
    r2 = r1 + c if op2 == "+" else r1 - c
    v1 = "Add" if op1 == "+" else "Take away"
    v2 = "add" if op2 == "+" else "take away"
    return _S([f"Make {a} {what} with base 10 (or cubes).", f"Step 1: {v1.lower()} {b}: now {r1}.", f"Step 2: {v2} {c}: now {r2}."],
              [f"Bar 1: {a} {op1} {b} = {r1}.", f"Bar 2 starts at {r1}: {r1} {op2} {c} = {r2}."],
              f"“First I {'add' if op1 == '+' else 'subtract'}. Then I {'add' if op2 == '+' else 'subtract'}, starting from {r1}.”",
              [COL(a, b, "+" if op1 == "+" else "-"), COL(r1, c, "+" if op2 == "+" else "-")])


def _cmp(n1, a, n2, d, what):
    b = a + d
    return _S([f"Build {n1}: a tower of {a} cubes.", f"Build {n2}: {a} cubes and {d} more = {b}.", f"Put both towers together: {a + b}."],
              [f"Draw 2 bars: {n1} {a}, {n2} longer by {d}.", f"Step 1: {a} + {d} = {b}.", f"Step 2: {a} + {b} = {a + b}."],
              f"“{n2}'s number is hidden. Find it first.”", [CP(n1, a, n2, b, what), COL(a, b, "+")])


_add_support(L, {
    "prereq": [
        _S(["Make 40 with 4 rods and 25 with 2 rods and 5 cubes.", "Push them together: 6 rods, 5 cubes. 65."], ["Bar: whole ?, parts 40 and 25.", "40 + 25 = 65."], "“The whole is both parts together.”", [PW("?", [40, 25])]),
        _S(["Put out 10 counters.", "Take 4 away.", "Count what is left: some went away, so fewer."], ["Bar: whole 10, part 4 gone, part ? left."], "“Left: what stays after some go.”", [PW(10, [4, "?"])]),
        _S(["Make 70 with 7 rods.", "Take rods away until 4 are left.", "You took 3 rods: 30."], ["Number line: 70 back to 40 in tens: 3 jumps."], "“How many tens did we take?”",
           [{"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}]),
    ],
    "ido": [
        _two(28, "+", 15, "-", 9, "children"),
        _S(["Give Maha 50 dh in play coins.", "Pay 15 dh and 20 dh: 35 dh spent.", "Count what is left: 15 dh."], ["Bar 1: 15 + 20 = 35.", "Bar 2: 50 split into 35 and ?: 15."], "“First what she spends. Then what is left.”",
           [PW("?", [15, 20], "dirhams"), PW(50, [35, "?"], "dirhams"), {"k": "coins", "coins": [25, 25], "price": "50 dh"}]),
    ],
    "wedo": [_two(45, "-", 18, "-", 12, "apples"), _two(32, "+", 26, "-", 20, "beads"), _cmp("Bilal", 24, "Saad", 13, "cards"), _two(36, "+", 17, "-", 20, "shells")],
    "youdo": [
        _two(21, "+", 14, "-", 10, "children"),
        _S(["Make 30 hats with 3 rods.", "Gets 20 more: add 2 rods (bigger).", "Sells 15: take some away (smaller)."], ["Bar 1: 30 + 20 = 50.", "Bar 2: 50 − 15 = 35."], "“The ? is the whole: add. The ? is a part: subtract.”"
,
           [PW("?", [30, 20], "hats"), PW(50, [15, "?"], "hats")]),
        _cmp("Tariq", 18, "Khadija", 9, "marbles"),
        _two(62, "-", 25, "+", 14, "people"),
        _S(["Make 38 and 27 with base 10: 65 people.", "Make 90 seats with 9 rods.", "Take 65 away: 25 empty."], ["Bar of 90 cut into 38, 27 and ?.", "38 + 27 = 65. 90 − 65 = 25."], "“All the people first. Then the empty seats.”",
           [PW(90, [38, 27, "?"], "seats"), COL(38, 27, "+")]),
        _S(["Put 41 counters on a roof picture.", "Bring back the 20 that flew away: 61.", "Send away the 16 that came: 45."], ["Number line from 41: jump +20 to 61, then −16 to 45."], "“Go backward. Do the opposite.”",
           [{"k": "numberline", "from": 40, "to": 65, "step": 1, "labels": "ends", "open": True, "jumps": [[41, 61, "+20"], [61, 45, "−16"]]}]),
    ],
    "exit": [_two(46, "-", 18, "+", 25, "books"), _cmp("Sara", 34, "Noor", 15, "beads")],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we multiply 2 by 6.", steps=["6 groups of 2.", "Count in 2s: 2, 4 ... 12."], point="2 × 6 is 6 groups of 2, the same as double 6: 12.", ell="Frame: “2 × 6 = ___.”",
         tier2="Count pairs of socks.", watch="Writing 8. Response: “× means groups.”", tools=[{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}],
         support=_S(["Make 6 pairs of cubes.", "Count in 2s: 12."], ["Draw 6 rings of 2 dots."], "“6 twos are 12.”", [{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}])),
    _gd0(intro="Box 2: we find 10 more.", steps=["46 has 4 tens.", "1 more ten: 5 tens.", "56."], point="10 more is 1 more ten, so only the tens digit changes.", ell="Frame: “10 more than 46 is ___.”",
         tier2="Use a hundred square: go down 1 row.", watch="Writing 47. Response: “10 more, not 1 more.”", tools=[{"k": "hundred", "shade": [46, 56]}],
         support=_S(["Make 46 with 4 rods and 6 cubes.", "Add 1 rod: 56."], ["Hundred square: 46, go down 1 row: 56."], "“1 more ten.”", [{"k": "bundles", "tens": 5, "ones": 6}])),
    _gd0(intro="Box 3: we count dirhams.", steps=["50.", "60, 70.", "75."], point="Start with the coin worth the most, then count on.", ell="Frame: “There are ___ dirhams.”",
         tier2="Use play coins.", watch="Writing 4. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [50, 10, 10, 5]}],
         support=_S(["Lay out play coins 50, 10, 10, 5.", "Count on: 50, 60, 70, 75."], ["Write the count under each coin."], "“Start with the biggest coin.”", [{"k": "coins", "coins": [50, 10, 10, 5]}])),
    _gd0(intro="Box 4: we find quarters.", steps=["Count the parts of each shape.", "Quarters: 4 equal parts.", "Circle the second shape."], point="Quarters means 4 equal parts of one whole.", ell="Frame: “It has 4 equal parts.”",
         tier2="Fold a paper rectangle into 4.", watch="Circling the 3 parts. Response: “Count the parts.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 0}],
         support=_S(["Fold a paper rectangle in half, then in half again.", "Open it: 4 equal parts."], ["Draw a rectangle. Split it into 4 equal parts."], "“4 equal parts are quarters.”",
                    [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "fractionbar", "den": 3, "shaded": 0}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The bar model of both steps first, then the bar builder, then the column method.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}, {"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}],
        [{"k": "hundred", "shade": [46, 56]}, {"k": "bundles", "tens": 5, "ones": 6}, {"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [46, 56], "jumps": [[46, 56, "+10"]]}],
        [{"k": "coins", "coins": [50, 10, 10, 5]}, {"k": "numberline", "from": 50, "to": 75, "step": 5, "labels": [50, 60, 70, 75], "jumps": [[50, 60, "+10"], [60, 70, "+10"], [70, 75, "+5"]]}],
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 0}, {"k": "fractioncircles", "den": 4, "shaded": 0}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [40, 25], "unit": ""}, {"k": "barbuilder", "story": "The parts are 40 and 25. What is the whole?", "target": {"mode": "partwhole", "whole": "?", "parts": [40, 25], "unit": ""}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, "?"], "unit": ""}, {"k": "barbuilder", "story": "10 birds are in a tree. 4 fly away. How many are left? Add or subtract?", "target": {"mode": "partwhole", "whole": 10, "parts": [4, "?"], "unit": ""}}],
        [{"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}, {"k": "pvchart", "digits": 70}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [28, 15], "unit": "children"}, {"k": "barbuilder", "story": "28 children are on a bus. 15 get on. Then 9 get off. How many are on the bus now?", "target": {"mode": "partwhole", "whole": "?", "parts": [28, 15], "unit": "children"}}, {"k": "column", "op": "+", "a": 28, "b": 15, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 20], "unit": "dirhams"}, {"k": "barbuilder", "story": "Maha has 50 dirhams. Maha buys a pencil for 15 dirhams and an eraser for 20 dirhams. How many dirhams are left?", "target": {"mode": "partwhole", "whole": "?", "parts": [15, 20], "unit": "dirhams"}}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": [25, 50], "jumps": [[25, 50, "+25"]]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [18, 12, "?"], "unit": "apples"}, {"k": "barbuilder", "story": "A shop has 45 apples. It sells 18 in the morning and 12 in the afternoon. How many are left?", "target": {"mode": "partwhole", "whole": 45, "parts": [18, 12, "?"], "unit": "apples"}}, {"k": "column", "op": "-", "a": 45, "b": 18, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [32, 26], "unit": "beads"}, {"k": "barbuilder", "story": "There are 32 red and 26 blue beads. Khadija uses 20 beads. How many beads are left?", "target": {"mode": "partwhole", "whole": "?", "parts": [32, 26], "unit": "beads"}}, {"k": "column", "op": "+", "a": 32, "b": 26, "mode": "steps"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 24}, {"label": "Saad", "value": 37}], "diff": "?", "unit": "cards"}, {"k": "barbuilder", "story": "Bilal has 24 cards. Saad has 13 more than Bilal. How many cards do they have altogether? Use the bars.", "target": {"mode": "compare", "bars": [{"label": "Bilal", "value": 24}, {"label": "Saad", "value": 37}], "diff": "?", "unit": "cards"}}, {"k": "column", "op": "+", "a": 24, "b": 37, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [36, 17], "answer": 53}, {"k": "column", "op": "+", "a": 36, "b": 17, "mode": "steps"}, {"k": "numberline", "from": 36, "to": 53, "step": 1, "labels": [36, 46, 53], "jumps": [[36, 46, "+10"], [46, 53, "+7"]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [21, 14], "unit": "children"}, {"k": "barbuilder", "story": "21 boys and 14 girls are in the gym. Then 10 children leave. How many are left?", "target": {"mode": "partwhole", "whole": "?", "parts": [21, 14], "unit": "children"}}, {"k": "column", "op": "+", "a": 21, "b": 14, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 20], "unit": "hats"}, {"k": "barbuilder", "story": "A shop has 30 hats. It gets 20 more. Then it sells 15. Circle the operations for step 1 and step 2.", "target": {"mode": "partwhole", "whole": "?", "parts": [30, 20], "unit": "hats"}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Tariq", "value": 18}, {"label": "Khadija", "value": 27}], "diff": "?", "unit": "marbles"}, {"k": "barbuilder", "story": "Tariq has 18 marbles. Khadija has 9 more than Tariq. How many do they have altogether?", "target": {"mode": "compare", "bars": [{"label": "Tariq", "value": 18}, {"label": "Khadija", "value": 27}], "diff": "?", "unit": "marbles"}}, {"k": "column", "op": "+", "a": 18, "b": 27, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 62, "parts": [25, "?"], "answer": 37}, {"k": "column", "op": "-", "a": 62, "b": 25, "mode": "steps"}, {"k": "numberline", "from": 37, "to": 62, "step": 1, "labels": [37, 42, 62], "jumps": [[62, 42, "−20"], [42, 37, "−5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [38, 27, "?"], "unit": "seats"}, {"k": "barbuilder", "story": "A hall has 90 seats. 38 children and 27 adults sit down. How many seats are empty?", "target": {"mode": "partwhole", "whole": 90, "parts": [38, 27, "?"], "unit": "seats"}}, {"k": "column", "op": "+", "a": 38, "b": 27, "mode": "steps"}],
        [{"k": "numberline", "from": 40, "to": 65, "step": 1, "labels": "ends", "open": True, "jumps": [[41, 61, "+20"], [61, 45, "−16"]]}, {"k": "pvchart", "digits": 41}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 46, "parts": [18, "?"], "answer": 28}, {"k": "column", "op": "-", "a": 46, "b": 18, "mode": "steps"}, {"k": "numberline", "from": 28, "to": 46, "step": 1, "labels": [28, 36, 46], "jumps": [[46, 36, "−10"], [36, 28, "−8"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 34}, {"label": "Noor", "value": 49}], "diff": "?", "unit": "beads"}, {"k": "barbuilder", "story": "Sara has 34 beads. Noor has 15 more than Sara. How many beads do they have altogether?", "target": {"mode": "compare", "bars": [{"label": "Sara", "value": 34}, {"label": "Noor", "value": 49}], "diff": "?", "unit": "beads"}}, {"k": "column", "op": "+", "a": 34, "b": 49, "mode": "steps"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}),
        ([{"k": "base10", "a": 56, "op": "show"}, {"k": "bundles", "tens": 5, "ones": 6}], {"k": "hundred", "shade": [46, 56]}),
        ({"k": "coins", "coins": [50, 10, 10, 5]}, {"k": "numberline", "from": 50, "to": 75, "step": 5, "labels": [50, 60, 70, 75], "jumps": [[50, 60, "+10"], [60, 70, "+10"], [70, 75, "+5"]]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 0, "line": True}, {"k": "fractioncircles", "den": 4, "shaded": 0}], {"k": "fractionbar", "den": 4, "shaded": 0}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [40, 25], "unit": ""}, [{"k": "barbuilder", "story": "The parts are 40 and 25. What is the whole?", "target": {"mode": "partwhole", "whole": "?", "parts": [40, 25], "unit": ""}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [40, 25], "unit": ""}]),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, "?"], "unit": ""}, [{"k": "barbuilder", "story": "10 birds are in a tree. 4 fly away. How many are left? Add or subtract?", "target": {"mode": "partwhole", "whole": 10, "parts": [4, "?"], "unit": ""}}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [4, "?"], "unit": ""}]),
        ({"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}, {"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}),
    ],
    "ido": [
        ({"k": "column", "op": "+", "a": 28, "b": 15, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [28, 15], "unit": "children"}),
        ({"k": "coins", "coins": [25, 25], "price": "50 dh"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [15, 20], "unit": "dirhams"}),
    ],
    "wedo": [
        ({"k": "column", "op": "-", "a": 45, "b": 18, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [18, 12, "?"], "unit": "apples"}),
        ({"k": "column", "op": "+", "a": 32, "b": 26, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [32, 26], "unit": "beads"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 24}, {"label": "Saad", "value": 37}], "diff": "?", "unit": "cards"}, {"k": "column", "op": "+", "a": 24, "b": 37, "mode": "steps"}),
        ({"k": "column", "op": "+", "a": 36, "b": 17, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [36, 17], "answer": 53}),
    ],
    "youdo": [
        ({"k": "column", "op": "+", "a": 21, "b": 14, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [21, 14], "unit": "children"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 20], "unit": "hats"}, [{"k": "barbuilder", "story": "A shop has 30 hats. It gets 20 more. Then it sells 15. Circle the operations for step 1 and step 2.", "target": {"mode": "partwhole", "whole": "?", "parts": [30, 20], "unit": "hats"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 20], "unit": "hats"}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Tariq", "value": 18}, {"label": "Khadija", "value": 27}], "diff": "?", "unit": "marbles"}, {"k": "column", "op": "+", "a": 18, "b": 27, "mode": "steps"}),
        ({"k": "column", "op": "-", "a": 62, "b": 25, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": 62, "parts": [25, "?"], "answer": 37}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [38, 27, "?"], "unit": "seats"}, {"k": "column", "op": "+", "a": 38, "b": 27, "mode": "steps"}),
        ({"k": "numberline", "from": 40, "to": 65, "step": 1, "labels": "ends", "open": True, "jumps": [[41, 61, "+20"], [61, 45, "−16"]]}, {"k": "numberline", "from": 40, "to": 65, "step": 1, "labels": "ends", "open": True, "jumps": [[41, 61, "+20"], [61, 45, "−16"]]}),
    ],
    "exit": [
        ({"k": "column", "op": "-", "a": 46, "b": 18, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": 46, "parts": [18, "?"], "answer": 28}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 34}, {"label": "Noor", "value": 49}], "diff": "?", "unit": "beads"}, {"k": "column", "op": "+", "a": 34, "b": 49, "mode": "steps"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'hundred', 'shade': [46, 56]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['65 dirhams', '75 dirhams', '85 dirhams'], answer='75 dirhams', correct_when='Points to or taps 75 dirhams: 75 dirhams', tool={'k': 'coins', 'coins': [50, 10, 10, 5]}),
        dict(mode='point', prompt='Point to the shape cut into quarters.', correct_when='Points to the second shape (4 equal parts)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [40, 25], 'unit': ''}),
        dict(mode='hold_up', card='word', prompt='Show the card: Add or subtract?', choices=['Add', 'subtract'], answer='subtract', correct_when='Shows subtract: subtract', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [4, '?'], 'unit': ''}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 30, 'to': 80, 'step': 10, 'labels': 'all', 'jumps': [[70, 60, '−10'], [60, 50, '−10'], [50, 40, '−10']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 28 + 15 with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): Step 1: add, 28 + 15 = 43. Step 2: subtract, 43 − 9 = 34', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [28, 15], 'unit': 'children'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 15 + 20 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): Step 1: add, 35 dirhams spent. Step 2: subtract, 50 − 35 = 15 dirhams', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [15, 20], 'unit': 'dirhams'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show how many are left with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: subtract, subtract · 27 · 15', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 45, 'parts': [18, 12, '?'], 'unit': 'apples'}),
        dict(mode='hold_up', card='number', prompt='Show how many beads with your number cards.', choices=[37, 38, 39], answer=38, correct_when='Shows 38 after the steps: +, − · 58 · 38', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [32, 26], 'unit': 'beads'}),
        dict(mode='hold_up', card='number', prompt='Show how many cards with your number cards.', choices=[60, 61, 62], answer=61, correct_when='Shows 61 after the steps: Step 1: add, Saad has 37. Step 2: add, 24 + 37 = 61', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Bilal', 'value': 24}, {'label': 'Saad', 'value': 37}], 'diff': '?', 'unit': 'cards'}),
        dict(mode='hold_up', card='number', prompt='Show how many shells now with your number cards.', choices=[32, 33, 34], answer=33, correct_when='Shows 33 after the steps: +, − · 36 + 17 = 53 · 53 − 20 = 33', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [36, 17], 'answer': 53}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': '35 and ___.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 35 · 25', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [21, 14], 'unit': 'children'}),
        dict(mode='point', prompt='Point to the operations for step 1 and step 2.', correct_when='Points to + then − (30 + 20 = 50, 50 − 15 = 35 hats)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [30, 20], 'unit': 'hats'}),
        dict(mode='hold_up', card='number', prompt='Show how many do they with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 after the steps: +, + · 18 + 9 = 27 · 18 + 27 = 45', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Tariq', 'value': 18}, {'label': 'Khadija', 'value': 27}], 'diff': '?', 'unit': 'marbles'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: 62 − 25 = 37, then 37 + 14 = 51', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 62, 'parts': [25, '?'], 'answer': 37}),
        dict(mode='hold_up', card='number', prompt='Show how many seats with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 after the steps: +, − · 38 + 27 = 65 · 90 − 65 = 25', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 90, 'parts': [38, 27, '?'], 'unit': 'seats'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 41 + 20 = 61 · 61 − 16 = 45 birds at first. I work back: I add the 20 that flew away ...', tool={'k': 'numberline', 'from': 40, 'to': 65, 'step': 1, 'labels': 'ends', 'open': True, 'jumps': [[41, 61, '+20'], [61, 45, '−16']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show how many books with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 after the steps: −, + · 46 − 18 = 28 · 28 + 25 = 53', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 46, 'parts': [18, '?'], 'answer': 28}),
        dict(mode='hold_up', card='number', prompt='Show how many beads with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 after the steps: +, + · 34 + 15 = 49 · 34 + 49 = 83', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Sara', 'value': 34}, {'label': 'Noor', 'value': 49}], 'diff': '?', 'unit': 'beads'}),
    ],
})

# ---------- rewrite-wordprob (Tim, 6 Dec, mockup rewrite-2): Read, Circle, Draw, Write, Solve with a schema name
# for each step, one action per line, ending with a Why prompt answered by pointing; Learn words with a picture ----------
import defs._wordprob as WP  # noqa: E402


def _two(nums, b1, e1, b2, e2, why):
    return dict(steps=["Read it two times.", f"Circle {nums}.", f"Draw a {b1} bar.", f"Step 1: {e1}.",
                       f"Draw a {b2} bar.", f"Step 2: {e2}.", f"Why? {why}"])


WP.rcdws(L, {}, {
    ("ido", 0): _two("28, 15 and 9", "Put together", "28 + 15 = 43", "Take away", "43 − 9 = 34", "Point to 43 in both bars."),
    ("ido", 1): _two("50, 15 and 20", "Put together", "20 + 15 = 35", "Take away", "50 − 35 = 15", "Point to the 35 spent."),
    ("wedo", 0): _two("45, 18 and 12", "Take away", "45 − 18 = 27", "Take away", "27 − 12 = 15", "Point to 27 in both bars."),
    ("wedo", 1): _two("32, 26 and 20", "Put together", "32 + 26 = 58", "Take away", "58 − 20 = 38", "Point to 58 in both bars."),
    ("wedo", 2): _two("24 and 13", "Compare", "24 + 13 = 37", "Put together", "37 + 24 = 61", "Point to Saad's longer bar."),
    ("wedo", 3): _two("36, 17 and 20", "Put together", "36 + 17 = 53", "Take away", "53 − 20 = 33", "Point to 53 in both bars."),
    ("youdo", 0): _two("21, 14 and 10", "Put together", "21 + 14 = 35", "Take away", "35 − 10 = 25", "Point to 35 in both bars."),
    ("youdo", 2): _two("18 and 9", "Compare", "18 + 9 = 27", "Put together", "27 + 18 = 45", "Point to Khadija's longer bar."),
    ("youdo", 4): _two("90, 38 and 27", "Put together", "38 + 27 = 65", "Take away", "90 − 65 = 25", "Point to the empty seats."),
    ("exit", 0): _two("46, 18 and 25", "Take away", "46 − 18 = 28", "Put together", "28 + 25 = 53", "Point to 28 in both bars."),
    ("exit", 1): _two("34 and 15", "Compare", "34 + 15 = 49", "Put together", "49 + 34 = 83", "Point to Noor's longer bar."),
})
WP.vpics(L)
