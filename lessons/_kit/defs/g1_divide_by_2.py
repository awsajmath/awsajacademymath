"""G1 · Divide by 2. Support block lesson (G1 W30; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 (Multiplication and division) Step 10 teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: counters ringed in
groups of 2 (grouping), plates with 2 equal shares (sharing), arrays with 2 rows, number lines with jumps of 2.
Only exact division by 2 (no remainders, no formal short division), as WRM. Year build yb61 (25 Nov)."""
import svg
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach, finish_warm,
                        guide, gd, pick, lines)
from defs._yb61_c import track, ring_grid, loose, plates, array, empty_plates, jline, RED, BLU, GRN, YEL

TR = lambda cells: track(cells)
GRP = lambda total: {"k": "barmodel", "mode": "group", "total": total, "each": 2, "groups": total // 2}
SHR = lambda total: {"k": "barmodel", "mode": "share", "total": total, "groups": 2, "each": total // 2}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
NL = lambda to, n=None: {"k": "numberline", "from": 0, "to": to, "step": 1, "labels": [v for v in range(0, to + 1, 2)],
                         "jumps": [[i * 2, i * 2 + 2, "2"] for i in range(n if n is not None else to // 2)]}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
C = lambda e: dict(prompt="", work=f'<p class="big">{e}</p>', calc=True)

WARM4 = [
    calc("5 × 2 =", "10", "Multiply", "last week"),
    Wm(f'Count in 2s. Write the missing numbers.{vis(TR(["2", "4", "6", "", "10", ""]))}', "8, 12",
       "Count in 2s: 2, 4, 6, ___, 10, ___", "Counting", "last month"),
    calc("8 + 7 =", "15", "Add", "fluency"),
    calc("43 + 20 =", "63", "Add", "last term"),
]

L = dict(
    id="G1_Divide_by_2", warm_h=30, check_h=46,
    tools=["equalgroups", "barmodel", "numberline", "array", "counters"],
    grade="Grade 1",
    title="Divide by 2",
    ican="I can divide by 2. I can make groups of 2 or share into 2 equal groups.",
    ccss="2.OA.C.3, 3.OA.A.2",
    wrm="WRM Year 2 · Spring Block 2 · Step 10",
    prereq=[
        dict(q=f'Count in 2s.{vis(TR(["0", "2", "4", "", "8"]))}', a="6", slide="Count in 2s: 0, 2, 4, ___, 8"),
        dict(q=big("6 × 2 = {B}"), a="12", slide="6 × 2 = ___"),
        dict(q=f'Are these groups of 2?{vis(uniq(ring_grid(8, 2, 4, s=40)))}{pick("Yes", "No")}', a="Yes", slide="8 counters in rings. Are these groups of 2?"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups: ÷"), ("grouping", "make groups of 2"), ("sharing", "split into 2 equal groups")],
        svg=svg.side_by_side(ring_grid(8, 2, 4, s=34), plates(2, 4, r=12)),
        rule="8 ÷ 2 = 4. Grouping: 4 groups of 2. Sharing: 2 groups of 4. Both give 4.",
        stem="___ ÷ 2 = ___. There are ___ equal groups of ___.",
    ),
    ido=[
        dict(prompt="8 apples. 2 apples go in each bag. How many bags?", svg=uniq(ring_grid(8, 2, 2, s=48)),
             work=frs("There are {B} groups of 2.", "8 ÷ 2 = {B}"), a="4 groups of 2. 8 ÷ 2 = 4 bags."),
        dict(prompt="6 children. They make 2 equal teams. How many in each team?", svg=uniq(svg.stack(loose(6, per_row=6, s=44, write=False), empty_plates(2, r=80), gap=24)),
             work=frs("There are {B} in each team.", "6 ÷ 2 = {B}"), a="3 in each team. 6 ÷ 2 = 3."),
    ],
    wedo=[
        dict(wide=True, prompt="Count the jumps of 2. How many jumps to 12?", svg=uniq(jline(12, 2, 6, w=420, fs=32)),
             work=fr("12 ÷ 2 = {B}"), a="6 jumps. 12 ÷ 2 = 6."),
        dict(wide=True, prompt="Circle groups of 2. How many groups?", svg=uniq(loose(14, per_row=7)),
             work=fr("14 ÷ 2 = {B}"), a="7 groups of 2. 14 ÷ 2 = 7."),
        dict(prompt="Use the array. Complete.", svg=uniq(array(2, 5, r=18, gap=48, color=RED)),
             work=frs("2 × 5 = {B}", "10 ÷ 2 = {B}"), a="2 × 5 = 10. 10 ÷ 2 = 5."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="12 cherries. 2 in each group. How many groups?", svg=uniq(loose(12, per_row=6, s=40, col=RED)),
             work=frs("There are {B} groups.", "12 ÷ 2 = {B}"), a="6 groups. 12 ÷ 2 = 6."),
        dict(stars=1, wide=True, prompt="Share 10 counters onto 2 plates. Draw them.", svg=uniq(empty_plates(2, r=90)),
             work=fr("10 ÷ 2 = {B}"), a="5 on each plate. 10 ÷ 2 = 5."),
        dict(stars=1, a="3", **C("6 ÷ 2 =")),
        dict(stars=2, prompt="Use the array. Complete.", svg=uniq(array(2, 8, r=15, gap=40, color=BLU)),
             work=frs("{B} × 2 = 16", "16 ÷ 2 = {B}"), a="8 × 2 = 16. 16 ÷ 2 = 8."),
        dict(stars=2, wide=True, prompt="Draw jumps of 2 from 0 to 18. Count the jumps.", svg=W(uniq(jline(18, 2, 0, w=560))),
             work=fr("18 ÷ 2 = {B}"), a="9 jumps. 18 ÷ 2 = 9."),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("10 ÷ 2 = 5", "14 ÷ 2 = 6", "20 ÷ 2 = 10"),
             a="True. False (14 ÷ 2 = 7). True."),
        dict(stars=3, prompt="Wafa says: “I know 9 × 2 = 18. So 18 ÷ 2 = 9.” Is Wafa right? Explain why.",
             work=fr(pick("Yes", "No")) + lines(2), a="Yes. 9 groups of 2 make 18, so 18 in groups of 2 is 9 groups."),
        dict(stars=3, work=True, multistep=True, prompt="Joud has 10 grapes. Mo has 6 grapes. They put all the grapes in pairs. How many pairs?",
             a="10 + 6 = 16. 16 ÷ 2 = 8 pairs."),
    ],
    exit=[
        dict(prompt="Find 16 ÷ 2. Show jumps of 2 or a 2 times fact.", work=fr("16 ÷ 2 = {B}"), a="8"),
        dict(prompt="10 counters. 2 equal groups. How many in each group? Circle grouping or sharing.", svg=uniq(svg.stack(loose(10, per_row=10, s=34, write=False), empty_plates(2, r=80), gap=24)),
             work=fr("There are {B} in each group.") + fr(pick("grouping", "sharing")), a="5 in each group. Sharing."),
    ],
)
L["student_intro"] = "In this lesson we will divide by 2. We make groups of 2, or we share into 2 equal groups."

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 10 · Divide by 2"
L["guide_url"] = "https://drive.google.com/file/d/1h0KUicZAveF5lK1QiY-W7dggrN1eCH_5/view"
L["guide"] = guide(
    one="Dividing by 2 undoes multiplying by 2, and ÷ 2 can mean making groups of 2 or sharing into 2 equal groups: “___ ÷ 2 = ___. There are ___ equal groups of ___.”",
    dnm="÷ 2 is the inverse of × 2. The same fact can be grouping (7 groups of 2) or sharing (2 groups of 7). Say which number is the groups and which is in each.",
    model="Counters in groups of 2, then an array with 2 rows, then a number line with jumps of 2.",
    avoid="Remainders and formal short division. Saying ÷ 2 means “take away 2”.",
    strands=["multiply (last week)", "count in 2s (last month)", "add facts (fluency)", "add tens (last term)"],
    checks=["Count in 2s: 6.", "6 × 2 = 12.", "Counters ringed in 2s: yes, groups of 2."],
    gate="if counting in 2s or 2 times facts are not secure, stay here. Count pairs of counters aloud: 2, 4, 6 (instructional assistant pre-teach).",
    vocab=[("divide", "split into equal groups: ÷"), ("grouping", "make groups of 2"), ("sharing", "split into 2 equal groups")],
    words=["“Is this sharing or grouping? How do you know?”", "“How many groups of 2?”", "“How many in each group?”",
           "“You know 12 × 2 = 24. So what is 24 ÷ 2?”"],
    routine="See it, touch it, say it, write it: move the counters, say the stem, then write ___ ÷ 2 = ___.",
    route=["Count in 2s; 2 times facts.", "Grouping: apples into bags of 2.", "Sharing: children into 2 teams.",
           "Same fact, 2 meanings.", "Array with 2 rows: 10 ÷ 2.", "Number line: jumps of 2.", "Use a known 2 times fact."],
    ido_watch=["<b>Mixes up 2 groups and groups of 2:</b> “Show both with counters. What does the 2 mean here?”",
               "<b>Writes the total as the answer:</b> “How many GROUPS? Count the rings.”"],
    talk="Partner A shares 10 counters into 2 groups. Partner B makes groups of 2. Both say “10 ÷ 2 = 5.” What is the same? What is different?",
    wedo_watch=["<b>Counts the numbers, not the jumps:</b> “Touch each jump: 1, 2, 3.”", "<b>Says ÷ 2 is take away 2:</b> “Dividing makes equal groups. Model it with cubes.”"],
    stuck="Give counters and a 2-part mat. Share one by one, then count each part.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, a 0 to 24 number line and 2-part mats on the tables. Read each question aloud. The ★★★ grapes problem has grid paper.",
    skip="Protect: ÷ 2 as grouping and as sharing with counters, and the link to × 2. Leave the number line and the ★★★ problems until the counters model is secure.",
    exits=["16 ÷ 2 = 8: divides by 2 and shows a method.", "10 into 2 equal groups: 5 each, sharing. Tells sharing from grouping."],
    show="Show 7 × 2 = 14. “So what is 14 ÷ 2? How do you know?” (7: the 2 times fact goes back.)",
    stems="“___ ÷ 2 = ___.” “There are ___ equal groups of ___.” “It is grouping: I made groups of 2.” “It is sharing: I shared into 2 groups.”",
    support="Counters, cubes, 2-part mats, a 0 to 24 number line, the array tool.",
)
finish_warm(L, WARM4, "Counters in pairs for box 1; point along the track for box 2; a number line for boxes 3 and 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, grouping and sharing.",
                      point="Divide means split into equal groups. 8 ÷ 2 = 4 two ways: 4 groups of 2 (grouping) or 2 groups of 4 (sharing). The model shows why both give 4.",
                      ell="Show ÷ and say “divide”. Hand motion: cut the air in 2 for sharing; scoop 2 at a time for grouping. Echo each word.",
                      student="“8 ÷ 2 = 4. There are 4 equal groups of 2.” Choral, partner, alone.",
                      tier2="Real counters: make groups of 2, then share the same 8 onto 2 plates. Keep both on the table.",
                      watch="“2 groups” and “groups of 2” mixed up. Response: “Is the 2 the number of groups or the number in each?”")

attach(L, {
    "prereq": [
        N("In this problem we count in 2s.", "Counting in 2s counts groups of 2: we use it to divide.", ["Say 0, 2, 4.", "The next is 6.", "Then 8."],
          "Clap on each number.", "Point along the track.", "Writing 5. Response: “Jump 2, not 1.”", tools=[{"k": "numbertrack", "from": 0, "to": 20, "hide": [6]}]),
        N("In this problem we use a 2 times fact.", "6 groups of 2 is 12. We will use this fact to divide.", ["6 groups of 2.", "Count in 2s 6 times.", "12."],
          "Frame: “6 × 2 = ___.”", "Count 6 pairs of cubes.", "Writing 8 (added). Response: “6 GROUPS of 2.”", tools=[EG(6, 2)]),
        N("In this problem we check groups of 2.", "Each ring has 2 counters, so these are groups of 2.", ["Look at one ring.", "Count: 2.", "Check every ring."],
          "Frame: “Each group has ___.”", "Touch each ring.", "Counting all 8. Response: “Count in ONE ring.”",
          stuck="Gate: if counting in 2s is not secure, count pairs of counters before the lesson.", tools=[EG(4, 2)]),
    ],
    "ido": [
        N("In this problem we put 8 apples in bags of 2.", "Grouping: 8 ÷ 2 asks how many groups of 2 make 8. Each ring is a bag.",
          ["2 in each bag: ring 2.", "Ring 2 more until none are left.", "Count the rings: 4.", "8 ÷ 2 = 4 bags."],
          "Frame: “There are 4 equal groups of 2.” Show ÷ and say “divide”.", "Real counters: make groups of 2, then count the groups.",
          "Writing 2 (the group size). Response: “How many GROUPS? Count the rings.”", say="“8 in groups of 2 makes 4 groups.”", tools=[GRP(8), EG(4, 2)]),
        N("In this problem we share 6 children into 2 teams.", "Sharing: give 1 to each team in turn until none are left. Each team gets 3.",
          ["Give 1 to each team.", "Again. Again.", "Count 1 team: 3.", "6 ÷ 2 = 3."],
          "Frame: “There are 3 in each team.”", "Share 6 counters onto a 2-part mat one at a time.",
          "Counting both teams (6). Response: “How many in EACH team?”", say="“6 shared into 2 equal teams is 3 each.”", tools=[SHR(6)]),
    ],
    "wedo": [
        N("In this problem we count jumps of 2.", "Each jump is a group of 2. 6 jumps reach 12, so 12 ÷ 2 = 6.", ["Start at 0.", "Touch each jump: 1, 2 ... 6.", "12 ÷ 2 = 6."],
          "Frame: “There are 6 jumps of 2.”", "Jump a finger along the line.", "Counting the numbers 2, 4, 6. Response: “Count the jumps, not the numbers.”", tools=[NL(12)]),
        N("In this problem we circle groups of 2.", "14 in groups of 2 makes 7 groups.", ["Circle 2 counters.", "Circle 2 more.", "Count the circles: 7."],
          "Frame: “There are 7 groups of 2.”", "Move real counters into pairs.", "Missing a counter. Response: “Cross out each one you circle.”", tools=[GRP(14)]),
        N("In this problem we use an array.", "2 rows of 5 is 10, so 10 split into 2 rows is 5 in each row: ÷ 2 undoes × 2.",
          ["Count the rows: 2.", "Count 1 row: 5.", "2 × 5 = 10.", "10 ÷ 2 = 5."],
          "Frame: “2 × 5 = 10, so 10 ÷ 2 = 5.”", "Build the array with counters; cover 1 row.",
          "Writing 2. Response: “How many in each row?”", say="“What is the same? What is different?”", tools=[AR(2, 5)]),
    ],
    "youdo": [
        N("In this problem we count groups of 2.", "★ 6 rings of 2 make 12.", ["Count the rings.", "Write the groups.", "Write 12 ÷ 2."], "Frame: “There are ___ groups.”",
          "Touch each ring.", "Writing 2. Response: “How many rings?”", tell="“Count the rings, not the cherries.”", tools=[GRP(12)]),
        N("In this problem we share onto 2 plates.", "★ Give 1 to each plate in turn: 5 each.", ["Draw 1 dot on each plate.", "Repeat until you draw 10.", "Count 1 plate."],
          "Frame: “There are ___ on each plate.”", "Share 10 real counters first.", "Unequal plates. Response: “Are the groups equal?”", tell="“1 for you, 1 for you.”", tools=[SHR(10)]),
        N("In this problem we divide 6 by 2.", "★ 3 × 2 = 6, so 6 ÷ 2 = 3.", ["Count in 2s to 6.", "Count the 2s: 3."], "Frame: “6 ÷ 2 = ___.”",
          "Use 6 counters.", "Writing 4 (took away 2). Response: “Make groups of 2.”", tell="“Count in 2s.”", tools=[EG(3, 2)]),
        N("In this problem we use an array.", "★★ 8 columns of 2 make 16, so 16 ÷ 2 = 8.", ["Count 1 row: 8.", "8 × 2 = 16.", "16 ÷ 2 = 8."], "Frame: “___ × 2 = 16, so 16 ÷ 2 = ___.”",
          "Cover 1 row.", "Writing 2. Response: “How many in each row?”", tell="“2 rows: count 1 row.”", tools=[AR(2, 8)]),
        N("In this problem we draw jumps of 2.", "★★ 9 jumps of 2 reach 18.", ["Start at 0.", "Draw a jump to 2, then 4 ...", "Stop at 18.", "Count the jumps."],
          "Frame: “There are ___ jumps.”", "Count in 2s aloud as you draw.", "Counting the numbers. Response: “Count the jumps.”", tell="“Each jump is 2.”", tools=[NL(18, 0)]),
        N("In this problem we check 3 equations.", "★★ 10 ÷ 2 = 5 true; 14 ÷ 2 = 7, so 6 is false; 20 ÷ 2 = 10 true.", ["Read one equation.", "Check it with a 2 times fact.", "Circle True or False."],
          "Teach True = right, False = not right.", "Use counters for 14.", "Circling True for 14 ÷ 2 = 6. Response: “6 × 2 = ?”", tell="“Check with a 2 times fact.”", tools=[EG(7, 2)]),
        N("In this problem we explain why.", "★★★ 9 groups of 2 make 18, so 18 in groups of 2 makes 9 groups: × 2 and ÷ 2 undo each other.",
          ["Read what Wafa says.", "Check: 9 × 2 = 18.", "Circle Yes.", "Write: “9 groups of 2 make 18.”"], "Frame: “Wafa is right because ___.”",
          "Build 9 pairs of cubes.", "Saying no. Response: “Count the pairs.”", tell="“Use the 2 times fact.”", reveals="Links ÷ 2 to × 2. Skip if overloaded.", tools=[AR(2, 9)]),
        N("In this problem we solve a 2-step problem.", "★★★ First add the grapes: 16. Then make pairs: 16 ÷ 2 = 8.",
          ["Step 1: 10 + 6 = 16.", "Step 2: 16 ÷ 2 = 8.", "Write 8 pairs."], "Frame: “There are ___ grapes. There are ___ pairs.”",
          "Draw dots on the grid; ring the pairs.", "Dividing 10 only. Response: “ALL the grapes. Add first.”",
          tell="“Step 1: add. Step 2: make pairs.”", reveals="Two steps. Skip if overloaded.", tools=[GRP(16)]),
    ],
    "exit": [
        N("In this problem we divide 16 by 2.", "8: 8 × 2 = 16.", ["Jumps of 2 or the 2 times fact."], "Read the question aloud.", "Read aloud.",
          "Writing 14 (take away 2). Note it; reteach with counters.", reveals="Divides by 2 and shows a method."),
        N("In this problem we share 10 into 2 groups.", "5 in each group. It is sharing.", ["Count 1 plate.", "2 equal groups: sharing."], "Read the question aloud.", "Read aloud.",
          "Circling grouping. Note it for tomorrow.", reveals="Tells sharing from grouping."),
    ],
})
big_boxes(L)
finish(L)


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, ARR, COL  # noqa: E402
_J2 = lambda n: NL(0, n, *[[i, i + 2, "2"] for i in range(0, n, 2)], labels=list(range(0, n + 1, 2)))
_GRP = lambda n: {"k": "barmodel", "mode": "group", "total": n, "each": 2, "groups": n // 2}
_SHR = lambda n: {"k": "barmodel", "mode": "share", "total": n, "groups": 2, "each": n // 2}


def _pairs(n, thing="counters", say=None):
    """how many groups of 2 in n."""
    return S([f"Count out {n} {thing}.", "Put them in pairs: 2 in each group.", f"Count the pairs: {n // 2}."], [f"Draw {n} dots.", f"Ring 2 at a time. Count the rings: {n // 2}."],
             say or f"“{n} ÷ 2 = {n // 2}. There are {n // 2} groups of 2.”", [EQG(n // 2, 2, total=n), _J2(n)])


def _share(n, thing="counters", into="plates", say=None):
    """share n into 2 equal groups."""
    return S([f"Put out 2 {into}.", f"Deal {n} {thing} one at a time: 1 for you, 1 for you.", f"Count 1 {into[:-1]}: {n // 2}."], ["Draw 2 circles.", f"Draw 1 dot in each, again and again, until {n}."],
             say or f"“Share equally. Each gets {n // 2}.”", [_SHR(n), EQG(2, n // 2, total=n)])


add_support(L, {
    "prereq": [
        S(["Put out pairs of socks (or cubes).", "Count each pair: 2, 4, 6, 8."], ["Draw jumps of 2 on a number line.", "Fill in 6."], "“2 more each time.”", [_J2(8), HUND([2, 4, 6, 8])]),
        S(["Make 6 pairs of cubes.", "Count in 2s: 2, 4, 6, 8, 10, 12."], ["Draw 6 rings with 2 dots in each.", "Count in 2s: 12."], "“6 groups of 2 is 12.”", [EQG(6, 2, total=12), _J2(12)]),
        S(["Put 8 counters in rings of 2.", "Check each ring: 2, 2, 2, 2.", "All the same: equal groups."], ["Draw the rings.", "Write 2 in each ring."], "“Every ring has 2. Equal groups.”",
          [EQG(4, 2, total=8)]),
    ],
    "ido": [
        _pairs(8, "apples", say="“8 apples, 2 in each bag: 4 bags.”"),
        _share(6, "children (counters)", "teams", say="“6 shared into 2 teams: 3 in each.”"),
    ],
    "wedo": [
        S(["Make a floor number line.", "Jump 2 at a time from 0 to 12.", "Count the hops: 6."], ["Draw jumps of 2 from 0 to 12.", "Count the jumps."], "“6 jumps of 2 make 12.”", [_J2(12), EQG(6, 2, total=12)]),
        _pairs(14),
        S(["Make 2 rows of 5 counters.", "2 × 5 = 10.", "10 in 2 rows: 5 in each row."], ["Draw the array: 2 rows of 5.", "Count 1 row: 5."], "“2 × 5 = 10, so 10 ÷ 2 = 5.”", [ARR(2, 5), _SHR(10)]),
    ],
    "youdo": [
        _pairs(12, "cherries (counters)", say="“12 cherries, 2 in each group: 6 groups.”"),
        _share(10),
        _pairs(6),
        S(["Make 2 rows of 8 counters.", "Count all: 16.", "1 row has 8."], ["Draw the array: 2 rows of 8.", "Count 1 row: 8."], "“8 × 2 = 16, so 16 ÷ 2 = 8.”", [ARR(2, 8), _SHR(16)]),
        S(["Make a floor number line.", "Jump 2 at a time from 0 to 18.", "Count the hops: 9."], ["Draw jumps of 2 from 0 to 18.", "Count the jumps."], "“9 jumps of 2 make 18.”", [_J2(18), EQG(9, 2, total=18)]),
        S(["Share 10 counters into 2 groups: 5.", "Share 14: 7, not 6.", "Share 20: 10."], ["Draw 2 circles for each.", "Deal dots 1 at a time. Count 1 circle."], "“Share it out to check each one.”",
          [_SHR(14), EQG(2, 7, total=14), _SHR(20)]),
        S(["Make 9 pairs of cubes: 18.", "Now put 18 cubes back in pairs: 9 pairs."], ["Draw an array: 2 rows of 9.", "Read it both ways: 9 × 2 = 18 and 18 ÷ 2 = 9."],
          "“Multiply and divide use the same fact.”", [ARR(2, 9), EQG(9, 2, total=18)]),
        S(["Put out 10 grapes and 6 grapes (counters).", "Push them together: 16.", "Put them in pairs: 8."], ["Draw 16 dots.", "Ring 2 at a time: 8 rings."], "“Add first. Then make pairs.”",
          [_GRP(16), COL("+", 10, 6)]),
    ],
    "exit": [
        _pairs(16, say="“16 in 2s: 8 jumps. 8 × 2 = 16.”"),
        _share(10, "counters", "groups", say="“Share 10 into 2 equal groups: 5. This is sharing.”"),
    ],
})

warm_guides(L, [
    W("In this box we find 5 groups of 2.", ["5 × 2 means 5 groups of 2.", "Count in 2s: 2, 4, 6, 8, 10.", "Write 10."], "5 groups of 2 is 10.",
      "Frame: “5 groups of 2 is ___.”", "Make 5 pairs of cubes.", "Writing 7 (added). Response: “5 groups of 2. Count in 2s.”", [EQG(5, 2, total=10), _J2(10)],
      S(["Make 5 pairs of cubes.", "Count in 2s: 10."], ["Draw 5 rings with 2 dots.", "Count in 2s."], "“5 groups of 2 is 10.”", [EQG(5, 2, total=10)])),
    W("In this box we count in 2s.", ["Say 2, 4, 6.", "Add 2 each time.", "The missing numbers are 8 and 12."], "Counting in 2s: 2 more each time.",
      "Frame: “After 6 comes ___.”", "Count pairs of cubes.", "Writing 7 or 11. Response: “We count in 2s.”", [_J2(12), HUND([2, 4, 6, 8, 10, 12])],
      S(["Put out pairs of cubes.", "Count each pair: 2, 4, 6, 8, 10, 12."], ["Draw jumps of 2 on a number line.", "Write each number."], "“2 more each time.”", [_J2(12)])),
    W("In this box we add 8 and 7.", ["Show 8 on a ten frame.", "Move 2 from the 7 to fill it.", "10 and 5 is 15."], "Make 10 first: 7 is 2 and 5.",
      "Frame: “8 + 7 = ___.”", "Use two ten frames.", "Writing 14 or 16. Response: “Fill the frame. How many are left?”", [TF(8, 7)],
      S(["Put 8 and 7 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 5 is 15."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 5 more."],
        "“Make 10. 10 and 5 is 15.”", [TF(8, 7), NL(0, 20, [8, 10, "+2"], [10, 15, "+5"])])),
    W("In this box we add 2 tens to 43.", ["43 is 4 tens and 3 ones.", "Add 2 tens: 6 tens.", "The ones stay 3: 63."], "Adding tens changes only the tens digit.",
      "Frame: “4 tens and 2 tens is 6 tens.”", "Build 43 and add 2 rods.", "Writing 45 (added 2 ones). Response: “20 is 2 tens.”", [BUN(43), HUND([43, 53, 63])],
      S(["Build 43 with rods and cubes.", "Add 2 rods. Count in 10s from 43: 53, 63."], ["Find 43 on a hundred square.", "Go down 2 rows: 63."], "“Only the tens change.”", [BUN(63), HUND([43, 53, 63])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Division is Grade 3 (3.OA.A.2, 3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 × 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 8 and 12 (or holds up the cards): 8, 12', tool={'k': 'numberline', 'from': 0, 'to': 12, 'labels': [0, 2, 4, 6, 8, 10, 12], 'jumps': [[0, 2, '2'], [2, 4, '2'], [4, 6, '2'], [6, 8, '2'], [8, 10, '2'], [10, 12, '2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 + 20 with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 63', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[4, 6, 8], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numbertrack', 'from': 0, 'to': 20, 'hide': [6]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these groups of 2?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'equalgroups', 'groups': 4, 'each': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ groups of 2.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '8 ÷ 2 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 4, 2, 8, 2 and 4 (or holds up the cards): 4 groups of 2. 8 ÷ 2 = 4 bags.', tool={'k': 'barmodel', 'mode': 'group', 'total': 8, 'each': 2, 'groups': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ in each team.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '6 ÷ 2 = ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 3, 6, 2 and 3 (or holds up the cards): 3 in each team. 6 ÷ 2 = 3.', tool={'k': 'barmodel', 'mode': 'share', 'total': 6, 'groups': 2, 'each': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 jumps. 12 ÷ 2 = 6.', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10, 12], 'jumps': [[0, 2, '2'], [2, 4, '2'], [4, 6, '2'], [6, 8, '2'], [8, 10, '2'], [10, 12, '2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 groups of 2. 14 ÷ 2 = 7.', tool={'k': 'barmodel', 'mode': 'group', 'total': 14, 'each': 2, 'groups': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 × 5 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 ÷ 2 = ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 2 × 5 = 10. 10 ÷ 2 = 5. (or holds up the cards): 2 × 5 = 10. 10 ÷ 2 = 5.', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ groups.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '12 ÷ 2 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 6, 12, 2 and 6 (or holds up the cards): 6 groups. 12 ÷ 2 = 6.', tool={'k': 'barmodel', 'mode': 'group', 'total': 12, 'each': 2, 'groups': 6}),
        dict(mode='build', prompt='Share 10 counters onto 2 plates.', correct_when='Builds it: 5 on each plate. 10 ÷ 2 = 5.', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 2, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ × 2 = 16.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '16 ÷ 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 8 × 2 = 16. 16 ÷ 2 = 8. (or holds up the cards): 8 × 2 = 16. 16 ÷ 2 = 8.', tool={'k': 'array', 'rows': 2, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 18 ÷ 2 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 jumps. 18 ÷ 2 = 9.', tool={'k': 'numberline', 'from': 0, 'to': 18, 'step': 1, 'labels': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18], 'jumps': []}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False (14 ÷ 2 = 7). True.', tool={'k': 'equalgroups', 'groups': 7, 'each': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Wafa right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 9 groups of 2 make 18, so 18 in groups of 2 is 9 groups.', tool={'k': 'array', 'rows': 2, 'cols': 9, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pairs on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: 10 + 6 = 16. 16 ÷ 2 = 8 pairs.', tool={'k': 'barmodel', 'mode': 'group', 'total': 16, 'each': 2, 'groups': 8}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 ÷ 2 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 8, 'each': 2, 'total': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show how many in each group on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 in each group. Sharing.', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 2, 'each': 5}),
    ],
})
