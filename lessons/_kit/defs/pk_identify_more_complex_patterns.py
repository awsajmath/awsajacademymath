"""PK4 · Identify more complex patterns (Spring Block 6, Step 5).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 5: the teaching slides (action pattern cards to say,
copy and spot: clap and click patterns, head and clap patterns), the step page (notes and guidance on ABC, ABCD, AABB,
AAB, ABB and ABBA patterns, key questions, sentence stems, adult-led activities: Pattern Fish, AAB and ABB patterns,
action patterns such as clap, jump, jump and head, head, shoulders, sound patterns such as "stomp, dinosaur, dinosaur,
stomp") and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, choose, dice
from defs._pk_b6 import acts, objs, beads, solid3, row_fit, numcards
from defs._pk_b2 import train

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)
RED, BLUE = "#d62828", "#2f8fd8"

L = dict(
    id="PK_Identify_more_complex_patterns", warm_h=30, check_h=46,
    tools=["cube", "counters"],
    grade="PK4",
    title="Identify more complex patterns",
    ican="I can find the part of a pattern that repeats.",
    ccss="",
    wrm="WRM Reception · Spring Block 6 · Step 5",
    warm_domains=["Number", "Shape"],
    prereq=[
        dict(q=f'Red, blue, red, blue ... What comes next? Circle it.{V(stack(train([RED, BLUE, RED, BLUE, RED, BLUE], s=48), side(train([RED], s=56), train([BLUE], s=56), gap=60), gap=18))}',
             a="red", slide="Red, blue, red, blue ... What comes next?"),
        dict(q=f'Circle the part that repeats.{V(objs(["apple", "banana"] * 3, s=56, gap=10))}', a="apple, banana", slide="Circle the part that repeats."),
    ],
    intro=dict(
        vocab=[("pattern", "the same things again and again"), ("repeat", "happen again"), ("the part that repeats", "the bit we say again")],
        svg=acts(["clap", "clap", "stamp"] * 2, s=70, ring=3),
        rule="A pattern has a part that repeats again and again.",
        stem="I can see a pattern. The part that repeats is ___.",
    ),
    ido=[
        dict(prompt="What pattern can you see? Copy the pattern.", svg=acts(["clap", "clap", "stamp"] * 3, s=70, gap=10),
             a="clap, clap, stamp. “The part that repeats is clap, clap, stamp.”",
             notes="Do it slowly, pointing to each card: 'clap, clap, stamp; clap, clap, stamp ...' Children copy. "
                   "SAY: 'What part happens again?' Loop the first 3 cards with your hand: 'clap, clap, stamp.'"),
        dict(prompt="What pattern can you see? Copy the pattern.", svg=acts(["clap", "stamp", "stamp"] * 3, s=70, gap=10),
             a="clap, stamp, stamp. “The part that repeats is clap, stamp, stamp.”",
             notes="ASK: 'Is it the same as before?' (no: 1 clap and 2 stamps) Children copy, saying it aloud. "
                   "SAY: 'Clap, stamp, stamp: that part repeats again and again.'"),
    ],
    wedo=[
        dict(prompt="What pattern can you see? Which part repeats?", svg=acts(["head", "jump", "stamp"] * 3, s=70, gap=10),
             a="head, jump, stamp: every one is different",
             notes="Children do it together: hands on head, jump, stamp. ASK: 'Are any the same?' (no, all different) "
                   "SAY: 'The part that repeats is head, jump, stamp.' A child loops it with a finger on the board."),
        dict(prompt="What pattern can you see? Which part repeats?", svg=acts(["clap", "clap", "jump", "jump"] * 2, s=70, gap=10),
             a="clap, clap, jump, jump",
             notes="Children copy: 'clap, clap, jump, jump ...' ASK: 'Is the part that repeats clap, jump?' (no: clap, clap, jump, jump) "
                   "Say it slowly and count: 4 in the part that repeats."),
        dict(prompt="Stomp, dinosaur, dinosaur, stomp! What do you hear?", svg=acts(["stamp", "clap", "clap", "stamp"] * 2, s=70, gap=10),
             a="stamp, clap, clap, stamp: it starts and ends the same",
             notes="Sing: 'Stomp, dinosaur, dinosaur, stomp.' Children stamp for 'stomp' and clap for 'dinosaur'. "
                   "SAY: 'Stamp, clap, clap, stamp: it starts and ends with a stamp. Then it starts again.'"),
        dict(prompt="Pattern Fish: which part repeats?", svg=objs(["fish", "star", "flower", "duck"] * 2, s=70, gap=10),
             a="fish, star, flower, duck",
             notes="Read Pattern Fish. Point and say the objects together. ASK: 'When does the fish come again?' "
                   "A child loops fish, star, flower, duck. SAY: 'The part that repeats has 4 things.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the part that repeats.", svg=objs(["duck", "duck", "fish"] * 3, s=64, gap=10),
             a="duck, duck, fish (the first 3)"),
        dict(stars=1, wide=True, prompt="What comes next? Circle it.", svg=stack(objs(["ball", "car", "car"] * 2 + ["ball"], s=64, gap=10, blanks=1), side(F(objs(["ball"], s=64)), F(objs(["car"], s=64)), gap=60), gap=18),
             a="car"),
        dict(stars=2, wide=True, prompt="What comes next? Circle it.", svg=stack(objs(["apple", "banana", "pear"] * 2 + ["apple", "banana"], s=60, gap=10, blanks=1),
                                                                      side(F(objs(["apple"], s=60)), F(objs(["banana"], s=60)), F(objs(["pear"], s=60)), gap=40), gap=18),
             a="pear"),
        dict(stars=3, wide=True, prompt="Find the mistake. Circle it.", svg=objs(["star", "star", "flower", "star", "star", "flower", "star", "flower", "flower"], s=60, gap=10),
             a="the flower in place 8 (it should be a star: star, star, flower)"),
    ],
    exit=[
        dict(wide=True, prompt="Copy my pattern, then keep it going. Show me the part that repeats.", svg=acts(["clap", "clap", "stamp"] * 2, s=70, gap=10, blanks=3), work="",
             a="clap, clap, stamp; the part that repeats is clap, clap, stamp"),
    ],
)
L["warm4"] = [
    dict(q=f'How many dots? Circle it.{V(side(dice(6, s=110), numcards([5, 6, 7], w=58, h=70, fs=44), gap=30))}', a="6",
         slide="How many dots?", strand="Number", when="last term", calc=False),
    dict(q=f'Circle the shape that stacks.{V(row_fit([solid3("sphere", 110, "red"), solid3("cube", 110, "yellow")], cw=100, ch=100, gap=60))}', a="the cube",
         slide="Circle the shape that stacks.", strand="Shape: 3-D", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find the part of a pattern that repeats."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B6 Step 5), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 5 · Identify more complex patterns"
L["guide_url"] = "https://drive.google.com/file/d/19Rycssx0BclElybJbjK-CTT5qcGvHevQ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A pattern has a part that repeats, longer than AB: clap, clap, stamp; head, jump, stamp. Children say: “I can see a pattern. The part that repeats is ___.”</p>
<div class="dnm"><b>Do not miss:</b> say the whole part that repeats, not only the first 2.</div>
<h4>Key model</h4><p>Say-it action and sound patterns (clap, clap, stamp) and real objects in a line.</p>
<h4>Avoid</h4><p>Asking children to name letter labels (AAB, ABB). Abstract patterns with no objects or actions.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (count the dots), box 2 is harder (the shape that stacks). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Continue an AB pattern: red, blue, red, blue.</li><li>Find the part that repeats in apple, banana.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot continue red, blue, red, blue, rebuild AB patterns with cubes before longer ones.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pattern</b> = the same things again and again</li><li><b>repeat</b> = happen again</li><li><b>the part that repeats</b> = the bit we say again (loop it with your hand)</li></ul>
<h4>Teacher words</h4><ul><li>“What do you notice?”</li><li>“What pattern can you see or hear?”</li><li>“Which part repeats? Show me.”</li></ul>
<h4>Resources</h4><p>Action cards (clap, stamp, jump, hands on head), real objects in 2 to 4 kinds, cubes, the book Pattern Fish, a drum.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Clap, clap, stamp: copy it, loop the part that repeats.</li><li>Clap, stamp, stamp: what is different?</li></ol>
<h4>Watch for</h4><ul><li><b>Reads clap, clap, stamp as clap, stamp:</b> “Say it with me: clap, clap, stamp.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Head, jump, stamp (all different); clap, clap, jump, jump; stomp, dinosaur, dinosaur, stomp; Pattern Fish (4 things).</p>
<h4>Watch for</h4><ul><li><b>Copies only the last item:</b> point along the part that repeats: “Where does it start again?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and say the pattern together first. Objects or cubes on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: say the pattern, loop the part that repeats. Offer “Is the next one a ball or a car?” Leave the mistake (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, say it or act it)</h4><ul><li>“Copy my pattern: clap, clap, stamp ... then keep it going.”</li><li>“Show me the part that repeats.” (clap, clap, stamp)</li></ul>
<h4>Show call</h4><p>Lay out a pattern with one mistake. “Is this pattern right? How do you know? Fix it.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see / hear a pattern.” “The part that repeats is ___.” “It is the same / different because ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 6 Step 5 slides and adult-led ideas (action patterns, sound patterns, Pattern Fish), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: counting dots (last term) and shapes that stack (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: touch each dot; stack 2 real cubes.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we say what comes next.",
        steps=["Say the colors: red, blue, red, blue ...", "Blue was last.", "Next is red.", "Circle red."],
        tools=[{"k": "cube"}, {"k": "counters", "n": 6, "color": "red"}],
        point="Continue a simple AB pattern.", say="“Red, blue, red, blue ... what comes next?”", ell="Frame: “Red comes next.”",
        tier2="Build it with real cubes and add the next one.",
        watch="Saying blue. Response: “Say it with me. What comes after blue?”",
        stuck="Gate: if a child cannot continue AB, rebuild AB patterns with cubes first."),
    _gd(intro="In this problem we find the part that repeats.",
        steps=["Say it: apple, banana, apple, banana ...", "What happens again? Apple, banana.", "Circle apple and banana."],
        tools=[{"k": "counters", "n": 6, "color": "red"}],
        point="A pattern has a part that repeats.", say="“Which part happens again?”", ell="Loop it with your hand: “repeat”.",
        tier2="Point to each fruit as you say it.",
        watch="Circling one apple. Response: “Say the part that happens again: apple, banana.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: pattern, repeat, the part that repeats.", point="A pattern has a part that repeats again and again.",
                       ell="Pre-teach 3 words: pattern (point along the cards), repeat (do it again), the part that repeats (loop it with your hand).",
                       student="“I can see a pattern. The part that repeats is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Do every pattern with your body before looking at cards.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we copy clap, clap, stamp.",
        steps=["Point and say each card.", "Children copy: clap, clap, stamp.", "Ask: “What part happens again?”", "Loop clap, clap, stamp."],
        tools=[{"k": "cube"}],
        point="A part that repeats can be 3 long: clap, clap, stamp.", say="“What do you notice?”",
        student="“The part that repeats is clap, clap, stamp.”",
        ell="Choral: say it while doing it.", tier2="Hold the child's hands for the claps.",
        watch="Saying clap, stamp. Response: “Say it with me: clap, clap, stamp.”"),
    _gd(intro="In this problem we copy clap, stamp, stamp.",
        steps=["Say and do each card.", "Is it the same as before? No.", "1 clap and 2 stamps.", "Loop clap, stamp, stamp."],
        tools=[{"k": "cube"}],
        point="Clap, stamp, stamp is a different pattern.", say="“What is the same? What is different?”",
        student="“The part that repeats is clap, stamp, stamp.”",
        ell="Frame: “It is different because ___.”", tier2="Use 2 colors of cubes: 1 red, 2 blue.",
        watch="Mixing it up with clap, clap, stamp. Response: “Look again. How many claps?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we do head, jump, stamp.",
        steps=["Do each action together.", "Are any the same? No.", "Loop head, jump, stamp.", "Say it again and again."],
        tools=[{"k": "cube"}],
        point="A part that repeats can have all different things.", say="“Which part repeats? Show me.”",
        student="“The part that repeats is head, jump, stamp.”",
        ell="Name each action as you do it.", tier2="Use 3 colors of cubes for the 3 actions.",
        watch="Starting again after head, jump. Response: “Keep going: head, jump, stamp.”"),
    _gd(intro="In this problem we do clap, clap, jump, jump.",
        steps=["Do it together.", "Is the part clap, jump? No.", "Count: clap, clap, jump, jump: 4.", "Loop the 4."],
        tools=[{"k": "cube"}],
        point="A part that repeats can be 4 long: clap, clap, jump, jump.", say="“Is the part that repeats clap, jump?”",
        student="“The part that repeats is clap, clap, jump, jump.”",
        ell="Frame: “The part that repeats is ___.”", tier2="Build it with cubes: 2 red, 2 blue.",
        watch="Saying clap, jump. Response: “Say it slowly. How many claps?”"),
    _gd(intro="In this problem we hear stomp, dinosaur, dinosaur, stomp.",
        steps=["Sing it together.", "Stamp for stomp, clap for dinosaur.", "It starts and ends with a stamp.", "Then it starts again."],
        tools=[{"k": "cube"}],
        point="Some patterns start and end the same: stamp, clap, clap, stamp.", say="“What pattern can you hear?”",
        student="“I can hear a pattern: stamp, clap, clap, stamp.”",
        ell="Sing it 3 times; join in.", tier2="Use a drum: bang, tap, tap, bang.",
        watch="Thinking it ends after one stamp. Response: “Listen: it starts again.”"),
    _gd(intro="In this problem we find the part that repeats in a fish pattern.",
        steps=["Say each picture.", "When does the fish come again?", "Loop fish, star, flower, duck.", "Say: “4 things repeat.”"],
        tools=[{"k": "cube"}],
        point="A part that repeats can have 4 different things.", say="“When does the fish come again?”",
        student="“The part that repeats is fish, star, flower, duck.”",
        ell="Point and name each picture.", tier2="Use 4 colors of cubes.",
        watch="Looping only fish, star. Response: “Does the fish come next? No. Keep going.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the part that repeats.",
        steps=["Say it: duck, duck, fish ...", "When does it start again?", "Circle duck, duck, fish."],
        tools=[{"k": "cube"}],
        point="Find the part that repeats.", ell="Frame: “The part that repeats is ___.”", tier2="Use cubes: 2 yellow, 1 orange.",
        tell="“Say it out loud first.”",
        watch="Circling duck, fish. Response: “Say it again: duck, duck, fish.”"),
    _gd(intro="In this problem we say what comes next.",
        steps=["Say it: ball, car, car, ball, car, car, ball ...", "What comes after ball?", "Circle car."],
        tools=[{"k": "cube"}],
        point="Continue a pattern with 3 in the part that repeats.", ell="Frame: “The car comes next.”", tier2="Forced choice: “Ball or car?”",
        tell="“Say the pattern, then say the next one.”",
        watch="Circling ball. Response: “After ball comes ... car, car.”"),
    _gd(intro="In this problem we say what comes next.",
        steps=["Say it: apple, banana, pear ...", "Apple, banana was last.", "Next is pear.", "Circle pear."],
        tools=[{"k": "cube"}],
        point="★★ Continue a pattern with 3 different things.", ell="Frame: “The pear comes next.”", tier2="Use 3 colors of cubes.",
        tell="“Say it all from the start.”",
        watch="Circling apple. Response: “Say it again: apple, banana, ...?”"),
    _gd(intro="In this problem we find the mistake.",
        steps=["Say it: star, star, flower ...", "Check each part: star, star, flower.", "Find the one that is wrong.", "Circle it."],
        tools=[{"k": "cube"}],
        point="★★★ Notice and correct an error in a pattern.", ell="Frame: “This is wrong. It should be ___.”",
        tier2="Build the right pattern with cubes under it.",
        tell="“Say it part by part.”",
        watch="Circling the last flower. Response: “Check: star, star, flower. Which one does not fit?”", reveals="Spots an error using the part that repeats. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we copy clap, clap, stamp and keep it going.",
        steps=["Copy: clap, clap, stamp.", "Keep it going: clap, clap, stamp.", "Show the part that repeats."],
        tools=[{"k": "cube"}],
        point="Copy and continue a 3-long pattern; find the part that repeats.",
        reveals="Continues clap, clap, stamp and shows the whole part that repeats. Note who only does clap, stamp.",
        ell="Frame: “The part that repeats is ___.”", tier2="Allow cards to point at.",
        watch="Repeating only clap, stamp. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.count("apple", 9, [8, 9, 10], when="last month"), w.position("ball", "under", "table", "on", when="last term")])
