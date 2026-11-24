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
        vocab=[("part", "some of it"), ("whole", "all of it"), ("altogether", "all of them")],
        svg=_bug(4, 2, s=190),
        rule="2 parts make the whole. Move the spots: the whole stays the same.",
        stem="___ is a part and ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="Put 6 spots on the ladybug.", svg=_bug(3, 3, s=240), a="“3 is a part and 3 is a part. The whole is 6.”",
             notes="Show the 6 card. Count out 6 counters. Put 3 on each wing. Point to one wing: 'This is a part.' The other: 'This is a part.' "
                   "Sweep the whole ladybug: 'The whole is 6.' All say the stem."),
        dict(prompt="Can you find another way?", svg=_bug(4, 2, s=240), a="“4 is a part and 2 is a part. The whole is 6.”",
             notes="Slide 1 counter from the right wing to the left wing. Count each wing: 4 and 2. ASK: 'How many altogether?' Count all: still 6. "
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
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>altogether</b> = all of them</li></ul>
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
                       ell="Pre-teach 3 words: part (cover one wing), whole (sweep the whole ladybug), altogether (arms round all of it).",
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
            tools=[{"k": "counters", "n": 5, "color": "red"}],
            point="We see 3 and 2 at a glance: 3 makes a line or a triangle; 2 is a pair.", say="“How many dots? Do not count. How did you see it?”", ell="Frame: “I see 3. I see 2.”",
            tier2="Flash real dice for 1, 2 and 3.",
            watch="Counting each dot. Response: “Look. What shape do they make? A pair is 2.”"),
    ],
    ido=[
        _gd(intro="In this problem we put 6 spots on the ladybug.", steps=["Count 6 counters.", "Put 3 on each wing.", "Point: a part, a part, the whole.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="2 parts make the whole. Each wing is a part: 3 and 3. All the spots are the whole: 6.", say="“This wing is a part. That wing is a part. How many spots altogether?”", student="“3 is a part and 3 is a part. The whole is 6.”",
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
            point="8 is 4 and 4. Each wing has a part; both wings together are the whole.", say="“How many on each wing? How many altogether?”", student="“4 is a part and 4 is a part. The whole is 8.”",
            ell="Frame: “___ is a part.”", tier2="Count each wing with a finger.",
            watch="Miscounting a wing. Response: “Touch each spot once.”"),
        _gd(intro="In this problem we find another way to make 8.", steps=["Slide 1 spot across.", "Count: 5 and 3.", "Say the stem.", "Say what is the same."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}],
            point="The whole is the same, 8; the parts are different, 5 and 3. Moving spots does not change the whole.", say="“What is the same? What is different? Why?”", student="“5 is a part and 3 is a part. The whole is 8.”",
            ell="Frame: “The whole is the same.”", tier2="Put the two ladybugs side by side.",
            watch="Only finding one way. Response: “Move one counter to the other wing. Is that a new way? Is it still 8?”"),
        _gd(intro="In this problem we put 7 spots on the ladybug.", steps=["Count 7 counters.", "Put 5 on one wing, 2 on the other.", "Say the stem."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [5, 2]}],
            point="7 is 5 and 2. On a ten frame we see 5 in the top row and 2 more.", say="“How many on this wing? How many altogether?”", student="“5 is a part and 2 is a part. The whole is 7.”",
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
            tools=[{"k": "partwhole", "whole": 7, "parts": [5, "?"]}],
            point="★★ The whole is 7. 5 is a part; count on from 5 to 7: the other part is 2.", ell="Frame: “If 5 is a part, the other part is 2.”", tier2="Use 7 counters: put 5 on, how many are left?",
            tell="“The whole is 7. Count on.”",
            watch="Drawing 7 spots. Response: “There are 5 already. We need 7 altogether. Count on: 6, 7.”"),
        _gd(intro="In this problem we make 8 two ways.", steps=["Draw spots on the first ladybug: 8.", "Draw spots on the second: 8 a new way.", "Say the parts."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}],
            point="★★★ Find 2 ways to make 8: move the spots, the whole stays 8.", ell="Frame: “___ is a part and ___ is a part.”", tier2="Use 8 real counters and move them.",
            tell="“Each ladybug has 8 spots.”",
            watch="The same way twice. Response: “Move one spot to the other wing. A new way, still 8.”", reveals="Sees 8 composed in different ways. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we find the other part of 6.", steps=["Count the spots: 4.", "Count on to 6: 5, 6.", "Say: “The other part is 2.”", "Split 6 counters 2 ways."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [4, "?"]}],
            point="Find the missing part of a whole by counting on; split 6 in 2 ways.", reveals="Says 2 and uses the stem; finds 2 splits of 6. Note who recounts from 1.",
            ell="Frame: “___ is a part and ___ is a part. The whole is ___.”", tier2="Allow 6 real counters.",
            watch="Saying 6 for the other part. Note it; do not correct during the exit ticket."),
    ],
)
