"""Grade 2 · Partition numbers to 100 (G2 W03, support block).
Sources: WRM Y3 Autumn Block 1 (Place value) Step 2 and its Guide D teaching guide (Curriculum Hub).
A 2-digit number is made of a value of tens and a value of ones (53 = 50 + 3, not 5 + 3), and it can be partitioned in
more than one way by breaking a ten into 10 ones (53 = 40 + 13 = 20 + 33). Models: base 10 beside a big part-whole
model, then numbers only. Write it both ways: 50 + 3 = 53 and 53 = 50 + 3. No numbers over 100, no column methods.
Test formats practised: 4-option multiple choice, "circle all", True / False, "Explain". Year build yb75."""
import svg
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pwb, nc, W, trk,
                        B10_T, PW_T, PV_T)
from lessons import coins_svg

B = lambda t, o, s=17: nc(svg.base10(t, o, s=s))
BPW = lambda t, o, whole, parts, s=15, r=50: W(svg.side_by_side(B(t, o, s), pwb(whole, parts, r=r), gap=36))

WARM4 = [
    calc("60 + 10 =", "70", "Add tens", "fluency"),
    calc("50 + 10 + 10 =", "70", "Add tens", "fluency"),
    Wm(wq("Find the total.", coins_svg([10, 10, 5], grade="Grade 2"), "{B} dh"), "25 dh", "Find the total: 10, 10 and 5 dh.", "Money", "last term"),
    Wm(wq("Count in 10s.", trk([30, 40, 50, None], cell=80, h=64, fs=32)), "60", "30, 40, 50, ___", "Counting", "last week"),
]

L = dict(
    id="G2_Partition_numbers_to_100", warm_h=30, check_h=46,
    tools=["partwhole", "bundles", "pvchart", "numbertrack"],
    grade="Grade 2",
    title="Partition numbers to 100",
    ican="I can partition a number to 100 in more than one way.",
    ccss="2.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 3 · Autumn Block 1 · Step 2",
    prereq=[
        dict(q=wq("How many tens?", B(4, 7, 15), "{B} tens"), a="4 tens", slide="47: how many tens?"),
        dict(q=wq("Find the missing part.", pwb(20, [None, 5], r=40)), a="15", slide="The whole is 20. One part is 5. What is the other part?"),
        dict(q=wq("What are 6 tens worth?", B(6, 0, 15), "{B}"), a="60", slide="What are 6 tens worth?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("whole", "all of it: 53"), ("part", "a piece of the whole: 50 or 3")],
        svg=BPW(5, 3, 53, [50, 3]),
        rule="53 has 5 tens and 3 ones. 53 = 50 + 3. The 5 is worth 50.",
        stem="The whole is ___. One part is ___. The other part is ___.",
    ),
    ido=[
        dict(prompt="Partition 32 into tens and ones.", svg=BPW(3, 2, 32, [None, None]), work=fr("32 = {B} + {B}"), a="30 and 2; 32 = 30 + 2",
             notes="3 rods are 3 tens: worth 30. 2 cubes are 2 ones. Write 30 and 2. Say it both ways: “30 + 2 = 32” and “32 = 30 + 2.”"),
        dict(prompt="Break 1 ten into 10 ones. Partition 53 a new way.", svg=BPW(4, 13, 53, [40, None]), work=fr("53 = 40 + {B}"), a="13",
             notes="Start with 5 tens 3 ones. Break 1 ten into 10 ones: now 4 tens and 13 ones. 53 = 40 + 13. Same whole, new parts."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=BPW(6, 5, 65, [None, None]), a="60 and 5"),
        dict(prompt="Write it 2 ways.", work=frs("{B} + 8 = 78", "78 = 70 + {B}"), a="70; 8"),
        dict(prompt="Partition 34 a different way.", svg=BPW(2, 14, 34, [20, None]), work=fr("34 = 20 + {B}"), a="14"),
        dict(prompt="Tiny says: “43 = 4 + 3.” Circle True or False.", work=TF, a="False. 43 = 40 + 3. The 4 is worth 40."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=BPW(4, 6, 46, [None, None]), a="40 and 6"),
        dict(stars=1, prompt="Find the missing part.", svg=pwb(91, [90, None], r=56), work=fr("91 = 90 + {B}"), a="1"),
        dict(stars=1, prompt="Find the whole.", svg=pwb(None, [70, 4], r=56), work=fr("70 + 4 = {B}"), a="74"),
        dict(stars=2, prompt="Which is the same as 58? Circle.", work=mc(["5 + 8", "50 + 8", "80 + 5", "58 + 10"]), a="b) 50 + 8"),
        dict(stars=2, prompt="Find the missing numbers.", work=frs("62 = 50 + {B}", "62 = {B} + 32"), a="12; 30"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("45 = 30 + 15", "45 = 20 + 15", "45 = 35 + 10"), a="True; False (35); True"),
        dict(stars=3, prompt="Find 3 ways to partition 45.", work=frs("45 = 40 + {B}", "45 = 30 + {B}", "45 = 20 + {B}"), a="5; 15; 25", multistep=True),
        dict(stars=3, prompt="Explain why 26 = 10 + 16 is true.", svg=B(1, 16, 15), work=fr("1 ten and {B} ones make {B}."),
             a="1 ten and 16 ones make 26: 16 ones is 1 ten and 6 ones, so 10 + 16 = 2 tens 6 ones = 26.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Partition 67.", work=frs("67 has {B} tens and {B} ones.", "67 = {B} + {B}"), a="6 tens 7 ones; 60 + 7"),
        dict(wide=True, prompt="Partition 67 a different way.", work=fr("67 = 50 + {B}"), a="17"),
    ],
)
L["student_intro"] = "In this lesson we will partition numbers to 100 into tens and ones. We find more than 1 way."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 2 · Partition numbers to 100"
L["guide_url"] = "https://drive.google.com/file/d/1hbi0u4QvELpiMTMpBcoWdwG_VyT3JZta/view"
L["guide"] = guide(
    one="A 2-digit number is a value of tens and a value of ones and can be partitioned in more than one way: “There are ___ tens and ___ ones. The whole is ___, one part is ___, the other part is ___.”",
    dnm="digits carry value: 53 = 50 + 3, not 5 + 3. Break a ten into 10 ones for a new partition: 53 = 40 + 13.",
    model="Base 10 beside a big part-whole model; then the part-whole model and numbers only.",
    avoid="Column or expanded written methods; numbers over 100.",
    strands=["add tens (fluency)", "add tens (fluency)", "money (last term)", "count in 10s (last week)"],
    checks=["47 is 4 tens 7 ones.", "20 = 15 + 5.", "6 tens = 60."],
    gate="if a child says “32 is 3 and 2”, stop: build 34 in base 10 and name 3 tens = 30 and 4 ones = 4 before any part-whole work.",
    vocab=[("partition", "split into parts"), ("whole", "all of it"), ("part", "a piece of the whole")],
    words=["“How many tens? How many ones?”", "“What is this digit worth?”", "“Show me 53 = 50 + 3 with base 10.”", "“Can you partition it a different way?”"],
    routine="Build it, say the value, write the addition, break a ten, say the new parts.",
    route=["Add tens: 60 + 10, 50 + 10 + 10.", "Read a number as tens and ones.", "Standard partition in a part-whole model: 50 and 3.",
           "Write it both ways: 50 + 3 = 53, 53 = 50 + 3.", "Break a ten for a new partition: 53 = 40 + 13.", "Find all ways (45 = 40 + 5 = 30 + 15 ...)."],
    ido_watch=["<b>Writes 3 and 2 for 32:</b> “3 and 2 make 5. What are 3 rods worth?”", "<b>Thinks 53 lost value:</b> “Count the cubes again: 13 ones.”"],
    talk="Partner A builds a number. Partner B breaks 1 ten into 10 ones and says the new parts. Swap.",
    wedo_watch=["<b>Writes 34 = 20 + 4:</b> “Count the ones: 14.”", "<b>Agrees with Tiny:</b> “4 + 3 is 7, not 43.”"],
    stuck="Give base 10 and a part-whole mat. Forced choice: “Is this part 40 or 4?”",
    indep="Check every student's first ★ problem within 2 minutes. Base 10 and part-whole mats on the tables.",
    skip="Protect: standard partition with base 10 (★). Leave the Explain item until breaking a ten is secure.",
    exits=["6 tens 7 ones; 60 + 7. Shows: digit values.", "17. Shows: a non-standard partition."],
    show="Show 43 = 4 + 3. “What mistake is here? How do you know?”",
    stems="“There are ___ tens and ___ ones.” “The whole is ___, one part is ___.” “I broke 1 ten into 10 ones, so ___ = ___ + ___.”",
    support="Base 10, a part-whole mat, a T | O place value chart.",
)
finish_warm(L, WARM4, "Tens rods for boxes 1 and 2; coins for box 3; a 100 square for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, whole and part.",
                      point="The 5 in 53 stands for 5 rods, 5 tens, so it is worth 50. The parts are 50 and 3 because the rods and cubes together make 53.",
                      ell="Point to the rods: “tens, 50”. Point to the cubes: “ones, 3”. Students echo the stem.",
                      student="“The whole is 53. One part is 50. The other part is 3.” Choral, partner, alone.",
                      tier2="Build 53 on a part-whole mat: rods in one part, cubes in the other.",
                      watch="Students who write 5 and 3. Response: “5 and 3 make 8. What are 5 tens worth?”")

attach(L, {
    "prereq": [
        N("In this problem we read tens.", "4 rods: 4 tens (and 7 ones).", ["Count the rods.", "Count the cubes."], "Frame: “4 tens and 7 ones.”",
          "Real base 10.", "Writing 7 tens. Response: “Rods are tens.”", stuck="Gate: if this is not secure, run the TA pre-teach.", tools=[B10_T(47)]),
        N("In this problem we find a missing part.", "20 − 5 = 15.", ["The whole is 20.", "20 − 5 = 15."], "Frame: “The other part is 15.”",
          "Counters on a part-whole mat.", "Writing 25. Response: “A part is smaller than the whole.”", tools=[PW_T(20, ["?", 5])]),
        N("In this problem we find the value of tens.", "6 tens: 10, 20 ... 60.", ["Count 6 rods in 10s."], "Frame: “6 tens is worth 60.”",
          "Count rods in 10s.", "Writing 6. Response: “Count in tens.”", tools=[B10_T(60)]),
    ],
    "ido": [
        N("In this problem we partition 32.", "3 rods are worth 30, 2 cubes are worth 2. 32 = 30 + 2.", ["Count the rods: 30.", "Count the cubes: 2.", "Write the parts."],
          "Frame: “The whole is 32. One part is 30. The other part is 2.”", "Move rods and cubes into the parts on a mat.",
          "Writing 3 and 2. Response: “Does 3 + 2 make 32?”", say="“What is this digit worth?”", tools=[PW_T(32, [30, 2])]),
        N("In this problem we break a ten.", "1 ten becomes 10 ones: 4 tens and 13 ones. The whole is still 53.", ["Break 1 rod into 10 cubes.", "Count: 40 and 13.", "53 = 40 + 13."],
          "Frame: “I broke 1 ten into 10 ones.”", "Swap a real rod for 10 cubes.", "Writing 3 (old ones). Response: “Count the ones now.”",
          student="“53 = 40 + 13.”", tools=[B10_T(53)]),
    ],
    "wedo": [
        N("In this problem we complete a model.", "6 tens 5 ones: 60 and 5.", ["Count rods: 60.", "Count cubes: 5."], "Partners say the stem.",
          "Base 10.", "Writing 6 and 5. Response: “6 tens is 60.”", tools=[PW_T(65, [60, 5])]),
        N("In this problem we write it 2 ways.", "70 + 8 = 78 and 78 = 70 + 8: the = means the same.", ["Find the tens: 70.", "Find the ones: 8."],
          "Frame: “78 = 70 + 8.”", "Place value chart.", "Writing 7. Response: “What is the 7 worth?”", tools=[PV_T(78, ["T", "O"])]),
        N("In this problem we partition 34 a new way.", "2 tens 14 ones: 34 = 20 + 14.", ["Count the rods: 20.", "Count the cubes: 14."], "Frame: “34 = 20 + 14.”",
          "Swap a rod for 10 cubes.", "Writing 4. Response: “Count every cube.”", tools=[B10_T(34)]),
        N("In this problem we check Tiny.", "4 + 3 = 7, not 43. 43 = 40 + 3. False.", ["What is 4 worth? 40.", "Circle False."], "Frame: “The 4 is worth 40.”",
          "Build 43.", "Circling True. Response: “Add 4 + 3. Is it 43?”", tools=[B10_T(43)]),
    ],
    "youdo": [
        N("In this problem we complete a model.", "40 and 6.", ["Rods: 40.", "Cubes: 6."], "Frame: “The whole is 46.”", "Base 10.",
          "Writing 4 and 6. Response: “4 tens is 40.”", tell="“Write the value.”", tools=[PW_T(46, [40, 6])]),
        N("In this problem we find a missing part.", "91 − 90 = 1.", ["Whole 91, part 90.", "Other part: 1."], "Frame: “91 = 90 + 1.”", "Base 10.",
          "Writing 9. Response: “90 + 9 is 99.”", tell="“What makes 91?”", tools=[PW_T(91, [90, "?"])]),
        N("In this problem we find the whole.", "70 + 4 = 74.", ["Put the parts together."], "Frame: “70 + 4 = 74.”", "Base 10.",
          "Writing 11. Response: “70 is 7 tens.”", tell="“Add the parts.”", tools=[PW_T("?", [70, 4])]),
        N("In this problem we choose.", "58 is 5 tens 8 ones: 50 + 8.", ["Find the tens value.", "Circle b)."], "Frame: “58 = 50 + 8.”", "Base 10.",
          "Circling a) 5 + 8. Response: “5 + 8 is 13.”", tell="“Digits have value.”", tools=[B10_T(58)]),
        N("In this problem we find missing numbers.", "62 = 50 + 12; 62 = 30 + 32.", ["62 − 50 = 12.", "62 − 32 = 30."], "Frame: “62 = ___ + ___.”",
          "Base 10: break a ten.", "Writing 2. Response: “50 + 2 is 52.”", tell="“Break a ten.”", tools=[B10_T(62)]),
        N("In this problem we check partitions.", "30 + 15 = 45 True; 20 + 15 = 35 False; 35 + 10 = 45 True.", ["Add each.", "Circle."],
          "Frame: “This is false because ___.”", "Base 10.", "Circling True for 20 + 15. Response: “Add it.”", tell="“Add the parts.”", tools=[B10_T(45)]),
        N("In this problem we find 3 ways.", "45 = 40 + 5 = 30 + 15 = 20 + 25: 1 less ten means 10 more ones.", ["45 − 40.", "45 − 30.", "45 − 20."],
          "Frame: “45 = ___ + ___.”", "Break rods into cubes.", "Writing 5 every time. Response: “Count the ones now.”",
          tell="“Each time, 1 ten moves to the ones.”", reveals="Sees the pattern. Skip if overloaded.", tools=[B10_T(45)]),
        N("In this problem we explain.", "16 ones is 1 ten and 6 ones. With the 1 ten: 2 tens 6 ones = 26.", ["Count the ones: 16.", "Make a ten from 10 ones.", "Write why."],
          "Frame: “1 ten and 16 ones make 26.”", "Base 10.", "Saying 1 + 16 = 17. Response: “The 1 is a ten: 10.”",
          tell="“Use the base 10.”", reveals="Explains a non-standard partition. Skip if overloaded.", tools=[B10_T(26)]),
    ],
    "exit": [
        N("In this problem we partition 67.", "6 tens 7 ones; 60 + 7.", ["Tens then ones."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 6 + 7. Note it.", reveals="Digit values."),
        N("In this problem we partition 67 a different way.", "17.", ["67 − 50."], "Read the question aloud.", "Read aloud.",
          "Writing 7. Note it.", reveals="A non-standard partition."),
    ],
})
