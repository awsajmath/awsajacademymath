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
        vocab=[("part", "one of the groups"), ("whole", "all of them together"), ("altogether", "how many in all")],
        svg=fields(2, 1, s=60),
        rule="3 is made up of 2 and 1.",
        stem="___ is made up of ___ and ___.",
    ),
    ido=[
        dict(prompt="2 sheep. How many could go in each field?", svg=fields(1, 1, s=70),
             a="1 and 1. “2 is made up of 1 and 1.”",
             notes="Use 2 toy animals and 2 fields (paper or hoops). Count the whole first: 1, 2. Put 1 in each field. "
                   "SAY: 'There is 1 here and 1 there, so there must be 2 altogether. 2 is made up of 1 and 1.' Then move one: 2 and 0."),
        dict(prompt="3 sheep. How many could go in each field?", svg=fields(2, 1, s=70),
             a="2 and 1. “3 is made up of 2 and 1.”",
             notes="Count 3 sheep. Put 2 in one field and 1 in the other. SAY: '3 is made up of 2 and 1.' Count them all again: 'Still 3 altogether.' "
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
        dict(prompt="3 children. Give 1 apple to each child.", svg=row(["apple"] * 3, s=90, gap=60),
             a="3 is made up of 1 and 1 and 1",
             notes="Show 3 apples. Give 1 apple to each of 3 children. SAY: '1 and 1 and 1. 3 is made up of 1 and 1 and 1.' "
                   "Count all the apples: 'Still 3 altogether.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Draw 3 sheep in the 2 fields.", svg=fields(0, 0, w=300, h=125),
             a="any split of 3: 1 and 2, 2 and 1, 3 and 0 or 0 and 3"),
        dict(stars=1, prompt="How many apples altogether? Circle the number.", svg=stack(two_plates(1, 2, kind="apple", s=56, pw=160), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24),
             a="3"),
        dict(stars=2, wide=True, prompt="Color the counters red and yellow.", svg=row(["ring"] * 3, s=70, gap=40),
             a="any split of 3 into red and yellow, e.g. 2 red and 1 yellow"),
        dict(stars=3, prompt="Show 3 a different way. Draw the dots.", svg=side(A.plate([], s=150), A.plate([], s=150), gap=40, write=True),
             a="a different split of 3 from the ★★ problem, e.g. 1 and 2"),
    ],
    exit=[
        dict(wide=True, prompt="Put 3 cubes in the 2 hoops.", svg=side(train([RED, RED, RED], s=60), hoop(0, w=230, h=130), hoop(0, w=230, h=130), gap=40), work="",
             a="any split, e.g. “3 is made up of 1 and 2.” Then a new way, still 3 altogether."),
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
    words=["<b>part</b> = one of the groups", "<b>whole</b> = all of them together", "<b>altogether</b> = how many in all"],
    tw=["“How many in each field?”", "“How many altogether?”", "“Can you find another way?”"],
    routine="Count the whole, split it into 2 groups, say the stem, move one, count the whole again.",
    ido_route=["2 sheep in 2 fields: 1 and 1, then 2 and 0.", "3 sheep: 2 and 1, then 1 and 2."],
    ido_watch=["<b>New way, new total:</b> “Count them all again. Still 3.”"],
    wedo="All 3 in one field (3 and 0), beanbags in 2 hoops, shake and drop counters, then 1 apple for each of 3 children.",
    wedo_watch=["<b>Says a part, not the whole:</b> “That is one part. How many altogether?”"],
    youdo="Read each prompt aloud. Counters (red and yellow) and toy animals on the tables. Check every child's first ★ problem.",
    skip="Protect: put 3 in 2 fields. Leave the new way (★★★) until 1 split of 3 is secure.",
    exit_items=["Child puts 3 cubes in 2 hoops and says: “3 is made up of ___ and ___.”", "“Now make 3 a different way. Is it still 3 altogether?” (yes)"],
    showcall="Show 2 and 1, then 1 and 2. “Are they both 3? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“___ is made up of ___ and ___.” “There is ___ here and ___ there, so there must be ___ altogether.”",
    support="Real animals and 2 paper fields; count the whole again after each move.",
    resources="WRM Reception Autumn Block 3 Step 6 slides and adult-led ideas (a small world scene with 2 fields, shake and drop counters, hidden items, dominoes). "
              "Get ready: toy animals and 2 paper fields, 2 hoops, beanbags, double-sided counters, cubes, dominoes.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find the parts that make 2 and 3.",
                       point="A whole is made up of parts.",
                       ell="Pre-teach 3 words: part (one hand), whole (both hands together), altogether (sweep over all).",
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
            tools=PW(2, 1, 1), point="2 is made up of 1 and 1. Each field has a part; both fields together are the whole.", say="“How many in each field? How many altogether?”", student="“2 is made up of 1 and 1.”",
            ell="One hand for each part, both hands for the whole.", tier2="Real animals in 2 hoops.",
            watch="Saying 1 for the whole. Response: “That is one part. The whole is both fields. How many altogether?”"),
        _gd(intro="There are 3 sheep and 2 fields.", steps=["Count the whole: 3.", "Put 2 here and 1 there.", "Say: “3 is made up of 2 and 1.”", "Count all again: 3."],
            tools=PW(3, 2, 1), point="3 is made up of 2 and 1. The sheep moved, but the whole is still 3.", say="“How many altogether? How do you know?”", student="“3 is made up of 2 and 1.”",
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
            watch="Counting only one hoop. Response: “That is one part. How many altogether?”"),
        _gd(intro="Shake and drop 3 counters.", steps=["Shake and drop.", "Count the red: 1.", "Count the yellow: 2.", "Say: “3 is made up of 1 and 2.”"],
            tools=PW(3, 1, 2), point="The colors show the parts of 3: 1 red and 2 yellow. All the counters are the whole.", say="“How many red? How many yellow? How many altogether?”", student="“3 is made up of 1 and 2.”",
            ell="Name the colors first: red, yellow.", tier2="Sort the counters into 2 lines.",
            watch="Recounting all as red. Response: “Only the red ones are that part. How many red?”"),
        _gd(intro="There are 3 children. Each one gets 1 apple.", steps=["Give 1 apple to each child.", "Count: 1 and 1 and 1.", "Say: “3 is made up of 1 and 1 and 1.”"],
            tools=[{"k": "counters", "n": 3, "color": "red"}], point="3 can have 3 parts: 1 and 1 and 1. Each child is a part; all the apples are the whole.", say="“How many apples altogether? How do you know?”",
            student="“3 is made up of 1 and 1 and 1.”", ell="Point to each child: “1 and 1 and 1.”", tier2="Act it out with real apples.",
            watch="Saying 1 for the whole. Response: “1 is one child's part. Count all the apples: 3.”"),
    ],
    "youdo": [
        _gd(intro="There are 3 sheep. Draw them in 2 fields.", steps=["Draw some sheep in the first field.", "Draw the rest in the next field.", "Count all: 3."],
            tools=PW(3, 2, 1), point="Split 3 into 2 parts. Any split works if there are 3 sheep altogether.", ell="Frame: “3 is made up of ___ and ___.”", tier2="Draw dots for sheep; use counters first.",
            tell="“3 sheep in all. Count them at the end.”", watch="Drawing 3 in each field. Response: “The whole is 3 sheep. Count them all.”"),
        _gd(intro="Here are 2 plates of apples. How many altogether?", steps=["Count this plate: 1.", "Count that plate: 2.", "Count all: 3. Circle 3."],
            tools=PW(3, 1, 2), point="The whole is both parts together: 1 and 2 make 3.", ell="Frame: “There is 1 here and 2 there, so there are 3.”", tier2="Put a counter on each apple.",
            tell="“Count all the apples.”", watch="Circling 2. Response: “That is one plate, one part. How many altogether?”"),
        _gd(intro="Here are 3 counters. Color them red and yellow.", steps=["Color some red.", "Color the rest yellow.", "Say: “3 is made up of ___ and ___.”"],
            tools=PW(3, 2, 1), point="★★ Make your own split of 3: each color is a part.", ell="Frame: “2 red and 1 yellow.”", tier2="Shake and drop real counters, then copy.",
            tell="“Use 2 colors.”", watch="Coloring all one color. Response: “That is 3 and 0. Can you use 2 colors to make 2 parts?”"),
        _gd(intro="Show 3 a different way.", steps=["Draw some dots on 1 plate.", "Draw the rest on the next plate.", "Count all: 3."],
            tools=PW(3, 1, 2), point="★★★ Same whole, a new way: a new split, still 3 altogether.", ell="Frame: “3 is made up of ___ and ___.”", tier2="Use 3 counters on 2 paper plates.",
            tell="“3 dots in all.”", watch="Drawing 3 on each plate. Response: “3 is the whole. Count all the dots.”",
            reveals="Finds a second split of 3. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Here are 3 cubes and 2 hoops.", steps=["Put the cubes in the hoops.", "Say: “3 is made up of ___ and ___.”", "Make a new way. Still 3?"],
            tools=PW(3, 1, 2), point="Split 3 and say the stem; the whole stays 3 when the parts change.", reveals="Splits 3 and uses the stem; knows a new way is still 3. Note who recounts.",
            ell="Frame: “3 is made up of ___ and ___.”", tier2="Allow real cubes.",
            watch="Saying a part as the whole. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(3), _E[1], w.count("chick", 3, [1, 2, 3], when="last week"), _E[0]])
