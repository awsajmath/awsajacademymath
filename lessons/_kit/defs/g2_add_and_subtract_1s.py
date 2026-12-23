"""Grade 2 · Add and subtract 1s.
Sources: WRM Y3 Autumn Block 2 Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Add or subtract a 1-digit number to or from a 3-digit number with no
exchange: only the ones digit changes. Pictures are our own: place value counters in a Hundreds / Tens / Ones chart
(ones added sit in a dashed blue ring, ones taken away are crossed out), a big number line to count on and back, and
column (vertical) + and − in H T O squares. CCSS test formats: "Start at __. Count on / back __. Where do you end?",
column + and −, multiple choice, circle all that apply, True / False with Explain, a 2-step word problem with a working
grid. Year build yb74."""
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nline, svg,
                        coins_svg, pick)
from defs._yb15 import pvs, roomy
from defs._yb26 import colsum

PVC = lambda n: {"k": "pvchart", "digits": n, "show": "hidden"}
NL = lambda a, b, *m: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": list(m)}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}


def line10(lo, start=None):
    """a big number line lo to lo + 10, every number labelled; a red arrow on the start number."""
    return nline(lo, lo + 10, 1, w=900, fs=40, arrows=[(start, "start")] if start is not None else ())


WARM4 = [
    calc("6 + 3 =", "9", "Addition facts", "fluency"),
    calc("400 + 70 + 3 =", "473", "Place value", "last week"),
    Wm(wq("Count the money.", coins_svg([25, 10, 5], grade="Grade 2"), "{B} dirhams"), "40 dirhams",
       "Count the money: 25 dh, 10 dh, 5 dh. ___ dirhams", "Money", "last month"),
    Wm(wq("Start at 12. Count on 5. Where do you end?", nline(10, 18, 1, w=600, fs=42, arrows=[(12, "start")])) + big("{B}"),
       "17", "Start at 12. Count on 5. Where do you end?", "Count on and back", "last term"),
]

L = dict(
    id="G2_Add_and_subtract_1s", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "column", "pv1", "counters"],
    grade="Grade 2",
    title="Add and subtract 1s",
    ican="I can add and subtract 1s. I know only the ones digit changes.",
    ccss="2.NBT.B.5",
    wrm="WRM Year 3 · Autumn Block 2 · Step 2",
    prereq=[
        calc("34 + 2 =", "36", "Add 1s to a 2-digit number", "check"),
        calc("46 − 3 =", "43", "Subtract 1s from a 2-digit number", "check"),
        dict(q=wq("Write the number. 5 hundreds, 2 tens and 6 ones.") + big("{B}"), a="526",
             slide="5 hundreds, 2 tens and 6 ones. Write the number."),
    ],
    intro=dict(
        vocab=[("ones", "the column on the right: each counter is 1"), ("digit", "one of the numbers 0 to 9 in a number: 125 has 3 digits"),
               ("column", "the hundreds, tens or ones part of the chart")],
        svg=pvs(1, 2, 5, add=(0, 0, 2), r=18),
        rule="Add or subtract 1s: only the ones digit changes when you do not cross a 10. I know 5 + 2 = 7, so 125 + 2 = 127.",
        stem="___ ones plus ___ ones is equal to ___ ones.",
    ),
    ido=[
        dict(prompt="I know 5 + 2 = 7. Work out 25 + 2. Then work out 125 + 2.", svg=roomy(pvs(1, 2, 5, add=(0, 0, 2), r=18)),
             work=frs("25 + 2 = {B}", "125 + 2 = {B}"), a="27 · 127",
             notes="5 ones plus 2 ones is 7 ones. The tens and hundreds stay. 25 + 2 = 27, 125 + 2 = 127."),
        dict(prompt="Work out 421 + 3. Which column changes?", svg=roomy(pvs(4, 2, 1, add=(0, 0, 3), r=18)),
             work=fr("421 + 3 = {B}"), a="424 · the ones column changes",
             notes="Put 3 ones in the ones column. 1 one plus 3 ones is 4 ones. 424."),
        dict(prompt="Work out 344 − 2. Which column changes?", svg=roomy(pvs(3, 4, 4, cross=(0, 0, 2), r=18)),
             work=fr("344 − 2 = {B}"), a="342 · the ones column changes",
             notes="Cross out 2 ones. 4 ones minus 2 ones is 2 ones. 342."),
    ],
    wedo=[
        dict(prompt="Nasser says 532 − 2 = 53. Circle True or False. Explain.", svg=roomy(pvs(5, 3, 2, cross=(0, 0, 2), r=18)),
             work=TF + fr("532 − 2 = {B}"), a="False · 532 − 2 = 530 (0 ones still fills the ones column)"),
        dict(wide=True, prompt="Start at 475. Count on 4. Where do you end?", svg=line10(470, 475), work=big("{B}"), a="479"),
        dict(prompt="Add. Use the column method.", svg=colsum(243, 5, "+", heads="HTO"), a="248"),
        dict(prompt="Find the missing numbers.", work=frs("645 − {B} = 641", "143 + {B} = 148"), a="4 · 5", wide=True),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 352 + 4.", svg=roomy(pvs(3, 5, 2, add=(0, 0, 4), r=18)), work=fr("352 + 4 = {B}"), a="356"),
        dict(stars=1, prompt="3 ones are crossed out. Work out 768 − 3.", svg=roomy(pvs(7, 6, 8, cross=(0, 0, 3), r=16)),
             work=fr("768 − 3 = {B}"), a="765"),
        dict(stars=1, prompt="Subtract. Use the column method.", svg=colsum(589, 6, "−", heads="HTO"), a="583"),
        dict(stars=2, wide=True, prompt="Complete.", work=frs("276 + 3 = {B}", "311 − 1 = {B}", "{B} = 625 + 3"), a="279 · 310 · 628"),
        dict(stars=2, wide=True, prompt="Start at 486. Count back 5. Where do you end?", svg=line10(480, 486), work=big("{B}"), a="481"),
        dict(stars=2, wide=True, prompt="Circle all the number sentences that are true.",
             work=mc(["253 + 3 = 256", "253 + 3 = 283", "647 − 4 = 643", "532 − 2 = 53"]), a="a) and c)"),
        dict(stars=3, prompt="A school has 526 books. It gets 3 more books. Then 2 books are lost. How many books now?",
             work=frs("1. 526 + 3 = {B}", "2. {B} − 2 = {B} books"), a="529 · 529 − 2 = 527 books", multistep=True),
        dict(stars=3, prompt="Omar thinks of a number. Omar adds 5. The answer ends in 5. Was Omar's number odd or even? Explain.",
             work=f'<p class="frame">{pick("odd", "even")}</p>' + fr("Omar's number ends in {B}."),
             a="even · it ends in 0, because 0 + 5 = 5", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("632 + 4 = {B}", "857 − 5 = {B}"), a="636 · 852"),
        dict(wide=True, prompt="What is 461 − 1? Circle the answer.", work=mc(["46", "460", "406"]), a="b) 460"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract 1s. We will see that only the ones digit changes."
finish_warm(L, WARM4, "Give fingers or counters for box 1, place value counters for box 2, real or picture coins for box 3 and a finger to move on the number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 2 · Add and subtract 1s"
L["guide_url"] = "https://drive.google.com/file/d/1SDdsmcvYZzXJmOy2-kMlBpHCuEuspjbb/view"
L["guide"] = guide(
    one="When we add or subtract 1s to a 3-digit number (no exchange), only the ones column changes: “If I know 5 + 2 = 7, then I know 125 + 2 = 127.”",
    dnm="say the column: “add 3 ones”. The tens and hundreds stay the same. Keep the 0: 532 − 2 = 530, not 53.",
    model="A Hundreds / Tens / Ones chart with place value counters; add or take away counters in the ones column only.",
    avoid="Any exchange (no ones column reaches 10 here). Do not change the tens or hundreds.",
    strands=["addition facts (fluency)", "place value (last week)", "money (last month)", "count on and back (last term)"],
    checks=["34 + 2 = 36.", "46 − 3 = 43.", "5 hundreds, 2 tens and 6 ones is 526."],
    gate="if students cannot place a 3-digit number into H, T and O columns, stay here. Build numbers on the chart (instructional assistant pre-teach) first.",
    vocab=[("ones", "the column on the right: each counter is 1"), ("digit", "one of the numbers 0 to 9 in a number"),
           ("column", "the hundreds, tens or ones part of the chart")],
    words=["“Which column changes when you add 1s?”", "“What ones fact do you already know?”",
           "“Do the tens or hundreds change? Why not?”", "“Do you have 10 ones? No, so there is no exchange.”"],
    routine="Build it, touch the ones column, add or take away ones, say it, write it.",
    route=["Build the number on the chart with counters.", "Say the ones fact: 5 + 2 = 7.", "Add or take away counters in the ones column only.",
           "Say “Only the ones column changes. The tens and hundreds stay the same.”", "Say the stem: “If I know 5 + 2 = 7, then I know 125 + 2 = 127.”",
           "Check the 0 case: 532 − 2 = 530."],
    ido_watch=["<b>Wrong column (253 + 3 = 283):</b> “Add 3 ones, not 3 tens.” Put 3 counters in the ones: 256.",
               "<b>Says “add 3”:</b> “Say the column: add 3 ones.”"],
    talk="Partner A says the ones fact (“2 + 3 = 5”). Partner B says the big fact (“142 + 3 = 145”). Swap.",
    wedo_watch=["<b>Agrees with Nasser (53):</b> “0 ones still fills the ones column. How many hundreds? Tens? Ones?”",
                "<b>Counts the start number on the number line:</b> “Put your finger on 475. Jump 4 times.”"],
    stuck="Cover the hundreds and tens counters so only the ones column shows. Forced choice: “Does the tens change: yes or no?”",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The ★★★ word problems have a grid to work on.",
    skip="Protect: add and subtract ones and name the column that changes. Leave the odd or even problem (★★★) until the rule is secure.",
    exits=["632 + 4 = 636 and 857 − 5 = 852.", "461 − 1 = 460 (keeps the 0)."],
    show="Show “253 + 3 = 283”. “Is this right? Which column changed by mistake? What is the answer?” (256)",
    stems="“___ ones plus ___ ones is equal to ___ ones.” “If I know ___, then I know ___.” “Only the ones column changes.”",
    support="Place value chart, place value counters (1s, 10s, 100s), a number line, the column method tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ones, digit and column.",
                      point="125 + 2: we add 2 ones to 5 ones. 5 + 2 = 7, so the ones digit is 7. We did not add any tens or hundreds, so they stay.",
                      ell="Point to each column: “hundreds, tens, ones”. Touch the ones column: “Only this changes.” Students echo.",
                      student="“5 ones plus 2 ones is equal to 7 ones.” Choral, partner, alone.",
                      tier2="Build 125 with counters. Add 2 red 1 counters. Count the ones: 7. Then write 127.",
                      watch="Students who add the 2 to the tens. Response: “Is 2 a ten or a one? Put it in the ones.”")

attach(L, {
    "prereq": [
        N("In this problem we add ones to a 2-digit number.", "34 is 3 tens and 4 ones. 4 ones + 2 ones = 6 ones, so 36.",
          ["4 + 2 = 6.", "The 3 tens stay.", "Write 36."], "Frame: “4 ones plus 2 ones is 6 ones.”", "Counters on a tens and ones chart.",
          "Writing 54. Response: “Is 2 a ten or a one?”", tools=[PVC(34)]),
        N("In this problem we subtract ones.", "46 is 4 tens and 6 ones. 6 ones − 3 ones = 3 ones, so 43.",
          ["6 − 3 = 3.", "The 4 tens stay.", "Write 43."], "Frame: “6 ones minus 3 ones is 3 ones.”", "Cross out 3 one counters.",
          "Writing 16. Response: “Take 3 ones, not 3 tens.”", tools=[PVC(46)]),
        N("In this problem we write a 3-digit number.", "5 hundreds, 2 tens and 6 ones: the digits go in order, hundreds, tens, ones. 526.",
          ["Write the hundreds digit.", "Then the tens.", "Then the ones."], "Point and say “hundreds, tens, ones”.", "Build it with counters first.",
          "Writing 50026. Response: “3 digits: hundreds, tens, ones.”", tools=[PVC(526)]),
    ],
    "ido": [
        N("In this problem we use a fact we know.", "5 + 2 = 7. 25 is 2 tens 5 ones, 125 is 1 hundred 2 tens 5 ones. Only the ones grow: 27, 127.",
          ["Say 5 + 2 = 7.", "25 + 2: the ones are 7. 27.", "125 + 2: the ones are 7. 127."], "Frame: “If I know 5 + 2 = 7, then I know 125 + 2 = 127.”",
          "Counters: add 2 ones in the blue ring.", "Writing 145. Response: “Did we add tens? No. Only the ones change.”",
          say="“What fact do you know? Where is it inside 125 + 2?”", tools=[PVC(125)]),
        N("In this problem we add 3 ones.", "1 one + 3 ones = 4 ones. The 4 hundreds and 2 tens do not move: 424.",
          ["Build 421.", "Add 3 ones.", "Count the ones: 4.", "Write 424."], "Frame: “1 one plus 3 ones is equal to 4 ones.”",
          "Cover the hundreds and tens.", "Writing 451. Response: “Is 3 a ten or a one?”", tools=[PVC(421)]),
        N("In this problem we subtract 2 ones.", "4 ones − 2 ones = 2 ones. Tens and hundreds stay: 342.",
          ["Build 344.", "Cross out 2 ones.", "Count the ones: 2.", "Write 342."], "Frame: “4 ones minus 2 ones is equal to 2 ones.”",
          "Take 2 real counters away.", "Writing 324. Response: “Which column did we take from?”", tools=[PVC(344)]),
    ],
    "wedo": [
        N("In this problem we check Nasser's answer.", "532 − 2: 2 ones − 2 ones = 0 ones. 0 holds the ones place: 5 hundreds, 3 tens, 0 ones is 530.",
          ["2 − 2 = 0.", "Write 0 in the ones.", "530. Circle False."], "Frame: “Nasser is wrong because the ones digit is ___.”",
          "Point to the empty ones column: “0 ones”.", "Agreeing with Nasser. Response: “53 is only 5 tens and 3 ones. Where did the hundreds go?”",
          tools=[PVC(532)]),
        N("In this problem we count on.", "Start at 475. Count on 4: 476, 477, 478, 479. Only the ones change.",
          ["Finger on 475.", "Jump 4 times.", "Say each number.", "End on 479."], "Frame: “I start at ___. I count on ___. I end at ___.”",
          "Use a finger to jump on the line.", "Counting 475 as 1. Response: “Start on 475. The first jump lands on 476.”", tools=[NL(470, 480, 475)]),
        N("In this problem we add in columns.", "Line up the digits: ones under ones. 3 ones + 5 ones = 8 ones. Tens and hundreds come down: 248.",
          ["Ones: 3 + 5 = 8.", "Tens: 4.", "Hundreds: 2."], "Frame: “3 ones plus 5 ones is 8 ones.”", "Color the ones column.",
          "Writing 5 under the hundreds. Response: “5 is ones. Ones go under ones.”", tools=[COL("+", 243, 5)]),
        N("In this problem we find missing numbers.", "645 to 641: the ones went from 5 to 1, so we took 4. 143 to 148: 3 to 8, so we added 5.",
          ["Look at the ones digits.", "5 − ? = 1, so 4.", "3 + ? = 8, so 5."], "Frame: “The ones changed from ___ to ___.”",
          "Count on with fingers from 3 to 8.", "Writing 641 or 148. Response: “The box is the amount that changed.”"),
    ],
    "youdo": [
        N("In this problem we add 4 ones.", "2 ones + 4 ones = 6 ones: 356.", ["Count the ones: 2.", "Add 4: 6.", "Write 356."],
          "Frame: “2 ones plus 4 ones is 6 ones.”", "Counters in the blue ring.", "Writing 392. Response: “Add 4 ones, not 4 tens.”",
          tell="“Only the ones change.”", tools=[PVC(352)]),
        N("In this problem we subtract 3 ones.", "8 ones − 3 ones = 5 ones: 765.", ["Count the ones: 8.", "Take 3: 5.", "Write 765."],
          "Frame: “8 ones minus 3 ones is 5 ones.”", "Cover the crossed-out counters.", "Writing 738. Response: “Which column has the crosses?”",
          tell="“Count the ones that are left.”", tools=[PVC(768)]),
        N("In this problem we subtract in columns.", "9 ones − 6 ones = 3 ones. 8 tens and 5 hundreds stay: 583.",
          ["Ones: 9 − 6 = 3.", "Tens: 8.", "Hundreds: 5."], "Frame: “9 ones minus 6 ones is 3 ones.”", "Color the ones column.",
          "Subtracting 6 from the 5 hundreds. Response: “6 is ones. Start with the ones.”", tell="“Start with the ones column.”",
          tools=[COL("-", 589, 6)]),
        N("In this problem we add and subtract 1s.", "Use the ones fact each time: 6 + 3 = 9 so 279; 1 − 1 = 0 so 310; 5 + 3 = 8 so 628.",
          ["Find the ones fact.", "Change the ones digit.", "Copy the tens and hundreds."], "Frame: “If I know ___, then I know ___.”",
          "Place value chart.", "Writing 31 for 311 − 1. Response: “Keep the 0 in the ones.”", tell="“The answer can come first: ___ = 625 + 3.”"),
        N("In this problem we count back.", "Start at 486. Count back 5: 485, 484, 483, 482, 481.", ["Finger on 486.", "Jump back 5.", "End on 481."],
          "Frame: “I start at ___. I count back ___. I end at ___.”", "Say the numbers aloud as you jump.",
          "Ending on 482 (counted 486). Response: “The first jump lands on 485.”", tell="“Do not count the start number.”", tools=[NL(480, 490, 486)]),
        N("In this problem we find all the true sentences.", "253 + 3 = 256 is true, 647 − 4 = 643 is true. 283 changed the tens. 53 lost the hundreds and the 0.",
          ["Work out each one.", "Check the ones only change.", "Circle every true one."], "Frame: “___ is true because only the ones changed.”",
          "Build each number on the chart.", "Circling only 1. Response: “Check every one. There can be more than 1.”",
          tell="“There can be more than 1 answer.”"),
        N("In this problem we solve 2 steps.", "Put together: add 3. 526 + 3 = 529. Take away: subtract 2. 529 − 2 = 527 books.",
          ["Step 1: 526 + 3 = 529.", "Step 2: 529 − 2 = 527.", "Write “books”."], "Point to “more” (add) and “lost” (subtract).",
          "Act it out with counters.", "Doing only step 1. Response: “Read the last sentence. What happened next?”",
          tell="“2 steps: add, then subtract.”", tools=[PVC(526)]),
        N("In this problem we explain odd or even.", "The answer ends in 5. Taking the 5 back: 5 − 5 = 0, so Omar's number ends in 0. A number ending in 0 is even.",
          ["Work back: 5 − 5 = 0.", "The number ends in 0.", "0 is even."], "Frame: “Omar's number ends in ___, so it is ___.”",
          "Try a number: 120 + 5 = 125.", "Saying odd because 5 is odd. Response: “Is 5 the start or the end? Work back.”",
          tell="“Work back to the start.”", reveals="Reasons about the ones digit."),
    ],
    "exit": [
        N("In this problem we add and subtract 1s.", "2 + 4 = 6 so 636. 7 − 5 = 2 so 852.", ["Change the ones.", "Copy the tens and hundreds."],
          "Read the question aloud.", "Read aloud; no prompting.", "Changing the tens. Note it.", reveals="Adds and subtracts ones only."),
        N("In this problem we keep the 0.", "1 one − 1 one = 0 ones. 460 keeps the 0 in the ones.", ["1 − 1 = 0.", "Circle b)."],
          "Read the choices aloud.", "Read aloud.", "Circling 46. Note it.", reveals="Holds the 0 as a placeholder."),
    ],
})


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def _pv(n, op, k):
    """support card: build n on the chart, add or take away k ones."""
    t = n + k if op == "+" else n - k
    act = f"Put in {k} more 1 counters." if op == "+" else f"Take away {k} 1 counters."
    return S([f"Build {n} with place value counters on a H T O chart.", act, "Count the ones. Read the new number."],
             [f"Draw {n}: hundreds as big circles, tens as sticks, ones as dots.", "Add or cross out the ones dots only.", f"Write {n} {op} {k} = {t}."],
             f"“Only the ones changed. The tens and hundreds stay because we did not add or take any.”", [PVC(n)])


_add_support(L, {
    "prereq": [_pv(34, "+", 2), _pv(46, "-", 3),
               S(["Take 5 hundred counters, 2 ten counters and 6 one counters.", "Put them in H, T and O on the chart.", "Read the digits left to right."],
                 ["Draw a H T O chart.", "Write 5, 2, 6 in the columns.", "Read: 526."], "“Each digit shows how many in its column.”", [PVC(526)])],
    "ido": [S(["Build 25 with 2 tens and 5 ones.", "Add 2 ones: 7 ones.", "Add 1 hundred counter: 125 + 2 is 127."],
              ["Draw 5 dots and 2 more dots: 7.", "Write 25 + 2 = 27, then 125 + 2 = 127."], "“5 + 2 = 7 is inside both. The ones fact does the work.”", [PVC(125)]),
            _pv(421, "+", 3), _pv(344, "-", 2)],
    "wedo": [S(["Build 532.", "Take away 2 ones. The ones column is empty.", "Read it: 5 hundreds, 3 tens, 0 ones is 530."],
               ["Draw 532 on a chart.", "Cross out the 2 ones dots.", "Write 0 in the ones: 530."], "“0 ones still has a place. It keeps the 3 in the tens.”", [PVC(532)]),
             S(["Make a floor number line 470 to 480 with cards.", "Stand on 475. Take 4 steps forward.", "Say each number: 476, 477, 478, 479."],
               ["Draw 4 jumps from 475 on the line.", "Write the end number: 479."], "“Each jump is 1 more. 4 jumps is 4 more.”", [NL(470, 480, 475)]),
             S(["Build 243 and 5 with counters in H T O rows.", "Push the ones together: 3 + 5 = 8.", "Tens and hundreds stay: 248."],
               ["Draw the column grid.", "Add the ones first: 8.", "Bring down 4 tens and 2 hundreds."], "“Ones go with ones. That is why we line up the columns.”", [COL("+", 243, 5)]),
             S(["Build 645. Take ones away until you see 641. Count them: 4.", "Build 143. Add ones until 148. Count them: 5."],
               ["Number line 640 to 650: jump back from 645 to 641.", "Number line 140 to 150: jump on from 143 to 148."], "“The missing number is how many ones changed.”",
               [NL(640, 650, 645, 641), NL(140, 150, 143, 148)])],
    "youdo": [_pv(352, "+", 4), _pv(768, "-", 3),
              S(["Build 589 with counters.", "Take away 6 ones: 3 ones left.", "Tens and hundreds stay: 583."],
                ["Draw the column grid.", "Ones first: 9 − 6 = 3.", "Bring down 8 and 5."], "“We subtract ones from ones.”", [COL("-", 589, 6)]),
              S(["Build each number on the chart.", "Add or take the ones.", "Read the new number."],
                ["Draw only the ones dots for each.", "6 + 3 = 9, 1 − 1 = 0, 5 + 3 = 8.", "Write 279, 310, 628."], "“Find the ones fact first.”",
                [PVC(276), PVC(311), PVC(625)]),
              S(["Floor number line 480 to 490.", "Stand on 486. Take 5 steps back.", "Say 485, 484, 483, 482, 481."],
                ["Draw 5 jumps back from 486.", "Write 481."], "“Count back: each jump is 1 less.”", [NL(480, 490, 486, 481)]),
              S(["Build 253 and add 3 ones. Which tens digit do you see?", "Build 647 and take 4 ones. Build 532 and take 2."],
                ["Draw each on a chart.", "Check: did only the ones change?", "Circle a) and c)."], "“If the tens changed, we added tens, not ones.”", [PVC(253), PVC(647), PVC(532)]),
              S(["Count out 526 as counters: 5 hundreds, 2 tens, 6 ones.", "Add 3 ones: 529.", "Take away 2 ones: 527."],
                ["Bar model: 526 and 3 make 529.", "Bar model: 529 take away 2 is 527."], "“Put together: add. Take away: subtract.”",
                [PVC(526), {"k": "barmodel", "mode": "partwhole", "whole": 529, "parts": [526, 3], "unit": "books"}]),
              S(["Pick a number that ends in 0, like 120. Add 5 counters: 125.", "Try one that ends in 1: 121 + 5 = 126. It does not end in 5."],
                ["Draw the ones dots: ? + 5 = 5.", "So the ones digit was 0. Numbers ending in 0 are even."], "“Work back: 5 − 5 = 0.”", [PVC(120)])],
    "exit": [S(["Build 632. Add 4 ones.", "Build 857. Take 5 ones."], ["Draw the ones dots and change only them.", "Write 636 and 852."],
               "“Only the ones change.”", [PVC(632), PVC(857)]),
             S(["Build 461. Take away 1 one.", "The ones column is empty: 0 ones."], ["Draw 461. Cross out 1 one.", "Write 460."],
               "“0 holds the ones place.”", [PVC(461)])],
})

L["warm4_guides"] = [
    WG("In this box we add 2 small numbers.", ["Show 6 fingers.", "Count on 3: 7, 8, 9.", "Write 9."],
       "Counting on from the bigger number is fast: 6 is already there.", "Frame: “6 plus 3 is equal to 9.”", "Use 9 counters in a ten frame.",
       "Counting 6 again. Response: “Start at 6. The next number is 7.”", [{"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}],
       S(["Put 6 counters in a ten frame.", "Add 3 more. Count: 9."], ["Draw 6 dots and 3 dots.", "Count all: 9."], "“6 and 3 more is 9.”", [{"k": "tenframe", "count": 9}])),
    WG("In this box we put hundreds, tens and ones together.", ["400 is 4 hundreds.", "70 is 7 tens.", "3 is 3 ones. Write 473."],
       "Each part fills its own column, so the digits are 4, 7, 3.", "Point and say: “hundreds, tens, ones”.", "Build it with place value counters.",
       "Writing 40073. Response: “3 columns, 3 digits.”", [PVC(473)],
       S(["Place 4 hundreds, 7 tens and 3 ones counters on the chart.", "Read the number: 473."], ["Draw a H T O chart with 4, 7, 3."],
         "“Each part goes in its own column.”", [PVC(473)])),
    WG("In this box we count money.", ["Start with the biggest coin: 25.", "Count on 10: 35.", "Count on 5: 40."],
       "Start with the biggest coin so the counting is short.", "Frame: “There are ___ dirhams.”", "Use real or picture coins.",
       "Counting 3 (the coins). Response: “Count the value on each coin.”", [{"k": "coins", "coins": [25, 10, 5]}],
       S(["Lay out 25 dh, 10 dh and 5 dh coins.", "Touch each coin and count on: 25, 35, 40."], ["Number line from 25: jump 10, then 5."],
         "“We count what each coin is worth.”", [{"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}])),
    WG("In this box we count on a number line.", ["Finger on 12.", "Jump 5 times.", "End on 17."],
       "Each jump is 1 more, so 5 jumps is 5 more: 12 + 5.", "Frame: “I start at 12. I end at ___.”", "Count the jumps aloud.",
       "Counting 12 as a jump. Response: “The first jump lands on 13.”", [NL(10, 20, 12)],
       S(["Floor number line: stand on 12.", "Take 5 steps forward. Say 13 to 17."], ["Draw 5 jumps from 12.", "Write 17."],
         "“5 jumps on is 5 more.”", [NL(10, 20, 12, 17)])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten cubes first (only the ones change), then the place value chart, then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        [{"k": "pvchart", "digits": 473, "show": "hidden"}, {"k": "base10", "a": 473, "op": "show"}, {"k": "arrowcards", "n": 473, "split": True}],
        [{"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}, {"k": "base10", "a": 25, "b": 15, "op": "+"}],
        [{"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "marks": [12]}, {"k": "numbertrack", "from": 12, "to": 19, "marker": 12, "hide": [17]}, {"k": "pvchart", "digits": 12}],
    ],
    "prereq": [
        [{"k": "base10", "a": 34, "b": 2, "op": "+"}, {"k": "pvchart", "digits": 34, "show": "hidden"}, {"k": "numberline", "from": 34, "to": 36, "step": 1, "labels": [34, 36], "jumps": [[34, 36, "+2"]]}],
        [{"k": "base10", "a": 46, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 46, "show": "hidden"}, {"k": "numberline", "from": 43, "to": 46, "step": 1, "labels": [43, 46], "jumps": [[46, 43, "−3"]]}],
        [{"k": "base10", "a": 526, "op": "show"}, {"k": "pvchart", "digits": 526, "show": "hidden"}],
    ],
    "ido": [
        [{"k": "base10", "a": 125, "op": "show"}, {"k": "pvchart", "digits": 125, "show": "hidden"}],
        [{"k": "base10", "a": 421, "b": 3, "op": "+"}, {"k": "pvchart", "digits": 421, "show": "hidden"}, {"k": "numberline", "from": 421, "to": 424, "step": 1, "labels": [421, 424], "jumps": [[421, 424, "+3"]]}],
        [{"k": "base10", "a": 344, "b": 2, "op": "-"}, {"k": "pvchart", "digits": 344, "show": "hidden"}, {"k": "numberline", "from": 342, "to": 344, "step": 1, "labels": [342, 344], "jumps": [[344, 342, "−2"]]}],
    ],
    "wedo": [
        [{"k": "base10", "a": 532, "b": 2, "op": "-"}, {"k": "pvchart", "digits": 532, "show": "hidden"}, {"k": "numberline", "from": 530, "to": 532, "step": 1, "labels": [530, 532], "jumps": [[532, 530, "−2"]]}],
        [{"k": "pvchart", "digits": 475}, {"k": "numberline", "from": 470, "to": 480, "step": 1, "labels": "all", "marks": [475]}],
        [{"k": "column", "op": "+", "a": 243, "b": 5, "mode": "steps"}, {"k": "base10", "a": 243, "b": 5, "op": "+"}, {"k": "pvchart", "digits": 243}],
        [{"k": "pvchart", "digits": 645}, {"k": "numberline", "from": 640, "to": 650, "step": 1, "labels": "all", "marks": [645, 641]}],
    ],
    "youdo": [
        [{"k": "base10", "a": 352, "b": 4, "op": "+"}, {"k": "pvchart", "digits": 352, "show": "hidden"}, {"k": "numberline", "from": 352, "to": 356, "step": 1, "labels": [352, 356], "jumps": [[352, 356, "+4"]]}],
        [{"k": "base10", "a": 768, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 768, "show": "hidden"}, {"k": "numberline", "from": 765, "to": 768, "step": 1, "labels": [765, 768], "jumps": [[768, 765, "−3"]]}],
        [{"k": "column", "op": "-", "a": 589, "b": 6, "mode": "steps"}, {"k": "base10", "a": 589, "b": 6, "op": "-"}, {"k": "pvchart", "digits": 589}],
        [{"k": "base10", "a": 276, "op": "show"}, {"k": "pvchart", "digits": 276, "show": "hidden"}],
        [{"k": "pvchart", "digits": 486}, {"k": "numberline", "from": 480, "to": 490, "step": 1, "labels": "all", "marks": [486]}],
        [{"k": "base10", "a": 253, "op": "show"}, {"k": "pvchart", "digits": 253, "show": "hidden"}],
        [{"k": "base10", "a": 526, "op": "show"}, {"k": "pvchart", "digits": 526, "show": "hidden"}, {"k": "barmodel", "mode": "partwhole", "whole": 529, "parts": [526, 3], "unit": "books"}],
        [{"k": "base10", "a": 120, "op": "show"}, {"k": "pvchart", "digits": 120, "show": "hidden"}],
    ],
    "exit": [
        [{"k": "base10", "a": 632, "op": "show"}, {"k": "pvchart", "digits": 632, "show": "hidden"}],
        [{"k": "base10", "a": 461, "b": 1, "op": "-"}, {"k": "pvchart", "digits": 461, "show": "hidden"}, {"k": "numberline", "from": 460, "to": 461, "step": 1, "labels": [460, 461], "jumps": [[461, 460, "−1"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}),
        ({"k": "pvchart", "digits": 473, "show": "hidden"}, [{"k": "base10", "a": 473, "op": "show"}, {"k": "pvchart", "digits": 473, "show": "hidden"}]),
        ({"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}),
        ({"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "marks": [12]}, {"k": "numbertrack", "from": 12, "to": 19, "marker": 12, "hide": [17]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 34, "show": "hidden"}, {"k": "numberline", "from": 34, "to": 36, "step": 1, "labels": [34, 36], "jumps": [[34, 36, "+2"]]}),
        ({"k": "pvchart", "digits": 46, "show": "hidden"}, {"k": "numberline", "from": 43, "to": 46, "step": 1, "labels": [43, 46], "jumps": [[46, 43, "−3"]]}),
        ({"k": "pvchart", "digits": 526, "show": "hidden"}, [{"k": "base10", "a": 526, "op": "show"}, {"k": "pvchart", "digits": 526, "show": "hidden"}]),
    ],
    "ido": [
        ([{"k": "base10", "a": 125, "op": "show"}, {"k": "pvchart", "digits": 125}], {"k": "pvchart", "digits": 125, "show": "hidden"}),
        ({"k": "pvchart", "digits": 421, "show": "hidden"}, {"k": "numberline", "from": 421, "to": 424, "step": 1, "labels": [421, 424], "jumps": [[421, 424, "+3"]]}),
        ({"k": "pvchart", "digits": 344, "show": "hidden"}, {"k": "numberline", "from": 342, "to": 344, "step": 1, "labels": [342, 344], "jumps": [[344, 342, "−2"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 532, "b": 2, "op": "-"}, {"k": "pvchart", "digits": 532}], {"k": "pvchart", "digits": 532, "show": "hidden"}),
        ({"k": "numberline", "from": 470, "to": 480, "step": 1, "labels": "all", "marks": [475]}, {"k": "pvchart", "digits": 475}),
        ({"k": "pvchart", "digits": 243}, {"k": "column", "op": "+", "a": 243, "b": 5, "mode": "steps"}),
        ({"k": "pvchart", "digits": 645}, {"k": "numberline", "from": 640, "to": 650, "step": 1, "labels": "all", "marks": [645, 641]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 352, "show": "hidden"}, {"k": "numberline", "from": 352, "to": 356, "step": 1, "labels": [352, 356], "jumps": [[352, 356, "+4"]]}),
        ({"k": "pvchart", "digits": 768, "show": "hidden"}, {"k": "numberline", "from": 765, "to": 768, "step": 1, "labels": [765, 768], "jumps": [[768, 765, "−3"]]}),
        ([{"k": "base10", "a": 589, "b": 6, "op": "-"}, {"k": "pvchart", "digits": 589}], {"k": "column", "op": "-", "a": 589, "b": 6, "mode": "steps"}),
        ([{"k": "base10", "a": 276, "op": "show"}, {"k": "pvchart", "digits": 276}], {"k": "pvchart", "digits": 276, "show": "hidden"}),
        ({"k": "numberline", "from": 480, "to": 490, "step": 1, "labels": "all", "marks": [486]}, {"k": "pvchart", "digits": 486}),
        ([{"k": "base10", "a": 253, "op": "show"}, {"k": "pvchart", "digits": 253}], {"k": "pvchart", "digits": 253, "show": "hidden"}),
        ({"k": "pvchart", "digits": 526, "show": "hidden"}, {"k": "barmodel", "mode": "partwhole", "whole": 529, "parts": [526, 3], "unit": "books"}),
        ({"k": "pvchart", "digits": 120, "show": "hidden"}, [{"k": "base10", "a": 120, "op": "show"}, {"k": "pvchart", "digits": 120, "show": "hidden"}]),
    ],
    "exit": [
        ([{"k": "base10", "a": 632, "op": "show"}, {"k": "pvchart", "digits": 632}], {"k": "pvchart", "digits": 632, "show": "hidden"}),
        ([{"k": "base10", "a": 461, "b": 1, "op": "-"}, {"k": "pvchart", "digits": 461}], {"k": "pvchart", "digits": 461, "show": "hidden"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 400 + 70 + 3 with your number cards.', choices=[472, 473, 474], answer=473, correct_when='Shows 473 (number cards, arrow cards or base ten): 473', tool={'k': 'pvchart', 'digits': 473, 'show': 'hidden'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['30 dirhams', '40 dirhams', '50 dirhams'], answer='40 dirhams', correct_when='Points to or taps 40 dirhams: 40 dirhams', tool={'k': 'coins', 'coins': [25, 10, 5]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [12]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 2 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'base10', 'a': 34, 'b': 2, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 − 3 with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'base10', 'a': 46, 'b': 3, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[525, 526, 527], answer=526, correct_when='Shows 526 (number cards, arrow cards or base ten): 526', tool={'k': 'base10', 'a': 526, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 125 + 2 with your number cards.', choices=[126, 127, 128], answer=127, correct_when='Shows 127 (number cards, arrow cards or base ten): 27 · 127', tool={'k': 'base10', 'a': 125, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 421 + 3 with your number cards.', choices=[423, 424, 425], answer=424, correct_when='Shows 424 (number cards, arrow cards or base ten): 424 · the ones column changes', tool={'k': 'base10', 'a': 421, 'b': 3, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 344 − 2 with your number cards.', choices=[341, 342, 343], answer=342, correct_when='Shows 342 (number cards, arrow cards or base ten): 342 · the ones column changes', tool={'k': 'base10', 'a': 344, 'b': 2, 'op': '-'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False · 532 − 2 = 530 (0 ones still fills the ones column)', tool={'k': 'base10', 'a': 532, 'b': 2, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[478, 479, 480], answer=479, correct_when='Shows 479 (number cards, arrow cards or base ten): 479', tool={'k': 'pvchart', 'digits': 475}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[247, 248, 249], answer=248, correct_when='Shows 248 (number cards, arrow cards or base ten): 248', tool={'k': 'base10', 'a': 243, 'b': 5, 'op': '+'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 and ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 4 · 5', tool={'k': 'pvchart', 'digits': 645}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 352 + 4 with your number cards.', choices=[355, 356, 357], answer=356, correct_when='Shows 356 (number cards, arrow cards or base ten): 356', tool={'k': 'base10', 'a': 352, 'b': 4, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 768 − 3 with your number cards.', choices=[764, 765, 766], answer=765, correct_when='Shows 765 (number cards, arrow cards or base ten): 765', tool={'k': 'base10', 'a': 768, 'b': 3, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[582, 583, 584], answer=583, correct_when='Shows 583 (number cards, arrow cards or base ten): 583', tool={'k': 'base10', 'a': 589, 'b': 6, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 276 + 3 with your number cards.', choices=[278, 279, 280], answer=279, correct_when='Shows 279 (number cards, arrow cards or base ten): 279 · 310 · 628', tool={'k': 'base10', 'a': 276, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[480, 481, 482], answer=481, correct_when='Shows 481 (number cards, arrow cards or base ten): 481', tool={'k': 'pvchart', 'digits': 486}),
        dict(mode='tap', card='word', prompt='Point to all the number sentences that are true.', choices=['253 + 3 = 256', '253 + 3 = 283', '647 − 4 = 643', '532 − 2 = 53'], answers=['253 + 3 = 256', '647 − 4 = 643'], correct_when='Points to a) and c)', tool={'k': 'base10', 'a': 253, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 526 + 3 with your number cards.', choices=[528, 529, 530], answer=529, correct_when='Shows 529 (number cards, arrow cards or base ten): 529 · 529 − 2 = 527 books', tool={'k': 'base10', 'a': 526, 'op': 'show'}),
        dict(mode='hold_up', card='word', prompt='Show the card: odd or even?', choices=['odd', 'even'], answer='even', correct_when='Shows even: even · it ends in 0, because 0 + 5 = 5', tool={'k': 'base10', 'a': 120, 'op': 'show'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 632 + 4 with your number cards.', choices=[635, 636, 637], answer=636, correct_when='Shows 636 (number cards, arrow cards or base ten): 636 · 852', tool={'k': 'base10', 'a': 632, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[46, 460, 406], answer=460, correct_when='Points to or taps 460: b) 460', tool={'k': 'base10', 'a': 461, 'b': 1, 'op': '-'}),
    ],
})
