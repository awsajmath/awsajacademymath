"""Kindergarten · Describe position - above and below.
Sources: WRM Y1 Summer Block 3 (Position and direction) Step 4 teaching slides, worksheet and its Guide D teaching guide.
Above means higher than, below means lower than ANOTHER thing: always name the other thing (“above the cup”). One cube
can be above one cube and below another. Cube towers: top and bottom. CCSS test format added (gaps_by_lesson): circle the
correct position word for a picture (below / behind). Year build yb40 (24 Nov)."""
import svg
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, track, stack_v, tower,
                        shelf, table_scene, frames_v, shape, svgw, W, INK, RED, BLU, YEL, GRN, thing, draw)

AB = pick("above", "below")


def grid3(cells, cell=110, n=3):
    """a 3 by 3 grid; cells = {(row, col): kind}; empty cells are write-in spaces."""
    b = ""
    for r in range(n):
        for c in range(n):
            x, y = 4 + c * cell, 4 + r * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="1"/>'
            k = cells.get((r, c))
            if k:
                b += draw(k, x + cell / 2, y + cell / 2, cell * 0.66)
    return W(svgw(8 + n * cell, 8 + n * cell, b))


def draw_space(top_kind="square", s=110, H=300, W_=240):
    """a shape at the top of an empty box: students draw below it."""
    b = f'<rect x="4" y="4" width="{W_}" height="{H}" rx="10" fill="white" stroke="#9aa3ad" stroke-width="2" data-cell="1"/>'
    b += shape(top_kind, 4 + W_ / 2, 14 + s / 2, s)
    return W(svgw(W_ + 8, H + 8, b))


def draw_space_up(bottom_kind="circle", s=110, H=300, W_=240):
    b = f'<rect x="4" y="4" width="{W_}" height="{H}" rx="10" fill="white" stroke="#9aa3ad" stroke-width="2" data-cell="1"/>'
    b += shape(bottom_kind, 4 + W_ / 2, H - 6 - s / 2, s)
    return W(svgw(W_ + 8, H + 8, b))


def two_heights(s=90):
    """2 balloons on strings at different heights (higher / lower)."""
    b = ""
    for i, (h, c) in enumerate(((40, RED), (150, BLU))):
        cx = 70 + i * 140
        b += (f'<line x1="{cx}" y1="{h+s*0.55}" x2="{cx}" y2="300" stroke="{INK}" stroke-width="2"/>'
              f'<ellipse cx="{cx}" cy="{h+s*0.1}" rx="{s*0.38}" ry="{s*0.46}" fill="{c}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>')
    b += f'<line x1="10" y1="300" x2="270" y2="300" stroke="#9aa3ad" stroke-width="3"/>'
    return nc(svgw(280, 306, b))


WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(8, per_row=4, r=15, gap=40)), "{B}"), "8", "Count the dots.", "Counting", "fluency"),
    calc("6 + 4 =", "10", "Addition", "last term"),
    Wm(wq("Write the number.", frames_v([10, 2], cell=40), "{B}"), "12", "1 full ten and 2 ones. Write the number.", "Place value", "last week"),
    calc("10 − 3 =", "7", "Subtraction", "last month"),
]

L = dict(
    id="K_Describe_position_above_and_below", warm_h=30, check_h=48,
    tools=["position", "objects", "shapes2d", "gridmap"],
    grade="Kindergarten",
    title="Describe position - above and below",
    ican="I can say if a thing is above or below another thing.",
    ccss="K.G.A.1",
    wrm="WRM Year 1 · Summer Block 3 · Step 4",
    prereq=[
        dict(q=wq("Circle the higher balloon.", two_heights()), a="the red balloon", slide="Which balloon is higher?"),
        dict(q=wq("The cat is ___ the table.", table_scene("cat", "under", s=70, W_=280, H=180)) + fr(pick("on", "under")), a="under",
             slide="Is the cat on or under the table?"),
        dict(q=wq("The circle is to the ___ of the square.", track(3, [(0, "circle"), (1, "square")], lr=True, cell=60)) + fr(pick("left", "right")),
             a="left", slide="The circle is to the left or right of the square?"),
    ],
    intro=dict(
        vocab=[("above", "higher than"), ("below", "lower than"), ("top", "the highest one")],
        svg=stack_v(["star", "square"]),
        rule="Above means higher. Below means lower. Always say above or below what.",
        stem="The ___ is above the ___.",
    ),
    ido=[
        dict(prompt="The star is ___ the square. Circle the word.", svg=stack_v(["star", "square"]), work=fr(AB), a="above",
             notes="The star is higher than the square: above. Say what it is above: the square."),
        dict(prompt="The circle is ___ the heart. Circle the word.", svg=stack_v(["heart", "circle"]), work=fr(AB), a="below",
             notes="The circle is lower than the heart: below the heart."),
    ],
    wedo=[
        dict(prompt="The blue cube is ___ the red cube. Circle the word.", svg=tower([RED, BLU, GRN]), work=fr(AB), a="below",
             notes="Red is at the top. Blue is lower than red: below the red cube."),
        dict(prompt="The cup is ___ the book. Circle the word.", svg=shelf("book", "cup"), work=fr(AB), a="below",
             notes="The book is on the top shelf. The cup is lower: below the book."),
        dict(prompt="Look at the cat. Circle the word. The cat is ___ the table.", svg=table_scene("cat", "under"),
             work=fr(pick("below", "behind")), a="below", notes="The cat is lower than the table top: below. It is not behind it."),
        dict(prompt="Draw a circle below the square.", svg=draw_space("square"), a="a circle under the square",
             notes="Below means lower. Draw the circle lower than the square."),
    ],
    youdo=[
        dict(stars=1, prompt="The triangle is ___ the star. Circle the word.", svg=stack_v(["triangle", "star"]), work=fr(AB), a="above"),
        dict(stars=1, prompt="The apple is ___ the cup. Circle the word.", svg=shelf("cup", "apple"), work=fr(AB), a="below"),
        dict(stars=1, prompt="The yellow cube is ___ the green cube. Circle the word.", svg=tower([YEL, GRN]), work=fr(AB), a="above"),
        dict(stars=2, prompt="Color the top cube red. Color the bottom cube blue.", svg=tower([None, None, None, None], write=True),
             a="top cube red, bottom cube blue"),
        dict(stars=2, prompt="Draw a star above the circle.", svg=draw_space_up("circle"), a="a star above the circle"),
        dict(stars=2, prompt="Look at the heart. Circle the word. The heart is ___ the square.", svg=stack_v(["heart", "square"]),
             work=fr(pick("above", "behind")), a="above"),
        dict(stars=3, prompt="Talal says: “The green cube is above the red cube.” Circle True or False.", svg=tower([RED, GRN, YEL]),
             work=TF, a="False. The green cube is below the red cube. It is above the yellow cube."),
        dict(stars=3, prompt="Draw a circle below the star. Draw a heart above the star.", svg=grid3({(1, 1): "star"}),
             a="a circle in the square under the star; a heart in the square over the star"),
    ],
    exit=[
        dict(wide=True, prompt="The heart is ___ the star. Circle the word.", svg=stack_v(["heart", "star"]), work=fr(AB), a="above"),
        dict(wide=True, prompt="Draw a square below the triangle.", svg=draw_space("triangle", H=260, W_=300), a="a square under the triangle"),
    ],
)
L["student_intro"] = "In this lesson we will use the words above and below. Above is higher. Below is lower."
finish_warm(L, WARM4, "Touch each dot once; use 6 and 4 cubes; point to the full ten frame first; take 3 cubes from 10.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 3 · Step 4 · Describe position - above and below"
L["guide_url"] = "https://drive.google.com/file/d/1oQfW1syaWgK3cCYvC93ylXtS7kfaN2bR/view"
L["guide"] = guide(
    one="Above means higher than and below means lower than another thing: “The ___ is above / below the ___.”",
    dnm="always name the other thing: above WHAT? One cube can be above one cube and below another.",
    model="A real object moved above and below a fixed thing (a cup on a shelf), then cube towers, then shapes on a grid.",
    avoid="Ordinal words (1st, 2nd: next step). Above / below and left / right in one sentence too early.",
    strands=["counting (fluency)", "addition (last term)", "place value (last week)", "subtraction (last month)"],
    checks=["The red balloon is higher.", "The cat is under the table.", "The circle is to the left."],
    gate="if a child cannot say which of 2 things is higher, hold 2 objects and move one up and down first.",
    vocab=[("above", "higher than"), ("below", "lower than"), ("top", "the highest one")],
    words=["“Is it above or below? Above what?”", "“Which one is higher? Which one is lower?”", "“Say the whole sentence.”"],
    routine="Point to the other thing, hand up or down, say it, write or draw it.",
    route=["Put a real object above a cup: “above.”", "Move it below: “below.” Same 2 things.", "Always name the other thing.",
           "Cube towers: top and bottom, then above and below.", "Draw shapes to match a sentence."],
    ido_watch=["<b>Says only “above”:</b> “Above what? Name the other thing.”", "<b>Swaps above and below:</b> “Hand up for above, hand down for below.”"],
    talk="Partner A builds a tower of 3 cubes. Partner B says “The ___ cube is above the ___ cube.” Swap.",
    wedo_watch=["<b>Says the cat is behind the table:</b> “Is it lower or behind? Lower is below.”",
                "<b>Draws the circle beside the square:</b> “Below means lower. Go down.”"],
    stuck="Give the forced choice “above or below?” with a hand gesture first, then ask for the sentence.",
    indep="Check every student's first ★ problem within 2 minutes. Keep cubes on the tables to build towers.",
    skip="Protect: above and below with a named thing, and drawing below or above. Leave the ★★★ problems until that is secure.",
    exits=["above: chooses above or below correctly.", "a square under the triangle: acts on a below sentence."],
    show="A tower: green on the bottom, red on top. “Which cube is above the green cube? How do you know?”",
    stems="“The ___ is above the ___.” “The ___ is below the ___.” “Above means higher. Below means lower.”",
    support="Cubes, a cup and a toy to move, a shelf or a box, shape tiles.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: above, below, top.",
                      point="Above means higher than another thing. Below means lower than another thing. We always say the other thing.",
                      ell="Hold a toy above a cup: “above,” hand up. Below the cup: “below,” hand down. Students copy the gesture and the word.",
                      student="“The star is above the square.” Rehearse: choral, partner, on your own.",
                      tier2="Keep the cup still and move only the toy. Use the same 2 things for above and below.")

POS = lambda o="ball": {"k": "position", "obj": o}
def SH(*k):
    """2D shapes tool with these shapes (it has no star or heart: those fall back to the position tool)."""
    ok = [x for x in k if x not in ("star", "heart")]
    return {"k": "shapes2d", "shapes": ok} if ok else {"k": "position", "obj": "ball"}
OB = lambda kind, n: {"k": "objects", "kind": kind, "n": n}
CUBES = lambda *cols: {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": c} for c in cols]}
attach(L, {
    "prereq": [
        N("In this problem we find the higher balloon.", "Higher means further up.", ["Look at both balloons.", "Find the one further up.", "Circle it."],
          "Gesture: hand up high.", "Hold 2 real objects at different heights.", "Circling the blue. Response: “Which one is further up?”",
          stuck="Gate: if higher and lower are not secure, hold 2 objects and move one up and down.", tools=[POS()]),
        N("In this problem we use on and under.", "The cat is under the table top.", ["Find the table.", "Look at the cat.", "Circle under."],
          "Gesture: hand under the other hand.", "Put a toy under a real table.", "Circling on. Response: “Is it on top?”", tools=[POS("teddy")]),
        N("In this problem we use left and right.", "The circle is on the left side of the square.", ["Find the square.", "Look at the circle.", "Circle left."],
          "Make an L with the left hand.", "Point with the left hand.", "Circling right. Response: “Make your L.”", tools=[POS()]),
    ],
    "ido": [
        N("In this problem the star is higher.", "The star is higher than the square, so it is above the square.",
          ["Find the square.", "The star is higher.", "Circle above."], "Frame: “The star is above the square.”",
          "Hold a star tile above a square tile.", "Saying “above” with no thing. Response: “Above what?”",
          say="“Is it above or below? Above what?”", student="“The star is above the square.”", tools=[SH("star", "square")]),
        N("In this problem the circle is lower.", "The circle is lower than the heart, so it is below the heart.",
          ["Find the heart.", "The circle is lower.", "Circle below."], "Frame: “The circle is below the heart.”",
          "Hand down for below.", "Circling above. Response: “Is it higher or lower?”", tools=[SH("heart", "circle")]),
    ],
    "wedo": [
        N("In this problem we use a cube tower.", "Red is at the top. Blue is lower than red: below.",
          ["Find the red cube.", "Blue is lower.", "Circle below."], "Partner talk: “The blue cube is below the red cube.”",
          "Build the same tower.", "Circling above (blue is above green). Response: “Compare with the red cube.”", tools=[CUBES("red", "blue", "green")]),
        N("In this problem we use a shelf.", "The book is on the top shelf. The cup is lower: below the book.",
          ["Find the book.", "The cup is lower.", "Circle below."], "Frame: “The cup is below the book.”",
          "Put a cup and a book on 2 shelves.", "Circling above. Response: “Is the cup higher or lower?”", tools=[POS("cup")]),
        N("In this problem we choose the right word.", "The cat is lower than the table top: below. Behind means at the back.",
          ["Look at the cat and the table.", "The cat is lower.", "Circle below."], "Frame: “The cat is below the table.”",
          "Put a toy below, then behind, a box.", "Circling behind. Response: “Is it at the back, or lower?”", tools=[POS("teddy")]),
        N("In this problem we draw below.", "Below means lower than the square.", ["Find the square.", "Go down.", "Draw a circle."],
          "Frame: “The circle is below the square.”", "Put a circle tile below a square tile first.", "Drawing it beside the square. Response: “Below means lower.”",
          tools=[SH("square", "circle")]),
    ],
    "youdo": [
        N("In this problem the triangle is higher.", "Higher than the star: above.", ["Find the star.", "The triangle is higher.", "Circle above."],
          "Frame: “The triangle is above the star.”", "Hand up for above.", "Circling below. Response: “Higher or lower?”",
          tell="“Find the other thing first.”", tools=[SH("triangle", "star")]),
        N("In this problem the apple is lower.", "The apple is on the lower shelf: below the cup.", ["Find the cup.", "The apple is lower.", "Circle below."],
          "Frame: “The apple is below the cup.”", "Hand down for below.", "Circling above. Response: “Higher or lower?”",
          tell="“Look at the shelves.”", tools=[POS("apple")]),
        N("In this problem we use 2 cubes.", "The yellow cube is higher than the green cube: above.", ["Find the green cube.", "Yellow is higher.", "Circle above."],
          "Frame: “The yellow cube is above the green cube.”", "Build the tower.", "Circling below. Response: “Higher or lower?”",
          tell="“Find the green cube first.”", tools=[CUBES("yellow", "green")]),
        N("In this problem we color the top and the bottom.", "The top is the highest cube. The bottom is the lowest cube.",
          ["Find the top cube.", "Color it red.", "Find the bottom cube.", "Color it blue."], "Frame: “The top cube is red.”",
          "Build a tower of 4 and point to each end.", "Coloring the 2nd cube. Response: “The top is the very top.”",
          tell="“Do one color at a time.”", tools=[OB("cube", 4)]),
        N("In this problem we draw above.", "Above means higher than the circle.", ["Find the circle.", "Go up.", "Draw a star."],
          "Frame: “The star is above the circle.”", "Put a star tile above a circle tile.", "Drawing it beside. Response: “Above means higher.”",
          tell="“Above is up.”", tools=[SH("star", "circle")]),
        N("In this problem we choose the right word.", "The heart is higher than the square: above. Behind means at the back.",
          ["Find the square.", "The heart is higher.", "Circle above."], "Frame: “The heart is above the square.”",
          "Hand up for above.", "Circling behind. Response: “Is it at the back, or higher?”", tell="“Read both words first.”", tools=[SH("heart", "square")]),
        N("In this problem we check Talal's idea.", "Red is at the top. Green is lower than red: below, not above.",
          ["Find the red cube.", "Green is lower.", "Circle False."], "Frame: “False. The green cube is below the red cube.”",
          "Build the same tower.", "Circling True (green is above yellow). Response: “Compare with the red cube.”",
          tell="“Compare green with red only.”", reveals="One cube can be above one and below another. Skip if overloaded.", tools=[CUBES("red", "green", "yellow")]),
        N("In this problem we draw 2 shapes.", "Below the star is the square under it. Above the star is the square over it.",
          ["Find the star.", "Draw a circle in the square under it.", "Draw a heart in the square over it."],
          "Frame: “The circle is below the star. The heart is above the star.”", "Use shape tiles on a 3 by 3 grid first.",
          "Swapping above and below. Response: “Hand up for above.”", tell="“Read one sentence at a time.”",
          reveals="Places shapes from 2 clues. Skip if overloaded.", tools=[{"k": "gridmap", "size": 3, "items": [[1, 1, "star"]], "char": "circle", "start": [0, 0], "mode": "arrows"}]),
    ],
    "exit": [
        N("In this problem the heart is higher.", "Higher than the star: above.", ["Find the star.", "Circle above or below."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling below. Note it.", reveals="Chooses above or below correctly."),
        N("In this problem we draw below.", "Lower than the triangle.", ["Find the triangle.", "Draw a square below it."],
          "Read the question aloud.", "Read aloud.", "Drawing it above or beside. Note it.", reveals="Acts on a below sentence."),
    ],
})

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _ab(a, b, word, tool):
    """Support: a is above / below b (a picture or tower)."""
    up = word == "above"
    return dict(concrete=[f"Hold a {b} still on the table.", f"Hold a {a} {'higher' if up else 'lower'} than the {b}.",
                          f"Hand {'up' if up else 'down'}: say “The {a} is {word} the {b}.”"],
                visual=[f"Put a finger on the {b}.", f"Is the {a} higher or lower? Draw an arrow {'up' if up else 'down'} from the {b} to the {a}."],
                say=f"“{'Above means higher' if up else 'Below means lower'} than the other thing. The {a} is {word} the {b}.”",
                tools=[tool])


_SUP = {
    "prereq": [dict(concrete=["Hold 2 balloons or toys at 2 heights.", "Ask: which is further up?", "Touch the higher one."],
                    visual=["Draw a line across from the lower balloon.", "The red balloon is over the line: higher."], say="“Higher means further up. The red balloon is higher.”",
                    tools=[POS("ball")]),
               dict(concrete=["Put a toy cat under a real table.", "Then on the table. Say each word."], visual=["Point to the table top.", "The cat is under it: under."],
                    say="“The cat is under the table top.”", tools=[{"k": "position", "obj": "teddy"}]),
               dict(concrete=["Put a circle tile and a square tile in a row.", "Make an L with your left hand.", "The circle is on the L side: left."],
                    visual=["Draw an arrow from the square to the circle.", "It points to your left hand."], say="“The circle is to the left of the square.”",
                    tools=[SH("circle", "square")])],
    "ido": [_ab("star", "square", "above", SH("star", "square")), _ab("circle", "heart", "below", SH("heart", "circle"))],
    "wedo": [dict(concrete=["Build a tower: red on top, then blue, then green.", "Touch red. Is blue higher or lower? Lower."],
                  visual=["Draw the tower. Point to red.", "Draw an arrow down to blue: below."], say="“Blue is lower than red, so blue is below the red cube.”",
                  tools=[CUBES("red", "blue", "green")]),
             _ab("cup", "book", "below", POS("cup")),
             dict(concrete=["Put a toy below a box, then behind the box.", "Below: lower. Behind: at the back."], visual=["Point to the table top.", "The cat is lower: below."],
                  say="“The cat is lower than the table. Below, not behind.”", tools=[{"k": "position", "obj": "teddy"}]),
             dict(concrete=["Put a square tile on the desk.", "Put a circle tile lower than it.", "Then draw it."], visual=["Draw an arrow down from the square.", "Draw the circle at the end of the arrow."],
                  say="“Below means lower. The circle goes under the square.”", tools=[SH("square", "circle")])],
    "youdo": [_ab("triangle", "star", "above", SH("triangle", "star")), _ab("apple", "cup", "below", POS("apple")),
              dict(concrete=["Build a tower: yellow on top of green.", "Touch green. Yellow is higher."], visual=["Draw the tower. Point to green.", "Arrow up to yellow: above."],
                   say="“Yellow is higher than green, so yellow is above the green cube.”", tools=[CUBES("yellow", "green")]),
              dict(concrete=["Build a tower of 4 cubes.", "Touch the very top cube: top.", "Touch the very bottom cube: bottom."],
                   visual=["Draw an arrow to the top cube: red.", "Draw an arrow to the bottom cube: blue."], say="“The top is the highest. The bottom is the lowest.”",
                   tools=[{"k": "objects", "kind": "cube", "n": 4}]),
              dict(concrete=["Put a circle tile on the desk.", "Put a star tile higher than it.", "Then draw it."], visual=["Draw an arrow up from the circle.", "Draw the star at the end of the arrow."],
                   say="“Above means higher. The star goes over the circle.”", tools=[SH("star", "circle")]),
              dict(concrete=["Hold a heart tile higher than a square tile.", "Then hold it behind the square. Different!"], visual=["Point to the square.", "The heart is higher: above."],
                   say="“The heart is higher, so it is above the square. Behind means at the back.”", tools=[SH("heart", "square")]),
              dict(concrete=["Build the tower: red on top, then green, then yellow.", "Touch red. Green is lower: below red.", "Touch yellow. Green is higher: above yellow."],
                   visual=["Draw the tower.", "Draw an arrow from red down to green."], say="“Green is below red. Green is above yellow. Talal is wrong.”",
                   tools=[CUBES("red", "green", "yellow")]),
              dict(concrete=["Put a star tile in the middle of a 3 by 3 grid.", "Put a circle tile in the square under it.", "Put a heart tile in the square over it."],
                   visual=["Draw an arrow down from the star: circle.", "Draw an arrow up from the star: heart."], say="“Below the star is lower. Above the star is higher.”",
                   tools=[SH("star", "circle", "heart")])],
    "exit": [_ab("heart", "star", "above", SH("heart", "star")),
             dict(concrete=["Put a triangle tile on the desk.", "Put a square tile lower than it."], visual=["Draw an arrow down from the triangle.", "Draw the square at the end."],
                  say="“Below means lower than the triangle.”", tools=[SH("triangle", "square")])],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 8 dots.", steps=["Touch each dot once.", "Count: 4 on top, then 5, 6, 7, 8.", "Write 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Say: “Touch each one once.”", tools=[{"k": "dotcards", "n": 8, "layout": "line"}],
        support=dict(concrete=["Put a counter on each dot.", "Move each counter as you count.", "Say the last number: 8."],
                     visual=["Cross out each dot as you count.", "4 and 4: 8."], say="“4 on top and 4 below make 8.”", tools=[{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we add 6 and 4.", steps=["Show 6 counters.", "Add 4 more.", "Count all: 10."],
        point="6 and 4 make 10: they fill a ten frame.", ell="Frame: “6 and 4 make 10.”", tier2="Use a ten frame and counters.",
        watch="Writing 64 or 2. Say: “Plus means put together.”", tools=[{"k": "tenframe", "count": 10}],
        support=dict(concrete=["Put 6 red counters on a ten frame.", "Add 4 yellow counters.", "The frame is full: 10."],
                     visual=["Draw a part-whole: parts 6 and 4.", "Draw 6 dots and 4 dots. Count all: 10."], say="“6 and 4 more make 10, a full frame.”",
                     tools=[{"k": "partwhole", "whole": 10, "parts": [6, 4]}])),
    _gd(intro="In this box we write the number: 1 ten and 2 ones.", steps=["The full frame is 10.", "Count on the 2 ones: 11, 12.", "Write 12."],
        point="A full ten frame is 1 ten. 1 ten and 2 ones is 12.", ell="Frame: “10 and 2 is 12.”", tier2="Fill a real ten frame and add 2 counters.",
        watch="Writing 21 or 102. Say: “Ten first: 1. Then the ones: 2.”", tools=[{"k": "tenframe", "count": 10, "count2": 2, "frames": 2}],
        support=dict(concrete=["Fill a ten frame: 10.", "Put 2 counters beside it.", "Count on: 11, 12."], visual=["Draw 1 stick and 2 dots.", "Write 12."],
                     say="“1 ten and 2 ones make 12.”", tools=[{"k": "bundles", "tens": 1, "ones": 2}])),
    _gd(intro="In this box we take 3 from 10.", steps=["Show 10 counters.", "Take away 3.", "Count what is left: 7."],
        point="10 take away 3 leaves 7.", ell="Frame: “10 take away 3 is 7.”", tier2="Use 10 fingers and fold down 3.",
        watch="Writing 13. Say: “Minus means take away. Is it more or fewer?”", tools=[{"k": "fingers", "n": 10}],
        support=dict(concrete=["Hold up 10 fingers.", "Fold down 3.", "Count the fingers up: 7."], visual=["Draw 10 dots in a ten frame.", "Cross out 3.", "Count the rest: 7."],
                     say="“10 take away 3 is 7. We have fewer now.”", tools=[{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 7}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 8, "layout": "line"}, {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "tenframe", "count": 10, "count2": 2, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 12}, {"k": "cube", "towers": [10, 2]}],
        [{"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}, {"k": "numberline", "from": 5, "to": 11, "labels": "all", "marks": [10], "jumps": [[10, 7, "-3"]]}],
    ],
    "prereq": [
        [{"k": "position", "obj": "ball"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "balloon"], [0, 0, "star"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cat"], [0, 0, "table"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "ball"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "circle"], [0, 0, "square"]]}, {"k": "cube", "n": 3}],
    ],
    "ido": [
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 0, "star"], [0, 1, "square"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "circle"], [0, 0, "heart"]]}, {"k": "cube", "n": 3}],
    ],
    "wedo": [
        [{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "green"}]}, {"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cube"], [0, 0, "cube"]]}],
        [{"k": "position", "obj": "cup"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cup"], [0, 0, "book"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cat"], [0, 0, "circle"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "circle"], [0, 0, "square"]]}, {"k": "cube", "n": 3}],
    ],
    "youdo": [
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 0, "triangle"], [0, 1, "star"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "apple"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "apple"], [0, 0, "cup"]]}, {"k": "cube", "n": 3}],
        [{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "green"}]}, {"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 0, "cube"], [0, 1, "cube"]]}],
        [{"k": "objects", "kind": "cube", "n": 4}, {"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cube"], [0, 0, "cube"]]}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "star"], [0, 0, "circle"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 0, "heart"], [0, 1, "circle"]]}, {"k": "cube", "n": 3}],
        [{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "green"}, {"kind": "cube", "n": 1, "color": "yellow"}]}, {"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cube"], [0, 0, "cube"]]}],
        [{"k": "gridmap", "size": 3, "items": [[1, 1, "star"]], "char": "circle", "start": [0, 0], "mode": "arrows"}, {"k": "position", "obj": "teddy"}, {"k": "cube", "n": 3}],
    ],
    "exit": [
        [{"k": "position", "obj": "ball"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 0, "heart"], [0, 1, "star"]]}, {"k": "cube", "n": 3}],
        [{"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "square"], [0, 0, "triangle"]]}, {"k": "cube", "n": 3}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 1, "layout": "line"}),
        ({"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}),
    ],
    "prereq": [
        ({"k": "countmat", "n": 2, "kind": "ball", "layout": "scatter"}, {"k": "position", "obj": "ball"}),
        ({"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cat"], [0, 0, "table"]]}),
        ({"k": "shapes2d", "shapes": ["circle", "square"]}, {"k": "position", "obj": "ball"}),
    ],
    "ido": [
        ({"k": "shapes2d", "shapes": ["square"]}, {"k": "position", "obj": "teddy"}),
        ({"k": "shapes2d", "shapes": ["circle"]}, {"k": "position", "obj": "teddy"}),
    ],
    "wedo": [
        ({"k": "position", "obj": "teddy"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "green"}]}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "position", "obj": "cup"}),
        ({"k": "position", "obj": "teddy"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 1, "cat"], [0, 0, "circle"]]}),
        ({"k": "shapes2d", "shapes": ["square", "circle"]}, {"k": "position", "obj": "teddy"}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": ["triangle"]}, {"k": "position", "obj": "teddy"}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "position", "obj": "apple"}),
        ({"k": "position", "obj": "teddy"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "green"}]}),
        ({"k": "cube", "n": 4}, {"k": "objects", "kind": "cube", "n": 4}),
        ({"k": "shapes2d", "shapes": ["circle"]}, {"k": "position", "obj": "teddy"}),
        ({"k": "shapes2d", "shapes": ["square"]}, {"k": "position", "obj": "teddy"}),
        ({"k": "position", "obj": "teddy"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "green"}, {"kind": "cube", "n": 1, "color": "yellow"}]}),
        ({"k": "gridmap", "size": 3, "items": [[1, 1, "star"]], "char": "circle", "start": [0, 0], "mode": "arrows"}, {"k": "shapes2d", "shapes": ["circle"]}),
    ],
    "exit": [
        ({"k": "position", "obj": "ball"}, {"k": "gridmap", "cols": 1, "rows": 3, "mode": "arrows", "char": "none", "items": [[0, 0, "heart"], [0, 1, "star"]]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square"]}, {"k": "position", "obj": "teddy"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'dotcards', 'n': 8, 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'fingers', 'n': 10}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the higher balloon.', correct_when='Points to the red balloon', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='hold_up', card='word', prompt='Show the on card or the under card.', choices=['on', 'under'], answer='under', correct_when='Shows under: under', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='left', correct_when='Shows left: left', tool={'k': 'position', 'obj': 'ball'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='below', correct_when='Shows below: below', tool={'k': 'position', 'obj': 'teddy'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='below', correct_when='Shows below: below', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'green'}]}),
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='below', correct_when='Shows below: below', tool={'k': 'position', 'obj': 'cup'}),
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='below', correct_when='Shows below: below', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='build', prompt='Use a toy to show a circle below the square.', correct_when='Builds it: a circle under the square', tool={'k': 'position', 'obj': 'teddy'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='below', correct_when='Shows below: below', tool={'k': 'position', 'obj': 'apple'}),
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'yellow'}, {'kind': 'cube', 'n': 1, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the top cube, then the bottom cube.', correct_when='Points to the top cube (red), then the bottom cube (blue)', tool={'k': 'objects', 'kind': 'cube', 'n': 4}),
        dict(mode='build', prompt='Use a toy to show a star above the circle.', correct_when='Builds it: a star above the circle', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Talal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The green cube is below the red cube. It is above the yellow cube.', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'green'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='build', prompt='Use a toy to show a circle below the star and a heart above it.', correct_when='Builds it: a circle in the square under the star; a heart in the square over the star', tool={'k': 'gridmap', 'size': 3, 'items': [[1, 1, 'star']], 'char': 'circle', 'start': [0, 0], 'mode': 'arrows'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the above card or the below card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='build', prompt='Use a toy to show a square below the triangle.', correct_when='Builds it: a square under the triangle', tool={'k': 'position', 'obj': 'teddy'}),
    ],
})
