"""G2 · Equivalent lengths (centimetres and millimetres). WRM Y3 Spring Block 2 (Length and perimeter) Step 6.
Sources: the step's teaching slides (one line read on a cm ruler and an mm ruler, double number line × 10, bars of
1 cm = 10 mm, 52 mm = 5 cm 2 mm, 5 cm 3 mm = 53 mm) and worksheet, plus its Guide D teaching guide.
Pictures (defs/_yb16.py, defs/_yb32.py): a line on a ruler labeled in cm or in mm, a double number line
(cm above, mm below), 1 cm bars each marked 10 mm, part-whole models. Title keeps the site's spelling; student text
uses US spelling. CCSS test formats: true or false, circle all that apply, explain, a 2-step problem with a grid."""
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb16 import on_ruler
from defs._yb15 import track
from defs._yb32 import dnl, mbars, nobreak
import svg

TF = choices(["True", "False"])
CV = lambda rows: {"k": "convert", "pair": "cm-mm", "rows": rows}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
RU = lambda a, b=None: {"k": "ruler", "unit": "cm", "length": 15, "mm": True, "start": 0, "end": a}

L = dict(
    id="G2_Equivalent_lengths_cm_and_mm", warm_h=30, check_h=46,
    tools=["ruler", "convert", "numberline", "partwhole"],
    grade="Grade 2",
    title="Equivalent lengths (centimetres and millimetres)",
    ican="I can change centimeters to millimeters and millimeters to centimeters.",
    ccss="2.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 6",
    student_intro="In this lesson we will change centimeters to millimeters. 1 cm = 10 mm.",
    warm4=[
        W(big("7 × 10 ="), "70", "7 × 10 = ___", "Multiply", "fluency", calc=True),
        W(f'Complete.{fr(f"4 m = {BOX} cm")}', "400", "4 m = ___ cm", "Length", "last week"),
        W(big("586 − 243 ="), "343", "586 − 243 = ___", "Subtract in columns", "last month", calc=True),
        W(f'Count in 10s.{vis(track(["30", "40", "50", ""], w=74, h=60, fs=26))}',
          "60", "Count in 10s: 30, 40, 50, ___", "Place value", "last term"),
    ],
    prereq=[
        dict(q=f'How many mm are in 1 cm?{fr(f"{BOX} mm")}', a="10", slide="1 cm = ___ mm"),
        dict(q=big("60 ÷ 10 ="), a="6", slide="60 ÷ 10 = ___", calc=True),
        dict(q=f'Complete.{vis(svg.part_whole(52, [50, None], r=30))}', a="2", slide="52 is 50 and ___"),
    ],
    intro=dict(
        vocab=[("millimeter", "a very small unit (mm): 10 mm = 1 cm"), ("centimeter", "a small unit (cm)"),
               ("equivalent", "the same length, written in a different way")],
        svg=mbars(4, "1 cm", "10 mm", uw=110),
        rule="1 cm = 10 mm. Centimeters to millimeters: × 10. Millimeters to centimeters: ÷ 10.",
        stem="There are ___ mm in ___ cm. ___ cm = ___ mm.",
    ),
    ido=[
        dict(prompt="Read the line in cm. Then read it in mm.", wide=True,
             svg=svg.stack(on_ruler(8, n=10, ppc=48), on_ruler(8, n=10, ppc=48, labels="mm"), gap=10),
             work=fr(f"8 cm = {BOX} mm"), a="80 mm",
             notes="Same line, two rulers. Top: it ends at 8 cm. Bottom: it ends at 80 mm. SAY: “One length, two names. 8 cm is equivalent to 80 mm.”"),
        dict(prompt="Use the double number line. Find 4 cm in mm.", wide=True,
             svg=dnl([str(i) for i in range(7)], [str(10 * i) for i in range(7)], "cm", "mm", op="× 10"), work=fr(f"4 cm = {BOX} mm"), a="40 mm",
             notes="cm above, mm below: the same marks. Find 4 cm; read below: 40 mm. SAY: “Each cm is 10 mm, so × 10.”"),
        dict(prompt="Partition 52 mm. Write it in cm and mm.", svg=svg.part_whole(52, [50, 2], r=36),
             work=fr(f"52 mm = {BOX} cm {BOX} mm"), a="5 cm 2 mm",
             notes="52 is 50 and 2. 50 mm = 5 cm. So 52 mm = 5 cm 2 mm. SAY: “Not 50 cm: 50 mm is 5 cm.”"),
    ],
    wedo=[
        dict(prompt="Each bar is 1 cm. Find 3 cm in mm.", svg=mbars(3, "1 cm", "10 mm", uw=90), work=fr(f"3 cm = {BOX} mm"), a="30 mm",
             notes="Partners count each bar in 10s: 10, 20, 30."),
        dict(prompt="Find 20 mm in cm.", svg=dnl([str(i) for i in range(5)], [str(10 * i) for i in range(5)], "cm", "mm", Wd=420),
             work=fr(f"20 mm = {BOX} cm"), a="2 cm",
             notes="Find 20 on the bottom. Read the top: 2. ASK: “How many 10s in 20?” ÷ 10."),
        dict(prompt="Find 5 cm 3 mm in mm.", svg=svg.part_whole(None, [50, 3], r=36), work=fr(f"5 cm 3 mm = {BOX} mm"), a="53 mm",
             notes="5 cm = 50 mm. Join the parts: 50 + 3 = 53 mm."),
        dict(prompt="Tiny says 72 mm = 70 cm 2 mm. Is Tiny right?", work=choices(["Yes", "No"]) + fr(f"72 mm = {BOX} cm {BOX} mm"),
             a="No. 70 mm = 7 cm, so 72 mm = 7 cm 2 mm",
             notes="ASK: “Is 70 mm the same as 70 cm?” SAY: “70 mm is 7 cm. 72 mm = 7 cm 2 mm.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the line in mm.", wide=True, svg=on_ruler(6, n=8, ppc=56, labels="mm", color="green"),
             work=fr(f"6 cm = {BOX} mm"), a="60 mm"),
        dict(stars=1, prompt="Complete.", work=big(f"9 cm = {BOX} mm"), a="90", calc=False),
        dict(stars=1, prompt="Complete.", work=big(f"40 mm = {BOX} cm"), a="4", calc=False),
        dict(stars=2, prompt="Complete.", work=big("7 cm 5 mm =") + fr(f"{BOX} mm"), a="75", calc=False),
        dict(stars=2, prompt="Complete.", work=big("38 mm =") + fr(f"{BOX} cm {BOX} mm"), a="3 cm 8 mm", calc=False),
        dict(stars=2, prompt="True or false?", work=big("4 cm 6 mm = 406 mm") + TF, a="False. 4 cm 6 mm = 46 mm"),
        dict(stars=3, prompt="Circle all that equal 5 cm.", work=choices(["50 mm", "5 mm", "4 cm 10 mm", "500 mm"]), a="50 mm and 4 cm 10 mm"),
        dict(stars=3, work=True, multistep=True, prompt="A pencil is 9 cm long. A crayon is 65 mm long. How many mm longer is the pencil?",
             a="9 cm = 90 mm · 90 − 65 = 25 mm"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(f"8 cm = {BOX} mm"), a="80 mm"),
        dict(wide=True, prompt="Complete.", work=fr(f"64 mm = {BOX} cm {BOX} mm"), a="6 cm 4 mm"),
    ],
)

nobreak(L)
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 6 · Equivalent lengths (centimetres and millimetres)"
L["guide_url"] = "https://drive.google.com/file/d/1dr7JIVT6XQUfcMq9qizndH--M8tucL3y/view"
L["guide"] = guide(
    one="1 cm is the same length as 10 mm, so a length can be written in cm or in mm: cm to mm × 10, mm to cm ÷ 10: “There are ___ mm in ___ cm.”",
    dnm="one length has two names (8 cm = 80 mm). Split mixed lengths into tens of mm and the rest: 52 mm = 50 mm + 2 mm = 5 cm 2 mm, never “50 cm 2 mm”.",
    model="One line read on a cm ruler and an mm ruler; a double number line (cm above, mm below); 1 cm bars marked 10 mm.",
    avoid="Meters and decimals (7.2 cm). A written × or ÷ method.",
    strands=["multiply by 10", "meters and cm", "column subtraction", "count in 10s"],
    checks=["1 cm = 10 mm.", "60 ÷ 10 = 6.", "Partition 52 = 50 + 2."],
    gate="if 1 cm = 10 mm is not automatic, stay here: count the 10 small marks between 0 and 1 cm on a ruler (TA pre-teach).",
    vocab=[("millimeter", "a very small unit: 10 mm = 1 cm"), ("centimeter", "a small unit (cm)"), ("equivalent", "the same length, another way")],
    words=["“How many mm in 1 cm?”", "“The line is 8 cm. It is also ___ mm.”", "“How many tens of mm?”", "“50 mm is 5 cm.”"],
    routine="Say 1 cm = 10 mm, show the ruler or the line, count in 10s, say the stem, write it. Choral, partner, alone.",
    route=["One line, two rulers: 8 cm = 80 mm.", "Double number line: 4 cm = 40 mm (× 10).", "Part-whole: 52 mm = 5 cm 2 mm."],
    ido_watch=["<b>Forgets × 10</b> (8 cm = 8 mm): “Count the small marks in 1 cm.”", "<b>72 mm = 70 cm 2 mm</b>: “70 mm is how many cm?”"],
    talk="Partner A says the cm, partner B says the mm (“3 cm is 30 mm”). Swap.",
    wedo_watch=["<b>Uses 100</b> (3 cm = 300 mm): “10 mm in each cm.”", "<b>Agrees with Tiny</b>: “Is 70 mm as long as 70 cm?”"],
    stuck="Give a ruler with mm marks. Count the mm in 1 cm, then in 2 cm.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers with mm marks on the tables.",
    skip="Protect: whole cm to mm and back. Leave the circle-all and pencil problems until 1 cm = 10 mm is secure.",
    exits=["8 cm = 80 mm. Shows: × 10 for whole cm.", "64 mm = 6 cm 4 mm. Shows: splits into tens of mm and the rest."],
    show="“Ali says 3 cm 5 mm = 305 mm. Is Ali right?” (No: 30 + 5 = 35 mm.)",
    stems="“There are ___ mm in ___ cm.” · “___ mm is ___ cm and ___ mm.”",
    support="Rulers with mm marks, a double number line, part-whole mats, base 10 rods (1 rod = 10 mm).")
L["warm_guide"] = warm_guide(["multiply by 10", "meters and cm", "column subtraction", "count in 10s"],
                             "Read the boxes aloud. Have a meter stick and base 10 on the table.")
L["learn_guide"] = gd(intro="In this lesson we will change centimeters to millimeters.",
    point="1 cm and 10 mm are the same length: each cm on a ruler has 10 small mm marks. So we count the cm in 10s.",
    ell="Pre-teach 3 words: millimeter, centimeter, equivalent. Point to 1 cm on a ruler, then the 10 tiny marks: “10 millimeters.”",
    student="“There are ___ mm in ___ cm.” Choral, partner, alone.",
    tier2="A base 10 rod is about 10 cm; a ruler shows 10 mm in each cm. Count the small marks with a finger.",
    watch="Students who use 100. Response: “Count the small marks in 1 cm: 10.”")

finish(L, {
    "prereq": [
        N("In this problem we find how many mm are in 1 cm.", "1 cm has 10 small marks: 10 mm.", ["Look at 0 to 1 cm on a ruler.", "Count the small marks.", "Write 10."],
          "Frame: “1 cm is ___ mm.”", "Real ruler; count with a finger.", "Writing 100. Response: “Count the small marks.”", tools=[RU(1)],
          stuck="Gate: if this is not secure, stay here with a ruler."),
        N("In this problem we find 60 ÷ 10.", "60 is 6 tens: 60 ÷ 10 = 6. This changes mm to cm.", ["60 is 6 tens.", "Write 6."], "Frame: “60 is ___ tens.”",
          "6 base 10 rods.", "Writing 50. Response: “Divide, not subtract.”", tools=[{"k": "pvchart", "digits": 60}]),
        N("In this problem we partition 52.", "52 is 50 and 2. This split gives cm and mm.", ["The whole is 52.", "One part is 50.", "52 − 50 = 2."],
          "Frame: “52 is 50 and ___.”", "5 rods and 2 cubes.", "Writing 20. Response: “What is left after 50?”", tools=[PW(52, [50, "?"])]),
    ],
    "ido": [
        N("In this problem we read one line in cm and in mm.", "The line has one length but two names: 8 cm = 80 mm, because each cm is 10 mm.",
          ["Read the top ruler: 8 cm.", "Read the bottom ruler: 80 mm.", "Write 80."], "Frame: “The line is ___ cm. It is ___ mm.”",
          "Lay a real ruler on a strip of paper.", "Reading 8 on the mm ruler. Response: “The labels are in mm: 80.”", tools=[RU(8)],
          say="“One length, two names.”", student="“8 cm is equivalent to 80 mm.”"),
        N("In this problem we find 4 cm in mm on a double number line.", "Each cm is 10 mm, so 4 cm = 4 × 10 = 40 mm.",
          ["Find 4 cm on the top.", "Read below: 40.", "Write 40 mm."], "Frame: “4 cm is ___ mm.”", "Count 4 rods in 10s.",
          "Writing 4. Response: “Read the bottom number.”", tools=[CV([4])], student="“4 cm = 40 mm.”"),
        N("In this problem we partition 52 mm into cm and mm.", "52 = 50 + 2. 50 mm = 5 cm, so 52 mm = 5 cm 2 mm.",
          ["Split 52 into 50 and 2.", "50 mm = 5 cm.", "Write 5 cm 2 mm."], "Frame: “52 mm is ___ cm and ___ mm.”",
          "5 rods and 2 cubes: rods are cm.", "Writing 50 cm 2 mm. Response: “50 mm is how many cm?”", tools=[PW(52, [50, 2])]),
    ],
    "wedo": [
        N("In this problem we find 3 cm in mm.", "3 × 10 = 30 mm.", ["Count the bars in 10s.", "Write 30 mm."], "Partners count together.", "3 rods.",
          "Writing 3. Response: “Each bar is 10 mm.”", tools=[CV([3])]),
        N("In this problem we find 20 mm in cm.", "20 mm is 2 tens of mm: 2 cm.", ["Find 20 below.", "Read above: 2.", "Write 2 cm."], "Frame: “20 mm is ___ cm.”",
          "2 rods.", "Writing 200. Response: “How many 10s in 20?”", tools=[CV([2])]),
        N("In this problem we find 5 cm 3 mm in mm.", "5 cm = 50 mm. 50 + 3 = 53 mm.", ["5 cm = 50 mm.", "50 + 3 = 53."], "Frame: “5 cm 3 mm is ___ mm.”",
          "5 rods and 3 cubes.", "Writing 503. Response: “5 cm is 50 mm.”", tools=[PW("?", [50, 3])]),
        N("In this problem we check Tiny: 72 mm = 70 cm 2 mm.", "70 mm is 7 cm, not 70 cm. 72 mm = 7 cm 2 mm.", ["70 mm = 7 cm.", "72 mm = 7 cm 2 mm.", "Circle No."],
          "Frame: “Tiny is not right because ___.”", "Show 70 mm on a ruler: it ends at 7 cm.", "Agreeing with Tiny. Response: “Is 70 cm as long as your arm?”", tools=[RU(7.2)]),
    ],
    "youdo": [
        N("In this problem we read a line in mm.", "The line ends at 6 cm, which is 60 mm.", ["1. Find the end of the line.", "2. Read the mm label: 60.", "3. Write 60."],
          "Frame: “The line is ___ mm.”", "Real ruler.", "Writing 6. Response: “The labels are in mm.”", tell="“Look at the labels: mm.”", tools=[RU(6)]),
        N("In this problem we write 9 cm in mm.", "9 × 10 = 90 mm.", ["1. 1 cm = 10 mm.", "2. 9 × 10 = 90.", "3. Write 90."], "Frame: “9 cm = ___ mm.”",
          "Count 9 rods in 10s.", "Writing 900. Response: “10 mm in each cm.”", tell="“Each cm is 10 mm.”", tools=[CV([9])]),
        N("In this problem we write 40 mm in cm.", "40 is 4 tens: 4 cm.", ["1. How many 10s in 40?", "2. 4.", "3. Write 4."], "Frame: “40 mm = ___ cm.”",
          "4 rods.", "Writing 400. Response: “Divide by 10.”", tell="“Count the tens.”", tools=[CV([4])]),
        N("In this problem we write 7 cm 5 mm in mm.", "7 cm = 70 mm. 70 + 5 = 75 mm.", ["1. 7 cm = 70 mm.", "2. 70 + 5 = 75."], "Frame: “7 cm 5 mm = ___ mm.”",
          "Part-whole mat: 70 and 5.", "Writing 705. Response: “7 cm is 70 mm.”", tell="“Change the cm first.”", tools=[PW("?", [70, 5])]),
        N("In this problem we write 38 mm in cm and mm.", "38 = 30 + 8. 30 mm = 3 cm: 3 cm 8 mm.", ["1. Split 38: 30 and 8.", "2. 30 mm = 3 cm.", "3. Write 3 cm 8 mm."],
          "Frame: “38 mm is ___ cm and ___ mm.”", "3 rods and 8 cubes.", "Writing 30 cm 8 mm. Response: “30 mm is how many cm?”", tell="“Split off the tens.”",
          tools=[PW(38, [30, 8])]),
        N("In this problem we decide true or false: 4 cm 6 mm = 406 mm.", "4 cm = 40 mm, so 4 cm 6 mm = 46 mm. False.", ["1. 4 cm = 40 mm.", "2. 40 + 6 = 46.", "3. Circle False."],
          "Frame: “It is false because ___.”", "Ruler: find 4 cm 6 mm.", "Circling True. Response: “Is 406 mm longer than your ruler?”", tell="“Work it out first.”",
          tools=[RU(4.6)]),
        N("In this problem we circle all that equal 5 cm.", "5 cm = 50 mm. 4 cm 10 mm = 40 + 10 = 50 mm too.", ["1. 5 cm = 50 mm.", "2. Check each card in mm.", "3. Circle 50 mm and 4 cm 10 mm."],
          "Frame: “___ equals 5 cm.”", "Ruler.", "Circling 5 mm. Response: “Is 5 mm as long as 5 cm?”", tell="“More than one is right.”", tools=[CV([5])],
          reveals="Recognizes equivalent forms."),
        N("In this problem we find how many mm longer the pencil is.", "Same unit first: 9 cm = 90 mm. Then 90 − 65 = 25 mm.", ["1. 9 cm = 90 mm.", "2. 90 − 65 = 25.", "3. Write 25 mm."],
          "Pre-teach “longer”. Frame: “The pencil is ___ mm longer.”", "Draw two bars on the grid.", "Writing 9 − 65. Response: “Change to mm first.”",
          tell="“2 steps: change the unit, then subtract.”", tools=[CV([9])], reveals="Converts before subtracting."),
    ],
    "exit": [
        N("In this problem we write 8 cm in mm.", "8 × 10 = 80 mm.", ["8 cm = 80 mm."], "Read the prompt aloud once.", "No help: this is the check.",
          "Writing 8 or 800. Note it.", tools=[CV([8])], reveals="Whole cm to mm."),
        N("In this problem we write 64 mm in cm and mm.", "64 = 60 + 4: 6 cm 4 mm.", ["Split 64: 60 and 4.", "6 cm 4 mm."], "Frame: “64 mm is ___ cm and ___ mm.”",
          "Part-whole mat allowed.", "Writing 60 cm 4 mm. Note it: reteach.", tools=[PW(64, [60, 4])], reveals="Partitions into cm and mm."),
    ],
})
