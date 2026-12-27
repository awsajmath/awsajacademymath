"""Grade 1 · Choose notes and coins, taught in dirhams and riyals.
Sources: WRM Y2 Spring Block 1 (Money) Step 4 teaching slides, worksheet, TA pre-teach, answers and its Guide D teaching
guide (Curriculum Hub). Choose coins or notes whose values add to a target amount: read each value, choose the biggest
that fits first, keep a running total, stop at the amount. There is more than one right way. Choose by value, not by
the number or the size of the coins. Plain dirham coins (1, 5, 10, 25, 50 dh) and riyal notes (QR 1, 5, 10, 50); no
mixed riyal-and-dirham targets and no exchanging. Test formats practised: "circle all the sets", True / False (Rania
counts coins, not values), find 2 ways, a 2-step word problem with its own working grid (multistep=True).
Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, choices)
from defs._yb36 import tally
from defs._yb18 import labeled
from defs._k_w09 import trk
from defs.g1_count_money_pence import C

M = lambda coins=(), notes=(), price=None: [{"k": "coins", **({"coins": list(coins)} if coins else {}), **({"notes": list(notes)} if notes else {}),
                                             **({"price": price} if price else {})}]


WAYS = fr("Way 1: {S} + {S} + {S} + {S}") + fr("Way 2: {S} + {S} + {S} + {S}")
WAYS_40 = fr("Way 1: {S} + {S} + {S}") + fr("Way 2: {S} + {S} + {S} + {S}")   # as many boxes as the answer has
WAYS_QR10 = fr("Way 1: {S}") + fr("Way 2: {S} + {S}")


def sets(*groups, per=3):
    """lettered coin sets A, B, C side by side."""
    return labeled([C(*g, per=per, k=1.5) for g in groups], gap=50)


WARM4 = [
    calc("6 + 7 =", "13", "Add within 20", "fluency"),
    Wm(wq("Count the money.", C(10, 10, 5)) + big("{B} dh"), "25 dh", "Count the money: 10 dh, 10 dh, 5 dh", "Count money", "last week"),
    Wm(wq("Count the tally marks.", tally(8)) + big("{B}"), "8", "Count the tally marks.", "Tally charts", "last month"),
    Wm(wq("Find half of 8.") + big("{B}"), "4", "Find half of 8.", "Find a half", "last term"),
]

L = dict(
    id="G1_Choose_notes_and_coins", warm_h=30, check_h=46,
    tools=["coins", "partwhole", "numbertrack"],
    grade="Grade 1",
    title="Choose notes and coins",
    ican="I can choose notes and coins to make an amount.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 4",
    prereq=[
        dict(q=wq("Circle the value of this coin.", C(25, k=2.0)) + choices(["25 dh", "5 dh"]), a="25 dh", slide="Circle the value of this coin: 25 dh or 5 dh."),
        dict(q=wq("Count the money.", C(10, 10, 5, 1, per=2, k=2.2)) + big("{B} dh"), a="26 dh", slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh"),
        dict(q=wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), a="20", slide="Count in 5s: 5, 10, 15, ___"),
    ],
    intro=dict(
        vocab=[("coin", "metal money: dirhams (dh)"), ("note", "paper money: riyals (QR)"), ("value", "how much it is worth")],
        svg=C(1000, 500, 25, 10, per=2, k=1.5),
        rule="Read the value of each coin. Choose the biggest that fits. Add as you go. Stop at the amount.",
        stem="I choose ___ because it has a value of ___.",
    ),
    ido=[
        dict(prompt="Circle notes that make QR 15.", svg=C(1000, 500, 500, 100, per=2), work=big("QR 10 + QR {B} = QR 15"),
             a="QR 10 and QR 5", notes="Read each value: QR 10, QR 5, QR 5, QR 1. Biggest first: QR 10. 10 and 5 more make 15. Circle QR 10 and one QR 5."),
        dict(prompt="Circle coins that make 35 dh.", svg=C(25, 10, 10, 5, 1, per=3), work=fr("{B} dh + {B} dh = 35 dh"),
             a="25 dh and 10 dh", notes="Biggest first: 25. Count on: 25, 35. Stop. SAY: “I choose 25 dh and 10 dh because their values make 35 dh.”"),
        dict(prompt="Find 2 ways to make 40 dh.", svg=C(25, 10, 10, 10, 10, 5, per=6, k=2.4), work=WAYS_40,
             a="25 + 10 + 5; 10 + 10 + 10 + 10", notes="Way 1: 25, 35, 40. Way 2: 10, 20, 30, 40. Both are right: there is more than one way."),
    ],
    wedo=[
        dict(prompt="Circle coins that make 30 dh.", svg=C(25, 10, 10, 10, 5, 1, per=2), a="25 + 5, or 10 + 10 + 10"),
        dict(prompt="Circle notes that make QR 20.", svg=C(1000, 1000, 500, 100, per=2), work=big("QR 10 + QR {B} = QR 20"), a="QR 10 and QR 10"),
        dict(prompt="Rania says: “3 coins make 3 dh.” Circle True or False.", svg=C(1, 5, 10), work=TF + fr("The coins make {B} dh."),
             a="False. The values make 1 + 5 + 10 = 16 dh."),
        dict(wide=True, prompt="Circle all the sets that make 60 dh.", svg=sets((50, 10), (25, 25, 10), (10, 10, 10, 10, 10)), a="A and B (C makes 50 dh)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle coins that make 15 dh.", svg=C(10, 5, 5, 1, 25, per=3), a="10 + 5"),
        dict(stars=1, prompt="Circle notes that make QR 6.", svg=C(500, 100, 100, 1000, per=2), work=big("QR {B} + QR {B} = QR 6"), a="QR 5 and QR 1"),
        dict(stars=1, prompt="Circle coins that make 50 dh.", svg=C(25, 25, 10, 5, per=4, k=2.2), a="25 + 25"),
        dict(stars=2, wide=True, prompt="Circle all the sets that make 75 dh.", svg=sets((50, 25), (25, 25, 25), (50, 10, 10)), a="A and B (C makes 70 dh)"),
        dict(stars=2, prompt="Find 2 ways to make 20 dh.", svg=C(10, 10, 5, 5, 5, 5, per=6, k=2.4), work=WAYS_40,
             a="10 + 10; 10 + 5 + 5; 5 + 5 + 5 + 5 (any 2)"),
        dict(stars=2, prompt="Jassim says: “These 3 coins make 3 dh.” Circle True or False.", svg=C(25, 5, 1), work=TF + fr("The coins make {B} dh."),
             a="False. 25 + 5 + 1 = 31 dh."),
        dict(stars=3, prompt="A pen costs 60 dh. Pay with 2 coins. Write the 2 coins.", work=fr("{B} dh and {B} dh"), a="50 dh and 10 dh"),
        dict(stars=3, prompt="Sara has QR 10 and QR 5. Sara needs QR 20. Find the note Sara still needs.", svg=C(1000, 500, per=2),
             work=fr("Sara needs QR {B} more."), a="10 + 5 = 15; 20 − 15 = 5: a QR 5 note", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Circle coins that make 35 dh.", svg=C(25, 10, 5, 5, 1, per=5), a="25 + 10, or 25 + 5 + 5"),
        dict(wide=True, prompt="Find 2 ways to make QR 10.", svg=C(1000, 500, 500, 100, 100, per=5), work=WAYS_QR10,
             a="QR 10; QR 5 + QR 5"),
    ],
)
L["student_intro"] = "In this lesson we will choose notes and coins to make an amount. There is more than one way."
finish_warm(L, WARM4, "Read every box aloud. Give a number track for box 1, real coins for box 2, sticks to make tallies for box 3 and 8 counters to share for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 4 · Choose notes and coins"
L["guide_url"] = "https://drive.google.com/file/d/10Bw-4dnUgNuQI2CL4c9iAZPaLXrLIPq3/view"
L["guide"] = guide(
    one="We choose notes or coins whose values add to an amount, and there are many right ways: “I choose ___ because it has a value of ___.”",
    dnm="choose by value, not by how many coins or how big they look. Biggest first, count on, stop at the amount. Praise every right way.",
    model="Real (plastic) dirham coins and riyal notes sorted by value; circle a group; count on from the biggest.",
    avoid="Insisting on one answer; mixing riyals and dirhams in one amount; exchanging (100 dh = QR 1 comes later).",
    strands=["add within 20 (fluency)", "count money (last week)", "tally charts (last month)", "find a half (last term)"],
    checks=["Knows a 25 dh coin.", "Counts 10, 10, 5, 1: 26 dh.", "Counts in 5s to 20."],
    gate="children must know each coin's value and count a mixed set. Without value, choosing is guessing: sort real coins by value first.",
    vocab=[("coin", "metal money: dirhams (dh)"), ("note", "paper money: riyals (QR)"), ("value", "how much it is worth")],
    words=["“Choose coins to make ___.”", "“Why did you choose those? What is their value?”", "“Biggest first. Count on. Stop.”",
           "“Can you make it a different way?”"],
    routine="Read the amount, read each value, choose the biggest that fits, count on, stop at the amount, say the stem.",
    route=["Recap: count a mixed set of coins.", "Choose notes: QR 15.", "Choose coins: 35 dh, biggest first.", "Find 2 ways to make 40 dh.",
           "Practice: circle a set; circle all the sets.", "Then: Rania counts coins, not values."],
    ido_watch=["<b>Counts coins, not values (3 coins = 3 dh):</b> “Read each value. Add the values.”", "<b>Goes past the amount:</b> “Count on. Stop at 35.”"],
    talk="Partner A names the amount; partner B chooses real coins and says the stem. Then find another way.",
    wedo_watch=["<b>Agrees with Rania:</b> “Read each coin: 1, 5, 10. Add them.”", "<b>Circles only one set:</b> “Circle all. Check each set.”"],
    stuck="Give real coins sorted by value. Forced choice: “10 dh or 1 dh to help make 30?”",
    indep="Real coins and notes on every table. Read each problem aloud. Check every child's first ★ problem within 2 minutes.",
    skip="Protect: choose coins to make an amount and say why. Leave the find-the-mistake items and the word problems until it is secure.",
    exits=["25 + 10 (or 25 + 5 + 5).", "QR 10; QR 5 + QR 5."],
    show="Write “40 dh”. “Mona uses 4 coins. Ali uses 3 coins. Both are right. How?”",
    stems="“I choose ___ because it has a value of ___.” “Another way is ___.” “The coins make ___ dh.”",
    support="Plastic dirham coins and riyal notes, a sorting tray by value, a number track to 100.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: coin, note, value.",
                      point="Each coin or note has a value; we add the values, not the number of coins. Many sets can have the same total value.",
                      ell="Hold up each coin: “This coin has a value of 25 dirhams.” Children echo. Point to the number on it.",
                      student="“I choose 25 dh and 10 dh because they make 35 dh.” Rehearse: choral, partner, on your own.",
                      tier2="Give real coins sorted in a tray by value, biggest on the left.",
                      watch="Children who pick the biggest-looking coin. Response: “Read the number. That is the value.”")

attach(L, {
    "prereq": [
        N("In this problem we read a coin.", "The number on the coin is its value: 25 dh.", ["Read the number.", "Circle 25 dh."],
          "Frame: “This coin has a value of 25 dirhams.”", "Hold a real coin.", "Circling 5 dh. Response: “Read the number on it.”", tools=M([25])),
        N("In this problem we count a mixed set.", "Count on from the biggest: 10, 20, 25, 26.", ["Start with 10.", "Count on: 20, 25, 26."],
          "Frame: “There are 26 dirhams.”", "Touch each coin as you count.", "Writing 4 (counted coins). Response: “Add the values.”", tools=M([10, 10, 5, 1])),
        N("In this problem we count in 5s.", "5, 10, 15, 20.", ["Say the 5s.", "Write 20."], "Choral count in 5s.", "Show 5 fingers each time.",
          "Writing 16. Response: “Jump 5, not 1.”", tools=[{"k": "numbertrack", "from": 0, "to": 25}]),
    ],
    "ido": [
        N("In this problem we choose notes.", "QR 10 is the biggest that fits; QR 10 and QR 5 make QR 15.", ["Read each note.", "Choose QR 10.", "Add QR 5: QR 15."],
          "Frame: “I choose QR 10 and QR 5.”", "Use real notes.", "Choosing QR 5 + QR 5 + QR 1 (QR 11). Response: “Count on. Is it 15?”",
          say="“Biggest first. Count on. Stop.”", tools=M(notes=[10, 5, 5, 1], price="QR 15")),
        N("In this problem we choose coins.", "25 is the biggest that fits; 25 and 10 make 35.", ["Choose 25 dh.", "Count on 10: 35.", "Stop."],
          "Frame: “I choose 25 dh because it has a value of 25.”", "Use real coins.", "Circling 4 coins. Response: “Add the values, not the coins.”",
          tools=M([25, 10, 10, 5, 1], price="35 dh")),
        N("In this problem we find 2 ways.", "Many sets make 40: 25 + 10 + 5, or 10 + 10 + 10 + 10.", ["Way 1: start with 25.", "Way 2: use only 10s.", "Check each makes 40."],
          "Frame: “Another way is ___.”", "Make each way with real coins.", "Thinking only one is right. Response: “Both make 40. Both are right.”",
          student="“Another way is 10, 10, 10, 10.”", tools=M([25, 10, 10, 10, 10, 5], price="40 dh")),
    ],
    "wedo": [
        N("In this problem we choose coins for 30 dh.", "25 + 5 = 30, or 10 + 10 + 10 = 30.", ["Biggest first: 25.", "Count on: 30.", "Or use 10s."],
          "Frame: “I choose ___.”", "Real coins.", "Choosing 25 + 10. Response: “Is that 30? Count on.”", tools=M([25, 10, 10, 10, 5, 1], price="30 dh")),
        N("In this problem we choose notes for QR 20.", "QR 10 + QR 10 = QR 20.", ["Choose QR 10.", "Count on 10: 20."],
          "Frame: “I choose 2 QR 10 notes.”", "Real notes.", "Choosing QR 10 + QR 5 + QR 1. Response: “That is 16.”", tools=M(notes=[10, 10, 5, 1], price="QR 20")),
        N("In this problem we check Rania.", "Rania counted the coins. The values make 1 + 5 + 10 = 16 dh.", ["Read each value.", "Add: 16.", "Circle False."],
          "Frame: “The coins make 16 dh.”", "Real coins: read each one aloud.", "Circling True. Response: “Read each value.”", tools=M([1, 5, 10])),
        N("In this problem we circle all the sets.", "A: 50 + 10 = 60. B: 25 + 25 + 10 = 60. C: 50. So A and B.", ["Count A.", "Count B.", "Count C."],
          "Frame: “___ makes 60 dh.”", "One set at a time; cover the others.", "Circling only A. Response: “Check every set.”", tools=M([50, 10], price="60 dh")),
    ],
    "youdo": [
        N("In this problem we choose coins for 15 dh.", "10 + 5 = 15.", ["Biggest that fits: 10.", "Add 5: 15."], "Frame: “I choose ___.”",
          "Real coins.", "Choosing 25. Response: “Is 25 more than 15?”", tell="“The 25 dh coin is too big.”", tools=M([10, 5, 5, 1, 25], price="15 dh")),
        N("In this problem we choose notes for QR 6.", "QR 5 + QR 1 = QR 6.", ["Choose QR 5.", "Add QR 1: 6."], "Frame: “I choose QR 5 and QR 1.”",
          "Real notes.", "Choosing QR 10. Response: “Too big.”", tell="“Biggest that fits first.”", tools=M(notes=[5, 1, 1, 10], price="QR 6")),
        N("In this problem we choose coins for 50 dh.", "25 + 25 = 50.", ["Choose 25.", "Count on 25: 50."], "Frame: “I choose ___.”",
          "Real coins.", "Choosing all 4 coins (65). Response: “Stop at 50.”", tell="“Stop when you reach 50.”", tools=M([25, 25, 10, 5], price="50 dh")),
        N("In this problem we circle all the sets.", "A: 75. B: 75. C: 70. So A and B.", ["Count each set.", "Circle every set that makes 75."],
          "Frame: “___ makes 75 dh.”", "One set at a time.", "Circling C. Response: “Count again: 50, 60, 70.”",
          tell="“There may be more than 1.”", tools=M([50, 25], price="75 dh")),
        N("In this problem we find 2 ways to make 20 dh.", "10 + 10, 10 + 5 + 5, or 5 + 5 + 5 + 5.", ["Find one way.", "Find a different way."],
          "Frame: “Another way is ___.”", "Real coins.", "Writing the same way twice. Response: “Use different coins.”",
          tell="“2 different ways.”", tools=M([10, 10, 5, 5, 5, 5], price="20 dh")),
        N("In this problem we check Jassim.", "25 + 5 + 1 = 31 dh, not 3.", ["Read each value.", "Add: 31.", "Circle False."],
          "Frame: “The coins make 31 dh.”", "Read each coin aloud.", "Circling True. Response: “Is it the number of coins?”",
          tell="“Add the values, not the coins.”", tools=M([25, 5, 1])),
        N("In this problem we pay with 2 coins.", "50 + 10 = 60.", ["Biggest that fits: 50.", "What makes 60? 10."], "Frame: “I pay with ___ and ___.”",
          "Real coins.", "Choosing 25 + 25 (50). Response: “Is that 60?”", tell="“Only 2 coins.”", reveals="Chooses under a rule. Skip if overloaded.",
          tools=M([50, 25, 10, 5], price="60 dh")),
        N("In this problem we find what is missing.", "Sara has 10 + 5 = 15. 15 and 5 more make 20: a QR 5 note.", ["Count Sara's notes: 15.", "Count on to 20: 5.", "She needs QR 5."],
          "Pre-teach “still need”. Frame: “She needs QR ___ more.”", "Real notes; count on.", "Writing QR 20. Response: “How much does she have already?”",
          tell="“Count what she has first.”", reveals="2-step money problem. Skip if overloaded.", tools=M(notes=[10, 5], price="QR 20")),
    ],
    "exit": [
        N("In this problem we choose coins for 35 dh.", "25 + 10 or 25 + 5 + 5.", ["Biggest first.", "Count on."], "Read the question aloud.",
          "Read aloud; no prompting.", "Choosing by number of coins. Note it.", reveals="Chooses by value to a target."),
        N("In this problem we find 2 ways.", "QR 10; QR 5 + QR 5 (or with QR 1 notes).", ["Find one way.", "Find another."], "Read the question aloud.",
          "Read aloud.", "One way only. Note it.", reveals="Sees more than one way."),
    ],
})


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, exit tools, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _ch(amt, pick, have, unit="dh", notes=False):
    """support: choose `pick` from `have` to make amt."""
    run, s = [], 0
    for v in pick: s += v; run.append(str(s))
    u = (lambda v: f"QR {v}") if notes else (lambda v: f"{v} {unit}")
    return dict(concrete=[f"Put real {'notes' if notes else 'coins'} in a tray, biggest value on the left.", f"Take the biggest that fits: {u(pick[0])}.",
                          f"Add the next and count on: {', '.join(run)}. Stop at {amt}."],
                visual=[f"Draw a number line 0 to {amt}.", f"Jump the value of each {'note' if notes else 'coin'}: {' + '.join(map(str, pick))}."],
                say=f"“I choose {' and '.join(u(v) for v in pick)} because their values make {u(amt) if notes else str(amt) + ' ' + unit}.”",
                tools=M(notes=have, price=f"QR {amt}") + [{"k": "numberline", "from": 0, "to": amt, "step": 1 if amt <= 20 else 5, "jumps": [[s - v, s, f"+{v}"] for v, s in zip(pick, [sum(pick[:i + 1]) for i in range(len(pick))])]}]
                if notes else M(have, price=f"{amt} dh") + [{"k": "numberline", "from": 0, "to": amt, "step": 1 if amt <= 20 else 5,
                                                                 "jumps": [[s - v, s, f"+{v}"] for v, s in zip(pick, [sum(pick[:i + 1]) for i in range(len(pick))])]}])


_sup(L["prereq"][0], concrete=["Hold up a real 25 dh coin.", "Point to the number on it: 25."], visual=["Draw the coin. Write 25 dh in it.", "Draw 25 cubes beside it: same value."],
     say="“The number on the coin is its value.”", tools=M([25]))
_sup(L["prereq"][1], **_ch(26, [10, 10, 5, 1], [10, 10, 5, 1]))
_sup(L["prereq"][2], concrete=["Hold up 1 hand at a time: 5, 10, 15, 20.", "Or 4 towers of 5 cubes."], visual=["Draw a number track 0 to 25.", "Jump 5 each time: 20."],
     say="“Count in 5s: each jump is 5.”", tools=[{"k": "numbertrack", "from": 0, "to": 25, "hide": [20]}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}])
_sup(L["ido"][0], **_ch(15, [10, 5], [10, 5, 5, 1], notes=True))
_sup(L["ido"][1], **_ch(35, [25, 10], [25, 10, 10, 5, 1]))
_sup(L["ido"][2], **_ch(40, [25, 10, 5], [25, 10, 10, 10, 10, 5]) | dict(ideas="Way 2: 10, 20, 30, 40 with four 10 dh coins."))
_sup(L["wedo"][0], **_ch(30, [25, 5], [25, 10, 10, 10, 5, 1]) | dict(ideas="Another way: 10, 20, 30."))
_sup(L["wedo"][1], **_ch(20, [10, 10], [10, 10, 5, 1], notes=True))
_sup(L["wedo"][2], **_ch(16, [10, 5, 1], [1, 5, 10]) | dict(say="“3 coins, but the values make 16 dh, not 3.”"))
_settools(L["wedo"][3], M([50, 10], price="60 dh") + M([25, 25, 10], price="60 dh") + M([10, 10, 10, 10, 10], price="60 dh"))
_sup(L["wedo"][3], concrete=["Make set A, B and C with real coins.", "Count each set on from the biggest.", "A: 50, 60. B: 25, 50, 60. C: 10 ... 50."],
     visual=["Write the total under each set.", "Circle the sets that show 60."], say="“Check every set. More than one can be right.”",
     tools=M([50, 10], price="60 dh") + M([25, 25, 10], price="60 dh") + M([10, 10, 10, 10, 10], price="60 dh"))
_sup(L["youdo"][0], **_ch(15, [10, 5], [10, 5, 5, 1, 25]))
_sup(L["youdo"][1], **_ch(6, [5, 1], [5, 1, 1, 10], notes=True))
_sup(L["youdo"][2], **_ch(50, [25, 25], [25, 25, 10, 5]))
_settools(L["youdo"][3], M([50, 25], price="75 dh") + M([25, 25, 25], price="75 dh") + M([50, 10, 10], price="75 dh"))
_sup(L["youdo"][3], concrete=["Make each set with real coins.", "Count on from the biggest: A 75, B 75, C 70."], visual=["Write the total under each set.", "Circle every set that shows 75."],
     say="“C makes 70, not 75.”", tools=M([50, 25], price="75 dh") + M([25, 25, 25], price="75 dh") + M([50, 10, 10], price="75 dh"))
_sup(L["youdo"][4], **_ch(20, [10, 10], [10, 10, 5, 5, 5, 5]) | dict(ideas="Another way: 10 + 5 + 5, or 5 + 5 + 5 + 5."))
_sup(L["youdo"][5], **_ch(31, [25, 5, 1], [25, 5, 1]) | dict(say="“3 coins, but the values make 31 dh, not 3.”"))
_sup(L["youdo"][6], **_ch(60, [50, 10], [50, 25, 10, 5]))
_sup(L["youdo"][7], concrete=["Give Sara's notes: QR 10 and QR 5. Count: 15.", "Add notes until 20: one QR 5."], visual=["Draw a bar of 20: 15 and ?.", "20 − 15 = 5."],
     say="“Sara has 15. 5 more makes 20.”", tools=M(notes=[10, 5], price="QR 20") + [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [15, "?"], "unit": "QR"}])
_settools(L["exit"][0], M([25, 10, 5, 5, 1], price="35 dh"))
_sup(L["exit"][0], **_ch(35, [25, 10], [25, 10, 5, 5, 1]))
_settools(L["exit"][1], M(notes=[10, 5, 5, 1, 1], price="QR 10"))
_sup(L["exit"][1], **_ch(10, [5, 5], [10, 5, 5, 1, 1], notes=True) | dict(ideas="Another way: the QR 10 note on its own."))

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 7.", steps=["Show 6 on a ten frame.", "Move 4 from the 7 to make 10.", "10 and 3 is 13."], point="Make 10 first: 7 is 4 and 3.",
        ell="Frame: “6 + 7 = ___.”", tier2="Use two ten frames.", watch="Writing 12 or 14. Response: “Fill the frame first.”",
        tools=[{"k": "tenframe", "count": 6, "count2": 7}],
        support=dict(concrete=["Put 6 and 7 counters on two ten frames.", "Move 4 to fill the first frame.", "10 and 3 is 13."], visual=["Draw a number line 0 to 20.", "Jump 4 to 10, then 3 more."],
                     say="“Make 10. 10 and 3 is 13.”", tools=[{"k": "tenframe", "count": 6, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[6, 10, "+4"], [10, 13, "+3"]]}])),
    _gd(intro="In this box we count the money.", steps=["Start with 10 dh.", "Count on: 20, 25.", "Write 25."], point="Count on from the biggest value.",
        ell="Frame: “There are ___ dh.”", tier2="Use real coins.", watch="Writing 3 (coins). Response: “Read each value.”",
        tools=M([10, 10, 5], price="25 dh"),
        support=dict(concrete=["Use coin cards 10, 10, 5.", "Put a rod on each 10 and 5 cubes on the 5.", "Count: 25."], visual=["Jump 10, 10, 5 on a number line."],
                     say="“10, 20, 25.”", tools=M([10, 10, 5], price="25 dh") + [{"k": "numberline", "from": 0, "to": 25, "step": 5, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"]]}])),
    _gd(intro="In this box we count tally marks.", steps=["The gate is 5.", "Count on: 6, 7, 8.", "Write 8."], point="A gate is 5. Count on from 5.",
        ell="Frame: “There are ___ marks.”", tier2="Touch each mark.", watch="Counting the gate as 4. Response: “The line across is the 5th.”",
        tools=[{"k": "tally", "n": 8}],
        support=dict(concrete=["Lay 8 straws: a bundle of 5 and 3 more.", "Count 5, then 6, 7, 8."], visual=["Ring the gate. Write 5.", "Count on the rest."],
                     say="“5, then 6, 7, 8.”", tools=[{"k": "tally", "n": 8}, {"k": "counters", "n": 8, "rows": 5}])),
    _gd(intro="In this box we find half of 8.", steps=["Share 8 counters into 2 equal groups.", "Count one group: 4.", "Write 4."], point="Half is 1 of 2 equal groups.",
        ell="Frame: “Half of 8 is ___.”", tier2="Share real counters.", watch="Writing 16 (double). Response: “Half means 2 equal groups.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}],
        support=dict(concrete=["Share 8 counters onto 2 plates, one at a time.", "Count one plate: 4."], visual=["Draw 8 dots. Draw a line down the middle.", "Count one side: 4."],
                     say="“8 shared into 2 equal groups is 4 each.”", tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "counters", "n": 8, "rows": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 6, 'count2': 7}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'coins': [10, 10, 5], 'price': '25 dh'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tally', 'n': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['25 dh', '5 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'coins': [25]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['25 dh', '26 dh', '27 dh'], answer='26 dh', correct_when='Points to or taps 26 dh: 26 dh', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numbertrack', 'from': 0, 'to': 25}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4', 'QR 5', 'QR 6'], answer='QR 5', correct_when='Points to or taps QR 5: QR 10 and QR 5', tool={'k': 'coins', 'notes': [10, 5, 5, 1], 'price': 'QR 15'}),
        dict(mode='build', prompt='Put coins that make 35 dh together.', correct_when='Builds it: 25 dh and 10 dh', tool={'k': 'coins', 'coins': [25, 10, 10, 5, 1]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Way 1: ___ + ___ + ___, Way 2: ___ + ___ + ___ + ___', correct_when='Says 25 + 10 + 5; 10 + 10 + 10 + 10 (or holds up the cards): 25 + 10 + 5; 10 + 10 + 10 + 10', tool={'k': 'coins', 'coins': [25, 10, 10, 10, 10, 5], 'price': '40 dh'}),
    ],
    "wedo": [
        dict(mode='build', prompt='Put coins that make 30 dh together.', correct_when='Builds it: 25 + 5, or 10 + 10 + 10', tool={'k': 'coins', 'coins': [25, 10, 10, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 9', 'QR 10', 'QR 11'], answer='QR 10', correct_when='Points to or taps QR 10: QR 10 and QR 10', tool={'k': 'coins', 'notes': [10, 10, 5, 1], 'price': 'QR 20'}),
        dict(mode='hold_up', card='word', prompt='Rania says 3 coins (1 dh, 5 dh, 10 dh) make 3 dh: show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The values make 1 + 5 + 10 = 16 dh.', tool={'k': 'coins', 'coins': [1, 5, 10]}),
        dict(mode='point', prompt='Point to all the sets that make 60 dh.', correct_when='Points to A and B (C makes 50 dh)', tool={'k': 'coins', 'coins': [50, 10], 'price': '60 dh'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put coins that make 15 dh together.', correct_when='Builds it: 10 + 5', tool={'k': 'coins', 'coins': [10, 5, 5, 1, 25]}),
        dict(mode='build', prompt='Put notes that make QR 6 together.', correct_when='Builds it: QR 5 and QR 1', tool={'k': 'coins', 'notes': [5, 1, 1, 10], 'grade': 3}),
        dict(mode='build', prompt='Put coins that make 50 dh together.', correct_when='Builds it: 25 + 25', tool={'k': 'coins', 'coins': [25, 25, 10, 5]}),
        dict(mode='point', prompt='Point to all the sets that make 75 dh.', correct_when='Points to A and B (C makes 70 dh)', tool={'k': 'coins', 'coins': [50, 25], 'price': '75 dh'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Way 1: ___ + ___ + ___ + ___, Way 2: ___ + ___ + ___ + ___', correct_when='Says 10 + 10; 10 + 5 + 5; 5 + 5 + 5 + 5 (any 2) (or holds up the cards): 10 + 10; 10 + 5 + 5; 5 + 5 + 5 + 5 ...', tool={'k': 'coins', 'coins': [10, 10, 5, 5, 5, 5], 'price': '20 dh'}),
        dict(mode='hold_up', card='word', prompt='Jassim says 3 coins (25 dh, 5 dh, 1 dh) make 3 dh: show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 25 + 5 + 1 = 31 dh.', tool={'k': 'coins', 'coins': [25, 5, 1]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ dh and ... dh.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '50 dh and ___ dh.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 50 and 10 (or holds up the cards): 50 dh and 10 dh', tool={'k': 'coins', 'coins': [50, 25, 10, 5], 'price': '60 dh'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Sara needs QR ___ more.', correct_when='Says 10 + 5 = 15; 20 − 15 = 5: a QR 5 note (or holds up the cards): 10 + 5 = 15; 20 − 15 = 5: a QR 5 note', tool={'k': 'coins', 'notes': [10, 5], 'price': 'QR 20'}),
    ],
    "exit": [
        dict(mode='build', prompt='Put coins that make 35 dh together.', correct_when='Builds it: 25 + 10, or 25 + 5 + 5', tool={'k': 'coins', 'coins': [25, 10, 5, 5, 1]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Way 1: ___ + ___ + ___ + ___, Way 2: ___ + ___ + ___ + ___', correct_when='Says 10, 5 and 5 (or holds up the cards): QR 10; QR 5 + QR 5', tool={'k': 'coins', 'notes': [10, 5, 5, 1, 1], 'price': 'QR 10'}),
    ],
})
