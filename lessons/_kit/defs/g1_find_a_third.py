"""Grade 1 · Find a third.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 8 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). To find a third of an amount, share it into 3 equal groups and take ONE
group: "The whole has been split into 3 equal groups. There are ___ in each group. A third of ___ is ___." Then bars and
arrays for bigger amounts, and back from a third to the whole. Fractions are always stacked (never a slash).
Test formats practiced: true or false, 3-option multiple choice, "explain why", a 2-step word problem with its own
working grid (work=True). Pictures are our own (counters shared onto 3 plates, bars in 3 equal parts, arrays in 3 rows).
Year build yb43 (24 Nov)."""
import svg
from lessons import yes_no, coins_svg
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, big, plates, numbar, loose, array,
                        bar_parts, pick, finish36, SF, THIRD, clk)
from defs._yb36 import dtable

T3 = THIRD
OF = lambda n: big(f"{T3} of {n} = {{B}}")

WARM4 = [
    calc("8 + 7 =", "15", "Addition", "fluency"),
    Wm(f'How much money?{coins_svg([10, 10, 1], grade="Grade 1")}' + big("{B} dh"), "21 dh", "How much money? 10 dh, 10 dh, 1 dh.", "Money", "last month"),
    Wm(wq("What time is it?", clk(3, 30, r=50), "half past {B}"), "3", "What time is it? half past ___", "Time", "last week"),
    calc("70 − 40 =", "30", "Subtraction", "last term"),
]

L = dict(
    id="G1_Find_a_third", warm_h=30, check_h=46,
    tools=["equalgroups", "fractionbar", "array", "counters"],
    grade="Grade 1",
    title="Find a third",
    ican="I can find a third of an amount. I share it into 3 equal groups.",
    ccss="2.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 8",
    prereq=[
        dict(q=wq("Is the bar split into thirds? Circle.", bar_parts(3, 1, w=210, h=60)) + yes_no(), a="yes", slide="Is the bar split into 3 equal parts?"),
        dict(q=wq("9 is shared onto 3 plates. How many on each plate?", plates([3, 3, 3], r=9), "{B}"), a="3", slide="9 shared onto 3 plates. How many on each plate?"),
        dict(q=wq(f"Find {SF(1, 2)} of 8.", plates([4, 4], r=9), "{B}"), a="4", slide="Find half of 8."),
    ],
    intro=dict(
        vocab=[("third", "1 of 3 equal groups"), ("equal groups", "the same number in each group"), ("in each group", "how many 1 group has")],
        svg=plates([3, 3, 3], ring=(0,), r=13),
        rule="To find a third, share the amount into 3 equal groups. 1 group is a third. A third of 9 is 3.",
        stem="The whole has been split into 3 equal groups. There are ___ in each group. A third of ___ is ___.",
    ),
    ido=[
        dict(prompt="Share 9 counters into 3 equal groups. Find a third of 9.", svg=plates([3, 3, 3], ring=(0,), r=13),
             work=fr("There are {S} in each group.") + OF(9), a="3 in each group; a third of 9 is 3",
             notes="Deal 9 counters one at a time onto 3 plates. Point to ONE plate: “A third of 9 is 3.”"),
        dict(prompt="Find a third of 15. Write the number in each part.", svg=W(numbar(3, whole=15, w=330)), work=OF(15), a="5 (5 in each part)",
             notes="The bar is 15, split into 3 equal parts. Try 5: 5, 10, 15. A third of 15 is 5."),
    ],
    wedo=[
        dict(prompt="Find a third of 12. Use the array.", svg=array(3, 4, split="rows", ring=(0, 1), r=13), work=OF(12), a="4",
             notes="3 equal rows. 1 row is a third. Count 1 row: 4."),
        dict(prompt="Share 6 counters into 3 equal groups. Draw them.", svg=plates([0, 0, 0], empty=True), work=OF(6), a="2",
             notes="Draw 1 on each plate, then go around again. 2 on each plate: a third of 6 is 2."),
        dict(prompt="True or false?", svg=loose(12, per=6, r=13), work=big(f"{T3} of 12 = 6") + TF, a="False. A third of 12 is 4.",
             notes="6 is half of 12. Share 12 onto 3 plates: 4 each. A third of 12 is 4."),
        dict(prompt="A third of a number is 4. Find the number.", svg=numbar(3, ["4", None, None], whole="?", w=330), work=big("{B}"), a="12",
             notes="1 part is 4, and all 3 parts are equal: 4, 8, 12. The whole is 12."),
    ],
    youdo=[
        dict(stars=1, prompt="Find a third of 6.", svg=svg.stack(loose(6, per=6, r=13), plates([0] * 3, empty=True), gap=14), work=OF(6), a="2"),
        dict(stars=1, prompt="Find a third of 15. Use the array.", svg=array(3, 5, split="rows", ring=(0, 1), r=12), work=OF(15), a="5"),
        dict(stars=1, prompt="Find a third of 9. Write the number in each part.", svg=W(numbar(3, whole=9, w=300)), work=OF(9), a="3"),
        dict(stars=2, prompt="Share 18 into 3 equal groups. Draw them.", svg=plates([0, 0, 0], empty=True), work=OF(18), a="6"),
        dict(stars=2, prompt="Complete the table.", svg=dtable(["Amount", "A third"], [[9, None], [18, None], [21, None]], widths=[150, 150]),
             a="9: 3. 18: 6. 21: 7."),
        dict(stars=2, prompt="Find a third of 21. Circle.", svg=numbar(3, whole=21, w=300), work=mc(["3", "7", "10"]), a="b) 7"),
        dict(stars=3, wide=True, prompt="Saad says: “A third of 12 is 3.” Saad is wrong. Explain why.", svg=plates([3, 3, 3, 3], r=11),
             work=fr("Saad made {B} groups. A third needs {B} groups.") + OF(12), a="4 groups; 3 groups; a third of 12 is 4"),
        dict(stars=3, wide=True, prompt="There are 18 balls. A third of the balls are red. How many balls are NOT red?", svg=loose(18, per=9, r=14, col="white"),
             work=fr("{B} balls are not red"),
             a="A third of 18 = 6 red; 18 − 6 = 12 balls are not red"),
    ],
    exit=[
        dict(wide=True, prompt="Share 24 into 3 equal groups. Find a third of 24.", svg=plates([0, 0, 0], empty=True), work=OF(24), a="8"),
        dict(wide=True, prompt="Find a third of 18.", svg=W(numbar(3, whole=18, w=330)), work=OF(18), a="6"),
    ],
)
L["student_intro"] = "In this lesson we will find a third of an amount. We share it into 3 equal groups. 1 group is a third."
finish_warm(L, WARM4, "Make 10 first with cubes; touch and count on each coin; set half past 3 on a clock; count back 4 tens on a hundred square.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 8 · Find a third"
L["guide_url"] = "https://drive.google.com/file/d/1HSPL1cvU5bO0Ux7t4fFizXaRs6U045D5/view"
L["guide"] = guide(
    one="To find a third of an amount, share it into 3 equal groups and take ONE group: “The whole has been split into 3 equal groups. There are ___ in each group. A third of ___ is ___.”",
    dnm="a third is ONE group, not the total, and not always 3. Make 3 groups, not 2 (not halving).",
    model="Objects shared into 3 groups, then a bar or an array split into 3.",
    avoid="Jumping to “divide by 3” as a rule; keep it as sharing into 3 groups.",
    strands=["addition (fluency)", "money (last month)", "time (last week)", "subtraction (last term)"],
    checks=["A bar in 3 equal parts: thirds.", "9 shared onto 3 plates: 3 each.", "Half of 8 is 4."],
    gate="if sharing into 3 equal groups is not secure, stay here. Deal 9 counters one at a time into 3 groups before any recording.",
    vocab=[("third", "1 of 3 equal groups"), ("equal groups", "the same number in each group"), ("in each group", "how many 1 group has")],
    words=["“The denominator 3 tells us how many equal groups.”", "“Share them: one for each group.”", "“How many in ONE group? That is a third.”",
           "“Is every group the same?”"],
    routine="See it, share it into 3, point to 1 group, say the stem, write it.",
    route=["Read the 3 in a third: 3 equal groups.", "Share the objects one at a time into 3 groups.", "Say the stem: ___ in each group.",
           "Point to 1 group: a third of the amount.", "Use a bar or an array for bigger amounts (15, 12, 18, 21).", "Then work back from a third to the whole."],
    ido_watch=["<b>Writes the total (a third of 9 is 9):</b> “A third is ONE group. Point to just one.”",
               "<b>Makes 2 groups (halves):</b> “The 3 means 3 equal groups, not 2.”"],
    talk="Partner A shares counters onto 3 plates. Partner B points to 1 plate and says “A third of ___ is ___.” Swap.",
    wedo_watch=["<b>Says a third of 12 is 6:</b> “That is half. Share onto 3 plates.”",
                "<b>Writes 4 for the whole when a third is 4:</b> “4 is ONE part. How many in all 3 parts?”"],
    stuck="Share 9 into 3 groups first, then 12, then go back to the bigger number.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 3 paper plates on the tables. Read each question aloud.",
    skip="Protect: share into 3, take 1 group, say the stem. Leave the table, Saad and the 2-step problem until sharing is secure.",
    exits=["A third of 24 is 8: shares into 3 and reads one group.", "A third of 18 is 6: uses a bar for a bigger amount."],
    show="Show Saad's 12 counters in 4 groups of 3. “Saad says a third of 12 is 3. What went wrong?” (4 groups, not 3: a third of 12 is 4.)",
    stems="“The whole has been split into 3 equal groups.” “There are ___ in each group.” “A third of ___ is ___.”",
    support="Counters, 3 paper plates or hoops, a 3-part bar mat, paper strips to fold in 3.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: third, equal groups, in each group.",
                      point="A third of an amount is 1 of 3 equal groups, so we share the whole into 3 groups with the same number in each and take one group.",
                      ell="Deal counters onto 3 plates: “equal groups.” Point to 1 plate: “a third.” Students say “A third of 9 is 3.”",
                      student="“The whole has been split into 3 equal groups. There are 3 in each group. A third of 9 is 3.” Rehearse: choral, partner, on your own.",
                      tier2="Deal real counters onto 3 plates before any writing. Start with 6, then 9.")

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "item": "counters"}
FB = lambda s=1: {"k": "fractionbar", "den": 3, "shaded": s}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c}
attach(L, {
    "prereq": [
        N("In this problem we check a bar in 3 parts.", "3 equal parts are thirds.", ["Count the parts: 3.", "Are they equal? Yes.", "Circle yes."],
          "Frame: “It is split into 3 equal parts.”", "Fold a paper strip into 3.", "Circling no. Response: “Are the 3 parts the same size?”", tools=[FB()],
          stuck="Gate: if sharing into 3 equal groups is not secure, deal 9 counters into 3 groups first."),
        N("In this problem we share 9 onto 3 plates.", "9 shared into 3 equal groups is 3 each.", ["Count 1 plate: 3.", "Write 3."],
          "Frame: “There are 3 on each plate.”", "Deal 9 real counters onto 3 plates.", "Writing 9. Response: “How many on ONE plate?”", tools=[EG(3, 3)]),
        N("In this problem we find half of 8.", "Half is 1 of 2 equal groups: 4.", ["Look at 1 plate.", "Count: 4.", "Write 4."],
          "Frame: “Half of 8 is 4.”", "Share 8 counters onto 2 plates.", "Writing 8. Response: “Half is ONE plate.”", tools=[EG(2, 4)]),
    ],
    "ido": [
        N("In this problem we share 9 into 3 equal groups.", "The 3 tells us to make 3 equal groups. Dealing one at a time gives 3 in each, and ONE group is a third: 3.",
          ["Count: 9 altogether.", "Deal one at a time onto 3 plates.", "Count 1 plate: 3.", "Say “A third of 9 is 3.”"],
          "Point to the whole, then to 1 plate. Frame: “A third of 9 is 3.”", "Deal real counters onto 3 plates.",
          "Writing 9. Response: “The third is ONE group.”", say="“How many equal groups? How many in ONE group?”",
          student="“The whole has been split into 3 equal groups. There are 3 in each group. A third of 9 is 3.”", tools=[EG(3, 3)]),
        N("In this problem we find a third of 15 on a bar.", "The bar is 15 split into 3 equal parts; 5 in each part makes 15 (5, 10, 15).",
          ["The whole is 15.", "3 equal parts.", "Try 5: 5, 10, 15.", "Write 5 in each part."], "Frame: “A third of 15 is 5.”",
          "Share 15 counters onto 3 plates first.", "Writing 3 in each part. Response: “Do 3, 3, 3 make 15?”", tools=[EG(3, 5), FB()]),
    ],
    "wedo": [
        N("In this problem we use an array to find a third of 12.", "12 in 3 equal rows; 1 row is a third: 4.", ["Count the rows: 3.", "Count 1 row: 4.", "Write 4."],
          "Partner talk: “1 row is a third.”", "Cover 2 rows with a card.", "Writing 3 (the rows). Response: “How many in ONE row?”", tools=[AR(3, 4), EG(3, 4)]),
        N("In this problem we share 6 into 3 groups.", "Deal one at a time: 2 on each plate. A third of 6 is 2.", ["Draw 1 on each plate.", "Go around again.", "Count 1 plate: 2."],
          "Frame: “A third of 6 is 2.”", "Deal real counters first.", "Drawing 6 on one plate. Response: “Share them: one on each plate.”", tools=[EG(3, 2)]),
        N("In this problem we check a third of 12 = 6.", "6 is half of 12. Shared into 3 groups, 12 is 4 each, so it is false.", ["Share 12 onto 3 plates: 4 each.", "4 is not 6.", "Circle False."],
          "Frame: “It is false. A third of 12 is 4.”", "Deal 12 counters onto 3 plates.", "Circling True. Response: “Is 6 a third or a half?”", tools=[EG(3, 4)]),
        N("In this problem a third of a number is 4.", "1 part is 4 and all 3 parts are equal: 4, 8, 12.", ["1 part is 4.", "All 3 parts are 4.", "Count: 4, 8, 12.", "Write 12."],
          "Frame: “A third of 12 is 4.”", "Put 4 counters on each of 3 plates.", "Writing 4. Response: “How many on ALL 3 plates?”", tools=[EG(3, 4), FB()]),
    ],
    "youdo": [
        N("In this problem we find a third of 6.", "6 on 3 plates is 2 each.", ["Look at the ringed plate.", "Count: 2.", "Write 2."],
          "Frame: “A third of 6 is 2.”", "Real counters on 3 plates.", "Writing 6. Response: “1 plate only.”", tell="“Count only the ringed plate.”", tools=[EG(3, 2)]),
        N("In this problem we find a third of 15 with an array.", "3 equal rows of 5; 1 row is a third.", ["Count the rows: 3.", "Count the ringed row: 5.", "Write 5."],
          "Frame: “A third of 15 is 5.”", "Cover 2 rows.", "Writing 3. Response: “How many in 1 row?”", tell="“Count 1 row.”", tools=[AR(3, 5)]),
        N("In this problem we find a third of 9 on a bar.", "3 equal parts make 9: 3 in each.", ["The whole is 9.", "Try 3: 3, 6, 9.", "Write 3 in each part."],
          "Frame: “A third of 9 is 3.”", "Share 9 counters onto 3 plates.", "Writing 9 in a part. Response: “Each part is the same.”", tell="“All 3 parts are equal.”", tools=[FB(), EG(3, 3)]),
        N("In this problem we share 18 into 3 groups.", "★★ Deal one at a time: 6 on each plate.", ["Draw 1 on each plate, around and around.", "Stop at 18.", "Count 1 plate: 6."],
          "Frame: “A third of 18 is 6.”", "Deal real counters first.", "Unequal plates. Response: “One at a time.”", tell="“Draw one on each plate, then go around again.”", tools=[EG(3, 6)]),
        N("In this problem we complete a table of thirds.", "★★ Share each amount into 3: 9 is 3 each, 18 is 6 each, 21 is 7 each.",
          ["9 into 3 groups: 3.", "18 into 3 groups: 6.", "21 into 3 groups: 7."], "Frame: “A third of ___ is ___.”", "Use counters on 3 plates for each row.",
          "Writing half (9: 4 or 5). Response: “3 groups, not 2.”", tell="“Share into 3 every time.”", tools=[EG(3, 3), EG(3, 6), EG(3, 7)]),
        N("In this problem we find a third of 21.", "★★ 3 equal parts make 21: 7 each (7, 14, 21).", ["Try 7: 7, 14, 21.", "Circle b."],
          "Read the 3 choices aloud.", "Share 21 counters onto 3 plates.", "Circling a (3). Response: “Does 3, 3, 3 make 21?”", tell="“Check: do the 3 parts make 21?”", tools=[EG(3, 7)]),
        N("In this problem Saad says a third of 12 is 3. We explain why Saad is wrong.", "★★★ Saad made 4 groups of 3. A third needs 3 equal groups: 4 each.",
          ["Count Saad's groups: 4.", "A third needs 3 groups.", "Share 12 into 3: 4 each.", "Write 4, 3 and 4."], "Frame: “Saad made 4 groups. A third needs 3 groups.”",
          "Move Saad's counters onto 3 plates.", "Agreeing with Saad. Response: “How many groups for a third?”", tell="“Count the groups first.”",
          reveals="Explains with the number of groups. Skip if overloaded.", tools=[EG(3, 4)]),
        N("In this problem 18 balls, a third are red. It has 2 steps.", "★★★ First a third of 18 is 6 red. Then 18 − 6 = 12 are not red.",
          ["Step 1: a third of 18 = 6 (red).", "Step 2: 18 − 6 = 12.", "Write 12 balls."], "Frame: “First ___. Then ___.”",
          "Use 18 counters on the grid: share into 3, then take the red group away.", "Writing 6. Response: “6 are red. How many are NOT red?”",
          tell="“2 steps: find a third, then subtract.”", reveals="Solves a 2-step fraction problem. Skip if overloaded.", tools=[EG(3, 6), {"k": "counters", "n": 18}]),
    ],
    "exit": [
        N("In this problem we find a third of 24.", "Share 24 into 3 equal groups: 8 in each.", ["Draw 24 counters, one on each plate at a time.", "Count 1 plate: 8."],
          "Read the question aloud.", "Read aloud; allow counters.", "Writing 24 or 12. Note it.", reveals="Shares into 3 and reads one group.", tools=[EG(3, 8)]),
        N("In this problem we find a third of 18.", "3 equal parts of 18: 6 each.", ["Try 6: 6, 12, 18.", "Write 6."],
          "Read the question aloud.", "Read aloud.", "Writing 9 (half). Note it.", reveals="Uses a bar for a bigger amount.", tools=[FB(), EG(3, 6)]),
    ],
})
finish36(L)

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def THD(n, extra=None):
    """support card: a third of n by sharing onto 3 plates, then a bar in 3 equal parts."""
    t = n // 3
    return S([f"Count out {n} counters.", "Deal them one at a time onto 3 plates.", f"Count 1 plate: {t}."],
             [f"Draw a bar. Write {n} above it.", "Split it into 3 equal parts.", f"Write {t} in each part: {t} + {t} + {t} = {n}."],
             f"“{n} shared into 3 equal groups is {t} in each group. 1 group is a third.”", [EG(3, t), FB()] + (extra or []))


SUP = {
    "prereq": [
        S(["Fold a paper strip into 3 equal parts.", "Lay it on the picture: the parts match."], ["Count the parts: 3.", "Check they are the same size."], "“3 equal parts are thirds.”", [FB()]),
        S(["Deal 9 counters onto 3 plates.", "Count 1 plate: 3."], ["Draw 3 circles. Draw 1 dot in each, round and round to 9."], "“Equal groups have the same number.”", [EG(3, 3)]),
        S(["Share 8 counters onto 2 plates.", "Count 1 plate: 4."], ["Draw 8 dots. Draw a line down the middle."], "“Half is 1 of 2 equal groups.”", [EG(2, 4)]),
    ],
    "ido": [THD(9), THD(15)],
    "wedo": [
        S(["Build 12 cubes in 3 equal rows.", "Cover 2 rows with a card.", "Count the row you see: 4."], ["Draw 3 rows of 4 dots.", "Ring 1 row."], "“3 equal rows. 1 row is a third.”", [AR(3, 4), EG(3, 4)]),
        THD(6),
        S(["Share 12 counters onto 3 plates: 4 each.", "Share 12 onto 2 plates: 6 each.", "6 is a half, not a third: false."], ["Draw 12 dots in 3 equal groups.", "Count 1 group: 4."],
          "“A third has 3 groups, so each group is smaller than a half.”", [EG(3, 4), EG(2, 6)]),
        S(["Put 4 counters on 1 plate.", "Put 4 on the other 2 plates too.", "Count all: 12."], ["Draw a bar in 3 equal parts.", "Write 4 in every part: 4, 8, 12."], "“All 3 thirds are the same. 3 groups of 4 make 12.”", [EG(3, 4), FB()]),
    ],
    "youdo": [THD(6),
              S(["Build 15 cubes in 3 equal rows of 5.", "Cover 2 rows.", "Count the row you see: 5."], ["Draw 3 rows of 5 dots.", "Ring 1 row."], "“3 equal rows. 1 row is a third.”", [AR(3, 5), EG(3, 5)]),
              THD(9), THD(18),
              S(["Share 9, then 18, then 21 counters onto 3 plates.", "Count 1 plate each time: 3, 6, 7."], ["Draw a bar in 3 parts for each amount.", "Write the number in 1 part."],
                "“Share into 3 every time. 1 group is a third.”", [EG(3, 3), EG(3, 6), EG(3, 7)]),
              THD(21),
              S(["Put Saad's 12 counters on plates: 4 plates of 3.", "Move them onto 3 plates instead.", "Count 1 plate: 4."], ["Draw 3 circles. Share 12 dots into them.", "Count 1 circle."],
                "“A third needs 3 equal groups. Saad made 4 groups.”", [EG(3, 4), EG(4, 3)]),
              S(["Take 18 counters. Share them onto 3 plates: 6 each.", "1 plate is red: 6.", "Take the red plate away. Count the rest: 12."],
                ["Draw a bar of 18 in 3 parts: 6, 6, 6.", "Shade 1 part red.", "Add the other 2 parts: 6 + 6 = 12."], "“First find the third. Then find what is left.”",
                [EG(3, 6), {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [6, 12]}])],
    "exit": [THD(24), THD(18)],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 7.", steps=["Start at 8.", "Make 10: 8 + 2.", "5 more: 15."], point="8 + 7 is 10 + 5: we move 2 to make a ten.",
        ell="Frame: “8 + 7 = 15.”", tier2="Give 2 ten frames and counters.", watch="Answering 14. Response: “Start at 8, count on 7.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}],
        support=dict(concrete=["Put 8 counters in a ten frame.", "Add 7: 2 fill the frame, 5 go in the next.", "1 ten and 5: 15."], visual=["Draw a number line 8 to 15.", "Jump 2 to 10, then 5 to 15."],
                     say="“Fill the ten first, then count the rest.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 7, "to": 16, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count the money.", steps=["10, 20.", "Then 1 more: 21.", "Write 21."], point="Count the biggest coins first, then count on.",
        ell="Frame: “There is 21 dh.”", tier2="Give real or paper coins.", watch="Writing 3 (the number of coins). Response: “How much is each coin worth?”",
        tools=[{"k": "coins", "coins": [10, 10, 1]}],
        support=dict(concrete=["Lay the coins in order: 10, 10, 1.", "Touch and count on: 10, 20, 21."], visual=["Draw a number line 0 to 25.", "Jump 10, 10, then 1."],
                     say="“Each coin has its own value. We count on.”", tools=[{"k": "coins", "coins": [10, 10, 1]}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 21, "+1"]]}])),
    _gd(intro="In this box we read half past 3.", steps=["The long hand points to 6: half past.", "The short hand is past 3.", "Write 3."], point="At half past, the long hand has gone half way around from 12.",
        ell="Frame: “It is half past 3.”", tier2="Use a geared clock.", watch="Writing 6 (the long hand). Response: “The short hand tells the hour.”", tools=[{"k": "clock", "time": "3:30"}],
        support=dict(concrete=["Set a geared clock to 3 o'clock.", "Turn the long hand half way around to 6.", "The short hand moves half way to 4."], visual=["Draw a clock. Shade the half the long hand went around."],
                     say="“Half past 3 is half an hour after 3 o'clock.”", tools=[{"k": "clock", "time": "3:00", "to": "3:30"}])),
    _gd(intro="In this box we take 4 tens from 7 tens.", steps=["70 is 7 tens.", "Take away 4 tens.", "3 tens: 30."], point="7 tens take away 4 tens is 3 tens, like 7 − 4 = 3.",
        ell="Frame: “70 − 40 = 30.”", tier2="Give 7 ten rods.", watch="Writing 3. Response: “3 tens: how much is that?”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        support=dict(concrete=["Lay down 7 ten rods: 70.", "Take away 4 rods.", "Count the rods left in 10s: 30."], visual=["Draw a number line in 10s.", "Jump back 40 from 70."],
                     say="“7 − 4 = 3, so 7 tens − 4 tens = 3 tens.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[70, 30, "−40"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Thirds are Grade 2 (2.G.A.3); Grade 1 has halves and fourths (1.G.A.3)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '21 dh', '22 dh'], answer='21 dh', correct_when='Points to or taps 21 dh: 21 dh', tool={'k': 'coins', 'coins': [10, 10, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'clock', 'time': '3:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 − 40 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the bar split into thirds?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on each plate on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'counters'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ in each group.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'a third of 9 = ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 3, 9 and 3 (or holds up the cards): 3 in each group; a third of 9 is 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (5 in each part)', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'item': 'counters'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'array', 'rows': 3, 'cols': 4}),
        dict(mode='build', prompt='Share 6 counters into 3 equal groups.', correct_when='Builds it: 2', tool={'k': 'equalgroups', 'groups': 3, 'each': '?', 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A third of 12 is 4.', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'item': 'counters'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'array', 'rows': 3, 'cols': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='build', prompt='Use counters in equal groups to show them.', correct_when='Builds it: 6', tool={'k': 'equalgroups', 'groups': 3, 'each': '?', 'total': 18, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9: 3. 18: 6. 21: 7.', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'item': 'counters'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 7, 10], answer=7, correct_when='Points to or taps 7: b) 7', tool={'k': 'equalgroups', 'groups': 3, 'each': 7, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Saad made ___ groups.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'A third needs ___ groups.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'a third of 12 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 4, 3, 12 and 4 (or holds up the cards): 4 groups; 3 groups; a third of 12 is 4', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A third of ___ = ... red.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'A third of 18 = ___ red.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ − ... = ... balls are not red.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': '18 − ___ = ... balls are not red.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '18 − 6 = ___ balls are not red.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 18, 6, 18, 6 and 12 (or holds up the cards): A third of 18 = 6 red; 18 − 6 = 12 balls are not red', tool={'k': 'equalgroups', 'groups': 3, 'each': 6, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 3, 'each': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
    ],
})
