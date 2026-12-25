"""PK4 · Combine 2 groups (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 9: the teaching slides (how many fish can you see? how many in each
group? how many in all? a fish tank with 4 small and 4 big fish, shells 2 and 3, a flower box 2 and 4, then 3 and 3;
"There are ___ here and ___ here. There are ___ in all."; your turn: pictures with two groups to combine), the step
page and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, numcard, numcards, line_of, hand
from defs._w07_k import _w
from defs._k_addition import ORG
from defs._pk_b4 import V, W, F, die, attach, tank, flowerbox, two_mats, jug, sky, PUR


def _nums(*ns):
    return stack(*[numcard(n, w=56, h=62, fs=44) for n in ns], gap=10)


def _pair(x, y, gap=14):
    return F(side(x, y, gap=gap), pad=10)


L = dict(
    id="PK_Combine_2_groups", warm_h=30, check_h=46,
    tools=["partwhole", "tenframe", "counters"],
    grade="PK4",
    title="Combine 2 groups",
    ican="I can find how many in all.",
    ccss="K.OA.A.1, K.OA.A.2",
    wrm="WRM Reception · Spring Block 3 · Step 9",
    warm_domains=["Number", "Number", "Capacity", "Time"],
    warm=[],
    prereq=[
        dict(q=f'Count the fish. How many?{V(line_of("fish", 7, s=52, gap=14))}', a="7", slide="Count the fish. How many?"),
        dict(q=f'How many dots? Do not count.{V(die(4, s=90))}', a="4", slide="How many dots? Do not count."),
    ],
    intro=dict(
        vocab=[("group", "things together in one place"), ("in all", "all of them"), ("how many", "count them: the last number we say")],
        svg=tank(2, "fish", 4, "fish", W=400, H=220, sa=40, sb=40, cb=PUR),
        rule="Count each group. Then count all of them.",
        stem="There are ___ here and ___ here. There are ___ in all.",
    ),
    ido=[
        dict(prompt="How many in each group? How many in all?", svg=tank(4, "fish", 4, "fish", W=460, H=250, sa=30, sb=52),
             a="“There are 4 here and 4 here. There are 8 in all.”",
             notes="ASK: 'Where are the groups?' Point: small fish, big fish. Count the small fish: 4. Count the big fish: 4. "
                   "SAY: 'Now count all of them.' Count: 1 to 8. All say the stem. Show it on a ten frame: 4 yellow, 4 red."),
        dict(prompt="How many shells in each group? How many in all?", svg=tank(2, "shell", 3, "shell", W=460, H=250, sa=52, sb=52, cb="#f6b8d0"),
             a="“There are 2 here and 3 here. There are 5 in all.”",
             notes="Count the yellow shells: 2. The pink shells: 3. Count all: 5. All say the stem."),
    ],
    wedo=[
        dict(prompt="How many flowers in each group? How many in all?", svg=flowerbox(2, 4, s=70), a="“There are 2 here and 4 here. There are 6 in all.”",
             notes="Children find the 2 groups by color. A child counts each group; the class counts all. All say the stem."),
        dict(prompt="Can you see other groups?", svg=flowerbox(3, 3, ca="#e85d9a", cb="#2f6fd1", s=70), a="“There are 3 here and 3 here. There are 6 in all.”",
             notes="ASK: 'Which groups can you see?' (pink and blue) Count each: 3 and 3. Count all: 6. SAY: 'The same 6, new groups.'"),
        dict(prompt="How many on each mat? How many in all?", svg=two_mats(3, 4, s=60, w=200, h=160), a="“There are 3 here and 4 here. There are 7 in all.”",
             notes="Put 2 mats on the carpet with real counters: 3 and 4. A child counts each mat, then pushes them together and counts all: 7."),
        dict(prompt="How many fish and starfish in all?", svg=tank(5, "fish", 3, "star", W=460, H=250, sa=40, sb=48),
             a="“There are 5 here and 3 here. There are 8 in all.”",
             notes="Count the fish: 5. Count the starfish: 3. Count all: 8. ASK: 'Did you count every one?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count each group. Circle how many in all.", svg=_w(side(two_mats(1, 3, s=48, w=140, h=120), _nums(3, 4, 5), gap=30)), a="4"),
        dict(stars=1, prompt="4 here and 1 here. Circle how many in all.", svg=_w(side(tank(4, "fish", 1, "fish", W=320, H=210, sa=54, sb=54, cb=PUR), _nums(4, 5, 6), gap=30)), a="5"),
        dict(stars=2, multistep=False, prompt="5 fish here. Draw 1 fish in the box. Circle how many in all.",
             svg=_w(side(tank(5, "fish", W=420, H=230, sa=44, blank=True), _nums(5, 6, 7), gap=30)), a="1 fish drawn in the box: 6 in all"),
        dict(stars=3, prompt="Count the flowers. Circle how many in all.", svg=_w(stack(flowerbox(3, 5, s=58), numcards([6, 7, 8], w=56, h=62, fs=44, gap=24, write=False), gap=18)), a="8 (3 and 5)"),
    ],
    exit=[
        dict(wide=True, prompt="2 here and 5 here. Circle how many in all.",
             svg=side(two_mats(2, 5, s=64, w=220, h=170), numcards([6, 7, 8], w=64, h=76, fs=50, gap=24, write=False), gap=40), work="",
             a="“2 and 5 make 7.” “There are 7 in all.”"),
    ],
)
L["warm4"] = [
    W("How many fingers?", hand(5, s=140), "5", "How many fingers?", "Number", "fluency"),
    W("Circle the double.", stack(_pair(die(2, s=70), die(1, s=70)), _pair(die(2, s=70), die(2, s=70)), gap=14), "the bottom pair (2 and 2)", "Circle the double.", "Number", "last week"),
    W("How many stones fill the pitcher? Circle.", side(jug(3, "stone", per=1, us=80, w=110, h=170), _nums(2, 3, 4), gap=24),
      "3", "How many stones fill the pitcher? Circle the number.", "Capacity", "last month"),
    W("Circle the <b>day</b> picture.", side(sky(False, s=130), sky(True, s=130), gap=30), "the picture on the right (the sun)", "Circle the day picture.", "Time", "last term"),
]
L["student_intro"] = "In this lesson we will put 2 groups together and find how many in all."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 9), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 9 · Combine 2 groups"
L["guide_url"] = "https://drive.google.com/file/d/1zqM6wcDdPjJVFwLDjpHm2vTHfr8sgmzk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We put 2 groups together and count all of them: “There are ___ here and ___ here. There are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> one group's count is not the whole. Count across both groups.</div>
<h4>Key model</h4><p>A fish tank with 2 groups; a ten frame in 2 colors.</p>
<h4>Avoid</h4><p>+ and = signs. Number sentences.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: fingers (fluency), doubles (last week), capacity (last month), day and night (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 7 fish.</li><li>See 4 dots without counting.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count one group to 8 reliably, combining will fail. Secure counting one group first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>group</b> = things together in one place</li><li><b>in all</b> = all of them</li><li><b>how many</b> = count them: the last number we say</li></ul>
<h4>Teacher words</h4><ul><li>“How many are in each group?”</li><li>“How many are there in all?”</li><li>“Can you see any other groups?”</li></ul>
<h4>Routine</h4><p>Find the groups, count each group, count all of them, say the stem.</p>
<h4>Resources</h4><p>2 mats or hoops, counters, toy fish or shells, picture cards with 2 groups.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Small fish and big fish: 4 and 4, 8 in all.</li><li>Shells: 2 and 3, 5 in all.</li></ol>
<h4>Watch for</h4><ul><li><b>Gives one group's count:</b> “That is one group. How many in all now?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Flowers 2 and 4, then 3 and 3; mats 3 and 4; fish and starfish 5 and 3.</p>
<h4>Watch for</h4><ul><li><b>Guesses:</b> “Check by counting in ones. Then say the stem.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and 2 mats on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: count each group, count all. Leave drawing (★★) and the flower box (★★★) until counting across both groups is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, say it)</h4><ul><li>2 counters and 5 counters: “2 and 5 make 7.”</li><li>If time: “There are 4 here and 3 here. How many in all?” (7)</li></ul>
<h4>Show call</h4><p>Show 3 red and 2 yellow counters. “How many in each group? How many in all?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ here and ___ here. There are ___ in all.” “___ and ___ make ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 9 slides (fish tank, flower box) and picture cards, redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: show 5 fingers; count each dice; drop real stones in a pitcher; look out of the window.")
L["learn_guide"] = _gd(intro="In this lesson we will put 2 groups together and find how many in all.",
                       point="Count each group, then count all of them.",
                       ell="Pre-teach 3 words: group (circle a group with your hand), in all (gather 2 piles into your arms), how many (open hands).",
                       student="“There are ___ here and ___ here. There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects on 2 mats; push the mats together before counting all.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the fish. How many?", steps=["Touch each fish.", "Count: 1 to 7.", "Say: “There are 7.”"],
            tools=[{"k": "counters", "n": 7, "color": "red"}],
            point="Count to 7. Touch each fish once: one number for each fish. The last number is how many.", say="“How many are here? How do you know?”", ell="Frame: “There are 7 fish.”",
            tier2="Put a counter on each fish.",
            watch="Skipping a fish. Response: “One touch, one number. Put a counter on each fish so none is missed.”",
            stuck="Gate: if counting one group to 8 is not secure, count one group with real objects first."),
        _gd(intro="In this problem we see 4 dots without counting.", steps=["Look at the dots.", "See the shape: 4.", "Say: “4.”"],
            tools=[{"k": "counters", "n": 4, "color": "red"}],
            point="We can see small groups without counting. 4 dots make a square shape.", say="“How many? Do not count. How did you see it?”", ell="Frame: “I see 4.”",
            tier2="Flash real dice for 2, 3 and 4.",
            watch="Counting each dot. Response: “Look at the shape. 2 and 2. A square is 4.”"),
    ],
    ido=[
        _gd(intro="In this problem we count 2 groups of fish.", steps=["Count the small fish: 4.", "Count the big fish: 4.", "Count all: 8.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}, {"k": "tenframe", "count": 8}],
            point="Count each group, then all of them. In all means both groups together: 4 and 4 make 8.", say="“How many in all? How do you know?”", student="“There are 4 here and 4 here. There are 8 in all.”",
            ell="Point here, point here, then sweep: “in all”.", tier2="Put a counter on each fish, then count the counters.",
            watch="Saying 4. Response: “That is one group. In all means both groups. Count all of them.”"),
        _gd(intro="In this problem we count 2 groups of shells.", steps=["Count the yellow shells: 2.", "Count the pink shells: 3.", "Count all: 5.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 5, "parts": [2, 3]}],
            point="2 and 3 make 5. We put the 2 groups together to find the whole.", say="“How many in each group? How many in all?”", student="“There are 2 here and 3 here. There are 5 in all.”",
            ell="Frame: “There are ___ here.”", tier2="Use real shells on 2 mats.",
            watch="Counting a shell twice. Response: “Touch each one once. Move it as you count.”"),
    ],
    wedo=[
        _gd(intro="In this problem we count 2 groups of flowers.", steps=["Count the orange flowers: 2.", "Count the purple flowers: 4.", "Count all: 6.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [2, 4]}],
            point="2 and 4 make 6. Count on from the first group: 2 ... 3, 4, 5, 6.", say="“How many in all? Why do we keep counting?”", student="“There are 2 here and 4 here. There are 6 in all.”",
            ell="Frame: “There are ___ in all.”", tier2="Count with a finger along the box.",
            watch="Starting again at each group and saying 4. Response: “The first 2 are counted. Keep counting: 3, 4, 5, 6.”"),
        _gd(intro="In this problem we find other groups.", steps=["Find the pink flowers: 3.", "Find the blue flowers: 3.", "Count all: 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="The same 6 flowers can show new groups: 3 and 3. It is still 6, because the flowers did not change.", say="“Can you see any other groups? Is it still 6? How do you know?”", student="“There are 3 here and 3 here. There are 6 in all.”",
            ell="Point to each group by color.", tier2="Cover one group, count, then the other.",
            watch="Counting one color only. Response: “That is one group. All of them is the whole. Count all of them.”"),
        _gd(intro="In this problem we count 2 mats.", steps=["Count the first mat: 3.", "Count the second mat: 4.", "Push them together.", "Count all: 7."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [3, 4]}, {"k": "tenframe", "count": 7}],
            point="3 and 4 make 7. Both mats together are the whole.", say="“How many on each mat? How many in all?”", student="“There are 3 here and 4 here. There are 7 in all.”",
            ell="Frame: “There are ___ here and ___ here.”", tier2="Real counters on real mats.",
            watch="Giving the bigger group's count. Response: “That is one mat. In all is both mats. Count both.”"),
        _gd(intro="In this problem we count fish and starfish.", steps=["Count the fish: 5.", "Count the starfish: 3.", "Count all: 8."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}, {"k": "tenframe", "count": 8}],
            point="5 fish and 3 starfish make 8. Different things can be counted together.", say="“Did you count every one? How do you know?”", student="“There are 5 here and 3 here. There are 8 in all.”",
            ell="Frame: “There are ___ in all.”", tier2="Put a counter on each one as you count.",
            watch="Losing track across the groups. Response: “Count the fish: 5. Keep going on the starfish: 6, 7, 8.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count 2 mats and find how many in all.", steps=["Count the first mat: 1.", "Count the second mat: 3.", "Count all: 4.", "Circle 4."],
            tools=[{"k": "partwhole", "whole": 4, "parts": [1, 3]}],
            point="1 and 3 make 4. In all means both mats, so we count every counter.", ell="Frame: “There are 4 in all.”", tier2="Put real counters on 2 mats.",
            tell="“Count all of them.”",
            watch="Circling 3. Response: “That is one mat. Count again, both mats. Touch each one once.”"),
        _gd(intro="In this problem we count 4 fish and 1 fish.", steps=["Count each group: 4 and 1.", "Count all: 5.", "Circle 5."],
            tools=[{"k": "partwhole", "whole": 5, "parts": [4, 1]}],
            point="4 and 1 make 5. The whole is both groups.", ell="Frame: “There are 4 here and 1 here.”", tier2="Put a counter on each fish.",
            tell="“Count both groups.”",
            watch="Circling 4. Response: “That is one group. Touch each fish once. Did you miss one?”"),
        _gd(intro="In this problem we draw 1 fish and count all.", steps=["Count the fish: 5.", "Draw 1 fish in the box.", "Count all: 6.", "Circle 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [5, 1]}],
            point="★★ Draw 1 fish to make a second group. 5 and 1 make 6.", ell="Frame: “There are 6 in all.”", tier2="Put 1 real counter on the right first.",
            tell="“Draw just 1.”",
            watch="Drawing 6 fish. Response: “There are 5 already. Draw 1. Then count all.”"),
        _gd(intro="In this problem we count 2 groups of flowers.", steps=["Count the orange flowers: 3.", "Count the purple flowers: 5.", "Count all: 8.", "Circle 8."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [3, 5]}],
            point="★★★ 3 and 5 make 8. Count both groups.", ell="Frame: “There are 8 in all.”", tier2="Count with a finger along the box.",
            tell="“Count all the flowers.”",
            watch="Circling 5. Response: “That is one group. In all means all. Count all.”", reveals="Counts across both groups to 8. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we count 2 groups.", steps=["Count the first mat: 2.", "Count the second mat: 5.", "Count all: 7.", "Say: “2 and 5 make 7.”"],
            tools=[{"k": "partwhole", "whole": 7, "parts": [2, 5]}],
            point="Combine 2 groups and say the whole: the parts together make the whole.", reveals="Says “2 and 5 make 7”. Note who gives one group's count or counts a group twice.",
            ell="Frame: “___ and ___ make ___.”", tier2="Allow real counters.",
            watch="Saying 5. Note it; do not correct during the exit ticket."),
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


def _two(a, b, what="counters"):
    return _S(["Put 2 mats on the table.", f"Put {a} {what} on one mat and {b} on the other.", f"Push the mats together. Count all: {a + b}."],
              [f"Show {a} red and {b} yellow dots in a ten frame.", f"Count every dot: {a + b}."], f"“{a} and {b} make {a + b}. There are {a + b} in all.”",
              [{"k": "partwhole", "whole": a + b, "parts": [a, b]}, {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}])


_add26(L, {
    "prereq": [
        (None, None, _S(["Put a counter on each fish.", "Move each one as you count: 1 to 7."], ["Point to each fish in the picture.", "The last number is how many: 7."],
                        "“One number for each fish. The last number tells how many: 7.”", [{"k": "objects", "kind": "fish", "n": 7}, {"k": "tenframe", "count": 7}])),
        (None, None, _S(["Make 4 dots with counters: 2 on top, 2 below.", "Cover them. Lift your hand for a second. Say how many."], ["Look at the dice: a square of dots.", "2 and 2: 4."],
                        "“2 and 2 make a square: 4. We see it without counting.”", [{"k": "dotcards", "n": 4, "flash": 2}, {"k": "dice", "n": 1, "value": 4}])),
    ],
    "ido": [(None, None, _two(4, 4, "toy fish")), (None, None, _two(2, 3, "shells"))],
    "wedo": [(None, None, _two(2, 4, "flowers")), (None, None, _two(3, 3, "flowers")), (None, None, _two(3, 4)), (None, None, _two(5, 3, "counters (fish and stars)"))],
    "youdo": [(None, None, _two(1, 3)), (None, None, _two(4, 1, "toy fish")), (None, None, _two(5, 1, "toy fish")), (None, None, _two(3, 5, "flowers"))],
    "exit": [(None, None, _two(2, 5))],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each.", "The last number is how many: 5."],
          point="One hand has 5 fingers. The last number we say tells how many.", ell="Frame: “There are 5 fingers.”", tier2="Show your own hand. Count the fingers.",
          watch="Missing the thumb. Response: “The thumb counts too.”", tools=[{"k": "fingers", "n": 5}],
          support=_S(["Hold up 1 hand.", "Touch each finger and count: 1 to 5."], ["Draw around your hand.", "Number each finger."],
                     "“1 hand is 5 fingers.”", [{"k": "fingers", "n": 5}, {"k": "dotcards", "n": 5}])),
    _gd26(intro="In this box we find the double.", steps=["Look at each pair of dice.", "Find 2 dice that are the same.", "Circle 2 and 2."],
          point="A double is 2 groups that are the same: 2 and 2.", ell="Frame: “2 and 2 is a double.”", tier2="Put counters on each dice.",
          watch="Circling 2 and 1. Response: “Are they the same?”", tools=[{"k": "dice", "n": 2, "values": [2, 2], "doubles": True}],
          support=_S(["Make 2 dots and 2 dots with counters.", "Make 2 dots and 1 dot.", "Which pair is the same?"], ["Draw a line from each dot to a dot on the other dice.", "None left over: a double."],
                     "“Same on both sides: a double.”", [{"k": "dice", "n": 2, "values": [2, 2], "doubles": True}, {"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}])),
    _gd26(intro="In this box we count how many stones fill the pitcher.", steps=["Look at the pitcher.", "Count the stones: 3.", "Circle 3."],
          point="We count the stones that fill the pitcher: 3 stones.", ell="Frame: “3 stones fill the pitcher.”", tier2="Drop real stones in a cup and count.",
          watch="Circling 4. Response: “Touch each stone once.”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}, {"k": "counters", "n": 3}],
          support=_S(["Drop stones into a small cup until it is full.", "Tip them out and count: 3."], ["Point to each stone in the picture.", "Count: 3."],
                     "“3 stones fill the pitcher.”", [{"k": "counters", "n": 3}])),
    _gd26(intro="In this box we find the day picture.", steps=["Look at the 2 pictures.", "Find the sun.", "Circle the day picture."],
          point="In the day we see the sun. At night we see the moon.", ell="Frame: “This is day. I see the sun.”", tier2="Look out of the window.",
          watch="Circling the moon. Response: “What do we see in the day?”", tools=[{"k": "clock", "time": "10:00", "digital": False}],
          support=_S(["Hold up a sun card and a moon card.", "Say: “day” for the sun, “night” for the moon."], ["Point to the sun.", "Circle the picture with the sun."],
                     "“Sun is day. Moon is night.”", [{"k": "clock", "time": "10:00", "digital": False}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_M = lambda a, c, kind="counter": b.MAT(a + c, [a, c], kind=kind, start="parts")
_P = lambda a, c: b.PW(a + c, [a, c])
_TF = lambda a, c: b.TF(a, c)
_TOG = lambda scene, item, a, c: b.SM(scene, item, a, c, "together", show="pictures")
set_best(L, {
    "warm": [
        [b.FG(5), b.DC(5, "dice"), b.CM(5, "counter", "line")],
        [b.DI(2, 2, doubles=True), b.DC(4, "domino", parts=[2, 2]), b.ML(2, 2)],
        [b.POUR(["cup", "jug"], [0, 0], mode="scoops", scoop="stone"), b.JUG(1, 0), b.CN(3)],
        [b.SEQ("day and night", 2, ask="day"), {"k": "clock", "time": "10:00", "digital": False}],
    ],
    "prereq": [
        [b.CM(7, "fish", "scatter"), b.OB("fish", 7), b.TF(7)],
        [b.FD(4, "dice"), b.DC(4, "dice", flash=2), b.DI(4)],
    ],
    "ido": [
        [_M(4, 4, "fish"), _P(4, 4), _TF(4, 4)],
        [_M(2, 3), _P(2, 3), _TF(2, 3)],
    ],
    "wedo": [
        [_M(2, 4, "flower"), _P(2, 4), _TF(2, 4)],
        [_P(3, 3), _TF(3, 3), b.DC(6, "dice", parts=[3, 3])],
        [_M(3, 4), _P(3, 4), _TF(3, 4)],
        [_TOG("beach", "fish", 5, 3), _P(5, 3), _TF(5, 3)],
    ],
    "youdo": [
        [_P(1, 3), _TF(1, 3), _M(1, 3)],
        [_P(4, 1), _TF(4, 1), b.FG(5)],
        [_TOG("pond", "fish", 5, 1), _P(5, 1), _TF(5, 1)],
        [_P(3, 5), _TF(3, 5), _M(3, 5, "flower")],
    ],
    "exit": [
        [_P(2, 5), _M(2, 5), _TF(2, 5)],
    ],
})
_DF = lambda a, c: b.DC(a + c, "frame", parts=[a, c])
set_support_tools(L, {
    "warm": [(b.FG(5), b.DC(5, "dice")), (b.DI(2, 2, doubles=True), b.DC(4, "domino", parts=[2, 2])),
             (b.POUR(["cup"], [0], mode="scoops", scoop="stone"), b.CN(3)), (b.SEQ("day and night", 2, ask="day"), {"k": "clock", "time": "10:00", "digital": False})],
    "prereq": [(b.CM(7, "fish", "scatter"), b.TF(7)), (b.FD(4, "dice"), b.DI(4))],
    "ido": [(_M(4, 4, "fish"), _DF(4, 4)), (_M(2, 3), _DF(2, 3))],
    "wedo": [(_M(2, 4, "flower"), _DF(2, 4)), (_M(3, 3, "flower"), _DF(3, 3)), (_M(3, 4), _DF(3, 4)), (_M(5, 3), _DF(5, 3))],
    "youdo": [(_M(1, 3), _DF(1, 3)), (_M(4, 1, "fish"), _DF(4, 1)), (_M(5, 1, "fish"), _DF(5, 1)), (_M(3, 5, "flower"), _DF(3, 5))],
    "exit": [(_M(2, 5), _DF(2, 5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fingers', 'n': 5}),
        dict(mode='point', prompt='Point to the double.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom pair (2 and 2)', tool={'k': 'dice', 'n': 2, 'values': [2, 2], 'doubles': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many stones.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='point', prompt='Point to the day picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the sun)', tool={'k': 'clock', 'time': '10:00', 'digital': False}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'fish', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'flash': 2}),
    ],
    "ido": [
        dict(mode='say', prompt='How many in all?', frame='There are 4 here and 4 here. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “There are 4 here and 4 here. There are 8 in all.”', tool={'k': 'partmat', 'whole': 8, 'parts': [4, 4], 'start': 'parts', 'kind': 'fish'}),
        dict(mode='say', prompt='How many in all?', frame='There are 2 here and 3 here. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “There are 2 here and 3 here. There are 5 in all.”', tool={'k': 'partmat', 'whole': 5, 'parts': [2, 3], 'start': 'parts', 'kind': 'counter'}),
    ],
    "wedo": [
        dict(mode='say', prompt='How many in all?', frame='There are 2 here and 4 here. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “There are 2 here and 4 here. There are 6 in all.”', tool={'k': 'partmat', 'whole': 6, 'parts': [2, 4], 'start': 'parts', 'kind': 'flower'}),
        dict(mode='say', prompt='Can you see other groups?', frame='There are 3 here and 3 here. There are ___ in all.', correct_when='Says it (or points while the adult says it): “There are 3 here and 3 here. There are 6 in all.”', tool={'k': 'partwhole', 'whole': 6, 'parts': [3, 3]}),
        dict(mode='say', prompt='How many in all?', frame='There are 3 here and 4 here. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “There are 3 here and 4 here. There are 7 in all.”', tool={'k': 'partmat', 'whole': 7, 'parts': [3, 4], 'start': 'parts', 'kind': 'counter'}),
        dict(mode='say', prompt='How many fish and starfish in all?', frame='There are 5 here and 3 here. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “There are 5 here and 3 here. There are 8 in all.”', tool={'k': 'partwhole', 'whole': 8, 'parts': [5, 3]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'partwhole', 'whole': 4, 'parts': [1, 3]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'partwhole', 'whole': 5, 'parts': [4, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 1 fish drawn in the box: 6 in all', tool={'k': 'partwhole', 'whole': 6, 'parts': [5, 1]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8 (3 and 5)', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, 5]}),
    ],
    "exit": [
        dict(mode='say', prompt='How many in all?', frame='2 and 5 make ___.', correct_when='Points to it and says it (or points while the adult says it): “2 and 5 make 7.” “There are 7 in all.”', tool={'k': 'partwhole', 'whole': 7, 'parts': [2, 5]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
import svg  # noqa: E402
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402
_BLUE = "#2f6fd1"
_FT = 'font-family="Andika, sans-serif" font-weight="700"'


def _counted2(pic, xa, xb, a, c, fs=30):
    """the picture with each group's count under it, and a line under that: “a and c make ?” (the step children do)."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    body += f'<text x="{xa}" y="{h+36}" {_FT} font-size="{fs}" fill="{_BLUE}" text-anchor="middle">{a}</text>'
    body += f'<text x="{xb}" y="{h+36}" {_FT} font-size="{fs}" fill="{_BLUE}" text-anchor="middle">{c}</text>'
    body += f'<text x="{w/2-30}" y="{h+86}" {_FT} font-size="{fs}" text-anchor="end">{a} and {c} make</text>'
    body += (f'<rect x="{w/2-14}" y="{h+54}" width="44" height="44" rx="8" fill="white" stroke="{_BLUE}" stroke-width="3" stroke-dasharray="7 5"/>'
             f'<text x="{w/2+8}" y="{h+88}" {_FT} font-size="{fs}" fill="{_BLUE}" text-anchor="middle">?</text>')
    return svg._svg(w, h + 104, body)


# decision 7: a partly worked We Do 1 (the I Do type): each group is counted (3 and 2); children count all
add_problem(L, "wedo", dict(prompt="How many in each group? How many in all?",
                            svg=_counted2(tank(3, "fish", 2, "fish", W=460, H=250, sa=46, sb=46, cb=PUR), (20 + 460 * 0.45) / 2, (460 * 0.55 + 440) / 2, 3, 2),
                            a="“There are 3 here and 2 here. There are 5 in all.”",
                            notes="Partly worked: each group is counted: 3 orange fish and 2 purple fish. Children count all the fish. "
                                  "SAY: '3 here. 2 here. Now count all of them.' (5) All say: 'There are 3 here and 2 here. There are 5 in all.'"),
            dict(intro="In this problem we finish the last step.", point="Each group is counted: 3 and 2. Count all the fish: 5. 3 and 2 make 5.",
                 steps=["Read the counts: 3 here, 2 here.", "Children touch every fish and count all: 5.", "Say the stem."],
                 say="“3 here and 2 here. How many in all? Touch every fish.”", student="“There are 3 here and 2 here. There are 5 in all.”",
                 ell="Point here, point here, then sweep both hands: “in all”.", tier2="Put 3 and 2 counters on 2 mats. Push them together. Count all.",
                 watch="Saying 3 or 2 (one group). Response: “That is one group. In all means every fish.”",
                 stuck="Reteach the prerequisite: count a group to 5: touch each one once and say one number for each. The last number is how many.",
                 tools=[{"k": "partwhole", "whole": 5, "parts": [3, 2]}]),
            _two(3, 2, "toy fish"),
            best=[_M(3, 2, "fish"), _P(3, 2), _TF(3, 2)], tools=(_M(3, 2, "fish"), _DF(3, 2)),
            nopencil=dict(mode='say', prompt='How many in all?', frame='There are 3 here and 2 here. There are ___ in all.',
                          correct_when='Points to it and says it (or points while the adult says it): “There are 3 here and 2 here. There are 5 in all.”',
                          tool={'k': 'partwhole', 'whole': 5, 'parts': [3, 2]}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: count each group, circle how many in all (1 and 3, then 2 and 3, 4 and 2 new)
def _mats(a, c, nums, at):
    n = a + c
    prob = dict(stars=1, prompt="Count each group. Circle how many in all.", svg=_w(side(two_mats(a, c, s=48, w=140, h=120), _nums(*nums), gap=30)), a=f"{n}")
    note = dict(intro=f"In this problem we count 2 mats: {a} and {c}.", point=f"★ {a} and {c} make {n}. In all means both mats, so we count every counter.",
                steps=[f"Count the first mat: {a}.", f"Count the second mat: {c}.", f"Count all: {n}.", f"Circle {n}."],
                tell="“Count all of them.”", ell=f"Frame: “There are {n} in all.”", tier2="Put real counters on 2 mats.",
                watch=f"Circling {max(a, c)} (one mat). Response: “That is one group. Count every counter.”",
                stuck="Reteach the prerequisite: count a group to 6: touch each one once and say one number for each. The last number is how many.",
                tools=[{"k": "partwhole", "whole": n, "parts": [a, c]}])
    add_problem(L, "youdo", prob, note, _two(a, c), best=[_P(a, c), _TF(a, c), _M(a, c)], tools=(_M(a, c), _DF(a, c)),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=list(nums), answer=n,
                              correct_when=f'Points to or taps {n}: {n}', tool={'k': 'partwhole', 'whole': n, 'parts': [a, c]}),
                at=at)


_mats(2, 3, (4, 5, 6), 1)
_mats(4, 2, (5, 6, 7), 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_C = "Reteach the prerequisite: count a group to 8: touch each one once and say one number for each. The last number is how many."
_S5 = "Reteach the prerequisite: see small groups without counting: flash 2, 3 and 4 dots on dice cards. Say how many."
fill_teacher(L, {
    "prereq": [(None, None), (None, _S5)],
    "ido": [(None, _C), (None, _C)],
    "wedo": [(None, None), (None, _C), (None, "Reteach the prerequisite: sort by color: put the pink flowers in one hoop and the blue in another."), (None, _C), (None, _C)],
    "youdo": [(None, _C), (None, None), (None, None), (None, _C), (None, "Reteach the prerequisite: 1 more: put 5 counters down, add 1, count again."), (None, _C)],
    "exit": [("“How many here? How many here? How many in all?”", _C)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Circle how many in all" (all that fit beside the exit ticket)
