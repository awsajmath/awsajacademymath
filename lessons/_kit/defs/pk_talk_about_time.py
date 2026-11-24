"""PK4 · Talk about time (Spring Block 4, Step 5).
Sources: WRM Reception Spring Block 4 (Length, height and time) Step 5: the teaching slides (how many pom poms or pebbles
can a child collect in 30 seconds; how many jumps or claps can you do in 30 seconds, with a sand timer), the step page
(key questions, sentence stems, adult-led ideas: tasks in one minute after Five Minutes' Peace, photos from when we were
younger, making toast, timers that measure different times) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, sandtimer, cards, week, eggbox, drawspace, pattern, lengths, line_of, numcards, side, stack,
                         frame, caption, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)

TIMER = {"k": "timer"}

L = dict(
    id="PK_Talk_about_time", warm_h=30, check_h=46,
    tools=["timer", "counters", "numbertrack"],
    grade="PK4",
    title="Talk about time",
    ican="I can talk about time: yesterday, tomorrow and how many in one minute.",
    ccss="",
    wrm="WRM Reception · Spring Block 4 · Step 5",
    student_intro="In this lesson we will talk about time.",
    warm_domains=["Patterns", "Length"],
    warm4=[
        dict(q=f'<p>Circle what comes next.</p>{V(stack(pattern(["apple", "banana", "apple", "banana", "apple"], s=48, gap=8), side(caption(frame(line_of("apple", 1, s=50), pad=6), ""), caption(frame(line_of("banana", 1, s=50), pad=6), ""), gap=40), gap=14))}',
             a="the banana", slide="Apple, banana, apple, banana, apple ... Circle what comes next.", strand="Patterns", when="last term"),
        dict(q=f'<p>Circle the <b>longer</b> pencil.</p>{V(lengths([("pencil", 300, GRN, 0), ("pencil", 190, ORG, 0)]))}',
             a="the green pencil (top)", slide="Circle the longer pencil.", strand="Length", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Circle the <b>night</b> picture.</p>{V(cards(["noon", "night"], s=110, gap=30))}',
             a="the picture with the moon (right)", slide="Circle the night picture."),
        dict(q=f'<p>Count the balls. Circle the number.</p>{V(stack(line_of("ball", 5, s=46, gap=10), numcards([4, 5, 6], w=56, h=66, fs=44, gap=20, write=False), gap=16))}',
             a="5", slide="Count the balls. Circle the number."),
    ],
    intro=dict(
        vocab=[("timer", "shows how long"), ("yesterday", "the day before today"), ("tomorrow", "the day after today")],
        svg=side(sandtimer(150, sand=0), sandtimer(150, sand=0.5), sandtimer(150, sand=1), gap=40),
        rule="Start the timer. Stop when the sand runs out.",
        stem="In one minute I can ___. Tomorrow we will ___.",
    ),
    ido=[
        dict(prompt="Count my jumps. Stop when the sand stops.", svg=side(sandtimer(220, sand=0), line_of("star", 3, s=60, gap=20), gap=60),
             a="Count the jumps aloud, for example: “I did 15 jumps.”",
             notes="SAY: 'This is a timer. When I turn it, the sand runs down. I will jump until the sand runs out.' "
                   "Turn the timer; the class counts each jump. When the sand runs out: 'Stop! I did ___ jumps before the sand ran out.'"),
        dict(prompt="Explain what we did yesterday. Today is Wednesday.", svg=week({2: "ball", 4: "cookie"}, s=92, hl=3),
             a="Yesterday (Tuesday) we played ball in P.E. Tomorrow (Thursday) we will bake cookies.",
             notes="Point to Wednesday: 'Today is Wednesday.' Point back one day: 'Yesterday was Tuesday. Yesterday we played ball.' "
                   "Point forward one day: 'Tomorrow is Thursday. Tomorrow we will bake cookies.' Walk a finger back (yesterday) and forward (tomorrow)."),
    ],
    wedo=[
        dict(prompt="Count your claps. Stop when the sand stops.", svg=sandtimer(220, sand=0),
             a="Children count their claps, for example: “I did 20 claps.”",
             notes="Turn the timer. Everyone claps and counts together, then stops when the sand runs out. "
                   "ASK: 'How many claps?' All say: 'In 30 seconds I can do ___ claps.' Try again: 'Can we do more this time?'"),
        dict(prompt="Count Ali's pom poms.", svg=side(eggbox(8, total=12, per=6, s=56), sandtimer(160, sand=1), gap=50),
             a="8 pom poms",
             notes="SAY: 'Ali put pom poms in the egg box until the sand ran out.' Touch and count together: 1 to 8. "
                   "All say: 'Ali collected 8 pom poms.' Children try it: drop pom poms into a box until the sand runs out."),
        dict(prompt="1. Find the timer that started. 2. Find the timer that finished.", svg=side(sandtimer(170, sand=0.5), sandtimer(170, sand=0), sandtimer(170, sand=1), gap=46),
             a="just started: the middle timer (all the sand at the top); finished: the right timer (all the sand at the bottom)",
             notes="ASK: 'Where is the sand when we start?' (at the top) 'Where is it when it is finished?' (at the bottom) "
                   "A child points to each. Turn a real timer and watch the sand move from the top to the bottom."),
        dict(prompt="Find the bread that was in the longest.", svg=cards(["bread", "toast", "toast_burnt"], s=150, gap=30),
             a="the dark toast (right): it was in the toaster the longest",
             notes="SAY: 'This bread was not in the toaster. This toast was in for a short time. This toast was in for a long time.' "
                   "ASK: 'Which was in for the longest time? How do you know?' (It is the darkest.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the timer that has finished.", svg=_w(side(sandtimer(170, sand=0), sandtimer(170, sand=1), gap=80)),
             a="the right timer (all the sand at the bottom)"),
        dict(stars=1, prompt="Count Huda's marbles. Circle the number.",
             svg=_w(stack(line_of("marble", 6, s=50, gap=16, col=BLU), numcards([5, 6, 7], w=64, h=76, fs=50, gap=26, write=False), gap=24)),
             a="6"),
        dict(stars=2, prompt="Circle the toast that was in the longest.", svg=_w(cards(["toast", "toast_burnt", "bread"], s=130, gap=26)),
             a="the dark toast (middle)"),
        dict(stars=3, prompt="Draw what you will do tomorrow.", svg=drawspace(420, 220, "Tomorrow"),
             a="a drawing of something the child will do tomorrow; the child says “Tomorrow I will ___.”"),
    ],
    exit=[
        dict(wide=True, prompt="1. Count your claps. 2. Explain what you did yesterday.",
             svg=side(sandtimer(170, sand=0), week({}, s=80, hl=3), gap=50), work="",
             a="any counted number: “In 30 seconds I can do ___ claps.” A past and a future event: “Yesterday I ___. Tomorrow I will ___.”"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 4 · Step 5 · Talk about time"
L["guide_url"] = "https://drive.google.com/file/d/1DVPxaYVl5UXbPyaTKvHd0LOzJP96ja6Q/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children count what they can do before a timer runs out and talk about yesterday, today and tomorrow.</p>
<div class="dnm"><b>Do not miss:</b> the sand timer is the same each time; we count the actions until the sand runs out.</div>
<h4>Key model</h4><p>A 30-second or one-minute sand timer, and a week strip with today marked.</p>
<h4>Avoid</h4><p>Reading clocks and minutes as numbers. Children do not need to know how long 30 seconds is.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: patterns, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Circle the night picture (day and night).</li><li>Count 5 balls.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 5 objects, count actions one by one together (jumps, claps) before the timer games.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>timer</b> = shows how long</li><li><b>yesterday</b> = the day before today</li><li><b>tomorrow</b> = the day after today</li></ul>
<h4>Teacher words</h4><ul><li>“What can you do in one minute?”</li><li>“What did we do yesterday?”</li><li>“What will we do tomorrow?”</li></ul>
<h4>Routine</h4><p>Turn the timer, do the action and count, stop when the sand runs out, say the stem.</p>
<h4>Resources</h4><p>Sand timers (30 seconds and one minute), pom poms and an egg box, beanbags and a hoop, a class week strip (Sunday to Saturday), bread and a toaster (adult only).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Jumps until the sand runs out: count them.</li><li>The week strip: yesterday, today, tomorrow.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes up yesterday and tomorrow:</b> “Yesterday is behind us. Point back.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Claps in 30 seconds, Ali's pom poms, timers that have started or finished, then toast in the toaster for a short or long time.</p>
<h4>Watch for</h4><ul><li><b>Keeps going after the sand runs out:</b> “Watch the sand. Stop when it is all at the bottom.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. A sand timer on each table. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: a finished timer and counting. Leave the toast (★★) and drawing tomorrow (★★★) for children ready to talk about time.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child claps until the sand runs out: “In 30 seconds I can do ___ claps.”</li><li>“What did you do yesterday? What will you do tomorrow?”</li></ul>
<h4>Show call</h4><p>Run the sand timer once more. “Do your action until the sand runs out, then tell me how many.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“In one minute I can ___.” “It takes me ___.” “Yesterday we ___.” “Tomorrow we will ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 4 Step 5 slides and adult-led ideas (tasks in one minute, photos from when we were younger, toast, timers), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at patterns and at longer and shorter.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Say the pattern together: apple, banana, apple ... Lay two real pencils on a start line.")
for p, g in zip(L["prereq"], [
    _gd(intro="Which picture shows night?",
        steps=["Look at the sky in each picture.", "Find the moon.", "Circle the night picture."],
        tools=[TIMER],
        point="At night it is dark and we see the moon. The sun is out in the day.", say="“What do we see at night? How do you know it is night?”", ell="Point and say: “day ... night.”",
        tier2="Day and night picture cards to sort.", watch="Circling the sun. Response: “Is the sun out at night?”"),
    _gd(intro="Count the balls.",
        steps=["Touch each ball once.", "Say one number for each.", "The last number is how many: 5."],
        tools=[{"k": "counters", "n": 5, "color": "red"}, {"k": "tenframe", "count": 5}],
        point="Touch each ball once. The last number tells how many: 5.", say="“How many balls?”", ell="Frame: “There are 5 balls.”",
        tier2="Put a counter on each ball as you count.", watch="Counting a ball twice. Response: “One number for each ball.”",
        stuck="Gate: if counting to 5 is not secure, count actions together (jumps, claps) before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will talk about time.",
                       point="A timer shows how long; yesterday is the day before today, tomorrow is the day after.",
                       ell="Pre-teach 3 words: timer (turn it over), yesterday (point back over the shoulder), tomorrow (point forward).",
                       student="“In one minute I can ___.” “Tomorrow we will ___.” Rehearse: choral, partner, on your own.",
                       tier2="A real sand timer in the child's hands; the class week strip with today marked.")
for p, g in zip(L["ido"], [
    _gd(intro="I will jump until the sand runs out.",
        steps=["Turn the timer over.", "Jump and count each jump.", "Stop when the sand runs out.", "Say: “I did ___ jumps.”"],
        tools=[TIMER, {"k": "counters", "n": 10, "color": "red"}],
        point="The timer shows how long. Count the jumps until the sand stops.", say="“Stop when the sand runs out.”", student="“I did ___ jumps.”",
        ell="Count together aloud.", tier2="Put a cube in a pot for each jump, then count the cubes.",
        watch="Counting after the sand has run out. Response: “Watch the sand. When it stops, we stop.”"),
    _gd(intro="Today is Wednesday. Look at yesterday and tomorrow.",
        steps=["Point to today: Wednesday.", "Step back one day: yesterday, Tuesday.", "Step forward one day: tomorrow, Thursday.", "Say what we did and will do."],
        tools=[{"k": "numbertrack", "from": 1, "to": 7, "marker": 4}],
        point="Yesterday has happened: the day before today. Tomorrow has not happened yet: the day after.", say="“What did we do yesterday?”",
        student="“Yesterday we played ball. Tomorrow we will bake cookies.”", ell="Gesture: point back for yesterday, forward for tomorrow.",
        tier2="Use the class week strip and move a peg.", watch="Saying “tomorrow” for Tuesday. Response: “Tomorrow has not happened yet.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Everyone claps until the sand runs out.",
        steps=["Turn the timer.", "Clap and count together.", "Stop when the sand runs out.", "Say: “In 30 seconds I can do ___ claps.”"],
        tools=[TIMER],
        point="Count claps in a fixed time. The timer is the same, so we can compare how many.", say="“How many claps? How do you know?”", student="“In 30 seconds I can do ___ claps.”",
        ell="Frame: “I can do ___ claps.”", tier2="A partner counts while the child claps.",
        watch="Clapping very fast and losing count. Response: “Clap and count together, slowly.”"),
    _gd(intro="Ali put pom poms in the box. Then the sand stopped.",
        steps=["Touch each pom pom once.", "Count: 1 to 8.", "Say: “Ali collected 8 pom poms.”"],
        tools=[{"k": "tenframe", "count": 8}, TIMER],
        point="Count what was collected before the timer ran out.", say="“How many pom poms?”", student="“Ali collected 8 pom poms.”",
        ell="Frame: “Ali collected ___.”", tier2="Move real pom poms into an egg box as you count.",
        watch="Counting the empty cups. Response: “Count only the pom poms.”"),
    _gd(intro="Three timers. Where is the sand?",
        steps=["Find the timer with sand at the top. It just started.", "Find the timer with sand at the bottom. It is finished."],
        tools=[TIMER],
        point="The sand moves from the top to the bottom as time passes. All at the bottom means finished.", say="“Where is the sand when it is finished?”", student="“This timer has finished.”",
        ell="Words: start, finished. Point up, then down.", tier2="Turn a real timer and watch.",
        watch="Thinking the timer with sand at the top is finished. Response: “The sand has not run down yet.”"),
    _gd(intro="Bread in the toaster for a short time or a long time.",
        steps=["Look at the three pieces.", "The plain bread was not toasted.", "The darkest toast was in the longest.", "Point to it."],
        tools=[TIMER],
        point="A longer time makes a bigger change: the darkest toast was in the toaster longest.", say="“Which was in the toaster the longest? How do you know?”", student="“It is the darkest.”",
        ell="Words: short time, long time.", tier2="Show real toast (adult uses the toaster).",
        watch="Choosing the plain bread. Response: “Was it in the toaster at all?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Two timers. Which has finished?",
        steps=["Look where the sand is.", "Find the timer with all the sand at the bottom.", "Circle it."],
        tools=[TIMER],
        point="Time has passed when all the sand is at the bottom: finished.", ell="Frame: “This timer has finished.”", tier2="Hold a real timer next to the picture.",
        tell="“Finished: all the sand is at the bottom.”", watch="Circling the full top. Response: “Has the sand run down?”"),
    _gd(intro="Huda collected marbles before the sand ran out.",
        steps=["Touch each marble once.", "Count to 6.", "Circle 6."],
        tools=[{"k": "counters", "n": 6, "color": "red"}, {"k": "tenframe", "count": 6}],
        point="Touch each marble once. The last number tells how many were collected.", ell="Frame: “Huda collected 6 marbles.”", tier2="Put a counter on each marble.",
        tell="“Touch each marble once.”", watch="Circling 7 (counted one twice). Response: “Count again, touch each one.”"),
    _gd(intro="Which toast was in the toaster the longest?",
        steps=["Look at the three pieces.", "Find the darkest toast.", "Circle it."],
        tools=[TIMER],
        point="★★ The longer in the toaster, the darker the toast.", ell="Frame: “It was in for a long time.”", tier2="Talk it through: “not in, a short time, a long time.”",
        tell="“The darkest one was in the longest.”", watch="Circling the plain bread. Response: “Was the bread in the toaster?”"),
    _gd(intro="Draw something you will do tomorrow.",
        steps=["Think: what will I do tomorrow?", "Draw it in the box.", "Say: “Tomorrow I will ___.”"],
        tools=[{"k": "numbertrack", "from": 1, "to": 7, "marker": 4}],
        point="★★★ Tomorrow has not happened yet. Draw something that will happen.", ell="Frame: “Tomorrow I will ___.”", tier2="Look at the class week strip first.",
        tell="“Tomorrow is the day after today.”", watch="Drawing something from yesterday. Response: “Has it happened yet?”",
        reveals="Uses tomorrow for a future event. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Clap until the sand runs out, then talk about yesterday and tomorrow.",
        steps=["Turn the timer.", "Clap and count.", "Stop when the sand runs out.", "Say what you did yesterday and will do tomorrow."],
        tools=[TIMER],
        point="Count actions in a fixed time; use yesterday and tomorrow.", reveals="Counts against the timer and uses past and future words. Note who mixes up yesterday and tomorrow.",
        ell="Frames: “In 30 seconds I can do ___ claps.” “Yesterday I ___.”", tier2="Point back and forward on the week strip.",
        watch="Mixing up yesterday and tomorrow. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([6, 7, 8]), _E[1], _E[0], w.one_more("ball", 5, [5, 6, 7], when="last month")])
