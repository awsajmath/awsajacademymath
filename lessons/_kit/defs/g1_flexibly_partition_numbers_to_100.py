"""G1 · Break apart numbers to 100 in different ways (support block; WRM Year 2 content, W33).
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
from defs._k_w09 import trk  # noqa: F401
from defs._yb43 import clk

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
    Wm(wq("Count the tens and ones.", svg.base10(2, 5), "{B}"), "25", "Count the tens and ones: 2 tens and 5 ones.", "Place value", "last month"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
    Wm(wq("What time is it?", clk(9, 30, r=50), "half past {B}"), "9", "What time is it? half past ___", "Time", "last term"),
]

L = dict(
    id="G1_Flexibly_partition_numbers_to_100", warm_h=30, check_h=46,
    tools=["bundles", "partwhole", "pvchart", "hundred"],
    grade="Grade 1",
    title="Break apart numbers to 100 in different ways",
    ican="I can split a 2-digit number into tens and ones in different ways.",
    ccss="1.NBT.B.2, 2.NBT.A.1",
    wrm="WRM Year 2 · Autumn Block 1 · Step 7",
    prereq=[
        dict(q=wq("Count the tens and ones.", TO(4, 5, s=36), "{B} tens and {B} ones"), a="4 tens and 5 ones", slide="How many tens? How many ones?"),
        dict(q=big("45 = 40 + {B}"), a="5", slide="45 = 40 + ___"),
        dict(q=wq("Write the number.", TO(3, 2, s=36), "{B}"), a="32", slide="3 tens and 2 ones. What number?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("tens", "groups of 10"), ("ones", "single cubes")],
        svg=svg.side_by_side(TO(3, 5), TO(2, 15), gap=60),
        rule="35 is 3 tens and 5 ones: 30 + 5. Break 1 ten into 10 ones: 2 tens and 15 ones: 20 + 15. It is still 35.",
        stem="___ is ___ tens and ___ ones. ___ = ___ + ___.",
    ),
    ido=[
        dict(prompt="Break apart 35 into tens and ones.", svg=tpw(3, 5, 35, [30, None]), work=big("35 = 30 + {B}"), a="5",
             notes="Count the tens: 3 tens is 30. Count the ones: 5. 35 = 30 + 5."),
        dict(prompt="1 ten is broken into 10 ones. Complete.", svg=tpw(2, 15, 35, [20, None]), work=big("35 = 20 + {B}"), a="15",
             notes="Unbundle 1 ten: now 2 tens and 15 ones. Count them all: still 35. 35 = 20 + 15."),
        dict(prompt="Complete the part-whole model.", svg=PW(46, [30, None], r=50), work=big("46 = 30 + {B}"), a="16",
             notes="46 is 4 tens and 6 ones. Use only 3 tens: 30. The other ten goes to the ones: 10 + 6 = 16."),
    ],
    wedo=[
        dict(prompt="Count the tens and ones. Complete.", svg=TO(3, 12, s=44), work=big("42 = 30 + {B}"), a="12"),
        dict(prompt="Complete the part-whole model.", svg=PW(64, [50, None], r=50), work=big("64 = 50 + {B}"), a="14"),
        dict(prompt="Bilal says: “56 = 40 + 6.” Circle True or False. Explain.", work=TF + big("56 = 40 + {B}"),
             a="False. It is 16."),
    ],
    youdo=[
        dict(stars=1, prompt="Count. Complete.", svg=TO(1, 17, s=44), work=big("27 = 10 + {B}"), a="17"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=PW(38, [20, None], r=50), work=big("38 = 20 + {B}"), a="18"),
        dict(stars=1, prompt="Break apart 45 in 2 ways.", work=big("45 = 40 + {B}") + big("45 = 30 + {B}"), a="5 · 15"),
        dict(stars=2, prompt="Break apart 63 in 2 ways.", work=big("63 = 50 + {B}") + big("63 = 40 + {B}"), a="13 · 23"),
        dict(stars=2, prompt="Circle all the ways to make 52.", work=choices(["40 + 12", "30 + 22", "50 + 20", "20 + 32"]),
             a="40 + 12, 30 + 22 and 20 + 32"),
        dict(stars=2, prompt="2 tens and 15 ones. Which number is it? Circle it.", work=mc(["215", "35", "25"]), a="b) 35"),
        dict(stars=3, prompt="Find the missing number.", work=big("81 = {B} + 21"), a="60"),
        dict(stars=3, prompt="Joud says: “2 tens and 13 ones is 213.” Circle True or False. Explain.", svg=TO(2, 13),
             work=TF + fr("2 tens and 13 ones is {B}."), a="False. It is 33."),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 53 in 2 ways.", work=big("53 = 50 + {B}") + big("53 = 40 + {B}"), a="3 · 13"),
        dict(wide=True, prompt="Luay says: “74 = 30 + 40.” Circle True or False.", work=TF, a="False. 30 + 40 = 70, not 74."),
    ],
)
L["student_intro"] = "In this lesson we will split numbers into tens and ones in different ways. The number stays the same."
finish_warm(L, WARM4, "Count on from 6 for box 1; build 8 and 8 with cubes for box 2; touch each rod, then each cube for box 3; use a geared clock for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 7 · Break apart numbers to 100 in different ways"
L["guide_url"] = "https://drive.google.com/file/d/1b3k6ZwEr5bgsLnGsuYXY9y4dSW9czTir/view"
L["guide"] = guide(
    one="A 2-digit number can be broken apart in more than one way: break 1 ten into 10 ones and the whole stays the same: “___ is ___ tens and ___ ones.”",
    dnm="unbundle a REAL ten into 10 ones: the parts change, the whole does not. 15 ones is fine: “1 ten and 17 ones is still 27.”",
    model="Bundled straws or tens rods, then a part-whole model with the same number.",
    avoid="Adding or subtracting across 10 (later). Writing digits side by side (2 tens 15 ones as “215”).",
    strands=["addition facts (fluency)", "doubling (last week)", "tens and ones (last month)", "time (last term)"],
    checks=["4 tens and 5 ones.", "45 = 40 + 5.", "3 tens and 2 ones: 32."],
    gate="if children cannot read a 2-digit number as tens and ones, stay there. Count bundles, then single straws.",
    vocab=[("partition", "split a number into parts"), ("tens", "groups of 10"), ("ones", "single cubes")],
    words=["“How many tens? How many ones?”", "“Break 1 ten. How many ones now?”", "“Is it still the same number? How do you know?”",
           "“Can you find another way?”"],
    routine="Read the number as tens and ones, write the usual way to break apart, unbundle 1 ten, count again, write the new way to break apart, say the stem.",
    route=["Read the number as tens and ones.", "Show the usual way to break apart in a part-whole model.", "Unbundle 1 ten into 10 ones.",
           "Count again: same whole, new parts (30 + 5 to 20 + 15).", "Say the stem for each way.", "Then list more ways and spot the pattern."],
    ido_watch=["<b>Thinks ones must be 9 or fewer:</b> “1 ten and 17 ones is still 27. Count them all.”", "<b>Writes 6 for 46 = 30 + ?:</b> “Where did the other ten go?”"],
    talk="Partner A takes 1 ten and swaps it for 10 ones. Partner B says the new tens and ones and checks the total.",
    wedo_watch=["<b>Agrees with Bilal:</b> “Build 40 and 6. Is it 56?”", "<b>Writes 4 for 64 = 50 + ?:</b> “64 has 6 tens. Where is the 6th ten?”"],
    stuck="Give real tens rods and ones cubes. Swap 1 rod for 10 cubes and count everything again.",
    indep="Check every child's first ★ problem within 2 minutes. Base 10 on every table. Read each question aloud.",
    skip="Protect: 2 ways to break apart with base 10. Leave 81 = ___ + 21 and Joud (★★★) until unbundling is secure.",
    exits=["53 = 50 + 3 and 53 = 40 + 13.", "False: 30 + 40 = 70."],
    show="Show 2 tens and 15 ones. “Luay says 215. What is it really? How do you know?” (35.)",
    stems="“___ is ___ tens and ___ ones.” “___ = ___ + ___.” “It is still ___ because ___.”",
    support="Base 10, bundled straws, part-whole mats, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, tens and ones.",
                      point="3 tens and 5 ones is 35. Break 1 ten into 10 ones: 2 tens and 15 ones. We did not add or take away any cubes, so it is still 35.",
                      ell="Point to a rod: “1 ten.” Point to a cube: “1 one.” Break a ten with hands apart: “break”. Students echo.",
                      student="“35 is 2 tens and 15 ones.” Choral, partner, alone.",
                      tier2="Build 35 with real rods and cubes. Swap 1 rod for 10 cubes. Count all again.",
                      watch="Children who think the number got bigger. Response: “Did we add any cubes?”")

attach(L, {
    "prereq": [
        N("In this problem we count tens and ones.", "4 rods are 4 tens; 5 cubes are 5 ones.", ["Count the rods: 4.", "Count the cubes: 5."],
          "Frame: “4 tens and 5 ones.”", "Touch each rod, then each cube.", "Counting rods as ones. Response: “Each rod is 10.”", tools=[BUN(4, 5)]),
        N("In this problem we break apart 45.", "45 is 4 tens and 5 ones: 40 + 5.", ["40 is the tens.", "5 is the ones."], "Frame: “45 = 40 + 5.”",
          "Base 10.", "Writing 4. Response: “4 tens is 40. What is left?”", tools=[PWT(45, [40, 5])]),
        N("In this problem we write the number.", "3 tens and 2 ones is 32.", ["3 tens: 30.", "2 ones: 32."], "Frame: “3 tens and 2 ones is 32.”",
          "Count in 10s, then 1s.", "Writing 23. Response: “Tens first.”", tools=[BUN(3, 2)]),
    ],
    "ido": [
        N("In this problem we break apart into tens and ones.", "3 tens is 30 and 5 ones is 5: 35 = 30 + 5.", ["Count the tens: 30.", "Count the ones: 5.", "Write 5."],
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
        N("In this problem we check Bilal.", "40 + 6 is 46, not 56. 56 = 40 + 16.", ["Build 40 + 6: 46.", "Circle False.", "56 = 40 + 16."],
          "Frame: “40 + 6 is 46, not 56.”", "Build both with base 10.", "Circling True. Response: “Count Bilal's tens and ones.”", tools=[PWT(56, [40, 16])]),
    ],
    "youdo": [
        N("In this problem we count tens and ones.", "1 ten and 17 ones: 10 + 17 = 27.", ["Count the ten: 10.", "Count the ones: 17."], "Frame: “27 is 1 ten and 17 ones.”",
          "Base 10.", "Writing 7. Response: “Count all the ones.”", tell="“More than 9 ones is OK.”", tools=[BUN(1, 17)]),
        N("In this problem we use 2 tens for 38.", "38 has 3 tens. Use 2 tens; 1 ten joins the ones: 18.", ["38 = 30 + 8.", "Break 1 ten: 20 + 18."],
          "Frame: “38 = 20 + 18.”", "Build 38, break 1 rod.", "Writing 8. Response: “Where is the 3rd ten?”", tell="“The whole stays the same.”", tools=[PWT(38, [20, 18])]),
        N("In this problem we break apart 45 in 2 ways.", "40 + 5, then break a ten: 30 + 15.", ["45 = 40 + 5.", "Break 1 ten: 30 + 15."],
          "Frame: “45 = 30 + 15.”", "Base 10.", "Writing 5 both times. Response: “30 is 1 ten less.”", tell="“1 ten less means 10 more ones.”", tools=[BUN(3, 15)]),
        N("In this problem we break apart 63 in 2 ways.", "50 + 13, and 40 + 23.", ["63 = 50 + 13.", "63 = 40 + 23."], "Frame: “63 = 40 + 23.”",
          "Base 10.", "Writing 3 and 3. Response: “How many ones now?”", tell="“Check: count it all back to 63.”", tools=[BUN(4, 23)]),
        N("In this problem we circle all the ways.", "40 + 12, 30 + 22 and 20 + 32 all make 52. 50 + 20 is 70.", ["Add each card.", "Circle every 52."],
          "Frame: “40 + 12 = 52.”", "Base 10 for each.", "Circling only 1. Response: “There may be more than 1.”", tell="“Check every card.”", tools=[BUN(4, 12)]),
        N("In this problem we read tens and ones.", "2 tens and 15 ones: 20 + 15 = 35.", ["2 tens: 20.", "15 ones.", "20 + 15 = 35."],
          "Frame: “2 tens and 15 ones is 35.”", "Base 10.", "Circling 215. Response: “Count it: 20 and 15.”", tell="“Count, do not just write the digits.”", tools=[BUN(2, 15)]),
        N("In this problem we find the tens part.", "81 = ___ + 21: 21 is 2 tens and 1 one, so the rest is 6 tens: 60.", ["81 is 8 tens and 1 one.", "21 uses 2 tens.", "6 tens left: 60."],
          "Frame: “81 = 60 + 21.”", "Build 81; take away 21.", "Writing 6. Response: “6 tens is 60.”", tell="“Count back in tens.”",
          reveals="Missing part with tens. Skip if overloaded.", tools=[PWT(81, [60, 21])]),
        N("In this problem we check Joud.", "2 tens and 13 ones: 20 + 13 = 33, not 213.", ["2 tens: 20.", "13 ones.", "20 + 13 = 33."],
          "Frame: “2 tens and 13 ones is 33.”", "Build it with base 10.", "Circling True. Response: “Count the cubes.”", tell="“Count it all.”",
          reveals="Knows digits are not just written side by side.", tools=[BUN(2, 13)]),
    ],
    "exit": [
        N("In this problem we break apart 53 in 2 ways.", "50 + 3 and 40 + 13.", ["53 = 50 + 3.", "Break a ten: 40 + 13."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3 and 3. Note it.", reveals="Standard and unbundled ways to break apart.", tools=[BUN(5, 3), BUN(4, 13)]),
        N("In this problem we check Luay.", "30 + 40 = 70, not 74.", ["Add 30 + 40.", "Circle False."], "Read the question aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Keeps the whole the same.", tools=[BUN(7, 4), PWT(74, [70, 4])]),
    ],
})

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def SPLIT(n, tens):
    """support card: n = tens*10 + the rest, by breaking tens into ones."""
    t0, o0 = divmod(n, 10)
    rest = n - tens * 10
    brk = t0 - tens
    return S([f"Build {n} with {t0} ten rods and {o0} cubes.", (f"Swap {brk} rod{'s' if brk > 1 else ''} for {10 * brk} cubes." if brk else "Keep all the rods."),
              f"Count: {tens} rods = {tens * 10}, {rest} cubes = {rest}. Still {n}."],
             [f"Draw a part-whole model: {n} on top.", f"Write {tens * 10} in one part, {rest} in the other.", f"Check: {tens * 10} + {rest} = {n}."],
             f"“We did not add or take away any cubes. {n} = {tens * 10} + {rest}.”", [BUN(tens, rest), PWT(n, [tens * 10, rest])])


SUP = {
    "prereq": [
        S(["Build 45 with 4 rods and 5 cubes.", "Touch each rod: 10, 20, 30, 40.", "Touch each cube: 5 ones."], ["Draw 4 long lines and 5 dots.", "Write 4 tens and 5 ones."], "“Each rod is 1 ten.”", [BUN(4, 5)]),
        SPLIT(45, 4),
        S(["Build 3 rods and 2 cubes.", "Count 10, 20, 30, 31, 32."], ["Draw 3 long lines and 2 dots.", "Write 32: tens first."], "“Tens first, then ones.”", [BUN(3, 2)]),
    ],
    "ido": [SPLIT(35, 3), SPLIT(35, 2), SPLIT(46, 3)],
    "wedo": [SPLIT(42, 3), SPLIT(64, 5),
             S(["Build 40 + 6: 4 rods and 6 cubes.", "Count it: 46, not 56.", "Build 56 with 4 rods: 16 cubes are needed."], ["Draw 56 in a part-whole model: 40 and 16."],
               "“40 + 6 is 46. For 56 with 4 tens we need 16 ones.”", [BUN(4, 16), PWT(56, [40, 16])])],
    "youdo": [SPLIT(27, 1), SPLIT(38, 2),
              S(["Build 45: 4 rods, 5 cubes. 45 = 40 + 5.", "Swap 1 rod for 10 cubes: 3 rods, 15 cubes.", "45 = 30 + 15."], ["Draw 2 part-whole models for 45.", "40 and 5; 30 and 15."],
                "“1 ten less means 10 more ones.”", [BUN(4, 5), BUN(3, 15)]),
              S(["Build 63: 6 rods, 3 cubes.", "Swap 1 rod: 5 rods, 13 cubes.", "Swap 1 more rod: 4 rods, 23 cubes."], ["Draw 2 part-whole models for 63.", "50 and 13; 40 and 23."],
                "“Each rod we break gives 10 more ones.”", [BUN(5, 13), BUN(4, 23)]),
              S(["Build each card with rods and cubes.", "Count each one: 52, 52, 70, 52."], ["Write the tens and ones of each card.", "Circle every 52."], "“There can be more than 1 way to make 52.”", [BUN(4, 12), BUN(3, 22), BUN(2, 32)]),
              S(["Take 2 rods and 15 cubes.", "Swap 10 cubes for 1 rod: 3 rods and 5 cubes.", "That is 35."], ["Draw 2 long lines and 15 dots.", "Ring 10 dots: 1 more ten."], "“15 ones is 1 ten and 5 ones.”", [BUN(2, 15)]),
              S(["Build 81: 8 rods, 1 cube.", "Take 21 away: 2 rods and 1 cube.", "6 rods are left: 60."], ["Draw a part-whole model: 81 on top, 21 in one part.", "Count on from 21 to 81 in tens: 60."],
                "“21 is one part. The other part is 60.”", [PWT(81, ["?", 21]), BUN(8, 1)]),
              S(["Take 2 rods and 13 cubes.", "Swap 10 cubes for 1 rod: 3 rods and 3 cubes.", "That is 33, not 213."], ["Draw 2 long lines and 13 dots.", "Ring 10 dots: 1 more ten."], "“We count tens and ones. We do not write the digits side by side.”", [BUN(2, 13)])],
    "exit": [SPLIT(53, 4),
             S(["Build 30 + 40: 3 rods and 4 rods.", "Count the rods: 70.", "74 needs 4 cubes too."], ["Draw 7 long lines.", "Count in 10s: 70."], "“30 + 40 = 70, not 74.”", [BUN(7, 0), PWT(74, [70, 4])])],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 7.", steps=["Start at 7.", "Make 10: 7 + 3.", "3 more: 13."], point="6 + 7 is 10 + 3: we move 3 to make a ten.",
        ell="Frame: “6 + 7 = 13.”", tier2="Give 2 ten frames and counters.", watch="Answering 12. Response: “Start at 7, count on 6.”", tools=[{"k": "tenframe", "count": 7, "count2": 6}],
        support=dict(concrete=["Put 7 counters in a ten frame.", "Add 6: 3 fill the frame, 3 go in the next.", "1 ten and 3: 13."], visual=["Draw a number line 7 to 13.", "Jump 3 to 10, then 3 to 13."],
                     say="“Fill the ten first, then count the rest.”", tools=[{"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}])),
    _gd(intro="In this box we double 8.", steps=["8 + 8.", "8 + 2 = 10.", "6 more: 16."], point="Double means the same again: 8 and 8 is 10 and 6.",
        ell="Frame: “Double 8 is 16.”", tier2="Show 8 cubes and 8 more.", watch="Writing 10. Response: “Count both 8s.”", tools=[{"k": "tenframe", "count": 8, "count2": 8}],
        support=dict(concrete=["Make 2 towers of 8 cubes.", "Move 2 cubes to make one tower of 10.", "10 and 6: 16."], visual=["Draw 2 rows of 8 dots.", "Ring 10, count the rest."],
                     say="“Fill the ten first.”", tools=[{"k": "tenframe", "count": 8, "count2": 8}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20.", "Count on the ones to 25.", "Write 25."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 5 ones is 25.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 2, "ones": 5}],
        support=dict(concrete=["Take 2 ten rods and 5 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 2 sticks and 5 dots.", "Count 10, 20, then the dots."],
                     say="“2 tens and 5 ones is 25.”", tools=[{"k": "bundles", "tens": 2, "ones": 5}])),
    _gd(intro="In this box we read half past 9.", steps=["The long hand points to 6: half past.", "The short hand is past 9.", "Write 9."], point="At half past, the long hand has gone half way around from 12.",
        ell="Frame: “It is half past 9.”", tier2="Use a geared clock.", watch="Writing 6 (the long hand). Response: “The short hand tells the hour.”", tools=[{"k": "clock", "time": "9:30"}],
        support=dict(concrete=["Set a geared clock to 9 o'clock.", "Turn the long hand half way around to 6.", "The short hand moves half way to 10."], visual=["Draw a clock. Shade the half the long hand went around."],
                     say="“Half past 9 is half an hour after 9 o'clock.”", tools=[{"k": "clock", "time": "9:00", "to": "9:30"}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 7], "answer": 13}],
        [{"k": "tenframe", "count": 8, "count2": 8}, {"k": "partwhole", "whole": 16, "parts": [8, 8]}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
        [{"k": "clock", "time": "9:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "timeline", "start": "9:00", "end": "9:30", "ticks": 30}],
    ],
    "prereq": [
        [{"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "arrowcards", "n": 45, "split": True}],
        [{"k": "partwhole", "whole": 45, "parts": [40, 5]}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 2}, {"k": "arrowcards", "n": 32, "split": True}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 35, "parts": [30, 5]}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}],
        [{"k": "partwhole", "whole": 35, "parts": [20, 15]}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 15}],
        [{"k": "partwhole", "whole": 46, "parts": [30, 16]}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 16}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 42, "parts": [30, 12]}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 12}],
        [{"k": "partwhole", "whole": 64, "parts": [50, 14]}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 14}],
        [{"k": "partwhole", "whole": 56, "parts": [40, 16]}, {"k": "base10", "a": 40, "b": 6, "op": "+", "cols": ["T", "O"], "answer": 46}, {"k": "bundles", "tens": 4, "ones": 16}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 27, "parts": [10, 17]}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 17}],
        [{"k": "partwhole", "whole": 38, "parts": [20, 18]}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 18}],
        [{"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 15}, {"k": "arrowcards", "n": 45, "split": True}],
        [{"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 23}, {"k": "arrowcards", "n": 63, "split": True}],
        [{"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 12}, {"k": "arrowcards", "n": 52, "split": True}],
        [{"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 15}, {"k": "arrowcards", "n": 35, "split": True}],
        [{"k": "partwhole", "whole": 81, "parts": [60, 21]}, {"k": "base10", "a": 81, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 1}],
        [{"k": "base10", "a": 33, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 13}, {"k": "arrowcards", "n": 33, "split": True}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 53, "parts": [40, 13]}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 3}],
        [{"k": "partwhole", "whole": 74, "parts": [70, 4]}, {"k": "base10", "a": 30, "b": 40, "op": "+", "cols": ["T", "O"], "answer": 70}, {"k": "bundles", "tens": 7, "ones": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}),
        ({"k": "tenframe", "count": 8, "count2": 8}, {"k": "partwhole", "whole": 16, "parts": [8, 8]}),
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}),
        ({"k": "clock", "time": "9:00", "to": "9:30"}, {"k": "clock", "time": "9:30"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}),
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 45, "parts": [40, 5]}),
        ({"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 2}),
    ],
    "ido": [
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 35, "parts": [30, 5]}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 35, "parts": [20, 15]}),
        ({"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 46, "parts": [30, 16]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 42, "parts": [30, 12]}),
        ({"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 64, "parts": [50, 14]}),
        ({"k": "base10", "a": 40, "b": 6, "op": "+", "cols": ["T", "O"], "answer": 46}, {"k": "partwhole", "whole": 56, "parts": [40, 16]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 27, "parts": [10, 17]}),
        ({"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 38, "parts": [20, 18]}),
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 13}),
        ({"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 12}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 15}),
        ({"k": "base10", "a": 81, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 81, "parts": ["?", 21]}),
        ({"k": "base10", "a": 33, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 13}),
    ],
    "exit": [
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 53, "parts": [40, 13]}),
        ({"k": "base10", "a": 30, "b": 40, "op": "+", "cols": ["T", "O"], "answer": 70}, {"k": "bundles", "tens": 7, "ones": 0}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 7, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 8, 'count2': 8}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'clock', 'time': '9:30'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 tens and ___ ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 4 and 5 (or holds up the cards): 4 tens and 5 ones', tool={'k': 'base10', 'a': 45, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 45, 'parts': [40, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 32', tool={'k': 'base10', 'a': 32, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 35, 'parts': [30, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'partwhole', 'whole': 35, 'parts': [20, 15]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'partwhole', 'whole': 46, 'parts': [30, 16]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'partwhole', 'whole': 42, 'parts': [30, 12]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'partwhole', 'whole': 64, 'parts': [50, 14]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It is 16.', tool={'k': 'partwhole', 'whole': 56, 'parts': [40, 16]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'partwhole', 'whole': 27, 'parts': [10, 17]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'partwhole', 'whole': 38, 'parts': [20, 18]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '45 = 40 + ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '45 = 30 + ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 5 and 15 (or holds up the cards): 5 · 15', tool={'k': 'base10', 'a': 45, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '63 = 50 + ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': '63 = 40 + ___.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}], correct_when='Says 13 and 23 (or holds up the cards): 13 · 23', tool={'k': 'base10', 'a': 63, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='point', prompt='Point to all the ways to make 52.', correct_when='Points to 40 + 12, 30 + 22 and 20 + 32', tool={'k': 'base10', 'a': 52, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[215, 35, 25], answer=35, correct_when='Points to or taps 35: b) 35', tool={'k': 'base10', 'a': 35, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'partwhole', 'whole': 81, 'parts': [60, 21]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It is 33.', tool={'k': 'base10', 'a': 33, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '53 = 50 + ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '53 = 40 + ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 3 and 13 (or holds up the cards): 3 · 13', tool={'k': 'partwhole', 'whole': 53, 'parts': [40, 13]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 30 + 40 = 70, not 74.', tool={'k': 'partwhole', 'whole': 74, 'parts': [70, 4]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402



# decision 7: a partly worked We Do 1 (the I Do 2 type): 47 = 40 + 7 is written and 1 ten is broken; students write the new ones part
add_problem(L, "wedo", dict(prompt="1 ten is broken into 10 ones. Complete.", svg=tpw(3, 17, 47, [30, None]),
                            work=fr("47 = 40 + 7. Break 1 ten: 3 tens and 17 ones.") + big("47 = 30 + {B}"), a="17",
                            notes="Partly worked: 47 = 40 + 7 is written and 1 ten is broken into 10 ones. Students write the ones part."),
            dict(intro="In this problem we finish the last step.", point="47 is 40 + 7. Break 1 ten: 3 tens and 17 ones. It is still 47: 47 = 30 + 17.",
                 steps=["Read the first line: 47 = 40 + 7.", "1 ten is broken: 3 tens and 17 ones.", "Students write 17."],
                 say="“1 ten is broken into 10 ones. How many ones now?”", student="“47 = 30 + 17.”",
                 ell="Frame: “47 is 3 tens and ___ ones.”", tier2="Build 47 with real rods and cubes. Swap 1 rod for 10 cubes.",
                 watch="Writing 7 (the old ones). Response: “The broken ten is 10 more ones. Count all the ones.”",
                 stuck="Reteach the prerequisite: 10 ones make 1 ten. Lay 10 cubes next to a rod: the same. Then swap them.", tools=[BUN(3, 17), PWT(47, [30, 17])]),
            dict(concrete=["Build 47 with 4 rods and 7 cubes.", "Swap 1 rod for 10 cubes: 3 rods and 17 cubes.", "Count: 30 and 17. Still 47."],
                 visual=["Draw a part-whole model: 47 on top.", "Write 30 in one part, 17 in the other."], say="“1 ten less means 10 more ones.”",
                 tools=[BUN(3, 17), PWT(47, [30, 17])]),
            best=[PWT(47, [30, 17]), {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, BUN(3, 17)],
            tools=({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, PWT(47, [30, 17])),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[7, 17, 27], answer=17,
                          correct_when='Shows 17 (the number cards): 17', tool=PWT(47, [30, 17])), at=0)
# decision 7: 3 ★ problems of one type in a row (a number = tens + ___ with a picture): 27 = 10 + ___, a new 36 = 20 + ___, 38 = 20 + ___
add_problem(L, "youdo", dict(stars=1, prompt="Count. Complete.", svg=TO(2, 16, s=44), work=big("36 = 20 + {B}"), a="16"),
            dict(intro="In this problem we count tens and ones.", point="2 tens and 16 ones: 20 + 16 = 36.", steps=["Count the tens: 20.", "Count the ones: 16.", "36 = 20 + 16."],
                 tell="“More than 9 ones is OK. Count them all.”", ell="Frame: “36 is 2 tens and 16 ones.”", tier2="Base 10.",
                 watch="Writing 6. Response: “Count all the ones.”",
                 stuck="Reteach the prerequisite: 10 ones make 1 ten. Swap a real rod for 10 cubes and count them.", tools=[BUN(2, 16)]),
            dict(concrete=["Build 36 with 3 rods and 6 cubes.", "Swap 1 rod for 10 cubes: 2 rods and 16 cubes.", "Count: 20 and 16. Still 36."],
                 visual=["Draw a part-whole model: 36 on top.", "Write 20 in one part, 16 in the other."], say="“We did not add or take away any cubes. 36 = 20 + 16.”",
                 tools=[BUN(2, 16), PWT(36, [20, 16])]),
            best=[PWT(36, [20, 16]), {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, BUN(2, 16)],
            tools=({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, PWT(36, [20, 16])),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16,
                          correct_when='Shows 16 (the number cards): 16', tool=PWT(36, [20, 16])), at=1)
set_stars(L["youdo"][3], 2)     # "Break apart 45 in 2 ways" follows as ★★, next to "Break apart 63 in 2 ways"
_U = "Reteach the prerequisite: 10 ones make 1 ten. Swap a real rod for 10 cubes and count them all."
_TO = "Reteach the prerequisite: read a number as tens and ones. Build it with rods and cubes: count the rods in 10s, then the cubes."
_PW = "Reteach the prerequisite: a part-whole model. Put the cubes for each part on a mat, then push them together: the whole."
fill_teacher(L, {
    "prereq": [("“Count the rods in 10s. Then count the cubes.”", _TO), ("“45 is 4 tens and 5 ones. 40 and ___?”", _TO),
               ("“Tens first, then ones. What number?”", "Reteach the prerequisite: count in 10s, then count on in 1s. 10, 20, 30, 31, 32.")],
    "ido": [(None, _TO), ("“Break 1 ten. How many ones now? Is it still 35?”", _U), ("“46 has 4 tens. We use 3 tens. Where does the other ten go?”", _U)],
    "wedo": [(None, None), ("“How many tens? How many ones? Count every cube.”", _U), ("“64 has 6 tens. We use 5 tens. Where is the 6th ten?”", _U),
             ("“Build 40 and 6. Is it 56?”", _PW)],
    "youdo": [(None, _U), (None, None), (None, _U), (None, _U), (None, _U), (None, _PW), (None, _U),
              (None, "Reteach the prerequisite: count in 10s from 21 to 81: 31, 41, 51, 61, 71, 81. That is 6 tens."), (None, _U)],
    "exit": [("“Read it yourself. Write 2 ways.”", _U), ("“Read it yourself. Add the tens.”", "Reteach the prerequisite: add tens. 3 rods and 4 rods is 7 rods: 70.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "a number = tens + ___" problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
