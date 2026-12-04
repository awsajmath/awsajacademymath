"""PK4 · Grouping (W33).
Sources: WRM Reception Summer Block 4 (Sharing and grouping) Step 4: the teaching slides (biscuits that need buttons:
6 buttons, 3 on each biscuit: 2 groups of 3; 9 buttons in 3s: 3 groups; 8 buttons in 2s: 4 groups; your turn:
The Gingerbread Man, biscuits and raisins), the step page (notes and guidance, key questions, sentence stems,
adult-led ideas: relay teams of 4, 3 seeds in each plant pot, 12 cubes in towers of 2) and its Guide D teaching
guide (leftovers: 7 seeds in pots of 3). All pictures are redrawn; buttons are raisins on round biscuits."""
from lessons import _gd
from defs._pk_a import side, stack, frame, numcards, balance, dice, choose
from defs._w07_k import _w
from defs._pk_b4 import thing, arrow, shape
from defs._pk_b9a import (V, W, attach, raisins, biscuits, pots, seeds, cubes, towers_row, children, counters)
from defs._k_addition import RED, BLU

F = lambda s: frame(s, pad=10)
NC = dict(w=70, h=84, fs=56, gap=22, write=False)

L = dict(
    id="PK_Grouping", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "cube", "numbertrack"],
    grade="PK4",
    title="Grouping",
    ican="I can put the same number in each group and count the groups.",
    ccss="K.OA.A.1",
    wrm="WRM Reception · Summer Block 4 · Step 4",
    warm_domains=["Number", "Shape", "Length", "Mass"],
    warm=[],
    prereq=[
        dict(q=f'Count the raisins.{V(raisins(6, s=74, gap=30, per=3))}', a="6", slide="Count the raisins."),
        dict(q=f'Circle the <b>equal</b> groups.{V(side(F(towers_row([3, 3], s=40, cols=[RED, RED])), F(towers_row([2, 4], s=40, cols=[BLU, BLU])), gap=40))}',
             a="the first picture (3 and 3: the same)", slide="Circle the equal groups."),
    ],
    intro=dict(
        vocab=[("groups of", "the same number in each group"), ("equal", "the same"), ("left over", "not enough for a group")],
        svg=side(raisins(6, s=40, gap=14), arrow(), biscuits(2, 3, s=120), gap=22),
        rule="Put the same number in each group. Count the groups.",
        stem="There are ___ groups of ___.",
    ),
    ido=[
        dict(prompt="Show 3 raisins on each biscuit. Count the biscuits.", svg=stack(raisins(6, s=44, gap=18), biscuits(0, 0, s=150, gap=40, empty=2), gap=30),
             a="2. “There are 2 groups of 3.”",
             notes="SAY: 'Each biscuit needs 3 raisins.' DO: Count 3 raisins onto the first biscuit: 1, 2, 3. Then 3 on the next. "
                   "ASK: 'Any raisins left?' (no) Point to each biscuit: 1, 2. All say: 'There are 2 groups of 3.'"),
        dict(prompt="Show 3 raisins on each biscuit. Count the biscuits.", svg=stack(raisins(9, s=40, gap=14), biscuits(0, 0, s=140, gap=30, empty=3), gap=30),
             a="3. “There are 3 groups of 3.”",
             notes="SAY: 'More raisins. Still 3 on each.' Put 3 on each biscuit, counting each group. "
                   "Point to the biscuits: 1, 2, 3. All say: 'There are 3 groups of 3.'"),
    ],
    wedo=[
        dict(prompt="Show 2 raisins on each biscuit. Count the biscuits.", svg=stack(raisins(8, s=40, gap=14), biscuits(0, 0, s=120, gap=24, empty=4), gap=30),
             a="4. “There are 4 groups of 2.”",
             notes="SAY: 'Now each biscuit needs 2 raisins.' A child puts 2 on each paper biscuit; the class counts 1, 2 each time. "
                   "ASK: 'How many biscuits?' Point and count: 4. All say: 'There are 4 groups of 2.'"),
        dict(prompt="Show towers of 3 cubes. Count the towers.", svg=cubes(12, s=60, gap=16, per=6),
             a="4 towers of 3 (towers of 2 make 6 towers)",
             notes="Give a child 12 cubes. SAY: 'Make towers of 3.' Children check each tower: 3 cubes. Count the towers: 4. "
                   "ASK: 'Now towers of 2. More towers or fewer?' Build them: 6 towers. SAY: 'Same cubes. Smaller groups, more towers.'"),
        dict(prompt="Show 3 seeds in each pot. Find what is left.", svg=pots(2, 3, left=1, w=120, h=120),
             a="2 pots of 3. 1 seed is left over.",
             notes="Real pots and seeds. Put 3 seeds in a pot, then 3 in the next. ASK: 'Is there enough for another pot?' (no, 1 seed) "
                   "SAY: '1 is left over.' Do not push it into a pot: 'Then the groups are not equal.' ASK: 'What can we do?' (get 2 more seeds)"),
        dict(prompt="Show teams of 4. Count the teams.", svg=children(8, s=84, gap=16),
             a="2 teams of 4",
             notes="Call 8 children up for a relay race. SAY: 'Each team needs 4.' Children make a line of 4, then another line of 4. "
                   "Count the teams: 2. All say: 'There are 2 groups of 4.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 2 raisins on each biscuit.", svg=_w(biscuits(0, 0, s=150, gap=36, empty=3)),
             a="2 raisins on each of the 3 biscuits (6 raisins)"),
        dict(stars=1, prompt="1. Circle groups of 2. 2. Circle the number of groups.",
             svg=_w(stack(counters(6, s=74, gap=24), numcards([2, 3, 4], **NC), gap=34)),
             a="3 loops of 2; circle 3"),
        dict(stars=2, prompt="1. Circle groups of 3. 2. Color the one left over.", svg=_w(seeds(7, s=80, gap=30, per=4)),
             a="2 loops of 3 seeds; 1 seed left over, colored"),
        dict(stars=3, prompt="1. Circle teams of 4. 2. Circle the number of teams.",
             svg=_w(stack(children(12, s=130, gap=24, per=4), numcards([2, 3, 4], w=90, h=110, fs=72, gap=30, write=False), gap=40)),
             a="3 loops of 4 children; circle 3"),
    ],
    exit=[
        dict(wide=True, prompt="Show 3 raisins on each biscuit. How many biscuits have 3 raisins?", svg=stack(raisins(9, s=44, gap=18), biscuits(0, 0, s=130, gap=30, empty=4), gap=26), work="",
             a="3 biscuits (3 groups of 3); 1 biscuit has none"),
    ],
)
L["warm4"] = [
    W("Count the dots.", dice(4, s=130), "4", "Count the dots.", "Number", "fluency"),
    W("Circle the triangle.", side(F(shape("circle", 80)), F(shape("triangle", 80)), F(shape("square", 76)), gap=26), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
    W("Circle the <b>longer</b> one.", stack(F(thing("ribbon", 340, col="#e85d9a")), F(thing("ribbon", 180, col="#2f6fd1")), gap=18),
      "the top ribbon (pink)", "Circle the longer one.", "Length", "last month"),
    W("Circle the <b>heavier</b> one.", balance("feather", "brick", heavy="right"), "the brick (its side is down)", "Circle the heavier one.", "Mass", "last month"),
]
L["student_intro"] = "In this lesson we will make equal groups."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Sum B4 Step 4), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 4 · Step 4 · Grouping"
L["guide_url"] = "https://drive.google.com/file/d/1QdadB3aDWNVp18DKguPe1qAGOdWIJC4y/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Put the same number in each group, then count the groups: “There are ___ groups of ___.”</p>
<div class="dnm"><b>Do not miss:</b> fix how many go in each group first. Then count the groups, not the objects.</div>
<h4>Key model</h4><p>Real containers (biscuits, pots, towers, hoops): one container is one group.</p>
<h4>Avoid</h4><p>The ÷ sign, “divide”, number sentences or written recording. Do not push a left-over object into a group.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting dots (fluency), shapes (last term), length (last month), mass (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 6 raisins.</li><li>Point to the equal groups.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot make groups of 2 (Step 3), stay there first: sheep into fields of 2.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>groups of</b> = the same number in each group</li><li><b>equal</b> = the same</li><li><b>left over</b> = not enough for a group</li></ul>
<h4>Teacher words</h4><ul><li>“How many are there in all?”</li><li>“Put ___ in each group. How many groups can you make?”</li><li>“Is there anything left over?”</li></ul>
<h4>Routine</h4><p>Say the group size, fill one group, fill the next, count the groups, say the stem.</p>
<h4>Resources</h4><p>Paper biscuits and raisins (or buttons), plant pots and seeds, multilink cubes, hoops, The Gingerbread Man book.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6 raisins, 3 on each biscuit: 2 groups of 3.</li><li>9 raisins, 3 on each: 3 groups of 3.</li><li>Count the biscuits each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Deals one at a time (sharing):</b> “Grouping: put 3 on this biscuit first.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>8 raisins in 2s, 12 cubes in towers of 3 then 2, 7 seeds in pots of 3 (1 left over), relay teams of 4.</p>
<h4>Watch for</h4><ul><li><b>Says the total, not the groups:</b> “Point to each pot. How many pots?”</li><li><b>Changes the group size:</b> “Every biscuit needs the same number. Check each has 3.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real counters and paper plates on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: put the same number in each group and count the groups. Leave the left over (★★) and the teams of 4 (★★★) until groups of 2 and 3 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>9 raisins, 3 on each biscuit. The child puts them on and says: “There are 3 groups of 3.”</li><li>If time: 7 seeds, 3 in each pot: “2 pots, 1 left over.”</li></ul>
<h4>Show call</h4><p>Show 12 cubes. “Make towers of 2. How many towers? Now towers of 3?” 6 towers, then 4 towers: same cubes, different groups.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ in all.” “There are ___ groups of ___.” “There is 1 left over.”</p>
<h4>Resources</h4><p>WRM Reception Summer Block 4 Step 4 slides and adult-led ideas (biscuits and raisins, relay teams, seeds in pots, cube towers), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; trace each shape with a finger; lay two real ribbons side by side; hold a real feather and a brick.")
L["learn_guide"] = _gd(intro="In this lesson we will make equal groups.",
                       point="Grouping: the same number in each group, then count the groups.",
                       ell="Pre-teach 3 words: groups of (hold up a pot with 3 in it), equal (two hands level), left over (point to the one alone).",
                       student="“There are ___ groups of ___.” Rehearse: choral, partner, on your own.",
                       tier2="Put a “3” card on each pot so children can check the group size.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the raisins. How many?", steps=["Touch each raisin once.", "Say one number for each.", "Say the last number: 6."],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Count 6, one touch each: each raisin gets one number. The last number is how many.", say="“How many raisins? How do you know?”", ell="Frame: “There are 6 raisins.”",
            tier2="Move each counter into a cup as you count.",
            watch="Touching one twice. Response: “One number for each raisin. Move it as you count.”"),
        _gd(intro="In this problem we find the equal groups.", steps=["Count each tower.", "Are they the same?", "Circle the towers that are the same: 3 and 3."],
            tools=[{"k": "cube", "towers": [3, 3], "label": "Cube towers: 3 and 3"}, {"k": "cube", "towers": [2, 4], "label": "Cube towers: 2 and 4"}],
            point="Equal groups have the same number.", say="“Are the groups equal? How do you know?”", ell="Frame: “3 and 3. They are equal.”",
            tier2="Build the towers with real cubes and stand them side by side.",
            watch="Circling 2 and 4 (the same total). Response: “Equal is about each group. Count each tower. Is 2 the same as 4?”",
            stuck="Gate: if equal groups are not secure, match equal and unequal trays before the lesson."),
    ],
    ido=[
        _gd(intro="In this problem we put 3 raisins on each biscuit.",
            steps=["Say: “3 on each biscuit.”", "Put 3 on the first biscuit.", "Put 3 on the next biscuit.", "Count the biscuits: 2."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "raisins"}, {"k": "counters", "n": 6, "color": "red", "rows": 3}],
            point="Grouping: 3 on each biscuit first, then count the biscuits. 6 raisins make 2 groups of 3.", say="“Put 3 on each biscuit. How many biscuits? How do you know?”",
            student="“There are 2 groups of 3.”", ell="Hold up 3 fingers: “3 on each.”", tier2="Real raisins on paper biscuits.",
            watch="Dealing one to each biscuit. Response: “That is sharing. Grouping is 3 here first. Then the next biscuit.”"),
        _gd(intro="In this problem we have 9 raisins. 3 go on each biscuit.",
            steps=["Put 3 on a biscuit. Count: 1, 2, 3.", "Do it again.", "Do it again.", "Count the biscuits: 3."],
            tools=[{"k": "equalgroups", "groups": 3, "each": 3, "total": 9, "item": "raisins"}, {"k": "counters", "n": 9, "color": "red", "rows": 3}],
            point="More raisins, same group size, so we fill more biscuits: 3 groups of 3.", say="“How many biscuits now? Why more than before?”",
            student="“There are 3 groups of 3.”", ell="Frame: “There are ___ groups of 3.”", tier2="Count each group of 3 aloud with the child.",
            watch="Saying 9 (the total). Response: “9 is the raisins. Count the biscuits, the groups.”"),
    ],
    wedo=[
        _gd(intro="In this problem we put 2 raisins on each biscuit.",
            steps=["Say: “2 on each biscuit.”", "Put 2 on each biscuit.", "Count the biscuits: 4.", "Say the stem."],
            tools=[{"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "raisins"}, {"k": "counters", "n": 8, "color": "red", "rows": 2}],
            point="Smaller groups make more groups: 8 raisins in 2s fill 4 biscuits.", say="“How many biscuits can we decorate? Why more than with 3 on each?”",
            student="“There are 4 groups of 2.”", ell="Frame: “There are ___ groups of 2.”", tier2="Two finger dots on each biscuit show where the raisins go.",
            watch="Putting 3 on some biscuits. Response: “Every biscuit needs the same, so the groups are equal. Check: 2 on each.”"),
        _gd(intro="In this problem we make towers of 3 with 12 cubes.",
            steps=["Make a tower of 3.", "Make more towers of 3.", "Count the towers: 4.", "Now try towers of 2: 6."],
            tools=[{"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "cubes"}, {"k": "cube", "towers": [3, 3, 3, 3]}],
            point="Same total, different group size: towers of 3 make 4 towers; towers of 2 make 6, because each tower uses fewer.", say="“Towers of 2. More towers or fewer? Why?”",
            student="“There are 4 groups of 3.”", ell="Point and say: “towers of 3”, “towers of 2”.", tier2="Stand a model tower of 3 at the front to copy.",
            watch="Towers of different heights. Response: “Stand them side by side. Are they all 3? Equal groups.”"),
        _gd(intro="In this problem we put 3 seeds in each pot. There are 7 seeds.",
            steps=["Put 3 seeds in a pot.", "Put 3 in the next pot.", "1 seed is left. Is it enough for a pot?", "Say: “1 is left over.”"],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 7, "remainder": 1, "item": "seeds"}, {"k": "counters", "n": 7, "color": "yellow"}],
            point="7 seeds in 3s make 2 pots and 1 left over. Keep the groups equal, so the extra one is left over.", say="“Is there anything left over? What can we do?”",
            student="“There are 2 groups of 3. There is 1 left over.”", ell="Point to the 1 seed alone: “left over”.", tier2="Real pots and seeds; one pot at a time.",
            watch="Pushing the last seed into a pot. Response: “Now this pot has 4. Are the groups equal? The extra one is left over.”"),
        _gd(intro="In this problem we make teams of 4. There are 8 children.",
            steps=["Make a line of 4 children.", "Make another line of 4.", "Count the teams: 2."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "children"}, {"k": "counters", "n": 8, "color": "red", "rows": 4}],
            point="Group people: each team has 4, then count the teams. 8 children make 2 teams.", say="“Each team needs 4. How many teams? How do you know?”",
            student="“There are 2 groups of 4.”", ell="Hold up 4 fingers for each team.", tier2="Put hoops on the floor: 4 children stand in each hoop.",
            watch="Making teams of different sizes. Response: “Count each team. Does it have 4? Teams must be equal.”"),
    ],
    youdo=[
        _gd(intro="In this problem we draw 2 raisins on each biscuit.",
            steps=["Point to a biscuit.", "Draw 2 raisins on it.", "Do the same on each biscuit."],
            tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "raisins"}],
            point="Put the same number in each group: 2 on each biscuit.", ell="Frame: “2 on each biscuit.”", tier2="Put 2 real raisins on each biscuit first, then draw.",
            tell="“2 on each biscuit. The same every time.”",
            watch="Drawing a different number on each. Response: “Count each biscuit. Is it 2? Equal groups.”"),
        _gd(intro="In this problem we loop groups of 2.",
            steps=["Loop 2 counters.", "Loop the next 2.", "Count the loops: 3.", "Circle 3."],
            tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "counters"}, {"k": "counters", "n": 6, "color": "red", "rows": 2}],
            point="Loop groups of 2, then count the loops: each loop is one group.", ell="Frame: “There are 3 groups of 2.”", tier2="Push real counters into pairs before drawing loops.",
            tell="“Count the loops, not the counters.”",
            watch="Circling 6. Response: “6 is the counters. How many loops did you draw?”"),
        _gd(intro="In this problem we loop groups of 3. There are 7 seeds.",
            steps=["Loop 3 seeds.", "Loop the next 3.", "1 seed is not in a loop.", "Color it: it is left over."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 7, "remainder": 1, "item": "seeds"}],
            point="★★ 7 seeds in groups of 3: 2 loops and 1 left over, too few for another group.", ell="Frame: “There is 1 left over.”", tier2="Use 7 real seeds and 2 pots.",
            tell="“Only loop 3 at a time.”",
            watch="Making a loop of 4. Response: “Count your loop. Is it 3? Groups must be equal.”"),
        _gd(intro="In this problem we make teams of 4. There are 12 children.",
            steps=["Loop 4 children.", "Loop the next 4.", "Loop the last 4.", "Count the loops: 3. Circle 3."],
            tools=[{"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "children"}, {"k": "counters", "n": 12, "color": "red", "rows": 4}],
            point="★★★ 12 children in teams of 4: loop 4 at a time, then count the loops.", ell="Frame: “There are 3 groups of 4.”", tier2="Use 12 counters and 3 hoops.",
            tell="“4 in each team. Count each loop.”",
            watch="Loops across both rows of different sizes. Response: “Touch and count: 1, 2, 3, 4. Then loop.”",
            reveals="Groups a larger set by a fixed size. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we put 3 raisins on each biscuit. There are 9.",
            steps=["Put 3 raisins on a biscuit.", "Do it again until no raisins are left.", "Count the biscuits: 3.", "Say: “3 groups of 3.”"],
            tools=[{"k": "equalgroups", "groups": 3, "each": 3, "total": 9, "item": "raisins"}, {"k": "counters", "n": 9, "color": "red", "rows": 3}],
            point="Group a set by a fixed size and count the groups; say why a biscuit has none.", reveals="Says “There are 3 groups of 3.” Note who deals one at a time (sharing) instead.",
            ell="Frame: “There are ___ groups of ___.”", tier2="Allow real raisins and paper biscuits.",
            watch="Using all 4 biscuits. Note it; do not correct during the exit ticket."),
    ],
)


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


_EG = lambda g, e, item, r=0: dict({"k": "equalgroups", "groups": g, "each": e, "total": g * e + r, "item": item}, **({"remainder": r} if r else {}))
_add26(L, {
    "prereq": [
        _S(["Put a counter on each raisin.", "Move them into a ten frame: 5 and 1 more."], ["Cross off each raisin as you count.", "Say the last number: 6."],
           "“The last number tells how many: 6.”", [{"k": "tenframe", "count": 6}, {"k": "counters", "n": 6, "color": "red"}]),
        _S(["Build towers of 3 and 3, then 2 and 4.", "Stand each pair side by side.", "Which pair is the same height?"], ["Count the cubes in each tower.", "Circle the pair that is the same."],
           "“Equal means the same: 3 and 3.”", [{"k": "cube", "towers": [3, 3]}, {"k": "cube", "towers": [2, 4]}]),
    ],
    "ido": [
        _S(["Give 6 counters and paper plates for biscuits.", "Put 3 on one plate. Put 3 on the next.", "Count the plates: 2."], ["Draw 2 circles. Draw 3 dots in each.", "Count the circles: 2."],
           "“3 on each biscuit. We count the biscuits, not the raisins: 2 groups of 3.”", [_EG(2, 3, "raisins")]),
        _S(["Give 9 counters and 3 plates.", "Put 3 on each plate.", "Count the plates: 3."], ["Draw 3 circles with 3 dots in each.", "Count the circles: 3."],
           "“3 groups of 3. Every group has 3.”", [_EG(3, 3, "raisins")]),
    ],
    "wedo": [
        _S(["Give 8 counters and 4 plates.", "Put 2 on each plate.", "Count the plates: 4."], ["Draw 4 circles with 2 dots in each.", "Count the circles: 4."],
           "“2 on each biscuit: 4 groups of 2.”", [_EG(4, 2, "raisins")]),
        _S(["Give 12 real cubes.", "Snap towers of 3 until none are left.", "Count the towers: 4."], ["Draw 12 dots. Loop them in 3s.", "Count the loops: 4."],
           "“3 in each tower. Count the towers: 4.”", [{"k": "cube", "towers": [3, 3, 3, 3]}, _EG(4, 3, "cubes")]),
        _S(["Give 7 seeds and 2 cups.", "Put 3 in each cup.", "1 seed is left: not enough for a cup."], ["Draw 7 dots. Loop 3, then 3.", "Point to the dot with no loop."],
           "“1 is left over. It is not enough for a group of 3.”", [_EG(2, 3, "seeds", 1)]),
        _S(["Stand 8 children up.", "Make a line of 4, then another line of 4.", "Count the lines: 2 teams."], ["Draw 8 stick people. Loop them in 4s.", "Count the loops: 2."],
           "“4 in each team: 2 teams of 4.”", [_EG(2, 4, "children")]),
    ],
    "youdo": [
        _S(["Put 3 paper plates out.", "Put 2 counters on each plate.", "Then draw 2 raisins on each biscuit."], ["Point to a biscuit. Draw 2 dots.", "Do the next biscuit."],
           "“2 on each biscuit. Every biscuit the same.”", [_EG(3, 2, "raisins")]),
        _S(["Give 6 counters.", "Push them into pairs of 2.", "Count the pairs: 3."], ["Loop 2 counters, then the next 2.", "Count the loops: 3. Circle 3."],
           "“Groups of 2. We count the groups: 3.”", [_EG(3, 2, "counters"), {"k": "numcards", "from": 2, "to": 4}]),
        _S(["Give 7 seeds and 2 cups.", "Put 3 in each cup.", "Color the seed that is left."], ["Loop 3 seeds, then 3 more.", "Color the seed with no loop."],
           "“1 seed is left over: not enough for 3.”", [_EG(2, 3, "seeds", 1)]),
        _S(["Give 12 counters as children.", "Make lines of 4.", "Count the lines: 3."], ["Loop 4 children, then 4, then 4.", "Count the loops: 3. Circle 3."],
           "“4 in each team: 3 teams of 4.”", [_EG(3, 4, "children"), {"k": "numcards", "from": 2, "to": 4}]),
    ],
    "exit": [
        _S(["Give 9 counters and 4 plates.", "Put 3 on each plate until none are left.", "Count the plates with 3: 3."], ["Draw 3 dots on a biscuit, then the next.", "Count the biscuits with 3."],
           "“3 groups of 3. The last biscuit has none.”", [_EG(3, 3, "raisins")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 4."],
        point="The last number we say tells how many: 4.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “One touch, one number.”", tools=[{"k": "dice", "n": 1, "value": 4}],
        support=_S(["Put a counter on each dot.", "Count: 1, 2, 3, 4."], ["Draw 4 dots like the dice.", "Tick each dot as you count."], "“The last number tells how many: 4.”",
                   [{"k": "dotcards", "n": 4}, {"k": "fingers", "n": 4}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Find 3 sides and 3 corners.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle.” Trace 3 sides in the air.", tier2="Feel a triangle card and count the corners.",
        watch="Circling the square. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}],
        support=_S(["Give a circle, a triangle and a square card.", "Touch each corner and count."], ["Count the sides of each shape.", "Circle the one with 3."],
                   "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides", "vertices"]}])),
    _gd(intro="In this box we find the longer ribbon.", steps=["Look at the 2 ribbons.", "The ends start together.", "Circle the one that goes further: longer."],
        point="Line up the ends. The one that goes further is longer.", ell="Frame: “The pink ribbon is longer.” Hands wide apart for long.",
        tier2="Lay 2 real ribbons side by side, ends together.", watch="Circling the blue ribbon. Response: “Which one goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink", "len": 9, "color": "pink"}, {"name": "blue", "len": 5, "color": "blue"}]}],
        support=_S(["Lay a long and a short ribbon side by side.", "Line up the ends.", "Point to the one that goes further."], ["Put a finger at the start of both ribbons.", "Slide along. Which ends last?"],
                   "“Ends together. The one that goes further is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink", "len": 9, "color": "pink"}, {"name": "blue", "len": 5, "color": "blue"}]}])),
    _gd(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
        point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for heavier.",
        tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the feather, the side that is up. Response: “Heavy goes down.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
        support=_S(["Put a feather and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                   "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Grouping: equalgroups (plates, pots, teams with the same number in each; a left-over),
# counters in rows of the group size, and cube towers of that size.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
EG, CT, CU = bt.EG, bt.CT, bt.CU
_sb(L, {
    "warm": [[o("warm", 0), bt.DC(4), bt.CM(4, "counter", "line")], [o("warm", 1, show=["sides", "vertices"]), bt.PB(["triangle", "square"])],
             [o("warm", 2), bt.ML(9, 5, "ribbon", mode="lengths")], [o("warm", 3), bt.BAL(["leaf"], ["leaf"])]],
    "prereq": [[bt.CM(6, "raisin", "scatter"), bt.TF(6), CT(6)], [o("prereq", 0), o("prereq", 1), bt.ML(3, 3, "cube", mode="towers")]],
    "ido": [[EG(2, 3, 6, "raisins"), CT(6, rows=3), CU(3, 3)], [EG(3, 3, 9, "raisins"), CT(9, rows=3), CU(3, 3, 3)]],
    "wedo": [[EG(4, 2, 8, "raisins"), CT(8, rows=2), CU(2, 2, 2, 2)], [CU(3, 3, 3, 3), EG(4, 3, 12, "cubes"), CT(12, rows=3)],
             [o("wedo", 2), CT(7, rows=3), CU(3, 3, 1)], [EG(2, 4, 8, "children"), CT(8, rows=4), CU(4, 4)]],
    "youdo": [[EG(3, 2, 6, "raisins"), CT(6, rows=2)], [EG(3, 2, 6, "counters"), CT(6, rows=2), bt.NC(2, 4)],
              [o("youdo", 2), CT(7, rows=3)], [EG(3, 4, 12, "children"), CT(12, rows=4), bt.NC(2, 4)]],
    "exit": [[EG(3, 3, 9, "raisins"), CT(9, rows=3), CU(3, 3, 3)]],
})
_sst(L, {
    "warm": [(bt.CT(4), bt.DC(4)), (bt.PB(["triangle", "square"]), o("warm", 1, show=["sides", "vertices"])), (o("warm", 2), o("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(bt.TF(6), bt.CM(6, "raisin", "scatter")), (o("prereq", 0), o("prereq", 1))],
    "ido": [(EG(2, 3, 6, "raisins"), CT(6, rows=3)), (EG(3, 3, 9, "raisins"), CT(9, rows=3))],
    "wedo": [(EG(4, 2, 8, "raisins"), CT(8, rows=2)), (CU(3, 3, 3, 3), CT(12, rows=3)), (o("wedo", 2), CT(7, rows=3)), (EG(2, 4, 8, "children"), CT(8, rows=4))],
    "youdo": [(EG(3, 2, 6, "raisins"), CT(6, rows=2)), (CT(6, rows=2), EG(3, 2, 6, "counters")), (o("youdo", 2), CT(7, rows=3)), (CT(12, rows=4), EG(3, 4, 12, "children"))],
    "exit": [(EG(3, 3, 9, "raisins"), CT(9, rows=3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dice', 'n': 1, 'value': 4}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the longer one.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top ribbon (pink)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pink', 'len': 9, 'color': 'pink'}, {'name': 'blue', 'len': 5, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many raisins on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'raisin', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the equal groups.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the first picture (3 and 3: the same)', tool={'k': 'counters', 'n': 6, 'color': 'red'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many biscuits on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. “There are 2 groups of 3.”', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'raisins'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many biscuits on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 groups of 3.”', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'raisins'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many biscuits on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “There are 4 groups of 2.”', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'raisins'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many towers on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 towers of 3 (towers of 2 make 6 towers)', tool={'k': 'cube', 'towers': [3, 3, 3, 3]}),
        dict(mode='point', prompt='Point to what is left.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to 2 pots of 3. 1 seed is left over.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 7, 'remainder': 1, 'item': 'seeds'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many teams on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 teams of 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'children'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 2 counters on each biscuit.', correct_when='Builds it: 2 raisins on each of the 3 biscuits (6 raisins)', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'raisins'}),
        dict(mode='tap', card='number', prompt='Point to the number of groups.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 loops of 2; circle 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'counters'}),
        dict(mode='build', prompt='Use counters to show the one left over.', correct_when='Builds it: 2 loops of 3 seeds; 1 seed left over, colored', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 7, 'remainder': 1, 'item': 'seeds'}),
        dict(mode='tap', card='number', prompt='Point to the number of teams.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 loops of 4 children; circle 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12, 'item': 'children'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many biscuits have 3 raisins.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 biscuits have 3 raisins (3 groups of 3); 1 biscuit has none', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'raisins'}),
    ],
})
