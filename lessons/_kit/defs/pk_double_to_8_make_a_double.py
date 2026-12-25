"""PK4 · Double to 8 (make a double) (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 8: the teaching slides (here is a doubling pot: if we put 1
strawberry into the pot, what will come out? "Double 1 is 2"; 4 dots: "Double 4 is 8"; 3 cubes: "Double 3 is 6";
2 apples: "Double 2 is 4"; your turn: a magic doubling pot, children predict what double will come out), the step page
(adult-led ideas: butterflies, fold-paint, barrier game) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, numcard, numcards, grid_of, line_of, one, pattern, pkpic
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, attach, magic_pot, arrow, tenframe, thumbs, ladybug, vessel, sock, qbox, pick, PAPER, INK
from defs._k_addition import RED, BLU


def _pot(inp, out=None, s=170):
    """something goes into the doubling pot; what comes out (or a ?)."""
    return side(inp, arrow(60, 34), magic_pot(s), arrow(60, 34), out if out is not None else qbox(80), gap=12)


def _cubes(n, s=56, col="#c0392b"):
    return svg._svg(8 + n * (s + 10) - 10, s + 8, "".join(pkpic("cube", 4 + s / 2 + i * (s + 10), 4 + s / 2, s, col) for i in range(n)))


def _sockpair(c1, c2, s=60):
    return F(svg._svg(2 * s + 30, s + 8, sock(4 + s / 2, 4 + s / 2, s / 2, c1) + sock(26 + s * 1.5, 4 + s / 2, s / 2, c2)), pad=8)


def _empty(w=150, h=110):
    return svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="2.6" stroke-dasharray="10 6"/>')


L = dict(
    id="PK_Double_to_8_make_a_double", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole"],
    grade="PK4",
    title="Double to 8 (make a double)",
    ican="I can make a double.",
    ccss="K.OA.A.1",
    wrm="WRM Reception · Spring Block 3 · Step 8",
    warm_domains=["Number", "Number", "Capacity", "Pattern"],
    warm=[],
    prereq=[
        dict(q=f'Double or not double? Circle.{V(side(die(2, s=80), die(2, s=80), thumbs(True, 70), thumbs(False, 70), gap=22))}', a="double (thumb up): 2 and 2", slide="Double or not double? Circle."),
        dict(q=f'Circle 3 cubes.{V(stack(F(_cubes(2, s=40)), F(_cubes(3, s=40)), F(_cubes(4, s=40)), gap=8))}', a="the middle group (3 cubes)", slide="Circle 3 cubes."),
    ],
    intro=dict(
        vocab=[("double", "the same and the same again"), ("same", "an equal amount"), ("ten frame", "2 rows of 5 boxes")],
        svg=side(tenframe(3, s=60), arrow(70, 34), tenframe(6, s=60, order="pair"), gap=24),
        rule="To make a double, make the same again.",
        stem="Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Put 1 strawberry into the doubling pot. What comes out?", svg=_pot(one("strawberry", 70)),
             a="2 strawberries. “Double 1 is 2.”",
             notes="Show a pot (a big bowl). SAY: 'This is a doubling pot. What goes in comes out double.' Put in 1 strawberry. "
                   "ASK: 'What will come out?' Take 2 strawberries out. SAY: 'The same and the same again. Double 1 is 2.'"),
        dict(prompt="Put 4 dots into the doubling pot. What comes out?", svg=_pot(die(4, s=80)),
             a="2 dice of 4: 8 dots. “Double 4 is 8.”",
             notes="Put in a die of 4. ASK: 'Predict: what comes out?' Take out 2 dice of 4. Count all: 8. All say: 'Double 4 is 8.'"),
    ],
    wedo=[
        dict(prompt="Put 3 cubes into the doubling pot. What comes out?", svg=_pot(_cubes(3, s=44)),
             a="6 cubes: 3 and 3. “Double 3 is 6.”",
             notes="Children predict with fingers: 3 on each hand. Take out 3 and 3 cubes. Count: 6. All say: 'Double 3 is 6.'"),
        dict(prompt="Put 2 apples into the doubling pot. What comes out?", svg=_pot(line_of("apple", 2, s=60, gap=10)),
             a="4 apples. “Double 2 is 4.”",
             notes="A child predicts. Take out 2 and 2 apples. Count: 4. All say: 'Double 2 is 4.'"),
        dict(prompt="Make the double on the ten frame.", svg=tenframe(3, s=96), a="3 more in the bottom row: 6. “I have made double 3.”",
             notes="3 counters on the top row. SAY: 'Make the same on the bottom row.' A child puts 3 under them. ASK: 'Is it the same?' "
                   "Count all: 6. All say: 'I have made double 3. Double 3 is 6.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the same again. Make double 2.", svg=_w(stack(F(grid_of("apple", 2, per=2, s=80, gap=24)), _empty(240, 130), gap=24)),
             a="2 apples drawn: double 2 is 4"),
        dict(stars=1, prompt="Make double 3. Draw 3 more.", svg=_w(tenframe(3, s=64)), a="3 counters drawn in the bottom row: 6"),
        dict(stars=2, prompt="Put 4 in the doubling pot. Circle what comes out.", svg=_w(stack(side(die(4, s=70), arrow(50, 30), magic_pot(130), gap=10),
                                                                                       numcards([6, 7, 8], w=56, h=62, fs=44, gap=18, write=False), gap=16)),
             a="8 (double 4 is 8)"),
        dict(stars=3, prompt="Make the wings the same. Draw the spots.", svg=_w(ladybug(3, 0, s=230)), a="3 spots drawn on the other wing: double 3 is 6"),
    ],
    exit=[
        dict(wide=True, prompt="Make the double. Count all.", svg=tenframe(4, s=90), work="",
             a="4 more in the bottom row: double 4 is 8; then makes double 3 with cubes and says “I have made double 3.”"),
    ],
)
L["warm4"] = [
    W("Count the ducks.", grid_of("duck", 5, per=3, s=60, gap=16), "5", "Count the ducks.", "Number", "fluency"),
    W("Circle the pair of socks.", stack(_sockpair(RED, BLU), _sockpair(RED, RED), gap=14), "the bottom pair (2 red socks)", "Circle the pair of socks.", "Number", "last week"),
    W("Circle the <b>empty</b> glass.", side(F(vessel("glass", 1, s=1.0)), F(vessel("glass", 0, s=1.0)), gap=30), "the glass on the right", "Circle the empty glass.", "Capacity", "last month"),
    W("What comes next? Circle it.", stack(pattern(["car", "ball", "car"], s=54, gap=10), pick(["car", "ball"], s=50), gap=14),
      "the ball", "Car, ball, car ... What comes next?", "Pattern", "last term"),
]
L["student_intro"] = "In this lesson we will make doubles."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 8), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 8 · Double to 8 (make a double)"
L["guide_url"] = "https://drive.google.com/file/d/1f3nWZ5YwITS-1oFqyeMUs4pa0pqbIuQq/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We make a double by building the same amount again, and we predict: “Double ___ is ___.” “I have made double ___.”</p>
<div class="dnm"><b>Do not miss:</b> predict first, then make the same again and count all.</div>
<h4>Key model</h4><p>The doubling pot; a ten frame with the same on the top row and the bottom row.</p>
<h4>Avoid</h4><p>+ and = signs. Doubles past 8.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), pairs (last week), capacity (last month), patterns (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Say if 2 and 2 is a double.</li><li>Find a group of 3.</li></ul>
<div class="dnm"><b>Gate:</b> this step needs Step 7. If children cannot yet recognize a double, go back and sort “double or not double?” first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = the same and the same again</li><li><b>same</b> = an equal amount</li><li><b>ten frame</b> = 2 rows of 5 boxes</li></ul>
<h4>Teacher words</h4><ul><li>“What will come out of the pot?”</li><li>“Make the same again.”</li><li>“What have you made?”</li></ul>
<h4>Routine</h4><p>Say the amount, predict the double, make the same again, count all, say the stem.</p>
<h4>Resources</h4><p>A big pot or bowl (the doubling pot), strawberries, dice, cubes, apples, ten frames, counters, paint and paper for butterflies.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1 strawberry in, 2 out: double 1 is 2.</li><li>4 dots in, 8 out: double 4 is 8.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds 1, not the same again:</b> “Make the same again. 4 and 4.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>3 cubes (6), 2 apples (4), then make double 3 on a ten frame, top row and bottom row.</p>
<h4>Watch for</h4><ul><li><b>Counts only the new part:</b> “Count all of them.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and a ten frame on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: make the same again and count all. Leave the pot (★★) and ladybug wings (★★★) until making a double is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, make and say)</h4><ul><li>4 counters on the top row: “Make the double.” Count all: double 4 is 8.</li><li>“Make double 3 with cubes. What have you made?” (double 3 is 6)</li></ul>
<h4>Show call</h4><p>Put 2 in the pot. “What will come out? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“Double ___ is ___.” “I have made double ___.” “I made the same, and the same again.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 8 slides and adult-led ideas (doubling pot, butterflies, fold-paint), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each duck; hold real socks; pour out a real glass; say the pattern aloud: car, ball, car.")
L["learn_guide"] = _gd(intro="In this lesson we will make doubles.",
                       point="To make a double, make the same again, then count all.",
                       ell="Pre-teach 3 words: double (two hands the same), same (hands level), ten frame (point to the 2 rows).",
                       student="“Double ___ is ___.” “I have made double ___.” Rehearse: choral, partner, on your own.",
                       tier2="Build on a ten frame: the same on the top row and the bottom row.")
attach(L,
    prereq=[
        _gd(intro="In this problem we decide: double or not double?", steps=["Count each dice: 2 and 2.", "The same: double.", "Circle thumbs up."],
            point="A double is the same number twice: 2 and 2.", say="“Is this a double? How do you know?”", ell="Frame: “It is a double.”",
            tier2="Sort real dice pairs: double or not.",
            watch="Circling thumbs down. Response: “Count each group: 2 and 2. The same, so a double.”",
            stuck="Gate: if doubles are not recognized, sort “double or not double?” dice pairs first."),
        _gd(intro="In this problem we find 3 cubes.", steps=["Count each group.", "Find 3.", "Circle it."],
            tools=[{"k": "counters", "n": 3, "color": "red"}],
            point="Find an amount by counting: stop when you say 3. The last number is how many.", say="“Show me 3 cubes. How do you know it is 3?”", ell="Frame: “There are 3 cubes.”",
            tier2="Count out 3 real cubes.",
            watch="Circling 4. Response: “Count again. Stop at 3: that is how many.”"),
    ],
    ido=[
        _gd(intro="In this problem we put 1 strawberry into the doubling pot.", steps=["1 goes in.", "Predict: what comes out?", "Take out 2.", "Say: “Double 1 is 2.”"],
            tools=[{"k": "partwhole", "whole": 2, "parts": [1, 1]}],
            point="Double means the same again. 1 goes in, 1 and 1 more come out: 2.", say="“What will come out of the pot? Why?”", student="“Double 1 is 2.”",
            ell="1 finger on each hand.", tier2="Use a real bowl and real fruit.",
            watch="Predicting 1. Response: “Double means the same again: 1 and 1 more. Count: 2.”"),
        _gd(intro="In this problem we put 4 dots into the doubling pot.", steps=["4 goes in.", "Predict: 4 and 4.", "Count all: 8.", "Say: “Double 4 is 8.”"],
            tools=[{"k": "tenframe", "count": 8}],
            point="Double 4 is 8: 4 and the same 4 again.", say="“Predict. What comes out? How do you know?”", student="“Double 4 is 8.”",
            ell="Frame: “Double ___ is ___.”", tier2="Show 4 fingers on each hand.",
            watch="Predicting 5. Response: “5 is 1 more. Double is the same again: 4 and 4.”"),
    ],
    wedo=[
        _gd(intro="In this problem we put 3 cubes into the doubling pot.", steps=["3 goes in.", "Predict: 3 and 3.", "Count all: 6.", "Say: “Double 3 is 6.”"],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="Double 3 is 6: 3 on one hand and 3 on the other.", say="“Show me with your fingers. How many in all? Why?”", student="“Double 3 is 6.”",
            ell="3 fingers on each hand.", tier2="Build 3 and 3 with real cubes.",
            watch="Counting only 3. Response: “3 is one hand. A double has the same again. Count all of them.”"),
        _gd(intro="In this problem we put 2 apples into the doubling pot.", steps=["2 goes in.", "Predict: 2 and 2.", "Count all: 4.", "Say: “Double 2 is 4.”"],
            tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}],
            point="Double 2 is 4: 2 and the same 2 again.", say="“What comes out? How do you know?”", student="“Double 2 is 4.”",
            ell="Frame: “Double ___ is ___.”", tier2="Use real apples.",
            watch="Saying 3. Response: “3 is 1 more. The same again: 2 and 2. Count: 4.”"),
        _gd(intro="In this problem we make the double on the ten frame.", steps=["Look at the top row: 3.", "Put 3 in the bottom row.", "Count all: 6.", "Say: “I have made double 3.”"],
            tools=[{"k": "tenframe", "count": 3}],
            point="Make the same again: each counter on the top row gets one under it.", say="“Make the same on the bottom row. How do you know it is the same?”", student="“I have made double 3. Double 3 is 6.”",
            ell="Point top, point bottom: “the same”.", tier2="Put each counter under one on the top row.",
            watch="Putting 4 in the bottom row. Response: “Is it the same? Match each one: one under one.”"),
    ],
    youdo=[
        _gd(intro="In this problem we draw the same again.", steps=["Count the apples: 2.", "Draw 2 apples in the box.", "Count all: 4."],
            tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}],
            point="Double 2: draw the same again, 2 more. 2 and 2 is 4.", ell="Frame: “I have made double 2.”", tier2="Put 2 real counters, then 2 more.",
            tell="“Draw the same.”",
            watch="Drawing 1 or 3. Response: “Count the first box: 2. A double is the same: draw 2.”"),
        _gd(intro="In this problem we make double 3 on the ten frame.", steps=["Look at the top row: 3.", "Draw 3 in the bottom row.", "Count all: 6."],
            tools=[{"k": "tenframe", "count": 3}],
            point="Double 3: one counter under each top counter, so the rows are the same: 6.", ell="Frame: “Double 3 is 6.”", tier2="Put real counters under each one.",
            tell="“One under each counter.”",
            watch="Filling the whole bottom row. Response: “The same as the top: 3. One under each.”"),
        _gd(intro="In this problem we predict what comes out of the pot.", steps=["4 goes in.", "Think: 4 and 4.", "Circle 8."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}],
            point="★★ Double 4 is 8: 4 and the same 4 again.", ell="Frame: “Double 4 is 8.”", tier2="Show 4 fingers on each hand.",
            tell="“Double: the same again.”",
            watch="Circling 6 or 7. Response: “4 and 4. Show it on your fingers. Count all.”"),
        _gd(intro="In this problem we make the ladybug wings the same.", steps=["Count the spots: 3.", "Draw 3 on the other wing.", "Say: “Double 3 is 6.”"],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="★★★ Make a double by matching both sides: the same spots on each wing.", ell="Frame: “I have made double 3.”", tier2="Fold-paint a real butterfly.",
            tell="“Make both wings the same.”",
            watch="Drawing spots anywhere. Response: “Count one wing: 3. A double needs the same on the other wing.”", reveals="Builds the same again and says the double. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we make double 4.", steps=["Look at the top row: 4.", "Put 4 in the bottom row.", "Count all: 8.", "Say: “Double 4 is 8.”"],
            tools=[{"k": "tenframe", "count": 4}],
            point="Build the same again and count to 8; a double is the same number twice.", reveals="Builds 4 under 4, says “Double 4 is 8”; makes double 3 with cubes.",
            ell="Frame: “I have made double ___.”", tier2="Allow real counters.",
            watch="Adding 1 instead of the same again. Note it; do not correct during the exit ticket."),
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

_PW = lambda a, b: {"k": "partwhole", "whole": a + b, "parts": [a, b]}
_DC = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}
_add26(L, {
    "prereq": [
        (None, [{"k": "dice", "n": 2, "values": [2, 2]}], _S(["Put 2 counters on each dice.", "Line up the 2 rows. None left over: the same."], ["Count each dice: 2 and 2.", "Same: thumb up."],
                        "“2 and 2 are the same: a double.”", [{"k": "dice", "n": 2, "values": [2, 2]}, _DC(2, 2)])),
        (None, None, _S(["Make towers of 2, 3 and 4 cubes.", "Count each tower. Find 3."], ["Touch each cube and count.", "Circle the group of 3."],
                        "“Stop counting at 3.”", [{"k": "counters", "n": 3, "color": "red"}, {"k": "objects", "kind": "cube", "n": 3, "color": "blue"}])),
    ],
    "ido": [
        (None, None, _S(["Put 1 strawberry in a pot.", "Put in 1 more the same: 2 come out."], ["Draw 1 strawberry and 1 again.", "Count: 2."],
                        "“Double means the same again: double 1 is 2.”", [_PW(1, 1), {"k": "fingers", "n": 2}])),
        (None, None, _S(["Put 4 counters on a ten frame.", "Put 4 more the same: count all, 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                        "“4 and 4 the same: double 4 is 8.”", [{"k": "tenframe", "count": 8}, _DC(4, 4)])),
    ],
    "wedo": [
        (None, None, _S(["Put 3 cubes in the pot.", "Make 3 more the same. Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."],
                        "“3 and 3 the same: double 3 is 6.”", [_PW(3, 3), _DC(3, 3)])),
        (None, None, _S(["Put 2 apples in the pot.", "Put 2 more the same. Count all: 4."], ["Draw 2 apples and 2 apples.", "Count all: 4."],
                        "“2 and 2 the same: double 2 is 4.”", [_PW(2, 2), _DC(2, 2)])),
        (None, None, _S(["Put 3 counters in the top row.", "Put 3 under them, one under each. Count: 6."], ["Point to each top counter, then the box under it.", "Draw 3 more. Count: 6."],
                        "“The same again in the bottom row makes the double: 6.”", [{"k": "tenframe", "count": 3}, _PW(3, 3)])),
    ],
    "youdo": [
        (None, None, _S(["Put 2 apples (or counters) on the table.", "Make the same again: 2 more. Count: 4."], ["Draw 2 apples in the empty box.", "Count all: 4."],
                        "“The same again makes the double: 4.”", [_PW(2, 2), {"k": "counters", "n": 4, "color": "red"}])),
        (None, None, _S(["Put 3 counters on a ten frame.", "Put 3 more under them. Count: 6."], ["Draw 1 counter under each one.", "Count all: 6."],
                        "“3 and 3 more is double 3: 6.”", [{"k": "tenframe", "count": 3}, _PW(3, 3)])),
        (None, None, _S(["Put 4 counters in a pot.", "Put 4 more the same. Count all: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8. Circle 8."],
                        "“Double 4 is 8.”", [_PW(4, 4), {"k": "tenframe", "count": 8}])),
        (None, None, _S(["Put 3 counters on one wing of a paper ladybug.", "Put 3 on the other wing, one for each. Count: 6."], ["Draw 1 spot for each spot on the other wing.", "Count all: 6."],
                        "“Same on both wings: double 3 is 6.”", [_PW(3, 3), _DC(3, 3)])),
    ],
    "exit": [
        (None, None, _S(["Put 4 counters in the top row of a ten frame.", "Put 4 under them. Count all: 8.", "Then make double 3 with cubes."], ["Draw 1 counter under each one.", "Count all: 8."],
                        "“4 and 4 the same: double 4 is 8.”", [{"k": "tenframe", "count": 4}, _PW(4, 4)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the ducks.", steps=["Touch each duck.", "Say one number for each duck.", "The last number is how many: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 ducks.”", tier2="Put a counter on each duck.",
          watch="Counting a duck twice. Response: “Touch each duck once.”", tools=[{"k": "dotcards", "n": 5}],
          support=_S(["Put a counter on each duck.", "Move each one as you count: 1 to 5."], ["Draw 5 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 5.”", [{"k": "dotcards", "n": 5}, {"k": "tenframe", "count": 5, "frames": 1}])),
    _gd26(intro="In this box we find the pair of socks.", steps=["Look at each pair.", "Are both socks the same?", "Circle the 2 red socks."],
          point="A pair is 2 things that are the same.", ell="Frame: “2 red socks. They are a pair.”", tier2="Use 2 real socks.",
          watch="Circling the red and blue socks. Response: “Are they the same color?”", tools=[{"k": "objects", "kind": "sock", "n": 2, "color": "red"}],
          support=_S(["Put out a red sock, a blue sock and another red sock.", "Find 2 that are the same."], ["Point to each sock and say its color.", "Circle the 2 red ones."],
                     "“2 the same make a pair.”", [{"k": "objects", "items": [{"kind": "sock", "n": 3, "color": "red"}, {"kind": "sock", "n": 1, "color": "blue"}]}])),
    _gd26(intro="In this box we find the empty glass.", steps=["Look at both glasses.", "Find the one with no water.", "Circle it."],
          point="Empty means there is nothing in it.", ell="Frame: “This glass is empty.”", tier2="Show a real full and empty cup.",
          watch="Circling the full glass. Response: “Is there water in it?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
          support=_S(["Put a full cup and an empty cup side by side.", "Tip each one: water comes out of only one."], ["Point to each glass.", "Circle the one with no water."],
                     "“Empty means nothing in it.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say the pattern: car, ball, car.", "Say what comes next: ball.", "Circle the ball."],
          point="An AB pattern repeats: car, ball, again and again. After car comes ball.", ell="Clap and say: “car, ball, car, ball.”", tier2="Point to each picture as you say it.",
          watch="Circling the car. Response: “What comes after car? Say it again.”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 1, "blanks": 2, "items": "objects"}],
          support=_S(["Make car, ball, car with toys.", "Say it. Put the next one: a ball."], ["Point to each picture and say it.", "Say the next one: ball."],
                     "“Car, ball, car ... ball comes next.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 1, "blanks": 2, "items": "objects"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_MK = lambda n, k="counter": [b.ML(n, n, k, k), b.DC(2 * n, "domino", parts=[n, n]), b.PW(2 * n, [n, n])]
set_best(L, {
    "warm": [
        [b.CM(5, "duck", "scatter"), b.DC(5), b.FV(5)],
        [b.OBI(("sock", 2, "red"), ("sock", 1, "blue")), b.ML(1, 1, "sock", "sock"), b.SORT(["red sock", "blue sock", "red sock"], ["a pair", "not"], answers=["a pair", "not", "a pair"])],
        [b.JUG(1, 0), b.POUR(["glass", "glass"], [1, 0], ask="empty")],
        b.PATB("AB", 1, 2, items="objects", colors=("red", "blue")),
    ],
    "prereq": [
        [b.DI(2, 2), b.ML(2, 2, "dot", "dot"), b.DC(4, "domino", parts=[2, 2])],
        [b.CT(2, 3, 4), b.CM(3, "cube", "line"), b.CN(3, color="red")],
    ],
    "ido": [_MK(1, "strawberry"), [b.DC(8, "domino", parts=[4, 4]), b.TF(4, 4), b.ML(4, 4, "dot", "dot")]],
    "wedo": [_MK(3, "cube"), _MK(2, "apple"), [b.TF(3, 3), b.ML(3, 3), b.PW(6, [3, 3])]],
    "youdo": [_MK(2, "apple"), [b.TF(3, 3), b.ML(3, 3), b.PW(6, [3, 3])], [b.DC(8, "domino", parts=[4, 4]), b.PW(8, [4, 4]), b.ML(4, 4)], _MK(3, "spot")],
    "exit": [[b.TF(4, 4), b.ML(4, 4), b.CT(3, 3)]],
})
set_support_tools(L, {
    "warm": [(b.CM(5, "duck", "scatter"), b.FV(5)), (b.OBI(("sock", 3, "red"), ("sock", 1, "blue")), b.ML(1, 1, "sock", "sock")), (b.POUR(["cup", "cup"], [1, 0], ask="empty"), b.JUG(1, 0)),
             b.PATS("AB", 1, 2, items="objects", colors=("red", "blue"))],
    "prereq": [(b.ML(2, 2, "counter", "counter"), b.DC(4, "domino", parts=[2, 2])), (b.CT(2, 3, 4), b.CN(3, color="red"))],
    "ido": [(b.ML(1, 1, "strawberry", "strawberry"), b.FG(2)), (b.TF(4, 4), b.DC(8, "domino", parts=[4, 4]))],
    "wedo": [(b.ML(3, 3, "cube", "cube"), b.DC(6, "domino", parts=[3, 3])), (b.ML(2, 2, "apple", "apple"), b.DC(4, "domino", parts=[2, 2])), (b.TF(3, 3), b.PW(6, [3, 3]))],
    "youdo": [(b.ML(2, 2, "apple", "apple"), b.CN(4, color="red")), (b.TF(3, 3), b.PW(6, [3, 3])), (b.TF(4, 4), b.PW(8, [4, 4])), (b.ML(3, 3, "counter", "counter"), b.DC(6, "domino", parts=[3, 3]))],
    "exit": [(b.TF(4, 4), b.PW(8, [4, 4]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'duck', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the pair of socks.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom pair (2 red socks)', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 2, 'color': 'red'}, {'kind': 'sock', 'n': 1, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the empty glass.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the glass on the right', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['car', 'ball'], answer='ball', correct_when='Points to or taps ball: the ball', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 2, 'repeats': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): double (thumb up): 2 and 2', tool={'k': 'dice', 'n': 2, 'values': [2, 2]}),
        dict(mode='point', prompt='Point to 3 cubes.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle group (3 cubes)', tool={'k': 'cube', 'towers': [2, 3, 4]}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2 strawberries. “Double 1 is 2.”', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'strawberry', 'kind_b': 'strawberry'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many come out.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 2 dice of 4: 8 dots. “Double 4 is 8.”', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6 cubes: 3 and 3. “Double 3 is 6.”', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'cube', 'kind_b': 'cube'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 apples. “Double 2 is 4.”', tool={'k': 'matchline', 'a': 2, 'b': 2, 'kind_a': 'apple', 'kind_b': 'apple'}),
        dict(mode='build', prompt='Make the double on the ten frame.', correct_when='Builds it: 3 more in the bottom row: 6. “I have made double 3.”', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
    ],
    "youdo": [
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 2 apples drawn: double 2 is 4', tool={'k': 'matchline', 'a': 2, 'b': 2, 'kind_a': 'apple', 'kind_b': 'apple'}),
        dict(mode='build', prompt='Make double 3.', correct_when='Builds it: 3 counters drawn in the bottom row: 6', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8 (double 4 is 8)', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
        dict(mode='build', prompt='Make the wings the same.', correct_when='Builds it: 3 spots drawn on the other wing: double 3 is 6', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'spot', 'kind_b': 'spot'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many in all.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (the 8 card): 4 more in the bottom row: double 4 is 8; then makes double 3 with ...', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_SAME = "Reteach the prerequisite: make the same: put 2 counters, then put 1 counter under each one. Match them one to one: the same."
_CNT = "Reteach the prerequisite: count all to 8: touch each one once and say one number. The last number is how many."
_DBL = "Reteach the prerequisite: double or not double: show 2 fingers on each hand. The same on each hand: a double."
# a partly worked We Do 1 (the I Do 1 type, the doubling pot): 2 dots go in and the first 2 dots are out; children make the same again and count all
add_problem(L, "wedo", dict(prompt="Put 2 dots into the doubling pot. What comes out?", svg=_pot(die(2, s=80), out=side(die(2, s=70), qbox(70), gap=10)),
                            a="2 dots and 2 dots: 4. “Double 2 is 4.”",
                            notes="Partly worked: 2 dots go in and the first dice of 2 is out. Children make the same again (2 fingers or 2 counters), count all: 4, and say “Double 2 is 4.”"),
            dict(intro="In this problem we finish the last step.", point="The first 2 is out. The same again is 2 more. 2 and 2 is 4.",
                 steps=["Point: 2 dots go in.", "Point: 2 dots come out first.", "Children make the same again: 2 more.", "Count all: 4. Say: “Double 2 is 4.”"],
                 say="“2 is out. What is the same again? Count all.”", student="“Double 2 is 4.”",
                 ell="Frame: “Double ___ is ___.”", tier2="Put 2 counters on the dice, then 2 more under them.",
                 watch="Saying 3 (1 more). Response: “The same again: 2 more. Count all: 4.”", stuck=_SAME, tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}]),
            dict(concrete=["Put 2 counters in a bowl.", "Take out 2, then the same again: 2 more.", "Count all: 4."], visual=["Draw 2 dots, then 2 dots.", "Count all: 4."],
                 say="“2 and the same again: double 2 is 4.”", tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}]),
            best=[b.DC(4, "domino", parts=[2, 2]), b.ML(2, 2, "dot", "dot"), b.PW(4, [2, 2])],
            tools=(b.ML(2, 2, "counter", "counter"), b.DC(4, "domino", parts=[2, 2])),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4,
                          correct_when='Points to or taps 4: 2 dots and 2 dots. “Double 2 is 4.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}), at=0)
# 3 ★ of one type in a row (make the double: draw the same again): double 2 (apples), double 3 (ten frame), and a new double 4 (strawberries)
add_problem(L, "youdo", dict(stars=1, prompt="Draw the same again. Make double 4.", svg=_w(stack(F(grid_of("strawberry", 4, per=2, s=64, gap=20)), _empty(240, 150), gap=24)),
                             a="4 strawberries drawn: double 4 is 8"),
            dict(intro="In this problem we draw the same again.", steps=["Count the strawberries: 4.", "Draw 4 in the box.", "Count all: 8."],
                 point="★ Double 4: draw the same again, 4 more. 4 and 4 is 8.", tell="“Draw the same.”", ell="Frame: “I have made double 4.”",
                 tier2="Put 4 real counters, then 4 more under them.", watch="Drawing 5 (1 more). Response: “Count the first box: 4. A double is the same: draw 4.”",
                 stuck=_SAME, tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}]),
            dict(concrete=["Put 4 counters in a line.", "Put 1 counter under each one: 4 more.", "Count all: 8."], visual=["Draw a dot for each strawberry: 4.", "Count all: 8."],
                 say="“4 and the same again: double 4 is 8.”", tools=[b.ML(4, 4, "strawberry", "strawberry"), b.TF(4, 4)]),
            best=_MK(4, "strawberry"), tools=(b.ML(4, 4, "counter", "counter"), b.TF(4, 4)),
            nopencil=dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 4 strawberries drawn: double 4 is 8',
                          tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'strawberry', 'kind_b': 'strawberry'}), at=2)
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count to 3: touch each cube once: 1, 2, 3. Stop at 3.")],
    "ido": [(None, _SAME), (None, _CNT)],
    "wedo": [(None, None), (None, _SAME), (None, _SAME), (None, _SAME)],
    "youdo": [(None, _SAME), (None, _SAME), (None, None), (None, _DBL), (None, _SAME)],
    "exit": [("“Make the same on the bottom row. Count all.”", _SAME)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "draw the same again" problems
