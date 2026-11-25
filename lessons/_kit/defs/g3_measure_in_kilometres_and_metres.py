"""Grade 3 · Measure in kilometres and metres (G3 W32).
Sources: WRM Year 4 Spring Block 2 (Length and perimeter) Step 1 teaching slides, worksheet, TA pre-teach, answers and
its Guide D teaching guide (Curriculum Hub). A kilometer is a unit for long distances and 1 km = 1,000 m; a length
like 4 km 800 m is 4 km and 800 m together (4,800 m); choose km, m or cm for a length; compare the km first, then the
m. Pictures: a long road bar with the distance on it, split into a km part and an m part. Site title keeps the WRM
spelling; all other text uses US spelling (meter, kilometer). Simplified for Grade 3 (SPED / ELL). Test formats
practised: 3-4 option multiple choice, True / False, compare with &gt; &lt; =, ordering, a 2-step word problem with its
own working grid, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, road,
                        CONV_T, NL_T, BAR_T, PW_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
P2 = lambda *x: fr(SP.join(x))
KM = CONV_T("km-m")

WARM4 = [
    calc("6 × 9 =", "54", "Multiply", "fluency"),
    calc("460 ÷ 10 =", "46", "Divide by 10", "last week"),
    Wm(wq("Count the sides of a pentagon.", None, "{B} sides"), "5", "A pentagon has ___ sides.", "Shape", "last month"),
    calc("3,450 + 1,280 =", "4,730", "Add 4-digit numbers", "last term"),
]

L = dict(
    id="G3_Measure_in_kilometres_and_metres", warm_h=30, check_h=46,
    tools=["convert", "numberline", "barmodel", "partwhole"],
    grade="Grade 3",
    title="Measure in kilometres and metres",
    ican="I can measure long distances in kilometers and meters. 1 km = 1,000 m.",
    ccss="4.MD.A.1",
    wrm="WRM Year 4 · Spring Block 2 · Step 1",
    prereq=[
        dict(q=f'1 m = ? cm. Circle.{mc(["10", "100", "1,000"])}', a="b) 100", slide="1 m = ___ cm: 10, 100 or 1,000?"),
        calc("1,000 − 300 =", "700", "Subtract", "check"),
        dict(q=f'Circle the unit for the length of a pencil.{mc(["cm", "m", "km"])}', a="a) cm", slide="A pencil: cm, m or km?"),
    ],
    intro=dict(
        vocab=[("kilometer (km)", "a unit for long distances: 1 km = 1,000 m"), ("meter (m)", "1 m = 100 cm"),
               ("distance", "how far it is from one place to another")],
        svg=road("School", "Park", "1 km = 1,000 m"),
        rule="1 km = 1,000 m. Use km for long distances. Compare the km first, then the m.",
        stem="This distance is ___ km and ___ m. That is ___ m.",
    ),
    ido=[
        dict(prompt="The road is 3 km long. Convert to meters.", svg=road("Home", "Souq", "3 km"), work=fr("3 km = {B} m"), a="3,000 m",
             notes="1 km = 1,000 m. 3 km is 3 lots of 1,000 m: 3,000 m."),
        dict(prompt="The walk is 4 km and 800 m. Write it in meters.", svg=road("School", "Beach", "", parts=[("4 km", .8), ("800 m", .2)]),
             work=fr("4 km 800 m = {B} m"), a="4,800 m", notes="4 km is 4,000 m. Add the 800 m: 4,000 + 800 = 4,800 m."),
    ],
    wedo=[
        dict(prompt="Circle the best unit for the distance from Doha to Al Khor.", work=mc(["cm", "m", "km"]), a="c) km"),
        dict(prompt="Convert.", work=P2("7 km 350 m = {B} m", "2,500 m = {B} km {B} m"), a="7,350 m; 2 km 500 m"),
        dict(prompt="Tiny says: “2 km 50 m is shorter than 1 km 750 m.” Circle True or False.", work=TF + P2("2 km 50 m = {B} m", "1 km 750 m = {B} m"),
             a="False. 2,050 m is longer than 1,750 m."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=P2("5 km = {B} m", "6,000 m = {B} km"), a="5,000 m; 6 km"),
        dict(stars=1, prompt="Write the distance in meters.", svg=road("Mosque", "Shop", "", parts=[("2 km", .75), ("400 m", .25)]),
             work=fr("2 km 400 m = {B} m"), a="2,400 m"),
        dict(stars=1, prompt="Circle the best unit for the length of a football field.", work=mc(["mm", "cm", "m", "km"]), a="c) m"),
        dict(stars=2, prompt="Write &gt;, &lt; or =.", work=P2("3 km {B} 3,100 m", "4 km 300 m {B} 4,300 m"), a="&lt;; ="),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("1 km = 100 m", "2 km = 2,000 m", "1,500 m = 1 km 500 m"), a="False, True, True"),
        dict(stars=2, prompt="Order from shortest to longest.", work=big("1 km 200 m · 900 m · 2 km") + fr("{B}, {B}, {B}"), a="900 m, 1 km 200 m, 2 km"),
        dict(stars=3, prompt="Noor runs 1 km 500 m on Monday. She runs 2 km 800 m on Tuesday. How far does she run in total?",
             work=frs("{B} m + {B} m = {B} m", "= {B} km {B} m"), a="1,500 + 2,800 = 4,300 m = 4 km 300 m", multistep=True),
        dict(stars=3, prompt="A walk is 650 m. How many more meters make 1 km? Explain how you know.", work=fr("1,000 − 650 = {B} m"),
             a="350 m. 1 km = 1,000 m.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr("There are {B} meters in 1 kilometer."), a="1,000"),
        dict(wide=True, prompt="Which is greater? Circle.", work=mc(["4 km", "4 km 300 m"]), a="b) 4 km 300 m (4,300 m &gt; 4,000 m)"),
    ],
)
L["student_intro"] = "In this lesson we will measure long distances in kilometers. 1 kilometer is 1,000 meters."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, shape cards for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 1 · Measure in kilometres and metres"
L["guide"] = guide(
    one="A kilometer is a unit for long distances and 1 km = 1,000 m, so a length like 4 km 800 m is 4 km and 800 m together: “1 kilometer is 1,000 meters. This distance is ___ km and ___ m.”",
    dnm="1 km = 1,000 m (not 100). Compare the km first, then the m: 2 km 50 m is longer than 1 km 750 m.",
    model="A long road bar: the whole distance on top, split into a km part and an m part (part-whole).",
    avoid="Comparing only the meters (50 m &lt; 750 m); 1 km = 100 m; perimeter (later steps); customary units.",
    strands=["multiply (fluency)", "divide by 10 (last week)", "shape (last month)", "add 4-digit numbers (last term)"],
    checks=["1 m = 100 cm.", "1,000 − 300 = 700.", "A pencil is measured in cm."],
    gate="if 1 m = 100 cm is not secure, measure with a meter stick first (TA pre-teach).",
    vocab=[("kilometer (km)", "1 km = 1,000 m"), ("meter (m)", "1 m = 100 cm"), ("distance", "how far it is")],
    words=["“1 kilometer is 1,000 meters.”", "“How many whole km? How many m more?”", "“Compare the km first.”"],
    routine="Say the fact, split the km and the m, convert, compare km first, check it makes sense.",
    route=["A meter stick is short; a road is long: km.", "Chorus 1 km = 1,000 m.", "3 km = 3,000 m.", "4 km 800 m = 4,800 m.",
           "Choose km, m or cm.", "Compare: km first, then m."],
    ido_watch=["<b>Writes 300 m for 3 km:</b> “1 km is 1,000 m, not 100.”", "<b>Writes 4,8 or 48:</b> “4 km is 4,000 m. Add 800 m.”"],
    talk="Partner A names a place in Qatar; partner B says km or m and why. Then convert one distance together.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Compare the km first: 2 km or 1 km?”", "<b>Writes 25 km for 2,500 m:</b> “How many whole 1,000s?”"],
    stuck="Use a number line 0 to 1,000 m in 100s. Show 1 km as 10 jumps of 100 m.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: 1 km = 1,000 m and km + m in meters (★). Leave ordering and word problems until it is secure.",
    exits=["1,000. Shows: knows the fact.", "4 km 300 m. Shows: compares km, then m."],
    show="Display “2 km 50 m ◯ 1 km 750 m”. “Do you agree with Tiny that the first is smaller? Prove it.”",
    stems="“1 kilometer is 1,000 meters.” “This distance is ___ km and ___ m.” “___ is longer because ___.”",
    support="A meter stick, a 0 to 1,000 m number line, a map of Doha with distances, a place value chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: kilometer, meter, distance.",
                      point="A kilometer is 1,000 meters joined end to end, so we use km for long distances and m for short ones.",
                      ell="Walk 10 steps: about 10 m. “1 km is 1,000 m: 100 times that walk.” Students echo “1 km = 1,000 m”.",
                      student="“1 kilometer is 1,000 meters.” Rehearse: choral, partner, on your own.",
                      tier2="Hold a meter stick. Count 10 jumps of 100 m on a number line to 1,000 m.",
                      watch="Students who say 1 km = 100 m. Response: “Kilo means 1,000.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "1 m = 100 cm.", ["Look at a meter stick.", "Write 100."], "Frame: “1 m = ___ cm.”", "Meter stick.",
          "Writing 10. Response: “Count the cm on the meter stick.”", stuck="Gate: if this is not secure, measure with a meter stick first.", tools=[CONV_T("m-cm")]),
        N("In this problem we subtract from 1,000.", "1,000 − 300 = 700.", ["10 hundreds − 3 hundreds = 7 hundreds."], "Frame: “1,000 − 300 = ___.”",
          "Count back in 100s.", "Writing 970. Response: “Take 3 hundreds.”", tools=[NL_T(0, 1000, 100)]),
        N("In this problem we choose a unit.", "A pencil is short: cm.", ["Is it short or long?", "Circle cm."], "Frame: “A pencil is about 15 ___.”",
          "Hold a pencil by a ruler.", "Circling km. Response: “Is a pencil a long road?”", tools=[CONV_T("m-cm")]),
    ],
    "ido": [
        N("In this problem we convert km to m.", "Each km is 1,000 m, so 3 km is 3 × 1,000 = 3,000 m.", ["1 km = 1,000 m.", "3 × 1,000 = 3,000.", "Write 3,000 m."],
          "Frame: “3 km = ___ m.”", "Number line in 1,000s.", "Writing 300. Response: “1 km is 1,000 m.”", say="“1 kilometer is 1,000 meters.”", tools=[KM]),
        N("In this problem the distance has km and m.", "4 km 800 m is 4,000 m and 800 m more: 4,800 m.", ["4 km = 4,000 m.", "Add 800 m.", "4,800 m."],
          "Point to the km part, then the m part.", "Part-whole: 4,000 and 800.", "Writing 4,800 km. Response: “Which unit now?”",
          student="“This distance is 4 km and 800 m.”", tools=[PW_T(4800, [4000, 800]), KM]),
    ],
    "wedo": [
        N("In this problem we choose a unit.", "Doha to Al Khor is a long road: km.", ["Long or short?", "Circle km."], "Frame: “It is long, so I use km.”",
          "Show a map.", "Circling m. Response: “Would we walk 1,000s of meter sticks?”", tools=[KM]),
        N("In this problem we convert both ways.", "7 km 350 m = 7,000 + 350 = 7,350 m. 2,500 m = 2,000 m + 500 m = 2 km 500 m.",
          ["km to m: × 1,000, add the m.", "m to km: how many whole 1,000s?"], "Partners say “___ km and ___ m.”", "Place value chart.",
          "Writing 25 km. Response: “How many whole 1,000s?”", tools=[KM, PW_T(2500, [2000, 500])]),
        N("In this problem we check Tiny.", "Compare the km first: 2 km is more than 1 km, so 2 km 50 m (2,050 m) is longer than 1,750 m.",
          ["2 km 50 m = 2,050 m.", "1 km 750 m = 1,750 m.", "2,050 &gt; 1,750. Circle False."], "Frame: “I disagree because ___.”",
          "Number line 0 to 3,000 m.", "Agreeing (looks at 50 and 750). Response: “Compare the km first.”", tools=[NL_T(0, 3000, 500)]),
    ],
    "youdo": [
        N("In this problem we convert.", "5 × 1,000 = 5,000 m; 6,000 ÷ 1,000 = 6 km.", ["km to m: × 1,000.", "m to km: ÷ 1,000."], "Frame: “5 km = ___ m.”",
          "Number line in 1,000s.", "Writing 500. Response: “1 km is 1,000 m.”", tell="“1 km = 1,000 m.”", tools=[KM]),
        N("In this problem we write a distance in meters.", "2,000 + 400 = 2,400 m.", ["2 km = 2,000 m.", "Add 400 m."], "Frame: “2 km 400 m = ___ m.”",
          "Part-whole.", "Writing 2,004 or 600. Response: “2 km is 2,000 m.”", tell="“Change the km to m first.”", tools=[PW_T(2400, [2000, 400])]),
        N("In this problem we choose a unit.", "A football field is about 100 m: m.", ["Short or long?", "Circle m."], "Frame: “It is about 100 ___.”",
          "Picture the field.", "Circling km. Response: “Could you walk it in 1 minute?”", tell="“Think: how long is it?”", tools=[CONV_T("m-cm")]),
        N("In this problem we compare.", "3 km = 3,000 m &lt; 3,100 m; 4 km 300 m = 4,300 m, equal.", ["Change to m.", "Compare."], "Frame: “___ is less than ___.”",
          "Place value chart.", "Writing &gt; for 3 km (3 &gt; 3,100?). Response: “Same units first.”", tell="“Make the units the same.”", tools=[KM]),
        N("In this problem we check 3 facts.", "1 km = 1,000 m (so the first is False); 2,000 m (True); 1,500 m = 1 km 500 m (True).", ["Check each fact.", "Circle."],
          "Frame: “This is false because ___.”", "Fact card.", "Circling True for 1 km = 100 m. Response: “Kilo means 1,000.”", tell="“Check each line.”",
          tools=[KM]),
        N("In this problem we order distances.", "In meters: 1,200 m, 900 m, 2,000 m. Order: 900 m, 1 km 200 m, 2 km.", ["Change all to m.", "Order.", "Write them."],
          "Frame: “___ is the shortest.”", "Write each in m under it.", "Ordering by 1, 900, 2. Response: “Same units first.”", tell="“Make the units the same.”",
          tools=[NL_T(0, 2000, 200)]),
        N("In this problem we add 2 runs.", "1,500 + 2,800 = 4,300 m = 4 km 300 m.", ["Change to m.", "Add.", "Write in km and m."],
          "Pre-teach “in total”. Frame: “She runs ___ km ___ m.”", "A bar model: 2 parts.", "Adding km and m separately and getting 3 km 1,300 m. Response: “1,000 m makes 1 more km.”",
          tell="“Change to meters, then add.”", reveals="Adds lengths in 2 units. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1500, 2800], "unit": "m"}]),
        N("In this problem we find how many more.", "1 km = 1,000 m; 1,000 − 650 = 350 m.", ["1 km = 1,000 m.", "1,000 − 650 = 350."],
          "Frame: “I know because 1 km is ___ m.”", "Number line: count on from 650 to 1,000.", "Writing 450. Response: “Count on: 650 to 700 to 1,000.”",
          tell="“Count on to 1,000.”", reveals="Finds the difference to 1 km. Skip if overloaded.", tools=[NL_T(600, 1000, 50)]),
    ],
    "exit": [
        N("In this problem we recall the fact.", "1,000.", ["Kilo means 1,000."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 100. Note it.", reveals="Knows 1 km = 1,000 m."),
        N("In this problem we compare.", "4 km 300 m = 4,300 m &gt; 4,000 m.", ["Same km; compare the m."], "Read the question aloud.", "Read aloud.",
          "Circling 4 km. Note it.", reveals="Compares km, then m."),
    ],
})
