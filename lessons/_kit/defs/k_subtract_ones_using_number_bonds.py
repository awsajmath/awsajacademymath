"""Kindergarten · Subtract ones using number bonds.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 6 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). A known ones fact solves the teen fact: 8 − 3 = 5, so 18 − 3 = 15, because
only the ones change and the full ten stays. No exchanging. Test formats: circle 1 answer (a, b, c), True / False,
2 methods compared. Pictures are our own: ten frames with the counters taken away crossed out (1 frame for the ones
fact, 2 frames for the teen fact), part-whole models. K: at most 2 number sentences per problem. Year build yb62."""
from defs._yb35 import vis, big, fr, choices, TF, w4, wshape, mc, fin, N, guide, learn_guide, warm_guide, wide3
from defs._k_w09 import tfn, trk
from defs._yb01 import wcount
from defs._yb18 import nc
from defs._yb62 import gurl
import svg

M = "−"
ONE = lambda n, take=0, cell=48: nc(tfn(n, cell=cell, take=take, frames=1))
TWO = lambda n, take=0, cell=44: nc(tfn(n, cell=cell, take=take, frames=2, per=1))
S = lambda a, b: fr(f"{a} {M} {b} = {{B}}")
TFT = lambda n: {"k": "tenframe", "count": n, "frames": 2 if n > 10 else 1}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}

W4, WARM = w4([
    wcount(7),
    dict(q=f'Complete.{vis(nc(tfn(4, cell=40, frames=1)))}{big("4 and {B} make 10.")}', a="6", slide="4 and ___ make 10.",
         strand="Bonds to 10", when="last week"),
    dict(q=f'Find 1 less.{vis(trk([None, 16], cell=70, h=62, fs=32))}', a="15", slide="1 less than 16 is ___", strand="Counting", when="last month"),
    wshape("circle", ("square", "circle", "tri"), "the circle (2nd shape)"),
])

L = dict(
    id="K_Subtract_ones_using_number_bonds", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "partwhole", "numberline"],
    grade="Kindergarten",
    title="Subtract ones using number bonds",
    ican="I can use a fact I know to subtract ones. 8 − 3 = 5, so 18 − 3 = 15.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 6",
    student_intro="In this lesson we will use a fact we know to subtract. Only the ones change. The ten stays.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Bonds to 10", "Counting", "Shape"],
    prereq=[
        dict(q=f'Cross out 2.{vis(ONE(6, cell=40))}{big("6 − 2 = {B}")}', a="4", slide="6 − 2 = ___"),
        dict(q='<p class="big">9 − 1 =</p>', a="8", slide="9 − 1 = ___", calc=True),
        dict(q='<p class="big">5 − 3 =</p>', a="2", slide="5 − 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("subtract", "take away: −"), ("ones", "the single counters, not the full ten"), ("I know", "a fact I am sure of")],
        svg=svg.side_by_side(ONE(8, 3, cell=40), TWO(18, 3, cell=40), gap=50),
        rule="8 − 3 = 5. 18 is 1 ten and 8 ones. Take away 3 ones. The ten stays. 18 − 3 = 15.",
        stem="I know ___ − ___ = ___, so ___ − ___ = ___.",
    ),
    ido=[
        dict(prompt="Complete.", svg=ONE(8, 3), work=S(8, 3), a="5",
             notes="8 counters. Cross out 3. Count what is left: 5."),
        dict(prompt="Complete.", svg=TWO(18, 3), work=S(18, 3), a="15",
             notes="The full ten stays. 8 − 3 = 5 in the ones. 1 ten and 5 is 15."),
    ],
    wedo=[
        dict(prompt="Complete.", svg=TWO(17, 2), work=S(7, 2) + S(17, 2), a="5. 15."),
        dict(prompt="Use the fact. Complete.", svg=TWO(19, 4), work=fr(f"I know 9 {M} 4 = 5.") + S(19, 4), a="15"),
        dict(prompt=f"Khawla says: “19 {M} 8 = 1.” Circle True or False.", svg=TWO(19, 8), work=TF, a="False. 9 − 8 = 1, so 19 − 8 = 11."),
        dict(prompt="Complete.", work=S(6, 4) + S(16, 4), a="2. 12."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=ONE(7, 4), work=S(7, 4), a="3"),
        dict(stars=1, prompt="Complete.", svg=TWO(17, 4), work=S(17, 4), a="13"),
        dict(stars=1, prompt="Complete.", svg=TWO(15, 2), work=S(15, 2), a="13"),
        dict(stars=2, prompt="Complete.", work=S(8, 1) + S(18, 1), a="7. 17."),
        dict(stars=2, prompt="Complete.", work=S(9, 5) + S(19, 5), a="4. 14."),
        dict(stars=2, prompt=f"I know 8 {M} 7 = 1. Find 18 {M} 7. Circle 1.", work=mc(["1", "11", "15"]), a="b) 11"),
        dict(stars=3, prompt="Complete.", work=S(7, 3) + S(17, 3), a="4. 14."),
        dict(stars=3, prompt=f"Circle True or False.", work=big(f"13 {M} 3 = 10") + TF, a="True. 3 − 3 = 0, so 13 − 3 = 10."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=TWO(16, 3), work=S(6, 3) + S(16, 3), a="3. 13."),
        dict(wide=True, prompt="Use the fact. Complete.", work=fr(f"I know 8 {M} 2 = 6.") + S(18, 2), a="16"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 6 · Subtract ones using number bonds"
L["guide_url"] = gurl("K", 5, 6)
L["guide"] = guide(
    one="A ones fact we know solves the teen fact, because only the ones change and the ten stays: “I know 8 − 3 = 5, so 18 − 3 = 15.”",
    dnm="Take away from the ONES only; the full ten frame stays. The answer is 10 greater than the ones fact. No exchanging in this step.",
    model="2 ten frames: the full ten on top, the ones below with the taken-away counters crossed out; 1 frame for the ones fact beside it.",
    avoid="Examples that bridge 10 (13 − 5). Counting back 1 at a time from the teen number when a fact is known.",
    strands=["counting (fluency)", "bonds to 10 (last week)", "1 less (last month)", "shapes (last term)"],
    checks=["6 − 2 = 4 with counters.", "9 − 1 = 8.", "5 − 3 = 2."],
    gate="if subtraction within 10 is not secure, stay with 1 ten frame: cross out, count what is left. Then add the full ten.",
    vocab=[("subtract", "take away: −"), ("ones", "the single counters, not the full ten"), ("I know", "a fact I am sure of")],
    words=["“What fact do you know?”", "“Does the ten change?”", "“What is the same? What is different?”", "“So 18 − 3 is …?”"],
    routine="Solve the ones fact on 1 frame, build the teen number on 2 frames, cross out the same ones, say the stem.",
    route=["Solve 8 − 3 on 1 ten frame.", "Build 18 on 2 frames: a full ten and 8.", "Cross out 3 ones. The ten stays.",
           "Compare: “What is the same? What is different?”", "Say: “I know 8 − 3 = 5, so 18 − 3 = 15.”"],
    ido_watch=["<b>Counts back from 18 in ones</b>: “Use the fact. What is 8 − 3?”", "<b>Crosses out counters in the full ten</b>: “The ten stays. Take from the ones.”"],
    talk="Partner A says a ones fact (“9 − 4 = 5”). Partner B says the teen fact (“19 − 4 = 15”). Swap.",
    wedo_watch=["<b>Agrees with Khawla (19 − 8 = 1)</b>: “Where is the ten? It is still there: 11.”", "<b>Writes 5 for 17 − 2</b>: “Add back the ten: 15.”"],
    stuck="Give 2 real ten frames. Cover the full ten with a hand, solve the ones, then lift the hand.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and counters on the tables. Read each problem aloud.",
    skip="Protect: the ones fact, then the teen fact, the ten stays. Leave the circle-1 and True or False problems until the pairs are secure.",
    exits=["6 − 3 = 3, 16 − 3 = 13: uses the ones fact; the ten stays.", "8 − 2 = 6, so 18 − 2 = 16: applies a known fact."],
    show="Show 7 − 2 = 5 and 17 − 2 = 15 side by side. “What is the same? What is different?” (Same ones; 1 ten more.)",
    stems="“I know ___ − ___ = ___, so ___ − ___ = ___.” “The ten stays.” “Only the ones change.”",
    support="2 ten frames, double-sided counters, a part-whole mat, a number track.",
)
L["warm_guide"] = warm_guide(["counting", "bonds to 10", "1 less", "shapes"],
                             "Touch each counter once; fill the empty boxes with counters; point to the number before on a track; trace each shape.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we use a fact we know to subtract ones.",
    point="18 is a full ten and 8 ones. Taking away 3 ones changes only the ones (8 − 3 = 5), so the answer is a ten and 5: 15.",
    ell="Pre-teach subtract, ones, I know. Cover the full ten with a hand: “the ten stays”. Chorus the stem.",
    student="“I know 8 − 3 = 5, so 18 − 3 = 15.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: real counters on 2 frames, cross out with a pencil on the picture, then the number sentence.",
    watch="Students who count back in ones from 18. Response: “What fact do you know?”")

fin(L, {
    "prereq": [
        N("In this problem we take away 2.", "6 take away 2 leaves 4.", ["Cross out 2 counters.", "Count what is left: 4.", "Write 4."],
          "Frame: “6 take away 2 is 4.”", "Real counters on a ten frame.", "Writing 8. Response: “Take away makes it less.”", tools=[TFT(6)],
          stuck="Gate: if take away within 10 is not secure, stay with 1 frame."),
        N("In this problem we take away 1.", "1 less than 9 is 8.", ["Show 9 fingers.", "Put 1 down.", "Write 8."],
          "Frame: “9 take away 1 is 8.”", "Use fingers.", "Writing 10. Response: “Take away 1 is 1 less.”", tools=[TFT(9)]),
        N("In this problem we take away 3.", "5 take away 3 leaves 2.", ["Show 5 fingers.", "Put 3 down.", "Write 2."],
          "Frame: “5 take away 3 is 2.”", "Use fingers or counters.", "Writing 8. Response: “Is it more or less?”", tools=[TFT(5)]),
    ],
    "ido": [
        N("In this problem we take away 3 from 8.", "Cross out 3 of the 8: 5 are left. This is the fact we know.",
          ["Count 8.", "Cross out 3.", "Count what is left: 5.", "Write 5."], "Frame: “8 take away 3 is 5.”", "Real counters on 1 frame.",
          "Counting the crossed-out ones. Response: “Count only the ones left.”", say="“What is 8 − 3?”", tools=[TFT(8)]),
        N("In this problem we take away 3 from 18.", "18 is a full ten and 8 ones. Take 3 ones away: the ten stays and the ones are 5, so 15.",
          ["Point to the full ten: it stays.", "Look at the ones: 8 − 3 = 5.", "1 ten and 5 is 15.", "Write 15."],
          "Cover the ten with a hand: “the ten stays”.", "Build 18 on 2 real frames.", "Writing 5. Response: “Where is the ten?”",
          say="“Does the ten change?”", student="“I know 8 − 3 = 5, so 18 − 3 = 15.”", tools=[TFT(18)]),
    ],
    "wedo": [
        N("In this problem we do a pair of facts.", "7 − 2 = 5, so 17 − 2 = 15: the same ones and 1 more ten.",
          ["7 − 2 = 5.", "17 has a full ten.", "17 − 2 = 15."], "Partner talk: “I know 7 − 2 = 5, so 17 − 2 = 15.”",
          "Cover the full ten first.", "Writing 5 twice. Response: “Where is the ten?”", tools=[TFT(17)]),
        N("In this problem we use a fact.", "9 − 4 = 5, so 19 − 4 = 15.", ["Read the fact: 9 − 4 = 5.", "The ten stays.", "Write 15."],
          "Frame: “I know 9 − 4 = 5, so 19 − 4 = 15.”", "2 real frames.", "Counting back 4 and missing one. Response: “Use the fact.”", tools=[TFT(19)]),
        N("In this problem we check Khawla's idea.", "9 − 8 = 1, but the ten stays: 19 − 8 = 11.", ["Look at the ones: 9 − 8 = 1.", "The ten is still there.", "11, not 1: circle False."],
          "Frame: “It is false. 19 − 8 = 11.”", "Build 19; take 8 from the ones.", "Circling True. Response: “Where is the ten?”", tools=[TFT(19)]),
        N("In this problem we do a pair of facts.", "6 − 4 = 2, so 16 − 4 = 12.", ["6 − 4 = 2.", "Add the ten: 12."],
          "Frame: “I know 6 − 4 = 2, so 16 − 4 = 12.”", "Fingers for 6 − 4.", "Writing 2 for 16 − 4. Response: “The ten stays.”", tools=[PW(16, [4, "?"])]),
    ],
    "youdo": [
        N("In this problem we take away 4 from 7.", "★ Crossing out 4 of the 7 leaves the ones not crossed out: 3.", ["Count the crossed out: 4.", "Count what is left.", "Write 3."],
          "Frame: “7 take away 4 is 3.”", "Real counters.", "Writing 4. Response: “Count what is left.”", tell="“Count the ones not crossed out.”", tools=[TFT(7)]),
        N("In this problem we take away 4 from 17.", "★ 7 − 4 = 3, the ten stays: 13.", ["The ten stays.", "Ones: 7 − 4 = 3.", "Write 13."],
          "Frame: “17 − 4 = 13.”", "2 real frames.", "Writing 3. Response: “Where is the ten?”", tell="“The full ten stays.”", tools=[TFT(17)]),
        N("In this problem we take away 2 from 15.", "★ 5 − 2 = 3, so 13.", ["The ten stays.", "Ones: 5 − 2 = 3.", "Write 13."],
          "Frame: “15 − 2 = 13.”", "2 real frames.", "Writing 3. Response: “Add the ten.”", tell="“Take from the ones.”", tools=[TFT(15)]),
        N("In this problem we do a pair of facts.", "★★ 8 − 1 = 7, so 18 − 1 = 17.", ["Do 8 − 1.", "Add the ten.", "Write 17."],
          "Frame: “I know 8 − 1 = 7, so 18 − 1 = 17.”", "Fingers, then 2 frames.", "Writing 7 twice. Response: “18 has a ten.”",
          tell="“Do the first one. Use it for the second one.”", tools=[TFT(18)]),
        N("In this problem we do a pair of facts.", "★★ 9 − 5 = 4, so 19 − 5 = 14.", ["Do 9 − 5.", "Add the ten.", "Write 14."],
          "Frame: “I know 9 − 5 = 4, so 19 − 5 = 14.”", "Fingers, then 2 frames.", "Writing 4 twice. Response: “Where is the ten?”",
          tell="“Use the first fact.”", tools=[TFT(19)]),
        N("In this problem we choose the answer.", "★★ 8 − 7 = 1, so 18 − 7 = 11 (an assessment format: circle 1 answer).",
          ["Read the fact: 8 − 7 = 1.", "Add the ten: 11.", "Circle b."], "Read the 3 choices aloud.", "2 real frames.",
          "Circling a (1). Response: “Did the ten go away?”", tell="“The ten stays.”", tools=[TFT(18)]),
        N("In this problem we do a pair of facts.", "★★★ 7 − 3 = 4, so 17 − 3 = 14.", ["Do 7 − 3.", "Add the ten.", "Write 14."],
          "Frame: “I know 7 − 3 = 4, so 17 − 3 = 14.”", "Fingers, then 2 frames.", "Writing 4 twice. Response: “The ten stays.”",
          tell="“Use the first fact.”", reveals="Uses a pair of facts. Skip if overloaded.", tools=[TFT(17)]),
        N("In this problem we check a fact.", "★★★ 3 − 3 = 0, so 13 − 3 = 10: only the ten is left. True.",
          ["Ones: 3 − 3 = 0.", "The ten stays: 10.", "Circle True."], "Frame: “It is true. 13 − 3 = 10.”", "Build 13; take 3.",
          "Circling False. Response: “What is left? The full ten.”", tell="“Check the ones. Then the ten.”", reveals="Reasons with the ten. Skip if overloaded.",
          tools=[TFT(13)]),
    ],
    "exit": [
        N("In this problem we do a pair of facts.", "6 − 3 = 3; 16 has the same ones and a full ten that stays, so 16 − 3 = 13.", ["Do 6 − 3.", "Add the ten."], "Read the problem aloud.", "Allow counters; no prompting.",
          "Writing 3 twice. Note it for tomorrow.", reveals="3 and 13. Uses the ones fact; the ten stays."),
        N("In this problem we use a fact.", "8 − 2 = 6 in the ones; the ten stays, so 18 − 2 = 16.", ["Read the fact.", "Add the ten."], "Read the problem aloud.", "Allow counters; no prompting.",
          "Writing 6. Note it for tomorrow.", reveals="16. Applies a known fact to a teen number."),
    ],
})
wide3(L)

from lessons import _gd
# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
def SC(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    """these notes are plain _gd strings: the card is appended; _ptools adds a Tools row first if the note has none."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            c = dict(c); g = p.get("guide", "")
            pt = c.pop("_ptools", None)
            if pt and not g.startswith('<div class="gtools"'):
                g = _gd(tools=pt) + g
            p["guide"] = g + _gd(support=c)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)



TF2 = lambda n: {"k": "tenframe", "count": 10, "frames": 2, "count2": n - 10}


def ONES(a, b):
    return SC([f"Put {a} counters on a ten frame.", f"Take {b} away.", f"Count what is left: {a - b}."],
              [f"Draw {a} dots.", f"Cross out {b}.", f"Count the dots left: {a - b}."], f"“{a} take away {b} leaves {a - b}.”", [TFT(a), {"k": "fingers", "n": a}])


def TEEN(t, b, pair=True):
    o = t - 10
    return SC([f"Fill one ten frame (the ten) and put {o} in a second frame.", "Cover the full ten with a hand: it stays.", f"Take {b} from the ones: {o - b} left.",
               f"Lift the hand: 1 ten and {o - b} is {t - b}."],
              ["Draw a full ten frame and a frame with " + f"{o} dots.", f"Cross out {b} dots in the ones frame only.", f"Write {o} − {b} = {o - b}, then {t} − {b} = {t - b}."],
              f"“I know {o} − {b} = {o - b}, so {t} − {b} = {t - b}. The ten stays.”" if pair else f"“The ten stays. Only the ones change: {t - b}.”",
              [TF2(t), {"k": "bundles", "tens": 1, "ones": o}])


add_support(L, {
    "prereq": [ONES(6, 2), ONES(9, 1), ONES(5, 3)],
    "ido": [ONES(8, 3), TEEN(18, 3)],
    "wedo": [TEEN(17, 2), TEEN(19, 4), TEEN(19, 8), TEEN(16, 4)],
    "youdo": [ONES(7, 4), TEEN(17, 4, False), TEEN(15, 2, False), TEEN(18, 1), TEEN(19, 5), TEEN(18, 7), TEEN(17, 3), TEEN(13, 3)],
    "exit": [TEEN(16, 3), TEEN(18, 2)],
})
for p, n in zip(L["exit"], (16, 18)):                         # the exit notes had no Tools row
    if not p["guide"].startswith('<div class="gtools"'):
        p["guide"] = _gd(tools=[TFT(n)]) + p["guide"]

L["warm4_guides"] = [
    _gd(intro="In this box we count.", steps=["Touch each one once.", "Say one number for each.", "Write 7."], point="Each object gets one number. The last number tells how many.",
        ell="Frame: “There are ___.”", tier2="Cross out each one as you count.", watch="Counting one twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 7}],
        support=SC(["Put 7 counters in a row.", "Touch and count each."], ["Draw 7 dots.", "Number them 1 to 7."], "“The last number tells how many.”", [{"k": "counters", "n": 7}])),
    _gd(intro="In this box we find what makes 10 with 4.", steps=["Count the counters: 4.", "Count the empty boxes: 6.", "Write 6."], point="A ten frame has 10 boxes, so the empty boxes show what 4 needs to make 10.",
        ell="Frame: “4 and ___ make 10.”", tier2="Fill the empty boxes with real counters.", watch="Writing 10 or 4. Response: “Count the empty boxes.”", tools=[TFT(4)],
        support=SC(["Put 4 counters on a ten frame.", "Fill the empty boxes with another color.", "Count them: 6."], ["Draw a ten frame with 4 dots.", "Draw dots in the empty boxes: 6."],
                   "“4 and 6 make 10.”", [TFT(4), {"k": "fingers", "n": 4}])),
    _gd(intro="In this box we find 1 less than 16.", steps=["Find 16.", "Step back 1.", "Write 15."], point="1 less is the number just before.",
        ell="Frame: “1 less than 16 is ___.”", tier2="Point along a number track.", watch="Writing 17. Response: “Less: step back.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 20, "marker": 16, "hide": [15]}],
        support=SC(["Build 16: a ten stick and 6 cubes.", "Take 1 cube off.", "Count: 15."], ["Draw a track 14 to 17.", "Ring 16, jump back 1: 15."], "“1 less than 16 is 15.”",
                   [{"k": "numbertrack", "from": 10, "to": 20, "marker": 16, "hide": [15]}])),
    _gd(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one with no corners.", "Circle it."], point="A circle is round: no straight sides, no corners.",
        ell="Frame: “It is a circle.”", tier2="Trace each shape.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}],
        support=SC(["Hold a square, circle and triangle tile.", "Feel for corners.", "Hold up the one with none."], ["Draw the shapes.", "Dot each corner: no dots is the circle."],
                   "“A circle has no corners.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Subtracting from a teen number is Grade 1 (1.OA.C.6); Kindergarten subtracts within 10."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# 8 - 3 = 5, so 18 - 3 = 15: the double ten frame (a full ten and the ones; cover the ten, take from the ones) first;
# the same number as 1 ten bundle and loose ones (take only loose ones away; the ten stays) second; the two jumps back on
# a 0 to 20 number line (8 back 3 to 5, and 18 back 3 to 15: the same jump, 10 further on) third. Within 10: the ten
# frame, fingers and the jumps back.
from lessons import set_best, set_support_tools  # noqa: E402
T2 = lambda ones: {"k": "tenframe", "count": 10, "count2": ones, "frames": 2}
BU = lambda ones: {"k": "bundles", "tens": 1, "ones": ones}
NL2 = lambda a, b: {"k": "numberline", "from": 0, "to": 20, "jumps": [[a, a - b, f"-{b}"], [10 + a, 10 + a - b, f"-{b}"]], "marks": [{"at": 10 + a - b, "show": "?", "answer": 10 + a - b}]}
NL1 = lambda a, b: {"k": "numberline", "from": 0, "to": 10, "jumps": [[a - i, a - i - 1, ""] for i in range(b)], "marks": [{"at": a - b, "show": "?", "answer": a - b}]}
TF = lambda n: {"k": "tenframe", "count": n, "frames": 1}
TEEN = lambda a, b: [T2(a), BU(a), NL2(a, b)]
ONE = lambda a, b: [TF(a), {"k": "fingers", "n": a}, NL1(a, b)]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "cube", "layout": "line"}, {"k": "counters", "n": 7, "rows": 7}, TF(7)],
        [TF(4), {"k": "partwhole", "whole": 10, "parts": [4, "?"], "answer": 6}, {"k": "fingers", "n": 4}],
        [{"k": "numbertrack", "from": 10, "to": 20, "marker": 16, "hide": [15]}, BU(6), {"k": "numberline", "from": 10, "to": 20, "jumps": [[16, 15, "-1"]]}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
    ],
    "prereq": [ONE(6, 2), ONE(9, 1), ONE(5, 3)],
    "ido": [ONE(8, 3), TEEN(8, 3)],
    "wedo": [TEEN(7, 2), TEEN(9, 4), TEEN(9, 8), [T2(6), {"k": "partwhole", "whole": 16, "parts": [4, "?"], "answer": 12}, NL2(6, 4)]],
    "youdo": [ONE(7, 4), TEEN(7, 4), TEEN(5, 2), TEEN(8, 1), TEEN(9, 5), TEEN(8, 7), TEEN(7, 3), TEEN(3, 3)],
    "exit": [TEEN(6, 3), TEEN(8, 2)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
        (TF(4), {"k": "tenframe", "count": 4, "count2": 6}),
        (BU(6), {"k": "numbertrack", "from": 14, "to": 17, "marker": 16}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}),
    ],
    "prereq": [(TF(6), NL1(6, 2)), (TF(9), NL1(9, 1)), (TF(5), NL1(5, 3))],
    "ido": [(TF(8), NL1(8, 3)), ([T2(8), BU(8)], T2(8))],
    "wedo": [([T2(7), BU(7)], T2(7)), ([T2(9), BU(9)], T2(9)), ([T2(9), BU(9)], T2(9)), ([T2(6), BU(6)], T2(6))],
    "youdo": [(TF(7), NL1(7, 4)), ([T2(7), BU(7)], T2(7)), ([T2(5), BU(5)], T2(5)), ([T2(8), BU(8)], T2(8)), ([T2(9), BU(9)], T2(9)),
              ([T2(8), BU(8)], T2(8)), ([T2(7), BU(7)], T2(7)), ([T2(3), BU(3)], T2(3))],
    "exit": [([T2(6), BU(6)], T2(6)), ([T2(8), BU(8)], T2(8))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 4, 'frames': 1}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'marker': 16, 'hide': [15]}),
        dict(mode='point', prompt='Point to the circle.', at=2, correct_when='Points to the circle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 6, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 9, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 5, 'frames': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. 15.', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 9 − 8 = 1, so 19 − 8 = 11.', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. 12.', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 17.', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 14.', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 11, 12], answer=11, correct_when='Points to or taps 11: b) 11', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 14.', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 3 − 3 = 0, so 13 − 3 = 10.', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 13.', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
    ],
})
