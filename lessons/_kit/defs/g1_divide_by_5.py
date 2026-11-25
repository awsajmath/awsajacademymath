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
        dict(prompt="Share 10 into 5 equal groups. Find how many in each.", svg=nc(grp([2, 2, 2, 2, 2])), work=big("10 ÷ 5 = {B}"), a="2",
             notes="INTO 5 groups: deal 1 to each plate, then again. 2 on each plate. 10 ÷ 5 = 2."),
        dict(wide=True, prompt="Count in 5s from 0 to 30. Count the jumps.", svg=nline(5, 6, unit=70, fs=24), work=big("30 ÷ 5 = {B}"), a="6",
             notes="Jump 5 each time: 5, 10, 15, 20, 25, 30. 6 jumps of 5 make 30. 30 ÷ 5 = 6."),
    ],
    wedo=[
        dict(prompt="25 dirhams in 5 dh coins. Find the coins.", svg=coins_row(5, 5, r=34), work=big("25 ÷ 5 = {B}"), a="5"),
        dict(prompt="Complete the facts.", svg=nc(arr(4, 5, r=16, gap=44)), work=big("4 × 5 = {B}") + big("20 ÷ 5 = {B}"), a="20 · 4"),
        dict(prompt="Tiny says: “35 ÷ 5 = 6.” Circle True or False. Explain.", work=TF + big("{B} × 5 = 35"), a="False. 7 × 5 = 35, so 35 ÷ 5 = 7."),
    ],
    youdo=[
        dict(stars=1, prompt="Make groups of 5. Find the groups.", svg=G5(2), work=big("10 ÷ 5 = {B}"), a="2"),
        dict(stars=1, prompt="Each hand has 5 fingers. Count the hands.", svg=nc(hands(6, s=40)), work=big("30 ÷ 5 = {B}"), a="6"),
        dict(stars=1, prompt="Divide.", work=big("45 ÷ 5 = {B}"), a="9", calc=True),
        dict(stars=2, prompt="5 children share 50 dirhams equally. Find how much each child gets.", work=fr("Each child gets {B} dirhams."), a="10 dirhams (50 ÷ 5)"),
        dict(stars=2, prompt="Complete.", work=big("6 × 5 = {B}") + big("30 ÷ 5 = {B}"), a="30 · 6"),
        dict(stars=2, prompt="Which fact helps with 35 ÷ 5? Circle it.", work=mc(["7 × 5 = 35", "35 + 5 = 40", "35 − 5 = 30"]), a="a) 7 × 5 = 35"),
        dict(stars=3, prompt="5 children share 25 stickers equally. Then each child gives 2 stickers away. How many does each child have now?",
             work=fr("{B} stickers"), a="3 stickers (25 ÷ 5 = 5; 5 − 2 = 3)", multistep=True),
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
    show="Show 35 ÷ 5 = 6. “Tiny says this. Count in 5s: is it right?” (7 jumps: 7.)",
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
          "Frame: “6 × 5 = 30, so 30 ÷ 5 = 6.”", "Count real hands.", "Writing 30. Response: “How many hands?”", tell="“1 hand is 1 group of 5.”"),
        N("In this problem we divide.", "9 × 5 = 45, so 45 ÷ 5 = 9.", ["Count in 5s to 45.", "9 jumps."], "Frame: “9 × 5 = 45.”", "5s number line.",
          "Writing 8. Response: “Count the jumps again.”", tell="“Use a 5 times-table fact.”", tools=[NL(9)]),
        N("In this problem we share money.", "50 shared into 5 equal groups: 10 each.", ["Share into 5 groups.", "10 × 5 = 50.", "10 dirhams each."],
          "Frame: “Each child gets 10 dirhams.”", "Share 10 dh coins onto 5 plates.", "Writing 5. Response: “How much for 1 child?”",
          tell="“INTO 5 groups: find 1 group.”", tools=[{"k": "barmodel", "mode": "share", "total": 50, "groups": 5, "each": "?", "unit": "dh"}]),
        N("In this problem we use a fact family.", "6 × 5 = 30, so 30 ÷ 5 = 6.", ["6 × 5 = 30.", "30 ÷ 5 = 6."], "Frame: “6 × 5 = 30, so 30 ÷ 5 = 6.”",
          "Multiplication chart: the 5 column.", "Writing 5 for 30 ÷ 5. Response: “Use the fact above.”", tell="“The numbers are the same.”", tools=[MC5]),
        N("In this problem we choose a helpful fact.", "7 × 5 = 35 uses the same 3 numbers, so 35 ÷ 5 = 7.", ["Find the fact with 5 and 35.", "Circle a)."],
          "Frame: “7 × 5 = 35 helps.”", "Read each fact aloud.", "Circling c). Response: “Division links to ×.”", tell="“Look for × 5.”"),
        N("In this problem there are 2 steps.", "25 ÷ 5 = 5 each. Each gives 2 away: 5 − 2 = 3.", ["Share: 25 ÷ 5 = 5.", "Take away 2: 3."],
          "Frame: “Each has 5. Then 5 − 2 = 3.”", "Act it out with 5 plates.", "Writing 23 (25 − 2). Response: “Share first.”",
          tell="“Step 1: share. Step 2: give away.”", reveals="2-step problem. Skip if overloaded.", tools=[EG(5, 5)]),
        N("In this problem we check the facts.", "4 × 5 = 20 and 10 × 5 = 50 are true. 15 ÷ 5 = 3. 40 ÷ 5 = 8.", ["Check each with × 5.", "Circle the true ones."],
          "Frame: “4 × 5 = 20, so it is true.”", "5s number line.", "Circling only 1. Response: “There may be more than 1.”",
          tell="“Check every fact.”", reveals="True/false equations.", tools=[MC5]),
    ],
    "exit": [
        N("In this problem we make groups of 5.", "20 in 5s: 4 groups.", ["Count in 5s to 20.", "4."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5. Note it.", reveals="Grouping into 5s."),
        N("In this problem we share into 5 groups.", "40 shared by 5: 8 each.", ["8 × 5 = 40.", "8."], "Read the question aloud.", "Read aloud.",
          "Writing 5. Note it.", reveals="Sharing into 5 groups."),
    ],
})
