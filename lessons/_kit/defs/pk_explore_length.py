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
# qw7: each problem's "Measure with units" opens with its own 2 objects (ends lined up), not an empty tool
_LEN = lambda *its: {"k": "unitmeasure", "mode": "length", "label": "Long and short", "items": [{"name": n, "len": l, "color": c} for n, l, c in its]}
attach(L,
    prereq=[
        _gd(intro="In this problem we find the 2 ends of the pencil.", steps=["Find one end: the point.", "Find the other end.", "Circle both ends."], tools=[_LEN(("pencil", 10, "yellow"))],
            point="An object has 2 ends: where it starts and where it stops. Length is from one end to the other.", say="“Show me the 2 ends. Where does it start? Where does it stop?”", ell="Frame: “This is an end.”",
            tier2="Hold a real pencil and touch each end.",
            watch="Circling the middle. Response: “Where does it start? Where does it stop? Those are the ends.”"),
        _gd(intro="In this problem we look at 2 ribbons. The same?", steps=["Look at both ribbons.", "They are the same.", "Circle thumbs up."], tools=[_LEN(("ribbon", 4, "red"), ("ribbon", 4, "red"))],
            point="The same means they match: lay them side by side, the ends line up.", say="“Are these the same or different? How do you know?”", ell="Frame: “They are the same.”",
            tier2="Lay 2 real ribbons side by side.",
            watch="Circling no. Response: “Put them side by side. Do the ends match? The same.”",
            stuck="Gate: if same and different are not secure, match pairs of objects first."),
    ],
    ido=[
        _gd(intro="In this problem we find the long object.", steps=["Run a finger along the ruler.", "Run a finger along the feather.", "Say: “The ruler is long.”"],
            tools=[_LEN(("ruler", 12, "yellow"), ("feather", 2, "blue"))],
            point="Length is from end to end. The ruler goes a long way from end to end.", say="“Which object is long? How do you know?”", student="“The ruler is long.”",
            ell="Hands far apart: “long”.", tier2="Hold a real ruler and a feather.",
            watch="Saying the feather because it is big. Response: “Run your finger along, end to end. Which is long?”"),
        _gd(intro="In this problem we find the long object.", steps=["Run a finger along the clip: short.", "Run a finger along the stick: long.", "Say: “The stick is long.”"],
            tools=[_LEN(("clip", 2, "blue"), ("stick", 11, "brown"))],
            point="Long: a lot from end to end. The stick goes further than the clip.", say="“Which is long? How do you know?”", student="“The stick is long.”",
            ell="Frame: “The ___ is long.”", tier2="Use a real clip and stick.",
            watch="Pointing at the clip. Response: “Finger along each one. Which takes longer to go end to end?”"),
    ],
    wedo=[
        _gd(intro="In this problem we find the short object.", steps=["Look at the stick and the ribbon.", "Find the short one.", "Say: “The ribbon is short.”"],
            tools=[_LEN(("stick", 10, "brown"), ("ribbon", 4, "red"))],
            point="Short: a little from end to end. The ribbon is short; the stick is long.", say="“Which object is short? How do you know?”", student="“The ribbon is short. The stick is long.”",
            ell="Hands close together: “short”.", tier2="Hold the real objects.",
            watch="Calling the stick short because it is thin. Response: “Thin is not short. Length is from end to end.”"),
        _gd(intro="In this problem we find the short object.", steps=["Look at the clip and the pencil.", "Find the short one.", "Say: “The clip is short.”"],
            tools=[_LEN(("clip", 2, "blue"), ("pencil", 9, "yellow"))],
            point="The clip is short: a little from end to end. The pencil goes further, so it is long.", say="“Which is short? How do you know?”", student="“The clip is short. The pencil is long.”",
            ell="Frame: “The ___ is short.”", tier2="Forced choice: “Long or short?”",
            watch="Mixing up the words. Response: hands far apart, “long”; close, “short”. “Show me the clip with your hands.”"),
        _gd(intro="In this problem we sort the straw.", steps=["Hold the straw.", "Long or short?", "Put it in the long box."],
            tools=[_LEN(("straw", 8, "green"), ("spoon", 6, "blue"))],
            point="Sort by length: the straw goes a long way end to end, so it goes in long.", say="“Where does it go? Why?”", student="“The straw is long.”",
            ell="Frame: “It goes in long.”", tier2="Compare the straw with the spoon in the long hoop.",
            watch="Putting it in short. Response: “Finger along it. Is it a lot or a little end to end?”"),
        _gd(intro="In this problem we sort the key.", steps=["Hold the key.", "Long or short?", "Put it in the short box."],
            tools=[_LEN(("key", 3, "yellow"), ("spoon", 6, "blue"), ("straw", 6, "green"))],
            point="The key is a little from end to end, so it goes in the short box.", say="“Long or short? How do you know?”", student="“The key is short.”",
            ell="Frame: “It goes in short.”", tier2="Sort real classroom objects next.",
            watch="Not sure. Response: “Show it with your hands. Hands close or far? Short.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the long one.", steps=["Look at both.", "Find the long one.", "Circle it."],
            tools=[_LEN(("worm", 3, "pink"), ("snake", 10, "green"))],
            point="The snake is long: it goes a long way from end to end.", ell="Frame: “The snake is long.”", tier2="Run a finger along each one.",
            tell="“From end to end.”",
            watch="Circling the worm. Response: “Run your finger along each. Which is long from end to end?”"),
        _gd(intro="In this problem we find the short one.", steps=["Look at the pencil and the crayon.", "Find the short one.", "Circle it."],
            tools=[_LEN(("pencil", 9, "yellow"), ("crayon", 3, "red"))],
            point="The crayon is short: a little from end to end.", ell="Frame: “The crayon is short.”", tier2="Hold a real pencil and crayon.",
            tell="“Short: a little from end to end.”",
            watch="Circling the pencil. Response: “Finger along each. Which one stops soon?”"),
        _gd(intro="In this problem we sort with lines.", steps=["Look at the train: long.", "Draw a line to long.", "Look at the key: short. Draw a line to short."],
            tools=[_LEN(("train", 8, "red"), ("key", 2, "yellow"))],
            point="★★ Sort by length: the train is a lot end to end; the key is a little.", ell="Frame: “The train is long. The key is short.”", tier2="Sort real objects into 2 hoops first.",
            tell="“One line for each object.”",
            watch="Both lines to one box. Response: “Is the key long? Finger along it.”"),
        _gd(intro="In this problem we draw a long worm and a short worm.", steps=["Draw a long worm.", "Draw a short worm.", "Say which is long."],
            tools=[_LEN(("long worm", 9, "pink"), ("short worm", 2, "pink"))],
            point="★★★ A long worm goes far from end to end; a short worm stops soon.", ell="Frame: “This worm is long. This worm is short.”", tier2="Roll dough worms first.",
            tell="“Long goes far, end to end. Short stops soon.”",
            watch="Two worms the same. Response: “Make one long and one short. Which goes further?”", reveals="Shows long and short by making them. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we point to the long one and the short one.", steps=["Point to the long one.", "Say: “The scarf is long.”", "Point to the short one.", "Say: “The clip is short.”"],
            tools=[_LEN(("scarf", 12, "red"), ("clip", 2, "blue"))],
            point="Use long and short and say how you know, from end to end.", reveals="Says both stems; stretches a dough worm long. Note who says big or small.",
            ell="Frame: “The ___ is long. The ___ is short.”", tier2="Allow pointing only.",
            watch="Saying big and small. Note it; do not correct during the exit ticket."),
    ],
)

# ---- qw7 b15 (26 Nov additions): pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sup26(L, cards):
    """cards: {section: [support or (tools, support), ...]}; puts tools first in a note that has none and adds the
    support card at the end of each problem's note."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            tools, sup = c if isinstance(c, tuple) else (None, c)
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


def _ls(a, b, word, real):
    """support card: 2 objects, ends lined up; a = the answer (long or short), b = the other one."""
    return _S([f"Lay a real {real[0]} and a real {real[1]} side by side.", "Line up the ends on one side.", f"Look at the other end: the {a} {'goes further' if word == 'long' else 'stops first'}."],
              ["Draw a line at the lined-up ends.", "Run a finger from end to end on each one.", f"Point to the one that {'goes further' if word == 'long' else 'stops first'}: {word}."],
              f"“Ends together. The {a} {'goes further, so it is long' if word == 'long' else 'stops first, so it is short'}.”", None)


def _sup(card, tools):
    card["tools"] = tools
    return card


_sup26(L, {
    "prereq": [
        _S(["Hold a real pencil.", "Touch the point: one end.", "Touch the eraser: the other end."], ["Put a finger on one end of the pencil.", "Slide to where it stops: the other end.", "Circle both ends."],
           "“Length goes from one end to the other end.”", [_LEN(("pencil", 10, "yellow"))]),
        _S(["Lay 2 real ribbons side by side, ends together.", "Look at the other end: they stop at the same place."], ["Draw a line at both ends of the ribbons.", "The lines match: the same."],
           "“The ends match, so the ribbons are the same.”", [_LEN(("ribbon", 4, "red"), ("ribbon", 4, "red"))]),
    ],
    "ido": [
        _sup(_ls("ruler", "feather", "long", ("ruler", "feather")), [_LEN(("ruler", 12, "yellow"), ("feather", 2, "blue"))]),
        _sup(_ls("stick", "clip", "long", ("stick", "paper clip")), [_LEN(("clip", 2, "blue"), ("stick", 11, "brown"))]),
    ],
    "wedo": [
        _sup(_ls("ribbon", "stick", "short", ("stick", "ribbon")), [_LEN(("stick", 10, "brown"), ("ribbon", 4, "red"))]),
        _sup(_ls("clip", "pencil", "short", ("paper clip", "pencil")), [_LEN(("clip", 2, "blue"), ("pencil", 9, "yellow"))]),
        _S(["Put the spoon in the long hoop.", "Hold the straw next to the spoon, ends together.", "The straw is long too: it goes in the long hoop."], ["Draw a line at the lined-up ends.", "Point to where the straw stops."],
           "“The straw is long, like the spoon, so it goes in the long box.”", [_LEN(("straw", 8, "green"), ("spoon", 6, "blue"))]),
        _S(["Hold the key next to the spoon, ends together.", "The key stops first: short.", "Put it in the short hoop."], ["Draw a line at the lined-up ends.", "Point to where the key stops: very soon."],
           "“The key stops first, so it goes in the short box.”", [_LEN(("key", 3, "yellow"), ("spoon", 6, "blue"), ("straw", 6, "green"))]),
    ],
    "youdo": [
        _sup(_ls("snake", "worm", "long", ("long ribbon (the snake)", "short ribbon (the worm)")), [_LEN(("worm", 3, "pink"), ("snake", 10, "green"))]),
        _sup(_ls("crayon", "pencil", "short", ("pencil", "crayon")), [_LEN(("pencil", 9, "yellow"), ("crayon", 3, "red"))]),
        _S(["Hold a long toy train and a key.", "Put the train in the long hoop and the key in the short hoop."], ["Run a finger from end to end on each one.", "Draw a line from the train to long, from the key to short."],
           "“The train goes a long way from end to end. The key is short.”", [_LEN(("train", 8, "red"), ("key", 2, "yellow"))]),
        _S(["Roll a long dough worm and a short dough worm.", "Lay them side by side, ends together."], ["Draw a dot for the start of each worm.", "Draw one worm far, one worm only a little."],
           "“Long goes a long way from end to end. Short goes only a little.”", [_LEN(("long worm", 9, "pink"), ("short worm", 2, "pink"))]),
    ],
    "exit": [
        _S(["Lay a real scarf and a paper clip side by side, ends together.", "The scarf goes further: long. The clip stops first: short."], ["Run a finger from end to end on each one.", "Point to the long one, then the short one."],
           "“The scarf is long. The clip is short.”", [_LEN(("scarf", 12, "red"), ("clip", 2, "blue"))]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 7."],
          point="The last number we say tells how many: 7.", ell="Frame: “There are 7 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 7, "layout": "scatter"}],
          support=_S(["Put a counter on each of the 7 dots.", "Move each one onto a ten frame as you count."], ["Draw the 7 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 7.”", [{"k": "dotcards", "n": 7}, {"k": "tenframe", "count": 7}])),
    _gd26(intro="In this box we find the pair of shoes.", steps=["Look at the 2 shoes in each box.", "Find 2 shoes that match.", "Circle the 2 red shoes."],
          point="A pair is 2 things that match: 2 red shoes.", ell="Frame: “This is a pair. They match.”", tier2="Match real shoes or socks in pairs.",
          watch="Circling the red and blue shoes. Response: “Do they match? Same color?”", tools=[{"k": "objects", "items": [{"kind": "sock", "n": 1, "color": "red"}, {"kind": "sock", "n": 1, "color": "blue"}, {"kind": "sock", "n": 2, "color": "red"}]}],
          support=_S(["Put out a red and a blue shoe, and 2 red shoes.", "Hold each 2 together: do they match?"], ["Point to each shoe in a box.", "Same color? Circle that box."],
                     "“2 that match make a pair.”", [{"k": "objects", "items": [{"kind": "sock", "n": 1, "color": "red"}, {"kind": "sock", "n": 1, "color": "blue"}, {"kind": "sock", "n": 2, "color": "red"}]}])),
    _gd26(intro="In this box we count the pencils and circle the number.", steps=["Touch each pencil.", "Say one number for each pencil.", "The last number is 7. Circle 7."],
          point="Touch each pencil once. The last number tells how many: 7.", ell="Frame: “There are 7 pencils.”", tier2="Count real pencils out of a pot.",
          watch="Counting a pencil twice and circling 8. Response: “Touch each pencil once.”", tools=[{"k": "counters", "n": 7, "color": "yellow"}, {"k": "numcards", "from": 6, "to": 8}],
          support=_S(["Take 7 pencils out of a pot, one at a time.", "Count each one as it comes out."], ["Check off each pencil as you count.", "Find the card 7."],
                     "“The last number tells how many: 7.”", [{"k": "tenframe", "count": 7}, {"k": "numcards", "from": 6, "to": 8}])),
    _gd26(intro="In this box we find the cat next to the box.", steps=["Look at the cat in each picture.", "Find the cat at the side of the box.", "Circle it."],
          point="Next to means at the side. In means inside.", ell="Frame: “The cat is next to the box.” Stand next to a friend.", tier2="Put a toy in, then next to, a real box.",
          watch="Circling the cat in the box. Response: “Is the cat inside or at the side?”", tools=[{"k": "position", "obj": "teddy", "hide": True}],
          support=_S(["Put a toy cat in a box.", "Move it to the side of the box: next to."], ["Point to the side of the box in each picture.", "Is the cat there? Circle it."],
                     "“The cat is at the side of the box, so it is next to.”", [{"k": "position", "obj": "teddy"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _um(sec, i):
    return [t for t in b.note_tools(L, sec, i) if t["k"] == "unitmeasure"][0]


def _lb(sec, i):
    """length problem: the objects laid side by side, ends lined up (unitmeasure, as on the page), matched end to end
    (planned matchline, lengths mode), then cube trains of the same lengths."""
    u = _um(sec, i); lens = [it["len"] for it in u["items"]]
    return [u, b.ML(lens[0], lens[1], mode="lengths") if len(lens) > 1 else b.CM(lens[0], "cube", "line"), b.CT(*lens)]


def _ls(sec, i):
    u = _um(sec, i); return (b.CT(*[it["len"] for it in u["items"]]), dict(u, units=True))


_SEC = ("prereq", "ido", "wedo", "youdo", "exit")
_B = {s: [_lb(s, i) for i in range(len(L[s]))] for s in _SEC}
_B["wedo"][2] = [_um("wedo", 2), b.SORT(["spoon", "straw"], ["long", "short"], answers=["long", "long"]), b.CT(8, 6)]
_B["wedo"][3] = [_um("wedo", 3), b.SORT(["spoon", "straw", "key"], ["long", "short"], answers=["long", "long", "short"]), b.CT(3, 6, 6)]
_B["youdo"][2] = [_um("youdo", 2), b.SORT(["train", "key"], ["long", "short"], answers=["long", "short"]), b.ML(8, 2, mode="lengths")]
set_best(L, dict(_B, warm=[
    [b.DC(7, "scatter"), b.CM(7, "dot", "scatter"), b.TF(7)],
    [b.OBI(("sock", 1, "red"), ("sock", 1, "blue"), ("sock", 2, "red")), b.ML(1, 1, "shoe", "shoe"), b.SORT(["red and blue", "red and red"], ["a pair", "not a pair"], answers=["not a pair", "a pair"])],
    [b.CM(7, "pencil", "line"), b.TF(7), b.NC(6, 8)],
    [b.POS("teddy"), b.PS("table", [["cat", "next to", "box"]], ask="next to")],
]))
set_support_tools(L, dict({s: [_ls(s, i) for i in range(len(L[s]))] for s in _SEC}, warm=[
    (b.CM(7, "dot", "scatter"), b.TF(7)), (b.OBI(("sock", 1, "red"), ("sock", 1, "blue"), ("sock", 2, "red")), b.ML(1, 1, "shoe", "shoe")), (b.CM(7, "pencil", "line"), b.NC(6, 8)),
    (b.PS("table", [["cat", "in", "box"], ["cat", "next to", "box"]], ask="next to", hide=False), b.POS("teddy")),
]))


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'dotcards', 'n': 7, 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the pair of shoes.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom pair (2 red shoes)', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 1, 'color': 'red'}, {'kind': 'sock', 'n': 1, 'color': 'blue'}, {'kind': 'sock', 'n': 2, 'color': 'red'}]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many pencils.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'countmat', 'n': 7, 'kind': 'pencil', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the cat next to the box.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the cat is next to the box)', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the 2 ends of the pencil.', correct_when='Points to a circle at each end (the point and the eraser)', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'pencil', 'len': 10, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are they the same?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes (thumb up): the 2 ribbons are the same', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'ribbon', 'len': 4, 'color': 'red'}, {'name': 'ribbon', 'len': 4, 'color': 'red'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the object that is long.', correct_when='Points to the ruler. “The ruler is long.”', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'ruler', 'len': 12, 'color': 'yellow'}, {'name': 'feather', 'len': 2, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the object that is long.', correct_when='Points to the stick. “The stick is long.”', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'clip', 'len': 2, 'color': 'blue'}, {'name': 'stick', 'len': 11, 'color': 'brown'}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the object that is short.', correct_when='Points to the ribbon. “The ribbon is short. The stick is long.”', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'stick', 'len': 10, 'color': 'brown'}, {'name': 'ribbon', 'len': 4, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the object that is short.', correct_when='Points to the clip. “The clip is short. The pencil is long.”', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'clip', 'len': 2, 'color': 'blue'}, {'name': 'pencil', 'len': 9, 'color': 'yellow'}]}),
        dict(mode='sort', prompt='Put the straw in its group.', groups={'long': ['straw'], 'short': []}, correct_when='Puts or points the straw to long.', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'straw', 'len': 8, 'color': 'green'}, {'name': 'spoon', 'len': 6, 'color': 'blue'}]}),
        dict(mode='sort', prompt='Put the key in its group.', groups={'long': [], 'short': ['key']}, correct_when='Puts or points the key to short.', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'key', 'len': 3, 'color': 'yellow'}, {'name': 'spoon', 'len': 6, 'color': 'blue'}, {'name': 'straw', 'len': 6, 'color': 'green'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the long one.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the snake (the bottom one)', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'worm', 'len': 3, 'color': 'pink'}, {'name': 'snake', 'len': 10, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the short one.', correct_when='Points to the crayon', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'pencil', 'len': 9, 'color': 'yellow'}, {'name': 'crayon', 'len': 3, 'color': 'red'}]}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['train', 'long'], ['key', 'short']], correct_when='Moves or points each one to its match: train to long; key to short', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'train', 'len': 8, 'color': 'red'}, {'name': 'key', 'len': 2, 'color': 'yellow'}]}),
        dict(mode='build', prompt='Use cubes to show a long worm and a short worm.', correct_when='Builds it: one long worm and one short worm drawn', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'long worm', 'len': 9, 'color': 'pink'}, {'name': 'short worm', 'len': 2, 'color': 'pink'}]}),
    ],
    "exit": [
        dict(mode='say', prompt='Point to the short one.', frame='The scarf is long. The clip is ___.', correct_when='Points to it and says it (or points while the adult says it): “The scarf is long. The clip is short.” Then makes a dough worm long.', tool={'k': 'unitmeasure', 'mode': 'length', 'label': 'Long and short', 'items': [{'name': 'scarf', 'len': 12, 'color': 'red'}, {'name': 'clip', 'len': 2, 'color': 'blue'}]}),
    ],
})
