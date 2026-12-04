"""PK4 · Find 1, 2 and 3 (Block 3 Step 1).
Sources: WRM Reception Autumn Block 3 (It's me 1, 2, 3!) Step 1: the teaching slides ("How many?"; "Match the number.";
"Which cards show 2? 3? 1?" sorted into "2" and "not 2"; "There are 2 ___."), the step page (notes and guidance, key
questions, sentence stems, adult-led activities: picture cards to match and sort, Anno's Counting Book, a number hunt,
number cards with numerals and pictures) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, one, row, beads, pcard, dice, numcards, ff, line_of, guide, WARM_GUIDE,
                         attach, match, hmatch, RED, BLU, A)

C = lambda inner: pcard(inner, size=100)
ROWS = lambda kind, n, s=44: A.dice_of(kind, n, s=150, ps=56) if n == 3 else line_of(kind, n, s=s, gap=10)
H = lambda n: A.hand(n, s=120)

L = dict(
    id="PK_Find_1_2_and_3", warm_h=30, check_h=46,
    tools=["counters", "dotcards", "tenframe", "numcards"],
    grade="PK4",
    title="Find 1, 2 and 3",
    ican="I can find 1, 2 and 3.",
    ccss="K.CC.B.4, K.CC.B.5",
    wrm="WRM Reception · Autumn Block 3 · Step 1",
    student_intro="In this lesson we will find 1, 2 and 3 in many ways.",
    warm4=[
        dict(q=f'<p>Circle the big dog.</p>{V(side(one("dog", 80), one("dog", 150), gap=60, valign="bottom"))}',
             a="the dog on the right", slide="Circle the big dog.", strand="Size", when="last week"),
        dict(q=f'<p>Color the next bead.</p>{V(beads(5, s=60, cols=[RED, BLU, RED, BLU], write=False))}',
             a="red", slide="Color the next bead.", strand="Patterns", when="last week"),
    ],
    prereq=[
        dict(q=f'Touch and count the balls.{V(line_of("ball", 3, s=80, gap=30))}', a="3 (touches each ball once)",
             slide="Touch and count the balls."),
        dict(q=f'Count the cars. Show me on your fingers.{V(line_of("car", 2, s=90, gap=40))}', a="2 (shows 2 fingers)",
             slide="Count the cars. Show me on your fingers."),
    ],
    intro=dict(
        vocab=[("how many", "the number we count"), ("in all", "all of them"), ("not", "a different number")],
        svg=side(C(dice(2, 90)), C(ROWS("chick", 2, 52)), C(H(2)), gap=24),
        rule="2 can look different. It is still 2.",
        stem="There are ___ in all.",
    ),
    ido=[
        dict(prompt="Count the pencils.", svg=A.pot(3, s=80),
             a="3. “There are 3 pencils in all.”",
             notes="SAY: 'How many pencils?' Touch each pencil and count: 1, 2, 3. Sweep your hand over all of them: 'There are 3 pencils in all.' "
                   "The last number we say is how many. Children count with you, then say the stem."),
        dict(prompt="Find the cards that show 2.", svg=side(C(dice(2, 90)), C(ROWS("strawberry", 3, 40)), C(ROWS("chick", 2, 52)), C(one("apple", 80)), C(H(2)), gap=18),
             a="the dot card (2), the 2 chicks and the hand with 2 fingers",
             notes="Make 2 hoops on the floor: '2' and 'not 2'. Hold up each card. ASK: 'Is it 2?' Touch and count to check. "
                   "Put it in a hoop. SAY: 'There are 2 chicks.' 'There is 1 apple. It is not 2.'"),
    ],
    wedo=[
        dict(prompt="Find the cards that show 3.", svg=side(C(ROWS("pear", 3, 40)), C(dice(1, 90)), C(dice(3, 90)), C(ROWS("ball", 2, 50)), C(H(3)), gap=18),
             a="the 3 pears, the dot card (3) and the hand with 3 fingers",
             notes="Children come up and sort each card into the '3' or 'not 3' hoop. The class checks: touch and count. "
                   "All say: 'There are 3 pears.' Ask: 'How do you know it is 3?'"),
        dict(prompt="Find the cards that show 1.", svg=side(C(one("strawberry", 80)), C(dice(2, 90)), C(H(1)), C(ROWS("pear", 2, 50)), C(dice(1, 90)), gap=18),
             a="the strawberry, the hand with 1 finger and the dot card (1)",
             notes="Sort into '1' and 'not 1'. SAY: 'There is 1 strawberry.' Note the word 'is' for 1. "
                   "Children find 1 thing in the classroom: 1 door, 1 clock."),
        dict(prompt="Match the cards to the numbers.", svg=match([ROWS("ball", 3, 52), one("cat", 70), ROWS("fish", 2, 60)], [1, 2, 3], write=False),
             a="3 balls to 3, 1 cat to 1, 2 fish to 2",
             notes="Children take turns. Count the pictures on a card, then draw a line with a finger to the number. "
                   "SAY: 'There are 3 balls. I match it to 3.' Then go on a number hunt: find 1, 2 and 3 in the room."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cards that show 3.", svg=side(C(ROWS("apple", 3, 38)), C(dice(2, 90)), C(ROWS("duck", 3, 38)), C(one("ball", 80)), gap=16),
             a="the 3 apples and the 3 ducks"),
        dict(stars=1, prompt="Count the fish. Circle the number.", svg=stack(line_of("fish", 3, s=80, gap=24), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24),
             a="3"),
        dict(stars=2, prompt="Count the fingers. Circle the number.", svg=side(A.hand(2, s=130), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=70),
             a="2"),
        dict(stars=3, prompt="Match each card to its number.", svg=hmatch([one("banana", 80), ROWS("cookie", 3, 52), ROWS("bird", 2, 60)], [2, 3, 1], size=130, vgap=60),
             a="1 banana to 1, 3 cookies to 3, 2 birds to 2"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the cards that show 2.", svg=side(C(ROWS("star", 2, 52)), C(dice(3, 90)), C(H(2)), C(one("cat", 80)), gap=20),
             work="", a="the 2 stars and the hand with 2 fingers. “There are 2 stars.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 3 · Step 1 · Find 1, 2 and 3"
L["guide_url"] = "https://drive.google.com/file/d/19BNWfAM4L3M-Ia7E-t6weD70XX3uCAzj/view"
L["guide"] = guide(
    one_line="1, 2 and 3 can look many ways (dot cards, fingers, real objects, a picture) but the number is the same. Children say: “There are ___ in all.”",
    dnm="touch each object once; the last number we say is how many.",
    model="Picture cards (objects, dot cards, fingers) sorted into 2 hoops on the floor: “2” and “not 2”.",
    avoid="Numbers past 3. Asking children to make their own set (next lessons).",
    rotate="size, patterns",
    check=["Touch and count 3 balls.", "Count 2 cars and show 2 fingers."],
    gate="if a child cannot say one, two, three in order, chant 1, 2, 3 with fingers and objects before the lesson.",
    words=["<b>how many</b> = the number we count", "<b>in all</b> = all of them", "<b>not</b> = a different number"],
    tw=["“How many?”", "“Is it 2 or not 2?”", "“How do you know?”"],
    routine="See it, touch it, count it, say the last number, say the stem.",
    ido_route=["Count 3 pencils: the last number is how many.", "Sort cards into “2” and “not 2”."],
    ido_watch=["<b>Counts a pencil twice:</b> “One touch, one number.”"],
    wedo="We Do 1 is partly worked: 2 ducks are counted; children count the last duck and circle 3. Then sort cards for 3 and for 1, match cards to the numbers 1, 2, 3 and go on a number hunt.",
    wedo_watch=["<b>Thinks a new picture is a new number:</b> “3 pears, 3 dots. Both 3.”"],
    youdo="Read each prompt aloud. Counters on the tables to put on each picture. Check every child's first ★ problem.",
    skip="Protect: the 3 ★ problems (count, then circle the number). Leave the cards and the matching (Extra Practice) until counting 1 to 3 is secure.",
    exit_items=["Child circles all the cards that show 2.", "Child counts 3 objects: “There are 3 in all.”"],
    showcall="Hold up a dot card with 2 and 2 chicks. “Are they the same number? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“There is 1 ___.” “There are 2 ___.” “There are ___ in all.”",
    support="Put a counter on each picture as you count. Start with “Is it 2 or not 2?”",
    resources="WRM Reception Autumn Block 3 Step 1 slides and adult-led ideas (picture cards to match and sort, a number hunt, number cards). "
              "Get ready: picture cards for 1, 2 and 3, 2 hoops, numeral cards 1 to 3, dot cards, five frames and counters, a pencil pot.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find 1, 2 and 3 in many ways.",
                       point="2 can look different. It is still 2.",
                       ell="Pre-teach 3 words: how many (open hands), in all (sweep over all), not (shake head).",
                       student="“There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects to touch and move as you count.")
N = lambda n: [{"k": "counters", "n": n, "color": "red"}, {"k": "tenframe", "count": n}]
attach(L, {
    "prereq": [
        _gd(intro="Here are some balls. We touch and count.", steps=["Touch the first ball: 1.", "Touch the next: 2, then 3.", "Say: “3.”"],
            tools=N(3), point="Touch each ball once, so each ball gets one number. The last number is how many.", ell="Count together: “1, 2, 3.”", tier2="Move a counter onto each ball.",
            watch="Touching one twice. Response: “One touch, one number. Move a counter onto each ball.”", say="“How many balls? How do you know?”"),
        _gd(intro="Here are some cars. Count, then show me on your fingers.", steps=["Count the cars: 1, 2.", "Show 2 fingers.", "Say: “2.”"],
            tools=[{"k": "fingers", "n": 2}], point="Say how many, then show the same number on fingers: 1 finger for each car.", ell="Show your fingers as you say the number.",
            tier2="Fold down fingers to start, then lift 1, then 2.", watch="Showing 3 fingers. Response: “Put 1 finger by each car. Count your fingers.”",
            stuck="Gate: if a child cannot say 1, 2, 3 in order, chant it with fingers before the lesson.", say="“How many cars? Show me. How do you know your fingers match?”"),
    ],
    "ido": [
        _gd(intro="Here is a pencil pot. How many pencils?", steps=["Touch each pencil: 1, 2, 3.", "Sweep over all of them.", "Say: “There are 3 pencils in all.”"],
            tools=N(3), point="The last number we say is how many, because we gave each pencil one number.", say="“How many pencils in all? How do you know?”", student="“There are 3 pencils in all.”",
            ell="Sweep your hand: “in all.”", tier2="Take the pencils out and count them into a line.",
            watch="Counting again when asked how many. Response: “You said 3 last. That tells how many. So there are 3.”"),
        _gd(intro="Look at the cards. Which ones show 2?", steps=["Point to a card.", "Count it: is it 2?", "Put it in “2” or “not 2”."],
            tools=[{"k": "dotcards", "n": 2}, {"k": "tenframe", "count": 2}], point="2 can look many ways: dots, chicks, fingers. If we count 2, it shows 2.", say="“Is it 2 or not 2? How do you know?”",
            student="“There are 2 chicks.”", ell="Forced choice: “2 or not 2?”", tier2="Put a counter on each picture to count.",
            watch="Putting 3 strawberries in “2”. Response: “Count with me: 1, 2, 3. Is it 2?”"),
    ],
    "wedo": [
        _gd(intro="Which cards show 3?", steps=["Look at each card.", "Count: 1, 2, 3.", "Sort it: “3” or “not 3”."],
            tools=[{"k": "dotcards", "n": 3}, {"k": "tenframe", "count": 3}], point="3 can look many ways: pears, dots, fingers. Each one counts to 3.", say="“How do you know it is 3?”",
            student="“There are 3 pears.”", ell="Frame: “There are 3 ___.”", tier2="Count with a finger on each picture.",
            watch="Thinking only the dot card shows 3. Response: “Count the pears: 3. Count the dots: 3. Both are 3.”"),
        _gd(intro="Which cards show 1?", steps=["Look at each card.", "Is there just 1?", "Sort it: “1” or “not 1”."],
            tools=[{"k": "dotcards", "n": 1}, {"k": "tenframe", "count": 1}], point="1 is a number too: one thing on its own.", say="“Is it 1 or not 1? How do you know?”",
            student="“There is 1 strawberry.”", ell="For 1 we say “There is”.", tier2="Hold 1 real object.",
            watch="Saying “There are 1.” Response: “For 1, say: There is 1.”"),
        _gd(intro="Match each card to its number.", steps=["Count the card.", "Say the number.", "Draw a line to the number."],
            tools=[{"k": "numcards", "from": 1, "to": 3}], point="Match a set to its numeral: count the set, then find that number.", say="“Which number matches? How do you know?”",
            student="“There are 3 balls. I match it to 3.”", ell="Point to the numeral as you say it.", tier2="Lay numeral cards beside real sets.",
            watch="Matching by position, not count. Response: “Count the card first. Then find the number.”"),
    ],
    "youdo": [
        _gd(intro="Look at the cards. Which ones show 3?", steps=["Count each card.", "Is it 3?", "Circle the cards with 3."],
            tools=[{"k": "dotcards", "n": 3}], point="3 can look different: count each card to find the ones that show 3.", ell="Frame: “There are 3 ___.”", tier2="Put a counter on each picture.",
            tell="“Count every card. Some show 3.”", watch="Circling only one card. Response: “Count every card. Find another 3.”"),
        _gd(intro="Here are some fish. How many?", steps=["Touch and count the fish.", "Say the last number: 3.", "Circle 3."],
            tools=N(3), point="Count the fish: the last number you say is how many.", ell="Frame: “There are 3 fish.”", tier2="Count with a counter on each fish.",
            tell="“The last number you say is how many.”", watch="Circling 2. Response: “Touch each fish: 1, 2, 3. Each fish gets a number.”"),
        _gd(intro="Look at the hand. How many fingers?", steps=["Look at the fingers.", "Count: 1, 2.", "Circle 2."],
            tools=[{"k": "fingers", "n": 2}], point="★★ Fingers show a number too: count the fingers that are up.", ell="Frame: “There are 2 fingers.”",
            tier2="Copy the hand with your own fingers, then count.", tell="“Count the fingers that are up.”",
            watch="Counting the folded fingers too. Response: “Folded fingers are not showing. Count only the fingers that stand up.”"),
        _gd(intro="Match each picture to its number.", steps=["Count a picture.", "Find the number.", "Draw a line."],
            tools=[{"k": "numcards", "from": 1, "to": 3}], point="★★★ Count each set, then match it to its numeral.", ell="Say the number as you draw the line.",
            tier2="Match one picture at a time; cover the others.", tell="“Count first, then draw the line.”",
            watch="Matching straight down. Response: “Count it first. Which number is that?”", reveals="Matches sets to numerals. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Look at the cards. Which ones show 2?", steps=["Count each card.", "Circle the cards that show 2.", "Say: “There are 2 stars.”"],
            tools=[{"k": "dotcards", "n": 2}], point="Find 2 in different pictures by counting each one.", reveals="Circles the 2 stars and the 2 fingers. Note who counts each card.",
            ell="Frame: “There are 2 ___.”", tier2="Allow counters on the pictures.",
            watch="Circling the dot card with 3. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("star", "yellow", ["blue", "red"], 0), _E[0], w.more("strawberry", 3, 1, when="last month"), _E[1]])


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


_DC = lambda n: {"k": "dotcards", "n": n}
_OB = lambda kind, n: {"k": "objects", "items": [{"kind": kind, "n": n}]}
_add26(L, {
    "prereq": [
        _S(["Put 3 real balls in a line.", "Touch each ball and move it: 1, 2, 3.", "Say: “3.”"], ["Put a counter on each ball in the picture.", "Count the counters: 1, 2, 3."],
           "“One touch, one number. The last number tells how many.”", [_OB("ball", 3), {"k": "tenframe", "count": 3}]),
        _S(["Put 2 toy cars on the table.", "Put 1 finger by each car.", "Count your fingers: 1, 2."], ["Point to a car, lift a finger.", "Point to the next car, lift a finger."],
           "“1 finger for each car. 2 cars, 2 fingers.”", [_OB("car", 2), {"k": "fingers", "n": 2}]),
    ],
    "ido": [
        _S(["Take the 3 pencils out of the pot.", "Lay them in a line and count: 1, 2, 3.", "Sweep over all: “3 in all.”"], ["Put a counter on each pencil in the picture.", "Count the counters: 3."],
           "“We gave each pencil one number. The last number is 3, so there are 3.”", [{"k": "counters", "n": 3, "color": "red"}, {"k": "tenframe", "count": 3}]),
        _S(["Put a counter on each picture on a card.", "Count the counters. Is it 2?", "Put the card in the “2” hoop or the “not 2” hoop."], ["Show 2 dots, 2 chicks, 2 fingers side by side.", "Count each: 1, 2. All show 2."],
           "“They look different. We count 2 each time, so they all show 2.”", [_DC(2), {"k": "fingers", "n": 2}]),
    ],
    "wedo": [
        _S(["Put 3 real pears in a hoop.", "Put 3 counters next to them, 1 for each pear.", "Find cards with 3 too."], ["Show 3 pears, 3 dots, 3 fingers side by side.", "Count each: 1, 2, 3."],
           "“3 pears, 3 dots, 3 fingers. They all count to 3.”", [_DC(3), {"k": "fingers", "n": 3}]),
        _S(["Hold up 1 strawberry. Then 2 pears.", "Ask: “Is it 1 or not 1?”"], ["Show 1 dot, 1 finger, 1 strawberry.", "Each has just 1 thing."],
           "“There is 1. Just one thing on its own.”", [_DC(1), {"k": "fingers", "n": 1}]),
        _S(["Lay numeral cards 1, 2, 3 on the floor.", "Count the real balls, cat and fish toys.", "Put each set by its number."], ["Count the picture on a card.", "Point to that number. Draw a line."],
           "“Count first. The number we say is the number we match.”", [{"k": "numcards", "from": 1, "to": 3}, {"k": "objects", "items": [{"kind": "ball", "n": 3}, {"kind": "fish", "n": 2}]}]),
    ],
    "youdo": [
        _S(["Put a counter on each apple, then on each duck.", "Count: 1, 2, 3. Both are 3."], ["Point to each card.", "Count it. Circle it if you say 3 last."],
           "“Count every card. 3 can be apples or ducks.”", [_DC(3), _OB("apple", 3)]),
        _S(["Put a counter on each fish: 1, 2, 3.", "Find the number card 3."], ["Touch each fish as you count.", "Circle the number you said last."],
           "“The last number you say is how many: 3.”", [_OB("fish", 3), {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Copy the hand: lift 2 fingers.", "Touch each finger that is up: 1, 2."], ["Point to each finger that is up.", "Circle 2."],
           "“Count only the fingers that stand up.”", [{"k": "fingers", "n": 2}, {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Put real things by numeral cards: 1 banana, 3 cookies, 2 toy birds.", "Count each set, then put it by its number."], ["Cover all but one picture.", "Count it, then draw the line to its number."],
           "“Count it first. Then find that number.”", [{"k": "numcards", "from": 1, "to": 3}, {"k": "objects", "items": [{"kind": "star", "n": 3}, {"kind": "flower", "n": 2}]}]),
    ],
    "exit": [
        _S(["Put a counter on each picture on a card.", "Count. Is it 2?"], ["Point to each card and count.", "Circle the cards where you say 2 last."],
           "“2 stars, 2 fingers. Both show 2.”", [_DC(2), {"k": "fingers", "n": 2}]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the yellow star.", steps=["Look at the 3 stars.", "Find the yellow one.", "Circle it."],
          point="Color is one way things are different: only 1 star is yellow.", ell="Frame: “This star is yellow.” Point to something yellow in the room.",
          tier2="Hold up a real yellow crayon to match.", watch="Circling the red star. Response: “Is it yellow like the sun?”",
          tools=[{"k": "objects", "items": [{"kind": "star", "n": 1, "color": "yellow"}, {"kind": "star", "n": 1, "color": "blue"}, {"kind": "star", "n": 1, "color": "red"}]}],
          support=_S(["Put a yellow, a blue and a red cube on the table.", "Hold a yellow crayon next to each one.", "Pick the one that matches."], ["Point to each star.", "Say its color. Circle the yellow one."],
                     "“Same color as the sun: yellow.”", [{"k": "objects", "items": [{"kind": "star", "n": 1, "color": "yellow"}, {"kind": "star", "n": 1, "color": "blue"}, {"kind": "star", "n": 1, "color": "red"}]}])),
    _gd26(intro="In this box we find the big dog.", steps=["Look at the 2 dogs.", "Which one takes up more space?", "Circle the big dog."],
          point="Big means it takes up more space.", ell="Frame: “This dog is big.” Open arms wide for big.", tier2="Hold a big and a small real teddy.",
          watch="Circling the small dog. Response: “Show me big with your arms. Which dog is like that?”",
          tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "teddy", "n": 1, "size": "small"}]}],
          support=_S(["Put a big teddy and a small teddy side by side.", "Which one takes up more space?"], ["Point to each dog.", "Circle the one that is bigger."],
                     "“Big takes up more space.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "teddy", "n": 1, "size": "small"}]}])),
    _gd26(intro="In this box we find the set with more.", steps=["Look at the 2 sets.", "Match them: 1 to 1.", "Circle the set with some left over: more."],
          point="When we match 1 to 1, the set with some left over has more.", ell="Frame: “This set has more.”", tier2="Put real strawberries or counters on the two sets.",
          watch="Circling the set with 1. Response: “Match them. Which set has some left over?”",
          tools=[{"k": "compare", "a": 3, "b": 1}, {"k": "objects", "items": [{"kind": "flower", "n": 3, "color": "red"}, {"kind": "flower", "n": 1, "color": "red"}]}],
          support=_S(["Make 2 lines of counters: 3 and 1.", "Match them 1 to 1.", "The line with counters left over has more."], ["Draw a line from each strawberry in the small set to one in the big set.", "Point to the ones left over."],
                     "“Some are left over, so this set has more.”", [{"k": "compare", "a": 3, "b": 1}])),
    _gd26(intro="In this box we color the next bead.", steps=["Read the beads: red, blue, red, blue.", "Say what comes next.", "Color it red."],
          point="A pattern repeats the same part again and again: after blue comes red.", ell="Frame: “Next is red.”", tier2="Thread real red and blue beads.",
          watch="Coloring it blue. Response: “Read it with me: red, blue, red, blue ... ?”",
          tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 1}],
          support=_S(["Thread red, blue, red, blue beads.", "Say the colors. Add the next bead."], ["Point and say each bead color.", "Color the next one."],
                     "“Red, blue, red, blue ... red comes next.”", [{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 1}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Find 1, 2 and 3: countmat (planned: touch each one once, the last number is how many),
# dot cards / fingers / picture counters (2 can look many ways), flashdots (planned) and number cards to match.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
CM, DC, FG, NC = bt.CM, bt.DC, bt.FG, bt.NC
_sb(L, {
    "warm": [[o("warm", 0), bt.VE(["yellow"], ["yellow star", "blue star", "red star"])],
             [o("warm", 1), bt.OBS(("ball", 1, None, "small"), ("ball", 1))],
             [bt.ML(3, 1, "strawberry"), bt.CP(3, 1), o("warm", 2, 1)],
             [o("warm", 3), bt.AP("AB", 2, 1), bt.PM("AB", "objects", 2, 1)]],
    "prereq": [[CM(3, "ball", "line"), bt.OB("ball", 3), bt.TF5(3)], [bt.ML(2, 2, "car", "finger"), FG(2), bt.OB("car", 2)]],
    "ido": [[CM(3, "pencil", "line"), bt.CT(3), bt.TF5(3)], [DC(2), FG(2), bt.FD(2, "random")]],
    "wedo": [[DC(3), FG(3), bt.OB("apple", 3)], [DC(1), FG(1), bt.OB("apple", 1, "red")],
             [NC(1, 3), bt.OBS(("ball", 3), ("teddy", 1), ("fish", 2)), CM(3, "ball", "line")]],
    "youdo": [[DC(3), bt.OBS(("apple", 3), ("fish", 3, "yellow")), bt.FD(3, "random")], [CM(3, "fish", "line"), NC(1, 3), bt.TF5(3)],
              [FG(2), NC(1, 3), DC(2)], [NC(1, 3), bt.OBS(("leaf", 1, "yellow"), ("cube", 3, "brown"), ("fish", 2, "blue")), CM(3, "cookie", "line")]],
    "exit": [[DC(2), FG(2), bt.OB("star", 2)]],
})
_sst(L, {
    "warm": [(o("warm", 0), bt.VE(["yellow"], ["yellow star", "blue star", "red star"])), (o("warm", 1), o("warm", 1)),
             (bt.ML(3, 1, "counter"), bt.CP(3, 1)), (bt.PM("AB", "colors", 2, 1), o("warm", 3))],
    "prereq": [(bt.OB("ball", 3), CM(3, "ball", "line")), (bt.ML(2, 2, "car", "finger"), FG(2))],
    "ido": [(CM(3, "pencil", "line"), bt.TF5(3)), (bt.CT(2), DC(2))],
    "wedo": [(bt.CT(3), DC(3)), (bt.OB("apple", 1, "red"), DC(1)), (bt.OBS(("ball", 3), ("teddy", 1), ("fish", 2)), NC(1, 3))],
    "youdo": [(bt.CT(3), DC(3)), (CM(3, "fish", "line"), NC(1, 3)), (FG(2), NC(1, 3)), (bt.OBS(("leaf", 1, "yellow"), ("cube", 3, "brown"), ("fish", 2, "blue")), NC(1, 3))],
    "exit": [(bt.CT(2), DC(2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
from defs._pk_a import np_pic  # noqa: E402
_P = lambda *kv: {k: np_pic(v) for k, v in kv}     # the card pictures: the real number of objects (picture fixes, Dec)
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the yellow star.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the yellow star (on the left)', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 1, 'color': 'yellow'}, {'kind': 'star', 'n': 1, 'color': 'blue'}, {'kind': 'star', 'n': 1, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the big dog.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the dog on the right', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1}, {'kind': 'teddy', 'n': 1, 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the set with more.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the set on the left (3 strawberries)', tool={'k': 'matchline', 'a': 3, 'b': 1, 'kind_a': 'strawberry', 'kind_b': 'strawberry'}),
        dict(mode='build', prompt='Use cubes to show the next bead.', correct_when='Builds it: red', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 2, 'blanks': 1}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to and count the balls.', correct_when='Points to 3 (touches each ball once)', tool={'k': 'countmat', 'n': 3, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cars on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 (shows 2 fingers)', tool={'k': 'matchline', 'a': 2, 'b': 2, 'kind_a': 'car', 'kind_b': 'finger'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many pencils on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 pencils in all.”', tool={'k': 'countmat', 'n': 3, 'kind': 'pencil', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the cards that show 2.', correct_when='Points to the dot card (2), the 2 chicks and the hand with 2 fingers', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the cards that show 3.', correct_when='Points to the 3 pears, the dot card (3) and the hand with 3 fingers', tool={'k': 'dotcards', 'n': 3, 'layout': 'dot card'}),
        dict(mode='point', prompt='Point to the cards that show 1.', correct_when='Points to the strawberry, the hand with 1 finger and the dot card (1)', tool={'k': 'dotcards', 'n': 1, 'layout': 'dot card'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['3 balls', '3'], ['1 cat', '1'], ['2 fish', '2']], pics=_P(('3 balls', ROWS('ball', 3, 52)), ('1 cat', one('cat', 70)), ('2 fish', ROWS('fish', 2, 60))), correct_when='Moves or points each one to its match: 3 balls to 3; 1 cat to 1; 2 fish to 2', tool={'k': 'numcards', 'from': 1, 'to': 3}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cards that show 3.', correct_when='Points to the 3 apples and the 3 ducks', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'countmat', 'n': 3, 'kind': 'fish', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many fingers.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'fingers', 'n': 2}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['1 banana', '1'], ['3 cookies', '3'], ['2 birds', '2']], pics=_P(('1 banana', one('banana', 80)), ('3 cookies', ROWS('cookie', 3, 52)), ('2 birds', ROWS('bird', 2, 60))), correct_when='Moves or points each one to its match: 1 banana to 1; 3 cookies to 3; 2 birds to 2', tool={'k': 'numcards', 'from': 1, 'to': 3}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the cards that show 2.', correct_when='Points to the 2 stars and the hand with 2 fingers. “There are 2 stars.”', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
import svg as _svgm  # noqa: E402


def _counted(kind, n, k, s=80, gap=24):
    """n pictures in a line; the first k are already counted (their numbers under them, in blue, like touch_count)."""
    body = A._pics(kind, [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)], s)
    body += "".join(f'<text x="{6+s/2+i*(s+gap)}" y="{s+46}" {A._F} font-size="30" font-weight="700" fill="{A.BLU}" text-anchor="middle">{i+1}</text>'
                    for i in range(k))
    return _svgm._svg(12 + n * (s + gap) - gap, s + 56, body)


def _count_circle(kind, n):
    """a You Do ★ "Count the ___. Circle the number." problem with its note, support card, best tools and No writing way."""
    pl = {"car": "cars", "apple": "apples"}[kind]
    one_or = "is" if n == 1 else "are"
    prob = dict(stars=1, prompt=f"Count the {pl}. Circle the number.", svg=stack(line_of(kind, n, s=80, gap=24), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24), a=str(n))
    note = dict(intro=f"Here are some {pl}. How many?", steps=[f"Touch and count the {pl}.", f"Say the last number: {n}.", f"Circle {n}."],
                point=f"★ Count the {pl}: the last number you say is how many.", ell=f"Frame: “There {one_or} {n} {pl if n > 1 else kind}.”", tier2=f"Put a counter on each {kind}.",
                tell="“Touch each one. The last number you say is how many.”", watch=f"Circling a different number. Response: “Touch each {kind} with me. What did we say last?”",
                stuck="Reteach the prerequisite: say 1, 2, 3 in order. Chant it with fingers, then touch 3 real objects.", tools=N(n))
    sup = _S([f"Put a counter on each {kind}.", f"Count the counters: {', '.join(str(i + 1) for i in range(n))}.", f"Find the number card {n}."],
             [f"Touch each {kind} as you count.", "Circle the number you said last."], f"“The last number you say is how many: {n}.”",
             [_OB(kind, n), {"k": "numcards", "from": 1, "to": 3}])
    np = dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[1, 2, 3], answer=n,
              correct_when=f'Points to or taps {n}: {n}', tool={'k': 'countmat', 'n': n, 'kind': kind, 'layout': 'line'})
    return prob, note, sup, [CM(n, kind, "line"), NC(1, 3), bt.TF5(n)], (CM(n, kind, "line"), NC(1, 3)), np


# decision 7: a partly worked We Do 1 (the I Do 1 type, count how many): 2 ducks are counted, children count the last one and circle 3
add_problem(L, "wedo", dict(prompt="Count the ducks. Circle the number.",
                            svg=stack(_counted("duck", 3, 2), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24),
                            a="3. “There are 3 ducks in all.”",
                            notes="Partly worked: the first 2 ducks are counted (1, 2). Children touch the last duck, say 3 and circle 3."),
            dict(intro="In this problem we finish the last step.", point="2 ducks are counted: 1, 2. The last duck gets the next number, 3. The last number we say is how many.",
                 steps=["Read the numbers with me: 1, 2.", "Touch the last duck: 3.", "Children circle 3."],
                 say="“1, 2 are counted. Touch the last duck. What number? How many ducks?”", student="“There are 3 ducks in all.”",
                 ell="Frame: “There are ___ ducks.”", tier2="Put a counter on each duck. Count the counters.",
                 watch="Starting again at 1 on the last duck. Response: “We said 1, 2. What comes next?”",
                 stuck="Reteach the prerequisite: say 1, 2, 3 in order. Chant it with fingers, then touch 3 real objects.", tools=N(3)),
            _S(["Put 3 toy ducks in a line. Touch and count 2 with the class: 1, 2.", "Children touch the last duck: 3.", "Find the number card 3."],
               ["Point to the blue numbers 1, 2.", "Point to the last duck: 3. Circle 3."], "“1, 2 ... 3. The last number is how many: 3.”",
               [_OB("duck", 3), {"k": "numcards", "from": 1, "to": 3}]),
            best=[CM(3, "duck", "line"), NC(1, 3), bt.TF5(3)], tools=(CM(3, "duck", "line"), NC(1, 3)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[1, 2, 3], answer=3,
                          correct_when='Points to or taps 3: 3 ducks', tool={'k': 'countmat', 'n': 3, 'kind': 'duck', 'layout': 'line'}),
            at=0)
# decision 7: 3 ★ problems of one type in a row (count, then circle the number): the fish (3), new cars (2) and a new apple (1)
for _k, _n, _at in (("car", 2, 2), ("apple", 1, 3)):
    _pr, _no, _su, _be, _to, _np = _count_circle(_k, _n)
    add_problem(L, "youdo", _pr, _no, _su, best=_be, tools=_to, nopencil=_np, at=_at)
move(L, "youdo", 0, 3)              # "Circle the cards that show 3" follows the 3 ★ problems
set_stars(L["youdo"][3], 2)
_C = "Reteach the prerequisite: say 1, 2, 3 in order. Chant it with fingers, then touch 3 real objects."
_O = "Reteach the prerequisite: one touch, one number. Put 3 counters in a line and move each one as you count."
_D = "Reteach the prerequisite: 2 can look different. Put a counter on each picture, count the counters, then compare."
fill_teacher(L, {
    "prereq": [(None, _O), (None, None)],
    "ido": [(None, _O), (None, _D)],
    "wedo": [(None, None), (None, _D), (None, "Reteach the prerequisite: 1 is one thing on its own. Hold up 1 pencil, then 2. “Is it 1?”"),
             (None, "Reteach the prerequisite: count a set, then find the number. Count 2 counters, then point to the card 2.")],
    "youdo": [(None, _O), (None, None), (None, None), (None, _D), (None, "Reteach the prerequisite: fingers show a number. Lift 1 finger, then 2, and count them."),
              (None, "Reteach the prerequisite: count a set, then find the number. Match one card at a time.")],
    "exit": [("“Read it with me: circle the cards that show 2. Count each card.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count, then circle the number" problems
