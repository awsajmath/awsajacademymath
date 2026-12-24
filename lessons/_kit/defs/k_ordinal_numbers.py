"""Kindergarten · Ordinal numbers.
Sources: WRM Y1 Summer Block 3 (Position and direction) Step 5 teaching slides, worksheet and its Guide D teaching guide.
Ordinal numbers say the position of one thing in a line, counted from an agreed start (a green “front” flag): 1st,
2nd, 3rd, 4th, 5th, 6th and last. “3rd” names ONE thing, not 3 things. If the line changes, count again from the
front. Year build yb40 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, line_up, row, balance,
                        cubes_row, cards, svgw, T, W, INK, RED, BLU, YEL, GRN)

PUR, ORA, WHT = "#8e5cc2", "#f28c28", "white"
C5 = [f"cube:{c}" for c in (RED, BLU, YEL, GRN, PUR)]


def blank_line(n, kind="cube", s=78):
    """n empty cubes (or stars) to color, with the front flag."""
    pic = line_up([f"cube:{WHT}"] * n if kind == "cube" else ["star"] * n, s=s)
    if kind == "star":
        pic = pic.replace('fill="#f28c28"', 'fill="white"')
    return W(pic)


def match(top, bottom, w=120, h=64, gap=40, fs=32, vgap=110):
    """two rows of word cards to match with lines (bottom row in a different order)."""
    n = len(top)
    b = ""
    for j, items in enumerate((top, bottom)):
        for i, t in enumerate(items):
            x, y = 6 + i * (w + gap), 6 + j * (h + vgap)
            b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#eef4fb" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
                  + T(x + w / 2, y + h / 2 + fs * 0.36, t, fs))
            b += f'<circle cx="{x+w/2}" cy="{y+(h+8 if j == 0 else -8)}" r="6" fill="{INK}" data-cell="0"/>'
    return W(svgw(12 + n * (w + gap) - gap, 12 + 2 * h + vgap, b))


def drawrow(n=3, s=96):
    """n empty boxes in a line with the front flag (draw shapes in order)."""
    b = (f'<line x1="30" y1="6" x2="30" y2="{s+6}" stroke="{INK}" stroke-width="3"/>'
         f'<polygon points="30,6 58,16 30,26" fill="{GRN}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>' + T(30, s + 34, "front", 24))
    for i in range(n):
        b += f'<rect x="{74+i*(s+18)}" y="6" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.4" data-cell="1"/>'
        b += T(74 + i * (s + 18) + s / 2, s + 34, ["1st", "2nd", "3rd", "4th"][i], 24, w="400")
    return W(svgw(80 + n * (s + 18), s + 44, b))


WARM4 = [
    calc("3 + 3 =", "6", "Addition", "fluency"),
    Wm(wq("Circle the circle.", row(["square", "circle", "triangle"], s=80, gap=30)), "the circle", "Which shape is the circle?", "Shape", "last term"),
    Wm(wq("Circle the lighter one.", balance("book", "apple", tip="left", s=80, W=330)), "the apple",
       "Which is lighter: the book or the apple?", "Mass", "last week"),
    calc("9 − 4 =", "5", "Subtraction", "last month"),
]

L = dict(
    id="K_Ordinal_numbers", warm_h=30, check_h=48,
    tools=["objects", "numcards", "numbertrack"],
    grade="Kindergarten",
    title="Ordinal numbers",
    ican="I can say the position of a thing in a line: 1st, 2nd, 3rd and last.",
    ccss="K.CC.B.4 (readiness)",
    wrm="WRM Year 1 · Summer Block 3 · Step 5",
    prereq=[
        dict(q=wq("Count the cubes.", cubes_row([RED, BLU, YEL, GRN, PUR, ORA], s=46, gap=8), "{B}"), a="6", slide="How many cubes?"),
        dict(q=wq("What comes next?", trk([3, 4, 5, None], cell=64, h=60, fs=30)), a="6", slide="3, 4, 5, ___"),
        dict(q=wq("Circle the car at the front.", line_up(["car"] * 3, s=70, cols=[RED, BLU, GRN])), a="the red car",
             slide="Which car is at the front of the line?"),
    ],
    intro=dict(
        vocab=[("1st", "first: at the front"), ("last", "at the end of the line"), ("position", "the place in the line")],
        svg=line_up(C5),
        rule="Start at the front. Point and count: 1st, 2nd, 3rd, 4th, 5th. The one at the end is last.",
        stem="The ___ one is the ___.",
    ),
    ido=[
        dict(wide=True, prompt="Start at the front. Circle the 3rd cube.", svg=line_up(C5), a="the yellow cube",
             notes="Point from the front: 1st, 2nd, 3rd. The 3rd cube is yellow. 3rd is 1 cube."),
        dict(wide=True, prompt="Circle the last car.", svg=line_up(["car"] * 4, cols=[RED, BLU, GRN, YEL]), a="the yellow car",
             notes="The front is by the flag. The last car is at the other end: the yellow car. It is also the 4th."),
    ],
    wedo=[
        dict(prompt="Match the cards. Draw lines.", svg=match(["1st", "2nd", "3rd"], ["second", "third", "first"]),
             a="1st to first, 2nd to second, 3rd to third", notes="1st is first, 2nd is second, 3rd is third. Same position, 2 ways to write it."),
        dict(wide=True, prompt="Start at the front. Circle the 4th shape.", svg=line_up(["circle", "square", "triangle", "star", "heart"]),
             a="the star", notes="Point from the flag: 1st circle, 2nd square, 3rd triangle, 4th star."),
        dict(wide=True, prompt="Color the 5th cube.", svg=blank_line(6), a="the 5th cube from the front",
             notes="Point and count from the front: 1st, 2nd, 3rd, 4th, 5th. Color that one only."),
        dict(prompt="The red cube is taken away. What position is the yellow cube now?",
             svg=line_up([f"cube:{c}" for c in (RED, BLU, YEL, GRN)]), work=mc(["1st", "2nd", "3rd"]), a="b) 2nd",
             notes="Now the blue cube is at the front: 1st. The yellow cube is 2nd. Count again from the front."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Start at the front. Circle the 2nd apple.", svg=line_up(["apple"] * 4, s=70), a="the 2nd apple from the front"),
        dict(wide=True, stars=1, prompt="Circle the last cube.", svg=line_up([f"cube:{c}" for c in (GRN, RED, YEL, BLU)], s=70), a="the blue cube"),
        dict(wide=True, stars=1, prompt="What position is the star?", svg=line_up(["circle", "star", "square", "heart"], s=70), work=mc(["1st", "2nd", "3rd"]),
             a="b) 2nd"),
        dict(wide=True, stars=2, prompt="Color the 4th cube.", svg=blank_line(6, s=70), a="the 4th cube from the front"),
        dict(wide=True, stars=2, prompt="Start at the front. Circle the 5th ball.", svg=line_up(["ball"] * 6, s=62), a="the 5th ball from the front"),
        dict(stars=2, prompt="The front is on the right. What position is the green cube?",
             svg=line_up([f"cube:{c}" for c in (RED, GRN, BLU, YEL, PUR)], s=66, front="right"), work=mc(["2nd", "3rd", "4th"]), a="c) 4th"),
        dict(stars=3, prompt="Draw the shapes. 1st: a circle. 2nd: a square. 3rd: a triangle.", svg=drawrow(3),
             a="circle, square, triangle from the front"),
        dict(wide=True, stars=3, prompt="Dalal says: “3rd means 3 cubes.” Circle True or False. Explain why.", svg=line_up(C5[:4], s=66),
             work=TF, a="False. 3rd is 1 cube: the one in place 3."),
    ],
    exit=[
        dict(wide=True, prompt="Start at the front. Circle the 3rd one.", svg=line_up(["bear", "ball", "apple", "car"], s=80, cols=[RED] * 4),
             a="the apple"),
        dict(wide=True, prompt="Color the 5th star. Is it the last one? Circle.", svg=blank_line(5, "star", s=72), work=fr(pick("Yes", "No")),
             a="the 5th star; Yes, it is last"),
    ],
)
L["student_intro"] = "In this lesson we will say positions in a line: 1st, 2nd, 3rd and last."
finish_warm(L, WARM4, "Use 3 and 3 cubes; trace each shape; point to the side that is up; take 4 cubes from 9.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 3 · Step 5 · Ordinal numbers"
L["guide_url"] = "https://drive.google.com/file/d/16pCRBhnFyTJQfEvgBWT8CVN5S8_-2O_w/view"
L["guide"] = guide(
    one="Ordinal numbers say the position of one thing in a line, counted from the front: “The ___ one is the ___.”",
    dnm="always count from the agreed front. “3rd” names ONE thing, not 3 things.",
    model="A real line of children or objects with the front marked; point and count 1st, 2nd, 3rd while touching each one.",
    avoid="Positions past 6th for most students. Adding or comparing positions as numbers.",
    strands=["addition (fluency)", "shape (last term)", "mass (last week)", "subtraction (last month)"],
    checks=["6 cubes.", "3, 4, 5, 6.", "The red car is at the front."],
    gate="if a child cannot say who is first and last in a real line, line up 4 children and point before any 1st, 2nd.",
    vocab=[("1st", "first: at the front"), ("last", "at the end"), ("position", "the place in the line")],
    words=["“Which end do we start counting from?”", "“Point and count: 1st, 2nd, 3rd.”", "“Is that a position or how many? Show me.”"],
    routine="Point to the front, count, say the position, match the word.",
    route=["Line up real objects. Agree the front.", "Point and count: “1st, 2nd, 3rd” touching each one.",
           "Match the words to 1st, 2nd, 3rd.", "Find the thing at a position: “Which is 4th?”", "Change the line: count again from the front."],
    ido_watch=["<b>Circles 3 cubes for “3rd”:</b> “3rd is one cube: the one in place 3.”",
               "<b>Counts from the wrong end:</b> “Where is the flag? Start there.”"],
    talk="Partner A says a position. Partner B points to it in a line of cubes. Swap.",
    wedo_watch=["<b>Matches 1st to third:</b> “Say it: first is 1st.”", "<b>Keeps yellow as 3rd after the red goes:</b> “Count again from the front.”"],
    stuck="Give the forced choice “Is this 1st or 2nd?” Touch each one as you say the position.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes and a “front” flag card on the tables.",
    skip="Protect: count from the front to 1st to 5th and last. Leave the front-on-the-right and ★★★ problems until that is secure.",
    exits=["the apple: counts from the front to a position.", "Yes: links 5th and last to the end."],
    show="A line of 5 cubes. “What color is the 4th cube? How did you count?” Then take one away: “What position is it now?”",
    stems="“The ___ one is the ___.” “This is 1st, this is 2nd.” “We start counting from the front.”",
    support="Cubes, a green “front” flag card, word cards first to sixth and last, 1st to 6th cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: 1st, last, position.",
                      point="Ordinal numbers tell the place in a line. We always start at the front. 3rd is one thing, the one in place 3.",
                      ell="Line up 3 children. Touch each: “1st, 2nd, 3rd.” Point to the end: “last.” Students echo.",
                      student="“The red one is 1st.” Rehearse: choral, partner, on your own.",
                      tier2="Use a real line of 3 cubes first. Put a flag card at the front. Add more cubes when secure.")

OB = lambda kind, n: {"k": "objects", "kind": kind, "n": n}
NC = {"k": "numcards", "from": 1, "to": 6}
LINE = lambda kind, *cols: {"k": "objects", "items": [{"kind": kind, "n": 1, "color": c} for c in cols]}
attach(L, {
    "prereq": [
        N("In this problem we count cubes.", "We count each cube once.", ["Touch each cube.", "Count to 6.", "Write 6."],
          "Frame: “There are 6 cubes.”", "Touch and count real cubes.", "Writing 5. Response: “Touch each one.”",
          stuck="Gate: if counting to 6 is not secure, count a line of 6 objects first.", tools=[LINE("cube", "red", "blue", "yellow", "green", "purple", "orange")]),
        N("In this problem we say the next number.", "After 5 comes 6.", ["Say 3, 4, 5.", "Say the next number.", "Write 6."],
          "Choral count.", "Point along a number track.", "Writing 7. Response: “Say it again: 3, 4, 5 ...”", tools=[{"k": "numbertrack", "from": 1, "to": 6, "hide": [6]}]),
        N("In this problem we find the front.", "The flag shows the front. The red car is at the front.", ["Find the flag.", "Look at the car next to it.", "Circle it."],
          "Gesture: point to the front of the class line.", "Line up 3 toy cars.", "Circling the green car. Response: “Where is the flag?”",
          tools=[LINE("car", "red", "blue", "green")]),
    ],
    "ido": [
        N("In this problem we find the 3rd cube.", "Count positions from the front: 1st, 2nd, 3rd. The 3rd cube is yellow. It is 1 cube.",
          ["Start at the flag.", "Point: 1st, 2nd, 3rd.", "Circle the yellow cube."], "Frame: “The yellow one is 3rd.”",
          "Touch real cubes in a line.", "Circling 3 cubes. Response: “3rd is one cube: the one in place 3.”",
          say="“Which end do we start counting from?”", student="“The yellow one is 3rd.”", tools=[LINE("cube", "red", "blue", "yellow", "green", "purple"), NC]),
        N("In this problem we find the last car.", "The last car is at the end, far from the flag.", ["Find the flag.", "Look at the other end.", "Circle that car."],
          "Frame: “The yellow car is last.”", "Line up toy cars.", "Circling the front car. Response: “Last is at the end.”",
          tools=[LINE("car", "red", "blue", "green", "yellow")]),
    ],
    "wedo": [
        N("In this problem we match words and numbers.", "1st is first. 2nd is second. 3rd is third.", ["Read 1st.", "Find first.", "Draw a line.", "Do 2nd and 3rd."],
          "Choral: “first, 1st.”", "Use word cards and number cards.", "Matching 1st to third. Response: “Say it: first is 1st.”", tools=[NC]),
        N("In this problem we find the 4th shape.", "From the front: circle, square, triangle, star. The star is 4th.",
          ["Start at the flag.", "Point: 1st, 2nd, 3rd, 4th.", "Circle the star."], "Partner talk: “The star is 4th.”",
          "Touch each shape.", "Circling the heart (5th). Response: “Say each position as you touch.”",
          tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}, {"k": "numcards", "from": 1, "to": 5}]),
        N("In this problem we color the 5th cube.", "Count from the front to 5th. Color only that cube.",
          ["Start at the flag.", "Point: 1st to 5th.", "Color the 5th."], "Frame: “I colored the 5th cube.”",
          "Touch each cube.", "Coloring 5 cubes. Response: “5th is one cube.”", tools=[OB("cube", 6)]),
        N("In this problem the line changes.", "The red cube goes. Now blue is 1st, so yellow is 2nd.",
          ["Cover the red cube.", "Count again: 1st blue, 2nd yellow.", "Circle 2nd."], "Frame: “The yellow cube is 2nd now.”",
          "Take a real cube away and recount.", "Circling 3rd. Response: “Count again from the front.”",
          reveals="Positions change when the line changes. Skip if overloaded.", tools=[LINE("cube", "red", "blue", "yellow", "green")]),
    ],
    "youdo": [
        N("In this problem we find the 2nd apple.", "From the front: 1st, 2nd.", ["Start at the flag.", "Point: 1st, 2nd.", "Circle it."],
          "Frame: “This apple is 2nd.”", "Touch each apple.", "Circling 2 apples. Response: “2nd is one apple.”",
          tell="“Start at the flag.”", tools=[OB("apple", 4)]),
        N("In this problem we find the last cube.", "The last cube is at the end, far from the flag.", ["Find the flag.", "Look at the other end.", "Circle the blue cube."],
          "Frame: “The blue cube is last.”", "Use real cubes.", "Circling the green cube. Response: “Last is at the end.”",
          tell="“Last is at the end.”", tools=[LINE("cube", "green", "red", "yellow", "blue")]),
        N("In this problem we say the star's position.", "From the front: circle 1st, star 2nd.", ["Start at the flag.", "Point: 1st, 2nd.", "Circle 2nd."],
          "Frame: “The star is 2nd.”", "Touch each shape.", "Circling 1st. Response: “Touch the circle first: 1st.”",
          tell="“Say a position for each shape.”", tools=[NC]),
        N("In this problem we color the 4th cube.", "Count from the front to 4th. Color 1 cube.", ["Start at the flag.", "Point: 1st to 4th.", "Color it."],
          "Frame: “I colored the 4th cube.”", "Touch each cube.", "Coloring 4 cubes. Response: “4th is one cube.”",
          tell="“Color only 1 cube.”", tools=[OB("cube", 6)]),
        N("In this problem we find the 5th ball.", "From the front: 1st to 5th.", ["Start at the flag.", "Point: 1st to 5th.", "Circle it."],
          "Frame: “This ball is 5th.”", "Touch each ball.", "Circling the 6th. Response: “Touch each one as you say it.”",
          tell="“Do not skip a ball.”", tools=[OB("ball", 6)]),
        N("In this problem the front is on the right.", "Start at the flag on the right: purple 1st, yellow 2nd, blue 3rd, green 4th.",
          ["Find the flag: right.", "Point from the right: 1st to 4th.", "Circle 4th."], "Frame: “The green cube is 4th.”",
          "Turn around so the flag is in front of you.", "Circling 2nd (counts from the left). Response: “Where is the flag?”",
          tell="“Look for the flag first.”", tools=[LINE("cube", "purple", "yellow", "blue", "green", "red")]),
        N("In this problem we draw shapes in order.", "1st is next to the flag. Then 2nd, then 3rd.",
          ["Draw a circle in the 1st box.", "Draw a square in the 2nd box.", "Draw a triangle in the 3rd box."],
          "Frame: “The circle is 1st.”", "Use shape tiles first.", "Drawing them in the wrong boxes. Response: “Which box is 1st?”",
          tell="“Read one clue at a time.”", reveals="Acts on ordinal clues. Skip if overloaded.", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}]),
        N("In this problem we explain why.", "3rd is a position: 1 cube, the one in place 3. 3 cubes is how many.",
          ["Point to the 3rd cube.", "It is 1 cube.", "Circle False."], "Frame: “False. 3rd is 1 cube.”",
          "Hold up 1 cube: “3rd.” Hold up 3 cubes: “3.”", "Circling True. Response: “Is that a position or how many?”",
          tell="“Is it a position or how many?”", reveals="Position is not quantity. Skip if overloaded.", tools=[LINE("cube", "red", "blue", "yellow", "green")]),
    ],
    "exit": [
        N("In this problem we find the 3rd one.", "From the front: bear, ball, apple. The apple is 3rd.", ["Start at the flag.", "Count to 3rd."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling 3 things. Note it.", reveals="Counts from the start to a position."),
        N("In this problem 5th is last.", "There are 5 stars, so the 5th star is the last one.", ["Count to 5th.", "Color it.", "Circle Yes."],
          "Read the question aloud.", "Read aloud.", "Coloring 5 stars. Note it.", reveals="Links 5th and last."),
    ],
})

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _pos(n, what, ans, tool, front="left"):
    """Support: find the n-th thing from the front."""
    ords = ["1st", "2nd", "3rd", "4th", "5th", "6th"][:n]
    return dict(concrete=[f"Line up real {what} with a flag at the front ({front}).", "Touch each one from the flag and say: " + ", ".join(ords) + ".",
                          f"Stop at {ords[-1]}: {ans}. It is 1 thing."],
                visual=["Write 1st, 2nd, 3rd ... under the picture, starting at the flag.", f"Ring the one with {ords[-1]} under it."],
                say=f"“We start at the front. {ords[-1]} is a place in the line: just 1 thing.”", tools=[tool, {"k": "numcards", "from": 1, "to": max(n, 3)}])


_SUP = {
    "prereq": [dict(concrete=["Line up 6 real cubes.", "Touch each one once and count: 6."], visual=["Put a dot on each cube as you count.", "Write 6."],
                    say="“The last number tells how many: 6.”", tools=[LINE("cube", "red", "blue", "yellow", "green", "purple", "orange")]),
               dict(concrete=["Put a counter on 5 on a number track.", "Move 1 step: 6."], visual=["Draw a track 3 to 6.", "Write 6 in the last box."],
                    say="“3, 4, 5, 6. After 5 comes 6.”", tools=[{"k": "numbertrack", "from": 1, "to": 6, "marker": 5}]),
               dict(concrete=["Line up 3 toy cars behind a flag.", "Touch the car next to the flag: the front."], visual=["Draw an arrow from the flag to the next car.", "That car is at the front: red."],
                    say="“The front is next to the flag. The red car is at the front.”", tools=[LINE("car", "red", "blue", "green")])],
    "ido": [_pos(3, "cubes", "the yellow cube", LINE("cube", "red", "blue", "yellow", "green", "purple")),
            dict(concrete=["Line up 4 toy cars behind a flag.", "Walk a finger to the other end.", "The car at the end is last: yellow."],
                 visual=["Draw an arrow from the flag along the line.", "Ring the car at the end of the arrow."], say="“Last is at the end, far from the flag. It is also the 4th.”",
                 tools=[LINE("car", "red", "blue", "green", "yellow"), {"k": "numcards", "from": 1, "to": 4}])],
    "wedo": [dict(concrete=["Line up 3 children. Give cards 1st, 2nd, 3rd.", "Give word cards first, second, third.", "Each child holds the matching pair."],
                  visual=["Read each card aloud.", "Draw a line between the cards that sound the same."], say="“1st and first are the same place. 2nd is second. 3rd is third.”",
                  tools=[{"k": "numcards", "from": 1, "to": 3}]),
             _pos(4, "shape tiles", "the star", {"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}),
             _pos(5, "cubes", "1 cube to color", {"k": "objects", "kind": "cube", "n": 6}),
             dict(concrete=["Line up red, blue, yellow, green cubes behind a flag.", "Take the red cube away.", "Count again from the flag: blue 1st, yellow 2nd."],
                  visual=["Cross out the red cube.", "Write 1st, 2nd ... again from the flag."], say="“The line changed, so we count again. Yellow is 2nd now.”",
                  tools=[LINE("cube", "red", "blue", "yellow", "green")])],
    "youdo": [_pos(2, "apples", "the 2nd apple", {"k": "objects", "kind": "apple", "n": 4}),
              dict(concrete=["Line up green, red, yellow, blue cubes behind a flag.", "Walk a finger to the other end: blue."], visual=["Draw an arrow along the line from the flag.", "Ring the cube at the end."],
                   say="“Last is at the end: the blue cube.”", tools=[LINE("cube", "green", "red", "yellow", "blue")]),
              _pos(2, "shape tiles", "the star", {"k": "shapes2d", "shapes": ["circle", "square"]}),
              _pos(4, "cubes", "1 cube to color", {"k": "objects", "kind": "cube", "n": 6}),
              _pos(5, "balls", "the 5th ball", {"k": "objects", "kind": "ball", "n": 6}),
              _pos(4, "cubes", "the green cube", LINE("cube", "purple", "yellow", "blue", "green", "red"), front="right"),
              dict(concrete=["Lay 3 boxes behind a flag.", "Put a circle tile in the 1st box, a square in the 2nd, a triangle in the 3rd."],
                   visual=["Write 1st, 2nd, 3rd under the boxes.", "Draw each shape in its box."], say="“1st is next to the flag. Then 2nd, then 3rd.”",
                   tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}]),
              dict(concrete=["Line up 4 cubes. Point to the 3rd: 1 cube.", "Now hold up 3 cubes: that is how many.", "3rd and 3 are different."],
                   visual=["Ring the 3rd cube: 1 ring, 1 cube.", "Ring 3 cubes: 1 ring, 3 cubes."], say="“3rd is a place: 1 cube. 3 is how many. Dalal is wrong.”",
                   tools=[LINE("cube", "red", "blue", "yellow", "green")])],
    "exit": [_pos(3, "toys", "the apple", {"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "ball", "n": 1}, {"kind": "apple", "n": 1}, {"kind": "car", "n": 1}]}),
             _pos(5, "stars", "the 5th star, the last one", {"k": "objects", "kind": "star", "n": 5})],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 3 and 3.", steps=["Show 3 fingers.", "Show 3 more.", "Count all: 6."],
        point="3 and 3 make 6: we put both parts together.", ell="Frame: “3 and 3 make 6.”", tier2="Use 3 and 3 cubes.",
        watch="Writing 33. Say: “Plus means put together. Count them all.”", tools=[{"k": "fingers", "n": 6}],
        support=dict(concrete=["Build 2 towers of 3 cubes.", "Join them and count: 6."], visual=["Draw 3 dots and 3 dots.", "Count all: 6."],
                     say="“3 and 3 more make 6.”", tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}, {"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round one.", "Circle it."],
        point="A circle is round. It has no corners.", ell="Frame: “This is a circle.”", tier2="Trace real shapes.",
        watch="Circling the square. Say: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=dict(concrete=["Give a square, circle and triangle block.", "Run a finger around each edge."], visual=["Put a dot on each corner.", "0 dots: the circle."],
                     say="“A circle is round. It has no corners.”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the lighter one.", steps=["Look at the scale.", "The side that goes up is lighter.", "Circle the apple."],
        point="The heavier thing pulls its side down, so the side that is up is lighter.", ell="Frame: “The apple is lighter.”", tier2="Hold a book and an apple, one in each hand.",
        watch="Circling the book (the low side). Say: “Lighter goes up.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}],
        support=dict(concrete=["Hold a book in one hand and an apple in the other.", "Which hand goes up? The apple: lighter."], visual=["Draw an arrow up on the high side.", "The high side is lighter."],
                     say="“Lighter goes up. The apple is lighter than the book.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}])),
    _gd(intro="In this box we take 4 from 9.", steps=["Show 9 counters.", "Take away 4.", "Count what is left: 5."],
        point="9 take away 4 leaves 5.", ell="Frame: “9 take away 4 is 5.”", tier2="Use 9 fingers and fold down 4.",
        watch="Writing 13. Say: “Minus means take away. Fewer or more?”", tools=[{"k": "tenframe", "count": 9}],
        support=dict(concrete=["Hold up 9 fingers.", "Fold down 4.", "Count the fingers up: 5."], visual=["Draw 9 dots in a ten frame.", "Cross out 4.", "Count the rest: 5."],
                     say="“9 take away 4 is 5.”", tools=[{"k": "tenframe", "count": 9}, {"k": "fingers", "n": 5}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Ordinal position: the line-up behind a flag (planned seqcards line-up mode: tap a thing to read 1st, 2nd, 3rd ...
# last; take one away and the places change) first; the same pictures in a line (built picture counters) second; number
# cards 1 to n laid under the line (the place numbers) third.
from lessons import set_best, set_support_tools  # noqa: E402
LU = lambda items, **k: dict({"k": "seqcards", "set": "lineup", "items": items, "front": "left"}, **k)
C = lambda *cols: [{"kind": "cube", "color": c} for c in cols]
K = lambda kind, n: [{"kind": kind} for _ in range(n)]
OB = lambda items: {"k": "objects", "items": [dict(i, n=1) for i in items]}
NC = lambda n: {"k": "numcards", "from": 1, "to": n}
set_best(L, {
    "warm": [
        [{"k": "cube", "towers": [3, 3]}, {"k": "tenframe", "count": 3, "count2": 3}, {"k": "fingers", "n": 6}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}, {"k": "objects", "items": [{"kind": "cup", "n": 1}, {"kind": "apple", "n": 1}]}],
        [{"k": "tenframe", "count": 9}, {"k": "fingers", "n": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 8, "-1"], [8, 7, "-1"], [7, 6, "-1"], [6, 5, "-1"]]}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}, OB(C("red", "blue", "yellow", "green", "purple", "orange")), NC(6)],
        [{"k": "numbertrack", "from": 1, "to": 6, "hide": [6], "marker": 5}, {"k": "numcards", "from": 1, "to": 6, "hide": [6]}],
        [LU([{"kind": "car", "color": c} for c in ("red", "blue", "green")], marker=1, ask="position", answer="1st"), OB([{"kind": "car", "color": c} for c in ("red", "blue", "green")])],
    ],
    "ido": [
        [LU(C("red", "blue", "yellow", "green", "purple"), marker=3, ask="position", answer="yellow"), OB(C("red", "blue", "yellow", "green", "purple")), NC(5)],
        [LU([{"kind": "car", "color": c} for c in ("red", "blue", "green", "yellow")], marker="last", ask="position", answer="yellow"), OB([{"kind": "car", "color": c} for c in ("red", "blue", "green", "yellow")]), NC(4)],
    ],
    "wedo": [
        [{"k": "seqcards", "set": "events", "cards": ["1st", "2nd", "3rd"]}, {"k": "seqcards", "set": "events", "cards": ["first", "second", "third"]}, NC(3)],
        [LU([{"kind": "circle"}, {"kind": "square"}, {"kind": "triangle"}, {"kind": "star"}, {"kind": "heart"}], marker=4, ask="position", answer="star"), {"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}, NC(5)],
        [LU(K("cube", 6), marker=5, ask="position"), {"k": "objects", "kind": "cube", "n": 6}, NC(6)],
        [LU(C("red", "blue", "yellow", "green"), remove=0, marker="yellow", ask="position", answer="2nd"), OB(C("red", "blue", "yellow", "green")), NC(4)],
    ],
    "youdo": [
        [LU(K("apple", 4), marker=2, ask="position"), {"k": "objects", "kind": "apple", "n": 4}, NC(4)],
        [LU(C("green", "red", "yellow", "blue"), marker="last", ask="position", answer="blue"), OB(C("green", "red", "yellow", "blue")), NC(4)],
        [LU([{"kind": "circle"}, {"kind": "star"}, {"kind": "square"}], marker="star", ask="position", answer="2nd"), {"k": "shapes2d", "shapes": ["circle", "square"]}, NC(3)],
        [LU(K("cube", 6), marker=4, ask="position"), {"k": "objects", "kind": "cube", "n": 6}, NC(6)],
        [LU(K("ball", 6), marker=5, ask="position"), {"k": "objects", "kind": "ball", "n": 6}, NC(6)],
        [LU(C("purple", "yellow", "blue", "green", "red"), front="right", marker="green", ask="position", answer="4th"), OB(C("purple", "yellow", "blue", "green", "red")), {"k": "numcards", "from": 1, "to": 5, "order": "shuffle"}],
        [LU([{"kind": "circle"}, {"kind": "square"}, {"kind": "triangle"}]), {"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}, NC(3)],
        [LU(C("red", "blue", "yellow", "green"), marker=3, ask="position"), OB(C("red", "blue", "yellow", "green")), {"k": "cube", "n": 3}],
    ],
    "exit": [
        [LU([{"kind": "teddy"}, {"kind": "ball"}, {"kind": "apple"}, {"kind": "car"}], marker=3, ask="position", answer="apple"), OB([{"kind": "teddy"}, {"kind": "ball"}, {"kind": "apple"}, {"kind": "car"}]), NC(4)],
        [LU(K("star", 5), marker=5, ask="position", answer="5th, last"), {"k": "objects", "kind": "star", "n": 5}, NC(5)],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "towers": [3, 3]}, {"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}, {"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}),
        ({"k": "fingers", "n": 9}, {"k": "tenframe", "count": 9}),
    ],
    "prereq": [(OB(C("red", "blue", "yellow", "green", "purple", "orange")), {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}),
               ({"k": "numbertrack", "from": 1, "to": 6, "marker": 5}, {"k": "numbertrack", "from": 3, "to": 6, "hide": [6]}),
               (LU([{"kind": "car", "color": c} for c in ("red", "blue", "green")]), OB([{"kind": "car", "color": c} for c in ("red", "blue", "green")]))],
    "ido": [(LU(C("red", "blue", "yellow", "green", "purple"), marker=3), NC(5)), (LU([{"kind": "car", "color": c} for c in ("red", "blue", "green", "yellow")], marker="last"), NC(4))],
    "wedo": [({"k": "seqcards", "set": "events", "cards": ["1st", "2nd", "3rd"]}, {"k": "seqcards", "set": "events", "cards": ["first", "second", "third"]}),
             (LU([{"kind": "circle"}, {"kind": "square"}, {"kind": "triangle"}, {"kind": "star"}, {"kind": "heart"}], marker=4), NC(4)),
             (LU(K("cube", 6), marker=5), NC(5)), (LU(C("red", "blue", "yellow", "green"), remove=0), NC(3))],
    "youdo": [(LU(K("apple", 4), marker=2), NC(3)), (LU(C("green", "red", "yellow", "blue"), marker="last"), OB(C("green", "red", "yellow", "blue"))),
              (LU([{"kind": "circle"}, {"kind": "star"}, {"kind": "square"}], marker=2), NC(3)), (LU(K("cube", 6), marker=4), NC(4)), (LU(K("ball", 6), marker=5), NC(5)),
              (LU(C("purple", "yellow", "blue", "green", "red"), front="right", marker=4), NC(4)),
              (LU([{"kind": "circle"}, {"kind": "square"}, {"kind": "triangle"}]), {"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}),
              (LU(C("red", "blue", "yellow", "green"), marker=3), [OB(C("red", "blue", "yellow", "green")), {"k": "cube", "n": 3}])],
    "exit": [(LU([{"kind": "teddy"}, {"kind": "ball"}, {"kind": "apple"}, {"kind": "car"}], marker=3), NC(3)), (LU(K("star", 5), marker=5), NC(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'cube', 'towers': [3, 3]}),
        dict(mode='point', prompt='Point to the circle.', correct_when='Points to the circle', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='hold_up', card='word', prompt='Show the book card or the apple card.', choices=['book', 'apple'], answer='apple', correct_when='Shows apple: the apple', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['apple']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numbertrack', 'from': 1, 'to': 6, 'hide': [6], 'marker': 5}),
        dict(mode='point', prompt='Point to the car at the front.', correct_when='Points to the red car', tool={'k': 'objects', 'items': [{'kind': 'car', 'color': 'red', 'n': 1}, {'kind': 'car', 'color': 'blue', 'n': 1}, {'kind': 'car', 'color': 'green', 'n': 1}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the 3rd cube.', correct_when='Points to the yellow cube', tool={'k': 'objects', 'items': [{'kind': 'cube', 'color': 'red', 'n': 1}, {'kind': 'cube', 'color': 'blue', 'n': 1}, {'kind': 'cube', 'color': 'yellow', 'n': 1}, {'kind': 'cube', 'color': 'green', 'n': 1}, {'kind': 'cube', 'color': 'purple', 'n': 1}]}),
        dict(mode='point', prompt='Point to the last car.', correct_when='Points to the yellow car', tool={'k': 'objects', 'items': [{'kind': 'car', 'color': 'red', 'n': 1}, {'kind': 'car', 'color': 'blue', 'n': 1}, {'kind': 'car', 'color': 'green', 'n': 1}, {'kind': 'car', 'color': 'yellow', 'n': 1}]}),
    ],
    "wedo": [
        dict(mode='match', prompt='Move each one to its match.', pairs=[['1st', 'first'], ['2nd', 'second'], ['3rd', 'third']], correct_when='Moves or points each one to its match: 1st to first; 2nd to second; 3rd to third', tool={'k': 'numcards', 'from': 1, 'to': 3}),
        dict(mode='point', prompt='Point to the 4th shape.', correct_when='Points to the star', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle']}),
        dict(mode='build', prompt='Use counters to show the 5th cube.', correct_when='Builds it: the 5th cube from the front', tool={'k': 'objects', 'kind': 'cube', 'n': 6}),
        dict(mode='hold_up', card='word', prompt='Show the card for the position.', choices=['1st', '2nd', '3rd'], answer='2nd', correct_when='Shows 2nd: b) 2nd', tool={'k': 'objects', 'items': [{'kind': 'cube', 'color': 'red', 'n': 1}, {'kind': 'cube', 'color': 'blue', 'n': 1}, {'kind': 'cube', 'color': 'yellow', 'n': 1}, {'kind': 'cube', 'color': 'green', 'n': 1}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the 2nd apple.', at=2, correct_when='Points to the 2nd apple from the front', tool={'k': 'objects', 'kind': 'apple', 'n': 4}),
        dict(mode='point', prompt='Point to the last cube.', correct_when='Points to the blue cube', tool={'k': 'objects', 'items': [{'kind': 'cube', 'color': 'green', 'n': 1}, {'kind': 'cube', 'color': 'red', 'n': 1}, {'kind': 'cube', 'color': 'yellow', 'n': 1}, {'kind': 'cube', 'color': 'blue', 'n': 1}]}),
        dict(mode='hold_up', card='word', prompt='Show the card for the position.', choices=['1st', '2nd', '3rd'], answer='2nd', correct_when='Shows 2nd: b) 2nd', tool={'k': 'shapes2d', 'shapes': ['circle', 'square']}),
        dict(mode='build', prompt='Use counters to show the 4th cube.', correct_when='Builds it: the 4th cube from the front', tool={'k': 'objects', 'kind': 'cube', 'n': 6}),
        dict(mode='point', prompt='Point to the 5th ball.', at=5, correct_when='Points to the 5th ball from the front', tool={'k': 'objects', 'kind': 'ball', 'n': 6}),
        dict(mode='hold_up', card='word', prompt='Show the card for the position.', choices=['3rd', '4th', '5th'], answer='4th', correct_when='Shows 4th: c) 4th', tool={'k': 'objects', 'items': [{'kind': 'cube', 'color': 'purple', 'n': 1}, {'kind': 'cube', 'color': 'yellow', 'n': 1}, {'kind': 'cube', 'color': 'blue', 'n': 1}, {'kind': 'cube', 'color': 'green', 'n': 1}, {'kind': 'cube', 'color': 'red', 'n': 1}]}),
        dict(mode='build', prompt='Use shape blocks to make a row: circle 1st, square 2nd, triangle 3rd.', correct_when='Builds it: circle, square, triangle from the front', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dalal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 3rd is 1 cube: the one in place 3.', tool={'k': 'objects', 'items': [{'kind': 'cube', 'color': 'red', 'n': 1}, {'kind': 'cube', 'color': 'blue', 'n': 1}, {'kind': 'cube', 'color': 'yellow', 'n': 1}, {'kind': 'cube', 'color': 'green', 'n': 1}]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the 3rd one.', correct_when='Points to the apple', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1}, {'kind': 'ball', 'n': 1}, {'kind': 'apple', 'n': 1}, {'kind': 'car', 'n': 1}]}),
        dict(mode='say', prompt='Tell me what you see.', frame='the ___th star; Yes, it is last', correct_when='Says it (or points while the adult says it): the 5th star; Yes, it is last', tool={'k': 'objects', 'kind': 'star', 'n': 5}),
    ],
})
