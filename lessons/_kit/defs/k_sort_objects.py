"""Kindergarten · Sort objects.
Sources: WRM Y1 Autumn Block 1 Step 1 teaching slides (color and shape recap, same and different; cubes sorted by color;
fruit sorted by type of fruit, then by color; shapes sorted by shape, then by color; buttons sorted by number of holes,
"Find the sorting rule"), the worksheet (circle each group; draw each group in 2 and 3 groups; sort classroom objects
2 ways), the TA pre-teach (sort animals: grey and not grey), the true or false (shapes sorted by color) and its Guide D
teaching guide (Curriculum Hub). Pictures are redrawn: sorting hoops (the defs/_cc_b1.py hoops in our own helper, so flat
shapes and buttons can go in them), mixed mats, clusters and rule cards, big and uncluttered for SPED/ELL Kindergarten.
Counting is light (one problem): this step is about sorting by one rule."""
from lessons import _gd
from defs._cc_b1 import w4, big, vis, RED, YEL, GRN, BLU
from defs._pk_b1 import two_sets
from defs.k_number_bonds_to_10 import wshapes
from defs._yb14_a import prow, pgrid, mat, clusters, hoops, hoops_count, boxes, rules, arrow, side, stack, W, SKY

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
STEM = "I sorted by ___."
BRN_, GRY_ = "#c98b4a", "#9a9a9a"        # dogs and cats: mixed colors in each hoop, so the rule can only be the kind
R_, Y_, B_, G_ = ("cube", RED), ("cube", YEL), ("cube", BLU), ("cube", GRN)


def OB(*items):
    """the objects tool loaded with these groups: (kind, n, color)."""
    return {"k": "objects", "items": [{"kind": k, "n": n, "color": c} for k, n, c in items]}


BIGSMALL = {"k": "objects", "items": [{"kind": "ball", "n": 1, "color": c} for c in ("red", "blue", "yellow")]
                       + [{"kind": "ball", "n": 1, "color": c, "size": "small"} for c in ("yellow", "red", "blue")]}


def SH(*names):
    return {"k": "shapes2d", "shapes": list(names)}


W4, WARM = w4([
    dict(q=f'Count. How many?{vis(prow([("star", YEL)] * 4, s=46))}{big("{B}")}', a="4", slide="Count the stars. How many?",
         strand="Counting", when="fluency"),
    dict(q=f'Circle the <b>circle</b>.{vis(wshapes("tri", "square", "circle"))}', a="the circle (3rd shape)", slide="Circle the circle.",
         strand="Shape", when="last term"),
    dict(q=f'Circle the group with <b>more</b>.{vis(two_sets(("apple", 2), ("apple", 5), s=40, per=3))}', a="the group of 5 apples",
         slide="Circle the group with more apples.", strand="Compare", when="last term"),
    dict(q=f'Count forwards.{big("6, 7, {B}")}', a="8", slide="Count forwards: 6, 7, ___", strand="Number order", when="last month"),
])

L = dict(
    id="K_Sort_objects", warm_h=30, check_h=46,
    tools=["objects", "shapes2d", "counters"],
    grade="Kindergarten",
    title="Sort objects",
    ican="I can sort things by one rule and say my rule.",
    ccss="K.MD.B.3",
    wrm="WRM Year 1 · Autumn Block 1 · Step 1",
    warm_domains=["Counting", "Shape", "Compare", "Number order"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>blue</b> ball.{vis(prow([("ball", RED), ("ball", BLU), ("ball", YEL)], s=58, gap=22))}', a="the blue ball (middle)",
             slide="Circle the blue ball."),
        dict(q=f'Circle the 2 that are the <b>same</b>.{vis(prow(["apple", ("star", YEL), "apple"], s=58, gap=22))}', a="the 2 apples",
             slide="Circle the 2 that are the same."),
        dict(q=f'Circle the one that is a <b>different</b> color.{vis(prow([("car", BLU), ("car", BLU), ("car", RED), ("car", BLU)], s=52, gap=14))}',
             a="the red car (3rd)", slide="Circle the car that is a different color."),
    ],
    intro=dict(
        vocab=[("sort", "put the same things together"), ("group", "things that are the same"), ("rule", "how we sort: color, shape, size or kind")],
        svg=side(mat([R_, Y_, R_, Y_, R_, Y_, R_], cols_=4, s=46), arrow(), hoops([[R_] * 4, [Y_] * 3], labels=["red", "yellow"], w=200, h=150, s=42), gap=16),
        rule="Pick 1 rule: color, shape, size or kind. Put the things that are the same together.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Circle the rule.", svg=stack(side(mat([Y_, R_, R_, Y_, R_, Y_], cols_=3, s=46), arrow(),
                                                         hoops([[R_] * 3, [Y_] * 3], w=180, h=140, s=40), gap=14),
                                                    rules(["color", "shape"]), gap=24),
             a="color (red cubes and yellow cubes)",
             notes="DO: Sort real cubes into 2 hoops, one cube at a time. SAY: “Red here. Yellow here.” ASK: “What is the same in this hoop?” "
                   "SAY: “I sorted by color.” Circle color. ASK: “Can we sort by shape? No: they are all cubes.”"),
        dict(prompt="Circle another way to sort.", svg=side(hoops([[("apple", RED), ("apple", GRN), ("apple", RED), ("apple", GRN)], [("pear", None)] * 2],
                                                                   labels=["apples", "pears"], w=210, h=160, s=50, per=2),
                                                             rules(["color", "size"], vertical=True), gap=40),
             a="color (red: 2 red apples; green: 2 green apples and 2 pears)",
             notes="SAY: “These are sorted by kind: apples and pears.” ASK: “How else can we sort them?” Move the fruit: red here, green here. "
                   "SAY: “I could also sort by color.” Size does not work: they are all the same size."),
    ],
    wedo=[
        dict(prompt="Circle each group.", svg=clusters([[("car", BLU)] * 3, [("ball", YEL)] * 4], s=58, per=2), a="a ring round the 3 cars, a ring round the 4 balls",
             notes="Partners: A says “cars”, B says “balls”. Draw 1 ring round each group. ASK: “Is every one in this ring the same?”"),
        dict(prompt="Circle the rule.", svg=side(hoops([[("square", YEL), ("square", BLU), ("square", RED)], [("tri", BLU), ("tri", RED), ("tri", YEL)],
                                                         [("rect", RED), ("rect", YEL), ("rect", BLU)]], w=150, h=170, s=44, gap=16, per=2),
                                                   rules(["color", "shape"], vertical=True), gap=36),
             a="shape (squares, triangles, rectangles)",
             notes="ASK: “What is the same in this hoop? The color or the shape?” Point: red, yellow, blue: not the same. Square, square, square: the same."),
        dict(prompt="Draw each shape in its group.",
             svg=stack(prow([("circle", BLU), ("tri", BLU), ("circle", RED), ("circle", BLU), ("tri", BLU), ("circle", BLU), ("circle", RED), ("tri", BLU)], s=46, gap=10),
                       boxes([("circle", BLU), ("tri", BLU), ("circle", RED)], w=170, h=120, gap=18, s=40), gap=20),
             a="3 blue circles, 3 blue triangles, 2 red circles",
             notes="Touch each shape and say its name and color. Partners draw it in the box with the same picture on top. "
                   "ASK: “Why are the red circles not with the blue circles?”"),
        dict(prompt="Circle the rule.", svg=side(hoops([[("btn_round2", RED), ("btn_heart2", BLU), ("btn_square2", GRN)],
                                                          [("btn_round4", BLU), ("btn_heart4", GRN), ("btn_square4", RED)]], w=230, h=230, s=76, per=2),
                                                    rules(["color", "shape", "holes"], cw=160, ch=110, vertical=True), gap=36),
             a="holes (2 holes and 4 holes)",
             notes="Find the sorting rule. ASK: “Is it color? Look: red and blue in one hoop.” “Is it shape?” Then: “Count the holes in each button.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle each group.", svg=clusters([[("apple", RED)] * 3, [("pear", None)] * 4], s=60, per=2),
             a="a ring round the 3 apples, a ring round the 4 pears"),
        dict(stars=1, prompt="Circle the one in the wrong group.", svg=hoops([[("ball", RED), ("ball", RED), ("ball", BLU), ("ball", RED)], [("ball", BLU)] * 3],
                                                                            labels=["red", "blue"], w=200, h=140, s=44, write=True),
             a="the blue ball in the red hoop"),
        dict(stars=1, prompt="Circle the rule.", svg=stack(hoops([[("ball", RED, 1.0), ("ball", BLU, 1.0), ("ball", YEL, 1.0)],
                                                                   [("ball", YEL, 0.5), ("ball", RED, 0.5), ("ball", BLU, 0.5)]], w=220, h=150, s=50),
                                                             rules(["color", "size"]), gap=22),
             a="size (big balls and small balls)"),
        dict(stars=2, prompt="Draw each shape in its group.",
             svg=stack(prow([("tri", SKY), ("circle", SKY), ("tri", SKY), ("circle", SKY), ("circle", SKY)], s=44, gap=12),
                       boxes([("tri", SKY), ("circle", SKY)], w=160, h=110, gap=18, s=38), gap=16),
             a="2 triangles, 3 circles"),
        dict(stars=2, prompt="Circle the rule.", svg=stack(hoops([[("dog", BRN_), ("dog", GRY_), ("dog", YEL)], [("cat", YEL), ("cat", BRN_), ("cat", GRY_)]], w=200, h=140, s=46),
                                                             rules(["color", "kind"]), gap=22),
             a="kind (dogs and cats)"),
        dict(stars=2, prompt="Circle another way to sort.", svg=stack(hoops([[("circle", RED), ("circle", BLU), ("circle", RED)], [("square", BLU), ("square", RED), ("square", BLU)]],
                                                                             labels=["circles", "squares"], w=200, h=140, s=44),
                                                                       rules(["color", "size"]), gap=22),
             a="color (red shapes and blue shapes)"),
        dict(stars=3, prompt="Circle True or False. The shapes are sorted by color.",
             svg=hoops([[("tri", RED), ("square", RED), ("tri", RED)], [("square", BLU), ("tri", BLU), ("square", BLU)]], w=180, h=130, s=42),
             work=TF, a="True (red shapes, blue shapes)"),
        dict(stars=3, prompt="Count each group.", svg=hoops_count([[("leaf", GRN)] * 4, [("leaf", "#f28c28")] * 3], labels=["green", "orange"], w=180, h=150, s=50, per=2),
             a="green 4, orange 3"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the rule.", svg=stack(hoops([[("star", YEL), ("star", RED), ("star", BLU)], [("circle", RED), ("circle", YEL), ("circle", BLU)]],
                                                                    w=220, h=140, s=48), rules(["color", "shape"]), gap=22),
             a="shape (stars and circles)"),
        dict(wide=True, prompt="Circle another way to sort.", svg=stack(hoops([[("apple", RED, 1.0), ("apple", RED, 0.55)], [("apple", GRN, 1.0), ("apple", GRN, 0.55)]],
                                                                               labels=["red", "green"], w=220, h=140, s=56, per=2),
                                                                         rules(["size", "kind"], s=74, cw=230, ch=160,
                                                                               icon_map={"kind": [("apple", RED, 0.6), ("banana", None, 0.7)]}), gap=22),
             a="size (big apples and small apples)"),
    ],
)
# students circle or draw on every picture: mark them as pictures to write into, so they print big
for _k in ("ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _p["svg"] = W(_p["svg"])
L["student_intro"] = "In this lesson we will sort things into groups by one rule, and say how we sorted them."

# ---------- Guide D (Y1 Aut B1 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 1 · Sort objects"
L["guide_url"] = "https://drive.google.com/file/d/1ED7KHi2PGzpDmxrj_ZyEgCYy7eITzYEI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We sort things by one rule (color, shape, size or kind), say the rule, and find another way to sort the same things: “I sorted by ___.”</p>
<div class="dnm"><b>Do not miss:</b> one rule at a time. A group that is part color and part shape is a mixed sort. There is more than one right way to sort the same things.</div>
<h4>Key model</h4><p>Real objects sorted into hoops (or trays) on the table, then the same picture on the sheet; rule cards to choose from.</p>
<h4>Avoid</h4><p>Counting and writing how many: that is the next step. Only 1 light count, at the end.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting, shape, compare, number order.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a color: the blue ball.</li><li>Find 2 that are the same.</li><li>Find the one that is different.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say what is the same about 2 things, sorting will not make sense. Run the instructional assistant pre-teach first: sort small animals by one rule (gray and not gray).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put the same things together</li><li><b>group</b> = things that are the same</li><li><b>rule</b> = how we sort: color, shape, size or kind</li></ul>
<h4>Teacher words</h4><ul><li>“How can we sort these things?”</li><li>“What is the same about this group?”</li><li>“How have these been sorted?”</li><li>“How else could we sort them?”</li></ul>
<h4>Routine</h4><p>See it, touch it, sort it, say the rule. Real objects first, then the picture. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sort cubes by color into 2 hoops; name the rule.</li><li>Fruit sorted by kind; move it to sort by color: “How else?”</li><li>We Do 1, partly worked: what is the same in each hoop is written; students circle the rule.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks there is only 1 way:</b> re-sort the same fruit: “Sort again, a different way.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Find the sorting rule: A sorts a handful of buttons or cubes by a secret rule. B says “You sorted by ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Mixes 2 rules:</b> “Pick 1 rule. Sort by color only.” Point to the hoop.</li><li><b>Cannot name the rule:</b> forced choice: “By color or by shape?” then chorus the stem.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep real objects and 2 hoops on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: sort by 1 rule and name the rule. Leave “another way”, true or false and the count until a single sort is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Stars and circles: shape. Shows: names the rule.</li><li>Apples sorted by color, another way: size. Shows: the same things sort more than one way.</li></ul>
<h4>Show call</h4><p>Show classroom objects sorted 1 way. “How have I sorted these? Now sort them a different way.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I sorted by ___.” “These belong together because they are the same ___.” “Another way to sort is by ___.”</p><h4>Support</h4><p>Real objects (cubes, buttons, fruit, toy animals), 2 or 3 hoops or trays, rule cards with pictures.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: touch and count each star; trace each shape with a finger; line up the apples one to one; count forwards on a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the blue ball.", steps=["Say each color: red, blue, yellow.", "Find blue.", "Circle the blue ball."],
        tools=[OB(("ball", 1, "red"), ("ball", 1, "blue"), ("ball", 1, "yellow"))],
        point="Name colors: color is a rule we sort by.", say="“What color is it?”", ell="Point and chorus the 3 colors.",
        tier2="Hold up real red, blue and yellow balls or cubes.", watch="Circling a ball of another color. Response: “Say its color. Is it blue?”",
        stuck="Gate: run the point-and-name color game before the lesson."),
    _gd(intro="In this problem we find 2 that are the same.", steps=["Say each name: apple, star, apple.", "Find the 2 apples.", "Circle them."],
        point="Same means it matches in one way.", say="“Which 2 are the same? How do you know?”", ell="Frame: “The apples are the same.”",
        tier2="Give 2 real apples and a star: put the same ones together.", watch="Circling the star and an apple. Response: “Say the names. Are they the same?”"),
    _gd(intro="In this problem we find the car that is a different color.", steps=["Look at each car.", "3 are blue.", "1 is red: it is different.", "Circle the red car."],
        tools=[OB(("car", 3, "blue"), ("car", 1, "red"))],
        point="Different means not the same: here the color is different, the kind is the same.", say="“What is different about this car?”",
        ell="Teach “same” and “different” with 2 gestures.", tier2="Line up 3 blue cubes and 1 red cube.", watch="Saying “they are all cars, so none”. Response: “Look at the color.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: sort, group and rule.",
                       point="We sort by 1 rule. Things in a group are the same in that 1 way.",
                       ell="Pre-teach 3 words: sort, group, rule. Act them out with real cubes and 2 hoops.",
                       student="“I sorted by ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects first: start with a 2-way sort (red and not red), then the picture.",
                       watch="Mixing 2 rules. Response: “Pick 1 rule. Is every one in this hoop the same color?”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we sort cubes by color.", steps=["Look at the mixed cubes.", "Put red with red, yellow with yellow.", "Say: I sorted by color.", "Circle color."],
        tools=[OB(("cube", 4, "red"), ("cube", 3, "yellow"))],
        point="One rule: color. Every cube in a hoop is the same color.", say="“What is the same in this hoop?”", student="“I sorted by color.”",
        ell="Name the colors first: red, yellow.", tier2="Sort real cubes into 2 hoops, one at a time.", watch="Circling shape. Response: “Are the shapes different? They are all cubes.”"),
    _gd(intro="In this problem we find another way to sort the fruit.", steps=["Say the rule now: apples and pears.", "Look at the colors.", "Red here, green here.", "Circle color."],
        tools=[OB(("apple", 2, "red"), ("apple", 2, "green"))],
        point="The same things can be sorted more than one way: by kind, then by color.", say="“How else can we sort them?”",
        student="“I could also sort by color.”", ell="Frame: “Another way to sort is by ___.”", tier2="Re-sort real fruit or fruit pictures in front of them.",
        watch="Circling size. Response: “Are some big and some small? No. Look at the colors.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we circle each group.", steps=["Say each name: car or ball.", "Draw a ring round the cars.", "Draw a ring round the balls."],
        tools=[OB(("car", 3, "blue"), ("ball", 4, "yellow"))],
        point="A group is things that are the same. One ring, one group.", say="“Is every one in this ring the same?”", student="“These are cars. These are balls.”",
        ell="Name the 2 kinds first: car, ball.", tier2="Put a counter on each car first, then ring them.", watch="One big ring round all. Response: “Make 2 groups: cars and balls.”"),
    _gd(intro="In this problem we find the rule for the shapes.", steps=["Look at 1 hoop.", "Are the colors the same? No.", "Are the shapes the same? Yes.", "Circle shape."],
        tools=[SH("square", "triangle", "rectangle")],
        point="Find what is the same in every hoop.", say="“What is the same in this hoop: the color or the shape?”", student="“They are sorted by shape.”",
        ell="Name the shapes: square, triangle, rectangle.", tier2="Forced choice: “Color or shape?”", watch="Circling color. Response: “Red, yellow, blue: are they the same color?”"),
    _gd(intro="In this problem we draw each shape in its group.", steps=["Touch a shape. Say its color and shape.", "Find the box with the same picture.", "Draw it there.", "Do the next shape."],
        tools=[SH("circle", "triangle")],
        point="3 groups: blue circles, blue triangles, red circles. Color and shape both match the box.", say="“Why is the red circle not with the blue circles?”",
        student="“This is a blue circle. It goes here.”", ell="Frame: “It is a ___ ___.” (color, shape)", tier2="Give cut-out shapes to place before drawing.",
        watch="Putting red circles with blue circles. Response: “Look at the box picture. Same color?”"),
    _gd(intro="In this problem we find a secret rule.", steps=["Is it color? No: 2 colors in 1 hoop.", "Is it shape? No.", "Look at the holes: 2 and 4.", "Circle holes."],
        tools=[OB(("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "red"))],
        point="A rule can be hidden: check each rule, one at a time.", say="“Is it color? Is it shape? What is the same?”", student="“They are sorted by holes.”",
        ell="Pre-teach “holes”: point to the holes in a real button.", tier2="Give real buttons with 2 and 4 holes to sort.", watch="Guessing color. Response: “Is every button in this hoop the same color?”",
        reveals="Finds a rule they were not told."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we circle each group of fruit.", steps=["Say each name: apple or pear.", "Ring the apples.", "Ring the pears."],
        tools=[OB(("apple", 3, "red"), ("cube", 4, "green"))],
        point="★ One ring for each group.", tell="“Same kind in 1 ring.”", ell="Name apple and pear with the picture.", tier2="Cover the pears; ring the apples first.",
        watch="Ringing 1 apple with the pears. Response: “Is it a pear?”"),
    _gd(intro="In this problem we find the ball in the wrong hoop.", steps=["Read the hoop: red.", "Look at each ball.", "Find the blue ball.", "Circle it."],
        tools=[OB(("ball", 3, "red"), ("ball", 4, "blue"))],
        point="★ Check a sort: every ball in the red hoop is red.", tell="“Is every ball the same color as the hoop name?”", ell="Frame: “The blue ball is in the wrong group.”",
        tier2="Say the color of each ball aloud.", watch="Circling a ball in the blue hoop. Response: “Look at the red hoop.”"),
    _gd(intro="In this problem we find the rule for the balls.", steps=["Is it color? No: 3 colors.", "Big here, small here.", "Circle size."],
        tools=[BIGSMALL],
        point="★ Size is a rule: big and small.", tell="“Look at the colors. Then look at the size.”", ell="Gesture: big arms for big, small fingers for small.",
        tier2="Give 3 big and 3 small real balls or cubes.", watch="Circling color. Response: “Is this hoop all 1 color?”"),
    _gd(intro="In this problem we draw each shape in its group.", steps=["Touch a shape. Say its name.", "Find the box with the same shape.", "Draw it there.", "Do the next shape."],
        tools=[SH("triangle", "circle")],
        point="★★ Sort by shape: triangles and circles.", tell="“Draw each shape in the box with the same shape.”", ell="Frame: “It is a triangle. It goes here.”",
        tier2="Cross off each shape when it is drawn.", watch="Drawing every shape in 1 box. Response: “Is a circle the same as a triangle?”"),
    _gd(intro="In this problem we find the rule for the animals.", steps=["Say the names: dogs, cats.", "Each hoop has 1 kind.", "Circle kind."],
        tools=[{"k": "sorter", "items": ["dog", "dog", "dog", "cat", "cat", "cat"], "groups": ["dogs", "cats"]}],
        point="★★ Kind is a rule: dogs and cats.", tell="“What is the same in this hoop?”", ell="Frame: “They are sorted by kind.”",
        tier2="Forced choice: “Color or kind?”", watch="Circling color. Response: “What animal is in this hoop?”"),
    _gd(intro="In this problem we find another way to sort the shapes.", steps=["Now: circles and squares.", "Look at the colors: red and blue.", "Circle color."],
        tools=[SH("circle", "square")],
        point="★★ The same shapes can be sorted by shape or by color.", tell="“How else could we sort them?”", ell="Frame: “Another way to sort is by color.”",
        tier2="Re-sort cut-out shapes by color in front of them.", watch="Circling size. Response: “Are some big and some small?”",
        reveals="Sees more than 1 way to sort. Skip if overloaded."),
    _gd(intro="In this problem we check a sort.", steps=["Look at the first hoop: all red.", "Look at the second hoop: all blue.", "Circle True."],
        tools=[SH("triangle", "square")],
        point="★★★ Check the rule in every hoop.", tell="“Is every shape in each hoop the same color?”", ell="Frame: “True: they are sorted by color.”",
        tier2="Say the color of each shape.", watch="Circling False because the shapes are mixed. Response: “The rule is color. Look at the colors.”",
        reveals="Checks a rule against the groups. Skip if overloaded."),
    _gd(intro="In this problem we count each group.", steps=["Count the green leaves: 4.", "Count the orange leaves: 3.", "Write 4 and 3."],
        tools=[OB(("leaf", 4, "green"), ("leaf", 3, "orange"))],
        point="★★★ After sorting, we can count each group (next step).", tell="“Touch each leaf once.”", ell="Frame: “There are 4 green leaves.”",
        tier2="Put a counter on each leaf.", watch="Counting all 7 for 1 group. Response: “Count only the green leaves.”",
        reveals="Ready for the next step: count objects. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we name the rule.", steps=["Is it color? No: 3 colors.", "Stars here, circles here.", "Circle shape."],
        tools=[OB(("star", 1, "yellow"), ("star", 1, "red"), ("star", 1, "blue")), SH("circle", "circle", "circle")], point="Sorts by 1 rule and names it.", reveals="Circles shape: names the rule.", ell="Read the prompt aloud.",
        tier2="Allow pointing first.", watch="Circling color. Note it: more color or shape sorts tomorrow."),
    _gd(intro="In this problem we find another way to sort the apples.", steps=["Now: red and green.", "Look at the size: big and small.", "Circle size."],
        tools=[OB(("apple", 2, "red"), ("apple", 2, "green"))], point="The same things sort more than 1 way.", reveals="Circles size: sees another rule.",
        ell="Read the prompt aloud.", tier2="Give big and small real apples or balls.", watch="Circling kind (all apples). Note it; re-sort real objects tomorrow."),
]): p["guide"] = g

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


add_support(L, {
    "prereq": [
        S(["Put a red, a blue and a yellow cube on the table.", "Say each color. Hold up blue."], ["Draw 3 circles. Color them red, blue, yellow.", "Ring the blue one."],
          "“Color is a way to tell things apart.”", [OB(("ball", 1, "red"), ("ball", 1, "blue"), ("ball", 1, "yellow"))]),
        S(["Put 2 real apples and 1 star on the table.", "Put the 2 that match together."], ["Draw an apple, a star, an apple.", "Join the 2 that match with a line."], "“Same means they match: apple and apple.”",
          [OB(("apple", 2, "red"), ("star", 1, "yellow"))]),
        S(["Line up 3 blue cubes and 1 red cube.", "Point to each. Pick out the one that does not match."], ["Draw 4 cars. Color 3 blue and 1 red.", "Ring the red one."],
          "“All are cars. The color of 1 is different.”", [OB(("car", 3, "blue"), ("car", 1, "red"))]),
    ],
    "ido": [
        S(["Mix 4 red and 3 yellow cubes.", "Pick up 1 cube at a time. Red hoop or yellow hoop?", "Say: I sorted by color."], ["Draw 2 rings: red and yellow.", "Draw each cube in the ring of its color."],
          "“Every cube in this hoop is red. Our rule is color.”", [OB(("cube", 4, "red"), ("cube", 3, "yellow"))]),
        S(["Put 2 red apples, 2 green apples and 2 green pears in 2 hoops: apples, pears.", "Move them: red here, green here."], ["Draw 2 new rings: red and green.", "Draw each fruit in the ring of its color."],
          "“The same fruit, sorted a new way: by color.”", [OB(("apple", 2, "red"), ("apple", 2, "green"), ("cube", 2, "green"))]),
    ],
    "wedo": [
        S(["Put 3 toy cars and 4 balls, mixed.", "Make 2 groups: cars and balls."], ["Draw a ring round the cars.", "Draw a ring round the balls."], "“One ring for each group. Same kind inside.”",
          [OB(("car", 3, "blue"), ("ball", 4, "yellow"))]),
        S(["Copy the 3 hoops with shape tiles.", "Check the colors: mixed. Check the shapes: the same."], ["Draw the hoops.", "Write the shape name under each hoop."], "“Each hoop has 1 shape. The rule is shape.”",
          [SH("square", "square", "square", "triangle", "triangle", "triangle", "rectangle", "rectangle", "rectangle")]),
        S(["Use cut-out blue circles, blue triangles and red circles.", "Put each one on the box with the same picture."], ["Draw each shape in its box.", "Check the color and the shape."],
          "“Same color and same shape go together.”", [SH("circle", "triangle", "circle", "circle", "triangle", "circle", "circle", "triangle")]),
        S(["Give real buttons with 2 and 4 holes.", "Count the holes in each. Sort: 2 holes, 4 holes."], ["Draw each button.", "Write the number of holes on it."], "“The colors and shapes are mixed. The holes are the same.”",
          [OB(("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "red"))]),
    ],
    "youdo": [
        S(["Put 3 apples and 4 pears (or cubes), mixed.", "Make 2 groups: apples and pears."], ["Draw a ring round the apples.", "Draw a ring round the pears."], "“Same kind in 1 ring.”",
          [OB(("apple", 3, "red"), ("cube", 4, "green"))]),
        S(["Copy the red hoop with balls or cubes.", "Say each color. Take out the blue one."], ["Draw the red hoop.", "Color each ball. Ring the one that is not red."], "“Every ball in the red hoop must be red.”",
          [OB(("ball", 3, "red"), ("ball", 4, "blue"))]),
        S(["Put 3 big and 3 small balls in 2 hoops.", "Colors are mixed. Big here, small here."], ["Draw the balls.", "Write B on the big ones and S on the small ones."], "“The rule is size: big and small.”",
          [BIGSMALL]),
        S(["Use cut-out triangles and circles.", "Put each one on the box with the same shape."], ["Draw 2 triangles and 3 circles in their boxes.", "Cross off each one when drawn."], "“Triangles together, circles together.”",
          [SH("triangle", "circle", "triangle", "circle", "circle")]),
        S(["Put toy dogs and cats (or picture cards) in 2 hoops.", "Name each animal. Each hoop has 1 kind."], ["Draw the hoops.", "Write D on each dog and C on each cat."], "“The rule is kind: dogs and cats.”",
          [{"k": "sorter", "items": ["dog", "dog", "dog", "cat", "cat", "cat"], "groups": ["dogs", "cats"]}]),
        S(["Put red and blue circles and squares in 2 hoops: circles, squares.", "Move them: red here, blue here."], ["Draw 2 new rings: red and blue.", "Draw each shape in the ring of its color."],
          "“The same shapes, sorted a new way: by color.”", [SH("circle", "circle", "circle", "square", "square", "square")]),
        S(["Copy the 2 hoops with shape tiles.", "Check each hoop: all red, all blue."], ["Draw the hoops.", "Color each shape. Is each hoop 1 color?"], "“Shapes are mixed, colors match: sorted by color. True.”",
          [SH("triangle", "square", "triangle", "square", "triangle", "square")]),
        S(["Put 4 green and 3 orange leaves (or cubes) in 2 hoops.", "Move each one as you count: 4, then 3."], ["Draw the leaves.", "Tick each one as you count."], "“Count one group at a time: 4 green, 3 orange.”",
          [OB(("leaf", 4, "green"), ("leaf", 3, "orange"))]),
    ],
    "exit": [
        S(["Put 3 stars and 3 circles of mixed colors in 2 hoops.", "Colors are mixed. Shapes match."], ["Draw the hoops.", "Write the shape under each hoop."], "“Stars here, circles here: sorted by shape.”",
          [OB(("star", 1, "yellow"), ("star", 1, "red"), ("star", 1, "blue")), SH("circle", "circle", "circle")]),
        S(["Put 2 big and 2 small apples (or balls) in 2 hoops: red, green.", "Move them: big here, small here."], ["Draw 2 new rings: big and small.", "Draw each apple in its ring."],
          "“The same apples, sorted a new way: by size.”", [{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"},
                                                                                       {"kind": "apple", "n": 1, "color": "red", "size": "small"}, {"kind": "apple", "n": 1, "color": "green", "size": "small"}]}]),
    ],
})

NT = lambda a, b, **k: {"k": "numbertrack", "from": a, "to": b, **k}
L["warm4_guides"] = [
    _gd(intro="In this box we count stars.", steps=["Touch each star.", "Say one number for each star.", "Write 4."],
        point="The last number we say tells how many: 4.", ell="Frame: “There are 4 stars.”", tier2="Put a counter on each star.",
        watch="Counting a star twice. Response: “Touch each star once.”", tools=[OB(("star", 4, "yellow"))],
        support=S(["Put 4 counters in a line.", "Move each one as you count: 1, 2, 3, 4."], ["Draw 4 dots.", "Tick each dot as you count."], "“The last number tells how many.”", [OB(("star", 4, "yellow"))])),
    _gd(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”", tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"], "hideNames": True}],
        support=S(["Hold a triangle, a square and a circle tile.", "Run a finger round each. Feel for corners."], ["Draw the 3 shapes.", "Dot the corners. The circle has none."],
                  "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the group with more.", steps=["Count each group: 2 and 5.", "5 is more than 2.", "Circle the 5 apples."],
        point="More means a bigger number of things: 5 is more than 2.", ell="Frame: “5 apples is more.”", tier2="Line up the apples one to one.",
        watch="Circling the 2 apples. Response: “Which group has more apples?”", tools=[{"k": "compare", "a": 2, "b": 5}, OB(("apple", 2, "red"), ("apple", 5, "green"))],
        support=S(["Make a line of 2 counters and a line of 5.", "Match them one to one. 3 are left over."], ["Draw 2 dots above 5 dots.", "Join pairs. Ring the longer row."],
                  "“The group with some left over has more.”", [OB(("apple", 2, "red"), ("apple", 5, "green")), {"k": "compare", "a": 2, "b": 5}])),
    _gd(intro="In this box we count forwards from 6.", steps=["Say 6, 7.", "Say the next number: 8.", "Write 8."],
        point="Counting forwards, each number is 1 more.", ell="Frame: “6, 7, 8.”", tier2="Point along a number track.",
        watch="Writing 5. Response: “Forwards is 1 more.”", tools=[NT(5, 10, hide=[8], marker=7)],
        support=S(["Build towers of 6 and 7 cubes.", "Build the next: 1 more. Count: 8."], ["Draw the track 6, 7, ___.", "Hop on 1 box: 8."], "“1 more than 7 is 8.”", [NT(5, 10, hide=[8], marker=7)])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Sorting by one rule (kind, colour, shape, size, holes) and saying the rule: the picture counters with the problem's
# things and the sorting hoops (the lesson's activity) first; the sorter with the hoops labelled by the rule second;
# for "another way to sort" the same things in a 2 by 2 Carroll grid (planned venn: kind one way, colour the other) so
# both rules are seen at once; shape sorts use the 2D shapes tool.
from lessons import set_best, set_support_tools  # noqa: E402
OB = lambda *g: {"k": "objects", "items": [dict({"kind": k, "n": n}, **({"color": c} if c else {}), **({"size": s} if s else {})) for k, n, c, s in [(x + (None,) * (4 - len(x))) for x in g]]}
SO = lambda items, groups: {"k": "sorter", "items": items, "groups": groups}
S2 = lambda *s: {"k": "shapes2d", "shapes": list(s)}
CAR = lambda rules, items: {"k": "venn", "rules": rules, "items": items, "type": "carroll"}
BALLS = OB(("ball", 1, "red"), ("ball", 1, "blue"), ("ball", 1, "yellow"), ("ball", 1, "yellow", "small"), ("ball", 1, "red", "small"), ("ball", 1, "blue", "small"))
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 4, "kind": "star", "layout": "line"}, OB(("star", 4, "yellow")), {"k": "dotcards", "n": 4, "layout": "dice"}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "matchline", "a": 2, "b": 5, "kind_a": "apple", "kind_b": "apple", "spread": "even"}, OB(("apple", 2, "red"), ("apple", 5, "green")), {"k": "compare", "a": 2, "b": 5}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [8], "marker": 7}, {"k": "cube", "towers": [6, 7, 8]}, {"k": "numcards", "from": 5, "to": 10, "hide": [8]}],
    ],
    "prereq": [
        [OB(("ball", 1, "red"), ("ball", 1, "blue"), ("ball", 1, "yellow")), SO(["red ball", "blue ball", "yellow ball"], ["blue", "not blue"])],
        [OB(("apple", 2, "red"), ("star", 1, "yellow")), SO(["apple", "star", "apple"], ["the same", "different"])],
        [OB(("car", 3, "blue"), ("car", 1, "red")), SO(["blue car", "blue car", "red car", "blue car"], ["blue", "red"])],
    ],
    "ido": [
        [OB(("cube", 4, "red"), ("cube", 3, "yellow")), SO(["red", "red", "yellow", "red", "yellow", "red", "yellow"], ["red", "yellow"]), {"k": "cube", "towers": [4, 3]}],
        [OB(("apple", 2, "red"), ("apple", 2, "green"), ("cube", 2, "green")), SO(["red apple", "red apple", "green apple", "green apple", "green pear", "green pear"], ["red", "green"]),
         CAR(["apple", "red"], ["red apple", "red apple", "green apple", "green apple", "green pear", "green pear"])],
    ],
    "wedo": [
        [OB(("car", 3, "blue"), ("ball", 4, "yellow")), SO(["car", "ball", "car", "ball", "ball", "car", "ball"], ["cars", "balls"])],
        [S2("square", "square", "square", "triangle", "triangle", "triangle", "rectangle", "rectangle", "rectangle"), SO(["red square", "blue square", "green square", "red triangle", "blue triangle", "green triangle", "red rectangle", "blue rectangle", "green rectangle"], ["squares", "triangles", "rectangles"])],
        [SO(["blue circle", "blue circle", "blue circle", "blue triangle", "blue triangle", "blue triangle", "red circle", "red circle"], ["blue circles", "blue triangles", "red circles"]), S2("circle", "triangle", "circle", "circle", "triangle", "circle", "circle", "triangle"),
         CAR(["circle", "blue"], ["blue circle", "blue triangle", "red circle"])],
        [SO(["2 holes", "4 holes", "2 holes", "4 holes", "2 holes", "4 holes"], ["2 holes", "4 holes"]), OB(("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "red"))],
    ],
    "youdo": [
        [OB(("apple", 3, "red"), ("cube", 4, "green")), SO(["apple", "pear", "apple", "pear", "pear", "apple", "pear"], ["apples", "pears"])],
        [OB(("ball", 3, "red"), ("ball", 4, "blue")), SO(["red", "red", "blue", "red"], ["red", "not red"])],
        [BALLS, SO(["big red", "big blue", "big yellow", "small yellow", "small red", "small blue"], ["big", "small"]), CAR(["big", "red"], ["big red", "big blue", "big yellow", "small yellow", "small red", "small blue"])],
        [SO(["triangle", "circle", "triangle", "circle", "circle"], ["triangles", "circles"]), S2("triangle", "circle", "triangle", "circle", "circle")],
        [SO(["dog", "dog", "dog", "cat", "cat", "cat"], ["dogs", "cats"])],
        [S2("circle", "circle", "circle", "square", "square", "square"), SO(["red circle", "blue circle", "red circle", "blue square", "red square", "blue square"], ["red", "blue"]),
         CAR(["circle", "red"], ["red circle", "blue circle", "red circle", "blue square", "red square", "blue square"])],
        [SO(["red triangle", "red square", "red triangle", "blue square", "blue triangle", "blue square"], ["red", "blue"]), S2("triangle", "square", "triangle", "square", "triangle", "square")],
        [OB(("leaf", 4, "green"), ("leaf", 3, "orange")), {"k": "countmat", "n": 7, "kind": "leaf", "layout": "scatter"}, {"k": "tally", "cats": ["green", "orange"], "counts": [4, 3], "hide": True}],
    ],
    "exit": [
        [OB(("star", 1, "yellow"), ("star", 1, "red"), ("star", 1, "blue")), SO(["yellow star", "red star", "blue star", "red circle", "blue circle", "yellow circle"], ["stars", "circles"]), S2("circle", "circle", "circle")],
        [OB(("apple", 1, "red"), ("apple", 1, "green"), ("apple", 1, "red", "small"), ("apple", 1, "green", "small")), SO(["big red", "big green", "small red", "small green"], ["big", "small"]),
         CAR(["big", "red"], ["big red", "big green", "small red", "small green"])],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 4, "rows": 4}, OB(("star", 4, "yellow"))),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"]}),
        ({"k": "cube", "towers": [2, 5]}, {"k": "matchline", "a": 2, "b": 5, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
        ({"k": "cube", "towers": [6, 7]}, {"k": "numbertrack", "from": 6, "to": 8, "hide": [8]}),
    ],
    "prereq": [(OB(("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "yellow")), OB(("ball", 1, "red"), ("ball", 1, "blue"), ("ball", 1, "yellow"))),
               (OB(("apple", 2, "red"), ("star", 1, "yellow")), OB(("apple", 2, "red"), ("star", 1, "yellow"))),
               (OB(("cube", 3, "blue"), ("cube", 1, "red")), OB(("car", 3, "blue"), ("car", 1, "red")))],
    "ido": [(OB(("cube", 4, "red"), ("cube", 3, "yellow")), SO(["red", "red", "yellow", "red", "yellow", "red", "yellow"], ["red", "yellow"])),
            (OB(("apple", 2, "red"), ("apple", 2, "green"), ("cube", 2, "green")), SO(["red apple", "red apple", "green apple", "green apple", "green pear", "green pear"], ["red", "green"]))],
    "wedo": [(OB(("car", 3, "blue"), ("ball", 4, "yellow")), SO(["car", "ball", "car", "ball", "ball", "car", "ball"], ["cars", "balls"])),
             ({"k": "patternblocks", "pieces": ["square", "triangle"]}, S2("square", "triangle", "rectangle")),
             ({"k": "patternblocks", "pieces": ["triangle"]}, S2("circle", "triangle", "circle", "circle", "triangle", "circle", "circle", "triangle")),
             (SO(["2 holes", "4 holes", "2 holes", "4 holes", "2 holes", "4 holes"], ["2 holes", "4 holes"]), OB(("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "blue"), ("cube", 1, "green"), ("cube", 1, "red")))],
    "youdo": [(OB(("apple", 3, "red"), ("cube", 4, "green")), OB(("apple", 3, "red"), ("cube", 4, "green"))), (OB(("ball", 3, "red"), ("ball", 4, "blue")), SO(["red", "red", "blue", "red"], ["red", "not red"])),
              (BALLS, SO(["big red", "big blue", "big yellow", "small yellow", "small red", "small blue"], ["big", "small"])),
              ({"k": "patternblocks", "pieces": ["triangle"]}, S2("triangle", "circle", "triangle", "circle", "circle")),
              (SO(["dog", "dog", "dog", "cat", "cat", "cat"], ["dogs", "cats"]), SO(["dog", "dog", "dog", "cat", "cat", "cat"], ["dogs", "cats"])),
              (SO(["red circle", "blue circle", "red circle", "blue square", "red square", "blue square"], ["red", "blue"]), S2("circle", "circle", "circle", "square", "square", "square")),
              (SO(["red triangle", "red square", "red triangle", "blue square", "blue triangle", "blue square"], ["red", "blue"]), S2("triangle", "square", "triangle", "square", "triangle", "square")),
              (OB(("leaf", 4, "green"), ("leaf", 3, "orange")), {"k": "countmat", "n": 7, "kind": "leaf", "layout": "scatter"})],
    "exit": [(SO(["yellow star", "red star", "blue star", "red circle", "blue circle", "yellow circle"], ["stars", "circles"]), [OB(("star", 1, "yellow"), ("star", 1, "red"), ("star", 1, "blue")), S2("circle", "circle", "circle")]),
             (OB(("apple", 1, "red"), ("apple", 1, "green"), ("apple", 1, "red", "small"), ("apple", 1, "green", "small")), SO(["big red", "big green", "small red", "small green"], ["big", "small"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'star', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the circle.', at=3, correct_when='Points to the circle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the group with more.', correct_when='Points to the group of 5 apples', tool={'k': 'matchline', 'a': 2, 'b': 5, 'kind_a': 'apple', 'kind_b': 'apple', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [8], 'marker': 7}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the blue ball.', at='middle', correct_when='Points to the blue ball (middle)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the 2 that are the same.', correct_when='Points to the 2 apples', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 2, 'color': 'red'}, {'kind': 'star', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the one that is a different color.', at=3, correct_when='Points to the red car (3rd)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 3, 'color': 'blue'}, {'kind': 'car', 'n': 1, 'color': 'red'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the rule.', correct_when='Points to color (red cubes and yellow cubes)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 4, 'color': 'red'}, {'kind': 'cube', 'n': 3, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to another way to sort.', correct_when='Points to color (red: 2 red apples; green: 2 green apples and 2 pears)', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 2, 'color': 'red'}, {'kind': 'apple', 'n': 2, 'color': 'green'}, {'kind': 'cube', 'n': 2, 'color': 'green'}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to each group.', correct_when='Points to a ring round the 3 cars, a ring round the 4 balls', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 3, 'color': 'blue'}, {'kind': 'ball', 'n': 4, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the rule.', correct_when='Points to shape (squares, triangles, rectangles)', tool={'k': 'shapes2d', 'shapes': ['square', 'square', 'square', 'triangle', 'triangle', 'triangle', 'rectangle', 'rectangle', 'rectangle']}),
        dict(mode='build', prompt='Use the sorting hoops to show each shape in its group.', correct_when='Builds it: 3 blue circles, 3 blue triangles, 2 red circles', tool={'k': 'sorter', 'items': ['blue circle', 'blue circle', 'blue circle', 'blue triangle', 'blue triangle', 'blue triangle', 'red circle', 'red circle'], 'groups': ['blue circles', 'blue triangles', 'red circles']}),
        dict(mode='point', prompt='Point to the rule.', correct_when='Points to holes (2 holes and 4 holes)', tool={'k': 'sorter', 'items': ['2 holes', '4 holes', '2 holes', '4 holes', '2 holes', '4 holes'], 'groups': ['2 holes', '4 holes']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to each group.', correct_when='Points to a ring round the 3 apples, a ring round the 4 pears', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'cube', 'n': 4, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the one in the wrong group.', correct_when='Points to the blue ball in the red hoop', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 3, 'color': 'red'}, {'kind': 'ball', 'n': 4, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the rule.', correct_when='Points to size (big balls and small balls)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'ball', 'n': 1, 'color': 'yellow', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'blue', 'size': 'small'}]}),
        dict(mode='build', prompt='Use the sorting hoops to show each shape in its group.', correct_when='Builds it: 2 triangles, 3 circles', tool={'k': 'sorter', 'items': ['triangle', 'circle', 'triangle', 'circle', 'circle'], 'groups': ['triangles', 'circles']}),
        dict(mode='point', prompt='Point to the rule.', correct_when='Points to kind (dogs and cats)', tool={'k': 'sorter', 'items': ['dog', 'dog', 'dog', 'cat', 'cat', 'cat'], 'groups': ['dogs', 'cats']}),
        dict(mode='point', prompt='Point to another way to sort.', correct_when='Points to color (red shapes and blue shapes)', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle', 'square', 'square', 'square']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True (red shapes, blue shapes)', tool={'k': 'sorter', 'items': ['red triangle', 'red square', 'red triangle', 'blue square', 'blue triangle', 'blue square'], 'groups': ['red', 'blue']}),
        dict(mode='say', prompt='Count out loud.', frame='green 4, orange ___', correct_when='Says it (or points while the adult says it): green 4, orange 3', tool={'k': 'objects', 'items': [{'kind': 'leaf', 'n': 4, 'color': 'green'}, {'kind': 'leaf', 'n': 3, 'color': 'orange'}]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the rule.', correct_when='Points to shape (stars and circles)', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 1, 'color': 'yellow'}, {'kind': 'star', 'n': 1, 'color': 'red'}, {'kind': 'star', 'n': 1, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to another way to sort.', correct_when='Points to size (big apples and small apples)', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'green'}, {'kind': 'apple', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'apple', 'n': 1, 'color': 'green', 'size': 'small'}]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_SH6 = ["red circle", "blue circle", "yellow circle", "blue triangle", "yellow triangle", "red triangle"]
# decision 7: a partly worked We Do 1 (the I Do 1 type): what is the same in each hoop is written; students circle the rule
add_problem(L, "wedo", dict(prompt="Circle the rule.", svg=W(stack(hoops([[("circle", RED), ("circle", BLU), ("circle", YEL)], [("tri", BLU), ("tri", YEL), ("tri", RED)]], w=200, h=140, s=44),
                                                                   rules(["color", "shape"]), gap=22)),
                            work='<p class="frame">This hoop: all circles. This hoop: all triangles.</p>', a="shape (circles and triangles)",
                            notes="Partly worked: what is the same in each hoop is written. Students circle the rule: shape."),
            dict(intro="In this problem we finish the last step.", point="Each hoop has 1 shape: circles, triangles. The colors are mixed. The rule is shape.",
                 steps=["Read the line: all circles, all triangles.", "Are the colors the same? No: red, blue, yellow.", "Students circle shape."],
                 say="“What is the same in this hoop? The line tells us. Circle the rule.”", student="“I sorted by shape.”",
                 ell="Name the shapes first: circle, triangle.", tier2="Sort real circle and triangle tiles into 2 hoops.", watch="Circling color. Response: “Red, blue, yellow: is the color the same?”",
                 stuck="Reteach the prerequisite: same and different. Hold up 2 circles of different colors: “Same shape? Same color?”", tools=[S2("circle", "circle", "circle", "triangle", "triangle", "triangle")]),
            S(["Put red, blue and yellow circles and triangles in 2 hoops: circles, triangles.", "Check the colors: mixed. Check the shapes: the same."], ["Draw the hoops.", "Write the shape under each hoop."],
              "“Each hoop has 1 shape. The rule is shape.”", [S2("circle", "circle", "circle", "triangle", "triangle", "triangle")]),
            best=[S2("circle", "circle", "circle", "triangle", "triangle", "triangle"), SO(_SH6, ["circles", "triangles"])],
            tools=({"k": "patternblocks", "pieces": ["triangle"]}, S2("circle", "triangle")),
            nopencil=dict(mode='point', prompt='Point to the rule.', correct_when='Points to shape (circles and triangles)', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle', 'triangle', 'triangle', 'triangle']}),
            at=0)
# decision 7: 3 ★ problems of one type in a row (circle the rule: the I Do 1 type): size (balls), kind (dogs and cats, now ★) and a new color (cars).
move(L, "youdo", 2, 0)          # size: big balls and small balls
move(L, "youdo", 4, 1)          # kind: dogs and cats
set_stars(L["youdo"][1], 1)
add_problem(L, "youdo", dict(stars=1, prompt="Circle the rule.", svg=W(stack(hoops([[("car", RED)] * 3, [("car", BLU)] * 3], w=200, h=140, s=46), rules(["color", "kind"]), gap=22)),
                             a="color (red cars and blue cars)"),
            dict(intro="In this problem we find the rule for the cars.", steps=["Say the names: all cars.", "Red here, blue here.", "Circle color."],
                 point="★ Color is a rule: red and blue.", tell="“What is the same in this hoop?”", ell="Frame: “They are sorted by color.”",
                 tier2="Forced choice: “Color or kind?”", watch="Circling kind. Response: “They are all cars. What is different?”",
                 stuck="Reteach the prerequisite: name colors. Point to each car and say its color.", tools=[OB(("car", 3, "red"), ("car", 3, "blue"))]),
            S(["Put 3 red and 3 blue toy cars (or cubes) in 2 hoops.", "All are cars. Red here, blue here."], ["Draw the hoops.", "Color each car. Write the color under each hoop."],
              "“The rule is color: red and blue.”", [OB(("car", 3, "red"), ("car", 3, "blue"))]),
            best=[OB(("car", 3, "red"), ("car", 3, "blue")), SO(["red car", "red car", "red car", "blue car", "blue car", "blue car"], ["red", "blue"])],
            tools=(OB(("cube", 3, "red"), ("cube", 3, "blue")), SO(["red", "red", "red", "blue", "blue", "blue"], ["red", "blue"])),
            nopencil=dict(mode='point', prompt='Point to the rule.', correct_when='Points to color (red cars and blue cars)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 3, 'color': 'red'}, {'kind': 'car', 'n': 3, 'color': 'blue'}]}),
            at=2)
_S = "Reteach the prerequisite: same and different. Hold up 2 things: “Same color? Same shape? Same kind?”"
_C = "Reteach the prerequisite: name colors. Point to each one and say its color."
_N = "Reteach the prerequisite: name shapes. Trace a circle, a triangle and a square with a finger and say each name."
fill_teacher(L, {
    "prereq": [(None, None), (None, _S), (None, _C)],
    "ido": [(None, _C), (None, "Reteach the prerequisite: sort 1 way. Sort real fruit by kind, then move it: red here, green here.")],
    "wedo": [(None, None), (None, _S), (None, _N), (None, _N), (None, "Reteach the prerequisite: count to 4. Count the holes in a real button.")],
    "youdo": [(None, "Reteach the prerequisite: big and small. Hold up a big ball and a small ball."), (None, _S), (None, None), (None, _S), (None, _C), (None, _N),
              (None, "Reteach the prerequisite: sort 1 way. Sort real shapes by shape, then move them by color."), (None, _C),
              (None, "Reteach the prerequisite: count to 5. Touch each leaf and say 1 number.")],
    "exit": [("“Read it yourself. What is the same in each hoop?”", _S), ("“Read it yourself. How else can we sort?”", "Reteach the prerequisite: big and small. Hold up a big apple and a small apple.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the rule" problems
