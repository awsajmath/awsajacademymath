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
    dict(q='<p class="big">23 + 45</p>', a="68", slide="23 + 45 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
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
        dict(prompt="Tiny says: “The tall bottle has more water than the pot.” How can Tiny check? Circle it.",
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
        dict(wide=True, prompt="Tiny says the tall bottle holds more than the pot. How can Tiny check? Circle it.", svg=glasses([1, 1], kinds=["bottle", "pot"]),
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
    strands=["add within 20 (fluency)", "add 2-digit numbers (last term)", "2D shapes (last month)", "fractions (last week)"],
    checks=["Full or empty.", "Which glass has more?", "7 > 4."],
    gate="if full and empty are not secure, run the pre-teach: fill and empty real containers, then ask which holds more.",
    vocab=[("volume", "how much liquid is in it now"), ("capacity", "the most it can hold"), ("full", "no more can go in")],
    words=["“Is this the volume or the capacity? How much is IN it?”", "“Which glass has more? Which has less?”",
           "“Which container can hold more when it is full?”"],
    routine="Look at it, pour it, say more or less, write < > =.",
    route=["Volume: how much is in it now.", "Describe 1 glass: full, half full, nearly empty, empty.", "Compare 2 glasses: more, less.",
           "Write it with <, > or =.", "Capacity: the most it can hold.", "Order by volume, then by capacity."],
    ido_watch=["<b>Thinks the taller glass has more:</b> “Pour both into the same jug: which is more now?”",
               "<b>Mixes volume and capacity:</b> “Volume is in it now. Capacity is the most it can hold.”"],
    talk="Partner A pours water into 2 same glasses. Partner B says “The volume in A is more than the volume in B.” Swap.",
    wedo_watch=["<b>Points < the wrong way:</b> “The open side faces the bigger volume.”", "<b>Says look again:</b> “Looking is not enough. Pour to check.”"],
    stuck="Forced choice with 2 same glasses: “More or less?” Then pour to check.",
    indep="Check every student's first ★ problem within 2 minutes. Glasses, a jug and water or rice at a station. Read each question aloud.",
    skip="Protect: describe 1 volume and compare 2. Leave ordering 3 and True or False until more and less are secure.",
    exits=["A < B: compares volume and writes the symbol.", "Pour: does not judge by height."],
    show="Show glasses A, B, C, D. “True or false: A < B? A = C?” Point to the fuller glass each time.",
    stems="“The volume in A is more / less than the volume in B.” “The capacity of A is greater.” “I can pour to check.”",
    support="Same-size clear glasses, a jug, a bucket, a cup, a spoon, water or rice.",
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
          "Frame: “Tiny can pour one into the other.”", "Pour real water.", "Circling look again. Response: “Can we be sure by looking?”", tools=[JG(0.6, 0.5)]),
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
