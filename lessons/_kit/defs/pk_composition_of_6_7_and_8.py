"""PK4 · Composition of 6, 7 and 8 (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 5: the teaching slides (place counters on the ladybird to match a
numeral card; "___ is a part and ___ is a part. The whole is ___." for 6 (3 and 3, 4 and 2), 8 (4 and 4, 5 and 3) and
7 (5 and 2, 4 and 3); "Can you find another way?"; "What is the same? What is different?"; your turn: blank ladybird
templates with 6, 7 or 8 spots, compare with a partner), the step page and its Guide D teaching guide. Redrawn; the
ladybird is called a ladybug (US English)."""
from lessons import _gd
from defs._pk_a import side, stack, numcard, numcards, grid_of, pos, one
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, attach, ladybug, tenframe, vessel


def _bug(a, b, n=None, s=200, card=True):
    """a ladybug with a numeral card (the whole) beside it."""
    lb = ladybug(a, b, s=s)
    return side(lb, numcard(n if n is not None else a + b, w=70, h=80, fs=54, fill="#d9f0d3"), gap=26) if card else lb


L = dict(
    id="PK_Composition_of_6_7_and_8", warm_h=30, check_h=46,
    tools=["partwhole", "counters", "tenframe"],
    grade="PK4",
    title="Composition of 6, 7 and 8",
    ican="I can find 2 parts that make 6, 7 or 8.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Spring Block 3 · Step 5",
    warm_domains=["Number", "Number", "Capacity", "Position"],
    warm=[],
    prereq=[
        dict(q=f'Count the counters. How many?{V(grid_of("counter", 8, per=4, s=50, gap=16))}', a="8", slide="Count the counters. How many?"),
        dict(q=f'How many dots? Do not count.{V(side(die(3, s=90), die(2, s=90), gap=40))}', a="3 and 2", slide="How many dots? Do not count."),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("in all", "all of them")],
        svg=_bug(4, 2, s=190),
        rule="2 parts make the whole. Move the spots: the whole stays the same.",
        stem="___ is a part and ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="Put 6 spots on the ladybug.", svg=_bug(3, 3, s=240), a="“3 is a part and 3 is a part. The whole is 6.”",
             notes="Show the 6 card. Count out 6 counters. Put 3 on each wing. Point to one wing: 'This is a part.' The other: 'This is a part.' "
                   "Sweep the whole ladybug: 'The whole is 6.' All say the stem."),
        dict(prompt="Can you find another way?", svg=_bug(4, 2, s=240), a="“4 is a part and 2 is a part. The whole is 6.”",
             notes="Slide 1 counter from the right wing to the left wing. Count each wing: 4 and 2. ASK: 'How many in all?' Count all: still 6. "
                   "SAY: 'We only moved the spots. The whole is still 6.'"),
    ],
    wedo=[
        dict(prompt="Put 8 spots on the ladybug.", svg=_bug(4, 4, s=230), a="“4 is a part and 4 is a part. The whole is 8.”",
             notes="A child puts 8 counters on, 4 on each wing. The class counts each part and the whole. All say the stem."),
        dict(prompt="8 spots. Can you find another way?", svg=_bug(5, 3, s=230), a="“5 is a part and 3 is a part. The whole is 8.”",
             notes="A child moves 1 spot across. Count the parts: 5 and 3. Count the whole: 8. ASK: 'What is the same? What is different?' "
                   "(The whole is the same. The parts are different.)"),
        dict(prompt="Put 7 spots on the ladybug.", svg=_bug(5, 2, s=230), a="“5 is a part and 2 is a part. The whole is 7.”",
             notes="Show the 7 card. A child puts 7 counters on: 5 and 2. All say the stem."),
        dict(prompt="7 spots. Can you find another way?", svg=_bug(4, 3, s=230), a="“4 is a part and 3 is a part. The whole is 7.”",
             notes="Partners move 1 spot across: 4 and 3. Count the whole: still 7. Children find more ways (6 and 1, 7 and 0)."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the spots. Circle the whole.", svg=_w(side(ladybug(4, 2, s=190), stack(*[numcard(n, w=56, h=62, fs=44) for n in (6, 7, 8)], gap=10), gap=36)),
             a="6"),
        dict(stars=1, prompt="Draw 3 spots on the other wing. Make 6.", svg=_w(stack(numcard(6, w=70, h=80, fs=54, fill="#d9f0d3"), ladybug(3, 0, s=240), gap=18)), a="3 spots drawn on the empty wing: 3 and 3 make 6"),
        dict(stars=2, prompt="The whole is 7. Draw the other part.", svg=_w(_bug(5, 0, n=7, s=220)), a="2 spots drawn: 5 and 2 make 7"),
        dict(stars=3, prompt="The whole is 8. Draw the spots 2 ways.", svg=_w(side(stack(ladybug(0, 0, s=200), ladybug(0, 0, s=200), gap=16), numcard(8, w=64, h=74, fs=50, fill="#d9f0d3"), gap=16)),
             a="two different ways, for example 4 and 4, 5 and 3, 6 and 2, 7 and 1"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 6. How many spots on the other wing?", svg=_bug(4, 0, n=6, s=230), work="",
             a="2 (4 is a part and 2 is a part. The whole is 6.); then splits 6 counters 2 ways, for example 5 and 1, 3 and 3"),
    ],
)
L["warm4"] = [
    W("Count the stars.", grid_of("star", 6, per=3, s=56, gap=16), "6", "Count the stars.", "Number", "fluency"),
    W("6 counters. 1 more. Circle how many.", stack(tenframe(6, s=40), one("counter", 40, "#3f9b3a"), numcards([6, 7, 8], w=50, h=58, fs=40, gap=14, write=False), gap=10),
      "7", "6 counters. 1 more. Circle how many.", "Number", "last week"),
    W("Circle the one that holds the most.", side(F(vessel("eggcup", 0, s=1.3)), F(vessel("glass", 0, s=1.0)), F(vessel("bucket", 0, s=1.0)), gap=16, valign="bottom"),
      "the bucket", "Circle the one that holds the most.", "Capacity", "last month"),
    W("Circle the ball <b>on</b> the box.", side(F(pos("ball", "in", "box", W=170, H=140)), F(pos("ball", "on", "box", W=170, H=140)), gap=24),
      "the picture on the right (the ball is on the box)", "Circle the ball on the box.", "Position", "last term"),
]
L["student_intro"] = "In this lesson we will find 2 parts that make 6, 7 or 8."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 5), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 5 · Composition of 6, 7 and 8"
L["guide_url"] = "https://drive.google.com/file/d/1TtpYgux42UepJ0pyuk7hqd6x3ve5vvUE/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>6, 7 and 8 can be split into 2 parts in many ways: “___ is a part and ___ is a part. The whole is ___.”</p>
<div class="dnm"><b>Do not miss:</b> the whole stays the same when we move the spots. Always ask for another way.</div>
<h4>Key model</h4><p>A ladybug: one wing is a part, the other wing is a part, the whole ladybug is the whole.</p>
<h4>Avoid</h4><p>Writing 4 + 2 = 6. Adding new counters to find another way.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), 1 more (last week), capacity (last month), position (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 8 counters.</li><li>See 3 and 2 without counting.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 6 to 8 accurately, the parts will not make sense. Secure counting the whole first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>in all</b> = all of them</li></ul>
<h4>Teacher words</h4><ul><li>“Can you find another way?”</li><li>“What is the same? What is different?”</li><li>“If 4 is a part, what is the other part?”</li></ul>
<h4>Routine</h4><p>Count the whole, split it on the wings, count each part, say the stem, find another way.</p>
<h4>Resources</h4><p>Ladybug templates (a line down the middle), counters, numeral cards 6, 7, 8.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6 spots: 3 and 3.</li><li>Move 1 spot: 4 and 2. Still 6.</li></ol>
<h4>Watch for</h4><ul><li><b>The whole changes:</b> “Count them all again. We only moved them.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>8 as 4 and 4, then 5 and 3; 7 as 5 and 2, then 4 and 3. What is the same? What is different?</p>
<h4>Watch for</h4><ul><li><b>Adds new counters:</b> “Use the same counters. Slide one across.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and a ladybug template on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: build the whole, split it, say the stem. Leave the missing part (★★) and 2 ways (★★★) until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>4 spots on one wing of a 6 ladybug: “How many on the other wing?” (2)</li><li>Split 6 counters 2 ways and say the stem.</li></ul>
<h4>Show call</h4><p>A ladybug with 5 and 3. “Say the parts and the whole. Now find another way to make 8.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“___ is a part and ___ is a part. The whole is ___.” “It is still 6. I just moved them.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 5 slides and the ladybug template activity, redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each star; add a real counter; pour water between real containers; use a real ball and box.")
L["learn_guide"] = _gd(intro="In this lesson we will find 2 parts that make 6, 7 or 8.",
                       point="2 parts make the whole. The whole stays the same when the parts change.",
                       ell="Pre-teach 3 words: part (cover one wing), whole (sweep the whole ladybug), in all (arms round all of it).",
                       student="“___ is a part and ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real counters on a big ladybug. Count the whole again after every move.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the counters. How many?", steps=["Touch each counter.", "Count: 1 to 8.", "Say: “There are 8.”"],
            tools=[{"k": "counters", "n": 8, "color": "red"}],
            point="Count 8: one touch, one number. Go row by row so no counter is missed.", say="“How many counters? How do you know you counted them all?”", ell="Frame: “There are 8 counters.”",
            tier2="Move each counter as you count.",
            watch="Missing one in the second row. Response: “Touch each one. Go row by row, then the last number is how many.”",
            stuck="Gate: if counting 6 to 8 is not secure, revisit Steps 1 and 2 first."),
        _gd(intro="In this problem we see small groups without counting.", steps=["Look at each dice.", "Say how many: 3, 2."],
            tools=[{"k": "dice", "n": 2, "values": [3, 2]}, {"k": "dotcards", "n": 5, "layout": "dice", "parts": [3, 2], "flash": 2}],
            point="We see 3 and 2 at a glance: 3 makes a line or a triangle; 2 is a pair.", say="“How many dots? Do not count. How did you see it?”", ell="Frame: “I see 3. I see 2.”",
            tier2="Flash real dice for 1, 2 and 3.",
            watch="Counting each dot. Response: “Look. What shape do they make? A pair is 2.”"),
    ],
    ido=[
        _gd(intro="In this problem we put 6 spots on the ladybug.", steps=["Count 6 counters.", "Put 3 on each wing.", "Point: a part, a part, the whole.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="2 parts make the whole. Each wing is a part: 3 and 3. All the spots are the whole: 6.", say="“This wing is a part. That wing is a part. How many spots in all?”", student="“3 is a part and 3 is a part. The whole is 6.”",
            ell="Cover one wing: “a part”. Sweep the ladybug: “the whole”.", tier2="Real counters on a big ladybug template.",
            watch="Saying the whole is 3. Response: “3 is one wing, a part. Count all the spots. The whole is 6.”"),
        _gd(intro="In this problem we find another way to make 6.", steps=["Slide 1 spot across.", "Count the parts: 4 and 2.", "Count the whole: 6.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}],
            point="The parts change; the whole stays the same. We only moved the spots, so it is still 6.", say="“We only moved the spots. Is it still 6? How do you know?”", student="“4 is a part and 2 is a part. The whole is 6.”",
            ell="Frame: “It is still 6.”", tier2="Move one counter while the child watches.",
            watch="Thinking the whole changed. Response: “Did we add or take a spot? No. Count them all again. Still 6.”"),
    ],
    wedo=[
        _gd(intro="In this problem we put 8 spots on the ladybug.", steps=["Count 8 counters.", "Put 4 on each wing.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}],
            point="8 is 4 and 4. Each wing has a part; both wings together are the whole.", say="“How many on each wing? How many in all?”", student="“4 is a part and 4 is a part. The whole is 8.”",
            ell="Frame: “___ is a part.”", tier2="Count each wing with a finger.",
            watch="Miscounting a wing. Response: “Touch each spot once.”"),
        _gd(intro="In this problem we find another way to make 8.", steps=["Slide 1 spot across.", "Count: 5 and 3.", "Say the stem.", "Say what is the same."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}],
            point="The whole is the same, 8; the parts are different, 5 and 3. Moving spots does not change the whole.", say="“What is the same? What is different? Why?”", student="“5 is a part and 3 is a part. The whole is 8.”",
            ell="Frame: “The whole is the same.”", tier2="Put the two ladybugs side by side.",
            watch="Only finding one way. Response: “Move one counter to the other wing. Is that a new way? Is it still 8?”"),
        _gd(intro="In this problem we put 7 spots on the ladybug.", steps=["Count 7 counters.", "Put 5 on one wing, 2 on the other.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [5, 2]}],
            point="7 is 5 and 2. On a ten frame we see 5 in the top row and 2 more.", say="“How many on this wing? How many in all?”", student="“5 is a part and 2 is a part. The whole is 7.”",
            ell="Frame: “The whole is ___.”", tier2="Use a ten frame: 5 and 2.",
            watch="Saying 8. Response: “Count the whole again, one touch each: 7.”"),
        _gd(intro="In this problem we find another way to make 7.", steps=["Slide 1 spot across.", "Count: 4 and 3.", "Say the stem.", "Find more ways."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [4, 3]}],
            point="7 can be split many ways: 4 and 3 is another way. The whole is still 7.", say="“Can you find another way? Is it still 7? Why?”", student="“4 is a part and 3 is a part. The whole is 7.”",
            ell="Partner talk with the stem.", tier2="Give 7 real counters and a ladybug mat.",
            watch="Adding a counter. Response: “Use the same 7. Just move them, so the whole stays 7.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count the spots and find the whole.", steps=["Count the parts: 4 and 2.", "Count all the spots: 6.", "Circle 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}],
            point="The whole is all the spots on both wings.", ell="Frame: “The whole is 6.”", tier2="Put a counter on each spot.",
            tell="“Count all the spots.”",
            watch="Circling 4 (one part). Response: “That is a part, one wing. Count both wings.”"),
        _gd(intro="In this problem we draw spots to make 6.", steps=["Count the spots: 3.", "Draw 3 on the other wing.", "Count all: 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="3 and 3 make 6: draw the other part, 3 spots.", ell="Frame: “3 is a part and 3 is a part.”", tier2="Put real counters on first.",
            tell="“Draw 3 spots.”",
            watch="Drawing 6 spots. Response: “The whole is 6. There are 3 already. They count.”"),
        _gd(intro="In this problem we find the missing part of 7.", steps=["Count the spots: 5.", "Count on to 7: 6, 7.", "Draw 2 spots."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [5, "?"], "answer": 2}],
            point="★★ The whole is 7. 5 is a part; count on from 5 to 7: the other part is 2.", ell="Frame: “If 5 is a part, the other part is 2.”", tier2="Use 7 counters: put 5 on, how many are left?",
            tell="“The whole is 7. Count on.”",
            watch="Drawing 7 spots. Response: “There are 5 already. We need 7 in all. Count on: 6, 7.”"),
        _gd(intro="In this problem we make 8 two ways.", steps=["Draw spots on the first ladybug: 8.", "Draw spots on the second: 8 a new way.", "Say the parts."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}],
            point="★★★ Find 2 ways to make 8: move the spots, the whole stays 8.", ell="Frame: “___ is a part and ___ is a part.”", tier2="Use 8 real counters and move them.",
            tell="“Each ladybug has 8 spots.”",
            watch="The same way twice. Response: “Move one spot to the other wing. A new way, still 8.”", reveals="Sees 8 composed in different ways. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we find the other part of 6.", steps=["Count the spots: 4.", "Count on to 6: 5, 6.", "Say: “The other part is 2.”", "Split 6 counters 2 ways."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [4, "?"], "answer": 2}],
            point="Find the missing part of a whole by counting on; split 6 in 2 ways.", reveals="Says 2 and uses the stem; finds 2 splits of 6. Note who recounts from 1.",
            ell="Frame: “___ is a part and ___ is a part. The whole is ___.”", tier2="Allow 6 real counters.",
            watch="Saying 6 for the other part. Note it; do not correct during the exit ticket."),
    ],
)


# ---- qw7 b13 (26 Nov additions): Visual / concrete support card on every problem (tools pre-loaded); warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


def _bugS(w, a, b, miss=False, move=False):
    """a ladybug of w spots: a on one wing, b on the other (miss: b is the part to find; move: 1 spot moved across)."""
    pw = {"k": "partwhole", "whole": w, "parts": [a, "?" if miss else b]}
    if miss: pw["answer"] = b
    c = [f"Count out {w} counters: the whole.", f"Put {a} on one wing of a paper ladybug."]
    c.append(f"Count on from {a} to {w} as you put the rest on the other wing: {b}." if miss else f"Put {b} on the other wing.")
    c.append(f"Slide 1 spot across. Count all: still {w}." if move else f"Count each wing: {a} and {b}. Count all: {w}.")
    return _S(c, [f"Draw a ladybug with a line down the middle.", f"Draw {a} spots on one wing and {b} on the other.", f"Count all the spots: {w}."],
              f"“{a} is a part and {b} is a part. The whole is {w}.” Moving spots does not change the whole.",
              [pw, {"k": "dotcards", "n": w, "layout": "frame", "parts": [a, b]}])


_add26(L, {
    "prereq": [
        _S(["Count out 8 counters in a line.", "Move each one as you count: 1 to 8."], ["Put the counters in a ten frame: 5 on top, 3 below.", "5 and 3 more: 6, 7, 8."],
           "“One touch, one number. The last number tells how many: 8.”", [{"k": "counters", "n": 8, "color": "red", "rows": 4}, {"k": "tenframe", "count": 8}]),
        _S(["Make 3 dots and 2 dots with counters, like the dice.", "Cover them. Lift your hand for a second. Say each group."], ["Look at each dice: a line of 3, a pair of 2.", "Say: “3 and 2.”"],
           "“3 is a line. 2 is a pair. We see them without counting.”", [{"k": "dice", "n": 2, "values": [3, 2]}, {"k": "dotcards", "n": 5, "layout": "dice", "parts": [3, 2], "flash": 2}]),
    ],
    "ido": [_bugS(6, 3, 3), _bugS(6, 4, 2, move=True)],
    "wedo": [_bugS(8, 4, 4), _bugS(8, 5, 3, move=True), _bugS(7, 5, 2), _bugS(7, 4, 3, move=True)],
    "youdo": [_bugS(6, 4, 2), _bugS(6, 3, 3, miss=True), _bugS(7, 5, 2, miss=True),
              _S(["Count out 8 counters.", "Put them on 2 wings: for example 4 and 4.", "Move 1 or 2 spots across: a new way, for example 5 and 3 or 6 and 2."],
                 ["Draw 2 ladybugs.", "Draw 8 spots on each, split a different way.", "Count each ladybug: 8."],
                 "“The whole is 8 both times. The parts are different.”",
                 [{"k": "partwhole", "whole": 8, "parts": [4, 4]}, {"k": "partwhole", "whole": 8, "parts": [5, 3]}, {"k": "dotcards", "n": 8, "layout": "frame", "parts": [6, 2]}])],
    "exit": [_bugS(6, 4, 2, miss=True)],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the stars.", steps=["Touch each star.", "Say one number for each star.", "The last number is 6."],
          point="One touch, one number. The last number tells how many.", ell="Frame: “There are 6 stars.”", tier2="Put a counter on each star.",
          watch="Counting a star twice. Response: “Put a counter on each star so we count it once.”", tools=[{"k": "objects", "kind": "star", "n": 6}],
          support=_S(["Put a counter on each star.", "Move each counter into a line and count: 1 to 6."], ["Count the top row: 3. Count on along the bottom row: 4, 5, 6."],
                     "“The last number tells how many: 6.”", [{"k": "objects", "kind": "star", "n": 6}, {"k": "tenframe", "count": 6}])),
    _gd26(intro="In this box we find 1 more than 6.", steps=["Count the ten frame: 6.", "Add 1 more.", "Say: 7. Circle 7."],
          point="1 more is the next number. After 6 comes 7.", ell="Frame: “1 more than 6 is 7.”", tier2="Put 6 counters, then 1 more; count on.",
          watch="Circling 6. Response: “6 is before. 1 more: count on, 7.”", tools=[{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [7]}],
          support=_S(["Put 6 counters in a ten frame.", "Add 1 more counter.", "Count on from 6: 7."], ["Point to 6 on a number track.", "Step 1 box on: 7."],
                     "“1 more than 6 is 7. It is the next number.”", [{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [7]}])),
    _gd26(intro="In this box we find the one that holds the most.", steps=["Look at the egg cup, the glass and the bucket.", "Find the biggest inside.", "Circle the bucket."],
          point="The biggest container holds the most water.", ell="Frame: “The bucket holds the most.”", tier2="Pour water from a real cup into a bucket.",
          watch="Circling the tall glass. Response: “Which one is biggest inside? Which can hold the most water?”", tools=[{"k": "jug", "scale": False, "jugs": [0.2, 0.5, 1]}],
          support=_S(["Fill an egg cup with water. Pour it into a bucket.", "The bucket is not full: it holds more."], ["Point to each container.", "The bucket is the biggest: it holds the most."],
                     "“The bucket holds the most.”", [{"k": "jug", "scale": False, "jugs": [0.2, 0.5, 1]}])),
    _gd26(intro="In this box we find the ball on the box.", steps=["Look at both pictures.", "Find the ball on top of the box.", "Circle it."],
          point="On means on top of. In means inside.", ell="Frame: “The ball is on the box.”", tier2="Put a real ball on a box, then in it.",
          watch="Circling the ball in the box. Response: “Is the ball on top or inside?”", tools=[{"k": "position", "obj": "ball"}],
          support=_S(["Put a ball on a box. Say “on”.", "Put the ball in the box. Say “in”."], ["Point to the top of the box in each picture.", "Circle the ball on top."],
                     "“On is on top. In is inside.”", [{"k": "position", "obj": "ball"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_K = "ladybug spot"
set_best(L, {
    "warm": [
        [b.CM(6, "star", "array"), b.OB("star", 6), b.TF(6)],
        [b.TF(6, 1), b.NT(1, 10, marker=6, hide=[7]), b.FG(7)],
        [b.JUG(0.2, 0.5, 1), b.POUR(["cup", "bowl", "bucket"], mode="scoops", holds=[1, 3, 8], ask="more")],
        [b.POS("ball"), b.PS("table", [["ball", "on", "box"]], ask="on")],
    ],
    "prereq": [
        [b.CM(8, "counter", "line"), b.TF(8), b.CN(8, rows=4, color="red")],
        [b.FD(5, "dice", parts=[3, 2]), b.DI(3, 2), b.DC(5, "dice", parts=[3, 2], flash=2)],
    ],
    "ido": [b.PWB(6, 3, _K), b.PWB(6, 4, _K)],
    "wedo": [b.PWB(8, 4, _K), b.PWB(8, 5, _K), b.PWB(7, 5, _K), b.PWB(7, 4, _K)],
    "youdo": [b.PWB(6, 4, _K), b.PWB(6, 3, _K, q=True), b.PWB(7, 5, _K, q=True), [b.MAT(8, [4, 4], kind=_K), b.PW(8, [4, 4]), b.PW(8, [5, 3])]],
    "exit": [b.PWB(6, 4, _K, q=True)],
})
set_support_tools(L, {
    "warm": [(b.CM(6, "star", "array"), b.TF(6)), (b.TF(6, 1), b.NT(1, 10, marker=6, hide=[7])), (b.POUR(["egg cup", "bucket"], [1, 0], ask="more"), b.JUG(0.2, 0.5, 1)),
             (b.PS("table", [["ball", "on", "box"], ["ball", "in", "box"]], ask="on"), b.POS("ball"))],
    "prereq": [(b.CM(8, "counter", "line"), b.TF(8)), (b.DI(3, 2), b.DC(5, "dice", parts=[3, 2], flash=2))],
    "ido": [b.PWS(6, 3, _K), b.PWS(6, 4, _K)],
    "wedo": [b.PWS(8, 4, _K), b.PWS(8, 5, _K), b.PWS(7, 5, _K), b.PWS(7, 4, _K)],
    "youdo": [b.PWS(6, 4, _K), b.PWS(6, 3, _K), b.PWS(7, 5, _K), (b.MAT(8, [4, 4], kind=_K), [b.DC(8, "frame", parts=[4, 4]), b.DC(8, "frame", parts=[5, 3])])],
    "exit": [b.PWS(6, 4, _K)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'star', 'layout': 'array'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 6, 'count2': 1}),
        dict(mode='point', prompt='Point to the one that holds the most.', correct_when='Points to the bucket', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.5, 1]}),
        dict(mode='point', prompt='Point to the ball on the box.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the ball is on the box)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 and 2', tool={'k': 'dice', 'n': 2, 'values': [3, 2]}),
    ],
    "ido": [
        dict(mode='build', prompt='Put 6 spots on the ladybug.', correct_when='Builds it: “3 is a part and 3 is a part. The whole is 6.”', tool={'k': 'partmat', 'whole': 6, 'parts': [3, 3], 'start': 'whole', 'kind': 'ladybug spot'}),
        dict(mode='say', prompt='Can you find another way?', frame='4 is a part and 2 is a part. The whole is ___.', correct_when='Points to it and says it (or points while the adult says it): “4 is a part and 2 is a part. The whole is 6.”', tool={'k': 'partmat', 'whole': 6, 'parts': [4, 2], 'start': 'whole', 'kind': 'ladybug spot'}),
    ],
    "wedo": [
        dict(mode='build', prompt='Put 8 spots on the ladybug.', correct_when='Builds it: “4 is a part and 4 is a part. The whole is 8.”', tool={'k': 'partmat', 'whole': 8, 'parts': [4, 4], 'start': 'whole', 'kind': 'ladybug spot'}),
        dict(mode='say', prompt='Can you find another way?', frame='5 is a part and 3 is a part. The whole is ___.', correct_when='Points to it and says it (or points while the adult says it): “5 is a part and 3 is a part. The whole is 8.”', tool={'k': 'partmat', 'whole': 8, 'parts': [5, 3], 'start': 'whole', 'kind': 'ladybug spot'}),
        dict(mode='build', prompt='Put 7 spots on the ladybug.', correct_when='Builds it: “5 is a part and 2 is a part. The whole is 7.”', tool={'k': 'partmat', 'whole': 7, 'parts': [5, 2], 'start': 'whole', 'kind': 'ladybug spot'}),
        dict(mode='say', prompt='Can you find another way?', frame='4 is a part and 3 is a part. The whole is ___.', correct_when='Points to it and says it (or points while the adult says it): “4 is a part and 3 is a part. The whole is 7.”', tool={'k': 'partmat', 'whole': 7, 'parts': [4, 3], 'start': 'whole', 'kind': 'ladybug spot'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many spots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partmat', 'whole': 6, 'parts': [4, 2], 'start': 'whole', 'kind': 'ladybug spot'}),
        dict(mode='build', prompt='Put 3 counters on the other wing.', correct_when='Builds it: 3 spots drawn on the empty wing: 3 and 3 make 6', tool={'k': 'partmat', 'whole': 6, 'parts': [3, 3], 'start': 'whole', 'kind': 'ladybug spot', 'hide': 'part'}),
        dict(mode='build', prompt='Use counters on the mat to show the other part.', correct_when='Builds it: 2 spots drawn: 5 and 2 make 7', tool={'k': 'partmat', 'whole': 7, 'parts': [5, 2], 'start': 'whole', 'kind': 'ladybug spot', 'hide': 'part'}),
        dict(mode='build', prompt='Put the counters 2 ways.', correct_when='Builds it: two different ways, for example 4 and 4, 5 and 3, 6 and 2, 7 and 1', tool={'k': 'partmat', 'whole': 8, 'parts': [4, 4], 'start': 'whole', 'kind': 'ladybug spot'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many spots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 (4 is a part and 2 is a part. The whole is 6.); then splits 6 ...', tool={'k': 'partmat', 'whole': 6, 'parts': [4, 2], 'start': 'whole', 'kind': 'ladybug spot', 'hide': 'part'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
_CIRC = lambda a, c: _w(side(ladybug(a, c, s=190), stack(*[numcard(n, w=56, h=62, fs=44) for n in (6, 7, 8)], gap=10), gap=36))
# decision 7: a partly worked We Do 1 (the I Do 1 type): 6 counters, 2 already on one wing; students put the rest on the other wing
add_problem(L, "wedo", dict(prompt="Put 6 spots on the ladybug.", svg=_bug(2, 0, n=6, s=230),
                            work=_fr("This wing: 2. The other wing: ___"), a="4 on the other wing. “2 is a part and 4 is a part. The whole is 6.”",
                            notes="Partly worked: 2 spots are already on one wing. Students count on to 6 (3, 4, 5, 6), put 4 spots on the other wing and say the stem."),
            dict(intro="In this problem we finish the last step.", point="6 is made of 2 and 4. One wing is done: 2. Count on to 6: the other wing has 4.",
                 steps=["Read the first line: this wing, 2.", "Count on to 6 as you put spots on the other wing: 3, 4, 5, 6.", "Say the stem."],
                 say="“2 spots are on this wing. The whole is 6. How many go on the other wing?”", student="“2 is a part and 4 is a part. The whole is 6.”",
                 ell="Cover one wing: “a part”. Sweep the ladybug: “the whole”.", tier2="6 real counters on a big ladybug template: 2 are on already.",
                 watch="Putting 6 spots on the other wing. Response: “The 2 spots count too. The whole is 6. Count on from 2.”",
                 stuck="Reteach the prerequisite: count out 6 counters. Move each one as you count: 1 to 6.", tools=[{"k": "partwhole", "whole": 6, "parts": [2, "?"], "answer": 4}]),
            _bugS(6, 2, 4, miss=True), best=b.PWB(6, 2, _K, q=True), tools=b.PWS(6, 2, _K),
            nopencil=dict(mode='build', prompt='Put counters on the other wing to make 6.', correct_when='Builds it: 4 on the other wing. “2 is a part and 4 is a part. The whole is 6.”',
                          tool={'k': 'partmat', 'whole': 6, 'parts': [2, 4], 'start': 'whole', 'kind': 'ladybug spot', 'hide': 'part'}), at=0)
# decision 7: 3 ★ problems of one type in a row (count the spots, circle the whole): 4 and 2, a new 5 and 2, a new 5 and 3
for _a, _c, _at in ((5, 2, 1), (5, 3, 2)):
    _wh = _a + _c
    add_problem(L, "youdo", dict(stars=1, prompt="Count the spots. Circle the whole.", svg=_CIRC(_a, _c), a=f"{_wh}"),
                dict(intro="In this problem we count the spots and find the whole.", steps=[f"Count the parts: {_a} and {_c}.", f"Count all the spots: {_wh}.", f"Circle {_wh}."],
                     tools=[{"k": "partwhole", "whole": _wh, "parts": [_a, _c]}],
                     point=f"★ The whole is all the spots on both wings: {_a} and {_c} make {_wh}.", ell=f"Frame: “The whole is {_wh}.”", tier2="Put a counter on each spot.",
                     tell="“Count all the spots.”", watch=f"Circling {_a} (one part). Response: “That is a part, one wing. Count both wings.”",
                     stuck="Reteach the prerequisite: count to 8 with one touch for each spot. Put a counter on each spot as you count."),
                _bugS(_wh, _a, _c), best=b.PWB(_wh, _a, _K), tools=b.PWS(_wh, _a, _K),
                nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many spots on your fingers.', choices=[6, 7, 8], answer=_wh,
                              correct_when=f'Shows {_wh} (fingers or the {_wh} card): {_wh}', tool={'k': 'partmat', 'whole': _wh, 'parts': [_a, _c], 'start': 'whole', 'kind': 'ladybug spot'}), at=_at)
set_stars(L["youdo"][3], 2)     # "Draw 3 spots on the other wing. Make 6." (a missing part) follows as ★★
_C = "Reteach the prerequisite: count out 8 counters. Move each one as you count: 1 to 8."
_P2 = "Reteach the prerequisite: part and whole. Cover one wing: a part. Sweep the whole ladybug: the whole."
_O = "Reteach the prerequisite: count on from a part. Hold up 5 fingers and count on to 7: 6, 7."
_M = "Reteach the prerequisite: moving spots does not change the whole. Count 6 counters, move 1 across, count again: still 6."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: see small groups. Flash a dice of 3 and a dice of 2. Say each one.")],
    "ido": [(None, _P2), (None, _M)],
    "wedo": [(None, None), (None, _C), (None, _M), (None, _C), (None, _M)],
    "youdo": [(None, _C), (None, _C), (None, _C), (None, _O), (None, _O), (None, _M)],
    "exit": [("“The whole is 6. Count on from 4. How many on the other wing?”", "Reteach the prerequisite: count on from 4 to 6 with fingers: 5, 6.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the ★ "Count the spots. Circle the whole." problems
