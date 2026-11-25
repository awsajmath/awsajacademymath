"""G1 · Flexibly partition numbers to 100 (support block; WRM Year 2 content, W33).
Sources: WRM Y2 Autumn Block 1 (Place value) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). A number can be split into tens and ones in more than one way: break 1 ten
into 10 ones and the whole stays the same (35 = 30 + 5 = 20 + 15). Pictures are our own: tens rods and ones cubes,
part-whole models. No adding or subtracting across 10 yet.
Test formats practised: circle all that apply, multiple choice (a, b, c), True / False with "Explain", missing number
sentences. Year build yb65."""
import svg
from lessons import coins_svg
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, W
from defs._yb01 import tens_ones
from defs.g1_partition_numbers_to_100 import PW
from defs._k_w09 import trk

BUN = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PWT = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
TO = lambda t, o, s=28: nc(tens_ones(t, o, s=s))


def tpw(t, o, whole, parts, s=24, r=50):
    """tens and ones on the left, the part-whole model on the right."""
    out = svg.side_by_side(TO(t, o, s), PW(whole, parts, r=r), gap=50)
    return W(out) if None in parts else out


WARM4 = [
    calc("6 + 7 =", "13", "Addition facts", "fluency"),
    calc("Double 8 =", "16", "Doubling", "last week"),
    Wm(wq("Count the coins.", coins_svg([10, 10, 5]), "{B} dirhams"), "25 dirhams", "Count the coins: 10 dh, 10 dh, 5 dh.", "Money", "last month"),
    Wm(wq("Count in 10s. What comes next?", trk([30, 40, 50, None], cell=70, h=60, fs=30)), "60", "30, 40, 50, ___", "Count in 10s", "last term"),
]

L = dict(
    id="G1_Flexibly_partition_numbers_to_100", warm_h=30, check_h=46,
    tools=["bundles", "partwhole", "pvchart", "hundred"],
    grade="Grade 1",
    title="Flexibly partition numbers to 100",
    ican="I can split a 2-digit number into tens and ones in different ways.",
    ccss="",
    wrm="WRM Year 2 · Autumn Block 1 · Step 7",
    prereq=[
        dict(q=wq("Count the tens and ones.", TO(4, 5), "{B} tens and {B} ones"), a="4 tens and 5 ones", slide="How many tens? How many ones?"),
        dict(q=big("45 = 40 + {B}"), a="5", slide="45 = 40 + ___"),
        dict(q=wq("Write the number.", TO(3, 2), "{B}"), a="32", slide="3 tens and 2 ones. What number?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("tens", "groups of 10"), ("ones", "single cubes")],
        svg=svg.side_by_side(TO(3, 5), TO(2, 15), gap=60),
        rule="35 is 3 tens and 5 ones: 30 + 5. Break 1 ten into 10 ones: 2 tens and 15 ones: 20 + 15. It is still 35.",
        stem="___ is ___ tens and ___ ones. ___ = ___ + ___.",
    ),
    ido=[
        dict(prompt="Partition 35 into tens and ones.", svg=tpw(3, 5, 35, [30, None]), work=big("35 = 30 + {B}"), a="5",
             notes="Count the tens: 3 tens is 30. Count the ones: 5. 35 = 30 + 5."),
        dict(prompt="1 ten is broken into 10 ones. Complete.", svg=tpw(2, 15, 35, [20, None]), work=big("35 = 20 + {B}"), a="15",
             notes="Unbundle 1 ten: now 2 tens and 15 ones. Count them all: still 35. 35 = 20 + 15."),
        dict(prompt="Complete the part-whole model.", svg=PW(46, [30, None], r=50), work=big("46 = 30 + {B}"), a="16",
             notes="46 is 4 tens and 6 ones. Use only 3 tens: 30. The other ten goes to the ones: 10 + 6 = 16."),
    ],
    wedo=[
        dict(prompt="Count the tens and ones. Complete.", svg=TO(3, 12), work=big("42 = 30 + {B}"), a="12"),
        dict(prompt="Complete the part-whole model.", svg=PW(64, [50, None], r=50), work=big("64 = 50 + {B}"), a="14"),
        dict(prompt="Tiny says: “56 = 40 + 6.” Circle True or False. Explain.", work=TF + big("56 = 40 + {B}"),
             a="False. 40 + 6 = 46. 56 = 40 + 16."),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Complete.", svg=TO(1, 17), work=big("27 = 10 + {B}"), a="17"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=PW(38, [20, None], r=50), work=big("38 = 20 + {B}"), a="18"),
        dict(stars=1, prompt="Partition 45 in 2 ways.", work=big("45 = 40 + {B}") + big("45 = 30 + {B}"), a="5 · 15"),
        dict(stars=2, prompt="Partition 63 in 2 ways.", work=big("63 = 50 + {B}") + big("63 = 40 + {B}"), a="13 · 23"),
        dict(stars=2, prompt="Circle all the ways to make 52.", work=choices(["40 + 12", "30 + 22", "50 + 20", "20 + 32"]),
             a="40 + 12, 30 + 22 and 20 + 32"),
        dict(stars=2, prompt="2 tens and 15 ones. Which number is it? Circle it.", work=mc(["215", "35", "25"]), a="b) 35"),
        dict(stars=3, prompt="Find the missing number.", work=big("81 = {B} + 21"), a="60"),
        dict(stars=3, prompt="Tiny says: “2 tens and 13 ones is 213.” Circle True or False. Explain.", svg=TO(2, 13),
             work=TF + fr("2 tens and 13 ones is {B}."), a="False. 20 + 13 = 33."),
    ],
    exit=[
        dict(wide=True, prompt="Partition 53 in 2 ways.", work=big("53 = 50 + {B}") + big("53 = 40 + {B}"), a="3 · 13"),
        dict(wide=True, prompt="Tiny says: “74 = 30 + 40.” Circle True or False.", work=TF, a="False. 30 + 40 = 70, not 74."),
    ],
)
L["student_intro"] = "In this lesson we will split numbers into tens and ones in different ways. The number stays the same."
finish_warm(L, WARM4, "Count on from 6 for box 1; build 8 and 8 with cubes for box 2; touch each coin for box 3; use a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 7 · Flexibly partition numbers to 100"
L["guide_url"] = "https://drive.google.com/file/d/1b3k6ZwEr5bgsLnGsuYXY9y4dSW9czTir/view"
L["guide"] = guide(
    one="A 2-digit number can be partitioned in more than one way: break 1 ten into 10 ones and the whole stays the same: “___ is ___ tens and ___ ones.”",
    dnm="unbundle a REAL ten into 10 ones: the parts change, the whole does not. 15 ones is fine: “1 ten and 17 ones is still 27.”",
    model="Bundled straws or tens rods, then a part-whole model with the same number.",
    avoid="Adding or subtracting across 10 (later). Writing digits side by side (2 tens 15 ones as “215”).",
    strands=["addition facts (fluency)", "doubling (last week)", "money (last month)", "count in 10s (last term)"],
    checks=["4 tens and 5 ones.", "45 = 40 + 5.", "3 tens and 2 ones: 32."],
    gate="if children cannot read a 2-digit number as tens and ones, stay there. Count bundles, then single straws.",
    vocab=[("partition", "split a number into parts"), ("tens", "groups of 10"), ("ones", "single cubes")],
    words=["“How many tens? How many ones?”", "“Break 1 ten. How many ones now?”", "“Is it still the same number? How do you know?”",
           "“Can you find another way?”"],
    routine="Read the number as tens and ones, write the usual partition, unbundle 1 ten, count again, write the new partition, say the stem.",
    route=["Read the number as tens and ones.", "Show the usual partition in a part-whole model.", "Unbundle 1 ten into 10 ones.",
           "Count again: same whole, new parts (30 + 5 to 20 + 15).", "Say the stem for each way.", "Then list more ways and spot the pattern."],
    ido_watch=["<b>Thinks ones must be 9 or fewer:</b> “1 ten and 17 ones is still 27. Count them all.”", "<b>Writes 6 for 46 = 30 + ?:</b> “Where did the other ten go?”"],
    talk="Partner A takes 1 ten and swaps it for 10 ones. Partner B says the new tens and ones and checks the total.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Build 40 and 6. Is it 56?”", "<b>Writes 4 for 64 = 50 + ?:</b> “64 has 6 tens. Where is the 6th ten?”"],
    stuck="Give real tens rods and ones cubes. Swap 1 rod for 10 cubes and count everything again.",
    indep="Check every child's first ★ problem within 2 minutes. Base 10 on every table. Read each question aloud.",
    skip="Protect: 2 ways to partition with base 10. Leave 81 = ___ + 21 and Tiny (★★★) until unbundling is secure.",
    exits=["53 = 50 + 3 and 53 = 40 + 13.", "False: 30 + 40 = 70."],
    show="Show 2 tens and 15 ones. “Tiny says 215. What is it really? How do you know?” (35.)",
    stems="“___ is ___ tens and ___ ones.” “___ = ___ + ___.” “It is still ___ because ___.”",
    support="Base 10, bundled straws, part-whole mats, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, tens and ones.",
                      point="3 tens and 5 ones is 35. Break 1 ten into 10 ones: 2 tens and 15 ones. We did not add or take away any cubes, so it is still 35.",
                      ell="Point to a rod: “1 ten.” Point to a cube: “1 one.” Break a ten with hands apart: “break”. Students echo.",
                      student="“35 is 2 tens and 15 ones.” Choral, partner, alone.",
                      tier2="Build 35 with real rods and cubes. Swap 1 rod for 10 cubes. Count all again.",
                      watch="Children who think the number got bigger. Response: “Did we add any cubes?”")

attach(L, {
    "prereq": [
        N("In this problem we count tens and ones.", "4 rods are 4 tens; 5 cubes are 5 ones.", ["Count the rods: 4.", "Count the cubes: 5."],
          "Frame: “4 tens and 5 ones.”", "Touch each rod, then each cube.", "Counting rods as ones. Response: “Each rod is 10.”", tools=[BUN(4, 5)]),
        N("In this problem we partition 45.", "45 is 4 tens and 5 ones: 40 + 5.", ["40 is the tens.", "5 is the ones."], "Frame: “45 = 40 + 5.”",
          "Base 10.", "Writing 4. Response: “4 tens is 40. What is left?”", tools=[PWT(45, [40, 5])]),
        N("In this problem we write the number.", "3 tens and 2 ones is 32.", ["3 tens: 30.", "2 ones: 32."], "Frame: “3 tens and 2 ones is 32.”",
          "Count in 10s, then 1s.", "Writing 23. Response: “Tens first.”", tools=[BUN(3, 2)]),
    ],
    "ido": [
        N("In this problem we partition into tens and ones.", "3 tens is 30 and 5 ones is 5: 35 = 30 + 5.", ["Count the tens: 30.", "Count the ones: 5.", "Write 5."],
          "Frame: “35 is 3 tens and 5 ones.”", "Build 35 with base 10.", "Writing 3. Response: “How many ones?”",
          say="“How many tens? How many ones?”", tools=[BUN(3, 5)]),
        N("In this problem we break a ten.", "1 ten is now 10 ones: 2 tens and 15 ones. We still have 35.", ["Count the tens: 20.", "Count the ones: 15.", "35 = 20 + 15."],
          "Frame: “35 is 2 tens and 15 ones.”", "Swap a real rod for 10 cubes.", "Writing 5. Response: “Count ALL the ones.”", tools=[BUN(2, 15)]),
        N("In this problem we use 3 tens for 46.", "46 has 4 tens. Use 3 tens (30); the 4th ten joins the ones: 16.", ["46 is 40 + 6.", "Break 1 ten: 30 + 16."],
          "Frame: “46 = 30 + 16.”", "Build 46, then break 1 rod.", "Writing 6. Response: “Where did the other ten go?”", tools=[PWT(46, [30, 16])]),
    ],
    "wedo": [
        N("In this problem we count tens and ones.", "3 tens and 12 ones: 30 + 12 = 42.", ["Count the tens: 30.", "Count the ones: 12."],
          "Frame: “42 is 3 tens and 12 ones.”", "Base 10.", "Writing 2. Response: “Count every cube.”", tools=[BUN(3, 12)]),
        N("In this problem we use 5 tens for 64.", "64 is 6 tens and 4 ones. Use 5 tens; 1 ten joins the ones: 14.", ["64 = 60 + 4.", "Break 1 ten: 50 + 14."],
          "Frame: “64 = 50 + 14.”", "Build 64, break 1 rod.", "Writing 4. Response: “Where is the 6th ten?”", tools=[PWT(64, [50, 14])]),
        N("In this problem we check Tiny.", "40 + 6 is 46, not 56. 56 = 40 + 16.", ["Build 40 + 6: 46.", "Circle False.", "56 = 40 + 16."],
          "Frame: “40 + 6 is 46, not 56.”", "Build both with base 10.", "Circling True. Response: “Count Tiny's tens and ones.”", tools=[PWT(56, [40, 16])]),
    ],
    "youdo": [
        N("In this problem we count tens and ones.", "1 ten and 17 ones: 10 + 17 = 27.", ["Count the ten: 10.", "Count the ones: 17."], "Frame: “27 is 1 ten and 17 ones.”",
          "Base 10.", "Writing 7. Response: “Count all the ones.”", tell="“More than 9 ones is OK.”", tools=[BUN(1, 17)]),
        N("In this problem we use 2 tens for 38.", "38 has 3 tens. Use 2 tens; 1 ten joins the ones: 18.", ["38 = 30 + 8.", "Break 1 ten: 20 + 18."],
          "Frame: “38 = 20 + 18.”", "Build 38, break 1 rod.", "Writing 8. Response: “Where is the 3rd ten?”", tell="“The whole stays the same.”", tools=[PWT(38, [20, 18])]),
        N("In this problem we partition 45 in 2 ways.", "40 + 5, then break a ten: 30 + 15.", ["45 = 40 + 5.", "Break 1 ten: 30 + 15."],
          "Frame: “45 = 30 + 15.”", "Base 10.", "Writing 5 both times. Response: “30 is 1 ten less.”", tell="“1 ten less means 10 more ones.”", tools=[BUN(3, 15)]),
        N("In this problem we partition 63 in 2 ways.", "50 + 13, and 40 + 23.", ["63 = 50 + 13.", "63 = 40 + 23."], "Frame: “63 = 40 + 23.”",
          "Base 10.", "Writing 3 and 3. Response: “How many ones now?”", tell="“Check: count it all back to 63.”", tools=[BUN(4, 23)]),
        N("In this problem we circle all the ways.", "40 + 12, 30 + 22 and 20 + 32 all make 52. 50 + 20 is 70.", ["Add each card.", "Circle every 52."],
          "Frame: “40 + 12 = 52.”", "Base 10 for each.", "Circling only 1. Response: “There may be more than 1.”", tell="“Check every card.”", tools=[BUN(4, 12)]),
        N("In this problem we read tens and ones.", "2 tens and 15 ones: 20 + 15 = 35.", ["2 tens: 20.", "15 ones.", "20 + 15 = 35."],
          "Frame: “2 tens and 15 ones is 35.”", "Base 10.", "Circling 215. Response: “Count it: 20 and 15.”", tell="“Count, do not just write the digits.”", tools=[BUN(2, 15)]),
        N("In this problem we find the tens part.", "81 = ___ + 21: 21 is 2 tens and 1 one, so the rest is 6 tens: 60.", ["81 is 8 tens and 1 one.", "21 uses 2 tens.", "6 tens left: 60."],
          "Frame: “81 = 60 + 21.”", "Build 81; take away 21.", "Writing 6. Response: “6 tens is 60.”", tell="“Count back in tens.”",
          reveals="Missing part with tens. Skip if overloaded.", tools=[PWT(81, [60, 21])]),
        N("In this problem we check Tiny.", "2 tens and 13 ones: 20 + 13 = 33, not 213.", ["2 tens: 20.", "13 ones.", "20 + 13 = 33."],
          "Frame: “2 tens and 13 ones is 33.”", "Build it with base 10.", "Circling True. Response: “Count the cubes.”", tell="“Count it all.”",
          reveals="Knows digits are not just written side by side.", tools=[BUN(2, 13)]),
    ],
    "exit": [
        N("In this problem we partition 53 in 2 ways.", "50 + 3 and 40 + 13.", ["53 = 50 + 3.", "Break a ten: 40 + 13."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3 and 3. Note it.", reveals="Standard and unbundled partitions."),
        N("In this problem we check Tiny.", "30 + 40 = 70, not 74.", ["Add 30 + 40.", "Circle False."], "Read the question aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Keeps the whole the same."),
    ],
})
