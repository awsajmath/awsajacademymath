"""Grade 3 · Equivalent lengths (kilometres and metres).
Sources: WRM Y4 Spring Block 2 (Length and perimeter) Step 2 teaching slides, worksheet, answers, true / false and its
Guide D teaching guide (Curriculum Hub). 1 km = 1,000 m, so km to m is × 1,000 and m to km is ÷ 1,000; a mixed length
reads 2 ways (3 km 400 m = 3,400 m). Lesson text uses US spelling (kilometer, meter); the title keeps the site's
spelling so the site link works. Support lesson (the site lists 4.MD.A.1). Simplified for Grade 3 (SPED / ELL).
Test formats practised: True / False statements, 4-option multiple choice, a 2-step word problem with its own working
grid, "Explain why". Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, tf_rows, rect, dnl, table,
                        bar_parts, signpost)

CV = {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s}

WARM4 = [
    calc("8 × 6 =", "48", "Multiply", "fluency"),
    Wm(wq("Find the area. The rectangle is 8 cm by 3 cm.", rect(8, 3)) + big("{B} square cm"), "24 square cm",
       "Area = 8 × 3", "Area", "last week"),
    calc("56 ÷ 4 =", "14", "Divide 2-digit by 1-digit", "last month"),
    calc("3,450 + 1,200 =", "4,650", "Add 4-digit numbers", "last term"),
]

L = dict(
    id="G3_Equivalent_lengths_kilometres_and_metres", warm_h=30, check_h=46,
    tools=["convert", "numberline", "barmodel", "pvchart"],
    grade="Grade 3",
    title="Equivalent lengths (kilometres and metres)",
    ican="I can convert between kilometers and meters: 1 km = 1,000 m.",
    ccss="4.MD.A.1",
    wrm="WRM Year 4 · Spring Block 2 · Step 2",
    prereq=[
        calc("4 × 100 =", "400", "Multiply", "check"),
        dict(q=wq("Count in 1,000s.", None, "1,000 · 2,000 · 3,000 · {B}"), a="4,000", slide="1,000, 2,000, 3,000, ___"),
        dict(q=wq("Write the number. 3 thousands and 4 hundreds.", None, "{B}"), a="3,400", slide="3 thousands and 4 hundreds = ___"),
    ],
    intro=dict(
        vocab=[("kilometer (km)", "1,000 meters: a long distance"), ("meter (m)", "100 centimeters: about 1 big step"),
               ("convert", "change units: 1 km = 1,000 m")],
        svg=dnl([0, 1, 2, 3], [0, "1,000", "2,000", "3,000"]),
        rule="1 km = 1,000 m. km to m: × 1,000. m to km: ÷ 1,000.",
        stem="___ km = ___ m, because there are 1,000 m in every km.",
    ),
    ido=[
        dict(prompt="Complete the double number line.", svg=dnl([0, 1, 2, 3, 4], [0, "1,000", None, None, "4,000"], blanks=(2, 3)),
             work=frs("2 km = {B} m", "3 km = {B} m"), a="2,000 m; 3,000 m",
             notes="Each km is 1,000 m, so count in 1,000s along the bottom line."),
        dict(prompt="Convert 5 km to meters.", svg=table(["km", "m"], [[1, "1,000"], [5, "?"]]), work=fr("5 km = {B} m"), a="5,000 m",
             notes="5 lots of 1,000 m: 5 × 1,000 = 5,000."),
        dict(prompt="Write 2 km 400 m in meters.", svg=bar_parts("2 km 400 m", ["1,000 m", "1,000 m", "400 m"]),
             work=fr("2 km 400 m = {B} m"), a="2,400 m", notes="2 km is 2,000 m. 2,000 + 400 = 2,400 m."),
    ],
    wedo=[
        dict(prompt="Convert.", work=frs("6 km = {B} m", "2,000 m = {B} km"), a="6,000 m; 2 km"),
        dict(prompt="Complete the table.", svg=table(["km", "m"], [[1, "1,000"], [4, "?"], ["?", "8,000"]]),
             work=frs("4 km = {B} m", "{B} km = 8,000 m"), a="4,000 m; 8 km"),
        dict(prompt="Write 3,500 m in km and m.", svg=bar_parts("3,500 m", ["1,000 m", "1,000 m", "1,000 m", "500 m"]),
             work=fr("3,500 m = {B} km {B} m"), a="3 km 500 m"),
        dict(prompt="1 km is split into 4 equal parts. Find 1 part.", svg=bar_parts("1 km = 1,000 m", ["250 m", "250 m", "?", "250 m"], blank=2),
             work=fr("1 part = {B} m"), a="250 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=fr("3 km = {B} m"), a="3,000 m"),
        dict(stars=1, prompt="Convert.", work=fr("8,000 m = {B} km"), a="8 km"),
        dict(stars=1, prompt="Convert.", svg=bar_parts("1 km 600 m", ["1,000 m", "600 m"]), work=fr("1 km 600 m = {B} m"), a="1,600 m"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("6 km = 600 m", "4,000 m = 4 km", "2 km 50 m = 2,050 m"),
             a="False, True, True"),
        dict(stars=2, prompt="Circle the length equal to 5,300 m.", work=mc(["53 km", "5 km 3 m", "5 km 300 m", "5 km 30 m"]),
             a="c) 5 km 300 m"),
        dict(stars=2, prompt="Which place is farther? Circle it.", svg=signpost([("Park", "2 km"), ("Beach", "2,500 m")]),
             work=fr("2 km = {B} m") + fr(pick("Park", "Beach")), a="2,000 m; Beach"),
        dict(stars=3, prompt="Noor runs 1 km 200 m. Amir runs 900 m. How much farther does Noor run?",
             work=frs("1 km 200 m = {B} m", "Noor runs {B} m farther."), a="1,200 m; 300 m", multistep=True),
        dict(stars=3, prompt="Tiny says: “4 km 70 m = 470 m.” Explain why Tiny is wrong.",
             work=fr("4 km 70 m = {B} m"), a="4,070 m. 4 km is 4,000 m, not 400 m.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=frs("7 km = {B} m", "9,000 m = {B} km"), a="7,000 m; 9 km"),
        dict(wide=True, prompt="Write 6,450 m in km and m.", work=fr("6,450 m = {B} km {B} m"), a="6 km 450 m"),
    ],
)
L["student_intro"] = "In this lesson we will convert kilometers and meters. 1 km = 1,000 m."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, place value counters for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 2 · Equivalent lengths (kilometres and metres)"
L["guide_url"] = "https://drive.google.com/file/d/1hRRx5sFaVFdmwgqm76HyhxzZcCQNrgo9/view"
L["guide"] = guide(
    one="1 km = 1,000 m, so km to m is × 1,000 and m to km is ÷ 1,000: “___ km = ___ m, because there are 1,000 m in every km.”",
    dnm="a mixed length: 4 km 70 m is 4,070 m, not 470 m. Use a place value chart so the 70 sits in the tens.",
    model="A double number line (km over m) and a bar of 1 km split into 1,000 m parts.",
    avoid="“Add zeros” (say × 1,000); decimals of a km; centimeters in the same problem.",
    strands=["multiply (fluency)", "area (last week)", "divide 2-digit by 1-digit (last month)", "add 4-digit numbers (last term)"],
    checks=["4 × 100 = 400.", "Counts in 1,000s.", "Writes 3,400 from 3 thousands and 4 hundreds."],
    gate="if × 1,000 is not secure, count in 1,000s on a number line first.",
    vocab=[("kilometer (km)", "1,000 meters: a long distance"), ("meter (m)", "100 centimeters: about 1 big step"),
           ("convert", "change units: 1 km = 1,000 m")],
    words=["“How many meters in 1 km?”", "“km to m: multiply by 1,000.”", "“How many whole km? How many meters left?”"],
    routine="Say “1 km = 1,000 m”, draw the double number line or table, multiply or divide, write both units.",
    route=["Feel the distance: 1 km is about 10 football fields or 12 minutes of walking.", "1 km = 1,000 m on a double number line.",
           "km to m: count in 1,000s, then × 1,000.", "m to km: how many 1,000s? ÷ 1,000.",
           "Mixed lengths: 2 km 400 m = 2,000 m + 400 m.", "Then compare and solve word problems."],
    ido_watch=["<b>Writes 5 km = 500 m:</b> “How many meters in 1 km? Count in 1,000s.”",
               "<b>Writes 2 km 400 m = 2,400 km:</b> “The answer is in meters. Check the unit.”"],
    talk="Partner A says a km length; partner B says it in meters: “___ km = ___ m.” Swap.",
    wedo_watch=["<b>3,500 m = 35 km:</b> “How many whole 1,000s are in 3,500?”", "<b>Says 1 part is 25 m:</b> “4 parts make 1,000. 4 × 25 is 100.”"],
    stuck="Use a place value chart: put the km in the thousands, the meters in hundreds, tens and ones.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: whole km to m and back. Leave the mixed lengths with 0 in the hundreds (4 km 70 m) and the word problem until it is secure.",
    exits=["7,000 m; 9 km.", "6 km 450 m."],
    show="Write 4 km 70 m. “Tiny wrote 470 m. Where is the mistake?” (4,070 m.)",
    stems="“___ km = ___ m, because there are 1,000 m in every km.” “___ m is ___ km and ___ m.”",
    support="A double number line, a place value chart, a bar of 1 km in 4 parts of 250 m.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: kilometer, meter, convert.",
                      point="A km is 1,000 m, so a km length always has 1,000 times as many meters: the length is the same, only the unit changes.",
                      ell="Point to the km line, then the m line: “1 km is 1,000 m.” Students echo. Say “kilo means 1,000.”",
                      student="“3 km = 3,000 m, because there are 1,000 m in every km.” Rehearse: choral, partner, on your own.",
                      tier2="Students count in 1,000s along the double number line, touching each km mark.",
                      watch="Students who write 100 m in 1 km. Response: “Kilo means 1,000.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 100.", "4 hundreds is 400.", ["4 lots of 100.", "Write 400."], "Frame: “4 × 100 = 400.”",
          "Use 4 hundred counters.", "Writing 40. Response: “Count in 100s.”", tools=[{"k": "pvchart", "digits": 400}]),
        N("In this problem we count in 1,000s.", "After 3,000 comes 4,000.", ["Say 1,000, 2,000, 3,000.", "Say the next: 4,000."], "Frame: “The next number is 4,000.”",
          "Count on a number line in 1,000s.", "Writing 3,001. Response: “We count in 1,000s.”", tools=[NL(0, 5000, 1000)]),
        N("In this problem we write a 4-digit number.", "3 thousands and 4 hundreds is 3,400.", ["3 in the thousands.", "4 in the hundreds.", "0 tens, 0 ones."],
          "Frame: “3 thousands and 4 hundreds is 3,400.”", "Use a place value chart.", "Writing 34. Response: “Where do the thousands go?”", tools=[{"k": "pvchart", "digits": 3400}]),
    ],
    "ido": [
        N("In this problem we use a double number line.", "Each km mark matches 1,000 more meters.", ["Count the km: 2.", "Count in 1,000s: 2,000.", "Then 3,000."],
          "Frame: “2 km = 2,000 m.”", "Touch each mark and count.", "Writing 200. Response: “1 km is 1,000 m.”",
          say="“How many meters in 1 km?”", tools=[CV, NL(0, 4000, 1000)]),
        N("In this problem we convert km to m.", "5 lots of 1,000 m: 5 × 1,000 = 5,000.", ["1 km = 1,000 m.", "5 × 1,000 = 5,000.", "Write 5,000 m."],
          "Frame: “5 km = 5,000 m.”", "Count in 1,000s on fingers.", "Writing 500. Response: “Count in 1,000s 5 times.”", tools=[CV]),
        N("In this problem the length is mixed.", "2 km is 2,000 m; add the 400 m: 2,400 m.", ["2 km = 2,000 m.", "Add 400 m.", "Write 2,400 m."],
          "Frame: “2 km 400 m = 2,400 m.”", "Use a place value chart.", "Writing 2,000,400 or 6,000. Response: “Add the 400 to 2,000.”",
          student="“2 km 400 m is 2,000 m and 400 m.”", tools=[{"k": "pvchart", "digits": 2400}]),
    ],
    "wedo": [
        N("In this problem we convert both ways.", "6 × 1,000 = 6,000; 2,000 ÷ 1,000 = 2.", ["km to m: × 1,000.", "m to km: ÷ 1,000."],
          "Frame: “6 km = 6,000 m.”", "Use the double number line.", "Writing 2,000 km. Response: “How many 1,000s in 2,000?”", tools=[CV]),
        N("In this problem we complete a table.", "4 km = 4,000 m; 8,000 m is 8 km.", ["4 × 1,000 = 4,000.", "8,000 ÷ 1,000 = 8."],
          "Frame: “___ km = ___ m.”", "Count in 1,000s down the table.", "Writing 4,000 km. Response: “Check the column.”", tools=[CV]),
        N("In this problem we split meters into km and m.", "3,500 has 3 thousands: 3 km, and 500 m left.", ["Find the 1,000s: 3.", "The rest: 500.", "3 km 500 m."],
          "Frame: “3,500 m is 3 km and 500 m.”", "Use a place value chart.", "Writing 35 km. Response: “How many whole 1,000s?”", tools=[{"k": "pvchart", "digits": 3500}]),
        N("In this problem 1 km is in 4 equal parts.", "1,000 shared into 4 is 250 m each.", ["The whole is 1,000 m.", "3 parts are 250 m.", "1,000 ÷ 4 = 250."],
          "Frame: “1 part = 250 m.”", "Count 250, 500, 750, 1,000.", "Writing 25. Response: “4 × 25 is 100, not 1,000.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "unit": "m"}]),
    ],
    "youdo": [
        N("In this problem we convert km to m.", "3 × 1,000 = 3,000.", ["× 1,000.", "Write 3,000 m."], "Frame: “3 km = 3,000 m.”",
          "Count in 1,000s.", "Writing 300. Response: “1 km is 1,000 m.”", tell="“km to m: multiply by 1,000.”", tools=[CV]),
        N("In this problem we convert m to km.", "8,000 ÷ 1,000 = 8.", ["How many 1,000s?", "Write 8 km."], "Frame: “8,000 m = 8 km.”",
          "Count in 1,000s to 8,000.", "Writing 800. Response: “How many 1,000s?”", tell="“m to km: divide by 1,000.”", tools=[CV]),
        N("In this problem the length is mixed.", "1,000 + 600 = 1,600.", ["1 km = 1,000 m.", "Add 600."], "Frame: “1 km 600 m = 1,600 m.”",
          "Use a place value chart.", "Writing 1,000,600. Response: “Add 600 to 1,000.”", tell="“Change the km first.”", tools=[{"k": "pvchart", "digits": 1600}]),
        N("In this problem we check 3 statements.", "6 km = 6,000 m (False); 4,000 m = 4 km (True); 2 km 50 m = 2,050 m (True).",
          ["Convert each one.", "Circle True or False."], "Frame: “This is true because ___.”", "Do one line at a time.", "Agreeing 6 km = 600 m. Response: “1 km is 1,000 m.”",
          tell="“Check each line.”", tools=[CV]),
        N("In this problem we choose the length.", "5,300 has 5 thousands and 300: 5 km 300 m.", ["Find the 1,000s: 5.", "The rest: 300 m.", "Circle c)."],
          "Frame: “5,300 m = 5 km 300 m.”", "Use a place value chart.", "Circling 53 km. Response: “How many whole 1,000s?”",
          tell="“Find the whole km first.”", tools=[{"k": "pvchart", "digits": 5300}]),
        N("In this problem we compare distances.", "2 km = 2,000 m; 2,500 m is more, so the beach is farther.", ["Change 2 km to 2,000 m.", "Compare 2,000 and 2,500.", "Circle Beach."],
          "Frame: “2,500 m is more than 2,000 m.”", "Put both on one number line.", "Circling Park (2 > 2,500 looks smaller). Response: “Use the same unit.”",
          tell="“Make the units the same first.”", tools=[CV]),
        N("In this problem we find a difference.", "1 km 200 m = 1,200 m; 1,200 − 900 = 300 m.", ["Change to m: 1,200.", "1,200 − 900 = 300.", "Write 300 m."],
          "Pre-teach “farther”. Frame: “Noor runs ___ m farther.”", "Use a bar model: Noor's bar and Amir's bar.", "Writing 1 km 200 − 900. Response: “Make the units the same.”",
          tell="“Change to meters. Then subtract.”", reveals="Converts, then subtracts. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Noor", "value": 1200}, {"label": "Amir", "value": 900}], "diff": "?"}]),
        N("In this problem we explain Tiny's mistake.", "4 km is 4,000 m; 4,000 + 70 = 4,070 m, with 0 in the hundreds.", ["4 km = 4,000 m.", "Add 70: 4,070.", "Tiny used 400 m for 4 km."],
          "Frame: “4 km is 4,000 m, not 400 m.”", "Use a place value chart: 4 thousands, 0 hundreds, 7 tens.", "Writing 4,700. Response: “70 goes in the tens.”",
          tell="“Use a place value chart.”", reveals="Places a mixed length. Skip if overloaded.", tools=[{"k": "pvchart", "digits": 4070}]),
    ],
    "exit": [
        N("In this problem we convert both ways.", "7,000 m; 9 km.", ["× 1,000 and ÷ 1,000."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 700 or 900. Note it.", reveals="Converts both ways."),
        N("In this problem we split a length.", "6 km 450 m.", ["Find the 1,000s."], "Read the question aloud.",
          "Read aloud.", "Writing 64 km 50 m. Note it.", reveals="Splits a mixed length."),
    ],
})
