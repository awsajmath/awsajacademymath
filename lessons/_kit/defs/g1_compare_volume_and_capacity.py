"""Grade 1 · Compare volume and capacity (support block).
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 5 teaching slides, worksheet, answers, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Volume is how much liquid is in a container now; capacity is
the most it can hold. Describe (full, half full, nearly empty, empty), compare (more, less, <, >, =) and order. No units
yet: compare by looking at the same glasses and by pouring. Pictures are our own: glasses, tanks and everyday
containers with water. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, pick, TF, wq, Wm, calc, nc, labeled,
                        mc, glass, glasses, slots, rect_parts, svg)

P = lambda *w: '<p class="frame">' + pick(*w) + '</p>'
SYM = big("A {B} B")


def tri(s=130):
    return nc(svg._svg(s + 8, s * 0.9 + 8, f'<polygon points="{4+s/2},4 {4+s},{4+s*0.9} 4,{4+s*0.9}" fill="#d6ecd0" stroke="#222" stroke-width="3"/>'))


WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    calc("30 + 20 =", "50", "Add tens", "last term"),
    Wm(wq("How many vertices?", tri(), "{B} vertices"), "3 vertices", "How many vertices does a triangle have?", "2D shapes", "last month"),
    Wm(wq("Circle the shape with 4 equal parts.", labeled([rect_parts([1, 1, 1, 1], w=150, h=70), rect_parts([1, 2, 1], w=150, h=70)], gap=30))
       + choices(["A", "B"]), "A", "Which shape has 4 equal parts?", "Fractions", "last week"),
]

L = dict(
    id="G1_Compare_volume_and_capacity", warm_h=30, check_h=46,
    tools=["jug", "compare", "objects"],
    grade="Grade 1",
    title="Compare volume and capacity",
    ican="I can compare how much is in a container. I can compare how much it can hold.",
    ccss="K.MD.A.2, 1.MD.A.1 (readiness)",
    wrm="WRM Year 2 · Spring Block 4 · Step 5",
    prereq=[
        dict(q=wq("Circle the full glass.", glasses([1, 0], labels="AB", s=0.8)) + choices(["A", "B"]), a="A", slide="Which glass is full?"),
        dict(q=wq("Circle the glass with more.", glasses([0.3, 0.8], labels="AB", s=0.8)) + choices(["A", "B"]), a="B", slide="Which glass has more?"),
        dict(q=wq("Write &lt; or &gt;.", None, "7 {B} 4"), a=">", slide="7 ___ 4: greater than or less than?"),
    ],
    intro=dict(
        vocab=[("volume", "how much liquid is in it now"), ("capacity", "the most it can hold"), ("full", "no more can go in")],
        svg=glasses([1, 0.5, 0.1, 0], labels=None, s=0.9),
        rule="Volume is how much is in it now. Capacity is the most it can hold. Use the same glasses to compare.",
        stem="The volume in A is more / less than the volume in B.",
    ),
    ido=[
        dict(prompt="Circle the words.", svg=glass(0.5, s=1.4), work=P("full", "half full", "empty"), a="half full",
             notes="The water is halfway up the glass: half full."),
        dict(prompt="Circle the word.", svg=glasses([0.8, 0.3], s=1.2),
             work='<p class="frame">The volume in A is ' + pick("more", "less") + ' than the volume in B.</p>', a="more",
             notes="Same glasses, so the higher water is more: A has more."),
        dict(prompt="Circle the one with the greater capacity.", svg=glasses([0, 0], kinds=["cup", "bucket"]), work=choices(["A", "B"]), a="B (the bucket)",
             notes="A bucket can hold more than a cup when both are full."),
    ],
    wedo=[
        dict(prompt="Circle the glass that is nearly empty.", svg=glasses([0.9, 0.1, 0]), work=choices(["A", "B", "C"]), a="B"),
        dict(prompt="Write &lt;, &gt; or =.", svg=glasses([0.3, 0.7], kinds=["tank", "tank"], s=0.8), work=SYM, a="A < B"),
        dict(prompt="Dhiyab says: “The tall bottle has more water than the pot.” How can Dhiyab check? Circle it.",
             svg=glasses([0.6, 0.5], kinds=["bottle", "pot"]),
             work=P("pour one into the other", "look again"), a="pour one into the other"),
        dict(prompt="Order the glasses. Start with the least water.", svg=glasses([0.6, 0.2, 0.9]), work=fr("{B} {B} {B}"), a="B, A, C"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the empty glass.", svg=glasses([0.5, 0, 1]), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=1, prompt="Circle the glass with more juice.", svg=glasses([0.4, 0.7], s=1.2), work=choices(["A", "B"]), a="B"),
        dict(stars=1, prompt="Circle the one with the greater capacity.", svg=glasses([0, 0], kinds=["bath", "mug"], s=0.8), work=choices(["A", "B"]), a="A (the bath)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=glasses([0.5, 0.5], kinds=["tank", "tank"], s=0.8), work=SYM, a="A = B"),
        dict(stars=2, prompt="Circle the word.", svg=glasses([0.2, 0.6], s=1.2),
             work='<p class="frame">The volume in A is ' + pick("more", "less") + ' than the volume in B.</p>', a="less"),
        dict(stars=2, prompt="Circle all the glasses with more water than A.", svg=glasses([0.5, 0.9, 0.2, 0.7]), work=choices(["B", "C", "D"]), a="B and D"),
        dict(stars=3, prompt="Order by capacity. Start with the smallest.", svg=glasses([0, 0, 0], kinds=["bucket", "spoon", "cup"], s=0.9),
             work=fr("{B} {B} {B}"), a="B (spoon), C (cup), A (bucket)"),
        dict(stars=3, prompt="Circle True or False for each.", svg=glasses([0.4, 0.8, 0.4]),
             work='<p class="frame">A &lt; B &nbsp; ' + pick("True", "False") + '</p><p class="frame">A = C &nbsp; ' + pick("True", "False") + '</p>',
             a="A < B True. A = C True."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=glasses([0.3, 0.8], kinds=["tank", "tank"], s=0.8), work=SYM, a="A < B"),
        dict(wide=True, prompt="Asma says the tall glass holds more than the wide glass. How can Asma check? Circle it.", svg=glasses([1, 1], kinds=["tall", "wide"]),
             work=P("pour one into the other", "look at which is taller"), a="pour one into the other"),
    ],
)
L["student_intro"] = "In this lesson we will compare volume and capacity. Volume is how much is in it. Capacity is the most it can hold."
finish_warm(L, WARM4, "Give cubes for box 1, base ten for box 2, a shape to touch for box 3 and paper to fold for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 5 · Compare volume and capacity"
L["guide_url"] = "https://drive.google.com/file/d/1IDLc0SvrcNTyTlZDJN-6egq39AB5bpTD/view"
L["guide"] = guide(
    one="Volume is how much liquid is in a container now; capacity is the most it can hold: “The volume in A is more than the volume in B.”",
    dnm="a taller container does not always hold more: compare in the same glasses or pour one into the other. Volume changes as we pour; capacity does not.",
    model="Real containers and water (or rice): fill, empty, pour into identical glasses to compare.",
    avoid="Milliliters and liters (later); judging by height alone.",
    strands=["add within 20 (fluency)", "add tens (last term)", "2D shapes (last month)", "fractions (last week)"],
    checks=["Full or empty.", "Which glass has more?", "7 > 4."],
    gate="if full and empty are not secure, run the pre-teach: fill and empty real containers, then ask which holds more.",
    vocab=[("volume", "how much liquid is in it now"), ("capacity", "the most it can hold"), ("full", "no more can go in")],
    words=["“Is this the volume or the capacity? How much is IN it?”", "“Which glass has more? Which has less?”",
           "“Which container can hold more when it is full?”"],
    routine="Look at it, pour it, say more or less, write < > =.",
    route=["Volume: how much is in it now.", "Describe 1 glass: full, half full, nearly empty, empty.", "Compare 2 glasses: more, less.",
           "Write it with <, > or =.", "Capacity: the most it can hold.", "Order by volume, then by capacity."],
    ido_watch=["<b>Thinks the taller glass has more:</b> “Pour both into the same pitcher: which is more now?”",
               "<b>Mixes volume and capacity:</b> “Volume is in it now. Capacity is the most it can hold.”"],
    talk="Partner A pours water into 2 same glasses. Partner B says “The volume in A is more than the volume in B.” Swap.",
    wedo_watch=["<b>Points < the wrong way:</b> “The open side faces the bigger volume.”", "<b>Says look again:</b> “Looking is not enough. Pour to check.”"],
    stuck="Forced choice with 2 same glasses: “More or less?” Then pour to check.",
    indep="Check every student's first ★ problem within 2 minutes. Glasses, a pitcher and water or rice at a station. Read each question aloud.",
    skip="Protect: describe 1 volume and compare 2. Leave ordering 3 and True or False until more and less are secure.",
    exits=["A < B: compares volume and writes the symbol.", "Pour: does not judge by height."],
    show="Show glasses A, B, C, D. “True or false: A < B? A = C?” Point to the fuller glass each time.",
    stems="“The volume in A is more / less than the volume in B.” “The capacity of A is greater.” “I can pour to check.”",
    support="Same-size clear glasses, a pitcher, a bucket, a cup, a spoon, water or rice.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, capacity, full.",
                      point="Volume is the liquid in the container now; capacity is how much it can hold when full, so a container can be half full but have a big capacity.",
                      ell="Pour water into a glass: “volume”. Fill it to the top: “full”, “capacity”. Students echo with a hand at the water line.",
                      student="“The volume in A is more than the volume in B.” Rehearse: choral, partner, on your own.",
                      tier2="Students pour water between 2 same glasses and say more or less.",
                      watch="Students who choose the taller glass. Response: “Pour to check.”")

JG = lambda *lv: {"k": "jug", "scale": False, "jugs": list(lv)}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}
attach(L, {
    "prereq": [
        N("In this problem we find the full glass.", "Full: no more can go in.", ["Look at the water.", "Circle A."], "Frame: “A is full.”",
          "Fill a real glass.", "Circling B. Response: “Can more go in?”", tools=[JG(1, 0)]),
        N("In this problem we find more.", "Same glasses: the higher water is more.", ["Compare the water.", "Circle B."], "Frame: “B has more.”",
          "Use 2 same glasses.", "Circling A. Response: “Which water is higher?”", tools=[JG(0.3, 0.8)]),
        N("In this problem we compare 7 and 4.", "7 is greater, so the open side faces 7.", ["Which is greater? 7.", "Write &gt;."], "Frame: “7 is greater than 4.”",
          "Use cube towers 7 and 4.", "Writing &lt;. Response: “Open side to the greater number.”", tools=[CMP(7, 4)]),
    ],
    "ido": [
        N("In this problem we describe 1 glass.", "The water is halfway up: half full.", ["Look at the water line.", "It is halfway.", "Circle half full."],
          "Frame: “The glass is half full.”", "Fill a real glass halfway.", "Circling full. Response: “Can more go in?”", tools=[JG(0.5)]),
        N("In this problem we compare 2 same glasses.", "The glasses are the same, so the higher water shows more volume.", ["The glasses are the same.", "A is higher.", "Circle more."],
          "Frame: “The volume in A is more than the volume in B.”", "Pour into 2 same glasses.", "Circling less. Response: “Which water is higher?”",
          say="“Which glass has more? Which has less?”", tools=[JG(0.8, 0.3)]),
        N("In this problem we compare capacity.", "Capacity is the most it can hold: a bucket holds more than a cup.", ["Think: fill both.", "Which holds more?", "Circle B."],
          "Frame: “The capacity of the bucket is greater.”", "Pour cups of water into a bucket.", "Circling the cup. Response: “When both are full?”", tools=[JG(0.2, 0.9)]),
    ],
    "wedo": [
        N("In this problem we find nearly empty.", "Nearly empty: a little water.", ["Look at each glass.", "Circle B."], "Partner says the stem.",
          "Show real glasses.", "Circling C (empty). Response: “Is there any water?”", tools=[JG(0.9, 0.1, 0)]),
        N("In this problem we write a symbol.", "A has less water, so A < B.", ["A has less.", "Write &lt;."], "Frame: “The volume in A is less than the volume in B.”",
          "Hold a cube tower for each tank.", "Writing &gt;. Response: “Open side to the bigger volume.”", tools=[JG(0.3, 0.7)]),
        N("In this problem the containers are different.", "Different shapes: pour one into the other to check.", ["The shapes are different.", "Looking is not enough.", "Circle pour."],
          "Frame: “Dhiyab can pour one into the other.”", "Pour real water.", "Circling look again. Response: “Can we be sure by looking?”", tools=[JG(0.6, 0.5)]),
        N("In this problem we order 3 glasses.", "Least to most: B, A, C.", ["Find the least: B.", "Then A.", "Then C."],
          "Frame: “B has the least. C has the most.”", "Line up 3 real glasses.", "Starting with the most. Response: “Least first.”", tools=[JG(0.6, 0.2, 0.9)]),
    ],
    "youdo": [
        N("In this problem we find the empty glass.", "Empty: nothing in it.", ["Look at each glass.", "Circle B."], "Frame: “B is empty.”",
          "Show an empty glass.", "Circling A. Response: “Is there water?”", tell="“Empty means nothing in it.”", tools=[JG(0.5, 0, 1)]),
        N("In this problem we find more juice.", "Same glasses: higher is more.", ["Compare the water.", "Circle B."], "Frame: “B has more.”",
          "Pour into 2 same glasses.", "Circling A. Response: “Which is higher?”", tell="“The glasses are the same.”", tools=[JG(0.4, 0.7)]),
        N("In this problem we compare capacity.", "A bath holds much more than a mug.", ["Think: fill both.", "Circle A."], "Frame: “The bath has the greater capacity.”",
          "Show a mug of water.", "Circling the mug. Response: “Which holds more when full?”", tell="“Think: when they are full.”", tools=[JG(0.2, 0.9)]),
        N("In this problem the tanks are the same.", "The water is the same height in the same tanks: A = B.", ["Compare the water.", "The same.", "Write =."],
          "Frame: “The volumes are equal.”", "Use 2 same glasses.", "Writing &gt;. Response: “Is one higher?”", tell="“Equal means the same.”", tools=[JG(0.5, 0.5)]),
        N("In this problem A has less.", "A's water is lower in the same glass.", ["Compare the water.", "Circle less."],
          "Frame: “The volume in A is less than the volume in B.”", "Point to each water line.", "Circling more. Response: “Which is lower?”",
          tell="“Lower water is less.”", tools=[JG(0.2, 0.6)]),
        N("In this problem we find all the glasses with more than A.", "A is half full. B and D are higher.", ["Look at A.", "Check B, C, D.", "Circle B and D."],
          "Frame: “B and D have more water than A.”", "Put a finger at A's water line.", "Circling only B. Response: “Check every glass.”",
          tell="“There can be more than 1 answer.”", tools=[JG(0.5, 0.9, 0.2, 0.7)]),
        N("In this problem we order by capacity.", "Spoon holds least, then cup, then bucket.", ["Smallest: spoon (B).", "Then cup (C).", "Then bucket (A)."],
          "Frame: “The spoon has the smallest capacity.”", "Fill a spoon, a cup, a bucket.", "Ordering by the letters A, B, C. Response: “Which holds least?”",
          tell="“Think: how much can each hold?”", reveals="Orders by capacity. Skip if overloaded.", tools=[JG(0.1, 0.4, 0.9)]),
        N("In this problem we check 2 statements.", "A < B: A has less, true. A = C: same water, true.", ["Compare A and B.", "Compare A and C.", "Circle True, True."],
          "Frame: “A is less than B. A is equal to C.”", "Point to the water lines.", "Circling False for A = C. Response: “Are A and C the same?”",
          tell="“Check each one.”", reveals="Reads < and = with volume. Skip if overloaded.", tools=[JG(0.4, 0.8, 0.4)]),
    ],
    "exit": [
        N("In this problem we write a symbol.", "A has less: A < B.", ["Compare.", "Write &lt;."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing &gt;. Note it.", reveals="Compares volume and writes the symbol."),
        N("In this problem the shapes are different.", "Pour to check.", ["Circle pour."], "Read the choices aloud.",
          "Read aloud.", "Circling taller. Note it.", reveals="Does not judge by height."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups, extra_tools=None):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for i, (p, s) in enumerate(zip(L[sec], lst)):
            kw = dict(p["guide"].kw)
            kw["support"] = s
            if not kw.get("tools"): kw["tools"] = s["tools"]
            p["guide"] = gd(**kw)


POUR = "Pour each into 2 same clear cups. The higher water is more."
add_support(L, {
    "prereq": [
        S(["Fill one cup to the top.", "Leave one cup empty.", "Try to pour more into each."], ["Draw 2 cups.", "Color one to the top."],
          "“Full: no more can go in. A is full.”", [JG(1, 0)]),
        S(["Put a little water in one cup, lots in the other.", "Hold the cups side by side.", "Point to the higher water."], ["Draw 2 same cups.", "Draw a line at each water level."],
          "“Same cups. The higher water is more water.”", [JG(0.3, 0.8)]),
        S(["Build a tower of 7 cubes and a tower of 4.", "Stand them side by side.", "The open side of &gt; faces 7."], ["Draw 7 dots and 4 dots in rows.", "Match them 1 to 1. 7 has 3 more."],
          "“7 is greater than 4. 7 &gt; 4.”", [CMP(7, 4), {"k": "counters", "n": 7, "rows": 7}]),
    ],
    "ido": [
        S(["Fill a clear cup to the top: full.", "Pour out half: half full.", "Pour it all out: empty."], ["Draw a cup.", "Draw a line halfway up.", "Color below the line."],
          "“The water is halfway up. The glass is half full.”", [JG(0.5)]),
        S(["Fill 2 same cups: one high, one low.", "Line up the cups.", "Touch the higher water: A."], ["Draw 2 same cups.", "Color A high and B low."],
          "“Same cups, so the higher water is more. The volume in A is more.”", [JG(0.8, 0.3)]),
        S(["Fill a cup with water.", "Pour cups into a bucket.", "Count: many cups fill the bucket."], ["Draw a cup and a bucket.", "Draw cup after cup going into the bucket."],
          "“Capacity is the most it can hold. The bucket holds more.”", [JG(0.2, 0.9)]),
    ],
    "wedo": [
        S(["Fill 3 cups: nearly full, a little, none.", "Tip each cup to look.", "Find the one with a little."], ["Draw 3 cups.", "Color a thin line at the bottom of B."],
          "“Nearly empty: only a little water. B is nearly empty.”", [JG(0.9, 0.1, 0)]),
        S(["Fill 2 same tanks or cups: A low, B high.", "Make cube towers the same heights.", "The open side of &lt; faces B."], ["Draw 2 bars: A short, B tall.", "Write A &lt; B under them."],
          "“A has less. A &lt; B.”", [JG(0.3, 0.7)]),
        S(["Fill a tall bottle and a wide pot.", "Pour the bottle into an empty pot the same as B.", "Look: is it higher or lower?"], ["Draw the bottle water poured into a pot.", "Draw both pots side by side."],
          "“Different shapes trick our eyes. Pour to check.”", [JG(0.6, 0.5)]),
        S(["Fill 3 same cups to different heights.", "Move the lowest one first.", "Then the middle, then the highest."], ["Draw 3 cups in a row.", "Number them 1, 2, 3 from least to most."],
          "“Least first: B, then A, then C.”", [JG(0.6, 0.2, 0.9)]),
    ],
    "youdo": [
        S(["Show 3 cups: half, empty, full.", "Tip each one.", "Nothing comes out of B."], ["Draw 3 cups.", "Put a cross in the cup with no water."],
          "“Empty means nothing in it. B is empty.”", [JG(0.5, 0, 1)]),
        S([POUR, "Point to the higher juice: B."], ["Draw 2 same cups.", "Draw a line at each juice level."],
          "“Same cups. B is higher, so B has more juice.”", [JG(0.4, 0.7)]),
        S(["Fill a mug.", "Think how many mugs fill a bath.", "Pour mugs into a big tub to show."], ["Draw a mug and a bath.", "Draw many mugs next to the bath."],
          "“A bath holds much more. The bath has the greater capacity.”", [JG(0.2, 0.9)]),
        S(["Fill 2 same cups to the same line.", "Hold a ruler across the tops of the water.", "The line is flat: equal."], ["Draw 2 same cups.", "Draw one straight line across both water levels."],
          "“Same cups, same height. A = B.”", [JG(0.5, 0.5)]),
        S([POUR, "Point to the lower water: A."], ["Draw 2 same cups.", "Color A low and B higher."],
          "“A is lower, so A has less.”", [JG(0.2, 0.6)]),
        S(["Fill 4 same cups like the picture.", "Put a straw across at A's water line.", "Find each cup with water above the straw."], ["Draw a line across all 4 glasses at A's water.", "Circle each glass above the line."],
          "“Above A's line means more than A. B and D.”", [JG(0.5, 0.9, 0.2, 0.7)]),
        S(["Fill a spoon, pour it into a cup.", "Fill the cup, pour it into a bucket.", "Order: spoon, cup, bucket."], ["Draw spoon, cup, bucket in a row.", "Draw small, medium and big water amounts."],
          "“The spoon holds the least. The bucket holds the most.”", [JG(0.1, 0.4, 0.9)]),
        S(["Fill 3 same cups like A, B, C.", "Compare A and B, then A and C.", "Say true or false each time."], ["Draw a line at A's water across all 3.", "B is above. C is on the line."],
          "“A &lt; B is true. A = C is true: same height.”", [JG(0.4, 0.8, 0.4)]),
    ],
    "exit": [
        S(["Fill 2 same tanks: A low, B high.", "Point to the lower water.", "The open side faces B."], ["Draw A short and B tall.", "Write A &lt; B."],
          "“A has less. A &lt; B.”", [JG(0.3, 0.8)]),
        S(["Fill a tall glass and a wide glass to the top.", "Pour the tall glass into an empty wide glass.", "Look: does it fill it?"], ["Draw the tall glass poured into the wide glass."],
          "“Taller is not always more. Pour to check.”", [JG(1, 1)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Start at 9.", "Make 10: 9 + 1.", "Add the 5 left: 15."],
        point="9 needs 1 to make 10, so we split 6 into 1 and 5: 10 + 5 = 15.", ell="Frame: “9 + 6 = 15.”",
        tier2="Give 2 ten frames and counters.", watch="Writing 14 (counting 9 again). Response: “Start at 9, count on 6.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "marks": [9], "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}],
        support=S(["Put 9 counters in a ten frame.", "Add 6 counters: 1 fills the frame.", "5 go in the next frame: 10 and 5."], ["Draw 2 ten frames.", "Draw 9 dots, then 6 more."],
                  "“9 and 1 make 10. 10 and 5 make 15.”", [{"k": "tenframe", "count": 9, "count2": 6}])),
    _gd(intro="In this box we add tens: 30 + 20.", steps=["Show 3 tens.", "Add 2 tens.", "Count the tens: 5 tens = 50."],
        point="3 tens and 2 tens make 5 tens, like 3 + 2 = 5, so 30 + 20 = 50.", ell="Frame: “3 tens and 2 tens make 5 tens.”",
        tier2="Give 5 ten rods.", watch="Writing 32 or 5. Response: “How many tens? 5 tens is 50.”",
        tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "marks": [30], "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}],
        support=S(["Put out 3 ten rods.", "Add 2 more ten rods.", "Count in tens: 10, 20, 30, 40, 50."], ["Draw 3 long sticks and 2 long sticks.", "Count the sticks in tens."],
                  "“3 tens and 2 tens make 5 tens: 50.”", [{"k": "bundles", "tens": 5, "ones": 0}])),
    _gd(intro="In this box we count the vertices of a triangle.", steps=["Put a finger on a corner.", "Count each corner once.", "Write 3."],
        point="A vertex is a corner where 2 sides meet; a triangle has 3 sides, so 3 vertices.", ell="Frame: “A triangle has 3 vertices.”",
        tier2="Give a paper triangle to touch.", watch="Counting a corner twice. Response: “Mark each corner as you count.”",
        tools=[{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}],
        support=S(["Make a triangle with 3 straws.", "Put a counter on each corner.", "Count the counters: 3."], ["Draw the triangle.", "Dot each corner and number it 1, 2, 3."],
                  "“Each corner is a vertex. 1, 2, 3 vertices.”", [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}])),
    _gd(intro="In this box we find 4 equal parts.", steps=["Look at each shape.", "Are the parts the same size?", "Circle A."],
        point="Equal parts are the same size; B has 3 parts and they are not equal, so A shows 4 equal parts.", ell="Frame: “A has 4 equal parts.”",
        tier2="Fold a paper strip in half, then in half again.", watch="Circling B because it has lines. Response: “Count the parts. Are they the same size?”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 0}],
        support=S(["Fold a paper strip in half, then in half again.", "Open it: 4 parts.", "Lay the parts on top of each other: the same size."], ["Draw a long rectangle.", "Split it into 4 same-size parts."],
                  "“4 parts, all the same size: 4 equal parts.”", [{"k": "fractionbar", "den": 4, "shaded": 0}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "marks": [9], "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "marks": [30], "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}, {"k": "base10", "a": 30, "b": 20, "op": "+", "cols": ["T", "O"], "answer": 50}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "paperfold", "shape": "strip", "parts": 4}],
    ],
    "prereq": [
        [{"k": "jug", "scale": False, "jugs": [1, 0]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [1, 0], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.3, 0.8]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.3, 0.8], "mode": "pour"}],
        [{"k": "compare", "a": 7, "b": 4, "towers": False}, {"k": "cube", "towers": [7, 4]}, {"k": "counters", "n": 7, "rows": 7}],
    ],
    "ido": [
        [{"k": "jug", "scale": False, "jugs": [0.5]}, {"k": "pour", "containers": ["pitcher"], "levels": [0.5], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.8, 0.3], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.2, 0.9]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.2, 0.9], "mode": "pour"}],
    ],
    "wedo": [
        [{"k": "jug", "scale": False, "jugs": [0.9, 0.1, 0]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.9, 0.1, 0], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.3, 0.7]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.3, 0.7], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.6, 0.5]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.6, 0.5], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.6, 0.2, 0.9]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.6, 0.2, 0.9], "mode": "pour"}],
    ],
    "youdo": [
        [{"k": "jug", "scale": False, "jugs": [0.5, 0, 1]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.5, 0, 1], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.4, 0.7]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.4, 0.7], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.2, 0.9]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.2, 0.9], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.5, 0.5]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.5, 0.5], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.2, 0.6]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.2, 0.6], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.5, 0.9, 0.2, 0.7]}, {"k": "pour", "containers": ["glass", "glass", "glass", "glass"], "levels": [0.5, 0.9, 0.2, 0.7], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.1, 0.4, 0.9]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.1, 0.4, 0.9], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [0.4, 0.8, 0.4]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.4, 0.8, 0.4], "mode": "pour"}],
    ],
    "exit": [
        [{"k": "jug", "scale": False, "jugs": [0.3, 0.8]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.3, 0.8], "mode": "pour"}],
        [{"k": "jug", "scale": False, "jugs": [1, 1]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [1, 1], "mode": "pour"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "tenframe", "count": 9, "count2": 6, "frames": 2}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "bundles", "tens": 3, "ones": 0}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0}),
    ],
    "prereq": [
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [1, 0], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 0]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.3, 0.8], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.3, 0.8]}),
        ({"k": "cube", "towers": [7, 4]}, {"k": "dotcards", "n": 7, "layout": "scatter"}),
    ],
    "ido": [
        ({"k": "pour", "containers": ["pitcher"], "levels": [0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.8, 0.3], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.2, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.2, 0.9]}),
    ],
    "wedo": [
        ({"k": "jug", "scale": False, "jugs": [0.9, 0.1, 0]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.9, 0.1, 0], "mode": "pour"}),
        ({"k": "jug", "scale": False, "jugs": [0.3, 0.7]}, {"k": "pour", "containers": ["glass", "glass"], "levels": [0.3, 0.7], "mode": "pour"}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.6, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.6, 0.5]}),
        ({"k": "jug", "scale": False, "jugs": [0.6, 0.2, 0.9]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.6, 0.2, 0.9], "mode": "pour"}),
    ],
    "youdo": [
        ({"k": "jug", "scale": False, "jugs": [0.5, 0, 1]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.5, 0, 1], "mode": "pour"}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.4, 0.7], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.4, 0.7]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.2, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.2, 0.9]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.5, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 0.5]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.2, 0.6], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.2, 0.6]}),
        ({"k": "pour", "containers": ["glass", "glass", "glass", "glass"], "levels": [0.5, 0.9, 0.2, 0.7], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 0.9, 0.2, 0.7]}),
        ({"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.1, 0.4, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.1, 0.4, 0.9]}),
        ({"k": "jug", "scale": False, "jugs": [0.4, 0.8, 0.4]}, {"k": "pour", "containers": ["glass", "glass", "glass"], "levels": [0.4, 0.8, 0.4], "mode": "pour"}),
    ],
    "exit": [
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [0.3, 0.8], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.3, 0.8]}),
        ({"k": "pour", "containers": ["glass", "glass"], "levels": [1, 1], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 1]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 vertices', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the shape with 4 equal parts.', at=1, correct_when='Points to A', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the full glass.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='point', prompt='Point to the glass with more.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 0.8]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'compare', 'a': 7, 'b': 4, 'towers': False}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['full', 'empty'], answer='full', correct_when='Shows full: half full', tool={'k': 'jug', 'scale': False, 'jugs': [0.5]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['more', 'less'], answer='more', correct_when='Shows more: more', tool={'k': 'jug', 'scale': False, 'jugs': [0.8, 0.3]}),
        dict(mode='point', prompt='Point to the one with the greater capacity.', at=2, correct_when='Points to B (the bucket)', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.9]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the glass that is nearly empty.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.1, 0]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: A < B', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 0.7]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['pour one into the other', 'look again'], answer='pour one into the other', correct_when='Points to or taps pour one into the other: pour one into the other', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 0.5]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}], correct_when='Points to them in order: B, A, C', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 0.2, 0.9]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the empty glass.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0, 1]}),
        dict(mode='point', prompt='Point to the glass with more juice.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 0.7]}),
        dict(mode='point', prompt='Point to the one with the greater capacity.', correct_when='Points to A (the bath)', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.9]}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='A is ___ B.', correct_when='Says it (or shows the sign cards): A = B', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0.5]}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['more', 'less'], answer='less', correct_when='Shows less: less', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.6]}),
        dict(mode='tap', card='word', prompt='Point to all the glasses with more water than A.', choices=['B', 'C', 'D'], answers=['B', 'D'], correct_when='Points to B and D', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0.9, 0.2, 0.7]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}], correct_when='Points to them in order: B (spoon), C (cup), A (bucket)', tool={'k': 'jug', 'scale': False, 'jugs': [0.1, 0.4, 0.9]}),
        dict(mode='point', prompt='Point to True or False for each.', correct_when='Points to A < B True. A = C True.', tool={'k': 'jug', 'scale': False, 'jugs': [0.4, 0.8, 0.4]}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: A < B', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 0.8]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['pour one into the other', 'look at which is taller'], answer='pour one into the other', correct_when='Points to or taps pour one into the other: pour one into the other', tool={'k': 'jug', 'scale': False, 'jugs': [1, 1]}),
    ],
})
