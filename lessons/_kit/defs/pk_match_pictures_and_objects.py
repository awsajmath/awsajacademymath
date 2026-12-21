"""PK4 · Match pictures and objects (Block 1, W01).
Sources: WRM Reception Autumn Block 1 Step 2: the teaching slides (four picture cards: pine cone, pear, sheep, button;
"Match the object to the picture card. They are the same."; Saad and Jassim's matching game, shout "match"), the step page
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
    tools=["objects", "counters", "timer"],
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
        # picture fixes (4 Dec): a paper task to circle (it was oral: nothing to mark); the naming stays in the teacher note
        dict(q=f'Circle the pear.{V(choose(["apple", "pear", "banana"], s=110, write=False))}', a="the pear (middle). Then say: “I can see a pear.”", slide="Circle the pear."),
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
    "Check": """<h4>Prerequisite check</h4><ul><li>Find one the same: a spoon.</li><li>Circle the pear, then name it: “I can see a pear.”</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot match object to object, pair real objects (two spoons) before using cards.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>match</b> = goes with the one that is the same</li><li><b>picture</b> = a drawing or photo of a thing</li><li><b>same</b> = alike</li></ul>
<h4>Teacher words</h4><ul><li>“Which object matches the picture?”</li><li>“How do you know?”</li><li>“Why is the picture different from the object?”</li></ul>
<h4>Routine</h4><p>Name it, hold it next to each card, put it on its card, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the object: “I can see a pear.”</li><li>Hold it next to each card: “Same?”</li><li>Put it on its card and say the stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks a picture cannot match a real thing:</b> “The picture shows a pear. Same shape, same color.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the sheep and the acorn cards are checked and crossed out (not the same); children check the duck card and circle it. Then match the button, find the teddy's shadow, play snap with picture cards, then tidy-up with picture labels.</p>
<h4>Watch for</h4><ul><li><b>Shouts “match” for different cards:</b> “Look again. Are they the same?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Real objects and picture cards on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (circle the card that matches). Leave the mug, the lines and the snap cards (Extra Practice) until this is secure.</p>""",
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
    _gd(intro="Look. Which one is the pear?", steps=["Look at the 3 fruits.", "Circle the pear.", "Say: “I can see a pear.”"],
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
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "leaf", "n": 1, "color": "brown"}, {"kind": "apple", "n": 2, "color": "green"}, {"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "cube", "n": 1, "color": "red"}]}], point="Hold the pear on each card. The picture that shows the same thing is the match.", say="“Same? No. Same? Yes!”", student="“The pear matches the picture.”",
        ell="Point: “pear”, “pear”.", tier2="Use a real pear and 2 cards only.", watch="Choosing the acorn (also brown or round). Response: “Is it a pear? Look again.”"),
    _gd(intro="Here is a sheep. We find its picture card.", steps=["Say: “I can see a sheep.”", "Find the sheep card.", "Put the sheep on it.", "Say the stem."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "leaf", "n": 1, "color": "brown"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "cube", "n": 1, "color": "red"}]}], point="The picture shows the same thing, even when it is smaller: the same shape, the same color.", say="“How do you know the picture matches?”", student="“The sheep matches the picture.”",
        ell="Frame: “They are the same.”", tier2="Use a toy sheep on the card.", watch="Saying it does not match because the card is small. Response: “Same thing. Same shape.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Here is a button. Who can find its card?", steps=["Name it: “button”.", "Find the button card.", "Say why they match."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "leaf", "n": 1, "color": "brown"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "cube", "n": 2, "color": "red"}]}], point="Match and say why: the same color and the same shape as the real button.", say="“How do you know?”", student="“The button matches the picture. Same color, same shape.”",
        ell="Echo: “same color”, “same shape”.", tier2="Give a real button to place on the card.", watch="Pointing without words. Response: “Same color? Same shape?”"),
    _gd(intro="A shadow is a dark picture. It has the same shape.", steps=["Look at the teddy.", "Look at each shadow's shape.", "Find the teddy shape."],
        tools=[{"k": "objects", "label": "Picture counters: teddy, fish, cup", "items": [{"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "fish", "n": 1, "color": "orange"}, {"kind": "cup", "n": 1, "color": "blue"}]}], point="A shadow has no color, only shape. Look at the shape: ears, beak, handle.", say="“Same shape? How do you know?”", student="“The teddy matches the shadow.”",
        ell="Teach “shadow” with a lamp and a real teddy.", tier2="Trace the shadow's edge with a finger.", watch="Choosing the duck shadow. Response: “Trace it. Does it have ears?”"),
    _gd(intro="We play snap. Are the cards the same?", steps=["Turn over 2 cards.", "Look: same or different?", "If the same, shout “match!”"],
        tools=[{"k": "timer"}, {"k": "objects", "label": "Picture counters: 2 leaf cards", "items": [{"kind": "leaf", "n": 2, "color": "green"}]}], point="Two cards match when they show the same thing.", say="“Are they the same? What is the same?”", student="“Match! They are the same.”",
        ell="Shout the word together: “match!”", tier2="Play with only 3 kinds of cards.", watch="Shouting “match” for any 2 cards. Response: “Look again. Same?”"),
    _gd(intro="It is tidy-up time. Where does the pencil go?", steps=["Look at the pencil.", "Look at each label.", "Find the pencil picture.", "Put the pencil in that box."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "spoon", "n": 2, "color": "green"}, {"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "ball", "n": 1, "color": "blue"}]}], point="The picture on the label shows what is in the box. Match the object to the picture.", say="“Where does this belong?”", student="“The pencil goes here. It matches the picture.”",
        ell="Frame: “It goes here.”", tier2="Use the real class boxes and labels.", watch="Putting it in the nearest box. Response: “Look at the picture. Same?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Here is a mug. Find its picture card.", steps=["Look at the mug.", "Look at each card.", "Circle the mug card."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "cup", "n": 2, "color": "blue"}, {"kind": "spoon", "n": 1, "color": "green"}, {"kind": "cube", "n": 1, "color": "yellow"}]}], point="★ The card that matches shows the same thing as the mug.", ell="Frame: “The mug matches the picture.”", tier2="Give a real mug and 2 cards.",
        tell="“Find the card that is the same.”", watch="Circling the key. Response: “Is it a mug? Look again.”"),
    _gd(intro="Match each one to its shadow.", steps=["Touch the teddy.", "Find the teddy shape.", "Draw a line, dot to dot.", "Do the duck, then the mug."],
        tools=[{"k": "objects", "label": "Picture counters: match the pairs", "items": [{"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "fish", "n": 2, "color": "orange"}, {"kind": "cup", "n": 2, "color": "blue"}]}], point="★ A shadow shows only the shape. Find the same shape: ears, beak, handle.", ell="Say each name, then “shadow”.", tier2="Do the first line together.",
        tell="“Look at the shape. Ears? Beak? Handle?”", watch="Lines straight across. Response: “Same shape? Find the teddy.”"),
    _gd(intro="Match each object to its picture card.", steps=["Touch the apple.", "Find the apple card.", "Draw a line.", "Do the car, then the fish."],
        tools=[{"k": "objects", "label": "Picture counters: match the pairs", "items": [{"kind": "apple", "n": 2, "color": "red"}, {"kind": "car", "n": 2, "color": "red"}, {"kind": "fish", "n": 2, "color": "orange"}]}], point="★★ Each object has one card that shows the same thing. One line for each pair.", ell="Frame: “The ___ matches the picture.”", tier2="Cover 2 rows; do one at a time.",
        tell="“One line for each object.”", watch="Two lines to one card. Response: “Each card has one match.”"),
    _gd(intro="Snap! 2 cards are the same.", steps=["Look at each card.", "Find 2 that are the same.", "Circle both."],
        tools=[{"k": "objects", "label": "Picture counters: car, ball, teddy, ball", "items": [{"kind": "car", "n": 1, "color": "red"}, {"kind": "ball", "n": 2, "color": "blue"}, {"kind": "teddy", "n": 1, "color": "brown"}]}], point="★★★ Find 2 cards that show the same thing. That is a matching pair.", ell="Frame: “The ball matches the ball.”", tier2="Cover the car and cat first.",
        tell="“Find 2 cards that are the same. Circle both.”", watch="Circling only one ball. Response: “Snap needs 2 cards. Find the other one.”",
        reveals="Matches picture to picture. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Here is a ball. Find its picture card.", steps=["Name it: “ball”.", "Find the ball card.", "Say: “The ball matches the picture.”"],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "fish", "n": 1, "color": "orange"}, {"kind": "ball", "n": 2, "color": "blue"}]}], point="Match object to picture and say the stem.", reveals="Finds the ball card and says the stem. Note who needs the real ball.",
        ell="Frame: “The ___ matches the picture.”", tier2="Allow the child to hold a real ball next to each card.",
        watch="Pointing to the duck (also yellow). Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[1], w.fingers(2), w.big("ball", word="small", when="earlier grade"), _E[0]])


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


_O = lambda label, *it: {"k": "objects", "label": label, "items": [dict(zip(("kind", "n", "color"), x)) for x in it]}
_M = lambda *it: _O("Picture counters: find the match", *it)
_add26(L, {
    "prereq": [
        _S(["Put a real mug, spoon and key on the table.", "Hold a second spoon next to each one."], ["Look at the spoon on the left.", "Point to the same one. Circle it."],
           "“The spoon matches the spoon.”", [_M(("cup", 1, "blue"), ("spoon", 2, "green"), ("cube", 1, "yellow"))]),
        _S(["Show a real pear.", "Children touch it and say “pear”."], ["Point to the picture.", "Say: “I can see a pear.”"],
           "“I can see a pear.”", [_O("Picture counters: name it", ("apple", 1, "green"))]),
    ],
    "ido": [
        _S(["Hold a real pear.", "Put it on each picture card: same?", "Stop at the pear card."], ["Touch each card: same as the pear?", "Point to the pear card."],
           "“Same? No. Same? Yes! The pear matches the picture.”", [_M(("leaf", 1, "brown"), ("apple", 2, "green"), ("teddy", 1, "brown"), ("cube", 1, "red"))]),
        _S(["Hold a toy sheep.", "Put it on each picture card.", "Stop at the sheep card."], ["Touch each card: same as the sheep?", "Point to the sheep card."],
           "“The sheep matches the picture. The picture is smaller, but the same.”", [_M(("leaf", 1, "brown"), ("apple", 1, "green"), ("teddy", 2, "brown"), ("cube", 1, "red"))]),
    ],
    "wedo": [
        _S(["Hold a real button.", "Put it on each picture card."], ["Touch each card: same color, same shape?", "Point to the button card."],
           "“Same color, same shape. The button matches the picture.”", [_M(("leaf", 1, "brown"), ("apple", 1, "green"), ("teddy", 1, "brown"), ("cube", 2, "red"))]),
        _S(["Shine a flashlight on a teddy. Look at its shadow.", "Hold the teddy next to each shadow card."], ["Trace the outline of each shadow.", "Find the ears: it is the teddy."],
           "“Same shape. The teddy matches the shadow.”", [_O("Picture counters: teddy, fish, cup", ("teddy", 2, "brown"), ("fish", 1, "orange"), ("cup", 1, "blue"))]),
        _S(["Play Snap with real picture cards.", "Put 2 cards side by side: same?"], ["Point to each card and say what it shows.", "Same thing? Say “match!”"],
           "“Leaf and leaf. Match!”", [_O("Picture counters: 2 leaf cards", ("leaf", 2, "green"))]),
        _S(["Put labels with pictures on 3 boxes.", "Hold the pencil next to each label.", "Put it in the box with the pencil picture."], ["Point to each label picture.", "Point to the one that shows a pencil."],
           "“The pencil goes here. It matches the picture.”", [_M(("spoon", 2, "green"), ("cube", 1, "yellow"), ("ball", 1, "blue"))]),
    ],
    "youdo": [
        _S(["Hold a real mug.", "Put it on each card: same?"], ["Look at the mug on top.", "Circle the card that shows a mug."],
           "“The mug matches the picture.”", [_M(("cup", 2, "blue"), ("spoon", 1, "green"), ("cube", 1, "yellow"))]),
        _S(["Hold a teddy, a toy duck and a mug.", "Put each one on its shadow."], ["Trace each shadow outline.", "Find its ears, beak or handle. Draw the line."],
           "“The handle shows it is the mug.”", [_O("Picture counters: match the pairs", ("teddy", 2, "brown"), ("fish", 2, "orange"), ("cup", 2, "blue"))]),
        _S(["Put a real apple, toy car and toy fish in a line.", "Put each one on its card."], ["Point to the apple on the left.", "Find the apple card. Draw a line."],
           "“The apple matches the apple card.”", [_O("Picture counters: match the pairs", ("apple", 2, "red"), ("car", 2, "red"), ("fish", 2, "orange"))]),
        _S(["Lay 4 real picture cards: car, ball, cat, ball.", "Pick up each card. Find one the same."], ["Say what each card shows.", "Circle the 2 that show the same thing."],
           "“Ball and ball. They match.”", [_O("Picture counters: car, ball, teddy, ball", ("car", 1, "red"), ("ball", 2, "blue"), ("teddy", 1, "brown"))]),
    ],
    "exit": [
        _S(["Hold a real ball.", "Put it on each card: same?"], ["Touch each card: same as the ball?", "Point to the ball card. Say the stem."],
           "“The ball matches the picture.”", [_M(("teddy", 1, "brown"), ("fish", 1, "orange"), ("ball", 2, "blue"))]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the yellow duck.", steps=["Look at the 3 ducks.", "Find the yellow one.", "Circle it."],
          point="We find the duck by its color: yellow.", ell="Frame: “This duck is yellow.”", tier2="Hold a yellow crayon next to each duck.",
          watch="Circling the red duck. Response: “Is it the same color as my crayon? Yellow?”",
          tools=[{"k": "objects", "label": "Picture counters: red, blue, yellow", "items": [{"kind": "fish", "n": 1, "color": "red"}, {"kind": "fish", "n": 1, "color": "blue"}, {"kind": "fish", "n": 1, "color": "yellow"}]}],
          support=_S(["Put a red, a blue and a yellow cube on the table.", "Hold a yellow crayon next to each one.", "Pick the one that matches."], ["Point to each duck and say its color.", "Circle the yellow one."],
                     "“This duck is yellow.”", [{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}]}])),
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1, 2.", "Say: “2.”"],
          point="Touch each finger once. The last number we say is how many.", ell="Frame: “There are 2 fingers.”", tier2="Show the same fingers on your hand.",
          watch="Counting a finger twice. Response: “One touch, one number.”",
          tools=[{"k": "fingers", "n": 2}],
          support=_S(["Hold up 2 fingers like the picture.", "Touch each finger and count: 1, 2."], ["Point to each finger in the picture.", "Say the last number."],
                     "“1, 2. There are 2 fingers.”", [{"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the small ball.", steps=["Look at the 2 balls.", "Which one takes up less space?", "Circle the small ball."],
          point="Small means it takes up less space.", ell="Frame: “This ball is small.”", tier2="Hold a big and a small real ball.",
          watch="Circling the big ball. Response: “Show me small with your hands. Which one?”",
          tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}],
          support=_S(["Hold a big ball and a small ball.", "Which one fits in your hand?"], ["Point to each ball.", "Circle the smaller one."],
                     "“This ball is small.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}])),
    _gd26(intro="In this box we find the match for the ball.", steps=["Look at the ball on top.", "Look at the 3 below.", "Circle the ball."],
          point="The match is the one that is the same: the same shape and color.", ell="Frame: “The ball matches the ball.”", tier2="Hold a real ball next to each picture.",
          watch="Circling the car. Response: “Is it the same as the ball? Same shape?”",
          tools=[{"k": "objects", "items": [{"kind": "ball", "n": 2, "color": "blue"}, {"kind": "car", "n": 1, "color": "red"}, {"kind": "teddy", "n": 1}]}],
          support=_S(["Hold a real ball.", "Hold it next to a car, a ball and a cat toy.", "Pick the one that is the same."], ["Point to the ball on top.", "Circle the same one below."],
                     "“Same? No. Same? Yes! The ball matches the ball.”", [{"k": "objects", "items": [{"kind": "ball", "n": 2, "color": "blue"}, {"kind": "car", "n": 1, "color": "red"}, {"kind": "teddy", "n": 1}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Match pictures and objects: picture counters of this problem (built), and matchline
# (planned: draw a line from each object to its picture card or shadow, kind_b = the card or shadow).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
MC = lambda kind, n=1, b="card": bt.ML(n, n, kind, kind + " " + b)
_sb(L, {
    "warm": [[o("warm", 0), bt.VE(["yellow"], ["red duck", "blue duck", "yellow duck"])], [bt.FG(2), bt.DC(2), bt.CM(2, "counter", "line")],
             [o("warm", 2), bt.OBS(("teddy", 1), ("teddy", 1, None, "small"))], [o("warm", 3), bt.ML(1, 1, "ball")]],
    "prereq": [[c("prereq", 0), bt.ML(1, 1, "spoon")], [c("prereq", 1), MC("pear")]],
    "ido": [[MC("pear"), o("ido", 0)], [MC("sheep"), o("ido", 1)]],
    "wedo": [[MC("button"), o("wedo", 0)], [MC("teddy", b="shadow"), o("wedo", 1)], [o("wedo", 2, 1), bt.ML(1, 1, "leaf card"), o("wedo", 2, 0)],
             [MC("pencil", b="box"), o("wedo", 3)]],
    "youdo": [[MC("mug"), o("youdo", 0)], [bt.ML(3, 3, "toy", "shadow"), o("youdo", 1)], [bt.ML(3, 3, "object", "card"), o("youdo", 2)],
              [o("youdo", 3), bt.ML(1, 1, "ball card")]],
    "exit": [[MC("ball"), o("exit", 0)]],
})
_sst(L, {
    "warm": [(o("warm", 0), o("warm", 0)), (bt.FG(2), bt.DC(2)), (o("warm", 2), o("warm", 2)), (o("warm", 3), bt.ML(1, 1, "ball"))],
    "prereq": [(c("prereq", 0), bt.ML(1, 1, "spoon")), (c("prereq", 1), c("prereq", 1))],
    "ido": [(o("ido", 0), MC("pear")), (o("ido", 1), MC("sheep"))],
    "wedo": [(o("wedo", 0), MC("button")), (o("wedo", 1), MC("teddy", b="shadow")), (o("wedo", 2, 1), bt.ML(1, 1, "leaf card")), (o("wedo", 3), MC("pencil", b="box"))],
    "youdo": [(o("youdo", 0), MC("mug")), (o("youdo", 1), bt.ML(3, 3, "toy", "shadow")), (o("youdo", 2), bt.ML(3, 3, "object", "card")), (o("youdo", 3), bt.ML(1, 1, "ball card"))],
    "exit": [(o("exit", 0), MC("ball"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the yellow duck.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the yellow duck (right)', tool={'k': 'objects', 'label': 'Picture counters: red, blue, yellow', 'items': [{'kind': 'fish', 'n': 1, 'color': 'red'}, {'kind': 'fish', 'n': 1, 'color': 'blue'}, {'kind': 'fish', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 2}),
        dict(mode='point', prompt='Point to the small ball.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the small ball (on the right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1}, {'kind': 'ball', 'n': 1, 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the match.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the ball (middle)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 2, 'color': 'blue'}, {'kind': 'car', 'n': 1, 'color': 'red'}, {'kind': 'teddy', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the spoon (middle)', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'cup', 'n': 1, 'color': 'blue'}, {'kind': 'spoon', 'n': 2, 'color': 'green'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the pear.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the pear (middle), then says: “I can see a pear.”', tool={'k': 'objects', 'label': 'Picture counters: name it', 'items': [{'kind': 'apple', 'n': 1, 'color': 'green'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to show your answer.', answer=2, at=2, correct_when='Points to the pear card (second). “The pear matches the picture.”', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'pear', 'kind_b': 'pear card'}),
        dict(mode='point', prompt='Point to show your answer.', answer=3, at=3, correct_when='Points to the sheep card (third)', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'sheep', 'kind_b': 'sheep card'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to show your answer.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the button card (last)', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'button', 'kind_b': 'button card'}),
        dict(mode='point', prompt='Point to the shadow of the teddy.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the teddy shadow (middle)', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'teddy', 'kind_b': 'teddy shadow'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do the cards match?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes, both cards show a leaf. Shout “match!”', tool={'k': 'objects', 'label': 'Picture counters: 2 leaf cards', 'items': [{'kind': 'leaf', 'n': 2, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to show your answer.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the box with the pencil picture (middle)', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'pencil', 'kind_b': 'pencil box'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the card that matches.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the mug card (middle)', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'mug', 'kind_b': 'mug card'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['teddy', 'teddy shadow'], ['duck', 'duck shadow'], ['mug', 'mug shadow']], correct_when='Moves or points each one to its match: teddy to teddy shadow; duck to duck shadow; mug to mug shadow', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'toy', 'kind_b': 'shadow'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['apple', 'apple card'], ['car', 'car card'], ['fish', 'fish card']], correct_when='Moves or points each one to its match: apple to apple card; car to car card; fish to fish card', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'object', 'kind_b': 'card'}),
        dict(mode='point', prompt='Point to the 2 cards that match.', answer=2, at=2, correct_when='Points to the 2 ball cards (second and fourth)', tool={'k': 'objects', 'label': 'Picture counters: car, ball, teddy, ball', 'items': [{'kind': 'car', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 2, 'color': 'blue'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the card that matches.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the ball card (last). “The ball matches the picture.”', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'ball', 'kind_b': 'ball card'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs._w07_k import _size  # noqa: E402


def _crossed_one(kind, s):
    """one picture with a red cross over it: checked, not the same."""
    t = one(kind, s)
    w, h = _size(t)
    x = (f'<line x1="{w*0.1}" y1="{h*0.1}" x2="{w*0.9}" y2="{h*0.9}" stroke="#d33" stroke-width="7" stroke-linecap="round"/>'
         f'<line x1="{w*0.9}" y1="{h*0.1}" x2="{w*0.1}" y2="{h*0.9}" stroke="#d33" stroke-width="7" stroke-linecap="round"/>')
    return t[:t.rfind("</svg>")] + x + "</svg>"


def _obj_cards_part(kind, kinds, k, ts=120):
    """the lesson's obj_cards picture (the object on its yellow mat, the picture cards below), the first k cards already checked and crossed out."""
    return stack(target(kind, ts), side(*[card(_crossed_one(kd, 76) if i < k else one(kd, 76), size=104) for i, kd in enumerate(kinds)], gap=22), gap=26)


# decision 7: a partly worked We Do 1 (the I Do type, match the object to its picture card): 2 cards are checked and crossed out; children check the duck card
add_problem(L, "wedo", dict(prompt="Match the duck to its picture card.", svg=_obj_cards_part("duck", ["sheep", "acorn", "duck", "pear"], 2),
                            a="the duck card (third). “The duck matches the picture.”",
                            notes="Partly worked: the sheep and the acorn cards are checked. They are crossed out: not the same. Children check the duck card: the same. They circle it."),
            dict(intro="In this problem we finish the last step.", point="The sheep and the acorn cards are crossed out: not the same as the duck. The next card shows a duck: it matches the toy duck.",
                 steps=["Hold the duck by the sheep card: “Same? No.” It is crossed out.", "By the acorn card: “Same? No.” It is crossed out.", "By the duck card: “Same? Yes!” Children circle it."],
                 say="“Sheep: no. Acorn: no. Check the next card. Same?”", student="“The duck matches the picture. They are the same.”",
                 ell="Frame: “The ___ matches the picture.”", tier2="A real toy duck and 4 picture cards on the table.",
                 watch="Circling the pear (keeps going past the match). Response: “Stop and check: is it a duck?”",
                 stuck="Reteach the prerequisite: match 2 real objects first. Put a spoon next to a spoon: “Same.”",
                 tools=[MC("duck")]),
            _S(["Put a toy duck on the mat and 4 picture cards in a line.", "Hold the duck by the sheep card, then the acorn card: no.", "Children hold it by the duck card: yes."],
               ["Point to the crossed-out cards.", "Point to the duck card. Circle it."], "“Same? No. Same? No. Same? Yes! The duck matches the picture.”", [MC("duck")]),
            best=[MC("duck"), bt.ML(1, 4, "duck", "card")], tools=(MC("duck"), bt.ML(1, 4, "duck", "card")),
            nopencil=dict(mode='point', prompt='Point to the card that matches.', answer=3, at=3, correct_when='Points to the duck card (third). “The duck matches the picture.”',
                          tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': 'duck', 'kind_b': 'duck card'}),
            at=0)


def _card_match(kind, kinds, where, at):
    """a You Do ★ "Circle the match." (the object on top, 3 picture cards) with its note, support card, best tools and No writing way."""
    pos = ["left", "middle", "right"][kinds.index(kind)]
    add_problem(L, "youdo", dict(stars=1, prompt="Circle the match.", svg=stack(target(kind, 100), cards(kinds), gap=26), a=f"the {kind} card ({where})"),
                dict(intro=f"Here is a {kind}. Find its picture card.", steps=[f"Look at the {kind} on the mat.", "Check each card: same?", f"Circle the {kind} card."],
                     point=f"★ The picture card that matches shows the same thing: a {kind}.", ell=f"Frame: “The {kind} matches the picture.”",
                     tier2=f"Hold a real {kind} or a toy by each card.", tell="“Find the card that is the same.”",
                     watch=f"Circling a different card. Response: “Is it a {kind}? Hold it next to the card.”",
                     stuck="Reteach the prerequisite: match 2 real objects first. Put a spoon next to a spoon: “Same.”", tools=[MC(kind)]),
                _S([f"Hold a real {kind} or a toy.", "Hold it next to each picture card.", "Which card is the same?"],
                   [f"Look at the {kind} on top.", "Point to the same card below. Circle it."], f"“The {kind} matches the picture.”", [MC(kind)]),
                best=[MC(kind), bt.ML(1, 3, kind, "card")], tools=(MC(kind), bt.ML(1, 3, kind, "card")),
                nopencil=dict(mode='point', prompt='Point to the card that matches.', choices=['left', 'middle', 'right'], answer=pos, at=pos,
                              correct_when=f'Points to the {kind} card ({where})', tool={'k': 'matchline', 'a': 1, 'b': 1, 'kind_a': kind, 'kind_b': kind + ' card'}),
                at=at)


# decision 7: 3 ★ problems of one type in a row (circle the card that matches): 3 new ones (an apple, a teddy, a key); the mug (★, taller on the sheet) follows
_card_match("apple", ["apple", "key", "duck"], "left", 0)
_card_match("teddy", ["book", "teddy", "car"], "middle", 1)
_card_match("key", ["fish", "ball", "key"], "right", 2)
set_stars(L["youdo"][4], 2)          # "Match each one to its shadow" follows as ★★
_RO = "Reteach the prerequisite: match 2 real objects first. Put a spoon next to a spoon: “Same.”"
_NM = "Reteach the prerequisite: name the objects. Hold up each one: “I can see a ___.”"
_SH = "Reteach the prerequisite: a shadow has the same shape. Hold a toy in front of a lamp and look at its shadow."
fill_teacher(L, {
    "prereq": [(None, None), (None, _NM)],
    "ido": [(None, _RO), (None, _RO)],
    "wedo": [(None, None), (None, _RO), (None, _SH), (None, "Reteach the prerequisite: same or different. Turn over 2 cards: “Same? Different?”"),
             (None, "Reteach the prerequisite: a picture shows a thing. Hold a real pencil by a pencil picture: “Same.”")],
    "youdo": [(None, None), (None, None), (None, None), (None, _RO), (None, _SH), (None, _RO),
              (None, "Reteach the prerequisite: same or different. Turn over 2 cards: “Same? Different?”")],
    "exit": [("“Find the card that matches. Say: The ball matches the picture.”", _RO)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the card that matches" problems
