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
        tools=[{"k": "numbertrack", "from": 1, "to": 4}, {"k": "cube"}],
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
