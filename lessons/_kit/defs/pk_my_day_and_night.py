"""PK4 · My day and night (WRM Reception Autumn Block 6 Step 4).
Sources: the teaching slides (in the morning I wake up; at night I go to sleep; sort the cards into day and night), the
step page (notes and guidance, key questions, sentence stems: first / then / before / after, during the day, at night;
adult-led learning: a visual timetable, sort day and night pictures, Night Monkey, Day Monkey, count the sleeps with
blocks) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, match, line_of, dice, drawbox, INK
from defs._w07_k import _w
from defs._pk_b3 import V, opts, shape, act, skycard, daynight_hoops, arrow

S = 150      # card size on the sheet

L = dict(
    id="PK_My_day_and_night", warm_h=30, check_h=46,
    tools=["clock", "counters", "timer"],
    grade="PK4",
    title="My day and night",
    ican="I can say what I do in the day and at night.",
    ccss="",
    wrm="WRM Reception · Autumn Block 6 · Step 4",
    warm_domains=["Number", "Shapes"],
    prereq=[
        dict(q=f'Circle the <b>night</b> sky.{V(opts(skycard(False, 150), skycard(True, 150), gap=40))}', a="the dark sky with the moon (on the right)", slide="Circle the night sky."),
        dict(q=f'Circle the child who is <b>awake</b>.{V(opts(act("bed", sky=False, s=170), act("wake", sky=False, s=170), gap=40))}', a="the child sitting up (on the right)",
             slide="Circle the child who is awake."),
    ],
    intro=dict(
        vocab=[("day", "it is light; the sun is up"), ("night", "it is dark; the moon is up"), ("first", "what we do before the rest")],
        svg=side(caption(skycard(False, 150), "day"), caption(skycard(True, 150), "night"), gap=60),
        rule="We do some things in the day and some things at night.",
        stem="In the day, I ___. At night, I ___.",
    ),
    ido=[
        dict(prompt="In the morning, I wake up.", svg=act("wake", False, 260), a="“In the morning, I wake up.”",
             notes="SHOW the picture. SAY: 'It is morning. The sun is up. I wake up.' Children stretch and yawn. "
                   "ASK: 'What do you do in the morning?' Frame: 'In the morning, I ___.'"),
        dict(prompt="At night, I go to sleep.", svg=act("bed", True, 260), a="“At night, I go to sleep.”",
             notes="SHOW the picture. SAY: 'It is night. It is dark. The moon is up. I go to sleep.' Children lay heads on hands. "
                   "ASK: 'What do you do at night?' Frame: 'At night, I ___.'"),
    ],
    wedo=[
        dict(prompt="Sort the cards: day or night.", svg=stack(side(*[act(k, sky=False, s=120) for k in ("school", "pjs", "bowl", "bed", "play", "brush")], gap=12),
                                                              daynight_hoops(w=230, h=130, write=False), gap=20),
             a="Day: school, breakfast, playing. Night: pajamas, bed, brushing teeth.",
             notes="Give out picture cards. A child names the card and puts it under the sun or the moon. ASK: 'Do we do this in the day or at night? Why?' "
                   "Frame: 'In the day, I ___.' / 'At night, I ___.' Accept brushing teeth in both and talk about it."),
        dict(prompt="Order the cards: first, then.", svg=side(caption(act("wake", False, 170), "first"), arrow(), caption(act("school", False, 170), "then"), gap=24),
             a="First I wake up, then I go to school.",
             notes="Show 2 cards. ASK: 'What do we do first?' A child puts 'wake up' first. SAY: 'First I wake up. Then I go to school.' "
                   "Repeat with 'pajamas, then bed'. Use the class visual timetable: 'What do we do next?'"),
        dict(prompt="Count the sleeps until the party.", svg=side(line_of("cube", 3, s=70, gap=16), caption(skycard(True, 110), "3 sleeps"), gap=50),
             a="3 sleeps; take away 1 cube each morning",
             notes="Build a tower of 3 cubes: 'There are 3 sleeps until our class party.' Each morning a child takes away 1 cube. "
                   "ASK: 'How many sleeps now?' Frame: 'There are ___ sleeps until the party.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle what we do at night.", svg=opts(act("school", sky=False, s=S), act("pjs", sky=False, s=S), gap=40, write=True),
             a="the pajamas (on the right)"),
        dict(stars=1, prompt="Circle what we do in the day.", svg=opts(act("bed", sky=False, s=S), act("bowl", sky=False, s=S), gap=40, write=True),
             a="the breakfast bowl (on the right)"),
        dict(stars=2, prompt="Match each picture to day or night.", svg=match([act("bed", sky=False, s=100), act("school", sky=False, s=100)], [skycard(False, 72), skycard(True, 72)], gap=36, vgap=16),
             a="the bed to night (moon); the school to day (sun)"),
        dict(stars=3, prompt="Draw what you do at night.", svg=_w(stack(skycard(True, 90), drawbox(320, 200, write=False), gap=14)),
             a="a night picture (sleeping, pajamas, a story)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle what we do at night.", svg=opts(act("pjs", sky=False, s=140), act("school", sky=False, s=140), act("bed", sky=False, s=140), act("bowl", sky=False, s=140), gap=24, write=True), work="",
             a="the pajamas and the bed; then: “First I wake up, then I go to school.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Count each dot.{V(dice(4, s=130))}', a="4", slide="Count each dot.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the square.{V(opts(shape("circle", 80), shape("tri", 80), shape("square", 80)))}', a="the square (on the right)",
         slide="Circle the square.", strand="Shapes", when="last week", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will talk about the day and the night. We will say what we do first and then."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 6 · Step 4 · My day and night"
L["guide_url"] = "https://drive.google.com/file/d/19NeTLY2MGCte5s8rb3tSIWCtqy3nt69-/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We do some things in the day and some at night, and we put our day in order: “In the morning I ___. At night I ___. First ___, then ___.”</p>
<div class="dnm"><b>Do not miss:</b> sort by when it happens (day or night), not by what is in the picture.</div>
<h4>Key model</h4><p>Picture cards of the school day and home routine, and a class visual timetable.</p>
<h4>Avoid</h4><p>Clock times and o'clock: this is time language only.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: dots to 4, the square.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the night sky.</li><li>Point to the child who is awake.</li></ul>
<div class="dnm"><b>Gate:</b> if a child mixes up day and night, show a day photo and a night photo of the school and say: “light, day” / “dark, night”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>day</b> = it is light; the sun is up</li><li><b>night</b> = it is dark; the moon is up</li><li><b>first</b> = what we do before the rest</li></ul>
<h4>Teacher words</h4><ul><li>“What do you do in the day?”</li><li>“What do you do at night?”</li><li>“What do we do first? Then?”</li></ul>
<h4>Resources</h4><p>Day and night picture cards, the class visual timetable, a sun card and a moon card, cubes to count sleeps, Night Monkey, Day Monkey (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Morning: I wake up.</li><li>Night: I go to sleep.</li><li>Say the stems with actions.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes morning and night:</b> “Is it light or dark? Then it is ___.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Sort cards under the sun or the moon, order 2 cards (first, then), count sleeps with cubes.</p>
<h4>Watch for</h4><ul><li><b>Muddles the order words:</b> point to the cards left to right: “First ... then ...”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and name each picture. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: circle the night and day pictures. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, point and say)</h4><ul><li>Child circles the pajamas and the bed (night).</li><li>Ask: “Wake up, go to school: which is first?” (first wake up, then school)</li></ul>
<h4>Show call</h4><p>Hold up the breakfast card. “Day or night? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“In the day, I ___.” “At night, I ___.” “First ___, then ___.”</p><h4>Support</h4><p>Name every picture aloud before children circle.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: touch each dot; trace each shape and count the sides.")
for p, g in zip(L["prereq"], [
    _gd(intro="We find the night sky.", steps=["Look at each sky.", "Find the dark sky and the moon.", "Circle it."],
        tools=[{"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}],
        point="At night the sun is gone, so it is dark and we see the moon.", say="“Is it light or dark? How do you know?”", ell="Frame: “It is night. It is dark.”",
        tier2="Turn the lights off and on: dark, light.", watch="Circling the sun. Response: “Is it dark? Where is the moon?”"),
    _gd(intro="We find the child who is awake.", steps=["Look at each child.", "Find the child with open eyes, sitting up.", "Circle that child."],
        tools=[{"k": "clock", "time": "6:00", "label": "Clock: wake up 6:00 (morning)"}],
        point="Awake means not sleeping: the eyes are open.", say="“Who is awake?”", ell="Act it out: close eyes (asleep), open eyes (awake).",
        tier2="Point to the eyes in each picture.", watch="Circling the sleeping child. Response: “Are the eyes open?”",
        stuck="Gate: if a child cannot tell day from night, use real photos of the school in the day and at night."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Some things happen in the day, some at night.",
                       ell="Pre-teach 3 words: day (arms up like the sun), night (hands by the head, sleeping), first (hold up 1 finger).",
                       student="“In the day, I ___. At night, I ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use the real class timetable cards.")
for p, g in zip(L["ido"], [
    _gd(intro="It is morning. I wake up.",
        steps=["Point to the sun: day.", "Point to the child: waking up.", "Say: “In the morning, I wake up.”"],
        tools=[{"k": "clock", "time": "6:00", "label": "Clock: wake up 6:00 (morning)"}],
        point="Morning is the start of the day: the sun comes up and we wake up.", say="“What do you do in the morning?”", student="“In the morning, I wake up.”",
        ell="Act it out: stretch and yawn.", tier2="Show a photo of a child's real morning.",
        watch="Saying “night”. Response: “The sun is up. It is morning.”"),
    _gd(intro="It is night. I go to sleep.",
        steps=["Point to the moon: night.", "Point to the bed: sleeping.", "Say: “At night, I go to sleep.”"],
        tools=[{"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}],
        point="We sleep at night because it is dark. The moon in the picture shows it is night.", say="“What do you do at night?”", student="“At night, I go to sleep.”",
        ell="Act it out: hands by the head.", tier2="Hold the moon card next to the bed card.",
        watch="Saying “day”. Response: “Is it dark? The moon is up.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We sort the cards into day and night.",
        steps=["Name the card.", "Ask: “Day or night?”", "Put it under the sun or the moon.", "Say the stem."],
        tools=[{"k": "clock", "time": "7:00", "label": "Clock: school 7:00 (day)"}, {"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}],
        point="Sort by when we do it: when it is light (day) or when it is dark (night).", say="“Do we do this in the day or at night? How do you know?”", student="“At night, I put on my pajamas.”",
        ell="Forced choice: “day or night?”", tier2="Start with 2 cards: school and bed.",
        watch="Sorting by color. Response: “When do we do it?”"),
    _gd(intro="We put 2 cards in order.",
        steps=["Name both cards.", "Ask: “Which is first?”", "Put it on the left.", "Say: “First ___, then ___.”"],
        tools=[{"k": "timer"}, {"k": "clock", "time": "6:00", "label": "Clock: wake up 6:00, then school 7:00", "to": "7:00"}],
        point="First comes before then. We must wake up before we can go to school.", say="“What do we do first?”", student="“First I wake up, then I go to school.”",
        ell="Hold up 1 finger for first, 2 for then.", tier2="Act out the 2 steps.",
        watch="Putting school first. Response: “Can you go to school before you wake up?”"),
    _gd(intro="We count the sleeps.",
        steps=["Count the cubes: 3.", "Each morning, take away 1 cube.", "Count again."],
        tools=[{"k": "counters", "n": 3, "color": "red"}, {"k": "numbertrack", "from": 3, "to": 0, "marker": 3}],
        point="Each sleep is one night. Count the sleeps left to know when the party comes.", say="“How many sleeps until the party?”", student="“There are 3 sleeps.”",
        ell="Frame: “There are ___ sleeps.”", tier2="Use real cubes on a calendar.",
        watch="Counting the days already gone. Response: “Count the cubes that are left.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find what we do at night.",
        steps=["Name each picture.", "Ask: “Day or night?”", "Circle the night picture."],
        tools=[{"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}],
        point="We put on pajamas at night, because then we go to bed.", ell="Frame: “At night, I put on my pajamas.”", tier2="Name each picture for the child.",
        tell="“Think: when do we do it?”", watch="Circling the school. Response: “Do we go to school at night?”"),
    _gd(intro="In this problem we find what we do in the day.",
        steps=["Name each picture.", "Ask: “Day or night?”", "Circle the day picture."],
        tools=[{"k": "clock", "time": "6:30", "label": "Clock: breakfast 6:30 (morning)"}],
        point="Breakfast is the first meal in the morning, so it is in the day.", ell="Frame: “In the day, I eat breakfast.”", tier2="Act out eating and sleeping.",
        tell="“Breakfast is in the morning.”", watch="Circling the bed. Response: “When do we sleep?”"),
    _gd(intro="In this problem we match pictures to day or night.",
        steps=["Name the first picture.", "Draw a line to the sun or the moon.", "Do the next picture."],
        tools=[{"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}, {"k": "clock", "time": "7:00", "label": "Clock: school 7:00 (day)"}],
        point="★★ Think: do we do it when it is light or dark? Then join it to the sun or the moon.", ell="Frame: “We ___ at night.”", tier2="Do the first line together.",
        tell="“Is it light or dark when we do it? Join it to the sun or the moon.”", watch="Lines to the same sky. Response: “Is school at night too?”"),
    _gd(intro="In this problem we draw what we do at night.",
        steps=["Think of one thing you do at night.", "Draw it.", "Tell a partner."],
        tools=[{"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}],
        point="★★★ Draw something we do when it is dark.", ell="Frame: “At night, I ___.”", tier2="Give a choice: sleep or story.",
        tell="“Draw one thing.”", watch="Drawing a day activity. Response: “Is it dark when you do that?”",
        reveals="Links an activity to night time."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find the pictures we see at night.",
        steps=["Name each picture.", "Circle the night pictures.", "Say: “First I wake up, then I go to school.”"],
        tools=[{"k": "clock", "time": "8:00", "label": "Clock: bedtime 8:00 (night)"}, {"k": "clock", "time": "6:00", "label": "Clock: wake up 6:00, then school 7:00", "to": "7:00"}],
        point="Sort day and night; order with first and then.", reveals="Circles pajamas and bed; uses first and then in order.",
        ell="Frame: “At night, I ___.”", tier2="Let the child hold the picture cards.",
        watch="Circling only one night picture. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.position("cat", "in", "box", "front", when="last month"), w.full("bottle", "full", when="last term")])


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


_C = lambda t, l, **k: dict({"k": "clock", "time": t, "label": f"Clock: {l}"}, **k)
WAKE, SCH, BED, BRK = _C("6:00", "wake up 6:00 (morning)"), _C("7:00", "school 7:00 (day)"), _C("8:00", "bedtime 8:00 (night)"), _C("6:30", "breakfast 6:30 (morning)")
FT = _C("6:00", "wake up 6:00, then school 7:00", to="7:00")
_add26(L, {
    "prereq": [
        _S(["Turn the lights off and close the blinds.", "Show a moon picture: “It is dark. It is night.”"], ["Point to each sky.", "Sun: day. Moon and stars: night."],
           "“The sky is dark. I can see the moon. It is night.”", [BED]),
        _S(["Act it out: lie down, eyes closed: asleep.", "Sit up, eyes open: awake."], ["Point to each child.", "Eyes open, sitting up: awake."],
           "“Eyes open. This child is awake.”", [WAKE]),
    ],
    "ido": [
        _S(["Act it out: lie down, then stretch and sit up.", "Open the blinds: the sun is up."], ["Point to the sun in the window.", "Point to the child waking up."],
           "“In the morning, I wake up.”", [WAKE]),
        _S(["Act it out: yawn, lie down, close your eyes.", "Turn the lights off."], ["Point to the moon in the window.", "Point to the child in bed."],
           "“At night, I go to sleep.”", [BED]),
    ],
    "wedo": [
        _S(["Lay a sun card and a moon card on the floor.", "Hold up each picture card.", "Put it by the sun or the moon."], ["Point to each picture.", "Say “day” or “night”."],
           "“We go to school in the day. We go to bed at night.”", [SCH, BED]),
        _S(["Act it out: wake up first.", "Then put on a backpack: go to school."], ["Point to the first card, then the next card.", "Say “first” and “then”."],
           "“First I wake up, then I go to school.”", [FT]),
        _S(["Put 3 cubes in a line.", "Each morning take 1 away: 2, 1, 0.", "No cubes left: party day!"], ["Count the cubes: 3.", "Point along a number track: 3, 2, 1, 0."],
           "“3 sleeps. Each morning 1 less.”", [{"k": "counters", "n": 3, "color": "red"}, {"k": "numbertrack", "from": 3, "to": 0, "marker": 3}]),
    ],
    "youdo": [
        _S(["Hold real pajamas and a school bag.", "Ask: “When do we wear pajamas?”"], ["Point to each picture.", "Say “day” or “night”. Circle the night one."],
           "“We wear pajamas at night.”", [BED]),
        _S(["Hold a cereal bowl and a pillow.", "Ask: “When do we eat breakfast?”"], ["Point to each picture.", "Say “day” or “night”. Circle the day one."],
           "“We eat breakfast in the morning. It is day.”", [BRK]),
        _S(["Lay a sun card and a moon card.", "Put the bed card by the moon, the school card by the sun."], ["Point to the bed: night. Draw a line to the moon.", "Point to the school: day. Draw a line to the sun."],
           "“Bed is at night. School is in the day.”", [BED, SCH]),
        _S(["Act out one thing you do at night.", "Tell a partner: “At night, I ___.”"], ["Look at the moon on top.", "Draw yourself doing it."],
           "“At night, I go to sleep.”", [BED]),
    ],
    "exit": [
        _S(["Hold up each picture card.", "Put it by the sun or the moon card."], ["Point to each picture.", "Circle the ones for night."],
           "“Pajamas and bed are at night.”", [BED, FT]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2, 3, 4.", "Say: “4.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 4, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1 to 4."], ["Point to each dot and count.", "Show 4 fingers."],
                     "“There are 4 dots.”", [{"k": "dotcards", "n": 4, "layout": "dice"}, {"k": "fingers", "n": 4}])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Count the sides.", "Circle the square."],
          point="A square has 4 straight sides, all the same.", ell="Frame: “This is a square.”", tier2="Trace a real square tile.",
          watch="Circling the triangle. Response: “Count its sides: 3. A square has 4.”",
          tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}],
          support=_S(["Hold a square tile.", "Lay it on each shape. Which one fits?"], ["Count the sides of each shape.", "Circle the one with 4."],
                     "“4 sides, all the same. A square.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the cat in the box.", steps=["Look at the 2 pictures.", "Find the cat inside the box.", "Circle that picture."],
          point="In means inside. The box is all around the cat.", ell="Gesture: put one hand inside a cupped hand for “in”.", tier2="Put a toy in a real box and in front of it.",
          watch="Circling the cat in front of the box. Response: “Is it inside the box?”",
          tools=[{"k": "position", "obj": "teddy", "label": "Position: in front of, in"}],
          support=_S(["Put a toy cat in a box, then in front of it.", "Say where it is each time."], ["Point to the cat in each picture.", "Say “in” or “in front of”."],
                     "“The cat is in the box.”", [{"k": "position", "obj": "teddy", "label": "Position: in front of, in"}])),
    _gd26(intro="In this box we find the full bottle.", steps=["Look at the 2 bottles.", "Find the one with water up to the top.", "Circle it."],
          point="Full means filled to the top. No more water fits.", ell="Frame: “This bottle is full.”", tier2="Fill a real bottle with water.",
          watch="Circling the empty bottle. Response: “Is there any water in it?”",
          tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
          support=_S(["Pour water into a real bottle up to the top.", "Can more fit? No. It is full."], ["Point to the water in each bottle.", "Circle the one with water at the top."],
                     "“The water is at the top. It is full.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. My day and night: sequencecards (planned: sort routine cards into day and night, or order
# them first, then), the clock at that time of day (built), and cubes / a number track to count the sleeps.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
DN = lambda *cards: bt.SQ(cards, mode="sort", groups=["day", "night"])
FT = lambda *cards: bt.SQ(cards, slots=["First", "Then"])
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(4, "dice"), bt.CM(4, "counter", "line")], [o("warm", 1), bt.PB(["square", "triangle"])],
             [o("warm", 2), bt.TV([[1, 1, "box"], [1, 1, "cat"]], cols=3, rows=2, view="side", words=True)], [o("warm", 3), bt.JG(1, 0.5, 0)]],
    "prereq": [[DN("sun", "moon"), o("prereq", 0)], [DN("child asleep", "child awake"), o("prereq", 1)]],
    "ido": [[FT("wake up", "breakfast"), o("ido", 0), DN("wake up", "sleep")], [DN("wake up", "sleep"), o("ido", 1)]],
    "wedo": [[DN("school", "breakfast", "playing", "pajamas", "bed", "brushing teeth"), o("wedo", 0, 0), o("wedo", 0, 1)],
             [FT("wake up", "go to school"), o("wedo", 1, 1)],
             [bt.CU(3), bt.NT(3, 0, marker=3), bt.CAL(highlight=[1, 2, 3])]],
    "youdo": [[DN("toys", "pajamas"), o("youdo", 0)], [DN("bed", "breakfast"), o("youdo", 1)], [DN("bed", "school"), o("youdo", 2, 0), o("youdo", 2, 1)],
              [DN("sleeping", "pajamas", "story"), o("youdo", 3)]],
    "exit": [[DN("pajamas", "bed", "school"), FT("wake up", "go to school"), o("exit", 0, 0)]],
})
_sst(L, {
    "warm": [(bt.CT(4), o("warm", 0)), (bt.PB(["square", "triangle"]), o("warm", 1)), (o("warm", 2), o("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(DN("sun", "moon"), o("prereq", 0)), (DN("child asleep", "child awake"), o("prereq", 1))],
    "ido": [(FT("wake up", "breakfast"), o("ido", 0)), (DN("wake up", "sleep"), o("ido", 1))],
    "wedo": [(DN("school", "breakfast", "playing", "pajamas", "bed", "brushing teeth"), o("wedo", 0, 1)), (FT("wake up", "go to school"), o("wedo", 1, 1)), (bt.CU(3), bt.NT(3, 0, marker=3))],
    "youdo": [(DN("toys", "pajamas"), o("youdo", 0)), (DN("bed", "breakfast"), o("youdo", 1)), (DN("bed", "school"), o("youdo", 2, 0)), (DN("sleeping", "pajamas", "story"), o("youdo", 3))],
    "exit": [(DN("pajamas", "bed", "school"), FT("wake up", "go to school"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the cat in the box.', answer=2, at=2, correct_when='Points to the second picture (the cat is in the box)', tool={'k': 'position', 'obj': 'teddy', 'label': 'Position: in front of, in'}),
        dict(mode='point', prompt='Point to the full bottle.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the full bottle (on the left)', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the night sky.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the dark sky with the moon (on the right)', tool={'k': 'clock', 'time': '8:00', 'label': 'Clock: bedtime 8:00 (night)'}),
        dict(mode='point', prompt='Point to the child who is awake.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the child sitting up (on the right)', tool={'k': 'clock', 'time': '6:00', 'label': 'Clock: wake up 6:00 (morning)'}),
    ],
    "ido": [
        dict(mode='say', prompt='In the morning, I wake up.', frame='In the morning, I wake ___.', correct_when='Points to it and says it (or points while the adult says it): “In the morning, I wake up.”', tool={'k': 'clock', 'time': '6:00', 'label': 'Clock: wake up 6:00 (morning)'}),
        dict(mode='say', prompt='At night, I go to sleep.', frame='At night, I go to ___.', correct_when='Points to it and says it (or points while the adult says it): “At night, I go to sleep.”', tool={'k': 'clock', 'time': '8:00', 'label': 'Clock: bedtime 8:00 (night)'}),
    ],
    "wedo": [
        dict(mode='sort', prompt='Put each one in its group.', groups={'Day': ['school', 'breakfast', 'playing'], 'Night': ['pajamas', 'bed', 'brushing teeth']}, correct_when='Moves or points each one to its group: Day: school, breakfast, playing; Night: pajamas, bed, brushing teeth', tool={'k': 'clock', 'time': '7:00', 'label': 'Clock: school 7:00 (day)'}),
        dict(mode='build', prompt='Order the cards: first, then.', correct_when='Builds it: First I wake up, then I go to school.', tool={'k': 'clock', 'time': '6:00', 'label': 'Clock: wake up 6:00, then school 7:00', 'to': '7:00'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sleeps on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 sleeps; take away 1 cube each morning', tool={'k': 'cube', 'towers': [3]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to what we do at night.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the pajamas (on the right)', tool={'k': 'clock', 'time': '8:00', 'label': 'Clock: bedtime 8:00 (night)'}),
        dict(mode='point', prompt='Point to what we do in the day.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the breakfast bowl (on the right)', tool={'k': 'clock', 'time': '6:30', 'label': 'Clock: breakfast 6:30 (morning)'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['bed', 'night (moon)'], ['school', 'day (sun)']], correct_when='Moves or points each one to its match: bed to night (moon); school to day (sun)', tool={'k': 'clock', 'time': '8:00', 'label': 'Clock: bedtime 8:00 (night)'}),
        dict(mode='build', prompt='Use counters to show what you do at night.', correct_when='Builds it: a night picture (sleeping, pajamas, a story)', tool={'k': 'clock', 'time': '8:00', 'label': 'Clock: bedtime 8:00 (night)'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to what we do at night.', choices=[1, 2, 3, 4], answer=1, answers=[1, 3], at=[1, 3], correct_when='Points to the pajamas and the bed; then: “First I wake up, then I go to school.”', tool={'k': 'clock', 'time': '8:00', 'label': 'Clock: bedtime 8:00 (night)'}),
    ],
})
