"""Grade 3 · Multiply and divide by 6 (G3 W02).
Sources: WRM Year 4 Autumn Block 4 (Multiplication and division A) Step 2 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Multiplying by 6 is counting equal groups of 6 (egg boxes, dice); arrays show
it both ways (3 × 6 = 6 × 3); a 6s fact is built by doubling the 3s fact (9 × 3 = 27, so 9 × 6 = 54) or from 10 × 6 − 6.
Dividing by 6 is grouping into 6s or sharing into 6 equal groups, the inverse of × 6. Simplified for Grade 3 (SPED / ELL).
Test formats practised: 4-option multiple choice, True / False equations, a 2-step word problem with its own working
grid, "Explain". Year build yb76."""
from defs._yb76_g3 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, eggs,
                           array, plates, loose, groups, bar, ffam, ff, plates_grid, MC_T, BAR_T, EQG_T, ARR_T, CNT_T, NL_T)

WARM4 = [
    calc("4 × 3 =", "12", "Multiply", "fluency"),
    Wm(wq("Write the number.", None, "300 + 40 + 5 = {B}"), "345", "300 + 40 + 5 = ___", "Place value", "last week"),
    calc("46 + 27 =", "73", "Add", "last term"),
    Wm(wq("Write &lt;, &gt; or =.", None, "5 × 10 {B} 45"), ">", "5 × 10 ___ 45", "Compare", "last month"),
]

L = dict(
    id="G3_Multiply_and_divide_by_6", warm_h=30, check_h=46,
    tools=["counters", "array", "multchart", "barmodel", "equalgroups"],
    grade="Grade 3",
    title="Multiply and divide by 6",
    ican="I can multiply and divide by 6 with equal groups and arrays.",
    ccss="3.OA.B.5, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 2",
    prereq=[
        calc("5 × 3 =", "15", "3 times-table", "check"),
        calc("8 × 3 =", "24", "3 times-table", "check"),
        Wm(wq("Put 12 counters in groups of 3. How many groups?", loose(12, per=6), "{B} groups"), "4", "12 in groups of 3: ___ groups", "Group", "check"),
    ],
    intro=dict(
        vocab=[("array", "things in equal rows and columns"), ("equal groups", "groups with the same number in each"),
               ("double", "2 times as much: double 12 is 24")],
        svg=array(3, 6),
        rule="3 rows of 6 = 18, so 3 × 6 = 18 and 6 × 3 = 18. 18 ÷ 6 = 3.",
        stem="There are ___ groups of 6. There are ___ altogether. ___ × 6 = ___.",
    ),
    ido=[
        dict(prompt="Count the eggs. Complete the sentences.", svg=eggs(4, per_row=2, s=34),
             work=frs("{B} boxes", "{B} in each box", "4 × 6 = {B}"), a="4 boxes; 6 eggs; 4 × 6 = 24",
             notes="4 groups of 6. Count in 6s: 6, 12, 18, 24. 4 × 6 = 24."),
        dict(prompt="Find 9 × 3. Double it to find 9 × 6.", svg=array(9, 6, split="v", r=12, gap=8),
             work=frs("9 × 3 = {B}", "9 × 6 = {B}"), a="27; 54",
             notes="Each row of 6 is 2 rows of 3. 9 × 3 = 27. Double 27: 54. Check: 10 × 6 = 60, 60 − 6 = 54."),
    ],
    wedo=[
        dict(prompt="Share 24 strawberries into 6 equal groups. How many in each group?", svg=plates_grid(),
             work=fr("24 ÷ 6 = {B}"), a="4", notes="Share 1 at a time onto the 6 plates: 4 on each plate."),
        dict(prompt="Complete the fact family for the array.", svg=array(6, 7, r=11, gap=7), work=ff(6, 7),
             a="42; 42; 7; 6"),
        dict(prompt="True or False? Circle.", work=tf_rows("3 × 6 = 6 × 3", "42 ÷ 6 = 6 ÷ 42"), a="True; False"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the dice. Complete the sentence.", svg=groups(5, 6, r=9, per_row=5),
             work=fr("5 × 6 = {B}"), a="30"),
        dict(stars=1, prompt="30 apples go into bags of 6. How many bags?", svg=loose(30, per=10, r=11, gap=6),
             work=fr("30 ÷ 6 = {B}"), a="5 bags"),
        dict(stars=1, prompt="Find the answer.", work=big("7 × 6 ="), calc=True, a="42"),
        dict(stars=2, prompt="Complete the facts for the array.", svg=array(4, 6, r=12, gap=8), work=ff(4, 6),
             a="24; 24; 6; 4"),
        dict(stars=2, prompt="8 × 3 = 24. Which is 8 × 6? Circle.", work=mc(["12", "30", "48", "86"]), a="c) 48 (double 24)"),
        dict(stars=2, prompt="There are 66 children. 6 children sit in each row. How many rows?", work=fr("66 ÷ 6 = {B} rows"), a="11 rows"),
        dict(stars=3, prompt="A red ribbon is 6 cm long. A blue ribbon is 7 times as long. How long are the 2 ribbons together?",
             work=frs("7 × 6 = {B} cm", "{B} + 6 = {B} cm"), a="42 cm; 48 cm", multistep=True),
        dict(stars=3, prompt="Jaber says: “I can share 25 counters into 6 equal groups.” Explain why Jaber is wrong.",
             work=frs("6 × 4 = {B}", "6 × 5 = {B}"), a="24; 30. 25 is not in the 6 times-table, so 1 counter is left over.",
             multistep=True),
    ],
    exit=[
        dict(prompt="Find 6 × 6. Use a 3s fact.", work=frs("6 × 3 = {B}", "6 × 6 = {B}"), calc=False, a="18; 36"),
        dict(prompt="Find the answer.", work=fr("60 ÷ 6 = {B}"), calc=False, a="10"),
    ],
)
L["student_intro"] = "In this lesson we will multiply and divide by 6. We use equal groups, arrays and the 3s facts."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 blocks for box 2 and box 3, and a 10s fact card for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 2 · Multiply and divide by 6"
L["guide_url"] = "https://drive.google.com/file/d/1Vd0I4zIApWa1TM33I7z1nE6z2H-GBf0k/view"
L["guide"] = guide(
    one="Multiplying by 6 means counting equal groups of 6; dividing by 6 means grouping into 6s or sharing into 6 equal groups: “___ groups of 6, ___ altogether.”",
    dnm="build the 6s from the 3s (double) or from 10 × 6 − 6, never recite from 1 × 6. Division is the inverse, and it is not commutative (42 ÷ 6 is not 6 ÷ 42).",
    model="An array with 6 in each row (both ways: 3 × 6 = 6 × 3), split down the middle to show 2 lots of 3; plates for sharing.",
    avoid="Reciting the 6s from 1 × 6; mixing up grouping and sharing without naming them; facts beyond 12 × 6.",
    strands=["multiply (fluency)", "place value (last week)", "add (last term)", "compare (last month)"],
    checks=["5 × 3 = 15.", "8 × 3 = 24.", "12 in groups of 3: 4 groups."],
    gate="if the 3 times-table is shaky, students cannot double it to get the 6s. Practice the 3s first (instructional assistant pre-teach).",
    vocab=[("array", "things in equal rows and columns"), ("equal groups", "the same number in each group"), ("double", "2 times as much")],
    words=["“How many groups of 6? How many altogether?”", "“You know 4 × 3. How can you find 4 × 6?”",
           "“Is this grouping or sharing?”", "“Write the 4 facts for this array.”"],
    routine="Read it, build it (counters or array), say the stem, write the number sentence, check with the inverse.",
    route=["4 egg boxes of 6: 4 × 6 = 24.", "9 × 6: double 9 × 3 = 27 to get 54 (or 10 × 6 − 6).", "Share 24 onto 6 plates: 4 each.",
           "The 6 × 7 array: 4 facts.", "True or False: × turns around, ÷ does not."],
    ido_watch=["<b>Counts the groups, not the total:</b> “4 groups of what? Count all the eggs.”",
               "<b>Recites from 1 × 6:</b> “Find 9 × 3 first, then double it.”"],
    talk="Partner A points to a row and says the × fact; partner B points to a column and says the other × fact; both say the ÷ facts.",
    wedo_watch=["<b>Says 42 ÷ 6 = 6 ÷ 42:</b> “Can you share 6 counters into 42 groups? Check on the array.”",
                "<b>Mixes grouping and sharing:</b> “Sharing: 6 plates. Grouping: groups OF 6.”"],
    stuck="Give a known 3s fact and ask them to double it. Then show why on the array split down the middle.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, multiplication charts and grid paper on the tables.",
    skip="Protect: equal groups, the array facts and ÷ 6 (★ and ★★). Leave the ribbon problem and Jaber's counters until × and ÷ 6 are secure.",
    exits=["18; 36. Shows: builds a 6s fact by doubling the 3s.", "10. Shows: divides by 6 (inverse of 10 × 6 = 60)."],
    show="Show the 6 × 7 array: “Write all 4 facts this array shows.” (6 × 7, 7 × 6, 42 ÷ 6, 42 ÷ 7)",
    stems="“There are ___ groups of 6, so ___ altogether.” “___ × 3 = ___, so ___ × 6 = ___.” “___ ÷ 6 = ___ because 6 × ___ = ___.”",
    support="Counters, plates, a multiplication chart, arrays on grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: array, equal groups, double.",
                      point="An array shows equal groups in rows. 3 rows of 6 is 18. Turn it: 6 columns of 3 is also 18, so 3 × 6 = 6 × 3.",
                      ell="Point to a row, then a column. Say “row”, “column”. Students echo. Frame: “There are ___ groups of 6.”",
                      student="“3 groups of 6 is 18. 3 × 6 = 18. 18 ÷ 6 = 3.” Rehearse: choral, partner, on your own.",
                      tier2="Build the 3 by 6 array with counters first. Run a finger along each row while counting in 6s.",
                      watch="Students who count only the rows (3). Response: “3 rows of what? Count all the counters.”")

attach(L, {
    "prereq": [
        N("In this problem we use the 3 times-table.", "5 groups of 3: 3, 6, 9, 12, 15.", ["Count in 3s 5 times.", "Write 15."],
          "Frame: “5 × 3 = ___.”", "Count in 3s on fingers.", "Writing 8 (adding 5 + 3). Response: “5 groups of 3.”",
          stuck="Gate: if the 3s are not secure, practice them first.", tools=[MC_T(3)]),
        N("In this problem we use the 3 times-table.", "8 × 3 = 24: 4 × 3 = 12, double it: 24.", ["Find 4 × 3 = 12.", "Double: 24."],
          "Frame: “8 × 3 = ___.”", "Multiplication chart, 3s column.", "Writing 11. Response: “8 groups of 3, not 8 + 3.”", tools=[MC_T(3)]),
        N("In this problem we put counters in groups.", "12 counters, 3 in each group: 4 groups. 4 × 3 = 12.", ["Circle 3 counters.", "Repeat.", "Count the groups."],
          "Frame: “There are ___ groups of 3.”", "Real counters to move.", "Writing 3 (the group size). Response: “How many groups did you make?”",
          tools=[CNT_T(12)]),
    ],
    "ido": [
        N("In this problem we count equal groups of 6.", "Each box is a group of 6. 4 groups of 6: 6, 12, 18, 24. 4 × 6 = 24.",
          ["Count the boxes: 4.", "Count the eggs in 1 box: 6.", "Count in 6s: 6, 12, 18, 24."], "Point to a box: “1 group of 6.” Frame: “There are ___ boxes.”",
          "Real egg boxes or 6 counters in 4 cups.", "Writing 4 or 6. Response: “How many eggs altogether?”",
          say="“4 groups of 6. 4 × 6 = 24.”", tools=[EQG_T(4, 6)]),
        N("In this problem we double the 3s to get the 6s.", "6 is double 3, so 9 × 6 is double 9 × 3. The dashed line splits each row of 6 into 2 rows of 3.",
          ["9 × 3 = 27.", "Double 27: 54.", "Check: 10 × 6 = 60, 60 − 6 = 54."], "Point to the 2 halves: “3 and 3 make 6.”",
          "Cover one half of the array: 9 × 3. Then show both.", "Reciting 6, 12, 18 ... and losing count. Response: “Find 9 × 3, then double.”",
          student="“9 × 3 = 27. Double 27 is 54. 9 × 6 = 54.”", tools=[ARR_T(9, 6)]),
    ],
    "wedo": [
        N("In this problem we share into 6 equal groups.", "Sharing: 6 plates, give 1 to each plate until all 24 are gone. 4 each, because 6 × 4 = 24.",
          ["Draw 1 on each plate.", "Go around again.", "Stop at 24.", "Count 1 plate: 4."], "Pre-teach “share”, “each”. Frame: “Each plate has ___.”",
          "Real counters and 6 plates.", "Uneven plates. Response: “Equal: every plate the same.”", tools=[BAR_T(24, 6, 4)]),
        N("In this problem we write a fact family.", "One array gives 4 facts: 6 rows of 7 and 7 columns of 6 make 42; 42 ÷ 6 = 7, 42 ÷ 7 = 6.",
          ["Count rows: 6. Count in each row: 7.", "6 × 7 = 42, 7 × 6 = 42.", "42 ÷ 6 = 7, 42 ÷ 7 = 6."], "Partners point to rows, then columns.",
          "Give the first fact. Cover rows to find 42.", "Starting ÷ with the small number. Response: “The total goes first in ÷.”", tools=[ARR_T(6, 7)]),
        N("In this problem we check true or false.", "× turns around (same array both ways); ÷ does not: 42 shared into 6 is 7, 6 shared into 42 is not.",
          ["Look at the array 3 × 6 and 6 × 3: same total. True.", "42 ÷ 6 = 7. 6 ÷ 42 is not 7. False."], "Frame: “It is true because ___.”",
          "Use counters for both.", "Circling True for ÷. Response: “Can you share 6 counters into 42 groups?”", tools=[ARR_T(3, 6)]),
    ],
    "youdo": [
        N("In this problem we count dice of 6.", "5 dice, 6 dots each: 6, 12, 18, 24, 30.", ["Count the dice: 5.", "Count in 6s.", "Write 30."],
          "Frame: “5 × 6 = ___.”", "Count in 6s on a number line.", "Writing 11 (5 + 6). Response: “5 groups of 6.”",
          tell="“Count in 6s, not 1s.”", tools=[EQG_T(5, 6)]),
        N("In this problem we group into 6s.", "Grouping: bags of 6. 6, 12, 18, 24, 30: 5 bags. 30 ÷ 6 = 5.", ["Ring 6 apples.", "Repeat.", "Count the rings: 5."],
          "Pre-teach “bag of 6”. Frame: “30 ÷ 6 = ___.”", "Ring the counters in pencil.", "Writing 6 (the group size). Response: “How many bags?”",
          tell="“Ring groups of 6. Count the rings.”", tools=[CNT_T(30)]),
        N("In this problem we multiply on grid paper.", "7 × 3 = 21, double: 42.", ["7 × 3 = 21.", "Double: 42."], "Frame: “7 × 6 = ___.”",
          "Multiplication chart.", "Writing 13 (adding). Response: “7 groups of 6.”", tell="“Use the 3s: double.”", tools=[MC_T(6)]),
        N("In this problem we write 4 facts for an array.", "4 rows of 6 = 24; 6 × 4 = 24; 24 ÷ 6 = 4; 24 ÷ 4 = 6.",
          ["Rows: 4. In each row: 6.", "Write the 2 × facts.", "Write the 2 ÷ facts: start with 24."], "Frame: “24 ÷ ___ = ___.”",
          "Give the first fact.", "Writing 6 ÷ 24. Response: “Start ÷ with the total.”", tell="“The total starts every ÷ fact.”", tools=[ARR_T(4, 6)]),
        N("In this problem we double a 3s fact.", "6 is double 3, so 8 × 6 is double 8 × 3: double 24 is 48.", ["Find 8 × 3 = 24.", "Double: 48.", "Circle c)."],
          "Frame: “Double ___ is ___.”", "Split an 8 by 6 array down the middle.", "Circling 30 (24 + 6). Response: “Double means 2 times.”",
          tell="“6 is double 3.”", tools=[ARR_T(8, 6)]),
        N("In this problem we find how many rows.", "6 in each row: grouping. 66 ÷ 6 = 11 because 11 × 6 = 66.", ["Count in 6s to 66.", "Count the jumps: 11."],
          "Pre-teach “row”. Frame: “There are ___ rows.”", "10 × 6 = 60, then 1 more 6.", "Writing 60. Response: “60 is 10 rows. 6 more?”",
          tell="“10 rows make 60. Then add 1 row.”", tools=[NL_T(0, 66, 6)]),
        N("In this problem we multiply, then add.", "7 times as long: 7 × 6 = 42 cm. Together: 42 + 6 = 48 cm.", ["7 × 6 = 42.", "42 + 6 = 48.", "Write 48 cm."],
          "Pre-teach “times as long”, “together”. Frame: “Together they are ___ cm.”", "A bar model: 1 red bar, 7 blue bars.",
          "Stopping at 42. Response: “The question asks for both ribbons.”", tell="“2 steps: multiply, then add.”",
          reveals="× 6 in a 2-step story. Skip if overloaded.", tools=[BAR_T(42, 7, 6)]),
        N("In this problem we explain.", "25 is between 24 and 30, so it is not in the 6s: 6 groups of 4 is 24, 1 is left over.",
          ["6 × 4 = 24.", "6 × 5 = 30.", "25 is not there."], "Frame: “Jaber is wrong because ___.”", "25 counters and 6 plates.",
          "Agreeing with Jaber. Response: “Share them. Is every plate the same?”", tell="“Look for 25 in the 6s.”",
          reveals="Uses the 6s to explain. Skip if overloaded.", tools=[CNT_T(25)]),
    ],
    "exit": [
        N("In this problem we use a 3s fact.", "6 × 3 = 18, double: 36.", ["6 × 3 = 18.", "Double: 36."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 24 (18 + 6). Note it.", reveals="Builds a 6s fact from the 3s.", tools=[ARR_T(6, 6), MC_T(6)]),
        N("In this problem we divide by 6.", "6 × 10 = 60, so 60 ÷ 6 = 10.", ["Think: 6 × ___ = 60.", "Write 10."], "Read the question aloud.", "Read aloud.",
          "Writing 54 or 6. Note it.", reveals="Divides by 6 with the inverse.", tools=[BAR_T(60, 6, 10), MC_T(6)]),
    ],
})

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
SPL3 = lambda r: {"k": "array", "rows": r, "cols": 6, "split": 3, "showTotal": True}
_SUP = {
    "prereq": [
        S(["Make 5 cups with 3 counters in each.", "Count in 3s: 3, 6, 9, 12, 15."], ["Draw 5 rows of 3 dots.", "Count in 3s."], "“5 × 3 is 5 groups of 3.”", "Count in 3s on fingers: 1 finger a group.", [EQG_T(5, 3)]),
        S(["Make 8 cups of 3 counters.", "Count 4 cups: 12. The other 4 cups: 12 again.", "12 + 12 = 24."], ["Draw 8 rows of 3 dots.", "Ring 4 rows, then the other 4.", "Double 12."], "“8 × 3 is double 4 × 3.”", "Start from 4 × 3 = 12.", [ARR_T(8, 3)]),
        S(["Take 12 counters.", "Move 3 at a time into a cup.", "Count the cups: 4."], ["Ring groups of 3 on the picture.", "Count the rings."], "“Groups of 3: how many groups?”", "Count 3, 6, 9, 12 on fingers: 4 fingers.", [CNT_T(12), EQG_T(4, 3)]),
    ],
    "ido": [
        S(["Fill 4 egg boxes (or cups) with 6 counters each.", "Count in 6s: 6, 12, 18, 24."], ["Draw 4 boxes with 6 dots each.", "Write 6 under each box.", "Count on in 6s."],
          "“4 groups of 6. Count in 6s, not 1s.”", "Count 1 box of 6 first, then add a box at a time.", [EQG_T(4, 6)]),
        S(["Make 9 rows of 3 red counters: 27.", "Make 9 rows of 3 yellow counters beside them.", "Count all: 54."], ["Draw 9 rows of 6 dots.", "Draw a line down the middle.", "Each half is 9 × 3."],
          "“6 is double 3. So 9 × 6 is double 9 × 3.”", "Check: 10 rows of 6 is 60. Take 1 row away: 54.", [SPL3(9)]),
    ],
    "wedo": [
        S(["Put 6 plates on the table.", "Give 1 strawberry (counter) to each plate, then again.", "Stop at 24. Count 1 plate: 4."], ["Draw 6 circles.", "Draw 1 dot in each, again and again, to 24.", "Count 1 circle."],
          "“Sharing: every plate gets the same.”", "Try 12 on 6 plates first: 2 each.", [EQG_T(6, 4), BAR_T(24, 6, 4)]),
        S(["Make 6 rows of 7 counters.", "Count the rows and the columns.", "Turn the tray: 7 rows of 6."], ["Draw the array.", "Ring the rows: 6 rows of 7.", "Ring the columns: 7 columns of 6."],
          "“1 array, 4 facts. The total, 42, starts each ÷ fact.”", "Write the 2 × facts first.", [ARR_T(6, 7)]),
        S(["Make 3 rows of 6. Turn it: 6 rows of 3. Same counters: true.", "Take 42 counters. Share into 6 groups: 7. Try 6 counters into 42 groups: no."], ["Draw the 3 by 6 array and turn it.", "Draw 42 shared into 6 groups."],
          "“× turns around. ÷ does not.”", "Test 1 line at a time.", [ARR_T(3, 6), BAR_T(42, 6, 7)]),
    ],
    "youdo": [
        S(["Take 5 dice (or 5 cards with 6 dots).", "Count in 6s: 6, 12, 18, 24, 30."], ["Draw 5 groups of 6 dots.", "Count in 6s."], "“5 groups of 6.”", "Use 5 × 6 = half of 10 × 6.", [EQG_T(5, 6)]),
        S(["Take 30 counters.", "Put 6 in each bag (cup).", "Count the bags: 5."], ["Ring groups of 6 on the picture.", "Count the rings."], "“Grouping: bags OF 6. How many bags?”", "Count 6, 12, 18, 24, 30 on fingers: 5.", [CNT_T(30), EQG_T(5, 6)]),
        S(["Make 7 rows of 3 red counters: 21.", "Add 7 rows of 3 yellow beside them.", "Count all: 42."], ["Draw 7 rows of 6 dots.", "Split each row in half: 3 and 3."], "“7 × 3 = 21. Double 21 is 42.”", "Use 5 × 6 = 30, then 2 more 6s.", [SPL3(7)]),
        S(["Make 4 rows of 6 counters.", "Count rows, then columns.", "Turn the tray: 6 rows of 4."], ["Draw the array.", "Ring the rows, then the columns."], "“The total, 24, goes first in each ÷ fact.”", "Write 4 × 6 = 24 first.", [ARR_T(4, 6)]),
        S(["Make 8 rows of 3 counters: 24.", "Make 8 more rows of 3 beside them.", "Count all: 48."], ["Draw 8 rows of 6 dots.", "Split each row in half."], "“Double 24 is 48.”", "Cross out the answers that are not double 24.", [SPL3(8)]),
        S(["Make rows of 6 counters (6 children in a row).", "10 rows: 60. 1 more row: 66.", "Count the rows: 11."], ["Draw a number line 0 to 66.", "Jump in 6s.", "Count the jumps."], "“10 rows is 60. 6 more is 1 more row.”", "Use 10 × 6 = 60 first.", [NL_T(0, 66, 6)]),
        S(["Cut a red strip 6 cm long.", "Cut 7 more strips of 6 cm for the blue ribbon.", "Lay all strips in a line and count: 48 cm."], ["Draw 1 red bar of 6.", "Draw a blue bar of 7 parts of 6.", "Add the bars."],
          "“7 times as long: 7 × 6. Then add the red ribbon.”", "Do step 1, stop, then step 2.", [EQG_T(7, 6), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [42, 6], "answer": 48}]),
        S(["Take 25 counters and 6 plates.", "Share 1 at a time.", "4 on each plate, 1 left over."], ["Draw a number line in 6s: 24, 30.", "Mark 25: it is not on a jump."], "“25 is not in the 6s count, so it does not share equally.”", "Try 24 counters: they share.", [CNT_T(25), EQG_T(6, 4, 1)]),
    ],
    "exit": [
        S(["Make 6 rows of 3 counters: 18.", "Make 6 more rows of 3 beside them: 36."], ["Draw 6 rows of 6 dots.", "Split each row in half."], "“Double 18 is 36.”", "Exit ticket: support only after the student tries alone.", [SPL3(6)]),
        S(["Take 60 counters.", "Share them into 6 cups.", "Count 1 cup: 10."], ["Draw a bar of 60 in 6 equal parts."], "“6 × 10 = 60, so 60 ÷ 6 = 10.”", "Exit ticket: support only after the student tries alone.", [BAR_T(60, 6, 10)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply 4 by 3.", steps=["Read 4 × 3.", "Count in 3s 4 times: 3, 6, 9, 12.", "Write 12."], point="4 × 3 is 4 groups of 3.",
       ell="Frame: “4 × 3 = ___.”", tier2="Multiplication chart, 3s column.", watch="Writing 7 (adds). Response: “4 groups of 3.”", tools=[MC_T(3), EQG_T(4, 3)],
       support=dict(concrete=["Make 4 cups of 3 counters.", "Count in 3s."], visual=["Draw 4 rows of 3 dots."], say="“4 groups of 3 is 12.”", ideas="Count in 3s on fingers.", tools=[EQG_T(4, 3)])),
    gd(intro="In this box we put the parts together.", steps=["300 is 3 hundreds.", "40 is 4 tens. 5 is 5 ones.", "Write 345."], point="Each part goes in its own place: hundreds, tens, ones.",
       ell="Frame: “300 + 40 + 5 = ___.”", tier2="Base 10 blocks or arrow cards.", watch="Writing 30045. Response: “Put each digit in its place.”", tools=[{"k": "pvchart", "digits": 345}],
       support=dict(concrete=["Lay arrow cards 300, 40 and 5 on top of each other.", "Read the number: 345."], visual=["Draw a place value chart.", "Write 3, 4, 5 in the places."], say="“3 hundreds, 4 tens, 5 ones.”",
                    ideas="Build it with base 10 blocks.", tools=[{"k": "pvchart", "digits": 345}])),
    gd(intro="In this box we add 46 and 27.", steps=["Ones: 6 + 7 = 13. Exchange 10 ones.", "Tens: 4 + 2 + 1 = 7.", "Write 73."], point="13 ones is 1 ten and 3 ones, so the tens go up by 1.",
       ell="Frame: “46 + 27 = ___.”", tier2="Base 10 blocks.", watch="Writing 613 (no exchange). Response: “13 ones: exchange 10 ones.”", tools=[{"k": "column", "op": "+", "a": 46, "b": 27}],
       support=dict(concrete=["Make 46 and 27 with base 10 blocks.", "Exchange 10 ones for 1 ten.", "Count: 7 tens, 3 ones."], visual=["Draw a number line.", "Jump 20 from 46 to 66, then 7 to 73."], say="“10 ones make 1 ten.”",
                    ideas="Round to check: 50 + 30 = 80, close.", tools=[NL_T(40, 80, 1, labels=[40, 46, 66, 73, 80], jumps=[[46, 66, "+20"], [66, 73, "+7"]])])),
    gd(intro="In this box we compare.", steps=["Work out 5 × 10 = 50.", "Compare 50 and 45.", "50 is greater: write &gt;."], point="Work out each side first, then compare the numbers.",
       ell="Frame: “50 is greater than 45.”", tier2="A number line 40 to 55.", watch="Writing &lt; because 5 is less than 45. Response: “Work out 5 × 10 first.”", tools=[{"k": "compare", "a": 50, "b": 45}],
       support=dict(concrete=["Make 5 rods of 10: 50.", "Make 45: 4 rods and 5 cubes.", "Which is more?"], visual=["Draw a number line 40 to 55.", "Mark 45 and 50."], say="“5 × 10 is 50. 50 is greater than 45.”",
                    ideas="Say it with the hand mouth open to 50.", tools=[{"k": "compare", "a": 50, "b": 45}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "pvchart", "digits": 345}, {"k": "base10", "a": 345, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 345, "split": True}],
        [{"k": "base10", "a": 46, "b": 27, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 46, "b": 27}, {"k": "numberline", "from": 40, "to": 80, "step": 1, "labels": [40, 46, 66, 73, 80], "jumps": [[46, 66, "+20"], [66, 73, "+7"]]}],
        [{"k": "compare", "a": 50, "b": 45}, {"k": "numberline", "from": 45, "to": 50, "step": 1, "labels": "ends", "marks": [50, 45]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 50}],
    ],
    "prereq": [
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "array", "rows": 8, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "counters", "n": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 4, "each": 6, "total": 24}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [9]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": 4}, {"k": "barbuilder", "story": "Share 24 strawberries into 6 equal groups. How many in each group?", "target": {"mode": "share", "total": 24, "groups": 6, "each": 4}}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}],
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [3]}, {"k": "multchart", "col": 6, "hit": [3, 6]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "counters", "n": 30}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30}],
        [{"k": "array", "rows": 7, "cols": 6, "split": 3, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [8]}, {"k": "multchart", "col": 6, "hit": [8, 6]}],
        [{"k": "countingstick", "step": 6}, {"k": "numberline", "from": 0, "to": 66, "step": 6}, {"k": "hundred", "end": 100, "multiples": 6}],
        [{"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": 6}, {"k": "barbuilder", "story": "A red ribbon is 6 cm long. A blue ribbon is 7 times as long. How long are the 2 ribbons together?", "target": {"mode": "share", "total": 42, "groups": 7, "each": 6}}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
        [{"k": "counters", "n": 25}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 25, "remainder": 1}],
    ],
    "exit": [
        [{"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [6]}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 6, "cols": 10, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "pvchart", "digits": 345}, {"k": "pvchart", "digits": 345}),
        ({"k": "base10", "a": 46, "b": 27, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 80, "step": 1, "labels": [40, 46, 66, 73, 80], "jumps": [[46, 66, "+20"], [66, 73, "+7"]]}),
        ({"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 45, "to": 50, "step": 1, "labels": "ends", "marks": [50, 45]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}, {"k": "array", "rows": 8, "cols": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": 24}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 9, "cols": 6, "split": 3, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 24}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 24}),
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30}),
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30}),
        ({"k": "array", "rows": 7, "cols": 6, "split": 3, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "split": 3, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 66, "step": 6}, {"k": "numberline", "from": 0, "to": 66, "step": 6}),
        ({"k": "equalgroups", "groups": 7, "each": 6, "total": 42}, {"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": 6}),
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 25, "remainder": 1}, {"k": "counters", "n": 25}),
    ],
    "exit": [
        ({"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 10, "total": 60}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 6, "each": 10}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; a Times as many bar for step 1 ----------
import defs._wordprob as WP  # noqa: E402
WP.rcdws(L, {}, {("youdo", 6): dict(steps=WP.two("g3", "6 cm and 7 times", "Times as many", "6 × 7 = 42", "Put together", "42 + 6 = 48", "Point to the whole."))})
WP.put_pic(L["youdo"][6], WP.bar_svg("Times as many", 7, 6, "?", ("red", "blue")))
