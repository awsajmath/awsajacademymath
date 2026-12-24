"""Grade 3 · Multiply and divide by 9 (G3 W02).
Sources: WRM Year 4 Autumn Block 4 (Multiplication and division A) Step 4 teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). Multiplying by 9 is counting equal groups of 9 (ten frames with 9, boxes of 9);
a strategy: × 10, then take away 1 group (6 × 9 = 60 − 6 = 54). Dividing by 9 is sharing into 9 groups or grouping into
9s (27 fish, 9 tanks). One array gives a fact family of 4. Contexts: teams of 9 players, triangular prisms with 9
edges. Test formats practised: 4-option multiple choice, True / False equations, a 2-step word problem with its own
working grid, "Explain". Simplified for Grade 3 (SPED / ELL). Year build yb76."""
from defs._yb76_g3 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis,
                           array, frames, frames_grid, prism, ff, plates_grid, arr10, MC_T, BAR_T, EQG_T, ARR_T, NL_T, CNT_T)

SP = " &nbsp; &nbsp; "  # 2 facts on one line (keeps the exit ticket within half a page)
ARR10 = lambda r: {"k": "array", "rows": r, "cols": 10, "split": 9, "showTotal": True, "label": f"Array: {r} rows of 10, take 1 from each"}
PW36 = {"k": "barmodel", "mode": "partwhole", "whole": 36, "parts": [6, "?"], "unit": "pens", "answer": 30}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)

WARM4 = [
    calc("4 × 8 =", "32", "Multiply", "fluency"),
    Wm(wq("Write the number.", None, "500 + 62 = {B}"), "562", "500 + 62 = ___", "Place value", "last week"),
    calc("75 + 18 =", "93", "Add", "last term"),
    Wm(wq("Write the time.", None, "30 minutes after 4:15 is {B}"), "4:45", "30 minutes after 4:15 is ___", "Time", "last term"),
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
        dict(stars=1, prompt="Find the answer.", work=big("90 ÷ 9 ="), calc=True, a="10"),
        dict(stars=2, prompt="A prism has 9 edges. How many edges do 5 prisms have?", svg=prism(), work=fr("5 × 9 = {B}"), a="45"),
        dict(stars=2, prompt="There are 81 players. 9 players are in each team. How many teams?", work=fr("81 ÷ 9 = {B}"), calc=False, a="9"),
        dict(stars=2, prompt="Which is 11 × 9? Circle.", work=mc(["20", "90", "99", "119"]), a="c) 99 (110 − 11)"),
        dict(stars=3, prompt="Sara has 4 boxes of 9 pens. She gives away 6 pens. How many pens does Sara have now?",
             work=frs("4 × 9 = {B}", "{B} − 6 = {B}"), a="36; 30", multistep=True),
        dict(stars=3, prompt="Majid says: “7 × 9 = 70 − 7.” Is Majid right? Circle. Explain why.", work=TF + frs("7 × 10 = {B}", "70 − 7 = {B}"),
             a="True. 7 × 10 = 70 is 7 groups of 10; take 1 from each group: 70 − 7 = 63 = 7 × 9.", multistep=True),
    ],
    exit=[
        dict(prompt="A prism has 9 edges. How many edges do 8 prisms have?", work=fr("8 × 9 = {B}"), a="72"),
        dict(prompt="Complete the fact family.", work=frs("5 × 9 = {B}" + SP + "9 × 5 = {B}", "45 ÷ 5 = {B}" + SP + "45 ÷ 9 = {B}"), a="45; 45; 9; 5"),
    ],
)
L["student_intro"] = "In this lesson we will multiply and divide by 9. We use equal groups, arrays and the 10s."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 blocks for box 2 and box 3, and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 4 · Multiply and divide by 9"
L["guide_url"] = "https://drive.google.com/file/d/1syYxPdBsaIwIoSUull0EABB1pjNBSZze/view"
L["guide"] = guide(
    one="Multiplying by 9 means counting equal groups of 9; dividing by 9 is sharing into 9 groups or grouping into 9s: “___ groups of 9, ___ altogether.”",
    dnm="× 9 is × 10, then take away 1 group (6 × 9 = 60 − 6). Say which number is shared and into how many groups. One array gives 4 facts.",
    model="Ten frames with 9 (1 empty box each), an array of rows of 10 with the 10th counter empty, arrays for fact families.",
    avoid="The finger trick or digit-sum as a proof; reciting the 9s from 1 × 9; facts beyond 12 × 9.",
    strands=["multiply (fluency)", "place value (last week)", "add (last term)", "time (last term)"],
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
    skip="Protect: equal groups of 9 and ÷ 9 (★ and ★★). Leave Sara's pens and Majid's statement until × 9 is secure.",
    exits=["72. Shows: × 9 in context.", "45, 45, 9, 5. Shows: reads × and ÷ facts from one family."],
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

_NOTES = {
    "prereq": [
        N("In this problem we multiply by 10.", "4 tens = 40.", ["4 groups of 10.", "Write 40."], "Frame: “4 × 10 = ___.”", "Base 10 rods.",
          "Writing 14. Response: “4 groups of 10.”", stuck="Gate: if × 10 is not secure, practice it first.", tools=[MC_T(10)]),
        N("In this problem we subtract.", "40 − 4: back 4 from 40 is 36.", ["Start at 40.", "Count back 4."], "Frame: “40 − 4 = ___.”", "Number line 30 to 40.",
          "Writing 44. Response: “Subtract: go back.”", tools=[NL_T(30, 40, 1, marks=[40], jumps=[[40, 36, "−4"]])]),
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
          student="“6 × 10 = 60. 60 − 6 = 54. 6 × 9 = 54.”", tools=[ARR10(6), ARR_T(6, 9)]),
    ],
    "wedo": [
        N("In this problem we share into 9 groups.", "27 fish shared into 9 tanks: 3 in each, because 9 × 3 = 27.", ["Draw 1 fish in each tank.", "Go around again.", "Stop at 27."],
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
        N("In this problem we divide by 9.", "90 ÷ 9: how many 9s make 90? 10 × 9 = 90, so 90 ÷ 9 = 10.", ["Think: ___ × 9 = 90.", "10 × 9 = 90.", "Write 10."], "Frame: “90 ÷ 9 = ___.”",
          "Counters in 10 rows of 9.", "Writing 81 (90 − 9). Response: “How many groups of 9 make 90?”", tell="“Use the inverse: ___ × 9 = 90.”", tools=[MC_T(9), ARR_T(10, 9)]),
        N("In this problem we find edges of prisms.", "Each prism has 9 edges. 5 prisms: 5 × 9 = 45.", ["1 prism: 9 edges.", "5 prisms: 5 × 9.", "50 − 5 = 45."],
          "Pre-teach “prism”, “edge”: run a finger along an edge. Frame: “5 prisms have ___ edges.”", "A real prism or straws.", "Writing 14. Response: “5 groups of 9.”",
          tell="“Each prism is a group of 9.”", tools=[EQG_T(5, 9)]),
        N("In this problem we group into 9s.", "Teams of 9: how many 9s in 81? 9 × 9 = 81, so 9 teams.", ["Think: ___ × 9 = 81.", "9 × 9 = 81.", "9 teams."],
          "Frame: “There are ___ teams.”", "Multiplication chart: find 81 in the 9s column.", "Writing 72. Response: “How many teams, not how many players?”",
          tell="“Use the inverse: ___ × 9 = 81.”", tools=[MC_T(9)]),
        N("In this problem we choose the answer.", "11 × 9 = 110 − 11 = 99: × 10, then take away 1 group of 11.", ["11 × 10 = 110.", "110 − 11 = 99.", "Circle c)."], "Frame: “11 × 9 = ___.”",
          "Multiplication chart.", "Circling 20 (11 + 9). Response: “11 groups of 9.”", tell="“Work it out, then circle.”", tools=[MC_T(9), ARR_T(11, 9)]),
        N("In this problem we multiply, then subtract.", "4 boxes of 9: 36 pens. She gives away 6: 36 − 6 = 30.", ["4 × 9 = 36.", "36 − 6 = 30.", "Write 30."],
          "Pre-teach “gives away”. Frame: “Sara has ___ pens now.”", "A bar model: 36, take 6.", "Stopping at 36. Response: “She gave some away.”",
          tell="“2 steps: multiply, then subtract.”", reveals="× 9 in a 2-step story. Skip if overloaded.", tools=[EQG_T(4, 9), PW36]),
        N("In this problem we explain.", "7 × 10 = 70 is 7 groups of 10. 9 is 1 less than 10, so take 1 from each of the 7 groups: 70 − 7 = 63. True.",
          ["7 × 10 = 70.", "70 − 7 = 63.", "Circle True."], "Frame: “Majid is right because ___.”", "An array of 7 rows of 10; cover 1 column.",
          "Saying 70 − 1. Response: “Each row loses 1. How many rows?”", tell="“Think: 7 groups lose 1 each.”",
          reveals="Explains the × 10 − 1 group strategy. Skip if overloaded.", tools=[ARR10(7), ARR_T(7, 9)]),
    ],
    "exit": [
        N("In this problem we multiply by 9.", "8 prisms of 9 edges: 8 × 9 = 80 − 8 = 72.", ["8 × 10 = 80.", "80 − 8 = 72."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 17 (8 + 9). Note it.", reveals="× 9 in context.", tools=[EQG_T(8, 9)]),
        N("In this problem we complete a fact family.", "5 × 9 = 45, 9 × 5 = 45, 45 ÷ 5 = 9, 45 ÷ 9 = 5.", ["Find 5 × 9.", "Write the other facts."],
          "Read the question aloud.", "Read aloud.", "Writing 45 ÷ 9 = 9. Note it.", reveals="× and ÷ 9 from one family.", tools=[ARR_T(5, 9)]),
    ],
}

# Visual / concrete support card for every problem (26 Nov).
_SUP = {
    "prereq": [
        S(["Take 4 ten rods.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 rods of 10.", "Count in 10s."],
          "“4 × 10 is 4 groups of 10: 4 tens is 40.”", "Count in 10s on fingers: 1 finger for each 10.", [{"k": "bundles", "tens": 4, "ones": 0}, MC_T(10)]),
        S(["Take 4 ten rods.", "Exchange 1 ten for 10 ones.", "Take away 4 ones: 36."], ["Draw a number line from 30 to 40.", "Jump back 4 from 40."],
          "“We take 4 ones from 40, so we go back 4.”", "Do 10 − 4 = 6 first. 40 − 4 ends in 6 too.", [NL_T(30, 40, 1, marks=[40], jumps=[[40, 36, "−4"]])]),
        S(["Make 3 groups of 3 counters.", "Count in 3s: 3, 6, 9."], ["Draw 3 circles with 3 dots in each.", "Count all the dots."],
          "“3 × 3 is 3 groups of 3.”", "Act it out: 3 children each hold 3 cubes.", [EQG_T(3, 3)]),
    ],
    "ido": [
        S(["Put 9 counters in each of 4 ten frames.", "Count in 9s: 9, 18, 27, 36.", "Or count 40 and take the 4 empty boxes."],
          ["Draw 4 ten frames.", "Leave 1 box empty in each.", "Count the dots in 9s."],
          "“Each frame has 9. 4 groups of 9 is 36.”", "Fill each frame to 10 first, then take 1 out of each.", [EQG_T(4, 9), {"k": "tenframe", "count": 9, "frames": 1}]),
        S(["Make 6 rows of 10 counters: 60.", "Take 1 counter off each row: 6 off.", "Count what is left: 54."],
          ["Draw 6 rows of 10 dots.", "Cross out the last dot in each row.", "60 − 6 = 54."],
          "“9 is 1 less than 10. Each row has 1 too many, so we take away 1 group of 6.”", "Try 2 × 9 first: 20 − 2 = 18.", [ARR10(6)]),
    ],
    "wedo": [
        S(["Put 9 cups on the table.", "Share 27 counters, 1 in each cup, around and around.", "Count 1 cup: 3."],
          ["Draw 9 circles for the tanks.", "Draw 1 dot in each, then again, until 27.", "Count the dots in 1 circle."],
          "“We share 27 into 9 equal groups. 9 × 3 = 27, so each tank has 3.”", "Share 9 counters into 9 cups first.", [BAR_T(27, 9, 3), EQG_T(9, 3)]),
        S(["Make 3 rows of 9 counters.", "Say: 3 rows of 9 = 27. 9 columns of 3 = 27.", "Share the 27 back into 3 rows, then into 9 columns."],
          ["Draw the array.", "Ring the 3 rows.", "Ring the 9 columns."],
          "“One array, 4 facts: 2 × facts and 2 ÷ facts.”", "Write the 2 × facts first, then the 2 ÷ facts.", [ARR_T(3, 9)]),
        S(["Make 9 rows of 3 counters. Turn the array: 3 rows of 9. Same total.", "Make 4 rows of 9 counters. Count: 36, not 35."],
          ["Draw 4 rows of 10 dots.", "Cross out 1 dot in each row: 40 − 4 = 36."],
          "“Turning an array does not change the total. 9 × 4 = 36.”", "Check one fact at a time.", [ARR_T(3, 9), ARR10(4)]),
    ],
    "youdo": [
        S(["Put 9 counters in each of 2 ten frames.", "Count: 9 + 9 = 18."], ["Draw 2 ten frames with 1 box empty in each.", "Count the dots."],
          "“2 groups of 9 is double 9: 18.”", "Fill both frames to 10 (20), then take 2 away.", [EQG_T(2, 9), {"k": "tenframe", "count": 9, "count2": 9, "frames": 2}]),
        S(["Make 7 groups of 9 cubes, 1 for each team.", "Count in 9s, or count 70 and take 7."], ["Draw 7 rows of 10 dots.", "Cross out 1 dot in each row: 70 − 7 = 63."],
          "“7 teams of 9 players is 7 × 9.”", "Act it out: 7 children each hold 9 cubes.", [EQG_T(7, 9), ARR10(7)]),
        S(["Take 90 counters.", "Make groups of 9.", "Count the groups: 10."], ["Draw 10 rows of 9 dots.", "Count the rows."],
          "“90 ÷ 9 asks: how many 9s make 90? 10 × 9 = 90.”", "Use the multiplication chart, 9s column: find 90.", [ARR_T(10, 9), MC_T(9)]),
        S(["Make 5 groups of 9 straws, 1 group for each prism.", "Count in 9s: 9, 18, 27, 36, 45."], ["Draw 5 rows of 10 dots.", "Cross out 1 in each row: 50 − 5 = 45."],
          "“Each prism is a group of 9 edges. 5 groups of 9.”", "Count the 9 edges on a real prism first.", [EQG_T(5, 9), ARR10(5)]),
        S(["Take 81 counters.", "Make teams of 9.", "Count the teams: 9."], ["Draw a bar of 81 split into parts of 9.", "Count the parts."],
          "“We group 81 players into 9s. 9 × 9 = 81, so 9 teams.”", "Start with 18 players: 2 teams.", [{"k": "barmodel", "mode": "group", "total": 81, "each": 9, "groups": "?", "answer": 9}, MC_T(9)]),
        S(["Make 11 rows of 10 counters: 110.", "Take 1 counter off each row: 11 off.", "Count what is left: 99."], ["Draw 11 rows of 10 dots.", "Cross out 1 in each row.", "110 − 11 = 99."],
          "“11 × 9 is 11 × 10, take away 1 group of 11.”", "Find 10 × 9 = 90 first, then add 1 more 9.", [ARR10(11)]),
        S(["Make 4 groups of 9 pens with cubes: 36.", "Take away 6 cubes.", "Count what is left: 30."], ["Draw a bar for 36.", "Cut off a part of 6.", "The other part is 30."],
          "“First find all the pens. Then take away the pens she gives.”", "Do step 1 with a partner, step 2 alone.", [EQG_T(4, 9), PW36]),
        S(["Make 7 rows of 10 counters: 70.", "Take 1 off each row: 7 off.", "Count what is left: 63. Majid is right."], ["Draw 7 rows of 10 dots.", "Cross out the 10th dot in each row.", "Count: 63."],
          "“9 is 1 less than 10. Each of the 7 rows loses 1, so we take away 7, not 1.”", "Check Majid with 2 × 9 = 20 − 2 first.", [ARR10(7)]),
    ],
    "exit": [
        S(["Make 8 groups of 9 straws.", "Count 80 and take 8: 72."], ["Draw 8 rows of 10 dots.", "Cross out 1 in each row: 80 − 8 = 72."],
          "“Each prism is a group of 9.”", "Exit ticket: support only after the student tries alone.", [EQG_T(8, 9)]),
        S(["Make 5 rows of 9 counters: 45.", "Share 45 into 5 rows, then into 9 columns."], ["Draw the array: 5 rows of 9.", "Ring the rows, then the columns."],
          "“One array, 4 facts.”", "Exit ticket: support only after the student tries alone.", [ARR_T(5, 9)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 8.", steps=["Read 4 × 8.", "Double 8: 16.", "Double 16: 32."],
       point="4 × 8 is 4 groups of 8. × 4 is double, then double again.", ell="Frame: “4 × 8 = ___.”", tier2="Give a multiplication chart, 8s column.",
       watch="Writing 12 (4 + 8). Response: “4 groups of 8, not 4 add 8.”", tools=[MC_T(8), ARR_T(4, 8)],
       support=S(["Make 4 rows of 8 counters.", "Count in 8s: 8, 16, 24, 32."], ["Draw 4 rows of 8 dots.", "Count each row in 8s."],
                 "“4 × 8 is 4 groups of 8. Double 8 is 16, double 16 is 32.”", "Start with 2 × 8 = 16.", [ARR_T(4, 8)])),
    gd(intro="In this box we make a number from its parts.", steps=["Read 500 + 62.", "5 hundreds, 6 tens, 2 ones.", "Write 562."],
       point="500 is 5 hundreds; 62 is 6 tens and 2 ones. Each digit goes in its place.", ell="Frame: “500 + 62 = ___.”",
       tier2="Give base 10 blocks: 5 hundreds, 6 tens, 2 ones.", watch="Writing 50062. Response: “How many hundreds? Tens? Ones?”",
       tools=[{"k": "pvchart", "digits": 562}, {"k": "partwhole", "whole": 562, "parts": [500, 62]}],
       support=S(["Make 500 with 5 hundred flats.", "Add 6 tens and 2 ones.", "Read the number: 562."], ["Draw a place value chart.", "Write 5 in hundreds, 6 in tens, 2 in ones."],
                 "“The digits go in their places: 5 hundreds, 6 tens, 2 ones.”", "Do 50 + 6 first.", [{"k": "pvchart", "digits": 562}])),
    gd(intro="In this box we add.", steps=["Write 75 + 18 in columns.", "Ones: 5 + 8 = 13. Exchange 10 ones for 1 ten.", "Tens: 7 + 1 + 1 = 9.", "Write 93."],
       point="When the ones make 10 or more, we exchange 10 ones for 1 ten.", ell="Frame: “75 + 18 = ___.”", tier2="Give base 10 blocks to make 75 and 18.",
       watch="Writing 813 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”",
       tools=[{"k": "column", "op": "+", "a": 75, "b": 18}, NL_T(70, 95, 5, marks=[75], jumps=[[75, 85, "+10"], [85, 93, "+8"]])],
       support=S(["Make 75 and 18 with tens and ones.", "Put the ones together: 13.", "Exchange 10 ones for 1 ten.", "Count: 9 tens and 3 ones."],
                 ["Draw a number line.", "Jump 10 from 75 to 85.", "Jump 8 from 85 to 93."],
                 "“13 ones is 1 ten and 3 ones, so we exchange.”", "Try 75 + 10 first, then add 8.", [{"k": "column", "op": "+", "a": 75, "b": 18}])),
    gd(intro="In this box we find a time.", steps=["Start at 4:15.", "30 minutes: the minute hand goes half way around.", "Write 4:45."],
       point="30 minutes is half an hour. 15 + 30 = 45 minutes past 4.", ell="Frame: “30 minutes after 4:15 is ___.”", tier2="Give a clock with hands to move.",
       watch="Writing 4:30 or 5:15. Response: “Add 30 minutes to the minutes: 15 + 30.”", tools=[{"k": "clock", "time": "4:15", "to": "4:45"}],
       support=S(["Set a clock to 4:15.", "Move the minute hand on 30 minutes, 5 at a time.", "Read the time: 4:45."], ["Draw a time line from 4:15.", "Jump 30 minutes.", "Write 4:45."],
                 "“The hour stays 4. The minutes go from 15 to 45.”", "Count on in 5s on the clock face: 20, 25 ... 45.", [{"k": "clock", "time": "4:15", "to": "4:45"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}, {"k": "multchart", "col": 8}],
        [{"k": "pvchart", "digits": 562}, {"k": "base10", "a": 562, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 562, "split": True}],
        [{"k": "base10", "a": 75, "b": 18, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 75, "b": 18}, {"k": "numberline", "from": 70, "to": 95, "step": 5, "marks": [75], "jumps": [[75, 85, "+10"], [85, 93, "+8"]]}],
        [{"k": "clock", "time": "4:15", "to": "4:45"}, {"k": "timeline", "start": "4:15", "end": "4:45", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "marks": [40], "jumps": [[40, 36, "−4"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [4, "?"], "answer": 36}, {"k": "column", "op": "-", "a": 40, "b": 4, "mode": "steps"}],
        [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 6 rows of 10, take 1 from each"}, {"k": "countingstick", "step": 10, "ask": [6]}, {"k": "multchart", "col": 10, "hit": [6, 10]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 27, "groups": 9, "each": 3}, {"k": "barbuilder", "story": "Share 27 fish into 9 tanks. How many fish in each tank?", "target": {"mode": "share", "total": 27, "groups": 9, "each": 3}}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [3]}, {"k": "multchart", "col": 9, "hit": [3, 9]}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 7 rows of 10, take 1 from each"}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 10, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "equalgroups", "groups": 5, "each": 9, "total": 45}, {"k": "array", "rows": 5, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 5 rows of 10, take 1 from each"}, {"k": "countingstick", "step": 9}],
        [{"k": "barmodel", "mode": "group", "total": 81, "each": 9, "groups": "?", "answer": 9}, {"k": "barbuilder", "story": "There are 81 players. 9 players are in each team. How many teams?", "target": {"mode": "group", "total": 81, "each": 9, "groups": "?", "answer": 9}}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}],
        [{"k": "array", "rows": 11, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 36, "parts": [6, "?"], "unit": "pens", "answer": 30}, {"k": "barbuilder", "story": "Sara has 4 boxes of 9 pens. She gives away 6 pens. How many pens does Sara have now?", "target": {"mode": "partwhole", "whole": 36, "parts": [6, "?"], "unit": "pens", "answer": 30}}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}],
        [{"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 7 rows of 10, take 1 from each"}, {"k": "countingstick", "step": 10, "ask": [7]}, {"k": "multchart", "col": 10, "hit": [7, 10]}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 8, "each": 9, "total": 72}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "array", "rows": 5, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [5]}, {"k": "multchart", "col": 9, "hit": [5, 9]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 4, "cols": 8, "showTotal": True}, {"k": "array", "rows": 4, "cols": 8, "showTotal": True}),
        ({"k": "base10", "a": 562, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 562}),
        ({"k": "column", "op": "+", "a": 75, "b": 18}, {"k": "numberline", "from": 70, "to": 95, "step": 5, "marks": [75], "jumps": [[75, 85, "+10"], [85, 93, "+8"]]}),
        ({"k": "clock", "time": "4:15", "to": "4:45"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "countingstick", "step": 10}),
        ({"k": "base10", "a": 40, "b": 4, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "marks": [40], "jumps": [[40, 36, "−4"]]}),
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": 9}, {"k": "equalgroups", "groups": 3, "each": 3, "total": 9}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 6 rows of 10, take 1 from each"}, {"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 6 rows of 10, take 1 from each"}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 9, "each": 3, "total": 27}, {"k": "equalgroups", "groups": 9, "each": 3, "total": 27}),
        ({"k": "equalgroups", "groups": 3, "each": 9, "total": "?", "answer": 27}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 7, "each": 9, "total": 63}, {"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 7 rows of 10, take 1 from each"}),
        ({"k": "equalgroups", "groups": 10, "each": 9, "total": "?", "answer": 90}, {"k": "array", "rows": 10, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 9, "total": 45}, {"k": "array", "rows": 5, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 5 rows of 10, take 1 from each"}),
        ({"k": "barmodel", "mode": "group", "total": 81, "each": 9, "groups": "?", "answer": 9}, {"k": "barmodel", "mode": "group", "total": 81, "each": 9, "groups": "?", "answer": 9}),
        ({"k": "array", "rows": 11, "cols": 9, "showTotal": True}, {"k": "array", "rows": 11, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "barmodel", "mode": "partwhole", "whole": 36, "parts": [6, "?"], "unit": "pens", "answer": 30}),
        ({"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 7 rows of 10, take 1 from each"}, {"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True, "label": "Array: 7 rows of 10, take 1 from each"}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 8, "each": 9, "total": 72}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 9, "total": "?", "answer": 45}, {"k": "array", "rows": 5, "cols": 9, "showTotal": True}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve with Equal groups bars; the one-step
# stories get their lines from the automatic pass (lessons.py, defs/_wordprob.auto) ----------
import defs._wordprob as WP  # noqa: E402
_g = "g3"
WP.rcdws(L, {}, {
    ("youdo", 6): dict(steps=WP.two(_g, "4, 9 and 6", "Equal groups", "4 × 9 = 36", "Take away", "36 − 6 = 30", "Point to 36 in both bars.")),
})
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>" + L["intro"]["rule"])
