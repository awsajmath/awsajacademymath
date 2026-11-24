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

DRAWP = W(svg._svg(520, 150, '<rect x="4" y="4" width="512" height="142" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'))
TURN_WORDS = f'<p class="frame">{pick("quarter", "half", "three-quarter")}</p>'
DIR_WORDS = f'<p class="frame">{pick("clockwise", "counterclockwise")}</p>'

WARM4 = [
    calc("6 + 7 =", "13", "Addition", "fluency"),
    Wm(wq("Circle the turn.", turn("up", 0.25, s=130)) + f'<p class="frame">{pick("quarter turn", "half turn")}</p>', "quarter turn",
       "Is it a quarter turn or a half turn?", "Position", "last week"),
    Wm(wq("Draw the next shape.", mixpat([("tri", 0), ("square", 0), ("tri", 0), ("square", 0)], blanks=1, s=56)), "triangle",
       "Triangle, square, triangle, square. What comes next?", "Patterns", "last term"),
    calc("52 − 20 =", "32", "Subtraction", "last month"),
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
        vocab=[("turn", "spin round a point"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
        svg=tpat("arrow", [0, 90, 180, 270], s=80),
        rule="It is the same arrow each time. It makes a quarter turn clockwise each time. The next arrow points up again.",
        stem="The shape makes a ___ turn ___ each time.",
    ),
    ido=[
        dict(wide=True, prompt="Draw the next shape. Complete the sentence.", svg=tpat("arrow", [0, 90, 180], blanks=1),
             work=fr("The arrow makes a {B} turn clockwise each time."), a="quarter; the next arrow points left",
             notes="Up, right, down: a quarter turn clockwise each time. Turn again: left."),
        dict(wide=True, prompt="Kim says: “A quarter turn counterclockwise each time.” Mo says: “A three-quarter turn clockwise each time.” Who is right?",
             svg=tpat("house", [0, 270, 180]), work=mc(["Kim", "Mo", "both"]), a="c) both",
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
             a="quarter; clockwise"),
        dict(stars=2, wide=True, prompt="Draw the next 2 shapes.", svg=tpat("flag", [0, 90, 180], blanks=2), a="flag turned to 270 (pointing left), then up again"),
        dict(stars=2, wide=True, prompt="A three-quarter turn clockwise is the same as:", work=mc(["a half turn", "a quarter turn counterclockwise", "a full turn"]),
             a="b) a quarter turn counterclockwise"),
        dict(stars=3, wide=True, prompt="Tiny says: “The squares do not turn.” A square looks the same after a quarter turn. Circle True or False.",
             svg=tpat("square", [0, 90, 180, 270], s=70), work=TF, a="True. A square looks the same, so we cannot see if it turned."),
        dict(stars=3, wide=True, prompt="Make your own pattern. Draw 4 shapes. Each shape makes a half turn.", svg=DRAWP,
             a="any shape drawn up, down, up, down (a half turn each time)"),
    ],
    exit=[
        dict(wide=True, prompt="Draw the next shape. Complete the sentence.", svg=tpat("tri", [0, 90, 180], blanks=1),
             work=fr("The shape makes a {B} turn clockwise each time."), a="quarter; the next triangle turned once more"),
        dict(wide=True, prompt="A quarter turn counterclockwise is the same as:", work=mc(["a half turn", "a three-quarter turn clockwise", "a full turn"]),
             a="b) a three-quarter turn clockwise"),
    ],
)
L["student_intro"] = "In this lesson we will make patterns by turning one shape. We say how far it turns and which way."
finish_warm(L, WARM4, "Make 10 first with cubes; turn your arm a quarter turn; build the pattern with shape cards; count back 2 tens on a hundred square.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 5 · Shape patterns with turns"
L["guide_url"] = "https://drive.google.com/file/d/1btJ_E1Y8Y_w5k-55l7czaqImEhWOcMDp/view"
L["guide"] = guide(
    one="A repeating pattern can be made by turning one shape the same amount each time: “The shape makes a ___ turn (clockwise / counterclockwise) each time.”",
    dnm="it is ONE shape turning, not different shapes. Say how far AND which way. A turn can have 2 names: a quarter turn counterclockwise = a three-quarter turn clockwise.",
    model="A cut-out shape on a turn card (a clock face), turned by hand to make each next shape.",
    avoid="Degrees and angle words. Asking for a direction for a half turn (it looks the same either way).",
    strands=["addition (fluency)", "position (last week)", "patterns (last term)", "subtraction (last month)"],
    checks=["A half turn.", "A clockwise turn goes the way clock hands go.", "Triangle, arrow, triangle: next is an arrow."],
    gate="if naming turns and clockwise / counterclockwise is not secure, recap the last step (describe turns) first: the whole lesson rests on it.",
    vocab=[("turn", "spin round a point"), ("clockwise", "the way clock hands go"), ("counterclockwise", "the other way")],
    words=["“Is it a new shape, or the same shape turned?”", "“How far does it turn? Which way?”", "“Turn it again. What comes next?”",
           "“Can you say the same turn another way?”"],
    routine="See it, turn it (a cut-out), say the rule, draw it.",
    route=["Recap a pattern of 2 shapes (no turn).", "Show a turning pattern: same shape or new shape?", "Find the rule: how far and which way.",
           "Continue the pattern: turn the shape again.", "Give the second name for the same turn.", "Then a pattern of 2 shapes that each turn, and Tiny's squares."],
    ido_watch=["<b>Draws the same direction again:</b> “Look at the last 2 shapes. How did it turn? Turn it once more.”",
               "<b>Gives only one name for the turn:</b> “Turn the other way. How far to land in the same place?”"],
    talk="Partner A turns a cut-out shape to make a pattern. Partner B says “The shape makes a ___ turn ___ each time.” and draws the next one. Swap.",
    wedo_watch=["<b>Says “quarter turn” with no direction:</b> “Which way: clockwise or counterclockwise?”",
                "<b>Gives a direction for a half turn:</b> “Try both ways. Does it look the same?”"],
    stuck="Give a cut-out of the shape. Put it on the first picture and turn it to match the next one. Count the quarter turns.",
    indep="Check every student's first ★ problem within 2 minutes. Cut-out shapes and turn cards on the tables. Read each question aloud.",
    skip="Protect: continue a turning pattern and say the rule. Leave Tiny's squares and make your own (★★★) until that is secure.",
    exits=["Next triangle and “quarter”: continues and describes a turn pattern.", "A three-quarter turn clockwise: a turn has 2 names."],
    show="Show 4 squares, each turned. Tiny says “The shapes do not turn.” “Can we tell? Why?” (A square looks the same after a quarter turn.)",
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
          "Frame: “It is a half turn.”", "Turn your body from facing front to facing back.", "Circling quarter. Response: “Is it facing the other way?”", tools=[TU],
          stuck="Gate: if naming turns is not secure, recap the last step first."),
        N("In this problem we find a clockwise turn.", "Clockwise goes the same way as clock hands.", ["Trace each blue arrow.", "Which goes like a clock?", "Circle A."],
          "Frame: “A is clockwise.”", "Trace round a clock face with a finger.", "Circling B. Response: “Which way do clock hands go?”", tools=[TU]),
        N("In this problem we continue a pattern of 2 shapes.", "Triangle, arrow, triangle: the 2 shapes take turns.", ["Say the pattern aloud.", "What comes after triangle?", "Draw an arrow."],
          "Frame: “Next is an arrow.”", "Use shape cards.", "Drawing a triangle. Response: “Say it: triangle, arrow, triangle ...”", tools=[PM("AB")]),
    ],
    "ido": [
        N("In this problem the arrow turns each time.", "It is one arrow: up, right, down. Each one is a quarter turn clockwise from the one before, so the next points left.",
          ["Compare arrow 1 and arrow 2: a quarter turn clockwise.", "Check arrow 2 and arrow 3: the same.", "Turn arrow 3 a quarter turn: left.", "Write quarter."],
          "Turn a cut-out arrow as you say it. Frame: “The arrow makes a quarter turn clockwise each time.”", "Put a cut-out arrow on each picture in turn.",
          "Drawing a new shape. Response: “It is the same arrow. Turn it.”", say="“Is it a new shape, or the same shape turned? How far? Which way?”",
          student="“The arrow makes a quarter turn clockwise each time.”", tools=[TU, S2("triangle", 90)]),
        N("In this problem Kim and Mo describe the same pattern.", "A quarter turn counterclockwise and a three-quarter turn clockwise end in the same place, so both are right.",
          ["Turn the house a quarter counterclockwise: it matches.", "Turn it three quarters clockwise: it matches too.", "Circle c, both."],
          "Frame: “Both are right. A turn can have 2 names.”", "Turn a cut-out both ways and compare.", "Circling only Kim. Response: “Try Mo's turn. Where does it land?”", tools=[TU]),
    ],
    "wedo": [
        N("In this problem the triangle turns upside down each time.", "Each triangle faces the opposite way: a half turn. Clockwise or counterclockwise, a half turn lands in the same place.",
          ["Compare triangle 1 and 2: upside down.", "That is a half turn.", "Draw the next one upside down.", "Circle half."],
          "Partner talk: “The triangle makes a half turn each time.”", "Turn a cut-out triangle.", "Drawing it the right way up. Response: “Turn it again: half turn.”", tools=[TU]),
        N("In this problem we choose the next house.", "Up, right, down: quarter turns clockwise. Next: pointing left, A.", ["Find the rule: a quarter turn clockwise.", "Turn the last house once more.", "Circle A."],
          "Frame: “The next house points left.”", "Turn a cut-out house.", "Circling C. Response: “Turn the LAST house, not the first.”", tools=[TU]),
        N("In this problem the flag turns the other way.", "Up, left, down, right: each is a quarter turn counterclockwise (or a three-quarter turn clockwise).",
          ["Compare flag 1 and 2.", "It turned against the clock: counterclockwise.", "Write quarter and counterclockwise."], "Frame: “The flag makes a quarter turn counterclockwise each time.”",
          "Turn a cut-out flag; trace the way with a finger.", "Writing clockwise. Response: “Do clock hands go that way?”", tools=[TU]),
        N("In this problem 2 shapes take turns, and each one turns.", "The pattern is triangle, arrow, triangle, arrow, and each triangle and each arrow makes a quarter turn clockwise.",
          ["Look at the triangles only: a quarter turn.", "Look at the arrows only: a quarter turn.", "Draw the next triangle, then the next arrow."],
          "Frame: “The shapes take turns. Each one turns a quarter turn clockwise.”", "Cover the arrows; look at the triangles. Then swap.",
          "Drawing the triangle the same way as before. Response: “Does it turn each time?”", tools=[TU, PM("AB")]),
    ],
    "youdo": [
        N("In this problem the arrow makes half turns.", "Up, down, up, down: the next arrow points down.", ["Find the rule: a half turn.", "The last arrow points down.", "Draw it pointing up."],
          "Frame: “The arrow makes a half turn each time.”", "Turn a cut-out arrow.", "Drawing it down. Response: “Turn the last arrow.”",
          tell="“Look at the LAST shape. Turn it.”", tools=[TU]),
        N("In this problem we choose the next half circle.", "Quarter turns clockwise: up, right, down, then left: A.", ["Find the rule.", "Turn the last one once more.", "Circle A."],
          "Frame: “The next one is A.”", "Turn a cut-out half circle.", "Circling C. Response: “Turn the last one a quarter turn.”",
          tell="“Find the rule first.”", tools=[TU]),
        N("In this problem we name the turn.", "The house is upside down each time: a half turn.", ["Compare house 1 and 2.", "Upside down: half turn.", "Circle half turn."],
          "Frame: “It makes a half turn.”", "Turn a cut-out house.", "Circling quarter turn. Response: “Is it on its side or upside down?”",
          tell="“Upside down is a half turn.”", tools=[TU]),
        N("In this problem we describe the triangle pattern.", "★★ Each triangle is a quarter turn clockwise from the one before.", ["Compare 2 triangles.", "Quarter turn.", "The way clock hands go: clockwise."],
          "Frame: “The triangle makes a quarter turn clockwise each time.”", "Turn a cut-out triangle.", "Writing counterclockwise. Response: “Trace the way with your finger.”",
          tell="“Say how far and which way.”", tools=[TU]),
        N("In this problem we draw the next 2 flags.", "★★ Quarter turns clockwise: up, right, down, then left, then up.", ["Find the rule.", "Turn the last flag: left.", "Turn again: up."],
          "Frame: “The flag makes a quarter turn clockwise.”", "Turn a cut-out flag twice.", "Drawing 2 flags the same. Response: “Turn it each time.”",
          tell="“Turn the shape once for each box.”", tools=[TU]),
        N("In this problem we find another name for a turn.", "★★ A three-quarter turn clockwise lands where a quarter turn counterclockwise does.", ["Turn an arrow 3 quarters clockwise.", "Turn one a quarter the other way.", "They match: circle b."],
          "Read the 3 choices aloud.", "Turn 2 cut-out arrows and compare.", "Circling a. Response: “Turn it and check where it lands.”",
          tell="“Turn it both ways and compare.”", tools=[TU]),
        N("In this problem Tiny says the squares do not turn.", "★★★ A square looks the same after a quarter turn, so turned squares look the same: true. We cannot tell by looking.",
          ["Turn a cut-out square a quarter turn.", "It looks the same.", "Circle True."], "Frame: “It is true. A square looks the same after a quarter turn.”",
          "Mark one corner of a cut-out square, then turn it.", "Circling False. Response: “Turn a square. Does it look different?”", tell="“Try it with a square.”",
          reveals="Sees that some shapes look the same after a turn. Skip if overloaded.", tools=[S2("square", 90)]),
        N("In this problem we make our own pattern.", "★★★ Half turns: the shape faces up, down, up, down.", ["Choose a shape (an arrow is easy).", "Draw it up.", "Draw it down, then up, then down."],
          "Frame: “My shape makes a half turn each time.”", "Turn a cut-out shape, then draw it.", "Drawing different shapes. Response: “Use ONE shape. Turn it.”",
          tell="“One shape. Turn it each time.”", reveals="Makes a turn pattern. Skip if overloaded.", tools=[TU]),
    ],
    "exit": [
        N("In this problem we continue a triangle pattern.", "Quarter turns clockwise: draw the next turn and write quarter.", ["Find the rule.", "Draw the next triangle.", "Write quarter."],
          "Read the question aloud.", "Read aloud; allow a cut-out.", "Drawing the triangle the same way. Note it.", reveals="Continues and describes a turn pattern."),
        N("In this problem we give a turn another name.", "A quarter turn counterclockwise = a three-quarter turn clockwise.", ["Think of turning both ways.", "Circle b."],
          "Read the choices aloud.", "Read aloud.", "Circling a. Note it.", reveals="A turn has 2 names."),
    ],
})
finish36(L)
