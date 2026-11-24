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
        vocab=[("how many", "the number we count"), ("altogether", "all of them"), ("not", "a different number")],
        svg=side(C(dice(2, 90)), C(ROWS("chick", 2, 52)), C(H(2)), gap=24),
        rule="2 can look different. It is still 2.",
        stem="There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Count the pencils.", svg=A.pot(3, s=80),
             a="3. “There are 3 pencils altogether.”",
             notes="SAY: 'How many pencils?' Touch each pencil and count: 1, 2, 3. Sweep your hand over all of them: 'There are 3 pencils altogether.' "
                   "The last number we say is how many. Children count with you, then say the stem."),
        dict(prompt="Find the cards that show 2.", svg=side(C(dice(2, 90)), C(ROWS("strawberry", 3, 40)), C(ROWS("chick", 2, 52)), C(one("apple", 80)), C(H(2)), gap=18),
             a="the dice (2), the 2 chicks and the hand with 2 fingers",
             notes="Make 2 hoops on the floor: '2' and 'not 2'. Hold up each card. ASK: 'Is it 2?' Touch and count to check. "
                   "Put it in a hoop. SAY: 'There are 2 chicks.' 'There is 1 apple. It is not 2.'"),
    ],
    wedo=[
        dict(prompt="Find the cards that show 3.", svg=side(C(ROWS("pear", 3, 40)), C(dice(1, 90)), C(dice(3, 90)), C(ROWS("ball", 2, 50)), C(H(3)), gap=18),
             a="the 3 pears, the dice (3) and the hand with 3 fingers",
             notes="Children come up and sort each card into the '3' or 'not 3' hoop. The class checks: touch and count. "
                   "All say: 'There are 3 pears.' Ask: 'How do you know it is 3?'"),
        dict(prompt="Find the cards that show 1.", svg=side(C(one("strawberry", 80)), C(dice(2, 90)), C(H(1)), C(ROWS("pear", 2, 50)), C(dice(1, 90)), gap=18),
             a="the strawberry, the hand with 1 finger and the dice (1)",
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
    one_line="1, 2 and 3 can look many ways (dice dots, fingers, real objects, a picture) but the number is the same. Children say: “There are ___ altogether.”",
    dnm="touch each object once; the last number we say is how many.",
    model="Picture cards (objects, dice, fingers) sorted into 2 hoops on the floor: “2” and “not 2”.",
    avoid="Numbers past 3. Asking children to make their own set (next lessons).",
    rotate="size, patterns",
    check=["Touch and count 3 balls.", "Count 2 cars and show 2 fingers."],
    gate="if a child cannot say one, two, three in order, chant 1, 2, 3 with fingers and objects before the lesson.",
    words=["<b>how many</b> = the number we count", "<b>altogether</b> = all of them", "<b>not</b> = a different number"],
    tw=["“How many?”", "“Is it 2 or not 2?”", "“How do you know?”"],
    routine="See it, touch it, count it, say the last number, say the stem.",
    ido_route=["Count 3 pencils: the last number is how many.", "Sort cards into “2” and “not 2”."],
    ido_watch=["<b>Counts a pencil twice:</b> “One touch, one number.”"],
    wedo="Sort cards for 3 and for 1, then match cards to the numbers 1, 2, 3 and go on a number hunt.",
    wedo_watch=["<b>Thinks a new picture is a new number:</b> “3 pears, 3 dots. Both 3.”"],
    youdo="Read each prompt aloud. Counters on the tables to put on each picture. Check every child's first ★ problem.",
    skip="Protect: find the cards that show 3. Leave the matching (★★★) until counting 1 to 3 is secure.",
    exit_items=["Child circles all the cards that show 2.", "Child counts 3 objects: “There are 3 altogether.”"],
    showcall="Hold up a dice 2 and 2 chicks. “Are they the same number? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“There is 1 ___.” “There are 2 ___.” “There are ___ altogether.”",
    support="Put a counter on each picture as you count. Start with “Is it 2 or not 2?”",
    resources="WRM Reception Autumn Block 3 Step 1 slides and adult-led ideas (picture cards to match and sort, a number hunt, number cards). "
              "Get ready: picture cards for 1, 2 and 3, 2 hoops, numeral cards 1 to 3, dice, five frames and counters, a pencil pot.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find 1, 2 and 3 in many ways.",
                       point="2 can look different. It is still 2.",
                       ell="Pre-teach 3 words: how many (open hands), altogether (sweep over all), not (shake head).",
                       student="“There are ___ altogether.” Rehearse: choral, partner, on your own.",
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
        _gd(intro="Here is a pencil pot. How many pencils?", steps=["Touch each pencil: 1, 2, 3.", "Sweep over all of them.", "Say: “There are 3 pencils altogether.”"],
            tools=N(3), point="The last number we say is how many, because we gave each pencil one number.", say="“How many pencils altogether? How do you know?”", student="“There are 3 pencils altogether.”",
            ell="Sweep your hand: “altogether.”", tier2="Take the pencils out and count them into a line.",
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
            watch="Thinking only the dice shows 3. Response: “Count the pears: 3. Count the dots: 3. Both are 3.”"),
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
            watch="Circling the dice 3. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("star", "yellow", ["blue", "red"], 0), _E[0], w.more("strawberry", 3, 1, when="last month"), _E[1]])
