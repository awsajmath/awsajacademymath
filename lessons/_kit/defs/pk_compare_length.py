"""PK4 · Compare length (Spring Block 4, Step 2).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 2: the teaching slides (which ribbon is longest when
the ends are not lined up; which ribbon or pencil is longer / shorter; ribbons and pencils the same length; order ribbons
from longest to shortest), the step page (key questions, sentence stems, adult-led ideas: draw worms longer and shorter,
cut wool worms and measure them with cubes, order ribbons) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, lengths, measured, heights, container, choose, numcards, line_of, side, stack, frame, one,
                         wbox, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)

BARS = lambda a, b, la, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "unit": "cubes"}

L = dict(
    id="PK_Compare_length", warm_h=30, check_h=46,
    tools=["cube", "barmodel", "counters"],
    grade="PK4",
    title="Compare length",
    ican="I can say which is longer and which is shorter.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Spring Block 4 · Step 2",
    student_intro="In this lesson we will find longer and shorter.",
    warm_domains=["Capacity", "Numbers to 8"],
    warm4=[
        dict(q=f'<p>Circle the <b>full</b> cup.</p>{V(side(container("cup", 0.2), container("cup", 1.0), container("cup", 0.0), gap=40))}',
             a="the middle cup", slide="Circle the full cup.", strand="Capacity", when="last month"),
        dict(q=f'<p>Count the apples. Circle the number.</p>{V(stack(line_of("apple", 7, s=50, gap=12), numcards([6, 7, 8], w=64, h=76, fs=50, gap=24, write=False), gap=22))}',
             a="7", slide="Count the apples. Circle the number.", strand="Numbers to 8", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Circle the <b>long</b> ribbon.</p>{V(lengths([("ribbon", 150, RED, 0), ("ribbon", 330, BLU, 0)], start=False))}',
             a="the blue ribbon (bottom)", slide="Circle the long ribbon."),
        dict(q=f'<p>Circle the two <b>ends</b> of the worm.</p>{V(lengths([("worm", 300, GRN, 0)], start=False))}',
             a="both ends of the worm circled", slide="Circle the two ends of the worm."),
    ],
    intro=dict(
        vocab=[("longer", "goes further"), ("shorter", "does not go as far"), ("same length", "the ends match")],
        svg=lengths([("ribbon", 360, BLU, 0), ("ribbon", 230, GRN, 0)]),
        rule="Line up the ends. The one that goes further is longer.",
        stem="The ___ is longer than the ___.",
    ),
    ido=[
        dict(prompt="Find the longer ribbon.", svg=lengths([("ribbon", 230, GRN, 0), ("ribbon", 380, BLU, 0)]),
             a="the blue ribbon. “The blue ribbon is longer than the green ribbon.”",
             notes="SAY: 'Look at the start line. Both ribbons start here.' Run a finger along each ribbon. "
                   "Point to the end that goes further: 'The blue ribbon goes further. The blue ribbon is longer than the green ribbon.' All say it."),
        dict(prompt="1. Compare the ends. 2. Find the longer pencil.", svg=lengths([("pencil", 300, BLU, 0), ("pencil", 220, RED, 150)], start=False),
             a="Line up the ends first. Then we see the blue pencil is longer.",
             notes="SAY: 'The red pencil goes further to the right. Is it longer?' Think aloud: 'The ends are not lined up. That is not fair.' "
                   "Slide the red pencil back to the start (real pencils). 'Now I can see. The blue pencil is longer.'"),
    ],
    wedo=[
        dict(prompt="Find the shorter ribbon.", svg=lengths([("ribbon", 200, PNK, 0), ("ribbon", 360, GRN, 0)]),
             a="the pink ribbon. “The pink ribbon is shorter than the green ribbon.”",
             notes="ASK: 'Are the ends lined up?' (yes) 'Which one does not go as far?' A child points to the pink ribbon. "
                   "All say: 'The pink ribbon is shorter than the green ribbon.' Then say it the other way: 'The green ribbon is longer.'"),
        dict(prompt="Find the longer pencil.", svg=lengths([("pencil", 210, BLU, 0), ("pencil", 340, RED, 0)]),
             a="the red pencil. “The red pencil is longer than the blue pencil.”",
             notes="Two real pencils on the table. A child lines up the ends on the table edge. ASK: 'Which goes further?' "
                   "All say: 'The red pencil is longer than the blue pencil.' ASK: 'So the blue pencil is ...?' (shorter)"),
        dict(prompt="Compare the 2 ribbons.", svg=lengths([("ribbon", 320, YEL, 0), ("ribbon", 320, PUR, 0)]),
             a="They are the same length. Both ends match.",
             notes="ASK: 'What do you notice?' A child lines up one end and runs a finger to the other end. "
                   "SAY: 'Both ends match. The ribbons are the same length.' Children hold up two hands at the same width."),
        dict(prompt="Order the ribbons: longest to shortest.", svg=lengths([("ribbon", 260, GRN, 0), ("ribbon", 380, PNK, 0), ("ribbon", 150, BLU, 0)]),
             a="pink (longest), green, blue (shortest)",
             notes="Three real ribbons. A child lines up the ends. ASK: 'Which is the longest? Which is the shortest?' "
                   "Lay them in order: pink, green, blue. Point along: 'longest ... shorter ... shortest.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the longer worm.", svg=_w(lengths([("worm", 380, PNK, 0), ("worm", 210, ORG, 0)])),
             a="the pink worm (top)"),
        dict(stars=1, prompt="Circle the shorter pencil.", svg=_w(lengths([("pencil", 340, GRN, 0), ("pencil", 190, PUR, 0)])),
             a="the purple pencil (bottom)"),
        dict(stars=2, prompt="Circle the 2 ribbons that are the same length.",
             svg=_w(lengths([("ribbon", 300, RED, 0), ("ribbon", 200, BLU, 0), ("ribbon", 300, GRN, 0)])),
             a="the red ribbon and the green ribbon (top and bottom)"),
        dict(stars=3, prompt="Draw a worm that is longer than this worm.",
             svg=_w(stack(lengths([("worm", 170, YEL, 0)], W=420), frame(lengths([], W=400) if False else wbox(400, 70), pad=0, stroke="white"), gap=20)),
             a="a worm drawn from the start line that goes further than the yellow worm"),
    ],
    exit=[
        dict(wide=True, prompt="Compare the ends. Circle the longer one.", svg=lengths([("pencil", 230, ORG, 0), ("ribbon", 330, PUR, 0)]), work="",
             a="the purple ribbon. “The ribbon is longer than the pencil.” Then: two equal ribbons are “the same length”."),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

# ---------- Guide D (Reception Spr B4 Step 2), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 4 · Step 2 · Compare length"
L["guide_url"] = "https://drive.google.com/file/d/1sVnIGBKpcRucJjDhfDesNv_d9VYVb_PY/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children line up the ends of two things, then say which goes further: “The ___ is longer / shorter than the ___.”</p>
<div class="dnm"><b>Do not miss:</b> line up the ends at one start line before you compare.</div>
<h4>Key model</h4><p>Two real ribbons side by side, both left ends on one line; then three in order.</p>
<h4>Avoid</h4><p>Rulers and centimeters. “Big” or “small” for longer or shorter.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: capacity, numbers to 8.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the long ribbon.</li><li>Circle both ends of a worm.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot show the two ends of an object, go back to Explore length: run a finger end to end and pull the string straight.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>longer</b> = goes further</li><li><b>shorter</b> = does not go as far</li><li><b>same length</b> = the ends match</li></ul>
<h4>Teacher words</h4><ul><li>“Line up the ends. Start both here.”</li><li>“Which is longer? How do you know?”</li><li>“Which is shorter? How do you know?”</li></ul>
<h4>Routine</h4><p>Line up the ends, look which goes further, say “longer than”, then say it the other way: “shorter than”.</p>
<h4>Resources</h4><p>Ribbons of different lengths and colors, pencils, wool, scissors, multilink cubes, a table edge or tape start line.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Two ribbons on a start line: the blue goes further, so it is longer.</li><li>Two pencils not lined up: “Not fair yet. Line up the ends first.”</li></ol>
<h4>Watch for</h4><ul><li><b>Compares without lining up:</b> “Start both ends here first.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Shorter ribbon, longer pencil, two ribbons the same length, then order three ribbons from longest to shortest.</p>
<h4>Watch for</h4><ul><li><b>Says “big”:</b> “It goes further. It is longer.”</li><li><b>Thinks a wide ribbon is longer:</b> “Look at the ends, not how wide.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Real ribbons, pencils and cubes on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: line up the ends, say “longer than / shorter than”. Leave same length (★★) and drawing a longer worm (★★★) until comparing two is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child lines up a pencil and a ribbon, then says: “The ribbon is longer than the pencil.”</li><li>Show two equal ribbons: “What do you notice?” (“They are the same length.”)</li></ul>
<h4>Show call</h4><p>Show two strips of paper with the ends not lined up. “Can we tell which is longer yet? What must we do first?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is longer than the ___.” “The ___ is shorter than the ___.” “They are the same length.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 4 Step 2 slides and adult-led ideas (draw worms, cut wool worms and measure them with cubes, order ribbons), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at full and empty, and counting to 8.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Let children point before they circle. Help: a real cup of water; touch and count the apples.")
for p, g in zip(L["prereq"], [
    _gd(intro="Which ribbon is long?",
        steps=["Look at both ribbons.", "Find the one that goes far.", "Circle the long ribbon."],
        tools=[BARS(3, 7, "red", "blue")],
        point="Long goes a long way from end to end. Short stops soon.", say="“Which ribbon is long? How do you know?”", ell="Gesture: hands wide apart for long, close for short.",
        tier2="Give two real ribbons, one very long and one very short.",
        watch="Circling the short one. Response: “Run your finger along it, end to end. Which one goes a long way?”"),
    _gd(intro="A worm has two ends. Find them.",
        steps=["Put a finger on one end.", "Run your finger to the other end.", "Circle both ends."],
        tools=[{"k": "cube"}],
        point="Length goes from one end to the other end. To compare length we look at the ends.", say="“Show me both ends. Where does the worm start and stop?”", ell="Point and say: “end ... end.”",
        tier2="Hold a real piece of wool straight; touch each end.",
        watch="Circling the middle. Response: “The end is where it stops. Follow it to the end.”",
        stuck="Gate: if a child cannot show the two ends, go back to Explore length before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find longer and shorter.",
                       point="Line up the ends; the one that goes further is longer.",
                       ell="Pre-teach 3 words: longer (hands far apart), shorter (hands close), same length (hands match).",
                       student="“The ___ is longer than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use a table edge as the start line. Real ribbons in two very different lengths first.")
for p, g in zip(L["ido"], [
    _gd(intro="Two ribbons start at the same line. Which is longer?",
        steps=["Point to the start line.", "Run a finger along each ribbon.", "Find the one that goes further.", "Say: “The blue ribbon is longer than the green ribbon.”"],
        tools=[BARS(9, 6, "blue", "green")],
        point="With the ends lined up, the one that goes further is longer: the blue ribbon goes further.", say="“Both start here. Which goes further? So which is longer?”",
        student="“The blue ribbon is longer than the green ribbon.”", ell="Point to the end that goes further, then say the stem.",
        tier2="Lay two real ribbons on a tape line.", watch="Saying “bigger”. Response: “Bigger can mean many things. It goes further. It is longer.”"),
    _gd(intro="The pencils do not start at the same place.",
        steps=["Look at the left ends: they do not match.", "Slide the red pencil back to the start.", "Look which goes further.", "Say: “The blue pencil is longer.”"],
        tools=[BARS(8, 5, "blue", "red")],
        point="We line up the ends before we compare. If one starts further along, it can look longer when it is not.", say="“Is it fair? Why do we line up the ends first?”",
        student="“Line up the ends.”", ell="Gesture: two flat hands meeting at one line.",
        tier2="Use real pencils and push both against a book.", watch="Choosing the red pencil because it reaches further right. Response: “It started further along. Start both here first. Now look.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Which ribbon is shorter?",
        steps=["Check the ends are lined up.", "Find the one that does not go as far.", "Say: “The pink ribbon is shorter than the green ribbon.”", "Say it the other way: green is longer."],
        tools=[BARS(5, 9, "pink", "green")],
        point="Shorter does not go as far. If pink is shorter, green is longer: say it both ways.", say="“Which is shorter? How do you know? So the green ribbon is ...?”", student="“The pink ribbon is shorter than the green ribbon.”",
        ell="Frame: “The ___ is shorter than the ___.”", tier2="Forced choice: “Is it this one or this one?”",
        watch="Only saying “longer”. Response: “If green is longer, pink is ...? Shorter.”"),
    _gd(intro="Which pencil is longer?",
        steps=["Line up the ends on the table edge.", "Look which goes further.", "Say: “The red pencil is longer than the blue pencil.”"],
        tools=[BARS(5, 8, "blue", "red")],
        point="Line up the ends, then the pencil that goes further is longer: the red pencil.", say="“Which goes further? How do you know?”", student="“The red pencil is longer than the blue pencil.”",
        ell="Choral, then partner: say the stem.", tier2="Hold the two real pencils side by side for the child.",
        watch="Looking at color, not length. Response: “Color does not change length. Look at the ends.”"),
    _gd(intro="What do you notice about these two ribbons?",
        steps=["Line up one end.", "Run a finger to the other end.", "Both ends match.", "Say: “They are the same length.”"],
        tools=[BARS(7, 7, "yellow", "purple")],
        point="When both ends match, they are the same length: neither goes further.", say="“What do you notice? How do you know they are the same?”", student="“They are the same length.”",
        ell="Gesture: two hands level.", tier2="Lay one real ribbon on top of the other.",
        watch="Saying one is longer because of its color. Response: “Look, both ends match. Neither goes further.”"),
    _gd(intro="Put the three ribbons in order, longest to shortest.",
        steps=["Line up the ends.", "Find the longest: pink.", "Find the shortest: blue.", "Put green in the middle."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "pink", "value": 9}, {"label": "green", "value": 6}, {"label": "blue", "value": 4}], "unit": "cubes"}],
        point="Order three: compare two at a time with the ends lined up. The one that goes furthest is the longest.", say="“Which is the longest? Which is the shortest? How do you know?”", student="“The pink ribbon is the longest.”",
        ell="Point and say: longest, shortest.", tier2="Compare two first, then add the third.",
        watch="Ordering by color or by where they lie. Response: “Line up the ends, then look at the other ends.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Two worms start at the line. Which is longer?",
        steps=["Check the start line.", "Find the worm that goes further.", "Circle it."],
        tools=[BARS(9, 5, "pink", "orange"), {"k": "cube"}],
        point="The longer worm goes further from end to end.", ell="Frame: “The pink worm is longer.”", tier2="Give two real wool worms to lay on a line.",
        tell="“Look at the ends. Which goes further?”",
        watch="Circling the shorter one. Response: “Run your finger along each. Which goes further?”"),
    _gd(intro="Which pencil is shorter?",
        steps=["Check the start line.", "Find the pencil that does not go as far.", "Circle it."],
        tools=[BARS(8, 4, "green", "purple")],
        point="The shorter pencil stops first: it does not go as far.", ell="Frame: “The purple pencil is shorter.”", tier2="Forced choice with two real pencils.",
        tell="“Shorter does not go as far.”",
        watch="Circling the longer one (it is the first word they know). Response: “Shorter. Which one stops first?”"),
    _gd(intro="Three ribbons. Two are the same length.",
        steps=["Look at the ends of all three.", "Find two whose ends match.", "Circle those two."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 7}, {"label": "blue", "value": 5}, {"label": "green", "value": 7}], "unit": "cubes"}],
        point="★★ Two ribbons are the same length when both ends match.", ell="Frame: “The red and the green are the same length.”", tier2="Cover the blue ribbon; compare the other two.",
        tell="“Both ends match.”",
        watch="Circling two next to each other. Response: “Do the ends match? Look at both ends.”"),
    _gd(intro="Draw a worm longer than the yellow worm.",
        steps=["Start at the line.", "Draw past the end of the yellow worm.", "Say: “My worm is longer.”"],
        tools=[BARS(4, 8, "yellow", "my worm"), {"k": "cube"}],
        point="★★★ A longer worm starts at the same line and goes further.", ell="Frame: “My worm is longer than the yellow worm.”", tier2="Cut a real piece of wool longer than a yellow strip.",
        tell="“Start at the line. Go further.”",
        watch="Starting the worm somewhere else. Response: “Start at the line, like the yellow worm, so it is fair.”", reveals="Can make a length longer than a given one. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Line up the ends. Which is longer?",
        steps=["Line up the ends.", "Look which goes further.", "Circle it.", "Say: “The ribbon is longer than the pencil.”"],
        tools=[BARS(5, 8, "pencil", "ribbon")],
        point="Line up the ends, then compare: the one that goes further is longer.", reveals="Lines up the ends and says the stem; spots two equal ribbons. Note who compares without lining up.",
        ell="Frame: “The ___ is longer than the ___.”", tier2="Allow real objects on a start line.",
        watch="Comparing without lining up. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[0], _E[1], w.position("cat", "in", "box", "front", when="last term")])
