"""Grade 4 · Add and subtract decimals across 1.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 3 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). To cross 1 we bridge through it, the same way we bridge 10 with whole numbers: complete to 1, then add
the rest (0.8 + 0.5: 0.8 + 0.2 = 1, 1 + 0.3 = 1.3); to subtract, take away down to 1, then the rest (1.3 − 0.7: 1.3 −
0.3 = 1, 1 − 0.4 = 0.6). 10 tenths make 1 whole, so 0.8 + 0.5 is never 0.13. With hundredths, break apart the second
number so one part makes 1 (0.78 + 0.47 = 0.78 + 0.22 + 0.25). No column algorithm. Pictures are our own: ten frames of
tenth counters, number lines with 2 labeled jumps and 1 marked in red, part-whole models. Test formats practiced:
multiple choice, "circle all that apply", True / False with "Explain", a multi-step word problem with its own working
grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, tframes, hops, pwhole, W,
                        RED, BLU)

TF10 = lambda a, b: {"k": "tenframe", "count": a, "frames": 2, "count2": b}
NL = lambda a, b, jumps=None: dict({"k": "numberline", "from": a, "to": b, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1]},
                                   **({"jumps": jumps} if jumps else {}))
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
    dict(q='<p class="big">400 − 135</p>', a="265", slide="400 − 135 = ___ (column method)", strand="Subtract 3-digit numbers",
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
        dict(prompt="Khawla says: “0.9 + 0.4 = 0.13.” Circle True or False. Explain.", work=TF + frs("0.9 + 0.1 = 1", "0.9 + 0.4 = {B}"),
             a="1.3 · False: 10 tenths make 1 whole"),
        dict(prompt="Add 0.78 + 0.47. Break apart 0.47 to make 1.", svg=pwhole("0.47", ["0.22", None]), work=frs("0.78 + 0.22 = 1", "1 + {B} = {B}"),
             a="0.25; 1.25"),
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
        dict(stars=3, prompt="Khadija says: “1.78 − 0.8 is more than 1.” Circle True or False. Explain.", work=TF + fr("1.78 − 0.8 = {B}"),
             a="False. 0.8 is more than 0.78, so the answer is less than 1: 0.98."),
    ],
    exit=[
        dict(prompt="Add 0.8 + 0.5. Make 1 first.", multistep=False, work=frs("0.8 + {B} = 1", "1 + {B} = {B}"), a="0.2; 0.3; 1.3 (0.8 + 0.5 = 1.3)"),
        dict(prompt="Subtract 1.4 − 0.9. Take away down to 1 first.", multistep=False, work=frs("1.4 − {B} = 1", "1 − {B} = {B}"), a="0.4; 0.5; 0.5 (1.4 − 0.9 = 0.5)"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract decimals across 1. We make 1 first, then do the rest."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, tenth counters for box 2, a number line from 4 to 5 for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 3 · Add and subtract decimals across 1"
L["guide_url"] = "https://drive.google.com/file/d/1N2_ZdFK8AdBPjKBnIxw6upy5KfbkHUai/view"
L["guide"] = guide(
    one="To cross 1 we bridge through it: complete to 1, then add or subtract the rest: “0.8 is 0.2 away from 1; 1 + 0.3 = 1.3, so 0.8 + 0.5 = 1.3.”",
    dnm="10 tenths make 1 whole, so 0.8 + 0.5 is 1.3, never 0.13. Subtract down to 1 first, then the rest (do not reverse the 2 jumps).",
    model="2 ten frames of tenth counters (fill the first to 1), then a number line with 1 marked and 2 jumps, then a part-whole model to break apart.",
    avoid="The column algorithm before the make-1 idea is secure; adding digits with no exchange; mixing tenths and hundredths.",
    strands=["multiplication facts (fluency)", "add decimals (last week)", "rounding (last month)", "subtract 3-digit numbers (last term)"],
    checks=["0.8 + 0.2 = 1.", "8 + 5: 8 + 2 = 10, then 3: 13.", "0.5 is 0.2 and 0.3."],
    gate="if complements to 1 are shaky, bridging fails: practice “0.8 and ___ make 1” on a ten frame before any crossing.",
    vocab=[("complement", "the number that makes 1: 0.8 and 0.2"), ("partition", "split a number into parts"), ("whole", "1 whole is 10 tenths")],
    words=["“How far is this number from 1?”", "“Make 1 first, then add the rest.”",
           "“Subtract down to 1, then take away what is left.”", "“How can you break apart the second number to make 1?”"],
    routine="Find how far the first number is from 1. Break apart the second number. Jump to 1. Jump the rest. Say both jumps.",
    route=["Same as 8 + 5 = 13: 0.8 + 0.5 = 1.3.", "Ten frames: fill the first frame to 1 (0.7 + 0.5).", "Number line: jump to 1, then the rest (0.8 + 0.7).",
           "Subtract: down to 1, then the rest (1.3 − 0.7).", "Hundredths: break apart to make 1 (0.78 + 0.47).", "Word problems and “more or less than 1?”"],
    ido_watch=["<b>Writes 0.12 for 0.7 + 0.5:</b> “10 tenths fill the frame: that is 1 whole.”", "<b>Stops at 1:</b> “You reached 1. What is left to add?”"],
    talk="Partner A says how far the number is from 1. Partner B says both jumps and the answer. Swap.",
    wedo_watch=["<b>Agrees with Khawla:</b> “Count the tenths: 9 and 4 is 13 tenths. How many wholes?”", "<b>Takes 0.6 from 1:</b> “First take 1.5 down to 1.”"],
    stuck="Drop to whole numbers: 8 + 5 makes 10 first; then say the same with tenths. Use tenth counters and 2 frames.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The ribbon problem has a grid to work on.",
    skip="Protect: bridge 1 with tenths, adding and subtracting (★ 1 to 3). Leave “circle all” (★★ 6) and Khadija's claim (★★★ 8) until tenths are secure.",
    exits=["1 and 1.3: bridges 1 when adding.", "0.5: bridges 1 when subtracting (1.4 − 0.4 − 0.5)."],
    show="Show 1.78 − 0.8. “Will the answer be more or less than 1? How do you know?” Less: 0.8 is more than 0.78.",
    stems="“0.__ is 0.__ away from 1.” “0.__ can be broken apart into 0.__ and 0.__.” “1 + 0.__ = 1.__.” “I subtracted to 1, then the rest.”",
    support="2 ten frames and tenth counters, a 0 to 2 number line in tenths with 1 marked, part-whole mats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: complement, break apart and whole.",
                      point="0.8 needs 0.2 to make 1 whole (10 tenths fill the frame). So we break apart 0.5 into 0.2 and 0.3: 1 whole and 3 tenths is 1.3.",
                      ell="Point to the full frame: “1 whole”. Move 2 counters: “complement”. Split 0.5: “break apart”. Students echo.",
                      student="“0.8 is 0.2 away from 1. 1 + 0.3 = 1.3.” Choral, partner, alone.",
                      tier2="Use real tenth counters: fill the first frame, then put the rest in the second frame.",
                      watch="Students who write 0.13. Response: “How many tenths fill a frame? What do 10 tenths make?”")

attach(L, {
    "prereq": [
        N("In this problem we make 1.", "0.8 is 8 tenths. 2 more tenths make 10 tenths, 1 whole.", ["8 + 2 = 10.", "0.2."], "Frame: “0.8 and 0.2 make 1.”",
          "Ten frame with 8 counters.", "Writing 0.12 or 2. Response: “How many tenths fill the frame?”", tools=[TF10(8, 0)]),
        N("In this problem we make 10.", "8 + 2 = 10, then 3 more: 13.", ["8 + 2 = 10.", "10 + 3 = 13."], "Frame: “8 and 2 make 10.”",
          "2 ten frames.", "Counting on in 1s. Response: “Fill the frame first.”", tools=[TF10(8, 5)]),
        N("In this problem we break apart.", "0.5 is 0.2 and 0.3.", ["5 = 2 + 3.", "0.3."], "Frame: “0.5 is 0.2 and ___.”",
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
        N("In this problem we check Khawla's sum.", "9 tenths + 4 tenths = 13 tenths. 10 tenths make 1 whole: 1.3, not 0.13.",
          ["0.9 + 0.1 = 1.", "0.3 left.", "1.3: circle False."], "Frame: “10 tenths make 1 whole.”",
          "2 ten frames.", "Circling True. Response: “Is 0.13 more or less than 0.9?”", tools=[TF10(9, 4)]),
        N("In this problem we break apart hundredths.", "0.78 needs 0.22 to make 1. 0.47 is 0.22 and 0.25. 1 + 0.25 = 1.25.",
          ["0.78 + 0.22 = 1.", "0.47 − 0.22 = 0.25.", "1.25."], "Frame: “0.47 is 0.22 and 0.25.”",
          "Hundred square: fill to 1.", "Writing 1.115 or 0.125. Response: “Hundredths with hundredths.”", tools=[PW(0.47, [0.22, "?"])]),
    ],
    "youdo": [
        N("In this problem we fill a frame.", "0.9 + 0.1 = 1, then 0.2: 1.2.", ["0.9 needs 0.1.", "0.2 left.", "1.2."],
          "Frame: “0.9 is 0.1 away from 1.”", "Counters.", "Writing 0.12. Response: “Full frame is 1.”", tell="“Fill the first frame.”", tools=[TF10(9, 3)]),
        N("In this problem we make 1.", "0.7 + 0.3 = 1, then 0.3 more: 1.3.", ["0.7 + 0.3 = 1.", "0.6 − 0.3 = 0.3.", "1.3."],
          "Frame: “1 + 0.3 = 1.3.”", "2 frames.", "Writing 0.13. Response: “10 tenths make 1.”", tell="“Make 1 first.”", tools=[TF10(7, 6)]),
        N("In this problem we subtract through 1.", "1.2 − 0.2 = 1. Then 0.3 more: 0.7.", ["Down to 1: − 0.2.", "Rest: − 0.3.", "0.7."],
          "Frame: “I subtracted to 1, then the rest.”", "Number line.", "Writing 0.3. Response: “Take away 0.5 in all.”",
          tell="“Down to 1 first.”", tools=[NL(0, 2, [[1.2, 1], [1, 0.7]])]),
        N("In this problem we add distances across 1.", "0.8 km + 0.2 km = 1 km. 0.6 km left: 1.6 km.", ["0.8 + 0.2 = 1.", "0.8 − 0.2 = 0.6.", "1.6."],
          "Frame: “0.8 is 0.2 away from 1.”", "Draw 2 ten frames.", "Writing 0.16. Response: “Is it more than 1?”",
          tell="“Make 1 first, then add the rest.”", tools=[TF10(8, 8)]),
        N("In this problem we choose the answer.", "1.4 − 0.4 = 1. 0.2 more: 0.8.", ["Down to 1.", "Then − 0.2.", "Circle a)."],
          "Frame: “1.4 − 0.4 = 1, then 1 − 0.2 = 0.8.”", "Number line.", "Circling 1.2. Response: “Take away 0.6, not 0.2.”",
          tell="“Check: more or less than 1?”", tools=[NL(0, 2, [[1.4, 1], [1, 0.8]])]),
        N("In this problem we circle all more than 1.", "0.6 + 0.5 = 1.1. 0.3 + 0.6 = 0.9. 0.75 + 0.3 = 1.05. 0.45 + 0.5 = 0.95.",
          ["Does it reach 1?", "Work out each.", "Circle 2."], "Frame: “___ is more than 1.”", "Number line 0 to 2.",
          "Circling 0.45 + 0.5. Response: “0.45 needs 0.55 to make 1.”", tell="“Check each one.”", tools=[NL(0, 2)]),
        N("In this problem we do 2 steps.", "1.4 − 0.6 = 0.8 (through 1). 0.8 − 0.5 = 0.3 m.", ["1.4 − 0.4 = 1; 1 − 0.2 = 0.8.", "0.8 − 0.5 = 0.3.", "0.3 m."],
          "Frame: “First ___ m is left. Then ___ m.”", "Draw a bar on the grid.", "Writing 2.5 (added). Response: “She cuts off: less or more?”",
          tell="“Write each step on the grid.”", tools=[NL(0, 2, [[1.4, 0.8], [0.8, 0.3]])], reveals="Solves a 2-step decimal problem."),
        N("In this problem we check Khadija's claim.", "0.8 = 0.80 is more than 0.78, so we take away more than the 0.78 above 1: less than 1. 0.98.",
          ["Compare 0.8 and 0.78.", "0.8 is bigger: less than 1.", "1.78 − 0.8 = 0.98."], "Frame: “0.8 is more than 0.78, so it is less than 1.”",
          "Write 0.8 as 0.80.", "Circling True. Response: “Compare 0.80 and 0.78.”", tell="“Compare before you subtract.”",
          reveals="Reasons about crossing 1."),
    ],
    "exit": [
        N("In this problem we add across 1.", "0.8 + 0.2 = 1, 1 + 0.3 = 1.3.", ["Make 1.", "Add the rest."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 0.13. Note it.", reveals="Bridges 1 when adding."),
        N("In this problem we subtract across 1.", "1.4 − 0.4 = 1, 1 − 0.5 = 0.5. 0.9 is 0.4 and 0.5.", ["Down to 1: take 0.4.", "Then the rest: take 0.5.", "0.5."], "Read the question aloud.",
          "Read aloud.", "Writing 1.5 or 0.4. Note it.", reveals="Bridges 1 when subtracting."),
    ],
})


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


PVD = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": str(d)}
_add_support(L, {
    "prereq": [
        _sup(["Put 8 tenth counters on a ten frame.", "Add counters until it is full: 2 more.", "2 tenths = 0.2."],
             ["Draw a ten frame with 8 dots.", "Count the empty squares: 2."], "“10 tenths fill the frame. That is 1 whole.”", [TF10(8, 0)]),
        _sup(["Put 8 counters in one frame and 5 in the other.", "Move 2 to fill the first frame: 10.", "3 are left: 13."],
             ["Draw 2 ten frames. Fill the first, then the rest."], "“Fill the frame first: 10 and 3 is 13.”", [TF10(8, 5)]),
        _sup(["Take 5 tenth counters. Put 2 on one side.", "Count the rest: 3. That is 0.3."],
             ["Draw a part-whole model: 0.5 at the top, 0.2 and ? below."], "“The 2 parts make the whole.”", [PW(0.5, [0.2, "?"])]),
    ],
    "ido": [
        _sup(["7 tenth counters in frame 1, 5 in frame 2.", "Move 3 to fill frame 1: 1 whole.", "2 are left: 1.2."],
             ["Draw 2 frames: 7 red, 3 blue, then 2 blue.", "Write 0.7 + 0.3 = 1, then 1 + 0.2."],
             "“A full frame is 1 whole. Count what is left.”", [TF10(7, 5)]),
        _sup(["Put 8 tenths in a frame. Add 2 more to fill it: 1.", "5 more tenths in frame 2: 1.5."],
             ["Number line 0 to 2 in tenths.", "Jump 0.2 to 1. Jump 0.5 to 1.5."], "“0.8 is 0.2 away from 1.”", [NL(0, 2, [[0.8, 1], [1, 1.5]]), TF10(8, 7)]),
        _sup(["Make 1.3: 1 full frame and 3 tenths.", "Take the 3 tenths: 1 left.", "Break the whole: take 4 tenths more. 6 tenths left: 0.6."],
             ["Number line 0 to 2. Start at 1.3.", "Jump back 0.3 to 1. Jump back 0.4 to 0.6."], "“Take away down to 1, then the rest.”",
             [NL(0, 2, [[1.3, 1], [1, 0.6]]), TF10(10, 3)]),
    ],
    "wedo": [
        _sup(["6 tenths in frame 1. Move 4 from the 5 to fill it.", "1 is left: 1.1."], ["Draw 2 frames: fill the first, 1 dot in the second."],
             "“0.6 needs 0.4 to make 1.”", [TF10(6, 5)]),
        _sup(["Make 1.5: 1 full frame and 5 tenths.", "Take the 5 tenths: 1.", "Take 1 tenth from the full frame: 0.9."],
             ["Number line: 1.5 back 0.5 to 1, back 0.1 to 0.9.", "Write each jump over its arc."], "“0.6 is 0.5 and 0.1.”",
             [NL(0, 2, [[1.5, 1, "− 0.5"], [1, 0.9, "− 0.1"]]), TF10(10, 5)]),
        _sup(["9 tenths in frame 1, 4 in frame 2.", "Move 1 to fill frame 1: 1 whole. 3 left.", "13 tenths is 1.3."],
             ["Number line 0 to 2. Mark 0.9 and jump 0.4: it passes 1.", "0.13 is less than 0.9, so it cannot be the sum."], "“10 tenths make 1 whole.”", [TF10(9, 4)]),
        _sup(["Shade 78 squares on a hundred square.", "Shade 22 more: the square is full, 1.", "47 − 22 = 25 left: 1.25."],
             ["Part-whole model: 0.47 is 0.22 and 0.25.", "Bar: 0.78 + 0.22 = 1, then + 0.25."], "“0.78 needs 0.22 to make 1.”",
             [{"k": "decimalgrid", "shaded": 78, "shaded2": 22}, PW(0.47, [0.22, "?"]), PVD(0.78)]),
    ],
    "youdo": [
        _sup(["9 tenths in frame 1. Move 1 of the 3 to fill it.", "2 left: 1.2."], ["Draw 2 frames: fill, then 2 dots."], "“0.9 needs 0.1.”", [TF10(9, 3)]),
        _sup(["7 tenths in frame 1. Move 3 of the 6 to fill it.", "3 left: 1.3."], ["Number line: 0.7 jump 0.3 to 1, jump 0.3 to 1.3."], "“Make 1 first.”",
             [TF10(7, 6), NL(0, 2, [[0.7, 1], [1, 1.3]])]),
        _sup(["Make 1.2: 1 full frame and 2 tenths.", "Take 2 tenths: 1. Take 3 more from the frame: 0.7."],
             ["Number line: 1.2 back 0.2 to 1, back 0.3 to 0.7."], "“0.5 is 0.2 and 0.3.”", [NL(0, 2, [[1.2, 1], [1, 0.7]]), TF10(10, 2)]),
        _sup(["8 tenths in frame 1, 8 in frame 2.", "Move 2 to fill frame 1. 6 left: 1.6 km."], ["Bar: 0.8 km and 0.8 km. Number line jump 0.2, then 0.6."],
             "“0.8 is 0.2 away from 1 km.”", [TF10(8, 8), NL(0, 2, [[0.8, 1], [1, 1.6]])]),
        _sup(["Make 1.4: 1 full frame and 4 tenths.", "Take 4 tenths, then 2 more: 0.8."], ["Number line: 1.4 back 0.4 to 1, back 0.2 to 0.8."],
             "“0.6 is 0.4 and 0.2.”", [NL(0, 2, [[1.4, 1], [1, 0.8]])]),
        _sup(["Make each sum with tenth counters on 2 frames.", "Does it fill frame 1 and spill over? Then it is more than 1."],
             ["Number line 0 to 2. Mark each sum: 1.1, 0.9, 1.05, 0.95.", "Circle the marks after 1."], "“More than 1 means past the full frame.”", [NL(0, 2)]),
        _sup(["Lay a 1.4 m strip (14 tenth pieces).", "Remove 6 pieces: 8 left. Remove 5 more: 3 left.", "3 tenths = 0.3 m."],
             ["Bar model: 1.4 m split into 0.6, 0.5 and ?.", "Number line: back 0.6, then back 0.5."], "“Cut off means take away.”",
             [NL(0, 2, [[1.4, 0.8], [0.8, 0.3]]), {"k": "barmodel", "mode": "partwhole", "whole": 1.4, "parts": [0.6, 0.5, "?"], "unit": "m", "answer": 0.3}]),
        _sup(["Shade 1 hundred square and 78 squares: 1.78.", "Take 80 squares: 78 first, then 2 from the whole.", "98 squares left: 0.98."],
             ["Number line 0.9 to 1.8: back 0.78 to 1, then back 0.02.", "Write 0.8 as 0.80."], "“0.80 is more than 0.78, so we pass 1.”",
             [PVD(1.78), {"k": "decimalgrid", "shaded": 98}]),
    ],
    "exit": [
        _sup(["8 tenths in frame 1. Move 2 of the 5 to fill it.", "3 left: 1.3."], ["Number line: 0.8 jump 0.2 to 1, jump 0.3."], "“Make 1, then add the rest.”",
             [TF10(8, 5), NL(0, 2, [[0.8, 1], [1, 1.3]])]),
        _sup(["Make 1.4: 1 full frame and 4 tenths.", "Take 4 tenths: 1. Take 5 more: 0.5."], ["Number line: 1.4 back 0.4 to 1, back 0.5."],
             "“0.9 is 0.4 and 0.5.”", [NL(0, 2, [[1.4, 1], [1, 0.5]])]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Find 10 × 6 = 60.", "Take away one 6: 54.", "Write 54."],
       point="9 groups of 6 is one group less than 10 groups of 6: 60 − 6 = 54.", ell="Frame: “9 groups of 6 is 54.”",
       tier2="Count in 6s on a multiplication chart.", watch="Writing 56 or 45. Response: “10 sixes, then take 1 six.”",
       tools=[{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
       support=_sup(["Make 10 rows of 6 counters: 60.", "Take away 1 row: 54."], ["Draw a 9 by 6 array. Show 10 rows with 1 row crossed out."],
                    "“9 sixes is 10 sixes take away 1 six.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    gd(intro="In this box we add 0.3 + 0.5.", steps=["3 tenths and 5 tenths.", "3 + 5 = 8 tenths.", "Write 0.8."],
       point="Tenths add like ones: 3 tenths and 5 tenths make 8 tenths, 0.8.", ell="Frame: “3 tenths and 5 tenths make 8 tenths.”",
       tier2="Tenth counters on a ten frame.", watch="Writing 0.35 or 8. Response: “How many tenths?”",
       tools=[TF10(3, 0), {"k": "decimalgrid", "grid": 10, "shaded": 3, "shaded2": 5}],
       support=_sup(["Put 3 tenth counters on a frame, then 5 more.", "Count: 8 tenths = 0.8."], ["Draw a strip of 10. Shade 3, then 5."],
                    "“8 tenths is 0.8.”", [{"k": "decimalgrid", "grid": 10, "shaded": 3, "shaded2": 5}])),
    gd(intro="In this box we round 4.7 to the nearest whole number.", steps=["4.7 is between 4 and 5.", "The middle is 4.5.", "4.7 is past it: 5."],
       point="4.7 is 7 tenths past 4 and 3 tenths before 5, so it is closer to 5.", ell="Frame: “4.7 is closer to 5.”",
       tier2="Number line 4 to 5 in tenths.", watch="Writing 4. Response: “Which whole number is closer?”",
       tools=[{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "all", "marks": [4.7]}],
       support=_sup(["Make 4.7: 4 wholes and 7 tenths.", "3 more tenths make 5. 7 tenths back to 4.", "5 is closer."], ["Number line 4 to 5. Mark 4.5 and 4.7."],
                    "“Closer to 5, so 4.7 rounds to 5.”", [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "all", "marks": [4.5, 4.7]}])),
    gd(intro="In this box we subtract 400 − 135.", steps=["Exchange: 400 is 3 hundreds, 9 tens, 10 ones.", "Ones 10 − 5 = 5. Tens 9 − 3 = 6. Hundreds 3 − 1 = 2.", "Write 265."],
       point="400 has no tens or ones, so we exchange: 400 = 3 hundreds, 9 tens, 10 ones. Then subtract each column.", ell="Frame: “I exchange 1 hundred for 10 tens.”",
       tier2="Count on from 135: 135 to 200 is 65, 200 to 400 is 200: 265.", watch="Writing 335 (5 − 0 instead of 0 − 5). Response: “Top number first.”",
       tools=[{"k": "column", "op": "-", "a": 400, "b": 135}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}],
       support=_sup(["Build 400 with 4 hundred flats.", "Swap 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 1 hundred, 3 tens, 5 ones: 265."],
                    ["Number line: 135 jump 65 to 200, jump 200 to 400.", "65 + 200 = 265."], "“Find the difference: count up from 135 to 400.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}, {"k": "numberline", "from": 100, "to": 400, "step": 50, "open": True, "jumps": [[135, 200, "+ 65"], [200, 400, "+ 200"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "6"}],
        [{"k": "tenframe", "count": 3, "frames": 2, "count2": 0}, {"k": "decimalgrid", "grid": 10, "shaded": 3, "shaded2": 5}, {"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "all", "marks": [4.7]}, {"k": "zoomline", "n": "4.7", "from": 4, "to": 5, "levels": 1, "round": "1"}, {"k": "pvchart", "digits": "4.7"}],
        [{"k": "column", "op": "-", "a": 400, "b": 135}, {"k": "base10", "a": 400, "b": 135, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 0}, {"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "partwhole", "whole": 10, "parts": [8, "?"], "answer": 2}],
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 5}, {"k": "decimalgrid", "grid": 10, "shaded": 8, "shaded2": 5}, {"k": "numberline", "from": 8, "to": 13, "open": True, "jumps": [[8, 13, "+5"]]}],
        [{"k": "partwhole", "whole": 0.5, "parts": [0.2, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 0.5, "parts": [0.2, "?"]}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 7, "frames": 2, "count2": 5}, {"k": "decimalgrid", "grid": 10, "shaded": 7, "shaded2": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.7", "0.5"], "answer": "1.2"}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.5]]}, {"k": "decimalgrid", "grid": 10, "shaded": 8, "shaded2": 7}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.8", "0.7"], "answer": "1.5"}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.3, 1], [1, 0.6]]}, {"k": "decimalgrid", "grid": 10, "shaded": 10, "shaded2": 3}, {"k": "barmodel", "mode": "partwhole", "whole": "1.3", "parts": ["0.7", "?"], "answer": "0.6"}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 6, "frames": 2, "count2": 5}, {"k": "decimalgrid", "grid": 10, "shaded": 6, "shaded2": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.6", "0.5"], "answer": "1.1"}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.5, 1], [1, 0.9]]}, {"k": "decimalgrid", "grid": 10, "shaded": 10, "shaded2": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "1.5", "parts": ["0.6", "?"], "answer": "0.9"}],
        [{"k": "tenframe", "count": 9, "frames": 2, "count2": 4}, {"k": "decimalgrid", "grid": 10, "shaded": 9, "shaded2": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.9", "0.4"], "answer": "1.3"}],
        [{"k": "partwhole", "whole": 0.47, "parts": [0.22, "?"]}, {"k": "decimalgrid", "shaded": 78, "shaded2": 22}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.78", "+0.78"], ["0.78", 1, "+0.22"]]}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 9, "frames": 2, "count2": 3}, {"k": "decimalgrid", "grid": 10, "shaded": 9, "shaded2": 3}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.9", "0.3"], "answer": "1.2"}],
        [{"k": "tenframe", "count": 7, "frames": 2, "count2": 6}, {"k": "decimalgrid", "grid": 10, "shaded": 7, "shaded2": 6}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.7, 1], [1, 1.3]]}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.2, 1], [1, 0.7]]}, {"k": "decimalgrid", "grid": 10, "shaded": 10, "shaded2": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "1.2", "parts": ["0.5", "?"], "answer": "0.7"}],
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 8}, {"k": "decimalgrid", "grid": 10, "shaded": 8, "shaded2": 8}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.6]]}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 1], [1, 0.8]]}, {"k": "barmodel", "mode": "partwhole", "whole": "1.4", "parts": ["0.6", "?"], "answer": "0.8"}, {"k": "pvchart", "digits": "1.4"}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1]}, {"k": "zoomline", "n": 1, "from": 0, "to": 2, "levels": 1}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 0.8], [0.8, 0.3]]}, {"k": "barmodel", "mode": "partwhole", "whole": 1.4, "parts": [0.6, 0.5, "?"], "unit": "m", "answer": 0.3}, {"k": "zoomline", "n": 1, "from": 0, "to": 2, "levels": 1}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.78"}, {"k": "decimalgrid", "shaded": 98}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.98"]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 5}, {"k": "decimalgrid", "grid": 10, "shaded": 8, "shaded2": 5}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.3]]}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 1], [1, 0.5]]}, {"k": "barmodel", "mode": "partwhole", "whole": "1.4", "parts": ["0.9", "?"], "answer": "0.5"}, {"k": "pvchart", "digits": "1.4"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "pvchart", "digits": "0.3"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.3", "0.5"], "answer": "0.8"}),
        ({"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "all", "marks": [4.5, 4.7]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "all", "marks": [4.5, 4.7]}),
        ([{"k": "base10", "a": 400, "b": 135, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "400"}], {"k": "numberline", "from": 100, "to": 400, "step": 50, "open": True, "jumps": [[135, 200, "+ 65"], [200, 400, "+ 200"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 0}, {"k": "decimalgrid", "grid": 10, "shaded": 8}),
        ({"k": "pvchart", "digits": "8"}, {"k": "tenframe", "count": 8, "frames": 2, "count2": 5}),
        ({"k": "partwhole", "whole": 0.5, "parts": [0.2, "?"]}, {"k": "partwhole", "whole": 0.5, "parts": [0.2, "?"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "0.7"}, {"k": "tenframe", "count": 7, "frames": 2, "count2": 5}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.5]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.5]]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.3, 1], [1, 0.6]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.3, 1], [1, 0.6]]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 6, "frames": 2, "count2": 5}, {"k": "column", "op": "+", "a": "0.6", "b": "0.5"}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.5, 1, "− 0.5"], [1, 0.9, "− 0.1"]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.5, 1, "− 0.5"], [1, 0.9, "− 0.1"]]}),
        ({"k": "tenframe", "count": 9, "frames": 2, "count2": 4}, {"k": "column", "op": "+", "a": "0.9", "b": "0.4"}),
        ({"k": "decimalgrid", "shaded": 78, "shaded2": 22}, {"k": "partwhole", "whole": 0.47, "parts": [0.22, "?"]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 9, "frames": 2, "count2": 3}, {"k": "column", "op": "+", "a": "0.9", "b": "0.3"}),
        ({"k": "tenframe", "count": 7, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.7, 1], [1, 1.3]]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.2, 1], [1, 0.7]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.2, 1], [1, 0.7]]}),
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 8}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.6]]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 1], [1, 0.8]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 1], [1, 0.8]]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 0.8], [0.8, 0.3]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 0.8], [0.8, 0.3]]}),
        ({"k": "decimalgrid", "shaded": 98}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.98"]}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[0.8, 1], [1, 1.3]]}),
        ({"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 1], [1, 0.5]]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "marks": [1], "jumps": [[1.4, 1], [1, 0.5]]}),
    ],
})
# ---- end best tools ----
