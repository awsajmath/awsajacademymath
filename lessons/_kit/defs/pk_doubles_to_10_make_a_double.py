"""PK4 · Doubles to 10 (make a double) (Spring Block 5, Step 12).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 12: the teaching slides (roll a dice, put that many on a
ten frame, make the double: double 4 is 8, double 1 is 2, double 3 is 6, double 2 is 4, double 5 is 10), the step page
(notes and guidance, key questions, sentence stems, adult-led activities: dice and double-sided counters on a ten frame,
a barrier game with small world animals, printing with number shapes twice, numeral cards 2, 4, 6, 8 and 10) and its
Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, frame, dice, balance, hand
from defs._pk_b6 import dframe, ladybird, numcards, arrow, hands, rows_of, qbox, domino

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)


def roll(n, top, bottom, s=62):
    """a dice beside a ten frame: top row red, bottom row blue."""
    return side(dice(n, s=110), dframe(top, bottom, s=s), gap=40)


def card(n, w=96, h=116):
    return numcards([n], w=w, h=h, fs=76)


def plates2(s=150):
    """two empty paper plates side by side (to draw 2 equal groups)."""
    body = ""
    for i in range(2):
        cx = 4 + s / 2 + i * (s + 40)
        body += (f'<circle cx="{cx}" cy="{4+s/2}" r="{s/2}" fill="white" stroke="#222" stroke-width="2.6"/>'
                 f'<circle cx="{cx}" cy="{4+s/2}" r="{s*0.4}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    return svg._svg(2 * s + 48, s + 8, body).replace('<svg ', '<svg data-write="1" ', 1)


L = dict(
    id="PK_Doubles_to_10_make_a_double", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole", "numbertrack"],
    grade="PK4",
    title="Doubles to 10 (make a double)",
    ican="I can make a double.",
    ccss="K.OA.A.1",
    wrm="WRM Reception · Spring Block 5 · Step 12",
    warm_domains=["Mass", "Number"],
    prereq=[
        dict(q=f'Count the top row. Circle the number.{V(stack(dframe(3, 0, s=40), numcards([2, 3, 4], w=56, h=66, fs=44), gap=12))}', a="3",
             slide="Count the top row. Circle the number."),
        dict(q=f'Circle the double.{V(side(F(dframe(2, 2, s=48, cols=3)), F(dframe(2, 3, s=48, cols=3)), gap=30))}', a="the left frame (2 and 2)",
             slide="Circle the double: the same in each row."),
    ],
    intro=dict(
        vocab=[("make", "build it"), ("double", "the same amount twice"), ("row", "a line going across")],
        svg=side(dframe(4, 0, s=50), arrow(), dframe(4, 4, s=50), gap=24),
        rule="To make a double, make the same amount again.",
        stem="I have made double ___. Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Count the dots. Show the double.", svg=roll(4, 4, 4),
             a="I rolled 4. “I have made double 4. Double 4 is 8.”",
             notes="Roll the dice: 4. Put 4 red counters in the top row. SAY: 'Now I make the same again.' Put 4 blue in the bottom row. "
                   "Point to each row: '4 here and 4 there. Double 4 is 8.'"),
        dict(prompt="Count the dots. Show the double.", svg=roll(1, 1, 1),
             a="I rolled 1. “I have made double 1. Double 1 is 2.”",
             notes="Roll: 1. Put 1 red in the top row. ASK: 'What do I put in the bottom row?' (1 blue) "
                   "SAY: 'The same again. Double 1 is 2.'"),
    ],
    wedo=[
        dict(prompt="Show double 3.", svg=roll(3, 3, 0),
             a="“I have made double 3. Double 3 is 6.”",
             notes="A child puts 3 red in the top row. Another child makes the same in the bottom row: 3 blue. "
                   "ASK: 'Are the rows the same?' Count all: 6. All say the stem."),
        dict(prompt="Show double 2.", svg=roll(2, 2, 0),
             a="“I have made double 2. Double 2 is 4.”",
             notes="Children build double 2 on their own ten frames with double-sided counters: 2 red on top, 2 blue below. "
                   "Partners check: 'Same in each row?' All say: 'Double 2 is 4.'"),
        dict(prompt="Show double 5.", svg=roll(5, 5, 0),
             a="“I have made double 5. Double 5 is 10.” The ten frame is full.",
             notes="Children put 5 red in the top row, then 5 blue. ASK: 'What do you notice?' (it is full) "
                   "SAY: 'Double 5 is 10.' Then the barrier game: one child shows some toy ducks, the partner builds the same."),
        dict(prompt="Find 2 equal parts of 8.", svg=side(card(8), dframe(0, 0, s=56), gap=50),
             a="4 and 4. “Double 4 is 8.”",
             notes="Pick a numeral card: 8. Count out 8 counters. ASK: 'How can we make 2 rows the same?' Share them one to each row: 4 and 4. "
                   "SAY: '8 is double 4.' Try 5 and 3: 'Same? No. Not a double.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the same spots on the other wing.", svg=ladybird(3, 0, s=230, write=True),
             a="3 spots drawn: double 3 is 6"),
        dict(stars=1, prompt="Draw the same in the bottom row. Show double 2.", svg=dframe(2, 0, s=60, cols=3, write=True),
             a="2 dots drawn in the bottom row: double 2 is 4"),
        dict(stars=2, prompt="Draw the same dots on the other side.", svg=domino(4, 0, s=130).replace('<svg ', '<svg data-write="1" ', 1),
             a="4 dots drawn on the empty side: double 4 is 8"),
        dict(stars=3, prompt="Draw 2 equal groups that make 6.", svg=stack(card(6, w=76, h=92), plates2(), gap=20),
             a="3 and 3: double 3 is 6"),
    ],
    exit=[
        dict(wide=True, prompt="1. Show double 3 on the ten frame. 2. Count it.", svg=side(dice(3, s=110), dframe(0, 0, s=64), gap=60), work="",
             a="3 and 3: “Double 3 is 6.” (If time: card 8 is 4 and 4.)"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>heavier</b> one.{V(balance("feather", "brick", heavy="right", s=90))}', a="the brick",
         slide="Circle the heavier one.", strand="Measures: mass", when="last term", calc=False),
    dict(q=f'Circle the double.{V(side(hands(2, 2, s=90, gap=10), hands(2, 3, s=90, gap=10), gap=40))}', a="2 and 2",
         slide="Circle the double.", strand="Number", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will make doubles."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B5 Step 12), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 12 · Doubles to 10 (make a double)"
L["guide_url"] = "https://drive.google.com/file/d/11DCDiA4RJPEJdsRP5n-d-z_psbj4mpSh/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To make a double, build the same amount again. Children say: “I have made double ___. Double ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the top row and the bottom row must be the same.</div>
<h4>Key model</h4><p>A ten frame with double-sided counters: the dice number in the top row (red), the same again in the bottom row (blue).</p>
<h4>Avoid</h4><p>The + and = signs. More than 5 in a part (double 5 is 10 is the biggest).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the heavier one), box 2 is harder (find a double). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a row: 3 in the top row.</li><li>Find a double: the same in each row.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say whether a picture is a double, go back to finger doubles before making them.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>make</b> = build it</li><li><b>double</b> = the same amount twice</li><li><b>row</b> = a line going across (sweep your hand along it)</li></ul>
<h4>Teacher words</h4><ul><li>“Put the same amount in the other row: make it a double.”</li><li>“What double have you made?”</li><li>“Is it a double? How do you know?”</li></ul>
<h4>Resources</h4><p>Ten frames, double-sided counters (red and blue), a dice labeled 1 to 5, small world animals and a barrier, number shapes and paint, numeral cards 2, 4, 6, 8 and 10.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Roll, put that many in the top row.</li><li>Make the same in the bottom row.</li><li>Say: “Double 4 is 8.” Then double 1.</li></ol>
<h4>Watch for</h4><ul><li><b>Unequal rows:</b> “Count both rows. The same? If not, fix it.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Roll and make double 3, 2 and 5; the barrier game with toy ducks; a numeral card 8 split into 2 equal parts.</p>
<h4>Watch for</h4><ul><li><b>Splits 8 into 5 and 3:</b> “A double needs the same in each: 4 and 4.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters, ten frames and a dice on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: build the top row, copy it below, say the double. Start with doubles 1 and 2. Leave the numeral card (★★★) until making doubles is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, ten frame or show me)</h4><ul><li>“Roll a 3. Make double 3 on the ten frame. What is it?” (3 and 3, 6)</li><li>If time: “Your card says 8. Which 2 equal parts make it?” (4 and 4)</li></ul>
<h4>Show call</h4><p>Build a double (equal rows) and a not double (unequal rows). “Which one is a double? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I have made double ___.” “There are ___ here and ___ there.” “Double ___ is ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 12 slides and adult-led ideas (dice and ten frames, the barrier game, printing number shapes twice, numeral cards), redrawn. Books: Two of Everything; Double the Ducks.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: mass (last term) and find a double (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: hold a real feather and brick; children copy the hands.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the top row.",
        steps=["Find the top row.", "Count the counters: 1, 2, 3.", "Circle 3."],
        tools=[{"k": "tenframe", "count": 3}, {"k": "counters", "n": 3, "color": "red"}],
        point="Count one row of a ten frame: count the counters, not the boxes.", say="“How many in the top row? How do you know?”", ell="Sweep along the top row: “row”.",
        tier2="Cover the bottom row with a card.",
        watch="Counting the empty boxes too (5). Response: “Empty boxes have nothing in them. Count only the counters.”"),
    _gd(intro="In this problem we find a double.",
        steps=["Count the top row.", "Count the bottom row.", "The same: a double.", "Circle 2 and 2."],
        tools=[{"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}],
        point="A double has the same in each row: 2 and 2.", say="“Are the 2 rows the same? How do you know?”", ell="Forced choice: “Same or different?”",
        tier2="Match counters in pairs: top and bottom.",
        watch="Circling 2 and 3 (more counters). Response: “Match top and bottom in pairs. Is one left over? Then not the same.”",
        stuck="Gate: if a child cannot spot a double, go back to finger doubles first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: make, double, row.", point="To make a double, make the same amount again.",
                       ell="Pre-teach 3 words: make (build with your hands), double (both hands the same), row (sweep a hand across).",
                       student="“I have made double ___. Double ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Each child has a ten frame and red and blue counters from the start.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we roll a 4 and make the double.",
        steps=["Roll the dice: 4.", "Put 4 red in the top row.", "Put 4 blue in the bottom row.", "Say: “Double 4 is 8.”"],
        tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [4, 4]}],
        point="Make the same amount again: 4 in the top row, so 4 in the bottom row. Double 4 is 8.", say="“I rolled 4. Now I make the same again. How do I know it is the same?”",
        student="“I have made double 4. Double 4 is 8.”",
        ell="Point to each row: “4 here and 4 there.”", tier2="Place each blue counter under a red one.",
        watch="Putting 5 blue. Response: “Match each blue to a red. Is one left over? Then it is not the same.”"),
    _gd(intro="In this problem we roll a 1 and make the double.",
        steps=["Roll the dice: 1.", "Put 1 red in the top row.", "Put 1 blue below it.", "Say: “Double 1 is 2.”"],
        tools=[{"k": "tenframe", "count": 2}, {"k": "partwhole", "whole": 2, "parts": [1, 1]}],
        point="Double 1 is 2: 1 and the same 1 again.", say="“What do I put in the bottom row? Why?”", student="“I have made double 1. Double 1 is 2.”",
        ell="Frame: “Double ___ is ___.”", tier2="Show 1 finger on each hand.",
        watch="Saying double 1 is 1. Response: “1 here and 1 there. Count: 2.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we make double 3.",
        steps=["Put 3 red in the top row.", "Put 3 blue below.", "Check: the rows are the same.", "Say: “Double 3 is 6.”"],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        point="Double 3 is 6: 3 on top and 3 below, one under each.", say="“Are the rows the same? How do you know?”", student="“I have made double 3. Double 3 is 6.”",
        ell="Choral, then partner: say the stem.", tier2="Place each blue under a red, one by one.",
        watch="Miscounting a row. Response: “Touch each counter once. Or match: one under each.”"),
    _gd(intro="In this problem we make double 2 on our own frames.",
        steps=["Put 2 red in the top row.", "Put 2 blue below.", "Partner checks: same?", "Say: “Double 2 is 4.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}],
        point="Double 2 is 4: the same in each row.", say="“Check your partner's frame. Same in each row? How do you know?”", student="“I have made double 2. Double 2 is 4.”",
        ell="Frame: “There are ___ here and ___ there.”", tier2="Work with an adult, one counter at a time.",
        watch="Putting the blue counters in the top row too. Response: “Red on top, blue below, so we can see both parts.”"),
    _gd(intro="In this problem we make double 5.",
        steps=["Put 5 red in the top row.", "Put 5 blue below.", "The frame is full.", "Say: “Double 5 is 10.”"],
        tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}],
        point="Double 5 is 10: 5 on top and 5 below fill the ten frame.", say="“What do you notice? Why is it full?”", student="“I have made double 5. Double 5 is 10.”",
        ell="Pat the full frame: “full, 10”.", tier2="Show 5 fingers on each hand too.",
        watch="Stopping at 9. Response: “Count the bottom row again. Same as the top? 5 and 5.”"),
    _gd(intro="In this problem we split 8 into 2 equal parts.",
        steps=["Count out 8 counters.", "Give one to each row, again and again.", "Count each row: 4 and 4.", "Say: “8 is double 4.”"],
        tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": ["?", "?"], "answers": [4, 4]}],
        point="Find the double that makes 8: share it into 2 equal parts, 4 and 4.", say="“Which 2 equal parts make 8? How do you know they are equal?”", student="“4 and 4. Double 4 is 8.”",
        ell="Frame: “___ and ___ makes double ___.”", tier2="Share the counters: one for the top, one for the bottom.",
        watch="Splitting 8 into 5 and 3. Response: “A double needs the same in each row. Move one: 4 and 4.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we make the ladybug a double.",
        steps=["Count the spots: 3.", "Draw 3 spots on the other wing.", "Say: “Double 3 is 6.”"],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        point="Make the same on the other side: 3 spots and 3 spots.", ell="Frame: “3 here and 3 there.”", tier2="Put 3 counters on the empty wing first.",
        tell="“The same number of spots.”",
        watch="Drawing spots on the same wing. Response: “A double has 2 parts. Draw on the empty wing.”"),
    _gd(intro="In this problem we make double 2.",
        steps=["Count the top row: 2.", "Draw 2 dots in the bottom row.", "Say: “Double 2 is 4.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}],
        point="Double 2: one dot under each counter, so both rows are the same: 4.", ell="Frame: “I have made double 2.”", tier2="Put real counters under each red one first.",
        tell="“Draw one dot under each counter.”",
        watch="Drawing 3 dots. Response: “Match one dot to each counter. Is one left over?”"),
    _gd(intro="In this problem we make a domino a double.",
        steps=["Count the dots: 4.", "Draw 4 dots on the empty side.", "Count both sides: 4 and 4.", "Say: “Double 4 is 8.”"],
        tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [4, 4]}],
        point="★★ Double 4 is 8: the same 4 dots on the other side.", ell="Frame: “I have made double 4. Double 4 is 8.”", tier2="Put 4 counters on the empty side first, then draw.",
        tell="“Copy the same pattern: 4 dots.”",
        watch="Drawing 5 dots. Response: “Count each side. The same?”"),
    _gd(intro="In this problem we make 6 with 2 equal groups.",
        steps=["Look at the card: 6.", "Draw 1 dot on each plate, again and again.", "Stop when there are 6.", "Count each plate: 3 and 3."],
        tools=[{"k": "partwhole", "whole": 6, "parts": ["?", "?"], "answers": [3, 3]}, {"k": "counters", "n": 6, "color": "red"}],
        point="★★★ Split 6 into a double: share it so each plate is the same, 3 and 3.", ell="Frame: “3 and 3 makes double 3.”",
        tier2="Share 6 real counters onto 2 plates first.",
        tell="“Both plates the same.”",
        watch="Drawing 4 and 2. Response: “Same on each plate? Move one: 3 and 3.”", reveals="Can split a number into 2 equal parts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we roll 3 and make double 3.",
        steps=["Count the dice: 3.", "Put 3 in the top row.", "Put 3 in the bottom row.", "Say: “Double 3 is 6.”"],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        point="Build 2 equal rows and name the double.",
        reveals="Builds 3 and 3 and says “Double 3 is 6”; splits 8 into 4 and 4. Note who makes unequal rows.",
        ell="Frame: “I have made double ___.”", tier2="Allow real counters on a ten frame.",
        watch="Unequal rows. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(4), w.shape_pick("triangle", ["triangle", "circle", "square"], "triangle", when="last term"), _E[0], w.one_more("apple", 6, [6, 7, 8], when="last month")])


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
        (None, None, _S(["Put a counter on each dot in the top row.", "Count: 1, 2, 3."], ["Touch each dot in the top row.", "Circle 3."],
                        "“The last number tells how many: 3.”", [{"k": "tenframe", "count": 3}, {"k": "counters", "n": 3, "color": "red"}])),
        (None, None, _S(["Make each frame with counters: 2 and 2, 2 and 3.", "Line the rows up. Which has none left over?"], ["Count each row.", "Circle the frame with 2 and 2."],
                        "“2 and 2 the same: a double.”", [_DC(2, 2), _DC(2, 3)])),
    ],
    "ido": [
        (None, None, _S(["Roll a dice: 4.", "Put 4 counters, then 4 more the same.", "Count all: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                        "“I rolled 4. The same again: double 4 is 8.”", [{"k": "dice", "n": 1, "value": 4}, _PW(4, 4)])),
        (None, None, _S(["Roll a dice: 1.", "Put 1 counter, then 1 more the same.", "Count all: 2."], ["Draw 1 dot and 1 dot.", "Count all: 2."],
                        "“Double 1 is 2.”", [{"k": "dice", "n": 1, "value": 1}, _PW(1, 1)])),
    ],
    "wedo": [
        (None, None, _S(["Put 3 counters in the top row.", "Put 3 under them. Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."],
                        "“3 and 3 the same: double 3 is 6.”", [{"k": "tenframe", "count": 6}, _PW(3, 3)])),
        (None, None, _S(["Put 2 counters in the top row.", "Put 2 under them. Count all: 4."], ["Draw 2 dots and 2 dots.", "Count all: 4."],
                        "“2 and 2 the same: double 2 is 4.”", [{"k": "tenframe", "count": 4}, _PW(2, 2)])),
        (None, None, _S(["Fill the top row: 5.", "Fill the bottom row: 5. The frame is full: 10."], ["Show 5 fingers on each hand.", "Count all: 10."],
                        "“5 and 5 fill the ten frame: double 5 is 10.”", [{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 10}])),
        (None, None, _S(["Give 8 cubes.", "Share them into 2 towers, one each turn.", "Same? 4 and 4."], ["Draw 8 dots in 2 rows of 4.", "Same in each row: 4."],
                        "“8 is 4 and 4: double 4.”", [{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": ["?", "?"], "answers": [4, 4]}])),
    ],
    "youdo": [
        (None, None, _S(["Put 3 counters on one wing.", "Put 3 on the other wing, one for each. Count: 6."], ["Draw 1 spot for each spot on the other wing.", "Count all: 6."],
                        "“Same on both wings: double 3 is 6.”", [_PW(3, 3), _DC(3, 3)])),
        (None, None, _S(["Put 2 counters in the top row.", "Put 1 under each one. Count: 4."], ["Draw 1 dot under each dot.", "Count all: 4."],
                        "“2 and 2 the same: double 2 is 4.”", [{"k": "tenframe", "count": 4}, _PW(2, 2)])),
        (None, None, _S(["Put 4 counters on one side of a domino.", "Put 4 on the other side. Count all: 8."], ["Draw 1 dot for each dot on the other side.", "Count all: 8."],
                        "“4 and 4 the same: double 4 is 8.”", [_DC(4, 4), _PW(4, 4)])),
        (None, None, _S(["Give 6 counters and 2 plates.", "Share them: 1 on each plate, again and again.", "Count each plate: 3 and 3."], ["Draw 2 plates.", "Draw 3 dots on each one."],
                        "“6 is 3 and 3: double 3.”", [{"k": "partwhole", "whole": 6, "parts": ["?", "?"], "answers": [3, 3]}, {"k": "counters", "n": 6, "color": "red"}])),
    ],
    "exit": [
        (None, None, _S(["Put 3 counters in the top row.", "Put 3 under them. Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."],
                        "“3 and 3 the same: double 3 is 6.”", [{"k": "tenframe", "count": 6}, _PW(3, 3)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger that is up.", "Say one number for each finger.", "The last number is how many: 4."],
          point="Each finger up is one. The last number tells how many: 4.", ell="Frame: “There are 4 fingers.”", tier2="Show the same fingers on your hand.",
          watch="Counting fingers that are down. Response: “Count only the fingers that are up.”", tools=[{"k": "fingers", "n": 4}],
          support=_S(["Show 4 fingers on your hand.", "Touch each one and count: 1, 2, 3, 4."], ["Draw 4 lines.", "Tick each one as you count."],
                     "“4 fingers up: the last number is 4.”", [{"k": "fingers", "n": 4}, {"k": "dotcards", "n": 4}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 corners.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "hideNames": True}],
          support=_S(["Hold a triangle, a circle and a square block.", "Touch each corner and count."], ["Draw a triangle.", "Dot its 3 corners."],
                     "“3 corners, 3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["vertices"]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for “heavier”.",
          tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the feather, the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a feather and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we find 1 more than 6.", steps=["Count the 6 apples.", "1 more: count on, 7.", "Circle 7."],
          point="1 more is the next number: after 6 comes 7.", ell="Frame: “1 more than 6 is 7.”", tier2="Put counters on a ten frame: 6, then 1 more.",
          watch="Circling 6. Response: “We put 1 more. Count on from 6.”", tools=[{"k": "tenframe", "count": 6, "frames": 1}],
          support=_S(["Put 6 counters on a ten frame.", "Put 1 more. Count on from 6: 7."], ["Point to 6 on the track.", "Step 1 box along: 7."],
                     "“1 more than 6 is 7.”", [{"k": "tenframe", "count": 6, "frames": 1}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [7]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_MK = lambda n: [b.TF(n, n), b.ML(n, n), b.PW(2 * n, [n, n])]
set_best(L, {
    "warm": [
        [b.FG(4), b.DC(4, "line"), b.FD(4, "fingers")],
        [b.S2("triangle", "circle", "square", show=["vertices"], hide=True), b.PB(["triangle"]), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
        [b.TF(6, 1), b.NT(1, 10, marker=6, hide=[7]), b.SM("plate", "apple", 6, 1, "join")],
    ],
    "prereq": [
        [b.TF(3), b.CM(3, "counter", "line"), b.CN(3, color="red")],
        [b.DC(4, "domino", parts=[2, 2]), b.DC(5, "domino", parts=[2, 3]), b.ML(2, 3)],
    ],
    "ido": [[b.DI(4), b.TF(4, 4), b.PW(8, [4, 4])], [b.DI(1), b.TF(1, 1), b.PW(2, [1, 1])]],
    "wedo": [_MK(3), _MK(2), [b.TF(5, 5), b.FG(10), b.PW(10, [5, 5])], [b.SH(8, 2, "cube"), b.PW(8, ["?", "?"], answers=[4, 4]), b.CT(4, 4)]],
    "youdo": [[b.ML(3, 3, "spot", "spot"), b.DC(6, "domino", parts=[3, 3]), b.PW(6, [3, 3])], _MK(2), [b.DC(8, "domino", parts=[4, 4]), b.ML(4, 4), b.PW(8, [4, 4])],
              [b.SH(6, 2, "counter"), b.PW(6, ["?", "?"], answers=[3, 3]), b.CN(6, color="red")]],
    "exit": [_MK(3)],
})
set_support_tools(L, {
    "warm": [(b.FG(4), b.DC(4, "line")), (b.PB(["triangle", "square"]), b.S2("triangle", "circle", "square", show=["vertices"])), (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"])),
             (b.TF(6, 1), b.NT(1, 10, marker=6, hide=[7]))],
    "prereq": [(b.CN(3, color="red"), b.TF(3)), (b.ML(2, 3, "counter", "counter"), [b.DC(4, "domino", parts=[2, 2]), b.DC(5, "domino", parts=[2, 3])])],
    "ido": [(b.DI(4), b.PW(8, [4, 4])), (b.DI(1), b.PW(2, [1, 1]))],
    "wedo": [(b.TF(3, 3), b.PW(6, [3, 3])), (b.TF(2, 2), b.PW(4, [2, 2])), (b.TF(5, 5), b.FG(10)), (b.SH(8, 2, "cube"), b.TF(4, 4))],
    "youdo": [(b.ML(3, 3, "counter", "counter"), b.DC(6, "domino", parts=[3, 3])), (b.TF(2, 2), b.PW(4, [2, 2])), (b.ML(4, 4, "counter", "counter"), b.PW(8, [4, 4])),
              (b.SH(6, 2, "counter"), b.PW(6, ["?", "?"], answers=[3, 3]))],
    "exit": [(b.TF(3, 3), b.PW(6, [3, 3]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 4}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the triangle (on the left)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 6, 'count2': 1}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='point', prompt='Point to the double: the same in each row.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the left frame (2 and 2)', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
    ],
    "ido": [
        dict(mode='build', prompt='Show the double.', correct_when='Builds it: I rolled 4. “I have made double 4. Double 4 is 8.”', tool={'k': 'dice', 'n': 1, 'value': 4}),
        dict(mode='build', prompt='Show the double.', correct_when='Builds it: I rolled 1. “I have made double 1. Double 1 is 2.”', tool={'k': 'dice', 'n': 1, 'value': 1}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show double 3.', correct_when='Builds it: “I have made double 3. Double 3 is 6.”', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
        dict(mode='build', prompt='Show double 2.', correct_when='Builds it: “I have made double 2. Double 2 is 4.”', tool={'k': 'tenframe', 'count': 2, 'count2': 2}),
        dict(mode='build', prompt='Show double 5.', correct_when='Builds it: “I have made double 5. Double 5 is 10.” The ten frame is full.', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='point', prompt='Point to 2 equal parts of 8.', correct_when='Points to 4 and 4. “Double 4 is 8.”', tool={'k': 'sharemat', 'n': 8, 'groups': 2, 'kind': 'cube'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 3 spots drawn: double 3 is 6', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'spot', 'kind_b': 'spot'}),
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 2 dots drawn in the bottom row: double 2 is 4', tool={'k': 'tenframe', 'count': 2, 'count2': 2}),
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 4 dots drawn on the empty side: double 4 is 8', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
        dict(mode='build', prompt='Use counters on the plates to show 2 equal groups that make 6.', correct_when='Builds it: 3 and 3: double 3 is 6', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'counter'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 and 3: “Double 3 is 6.” (If time: card 8 is 4 and 4.)', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_SAME = "Reteach the prerequisite: make the same: put 1 counter under each counter in the top row. Match them one to one: the same."
_CNT = "Reteach the prerequisite: count all to 10: touch each counter once and say one number. The last number is how many."
_BLD = lambda n: dict(mode='build', prompt='Make the same with counters.', correct_when=f'Builds it: {n} in the bottom row: double {n} is {2 * n}',
                      tool={'k': 'tenframe', 'count': n, 'count2': n})
# a partly worked We Do 1 (the I Do 1 type): the dice shows 4, the top row has 4 and the bottom row has 2; children put the last 2 and count all
add_problem(L, "wedo", dict(prompt="Show double 4.", svg=roll(4, 4, 2), a="2 more in the bottom row: 4 and 4. “I have made double 4. Double 4 is 8.”",
                            notes="Partly worked: the top row has 4 and the bottom row has 2. Children put 2 more in the bottom row, check the rows are the same, count all: 8."),
            dict(intro="In this problem we finish the last step.", point="The top row has 4. The bottom row needs the same: 4. It has 2, so 2 more. 4 and 4 is 8.",
                 steps=["Point to the dice: 4.", "Point to the top row: 4.", "Point to the bottom row: 2. Children put 2 more.", "Count all: 8. Say: “Double 4 is 8.”"],
                 say="“The top row has 4. Make the bottom row the same. Count all.”", student="“I have made double 4. Double 4 is 8.”",
                 ell="Point top, point bottom: “the same”.", tier2="Put a counter under each top counter, one at a time.",
                 watch="Putting 4 more in the bottom row (6). Response: “One under each top counter. Is there an empty one?”", stuck=_SAME,
                 tools=[{"k": "tenframe", "count": 4, "count2": 2}]),
            dict(concrete=["Put 4 red counters in the top row.", "Put 1 blue counter under each red one.", "Count all: 8."],
                 visual=["Draw 4 dots in the top row.", "Draw 1 dot under each one. Count all: 8."], say="“4 and 4: double 4 is 8.”", tools=[b.TF(4, 4), b.PW(8, [4, 4])]),
            best=_MK(4), tools=(b.TF(4, 4), b.PW(8, [4, 4])), nopencil=_BLD(4), at=0)


def _row(n):
    return (dict(stars=1, prompt=f"Draw the same in the bottom row. Show double {n}.", svg=dframe(n, 0, s=60, cols=n + 1, write=True),
                 a=f"{n} dots drawn in the bottom row: double {n} is {2 * n}"),
            dict(intro=f"In this problem we make double {n}.", steps=[f"Count the top row: {n}.", "Draw 1 dot under each one.", f"Count all: {2 * n}."],
                 point=f"★ Double {n}: the same in the bottom row. {n} and {n} is {2 * n}.", tell="“One under each counter.”", ell=f"Frame: “I have made double {n}.”",
                 tier2="Put real counters under each one.", watch="Filling the whole bottom row. Response: “The same as the top. One under each.”",
                 stuck=_SAME, tools=[{"k": "tenframe", "count": n}]),
            dict(concrete=[f"Put {n} counters in the top row.", "Put 1 counter under each one.", f"Count all: {2 * n}."],
                 visual=[f"Draw 1 dot under each counter: {n}.", f"Count all: {2 * n}."], say=f"“{n} and {n}: double {n} is {2 * n}.”", tools=[b.TF(n, n), b.PW(2 * n, [n, n])]))


# 3 ★ of one type in a row (the I Do 1 type, draw the same in the bottom row): double 2, and new double 3 and double 4
move(L, "youdo", 1, 0)          # double 2 comes first; the ladybug wings follow the 3 ★
add_problem(L, "youdo", *_row(3), best=_MK(3), tools=(b.TF(3, 3), b.PW(6, [3, 3])), nopencil=_BLD(3), at=1)
add_problem(L, "youdo", *_row(4), best=_MK(4), tools=(b.TF(4, 4), b.PW(8, [4, 4])), nopencil=_BLD(4), at=2)
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count to 5: touch each counter in the row once and say one number."), (None, None)],
    "ido": [(None, _SAME), (None, _SAME)],
    "wedo": [(None, None), (None, _SAME), (None, _SAME), (None, _CNT), (None, "Reteach the prerequisite: share fairly: give 1 to each row, then 1 to each row again, until none are left.")],
    "youdo": [(None, _SAME), (None, None), (None, None), (None, _SAME), (None, _SAME), (None, "Reteach the prerequisite: share fairly: give 1 to each plate, then 1 to each plate again.")],
    "exit": [("“Show double 3 on the ten frame. Count it.”", _SAME)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "draw the same in the bottom row" problems
