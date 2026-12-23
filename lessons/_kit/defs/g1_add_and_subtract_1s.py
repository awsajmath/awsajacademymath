"""Grade 1 · Add and subtract 1s (G1 W03, support block).
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 5 and its Guide D teaching guide (Curriculum Hub).
Adding or subtracting a few 1s changes only the ones digit; the tens stay the same (no crossing a ten). Models: base 10
(add yellow ones cubes, cross ones out), number track and number line jumps (+1 each jump, then one jump), a known fact
(3 + 5 = 8, so 83 + 5 = 88). Count on from the bigger number. CCSS test types added (gaps_by_lesson): "Start at ___.
Count on / back ___. Where do you end?" on a 0 to 20 number line (1.OA.C.5), column (vertical) + and −, multiple choice,
True / False. Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, trk, b10t, cg,
                        hop, NT_T, B10_T, NL_T, COL_T)
from defs._yb18 import wshapes

TRK = lambda vals, **k: trk(vals, cell=78, h=64, fs=32, **k)
COL = lambda a, b_, op: cg([str(a), str(b_), "??"], n=2, op={1: op}, cw=66, rh=64, fs=42)

WARM4 = [
    calc("6 + 3 =", "9", "Add", "fluency"),
    calc("9 − 4 =", "5", "Subtract", "fluency"),
    Wm(wq("Circle the triangle.", wshapes("square", "tri", "circle")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
    Wm(wq("Write the missing number.", TRK([47, 48, None, 50])), "49", "47, 48, ___, 50", "Counting", "last week"),
]

L = dict(
    id="G1_Add_and_subtract_1s", warm_h=30, check_h=46,
    tools=["bundles", "numbertrack", "numberline", "column", "pvchart"],
    grade="Grade 1",
    title="Add and subtract 1s",
    ican="I can add and subtract 1s. The tens stay the same.",
    ccss="1.OA.C.5, 1.NBT.C.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 5",
    prereq=[
        dict(q=wq("Write the number.", b10t(34, s=18), "{B}"), a="34", slide="3 tens and 4 ones. Write the number."),
        dict(q=wq("Find 1 more than 25.", TRK([24, 25, None])), a="26", slide="1 more than 25 is ___."),
        dict(q=wq("Find 1 less than 38.", TRK([None, 38, 39])), a="37", slide="1 less than 38 is ___."),
    ],
    intro=dict(
        vocab=[("ones", "the right digit: 25 has 5 ones"), ("tens", "the left digit: 25 has 2 tens"),
               ("count on", "start at the bigger number and count up")],
        svg=b10t(25, add=2, s=20),
        rule="Add or subtract 1s. Only the ones change. The tens stay the same. 25 + 2 = 27.",
        stem="1 more than ___ is ___. 1 less than ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Add 2 ones. Jump 1 each time.", svg=hop(30, 40, 35, 1, 2, w=640), work=fr("35 + 2 = {B}"), a="37",
             notes="Start at 35. Jump 1: 36. Jump 1: 37. The tens stay 3. Only the ones change: 5 ones, then 7 ones."),
        dict(prompt="Add 4 ones.", svg=b10t(65, add=4, s=20), work=fr("65 + 4 = {B}"), a="69",
             notes="6 tens and 5 ones. Add 4 yellow ones: 9 ones. Still 6 tens: 69."),
        dict(prompt="Take away 3 ones.", svg=b10t(38, take=3, s=20), work=fr("38 − 3 = {B}"), a="35",
             notes="3 tens and 8 ones. Cross out 3 ones: 5 ones left. Still 3 tens: 35."),
    ],
    wedo=[
        dict(prompt="Use the fact. 3 + 5 = 8.", work=frs("83 + 5 = {B}", "53 + 5 = {B}"), a="88; 58"),
        dict(wide=True, prompt="Start at 19. Count back 13. Where do you end?", svg=hop(0, 20, 19, -1, 0, w=680, fs=19), work=fr("I end at {B}."),
             a="6", multistep=False),
        dict(prompt="Add in columns.", svg=COL(43, 5, "+"), a="48"),
        dict(prompt="Tariq says: “23 + 1 = 33.” Circle True or False.", work=TF, a="False. 23 + 1 = 24. Only the ones change."),
    ],
    youdo=[
        dict(stars=1, prompt="Add 3 ones.", svg=b10t(42, add=3, s=20), work=fr("42 + 3 = {B}"), a="45"),
        dict(stars=1, prompt="Take away 2 ones.", svg=b10t(57, take=2, s=20), work=fr("57 − 2 = {B}"), a="55"),
        dict(stars=1, prompt="Find the answers.", work=frs("71 + 1 = {B}", "86 − 1 = {B}"), a="72; 85"),
        dict(stars=2, prompt="Subtract in columns.", svg=COL(69, 4, "−"), a="65"),
        dict(stars=2, wide=True, prompt="Start at 5. Count on 7. Where do you end?", svg=hop(0, 20, 5, 1, 0, w=680, fs=19), work=fr("I end at {B}."), a="12"),
        dict(stars=2, prompt="Circle the answer to 64 + 3.", work=mc(["94", "67", "61", "34"]), a="b) 67"),
        dict(stars=3, prompt="Circle True or False.", work=tf_rows("2 + 47 = 49", "74 − 3 = 44", "4 + 5 = 9, so 54 + 5 = 59"),
             a="True; False (71); True"),
        dict(stars=3, prompt="Maha says: “To find 2 + 47, count on from 2.” Explain a better way.", work=frs("Start at {B}.", "Count on {B}."),
             a="Start at 47. Count on 2: 48, 49. 2 + 47 = 49.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the answers.", work=frs("34 + 5 = {B}", "78 − 6 = {B}"), a="39; 72"),
        dict(wide=True, prompt="Start at 18. Count back 5. Where do you end?", work=fr("I end at {B}."), a="13"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract 1s. Only the ones change. The tens stay the same."

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 5 · Add and subtract 1s"
L["guide_url"] = "https://drive.google.com/file/d/15KY9TuSuBJAPGHtsxH2lkb9JMu9K-jV_/view"
L["guide"] = guide(
    one="Adding or subtracting a few 1s changes only the ones digit; the tens stay the same: “1 more than ___ is ___.” “1 less than ___ is ___.”",
    dnm="only the ones change, the tens stay (23 + 1 = 24, not 33). Count on from the bigger number (2 + 47: start at 47).",
    model="Base 10 (add yellow ones cubes, cross ones out), then number track and number line jumps, then column + and −.",
    avoid="Numbers that cross a ten (29 + 1): a later step.",
    strands=["add (fluency)", "subtract (fluency)", "shape (last term)", "counting (last week)"],
    checks=["3 tens 4 ones is 34.", "1 more than 25 is 26.", "1 less than 38 is 37."],
    gate="if children cannot name the tens digit and the ones digit, stop: build 25 in base 10, add 1 ones cube, name the column that changed.",
    vocab=[("ones", "the right digit"), ("tens", "the left digit"), ("count on", "start at the bigger number and count up")],
    words=["“Which digit is the ones? Which is the tens?”", "“Add 1 ones cube. Which column changed?”",
           "“To add 3 ones, how many times do you jump 1?”", "“Can you count on instead of counting all?”"],
    routine="Build it, change the ones, say the stem, write it.",
    route=["Name tens and ones in base 10.", "Add or take 1 ones cube; say which column changed.", "Say the stem.",
           "Show the same on a number track (jumps of 1).", "Add 2, 3, 4 in one jump (count on).", "Use a known fact: 3 + 5 = 8, so 83 + 5 = 88.",
           "Count on and back on a 0 to 20 number line (start at ___, count ___)."],
    ido_watch=["<b>Changes the tens (35 + 2 = 55):</b> “Which column did the cubes go in?”", "<b>Counts all from 1:</b> “Start at 65. Count on.”"],
    talk="Partner A builds a number in base 10. Partner B adds or takes 1 ones cube and says the stem. Swap.",
    wedo_watch=["<b>Counts back 13 and ends at 7:</b> “Count the jumps, not the start number.”", "<b>Writes 33 for Tariq:</b> “Did we add a ten or a one?”"],
    stuck="Give base 10 and a number track. Jump 1 at a time before the one-jump method.",
    indep="Check every student's first ★ problem within 2 minutes. Base 10 and number tracks on the tables.",
    skip="Protect: add and subtract ones with base 10 (★). Leave the Explain item until counting on is secure.",
    exits=["39 and 72. Shows: changes only the ones.", "13. Shows: counts back on a number line."],
    show="Show 23 + 1 = 33. “What mistake is here? How do you know?” (Only the ones change: 24.)",
    stems="“1 more than ___ is ___.” “Only the ones change. The tens stay ___.” “I start at ___ and count on ___.”",
    support="Base 10, a 0 to 100 number track, a 0 to 20 number line, a T | O chart.",
)
finish_warm(L, WARM4, "Number facts with counters for boxes 1 and 2; a paper triangle for box 3; a number track for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: ones, tens and count on.",
                      point="25 is 2 tens and 5 ones. We add 2 ones cubes: the ones go from 5 to 7, the 2 tens do not move, so 25 + 2 = 27.",
                      ell="Point to the rods: “tens”. Point to the cubes: “ones”. Students echo “Only the ones change.”",
                      student="“1 more than 25 is 26.” “25 + 2 = 27. The tens stay the same.” Choral, partner, alone.",
                      tier2="Build 25 in base 10 on a T | O mat. Add 1 cube at a time and say each number.",
                      watch="Students who add to the tens. Response: “Did we add a rod or a cube?”")

attach(L, {
    "prereq": [
        N("In this problem we read base 10.", "3 tens is 30, 4 ones is 4: 34.", ["Count the rods in 10s.", "Count on the ones."], "Frame: “3 tens and 4 ones is 34.”",
          "Real base 10.", "Writing 7. Response: “A rod is 10.”", stuck="Gate: if tens and ones are not secure, run the instructional assistant pre-teach first.", tools=[B10_T(34)]),
        N("In this problem we find 1 more.", "The next number after 25 is 26.", ["Find 25.", "Step on 1."], "Frame: “1 more than 25 is 26.”",
          "Add 1 ones cube to 25.", "Writing 35. Response: “1 more, not 10 more.”", tools=[NT_T(20, 30)]),
        N("In this problem we find 1 less.", "The number before 38 is 37.", ["Find 38.", "Step back 1."], "Frame: “1 less than 38 is 37.”",
          "Take 1 ones cube away.", "Writing 39. Response: “Less: step back.”", tools=[NT_T(30, 40)]),
    ],
    "ido": [
        N("In this problem we jump to add 2 ones.", "Each jump adds 1: 35, 36, 37. The tens stay 3.", ["Start at 35.", "Jump 1: 36.", "Jump 1: 37."],
          "Frame: “35 + 2 = 37.”", "Jump a finger on a number track.", "Counting 35 as a jump (36). Response: “Start on 35. Count the jumps.”",
          say="“To add 2 ones, I jump 1 two times.”", tools=[NL_T(30, 40, 1)]),
        N("In this problem we add ones cubes.", "5 ones and 4 more ones make 9 ones. The 6 tens stay: 69.", ["Build 65.", "Add 4 ones.", "Count the ones: 9."],
          "Frame: “65 + 4 = 69.”", "Real base 10.", "Writing 105 (adds 4 tens). Response: “The new cubes are ones.”", tools=[B10_T(69)]),
        N("In this problem we take ones away.", "8 ones, take 3: 5 ones. The 3 tens stay: 35.", ["Build 38.", "Cross out 3 ones.", "Count: 35."],
          "Frame: “38 − 3 = 35.”", "Real base 10.", "Writing 8 (takes 3 tens). Response: “We took cubes, not rods.”", tools=[B10_T(38)]),
    ],
    "wedo": [
        N("In this problem we use a known fact.", "3 + 5 = 8 ones, so 83 + 5 = 88 and 53 + 5 = 58: the tens stay.", ["3 + 5 = 8.", "Keep the tens.", "Write 88 and 58."],
          "Frame: “3 + 5 = 8, so 83 + 5 = 88.”", "Base 10 for 83.", "Writing 133. Response: “Add the ones only.”", tools=[B10_T(83)]),
        N("In this problem we count back on a number line.", "Start at 19, make 13 jumps back: 18, 17 ... 6. We end at 6.",
          ["Finger on 19.", "Jump back 13 times. Count the jumps.", "Write 6."], "Frame: “I start at 19. I count back 13. I end at 6.”",
          "Count the jumps with tally marks.", "Counting 19 as jump 1 (ends at 7). Response: “Count the jumps, not the numbers.”", tools=[NL_T(0, 20, 1)]),
        N("In this problem we add in columns.", "Ones first: 3 + 5 = 8. Tens: 4 stays. 48.", ["Add the ones: 8.", "Write the tens: 4.", "Read 48."],
          "Frame: “3 ones and 5 ones is 8 ones.”", "Base 10 on a T | O mat.", "Writing 93 (adds 5 to the tens). Response: “5 is in the ones column.”",
          tools=[COL_T("+", 43, 5)]),
        N("In this problem we check Tariq.", "23 + 1 adds 1 one: 24. 33 adds 1 ten. False.", ["Add 1 one.", "23 + 1 = 24.", "Circle False."],
          "Frame: “Only the ones change.”", "Base 10: add 1 cube.", "Circling True. Response: “Did we add a rod?”", tools=[B10_T(24)]),
    ],
    "youdo": [
        N("In this problem we add ones.", "2 ones and 3 ones: 5 ones. 45.", ["Count the ones.", "Keep 4 tens."], "Frame: “42 + 3 = 45.”", "Base 10.",
          "Writing 72. Response: “Add to the ones.”", tell="“Only the ones change.”", tools=[B10_T(45)]),
        N("In this problem we take ones away.", "7 ones, take 2: 5. 55.", ["Cross out 2.", "Count 55."], "Frame: “57 − 2 = 55.”", "Base 10.",
          "Writing 37. Response: “Take cubes, not rods.”", tell="“The tens stay 5.”", tools=[B10_T(55)]),
        N("In this problem we add and subtract 1.", "1 more than 71 is 72. 1 less than 86 is 85.", ["+ 1: next number.", "− 1: number before."],
          "Frame: “1 more than ___ is ___.”", "Number track.", "Writing 81. Response: “1, not 10.”", tell="“Next number or number before.”", tools=[NT_T(70, 90)]),
        N("In this problem we subtract in columns.", "Ones: 9 − 4 = 5. Tens: 6. 65.", ["Ones first.", "Write the tens."], "Frame: “9 ones take 4 ones is 5 ones.”",
          "Base 10.", "Writing 29. Response: “4 is a ones number.”", tell="“Start with the ones.”", tools=[COL_T("−", 69, 4)]),
        N("In this problem we count on.", "Start at 5, jump 7 times: 12.", ["Finger on 5.", "Jump 7 times.", "Write 12."], "Frame: “I start at 5. I count on 7. I end at 12.”",
          "Tally the jumps.", "Ending at 11 (counts 5). Response: “Count the jumps.”", tell="“Count the jumps.”", tools=[NL_T(0, 20, 1)]),
        N("In this problem we choose the answer.", "4 ones and 3 ones: 7 ones. 6 tens stay: 67.", ["Add the ones.", "Circle b) 67."], "Frame: “64 + 3 = 67.”",
          "Base 10.", "Circling a) 94 (adds 3 tens). Response: “3 is ones.”", tell="“Only the ones change.”", tools=[B10_T(67)]),
        N("In this problem we check 3 facts.", "2 + 47 = 49 True. 74 − 3 = 71, False. 54 + 5 = 59 True.", ["Work out each one.", "Circle."],
          "Frame: “This is false because ___.”", "Base 10.", "Circling True for 44. Response: “Did we take tens?”", tell="“Check each line.”", tools=[B10_T(74)]),
        N("In this problem we explain a better way.", "Start at the bigger number, 47, and count on 2: 48, 49. Counting on 45 from 2 is slow.",
          ["Find the bigger number: 47.", "Count on 2.", "Write 49."], "Frame: “Start at ___. Count on ___.”", "Number track.",
          "Starting at 2. Response: “Which number is bigger?”", tell="“Start with the bigger number.”", reveals="Counts on from the bigger number. Skip if overloaded.",
          tools=[NT_T(40, 50)]),
    ],
    "exit": [
        N("In this problem we add and subtract ones.", "39; 72.", ["Change the ones only."], "Read the question aloud.", "Read aloud; base 10 allowed.",
          "Writing 84 or 18. Note it.", reveals="Changes only the ones."),
        N("In this problem we count back.", "18, back 5 hops: 13.", ["Count the jumps."], "Read the question aloud.", "Read aloud.",
          "Writing 14. Note it.", reveals="Counts back the right number of jumps."),
    ],
})


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): problem tools with this problem's numbers, support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _ones(a, op, b):
    r = a + b if op == "+" else a - b
    lo = a // 10 * 10
    return dict(concrete=[f"Build {a}: {a // 10} rods and {a % 10} cubes.", f"{'Add' if op == '+' else 'Take away'} {b} cubes. Do not touch the rods.", f"Count: {r}."],
                visual=[f"Draw a number line {lo} to {lo + 10}.", f"Jump {b} {'on' if op == '+' else 'back'} from {a}, 1 at a time: {r}."],
                say=f"“We {'add' if op == '+' else 'take away'} ones. The {a // 10} tens stay the same.”",
                tools=[B10_T(a), NL_T(lo, lo + 10, 1, jumps=[[a + i * (1 if op == '+' else -1), a + (i + 1) * (1 if op == '+' else -1), ("+1" if op == "+" else "−1")] for i in range(b)])])


def _hops(start, d, n):
    end = start + d * n
    return dict(concrete=[f"Put a counter on {start} on a 0 to 20 number track.", f"Move it {n} times {'on' if d > 0 else 'back'}. Count each move.", f"Read where it stops: {end}."],
                visual=[f"Draw {n} jumps {'forwards' if d > 0 else 'back'} from {start}.", "Tick a tally mark for each jump.", f"Write where you end: {end}."],
                say="“Count the jumps, not the numbers. The start is not a jump.”",
                tools=[NL_T(0, 20, 1, jumps=[[start + i * d, start + (i + 1) * d, ("+1" if d > 0 else "−1")] for i in range(n)], marks=[start]),
                       NT_T(0, 20, marker=start)])


P = L
_sup(P["prereq"][0], concrete=["Build 34: 3 rods and 4 cubes.", "Count the rods in 10s: 10, 20, 30.", "Count on the cubes: 31, 32, 33, 34."],
     visual=["Draw 3 sticks and 4 dots.", "Write 3 under T and 4 under O."], say="“3 tens and 4 ones is 34.”", tools=[B10_T(34), {"k": "pvchart", "cols": ["T", "O"], "digits": 34}])
_sup(P["prereq"][1], concrete=["Build 25 with base 10.", "Add 1 cube.", "Count: 26."], visual=["Find 25 on a number track.", "Step on 1 box: 26."],
     say="“1 more is the next number.”", tools=[NT_T(20, 30, marker=25, hide=[26]), B10_T(25)])
_sup(P["prereq"][2], concrete=["Build 38 with base 10.", "Take 1 cube away.", "Count: 37."], visual=["Find 38 on a number track.", "Step back 1 box: 37."],
     say="“1 less is the number before.”", tools=[NT_T(30, 40, marker=38, hide=[37]), B10_T(38)])
_settools(P["ido"][0], [NL_T(30, 40, 1, jumps=[[35, 36, "+1"], [36, 37, "+1"]]), B10_T(35)])
_sup(P["ido"][0], **_ones(35, "+", 2))
_settools(P["ido"][1], [B10_T(65), COL_T("+", 65, 4)])
_sup(P["ido"][1], **_ones(65, "+", 4))
_sup(P["ido"][2], **_ones(38, "−", 3))
_settools(P["wedo"][0], [B10_T(83), B10_T(53), {"k": "tenframe", "count": 3, "count2": 5}])
_sup(P["wedo"][0], concrete=["Put 3 cubes and 5 cubes together: 8.", "Build 83. Add 5 cubes: 88.", "Build 53. Add 5 cubes: 58."],
     visual=["Write 3 + 5 = 8.", "Under it write 83 + 5 = 88 and 53 + 5 = 58. Circle the ones."],
     say="“3 ones and 5 ones is 8 ones. The tens stay.”", tools=[B10_T(83), B10_T(53), {"k": "tenframe", "count": 3, "count2": 5}])
_settools(P["wedo"][1], [NL_T(0, 20, 1, marks=[19]), NT_T(0, 20, marker=19)])
_sup(P["wedo"][1], **_hops(19, -1, 13))
_sup(P["wedo"][2], concrete=["Build 43 on a tens and ones mat.", "Put 5 cubes in the ones side.", "Count the ones: 8. The tens: 4. 48."],
     visual=["Sketch the column with sticks and dots.", "Add the ones dots: 3 and 5 is 8."], say="“Ones first. The 4 tens stay.”", tools=[COL_T("+", 43, 5), B10_T(43)])
_settools(P["wedo"][3], [B10_T(23), NT_T(20, 35, marker=23)])
_sup(P["wedo"][3], concrete=["Build 23.", "Add 1 cube: 24.", "Add 1 rod instead: 33. That is 10 more, not 1."],
     visual=["On a number track, step 1 from 23: 24.", "33 is far along: 10 steps."], say="“+ 1 adds 1 one. Tariq added a ten.”", tools=[B10_T(23), NT_T(20, 35, marker=23)])
_settools(P["youdo"][0], [B10_T(42), NL_T(40, 50, 1, marks=[42])])
_sup(P["youdo"][0], **_ones(42, "+", 3))
_settools(P["youdo"][1], [B10_T(57), NL_T(50, 60, 1, marks=[57])])
_sup(P["youdo"][1], **_ones(57, "−", 2))
_settools(P["youdo"][2], [NT_T(68, 75, marker=71, hide=[72]), NT_T(82, 89, marker=86, hide=[85])])
_sup(P["youdo"][2], concrete=["Build 71. Add 1 cube: 72.", "Build 86. Take 1 cube: 85."], visual=["On a number track, step on 1 from 71.", "Step back 1 from 86."],
     say="“+ 1 is the next number. − 1 is the number before.”", tools=[NT_T(68, 75, marker=71, hide=[72]), NT_T(82, 89, marker=86, hide=[85])])
_sup(P["youdo"][3], concrete=["Build 69 on a tens and ones mat.", "Take 4 cubes from the ones side.", "5 ones left, 6 tens: 65."],
     visual=["Sketch 6 sticks and 9 dots.", "Cross out 4 dots."], say="“Ones first: 9 take 4 is 5. The tens stay 6.”", tools=[COL_T("−", 69, 4), B10_T(69)])
_settools(P["youdo"][4], [NL_T(0, 20, 1, marks=[5]), NT_T(0, 20, marker=5)])
_sup(P["youdo"][4], **_hops(5, 1, 7))
_settools(P["youdo"][5], [B10_T(64), NL_T(60, 70, 1, marks=[64])])
_sup(P["youdo"][5], **_ones(64, "+", 3))
_settools(P["youdo"][6], [B10_T(47), B10_T(74), B10_T(54)])
_sup(P["youdo"][6], concrete=["Build 47, add 2 cubes: 49. True.", "Build 74, take 3 cubes: 71, not 44. False.", "4 + 5 = 9 ones, so 54 + 5 = 59. True."],
     visual=["Write each answer next to the fact.", "Compare: same or not?"], say="“Change only the ones. Then check.”", tools=[B10_T(47), B10_T(74), B10_T(54)])
_sup(P["youdo"][7], concrete=["Put a counter on 47 on a 40 to 50 number track.", "Move it 2 times on: 48, 49.", "Then try from 2: 47 moves is slow."],
     visual=["Draw a number line 40 to 50.", "Jump 2 from 47: 48, 49."], say="“Start at the bigger number, 47. Then only 2 hops: 48, 49.”",
     tools=[NT_T(40, 50, marker=47), NL_T(40, 50, 1, jumps=[[47, 48, "+1"], [48, 49, "+1"]])])
_settools(P["exit"][0], [B10_T(34), B10_T(78)])
_sup(P["exit"][0], concrete=["Build 34. Add 5 cubes: 39.", "Build 78. Take 6 cubes: 72."], visual=["Sketch sticks and dots.", "Draw or cross out the ones dots."],
     say="“Only the ones change.”", tools=[B10_T(34), B10_T(78)])
_settools(P["exit"][1], [NL_T(10, 20, 1, marks=[18]), NT_T(10, 20, marker=18)])
_sup(P["exit"][1], **_hops(18, -1, 5))

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 3.", steps=["Start at 6.", "Count on 3: 7, 8, 9.", "Write 9."], point="Count on from the bigger number.",
        ell="Frame: “6 + 3 = ___.”", tier2="Use fingers or counters.", watch="Writing 8 (counted 6 as 1). Response: “Start at 6. Count 3 more.”",
        tools=[{"k": "tenframe", "count": 6, "count2": 0}, NL_T(0, 10, 1, jumps=[[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]])],
        support=dict(concrete=["Put 6 counters on a ten frame.", "Add 3 more.", "Count: 9."], visual=["Draw a number line 0 to 10.", "Jump 3 from 6: 9."],
                     say="“6, then 7, 8, 9.”", tools=[{"k": "tenframe", "count": 9}, NL_T(0, 10, 1, jumps=[[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]])])),
    _gd(intro="In this box we take 4 from 9.", steps=["Show 9.", "Take away 4.", "Count what is left: 5."], point="Take away 4: 5 are left.",
        ell="Frame: “9 − 4 = ___.”", tier2="Use 9 cubes.", watch="Writing 13 (added). Response: “Take away means fewer.”",
        tools=[{"k": "counters", "n": 9}],
        support=dict(concrete=["Make a tower of 9 cubes.", "Snap off 4.", "Count the rest: 5."], visual=["Draw 9 dots. Cross out 4.", "Or jump back 4 from 9 on a number line."],
                     say="“9 take away 4 is 5.”", tools=[{"k": "counters", "n": 9}, NL_T(0, 10, 1, jumps=[[9, 8, "−1"], [8, 7, "−1"], [7, 6, "−1"], [6, 5, "−1"]])])),
    _gd(intro="In this box we find the triangle.", steps=["Count the sides of each shape.", "The triangle has 3 sides.", "Circle it."], point="A triangle has 3 straight sides and 3 corners.",
        ell="Frame: “It has ___ sides.”", tier2="Trace each side with a finger.", watch="Circling the square. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}],
        support=dict(concrete=["Give card shapes: square, triangle, circle.", "Run a finger along each side and count."], visual=["Put a dot on each corner.", "3 dots: the triangle."],
                     say="“3 sides, 3 corners: a triangle.”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides", "vertices"]}])),
    _gd(intro="In this box we find the missing number.", steps=["Read 47, 48.", "Count on 1: 49.", "Check: 49, then 50."], point="Each box is 1 more.",
        ell="Frame: “After 48 comes ___.”", tier2="Use a hundred square.", watch="Writing 58. Response: “1 more, not 10 more.”",
        tools=[NT_T(45, 51, hide=[49], marker=48)],
        support=dict(concrete=["Build 48. Add 1 cube: 49.", "Add 1 more cube: 50."], visual=["Find 47 on the hundred square.", "Move right: 48, 49, 50."],
                     say="“48, then 49, then 50.”", tools=[NT_T(45, 51, hide=[49], marker=48), {"k": "hundred", "window": [41, 60], "hide": [49]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 0}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "jumps": [[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        [{"k": "counters", "n": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "jumps": [[9, 8, "−1"], [8, 7, "−1"], [7, 6, "−1"], [6, 5, "−1"]]}, {"k": "tenframe", "count": 9}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "numbertrack", "from": 45, "to": 51, "hide": [49], "marker": 48}, {"k": "hundred", "window": [41, 60], "hide": [49]}, {"k": "numberline", "from": 45, "to": 51, "marks": [48, 49]}],
    ],
    "prereq": [
        [{"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "hundred", "end": 100, "shade": [34]}],
        [{"k": "numberline", "from": 20, "to": 30}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}],
        [{"k": "numberline", "from": 30, "to": 40}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 8}],
    ],
    "ido": [
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "jumps": [[35, 36, "+1"], [36, 37, "+1"]]}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}],
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "jumps": [[65, 66, "+1"], [66, 67, "+1"], [67, 68, "+1"], [68, 69, "+1"]]}, {"k": "base10", "a": 65, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 5}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "jumps": [[38, 37, "−1"], [37, 36, "−1"], [36, 35, "−1"]]}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 8}],
    ],
    "wedo": [
        [{"k": "base10", "a": 83, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 3}, {"k": "partwhole", "whole": 8, "parts": [3, 5]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [19]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 19}, {"k": "rekenrek", "beads": 20, "show": 19}],
        [{"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "hundred", "end": 100, "shade": [43]}],
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "ends", "jumps": [[23, 24, "+1"]]}, {"k": "base10", "a": 23, "b": 1, "op": "+", "cols": ["T", "O"], "answer": 24}, {"k": "bundles", "tens": 2, "ones": 3}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "marks": [42]}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}],
        [{"k": "numberline", "from": 50, "to": 60, "step": 1, "marks": [57]}, {"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 7}],
        [{"k": "numberline", "from": 68, "to": 75, "marks": [71, 72]}, {"k": "numbertrack", "from": 68, "to": 75, "marker": 71, "hide": [72]}],
        [{"k": "base10", "a": 69, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 9}, {"k": "hundred", "end": 100, "shade": [69]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [5]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 5}, {"k": "rekenrek", "beads": 20, "show": 5}],
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [64]}, {"k": "base10", "a": 64, "b": 3, "op": "+", "cols": ["T", "O"], "answer": 67}, {"k": "bundles", "tens": 6, "ones": 4}],
        [{"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "hundred", "end": 100, "shade": [47]}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "jumps": [[47, 48, "+1"], [48, 49, "+1"]]}, {"k": "base10", "a": 47, "b": 2, "op": "+", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}],
    ],
    "exit": [
        [{"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "hundred", "end": 100, "shade": [34]}],
        [{"k": "numberline", "from": 10, "to": 20, "step": 1, "marks": [18]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 18}, {"k": "rekenrek", "beads": 20, "show": 18}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "jumps": [[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]]}),
        ({"k": "counters", "n": 9}, {"k": "dotcards", "n": 9, "layout": "scatter"}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}),
        ({"k": "numbertrack", "from": 45, "to": 51, "hide": [49], "marker": 48}, {"k": "hundred", "window": [41, 60], "hide": [49]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 20, "to": 30, "marker": 25, "hide": [26]}),
        ({"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 38, "hide": [37]}),
    ],
    "ido": [
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "jumps": [[35, 36, "+1"], [36, 37, "+1"]]}),
        ({"k": "base10", "a": 65, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "jumps": [[65, 66, "+1"], [66, 67, "+1"], [67, 68, "+1"], [68, 69, "+1"]]}),
        ({"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "jumps": [[38, 37, "−1"], [37, 36, "−1"], [36, 35, "−1"]]}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 8, "ones": 3}, {"k": "bundles", "tens": 5, "ones": 3}),
        ({"k": "numbertrack", "from": 0, "to": 20, "marker": 19}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[19, 18, "−1"], [18, 17, "−1"], [17, 16, "−1"], [16, 15, "−1"], [15, 14, "−1"], [14, 13, "−1"], [13, 12, "−1"], [12, 11, "−1"], [11, 10, "−1"], [10, 9, "−1"], [9, 8, "−1"], [8, 7, "−1"], [7, 6, "−1"]], "marks": [19]}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}),
        ({"k": "bundles", "tens": 2, "ones": 3}, {"k": "numbertrack", "from": 20, "to": 35, "marker": 23}),
    ],
    "youdo": [
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "jumps": [[42, 43, "+1"], [43, 44, "+1"], [44, 45, "+1"]]}),
        ({"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "jumps": [[57, 56, "−1"], [56, 55, "−1"]]}),
        ({"k": "numbertrack", "from": 68, "to": 75, "marker": 71, "hide": [72]}, {"k": "numbertrack", "from": 82, "to": 89, "marker": 86, "hide": [85]}),
        ({"k": "base10", "a": 69, "op": "show", "cols": ["T", "O"]}, {"k": "column", "op": "−", "a": 69, "b": 4, "mode": "steps"}),
        ({"k": "numbertrack", "from": 0, "to": 20, "marker": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[5, 6, "+1"], [6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"]], "marks": [5]}),
        ({"k": "base10", "a": 64, "b": 3, "op": "+", "cols": ["T", "O"], "answer": 67}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "jumps": [[64, 65, "+1"], [65, 66, "+1"], [66, 67, "+1"]]}),
        ({"k": "bundles", "tens": 4, "ones": 7}, {"k": "bundles", "tens": 7, "ones": 4}),
        ({"k": "numbertrack", "from": 40, "to": 50, "marker": 47}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "jumps": [[47, 48, "+1"], [48, 49, "+1"]]}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 3, "ones": 4}, {"k": "bundles", "tens": 7, "ones": 8}),
        ({"k": "numbertrack", "from": 0, "to": 20, "marker": 18}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[18, 17, "−1"], [17, 16, "−1"], [16, 15, "−1"], [15, 14, "−1"], [14, 13, "−1"]], "marks": [18]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 6, 'count2': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 4 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 9}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[48, 49, 50], answer=49, correct_when='Shows 49 (the number cards): 49', tool={'k': 'numbertrack', 'from': 45, 'to': 51, 'hide': [49], 'marker': 48}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 34', tool={'k': 'base10', 'a': 34, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'numberline', 'from': 20, 'to': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 37', tool={'k': 'numberline', 'from': 30, 'to': 40}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 37', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'jumps': [[35, 36, '+1'], [36, 37, '+1']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[68, 69, 70], answer=69, correct_when='Shows 69 (the number cards): 69', tool={'k': 'numberline', 'from': 60, 'to': 70, 'step': 1, 'jumps': [[65, 66, '+1'], [66, 67, '+1'], [67, 68, '+1'], [68, 69, '+1']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'jumps': [[38, 37, '−1'], [37, 36, '−1'], [36, 35, '−1']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '83 + 5 = ___.', 'choices': [87, 88, 89], 'answer': 88, 'card': 'number'}, {'prompt': '53 + 5 = ___.', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}], correct_when='Says 88 and 58 (or holds up the cards): 88; 58', tool={'k': 'base10', 'a': 83, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'marks': [19]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'base10', 'a': 43, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='word', prompt='Tariq says 23 + 1 = 33: show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 23 + 1 = 24. Only the ones change.', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': 'ends', 'jumps': [[23, 24, '+1']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'marks': [42]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'numberline', 'from': 50, 'to': 60, 'step': 1, 'marks': [57]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '71 + 1 = ___.', 'choices': [71, 72, 73], 'answer': 72, 'card': 'number'}, {'prompt': '86 − 1 = ___.', 'choices': [84, 85, 86], 'answer': 85, 'card': 'number'}], correct_when='Says 72 and 85 (or holds up the cards): 72; 85', tool={'k': 'numberline', 'from': 68, 'to': 75, 'marks': [71, 72]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65', tool={'k': 'base10', 'a': 69, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'marks': [5]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[94, 67, 61, 34], answer=67, correct_when='Points to or taps 67: b) 67', tool={'k': 'numberline', 'from': 60, 'to': 70, 'step': 1, 'marks': [64]}),
        dict(mode='hold_up', card='word', prompt='Show true or false for each one, one at a time.', steps=[{'prompt': '2 + 47 = 49: true or false?', 'choices': ['true', 'false'], 'answer': 'true', 'card': 'word'}, {'prompt': '74 − 3 = 44: true or false?', 'choices': ['true', 'false'], 'answer': 'false', 'card': 'word'}, {'prompt': '4 + 5 = 9, so 54 + 5 = 59: true or false?', 'choices': ['true', 'false'], 'answer': 'true', 'card': 'word'}], choices=['true', 'false'], answer='true', correct_when='Shows true: True; False (71); True', tool={'k': 'base10', 'a': 47, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Start at ___., Count on ___.', correct_when='Says Start at 47. Count on 2: 48, 49. 2 + 47 = 49. (or holds up the cards): Start at 47. Count on 2: 48, 49. ...', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'jumps': [[47, 48, '+1'], [48, 49, '+1']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '34 + 5 = ___.', 'choices': [38, 39, 40], 'answer': 39, 'card': 'number'}, {'prompt': '78 − 6 = ___.', 'choices': [71, 72, 73], 'answer': 72, 'card': 'number'}], correct_when='Says 39 and 72 (or holds up the cards): 39; 72', tool={'k': 'base10', 'a': 34, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'marks': [18]}),
    ],
})
