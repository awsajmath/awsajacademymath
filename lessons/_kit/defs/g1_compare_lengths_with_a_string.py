"""Grade 1 · Compare lengths with a string (1.MD.A.1: compare the lengths of 2 things indirectly by using a third thing).
Custom CCSS lesson from the Intervention pathway audit (Tim's yes, 23 Dec; mockup
/mnt/project-files/intervention-audit/mockups/6-new-lesson-g1-string.png). It goes after Order lengths and heights:
2 things that can not be put side by side (a table and a rug) are compared with a string. Cut the string as long as 1
thing, move it to the other thing, start at the same end, compare. A string can bend, so it also works on a curved path.
No units and no measuring with numbers. The string is always orange. Every length is a whole number of cubes, so the
tools show the same lengths as the pictures."""
import svg
from defs._yb46 import N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, pick, TF, nc, T, INK, _object
from defs._gapg1 import S, add_support, warm_guides, W, TF as TENF, NL, PW, UM

ORANGE, BLU2, WOOD, PINK, GRN2, PUR, YEL2 = "#e07b00", "#8fbce6", "#d9a066", "#f3a6a6", "#93c47d", "#c9a7e0", "#f6c96a"
FILL = dict(shelf=WOOD, desk=BLU2, bench=WOOD, mat=GRN2, window=BLU2, picture=PUR, rug=BLU2, bed=BLU2, sofa=PUR, table=WOOD, book=PUR,
            lamp=YEL2, scarf=PINK, belt=WOOD, rope=GRN2, broom=YEL2, stick=WOOD, leaf=GRN2, pen=YEL2, box=PUR, board=GRN2, door=WOOD)
FILL.update({"red ribbon": "#e57373", "blue ribbon": "#6fa8dc"})


def _string(x, y, n):
    return (f'<path d="M{x} {y}H{x+n}" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round" fill="none"/>'
            f'<circle cx="{x}" cy="{y}" r="8" fill="{ORANGE}"/><circle cx="{x+n}" cy="{y}" r="8" fill="{ORANGE}"/>')


def _thing(name, x, y, n, h=44):
    """a thing n wide with its top at y."""
    if name == "string": return _string(x, y + h / 2, n)
    if name in ("pencil", "crayon"): return _object(name, x, x + n, y + 4, h - 8)
    if name in ("table", "desk", "bench"):
        c = FILL[name]
        return (f'<rect x="{x}" y="{y}" width="{n}" height="16" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                + "".join(f'<rect x="{lx}" y="{y+16}" width="14" height="{h-14}" fill="{c}" stroke="{INK}" stroke-width="3"/>' for lx in (x + 10, x + n - 24)))
    if name in ("ribbon", "red ribbon", "blue ribbon", "scarf"):
        c = FILL.get(name, PINK)
        return f'<path d="M{x} {y+6}H{x+n}L{x+n-14} {y+h/2}L{x+n} {y+h-6}H{x}Z" fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return f'<rect x="{x}" y="{y}" width="{n}" height="{h}" rx="6" fill="{FILL.get(name, BLU2)}" stroke="{INK}" stroke-width="3"/>'


def cmp(rows, u=52, at=None, dash=True, letters=False, fs=30, h=44, gap=30):
    """things one under the other, all from the same start: rows = [(name, cubes), ...]. at = {row: first cube} moves a
    thing along. dash = a line down from the end of the string. letters = A, B, C in front of the names."""
    names = [("ABC"[i] + "  " if letters else "") + r[0] for i, r in enumerate(rows)]
    X = 26 + max(len(t) for t in names) * fs * 0.56
    mx = max(c + (at or {}).get(i, 0) for i, (_, c) in enumerate(rows))
    b, y = "", 12
    for i, (n, c) in enumerate(rows):
        x = X + (at or {}).get(i, 0) * u
        b += T(X - 20, y + h / 2 + fs * 0.35, names[i], fs, anchor="end") + _thing(n, x, y, c * u, h)
        y += h + gap
    H = y - gap + 14
    if dash:
        i, (n, c) = next((i, r) for i, r in enumerate(rows) if r[0] == "string")
        x = X + ((at or {}).get(i, 0) + c) * u
        b += f'<path d="M{x} 4V{H-2}" stroke="#6b6158" stroke-width="3" stroke-dasharray="8 6" fill="none"/>'
    return nc(svg._svg(round(X + mx * u + 14), round(H), b))


def paths(a, b, u=48):
    """path A is a curve with a string on it. The same string is pulled straight beside path B (a, b in cubes)."""
    c = "M34 118C90 14 158 10 212 100S330 176 390 74"          # about 480 long
    s = (f'<path d="{c}" fill="none" stroke="#2e7d32" stroke-width="26" stroke-linecap="round" opacity=".45"/>'
         f'<path d="{c}" fill="none" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/>'
         + T(212, 206, "path A with a string on it", 25) + T(470, 40, "Pull the string straight.", 25, anchor="start"))
    x = 470
    s += _string(x, 78, a * u) + T(x + max(a, b) * u + 22, 87, "string", 25, anchor="start")
    s += f'<rect x="{x}" y="116" width="{b*u}" height="36" rx="6" fill="{BLU2}" stroke="{INK}" stroke-width="3"/>' + T(x + max(a, b) * u + 22, 144, "path B", 25, anchor="start")
    e = x + a * u
    s += f'<path d="M{e} 56V170" stroke="#6b6158" stroke-width="3" stroke-dasharray="8 6" fill="none"/>'
    return nc(svg._svg(x + max(a, b) * u + 120, 218, s))


def learn():
    """the big idea in 3 pictures: cut the string, move it, compare."""
    def tab(x, y, n, leg=66): return (f'<rect x="{x}" y="{y}" width="{n}" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
                                      + "".join(f'<rect x="{lx}" y="{y+16}" width="14" height="{leg}" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>' for lx in (x + 10, x + n - 24)))
    def rug(x, y, n): return f'<rect x="{x}" y="{y}" width="{n}" height="46" rx="6" fill="{BLU2}" stroke="{INK}" stroke-width="3"/>'
    def dash(x, a, b): return f'<path d="M{x} {a}V{b}" stroke="#6b6158" stroke-width="3" stroke-dasharray="8 6" fill="none"/>'
    p = (T(140, 30, "1. Cut a string", 27) + _string(40, 72, 200) + tab(40, 90, 200) + T(140, 214, "The string is", 25) + T(140, 246, "as long as the table.", 25)
         + T(475, 30, "2. Move the string", 27) + _string(340, 80, 200) + rug(340, 100, 270) + dash(540, 62, 162) + T(475, 214, "The rug is longer", 25) + T(475, 246, "than the string.", 25)
         + T(845, 30, "3. Compare", 27) + tab(710, 58, 200, 34) + rug(710, 122, 270) + dash(910, 50, 182) + T(845, 214, "So the rug is longer", 25) + T(845, 246, "than the table.", 25))
    return nc(svg._svg(1000, 262, p))


W2 = lambda a, b: fr(pick(a, b))
AB = lambda a, b: cmp([("ribbon", a), ("pencil", b)], dash=False)

WARM4 = [
    calc("8 + 5 =", "13", "Add within 20", "fluency"),
    Wm(wq("Circle the longer one.", AB(8, 6)) + choices(["ribbon", "pencil"]), "ribbon", "Which is longer, the ribbon or the pencil?", "Length", "last week"),
    Wm(wq("Write &lt;, &gt; or =.", None, "36 {B} 63"), "<", "36 ___ 63", "Compare numbers", "last month"),
    dict(q='<p class="big">10 − 3 =</p>', a="7", slide="10 − 3 = ___", strand="Subtract within 10", when="last term", calc=True),
]

L = dict(
    id="G1_Compare_lengths_with_a_string", warm_h=30, check_h=46,
    tools=["unitmeasure", "cube", "compare"],
    grade="Grade 1",
    title="Compare lengths with a string",
    ican="I can compare 2 things that I can not put side by side. I use a string to help.",
    ccss="1.MD.A.1",
    wrm="Custom CCSS lesson · compare lengths with a string",
    prereq=[
        dict(q=wq("Which is longer? Circle.", cmp([("crayon", 5), ("stick", 7)], dash=False)) + choices(["crayon", "stick"]), a="stick",
             slide="Which is longer, the crayon or the stick?"),
        dict(q=wq("Do they start at the same place? Circle.", cmp([("pencil", 6), ("pen", 6)], at={1: 2}, dash=False), pick("yes", "no")), a="no",
             slide="Do they start at the same place?"),
        dict(q=wq("Is the string as long as the box? Circle.", cmp([("box", 6), ("string", 6)]), pick("yes", "no")), a="yes",
             slide="Is the string as long as the box?"),
    ],
    intro=dict(
        vocab=[("as long as", "the same length"), ("longer", "has more length"), ("shorter", "has less length")],
        svg=learn(),
        rule="The table and the rug can not move. Use a string.",
        stem="The ___ is longer than the string. So the ___ is longer than the ___.",
    ),
    ido=[
        dict(wide=True, prompt="The string is as long as the shelf. Which is longer? Circle.", svg=cmp([("shelf", 6), ("string", 6), ("desk", 8)]),
             work=W2("shelf", "desk"), a="desk",
             notes="The string is as long as the shelf. The desk is longer than the string, so the desk is longer than the shelf."),
        dict(wide=True, prompt="The string is as long as the bench. Which is shorter? Circle.", svg=cmp([("bench", 8), ("string", 8), ("mat", 5)]),
             work=W2("bench", "mat"), a="mat",
             notes="The string is as long as the bench. The mat stops before the end of the string, so the mat is shorter than the bench."),
        dict(wide=True, prompt="Which is longer, the window or the picture? Use the string.", svg=cmp([("window", 8), ("string", 6), ("picture", 4)]),
             work=W2("window", "picture"), a="window",
             notes="Now the string is in the middle. The window is longer than the string. The picture is shorter than the string. So the window is longer."),
    ],
    wedo=[
        dict(wide=True, prompt="Which is longer, the ribbon or the crayon? Use the string.", svg=cmp([("ribbon", 8), ("string", 6), ("crayon", 4)]),
             work=W2("ribbon", "crayon"), a="ribbon"),
        dict(wide=True, prompt="Path A is not straight. Use a string. Which path is longer?", svg=paths(10, 8), work=W2("A", "B"), a="A"),
        dict(wide=True, prompt="Order the lengths. Start with the shortest.", svg=cmp([("rug", 8), ("shelf", 4), ("string", 6)], letters=True),
             work=fr("{B}, {B}, {B}"), a="B, C, A"),
        dict(wide=True, prompt="Sara says: “The door is longer than the board.” Circle True or False.",
             svg=cmp([("door", 5), ("string", 5), ("board", 8)]), work=TF, a="False. The board is longer than the door."),
    ],
    youdo=[
        dict(stars=1, prompt="The book is as long as the string. Is the pencil longer or shorter than the book? Circle.", svg=cmp([("string", 5), ("pencil", 7), ("book", 5)]), work=W2("longer", "shorter"), a="longer"),
        dict(stars=1, prompt="The string is as long as the scarf. Which is shorter? Circle.", svg=cmp([("scarf", 8), ("string", 8), ("belt", 6)]), work=W2("scarf", "belt"), a="belt"),
        dict(stars=1, prompt="Are the 2 ribbons the same length? Circle.", svg=cmp([("red ribbon", 6), ("string", 6), ("blue ribbon", 6)], u=46), work=fr(pick("yes", "no")), a="yes"),
        dict(stars=2, prompt="Which is longer, the leaf or the stick? Use the string.", svg=cmp([("leaf", 3), ("string", 5), ("stick", 8)]), work=W2("leaf", "stick"), a="stick"),
        dict(stars=2, wide=True, prompt="Path A is not straight. Use a string. Which path is longer?", svg=paths(9, 11, u=44), work=W2("A", "B"), a="B"),
        dict(stars=2, prompt="Order the lengths. Start with the longest.", svg=cmp([("belt", 4), ("string", 6), ("rope", 8)], letters=True), work=fr("{B}, {B}, {B}"), a="C, B, A"),
        dict(stars=3, wide=True, prompt="The string is as long as the door. The rug is longer than the string. Which is longer, the door or the rug?", svg=None,
             work=W2("door", "rug"), a="rug"),
        dict(stars=3, wide=True, prompt="Hamad says: “The string is as long as the table.” Explain why Hamad is wrong.", svg=cmp([("string", 5), ("table", 8)], at={0: 3}, dash=False),
             work=fr("Start at the " + pick("end", "middle") + ".") + fr("The table is " + pick("longer", "shorter") + "."), a="end; longer"),
    ],
    exit=[
        dict(wide=True, prompt="Look at the string. Circle True or False. “The lamp is longer than the bed.”", svg=cmp([("bed", 8), ("string", 8), ("lamp", 5)]), work=TF, a="False"),
        dict(wide=True, prompt="Which is shorter, the broom or the stick? Use the string.", svg=cmp([("broom", 8), ("string", 5), ("stick", 3)]), work=W2("broom", "stick"), a="stick"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 things that can not move. We use a string to help."
finish_warm(L, WARM4, "Give a ten frame for boxes 1 and 4, a ribbon and a pencil for box 2 and a number line for box 3.")

L["guide_src"] = "Awsaj custom guide (Guide D format) · 1.MD.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="To compare 2 things that can not go side by side, cut a string as long as 1 thing, move the string to the other thing, and compare: “The rug is longer than the string, so the rug is longer than the table.”",
    dnm="cut the string at the end of the first thing, and start the string at the end of the second thing. A string can bend, so it can also go along a curved path.",
    model="Real string on real things in the room: the table, the rug, the door. On the page the string is always orange.",
    avoid="Comparing by look only. Measuring with numbers: today there are no units.",
    strands=["add within 20 (fluency)", "length (last week)", "compare numbers (last month)", "subtract within 10 (last term)"],
    checks=["The stick is longer.", "No: they do not start at the same place.", "Yes: the ends match."],
    gate="if a student can not say which of 2 things side by side is longer, re-teach lining up the ends before using a string.",
    vocab=[("as long as", "the same length"), ("longer", "has more length"), ("shorter", "has less length")],
    words=["“Can we put the table next to the rug? No. So we use a string.”", "“Where does the string start? Where does it stop?”",
           "“Is the rug longer or shorter than the string?”"],
    routine="Put the string on thing 1. Cut it at the end. Move it to thing 2. Start at the same end. Compare. Say the sentence.",
    route=["Two things that can not move.", "Cut a string as long as thing 1.", "Move it: is thing 2 longer or shorter than the string?",
           "Say: “So the ___ is longer than the ___.”", "The string in the middle: 1 thing longer, 1 thing shorter.", "A curved path: lay the string on it, then pull it straight."],
    ido_watch=["<b>Compares the string and the desk, then stops:</b> “The string is as long as the shelf. So what do we know about the shelf?”",
               "<b>Picks the string as the answer:</b> “The string only helps. Which thing is longer?”"],
    talk="Partner A holds the string at 1 end. Partner B finds the other end. Both say “The ___ is longer than the ___.” Swap.",
    wedo_watch=["<b>Says path B is longer because it looks longer:</b> “Pull the string straight. Now look.”", "<b>Agrees with Sara:</b> “The string is as long as the door. Is the board longer than the string?”"],
    stuck="Give a real string and 2 real things. Do the 3 steps with your hands: cut, move, compare.",
    indep="Check every student's first ★ problem within 2 minutes. Keep string and scissors at a station. Read each question aloud.",
    skip="Protect: cut, move, compare. Leave the ★★★ problems until 1 string and 2 things is secure.",
    exits=["False: the lamp is shorter than the string, and the string is as long as the bed.", "stick: uses the string in the middle."],
    show="Show the bed and the lamp. “Sara says the lamp is longer. Who can use the string to show it is not?”",
    stems="“The ___ is as long as the string.” “The ___ is longer than the string.” “So the ___ is longer than the ___.”",
    support="String, scissors, tape, 2 things in the room that can not move, paper strips.",
)
L["learn_guide"] = gd(intro="In this part we learn how a string helps us compare.",
                      point="The string is as long as the table. The rug is longer than the string. So the rug is longer than the table.",
                      ell="Do it with real string: “cut”, “move”, “compare”. Students echo each word with the action.",
                      student="“The rug is longer than the string. So the rug is longer than the table.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold a string on a real table with a partner. The teacher cuts it. They carry it to the rug.",
                      watch="Students who start the string in the middle of the rug. Response: “Start at the end.”")

LONG = "Frame: “The {0} is longer than the {1}.”"
SHORT = "Frame: “The {0} is shorter than the {1}.”"
attach(L, {
    "prereq": [
        N("In this problem we compare 2 things side by side.", "They start at the same place. The stick goes farther.", ["Look at the start: the same.", "Look at the other end.", "Circle stick."],
          LONG.format("stick", "crayon"), "Lay a real crayon and a real stick side by side.", "Circling crayon. Response: “Which one goes farther?”"),
        N("In this problem we look at the start.", "The pen starts later. We must line up the ends before we compare.", ["Look at the start of the pencil.", "Look at the start of the pen.", "Circle no."],
          "Frame: “They do not start at the same place.”", "Use 2 real pencils. Slide 1 along.", "Circling yes. Response: “Point to where each one starts.”"),
        N("In this problem we check for the same length.", "The box and the string start together and stop together, so they are the same length.", ["Look at the start: the same.", "Look at the other end: the same.", "Circle yes."],
          "Frame: “The string is as long as the box.”", "Hold a string on a real box.", "Circling no. Response: “Do both ends match?”"),
    ],
    "ido": [
        N("In this problem the shelf and the desk can not move.", "The string is as long as the shelf. The desk is longer than the string, so it is longer than the shelf.",
          ["The string is as long as the shelf.", "Is the desk longer than the string? Yes.", "Circle desk."], LONG.format("desk", "shelf"),
          "Use real string on a real shelf and desk.", "Circling shelf. Response: “Which one goes past the string?”", say="“The string helps us. It is as long as the shelf.”"),
        N("In this problem we find the shorter one.", "The string is as long as the bench. The mat stops before the end of the string, so the mat is shorter.",
          ["The string is as long as the bench.", "Is the mat shorter than the string? Yes.", "Circle mat."], SHORT.format("mat", "bench"),
          "Point to the end of the string first, then the end of the mat.", "Circling bench (reads longer). Response: “We want the shorter one.”"),
        N("In this problem the string is in the middle.", "The window is longer than the string. The picture is shorter than the string. So the window is longer than the picture.",
          ["Compare the window and the string: longer.", "Compare the picture and the string: shorter.", "Circle window."], LONG.format("window", "picture"),
          "Cover the picture first. Then cover the window.", "Saying we can not tell. Response: “Which one is longer than the string?”", say="“Compare each thing with the string.”"),
    ],
    "wedo": [
        N("In this problem the string is in the middle.", "The ribbon is longer than the string and the crayon is shorter than the string, so the ribbon is longer.",
          ["Ribbon and string: longer.", "Crayon and string: shorter.", "Circle ribbon."], LONG.format("ribbon", "crayon"),
          "Use a real ribbon, string and crayon.", "Looking only at the crayon. Response: “Compare both with the string.”"),
        N("In this problem 1 path bends.", "A string can bend. Lay it on path A. Pull it straight. It is longer than path B, so path A is longer.",
          ["The string is on path A.", "Pull the string straight.", "Compare it with path B.", "Circle A."], "Frame: “Path A is longer than path B.”",
          "Tape a curved path on the floor. Lay a string on it.", "Circling B because it is straight. Response: “Pull the string straight. Which goes farther?”"),
        N("In this problem we order 3 lengths.", "The shelf is shorter than the string. The rug is longer than the string. So the order is B, C, A.",
          ["Find the shortest: B.", "Then the string: C.", "Then the longest: A."], "Frame: “The shelf is the shortest.”", "Order 3 real strings.",
          "Starting with the longest. Response: “Start with the shortest.”"),
        N("In this problem we check Sara.", "The string is as long as the door. The board is longer than the string, so the board is longer than the door. Sara is wrong.",
          ["The string is as long as the door.", "The board is longer than the string.", "Circle False."], "Frame: “False. The board is longer than the door.”",
          "Use a string on a real door and a real board.", "Circling True. Response: “Which one goes past the string?”"),
    ],
    "youdo": [
        N("In this problem the book is as long as the string.", "The pencil is longer than the string, so it is longer than the book.", ["Book and string: the same.", "Pencil and string: longer.", "Circle longer."],
          LONG.format("pencil", "book"), "Use a real book, string and pencil.", "Circling shorter. Response: “Which one goes past the string?”", tell="“Compare each thing with the string.”"),
        N("In this problem we find the shorter one.", "The belt stops before the end of the string, so it is shorter than the scarf.", ["Scarf and string: the same.", "Belt and string: shorter.", "Circle belt."],
          SHORT.format("belt", "scarf"), "Use a real scarf, string and belt.", "Circling scarf. Response: “We want the shorter one.”", tell="“Read the word: shorter.”"),
        N("In this problem both ribbons are as long as the string.", "Both ribbons start and stop with the string, so they are the same length.", ["Red ribbon and string: the same.", "Blue ribbon and string: the same.", "Circle yes."],
          "Frame: “The ribbons are the same length.”", "Cut 2 paper ribbons with 1 string.", "Circling no. Response: “Do both ends match the string?”", tell="“Look at both ends.”"),
        N("In this problem the string is in the middle.", "The stick is longer than the string. The leaf is shorter than the string.", ["Leaf and string: shorter.", "Stick and string: longer.", "Circle stick."],
          LONG.format("stick", "leaf"), "Use a real leaf, string and stick.", "Circling leaf. Response: “Which one goes past the string?”", tell="“Compare each thing with the string.”"),
        N("In this problem 1 path bends.", "Pull the string straight. It is shorter than path B, so path B is longer.", ["The string is on path A.", "Pull the string straight.", "Compare it with path B.", "Circle B."],
          "Frame: “Path B is longer than path A.”", "Lay a string on a curved line. Pull it straight.", "Circling A because it bends. Response: “Look at the straight string.”", tell="“Look at the string when it is straight.”"),
        N("In this problem we order 3 lengths.", "The rope is longer than the string. The belt is shorter than the string. So the order is C, B, A.", ["Find the longest: C.", "Then the string: B.", "Then the shortest: A."],
          "Frame: “The rope is the longest.”", "Order 3 real strings.", "Starting with the shortest. Response: “Start with the longest.”", tell="“Read the start word: longest.”"),
        N("In this problem there is no picture.", "The string is as long as the door. The rug is longer than the string, so the rug is longer than the door.", ["Draw the door and the string: the same.", "Draw the rug: longer.", "Circle rug."],
          LONG.format("rug", "door"), "Act it out with paper strips.", "Circling door. Response: “Draw the 3 things from the same start.”", tell="“Draw it. Start each one at the same place.”",
          reveals="Compares with a string and no picture. Skip if overloaded."),
        N("In this problem Hamad starts at the wrong place.", "The string starts in the middle of the table. It must start at the end. The table is longer than the string.", ["Look where the string starts.", "Circle end.", "Circle longer."],
          "Frame: “The string must start at the end of the table.”", "Hold a short string on a real table. Slide it to the end.", "Agreeing with Hamad. Response: “Do both ends match?”", tell="“Look at both ends of the string.”",
          reveals="Explains why the ends must match. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we check a sentence.", "The bed is as long as the string. The lamp is shorter than the string, so it is shorter than the bed.", ["Compare each with the string.", "Circle False."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling True. Note it.", reveals="Compares 2 things with a string."),
        N("In this problem the string is in the middle.", "The broom is longer than the string. The stick is shorter than the string.", ["Compare each with the string.", "Circle stick."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling broom. Note it.", reveals="Uses the string in the middle."),
    ],
})

# ---- the tools: the things and the string on 1 start line, the lengths of the picture ("ends" says which 2 things are compared)
COL = {"string": "orange"}
HUE = ["blue", "green", "purple"]


def um(rows, job=None):
    k, it = 0, []
    for n, c in rows:
        it.append((n, c, COL.get(n) or HUE[k % 3])); k += n not in COL
    d = UM(it)
    if job: d["job"] = job
    return d


def RUL(a, b, ask=None):
    a, b = [(n.replace("path", "Path"), c) for n, c in (a, b)]
    return {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": max(a[1], b[1]), "job": dict({"t": "ab", "L": [[a[0] if a[0][-2:] in (" A", " B") else "The " + a[0], a[1]], [b[0] if b[0][-2:] in (" A", " B") else "The " + b[0], b[1]]]}, **({"ask": ask} if ask else {}))}




def ST(a, b, s, who, eq, fin, echo, win, why=None, say=None):
    """Show me for a string problem (tk/unitmeasure.js, job string): the string goes to thing a, then to thing b."""
    j = dict(t="string", L=[list(a), list(b)], s=s, who=who, eq=list(eq), fin=fin, echo=echo, win=win)
    if why: j["why"] = why
    if say: j["say"] = say
    return um([a, ("string", s), b], j)


def longer(a, b, s, who="mid"):
    w, o_ = (a, b) if a[1] > b[1] else (b, a)
    return ST(a, b, s, who, ("Longer:", w[0]), f"So the {w[0]} is longer than the {o_[0]}. Circle [{w[0]}].", f"The <b>{w[0]}</b> is longer than the {o_[0]}.", 0 if w is a else 1)


def shorter(a, b, s, who="mid"):
    w, o_ = (a, b) if a[1] < b[1] else (b, a)
    return ST(a, b, s, who, ("Shorter:", w[0]), f"So the {w[0]} is shorter than the {o_[0]}. Circle [{w[0]}].", f"The <b>{w[0]}</b> is shorter than the {o_[0]}.", 0 if w is a else 1)


R_SHELF = longer(("shelf", 6), ("desk", 8), 6, 0)
R_MAT = shorter(("bench", 8), ("mat", 5), 8, 0)
R_WIN = longer(("window", 8), ("picture", 4), 6)
R_RIB = longer(("ribbon", 8), ("crayon", 4), 6)
R_PA = ST(("path A", 10), ("path B", 8), 10, 0, ("Longer:", "A"), "So path A is longer than path B. Circle [A].", "Path <b>A</b> is longer.", 0, "A string can bend, so it can go along a curved path.",
          ["Path A is not straight. We can not see which path is longer.", "Lay the string on path A. Now pull the string straight.", "Move the string to path B. Path B stops before the end of the string."])
def OR(rows, down=False):
    """order 3 things: count the cubes under each one, then put them in order."""
    hue = {"rug": "blue", "rope": "blue", "shelf": "green", "belt": "green", "string": "orange"}
    w = "longest" if down else "shortest"
    return dict(UM([("ABC"[i] + " " + n, c, hue[n]) for i, (n, c) in enumerate(rows)]),
                job=dict(t="order", head="Order", down=1 if down else 0, say=["They all start at the same line. Good.", f"Start with the {w}. The order is", f"We start with the {w} one."]))


R_ORD = OR([("rug", 8), ("shelf", 4), ("string", 6)])
R_SARA = ST(("door", 5), ("board", 8), 5, 0, ("Is Sara right?", "False"), "So the board is longer than the door. Sara is wrong. Circle [False].", "The <b>board</b> is longer than the door.", 1)
R_PEN = ST(("pencil", 7), ("book", 5), 5, 1, ("The pencil is", "longer"), "So the pencil is [longer] than the book.", "The pencil is <b>longer</b> than the book.", 0)
R_BELT = shorter(("scarf", 8), ("belt", 6), 8, 0)
R_SAME = ST(("red ribbon", 6), ("blue ribbon", 6), 6, "both", ("The same length?", "yes"), "So the 2 ribbons are the same length. Circle [yes].", "The ribbons are the <b>same</b> length.", [0, 1], "Both ribbons start and stop with the string.")
R_LEAF = longer(("leaf", 3), ("stick", 8), 5)
R_PB = ST(("path A", 9), ("path B", 11), 9, 0, ("Longer:", "B"), "So path B is longer than path A. Circle [B].", "Path <b>B</b> is longer.", 1, "A string can bend, so it can go along a curved path.",
          ["Path A is not straight. We can not see which path is longer.", "Lay the string on path A. Now pull the string straight.", "Move the string to path B. Path B goes past the end of the string."])
R_ORD2 = OR([("belt", 4), ("string", 6), ("rope", 8)], True)
R_RUG = longer(("door", 5), ("rug", 8), 5, 0)
R_HAM = um([("string", 5), ("table", 8)], dict(t="pick", i=1, word="longer", off=[3, 0], head="The table is", res="longer", say="Now both start at the end. The table is * than the string.", echo="Start the string at the <b>end</b>."))
R_LAMP = ST(("bed", 8), ("lamp", 5), 8, 0, ("True or false:", "False"), "So the lamp is shorter than the bed. Circle [False].", "The lamp is <b>shorter</b> than the bed.", 0)
R_BRO = shorter(("broom", 8), ("stick", 3), 5)


def card(a, b, how, say, tool, draw=None):
    """one support card: do it with real string, then draw it."""
    return S(["Put a real string on the " + a + ". Cut it at the end." if how == "cut" else "Hold 1 string. Compare it with the " + a + ".",
              "Move the string to the " + b + ". Start at the same end.", "Look at the other end. Which one is longer?"],
             draw or [f"Draw 3 lines from the same start: the {a}, the string, the {b}.", "Look at the other ends."], say, [tool])


CARDS = {
    "prereq": [
        S(["Put a real crayon and a real stick side by side.", "Line up 1 end.", "Look at the other end."], ["Draw 2 lines from the same start.", "Look at the other ends."], "“Same start. Which one goes farther?”", [UM([("crayon", 5, "blue"), ("stick", 7, "green")])]),
        S(["Put 2 pencils side by side.", "Slide 1 pencil along.", "Do they start at the same place?"], ["Draw a line down from the start of the pencil.", "Does the pen start on the line?"], "“Line up the ends first.”", [UM([("pencil", 6, "blue"), ("pen", 6, "green")])]),
        S(["Hold a string on a box.", "Look at both ends of the string."], ["Draw a box. Draw a string under it.", "Do both ends match?"], "“Both ends match: the same length.”", [UM([("box", 6, "blue"), ("string", 6, "orange")])]),
    ],
    "ido": [card("shelf", "desk", "cut", "“The string is as long as the shelf. Is the desk longer?”", R_SHELF),
            card("bench", "mat", "cut", "“The string is as long as the bench. Is the mat shorter?”", R_MAT),
            card("window", "picture", "mid", "“Compare each one with the string.”", R_WIN)],
    "wedo": [card("ribbon", "crayon", "mid", "“Compare each one with the string.”", R_RIB),
             S(["Tape a curved path and a straight path on the floor.", "Lay a string on the curved path. Cut it at the end.", "Pull the string straight. Put it on the straight path."],
               ["Draw the string as a straight line.", "Draw path B under it from the same start."], "“A string can bend. Then we pull it straight.”", [R_PA]),
             S(["Cut 3 strings: long, short, in the middle.", "Line up 1 end.", "Put them in order."], ["Draw 3 lines from the same start.", "Write 1 on the shortest line."], "“Shortest first.”", [R_ORD]),
             card("door", "board", "cut", "“The string is as long as the door. Is the board longer?”", R_SARA)],
    "youdo": [card("book", "pencil", "cut", "“The string is as long as the book. Is the pencil longer?”", R_PEN),
              card("scarf", "belt", "cut", "“The string is as long as the scarf. Is the belt shorter?”", R_BELT),
              card("red ribbon", "blue ribbon", "cut", "“Do both ends match the string?”", R_SAME),
              card("leaf", "stick", "mid", "“Compare each one with the string.”", R_LEAF),
              S(["Draw a curved path on the floor.", "Lay a string on it. Cut it at the end.", "Pull the string straight. Put it on path B."], ["Draw the string as a straight line.", "Draw path B under it from the same start."], "“Pull it straight. Then compare.”", [R_PB]),
              S(["Cut 3 strings: long, short, in the middle.", "Line up 1 end.", "Put them in order."], ["Draw 3 lines from the same start.", "Write 1 on the longest line."], "“Longest first.”", [R_ORD2]),
              card("door", "rug", "cut", "“The rug goes past the string. Does it go past the door?”", R_RUG),
              S(["Put a short string on a table. Start in the middle.", "Does the string start at the end? No.", "Slide the string to the end. Look again."], ["Draw the table.", "Draw the string from the end of the table."], "“Start at the end.”", [R_HAM])],
    "exit": [card("bed", "lamp", "cut", "“The string is as long as the bed. Is the lamp longer?”", R_LAMP),
             card("broom", "stick", "mid", "“Compare each one with the string.”", R_BRO)],
}
add_support(L, CARDS)

warm_guides(L, [
    W("In this box we add 8 and 5.", ["Show 8 on a ten frame.", "Move 2 from the 5 to fill it.", "10 and 3 is 13."], "Make 10 first: 5 is 2 and 3.",
      "Frame: “8 + 5 = ___.”", "Use two ten frames.", "Writing 12. Response: “Fill the frame. How many are left?”", [TENF(8, 5)],
      S(["Put 8 and 5 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 3 is 13."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 3 more."], "“Make 10. 10 and 3 is 13.”", [TENF(8, 5), NL(0, 20, [8, 10, "+2"], [10, 13, "+3"])])),
    W("In this box we compare 2 lengths.", ["They start at the same place.", "Look at the other ends.", "The ribbon goes farther. Circle ribbon."], "Same start: the one that goes farther is longer.",
      "Frame: “The ribbon is longer than the pencil.”", "Lay a real ribbon and a real pencil side by side.", "Circling pencil. Response: “Which one goes farther?”", [UM([("ribbon", 8, "red"), ("pencil", 6, "yellow")])],
      S(["Put a ribbon and a pencil side by side.", "Line up 1 end.", "Look at the other end."], ["Draw 2 lines from the same start."], "“Same start. Which one goes farther?”", [UM([("ribbon", 8, "red"), ("pencil", 6, "yellow")])])),
    W("In this box we compare 36 and 63.", ["Look at the tens first.", "36 has 3 tens. 63 has 6 tens.", "Write <."], "Compare the tens first.",
      "Frame: “36 is less than 63.”", "Build both with rods and cubes.", "Writing > (6 ones is more than 3 ones). Response: “Which has more tens?”", [{"k": "compare", "a": 36, "b": 63, "towers": False}],
      S(["Build 36 and 63 with rods and cubes.", "63 has 3 more rods."], ["Mark 36 and 63 on a number line from 0 to 100.", "36 comes first: it is less."], "“More tens means greater.”", [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [36, 63]}])),
    W("In this box we take 3 away from 10.", ["Show 10 on a ten frame.", "Take 3 away.", "Count what is left: 7."], "Take away: the answer is less than 10.",
      "Frame: “10 − 3 = ___.”", "Use 10 real counters on a ten frame.", "Writing 13 (adding). Response: “Take away.”", [{"k": "tenframe", "count": 10}],
      S(["Put 10 counters on a ten frame.", "Take 3 off.", "Count: 7 left."], ["Draw 10 dots.", "Cross out 3. 7 left."], "“10 take away 3 is 7.”", [{"k": "tenframe", "count": 10}, NL(0, 10, [10, 7, "−3"])])),
])

from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402


def LIE(a, b, ask="longer", then=None, order=None):
    w = dict(do="tall", names=[a[0].replace("path ", ""), b[0].replace("path ", "")], h=[a[1], b[1]], ask=ask, lie=1)
    if then: w["then"] = then
    return dict(k="cube", towers=[a[1], b[1]], work=w)


def ORD(rows, ask):
    return {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": max(c for _, c in rows), "job": {"t": "ab", "L": [["ABC"[i], c] for i, (_, c) in enumerate(rows)], "ask": "order " + ask}}


def _two(job, a, b, ask="longer", then=None):
    return [job, RUL(a, b, "shortest" if ask == "shorter" else None), LIE(a, b, ask, then)]


BEST = {
    "warm": [
        [TENF(8, 5), NL(0, 20, [8, 10, "+2"], [10, 13, "+3"]), {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [um([("ribbon", 8), ("pencil", 6)], dict(t="pick", i=0, word="longer", res="ribbon", say="So the * is longer than the pencil.", echo="Same start: the <b>ribbon</b> goes farther.")), RUL(("ribbon", 8), ("pencil", 6)), LIE(("ribbon", 8), ("pencil", 6))],
        [{"k": "compare", "a": 36, "b": 63, "towers": False}, {"k": "bundles", "tens": 3, "ones": 6}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [36, 63]}],
        [{"k": "tenframe", "count": 10}, NL(0, 10, [10, 7, "−3"]), {"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}],
    ],
    "prereq": [
        _two(um([("crayon", 5), ("stick", 7)], dict(t="pick", i=1, word="longer", res="stick", say="So the * is longer than the crayon.", echo="Same start: the <b>stick</b> goes farther.")), ("crayon", 5), ("stick", 7)),
        [um([("pencil", 6), ("pen", 6)], dict(t="pick", i=1, word="no", off=[0, 2], head="Same start?", res="no", say="Now they start at the same place. Before, they did not. Circle *.", echo="Line up the ends <b>first</b>."))],
        [um([("box", 6), ("string", 6)], dict(t="pick", i=1, word="as long as", head="As long as the box?", res="yes", say="So the string is as long as the box. Circle *.", echo="Both ends <b>match</b>.")), RUL(("box", 6), ("string", 6), "same")],
    ],
    "ido": [_two(R_SHELF, ("shelf", 6), ("desk", 8)), _two(R_MAT, ("bench", 8), ("mat", 5), "shorter"), _two(R_WIN, ("window", 8), ("picture", 4))],
    "wedo": [_two(R_RIB, ("ribbon", 8), ("crayon", 4)), _two(R_PA, ("path A", 10), ("path B", 8)), [R_ORD, ORD([("rug", 8), ("shelf", 4), ("string", 6)], "shortest")], _two(R_SARA, ("door", 5), ("board", 8), then="So Sara is wrong: [False].")],
    "youdo": [_two(R_PEN, ("pencil", 7), ("book", 5)), _two(R_BELT, ("scarf", 8), ("belt", 6), "shorter"), [R_SAME, RUL(("red ribbon", 6), ("blue ribbon", 6), "same")],
              _two(R_LEAF, ("leaf", 3), ("stick", 8)), _two(R_PB, ("path A", 9), ("path B", 11)), [R_ORD2, ORD([("belt", 4), ("string", 6), ("rope", 8)], "longest")], _two(R_RUG, ("door", 5), ("rug", 8)),
              _two(R_HAM, ("table", 8), ("string", 5))],
    "exit": [_two(R_LAMP, ("bed", 8), ("lamp", 5), then="So it is [False] that the lamp is longer."), _two(R_BRO, ("broom", 8), ("stick", 3), "shorter")],
}
_sb(L, BEST)
_sst(L, {k: [tuple((v + v)[:2]) for v in rows] for k, rows in BEST.items()})
