"""Grade 1 · Shape patterns with turns.
Sources: WRM Y2 Summer Block 4 (Position and direction) Step 5 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). A repeating pattern can be ONE shape turning the same amount
each time: find the rule (how far and which way), continue it, and say it: "The shape makes a ___ turn ___ each time."
One turn can have two names (a quarter turn counterclockwise is a three-quarter turn clockwise); a half turn needs no
direction. US words: clockwise / counterclockwise. No degrees. Test formats practiced: 3-option multiple choice, true or
false, circle the next shape. Pictures are our own (arrows, triangles, "house" pentagons, flags and half circles in tiles,
turned 90, 180 or 270 degrees). Year build yb43 (24 Nov)."""
import svg
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, tpat, tiles, mixpat, pick, finish36,
                        labeled)
from defs._yb40 import turn
from defs._yb43 import clk, pie, SF
from lessons import yes_no

DRAWP = W(svg._svg(520, 150, '<rect x="4" y="4" width="512" height="142" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'))
TURN_WORDS = f'<p class="frame">{pick("quarter", "half", "three-quarter")}</p>'
DIR_WORDS = f'<p class="frame">{pick("clockwise", "counterclockwise")}</p>'

WARM4 = [
    calc("6 + 7 =", "13", "Addition", "fluency"),
    Wm(wq("Write the hour.", clk(9, 30, r=50), "half past {B}"), "9", "What time is it? half past ___", "Time", "last week"),
    Wm(wq(f"Is {SF(1, 4)} shaded? Circle.", pie(4, 1, r=50)) + yes_no(), "yes", "Is 1 quarter shaded?", "Fractions", "last term"),
    calc("50 − 20 =", "30", "Subtracting tens", "last month"),
]

L = dict(
    id="G1_Shape_patterns_with_turns", warm_h=30, check_h=46,
    tools=["turns", "patternmaker", "shapes2d"],
    grade="Grade 1",
    title="Shape patterns with turns",
    ican="I can continue a pattern made by turning a shape. I can say the turn.",
    ccss="1.G.A.1",
    wrm="WRM Year 2 · Summer Block 4 · Step 5",
    prereq=[
        dict(q=wq("Circle the turn.", turn("up", 0.5, s=110)) + f'<p class="frame">{pick("quarter", "half")}</p>', a="half", slide="Is it a quarter turn or a half turn?"),
        dict(q=wq("Circle the clockwise turn.", labeled([turn("up", 0.25, cw=True, s=96), turn("up", 0.25, cw=False, s=96)], gap=20)) + choices(["A", "B"]),
             a="A", slide="Which turn is clockwise, A or B?"),
        dict(q=wq("Draw the next shape.", mixpat([("tri", 0), ("arrow", 0), ("tri", 0)], blanks=1, s=50)), a="an arrow", slide="Triangle, arrow, triangle. What comes next?"),
    ],
    intro=dict(
        vocab=[("turn", "spin around a point"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
        svg=tpat("arrow", [0, 90, 180, 270], s=80),
        rule="It is the same arrow each time. It makes a quarter turn clockwise each time. The next arrow points up again.",
        stem="The shape makes a ___ turn ___ each time.",
    ),
    ido=[
        dict(wide=True, prompt="Draw the next shape. Complete the sentence.", svg=tpat("arrow", [0, 90, 180], blanks=1),
             work=fr("The arrow makes a {B} turn clockwise each time."), a="quarter; the next arrow points left",
             notes="Up, right, down: a quarter turn clockwise each time. Turn again: left."),
        dict(wide=True, prompt="Khadija says: “A quarter turn counterclockwise each time.” Mo says: “A three-quarter turn clockwise each time.” Circle who is right.",
             svg=tpat("house", [0, 270, 180]), work=mc(["Khadija", "Mo", "both"]), a="c) both",
             notes="Turn it a quarter counterclockwise: it lands in the same place as a three-quarter turn clockwise. Both are right."),
    ],
    wedo=[
        dict(wide=True, prompt="Draw the next shape. Circle the turn.", svg=tpat("tri", [0, 180, 0], blanks=1), work=TURN_WORDS,
             a="half; the next triangle is upside down (like the 2nd)", notes="Each triangle is upside down from the one before: a half turn. A half turn needs no direction."),
        dict(wide=True, prompt="Circle the shape that comes next.", svg=svg.side_by_side(tpat("house", [0, 90, 180], s=64), tiles("house", [270, 0, 90], s=64, gap=24), gap=60),
             work=choices(["A", "B", "C"]), a="A", notes="Up, right, down: quarter turns clockwise. Next: left. That is A."),
        dict(wide=True, prompt="Complete the sentence.", svg=tpat("flag", [0, 270, 180, 90]), work=fr("The flag makes a {B} turn {B} each time."),
             a="quarter; counterclockwise (or three-quarter; clockwise)", notes="Watch the flag: it turns the other way to clock hands. A quarter turn counterclockwise."),
        dict(wide=True, prompt="Draw the next 2 shapes. The triangles turn. The arrows turn.", svg=mixpat([("tri", 0), ("arrow", 0), ("tri", 90), ("arrow", 90)], blanks=2),
             a="a triangle turned a half turn from the first; an arrow pointing down",
             notes="2 shapes take turns. Each one also makes a quarter turn clockwise. Next: triangle turned again, arrow pointing down."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Draw the next shape.", svg=tpat("arrow", [0, 180, 0, 180], blanks=1), a="an arrow pointing up"),
        dict(stars=1, wide=True, prompt="Circle the shape that comes next.", svg=svg.side_by_side(tpat("semi", [0, 90, 180], s=64), tiles("semi", [270, 0, 180], s=64, gap=24), gap=60),
             work=choices(["A", "B", "C"]), a="A"),
        dict(stars=1, wide=True, prompt="Circle the turn.", svg=tpat("house", [0, 180, 0, 180]), work=f'<p class="frame">{pick("quarter turn", "half turn")}</p>',
             a="half turn"),
        dict(stars=2, wide=True, prompt="Complete the sentence.", svg=tpat("tri", [0, 90, 180, 270]), work=fr("The triangle makes a {B} turn {B} each time."),
             a="quarter; clockwise (or three-quarter; counterclockwise)"),
        dict(stars=2, wide=True, prompt="Draw the next 2 shapes.", svg=tpat("flag", [0, 90, 180], blanks=2), a="the flag turned a quarter turn more (pointing up, pole at the bottom), then the first flag again"),
        dict(stars=2, wide=True, prompt="Circle the turn that is the same as a three-quarter turn clockwise.", work=mc(["a half turn", "a quarter turn counterclockwise", "a full turn"]),
             a="b) a quarter turn counterclockwise"),
        dict(stars=3, wide=True, prompt="Bilal says: “We cannot tell if the squares turn.” A square looks the same after a quarter turn. Circle True or False.",
             svg=tpat("square", [0, 90, 180, 270], s=70), work=TF, a="True. A square looks the same, so we cannot see if it turned."),
        dict(stars=3, wide=True, prompt="Make your own pattern. Draw 4 shapes. Each shape makes a half turn.", svg=DRAWP,
             a="any shape drawn up, down, up, down (a half turn each time)"),
    ],
    exit=[
        dict(wide=True, prompt="Draw the next shape. Complete the sentence.", svg=tpat("semi", [0, 270, 180], blanks=1),
             work=fr("The shape makes a {B} turn counterclockwise each time."), a="quarter; the next half circle turned once more (like the 2nd turned upside down)"),
        dict(wide=True, prompt="Circle the turn that is the same as a quarter turn counterclockwise.", work=mc(["a half turn", "a three-quarter turn clockwise", "a full turn"]),
             a="b) a three-quarter turn clockwise"),
    ],
)
L["student_intro"] = "In this lesson we will make patterns by turning one shape. We say how far it turns and which way."
finish_warm(L, WARM4, "Make 10 first with cubes; set half past 9 on a student clock; fold a paper circle into 4; take 2 rods away from 5 rods.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 5 · Shape patterns with turns"
L["guide_url"] = "https://drive.google.com/file/d/1btJ_E1Y8Y_w5k-55l7czaqImEhWOcMDp/view"
L["guide"] = guide(
    one="A repeating pattern can be made by turning one shape the same amount each time: “The shape makes a ___ turn (clockwise / counterclockwise) each time.”",
    dnm="it is ONE shape turning, not different shapes. Say how far AND which way. A turn can have 2 names: a quarter turn counterclockwise = a three-quarter turn clockwise.",
    model="A cut-out shape on a turn card (a clock face), turned by hand to make each next shape.",
    avoid="Degrees and angle words. Asking for a direction for a half turn (it looks the same either way).",
    strands=["addition (fluency)", "time (last week)", "fractions (last term)", "subtracting tens (last month)"],
    checks=["A half turn.", "A clockwise turn goes the way clock hands go.", "Triangle, arrow, triangle: next is an arrow."],
    gate="if naming turns and clockwise / counterclockwise is not secure, recap the last step (describe turns) first: the whole lesson rests on it.",
    vocab=[("turn", "spin around a point"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
    words=["“Is it a new shape, or the same shape turned?”", "“How far does it turn? Which way?”", "“Turn it again. What comes next?”",
           "“Can you say the same turn another way?”"],
    routine="See it, turn it (a cut-out), say the rule, draw it.",
    route=["Recap a pattern of 2 shapes (no turn).", "Show a turning pattern: same shape or new shape?", "Find the rule: how far and which way.",
           "Continue the pattern: turn the shape again.", "Give the second name for the same turn.", "Then a pattern of 2 shapes that each turn, and Bilal's squares."],
    ido_watch=["<b>Draws the same direction again:</b> “Look at the last 2 shapes. How did it turn? Turn it once more.”",
               "<b>Gives only one name for the turn:</b> “Turn the other way. How far to land in the same place?”"],
    talk="Partner A turns a cut-out shape to make a pattern. Partner B says “The shape makes a ___ turn ___ each time.” and draws the next one. Swap.",
    wedo_watch=["<b>Says “quarter turn” with no direction:</b> “Which way: clockwise or counterclockwise?”",
                "<b>Gives a direction for a half turn:</b> “Try both ways. Does it look the same?”"],
    stuck="Give a cut-out of the shape. Put it on the first picture and turn it to match the next one. Count the quarter turns.",
    indep="Check every student's first ★ problem within 2 minutes. Cut-out shapes and turn cards on the tables. Read each question aloud.",
    skip="Protect: continue a turning pattern and say the rule. Leave Bilal's squares and make your own (★★★) until that is secure.",
    exits=["Next half circle and “quarter”: continues and describes a turn pattern.", "A three-quarter turn clockwise: a turn has 2 names."],
    show="Show 4 squares, each turned. Bilal says “The shapes do not turn.” “Can we tell? Why?” (A square looks the same after a quarter turn.)",
    stems="“The shape makes a ___ turn ___ each time.” “It is the same shape turned.” “A quarter turn counterclockwise is the same as a three-quarter turn clockwise.”",
    support="Cut-out 2D shapes, turn cards (a clock face), arrow cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: turn, clockwise, counterclockwise.",
                      point="Each picture is the same shape: only the way it faces changes. Comparing one picture with the next shows how far and which way it turned.",
                      ell="Turn your hand like clock hands: “clockwise.” Turn it back: “counterclockwise.” Students copy and say the words.",
                      student="“The shape makes a quarter turn clockwise each time.” Rehearse: choral, partner, on your own.",
                      tier2="Give each student a cut-out arrow. Turn it on the table to make each next arrow. Ask first: “same shape turned, or new shape?”")

TU = {"k": "turns"}
PM = lambda p: {"k": "patternmaker", "pattern": p, "items": "shapes"}
S2 = lambda name, r: {"k": "shapes2d", "shapes": [{"name": name, "rotate": r}]}
attach(L, {
    "prereq": [
        N("In this problem we name a half turn.", "The arrow turns to point the opposite way: a half turn.", ["Look at the start arrow (gray).", "Look at the end arrow (red).", "Circle half."],
          "Frame: “It is a half turn.”", "Turn your body from facing front to facing back.", "Circling quarter. Response: “Is it facing the other way?”", tools=[{"k": "turns", "start": "up", "turn": "half", "end": True}],
          stuck="Gate: if naming turns is not secure, recap the last step first."),
        N("In this problem we find a clockwise turn.", "Clockwise goes the same way as clock hands.", ["Trace each blue arrow.", "Which goes like a clock?", "Circle A."],
          "Frame: “A is clockwise.”", "Trace around a clock face with a finger.", "Circling B. Response: “Which way do clock hands go?”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}]),
        N("In this problem we continue a pattern of 2 shapes.", "Triangle, arrow, triangle: the 2 shapes take turns.", ["Say the pattern aloud.", "What comes after triangle?", "Draw an arrow."],
          "Frame: “Next is an arrow.”", "Use shape cards.", "Drawing a triangle. Response: “Say it: triangle, arrow, triangle ...”", tools=[PM("AB")]),
    ],
    "ido": [
        N("In this problem the arrow turns each time.", "It is one arrow: up, right, down. Each one is a quarter turn clockwise from the one before, so the next points left.",
          ["Compare arrow 1 and arrow 2: a quarter turn clockwise.", "Check arrow 2 and arrow 3: the same.", "Turn arrow 3 a quarter turn: left.", "Write quarter."],
          "Turn a cut-out arrow as you say it. Frame: “The arrow makes a quarter turn clockwise each time.”", "Put a cut-out arrow on each picture in turn.",
          "Drawing a new shape. Response: “It is the same arrow. Turn it.”", say="“Is it a new shape, or the same shape turned? How far? Which way?”",
          student="“The arrow makes a quarter turn clockwise each time.”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, S2("triangle", 90)]),
        N("In this problem Khadija and Mo describe the same pattern.", "A quarter turn counterclockwise and a three-quarter turn clockwise end in the same place, so both are right.",
          ["Turn the house a quarter counterclockwise: it matches.", "Turn it three quarters clockwise: it matches too.", "Circle c, both."],
          "Frame: “Both are right. A turn can have 2 names.”", "Turn a cut-out both ways and compare.", "Circling only Khadija. Response: “Try Mo's turn. Where does it land?”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}]),
    ],
    "wedo": [
        N("In this problem the triangle turns upside down each time.", "Each triangle faces the opposite way: a half turn. Clockwise or counterclockwise, a half turn lands in the same place.",
          ["Compare triangle 1 and 2: upside down.", "That is a half turn.", "Draw the next one upside down.", "Circle half."],
          "Partner talk: “The triangle makes a half turn each time.”", "Turn a cut-out triangle.", "Drawing it the right way up. Response: “Turn it again: half turn.”", tools=[{"k": "turns", "start": "down", "turn": "half"}]),
        N("In this problem we choose the next house.", "Up, right, down: quarter turns clockwise. Next: pointing left, A.", ["Find the rule: a quarter turn clockwise.", "Turn the last house once more.", "Circle A."],
          "Frame: “The next house points left.”", "Turn a cut-out house.", "Circling C. Response: “Turn the LAST house, not the first.”", tools=[{"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise"}]),
        N("In this problem the flag turns the other way.", "Up, left, down, right: each is a quarter turn counterclockwise (or a three-quarter turn clockwise).",
          ["Compare flag 1 and 2.", "It turned against the clock: counterclockwise.", "Write quarter and counterclockwise."], "Frame: “The flag makes a quarter turn counterclockwise each time.”",
          "Turn a cut-out flag; trace the way with a finger.", "Writing clockwise. Response: “Do clock hands go that way?”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}]),
        N("In this problem 2 shapes take turns, and each one turns.", "The pattern is triangle, arrow, triangle, arrow, and each triangle and each arrow makes a quarter turn clockwise.",
          ["Look at the triangles only: a quarter turn.", "Look at the arrows only: a quarter turn.", "Draw the next triangle, then the next arrow."],
          "Frame: “The shapes take turns. Each one turns a quarter turn clockwise.”", "Cover the arrows; look at the triangles. Then swap.",
          "Drawing the triangle the same way as before. Response: “Does it turn each time?”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, PM("AB")]),
    ],
    "youdo": [
        N("In this problem the arrow makes half turns.", "Up, down, up, down: the next arrow points up.", ["Find the rule: a half turn.", "The last arrow points down.", "Draw it pointing up."],
          "Frame: “The arrow makes a half turn each time.”", "Turn a cut-out arrow.", "Drawing it down. Response: “Turn the last arrow.”",
          tell="“Look at the LAST shape. Turn it.”", tools=[{"k": "turns", "start": "down", "turn": "half"}]),
        N("In this problem we choose the next half circle.", "Quarter turns clockwise: up, right, down, then left: A.", ["Find the rule.", "Turn the last one once more.", "Circle A."],
          "Frame: “The next one is A.”", "Turn a cut-out half circle.", "Circling C. Response: “Turn the last one a quarter turn.”",
          tell="“Find the rule first.”", tools=[{"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise"}]),
        N("In this problem we name the turn.", "The house is upside down each time: a half turn.", ["Compare house 1 and 2.", "Upside down: half turn.", "Circle half turn."],
          "Frame: “It makes a half turn.”", "Turn a cut-out house.", "Circling quarter turn. Response: “Is it on its side or upside down?”",
          tell="“Upside down is a half turn.”", tools=[{"k": "turns", "start": "up", "turn": "half", "end": True}]),
        N("In this problem we describe the triangle pattern.", "★★ Each triangle is a quarter turn clockwise from the one before.", ["Compare 2 triangles.", "Quarter turn.", "The way clock hands go: clockwise."],
          "Frame: “The triangle makes a quarter turn clockwise each time.”", "Turn a cut-out triangle.", "Writing counterclockwise. Response: “Trace the way with your finger.”",
          tell="“Say how far and which way.”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}]),
        N("In this problem we draw the next 2 flags.", "★★ Quarter turns clockwise: up, right, down, then left, then up.", ["Find the rule.", "Turn the last flag: left.", "Turn again: up."],
          "Frame: “The flag makes a quarter turn clockwise.”", "Turn a cut-out flag twice.", "Drawing 2 flags the same. Response: “Turn it each time.”",
          tell="“Turn the shape once for each box.”", tools=[{"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise"}]),
        N("In this problem we find another name for a turn.", "★★ A three-quarter turn clockwise lands where a quarter turn counterclockwise does.", ["Turn an arrow 3 quarters clockwise.", "Turn one a quarter the other way.", "They match: circle b."],
          "Read the 3 choices aloud.", "Turn 2 cut-out arrows and compare.", "Circling a. Response: “Turn it and check where it lands.”",
          tell="“Turn it both ways and compare.”", tools=[{"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}]),
        N("In this problem Bilal says we cannot tell if the squares turn.", "★★★ A square looks the same after a quarter turn, so we cannot tell by looking: true.",
          ["Turn a cut-out square a quarter turn.", "It looks the same.", "Circle True."], "Frame: “It is true. We cannot tell. A square looks the same after a quarter turn.”",
          "Mark one corner of a cut-out square, then turn it.", "Circling False. Response: “Turn a square. Does it look different?”", tell="“Try it with a square.”",
          reveals="Sees that some shapes look the same after a turn. Skip if overloaded.", tools=[S2("square", 90)]),
        N("In this problem we make our own pattern.", "★★★ Half turns: the shape faces up, down, up, down.", ["Choose a shape (an arrow is easy).", "Draw it up.", "Draw it down, then up, then down."],
          "Frame: “My shape makes a half turn each time.”", "Turn a cut-out shape, then draw it.", "Drawing different shapes. Response: “Use ONE shape. Turn it.”",
          tell="“One shape. Turn it each time.”", reveals="Makes a turn pattern. Skip if overloaded.", tools=[{"k": "turns", "start": "up", "turn": "half"}]),
    ],
    "exit": [
        N("In this problem we continue a half circle pattern.", "Quarter turns counterclockwise: draw the next turn and write quarter.", ["Find the rule.", "Draw the next half circle.", "Write quarter."],
          "Read the question aloud.", "Read aloud; allow a cut-out.", "Drawing the half circle the same way. Note it.", reveals="Continues and describes a turn pattern.",
          tools=[{"k": "turns", "start": "down", "turn": "quarter", "dir": "counterclockwise", "char": "arrow"}]),
        N("In this problem we give a turn another name.", "A quarter turn counterclockwise = a three-quarter turn clockwise.", ["Think of turning both ways.", "Circle b."],
          "Read the choices aloud.", "Read aloud.", "Circling a. Note it.", reveals="A turn has 2 names.",
          tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}]),
    ],
})
finish36(L)

# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S_turn(shape, turn, d=None, start="up"):
    """support card: turn a cut-out shape on a clock-face turn card to make each next picture."""
    way = f" {d}" if d else ""
    q = {"quarter": "1 quarter", "half": "2 quarters", "three-quarter": "3 quarters"}[turn]
    return S([f"Put a cut-out {shape} on a turn card (a paper clock face).", f"Match it to the first picture. Mark its top with a dot.",
              f"Turn it {q}{way}. Does it match the next picture?", "Turn it again the same way to make the next one."],
             ["Draw a + on the clock face: 4 quarter turns make a full turn.", f"Draw a curved arrow for each {turn} turn{way}.", "Draw the shape where the arrow ends."],
             f"“It is the same {shape} each time. It makes a {turn} turn{way} each time.”",
             [{"k": "turns", "start": start, "turn": turn, **({"dir": d} if d else {}), "end": True}])


SUPPORT = {
    "prereq": [S_turn("arrow", "half"), S_turn("arrow", "quarter", "clockwise"),
               S(["Lay shape cards: triangle, arrow, triangle.", "Say the pattern aloud and clap.", "Pick the next card: arrow."], ["Draw the 3 shapes.", "Write A under each triangle, B under each arrow.", "A, B, A, so B is next."],
                 "“2 shapes take turns: triangle, arrow, triangle, arrow.”", [PM("AB")])],
    "ido": [S_turn("arrow", "quarter", "clockwise"),
            S(["Put 2 cut-out houses on the first picture.", "Turn one a quarter counterclockwise. Turn the other 3 quarters clockwise.", "Both land the same way: both are right."],
              ["Draw a clock face.", "Draw 1 short arrow the other way and 1 long arrow (3 quarters) clockwise.", "They end at the same place."],
              "“A quarter turn one way lands where 3 quarters the other way lands.”",
              [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}])],
    "wedo": [S_turn("triangle", "half"), S_turn("house", "quarter", "clockwise", "down"), S_turn("flag", "quarter", "counterclockwise"),
             S(["Cut out a triangle and an arrow.", "Put them down in turn: triangle, arrow.", "Turn each one a quarter clockwise before you put it down again."],
               ["Cover the arrows: look only at the triangles.", "Cover the triangles: look only at the arrows.", "Draw the next of each."],
               "“2 shapes take turns, and each one turns a quarter turn clockwise.”", [{"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise", "end": True}, PM("AB")])],
    "youdo": [S_turn("arrow", "half", start="down"), S_turn("half circle", "quarter", "clockwise", "down"), S_turn("house", "half"),
              S_turn("triangle", "quarter", "clockwise"), S_turn("flag", "quarter", "clockwise", "down"),
              S(["Hold 2 cut-out arrows pointing up.", "Turn one 3 quarters clockwise.", "Turn the other 1 quarter counterclockwise. Compare."],
                ["Draw a clock face.", "Trace 3 quarters clockwise. Trace 1 quarter counterclockwise.", "Same end."], "“3 quarters one way is 1 quarter the other way.”",
                [{"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}]),
              S(["Mark one corner of a paper square with a dot.", "Turn it a quarter turn.", "It looks the same, but the dot moved."], ["Draw a square with a dot in one corner.", "Draw it again after a quarter turn: the dot moves."],
                "“A square looks the same after a quarter turn, so we cannot see the turn.”", [S2("square", 90)]),
              S_turn("arrow", "half")],
    "exit": [S_turn("half circle", "quarter", "counterclockwise", "down"),
             S(["Hold a cut-out arrow pointing up.", "Turn it a quarter counterclockwise.", "Turn another 3 quarters clockwise: the same."], ["Draw a clock face.", "Trace both turns.", "They end at the same place."],
               "“A quarter turn counterclockwise is a three-quarter turn clockwise.”", [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}])],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd_s(support=_s)

L["warm4_guides"] = [
    _gd_s(intro="In this box we add 6 and 7.", steps=["Start at 7.", "Make 10: 7 and 3.", "3 more: 13.", "Write 13."],
          point="6 is 3 and 3. 7 + 3 makes 10, then 3 more is 13.", ell="Frame: “6 and 7 is ___.”", tier2="2 ten frames: 7, then add 6.",
          watch="Writing 12. Response: “Count the second frame.”", tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=S(["Put 7 counters on a ten frame.", "Add 6: 3 fill the frame, 3 go on the next.", "10 and 3 is 13."], ["Draw a number line 5 to 15.", "Jump 3 to 10, then 3 to 13."],
                    "“Make 10 first.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 5, "to": 15, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}])),
    _gd_s(intro="In this box we read half past 9.", steps=["Minute hand on 6: half past.", "Hour hand passed 9.", "Write 9."],
          point="The minute hand went half way around, so it is half past. The hour hand has passed 9.", ell="Frame: “It is half past ___.”",
          tier2="Set half past 9 on a student clock.", watch="Writing 10. Response: “Has the hour hand reached 10?”", tools=[{"k": "clock", "time": "9:30"}],
          support=S(["Set a geared clock to 9 o’clock.", "Turn the long hand to 6.", "The short hand moves half way to 10."], ["Draw a clock. Shade the right half.", "Draw the short hand between 9 and 10."],
                    "“Half way around: half past 9.”", [{"k": "clock", "time": "9:30"}])),
    _gd_s(intro="In this box we check if 1 quarter is shaded.", steps=["Count the equal parts: 4.", "Count the shaded parts: 1.", "Circle yes."],
          point="A quarter is 1 of 4 equal parts.", ell="Frame: “1 of 4 equal parts is 1 quarter.”", tier2="Fold a paper circle into 4.",
          watch="Circling no. Response: “How many equal parts? How many shaded?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 1}],
          support=S(["Fold a paper circle in half, then in half again.", "Color 1 part."], ["Draw a circle with a +.", "Shade 1 part."], "“4 equal parts. 1 is shaded: 1 quarter.”",
                    [{"k": "fractionbar", "den": 4, "shaded": 1}])),
    _gd_s(intro="In this box we subtract 20 from 50.", steps=["50 is 5 tens.", "Take away 2 tens.", "3 tens is 30.", "Write 30."],
          point="5 − 2 = 3, so 5 tens − 2 tens = 3 tens, 30.", ell="Frame: “5 tens take away 2 tens is ___ tens.”", tier2="Take 2 rods away from 5 rods.",
          watch="Writing 3. Response: “3 what? 3 tens is 30.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}],
          support=S(["Take 5 bundles of 10 straws.", "Take away 2.", "Count in tens: 30."], ["Draw 5 sticks.", "Cross out 2.", "Count in tens: 10, 20, 30."],
                    "“5 tens take away 2 tens leaves 3 tens.”", [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 5, "to": 15, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 7], "answer": 13}],
        [{"k": "clock", "time": "9:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}, {"k": "base10", "a": 50, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 30}],
    ],
    "prereq": [
        [{"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}],
    ],
    "ido": [
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 90}]}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
    "wedo": [
        [{"k": "turns", "start": "down", "turn": "half"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}],
        [{"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "youdo": [
        [{"k": "turns", "start": "down", "turn": "half"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}],
        [{"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 3}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
        [{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 90}]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "turns", "start": "up", "turn": "half"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
    "exit": [
        [{"k": "turns", "start": "down", "turn": "quarter", "dir": "counterclockwise", "char": "arrow"}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "down", "mode": "turns"}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}, {"k": "gridmap", "size": 5, "start": [2, 2], "face": "up", "mode": "turns"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 5, "to": 15, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}),
        ({"k": "clock", "time": "9:30"}, {"k": "clock", "time": "9:30", "digital": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}),
    ],
    "prereq": [
        ({"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}),
    ],
    "ido": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}),
    ],
    "wedo": [
        ({"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "right", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
    ],
    "youdo": [
        ({"k": "turns", "start": "down", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "down", "turn": "quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "three-quarter", "dir": "clockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 3}),
        ({"k": "shapes2d", "shapes": [{"name": "square", "rotate": 90}]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}),
        ({"k": "turns", "start": "up", "turn": "half", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
    ],
    "exit": [
        ({"k": "turns", "start": "down", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'clock', 'time': '9:30'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a quarter shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 20 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['quarter', 'half'], answer='half', correct_when='Points to or taps half: half', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'end': True}),
        dict(mode='point', prompt='Point to the clockwise turn.', at=1, correct_when='Points to A', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise', 'end': True}),
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: an arrow', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the turn card: quarter, half or full.', choices=['quarter turn', 'half turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter; the next arrow points left', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['Khadija', 'Mo', 'both'], answer='both', correct_when='Points to or taps both: c) both', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'end': True}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['quarter', 'half', 'three-quarter'], answer='half', correct_when='Points to or taps half: half; the next triangle is upside down (like the 2nd)', tool={'k': 'turns', 'start': 'down', 'turn': 'half'}),
        dict(mode='point', prompt='Point to the shape that comes next.', at=1, correct_when='Points to A', tool={'k': 'turns', 'start': 'down', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='hold_up', card='word', prompt='Show the turn card: quarter, half or full.', choices=['quarter turn', 'half turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter; counterclockwise (or three-quarter; clockwise)', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'end': True}),
        dict(mode='build', prompt='Use the turn arrow to show the next 2 shapes.', correct_when='Builds it: a triangle turned a half turn from the first; an arrow pointing down', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use the turn arrow to show the next shape.', correct_when='Builds it: an arrow pointing up', tool={'k': 'turns', 'start': 'down', 'turn': 'half'}),
        dict(mode='point', prompt='Point to the shape that comes next.', at=1, correct_when='Points to A', tool={'k': 'turns', 'start': 'down', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='tap', card='word', prompt='Point to the right turn.', choices=['quarter turn', 'half turn'], answer='half turn', correct_when='Points to or taps half turn: half turn', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'end': True}),
        dict(mode='hold_up', card='word', prompt='Show the turn card: quarter, half or full.', choices=['quarter turn', 'half turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter; clockwise (or three-quarter; counterclockwise)', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise', 'end': True}),
        dict(mode='build', prompt='Use the turn arrow to show the next 2 shapes.', correct_when='Builds it: flag turned to 270 (pointing left), then up again', tool={'k': 'turns', 'start': 'down', 'turn': 'quarter', 'dir': 'clockwise'}),
        dict(mode='tap', card='picture', prompt='Point to the right one.', choices=['a half turn', 'a quarter turn counterclockwise', 'a full turn'], answer='a quarter turn counterclockwise', correct_when='Points to or taps a quarter turn counterclockwise: b) a quarter turn counterclockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'three-quarter', 'dir': 'clockwise', 'end': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. A square looks the same, so we cannot see if it turned.', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 90}]}),
        dict(mode='build', prompt='Use the turn arrow to show 4 shapes.', correct_when='Builds it: any shape drawn up, down, up, down (a half turn each time)', tool={'k': 'turns', 'start': 'up', 'turn': 'half'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the turn card: quarter, half or full.', choices=['quarter turn', 'half turn', 'full turn'], answer='quarter turn', correct_when='Shows quarter turn: quarter; the next half circle turned once more (like the 2nd turned upside down)', tool={'k': 'turns', 'start': 'down', 'turn': 'quarter', 'dir': 'counterclockwise', 'char': 'arrow'}),
        dict(mode='tap', card='picture', prompt='Point to the right one.', choices=['a half turn', 'a three-quarter turn clockwise', 'a full turn'], answer='a three-quarter turn clockwise', correct_when='Points to or taps a three-quarter turn clockwise: b) a three-quarter turn clockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'end': True}),
    ],
})
