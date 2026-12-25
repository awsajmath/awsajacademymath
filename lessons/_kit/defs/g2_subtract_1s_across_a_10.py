"""Grade 2 · Subtract 1s across a 10 (G2 W05).
Sources: WRM Year 3 Autumn Block 2 (Addition and subtraction) Step 8 teaching slides and its Guide D teaching guide
(Curriculum Hub). Subtract ones when there are not enough ones: jump back to the previous multiple of 10 first, then
subtract the rest. Models: ten frames (take the ones, then take from a ten), a number line with 2 jumps back, a
part-whole split. First ask: “Do the ones run out?” Simplified for Grade 2 (SPED / ELL). Test formats practised:
4-option multiple choice, "circle all that apply", True / False, "Explain". Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, wq, Wm, calc, mc, tf_rows, nlj, tframes,
                        yes_no, lines, NL_T, PW_T, TF_T)

WARM4 = [
    calc("10 − 3 =", "7", "Number bonds to 10", "fluency"),
    calc("76 − 4 =", "72", "Subtract 1s", "last week"),
    Wm(big("520 = 500 + {B}"), "20", "520 = 500 + ___", "Place value", "last month"),
    Wm(big("50 dh − 20 dh = {B} dh"), "30 dh", "50 dh − 20 dh = ___ dh", "Money", "last term"),
]


def J(a, n, lab=True, boxes=False, w=640, fs=28):
    """a number line for a − n: jump back to the previous 10, then the rest."""
    t = a // 10 * 10
    j = [(a, t, f"−{a - t}" if lab else None), (t, a - n, f"−{t - a + n}" if lab else None)]
    return nlj(a - n, a, j, boxes={t, a - n} if boxes else (), w=w, fs=fs)


L = dict(
    id="G2_Subtract_1s_across_a_10", warm_h=30, check_h=46,
    tools=["numberline", "tenframe", "partwhole", "bundles", "pvchart"],
    grade="Grade 2",
    title="Subtract 1s across a 10",
    ican="I can subtract ones that cross a ten. I jump back to the 10 first.",
    ccss="2.NBT.B.5",
    wrm="WRM Year 3 · Autumn Block 2 · Step 8",
    prereq=[
        dict(q=big("36 − {B} = 30"), a="6", slide="36 − ___ = 30"),
        dict(q=big("8 = 5 + {B}"), a="3", slide="8 = 5 + ___"),
        calc("50 − 3 =", "47", "Subtract", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("multiple of 10", "10, 20, 30, 40 ..."),
               ("number line", "a line with numbers in order")],
        svg=J(245, 8),
        rule="Do the ones run out? Then jump back to the 10 first. Then subtract the rest.",
        stem="I subtract ___ to get to ___. Then I subtract ___ more.",
    ),
    ido=[
        dict(prompt="32 − 5. The ones run out. Take from a ten.", svg=tframes(3, 2, 5), work=frs("32 − 2 = {B}", "30 − 3 = {B}"),
             a="30; 27", notes="Cross out the 2 ones: 30. 3 more come from a ten: 27."),
        dict(prompt="Subtract with 2 jumps: 245 − 8.", svg=J(245, 8, w=440, fs=34), work=frs("8 = 5 + 3", "245 − 8 = {B}"),
             a="237", notes="245 back to 240 is 5. 8 is 5 and 3. 240 − 3 = 237."),
    ],
    wedo=[
        dict(prompt="43 − 7. Take the ones first.", svg=tframes(4, 3, 7, per=3), work=frs("43 − 3 = {B}", "40 − 4 = {B}"), a="40; 36"),
        dict(prompt="Complete the jumps: 341 − 5.", svg=J(341, 5, lab=False, boxes=True), work=fr("341 − 5 = {B}"),
             a="−1 to 340, −4 to 336. 336."),
        dict(prompt="Circle all that cross a 10.", work=mc(["95 − 8", "613 − 5", "238 − 7", "452 − 6"]),
             a="a), b) and d). 238 − 7 = 231 stays in the same ten."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=J(63, 5, w=440, fs=34), work=fr("63 − 5 = {B}"), a="58"),
        dict(stars=1, prompt="24 − 6. Take the ones first.", svg=tframes(2, 4, 6), work=frs("24 − 4 = {B}", "20 − 2 = {B}"), a="20; 18"),
        dict(stars=1, prompt="Complete the jumps.", svg=J(371, 4, lab=False), work=fr("371 − 4 = {B}"), a="−1, −3. 367."),
        dict(stars=2, prompt="Complete the jumps: 526 − 9.", svg=J(526, 9, lab=False, boxes=True), work=fr("526 − 9 = {B}"),
             a="−6 to 520, −3 to 517. 517."),
        dict(stars=2, prompt="254 − 7 = ? Circle the answer.", work=mc(["253", "247", "251", "261"]), a="b) 247"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("561 − 3 = 558", "238 − 7 = 221"), a="True. False: 238 − 7 = 231."),
        dict(stars=3, prompt="Omar has 72 dh. He buys a pen for 5 dh. Then he buys a ruler for 4 dh. How much money is left?",
             work=frs("72 − 5 = {B}", "{B} − 4 = {B}") + big("{B} dh"), a="67; 67 − 4 = 63. 63 dh.", multistep=True),
        dict(stars=3, prompt="Ali says: “95 − 8 = 93.” Explain why Ali is wrong.",
             work=frs("95 − 5 = {B}", "90 − 3 = {B}") + lines(1), a="90; 87. Ali did 8 − 5. 95 − 8 = 87.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 2 jumps: 452 − 6.", svg=J(452, 6, lab=False, boxes=True), work=fr("452 − 6 = {B}"),
             a="−2 to 450, −4 to 446. 446."),
        dict(wide=True, prompt="Does 561 − 3 cross a 10? Circle Yes or No.", work=yes_no() + fr("561 − 3 = {B}"),
             a="Yes: there is only 1 one. 561 − 1 = 560, 560 − 2 = 558."),
    ],
)
L["student_intro"] = "In this lesson we will subtract ones that cross a ten. We jump back to the 10 first."
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 8 · Subtract 1s across a 10"
L["guide_url"] = "https://drive.google.com/file/d/1Gi59DZCIHE7CBlhIwRdNWI3CH1tJcqpq/view"
L["guide"] = guide(
    one="When the ones run out, jump back to the previous multiple of 10 first, then subtract the rest: “I subtract ___ to get to ___. Then I subtract ___ more.”",
    dnm="First ask “Do the ones run out?” (435 − 4 stays in the same ten; 431 − 6 crosses). The ten just before 245 is 240.",
    model="Ten frames (cross out the ones, then from a full ten), then a number line with 2 jumps back and a part-whole split.",
    avoid="Counting back in 1s on fingers; taking the small digit from the big one (95 − 8 = 93); the column method (not yet).",
    strands=["number bonds to 10 (fluency)", "subtract 1s (last week)", "place value (last month)", "money (last term)"],
    checks=["36 − 6 = 30.", "8 = 5 + 3.", "50 − 3 = 47."],
    gate="if a student cannot find the ten just before (36 − ___ = 30), run the instructional assistant pre-teach first with ten frames.",
    vocab=[("partition", "split a number into parts"), ("multiple of 10", "10, 20, 30, 40 ..."), ("number line", "a line with numbers in order")],
    words=["“Do the ones run out?”", "“What is the ten just before?”", "“How much more do we subtract?”"],
    routine="Check the ones → find the ten before → split the ones → jump back to the 10 → jump the rest.",
    route=["Ten frames: 32 − 5. Take 2 ones: 30. Take 3 from a ten: 27.", "Number line: 245 − 8 = 245 − 5 − 3 = 237.",
           "Which subtractions cross a ten? Check the ones first.", "Same tens? Only when the ones do not run out."],
    ido_watch=["<b>Counts back in 1s:</b> “Jump to the ten in one go. How far is it?”", "<b>Splits 8 into 4 and 4 for 245:</b> “How far from 245 to 240? Then the rest.”"],
    talk="Partner A says: “I subtract 3 to get to 40.” Partner B says: “Then I subtract 4 more.” Swap.",
    wedo_watch=["<b>Circles 238 − 7:</b> “8 ones. Do 7 ones run out?”", "<b>Writes 346:</b> “We go back, not forward. Is the answer less?”"],
    stuck="Go back to ten frames: cross out the ones, then cross out from the full frame.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and number lines on the tables.",
    skip="Protect: the 2-jump number lines (★ and ★★). Leave the Explain problem until the jumps are secure.",
    exits=["446. Shows: jumps back to 450, then the rest.", "Yes, 558. Shows: checks if the ones run out."],
    show="True or false: “All of these cross a 10: 95 − 8, 613 − 5, 238 − 7.” (False: 238 − 7 = 231.)",
    stems="“I subtract ___ to get to ___. Then I subtract ___ more.” “The ones run out, so ___.” “The ten just before ___ is ___.”",
    support="Ten frames and counters, base 10, a blank number line, a part-whole mat.",
)
finish_warm(L, WARM4, "Ten frames for box 1; base 10 for box 2; a place value chart for box 3; coins and notes for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, multiple of 10, number line.",
                      point="When the ones run out we must use a ten. Jumping back to the multiple of 10 uses up the ones; the rest comes from the ten.",
                      ell="Point to 240: “240 is a multiple of 10.” Split 8 cubes into 5 and 3: “break apart”. Choral, partner, alone.",
                      student="“I subtract 5 to get to 240. Then I subtract 3 more.”",
                      tier2="Ten frames: cross out the ones first, then from the full frame. Then the number line.",
                      watch="Students who take 5 from 8 (95 − 8 = 93). Response: “Can we take 8 ones from 5 ones?”")

attach(L, {
    "prereq": [
        N("In this problem we find the ten just before.", "36 is 6 more than 30, so 36 − 6 = 30.", ["Look at the ones: 6.", "Take them all away.", "Write 6."],
          "Frame: “36 − ___ = 30.”", "Ten frames: 3 full frames and 6 more.", "Writing 3. Response: “Take away all the ones.”", tools=[TF_T(10, 6)]),
        N("In this problem we break apart 8.", "8 is 5 and 3: the parts make the whole.", ["Start at 5.", "Count on to 8: 3.", "Write 3."],
          "Frame: “8 is 5 and ___.”", "8 cubes; break off 5.", "Writing 13. Response: “The parts make 8.”", tools=[PW_T(8, [5, "?"])]),
        N("In this problem we subtract from a ten.", "50 − 3: take 3 from a ten, 7 is left: 47.", ["10 − 3 = 7.", "4 tens are left.", "47."],
          "Frame: “50 − 3 = ___.”", "5 full ten frames; cross out 3.", "Writing 53. Response: “Subtract makes it less.”",
          stuck="Gate: if bonds to 10 are not secure, run the instructional assistant pre-teach.", tools=[NL_T(45, 50, 1)]),
    ],
    "ido": [
        N("In this problem we take from a ten.", "There are only 2 ones, so the ones run out. We take the 2 ones (30), then 3 more from a ten (27).",
          ["Cross out the 2 ones: 30.", "5 = 2 + 3.", "Cross out 3 from a full ten.", "30 − 3 = 27."],
          "Point to the empty ones frame. Frame: “The ones run out.”", "Real ten frames and counters.",
          "Writing 33 (5 − 2 = 3). Response: “Can we take 5 ones from 2 ones?”", say="“Do the ones run out?”", tools=[TF_T(10, 2)]),
        N("In this problem we subtract with 2 jumps.", "245 is 5 more than 240, so 8 splits into 5 and 3. The first jump uses all the ones.",
          ["Find the ten just before: 240.", "245 to 240 is 5.", "8 = 5 + 3.", "240 − 3 = 237."],
          "Frame: “I subtract 5 to get to 240. Then I subtract 3 more.”", "Number line with every number shown. Point and jump back.",
          "Splitting 8 into 4 and 4. Response: “How far from 245 to 240?”", say="“What is the ten just before?”",
          tools=[NL_T(237, 245, 1, jumps=[[245, 240, "−5"], [240, 237, "−3"]])]),
    ],
    "wedo": [
        N("In this problem we subtract 7 from 43.", "Only 3 ones, so take the 3 (40), then 4 more from a ten: 36.", ["43 − 3 = 40.", "7 = 3 + 4.", "40 − 4 = 36."],
          "Partners say the 2 steps.", "Ten frames.", "Writing 44 (7 − 3). Response: “Can we take 7 ones from 3 ones?”", tools=[TF_T(10, 3)]),
        N("In this problem we complete the jumps.", "341 is 1 more than 340, so 5 splits into 1 and 4: 336.", ["Ten before: 340.", "Jump 1: −1.", "Jump 2: −4.", "End: 336."],
          "Frame: “I subtract 1 to get to 340.”", "Label every tick mark together.", "Writing 346. Response: “Subtract: go back.”",
          tools=[NL_T(336, 341, 1, jumps=[[341, 340, "−1"], [340, 336, "−4"]])]),
        N("In this problem we circle all that cross a 10.", "The ones run out when there are fewer ones than we take: 5 < 8, 3 < 5, 2 < 6. 238 − 7 has 8 ones, enough.",
          ["Look at the ones digit.", "Is it less than the number we take?", "Circle a), b) and d)."], "Frame: “The ones run out because ___.”",
          "Ten frame for the ones.", "Circling 238 − 7. Response: “8 ones. Do 7 ones run out?”", tools=[TF_T(8)]),
    ],
    "youdo": [
        N("In this problem we read 2 jumps.", "63 − 3 = 60, then 2 more: 58.", ["Read jump 1: −3 to 60.", "Read jump 2: −2.", "Write 58."],
          "Frame: “I subtract 3 to get to 60.”", "Point to each jump.", "Writing 68. Response: “Subtract: the answer is less.”",
          tell="“Look where the jumps stop.”", tools=[NL_T(58, 63, 1)]),
        N("In this problem we take from a ten.", "4 ones run out, so take 4 (20), then 2 from a ten: 18.", ["24 − 4 = 20.", "6 = 4 + 2.", "20 − 2 = 18."],
          "Frame: “24 − 4 = 20.”", "Ten frames.", "Writing 22 (6 − 4). Response: “Can we take 6 from 4?”", tell="“Take the ones first.”", tools=[TF_T(10, 4)]),
        N("In this problem we write the jumps.", "371 is 1 more than 370, so 4 is 1 and 3: 367.", ["Ten before: 370.", "−1.", "4 = 1 + 3.", "370 − 3 = 367."],
          "Frame: “I subtract 1 to get to 370.”", "Count the tick marks back to 370.", "Writing −4 on jump 1. Response: “Stop at 370.”",
          tell="“The first jump stops at a 10.”", tools=[NL_T(367, 371, 1)]),
        N("In this problem we write the jumps and the numbers.", "526 is 6 more than 520, so 9 is 6 and 3: 517.", ["Write 520.", "−6.", "−3.", "Write 517."],
          "Frame: “I subtract 6 to get to 520. Then I subtract 3 more.”", "Number line with every tick mark labeled.", "Writing 500. Response: “The ten just before 526 is 520.”",
          tell="“The ten just before 526 is 520.”", tools=[NL_T(517, 526, 1)]),
        N("In this problem we choose the answer.", "254 − 4 = 250, then 3 more: 247.", ["254 − 4 = 250.", "250 − 3 = 247.", "Circle b)."],
          "Frame: “254 − 7 = ___.”", "Number line.", "Circling 253 (7 − 4). Response: “Do the ones run out?”", tell="“Check the tens digit.”",
          tools=[NL_T(247, 254, 1)]),
        N("In this problem we check 2 facts.", "561 − 1 = 560, − 2 = 558: true. 238 − 7 does not cross: 231, so 221 is false.",
          ["Check the first: 558.", "Check the second: 231.", "Circle True, then False."], "Frame: “It is true because ___.”",
          "Number line.", "Circling True for 221. Response: “Do 7 ones run out from 8 ones?”", tell="“Work it out before you circle.”", tools=[NL_T(555, 561, 1)]),
        N("In this problem we take away 2 amounts.", "72 − 5 crosses 70: 67. 67 − 4 does not: 63.", ["72 − 2 = 70, − 3 = 67.", "67 − 4 = 63.", "63 dh."],
          "Pre-teach “buys” and “left”. Frame: “He has ___ dh left.”", "Coins: 72 dh as 50 dh, 10 dh, 10 dh, 1 dh, 1 dh.",
          "Taking only 5. Response: “He buys 2 things.”", tell="“Do 1 step at a time.”", reveals="Subtracts across a ten in a story. Skip if overloaded.",
          tools=[{"k": "coins", "coins": [50, 10, 10, 1, 1]}]),
        N("In this problem we explain Ali's mistake.", "Ali took 5 from 8. But 5 ones cannot give 8 ones: jump to 90, then 3 more: 87.",
          ["95 − 5 = 90.", "90 − 3 = 87.", "Ali did 8 − 5 in the ones."], "Frame: “Ali is wrong because ___.”", "Ten frames: 9 tens and 5.",
          "Agreeing with Ali. Response: “Can we take 8 ones from 5 ones?”", tell="“Check if the ones run out.”",
          reveals="Knows the ones run out. Skip if overloaded.", tools=[NL_T(85, 95, 1)]),
    ],
    "exit": [
        N("In this problem we subtract with 2 jumps.", "452 is 2 more than 450, so 6 = 2 + 4: 446.", ["Find 450.", "−2, −4."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 454 or 456. Note it.", reveals="Breaks apart and bridges back through the ten."),
        N("In this problem we decide if it crosses a 10.", "561 has 1 one, and we take 3, so the ones run out: 558.", ["Check the ones."], "Read the question aloud.",
          "Read aloud.", "Circling No. Note it.", reveals="Checks if the ones run out."),
    ],
})

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _x(a, n):
    """support card: a − n, crossing the ten below a"""
    o = a % 10
    t = a - o
    big = a >= 100
    nl = {"k": "numberline", "from": a - n, "to": a, "step": 1, "labels": "all", "jumps": [[a, t, f"−{o}"], [t, a - n, f"−{n - o}"]]}
    return _S([f"Build {a} with base 10: " + (f"{a // 100} flats, " if big else "") + f"{a % 100 // 10} rods, {o} cubes.", f"Take away the {o} cubes: {t}.",
               f"Swap 1 rod for 10 cubes. Take away {n - o} more: {a - n}."],
              [f"Draw a number line from {a - n} to {a}.", f"Jump back {o} to {t}, then {n - o} more.", f"{n} = {o} + {n - o}."],
              f"“The ones run out at {t}. The rest comes from a ten.”", nl,
              {"k": "tenframe", "count": 10, "frames": 2, "count2": o} if not big else {"k": "pvchart", "digits": a})


_sup(L, {
    "prereq": [_S(["Build 36: 3 rods, 6 cubes.", "Take away all the cubes: 30. How many did you take?"], ["Draw 3 sticks and 6 dots. Cross out the dots."], "“Take away all the ones to reach the ten.”",
                  {"k": "tenframe", "count": 10, "frames": 2, "count2": 6}),
               _S(["Make a tower of 8 cubes.", "Break off 5. How many are left?"], ["Draw a part-whole model: 8, 5 and ?."], "“8 is 5 and 3.”", PW_T(8, [5, "?"])),
               _S(["Make 50 with 5 rods.", "Swap 1 rod for 10 cubes. Take away 3."], ["Draw a number line from 45 to 50. Jump back 3."], "“We take the 3 from a ten: 47.”",
                  {"k": "numberline", "from": 45, "to": 50, "step": 1, "labels": "all", "jumps": [[50, 47, "−3"]]})],
    "ido": [_x(32, 5), _x(245, 8)],
    "wedo": [_x(43, 7), _x(341, 5),
             _S(["Build the ones of each with cubes: 5, 3, 8, 2.", "Try to take away 8, 5, 7, 6 cubes. Not enough? Then it crosses a 10."],
                ["Write the ones digit and the number we take.", "Ring the ones that are less."], "“The ones run out when there are fewer ones than we take.”",
                {"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 2})],
    "youdo": [_x(63, 5), _x(24, 6), _x(371, 4), _x(526, 9), _x(254, 7),
              _S(["Build 561 and 238 with base 10.", "Take 3 from 561: the ones run out. Take 7 from 238: the ones do not run out."], ["Draw a number line for each. Jump back."],
                 "“Work it out, then decide true or false.”", {"k": "numberline", "from": 555, "to": 561, "step": 1, "labels": "all", "jumps": [[561, 560, "−1"], [560, 558, "−2"]]},
                 {"k": "numberline", "from": 230, "to": 238, "step": 1, "labels": "all", "jumps": [[238, 231, "−7"]]}),
              _S(["Make 72 dh: 50 dh, 10 dh, 10 dh, 1 dh, 1 dh.", "Pay 5 dh: swap a 10 dh for smaller coins. 67 dh left.", "Pay 4 dh: 63 dh left."],
                 ["Draw a number line from 60 to 72.", "Jump back 2 to 70, 3 to 67, then 4 to 63."], "“Do 1 step at a time.”",
                 {"k": "coins", "coins": [50, 10, 10, 1, 1]}, {"k": "numberline", "from": 60, "to": 72, "step": 1, "labels": "all", "jumps": [[72, 70, "−2"], [70, 67, "−3"], [67, 63, "−4"]]}),
              _x(95, 8)],
    "exit": [_x(452, 6), _x(561, 3)],
})

L["warm4_guides"] = [
    gd(intro="We take 3 from 10.", steps=["Show 10 on a ten frame.", "Take away 3.", "7 are left."],
       point="10 is 7 and 3, so 10 take away 3 is 7.", ell="Frame: “10 take away 3 is ___.”", tier2="Use a full ten frame.",
       watch="Writing 13. Response: “Take away makes it less.”", tools=[{"k": "tenframe", "count": 10}],
       support=_S(["Fill a ten frame. Take 3 counters off.", "Count what is left."], ["Draw 10 dots. Cross out 3."], "“10 is 7 and 3.”", {"k": "tenframe", "count": 7})),
    gd(intro="We subtract 4 from 76.", steps=["Ones: 6 − 4 = 2.", "The tens stay 7.", "Write 72."],
       point="There are enough ones, so only the ones digit changes.", ell="Frame: “76 take away 4 is ___.”", tier2="Build 76 with rods and cubes.",
       watch="Writing 36 (took 4 tens). Response: “4 ones, not 4 tens.”", tools=[{"k": "numberline", "from": 70, "to": 76, "step": 1, "labels": "all", "jumps": [[76, 72, "−4"]]}],
       support=_S(["Build 76: 7 rods, 6 cubes.", "Take away 4 cubes."], ["Draw 7 sticks and 6 dots. Cross out 4 dots."], "“The ones do not run out: 72.”", {"k": "bundles", "tens": 7, "ones": 6})),
    gd(intro="We split 520.", steps=["520 is 5 hundreds and 2 tens.", "5 hundreds is 500. 2 tens is 20.", "Write 20."],
       point="Each digit has a value by its place, so 520 is 500 and 20.", ell="Frame: “520 is 500 and ___.”", tier2="Build 520 with base 10.",
       watch="Writing 2. Response: “2 tens is 20.”", tools=[{"k": "pvchart", "digits": 520}],
       support=_S(["Build 520: 5 flats, 2 rods.", "Move the flats away: what is left?"], ["Draw a part-whole: 520, 500 and ?."], "“5 hundreds and 2 tens: 500 and 20.”",
                  {"k": "partwhole", "whole": 520, "parts": [500, "?"]})),
    gd(intro="We subtract money.", steps=["50 dh is 5 tens.", "Take away 2 tens.", "3 tens: 30 dh."],
       point="Subtracting tens is like subtracting ones: 5 tens − 2 tens = 3 tens.", ell="Frame: “50 dh take away 20 dh is ___ dh.”", tier2="Use five 10 dh coins.",
       watch="Writing 70 (added). Response: “Take away.”", tools=[{"k": "coins", "coins": [10, 10, 10, 10, 10]}],
       support=_S(["Lay five 10 dh coins. Take away 2.", "Count what is left in 10s."], ["Draw 5 coins. Cross out 2."], "“5 tens take away 2 tens is 3 tens.”", {"k": "coins", "coins": [10, 10, 10]})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line back to the 10 first, then ten frames, then base-ten blocks.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "numberline", "from": 70, "to": 76, "step": 1, "labels": "all", "jumps": [[76, 72, "−4"]]}, {"k": "bundles", "tens": 7, "ones": 6}, {"k": "base10", "a": 76, "b": 4, "op": "-"}],
        [{"k": "pvchart", "digits": 520}, {"k": "partwhole", "whole": 520, "parts": [500, "?"]}, {"k": "base10", "a": 520, "op": "show"}],
        [{"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "numberline", "from": 10, "to": 50, "step": 5, "labels": [10, 20, 30, 40, 50], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10, "count2": 6}, {"k": "partwhole", "whole": 16, "parts": [10, 6]}],
        [{"k": "partwhole", "whole": 8, "parts": [5, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, "?"]}],
        [{"k": "numberline", "from": 45, "to": 50, "step": 1}, {"k": "base10", "a": 50, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 50}],
    ],
    "ido": [
        [{"k": "numberline", "from": 27, "to": 32, "step": 1, "labels": "all", "jumps": [[32, 30, "−2"], [30, 27, "−3"]]}, {"k": "tenframe", "count": 10, "count2": 2}, {"k": "base10", "a": 32, "b": 5, "op": "-"}],
        [{"k": "numberline", "from": 237, "to": 245, "step": 1, "jumps": [[245, 240, "−5"], [240, 237, "−3"]]}, {"k": "base10", "a": 245, "b": 8, "op": "-"}, {"k": "pvchart", "digits": 245}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 36, "to": 43, "step": 1, "labels": "all", "jumps": [[43, 40, "−3"], [40, 36, "−4"]]}, {"k": "tenframe", "count": 10, "count2": 3}, {"k": "base10", "a": 43, "b": 7, "op": "-"}],
        [{"k": "numberline", "from": 336, "to": 341, "step": 1, "jumps": [[341, 340, "−1"], [340, 336, "−4"]]}, {"k": "base10", "a": 341, "b": 5, "op": "-"}, {"k": "pvchart", "digits": 341}],
        [{"k": "tenframe", "count": 8}, {"k": "rekenrek", "beads": 20, "show": 8}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 58, "to": 63, "step": 1}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "base10", "a": 63, "b": 5, "op": "-"}],
        [{"k": "numberline", "from": 18, "to": 24, "step": 1, "labels": "all", "jumps": [[24, 20, "−4"], [20, 18, "−2"]]}, {"k": "tenframe", "count": 10, "count2": 4}, {"k": "base10", "a": 24, "b": 6, "op": "-"}],
        [{"k": "numberline", "from": 367, "to": 371, "step": 1}, {"k": "base10", "a": 371, "b": 4, "op": "-"}, {"k": "pvchart", "digits": 371}],
        [{"k": "numberline", "from": 517, "to": 526, "step": 1}, {"k": "base10", "a": 526, "b": 9, "op": "-"}, {"k": "pvchart", "digits": 526}],
        [{"k": "numberline", "from": 247, "to": 254, "step": 1}, {"k": "base10", "a": 254, "b": 7, "op": "-"}, {"k": "pvchart", "digits": 254}],
        [{"k": "numberline", "from": 555, "to": 561, "step": 1}, {"k": "base10", "a": 561, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 561}],
        [{"k": "coins", "coins": [50, 10, 10, 1, 1]}, {"k": "numberline", "from": 60, "to": 72, "step": 1, "labels": "all", "jumps": [[72, 70, "−2"], [70, 67, "−3"], [67, 63, "−4"]]}, {"k": "base10", "a": 72, "b": 9, "op": "-"}],
        [{"k": "numberline", "from": 85, "to": 95, "step": 1}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "base10", "a": 95, "b": 8, "op": "-"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 446, "to": 452, "step": 1, "labels": "all", "jumps": [[452, 450, "−2"], [450, 446, "−4"]]}, {"k": "base10", "a": 452, "b": 6, "op": "-"}, {"k": "pvchart", "digits": 452}],
        [{"k": "numberline", "from": 558, "to": 561, "step": 1, "labels": "all", "jumps": [[561, 560, "−1"], [560, 558, "−2"]]}, {"k": "base10", "a": 561, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 561}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}),
        ([{"k": "base10", "a": 76, "b": 4, "op": "-"}, {"k": "pvchart", "digits": 76}], {"k": "bundles", "tens": 7, "ones": 6}),
        ([{"k": "base10", "a": 520, "op": "show"}, {"k": "pvchart", "digits": 520}], {"k": "partwhole", "whole": 520, "parts": [500, "?"]}),
        ({"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "numberline", "from": 10, "to": 50, "step": 5, "labels": [10, 20, 30, 40, 50], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "partwhole", "whole": 16, "parts": [10, 6]}),
        ({"k": "cube", "towers": [8, 5]}, {"k": "partwhole", "whole": 8, "parts": [5, "?"]}),
        ([{"k": "base10", "a": 50, "b": 3, "op": "-"}, {"k": "bundles", "tens": 5, "ones": 0}], {"k": "numberline", "from": 45, "to": 50, "step": 1}),
    ],
    "ido": [
        ([{"k": "base10", "a": 32, "b": 5, "op": "-"}, {"k": "bundles", "tens": 3, "ones": 2}], {"k": "numberline", "from": 27, "to": 32, "step": 1, "labels": "all", "jumps": [[32, 30, "−2"], [30, 27, "−3"]]}),
        ([{"k": "base10", "a": 245, "b": 8, "op": "-"}, {"k": "pvchart", "digits": 245}], {"k": "numberline", "from": 237, "to": 245, "step": 1, "jumps": [[245, 240, "−5"], [240, 237, "−3"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 43, "b": 7, "op": "-"}, {"k": "bundles", "tens": 4, "ones": 3}], {"k": "numberline", "from": 36, "to": 43, "step": 1, "labels": "all", "jumps": [[43, 40, "−3"], [40, 36, "−4"]]}),
        ([{"k": "base10", "a": 341, "b": 5, "op": "-"}, {"k": "pvchart", "digits": 341}], {"k": "numberline", "from": 336, "to": 341, "step": 1, "jumps": [[341, 340, "−1"], [340, 336, "−4"]]}),
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 8}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 63, "b": 5, "op": "-"}, {"k": "bundles", "tens": 6, "ones": 3}], {"k": "numberline", "from": 58, "to": 63, "step": 1}),
        ([{"k": "base10", "a": 24, "b": 6, "op": "-"}, {"k": "bundles", "tens": 2, "ones": 4}], {"k": "numberline", "from": 18, "to": 24, "step": 1, "labels": "all", "jumps": [[24, 20, "−4"], [20, 18, "−2"]]}),
        ([{"k": "base10", "a": 371, "b": 4, "op": "-"}, {"k": "pvchart", "digits": 371}], {"k": "numberline", "from": 367, "to": 371, "step": 1}),
        ([{"k": "base10", "a": 526, "b": 9, "op": "-"}, {"k": "pvchart", "digits": 526}], {"k": "numberline", "from": 517, "to": 526, "step": 1}),
        ([{"k": "base10", "a": 254, "b": 7, "op": "-"}, {"k": "pvchart", "digits": 254}], {"k": "numberline", "from": 247, "to": 254, "step": 1}),
        ([{"k": "base10", "a": 561, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 561}], {"k": "numberline", "from": 555, "to": 561, "step": 1}),
        ([{"k": "base10", "a": 72, "b": 9, "op": "-"}, {"k": "bundles", "tens": 7, "ones": 2}], {"k": "numberline", "from": 60, "to": 72, "step": 1, "labels": "all", "jumps": [[72, 70, "−2"], [70, 67, "−3"], [67, 63, "−4"]]}),
        ([{"k": "base10", "a": 95, "b": 8, "op": "-"}, {"k": "bundles", "tens": 9, "ones": 5}], {"k": "numberline", "from": 85, "to": 95, "step": 1}),
    ],
    "exit": [
        ([{"k": "base10", "a": 452, "b": 6, "op": "-"}, {"k": "pvchart", "digits": 452}], {"k": "numberline", "from": 446, "to": 452, "step": 1, "labels": "all", "jumps": [[452, 450, "−2"], [450, 446, "−4"]]}),
        ([{"k": "base10", "a": 561, "b": 3, "op": "-"}, {"k": "pvchart", "digits": 561}], {"k": "numberline", "from": 558, "to": 561, "step": 1, "labels": "all", "jumps": [[561, 560, "−1"], [560, 558, "−2"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 3 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 76 − 4 with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 72', tool={'k': 'numberline', 'from': 70, 'to': 76, 'step': 1, 'labels': 'all', 'jumps': [[76, 72, '−4']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'pvchart', 'digits': 520}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 8, 'parts': [5, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 3 with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 47', tool={'k': 'numberline', 'from': 45, 'to': 50, 'step': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 32 − 2 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30; 27', tool={'k': 'numberline', 'from': 27, 'to': 32, 'step': 1, 'labels': 'all', 'jumps': [[32, 30, '−2'], [30, 27, '−3']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 245 − 8 with your number cards.', choices=[236, 237, 238], answer=237, correct_when='Shows 237 (number cards, arrow cards or base ten): 237', tool={'k': 'numberline', 'from': 237, 'to': 245, 'step': 1, 'jumps': [[245, 240, '−5'], [240, 237, '−3']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 − 3 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40; 36', tool={'k': 'numberline', 'from': 36, 'to': 43, 'step': 1, 'labels': 'all', 'jumps': [[43, 40, '−3'], [40, 36, '−4']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 341 − 5 with your number cards.', choices=[335, 336, 337], answer=336, correct_when='Shows 336 (number cards, arrow cards or base ten): −1 to 340, −4 to 336. 336.', tool={'k': 'numberline', 'from': 336, 'to': 341, 'step': 1, 'jumps': [[341, 340, '−1'], [340, 336, '−4']]}),
        dict(mode='tap', card='word', prompt='Point to all that cross a 10.', choices=['95 − 8', '613 − 5', '238 − 7', '452 − 6'], answers=['95 − 8', '613 − 5', '452 − 6'], correct_when='Points to a), b) and d). 238 − 7 = 231 stays in the same ten.', tool={'k': 'tenframe', 'count': 8}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 − 5 with your number cards.', choices=[57, 58, 59], answer=58, correct_when='Shows 58 (the number cards): 58', tool={'k': 'numberline', 'from': 58, 'to': 63, 'step': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 − 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20; 18', tool={'k': 'numberline', 'from': 18, 'to': 24, 'step': 1, 'labels': 'all', 'jumps': [[24, 20, '−4'], [20, 18, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 371 − 4 with your number cards.', choices=[366, 367, 368], answer=367, correct_when='Shows 367 (number cards, arrow cards or base ten): −1, −3. 367.', tool={'k': 'numberline', 'from': 367, 'to': 371, 'step': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 526 − 9 with your number cards.', choices=[516, 517, 518], answer=517, correct_when='Shows 517 (number cards, arrow cards or base ten): −6 to 520, −3 to 517. 517.', tool={'k': 'numberline', 'from': 517, 'to': 526, 'step': 1}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[253, 247, 251, 261], answer=247, correct_when='Points to or taps 247: b) 247', tool={'k': 'numberline', 'from': 247, 'to': 254, 'step': 1}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False: 238 − 7 = 231.', tool={'k': 'numberline', 'from': 555, 'to': 561, 'step': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 72 − 5 with your number cards.', choices=[66, 67, 68], answer=67, correct_when='Shows 67 (the number cards): 67; 67 − 4 = 63. 63 dh.', tool={'k': 'coins', 'coins': [50, 10, 10, 1, 1]}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 90; 87. Ali did 8 − 5. 95 − 8 = 87.', tool={'k': 'numberline', 'from': 85, 'to': 95, 'step': 1}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 452 − 6 with your number cards.', choices=[445, 446, 447], answer=446, correct_when='Shows 446 (number cards, arrow cards or base ten): −2 to 450, −4 to 446. 446.', tool={'k': 'numberline', 'from': 446, 'to': 452, 'step': 1, 'labels': 'all', 'jumps': [[452, 450, '−2'], [450, 446, '−4']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does 561 − 3 cross a 10?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes: there is only 1 one. 561 − 1 = 560, 560 − 2 = 558.', tool={'k': 'numberline', 'from': 558, 'to': 561, 'step': 1, 'labels': 'all', 'jumps': [[561, 560, '−1'], [560, 558, '−2']]}),
    ],
})
