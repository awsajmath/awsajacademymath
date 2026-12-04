"""Grade 1 · Make equal groups – sharing.
Sources: WRM Y2 Spring Block 2 (Multiplication and division) Step 8 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Sharing splits a total equally between a KNOWN number of
groups to find how many are in each group: deal one at a time until none are left; then a bar model; then share tens.
Written as total ÷ groups = in each. Test formats practiced: true or false equation, circle all that apply, a 2-step word
problem with its own working grid (work=True). Pictures are our own (counters dealt onto plates, bar models, ten rods).
Year build yb43 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, big, plates, numbar, loose, rods, labeled,
                        pick, finish36, SF, count5, bar_parts)

STEM = frs("There are {B} in each group.")
DIV = lambda t, g: big(f"{t} ÷ {g} = {{B}}")

WARM4 = [
    calc("9 + 9 =", "18", "Addition", "fluency"),
    Wm(wq("Count in 2s.", count5([2, 4, 6, None, None], cell=54, h=52, fs=26)), "8, 10", "2, 4, 6, ___, ___", "Counting", "last month"),
    Wm(wq(f"Is {SF(1, 2)} shaded? Circle.", bar_parts(2, 1, w=200, h=70)) + yes_no(), "yes", "Is 1 half shaded?",
       "Fractions", "last month"),
    calc("17 − 5 =", "12", "Subtraction", "last term"),
]

L = dict(
    id="G1_Make_equal_groups_sharing", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "barmodel", "bundles"],
    grade="Grade 1",
    title="Make equal groups – sharing",
    ican="I can share a total into equal groups. I can find how many are in each group.",
    ccss="3.OA.A.2",
    wrm="WRM Year 2 · Spring Block 2 · Step 8",
    prereq=[
        dict(q=wq("Are the groups equal? Circle.", plates([3, 3, 3], r=10)) + yes_no(), a="yes", slide="Are the groups equal?"),
        dict(q=wq("12 counters in groups of 3. How many groups?", plates([3, 3, 3, 3], r=9), "{B}"), a="4", slide="12 counters in groups of 3. How many groups?"),
        dict(q=wq("How many ones in 1 ten?", rods(1, 0, s=14), "{B}"), a="10", slide="How many ones make 1 ten?"),
    ],
    intro=dict(
        vocab=[("share", "give the same number to each group"), ("equal groups", "the same number in each group"), ("in each group", "how many 1 group has")],
        svg=plates([5, 5, 5], r=13),
        rule="Share 15 counters onto 3 plates. Give 1 to each plate, again and again, until none are left. There are 5 on each plate. 15 ÷ 3 = 5.",
        stem="There are ___ altogether. There are ___ equal groups. There are ___ in each group.",
    ),
    ido=[
        dict(prompt="Share 15 counters onto 3 plates.", svg=plates([5, 5, 5], r=13), work=STEM + DIV(15, 3), a="5 in each group; 15 ÷ 3 = 5",
             notes="Deal one at a time: one for you, one for you, one for you. Go around until all 15 are used. 5 on each plate."),
        dict(prompt="Share 12 into 4 equal parts. Write the number in each part.", svg=W(numbar(4, whole=12, w=340)), work=DIV(12, 4),
             a="3 in each part; 12 ÷ 4 = 3", notes="The bar is the whole, 12. 4 equal parts. Try 3: 3, 6, 9, 12. 3 in each part."),
    ],
    wedo=[
        dict(prompt="Share 20 counters into 4 equal groups. Draw them.", svg=plates([0, 0, 0, 0], empty=True), work=DIV(20, 4), a="5 in each group; 20 ÷ 4 = 5",
             notes="Draw 1 counter on each plate, then go around again. Stop at 20. Count 1 plate: 5."),
        dict(prompt="Share 6 tens into 3 equal groups.", svg=rods(6, 0, s=18), work=fr("{B} tens in each group") + DIV(60, 3), a="2 tens; 60 ÷ 3 = 20",
             notes="6 tens is 60. Share the tens: 2 tens in each group. 2 tens is 20."),
        dict(prompt="Circle True or False.", svg=loose(18, per=9, r=13), work=big("18 ÷ 2 = 8") + TF, a="False. 18 ÷ 2 = 9.",
             notes="Share 18 onto 2 plates: 9 each, not 8. 8 + 8 is 16."),
        dict(prompt="Ali has 12 dates. He shares them equally between 3 friends. How many dates does each friend get?", svg=plates([0, 0, 0], empty=True),
             work=fr("{B} dates each") + DIV(12, 3), a="4 dates each; 12 ÷ 3 = 4",
             notes="The total is 12. There are 3 groups (friends). Share one at a time: 4 each."),
    ],
    youdo=[
        dict(stars=1, prompt="8 counters are shared into 4 groups. Complete the sentence.", svg=plates([2, 2, 2, 2], r=12), work=STEM, a="2"),
        dict(stars=1, prompt="Share 10 into 2 equal groups.", svg=plates([5, 5], r=12), work=DIV(10, 2), a="5"),
        dict(stars=1, prompt="Share 9 counters into 3 equal groups. Draw them.", svg=plates([0, 0, 0], empty=True), work=DIV(9, 3), a="3"),
        dict(stars=2, prompt="Share 20 into 5 equal parts. Write the number in each part.", svg=W(numbar(5, whole=20, w=360)), work=DIV(20, 5), a="4"),
        dict(stars=2, wide=True, prompt="Circle all the pictures that show 12 shared equally into 3 groups.",
             svg=labeled([plates([4, 4, 4], r=9), numbar(3, ["4", "4", "4"], w=210), plates([5, 4, 3], r=9)], gap=40),
             work=choices(["A", "B", "C"]), a="A and B"),
        dict(stars=2, prompt="15 pencils are shared into 5 pots. How many pencils are in each pot?", svg=plates([0, 0, 0, 0, 0], empty=True),
             work=fr("{B} pencils") + DIV(15, 5), a="3 pencils; 15 ÷ 5 = 3"),
        dict(stars=3, prompt="Share 4 tens into 2 equal groups.", svg=rods(4, 0, s=18), work=DIV(40, 2), a="20 (2 tens in each group)"),
        dict(stars=3, wide=True, work=True, prompt="Sara has 10 cookies. Mona has 10 cookies. They share all the cookies equally onto 4 plates. How many cookies are on each plate?",
             a="10 + 10 = 20; 20 ÷ 4 = 5 cookies on each plate"),
    ],
    exit=[
        dict(wide=True, prompt="Share 18 into 3 equal groups. Draw them.", svg=plates([0, 0, 0], empty=True), work=frs("There are {B} in each group.") + DIV(18, 3),
             a="6; 18 ÷ 3 = 6"),
        dict(wide=True, prompt="30 flowers are shared into 5 vases. Write the division.", work=big("{B} ÷ {B} = {B}"), a="30 ÷ 5 = 6"),
    ],
)
L["student_intro"] = "In this lesson we will share a total into equal groups. We find how many are in each group."
finish_warm(L, WARM4, "Make 10 first with cubes; count in 2s on a number line; fold a paper strip in half; count back 5 on a number line.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 8 · Make equal groups – sharing"
L["guide_url"] = "https://drive.google.com/file/d/1_o14aPlDHHUOzcUBNHJywfQ5IZI38mrI/view"
L["guide"] = guide(
    one="Sharing splits a total equally between a known number of groups to find how many are in each group: “There are ___ altogether. There are ___ equal groups. There are ___ in each group.” We write total ÷ groups = in each.",
    dnm="deal ONE at a time until the total is used, so the groups stay equal. Sharing finds how many in each group (we know the number of groups).",
    model="Counters dealt onto plates, then a bar model (the whole split into equal parts), then ten rods shared.",
    avoid="Dealing unequally or jumping to the answer without dealing. Remainders.",
    strands=["addition (fluency)", "counting (last month)", "fractions (last month)", "subtraction (last term)"],
    checks=["3 plates with 3 each: equal.", "12 in groups of 3: 4 groups.", "1 ten is 10 ones."],
    gate="if “share equally” is not secure, stay here. Run the instructional assistant pre-teach: share 12 cubes into 3 groups, one at a time, saying the stem.",
    vocab=[("share", "give the same number to each group"), ("equal groups", "the same number in each group"), ("in each group", "how many 1 group has")],
    words=["“How many altogether? How many groups?”", "“One for you, one for you, one for you …”", "“How many in each group?”",
           "“15 ÷ 3 = 5: 15 shared into 3 groups is 5 in each.”"],
    routine="Say the total and the groups, deal one at a time, count one group, say the stem, write the division.",
    route=["Say the total and how many groups.", "Deal one at a time into each group until none are left.", "Count how many in 1 group.",
           "Say the stem together.", "Draw the bar model; write total ÷ groups = in each.", "Then share tens; last, compare with grouping."],
    ido_watch=["<b>Gives a handful to each group (unequal):</b> “One at a time. Go around again.”",
               "<b>Writes the number of groups as the answer:</b> “How many are IN one group?”"],
    talk="Partner A deals counters onto plates. Partner B says “There are ___ altogether. There are ___ equal groups. There are ___ in each group.” Swap.",
    wedo_watch=["<b>Says 18 ÷ 2 = 8 is true:</b> “Share 18 onto 2 plates. Count 1 plate.”",
                "<b>Shares 6 tens as 6 ones:</b> “Each rod is 10. 2 rods in each group is 20.”"],
    stuck="Use real counters and plates. Start with 6 into 2 groups, then 12 into 3.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and paper plates on the tables. Read each question aloud.",
    skip="Protect: share one at a time, say the stem, write the division. Leave the tens and the 2-step problem (★★★) until sharing is secure.",
    exits=["18 ÷ 3 = 6: shares, says the stem and writes the division.", "30 ÷ 5 = 6: writes the division from a story."],
    show="Show 12 counters on 3 plates as 5, 4, 3. “Is this shared equally? How do you fix it?” (Move 1: 4, 4, 4.)",
    stems="“There are ___ altogether.” “There are ___ equal groups.” “There are ___ in each group.” “___ ÷ ___ = ___.”",
    support="Counters, paper plates or hoops, ten rods, bar model strips.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: share, equal groups, in each group.",
                      point="When we share, we know how many groups there are. Dealing one at a time keeps every group the same, so 1 group shows the answer.",
                      ell="Deal real counters: “one for you, one for you.” Point to all: “altogether.” Point to 1 plate: “in each group.” Students echo.",
                      student="“There are 15 altogether. There are 3 equal groups. There are 5 in each group.” Rehearse: choral, partner, on your own.",
                      tier2="Give real counters and 3 plates. Deal one at a time before any writing.")

EG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "item": item}
BU = lambda t: {"k": "bundles", "tens": t, "ones": 0}
BM = {"k": "barmodel"}
attach(L, {
    "prereq": [
        N("In this problem we check if the groups are equal.", "Equal groups have the same number in each: 3, 3, 3.", ["Count each plate: 3, 3, 3.", "They are the same.", "Circle yes."],
          "Frame: “The groups are equal.”", "Count real counters on plates.", "Circling no. Response: “Count each plate. Are they the same?”", tools=[EG(3, 3)],
          stuck="Gate: if equal groups are not secure, run the instructional assistant pre-teach first."),
        N("In this problem we find how many groups of 3.", "Grouping: 12 in groups of 3 makes 4 groups.", ["Count the plates.", "Each has 3.", "Write 4."],
          "Frame: “There are 4 groups of 3.”", "Make groups of 3 with real counters.", "Writing 3. Response: “How many plates?”", tools=[EG(4, 3)]),
        N("In this problem we count the ones in 1 ten.", "A ten rod is 10 ones.", ["Count the cubes in the rod.", "Write 10."],
          "Frame: “1 ten is 10 ones.”", "Build a rod from 10 cubes.", "Writing 1. Response: “Count the cubes.”", tools=[BU(1)]),
    ],
    "ido": [
        N("In this problem we share 15 onto 3 plates.", "Dealing one at a time keeps the plates equal. When all 15 are used, each plate has 5, so 15 ÷ 3 = 5.",
          ["Say: 15 altogether, 3 groups.", "Deal 1 to each plate, around and around.", "Stop when none are left.", "Count 1 plate: 5. Write 15 ÷ 3 = 5."],
          "Deal and chant “one for you”. Frame: “There are 5 in each group.”", "Deal real counters onto 3 plates.",
          "Writing 3 (the plates). Response: “How many ON one plate?”", say="“One for you, one for you, one for you. How many in each group?”",
          student="“There are 15 altogether. There are 3 equal groups. There are 5 in each group.”", tools=[EG(3, 5)]),
        N("In this problem we share 12 on a bar model.", "The bar is the whole, 12, split into 4 equal parts. 3 in each part makes 12 (3, 6, 9, 12).",
          ["The whole is 12.", "4 equal parts.", "Try 3: 3, 6, 9, 12.", "Write 3 in each part. Write 12 ÷ 4 = 3."], "Frame: “12 shared into 4 is 3 in each part.”",
          "Deal 12 counters onto 4 plates first.", "Writing 4 in each part. Response: “Do 4, 4, 4, 4 make 12?”", tools=[EG(4, 3), BM]),
    ],
    "wedo": [
        N("In this problem we share 20 into 4 groups.", "Deal one at a time onto 4 plates until 20 are used: 5 each.", ["Draw 1 on each plate.", "Go around again.", "Stop at 20.", "Count 1 plate: 5."],
          "Partner talk: “There are 5 in each group.”", "Deal real counters first.", "Drawing 20 on one plate. Response: “Share them: one on each plate.”", tools=[EG(4, 5)]),
        N("In this problem we share 6 tens.", "We can share tens like ones: 6 tens into 3 groups is 2 tens each, and 2 tens is 20.",
          ["Share the rods: 1 each, then 1 more each.", "2 tens in each group.", "2 tens is 20.", "Write 2 and 20."], "Frame: “60 ÷ 3 = 20.”",
          "Share real ten rods.", "Writing 2 for 60 ÷ 3. Response: “Each rod is 10. 2 rods is 20.”", tools=[BU(6), EG(3, 20)]),
        N("In this problem we check 18 ÷ 2 = 8.", "18 shared onto 2 plates is 9 each, so 8 is false.", ["Share 18 onto 2 plates.", "Count 1 plate: 9.", "9 is not 8: circle False."],
          "Frame: “It is false. 18 ÷ 2 = 9.”", "Deal 18 counters onto 2 plates.", "Circling True. Response: “Check: 8 + 8 = 16, not 18.”", tools=[EG(2, 9)]),
        N("In this problem Ali shares 12 dates between 3 friends.", "The total is 12 and there are 3 groups, so we share: 4 each.",
          ["Total: 12.", "Groups: 3 friends.", "Share one at a time: 4 each.", "Write 4 and 12 ÷ 3 = 4."], "Frame: “Each friend gets 4 dates.”",
          "Act it out with 12 counters and 3 students.", "Writing 3. Response: “How many does EACH friend get?”", tools=[EG(3, 4, "dates")]),
    ],
    "youdo": [
        N("In this problem 8 are shared into 4 groups.", "Each group has 2.", ["Count 1 plate: 2.", "Write 2."], "Frame: “There are 2 in each group.”",
          "Real counters on 4 plates.", "Writing 4 (groups). Response: “How many on ONE plate?”", tell="“Count one group.”", tools=[EG(4, 2)]),
        N("In this problem we share 10 into 2 groups.", "10 on 2 plates is 5 each: 10 ÷ 2 = 5.", ["Count 1 plate: 5.", "Write 5."], "Frame: “10 ÷ 2 = 5.”",
          "Real counters on 2 plates.", "Writing 2. Response: “How many in each group?”", tell="“Total ÷ groups = in each.”", tools=[EG(2, 5)]),
        N("In this problem we share 9 into 3 groups.", "Deal one at a time: 3 each.", ["Draw 1 on each plate.", "Go around until 9.", "Count 1 plate: 3."],
          "Frame: “9 ÷ 3 = 3.”", "Deal real counters first.", "Unequal plates. Response: “One at a time.”", tell="“Draw one on each plate, then go around again.”", tools=[EG(3, 3)]),
        N("In this problem we share 20 on a bar.", "★★ 5 equal parts make 20: 4 each (4, 8, 12, 16, 20).", ["The whole is 20.", "Try 4: 4, 8, 12, 16, 20.", "Write 4 in each part."],
          "Frame: “20 ÷ 5 = 4.”", "Deal 20 counters onto 5 plates.", "Writing 5. Response: “Do 5 parts of 5 make 20?”", tell="“All parts are the same.”", tools=[EG(5, 4), BM]),
        N("In this problem we circle all the pictures of 12 shared into 3.", "★★ A and B have 4, 4, 4. C is not equal.", ["Check A: 4, 4, 4.", "Check B: 4, 4, 4.", "Check C: 5, 4, 3.", "Circle A and B."],
          "Read: “all” means more than one.", "Count each group.", "Circling C. Response: “Are the groups equal?”", tell="“There can be more than one answer.”", tools=[EG(3, 4)]),
        N("In this problem 15 pencils are shared into 5 pots.", "★★ Total 15, 5 groups: 3 each.", ["Total: 15.", "Groups: 5 pots.", "Share: 3 each.", "Write 15 ÷ 5 = 3."],
          "Frame: “There are 3 pencils in each pot.”", "Deal 15 counters onto 5 plates.", "Writing 5. Response: “How many in each pot?”",
          tell="“Find the total and the groups first.”", tools=[EG(5, 3, "pencils")]),
        N("In this problem we share 4 tens into 2 groups.", "★★★ 2 tens in each group: 20.", ["Share the rods: 2 each.", "2 tens is 20.", "Write 20."],
          "Frame: “40 ÷ 2 = 20.”", "Share real ten rods.", "Writing 2. Response: “Each rod is 10.”", tell="“Share the tens.”",
          reveals="Shares tens. Skip if overloaded.", tools=[BU(4), EG(2, 20)]),
        N("In this problem Sara and Mona share their cookies. It has 2 steps.", "★★★ First find the total: 10 + 10 = 20. Then share 20 onto 4 plates: 5 each.",
          ["Step 1: 10 + 10 = 20 cookies.", "Step 2: 20 ÷ 4 = 5.", "Write 5 cookies on each plate."], "Frame: “First ___. Then ___.”",
          "Use counters on the grid: 2 piles of 10, then deal onto 4 plates.", "Sharing only 10. Response: “How many cookies altogether?”",
          tell="“2 steps: find the total, then share.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[EG(4, 5, "cookies")]),
    ],
    "exit": [
        N("In this problem we share 18 into 3 groups.", "6 in each group: 18 ÷ 3 = 6.", ["Draw 1 on each plate, around again.", "Count 1 plate: 6.", "Write 6 and 6."],
          "Read the question aloud.", "Read aloud; allow counters.", "Writing 3 (the groups). Note it.", reveals="Shares, says the stem and writes the division."),
        N("In this problem 30 flowers go into 5 vases.", "30 ÷ 5 = 6: total, groups, in each.", ["Total: 30.", "Groups: 5.", "Write 30 ÷ 5 = 6."],
          "Read the question aloud.", "Read aloud.", "Writing 5 ÷ 30. Note it.", reveals="Writes the division from a story."),
    ],
})
finish36(L)

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)

SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": t // g}


def SHARE(total, groups, item="counters", where="plate"):
    e = total // groups
    return SUP([f"Count out {total} {item}. Put out {groups} {where}s.", f"Deal 1 to each {where}, then go around again.", f"Stop when none are left. Count 1 {where}: {e}."],
               [f"Draw {groups} circles.", f"Draw 1 dot in each circle, around and around, until {total} dots.", f"Count 1 circle: {e}. {total} ÷ {groups} = {e}."],
               f"“Dealing one at a time keeps the groups equal. {total} shared into {groups} is {e} in each.”", [EG(groups, e, item), SH(total, groups)])


def TENS(t, g):
    return SUP([f"Lay {t} ten rods.", f"Deal the rods onto {g} plates, 1 at a time.", f"{t // g} rods on each plate: {t // g * 10}."],
               [f"Draw {t} long sticks (tens).", f"Ring them in {g} equal groups.", f"{t // g} tens in each: {t // g * 10}."],
               f"“We share tens like ones. {t} tens shared into {g} is {t // g} tens, and {t // g} tens is {t // g * 10}.”", [BU(t), SH(t * 10, g)])


add_support(L, {
    "prereq": [
        SUP(["Put 3 plates with 3 counters each.", "Line up each plate's counters in a row.", "The rows are the same: equal."], ["Write the number under each plate: 3, 3, 3."],
            "“Equal groups have the same number in each group.”", [EG(3, 3)]),
        SUP(["Count out 12 counters.", "Push 3 together at a time.", "Count the groups: 4."], ["Ring 3 dots at a time.", "Count the rings: 4."],
            "“Groups of 3: we count how many groups.”", [EG(4, 3)]),
        SUP(["Snap 10 cubes into a rod.", "Lay it next to a ten rod: the same."], ["Draw a ten rod with 10 squares.", "Count the squares: 10."], "“1 ten is 10 ones.”", [BU(1), {"k": "tenframe", "count": 10}]),
    ],
    "ido": [SHARE(15, 3), SUP(["Put 12 counters on 4 paper strips, 1 at a time.", "Each strip has 3.", "The strips side by side make the bar."],
                              ["Draw a bar of 12 split into 4 equal parts.", "Try 3: 3, 6, 9, 12.", "Write 3 in each part."], "“The parts are equal and they make the whole: 3, 6, 9, 12.”",
                              [SH(12, 4), EG(4, 3)])],
    "wedo": [SHARE(20, 4), TENS(6, 3),
             SUP(["Deal 18 counters onto 2 plates.", "Count 1 plate: 9.", "9 is not 8: false."], ["Draw 2 circles; deal 18 dots.", "Check 8 + 8 = 16, not 18."],
                 "“18 shared into 2 is 9 each, so 18 ÷ 2 = 8 is false.”", [EG(2, 9), SH(18, 2)]),
             SHARE(12, 3, "dates", "friend")],
    "youdo": [SHARE(8, 4), SHARE(10, 2), SHARE(9, 3),
              SUP(["Put 20 counters on 5 paper strips, 1 at a time.", "Each strip has 4."], ["Draw a bar of 20 with 5 equal parts.", "Try 4: 4, 8, 12, 16, 20."],
                  "“5 equal parts of 4 make 20.”", [SH(20, 5), EG(5, 4)]),
              SUP(["Build A, B and C with counters on plates.", "Count each group.", "A and B: 4, 4, 4. C: 5, 4, 3."], ["Write the number in each group under each picture."],
                  "“Shared equally means every group has the same: A and B.”", [EG(3, 4), {"k": "partwhole", "whole": 12, "parts": [5, 4, 3]}]),
              SHARE(15, 5, "pencils", "pot"), TENS(4, 2),
              SUP(["Make 2 piles of 10 counters: 20.", "Deal all 20 onto 4 plates.", "Count 1 plate: 5."], ["Draw a bar: 10 and 10 make 20.", "Draw 4 circles and deal 20 dots: 5 each."],
                  "“First find all the cookies: 20. Then share: 20 ÷ 4 = 5.”", [EG(4, 5, "cookies"), SH(20, 4)])],
    "exit": [SHARE(18, 3), SHARE(30, 5, "flowers", "vase")],
})
for p, t in zip(L["exit"], [[EG(3, 6)], [EG(5, 6, "flowers"), SH(30, 5)]]):
    kw = dict(p["guide"].kw); kw["tools"] = t; p["guide"] = gd(**kw)
for sec, i, t in [("ido", 1, [EG(4, 3), SH(12, 4)]), ("youdo", 3, [EG(5, 4), SH(20, 5)])]:
    kw = dict(L[sec][i]["guide"].kw); kw["tools"] = t; L[sec][i]["guide"] = gd(**kw)
L["warm4_guides"] = [
    gd(intro="In this box we add 9 and 9.", steps=["9 needs 1 to make 10.", "Take 1 from the other 9: 8.", "10 + 8 = 18."], point="Double 9 is 18: 9 + 1 makes 10, and 8 are left, so 10 + 8.",
       ell="Frame: “Double 9 is 18.”", tier2="9 and 9 counters on 2 ten frames.", watch="Writing 99. Response: “Add: how many altogether?”",
       tools=[{"k": "tenframe", "count": 9, "count2": 9}],
       support=SUP(["Put 9 counters on each of 2 ten frames.", "Move 1 to fill the first frame.", "10 and 8: 18."], ["Draw a number line from 9.", "Jump 1 to 10, then 8 to 18."],
                   "“Make 10 first. 10 and 8 is 18.”", [{"k": "numberline", "from": 5, "to": 20, "marks": [9, 18], "jumps": [[9, 10, "+1"], [10, 18, "+8"]]}])),
    gd(intro="In this box we count in 2s.", steps=["Say 2, 4, 6.", "Then 8, 10."], point="Each step adds 2 more, so after 6 come 8 and 10.", ell="Frame: “2, 4, 6, 8, 10.”",
       tier2="Towers of 2 cubes.", watch="Writing 7. Response: “We jump 2.”", tools=[{"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}],
       support=SUP(["Make 5 towers of 2 cubes.", "Count in 2s: 2, 4, 6, 8, 10."], ["Jump in 2s on a number line to 10."], "“Each jump is 2 more.”", [{"k": "hundred", "multiples": 2, "window": [1, 20]}])),
    gd(intro="In this box we check if 1 half is shaded.", steps=["Count the equal parts: 2.", "1 part is shaded.", "Circle yes."], point="A half is 1 of 2 equal parts, so 1 shaded part out of 2 equal parts is 1 half.",
       ell="Frame: “1 half is shaded.”", tier2="Fold a paper strip in half and color 1 part.", watch="Circling no. Response: “How many equal parts? How many shaded?”",
       tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
       support=SUP(["Fold a paper strip in half.", "Open it: 2 equal parts.", "Color 1 part: 1 half."], ["Count the parts in the bar: 2.", "1 shaded: a half."], "“A half is 1 of 2 equal parts.”",
                   [{"k": "fractionbar", "den": 2, "shaded": 1}])),
    gd(intro="In this box we subtract 5 from 17.", steps=["17 is 10 and 7.", "7 − 5 = 2.", "10 and 2: 12."], point="We take the 5 from the 7 ones, so the ten stays: 17 − 5 = 12.",
       ell="Frame: “17 take away 5 is 12.”", tier2="17 counters on 2 ten frames; take 5 from the second.", watch="Writing 22 (added). Response: “Take away.”",
       tools=[{"k": "tenframe", "count": 10, "count2": 7}],
       support=SUP(["Put 17 counters on 2 ten frames: 10 and 7.", "Take 5 off the second frame.", "10 and 2: 12."], ["Jump back 5 on a number line from 17: 12."],
                   "“The full ten stays. 7 take away 5 is 2. 12.”", [{"k": "numberline", "from": 10, "to": 20, "marks": [17, 12], "jumps": [[17, 12, "−5"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Sharing equally is division (3.OA.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 9 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'tenframe', 'count': 9, 'count2': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 8 and 10 (or holds up the cards): 8, 10', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 2, 'labels': 'all', 'jumps': [[6, 8, '+2'], [8, 10, '+2']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 17 − 5 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 10, 'count2': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
    ],
    "ido": [
        dict(mode='build', prompt='Share 15 counters onto 3 plates.', correct_when='Builds it: 5 in each group; 15 ÷ 3 = 5', tool={'k': 'equalgroups', 'groups': 3, 'each': '?', 'total': 15, 'item': 'counters'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='12 ÷ 4 = ___', correct_when='Says 3, 12, 4 and 3 (or holds up the cards): 3 in each part; 12 ÷ 4 = 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'item': 'counters'}),
    ],
    "wedo": [
        dict(mode='build', prompt='Share 20 counters into 4 equal groups.', correct_when='Builds it: 5 in each group; 20 ÷ 4 = 5', tool={'k': 'equalgroups', 'groups': 4, 'each': '?', 'total': 20, 'item': 'counters'}),
        dict(mode='build', prompt='Share 6 tens into 3 equal groups, using straw bundles.', correct_when='Builds it: 2 tens; 60 ÷ 3 = 20', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 18 ÷ 2 = 9.', tool={'k': 'equalgroups', 'groups': 2, 'each': 9, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ dates each.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '12 ÷ 3 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 4, 12, 3 and 4 (or holds up the cards): 4 dates each; 12 ÷ 3 = 4', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'item': 'dates'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'item': 'counters'}),
        dict(mode='build', prompt='Share 10 into 2 equal groups, using counters in equal groups.', correct_when='Builds it: 5', tool={'k': 'equalgroups', 'groups': 2, 'each': '?', 'total': 10, 'item': 'counters'}),
        dict(mode='build', prompt='Share 9 counters into 3 equal groups.', correct_when='Builds it: 3', tool={'k': 'equalgroups', 'groups': 3, 'each': '?', 'total': 9, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 20 ÷ 5 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'item': 'counters'}),
        dict(mode='point', prompt='Point to all the pictures that show 12 shared equally into 3 groups.', correct_when='Points to A and B', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ pencils.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '15 ÷ 5 = ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 3, 15, 5 and 3 (or holds up the cards): 3 pencils; 15 ÷ 5 = 3', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'item': 'pencils'}),
        dict(mode='build', prompt='Share 4 tens into 2 equal groups, using straw bundles.', correct_when='Builds it: 20 (2 tens in each group)', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 + ___ = ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 + 10 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '___ ÷ ... = ... cookies on each plate.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 ÷ ___ = ... cookies on each plate.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '20 ÷ 4 = ___ cookies on each plate.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 10 + 10 = 20; 20 ÷ 4 = 5 cookies on each plate (or holds up the cards): 10 + 10 = 20; 20 ÷ 4 = 5 cookies ...', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'item': 'cookies'}),
    ],
    "exit": [
        dict(mode='build', prompt='Use counters in equal groups to show them.', correct_when='Builds it: 6; 18 ÷ 3 = 6', tool={'k': 'equalgroups', 'groups': 3, 'each': '?', 'total': 18, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '30 ÷ ___ = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '30 ÷ 5 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 30, 5 and 6 (or holds up the cards): 30 ÷ 5 = 6', tool={'k': 'equalgroups', 'groups': 5, 'each': 6, 'item': 'flowers'}),
    ],
})
