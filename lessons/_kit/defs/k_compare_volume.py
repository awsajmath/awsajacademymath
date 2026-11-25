"""Kindergarten · Compare volume.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 5 teaching slides, worksheet, answers, true or false, TA
pre-teach, TA worksheet and its Guide D teaching guide (Curriculum Hub). Compare the water inside two or more
containers with more and less (no numbers or units), say it both ways, find a possible volume, half full, and the
width trap (same level, wider glass, more water). Test formats added: true or false (Tiny), order, circle. Pictures
are our own: plain clear glasses, bottles and jugs. Year build yb52 (24 Nov)."""
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, choices, TF, wq, Wm, nc, svg, glass, eglass,
                        glasses_ab, cglass, JUG, CT, NT, cube_scale)
from defs._yb38 import domino, towers

ML = choices(["more", "less"])


def ab(*gl, gap=60):
    """glasses already drawn (cglass with labels) side by side."""
    return nc(svg.side_by_side(*gl, gap=gap))


def draw_pair(a, b):
    """glass A and glass B; None = an empty glass to draw the water in."""
    from defs._yb52 import lab_glass, W
    return W(svg.side_by_side(lab_glass(a or 0, "A", "glass", 1.2, 30), lab_glass(b or 0, "B", "glass", 1.2, 30), gap=70))


WARM4 = [
    Wm(wq("Add.", domino(3, 3), "3 + 3 = {B}"), "6", "3 + 3 = ___", "Add within 10", "fluency"),
    Wm(wq("Circle the words.", glass(0.85, "glass", 0.9)) + choices(["nearly empty", "nearly full"]), "nearly full",
       "Is the glass nearly empty or nearly full?", "Full and empty", "last week"),
    Wm(wq("Count the cubes.", cube_scale("ball", 6, s=70, lab=False, cube=22, W_=260), "{B} cubes"), "6", "The ball is ___ cubes.",
       "Compare mass", "last week"),
    Wm(wq("Find the difference.", towers(9, 6, s=22, nums=True), "{B}"), "3", "9 cubes and 6 cubes. The difference is ___.", "Difference", "last term"),
]

L = dict(
    id="K_Compare_volume", warm_h=30, check_h=48,
    tools=["jug", "cube", "counters"],
    grade="Kindergarten",
    title="Compare volume",
    ican="I can compare the water in 2 glasses. I can say more and less.",
    ccss="K.MD.A.2",
    wrm="WRM Year 1 · Spring Block 5 · Step 5",
    prereq=[
        dict(q=wq("Circle the word.", glass(1, "glass", 0.8)) + choices(["empty", "full"]), a="full", slide="Is the glass empty or full?"),
        dict(q=wq("Circle the words.", glass(0.15, "glass", 0.8)) + choices(["nearly empty", "nearly full"]), a="nearly empty",
             slide="Is the glass nearly empty or nearly full?"),
        dict(q=wq("Circle the bigger number.") + choices(["4", "7"]), a="7", slide="Which is bigger: 4 or 7?"),
    ],
    intro=dict(
        vocab=[("more", "a bigger amount"), ("less", "a smaller amount"), ("half full", "water halfway up")],
        svg=glasses_ab([0.8, 0.3], s=1.1, gap=70),
        rule="Look at the water inside. The glass with more water has a greater volume.",
        stem="Glass A has more water than glass B. Glass B has less water than glass A.",
    ),
    ido=[
        dict(prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.85, 0.3]), work=ML, a="more",
             notes="Same glasses. A's water is higher, so A has more water. Say it the other way: B has less."),
        dict(prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.2, 0.7]), work=ML, a="less",
             notes="A's water is lower: A has less water than B."),
        dict(prompt="Circle the glass that is half full.", svg=glasses_ab([0.15, 0.5, 1], s=1.05, gap=40), work=choices(["A", "B", "C"]), a="B",
             notes="Half full: the water is halfway up the glass."),
    ],
    wedo=[
        dict(prompt="Bottle A has ___ water than bottle B. Circle the word.", svg=glasses_ab([0.3, 0.9], ["bottle", "bottle"]), work=ML, a="less"),
        dict(prompt="Circle the glass with the most water.", svg=glasses_ab([0.5, 0.9, 0.2, 0], s=0.95, gap=32), work=choices(["A", "B", "C", "D"]), a="B"),
        dict(prompt="Tiny says: “They have the same water. The water is at the same height.” Circle True or False.",
             svg=ab(cglass(0.5, w=60, h=150, label="A"), cglass(0.5, w=150, h=150, label="B")), work=TF,
             a="False. B is wider, so B has more water."),
        dict(prompt="Glass A has more water than glass B. Draw the water in glass B.", svg=draw_pair(0.8, None), a="any water lower than A's"),
    ],
    youdo=[
        dict(stars=1, prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.9, 0.2]), work=ML, a="more"),
        dict(stars=1, prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.1, 0.6]), work=ML, a="less"),
        dict(stars=1, prompt="Circle the glass that is half full.", svg=glasses_ab([1, 0.5, 0.1], s=1.05, gap=40), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=2, prompt="Circle the glass with the least water.", svg=glasses_ab([0.6, 0.15, 0.9, 0.4], s=0.95, gap=32),
             work=choices(["A", "B", "C", "D"]), a="B"),
        dict(stars=2, prompt="Jug B has ___ water than jug A. Circle the word.", svg=glasses_ab([0.75, 0.35], ["jug", "jug"], s=1.0), work=ML, a="less"),
        dict(stars=2, prompt="Order from least to most water. Write the letters. Least first.", svg=glasses_ab([0.6, 0.2, 0.9], s=1.0, gap=40),
             work=fr("{S} {S} {S}"), a="B, A, C"),
        dict(stars=3, prompt="Tiny says: “They have the same water.” Circle True or False.",
             svg=ab(cglass(0.6, w=150, h=140, label="A"), cglass(0.6, w=60, h=140, label="B")), work=TF, a="False. A is wider, so A has more water."),
        dict(stars=3, prompt="Glass A has less water than glass B. Draw the water in glass A.",
             svg=draw_pair(None, 0.7), a="any water lower than B's"),
    ],
    exit=[
        dict(wide=True, prompt="A is nearly full. B is nearly empty. A has ___ water than B. Circle the word.", svg=glasses_ab([0.88, 0.12]),
             work=ML, a="more"),
        dict(wide=True, prompt="Draw the water. Make the glass half full.", svg=eglass("glass", 1.2), a="water halfway up"),
    ],
)
L["student_intro"] = "In this lesson we will compare the water in glasses. We will say more and less."
finish_warm(L, WARM4, "Give cubes for boxes 1, 3 and 4; show a real nearly full glass for box 2.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 5 · Compare volume"
L["guide_url"] = "https://drive.google.com/file/d/1fF59-YK3vnLND2sUQFmW_Q2klF6Rlr3m/view"
L["guide"] = guide(
    one="We compare the water inside containers and say “Glass A has more / less water than glass B”, using the amount inside, not the size of the glass.",
    dnm="say it both ways (A has more, B has less). Same height of water in a wider glass is more water. Half full means halfway up.",
    model="Two identical clear glasses side by side with different amounts of water, then two glasses of different widths.",
    avoid="Numbers, mL and L, measuring jugs.",
    strands=["add within 10 (fluency)", "full and empty (last week)", "compare mass (last week)", "difference (last term)"],
    checks=["Is the glass empty or full?", "Nearly empty or nearly full?", "Which is bigger, 4 or 7?"],
    gate="if a child cannot describe one glass as empty, nearly empty, nearly full or full, stay there: run the TA pre-teach (2 identical glasses, fill one, “What do you notice?”).",
    vocab=[("more", "a bigger amount"), ("less", "a smaller amount"), ("half full", "water halfway up")],
    words=["“Which glass has more water? Which has less?”", "“Say it the other way.”", "“How much water could be in glass B?”",
           "“Same height of water, but look at the width.”"],
    routine="See the 2 levels, point to the higher one, say more, say it the other way with less.",
    route=["Describe one glass (empty to full).", "Compare 2 glasses: more or less?", "Say it both ways.", "Find the most and the least of 4.",
           "Half full: halfway up.", "Width: same level, wider glass has more.", "Draw a possible volume."],
    ido_watch=["<b>Mixes up more and less:</b> point to the higher water: “This one has more.”",
               "<b>Says half full for any middle level:</b> “Is the water halfway up?”"],
    talk="Partner A says “Glass A has more water than glass B.” Partner B says it the other way: “Glass B has less water than glass A.”",
    wedo_watch=["<b>Agrees with Tiny (same level, same water):</b> pour both into 2 identical glasses: “Different widths, different volume.”",
                "<b>Draws B fuller than A:</b> “B has less. Draw lower than A.”"],
    stuck="Forced choice: “Which has more?” Then: “So the other one has ...?” (less).",
    indep="Check every student's first ★ problem within 2 minutes. Clear glasses and water at the front. Read each sentence aloud.",
    skip="Protect: compare a pair with more and less. Leave Tiny's width problem and ordering until the pair is secure.",
    exits=["More: compares nearly full and nearly empty.", "Half full: draws the water halfway up."],
    show="Two same-height glasses of different widths, filled to the same level. “Same volume? How do you know?” Listen for “different widths”.",
    stems="“Glass A has more water than glass B.” “Glass B has less water than glass A.” “The glass is half full.” “They have different widths, so the volume is different.”",
    support="Two identical clear glasses, one wide and one thin glass, a jug of water, word cards: more, less, half full.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: more, less, half full.",
                      point="When the glasses are the same, the higher water is more water. Volume is the amount inside, not the size of the glass.",
                      ell="Point to the higher water and say “more”; point to the lower water and say “less”. Students copy with hands high and low.",
                      student="“Glass A has more water than glass B.” Rehearse: choral, partner, on your own.",
                      tier2="Use 2 identical clear glasses and pour different amounts while students watch.",
                      watch="Students who say more for the taller glass. Response: “Look at the water inside.”")

attach(L, {
    "prereq": [
        N("In this problem we describe a glass.", "Water to the top is full.", ["Look at the water.", "Circle full."], "Frame: “The glass is full.”",
          "Real full glass.", "Circling empty. Response: “Is there water?”", tools=[JUG(1)]),
        N("In this problem we describe a glass.", "A little water at the bottom is nearly empty.", ["Find the level.", "Circle nearly empty."],
          "Frame: “The glass is nearly empty.”", "Real glass with a little water.", "Circling nearly full. Response: “Is the water high or low?”", tools=[JUG(0.15)],
          stuck="Gate: if the 4 words are not secure, stay on describing one glass."),
        N("In this problem we find the bigger number.", "7 comes after 4: 7 is bigger.", ["Count to 7.", "Circle 7."], "Frame: “7 is bigger than 4.”",
          "Towers of 4 and 7.", "Circling 4. Response: “Which tower is taller?”", tools=[NT(0, 10)]),
    ],
    "ido": [
        N("In this problem we compare 2 glasses.", "The glasses are the same, so the higher water is more: A has more.", ["Find each level.", "A is higher.", "Circle more."],
          "Frame: “Glass A has more water than glass B.”", "Pour into 2 identical glasses.", "Circling less. Response: “Which water is higher?”",
          say="“Which glass has more water? Say it the other way.”", tools=[JUG(0.85, 0.3)]),
        N("In this problem we compare 2 glasses.", "A's water is lower: A has less.", ["Find each level.", "A is lower.", "Circle less."],
          "Frame: “Glass A has less water than glass B.”", "Point low then high.", "Circling more. Response: “Is A's water higher or lower?”", tools=[JUG(0.2, 0.7)]),
        N("In this problem we find half full.", "Half full is halfway up the glass.", ["Find the middle of each glass.", "B is halfway.", "Circle B."],
          "Frame: “Glass B is half full.”", "Fold a paper glass in half to see halfway.", "Circling C (full). Response: “Halfway, not the top.”", tools=[JUG(0.15, 0.5, 1)]),
    ],
    "wedo": [
        N("In this problem we compare 2 bottles.", "Bottle A's water is lower: less.", ["Find each level.", "Circle less."], "Partner says it both ways.",
          "Real bottles.", "Circling more. Response: “Which is lower?”", tools=[JUG(0.3, 0.9)]),
        N("In this problem we find the most water.", "The highest water in the same glasses is the most: B.", ["Look at all 4.", "Find the highest water.", "Circle B."],
          "Frame: “Glass B has the most water.”", "Line up 4 real glasses.", "Circling D (empty). Response: “Most water is the highest.”", tools=[JUG(0.5, 0.9, 0.2)]),
        N("In this problem Tiny thinks the same height means the same water.", "B is wider, so the same height holds more water in B.",
          ["The water is the same height.", "B is wider.", "B has more.", "Circle False."], "Frame: “False. B is wider, so B has more.”",
          "Pour each into 2 identical glasses to check.", "Circling True. Response: “Look at the width too.”", tools=[JUG(0.5, 0.5)]),
        N("In this problem we draw water in glass B.", "B has less than A, so B's water is lower: many answers work.", ["Look at A's water.", "Draw B's water lower.", "Color under it."],
          "Frame: “B has less water than A.”", "Point to A's level first.", "Drawing B higher. Response: “Less is lower.”", tools=[JUG(0.8, 0.3)]),
    ],
    "youdo": [
        N("In this problem we compare 2 glasses.", "A's water is higher: more.", ["Find each level.", "Circle more."], "Frame: “Glass A has more water.”",
          "Point high and low.", "Circling less. Response: “Which is higher?”", tell="“Higher water is more water.”", tools=[JUG(0.9, 0.2)]),
        N("In this problem we compare 2 glasses.", "A's water is lower: less.", ["Find each level.", "Circle less."], "Frame: “Glass A has less water.”",
          "Point high and low.", "Circling more. Response: “Which is lower?”", tell="“Look at A first.”", tools=[JUG(0.1, 0.6)]),
        N("In this problem we find half full.", "Halfway up: B.", ["Find the middle.", "Circle B."], "Frame: “Glass B is half full.”",
          "Paper glass folded in half.", "Circling A. Response: “Halfway, not the top.”", tell="“Half full is halfway up.”", tools=[JUG(1, 0.5, 0.1)]),
        N("In this problem we find the least water.", "The lowest water is the least: B.", ["Look at all 4.", "Find the lowest.", "Circle B."],
          "Frame: “Glass B has the least water.”", "Line up real glasses.", "Circling C (most). Response: “Least is the lowest.”",
          tell="“Least: the lowest water.”", tools=[JUG(0.6, 0.15, 0.9)]),
        N("In this problem we compare 2 jugs.", "Jug B's water is lower: B has less.", ["Read: jug B.", "B is lower.", "Circle less."], "Frame: “Jug B has less water than jug A.”",
          "Point to B first.", "Answering for A (more). Response: “The sentence starts with B.”", tell="“Read which jug comes first.”", tools=[JUG(0.75, 0.35)]),
        N("In this problem we order 3 glasses.", "Least to most: B, A, C.", ["Find the lowest: B.", "Then A.", "Then C."], "Frame: “B has the least. C has the most.”",
          "Line up real glasses.", "Starting with the most. Response: “Least first.”", tell="“Start with the lowest water.”", tools=[JUG(0.6, 0.2, 0.9)]),
        N("In this problem Tiny thinks the same height is the same water.", "A is wider, so A has more water.", ["Same height.", "A is wider.", "Circle False."],
          "Frame: “False. A is wider, so A has more.”", "Real wide and thin glasses.", "Circling True. Response: “Look at the width.”",
          tell="“Look at how wide the glass is.”", reveals="Uses width, not only the level. Skip if overloaded.", tools=[JUG(0.6, 0.6)]),
        N("In this problem we draw water in glass A.", "A has less than B, so A's water is lower than B's.", ["Look at B's water.", "Draw A's water lower.", "Color under it."],
          "Frame: “A has less water than B.”", "Point to B's level first.", "Drawing A higher. Response: “Less is lower.”",
          tell="“There is more than 1 answer.”", reveals="Draws a possible volume. Skip if overloaded.", tools=[JUG(0.3, 0.7)]),
    ],
    "exit": [
        N("In this problem we compare nearly full and nearly empty.", "Nearly full has more.", ["Circle more."], "Read the sentence aloud.",
          "Read aloud; no prompting.", "Circling less. Note it.", reveals="Compares volume with more and less.", tools=[JUG(0.88, 0.12)]),
        N("In this problem we draw half full.", "Water halfway up.", ["Draw the water."], "Read the words aloud.", "Read aloud.",
          "Drawing full. Note it.", reveals="Shows half full.", tools=[JUG(0.5)]),
    ],
})
finish(L)
