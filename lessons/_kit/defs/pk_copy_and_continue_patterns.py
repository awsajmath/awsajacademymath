"""PK4 · Copy and continue patterns (Spring Block 6, Step 6).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 6: the teaching slides (beads on a wavy string in
different patterns: "What pattern can you see? What will come next?"; loose parts along wavy lines, spirals and
zigzags), the step page (notes and guidance: copy and continue ABC, ABCD, AABB, AAB, ABB and ABBA patterns, show 3 full
repeats, key questions, sentence stems, adult-led activities: big outdoor patterns with crates, tires and sticks,
Pattern Bugs, loose parts) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame
from defs._pk_b6 import beads, objs, flat, solid3, row_fit
from defs._pk_b2 import train

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)
RED, BLUE, YEL = "#d62828", "#2f8fd8", "#f2d02a"


def pick(cols, s=46):
    """single beads to choose from, each in a card."""
    return side(*[F(beads([c], s=s, amp=0)) for c in cols], gap=40)


L = dict(
    id="PK_Copy_and_continue_patterns", warm_h=30, check_h=46,
    tools=["cube", "counters"],
    grade="PK4",
    title="Copy and continue patterns",
    ican="I can copy a pattern and keep it going.",
    ccss="",
    wrm="WRM Reception · Spring Block 6 · Step 6",
    warm_domains=["Shape", "Shape"],
    prereq=[
        dict(q=f'Circle what comes next.{V(stack(train([RED, BLUE, RED, BLUE], s=56, blanks=1, q=True), side(train([RED], s=56), train([BLUE], s=56), gap=60), gap=16))}', a="red", slide="Red, blue, red, blue ... Circle what comes next."),
        dict(q=f'Circle the mistake.{V(train([RED, BLUE, RED, BLUE, BLUE, BLUE], s=52))}', a="the 5th cube (it should be red)", slide="Red, blue, red, blue ... Circle the mistake."),
    ],
    intro=dict(
        vocab=[("copy", "make the same"), ("continue", "keep it going"), ("comes next", "the one after")],
        svg=beads(list("BPP") * 3, s=44, blanks=1),
        rule="Find the part that repeats, then say what comes next.",
        stem="The ___ comes next. The pattern is ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Find the pattern. Show what comes next.", svg=beads(list("BPP") * 3, s=56, blanks=1),
             a="blue. “The pattern is blue, pink, pink. Blue comes next.”",
             notes="Point and say each bead: 'blue, pink, pink; blue, pink, pink ...' Loop the part that repeats. "
                   "ASK: 'What will come next?' SAY: 'After pink, pink comes blue.' Thread a blue bead."),
        dict(prompt="Find the pattern. Show what comes next.", svg=beads(list("BBY") * 3, s=56, blanks=1),
             a="blue. “The pattern is blue, blue, yellow. Blue comes next.”",
             notes="All say the beads together. ASK: 'Which bit repeats?' (blue, blue, yellow) 'What comes next?' (blue) "
                   "A child threads it. Then copy the string: children thread the same beads on their own laces."),
    ],
    wedo=[
        dict(prompt="Find the pattern. Show what comes next.", svg=beads(list("BPY") * 2 + ["B"], s=56, blanks=1),
             a="pink. “The pattern is blue, pink, yellow. Pink comes next.”",
             notes="Children say it with you: 'blue, pink, yellow ...' ASK: 'Blue was last. What comes after blue?' (pink) "
                   "A child adds a pink bead. All say the stem."),
        dict(prompt="Show the same tower pattern under it.", svg=stack(train([RED, BLUE, BLUE, RED] * 2, s=56), train([], s=56, blanks=8), gap=20),
             a="red, blue, blue, red, red, blue, blue, red",
             notes="Show a cube train: red, blue, blue, red, red, blue, blue, red. Children build the same train underneath, cube by cube, "
                   "checking each one: 'Same as mine?' SAY: 'It starts and ends with red, then starts again.'"),
        dict(prompt="Find what comes next.", svg=objs(["shell", "button", "flower", "star"] * 2 + ["shell"], s=64, gap=10, blanks=1),
             a="button. “The pattern is shell, button, flower, star. The button comes next.”",
             notes="Lay shells, buttons, flowers and stars on a wavy line. Say it together. ASK: 'What comes after the shell?' (button) "
                   "Children copy the pattern with their own loose parts and keep it going."),
        dict(prompt="Find what comes next outside.", svg=objs(["ball", "ball", "cube", "cube"] * 2 + ["ball"], s=64, gap=10, blanks=1, cols=["Y", "Y", "R", "R"] * 2 + ["Y"]),
             a="ball. “The pattern is ball, ball, block, block. The ball comes next.”",
             notes="Outside, make a big pattern with balls and blocks (or tires and crates): ball, ball, block, block. "
                   "Children walk along it saying it aloud. ASK: 'One ball is there. What comes next?' (another ball)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Color the next bead.", svg=beads(list("RBRBRB") + ["R"], s=56, blanks=1, q=False).replace('<svg ', '<svg data-write="1" ', 1),
             a="blue"),
        dict(stars=1, wide=True, prompt="Color the cubes under it. Show the same pattern.", svg=stack(train([RED, YEL, YEL] * 2, s=60), train([], s=60, blanks=6), gap=20).replace('<svg ', '<svg data-write="1" ', 1),
             a="red, yellow, yellow, red, yellow, yellow"),
        dict(stars=2, wide=True, prompt="Draw the next 2.", svg=objs(["apple", "banana", "banana"] * 2 + ["apple"], s=70, gap=12, blanks=2, q=False).replace('<svg ', '<svg data-write="1" ', 1),
             a="banana, banana"),
        dict(stars=3, wide=True, prompt="Color the next 3 beads.", svg=beads(list("RBBR") * 2, s=50, blanks=3, q=False).replace('<svg ', '<svg data-write="1" ', 1),
             a="red, blue, blue"),
    ],
    exit=[
        dict(wide=True, prompt="1. Show the same pattern. 2. Show the next 2.",
             svg=stack(beads(list("RBB") * 3, s=54, blanks=2), beads([], s=54, blanks=9, q=False), gap=24, write=True), work="", multistep=False,
             a="copy row: red, blue, blue, red, blue, blue, red, blue, blue; next 2: red, blue. “The pattern is red, blue, blue.”"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>triangle</b> shape.{V(side(flat("square", 80, "#f2c418"), flat("circle", 80, "#f2c418"), flat("triangle", 80, "#f2c418"), gap=30))}', a="the triangle",
         slide="Circle the triangle.", strand="Shape: 2-D", when="last term", calc=False),
    dict(q=f'Circle the best shape for the bottom.{V(row_fit([solid3("cone", 110, "green"), solid3("cuboid", 110, "orange")], cw=110, ch=100, gap=50))}', a="the rectangular prism",
         slide="Circle the best shape for the bottom.", strand="Shape: 3-D", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will copy and continue patterns."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B6 Step 6), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 6 · Copy and continue patterns"
L["guide_url"] = "https://drive.google.com/file/d/1lIjPAzdPSm-N6jgZHXkiVnZ6o8qC6MeE/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A pattern is built from a part that repeats, so children can copy it and keep it going, saying: “The ___ comes next. The pattern is ___, ___, ___.”</p>
<div class="dnm"><b>Do not miss:</b> find the part that repeats first, then say what comes next.</div>
<h4>Key model</h4><p>Beads threaded on a string, or loose parts along a line (ABB, AAB, ABC, ABBA), with 3 full repeats shown.</p>
<h4>Avoid</h4><p>Showing fewer than 3 full repeats before children copy. Letter labels (AAB) for children.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the triangle), box 2 is harder (the best shape for the bottom of a tower). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Continue red, blue, red, blue.</li><li>Spot the mistake in red, blue, red, blue.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot continue an AB pattern, lay a short AB line with real beads and continue it together first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>copy</b> = make the same</li><li><b>continue</b> = keep it going (roll your hands forward)</li><li><b>comes next</b> = the one after</li></ul>
<h4>Teacher words</h4><ul><li>“Copy my pattern: what do you see?”</li><li>“Which bit repeats? Say it with me.”</li><li>“What comes next? How do you know?”</li></ul>
<h4>Resources</h4><p>Beads and laces, cubes, loose parts (buttons, shells, pebbles, seeds), outdoor crates, tires and sticks, the book Pattern Bugs.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Blue, pink, pink: loop the part that repeats, say what comes next.</li><li>Blue, blue, yellow: thread the next bead; copy the string.</li></ol>
<h4>Watch for</h4><ul><li><b>Continues by color feel, not the pattern:</b> “Say it from the start. What comes next?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Blue, pink, yellow beads; copy a red, blue, blue, red cube train; loose parts on a wavy line; a big outdoor pattern.</p>
<h4>Watch for</h4><ul><li><b>Copies only the first part:</b> “Check cube by cube. Same as mine?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and say the pattern together first. Crayons, cubes and beads on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: say the pattern, say what comes next. Copy a short part first, then the whole. Leave the ★★★ for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, loose parts or point and say)</h4><ul><li>“Copy this pattern, then add the next 2: red, blue, blue ...” (red, blue)</li><li>“The pattern is ___, ___, ___. The ___ comes next.” (red, blue, blue)</li></ul>
<h4>Show call</h4><p>Show a pattern with a mistake. “Is this right? How do you know? Fix it.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ comes next in the pattern.” “The pattern is ___, ___, ___.” “I copied it, then I continued it.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 6 Step 6 slides and adult-led ideas (beads on a string, big outdoor patterns, Pattern Bugs, loose parts), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: 2-D shapes (last term) and 3-D shapes for a job (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: count the triangle's corners; stack real shapes.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we say what comes next.",
        steps=["Say the beads: red, blue, red, blue ...", "Blue was last.", "Red comes next.", "Circle red."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "colors"}],
        point="In a pattern the same part repeats: red, blue, then red, blue again. So red comes next.", say="“Red, blue, red, blue ... what comes next? How do you know?”", ell="Frame: “Red comes next.”",
        tier2="Thread real beads and add the next one.",
        watch="Circling blue. Response: “Say it with me. The part red, blue repeats. What comes after blue?”",
        stuck="Gate: if a child cannot continue AB, lay a short AB line with real beads first."),
    _gd(intro="In this problem we find a mistake.",
        steps=["Say each cube: red, blue, red, blue, blue ...", "Red should come after blue.", "Circle the wrong cube."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 0, "items": "colors", "mistake": 5}],
        point="A pattern repeats the same part every time, so one wrong cube breaks it.", say="“Is this pattern right? Where does it break? How do you know?”", ell="Frame: “This one is wrong.”",
        tier2="Build the right pattern under it with real cubes.",
        watch="Circling the last cube. Response: “Say it from the start. Where does the part stop repeating?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: copy, continue, comes next.", point="Find the part that repeats, then say what comes next.",
                       ell="Pre-teach 3 words: copy (make the same), continue (roll your hands forward), comes next (point to the gap).",
                       student="“The ___ comes next. The pattern is ___, ___, ___.” Rehearse: choral, partner, on your own.",
                       tier2="Give a pattern strip to copy underneath before continuing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find what comes next: blue, pink, pink.",
        steps=["Say each bead.", "Loop the part that repeats: blue, pink, pink.", "Pink, pink was last.", "Blue comes next."],
        tools=[{"k": "patternmaker", "pattern": "ABB", "repeats": 3, "blanks": 1, "items": "colors"}],
        point="Find the part that repeats: blue, pink, pink. After the last pink, the part starts again: blue.", say="“What will come next? How do you know?”",
        student="“The pattern is blue, pink, pink. Blue comes next.”",
        ell="Point and say each color.", tier2="Thread real beads with the child.",
        watch="Saying pink. Response: “How many pinks in the part that repeats? 2. We have 2. So the part starts again: blue.”"),
    _gd(intro="In this problem we find what comes next: blue, blue, yellow.",
        steps=["Say each bead.", "Loop blue, blue, yellow.", "Yellow was last.", "Blue comes next."],
        tools=[{"k": "patternmaker", "pattern": "AAB", "repeats": 3, "blanks": 1, "items": "colors"}],
        point="The part blue, blue, yellow repeats. After yellow it starts again, so blue comes next.", say="“Which bit repeats? So what comes next? Why?”",
        student="“The pattern is blue, blue, yellow. Blue comes next.”",
        ell="Frame: “The ___ comes next.”", tier2="Copy just one part first, then the next.",
        watch="Saying yellow. Response: “Yellow ends the part. Then it starts again: blue.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find what comes next: blue, pink, yellow.",
        steps=["Say it together.", "Blue was last.", "After blue comes pink.", "Add a pink bead."],
        tools=[{"k": "patternmaker", "pattern": "ABC", "repeats": 2, "blanks": 2, "items": "colors"}],
        point="The part blue, pink, yellow repeats. After blue in the part comes pink.", say="“What comes after blue every time? How do you know?”",
        student="“The pattern is blue, pink, yellow. Pink comes next.”",
        ell="Choral, then partner: say the colors.", tier2="Use 3 colors of real beads.",
        watch="Saying yellow. Response: “Say it from the start: blue, pink ... Pink is always after blue.”"),
    _gd(intro="In this problem we copy a cube tower pattern.",
        steps=["Look at the first cube: red.", "Put a red under it.", "Go cube by cube.", "Check: same as mine?"],
        tools=[{"k": "patternmaker", "pattern": "ABBA", "repeats": 2, "blanks": 0, "items": "colors"}],
        point="A copy is the same pattern cube by cube: the same part repeats in the same order.", say="“Make one just like mine. How do you know it is the same?”",
        student="“I copied it: red, blue, blue, red.”",
        ell="Frame: “I copied it.”", tier2="Place each cube right under its match.",
        watch="Putting red, blue, red, blue. Response: “Check cube by cube. The part is red, blue, blue, red. Is it the same?”"),
    _gd(intro="In this problem we find what comes next with loose parts.",
        steps=["Say it: shell, button, flower, star ...", "The shell was last.", "The button comes next.", "Copy it with your own loose parts."],
        tools=[{"k": "patternmaker", "pattern": "ABCD", "repeats": 2, "blanks": 2, "items": "objects"}],
        point="The part has 4 things: shell, button, flower, star. After the shell, the button always comes.", say="“What comes after the shell? How do you know?”",
        student="“The pattern is shell, button, flower, star. The button comes next.”",
        ell="Name each loose part as you lay it.", tier2="Use only 3 kinds at first.",
        watch="Saying star. Response: “Find the shell. What comes after it every time? The button.”"),
    _gd(intro="In this problem we find what comes next outside.",
        steps=["Walk and say: ball, ball, block, block.", "One ball is there.", "Another ball comes next.", "Add it."],
        tools=[{"k": "patternmaker", "pattern": "AABB", "repeats": 2, "blanks": 2, "items": "objects"}],
        point="The part ball, ball, block, block repeats. One ball is there, so the second ball comes next.", say="“One ball is there. What comes next? Why?”",
        student="“The pattern is ball, ball, block, block. The ball comes next.”",
        ell="Frame: “The ___ comes next.”", tier2="Walk the pattern holding an adult's hand.",
        watch="Saying block. Response: “How many balls in the part that repeats? 2. We have only 1.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we color the next bead.",
        steps=["Say it: red, blue, red, blue ...", "Red was last.", "Blue comes next.", "Color the bead blue."],
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 2, "items": "colors"}],
        point="The part red, blue repeats. After red comes blue.", ell="Frame: “Blue comes next.”", tier2="Thread real beads first.",
        tell="“Say the pattern, then color the next one.”",
        watch="Coloring red. Response: “Say the part: red, blue. What comes after red?”"),
    _gd(intro="In this problem we copy a cube pattern.",
        steps=["Look at the first cube: red.", "Color the cube under it red.", "Go cube by cube.", "Check each one."],
        tools=[{"k": "patternmaker", "pattern": "ABB", "repeats": 2, "blanks": 0, "items": "colors"}],
        point="A copy matches cube by cube: red, yellow, yellow, then the part again.", ell="Frame: “I copied it.”", tier2="Build it with real cubes first.",
        tell="“Color each cube the same as the one above.”",
        watch="Coloring red, yellow, red, yellow. Response: “Check: how many yellows in the part? 2.”"),
    _gd(intro="In this problem we draw the next 2.",
        steps=["Say it: apple, banana, banana ...", "The apple was last.", "Next: banana, banana.", "Draw 2 bananas."],
        tools=[{"k": "patternmaker", "pattern": "ABB", "repeats": 2, "blanks": 3, "items": "objects"}],
        point="★★ The part apple, banana, banana repeats. After the apple come 2 bananas.", ell="Frame: “The banana comes next.”", tier2="Use real fruit or cubes.",
        tell="“Say the part that repeats first.”",
        watch="Drawing an apple second. Response: “After apple comes banana, banana. That is the part.”"),
    _gd(intro="In this problem we keep a pattern going.",
        steps=["Say it: red, blue, blue, red ...", "Loop the part that repeats.", "Start again: red, blue, blue.", "Color 3 beads."],
        tools=[{"k": "patternmaker", "pattern": "ABBA", "repeats": 2, "blanks": 3, "items": "colors"}],
        point="★★★ The part red, blue, blue, red repeats. When it ends, it starts again with red.", ell="Frame: “The pattern is red, blue, blue, red.”",
        tier2="Thread real beads; copy one part at a time.",
        tell="“It starts and ends with red, then starts again.”",
        watch="Coloring blue first. Response: “The last part ended with red. How does the part start? Red.”", reveals="Continues a harder pattern. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we copy red, blue, blue. We add 2 more.",
        steps=["Say it: red, blue, blue ...", "Copy it with beads.", "Add the next 2: red, blue.", "Say: “The pattern is red, blue, blue.”"],
        tools=[{"k": "patternmaker", "pattern": "ABB", "repeats": 3, "blanks": 2, "items": "colors"}],
        point="Copy and continue an ABB pattern; name the part that repeats and say why it comes next.",
        reveals="Adds red, blue and names red, blue, blue. Note who adds by color feel.",
        ell="Frame: “The pattern is ___, ___, ___.”", tier2="Allow real beads.",
        watch="Adding blue, red. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[0], w.count("duck", 8, [7, 8, 9], when="last month"), _E[1]])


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


def _PM(pat, rep, bl, items="colors", **k):
    return dict({"k": "patternmaker", "pattern": pat, "repeats": rep, "blanks": bl, "items": items}, **k)


def _next(unit, what, nxt, pm, things="beads"):
    """continue a pattern: unit = the part that repeats (list of words), nxt = what comes next."""
    u = ", ".join(unit)
    return _S([f"Make the pattern with real {things}: {u}, {u} ...", f"Say it aloud as you touch each one.", f"Push each {u} group apart: the part that repeats.", f"Add the next one: {nxt}."],
              [f"Draw a ring around each {u} in the picture.", f"The last ring is not finished. What comes next? {nxt}."],
              f"“The pattern is {u}. The {nxt} comes next.” The same part repeats, so we know what comes next.",
              [pm, {"k": "cube", "towers": [len(unit)] * 3, "label": f"Cube towers: the unit of {len(unit)}"}])


def _cp(unit, pm, things="cubes"):
    u = ", ".join(unit)
    return _S([f"Build the model with real {things}: {u}, {u}.", "Build your copy under it, one at a time.", "Check each one: same as above?"],
              ["Point to a cube in the model, then the one under it.", "Same color? Color it the same."],
              f"“My copy is the same: {u}, {u}.” Copy one at a time, in the same order.", [pm])


_add26(L, {
    "prereq": [_next(["red", "blue"], "", "red", _PM("AB", 2, 1), "cubes"),
               _S(["Build red, blue, red, blue, blue, blue with real cubes.", "Say it aloud: red, blue, red, blue, blue ... stop!", "Swap the 5th cube for red."],
                  ["Ring each red, blue pair.", "The 3rd pair is blue, blue: the 5th cube is the mistake."],
                  "“Red, blue repeats. The 5th cube should be red.”", [_PM("AB", 3, 0, mistake=5)])],
    "ido": [_next(["blue", "pink", "pink"], "", "blue", _PM("ABB", 3, 1)), _next(["blue", "blue", "yellow"], "", "blue", _PM("AAB", 3, 1))],
    "wedo": [_next(["blue", "pink", "yellow"], "", "pink", _PM("ABC", 2, 2)), _cp(["red", "blue", "blue", "red"], _PM("ABBA", 2, 0)),
             _next(["shell", "button", "flower", "star"], "", "button", _PM("ABCD", 2, 2, "objects"), "loose parts"),
             _next(["ball", "ball", "block", "block"], "", "ball", _PM("AABB", 2, 2, "objects"), "balls and blocks")],
    "youdo": [_next(["red", "blue"], "", "blue", _PM("AB", 3, 2)), _cp(["red", "yellow", "yellow"], _PM("ABB", 2, 0)),
              _S(["Make apple, banana, banana with real or toy fruit, 2 times.", "Put 1 more apple.", "Say what comes next: banana, banana."],
                 ["Ring each apple, banana, banana.", "The last ring has only the apple: draw 2 bananas."],
                 "“The pattern is apple, banana, banana. Banana, banana comes next.”", [_PM("ABB", 2, 3, "objects")]),
              _S(["Thread red, blue, blue, red, 2 times on a lace.", "Say it aloud. Thread the next 3 beads: red, blue, blue."],
                 ["Ring each red, blue, blue, red.", "Start a new ring: red, blue, blue."],
                 "“The pattern is red, blue, blue, red. Next: red, blue, blue.”", [_PM("ABBA", 2, 3)])],
    "exit": [_S(["Thread red, blue, blue 3 times on a lace.", "Thread the same pattern on your lace.", "Add the next 2: red, blue."],
                ["Ring each red, blue, blue.", "Color the next 2: red, blue."],
                "“The pattern is red, blue, blue. Red and blue come next.”", [_PM("ABB", 3, 2)])],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is 6."],
          point="One touch, one number. 6 on a die is 2 lines of 3.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 6, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them into a line and count: 1 to 6."], ["Look: 3 and 3 make 6."],
                     "“3 and 3: 6 dots.”", [{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "dice", "n": 1, "value": 6}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 sides and 3 corners.", ell="Frame: “It has 3 corners. It is a triangle.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 4. A triangle has 3.”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}],
          support=_S(["Hold a real square, circle and triangle.", "Count the corners of each with a finger."], ["Put a dot on each corner in the picture.", "3 dots: the triangle."],
                     "“3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    _gd26(intro="In this box we count the ducks.", steps=["Touch each duck.", "Count: 1 to 8.", "Circle 8."],
          point="One touch, one number. The last number tells how many.", ell="Frame: “There are 8 ducks.”", tier2="Put a counter on each duck.",
          watch="Missing a duck. Response: “Put a counter on each duck. Count the counters.”", tools=[{"k": "counters", "n": 8, "color": "yellow"}, {"k": "tenframe", "count": 8}],
          support=_S(["Put a counter on each duck.", "Move the counters into a ten frame: 5 and 3."], ["Count the frame: 5, then 6, 7, 8.", "Circle 8."],
                     "“5 and 3 more: 8 ducks.”", [{"k": "counters", "n": 8, "color": "yellow"}, {"k": "tenframe", "count": 8}])),
    _gd26(intro="In this box we find the best shape for the bottom.", steps=["Look at the cone and the rectangular prism.", "Which has a flat face to stand on and to stack on?", "Circle the rectangular prism."],
          point="A rectangular prism has flat faces, so other shapes can stand on it. A cone has a point on top.", ell="Frame: “The rectangular prism is best. It has flat faces.”", tier2="Try to stack a block on a real cone and a real box.",
          watch="Circling the cone. Response: “Can a block stand on the point?”", tools=[{"k": "shapes3d", "shapes": ["cone", "cuboid"], "show": ["faces2d"]}],
          support=_S(["Put a block on top of a real box: it stays.", "Put a block on a cone: it falls."], ["Point to the flat top of the rectangular prism.", "Circle the rectangular prism."],
                     "“Flat faces stack. The rectangular prism is best for the bottom.”", [{"k": "shapes3d", "shapes": ["cone", "cuboid"], "show": ["faces2d"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
set_best(L, {
    "warm": [
        [b.DC(6, "dice"), b.FD(6, "dice", parts=[3, 3]), b.DI(6)],
        [b.S2("square", "circle", "triangle", show=["vertices"], hide=True), b.PB(["triangle", "square"]), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])],
        [b.CM(8, "duck", "scatter"), b.TF(5, 3), b.CN(8, color="yellow")],
        [b.S3("cone", "cuboid", show=["faces2d"], hide=True), b.HUNT(["box", "party hat"], ["cuboid", "cone"])],
    ],
    "prereq": [b.PATB("AB", 2, 1), b.PATB("AB", 3, 0, mistake=5)],
    "ido": [b.PATB("ABB", 3, 1, colors=("blue", "pink")), b.PATB("AAB", 3, 1, colors=("blue", "yellow"))],
    "wedo": [b.PATB("ABC", 2, 2, colors=("blue", "pink", "yellow")), b.PATB("ABBA", 2, 0), b.PATB("ABCD", 2, 2, items="objects"), b.PATB("AABB", 2, 2, items="objects")],
    "youdo": [b.PATB("AB", 3, 2), b.PATB("ABB", 2, 0, colors=("red", "yellow")), b.PATB("ABB", 2, 3, items="objects"), b.PATB("ABBA", 2, 3)],
    "exit": [b.PATB("ABB", 3, 2)],
})
set_support_tools(L, {
    "warm": [(b.CN(6, rows=3, color="red"), b.DC(6, "dice")), (b.PB(["triangle", "square"]), b.S2("square", "circle", "triangle", show=["vertices"])),
             (b.CN(8, color="yellow"), b.TF(5, 3)), (b.S3("cone", "cuboid", show=["faces2d"]), b.HUNT(["box", "party hat"], ["cuboid", "cone"]))],
    "prereq": [b.PATS("AB", 2, 1), b.PATS("AB", 3, 0, mistake=5)],
    "ido": [b.PATS("ABB", 3, 1, colors=("blue", "pink")), b.PATS("AAB", 3, 1, colors=("blue", "yellow"))],
    "wedo": [b.PATS("ABC", 2, 2, colors=("blue", "pink", "yellow")), b.PATS("ABBA", 2, 0), b.PATS("ABCD", 2, 2, items="objects"), b.PATS("AABB", 2, 2, items="objects")],
    "youdo": [b.PATS("AB", 3, 2), b.PATS("ABB", 2, 0, colors=("red", "yellow")), b.PATS("ABB", 2, 3, items="objects"), b.PATS("ABBA", 2, 3)],
    "exit": [b.PATS("ABB", 3, 2)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the triangle.', correct_when='Points to the triangle', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'countmat', 'n': 8, 'kind': 'duck', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the best shape for the bottom.', correct_when='Points to the rectangular prism', tool={'k': 'shapes3d', 'shapes': ['cone', 'cuboid'], 'show': ['faces2d'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['red', 'blue'], answer='red', correct_when='Points to or taps red: red', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 1, 'repeats': 2}),
        dict(mode='point', prompt='Point to the mistake.', answer=5, at=5, correct_when='Points to the 5th cube (it should be red)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'mistake': 5, 'repeats': 3}),
    ],
    "ido": [
        dict(mode='build', prompt='Show what comes next.', correct_when='Builds it: blue. “The pattern is blue, pink, pink. Blue comes next.”', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'blanks': 1, 'repeats': 3}),
        dict(mode='build', prompt='Show what comes next.', correct_when='Builds it: blue. “The pattern is blue, blue, yellow. Blue comes next.”', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'blanks': 1, 'repeats': 3}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show what comes next.', correct_when='Builds it: pink. “The pattern is blue, pink, yellow. Pink comes next.”', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'blanks': 2, 'repeats': 2}),
        dict(mode='build', prompt='Show the same tower pattern under it.', correct_when='Builds it: red, blue, blue, red, red, blue, blue, red', tool={'k': 'patternmaker', 'pattern': 'ABBA', 'items': 'colors', 'blanks': 0, 'repeats': 2}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to button. “The pattern is shell, button, flower, star. The button comes next.”', tool={'k': 'patternmaker', 'pattern': 'ABCD', 'items': 'objects', 'blanks': 2, 'repeats': 2}),
        dict(mode='point', prompt='Point to what comes next outside.', correct_when='Points to ball. “The pattern is ball, ball, block, block. The ball comes next.”', tool={'k': 'patternmaker', 'pattern': 'AABB', 'items': 'objects', 'blanks': 2, 'repeats': 2}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use cubes to show the next bead.', correct_when='Builds it: blue', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 2, 'repeats': 3}),
        dict(mode='build', prompt='Use cubes to show the cubes under it.', correct_when='Builds it: red, yellow, yellow, red, yellow, yellow', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'blanks': 0, 'repeats': 2}),
        dict(mode='build', prompt='Use cubes to show the next 2.', correct_when='Builds it: banana, banana', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'objects', 'blanks': 3, 'repeats': 2}),
        dict(mode='build', prompt='Use cubes to show the next 3 beads.', correct_when='Builds it: red, blue, blue', tool={'k': 'patternmaker', 'pattern': 'ABBA', 'items': 'colors', 'blanks': 3, 'repeats': 2}),
    ],
    "exit": [
        dict(mode='build', prompt='Show the same pattern, then show the next 2.', correct_when='Builds it: copy row: red, blue, blue, red, blue, blue, red, blue, blue; next 2: red, blue. “The ...', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'blanks': 2, 'repeats': 3}),
    ],
})
