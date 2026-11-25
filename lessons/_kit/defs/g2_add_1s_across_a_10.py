"""Grade 2 · Add 1s across a 10 (G2 W05).
Sources: WRM Year 3 Autumn Block 2 (Addition and subtraction) Step 6 teaching slides and its Guide D teaching guide
(Curriculum Hub). Add ones that cross a ten: add to get to the next multiple of 10, then add the rest. Models: base 10
(the new ones fill a ten), a number line with 2 jumps, a part-whole split of the ones. No column method yet (WRM).
Simplified for Grade 2 (SPED / ELL). Test formats practised: 4-option multiple choice, "circle all that apply",
True / False, "Explain". Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, wq, Wm, calc, mc, tf_rows, vis, nlj, rods,
                        coins_svg, yes_no, lines, NL_T, PW_T, BU_T, TF_T)

WARM4 = [
    calc("6 + 4 =", "10", "Number bonds to 10", "fluency"),
    calc("243 + 5 =", "248", "Add 1s", "last week"),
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
        dict(prompt="Whitney says: “385 + 7. Only the ones digit changes.” Is Whitney correct? Explain.",
             work=yes_no() + fr("385 + 7 = {B}") + lines(1), a="No. 385 + 7 = 392. The tens digit changes too."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=J(47, 6, w=440, fs=34), work=fr("47 + 6 = {B}"), a="53"),
        dict(stars=1, prompt="58 + 5. Fill the ten first.", svg=rods(5, 8, add=5), work=frs("58 + 2 = {B}", "60 + 3 = {B}"), a="60; 63"),
        dict(stars=1, prompt="Complete the jumps.", svg=J(73, 9, lab=False), work=fr("73 + 9 = {B}"), a="+7, +2. 82."),
        dict(stars=2, prompt="Complete the jumps: 645 + 7.", svg=J(645, 7, lab=False, boxes=True), work=fr("645 + 7 = {B}"),
             a="+5 to 650, +2 to 652. 652."),
        dict(stars=2, prompt="378 + 5 = ? Circle the answer.", work=mc(["373", "383", "393", "3,713"]), a="b) 383"),
        dict(stars=2, prompt="Circle all that cross a 10.", work=mc(["45 + 7", "62 + 3", "238 + 6", "514 + 9"]),
             a="a), c) and d). 62 + 3 = 65 stays in the same ten."),
        dict(stars=3, prompt="Amna has 57 dh. She gets 6 dh. Then she gets 5 dh. How much money does she have now?",
             work=frs("57 + 6 = {B}", "{B} + 5 = {B}") + big("{B} dh"), a="63; 63 + 5 = 68. 68 dh.", multistep=True),
        dict(stars=3, prompt="Tiny says: “845 + 9 = 954.” Explain why Tiny is wrong.",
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
    gate="if a student cannot find the bond to the next 10 (27 + ___ = 30), run the TA pre-teach first with ten frames.",
    vocab=[("partition", "split a number into parts"), ("multiple of 10", "10, 20, 30, 40 ..."), ("number line", "a line with numbers in order")],
    words=["“How many to the next 10?”", "“How many are left to add?”", "“Which digits change? Why?”"],
    routine="Find the next 10 → split the ones → jump to the 10 → jump the rest → say the answer.",
    route=["Base 10: 25 + 7. 5 cubes fill the ten: 30. 2 left: 32.", "Number line: 418 + 7 = 418 + 2 + 5 = 425.",
           "Part-whole: split the ones under the number.", "Which digits change when we cross a ten?"],
    ido_watch=["<b>Counts on in 1s:</b> “Jump to the 10 in one go. How far is it?”", "<b>Splits 7 into 3 and 4 for 418:</b> “418 to 420 is 2. Start with 2.”"],
    talk="Partner A says: “I add 4 to get to 40.” Partner B says: “Then I add 4 more.” Swap.",
    wedo_watch=["<b>Agrees with Whitney:</b> “385 + 7. Do the ones make a new ten?”", "<b>Writes 540 at the end:</b> “The first jump ends at 540. How far is the second jump?”"],
    stuck="Go back to base 10: fill the ten frame of ones first, then count the rest.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and base 10 on the tables.",
    skip="Protect: the 2-jump number lines (★ and ★★). Leave the Explain problem until the jumps are secure.",
    exits=["355. Shows: finds the bond to 350, then adds the rest.", "True, then False (260). Shows: knows the tens digit changes."],
    show="Show the number line for 367 + 5 (+3, then +2). “Is this right? How do you know?”",
    stems="“I add ___ to get to ___. Then I add ___ more.” “___ is ___ and ___.” “The tens digit changes because ___.”",
    support="Base 10 rods and cubes, ten frames, a blank number line, a part-whole mat.",
)
finish_warm(L, WARM4, "Ten frames for box 1; base 10 for box 2; a place value chart for box 3; coins for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, multiple of 10, number line.",
                      point="10 ones make a new ten. So we add to the next multiple of 10 first: that jump makes a full ten. Then the rest is easy to add.",
                      ell="Point to 30 on the line: “30 is a multiple of 10.” Split 7 cubes into 5 and 2: “partition”. Choral, partner, alone.",
                      student="“I add 5 to get to 30. Then I add 2 more.”",
                      tier2="Base 10 and a ten frame for the ones. Fill the frame first, then count the rest.",
                      watch="Students who count on in 1s. Response: “How far to the next 10? Jump there in one go.”")

attach(L, {
    "prereq": [
        N("In this problem we find the bond to the next 10.", "27 needs 3 more to make the next ten, 30, because 7 + 3 = 10.",
          ["Look at the ones: 7.", "7 + 3 = 10.", "Write 3."], "Frame: “27 + ___ = 30.”", "Ten frame with 7 counters: how many empty?",
          "Writing 13. Response: “Only up to 30. Count the empty spaces.”", tools=[TF_T(7)]),
        N("In this problem we partition 8.", "8 is 3 and 5: the parts make the whole.", ["Start at 3.", "Count on to 8: 5.", "Write 5."],
          "Frame: “8 is 3 and ___.”", "8 cubes; break off 3.", "Writing 11. Response: “The parts make 8.”", tools=[PW_T(8, [3, "?"])]),
        N("In this problem we add a ten and ones.", "40 + 6 is 4 tens and 6 ones: 46.", ["4 tens is 40.", "6 ones.", "46."],
          "Frame: “40 + 6 = ___.”", "Rods and cubes.", "Writing 10. Response: “40 is 4 tens. Add 6 ones.”",
          stuck="Gate: if bonds to 10 are not secure, run the TA pre-teach.", tools=[BU_T(4, 6)]),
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
          "Frame: “I add 4 to get to 540.”", "Label every tick together.", "Writing 546. Response: “Add 6 in all, not 6 after 540.”",
          tools=[NL_T(536, 542, 1, jumps=[[536, 540, "+4"], [540, 542, "+2"]])]),
        N("In this problem we check Whitney.", "385 + 7 crosses 390, so the tens digit changes: 392.", ["385 + 5 = 390.", "390 + 2 = 392.", "The tens digit changed: No."],
          "Frame: “I disagree because ___.”", "Base 10: 5 ones and 5 more make a ten.", "Agreeing. Response: “Do the ones make a new ten?”",
          tools=[NL_T(385, 392, 1)]),
    ],
    "youdo": [
        N("In this problem we read 2 jumps.", "47 + 3 = 50 makes the ten, then 3 more: 53.", ["Read jump 1: +3 to 50.", "Read jump 2: +3.", "Write 53."],
          "Frame: “I add 3 to get to 50.”", "Point to each jump.", "Writing 410. Response: “Read the end of the line.”",
          tell="“Look where the jumps stop.”", tools=[NL_T(47, 53, 1)]),
        N("In this problem we fill the ten.", "58 needs 2 to make 60; 5 is 2 and 3, so 63.", ["58 + 2 = 60.", "5 = 2 + 3.", "60 + 3 = 63."],
          "Frame: “58 + 2 = 60.”", "Rods and cubes.", "Writing 513. Response: “13 ones: make a new ten.”", tell="“Fill the ten first.”", tools=[BU_T(5, 8)]),
        N("In this problem we write the jumps.", "73 is 7 from 80, so 9 is 7 and 2: 82.", ["Next 10: 80.", "73 to 80 is +7.", "9 = 7 + 2.", "80 + 2 = 82."],
          "Frame: “I add 7 to get to 80.”", "Count the ticks to 80.", "Writing +9 on jump 1. Response: “Stop at 80.”",
          tell="“The first jump stops at a 10.”", tools=[NL_T(73, 82, 1)]),
        N("In this problem we write the jumps and the numbers.", "645 is 5 from 650, so 7 is 5 and 2: 652.", ["Write 650.", "+5.", "+2.", "Write 652."],
          "Frame: “I add 5 to get to 650. Then I add 2 more.”", "Number line with every tick labeled.", "Writing 600. Response: “The next 10 after 645 is 650.”",
          tell="“The next 10 after 645 is 650, not 700.”", tools=[NL_T(645, 652, 1)]),
        N("In this problem we choose the answer.", "378 + 2 = 380, then 3 more: 383.", ["378 + 2 = 380.", "380 + 3 = 383.", "Circle b)."],
          "Frame: “378 + 5 = ___.”", "Number line.", "Circling 373 (the tens did not change). Response: “Did we cross 380?”", tell="“Check the tens digit.”",
          tools=[NL_T(378, 383, 1)]),
        N("In this problem we circle all that cross a 10.", "The ones cross a ten when they add to 10 or more: 5 + 7, 8 + 6, 4 + 9. 2 + 3 does not.",
          ["Look at the ones in each.", "Do they make 10 or more?", "Circle a), c) and d)."], "Frame: “The ones make 10 or more.”",
          "Ten frame for the ones.", "Circling only one. Response: “Check every one.”", tell="“Add the ones digits.”", tools=[TF_T(5, 7)]),
        N("In this problem we add 2 amounts.", "57 + 6 crosses 60: 63. 63 + 5 crosses no ten: 68.", ["57 + 3 = 60, + 3 = 63.", "63 + 5 = 68.", "68 dh."],
          "Pre-teach “then she gets”. Frame: “She has ___ dh now.”", "Coins: 57 dh as 50 dh, 5 dh, 1 dh, 1 dh.", "Adding only 6. Response: “She gets money 2 times.”",
          tell="“Do 1 step at a time.”", reveals="Adds across a ten in a story. Skip if overloaded.", tools=[{"k": "coins", "coins": [50, 5, 1, 1]}]),
        N("In this problem we explain Tiny's mistake.", "845 + 5 = 850, then 4 more is 854. Crossing a ten changes the tens, not the hundreds.",
          ["845 + 5 = 850.", "850 + 4 = 854.", "Tiny changed the hundreds."], "Frame: “Tiny is wrong because ___.”", "Number line 845 to 855.",
          "Agreeing with Tiny. Response: “Which digits change when we cross a ten?”", tell="“Check which digit changes.”",
          reveals="Knows which digit changes. Skip if overloaded.", tools=[NL_T(845, 855, 1)]),
    ],
    "exit": [
        N("In this problem we add with 2 jumps.", "348 is 2 from 350, so 7 = 2 + 5: 355.", ["Find 350.", "+2, +5."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 345 or 358. Note it.", reveals="Partitions and bridges the ten."),
        N("In this problem we check 2 sums.", "367 + 5 = 372 is true. 254 + 6 = 260, so 250 is false.", ["Check each one."], "Read the question aloud.",
          "Read aloud.", "Circling True for 250. Note it.", reveals="Knows the tens digit changes."),
    ],
})
