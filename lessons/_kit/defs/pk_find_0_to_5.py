"""PK4 · Find 0 to 5 (WRM Reception Spring Block 1 Step 2).
Sources: the teaching slides (how many can you see? a dot plate of 5, a box of 4 strawberries: “I can see ___”; where
can you see 0? numerals, fingers, a fist, a blank card, an empty pot: sort into 0 and not 0), the step page (notes and
guidance, key questions, sentence stems, adult-led learning: find a partner with the same amount, skittles and bean bags
in a bucket, sort zero and not zero cards, the give-away game on five frames) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, line_of, numcard, numcards, fiveframe, track, hand, match, pkpic, INK
from defs._hands import ahand
from defs._pk_b3 import V, opts, shape, dish, fishbowl, fist, blank, dotcard, dplate, hoops_txt, act, skycard
import svg


def _bucket(n, s=200):
    """a bucket with n bean bags inside (0 = empty)."""
    body = "".join(pkpic("beanbag", s * 0.3 + (i % 3) * s * 0.2, s * 0.32 - (i // 3) * s * 0.14, s * 0.24, ["#e8524a", "#2f6fd1", "#3fae5a", "#f2c300", "#7b4bb7"][i]) for i in range(n))
    body += (f'<path d="M{s*0.12},{s*0.4} L{s*0.88},{s*0.4} L{s*0.78},{s*0.96} L{s*0.22},{s*0.96} Z" fill="#7a4bb7" stroke="{INK}" stroke-width="2.4"/>'
             f'<ellipse cx="{s*0.5}" cy="{s*0.4}" rx="{s*0.38}" ry="{s*0.06}" fill="#9b72cf" stroke="{INK}" stroke-width="2.4"/>')
    return svg._svg(s, s, body)


L = dict(
    id="PK_Find_0_to_5", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack", "dots"],
    grade="PK4",
    title="Find 0 to 5",
    ican="I can find how many, from 0 to 5.",
    ccss="K.CC.B.4, K.CC.B.5",
    wrm="WRM Reception · Spring Block 1 · Step 2",
    warm_domains=["Time", "Number"],
    prereq=[
        dict(q=f'Circle the card that shows zero.{V(side(dotcard(2, 100), blank(100, 100), dotcard(4, 100), gap=30))}', a="the empty card (in the middle)",
             slide="Circle the card that shows zero."),
        dict(q=f'Count the fingers.{V(ahand(3, 150, tone='brown'))}', a="3", slide="Count the fingers."),
    ],
    intro=dict(
        vocab=[("how many", "the number we count"), ("zero", "none, nothing there"), ("count", "say one number for each thing")],
        svg=track(0, 5, s=80),
        rule="We can find 0, 1, 2, 3, 4 or 5 in many ways.",
        stem="I can see ___.",
    ),
    ido=[
        dict(prompt="Count each dot.", svg=dplate(pts=[(-0.7, -0.8), (-0.7, -0.1), (-0.7, 0.6), (0.1, 0.6), (0.8, 0.6)], s=230),
             a="5. “I can see 5.”",
             notes="SHOW the dot plate. Touch and count each dot: '1, 2, 3, 4, 5.' SAY: 'I can see 5.' "
                   "Show 5 fingers and the 5 card. All say: 'I can see 5.'"),
        dict(prompt="Count the strawberries.", svg=frame(stack(line_of("strawberry", 2, s=90, gap=40), line_of("strawberry", 2, s=90, gap=40), gap=20), pad=20),
             a="4. “I can see 4.”",
             notes="SHOW the box of strawberries. Count: '1, 2, 3, 4.' SAY: 'I can see 4.' Find the 4 card on the track. "
                   "ASK: 'How many fingers show 4?'"),
    ],
    wedo=[
        dict(prompt="Sort: 0 or not 0.", svg=stack(side(blank(60, 70), numcard(2, w=60, h=70, fs=50), ahand(0, 90, tone='dark'), ahand(3, 90, tone='light'), gap=30), hoops_txt(("0", "not 0"), w=270, h=140), gap=20),
             a="0: the blank card and the fist. Not 0: the 2 card and 3 fingers.",
             notes="Give out cards: numerals, dot cards, fingers, a blank card, a fist. A child names a card and puts it in a hoop. "
                   "ASK: 'How many? Is it zero?' Frame: 'I can see ___.'"),
        dict(prompt="Count the bean bags in each bucket.", svg=side(_bucket(2, 200), _bucket(0, 200), gap=60),
             a="2 bean bags, then 0 bean bags (zero)",
             notes="Throw 3 bean bags at a bucket outside. Count how many land in. ASK: 'How many in the bucket?' "
                   "Then a turn where none land in: 'Zero bean bags.' Children record their score with a numeral card."),
        dict(prompt="Find your partner: the same amount.", svg=side(numcard(3, w=90, h=110, fs=76), dotcard(3, 110), ahand(3, 130, tone='dark'), gap=36),
             a="3, 3 dots and 3 fingers show the same amount",
             notes="Give each child a card (numerals, dots, fingers, 0 to 5). SAY: 'Find a partner with the same amount.' "
                   "ASK: 'How do you know it is the same?' Frame: 'I counted 3. You have 3.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the balls. Circle the number.", svg=stack(line_of("ball", 2, s=80, gap=30), numcards([1, 2, 3], w=64, h=76, fs=54, gap=26, write=False), gap=24, write=True),
             a="2"),
        dict(stars=1, prompt="Circle the plate with 0 dates.", svg=stack(dish(3, s=46, W=220, H=120), dish(0, W=220, H=120), dish(1, s=46, W=220, H=120), gap=16, write=True),
             a="the empty plate (in the middle)"),
        dict(stars=2, prompt="Match the cards with the same amount.", svg=match([ahand(2, 110, tone='light'), blank(80, 90)], [0, 2], gap=60),
             a="2 fingers to 2; the empty card to 0"),
        dict(stars=3, prompt="Count the fish. Circle the number.", svg=stack(fishbowl(0, 140), numcards([0, 1, 2], w=64, h=76, fs=54, gap=26, write=False), gap=18, write=True),
             a="0"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the card that shows zero.", svg=side(dotcard(4, 120), blank(120, 120), ahand(2, 140, tone='brown'), gap=60, write=True), work="",
             a="the empty card; on each card: 4, 0, 2"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the <b>night</b> picture.{V(opts(skycard(False, 120), skycard(True, 120), gap=40))}', a="the night (right)",
         slide="Circle the night picture.", strand="Time", when="last week", calc=False),
    dict(q=f'Count each dot.{V(dplate(4, s=140))}', a="4", slide="Count each dot.", strand="Number", when="last month", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will find how many, from 0 to 5."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 2 · Find 0 to 5"
L["guide_url"] = "https://drive.google.com/file/d/1oI3C35gASLnyJzveP0zMPtjUiVfRcmQk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We find any amount from 0 to 5 shown in different ways (dots, objects, fingers, a numeral, a blank card): “I can see ___.”</p>
<div class="dnm"><b>Do not miss:</b> a blank card and a fist show zero.</div>
<h4>Key model</h4><p>Mixed cards (numerals, dots, fingers, a blank card) and 2 hoops: 0 and not 0.</p>
<h4>Avoid</h4><p>1 more, 1 less and adding: this step is finding amounts.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: night, dots to 4.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the card that shows zero.</li><li>Count 3 fingers.</li></ul>
<div class="dnm"><b>Gate:</b> if a child does not know zero, go back to Step 1: an empty five frame and the 0 card.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>how many</b> = the number we count</li><li><b>zero</b> = none, nothing there</li><li><b>count</b> = say one number for each thing</li></ul>
<h4>Teacher words</h4><ul><li>“How many can you see?”</li><li>“Where can you see zero?”</li><li>“How many different ways can you find 3?”</li></ul>
<h4>Resources</h4><p>Picture, dot, finger and numeral cards 0 to 5, blank cards, 2 hoops, bean bags and a bucket, five frames, None the Number (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A dot plate of 5: touch and count.</li><li>A box of 4 strawberries.</li><li>Say “I can see ___.” each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts a dot twice:</b> “Touch each dot once.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Sort 0 and not 0, bean bags in a bucket, find a partner with the same amount.</p>
<h4>Watch for</h4><ul><li><b>Misses zero (a blank card, a fist):</b> “How many can you see? None. That is 0.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Counters and a 0 to 5 track on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: count and circle the number, find 0. Leave the empty bowl (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, on the carpet)</h4><ul><li>“How many on each card?” 4, 0, 2.</li><li>“Which card shows zero? Which hoop?” The blank card, in the 0 hoop.</li></ul>
<h4>Show call</h4><p>Show an empty hand. “How many fingers? Where does it go?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see ___.” “I counted ___.”</p><h4>Support</h4><p>Counters to place on each picture.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: “Is it light or dark?”; touch each dot.")
for p, g in zip(L["prereq"], [
    _gd(intro="We find the card with zero.", steps=["Look at each card.", "Find the card with no dots.", "Circle it."],
        tools=[{"k": "tenframe", "count": 0}],
        point="Zero means none. An empty card has no dots, so it shows 0.", say="“Which card shows zero? How do you know?”", ell="Frame: “There are zero dots.”",
        tier2="Hold up real cards.", watch="Circling 2 dots. Response: “Zero is none. Which card has none?”",
        stuck="Gate: if zero is not secure, re-run Step 1 with an empty five frame and the 0 card."),
    _gd(intro="We count the fingers.", steps=["Touch each finger.", "Say one number for each.", "Say the last number: 3."],
        tools=[{"k": "counters", "n": 3, "color": "red"}],
        point="Count the fingers that are up: one number for each.", say="“How many fingers? How do you know?”", ell="Show 3 fingers with the class.",
        tier2="Hold up your own 3 fingers and count.", watch="Counting the thumb that is down. Response: “Count only the fingers that are up.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="We can find 0 to 5 in many ways.",
                       ell="Pre-teach 3 words: how many (open hands), zero (empty hands), count (touch each).",
                       student="“I can see ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use real objects and a five frame.")
for p, g in zip(L["ido"], [
    _gd(intro="We count the dots on the plate.",
        steps=["Touch the first dot: 1.", "Touch each dot: 2, 3, 4, 5.", "Say: “I can see 5.”"],
        tools=[{"k": "dots", "n": 5}, {"k": "tenframe", "count": 5}],
        point="Touch and count: one number for each dot. The last number tells how many: 5.", say="“How many can you see? How do you know?”", student="“I can see 5.”",
        ell="Show 5 fingers.", tier2="Put a counter on each dot.",
        watch="Touching a dot twice. Response: “One number for each dot. Put a counter on it.”"),
    _gd(intro="We count the strawberries.",
        steps=["Count the top row: 1, 2.", "Count the next row: 3, 4.", "Say: “I can see 4.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 4}],
        point="Count to find 4: keep counting across both rows.", say="“How many strawberries? How do you know?”", student="“I can see 4.”",
        ell="Frame: “I can see ___.”", tier2="Count real strawberries or counters.",
        watch="Starting again at the new row. Response: “The first ones are counted. Keep counting: 3, 4.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We sort cards into 0 and not 0.",
        steps=["Name the card.", "Count: how many?", "Put it in a hoop.", "Say: “I can see ___.”"],
        tools=[{"k": "tenframe", "count": 0}],
        point="Zero means none: a blank card and a fist both show none.", say="“Is it zero? How do you know?”", student="“I can see 0.”",
        ell="Forced choice: “0 or not 0?”", tier2="Start with the blank card and the 2 card.",
        watch="Putting the fist in not 0. Response: “How many fingers can you see? None. So it is 0.”"),
    _gd(intro="We count the bean bags in the bucket.",
        steps=["Count the bean bags: 2.", "Look at the empty bucket.", "Say: “There are zero bean bags.”"],
        tools=[{"k": "counters", "n": 2, "color": "red"}],
        point="When none land in, there are no bean bags in the bucket, so the score is 0.", say="“How many in the bucket? How do you know?”", student="“I can see 0.”",
        ell="Frame: “There are ___ bean bags.”", tier2="Count bean bags out of a real bucket.",
        watch="Counting the bucket. Response: “We count the bean bags inside, not the bucket. None: 0.”"),
    _gd(intro="We find the same amount.",
        steps=["Count your card.", "Find a card with the same number.", "Say: “I counted 3. You have 3.”"],
        tools=[{"k": "dots", "n": 3}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="3 dots, 3 fingers and the numeral 3 are the same amount: count each to check.", say="“How do you know it is the same?”", student="“I counted 3.”",
        ell="Frame: “I counted ___.”", tier2="Give cards 0 to 3 only.",
        watch="Matching by color. Response: “Color does not tell how many. Count. Is it the same number?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the balls.",
        steps=["Touch each ball.", "Say how many: 2.", "Circle 2."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5, "marker": 2}],
        point="Count the balls: one number each. The last number is how many.", ell="Frame: “I can see 2.”", tier2="Put a counter on each ball.",
        tell="“Touch each one.”", watch="Circling 1. Response: “Count again. Touch each one.”"),
    _gd(intro="In this problem we find the plate with 0 dates.",
        steps=["Look at each plate.", "Find the plate with no dates.", "Circle it."],
        tools=[{"k": "tenframe", "count": 0}],
        point="An empty plate shows 0: there are no dates to count.", ell="Frame: “There are zero dates.”", tier2="Count the dates on each plate together.",
        tell="“Look for none.”", watch="Circling the plate with 1 date. Response: “1 date is something. Zero is none.”"),
    _gd(intro="In this problem we match the same amount.",
        steps=["Count the fingers: 2.", "Draw a line to 2.", "Look at the empty card: 0.", "Draw a line to 0."],
        tools=[{"k": "fingers", "n": 2}, {"k": "dotcards", "n": 0}, {"k": "numcards", "from": 0, "to": 2}],
        point="★★ Match an amount to its numeral: count, then find the number.", ell="Frame: “I counted ___.”", tier2="Do the first line together.",
        tell="“Start at the dot.”", watch="Matching the empty card to 2. Response: “How many on the card? None: that is 0.”"),
    _gd(intro="In this problem we count the fish.",
        steps=["Look in the bowl.", "Count the fish: none.", "Circle 0."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5, "marker": 0}],
        point="★★★ No fish in the bowl means 0: zero is how many when there are none.", ell="Frame: “There are zero fish.”", tier2="Use a real bowl with no fish.",
        tell="“Zero can be an answer.”", watch="Circling 1. Response: “Can you see a fish? None. So 0.”",
        reveals="Accepts 0 as a count."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find the card that shows zero.",
        steps=["Count each card: 4, 0, 2.", "Circle the card with zero.", "Say which hoop: 0."],
        tools=[{"k": "dotcards", "n": 4}, {"k": "dotcards", "n": 0}, {"k": "fingers", "n": 2}],
        point="Find amounts 0 to 5 and spot zero: none.", reveals="Counts each card and sorts the blank card into 0.",
        ell="Frame: “I can see ___.”", tier2="Let the child touch each dot.",
        watch="Saying 1 for the blank card. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.shape_pick("square", ["circle", "square", "triangle"], "square", when="last month"), w.heavy("feather", "teddy", "right", when="last term")])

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


_sup26(L, {
    "prereq": [
        _S(["Show 3 cards: 2 dots, no dots, 4 dots.", "Touch the dots on each card and count.", "The card with nothing to touch is 0."], ["Point to each card: are there dots?", "Circle the empty card: 0."],
           "“Nothing there: zero.”", [{"k": "dotcards", "n": 0}, {"k": "tenframe", "count": 0}]),
        _S(["Hold up 3 fingers.", "Touch each one as you count: 1, 2, 3."], ["Draw 3 lines for the fingers.", "Check off each line as you count."],
           "“The last number tells how many: 3.”", [{"k": "fingers", "n": 3, "hide": True}, {"k": "counters", "n": 3, "color": "red"}]),
    ],
    "ido": [
        _S(["Put a counter on each dot.", "Move each one onto a five frame as you count: 1 to 5."], ["Check off each dot as you count.", "Show 5 fingers and the 5 card."],
           "“5 dots, 5 counters, 5 fingers: I can see 5.”", [{"k": "dotcards", "n": 5}, {"k": "tenframe", "count": 5}, {"k": "fingers", "n": 5}]),
        _S(["Put out 4 real strawberries (or red cubes).", "Move each one as you count: 1 to 4."], ["Check off each strawberry as you count.", "Find 4 on the number track."],
           "“The last number tells how many: 4.”", [{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 4}]),
    ],
    "wedo": [
        _S(["Put out a blank card, a 2 card, a fist and 3 fingers.", "For each one ask: is anything there?", "Put it in the 0 hoop or the not 0 hoop."], ["Point to each card and say how many.", "Draw a line to 0 or not 0."],
           "“A blank card and a fist show nothing: 0.”", [{"k": "dotcards", "n": 0}, {"k": "fingers", "n": 0}, {"k": "fingers", "n": 3}]),
        _S(["Throw 3 bean bags at a real bucket.", "Count the bags inside.", "If none land in, say: 0."], ["Point into each bucket and count.", "Write the number under each: 2 and 0."],
           "“No bean bags in the bucket: zero.”", [{"k": "counters", "n": 2, "color": "red"}, {"k": "tenframe", "count": 0}]),
        _S(["Give out a 3 card, a 3 dot card and 3 fingers.", "Put a counter on each dot and each finger: 3 each."], ["Count the dots: 3. Count the fingers: 3.", "Draw a line between the cards with 3."],
           "“I counted 3. You have 3. The same amount.”", [{"k": "dotcards", "n": 3}, {"k": "fingers", "n": 3}, {"k": "numcards", "from": 0, "to": 5}]),
    ],
    "youdo": [
        _S(["Put 2 real balls on the table.", "Touch and count: 1, 2.", "Find the card 2."], ["Check off each ball as you count.", "Circle 2."],
           "“The last number tells how many: 2.”", [{"k": "objects", "kind": "ball", "n": 2}, {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Put 3 dates, 0 dates and 1 date on 3 real plates.", "Point to the plate with nothing on it."], ["Count the dates on each plate: 3, 0, 1.", "Circle the empty plate: 0."],
           "“No dates on the plate: 0.”", [{"k": "tenframe", "count": 0}, {"k": "numcards", "from": 0, "to": 3}]),
        _S(["Hold up 2 fingers, then a blank card.", "Count each: 2, and nothing: 0.", "Put each by its number card."], ["Count the fingers: 2.", "The blank card has nothing: 0. Draw the lines."],
           "“2 fingers go with 2. Nothing goes with 0.”", [{"k": "fingers", "n": 2}, {"k": "dotcards", "n": 0}]),
        _S(["Show an empty fish bowl (or a bowl with water and no toy fish).", "Ask: how many fish? None."], ["Look in the bowl: no fish to tick mark.", "Circle 0."],
           "“There are no fish, so the number is 0.”", [{"k": "numbertrack", "from": 0, "to": 5, "marker": 0}, {"k": "numcards", "from": 0, "to": 2}]),
    ],
    "exit": [
        _S(["Show a 4 dot card, a blank card and 2 fingers.", "Count each one: 4, nothing, 2."], ["Point to each card and say how many.", "Circle the one with nothing: 0."],
           "“Nothing there: zero.”", [{"k": "dotcards", "n": 4}, {"k": "dotcards", "n": 0}, {"k": "fingers", "n": 2}]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the night picture.", steps=["Look at each picture.", "Find the moon and stars.", "Circle the night."],
          point="At night the sky is dark: we see the moon and stars. In the day we see the sun.", ell="Frame: “It is night. I see the moon.”", tier2="Show a sun card and a moon card.",
          watch="Circling the sun picture. Response: “Is the sky dark? Can you see the moon?”", tools=[{"k": "clock", "time": "8:00", "digital": False}],
          support=_S(["Close the curtains and turn off the lights: dark like night.", "Open them: light like day."], ["Point to the sun in one picture, the moon in the other.", "Circle the moon: night."],
                     "“The moon and stars come out at night.”", [{"k": "clock", "time": "8:00", "digital": False}])),
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 4."],
          point="The last number we say tells how many: 4.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 4}],
          support=_S(["Put a counter on each of the 4 dots.", "Move each one off as you count."], ["Draw the 4 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 4.”", [{"k": "dotcards", "n": 4}, {"k": "tenframe", "count": 4}])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Count the sides of each one.", "Circle the square: 4 sides the same."],
          point="A square has 4 straight sides, all the same length.", ell="Frame: “This is a square.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
          support=_S(["Hold a circle, a square and a triangle block.", "Run a finger along each side and count."], ["Draw a square.", "Number its 4 sides."],
                     "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the teddy."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The teddy is heavier.” Push a hand down for heavier.", tier2="Hold a feather in one hand and a teddy in the other.",
          watch="Circling the feather, the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}],
          support=_S(["Put a feather and a teddy on a real balance.", "Watch which side goes down: the teddy."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Find 0 to 5: countmat (planned: touch each one once, the last number is how many; an empty
# mat is 0), the five / ten frame (an empty frame is 0), dot cards, fingers (a fist is 0), number cards and track.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
_sb(L, {
    "warm": [[bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"]), o("warm", 0)],
             [bt.DC(4), bt.CM(4, "counter", "scatter"), bt.TF5(4)],
             [o("warm", 2), c("warm", 2), bt.PB(["square", "triangle"])],
             [o("warm", 3), bt.BAL(["teddy"], ["teddy"])]],
    "prereq": [[bt.DC(0), bt.TF5(0), bt.FG(0)], [bt.FG(3), bt.CM(3, "counter", "line"), bt.CT(3)]],
    "ido": [[bt.CM(5, "counter", "scatter"), bt.DC(5), bt.TF5(5)], [bt.CM(4, "strawberry", "line"), bt.TF5(4), bt.NT(0, 5, marker=4)]],
    "wedo": [[bt.TF5(0), bt.FG(0), bt.DC(0)], [bt.CM(0, "beanbag", "scatter"), bt.CT(2), bt.TF5(0)],
             [bt.DC(3), bt.FG(3), bt.NC(0, 5)]],
    "youdo": [[bt.CM(2, "ball", "line"), bt.OB("ball", 2), bt.NC(1, 3)], [bt.TF5(0), bt.CM(0, "date", "scatter"), bt.NC(0, 3)],
              [bt.FG(2), bt.DC(0), bt.NC(0, 2)], [bt.CM(0, "fish", "scatter"), bt.NT(0, 5, marker=0), bt.NC(0, 2)]],
    "exit": [[bt.DC(0), bt.DC(4), bt.FG(2)]],
})
_sst(L, {
    "warm": [(o("warm", 0), bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"])), (bt.CT(4), bt.DC(4)), (bt.PB(["square", "triangle"]), c("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(bt.DC(0), bt.TF5(0)), (bt.FG(3, hide=True), bt.CM(3, "counter", "line"))],
    "ido": [(bt.TF5(5), bt.DC(5)), (bt.CM(4, "strawberry", "line"), bt.NT(0, 5, marker=4))],
    "wedo": [(bt.FG(0), bt.DC(0)), (bt.CT(2), bt.NC(0, 2)), (bt.FG(3), bt.DC(3))],
    "youdo": [(bt.OB("ball", 2), bt.NC(1, 3)), (bt.TF5(0), bt.NC(0, 3)), (bt.FG(2), bt.DC(0)), (bt.CM(0, "fish", "scatter"), bt.NT(0, 5, marker=0))],
    "exit": [(bt.DC(4), bt.DC(0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the night picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the night (right)', tool={'k': 'clock', 'time': '8:00', 'digital': False}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the teddy (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['teddy']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the card that shows zero.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the empty card (in the middle)', tool={'k': 'dotcards', 'n': 0, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “I can see 5.”', tool={'k': 'countmat', 'n': 5, 'kind': 'counter', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many strawberries on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “I can see 4.”', tool={'k': 'countmat', 'n': 4, 'kind': 'strawberry', 'layout': 'line'}),
    ],
    "wedo": [
        dict(mode='sort', prompt='Put each one in its group.', groups={'0': ['blank card', 'fist'], 'Not 0': ['2 card', '3 fingers']}, correct_when='Moves or points each one to its group: 0: blank card, fist; Not 0: 2 card, 3 fingers', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='hold_up', card='number', prompt='Count the bean bags in each bucket.', steps=[{'prompt': 'This bucket: how many?', 'choices': [0, 1, 2], 'answer': 2}, {'prompt': 'That bucket: how many?', 'choices': [0, 1, 2], 'answer': 0}], correct_when='Shows 2 for the first bucket, then 0 for the empty bucket (zero)', tool={'k': 'countmat', 'n': 0, 'kind': 'beanbag', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to your partner: the same amount.', correct_when='Points to 3, 3 dots and 3 fingers show the same amount', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many balls.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'countmat', 'n': 2, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the plate with 0 dates.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the empty plate (in the middle)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['2 fingers', '2'], ['empty card', '0']], correct_when='Moves or points each one to its match: 2 fingers to 2; empty card to 0', tool={'k': 'fingers', 'n': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[0, 1, 2], answer=0, correct_when='Points to or taps 0: 0', tool={'k': 'countmat', 'n': 0, 'kind': 'fish', 'layout': 'scatter'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the card that shows zero.', correct_when='Points to the empty card; on each card: 4, 0, 2', tool={'k': 'dotcards', 'n': 0, 'layout': 'dice'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._pk_a import one  # noqa: E402
_CNT = "Reteach the prerequisite: one touch, one number: line up 3 cubes. Touch each one and say 1, 2, 3. The last number is how many."
_ZERO = "Reteach the prerequisite: zero means none: show an empty cup. “How many in the cup? None. Zero.”"
_TAP = lambda n, ch, kind, lay: dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=ch, answer=n,
                                     correct_when=f'Points to or taps {n}: {n}', tool={'k': 'countmat', 'n': n, 'kind': kind, 'layout': lay})
# a partly worked We Do 1 (the I Do 1 type, count each one): the first 3 balls are counted (1, 2, 3); children count the last one and say how many
add_problem(L, "wedo", dict(prompt="Count each ball.", svg=side(*[caption(one("ball", 90), t, fs=40) for t in ("1", "2", "3", "?")], gap=36),
                            a="4. “I can see 4.”",
                            notes="Partly worked: the first 3 balls are counted: 1, 2, 3. Children touch the last ball and say 4. All say: “I can see 4.”"),
            dict(intro="In this problem we finish the last step.", point="We count on: 1, 2, 3, then the last ball is 4. The last number tells how many: 4.",
                 steps=["Touch the first 3 balls and read: 1, 2, 3.", "Children touch the last ball: 4.", "Say: “I can see 4.”"],
                 say="“1, 2, 3 are counted. Touch the last ball. How many?”", student="“I can see 4.”",
                 ell="Frame: “I can see ___.”", tier2="Put a counter on each ball as you count.",
                 watch="Saying 3 (the last number shown). Response: “Touch the last ball too. 1, 2, 3, 4.”", stuck=_CNT,
                 tools=[{"k": "countmat", "n": 4, "kind": "ball", "layout": "line"}]),
            _S(["Line up 4 balls (or cubes).", "Touch each one: 1, 2, 3, 4."], ["Point to each ball with a finger.", "The last number is 4."],
               "“The last number tells how many: 4.”", [{"k": "countmat", "n": 4, "kind": "ball", "layout": "line"}, {"k": "fingers", "n": 4}]),
            best=[bt.CM(4, "ball", "line"), bt.TF5(4), bt.NC(0, 5)], tools=(bt.CM(4, "ball", "line"), bt.TF5(4)),
            nopencil=_TAP(4, [3, 4, 5], 'ball', 'line'), at=0)


def _count(n, kind, word, pic, ch):
    return (dict(stars=1, prompt=f"Count the {word}. Circle the number.", svg=stack(pic, numcards(ch, w=64, h=76, fs=54, gap=26, write=False), gap=24, write=True), a=str(n)),
            dict(intro=f"In this problem we count the {word}.", steps=["Touch each one and count.", f"The last number is {n}.", f"Circle {n}."],
                 point=f"★ Count each one once. The last number tells how many: {n}.", tell="“Touch and count.”", ell=f"Frame: “I can see {n}.”",
                 tier2=f"Put a counter on each one as you count.", watch=f"Counting one twice. Response: “One touch, one number.”",
                 stuck=_CNT, tools=[{"k": "countmat", "n": n, "kind": kind, "layout": "line"}]),
            _S([f"Put out {n} cubes.", f"Touch each one and count: 1 to {n}."], ["Point to each picture as you count.", f"The last number is {n}. Circle {n}."],
               f"“The last number tells how many: {n}.”", [{"k": "countmat", "n": n, "kind": kind, "layout": "line"}, {"k": "fingers", "n": n}]))


# 3 ★ of one type in a row (the I Do 1 type, count and circle the number): 2 balls, and new 4 ducks and 5 dots; "0 dates" follows
add_problem(L, "youdo", *_count(4, "duck", "ducks", line_of("duck", 4, s=70, gap=24), [3, 4, 5]), best=[bt.CM(4, "duck", "line"), bt.TF5(4), bt.NC(3, 5)],
            tools=(bt.CM(4, "duck", "line"), bt.TF5(4)), nopencil=_TAP(4, [3, 4, 5], 'duck', 'line'), at=1)
add_problem(L, "youdo", *_count(5, "dot", "dots", dplate(5, s=150), [3, 4, 5]), best=[bt.DC(5), bt.TF5(5), bt.NC(3, 5)],
            tools=(bt.CM(5, "counter", "scatter"), bt.DC(5)), nopencil=_TAP(5, [3, 4, 5], 'dot', 'scatter'), at=2)
fill_teacher(L, {
    "prereq": [(None, None), (None, _CNT)],
    "ido": [(None, _CNT), (None, _CNT)],
    "wedo": [(None, None), (None, _ZERO), (None, _ZERO), (None, _CNT)],
    "youdo": [(None, _CNT), (None, None), (None, None), (None, _ZERO), (None, "Reteach the prerequisite: the same amount: put 2 cubes next to 2 fingers. Match one to one: the same."),
              (None, _ZERO)],
    "exit": [("“Which card shows zero? How many on each card?”", _ZERO)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count. Circle the number." problems
