"""PK4 · 1 more (Block 5).
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 4: the teaching slides (a five frame and fruit: 1 more than
3, 1, 2, 4; 1 more than ___ is ___; make a number on the five frame, point to it on the track, show 1 more), the step page
(notes and guidance, key questions, sentence stems, adult-led activities: five frames and 1 to 5 tracks, The Very Hungry
Caterpillar with cubes, a 5-page counting book, a bus route with stops, staircase towers with a missing tower) and its
Guide D teaching guide. Sheet ideas: MW4K Adding One Set sheets. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _place, _size, _w
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, numcards, line_of, grid_of, fiveframe, track,
                        towers, balance, drawbox, INK, BLU)

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)


def _qbox(s=80):
    """an empty dashed box with a ? (what comes next)."""
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="10" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                                  f'<text x="{4+s/2}" y="{4+s*0.72}" font-family="Andika, Lexend, sans-serif" font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')


def _arrow(w=70, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-16}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-20},{h/2-12} {w-2},{h/2} {w-20},{h/2+12}" fill="{INK}"/>')


def _plus1(base, kind, s=90, col=None):
    """a group, then 1 more of the same picture with a green ring round it."""
    extra = svg._svg(s + 20, s + 20, pkpic(kind, 10 + s / 2, 10 + s / 2, s, col) +
                     f'<circle cx="{10+s/2}" cy="{10+s/2}" r="{s/2+7}" fill="none" stroke="#3f9b3a" stroke-width="4" stroke-dasharray="7 5"/>')
    return side(base, caption(extra, "1 more", fs=24), gap=40)


def _dish(n, kind="date", s=96, W=360, H=230):
    """a big oval dish with n pictures on the left side (room on the right to draw 1 more)."""
    b = (f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-6}" ry="{H/2-6}" fill="white" stroke="{INK}" stroke-width="2.8"/>'
         f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-30}" ry="{H/2-28}" fill="none" stroke="#c9ccd1" stroke-width="2"/>')
    spots = [(W * 0.24, H * 0.5), (W * 0.4, H * 0.5), (W * 0.56, H * 0.5), (W * 0.72, H * 0.5)]
    for x, y in spots[:n]:
        b += pkpic(kind, x, y, s)
    return svg._svg(W, H, b)


def _vase(n, W=300, H=300):
    """a vase with n flowers on long stems, with room for 1 more."""
    xs = [W * 0.2, W * 0.38, W * 0.56, W * 0.74, W * 0.9][:n]
    b = ""
    for i, x in enumerate(xs):
        top = H * (0.22 if i % 2 == 0 else 0.3)
        b += f'<path d="M{W*0.5},{H*0.68} Q{(x+W*0.5)/2},{H*0.5} {x},{top}" fill="none" stroke="#3f9b3a" stroke-width="5"/>'
        b += pkpic("flower", x, top, 62, ["#e85d9a", "#f2c300", "#7b4bb7", "#2f6fd1", "#d33"][i])
    b += f'<path d="M{W*0.34},{H*0.62} L{W*0.66},{H*0.62} L{W*0.62},{H-6} L{W*0.38},{H-6} Z" fill="#7cc4f0" stroke="{INK}" stroke-width="2.8"/>'
    return svg._svg(W, H, b)


def _days(rows, s=84, gap=16):
    """The Very Hungry Caterpillar: a row of food for each day (1, 2, 3, ...); a None row is dashed rings (?)."""
    body, y = "", 4
    for kind, n in rows:
        for i in range(n):
            cx, cy = 4 + s / 2 + i * (s + gap), y + s / 2
            body += (pkpic(kind, cx, cy, s) if kind else
                     f'<circle cx="{cx}" cy="{cy}" r="{s/2-3}" fill="white" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="7 5"/>')
        y += s + gap
    w = max(n for _, n in rows) * (s + gap) - gap + 8
    return svg._svg(w, y - gap + 4, body)


from defs.k_number_bonds_to_10 import wshapes
from defs._pk_a import dice, pos

L = dict(
    id="PK_1_more", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "cube", "numberline"],
    grade="PK4",
    title="1 more",
    ican="I can find 1 more.",
    ccss="K.CC.B.4",
    wrm="WRM Reception · Autumn Block 5 · Step 4",
    warm_domains=["Mass", "Shapes"],
    warm=[
        dict(low=dict(q=f'Feather or brick: circle the <b>heavier</b> one.{V(balance("feather", "brick", heavy="right"))}', a="the brick (its side is down)", slide="Feather or brick: circle the heavier one."),
             high=dict(q=f'Dog or cat: circle the <b>lighter</b> one.{V(balance("dog", "cat", heavy="left"))}', a="the cat (its side is up)", slide="Dog or cat: circle the lighter one.")),
        dict(low=dict(q=f'Circle the <b>circle</b>.{V(choose(["tri_thin", "circle", "triangle"], s=70, write=False))}', a="the middle shape", slide="Circle the circle."),
             high=dict(q=f'Circle the shape with <b>3 corners</b>.{V(choose(["jarlid", "bun", "tile"], s=70, write=False))}', a="the blue triangle (on the right)", slide="Circle the shape with 3 corners.")),
    ],
    prereq=[
        dict(q=f'How many strawberries? Touch and count.{V(line_of("strawberry", 4, s=70, gap=26))}', a="4", slide="How many strawberries? Touch and count."),
        dict(q=f'Which number comes next?{V(side(numcards([1, 2, 3], w=64, h=76, fs=50, gap=16, write=False), _qbox(68), gap=16))}', a="4", slide="1, 2, 3, ... Which number comes next?"),
    ],
    intro=dict(
        vocab=[("1 more", "the next number when we count"), ("next", "the number just after: 1 more"), ("now", "how many there are after")],
        svg=side(fiveframe(3, s=64), _arrow(), fiveframe(4, s=64), gap=20),
        rule="1 more is the next number when we count.",
        stem="1 more than ___ is ___.",
    ),
    ido=[
        dict(prompt="3 strawberries. 1 more. How many now?", svg=_plus1(fiveframe(3, "strawberry", s=110), "strawberry", s=96),
             a="4. “1 more than 3 is 4.”",
             notes="SAY: 'There are 3 strawberries on the five frame.' Count: 1, 2, 3. DO: Put 1 more in the next box. SAY: 'I don't start again. 3 ... 4.' "
                   "Point to the track: '4 comes after 3.' All say: '1 more than 3 is 4.' Children show 3 fingers, then put up 1 more: 4."),
        dict(prompt="1 counter. 1 more. How many now?", svg=_plus1(fiveframe(1, s=110), "counter", s=96),
             a="2. “1 more than 1 is 2.”",
             notes="SAY: 'There is 1 counter.' Put 1 more: 'Now there are 2.' Point to 1 on the track, then step to 2. SAY: '1 more than 1 is 2. The next number.' "
                   "Children hold up 1 finger, then 2."),
    ],
    wedo=[
        dict(prompt="2 apples. 1 more. How many now?", svg=_plus1(fiveframe(2, "apple", s=110), "apple", s=96),
             a="3. “1 more than 2 is 3.”",
             notes="ASK: 'How many apples?' (2) 'If we put 1 more, how many?' A child adds a real counter on the class five frame. Count forwards from 2: '2 ... 3.' "
                   "A child points to 3 on the number track. All say: '1 more than 2 is 3.'"),
        dict(prompt="4 balls. 1 more. Is the five frame full?", svg=_plus1(fiveframe(4, "ball", s=110), "ball", s=96),
             a="5. The five frame is full. “1 more than 4 is 5.”",
             notes="ASK: 'How many balls?' (4) 'How many gaps?' (1) Put 1 more: 'Now it is full. 4 ... 5.' Children jump from 4 to 5 on a floor number track. "
                   "All say: '1 more than 4 is 5.'"),
        dict(prompt="Which tower is missing?", svg=towers([1, 2, None, 4, 5], s=48, gap=30),
             a="the tower of 3 (1 more than 2)",
             notes="Build cube towers of 1, 2, 4 and 5 in a staircase with a gap. ASK: 'Each tower is 1 more. What goes here?' A child builds it: 2 cubes, then 1 more: 3. "
                   "Point along the staircase: '1, 2, 3, 4, 5. Each one is 1 more.'"),
        dict(prompt="The hungry caterpillar eats 1 more each day. How many on day 4?", svg=_days([("apple", 1), ("pear", 2), ("plum", 3), (None, 4)]),
             a="4 strawberries on day 4 (1 more than 3)",
             notes="Tell the story: 'On Monday the caterpillar ate 1 apple. On Tuesday, 2 pears. On Wednesday, 3 plums.' Point to each row and count. "
                   "ASK: 'On Thursday the caterpillar ate 1 more. How many strawberries?' Children build it with cubes: 3 and 1 more: 4. All say: '1 more than 3 is 4.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 1 more date on the dish.", svg=_w(_dish(3)),
             a="1 date drawn; now there are 4 dates"),
        dict(stars=1, prompt="2 balls. 1 more. How many now? Circle the number.",
             svg=_w(stack(side(line_of("ball", 2, s=78, gap=20), one("ball", 78, "#3f9b3a"), gap=40), numcards([2, 3, 4], w=70, h=84, fs=54, gap=24), gap=24)),
             a="3"),
        dict(stars=2, prompt="Here are 3 ducks. Circle the group with 1 more.",
             svg=_w(stack(frame(line_of("duck", 3, s=68, gap=14), pad=10, fill="#fff7d6"), side(F(grid_of("duck", 4, per=2, s=56, gap=12)), F(grid_of("duck", 5, per=3, s=56, gap=12)), gap=24), gap=26)),
             a="the group of 4 ducks (on the left)"),
        dict(stars=3, prompt="Draw 1 more flower.", svg=_w(_vase(4)),
             a="1 flower drawn; 5 flowers"),
    ],
    exit=[
        dict(wide=True, prompt="Put 1 more counter. Point to how many now on the track.", svg=side(fiveframe(3, s=96), track(1, 5, s=84), gap=60), work="",
             a="4 (“1 more than 3 is 4”), points to 4; then 1 more than 4 is 5"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 4), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 4 · 1 more"
L["guide_url"] = "https://drive.google.com/file/d/1XFYM9h3oRpqJ9NjtZj1XJBJYRFq7LJNB/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1 more is the next number when we count. Children put 1 more and say: “1 more than ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> count forwards from the number you have. Do not start again from 1.</div>
<h4>Key model</h4><p>A five frame and a 1 to 5 number track side by side: put 1 more counter, step one place along.</p>
<h4>Avoid</h4><p>The + and = signs and number sentences. Numbers past 5.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, shape, position, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 4 strawberries.</li><li>Say the number after 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say the number after 1, 2, 3 and 4, pause. Chant 1 to 5 on a floor track, stopping and saying the next number.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>1 more</b> = the next number when we count</li><li><b>next</b> = the number just after: 1 more</li><li><b>now</b> = how many there are after</li></ul>
<h4>Teacher words</h4><ul><li>“How many now?”</li><li>“What is 1 more than ___?”</li><li>“Which number comes next?”</li></ul>
<h4>Routine</h4><p>Say how many, put 1 more, count forwards, point to the next number, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 strawberries, put 1 more: count forwards, 4.</li><li>1 counter, put 1 more: 2.</li><li>Step along the track each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts from 1 again:</b> “We know there are 3. Start at 3: 3 ... 4.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>1 more than 2 and 4 on the five frame, a staircase of cube towers with one missing, then The Very Hungry Caterpillar with cubes.</p>
<h4>Watch for</h4><ul><li><b>Adds 2 by mistake:</b> “1 more is just one. Show me 1 finger.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Counters and a five frame on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: put 1 more, say how many now. Leave the groups (★★) and the flowers (★★★) until 1 more than 2 and 3 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child puts 1 more counter on the 3: “1 more than 3 is 4.” Points to 4 on the track.</li><li>If time: “What is 1 more than 4?” Child steps to 5.</li></ul>
<h4>Show call</h4><p>Show a tower of 2 cubes and a tower of 3. “Is this 1 more? How do you know?” A child puts the towers side by side.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“1 more than ___ is ___.” “Now there are ___.”</p><h4>Support</h4><p>A five frame and counters: add a real counter before drawing.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 4 slides and adult-led ideas (five frames and 1 to 5 tracks, The Very Hungry Caterpillar with cubes, a 5-page counting book, a bus route, staircase towers); sheet ideas from the MW4K Adding One Set sheets, redrawn. Materials: five frames, counters, multilink cubes, a floor number track 1 to 5, The Very Hungry Caterpillar book.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; trace each shape with a finger; hold a real ball and box; hold a real teddy and a brick.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the strawberries. How many?",
        steps=["Touch each strawberry once.", "Say one number for each strawberry.", "Say the last number: 4."],
        tools=[{"k": "counters", "n": 4, "color": "red"}, {"k": "tenframe", "count": 4}],
        point="Count 4 objects. Touch each one once, so each strawberry gets one number. The last number tells how many.", say="“How many strawberries? How do you know?”", ell="Frame: “There are 4 strawberries.”",
        tier2="Put a counter on each strawberry as you count.",
        watch="Touching one twice. Response: “One number for each strawberry. Put a counter on it so you know it is counted.”"),
    _gd(intro="In this problem we say 1, 2, 3. Which number is next?",
        steps=["Point to 1, 2, 3 on the track.", "Step one place.", "Say the next number: 4."],
        tools=[{"k": "numbertrack", "from": 1, "to": 4, "hide": [4], "marker": 3}, {"k": "counters", "n": 3, "color": "red"}],
        point="Each number we say is 1 more than the one before. After 3 comes 4.", say="“1, 2, 3, ... what comes next? Hold up 1 more finger.”", ell="Count with fingers: 1, 2, 3, then the next finger.",
        tier2="Walk along a floor track 1 to 5.",
        watch="Saying 5. Response: “Count with me: 1, 2, 3. Put up just 1 more finger. How many? 4.”",
        stuck="Gate: if a child cannot say the next number, chant 1 to 5 on a floor track before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: 1 more, next, now.", point="1 more is the next number when we count.",
                       ell="Pre-teach 3 words: 1 more (hold up 1 more finger), next (step forward), now (point down: here, now).",
                       student="“1 more than ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Add a real counter to a five frame and step one place on a floor track.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we put 1 more strawberry. There are 3.",
        steps=["Count the strawberries: 1, 2, 3.", "Put 1 more in the next box.", "Count forwards: 3 ... 4.", "Say: “1 more than 3 is 4.”"],
        tools=[{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 3}],
        point="1 more makes the group 1 bigger. We already have 3, so we count on from 3: 4.", say="“Don't start again. We know there are 3. 1 more: 3 ... 4.”", student="“1 more than 3 is 4.”",
        ell="Show 3 fingers, put 1 more up: “1 more. Now 4.”", tier2="Add a real strawberry or counter to the five frame. Point: 3 here, 1 more here, 4 now.",
        watch="Counting all from 1. Response: “We know there are 3. Point to the last one: 3. The new one is 4.”"),
    _gd(intro="In this problem we put 1 more counter. There is 1.",
        steps=["Count the counter: 1.", "Put 1 more in the next box.", "Step from 1 to 2 on the track.", "Say: “1 more than 1 is 2.”"],
        tools=[{"k": "tenframe", "count": 1}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 1}],
        point="1 more than 1 is 2. Adding 1 makes the next number when we count.", say="“What is the next number after 1? Why? We put 1 more.”", student="“1 more than 1 is 2.”",
        ell="1 finger, then 1 more finger: “Now 2.”", tier2="Step from 1 to 2 on a floor track. One step is 1 more.",
        watch="Saying 1 again. Response: “We put 1 more. Look: is it the same? Count: 1, 2.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we put 1 more apple. There are 2.",
        steps=["Count the apples: 1, 2.", "Put 1 more counter in the next box.", "Count forwards: 2 ... 3.", "Say: “1 more than 2 is 3.”"],
        tools=[{"k": "tenframe", "count": 2}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 2}],
        point="1 more than 2 is 3. One more apple makes the group 1 bigger, so it is the next number.", say="“How many now? How do you know?”", student="“1 more than 2 is 3.”",
        ell="Frame: “1 more than ___ is ___ because we put 1 more.”", tier2="Put 1 more real counter. Point to the 2, then the new one: “2 ... 3.”",
        watch="Saying 4. Response: “We added 1. Show me 1 finger. Count on from 2: 3.”"),
    _gd(intro="In this problem we put 1 more ball. There are 4.",
        steps=["Count the balls: 4.", "Point to the gap: 1 box.", "Put 1 more: 4 ... 5. It is full.", "Say: “1 more than 4 is 5.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 4}],
        point="1 more than 4 is 5. 4 balls leave 1 gap, so 1 more fills the five frame.", say="“Is it full now? How do you know it is 5?”", student="“1 more than 4 is 5.”",
        ell="Pat each box: “full”. Frame: “It is 5 because it is full.”", tier2="Jump from 4 to 5 on a floor track.",
        watch="Thinking 1 more than 4 is 6. Response: “Look: 1 gap, 1 more ball. Every box is full. Full is 5.”"),
    _gd(intro="In this problem we find the missing tower. Each tower is 1 more.",
        steps=["Point to each tower: 1, 2, gap, 4, 5.", "Find the tower before the gap: 2.", "Say: “1 more than 2 is 3.”", "Build the tower of 3."],
        tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [3]}, {"k": "tenframe", "count": 2}],
        point="Each tower is 1 more than the one before: 1 more cube makes the next number.", say="“What goes in the gap? How do you know?”", student="“3. It is 1 more than 2.”",
        ell="Point along the towers: 1, 2, ?, 4, 5.", tier2="Build the towers with real cubes.",
        watch="Building 4 cubes. Response: “Stand it next to the 2. Is it just 1 cube taller? 1 more than 2 is 3.”"),
    _gd(intro="In this problem we find how many on day 4. The caterpillar eats 1 more each day.",
        steps=["Count each day: 1, 2, 3.", "Day 4 is 1 more than 3.", "Count forwards: 3 ... 4.", "Say: “1 more than 3 is 4.”"],
        tools=[{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 1, "to": 5, "hide": [4], "marker": 3}],
        point="The caterpillar eats 1 more each day, so each day is the next number: 1, 2, 3, then 4.", say="“The caterpillar ate 1 more. How many on Thursday? How do you know?”", student="“1 more than 3 is 4.”",
        ell="Say the days and show fingers: 1, 2, 3, 4.", tier2="Build each day with cubes.",
        watch="Saying 3 for Thursday. Response: “Did the caterpillar eat 1 more? 3 and 1 more: 3 ... 4.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we draw 1 more date. There are 3.",
        steps=["Count the dates: 3.", "Draw 1 more date.", "Count forwards: 3 ... 4."],
        tools=[{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 3}],
        point="Draw 1 more: the dish gets 1 bigger. 3 dates, 1 more: 4.", ell="Frame: “Now there are 4 dates.”", tier2="Put 1 more real counter on the dish first.",
        tell="“Draw just one. 1 more is one.”",
        watch="Drawing 2 or more. Response: “1 more is just one. Count from 3: 4. Cross out the extra.”"),
    _gd(intro="In this problem we find 1 more than 2.",
        steps=["Count the balls: 2.", "1 more: count forwards, 2 ... 3.", "Find the 3 card.", "Circle 3."],
        tools=[{"k": "numbertrack", "from": 1, "to": 5, "marker": 2}, {"k": "tenframe", "count": 2}],
        point="2 balls and 1 more is 3. On the track, 1 more is one step along.", ell="Frame: “1 more than 2 is 3.”", tier2="Put a finger on 2, then step one place.",
        tell="“The next number.”",
        watch="Circling 2. Response: “We put 1 more ball. Count all the balls: 3. Step one place along.”"),
    _gd(intro="In this problem we find the group with 1 more. There are 3 ducks.",
        steps=["Count the ducks at the top: 3.", "Say: “1 more than 3 is 4.”", "Count each group.", "Circle the group of 4."],
        tools=[{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 3}],
        point="★★ 1 more than 3 is 4. The group with 1 more has 1 extra duck.", ell="Frame: “This group has 4. It is 1 more.”", tier2="Put 3 counters, then 1 more. Match the counters to the ducks in each group.",
        tell="“1 more than 3 is 4.”",
        watch="Circling the 5 (more). Response: “Count it: 5. Is that 1 more than 3? 3 ... 4 ... 5. That is 2 more.”"),
    _gd(intro="In this problem we draw 1 more flower. There are 4.",
        steps=["Count the flowers: 4.", "Draw 1 more flower.", "Count forwards: 4 ... 5."],
        tools=[{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 4}],
        point="★★★ 1 more than 4 is 5. One more flower is the next number.", ell="Frame: “Now there are 5 flowers.”", tier2="Count 4 real flowers or counters, put 1 more.",
        tell="“Count forwards from 4.”",
        watch="Counting from 1 every time. Response: “We know there are 4. Start at 4. 1 more: 5.”", reveals="Counts forwards from 4 to find 1 more. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we put 1 more counter. There are 3.",
        steps=["Count the counters: 3.", "Put 1 more counter in the next box.", "Say: “1 more than 3 is 4.”", "Point to 4 on the track."],
        tools=[{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 3}],
        point="Put 1 more and say how many; 1 more is the next number, one step along the track.", reveals="Says “1 more than 3 is 4” and points to 4, then 5. Note who counts from 1 each time.",
        ell="Frame: “1 more than ___ is ___.”", tier2="Allow the child to add a real counter.",
        watch="Pointing to 3 on the track. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q=f'Count the dots.{V(dice(3, s=130))}', a="3", slide="Count the dots.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the triangle.{V(wshapes("circle", "tri", "square"))}', a="the triangle (in the middle)", slide="Circle the triangle.", strand="Shape", when="last month", calc=False),
    dict(q=f'Circle the ball <b>in</b> the box.{V(side(F(pos("ball", "front", "box", W=170, H=140)), F(pos("ball", "in", "box", W=170, H=140)), gap=24))}',
         a="the second picture (the ball is in the box)", slide="Circle the ball in the box.", strand="Position", when="last week", calc=False),
    dict(q=f'Circle the <b>heavier</b> one.{V(balance("teddy", "brick", heavy="right"))}', a="the brick (its side is down)", slide="Circle the heavier one.", strand="Mass", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will find 1 more."


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)


TF5 = lambda n: {"k": "tenframe", "count": n, "frames": 1}
NT5 = lambda m, **k: {"k": "numbertrack", "from": 1, "to": 5, "marker": m, **k}
FG = lambda n: {"k": "fingers", "n": n}
_add26(L, {
    "prereq": [
        (None, None, _S(["Put a counter on each strawberry.", "Count the counters: 1, 2, 3, 4."], ["Draw 4 dots.", "Tick each dot as you count."],
                        "“One number for each strawberry. The last number is how many: 4.”", [{"k": "counters", "n": 4, "color": "red"}, FG(4)])),
        (None, None, _S(["Show 1, 2, 3 fingers.", "Put up 1 more finger. Count: 4."], ["Point to 1, 2, 3 on the track.", "Step 1 box along: 4."],
                        "“The next number is 1 more: after 3 comes 4.”", [NT5(3, hide=[4]), FG(3)])),
    ],
    "ido": [
        (None, None, _S(["Put 3 counters on a five frame.", "Put 1 more in the next box.", "Count forwards from 3: 4."], ["Point to 3 on the track.", "Step 1 box along: 4."],
                        "“We already have 3. 1 more: 3 ... 4.”", [TF5(3), NT5(3)])),
        (None, None, _S(["Put 1 counter on a five frame.", "Put 1 more. Count: 2."], ["Show 1 finger. Put up 1 more: 2.", "Step from 1 to 2 on the track."],
                        "“1 more than 1 is 2: the next number.”", [TF5(1), FG(1)])),
    ],
    "wedo": [
        (None, None, _S(["Put 2 counters on a five frame.", "Put 1 more. Count forwards: 2 ... 3."], ["Point to 2 on the track.", "Step 1 box along: 3."],
                        "“1 more apple makes the group 1 bigger: 3.”", [TF5(2), NT5(2)])),
        (None, None, _S(["Put 4 counters on a five frame.", "Find the gap: 1 box.", "Put 1 more. It is full: 5."], ["Point to 4 on the track.", "Step 1 box along: 5."],
                        "“4 and 1 more fills the five frame. Full is 5.”", [TF5(4), NT5(4)])),
        (None, None, _S(["Build cube towers of 1, 2, 4 and 5 in a staircase.", "Build the tower of 2 again. Add 1 cube: 3.", "Put it in the gap."],
                        ["Point along the towers: 1, 2, ?, 4, 5.", "The number after 2 on the track is 3."], "“Each tower is 1 cube more. 1 more than 2 is 3.”",
                        [NT5(2, hide=[3]), {"k": "objects", "kind": "cube", "n": 3, "color": "blue"}])),
        (None, None, _S(["Make each day with cubes: 1, 2, 3.", "Make day 4: 3 cubes and 1 more.", "Count: 4."], ["Point to 3 on the track.", "Step 1 box along: 4."],
                        "“Each day is 1 more. 1 more than 3 is 4.”", [{"k": "objects", "kind": "cube", "n": 4, "color": "red"}, NT5(3, hide=[4])])),
    ],
    "youdo": [
        (None, None, _S(["Put 3 counters on a plate.", "Put 1 more. Count from 3: 4."], ["Draw 1 date in the space.", "Count all the dates: 4."],
                        "“1 more is just one: 3 ... 4.”", [TF5(3), {"k": "counters", "n": 3, "color": "red"}])),
        (None, None, _S(["Put 2 balls on the table.", "Put 1 more ball. Count: 3."], ["Point to 2 on the track.", "Step 1 box along: 3. Circle 3."],
                        "“2 balls and 1 more ball is 3.”", [{"k": "objects", "kind": "ball", "n": 3}, NT5(2)])),
        (None, None, _S(["Make 3 counters. Put 1 more: 4.", "Match your 4 counters to each group of ducks.", "The group that matches is 1 more."],
                        ["Point to 3 on the track.", "Step 1 box along: 4. Find the group of 4."], "“1 more than 3 is 4, not 5.”",
                        [TF5(3), {"k": "dotcards", "n": 4}, NT5(3)])),
        (None, None, _S(["Put 4 flowers or counters in a cup.", "Put 1 more. Count forwards from 4: 5."], ["Show 4 fingers. Put up 1 more: 5.", "Draw 1 more flower."],
                        "“We know 4. 1 more: 5.”", [TF5(4), FG(4)])),
    ],
    "exit": [
        (None, None, _S(["Put 3 counters on a five frame.", "Put 1 more. Count: 4.", "Stand on 4 on a floor track."], ["Point to 3 on the track.", "Step 1 box along: 4."],
                        "“1 more than 3 is 4: one step along.”", [TF5(3), NT5(3)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 3."],
          point="We see 3 dots in a line on the dice. The last number we say tells how many.", ell="Frame: “There are 3 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 3}],
          support=_S(["Put 3 counters on the dots.", "Move each one as you count: 1, 2, 3."], ["Draw 3 dots.", "Tick each dot as you count."],
                     "“The last number tells how many: 3.”", [{"k": "dotcards", "n": 3}, {"k": "dice", "n": 1, "value": 3}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 corners.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
          support=_S(["Hold a circle, a triangle and a square block.", "Touch each corner and count."], ["Draw a triangle.", "Dot its 3 corners."],
                     "“3 corners, 3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["vertices"]}])),
    _gd26(intro="In this box we find the ball in the box.", steps=["Look at each picture.", "Find the ball inside the box.", "Circle that picture."],
          point="In means inside something: the box is all around the ball.", ell="Frame: “The ball is in the box.”", tier2="Put a real ball in, then in front of, a box.",
          watch="Circling the ball in front of the box. Response: “Is the ball inside?”", tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball in a box. Say “in”.", "Put it in front of the box. Say “in front of”."], ["Point to the box in each picture.", "Is the ball inside it?"],
                     "“In means inside.”", [{"k": "position", "obj": "ball", "hide": True}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for “heavier”.",
          tier2="Hold a teddy in one hand and a brick in the other.", watch="Circling the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a teddy and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["cube", "cube", "cube"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_T5 = lambda m, **k: b.NT(1, 5, marker=m, **k)
_MORE = lambda n, item: b.SM("plate", item, n, 1, "join", show="pictures")
set_best(L, {
    "warm": [
        [b.DI(3), b.DC(3, "dice"), b.CM(3, "star", "line")],
        [b.S2("circle", "triangle", "square", show=["vertices"], hide=True), b.PB(["triangle", "square"])],
        [b.POS("ball"), b.PS("table", [["ball", "in", "box"]], ask="in")],
        [b.BAL(["teddy"], ["cube", "cube", "cube"]), b.BAL(["teddy"], ["cube"])],
    ],
    "prereq": [
        [b.CM(4, "apple", "line"), b.CN(4, color="red"), b.FV(4)],
        [_T5(3, hide=[4]), b.FG(3), b.NC(1, 5, hide=[4])],
    ],
    "ido": [
        [b.FV(3), _MORE(3, "apple"), _T5(3, hide=[4])],
        [b.FV(1), b.FG(1), _T5(1, hide=[2])],
    ],
    "wedo": [
        [b.FV(2), _MORE(2, "apple"), _T5(2, hide=[3])],
        [b.FV(4), _T5(4, hide=[5]), b.FG(4)],
        [b.CT(1, 2), _T5(2, hide=[3]), b.UM(("2", 2, "blue"), ("3", 3, "red"), mode="height", unit="cubes", units=True)],
        [b.CT(3, 4), _T5(3, hide=[4]), b.FV(3)],
    ],
    "youdo": [
        [b.FV(3), _MORE(3, "apple"), _T5(3, hide=[4])],
        [b.OB("ball", 2), _T5(2, hide=[3]), b.FV(2)],
        [b.ML(3, 4, "fish", "fish"), b.FV(3), _T5(3, hide=[4])],
        [b.FV(4), b.FG(4), _T5(4, hide=[5])],
    ],
    "exit": [
        [b.FV(3), _T5(3, hide=[4]), b.FG(3)],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(3, color="red"), b.DI(3)), (b.PB(["triangle", "square"]), b.S2("circle", "triangle", "square", show=["vertices"])),
             (b.PS("table", [["ball", "in", "box"], ["ball", "in front of", "box"]], ask="in"), b.POS("ball")),
             (b.BAL(["teddy"], ["cube", "cube", "cube"]), b.BAL(["teddy"], ["cube", "cube", "cube"]))],
    "prereq": [(b.CM(4, "apple", "line"), b.DC(4, "line")), (b.FG(3), _T5(3, hide=[4]))],
    "ido": [(b.FV(3), _T5(3)), (b.FV(1), b.FG(1))],
    "wedo": [(b.FV(2), _T5(2)), (b.FV(4), _T5(4)), (b.CT(2, 3), _T5(2, hide=[3])), (b.CT(3, 4), _T5(3, hide=[4]))],
    "youdo": [(b.CN(4, color="red"), b.OB("apple", 3)), (b.OB("ball", 3), _T5(2)), (b.ML(4, 4, "counter", "fish"), _T5(3)), (b.FV(4), b.FG(4))],
    "exit": [(b.FV(3), _T5(3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dice', 'n': 1, 'value': 3}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the ball in the box.', answer=2, at=2, correct_when='Points to the second picture (the ball is in the box)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many strawberries on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'marker': 3, 'hide': [4]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “1 more than 3 is 4.”', tool={'k': 'tenframe', 'count': 3, 'five': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. “1 more than 1 is 2.”', tool={'k': 'tenframe', 'count': 1, 'five': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “1 more than 2 is 3.”', tool={'k': 'tenframe', 'count': 2, 'five': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. The five frame is full. “1 more than 4 is 5.”', tool={'k': 'tenframe', 'count': 4, 'five': True}),
        dict(mode='point', prompt='Point to the tower that is missing.', correct_when='Points to the tower of 3 (1 more than 2)', tool={'k': 'cube', 'towers': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 strawberries on day 4 (1 more than 3)', tool={'k': 'cube', 'towers': [3, 4]}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 1 more counter on the dish.', correct_when='Builds it: 1 date drawn; now there are 4 dates', tool={'k': 'tenframe', 'count': 3, 'five': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'objects', 'kind': 'ball', 'n': 2}),
        dict(mode='point', prompt='Point to the group with 1 more.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the group of 4 ducks (on the left)', tool={'k': 'matchline', 'a': 3, 'b': 4, 'kind_a': 'fish', 'kind_b': 'fish'}),
        dict(mode='build', prompt='Put 1 more counter.', correct_when='Builds it: 1 flower drawn; 5 flowers', tool={'k': 'tenframe', 'count': 4, 'five': True}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 (“1 more than 3 is 4”), points to 4; then 1 more than 4 is 5', tool={'k': 'tenframe', 'count': 3, 'five': True}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _counted(pic, xs, labels, fs=30):
    """the picture with counting numbers under it (x centers xs); a None label is a dashed ? box: the step children do."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    for x, t in zip(xs, labels):
        if t is None:
            body += (f'<rect x="{x-22}" y="{h+6}" width="44" height="44" rx="8" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="7 5"/>'
                     f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
        else:
            body += f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">{t}</text>'
    return svg._svg(w, h + 56, body)


# decision 7: a partly worked We Do 1 (the I Do type): 3 ducks are counted (1, 2, 3); children count the 1 more duck
_base = fiveframe(3, "duck", s=110)
_more = svg._svg(116, 116, "")
_xs = [4 + 55 + i * 110 for i in range(3)] + [_size(_base)[0] + 40 + _size(caption(_more, "1 more", fs=24))[0] / 2]
add_problem(L, "wedo", dict(prompt="3 ducks. 1 more. How many now?", svg=_counted(_plus1(_base, "duck", s=96), _xs, ["1", "2", "3", None]),
                            a="4. “1 more than 3 is 4.”",
                            notes="Partly worked: the 3 ducks in the frame are counted (1, 2, 3). Children count the 1 more duck and say how many now. "
                                  "SAY: 'We counted 1, 2, 3. 1 more duck. Do not start again. 3 ... ?' All say: '1 more than 3 is 4.'"),
            dict(intro="In this problem we finish the last step.", point="3 ducks are counted. 1 more is the next number: 3 ... 4. 1 more than 3 is 4.",
                 steps=["Point to the counted ducks: 1, 2, 3.", "Point to the 1 more duck.", "Children say the next number: 4."],
                 say="“We counted 1, 2, 3. Touch the 1 more duck. What number comes next?”", student="“1 more than 3 is 4.”",
                 ell="Frame: “Now there are ___.” Show 3 fingers, put 1 more up.", tier2="Put 3 counters on a five frame. Add 1. Count all.",
                 watch="Saying 3 (does not count the new duck). Response: “Touch the new duck. We say the next number: 4.”",
                 stuck="Reteach the prerequisite: say the next number: count 1, 2, 3 with fingers, then “what comes next?” on a 1 to 5 track.",
                 tools=[TF5(3), NT5(3)]),
            _S(["Put 3 counters on a five frame.", "Put 1 more in the next box.", "Count on: 3 ... 4."], ["Point to 3 on the track.", "Step 1 box along: 4."],
               "“1 more than 3 is 4.”", [TF5(3), NT5(3)]),
            best=[_MORE(3, "duck"), b.FV(3), _T5(3, hide=[4])], tools=(b.FV(3), _T5(3)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4,
                          correct_when='Shows 4 (fingers or the 4 card): 4. “1 more than 3 is 4.”', tool={'k': 'tenframe', 'count': 3, 'five': True}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: ___ and 1 more, how many now? circle the number (fish 3, balls 2, cars 1)
def _more1(n, kind, plural, at):
    prob = dict(stars=1, prompt=f"{n} {plural if n > 1 else kind}. 1 more. How many now? Circle the number.",
                svg=_w(stack(side(line_of(kind, n, s=78, gap=20), one(kind, 78, "#3f9b3a"), gap=40), numcards([n, n + 1, n + 2], w=70, h=84, fs=54, gap=24), gap=24)),
                a=f"{n + 1}")
    note = dict(intro=f"In this problem there {'are' if n > 1 else 'is'} {n} {plural if n > 1 else kind} and 1 more.", point=f"★ {n} and 1 more is {n + 1}. 1 more is the next number.",
                steps=[f"Count: {', '.join(str(i + 1) for i in range(n))}.", f"1 more: count forwards, {n} ... {n + 1}.", f"Circle {n + 1}."],
                tell="“Do not start again. Count on 1.”", ell=f"Frame: “1 more than {n} is {n + 1}.”", tier2=f"Put {n} counters down. Add 1. Count all.",
                watch=f"Circling {n}. Response: “There is 1 more {kind}. Count all of them: {n + 1}.”",
                stuck="Reteach the prerequisite: say the next number: point to a number on a 1 to 5 track and step 1 box along.",
                tools=[TF5(n), NT5(n)])
    sup = _S([f"Put {n} counters on a five frame.", "Put 1 more in the next box.", f"Count: {n + 1}."], [f"Point to {n} on the track.", f"Step 1 box along: {n + 1}. Circle {n + 1}."],
             f"“{n} and 1 more is {n + 1}.”", [TF5(n), NT5(n)])
    add_problem(L, "youdo", prob, note, sup, best=[b.OB(kind, n), _T5(n, hide=[n + 1]), b.FV(n)], tools=(b.OB(kind, n + 1), _T5(n)),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[n, n + 1, n + 2], answer=n + 1,
                              correct_when=f'Points to or taps {n + 1}: {n} and 1 more is {n + 1}', tool={'k': 'objects', 'kind': kind, 'n': n}),
                at=at)


_more1(3, "fish", "fish", 0)       # then the 2 balls (★)
_more1(1, "car", "cars", 2)
move(L, "youdo", 3, 1)             # [fish, date dish, balls, car] -> the date dish (★) follows the 3 of one type
move(L, "youdo", 2, 3)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_N = "Reteach the prerequisite: say the next number: point to a number on a 1 to 5 track and step 1 box along."
_C = "Reteach the prerequisite: count a small group: touch each one once and say one number for each. The last number is how many."
fill_teacher(L, {
    "prereq": [(None, _C), (None, None)],
    "ido": [(None, _N), (None, _N)],
    "wedo": [(None, None), (None, _N), (None, _C), (None, "Reteach the prerequisite: build towers of 1, 2 and 3 cubes. Put them in a line: each one is 1 more."), (None, _N)],
    "youdo": [(None, None), (None, _N), (None, None), (None, _C), (None, _N), (None, _C)],
    "exit": [("“Put 1 more counter. How many now? Point to it on the track.”", _N)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "1 more. How many now?" problems (all that fit beside the exit ticket)
