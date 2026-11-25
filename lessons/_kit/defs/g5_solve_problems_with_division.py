"""Grade 5 · Solve problems with division (G5 W05).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 13 teaching slides and its
Guide D teaching guide (Curriculum Hub). Choose a smart way to divide: partition the number into parts that divide
easily (part-whole model), divide by factors (÷ 6 is ÷ 2 then ÷ 3), or use known facts; then answer the question,
deciding what a remainder means (round up for buses, down for full boxes). Test formats practised: 4-option multiple
choice, "circle all that are true", "Explain". Qatari money. Simplified for Grade 5 (SPED / ELL). Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, Wm, calc, mc, pw, yes_no, lines, PW_T, BAR_T, EQG_T)

PART = lambda a, b, d, w: frs(f"{a} ÷ {d} = {{B}}", f"{b} ÷ {d} = {{B}}", f"{w} ÷ {d} = {{B}}")
COL_T = lambda a, b: {"k": "column", "op": "÷", "a": a, "b": b}

WARM4 = [
    calc("72 ÷ 8 =", "9", "Divide", "fluency"),
    calc("1,368 ÷ 4 =", "342", "Divide", "last week"),
    calc("5,000 − 1,236 =", "3,764", "Subtract", "last month"),
    Wm(fr("Round 4,567 to the nearest 100: {B}"), "4,600", "Round 4,567 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G5_Solve_problems_with_division", warm_h=30, check_h=46,
    tools=["partwhole", "barmodel", "column", "multchart"],
    grade="Grade 5",
    title="Solve problems with division",
    ican="I can choose a smart way to divide and answer the question.",
    ccss="5.NBT.B.6, 4.OA.A.3",
    wrm="WRM Year 6 · Autumn Block 2 · Step 13",
    prereq=[
        calc("600 ÷ 6 =", "100", "Divide", "check"),
        calc("180 ÷ 6 =", "30", "Divide", "check"),
        calc("84 ÷ 4 =", "21", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("factor", "a number that divides another with no remainder"),
               ("remainder", "the amount left over after we divide")],
        svg=pw(780, [600, 180]),
        rule="Partition the number into parts you can divide. Divide each part. Add the answers. Then answer the question.",
        stem="I partition ___ into ___ and ___ because both divide by ___.",
    ),
    ido=[
        dict(prompt="Use a part-whole model: 560 ÷ 4.", svg=pw(560, [400, 160]), work=PART(400, 160, 4, 560), a="100; 40; 140",
             notes="400 and 160 both divide by 4 easily. 100 + 40 = 140."),
        dict(prompt="Divide by factors: 720 ÷ 6.", work=frs("6 = 2 × 3", "720 ÷ 2 = {B}", "{B} ÷ 3 = {B}"), a="360; 360 ÷ 3 = 120",
             notes="÷ 6 is the same as ÷ 2, then ÷ 3, because 2 × 3 = 6."),
        dict(wide=True, prompt="A bus holds 40 people. 130 people go on a trip. How many buses are needed?",
             work=frs("130 ÷ 40 = {B} r {B}", "{B} buses are needed."), a="3 r 10. 4 buses: the 10 people need a bus too.", multistep=True),
    ],
    wedo=[
        dict(prompt="Use a part-whole model: 780 ÷ 6.", svg=pw(780, [None, None]),
             work=frs("{B} ÷ 6 = {B}", "{B} ÷ 6 = {B}", "780 ÷ 6 = {B}"), a="600 ÷ 6 = 100; 180 ÷ 6 = 30; 130"),
        dict(prompt="Tiny says: “To divide by 6, divide by 2, then by 2, then by 2.” Is Tiny correct? Explain.",
             work=yes_no() + fr("2 × 2 × 2 = {B}") + lines(1), a="No. 2 × 2 × 2 = 8, so that divides by 8. Divide by 2, then by 3."),
        dict(prompt="68,000 ÷ 20 = ? Circle the answer.", work=mc(["340", "3,400", "34,000", "1,360,000"]), a="b) 3,400"),
    ],
    youdo=[
        dict(stars=1, prompt="Use a part-whole model: 840 ÷ 4.", svg=pw(840, [800, 40]), work=PART(800, 40, 4, 840), a="200; 10; 210"),
        dict(stars=1, prompt="Use a part-whole model: 636 ÷ 6.", svg=pw(636, [600, 36]), work=PART(600, 36, 6, 636), a="100; 6; 106"),
        dict(stars=1, prompt="Divide by factors: 480 ÷ 6.", work=frs("480 ÷ 2 = {B}", "{B} ÷ 3 = {B}"), a="240; 240 ÷ 3 = 80"),
        dict(stars=2, prompt="Use a part-whole model: 952 ÷ 7.", svg=pw(952, [None, None]),
             work=frs("{B} ÷ 7 = {B}", "{B} ÷ 7 = {B}", "952 ÷ 7 = {B}"), a="700 ÷ 7 = 100; 252 ÷ 7 = 36; 136"),
        dict(stars=2, prompt="Circle all that are true.", work=mc(["500 ÷ 200 = 2.5", "1,200 ÷ 300 = 4", "4,800 ÷ 60 = 8", "90 ÷ 5 = 18"]),
             a="a), b) and d). 4,800 ÷ 60 = 80."),
        dict(stars=2, wide=True, prompt="Eggs go in boxes of 6. There are 255 eggs. How many boxes can be filled?",
             work=frs("255 ÷ 6 = {B} r {B}", "{B} boxes can be filled."), a="42 r 3. 42 full boxes: 3 eggs are left.", multistep=True),
        dict(stars=3, wide=True, prompt="A school pays QR 960 for 8 footballs. It buys 5 more footballs at the same price. How much do the 5 footballs cost?",
             work=frs("QR&nbsp;960 ÷ 8 = QR&nbsp;{B}", "QR&nbsp;{B} × 5 = QR&nbsp;{B}"), a="QR 120; QR 600", multistep=True),
        dict(stars=3, wide=True, prompt="532 people go on a trip. 1 bus holds 24 people. Amir says: “532 ÷ 24 = 22 r 4, so 22 buses.” Explain why Amir is wrong.",
             work=frs("22 × 24 = {B}", "532 − {B} = {B}", "{B} buses are needed.") + lines(1),
             a="528; 4 people are left. They need a bus too: 23 buses.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use a part-whole model: 868 ÷ 4.", svg=pw(868, [800, 68]), work=PART(800, 68, 4, 868), a="200; 17; 217"),
        dict(wide=True, prompt="A coach seats 24 people. 768 people travel. How many coaches are needed?",
             work=frs("768 ÷ 24 = {B}", "{B} coaches are needed."), a="32 coaches", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will choose a smart way to divide. Then we answer the question."
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 13 · Solve problems with division"
L["guide_url"] = "https://drive.google.com/file/d/1OKR8IXjBIlBA-udl3cE4iOMbD5Jxu9vP/view"
L["guide"] = guide(
    one="The same division can be done in different ways; choose the smartest: partition into friendly parts, divide by factors, or use a fact: “I partition ___ into ___ and ___ because both divide by ___.”",
    dnm="Pick the parts so EACH divides easily (560 = 400 + 160 for ÷ 4). Then read the question: a remainder may mean 1 more (buses) or none (full boxes).",
    model="A part-whole model: the whole on top, friendly parts below, ÷ under each part.",
    avoid="Long division on every problem; ÷ 6 as ÷ 2, ÷ 2, ÷ 2; ignoring the remainder (22 r 4 is 22 buses).",
    strands=["divide (fluency)", "divide 4-digit numbers (last week)", "subtract (last month)", "rounding (last term)"],
    checks=["600 ÷ 6 = 100.", "180 ÷ 6 = 30.", "84 ÷ 4 = 21."],
    gate="if a student cannot divide a multiple of 10 or 100 (180 ÷ 6), stop: use place value counters (18 tens ÷ 6) first.",
    vocab=[("partition", "split a number into parts"), ("factor", "a number that divides another with no remainder"),
           ("remainder", "the amount left over after we divide")],
    words=["“Which parts divide easily?”", "“Is there a quicker way?”", "“What does the remainder mean here?”"],
    routine="Look at the numbers → choose a way → divide → read the question again → decide about the remainder.",
    route=["Part-whole: 560 = 400 + 160; 100 + 40 = 140.", "Factors: 720 ÷ 6 = 720 ÷ 2 ÷ 3.", "Facts: 68,000 ÷ 20 from 68 ÷ 2.",
           "Remainders in stories: buses round up, full boxes round down."],
    ido_watch=["<b>Partitions 560 as 500 + 60:</b> “Does 500 divide by 4 easily? Find parts that do.”", "<b>Answers 3 buses:</b> “Where do the 10 extra people sit?”"],
    talk="Partner A says: “I partition 780 into 600 and 180.” Partner B says: “Both divide by 6.” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “2 × 2 × 2 = ? That divides by 8, not 6.”", "<b>Circles 34,000:</b> “68 ÷ 2 = 34. How many thousands? Then ÷ 10.”"],
    stuck="Give the parts: write 600 and 180 under 780. The student only divides each part.",
    indep="Check every student's first ★ problem within 2 minutes. Part-whole mats and multiplication charts on the tables.",
    skip="Protect: the part-whole problems (★). Leave the ★★★ story problems if needed.",
    exits=["217. Shows: partitions, divides the parts, adds.", "32 coaches. Shows: chooses a method and answers the question."],
    show="Display 68,000 ÷ 20 and 2,815 ÷ 4. “Which is mental and which is written? How do you know?”",
    stems="“I partition ___ into ___ and ___ because both divide by ___.” “The remainder means ___, so the answer is ___.”",
    support="Part-whole mats, place value counters, a multiplication chart, grid paper for written methods.",
)
finish_warm(L, WARM4, "A times-table chart for box 1; grid paper for boxes 2 and 3; a number line for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, factor, remainder.",
                      point="Dividing the parts gives the same answer as dividing the whole, because the parts make the whole: 780 ÷ 6 = 600 ÷ 6 + 180 ÷ 6.",
                      ell="Point to the whole, then each part: “partition”. Show 6 = 2 × 3: “factors”. Choral, partner, alone.",
                      student="“I partition 780 into 600 and 180 because both divide by 6.”",
                      tier2="Part-whole mat with the parts already written. Place value counters to share each part.",
                      watch="Students who split into parts that do not divide. Response: “Does this part divide by 6 easily?”")

attach(L, {
    "prereq": [
        N("In this problem we divide hundreds.", "6 hundreds ÷ 6 = 1 hundred = 100.", ["6 ÷ 6 = 1.", "1 hundred."], "Frame: “6 hundreds ÷ 6 = ___ hundred.”",
          "Hundreds counters.", "Writing 1. Response: “1 what? 1 hundred.”", tools=[EQG_T(6, 100)]),
        N("In this problem we divide tens.", "18 tens ÷ 6 = 3 tens = 30.", ["18 ÷ 6 = 3.", "3 tens."], "Frame: “18 tens ÷ 6 = ___ tens.”",
          "Tens counters.", "Writing 3. Response: “3 tens.”", tools=[EQG_T(6, 30)]),
        N("In this problem we partition to divide.", "84 = 80 + 4; 80 ÷ 4 = 20, 4 ÷ 4 = 1: 21.", ["80 ÷ 4 = 20.", "4 ÷ 4 = 1.", "21."], "Frame: “84 ÷ 4 = ___.”",
          "Part-whole mat.", "Writing 2 or 12. Response: “Divide the tens, then the ones.”",
          stuck="Gate: if dividing tens is not secure, use place value counters first.", tools=[PW_T(84, [80, 4])]),
    ],
    "ido": [
        N("In this problem we use a part-whole model.", "400 and 160 both divide by 4, and they make 560, so 560 ÷ 4 = 100 + 40.",
          ["Partition 560 into 400 and 160.", "400 ÷ 4 = 100.", "160 ÷ 4 = 40.", "100 + 40 = 140."],
          "Point to the whole and the parts. Frame: “I partition 560 into ___ and ___.”", "Part-whole mat with the parts written.",
          "Partitioning 500 + 60. Response: “Does 500 divide by 4 easily?”", say="“Which parts divide easily?”", tools=[PW_T(560, [400, 160])]),
        N("In this problem we divide by factors.", "6 = 2 × 3, so dividing by 2 and then by 3 is the same as dividing by 6.",
          ["6 = 2 × 3.", "720 ÷ 2 = 360.", "360 ÷ 3 = 120."], "Frame: “÷ 6 is ÷ 2, then ÷ 3.”", "Halve 720 first with counters.",
          "Dividing by 2 three times. Response: “2 × 2 × 2 = 8, not 6.”", say="“Is there a quicker way?”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we decide about a remainder.", "130 ÷ 40 = 3 r 10. 3 buses take 120 people. 10 people are left, so they need 1 more bus: 4.",
          ["130 ÷ 40 = 3 r 10.", "10 people have no seat.", "Add 1 bus: 4 buses."], "Frame: “The remainder means ___ people need a bus.”",
          "Bar model: 3 full bars and a part bar.", "Answering 3 buses. Response: “Where do the 10 people sit?”", say="“What does the remainder mean here?”",
          tools=[BAR_T(130, 4, 40)]),
    ],
    "wedo": [
        N("In this problem we choose the parts.", "600 and 180 both divide by 6: 100 + 30 = 130.", ["Choose 600 (6 × 100).", "The rest: 180.", "600 ÷ 6, 180 ÷ 6.", "Add: 130."],
          "Partners choose the parts together.", "Give the first part: 600.", "Choosing 700 + 80. Response: “Does 700 divide by 6 easily?”", tools=[PW_T(780, [600, 180])]),
        N("In this problem we check Tiny.", "÷ 2, ÷ 2, ÷ 2 is ÷ 8 because 2 × 2 × 2 = 8. For ÷ 6 we need 2 × 3.",
          ["2 × 2 × 2 = 8.", "8 is not 6.", "Circle No. Say: ÷ 2, then ÷ 3."], "Frame: “I disagree because ___.”", "Try it on 48: 48 ÷ 2 ÷ 2 ÷ 2 = 6, not 8.",
          "Agreeing with Tiny. Response: “What is 2 × 2 × 2?”", tools=[{"k": "multchart", "col": 2}]),
        N("In this problem we use a fact.", "68,000 ÷ 20: 68 thousands ÷ 2 = 34 thousands = 34,000; then ÷ 10 = 3,400.", ["68 ÷ 2 = 34.", "68,000 ÷ 2 = 34,000.", "÷ 10: 3,400.", "Circle b)."],
          "Frame: “68,000 ÷ 20 = ___.”", "Place value chart.", "Circling 34,000. Response: “We still need ÷ 10.”", tools=[{"k": "pvchart", "digits": 3400}]),
    ],
    "youdo": [
        N("In this problem we use the parts.", "800 ÷ 4 = 200, 40 ÷ 4 = 10: 210.", ["Divide each part.", "Add."], "Frame: “800 ÷ 4 = ___.”", "Part-whole mat.",
          "Writing 21. Response: “800 ÷ 4 is 200, not 20.”", tell="“Divide each part, then add.”", tools=[PW_T(840, [800, 40])]),
        N("In this problem we use the parts.", "600 ÷ 6 = 100, 36 ÷ 6 = 6: 106.", ["Divide each part.", "Add."], "Frame: “36 ÷ 6 = ___.”", "Multiplication chart.",
          "Writing 16. Response: “100 + 6.”", tell="“Add the 2 answers.”", tools=[PW_T(636, [600, 36])]),
        N("In this problem we divide by factors.", "480 ÷ 2 = 240, then 240 ÷ 3 = 80.", ["÷ 2.", "÷ 3."], "Frame: “480 ÷ 2 = ___.”", "Halve with counters.",
          "Dividing by 3 twice. Response: “6 = 2 × 3.”", tell="“÷ 2 first, then ÷ 3.”", tools=[{"k": "multchart", "col": 3}]),
        N("In this problem we choose the parts.", "700 divides by 7: 100. The rest, 252, is 7 × 36. 136.", ["Choose 700.", "952 − 700 = 252.", "252 ÷ 7 = 36.", "136."],
          "Frame: “I partition 952 into ___ and ___.”", "Give 700 as the first part.", "Choosing 900 + 52. Response: “Does 900 divide by 7?”",
          tell="“Find a part that is a multiple of 7.”", tools=[PW_T(952, [700, 252])]),
        N("In this problem we check 4 facts.", "500 ÷ 200 = 2.5 (true); 1,200 ÷ 300 = 4 (true); 4,800 ÷ 60 = 80 (false); 90 ÷ 5 = 18 (true).",
          ["Check each with a fact.", "Circle a), b) and d)."], "Frame: “It is true because ___.”", "Multiplication chart.",
          "Circling c). Response: “48 ÷ 6 = 8, then ×10?”", tell="“Check every one.”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we fill boxes.", "255 ÷ 6 = 42 r 3. Only full boxes count, so 42.", ["255 ÷ 6 = 42 r 3.", "3 eggs cannot fill a box.", "42 boxes."],
          "Pre-teach “filled”. Frame: “___ boxes can be filled.”", "Bar model.", "Answering 43. Response: “Is the last box full?”",
          tell="“Read the question again after you divide.”", tools=[EQG_T(42, 6, 3)]),
        N("In this problem we find a price, then a cost.", "1 football: QR 960 ÷ 8 = QR 120. 5 footballs: QR 120 × 5 = QR 600.",
          ["QR 960 ÷ 8 = QR 120.", "QR 120 × 5 = QR 600."], "Pre-teach “same price”. Frame: “5 footballs cost QR ___.”", "Bar model: 8 equal parts.",
          "Answering QR 120. Response: “That is 1 football. How many does the school buy?”", tell="“Find 1 first.”",
          reveals="Solves a 2-step problem. Skip if overloaded.", tools=[BAR_T(960, 8, 120)]),
        N("In this problem we explain Amir's mistake.", "22 buses take 528 people. 4 people are left, so they need 1 more bus: 23.",
          ["22 × 24 = 528.", "532 − 528 = 4.", "4 people need a bus: 23."], "Frame: “Amir is wrong because ___.”", "Bar model: 22 full bars and a part bar.",
          "Agreeing with Amir. Response: “Where do the 4 people sit?”", tell="“Every person needs a seat.”",
          reveals="Interprets a remainder. Skip if overloaded.", tools=[COL_T(532, 24)]),
    ],
    "exit": [
        N("In this problem we use a part-whole model.", "800 ÷ 4 = 200, 68 ÷ 4 = 17: 217.", ["Divide each part, add."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 2,017 or 27. Note it.", reveals="Partitions, divides the parts, adds."),
        N("In this problem we find how many coaches.", "768 ÷ 24 = 32 (24 × 32 = 768), no remainder: 32 coaches.", ["Choose a method.", "Check the remainder."],
          "Read the question aloud.", "Read aloud.", "Writing 33. Note it.", reveals="Chooses a method and interprets the answer."),
    ],
})
