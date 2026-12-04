"""PK4 · Build numbers beyond 10 (10 -13) (WRM Reception Summer Block 1 Step 1).
Sources: the teaching slides (a child fills a 10-hole egg box with pom-poms, another adds 1, 2 or 3 more: "I can see
13", "13 has 10 and 3"; then 11 and 12; the egg-box guessing game), the step page (notes and guidance, key questions,
sentence stems "I can see ___", "I can build ___", "___ has ten and ___"; adult-led learning: counting books,
number shapes and cubes, 1 to 13 staircases, the egg-box game) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from defs._pk_a import side, stack, caption, numcard, match
from defs._pk_b1 import tower as ctower
from defs._pk_b7 import (wb, V, W4, finish, attach, warm_guide, gdict, _gd, eggs, eggbox, tf, frames, empty_frames, cards, ntrack,
                         stairs, band, mot, opts, darrow, rows5, RED, BLU, YEL, GRN, EXTRA)

TF = lambda n: {"k": "tenframe", "count": 10, "count2": n - 10, "frames": 2}
dot = lambda col, s=100: svg._svg(s + 8, s + 8, mot("circle", 4 + s / 2, 4 + s / 2, s, col))
NT = lambda m=None: {"k": "numbertrack", "from": 1, "to": 13, **({"marker": m} if m else {})}

L = dict(
    id="PK_Build_numbers_beyond_10_10_13", warm_h=30, check_h=46,
    tools=["tenframe", "numbertrack", "cube", "counters"],
    grade="PK4",
    title="Build numbers beyond 10 (10 -13)",
    ican="I can build 11, 12 and 13.",
    ccss="K.CC.B.5, K.NBT.A.1",
    wrm="WRM Reception · Summer Block 1 · Step 1",
    warm_domains=["Patterns", "Height"],
    prereq=[
        dict(q=f'Count the counters. Circle how many.{V(stack(tf(10, s=64), cards([9, 10, 11], w=84, h=96, fs=54), gap=40))}',
             a="10 (the ten frame is full)", slide="Count the counters. Circle how many."),
        dict(q=f'Count the apples. Circle how many.{V(stack(rows5("apple", 9, s=62), cards([8, 9, 10], w=84, h=96, fs=54), gap=40))}',
             a="9", slide="Count the apples. Circle how many."),
    ],
    intro=dict(
        vocab=[("ten", "a full egg box or ten frame: 10"), ("and", "put with it"), ("altogether", "the whole number")],
        svg=side(eggs(13, s=56, gap=14), caption(numcard(13, w=110, h=130, fs=86), "13 has 10 and 3", fs=28), gap=50),
        rule="11, 12 and 13 are 10 and some more.",
        stem="___ has 10 and ___.",
    ),
    ido=[
        dict(prompt="Amir fills a box with 10. Amir puts 3 more in the next box. How many pom-poms?", svg=eggs(13, s=70, gap=20),
             a="“I can see 13.” “13 has 10 and 3.”",
             notes="SHOW the full box. SAY: 'The box is full. That is 10.' Do not count it again. Point to the second box and count on: 'ten ... 11, 12, 13.' "
                   "All say: 'I can see 13. 13 has 10 and 3.'"),
        dict(prompt="Noor fills a box with 10. Noor puts 1 more in the next box. How many pom-poms?", svg=eggs(11, s=70, gap=20),
             a="“I can see 11.” “11 has 10 and 1.”",
             notes="Point to the full box: 'ten.' Point to the 1 pom-pom: '11.' SAY: 'eleven.' Stress the word. "
                   "All say: '11 has 10 and 1.' Children hold up 10 fingers, then a partner holds up 1 more."),
    ],
    wedo=[
        dict(prompt="Rami fills a box with 10. Rami puts 2 more in the next box. How many pom-poms?", svg=eggs(12, s=70, gap=20),
             a="“I can see 12.” “12 has 10 and 2.”",
             notes="ASK: 'Is the box full? How many is that?' (10) 'Count on: ten ... 11, 12.' A child builds 12 with a real egg box and pom-poms. "
                   "All say: '12 has 10 and 2.'"),
        dict(prompt="Build a staircase: 10, 11, 12, 13.", svg=stairs(10, 13, s=26, gap=40),
             a="10, 11, 12, 13: each tower is 1 more",
             notes="Build cube towers of 10, 11, 12 and 13 with a ten in one color and the extra cubes in another. Point along: '10, 11, 12, 13.' "
                   "ASK: 'What do you notice?' (each one is 10 and 1 more cube)"),
        dict(prompt="The egg-box game: How many pom-poms?", svg=side(eggbox(10, s=60), eggbox(2, s=60, cols=["#e85d9a"]), gap=30),
             a="12 (10 and 2)",
             notes="In pairs: one child closes their eyes. The partner puts 1, 2 or 3 pom-poms in the empty box. "
                   "SAY: 'Look at the full box: 10. Now count on.' Frame: 'I can see ___. ___ has 10 and ___.'"),
        dict(prompt="Find 11, 12 and 13 on the number track.", svg=ntrack(8, 13, s=80, ring=(11, 12, 13)),
             a="11, 12, 13 come after 10",
             notes="Count along the track together: '8, 9, 10, 11, 12, 13.' A child points to 11, 12 and 13. "
                   "SAY: 'After 10 we say eleven, twelve, thirteen.' Children say them with you, slowly."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the pom-poms. Circle the number.", svg=stack(eggs(11, s=56, gap=14), cards([10, 11, 12], w=80, h=92, fs=52), gap=30, write=True),
             a="11 (10 and 1)"),
        dict(stars=1, prompt="Draw 2 pom-poms in the empty box. Make 12.", svg=stack(eggbox(10, s=70), eggbox(0, s=70), gap=24, write=True),
             a="2 pom-poms drawn: 12 (10 and 2)"),
        dict(stars=2, prompt="Match each picture to its number.", svg=match([frames(13, s=46, gap=10, vertical=True), frames(11, s=46, gap=10, vertical=True)], [11, 13], gap=50, vgap=40),
             a="10 and 3 to 13; 10 and 1 to 11"),
        dict(stars=3, prompt="Draw counters to show 11.", svg=stack(numcard(11, w=90, h=104, fs=66), empty_frames(s=56, vertical=True, write=False), gap=24, write=True),
             a="10 counters in the first frame and 1 in the second"),
    ],
    exit=[
        dict(wide=True, prompt="Build 13. Say: “13 has 10 and ___.”", svg=stack(numcard(13, w=100, h=116, fs=74), empty_frames(s=76, gap=40), gap=24, write=True), work="",
             a="10 and 3: “13 has 10 and 3.”"),
    ],
)

finish(L, [
    wb("next_rb", "last week"),
    wb("taller", "last term"),
    wb("cube", "last month"),
    wb("make10", "fluency"),
], "In this lesson we will build 11, 12 and 13. We will say 10 and some more.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 1 · Build numbers beyond 10 (10 -13)"
L["guide_url"] = "https://drive.google.com/file/d/1xnT1gt_Ky0nk1szv7DBNK8_G9EkxErLr/view"
L["guide"] = gdict(
    one="11, 12 and 13 are a full ten and some more. Children build them and say: “I can see 13.” “13 has 10 and 3.”",
    dnm="see the full ten without counting it again, then count on: “ten ... 11, 12, 13.”",
    model="A full 10-hole egg box (a ten) and loose pom-poms; also two ten frames and cube towers.",
    avoid="Numbers past 13. Writing “10 + 3”. Tens and ones words.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: red, blue pattern (patterns), the taller tower (height), the cube (3-D shapes), the empty boxes to 10 (bonds to 10).",
    check=["Count a full ten frame: 10.", "Count 9 apples, touching each one."],
    gate="if a child cannot say 11, 12, 13 in order, count on and back to 13 together before building.",
    words=[("ten", "a full egg box or ten frame: 10"), ("and", "put with it"), ("altogether", "the whole number")],
    tw=["“Is the box full? How many is that?”", "“Count on: ten ... 11, 12, 13.”", "“What number have you built?”", "“What do you notice?”"],
    routine="See the ten, touch the extra ones, count on, say the stem, build it.",
    ido=["Full box and 3 more: count on to 13.", "Full box and 1 more: 11.", "Say “___ has 10 and ___.”"],
    ido_watch=("Counts the full box from 1", "“The box is full. It is 10. Start at 10.”"),
    wedo="12 in egg boxes, a cube staircase 10 to 13, the egg-box guessing game in pairs, 11 to 13 on a number track.",
    wedo_watch=("Says “thirty” for 13", "“Thir-teen. Say it with me: eleven, twelve, thirteen.”"),
    youdo="Read each prompt aloud. Egg boxes, pom-poms and ten frames on the tables. Children build first, then circle or draw.",
    skip="Protect: count the pom-poms and draw 2 more. Leave the matching (★★) and drawing 11 (★★★) until 10 and some more is secure.",
    exit_items=["Child builds 13 on two ten frames: “13 has 10 and 3.”", "Show a full ten and 1 more: “What number?” (11)"],
    showcall="Show a full box and 2 loose pom-poms. “What number is this? How do you know?” (12: 10 and 2)",
    stems=["“I can see ___.”", "“I can build ___.”", "“___ has 10 and ___.”"],
    support="Give a full box and 1 pom-pom; the child adds more to make 12, then 13.",
    resources="WRM Reception Summer Block 1 Step 1 slides and adult-led ideas (egg-box game, cubes, number shapes, staircases, counting books). Materials: 10-hole egg boxes, pom-poms, two ten frames, counters, cubes, a number track 1 to 13.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: say the colors in order; stand two real cube towers side by side.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: ten, and, altogether.", point="11, 12 and 13 are 10 and some more.",
                       ell="Pre-teach: ten (show 10 fingers), and (push two groups together), altogether (sweep both hands round both).",
                       student="“___ has 10 and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use a real egg box: fill it, then add 1 pom-pom at a time.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count a full ten frame.",
            steps=["Touch each counter once.", "Say one number for each.", "Say the last number: 10.", "Circle 10."],
            tools=[{"k": "tenframe", "count": 10}],
            point="A full ten frame is 10: it has 10 boxes and every box is full.", say="“Is the ten frame full? So how many? How do you know?”", ell="Frame: “There are 10 counters.”",
            tier2="Fill a real ten frame with counters.", watch="Saying 9. Response: “Is any box empty? No. Every box is full, so it is 10.”"),
        _gd(intro="In this problem we count 9 apples.",
            steps=["Touch the first apple.", "Count along each row.", "Say the last number: 9.", "Circle 9."],
            tools=[{"k": "counters", "n": 9, "color": "red"}],
            point="Count one to one: one number for each apple. The last number is how many.", say="“Touch and count. How do you know you counted every apple?”", ell="Frame: “There are 9 apples.”",
            tier2="Put a counter on each apple as you count.", watch="Missing an apple. Response: “Put a counter on each one as you count. Is every apple covered?”",
            stuck="Gate: if a child cannot say 11, 12, 13 in order, chant to 13 on a number track first."),
    ],
    ido=[
        _gd(intro="In this problem we build 13: a full box and 3 more.",
            steps=["Point to the full box: 10.", "Count on: 11, 12, 13.", "Say: “I can see 13.”", "Say: “13 has 10 and 3.”"],
            tools=[TF(13), NT(10)],
            point="13 is 10 and 3. The full box is 10, so we start at 10 and count on the 3: 11, 12, 13.", say="“The box is full. Full is 10. So we start at 10: 11, 12, 13.”", student="“13 has 10 and 3.”",
            ell="Point to the full box, then to each extra pom-pom.", tier2="Use a real egg box and pom-poms.",
            watch="Counting from 1. Response: “The box is full: we know that is 10. Count on: 11, 12, 13.”"),
        _gd(intro="In this problem we build 11: a full box and 1 more.",
            steps=["Point to the full box: 10.", "Count on: 11.", "Say: “11 has 10 and 1.”"],
            tools=[TF(11), NT(10)],
            point="11 is 10 and 1. A full box and 1 more is the next number after 10.", say="“What number have you built? How do you know?”", student="“11 has 10 and 1.”",
            ell="Say “eleven” slowly; children echo.", tier2="Hold up 10 fingers; a partner shows 1 more.",
            watch="Saying “10 and 1” but not 11. Response: “Yes, 10 and 1. 1 more than 10 is eleven. Say it.”"),
    ],
    wedo=[
        _gd(intro="In this problem we build 12: a full box and 2 more.",
            steps=["Point to the full box: 10.", "Count on: 11, 12.", "Say: “12 has 10 and 2.”"],
            tools=[TF(12), NT(10)],
            point="12 is 10 and 2. The full box is 10; the 2 more make 11, 12.", say="“Count on from 10. Why can we start at 10?”", student="“I can see 12.”",
            ell="Frame: “___ has 10 and ___.”", tier2="Build it with a real box and 2 pom-poms.",
            watch="Saying 2. Response: “2 is the extra. The full box counts too: it is 10. 10 ... 11, 12.”"),
        _gd(intro="In this problem we build a staircase from 10 to 13.",
            steps=["Build a tower of 10.", "Build 11: 10 and 1 more.", "Build 12 and 13.", "Point and say: 10, 11, 12, 13."],
            tools=[{"k": "numbertrack", "from": 10, "to": 13}, TF(13)],
            point="Each tower is 1 more cube than the one before, so the numbers go 10, 11, 12, 13.", say="“What do you notice? How much taller is each tower?”", student="“It is 1 more each time.”",
            ell="Point to each tower and say its number.", tier2="Give a ready tower of 10 to add cubes to.",
            watch="Towers not in order. Response: “Which tower is 1 cube taller? That is 1 more. Put it next.”"),
        _gd(intro="In this problem we play the egg-box game.",
            steps=["Look at the full box: 10.", "Look at the other box.", "Count on: 11, 12.", "Say the number."],
            tools=[TF(12)],
            point="See the full box as 10, then count on the rest. 10 and 2 is 12.", say="“How many altogether? How do you know the full box is 10?”", student="“12 has 10 and 2.”",
            ell="Frame: “I can see ___.”", tier2="Start with 1 pom-pom in the second box.",
            watch="Counting the full box. Response: “Is it full? A full box always has 10. Start at 10.”"),
        _gd(intro="In this problem we find 11, 12 and 13 on a number track.",
            steps=["Count along: 8, 9, 10.", "Keep going: 11, 12, 13.", "Point to each one."],
            tools=[NT(10)],
            point="11, 12, 13 come after 10. Each step along the track is 1 more.", say="“What comes after 10? How do you know?”", student="“11, 12, 13 come after 10.”",
            ell="Clap and say each number.", tier2="Walk along a floor track.",
            watch="Skipping 12. Response: “Touch each box. Each box is 1 more: 11, 12, 13.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count 10 and 1 more.",
            steps=["Point to the full box: 10.", "Count on: 11.", "Circle 11."],
            tools=[TF(11)],
            point="A full ten and 1 more is 11. The full box is 10, so count on 1.", ell="Frame: “11 has 10 and 1.”", tier2="Build it with a real box first.",
            tell="“The full box is 10. Count on.”", watch="Circling 10. Response: “10 is the full box. There is 1 more. Count it too: 11.”"),
        _gd(intro="In this problem we draw 2 more to make 12.",
            steps=["Point to the full box: 10.", "Draw 1 pom-pom: 11.", "Draw 1 more: 12."],
            tools=[TF(12)],
            point="10 and 2 is 12. The full box is already 10, so draw only 2 more.", ell="Frame: “12 has 10 and 2.”", tier2="Put 2 real pom-poms in, then draw them.",
            tell="“Draw just 2.”", watch="Drawing 12 pom-poms. Response: “The first box is full: that is 10. You need just 2 more.”"),
        _gd(intro="In this problem we match each picture to 11 or 13.",
            steps=["Point to the full frame: 10.", "Count on the blue counters.", "Say the number.", "Draw a line to it."],
            tools=[TF(13), TF(11)],
            point="★★ A full frame is 10. Count on the extra counters to find the number.", ell="Frame: “This is 10 and 3. It is 13.”", tier2="Cover the full frame: “This is 10.”",
            tell="“Count on from 10.”", watch="Matching by the blue counters only. Response: “The full frame counts too: it is 10. Count on from 10.”"),
        _gd(intro="In this problem we draw 11 on two ten frames.",
            steps=["Fill the first frame: 10.", "Count on in the second: 11.", "Check: 10 and 1."],
            tools=[TF(11)],
            point="★★★ Build 11 as 10 and 1. Fill the first frame (10), then 1 more, so we can see the ten at once.", ell="Frame: “11 has 10 and 1.”", tier2="Place counters first, then draw.",
            tell="“Fill the first frame first.”", watch="Spreading counters over both frames. Response: “Fill the top frame first. Then we can see 10.”",
            reveals="Builds a teen number as a full ten and some more. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we build 13 and say the number.",
            steps=["Fill one frame: 10.", "Put 3 more in the next frame.", "Say: “13 has 10 and 3.”"],
            tools=[TF(13)],
            point="Build and describe 13 as a full ten and 3 more.", reveals="Builds 13 as a full ten and 3, says the stem; then says 11 for a full ten and 1. Note who counts from 1.",
            ell="Frame: “13 has 10 and ___.”", tier2="Allow real counters.",
            watch="Building 3 or 13 loose counters. Note it; do not correct during the exit ticket."),
    ],
)


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)


def _ten(n, what="pom-poms"):
    k = n - 10
    return _S([f"Fill an egg box (or ten frame) with 10 {what}. Say: “10.”", f"Put {k} more in a second box.", f"Count on from 10: {', '.join(str(10 + i) for i in range(1, k + 1))}."],
              [f"Point to the full ten frame: 10.", f"Point to 10 on the number track. Step on {k}: {n}."], f"“{n} has 10 and {k}.”",
              [TF(n), {"k": "numbertrack", "from": 8, "to": 14, "marker": 10}])


_add26(L, {
    "prereq": [
        (None, None, _S(["Put 1 counter in each box of a ten frame.", "Count: 10. No box is empty."], ["Point to each box in the picture.", "Every box is full: 10."],
                        "“A full ten frame is 10.”", [{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 10}])),
        (None, None, _S(["Put a counter on each apple.", "Move each one as you count: 1 to 9."], ["Point to each apple in the picture.", "The last number is how many: 9."],
                        "“One number for each apple. The last number tells how many: 9.”", [{"k": "objects", "kind": "apple", "n": 9}, {"k": "tenframe", "count": 9}])),
    ],
    "ido": [(None, None, _ten(13)), (None, None, _ten(11))],
    "wedo": [
        (None, None, _ten(12)),
        (None, None, _S(["Build a tower of 10 yellow cubes.", "Build towers of 10 and 1, 10 and 2, 10 and 3 blue cubes.", "Stand them in a row: 10, 11, 12, 13."],
                        ["Point along a number track 10 to 13.", "Each step is 1 more cube."], "“Each tower is 10 and 1 more cube than the last.”",
                        [{"k": "numbertrack", "from": 10, "to": 13}, TF(13)])),
        (None, None, _ten(12)),
        (None, None, _S(["Walk along a floor number track: 8, 9, 10.", "Keep going: 11, 12, 13.", "Stand on each and say it."], ["Point to 10 on the track.", "Touch 11, 12, 13 and say them."],
                        "“After 10 we say eleven, twelve, thirteen.”", [{"k": "numbertrack", "from": 8, "to": 13, "marker": 10}, TF(13)])),
    ],
    "youdo": [
        (None, None, _ten(11)),
        (None, None, _ten(12)),
        (None, None, _S(["Make 13: a full ten frame and 3 more counters.", "Make 11: a full ten frame and 1 more.", "Put each next to its number card."],
                        ["Point to the full frame in each picture: 10.", "Count on the rest: 13 and 11."], "“10 and 3 is 13. 10 and 1 is 11.”", [TF(13), TF(11)])),
        (None, None, _ten(11, "counters")),
    ],
    "exit": [(None, None, _ten(13, "counters"))],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find what comes next.", steps=["Say the pattern: red, blue, red, blue, red.", "Say what comes next: blue.", "Circle the blue circle."],
          point="A pattern repeats: red, blue, red, blue, so blue comes after red.", ell="Say it together with a clap: red, blue, red, blue, red, blue.",
          tier2="Make the pattern with red and blue cubes.", watch="Circling red. Response: “What came after red before? Blue.”",
          tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "colors"}],
          support=_S(["Lay out red, blue, red, blue, red cubes.", "Say it. Put the next cube: blue."], ["Point to each circle and say its color.", "Color the next circle blue."],
                     "“Red, blue repeats. After red comes blue.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "colors"}])),
    _gd26(intro="In this box we find the taller tower.", steps=["Look at the 2 towers.", "Check they stand on the same line.", "Circle the taller one: the green tower."],
          point="The taller tower goes up higher from the same line.", ell="Frame: “The green tower is taller.” Reach up for “taller”.", tier2="Build a tower of 4 and a tower of 7 cubes.",
          watch="Circling the shorter one. Response: “Which one goes up higher?”", tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "green", "len": 7, "color": "green"}]}],
          support=_S(["Build towers of 4 and 7 cubes.", "Stand them side by side.", "Point to the top that is higher."], ["Draw a line across the tops.", "The green tower goes higher."],
                     "“Same bottom line. The taller tower goes up higher.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "green", "len": 7, "color": "green"}]}])),
    _gd26(intro="In this box we find the cube.", steps=["Look at the 3 shapes.", "Find the one with flat square faces.", "Circle the cube."],
          point="A cube has 6 flat faces and every face is a square.", ell="Frame: “This is a cube. Its faces are squares.”", tier2="Hold a real cube, sphere and cylinder.",
          watch="Circling the cylinder. Response: “Does it have circle faces or square faces?”", tools=[{"k": "shapes3d", "shapes": ["sphere", "cube", "cylinder"], "hideNames": True}],
          support=_S(["Hold a sphere, a cube and a cylinder.", "Feel the faces. Find the one with all square faces."], ["Point to a face of each shape.", "Trace the square face."],
                     "“All square faces: a cube.”", [{"k": "shapes3d", "shapes": ["sphere", "cube", "cylinder"], "show": ["faces2d"]}])),
    _gd26(intro="In this box we count the empty boxes.", steps=["Look at the ten frame.", "Put a finger in each empty box.", "Count: 3. Circle 3."],
          point="7 boxes are full and 3 are empty. 7 and 3 make 10.", ell="Frame: “3 boxes are empty.”", tier2="Fill a real ten frame with 7 counters.",
          watch="Circling 7. Response: “7 are full. Count the empty ones.”", tools=[{"k": "tenframe", "count": 7}],
          support=_S(["Put 7 counters on a ten frame.", "Put a different counter in each empty box: 3."], ["Point to each empty box in the picture.", "Count them: 3."],
                     "“7 and 3 make 10. 3 are empty.”", [{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_TT = lambda n: b.TF(10, n, frames=2)
_TR = lambda n: b.NT(8, 14, marker=10, hide=[10 + n])
set_best(L, {
    "warm": [
        [b.PAT("AB", repeats=2, blanks=2, items="colors"), b.CT(2, 2)],
        [b.UM(("blue", 4, "blue"), ("green", 7, "green"), mode="height", unit="cubes"), b.CT(4, 7), b.ML(4, 7, mode="towers")],
        [b.S3("sphere", "cube", "cylinder", show=["faces2d"], hide=True), b.HUNT(["dice", "ball", "tin"], ["cube"], ask="cube")],
        [b.TF(7), b.PW(10, [7, "?"], answer=3), b.FG(7)],
    ],
    "prereq": [
        [b.TF(10), b.FG(10), b.CM(10, "counter", "array")],
        [b.CM(9, "apple", "scatter"), b.TF(9), b.OB("apple", 9)],
    ],
    "ido": [
        [_TT(3), b.RK(13), _TR(3)],
        [_TT(1), b.RK(11), _TR(1)],
    ],
    "wedo": [
        [_TT(2), b.RK(12), _TR(2)],
        [b.CT(10, 13), b.NT(10, 13), _TT(3)],
        [_TT(2), b.FD(12, "tenframe", 3), b.RK(12)],
        [b.NT(1, 13, marker=10), b.NC(8, 13, hide=[11, 12, 13]), _TT(3)],
    ],
    "youdo": [
        [_TT(1), b.RK(11), _TR(1)],
        [_TT(2), b.CT(10, 2), _TR(2)],
        [_TT(3), _TT(1), b.RK(13)],
        [_TT(1), b.CT(10, 1), b.RK(11)],
    ],
    "exit": [
        [_TT(3), b.CT(10, 3), b.RK(13)],
    ],
})
set_support_tools(L, {
    "warm": [(b.CT(2, 2), b.PAT("AB", repeats=2, blanks=2, items="colors")), (b.CT(4, 7), b.UM(("blue", 4, "blue"), ("green", 7, "green"), mode="height")),
             (b.S3("sphere", "cube", "cylinder", show=["faces2d"]), b.S2("square")), (b.TF(7), b.PW(10, [7, "?"], answer=3))],
    "prereq": [(b.TF(10), b.FG(10)), (b.CM(9, "apple", "scatter"), b.TF(9))],
    "ido": [(_TT(3), b.NT(8, 14, marker=10)), (_TT(1), b.NT(8, 14, marker=10))],
    "wedo": [(_TT(2), b.NT(8, 14, marker=10)), (b.CT(10, 13), b.NT(10, 13)), (_TT(2), b.NT(8, 14, marker=10)), (b.NT(8, 13, marker=10), _TT(3))],
    "youdo": [(_TT(1), b.NT(8, 14, marker=10)), (_TT(2), b.NT(8, 14, marker=10)), (_TT(3), _TT(1)), (_TT(1), b.NT(8, 14, marker=10))],
    "exit": [(_TT(3), b.NT(8, 14, marker=10))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to what comes next.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the blue circle (on the left)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 2, 'repeats': 2}),
        dict(mode='point', prompt='Point to the taller tower.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the green tower (on the right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'blue', 'len': 4, 'color': 'blue'}, {'name': 'green', 'len': 7, 'color': 'green'}], 'unit': 'cubes'}),
        dict(mode='point', prompt='Point to the cube.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the cube (in the middle)', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube', 'cylinder'], 'show': ['faces2d'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 (7 and 3 make 10)', tool={'k': 'tenframe', 'count': 7}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10 (the ten frame is full)', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'countmat', 'n': 9, 'kind': 'apple', 'layout': 'scatter'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the 13 card): “I can see 13.” “13 has 10 and 3.”', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the 11 card): “I can see 11.” “11 has 10 and 1.”', tool={'k': 'tenframe', 'count': 10, 'count2': 1, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the 12 card): “I can see 12.” “12 has 10 and 2.”', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='build', prompt='Build a staircase: 10, 11, 12, 13.', correct_when='Builds it: 10, 11, 12, 13: each tower is 1 more', tool={'k': 'cube', 'towers': [10, 13]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the 12 card): 12 (10 and 2)', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='point', prompt='Point to 11, 12 and 13 on the number track.', correct_when='Points to 11, 12, 13 come after 10', tool={'k': 'numbertrack', 'from': 1, 'to': 13, 'marker': 10}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[10, 11, 12], answer=11, correct_when='Points to or taps 11: 11 (10 and 1)', tool={'k': 'tenframe', 'count': 10, 'count2': 1, 'frames': 2}),
        dict(mode='build', prompt='Put 2 counters in the empty box.', correct_when='Builds it: 2 pom-poms drawn: 12 (10 and 2)', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['10 and 3', '13'], ['10 and 1', '11']], correct_when='Moves or points each one to its match: 10 and 3 to 13; 10 and 1 to 11', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='build', prompt='Put counters to show 11.', correct_when='Builds it: 10 counters in the first frame and 1 in the second', tool={'k': 'tenframe', 'count': 10, 'count2': 1, 'frames': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “13 has 10 and ___.”', frame='13 has 10 and ___.', correct_when='Says it (or points while the adult says it): 10 and 3: “13 has 10 and 3.”', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402


def _counted(pic, xs, labels, fs=30):
    """the picture with numbers under it (x centers xs); a None label is a dashed ? box: the step children do."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    for x, t in zip(xs, labels):
        if t is None:
            body += (f'<rect x="{x-22}" y="{h+6}" width="44" height="44" rx="8" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="7 5"/>'
                     f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
        else:
            body += f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">{t}</text>'
    return svg._svg(w, h + 56, body)


# decision 7: a partly worked We Do 1 (the I Do type): the full box is 10 and the count on is started (11, 12); children say the last number
_bw = 5 * 70 + 24
add_problem(L, "wedo", dict(prompt="Salma fills a box with 10. Salma puts 3 more in the next box. How many pom-poms?",
                            svg=_counted(eggs(13, s=70, gap=20, sidebyside=True), [_bw / 2] + [_bw + 20 + 12 + 35 + 70 * i for i in range(3)], ["10", "11", "12", None]),
                            a="“I can see 13.” “13 has 10 and 3.”",
                            notes="Partly worked: the full box is 10 and the count on is started: 11, 12. Children touch the last pom-pom and say 13. "
                                  "SAY: 'The box is full: 10. Count on: 11, 12 ...' (13) All say: '13 has 10 and 3.'"),
            dict(intro="In this problem we finish the last step.", point="The full box is 10. Count on: 11, 12, 13. 13 has 10 and 3.",
                 steps=["Point to the full box: 10.", "Read the count on: 11, 12.", "Children touch the last pom-pom and say 13."],
                 say="“The box is full: 10. 11, 12 ... What number comes next?”", student="“13 has 10 and 3.”",
                 ell="Frame: “I can see ___.” Say “thir-teen” slowly.", tier2="Use a real egg box of 10 and 3 pom-poms.",
                 watch="Saying 3 (counts only the second box). Response: “The full box counts too: it is 10. 10 ... 11, 12, 13.”",
                 stuck="Reteach the prerequisite: count on past 10: chant 8, 9, 10, 11, 12, 13 on a number track, touching each box.",
                 tools=[TF(13), NT(10)]),
            _ten(13),
            best=[_TT(3), b.RK(13), _TR(3)], tools=(_TT(3), b.NT(8, 14, marker=10)),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[12, 13, 14], answer=13,
                          correct_when='Shows 13 (the 13 card): “I can see 13.” “13 has 10 and 3.”', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: count the pom-poms, circle the number (11, then 13 and 12 new)
def _pom(n, cards, at):
    k = n - 10
    prob = dict(stars=1, prompt="Count the pom-poms. Circle the number.", svg=stack(eggs(n, s=56, gap=14), cards_(cards), gap=30, write=True), a=f"{n} (10 and {k})")
    note = dict(intro=f"In this problem we count 10 and {k} more.", point=f"★ A full ten and {k} more is {n}. The full box is 10, so count on {k}.",
                steps=["Point to the full box: 10.", f"Count on: {', '.join(str(10 + i) for i in range(1, k + 1))}.", f"Circle {n}."],
                tell="“The full box is 10. Count on.”", ell=f"Frame: “{n} has 10 and {k}.”", tier2="Build it with a real box first.",
                watch=f"Circling {k} or 10. Response: “The full box is 10. Count on the pink pom-poms: {n}.”",
                stuck="Reteach the prerequisite: count on past 10: chant 8, 9, 10, 11, 12, 13 on a number track, touching each box.",
                tools=[TF(n)])
    add_problem(L, "youdo", prob, note, _ten(n), best=[_TT(k), b.RK(n), _TR(k)], tools=(_TT(k), b.NT(8, 14, marker=10)),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=sorted(cards), answer=n,
                              correct_when=f'Points to or taps {n}: {n} (10 and {k})', tool={'k': 'tenframe', 'count': 10, 'count2': k, 'frames': 2}),
                at=at)


cards_ = lambda ns: cards(ns, w=80, h=92, fs=52)
_pom(13, [12, 13, 14], 1)
_pom(12, [11, 12, 13], 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_O = "Reteach the prerequisite: count on past 10: chant 8, 9, 10, 11, 12, 13 on a number track, touching each box."
_T = "Reteach the prerequisite: a full ten frame is 10: fill a ten frame with counters, one in each box, and count to 10."
fill_teacher(L, {
    "prereq": [(None, _T), (None, None)],
    "ido": [(None, _T), (None, _O)],
    "wedo": [(None, None), (None, _O), (None, "Reteach the prerequisite: 1 more: build a tower, add 1 cube, count again."), (None, _T), (None, _O)],
    "youdo": [(None, _O), (None, None), (None, None), (None, _T), (None, _O), (None, _T)],
    "exit": [("“Build 13 on the ten frames. How many in the full frame? How many more?”", _O)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Count the pom-poms. Circle the number." (all that fit beside the exit ticket)
