"""PK4 · Doubles to 10 (find a double) (Spring Block 5, Step 11).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 11: the teaching slides (the doubling rhyme with two
hands: double 5 is 10, double 4 is 8, double 3 is 6, double 2 is 4, double 1 is 2, "I have found double ___"), the step
page (notes and guidance, key questions, sentence stems, adult-led activities: double and not double picture cards,
find a partner with the same number shape, sing and make up a doubling rhyme) and its Guide D teaching guide.
All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, frame, hand
from defs._pk_b6 import hands, ladybird, domino, dicedots, numcards, ribbons, rows_of

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)


def card(n, s=110):
    """a number shape card with a dice pattern showing n."""
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="14" fill="#fffdf4" stroke="#222" stroke-width="3"/>'
                                  + dicedots(n, 4 + s / 2, 4 + s / 2, s * 0.26, s * 0.09))


L = dict(
    id="PK_Doubles_to_10_find_a_double", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole", "numbertrack"],
    grade="PK4",
    title="Doubles to 10 (find a double)",
    ican="I can find a double.",
    ccss="K.OA.A.1",
    wrm="WRM Reception · Spring Block 5 · Step 11",
    warm_domains=["Length", "Number"],
    prereq=[
        dict(q=f'Count the fingers. Circle the number.{V(side(hand(4, 130), numcards([3, 4, 5], w=60, h=72, fs=46), gap=30))}', a="4", slide="Count the fingers. Circle the number."),
        dict(q=f'Count 2 and 2. Find double 2.{V(side(hands(2, 2, s=110, gap=16), numcards([3, 4, 5], w=60, h=72, fs=46), gap=30))}', a="4",
             slide="2 here and 2 here. Double 2 is ___."),
    ],
    intro=dict(
        vocab=[("double", "the same amount twice"), ("the same", "matching, equal"), ("not a double", "the sides are different")],
        svg=side(hands(3, 3, s=120), ladybird(2, 2, s=130), gap=50),
        rule="A double has the same number on each side.",
        stem="I have found double ___. Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Show double 5. Double 5 is 10.", svg=hands(5, 5, s=170, gap=60),
             a="“I have found double 5. Double 5 is 10.”",
             notes="Sing the doubling rhyme. Hold up 5 fingers on each hand. SAY: '5 here and 5 here. The same on each hand.' "
                   "Count all: 10. All say: 'I have found double 5. Double 5 is 10.'"),
        dict(prompt="Show double 4. Double 4 is 8.", svg=hands(4, 4, s=170, gap=60),
             a="“I have found double 4. Double 4 is 8.”",
             notes="Children show 4 fingers on each hand. SAY: 'Same on each hand? Yes: a double.' Count both hands: 8. "
                   "All say: 'Double 4 is 8.'"),
    ],
    wedo=[
        dict(prompt="Show double 3. Double 3 is 6.", svg=hands(3, 3, s=170, gap=60),
             a="“I have found double 3. Double 3 is 6.”",
             notes="Children show 3 on each hand and sing the line. ASK: 'How many on this hand? This hand? Altogether?' "
                   "Then double 2 is 4 and double 1 is 2 the same way."),
        dict(prompt="Find a double.", svg=ladybird(2, 2, s=230),
             a="2 spots and 2 spots. “Double 2 is 4.”",
             notes="ASK: 'How many spots on this wing? On that wing?' (2 and 2) 'The same: it is a double.' Count all: 4. "
                   "All say: 'I have found double 2. Double 2 is 4.'"),
        dict(prompt="Compare the sides. Explain: double or not?", svg=side(F(domino(3, 3, s=100)), F(domino(3, 4, s=100)), gap=50),
             a="3 and 3 is a double. 3 and 4 is not a double (the sides are different).",
             notes="Show the picture cards. Children show thumbs up for a double, thumbs down for not a double. "
                   "ASK: 'How do you know?' Count each side: 3 and 3 are the same; 3 and 4 are different. Sort more cards into 2 hoops."),
        dict(prompt="Find a partner with the same number shape.", svg=side(F(card(4)), F(stack(side(card(3, 90), card(4, 90), card(5, 90), gap=20))), gap=60),
             a="the 4 card. “4 and 4 makes double 4. Double 4 is 8.”",
             notes="Give each child a number shape or card from 1 to 5. Children walk and find a partner with the same number. "
                   "Pairs say: '4 and 4 makes double 4.' Check: count both shapes, 8."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the double.", svg=side(ladybird(3, 3, s=170), ladybird(3, 4, s=170), gap=50),
             a="the ladybug with 3 and 3 (on the left)"),
        dict(stars=1, prompt="Find double 3. Circle the number.", svg=stack(F(rows_of([3], "apple", s=56, gap=10)), F(rows_of([3], "apple", s=56, gap=10)), numcards([4, 6, 7], w=60, h=72, fs=46), gap=20),
             a="6"),
        dict(stars=2, prompt="Circle every double.", svg=stack(side(domino(1, 1, s=90), domino(2, 3, s=90), gap=40), side(domino(5, 5, s=90), domino(4, 2, s=90), gap=40), gap=24),
             a="1 and 1, and 5 and 5"),
        dict(stars=3, prompt="Circle 2 cards that make a double.", svg=stack(side(card(2, 110), card(5, 110), gap=40), side(card(3, 110), card(5, 110), gap=40), gap=30),
             a="the two 5 cards: double 5 is 10"),
    ],
    exit=[
        dict(wide=True, prompt="1. Show double 4 on your fingers. 2. Find the double card.", svg=side(F(domino(1, 2, s=130)), F(domino(2, 2, s=130)), gap=70), work="", multistep=False,
             a="4 and 4: “Double 4 is 8.” 2 and 2 is a double (on the right); 1 and 2 is not."),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>longer</b> ribbon.{V(ribbons([6, 3], unit=44))}', a="the pink one",
         slide="Circle the longer ribbon.", strand="Measures: length", when="last month", calc=False),
    dict(q=f'Count 6 and 4. Circle how many.{V(stack(side(rows_of([3, 3], "strawberry", s=46, gap=10), rows_of([2, 2], "strawberry", s=46, gap=10), gap=40), numcards([4, 6, 10], w=60, h=72, fs=46), gap=14))}',
         a="10", slide="Count 6 and 4. Circle how many.", strand="Number", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find doubles."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B5 Step 11), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 11 · Doubles to 10 (find a double)"
L["guide_url"] = "https://drive.google.com/file/d/1DZZZkASIg67xGp962DzfGmt0x6rJJ6i5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A double is the same number on each side. Children find doubles and say: “I have found double ___. Double ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> both parts must be the same. 3 and 4 is not a double.</div>
<h4>Key model</h4><p>Fingers: the same on each hand; double and not double picture cards; number shapes.</p>
<h4>Avoid</h4><p>The + and = signs. Making a new double (that is the next step): today we find them.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the longer ribbon), box 2 is harder (6 and 4 altogether). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>How many fingers on one hand (4).</li><li>Double 2 is 4 (doubles to 8).</li></ul>
<div class="dnm"><b>Gate:</b> if “double = the same amount twice” is not secure, stay on finger doubles: say and show double 1, 2 and 3 before sorting.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = the same amount twice (hold up both hands)</li><li><b>the same</b> = matching, equal</li><li><b>not a double</b> = the sides are different</li></ul>
<h4>Teacher words</h4><ul><li>“Show me the same on each hand: that is a double.”</li><li>“Where can you see a double?”</li><li>“Double or not a double? How do you know?”</li></ul>
<h4>Resources</h4><p>The doubling rhyme, double and not double picture cards (dominoes, ladybugs), number shapes or dice cards 1 to 5 (one per child), 2 hoops for sorting.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sing the doubling rhyme with fingers.</li><li>Double 5 is 10; double 4 is 8: the same on each hand.</li></ol>
<h4>Watch for</h4><ul><li><b>Says only the total (8):</b> chant the stem: “Double 4 is 8.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Double 3, 2 and 1 on fingers; a ladybug double; double or not double cards; find a partner with the same number shape.</p>
<h4>Watch for</h4><ul><li><b>Calls 3 and 4 a double:</b> “The same on each side? No. So it is not a double.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Children may hold up fingers or use counters. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: double or not a double, and the stem. Leave ★★ and ★★★ until finger doubles are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, fingers or show me)</h4><ul><li>“Show me double 4 on your fingers. What is double 4?” (4 and 4, 8)</li><li>“Point to the double card.” (2 and 2; 1 and 2 is not)</li></ul>
<h4>Show call</h4><p>Show a double and a not double card. “Which one is a double? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I have found double ___.” “There are ___ here and ___ there.” “Double ___ is ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 11 slides (the doubling rhyme) and adult-led ideas (double and not double cards, number shape partners, make up a rhyme), redrawn. Materials: counters, dominoes, number shapes or cards 1 to 5.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: length (last month) and 6 and 4 make 10 (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: lay 2 real ribbons side by side; count the strawberries with a finger.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the fingers on one hand.",
        steps=["Touch each finger once.", "Count: 1, 2, 3, 4.", "Circle 4."],
        tools=[{"k": "counters", "n": 4, "color": "red"}, {"k": "tenframe", "count": 4}],
        point="Count the fingers that are up: one number for each finger. The last number is how many.", say="“How many fingers on this hand? How do you know?”", ell="Frame: “There are 4 fingers.”",
        tier2="Children show the same on their own hand and count.",
        watch="Counting the thumb that is down. Response: “Count only the fingers that are up.”"),
    _gd(intro="In this problem we say double 2.",
        steps=["Count this hand: 2.", "Count that hand: 2.", "The same: a double.", "Count all: 4. Circle 4."],
        tools=[{"k": "tenframe", "count": 4}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}],
        point="Double 2 is 4: 2 and the same 2 again.", say="“What is double 2? How do you know?”", ell="Frame: “Double 2 is 4.”",
        tier2="Show 2 fingers on each hand and count them all.",
        watch="Circling 3 (2 and 1 more). Response: “3 is 1 more. Double means the same again: 2 and 2.”",
        stuck="Gate: if a child cannot show double 2 on fingers, practice finger doubles 1, 2, 3 before sorting."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: double, the same, not a double.", point="A double has the same number on each side.",
                       ell="Pre-teach 3 words: double (hold up both hands), the same (match 2 cubes), not a double (hold up 3 and 4 fingers, shake your head).",
                       student="“I have found double ___. Double ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Show the double on fingers and with 2 equal rows of counters before naming it.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we sing double 5 is 10.",
        steps=["Show 5 on this hand.", "Show 5 on that hand.", "The same on each hand: a double.", "Say: “Double 5 is 10.”"],
        tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}],
        point="A double is the same amount twice: 5 and 5. Both hands are full, so 10.", say="“Show me the same on each hand: that is a double. How many altogether?”",
        student="“I have found double 5. Double 5 is 10.”",
        ell="Sing the rhyme line with actions; repeat it 3 times.", tier2="Children copy your hands, then count all 10 fingers.",
        watch="Showing 5 and 4. Response: “Count each hand. The same? Make them the same.”"),
    _gd(intro="In this problem we sing double 4 is 8.",
        steps=["Show 4 on this hand.", "Show 4 on that hand.", "Count all: 8.", "Say: “Double 4 is 8.”"],
        tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [4, 4]}],
        point="Double 4 is 8: 4 on each hand.", say="“What is double 4? How do you know?”", student="“I have found double 4. Double 4 is 8.”",
        ell="Frame: “Double ___ is ___.”", tier2="Put 4 counters by each hand, count all.",
        watch="Saying only 8. Response: “Say it all: double 4 is 8, because 4 and 4 is 8.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we sing double 3 is 6.",
        steps=["Show 3 on each hand.", "Count each hand: 3 and 3.", "Count all: 6.", "Say: “Double 3 is 6.”"],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        point="Double 3 is 6: 3 on each hand. Then double 2 is 4, double 1 is 2.", say="“How many on this hand? This hand? Altogether?”",
        student="“I have found double 3. Double 3 is 6.”",
        ell="Choral, then partner: sing the line.", tier2="Count each hand with a partner's finger.",
        watch="Saying 4 (3 and 1 more). Response: “Double 3 is 3 and 3, not 3 and 1. Show it on your hands.”"),
    _gd(intro="In this problem we find a double on a ladybug.",
        steps=["Count the spots on this wing: 2.", "Count the spots on that wing: 2.", "The same: a double.", "Count all: 4."],
        tools=[{"k": "partwhole", "whole": 4, "parts": [2, 2]}, {"k": "counters", "n": 4, "color": "red"}],
        point="Doubles are in pictures too: 2 spots on each wing is the same twice.", say="“Where can you see a double? How do you know?”",
        student="“I have found double 2. Double 2 is 4.”",
        ell="Frame: “There are ___ here and ___ there.”", tier2="Put a counter on each spot.",
        watch="Counting one wing only. Response: “A double has 2 parts. And this wing? Count both.”"),
    _gd(intro="In this problem we say double or not a double.",
        steps=["Count each side of the card.", "3 and 3: the same, a double.", "3 and 4: different, not a double.", "Thumbs up or thumbs down."],
        tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}, {"k": "counters", "n": 7, "color": "red"}],
        point="A double has the same on each side. 3 and 3 is a double; 3 and 4 is not.", say="“Double or not a double? How do you know?”",
        student="“3 and 3 is a double. 3 and 4 is not a double.”",
        ell="Forced choice first: “Double: yes or no?”", tier2="Lay counters on each side and match them in pairs.",
        watch="Calling 3 and 4 a double. Response: “Match them in pairs. Is one left over? Then not a double.”"),
    _gd(intro="In this problem we find a partner with the same number.",
        steps=["Look at your card: 4.", "Find a card with 4.", "Say: “4 and 4 makes double 4.”", "Count both: 8."],
        tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 8, "parts": [4, 4]}],
        point="A double is 2 matching parts: your number and the same number.", say="“Find a partner with the same number as you. How do you know it matches?”",
        student="“4 and 4 makes double 4. Double 4 is 8.”",
        ell="Frame: “___ and ___ makes double ___.”", tier2="Give cards 1 to 3 only.",
        watch="Pairing 4 with 5. Response: “Count both. The same? A double needs the same number.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the ladybug with a double.",
        steps=["Count the spots on each wing.", "3 and 3: the same.", "3 and 4: different.", "Circle 3 and 3."],
        tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}, {"k": "counters", "n": 6, "color": "red"}],
        point="A double has the same on each side: 3 and 3.", ell="Frame: “This is a double. 3 and 3.”", tier2="Put a counter on each spot and pair them.",
        tell="“Count both wings. Are they the same?”",
        watch="Circling the one with more spots. Response: “More is not a double. Count each wing. Same or different?”"),
    _gd(intro="In this problem we say double 3.",
        steps=["Count this group: 3.", "Count that group: 3.", "Count all: 6.", "Circle 6."],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        point="Double 3 is 6: 3 and the same 3 again.", ell="Frame: “Double 3 is 6.”", tier2="Show 3 fingers on each hand and count all.",
        tell="“Count both groups.”",
        watch="Circling 4. Response: “Double 3 is 3 and 3. Show it on your hands. Count again.”"),
    _gd(intro="In this problem we find every double.",
        steps=["Count each side of a card.", "Same: circle it.", "Different: leave it.", "Do all 4 cards."],
        tools=[{"k": "counters", "n": 10, "color": "red"}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}],
        point="★★ A double has the same on both sides: 1 and 1, 5 and 5.", ell="Frame: “___ and ___ is a double.”", tier2="Cover one card at a time.",
        tell="“There is more than one double.”",
        watch="Circling 2 and 3. Response: “2 and 3: the same? No. So not a double.”"),
    _gd(intro="In this problem we find 2 cards that make a double.",
        steps=["Count the dots on each card.", "Find 2 cards that are the same.", "Circle both 5 cards.", "Say: “Double 5 is 10.”"],
        tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}],
        point="★★★ Find a matching pair: two cards the same make a double.", ell="Frame: “5 and 5 makes double 5.”", tier2="Give real number shapes to match.",
        tell="“Find 2 cards that are the same.”",
        watch="Circling 2 and 3 (next to each other). Response: “Count the dots. The same? Next to is not the same.”", reveals="Can find a double among other numbers. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we show double 4 and find a double card.",
        steps=["Show 4 on each hand.", "Say: “Double 4 is 8.”", "Count each side of the cards.", "Point to the double: 2 and 2."],
        tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}, {"k": "tenframe", "count": 8}],
        point="Show and name a double; say why it is or is not a double.",
        reveals="Shows 2 equal parts and names the double; says why 1 and 2 is not a double. Note who shows 4 and 5.",
        ell="Frame: “Double ___ is ___.”", tier2="Allow counters on each side of the cards.",
        watch="Showing 4 and 1 more. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([4, 5, 6]), w.full("cup", "full", when="last term"), _E[0], _E[1]])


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
        (None, None, _S(["Show the same fingers on your hand.", "Touch each one and count: 4."], ["Draw 4 lines.", "Tick each one as you count. Circle 4."],
                        "“The last number tells how many: 4.”", [{"k": "fingers", "n": 4}, {"k": "tenframe", "count": 4}])),
        (None, None, _S(["Put 2 counters and 2 more.", "Count all: 1, 2, 3, 4."], ["Draw 2 dots and 2 dots.", "Count all: 4."],
                        "“2 and 2 is double 2: 4.”", [_PW(2, 2), _DC(2, 2)])),
    ],
    "ido": [
        (None, None, _S(["Show 5 fingers on each hand.", "Hold them up together: the same.", "Count all: 10."], ["Fill the top row of a ten frame: 5. Fill the bottom row: 5.", "Full: 10."],
                        "“5 and 5 the same: double 5 is 10.”", [{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 10}])),
        (None, None, _S(["Put 4 counters in the top row, 4 under them.", "Count all: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                        "“4 and 4 the same: double 4 is 8.”", [_PW(4, 4), _DC(4, 4)])),
    ],
    "wedo": [
        (None, None, _S(["Put 3 cubes and 3 cubes side by side.", "Same? Yes. Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."],
                        "“3 and 3 the same: double 3 is 6.”", [_PW(3, 3), _DC(3, 3)])),
        (None, None, _S(["Put counters on each wing: 2 and 2.", "Same? Yes. Count all: 4."], ["Count the spots on each side.", "Same: double 2 is 4."],
                        "“Same on both sides: double 2 is 4.”", [_PW(2, 2), _DC(2, 2)])),
        (None, None, _S(["Put counters on each side: 3 and 3, then 3 and 4.", "Line them up. Is one left over?"], ["Draw lines to match the spots.", "1 left over: not the same."],
                        "“3 and 3 is a double. 3 and 4 has 1 left over: not a double.”", [_DC(3, 3), _DC(3, 4)])),
        (None, None, _S(["Hold up a 4 card.", "Find a friend with the same 4.", "Put 4 and 4 counters together: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                        "“4 and 4 makes double 4: 8.”", [{"k": "tenframe", "count": 8}, {"k": "numcards", "from": 1, "to": 5}])),
    ],
    "youdo": [
        (None, None, _S(["Put counters on each wing of 2 paper ladybugs: 3 and 3, 3 and 4.", "Which one has the same on both wings?"], ["Count each wing.", "Circle the ladybug with 3 and 3."],
                        "“Same on both wings: a double.”", [_DC(3, 3), _DC(3, 4)])),
        (None, None, _S(["Put 3 apples (or counters) and 3 more.", "Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6. Circle 6."],
                        "“Double 3 is 6.”", [_PW(3, 3), {"k": "tenframe", "count": 6}])),
        (None, None, _S(["Put counters on each domino side: 1 and 1, 2 and 3, 5 and 5, 4 and 2.", "Which have the same on both sides?"], ["Count each side.", "Circle 1 and 1 and 5 and 5."],
                        "“Same on both sides is a double.”", [_DC(1, 1), _DC(5, 5), _DC(2, 3)])),
        (None, None, _S(["Lay out the cards 2, 5, 3, 5.", "Find 2 cards that are the same: 5 and 5."], ["Point to each card.", "Circle the two 5s."],
                        "“5 and 5 the same: double 5 is 10.”", [{"k": "numcards", "from": 1, "to": 5}, _PW(5, 5)])),
    ],
    "exit": [
        (None, None, _S(["Show 4 fingers on each hand: 8.", "Put counters on each card: 2 and 2, 1 and 2."], ["Count each side of each card.", "Point to the card with 2 and 2."],
                        "“4 and 4 is double 4: 8. 2 and 2 is a double.”", [{"k": "fingers", "n": 8}, _DC(2, 2), _DC(1, 2)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Say the numbers: 4, 5, 6.", "Say the next number.", "It is 7."],
          point="The next number is 1 more: after 6 comes 7.", ell="Frame: “After 6 comes 7.”", tier2="Step along a floor number track.",
          watch="Saying 5. Response: “Count on from 6.”", tools=[{"k": "numbertrack", "from": 3, "to": 8, "marker": 6, "hide": [7]}],
          support=_S(["Walk on a floor number track: 4, 5, 6.", "Step 1 more and say it: 7."], ["Point to 4, 5, 6 on the track.", "Step 1 box along: 7."],
                     "“1 more than 6 is 7.”", [{"k": "numbertrack", "from": 3, "to": 8, "marker": 6, "hide": [7]}, {"k": "tenframe", "count": 6, "frames": 1}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at both cups.", "Find the one with water to the top.", "Circle it."],
          point="Full means it holds as much as it can: water to the top.", ell="Frame: “This cup is full.”", tier2="Pour water into a real cup until it is full.",
          watch="Circling the empty cup. Response: “Is there any water in it?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
          support=_S(["Pour water into a clear cup to the top.", "Put an empty cup next to it. Say full, empty."], ["Point to each cup.", "Circle the one with water to the top."],
                     "“Full means to the top.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
    _gd26(intro="In this box we find the longer ribbon.", steps=["Look at the ends: lined up on the left.", "Find the ribbon that goes further.", "Circle the pink one."],
          point="Line up the ends. The one that goes further is longer.", ell="Frame: “The pink ribbon is longer.” Stretch your arms for longer.", tier2="Lay 2 real ribbons side by side.",
          watch="Circling the shorter ribbon. Response: “Which one goes further?”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink", "len": 6, "color": "pink"}, {"name": "blue", "len": 3, "color": "blue"}]}],
          support=_S(["Lay 2 ribbons with the ends lined up.", "Run a finger along each one: which goes further?"], ["Point to the start of both ribbons.", "Point to the end that is further."],
                     "“Ends lined up: the one that goes further is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pink", "len": 6, "color": "pink"}, {"name": "blue", "len": 3, "color": "blue"}]}])),
    _gd26(intro="In this box we count 6 and 4.", steps=["Count the 6 strawberries.", "Count on the 4: 7, 8, 9, 10.", "Circle 10."],
          point="6 and 4 together make 10: we count on from 6.", ell="Frame: “6 and 4 make 10.”", tier2="Put counters on a ten frame: 6 and 4.",
          watch="Circling 6 or 4. Response: “Count them all together.”", tools=[{"k": "tenframe", "count": 10}],
          support=_S(["Put 6 red counters on a ten frame.", "Put 4 yellow counters in the gaps. Count all: 10."], ["Draw 6 dots and 4 dots.", "Count all: 10."],
                     "“6 and 4 fill the ten frame: 10.”", [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_D = lambda n: [b.TF(n, n), b.DC(2 * n, "domino", parts=[n, n]), b.ML(n, n)]
_DS = lambda n, k="counter": (b.ML(n, n, k, k), b.DC(2 * n, "domino", parts=[n, n]))
set_best(L, {
    "warm": [
        [b.NT(3, 8, marker=6, hide=[7]), b.FG(6), b.NC(4, 7, hide=[7])],
        [b.JUG(1, 0), b.POUR(["cup", "cup"], [1, 0], ask="full")],
        [b.UM(("pink", 6, "pink"), ("blue", 3, "blue")), b.ML(6, 3, mode="lengths"), b.CT(6, 3)],
        [b.TF(6, 4), b.PW(10, [6, 4]), b.MAT(10, [6, 4], start="parts")],
    ],
    "prereq": [
        [b.FG(4), b.CM(4, "finger", "line"), b.TF(4)],
        [b.DC(4, "domino", parts=[2, 2]), b.TF(2, 2), b.PW(4, [2, 2])],
    ],
    "ido": [[b.FG(10), b.TF(5, 5), b.PW(10, [5, 5])], _D(4)],
    "wedo": [[b.CT(3, 3), b.DC(6, "domino", parts=[3, 3]), b.ML(3, 3, "cube", "cube")], [b.DC(4, "domino", parts=[2, 2]), b.ML(2, 2, "spot", "spot"), b.PW(4, [2, 2])],
             [b.ML(3, 4, "spot", "spot"), b.DC(6, "domino", parts=[3, 3]), b.DC(7, "domino", parts=[3, 4])],
             [b.DC(4, "dice"), b.ML(4, 4, "dot", "dot"), b.TF(4, 4)]],
    "youdo": [[b.DC(6, "domino", parts=[3, 3]), b.DC(7, "domino", parts=[3, 4]), b.ML(3, 4, "spot", "spot")],
              [b.TF(3, 3), b.DC(6, "domino", parts=[3, 3]), b.PW(6, [3, 3])],
              [b.DC(2, "domino", parts=[1, 1]), b.DC(10, "domino", parts=[5, 5]), b.ML(2, 3, "dot", "dot")],
              [b.NC(2, 5, order="shuffle"), b.TF(5, 5), b.PW(10, [5, 5])]],
    "exit": [[b.FG(8), b.DC(4, "domino", parts=[2, 2]), b.DC(3, "domino", parts=[1, 2])]],
})
set_support_tools(L, {
    "warm": [(b.NT(3, 8, marker=6, hide=[7]), b.TF(6)), (b.POUR(["cup", "cup"], [1, 0], ask="full"), b.JUG(1, 0)), (b.UM(("pink", 6, "pink"), ("blue", 3, "blue")), b.ML(6, 3, mode="lengths")),
             (b.TF(6, 4), b.PW(10, [6, 4]))],
    "prereq": [(b.FG(4), b.TF(4)), (b.ML(2, 2, "counter", "counter"), b.DC(4, "domino", parts=[2, 2]))],
    "ido": [(b.FG(10), b.TF(5, 5)), (b.TF(4, 4), b.DC(8, "domino", parts=[4, 4]))],
    "wedo": [_DS(3, "cube"), _DS(2, "spot"), (b.ML(3, 4, "counter", "counter"), [b.DC(6, "domino", parts=[3, 3]), b.DC(7, "domino", parts=[3, 4])]), (b.ML(4, 4, "counter", "counter"), b.DC(8, "domino", parts=[4, 4]))],
    "youdo": [(b.ML(3, 4, "counter", "counter"), [b.DC(6, "domino", parts=[3, 3]), b.DC(7, "domino", parts=[3, 4])]), (b.TF(3, 3), b.PW(6, [3, 3])),
              (b.ML(5, 5, "counter", "counter"), [b.DC(2, "domino", parts=[1, 1]), b.DC(10, "domino", parts=[5, 5])]), (b.NC(2, 5), b.PW(10, [5, 5]))],
    "exit": [(b.FG(8), [b.DC(4, "domino", parts=[2, 2]), b.DC(3, "domino", parts=[1, 2])])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 3, 'to': 8, 'marker': 6, 'hide': [7]}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the full cup (on the left)', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='point', prompt='Point to the longer ribbon.', correct_when='Points to the pink one', tool={'k': 'unitmeasure', 'items': [{'name': 'pink', 'len': 6, 'color': 'pink'}, {'name': 'blue', 'len': 3, 'color': 'blue'}]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many fingers.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'fingers', 'n': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
    ],
    "ido": [
        dict(mode='build', prompt='Show double 5.', correct_when='Builds it: “I have found double 5. Double 5 is 10.”', tool={'k': 'fingers', 'n': 10}),
        dict(mode='build', prompt='Show double 4.', correct_when='Builds it: “I have found double 4. Double 4 is 8.”', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show double 3.', correct_when='Builds it: “I have found double 3. Double 3 is 6.”', tool={'k': 'cube', 'towers': [3, 3]}),
        dict(mode='point', prompt='Point to a double.', correct_when='Points to 2 spots and 2 spots. “Double 2 is 4.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
        dict(mode='say', prompt='Tell me: double or not?', frame='It is ___.', correct_when='Says it (or points while the adult says it): 3 and 3 is a double. 3 and 4 is not a double (the sides are different).', tool={'k': 'matchline', 'a': 3, 'b': 4, 'kind_a': 'spot', 'kind_b': 'spot'}),
        dict(mode='point', prompt='Point to a partner with the same number shape.', correct_when='Points to the 4 card. “4 and 4 makes double 4. Double 4 is 8.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the double.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the ladybug with 3 and 3 (on the left)', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
        dict(mode='point', prompt='Point to every double.', correct_when='Points to 1 and 1, and 5 and 5', tool={'k': 'dotcards', 'n': 2, 'layout': 'domino', 'parts': [1, 1]}),
        dict(mode='point', prompt='Point to 2 cards that make a double.', correct_when='Points to the two 5 cards: double 5 is 10', tool={'k': 'numcards', 'from': 2, 'to': 5, 'order': 'shuffle'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 and 4: “Double 4 is 8.” 2 and 2 is a double (on the right); 1 and 2 ...', tool={'k': 'fingers', 'n': 8}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
from defs._pk_b4 import qbox  # noqa: E402
_SAME = "Reteach the prerequisite: the same on each side: put counters in 2 lines and match them one to one. None left over: the same."
_CNT = "Reteach the prerequisite: count all to 10: touch each one once and say one number. The last number is how many."
_TAP = lambda n, ch, kind: dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=ch, answer=2 * n,
                                correct_when=f'Points to or taps {2 * n}: double {n} is {2 * n}', tool={'k': 'matchline', 'a': n, 'b': n, 'kind_a': kind, 'kind_b': kind})
# a partly worked We Do 1 (the I Do 1 type, double on two hands): the first hand shows 2; children show 2 on the other hand and count all
add_problem(L, "wedo", dict(prompt="Show double 2. Double 2 is ___.", svg=side(hand(2, 170), qbox(130), gap=60),
                            a="2 and 2: 4. “I have found double 2. Double 2 is 4.”",
                            notes="Partly worked: the first hand already shows 2. Children show 2 on the other hand, count both hands: 4, and say “Double 2 is 4.”"),
            dict(intro="In this problem we finish the last step.", point="One hand shows 2. The same on the other hand: 2. 2 and 2 is 4.",
                 steps=["Point to the hand: 2 fingers.", "Children show 2 on the other hand.", "Count both hands: 4.", "Say: “Double 2 is 4.”"],
                 say="“This hand shows 2. Show the same on the other hand. Count all.”", student="“I have found double 2. Double 2 is 4.”",
                 ell="Two hands up the same: “double”.", tier2="Hold the child's hand and fold down the fingers together.",
                 watch="Showing 3 on the other hand. Response: “The same as this hand: 2. Match finger to finger.”", stuck=_SAME, tools=[{"k": "fingers", "n": 4}]),
            dict(concrete=["Show 2 fingers on one hand.", "Show 2 on the other hand. Touch finger to finger: the same.", "Count all: 4."],
                 visual=["Draw 2 dots and 2 dots.", "Count all: 4."], say="“2 and 2: double 2 is 4.”", tools=[{"k": "fingers", "n": 4}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}]),
            best=[b.FG(4), b.ML(2, 2, "finger", "finger"), b.PW(4, [2, 2])], tools=(b.FG(4), b.PW(4, [2, 2])),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show double 2 on your fingers.', choices=[3, 4, 5], answer=4,
                          correct_when='Shows 4 (2 on each hand, or the 4 card): double 2 is 4', tool={'k': 'fingers', 'n': 4}), at=0)


def _find(n, ch, kind, pic):
    return (dict(stars=1, prompt=f"Find double {n}. Circle the number.", svg=stack(pic, numcards(ch, w=60, h=72, fs=46), gap=20), a=str(2 * n)),
            dict(intro=f"In this problem we find double {n}.", steps=[f"Count each side: {n} and {n}.", f"Count all: {2 * n}.", f"Circle {2 * n}."],
                 point=f"★ Double {n} is {2 * n}: {n} and the same {n} again.", tell="“Count all.”", ell=f"Frame: “Double {n} is {2 * n}.”",
                 tier2=f"Put a counter on each {kind}.", watch=f"Circling {ch[0]}. Response: “Count all again, one touch each.”",
                 stuck=_CNT, tools=[{"k": "partwhole", "whole": 2 * n, "parts": [n, n]}]),
            dict(concrete=[f"Show {n} counters and {n} counters.", f"Count all: {2 * n}."], visual=[f"Draw {n} dots and {n} dots.", f"Count all: {2 * n}. Circle {2 * n}."],
                 say=f"“Double {n} is {2 * n}.”", tools=[b.TF(n, n), b.PW(2 * n, [n, n])]))


# 3 ★ of one type in a row (find double ___, circle the number): double 3 (apples), and new double 4 (two hands) and double 5 (strawberries)
move(L, "youdo", 1, 0)          # "Find double 3" comes first; "Circle the double" (ladybugs) follows the 3 ★
add_problem(L, "youdo", *_find(4, [7, 8, 9], "finger", hands(4, 4, s=120, gap=20)), best=[b.FG(8), *_D(4)[:2]], tools=(b.FG(8), b.PW(8, [4, 4])),
            nopencil=_TAP(4, [7, 8, 9], 'finger'), at=1)
add_problem(L, "youdo", *_find(5, [8, 9, 10], "strawberry", stack(F(rows_of([5], "strawberry", s=48, gap=8)), F(rows_of([5], "strawberry", s=48, gap=8)), gap=12)),
            best=_D(5), tools=_DS(5, "strawberry"), nopencil=_TAP(5, [8, 9, 10], 'strawberry'), at=2)
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count to 5: touch each finger once and say one number."), (None, None)],
    "ido": [(None, _CNT), (None, _CNT)],
    "wedo": [(None, None), (None, _CNT), (None, _SAME), (None, _SAME), (None, _SAME)],
    "youdo": [(None, _CNT), (None, None), (None, None), (None, _SAME), (None, _SAME), (None, _SAME)],
    "exit": [("“Show double 4 on your fingers. Then point to the double card.”", _SAME)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Find double ___" problems
