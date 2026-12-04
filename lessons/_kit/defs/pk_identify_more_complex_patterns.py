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
    tools=["patternmaker", "cube", "counters"],
    grade="PK4",
    title="Identify more complex patterns",
    ican="I can find the part of a pattern that repeats.",
    ccss="",
    wrm="WRM Reception · Spring Block 6 · Step 5",
    warm_domains=["Number", "Shape"],
    prereq=[
        dict(q=f'Circle what comes next.{V(stack(train([RED, BLUE, RED, BLUE, RED, BLUE], s=48), side(train([RED], s=56), train([BLUE], s=56), gap=60), gap=18))}',
             a="red", slide="Red, blue, red, blue ... Circle what comes next."),
        dict(q=f'Circle the part that repeats.{V(objs(["apple", "banana"] * 3, s=56, gap=10))}', a="apple, banana", slide="Circle the part that repeats."),
    ],
    intro=dict(
        vocab=[("pattern", "the same things again and again"), ("repeat", "happen again"), ("the part that repeats", "the bit we say again")],
        svg=acts(["clap", "clap", "stamp"] * 2, s=70, ring=3),
        rule="A pattern has a part that repeats again and again.",
        stem="I can see a pattern. The part that repeats is ___.",
    ),
    ido=[
        dict(prompt="Find the pattern. Show the same pattern.", svg=acts(["clap", "clap", "stamp"] * 3, s=70, gap=10),
             a="clap, clap, stamp. “The part that repeats is clap, clap, stamp.”",
             notes="Do it slowly, pointing to each card: 'clap, clap, stamp; clap, clap, stamp ...' Children copy. "
                   "SAY: 'What part happens again?' Loop the first 3 cards with your hand: 'clap, clap, stamp.'"),
        dict(prompt="Find the pattern. Show the same pattern.", svg=acts(["clap", "stamp", "stamp"] * 3, s=70, gap=10),
             a="clap, stamp, stamp. “The part that repeats is clap, stamp, stamp.”",
             notes="ASK: 'Is it the same as before?' (no: 1 clap and 2 stamps) Children copy, saying it aloud. "
                   "SAY: 'Clap, stamp, stamp: that part repeats again and again.'"),
    ],
    wedo=[
        dict(prompt="Find the pattern. Find the part that repeats.", svg=acts(["head", "jump", "stamp"] * 3, s=70, gap=10),
             a="head, jump, stamp: every one is different",
             notes="Children do it together: hands on head, jump, stamp. ASK: 'Are any the same?' (no, all different) "
                   "SAY: 'The part that repeats is head, jump, stamp.' A child loops it with a finger on the board."),
        dict(prompt="Find the pattern. Find the part that repeats.", svg=acts(["clap", "clap", "jump", "jump"] * 2, s=70, gap=10),
             a="clap, clap, jump, jump",
             notes="Children copy: 'clap, clap, jump, jump ...' ASK: 'Is the part that repeats clap, jump?' (no: clap, clap, jump, jump) "
                   "Say it slowly and count: 4 in the part that repeats."),
        dict(prompt="Find the sound pattern: stamp, clap, clap, stamp.", svg=acts(["stamp", "clap", "clap", "stamp"] * 2, s=70, gap=10),
             a="stamp, clap, clap, stamp: it starts and ends the same",
             notes="Sing: 'Stomp, dinosaur, dinosaur, stomp.' Children stamp for 'stomp' and clap for 'dinosaur'. "
                   "SAY: 'Stamp, clap, clap, stamp: it starts and ends with a stamp. Then it starts again.'"),
        dict(prompt="Find the part that repeats.", svg=objs(["fish", "star", "flower", "duck"] * 2, s=70, gap=10),
             a="fish, star, flower, duck",
             notes="Read Pattern Fish. Point and say the objects together. ASK: 'When does the fish come again?' "
                   "A child loops fish, star, flower, duck. SAY: 'The part that repeats has 4 things.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the part that repeats.", svg=objs(["duck", "duck", "fish"] * 3, s=64, gap=10),
             a="duck, duck, fish (the first 3)"),
        dict(stars=1, wide=True, prompt="Circle what comes next.", svg=stack(objs(["ball", "car", "car"] * 2 + ["ball"], s=64, gap=10, blanks=1), side(F(objs(["ball"], s=64)), F(objs(["car"], s=64)), gap=60), gap=18),
             a="car"),
        dict(stars=2, wide=True, prompt="Circle what comes next.", svg=stack(objs(["apple", "banana", "pear"] * 2 + ["apple", "banana"], s=60, gap=10, blanks=1),
                                                                      side(F(objs(["apple"], s=60)), F(objs(["banana"], s=60)), F(objs(["pear"], s=60)), gap=40), gap=18),
             a="pear"),
        dict(stars=3, wide=True, prompt="Find the mistake. Circle it.", svg=objs(["star", "star", "flower", "star", "star", "flower", "star", "flower", "flower"], s=60, gap=10),
             a="the flower in place 8 (it should be a star: star, star, flower)"),
    ],
    exit=[
        # picture fixes (4 Dec): one paper task; no ? boxes (they read as "what comes next"). Copying the pattern is acted, in the teacher note.
        dict(wide=True, prompt="Circle the part that repeats.", svg=acts(["clap", "clap", "stamp"] * 2, s=70, gap=10), work="",
             a="clap, clap, stamp (the first 3 cards)"),
    ],
)
L["warm4"] = [
    dict(q=f'Count the dots. Circle the number.{V(side(dice(6, s=110), numcards([5, 6, 7], w=58, h=70, fs=44), gap=30))}', a="6",
         slide="Count the dots. Circle the number.", strand="Number", when="last term", calc=False),
    dict(q=f'Circle the shape that stacks.{V(row_fit([solid3("sphere", 110, "red"), solid3("cube", 110, "yellow")], cw=100, ch=100, gap=60))}', a="the cube",
         slide="Circle the shape that stacks.", strand="Shape: 3-D", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find the repeat."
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
    "Exit": """<h4>Exit ticket (about 4 minutes, say it or act it)</h4><ul><li>On paper: circle the part that repeats (clap, clap, stamp).</li><li>Then act it: “Copy my pattern: clap, clap, stamp ... then keep it going.”</li></ul>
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
        tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 3, "blanks": 1}],
        point="The part red, blue repeats, so after blue comes red.", say="“Red, blue, red, blue ... what comes next? How do you know?”", ell="Frame: “Red comes next.”",
        tier2="Build it with real cubes and add the next one.",
        watch="Saying blue. Response: “Say it with me. The part is red, blue. What comes after blue?”",
        stuck="Gate: if a child cannot continue AB, rebuild AB patterns with cubes first."),
    _gd(intro="In this problem we find the part that repeats.",
        steps=["Say it: apple, banana, apple, banana ...", "What happens again? Apple, banana.", "Circle apple and banana."],
        tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 3, "blanks": 1}],
        point="A pattern has a part that repeats: apple, banana happens again and again.", say="“Which part happens again? How do you know?”", ell="Loop it with your hand: “repeat”.",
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
        tools=[{"k": "patternmaker", "pattern": "AAB", "items": "colors", "repeats": 3, "blanks": 0}],
        point="A part that repeats can be 3 long: clap, clap, stamp, then it starts again.", say="“What do you notice? What happens again and again?”",
        student="“The part that repeats is clap, clap, stamp.”",
        ell="Choral: say it while doing it.", tier2="Hold the child's hands for the claps.",
        watch="Saying clap, stamp. Response: “Count the claps before each stamp: 2. Say it with me: clap, clap, stamp.”"),
    _gd(intro="In this problem we copy clap, stamp, stamp.",
        steps=["Say and do each card.", "Is it the same as before? No.", "1 clap and 2 stamps.", "Loop clap, stamp, stamp."],
        tools=[{"k": "patternmaker", "pattern": "ABB", "items": "colors", "repeats": 3, "blanks": 0}],
        point="Clap, stamp, stamp is a different pattern, because the part that repeats is different.", say="“What is the same? What is different?”",
        student="“The part that repeats is clap, stamp, stamp.”",
        ell="Frame: “It is different because ___.”", tier2="Use 2 colors of cubes: 1 red, 2 blue.",
        watch="Mixing it up with clap, clap, stamp. Response: “Look again. How many claps before the stamps?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we do head, jump, stamp.",
        steps=["Do each action together.", "Are any the same? No.", "Loop head, jump, stamp.", "Say it again and again."],
        tools=[{"k": "patternmaker", "pattern": "ABC", "items": "colors", "repeats": 3, "blanks": 0}],
        point="A part that repeats can have all different things: head, jump, stamp, then head again.", say="“Which part repeats? How do you know where it starts again?”",
        student="“The part that repeats is head, jump, stamp.”",
        ell="Name each action as you do it.", tier2="Use 3 colors of cubes for the 3 actions.",
        watch="Starting again after head, jump. Response: “Stamp is in the part too. Keep going: head, jump, stamp.”"),
    _gd(intro="In this problem we do clap, clap, jump, jump.",
        steps=["Do it together.", "Is the part clap, jump? No.", "Count: clap, clap, jump, jump: 4.", "Loop the 4."],
        tools=[{"k": "patternmaker", "pattern": "AABB", "items": "colors", "repeats": 2, "blanks": 0}],
        point="A part that repeats can be 4 long: clap, clap, jump, jump.", say="“Is the part that repeats clap, jump? How do you know?”",
        student="“The part that repeats is clap, clap, jump, jump.”",
        ell="Frame: “The part that repeats is ___.”", tier2="Build it with cubes: 2 red, 2 blue.",
        watch="Saying clap, jump. Response: “Say it slowly. How many claps? How many jumps?”"),
    _gd(intro="In this problem we hear stomp, dinosaur, dinosaur, stomp.",
        steps=["Sing it together.", "Stamp for stomp, clap for dinosaur.", "It starts and ends with a stamp.", "Then it starts again."],
        tools=[{"k": "patternmaker", "pattern": "ABBA", "items": "colors", "repeats": 2, "blanks": 0}],
        point="Some parts start and end the same: stamp, clap, clap, stamp. Then the whole part starts again.", say="“What pattern can you hear? Where does it start again?”",
        student="“I can hear a pattern: stamp, clap, clap, stamp.”",
        ell="Sing it 3 times; join in.", tier2="Use a drum: bang, tap, tap, bang.",
        watch="Thinking it ends after one stamp. Response: “Listen: the part is stamp, clap, clap, stamp. Then it starts again.”"),
    _gd(intro="In this problem we find the part that repeats in a fish pattern.",
        steps=["Say each picture.", "When does the fish come again?", "Loop fish, star, flower, duck.", "Say: “4 things repeat.”"],
        tools=[{"k": "patternmaker", "pattern": "ABCD", "items": "objects", "repeats": 2, "blanks": 0}],
        point="A part that repeats can have 4 different things: it ends just before the fish comes again.", say="“When does the fish come again? So where does the part end?”",
        student="“The part that repeats is fish, star, flower, duck.”",
        ell="Point and name each picture.", tier2="Use 4 colors of cubes.",
        watch="Looping only fish, star. Response: “Does the fish come next? No. Keep going until the fish comes again.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the part that repeats.",
        steps=["Say it: duck, duck, fish ...", "When does it start again?", "Circle duck, duck, fish."],
        tools=[{"k": "patternmaker", "pattern": "AAB", "items": "colors", "repeats": 3, "blanks": 0}],
        point="The part that repeats is duck, duck, fish: it ends before the next duck, duck.", ell="Frame: “The part that repeats is ___.”", tier2="Use cubes: 2 yellow, 1 orange.",
        tell="“Say it out loud first.”",
        watch="Circling duck, fish. Response: “Say it again: duck, duck, fish. How many ducks?”"),
    _gd(intro="In this problem we say what comes next.",
        steps=["Say it: ball, car, car, ball, car, car, ball ...", "What comes after ball?", "Circle car."],
        tools=[{"k": "patternmaker", "pattern": "ABB", "items": "colors", "repeats": 2, "blanks": 2}],
        point="The part is ball, car, car. After the ball come 2 cars.", ell="Frame: “The car comes next.”", tier2="Forced choice: “Ball or car?”",
        tell="“Say the pattern, then say the next one.”",
        watch="Circling ball. Response: “After ball comes ... car, car. That is the part.”"),
    _gd(intro="In this problem we say what comes next.",
        steps=["Say it: apple, banana, pear ...", "Apple, banana was last.", "Next is pear.", "Circle pear."],
        tools=[{"k": "patternmaker", "pattern": "ABC", "items": "objects", "repeats": 2, "blanks": 3}],
        point="★★ The part apple, banana, pear repeats. After banana comes pear.", ell="Frame: “The pear comes next.”", tier2="Use 3 colors of cubes.",
        tell="“Say it all from the start.”",
        watch="Circling apple. Response: “Say it again: apple, banana, ...? Pear, every time.”"),
    _gd(intro="In this problem we find the mistake.",
        steps=["Say it: star, star, flower ...", "Check each part: star, star, flower.", "Find the one that is wrong.", "Circle it."],
        tools=[{"k": "patternmaker", "pattern": "AAB", "items": "colors", "repeats": 3, "blanks": 0, "mistake": 8}],
        point="★★★ The part star, star, flower repeats, so one flower in the wrong place breaks it.", ell="Frame: “This is wrong. It should be ___.”",
        tier2="Build the right pattern with cubes under it.",
        tell="“Say it part by part.”",
        watch="Circling the last flower. Response: “Check each part: star, star, flower. Which one does not fit?”", reveals="Spots an error using the part that repeats. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we copy clap, clap, stamp and keep it going.",
        steps=["Say it: clap, clap, stamp, clap, clap, stamp.", "Find the part that repeats: clap, clap, stamp.", "Circle the first 3 cards.", "Then act it and keep it going."],
        tools=[{"k": "patternmaker", "pattern": "AAB", "items": "colors", "repeats": 2, "blanks": 0}],
        point="Copy and continue a 3-long pattern; say the part that repeats.",
        reveals="Continues clap, clap, stamp and shows the whole part that repeats. Note who only does clap, stamp.",
        ell="Frame: “The part that repeats is ___.”", tier2="Allow cards to point at.",
        watch="Repeating only clap, stamp. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.count("apple", 9, [8, 9, 10], when="last month"), w.position("ball", "under", "table", "on", when="last term")])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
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


_PM = lambda pat, rep, bl, items="colors", **k: dict({"k": "patternmaker", "pattern": pat, "items": items, "repeats": rep, "blanks": bl}, **k)
_add26(L, {
    "prereq": [
        _S(["Make a cube train: red, blue, red, blue, red, blue.", "Say the colors as you touch them.", "Add the next cube."], ["Point to each cube and say its color.", "Circle the cube that comes next."],
           "“Red, blue, red, blue ... red comes next.”", [_PM("AB", 3, 1)]),
        _S(["Lay real fruit in a line: apple, banana, apple, banana.", "Pick up the first 2. Say them."], ["Say each picture.", "Draw a ring around apple, banana."],
           "“Apple, banana happens again and again.”", [_PM("AB", 3, 0, "objects")]),
    ],
    "ido": [
        _S(["Do it: clap, clap, stamp.", "Put down a cube for each action: red, red, blue.", "Make the cube train 3 times."], ["Point to each card and say it.", "Loop the first 3 cards."],
           "“Clap, clap, stamp. Then it starts again.”", [_PM("AAB", 3, 0)]),
        _S(["Do it: clap, stamp, stamp.", "Put down cubes: 1 red, 2 blue.", "Copy the cube train 3 times."], ["Point to each card and say it.", "Loop clap, stamp, stamp."],
           "“1 clap, 2 stamps. That part repeats.”", [_PM("ABB", 3, 0)]),
    ],
    "wedo": [
        _S(["Do it together: head, jump, stamp.", "Put down 3 cubes in 3 colors.", "Copy the train again."], ["Point to each card and say it.", "Loop head, jump, stamp."],
           "“Head, jump, stamp. All different. Then head again.”", [_PM("ABC", 3, 0)]),
        _S(["Do it: clap, clap, jump, jump.", "Put down cubes: 2 red, 2 blue.", "Count the cubes in the part: 4."], ["Point to each card and say it.", "Loop the 4 cards that repeat."],
           "“Clap, clap, jump, jump. 4 in the part that repeats.”", [_PM("AABB", 2, 0)]),
        _S(["Stamp, clap, clap, stamp with a drum: bang, tap, tap, bang.", "Put down cubes: blue, red, red, blue."], ["Point to each card as you sing.", "Loop stamp, clap, clap, stamp."],
           "“It starts and ends with a stamp. Then it starts again.”", [_PM("ABBA", 2, 0)]),
        _S(["Lay 4 toys in a line: fish, star, flower, duck.", "Make the line again under it."], ["Point and say each picture.", "Loop from the fish to just before the next fish."],
           "“Fish, star, flower, duck. Then the fish comes again.”", [_PM("ABCD", 2, 0, "objects")]),
    ],
    "youdo": [
        _S(["Make a cube train: yellow, yellow, orange.", "Make it 3 times. Say it."], ["Say each picture.", "Circle the first 3: duck, duck, fish."],
           "“Duck, duck, fish. Then duck, duck again.”", [_PM("AAB", 3, 0)]),
        _S(["Make a cube train: red, blue, blue, red, blue, blue, red.", "Add the next cube."], ["Say each picture.", "Say what comes after the ball."],
           "“Ball, car, car. After the ball comes a car.”", [_PM("ABB", 2, 2)]),
        _S(["Make a cube train in 3 colors: red, yellow, green, red, yellow, green, red, yellow.", "Add the next cube."], ["Say each fruit.", "Say what comes after banana."],
           "“Apple, banana, pear. After banana comes pear.”", [_PM("ABC", 2, 3, "objects")]),
        _S(["Build star, star, flower 3 times with cubes.", "Lay it under the picture.", "Find the one that does not match."], ["Ring each star, star, flower.", "Circle the one that breaks the pattern."],
           "“This should be a star. It is a flower.”", [_PM("AAB", 3, 0, mistake=8)]),
    ],
    "exit": [
        _S(["Do it: clap, clap, stamp.", "Put down cubes: red, red, blue."], ["Point to each card.", "Show the 3 that repeat."],
           "“Clap, clap, stamp. That part repeats.”", [_PM("AAB", 2, 3)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1 to 6.", "Circle 6."],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "numcards", "from": 5, "to": 7}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1 to 6."], ["Point to each dot and count.", "Circle the number you said last."],
                     "“There are 6 dots.”", [{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "counters", "n": 6, "color": "red"}])),
    _gd26(intro="In this box we find the shape that stacks.", steps=["Look at the ball and the cube.", "Which one has flat faces?", "Circle the cube."],
          point="A shape with flat faces stacks. A round shape rolls off.", ell="Frame: “The cube stacks.”", tier2="Try to stack a real ball and a real cube.",
          watch="Circling the ball. Response: “Can we put one ball on top of another? It rolls.”",
          tools=[{"k": "shapes3d", "shapes": ["sphere", "cube"]}],
          support=_S(["Try to stack 2 real balls.", "Try to stack 2 cubes."], ["Point to the flat faces of the cube.", "Circle the cube."],
                     "“The cube has flat faces. It stacks.”", [{"k": "shapes3d", "shapes": ["sphere", "cube"]}])),
    _gd26(intro="In this box we count the apples.", steps=["Touch each apple.", "Count: 1 to 9.", "Circle 9."],
          point="The last number we say is how many apples.", ell="Frame: “There are 9 apples.”", tier2="Put a counter on each apple.",
          watch="Circling 10. Response: “Touch each apple once. What did you say last?”",
          tools=[{"k": "objects", "items": [{"kind": "apple", "n": 9, "color": "red"}]}, {"k": "numcards", "from": 8, "to": 10}],
          support=_S(["Put a counter on each apple.", "Put the counters in a ten frame. Count: 9."], ["Point to each apple and count.", "Circle the number you said last."],
                     "“9 apples. 1 space is empty in the ten frame.”", [{"k": "tenframe", "count": 9}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at the 2 pictures.", "Find the ball below the table top.", "Circle that picture."],
          point="Under means below something. The ball is below the table.", ell="Gesture: hand under the other hand for “under”.", tier2="Put a real ball on and under a table.",
          watch="Circling the ball on the table. Response: “Is it on top or below? Under is below.”",
          tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a real ball on a table, then under it.", "Say where it is each time."], ["Point to the ball in each picture.", "Say “on” or “under”."],
                     "“The ball is under the table.”", [{"k": "position", "obj": "ball", "hide": True}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. More complex patterns: actionpattern (planned) for the clap / stamp / jump patterns of the
# slides, patternmaker (built) for the cubes and pictures with the unit ringed, and the same rule in the other form.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
P, A = bt.PM, bt.AP
_sb(L, {
    "warm": [[o("warm", 0, 0), bt.FD(6, "dice"), o("warm", 0, 1)], [o("warm", 1), bt.CU(3, 3)],
             [bt.CM(9, "apple", "scatter"), o("warm", 2, 0), bt.TF(9)], [o("warm", 3), bt.TV([[1, 1, "table"], [1, 0, "ball"]], cols=3, rows=2, view="side", words=True)]],
    "prereq": [[o("prereq", 0), A("AB", 3, 1)], [o("prereq", 1), P("AB", "colors", 3, 1), A("AB", 3, 1)]],
    "ido": [[A("AAB", 3, show="letters", acts=["clap", "clap", "stamp"]), o("ido", 0)], [A("ABB", 3, show="letters", acts=["clap", "stamp", "stamp"]), o("ido", 1)]],
    "wedo": [[A("ABC", 3, acts=["tap head", "jump", "stamp"]), o("wedo", 0)], [A("AABB", 2, acts=["clap", "clap", "jump", "jump"]), o("wedo", 1)],
             [A("ABBA", 2, acts=["stamp", "clap", "clap", "stamp"]), o("wedo", 2)], [o("wedo", 3), P("ABCD", "colors", 2, 0), A("ABCD", 2)]],
    "youdo": [[P("AAB", "objects", 3, 0), o("youdo", 0), A("AAB", 3)], [P("ABB", "objects", 2, 2), o("youdo", 1), A("ABB", 2, 2)],
              [o("youdo", 2), P("ABC", "colors", 2, 3), A("ABC", 2, 3)], [o("youdo", 3), P("AAB", "objects", 3, 0, mistake=8), A("AAB", 3, mistake=8)]],
    "exit": [[A("AAB", 2, 3, acts=["clap", "clap", "stamp"]), o("exit", 0)]],
})
_sst(L, {
    "warm": [(bt.CT(6), o("warm", 0, 0)), (o("warm", 1), bt.CU(3, 3)), (bt.TF(9), o("warm", 2, 1)), (o("warm", 3), o("warm", 3))],
    "prereq": [(o("prereq", 0), o("prereq", 0)), (o("prereq", 1), P("AB", "colors", 3, 1))],
    "ido": [(A("AAB", 3, acts=["clap", "clap", "stamp"]), o("ido", 0)), (A("ABB", 3, acts=["clap", "stamp", "stamp"]), o("ido", 1))],
    "wedo": [(A("ABC", 3, acts=["tap head", "jump", "stamp"]), o("wedo", 0)), (A("AABB", 2, acts=["clap", "clap", "jump", "jump"]), o("wedo", 1)),
             (A("ABBA", 2, acts=["stamp", "clap", "clap", "stamp"]), o("wedo", 2)), (o("wedo", 3), P("ABCD", "colors", 2, 0))],
    "youdo": [(o("youdo", 0), P("AAB", "objects", 3, 0)), (o("youdo", 1), P("ABB", "objects", 2, 2)), (P("ABC", "colors", 2, 3), o("youdo", 2)), (o("youdo", 3), P("AAB", "objects", 3, 0, mistake=8))],
    "exit": [(A("AAB", 2, 3, acts=["clap", "clap", "stamp"]), o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the shape that stacks.', correct_when='Points to the cube', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'countmat', 'n': 9, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['red', 'blue'], answer='red', correct_when='Points to or taps red: red', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 3, 'blanks': 1}),
        dict(mode='point', prompt='Point to the part that repeats.', correct_when='Points to apple, banana', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 3, 'blanks': 1}),
    ],
    "ido": [
        dict(mode='build', prompt='Show the same pattern.', correct_when='Builds it: clap, clap, stamp. “The part that repeats is clap, clap, stamp.”', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
        dict(mode='build', prompt='Show the same pattern.', correct_when='Builds it: clap, stamp, stamp. “The part that repeats is clap, stamp, stamp.”', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the part that repeats.', correct_when='Points to head, jump, stamp: every one is different', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
        dict(mode='point', prompt='Point to the part that repeats.', correct_when='Points to clap, clap, jump, jump', tool={'k': 'patternmaker', 'pattern': 'AABB', 'items': 'colors', 'repeats': 2, 'blanks': 0}),
        dict(mode='point', prompt='Point to the sound pattern: stamp, clap, clap, stamp.', correct_when='Points to stamp, clap, clap, stamp: it starts and ends the same', tool={'k': 'patternmaker', 'pattern': 'ABBA', 'items': 'colors', 'repeats': 2, 'blanks': 0}),
        dict(mode='point', prompt='Point to the part that repeats.', correct_when='Points to fish, star, flower, duck', tool={'k': 'patternmaker', 'pattern': 'ABCD', 'items': 'objects', 'repeats': 2, 'blanks': 0}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the part that repeats.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to duck, duck, fish (the first 3)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'objects', 'repeats': 3, 'blanks': 0}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to car', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'objects', 'repeats': 2, 'blanks': 2}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to pear', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'objects', 'repeats': 2, 'blanks': 3}),
        dict(mode='point', prompt='Point to the mistake.', correct_when='Points to the flower in place 8 (it should be a star: star, star, flower)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'repeats': 3, 'blanks': 0, 'mistake': 8}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the part that repeats.', correct_when='Points to clap, clap, stamp (the first 3 cards)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'repeats': 2, 'blanks': 0}),
    ],
})
