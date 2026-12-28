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
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)

WARM4 = [
    calc("6 × 9 =", "54", "Multiply", "fluency"),
    calc("460 ÷ 10 =", "46", "Divide by 10", "last week"),
    Wm(wq("Count the sides of a pentagon.", None, "{B} sides"), "5", "A pentagon has ___ sides.", "Shape", "last month"),
    calc("345 + 128 =", "473", "Add 3-digit numbers", "last term"),
]

L = dict(
    id="G3_Measure_in_kilometres_and_metres", warm_h=30, check_h=46,
    tools=["convert", "numberline", "barmodel", "partwhole"],
    grade="Grade 3",
    title="Measure in kilometers and meters",
    slug="g3-measure-in-kilometres-and-metres",  # old title "Measure in kilometres and metres" (UK spelling): the slug keeps the live URL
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
             notes="1 km = 1,000 m. 3 km is 3 groups of 1,000 m: 3,000 m."),
        dict(prompt="The walk is 4 km and 800 m. Write it in meters.", svg=road("School", "Beach", "", parts=[("4 km", .8), ("800 m", .2)]),
             work=fr("4 km 800 m = {B} m"), a="4,800 m", notes="4 km is 4,000 m. Add the 800 m: 4,000 + 800 = 4,800 m."),
    ],
    wedo=[
        dict(prompt="Circle the best unit for the distance from Doha to Al Khor.", work=mc(["cm", "m", "km"]), a="c) km"),
        dict(prompt="Convert.", work=P2("7 km 350 m = {B} m", "2,500 m = {B} km {B} m"), a="7,350 m; 2 km 500 m"),
        dict(prompt="Dhiyab says: “2 km 50 m is shorter than 1 km 750 m.” Circle True or False.", work=TF + P2("2 km 50 m = {B} m", "1 km 750 m = {B} m"),
             a="False. 2,050 m is longer than 1,750 m."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=P2("5 km = {B} m", "6,000 m = {B} km"), a="5,000 m; 6 km"),
        dict(stars=1, prompt="Write the distance in meters.", svg=road("Mosque", "Shop", "", parts=[("2 km", .75), ("400 m", .25)]),
             work=fr("2 km 400 m = {B} m"), a="2,400 m"),
        dict(stars=1, prompt="Circle the best unit for the length of a football field.", work=mc(["mm", "cm", "m", "km"]), a="c) m"),
        dict(stars=2, prompt="Write &gt;, &lt; or =.", work=P2("3 km {B} 3,100 m", "4 km 300 m {B} 4,300 m"), a="<, =", notes="3 km = 3,000 m, so 3 km < 3,100 m; 4 km 300 m = 4,300 m"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("1 km = 100 m", "2 km = 2,000 m", "1,500 m = 1 km 500 m"), a="False, True, True"),
        dict(stars=2, prompt="Order from shortest to longest.", work=big("1 km 200 m · 900 m · 2 km") + fr("{B}, {B}, {B}"), a="900 m, 1 km 200 m, 2 km"),
        dict(stars=3, prompt="Noor runs 1 km 500 m on Monday. She runs 2 km 800 m on Tuesday. How far does she run in total?",
             work=frs("{B} m + {B} m = {B} m", "= {B} km {B} m"), a="1,500 + 2,800 = 4,300 m = 4 km 300 m", multistep=True),
        dict(stars=3, prompt="A walk is 650 m. How many more meters make 1 km? Explain how you know.", work=fr("{B} m") + fr("I know because 1 km = {B} m."),
             a="350 m. 1 km = 1,000 m, and 1,000 − 650 = 350.", multistep=True),
    ],
    exit=[
        dict(prompt="Complete.", work=fr("There are {B} meters in 1 kilometer."), a="1,000"),
        dict(prompt="Which is greater? Circle.", work=mc(["5 km 600 m", "5,060 m"]), a="a) 5 km 600 m (5,600 m is greater than 5,060 m)"),
    ],
)
L["student_intro"] = "In this lesson we will measure long distances in kilometers. 1 kilometer is 1,000 meters."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, shape cards for box 3 and base 10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 1 · Measure in kilometers and meters"
L["guide"] = guide(
    one="A kilometer is a unit for long distances and 1 km = 1,000 m, so a length like 4 km 800 m is 4 km and 800 m together: “1 kilometer is 1,000 meters. This distance is ___ km and ___ m.”",
    dnm="1 km = 1,000 m (not 100). Compare the km first, then the m: 2 km 50 m is longer than 1 km 750 m.",
    model="A long road bar: the whole distance on top, split into a km part and an m part (part-whole).",
    avoid="Comparing only the meters (50 m &lt; 750 m); 1 km = 100 m; perimeter (later steps); customary units.",
    strands=["multiply (fluency)", "divide by 10 (last week)", "shape (last month)", "add 3-digit numbers (last term)"],
    checks=["1 m = 100 cm.", "1,000 − 300 = 700.", "A pencil is measured in cm."],
    gate="if 1 m = 100 cm is not secure, measure with a meter stick first (instructional assistant pre-teach).",
    vocab=[("kilometer (km)", "1 km = 1,000 m"), ("meter (m)", "1 m = 100 cm"), ("distance", "how far it is")],
    words=["“1 kilometer is 1,000 meters.”", "“How many whole km? How many m more?”", "“Compare the km first.”"],
    routine="Say the fact, split the km and the m, convert, compare km first, check it makes sense.",
    route=["A meter stick is short; a road is long: km.", "Chorus 1 km = 1,000 m.", "3 km = 3,000 m.", "4 km 800 m = 4,800 m.",
           "Choose km, m or cm.", "Compare: km first, then m."],
    ido_watch=["<b>Writes 300 m for 3 km:</b> “1 km is 1,000 m, not 100.”", "<b>Writes 4,8 or 48:</b> “4 km is 4,000 m. Add 800 m.”"],
    talk="Partner A names a place in Qatar; partner B says km or m and why. Then convert one distance together.",
    wedo_watch=["<b>Agrees with Dhiyab:</b> “Compare the km first: 2 km or 1 km?”", "<b>Writes 25 km for 2,500 m:</b> “How many whole 1,000s?”"],
    stuck="Use a number line 0 to 1,000 m in 100s. Show 1 km as 10 jumps of 100 m.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: 1 km = 1,000 m and km + m in meters (★). Leave ordering and word problems until it is secure.",
    exits=["1,000. Shows: knows the fact.", "5 km 600 m (5,600 m is greater than 5,060 m). Shows: makes the units the same, then compares."],
    show="Display “2 km 50 m ◯ 1 km 750 m”. “Do you agree with Dhiyab that the first is smaller? Prove it.”",
    stems="“1 kilometer is 1,000 meters.” “This distance is ___ km and ___ m.” “___ is longer because ___.”",
    support="A meter stick, a 0 to 1,000 m number line, a map of Doha with distances, a place value chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: kilometer, meter, distance.",
                      point="A kilometer is 1,000 meters joined end to end, so we use km for long distances and m for short ones.",
                      ell="Walk 10 steps: about 10 m. “1 km is 1,000 m: 100 times that walk.” Students echo “1 km = 1,000 m”.",
                      student="“1 kilometer is 1,000 meters.” Rehearse: choral, partner, on your own.",
                      tier2="Hold a meter stick. Count 10 jumps of 100 m on a number line to 1,000 m.",
                      watch="Students who say 1 km = 100 m. Response: “Kilo means 1,000.”")

_NOTES = {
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
        N("In this problem we check Dhiyab.", "Compare the km first: 2 km is more than 1 km, so 2 km 50 m (2,050 m) is longer than 1,750 m.",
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
        N("In this problem we recall the fact.", "1 kilometer is 1,000 meters: kilo means 1,000.", ["Say “1 km = 1,000 m.”", "Write 1,000."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 100. Note it.", reveals="Knows 1 km = 1,000 m.", tools=[KM]),
        N("In this problem we compare.", "Make the units the same: 5 km 600 m = 5,600 m. 5,600 m is greater than 5,060 m.", ["Change 5 km 600 m to m: 5,600 m.", "Compare 5,600 and 5,060.", "Circle a)."],
          "Read the question aloud.", "Read aloud.", "Circling 5,060 m (sees 60 vs 600 wrongly). Note it.", reveals="Compares km, then m.", tools=[PW_T(5600, [5000, 600]), KM]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
_KMM = lambda k, m, ideas: S([f"Use place value cards: {k} thousands card (each 1,000 m) and a {m} card.", f"Put the {m} card on the 0s of the 1,000s card.",
                              f"Read the number: {k * 1000 + m:,} m."],
                             ["Draw a road bar.", f"Split it into a km part ({k} km = {k * 1000:,} m) and an m part ({m} m).", f"Add: {k * 1000:,} + {m} = {k * 1000 + m:,} m."],
                             "“Change the km to m first: 1 km is 1,000 m. Then add the m.”", ideas, [PW_T(k * 1000 + m, [k * 1000, m]), KM])
_UNIT = lambda what, u, ideas: S([f"Hold a ruler (cm), a meter stick (m) and point out of the window to a far place (km).", f"Ask: is {what} short, medium or very long?"],
                                 ["Draw 3 boxes: cm (short), m (medium), km (very long).", f"Draw {what} in the right box."],
                                 f"“Short things: cm. Rooms and fields: m. Roads between towns: km. So {u}.”", ideas, [CONV_T("m-cm"), KM])
_SUP = {
    "prereq": [
        S(["Lay a meter stick on the floor.", "Count the cm in 10s: 10, 20 ... 100."], ["Draw a bar of 1 m.", "Mark 10 parts of 10 cm."], "“1 m is 100 cm.”",
          "Lay 10 rulers of 10 cm end to end.", [CONV_T("m-cm")]),
        S(["Make 1,000 with 10 hundred flats.", "Take away 3 flats.", "Count: 7 hundreds = 700."], ["Draw a number line 0 to 1,000 in 100s.", "Jump back 3 hundreds."],
          "“10 hundreds take away 3 hundreds is 7 hundreds.”", "Do 10 − 3 first.", [NL_T(0, 1000, 100)]),
        _UNIT("a pencil", "cm", "Hold a pencil next to a ruler."),
    ],
    "ido": [
        S(["Lay 3 cards of 1,000 m in a line.", "Count in 1,000s: 1,000, 2,000, 3,000."], ["Draw a number line in 1,000s.", "Jump 3 times."],
          "“1 kilometer is 1,000 meters. 3 km is 3 groups of 1,000 m.”", "Do 1 km first, then 2 km.", [KM, NL_T(0, 3000, 1000)]),
        _KMM(4, 800, "Say “4 thousand 800”."),
    ],
    "wedo": [
        _UNIT("the road from Doha to Al Khor", "km", "Show the distance on a map of Qatar."),
        _KMM(7, 350, "For 2,500 m: how many whole 1,000s? 2 km, and 500 m left."),
        S(["Write both distances in m on cards: 2,050 m and 1,750 m.", "Compare the thousands first: 2 is more than 1."],
          ["Draw a number line 0 to 3,000 m.", "Mark 1,750 and 2,050.", "The one further right is longer."],
          "“Compare the km first: 2 km is more than 1 km.”", "Ask: “Which has more whole km?”", [NL_T(0, 3000, 500)]),
    ],
    "youdo": [
        S(["Lay 5 cards of 1,000 m: 5,000 m.", "Count 6,000 m in 1,000s: 6 cards, so 6 km."], ["Draw a number line in 1,000s.", "Count the jumps."],
          "“1 km = 1,000 m.”", "Count in 1,000s aloud first.", [KM, NL_T(0, 6000, 1000)]),
        _KMM(2, 400, "Point to the km part, then the m part of the road."),
        _UNIT("a football field", "m", "A football field is about 100 big steps."),
        S(["Write 3 km as 3,000 m on a card.", "Put it next to 3,100 m.", "Compare the hundreds: 0 is less than 1."], ["Draw a number line 2,900 to 3,200.", "Mark 3,000 and 3,100."],
          "“Make the units the same, then compare.”", "Do the second row the same way: 4,300 = 4,300.", [KM, NL_T(2900, 3200, 100)]),
        S(["Use the fact card: 1 km = 1,000 m.", "Check each line against the card."], ["Draw a bar of 1 km split into 1,000 m.", "Draw 1,500 m as 1 km and 500 m."],
          "“Kilo means 1,000.”", "Check line 1 together first.", [KM]),
        S(["Write each distance in m on a card: 1,200 m, 900 m, 2,000 m.", "Put the cards in order."], ["Draw a number line 0 to 2,000.", "Mark each distance."],
          "“Make the units the same, then order.”", "Find the shortest first.", [NL_T(0, 2000, 200)]),
        S(["Change both runs to m: 1,500 m and 2,800 m.", "Add with base 10 blocks: 4,300 m.", "Change back: 4 km 300 m."], ["Draw a bar model: 2 parts, 1,500 and 2,800.", "Add the parts."],
          "“Change to meters, add, then change back.”", "Add the hundreds first: 500 + 800 = 1,300.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1500, 2800], "unit": "m", "answer": 4300}]),
        S(["Walk along a number line from 650.", "Count on to 700 (50), then to 1,000 (300).", "50 + 300 = 350 m."], ["Draw a bar of 1,000 m.", "Write 650 in one part.", "Find the other part."],
          "“1 km is 1,000 m. Count on from 650 to 1,000.”", "Count on to the next hundred first.", [NL_T(600, 1000, 50), PW_T(1000, [650, "?"])]),
    ],
    "exit": [
        S(["Hold up the 1,000 m card.", "Say “1 km = 1,000 m.”"], ["Draw a bar of 1 km split into 10 parts of 100 m."], "“Kilo means 1,000.”",
          "Exit ticket: support only after the student tries alone.", [KM]),
        S(["Write 5 km 600 m as 5,600 m on a card.", "Put it next to 5,060 m.", "Compare the hundreds: 6 is more than 0."], ["Draw a number line 5,000 to 5,700.", "Mark both distances."],
          "“Make the units the same, then compare.”", "Exit ticket: support only after the student tries alone.", [PW_T(5600, [5000, 600])]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 6 × 9.", "Think 6 × 10 = 60.", "Take away 1 group of 6: 54.", "Write 54."],
       point="6 × 9 is 6 groups of 9: 6 tens take away 6.", ell="Frame: “6 × 9 = ___.”", tier2="Give a multiplication chart, 9s column.",
       watch="Writing 15 (6 + 9). Response: “6 groups of 9, not 6 + 9.”", tools=[{"k": "multchart", "hit": [6, 9]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}],
       support=S(["Make 6 rows of 10 counters: 60.", "Take 1 counter off each row: 54."], ["Draw an array: 6 rows of 9.", "Count in 9s."], "“9 is 1 less than 10.”",
                 "Use the 9s finger trick only after the array.", [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}])),
    gd(intro="In this box we divide by 10.", steps=["Read 460 ÷ 10.", "How many tens in 460?", "46 tens.", "Write 46."],
       point="Dividing by 10: every digit moves one place to the right.", ell="Frame: “There are ___ tens in 460.”", tier2="Give a place value chart.",
       watch="Writing 406 (moved one digit). Response: “Every digit moves.”", tools=[{"k": "pvchart", "digits": 460}],
       support=S(["Make 460 with 4 flats and 6 rods.", "Exchange the flats for rods: 46 rods."], ["Write 460 on a place value chart.", "Draw arrows one place right."],
                 "“How many tens in 460?”", "Do 60 ÷ 10 first.", [{"k": "bundles", "tens": 46, "ones": 0}])),
    gd(intro="In this box we count the sides of a pentagon.", steps=["Draw or hold a pentagon.", "Count each side once.", "Write 5."],
       point="A pentagon has 5 straight sides.", ell="Frame: “A pentagon has ___ sides.”", tier2="Give a pentagon shape card.",
       watch="Writing 6 (thinks of a hexagon). Response: “Count the sides with a finger.”", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}],
       support=S(["Hold a pentagon shape.", "Touch and count each side."], ["Draw a pentagon.", "Number the sides 1 to 5."], "“Penta means 5.”",
                 "Compare with a square: 4 sides.", [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}])),
    gd(intro="In this box we add 3-digit numbers.", steps=["Write 345 + 128 in columns.", "Ones: 5 + 8 = 13. Exchange 10 ones for 1 ten.", "Tens: 4 + 2 + 1 = 7.", "Hundreds: 3 + 1 = 4: 473."],
       point="We exchange 10 ones for 1 ten.", ell="Frame: “345 + 128 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 4,613 or 463 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 345, "b": 128}],
       support=S(["Make 345 and 128 with base 10.", "Put the ones together: 13. Exchange.", "Count: 473."], ["Draw a number line.", "Jump 8, then 20, then 100 from 345."],
                 "“10 ones make 1 ten.”", "Try 45 + 28 first.", [{"k": "pvchart", "digits": 345}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Kilometers and meters (1 km = 1,000 m) are Grade 4 (4.MD.A.1)."
