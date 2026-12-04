"""PK4 · Match objects (Block 1, W01).
Sources: WRM Reception Autumn Block 1 (Match, sort and compare) Step 1: the teaching slides (name each object: button, cow,
pencil, frog with "I can see a ___."; a target object above a line-up of four, "The ___ matches the ___. They are the same.";
a feely bag of classroom objects and a second set lined up), the step page (key questions, sentence stems, adult-led
activities: feely bag, painted creature pebbles, mixed-up objects to match, matching towers) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, caption, row, match, find_row, target, towers, drawbox, _w, V,
                         RED, BLU, YEL, GRN)
from defs._pk_a import feely, samediff

L = dict(
    id="PK_Match_objects", warm_h=30, check_h=46,
    tools=["objects", "counters", "shapes2d", "timer"],
    grade="PK4",
    title="Match objects",
    ican="I can find a match.",
    ccss="K.MD.B.3 (readiness)",
    wrm="WRM Reception · Autumn Block 1 · Step 1",
    warm_domains=["Colors", "Shapes"],
    warm=[
        dict(low=dict(q=f'Circle the red ball.{V(choose(["ball", "ball", "ball"], s=72, col=[BLU, RED, YEL], write=False))}', a="the red ball (middle)", slide="Circle the red ball."),
             high=dict(q=f'Circle the red ball.{V(choose(["ball", "ball", "ball"], s=72, col=[BLU, RED, YEL], write=False))}', a="the red ball (middle)", slide="Circle the red ball.")),
        dict(low=dict(q=f'Circle the circle.{V(choose(["triangle", "circle", "tile"], s=72, write=False))}', a="the circle (middle)", slide="Circle the circle."),
             high=dict(q=f'Circle the circle.{V(choose(["triangle", "tile", "circle"], s=72, write=False))}', a="the circle (right)", slide="Circle the circle.")),
    ],
    prereq=[
        # picture fixes (4 Dec): paper tasks to circle (they were oral: nothing to mark). The saying stays in the teacher note.
        dict(q=f'Circle the cow.{V(choose(["sheep", "cow", "duck"], s=110, write=False))}', a="the cow (middle). Then say: “I can see a cow.”", slide="Circle the cow."),
        dict(q=f'Same or different? Circle.{V(stack(side(one("button", 100), one("button", 100), gap=60), samediff(), gap=30))}', a="same", slide="Same or different? Circle."),
    ],
    intro=dict(
        vocab=[("match", "goes with the one that is the same"), ("same", "alike, looks the same"), ("different", "not alike")],
        svg=side(frame(side(one("frog", 90), one("frog", 90), gap=24), pad=12, fill="#e6f4e1"), frame(side(one("frog", 90), one("car", 90), gap=24), pad=12, fill="#fde2e2"), gap=50),
        rule="Two things match when they are the same.",
        stem="The ___ matches the ___.",
    ),
    ido=[
        dict(prompt="Find the match for the cow.", svg=find_row("cow", ["button", "cow", "pencil", "frog"], s=90, ts=120),
             a="the cow. “The cow matches the cow. They are the same.”",
             notes="SAY: 'I can see a cow.' Touch each object in the row: 'Same? No. Same? Yes!' "
                   "Put the two cows side by side. All say: 'The cow matches the cow. They are the same.'"),
        dict(prompt="Find the match for the frog.", svg=find_row("frog", ["button", "cow", "pencil", "frog"], s=90, ts=120),
             a="the frog. “The frog matches the frog.”",
             notes="SAY: 'I can see a frog.' Hold the frog next to each object: 'Same?' Stop at the frog. "
                   "All say: 'The frog matches the frog. They are the same.'"),
    ],
    wedo=[
        dict(prompt="Find the match for the button.", svg=find_row("button", ["button", "cow", "pencil", "frog"], s=90, ts=120),
             a="the button (first). “The button matches the button.”",
             notes="ASK: 'What is this?' (a button) A child comes and touches the match. All say the stem: 'The button matches the button.'"),
        dict(prompt="Find the match for the pencil.", svg=find_row("pencil", ["button", "cow", "pencil", "frog"], s=90, ts=120),
             a="the pencil (third). “The pencil matches the pencil.”",
             notes="ASK: 'Can you find a match?' A child touches the pencil. ASK: 'Why do they match?' (same color, same shape). All say the stem."),
        dict(prompt="Feely bag: take out one thing. Find the match.", svg=side(feely(190), row(["fork", "car", "book", "duck"], s=80, gap=24), gap=50),
             a="each object is matched to the same object in the line",
             notes="Put classroom objects in a feely bag. Line up a second set where all can see. A child takes out one object and names it: 'I can see a ___.' "
                   "The child finds the match in the line. All say: 'The ___ matches the ___.'"),
        dict(prompt="Find the one that does not match.", svg=row([("car", RED), ("car", RED), ("car", BLU), ("car", RED)], s=96, gap=30),
             a="the blue car (third). “It is different. It is blue.”",
             notes="ASK: 'Which car does not match?' A child points to the blue car. SAY: 'It is different. It is a different color.' "
                   "All say: 'The blue car does not match.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the match.", svg=find_row("duck", ["fish", "duck", "flower"], s=90, ts=100),
             a="the duck (middle)"),
        dict(stars=1, prompt="Match. Draw a line.", svg=match([one("ball", 70), one("cat", 70), one("apple", 70)], [one("apple", 70), one("ball", 70), one("cat", 70)], gap=60),
             a="ball to ball, cat to cat, apple to apple"),
        dict(stars=2, prompt="Circle the match.", svg=find_row("apple", ["apple", "apple", "ball"], s=90, ts=100, tcol=RED, cols=["#9ccc4a", RED, RED]),
             a="the red apple (middle); the green apple is a different color"),
        dict(stars=3, prompt="Circle the one that does not match.", svg=_w(row([("star", YEL), ("star", YEL), ("star", YEL), ("star", BLU)], s=92, gap=34)),
             a="the blue star (last)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the match. Say: “The ___ matches the ___.”", svg=find_row("pencil", ["teddy", "pencil", "ball"], s=96, ts=110), work="",
             a="the pencil (middle). “The pencil matches the pencil.”"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Colors", when="earlier grade"), dict(L["warm"][1]["high"], strand="Shapes", when="earlier grade")]
L["student_intro"] = "In this lesson we will find things that match."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 1 · Match objects"
L["guide_url"] = "https://drive.google.com/file/d/1m9PqjtpXCzlBqfyWKlOHPQq5zbEJ-z5l/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Two objects match when they are the same. Children find the match and say: “The ___ matches the ___.”</p>
<div class="dnm"><b>Do not miss:</b> name the object first, then match, then say why: “They are the same.”</div>
<h4>Key model</h4><p>One object on top, a line of objects below: hold the object next to each one, “Same?”</p>
<h4>Avoid</h4><p>Counting, sorting into groups and number words. That comes later in the block.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, both from before school (colors, shapes). Read each prompt aloud. Children point first, then circle. 3 minutes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the cow, then name it: “I can see a cow.”</li><li>Same or different: two buttons. Circle <b>same</b>.</li></ul>
<div class="dnm"><b>Gate:</b> if children cannot name the objects, they cannot match them. Name each object first: “I can see a ___.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>match</b> = goes with the one that is the same</li><li><b>same</b> = alike</li><li><b>different</b> = not alike</li></ul>
<h4>Teacher words</h4><ul><li>“Can you find a match?”</li><li>“Why do they match?”</li><li>“What is the same? What is different?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, match it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the object: “I can see a cow.”</li><li>Hold it next to each object: “Same?”</li><li>Say the stem: “The cow matches the cow.”</li></ol>
<h4>Watch for</h4><ul><li><b>Picks an object that is only a bit like it:</b> “Look again. Is it the same?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the cow and the frog are checked and crossed out (not the same); children check the duck and circle the match. Then match the button and the pencil, the feely bag game, then find the car that does not match.</p>
<h4>Watch for</h4><ul><li><b>Points but cannot say why:</b> “Same color? Same shape?” Children echo the words.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Real object pairs on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (circle the match), say “They are the same.” Leave the duck, the lines, the apples and the star (Extra Practice) until matching is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child finds the pencil that matches and says: “The pencil matches the pencil.”</li><li>If time: “Find one that does not match. Why?”</li></ul>
<h4>Show call</h4><p>Hold up a real spoon. “Find the one that matches. How do you know?” A child puts the two spoons side by side.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ matches the ___.” “They are the same.” “It is different.”</p><h4>Support</h4><p>Real object pairs: match real objects before the pictures.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 1 slides and adult-led ideas (feely bag, painted creature pebbles, mixed-up objects, matching towers). Materials: a feely bag, pairs of classroom objects (buttons, pencils, cars, toy animals), cubes.</p>""",
}
L["warm_guide"] = _gd(intro="We start with colors and shapes.", point="Warm-up is review, not new learning. Both boxes come from before school.",
                      ell="Say the color or shape word, children repeat, then point.", tier2="Hold up a real red ball and a real circle. Let children point before they circle.",
                      watch="Circling the first picture every time. Response: “Look at each one. Which is red?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look. Which one is the cow?", steps=["Look at the 3 animals.", "Circle the cow.", "Say: “I can see a cow.”"],
        point="Name the object first. The name helps us look for the one that is the same.", say="“What is this?”", ell="Frame: “I can see a ___.” Choral, then on your own.",
        tier2="Show a toy cow. Children touch it and say “cow”.", watch="No word for the object. Response: say it, children echo: “cow”."),
    _gd(intro="Look at the two buttons. Same or different?", steps=["Look at both buttons.", "Circle same.", "Say: “They are the same.”"],
        point="Same means nothing has changed: the same color, the same shape. Different means something has changed.", say="“Are these the same or different? How do you know?”", ell="Teach a gesture: hands together for same, hands apart for different.",
        tier2="Give two real buttons to hold side by side.", watch="Saying “different” for two the same. Response: “Put them side by side. Look. Same?”",
        stuck="Gate: hold up two the same, then two different. Label each pair: “same”, “different”."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find things that match.", point="Two things match when they are the same.",
                       ell="Pre-teach 3 words: match (hands together), same (point to both), different (shake head).",
                       student="“The ___ matches the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use real object pairs. Keep the pair side by side while children say the stem.",
                       watch="Saying “match” for things that are only a bit alike. Response: “Is it the same, or just close?”")
for p, g in zip(L["ido"], [
    _gd(intro="Here is a cow. We find the one that is the same.", steps=["Say: “I can see a cow.”", "Touch each one: “Same?”", "Stop at the cow.", "Say: “The cow matches the cow.”"],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "ball", "n": 1, "color": "blue"}, {"kind": "car", "n": 1, "color": "red"}]}], point="The match is the same object. A frog is an animal too, but it is not a cow.", say="“Same? No. Same? Yes!”", student="“The cow matches the cow. They are the same.”",
        ell="Point and say: “cow”, “cow”.", tier2="Use 2 toy cows and 2 other toys. Hold the cow next to each one.",
        watch="Touching the frog because it is an animal. Response: “Is it the same? Look again.”"),
    _gd(intro="Here is a frog. We find the one that is the same.", steps=["Say: “I can see a frog.”", "Hold it next to each one: “Same?”", "Say: “The frog matches the frog.”"],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "fish", "n": 2, "color": "orange"}, {"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "cup", "n": 1, "color": "blue"}]}], point="Same color, same shape: they match.", say="“How do you know they match?”", student="“The frog matches the frog.”",
        ell="Frame: “They are the same.”", tier2="Start with a line of 2: the frog and one clear odd one.",
        watch="Pointing without saying why. Response: “Same color? Same shape?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Here is a button. Who can find the match?", steps=["Name it: “button”.", "Touch the one that is the same.", "Say the stem."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "cube", "n": 2, "color": "yellow"}, {"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "spoon", "n": 1, "color": "green"}]}], point="The match is the one that is the same: the same color and the same shape.", say="“Can you find a match? How do you know it is the same?”", student="“The button matches the button.”",
        ell="Frame: “The ___ matches the ___.”", tier2="Give the child a real button to hold next to each picture.",
        watch="Saying “match” without naming. Response: “What is it? Say the name first.”"),
    _gd(intro="Here is a pencil. Who can find the match?", steps=["Name it: “pencil”.", "Touch the match.", "Say why: “same color, same shape”."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "spoon", "n": 2, "color": "green"}, {"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "fish", "n": 1, "color": "orange"}]}], point="Say why two things match.", say="“Why do they match?”", student="“They are the same color. They are the same shape.”",
        ell="Echo: “same color”, “same shape”.", tier2="Put a real pencil beside the picture.",
        watch="“Because it is.” Response: “Look. Same color? Same shape?”"),
    _gd(intro="Take one thing out of the bag. Find the one that is the same.", steps=["Take out one thing.", "Say: “I can see a ___.”", "Find the same one in the line.", "Say the stem."],
        tools=[{"k": "objects", "label": "Picture counters: match each one", "items": [{"kind": "spoon", "n": 2, "color": "green"}, {"kind": "car", "n": 2, "color": "red"}, {"kind": "cup", "n": 2, "color": "blue"}, {"kind": "fish", "n": 2, "color": "orange"}]}], point="Hold the object next to each one. The match is the same in every way.", say="“Which object is it the same as?”", student="“The fork matches the fork.”",
        ell="Name each object in the line first, all together.", tier2="Line up only 2 objects at first.",
        watch="Choosing a near match (a spoon for a fork). Response: “Put them side by side. Same?”"),
    _gd(intro="Look at the cars. One does not match.", steps=["Look at each car.", "Find the different one.", "Say: “It is different. It is blue.”"],
        tools=[{"k": "objects", "label": "Picture counters: 3 red cars, 1 blue car", "items": [{"kind": "car", "n": 3, "color": "red"}, {"kind": "car", "n": 1, "color": "blue"}]}], point="Spot what does not match and say why.", say="“Which one does not match? Why?”", student="“The blue car does not match. It is different.”",
        ell="Frame: “It is different. It is ___.”", tier2="Use 3 red toy cars and 1 blue car.",
        watch="Pointing to a red car. Response: “Same color as these? Look again.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Here is a duck. Find the one that is the same.", steps=["Look at the duck on top.", "Look at each picture.", "Circle the duck."],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "fish", "n": 1, "color": "orange"}, {"kind": "leaf", "n": 2, "color": "green"}, {"kind": "flower", "n": 1, "color": "pink"}]}], point="★ The match is the same as the duck on top. Look at the shape and the color.", ell="Frame: “The duck matches the duck.”", tier2="Give a toy duck to hold next to each picture.",
        tell="“Find the one that is the same.”", watch="Circling the fish (an animal too). Response: “Is it the same? Look again.”"),
    _gd(intro="Match the pictures that are the same.", steps=["Touch the ball.", "Find the other ball.", "Draw a line from dot to dot.", "Do the cat, then the apple."],
        tools=[{"k": "objects", "label": "Picture counters: match the pairs", "items": [{"kind": "ball", "n": 2, "color": "blue"}, {"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "apple", "n": 2, "color": "red"}]}], point="★ Each line joins 2 pictures that are the same. That is a pair.", ell="Say each name: ball, cat, apple.", tier2="Do the first line together, hand over hand. Say: “Ball and ball. Same, so we join them.”",
        tell="“One line for each pair. Dot to dot.”", watch="Joining across in a straight line. Response: “Is it the same? Find the ball.”"),
    _gd(intro="Here is a red apple. Find the one that is the same.", steps=["Look at the red apple.", "Look at the color too.", "Circle the red apple."],
        tools=[{"k": "objects", "label": "Picture counters: red apples, a green apple, a ball", "items": [{"kind": "apple", "n": 2, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "ball", "n": 1, "color": "red"}]}], point="★★ To match, it must be the same shape and the same color. The green apple has a different color.", ell="Frame: “It is red. It is an apple.”", tier2="Cover the ball. Choose from 2 apples.",
        tell="“Look at the color too.”", watch="Circling the green apple. Response: “Same shape. Same color?”"),
    _gd(intro="Look at the stars. One does not match.", steps=["Look at each star.", "Find the different one.", "Circle it."],
        tools=[{"k": "objects", "label": "Picture counters: 3 yellow stars, 1 blue star", "items": [{"kind": "star", "n": 3, "color": "yellow"}, {"kind": "star", "n": 1, "color": "blue"}]}], point="★★★ The different star has a different color. Say what is different.", ell="Frame: “It is different. It is blue.”", tier2="Use real colored stars or counters.",
        tell="“Find the one that is different. Say why.”", watch="Circling a yellow star. Response: “Same color as the others? Look again.”",
        reveals="Uses same and different to find the odd one. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Here is a pencil. Find the one that is the same.", steps=["Name it: “pencil”.", "Find the match.", "Say: “The pencil matches the pencil.”"],
        tools=[{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "spoon", "n": 2, "color": "green"}, {"kind": "ball", "n": 1, "color": "blue"}]}], point="Find the one that is the same and say why: the same color, the same shape.", reveals="Finds the pencil and says the stem. Note who points but cannot say it.",
        ell="Frame: “The ___ matches the ___.”", tier2="Allow the child to hold a real pencil next to each picture.",
        watch="Pointing to the teddy. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.dots(2), w.big("teddy", order="sb", when="earlier grade")])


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
        _S(["Show a toy cow.", "Children touch it and say “cow”."], ["Point to the picture.", "Say: “I can see a cow.”"],
           "“I can see a cow.”", [_O("Picture counters: name it", ("teddy", 1, "brown"))]),
        _S(["Give 2 real buttons that are the same.", "Hold them side by side. Same color? Same shape?"], ["Point to one button, then the other.", "Hands together: same."],
           "“Same color, same shape. They are the same.”", [_O("Picture counters: the same?", ("cube", 2, "yellow"))]),
    ],
    "ido": [
        _S(["Put a toy cow, a button, a pencil and a frog in a line.", "Hold a second cow next to each one: same?", "Stop at the cow."], ["Touch each picture: same as the cow?", "Point to the cow in the line."],
           "“Same? No. Same? Yes! The cow matches the cow.”", [_M(("teddy", 2, "brown"), ("ball", 1, "blue"), ("car", 1, "red"))]),
        _S(["Hold a toy frog.", "Hold it next to each object in the line.", "Put the 2 frogs together."], ["Touch each picture: same as the frog?", "Point to the frog in the line."],
           "“The frog matches the frog.”", [_M(("fish", 2, "orange"), ("teddy", 1, "brown"), ("cup", 1, "blue"))]),
    ],
    "wedo": [
        _S(["Hold a real button.", "Hold it next to each object.", "Put the 2 buttons together."], ["Touch each picture: same as the button?", "Point to the button in the line."],
           "“The button matches the button.”", [_M(("cube", 2, "yellow"), ("teddy", 1, "brown"), ("spoon", 1, "green"))]),
        _S(["Hold a real pencil.", "Hold it next to each object.", "Put the 2 pencils together."], ["Touch each picture: same as the pencil?", "Point to the pencil in the line."],
           "“Same color, same shape. The pencil matches the pencil.”", [_M(("spoon", 2, "green"), ("cube", 1, "yellow"), ("fish", 1, "orange"))]),
        _S(["Put a fork, a car, a book and a duck in a bag and the same 4 on the table.", "Take one out. Put it next to its match."], ["Point to the object you took out.", "Point to the same one in the line."],
           "“The fork matches the fork.”", [_O("Picture counters: match each one", ("spoon", 2, "green"), ("car", 2, "red"), ("cup", 2, "blue"), ("fish", 2, "orange"))]),
        _S(["Line up 3 red toy cars and 1 blue car.", "Hold a red car next to each one.", "Which one is not the same?"], ["Point to each car and say its color.", "Point to the one that is different."],
           "“It is different. It is blue.”", [_O("Picture counters: 3 red cars, 1 blue car", ("car", 3, "red"), ("car", 1, "blue"))]),
    ],
    "youdo": [
        _S(["Hold a toy duck.", "Hold it next to each picture.", "Which one is the same?"], ["Look at the duck on top.", "Point to the same one below. Circle it."],
           "“The duck matches the duck.”", [_M(("fish", 1, "orange"), ("leaf", 2, "green"), ("flower", 1, "pink"))]),
        _S(["Put a real ball, cat toy and apple in a line.", "Give the same 3 to the child.", "Put each one by its match."], ["Point to the ball on the left.", "Find the ball on the right. Draw a line."],
           "“Ball and ball. Same, so we join them.”", [_O("Picture counters: match the pairs", ("ball", 2, "blue"), ("teddy", 2, "brown"), ("apple", 2, "red"))]),
        _S(["Hold a red apple.", "Hold it next to the green apple: same color? No.", "Hold it next to the red apple: yes."], ["Look at the apple on top: red.", "Circle the apple that is red too."],
           "“Same shape, same color. The red apple matches.”", [_O("Picture counters: red apples, a green apple, a ball", ("apple", 2, "red"), ("apple", 1, "green"), ("ball", 1, "red"))]),
        _S(["Line up 3 yellow stars and 1 blue star.", "Hold a yellow star next to each one."], ["Say the color of each star.", "Circle the one that is different."],
           "“It is different. It is blue.”", [_O("Picture counters: 3 yellow stars, 1 blue star", ("star", 3, "yellow"), ("star", 1, "blue"))]),
    ],
    "exit": [
        _S(["Hold a real pencil.", "Hold it next to each object."], ["Touch each picture: same as the pencil?", "Point to the pencil. Say the stem."],
           "“The pencil matches the pencil.”", [_M(("teddy", 1, "brown"), ("spoon", 2, "green"), ("ball", 1, "blue"))]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the red ball.", steps=["Look at the 3 balls.", "Find the red one.", "Circle it."],
          point="We find a ball by its color: red.", ell="Frame: “This ball is red.”", tier2="Hold a red crayon next to each ball.",
          watch="Circling the yellow ball. Response: “Is it the same color as my crayon? Red?”",
          tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "blue"}, {"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "yellow"}]}],
          support=_S(["Put a blue, a red and a yellow ball on the table.", "Hold a red cube next to each one.", "Pick the one that matches."], ["Point to each ball and say its color.", "Circle the red one."],
                     "“This ball is red.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "blue"}, {"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "yellow"}]}])),
    _gd26(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one.", "Circle it."],
          point="A circle is round with no corners.", ell="Frame: “This is a circle.”", tier2="Trace a real circle tile.",
          watch="Circling the tile with corners. Response: “Does it have corners? A circle is round.”",
          tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}],
          support=_S(["Hold a circle tile.", "Run a finger around it: round."], ["Trace each shape with a finger.", "Circle the round one."],
                     "“It is round. It is a circle.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}])),
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2.", "Say: “2.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 2, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1, 2."], ["Point to each dot and count.", "Show 2 fingers."],
                     "“1, 2. There are 2 dots.”", [{"k": "dotcards", "n": 2, "layout": "dice"}, {"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the big teddy.", steps=["Look at the 2 teddies.", "Which one takes up more space?", "Circle the big teddy."],
          point="Big means it takes up more space.", ell="Frame: “This teddy is big.”", tier2="Stand a big and a small teddy side by side.",
          watch="Circling the small teddy. Response: “Which one is bigger? Put your hands around it.”",
          tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}],
          support=_S(["Stand a big and a small teddy side by side.", "Which one is taller and wider?"], ["Point to each teddy.", "Circle the bigger one."],
                     "“This teddy is big. That teddy is small.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Match objects: picture counters of this problem (built: drag the same two together),
# matchline (planned: draw a line from each thing to its match) and venn (planned: "the same" or "not the same").
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
M1 = lambda kind: bt.ML(1, 1, kind)
_sb(L, {
    "warm": [[o("warm", 0), bt.VE(["red"], ["blue ball", "red ball", "yellow ball"])], [o("warm", 1, show=["sides", "vertices"]), bt.S3("cylinder", show=["faces2d"])],
             [o("warm", 2), bt.FD(2, "dice"), bt.CM(2, "counter", "line")], [o("warm", 3), bt.OBS(("ball", 1, None, "small"), ("ball", 1))]],
    "prereq": [[c("prereq", 0), bt.OB("teddy", 1, "brown")], [c("prereq", 1), M1("cube")]],
    "ido": [[o("ido", 0), M1("cow")], [o("ido", 1), M1("frog")]],
    "wedo": [[o("wedo", 0), M1("button")], [o("wedo", 1), M1("pencil")], [bt.ML(4, 4, "object"), o("wedo", 2)],
             [o("wedo", 3), bt.VE(["red car"], ["red car", "red car", "blue car", "red car"])]],
    "youdo": [[o("youdo", 0), M1("duck")], [bt.ML(3, 3, "object"), o("youdo", 1)], [o("youdo", 2), bt.VE(["red apple"], ["red apple", "green apple", "red ball"])],
              [o("youdo", 3), bt.VE(["yellow star"], ["yellow star", "yellow star", "yellow star", "blue star"])]],
    "exit": [[o("exit", 0), M1("pencil")]],
})
_sst(L, {
    "warm": [(o("warm", 0), o("warm", 0)), (o("warm", 1), o("warm", 1, show=["sides", "vertices"])), (bt.CT(2), o("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(c("prereq", 0), c("prereq", 0)), (c("prereq", 1), M1("cube"))],
    "ido": [(o("ido", 0), M1("cow")), (o("ido", 1), M1("frog"))],
    "wedo": [(o("wedo", 0), M1("button")), (o("wedo", 1), M1("pencil")), (o("wedo", 2), bt.ML(4, 4, "object")), (o("wedo", 3), bt.VE(["red car"], ["red car", "red car", "blue car", "red car"]))],
    "youdo": [(o("youdo", 0), M1("duck")), (o("youdo", 1), bt.ML(3, 3, "object")), (o("youdo", 2), o("youdo", 2)), (o("youdo", 3), o("youdo", 3))],
    "exit": [(o("exit", 0), M1("pencil"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the red ball.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the red ball (middle)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the circle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the circle (right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the big teddy.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big teddy (on the right)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'size': 'small'}, {'kind': 'teddy', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the cow.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the cow (middle), then says: “I can see a cow.”', tool={'k': 'objects', 'label': 'Picture counters: name it', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown'}]}),
        dict(mode='hold_up', card='word', prompt='Show the same card or the different card.', choices=['same', 'different'], answer='same', correct_when='Shows same: the same', tool={'k': 'objects', 'label': 'Picture counters: the same?', 'items': [{'kind': 'cube', 'n': 2, 'color': 'yellow'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the match for the cow.', correct_when='Points to the cow. “The cow matches the cow. They are the same.”', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'teddy', 'n': 2, 'color': 'brown'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'car', 'n': 1, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the match for the frog.', correct_when='Points to the frog. “The frog matches the frog.”', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'fish', 'n': 2, 'color': 'orange'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'cup', 'n': 1, 'color': 'blue'}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the match for the button.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the button (first). “The button matches the button.”', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'cube', 'n': 2, 'color': 'yellow'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'spoon', 'n': 1, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the match for the pencil.', answer=3, at=3, correct_when='Points to the pencil (third). “The pencil matches the pencil.”', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'spoon', 'n': 2, 'color': 'green'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}, {'kind': 'fish', 'n': 1, 'color': 'orange'}]}),
        dict(mode='point', prompt='Point to the match.', correct_when='Points to each object is matched to the same object in the line', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'object', 'kind_b': 'object'}),
        dict(mode='point', prompt='Point to the one that does not match.', answer=3, at=3, correct_when='Points to the blue car (third). “It is different. It is blue.”', tool={'k': 'objects', 'label': 'Picture counters: 3 red cars, 1 blue car', 'items': [{'kind': 'car', 'n': 3, 'color': 'red'}, {'kind': 'car', 'n': 1, 'color': 'blue'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the match.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the duck (middle)', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'fish', 'n': 1, 'color': 'orange'}, {'kind': 'leaf', 'n': 2, 'color': 'green'}, {'kind': 'flower', 'n': 1, 'color': 'pink'}]}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['ball', 'ball'], ['cat', 'cat'], ['apple', 'apple']], correct_when='Moves or points each one to its match: ball to ball; cat to cat; apple to apple', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'object', 'kind_b': 'object'}),
        dict(mode='point', prompt='Point to the match.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the red apple (middle); the green apple is a different color', tool={'k': 'objects', 'label': 'Picture counters: red apples, a green apple, a ball', 'items': [{'kind': 'apple', 'n': 2, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'green'}, {'kind': 'ball', 'n': 1, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the one that does not match.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the blue star (last)', tool={'k': 'objects', 'label': 'Picture counters: 3 yellow stars, 1 blue star', 'items': [{'kind': 'star', 'n': 3, 'color': 'yellow'}, {'kind': 'star', 'n': 1, 'color': 'blue'}]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the match.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the pencil (middle). “The pencil matches the pencil.”', tool={'k': 'objects', 'label': 'Picture counters: find the match', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'spoon', 'n': 2, 'color': 'green'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}]}),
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


def _find_part(tkind, kinds, k, s=90, ts=120):
    """the lesson's find_row picture (the target on its yellow card, the boxed row below), with the first k boxes already
    checked and crossed out."""
    return stack(target(tkind, ts), side(*[frame(_crossed_one(kd, s) if i < k else one(kd, s), pad=8) for i, kd in enumerate(kinds)], gap=26), gap=26)


# decision 7: a partly worked We Do 1 (the I Do type, find the match): the cow and the frog are checked and crossed out; children check the duck and circle it
add_problem(L, "wedo", dict(prompt="Find the match for the duck.", svg=_find_part("duck", ["cow", "frog", "duck", "button"], 2),
                            a="the duck (third). “The duck matches the duck.”",
                            notes="Partly worked: the cow and the frog are checked. They are crossed out: not the same. Children check the duck: the same. They circle it."),
            dict(intro="In this problem we finish the last step.", point="The cow and the frog are crossed out: not the same as the duck. The next one is a duck: the same. It matches.",
                 steps=["Point to the cow: “Same? No.” It is crossed out.", "Point to the frog: “Same? No.” It is crossed out.", "Point to the duck: “Same? Yes!” Children circle it."],
                 say="“The cow: no. The frog: no. Check the next one. Same?”", student="“The duck matches the duck. They are the same.”",
                 ell="Frame: “The ___ matches the ___.”", tier2="Hold a toy duck next to each object in a real line.",
                 watch="Circling the button (keeps going past the match). Response: “Stop and check: is the duck the same?”",
                 stuck="Reteach the prerequisite: same or different. Hold up 2 cups (same), then a cup and a ball (different).",
                 tools=[_M(("fish", 2, "yellow"), ("teddy", 1, "brown"), ("cube", 1, "yellow"))]),
            _S(["Put a toy cow, frog, duck and button in a line.", "Hold a second duck next to the cow, then the frog: no.", "Children hold it next to the duck: yes."],
               ["Point to the crossed-out cow and frog.", "Point to the duck in the line. Circle it."], "“Same? No. Same? No. Same? Yes! The duck matches the duck.”",
               [_M(("fish", 2, "yellow"), ("teddy", 1, "brown"), ("cube", 1, "yellow"))]),
            best=[M1("duck"), _M(("fish", 2, "yellow"), ("teddy", 1, "brown"), ("cube", 1, "yellow"))],
            tools=(_M(("fish", 2, "yellow"), ("teddy", 1, "brown"), ("cube", 1, "yellow")), M1("duck")),
            nopencil=dict(mode='point', prompt='Point to the match for the duck.', answer=3, at=3, correct_when='Points to the duck (third). “The duck matches the duck.”',
                          tool=_M(("fish", 2, "yellow"), ("teddy", 1, "brown"), ("cube", 1, "yellow"))),
            at=0)


def _circle(tkind, kinds, where, items, at):
    """a You Do ★ "Circle the match." (the target on top, 3 boxed choices) with its note, support card, best tools and No writing way."""
    pos = ["left", "middle", "right"][kinds.index(tkind)]
    add_problem(L, "youdo", dict(stars=1, prompt="Circle the match.", svg=stack(target(tkind, 100), choose(kinds, s=90, write=False), gap=26), a=f"the {tkind} ({where})"),
                dict(intro=f"Here is a {tkind}. Find the one the same.", steps=[f"Look at the {tkind} on top.", "Check each picture: same?", f"Circle the {tkind}."],
                     point="★ A match is the same thing: the same shape, the same color.", ell=f"Frame: “The {tkind} matches the {tkind}.”", tier2=f"Hold a real {tkind} or a picture card next to each one.",
                     tell="“Find the one that is the same.”", watch=f"Circling a different picture. Response: “Is it a {tkind}? Look at the top.”",
                     stuck="Reteach the prerequisite: same or different. Hold up 2 cups (same), then a cup and a ball (different).", tools=[_M(*items)]),
                _S([f"Hold a toy {tkind} or a picture card.", "Hold it next to each picture.", "Which one is the same?"], [f"Look at the {tkind} on top.", "Point to the same one below. Circle it."],
                   f"“The {tkind} matches the {tkind}.”", [_M(*items)]),
                best=[_M(*items), M1(tkind)], tools=(_M(*items), M1(tkind)),
                nopencil=dict(mode='point', prompt='Point to the match.', choices=['left', 'middle', 'right'], answer=pos, at=pos, correct_when=f'Points to the {tkind} ({where})', tool=_M(*items)),
                at=at)


# decision 7: 3 ★ problems of one type in a row (circle the match): 3 new ones (a car, a ball, a fish); the duck (★, taller on the sheet) follows
_circle("car", ["car", "frog", "apple"], "left", [("car", 2, "red"), ("fish", 1, "green"), ("apple", 1, "red")], 0)
_circle("ball", ["flower", "ball", "car"], "middle", [("flower", 1, "pink"), ("ball", 2, "blue"), ("car", 1, "red")], 1)
_circle("fish", ["teddy", "apple", "fish"], "right", [("teddy", 1, "brown"), ("apple", 1, "red"), ("fish", 2, "orange")], 2)
set_stars(L["youdo"][4], 2)          # "Match. Draw a line." (3 pairs) follows as ★★
_SD = "Reteach the prerequisite: same or different. Hold up 2 cups (same), then a cup and a ball (different)."
_NM = "Reteach the prerequisite: name the objects. Hold up each toy: “I can see a ___.”"
fill_teacher(L, {
    "prereq": [(None, _NM), (None, None)],
    "ido": [(None, _SD), (None, _SD)],
    "wedo": [(None, None), (None, _SD), (None, _SD), (None, _NM),
             (None, "Reteach the prerequisite: the same color. Hold up 2 red cubes and a blue cube: “Which one is different?”")],
    "youdo": [(None, None), (None, None), (None, None), (None, _SD), (None, _SD),
              (None, "Reteach the prerequisite: the same color. Hold up 2 red cubes and a green cube: “Same color?”"),
              (None, "Reteach the prerequisite: the same color. Hold up 2 yellow cubes and a blue cube: “Which one is different?”")],
    "exit": [("“Find the match. Say: The ___ matches the ___.”", _SD)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the match" problems
