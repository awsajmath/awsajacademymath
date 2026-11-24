"""PK4 · Combine 2 groups (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 9: the teaching slides (how many fish can you see? how many in each
group? how many altogether? a fish tank with 4 small and 4 big fish, shells 2 and 3, a flower box 2 and 4, then 3 and 3;
"There are ___ here and ___ here. There are ___ altogether."; your turn: pictures with two groups to combine), the step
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
    ican="I can find how many altogether.",
    ccss="K.OA.A.1, K.OA.A.2",
    wrm="WRM Reception · Spring Block 3 · Step 9",
    warm_domains=["Number", "Number", "Capacity", "Time"],
    warm=[],
    prereq=[
        dict(q=f'Count the fish. How many?{V(line_of("fish", 7, s=52, gap=14))}', a="7", slide="Count the fish. How many?"),
        dict(q=f'How many dots? Do not count.{V(die(4, s=90))}', a="4", slide="How many dots? Do not count."),
    ],
    intro=dict(
        vocab=[("group", "things together in one place"), ("altogether", "all of them"), ("how many", "count them: the last number we say")],
        svg=tank(2, "fish", 4, "fish", W=400, H=220, sa=40, sb=40, cb=PUR),
        rule="Count each group. Then count all of them.",
        stem="There are ___ here and ___ here. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="How many in each group? How many altogether?", svg=tank(4, "fish", 4, "fish", W=460, H=250, sa=30, sb=52),
             a="“There are 4 here and 4 here. There are 8 altogether.”",
             notes="ASK: 'Where are the groups?' Point: small fish, big fish. Count the small fish: 4. Count the big fish: 4. "
                   "SAY: 'Now count all of them.' Count: 1 to 8. All say the stem. Show it on a ten frame: 4 yellow, 4 red."),
        dict(prompt="How many shells in each group? How many altogether?", svg=tank(2, "shell", 3, "shell", W=460, H=250, sa=52, sb=52, cb="#f6b8d0"),
             a="“There are 2 here and 3 here. There are 5 altogether.”",
             notes="Count the yellow shells: 2. The pink shells: 3. Count all: 5. All say the stem."),
    ],
    wedo=[
        dict(prompt="How many flowers in each group? How many altogether?", svg=flowerbox(2, 4, s=70), a="“There are 2 here and 4 here. There are 6 altogether.”",
             notes="Children find the 2 groups by color. A child counts each group; the class counts all. All say the stem."),
        dict(prompt="Can you see other groups?", svg=flowerbox(3, 3, ca="#e85d9a", cb="#2f6fd1", s=70), a="“There are 3 here and 3 here. There are 6 altogether.”",
             notes="ASK: 'Which groups can you see?' (pink and blue) Count each: 3 and 3. Count all: 6. SAY: 'The same 6, new groups.'"),
        dict(prompt="How many on each mat? How many altogether?", svg=two_mats(3, 4, s=60, w=200, h=160), a="“There are 3 here and 4 here. There are 7 altogether.”",
             notes="Put 2 mats on the carpet with real counters: 3 and 4. A child counts each mat, then pushes them together and counts all: 7."),
        dict(prompt="How many fish and starfish altogether?", svg=tank(5, "fish", 3, "star", W=460, H=250, sa=40, sb=48),
             a="“There are 5 here and 3 here. There are 8 altogether.”",
             notes="Count the fish: 5. Count the starfish: 3. Count all: 8. ASK: 'Did you count every one?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count each group. Circle how many altogether.", svg=_w(side(two_mats(1, 3, s=48, w=140, h=120), _nums(3, 4, 5), gap=30)), a="4"),
        dict(stars=1, prompt="4 here and 1 here. Circle how many altogether.", svg=_w(side(tank(4, "fish", 1, "fish", W=320, H=210, sa=54, sb=54, cb=PUR), _nums(4, 5, 6), gap=30)), a="5"),
        dict(stars=2, multistep=False, prompt="5 fish here. Draw 1 fish here. How many altogether?", svg=_w(tank(5, "fish", W=420, H=250, sa=62)), a="1 fish drawn on the right: 6 altogether"),
        dict(stars=3, prompt="Count the flowers. Circle how many altogether.", svg=_w(stack(flowerbox(3, 5, s=58), numcards([6, 7, 8], w=56, h=62, fs=44, gap=24, write=False), gap=18)), a="8 (3 and 5)"),
    ],
    exit=[
        dict(wide=True, prompt="2 here and 5 here. How many altogether?", svg=two_mats(2, 5, s=64, w=220, h=170), work="",
             a="“2 and 5 make 7.” “There are 7 altogether.”"),
    ],
)
L["warm4"] = [
    W("How many fingers?", hand(5, s=140), "5", "How many fingers?", "Number", "fluency"),
    W("Circle the double.", stack(_pair(die(2, s=70), die(1, s=70)), _pair(die(2, s=70), die(2, s=70)), gap=14), "the bottom pair (2 and 2)", "Circle the double.", "Number", "last week"),
    W("How many stones fill the jug? Circle.", side(jug(3, "stone", per=1, us=80, w=110, h=170), _nums(2, 3, 4), gap=24),
      "3", "How many stones fill the jug? Circle the number.", "Capacity", "last month"),
    W("Circle the <b>day</b> picture.", side(sky(False, s=130), sky(True, s=130), gap=30), "the picture on the right (the sun)", "Circle the day picture.", "Time", "last term"),
]
L["student_intro"] = "In this lesson we will put 2 groups together and find how many altogether."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 9), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 9 · Combine 2 groups"
L["guide_url"] = "https://drive.google.com/file/d/1zqM6wcDdPjJVFwLDjpHm2vTHfr8sgmzk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We put 2 groups together and count all of them: “There are ___ here and ___ here. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> one group's count is not the whole. Count across both groups.</div>
<h4>Key model</h4><p>A fish tank with 2 groups; a ten frame in 2 colors.</p>
<h4>Avoid</h4><p>+ and = signs. Number sentences.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: fingers (fluency), doubles (last week), capacity (last month), day and night (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 7 fish.</li><li>See 4 dots without counting.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count one group to 8 reliably, combining will fail. Secure counting one group first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>group</b> = things together in one place</li><li><b>altogether</b> = all of them</li><li><b>how many</b> = count them: the last number we say</li></ul>
<h4>Teacher words</h4><ul><li>“How many are in each group?”</li><li>“How many are there altogether?”</li><li>“Can you see any other groups?”</li></ul>
<h4>Routine</h4><p>Find the groups, count each group, count all of them, say the stem.</p>
<h4>Resources</h4><p>2 mats or hoops, counters, toy fish or shells, picture cards with 2 groups.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Small fish and big fish: 4 and 4, 8 altogether.</li><li>Shells: 2 and 3, 5 altogether.</li></ol>
<h4>Watch for</h4><ul><li><b>Gives one group's count:</b> “That is one group. How many altogether now?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Flowers 2 and 4, then 3 and 3; mats 3 and 4; fish and starfish 5 and 3.</p>
<h4>Watch for</h4><ul><li><b>Guesses:</b> “Check by counting in ones. Then say the stem.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and 2 mats on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: count each group, count all. Leave drawing (★★) and the flower box (★★★) until counting across both groups is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, say it)</h4><ul><li>2 counters and 5 counters: “2 and 5 make 7.”</li><li>If time: “There are 4 here and 3 here. How many altogether?” (7)</li></ul>
<h4>Show call</h4><p>Show 3 red and 2 yellow counters. “How many in each group? How many altogether?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ here and ___ here. There are ___ altogether.” “___ and ___ make ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 9 slides (fish tank, flower box) and picture cards, redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: show 5 fingers; count each dice; drop real stones in a jug; look out of the window.")
L["learn_guide"] = _gd(intro="In this lesson we will put 2 groups together and find how many altogether.",
                       point="Count each group, then count all of them.",
                       ell="Pre-teach 3 words: group (circle a group with your hand), altogether (gather 2 piles into your arms), how many (open hands).",
                       student="“There are ___ here and ___ here. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects on 2 mats; push the mats together before counting all.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the fish. How many?", steps=["Touch each fish.", "Count: 1 to 7.", "Say: “There are 7.”"],
            tools=[{"k": "counters", "n": 7, "color": "red"}],
            point="Count to 8. Touch each fish once: one number for each fish. The last number is how many.", say="“How many are here? How do you know?”", ell="Frame: “There are 7 fish.”",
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
            point="Count each group, then all of them. Altogether means both groups together: 4 and 4 make 8.", say="“How many altogether? How do you know?”", student="“There are 4 here and 4 here. There are 8 altogether.”",
            ell="Point here, point here, then sweep: “altogether”.", tier2="Put a counter on each fish, then count the counters.",
            watch="Saying 4. Response: “That is one group. Altogether means both groups. Count all of them.”"),
        _gd(intro="In this problem we count 2 groups of shells.", steps=["Count the yellow shells: 2.", "Count the pink shells: 3.", "Count all: 5.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 5, "parts": [2, 3]}],
            point="2 and 3 make 5. We put the 2 groups together to find the whole.", say="“How many in each group? How many altogether?”", student="“There are 2 here and 3 here. There are 5 altogether.”",
            ell="Frame: “There are ___ here.”", tier2="Use real shells on 2 mats.",
            watch="Counting a shell twice. Response: “Touch each one once. Move it as you count.”"),
    ],
    wedo=[
        _gd(intro="In this problem we count 2 groups of flowers.", steps=["Count the orange flowers: 2.", "Count the purple flowers: 4.", "Count all: 6.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [2, 4]}],
            point="2 and 4 make 6. Count on from the first group: 2 ... 3, 4, 5, 6.", say="“How many altogether? Why do we keep counting?”", student="“There are 2 here and 4 here. There are 6 altogether.”",
            ell="Frame: “There are ___ altogether.”", tier2="Count with a finger along the box.",
            watch="Starting again at each group and saying 4. Response: “The first 2 are counted. Keep counting: 3, 4, 5, 6.”"),
        _gd(intro="In this problem we find other groups.", steps=["Find the pink flowers: 3.", "Find the blue flowers: 3.", "Count all: 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="The same 6 flowers can show new groups: 3 and 3. It is still 6, because the flowers did not change.", say="“Can you see any other groups? Is it still 6? How do you know?”", student="“There are 3 here and 3 here. There are 6 altogether.”",
            ell="Point to each group by color.", tier2="Cover one group, count, then the other.",
            watch="Counting one color only. Response: “That is one group. All of them is the whole. Count all of them.”"),
        _gd(intro="In this problem we count 2 mats.", steps=["Count the first mat: 3.", "Count the second mat: 4.", "Push them together.", "Count all: 7."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [3, 4]}, {"k": "tenframe", "count": 7}],
            point="3 and 4 make 7. Both mats together are the whole.", say="“How many on each mat? How many altogether?”", student="“There are 3 here and 4 here. There are 7 altogether.”",
            ell="Frame: “There are ___ here and ___ here.”", tier2="Real counters on real mats.",
            watch="Giving the bigger group's count. Response: “That is one mat. Altogether is both mats. Count both.”"),
        _gd(intro="In this problem we count fish and starfish.", steps=["Count the fish: 5.", "Count the starfish: 3.", "Count all: 8."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}, {"k": "tenframe", "count": 8}],
            point="5 fish and 3 starfish make 8. Different things can be counted together.", say="“Did you count every one? How do you know?”", student="“There are 5 here and 3 here. There are 8 altogether.”",
            ell="Frame: “There are ___ altogether.”", tier2="Put a counter on each one as you count.",
            watch="Losing track across the groups. Response: “Count the fish: 5. Keep going on the starfish: 6, 7, 8.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count 2 mats and find how many altogether.", steps=["Count the first mat: 1.", "Count the second mat: 3.", "Count all: 4.", "Circle 4."],
            tools=[{"k": "partwhole", "whole": 4, "parts": [1, 3]}],
            point="1 and 3 make 4. Altogether means both mats, so we count every counter.", ell="Frame: “There are 4 altogether.”", tier2="Put real counters on 2 mats.",
            tell="“Count all of them.”",
            watch="Circling 3. Response: “That is one mat. Count again, both mats. Touch each one once.”"),
        _gd(intro="In this problem we count 4 fish and 1 fish.", steps=["Count each group: 4 and 1.", "Count all: 5.", "Circle 5."],
            tools=[{"k": "partwhole", "whole": 5, "parts": [4, 1]}],
            point="4 and 1 make 5. The whole is both groups.", ell="Frame: “There are 4 here and 1 here.”", tier2="Put a counter on each fish.",
            tell="“Count both groups.”",
            watch="Circling 4. Response: “That is one group. Touch each fish once. Did you miss one?”"),
        _gd(intro="In this problem we draw 1 fish and count all.", steps=["Count the fish: 5.", "Draw 1 fish on the right.", "Count all: 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [5, 1]}],
            point="★★ Draw 1 fish to make a second group. 5 and 1 make 6.", ell="Frame: “There are 6 altogether.”", tier2="Put 1 real counter on the right first.",
            tell="“Draw just 1.”",
            watch="Drawing 6 fish. Response: “There are 5 already. Draw 1. Then count all.”"),
        _gd(intro="In this problem we count 2 groups of flowers.", steps=["Count the orange flowers: 3.", "Count the purple flowers: 5.", "Count all: 8.", "Circle 8."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [3, 5]}],
            point="★★★ 3 and 5 make 8. Count both groups.", ell="Frame: “There are 8 altogether.”", tier2="Count with a finger along the box.",
            tell="“Count all the flowers.”",
            watch="Circling 5. Response: “That is one group. Altogether means all. Count all.”", reveals="Counts across both groups to 8. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we count 2 groups.", steps=["Count the first mat: 2.", "Count the second mat: 5.", "Count all: 7.", "Say: “2 and 5 make 7.”"],
            tools=[{"k": "partwhole", "whole": 7, "parts": [2, 5]}],
            point="Combine 2 groups and say the whole: the parts together make the whole.", reveals="Says “2 and 5 make 7”. Note who gives one group's count or counts a group twice.",
            ell="Frame: “___ and ___ make ___.”", tier2="Allow real counters.",
            watch="Saying 5. Note it; do not correct during the exit ticket."),
    ],
)
