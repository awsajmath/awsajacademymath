"""Kindergarten · Full and empty.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 4 teaching slides, worksheet, answers, true or false, TA
pre-teach, TA worksheet and its Guide D teaching guide (Curriculum Hub). Capacity is the most a container can hold;
volume is what is inside now, described in words only: empty, nearly empty, nearly full, full. No numbers or units.
Test formats added: circle all that apply, true or false (Tiny). Pictures are our own: plain clear containers with
water. Year build yb52 (24 Nov)."""
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, choices, TF, wq, Wm, cube_scale, balance, glass,
                        eglass, word_glasses, glasses_ab, JUG, CT, SC, NT)
from defs._yb38 import teen, domino

W4 = ["empty", "nearly empty", "nearly full", "full"]
FOUR = choices(W4)
DRAW = '<div class="drawbox"></div>'

WARM4 = [
    Wm(wq("Add.", domino(4, 1), "4 + 1 = {B}"), "5", "4 + 1 = ___", "Add within 5", "fluency"),
    Wm(wq("Count the cubes.", cube_scale("pear", 4, s=70, lab=False, cube=24, W_=260), "{B} cubes"), "4", "The pear is ___ cubes.",
       "Compare mass", "last week"),
    Wm(wq("Write the number.", teen(18, cell=30, gap=20), "{B}"), "18", "10 and 8 make ___", "Teen numbers", "last month"),
    Wm(wq("Circle the heavier one.", balance("bucket", "spoon", "left", s=70, W=300)) + choices(["bucket", "spoon"]), "bucket",
       "Which is heavier: the bucket or the spoon?", "Heavier and lighter", "last term"),
]

L = dict(
    id="K_Full_and_empty", warm_h=30, check_h=48,
    tools=["jug", "cube", "counters"],
    grade="Kindergarten",
    title="Full and empty",
    ican="I can say which container holds more. I can say if it is full, nearly full, nearly empty or empty.",
    ccss="K.MD.A.1",
    wrm="WRM Year 1 · Spring Block 5 · Step 4",
    prereq=[
        dict(q=wq("Circle the biggest container.", glasses_ab([0, 0, 0], ["cup", "glass", "bucket"], s=0.8, gap=30)) + choices(["A", "B", "C"]), a="C",
             slide="Which container is the biggest?"),
        dict(q=wq("Circle the full glass.", glasses_ab([1, 0], s=0.8, gap=40)) + choices(["A", "B"]), a="A", slide="Which glass is full?"),
        dict(q=wq("Circle the empty glass.", glasses_ab([1, 0], s=0.8, gap=40)) + choices(["A", "B"]), a="B", slide="Which glass is empty?"),
    ],
    intro=dict(
        vocab=[("capacity", "the most it can hold"), ("full", "water to the top"), ("empty", "nothing inside")],
        svg=word_glasses([0, 0.15, 0.85, 1], W4, s=1.0, gap=20, fs=24),
        rule="Capacity is the most it can hold. Volume is the water inside now: empty, nearly empty, nearly full, full.",
        stem="The glass is ___. The ___ has a greater capacity.",
    ),
    ido=[
        dict(prompt="Which can hold more? Circle.", svg=glasses_ab([0, 0], ["bath", "bottle"], s=1.0), work=choices(["A", "B"]), a="A (the bath)",
             notes="The bath can hold much more water: it has a greater capacity."),
        dict(prompt="Circle the word.", svg=glass(1, "glass", 1.4), work=choices(["empty", "full"]), a="full",
             notes="The water goes right to the top: full."),
        dict(prompt="Circle the words.", svg=glass(0.82, "glass", 1.4), work=choices(["nearly empty", "nearly full"]), a="nearly full",
             notes="Close to the top, but not to the top: nearly full."),
    ],
    wedo=[
        dict(prompt="Which can hold more? Circle.", svg=glasses_ab([0, 0], ["cup", "jug"], s=1.1), work=choices(["A", "B"]), a="B (the jug)"),
        dict(prompt="Circle the words.", svg=glass(0.15, "glass", 1.4), work=FOUR, a="nearly empty"),
        dict(prompt="Tiny says: “They look different. They cannot both be nearly full.” Circle True or False.",
             svg=glasses_ab([0.85, 0.85], ["glass", "tall"], s=1.0), work=TF, a="False. Both are close to the top: both are nearly full."),
        dict(prompt="Draw the water. Make the glass nearly full.", svg=eglass("glass", 1.4), a="water close to the top, not to the top"),
    ],
    youdo=[
        dict(stars=1, prompt="Which can hold more? Circle.", svg=glasses_ab([0, 0], ["bucket", "spoon"], s=1.0), work=choices(["A", "B"]), a="A (the bucket)"),
        dict(stars=1, prompt="Circle the word.", svg=glass(0, "glass", 1.4), work=choices(["empty", "full"]), a="empty"),
        dict(stars=1, prompt="Circle the word.", svg=glass(1, "tall", 1.0), work=FOUR, a="full"),
        dict(stars=2, prompt="Circle the words.", svg=glass(0.85, "jug", 1.2), work=FOUR, a="nearly full"),
        dict(stars=2, prompt="Circle the glass that is nearly empty.", svg=glasses_ab([0.85, 0.12, 1]), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=2, prompt="Tiny says: “The jug is bigger, so it has more water.” Circle True or False.",
             svg=glasses_ab([0, 0.6], ["jug", "glass"], s=1.0), work=TF, a="False. The jug is empty. The glass has more water."),
        dict(stars=3, prompt="Draw the water. Make the glass nearly empty.", svg=eglass("glass", 1.4), a="a little water at the bottom"),
        dict(stars=3, prompt="Circle all the full glasses.", svg=glasses_ab([1, 0.5, 1, 0], s=0.95, gap=34), work=choices(["A", "B", "C", "D"]), a="A and C"),
    ],
    exit=[
        dict(wide=True, prompt="Which can hold the most water? Circle.", svg=glasses_ab([0, 0], ["cup", "bucket"], s=1.0), work=choices(["A", "B"]),
             a="B (the bucket)"),
        dict(wide=True, prompt="Draw the water. Make the glass nearly full.", svg=eglass("glass", 1.2), a="water close to the top"),
    ],
)
L["student_intro"] = "In this lesson we will find which container holds more. We will say full, nearly full, nearly empty or empty."
finish_warm(L, WARM4, "Give cubes for boxes 1, 2 and 3; act out box 4 with a real bucket and spoon.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 4 · Full and empty"
L["guide_url"] = "https://drive.google.com/file/d/1JLel7T-L8I3Y2FDL3hyRfnGagAFhqMij/view"
L["guide"] = guide(
    one="Capacity is how much a container can hold and volume is how much is inside now; we describe volume as “empty, nearly empty, nearly full, full”.",
    dnm="look at the water level, not the shape of the container. Full means right to the top. A big empty jug has less water than a small glass with some water.",
    model="Clear glasses and a jug of water: pour and watch the level rise; line up an empty, nearly empty, nearly full and full glass.",
    avoid="Numbers, mL and L, measuring jugs.",
    strands=["add within 5 (fluency)", "compare mass (last week)", "teen numbers (last month)", "heavier and lighter (last term)"],
    checks=["Which container is the biggest?", "Show a full glass.", "Show an empty glass."],
    gate="if full and empty are not secure, run the TA pre-teach: pour water; the child shows a full glass, then an empty glass, and says “The glass is full because ...”.",
    vocab=[("capacity", "the most it can hold"), ("full", "water to the top"), ("empty", "nothing inside")],
    words=["“Which container can hold more? That one has the greater capacity.”", "“Capacity is the most it can hold. Volume is what is inside now.”",
           "“Is it empty, nearly empty, nearly full or full?”", "“Is it right to the top?”"],
    routine="See it, touch the level, say the word, write or circle it.",
    route=["Compare 2 containers: which can hold more? (capacity)", "Fill one: the water inside is the volume.", "Describe empty and full.",
           "Then nearly empty and nearly full.", "Tiny: look, size and shape do not decide."],
    ido_watch=["<b>Says full for nearly full:</b> “Is it right to the top? No, so it is nearly full.”",
               "<b>Picks the taller container for capacity:</b> “Pour one into the other to check.”"],
    talk="Partner A points to the water level. Partner B says the word: empty, nearly empty, nearly full or full. Swap.",
    wedo_watch=["<b>Thinks different glasses cannot both be nearly full:</b> “Check each level: is it close to the top?”",
                "<b>Draws water to the very top for nearly full:</b> “Leave a little gap at the top.”"],
    stuck="Forced choice first: “Empty or full?” Then add the nearly words.",
    indep="Check every student's first ★ problem within 2 minutes. A jug, water and 4 clear glasses at the front. Read each word aloud.",
    skip="Protect: which holds more and empty or full. Leave Tiny and the drawing until the 4 words are secure.",
    exits=["B: compares capacity (the bucket is bigger).", "Nearly full: draws the water close to the top."],
    show="Pour water to a middle level. “Nearly empty or nearly full? How do you know?” Check they look at the level.",
    stems="“The glass is empty / nearly empty / nearly full / full.” “The ___ has a greater capacity.” “There is more inside, so the volume is greater.”",
    support="A jug of water, clear glasses and cups, a bucket, a spoon, word cards: empty, nearly empty, nearly full, full.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, full, empty.",
                      point="Capacity is the most a container can hold. Volume is the water inside now, so the same glass can be empty or full.",
                      ell="Pour water while saying the word: “empty”, “nearly empty”, “nearly full”, “full”. Students hold up the matching word card.",
                      student="“The glass is full. The water is at the top.” Rehearse: choral, partner, on your own.",
                      tier2="Teach empty and full first; add nearly only when they are secure. Students pour water into a clear cup.",
                      watch="Students who mix up capacity and volume. Response: “Top of the glass is capacity. The water is volume.”")

attach(L, {
    "prereq": [
        N("In this problem we find the biggest container.", "The bucket is the biggest container.", ["Look at all 3.", "Circle C."],
          "Frame: “The bucket is the biggest.”", "Show a real cup, glass and bucket.", "Circling the glass (tall). Response: “Which is biggest?”", tools=[JUG(0, 0, 0)]),
        N("In this problem we find the full glass.", "Full means water to the top.", ["Look at the water.", "Which is at the top?", "Circle A."],
          "Frame: “Glass A is full.”", "Fill a real glass.", "Circling B. Response: “Where is the water?”", tools=[JUG(1, 0)]),
        N("In this problem we find the empty glass.", "Empty means nothing inside.", ["Look inside.", "Circle B."], "Frame: “Glass B is empty.”",
          "Empty a real glass.", "Circling A. Response: “Is there water inside?”", tools=[JUG(1, 0)],
          stuck="Gate: if full and empty are not secure, run the TA pre-teach."),
    ],
    "ido": [
        N("In this problem we compare the bath and the bottle.", "The bath can hold much more water: it has a greater capacity.",
          ["Look at the bath and the bottle.", "Which can hold more?", "Circle A."], "Frame: “The bath has a greater capacity.”",
          "Show a real bottle; talk about a bath at home.", "Circling the bottle. Response: “Which holds more water?”",
          say="“Which can hold more? That one has the greater capacity.”", tools=[JUG(0, 0)]),
        N("In this problem the water is at the top.", "Water right to the top is full.", ["Find the water level.", "Is it at the top? Yes.", "Circle full."],
          "Frame: “The glass is full.”", "Pour water to the top of a clear glass.", "Circling empty. Response: “Is there water inside?”", tools=[JUG(1)]),
        N("In this problem the water is close to the top.", "Close to the top but not at the top is nearly full.", ["Find the level.", "At the top? No.", "Close? Yes.", "Circle nearly full."],
          "Frame: “The glass is nearly full.”", "Pour almost to the top.", "Circling full. Response: “Is it right to the top?”", tools=[JUG(0.85)]),
    ],
    "wedo": [
        N("In this problem we compare a cup and a jug.", "The jug can hold more: greater capacity.", ["Look at both.", "Circle B."], "Partner says the frame.",
          "Pour a full cup into the jug: it does not fill it.", "Circling the cup. Response: “Pour to check.”", tools=[JUG(0, 0)]),
        N("In this problem the water is low.", "A little water at the bottom is nearly empty.", ["Find the level.", "Empty? No.", "A little? Yes.", "Circle nearly empty."],
          "Frame: “The glass is nearly empty.”", "Forced choice: “Empty or nearly empty?”", "Circling empty. Response: “Is there any water?”", tools=[JUG(0.15)]),
        N("In this problem Tiny thinks different glasses cannot both be nearly full.", "Both levels are close to the top, so both are nearly full.",
          ["Check glass A.", "Check glass B.", "Both nearly full.", "Circle False."], "Frame: “False. They are both nearly full.”",
          "Two different real glasses.", "Circling True. Response: “Check each level.”", tools=[JUG(0.85, 0.85)]),
        N("In this problem we draw nearly full.", "Nearly full: draw the water close to the top, leave a small gap.", ["Find the top.", "Go down a little.", "Draw a line.", "Color under it."],
          "Frame: “My glass is nearly full.”", "Look at a real nearly full glass.", "Drawing to the top. Response: “Leave a small gap.”", tools=[JUG(0.85)]),
    ],
    "youdo": [
        N("In this problem we compare a bucket and a spoon.", "The bucket holds more.", ["Look at both.", "Circle A."], "Frame: “The bucket has a greater capacity.”",
          "Real bucket and spoon.", "Circling B. Response: “Which holds more water?”", tell="“Which can hold more?”", tools=[JUG(0, 0)]),
        N("In this problem the glass has no water.", "Nothing inside is empty.", ["Look inside.", "Circle empty."], "Frame: “The glass is empty.”",
          "Real empty glass.", "Circling full. Response: “Is there water?”", tell="“Look at the water.”", tools=[JUG(0)]),
        N("In this problem the water is at the top.", "Right to the top is full.", ["Find the level.", "Circle full."], "Frame: “The glass is full.”",
          "Point to the top.", "Circling nearly full. Response: “Is it right to the top?”", tell="“Full is right to the top.”", tools=[JUG(1)]),
        N("In this problem the jug has water near the top.", "Close to the top is nearly full.", ["Find the level.", "Circle nearly full."], "Frame: “The jug is nearly full.”",
          "Word cards.", "Circling full. Response: “Is it right to the top?”", tell="“Check the top.”", tools=[JUG(0.85)]),
        N("In this problem we find nearly empty.", "B has a little water at the bottom.", ["Look at A, B, C.", "Which has a little?", "Circle B."],
          "Frame: “Glass B is nearly empty.”", "Point to each level.", "Circling A. Response: “A little water: nearly empty.”", tell="“Look for a little water.”",
          tools=[JUG(0.85, 0.12, 1)]),
        N("In this problem Tiny thinks the bigger jug has more water.", "The jug is empty; the glass has water: the glass has more.",
          ["Look inside the jug: empty.", "Look inside the glass: water.", "Circle False."], "Frame: “False. The glass has more water.”",
          "A big empty jug and a small glass with water.", "Circling True. Response: “Look inside, not at the size.”",
          tell="“Bigger does not mean more water.”", tools=[JUG(0, 0.6)]),
        N("In this problem we draw nearly empty.", "Nearly empty: a little water at the bottom.", ["Find the bottom.", "Draw a low line.", "Color under it."],
          "Frame: “My glass is nearly empty.”", "Look at a real nearly empty glass.", "Drawing no water. Response: “Nearly empty has a little.”",
          tell="“Draw a little water.”", reveals="Shows the volume word in a picture. Skip if overloaded.", tools=[JUG(0.15)]),
        N("In this problem we find all the full glasses.", "A and C are right to the top: 2 answers.", ["Check each glass.", "Circle A.", "Circle C."],
          "Frame: “A and C are full.”", "Point to each top.", "Circling only A. Response: “Check every glass.”",
          tell="“Circle ALL the full glasses.”", reveals="Finds every full glass. Skip if overloaded.", tools=[JUG(1, 0.5, 1)]),
    ],
    "exit": [
        N("In this problem we compare a cup and a bucket.", "The bucket holds the most.", ["Circle B."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling A. Note it.", reveals="Compares capacity.", tools=[JUG(0, 0)]),
        N("In this problem we draw nearly full.", "Water close to the top.", ["Draw the water."], "Read the words aloud.", "Read aloud.",
          "Drawing full or empty. Note it.", reveals="Shows nearly full.", tools=[JUG(0.85)]),
    ],
})
finish(L)
