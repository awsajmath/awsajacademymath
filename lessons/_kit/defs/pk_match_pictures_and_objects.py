"""PK4 · Match pictures and objects (Block 1, W01).
Sources: WRM Reception Autumn Block 1 Step 2: the teaching slides (four picture cards: pine cone, pear, sheep, button;
"Match the object to the picture card. They are the same."; Sam and Jack's matching game, shout "match"), the step page
(key questions, sentence stems, adult-led activities: snap with picture cards, a memory game, match classroom objects to
pictures, tidy-up time with picture labels; shadow matching in the notes) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (find_side, one, choose, frame, side, stack, card, row, match, target, shadow, _w, V, RED, BLU, YEL)


def cards(kinds, s=76, size=104, gap=22):
    """picture cards in a row (to circle one)."""
    return side(*[card(one(k, s), size=size) for k in kinds], gap=gap)


def obj_cards(kind, kinds, ts=120):
    """a real object (no card) on a yellow mat above a row of picture cards."""
    return _w(stack(target(kind, ts), cards(kinds), gap=26))


def shelf(labels, s=60):
    """tidy-up boxes, each with a picture label on the front."""
    out = []
    for k in labels:
        out.append(frame(stack(card(one(k, s), size=78), one("box", 110), gap=-30), pad=8, fill="#f3ead7"))
    return side(*out, gap=24)


L = dict(
    id="PK_Match_pictures_and_objects", warm_h=30, check_h=46,
    tools=["counters", "timer"],
    grade="PK4",
    title="Match pictures and objects",
    ican="I can match an object to its picture.",
    ccss="K.MD.B.3 (readiness)",
    wrm="WRM Reception · Autumn Block 1 · Step 2",
    warm_domains=["Matching", "Colors"],
    warm=[
        dict(low=dict(q=f'Circle the match.{V(stack(target("ball", 80), choose(["car", "ball", "cat"], s=66, write=False), gap=16))}', a="the ball (middle)", slide="Circle the match."),
             high=dict(q=f'Circle the match.{V(stack(target("ball", 80), choose(["car", "ball", "cat"], s=66, write=False), gap=16))}', a="the ball (middle)", slide="Circle the match.")),
        dict(low=dict(q=f'Circle the yellow duck.{V(choose(["duck", "duck", "duck"], s=72, col=[RED, BLU, YEL], write=False))}', a="the yellow duck (right)", slide="Circle the yellow duck."),
             high=dict(q=f'Circle the yellow duck.{V(choose(["duck", "duck", "duck"], s=72, col=[RED, BLU, YEL], write=False))}', a="the yellow duck (right)", slide="Circle the yellow duck.")),
    ],
    prereq=[
        dict(q=f'Circle the one that is the same.{V(find_side("spoon", ["mug", "spoon", "key"]))}', a="the spoon (middle)", slide="Circle the one that is the same."),
        dict(q=f'What is this? Say: “I can see a ___.”{V(one("pear", 150))}', a="“I can see a pear.”", slide="What is this? Say: “I can see a ___.”"),
    ],
    intro=dict(
        vocab=[("match", "goes with the one that is the same"), ("picture", "a drawing or photo of a thing"), ("same", "alike, looks the same")],
        svg=side(one("pear", 140), card(one("pear", 90), size=130), gap=60),
        rule="An object can match its picture.",
        stem="The ___ matches the picture.",
    ),
    ido=[
        dict(prompt="Match the pear to its picture card.", svg=obj_cards("pear", ["acorn", "pear", "sheep", "button"]),
             a="the pear card (second). “The pear matches the picture.”",
             notes="Hold up a real pear (or the picture on the mat). SAY: 'I can see a pear.' Hold it next to each card: 'Same? No. Same? Yes!' "
                   "Put the pear on the card. All say: 'The pear matches the picture. They are the same.'"),
        dict(prompt="Match the sheep to its picture card.", svg=obj_cards("sheep", ["acorn", "pear", "sheep", "button"]),
             a="the sheep card (third)",
             notes="Hold up a toy sheep. SAY: 'I can see a sheep.' Children point to the sheep card. Put the sheep on it. All say: 'The sheep matches the picture.'"),
    ],
    wedo=[
        dict(prompt="Match the button to its picture card.", svg=obj_cards("button", ["acorn", "pear", "sheep", "button"]),
             a="the button card (last)",
             notes="A child takes a real button and puts it on the matching card. ASK: 'How do you know?' (same color, same shape). All say the stem."),
        dict(prompt="Find the shadow of the teddy.", svg=_w(stack(target("teddy", 110), side(*[frame(shadow(k, 84), pad=8) for k in ("duck", "teddy", "mug")], gap=24), gap=26)),
             a="the teddy shadow (middle)",
             notes="SAY: 'A shadow is a dark picture. It has the same shape.' Hold a real teddy next to each shadow: 'Same shape?' A child points to the teddy shadow. "
                   "All say: 'The teddy matches the shadow.'"),
        dict(prompt="Snap! Do the cards match?", svg=side(one("child", 90), card(one("leaf", 80)), card(one("leaf", 80)), one("child", 90, "#2f6fd1"), gap=20),
             a="yes, both cards show a leaf. Shout “match!”",
             notes="Play snap with two children at the front. Each turns over a card. ASK: 'Are they the same?' If yes, the first to shout 'match!' and put a hand on the cards wins them. "
                   "Turn over a leaf and a sheep: 'Match? No. They are different.'"),
        dict(prompt="Tidy up: where does the pencil go?", svg=_w(stack(target("pencil", 90), shelf(["book", "pencil", "ball"]), gap=24)),
             a="the box with the pencil picture (middle)",
             notes="Show the classroom boxes with picture labels. Hold up a pencil. ASK: 'Where does this belong?' A child matches the pencil to the pencil label. "
                   "Repeat with a book and a ball. SAY: 'The picture tells us where it goes.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the card that matches.", svg=obj_cards("mug", ["key", "mug", "book"], ts=100),
             a="the mug card (middle)"),
        dict(stars=1, prompt="Match each one to its shadow. Draw a line.", svg=match([one("teddy", 70), one("duck", 70), one("mug", 70)], [shadow("mug", 70), shadow("teddy", 70), shadow("duck", 70)], gap=60),
             a="teddy to teddy shadow, duck to duck shadow, mug to mug shadow"),
        dict(stars=2, prompt="Match each object to its card. Draw a line.", svg=match([one("apple", 70), one("car", 70), one("fish", 70)], [card(one("fish", 56), size=80), card(one("apple", 56), size=80), card(one("car", 56), size=80)], gap=60),
             a="apple to the apple card, car to the car card, fish to the fish card"),
        dict(stars=3, prompt="Snap! Circle the 2 cards that match.", svg=_w(cards(["car", "ball", "cat", "ball"], s=72, size=100, gap=26)),
             a="the 2 ball cards (second and fourth)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the card that matches. Say: “The ball matches the picture.”", svg=obj_cards("ball", ["cat", "duck", "ball"], ts=110), work="",
             a="the ball card (last). “The ball matches the picture.”"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Matching", when="last week"), dict(L["warm"][1]["high"], strand="Colors", when="earlier grade")]
L["student_intro"] = "In this lesson we will match objects to their pictures."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 2 · Match pictures and objects"
L["guide_url"] = "https://drive.google.com/file/d/1s9VflEevLtbwzvXYvYPtD0gRgt-QfQSc/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An object can match its picture. Children put the object on its picture card and say: “The ___ matches the picture.”</p>
<div class="dnm"><b>Do not miss:</b> object to picture first, then picture to picture (snap), then shadows.</div>
<h4>Key model</h4><p>A real object on the mat above a row of picture cards: hold the object next to each card, “Same?”</p>
<h4>Avoid</h4><p>Counting and number words. Sorting into groups.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: match objects (last week) and colors (before school). Read each prompt aloud. Children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find one the same: a spoon.</li><li>Name a pear: “I can see a pear.”</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot match object to object, pair real objects (two spoons) before using cards.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>match</b> = goes with the one that is the same</li><li><b>picture</b> = a drawing or photo of a thing</li><li><b>same</b> = alike</li></ul>
<h4>Teacher words</h4><ul><li>“Which object matches the picture?”</li><li>“How do you know?”</li><li>“Why is the picture different from the object?”</li></ul>
<h4>Routine</h4><p>Name it, hold it next to each card, put it on its card, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the object: “I can see a pear.”</li><li>Hold it next to each card: “Same?”</li><li>Put it on its card and say the stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks a picture cannot match a real thing:</b> “The picture shows a pear. Same shape, same color.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Match the button, find the teddy's shadow, play snap with picture cards, then tidy-up with picture labels.</p>
<h4>Watch for</h4><ul><li><b>Shouts “match” for different cards:</b> “Look again. Are they the same?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Real objects and picture cards on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: match an object to its picture card. Leave the ★★ lines and the ★★★ snap cards until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Give the child a ball. The child finds the ball card and says: “The ball matches the picture.”</li><li>If time: show a car card and a cup. “Do these match?” (No. They are different.)</li></ul>
<h4>Show call</h4><p>Hold up a pencil and a pencil card. “Do they match? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ matches the picture.” “They are the same.” “They are different.”</p><h4>Support</h4><p>Real objects to place on the pictures before drawing lines.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 2 slides and adult-led ideas (snap, memory game, classroom objects and pictures, tidy-up labels). Materials: picture cards, matching real objects, a box of toys with picture labels, a teddy and a lamp for shadows.</p>""",
}
L["warm_guide"] = _gd(intro="We start with matching and colors.", point="Warm-up is review: matching from last week and colors.",
                      ell="Say “match” and the color word, children repeat, then point.", tier2="Give a real ball to hold next to each picture.",
                      watch="Circling the car (also a toy). Response: “Is it the same? Look again.”")
for p, g in zip(L["prereq"], [
    _gd(intro="Here is a spoon. Find one the same.", steps=["Look at the spoon in the yellow box.", "Circle the one that is the same."],
        point="Match object to object (last lesson): the same shape and the same color.", say="“Find one the same as this. How do you know?”", ell="Frame: “The spoon matches the spoon.”",
        tier2="Use 2 real spoons and a cup.", watch="Touching the key (also metal). Response: “Same shape? Look again.”",
        stuck="Gate: pair real objects (two spoons) before using cards."),
    _gd(intro="Look. What is this?", steps=["Look at the picture.", "Say: “I can see a pear.”"],
        point="Name the object first. The name helps us find its picture.", say="“What is this?”", ell="Frame: “I can see a ___.”", tier2="Show a real pear to touch.",
        watch="Calling it an apple. Response: “It is a pear. Say: pear.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will match objects to their pictures.", point="An object can match its picture.",
                       ell="Pre-teach 3 words: match (hands together), picture (hold up a card), same (point to both).",
                       student="“The ___ matches the picture.” Rehearse: choral, partner, on your own.",
                       tier2="Put the real object on top of its picture card so children see they are the same.",
                       watch="Matching by color only (a red ball to a red apple card). Response: “Same color. Same thing?”")
for p, g in zip(L["ido"], [
    _gd(intro="Here is a pear. We find its picture card.", steps=["Say: “I can see a pear.”", "Hold it next to each card: “Same?”", "Put it on the pear card.", "Say the stem."],
        tools=[{"k": "objects"}], point="Hold the pear on each card. The picture that shows the same thing is the match.", say="“Same? No. Same? Yes!”", student="“The pear matches the picture.”",
        ell="Point: “pear”, “pear”.", tier2="Use a real pear and 2 cards only.", watch="Choosing the acorn (also brown or round). Response: “Is it a pear? Look again.”"),
    _gd(intro="Here is a sheep. We find its picture card.", steps=["Say: “I can see a sheep.”", "Find the sheep card.", "Put the sheep on it.", "Say the stem."],
        tools=[{"k": "objects"}], point="The picture shows the same thing, even when it is smaller: the same shape, the same color.", say="“How do you know the picture matches?”", student="“The sheep matches the picture.”",
        ell="Frame: “They are the same.”", tier2="Use a toy sheep on the card.", watch="Saying it does not match because the card is small. Response: “Same thing. Same shape.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Here is a button. Who can find its card?", steps=["Name it: “button”.", "Find the button card.", "Say why they match."],
        tools=[{"k": "objects"}], point="Match and say why: the same color and the same shape as the real button.", say="“How do you know?”", student="“The button matches the picture. Same color, same shape.”",
        ell="Echo: “same color”, “same shape”.", tier2="Give a real button to place on the card.", watch="Pointing without words. Response: “Same color? Same shape?”"),
    _gd(intro="A shadow is a dark picture. It has the same shape.", steps=["Look at the teddy.", "Look at each shadow's shape.", "Find the teddy shape."],
        tools=[{"k": "objects"}], point="A shadow has no color, only shape. Look at the shape: ears, beak, handle.", say="“Same shape? How do you know?”", student="“The teddy matches the shadow.”",
        ell="Teach “shadow” with a lamp and a real teddy.", tier2="Trace the shadow's edge with a finger.", watch="Choosing the duck shadow. Response: “Trace it. Does it have ears?”"),
    _gd(intro="We play snap. Are the cards the same?", steps=["Turn over 2 cards.", "Look: same or different?", "If the same, shout “match!”"],
        tools=[{"k": "timer"}], point="Two cards match when they show the same thing.", say="“Are they the same? What is the same?”", student="“Match! They are the same.”",
        ell="Shout the word together: “match!”", tier2="Play with only 3 kinds of cards.", watch="Shouting “match” for any 2 cards. Response: “Look again. Same?”"),
    _gd(intro="It is tidy-up time. Where does the pencil go?", steps=["Look at the pencil.", "Look at each label.", "Find the pencil picture.", "Put the pencil in that box."],
        tools=[{"k": "objects"}], point="The picture on the label shows what is in the box. Match the object to the picture.", say="“Where does this belong?”", student="“The pencil goes here. It matches the picture.”",
        ell="Frame: “It goes here.”", tier2="Use the real class boxes and labels.", watch="Putting it in the nearest box. Response: “Look at the picture. Same?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Here is a mug. Find its picture card.", steps=["Look at the mug.", "Look at each card.", "Circle the mug card."],
        tools=[{"k": "objects"}], point="★ The card that matches shows the same thing as the mug.", ell="Frame: “The mug matches the picture.”", tier2="Give a real mug and 2 cards.",
        tell="“Find the card that is the same.”", watch="Circling the key. Response: “Is it a mug? Look again.”"),
    _gd(intro="Match each one to its shadow.", steps=["Touch the teddy.", "Find the teddy shape.", "Draw a line, dot to dot.", "Do the duck, then the mug."],
        tools=[{"k": "objects"}], point="★ A shadow shows only the shape. Find the same shape: ears, beak, handle.", ell="Say each name, then “shadow”.", tier2="Do the first line together.",
        tell="“Look at the shape. Ears? Beak? Handle?”", watch="Lines straight across. Response: “Same shape? Find the teddy.”"),
    _gd(intro="Match each object to its picture card.", steps=["Touch the apple.", "Find the apple card.", "Draw a line.", "Do the car, then the fish."],
        tools=[{"k": "objects"}], point="★★ Each object has one card that shows the same thing. One line for each pair.", ell="Frame: “The ___ matches the picture.”", tier2="Cover 2 rows; do one at a time.",
        tell="“One line for each object.”", watch="Two lines to one card. Response: “Each card has one match.”"),
    _gd(intro="Snap! 2 cards are the same.", steps=["Look at each card.", "Find 2 that are the same.", "Circle both."],
        tools=[{"k": "objects"}], point="★★★ Find 2 cards that show the same thing. That is a matching pair.", ell="Frame: “The ball matches the ball.”", tier2="Cover the car and cat first.",
        tell="“Find 2 cards that are the same. Circle both.”", watch="Circling only one ball. Response: “Snap needs 2 cards. Find the other one.”",
        reveals="Matches picture to picture. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Here is a ball. Find its picture card.", steps=["Name it: “ball”.", "Find the ball card.", "Say: “The ball matches the picture.”"],
        tools=[{"k": "objects"}], point="Match object to picture and say the stem.", reveals="Finds the ball card and says the stem. Note who needs the real ball.",
        ell="Frame: “The ___ matches the picture.”", tier2="Allow the child to hold a real ball next to each card.",
        watch="Pointing to the duck (also yellow). Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[1], w.fingers(2), w.big("ball", word="small", when="earlier grade"), _E[0]])
