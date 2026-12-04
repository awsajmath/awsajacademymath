"""G1 · Divide by 5 (support block; WRM Year 2 content, W33).
Sources: WRM Y2 Spring Block 2 (Multiplication and division) Step 16 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Divide by 5 two ways: groups OF 5 (how many groups?) and
sharing INTO 5 equal groups (how many in each?). Link to the 5 times-table: “4 × 5 = 20, so 20 ÷ 5 = 4,” and count the
jumps of 5 on a number line. Pictures are our own: plates of counters, arrays, hands, plain 5 dh coins (Qatari money).
No remainders. Test formats practised: multiple choice (a, b, c), circle all the true equations, True / False with
"Explain", a 2-step problem with its own working grid (multistep=True). Year build yb65."""
from defs._yb65 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc
from defs._g2_mult import groups
from defs._yb26 import arr, hands, nline, coins_row
from defs.g1_recognise_equal_groups import grp
from defs._yb02 import share_start
from defs._k_w09 import trk

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
NL = lambda n: {"k": "numberline", "from": 0, "to": 5 * n, "step": 5, "labels": "all", "jumps": [[5 * i, 5 * i + 5, "+5"] for i in range(n)]}
ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC5 = {"k": "multchart", "col": 5, "upTo": 12}
G5 = lambda n: nc(groups(n, 5, r=13, per_row=4))

WARM4 = [
    calc("10 − 3 =", "7", "Subtraction facts", "fluency"),
    calc("12 ÷ 2 =", "6", "Divide by 2", "last week"),
    Wm(wq("Count the money.", coins_row(3, 10), "{B} dirhams"), "30 dirhams", "Count the coins: 10 dh, 10 dh, 10 dh.", "Money", "last month"),
    Wm(wq("Count in 10s. What comes next?", trk([40, 50, 60, None], cell=70, h=60, fs=30)), "70", "40, 50, 60, ___", "Count in 10s", "last term"),
]

L = dict(
    id="G1_Divide_by_5", warm_h=30, check_h=46,
    tools=["equalgroups", "numberline", "array", "multchart"],
    grade="Grade 1",
    title="Divide by 5",
    ican="I can divide by 5. I use the 5 times-table.",
    ccss="3.OA.A.2, 3.OA.C.7",
    wrm="WRM Year 2 · Spring Block 2 · Step 16",
    prereq=[
        dict(q=wq("Count in 5s. Write the missing number.", trk([5, 10, 15, None, 25], cell=70, h=60, fs=30)), a="20", slide="5, 10, 15, ___, 25"),
        calc("4 × 5 =", "20", "5 times-table", "check"),
        dict(q=wq("How many groups of 5?", G5(3), "{B} groups"), a="3", slide="How many groups of 5?"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups"), ("groups of 5", "5 in each group"), ("equal", "the same")],
        svg=G5(4),
        rule="20 in groups of 5 makes 4 groups. 4 × 5 = 20, so 20 ÷ 5 = 4.",
        stem="___ × 5 = ___, so ___ ÷ 5 = ___.",
    ),
    ido=[
        dict(prompt="Make groups of 5. Find the groups.", svg=G5(3), work=big("15 ÷ 5 = {B}"), a="3",
             notes="Groups OF 5: count the groups. 1, 2, 3 groups. 3 × 5 = 15, so 15 ÷ 5 = 3."),
        dict(prompt="Share 10 into 5 equal groups. Find how many in each.", svg=nc(share_start(10, 5, r=14, per_row=5)), work=big("10 ÷ 5 = {B}"), a="2",
             notes="INTO 5 groups: deal 1 to each plate, then again. 2 on each plate. 10 ÷ 5 = 2."),
        dict(wide=True, prompt="Count in 5s from 0 to 30. Count the jumps.", svg=nline(5, 6, unit=70, fs=24), work=big("30 ÷ 5 = {B}"), a="6",
             notes="Jump 5 each time: 5, 10, 15, 20, 25, 30. 6 jumps of 5 make 30. 30 ÷ 5 = 6."),
    ],
    wedo=[
        dict(prompt="25 dirhams in 5 dh coins. Find the coins.", svg=coins_row(5, 5, r=34), work=big("25 ÷ 5 = {B}"), a="5"),
        dict(prompt="Complete the facts.", svg=nc(arr(4, 5, r=16, gap=44)), work=big("4 × 5 = {B}") + big("20 ÷ 5 = {B}"), a="20 · 4"),
        dict(prompt="Tiny says: “35 ÷ 5 = 6.” Circle True or False. Explain.", work=TF + big("{B} × 5 = 35"), a="False. It is 7."),
    ],
    youdo=[
        dict(stars=1, prompt="Make groups of 5. Find the groups.", svg=G5(2), work=big("10 ÷ 5 = {B}"), a="2"),
        dict(stars=1, prompt="Each hand has 5 fingers. Count the hands.", svg=nc(hands(6, s=40)), work=big("30 ÷ 5 = {B}"), a="6"),
        dict(stars=1, prompt="Divide.", work=big("45 ÷ 5 = {B}"), a="9", calc=True),
        dict(stars=2, prompt="5 children share 50 dirhams equally. Find how much each child gets.", work=fr("Each child gets {B} dirhams."), a="10 dirhams"),
        dict(stars=2, prompt="Complete.", work=big("6 × 5 = {B}") + big("30 ÷ 5 = {B}"), a="30 · 6"),
        dict(stars=2, prompt="Which fact helps with 35 ÷ 5? Circle it.", work=mc(["7 × 5 = 35", "35 + 5 = 40", "35 − 5 = 30"]), a="a) 7 × 5 = 35"),
        dict(stars=3, prompt="5 children share 25 stickers equally. Then each child gives 2 stickers away. How many does each child have now?",
             work=fr("{B} stickers"), a="3 stickers", multistep=True),
        dict(stars=3, prompt="Circle all the true facts.", work=choices(["20 ÷ 5 = 4", "15 ÷ 5 = 5", "50 ÷ 5 = 10", "40 ÷ 5 = 9"]),
             a="20 ÷ 5 = 4 and 50 ÷ 5 = 10"),
    ],
    exit=[
        dict(wide=True, prompt="20 birds. Put them in groups of 5. Find the groups.", work=big("20 ÷ 5 = {B}"), a="4"),
        dict(wide=True, prompt="40 pencils are shared between 5 children. Find how many each child gets.", work=big("40 ÷ 5 = {B}"), a="8"),
    ],
)
L["student_intro"] = "In this lesson we will divide by 5. We make groups of 5 or share into 5 equal groups."
finish_warm(L, WARM4, "Count back on fingers for box 1; share 12 cubes onto 2 plates for box 2; touch each coin for box 3; use a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 16 · Divide by 5"
L["guide_url"] = "https://drive.google.com/file/d/1YL77z0ORC8NPqEPXUSxFZ0t4Xse24Rfa/view"
L["guide"] = guide(
    one="Dividing by 5 finds how many groups of 5, or how many in each of 5 equal groups, and the 5 times-table gives the answer: “___ × 5 = ___, so ___ ÷ 5 = ___.”",
    dnm="name the action every time: groups OF 5 (count the groups) or INTO 5 groups (count 1 group). Check by counting the jumps of 5.",
    model="Counters in groups of 5 and plates for sharing; then a number line in jumps of 5; then an array.",
    avoid="Remainders; short division; adding all the parts when only 1 group is asked for.",
    strands=["subtraction facts (fluency)", "divide by 2 (last week)", "money (last month)", "count in 10s (last term)"],
    checks=["5, 10, 15, 20, 25.", "4 × 5 = 20.", "3 groups of 5."],
    gate="if children cannot count in 5s to 50, stay there. Point along a 5s number line together.",
    vocab=[("divide", "split into equal groups"), ("groups of 5", "5 in each group"), ("equal", "the same")],
    words=["“Groups OF 5, or INTO 5 groups?”", "“How many groups? How many in each?”", "“Which 5 times-table fact helps?”", "“How do you know?”"],
    routine="Read: grouping or sharing? Model it with counters, say the times-table fact, write the division, check on a number line.",
    route=["Count in 5s and say 5 times-table facts.", "Read the problem: grouping or sharing?", "Make groups of 5, or share into 5 groups.",
           "Link to the fact: “4 × 5 = 20, so 20 ÷ 5 = 4.”", "Count the jumps of 5 on a number line.", "Then arrays and word problems."],
    ido_watch=["<b>Counts all the counters (15):</b> “How many GROUPS?”", "<b>Mixes grouping and sharing:</b> “Groups OF 5, or INTO 5 groups? Act it out.”"],
    talk="Partner A says a 5 times-table fact. Partner B says the division that goes with it.",
    wedo_watch=["<b>Counts dirhams, not coins:</b> “How many coins?”", "<b>Agrees with Tiny:</b> “Count in 5s to 35. How many jumps?”"],
    stuck="Give 5 plates and cubes. Act out the problem. Then say the 5 times-table fact.",
    indep="Check every child's first ★ problem within 2 minutes. Counters and a 5s number line on every table. Read each problem aloud.",
    skip="Protect: grouping in 5s with counters and the matching fact. Leave the 2-step sticker problem (★★★) until the facts are secure.",
    exits=["20 ÷ 5 = 4 (groups of 5).", "40 ÷ 5 = 8 (shared into 5)."],
    show="Show 55 ÷ 5 = 10. “Tiny says this. Count in 5s: is it right?” (11 jumps: 11.)",
    stems="“___ × 5 = ___, so ___ ÷ 5 = ___.” “There are ___ groups of 5.” “Each group has ___.”",
    support="Counters, paper plates, 5 dh coins, a 5s number line, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, groups of 5 and equal.",
                      point="20 counters make 4 groups of 5. We know 4 × 5 = 20, so dividing 20 by 5 gives 4: division undoes the times-table.",
                      ell="Show 1 hand: “5 fingers, 1 group of 5.” Students echo “groups of 5”. Gesture splitting for “divide”.",
                      student="“4 × 5 = 20, so 20 ÷ 5 = 4.” Choral, partner, alone.",
                      tier2="Move real counters into groups of 5 and count the groups.",
                      watch="Children who give the total. Response: “How many groups?”")

attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "15 and 5 more is 20.", ["Say 5, 10, 15.", "Next: 20."], "Frame: “5, 10, 15, 20, 25.”",
          "Count fingers of hands.", "Writing 16. Response: “We jump 5 each time.”", tools=[NL(5)]),
        N("In this problem we multiply by 5.", "4 groups of 5: 20.", ["Count in 5s 4 times.", "20."], "Frame: “4 × 5 = 20.”",
          "4 hands of fingers.", "Writing 9. Response: “× means groups of.”", tools=[MC5]),
        N("In this problem we count groups.", "Each plate has 5. There are 3 plates.", ["Count the plates.", "3 groups."], "Frame: “There are 3 groups of 5.”",
          "Touch each plate.", "Writing 15. Response: “How many plates?”", tools=[EG(3, 5)]),
    ],
    "ido": [
        N("In this problem we make groups of 5.", "15 makes 3 groups of 5. 3 × 5 = 15, so 15 ÷ 5 = 3.", ["Make groups of 5.", "Count the groups: 3.", "15 ÷ 5 = 3."],
          "Frame: “3 × 5 = 15, so 15 ÷ 5 = 3.”", "Move counters into 5s.", "Writing 15. Response: “Count the groups.”",
          say="“Groups OF 5: how many groups?”", tools=[EG(3, 5)]),
        N("In this problem we share into 5 groups.", "Deal 10 counters onto 5 plates: 2 each. 10 ÷ 5 = 2.", ["Deal 1 to each plate.", "Again.", "2 on each."],
          "Frame: “10 shared into 5 groups is 2 each.”", "Real plates and counters.", "Writing 5. Response: “How many on 1 plate?”",
          tools=[{"k": "barmodel", "mode": "share", "total": 10, "groups": 5, "each": "?"}]),
        N("In this problem we count jumps of 5.", "0, 5, 10, 15, 20, 25, 30: 6 jumps of 5 make 30, so 30 ÷ 5 = 6.", ["Start at 0.", "Jump 5 each time to 30.", "Count the jumps: 6."],
          "Frame: “6 jumps of 5 make 30.”", "Hop a finger on the line.", "Writing 5. Response: “Count the jumps, not the numbers.”", tools=[NL(6)]),
    ],
    "wedo": [
        N("In this problem we count 5 dh coins.", "25 dirhams is 5 coins of 5 dh. 25 ÷ 5 = 5.", ["Count in 5s: 5, 10, 15, 20, 25.", "5 coins."],
          "Frame: “5 × 5 = 25, so 25 ÷ 5 = 5.”", "Real or paper 5 dh coins.", "Writing 25. Response: “How many coins?”",
          tools=[{"k": "coins", "coins": [5, 5, 5, 5, 5]}]),
        N("In this problem we use an array.", "4 rows of 5 is 20. So 20 ÷ 5 = 4.", ["Count the rows: 4.", "4 × 5 = 20.", "20 ÷ 5 = 4."],
          "Frame: “4 × 5 = 20, so 20 ÷ 5 = 4.”", "Cover all but 1 row.", "Writing 5 for 20 ÷ 5. Response: “How many rows of 5?”", tools=[ARR(4, 5)]),
        N("In this problem we check Tiny.", "Count in 5s to 35: 7 jumps. 35 ÷ 5 = 7, not 6.", ["Count in 5s to 35.", "7 jumps.", "Circle False."],
          "Frame: “7 × 5 = 35, so 35 ÷ 5 = 7.”", "5s number line.", "Circling True. Response: “6 × 5 is 30.”", tools=[NL(7)]),
    ],
    "youdo": [
        N("In this problem we count groups.", "10 makes 2 groups of 5.", ["Count the groups: 2."], "Frame: “10 ÷ 5 = 2.”", "Counters.",
          "Writing 10. Response: “Count groups.”", tell="“Count the groups, not the counters.”", tools=[EG(2, 5)]),
        N("In this problem we count hands.", "Each hand is 5 fingers. 6 hands make 30, so 30 ÷ 5 = 6.", ["Count in 5s: 30.", "Count the hands: 6."],
          "Frame: “6 × 5 = 30, so 30 ÷ 5 = 6.”", "Count real hands.", "Writing 30. Response: “How many hands?”", tell="“1 hand is 1 group of 5.”", tools=[EG(6, 5), NL(6)]),
        N("In this problem we divide.", "9 × 5 = 45, so 45 ÷ 5 = 9.", ["Count in 5s to 45.", "9 jumps."], "Frame: “9 × 5 = 45.”", "5s number line.",
          "Writing 8. Response: “Count the jumps again.”", tell="“Use a 5 times-table fact.”", tools=[NL(9)]),
        N("In this problem we share money.", "50 shared into 5 equal groups: 10 each.", ["Share into 5 groups.", "10 × 5 = 50.", "10 dirhams each."],
          "Frame: “Each child gets 10 dirhams.”", "Share 10 dh coins onto 5 plates.", "Writing 5. Response: “How much for 1 child?”",
          tell="“INTO 5 groups: find 1 group.”", tools=[{"k": "barmodel", "mode": "share", "total": 50, "groups": 5, "each": "?", "unit": "dh"}]),
        N("In this problem we use a fact family.", "6 × 5 = 30, so 30 ÷ 5 = 6.", ["6 × 5 = 30.", "30 ÷ 5 = 6."], "Frame: “6 × 5 = 30, so 30 ÷ 5 = 6.”",
          "Multiplication chart: the 5 column.", "Writing 5 for 30 ÷ 5. Response: “Use the fact above.”", tell="“The numbers are the same.”", tools=[MC5]),
        N("In this problem we choose a helpful fact.", "7 × 5 = 35 uses the same 3 numbers, so 35 ÷ 5 = 7.", ["Find the fact with 5 and 35.", "Circle a)."],
          "Frame: “7 × 5 = 35 helps.”", "Read each fact aloud.", "Circling c). Response: “Division links to ×.”", tell="“Look for × 5.”", tools=[MC5, NL(7)]),
        N("In this problem there are 2 steps.", "25 ÷ 5 = 5 each. Each gives 2 away: 5 − 2 = 3.", ["Share: 25 ÷ 5 = 5.", "Take away 2: 3."],
          "Frame: “Each has 5. Then 5 − 2 = 3.”", "Act it out with 5 plates.", "Writing 23 (25 − 2). Response: “Share first.”",
          tell="“Step 1: share. Step 2: give away.”", reveals="2-step problem. Skip if overloaded.", tools=[EG(5, 5)]),
        N("In this problem we check the facts.", "4 × 5 = 20 and 10 × 5 = 50 are true. 15 ÷ 5 = 3. 40 ÷ 5 = 8.", ["Check each with × 5.", "Circle the true ones."],
          "Frame: “4 × 5 = 20, so it is true.”", "5s number line.", "Circling only 1. Response: “There may be more than 1.”",
          tell="“Check every fact.”", reveals="True/false equations.", tools=[MC5]),
    ],
    "exit": [
        N("In this problem we make groups of 5.", "20 in 5s: 4 groups.", ["Count in 5s to 20.", "4."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5. Note it.", reveals="Grouping into 5s.", tools=[EG(4, 5), NL(4)]),
        N("In this problem we share into 5 groups.", "40 shared by 5: 8 each.", ["8 × 5 = 40.", "8."], "Read the question aloud.", "Read aloud.",
          "Writing 5. Note it.", reveals="Sharing into 5 groups.", tools=[{"k": "barmodel", "mode": "share", "total": 40, "groups": 5, "each": "?"}]),
    ],
})

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def GRP(t):
    """groups OF 5: make groups of 5 counters, count the groups."""
    n = t // 5
    return S([f"Count out {t} counters.", "Put them on plates, 5 on each plate.", f"Count the plates: {n}."],
             [f"Draw a number line 0 to {t}.", f"Draw jumps of 5 to {t}.", f"Count the jumps: {n}."],
             f"“{t} makes {n} groups of 5. {n} × 5 = {t}, so {t} ÷ 5 = {n}.”", [EG(n, 5), NL(n)])


def SHR(t, unit="counters"):
    """sharing INTO 5 groups: deal one at a time, count one group."""
    n = t // 5
    return S([f"Take {t} {unit} and 5 plates.", "Deal 1 to each plate, again and again.", f"Count 1 plate: {n}."],
             ["Draw a bar in 5 equal parts.", f"Write {t} over the whole bar.", f"Each part is {n}: {n} × 5 = {t}."],
             f"“{t} shared into 5 equal groups is {n} in each group.”", [{"k": "barmodel", "mode": "share", "total": t, "groups": 5, "each": "?"}, EG(5, n)])


SUP = {
    "prereq": [
        S(["Hold up hands: 5 fingers each.", "Count the hands in 5s: 5, 10, 15, 20, 25."], ["Point to 5, 10, 15 on a 5s number line.", "Jump 5 more: 20."],
          "“Each jump is 5 more.”", [NL(5), {"k": "hundred", "multiples": 5}]),
        S(["Make 4 towers of 5 cubes.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 rows of 5 dots.", "Count each row in 5s."], "“4 groups of 5 is 20.”", [ARR(4, 5), EG(4, 5)]),
        S(["Put 15 counters on 3 plates, 5 each.", "Touch each plate: 1, 2, 3."], ["Circle each group of 5 in the picture.", "Count the circles."], "“Each plate is 1 group of 5.”", [EG(3, 5)]),
    ],
    "ido": [GRP(15), SHR(10), GRP(30)],
    "wedo": [
        S(["Take 25 dirhams in 5 dh coins.", "Count in 5s as you touch each coin: 5, 10, 15, 20, 25.", "Count the coins: 5."],
          ["Draw 5 circles. Write 5 dh in each.", "Count in 5s to 25."], "“Each coin is 5 dh. 5 coins make 25 dirhams.”", [{"k": "coins", "coins": [5, 5, 5, 5, 5]}, NL(5)]),
        S(["Build 4 rows of 5 cubes.", "Count all: 20.", "Count the rows: 4."], ["Draw a 4 by 5 array.", "Ring each row of 5."], "“4 rows of 5 is 20, so 20 split into rows of 5 is 4 rows.”", [ARR(4, 5)]),
        S(["Make groups of 5 counters until you have 35.", "Count the groups: 7, not 6."], ["Draw jumps of 5 on a number line to 35.", "Count the jumps: 7."],
          "“6 jumps of 5 only reach 30. We need 1 more jump.”", [NL(7), EG(7, 5)]),
    ],
    "youdo": [
        GRP(10),
        S(["Ask 6 children to hold up 1 hand each.", "Count the fingers in 5s to 30.", "Count the hands: 6."], ["Draw 6 hands as 6 circles with 5 inside.", "Count in 5s."],
          "“Each hand is 1 group of 5. 6 hands are 30 fingers.”", [EG(6, 5), NL(6)]),
        GRP(45),
        SHR(50, "dirhams in 10 dh coins"),
        S(["Make 6 towers of 5 cubes: 30.", "Now count how many towers make 30: 6."], ["Draw 6 rows of 5 dots.", "Write 6 × 5 = 30 and 30 ÷ 5 = 6 under it."],
          "“The same 3 numbers make both facts.”", [ARR(6, 5), MC5]),
        S(["Make 7 groups of 5 counters.", "Count all: 35.", "Read each fact: which one has 5 and 35?"], ["Draw 7 jumps of 5 to 35.", "Ring the fact 7 × 5 = 35."],
          "“7 groups of 5 make 35, so 35 split into 5s is 7.”", [MC5, NL(7)]),
        S(["Share 25 stickers (or cubes) onto 5 plates: 5 each.", "Take 2 off 1 plate.", "Count what is left: 3."],
          ["Draw a bar of 25 in 5 parts: 5 in each.", "Cross out 2 from one part: 3 left."], "“First share, then take away from 1 child.”",
          [{"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": "?"}, EG(5, 5)]),
        S(["Make each fact with counters in groups of 5.", "20: 4 groups (true). 50: 10 groups (true).", "15: 3 groups, not 5. 40: 8 groups, not 9."],
          ["Count the jumps of 5 on a number line for each fact.", "Tick the true ones."], "“Count the groups of 5. Does it match?”", [NL(10), MC5]),
    ],
    "exit": [GRP(20), SHR(40, "pencils")],
}
for sec, cards in SUP.items():
    assert len(cards) == len(L[sec]), sec
    for p, c in zip(L[sec], cards): p["guide"] = p.get("guide", "") + c

L["warm4_guides"] = [
    _gd(intro="In this box we take 3 from 10.", steps=["Start at 10.", "Count back 3: 9, 8, 7.", "Write 7."], point="Taking away 3 from 10 leaves 7, because 7 and 3 make 10.",
        ell="Frame: “10 − 3 = 7.”", tier2="Show 10 fingers; fold down 3.", watch="Writing 8 (counting 10 as a jump). Response: “Say the numbers you jump to.”",
        tools=[{"k": "tenframe", "count": 10}],
        support=dict(concrete=["Fill a ten frame with 10 counters.", "Take away 3.", "Count what is left: 7."], visual=["Draw 10 dots. Cross out 3.", "Count the rest."],
                     say="“7 and 3 make 10, so 10 take away 3 is 7.”", tools=[{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 7, "−3"]]}])),
    _gd(intro="In this box we halve 12.", steps=["Share 12 onto 2 plates.", "1 each, again and again.", "6 on each plate."], point="12 shared into 2 equal groups is 6, because 6 + 6 = 12.",
        ell="Frame: “12 ÷ 2 = 6.”", tier2="Give 12 cubes and 2 plates.", watch="Writing 10 (taking 2 away). Response: “Share into 2 equal groups.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}],
        support=dict(concrete=["Take 12 cubes and 2 plates.", "Deal 1 to each plate until none are left.", "Count 1 plate: 6."],
                     visual=["Draw 2 circles.", "Draw dots in turn until 12 are drawn.", "Count 1 circle."], say="“Double 6 is 12, so half of 12 is 6.”",
                     tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "tenframe", "count": 6, "count2": 6}])),
    _gd(intro="In this box we count 10 dh coins.", steps=["Touch each coin.", "Count in 10s: 10, 20, 30.", "Write 30."], point="Each coin is worth 10, so we count in 10s, not in 1s.",
        ell="Frame: “I have 30 dirhams.”", tier2="Give real or paper 10 dh coins.", watch="Writing 3 (the number of coins). Response: “How much is each coin worth?”",
        tools=[{"k": "coins", "coins": [10, 10, 10]}],
        support=dict(concrete=["Take 3 paper 10 dh coins.", "Touch and count in 10s: 10, 20, 30."], visual=["Draw a number line 0 to 30.", "Jump 10 for each coin."],
                     say="“1 coin is 10 dirhams. 3 coins are 30 dirhams.”", tools=[{"k": "coins", "coins": [10, 10, 10]}, {"k": "numberline", "from": 0, "to": 30, "step": 10}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 40, 50, 60.", "10 more is 70."], point="Counting in 10s adds 1 ten each time: 6 tens, then 7 tens.",
        ell="Count aloud with a clap on each number.", tier2="Lay down ten rods: 4, 5, 6, 7 rods.", watch="Writing 61. Response: “We count in 10s.”",
        tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        support=dict(concrete=["Lay down 6 ten rods: 60.", "Add 1 more rod.", "Count the rods in 10s: 70."], visual=["On a 100 square, point down the 10s column.", "60, then 70."],
                     say="“1 more ten makes 7 tens: 70.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Division is Grade 3 (3.OA.A.2, 3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 3 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dirhams', tool={'k': 'coins', 'coins': [10, 10, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 ÷ 5 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show how many in each on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 5, 'each': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 25 ÷ 5 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '4 × 5 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 ÷ 5 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 20 and 4 (or holds up the cards): 20 · 4', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It is 7.', tool={'k': 'numberline', 'from': 0, 'to': 35, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 ÷ 5 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 45 ÷ 5 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 45, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5']]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['9 dh', '10 dh', '11 dh'], answer='10 dh', correct_when='Points to or taps 10 dh: 10 dirhams', tool={'k': 'barmodel', 'mode': 'share', 'total': 50, 'groups': 5, 'each': '?', 'unit': 'dh'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 × 5 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '30 ÷ 5 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 30 and 6 (or holds up the cards): 30 · 6', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['7 × 5 = 35', '35 + 5 = 40', '35 − 5 = 30'], answer='7 × 5 = 35', correct_when='Points to or taps 7 × 5 = 35: a) 7 × 5 = 35', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 stickers', tool={'k': 'equalgroups', 'groups': 5, 'each': 5, 'total': 25}),
        dict(mode='point', prompt='Point to all the true facts.', correct_when='Points to 20 ÷ 5 = 4 and 50 ÷ 5 = 10', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 20 ÷ 5 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show how many each child gets on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barmodel', 'mode': 'share', 'total': 40, 'groups': 5, 'each': '?'}),
    ],
})
