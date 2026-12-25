"""Grade 5 · Solve problems with division (G5 W05).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 13 teaching slides and its
Guide D teaching guide (Curriculum Hub). Choose a smart way to divide: break apart the number into parts that divide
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
        rule="Break apart the number into parts you can divide. Divide each part. Add the answers. Then answer the question.",
        stem="I break apart ___ into ___ and ___ because both divide by ___.",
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
        dict(prompt="Rashid says: “To divide by 6, divide by 2, then by 2, then by 2.” Is Rashid correct? Explain.",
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
        dict(wide=True, prompt="A bus seats 24 people. 768 people travel. How many buses are needed?",
             work=frs("768 ÷ 24 = {B}", "{B} buses are needed."), a="32 buses", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will choose a smart way to divide. Then we answer the question."
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 13 · Solve problems with division"
L["guide_url"] = "https://drive.google.com/file/d/1OKR8IXjBIlBA-udl3cE4iOMbD5Jxu9vP/view"
L["guide"] = guide(
    one="The same division can be done in different ways; choose the smartest: break apart into friendly parts, divide by factors, or use a fact: “I break apart ___ into ___ and ___ because both divide by ___.”",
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
    ido_watch=["<b>Breaks apart 560 as 500 + 60:</b> “Does 500 divide by 4 easily? Find parts that do.”", "<b>Answers 3 buses:</b> “Where do the 10 extra people sit?”"],
    talk="Partner A says: “I break apart 780 into 600 and 180.” Partner B says: “Both divide by 6.” Swap.",
    wedo_watch=["<b>Agrees with Rashid:</b> “2 × 2 × 2 = ? That divides by 8, not 6.”", "<b>Circles 34,000:</b> “68 ÷ 2 = 34. How many thousands? Then ÷ 10.”"],
    stuck="Give the parts: write 600 and 180 under 780. The student only divides each part.",
    indep="Check every student's first ★ problem within 2 minutes. Part-whole mats and multiplication charts on the tables.",
    skip="Protect: the part-whole problems (★). Leave the ★★★ story problems if needed.",
    exits=["217. Shows: breaks apart, divides the parts, adds.", "32 buses. Shows: chooses a method and answers the question."],
    show="Display 68,000 ÷ 20 and 2,815 ÷ 4. “Which is mental and which is written? How do you know?”",
    stems="“I break apart ___ into ___ and ___ because both divide by ___.” “The remainder means ___, so the answer is ___.”",
    support="Part-whole mats, place value counters, a multiplication chart, grid paper for written methods.",
)
finish_warm(L, WARM4, "A times-table chart for box 1; grid paper for boxes 2 and 3; a number line for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, factor, remainder.",
                      point="Dividing the parts gives the same answer as dividing the whole, because the parts make the whole: 780 ÷ 6 = 600 ÷ 6 + 180 ÷ 6.",
                      ell="Point to the whole, then each part: “break apart”. Show 6 = 2 × 3: “factors”. Choral, partner, alone.",
                      student="“I break apart 780 into 600 and 180 because both divide by 6.”",
                      tier2="Part-whole mat with the parts already written. Place value counters to share each part.",
                      watch="Students who split into parts that do not divide. Response: “Does this part divide by 6 easily?”")

attach(L, {
    "prereq": [
        N("In this problem we divide hundreds.", "6 hundreds ÷ 6 = 1 hundred = 100.", ["6 ÷ 6 = 1.", "1 hundred."], "Frame: “6 hundreds ÷ 6 = ___ hundred.”",
          "Hundreds counters.", "Writing 1. Response: “1 what? 1 hundred.”", tools=[EQG_T(6, 100)]),
        N("In this problem we divide tens.", "18 tens ÷ 6 = 3 tens = 30.", ["18 ÷ 6 = 3.", "3 tens."], "Frame: “18 tens ÷ 6 = ___ tens.”",
          "Tens counters.", "Writing 3. Response: “3 tens.”", tools=[EQG_T(6, 30)]),
        N("In this problem we break apart to divide.", "84 = 80 + 4; 80 ÷ 4 = 20, 4 ÷ 4 = 1: 21.", ["80 ÷ 4 = 20.", "4 ÷ 4 = 1.", "21."], "Frame: “84 ÷ 4 = ___.”",
          "Part-whole mat.", "Writing 2 or 12. Response: “Divide the tens, then the ones.”",
          stuck="Gate: if dividing tens is not secure, use place value counters first.", tools=[PW_T(84, [80, 4])]),
    ],
    "ido": [
        N("In this problem we use a part-whole model.", "400 and 160 both divide by 4, and they make 560, so 560 ÷ 4 = 100 + 40.",
          ["Break apart 560 into 400 and 160.", "400 ÷ 4 = 100.", "160 ÷ 4 = 40.", "100 + 40 = 140."],
          "Point to the whole and the parts. Frame: “I break apart 560 into ___ and ___.”", "Part-whole mat with the parts written.",
          "Breaking apart 500 + 60. Response: “Does 500 divide by 4 easily?”", say="“Which parts divide easily?”", tools=[PW_T(560, [400, 160])]),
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
        N("In this problem we check Rashid.", "÷ 2, ÷ 2, ÷ 2 is ÷ 8 because 2 × 2 × 2 = 8. For ÷ 6 we need 2 × 3.",
          ["2 × 2 × 2 = 8.", "8 is not 6.", "Circle No. Say: ÷ 2, then ÷ 3."], "Frame: “I disagree because ___.”", "Try it on 48: 48 ÷ 2 ÷ 2 ÷ 2 = 6, not 8.",
          "Agreeing with Rashid. Response: “What is 2 × 2 × 2?”", tools=[{"k": "multchart", "col": 2}]),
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
          "Frame: “I break apart 952 into ___ and ___.”", "Give 700 as the first part.", "Choosing 900 + 52. Response: “Does 900 divide by 7?”",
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
          "Read aloud; no prompting.", "Writing 2,017 or 27. Note it.", reveals="Breaks apart, divides the parts, adds."),
        N("In this problem we find how many buses.", "768 ÷ 24 = 32 (24 × 32 = 768), no remainder: 32 buses.", ["Choose a method.", "Check the remainder."],
          "Read the question aloud.", "Read aloud.", "Writing 33. Note it.", reveals="Chooses a method and interprets the answer."),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _PW(n, a, b, d):
    return _S([f"Make {n} with place value counters.", f"Split the counters into 2 piles: {a} and {b}.", f"Share each pile into {d} groups: {a // d} and {b // d}.", f"Put them together: {n // d}."],
              [f"Draw a part-whole model: {n} on top, {a} and {b} below.", f"Write ÷ {d} under each part: {a // d} and {b // d}.", f"Add: {n // d}."],
              f"“{a} and {b} both divide by {d}, and they make {n}.”", [PW_T(n, [a, b]), {"k": "equalgroups", "groups": d, "each": n // d, "total": n}])
def _FA(n, d1, d2):
    m = n // d1
    return _S([f"Make {n} with counters. Share into {d1} groups: {m} in each.", f"Take one group of {m}. Share it into {d2}: {m // d2}."],
              [f"Bar of {n} in {d1} parts: {m}.", f"Split one part into {d2}: {m // d2}."], f"“÷ {d1 * d2} is ÷ {d1}, then ÷ {d2}, because {d1} × {d2} = {d1 * d2}.”",
              [{"k": "barmodel", "mode": "share", "total": n, "groups": d1, "each": m}, {"k": "barmodel", "mode": "share", "total": m, "groups": d2, "each": m // d2}])
def _RM(n, d, unit, up):
    q, r = divmod(n, d)
    end = f"{r} are left, so 1 more {unit}: {q + 1}." if up else f"{r} are left: only {q} full {unit}s."
    return _S([f"Use counters: make groups of {d} from {n} (use tens to go faster).", f"Count the full groups: {q}.", end],
              [f"Bar model: {q} full bars of {d} and a part bar of {r}.", end], "“What does the remainder mean here?”",
              [{"k": "barmodel", "mode": "group", "total": n, "each": d, "groups": q}, {"k": "column", "op": "÷", "a": n, "b": d}])
_SUP = {
    "prereq": [
        _S(["Take 6 hundred counters. Share into 6 groups: 1 hundred each."], ["Draw 6 circles with 100 in each."], "“6 hundreds ÷ 6 = 1 hundred.”", [EQG_T(6, 100)]),
        _S(["Take 18 ten counters. Share into 6 groups: 3 tens each = 30."], ["Draw 6 circles with 3 tens in each."], "“18 tens ÷ 6 = 3 tens.”", [EQG_T(6, 30)]),
        _PW(84, 80, 4, 4),
    ],
    "ido": [_PW(560, 400, 160, 4), _FA(720, 2, 3), _RM(130, 40, "bus", True)],
    "wedo": [
        _PW(780, 600, 180, 6),
        _S(["Take 48 counters. Halve 3 times: 24, 12, 6. That is ÷ 8, not ÷ 6.", "Now halve once (24) and share into 3 (8): 48 ÷ 6 = 8."], ["Write 2 × 2 × 2 = 8 and 2 × 3 = 6."],
           "“The factors must multiply to 6.”", [{"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": 8}]),
        _S(["Show 68 thousands with counters. Share into 2: 34 thousands.", "÷ 10: slide each counter 1 place right: 3,400."], ["Write 20 = 2 × 10. 68,000 ÷ 2 = 34,000; ÷ 10 = 3,400."],
           "“÷ 20 is ÷ 2, then ÷ 10.”", [{"k": "pvchart", "digits": "34,000", "cols": ["TTh", "Th", "H", "T", "O"]}]),
    ],
    "youdo": [
        _PW(840, 800, 40, 4), _PW(636, 600, 36, 6), _FA(480, 2, 3), _PW(952, 700, 252, 7),
        _S(["Check each with counters or a multiplication fact: 200 × 2.5 = 500, 300 × 4 = 1,200, 60 × 80 = 4,800, 5 × 18 = 90."], ["Write the multiplication check under each card."],
           "“Check with multiplication.”", [{"k": "multchart", "col": 6}, {"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": 18}]),
        _RM(255, 6, "box", False),
        _S(["Share QR 960 in play notes into 8 piles: QR 120 each (1 football).", "Make 5 piles of QR 120: QR 600."], ["Bar of 960 in 8 parts of 120.", "Then 5 parts of 120 = 600."],
           "“First the price of 1, then 5.”", [{"k": "barmodel", "mode": "share", "total": 960, "groups": 8, "each": 120}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 120, "total": 600}]),
        _RM(532, 24, "bus", True),
    ],
    "exit": [_PW(868, 800, 68, 4), _RM(768, 24, "coach", True)],
}
_SUP["exit"][1]["concrete"][2] = "No people are left: 32 buses."
_SUP["exit"][1]["visual"] = ["Bar model: 32 full bars of 24.", "No part bar: exactly 32 buses."]
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we divide 72 by 8.", steps=["Think: 8 × ? = 72.", "8 × 9 = 72.", "72 ÷ 8 = 9."], point="Division undoes multiplication: 72 shared into 8 groups is 9 each.",
          ell="Frame: “72 divided by 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 8 or 7. Response: “Check: 8 × 9.”", tools=[{"k": "multchart", "col": 8, "hit": [9, 8]}],
          support=_S(["Take 72 counters. Share into 8 groups: 9 each."], ["Draw an 8 by 9 array. Count one row: 9."], "“8 groups of 9 make 72.”", [EQG_T(8, 9)])),
    _gd26(intro="In this box we divide 1,368 by 4.", steps=["13 hundreds ÷ 4 = 3, 1 left: exchange.", "16 tens ÷ 4 = 4.", "8 ones ÷ 4 = 2: 342."], point="We share each place and exchange what is left into the next place.",
          ell="Frame: “1,368 divided by 4 is ___.”", tier2="Place value counters in 4 groups.", watch="Writing 3,042 (a 0 for the thousands). Response: “1 thousand: exchange for 10 hundreds.”",
          tools=[COL_T(1368, 4)],
          support=_S(["Make 1,368 with counters. Exchange the thousand for 10 hundreds: 13 hundreds.", "Share into 4 groups, exchanging what is left.", "Each group: 342."],
                     ["Part-whole: 1,368 = 1,200 + 160 + 8. ÷ 4: 300 + 40 + 2."], "“Share each place equally.”", [PW_T(1368, [1200, 160, 8])])),
    _gd26(intro="In this box we subtract 1,236 from 5,000.", steps=["Count on from 1,236 to 1,300 (64), to 2,000 (700), to 5,000 (3,000).", "64 + 700 + 3,000 = 3,764."],
          point="Counting on finds the difference without exchanging across all the zeros.", ell="Frame: “5,000 take away 1,236 is ___.”", tier2="Number line.",
          watch="Writing 4,236 (took the smaller digit from the bigger). Response: “Count on from 1,236.”", tools=[{"k": "column", "op": "-", "a": "5,000", "b": "1,236"}],
          support=_S(["Make 5,000 with thousands counters. Exchange 1 thousand for 10 hundreds, and so on.", "Take away 1,236. Count: 3,764."],
                     ["Number line: 1,236 → 1,300 → 2,000 → 5,000. Add the jumps."], "“Count on to find the difference.”",
                     [{"k": "numberline", "from": 1000, "to": 5000, "step": 250, "marks": [1236, 1300, 2000, 5000]}])),
    _gd26(intro="In this box we round 4,567 to the nearest 100.", steps=["It is between 4,500 and 4,600.", "The tens digit is 6.", "6 rounds up: 4,600."], point="4,567 is past 4,550 (halfway), so it is closer to 4,600.",
          ell="Frame: “It rounds to ___.”", tier2="Number line 4,500 to 4,600.", watch="Writing 4,500 or 5,000. Response: “Nearest 100: which hundreds is it between?”",
          tools=[{"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": "ends", "marks": [4550, 4567]}],
          support=_S(["Floor line 4,500 to 4,600. Stand on 4,567.", "Which end is closer? 4,600."], ["Mark 4,500, 4,550, 4,600 and 4,567."], "“Which hundred is it closer to?”",
                     [{"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": "ends", "marks": [4550, 4567]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel partwhole equalgroups column multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "equalgroups", "groups": 8, "each": 9, "total": 72}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}],
        [{"k": "column", "op": "÷", "a": 1368, "b": 4}, {"k": "partwhole", "whole": 1368, "parts": [1200, 160, 8]}, {"k": "pvchart", "digits": "1368", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "-", "a": "5,000", "b": "1,236"}, {"k": "numberline", "from": 1000, "to": 5000, "step": 250, "marks": [1236, 1300, 2000, 5000]}, {"k": "pvchart", "digits": "5,000", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": "ends", "marks": [4550, 4567]}, {"k": "zoomline", "n": "4,567", "round": "100"}, {"k": "pvchart", "digits": "4,567", "cols": ["Th", "H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 6, "each": 100, "total": 600}, {"k": "column", "op": "÷", "a": "600", "b": "6", "mode": "steps"}, {"k": "multchart", "col": 6}],
        [{"k": "equalgroups", "groups": 6, "each": 30, "total": 180}, {"k": "column", "op": "÷", "a": "180", "b": "6", "mode": "steps"}, {"k": "multchart", "col": 6}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 84, "parts": [80, 4]}, {"k": "partwhole", "whole": 84, "parts": [80, 4]}, {"k": "equalgroups", "groups": 4, "each": 21, "total": 84}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 560, "parts": [400, 160]}, {"k": "partwhole", "whole": 560, "parts": [400, 160]}, {"k": "equalgroups", "groups": 4, "each": 140, "total": 560}],
        [{"k": "barmodel", "mode": "share", "total": 720, "groups": 2, "each": 360}, {"k": "column", "op": "÷", "a": "720", "b": "6", "mode": "steps"}, {"k": "multchart", "col": 6}],
        [{"k": "barbuilder", "story": "A bus holds 40 people. 130 people go on a trip. How many buses are needed?", "target": {"mode": "share", "total": 130, "groups": 4, "each": 40, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 130, "groups": 4, "each": 40}, {"k": "column", "op": "÷", "a": 130, "b": 40}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 780, "parts": [600, 180]}, {"k": "partwhole", "whole": 780, "parts": [600, 180]}, {"k": "equalgroups", "groups": 6, "each": 130, "total": 780}],
        [{"k": "barbuilder", "story": "Rashid says: “To divide by 6, divide by 2, then by 2, then by 2.” Is Rashid correct? Explain.", "target": {"mode": "share", "total": 48, "groups": 6, "each": 8, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": 8}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}],
        [{"k": "column", "op": "÷", "a": "68,000", "b": "20", "mode": "steps"}, {"k": "pvchart", "digits": 3400}, {"k": "base10", "a": 3400, "op": "show"}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 840, "parts": [800, 40]}, {"k": "partwhole", "whole": 840, "parts": [800, 40]}, {"k": "equalgroups", "groups": 4, "each": 210, "total": 840}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 636, "parts": [600, 36]}, {"k": "partwhole", "whole": 636, "parts": [600, 36]}, {"k": "equalgroups", "groups": 6, "each": 106, "total": 636}],
        [{"k": "barmodel", "mode": "share", "total": 480, "groups": 2, "each": 240}, {"k": "column", "op": "÷", "a": "480", "b": "6", "mode": "steps"}, {"k": "multchart", "col": 3}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 952, "parts": [700, 252]}, {"k": "partwhole", "whole": 952, "parts": [700, 252]}, {"k": "equalgroups", "groups": 7, "each": 136, "total": 952}],
        [{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": 18}, {"k": "equalgroups", "groups": 5, "each": 18, "total": 90}, {"k": "column", "op": "÷", "a": "500", "b": "200", "mode": "steps"}],
        [{"k": "barbuilder", "story": "Eggs go in boxes of 6. There are 255 eggs. How many boxes can be filled?", "target": {"mode": "group", "total": 255, "each": 6, "groups": 42, "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 255, "each": 6, "groups": 42}, {"k": "equalgroups", "groups": 42, "each": 6, "total": 255, "remainder": 3}],
        [{"k": "barbuilder", "story": "A school pays QR 960 for 8 footballs. It buys 5 more footballs at the same price. How much do the 5 footballs cost?", "target": {"mode": "share", "total": 960, "groups": 8, "each": 120, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 960, "groups": 8, "each": 120}, {"k": "column", "op": "÷", "a": "960", "b": "8", "mode": "steps"}],
        [{"k": "barbuilder", "story": "532 people go on a trip. 1 bus holds 24 people. Amir says: “532 ÷ 24 = 22 r 4, so 22 buses.” Explain why Amir is wrong.", "target": {"mode": "group", "total": 532, "each": 24, "groups": 22, "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 532, "each": 24, "groups": 22}, {"k": "column", "op": "÷", "a": 532, "b": 24}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 868, "parts": [800, 68]}, {"k": "partwhole", "whole": 868, "parts": [800, 68]}, {"k": "equalgroups", "groups": 4, "each": 217, "total": 868}],
        [{"k": "barbuilder", "story": "A bus seats 24 people. 768 people travel. How many buses are needed?", "target": {"mode": "group", "total": 768, "each": 24, "groups": 32, "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 768, "each": 24, "groups": 32}, {"k": "column", "op": "÷", "a": 768, "b": 24}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 9, "total": 72}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 1368, "parts": [1200, 160, 8]}, {"k": "partwhole", "whole": 1368, "parts": [1200, 160, 8]}),
        ({"k": "pvchart", "digits": "5,000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 5000, "step": 250, "marks": [1236, 1300, 2000, 5000]}),
        ({"k": "pvchart", "digits": "4,567", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 4500, "to": 4600, "step": 10, "labels": "ends", "marks": [4550, 4567]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 6, "each": 100, "total": 600}, {"k": "column", "op": "÷", "a": "600", "b": "6", "mode": "steps"}),
        ({"k": "equalgroups", "groups": 6, "each": 30, "total": 180}, {"k": "column", "op": "÷", "a": "180", "b": "6", "mode": "steps"}),
        ({"k": "pvchart", "digits": "84", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 84, "parts": [80, 4]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "560", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 560, "parts": [400, 160]}),
        ({"k": "barmodel", "mode": "share", "total": 720, "groups": 2, "each": 360}, {"k": "multchart", "col": 6}),
        ({"k": "barmodel", "mode": "group", "total": 130, "each": 40, "groups": 3}, {"k": "column", "op": "÷", "a": 130, "b": 40}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "780", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 780, "parts": [600, 180]}),
        ({"k": "sharemat", "total": 48, "groups": 6, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": 8}),
        ({"k": "pvchart", "digits": "34,000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "68,000", "b": "20", "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "840", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 840, "parts": [800, 40]}),
        ({"k": "pvchart", "digits": "636", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 636, "parts": [600, 36]}),
        ({"k": "barmodel", "mode": "share", "total": 480, "groups": 2, "each": 240}, {"k": "multchart", "col": 3}),
        ({"k": "pvchart", "digits": "952", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 952, "parts": [700, 252]}),
        ({"k": "equalgroups", "groups": 5, "each": 18, "total": 90}, {"k": "multchart", "col": 6}),
        ({"k": "equalgroups", "groups": 42, "each": 6, "total": 255, "remainder": 3}, {"k": "barmodel", "mode": "group", "total": 255, "each": 6, "groups": 42}),
        ({"k": "barmodel", "mode": "share", "total": 960, "groups": 8, "each": 120}, {"k": "column", "op": "÷", "a": "960", "b": "8", "mode": "steps"}),
        ({"k": "barmodel", "mode": "group", "total": 532, "each": 24, "groups": 22}, {"k": "column", "op": "÷", "a": 532, "b": 24}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "868", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 868, "parts": [800, 68]}),
        ({"k": "barmodel", "mode": "group", "total": 768, "each": 24, "groups": 32}, {"k": "column", "op": "÷", "a": 768, "b": 24}),
    ],
})
