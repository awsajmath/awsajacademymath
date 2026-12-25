"""PK4 · Composition of 1, 2 and 3 (Block 3 Step 6).
Sources: WRM Reception Autumn Block 3 (It's me 1, 2, 3!) Step 6: the teaching slides (How many horses could go in
each field? 2 horses, then 3; How many beanbags could each child have? "___ is made up of ___ and ___."; a small world
scene with 2 fields), the step page (notes and guidance, key questions, sentence stems, adult-led activities: shake and
drop double-sided counters, hidden items shown on fingers, dominoes with 1, 2 or 3 spots) and its Guide D teaching
guide. Horses are drawn as sheep; all pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, one, row, field, fields, hoop, two_plates, dplate, numcards, train, guide,
                         WARM_GUIDE, attach, RED, YEL, A)

CNT = lambda cols, s=80: row(["counter"] * len(cols), s=s, col=cols, gap=20)

L = dict(
    id="PK_Composition_of_1_2_and_3", warm_h=30, check_h=46,
    tools=["counters", "partwhole", "tenframe", "fingers"],
    grade="PK4",
    title="Composition of 1, 2 and 3",
    ican="I can see the parts of 2 and 3.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Autumn Block 3 · Step 6",
    student_intro="In this lesson we will find the parts that make 2 and 3.",
    warm4=[
        dict(q=f'<p>Circle the plate with more.</p>{V(two_plates(3, 1, kind="apple", s=56, pw=170))}',
             a="the plate with 3 apples (left)", slide="Circle the plate with more.", strand="Compare amounts", when="last month"),
        dict(q=f'<p>Circle the small teddy.</p>{V(side(one("teddy", 150), one("teddy", 80), gap=60, valign="bottom"))}',
             a="the teddy on the right", slide="Circle the small teddy.", strand="Size", when="last month"),
    ],
    prereq=[
        dict(q=f'Touch and count the cubes.{V(train([RED, RED, RED], s=80))}', a="3", slide="Touch and count the cubes."),
        dict(q=f'How many dots? Show me on your fingers.{V(dplate(2, s=150))}', a="2 (shows 2 fingers)", slide="How many dots? Show me on your fingers."),
    ],
    intro=dict(
        vocab=[("part", "one of the groups"), ("whole", "all of them together"), ("in all", "count all of them")],
        svg=fields(2, 1, s=60),
        rule="3 is made up of 2 and 1.",
        stem="___ is made up of ___ and ___.",
    ),
    ido=[
        dict(prompt="2 sheep. How many could go in each field?", svg=fields(1, 1, s=70),
             a="1 and 1. “2 is made up of 1 and 1.”",
             notes="Use 2 toy animals and 2 fields (paper or hoops). Count the whole first: 1, 2. Put 1 in each field. "
                   "SAY: 'There is 1 here and 1 there, so there must be 2 in all. 2 is made up of 1 and 1.' Then move one: 2 and 0."),
        dict(prompt="3 sheep. How many could go in each field?", svg=fields(2, 1, s=70),
             a="2 and 1. “3 is made up of 2 and 1.”",
             notes="Count 3 sheep. Put 2 in one field and 1 in the other. SAY: '3 is made up of 2 and 1.' Count them all again: 'Still 3 in all.' "
                   "Move 1 sheep across: '1 and 2. Still 3.'"),
    ],
    wedo=[
        dict(prompt="All 3 sheep go in 1 field. How many in the other field?", svg=fields(3, 0, s=66),
             a="3 and 0. “3 is made up of 3 and 0.”",
             notes="A child moves all the sheep into one field. ASK: 'How many here? How many there?' (3 and none.) "
                   "SAY: 'None is a part too. 3 is made up of 3 and 0.'"),
        dict(prompt="3 beanbags. How many could each hoop have?", svg=side(hoop(1, w=230, h=130), hoop(2, w=230, h=130), gap=40),
             a="1 and 2. “3 is made up of 1 and 2.”",
             notes="2 children each stand by a hoop. Another child throws 3 beanbags into the hoops. Count each hoop, then all: 'Still 3.' "
                   "All say: '3 is made up of 1 and 2.' Repeat: find another way."),
        dict(prompt="Shake and drop 3 counters. How many red? How many yellow?", svg=CNT([RED, YEL, YEL], s=100),
             a="1 red and 2 yellow. “3 is made up of 1 and 2.”",
             notes="Each child shakes 3 double-sided counters in their hands and drops them. ASK: 'How many are red? How many are yellow?' "
                   "Count all: 'Still 3.' ASK: 'Can you get all red?' (3 and 0.)"),
        dict(prompt="3 children. Give 1 apple to each child.",
             svg=stack(row(["childlight", "childdark", "childmedium"], s=110, gap=60), row(["apple"] * 3, s=80, gap=90), gap=40),
             a="3 is made up of 1 and 1 and 1",
             notes="Show 3 apples. Give 1 apple to each of 3 children. SAY: '1 and 1 and 1. 3 is made up of 1 and 1 and 1.' "
                   "Count all the apples: 'Still 3 in all.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Draw 3 sheep in the 2 fields.", svg=fields(0, 0, w=300, h=125),
             a="any split of 3: 1 and 2, 2 and 1, 3 and 0 or 0 and 3"),
        dict(stars=1, prompt="Count all the apples. Circle the number.", svg=stack(two_plates(1, 2, kind="apple", s=56, pw=160), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24),
             a="3"),
        dict(stars=2, wide=True, prompt="Color the counters red and yellow.", svg=row(["ring"] * 3, s=70, gap=40),
             a="any split of 3 into red and yellow, e.g. 2 red and 1 yellow"),
        dict(stars=3, prompt="Show 3 a different way. Draw the dots.", svg=side(A.plate([], s=150), A.plate([], s=150), gap=40, write=True),
             a="a different split of 3 from the ★★ problem, e.g. 1 and 2"),
    ],
    exit=[
        dict(wide=True, prompt="Draw 3 dots in the 2 hoops.", svg=side(hoop(0, w=250, h=140), hoop(0, w=250, h=140), gap=50), work="",
             a="any split, e.g. 1 dot and 2 dots: “3 is made up of 1 and 2.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 3 · Step 6 · Composition of 1, 2 and 3"
L["guide_url"] = "https://drive.google.com/file/d/1J-35ZtSpFFBl8IlW-GhgQJpwkVJwVhAg/view"
L["guide"] = guide(
    one_line="A whole (2 or 3) is made up of smaller parts, in different ways. Children say: “3 is made up of 1 and 2.”",
    dnm="count the whole again after you move a part: it is still 3.",
    model="2 fields (or 2 hoops) and real animals or beanbags; move one across to find a new way.",
    avoid="Plus and equals signs. Numbers past 3. Talking about a part as the whole.",
    rotate="compare amounts, size",
    check=["Touch and count 3 cubes.", "See 2 dots and show 2 fingers."],
    gate="if a child cannot count 3 objects reliably, count real objects one by one and match to fingers first.",
    words=["<b>part</b> = one of the groups", "<b>whole</b> = all of them together", "<b>in all</b> = count all of them"],
    tw=["“How many in each field?”", "“How many in all?”", "“Can you find another way?”"],
    routine="Count the whole, split it into 2 groups, say the stem, move one, count the whole again.",
    ido_route=["2 sheep in 2 fields: 1 and 1, then 2 and 0.", "3 sheep: 2 and 1, then 1 and 2."],
    ido_watch=["<b>New way, new total:</b> “Count them all again. Still 3.”"],
    wedo="All 3 in one field (3 and 0), beanbags in 2 hoops, shake and drop counters, then 1 apple for each of 3 children.",
    wedo_watch=["<b>Says a part, not the whole:</b> “That is one part. How many in all?”"],
    youdo="Read each prompt aloud. Counters (red and yellow) and toy animals on the tables. Check every child's first ★ problem.",
    skip="Protect: put 3 in 2 fields. Leave the new way (★★★) until 1 split of 3 is secure.",
    exit_items=["Child puts 3 cubes in 2 hoops and says: “3 is made up of ___ and ___.”", "“Now make 3 a different way. Is it still 3 in all?” (yes)"],
    showcall="Show 2 and 1, then 1 and 2. “Are they both 3? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“___ is made up of ___ and ___.” “There is ___ here and ___ there, so there must be ___ in all.”",
    support="Real animals and 2 paper fields; count the whole again after each move.",
    resources="WRM Reception Autumn Block 3 Step 6 slides and adult-led ideas (a small world scene with 2 fields, shake and drop counters, hidden items, dominoes). "
              "Get ready: toy animals and 2 paper fields, 2 hoops, beanbags, double-sided counters, cubes, dominoes.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find the parts that make 2 and 3.",
                       point="A whole is made up of parts.",
                       ell="Pre-teach 3 words: part (one hand), whole (both hands together), in all (sweep over all).",
                       student="“___ is made up of ___ and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects in 2 hoops; count the whole every time.")
PW = lambda w, a, b: [{"k": "partwhole", "whole": w, "parts": [a, b]}, {"k": "counters", "n": w, "color": "red"}]
attach(L, {
    "prereq": [
        _gd(intro="Here are some cubes. Touch and count.", steps=["Touch each cube.", "Count: 1, 2, 3.", "Say: “3.”"],
            tools=[{"k": "counters", "n": 3, "color": "red"}], point="Count 3: one touch, one number. The last number is how many.", ell="Count together: 1, 2, 3.",
            tier2="Move each cube as you count.", watch="Counting a cube twice. Response: “One touch, one number. Move it as you count.”", say="“How many cubes? How do you know?”"),
        _gd(intro="Look at the plate. How many dots?", steps=["Look at the dots.", "Say how many: 2.", "Show 2 fingers."],
            tools=[{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}], point="We can see 2 at a glance. Show it on fingers: 1 finger for each dot.", ell="Frame: “There are 2 dots.”",
            tier2="Count the dots to check.", watch="Showing 3 fingers. Response: “Look again. Put 1 finger on each dot.”",
            stuck="Gate: if a child cannot count 3 objects, count real objects and match to fingers first.", say="“How many dots? Show me on your fingers. How do you know?”"),
    ],
    "ido": [
        _gd(intro="There are 2 sheep and 2 fields.", steps=["Count the whole: 2.", "Put 1 in each field.", "Say: “2 is made up of 1 and 1.”"],
            tools=PW(2, 1, 1), point="2 is made up of 1 and 1. Each field has a part; both fields together are the whole.", say="“How many in each field? How many in all?”", student="“2 is made up of 1 and 1.”",
            ell="One hand for each part, both hands for the whole.", tier2="Real animals in 2 hoops.",
            watch="Saying 1 for the whole. Response: “That is one part. The whole is both fields. How many in all?”"),
        _gd(intro="There are 3 sheep and 2 fields.", steps=["Count the whole: 3.", "Put 2 here and 1 there.", "Say: “3 is made up of 2 and 1.”", "Count all again: 3."],
            tools=PW(3, 2, 1), point="3 is made up of 2 and 1. The sheep moved, but the whole is still 3.", say="“How many in all? How do you know?”", student="“3 is made up of 2 and 1.”",
            ell="Frame: “___ is made up of ___ and ___.”", tier2="Move the animals by hand.",
            watch="Thinking a new split is a new total. Response: “Did any sheep go away? Count them all again. Still 3.”"),
    ],
    "wedo": [
        _gd(intro="All 3 sheep go in 1 field.", steps=["Count this field: 3.", "Count the other field: none.", "Say: “3 is made up of 3 and 0.”"],
            tools=PW(3, 3, 0), point="None is a part too. 3 and 0 make 3: one field has all the sheep, the other has none.", say="“How many in this field? Is it still a part? Why?”", student="“3 is made up of 3 and 0.”",
            ell="Show an empty hand: “none.”", tier2="Point to the empty field and say “none”.",
            watch="Missing the empty part. Response: “How many here? None. That is a part too, with 0 sheep.”"),
        _gd(intro="There are 3 beanbags and 2 hoops.", steps=["Throw the beanbags in.", "Count each hoop.", "Count all: 3.", "Say the stem."],
            tools=PW(3, 1, 2), point="Same whole, new parts: 1 and 2 also make 3.", say="“Can you find another way? Is it still 3? How do you know?”", student="“3 is made up of 1 and 2.”",
            ell="Partners say the frame together.", tier2="Place the beanbags by hand.",
            watch="Counting only one hoop. Response: “That is one part. How many in all?”"),
        _gd(intro="Shake and drop 3 counters.", steps=["Shake and drop.", "Count the red: 1.", "Count the yellow: 2.", "Say: “3 is made up of 1 and 2.”"],
            tools=PW(3, 1, 2), point="The colors show the parts of 3: 1 red and 2 yellow. All the counters are the whole.", say="“How many red? How many yellow? How many in all?”", student="“3 is made up of 1 and 2.”",
            ell="Name the colors first: red, yellow.", tier2="Sort the counters into 2 lines.",
            watch="Recounting all as red. Response: “Only the red ones are that part. How many red?”"),
        _gd(intro="There are 3 children. Each one gets 1 apple.", steps=["Give 1 apple to each child.", "Count: 1 and 1 and 1.", "Say: “3 is made up of 1 and 1 and 1.”"],
            tools=[{"k": "partwhole", "whole": 3, "parts": [1, 1, 1]}, {"k": "counters", "n": 3, "color": "red"}], point="3 can have 3 parts: 1 and 1 and 1. Each child is a part; all the apples are the whole.", say="“How many apples in all? How do you know?”",
            student="“3 is made up of 1 and 1 and 1.”", ell="Point to each child: “1 and 1 and 1.”", tier2="Act it out with real apples.",
            watch="Saying 1 for the whole. Response: “1 is one child's part. Count all the apples: 3.”"),
    ],
    "youdo": [
        _gd(intro="There are 3 sheep. Draw them in 2 fields.", steps=["Draw some sheep in the first field.", "Draw the rest in the next field.", "Count all: 3."],
            tools=PW(3, 2, 1), point="Split 3 into 2 parts. Any split works if there are 3 sheep in all.", ell="Frame: “3 is made up of ___ and ___.”", tier2="Draw dots for sheep; use counters first.",
            tell="“3 sheep in all. Count them at the end.”", watch="Drawing 3 in each field. Response: “The whole is 3 sheep. Count them all.”"),
        _gd(intro="Here are 2 plates of apples. How many in all?", steps=["Count this plate: 1.", "Count that plate: 2.", "Count all: 3. Circle 3."],
            tools=PW(3, 1, 2), point="The whole is both parts together: 1 and 2 make 3.", ell="Frame: “There is 1 here and 2 there, so there are 3.”", tier2="Put a counter on each apple.",
            tell="“Count all the apples.”", watch="Circling 2. Response: “That is one plate, one part. How many in all?”"),
        _gd(intro="Here are 3 counters. Color them red and yellow.", steps=["Color some red.", "Color the rest yellow.", "Say: “3 is made up of ___ and ___.”"],
            tools=PW(3, 2, 1), point="★★ Make your own split of 3: each color is a part.", ell="Frame: “2 red and 1 yellow.”", tier2="Shake and drop real counters, then copy.",
            tell="“Use 2 colors.”", watch="Coloring all one color. Response: “That is 3 and 0. Can you use 2 colors to make 2 parts?”"),
        _gd(intro="Show 3 a different way.", steps=["Draw some dots on 1 plate.", "Draw the rest on the next plate.", "Count all: 3."],
            tools=PW(3, 1, 2), point="★★★ Same whole, a new way: a new split, still 3 in all.", ell="Frame: “3 is made up of ___ and ___.”", tier2="Use 3 counters on 2 paper plates.",
            tell="“3 dots in all.”", watch="Drawing 3 on each plate. Response: “3 is the whole. Count all the dots.”",
            reveals="Finds a second split of 3. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Here are 2 hoops. Draw 3 dots in them.", steps=["Draw 3 dots in the hoops.", "Say: “3 is made up of ___ and ___.”", "With real cubes: make a new way. Still 3?"],
            tools=PW(3, 1, 2), point="Split 3 and say the stem; the whole stays 3 when the parts change.", reveals="Splits 3 and uses the stem; knows a new way is still 3. Note who recounts.",
            ell="Frame: “3 is made up of ___ and ___.”", tier2="Allow real cubes.",
            watch="Saying a part as the whole. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(3), _E[1], w.count("chick", 3, [1, 2, 3], when="last week"), _E[0]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(tools, support), ...]}; adds tools at the top (if the note has none) and the support card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


PWT = lambda w, *parts: {"k": "partwhole", "whole": w, "parts": list(parts)}
DC = lambda *parts: {"k": "dotcards", "n": sum(parts), "layout": "line", "parts": list(parts)}
_add26(L, {
    "prereq": [
        (None, _S(["Line up 3 cubes.", "Move each cube as you count: 1, 2, 3."], ["Draw 3 dots.", "Check off each dot as you count."], "“One touch, one number. The last number is 3.”",
                  [{"k": "counters", "n": 3, "color": "red"}, {"k": "fingers", "n": 3}])),
        (None, _S(["Flash a plate with 2 dots.", "Show 1 finger for each dot: 2."], ["Draw the 2 dots.", "Draw a finger under each dot."], "“I can see 2. 2 fingers.”",
                  [{"k": "dotcards", "n": 2, "flash": 1.5}, {"k": "fingers", "n": 2}])),
    ],
    "ido": [
        (None, _S(["Put 2 toy sheep and 2 paper fields on the table.", "Put 1 sheep in each field.", "Count all: 2."], ["Draw 2 fields with 1 dot in each.", "Count all the dots: 2."],
                  "“1 here and 1 there. 2 is made up of 1 and 1.”", [PWT(2, 1, 1), DC(1, 1)])),
        (None, _S(["Put 3 toy sheep in 2 fields: 2 and 1.", "Move 1 sheep across: 1 and 2.", "Count all again: still 3."], ["Draw 2 dots and 1 dot.", "Loop each part. Count all: 3."],
                  "“3 is made up of 2 and 1. Still 3 in all.”", [PWT(3, 2, 1), DC(2, 1)])),
    ],
    "wedo": [
        (None, _S(["Put all 3 sheep in one field.", "Point to the empty field: none, 0."], ["Draw 3 dots in one field.", "Write 0 under the empty field."],
                  "“3 and 0. 3 is made up of 3 and 0.”", [PWT(3, 3, 0), DC(3)])),
        (None, _S(["Throw 3 beanbags into 2 hoops.", "Count each hoop: 1 and 2.", "Count all: 3."], ["Draw 2 hoops: 1 dot and 2 dots.", "Count all the dots: 3."],
                  "“3 is made up of 1 and 2.”", [PWT(3, 1, 2), DC(1, 2)])),
        (None, _S(["Shake 3 two-color counters and drop them.", "Put the red in one line and the yellow in another."], ["Color 1 dot red and 2 dots yellow.", "Count all: 3."],
                  "“1 red and 2 yellow. 3 is made up of 1 and 2.”", [PWT(3, 1, 2), DC(1, 2), {"k": "counters", "n": 3, "color": "red"}])),
        (None, _S(["Give 1 apple to each of 3 children.", "Count the apples: 1 and 1 and 1, 3."], ["Draw 3 children with 1 dot each.", "Count all the dots: 3."],
                  "“3 is made up of 1 and 1 and 1.”", [PWT(3, 1, 1, 1), {"k": "objects", "kind": "apple", "n": 3, "color": "red"}])),
    ],
    "youdo": [
        (None, _S(["Put 3 counters in 2 paper fields.", "Count all: 3."], ["Draw a dot for each sheep.", "Count all the dots: 3."],
                  "“Any way works. There are 3 sheep in all.”", [PWT(3, 2, 1), PWT(3, 3, 0)])),
        (None, _S(["Put 1 counter and 2 counters on 2 plates.", "Count all: 1, 2, 3."], ["Draw 1 dot and 2 dots.", "Count all the dots: 3."],
                  "“1 and 2 make 3 in all.”", [PWT(3, 1, 2), DC(1, 2)])),
        (None, _S(["Shake and drop 3 two-color counters.", "Copy the colors onto the circles."], ["Color some red and the rest yellow.", "Count each color, then all: 3."],
                  "“Each color is a part. 3 is the whole.”", [PWT(3, 2, 1), DC(2, 1)])),
        (None, _S(["Put 3 counters on 2 paper plates.", "Move one across to make a new way."], ["Draw dots on the plates: a new split.", "Count all: 3."],
                  "“A new way. Still 3 in all.”", [PWT(3, 1, 2), PWT(3, 0, 3)])),
    ],
    "exit": [
        (None, _S(["Give the child 3 cubes and 2 hoops.", "Put the cubes in. Count each hoop, then all.", "Move one: still 3."], ["Draw 2 hoops.", "Draw the cubes in them. Count all: 3."],
                  "“3 is made up of ___ and ___.”", [PWT(3, 1, 2), DC(1, 2)])),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1, 2, 3.", "Say 3."],
        point="One number for each finger. The last number is how many: 3.", ell="Frame: “There are 3 fingers.”", tier2="Show 3 fingers and count them together.",
        watch="Counting a finger twice. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 3, "hide": True}],
        support=_S(["Hold up 3 fingers.", "Touch each one and count: 1, 2, 3."], ["Draw 3 dots.", "Check off each dot as you count."],
                   "“The last number tells how many: 3.”", [{"k": "fingers", "n": 3}, {"k": "dotcards", "n": 3}])),
    _gd(intro="In this box we find the small teddy.", steps=["Look at both teddies.", "Find the one that takes less space.", "Circle it."],
        point="Small takes up less space than big.", ell="Frame: “This teddy is small.” Hands close for “small”.", tier2="Hold a big and a small teddy.",
        watch="Circling the big teddy. Response: “Which one is small?”", tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "teddy", "n": 1, "color": "brown", "size": "small"}]}],
        support=_S(["Stand a big and a small teddy side by side.", "Touch the one that takes less space."], ["Draw around both teddies.", "Point to the smaller drawing."],
                   "“The small teddy takes up less space.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "teddy", "n": 1, "color": "brown", "size": "small"}]}])),
    _gd(intro="In this box we count the chicks.", steps=["Touch each chick.", "Count: 1, 2, 3.", "Circle 3."],
        point="One number for each chick. The last number is how many: 3.", ell="Frame: “There are 3 chicks.”", tier2="Put a counter on each chick.",
        watch="Counting a chick twice. Response: “Touch each chick once.”", tools=[{"k": "counters", "n": 3, "color": "yellow"}],
        support=_S(["Put a counter on each chick.", "Move each one as you count: 1, 2, 3."], ["Draw 3 dots.", "Check off each dot as you count."],
                   "“The last number tells how many: 3.”", [{"k": "counters", "n": 3, "color": "yellow"}, {"k": "numcards", "from": 1, "to": 3}])),
    _gd(intro="In this box we find the plate with more.", steps=["Count each plate: 3 and 1.", "Find the plate with a bigger number.", "Circle the plate with 3."],
        point="More means a bigger number. Match the apples one to one: the plate with some left over has more.", ell="Frame: “3 is more than 1.”", tier2="Line up counters for each plate.",
        watch="Circling the plate with 1. Response: “Which plate has some left over?”", tools=[{"k": "compare", "a": 3, "b": 1}],
        support=_S(["Put 3 counters in one row and 1 under it.", "Match one to one: 2 are left over."], ["Draw lines to match the apples.", "Circle the plate with some left over."],
                   "“3 is more than 1.”", [{"k": "compare", "a": 3, "b": 1}, {"k": "objects", "kind": "apple", "n": 4, "color": "red"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_M = lambda w, p, **k: b.MAT(w, p, **k)
_P = lambda w, p, **k: b.PW(w, p, **k)
_DL = lambda w, p: b.DC(w, "line", parts=list(p))
set_best(L, {
    "warm": [
        [b.FG(3, hide=True), b.DC(3, "dice"), b.FD(3, "fingers")],
        [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "teddy", "n": 1, "color": "brown", "size": "small"}]}, b.UM(("big teddy", 6, "brown"), ("small teddy", 3, "brown"), mode="height")],
        [b.CM(3, "counter", "line"), b.CN(3, color="yellow"), b.NC(1, 3)],
        [b.ML(3, 1, "apple", "apple"), b.CMP(3, 1), b.CT(3, 1)],
    ],
    "prereq": [
        [b.CM(3, "cube", "line"), b.CT(3), b.FG(3)],
        [b.FD(2, "dice"), b.DC(2, flash=1.5), b.FG(2)],
    ],
    "ido": [
        [_M(2, [1, 1], kind="sheep"), _P(2, [1, 1]), _DL(2, [1, 1])],
        [_M(3, [2, 1], kind="sheep"), _P(3, [2, 1]), _DL(3, [2, 1])],
    ],
    "wedo": [
        [_M(3, [3, 0], kind="sheep"), _P(3, [3, 0]), b.FV(3)],
        [_M(3, [1, 2], kind="beanbag"), _P(3, [1, 2]), _DL(3, [1, 2])],
        [b.CN(3), _P(3, [1, 2]), b.FV(1, 2)],
        [b.SH(3, 3, "apple"), _P(3, [1, 1, 1]), b.OB("apple", 3, "red")],
    ],
    "youdo": [
        [_M(3, [2, 1], kind="sheep"), _P(3, [2, 1]), _P(3, [3, 0])],
        [_P(3, [1, 2]), b.FV(1, 2), _M(3, [1, 2], kind="apple", start="parts")],
        [b.CN(3), _P(3, [2, 1]), _DL(3, [2, 1])],
        [_M(3, [1, 2]), _P(3, [1, 2]), _P(3, [0, 3])],
    ],
    "exit": [
        [_M(3, [1, 2], kind="cube"), _P(3, [1, 2]), b.CT(1, 2)],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(3), b.DC(3, "dice")),
             ({"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "teddy", "n": 1, "color": "brown", "size": "small"}]}, b.UM(("big teddy", 6, "brown"), ("small teddy", 3, "brown"), mode="height")),
             (b.CN(3, color="yellow"), b.NC(1, 3)), (b.ML(3, 1, "counter", "counter"), b.ML(3, 1, "apple", "apple"))],
    "prereq": [(b.CM(3, "cube", "line"), b.FG(3)), (b.FD(2, "dice"), b.FG(2))],
    "ido": [(_M(2, [1, 1], kind="sheep"), _DL(2, [1, 1])), (_M(3, [2, 1], kind="sheep"), _DL(3, [2, 1]))],
    "wedo": [(_M(3, [3, 0], kind="sheep"), b.FV(3)), (_M(3, [1, 2], kind="beanbag"), _DL(3, [1, 2])), (b.CN(3), _DL(3, [1, 2])), (b.SH(3, 3, "apple"), b.OB("apple", 3, "red"))],
    "youdo": [(_M(3, [2, 1]), [_P(3, [2, 1]), _P(3, [3, 0])]), (_M(3, [1, 2], kind="apple", start="parts"), _DL(3, [1, 2])), (b.CN(3), _DL(3, [2, 1])), (_M(3, [1, 2]), [_P(3, [1, 2]), _P(3, [0, 3])])],
    "exit": [(_M(3, [1, 2], kind="cube"), _DL(3, [1, 2]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 3, 'hide': True}),
        dict(mode='point', prompt='Point to the small teddy.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the teddy on the right', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many chicks.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'countmat', 'n': 3, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the plate with more.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the plate with 3 apples (left)', tool={'k': 'matchline', 'a': 3, 'b': 1, 'kind_a': 'apple', 'kind_b': 'apple'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to and count the cubes.', correct_when='Points to 3', tool={'k': 'countmat', 'n': 3, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 (shows 2 fingers)', tool={'k': 'dotcards', 'n': 2, 'flash': 1.5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 and 1. “2 is made up of 1 and 1.”', tool={'k': 'partmat', 'whole': 2, 'parts': [1, 1], 'start': 'whole', 'kind': 'sheep'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 and 1. “3 is made up of 2 and 1.”', tool={'k': 'partmat', 'whole': 3, 'parts': [2, 1], 'start': 'whole', 'kind': 'sheep'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 and 0. “3 is made up of 3 and 0.”', tool={'k': 'partmat', 'whole': 3, 'parts': [3, 0], 'start': 'whole', 'kind': 'sheep'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 and 2. “3 is made up of 1 and 2.”', tool={'k': 'partmat', 'whole': 3, 'parts': [1, 2], 'start': 'whole', 'kind': 'beanbag'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 red and 2 yellow. “3 is made up of 1 and 2.”', tool={'k': 'counters', 'n': 3}),
        dict(mode='build', prompt='Give 1 apple to each child.', correct_when='Builds it: 3 is made up of 1 and 1 and 1', tool={'k': 'sharemat', 'n': 3, 'groups': 3, 'kind': 'apple'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 3 counters in the 2 fields.', correct_when='Builds it: any split of 3: 1 and 2, 2 and 1, 3 and 0 or 0 and 3', tool={'k': 'partmat', 'whole': 3, 'parts': [2, 1], 'start': 'whole', 'kind': 'sheep'}),
        dict(mode='point', prompt='Point to the number that shows how many apples.', correct_when='Points to the 3 card: 1 and 2 make 3', tool={'k': 'partwhole', 'whole': 3, 'parts': [1, 2]}),
        dict(mode='build', prompt='Show 3 counters as a red part and a yellow part.', correct_when='Builds it: any split of 3 into red and yellow, e.g. 2 red and 1 yellow', tool={'k': 'counters', 'n': 3}),
        dict(mode='build', prompt='Show 3 a different way.', correct_when='Builds it: a different split of 3 from the ★★ problem, e.g. 1 and 2', tool={'k': 'partmat', 'whole': 3, 'parts': [1, 2], 'start': 'whole'}),
    ],
    "exit": [
        dict(mode='build', prompt='Put 3 cubes in the 2 hoops.', correct_when='Builds it: any split, e.g. “3 is made up of 1 and 2.”', tool={'k': 'partmat', 'whole': 3, 'parts': [1, 2], 'start': 'whole', 'kind': 'cube'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
import svg  # noqa: E402
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402
_BLUE = "#2f6fd1"


def _counted(pic, xs, labels, fs=30):
    """the picture with numbers under it (x centers xs); a None label is a dashed ? box: the step children do."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    for x, t in zip(xs, labels):
        if t is None:
            body += (f'<rect x="{x-22}" y="{h+6}" width="44" height="44" rx="8" fill="white" stroke="{_BLUE}" stroke-width="3" stroke-dasharray="7 5"/>'
                     f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{_BLUE}" text-anchor="middle">?</text>')
        else:
            body += f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{_BLUE}" text-anchor="middle">{t}</text>'
    return svg._svg(w, h + 56, body)


# decision 7: a partly worked We Do 1 (the I Do type): 3 sheep are in 2 fields and the first field is counted (1); children count the other field
add_problem(L, "wedo", dict(prompt="3 sheep. How many are in each field?", svg=_counted(fields(1, 2, s=70), [119, 238 + 30 + 119], ["1", None]),
                            a="1 and 2. “3 is made up of 1 and 2.”",
                            notes="Partly worked: the 3 sheep are in 2 fields and the first field is counted: 1. Children count the other field. "
                                  "SAY: '1 sheep here. How many there?' (2) All say: '3 is made up of 1 and 2.'"),
            dict(intro="In this problem we finish the last step.", point="The whole is 3 sheep. 1 is in this field. Count the other field: 2. 3 is made up of 1 and 2.",
                 steps=["The whole is 3 sheep.", "This field is counted: 1.", "Children count the other field: 2."],
                 say="“1 sheep here. How many there? What is 3 made up of?”", student="“3 is made up of 1 and 2.”",
                 ell="Frame: “3 is made up of ___ and ___.”", tier2="Put 3 toy animals in 2 paper fields: 1 and 2. Count each field.",
                 watch="Saying 3 (counts the whole). Response: “3 is the whole. Count only that field: 2.”",
                 stuck="Reteach the prerequisite: count to 3: touch each one once and say one number for each. The last number is how many.",
                 tools=[PWT(3, 1, 2), DC(1, 2)]),
            _S(["Put 3 toy sheep in 2 paper fields: 1 and 2.", "Count each field.", "Count all: still 3."], ["Draw 1 dot and 2 dots.", "Loop each part. Count all: 3."],
               "“1 here and 2 there. 3 is made up of 1 and 2.”", [PWT(3, 1, 2), DC(1, 2)]),
            best=[_M(3, [1, 2], kind="sheep"), _P(3, [1, 2]), _DL(3, [1, 2])], tools=(_M(3, [1, 2], kind="sheep"), _DL(3, [1, 2])),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many sheep are in the other field on your fingers.', choices=[1, 2, 3], answer=2,
                          correct_when='Shows 2 (fingers or the 2 card): “3 is made up of 1 and 2.”', tool={'k': 'partmat', 'whole': 3, 'parts': [1, 2], 'start': 'whole', 'kind': 'sheep'}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: count all the apples, circle the number (1 and 2, then 1 and 1, 2 and 1 new)
def _apples(a, c, at):
    w = a + c
    prob = dict(stars=1, prompt="Count all the apples. Circle the number.", svg=stack(two_plates(a, c, kind="apple", s=56, pw=160), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24), a=f"{w}")
    note = dict(intro=f"Here are 2 plates of apples. How many in all?", steps=[f"Count this plate: {a}.", f"Count that plate: {c}.", f"Count all: {w}. Circle {w}."],
                point=f"★ The whole is both parts together: {a} and {c} make {w}.", ell=f"Frame: “There is {a} here and {c} there, so there are {w}.”", tier2="Put a counter on each apple.",
                tell="“Count all the apples.”", watch=f"Circling {max(a, c)}. Response: “That is one plate, one part. How many in all?”",
                stuck="Reteach the prerequisite: count to 3: touch each one once and say one number for each. The last number is how many.",
                tools=[PWT(w, a, c), DC(a, c)])
    sup = _S([f"Put {a} counter{'s' if a > 1 else ''} and {c} counter{'s' if c > 1 else ''} on 2 plates.", f"Count all: {', '.join(str(i + 1) for i in range(w))}."],
             [f"Draw {a} dot{'s' if a > 1 else ''} and {c} dot{'s' if c > 1 else ''}.", f"Count all the dots: {w}."], f"“{a} and {c} make {w} in all.”", [PWT(w, a, c), DC(a, c)])
    add_problem(L, "youdo", prob, note, sup, best=[_P(w, [a, c]), b.FV(a, c), _M(w, [a, c], kind="apple", start="parts")],
                tools=(_M(w, [a, c], kind="apple", start="parts"), _DL(w, [a, c])),
                # picture fixes (4 Dec): the child points to the number card in the picture (a second row of tiles under it was a second set of choices)
                nopencil=dict(mode='point', prompt='Point to the number that shows how many apples.',
                              correct_when=f'Points to the {w} card: {a} and {c} make {w}', tool={'k': 'partwhole', 'whole': w, 'parts': [a, c]}),
                at=at)


move(L, "youdo", 1, 0)             # "Count all the apples" (★) first; "Draw 3 sheep in the 2 fields" (★, a whole row) follows the 3 of one type
_apples(1, 1, 1)
_apples(2, 1, 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_C = "Reteach the prerequisite: count to 3: touch each one once and say one number for each. The last number is how many."
_Z = "Reteach the prerequisite: zero: an empty field has 0. Show an empty hand: none."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: one touch, one number: count 3 cubes, moving each one as you say its number."), (None, None)],
    "ido": [(None, _C), (None, _C)],
    "wedo": [(None, None), (None, _Z), (None, _C), (None, _C), (None, "Reteach the prerequisite: one for each: give 1 cube to each child. Count the cubes.")],
    "youdo": [(None, _C), (None, None), (None, None), (None, _C), (None, _C), (None, _C)],
    "exit": [("“Draw 3 dots in the 2 hoops. How many here? How many there? What is 3 made up of?”", _C)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Count all the apples. Circle the number." (all that fit beside the exit ticket)
