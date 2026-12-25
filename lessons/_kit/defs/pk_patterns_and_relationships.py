"""PK4 · Patterns and relationships (WRM Reception Summer Block 6 Step 2).
Sources: the teaching slides (children compare number rods: "4 of my blocks measure the same as one of your blocks",
"My block is double the length of your block", "6 of my blocks measure the same as one of your blocks"; Your turn: how
many yellow blocks measure the same as one purple block? Find a block that is double the length of another; how could
they check?), the step page (notes and guidance, key questions "How do you know?", "How can we check?", "Is there another
answer?", adult-led learning: number rods, construction blocks and stairs, planning the last day of school, large-scale
problems outside) and its Guide D teaching guide. All pictures are redrawn; rod colors are our own (1 cream, 2 red,
3 light green, 4 purple, 5 yellow, 6 dark green, 8 brown)."""
import svg
from lessons import _gd
from defs._pk_a import frame, numcards, balance
from defs._pk_b10 import V, rods, scene, side, stack, caption, opts

F = lambda s: frame(s, pad=10)


def _rods(rows, u=44, **k):
    return rods(rows, u=u, **k)


L = dict(
    id="PK_Patterns_and_relationships", warm_h=30, check_h=46,
    tools=["numbertrack", "cube", "counters"],
    grade="PK4",
    title="Patterns and relationships",
    ican="I can find how many small rods measure the same as a long rod.",
    ccss="",
    wrm="WRM Reception · Summer Block 6 · Step 2",
    warm_domains=["Position", "Mass"],
    prereq=[
        dict(q=f'Circle the <b>longer</b> rod.{V(_rods([[5], [3]], u=46, gap=60))}', a="the top rod (the yellow rod)", slide="Circle the longer rod."),
        dict(q=f'Circle the 2 rods that are the <b>same</b> length.{V(_rods([[4], [2], [4]], u=46))}', a="the top rod and the bottom rod (both purple)",
             slide="Circle the 2 rods that are the same length."),
    ],
    intro=dict(
        vocab=[("measure the same as", "the ends match"), ("double", "2 the same make 1"), ("check", "line up and count again")],
        svg=_rods([[4], [1, 1, 1, 1]], u=60),
        rule="Line the rods up at the same start. Then count.",
        stem="___ small rods measure the same as 1 long rod.",
    ),
    ido=[
        dict(prompt="Count the small rods. Match 1 purple rod.", svg=_rods([[4], [1, 1, 1, 1]], u=80),
             a="4. “4 small rods measure the same as 1 purple rod.”",
             notes="Put a purple rod down. Line up small cream rods under it from the same start (the blue line). SAY: 'The ends match.' "
                   "Count the small rods: 1, 2, 3, 4. SAY: '4 small rods measure the same as 1 purple rod.' Children say it with you."),
        dict(prompt="Compare 2 red rods and 1 purple rod.", svg=_rods([[4], [2, 2]], u=80),
             a="The purple rod is double the length of the red rod.",
             notes="Line up 2 red rods under the purple rod. Count: 2. SAY: 'Double means 2 the same make 1. The purple rod is double the length of the red rod.' "
                   "Children hold 2 red rods and 1 purple rod and check the ends match."),
    ],
    wedo=[
        dict(prompt="Count the small rods. Match 1 green rod.", svg=_rods([[6], [1, 1, 1, 1, 1, 1]], u=64),
             a="6. “6 small rods measure the same as 1 dark green rod.”",
             notes="A child lines up small rods under the dark green rod, from the blue line. Count together: 6. ASK: 'How do you know?' "
                   "(the ends match) All say: '6 small rods measure the same as 1 dark green rod.'"),
        dict(prompt="Find the longer rod.", svg=rods([[5], [3]], u=64, offsets=[0, 3]),
             a="Not fair: the rods do not start at the same place. Line them up: the yellow rod is longer.",
             notes="Show the rods with different starts. ASK: 'The green rod looks longer. Is it fair?' (no) A child moves the green rod back to the same start. "
                   "ASK: 'Which is longer now?' (the yellow rod) SAY: 'Line them up at the same start. Then check.'"),
        dict(prompt="Count the red rods. Match 1 green rod.", svg=_rods([[6], [2, 2, 2]], u=64),
             a="3. “3 red rods measure the same as 1 dark green rod.”",
             notes="ASK: 'How many red rods do we need?' Take guesses. A child lines them up: 1, 2, 3. The ends match. "
                   "ASK: 'How can we check?' Line them up again and count. ASK: 'Is there another answer?' (6 small rods also match)"),
        dict(prompt="Find the missing rod in the stairs.", svg=_rods([[1], [2], [(3, "ghost")], [4], [5]], u=56, gap=10),
             a="the light green rod (3). Each step is 1 longer.",
             notes="Build stairs with rods 1, 2, 4, 5 from the same start, leaving a gap. ASK: 'Which rod goes here? How do you know?' "
                   "A child tries rods until one fits: the light green rod. ASK: 'Is there another answer?' (a cream rod and a red rod also make 3)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the small rods. Circle the number.", svg=stack(_rods([[3], [1, 1, 1]], u=80), numcards([2, 3, 4], w=64, h=76, fs=50, gap=22, write=False), gap=18, write=True),
             a="3"),
        dict(stars=1, prompt="Circle the small rods that match the long rod.", svg=_rods([[4], [1, 1, 1], [1, 1, 1, 1]], u=70, gap=30),
             a="the bottom row (4 small rods)"),
        dict(stars=2, prompt="Circle the rod that is double the red rod.", svg=_rods([[2], [3], [4], [5]], u=56, gap=26),
             a="the purple rod (the third rod: 2 red rods measure the same)"),
        dict(stars=3, prompt="Draw red rods to match the long rod.", svg=_rods([[6], [2, (2, "ghost"), (2, "ghost")]], u=44, gap=24),
             a="2 more red rods drawn; 3 red rods measure the same as the long rod"),
    ],
    exit=[
        dict(wide=True, prompt="Count the red rods. Match the brown rod.", svg=_rods([[8], [2, 2, 2, 2]], u=56), work="",
             a="4. “4 red rods measure the same as 1 brown rod.” Check: line up and count again."),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the tree next to the house.{V(scene([("house", .25, .4, 100), ("tree", .52, .4, 84), ("tree", .82, .74, 84), ("pond", .3, .8, 100)], W=360, H=260))}',
         a="the tree in the middle, at the top (next to the house)", slide="Circle the tree next to the house.", strand="Position", when="last week", calc=False),
    dict(q=f'Circle the <b>lighter</b> one.{V(balance("feather", "brick", heavy="right"))}', a="the feather (its side is up)",
         slide="Circle the lighter one.", strand="Mass", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will compare rods."

# ---------- Guide D (Reception Sum B6 Step 2), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 6 · Step 2 · Patterns and relationships"
L["guide_url"] = "https://drive.google.com/file/d/13emi9Nw3AGj17UIFVZKLoiVyeUxH18FS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Lengths are related: some small rods measure the same as one long rod, and one rod can be double another: “___ small rods measure the same as 1 long rod.”</p>
<div class="dnm"><b>Do not miss:</b> line the rods up at the same start before anyone counts.</div>
<h4>Key model</h4><p>Number rods lined up from one start line (the blue line on the pictures).</p>
<h4>Avoid</h4><p>Rulers and centimeters. The words “times” and ×. Stopping at one answer: ask “Is there another answer?”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: next to on a map, lighter.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Which rod is longer?</li><li>Find 2 rods of the same length.</li></ul>
<div class="dnm"><b>Gate:</b> if a child compares by one end or overlaps rods, model a shared start line before any counting.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>measure the same as</b> = the ends match</li><li><b>double</b> = 2 the same make 1</li><li><b>check</b> = line up and count again</li></ul>
<h4>Teacher words</h4><ul><li>“How many of your rods measure the same as one of mine?”</li><li>“Can you find a rod that is double another?”</li><li>“How do you know? How can we check?”</li><li>“Is there another answer?”</li></ul>
<h4>Routine</h4><p>Line it up, count it, say it, check it.</p>
<h4>Resources</h4><p>Number rods (a set per pair), a start line (a ruler edge or tape on the table, no numbers), construction blocks for stairs. Book: Ants Rule: The Long and Short of It.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Line small rods under a purple rod from the same start: 4.</li><li>2 red rods under the purple rod: double.</li><li>Say each sentence together.</li></ol>
<h4>Watch for</h4><ul><li><b>Guesses without lining up:</b> “Put them along it and count. How do you know?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>6 small rods match 1 dark green rod, a fair start, 3 red rods match 1 dark green rod, stairs with a missing rod.</p>
<h4>Watch for</h4><ul><li><b>Double means 1 more:</b> “Double means 2 the same. 2 red rods make 1 purple rod.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Real rods on every table: children build it before they circle or draw.</p>
<h4>Skip if overloaded</h4><p>Protect: line up, count, say how many small rods. Leave double (★★) and the ★★★ drawing until “how many fit” is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>“How many red rods measure the same as the brown rod?” Child lines up and counts: 4.</li><li>“Show me a rod that is double another. How do you know?”</li></ul>
<h4>Show call</h4><p>Hold up 1 long rod and a pile of small rods. “How many small rods measure the same as this one? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“___ small rods measure the same as 1 long rod.” “My rod is double the length of your rod.” “I know because I lined them up and counted.”</p>
<h4>Support</h4><p>Real rods to line up on the picture before circling.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 6 Step 2 slides and adult-led ideas (comparing number rods, construction blocks and stairs, planning the last day of school, large problems outside).</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.",
    steps=["Read each box aloud.", "Children point first.", "Then they circle.", "Check the answers together."],
    point="Warm-up is review, not new learning. Box 1 is easier. Box 2 is harder.",
    tier2="Put a toy tree beside a toy house. Hold a real feather and a real brick.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the longer rod.",
        steps=["Check the rods start at the same line.", "Look at the other ends.", "Circle the longer rod."],
        tools=[{"k": "numbertrack", "from": 1, "to": 5}],
        point="Line up the starts. Then the end that sticks out further shows the longer rod.", say="“Which rod is longer? How do you know?”", ell="Frame: “The yellow rod is longer.”",
        tier2="Give 2 real rods to line up on the table edge.",
        watch="Looking at the start only. Response: “The starts match. Look at the other end.”"),
    _gd(intro="In this problem we find 2 rods that are the same length.",
        steps=["Look at the 3 rods.", "Find 2 with ends that match.", "Circle both."],
        tools=[{"k": "numbertrack", "from": 1, "to": 4}],
        point="Same length means both ends match when the starts line up.", say="“Which 2 are the same length? How do you know?”", ell="Frame: “These 2 are the same length.”",
        tier2="Put one real rod on top of another to check.",
        watch="Circling by color only. Response: “Check the ends. Do they match?”",
        stuck="Gate: if a child compares by one end, model a start line with real rods first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn: measure the same as, double, check.", point="Line the rods up at the same start. Then count.",
                       ell="Pre-teach 3 words: measure the same as (slide a finger along both: the ends match), double (2 hands together make 1 long), check (line up again).",
                       student="“___ small rods measure the same as 1 long rod.” Rehearse: choral, partner, on your own.",
                       tier2="Give real rods and a start line on the table.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we match small rods to a purple rod.",
        steps=["Put the purple rod at the start line.", "Line up small rods under it.", "Stop when the ends match.", "Count: 4."],
        tools=[{"k": "numbertrack", "from": 1, "to": 4}, {"k": "objects", "kind": "cube", "n": 4, "color": "yellow"}],
        point="Small rods in a line, with no gaps, can measure the same as a long rod: the ends match.", say="“How many small rods measure the same?”", student="“4 small rods measure the same as 1 purple rod.”",
        ell="Slide a finger along both rods: “The ends match.”", tier2="Child places each small rod while the class counts.",
        watch="Leaving gaps between the small rods. Response: “Push them together. No gaps.”"),
    _gd(intro="In this problem we learn double: 2 red rods make 1 purple rod.",
        steps=["Line up 2 red rods under the purple rod.", "Check the ends match.", "Say: “The purple rod is double the red rod.”"],
        tools=[{"k": "numbertrack", "from": 1, "to": 4}],
        point="Double means 2 the same. 2 red rods end to end match 1 purple rod exactly.", say="“Double means 2 the same. Do 2 red rods match it? How do you know?”", student="“My rod is double the length of your rod.”",
        ell="Gesture: 2 hands side by side, then 1 long arm.", tier2="Give 2 red rods and 1 purple rod to hold and match.",
        watch="Calling any longer rod double. Response: “Do 2 red rods match it exactly?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we match small rods to a green rod.",
        steps=["Line up small rods from the start line.", "Stop when the ends match.", "Count: 6.", "Say the sentence."],
        tools=[{"k": "numbertrack", "from": 1, "to": 6}],
        point="Count the small rods that fill the long rod, end to end, with the ends matching.", say="“How do you know?”", student="“6 small rods measure the same as 1 dark green rod.”",
        ell="Frame: “___ small rods measure the same as 1 ___ rod.”", tier2="Touch and count each small rod. Then slide a finger along both: the ends match.",
        watch="Counting the long rod too. Response: “Count only the small rods.”"),
    _gd(intro="In this problem we check if it is fair.",
        steps=["Look at the starts: not the same.", "Move the green rod back to the start.", "Look at the ends.", "Say which is longer."],
        tools=[{"k": "numbertrack", "from": 1, "to": 5}],
        point="A fair compare needs the same start. If one rod starts further on, it only looks longer.", say="“Is it fair? How can we check?”", student="“Line them up. The yellow rod is longer.”",
        ell="Thumbs up for fair, thumbs down for not fair.", tier2="Push both rods against a book edge.",
        watch="Saying the green rod is longer. Response: “Start them at the same place. Check again.”"),
    _gd(intro="In this problem we match red rods to a green rod.",
        steps=["Guess first.", "Line up red rods from the start line.", "Count: 3.", "Check: line up and count again."],
        tools=[{"k": "numbertrack", "from": 1, "to": 6}],
        point="Red rods are longer than the small rods before, so we need fewer of them.", say="“Is there another answer? Why do we need fewer red rods?”", student="“3 red rods measure the same as 1 dark green rod.”",
        ell="Frame: “3 red rods measure the same as ___.”", tier2="Give exactly 4 red rods; one will be left over.",
        watch="Saying 6 (from the last problem). Response: “These are red rods. Line them up and count.”"),
    _gd(intro="In this problem we make stairs and find the missing rod.",
        steps=["Look at the stairs: 1, 2, gap, 4, 5.", "Each step is 1 longer.", "Try rods in the gap.", "The light green rod fits."],
        tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [3]}],
        point="The rods make a staircase: each one is 1 longer than the one before.", say="“Which rod goes here? Is there another answer?”", student="“The light green rod fits. A cream rod and a red rod fit too.”",
        ell="Count the steps: 1, 2, 3, 4, 5.", tier2="Hold the rod next to the 2 and the 4 to check.",
        watch="Putting the yellow rod in. Response: “Is it longer than 4? It goes between 2 and 4.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the small rods.",
        steps=["Check the ends match.", "Count the small rods: 3.", "Circle 3."],
        tools=[{"k": "numbertrack", "from": 1, "to": 4}],
        point="Count only the small rods. Together, end to end, they match the long rod.", ell="Frame: “3 small rods measure the same as 1 long rod.”", tier2="Build it with real rods first.",
        tell="“Count only the small rods.”",
        watch="Circling 4 (counting the long rod). Response: “Count the small ones.”"),
    _gd(intro="In this problem we find the small rods that match the long rod.",
        steps=["Look at the long rod.", "Look at each row of small rods.", "Find the row with ends that match.", "Circle it."],
        tools=[{"k": "numbertrack", "from": 1, "to": 4}],
        point="Measure the same as: the small rods start and stop where the long rod does. No gaps.", ell="Frame: “4 small rods measure the same.”", tier2="Lay real small rods on the long rod.",
        tell="“Check the ends.”",
        watch="Circling the row of 3. Response: “Do the ends match? Is there a gap?”"),
    _gd(intro="In this problem we find the rod that is double the red rod.",
        steps=["Look at the red rod at the top.", "Think: 2 red rods.", "Find the rod that 2 red rods match.", "Circle it."],
        tools=[{"k": "numbertrack", "from": 1, "to": 5}],
        point="★★ Double: 2 red rods end to end match the purple rod exactly.", ell="Frame: “The purple rod is double the red rod.”", tier2="Give 2 real red rods to lay along each choice.",
        tell="“Double means 2 the same.”",
        watch="Circling the rod of 3 (just longer). Response: “Do 2 red rods match it? Check.”"),
    _gd(intro="In this problem we draw red rods to match the long rod.",
        steps=["Look at the 1 red rod.", "Draw red rods in the dashed spaces.", "Count the red rods: 3."],
        tools=[{"k": "numbertrack", "from": 1, "to": 6}],
        point="★★★ Draw red rods end to end until the ends match the long rod. Then count them.", ell="Frame: “3 red rods measure the same as the long rod.”", tier2="Build it with real rods, then draw.",
        tell="“Start where the long rod starts. Stop where it stops.”",
        watch="Drawing past the end. Response: “Stop where the long rod stops.”", reveals="Shows that 3 red rods measure the same as a rod of 6."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we match red rods to the brown rod.",
        steps=["Line up red rods from the start line.", "Stop when the ends match.", "Count: 4.", "Check: line up and count again."],
        tools=[{"k": "numbertrack", "from": 1, "to": 8}],
        point="Find and check a length relationship.", reveals="Lines up, counts 4 and checks. Then: shows a double and says how they know.",
        ell="Frame: “4 red rods measure the same as 1 brown rod.”", tier2="Allow real rods.",
        watch="Counting without lining up. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[1], _E[0], w.count("duck", 9, [8, 9, 10], when="last term")])

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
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


_RC = {1: "#efe3c2", 2: "red", 3: "green", 4: "purple", 5: "yellow", 6: "#2e7d32", 8: "brown"}
_RN = {1: "small rod", 2: "red rod", 3: "light green rod", 4: "purple rod", 5: "yellow rod", 6: "dark green rod", 8: "brown rod"}
UM = lambda *lens, **k: {"k": "unitmeasure", "mode": "length", "unit": "cubes",
                         "items": [{"name": _RN[n], "len": n, "color": _RC[n]} for n in lens], **k}
CB = lambda n, col="red": {"k": "objects", "kind": "cube", "n": n, "color": col}
_add26(L, {
    "prereq": [
        _S(["Put a yellow rod and a light green rod on the table.", "Push both ends against a book.", "Look at the other ends: the yellow rod sticks out."],
           ["Point to the blue start line.", "Slide a finger to the end of each rod."], "“Same start. The yellow rod goes further, so it is longer.”", [UM(5, 3)]),
        _S(["Give 3 rods: purple, red, purple.", "Lay one rod on top of another.", "The 2 purple rods match end to end."],
           ["Point to the start of each rod.", "Point to each end. Which 2 ends match?"], "“Same start and same end: the same length.”", [UM(4, 2, 4)]),
    ],
    "ido": [
        _S(["Put a purple rod on the start line.", "Put small rods under it, no gaps.", "Stop at the end. Count: 1, 2, 3, 4."],
           ["Point to each small rod and count.", "Slide a finger along both rods: the ends match."],
           "“4 small rods fill the purple rod. 4 small rods measure the same as 1 purple rod.”", [UM(4, 1, units=True), CB(4, "yellow")]),
        _S(["Hold 2 red rods and 1 purple rod.", "Put the 2 red rods end to end under the purple rod.", "Check the ends match."],
           ["Point to red rod 1, then red rod 2.", "Trace the purple rod above them: same length."],
           "“2 red rods the same make 1 purple rod. The purple rod is double the red rod.”", [UM(4, 2, 2)]),
    ],
    "wedo": [
        _S(["Put a dark green rod on the start line.", "Put small rods under it, no gaps.", "Count: 1 to 6."],
           ["Touch each small rod and count.", "Check the ends match."], "“6 small rods measure the same as 1 dark green rod.”", [UM(6, 1, units=True), CB(6, "yellow")]),
        _S(["Put the yellow rod on the start line.", "Put the green rod 3 steps further on.", "Push the green rod back to the start. Compare again."],
           ["Point to the 2 starts: not the same.", "Picture both at the blue line: the yellow rod is longer."],
           "“A fair compare has the same start. Now the yellow rod is longer.”", [UM(5, 3, aligned=False)]),
        _S(["Put a dark green rod on the start line.", "Put red rods under it, end to end.", "Count: 1, 2, 3."],
           ["Point to each red rod and count.", "Check the ends match."], "“Red rods are longer than small rods, so we need fewer: 3.”", [UM(6, 2, 2, 2)]),
        _S(["Build stairs with rods 1, 2, 4, 5 from one start.", "Try rods in the gap.", "The light green rod fits: 1 longer than 2."],
           ["Point along the stairs: 1, 2, ?, 4, 5.", "Each step is 1 longer. Count: 3."], "“Each step is 1 longer. After 2 comes 3.”",
           [{"k": "numbertrack", "from": 1, "to": 5, "hide": [3]}, UM(2, 3, 4)]),
    ],
    "youdo": [
        _S(["Put a light green rod on the table.", "Put small rods under it, no gaps.", "Count: 1, 2, 3."],
           ["Touch each small rod in the picture.", "Count them: 3. Circle 3."], "“3 small rods measure the same as the long rod.”", [UM(3, 1, units=True)]),
        _S(["Put a purple rod on the table.", "Make a row of 3 small rods and a row of 4.", "Check which row matches the ends."],
           ["Slide a finger along each row.", "The row of 4 stops where the long rod stops."], "“The ends must match, with no gap: 4 small rods.”", [UM(4, 1, units=True), CB(4, "yellow")]),
        _S(["Hold 2 red rods end to end.", "Lay them next to each rod.", "They match the purple rod."],
           ["Point to the red rod. Think: 2 of them.", "Find the rod that is 2 red rods long."], "“Double means 2 the same. 2 red rods make the purple rod.”", [UM(2, 2, 4)]),
        _S(["Put a dark green rod on the table.", "Put red rods under it until the ends match.", "Count the red rods: 3."],
           ["Draw a red rod in each dashed space.", "Count all the red rods: 3."], "“Start where the long rod starts. Stop where it stops: 3 red rods.”", [UM(6, 2, 2, 2)]),
    ],
    "exit": [
        _S(["Put a brown rod on the start line.", "Put red rods under it, end to end.", "Count: 1, 2, 3, 4."],
           ["Point to each red rod and count.", "Check the ends match."], "“4 red rods measure the same as 1 brown rod.”", [UM(8, 2, 2, 2, 2)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Circle or say the last number: 6."],
          point="The last number we say tells how many: 6.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 6}],
          support=_S(["Put a counter on each dot.", "Move each counter as you count: 1 to 6."], ["Point to each dot.", "Check off each dot as you count."],
                     "“One number for each dot. The last number is how many.”", [{"k": "dotcards", "n": 6}, {"k": "counters", "n": 6, "color": "red"}])),
    _gd26(intro="In this box we find the lighter one.", steps=["Look at the balance.", "Find the side that is up.", "Circle the feather."],
          point="The heavier thing pushes its side down, so the lighter one goes up.", ell="Frame: “The feather is lighter.”",
          tier2="Hold a real feather and a real brick, one in each hand.", watch="Circling the brick. Response: “Which side is up? Up is lighter.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube"]}],
          support=_S(["Hold a feather in one hand, a brick in the other.", "Put them on a balance. The brick side goes down."], ["Point to the low side: heavy.", "Point to the high side: lighter."],
                     "“Down is heavier. Up is lighter.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube"]}])),
    _gd26(intro="In this box we find the tree next to the house.", steps=["Find the house.", "Find a tree beside it.", "Circle that tree."],
          point="Next to means right beside, with nothing in between.", ell="Frame: “The tree is next to the house.”",
          tier2="Stand next to a child. Say “I am next to you.”", watch="Circling the far tree. Response: “Is it beside the house?”",
          tools=[{"k": "position", "obj": "teddy", "hide": True}],
          support=_S(["Put a toy house and 2 toy trees on the table.", "Put one tree right beside the house."], ["Put a finger on the house.", "Slide to the tree that touches it."],
                     "“Next to means right beside.”", [{"k": "position", "obj": "teddy"}])),
    _gd26(intro="In this box we count ducks.", steps=["Touch each duck once.", "Count: 1 to 9.", "Circle 9."],
          point="The last number we say is how many: 9.", ell="Frame: “There are 9 ducks.”", tier2="Put a counter on each duck, then count the counters.",
          watch="Circling 10. Response: “Touch each duck once. Count again.”", tools=[{"k": "objects", "kind": "fish", "n": 9}, {"k": "tenframe", "count": 9}],
          support=_S(["Put a counter on each duck.", "Move the counters to a ten frame.", "Count: 9. 1 box is empty."], ["Point to each duck.", "Check off each one as you count."],
                     "“9 ducks: the ten frame has 1 empty box.”", [{"k": "tenframe", "count": 9}, {"k": "numcards", "from": 8, "to": 10}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Rods: numrods (planned: the lesson's colored rods, small rods end to end under a long rod,
# doubles, the staircase), unitmeasure (built: line the ends up, measure in cubes) and cube trains of the same lengths.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
RD, CU = bt.RD, bt.CU
U = lambda *items, **k: bt.UM(list(items), mode="length", unit="cubes", **k)
MT = lambda long, small, name, color: [RD([long], [[small] * (long // small)], units=True), U((name, long, color), (f"{long // small} small rods", long, "yellow"), units=True), CU(*([small] * (long // small)))]
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(6, "dice"), bt.CM(6, "counter", "line")], [o("warm", 1), bt.BAL(["leaf"], ["leaf"])],
             [bt.TV([[1, 1, "house"], [2, 1, "tree"], [0, 0, "tree"]], cols=3, rows=2, view="side", words=True), o("warm", 2)],
             [bt.CM(9, "duck", "scatter"), o("warm", 3, 1), o("warm", 3, 0)]],
    "prereq": [[RD([5, 3]), U(("yellow rod", 5, "yellow"), ("other rod", 3, "green")), bt.ML(5, 3, "rod", mode="lengths")],
               [RD([4, 3, 4]), U(("top rod", 4, "purple"), ("middle rod", 3, "green"), ("bottom rod", 4, "purple"))]],
    "ido": [MT(4, 1, "purple rod", "purple"), [RD([4], [[2, 2]]), U(("purple rod", 4, "purple"), ("2 red rods", 4, "red"), units=True), CU(2, 2)]],
    "wedo": [MT(6, 1, "dark green rod", "green"), [RD([5, 4], aligned=False), U(("yellow rod", 5, "yellow"), ("purple rod", 4, "purple"), aligned=False), bt.ML(5, 4, "rod", mode="lengths", spread="tricky")],
             MT(6, 2, "dark green rod", "green"), [RD(stairs=True, rods=[1, 2, 3, 4, 5], hide=[3]), CU(1, 2, 3, 4, 5), bt.NT(1, 5, hide=[3])]],
    "youdo": [[RD([3], [[1, 1, 1]], units=True), CU(3), bt.NT(1, 4)], MT(4, 1, "long rod", "purple"),
              [RD([2, 4], [[2, 2]]), U(("red rod", 2, "red"), ("purple rod", 4, "purple"), units=True), CU(2, 4)], MT(6, 2, "long rod", "green")],
    "exit": [[RD([8], [[2, 2, 2, 2]], units=True), CU(2, 2, 2, 2), bt.NT(1, 8)]],
})
_sst(L, {
    "warm": [(bt.CT(6), o("warm", 0)), (o("warm", 1), o("warm", 1)), (o("warm", 2), bt.TV([[1, 1, "house"], [2, 1, "tree"], [0, 0, "tree"]], cols=3, rows=2, view="above")), (o("warm", 3, 1), o("warm", 3, 0))],
    "prereq": [(RD([5, 3]), U(("yellow rod", 5, "yellow"), ("other rod", 3, "green"))), (RD([4, 3, 4]), U(("top rod", 4, "purple"), ("bottom rod", 4, "purple")))],
    "ido": [(RD([4], [[1, 1, 1, 1]], units=True), CU(1, 1, 1, 1)), (RD([4], [[2, 2]]), CU(2, 2))],
    "wedo": [(RD([6], [[1] * 6], units=True), CU(6)), (RD([5, 4], aligned=False), U(("yellow rod", 5, "yellow"), ("purple rod", 4, "purple"))),
             (RD([6], [[2, 2, 2]]), CU(2, 2, 2)), (RD(stairs=True, rods=[1, 2, 3, 4, 5], hide=[3]), CU(1, 2, 3, 4, 5))],
    "youdo": [(RD([3], [[1, 1, 1]], units=True), CU(3)), (RD([4], [[1, 1, 1, 1]]), CU(1, 1, 1, 1)), (RD([2, 4], [[2, 2]]), CU(2, 4)), (RD([6], [[2, 2, 2]]), CU(2, 2, 2))],
    "exit": [(RD([8], [[2, 2, 2, 2]], units=True), CU(2, 2, 2, 2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the feather (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube']}),
        dict(mode='point', prompt='Point to the tree next to the house.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the tree in the middle, at the top (next to the house)', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'countmat', 'n': 9, 'kind': 'duck', 'layout': 'scatter'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the longer rod.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top rod (the yellow rod)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'yellow rod', 'len': 5, 'color': 'yellow'}, {'name': 'other rod', 'len': 3, 'color': 'green'}], 'unit': 'cubes'}),
        dict(mode='point', prompt='Point to the 2 rods that are the same length.', choices=['top', 'middle', 'bottom'], answer='top', answers=['top', 'bottom'], at=['top', 'bottom'], correct_when='Points to the top rod and the bottom rod (both purple)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top rod', 'len': 4, 'color': 'purple'}, {'name': 'middle rod', 'len': 3, 'color': 'green'}, {'name': 'bottom rod', 'len': 4, 'color': 'purple'}], 'unit': 'cubes'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “4 small rods measure the same as 1 purple rod.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'purple rod', 'len': 4, 'color': 'purple'}, {'name': '4 small rods', 'len': 4, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
        dict(mode='say', prompt='Tell me what you see.', frame='The ___ is ___.', correct_when='Says it (or points while the adult says it): The purple rod is double the length of the red rod.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'purple rod', 'len': 4, 'color': 'purple'}, {'name': '2 red rods', 'len': 4, 'color': 'red'}], 'unit': 'cubes', 'units': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6. “6 small rods measure the same as 1 dark green rod.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'dark green rod', 'len': 6, 'color': 'green'}, {'name': '6 small rods', 'len': 6, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the longer rod.', correct_when='Points to Not fair: the rods do not start at the same place. Line them up: the yellow rod is longer.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'yellow rod', 'len': 5, 'color': 'yellow'}, {'name': 'purple rod', 'len': 4, 'color': 'purple'}], 'unit': 'cubes', 'aligned': False}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “3 red rods measure the same as 1 dark green rod.”', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'dark green rod', 'len': 6, 'color': 'green'}, {'name': '3 small rods', 'len': 6, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the missing rod in the stairs.', correct_when='Points to the light green rod (3). Each step is 1 longer.', tool={'k': 'cube', 'towers': [1, 2, 3, 4, 5]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'cube', 'towers': [3]}),
        dict(mode='point', prompt='Point to the small rods that match the long rod.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom row (4 small rods)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'long rod', 'len': 4, 'color': 'purple'}, {'name': '4 small rods', 'len': 4, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the rod that is double the red rod.', answer=3, at=3, correct_when='Points to the purple rod (the third rod: 2 red rods measure the same)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'red rod', 'len': 2, 'color': 'red'}, {'name': 'purple rod', 'len': 4, 'color': 'purple'}], 'unit': 'cubes', 'units': True}),
        dict(mode='build', prompt='Use cubes to show red rods to match the long rod.', correct_when='Builds it: 2 more red rods drawn; 3 red rods measure the same as the long rod', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'long rod', 'len': 6, 'color': 'green'}, {'name': '3 small rods', 'len': 6, 'color': 'yellow'}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “4 red rods measure the same as 1 brown rod.” Check: line up and ...', tool={'k': 'cube', 'towers': [2, 2, 2, 2]}),
    ],
})
