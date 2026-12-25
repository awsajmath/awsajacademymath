"""Grade 2 · Add 1s across a 10 (G2 W05).
Sources: WRM Year 3 Autumn Block 2 (Addition and subtraction) Step 6 teaching slides and its Guide D teaching guide
(Curriculum Hub). Add ones that cross a ten: add to get to the next multiple of 10, then add the rest. Models: base 10
(the new ones fill a ten), a number line with 2 jumps, a part-whole split of the ones. No column method yet (WRM).
Simplified for Grade 2 (SPED / ELL). Test formats practised: 4-option multiple choice, "circle all that apply",
True / False, "Explain". Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, wq, Wm, calc, mc, tf_rows, vis, nlj, rods,
                        coins_svg, yes_no, lines, NL_T, PW_T, BU_T, TF_T, PV_T)

WARM4 = [
    calc("6 + 4 =", "10", "Number bonds to 10", "fluency"),
    calc("43 + 5 =", "48", "Add 1s", "last week"),
    Wm(big("300 + 40 + 2 = {B}"), "342", "300 + 40 + 2 = ___", "Place value", "last month"),
    Wm(wq("Find the total.", coins_svg([25, 10, 5], grade="Grade 2"), "{B} dh"), "40 dh", "Find the total: 25 dh, 10 dh, 5 dh.", "Money", "last term"),
]


def J(a, n, lab=True, boxes=False, w=640, fs=28):
    """a number line for a + n: jump to the next 10, then the rest (w=440: a narrow cell, bigger type)."""
    t = (a // 10 + 1) * 10
    j = [(a, t, f"+{t - a}" if lab else None), (t, a + n, f"+{a + n - t}" if lab else None)]
    return nlj(a, a + n, j, boxes={t, a + n} if boxes else (), w=w, fs=fs)


L = dict(
    id="G2_Add_1s_across_a_10", warm_h=30, check_h=46,
    tools=["numberline", "bundles", "partwhole", "tenframe", "pvchart"],
    grade="Grade 2",
    title="Add 1s across a 10",
    ican="I can add ones that cross a ten. I add to the next 10 first.",
    ccss="2.NBT.B.5",
    wrm="WRM Year 3 · Autumn Block 2 · Step 6",
    prereq=[
        dict(q=big("27 + {B} = 30"), a="3", slide="27 + ___ = 30"),
        dict(q=big("8 = 3 + {B}"), a="5", slide="8 = 3 + ___"),
        calc("40 + 6 =", "46", "Add", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("multiple of 10", "10, 20, 30, 40 ..."),
               ("number line", "a line with numbers in order")],
        svg=J(25, 7),
        rule="Add to get to the next 10 first. Then add the rest.",
        stem="I add ___ to get to ___. Then I add ___ more.",
    ),
    ido=[
        dict(prompt="25 + 7. The new cubes fill a ten.", svg=rods(2, 5, add=7), work=frs("25 + 5 = {B}", "30 + 2 = {B}", "25 + 7 = {B}"),
             a="30; 32; 32", notes="5 ones and 5 more ones make a new ten: 30. 2 cubes are left: 32."),
        dict(prompt="Add with 2 jumps: 418 + 7.", svg=J(418, 7, w=440, fs=34), work=frs("7 = 2 + 5", "418 + 7 = {B}"),
             a="425", notes="418 to 420 is 2. 7 is 2 and 5. 420 + 5 = 425."),
    ],
    wedo=[
        dict(prompt="36 + 8. Fill the ten first.", svg=rods(3, 6, add=8), work=frs("36 + 4 = {B}", "40 + 4 = {B}"), a="40; 44"),
        dict(prompt="Complete the jumps: 536 + 6.", svg=J(536, 6, lab=False, boxes=True), work=fr("536 + 6 = {B}"),
             a="+4 to 540, +2 to 542. 542."),
        dict(prompt="Wafa says: “385 + 7. Only the ones digit changes.” Is Wafa correct? Explain.",
             work=yes_no() + fr("385 + 7 = {B}") + lines(1), a="No. 385 + 7 = 392. The tens digit changes too."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=J(47, 6, boxes=True, w=440, fs=34), work=fr("47 + 6 = {B}"), a="50; 53. 47 + 6 = 53."),
        dict(stars=1, prompt="58 + 5. Fill the ten first.", svg=rods(5, 8, add=5), work=frs("58 + 2 = {B}", "60 + 3 = {B}"), a="60; 63"),
        dict(stars=1, prompt="Complete the jumps.", svg=J(73, 9, lab=False), work=fr("73 + 9 = {B}"), a="+7, +2. 82."),
        dict(stars=2, prompt="Complete the jumps: 645 + 7.", svg=J(645, 7, lab=False, boxes=True), work=fr("645 + 7 = {B}"),
             a="+5 to 650, +2 to 652. 652."),
        dict(stars=2, prompt="378 + 5 = ? Circle the answer.", work=mc(["373", "383", "393", "3,713"]), a="b) 383"),
        dict(stars=2, prompt="Circle all that cross a 10.", work=mc(["45 + 7", "62 + 3", "238 + 6", "514 + 9"]),
             a="a), c) and d). 62 + 3 = 65 stays in the same ten."),
        dict(stars=3, prompt="Amna has 57 dh. She gets 6 dh. Then she gets 5 dh. How much money does she have now?",
             work=frs("57 + 6 = {B}", "{B} + 5 = {B}") + big("{B} dh"), a="63; 63 + 5 = 68. 68 dh.", multistep=True),
        dict(stars=3, prompt="Luay says: “845 + 9 = 954.” Explain why Luay is wrong.",
             work=frs("845 + 5 = {B}", "850 + 4 = {B}") + lines(1), a="850; 854. The hundreds do not change. 845 + 9 = 854.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 2 jumps: 348 + 7.", svg=J(348, 7, lab=False, boxes=True), work=fr("348 + 7 = {B}"),
             a="+2 to 350, +5 to 355. 355."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("367 + 5 = 372", "254 + 6 = 250"),
             a="True. False: 254 + 6 = 260."),
    ],
)
L["student_intro"] = "In this lesson we will add ones that cross a ten. We jump to the next 10 first."
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 6 · Add 1s across a 10"
L["guide_url"] = "https://drive.google.com/file/d/1x7FBONY9m1mElR9P5bdfHqxjV37SVZ59/view"
L["guide"] = guide(
    one="To add ones that cross a ten, split the ones: add to reach the next multiple of 10, then add the rest: “I add ___ to get to ___. Then I add ___ more.”",
    dnm="10 ones make a new ten, so the tens digit changes. Find the bond to the next 10 first (348 to 350 is 2).",
    model="Base 10 (the new cubes fill a ten), then a number line with 2 jumps and a part-whole split of the ones.",
    avoid="Counting on in 1s on fingers; the column method (not yet); “only the ones change”.",
    strands=["number bonds to 10 (fluency)", "add 1s (last week)", "place value (last month)", "money (last term)"],
    checks=["27 + 3 = 30.", "8 = 3 + 5.", "40 + 6 = 46."],
    gate="if a student cannot find the bond to the next 10 (27 + ___ = 30), run the instructional assistant pre-teach first with ten frames.",
    vocab=[("partition", "split a number into parts"), ("multiple of 10", "10, 20, 30, 40 ..."), ("number line", "a line with numbers in order")],
    words=["“How many to the next 10?”", "“How many are left to add?”", "“Which digits change? Why?”"],
    routine="Find the next 10 → split the ones → jump to the 10 → jump the rest → say the answer.",
    route=["Base 10: 25 + 7. 5 cubes fill the ten: 30. 2 left: 32.", "Number line: 418 + 7 = 418 + 2 + 5 = 425.",
           "Part-whole: split the ones under the number.", "Which digits change when we cross a ten?"],
    ido_watch=["<b>Counts on in 1s:</b> “Jump to the 10 in one go. How far is it?”", "<b>Splits 7 into 3 and 4 for 418:</b> “418 to 420 is 2. Start with 2.”"],
    talk="Partner A says: “I add 4 to get to 40.” Partner B says: “Then I add 4 more.” Swap.",
    wedo_watch=["<b>Agrees with Wafa:</b> “385 + 7. Do the ones make a new ten?”", "<b>Writes 540 at the end:</b> “The first jump ends at 540. How far is the second jump?”"],
    stuck="Go back to base 10: fill the ten frame of ones first, then count the rest.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and base 10 on the tables.",
    skip="Protect: the 2-jump number lines (★ and ★★). Leave the Explain problem until the jumps are secure.",
    exits=["355. Shows: finds the bond to 350, then adds the rest.", "True, then False (260). Shows: knows the tens digit changes."],
    show="Show the number line for 367 + 5 (+3, then +2). “Is this right? How do you know?”",
    stems="“I add ___ to get to ___. Then I add ___ more.” “___ is ___ and ___.” “The tens digit changes because ___.”",
    support="Base 10 rods and cubes, ten frames, a blank number line, a part-whole mat.",
)
finish_warm(L, WARM4, "Ten frames for box 1; base 10 for box 2; a place value chart for box 3; coins for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, multiple of 10, number line.",
                      point="10 ones make a new ten. So we add to the next multiple of 10 first: that jump makes a full ten. Then the rest is easy to add.",
                      ell="Point to 30 on the line: “30 is a multiple of 10.” Split 7 cubes into 5 and 2: “break apart”. Choral, partner, alone.",
                      student="“I add 5 to get to 30. Then I add 2 more.”",
                      tier2="Base 10 and a ten frame for the ones. Fill the frame first, then count the rest.",
                      watch="Students who count on in 1s. Response: “How far to the next 10? Jump there in one go.”")

attach(L, {
    "prereq": [
        N("In this problem we find the bond to the next 10.", "27 needs 3 more to make the next ten, 30, because 7 + 3 = 10.",
          ["Look at the ones: 7.", "7 + 3 = 10.", "Write 3."], "Frame: “27 + ___ = 30.”", "Ten frame with 7 counters: how many empty?",
          "Writing 13. Response: “Only up to 30. Count the empty spaces.”", tools=[TF_T(7)]),
        N("In this problem we break apart 8.", "8 is 3 and 5: the parts make the whole.", ["Start at 3.", "Count on to 8: 5.", "Write 5."],
          "Frame: “8 is 3 and ___.”", "8 cubes; break off 3.", "Writing 11. Response: “The parts make 8.”", tools=[PW_T(8, [3, "?"])]),
        N("In this problem we add a ten and ones.", "40 + 6 is 4 tens and 6 ones: 46.", ["4 tens is 40.", "6 ones.", "46."],
          "Frame: “40 + 6 = ___.”", "Rods and cubes.", "Writing 10. Response: “40 is 4 tens. Add 6 ones.”",
          stuck="Gate: if bonds to 10 are not secure, run the instructional assistant pre-teach.", tools=[BU_T(4, 6)]),
    ],
    "ido": [
        N("In this problem we add 7 to 25 with base 10.", "The 5 ones and 5 new ones make a new ten, so 25 becomes 30. The 2 cubes left make 32.",
          ["Count the cubes to fill the ten: 5.", "25 + 5 = 30.", "2 cubes are left.", "30 + 2 = 32."],
          "Point to the full column of 10. Frame: “The ones make a new ten.”", "Real rods and cubes. Move 5 blue cubes first.",
          "Writing 212 (writes 2 tens and 12 ones). Response: “12 ones: make a new ten.”", say="“How many to the next 10?”", tools=[BU_T(2, 5)]),
        N("In this problem we add with 2 jumps.", "418 is 2 from 420, so 7 splits into 2 and 5. The first jump makes the ten.",
          ["Find the next 10: 420.", "418 to 420 is 2.", "7 = 2 + 5.", "420 + 5 = 425."],
          "Frame: “I add 2 to get to 420. Then I add 5 more.”", "Number line with every number shown. Point and jump.",
          "Splitting 7 into 3 and 4. Response: “418 to 420: count the jump.”", say="“How many are left to add?”",
          tools=[NL_T(418, 425, 1, jumps=[[418, 420, "+2"], [420, 425, "+5"]])]),
    ],
    "wedo": [
        N("In this problem we add 8 to 36.", "36 needs 4 to make 40. 8 is 4 and 4, so 40 + 4 = 44.", ["6 + 4 = 10, so 36 + 4 = 40.", "8 = 4 + 4.", "40 + 4 = 44."],
          "Partners say the 2 steps.", "Rods and cubes.", "Writing 314. Response: “Count the ones: make a ten.”", tools=[BU_T(3, 6)]),
        N("In this problem we complete the jumps.", "536 is 4 from 540, so 6 splits into 4 and 2.", ["Next 10: 540. Write it.", "Jump 1: +4.", "Jump 2: +2.", "End: 542."],
          "Frame: “I add 4 to get to 540.”", "Label every tick mark together.", "Writing 546. Response: “Add 6 in all, not 6 after 540.”",
          tools=[NL_T(536, 542, 1, jumps=[[536, 540, "+4"], [540, 542, "+2"]])]),
        N("In this problem we check Wafa.", "385 + 7 crosses 390, so the tens digit changes: 392.", ["385 + 5 = 390.", "390 + 2 = 392.", "The tens digit changed: No."],
          "Frame: “I disagree because ___.”", "Base 10: 5 ones and 5 more make a ten.", "Agreeing. Response: “Do the ones make a new ten?”",
          tools=[NL_T(385, 392, 1, jumps=[[385, 390, "+5"], [390, 392, "+2"]])]),
    ],
    "youdo": [
        N("In this problem we read 2 jumps.", "47 + 3 = 50 makes the ten, then 3 more: 53.", ["Read jump 1: +3 to 50.", "Read jump 2: +3.", "Write 53."],
          "Frame: “I add 3 to get to 50.”", "Point to each jump.", "Writing 410. Response: “Read the end of the line.”",
          tell="“Look where the jumps stop.”", tools=[NL_T(47, 53, 1, jumps=[[47, 50, "+3"], [50, 53, "+3"]])]),
        N("In this problem we fill the ten.", "58 needs 2 to make 60; 5 is 2 and 3, so 63.", ["58 + 2 = 60.", "5 = 2 + 3.", "60 + 3 = 63."],
          "Frame: “58 + 2 = 60.”", "Rods and cubes.", "Writing 513. Response: “13 ones: make a new ten.”", tell="“Fill the ten first.”", tools=[BU_T(5, 8)]),
        N("In this problem we write the jumps.", "73 is 7 from 80, so 9 is 7 and 2: 82.", ["Next 10: 80.", "73 to 80 is +7.", "9 = 7 + 2.", "80 + 2 = 82."],
          "Frame: “I add 7 to get to 80.”", "Count the tick marks to 80.", "Writing +9 on jump 1. Response: “Stop at 80.”",
          tell="“The first jump stops at a 10.”", tools=[NL_T(73, 82, 1, jumps=[[73, 80, "+7"], [80, 82, "+2"]])]),
        N("In this problem we write the jumps and the numbers.", "645 is 5 from 650, so 7 is 5 and 2: 652.", ["Write 650.", "+5.", "+2.", "Write 652."],
          "Frame: “I add 5 to get to 650. Then I add 2 more.”", "Number line with every tick mark labeled.", "Writing 600. Response: “The next 10 after 645 is 650.”",
          tell="“The next 10 after 645 is 650, not 700.”", tools=[NL_T(645, 652, 1, jumps=[[645, 650, "+5"], [650, 652, "+2"]])]),
        N("In this problem we choose the answer.", "378 + 2 = 380, then 3 more: 383.", ["378 + 2 = 380.", "380 + 3 = 383.", "Circle b)."],
          "Frame: “378 + 5 = ___.”", "Number line.", "Circling 373 (the tens did not change). Response: “Did we cross 380?”", tell="“Check the tens digit.”",
          tools=[NL_T(378, 383, 1, jumps=[[378, 380, "+2"], [380, 383, "+3"]])]),
        N("In this problem we circle all that cross a 10.", "The ones cross a ten when they add to 10 or more: 5 + 7, 8 + 6, 4 + 9. 2 + 3 does not.",
          ["Look at the ones in each.", "Do they make 10 or more?", "Circle a), c) and d)."], "Frame: “The ones make 10 or more.”",
          "Ten frame for the ones.", "Circling only one. Response: “Check every one.”", tell="“Add the ones digits.”", tools=[TF_T(5, 7), TF_T(8, 6)]),
        N("In this problem we add 2 amounts.", "57 + 6 crosses 60: 63. 63 + 5 crosses no ten: 68.", ["57 + 3 = 60, + 3 = 63.", "63 + 5 = 68.", "68 dh."],
          "Pre-teach “then she gets”. Frame: “She has ___ dh now.”", "Coins: 57 dh as 50 dh, 5 dh, 1 dh, 1 dh.", "Adding only 6. Response: “She gets money 2 times.”",
          tell="“Do 1 step at a time.”", reveals="Adds across a ten in a story. Skip if overloaded.", tools=[{"k": "coins", "coins": [50, 5, 1, 1]}, NL_T(57, 68, 1, jumps=[[57, 60, "+3"], [60, 63, "+3"], [63, 68, "+5"]])]),
        N("In this problem we explain Luay's mistake.", "845 + 5 = 850, then 4 more is 854. Crossing a ten changes the tens, not the hundreds.",
          ["845 + 5 = 850.", "850 + 4 = 854.", "Luay changed the hundreds."], "Frame: “Luay is wrong because ___.”", "Number line 845 to 855.",
          "Agreeing with Luay. Response: “Which digits change when we cross a ten?”", tell="“Check which digit changes.”",
          reveals="Knows which digit changes. Skip if overloaded.", tools=[NL_T(845, 855, 1, jumps=[[845, 850, "+5"], [850, 854, "+4"]])]),
    ],
    "exit": [
        N("In this problem we add with 2 jumps.", "348 is 2 from 350, so 7 = 2 + 5: 355.", ["Find 350.", "+2, +5."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 345 or 358. Note it.", reveals="Breaks apart and bridges the ten.", tools=[NL_T(348, 355, 1)]),
        N("In this problem we check 2 sums.", "367 + 5 = 372 is true. 254 + 6 = 260, so 250 is false.", ["Check each one."], "Read the question aloud.",
          "Read aloud.", "Circling True for 250. Note it.", reveals="Knows the tens digit changes.", tools=[NL_T(250, 262, 1)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _J2(a, n):
    t = (a // 10 + 1) * 10
    return NL_T(a, a + n, 1, jumps=[[a, t, f"+{t - a}"], [t, a + n, f"+{a + n - t}"]])


L["warm4_guides"] = [
    _G(intro="In this box we add 6 and 4.", steps=["Show 6 on a ten frame.", "Count the empty spaces: 4.", "6 + 4 fills the frame: 10."],
       point="6 and 4 is a bond to 10: the 4 fill the empty spaces of the frame.", ell="Frame: “6 + 4 = ___.”",
       tier2="Ten frame with 6 counters. Add 4 one at a time.", watch="Writing 64. Response: “Put 6, then 4 more. How many in all?”",
       tools=[TF_T(6, 4)],
       support=_S(["Put 6 red counters on a ten frame.", "Add 4 yellow counters.", "The frame is full: 10."],
                  ["Draw a ten frame. Dot 6, then 4 more.", "Count the full frame: 10."],
                  "“6 and 4 fill the frame. A full frame is 10.”", [TF_T(6, 4)])),
    _G(intro="In this box we add 5 ones to 43.", steps=["Find the ones: 3.", "3 + 5 = 8.", "The tens stay 4: 48."],
       point="We add ones to ones. 3 + 5 = 8 does not make a new ten, so the tens stay the same.", ell="Frame: “43 + 5 = ___.”",
       tier2="Rods and cubes: 4 rods, 3 cubes, add 5 cubes.", watch="Writing 93 (adds 5 to the tens). Response: “5 is 5 ones. Add it to the ones.”",
       tools=[BU_T(4, 3), NL_T(43, 48, 1, jumps=[[43, 48, "+5"]])],
       support=_S(["Show 43: 4 ten rods and 3 cubes.", "Add 5 cubes to the ones.", "Count: 4 tens and 8 ones is 48."],
                  ["Draw a number line from 43 to 48.", "Jump +5 in one jump: 48."],
                  "“We add ones to ones. The tens do not change.”", [BU_T(4, 3), NL_T(43, 48, 1, jumps=[[43, 48, "+5"]])])),
    _G(intro="In this box we put hundreds, tens and ones together.", steps=["300 is 3 hundreds.", "40 is 4 tens.", "2 is 2 ones: 342."],
       point="Each part goes in its own column: 3 hundreds, 4 tens, 2 ones make 342.", ell="Frame: “3 hundreds, 4 tens and 2 ones is ___.”",
       tier2="Place value chart with the 3 parts.", watch="Writing 30042. Response: “Put each part in its column.”",
       tools=[PV_T(342)],
       support=_S(["Put 3 hundred flats, 4 ten rods and 2 cubes on a chart.", "Read each column: 3, 4, 2."],
                  ["Draw a place value chart H | T | O.", "Write 3, 4, 2 in the columns: 342."],
                  "“The 3 means 3 hundreds. The 4 means 4 tens.”", [PV_T(342)])),
    _G(intro="In this box we find the total of 3 coins.", steps=["Start with the biggest coin: 25.", "Count on 10: 35.", "Count on 5: 40 dh."],
       point="We start with the biggest coin and count on, because it is fewer steps.", ell="Frame: “The total is ___ dh.”",
       tier2="Real coin circles to move.", watch="Writing 3 (counts the coins). Response: “Count the dirhams, not the coins.”",
       tools=[{"k": "coins", "coins": [25, 10, 5]}],
       support=_S(["Lay out 25 dh, 10 dh and 5 dh coins.", "Touch 25, then say 35, then 40."],
                  ["Draw a number line 25 to 40.", "Jump +10, then +5."],
                  "“We count the dirhams on each coin.”", [{"k": "coins", "coins": [25, 10, 5]}, NL_T(25, 40, 5, jumps=[[25, 35, "+10"], [35, 40, "+5"]])])),
]

_add_support(L, {
    "prereq": [
        _S(["Put 27 as 2 rods and 7 cubes.", "Add cubes to fill a ten: 3.", "Now there are 3 rods: 30."],
           ["Draw a ten frame with 7 dots.", "Count the empty squares: 3."], "“7 needs 3 to make 10. So 27 needs 3 to make 30.”", [TF_T(7), BU_T(2, 7)]),
        _S(["Take 8 cubes.", "Break off 3.", "Count the rest: 5."], ["Draw a part-whole model: 8 on top, 3 and ? below.", "Count on from 3 to 8: 5."],
           "“The 2 parts make the whole, 8.”", [PW_T(8, [3, "?"])]),
        _S(["Put 4 ten rods and 6 cubes.", "Count the tens: 10, 20, 30, 40.", "Count on the ones: 41 to 46."],
           ["Draw 4 sticks and 6 dots.", "Count 10, 20, 30, 40, then 6 more."], "“4 tens and 6 ones is 46.”", [BU_T(4, 6)]),
    ],
    "ido": [
        _S(["Show 25: 2 rods, 5 cubes.", "Add 5 cubes: the ones make a ten.", "Swap 10 cubes for a rod: 30.", "Add the last 2 cubes: 32."],
           ["Draw 2 ten frames.", "Fill frame 1 with 5 and 5 more.", "Put 2 in frame 2: 30 and 2 is 32."], "“10 ones make a new ten. So 25 + 5 is 30.”",
           [BU_T(2, 5), TF_T(5, 7)]),
        _S(["Make 7 cubes.", "Split them: 2 and 5.", "Use 2 to go from 418 to 420.", "Then add 5: 425."],
           ["Draw a line 418 to 425.", "Jump +2 to 420.", "Jump +5 to 425."], "“418 needs 2 to reach 420. 7 is 2 and 5.”", [_J2(418, 7), PW_T(7, [2, 5])]),
    ],
    "wedo": [
        _S(["Show 36: 3 rods, 6 cubes.", "Add 4 cubes: a new ten, 40.", "Add the other 4 cubes: 44."],
           ["Draw a ten frame with 6 dots.", "Fill it with 4: 40.", "4 more dots: 44."], "“6 needs 4 to make 10. 8 is 4 and 4.”", [BU_T(3, 6), PW_T(8, [4, 4])]),
        _S(["Make 6 cubes.", "Split them: 4 and 2.", "Count 536 to 540 with 4, then 2 more."],
           ["Draw a line 536 to 542.", "Jump +4 to 540, then +2 to 542."], "“536 needs 4 to reach 540.”", [_J2(536, 6), PW_T(6, [4, 2])]),
        _S(["Show 385 with base 10 (3 flats, 8 rods, 5 cubes).", "Add 7 cubes: 5 cubes and 5 more make a rod.", "Now there are 9 rods: 392."],
           ["Draw a line 385 to 392.", "Jump +5 to 390, then +2.", "Look: 8 tens became 9 tens."], "“The ones made a new ten, so the tens digit changed.”",
           [_J2(385, 7), PV_T(385)]),
    ],
    "youdo": [
        _S(["Show 47: 4 rods, 7 cubes.", "Add 3 cubes: a new ten, 50.", "Add 3 more cubes: 53."], ["Point to jump 1: 47 to 50.", "Point to jump 2: 50 to 53."],
           "“The first jump stops at the 10.”", [_J2(47, 6), BU_T(4, 7)]),
        _S(["Show 58: 5 rods, 8 cubes.", "Add 2 cubes: 60.", "Add 3 more: 63."], ["Draw a ten frame with 8 dots.", "Fill it with 2.", "3 dots left: 63."],
           "“8 needs 2 to make 10. 5 is 2 and 3.”", [BU_T(5, 8), PW_T(5, [2, 3])]),
        _S(["Make 9 cubes. Split them 7 and 2.", "Count 73 to 80 with 7.", "Add 2 more: 82."], ["Draw a line 73 to 82.", "Jump +7 to 80, then +2."],
           "“73 needs 7 to reach 80.”", [_J2(73, 9), PW_T(9, [7, 2])]),
        _S(["Make 7 cubes. Split them 5 and 2.", "645 needs 5 to make 650.", "Add 2 more: 652."], ["Draw a line 645 to 652.", "Jump +5 to 650, then +2."],
           "“The next 10 after 645 is 650.”", [_J2(645, 7), PW_T(7, [5, 2])]),
        _S(["Make 5 cubes. Split them 2 and 3.", "378 + 2 = 380.", "380 + 3 = 383."], ["Draw a line 378 to 383.", "Jump +2, then +3.", "Find 383 in the choices."],
           "“We crossed 380, so the tens digit changed.”", [_J2(378, 5)]),
        _S(["For each one, put the ones digits on 2 ten frames (5 and 7).", "Does it fill a frame? Then it crosses a 10."],
           ["Write the ones sums: 5 + 7 = 12, 2 + 3 = 5, 8 + 6 = 14, 4 + 9 = 13.", "12, 14 and 13 are 10 or more."],
           "“If the ones make 10 or more, we cross a ten.”", [TF_T(5, 7), TF_T(2, 3), TF_T(8, 6), TF_T(4, 9)]),
        _S(["Show 57 dh with coins: 50, 5, 1, 1.", "Add 6 dh: count on to 63.", "Add 5 dh: count on to 68."],
           ["Draw a line 57 to 68.", "Jump +3, +3 to 63.", "Jump +5 to 68."], "“She gets money 2 times. We add 2 times.”",
           [{"k": "coins", "coins": [50, 5, 1, 1]}, NL_T(57, 68, 1, jumps=[[57, 60, "+3"], [60, 63, "+3"], [63, 68, "+5"]])]),
        _S(["Show 845 with base 10.", "Add 5 cubes: a new rod, 850.", "Add 4 cubes: 854.", "The flats stay 8: the hundreds did not change."],
           ["Draw a line 845 to 854.", "Jump +5 to 850, then +4.", "Circle the hundreds digit: still 8."], "“Only 9 ones were added. That cannot add 100.”",
           [_J2(845, 9), PV_T(854)]),
    ],
    "exit": [
        _S(["Make 7 cubes. Split them 2 and 5.", "348 + 2 = 350.", "350 + 5 = 355."], ["Draw a line 348 to 355.", "Jump +2, then +5."],
           "“348 needs 2 to reach 350.”", [_J2(348, 7)]),
        _S(["Show 367 with base 10. Add 5 cubes: 3 fill a ten, 2 left: 372.", "Show 254. Add 6 cubes: a new ten, 260."],
           ["Draw a line 254 to 260. Jump +6.", "It ends at 260, not 250."], "“Adding makes the number bigger. 250 is smaller than 254.”",
           [_J2(367, 5), NL_T(254, 260, 1, jumps=[[254, 260, "+6"]])]),
    ],
})

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line bridging 10 first, then ten frames (fill the ten), then base-ten blocks.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "numberline", "from": 43, "to": 48, "step": 1, "jumps": [[43, 48, "+5"]]}, {"k": "base10", "a": 43, "b": 5, "op": "+"}],
        [{"k": "pvchart", "digits": 342}, {"k": "base10", "a": 342, "op": "show"}, {"k": "arrowcards", "n": 342, "split": True}],
        [{"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}, {"k": "base10", "a": 25, "b": 15, "op": "+"}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 7}, {"k": "base10", "a": 27, "op": "show"}, {"k": "bundles", "tens": 2, "ones": 7}],
        [{"k": "partwhole", "whole": 8, "parts": [3, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [3, "?"]}],
        [{"k": "numberline", "from": 40, "to": 46, "step": 1, "labels": [40, 46], "jumps": [[40, 46, "+6"]]}, {"k": "base10", "a": 40, "b": 6, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 6}],
    ],
    "ido": [
        [{"k": "numberline", "from": 25, "to": 32, "step": 1, "labels": [25, 32], "jumps": [[25, 32, "+7"]]}, {"k": "tenframe", "count": 5, "count2": 7}, {"k": "base10", "a": 25, "b": 7, "op": "+"}],
        [{"k": "numberline", "from": 418, "to": 425, "step": 1, "jumps": [[418, 420, "+2"], [420, 425, "+5"]]}, {"k": "base10", "a": 418, "b": 7, "op": "+"}, {"k": "partwhole", "whole": 7, "parts": [2, 5]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 36, "to": 44, "step": 1, "labels": [36, 44], "jumps": [[36, 44, "+8"]]}, {"k": "base10", "a": 36, "b": 8, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 6}],
        [{"k": "numberline", "from": 536, "to": 542, "step": 1, "jumps": [[536, 540, "+4"], [540, 542, "+2"]]}, {"k": "base10", "a": 536, "b": 6, "op": "+"}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}],
        [{"k": "numberline", "from": 385, "to": 392, "step": 1, "jumps": [[385, 390, "+5"], [390, 392, "+2"]]}, {"k": "base10", "a": 385, "b": 7, "op": "+"}, {"k": "pvchart", "digits": 385}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 47, "to": 53, "step": 1, "jumps": [[47, 50, "+3"], [50, 53, "+3"]]}, {"k": "base10", "a": 47, "b": 6, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 7}],
        [{"k": "numberline", "from": 58, "to": 63, "step": 1, "labels": [58, 63], "jumps": [[58, 63, "+5"]]}, {"k": "base10", "a": 58, "b": 5, "op": "+"}, {"k": "bundles", "tens": 5, "ones": 8}],
        [{"k": "numberline", "from": 73, "to": 82, "step": 1, "jumps": [[73, 80, "+7"], [80, 82, "+2"]]}, {"k": "base10", "a": 73, "b": 9, "op": "+"}, {"k": "partwhole", "whole": 9, "parts": [7, 2]}],
        [{"k": "numberline", "from": 645, "to": 652, "step": 1, "jumps": [[645, 650, "+5"], [650, 652, "+2"]]}, {"k": "base10", "a": 645, "b": 7, "op": "+"}, {"k": "partwhole", "whole": 7, "parts": [5, 2]}],
        [{"k": "numberline", "from": 378, "to": 383, "step": 1, "jumps": [[378, 380, "+2"], [380, 383, "+3"]]}, {"k": "base10", "a": 378, "b": 5, "op": "+"}],
        [{"k": "tenframe", "count": 5, "count2": 7}, {"k": "partwhole", "whole": 12, "parts": [5, 7]}],
        [{"k": "coins", "coins": [50, 5, 1, 1]}, {"k": "numberline", "from": 57, "to": 68, "step": 1, "jumps": [[57, 60, "+3"], [60, 63, "+3"], [63, 68, "+5"]]}, {"k": "base10", "a": 57, "b": 11, "op": "+"}],
        [{"k": "numberline", "from": 845, "to": 855, "step": 1, "jumps": [[845, 850, "+5"], [850, 854, "+4"]]}, {"k": "base10", "a": 845, "b": 9, "op": "+"}, {"k": "pvchart", "digits": 854}],
    ],
    "exit": [
        [{"k": "numberline", "from": 348, "to": 355, "step": 1}, {"k": "base10", "a": 348, "b": 7, "op": "+"}],
        [{"k": "numberline", "from": 250, "to": 262, "step": 1}, {"k": "base10", "a": 367, "b": 5, "op": "+"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}),
        ([{"k": "base10", "a": 43, "b": 5, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 3}], {"k": "numberline", "from": 43, "to": 48, "step": 1, "jumps": [[43, 48, "+5"]]}),
        ([{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342}], {"k": "pvchart", "digits": 342}),
        ({"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 27, "op": "show"}, {"k": "bundles", "tens": 2, "ones": 7}], {"k": "tenframe", "count": 7}),
        ({"k": "cube", "towers": [8, 3]}, {"k": "partwhole", "whole": 8, "parts": [3, "?"]}),
        ([{"k": "base10", "a": 40, "b": 6, "op": "+"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 4, "ones": 6}),
    ],
    "ido": [
        ([{"k": "base10", "a": 25, "b": 7, "op": "+"}, {"k": "bundles", "tens": 2, "ones": 5}], {"k": "tenframe", "count": 5, "count2": 7}),
        ([{"k": "partmat", "whole": 7, "parts": [2, 5], "start": "whole"}, {"k": "partwhole", "whole": 7, "parts": [2, 5]}], {"k": "numberline", "from": 418, "to": 425, "step": 1, "jumps": [[418, 420, "+2"], [420, 425, "+5"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 36, "b": 8, "op": "+"}, {"k": "pvchart", "digits": 36}], {"k": "bundles", "tens": 3, "ones": 6}),
        ([{"k": "partmat", "whole": 6, "parts": [4, 2], "start": "whole"}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}], {"k": "numberline", "from": 536, "to": 542, "step": 1, "jumps": [[536, 540, "+4"], [540, 542, "+2"]]}),
        ([{"k": "base10", "a": 385, "b": 7, "op": "+"}, {"k": "pvchart", "digits": 385}], {"k": "numberline", "from": 385, "to": 392, "step": 1, "jumps": [[385, 390, "+5"], [390, 392, "+2"]]}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 47, "b": 6, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 7}], {"k": "numberline", "from": 47, "to": 53, "step": 1, "jumps": [[47, 50, "+3"], [50, 53, "+3"]]}),
        ([{"k": "base10", "a": 58, "b": 5, "op": "+"}, {"k": "pvchart", "digits": 58}], {"k": "bundles", "tens": 5, "ones": 8}),
        ([{"k": "partmat", "whole": 9, "parts": [7, 2], "start": "whole"}, {"k": "partwhole", "whole": 9, "parts": [7, 2]}], {"k": "numberline", "from": 73, "to": 82, "step": 1, "jumps": [[73, 80, "+7"], [80, 82, "+2"]]}),
        ([{"k": "partmat", "whole": 7, "parts": [5, 2], "start": "whole"}, {"k": "partwhole", "whole": 7, "parts": [5, 2]}], {"k": "numberline", "from": 645, "to": 652, "step": 1, "jumps": [[645, 650, "+5"], [650, 652, "+2"]]}),
        ([{"k": "base10", "a": 378, "b": 5, "op": "+"}, {"k": "pvchart", "digits": 378}], {"k": "numberline", "from": 378, "to": 383, "step": 1, "jumps": [[378, 380, "+2"], [380, 383, "+3"]]}),
        ({"k": "tenframe", "count": 5, "count2": 7}, {"k": "partwhole", "whole": 12, "parts": [5, 7]}),
        ({"k": "coins", "coins": [50, 5, 1, 1]}, {"k": "numberline", "from": 57, "to": 68, "step": 1, "jumps": [[57, 60, "+3"], [60, 63, "+3"], [63, 68, "+5"]]}),
        ([{"k": "base10", "a": 845, "b": 9, "op": "+"}, {"k": "pvchart", "digits": 845}], {"k": "numberline", "from": 845, "to": 855, "step": 1, "jumps": [[845, 850, "+5"], [850, 854, "+4"]]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 348, "b": 7, "op": "+"}, {"k": "pvchart", "digits": 348}], {"k": "numberline", "from": 348, "to": 355, "step": 1}),
        ([{"k": "base10", "a": 367, "b": 5, "op": "+"}, {"k": "pvchart", "digits": 367}], {"k": "numberline", "from": 250, "to": 262, "step": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 4 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 + 5 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 40 + 2 with your number cards.', choices=[341, 342, 343], answer=342, correct_when='Shows 342 (number cards, arrow cards or base ten): 342', tool={'k': 'pvchart', 'digits': 342}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['30 dh', '40 dh', '50 dh'], answer='40 dh', correct_when='Points to or taps 40 dh: 40 dh', tool={'k': 'coins', 'coins': [25, 10, 5]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 6 with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46', tool={'k': 'numberline', 'from': 40, 'to': 46, 'step': 1, 'labels': [40, 46], 'jumps': [[40, 46, '+6']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 25 + 5 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30; 32; 32', tool={'k': 'numberline', 'from': 25, 'to': 32, 'step': 1, 'labels': [25, 32], 'jumps': [[25, 32, '+7']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 418 + 7 with your number cards.', choices=[424, 425, 426], answer=425, correct_when='Shows 425 (number cards, arrow cards or base ten): 425', tool={'k': 'numberline', 'from': 418, 'to': 425, 'step': 1, 'jumps': [[418, 420, '+2'], [420, 425, '+5']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 4 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40; 44', tool={'k': 'numberline', 'from': 36, 'to': 44, 'step': 1, 'labels': [36, 44], 'jumps': [[36, 44, '+8']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 536 + 6 with your number cards.', choices=[541, 542, 543], answer=542, correct_when='Shows 542 (number cards, arrow cards or base ten): +4 to 540, +2 to 542. 542.', tool={'k': 'numberline', 'from': 536, 'to': 542, 'step': 1, 'jumps': [[536, 540, '+4'], [540, 542, '+2']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Wafa correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 385 + 7 = 392. The tens digit changes too.', tool={'k': 'numberline', 'from': 385, 'to': 392, 'step': 1, 'jumps': [[385, 390, '+5'], [390, 392, '+2']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 47 + 6 with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 50; 53. 47 + 6 = 53.', tool={'k': 'numberline', 'from': 47, 'to': 53, 'step': 1, 'jumps': [[47, 50, '+3'], [50, 53, '+3']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 58 + 2 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60; 63', tool={'k': 'numberline', 'from': 58, 'to': 63, 'step': 1, 'labels': [58, 63], 'jumps': [[58, 63, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 73 + 9 with your number cards.', choices=[81, 82, 83], answer=82, correct_when='Shows 82 (the number cards): +7, +2. 82.', tool={'k': 'numberline', 'from': 73, 'to': 82, 'step': 1, 'jumps': [[73, 80, '+7'], [80, 82, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 645 + 7 with your number cards.', choices=[651, 652, 653], answer=652, correct_when='Shows 652 (number cards, arrow cards or base ten): +5 to 650, +2 to 652. 652.', tool={'k': 'numberline', 'from': 645, 'to': 652, 'step': 1, 'jumps': [[645, 650, '+5'], [650, 652, '+2']]}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[373, 383, 393, 3713], answer=383, correct_when='Points to or taps 383: b) 383', tool={'k': 'numberline', 'from': 378, 'to': 383, 'step': 1, 'jumps': [[378, 380, '+2'], [380, 383, '+3']]}),
        dict(mode='tap', card='word', prompt='Point to all that cross a 10.', choices=['45 + 7', '62 + 3', '238 + 6', '514 + 9'], answers=['45 + 7', '238 + 6', '514 + 9'], correct_when='Points to a), c) and d). 62 + 3 = 65 stays in the same ten.', tool={'k': 'tenframe', 'count': 5, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 57 + 6 with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 63; 63 + 5 = 68. 68 dh.', tool={'k': 'coins', 'coins': [50, 5, 1, 1]}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 850; 854. The hundreds do not change. 845 + 9 = 854.', tool={'k': 'numberline', 'from': 845, 'to': 855, 'step': 1, 'jumps': [[845, 850, '+5'], [850, 854, '+4']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 348 + 7 with your number cards.', choices=[354, 355, 356], answer=355, correct_when='Shows 355 (number cards, arrow cards or base ten): +2 to 350, +5 to 355. 355.', tool={'k': 'numberline', 'from': 348, 'to': 355, 'step': 1}),
        dict(mode='hold_up', card='word', prompt='Show true or false for each sum, one at a time.', steps=[{'prompt': '367 + 5 = 372', 'choices': ['true', 'false'], 'answer': 'true', 'card': 'word'}, {'prompt': '254 + 6 = 250', 'choices': ['true', 'false'], 'answer': 'false', 'card': 'word'}], correct_when='Shows true, then false: True. False: 254 + 6 = 260.', tool={'k': 'numberline', 'from': 250, 'to': 262, 'step': 1}),
    ],
})
