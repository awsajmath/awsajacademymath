"""PK4 · Give instructions to build (Summer Block 5).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 7: the teaching slides (a leader and a builder with
matching farm sets and a screen between them: "The hay is next to the fence.", "The cow is under the tree.", "The sheep is
inside the fence.", "The hen is on top of the hay.", "The horse is in front of the sheep."; Your turn: matching sets of
small-world animals, the leader gives instructions), the step page (notes and guidance, key questions, sentence stems
"I have put the ___ behind / in front of / next to the ___." and "Next, you need to ___.", adult-led activities: matching
sets, a plan of a model built one brick at a time, Gonna Build a House, If I Built a House) and its Guide D teaching guide.
All pictures are drawn for this lesson."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (apart, one, choose, frame, side, stack, line_of, grid_of, dice, pos, INK, BLU)
from defs._pk_b2 import two_plates
from defs._pk_b9d import farm, screen_pair, hay_mini, ctower, pencil_h, RED, YEL, GRN

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)
FW = lambda s: frame(s, pad=8, write=True)


def _dom(a, b, s=78):
    """two dice faces, one above the other, in one domino frame."""
    return F(stack(dice(a, s=s), dice(b, s=s), gap=8))


# the leader's scene and the builder's scene, small, with a screen between
def _pair(lead, build):
    return screen_pair(farm(lead, W=440, H=250, s=72), farm(build, W=440, H=250, s=72))


HAY = ("hay", "next_fence")

L = dict(
    id="PK_Give_instructions_to_build", warm_h=30, check_h=46,
    tools=["objects", "position", "cube", "counters"],
    grade="PK4",
    title="Give instructions to build",
    ican="I can tell a friend where to put things.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Summer Block 5 · Step 7",
    warm_domains=["Number", "Length"],
    warm=[
        dict(low=dict(q=f'Count the apples.{V(grid_of("apple", 6, per=3, s=66, gap=18))}', a="6", slide="Count the apples."),
             high=dict(q=f'Circle the <b>longer</b> pencil.{V(stack(F(pencil_h(320)), F(pencil_h(200, RED)), gap=20))}', a="the blue pencil (on top)", slide="Circle the longer pencil.")),
        dict(low=dict(q=f'Circle the <b>double</b>.{V(side(_dom(3, 3), _dom(3, 2), gap=40))}', a="3 and 3 (the left domino)", slide="Circle the double."),
             high=dict(q=f'Circle the plates that are <b>fair</b>.{V(stack(F(two_plates(3, 3, "apple", s=50, pw=170)), F(two_plates(4, 2, "apple", s=50, pw=170)), gap=16))}', a="3 and 3 (on top)", slide="Circle the plates that are fair.")),
    ],
    prereq=[
        dict(q=f'Circle the cat <b>under</b> the table.{V(side(F(pos("cat", "on", "table", W=210, H=170)), F(pos("cat", "under", "table", W=210, H=170)), gap=24))}',
             a="the second picture (the cat is under the table)", slide="Circle the cat under the table."),
        dict(q=f'Look at the yellow card. Circle the tower that is the <b>same</b>.{V(apart(frame(ctower([BLU, RED, YEL], s=46), pad=10, fill="#fff7d6"), side(F(ctower([RED, BLU, YEL], s=46)), F(ctower([BLU, RED, YEL], s=46)), gap=26)))}',
             a="the tower on the right (blue, red, yellow)", slide="Look at the yellow card. Circle the tower that is the same."),
    ],
    intro=dict(
        vocab=[("instruction", "words that tell someone what to do"), ("next to", "at the side of"), ("on top of", "up on it")],
        svg=farm([HAY, ("cow", "under_tree"), ("hen", "on_hay")], W=520, H=270, s=80),
        rule="Say the position word. Your friend cannot see.",
        stem="I have put the ___ next to the ___.",
    ),
    ido=[
        dict(prompt="Show the hay next to the fence.", svg=_pair([HAY], [HAY]),
             a="The builder puts the hay next to the fence. “I have put the hay next to the fence.”",
             notes="Put a screen between two matching farm sets. SAY: 'I can't see your farm. I say where.' Place the hay. SAY: 'I have put the hay next to the fence.' "
                   "The builder places theirs. Lift the screen: 'Same!' All say the stem."),
        dict(prompt="Show the cow under the tree.", svg=_pair([HAY, ("cow", "under_tree")], [HAY]),
             a="The builder puts the cow under the tree.",
             notes="SAY: 'Next, you need to put the cow under the tree.' Wait. The builder places the cow. Do not point over the screen. "
                   "Lift the screen and check: 'Is the cow under the tree? Same or different?'"),
    ],
    wedo=[
        dict(prompt="Show the sheep inside the fence.", svg=_pair([HAY, ("cow", "under_tree"), ("sheep", "in_pen")], [HAY, ("cow", "under_tree")]),
             a="The sheep goes inside the fence. “Next, you need to put the sheep inside the fence.”",
             notes="A child is the leader. They place the sheep and say the stem. The class is the builder. "
                   "ASK: 'Where is the sheep?' Children answer with the position word. Lift the screen and compare."),
        dict(prompt="Show the hen on top of the hay.", svg=_pair([HAY, ("cow", "under_tree"), ("sheep", "in_pen"), ("hen", "on_hay")], [HAY, ("cow", "under_tree"), ("sheep", "in_pen")]),
             a="The hen goes on top of the hay.",
             notes="A new leader places the hen. Prompt: 'Say the position word: on top of.' The builder places it. "
                   "Lift the screen: 'Same or different?'"),
        dict(prompt="Compare the farms. Explain: same or different?",
             svg=side(F(farm([HAY, ("cow", "under_tree")], W=440, H=250, s=72)), F(farm([HAY, ("cow", "next_tree")], W=440, H=250, s=72)), gap=24),
             a="Different: the cow is next to the tree, not under the tree. Say it clearly: “The cow is under the tree.”",
             notes="Lift the screen on two finished farms. ASK: 'Are they the same?' Children point to the cow. "
                   "SAY: 'The leader said by the tree. That was not clear. Say it a clearer way.' Chorus: 'The cow is under the tree.'"),
        dict(prompt="Show my tower. Listen to each step.", svg=side(ctower([BLU, RED, YEL], s=70), ctower([BLU, None, None], s=70), gap=80),
             a="blue at the bottom, red on top of the blue, yellow on top of the red",
             notes="Hide your tower. SAY one step at a time: 'Put the blue cube down. Next, you need to put the red cube on top of the blue cube.' Wait. "
                   "'Next, put the yellow cube on top of the red cube.' Show your tower: 'Same?' Then a child gives the instructions."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cow under the tree.",
             svg=stack(F(farm([HAY, ("cow", "under_tree")], W=440, H=240, s=74)), F(farm([HAY, ("cow", "next_tree")], W=440, H=240, s=74)), gap=18),
             a="the top picture (the cow is under the tree)"),
        dict(stars=1, prompt="Draw a hen on top of the hay.", svg=_w(hay_mini("sheep", "next", W=330, H=600, s=124)),
             a="a hen drawn on top of the hay"),
        dict(stars=2, prompt="Circle the dog in front of the hay.",
             svg=stack(F(hay_mini("dog", "behind", W=240, H=210, s=96)), F(hay_mini("dog", "front", W=240, H=210, s=96)), gap=18),
             a="the bottom picture (the dog is in front of the hay)"),
        dict(stars=3, prompt="Compare the 2 farms. Circle what is different.",
             svg=stack(F(farm([HAY, ("cow", "under_tree"), ("sheep", "in_pen"), ("hen", "on_hay")], W=380, H=300, s=66)),
                       F(farm([HAY, ("cow", "under_tree"), ("sheep", "in_pen"), ("hen", "front_hay")], W=380, H=300, s=66)), gap=18),
             a="the hen: it is on top of the hay on top, in front of the hay on the bottom"),
    ],
    exit=[
        dict(wide=True, prompt="1. Explain where the sheep goes. 2. Show the hen on the hay.",
             svg=side(farm([HAY], W=520, H=270, s=84), stack(one("sheep", 96), one("hen", 96), gap=16), gap=40), work="",
             a="a clear instruction with a position word (e.g. “Put the sheep inside the fence.”); places the hen on top of the hay"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Sum B5 Step 7), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 7 · Give instructions to build"
L["guide_url"] = "https://drive.google.com/file/d/1JbFIf_shdkL9UIMJc5Qfl2degsn3CIvy/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children give and follow one-step instructions with a position word, so a friend can build the same scene without seeing it: “I have put the ___ next to the ___.”</p>
<div class="dnm"><b>Do not miss:</b> the builder cannot see. The position word carries the whole message. One instruction, then wait.</div>
<h4>Key model</h4><p>Two matching small-world farm sets with a screen between them. Lift the screen to check: same or different?</p>
<h4>Avoid</h4><p>Writing instructions. Pointing over the screen. Moving on if position words are still shaky (go back to Describe positions).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, length, doubles, sharing.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the cat under the table (position words).</li><li>Find the tower that is the same (copy a model you can see).</li></ul>
<div class="dnm"><b>Gate:</b> if under, on top of, next to and inside are not secure, rehearse them with real objects before you put a screen between children.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>instruction</b> = words that tell someone what to do</li><li><b>next to</b> = at the side of</li><li><b>on top of</b> = up on it</li></ul>
<h4>Teacher words</h4><ul><li>“How will you make the models the same?”</li><li>“What instruction do you need to give?”</li><li>“What do you need to do next?”</li></ul>
<h4>Routine</h4><p>Leader places one thing, says the stem, waits. Builder places it. Lift the screen: same or different?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Screen up. “The hay is next to the fence.” Builder places it.</li><li>“Next, you need to put the cow under the tree.” Wait, then check.</li></ol>
<h4>Watch for</h4><ul><li><b>Points or says “there”:</b> “I can't see. Say the position word.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Children lead: sheep inside the fence, hen on top of the hay. Lift the screen on two farms: what is different? Then build a cube tower from spoken instructions.</p>
<h4>Watch for</h4><ul><li><b>Gives 3 moves at once:</b> “One instruction, then wait. What do you need to do next?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Small-world animals on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: follow one instruction with a position word. Leave in front of (★★) and spot the difference (★★★) until on, under and inside are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>“Give me one instruction to put the sheep somewhere.” Child uses a position word.</li><li>Teacher says: “Put the hen on top of the hay.” Child places it.</li></ul>
<h4>Show call</h4><p>Lift the screen on two finished scenes. “Are they the same? Which instruction was hard to follow? How could we say it more clearly?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I have put the ___ next to the ___.” “Next, you need to ___.”</p><h4>Support</h4><p>Real small-world animals: place the animal first, then circle or draw.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 5 Step 7 slides and adult-led ideas (matching sets of small-world animals, a plan of a model built one brick at a time, the song Gonna Build a House, If I Built a House). Materials: 2 matching farm sets (tree, fence, hay, cow, sheep, hen), a screen (a big book or board), multilink cubes.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each apple; lay 2 real pencils side by side; hold up fingers for each dice; count each plate.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cat under the table.",
        steps=["Point to each cat.", "Ask: “Is it on top or under?”", "Circle the cat under the table."],
        tools=[{"k": "position", "obj": "ball", "hide": True, "label": "Position: under (cat under the table)"}],
        point="Under means lower down, below something: the cat is below the table top.", say="“Where is the cat? How do you know?”", ell="Frame: “The cat is under the table.” Gesture: hand under the other hand.",
        tier2="Put a toy cat under a real table first.",
        watch="Circling the cat on the table. Response: “On top is up here. Under is down here.”",
        stuck="Gate: if under, on top of, next to are shaky, play Describe positions with real objects first."),
    _gd(intro="In this problem we find the tower that is the same.",
        steps=["Look at the yellow card tower.", "Say the colors from the bottom: blue, red, yellow.", "Check each tower.", "Circle the same one."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Cubes: blue, red, yellow"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Cubes: red, blue, yellow"}],
        point="A copy is the same when each cube is the same color in the same place.", say="“Is it the same? Check each cube.”", ell="Frame: “It is the same. Blue, red, yellow.”",
        tier2="Build the yellow card tower with real cubes and hold it next to each one.",
        watch="Circling the first tower (same colors, wrong order). Response: “Same colors is not enough. Check the bottom cube. Is it blue?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: instruction, next to, on top of.",
                       point="An instruction tells the builder what to do and where. The builder cannot see, so the words must be exact.",
                       ell="Pre-teach 3 words with real objects: instruction (talk with your hand), next to (side by side), on top of (one hand on the other).",
                       student="“I have put the ___ next to the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use real farm animals. Point, then say. Give a forced choice: “Next to or on top of?”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we tell the builder where the hay is.",
        steps=["Put up the screen.", "Put the hay next to the fence.", "Say: “I have put the hay next to the fence.”", "Lift the screen: same?"],
        tools=[{"k": "position", "obj": "car", "hide": True, "label": "Position: next to (hay next to the fence)"}],
        point="An instruction says what and where. The builder cannot see, so the position word must tell them.", say="“I can't see your farm. Tell me what and where.”", student="“I have put the hay next to the fence.”",
        ell="Point to next to on the real set while you say it.", tier2="Sit beside the child so both see the same front.",
        watch="Builder puts the hay inside the fence. Response: “Inside is in the pen. Next to is at the side. Listen again.”"),
    _gd(intro="In this problem we tell the builder where the cow is.",
        steps=["Put the cow under the tree.", "Say: “Next, you need to put the cow under the tree.”", "Wait for the builder.", "Lift the screen: same?"],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: under (cow under the tree)"}],
        point="One instruction at a time, then wait, so the builder can do each step.", say="“Next, you need to ___. Why do we wait?”", student="“The cow is under the tree.”",
        ell="Chorus: “under the tree.” Hand under the other hand.", tier2="Give the builder only the cow.",
        watch="Builder puts the cow next to the tree. Response: re-model with the real cow; chorus “under the tree: below the branches.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem a child tells us where the sheep is.",
        steps=["A child is the leader.", "Leader puts the sheep inside the fence.", "Leader says the stem.", "Class places it. Lift the screen."],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: in (sheep inside the fence)"}],
        point="Inside the fence means in the pen, with the fence all around.", say="“Say the position word. Why must you say it?”", student="“Next, you need to put the sheep inside the fence.”",
        ell="Frame: “Next, you need to put the ___ inside the ___.”", tier2="Forced choice: “Inside or next to the fence?”",
        watch="Leader points over the screen. Response: “I can't see your finger. The word tells me. Say it.”"),
    _gd(intro="In this problem we put the hen on top of the hay.",
        steps=["A new leader puts the hen on top of the hay.", "Leader says: “on top of the hay.”", "Builder places it.", "Lift the screen: same?"],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: on (hen on top of the hay)"}],
        point="On top of: the hen is up on the hay, touching its top.", say="“Where is the hen? How do you know?”", student="“The hen is on top of the hay.”",
        ell="Gesture: one hand on top of the other.", tier2="Hand the builder the hen and the hay only.",
        watch="Saying “on the hay” then the builder puts it next to it. Response: “Say on top of. Show me with your hands.”"),
    _gd(intro="In this problem we look at 2 farms. Are they the same?",
        steps=["Lift the screen.", "Look at the cow on each farm.", "Say what is different.", "Say a clearer instruction."],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: under or next to (the cow)"}],
        point="An unclear word makes a different model: the builder heard “by the tree”, not “under the tree”.", say="“Which instruction was not clear? Why did the farm change?”", student="“They are different. The cow is next to the tree.”",
        ell="Frame: “They are different because ___.”", tier2="Cover all but the cows; compare one thing.",
        watch="Saying “the same” at a glance. Response: “Point to the cow on this farm. Now this farm. Same place?”"),
    _gd(intro="In this problem we build a tower. Listen to each instruction.",
        steps=["Put the blue cube down.", "Put the red cube on top of the blue cube.", "Put the yellow cube on top of the red cube.", "Compare the towers."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Cubes: blue, red, yellow (bottom to top)"}, {"k": "cube", "n": 3}],
        point="Follow instructions one step at a time, in order, so the tower is built the same.", say="“Next, you need to put the red cube on top of the blue cube. Why not guess?”", student="“I have put the red cube on top.”",
        ell="Hold up each cube as you say its color.", tier2="Give the child only the 3 cubes they need.",
        watch="Builder guesses ahead. Response: “Wait. Place only what you hear, so it matches my tower.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the cow under the tree.",
        steps=["Look at the cow in each picture.", "Ask: “Is it under the tree?”", "Circle that picture."],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: under (cow under the tree)"}],
        point="Match an instruction to a picture: find the tree, then check what is under it.", ell="Frame: “The cow is under the tree.”", tier2="Put a toy cow under a toy tree first.",
        tell="“Look for the tree. Find the cow under it.”",
        watch="Circling the bottom farm. Response: “Where is the tree? Is the cow below its branches?”"),
    _gd(intro="In this problem we draw a hen on top of the hay.",
        steps=["Find the hay.", "Put a finger on top of the hay.", "Draw the hen there."],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: on (hen on top of the hay)"}],
        point="On top of means up on the hay, touching its top.", ell="Frame: “I have put the hen on top of the hay.”", tier2="Put a real counter on top of the hay first; draw a circle for the hen.",
        tell="“On top of means up on the hay.”",
        watch="Drawing the hen next to the hay. Response: “Next to is at the side. Is it on top? Show me with your hands.”"),
    _gd(intro="In this problem we find the dog in front of the hay.",
        steps=["Look at each dog.", "Ask: “Can I see all the dog?”", "In front of: the dog is at the front.", "Circle that picture."],
        tools=[{"k": "position", "obj": "ball", "hide": True, "label": "Position: in front of (dog in front of the hay)"}],
        point="★★ In front of is at the front, nearer to us; behind is at the back.", ell="Frame: “The dog is in front of the hay.”", tier2="Hold a toy dog in front of a real box, then behind it.",
        tell="“Behind is at the back. In front is at the front.”",
        watch="Circling the dog behind (it looks higher). Response: “Is the dog at the back or the front? Which one hides part of the hay?”"),
    _gd(intro="In this problem we find what is different on 2 farms.",
        steps=["Look at the cow on both farms.", "Look at the sheep. Then the hen.", "Find what is not the same.", "Circle it."],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: on or in front of (the hen)"}],
        point="★★★ Compare two models: the different one shows which instruction was not followed.", ell="Frame: “The hen is different. It is in front of the hay.”", tier2="Cover the farms and show one animal at a time.",
        tell="“Check one animal at a time.”",
        watch="Circling the cow. Response: “Is the cow under the tree on both? Then it is the same. Check the hen.”", reveals="Compares two models one object at a time. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem you tell me where to put the sheep. Then you put the hen.",
        steps=["Child gives 1 instruction for the sheep.", "Listen for a position word.", "Say: “Put the hen on top of the hay.”", "Child places the hen."],
        tools=[{"k": "position", "obj": "teddy", "hide": True, "label": "Position: in and on (sheep in the fence, hen on the hay)"}],
        point="Give and follow a clear position instruction: say what and where.", reveals="Gives one clear instruction with a position word; follows on top of. Note who points or says “there”.",
        ell="Frame: “Put the sheep ___ the ___.”", tier2="Allow real animals and a forced choice of 2 position words.",
        watch="Saying “there”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'Count the apples.{V(grid_of("apple", 6, per=3, s=66, gap=18))}', a="6", slide="Count the apples.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>longer</b> pencil.{V(stack(F(pencil_h(320)), F(pencil_h(200, RED)), gap=20))}', a="the blue pencil (on top)", slide="Circle the longer pencil.", strand="Length", when="last term", calc=False),
    dict(q=f'Circle the <b>double</b>.{V(side(_dom(3, 3), _dom(3, 2), gap=40))}', a="3 and 3 (the left domino)", slide="Circle the double.", strand="Number", when="last week", calc=False),
    dict(q=f'Circle the plates that are <b>fair</b>.{V(stack(F(two_plates(3, 3, "apple", s=50, pw=170)), F(two_plates(4, 2, "apple", s=50, pw=170)), gap=16))}',
         a="3 and 3 (on top)", slide="Circle the plates that are fair.", strand="Sharing", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will explain where things go."


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_P = lambda obj, lab: {"k": "position", "obj": obj, "hide": True, "label": "Position: " + lab}
_T = lambda cols, lab: {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": c} for c in cols], "label": lab}
_add26(L, {
    "prereq": [
        _S(["Put a toy cat on a table, then under it.", "Say: “on”, then “under”."], ["Point to each cat.", "Circle the one below the table."],
           "“Under: below the table.”", [_P("ball", "under")]),
        _S(["Build blue, red, yellow with real cubes.", "Hold it next to each tower in the picture.", "Find the one that matches, cube by cube."], ["Say the colors from the bottom: blue, red, yellow.", "Check each tower the same way."],
           "“Same colors in the same order: the same tower.”", [_T(["blue", "red", "yellow"], "Cubes: blue, red, yellow")]),
    ],
    "ido": [
        _S(["Give 2 children the same farm set and a screen.", "Leader puts the hay next to the fence and says it.", "Builder copies. Lift the screen: same?"], ["Point to the hay and the fence in the picture.", "Show “next to” with 2 hands side by side."],
           "“Next to: at the side. Say the place word, your friend cannot see.”", [_P("car", "next to")]),
        _S(["Put a toy cow under a toy tree.", "Say: “Put the cow under the tree.”", "Builder copies; check."], ["Point to the cow and the tree in the picture.", "Show “under” with one hand below the other."],
           "“Under: below the tree.”", [_P("teddy", "under")]),
    ],
    "wedo": [
        _S(["Make a fence with blocks. Put a toy sheep inside.", "Leader says: “Put the sheep inside the fence.”"], ["Point to the fence. Trace around it.", "Point inside it."],
           "“Inside: in the middle, the fence all around it.”", [_P("teddy", "in")]),
        _S(["Put a toy hen on top of a block of hay.", "Leader says: “Put the hen on top of the hay.”"], ["Point to the hay, then the top of it.", "Show “on top of” with one hand on the other."],
           "“On top of: up on it.”", [_P("teddy", "on")]),
        _S(["Build both farms with toys, side by side.", "Point to the cow on each one: under or next to?"], ["Point to the cow in each picture.", "Say where it is on each farm."],
           "“Under and next to are different. Say the right word.”", [_P("teddy", "under or next to")]),
        _S(["Give a blue, a red and a yellow cube.", "Listen: “Put the blue cube down.”", "“Put the red on top. Put the yellow on top.”"], ["Point to the bottom cube, then up.", "Say: blue, red, yellow."],
           "“One step at a time. On top of means up on it.”", [_T(["blue", "red", "yellow"], "Cubes: blue, red, yellow (bottom to top)")]),
    ],
    "youdo": [
        _S(["Put a toy cow under a toy tree, then next to it.", "Say each place."], ["Point to the cow in each picture.", "Circle the cow below the tree."],
           "“Under: below the tree.”", [_P("teddy", "under")]),
        _S(["Put a toy hen on top of a block.", "Point to the top of the hay in the picture."], ["Put a finger on top of the hay.", "Draw the hen there."],
           "“On top of: up on it.”", [_P("teddy", "on")]),
        _S(["Put a toy dog in front of a box, then behind it.", "Which can you see all of?"], ["Point to the dog in each picture.", "Circle the dog at the front."],
           "“In front of: nearer to me. I can see all of it.”", [_P("ball", "in front of")]),
        _S(["Build both farms with toys.", "Check one animal at a time: cow, sheep, hen."], ["Point to each animal on the top farm, then the bottom.", "Circle the one that is not the same."],
           "“Check each animal. The hen is on top, then in front.”", [_P("teddy", "on or in front of")]),
    ],
    "exit": [
        _S(["Give a toy sheep, a toy hen and a fence of blocks.", "Child tells you where to put the sheep.", "Child puts the hen on top of the hay."], ["Point to the fence and the hay in the picture.", "Say a place word for each animal."],
           "“Use a place word: inside, on top of.”", [_P("teddy", "in and on")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the apples.", steps=["Touch each apple.", "Say one number for each apple.", "The last number is how many: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 apples.”", tier2="Put a counter on each apple.",
        watch="Counting an apple twice. Response: “One touch, one number.”", tools=[{"k": "objects", "items": [{"kind": "apple", "n": 6}]}, {"k": "tenframe", "count": 6}],
        support=_S(["Put a counter on each apple.", "Move the counters into a ten frame: 5 and 1 more."], ["Cross off each apple as you count.", "Say the last number: 6."],
                   "“The last number tells how many: 6.”", [{"k": "tenframe", "count": 6}, {"k": "fingers", "n": 6}])),
    _gd(intro="In this box we find the longer pencil.", steps=["Look at the 2 pencils.", "The ends start together.", "Circle the one that goes further: longer."],
        point="Line up the ends. The one that goes further is longer.", ell="Frame: “The blue pencil is longer.” Hands wide apart for long.",
        tier2="Lay 2 real pencils side by side, ends together.", watch="Circling the red pencil. Response: “Which one goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue", "len": 8, "color": "blue"}, {"name": "red", "len": 5, "color": "red"}]}],
        support=_S(["Lay a long and a short pencil side by side.", "Line up the ends.", "Point to the one that goes further."], ["Put a finger at the start of both pencils.", "Slide along. Which ends last?"],
                   "“Ends together. The one that goes further is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue", "len": 8, "color": "blue"}, {"name": "red", "len": 5, "color": "red"}]}])),
    _gd(intro="In this box we find the double.", steps=["Count the dots on each part.", "Are both parts the same?", "Circle 3 and 3."],
        point="A double has the same number in both parts.", ell="Frame: “3 and 3 is a double.”", tier2="Put counters on each part and match them.",
        watch="Circling 3 and 2. Response: “Count each part. Are they the same?”", tools=[{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}],
        support=_S(["Make 2 towers: 3 cubes and 3 cubes.", "Stand them side by side: the same.", "Make 3 and 2: not the same."], ["Draw a line from each dot on top to a dot below.", "None left over: a double."],
                   "“Same in both parts: a double.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "dice", "n": 2, "values": [3, 3], "doubles": True}])),
    _gd(intro="In this box we find the fair plates.", steps=["Count the apples on each plate.", "Are both plates the same?", "Circle 3 and 3."],
        point="Fair means each plate has the same number.", ell="Frame: “It is fair. 3 and 3.”", tier2="Share 6 real counters onto 2 plates, one at a time.",
        watch="Circling 4 and 2. Response: “Count each plate. Is it the same?”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "apples"}],
        support=_S(["Put 6 counters and 2 plates out.", "Share them: 1 for you, 1 for you.", "Count each plate: 3 and 3, fair."], ["Count the apples on each plate.", "Circle the pair that is the same."],
                   "“Fair: the same on each plate.”", [{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "apples"}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Give instructions: topview (planned: the farm scene in copy mode, one builder tells, one
# builds, position words read out) and position (built: on, under, next to, in front of), cube towers for the tower.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
FARM = [[0, 1, "fence"], [1, 1, "hay"], [3, 2, "tree"], [3, 1, "cow"], [0, 1, "sheep"], [1, 1, "hen"], [2, 0, "dog"]]
F = lambda **k: bt.TV(FARM, cols=4, rows=3, view="side", copy=True, words=True, **k)
P = lambda s, i: o(s, i)
TWR = bt.OBS(("cube", 1, "blue"), ("cube", 1, "red"), ("cube", 1, "yellow"))
_sb(L, {
    "warm": [[bt.CM(6, "apple", "scatter"), o("warm", 0), bt.TF(6)], [o("warm", 1), bt.ML(8, 5, "pencil", mode="lengths")],
             [o("warm", 2), bt.CU(3, 3), bt.DI(3, 3)], [bt.ML(3, 3, "apple"), o("warm", 3)]],
    "prereq": [[P("prereq", 0), bt.TV([[1, 1, "table"], [1, 0, "cat"]], cols=3, rows=2, view="side", words=True)], [o("prereq", 1, 0), bt.CU(3), o("prereq", 1, 1)]],
    "ido": [[F(), P("ido", 0)], [F(), P("ido", 1)]],
    "wedo": [[F(), P("wedo", 0)], [F(), P("wedo", 1)], [F(), P("wedo", 2)], [TWR, bt.CU(3), bt.TV([[1, 0, "blue cube"], [1, 0, "red cube"], [1, 0, "yellow cube"]], cols=3, rows=1, view="side", copy=True, words=True)]],
    "youdo": [[P("youdo", 0), F()], [P("youdo", 1), F()], [P("youdo", 2), F()], [F(), P("youdo", 3)]],
    "exit": [[F(), P("exit", 0)]],
})
_sst(L, {
    "warm": [(bt.TF(6), bt.CM(6, "apple", "scatter")), (o("warm", 1), bt.ML(8, 5, "pencil", mode="lengths")), (bt.CU(3, 3), o("warm", 2)), (o("warm", 3), bt.ML(3, 3, "apple"))],
    "prereq": [(P("prereq", 0), P("prereq", 0)), (TWR, o("prereq", 1, 1))],
    "ido": [(F(), P("ido", 0)), (F(), P("ido", 1))],
    "wedo": [(F(), P("wedo", 0)), (F(), P("wedo", 1)), (F(), P("wedo", 2)), (TWR, bt.CU(3))],
    "youdo": [(F(), P("youdo", 0)), (F(), P("youdo", 1)), (F(), P("youdo", 2)), (F(), P("youdo", 3))],
    "exit": [(F(), P("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the longer pencil.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the blue pencil (on top)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'blue', 'len': 8, 'color': 'blue'}, {'name': 'red', 'len': 5, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to 3 and 3 (the left domino)', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
        dict(mode='point', prompt='Point to the plates that are fair.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to 3 and 3 (on top)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'apple', 'kind_b': 'apple'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the cat under the table.', answer=2, at=2, correct_when='Points to the second picture (the cat is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True, 'label': 'Position: under (cat under the table)'}),
        dict(mode='point', prompt='Point to the tower that is the same.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the tower on the right (blue, red, yellow)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}], 'label': 'Cubes: blue, red, yellow'}),
    ],
    "ido": [
        dict(mode='build', prompt='Show the hay next to the fence.', correct_when='Builds it: The builder puts the hay next to the fence. “I have put the hay next to the fence.”', tool={'k': 'position', 'obj': 'car', 'hide': True, 'label': 'Position: next to (hay next to the fence)'}),
        dict(mode='build', prompt='Show the cow under the tree.', correct_when='Builds it: The builder puts the cow under the tree.', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: under (cow under the tree)'}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show the sheep inside the fence.', correct_when='Builds it: The sheep goes inside the fence. “Next, you need to put the sheep inside the fence.”', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: in (sheep inside the fence)'}),
        dict(mode='build', prompt='Show the hen on top of the hay.', correct_when='Builds it: The hen goes on top of the hay.', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: on (hen on top of the hay)'}),
        dict(mode='hold_up', card='samediff', prompt='Show the same card or the different card.', choices=['same', 'different'], answer='different', correct_when='Shows different: Different: the cow is next to the tree, not under the tree. Say it clearly ...', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: under or next to (the cow)'}),
        dict(mode='build', prompt='Show my tower, then listen to each step.', correct_when='Builds it: blue at the bottom, red on top of the blue, yellow on top of the red', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cow under the tree.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top picture (the cow is under the tree)', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: under (cow under the tree)'}),
        dict(mode='build', prompt='Put a counter on top of the hay.', correct_when='Builds it: a hen drawn on top of the hay', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: on (hen on top of the hay)'}),
        dict(mode='point', prompt='Point to the dog in front of the hay.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom picture (the dog is in front of the hay)', tool={'k': 'position', 'obj': 'ball', 'hide': True, 'label': 'Position: in front of (dog in front of the hay)'}),
        dict(mode='point', prompt='Point to what is different.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the hen: it is on top of the hay on top, in front of the hay on the bottom', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: on or in front of (the hen)'}),
    ],
    "exit": [
        dict(mode='build', prompt='Show the hen on the hay.', correct_when='Builds it: a clear instruction with a position word (e.g. “Put the sheep inside the fence.”); places ...', tool={'k': 'position', 'obj': 'teddy', 'hide': True, 'label': 'Position: in and on (sheep in the fence, hen on the hay)'}),
    ],
})
