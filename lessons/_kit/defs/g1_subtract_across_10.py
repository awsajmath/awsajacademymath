"""Grade 1 · Subtract across 10. Support block lesson (G2 W05).
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 10 teaching slides, worksheet and its Guide D teaching
guide (Curriculum Hub). Get to 10 first: partition the number we subtract, take away the part that reaches 10, then
take away the rest (14 − 6: 14 − 4 = 10, 10 − 2 = 8). Ten frames with counters crossed out, part-whole models and
number lines with backward jumps. Pictures are our own. CCSS test item (1.OA.C.6): add and subtract within 20 in the
column (vertical) format (6 + 2, 7 − 4, 14 − 8). Test formats: column facts, True / False with "Explain", a missing
number, a multi-step word problem with a working grid. Year build yb72."""
import svg
from defs._yb72 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, vfact, side, vis, nline, W
from defs._g1_w10 import bridge_line, eq, eqs
from defs._k_w09 import tfn
from defs._g1_w09 import pw_split
from defs._yb26 import nowrite

TF_ = lambda n, take, cell=34: nowrite(tfn(n, cell=cell, take=take, frames=2, per=1))
NLT = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "step": 1}, **k)
TEN = lambda n: {"k": "tenframe", "n": n}
PW = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}


def vfacts(items, gap=50):
    """column facts side by side, digits close together and big."""
    return side(*[vfact(t, b, o, None, 44, 74, 60) for t, b, o in items], gap=gap)


def jl(lo, hi):
    """a blank number line lo..hi, every number shown, the 10 circled, to draw the jumps on."""
    return nline(lo, hi, 1, w=72 * (hi - lo) + 90, fs=40, mid=10)

WARM4 = [
    calc("6 + 3 =", "9", "Addition facts", "fluency"),
    calc("8 + 5 =", "13", "Add across 10", "last week"),
    Wm(wq("Complete.") + big("15 = 10 + {B}"), "5", "15 = 10 + ___", "Place value", "last month"),
    Wm(wq("Complete the bond to 10.") + big("10 = {B} + 7"), "3", "10 = ___ + 7", "Bonds to 10", "last term"),
]

L = dict(
    id="G1_Subtract_across_10", warm_h=30, check_h=48,
    tools=["tenframe", "numberline", "partwhole", "counters"],
    grade="Grade 1",
    title="Subtract across 10",
    ican="I can subtract across 10.",
    ccss="1.OA.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 10",
    prereq=[
        dict(q=wq("Split 5.", pw_split(5, 4, None, r=30)), a="1", slide="5 is 4 and ___"),
        dict(q=big("10 = {B} + 8"), a="2", slide="10 = ___ + 8"),
        dict(q=big("14 − 4 = {B}"), a="10", slide="14 − 4 = ___"),
    ],
    intro=dict(
        vocab=[("subtract", "take away; the number gets smaller"), ("partition", "split a number into 2 parts"),
               ("get to 10", "take away the ones first to land on 10")],
        svg=svg.side_by_side(TF_(14, 6, 40), pw_split(6, 4, 2, r=34), gap=40),
        rule="14 − 6: take 4 to get to 10. Then take 2 more. 14 − 4 = 10, 10 − 2 = 8.",
        stem="I need to subtract ___ to get to 10. I partition ___ into ___ and ___. I subtract ___ more.",
    ),
    ido=[
        dict(prompt="Find 18 − 8. What do you notice?", svg=TF_(18, 8), work=eq("18 − 8 = {S}"), a="10",
             notes="Cross out the 8 ones. 1 full ten is left: 10. Take away the ones and you land on 10."),
        dict(prompt="Find 14 − 6. Get to 10 first.", svg=svg.stack(TF_(14, 6), pw_split(6, 4, 2, r=28), gap=14),
             work=eqs("14 − 4 = {S}", "10 − 2 = {S}"), a="14 − 4 = 10, 10 − 2 = 8",
             notes="Partition 6 into 4 and 2. Take 4 to get to 10. Then take 2 more: 8."),
        dict(prompt="Find 13 − 7 on the number line.", svg=bridge_line(5, 13, hops=[(13, 10), (10, 6)], unit=56, ring=10),
             work=eqs("13 − 3 = {S}", "10 − 4 = {S}"), a="13 − 3 = 10, 10 − 4 = 6",
             notes="Jump back 3 to 10. 7 is 3 and 4, so jump back 4 more: 6."),
    ],
    wedo=[
        dict(prompt="Find 12 − 4. Get to 10 first.", svg=svg.stack(TF_(12, 4), pw_split(4, 2, None, r=28), gap=14),
             work=eqs("12 − 2 = {S}", "10 − {S} = {S}"), a="12 − 2 = 10, 10 − 2 = 8"),
        dict(prompt="Find 12 − 8. Partition 8.", svg=pw_split(8, 2, None, r=34),
             work=eqs("12 − 2 = 10", "10 − {S} = {S}"), a="6; 10 − 6 = 4. 12 − 8 = 4"),
        dict(wide=True, prompt="Find 16 − 7. Draw the jumps.", svg=jl(8, 16),
             work=eqs("16 − 6 = {S}", "10 − 1 = {S}"), a="16 − 6 = 10, 10 − 1 = 9"),
        dict(prompt="Jo works out 13 − 9: 13 − 3 = 10, 10 + 6 = 16. Circle True or False. Explain.", work=TF + eq("13 − 9 = {B}"),
             a="False. Jo added. 13 − 3 = 10, 10 − 6 = 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 15 − 7. Get to 10 first.", svg=TF_(15, 7), work=eqs("15 − 5 = {S}", "10 − 2 = {S}"), a="10; 8"),
        dict(stars=1, prompt="Find 11 − 4. Partition 4.", svg=pw_split(4, 1, None, r=30), work=eqs("11 − 1 = {S}", "10 − {S} = {S}"),
             a="10; 10 − 3 = 7"),
        dict(stars=1, wide=True, prompt="Find 14 − 5. Draw the jumps.", svg=jl(8, 14), work=eq("14 − 5 = {B}"), a="9"),
        dict(stars=2, prompt="Complete. What do you notice?", work=eqs("11 − 4 = {B}", "13 − 6 = {B}", "15 − 8 = {B}"), calc=False, a="7 · 7 · 7. The answers are all 7."),
        dict(stars=2, prompt="Subtract.", svg=vfacts([(14, 8, "−"), (12, 5, "−"), (16, 9, "−")], gap=40), a="6 · 7 · 7"),
        dict(stars=2, prompt="Eva sees 15 birds. Some fly away. Now there are 7. How many fly away?", work=eq("15 − {B} = 7"), a="8"),
        dict(stars=3, prompt="Amir finds 16 − 7. Amir partitions 7 into 6 and 1. Is Amir right? Circle True or False.",
             work=TF + eq("16 − 7 = {B}"), a="True. 16 − 6 = 10, 10 − 1 = 9."),
        dict(stars=3, prompt="Sara has 12 stickers. Sara gives 3 to Ali. Then Sara gives 5 to Mona. How many stickers are left?",
             work=fr("{B} stickers"), a="4 stickers (12 − 3 = 9, 9 − 5 = 4)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 14 − 6. Get to 10 first.", work=eq("14 − 6 = {B}"), a="8 (14 − 4 = 10, 10 − 2 = 8)"),
        dict(wide=True, prompt="Add or subtract.", svg=vfacts([(6, 2, "+"), (7, 4, "−"), (14, 8, "−")], gap=60), a="8 · 3 · 6"),
    ],
)
L["student_intro"] = "In this lesson we will subtract across 10. We get to 10 first, then take away the rest."
finish_warm(L, WARM4, "Give a ten frame for boxes 1 and 2, a part-whole model for box 3 and a ten frame for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 10 · Subtract across 10"
L["guide_url"] = "https://drive.google.com/file/d/18KoOAsZrLv3JSrcAZFvPTuu1MfeeknVu/view"
L["guide"] = guide(
    one="To subtract across 10 we get to 10 first: partition the number we subtract, take away the part that reaches 10, then take away the rest.",
    dnm="take away the ones to land on 10, then subtract the rest FROM 10. Both steps go down: the answer is less than the start.",
    model="Two ten frames with the counters crossed out, a part-whole model for the number we subtract, and a number line with 2 backward jumps.",
    avoid="Counting back in ones only; adding the second part (10 + 6); splitting the number we subtract into parts that do not reach 10.",
    strands=["addition facts (fluency)", "add across 10 (last week)", "place value (last month)", "bonds to 10 (last term)"],
    checks=["5 is 4 and 1.", "10 = 2 + 8.", "14 − 4 = 10."],
    gate="if bonds to 10 and teen − ones = 10 are not secure, stop. Practice 14 − 4, 17 − 7 on ten frames first.",
    vocab=[("subtract", "take away; the number gets smaller"), ("partition", "split a number into 2 parts"),
           ("get to 10", "take away the ones first to land on 10")],
    words=["“Take away the ones. Where do we land?”", "“How many do we need to subtract to get to 10?”",
           "“How many more do we still need to subtract?”", "“Is the answer less than the start?”"],
    routine="Partition the number we subtract, take away to 10, take away the rest, check the answer is smaller.",
    route=["18 − 8 = 10: taking away the ones lands on 10.", "14 − 6: partition 6 into 4 and 2.", "14 − 4 = 10, then 10 − 2 = 8.",
           "The same on a number line: 13 − 7 as −3, then −4.", "Spot Jo's mistake: both steps go down."],
    ido_watch=["<b>Wrong split (13 − 9 as 7 and 2):</b> “How many gets you to 10 exactly? 3. Then 6.”",
               "<b>Counts back in ones and loses count:</b> “Jump to 10 first.”"],
    talk="Partner A says “I need to subtract ___ to get to 10.” Partner B says “Then I subtract ___ more.”",
    wedo_watch=["<b>Agrees with Jo:</b> “Can 13 − 9 be more than 13?”", "<b>Writes 10 − 4 = 14:</b> “We take away. Go down.”"],
    stuck="Use 2 ten frames and real counters. Take the ones away first, then take from the full ten.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The stickers problem has a grid to work on.",
    skip="Protect: partition, get to 10, take the rest. Leave the ★★★ problems until the 2 steps are secure.",
    exits=["14 − 4 = 10, 10 − 2 = 8.", "6 + 2 = 8, 7 − 4 = 3, 14 − 8 = 6 in columns."],
    show="Show Jo's working: 13 − 3 = 10, 10 + 6 = 16. “How do you know Jo is wrong? Fix it.”",
    stems="“I need to subtract ___ to get to 10.” “I partition ___ into ___ and ___.” “I subtract ___ more.”",
    support="2 ten frames and counters, a part-whole model, a number line 0 to 20, a rekenrek.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: subtract, partition and get to 10.",
                      point="14 − 6: 14 is 10 and 4. Take the 4 ones away and 10 is left. 6 is 4 and 2, so we still take 2 from the 10: 8.",
                      ell="Point to the crossed-out counters: “take away”. Point to the part-whole: “partition 6 into 4 and 2”. Students echo.",
                      student="“I need to subtract 4 to get to 10. Then I subtract 2 more.” Choral, partner, alone.",
                      tier2="Real counters on 2 ten frames: remove the 4 loose ones, then 2 from the full frame.",
                      watch="Students who write 10 + 2. Response: “We take away. Does it get bigger or smaller?”")

attach(L, {
    "prereq": [
        N("In this problem we partition 5.", "5 is 4 and 1: the 2 parts make the whole.", ["Look at the whole: 5.", "1 part is 4.", "4 and 1 make 5."],
          "Frame: “5 is 4 and ___.”", "5 counters: move 4 away.", "Writing 9 (added). Response: “The parts make 5.”", tools=[PW(5, [4, 1])]),
        N("In this problem we find a bond to 10.", "8 and 2 make 10, so 10 = 2 + 8.", ["Show 8 on a ten frame.", "Count the empty boxes: 2."],
          "Frame: “8 and ___ make 10.”", "Ten frame with 8.", "Writing 18. Response: “Count the empty boxes.”", tools=[TEN(8)]),
        N("In this problem we take away the ones.", "14 is 10 and 4. Take the 4 ones: 10 is left.", ["14 is 10 and 4.", "Take 4: 10."],
          "Frame: “14 − 4 = ___.”", "2 ten frames, 14 counters.", "Writing 18. Response: “Take away makes it smaller.”", tools=[TEN(14)]),
    ],
    "ido": [
        N("In this problem we land on 10.", "18 is 10 and 8. Take the 8 ones and the full ten is left: 10.", ["Cross out 8 ones.", "Count what is left: 10."],
          "Frame: “18 − 8 = ___.”", "Real counters on 2 ten frames.", "Crossing out from the full frame. Response: “Take the loose ones first.”",
          say="“Take away the ones. Where do we land?”", tools=[TEN(18)]),
        N("In this problem we get to 10 first.", "6 is 4 and 2. 14 − 4 = 10. Then 10 − 2 = 8.", ["Partition 6: 4 and 2.", "14 − 4 = 10.", "10 − 2 = 8."],
          "Frame: “I need to subtract 4 to get to 10.”", "Cross out the 4 ones, then 2 from the ten.", "Writing 10 + 2 = 12. Response: “Both steps take away.”",
          tools=[TEN(14), PW(6, [4, 2])]),
        N("In this problem we jump back on a number line.", "From 13 jump back 3 to 10. 7 is 3 and 4, so jump back 4 more: 6.",
          ["Jump −3 to 10.", "Jump −4.", "Land on 6."], "Frame: “I jump back ___ to 10.”", "Finger walks the jumps.",
          "One jump of 7 counted wrong. Response: “Stop at 10 first.”", tools=[NLT(0, 20, jumps=[[13, 10], [10, 6]])]),
    ],
    "wedo": [
        N("In this problem we subtract 4 from 12.", "12 is 10 and 2. 4 is 2 and 2. 12 − 2 = 10, 10 − 2 = 8.", ["Partition 4: 2 and 2.", "12 − 2 = 10.", "10 − 2 = 8."],
          "Frame: “I partition 4 into ___ and ___.”", "Ten frames with real counters.", "Partitioning 4 as 3 and 1. Response: “What gets you to 10 exactly?”",
          tools=[TEN(12), PW(4, [2, 2])]),
        N("In this problem we partition 8.", "12 − 2 = 10, so 8 is 2 and 6. 10 − 6 = 4.", ["8 is 2 and 6.", "12 − 2 = 10.", "10 − 6 = 4."],
          "Frame: “I need to subtract ___ more.”", "Part-whole with counters.", "Writing 12 − 8 = 6. Response: “6 is the part. What is 10 − 6?”",
          tools=[PW(8, [2, 6])]),
        N("In this problem we draw the jumps.", "16 − 6 = 10, then 10 − 1 = 9. Jump back 6, then 1.", ["Draw −6 to 10.", "Draw −1.", "Land on 9."],
          "Frame: “16 − 7 = ___.”", "Number line tool with jumps.", "Jumps drawn forward. Response: “Subtract goes back.”",
          tools=[NLT(0, 20, jumps=[[16, 10], [10, 9]])]),
        N("In this problem we test Jo.", "13 − 9 must be less than 13. Jo added 6. 13 − 3 = 10, 10 − 6 = 4.", ["Is 16 more than 13?", "Fix: 10 − 6 = 4.", "Circle False."],
          "Frame: “Jo is wrong because ___.”", "Counters: 13, take 9.", "Circling True. Response: “Can taking away make it bigger?”"),
    ],
    "youdo": [
        N("In this problem we get to 10 first.", "15 − 5 = 10, then 10 − 2 = 8, because 7 is 5 and 2.", ["15 − 5 = 10.", "10 − 2 = 8."],
          "Frame: “I need to subtract ___ to get to 10.”", "Ten frames with counters.", "Writing 12. Response: “Both steps take away.”",
          tell="“Take the ones first.”", tools=[TEN(15)]),
        N("In this problem we partition 4.", "11 − 1 = 10. 4 is 1 and 3, so 10 − 3 = 7.", ["Partition 4: 1 and 3.", "11 − 1 = 10.", "10 − 3 = 7."],
          "Frame: “I partition 4 into 1 and ___.”", "Part-whole with counters.", "Writing 10 − 4 = 6. Response: “You took 1 already. How many more?”",
          tell="“How many left to take?”", tools=[PW(4, [1, 3])]),
        N("In this problem we use a number line.", "14 − 4 = 10, then 10 − 1 = 9.", ["Jump back 4 to 10.", "Jump back 1.", "Write 9."],
          "Frame: “14 − 5 = ___.”", "Finger on the line.", "Landing on 10 and stopping. Response: “5 is 4 and 1. Jump 1 more.”",
          tell="“Stop at 10, then jump the rest.”", tools=[NLT(0, 20, jumps=[[14, 10], [10, 9]])]),
        N("In this problem we find a pattern.", "Each answer is 7: 11 − 4, 13 − 6, 15 − 8. Both numbers go up by 2.", ["Get to 10.", "Take the rest.", "Look at the answers."],
          "Frame: “The answers are all ___.”", "Ten frames for the first one.", "Different answers. Response: “Check each with a ten frame.”",
          tell="“Get to 10 first each time.”"),
        N("In this problem we subtract in columns.", "Same facts in a column: the top number take away the bottom number. 6, 7, 7.", ["Read the top number.", "Take away the bottom.", "Write under the line."],
          "Frame: “14 take away 8 is ___.”", "Ten frames beside each column.", "Subtracting top from bottom. Response: “Start with the top number.”",
          tell="“Top number take away bottom number.”"),
        N("In this problem we find a missing number.", "15 − ? = 7. From 15, take 5 to 10, then 3 more to 7: 8 fly away.", ["15 − 5 = 10.", "10 − 3 = 7.", "5 + 3 = 8."],
          "Point to “fly away”. Frame: “___ birds fly away.”", "15 counters: take away until 7 are left.", "Writing 22 (added). Response: “Fewer are left. Subtract.”",
          tell="“Some go away: subtract.”", tools=[TEN(15)]),
        N("In this problem we check Amir.", "16 − 6 = 10, 10 − 1 = 9. 6 and 1 make 7, so Amir is right.", ["16 − 6 = 10.", "10 − 1 = 9.", "Circle True."],
          "Frame: “Amir is right because ___.”", "Part-whole: 7 is 6 and 1.", "Circling False. Response: “Try his steps.”",
          tell="“Try the steps before you choose.”", tools=[PW(7, [6, 1])]),
        N("In this problem we subtract 2 times.", "12 − 3 = 9. Then 9 − 5 = 4. 4 stickers are left.", ["12 − 3 = 9.", "9 − 5 = 4.", "Write 4."],
          "Frame: “Sara has ___ stickers left.”", "12 counters: take 3, then 5.", "Stopping at 9. Response: “Sara gives stickers 2 times.”",
          tell="“2 steps: take away, then take away again.”", reveals="Plans a 2-step problem."),
    ],
    "exit": [
        N("In this problem we get to 10 first.", "14 − 4 = 10, 10 − 2 = 8.", ["Get to 10.", "Take the rest."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10 + 2. Note it.", reveals="Partition to 10 and 2-step recording."),
        N("In this problem we add and subtract in columns.", "6 + 2 = 8. 7 − 4 = 3. 14 − 8 = 6.", ["Read the sign.", "Work it out.", "Write under the line."],
          "Read the signs aloud.", "Read aloud.", "Adding in the − columns. Note it.", reveals="Column format within 20."),
    ],
})
