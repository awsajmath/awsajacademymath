"""Grade 1 · Find three-quarters.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 14 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Three quarters is 3 of 4 equal parts: share the amount into 4 equal groups, find 1
quarter (1 group), then count 3 of the groups (1 quarter of 8 is 2, so 3 quarters of 8 is 2 + 2 + 2 = 6). The pattern
1 quarter, 2 quarters, 3 quarters, 4 quarters of 8 is 2, 4, 6, 8. A second way: the whole subtract 1 quarter (3 quarters
of 40 = 40 − 10). 3 quarters of a number is greater than half of it. Fractions are always stacked. Pictures are our own
(counters on 4 plates, arrays in 4 equal rows, bar models). Test formats: 4-option multiple choice, True / False,
Explain why, a multi-step problem with a work grid. Year build yb69."""
import svg
from lessons import yes_no, lines
from defs._yb36 import (choices, N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, W, TF, pick, cbar, array,
                        loose, plates, numbar, mc, QUARTER, HALF, SF)

Q, H, TQ = QUARTER, HALF, SF(3, 4)
CT = lambda n: {"k": "counters", "n": n}
EG = lambda n, g: {"k": "equalgroups", "total": n, "groups": g}
BM = lambda t: {"k": "barmodel", "mode": "share", "total": t, "groups": 4, "each": t // 4}   # 27 Nov: pre-loaded (was a bare {"k": "barmodel"})
FB = lambda s: {"k": "fractionbar", "den": 4, "shaded": s}

WARM4 = [
    calc("8 + 6 =", "14", "Addition", "fluency"),
    # (was "a quarter of 8", the same as check A: page 1 had no room for both)
    Wm(wq("Find half of 10.", plates([5, 5], r=13)) + fr("half of 10 = {B}"), "5", "Half of 10 = ___", "Fractions", "last month"),
    calc("45 + 10 =", "55", "Place value", "last month"),
    calc("20 − 7 =", "13", "Subtraction", "last term"),
]

from defs._yb69 import unstack

L = dict(
    id="G1_Find_three_quarters", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "fractionbar", "barmodel", "array"],
    grade="Grade 1",
    title="Find three-quarters",
    ican="I can find three quarters of an amount.",
    ccss="3.NF.A.1",
    wrm="WRM Year 2 · Summer Block 1 · Step 14",
    prereq=[
        dict(q=wq("Share 8 into 4 equal groups.", svg.stack(loose(8, per=8, r=14), plates([0] * 4, empty=True), gap=14)) + fr("1 quarter of 8 = {B}"), a="2",
             slide="Share 8 into 4 equal groups. How many in each group?"),
        dict(q=wq("How many quarters are shaded?", numbar(4, shade=(0, 1, 2), w=300, h=70)) + fr("{B} quarters"), a="3 quarters",
             slide="How many quarters are shaded?"),
        dict(q=wq("Are the groups equal?", plates([3, 3, 2, 4], r=13)) + yes_no(), a="no", slide="Are the 4 groups equal?"),
    ],
    intro=dict(
        vocab=[("quarter", "one of 4 equal parts (a fourth)"), ("equal parts", "parts that are the same size"),
               ("whole", "all of it, every part together")],
        svg=plates([2, 2, 2, 2], ring=(0, 1, 2), r=15),
        rule="Share into 4 equal groups. 1 group is 1 quarter. 3 groups are 3 quarters.",
        stem="1 quarter of ___ is ___, so 3 quarters of ___ is ___.",
    ),
    ido=[
        dict(prompt="Find three quarters of 8.", svg=plates([2, 2, 2, 2], ring=(0, 1, 2), r=15),
             work=big(f"{Q} of 8 = {{B}}") + big(f"{TQ} of 8 = {{B}}"), a="2. 6 (2 + 2 + 2)."),
        dict(prompt="Find three quarters of 12. Use the bar model.", svg=numbar(4, ["3", "3", "3", "3"], whole=12, w=380, shade=(0, 1, 2)),
             work=big(f"{TQ} of 12 = {{B}}"), a="9 (3 + 3 + 3)"),
    ],
    wedo=[
        dict(prompt="Find three quarters of 16. Use the array.", svg=array(4, 4, split="rows", ring=(0, 3), r=12, gap=8),
             work=big(f"{Q} of 16 = {{B}}") + big(f"{TQ} of 16 = {{B}}"), a="4. 12."),
        dict(prompt="Ebtisam says: “Three quarters of 12 is 3.” Is Ebtisam right?", svg=plates([3, 3, 3, 3], r=13), work=yes_no() + lines(1),
             a="No. 3 is 1 quarter of 12. 3 quarters is 3 + 3 + 3 = 9."),
        dict(prompt="Find three quarters of 20. Write the number in each part.", svg=W(numbar(4, whole=20, w=380)), work=big(f"{TQ} of 20 = {{B}}"),
             a="5 in each part. 15."),
        dict(prompt="Find three quarters of 8. Circle the answer.", svg=None, work=mc("3", "6", "2", "8"), a="B. 6"),
    ],
    youdo=[
        dict(stars=1, prompt="Find three quarters of 4.", svg=svg.stack(loose(4, per=4, r=16), plates([0] * 4, empty=True), gap=14), work=big(f"{TQ} of 4 = {{B}}"), a="3"),
        dict(stars=1, prompt="Find three quarters of 8.", svg=svg.stack(loose(8, per=8, r=14), plates([0] * 4, empty=True), gap=14), work=big(f"{TQ} of 8 = {{B}}"), a="6"),
        dict(stars=1, prompt="Find three quarters of 12. Use the array.", svg=array(4, 3, split="rows", ring=(0, 3), r=14),
             work=big(f"{TQ} of 12 = {{B}}"), a="9"),
        dict(stars=2, prompt="Find three quarters of 24. Write the number in each part.", svg=W(numbar(4, whole=24, w=380)),
             work=big(f"{TQ} of 24 = {{B}}"), a="6 in each part. 18."),
        dict(stars=2, prompt="Complete the pattern for 8.", svg=None,
             work=big(f"{Q} of 8 = 2") + big(f"{SF(2, 4)} of 8 = {{B}}") + big(f"{TQ} of 8 = {{B}}"), a="4. 6."),
        dict(stars=2, prompt="Which is greater? Circle it.", svg=numbar(4, ["3", "3", "3", "3"], whole=12, w=340),
             work=fr(pick(f"{TQ} of 12", f"{H} of 12")), a="3 quarters of 12 (9 is greater than 6)."),
        dict(stars=3, prompt="1 quarter of 40 is 10. Find three quarters of 40. Explain how.", svg=numbar(4, ["10", None, None, None], whole=40, w=380),
             work=big(f"{TQ} of 40 = {{B}}") + lines(1), a="30. 10 + 10 + 10 = 30, or 40 − 10 = 30."),
        dict(stars=3, multistep=True, work=True,
             prompt="Sara has 16 dates. She eats three quarters of them. 1. How many does she eat? 2. How many are left?",
             a="1 quarter of 16 is 4. She eats 4 + 4 + 4 = 12. 16 − 12 = 4 are left."),
    ],
    exit=[
        dict(wide=True, prompt="Find three quarters of 8.", svg=plates([2, 2, 2, 2], r=14), work=big(f"{TQ} of 8 = {{B}}"), a="6"),
        dict(wide=True, prompt="Find three quarters of 20.", svg=W(numbar(4, whole=20, w=380)), work=big(f"{TQ} of 20 = {{B}}"), a="15"),
    ],
)
L["student_intro"] = "In this lesson we will find three quarters of an amount."
finish_warm(L, WARM4, "Number line for box 1; counters on 2 plates for box 2; tens and ones blocks for box 3; a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 14 · Find three-quarters"
L["guide_url"] = "https://drive.google.com/file/d/1C06hFsjvbbciRmH5DD82azoxTQYU2v6E/view"
L["guide"] = guide(
    one="To find 3 quarters of an amount, find 1 quarter first (share into 4 equal groups), then count 3 of the groups: “1 quarter of ___ is ___, so 3 quarters of ___ is ___.”",
    dnm="3 quarters is 3 of the 4 equal groups. Find 1 quarter first, then count 3 groups. Do not stop at 1 quarter; 3 quarters of a number is not always 3.",
    model="Counters shared onto 4 plates (or a bar model in 4 equal parts): ring 3 plates and count them.",
    avoid="Written division or number lines; use sharing into 4 equal groups.",
    strands=["addition (fluency)", "fractions (last month)", "place value (last month)", "subtraction (last term)"],
    checks=["Share 8 into 4 equal groups: 2 in each.", "3 of 4 equal parts shaded: 3 quarters.", "Groups of 3, 3, 2, 4 are not equal."],
    gate="if finding 1 quarter is not secure, share 8, then 12, into 4 equal groups and name 1 quarter first (instructional assistant pre-teach).",
    vocab=[("quarter", "one of 4 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "all of it")],
    words=["“How do you find 1 quarter? How can that help you find 3 quarters?”", "“How many equal groups do we need?”",
           "“How many groups do we count for 3 quarters?”", "“If you know 1 quarter, how do you find 3 quarters?”"],
    routine="Share into 4 equal groups → say “1 quarter is ___” → ring 3 groups → count them → say the stem.",
    route=["Recall: 3 quarters is 3 of 4 equal parts (shade a bar).", "Share the amount into 4 equal groups.", "1 quarter = 1 group.",
           "Count 3 groups for 3 quarters.", "Say the stem.", "Then: the pattern 2, 4, 6, 8, and whole subtract 1 quarter."],
    ido_watch=["<b>Stops at 1 quarter:</b> “That is 1 quarter. How many groups for 3 quarters?”", "<b>Says 3 quarters is always 3:</b> “3 groups of what? Count them.”"],
    talk="A shares the counters onto 4 plates and says “1 quarter is ___.” B rings 3 plates and says “3 quarters is ___.” Swap.",
    wedo_watch=["<b>Agrees with Ebtisam:</b> “3 is in 1 group. Count 3 groups.”", "<b>Groups not equal:</b> “Count each plate. Are they the same?”",
                "<b>Picks 3:</b> “3 quarters, not 3. Count 3 groups of 2.”"],
    stuck="Use real counters on 4 paper plates. Deal them one at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 4 plates on every table.",
    skip="Protect: share into 4, find 1 quarter, count 3 groups. Leave 3 quarters of 40 and Sara's dates (★★★) until this is secure.",
    exits=["3 quarters of 8 = 6.", "3 quarters of 20 = 15 (5 in each part)."],
    show="Show Ebtisam: “3 quarters of 12 is 3.” “What did Ebtisam find? What is 3 quarters?” (Ebtisam found 1 quarter. 3 quarters is 9.)",
    stems="“1 quarter of ___ is ___.” “3 quarters of ___ is ___.” “I find 1 quarter, then I count 3 groups.”",
    support="Counters, 4 paper plates, a bar model on the board, the array tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter, equal parts and whole.",
                      point="8 shared into 4 equal groups gives 2 in each: 1 quarter is 2. 3 quarters is 3 of those groups: 2 + 2 + 2 = 6.",
                      ell="Point to 1 plate: “1 quarter.” Ring 3 plates: “3 quarters.” Students echo.",
                      student="“1 quarter of 8 is 2, so 3 quarters of 8 is 6.” Choral, partner, alone.",
                      tier2="Deal 8 real counters onto 4 plates, one at a time. Then point to 3 plates and count.",
                      watch="Students who count all 8. Response: “3 quarters is 3 groups, not all 4.”")

attach(L, {
    "prereq": [
        N("In this problem we find a quarter.", "8 shared into 4 equal groups: 2 in each. 1 group is 1 quarter.", ["Deal 8 onto 4 plates.", "Count 1 plate: 2."],
          "Frame: “1 quarter of 8 is 2.”", "Use 8 counters and 4 plates.", "Writing 4 (half). Response: “4 groups, not 2.”", tools=[EG(8, 4)]),
        N("In this problem we count quarters.", "The bar has 4 equal parts. 3 are shaded: 3 quarters.", ["Count the shaded parts.", "Write 3."],
          "Frame: “3 quarters are shaded.”", "Touch each shaded part.", "Writing 4. Response: “Count only the shaded parts.”", tools=[FB(3)]),
        N("In this problem we check equal groups.", "Equal means the same in each group. 3, 3, 2, 4 are not the same.", ["Count each plate.", "Are they all the same? No."],
          "Frame: “The groups are not equal.”", "Count each plate aloud.", "Saying yes. Response: “Is 2 the same as 4?”",
          stuck="Gate: if finding 1 quarter is not secure, share 8 and 12 into 4 equal groups first.", tools=[CT(12)]),
    ],
    "ido": [
        N("In this problem we find 3 quarters of 8.", "4 equal groups of 2: 1 quarter is 2. 3 quarters is 3 groups: 2 + 2 + 2 = 6.",
          ["Share 8 into 4 groups.", "1 quarter is 2.", "Count 3 groups: 2, 4, 6."], "Frame: “1 quarter of 8 is 2, so 3 quarters of 8 is 6.”",
          "Use 8 counters on 4 plates.", "Writing 2. Response: “That is 1 quarter. Count 3 groups.”", say="“If you know 1 quarter, how do you find 3 quarters?”",
          tools=[EG(8, 4)]),
        N("In this problem we use a bar model.", "12 in 4 equal parts: 3 in each. 3 parts shaded: 3 + 3 + 3 = 9.", ["Each part is 3.", "Count 3 parts: 3, 6, 9."],
          "Frame: “3 quarters of 12 is 9.”", "Put 3 counters in each part.", "Writing 3. Response: “How many parts are shaded?”", say="“How many groups do we count?”",
          tools=[BM(12), EG(12, 4)]),
    ],
    "wedo": [
        N("In this problem we use an array.", "4 equal rows of 4: 1 quarter is 4. 3 rows are 4 + 4 + 4 = 12.", ["1 row is 1 quarter: 4.", "Count 3 rows: 4, 8, 12."],
          "Frame: “3 quarters of 16 is 12.”", "Cover 1 row with paper.", "Writing 16. Response: “Count only 3 rows.”", tools=[{"k": "array", "rows": 4, "cols": 4}]),
        N("In this problem we check Ebtisam.", "3 is 1 group: 1 quarter of 12. 3 quarters is 3 groups: 9.", ["Find 1 quarter: 3.", "Count 3 groups: 9.", "Ebtisam is not right."],
          "Frame: “Ebtisam is not right because 3 is 1 quarter.”", "Use 12 counters on 4 plates.", "Agreeing with Ebtisam. Response: “How many groups did Ebtisam count?”",
          tools=[EG(12, 4)]),
        N("In this problem we fill a bar model.", "20 in 4 equal parts: 5 in each. 3 parts: 15.", ["Share 20 into 4: 5.", "Write 5 in each part.", "Count 3 parts: 15."],
          "Frame: “3 quarters of 20 is 15.”", "Deal 20 counters into 4 parts.", "Writing 5. Response: “That is 1 part. Count 3.”", tools=[BM(20), EG(20, 4)]),
        N("In this problem we pick the answer.", "1 quarter of 8 is 2; 3 quarters is 6.", ["Find 1 quarter: 2.", "Count 3 groups: 6.", "Circle B."],
          "Read each choice aloud.", "Use counters.", "Picking 3. Response: “3 groups of 2.”", tools=[EG(8, 4)]),
    ],
    "youdo": [
        N("In this problem we find 3 quarters of 4.", "★ 1 in each group. 3 groups: 3.", ["1 quarter is 1.", "Count 3 groups."], "Frame: “3 quarters of 4 is 3.”",
          "4 counters on 4 plates.", "Writing 4. Response: “Count only 3 plates.”", tell="“Count the ringed plates.”", tools=[EG(4, 4)]),
        N("In this problem we find 3 quarters of 8.", "★ 2 in each group. 3 groups: 6.", ["1 quarter is 2.", "Count 3 groups: 2, 4, 6."], "Frame: “3 quarters of 8 is 6.”",
          "Counters on plates.", "Writing 2. Response: “That is 1 quarter.”", tell="“Count 3 groups, not 1.”", tools=[EG(8, 4)]),
        N("In this problem we use an array.", "★ 4 rows of 3: 1 quarter is 3. 3 rows: 9.", ["1 row is 3.", "Count 3 rows: 3, 6, 9."], "Frame: “3 quarters of 12 is 9.”",
          "Cover 1 row.", "Writing 12. Response: “Count 3 rows.”", tell="“1 row is 1 quarter.”", tools=[{"k": "array", "rows": 4, "cols": 3}]),
        N("In this problem we fill a bar model.", "★★ 24 in 4 equal parts: 6 in each. 3 parts: 18.", ["Share 24 into 4: 6.", "Write 6 in each part.", "Count 3 parts: 6, 12, 18."],
          "Frame: “3 quarters of 24 is 18.”", "Deal 24 counters.", "Writing 6. Response: “Count 3 parts.”", tell="“Find 1 part first.”", tools=[BM(24), EG(24, 4)]),
        N("In this problem we complete a pattern.", "★★ Each quarter of 8 is 2 more: 2, 4, 6, 8.", ["1 quarter: 2.", "2 quarters: 4.", "3 quarters: 6."],
          "Frame: “2 quarters of 8 is 4.”", "Ring 1, then 2, then 3 plates.", "Writing 3. Response: “Add 1 more group of 2.”", tell="“Each step adds 1 more group.”",
          tools=[EG(8, 4)]),
        N("In this problem we compare.", "★★ 3 quarters of 12 is 9. Half of 12 is 6. 9 is greater.", ["Find 3 quarters: 9.", "Find half: 6.", "Circle the greater."],
          "Frame: “3 quarters of 12 is greater than half of 12.”", "Use the bar: 3 parts and 2 parts.", "Circling half. Response: “3 parts or 2 parts?”",
          tell="“Work out both, then compare.”", tools=[FB(3)]),
        N("In this problem we explain how.", "★★★ 1 quarter is 10, so 3 quarters is 10 + 10 + 10 = 30. Or the whole subtract 1 quarter: 40 − 10 = 30.",
          ["Write 10 in each part.", "Count 3 parts.", "Write how."], "Frame: “I count 3 groups of 10.”", "Use tens rods.",
          "Writing 10. Response: “That is 1 quarter.”", tell="“There are 2 ways: add 3 groups or take 1 from the whole.”",
          reveals="Uses 1 quarter to find 3 quarters. Skip if overloaded.", tools=[BM(40), {"k": "bundles", "tens": 4, "ones": 0}]),
        N("In this problem we solve a 2-step problem.", "★★★ 1 quarter of 16 is 4. She eats 3 quarters: 12. Left: 16 − 12 = 4.",
          ["1. Find 3 quarters of 16.", "2. Subtract from 16."], "Frame: “She eats ___. ___ are left.”", "Use 16 counters on 4 plates.",
          "Stopping at 12. Response: “How many are left?”", tell="“Step 1: how many she eats. Step 2: how many are left.”",
          reveals="Uses 3 quarters in a story. Skip if overloaded.", tools=[EG(16, 4)]),
    ],
    "exit": [
        N("In this problem we find 3 quarters of 8.", "6.", ["1 quarter is 2. Count 3 groups."], "Read it aloud.", "Allow counters.",
          "Writing 2. Note it; reteach “count 3 groups”.", reveals="Finds 3 quarters with plates."),
        N("In this problem we find 3 quarters of 20.", "15.", ["5 in each part. Count 3 parts."], "Read it aloud.", "Allow counters.",
          "Writing 5. Note it for tomorrow.", reveals="Finds 3 quarters with a bar."),
    ],
})
finish(L)
unstack(L)


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, CNT, FB, ARR, COL  # noqa: E402
_SH4 = lambda n: {"k": "barmodel", "mode": "share", "total": n, "groups": 4, "each": n // 4}


def _tq(n, say=None, extra=None):
    """three quarters of n: share into 4 equal parts, take 3 of them."""
    q = n // 4
    return S([f"Count out {n} counters.", f"Share them into 4 cups: {q} in each.", f"Pour 3 cups together: {q} + {q} + {q} = {3 * q}."],
             [f"Draw a bar of {n} in 4 equal parts.", f"Write {q} in each part.", f"Shade 3 parts: {3 * q}."],
             say or f"“1 quarter of {n} is {q}. 3 quarters is 3 of those: {3 * q}.”", [_SH4(n), EQG(4, q, total=n), FB(4, 3)] + (extra or []))


add_support(L, {
    "prereq": [
        S(["Put out 4 cups.", "Deal 8 counters, 1 in each cup, again and again.", "Count 1 cup: 2."], ["Draw 4 circles.", "Draw dots 1 at a time until 8."], "“Share equally: 2 in each group.”",
          [_SH4(8), EQG(4, 2, total=8)]),
        S(["Fold a strip into 4 equal parts.", "Color 3 parts.", "Count the colored parts: 3 quarters."], ["Draw a bar in 4 parts.", "Shade 3."], "“3 of 4 equal parts: 3 quarters.”", [FB(4, 3)]),
        S(["Make the 4 groups with counters.", "Line them up in rows.", "The rows are not the same length: not equal."], ["Draw the 4 groups as rows.", "Compare the rows."],
          "“Equal groups have the same number.”", [CNT(12, rows=3)]),
    ],
    "ido": [
        _tq(8),
        _tq(12),
    ],
    "wedo": [
        S(["Make 16 counters in 4 rows of 4.", "1 row is 1 quarter: 4.", "Cover 1 row. 3 rows are left: 12."], ["Draw the 4 by 4 array.", "Ring 3 rows. Count: 12."],
          "“1 row is 1 quarter. 3 rows are 3 quarters.”", [ARR(4, 4), _SH4(16), FB(4, 3)]),
        _tq(12, say="“3 is only 1 quarter. 3 quarters is 3 + 3 + 3 = 9.”"),
        _tq(20),
        _tq(8, say="“1 quarter of 8 is 2. 3 quarters is 6.”"),
    ],
    "youdo": [
        _tq(4),
        _tq(8),
        S(["Make 12 counters in 4 rows of 3.", "1 row is 1 quarter: 3.", "3 rows: 9."], ["Draw the array.", "Ring 3 rows. Count: 9."], "“3 rows of 3: 9.”", [ARR(4, 3), _SH4(12), FB(4, 3)]),
        _tq(24),
        S(["Share 8 counters into 4 cups: 2 each.", "1 cup: 2. 2 cups: 4. 3 cups: 6."], ["Draw a bar of 8 in 4 parts.", "Shade 1, then 2, then 3 parts."], "“Add 1 quarter each time: 2, 4, 6.”",
          [_SH4(8), FB(4, 3)]),
        S(["Share 12 into 4 cups. 3 cups: 9.", "Share 12 into 2 cups. 1 cup: 6.", "9 is more than 6."], ["Draw 2 bars of 12.", "Shade 3 quarters of one and 1 half of the other."],
          "“Work out both. Then compare.”", [_SH4(12), {"k": "barmodel", "mode": "share", "total": 12, "groups": 2, "each": 6}, FB(4, 3)]),
        S(["Share 4 rods (40) into 4 cups: 1 rod (10) each.", "3 cups: 30."], ["Draw a bar of 40 in 4 parts. Write 10 in each.", "Shade 3: 30."], "“1 quarter is 10. 3 quarters: 30.”",
          [_SH4(40), BUN(40), FB(4, 3)]),
        _tq(16, say="“1 quarter is 4. She eats 3 quarters: 12. 1 quarter is left: 4.”", extra=[COL("-", 16, 12)]),
    ],
    "exit": [
        _tq(8),
        _tq(20),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 6.", ["Show 8 on a ten frame.", "Move 2 from the 6 to fill it.", "10 and 4 is 14."], "Make 10 first: 6 is 2 and 4.",
      "Frame: “8 + 6 = ___.”", "Use two ten frames.", "Writing 13 or 15. Response: “Fill the frame. How many are left?”", [TF(8, 6)],
      S(["Put 8 and 6 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 4 is 14."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 4 more."],
        "“Make 10. 10 and 4 is 14.”", [TF(8, 6), NL(0, 20, [8, 10, "+2"], [10, 14, "+4"])])),
    W("In this box we find half of 10.", ["Share 10 into 2 equal groups.", "Each group has 5.", "Write 5."], "Half means 2 equal groups.",
      "Frame: “Half of 10 is ___.”", "Share 10 counters onto 2 plates.", "Writing 8 (took 2). Response: “2 equal groups. Share them.”", [EQG(2, 5, total=10)],
      S(["Share 10 counters onto 2 plates.", "Count 1 plate: 5."], ["Draw 2 circles.", "Deal 10 dots: 5 each."], "“Half of 10 is 5.”", [EQG(2, 5, total=10), FB(2, 1)])),
    W("In this box we add 10 to 45.", ["45 is 4 tens and 5 ones.", "Add 1 ten: 5 tens.", "Write 55."], "10 more: the tens digit goes up 1.",
      "Frame: “10 more than 45 is ___.”", "Build 45 and add 1 rod.", "Writing 46 (1 more). Response: “10 more is 1 more ten.”", [BUN(45), HUND([45, 55])],
      S(["Build 45 with rods and cubes.", "Add 1 rod. Count: 55."], ["Find 45 on a hundred square.", "Go down 1 row: 55."], "“10 more: 1 more ten.”", [BUN(55), HUND([45, 55])])),
    W("In this box we take 7 from 20.", ["20 is 2 full ten frames.", "Take 7 from one frame: 3 left.", "10 and 3 is 13."], "Take from one ten: 10 − 7 = 3, so 20 − 7 = 13.",
      "Frame: “20 − 7 = ___.”", "Use two full ten frames.", "Writing 27 (added). Response: “Take away means fewer.”", [TF(10, 10), NL(0, 20, [20, 13, "−7"])],
      S(["Fill 2 ten frames.", "Take 7 off one frame. Count what is left: 13."], ["Draw a number line 0 to 20.", "Jump back 7 from 20."], "“10 take 7 is 3. So 20 take 7 is 13.”",
        [TF(10, 10), NL(0, 20, [20, 13, "−7"])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Three quarters (a non-unit fraction) is Grade 3 (3.NF.A.1); Grade 1 names halves and quarters of shapes (1.G.A.3)."


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}],
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "hundred", "shade": [45, 55]}, {"k": "base10", "a": 45, "b": 10, "op": "+", "cols": ["T", "O"], "answer": 55}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 10}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 13, "−7"]]}, {"k": "partwhole", "whole": 20, "parts": [7, "?"], "answer": 13}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 8, "groups": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "counters", "n": 12}, {"k": "tenframe", "count": 12, "frames": 2}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 8, "groups": 4}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 12, "groups": 4}],
    ],
    "wedo": [
        [{"k": "array", "rows": 4, "cols": 4}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": 4}, {"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 12, "groups": 4}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 20, "groups": 4}],
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 8, "groups": 4}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": 4, "groups": 4, "each": 1}, {"k": "sharemat", "total": 4, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 4, "groups": 4}],
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 8, "groups": 4}],
        [{"k": "array", "rows": 4, "cols": 3}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}, {"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 24, "groups": 4}],
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 8, "groups": 4}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}],
        [{"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10}, {"k": "sharemat", "total": 40, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 10, "total": 40}],
        [{"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": 4}, {"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}, {"k": "equalgroups", "total": 16, "groups": 4}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "base10", "a": 45, "b": 10, "op": "+", "cols": ["T", "O"], "answer": 55}, {"k": "hundred", "shade": [45, 55]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 10}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[20, 13, "−7"]]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "counters", "n": 12, "rows": 3}, {"k": "counters", "n": 12}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}),
    ],
    "wedo": [
        ({"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "array", "rows": 4, "cols": 4}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 4, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 4, "groups": 4, "each": 1}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "array", "rows": 4, "cols": 3}),
        ({"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": 3}),
        ({"k": "sharemat", "total": 40, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10}),
        ({"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": 4}),
    ],
    "exit": [
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": 2}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 6 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 10 with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 − 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 10}),
    ],
    "prereq": [
        dict(mode='build', prompt='Share 8 into 4 equal groups, using cubes on the bar model.', correct_when='Builds it: 2', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many quarters on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no', tool={'k': 'counters', 'n': 12}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a quarter of 8 = ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'three quarters of 8 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 2, 6, 2, 2 and 2 (or holds up the cards): 2. 6 (2 + 2 + 2).', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 (3 + 3 + 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'a quarter of 16 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'three quarters of 16 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 4 and 12 (or holds up the cards): 4. 12.', tool={'k': 'array', 'rows': 4, 'cols': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ebtisam right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 3 is 1 quarter of 12. 3 quarters is 3 + 3 + 3 = 9.', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 in each part. 15.', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 4, 'each': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 6, 2, 8], answer=6, correct_when='Points to or taps 6: B. 6', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'share', 'total': 4, 'groups': 4, 'each': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'array', 'rows': 4, 'cols': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 in each part. 18.', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 4, 'each': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'two quarters of 8 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'three quarters of 8 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 4 and 6 (or holds up the cards): 4. 6.', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters of 12 (9 is greater than 6).', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 after the steps: 30. 10 + 10 + 10 = 30, or 40 − 10 = 30.', tool={'k': 'barmodel', 'mode': 'share', 'total': 40, 'groups': 4, 'each': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 after the steps: 1 quarter of 16 is 4. She eats 4 + 4 + 4 = 12. 16 − 12 = 4 are left.', tool={'k': 'barmodel', 'mode': 'share', 'total': 16, 'groups': 4, 'each': 4}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 4, 'each': 5}),
    ],
})
