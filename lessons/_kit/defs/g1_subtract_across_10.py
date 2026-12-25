"""Grade 1 · Subtract across 10. Support block lesson (G2 W05).
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 10 teaching slides, worksheet and its Guide D teaching
guide (Curriculum Hub). Get to 10 first: break apart the number we subtract, take away the part that reaches 10, then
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
TEN = lambda n: {"k": "tenframe", "count": min(n, 10), "frames": 2 if n > 10 else 1, **({"count2": n - 10} if n > 10 else {})}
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
        stem="I need to subtract ___ to get to 10. I break apart ___ into ___ and ___. I subtract ___ more.",
    ),
    ido=[
        dict(prompt="Find 18 − 8. What do you notice?", svg=TF_(18, 8), work=eq("18 − 8 = {S}"), a="10",
             notes="Cross out the 8 ones. 1 full ten is left: 10. Take away the ones and you land on 10."),
        dict(prompt="Find 14 − 6. Get to 10 first.", svg=svg.stack(TF_(14, 6), pw_split(6, 4, 2, r=28), gap=14),
             work=eqs("14 − 4 = {S}", "10 − 2 = {S}"), a="14 − 4 = 10, 10 − 2 = 8",
             notes="Break apart 6 into 4 and 2. Take 4 to get to 10. Then take 2 more: 8."),
        dict(prompt="Find 13 − 7 on the number line.", svg=bridge_line(5, 13, hops=[(13, 10), (10, 6)], unit=56, ring=10),
             work=eqs("13 − 3 = {S}", "10 − 4 = {S}"), a="13 − 3 = 10, 10 − 4 = 6",
             notes="Jump back 3 to 10. 7 is 3 and 4, so jump back 4 more: 6."),
    ],
    wedo=[
        dict(prompt="Find 12 − 4. Get to 10 first.", svg=svg.stack(TF_(12, 0), pw_split(4, 2, None, r=28), gap=14),
             work=eqs("12 − 2 = {S}", "10 − {S} = {S}"), a="12 − 2 = 10, 10 − 2 = 8"),
        dict(prompt="Find 12 − 8. Break apart 8.", svg=pw_split(8, 2, None, r=34),
             work=eqs("12 − 2 = 10", "10 − {S} = {S}"), a="6; 10 − 6 = 4. 12 − 8 = 4"),
        dict(wide=True, prompt="Find 16 − 7. Draw the jumps.", svg=jl(8, 16),
             work=eqs("16 − 6 = {S}", "10 − 1 = {S}"), a="16 − 6 = 10, 10 − 1 = 9"),
        dict(prompt="Joud works out 13 − 9: 13 − 3 = 10, 10 + 6 = 16. Circle True or False. Explain.", work=TF + eq("13 − 9 = {B}"),
             a="False. Joud added. 13 − 3 = 10, 10 − 6 = 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 15 − 7. Get to 10 first.", svg=TF_(15, 0), work=eqs("15 − 5 = {S}", "10 − 2 = {S}"), a="10; 8"),
        dict(stars=1, prompt="Find 11 − 4. Break apart 4.", svg=pw_split(4, 1, None, r=30), work=eqs("11 − 1 = {S}", "10 − {S} = {S}"),
             a="10; 10 − 3 = 7"),
        dict(stars=1, wide=True, prompt="Find 14 − 5. Draw the jumps.", svg=jl(8, 14), work=eq("14 − 5 = {B}"), a="9"),
        dict(stars=2, prompt="Complete. What do you notice?", work=eqs("11 − 4 = {B}", "13 − 6 = {B}", "15 − 8 = {B}"), calc=False, a="7 · 7 · 7. The answers are all 7."),
        dict(stars=2, prompt="Subtract.", svg=vfacts([(14, 8, "−"), (12, 5, "−"), (16, 9, "−")], gap=40), a="6 · 7 · 7"),
        dict(stars=2, prompt="Eman sees 15 birds. Some fly away. Now there are 7. How many fly away?", work=eq("15 − {B} = 7"), a="8"),
        dict(stars=3, prompt="Amir finds 17 − 8. Amir breaks apart 8 into 7 and 1. Is Amir right? Circle True or False.",
             work=TF + eq("17 − 8 = {B}"), a="True. 17 − 7 = 10, 10 − 1 = 9."),
        dict(stars=3, prompt="Sara has 12 stickers. Sara gives 3 to Ali. Then Sara gives 5 to Mona. How many stickers are left?",
             work=fr("{B} stickers"), a="4 stickers (12 − 3 = 9, 9 − 5 = 4)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 13 − 5. Get to 10 first.", work=eq("13 − 5 = {B}"), a="8 (13 − 3 = 10, 10 − 2 = 8)"),
        dict(wide=True, prompt="Add or subtract.", svg=vfacts([(6, 2, "+"), (7, 4, "−"), (17, 9, "−")], gap=60), a="8 · 3 · 8"),
    ],
)
L["student_intro"] = "In this lesson we will subtract across 10. We get to 10 first, then take away the rest."
finish_warm(L, WARM4, "Give a ten frame for boxes 1 and 2, a part-whole model for box 3 and a ten frame for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 10 · Subtract across 10"
L["guide_url"] = "https://drive.google.com/file/d/18KoOAsZrLv3JSrcAZFvPTuu1MfeeknVu/view"
L["guide"] = guide(
    one="To subtract across 10 we get to 10 first: break apart the number we subtract, take away the part that reaches 10, then take away the rest.",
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
    routine="Break apart the number we subtract, take away to 10, take away the rest, check the answer is smaller.",
    route=["18 − 8 = 10: taking away the ones lands on 10.", "14 − 6: break apart 6 into 4 and 2.", "14 − 4 = 10, then 10 − 2 = 8.",
           "The same on a number line: 13 − 7 as −3, then −4.", "Spot Joud's mistake: both steps go down."],
    ido_watch=["<b>Wrong split (13 − 9 as 7 and 2):</b> “How many gets you to 10 exactly? 3. Then 6.”",
               "<b>Counts back in ones and loses count:</b> “Jump to 10 first.”"],
    talk="Partner A says “I need to subtract ___ to get to 10.” Partner B says “Then I subtract ___ more.”",
    wedo_watch=["<b>Agrees with Joud:</b> “Can 13 − 9 be more than 13?”", "<b>Writes 10 − 4 = 14:</b> “We take away. Go down.”"],
    stuck="Use 2 ten frames and real counters. Take the ones away first, then take from the full ten.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The stickers problem has a grid to work on.",
    skip="Protect: break apart, get to 10, take the rest. Leave the ★★★ problems until the 2 steps are secure.",
    exits=["13 − 3 = 10, 10 − 2 = 8.", "6 + 2 = 8, 7 − 4 = 3, 17 − 9 = 8 in columns."],
    show="Show Joud's working: 13 − 3 = 10, 10 + 6 = 16. “How do you know Joud is wrong? Fix it.”",
    stems="“I need to subtract ___ to get to 10.” “I break apart ___ into ___ and ___.” “I subtract ___ more.”",
    support="2 ten frames and counters, a part-whole model, a number line 0 to 20, a rekenrek.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: subtract, break apart and get to 10.",
                      point="14 − 6: 14 is 10 and 4. Take the 4 ones away and 10 is left. 6 is 4 and 2, so we still take 2 from the 10: 8.",
                      ell="Point to the crossed-out counters: “take away”. Point to the part-whole: “break apart 6 into 4 and 2”. Students echo.",
                      student="“I need to subtract 4 to get to 10. Then I subtract 2 more.” Choral, partner, alone.",
                      tier2="Real counters on 2 ten frames: remove the 4 loose ones, then 2 from the full frame.",
                      watch="Students who write 10 + 2. Response: “We take away. Does it get bigger or smaller?”")

attach(L, {
    "prereq": [
        N("In this problem we break apart 5.", "5 is 4 and 1: the 2 parts make the whole.", ["Look at the whole: 5.", "1 part is 4.", "4 and 1 make 5."],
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
        N("In this problem we get to 10 first.", "6 is 4 and 2. 14 − 4 = 10. Then 10 − 2 = 8.", ["Break apart 6: 4 and 2.", "14 − 4 = 10.", "10 − 2 = 8."],
          "Frame: “I need to subtract 4 to get to 10.”", "Cross out the 4 ones, then 2 from the ten.", "Writing 10 + 2 = 12. Response: “Both steps take away.”",
          tools=[TEN(14), PW(6, [4, 2])]),
        N("In this problem we jump back on a number line.", "From 13 jump back 3 to 10. 7 is 3 and 4, so jump back 4 more: 6.",
          ["Jump −3 to 10.", "Jump −4.", "Land on 6."], "Frame: “I jump back ___ to 10.”", "Finger walks the jumps.",
          "One jump of 7 counted wrong. Response: “Stop at 10 first.”", tools=[NLT(0, 20, jumps=[[13, 10], [10, 6]])]),
    ],
    "wedo": [
        N("In this problem we subtract 4 from 12.", "12 is 10 and 2. 4 is 2 and 2. 12 − 2 = 10, 10 − 2 = 8.", ["Break apart 4: 2 and 2.", "12 − 2 = 10.", "10 − 2 = 8."],
          "Frame: “I break apart 4 into ___ and ___.”", "Ten frames with real counters.", "Breaking apart 4 as 3 and 1. Response: “What gets you to 10 exactly?”",
          tools=[TEN(12), PW(4, [2, 2])]),
        N("In this problem we break apart 8.", "12 − 2 = 10, so 8 is 2 and 6. 10 − 6 = 4.", ["8 is 2 and 6.", "12 − 2 = 10.", "10 − 6 = 4."],
          "Frame: “I need to subtract ___ more.”", "Part-whole with counters.", "Writing 12 − 8 = 6. Response: “6 is the part. What is 10 − 6?”",
          tools=[PW(8, [2, 6])]),
        N("In this problem we draw the jumps.", "16 − 6 = 10, then 10 − 1 = 9. Jump back 6, then 1.", ["Draw −6 to 10.", "Draw −1.", "Land on 9."],
          "Frame: “16 − 7 = ___.”", "Number line tool with jumps.", "Jumps drawn forward. Response: “Subtract goes back.”",
          tools=[NLT(0, 20, jumps=[[16, 10], [10, 9]])]),
        N("In this problem we test Joud.", "13 − 9 must be less than 13. Joud added 6. 13 − 3 = 10, 10 − 6 = 4.", ["Is 16 more than 13?", "Fix: 10 − 6 = 4.", "Circle False."],
          "Frame: “Joud is wrong because ___.”", "Counters: 13, take 9.", "Circling True. Response: “Can taking away make it bigger?”"),
    ],
    "youdo": [
        N("In this problem we get to 10 first.", "15 − 5 = 10, then 10 − 2 = 8, because 7 is 5 and 2.", ["15 − 5 = 10.", "10 − 2 = 8."],
          "Frame: “I need to subtract ___ to get to 10.”", "Ten frames with counters.", "Writing 12. Response: “Both steps take away.”",
          tell="“Take the ones first.”", tools=[TEN(15)]),
        N("In this problem we break apart 4.", "11 − 1 = 10. 4 is 1 and 3, so 10 − 3 = 7.", ["Break apart 4: 1 and 3.", "11 − 1 = 10.", "10 − 3 = 7."],
          "Frame: “I break apart 4 into 1 and ___.”", "Part-whole with counters.", "Writing 10 − 4 = 6. Response: “You took 1 already. How many more?”",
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
        N("In this problem we check Amir.", "17 − 7 = 10, 10 − 1 = 9. 7 and 1 make 8, so Amir is right.", ["17 − 7 = 10.", "10 − 1 = 9.", "Circle True."],
          "Frame: “Amir is right because ___.”", "Part-whole: 7 is 6 and 1.", "Circling False. Response: “Try his steps.”",
          tell="“Try the steps before you choose.”", tools=[PW(8, [7, 1])]),
        N("In this problem we subtract 2 times.", "12 − 3 = 9. Then 9 − 5 = 4. 4 stickers are left.", ["12 − 3 = 9.", "9 − 5 = 4.", "Write 4."],
          "Frame: “Sara has ___ stickers left.”", "12 counters: take 3, then 5.", "Stopping at 9. Response: “Sara gives stickers 2 times.”",
          tell="“2 steps: take away, then take away again.”", reveals="Plans a 2-step problem."),
    ],
    "exit": [
        N("In this problem we get to 10 first.", "13 − 3 = 10, 10 − 2 = 8.", ["Get to 10.", "Take the rest."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10 + 2. Note it.", reveals="Break apart to 10 and 2-step recording."),
        N("In this problem we add and subtract in columns.", "6 + 2 = 8. 7 − 4 = 3. 17 − 9 = 8.", ["Read the sign.", "Work it out.", "Write under the line."],
          "Read the signs aloud.", "Read aloud.", "Adding in the − columns. Note it.", reveals="Column format within 20."),
    ],
})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def _take(n, t, lo=None):
    """support for n - t across 10: ten frames, then 2 jumps on a number line."""
    a = n - 10; b = t - a
    return _s([f"Put {n} counters on 2 ten frames: 10 and {a}.", f"Take away the {a} loose counters. 10 is left.",
               f"Take {b} more from the full frame.", f"Count what is left: {n - t}."],
              [f"Draw a number line from {lo or n - t - 2} to {n}.", f"Jump back {a} to 10.", f"Jump back {b} more. Land on {n - t}."],
              f"“{t} is {a} and {b}. {n} − {a} = 10. 10 − {b} = {n - t}.”",
              [TEN(n), PW(t, [a, b]), NLT(max(0, n - t - 2), n, jumps=[[n, 10, f"−{a}"], [10, n - t, f"−{b}"]])])


_add("prereq", [
    _s(["Put 5 cubes in a line.", "Slide 4 to one side.", "Count the rest: 1."], ["Draw a part-whole model: 5 at the top.", "Write 4 in one part.", "Draw dots to fill 5: 1 more."],
       "“The 2 parts make the whole. 4 and 1 make 5.”", [PW(5, [4, "?"]), {"k": "counters", "n": 5}]),
    _s(["Put 8 counters on a ten frame.", "Count the empty boxes: 2."], ["Draw a ten frame with 8 dots.", "Count the empty boxes."],
       "“8 and 2 make 10. The empty boxes show the missing part.”", [TEN(8)]),
    _s(["Show 14 on 2 ten frames: 10 and 4.", "Take away the 4 loose counters.", "1 full frame is left: 10."], ["Draw 1 full ten frame and 4 dots.", "Cross out the 4 dots."],
       "“14 is 10 and 4. Take the 4 ones: 10 is left.”", [TEN(14), NLT(8, 16, jumps=[[14, 10, "−4"]])]),
])
_add("ido", [
    _s(["Put 18 counters on 2 ten frames: 10 and 8.", "Take away the 8 loose counters.", "1 full frame is left: 10."], ["Draw a number line 8 to 18.", "Jump back 8 from 18.", "Land on 10."],
       "“18 is 10 and 8. Take the 8 ones and we land on 10.”", [TEN(18), NLT(8, 18, jumps=[[18, 10, "−8"]])]),
    _take(14, 6, 6), _take(13, 7, 5),
])
_add("wedo", [_take(12, 4, 6), _take(12, 8, 2), _take(16, 7, 8),
               _s(["Show 13 counters.", "Take 9 away.", "Count what is left: 4. It is less than 13."], ["Draw 13 on a number line.", "Jump back 3 to 10, then back 6 to 4.", "Joud jumped forward: that is adding."],
                  "“Subtract makes it smaller. 13 − 9 cannot be 16.”", [TEN(13), NLT(2, 16, jumps=[[13, 10, "−3"], [10, 4, "−6"]])])])
_add("youdo", [
    _take(15, 7, 6), _take(11, 4, 5), _take(14, 5, 7),
    _s(["Make 11 with counters on ten frames. Take 4: 7.", "Make 13. Take 6: 7.", "Make 15. Take 8: 7."], ["Draw 3 number lines.", "Get to 10 on each, then jump the rest.", "Each lands on 7."],
       "“Both numbers go up by 2, so the difference stays the same.”", [TEN(13), NLT(5, 15, jumps=[[15, 10, "−5"], [10, 7, "−3"]])]),
    _s(["Show the top number with counters on 2 ten frames.", "Take away the bottom number: the ones first, then from the 10.", "Count what is left."], ["Draw a ten frame sketch beside each column.", "Cross out the bottom number.", "Write what is left under the line."],
       "“The top number is the whole. We take the bottom number away.”", [{"k": "column", "op": "-", "a": 14, "b": 8}, TEN(14)], "Do 12 − 5 and 16 − 9 the same way."),
    _s(["Put out 15 counters: the birds.", "Move birds away until 7 are left.", "Count the birds you moved: 8."], ["Draw a number line 7 to 15.", "Jump back 5 to 10, then 3 to 7.", "5 and 3 make 8."],
       "“15 birds, some fly away, 7 stay. The jumps show how many flew.”", [TEN(15), NLT(6, 16, jumps=[[15, 10, "−5"], [10, 7, "−3"]]), {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [7, "?"], "answer": 8}]),
    _take(17, 8, 7),
    _s(["Put out 12 counters: the stickers.", "Give 3 to Ali: 9 left.", "Give 5 to Mona: 4 left."], ["Draw a number line 0 to 12.", "Jump back 3, then jump back 5.", "Land on 4."],
       "“2 steps. Each time Sara gives stickers away, there are fewer.”", [{"k": "counters", "n": 12}, NLT(0, 12, jumps=[[12, 9, "−3"], [9, 4, "−5"]])]),
])
_add("exit", [_take(13, 5, 6),
              _s(["6 + 2: show 6 cubes, add 2.", "7 − 4: show 7, take 4.", "17 − 9: 2 ten frames, take 7 then 2."], ["Draw dots for each top number.", "Add or cross out the bottom number."],
                 "“Read the sign first: + adds, − takes away.”", [{"k": "column", "op": "-", "a": 17, "b": 9}, TEN(17)])])

L["warm4_guides"] = [
    _gd26(intro="In this box we add 6 and 3.", steps=["Start at 6.", "Count on 3: 7, 8, 9.", "Write 9."], point="Count on from the bigger number: it is quicker and the total is the same.",
          ell="Frame: “6 and 3 make ___.”", tier2="9 cubes: 6 red, 3 blue.", watch="Counting 6 again (writes 8). Response: “Start AT 6, then count 3 more.”",
          tools=[TEN(9)], support=_s(["Put 6 red cubes and 3 blue cubes in a tower.", "Count all: 9."], ["Draw a ten frame: 6 dots, then 3 more.", "1 box is empty: 9."], "“6 and 3 make 9.”", [TEN(9), NLT(0, 10, jumps=[[6, 9, "+3"]])])),
    _gd26(intro="In this box we add across 10.", steps=["8 needs 2 to make 10.", "5 is 2 and 3.", "10 + 3 = 13."], point="Make 10 first: 8 + 2 = 10, then the 3 left over make 13.",
          ell="Frame: “8 and 2 make 10. 10 and 3 make ___.”", tier2="2 ten frames: fill the first with 8, move 2.", watch="Writing 12 (lost 1). Response: “Check: 5 is 2 and 3.”",
          tools=[TEN(13), NLT(6, 14, jumps=[[8, 10, "+2"], [10, 13, "+3"]])],
          support=_s(["Put 8 counters on a ten frame.", "Add 2 of the 5 to fill it.", "Put the other 3 on frame 2: 13."], ["Draw a number line 8 to 13.", "Jump +2 to 10, then +3."], "“Fill the ten first. 10 and 3 more is 13.”", [TEN(13), PW(5, [2, 3])])),
    _gd26(intro="In this box we find the ones in 15.", steps=["15 is 1 ten and some ones.", "Count the ones: 5.", "Write 5."], point="15 is 1 ten and 5 ones, so 15 = 10 + 5.",
          ell="Frame: “15 is 10 and ___.”", tier2="1 ten rod and 5 cubes.", watch="Writing 15 or 1. Response: “How many ones are there?”",
          tools=[PW(15, [10, "?"]), {"k": "bundles", "tens": 1, "ones": 5}],
          support=_s(["Show 15 with 1 ten rod and 5 cubes.", "The rod is 10. The cubes are 5."], ["Draw a part-whole model: 15, 10, ___.", "Draw 5 dots in the empty part."], "“15 is 10 and 5.”", [{"k": "bundles", "tens": 1, "ones": 5}, TEN(15)])),
    _gd26(intro="In this box we find a bond to 10.", steps=["Show 7 on a ten frame.", "Count the empty boxes: 3.", "Write 3."], point="7 and 3 make 10: the empty boxes show the missing part.",
          ell="Frame: “___ and 7 make 10.”", tier2="Ten frame with 7 counters.", watch="Writing 17. Response: “The whole is 10. Count the empty boxes.”",
          tools=[TEN(7)], support=_s(["Put 7 counters on a ten frame.", "Fill the empty boxes with another color: 3."], ["Draw a ten frame with 7 dots.", "Count the empty boxes."], "“3 and 7 make 10.”", [TEN(7), PW(10, ["?", 7])])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "frames": 1}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "jumps": [[6, 9, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}],
        [{"k": "partwhole", "whole": 15, "parts": [10, "?"]}, {"k": "bundles", "tens": 1, "ones": 5}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}],
        [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "partwhole", "whole": 10, "parts": ["?", 7]}, {"k": "counters", "n": 7, "rows": 5}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 4, "count2": 1}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}, {"k": "partmat", "whole": 5, "parts": [4, 1], "start": "whole"}],
        [{"k": "tenframe", "count": 8, "frames": 1}, {"k": "rekenrek", "beads": 20, "show": 8}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 8, "to": 16, "step": 1, "jumps": [[14, 10, "−4"]]}, {"k": "partwhole", "whole": 14, "parts": [4, "?"], "answer": 10}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 8}, {"k": "numberline", "from": 8, "to": 18, "step": 1, "jumps": [[18, 10, "−8"]]}, {"k": "partwhole", "whole": 18, "parts": [8, "?"], "answer": 10}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[13, 10], [10, 6]]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "partwhole", "whole": 7, "parts": [3, 4]}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "numberline", "from": 6, "to": 12, "step": 1, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "numberline", "from": 2, "to": 12, "step": 1, "jumps": [[12, 10, "−2"], [10, 4, "−6"]]}, {"k": "partwhole", "whole": 8, "parts": [2, 6]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[16, 10], [10, 9]]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "partwhole", "whole": 7, "parts": [6, 1]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 2, "to": 16, "step": 1, "jumps": [[13, 10, "−3"], [10, 4, "−6"]]}, {"k": "partwhole", "whole": 13, "parts": [9, "?"], "answer": 4}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 6, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 7, "parts": [5, 2]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 1}, {"k": "numberline", "from": 5, "to": 11, "step": 1, "jumps": [[11, 10, "−1"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 4, "parts": [1, 3]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[14, 10], [10, 9]]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 5, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 13, "parts": [10, 3]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [10, 4]}, {"k": "partmat", "whole": 14, "parts": [10, 4], "start": "parts"}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 6, "to": 16, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "numberline", "from": 7, "to": 17, "step": 1, "jumps": [[17, 10, "−7"], [10, 9, "−1"]]}, {"k": "partwhole", "whole": 8, "parts": [7, 1]}],
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[12, 9, "−3"], [9, 4, "−5"]]}, {"k": "counters", "n": 12}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 6, "to": 13, "step": 1, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 5, "parts": [3, 2]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "partwhole", "whole": 17, "parts": [10, 7]}, {"k": "partmat", "whole": 17, "parts": [10, 7], "start": "parts"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "frames": 1}, {"k": "tenframe", "count": 6, "count2": 3}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 15, "parts": [10, "?"]}),
        ({"k": "tenframe", "count": 7, "frames": 1}, {"k": "tenframe", "count": 3, "count2": 7}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [4, 1]}, {"k": "partwhole", "whole": 5, "parts": [4, "?"]}),
        ({"k": "tenframe", "count": 8, "frames": 1}, {"k": "dotcards", "n": 8, "layout": "frame"}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "tenframe", "count": 14, "frames": 2}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 8}, {"k": "numberline", "from": 8, "to": 18, "step": 1, "jumps": [[18, 10, "−8"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 4, "to": 13, "step": 1, "jumps": [[13, 10, "−3"], [10, 6, "−4"]]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "numberline", "from": 6, "to": 12, "step": 1, "jumps": [[12, 10, "−2"], [10, 8, "−2"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "numberline", "from": 2, "to": 12, "step": 1, "jumps": [[12, 10, "−2"], [10, 4, "−6"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "numberline", "from": 7, "to": 16, "step": 1, "jumps": [[16, 10, "−6"], [10, 9, "−1"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 2, "to": 16, "step": 1, "jumps": [[13, 10, "−3"], [10, 4, "−6"]]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 6, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 1}, {"k": "numberline", "from": 5, "to": 11, "step": 1, "jumps": [[11, 10, "−1"], [10, 7, "−3"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 7, "to": 14, "step": 1, "jumps": [[14, 10, "−4"], [10, 9, "−1"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 5, "to": 15, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "column", "op": "-", "a": 14, "b": 8}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 6, "to": 16, "step": 1, "jumps": [[15, 10, "−5"], [10, 7, "−3"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "numberline", "from": 7, "to": 17, "step": 1, "jumps": [[17, 10, "−7"], [10, 9, "−1"]]}),
        ({"k": "counters", "n": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[12, 9, "−3"], [9, 4, "−5"]]}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 6, "to": 13, "step": 1, "jumps": [[13, 10, "−3"], [10, 8, "−2"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "column", "op": "-", "a": 17, "b": 9}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9, 'frames': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 15, 'parts': [10, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
    ],
    "prereq": [
        dict(mode='build', prompt='Split 5, using counters on the ten frame.', correct_when='Builds it: 1', tool={'k': 'tenframe', 'count': 4, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 4 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 18 − 8 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '14 − 4 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 − 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 14 − 4 = 10, 10 − 2 = 8 (or holds up the cards): 14 − 4 = 10, 10 − 2 = 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '13 − 3 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 − 4 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 13 − 3 = 10, 10 − 4 = 6 (or holds up the cards): 13 − 3 = 10, 10 − 4 = 6', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'jumps': [[13, 10], [10, 6]]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '12 − 2 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 − ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '10 − 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 12 − 2 = 10, 10 − 2 = 8 (or holds up the cards): 12 − 2 = 10, 10 − 2 = 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 2}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='12 − 2 = 10, 10 − ___ = ___', correct_when='Says 6; 10 − 6 = 4. 12 − 8 = 4 (or holds up the cards): 6; 10 − 6 = 4. 12 − 8 = 4', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 2}),
        dict(mode='build', prompt='Jump a counter along the number line to find 16 − 7.', correct_when='Builds it: 16 − 6 = 10, 10 − 1 = 9', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'jumps': [[16, 10], [10, 9]]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Joud added. 13 − 3 = 10, 10 − 6 = 4.', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '15 − 5 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 − 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 10 and 8 (or holds up the cards): 10; 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '11 − 1 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 − ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '10 − 3 = ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 10, 10, 3 and 7 (or holds up the cards): 10; 10 − 3 = 7', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 1}),
        dict(mode='build', prompt='Jump a counter along the number line to find 14 − 5.', correct_when='Builds it: 9', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'jumps': [[14, 10], [10, 9]]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='11 − 4 = ___, 13 − 6 = ___, 15 − 8 = ___', correct_when='Says 7, 7, 7 and 7 (or holds up the cards): 7 · 7 · 7. The answers are all 7.', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 6, 7 and 7 (or holds up the cards): 6 · 7 · 7', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many fly away on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 17 − 7 = 10, 10 − 1 = 9.', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many stickers on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 after the steps: 4 stickers (12 − 3 = 9, 9 − 5 = 4)', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 13 − 5 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: 8 (13 − 3 = 10, 10 − 2 = 8)', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 8, 3 and 8 (or holds up the cards): 8 · 3 · 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 7}),
    ],
})
