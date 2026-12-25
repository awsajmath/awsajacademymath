"""PK4 · Explore even and odd (Spring Block 5, Step 13).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 13: the teaching slides (aliens with 3 eyes, 5 teeth and 7
spots, and with 2 eyes, 4 arms and 6 hairs, each shown on a ten frame filled 2 by 2: "___ is an odd / even number"),
the step page (notes and guidance, key questions, sentence stems, adult-led activities: One Odd Day and odd and even
pictures, pair-wise patterns on ten frames sorted into 2 equal or unequal groups, number shapes in a feely bag, cubes)
and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, choose, line_of
from defs._pk_b6 import alien, vframe, pairs, hands, numcards, rows_of
from defs._pk_b9a import eo_card


def _eo():
    """the even / odd word cards, small, side by side: one choice to circle for each group."""
    return side(eo_card("even", w=120, h=90, fs=32), eo_card("odd", w=120, h=90, fs=32), gap=24)

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=12)
BLUE, GREEN = "#4f7fd8", "#3fb24a"


def show(a, n):
    """an alien beside a stood-up ten frame filled 2 by 2."""
    return side(a, vframe(n, s=50), gap=50)


L = dict(
    id="PK_Explore_even_and_odd", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "cube", "numbertrack"],
    grade="PK4",
    title="Explore even and odd",
    ican="I can say if a number is odd or even.",
    ccss="",
    wrm="WRM Reception · Spring Block 5 · Step 13",
    warm_domains=["Shape", "Number"],
    prereq=[
        dict(q=f'Count the cars.{V(rows_of([4, 4], "car", s=58, gap=14))}', a="8", slide="Count the cars."),
        dict(q=f'Circle the box with 2 groups the same.{V(stack(F(side(rows_of([3], "apple", s=50, gap=10), rows_of([3], "apple", s=50, gap=10), gap=40)), F(side(rows_of([3], "apple", s=50, gap=10), rows_of([2], "apple", s=50, gap=10), gap=40)), gap=18))}',
             a="the first box (3 and 3)", slide="Circle the box with 2 groups the same."),
    ],
    intro=dict(
        vocab=[("even", "everyone has a partner"), ("odd", "one is left over"), ("partner", "a pair of 2")],
        svg=side(F(pairs(6, s=46)), F(pairs(5, s=46)), gap=50),
        rule="Even: everyone has a partner. Odd: one is left over.",
        stem="___ is odd / even because ___.",
    ),
    ido=[
        dict(prompt="Count the eyes. Find: odd or even.", svg=show(alien(eyes=3, s=220, col=BLUE), 3),
             a="3 eyes. One is left over: “3 is odd.”",
             notes="Count the eyes: 3. Put 3 counters in the stood-up ten frame, 2 by 2. ASK: 'Does everyone have a partner?' "
                   "Point to the counter on its own: 'One is left over. 3 is an odd number.'"),
        dict(prompt="Count the eyes. Find: odd or even.", svg=show(alien(eyes=2, s=220, col=GREEN), 2),
             a="2 eyes. Everyone has a partner: “2 is even.”",
             notes="Count the eyes: 2. Put 2 counters side by side. SAY: 'Everyone has a partner. None left over. 2 is an even number.' "
                   "Children show 2 fingers, one on each hand, and touch them together: partners."),
    ],
    wedo=[
        dict(prompt="Count the teeth. Find: odd or even.", svg=show(alien(eyes=3, teeth=5, s=220, col=BLUE), 5),
             a="5 teeth. One is left over: “5 is odd.”",
             notes="A child counts the teeth: 5. Children fill the ten frame 2 by 2 with you. ASK: 'Is anyone left over?' (yes, 1) "
                   "All say: '5 is odd because one is left over.'"),
        dict(prompt="Count the arms. Find: odd or even.", svg=show(alien(eyes=2, arms=4, s=200, col=GREEN), 4),
             a="4 arms. Everyone has a partner: “4 is even.”",
             notes="Count the arms: 4. Fill the frame 2 by 2: 2 rows, full. ASK: 'Does everyone have a partner?' (yes) "
                   "All say: '4 is even because everyone has a partner.'"),
        dict(prompt="Count the hairs. Find: odd or even.", svg=show(alien(eyes=2, hairs=6, s=220, col=GREEN), 6),
             a="6 hairs. Everyone has a partner: “6 is even.”",
             notes="Count the hairs: 6. Fill 2 by 2: 3 full rows. ASK: 'Is anyone left over?' (no) "
                   "Children pair up 6 cubes on the table to check: even."),
        dict(prompt="Count the spots. Find: odd or even.", svg=show(alien(eyes=3, spots=7, s=220, col=BLUE), 7),
             a="7 spots. One is left over: “7 is odd.”",
             notes="Count the spots: 7. Fill 2 by 2. ASK: 'Is 7 big, so it is even?' (No: we pair them to check.) One is left over: 7 is odd. "
                   "Then the feely bag: a child takes a number shape and pairs up cubes to say odd or even."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the apple with no partner.", svg=F(pairs(7, "apple", s=70, gap=18)),
             a="the apple on its own (top right): 7 is odd"),
        dict(stars=1, prompt="Circle the group where everyone has a partner.", svg=stack(F(pairs(6, s=56)), F(pairs(3, s=56)), gap=30),
             a="the group of 6 (at the top): 6 is even"),
        dict(stars=2, prompt="Circle the alien with an even number of eyes.", svg=side(alien(eyes=3, s=150, col=BLUE), alien(eyes=4, s=150, col=GREEN), gap=20),
             a="the green alien (4 eyes)"),
        dict(stars=3, multistep=False, prompt="1. Draw 5 spots. 2. Circle pairs. 3. Explain: odd or even.", svg=alien(eyes=2, s=200, col="#f2c94c", write=True),
             a="5 spots: 2 pairs and one left over, so 5 is odd"),
    ],
    exit=[
        dict(wide=True, prompt="Pair each group. Circle odd or even for each group.",
             svg=side(stack(F(line_of("counter", 4, s=50, gap=14)), _eo(), gap=18), stack(F(line_of("counter", 5, s=50, gap=14, col="#2f8fd8")), _eo(), gap=18), gap=50), work="",
             a="4 is even (everyone has a partner); 5 is odd (one left over)"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>square</b> shape.{V(choose(["triangle", "cube", "circle"], s=70, write=False))}', a="the square",
         slide="Circle the square.", strand="Shape", when="last term", calc=False),
    dict(q=f'Find double 4. Circle the number.{V(side(hands(4, 4, s=100, gap=12), numcards([5, 8, 9], w=58, h=70, fs=44), gap=30))}', a="8",
         slide="Double 4 is ___.", strand="Number: doubles", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find odd and even."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B5 Step 13), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 13 · Explore even and odd"
L["guide_url"] = "https://drive.google.com/file/d/1VU_Z57_M5keOtV0akwItpfkYAHS6J3CM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number is even when everything pairs up, and odd when one is left over. Children say: “Everyone has a partner, so it is even.” “One is left over, so it is odd.”</p>
<div class="dnm"><b>Do not miss:</b> pair them up to check. Do not guess by size.</div>
<h4>Key model</h4><p>A ten frame stood up and filled 2 by 2 (pairs); cubes put into pairs.</p>
<h4>Avoid</h4><p>Rules like “even numbers end in 0, 2, 4”; writing digits; number sentences.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the square), box 2 is harder (double 4). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 8 cars.</li><li>Find 2 equal groups (3 and 3).</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot match 2 groups one to one, practice matching objects 2 by 2 before odd and even.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>even</b> = everyone has a partner, none left over</li><li><b>odd</b> = one is left over</li><li><b>partner</b> = a pair of 2 (2 children hold hands)</li></ul>
<h4>Teacher words</h4><ul><li>“Let's pair them up, 2 by 2.”</li><li>“Is anyone left over? Does everyone have a partner?”</li><li>“Is the number odd or even? How do you know?”</li></ul>
<h4>Resources</h4><p>Ten frames (stood up), counters, cubes, number shapes 1 to 10 in a feely bag, the book One Odd Day, paper for odd and even pictures.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count the eyes: 3. Fill 2 by 2: one left over, odd.</li><li>2 eyes: everyone has a partner, even.</li></ol>
<h4>Watch for</h4><ul><li><b>Does not pair to check:</b> model 2 by 2 on the ten frame every time.</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Teeth (5), arms (4), hairs (6), spots (7): count, fill 2 by 2, say odd or even; then the feely bag with number shapes.</p>
<h4>Watch for</h4><ul><li><b>“Big numbers are even”:</b> “Let's pair them. Is anyone left over?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Cubes on the tables for pairing. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: pair, ask “anyone left over?”, say odd or even. Use small sets (2, then 3). Leave the ★★★ drawing until pairing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, cubes or ten frame)</h4><ul><li>“Pair up 4 counters. Odd or even?” (even: everyone has a partner)</li><li>“Pair up 5. Odd or even?” (odd: one is left over)</li></ul>
<h4>Show call</h4><p>Show a set of 5 and a set of 6 cubes. “Pair them up. Which is odd? Which is even? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“Everyone has a partner, so it is even.” “One is left over, so it is odd.” “___ is odd / even because ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 13 slides (odd and even aliens) and adult-led ideas (One Odd Day pictures, pair-wise ten frames, the feely bag, cubes), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: shapes (last term) and doubles (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: trace the square's 4 sides; show 4 fingers on each hand.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the cars.",
        steps=["Touch each car once.", "Say one number for each car.", "Say the last number: 8."],
        tools=[{"k": "counters", "n": 8, "color": "red", "rows": 4}, {"k": "tenframe", "count": 8}],
        point="Count to 10: touch each car once, row by row. The last number is how many.", say="“Touch and count these. How do you know you got them all?”", ell="Frame: “There are 8 cars.”",
        tier2="Move a counter onto each car as you count.",
        watch="Missing a car in the second row. Response: “Touch each one. Go along the row, then the next row.”"),
    _gd(intro="In this problem we find 2 groups that are the same.",
        steps=["Count each group in a box.", "3 and 3: the same.", "3 and 2: not the same.", "Circle 3 and 3."],
        tools=[{"k": "counters", "n": 6, "color": "red"}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        point="Groups are the same when we can match them up with none left over.", say="“Are these 2 groups the same? How do you know?”", ell="Forced choice: “Same or different?”",
        tier2="Match the apples 2 by 2 with a finger.",
        watch="Circling the box with more. Response: “Match them up. Is one left over? Then they are not the same.”",
        stuck="Gate: if a child cannot match 2 groups, practice matching objects 2 by 2 first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: even, odd, partner.", point="Even: everyone has a partner. Odd: one is left over.",
                       ell="Pre-teach 3 words: even (2 children hold hands), odd (one child alone), partner (a pair of 2).",
                       student="“Everyone has a partner, so it is even.” “One is left over, so it is odd.” Rehearse: choral, partner, on your own.",
                       tier2="Pre-pair counters into 2s for the child; keep the ten frame stood up.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the alien's eyes and pair them up.",
        steps=["Count the eyes: 3.", "Put 3 counters 2 by 2.", "Is one left over? Yes.", "Say: “3 is odd.”"],
        tools=[{"k": "tenframe", "count": 3}, {"k": "counters", "n": 3, "color": "red", "rows": 2}],
        point="Odd: when we pair them, one is left over with no partner. 3 eyes: a pair and 1 more.", say="“Does everyone have a partner? So is it odd or even?”", student="“3 is odd because one is left over.”",
        ell="Point to the lone counter: “left over”.", tier2="Pair 3 real cubes.",
        watch="Calling 3 even. Response: “Pair them. Is one alone? Then it is odd.”"),
    _gd(intro="In this problem we count 2 eyes and pair them up.",
        steps=["Count the eyes: 2.", "Put 2 counters side by side.", "Is one left over? No.", "Say: “2 is even.”"],
        tools=[{"k": "tenframe", "count": 2}, {"k": "counters", "n": 2, "color": "red", "rows": 2}],
        point="Even: everyone has a partner, none left over. 2 eyes make 1 pair.", say="“Everyone has a partner. None left over. So it is ...?”", student="“2 is even because everyone has a partner.”",
        ell="Two children hold hands: partners.", tier2="Touch 2 fingers together.",
        watch="Mixing up the words. Response: “Pair them. Partners for all: even. One alone: odd.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count the teeth and pair them up.",
        steps=["Count the teeth: 5.", "Fill the frame 2 by 2.", "Is one left over? Yes.", "Say: “5 is odd.”"],
        tools=[{"k": "tenframe", "count": 5}, {"k": "counters", "n": 5, "color": "red", "rows": 2}],
        point="5 is odd: 2 pairs and one left over.", say="“Is anyone left over? So is 5 odd or even?”", student="“5 is odd because one is left over.”",
        ell="Frame: “___ is odd because ___.”", tier2="Pair 5 cubes on the table.",
        watch="Counting the pairs (2) not the teeth. Response: “Point to each tooth. How many teeth? Then pair them.”"),
    _gd(intro="In this problem we count the arms and pair them up.",
        steps=["Count the arms: 4.", "Fill the frame 2 by 2.", "Is one left over? No.", "Say: “4 is even.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "counters", "n": 4, "color": "red", "rows": 2}],
        point="4 is even: 2 pairs, everyone has a partner.", say="“Does everyone have a partner? How do you know?”", student="“4 is even because everyone has a partner.”",
        ell="Choral, then partner: say the stem.", tier2="Match arm to arm with your hands.",
        watch="Saying odd because there are 2 rows. Response: “Look for one on its own. Is there one? No: even.”"),
    _gd(intro="In this problem we count the hairs and pair them up.",
        steps=["Count the hairs: 6.", "Fill the frame 2 by 2.", "Is one left over? No.", "Say: “6 is even.”"],
        tools=[{"k": "tenframe", "count": 6}, {"k": "counters", "n": 6, "color": "red", "rows": 2}],
        point="6 is even: pair them 2 by 2 and none is left over.", say="“Pair them up, 2 by 2. Is one left over? So is 6 odd or even?”", student="“6 is even because everyone has a partner.”",
        ell="Frame: “___ is even because ___.”", tier2="Pair 6 cubes on the table.",
        watch="Miscounting the hairs. Response: “Touch each one once.”"),
    _gd(intro="In this problem we count the spots and pair them up.",
        steps=["Count the spots: 7.", "Fill the frame 2 by 2.", "Is one left over? Yes.", "Say: “7 is odd.”"],
        tools=[{"k": "tenframe", "count": 7}, {"k": "counters", "n": 7, "color": "red", "rows": 2}],
        point="Do not guess by size: pair to check. 7 is odd.", say="“Is 7 big, so it is even? Let's check.”", student="“7 is odd because one is left over.”",
        ell="Forced choice first: “Anyone left over: yes or no?”", tier2="Pair 7 cubes, then point to the one left.",
        watch="Guessing by size. Response: “Let's pair them. Is anyone left over?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the apple with no partner.",
        steps=["Look at the pairs: top and bottom.", "Find the apple on its own.", "Circle it.", "Say: “7 is odd.”"],
        tools=[{"k": "counters", "n": 7, "color": "red", "rows": 2}, {"k": "tenframe", "count": 7}],
        point="Odd: one apple is left over with no partner.", ell="Frame: “This one is left over.”", tier2="Put cubes on the apples and pair them.",
        tell="“Look for the one on its own.”",
        watch="Circling a pair. Response: “Does this one have a partner? Find the one with no partner.”"),
    _gd(intro="In this problem we find where everyone has a partner.",
        steps=["Look at each group.", "Check each one has a partner.", "One left over: odd.", "Circle the even group: 6."],
        tools=[{"k": "counters", "n": 6, "color": "red", "rows": 2}, {"k": "tenframe", "count": 6}],
        point="Even: everyone has a partner, so none is left over.", ell="Frame: “Everyone has a partner, so it is even.”", tier2="Cover one group at a time.",
        tell="“Look for one left over.”",
        watch="Circling the group of 3. Response: “Is one left over in this group? Then it is odd.”"),
    _gd(intro="In this problem we find the alien with even eyes.",
        steps=["Count each alien's eyes.", "Pair them up with a finger.", "3: one left over, odd.", "4: partners, even. Circle it."],
        tools=[{"k": "tenframe", "count": 4}, {"k": "counters", "n": 4, "color": "red", "rows": 2}],
        point="★★ Count, pair, decide: 4 eyes make 2 pairs, so 4 is even.", ell="Frame: “4 is even because ___.”", tier2="Put counters on the eyes and pair them.",
        tell="“Even means everyone has a partner.”",
        watch="Circling the alien with 3 eyes. Response: “Pair them. Is one left over? Then it is odd.”"),
    _gd(intro="In this problem we draw 5 spots and pair them up.",
        steps=["Draw 5 spots.", "Join 2 spots with a line.", "Join 2 more.", "One is left over: odd."],
        tools=[{"k": "counters", "n": 5, "color": "red", "rows": 2}, {"k": "tenframe", "count": 5}],
        point="★★★ Draw 5 and pair them: 2 pairs and one left over, so 5 is odd.", ell="Frame: “5 is odd because one is left over.”",
        tier2="Pair 5 cubes first, then draw.", tell="“Draw 5 spots. Then join them 2 by 2.”",
        watch="Drawing 6 spots. Response: “Count your spots. Stop at 5.”", reveals="Explains odd with a drawing. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we pair up 4 counters and 5 counters.",
        steps=["Pair up the 4 counters.", "Everyone has a partner: even.", "Pair up the 5 counters.", "One is left over: odd."],
        tools=[{"k": "counters", "n": 4, "color": "red", "rows": 2}, {"k": "counters", "n": 5, "color": "yellow", "rows": 2}],
        point="Pair to check, then say odd or even and why.",
        reveals="Pairs the counters and names even (4) and odd (5) with a reason. Note who guesses without pairing.",
        ell="Frame: “___ is odd / even because ___.”", tier2="Allow real cubes to pair.",
        watch="Guessing without pairing. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[0], w.count("star", 9, [8, 9, 10], when="last month"), _E[1]])

# ---- qw7 b15 (26 Nov additions): pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sup26(L, cards):
    """cards: {section: [support or (tools, support), ...]}; puts tools first in a note that has none and adds the
    support card at the end of each problem's note."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            tools, sup = c if isinstance(c, tuple) else (None, c)
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


_P = lambda n, kind="cube": [{"k": "tenframe", "count": n}, {"k": "objects", "kind": kind, "n": n}]
_odd = lambda n, what: _S([f"Count out {n} cubes, one for each {what}.", "Make pairs: put 2 cubes side by side.", "1 cube has no partner: odd."],
                          [f"Draw {n} dots in pairs, 2 by 2.", "Ring the dot with no partner."],
                          f"“One is left over, so {n} is odd.”", _P(n))
_even = lambda n, what: _S([f"Count out {n} cubes, one for each {what}.", "Make pairs: put 2 cubes side by side.", "Every cube has a partner: even."],
                           [f"Draw {n} dots in pairs, 2 by 2.", "Join each pair with a line. None left alone."],
                           f"“Everyone has a partner, so {n} is even.”", _P(n))
_sup26(L, {
    "prereq": [
        _S(["Put a cube on each car.", "Move each cube off as you count: 1 to 8."], ["Check off each car as you count.", "Say the last number: 8."],
           "“The last number tells how many: 8.”", [{"k": "counters", "n": 8, "color": "red", "rows": 4}, {"k": "objects", "kind": "car", "n": 8}]),
        _S(["Make 2 rows of 3 apples and 2 rows of 3 and 2.", "Match them one to one.", "3 and 3: every apple has a match."], ["Draw a line from each apple to one in the other group.", "Circle the box where none is left alone."],
           "“3 and 3 match, so the groups are the same.”", [{"k": "partwhole", "whole": 6, "parts": [3, 3]}, {"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}, {"kind": "apple", "n": 3, "color": "green"}]}]),
    ],
    "ido": [_odd(3, "eye"), _even(2, "eye")],
    "wedo": [_odd(5, "tooth"), _even(4, "arm"), _even(6, "hair"), _odd(7, "spot")],
    "youdo": [
        _S(["Put 7 apples (or cubes) in pairs.", "Find the one with no partner."], ["Join the apples 2 by 2 with lines.", "Circle the one with no line."],
           "“This apple has no partner, so 7 is odd.”", _P(7, "apple")),
        _S(["Make 6 cubes into pairs, then 3 cubes into pairs.", "Which group has none left alone? The 6."], ["Join each group 2 by 2.", "Circle the group with no one left alone."],
           "“6: everyone has a partner. 6 is even.”", [{"k": "tenframe", "count": 6}, {"k": "tenframe", "count": 3}]),
        _S(["Put a cube on each eye of each alien: 3 and 4.", "Pair the cubes.", "4 pairs up with none left: even."], ["Join each alien's eyes 2 by 2.", "Circle the alien with no eye left alone."],
           "“4 eyes, everyone has a partner: 4 is even.”", [{"k": "tenframe", "count": 3}, {"k": "tenframe", "count": 4}]),
        _S(["Count out 5 cubes.", "Make pairs: 2 pairs.", "1 cube is left over: odd."], ["Draw 5 spots.", "Ring 2 spots, then 2 more.", "1 spot is left alone."],
           "“2 pairs and 1 left over: 5 is odd.”", _P(5)),
    ],
    "exit": [
        _S(["Put 4 counters in pairs: none left over, even.", "Put 5 counters in pairs: 1 left over, odd."], ["Join the counters 2 by 2.", "Ring the one with no partner."],
           "“Pair them to check. Do not guess.”", [{"k": "tenframe", "count": 4}, {"k": "tenframe", "count": 5}]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 6."],
          point="The last number we say tells how many. 6 dots: 2 rows of 3.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 6}],
          support=_S(["Put a counter on each of the 6 dots.", "Move each one off as you count."], ["Draw the 6 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 6.”", [{"k": "dotcards", "n": 6}, {"k": "counters", "n": 6, "color": "red", "rows": 3}])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Count the sides of each one.", "Circle the square: 4 sides the same."],
          point="A square has 4 straight sides, all the same length.", ell="Frame: “This is a square.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
          support=_S(["Hold a triangle, a square and a circle block.", "Run a finger along each side and count."], ["Draw a square.", "Number its 4 sides."],
                     "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["sides"]}])),
    _gd26(intro="In this box we count the stars and circle the number.", steps=["Touch each star.", "Say one number for each star.", "The last number is 9. Circle 9."],
          point="Touch each star once. The last number tells how many: 9.", ell="Frame: “There are 9 stars.”", tier2="Cross out each star as you count it.",
          watch="Missing a star and circling 8. Response: “Touch each star once. Count again.”", tools=[{"k": "objects", "kind": "star", "n": 9}, {"k": "numcards", "from": 8, "to": 10}],
          support=_S(["Put a counter on each star.", "Move the counters into a ten frame as you count: 9."], ["Check off each star as you count.", "Find the card 9."],
                     "“9 stars: one empty box on the ten frame.”", [{"k": "tenframe", "count": 9}, {"k": "numcards", "from": 8, "to": 10}])),
    _gd26(intro="In this box we find double 4.", steps=["Count the fingers on one hand: 4.", "Count on with the other hand: 5, 6, 7, 8.", "Circle 8."],
          point="Double 4 means 4 and 4 more: 8.", ell="Frame: “Double 4 is 8.”", tier2="Show 4 fingers on each hand and count them all.",
          watch="Circling 5 (4 and 1 more). Response: “Double means the same again: 4 and 4.”", tools=[{"k": "fingers", "n": 8}, {"k": "numcards", "from": 5, "to": 9}],
          support=_S(["Make 2 towers of 4 cubes.", "Put them side by side: the same.", "Count all the cubes: 8."], ["Draw 4 dots and 4 dots.", "Count all the dots: 8."],
                     "“4 and the same again, 4, makes 8.”", [{"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}, {"k": "fingers", "n": 8}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_PR = lambda n, k="cube": [b.SH(n, 2, k, pairs=True), b.CN(n, rows=2, color="red"), b.TF(n)]
_PS = lambda n, k="cube": (b.SH(n, 2, k, pairs=True), b.CN(n, rows=2, color="red"))
set_best(L, {
    "warm": [
        [b.DI(6), b.DC(6, "dice"), b.CM(6, "dot", "array")],
        [b.S2("triangle", "square", "circle", show=["sides"], hide=True), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
        [b.CM(9, "star", "scatter"), b.TF(9), b.NC(8, 10)],
        [b.CT(4, 4), b.DC(8, "domino", parts=[4, 4]), b.FG(8)],
    ],
    "prereq": [
        [b.CM(8, "car", "array"), b.CN(8, rows=4, color="red"), b.TF(8)],
        [b.ML(3, 3, "apple", "apple"), b.ML(3, 2, "apple", "apple"), b.PW(6, [3, 3])],
    ],
    "ido": [_PR(3), _PR(2)],
    "wedo": [_PR(5), _PR(4), _PR(6), _PR(7)],
    "youdo": [_PR(7, "apple"), [b.SH(6, 2, "cube", pairs=True), b.SH(3, 2, "cube", pairs=True), b.CN(6, rows=2, color="red")],
              [b.SH(3, 2, "cube", pairs=True), b.SH(4, 2, "cube", pairs=True), b.CN(4, rows=2, color="red")], _PR(5)],
    "exit": [[b.SH(4, 2, "counter", pairs=True), b.SH(5, 2, "counter", pairs=True), b.CN(5, rows=2, color="yellow")]],
})
set_support_tools(L, {
    "warm": [(b.CN(6, rows=3, color="red"), b.DC(6)), (b.PB(["square", "triangle"]), b.S2("triangle", "square", "circle", show=["sides"])), (b.CM(9, "star", "scatter"), b.TF(9)),
             (b.CT(4, 4), b.DC(8, "domino", parts=[4, 4]))],
    "prereq": [(b.CM(8, "car", "array"), b.CN(8, rows=4, color="red")), (b.ML(3, 3, "apple", "apple"), b.PW(6, [3, 3]))],
    "ido": [_PS(3), _PS(2)],
    "wedo": [_PS(5), _PS(4), _PS(6), _PS(7)],
    "youdo": [_PS(7, "apple"), ([b.SH(6, 2, "cube", pairs=True), b.SH(3, 2, "cube", pairs=True)], [b.CN(6, rows=2, color="red"), b.CN(3, rows=2, color="red")]),
              ([b.SH(3, 2, "cube", pairs=True), b.SH(4, 2, "cube", pairs=True)], [b.CN(3, rows=2, color="red"), b.CN(4, rows=2, color="red")]), _PS(5)],
    "exit": [([b.SH(4, 2, "counter", pairs=True), b.SH(5, 2, "counter", pairs=True)], [b.CN(4, rows=2, color="red"), b.CN(5, rows=2, color="yellow")])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dice', 'n': 1, 'value': 6}),
        dict(mode='point', prompt='Point to the square.', correct_when='Points to the square', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many stars.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'countmat', 'n': 9, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'cube', 'towers': [4, 4]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cars on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'car', 'layout': 'array'}),
        dict(mode='point', prompt='Point to the box with 2 groups the same.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the first box (3 and 3)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'apple', 'kind_b': 'apple'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 3 eyes. One is left over: “3 is odd.”', tool={'k': 'sharemat', 'n': 3, 'groups': 2, 'kind': 'cube', 'pairs': True}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 2 eyes. Everyone has a partner: “2 is even.”', tool={'k': 'sharemat', 'n': 2, 'groups': 2, 'kind': 'cube', 'pairs': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 5 teeth. One is left over: “5 is odd.”', tool={'k': 'sharemat', 'n': 5, 'groups': 2, 'kind': 'cube', 'pairs': True}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 4 arms. Everyone has a partner: “4 is even.”', tool={'k': 'sharemat', 'n': 4, 'groups': 2, 'kind': 'cube', 'pairs': True}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 6 hairs. Everyone has a partner: “6 is even.”', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'cube', 'pairs': True}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 7 spots. One is left over: “7 is odd.”', tool={'k': 'sharemat', 'n': 7, 'groups': 2, 'kind': 'cube', 'pairs': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the apple with no partner.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the apple on its own (top right): 7 is odd', tool={'k': 'sharemat', 'n': 7, 'groups': 2, 'kind': 'apple', 'pairs': True}),
        dict(mode='point', prompt='Point to the group where everyone has a partner.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the group of 6 (at the top): 6 is even', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'cube', 'pairs': True}),
        dict(mode='point', prompt='Point to the alien with an even number of eyes.', correct_when='Points to the green alien (4 eyes)', tool={'k': 'sharemat', 'n': 3, 'groups': 2, 'kind': 'cube', 'pairs': True}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 5 spots: 2 pairs and one left over, so 5 is odd', tool={'k': 'sharemat', 'n': 5, 'groups': 2, 'kind': 'cube', 'pairs': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show odd or even for each group.', steps=[{'prompt': 'The red group: odd or even?', 'choices': ['odd', 'even'], 'answer': 'even', 'card': 'word'}, {'prompt': 'The blue group: odd or even?', 'choices': ['odd', 'even'], 'answer': 'odd', 'card': 'word'}], correct_when='Shows even for the red group (4: everyone has a partner) and odd for the blue group (5: one left over)', tool={'k': 'sharemat', 'n': 5, 'groups': 2, 'kind': 'counter', 'pairs': True}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_PAIR = "Reteach the prerequisite: make pairs: 2 children hold hands. Then put cubes 2 by 2, side by side. Is anyone left with no partner?"
_CNT = "Reteach the prerequisite: count to 10: touch each one once and say one number. The last number is how many."
# a partly worked We Do 1 (the I Do 1 type): 5 spots are counted and the 5 counters are in the frame (2 pairs and 1); children point to the last one and say odd or even
add_problem(L, "wedo", dict(prompt="Count the spots. Find: odd or even.", svg=show(alien(eyes=2, spots=5, s=220, col=BLUE), 5),
                            a="5 spots. One is left over: “5 is odd.”",
                            notes="Partly worked: the spots are counted (5) and the 5 counters are in the frame: 4 are in pairs. Children point to the last counter: it has no partner. All say: “5 is odd.”"),
            dict(intro="In this problem we finish the last step.", point="4 spots are in pairs. The last spot has no partner, so 5 is odd.",
                 steps=["Count the spots together: 5.", "Point to the frame: 4 are in pairs.", "Point to the last counter: no partner.", "Say: “5 is odd. One is left over.”"],
                 say="“4 are in pairs. Look at the last one. Does it have a partner?”", student="“5 is odd because one is left over.”",
                 ell="Frame: “___ is odd because one is left over.”", tier2="Put real cubes 2 by 2 on the table.",
                 watch="Saying even because there are many. Response: “Look at the last one. Does it have a partner?”", stuck=_PAIR,
                 tools=[{"k": "tenframe", "count": 5}]),
            _odd(5, "spot"), best=_PR(5), tools=_PS(5),
            nopencil=dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd',
                          correct_when='Shows odd: 5 spots, one is left over', tool={'k': 'sharemat', 'n': 5, 'groups': 2, 'kind': 'cube', 'pairs': True}), at=0)


def _alone(n, kind, word):
    return (dict(stars=1, prompt=f"Circle the {word} with no partner.", svg=F(pairs(n, kind, s=64 if n < 7 else 56, gap=18)), a=f"the {word} on its own (top right): {n} is odd"),
            dict(intro=f"In this problem we find the {word} with no partner.", steps=["Look at the pairs: 2 and 2.", "Find the one on its own.", "Circle it."],
                 point=f"★ {n} is odd: the {word}s make pairs and one is left over.", tell="“Find the one on its own.”", ell=f"Frame: “This {word} has no partner.”",
                 tier2=f"Put a cube on each {word}. Move the cubes into pairs.", watch=f"Circling a {word} in a pair. Response: “Does this one have a partner? Find the one on its own.”",
                 stuck=_PAIR, tools=[{"k": "tenframe", "count": n}]),
            _odd(n, word))


# 3 ★ of one type in a row (circle the one with no partner): 7 apples, and new 5 strawberries and 9 cars; "everyone has a partner" follows
add_problem(L, "youdo", *_alone(5, "strawberry", "strawberry"), best=_PR(5, "strawberry"), tools=_PS(5, "strawberry"),
            nopencil=dict(mode='point', prompt='Point to the strawberry with no partner.', choices=['top', 'bottom'], answer='top', at='top',
                          correct_when='Points to the strawberry on its own (top right): 5 is odd', tool={'k': 'sharemat', 'n': 5, 'groups': 2, 'kind': 'strawberry', 'pairs': True}), at=1)
add_problem(L, "youdo", *_alone(9, "car", "car"), best=_PR(9, "car"), tools=_PS(9, "car"),
            nopencil=dict(mode='point', prompt='Point to the car with no partner.', choices=['top', 'bottom'], answer='top', at='top',
                          correct_when='Points to the car on its own (top right): 9 is odd', tool={'k': 'sharemat', 'n': 9, 'groups': 2, 'kind': 'car', 'pairs': True}), at=2)
fill_teacher(L, {
    "prereq": [(None, _CNT), (None, None)],
    "ido": [(None, _PAIR), (None, _PAIR)],
    "wedo": [(None, None), (None, _PAIR), (None, _PAIR), (None, _PAIR), (None, _PAIR)],
    "youdo": [(None, _PAIR), (None, None), (None, None), (None, _PAIR), (None, _PAIR), (None, _PAIR)],
    "exit": [("“Put the counters in pairs. Is one left over? Odd or even?”", _PAIR)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the ___ with no partner" problems
