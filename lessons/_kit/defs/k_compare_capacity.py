"""Kindergarten · Compare capacity.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 7 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Fill 2 containers with the same cup and compare the counts: more cups means a greater
capacity. The unit must be the same. A tall container does not always hold more. No mL or L. Simplified for
Kindergarten (SPED / ELL): at most 2 short lines per problem. Test formats practised: compare with &lt;, &gt;, =,
True / False. Year build yb55. The site lists this title in K W25 (the PK lessons with the same title are separate)."""
import svg
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, nc, W, choices, glasses, holds, holds_row)
from defs._yb40 import frames_v, balance

AB = choices(["A", "B"])
JUG = lambda *lv: {"k": "jug", "scale": False, "jugs": list(lv)}
CT = lambda n: {"k": "counters", "n": n, "rows": 5}
NT = lambda: {"k": "numbertrack", "from": 0, "to": 10}

WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(8, per_row=4, r=16, gap=42)), "{B}"), "8", "Count the dots.", "Counting", "fluency"),
    calc("5 + 2 =", "7", "Addition", "last term"),
    Wm(wq("Circle the heavier one.", balance("cube", "melon", tip="right")) + fr(pick("cube", "melon")), "melon", "Which is heavier?", "Mass", "last week"),
    Wm(wq("Write the number.", frames_v([10, 6], cell=40), "{B}"), "16", "1 full ten frame and 6. Write the number.", "Place value", "last month"),
]

L = dict(
    id="K_Compare_capacity", warm_h=30, check_h=48,
    tools=["jug", "counters", "numbertrack", "compare"],
    grade="Kindergarten",
    title="Compare capacity",
    ican="I can find which container holds more.",
    ccss="K.MD.A.2",
    wrm="WRM Year 1 · Spring Block 5 · Step 7",
    prereq=[
        dict(q=wq("Circle the full glass.", glasses([1.0, 0.0])) + AB, a="A", slide="Which glass is full?"),
        dict(q=wq("How many cups fill the glass?", holds("glass", 3, per=3), "{B} cups"), a="3", slide="Count the cups."),
        dict(q=big("Circle the greater number.") + choices(["5", "3"]), a="5", slide="5 or 3: which is greater?"),
    ],
    intro=dict(
        vocab=[("capacity", "how much a container can hold"), ("greater capacity", "holds more"), ("same cup", "the same unit for both")],
        svg=holds_row([("jug", 5, "A"), ("glass", 3, "B")]),
        rule="Fill each one with the same cup. More cups: greater capacity.",
        stem="Container ___ has a greater capacity than container ___.",
    ),
    ido=[
        dict(prompt="Which has the greater capacity? Circle A or B.", svg=holds_row([("jug", 5, "A"), ("glass", 3, "B")]), work=AB, a="A",
             notes="5 cups fill A. 3 cups fill B. 5 is more than 3, so A holds more."),
        dict(prompt="Which has the greater capacity? Circle A or B.", svg=holds_row([("tall", 2, "A"), ("wide", 4, "B")]), work=AB, a="B",
             notes="A is taller, but only 2 cups fill it. 4 cups fill B. Count, do not look at the height."),
    ],
    wedo=[
        dict(prompt="Circle the container with the greater capacity.", svg=holds_row([("bottle", 3, "A"), ("pot", 6, "B")]), work=AB, a="B"),
        dict(prompt="Count the cups. Write &lt;, &gt; or =.", svg=holds_row([("mug", 4, "A"), ("bucket", 6, "B")]), work=fr("4 {B} 6"), a="&lt;"),
        dict(prompt="Circle the container with the smaller capacity.", svg=holds_row([("mug", 2, "A"), ("jug", 5, "B")]), work=AB, a="A"),
        dict(prompt="A holds 6 marbles. B holds 4 cubes. Can we compare? Circle Yes or No.", svg=holds_row([("glass", 0, "A"), ("glass", 0, "B")]),
             work=fr(pick("Yes", "No")), a="No. They did not use the same unit."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the container with the greater capacity.", svg=holds_row([("glass", 2, "A"), ("jug", 5, "B")]), work=AB, a="B"),
        dict(stars=1, prompt="Circle the container with the greater capacity.", svg=holds_row([("bucket", 6, "A"), ("mug", 3, "B")]), work=AB, a="A"),
        dict(stars=1, prompt="Circle the container with the smaller capacity.", svg=holds_row([("tall", 4, "A"), ("wide", 2, "B")]), work=AB, a="B"),
        dict(stars=2, prompt="Count the cups. Write &lt;, &gt; or =.", svg=holds_row([("bottle", 5, "A"), ("jug", 5, "B")]), work=fr("5 {B} 5"), a="="),
        dict(stars=2, prompt="Count the cups. Write &lt;, &gt; or =.", svg=holds_row([("glass", 3, "A"), ("pot", 6, "B")]), work=fr("3 {B} 6"), a="&lt;"),
        dict(stars=2, wide=True, prompt="Circle the container with the greatest capacity.",
             svg=holds_row([("mug", 3, "A"), ("bucket", 7, "B"), ("jug", 5, "C")]), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=3, prompt="B holds the same as A. Draw the cups for B.", svg=W(holds_row([("jug", 4, "A"), ("pot", 0, "B")])), work="",
             a="4 cups under B"),
        dict(stars=3, prompt="Circle True or False. The tall one always holds more.", svg=holds_row([("tall", 3, "A"), ("wide", 5, "B")]), work=TF,
             a="False. B is shorter but holds 5 cups."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the container with the greater capacity.", svg=holds_row([("jug", 5, "A"), ("cup", 2, "B")]), work=AB, a="A"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=fr("7 cups {B} 2 cups"), a="&gt;"),
    ],
)
L["student_intro"] = "In this lesson we will compare capacity. We fill containers with the same cup and count."
finish_warm(L, WARM4, "Give counters for boxes 1 and 2, a real balance for box 3 and ten frames for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 7 · Compare capacity"
L["guide_url"] = "https://drive.google.com/file/d/1L50DgB0wclQrqqmkygan8J6vuWYG_8NG/view"
L["guide"] = guide(
    one="Compare the capacity of 2 containers by filling each with the same cup and comparing the counts: “Container ___ has a greater capacity than container ___.”",
    dnm="more cups to fill it means it holds more. Use the same cup for both. A tall container does not always hold more.",
    model="2 real containers filled with the same cup; the cups lined up under each one so the counts can be seen.",
    avoid="mL and L; deciding by the look only; comparing counts of different units.",
    strands=["counting (fluency)", "addition (last term)", "mass (last week)", "place value (last month)"],
    checks=["Finds the full glass.", "Counts 3 cups.", "5 is greater than 3."],
    gate="if measuring one container in cups is shaky, fill one container together and count the cups first.",
    vocab=[("capacity", "how much it can hold"), ("greater capacity", "holds more"), ("same cup", "the same unit")],
    words=["“Which container has the greater capacity? How can we check?”", "“Use the same cup for both.”", "“5 cups or 3 cups: which is more?”"],
    routine="See it, count the cups, compare the numbers, say it, write it.",
    route=["Recall capacity: fill to the top.", "Pour one into the other: which overflows?", "Fill both with the same cup and count.",
           "More cups: greater capacity. Fewer cups: smaller capacity.", "Write &lt;, &gt; or = for the counts.", "Same unit only: marbles and cubes can not be compared."],
    ido_watch=["<b>Picks the taller one:</b> “Count the cups. Do not look at the height.”",
               "<b>Says more cups means smaller:</b> “More cups to fill it: it holds more.”"],
    talk="Partner A counts the cups for A, partner B for B; together: “Container ___ has a greater capacity than container ___.”",
    wedo_watch=["<b>Writes &gt; for 4 and 6:</b> “Say it first: 4 is less than 6.”",
                "<b>Compares marbles and cubes:</b> “Is it the same unit?”"],
    stuck="Pour with real water and a cup. Line up the cups under each container.",
    indep="Check every student's first ★ problem within 2 minutes. Water, cups and 2 containers at the table if possible.",
    skip="Protect: count the cups and circle the greater capacity. Leave &lt; &gt; = and the drawing item until it is secure.",
    exits=["A: 5 cups.", "7 cups &gt; 2 cups."],
    show="Show a tall thin bottle (3 cups) and a short wide bowl (5 cups). “Which holds more? How do you know?” (The bowl: 5 cups.)",
    stems="“Container ___ has a greater capacity than container ___.” “5 is greater than 3, so A holds more.”",
    support="Real containers, one scoop cup, water or rice, counters, number track.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, greater capacity, same cup.",
                      point="We measure capacity by counting the same cup, so the count tells which container holds more.",
                      ell="Fill a cup to the top: “full”. Show 2 containers: “This one holds more: greater capacity.”",
                      student="“Container A has a greater capacity than container B.” Rehearse: choral, partner, on your own.",
                      tier2="Pour real water with one cup; put a counter down for each cup.",
                      watch="Students who choose the taller one. Response: “Count the cups.”")

attach(L, {
    "prereq": [
        N("In this problem we find the full glass.", "Full means water to the top.", ["Look at the water.", "Circle A."], "Frame: “A is full.”",
          "Fill a real cup to the top.", "Circling B. Response: “Where is the water?”", tools=[JUG(1.0, 0.0)]),
        N("In this problem we count cups.", "3 cups fill the glass: its capacity is 3 cups.", ["Count the cups.", "Write 3."], "Frame: “3 cups fill the glass.”",
          "Touch each cup.", "Counting the glass too. Response: “Count the cups only.”", tools=[CT(3)]),
        N("In this problem we compare numbers.", "5 is greater than 3: it comes later when we count.", ["Count to 5.", "Circle 5."], "Frame: “5 is greater than 3.”",
          "Build towers of 5 and 3.", "Circling 3. Response: “Which tower is taller?”", tools=[{"k": "compare", "a": 5, "b": 3}]),
    ],
    "ido": [
        N("In this problem we compare by counting cups.", "5 cups fill A, 3 fill B. More cups means A holds more.", ["Count A: 5.", "Count B: 3.", "5 is more: circle A."],
          "Frame: “Container A has a greater capacity than container B.”", "Pour real water with one cup.", "Counting only one container. Response: “Count both.”",
          say="“Which container has the greater capacity? How can we check?”", tools=[JUG(0.9, 0.5), CT(5)]),
        N("In this problem the tall one holds less.", "A is tall but holds 2 cups. B holds 4. Count, not height.", ["Count A: 2.", "Count B: 4.", "Circle B."],
          "Frame: “B has a greater capacity. 4 is more than 2.”", "Fill a tall thin bottle and a wide bowl.", "Circling A. Response: “Count the cups.”",
          student="“4 cups is more than 2 cups.”", tools=[JUG(0.4, 0.8)]),
    ],
    "wedo": [
        N("In this problem we circle the greater capacity.", "B takes 6 cups, A takes 3.", ["Count each.", "Circle the one with more cups."],
          "Frame: “Container B has a greater capacity than container A.”", "Line up counters under each.", "Circling A. Response: “Which took more cups?”",
          tools=[JUG(0.5, 1.0)]),
        N("In this problem we write a sign.", "4 is less than 6: 4 &lt; 6.", ["Count: 4 and 6.", "Say: 4 is less than 6.", "Write &lt;."],
          "Frame: “4 is less than 6.”", "Build towers of 4 and 6 cubes.", "Writing &gt;. Response: “Say it first, then write it.”", tools=[{"k": "compare", "a": 4, "b": 6}]),
        N("In this problem we circle the smaller capacity.", "A takes 2 cups, B takes 5: A holds less.", ["Count each.", "Circle the one with fewer cups."],
          "Frame: “A has a smaller capacity.”", "Point to the shorter row of cups.", "Circling B. Response: “Smaller: fewer cups.”", tools=[JUG(0.3, 0.9)]),
        N("In this problem the units are different.", "Marbles and cubes are not the same unit, so we can not compare.", ["Look at the units.", "Different: circle No."],
          "Frame: “We can not compare. The units are not the same.”", "Show a marble and a cube side by side.", "Circling Yes. Response: “Same cup for both?”",
          tools=[CT(6)]),
    ],
    "youdo": [
        N("In this problem we circle the greater capacity.", "B takes 5 cups, A takes 2.", ["1. Count A.", "2. Count B.", "3. Circle more cups."],
          "Frame: “B has a greater capacity.”", "Put counters on the cups.", "Circling A. Response: “Count the cups.”", tell="“Count the cups.”", tools=[JUG(0.4, 0.9)]),
        N("In this problem we circle the greater capacity.", "A takes 6 cups, B takes 3.", ["1. Count A.", "2. Count B.", "3. Circle more cups."],
          "Frame: “A has a greater capacity.”", "Put counters on the cups.", "Circling B. Response: “Which took more cups?”", tell="“More cups: holds more.”", tools=[JUG(1.0, 0.5)]),
        N("In this problem we circle the smaller capacity.", "B looks wide but takes 2 cups; A takes 4.", ["1. Count A.", "2. Count B.", "3. Circle fewer cups."],
          "Frame: “B has a smaller capacity.”", "Point to the shorter row of cups.", "Circling A because it is tall. Response: “Count, do not look.”",
          tell="“Smaller: fewer cups.”", tools=[JUG(0.8, 0.4)]),
        N("In this problem both hold the same.", "5 and 5: equal, so =.", ["1. Count A: 5.", "2. Count B: 5.", "3. Write =."], "Frame: “5 is equal to 5.”",
          "Pair the cups with lines.", "Writing &lt;. Response: “Are the counts the same?”", tell="“Same count: write =.”", tools=[{"k": "compare", "a": 5, "b": 5}]),
        N("In this problem we write a sign.", "3 is less than 6: 3 &lt; 6.", ["1. Count each.", "2. Say: 3 is less than 6.", "3. Write &lt;."],
          "Frame: “3 is less than 6.”", "Build towers.", "Writing &gt;. Response: “Say it first.”", tell="“Say it, then write it.”", tools=[{"k": "compare", "a": 3, "b": 6}]),
        N("In this problem there are 3 containers.", "B takes 7 cups: the most.", ["1. Count A, B and C.", "2. Find the most cups.", "3. Circle B."],
          "Frame: “B has the greatest capacity.”", "Write the count under each.", "Circling C. Response: “Which number is the greatest?”",
          tell="“Count all 3.”", tools=[CT(7)]),
        N("In this problem we draw cups.", "The same capacity means the same number of cups: 4.", ["1. Count A: 4.", "2. Draw 4 cups under B."],
          "Frame: “B holds 4 cups, the same as A.”", "Put 4 counters under B first.", "Drawing 5. Response: “The same as A.”",
          tell="“Same: draw the same number.”", reveals="Links equal capacity to equal counts. Skip if overloaded.", tools=[CT(4)]),
        N("In this problem we check a statement.", "A is tall but holds 3 cups. B holds 5. Tall does not always hold more.",
          ["1. Count A and B.", "2. B holds more.", "3. Circle False."], "Frame: “It is false. B holds more.”", "Fill a tall glass and a wide bowl.",
          "Circling True. Response: “Count the cups.”", tell="“Count, do not look at the height.”", reveals="Ignores height when comparing. Skip if overloaded.",
          tools=[JUG(0.5, 0.9)]),
    ],
    "exit": [
        N("In this problem we circle the greater capacity.", "A takes 5 cups, B takes 2.", ["Count the cups."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling B. Note it.", reveals="Compares by counting the same unit."),
        N("In this problem we write a sign.", "7 is greater than 2: &gt;.", ["Say it first."], "Read the question aloud.",
          "Read aloud.", "Writing &lt;. Note it.", reveals="Records the comparison with a sign."),
    ],
})
