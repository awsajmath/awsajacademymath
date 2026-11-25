"""Grade 4 · Add and subtract decimals across 1.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 3 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). To cross 1 we bridge through it, the same way we bridge 10 with whole numbers: complete to 1, then add
the rest (0.8 + 0.5: 0.8 + 0.2 = 1, 1 + 0.3 = 1.3); to subtract, take away down to 1, then the rest (1.3 − 0.7: 1.3 −
0.3 = 1, 1 − 0.4 = 0.6). 10 tenths make 1 whole, so 0.8 + 0.5 is never 0.13. With hundredths, partition the second
number so one part makes 1 (0.78 + 0.47 = 0.78 + 0.22 + 0.25). No column algorithm. Pictures are our own: ten frames of
tenth counters, number lines with 2 labeled jumps and 1 marked in red, part-whole models. Test formats practiced:
multiple choice, "circle all that apply", True / False with "Explain", a multi-step word problem with its own working
grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, tframes, hops, pwhole, W,
                        RED, BLU)

TF10 = lambda a, b: {"k": "tenframe", "count": a, "frames": 2, "count2": b}
NL = lambda a, b, jumps=None: dict({"k": "numberline", "from": a, "to": b, "step": 0.1}, **({"jumps": jumps} if jumps else {}))
PW = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}


def bridge(a, b, add=True, lo=0, hi=2, boxes=False):
    """a number line from lo to hi in tenths with 1 marked in red and the 2 jumps through 1 (a to 1, then the rest)."""
    if add:
        j = [(a, 1, None if boxes else f"+ {1 - a:.1f}"), (1, a + b, None if boxes else f"+ {a + b - 1:.1f}")]
    else:
        j = [(a, 1, None if boxes else f"− {a - 1:.1f}"), (1, a - b, None if boxes else f"− {1 - (a - b):.1f}")]
    return hops(lo, hi, 0.1, jumps=j, label_list=[lo, lo + 0.5, 1, 1.5, hi] if hi - lo == 2 else [lo, 1, hi], mark=[1])


WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    calc("0.3 + 0.5 =", "0.8", "Add decimals", "last week"),
    Wm(wq("Round 4.7 to the nearest whole number.") + fr("{B}"), "5", "Round 4.7 to the nearest whole number.", "Rounding", "last month"),
    dict(q='<p class="big">4,000 − 1,235</p>', a="2,765", slide="4,000 − 1,235 = ___ (column method)", strand="Subtract 4-digit numbers",
         when="last term", calc=True),
]

L = dict(
    id="G4_Add_and_subtract_decimals_across_1", warm_h=30, check_h=46,
    tools=["numberline", "tenframe", "partwhole", "decimalgrid"],
    grade="Grade 4",
    title="Add and subtract decimals across 1",
    ican="I can add and subtract decimals across 1. I make 1 first, then do the rest.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 3",
    prereq=[
        dict(q=wq("Complete to make 1.") + fr("0.8 + {B} = 1"), a="0.2", slide="0.8 + ___ = 1"),
        dict(q=wq("Make 10 first.") + big("8 + 5 = {B}"), a="13", slide="8 + 5 = ___ (make 10 first)"),
        dict(q=wq("Complete the part-whole model.", pwhole("0.5", ["0.2", None])), a="0.3", slide="0.5 is 0.2 and ___"),
    ],
    intro=dict(
        vocab=[("complement", "the number that makes 1: 0.8 and 0.2"), ("partition", "split a number into parts"),
               ("whole", "1 whole is 10 tenths")],
        svg=tframes([[(8, RED), (2, BLU)], [(3, BLU)]]),
        rule="To add across 1, make 1 first, then add the rest. To subtract across 1, take away down to 1, then take away the rest.",
        stem="0.__ is 0.__ away from 1. 1 + 0.__ = 1.__.",
    ),
    ido=[
        dict(prompt="Add 0.7 + 0.5. Fill the first ten frame first.", svg=tframes([[(7, RED), (3, BLU)], [(2, BLU)]]),
             work=frs("0.7 + 0.3 = {B}", "1 + 0.2 = {B}"), a="1; 1.2",
             notes="0.7 needs 0.3 more to make 1, so split 0.5 into 0.3 and 0.2. 10 tenths fill the frame: 1 whole. 1 + 0.2 = 1.2."),
        dict(wide=True, prompt="Add 0.8 + 0.7. Jump to 1, then add the rest.", svg=bridge(0.8, 0.7), work=fr("0.8 + 0.7 = {B}"), a="1.5",
             notes="0.8 is 0.2 away from 1. Jump 0.2 to 1. 0.7 is 0.2 and 0.5, so 0.5 is left: 1 + 0.5 = 1.5."),
        dict(wide=True, prompt="Subtract 1.3 − 0.7. Jump back to 1, then take away the rest.", svg=bridge(1.3, 0.7, add=False), work=fr("1.3 − 0.7 = {B}"),
             a="0.6", notes="1.3 is 0.3 above 1. Take 0.3 to reach 1. 0.7 is 0.3 and 0.4, so take 0.4 more: 1 − 0.4 = 0.6."),
    ],
    wedo=[
        dict(prompt="Add 0.6 + 0.5 by making 1.", svg=tframes([[(6, RED), (4, BLU)], [(1, BLU)]]), work=frs("0.6 + 0.4 = 1", "1 + {B} = {B}"),
             a="0.1; 1.1"),
        dict(wide=True, prompt="Subtract 1.5 − 0.6. Write each jump.", svg=bridge(1.5, 0.6, add=False, boxes=True), work=fr("1.5 − 0.6 = {B}"),
             a="0.9 (jumps: 0.5 back to 1, then 0.1 more)"),
        dict(prompt="Tiny says: “0.9 + 0.4 = 0.13.” Circle True or False. Explain.", work=TF + frs("0.9 + 0.1 = 1", "0.9 + 0.4 = {B}"),
             a="1.3 · False: 10 tenths make 1 whole"),
        dict(prompt="Add 0.78 + 0.47. Partition 0.47 to make 1.", svg=pwhole("0.47", ["0.22", None]), work=frs("0.78 + 0.22 = 1", "1 + {B} = {B}"),
             a="0.25; 1.25", multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="Add 0.9 + 0.3.", svg=tframes([[(9, RED), (1, BLU)], [(2, BLU)]]), work=fr("0.9 + 0.3 = {B}"), a="1.2"),
        dict(stars=1, prompt="Add 0.7 + 0.6 by making 1.", work=frs("0.7 + 0.3 = 1", "1 + {B} = {B}"), a="0.3; 1.3"),
        dict(wide=True, stars=1, prompt="Subtract 1.2 − 0.5.", svg=bridge(1.2, 0.5, add=False), work=fr("1.2 − 0.5 = {B}"), a="0.7"),
        dict(stars=2, prompt="Sara runs 0.8 km. Then she runs 0.8 km more. How far does she run?", work=fr("{B} km"), a="1.6 km"),
        dict(stars=2, prompt="1.4 − 0.6 = ? Circle it.", work=mc(["0.8", "1.2", "0.2", "2.0"]), a="a) 0.8"),
        dict(stars=2, prompt="Circle all the sums that are more than 1.", work=choices(["0.6 + 0.5", "0.3 + 0.6", "0.75 + 0.3", "0.45 + 0.5"]),
             a="0.6 + 0.5 (1.1) and 0.75 + 0.3 (1.05)"),
        dict(stars=3, prompt="A ribbon is 1.4 m long. Sara cuts off 0.6 m. Then she cuts off 0.5 m. How long is the ribbon now?",
             work=fr("{B} m"), a="0.3 m (1.4 take away 0.6 is 0.8; 0.8 take away 0.5 is 0.3)", multistep=True),
        dict(stars=3, prompt="Kim says: “1.78 − 0.8 is more than 1.” Circle True or False. Explain.", work=TF + fr("1.78 − 0.8 = {B}"),
             a="False. 0.8 is more than 0.78, so the answer is less than 1: 0.98."),
    ],
    exit=[
        dict(wide=True, prompt="Add 0.8 + 0.5 by making 1. Show both steps.", work=frs("0.8 + 0.2 = {B}", "1 + 0.3 = {B}"), a="1; 1.3"),
        dict(wide=True, prompt="Subtract 1.4 − 0.9. Draw both jumps on the number line.", svg=W(hops(0, 2, 0.1, label_list=[0, 0.5, 1, 1.5, 2], mark=[1])),
             work=fr("1.4 − 0.9 = {B}"), a="0.5 (1.4 − 0.4 = 1; 1 − 0.5 = 0.5)"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract decimals across 1. We make 1 first, then do the rest."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, tenth counters for box 2, a number line from 4 to 5 for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 3 · Add and subtract decimals across 1"
L["guide_url"] = "https://drive.google.com/file/d/1N2_ZdFK8AdBPjKBnIxw6upy5KfbkHUai/view"
L["guide"] = guide(
    one="To cross 1 we bridge through it: complete to 1, then add or subtract the rest: “0.8 is 0.2 away from 1; 1 + 0.3 = 1.3, so 0.8 + 0.5 = 1.3.”",
    dnm="10 tenths make 1 whole, so 0.8 + 0.5 is 1.3, never 0.13. Subtract down to 1 first, then the rest (do not reverse the 2 jumps).",
    model="2 ten frames of tenth counters (fill the first to 1), then a number line with 1 marked and 2 jumps, then a part-whole model to partition.",
    avoid="The column algorithm before the make-1 idea is secure; adding digits with no exchange; mixing tenths and hundredths.",
    strands=["multiplication facts (fluency)", "add decimals (last week)", "rounding (last month)", "subtract 4-digit numbers (last term)"],
    checks=["0.8 + 0.2 = 1.", "8 + 5: 8 + 2 = 10, then 3: 13.", "0.5 is 0.2 and 0.3."],
    gate="if complements to 1 are shaky, bridging fails: practice “0.8 and ___ make 1” on a ten frame before any crossing.",
    vocab=[("complement", "the number that makes 1: 0.8 and 0.2"), ("partition", "split a number into parts"), ("whole", "1 whole is 10 tenths")],
    words=["“How far is this number from 1?”", "“Make 1 first, then add the rest.”",
           "“Subtract down to 1, then take away what is left.”", "“How can you partition the second number to make 1?”"],
    routine="Find how far the first number is from 1. Partition the second number. Jump to 1. Jump the rest. Say both jumps.",
    route=["Same as 8 + 5 = 13: 0.8 + 0.5 = 1.3.", "Ten frames: fill the first frame to 1 (0.7 + 0.5).", "Number line: jump to 1, then the rest (0.8 + 0.7).",
           "Subtract: down to 1, then the rest (1.3 − 0.7).", "Hundredths: partition to make 1 (0.78 + 0.47).", "Word problems and “more or less than 1?”"],
    ido_watch=["<b>Writes 0.12 for 0.7 + 0.5:</b> “10 tenths fill the frame: that is 1 whole.”", "<b>Stops at 1:</b> “You reached 1. What is left to add?”"],
    talk="Partner A says how far the number is from 1. Partner B says both jumps and the answer. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count the tenths: 9 and 4 is 13 tenths. How many wholes?”", "<b>Takes 0.6 from 1:</b> “First take 1.5 down to 1.”"],
    stuck="Drop to whole numbers: 8 + 5 makes 10 first; then say the same with tenths. Use tenth counters and 2 frames.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The ribbon problem has a grid to work on.",
    skip="Protect: bridge 1 with tenths, adding and subtracting (★ 1 to 3). Leave “circle all” (★★ 6) and Kim's claim (★★★ 8) until tenths are secure.",
    exits=["1 and 1.3: bridges 1 when adding.", "0.5: bridges 1 when subtracting (1.4 − 0.4 − 0.5)."],
    show="Show 1.78 − 0.8. “Will the answer be more or less than 1? How do you know?” Less: 0.8 is more than 0.78.",
    stems="“0.__ is 0.__ away from 1.” “0.__ can be partitioned into 0.__ and 0.__.” “1 + 0.__ = 1.__.” “I subtracted to 1, then the rest.”",
    support="2 ten frames and tenth counters, a 0 to 2 number line in tenths with 1 marked, part-whole mats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: complement, partition and whole.",
                      point="0.8 needs 0.2 to make 1 whole (10 tenths fill the frame). So we partition 0.5 into 0.2 and 0.3: 1 whole and 3 tenths is 1.3.",
                      ell="Point to the full frame: “1 whole”. Move 2 counters: “complement”. Split 0.5: “partition”. Students echo.",
                      student="“0.8 is 0.2 away from 1. 1 + 0.3 = 1.3.” Choral, partner, alone.",
                      tier2="Use real tenth counters: fill the first frame, then put the rest in the second frame.",
                      watch="Students who write 0.13. Response: “How many tenths fill a frame? What do 10 tenths make?”")

attach(L, {
    "prereq": [
        N("In this problem we make 1.", "0.8 is 8 tenths. 2 more tenths make 10 tenths, 1 whole.", ["8 + 2 = 10.", "0.2."], "Frame: “0.8 and 0.2 make 1.”",
          "Ten frame with 8 counters.", "Writing 0.12 or 2. Response: “How many tenths fill the frame?”", tools=[TF10(8, 0)]),
        N("In this problem we make 10.", "8 + 2 = 10, then 3 more: 13.", ["8 + 2 = 10.", "10 + 3 = 13."], "Frame: “8 and 2 make 10.”",
          "2 ten frames.", "Counting on in 1s. Response: “Fill the frame first.”", tools=[TF10(8, 5)]),
        N("In this problem we partition.", "0.5 is 0.2 and 0.3.", ["5 = 2 + 3.", "0.3."], "Frame: “0.5 is 0.2 and ___.”",
          "5 tenth counters split into 2 groups.", "Writing 0.7 (added). Response: “The parts make the whole.”", tools=[PW(0.5, [0.2, "?"])]),
    ],
    "ido": [
        N("In this problem we fill a ten frame.", "0.7 needs 3 tenths to fill the frame. Move 3 of the 5 counters: 1 whole. 2 are left: 1.2.",
          ["0.7 + 0.3 = 1.", "0.5 is 0.3 and 0.2.", "1 + 0.2 = 1.2."], "Frame: “0.7 is 0.3 away from 1.”",
          "Real counters on 2 frames.", "Writing 0.12. Response: “What does a full frame make?”", say="“How far is 0.7 from 1?”", tools=[TF10(7, 5)]),
        N("In this problem we jump through 1.", "0.8 to 1 is 0.2. 0.7 is 0.2 and 0.5. Then 1 + 0.5 = 1.5.", ["Jump 0.2 to 1.", "0.7 − 0.2 = 0.5 left.", "1 + 0.5 = 1.5."],
          "Frame: “0.8 is 0.2 away from 1; 1 + 0.5 = 1.5.”", "Finger on the line.", "Writing 0.15. Response: “We passed 1.”",
          tools=[NL(0, 2, [[0.8, 1], [1, 1.5]])]),
        N("In this problem we subtract through 1.", "1.3 is 0.3 above 1. Take 0.3: 1. 0.7 is 0.3 and 0.4: take 0.4 more: 0.6.",
          ["1.3 − 0.3 = 1.", "0.4 left to take.", "1 − 0.4 = 0.6."], "Frame: “I subtracted to 1, then the rest.”",
          "Number line: 2 jumps back.", "Writing 1.6 (added) or 0.4. Response: “Take away. Is the answer less than 1.3?”",
          tools=[NL(0, 2, [[1.3, 1], [1, 0.6]])]),
    ],
    "wedo": [
        N("In this problem we make 1.", "0.6 + 0.4 = 1, and 0.1 is left: 1.1.", ["0.6 + 0.4 = 1.", "0.5 − 0.4 = 0.1.", "1 + 0.1 = 1.1."],
          "Frame: “0.6 is 0.4 away from 1.”", "Counters on 2 frames.", "Writing 0.11. Response: “What does a full frame make?”", tools=[TF10(6, 5)]),
        N("In this problem we write the jumps.", "1.5 down to 1 is − 0.5. 0.6 is 0.5 and 0.1: then − 0.1: 0.9.", ["− 0.5 to 1.", "− 0.1 more.", "0.9."],
          "Frame: “1.5 − 0.5 = 1, then 1 − 0.1 = 0.9.”", "Finger jumps back.", "Writing 1.1. Response: “Take away all of 0.6.”",
          tools=[NL(0, 2, [[1.5, 1], [1, 0.9]])]),
        N("In this problem we check Tiny's sum.", "9 tenths + 4 tenths = 13 tenths. 10 tenths make 1 whole: 1.3, not 0.13.",
          ["0.9 + 0.1 = 1.", "0.3 left.", "1.3: circle False."], "Frame: “10 tenths make 1 whole.”",
          "2 ten frames.", "Circling True. Response: “Is 0.13 more or less than 0.9?”", tools=[TF10(9, 4)]),
        N("In this problem we partition hundredths.", "0.78 needs 0.22 to make 1. 0.47 is 0.22 and 0.25. 1 + 0.25 = 1.25.",
          ["0.78 + 0.22 = 1.", "0.47 − 0.22 = 0.25.", "1.25."], "Frame: “0.47 is 0.22 and 0.25.”",
          "Hundred square: fill to 1.", "Writing 1.115 or 0.125. Response: “Hundredths with hundredths.”", tools=[PW(0.47, [0.22, "?"])]),
    ],
    "youdo": [
        N("In this problem we fill a frame.", "0.9 + 0.1 = 1, then 0.2: 1.2.", ["1. 0.9 needs 0.1.", "2. 0.2 left.", "3. 1.2."],
          "Frame: “0.9 is 0.1 away from 1.”", "Counters.", "Writing 0.12. Response: “Full frame is 1.”", tell="“Fill the first frame.”", tools=[TF10(9, 3)]),
        N("In this problem we make 1.", "0.7 + 0.3 = 1, then 0.3 more: 1.3.", ["1. 0.7 + 0.3 = 1.", "2. 0.6 − 0.3 = 0.3.", "3. 1.3."],
          "Frame: “1 + 0.3 = 1.3.”", "2 frames.", "Writing 0.13. Response: “10 tenths make 1.”", tell="“Make 1 first.”", tools=[TF10(7, 6)]),
        N("In this problem we subtract through 1.", "1.2 − 0.2 = 1. Then 0.3 more: 0.7.", ["1. Down to 1: − 0.2.", "2. Rest: − 0.3.", "3. 0.7."],
          "Frame: “I subtracted to 1, then the rest.”", "Number line.", "Writing 0.3. Response: “Take away 0.5 in all.”",
          tell="“Down to 1 first.”", tools=[NL(0, 2, [[1.2, 1], [1, 0.7]])]),
        N("In this problem we add distances across 1.", "0.8 km + 0.2 km = 1 km. 0.6 km left: 1.6 km.", ["1. 0.8 + 0.2 = 1.", "2. 0.8 − 0.2 = 0.6.", "3. 1.6."],
          "Frame: “0.8 is 0.2 away from 1.”", "Draw 2 ten frames.", "Writing 0.16. Response: “Is it more than 1?”",
          tell="“Make 1 first, then add the rest.”", tools=[TF10(8, 8)]),
        N("In this problem we choose the answer.", "1.4 − 0.4 = 1. 0.2 more: 0.8.", ["1. Down to 1.", "2. Then − 0.2.", "3. Circle a)."],
          "Frame: “1.4 − 0.4 = 1, then 1 − 0.2 = 0.8.”", "Number line.", "Circling 1.2. Response: “Take away 0.6, not 0.2.”",
          tell="“Check: more or less than 1?”", tools=[NL(0, 2, [[1.4, 1], [1, 0.8]])]),
        N("In this problem we circle all more than 1.", "0.6 + 0.5 = 1.1. 0.3 + 0.6 = 0.9. 0.75 + 0.3 = 1.05. 0.45 + 0.5 = 0.95.",
          ["1. Does it reach 1?", "2. Work out each.", "3. Circle 2."], "Frame: “___ is more than 1.”", "Number line 0 to 2.",
          "Circling 0.45 + 0.5. Response: “0.45 needs 0.55 to make 1.”", tell="“Check each one.”"),
        N("In this problem we do 2 steps.", "1.4 − 0.6 = 0.8 (through 1). 0.8 − 0.5 = 0.3 m.", ["1. 1.4 − 0.4 = 1; 1 − 0.2 = 0.8.", "2. 0.8 − 0.5 = 0.3.", "3. 0.3 m."],
          "Frame: “First ___ m is left. Then ___ m.”", "Draw a bar on the grid.", "Writing 2.5 (added). Response: “She cuts off: less or more?”",
          tell="“Write each step on the grid.”", tools=[NL(0, 2, [[1.4, 0.8], [0.8, 0.3]])], reveals="Solves a 2-step decimal problem."),
        N("In this problem we check Kim's claim.", "0.8 = 0.80 is more than 0.78, so we take away more than the 0.78 above 1: less than 1. 0.98.",
          ["1. Compare 0.8 and 0.78.", "2. 0.8 is bigger: less than 1.", "3. 1.78 − 0.8 = 0.98."], "Frame: “0.8 is more than 0.78, so it is less than 1.”",
          "Write 0.8 as 0.80.", "Circling True. Response: “Compare 0.80 and 0.78.”", tell="“Compare before you subtract.”",
          reveals="Reasons about crossing 1."),
    ],
    "exit": [
        N("In this problem we add across 1.", "0.8 + 0.2 = 1, 1 + 0.3 = 1.3.", ["Make 1.", "Add the rest."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 0.13. Note it.", reveals="Bridges 1 when adding."),
        N("In this problem we subtract across 1.", "1.4 − 0.4 = 1, 1 − 0.5 = 0.5.", ["Down to 1.", "Then the rest."], "Read the question aloud.",
          "Read aloud.", "Writing 1.5 or 0.4. Note it.", reveals="Bridges 1 when subtracting."),
    ],
})
