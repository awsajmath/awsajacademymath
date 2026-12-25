"""PK4 · Compare numbers to 10 (Spring Block 5, Step 2).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 2: the teaching slides (dominoes: what do you see, how do
you see it, 3 and 5 is 8, 6 and 3 is 9; sort dominoes into fewer than 9 spots, 9 spots and more than 9 spots, then the
same for 10), the step page (key questions, sentence stems, adult-led ideas: vote for a favorite book with cube towers,
a handful of buttons on a ten frame, compare with a partner) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, tenframe, domino, rows_match, heights, container, numcards, line_of, tens_of, side, stack,
                         frame, caption, drawspace, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)

TF = lambda n, n2=None: {"k": "tenframe", "count": n, **({"frames": 2, "count2": n2} if n2 is not None else {})}
CT = lambda n: {"k": "counters", "n": n, "color": "red", "rows": 5}
F = lambda s: frame(s, pad=10)

L = dict(
    id="PK_Compare_numbers_to_10", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "cube", "numbertrack"],
    grade="PK4",
    title="Compare numbers to 10",
    ican="I can say which group has more and which has fewer.",
    ccss="K.CC.C.6, K.CC.C.7",
    wrm="WRM Reception · Spring Block 5 · Step 2",
    student_intro="In this lesson we will compare 2 groups.",
    warm_domains=["Capacity", "Height"],
    warm4=[
        dict(q=f'<p>Circle the <b>empty</b> cup.</p>{V(side(container("cup", 0.6), container("cup", 1.0), container("cup", 0.0), gap=36))}',
             a="the right cup", slide="Circle the empty cup.", strand="Capacity", when="last term"),
        dict(q=f'<p>Circle the <b>tallest</b> tower.</p>{V(heights([("tower", 3, GRN), ("tower", 2, PUR), ("tower", 5, ORG)], gap=46))}',
             a="the orange tower (right)", slide="Circle the tallest tower.", strand="Height", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Circle the group with more.</p>{V(stack(F(line_of("apple", 5, s=40, gap=10)), F(line_of("apple", 2, s=40, gap=10)), gap=16))}',
             a="the 5 apples (top)", slide="Circle the group with more."),
        dict(q=f'<p>Count. Circle the number.</p>{V(stack(tenframe(9, s=48), numcards([8, 9, 10], w=56, h=66, fs=44, gap=20, write=False), gap=16))}',
             a="9", slide="Count the counters. Circle the number."),
    ],
    intro=dict(
        vocab=[("more", "the bigger number: some left over"), ("fewer", "the smaller number: not enough"), ("the same", "they match, none left over")],
        svg=rows_match(10, 8, "apple", "pear", s=50, lines=True),
        rule="Match one to one. The group with some left over has more.",
        stem="___ has more than ___. ___ has fewer than ___.",
    ),
    ido=[
        dict(prompt="Find the group with more.", svg=rows_match(10, 8, "apple", "pear", s=64, lines=True),
             a="the apples: 10 apples is more than 8 pears",
             notes="SAY: 'I line them up. One apple, one pear.' Draw a line for each pair. 'Two apples have no pear. The apples have more.' "
                   "Count each row: 'There are 10 apples and 8 pears. 10 is more than 8.' Then: 'The pears have fewer.'"),
        dict(prompt="Count the dots. Explain what you see.", svg=domino(6, 3, s=150),
             a="“There are 6 here and 3 here. There are 9 dots in all.”",
             notes="Show the domino. ASK: 'What do you see?' SAY: 'I see 6 here and 3 here.' Count all the dots together: 1 to 9. "
                   "'There are 9 dots in all.' Keep this domino for sorting next."),
    ],
    wedo=[
        dict(prompt="Order the dominoes: fewer than 9, 9, more than 9.",
             svg=stack(side(domino(4, 5, s=64), domino(5, 5, s=64), domino(3, 3, s=64), gap=30),
                       side(caption(F(drawspace(150, 70)), "fewer than 9", fs=22), caption(F(drawspace(150, 70)), "9 spots", fs=22),
                            caption(F(drawspace(150, 70)), "more than 9", fs=22), gap=24), gap=30),
             a="fewer than 9: 3 and 3 (6); 9 spots: 4 and 5; more than 9: 5 and 5 (10)",
             notes="Children count the spots on each domino. ASK: 'Is it 9? Fewer than 9? More than 9?' A child moves each domino into a box. "
                   "SAY: '6 is fewer than 9. 10 is more than 9. 4 and 5 is 9.'"),
        dict(prompt="Find the ten frame with more.", svg=side(F(tenframe(10, s=62)), F(tenframe(9, s=62)), gap=50),
             a="the full ten frame: 10 is more than 9",
             notes="ASK: 'Which has more? How do you know?' A child points to the empty box: 'This one has a gap. It has 9. The full one has 10.' "
                   "All say: '10 is more than 9.' Then: '9 is fewer than 10.'"),
        dict(prompt="Find the book with more votes.",
             svg=heights([("tower", 6, BLU), ("tower", 8, RED)], gap=120, labels=["A", "B"]),
             a="Book B: 8 votes is more than 6 votes",
             notes="Each child puts a cube on the book they like. Build a cube tower for each book and stand them side by side. "
                   "ASK: 'Which tower is taller? Which book has more votes?' Count each tower: 6 and 8. '8 is more than 6.'"),
        dict(prompt="Who has more buttons, or is it the same?", svg=stack(caption(F(tenframe(7, s=50, col=PUR)), "Mariam", fs=26), caption(F(tenframe(7, s=50, col=GRN)), "Hamad", fs=26), gap=20),
             a="They have the same: 7 and 7",
             notes="Grab a handful of buttons and put them on a ten frame; a partner does the same. ASK: 'Who has more?' "
                   "Match the rows one to one: 'None left over. Mariam and Hamad have the same number.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the group with more.", svg=_w(rows_match(9, 6, "ball", "car", s=56, gap=10)),
             a="the balls (top row): 9 is more than 6"),
        dict(stars=1, prompt="Circle the ten frame with fewer.", svg=_w(stack(tenframe(10, s=54), tenframe(7, s=54), gap=24)),
             a="the bottom ten frame (7)"),
        dict(stars=2, prompt="Circle the 2 dominoes with the same number of spots.", svg=_w(stack(side(domino(2, 5, s=58), domino(4, 4, s=58), gap=24), domino(3, 4, s=58), gap=22)),
             a="2 and 5, and 3 and 4 (both 7)"),
        dict(stars=3, prompt="Draw a group with more dots than this group.", svg=_w(stack(F(tens_of("dot", 8, s=30, gap=12)), drawspace(300, 170), gap=20)),
             a="9 or 10 dots drawn (more than 8)"),
    ],
    exit=[
        dict(wide=True, prompt="1. Circle the group with more. 2. Compare the stars: same or different?",
             svg=side(rows_match(6, 8, "strawberry", "cookie", s=40, gap=10), F(rows_match(5, 5, "star", "star", s=34, gap=8)), gap=50), work="",
             a="8 cookies is more than 6 strawberries; the two rows of stars are the same (5 and 5, none left over)"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 2 · Compare numbers to 10"
L["guide_url"] = "https://drive.google.com/file/d/1bhGiBk-CeWs87iQCJnQPb3h6_Isi6OG1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children line up two groups one to one and say which has more, which has fewer, or that they are the same.</p>
<div class="dnm"><b>Do not miss:</b> match one to one; the group with some left over has more.</div>
<h4>Key model</h4><p>Two rows lined up one under the other, a line joining each pair; ten frames side by side.</p>
<h4>Avoid</h4><p>The &lt; and &gt; signs. Judging by how long a row looks when the objects are spread out.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: capacity, height.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Which group has more: 5 apples or 2?</li><li>Count 9 on a ten frame.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count a set to 10 or say which has more of 5 and 2, go back to Find 9 and 10 and compare small groups first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = the bigger number: some left over</li><li><b>fewer</b> = the smaller number: not enough</li><li><b>the same</b> = they match, none left over</li></ul>
<h4>Teacher words</h4><ul><li>“Which has more? Which has fewer?”</li><li>“How many did you count? How do you know?”</li></ul>
<h4>Routine</h4><p>Line them up, match one to one, look for any left over, count to check, say the stem.</p>
<h4>Resources</h4><p>Ten frames, counters, dominoes, buttons, multilink cubes, two picture books for the vote.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>10 apples and 8 pears lined up: the apples have more.</li><li>A domino: 6 here and 3 here, 9 in all.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks a spread-out row has more:</b> “Line them up. Match one to one.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Sort dominoes (fewer than 9, 9, more than 9), 10 and 9 on ten frames, a book vote with cube towers, then Mariam's and Hamad's buttons (the same).</p>
<h4>Watch for</h4><ul><li><b>Says “less” for fewer:</b> “We say fewer for things we count.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Counters and ten frames on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: more and fewer of two groups. Leave same (★★) and drawing more (★★★) until more and fewer are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>“Here are 6 strawberries and 8 cookies. Which has more?” (the cookies: 8)</li><li>“Two matched rows, none left over: same or different?” (the same)</li></ul>
<h4>Show call</h4><p>Spread 6 counters out in a long line and 8 bunched up. “Which has more? Let us match them.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“___ has more than ___.” “___ has fewer than ___.” “There are the same number of ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 2 slides and adult-led ideas (book vote, buttons on a ten frame, sort dominoes), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at full and empty, and at the tallest tower.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Use a real empty cup. Build the towers with cubes.")
for p, g in zip(L["prereq"], [
    _gd(intro="Two groups of apples. Which has more?",
        steps=["Look at both groups.", "Count each: 5 and 2.", "Circle the group with more."],
        tools=[{"k": "compare", "a": 5, "b": 2}, CT(5)],
        point="Compare small groups: match them one to one. The group with some left over has more.", say="“Which has more? How do you know?”", ell="Gesture: arms wide for more.",
        tier2="Real counters in two rows.", watch="Circling the group of 2. Response: “Count them. 5 and 2. Which has some left over when we match?”"),
    _gd(intro="Count the counters.",
        steps=["Count the top row: 5.", "Count on: 6, 7, 8, 9.", "Circle 9."],
        tools=[TF(9)],
        point="Count to 9. One number for each counter. The last number is how many.", say="“How many did you count? How do you know?”", ell="Frame: “There are 9.”",
        tier2="Touch each counter.", watch="Saying 10. Response: “Is the frame full? There is 1 gap, so it is not 10.”",
        stuck="Gate: if counting to 10 is not secure, redo Find 9 and 10 with touch and count."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will compare 2 groups.",
                       point="Match one to one; the group with some left over has more.",
                       ell="Pre-teach 3 words: more (arms wide), fewer (hands close), the same (two hands level).",
                       student="“___ has more than ___.” Rehearse: choral, partner, on your own.",
                       tier2="Two rows of real counters, one under the other.")
for p, g in zip(L["ido"], [
    _gd(intro="10 apples and 8 pears. Which group has more?",
        steps=["Line up the rows.", "Match one apple to one pear.", "Two apples are left over.", "Say: “10 is more than 8.”"],
        tools=[TF(10, 8), CT(10)],
        point="Matching one apple to one pear shows which has more: 2 apples have no partner, so apples have more.", say="“One apple, one pear. Which ones have no partner? So which has more?”", student="“The apples have more. The pears have fewer.”",
        ell="Frame: “___ has more than ___.”", tier2="Real fruit or counters to match.", watch="Counting only one row. Response: “Count both rows. Or match them: who has no partner?”"),
    _gd(intro="Look at the domino. What do you see?",
        steps=["Count this side: 6.", "Count that side: 3.", "Count all: 9.", "Say: “There are 9 dots in all.”"],
        tools=[TF(6, 3)],
        point="The domino shows 2 parts: 6 and 3. Together they make 9.", say="“What do you see? How do you see it?”", student="“I see 6 and 3. There are 9 in all.”",
        ell="Frame: “There are ___ here and ___ here.”", tier2="Put a counter on each spot.", watch="Counting a spot twice. Response: “Touch each spot once. Count one side, then keep going.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Count each domino. Is it 9, fewer than 9, or more than 9?",
        steps=["Count the spots.", "Is it 9?", "If not: is it more or fewer?", "Put it in the right box."],
        tools=[TF(9), {"k": "numbertrack", "from": 1, "to": 10, "marker": 9}],
        point="Fewer than 9 comes before 9 when we count; more than 9 comes after 9.", say="“Is it fewer than 9 or more than 9? How do you know?”", student="“6 is fewer than 9. 10 is more than 9.”",
        ell="Frame: “___ is fewer than 9.”", tier2="Use the number track: fewer is before 9, more is after.", watch="Calling 10 fewer. Response: “Find 10 on the track. Before or after 9? After is more.”"),
    _gd(intro="Two ten frames. Which has more?",
        steps=["Look for an empty box.", "One frame is full: 10.", "One has a gap: 9.", "Say: “10 is more than 9.”"],
        tools=[TF(10, 9)],
        point="10 is more than 9: the full frame has no gap; the other has 1 gap.", say="“Which has more? How do you know?”", student="“10 is more than 9. 9 is fewer than 10.”",
        ell="Frame: “___ is more than ___.”", tier2="Lay one frame above the other.", watch="Saying they are the same. Response: “Is there a gap? 1 gap means 1 fewer.”"),
    _gd(intro="Which book has more votes?",
        steps=["Stand the towers side by side.", "Find the taller tower.", "Count: 6 and 8.", "Say: “8 is more than 6.”"],
        tools=[{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "Book A", "len": 6, "color": "blue"}, {"name": "Book B", "len": 8, "color": "red"}]}],
        point="Cube towers compare two numbers. Each cube is one vote: the taller tower has more votes.", say="“Which book has more votes? How do you know?”", student="“Book B has more votes.”",
        ell="Frame: “Book ___ has more.”", tier2="Each child adds their own cube.", watch="Choosing by color. Response: “Color does not matter. Which tower is taller? Count them.”"),
    _gd(intro="Mariam and Hamad take buttons. Who has more?",
        steps=["Count Mariam's: 7.", "Count Hamad's: 7.", "Match them: none left over.", "Say: “They have the same.”"],
        tools=[TF(7, 7)],
        point="Equal groups match with none left over: 7 and 7 are the same.", say="“Who has more? How do you know?”", student="“Mariam and Hamad have the same number.”",
        ell="Two hands level: “the same”.", tier2="Match real buttons one to one.", watch="Saying one has more. Response: “Match them. Any left over? No. So they are the same.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Balls and cars. Which group has more?",
        steps=["Match each ball to a car.", "Look for some left over.", "Circle the group with more."],
        tools=[TF(9, 6), CT(9)],
        point="The balls have some with no partner, so 9 balls is more than 6 cars.", ell="Frame: “The balls have more.”", tier2="Draw lines to match first.",
        tell="“Match one to one. Who has some left over?”", watch="Circling the cars. Response: “Which row has some with no partner? That row has more.”"),
    _gd(intro="Two ten frames. Which has fewer?",
        steps=["Count each frame.", "Find the one with more empty boxes.", "Circle the one with fewer."],
        tools=[TF(10, 7)],
        point="7 is fewer than 10: the frame of 7 has 3 empty boxes.", ell="Frame: “7 is fewer than 10.”", tier2="Forced choice: point to one frame.",
        tell="“Fewer has more empty boxes, because fewer counters fill it.”", watch="Circling the full frame. Response: “Full is 10. Which one has empty boxes? It has fewer.”"),
    _gd(intro="Three dominoes. Two have the same number of spots.",
        steps=["Count each domino.", "Find two with the same number: 7 and 7.", "Circle those two."],
        tools=[TF(2, 5), TF(3, 4)],
        point="★★ The same number can look different: 2 and 5 make 7; 3 and 4 make 7.", ell="Frame: “These have the same number.”", tier2="Put counters on each domino and count.",
        tell="“Count all the spots on each one.”", watch="Choosing the two that look alike. Response: “Looking alike is not the same number. Count them.”"),
    _gd(intro="Draw a group with more dots than 8.",
        steps=["Count the dots: 8.", "Draw dots in the box.", "Count yours: more than 8."],
        tools=[TF(8), CT(9)],
        point="★★★ More than 8 means 9 or 10: a number after 8 when we count.", ell="Frame: “My group has more.”", tier2="Build it with counters first.",
        tell="“More than 8: 9 or 10.”", watch="Drawing 8. Response: “8 is the same, not more. 1 more than 8 is 9.”",
        reveals="Can make a group with more. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Which has more? Are the stars the same?",
        steps=["Match the strawberries and cookies.", "2 cookies are left over: 8 is more.", "Match the stars: none left over.", "Say: “They are the same.”"],
        tools=[{"k": "compare", "a": 6, "b": 8}, {"k": "compare", "a": 5, "b": 5}],
        point="Compare 6 and 8 by matching or counting: the group with some left over has more; equal sets have none left over.", reveals="Says 8 has more and matched sets are the same. Note who judges by length.",
        ell="Frames: “___ has more.” “They are the same.”", tier2="Allow counters to match.",
        watch="Judging by length. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(5), _E[0], w.shape_pick("circle", ["triangle", "circle", "square"], "circle", when="last term"), _E[1]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(tools, support), ...]}; adds tools at the top (if the note has none) and the support card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
TOW = lambda a, b, na, nb: {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True,
                            "items": [{"name": na, "len": a, "color": "red"}, {"name": nb, "len": b, "color": "blue"}]}
MATCH = lambda a, b: f"Make a row of {a} counters and a row of {b} under it."
_add26(L, {
    "prereq": [
        (None, _S([MATCH(5, 2), "Match one to one. 3 are left over in the top row."], ["Draw 5 dots and 2 dots under them.", "Draw a line for each pair."],
                  "“The 5 apples have some left over. 5 is more than 2.”", [CMP(5, 2), TOW(5, 2, "apples (top)", "apples (bottom)")])),
        (None, _S(["Put 9 counters on a ten frame.", "Count: 5 on the top row, then 6, 7, 8, 9.", "1 box is empty."], ["Draw a ten frame with 1 empty box.", "Count the dots: 9."],
                  "“1 gap: it is 1 fewer than 10. It is 9.”", [TF(9), {"k": "numbertrack", "from": 1, "to": 10, "marker": 9}])),
    ],
    "ido": [
        (None, _S([MATCH(10, 8), "Match one apple to one pear.", "2 apples have no partner."], ["Draw a cube tower of 10 and a tower of 8.", "The taller tower shows more."],
                  "“10 apples, 8 pears. The apples have more. The pears have fewer.”", [CMP(10, 8), TOW(10, 8, "apples", "pears")])),
        (None, _S(["Put 6 red and 3 yellow counters on a ten frame.", "Count all: 9."], ["Draw the domino.", "Ring the 6, ring the 3. Count all: 9."],
                  "“6 here and 3 here. 9 in all.”", [TF(6, 3), {"k": "dotcards", "n": 9, "layout": "domino", "parts": [6, 3]}])),
    ],
    "wedo": [
        (None, _S(["Make each domino with counters on a ten frame.", "Count: 9, 10, 6.", "Put each on the floor track: before 9, on 9, or after 9."],
                  ["Point to 9 on the track.", "Before 9 is fewer. After 9 is more."], "“6 is fewer than 9. 10 is more than 9.”",
                  [{"k": "numbertrack", "from": 1, "to": 10, "marker": 9}, TF(9)])),
        (None, _S(["Fill one ten frame. Put 9 on the other.", "Match the rows: 1 box has no partner."], ["Draw both frames.", "Ring the empty box."],
                  "“The full frame has 10. 10 is more than 9.”", [TF(10, 9), CMP(10, 9)])),
        (None, _S(["Build 2 cube towers: 6 and 8.", "Stand them side by side."], ["Draw both towers.", "Count the cubes: 6 and 8."],
                  "“Each cube is one vote. Book B has more votes: 8.”", [TOW(6, 8, "Book A", "Book B"), CMP(6, 8)])),
        (None, _S(["Put 7 buttons on each ten frame.", "Match the rows one to one: none left over."], ["Draw 7 dots and 7 dots.", "Draw a line for each pair."],
                  "“None left over. Mariam and Hamad have the same.”", [TF(7, 7), CMP(7, 7)])),
    ],
    "youdo": [
        (None, _S([MATCH(9, 6), "Match one to one: 3 balls are left over."], ["Draw lines from each ball to a car.", "Circle the row with some left over."],
                  "“9 balls, 6 cars. 9 is more than 6.”", [CMP(9, 6), TOW(9, 6, "balls", "cars")])),
        (None, _S(["Put 10 counters on one frame and 7 on the other.", "Count the empty boxes: 0 and 3."], ["Draw both frames.", "Ring the empty boxes."],
                  "“7 has 3 empty boxes. 7 is fewer than 10.”", [TF(10, 7), CMP(10, 7)])),
        (None, _S(["Put counters on each domino.", "Count each: 7, 8, 7.", "Find the two 7s."], ["Write the number under each domino.", "Circle the two that match."],
                  "“2 and 5 is 7. 3 and 4 is 7. The same number.”", [{"k": "dotcards", "n": 7, "layout": "domino", "parts": [2, 5]}, {"k": "dotcards", "n": 7, "layout": "domino", "parts": [3, 4]}])),
        (None, _S(["Put 8 counters on a ten frame.", "Add 1 more: 9. That is more than 8."], ["Draw 8 dots.", "Draw 1 more dot: 9."],
                  "“More than 8 is 9 or 10.”", [TF(8), {"k": "numbertrack", "from": 1, "to": 10, "marker": 8}])),
    ],
    "exit": [
        (None, _S([MATCH(8, 6), "Match: 2 cookies are left over.", "Make 2 rows of 5 stars: none left over."], ["Draw lines to match.", "Circle the row with some left over."],
                  "“8 cookies is more than 6. The stars are the same: 5 and 5.”", [CMP(6, 8), CMP(5, 5)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1 to 5.", "Say 5."],
          point="One hand is 5 fingers. The last number is how many.", ell="Frame: “There are 5 fingers.”", tier2="Show 5 fingers and count them together.",
          watch="Counting the thumb twice. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 5, "hide": True}],
          support=_S(["Hold up 1 hand.", "Touch each finger and count: 1 to 5."], ["Draw 5 dots.", "Check off each dot as you count."],
                     "“1 hand is 5.”", [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5, "frames": 1}])),
    _gd26(intro="In this box we find the empty cup.", steps=["Look at the 3 cups.", "Find the cup with no water.", "Circle it."],
          point="Empty means nothing inside.", ell="Frame: “This cup is empty.”", tier2="Show a real empty cup and a full cup.",
          watch="Circling the cup with a little water. Response: “Is there any water? Empty has none.”", tools=[{"k": "jug", "scale": False, "jugs": [0.6, 1, 0]}],
          support=_S(["Pour all the water out of a cup.", "Look inside: nothing. Empty."], ["Draw 3 cups.", "Color water in 2. Leave 1 empty."],
                     "“Nothing inside: empty.”", [{"k": "jug", "scale": False, "jugs": [0.6, 1, 0]}])),
    _gd26(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one.", "Circle it."],
          point="A circle is round. It has no corners and no straight sides.", ell="Frame: “This is a circle. It is round.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Does it have corners? A circle has none.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "hideNames": True}],
          support=_S(["Hold a triangle, a circle and a square tile.", "Run a finger around each edge. Find the round one."], ["Draw a circle.", "Show it has no corners."],
                     "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["vertices"]}])),
    _gd26(intro="In this box we find the tallest tower.", steps=["Look at the 3 tops.", "Find the highest top.", "Circle the orange tower."],
          point="The tallest reaches up highest. The towers stand on the same line.", ell="Frame: “The orange tower is the tallest.”", tier2="Build the towers: 3, 2 and 5 cubes.",
          watch="Circling the green tower. Response: “Look at the tops. Which is highest?”",
          tools=[{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "green", "len": 3, "color": "green"}, {"name": "purple", "len": 2, "color": "purple"}, {"name": "orange", "len": 5, "color": "orange"}]}],
          support=_S(["Build towers of 3, 2 and 5 cubes.", "Lay a book on each top. The highest is the tallest."], ["Draw a line across the highest top.", "Circle the tower that touches it."],
                     "“5 cubes reaches highest. Orange is the tallest.”",
                     [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "green", "len": 3, "color": "green"}, {"name": "purple", "len": 2, "color": "purple"}, {"name": "orange", "len": 5, "color": "orange"}]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_TT = lambda a, c: b.TF(a, c, frames=2)
_H = lambda *it: b.UM(*it, mode="height", unit="cubes", units=True)
set_best(L, {
    "warm": [
        [b.FG(5, hide=True), b.FV(5), b.FD(5, "fingers")],
        [b.JUG(0.6, 1, 0), b.POUR(["cup", "cup", "cup"], [0.6, 1, 0], ask="empty")],
        [b.S2("triangle", "circle", "square", show=["vertices"], hide=True), b.HUNT(["clock", "plate", "sign"], ["circle"], mode="2d", ask="circle")],
        [_H(("green", 3, "green"), ("purple", 2, "purple"), ("orange", 5, "orange")), b.CT(3, 2, 5)],
    ],
    "prereq": [
        [b.ML(5, 2, "apple", "apple"), b.CMP(5, 2), b.CT(5, 2)],
        [b.TF(9), b.NT(1, 10, marker=9), b.FD(9, "tenframe")],
    ],
    "ido": [
        [b.ML(10, 8, "apple", "pear"), b.CMP(10, 8), _TT(10, 8)],
        [_TT(6, 3), b.DC(9, "domino", parts=[6, 3]), b.FD(9, "domino", parts=[6, 3])],
    ],
    "wedo": [
        [b.NT(1, 10, marker=9), b.TF(9), b.DC(9, "domino", parts=[4, 5])],
        [_TT(10, 9), b.ML(10, 9), b.CMP(10, 9)],
        [_H(("Book A", 6, "blue"), ("Book B", 8, "red")), b.CMP(6, 8), b.ML(6, 8, mode="towers")],
        [b.ML(7, 7, "button", "button"), _TT(7, 7), b.CMP(7, 7)],
    ],
    "youdo": [
        [b.ML(9, 6, "ball", "car", spread="tricky"), b.CMP(9, 6), _TT(9, 6)],
        [_TT(10, 7), b.CMP(10, 7), b.ML(10, 7)],
        [b.DC(7, "domino", parts=[2, 5]), b.DC(7, "domino", parts=[3, 4]), _TT(2, 5)],
        [b.TF(8), b.NT(1, 10, marker=8), b.CMP(8, "?", answer=9)],
    ],
    "exit": [
        [b.ML(8, 6, "cookie", "strawberry"), b.CMP(6, 8), b.ML(5, 5, "star", "star")],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(5), b.FV(5)), (b.POUR(["cup"], [1], ask="empty"), b.JUG(0.6, 1, 0)), (b.PB(["triangle", "square"]), b.S2("triangle", "circle", "square", show=["vertices"])),
             (b.CT(3, 2, 5), _H(("green", 3, "green"), ("purple", 2, "purple"), ("orange", 5, "orange")))],
    "prereq": [(b.ML(5, 2, "counter", "counter"), b.ML(5, 2, "dot", "dot")), (b.TF(9), b.NT(1, 10, marker=9))],
    "ido": [(b.ML(10, 8, "counter", "counter"), _H(("apples", 10, "red"), ("pears", 8, "blue"))), (_TT(6, 3), b.DC(9, "domino", parts=[6, 3]))],
    "wedo": [(b.TF(9), b.NT(1, 10, marker=9)), (_TT(10, 9), b.ML(10, 9)), (b.CT(6, 8), _H(("Book A", 6, "red"), ("Book B", 8, "blue"))), (_TT(7, 7), b.ML(7, 7))],
    "youdo": [(b.ML(9, 6, "counter", "counter"), b.ML(9, 6, "ball", "car")), (_TT(10, 7), b.TF(7)), (b.DC(7, "domino", parts=[2, 5]), b.DC(7, "domino", parts=[3, 4])),
              (b.TF(8, 1), b.NT(1, 10, marker=8))],
    "exit": [([b.ML(8, 6, "counter", "counter"), b.ML(5, 5, "counter", "counter")], [b.CMP(6, 8), b.CMP(5, 5)])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fingers', 'n': 5, 'hide': True}),
        dict(mode='point', prompt='Point to the empty cup.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the right cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 1, 0]}),
        dict(mode='point', prompt='Point to the circle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the tallest tower.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the orange tower (right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'green', 'len': 3, 'color': 'green'}, {'name': 'purple', 'len': 2, 'color': 'purple'}, {'name': 'orange', 'len': 5, 'color': 'orange'}], 'unit': 'cubes', 'units': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the group with more.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the 5 apples (top)', tool={'k': 'matchline', 'a': 5, 'b': 2, 'kind_a': 'apple', 'kind_b': 'apple'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'tenframe', 'count': 9}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the group with more.', correct_when='Points to the apples: 10 apples is more than 8 pears', tool={'k': 'matchline', 'a': 10, 'b': 8, 'kind_a': 'apple', 'kind_b': 'pear'}),
        dict(mode='say', prompt='Tell me what you see.', frame='There are 6 here and 3 here. There are ___ dots in all.', correct_when='Says it (or points while the adult says it): “There are 6 here and 3 here. There are 9 dots in all.”', tool={'k': 'tenframe', 'count': 6, 'count2': 3, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='sort', prompt='Put each domino in its box.', groups={'fewer than 9': ['3 and 3'], '9 spots': ['4 and 5'], 'more than 9': ['5 and 5']},
             pics={'3 and 3': domino(3, 3, s=64), '4 and 5': domino(4, 5, s=64), '5 and 5': domino(5, 5, s=64)},
             correct_when='Sorts it: fewer than 9: 3 and 3 (6); 9 spots: 4 and 5; more than 9: 5 and 5 (10)', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 9}),
        dict(mode='point', prompt='Point to the ten frame with more.', correct_when='Points to the full ten frame: 10 is more than 9', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='point', prompt='Point to the book with more votes.', correct_when='Points to Book B: 8 votes is more than 6 votes', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Book A', 'len': 6, 'color': 'blue'}, {'name': 'Book B', 'len': 8, 'color': 'red'}], 'unit': 'cubes', 'units': True}),
        dict(mode='tap', card='word', prompt='Who has more buttons, or is it the same?', choices=['Mariam', 'Hamad', 'the same'], answer='the same', correct_when='Taps “the same”: 7 and 7', tool={'k': 'matchline', 'a': 7, 'b': 7, 'kind_a': 'button', 'kind_b': 'button'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the group with more.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the balls (top row): 9 is more than 6', tool={'k': 'matchline', 'a': 9, 'b': 6, 'kind_a': 'ball', 'kind_b': 'car', 'spread': 'tricky'}),
        dict(mode='point', prompt='Point to the ten frame with fewer.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom ten frame (7)', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='point', prompt='Point to the 2 dominoes with the same number of spots.', correct_when='Points to 2 and 5, and 3 and 4 (both 7)', tool={'k': 'dotcards', 'n': 7, 'layout': 'domino', 'parts': [2, 5]}),
        dict(mode='build', prompt='Use counters on the ten frame to show a group with more dots than this group.', correct_when='Builds it: 9 or 10 dots drawn (more than 8)', tool={'k': 'tenframe', 'count': 8}),
    ],
    "exit": [
        dict(mode='point', prompt='Are the 2 rows of stars the same or different?', choices=['same', 'different'], answer='same', at='left', correct_when='Points to 8 cookies is more than 6 strawberries; the two rows of stars are the same (5 and 5, none left over)', tool={'k': 'matchline', 'a': 8, 'b': 6, 'kind_a': 'cookie', 'kind_b': 'strawberry'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do 1 type): the fish and ducks are lined up and matched; children say which group has more
add_problem(L, "wedo", dict(prompt="Find the group with more.", svg=rows_match(7, 9, "fish", "duck", s=60, lines=True),
                            a="the ducks: 9 ducks is more than 7 fish",
                            notes="Partly worked: the groups are lined up and each fish is matched to a duck. Children find the ducks with no fish and say which group has more. "
                                  "ASK: 'Does every duck have a fish?' (no, 2 ducks have none) All say: 'The ducks have more. The fish have fewer.'"),
            dict(intro="In this problem we finish the last step.", point="Each fish is matched to a duck. 2 ducks have no fish, so the ducks have more: 9 is more than 7.",
                 steps=["The rows are lined up, one under one.", "Each fish has a line to a duck.", "Children point to the 2 ducks with no fish and say: the ducks have more."],
                 say="“Which group has some left over? So which group has more?”", student="“The ducks have more. The fish have fewer.”",
                 ell="Frame: “___ has more than ___.”", tier2="Make a row of 7 counters and a row of 9 under it.",
                 watch="Choosing the fish. Response: “Look for the ones with no partner. Which row has some left over?”",
                 stuck="Reteach the prerequisite: match one to one: give each child a cup. “Does every child have a cup? Who has none?”",
                 tools=[CMP(7, 9), TOW(7, 9, "fish", "ducks")]),
            _S([MATCH(7, 9), "Match one to one. 2 are left over in the bottom row."], ["Draw 7 dots and 9 dots under them.", "Draw a line for each pair."],
               "“The ducks have some left over. 9 is more than 7.”", [CMP(7, 9), TOW(7, 9, "fish", "ducks")]),
            best=[b.ML(7, 9, "fish", "duck"), b.CMP(7, 9), _TT(7, 9)], tools=(b.ML(7, 9, "counter", "counter"), b.ML(7, 9, "fish", "duck")),
            nopencil=dict(mode='point', prompt='Point to the group with more.', choices=['top', 'bottom'], answer='bottom', at='bottom',
                          correct_when='Points to the ducks (bottom row): 9 is more than 7', tool={'k': 'matchline', 'a': 7, 'b': 9, 'kind_a': 'fish', 'kind_b': 'duck'}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: circle the group with more (9 balls and 6 cars, then 5 apples and 8 pears, 10 ducks and 7 fish new)
def _more(a, c, k1, k2, p1, p2, at):
    big, where, kb, kl = (a, "top", p1, p2) if a > c else (c, "bottom", p2, p1)
    small = min(a, c)
    prob = dict(stars=1, prompt="Circle the group with more.", svg=_w(rows_match(a, c, k1, k2, s=56, gap=10)), a=f"the {kb} ({where} row): {big} is more than {small}")
    note = dict(intro=f"In this problem we compare {a} {p1} and {c} {p2}.", point=f"★ Match one to one. {big - small} {kb} have no partner, so the {kb} have more: {big} is more than {small}.",
                steps=["Look at the 2 rows.", "Match each one on top to one below.", "Find the ones left over.", f"Circle the {where} row."],
                tell="“Which row has some left over?”", ell=f"Frame: “The {kb} have more.”", tier2=f"Make a row of {a} counters and a row of {c} under it.",
                watch=f"Circling the {kl}. Response: “Match them. Which row has some left over? That row has more.”",
                stuck="Reteach the prerequisite: match one to one: give each child a cup. “Does every child have a cup? Who has none?”",
                tools=[CMP(a, c), TOW(a, c, p1, p2)])
    sup = _S([MATCH(a, c), f"Match one to one: {big - small} {kb} are left over."], [f"Draw lines from each one on top to one below.", "Circle the row with some left over."],
             f"“{a} {p1}, {c} {p2}. {big} is more than {small}.”", [CMP(a, c), TOW(a, c, p1, p2)])
    add_problem(L, "youdo", prob, note, sup, best=[b.ML(a, c, k1, k2), b.CMP(a, c), _TT(a, c)], tools=(b.ML(a, c, "counter", "counter"), b.ML(a, c, k1, k2)),
                nopencil=dict(mode='point', prompt='Point to the group with more.', choices=['top', 'bottom'], answer=where, at=where,
                              correct_when=f'Points to the {kb} ({where} row): {big} is more than {small}', tool={'k': 'matchline', 'a': a, 'b': c, 'kind_a': k1, 'kind_b': k2}),
                at=at)


_more(5, 8, "apple", "pear", "apples", "pears", 1)
_more(10, 7, "duck", "fish", "ducks", "fish", 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_M1 = "Reteach the prerequisite: match one to one: give each child a cup. “Does every child have a cup? Who has none?”"
_C1 = "Reteach the prerequisite: count to 10: touch each counter once and say one number for each. The last number is how many."
fill_teacher(L, {
    "prereq": [(None, _M1), (None, None)],
    "ido": [(None, _M1), (None, _C1)],
    "wedo": [(None, None), (None, _C1), (None, "Reteach the prerequisite: a full ten frame is 10: fill one with counters and count to 10."),
             (None, "Reteach the prerequisite: taller and shorter: stand 2 cube towers side by side. Which goes up higher?"), (None, _M1)],
    "youdo": [(None, _M1), (None, None), (None, None), (None, "Reteach the prerequisite: a full ten frame is 10: fill one with counters and count to 10."), (None, _C1),
              (None, "Reteach the prerequisite: 1 more: put 8 counters down, add 1, count again.")],
    "exit": [("“Which group has more? How do you know? Are the stars the same or different?”", _M1)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Circle the group with more." (all that fit beside the exit ticket)
