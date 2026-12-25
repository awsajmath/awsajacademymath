"""PK4 · Double to 8 (find a double) (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 7: the teaching slides (double or not double? 2 fingers and 2
hands of 2: double, "Double 2 is 4"; 1 carrot and 3 carrots: not double; a die of 4 and two dice of 4: "Double 4 is
8"; pencil pots: not double; dice of 3: "Double 3 is 6"; your turn: images of doubles and not doubles, how do you
know?), the step page and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, numcards, numcard, hand, grid_of, line_of, pot, one
from defs._hands import ahand as _ahand  # the approved hand set (picture fixes, 4 Dec)
from defs._img import as_image
ahand = lambda n, s=150, tone=None, side="R": as_image(_ahand(n, s=s, tone=tone, side=side))
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, attach, domino, thumbs, arrow, tenframe, jug, shape


def _dbl(a, b):
    """one group, an arrow, then two groups (double if b is the same as a)."""
    return side(a, arrow(80, 36), b, gap=26)


def _yn(s=80):
    return side(thumbs(True, s), thumbs(False, s), gap=24)


def _pair(x, y, gap=14):
    return F(side(x, y, gap=gap), pad=10)


L = dict(
    id="PK_Double_to_8_find_a_double", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole"],
    grade="PK4",
    title="Double to 8 (find a double)",
    ican="I can find a double.",
    ccss="K.OA.A.1",
    wrm="WRM Reception · Spring Block 3 · Step 7",
    warm_domains=["Number", "Number", "Capacity", "Shape"],
    warm=[],
    prereq=[
        dict(q=f'Count the dots. How many?{V(side(die(6, s=90), gap=10))}', a="6", slide="Count the dots. How many?"),
        dict(q=f'The same? Circle yes or no.{V(side(die(3, s=80), die(3, s=80), _yn(70), gap=24))}', a="yes (thumb up): 3 and 3 are the same", slide="Are they the same? Circle yes or no."),
    ],
    intro=dict(
        vocab=[("double", "the same and the same again"), ("same", "an equal amount"), ("different", "not the same")],
        svg=_dbl(die(3, s=90), side(die(3, s=90), die(3, s=90), gap=12)),
        rule="A double is the same and the same again.",
        stem="Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Double or not double?", svg=_dbl(ahand(2, s=150, tone="light"), side(ahand(2, s=150, tone="brown", side="L"), ahand(2, s=150, tone="brown"), gap=10)),
             a="double: 2 and 2 are the same. “Double 2 is 4.”",
             notes="Hold up 2 fingers. Then 2 on each hand. ASK: 'Is it the same and the same again?' (Yes: thumbs up.) "
                   "Count all: 4. All say: 'Double 2 is 4.'"),
        dict(prompt="Double or not double?", svg=_dbl(one("banana", 80), line_of("banana", 3, s=70, gap=12)),
             a="not double: 1 banana, then 3. 3 is not 1 and 1.",
             notes="ASK: 'Is it the same again?' Count: 1, then 3. SAY: 'Double 1 is 2. This is 3. Not double.' Thumbs down."),
    ],
    wedo=[
        dict(prompt="Double or not double?", svg=_dbl(die(4, s=100), side(die(4, s=100), die(4, s=100), gap=12)),
             a="double. “Double 4 is 8.”",
             notes="Children show thumbs up or down. A child counts both dice: 8. All say: 'Double 4 is 8.'"),
        dict(prompt="Double or not double?", svg=_dbl(pot(3, s=46), side(pot(3, s=46), pot(2, s=46), gap=14)),
             a="not double: 3 and 2 are not the same",
             notes="Count each pot: 3, then 3 and 2. ASK: 'Are the 2 pots the same?' (No) Thumbs down. SAY: 'Not double.'"),
        dict(prompt="Double or not double?", svg=_dbl(die(3, s=100), side(die(3, s=100), die(3, s=100), gap=12)),
             a="double. “Double 3 is 6.”",
             notes="Thumbs up or down. Count all the dots: 6. All say: 'Double 3 is 6.' Partners roll 2 dice: is it a double?"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the double.", svg=_w(stack(domino(2, 2, s=90), domino(1, 3, s=90), gap=30)), a="the top domino (2 and 2)"),
        dict(stars=1, prompt="Double or not double? Circle.", svg=_w(stack(F(grid_of("strawberry", 2, per=2, s=70), pad=10), F(grid_of("strawberry", 2, per=2, s=70), pad=10), _yn(80), gap=20)),
             a="double (thumb up): 2 and 2"),
        dict(stars=2, prompt="Circle the double.", svg=_w(stack(_pair(die(4, s=80), die(3, s=80)), _pair(die(4, s=80), die(4, s=80)), gap=22)), a="the bottom pair (4 and 4)"),
        dict(stars=3, prompt="Count. Circle the number. Double 3 is ___.", svg=_w(stack(F(grid_of("apple", 3, per=3, s=60), pad=10), F(grid_of("apple", 3, per=3, s=60), pad=10),
                                                                                       side(*[numcard(n, w=56, h=62, fs=44) for n in (5, 6, 7)], gap=14), gap=30)),
             a="6"),
    ],
    exit=[
        dict(wide=True, prompt="Point to the double.", svg=side(domino(3, 3, s=110), domino(2, 4, s=110), gap=60), work="",
             a="the 3 and 3 domino; double 4 is 8 (two hands of 4)"),
    ],
)
L["warm4"] = [
    W("How many fingers?", ahand(3, s=150, tone="dark"), "3", "How many fingers?", "Number", "fluency"),
    W("7 counters. 1 more. Circle how many.", stack(tenframe(7, s=40), one("counter", 40, "#3f9b3a"), numcards([6, 7, 8], w=50, h=58, fs=40, gap=14, write=False), gap=10),
      "8", "7 counters. 1 more. Circle how many.", "Number", "last week"),
    W("Circle the <b>full</b> pitcher.", side(F(jug(water=1, w=110, h=140)), F(jug(water=0.4, w=110, h=140)), gap=24), "the pitcher on the left", "Circle the full pitcher.", "Capacity", "last month"),
    W("Circle the shape with 3 corners.", side(F(shape("square", 66)), F(shape("triangle", 70)), F(shape("circle", 70)), gap=20),
      "the triangle (in the middle)", "Circle the shape with 3 corners.", "Shape", "last term"),
]
L["student_intro"] = "In this lesson we will find doubles."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 7), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 7 · Double to 8 (find a double)"
L["guide_url"] = "https://drive.google.com/file/d/1PhO4bvu3zYB3LVymyJV01YPMqFjHn2X4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A double is the same and the same again. We look at two groups and decide: double or not double. “Double 3 is 6.”</p>
<div class="dnm"><b>Do not miss:</b> both groups must be the same. Check by counting each group.</div>
<h4>Key model</h4><p>One group, an arrow, then two groups: thumbs up (double) or thumbs down (not double).</p>
<h4>Avoid</h4><p>+ and = signs. Doubles past 8.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: fingers (fluency), 1 more (last week), capacity (last month), shapes (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 6 dots.</li><li>Say if two dice are the same.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot judge “the same or not the same” for two amounts, stay there. A double is only “the same and the same”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = the same and the same again</li><li><b>same</b> = an equal amount</li><li><b>different</b> = not the same</li></ul>
<h4>Teacher words</h4><ul><li>“Double or not double?”</li><li>“How do you know?”</li><li>“Double ___ is ___.”</li></ul>
<h4>Routine</h4><p>Count each group, say same or different, thumbs up or down, say the stem.</p>
<h4>Resources</h4><p>Dice, dominoes, pencil pots, picture cards of doubles and not doubles.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2 fingers, then 2 and 2: double 2 is 4.</li><li>1 banana, then 3: not double.</li></ol>
<h4>Watch for</h4><ul><li><b>Two groups means double:</b> “Count each group. Are they the same?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Dice of 4 (double), pencil pots of 3 and 2 (not double), dice of 3 (double). Then partners roll 2 dice.</p>
<h4>Watch for</h4><ul><li><b>Looks the same, not counted:</b> “Count both. Then decide.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Dice and counters on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: double or not double. Leave “Double 3 is ___” (★★★) until finding doubles is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, point and say)</h4><ul><li>Two dominoes, 3 and 3, 2 and 4: “Point to the double.”</li><li>Show two hands of 4: “Double 4 is ___.” (8)</li></ul>
<h4>Show call</h4><p>Show 2 strawberries and 1 strawberry. “Double or not? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“Double ___ is ___.” “It is a double because they are the same.” “It is not a double.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 7 slides and the double or not double activity, redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: show 3 fingers; add a real counter; fill a real pitcher; count the corners with a finger.")
L["learn_guide"] = _gd(intro="In this lesson we will find doubles.",
                       point="A double is 2 groups that are the same.",
                       ell="Pre-teach 3 words: double (two hands the same), same (hands level), different (hands at different heights).",
                       student="“Double ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real dice and fingers. Count each group out loud.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the dots. How many?", steps=["Touch each dot.", "Count: 1 to 6.", "Say: “There are 6.”"],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Count to 8: one touch, one number. The last number is how many.", say="“How many dots? How do you know?”", ell="Frame: “There are 6 dots.”",
            tier2="Put a counter on each dot.",
            watch="Counting a dot twice. Response: “One touch each. Put a counter on each dot.”"),
        _gd(intro="In this problem we look at 2 dice. Are they the same?", steps=["Count the first dice: 3.", "Count the second dice: 3.", "Same: circle yes."],
            point="The same means the same number: 3 and 3. We count or match to check.", say="“Are these two the same? How do you know?”", ell="Frame: “They are the same.”",
            tier2="Match real dice side by side.",
            watch="Circling no. Response: “Count both. 3 and 3? Match them: none left over, so the same.”",
            stuck="Gate: if same or not the same is not secure, play a matching game with dice before the lesson."),
    ],
    ido=[
        _gd(intro="In this problem we see 2 fingers, then 2 and 2.", steps=["Show 2 fingers.", "Show 2 on each hand.", "Same: thumbs up.", "Say: “Double 2 is 4.”"],
            tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}],
            point="A double is the same number again: 2 and 2. Double 2 is 4 because 2 and 2 more is 4.", say="“Double or not double? How do you know?”", student="“Double 2 is 4.”",
            ell="Two hands up the same: “double”.", tier2="Children copy with their own fingers.",
            watch="Saying double 2 is 2. Response: “2 and 2 more. Count all: 4.”"),
        _gd(intro="In this problem we see 1 banana, then 3.", steps=["Count: 1.", "Count: 3.", "Is 3 the same as 1 and 1? No.", "Thumbs down: not double."],
            tools=[{"k": "counters", "n": 3, "color": "yellow"}],
            point="Not double: the second group is not the same as the first. 1 and 3 are different.", say="“Is it the same again? How do you know?”", student="“It is not a double.”",
            ell="Thumbs down: “not double”.", tier2="Show 1 and 1 next to the 3.",
            watch="Thumbs up because there are more. Response: “Double 1 is 1 and 1. Is the second group 1?”"),
    ],
    wedo=[
        _gd(intro="In this problem we see a die of 4, then two dice of 4.", steps=["Count each dice: 4 and 4.", "Same: thumbs up.", "Count all: 8.", "Say: “Double 4 is 8.”"],
            tools=[{"k": "tenframe", "count": 8}],
            point="Double 4 is 8: 4 and the same 4 again make 8.", say="“How do you know it is a double? How many in all?”", student="“Double 4 is 8.”",
            ell="Frame: “Double ___ is ___.”", tier2="Build 4 and 4 on a ten frame.",
            watch="Counting one die only. Response: “A double has 2 groups. Count both dice.”"),
        _gd(intro="In this problem we look at pencil pots.", steps=["Count the pots: 3 and 2.", "Not the same.", "Thumbs down: not double."],
            tools=[{"k": "counters", "n": 5, "color": "red"}],
            point="Different amounts are not a double: 3 and 2 are not the same.", say="“Are the pots the same? How do you know?”", student="“It is not a double.”",
            ell="Hands at different heights: “different”.", tier2="Take real pencils out of 2 pots and line them up.",
            watch="Thumbs up because there are 2 pots. Response: “2 pots is not enough. Count each pot. 3 and 2: the same?”"),
        _gd(intro="In this problem we see a die of 3, then two dice of 3.", steps=["Count each dice: 3 and 3.", "Same: thumbs up.", "Count all: 6.", "Say: “Double 3 is 6.”"],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="Double 3 is 6: 3 and the same 3 again.", say="“Double or not double? How many in all? How do you know?”", student="“Double 3 is 6.”",
            ell="Frame: “Double ___ is ___.”", tier2="Roll real dice with a partner.",
            watch="Saying 5. Response: “Count all the dots again, one touch each: 6.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the double.", steps=["Count each side of the domino.", "Find 2 sides the same.", "Circle it."],
            tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}],
            point="A double has the same on both sides: 2 and 2.", ell="Frame: “2 and 2. It is a double.”", tier2="Cover one side, then the other.",
            tell="“Both sides the same.”",
            watch="Circling 1 and 3. Response: “Count each side. 1 and 3: the same?”"),
        _gd(intro="In this problem we decide: double or not double?", steps=["Count each group: 2 and 2.", "Same: double.", "Circle thumbs up."],
            tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}],
            point="2 and 2 is a double: the same number in each group.", ell="Frame: “It is a double.”", tier2="Put counters on each strawberry.",
            tell="“Count each group.”",
            watch="Circling thumbs down. Response: “Count each group: 2 and 2. The same, so a double.”"),
        _gd(intro="In this problem we find the pair of dice that is a double.", steps=["Count each pair: 4 and 3, 4 and 4.", "Find the same: 4 and 4.", "Circle it."],
            tools=[{"k": "tenframe", "count": 8}],
            point="★★ Compare to find the double: both dice must show the same number.", ell="Frame: “4 and 4 is a double.”", tier2="Count each dice with a finger.",
            tell="“Both dice the same.”",
            watch="Circling 4 and 3 because it looks close. Response: “Close is not the same. Count both. 4 and 3: the same?”"),
        _gd(intro="In this problem we find double 3.", steps=["Count each group: 3 and 3.", "Count all: 6.", "Circle 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="★★★ Double 3 is 6: 3 and 3 more.", ell="Frame: “Double 3 is 6.”", tier2="Build 3 and 3 with cubes.",
            tell="“Count all the apples.”",
            watch="Circling 5. Response: “Count all again, one touch each.”", reveals="Says the double and the total. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we point to the double.", steps=["Count each domino.", "Point to 3 and 3.", "Show two hands of 4.", "Say: “Double 4 is 8.”"],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}],
            point="Recognize a double (the same again) and say the double sentence to 8.", reveals="Points to 3 and 3; says “Double 4 is 8.” Note who picks 2 and 4.",
            ell="Frame: “Double ___ is ___.”", tier2="Allow counting with a finger.",
            watch="Pointing to 2 and 4 (also 6 dots). Note it; do not correct during the exit ticket."),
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
        (None, None, _S(["Put a counter on each dot.", "Count: 1 to 6."], ["Touch each dot as you count.", "The last number is 6."],
                        "“The last number tells how many: 6.”", [{"k": "counters", "n": 6, "color": "red"}, {"k": "dice", "n": 1, "value": 6}])),
        (None, [{"k": "dice", "n": 2, "values": [3, 3]}], _S(["Put 3 counters on each dice.", "Line up the 2 rows. Do they match? Yes."], ["Draw lines from each dot to a dot on the other dice.", "None left over: the same."],
                        "“3 and 3: the same.”", [{"k": "dice", "n": 2, "values": [3, 3]}, _DC(3, 3)])),
    ],
    "ido": [
        (None, None, _S(["Show 2 fingers on each hand.", "Hold the hands together: same? Yes.", "Count all: 4."], ["Draw 2 dots and 2 dots.", "Same: a double. Count: 4."],
                        "“2 and 2 are the same, so it is a double: 4.”", [_PW(2, 2), {"k": "fingers", "n": 4}])),
        (None, None, _S(["Put 1 banana. Then put 3 bananas.", "Is 3 the same as 1 and 1? No."], ["Draw 1 dot, then 1 dot again: 2.", "3 is not 2: not a double."],
                        "“Double 1 is 2, not 3. Not a double.”", [{"k": "counters", "n": 3, "color": "yellow"}, _PW(1, 1)])),
    ],
    "wedo": [
        (None, None, _S(["Put 4 counters on each dice.", "Same? Yes. Move them to a ten frame: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                        "“4 and 4 are the same: double 4 is 8.”", [{"k": "tenframe", "count": 8}, _DC(4, 4)])),
        (None, None, _S(["Put 3 cubes in one pot and 2 in the other.", "Line them up: one is left over."], ["Draw 3 dots and 2 dots.", "Match them: 1 left over. Not the same."],
                        "“3 and 2 are not the same: not a double.”", [{"k": "counters", "n": 5, "color": "red"}, _DC(3, 2)])),
        (None, None, _S(["Put 3 counters on each dice.", "Same? Yes. Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."],
                        "“3 and 3 are the same: double 3 is 6.”", [_PW(3, 3), _DC(3, 3)])),
    ],
    "youdo": [
        (None, None, _S(["Put counters on each side of a domino: 2 and 2, then 1 and 3.", "Which has the same on both sides?"], ["Count each side.", "Circle the domino with 2 and 2."],
                        "“Same on both sides: 2 and 2 is a double.”", [_DC(2, 2), _DC(1, 3)])),
        (None, None, _S(["Put 2 strawberries (or counters) in each box.", "Line them up: same? Yes."], ["Count each box: 2 and 2.", "Same: thumb up."],
                        "“2 and 2 are the same: a double.”", [_PW(2, 2), _DC(2, 2)])),
        (None, None, _S(["Put counters on each pair: 4 and 3, then 4 and 4.", "Line them up. Which pair has none left over?"], ["Count each dice.", "Circle the pair with 4 and 4."],
                        "“4 and 4 are the same: a double.”", [{"k": "dice", "n": 2, "values": [4, 4]}, {"k": "tenframe", "count": 8}])),
        (None, None, _S(["Put 3 apples (or cubes) and 3 more.", "Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6. Circle 6."],
                        "“Double 3 is 6.”", [_PW(3, 3), {"k": "tenframe", "count": 6}])),
    ],
    "exit": [
        (None, None, _S(["Put counters on each domino: 3 and 3, 2 and 4.", "Which has the same on both sides?", "Show 4 fingers on each hand: 8."], ["Count each side.", "Point to the domino with 3 and 3."],
                        "“Same on both sides is a double.”", [_DC(3, 3), _PW(4, 4)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger that is up.", "Say one number for each finger.", "The last number is how many: 3."],
          point="Each finger up is one. The last number tells how many: 3.", ell="Frame: “There are 3 fingers.”", tier2="Show the same fingers on your hand.",
          watch="Counting fingers that are down. Response: “Count only the fingers that are up.”", tools=[{"k": "fingers", "n": 3}],
          support=_S(["Show 3 fingers on your hand.", "Touch each one and count: 1, 2, 3."], ["Draw 3 lines.", "Check off each one as you count."],
                     "“3 fingers up: the last number is 3.”", [{"k": "fingers", "n": 3}, {"k": "dotcards", "n": 3}])),
    _gd26(intro="In this box we find 1 more than 7.", steps=["Count the 7 counters.", "Put 1 more.", "Count on: 8. Circle 8."],
          point="1 more is the next number: after 7 comes 8.", ell="Frame: “1 more than 7 is 8.”", tier2="Put real counters on a ten frame.",
          watch="Circling 7. Response: “We put 1 more. Count on from 7.”", tools=[{"k": "tenframe", "count": 7, "frames": 1}],
          support=_S(["Put 7 counters on a ten frame.", "Put 1 more. Count on from 7: 8."], ["Point to 7 on the track.", "Step 1 box along: 8."],
                     "“1 more than 7 is 8.”", [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 7, "hide": [8]}])),
    _gd26(intro="In this box we find the full pitcher.", steps=["Look at both pitchers.", "Find the one with water to the top.", "Circle it."],
          point="Full means it holds as much as it can: water to the top.", ell="Frame: “This pitcher is full.”", tier2="Fill a real pitcher with water to the top.",
          watch="Circling the other pitcher. Response: “Is its water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0.4]}],
          support=_S(["Fill a clear pitcher to the top.", "Fill another pitcher only a little. Which is full?"], ["Point to each pitcher.", "Circle the one with water to the top."],
                     "“Full means to the top.”", [{"k": "jug", "scale": False, "jugs": [1, 0.4]}])),
    _gd26(intro="In this box we find the shape with 3 corners.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the triangle."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 corners.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}],
          support=_S(["Hold a square, a triangle and a circle block.", "Touch each corner and count."], ["Draw a triangle.", "Dot its 3 corners."],
                     "“3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_D = lambda a, c, k="dot": [b.DC(a + c, "domino", parts=[a, c]), b.ML(a, c, k, k), b.DI(a, c)]
_DS = lambda a, c, k="counter": (b.ML(a, c, k, k), b.DC(a + c, "domino", parts=[a, c]))
set_best(L, {
    "warm": [
        [b.FG(3), b.DC(3, "line"), b.FD(3, "fingers")],
        [b.TF(7, 1), b.NT(1, 10, marker=7, hide=[8]), b.FG(8)],
        [b.JUG(1, 0.4), b.POUR(["jug", "jug"], [1, 0.4], ask="full")],
        [b.S2("square", "triangle", "circle", show=["vertices"], hide=True), b.PB(["triangle"]), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])],
    ],
    "prereq": [
        [b.CM(6, "dot", "array"), b.DI(6), b.CN(6, rows=3, color="red")],
        [b.DI(3, 3), b.ML(3, 3, "dot", "dot"), b.DC(6, "domino", parts=[3, 3])],
    ],
    "ido": [
        [b.FG(4), b.ML(2, 2, "finger", "finger"), b.PW(4, [2, 2])],
        [b.ML(1, 3, "banana", "banana"), b.PW(2, [1, 1]), b.CN(3, color="yellow")],
    ],
    "wedo": [_D(4, 4), [b.ML(3, 2, "cube", "cube"), b.DC(5, "domino", parts=[3, 2]), b.CT(3, 2)], _D(3, 3)],
    "youdo": [
        [b.DC(4, "domino", parts=[2, 2]), b.DC(4, "domino", parts=[1, 3]), b.ML(2, 2)],
        [b.ML(2, 2, "strawberry", "strawberry"), b.DC(4, "domino", parts=[2, 2]), b.PW(4, [2, 2])],
        [b.DI(4, 4), b.DI(4, 3), b.ML(4, 4)],
        [b.SH(6, 2, "apple", pairs=True), b.PW(6, [3, 3]), b.DI(3, 3, doubles=True)],
    ],
    "exit": [
        [b.DC(6, "domino", parts=[3, 3]), b.DC(6, "domino", parts=[2, 4]), b.ML(4, 4, "finger", "finger")],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(3), b.DC(3, "line")), (b.TF(7, 1), b.NT(1, 10, marker=7, hide=[8])), (b.POUR(["jug", "jug"], [1, 0.4], ask="full"), b.JUG(1, 0.4)),
             (b.PB(["triangle", "square"]), b.S2("square", "triangle", "circle", show=["vertices"]))],
    "prereq": [(b.CN(6, rows=3, color="red"), b.DI(6)), _DS(3, 3)],
    "ido": [(b.FG(4), b.PW(4, [2, 2])), (b.ML(1, 3, "banana", "banana"), b.PW(2, [1, 1]))],
    "wedo": [(b.ML(4, 4, "counter", "counter"), b.TF(4, 4)), _DS(3, 2, "cube"), _DS(3, 3)],
    "youdo": [(b.ML(2, 2, "counter", "counter"), [b.DC(4, "domino", parts=[2, 2]), b.DC(4, "domino", parts=[1, 3])]), _DS(2, 2, "strawberry"),
              (b.ML(4, 4, "counter", "counter"), [b.DI(4, 4), b.DI(4, 3)]), (b.SH(6, 2, "apple", pairs=True), b.PW(6, [3, 3]))],
    "exit": [(b.ML(3, 3, "counter", "counter"), [b.DC(6, "domino", parts=[3, 3]), b.PW(8, [4, 4])])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'tenframe', 'count': 7, 'count2': 1}),
        dict(mode='point', prompt='Point to the full pitcher.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the pitcher on the left', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.4]}),
        dict(mode='point', prompt='Point to the shape with 3 corners.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['vertices'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'dot', 'layout': 'array'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are they the same?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes (thumb up): 3 and 3 are the same', tool={'k': 'dice', 'n': 2, 'values': [3, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): double: 2 and 2 are the same. “Double 2 is 4.”', tool={'k': 'fingers', 'n': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): not double: 1 banana, then 3. 3 is not 1 and 1.', tool={'k': 'matchline', 'a': 1, 'b': 3, 'kind_a': 'banana', 'kind_b': 'banana'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): double. “Double 4 is 8.”', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): not double: 3 and 2 are not the same', tool={'k': 'matchline', 'a': 3, 'b': 2, 'kind_a': 'cube', 'kind_b': 'cube'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): double. “Double 3 is 6.”', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the double.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top domino (2 and 2)', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): double (thumb up): 2 and 2', tool={'k': 'matchline', 'a': 2, 'b': 2, 'kind_a': 'strawberry', 'kind_b': 'strawberry'}),
        dict(mode='point', prompt='Point to the double.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom pair (4 and 4)', tool={'k': 'dice', 'n': 2, 'values': [4, 4]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'apple', 'pairs': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the double.', correct_when='Points to the 3 and 3 domino; double 4 is 8 (two hands of 4)', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
from defs._pk_a import caption  # noqa: E402
_YN = lambda a, c, k, ans: dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer=ans,
                                correct_when=f'Shows {ans} (card or thumb {"up" if ans == "yes" else "down"}): {a} and {c}', tool={'k': 'matchline', 'a': a, 'b': c, 'kind_a': k, 'kind_b': k})
_DBL = "Reteach the prerequisite: the same or not the same: put 2 groups of counters in 2 lines and match them one to one. None left over: the same."
_CNT = "Reteach the prerequisite: count to 8: touch each dot once and say one number. The last number is how many."
# a partly worked We Do 1 (the I Do 1 type): the dice of 2 and the first dice of the pair are counted; children count the last dice and decide
add_problem(L, "wedo", dict(prompt="Double or not double?", svg=_dbl(caption(die(2, s=100), "2", fs=40), side(caption(die(2, s=100), "2", fs=40), caption(die(2, s=100), "?", fs=40), gap=12)),
                            a="double: 2 and 2. “Double 2 is 4.”",
                            notes="Partly worked: the first dice and the first dice of the pair are counted (2 and 2). Children count the last dice, show thumbs up or down and say “Double 2 is 4.”"),
            dict(intro="In this problem we finish the last step.", point="2 and 2 are the same, so it is a double. Double 2 is 4.",
                 steps=["Point to the 2 under the first dice.", "Point to the 2 under the next dice.", "Children count the last dice: 2.", "Same: thumbs up. Say: “Double 2 is 4.”"],
                 say="“We counted 2 and 2. Count the last dice. Double or not double?”", student="“Double 2 is 4.”",
                 ell="Frame: “2 and 2. It is a double.”", tier2="Put 2 counters on each dice.",
                 watch="Thumbs up before counting. Response: “Count the last dice first. Is it 2?”", stuck=_DBL, tools=[{"k": "dice", "n": 2, "values": [2, 2]}]),
            dict(concrete=["Put 2 counters on each dice.", "Line up the 2 rows. None left over: the same."], visual=["Draw 2 dots and 2 dots.", "Same: a double. Count all: 4."],
                 say="“2 and 2 are the same: double 2 is 4.”", tools=[{"k": "dice", "n": 2, "values": [2, 2]}]),
            best=[b.DI(2, 2), b.ML(2, 2, "dot", "dot"), b.DC(4, "domino", parts=[2, 2])],
            tools=(b.ML(2, 2, "counter", "counter"), b.DC(4, "domino", parts=[2, 2])),
            nopencil=_YN(2, 2, 'dot', 'yes'), at=0)


def _ynp(kind, a, c, col=None):
    """the You Do 2 layout: 2 framed groups, then thumbs up and thumbs down to circle."""
    return _w(stack(F(grid_of(kind, a, per=3, s=64, col=col), pad=10), F(grid_of(kind, c, per=3, s=64, col=col), pad=10), _yn(80), gap=20))


def _ynote(kind, a, c, ans):
    same = a == c
    return (dict(intro=f"In this problem we decide: double or not double?", steps=[f"Count each group: {a} and {c}.", "Same: double." if same else "Not the same: not double.",
                                                                                     f"Circle thumbs {'up' if same else 'down'}."],
                 point=f"★ {a} and {c} {'are the same: a double' if same else 'are not the same: not a double'}.", tell="“Count each group.”",
                 ell=f"Frame: “It is {'a double' if same else 'not a double'}.”", tier2=f"Put a counter on each {kind}.",
                 watch=(f"Circling thumbs down. Response: “Count each group: {a} and {c}. The same?”" if same else
                        f"Circling thumbs up because there are 2 groups. Response: “Count each group: {a} and {c}. The same?”"),
                 stuck=_DBL, tools=[{"k": "matchline", "a": a, "b": c, "kind_a": kind, "kind_b": kind}]),
            dict(concrete=[f"Put {a} counters and {c} counters in 2 lines.", "Match them one to one. " + ("None left over: the same." if same else "1 is left over: not the same.")],
                 visual=[f"Count each group: {a} and {c}.", f"Circle thumbs {'up' if same else 'down'}."],
                 say=f"“{a} and {c} {'are the same: a double' if same else 'are not the same: not a double'}.”", tools=[{"k": "matchline", "a": a, "b": c, "kind_a": kind, "kind_b": kind}]))


# 3 ★ of one type in a row (double or not double? circle the thumb): fish 3 and 3, strawberries 2 and 2, ducks 2 and 3
add_problem(L, "youdo", dict(stars=1, prompt="Double or not double? Circle.", svg=_ynp("fish", 3, 3), a="double (thumb up): 3 and 3"), *_ynote("fish", 3, 3, "yes"),
            best=[b.ML(3, 3, "fish", "fish"), b.DC(6, "domino", parts=[3, 3]), b.PW(6, [3, 3])], tools=(b.ML(3, 3, "counter", "counter"), b.DC(6, "domino", parts=[3, 3])),
            nopencil=_YN(3, 3, 'fish', 'yes'), at=0)
move(L, "youdo", 2, 1)          # the strawberries 2 and 2 (★) come second; "Circle the double" (dominoes) follows
add_problem(L, "youdo", dict(stars=1, prompt="Double or not double? Circle.", svg=_ynp("duck", 2, 3), a="not double (thumb down): 2 and 3"), *_ynote("duck", 2, 3, "no"),
            best=[b.ML(2, 3, "duck", "duck"), b.DC(5, "domino", parts=[2, 3]), b.CT(2, 3)], tools=(b.ML(2, 3, "counter", "counter"), b.DC(5, "domino", parts=[2, 3])),
            nopencil=_YN(2, 3, 'duck', 'no'), at=2)
fill_teacher(L, {
    "prereq": [(None, _CNT), (None, None)],
    "ido": [(None, _DBL), (None, "Reteach the prerequisite: double 1 is 2: show 1 finger on each hand. Then put 3 next to it: 3 is not 2.")],
    "wedo": [(None, None), (None, _CNT), (None, _DBL), (None, _CNT)],
    "youdo": [(None, None), (None, _DBL), (None, None), (None, _DBL), (None, _DBL), (None, _CNT)],
    "exit": [("“Point to the double. Then show double 4 on your hands.”", _DBL)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Double or not double?" problems
