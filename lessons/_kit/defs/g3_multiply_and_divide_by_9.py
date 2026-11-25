"""Grade 3 · Multiply and divide by 9 (G3 W02).
Sources: WRM Year 4 Autumn Block 4 (Multiplication and division A) Step 4 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Multiplying by 9 is counting equal groups of 9 (ten frames with 9, boxes of 9);
a strategy: × 10, then take away 1 group (6 × 9 = 60 − 6 = 54). Dividing by 9 is sharing into 9 groups or grouping into
9s (27 fish, 9 tanks). One array gives a fact family of 4. Contexts: teams of 9 players, triangular prisms with 9
edges. Test formats practised: 4-option multiple choice, True / False equations, a 2-step word problem with its own
working grid, "Explain". Simplified for Grade 3 (SPED / ELL). Year build yb76."""
from defs._yb76_g3 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis,
                           array, frames, frames_grid, prism, ff, plates_grid, arr10, MC_T, BAR_T, EQG_T, ARR_T, NL_T, CNT_T)

WARM4 = [
    calc("6 × 6 =", "36", "Multiply", "last week"),
    Wm(wq("Write the number.", None, "500 + 62 = {B}"), "562", "500 + 62 = ___", "Place value", "last week"),
    calc("75 + 18 =", "93", "Add", "last term"),
    Wm(wq("Write &lt;, &gt; or =.", None, "3 × 4 {B} 2 × 5"), "&gt;", "3 × 4 ___ 2 × 5", "Compare", "fluency"),
]

L = dict(
    id="G3_Multiply_and_divide_by_9", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "array", "multchart", "barmodel"],
    grade="Grade 3",
    title="Multiply and divide by 9",
    ican="I can multiply and divide by 9 with equal groups and arrays.",
    ccss="3.OA.B.5, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 4",
    prereq=[
        calc("4 × 10 =", "40", "10 times-table", "check"),
        calc("40 − 4 =", "36", "Subtract", "check"),
        calc("3 × 3 =", "9", "3 times-table", "check"),
    ],
    intro=dict(
        vocab=[("equal groups", "groups with the same number in each"), ("divide", "share or group: 27 ÷ 9 = 3"),
               ("fact family", "the 4 facts from 1 array: 2 × facts and 2 ÷ facts")],
        svg=array(3, 9),
        rule="3 rows of 9 = 27. 3 × 9 = 27, 9 × 3 = 27, 27 ÷ 9 = 3, 27 ÷ 3 = 9.",
        stem="There are ___ groups of 9. ___ × 9 = ___. ___ ÷ 9 = ___.",
    ),
    ido=[
        dict(prompt="Count the counters. Each ten frame has 9.", svg=frames_grid([9, 9, 9, 9], cell=44, per=2),
             work=frs("{B} groups", "4 × 9 = {B}"), a="4 groups; 36",
             notes="4 groups of 9. Count in 9s: 9, 18, 27, 36. Or 4 tens is 40, take 4 empty boxes: 36."),
        dict(prompt="Find 6 × 9. Find 6 × 10, then take away 6.", svg=arr10(6),
             work=frs("6 × 10 = {B}", "60 − 6 = {B}"), a="60; 54",
             notes="6 rows of 10 = 60. Each row has 1 too many: take away 1 from each row, 6 in all. 60 − 6 = 54. 6 × 9 = 54."),
    ],
    wedo=[
        dict(prompt="Share 27 fish into 9 tanks. How many fish in each tank?", svg=plates_grid(9, per_row=3, R=50),
             work=fr("27 ÷ 9 = {B}"), a="3", notes="Share 1 at a time: 3 in each tank, because 9 × 3 = 27."),
        dict(prompt="Complete the fact family for the array.", svg=array(3, 9, r=13, gap=8), work=ff(3, 9), a="27; 27; 9; 3"),
        dict(prompt="True or False? Circle.", work=tf_rows("9 × 3 = 3 × 9", "9 × 4 = 35"), a="True; False (36)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the counters. Complete the sentence.", svg=frames([9, 9]), work=fr("2 × 9 = {B}"), a="18"),
        dict(stars=1, prompt="There are 9 players in a team. How many players are in 7 teams?", work=fr("7 × 9 = {B}"), calc=False, a="63"),
        dict(stars=1, prompt="Find the answer.", work=big("5 × 9 ="), calc=True, a="45"),
        dict(stars=2, prompt="A prism has 9 edges. How many edges do 5 prisms have?", svg=prism(), work=fr("5 × 9 = {B}"), a="45"),
        dict(stars=2, prompt="There are 81 players. 9 players are in each team. How many teams?", work=fr("81 ÷ 9 = {B}"), calc=False, a="9"),
        dict(stars=2, prompt="Which is 8 × 9? Circle.", work=mc(["17", "63", "72", "98"]), a="c) 72 (80 − 8)"),
        dict(stars=3, prompt="Sara has 4 boxes of 9 pens. She gives away 6 pens. How many pens does Sara have now?",
             work=frs("4 × 9 = {B}", "{B} − 6 = {B}"), a="36; 30", multistep=True),
        dict(stars=3, prompt="Max says: “7 × 9 = 70 − 7.” Is Max right? Circle. Explain why.", work=TF + frs("7 × 10 = {B}", "70 − 7 = {B}"),
             a="True. 7 × 10 = 70 is 7 groups of 10; take 1 from each group: 70 − 7 = 63 = 7 × 9.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="A prism has 9 edges. How many edges do 6 prisms have?", work=fr("6 × 9 = {B}"), a="54"),
        dict(wide=True, prompt="Complete the fact family.", work=ff(4, 9), a="36; 36; 9; 4"),
    ],
)
L["student_intro"] = "In this lesson we will multiply and divide by 9. We use equal groups, arrays and the 10s."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 blocks for box 2 and box 3, and counters for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 4 · Multiply and divide by 9"
L["guide_url"] = "https://drive.google.com/file/d/1syYxPdBsaIwIoSUull0EABB1pjNBSZze/view"
L["guide"] = guide(
    one="Multiplying by 9 means counting equal groups of 9; dividing by 9 is sharing into 9 groups or grouping into 9s: “___ groups of 9, ___ altogether.”",
    dnm="× 9 is × 10, then take away 1 group (6 × 9 = 60 − 6). Say which number is shared and into how many groups. One array gives 4 facts.",
    model="Ten frames with 9 (1 empty box each), an array of rows of 10 with the 10th counter empty, arrays for fact families.",
    avoid="The finger trick or digit-sum as a proof; reciting the 9s from 1 × 9; facts beyond 12 × 9.",
    strands=["multiply (last week)", "place value (last week)", "add (last term)", "compare (fluency)"],
    checks=["4 × 10 = 40.", "40 − 4 = 36.", "3 × 3 = 9."],
    gate="if × 10 and subtracting a 1-digit number are not secure, the 10 − 1 strategy stalls. Practice those first.",
    vocab=[("equal groups", "the same number in each group"), ("divide", "share or group"), ("fact family", "the 4 facts from 1 array")],
    words=["“How many groups of 9? How many altogether?”", "“Find × 10, then take away 1 group.”", "“What are we sharing? Into how many groups?”",
           "“Write the 4 facts for this array.”"],
    routine="Read it, build it (ten frames or array), say the stem, write the number sentence, check with the inverse.",
    route=["4 ten frames with 9: 4 × 9 = 36.", "6 × 9 = 60 − 6 = 54.", "Share 27 fish into 9 tanks: 3.", "The 3 × 9 array: 4 facts.",
           "True or False: 9 × 4 = 35?"],
    ido_watch=["<b>Adds an extra 9 when counting:</b> “Touch each ten frame once as you count.”",
               "<b>Takes away 1, not 1 group (60 − 1):</b> “Each row loses 1. How many rows?”"],
    talk="Partner A says the × fact from a row; partner B says the ÷ fact. Swap.",
    wedo_watch=["<b>Muddles the divisor (27 ÷ 3 for 9 tanks):</b> “What are we sharing? Into how many tanks?”",
                "<b>Writes 3 ÷ 27:</b> “Start with the total: 27.”"],
    stuck="Use real counters: 9 cups and 27 counters. Share 1 at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, ten frames and multiplication charts on the tables.",
    skip="Protect: equal groups of 9 and ÷ 9 (★ and ★★). Leave Sara's pens and Max's statement until × 9 is secure.",
    exits=["54. Shows: × 9 in context.", "36, 36, 9, 4. Shows: reads × and ÷ facts from one family."],
    show="Show the 3 × 9 array: “Is 9 × 3 = 27 ÷ 3? Tell me why not.” (27 ÷ 3 = 9, not 27.)",
    stems="“There are ___ groups of 9, so ___ altogether.” “___ × 10 = ___, take away ___: ___.” “___ ÷ 9 = ___ because 9 × ___ = ___.”",
    support="Counters, ten frames, a multiplication chart, arrays.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal groups, divide, fact family.",
                      point="3 rows of 9 is 27. The same array gives 4 facts: 3 × 9, 9 × 3, 27 ÷ 9, 27 ÷ 3.",
                      ell="Gesture: hands together for multiply, hands apart for divide. Students echo. Frame: “There are ___ groups of 9.”",
                      student="“3 groups of 9 is 27. 27 ÷ 9 = 3.” Rehearse: choral, partner, on your own.",
                      tier2="Build 3 rows of 9 with counters. Count in 9s along the rows.",
                      watch="Students who write 27 ÷ 27. Response: “Divide 27 into 9 groups. How many in each?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "4 tens = 40.", ["4 groups of 10.", "Write 40."], "Frame: “4 × 10 = ___.”", "Base 10 rods.",
          "Writing 14. Response: “4 groups of 10.”", stuck="Gate: if × 10 is not secure, practice it first.", tools=[MC_T(10)]),
        N("In this problem we subtract.", "40 − 4: back 4 from 40 is 36.", ["Start at 40.", "Count back 4."], "Frame: “40 − 4 = ___.”", "Number line 30 to 40.",
          "Writing 44. Response: “Subtract: go back.”", tools=[NL_T(30, 40, 1)]),
        N("In this problem we use the 3 times-table.", "3 groups of 3 = 9.", ["3, 6, 9."], "Frame: “3 × 3 = ___.”", "Counters.",
          "Writing 6 (3 + 3). Response: “3 groups of 3.”", tools=[MC_T(3)]),
    ],
    "ido": [
        N("In this problem we count groups of 9.", "Each ten frame holds 9: 1 box is empty. 4 groups of 9: 9, 18, 27, 36.",
          ["Count the ten frames: 4.", "Each has 9.", "Count in 9s: 36."], "Point to the empty box: “10 take 1 is 9.”",
          "Real ten frames with 9 counters.", "Counting 40 (full frames). Response: “Look: 1 box is empty in each.”",
          say="“4 groups of 9. 4 × 9 = 36.”", tools=[EQG_T(4, 9)]),
        N("In this problem we use × 10, then take away 1 group.", "9 is 1 less than 10. 6 × 10 = 60; each of the 6 rows has 1 extra, so take away 6: 54.",
          ["6 × 10 = 60.", "Take away 6 (1 from each row).", "54."], "Point to the empty counters: “1 less in each row.”",
          "Cover the 10th column with paper.", "Taking 1 (60 − 1 = 59). Response: “How many rows lose 1?”",
          student="“6 × 10 = 60. 60 − 6 = 54. 6 × 9 = 54.”", tools=[ARR_T(6, 9)]),
    ],
    "wedo": [
        N("In this problem we share into 9 groups.", "27 fish shared into 9 tanks: 3 in each, because 9 × 3 = 27.", ["Draw 1 fish in each tank.", "Go round again.", "Stop at 27."],
          "Pre-teach “tank”, “each”. Frame: “Each tank has ___.”", "27 counters and 9 cups.", "Writing 9. Response: “How many in EACH tank?”",
          tools=[BAR_T(27, 9, 3)]),
        N("In this problem we write a fact family.", "3 rows of 9 = 27, 9 columns of 3 = 27; 27 ÷ 3 = 9, 27 ÷ 9 = 3.",
          ["Rows: 3. In each row: 9.", "Write the × facts.", "Write the ÷ facts."], "Partners point to rows and columns.", "Cover rows of the array.",
          "Writing 9 ÷ 27. Response: “Start ÷ with the total.”", tools=[ARR_T(3, 9)]),
        N("In this problem we check true or false.", "9 × 3 = 3 × 9: same array turned. 9 × 4 = 36 (40 − 4), not 35.", ["Turn the array: true.", "40 − 4 = 36: false."],
          "Frame: “It is false because ___.”", "Multiplication chart.", "Circling True for 35. Response: “10 × 4 = 40. Take away 4.”", tools=[MC_T(9)]),
    ],
    "youdo": [
        N("In this problem we count 2 groups of 9.", "2 ten frames of 9: 9 + 9 = 18.", ["Count 1 frame: 9.", "Double: 18."], "Frame: “2 × 9 = ___.”",
          "Real ten frames.", "Writing 20. Response: “1 box is empty in each.”", tell="“Each frame has 9, not 10.”", tools=[EQG_T(2, 9)]),
        N("In this problem we find players in 7 teams.", "7 teams of 9: 7 × 10 = 70, take away 7: 63.", ["7 × 10 = 70.", "70 − 7 = 63."],
          "Pre-teach “team”, “player”. Frame: “There are ___ players.”", "Multiplication chart.", "Writing 16 (7 + 9). Response: “7 groups of 9.”",
          tell="“Use × 10, then take away.”", tools=[MC_T(9)]),
        N("In this problem we multiply on grid paper.", "5 × 9: 50 − 5 = 45.", ["5 × 10 = 50.", "50 − 5 = 45."], "Frame: “5 × 9 = ___.”", "Counters in 5 rows of 9.",
          "Writing 14. Response: “5 groups of 9.”", tell="“Try 5 × 10 first.”", tools=[ARR_T(5, 9)]),
        N("In this problem we find edges of prisms.", "Each prism has 9 edges. 5 prisms: 5 × 9 = 45.", ["1 prism: 9 edges.", "5 prisms: 5 × 9.", "50 − 5 = 45."],
          "Pre-teach “prism”, “edge”: run a finger along an edge. Frame: “5 prisms have ___ edges.”", "A real prism or straws.", "Writing 14. Response: “5 groups of 9.”",
          tell="“Each prism is a group of 9.”", tools=[EQG_T(5, 9)]),
        N("In this problem we group into 9s.", "Teams of 9: how many 9s in 81? 9 × 9 = 81, so 9 teams.", ["Think: ___ × 9 = 81.", "9 × 9 = 81.", "9 teams."],
          "Frame: “There are ___ teams.”", "Multiplication chart: find 81 in the 9s column.", "Writing 72. Response: “How many teams, not how many players?”",
          tell="“Use the inverse: ___ × 9 = 81.”", tools=[MC_T(9)]),
        N("In this problem we choose the answer.", "8 × 9 = 80 − 8 = 72.", ["8 × 10 = 80.", "80 − 8 = 72.", "Circle c)."], "Frame: “8 × 9 = ___.”",
          "Multiplication chart.", "Circling 17 (8 + 9). Response: “8 groups of 9.”", tell="“Work it out, then circle.”", tools=[MC_T(9)]),
        N("In this problem we multiply, then subtract.", "4 boxes of 9: 36 pens. She gives away 6: 36 − 6 = 30.", ["4 × 9 = 36.", "36 − 6 = 30.", "Write 30."],
          "Pre-teach “gives away”. Frame: “Sara has ___ pens now.”", "A bar model: 36, take 6.", "Stopping at 36. Response: “She gave some away.”",
          tell="“2 steps: multiply, then subtract.”", reveals="× 9 in a 2-step story. Skip if overloaded.", tools=[BAR_T(36, 4, 9)]),
        N("In this problem we explain.", "7 × 10 = 70 is 7 groups of 10. 9 is 1 less than 10, so take 1 from each of the 7 groups: 70 − 7 = 63. True.",
          ["7 × 10 = 70.", "70 − 7 = 63.", "Circle True."], "Frame: “Max is right because ___.”", "An array of 7 rows of 10; cover 1 column.",
          "Saying 70 − 1. Response: “Each row loses 1. How many rows?”", tell="“Think: 7 groups lose 1 each.”",
          reveals="Explains the × 10 − 1 group strategy. Skip if overloaded.", tools=[ARR_T(7, 9)]),
    ],
    "exit": [
        N("In this problem we multiply by 9.", "6 × 9 = 60 − 6 = 54.", ["6 × 10 = 60.", "60 − 6 = 54."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 15. Note it.", reveals="× 9 in context."),
        N("In this problem we complete a fact family.", "4 × 9 = 36, 9 × 4 = 36, 36 ÷ 4 = 9, 36 ÷ 9 = 4.", ["Find 4 × 9.", "Write the other facts."],
          "Read the question aloud.", "Read aloud.", "Writing 36 ÷ 9 = 9. Note it.", reveals="× and ÷ 9 from one family."),
    ],
})
