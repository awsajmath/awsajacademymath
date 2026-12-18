"""PK4 · Order and sequence time (Spring Block 4, Step 6).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 6: the teaching slides (sing a days of the week song;
a week timetable: on Thursday Joud bakes cakes, on Saturday Joud plays football, on Sunday Joud goes to the park; order key
events in a school week), the step page (key questions, sentence stems, adult-led ideas: Mr Wolf's Week and Jasper's
Beanstalk, sequence pictures of making a sandwich, a class timetable, first / next / then / after / finally) and its
Guide D teaching guide. Our week strip starts on Sunday, as the school week does in Qatar. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b4 import arrow
from defs._pk_b5 import (qbox, V, finish, sandtimer, cards, week, shapes, heights, drawspace, side, stack, frame, scene, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)

TRACK = lambda n, marker=None, hide=(): {"k": "numbertrack", "from": 1, "to": n, **({"marker": marker} if marker else {}), **({"hide": list(hide)} if hide else {})}

L = dict(
    id="PK_Order_and_sequence_time", warm_h=30, check_h=46,
    tools=["numbertrack", "timer", "counters"],
    grade="PK4",
    title="Order and sequence time",
    ican="I can put pictures in order: first, then, finally.",
    ccss="",
    wrm="WRM Reception · Spring Block 4 · Step 6",
    student_intro="In this lesson we will order events.",
    warm_domains=["Shapes", "Height"],
    warm4=[
        dict(q=f'<p>Circle the <b>triangle</b>.</p>{V(shapes(["square", "triangle", "circle"], s=62, gap=14))}',
             a="the triangle (middle)", slide="Circle the triangle.", strand="Shapes", when="last term"),
        dict(q=f'<p>Circle the <b>taller</b> tower.</p>{V(heights([("tower", 2, PUR), ("tower", 4, ORG)], gap=70))}',
             a="the orange tower", slide="Circle the taller tower.", strand="Height", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Circle what happens first.</p>{V(cards(["plant", "seed"], s=110, gap=30))}',
             a="the seed (right)", slide="Circle what happens first: seed or flower."),
        dict(q=f'<p>Circle the timer that has <b>finished</b>.</p>{V(side(sandtimer(120, sand=1), sandtimer(120, sand=0), gap=50))}',
             a="the left timer (all the sand at the bottom)", slide="Circle the timer that has finished."),
    ],
    intro=dict(
        vocab=[("first", "what happens at the start"), ("then", "what happens after that"), ("finally", "what happens at the end")],
        svg=cards(["bread", "bread_cheese", "sandwich"], s=140, gap=26, labels=["first", "then", "finally"]),
        rule="Some things happen in order. Say what happens first, then, finally.",
        stem="First ___, then ___, finally ___.",
    ),
    ido=[
        dict(prompt="Order the steps for a cheese sandwich.", svg=cards(["bread", "bread_cheese", "sandwich"], s=170, gap=30, labels=["1", "2", "3"]),
             a="First the bread, then the cheese, finally the sandwich is ready.",
             notes="Show real bread and cheese (or picture cards). Hold up a finger for each step. SAY: 'First, I take the bread. "
                   "Then, I put on the cheese. Finally, I put the bread on top.' All say it with fingers: first, then, finally."),
        dict(prompt="Find Thursday. Joud bakes cookies.", svg=week({4: "cookie"}, s=96),
             a="Point to Thursday: “On Thursday Joud bakes cookies.”",
             notes="Sing the days of the week, pointing to each day from Sunday. Stop at Thursday: 'On Thursday Joud bakes cookies.' "
                   "ASK: 'Which day comes before Thursday?' (Wednesday) 'Which day comes after Thursday?' (Friday)"),
    ],
    wedo=[
        dict(prompt="Find the day after Friday.", svg=week({4: "cookie", 5: "flower"}, s=96, qmark=6),
             a="Saturday",
             notes="Point to Friday: 'On Friday Joud goes to the park.' Sing the days and stop: 'Friday, ...?' A child points to the next day. "
                   "All say: 'Saturday comes after Friday.'"),
        dict(prompt="Order the plant pictures.", svg=cards(["plant", "seed", "sprout"], s=160, gap=30),
             a="First the seed, then the sprout, finally the flower.",
             notes="ASK: 'What happens first?' A child moves the seed card to the start. 'What happens then?' (the sprout) 'Finally?' (the flower) "
                   "All say: 'First the seed, then the sprout, finally the flower.'"),
        dict(prompt="Order the chick pictures.", svg=cards(["chick", "egg", "egg_crack"], s=160, gap=30),
             a="First the egg, then the crack, finally the chick.",
             notes="ASK: 'What do we see first?' (the egg) 'Then?' (the egg cracks) 'Finally?' (the chick comes out) "
                   "Children act it: curl up small (egg), wiggle (crack), stand up (chick)."),
        dict(prompt="Find Tuesday. Show the ball for P.E.", svg=week({}, s=96, qmark=2),
             a="on Tuesday",
             notes="Make a class timetable. Sing the days and point. ASK: 'When do we have P.E.?' (Tuesday) "
                   "A child sticks the ball picture on Tuesday. Add other events: library, swimming, a special day."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle what comes first.", svg=_w(cards(["sandwich", "bread"], s=140, gap=60)),
             a="the bread (right)"),
        dict(stars=1, prompt="Circle what happens next.",
             # picture fixes (4 Dec): what already happened is a row with arrows and a ? box; the 2 choices sit apart below
             svg=_w(stack(side(cards(["seed"], s=86), arrow(56, 40), cards(["sprout"], s=86), arrow(56, 40), qbox(86), gap=8),
                          cards(["seed", "plant"], s=96, gap=60), gap=40)),
             a="the flower (bottom right)"),
        dict(stars=2, prompt="Order the towers from short to tall. Write 1, 2, 3.", svg=_w(cards(["tower5", "tower1", "tower3"], s=80, gap=14, blanks=True, bs=76)),
             a="3, 1, 2 (the tower of 1 is first, then 3, then 5)"),
        dict(stars=3, prompt="Draw what happens finally.", svg=_w(side(cards(["egg", "egg_crack"], s=110, gap=20), drawspace(124, 124), gap=20)),
             a="a chick drawn in the last box"),
    ],
    exit=[
        dict(wide=True, prompt="Order the pictures. Explain: “First ___, then ___, finally ___.”", svg=cards(["sandwich", "bread", "bread_cheese"], s=110, gap=40), work="",
             a="First the bread, then the cheese, finally the sandwich. Then: “Which day comes after Tuesday?” (Wednesday)"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 4 · Step 6 · Order and sequence time"
L["guide_url"] = "https://drive.google.com/file/d/1N2cgn7JA-m-3dIKo6sVe--3w5LZBzf7v/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children order the days of the week and the steps of a task: “First ___, then ___, finally ___.”</p>
<div class="dnm"><b>Do not miss:</b> say the order words with a finger for each step.</div>
<h4>Key model</h4><p>Three picture cards in a row, and the class week strip from Sunday to Saturday.</p>
<h4>Avoid</h4><p>Clock times and dates. More than 3 or 4 pictures at once.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: shapes, height.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Seed or flower: what happens first?</li><li>Which timer has finished?</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot order 2 pictures, order 2 first (seed, flower), then 3.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>first</b> = what happens at the start</li><li><b>then</b> = what happens after that</li><li><b>finally</b> = what happens at the end</li></ul>
<h4>Teacher words</h4><ul><li>“What happens first?”</li><li>“What did we do yesterday? What will we do tomorrow?”</li><li>“Which day comes after ___?”</li></ul>
<h4>Routine</h4><p>Look at all the pictures, find the first, then the next, then the last; say it with fingers.</p>
<h4>Resources</h4><p>A class week strip (Sunday to Saturday) with movable pictures, sequence cards (sandwich, plant, chick), bread and cheese, Mr Wolf's Week or Jasper's Beanstalk.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make a sandwich: first, then, finally.</li><li>The week: on Thursday Joud bakes cookies.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “and then, and then”:</b> “Use first, then, finally.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>The day after Friday, a plant in order, a chick in order, then P.E. on the class timetable.</p>
<h4>Watch for</h4><ul><li><b>Orders left to right as shown:</b> “Is that what happens first? Think about it.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Picture cards to move on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: what comes first and next. Leave numbering three (★★) and drawing the end (★★★) until ordering two is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child orders the sandwich cards: “First ___, then ___, finally ___.”</li><li>“Which day comes after Tuesday?” (Wednesday)</li></ul>
<h4>Show call</h4><p>Muddle the sandwich pictures. “Put these in order and tell me: first, then, finally.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“First ___, then ___, finally ___.” “Tomorrow is ___.” “Yesterday was ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 4 Step 6 slides and adult-led ideas (days of the week stories, a sandwich in pictures, a class timetable), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at shapes and taller towers.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Trace the shapes with a finger. Build the towers with cubes.")
for p, g in zip(L["prereq"], [
    _gd(intro="A seed and a flower. What happens first?",
        steps=["Look at both pictures.", "Think: which comes before?", "Circle the seed."],
        tools=[TRACK(2, 1)],
        point="The seed comes first, because the flower grows from the seed.", say="“What happens first?”", ell="Hold up 1 finger: “first”.",
        tier2="Use real seeds and a real plant.", watch="Circling the flower. Response: “Does the flower come from the seed?”"),
    _gd(intro="Two timers. Which has finished?",
        steps=["Look where the sand is.", "Find all the sand at the bottom.", "Circle that timer."],
        tools=[{"k": "timer"}],
        point="Time passes while the sand runs down. All the sand at the bottom means finished (Talk about time).", say="“Where is the sand when it is finished?”", ell="Words: start, finished.",
        tier2="Turn a real sand timer and watch.", watch="Circling the full top. Response: “Has the sand run down yet?”",
        stuck="Gate: if a child cannot order 2 pictures, order 2 first (seed, flower) and sing the days daily before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will order events.",
                       point="Things happen in order: first, then, finally.",
                       ell="Pre-teach 3 words with fingers: first (1 finger), then (2 fingers), finally (3 fingers).",
                       student="“First ___, then ___, finally ___.” Rehearse: choral, partner, on your own.",
                       tier2="Move real picture cards; act out each step.")
for p, g in zip(L["ido"], [
    _gd(intro="We make a cheese sandwich, step by step.",
        steps=["First: the bread.", "Then: the cheese.", "Finally: the sandwich.", "Say it with 3 fingers."],
        tools=[TRACK(3)],
        point="A task has steps in order. Bread comes first: no bread, no sandwich.", say="“What do I do first?”", student="“First the bread, then the cheese, finally the sandwich.”",
        ell="One finger for each step.", tier2="Use real bread and cheese.", watch="Starting with the sandwich. Response: “Can we eat it yet?”"),
    _gd(intro="Look at Joud's week. On Thursday Joud bakes cookies.",
        steps=["Sing the days and point.", "Stop at Thursday.", "Say: “On Thursday Joud bakes cookies.”", "Say the day before and the day after."],
        tools=[TRACK(7, 5)],
        point="The days always come in the same order, so we can say which day comes next.", say="“Which day comes after Thursday?”", student="“On Thursday Joud bakes cookies.”",
        ell="Frame: “On ___ Joud ___.”", tier2="Point along the week strip.", watch="Saying Monday comes after Thursday. Response: “Sing the days again.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="On Friday Joud goes to the park. What day is next?",
        steps=["Find Friday.", "Step one day along.", "Say: “Saturday comes after Friday.”"],
        tools=[TRACK(7, 6, [7])],
        point="After means the next day. Sing the days and stop at the one after Friday.", say="“Which day comes after Friday?”", student="“Saturday comes after Friday.”",
        ell="Frame: “___ comes after ___.”", tier2="Move a peg along the week strip.", watch="Saying Thursday. Response: “After means the next day.”"),
    _gd(intro="The plant pictures are mixed up.",
        steps=["Find what happens first: the seed.", "Then: the sprout.", "Finally: the flower.", "Say it in order."],
        tools=[TRACK(3)],
        point="A plant grows in order: seed, sprout, flower. Each picture comes from the one before.", say="“What happens first?”", student="“First the seed, then the sprout, finally the flower.”",
        ell="Fingers: 1, 2, 3.", tier2="Move real cards into a row.", watch="Keeping the mixed order. Response: “Does the flower come first?”"),
    _gd(intro="The chick pictures are mixed up.",
        steps=["First: the egg.", "Then: the egg cracks.", "Finally: the chick comes out.", "Act it out."],
        tools=[TRACK(3)],
        point="The chick grows inside the egg, so the egg comes first and the chick comes last.", say="“What do we see first?”", student="“First the egg, then the crack, finally the chick.”",
        ell="Act: curl up, wiggle, stand up.", tier2="Order 2 first, then add the third.", watch="Putting the chick first. Response: “Where did the chick come from?”"),
    _gd(intro="We have P.E. on Tuesday. Put the ball there.",
        steps=["Sing the days and point.", "Stop at Tuesday.", "Put the ball on Tuesday."],
        tools=[TRACK(7, 3)],
        point="Each event has its day. Sing the days in order and stop at that day.", say="“When do we have P.E.?”", student="“We have P.E. on Tuesday.”",
        ell="Frame: “We have ___ on ___.”", tier2="Count along the days with a finger.", watch="Putting it on Monday. Response: “Sing and stop at Tuesday.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Bread and a sandwich. What comes first?",
        steps=["Look at both pictures.", "Think: which comes before?", "Circle the bread."],
        tools=[TRACK(2, 1)],
        point="First means at the start. We need bread first to make a sandwich.", ell="Frame: “First the bread.”", tier2="Use real bread and a real sandwich.",
        tell="“First means at the start.”", watch="Circling the sandwich. Response: “Can we make a sandwich with no bread?”"),
    _gd(intro="A seed, then a sprout. What happens next?",
        steps=["Look at the top row: seed, sprout.", "Look at the two pictures below.", "Circle the one that comes next: the flower."],
        tools=[TRACK(3, 2, [3])],
        point="Next comes after the sprout, because the sprout grows into a flower.", ell="Frame: “Next comes the flower.”", tier2="Cover the bottom row; say the top row first.",
        tell="“What happens after the sprout?”", watch="Circling the seed. Response: “Did the seed come before or after?”"),
    _gd(intro="Three towers. Put them in order: 1 cube, 3 cubes, 5 cubes.",
        steps=["Find the tower with 1 cube: write 1.", "Find the tower with 3 cubes: write 2.", "Find the tower with 5 cubes: write 3."],
        tools=[{"k": "cube", "towers": [5, 1, 3]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "tower A", "len": 5, "color": "blue"}, {"name": "tower B", "len": 1, "color": "red"}, {"name": "tower C", "len": 3, "color": "green"}], "unit": "cubes"}, TRACK(3)],
        point="★★ The tower grows: 1 cube, then 3, then 5. The smallest is first.", ell="Frame: “First 1 cube, then 3, finally 5.”", tier2="Build the 3 towers and line them up.",
        tell="“Start with the smallest tower.”", watch="Writing 1, 2, 3 left to right. Response: “Which tower is first?”"),
    _gd(intro="An egg, then a crack. What happens finally?",
        steps=["Look at the egg, then the crack.", "Think: what comes out?", "Draw the chick in the last box."],
        tools=[TRACK(3, 2, [3])],
        point="★★★ Finally means at the end. After the egg cracks, the chick comes out.", ell="Frame: “Finally the chick comes out.”", tier2="Act it out first.",
        tell="“Finally means at the end.”", watch="Drawing another egg. Response: “What happens after the egg cracks?”",
        reveals="Can finish a 3-step sequence. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="The sandwich pictures are mixed up.",
        steps=["Find what happens first.", "Then the next step.", "Finally the end.", "Say: “First ___, then ___, finally ___.”"],
        tools=[TRACK(3)],
        point="Order 3 pictures and name the day after.", reveals="Orders the task and uses first, then, finally; names the day after. Note who keeps the mixed order.",
        ell="Frame: “First ___, then ___, finally ___.”", tier2="Allow moving real cards.",
        watch="Keeping the mixed order. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(4), _E[0], _E[1], w.count("duck", 6, [5, 6, 7], when="last month")])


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


_add26(L, {
    "prereq": [
        _S(["Hold a real seed and a flower.", "Ask: “Which comes first? The seed grows into the flower.”"], ["Point to the seed, then the flower.", "Circle the one that comes first."],
           "“First the seed. Then it grows.”", [TRACK(2, 1)]),
        _S(["Turn a real sand timer over.", "Watch the sand fall. Stop when it is all at the bottom."], ["Point to the sand in each timer.", "Circle the one with no sand at the top."],
           "“All the sand is at the bottom. It has finished.”", [{"k": "timer"}]),
    ],
    "ido": [
        _S(["Make a real cheese sandwich.", "Say each step as you do it: first, then, finally."], ["Point to each card: 1, 2, 3.", "Say first, then, finally."],
           "“First the bread, then the cheese, finally the sandwich is ready.”", [TRACK(3)]),
        _S(["Lay 7 day cards on the floor, Sunday first.", "Say the days, stepping on each one.", "Stop on Thursday."], ["Point along the week strip.", "Find the cookie: Thursday."],
           "“On Thursday Joud bakes cookies.”", [TRACK(7, 5)]),
    ],
    "wedo": [
        _S(["Step along the 7 day cards to Friday.", "Step 1 more: Saturday."], ["Point to Friday on the week strip.", "Point to the next day."],
           "“After Friday comes Saturday.”", [TRACK(7, 6, [7])]),
        _S(["Lay the 3 plant cards out of order.", "Ask: “What comes first?” Move the seed first."], ["Point to each card.", "Number them 1, 2, 3."],
           "“First the seed, then the sprout, finally the flower.”", [TRACK(3)]),
        _S(["Lay the 3 chick cards out of order.", "Move the egg first, then the crack, then the chick."], ["Point to each card.", "Number them 1, 2, 3."],
           "“First the egg, then the crack, finally the chick.”", [TRACK(3)]),
        _S(["Step along the day cards: Sunday, Monday, Tuesday.", "Put a ball on Tuesday."], ["Point along the week strip.", "Find Tuesday: day 3."],
           "“We have P.E. on Tuesday.”", [TRACK(7, 3)]),
    ],
    "youdo": [
        _S(["Hold real bread and a sandwich.", "Ask: “Which do we need first?”"], ["Point to each picture.", "Circle the one that comes first."],
           "“First the bread.”", [TRACK(2, 1)]),
        _S(["Lay a seed card and a sprout card.", "Ask: “What grows next?”"], ["Point to the seed, then the sprout.", "Circle what comes next: the flower."],
           "“Seed, sprout, then the flower.”", [TRACK(3, 2, [3])]),
        _S(["Build towers of 5, 1 and 3 cubes.", "Stand them in order: short to tall."], ["Count the cubes in each tower.", "Write 1 on the shortest, then 2, then 3."],
           "“1 cube is the shortest. Then 3. Then 5 is the tallest.”", [{"k": "cube", "towers": [5, 1, 3]}, TRACK(3)]),
        _S(["Act it out: curl up like an egg, crack open, pop out.", "Ask: “What comes finally?”"], ["Point to the egg, then the crack.", "Draw the chick in the last box."],
           "“First the egg, then the crack, finally the chick.”", [TRACK(3, 2, [3])]),
    ],
    "exit": [
        _S(["Lay the 3 sandwich cards out of order.", "Move them: first, then, finally."], ["Point to each card.", "Number them 1, 2, 3."],
           "“First the bread, then the cheese, finally the sandwich.”", [TRACK(3)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2, 3, 4.", "Say: “4.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 4, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1 to 4."], ["Point to each dot and count.", "Show 4 fingers."],
                     "“There are 4 dots.”", [{"k": "dotcards", "n": 4, "layout": "dice"}, {"k": "fingers", "n": 4}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle.”", tier2="Trace a real triangle tile.",
          watch="Circling the square. Response: “Count its corners: 4. A triangle has 3.”",
          tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides", "vertices"]}],
          support=_S(["Hold a triangle tile.", "Touch each corner: 1, 2, 3."], ["Put a dot on each corner of each shape.", "Circle the one with 3 dots."],
                     "“3 corners. It is a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides", "vertices"]}])),
    _gd26(intro="In this box we find the taller tower.", steps=["Look at the 2 towers.", "Start at the bottom line.", "Circle the one that goes higher."],
          point="Taller means it goes higher from the same bottom line.", ell="Frame: “The orange tower is taller.”", tier2="Build 2 real cube towers: 2 and 4.",
          watch="Circling the short tower. Response: “Which one goes up higher?”",
          tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "purple tower", "len": 2, "color": "purple"}, {"name": "orange tower", "len": 4, "color": "orange"}], "unit": "cubes"}],
          support=_S(["Build towers of 2 cubes and 4 cubes.", "Stand them side by side on the table."], ["Count the cubes in each tower.", "Circle the tower that goes higher."],
                     "“Same bottom. The orange tower goes higher. It is taller.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "purple tower", "len": 2, "color": "purple"}, {"name": "orange tower", "len": 4, "color": "orange"}], "unit": "cubes"}])),
    _gd26(intro="In this box we count the ducks.", steps=["Touch each duck.", "Count: 1 to 6.", "Circle 6."],
          point="The last number we say tells how many ducks.", ell="Frame: “There are 6 ducks.”", tier2="Put a counter on each duck.",
          watch="Circling 7. Response: “Touch each duck once. What did you say last?”",
          tools=[{"k": "counters", "n": 6, "color": "yellow"}, {"k": "numcards", "from": 5, "to": 7}],
          support=_S(["Put a counter on each duck.", "Move them into a ten frame. Count: 6."], ["Point to each duck and count.", "Circle the number you said last."],
                     "“5 and 1 more. 6 ducks.”", [{"k": "tenframe", "count": 6}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Order and sequence: sequencecards (planned: drag the pictures under First, Then, Finally;
# week mode for the days), the number track 1, 2, 3 for the order, and the calendar (built) for the days of the week.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
F3 = lambda *cards: bt.SQ(cards, slots=["First", "Then", "Finally"])
F2 = lambda *cards: bt.SQ(cards, slots=["First", "Then"])
WK = lambda day: bt.SQ(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], mode="week", find=day)
CAL = bt.CAL(month="November", weekStart="Sunday")
SAND = ("bread", "cheese", "sandwich")
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(4, "dice"), bt.CM(4, "counter", "line")], [o("warm", 1), bt.PB(["triangle"])],
             [o("warm", 2), bt.ML(2, 4, "cube", mode="towers")], [bt.CM(6, "duck", "line"), o("warm", 3, 0), o("warm", 3, 1)]],
    "prereq": [[F2("seed", "flower"), o("prereq", 0)], [o("prereq", 0 + 1), bt.SQ(["timer full", "timer finished"], mode="sort", groups=["started", "finished"])]],
    "ido": [[F3(*SAND), o("ido", 0)], [WK("Thursday"), CAL, o("ido", 1)]],
    "wedo": [[WK("Saturday"), o("wedo", 0), CAL], [F3("seed", "sprout", "flower"), o("wedo", 1)], [F3("egg", "crack", "chick"), o("wedo", 2)],
             [WK("Tuesday"), CAL, o("wedo", 3)]],
    "youdo": [[F2("bread", "sandwich"), o("youdo", 0)], [F3("seed", "sprout", "flower"), o("youdo", 1)], [o("youdo", 2, 1), o("youdo", 2, 0), bt.ML(1, 3, "cube", mode="towers")],
              [F3("egg", "crack", "chick"), o("youdo", 3)]],
    "exit": [[F3(*SAND), WK("Wednesday"), o("exit", 0)]],
})
_sst(L, {
    "warm": [(bt.CT(4), o("warm", 0)), (bt.PB(["triangle"]), o("warm", 1)), (bt.CU(2, 4), o("warm", 2)), (bt.CM(6, "duck", "line"), o("warm", 3, 1))],
    "prereq": [(F2("seed", "flower"), o("prereq", 0)), (o("prereq", 1), o("prereq", 1))],
    "ido": [(F3(*SAND), o("ido", 0)), (WK("Thursday"), CAL)],
    "wedo": [(WK("Saturday"), o("wedo", 0)), (F3("seed", "sprout", "flower"), o("wedo", 1)), (F3("egg", "crack", "chick"), o("wedo", 2)), (WK("Tuesday"), CAL)],
    "youdo": [(F2("bread", "sandwich"), o("youdo", 0)), (F3("seed", "sprout", "flower"), o("youdo", 1)), (o("youdo", 2, 0), o("youdo", 2, 1)), (F3("egg", "crack", "chick"), o("youdo", 3))],
    "exit": [(F3(*SAND), o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the taller tower.', correct_when='Points to the orange tower', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'purple tower', 'len': 2, 'color': 'purple'}, {'name': 'orange tower', 'len': 4, 'color': 'orange'}], 'unit': 'cubes'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'countmat', 'n': 6, 'kind': 'duck', 'layout': 'line'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the seed card or the flower card.', choices=['seed', 'flower'], answer='seed', correct_when='Shows seed: the seed (right)', tool={'k': 'numbertrack', 'from': 1, 'to': 2, 'marker': 1}),
        dict(mode='point', prompt='Point to the timer that has finished.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the left timer (all the sand at the bottom)', tool={'k': 'timer'}),
    ],
    "ido": [
        dict(mode='build', prompt='Order the steps for a cheese sandwich.', correct_when='Builds it: First the bread, then the cheese, finally the sandwich is ready.', tool={'k': 'numbertrack', 'from': 1, 'to': 3}),
        dict(mode='point', prompt='Point to Thursday.', correct_when='Points to Point to Thursday: “On Thursday Joud bakes cookies.”', tool={'k': 'calendar', 'month': 'November', 'weekStart': 'Sunday'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the day after Friday.', correct_when='Points to Saturday', tool={'k': 'numbertrack', 'from': 1, 'to': 7, 'marker': 6, 'hide': [7]}),
        dict(mode='build', prompt='Order the plant pictures.', correct_when='Builds it: First the seed, then the sprout, finally the flower.', tool={'k': 'numbertrack', 'from': 1, 'to': 3}),
        dict(mode='build', prompt='Order the chick pictures.', correct_when='Builds it: First the egg, then the crack, finally the chick.', tool={'k': 'numbertrack', 'from': 1, 'to': 3}),
        dict(mode='build', prompt='Show the ball for P.E.', correct_when='Builds it: on Tuesday', tool={'k': 'calendar', 'month': 'November', 'weekStart': 'Sunday'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to what comes first.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the bread (right)', tool={'k': 'numbertrack', 'from': 1, 'to': 2, 'marker': 1}),
        dict(mode='point', prompt='Point to what happens next.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the flower (bottom right)', tool={'k': 'numbertrack', 'from': 1, 'to': 3, 'marker': 2, 'hide': [3]}),
        dict(mode='build', prompt='Order the towers from short to tall.', correct_when='Builds it: 3, 1, 2 (the tower of 1 is first, then 3, then 5)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'tower A', 'len': 5, 'color': 'blue'}, {'name': 'tower B', 'len': 1, 'color': 'red'}, {'name': 'tower C', 'len': 3, 'color': 'green'}], 'unit': 'cubes'}),
        dict(mode='build', prompt='Use the number track to show what happens finally.', correct_when='Builds it: a chick drawn in the last box', tool={'k': 'numbertrack', 'from': 1, 'to': 3, 'marker': 2, 'hide': [3]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to First the bread, then the cheese, finally the sandwich. Then: “Which day comes after Tuesday?” ...', tool={'k': 'numbertrack', 'from': 1, 'to': 3}),
    ],
})
