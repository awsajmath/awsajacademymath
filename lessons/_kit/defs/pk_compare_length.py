"""PK4 · Compare length (Spring Block 4, Step 2).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 2: the teaching slides (which ribbon is longest when
the ends are not lined up; which ribbon or pencil is longer / shorter; ribbons and pencils the same length; order ribbons
from longest to shortest), the step page (key questions, sentence stems, adult-led ideas: draw worms longer and shorter,
cut wool worms and measure them with cubes, order ribbons) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, lengths, measured, heights, container, choose, numcards, line_of, side, stack, frame, one,
                         wbox, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)

_UC = ["red", "blue", "yellow", "green", "orange", "purple", "pink"]


def RIB(*its, **kw):
    """Measure with units (length): one strip per thing [(name, cubes), ...], left ends lined up unless aligned=False."""
    return {"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": True,
            "items": [{"name": n, "len": v, "color": next((c for c in _UC if c in n), _UC[i])} for i, (n, v) in enumerate(its)], **kw}

L = dict(
    id="PK_Compare_length", warm_h=30, check_h=46,
    tools=["cube", "unitmeasure", "counters"],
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
             a="the purple ribbon. “The ribbon is longer than the pencil.”"),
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
        tools=[RIB(("red ribbon", 3), ("blue ribbon", 7))],
        point="Long goes a long way from end to end. Short stops soon.", say="“Which ribbon is long? How do you know?”", ell="Gesture: hands wide apart for long, close for short.",
        tier2="Give two real ribbons, one very long and one very short.",
        watch="Circling the short one. Response: “Run your finger along it, end to end. Which one goes a long way?”"),
    _gd(intro="A worm has two ends. Find them.",
        steps=["Put a finger on one end.", "Run your finger to the other end.", "Circle both ends."],
        tools=[RIB(("green worm", 8))],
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
        tools=[RIB(("green ribbon", 6), ("blue ribbon", 10))],
        point="With the ends lined up, the one that goes further is longer: the blue ribbon goes further.", say="“Both start here. Which goes further? So which is longer?”",
        student="“The blue ribbon is longer than the green ribbon.”", ell="Point to the end that goes further, then say the stem.",
        tier2="Lay two real ribbons on a tape line.", watch="Saying “bigger”. Response: “Bigger can mean many things. It goes further. It is longer.”"),
    _gd(intro="The pencils do not start at the same place.",
        steps=["Look at the left ends: they do not match.", "Slide the red pencil back to the start.", "Look which goes further.", "Say: “The blue pencil is longer.”"],
        tools=[RIB(("blue pencil", 8), ("red pencil", 6), aligned=False)],
        point="We line up the ends before we compare. If one starts further along, it can look longer when it is not.", say="“Is it fair? Why do we line up the ends first?”",
        student="“Line up the ends.”", ell="Gesture: two flat hands meeting at one line.",
        tier2="Use real pencils and push both against a book.", watch="Choosing the red pencil because it reaches further right. Response: “It started further along. Start both here first. Now look.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Which ribbon is shorter?",
        steps=["Check the ends are lined up.", "Find the one that does not go as far.", "Say: “The pink ribbon is shorter than the green ribbon.”", "Say it the other way: green is longer."],
        tools=[RIB(("pink ribbon", 5), ("green ribbon", 9))],
        point="Shorter does not go as far. If pink is shorter, green is longer: say it both ways.", say="“Which is shorter? How do you know? So the green ribbon is ...?”", student="“The pink ribbon is shorter than the green ribbon.”",
        ell="Frame: “The ___ is shorter than the ___.”", tier2="Forced choice: “Is it this one or this one?”",
        watch="Only saying “longer”. Response: “If green is longer, pink is ...? Shorter.”"),
    _gd(intro="Which pencil is longer?",
        steps=["Line up the ends on the table edge.", "Look which goes further.", "Say: “The red pencil is longer than the blue pencil.”"],
        tools=[RIB(("blue pencil", 5), ("red pencil", 8))],
        point="Line up the ends, then the pencil that goes further is longer: the red pencil.", say="“Which goes further? How do you know?”", student="“The red pencil is longer than the blue pencil.”",
        ell="Choral, then partner: say the stem.", tier2="Hold the two real pencils side by side for the child.",
        watch="Looking at color, not length. Response: “Color does not change length. Look at the ends.”"),
    _gd(intro="What do you notice about these two ribbons?",
        steps=["Line up one end.", "Run a finger to the other end.", "Both ends match.", "Say: “They are the same length.”"],
        tools=[RIB(("yellow ribbon", 7), ("purple ribbon", 7))],
        point="When both ends match, they are the same length: neither goes further.", say="“What do you notice? How do you know they are the same?”", student="“They are the same length.”",
        ell="Gesture: two hands level.", tier2="Lay one real ribbon on top of the other.",
        watch="Saying one is longer because of its color. Response: “Look, both ends match. Neither goes further.”"),
    _gd(intro="Put the three ribbons in order, longest to shortest.",
        steps=["Line up the ends.", "Find the longest: pink.", "Find the shortest: blue.", "Put green in the middle."],
        tools=[RIB(("green ribbon", 7), ("pink ribbon", 10), ("blue ribbon", 4))],
        point="Order three: compare two at a time with the ends lined up. The one that goes furthest is the longest.", say="“Which is the longest? Which is the shortest? How do you know?”", student="“The pink ribbon is the longest.”",
        ell="Point and say: longest, shortest.", tier2="Compare two first, then add the third.",
        watch="Ordering by color or by where they lie. Response: “Line up the ends, then look at the other ends.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Two worms start at the line. Which is longer?",
        steps=["Check the start line.", "Find the worm that goes further.", "Circle it."],
        tools=[RIB(("pink worm", 10), ("orange worm", 5))],
        point="The longer worm goes further from end to end.", ell="Frame: “The pink worm is longer.”", tier2="Give two real wool worms to lay on a line.",
        tell="“Look at the ends. Which goes further?”",
        watch="Circling the shorter one. Response: “Run your finger along each. Which goes further?”"),
    _gd(intro="Which pencil is shorter?",
        steps=["Check the start line.", "Find the pencil that does not go as far.", "Circle it."],
        tools=[RIB(("green pencil", 9), ("purple pencil", 5))],
        point="The shorter pencil stops first: it does not go as far.", ell="Frame: “The purple pencil is shorter.”", tier2="Forced choice with two real pencils.",
        tell="“Shorter does not go as far.”",
        watch="Circling the longer one (it is the first word they know). Response: “Shorter. Which one stops first?”"),
    _gd(intro="Three ribbons. Two are the same length.",
        steps=["Look at the ends of all three.", "Find two whose ends match.", "Circle those two."],
        tools=[RIB(("red ribbon", 8), ("blue ribbon", 5), ("green ribbon", 8))],
        point="★★ Two ribbons are the same length when both ends match.", ell="Frame: “The red and the green are the same length.”", tier2="Cover the blue ribbon; compare the other two.",
        tell="“Both ends match.”",
        watch="Circling two next to each other. Response: “Do the ends match? Look at both ends.”"),
    _gd(intro="Draw a worm longer than the yellow worm.",
        steps=["Start at the line.", "Draw past the end of the yellow worm.", "Say: “My worm is longer.”"],
        tools=[RIB(("yellow worm", 4), ("my worm", 7))],
        point="★★★ A longer worm starts at the same line and goes further.", ell="Frame: “My worm is longer than the yellow worm.”", tier2="Cut a real piece of wool longer than a yellow strip.",
        tell="“Start at the line. Go further.”",
        watch="Starting the worm somewhere else. Response: “Start at the line, like the yellow worm, so it is fair.”", reveals="Can make a length longer than a given one. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Line up the ends. Which is longer?",
        steps=["Line up the ends.", "Look which goes further.", "Circle it.", "Say: “The ribbon is longer than the pencil.”"],
        tools=[RIB(("orange pencil", 6), ("purple ribbon", 9))],
        point="Line up the ends, then compare: the one that goes further is longer.", reveals="Lines up the ends and says the stem; spots two equal ribbons. Note who compares without lining up.",
        ell="Frame: “The ___ is longer than the ___.”", tier2="Allow real objects on a start line.",
        watch="Comparing without lining up. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[0], _E[1], w.position("cat", "in", "box", "front", when="last term", kind="catbody", s=72)])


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


LINE = "Line up the left ends on a table edge."
_add26(L, {
    "prereq": [
        (None, _S(["Lay a short and a long ribbon on the table.", "Run a finger along each one, end to end."], ["Draw 2 lines: 3 cubes long and 7 cubes long.", "Circle the long line."],
                  "“The blue ribbon goes a long way. It is long.”", [RIB(("red ribbon", 3), ("blue ribbon", 7))])),
        (None, _S(["Pull a piece of wool straight.", "Put a cube on each end."], ["Draw a worm.", "Put a dot on each end."],
                  "“A worm has 2 ends: where it starts and where it stops.”", [RIB(("green worm", 8))])),
    ],
    "ido": [
        (None, _S([LINE, "Run a finger along each ribbon.", "Point to the end that goes further: blue."], ["Draw a start line.", "Draw a strip of 6 cubes and a strip of 10 cubes from it."],
                  "“Same start. The blue ribbon goes further. It is longer.”", [RIB(("green ribbon", 6), ("blue ribbon", 10))])),
        (None, _S(["Put 2 pencils on the table, not lined up.", "Push both against a book.", "Now look: the blue pencil goes further."],
                  ["Draw a start line.", "Draw both pencils from the line.", "Compare the other ends."], "“Line up the ends first. Then it is fair.”",
                  [RIB(("blue pencil", 8), ("red pencil", 6), aligned=False)])),
    ],
    "wedo": [
        (None, _S([LINE, "Find the ribbon that stops first: pink."], ["Draw strips of 5 and 9 cubes from one line.", "Circle the strip that stops first."],
                  "“Pink does not go as far. Pink is shorter. Green is longer.”", [RIB(("pink ribbon", 5), ("green ribbon", 9))])),
        (None, _S([LINE, "Look at the other ends: red goes further."], ["Draw strips of 5 and 8 cubes from one line.", "Circle the longer strip."],
                  "“Same start. The red pencil goes further. It is longer.”", [RIB(("blue pencil", 5), ("red pencil", 8))])),
        (None, _S(["Lay one ribbon on top of the other.", "Line up one end. Look at the other end: they match."], ["Draw 2 strips of 7 cubes from one line.", "Draw a line down at the ends: they meet it."],
                  "“Both ends match. They are the same length.”", [RIB(("yellow ribbon", 7), ("purple ribbon", 7))])),
        (None, _S([LINE, "Find the longest: pink. Find the shortest: blue.", "Lay them in order: pink, green, blue."], ["Draw strips of 10, 7 and 4 cubes from one line.", "Number them 1, 2, 3 from longest."],
                  "“Pink goes furthest. Blue stops first. Longest to shortest: pink, green, blue.”", [RIB(("green ribbon", 7), ("pink ribbon", 10), ("blue ribbon", 4))])),
    ],
    "youdo": [
        (None, _S(["Cut 2 wool worms like the picture.", LINE, "Find the one that goes further: pink."], ["Draw strips of 10 and 5 cubes from one line.", "Circle the longer strip."],
                  "“The pink worm goes further. It is longer.”", [RIB(("pink worm", 10), ("orange worm", 5))])),
        (None, _S(["Lay 2 pencils on the table.", LINE, "Find the one that stops first: purple."], ["Draw strips of 9 and 5 cubes from one line.", "Circle the shorter strip."],
                  "“The purple pencil stops first. It is shorter.”", [RIB(("green pencil", 9), ("purple pencil", 5))])),
        (None, _S(["Lay 3 strips of paper like the ribbons.", LINE, "Find 2 whose other ends match: red and green."], ["Draw a line down at the end of the red ribbon.", "Which other ribbon meets the line? Green."],
                  "“Red and green: both ends match. Same length.”", [RIB(("red ribbon", 8), ("blue ribbon", 5), ("green ribbon", 8))])),
        (None, _S(["Lay a yellow strip of 4 cubes.", "Make a cube worm from the same line. Go past the end: for example 7 cubes."], ["Start your worm at the line.", "Draw past the end of the yellow worm."],
                  "“Same start, goes further: your worm is longer.”", [RIB(("yellow worm", 4), ("my worm", 7))])),
    ],
    "exit": [
        (None, _S(["Give the child a real pencil and a ribbon.", LINE, "Point to the one that goes further: the ribbon."], ["Draw strips of 6 and 9 cubes from one line.", "Circle the longer strip."],
                  "“Same start. The ribbon goes further. The ribbon is longer than the pencil.”", [RIB(("orange pencil", 6), ("purple ribbon", 9))])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 6."],
          point="6 is 5 and 1 more. One number for each dot; the last number is how many.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 6}],
          support=_S(["Put a counter on each dot.", "Move each one as you count: 1 to 6."], ["Draw 6 dots: 5 and 1.", "Check off each dot as you count."],
                     "“5 and 1 more is 6.”", [{"k": "dotcards", "n": 6, "layout": "frame"}, {"k": "fingers", "n": 6}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at the 3 cups.", "Find the cup with water to the top.", "Circle it."],
          point="Full means it cannot hold any more: the water is at the top.", ell="Frame: “This cup is full.” Hand flat at the top for “full”.", tier2="Show a real full cup and an empty cup.",
          watch="Circling the nearly empty cup. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.2, 1, 0]}],
          support=_S(["Fill a real cup to the top.", "Pour some out. Is it still full?"], ["Draw 3 cups.", "Color water to the top of one: full."],
                     "“Full: the water is at the top.”", [{"k": "jug", "scale": False, "jugs": [1, 0.2, 0]}])),
    _gd26(intro="In this box we count the apples.", steps=["Touch each apple.", "Count: 1 to 7.", "Circle 7."],
          point="One number for each apple. The last number is how many: 7.", ell="Frame: “There are 7 apples.”", tier2="Put a counter on each apple.",
          watch="Skipping an apple. Response: “Touch each apple once, left to right.”", tools=[{"k": "objects", "kind": "apple", "n": 7, "color": "red"}],
          support=_S(["Put a counter on each apple.", "Put the counters on a ten frame: 5 and 2."], ["Draw 7 dots.", "Check off each dot as you count."],
                     "“5 and 2 more is 7.”", [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "numcards", "from": 6, "to": 8}])),
    _gd26(intro="In this box we find the cat in the box.", steps=["Look at each picture.", "Find the cat inside the box.", "Circle that picture."],
          point="In means inside: the box is all around the cat.", ell="Frame: “The cat is in the box.”", tier2="Put a toy in, then in front of, a box.",
          watch="Circling the cat in front of the box. Response: “Is the cat inside?”", tools=[{"k": "position", "obj": "teddy", "hide": True}],
          support=_S(["Put a toy cat in a box. Say “in”.", "Put it in front of the box. Say “in front of”."], ["Point to the box in each picture.", "Is the cat inside it?"],
                     "“In means inside.”", [{"k": "position", "obj": "teddy", "hide": True}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_L = lambda *it, units=True, **k: b.UM(*it, mode="length", unit="cubes", units=units, **k)
_LB = lambda *it, **k: [_L(*it, units=False, **k), b.ML(it[0][1], it[1][1], mode="lengths"), b.CT(*[i[1] for i in it])]
_LS = lambda *it, **k: (b.CT(*[i[1] for i in it]), _L(*it, **k))
set_best(L, {
    "warm": [
        [b.DC(6, "frame"), b.FG(6), b.FD(6, "tenframe")],
        [b.JUG(0.2, 1, 0), b.POUR(["cup", "cup", "cup"], [0.2, 1, 0], ask="full")],
        [b.CM(7, "apple", "line"), b.TF(5, 2), b.NC(6, 8)],
        [b.POS("teddy"), b.PS("table", [["cat", "in", "box"]], ask="in")],
    ],
    "prereq": [
        _LB(("red ribbon", 3, "red"), ("blue ribbon", 7, "blue")),
        [_L(("green worm", 8, "green"), units=False), b.CT(8)],
    ],
    "ido": [
        _LB(("green ribbon", 6, "green"), ("blue ribbon", 10, "blue")),
        _LB(("blue pencil", 8, "blue"), ("red pencil", 6, "red"), aligned=False),
    ],
    "wedo": [
        _LB(("pink ribbon", 5, "pink"), ("green ribbon", 9, "green")),
        _LB(("blue pencil", 5, "blue"), ("red pencil", 8, "red")),
        _LB(("yellow ribbon", 7, "yellow"), ("purple ribbon", 7, "purple")),
        [_L(("green ribbon", 7, "green"), ("pink ribbon", 10, "pink"), ("blue ribbon", 4, "blue"), units=False, aligned=False), b.CT(7, 10, 4)],
    ],
    "youdo": [
        _LB(("pink worm", 10, "pink"), ("orange worm", 5, "orange")),
        _LB(("green pencil", 9, "green"), ("purple pencil", 5, "purple")),
        [_L(("red ribbon", 8, "red"), ("blue ribbon", 5, "blue"), ("green ribbon", 8, "green"), units=False), b.ML(8, 8, mode="lengths"), b.CT(8, 5, 8)],
        [_L(("yellow worm", 4, "yellow"), ("my worm", 7, "blue")), b.CT(4, 7), b.ML(4, 7, mode="lengths")],
    ],
    "exit": [
        _LB(("orange pencil", 6, "orange"), ("purple ribbon", 9, "purple")),
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(6, rows=5, color="red"), b.DC(6, "frame")), (b.POUR(["cup"], [1], ask="full"), b.JUG(1, 0.2, 0)), (b.TF(5, 2), b.NC(6, 8)),
             (b.PS("table", [["cat", "in", "box"], ["cat", "in front of", "box"]], ask="in"), b.POS("teddy"))],
    "prereq": [_LS(("red ribbon", 3, "red"), ("blue ribbon", 7, "blue")), _LS(("green worm", 8, "green"))],
    "ido": [_LS(("green ribbon", 6, "green"), ("blue ribbon", 10, "blue")), _LS(("blue pencil", 8, "blue"), ("red pencil", 6, "red"), aligned=False)],
    "wedo": [_LS(("pink ribbon", 5, "pink"), ("green ribbon", 9, "green")), _LS(("blue pencil", 5, "blue"), ("red pencil", 8, "red")),
             _LS(("yellow ribbon", 7, "yellow"), ("purple ribbon", 7, "purple")), _LS(("green ribbon", 7, "green"), ("pink ribbon", 10, "pink"), ("blue ribbon", 4, "blue"))],
    "youdo": [_LS(("pink worm", 10, "pink"), ("orange worm", 5, "orange")), _LS(("green pencil", 9, "green"), ("purple pencil", 5, "purple")),
              _LS(("red ribbon", 8, "red"), ("blue ribbon", 5, "blue"), ("green ribbon", 8, "green")), _LS(("yellow worm", 4, "yellow"), ("my worm", 7, "blue"))],
    "exit": [_LS(("orange pencil", 6, "orange"), ("purple ribbon", 9, "purple"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame'}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 1, 0]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the cat in the box.', answer=2, at=2, correct_when='Points to the second picture (the cat is in the box)', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the long ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the blue ribbon (bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'red ribbon', 'len': 3, 'color': 'red'}, {'name': 'blue ribbon', 'len': 7, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the two ends of the worm.', correct_when='Points to both ends of the worm circled', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'green worm', 'len': 8, 'color': 'green'}], 'unit': 'cubes', 'units': False}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the longer ribbon.', correct_when='Points to the blue ribbon. “The blue ribbon is longer than the green ribbon.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'green ribbon', 'len': 6, 'color': 'green'}, {'name': 'blue ribbon', 'len': 10, 'color': 'blue'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the longer pencil.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the blue pencil (top). Line up the ends first. Then we see the blue pencil is longer.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'blue pencil', 'len': 8, 'color': 'blue'}, {'name': 'red pencil', 'len': 6, 'color': 'red'}], 'unit': 'cubes', 'units': False, 'aligned': False}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the shorter ribbon.', correct_when='Points to the pink ribbon. “The pink ribbon is shorter than the green ribbon.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pink ribbon', 'len': 5, 'color': 'pink'}, {'name': 'green ribbon', 'len': 9, 'color': 'green'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the longer pencil.', correct_when='Points to the red pencil. “The red pencil is longer than the blue pencil.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'blue pencil', 'len': 5, 'color': 'blue'}, {'name': 'red pencil', 'len': 8, 'color': 'red'}], 'unit': 'cubes', 'units': False}),
        dict(mode='say', prompt='Tell me what you see.', frame='The ___ is ___.', correct_when='Says it (or points while the adult says it): They are the same length. Both ends match.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'yellow ribbon', 'len': 7, 'color': 'yellow'}, {'name': 'purple ribbon', 'len': 7, 'color': 'purple'}], 'unit': 'cubes', 'units': False}),
        dict(mode='build', prompt='Order the ribbons: longest to shortest.', correct_when='Builds it: pink (longest), green, blue (shortest)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'green ribbon', 'len': 7, 'color': 'green'}, {'name': 'pink ribbon', 'len': 10, 'color': 'pink'}, {'name': 'blue ribbon', 'len': 4, 'color': 'blue'}], 'unit': 'cubes', 'units': False, 'aligned': False}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the longer worm.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the pink worm (top)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pink worm', 'len': 10, 'color': 'pink'}, {'name': 'orange worm', 'len': 5, 'color': 'orange'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the shorter pencil.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the purple pencil (bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'green pencil', 'len': 9, 'color': 'green'}, {'name': 'purple pencil', 'len': 5, 'color': 'purple'}], 'unit': 'cubes', 'units': False}),
        dict(mode='point', prompt='Point to the 2 ribbons that are the same length.', choices=['top', 'middle', 'bottom'], answer='top', answers=['top', 'bottom'], at=['top', 'bottom'], correct_when='Points to the red ribbon and the green ribbon (top and bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'red ribbon', 'len': 8, 'color': 'red'}, {'name': 'blue ribbon', 'len': 5, 'color': 'blue'}, {'name': 'green ribbon', 'len': 8, 'color': 'green'}], 'unit': 'cubes', 'units': False}),
        dict(mode='build', prompt='Use cubes to show a worm that is longer than this worm.', correct_when='Builds it: a worm drawn from the start line that goes further than the yellow worm', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'yellow worm', 'len': 4, 'color': 'yellow'}, {'name': 'my worm', 'len': 7, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the longer one.', correct_when='Points to the purple ribbon. “The ribbon is longer than the pencil.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'orange pencil', 'len': 6, 'color': 'orange'}, {'name': 'purple ribbon', 'len': 9, 'color': 'purple'}], 'unit': 'cubes', 'units': False}),
    ],
})
