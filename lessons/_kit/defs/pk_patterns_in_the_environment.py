"""PK4 · Patterns in the environment (WRM Reception Spring Block 6 Step 7).
Sources: the teaching slides (What pattern can you see? What do you notice about the pattern? on stripes, hearts,
a swirl, spots, rainbows and dots; design your own wrapping paper), the step page (notes and guidance, key questions,
sentence stems "This is a ___ pattern." "___ will come next in the pattern."; adult-led learning: wrapping paper,
fabrics from different cultures, natural objects outside, a pattern around a hoop or a paper plate) and its Guide D
teaching guide. Qatar context: floor tiles at school and an Al Sadu woven band. All pictures are redrawn."""
from defs._pk_a import frame, side, stack, caption, one
from defs._g1_shapes import solid
from defs._pk_b7 import (wb, V, W4, finish, attach, warm_guide, gdict, _gd, band, messy, scarf, tiles2, sadu, ringplate, beads,
                         swatch, stripe, opts, vopts, darrow, tf, mot, RED, YEL, GRN, BLU, ORG, PNK, NAVY, INK)
import svg

C = lambda col, s=80: svg._svg(s + 8, s + 8, mot("circle", 4 + s / 2, 4 + s / 2, s, col))

L = dict(
    id="PK_Patterns_in_the_environment", warm_h=30, check_h=46,
    tools=["patternmaker", "counters", "shapes2d"],
    grade="PK4",
    title="Patterns in the environment",
    ican="I can find patterns around me.",
    ccss="",
    wrm="WRM Reception · Spring Block 6 · Step 7",
    warm_domains=["Number", "3-D shapes"],
    prereq=[
        dict(q=f'Circle what comes next.{V(stack(band([("circle", RED), ("circle", BLU)], 5, s=70, blanks=1, q=True), opts(C(BLU, 120), C(RED, 120), gap=80), gap=60))}',
             a="the blue circle (on the left)", slide="Red, blue, red, blue, red ... Circle what comes next."),
        dict(q=f'Copy the pattern. Color the beads.{V(stack(beads([YEL, GRN, GRN, YEL, GRN, GRN], s=60), darrow(), beads([], 6, s=60), gap=50, write=True))}',
             a="yellow, green, green, yellow, green, green", slide="Copy the pattern. Color the beads."),
    ],
    intro=dict(
        vocab=[("pattern", "a part that repeats again and again"), ("repeat", "it happens again"), ("notice", "look and see")],
        svg=band([("heart", RED), ("star", YEL)], 6, s=90, ring=True),
        rule="A pattern has a part that repeats.",
        stem="This is a ___ pattern. ___ comes next.",
    ),
    ido=[
        dict(prompt="What pattern can you see on the scarf?", svg=scarf([RED, "white"], 10, sw=50, H=170),
             a="“This is a red, white pattern.” Red comes next.",
             notes="SHOW the scarf. ASK: 'What do you notice?' Point to each stripe: 'red, white, red, white.' "
                   "Trace one red and one white stripe with your finger: 'This part repeats.' SAY: 'This is a red, white pattern. Red comes next.'"),
        dict(prompt="Which one is a pattern? Does it repeat?", svg=vopts(band([("heart", RED), ("star", YEL)], 6, s=74), messy(9, W=486, H=98)),
             a="The hearts and stars (top) repeat: it is a pattern. The bottom one does not repeat.",
             notes="Point along the top strip: 'heart, star, heart, star.' ASK: 'Does it repeat?' (yes) Point along the bottom: 'Is it the same again and again?' (no) "
                   "SAY: 'Busy is not always a pattern. A pattern repeats.'"),
    ],
    wedo=[
        dict(prompt="Look at the floor tiles at school. What comes next?", svg=tiles2([BLU, YEL], per=4, rows=2, s=80, blanks=2),
             a="blue, then yellow",
             notes="Walk to real floor tiles if you have them. Point and say each color together: 'blue, yellow, blue, yellow.' "
                   "ASK: 'What comes next?' A child colors or points. All say: 'Blue comes next in the pattern.'"),
        dict(prompt="Find the part that repeats on the woven band.", svg=sadu([RED, "#222", "white"], 9, s=66),
             a="the colors red, black, white (then they repeat)",
             notes="SAY: 'This is Al Sadu weaving.' Children point and say: 'red, black, white, red, black, white.' A child loops one red, black, white part with a finger. "
                   "ASK: 'Where else do we see patterns?' (rugs, clothes, the classroom)"),
        dict(prompt="Continue the pattern around the plate.", svg=ringplate([RED, YEL], 10, blanks=4, R=130, bs=46),
             a="red, yellow, red, yellow",
             notes="Children put red and yellow counters around a paper plate. ASK: 'What comes next?' Go all the way around. "
                   "ASK: 'Does it fit? Is the last one next to the first one right?' (yellow next to red: yes)"),
        dict(prompt="Make wrapping paper. What comes next?", svg=band([("star", YEL), ("heart", PNK)], 4, s=80, blanks=4),
             a="star, heart, star, heart",
             notes="Show patterned wrapping paper. Children print or draw star, heart, star, heart on long paper. "
                   "Frame: 'This is a star, heart pattern. ___ comes next.' Display the paper."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the pattern.", svg=vopts(band([("circle", GRN), ("tri", ORG)], 4, s=80), messy(6, W=356, H=104, seed=11), gap=40, write=True),
             a="the top strip (circle, triangle, circle, triangle)"),
        dict(stars=1, prompt="Circle what comes next on the scarf.", svg=stack(scarf([BLU, YEL], 7, sw=50, H=150), opts(stripe(YEL), stripe(BLU), gap=60), gap=26, write=True),
             a="the yellow stripe (on the left)"),
        dict(stars=2, prompt="Color the tiles. Continue the pattern.", svg=tiles2([RED, GRN], per=4, rows=3, s=90, blanks=3, write=True),
             a="green, red, green"),
        dict(stars=3, prompt="Color the beads. Continue the pattern around the plate.", svg=ringplate([BLU, BLU, YEL], 9, blanks=3, R=120, bs=48, write=True),
             a="blue, blue, yellow"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the pattern. Say: “This is a ___ pattern.”", svg=opts(swatch("swirl", seed=5), swatch("stars"), swatch("dots", seed=8), gap=36, write=True), work="",
             a="the star, moon fabric (in the middle): “This is a star, moon pattern.”"),
    ],
)

finish(L, [
    wb("count7", "fluency"),
    wb("rolls", "last week"),
    wb("lighter", "last term"),
    wb("double", "last month"),
], "In this lesson we will find patterns around us. We will say what comes next.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 7 · Patterns in the environment"
L["guide_url"] = "https://drive.google.com/file/d/1opRVLF1jqqYkP7Ek0Nl0S5ygoRKe_MfL/view"
L["guide"] = gdict(
    one="Patterns are all around us. Children find the part that repeats and say: “This is a ___ pattern. ___ comes next.”",
    dnm="a pattern repeats. Busy is not always a pattern: ask “Does it repeat?”",
    model="Real fabric, floor tiles and wrapping paper: point to the part that repeats, then make it again with objects.",
    avoid="Staying on the slides only. Children must make a real pattern. Do not accept “it's a pattern” without finding the part that repeats.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 7 counters (fluency), the shape that rolls (3-D shapes), the lighter one (mass), the double (doubles).",
    check=["Circle what comes next: red, blue, red, blue, red.", "Copy a bead pattern: yellow, green, green."],
    gate="children must copy and continue a repeating pattern (Step 6). If not, copy short bead patterns with loose parts first.",
    words=[("pattern", "a part that repeats again and again"), ("repeat", "it happens again"), ("notice", "look and see")],
    tw=["“What pattern can you see?”", "“What do you notice about the pattern?”", "“Where else can we see this pattern?”", "“What comes next?”"],
    routine="Find it, point to it, say it, make it.",
    ido=["Scarf: point to each stripe, say red, white.", "Trace the part that repeats.", "Hearts and stars or busy dots: “Does it repeat?”"],
    ido_watch=("Calls any busy picture a pattern", "“Find the part that repeats. Is there one?”"),
    wedo="Floor tiles (what comes next), an Al Sadu woven band (find the part that repeats), counters around a paper plate, wrapping paper with stars and hearts.",
    wedo_watch=("Names colors but not the order", "“Say it in order: red, black, white. Again.”"),
    youdo="Read each prompt aloud. Children point and say the pattern before they circle or color. Crayons in the colors on the page.",
    skip="Protect: circle the pattern and say what comes next. Leave the plate (★★★) until the strip patterns are secure.",
    exit_items=["Child circles the star, moon fabric and says: “This is a star, moon pattern.”", "If time: “Point to a pattern in our room.”"],
    showcall="Show one repeating fabric and one busy fabric. “Which one is a pattern? How do you know?”",
    stems=["“This is a ___ pattern.”", "“___ comes next.”", "“This part repeats.”"],
    support="Give a short strip (red, yellow) to copy along the plate before free design.",
    resources="WRM Reception Spring Block 6 Step 7 slides and adult-led ideas (wrapping paper, fabrics, natural objects, a pattern around a plate). Materials: fabric and wrapping paper samples, paper plates, counters, beads, crayons, printing objects.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; roll a real ball and a real box.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: pattern, repeat, notice.", point="A pattern has a part that repeats.",
                       ell="Pre-teach: pattern (point along a strip), repeat (clap, clap again), notice (point to your eyes).",
                       student="“This is a ___ pattern. ___ comes next.” Rehearse: choral, partner, on your own.",
                       tier2="Trace the part that repeats with a finger on a real piece of fabric.")
attach(L,
    prereq=[
        _gd(intro="In this problem we find what comes next.",
            steps=["Point and say: red, blue, red, blue, red.", "Say what comes next.", "Circle it."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 2}, {"k": "counters", "n": 5, "color": "red"}],
            point="Red, blue is the part that repeats. After red comes blue again.", say="“Red, blue, red, blue, red ... what comes next? How do you know?”", ell="Frame: “Blue comes next.”",
            tier2="Build it with red and blue counters first.", watch="Circling red. Response: “Say it with me: red, blue, red, ... ?”"),
        _gd(intro="In this problem we copy a bead pattern.",
            steps=["Say the top beads: yellow, green, green.", "Color one bead at a time.", "Check: the same order."],
            tools=[{"k": "patternmaker", "pattern": "ABB", "items": "colors", "repeats": 2, "blanks": 3}],
            point="Copy the beads in the same order, so the same part repeats.", say="“Copy it bead by bead.”", ell="Point and name each color.",
            tier2="Copy with real beads on a string first.", watch="Coloring green, yellow. Response: “Which bead is first? Check the top.”",
            stuck="Gate: if a child cannot copy and continue, return to short bead patterns before finding patterns in the room."),
    ],
    ido=[
        _gd(intro="In this problem we find the pattern on a scarf.",
            steps=["Point to each stripe.", "Say: red, white, red, white.", "Trace the part that repeats.", "Say: “This is a red, white pattern.”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 5, "blanks": 1}],
            point="A pattern has a part that repeats.", say="“What pattern can you see? Which part repeats?”", student="“This is a red, white pattern.”",
            ell="Point and say each color with the class.", tier2="Hold a real striped scarf or towel.",
            watch="Saying only “red”. Response: “Say every stripe: red, white ...”"),
        _gd(intro="In this problem we check: does it repeat?",
            steps=["Point along the top strip: heart, star.", "Point along the bottom strip.", "Ask: “Does it repeat?”", "Say which one is a pattern."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 3, "blanks": 1}],
            point="Not everything busy is a pattern. A pattern has a part that repeats again and again.", say="“Does it repeat? How do you know?”", student="“The hearts and stars repeat.”",
            ell="Forced choice: “Does it repeat: yes or no?”", tier2="Cover all but the first heart, star; then show the next part.",
            watch="Saying the dots are a pattern. Response: “Find the part that repeats. Is there one?”"),
    ],
    wedo=[
        _gd(intro="In this problem we find what comes next on the floor tiles.",
            steps=["Say each tile: blue, yellow.", "Stop at the gap.", "Say what comes next: blue, then yellow."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 3, "blanks": 2}],
            point="Patterns are on our floors and walls. Find the part that repeats to say what comes next.", say="“What comes next? How do you know?”", student="“Blue comes next.”",
            ell="Point and say each color together.", tier2="Lay real colored paper squares on the floor.",
            watch="Skipping a tile. Response: “Touch each tile as you say it.”"),
        _gd(intro="In this problem we find the part that repeats on a woven band.",
            steps=["Say each triangle: red, black, white.", "Find where red comes again.", "Loop red, black, white with a finger."],
            tools=[{"k": "patternmaker", "pattern": "ABC", "items": "colors", "repeats": 3, "blanks": 0}],
            point="Find the part that repeats: red, black, white. Then it starts again.", say="“Which part repeats?”", student="“Red, black, white repeats.”",
            ell="Frame: “This part repeats.”", tier2="Color-match: put a red, black and white counter on the first 3.",
            watch="Looping only red and black. Response: “Say it again. What comes after black?”"),
        _gd(intro="In this problem we continue a pattern around a plate.",
            steps=["Say the beads: red, yellow.", "Put the next counter in each gap.", "Go all the way around.", "Check: does it fit?"],
            tools=[{"k": "counters", "n": 10, "color": "red"}, {"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 3, "blanks": 4}],
            point="A pattern can go around a circle. The same part repeats all the way around.", say="“Does your pattern fit?”", student="“Red, yellow, red, yellow.”",
            ell="Say each color as you place it.", tier2="Use a real paper plate and 2 colors of counters.",
            watch="Two reds side by side. Response: “Say it from the start. What comes after red?”"),
        _gd(intro="In this problem we make wrapping paper with a pattern.",
            steps=["Say: star, heart, star, heart.", "Draw what comes next.", "Keep going to the end."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 4}],
            point="Make a pattern of your own. Choose a part and repeat it in the same order.", say="“What comes next on your paper?”", student="“This is a star, heart pattern.”",
            ell="Frame: “___ comes next.”", tier2="Use 2 printing stamps only.",
            watch="Changing the order. Response: “Same order each time: star, heart.”"),
    ],
    youdo=[
        _gd(intro="In this problem we circle the pattern.",
            steps=["Point along the top strip.", "Point along the bottom strip.", "Find the one that repeats.", "Circle it."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 1}],
            point="A pattern has a part that repeats: circle, triangle, again and again.", ell="Frame: “This is a circle, triangle pattern.”", tier2="Cover all but the first circle, triangle.",
            tell="“Does a part repeat? Show me the part.”", watch="Circling the busy strip. Response: “Find the part that repeats.”"),
        _gd(intro="In this problem we find what comes next on the scarf.",
            steps=["Say the stripes: blue, yellow.", "Stop at the end: blue.", "Say what comes next.", "Circle it."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 3, "blanks": 2}],
            point="The part that repeats is blue, yellow. The last stripe is blue, so yellow comes next.", ell="Frame: “Yellow comes next.”", tier2="Lay blue and yellow paper strips.",
            tell="“Look at the last stripe.”", watch="Circling blue. Response: “Say it: blue, yellow, blue ... ?”"),
        _gd(intro="In this problem we color the tiles to continue the pattern.",
            steps=["Say the tiles: red, green.", "Say the next 3 tiles.", "Color one tile at a time."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 4, "blanks": 3}],
            point="★★ The pattern keeps going on the next row. It does not start again.", ell="Say each color, then color it.", tier2="Put red and green counters on the tiles first.",
            tell="“Say it, then color it.”", watch="Starting again with red. Response: “What came before the gap?”"),
        _gd(intro="In this problem we continue a pattern around the plate.",
            steps=["Say the beads: blue, blue, yellow.", "Say the next 3 beads.", "Color them.", "Check the end and the start."],
            tools=[{"k": "patternmaker", "pattern": "ABB", "items": "colors", "repeats": 2, "blanks": 3}, {"k": "counters", "n": 9, "color": "yellow"}],
            point="★★★ The part that repeats is blue, blue, yellow. Say it as you go around.", ell="Frame: “Blue, blue, yellow repeats.”", tier2="Use real counters on a paper plate.",
            tell="“2 blues, then 1 yellow.”", watch="Blue, yellow, blue. Response: “How many blues before yellow?”",
            reveals="Keeps an ABB unit going around a shape. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we find a pattern and say it.",
            steps=["Look at each fabric.", "Find the one that repeats.", "Circle it.", "Say: “This is a star, moon pattern.”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 3, "blanks": 0}],
            point="Spot and describe a repeating pattern.", reveals="Circles the star, moon fabric and says the pattern. Note who circles a busy fabric.",
            ell="Frame: “This is a ___ pattern.”", tier2="Allow pointing, then say it together.",
            watch="Circling the spots. Note it; do not correct during the exit ticket."),
    ],
)

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


PM = lambda pat, it, r, b: {"k": "patternmaker", "pattern": pat, "items": it, "repeats": r, "blanks": b}
_add26(L, {
    "prereq": [
        _S(["Make red, blue, red, blue, red with cubes.", "Say each color as you touch it.", "Put the next cube: blue."],
           ["Point to each circle and say the color.", "Clap on red, tap on blue. What comes next?"], "“Red, blue repeats. After red comes blue.”",
           [PM("AB", "colors", 2, 2), {"k": "counters", "n": 5, "color": "red"}]),
        _S(["Thread yellow, green, green beads on a string.", "Thread the same again: yellow, green, green.", "Hold the 2 strings side by side."],
           ["Point to the top bead and say its color.", "Color the bead under it the same. Go one by one."], "“Same order: yellow, green, green.”", [PM("ABB", "colors", 2, 3)]),
    ],
    "ido": [
        _S(["Hold a striped scarf or towel.", "Touch each stripe: red, white.", "Hold one red and one white stripe: the part that repeats."],
           ["Point to each stripe and say the color.", "Ring 1 red and 1 white stripe."], "“Red, white, red, white. Red, white repeats.”", [PM("AB", "colors", 5, 1)]),
        _S(["Lay out heart, star, heart, star cards.", "Lay out a messy pile of dots next to it.", "Ask: what is the same again and again?"],
           ["Point along the top: heart, star, heart, star.", "Point along the bottom: no part repeats."], "“A pattern repeats. The busy dots do not.”", [PM("AB", "shapes", 3, 1)]),
    ],
    "wedo": [
        _S(["Lay blue and yellow paper squares on the floor.", "Step on each one and say the color.", "Put the next 2 squares: blue, yellow."],
           ["Point to each tile and say the color.", "At the gap say: blue, then yellow."], "“Blue, yellow repeats. Next comes blue, then yellow.”", [PM("AB", "colors", 3, 2)]),
        _S(["Put a red, a black and a white counter in a row.", "Put the same 3 again under the band.", "Loop the 3 with your finger."],
           ["Point to each triangle: red, black, white.", "Find red again. Ring red, black, white."], "“Red, black, white is the part that repeats.”", [PM("ABC", "colors", 3, 0)]),
        _S(["Put red and yellow counters around a paper plate.", "Say each color as you put it down.", "Check the last one next to the first one."],
           ["Point to each bead around the plate.", "Say the color for each gap: red, yellow, red, yellow."], "“Red, yellow all the way around. Yellow is next to red at the end, so it fits.”",
           [{"k": "counters", "n": 10, "color": "red"}, PM("AB", "colors", 3, 4)]),
        _S(["Print a star, then a heart, on long paper.", "Print star, heart again.", "Keep going to the end."],
           ["Point and say: star, heart, star, heart.", "Draw what comes next: star, then heart."], "“Star, heart repeats. Same order each time.”", [PM("AB", "shapes", 2, 4)]),
    ],
    "youdo": [
        _S(["Lay circle, triangle, circle, triangle blocks.", "Lay a messy pile of blocks next to it.", "Find the row where a part repeats."],
           ["Point along the top: circle, triangle, circle, triangle.", "Point along the bottom: no part repeats."], "“Circle, triangle repeats. That is the pattern.”", [PM("AB", "shapes", 2, 1)]),
        _S(["Lay blue and yellow paper strips: blue, yellow, blue ...", "End with blue.", "Put the next strip: yellow."],
           ["Point to each stripe and say the color.", "The last stripe is blue. Say what comes next."], "“Blue, yellow repeats. After blue comes yellow.”", [PM("AB", "colors", 3, 2)]),
        _S(["Put red and green counters on the tiles.", "Say red, green as you go.", "Keep going on the next row."],
           ["Point to each tile and say the color.", "At the gap say the next 3: green, red, green."], "“The pattern keeps going on the next row: green, red, green.”", [PM("AB", "colors", 4, 3)]),
        _S(["Put blue, blue, yellow counters around a paper plate.", "Say: blue, blue, yellow.", "Fill the gaps: blue, blue, yellow."],
           ["Point to each bead around the plate.", "Say the color for each gap. Check the end and the start."], "“2 blues, then 1 yellow. Blue, blue, yellow repeats.”",
           [PM("ABB", "colors", 2, 3), {"k": "counters", "n": 9, "color": "yellow"}]),
    ],
    "exit": [
        _S(["Show 3 real fabrics.", "Run a finger along each one.", "Find the one where a part repeats: star, moon."],
           ["Point to each fabric.", "Ring a star and a moon. Find them again."], "“Star, moon repeats. This is a star, moon pattern.”", [PM("AB", "shapes", 3, 0)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count counters.", steps=["Touch each counter once.", "Say one number for each counter.", "Say the last number: 7."],
          point="The last number we say tells how many: 7.", ell="Frame: “There are 7 counters.”", tier2="Move each counter as you count it.",
          watch="Counting a counter twice. Response: “Touch each counter once.”", tools=[{"k": "tenframe", "count": 7}],
          support=_S(["Put 7 counters on a ten frame.", "Move each one off as you count: 1 to 7."], ["Point to each counter.", "Count: 5 in the top row and 2 more: 7."],
                     "“The last number is how many: 7.”", [{"k": "tenframe", "count": 7}, {"k": "counters", "n": 7, "color": "red"}])),
    _gd26(intro="In this box we find the shape that rolls.", steps=["Look at the 2 shapes.", "Which one is round all over?", "Circle the sphere."],
          point="A sphere is round all over, with no flat faces, so it rolls.", ell="Frame: “The sphere rolls.”",
          tier2="Roll a real ball and push a real box.", watch="Circling the cube. Response: “Does a box roll? Try it.”",
          tools=[{"k": "shapes3d", "shapes": ["cube", "sphere"]}],
          support=_S(["Push a box and roll a ball on the table.", "Which one rolls?"], ["Point to the flat faces on the cube.", "Point to the round sphere."],
                     "“Round all over rolls. Flat faces slide.”", [{"k": "shapes3d", "shapes": ["cube", "sphere"]}])),
    _gd26(intro="In this box we find the lighter one.", steps=["Look at the balance.", "Find the side that is up.", "Circle the cat."],
          point="The heavier animal pushes its side down, so the lighter one is up.", ell="Frame: “The cat is lighter.”",
          tier2="Hold a heavy book and a light book, one in each hand.", watch="Circling the dog. Response: “Which side is up? Up is lighter.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["teddy", "teddy"], "right": ["teddy"]}],
          support=_S(["Put 2 teddies on one pan and 1 teddy on the other.", "Watch: the side with 1 goes up."], ["Point to the high side: lighter.", "Circle what is on it."],
                     "“Down is heavier. Up is lighter.”", [{"k": "scale", "mode": "balance", "left": ["teddy", "teddy"], "right": ["teddy"]}])),
    _gd26(intro="In this box we find the double.", steps=["Count the spots on each side of each ladybug.", "Find the one with the same on both sides.", "Circle it: 3 and 3."],
          point="A double has the same number on both sides.", ell="Frame: “3 and 3 is a double.”", tier2="Put counters on the spots, then compare the 2 sides.",
          watch="Circling 3 and 2. Response: “Are both sides the same?”", tools=[{"k": "dice", "n": 2, "values": [3, 3]}],
          support=_S(["Put 3 counters on each wing.", "Match them in pairs: 3 and 3, the same."], ["Point to the spots on each side.", "Count: 3 and 3. Same."],
                     "“Same on both sides is a double.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "dice", "n": 2, "values": [3, 3]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Patterns around us: patternmaker (built: this scarf, tile or band with "?" next), the same
# rule in cubes, counters around a plate (ring), and actionpattern (planned: clap / stamp the rule, then letters).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
P, A = bt.PM, bt.AP
_sb(L, {
    "warm": [[bt.TF(7), bt.CM(7, "counter", "line"), bt.FG(7)], [o("warm", 1), bt.S2("circle", "square")],
             [o("warm", 2), bt.BAL(["teddy"], ["teddy"])], [o("warm", 3), bt.DC(6, "domino", parts=[3, 3]), bt.CU(3, 3)]],
    "prereq": [[o("prereq", 0, 0), A("AB", 2, 2)], [o("prereq", 1), A("ABB", 2, 3), P("ABB", "objects", 2, 3)]],
    "ido": [[o("ido", 0), A("AB", 3, 1, show="letters")], [o("ido", 1), P("AB", "shapes", 3, 0, mistake=4), A("AB", 3)]],
    "wedo": [[o("wedo", 0), P("AB", "shapes", 3, 2), A("AB", 3, 2)], [o("wedo", 1), A("ABC", 3, show="letters")],
             [o("wedo", 2, 1), bt.CM(10, "counter", "ring"), bt.CT(10)], [o("wedo", 3), P("AB", "colors", 2, 4), A("AB", 2, 4)]],
    "youdo": [[o("youdo", 0), P("AB", "shapes", 2, 1, mistake=3)], [o("youdo", 1), A("AB", 3, 2)], [o("youdo", 2), P("AB", "objects", 4, 3)],
              [o("youdo", 3, 0), bt.CM(9, "bead", "ring"), A("ABB", 2, 3)]],
    "exit": [[o("exit", 0), A("AB", 3, show="letters"), P("AB", "colors", 3, 0)]],
})
_sst(L, {
    "warm": [(bt.TF(7), bt.FG(7)), (o("warm", 1), o("warm", 1)), (o("warm", 2), o("warm", 2)), (bt.CU(3, 3), o("warm", 3))],
    "prereq": [(o("prereq", 0, 1), o("prereq", 0, 0)), (P("ABB", "colors", 2, 3), o("prereq", 1))],
    "ido": [(P("AB", "colors", 5, 1), o("ido", 0)), (o("ido", 1), P("AB", "shapes", 3, 0, mistake=4))],
    "wedo": [(P("AB", "colors", 3, 2), o("wedo", 0)), (P("ABC", "colors", 1, 6), o("wedo", 1)), (bt.CT(10), o("wedo", 2, 1)), (P("AB", "shapes", 2, 4), o("wedo", 3))],
    "youdo": [(o("youdo", 0), o("youdo", 0)), (P("AB", "colors", 3, 2), o("youdo", 1)), (P("AB", "colors", 4, 3), o("youdo", 2)), (o("youdo", 3, 1), o("youdo", 3, 0))],
    "exit": [(P("AB", "shapes", 3, 0), o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the shape that rolls.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the sphere (the ball shape, on the right)', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere']}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the cat (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy', 'teddy'], 'right': ['teddy']}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the ladybug with 3 and 3 (on the right)', tool={'k': 'dice', 'n': 2, 'values': [3, 3]}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['red', 'blue'], answer='blue', correct_when='Points to or taps blue: the blue circle (on the left)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 2, 'blanks': 2}),
        dict(mode='build', prompt='Copy the pattern.', correct_when='Builds it: yellow, green, green, yellow, green, green', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'repeats': 2, 'blanks': 3}),
    ],
    "ido": [
        dict(mode='say', prompt='What pattern can you see on the scarf?', frame='This is a red, white ___.', correct_when='Says it (or points while the adult says it): “This is a red, white pattern.” Red comes next.', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 5, 'blanks': 1}),
        dict(mode='point', prompt='Point to show your answer.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to The hearts and stars (top) repeat: it is a pattern. The bottom one does not repeat.', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 3, 'blanks': 1}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the floor tiles at school.', correct_when='Points to blue, then yellow', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 3, 'blanks': 2}),
        dict(mode='point', prompt='Point to the part that repeats on the woven band.', correct_when='Points to the colors red, black, white (then they repeat)', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to red, yellow, red, yellow', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 3, 'blanks': 4}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to star, heart, star, heart', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 2, 'blanks': 4}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the pattern.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top strip (circle, triangle, circle, triangle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 2, 'blanks': 1}),
        dict(mode='point', prompt='Point to what comes next on the scarf.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the yellow stripe (on the left)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 3, 'blanks': 2}),
        dict(mode='build', prompt='Use cubes to show the tiles.', correct_when='Builds it: green, red, green', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 4, 'blanks': 3}),
        dict(mode='build', prompt='Use cubes to show the beads.', correct_when='Builds it: blue, blue, yellow', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'repeats': 2, 'blanks': 3}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the pattern.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the star, moon fabric (in the middle): “This is a star, moon pattern.”', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 3, 'blanks': 0}),
    ],
})
