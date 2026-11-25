"""G2 · Divide by 3 (G2 W30; WRM Year 3 content).
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 7 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: counters ringed in groups of 3
(grouping), plates and pots for 3 equal shares (sharing), number lines with jumps of 3, a bar model split into 3.
CCSS test types added (3.OA.A.2, OA test Q3 and Q4): "Circle groups of 3. How many groups of 3 can be made from 18?"
with a picture, and "How many groups of 3 can be made from 24?" with no picture; plus multiple choice, true or false
and "Explain why". Year build yb61 (25 Nov)."""
import svg
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach, finish_warm,
                        guide, gd, pick, lines, mc)
from defs._yb61_c import track, ring_grid, loose, plates, empty_plates, jline, bar_model, RED, BLU, GRN, YEL

GRP = lambda total: {"k": "barmodel", "mode": "group", "total": total, "each": 3, "groups": total // 3}
SHR = lambda total: {"k": "barmodel", "mode": "share", "total": total, "groups": 3, "each": total // 3}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
NL = lambda to, n=None: {"k": "numberline", "from": 0, "to": to, "step": 1, "labels": [v for v in range(0, to + 1, 3)],
                         "jumps": [[i * 3, i * 3 + 3, "3"] for i in range(n if n is not None else to // 3)]}
C = lambda e: dict(prompt="", work=f'<p class="big">{e}</p>', calc=True)

WARM4 = [
    calc("4 × 3 =", "12", "Multiply", "last week"),
    Wm(f'Count in 3s. Write the missing numbers.{vis(track(["3", "6", "", "12", ""]))}', "9, 15",
       "Count in 3s: 3, 6, ___, 12, ___", "Counting", "last month"),
    calc("14 − 6 =", "8", "Subtract", "fluency"),
    calc("246 + 30 =", "276", "Add", "last term"),
]

L = dict(
    id="G2_Divide_by_3", warm_h=30, check_h=46,
    tools=["equalgroups", "barmodel", "numberline", "array", "counters"],
    grade="Grade 2",
    title="Divide by 3",
    ican="I can divide by 3. I can share into 3 equal groups or make groups of 3.",
    ccss="3.OA.A.2, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 7",
    prereq=[
        dict(q=big("6 × 3 = {B}"), a="18", slide="6 × 3 = ___"),
        dict(q=f'Circle all the multiples of 3.{choices(["14", "6", "10", "15"])}', a="6 and 15", slide="Circle all the multiples of 3: 14, 6, 10, 15"),
        dict(q=f'How many groups of 3?{vis(uniq(ring_grid(12, 3, 2, s=36, col=GRN)))}{big("{B}")}', a="4", slide="12 cubes in rings of 3. How many groups of 3?"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups: ÷"), ("share", "split into 3 equal groups"), ("group", "make groups of 3")],
        svg=uniq(svg.side_by_side(ring_grid(12, 3, 2, s=34), plates(3, 4, r=11))),
        rule="12 ÷ 3 = 4. Share into 3 groups: 4 in each. Group in 3s: 4 groups. Both give 4.",
        stem="___ ÷ 3 = ___. There are ___ in each group. / There are ___ groups of 3.",
    ),
    ido=[
        dict(prompt="6 children make 3 equal teams. How many in each team?", svg=uniq(plates(3, 2, r=16)),
             work=frs("There are {B} in each team.", "6 ÷ 3 = {B}"), a="2 in each team. 6 ÷ 3 = 2."),
        dict(prompt="21 cakes. 3 cakes go on each plate. How many plates?", svg=uniq(ring_grid(21, 3, 2, s=34, col=YEL)),
             work=frs("There are {B} groups of 3.", "21 ÷ 3 = {B}"), a="7 groups of 3. 21 ÷ 3 = 7 plates."),
    ],
    wedo=[
        dict(wide=True, prompt="24 tarts. 3 tarts fill a box. How many boxes? Count the jumps of 3.", svg=uniq(jline(24, 3, 8, w=560, fs=30)),
             work=fr("24 ÷ 3 = {B}"), a="8 jumps. 24 ÷ 3 = 8 boxes."),
        dict(prompt="Circle groups of 3. How many groups of 3 can be made from 18?", svg=uniq(loose(18, per_row=6, col=BLU)),
             work=fr("18 ÷ 3 = {B}"), a="6 groups of 3. 18 ÷ 3 = 6."),
        dict(prompt="30 is shared into 3 equal parts. Complete the bar model.", svg=uniq(bar_model(3, total="30", part_lab="?", w=460)),
             work=fr("30 ÷ 3 = {B}"), a="10 in each part. 30 ÷ 3 = 10."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("15 ÷ 3 = 5", "27 ÷ 3 = 8", "30 ÷ 3 = 10"), a="True. False (27 ÷ 3 = 9). True."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Share 15 pencils into 3 pots. Draw them.", svg=uniq(empty_plates(3, r=80, word="pot")),
             work=fr("There are {B} pencils in each pot.") + fr("15 ÷ 3 = {B}"), a="5 in each pot. 15 ÷ 3 = 5."),
        dict(stars=1, prompt="How many groups of 3?", svg=uniq(ring_grid(12, 3, 2, s=40, col=RED)),
             work=fr("12 ÷ 3 = {B}"), a="4 groups. 12 ÷ 3 = 4."),
        dict(stars=1, a="3", **C("9 ÷ 3 =")),
        dict(stars=2, wide=True, prompt="27 cakes. A box holds 3 cakes. Draw jumps of 3. How many boxes?", svg=W(uniq(jline(27, 3, 0, w=600, fs=30))),
             work=fr("27 ÷ 3 = {B} boxes"), a="9 boxes. 27 ÷ 3 = 9."),
        dict(stars=2, prompt="How many groups of 3 can be made from 24?", work=fr("24 ÷ 3 = {B}") + fr("There are {B} groups."), a="8 groups. 24 ÷ 3 = 8."),
        dict(stars=2, prompt="What is 18 ÷ 3? Circle.", work=mc(["5", "6", "15", "21"]), a="b) 6"),
        dict(stars=3, prompt="Tiny says 15 ÷ 3 = 12. Is Tiny right? Explain why.", work=fr(pick("Yes", "No")) + lines(2),
             a="No. Tiny took away 3. 15 in groups of 3 is 5 groups, so 15 ÷ 3 = 5."),
        dict(stars=3, work=True, multistep=True, prompt="A class has 15 boys and 12 girls. They make teams of 3. How many teams?",
             a="15 + 12 = 27. 27 ÷ 3 = 9 teams."),
    ],
    exit=[
        dict(prompt="Esther shares 21 balloons into 3 bags. How many in each bag?", work=fr("21 ÷ 3 = {B}"), a="7", calc=False),
        dict(prompt="How many groups of 3 can be made from 30?", work=fr("30 ÷ 3 = {B}"), a="10", calc=False),
    ],
)
L["student_intro"] = "In this lesson we will divide by 3. We share into 3 equal groups, or we make groups of 3."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 7 · Divide by 3"
L["guide_url"] = "https://drive.google.com/file/d/1JEeUdhzTPeYtu_ChvFt3lIEXh93qVJdK/view"
L["guide"] = guide(
    one="Dividing by 3 means sharing into 3 equal groups or making groups of 3, and both give the same answer: “___ ÷ 3 = ___.”",
    dnm="Share into 3 and group in 3s are both ÷ 3. The 3 times table goes back: 7 × 3 = 21, so 21 ÷ 3 = 7. Divide is not take away.",
    model="Counters or cubes first (share, then group), then a number line in jumps of 3, then a bar model split into 3.",
    avoid="Remainders. The consecutive numbers investigation. Saying ÷ 3 means “take away 3”.",
    strands=["multiply (last week)", "count in 3s (last month)", "subtract facts (fluency)", "add 3-digit and tens (last term)"],
    checks=["6 × 3 = 18.", "Multiples of 3: 6 and 15.", "12 cubes in rings of 3: 4 groups."],
    gate="if the 3 times table and counting in 3s are not secure, stay here. Count groups of 3 cubes aloud: 3, 6, 9 (TA pre-teach).",
    vocab=[("divide", "split into equal groups: ÷"), ("share", "split into 3 equal groups"), ("group", "make groups of 3")],
    words=["“Are we sharing or grouping?”", "“How many in each group?”", "“How many groups of 3?”", "“Which 3 times fact helps?”"],
    routine="Act it out, draw it, then write ___ ÷ 3 = ___ and check with the 3 times table.",
    route=["Recap the 3 times table and groups of 3.", "Share 6 children into 3 teams.", "Group 6 children in teams of 3.",
           "21 cakes: share onto 3 plates, then group in 3s.", "Number line: jumps of 3.", "Bar model: 30 split into 3."],
    ido_watch=["<b>Mixes up 3 groups and groups of 3:</b> “Is the 3 the number of groups or the number in each?”",
               "<b>Unequal shares:</b> “Give 1 to each in turn. Are the groups equal?”"],
    talk="Partner A shares 12 cubes into 3 groups. Partner B makes groups of 3. Both say “12 ÷ 3 = 4.” Swap with 15.",
    wedo_watch=["<b>Counts the numbers, not the jumps:</b> “Touch each jump: 1, 2, 3.”", "<b>Takes away 3:</b> “Divide makes equal groups. Build it with cubes.”"],
    stuck="Give cubes and a 3-part mat. Share one by one, then count one part.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes, a 0 to 30 number line and 3-part mats on the tables. Read each question aloud. The ★★★ teams problem has grid paper.",
    skip="Protect: share into 3 and group in 3s with cubes, and the 2 exit questions. Leave the bar model and the ★★★ problems until the core is secure.",
    exits=["21 balloons in 3 bags: 7. Shows: sharing into 3 groups.", "Groups of 3 from 30: 10. Shows: grouping with no picture."],
    show="Show 12 cubes. “Divide by 3 by sharing, then by grouping. What do you notice?” (Both give 12 ÷ 3 = 4.)",
    stems="“___ ÷ 3 = ___.” “There are ___ in each group.” “There are ___ groups of 3.” “I know ___ × 3 = ___, so ___ ÷ 3 = ___.”",
    support="Cubes, counters, 3-part mats, a 0 to 30 number line, the bar model tool.",
)
finish_warm(L, WARM4, "Cubes in 3s for box 1; point along the track for box 2; a number line for boxes 3 and 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, share and group.",
                      point="Divide means split into equal groups. 12 ÷ 3 = 4 two ways: share into 3 groups (4 in each) or make groups of 3 (4 groups). The cubes show why both are 4.",
                      ell="Show ÷ and say “divide”. Gesture: deal cards to 3 people (share); scoop 3 at a time (group). Echo each word.",
                      student="“12 ÷ 3 = 4. There are 4 in each group.” Choral, partner, alone.",
                      tier2="Real cubes on a 3-part mat: share 12, then regroup the same 12 in 3s. Keep both on the table.",
                      watch="“3 groups” and “groups of 3” mixed up. Response: “What does the 3 mean here?”")

attach(L, {
    "prereq": [
        N("In this problem we use a 3 times fact.", "6 groups of 3 is 18. We use 3 times facts to divide by 3.", ["6 groups of 3.", "Count in 3s 6 times.", "18."],
          "Frame: “6 × 3 = ___.”", "Count 6 towers of 3 cubes.", "Writing 9 (added). Response: “6 GROUPS of 3.”", tools=[EG(6, 3)]),
        N("In this problem we find multiples of 3.", "Multiples of 3 are in the 3 times table: 6 and 15.", ["Count in 3s: 3, 6, 9, 12, 15.", "Circle each number you say."],
          "Frame: “___ is a multiple of 3.”", "Count in 3s on a number line.", "Circling 10. Response: “Do we say 10 when we count in 3s?”", tools=[NL(15)]),
        N("In this problem we count groups of 3.", "Each ring is a group of 3: 4 rings make 12.", ["Look at one ring: 3.", "Count the rings: 4."],
          "Frame: “There are ___ groups of 3.”", "Touch each ring.", "Writing 12. Response: “How many RINGS?”",
          stuck="Gate: if counting in 3s is not secure, count groups of 3 cubes before the lesson.", tools=[EG(4, 3)]),
    ],
    "ido": [
        N("In this problem we share 6 children into 3 teams.", "Sharing: give 1 to each team in turn until none are left. Each team gets 2.",
          ["Give 1 to each team.", "Again.", "Count 1 team: 2.", "6 ÷ 3 = 2."], "Frame: “There are 2 in each team.” Show ÷ and say “divide”.",
          "Share 6 counters onto a 3-part mat.", "Writing 3 (the teams). Response: “How many in EACH team?”", say="“6 shared into 3 equal teams is 2 each.”", tools=[SHR(6)]),
        N("In this problem we put 21 cakes in groups of 3.", "Grouping: 21 ÷ 3 asks how many groups of 3 make 21. 7 × 3 = 21.",
          ["3 on each plate: ring 3.", "Count the rings: 7.", "21 ÷ 3 = 7 plates.", "Check: 7 × 3 = 21."], "Frame: “There are 7 groups of 3.”",
          "Build with cubes; make towers of 3.", "Counting cakes, not groups. Response: “Count the rings.”", say="“Is it sharing or grouping?”", tools=[GRP(21), EG(7, 3)]),
    ],
    "wedo": [
        N("In this problem we count jumps of 3.", "Each jump is a box of 3 tarts. 8 jumps reach 24, so 24 ÷ 3 = 8.", ["Start at 0.", "Touch each jump: 1, 2 ... 8.", "24 ÷ 3 = 8."],
          "Frame: “There are 8 jumps of 3.”", "Hop a finger along the line.", "Counting the numbers 3, 6, 9. Response: “Count the jumps.”", tools=[NL(24)]),
        N("In this problem we circle groups of 3.", "18 in groups of 3 makes 6 groups: each row of 6 holds 2 groups.", ["Circle 3.", "Circle 3 more.", "Count the circles: 6."],
          "Frame: “6 groups of 3 can be made from 18.”", "Move real counters into groups of 3.", "Missing a counter. Response: “Cross out each one you circle.”", tools=[GRP(18)]),
        N("In this problem we use a bar model.", "The bar is 30 shared into 3 equal parts: each part is 10, because 3 × 10 = 30.", ["The whole is 30.", "3 equal parts.", "Each part: 10."],
          "Frame: “Each part is ___.”", "Share 3 tens rods into 3 parts.", "Writing 27 (took away 3). Response: “Are the 3 parts equal?”", tools=[SHR(30)]),
        N("In this problem we check 3 equations.", "15 ÷ 3 = 5 true; 27 ÷ 3 = 9, so 8 is false; 30 ÷ 3 = 10 true.", ["Read one equation.", "Check with a 3 times fact.", "Circle True or False."],
          "Teach True = right, False = not right.", "Count in 3s on a number line.", "Circling True for 27 ÷ 3 = 8. Response: “8 × 3 = ?”", tools=[NL(30)]),
    ],
    "youdo": [
        N("In this problem we share into 3 pots.", "★ Give 1 to each pot in turn: 5 each.", ["Draw 1 line in each pot.", "Repeat until you draw 15.", "Count 1 pot."],
          "Frame: “There are ___ pencils in each pot.”", "Share 15 real counters first.", "Unequal pots. Response: “Are the groups equal?”", tell="“1 for each pot, again and again.”", tools=[SHR(15)]),
        N("In this problem we count groups of 3.", "★ 4 rings of 3 make 12.", ["Count the rings.", "Write 12 ÷ 3."], "Frame: “There are ___ groups of 3.”",
          "Touch each ring.", "Writing 3. Response: “How many rings?”", tell="“Count the rings.”", tools=[GRP(12)]),
        N("In this problem we divide 9 by 3.", "★ 3 × 3 = 9, so 9 ÷ 3 = 3.", ["Count in 3s to 9.", "Count the 3s: 3."], "Frame: “9 ÷ 3 = ___.”",
          "Use 9 cubes.", "Writing 6 (took away 3). Response: “Make groups of 3.”", tell="“Count in 3s.”", tools=[EG(3, 3)]),
        N("In this problem we draw jumps of 3.", "★★ 9 jumps of 3 reach 27: 9 boxes.", ["Start at 0.", "Draw jumps of 3.", "Stop at 27.", "Count the jumps."],
          "Frame: “There are ___ boxes.”", "Count in 3s aloud as you draw.", "Counting the numbers. Response: “Count the jumps.”", tell="“Each jump is 1 box.”", tools=[NL(27, 0)]),
        N("In this problem we find groups of 3 with no picture.", "★★ 8 × 3 = 24, so 8 groups of 3 can be made.", ["Count in 3s to 24.", "Count the 3s: 8.", "Or use 8 × 3 = 24."],
          "Frame: “___ groups of 3 can be made from 24.”", "Give 24 cubes or a number line.", "Writing 21. Response: “How many GROUPS?”", tell="“Use a 3 times fact.”", tools=[GRP(24)]),
        N("In this problem we choose the answer.", "★★ 6 × 3 = 18, so 18 ÷ 3 = 6: b.", ["Find 18 ÷ 3.", "Find it in the list.", "Circle 1 answer."],
          "Read each option aloud.", "Cross out the options that are too big.", "Circling 15 (took away 3). Response: “Divide, not take away.”", tell="“Circle 1 answer only.”", tools=[EG(6, 3)]),
        N("In this problem we explain why.", "★★★ 15 ÷ 3 is 5 groups of 3. Tiny took away 3 (15 − 3 = 12).",
          ["Find 15 ÷ 3: 5.", "Circle No.", "Write: “Tiny took away 3. 15 ÷ 3 = 5.”"], "Frame: “Tiny is not right because ___.”",
          "Build 15 cubes in groups of 3.", "Agreeing with Tiny. Response: “Make groups of 3. How many?”", tell="“Divide is not take away.”", reveals="Divide is not subtract. Skip if overloaded.", tools=[GRP(15)]),
        N("In this problem we solve a 2-step problem.", "★★★ First find all the children: 27. Then make teams of 3: 9.",
          ["Step 1: 15 + 12 = 27.", "Step 2: 27 ÷ 3 = 9.", "Write 9 teams."], "Frame: “There are ___ children. There are ___ teams.”",
          "Draw a bar model on the grid.", "Dividing 15 only. Response: “ALL the children. Add first.”", tell="“Step 1: add. Step 2: divide.”", reveals="Two steps. Skip if overloaded.", tools=[GRP(27)]),
    ],
    "exit": [
        N("In this problem we share 21 balloons.", "7: 7 × 3 = 21.", ["Share into 3 or use a 3 times fact."], "Read the question aloud.", "Read aloud.",
          "Writing 18 (take away 3). Note it; reteach with cubes.", reveals="Sharing into 3 groups."),
        N("In this problem we find groups of 3.", "10: 10 × 3 = 30.", ["Count in 3s to 30."], "Read the question aloud.", "Read aloud.",
          "Writing 27. Note it for tomorrow.", reveals="Grouping with no picture."),
    ],
})
big_boxes(L)
finish(L)
