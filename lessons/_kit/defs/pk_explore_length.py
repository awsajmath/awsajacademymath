"""PK4 · Explore length (Block 10).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 1: the teaching slides (which object is long? a
ruler and a leaf, a paper clip and a plank; which object is short? a stick and a ribbon, a paper clip and a pencil;
"The ___ is long." "The ___ is short."; sort the objects into long and short: knife, pasta, button, rolling pin; your
turn: hunt for long and short objects and sort them into 2 hoops), the step page (adult-led ideas: dough worms) and its
Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, numcard, numcards, pot, one, pos, drawbox
from defs._w07_k import _w
from defs._k_addition import RED, BLU
from defs._pk_b4 import V, W, F, attach, thing, sort_boxes, thumbs, dotplate, shoe, P7, PAPER, INK


def _things(*items, gap=26):
    """objects lying flat, one under another, lined up at the left end."""
    return stack(*items, gap=gap)


def _shoepair(c1, c2, s=60):
    return F(svg._svg(2 * s + 30, s + 8, shoe(4 + s / 2, 4 + s / 2, s / 2, c1) + shoe(26 + s * 1.5, 4 + s / 2, s / 2, c2)), pad=8)


def _left(*items, gap=26):
    """objects one under another, all starting at the same left end."""
    from defs._w07_k import _place, _size
    sz = [_size(s) for s in items]
    Wd = max(w for w, _ in sz)
    body, y = "", 0
    for s, (w, h) in zip(items, sz):
        body += _place(s, 0, y); y += h + gap
    return svg._svg(Wd, y - gap, body)


L = dict(
    id="PK_Explore_length", warm_h=30, check_h=46,
    tools=["unitmeasure", "counters", "numbertrack"],
    grade="PK4",
    title="Explore length",
    ican="I can find long and short things.",
    ccss="K.MD.A.1",
    wrm="WRM Reception · Spring Block 4 · Step 1",
    warm_domains=["Number", "Number", "Number", "Position"],
    warm=[],
    prereq=[
        dict(q=f'Circle the 2 ends of the pencil.{V(thing("pencil", 420, t=34))}', a="a circle at each end (the point and the eraser)", slide="Circle the 2 ends of the pencil."),
        dict(q=f'The same? Circle yes or no.{V(side(F(thing("ribbon", 160, col=RED), pad=8), F(thing("ribbon", 160, col=RED), pad=8), thumbs(True, 64), thumbs(False, 64), gap=18))}',
             a="yes (thumb up): the 2 ribbons are the same", slide="Are they the same? Circle yes or no."),
    ],
    intro=dict(
        vocab=[("length", "how long it is, from end to end"), ("long", "a lot from end to end"), ("short", "a little from end to end")],
        svg=_left(thing("scarf", 420), thing("key", 110)),
        rule="Look from one end to the other end. Is it long or short?",
        stem="The ___ is long. The ___ is short.",
    ),
    ido=[
        dict(prompt="Which object is long?", svg=_left(thing("ruler", 460), one("feather", 80), gap=30), a="the ruler. “The ruler is long.”",
             notes="Hold up a real ruler and a leaf or feather. Run a finger from one end to the other end of the ruler. SAY: 'This is the length. The ruler is long.' "
                   "All say: 'The ruler is long.'"),
        dict(prompt="Which object is long?", svg=_left(thing("clip", 90), thing("stick", 440, t=34), gap=30), a="the stick. “The stick is long.”",
             notes="Run a finger along the clip: 'From end to end. Short.' Along the stick: 'Long.' All say: 'The stick is long.'"),
    ],
    wedo=[
        dict(prompt="Which object is short?", svg=_left(thing("stick", 400, t=30), thing("ribbon", 150), gap=30), a="the ribbon. “The ribbon is short. The stick is long.”",
             notes="A child runs a finger along each object. ASK: 'Which is short?' All say both stems."),
        dict(prompt="Which object is short?", svg=_left(thing("clip", 90), thing("pencil", 360), gap=30), a="the clip. “The clip is short. The pencil is long.”",
             notes="A child points to the short one. ASK: 'How do you know?' (It is a little from end to end.)"),
        dict(prompt="Sort: long or short?", svg=stack(thing("straw", 300), sort_boxes([thing("spoon", 240)], [], write=False), gap=24), a="the straw goes in the long box",
             notes="Put 2 hoops on the floor: long and short. A spoon is already in the long hoop. A child holds the straw next to it. ASK: 'Long or short?'"),
        dict(prompt="Sort: long or short?", svg=stack(thing("key", 110), sort_boxes([thing("spoon", 240), thing("straw", 240)], [], write=False), gap=24), a="the key goes in the short box",
             notes="A child sorts the key. All say: 'The key is short.' Then children sort real classroom objects into the hoops."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the long one.", svg=_w(_left(thing("worm", 120), thing("snake", 400), gap=60)), a="the snake (the bottom one)"),
        dict(stars=1, prompt="Circle the short one.", svg=_w(_left(thing("pencil", 380), thing("crayon", 120), gap=40)), a="the crayon"),
        dict(stars=2, prompt="Match each one to long or short.", svg=_w(stack(side(thing("train", 300), thing("key", 100), gap=60), sort_boxes(w=220, h=110, write=False), gap=30)),
             a="the train to long; the key to short"),
        dict(stars=3, prompt="Draw a long worm and a short worm.", svg=drawbox(380, 200), a="one long worm and one short worm drawn"),
    ],
    exit=[
        dict(wide=True, prompt="Point to the long one. Point to the short one.", svg=_left(thing("scarf", 480), thing("clip", 100), gap=40), work="",
             a="“The scarf is long. The clip is short.” Then makes a dough worm long."),
    ],
)
L["warm4"] = [
    W("How many dots?", dotplate(P7["flower"], s=140), "7", "How many dots?", "Number", "fluency"),
    W("Circle the pair of shoes.", stack(_shoepair(RED, BLU), _shoepair(RED, RED), gap=14), "the bottom pair (2 red shoes)", "Circle the pair of shoes.", "Number", "last week"),
    W("Count the pencils. Circle the number.", side(pot(7, s=64), stack(*[numcard(n, w=50, h=56, fs=40) for n in (6, 7, 8)], gap=8), gap=24),
      "7", "Count the pencils. Circle the number.", "Number", "last month"),
    W("Circle the cat <b>next to</b> the box.", side(F(pos("cat", "in", "box", W=170, H=140)), F(pos("cat", "next", "box", W=170, H=140)), gap=24),
      "the picture on the right (the cat is next to the box)", "Circle the cat next to the box.", "Position", "last term"),
]
L["student_intro"] = "In this lesson we will find long and short things."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B4 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 4 · Step 1 · Explore length"
L["guide_url"] = "https://drive.google.com/file/d/1pdIY5LSIlqWx2Jdz7Y8L7yLEdLZ7751u/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Objects have a length: how long they are from end to end. “The ___ is long.” “The ___ is short.”</p>
<div class="dnm"><b>Do not miss:</b> run a finger from one end to the other end before saying long or short.</div>
<h4>Key model</h4><p>Objects lying flat; 2 hoops: long and short.</p>
<h4>Avoid</h4><p>“Longer than”, “shorter than”, “taller” and rulers to measure (Step 2 and later).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: dots (fluency), pairs (last week), counting to 8 (last month), position (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Show the 2 ends of an object.</li><li>Say same or different.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot yet say same or different for 2 objects, match pairs first and talk “the same, not the same”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>length</b> = how long it is, from end to end</li><li><b>long</b> = a lot from end to end</li><li><b>short</b> = a little from end to end</li></ul>
<h4>Teacher words</h4><ul><li>“Which object is long?”</li><li>“Which object is short?”</li><li>“Is it long or short?”</li></ul>
<h4>Routine</h4><p>Hold it, find the 2 ends, run a finger along, say long or short, sort it.</p>
<h4>Resources</h4><p>A ruler, a stick, a ribbon, paper clips, pencils, a spoon, straws, keys, 2 hoops, dough.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A ruler and a feather: the ruler is long.</li><li>A clip and a stick: the stick is long.</li></ol>
<h4>Watch for</h4><ul><li><b>Says big for long:</b> “Run your finger along it. Long.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Find the short one (ribbon, clip), then sort into long and short hoops.</p>
<h4>Watch for</h4><ul><li><b>Calls a thick thing long:</b> “Look from end to end, not how fat it is.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real long and short objects on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: long or short with real objects. Leave sorting with lines (★★) and drawing (★★★) until the words are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, hold up or point)</h4><ul><li>Point to a long object and a short object: “The scarf is long. The clip is short.”</li><li>Make a dough worm, then make it long.</li></ul>
<h4>Show call</h4><p>Hold up a long and a short ribbon. “Which is long? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is long.” “The ___ is short.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 4 Step 1 slides and adult-led ideas (object hunt, 2 hoops, dough worms), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; hold real shoes; take each pencil out as you count; use a real box and a toy cat.")
L["learn_guide"] = _gd(intro="In this lesson we will find long and short things.",
                       point="Length is how long it is from end to end.",
                       ell="Pre-teach 3 words: length (finger along an object), long (hands far apart), short (hands close together).",
                       student="“The ___ is long.” “The ___ is short.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects to hold. Hands far apart for long, close for short.")
attach(L,
    prereq=[
        _gd(intro="In this problem we find the 2 ends of the pencil.", steps=["Find one end: the point.", "Find the other end.", "Circle both ends."],
            point="An object has 2 ends: where it starts and where it stops. Length is from one end to the other.", say="“Show me the 2 ends. Where does it start? Where does it stop?”", ell="Frame: “This is an end.”",
            tier2="Hold a real pencil and touch each end.",
            watch="Circling the middle. Response: “Where does it start? Where does it stop? Those are the ends.”"),
        _gd(intro="In this problem we look at 2 ribbons. The same?", steps=["Look at both ribbons.", "They are the same.", "Circle thumbs up."],
            point="The same means they match: lay them side by side, the ends line up.", say="“Are these the same or different? How do you know?”", ell="Frame: “They are the same.”",
            tier2="Lay 2 real ribbons side by side.",
            watch="Circling no. Response: “Put them side by side. Do the ends match? The same.”",
            stuck="Gate: if same and different are not secure, match pairs of objects first."),
    ],
    ido=[
        _gd(intro="In this problem we find the long object.", steps=["Run a finger along the ruler.", "Run a finger along the feather.", "Say: “The ruler is long.”"],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="Length is from end to end. The ruler goes a long way from end to end.", say="“Which object is long? How do you know?”", student="“The ruler is long.”",
            ell="Hands far apart: “long”.", tier2="Hold a real ruler and a feather.",
            watch="Saying the feather because it is big. Response: “Run your finger along, end to end. Which is long?”"),
        _gd(intro="In this problem we find the long object.", steps=["Run a finger along the clip: short.", "Run a finger along the stick: long.", "Say: “The stick is long.”"],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="Long: a lot from end to end. The stick goes further than the clip.", say="“Which is long? How do you know?”", student="“The stick is long.”",
            ell="Frame: “The ___ is long.”", tier2="Use a real clip and stick.",
            watch="Pointing at the clip. Response: “Finger along each one. Which takes longer to go end to end?”"),
    ],
    wedo=[
        _gd(intro="In this problem we find the short object.", steps=["Look at the stick and the ribbon.", "Find the short one.", "Say: “The ribbon is short.”"],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="Short: a little from end to end. The ribbon is short; the stick is long.", say="“Which object is short? How do you know?”", student="“The ribbon is short. The stick is long.”",
            ell="Hands close together: “short”.", tier2="Hold the real objects.",
            watch="Calling the stick short because it is thin. Response: “Thin is not short. Length is from end to end.”"),
        _gd(intro="In this problem we find the short object.", steps=["Look at the clip and the pencil.", "Find the short one.", "Say: “The clip is short.”"],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="The clip is short: a little from end to end. The pencil goes further, so it is long.", say="“Which is short? How do you know?”", student="“The clip is short. The pencil is long.”",
            ell="Frame: “The ___ is short.”", tier2="Forced choice: “Long or short?”",
            watch="Mixing up the words. Response: hands far apart, “long”; close, “short”. “Show me the clip with your hands.”"),
        _gd(intro="In this problem we sort the straw.", steps=["Hold the straw.", "Long or short?", "Put it in the long box."],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="Sort by length: the straw goes a long way end to end, so it goes in long.", say="“Where does it go? Why?”", student="“The straw is long.”",
            ell="Frame: “It goes in long.”", tier2="Compare the straw with the spoon in the long hoop.",
            watch="Putting it in short. Response: “Finger along it. Is it a lot or a little end to end?”"),
        _gd(intro="In this problem we sort the key.", steps=["Hold the key.", "Long or short?", "Put it in the short box."],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="The key is a little from end to end, so it goes in the short box.", say="“Long or short? How do you know?”", student="“The key is short.”",
            ell="Frame: “It goes in short.”", tier2="Sort real classroom objects next.",
            watch="Not sure. Response: “Show it with your hands. Hands close or far? Short.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the long one.", steps=["Look at both.", "Find the long one.", "Circle it."],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="The snake is long: it goes a long way from end to end.", ell="Frame: “The snake is long.”", tier2="Run a finger along each one.",
            tell="“From end to end.”",
            watch="Circling the worm. Response: “Run your finger along each. Which is long from end to end?”"),
        _gd(intro="In this problem we find the short one.", steps=["Look at the pencil and the crayon.", "Find the short one.", "Circle it."],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="The crayon is short: a little from end to end.", ell="Frame: “The crayon is short.”", tier2="Hold a real pencil and crayon.",
            tell="“Short: a little from end to end.”",
            watch="Circling the pencil. Response: “Finger along each. Which one stops soon?”"),
        _gd(intro="In this problem we sort with lines.", steps=["Look at the train: long.", "Draw a line to long.", "Look at the key: short. Draw a line to short."],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="★★ Sort by length: the train is a lot end to end; the key is a little.", ell="Frame: “The train is long. The key is short.”", tier2="Sort real objects into 2 hoops first.",
            tell="“One line for each object.”",
            watch="Both lines to one box. Response: “Is the key long? Finger along it.”"),
        _gd(intro="In this problem we draw a long worm and a short worm.", steps=["Draw a long worm.", "Draw a short worm.", "Say which is long."],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="★★★ A long worm goes far from end to end; a short worm stops soon.", ell="Frame: “This worm is long. This worm is short.”", tier2="Roll dough worms first.",
            tell="“Long goes far, end to end. Short stops soon.”",
            watch="Two worms the same. Response: “Make one long and one short. Which goes further?”", reveals="Shows long and short by making them. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we point to the long one and the short one.", steps=["Point to the long one.", "Say: “The scarf is long.”", "Point to the short one.", "Say: “The clip is short.”"],
            tools=[{"k": "unitmeasure", "label": "Long and short"}],
            point="Use long and short and say how you know, from end to end.", reveals="Says both stems; stretches a dough worm long. Note who says big or small.",
            ell="Frame: “The ___ is long. The ___ is short.”", tier2="Allow pointing only.",
            watch="Saying big and small. Note it; do not correct during the exit ticket."),
    ],
)
