"""PK4 · 1 less (Block 5).
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 5: the teaching slides (5 buns, then 1 less than 5, 4, 3, 2,
then no buns left; Five Currant Buns; a five frame and counters), the step page (notes and guidance, key questions,
sentence stems, adult-led activities: Stella's rocket count back 5, 4, 3, 2, 1, blast off; Five Currant Buns with coins;
a bag of 4 things, put 1 in or take 1 out; Five Little Men in a Flying Saucer; towers and five frames) and its Guide D
teaching guide. Sheet ideas: MW4K Counting Pictures Up to 5, Drawing Shapes (one more, one less) and Cut and Glue sheets.
All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, match, numcards, line_of, grid_of, fiveframe, track,
                        hand, bag, pos, container, drawbox, INK, BLU, RED)

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)


def _qbox(s=80):
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="10" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="8 6"/>'
                                  f'<text x="{4+s/2}" y="{4+s*0.72}" font-family="Andika, Lexend, sans-serif" font-size="{s*0.6}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')


def _arrow(w=70, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-16}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-20},{h/2-12} {w-2},{h/2} {w-20},{h/2+12}" fill="{INK}"/>')


def _take1(n, kind, s=110):
    """a five frame that had n pictures: n-1 stay, the last box shows a dashed ghost, and 1 picture is taken away (arrow out over the top)."""
    oy = 44                                     # room above the frame for the arrow
    body = ""
    for i in range(5):
        x = 4 + i * s
        body += f'<rect x="{x}" y="{oy}" width="{s}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < n - 1:
            body += pkpic(kind, x + s / 2, oy + s / 2, s * 0.78)
        elif i == n - 1:
            body += f'<circle cx="{x+s/2}" cy="{oy+s/2}" r="{s*0.36}" fill="none" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="7 5"/>'
    gx = 4 + (n - 1) * s + s / 2
    out_x = 5 * s + 90
    body += (f'<path d="M{gx},{oy+s*0.1} Q{gx+20},6 {(gx+out_x)/2},8 Q{out_x-10},10 {out_x},{oy+s*0.12}" fill="none" stroke="{RED}" stroke-width="4"/>'
             f'<polygon points="{out_x-9},{oy+s*0.06} {out_x+9},{oy+s*0.06} {out_x},{oy+s*0.22}" fill="{RED}"/>')
    body += pkpic(kind, out_x, oy + s * 0.6, s * 0.78)
    return svg._svg(out_x + s * 0.5, oy + s + 8, body)


def _rocket(s=200):
    W, H = s * 0.6, s
    return svg._svg(W, H, f'<polygon points="{W*0.2},{H*0.62} {W*0.02},{H*0.85} {W*0.2},{H*0.8}" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
                          f'<polygon points="{W*0.8},{H*0.62} {W*0.98},{H*0.85} {W*0.8},{H*0.8}" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
                          f'<path d="M{W*0.2},{H*0.82} L{W*0.2},{H*0.35} Q{W*0.5},{H*0.0} {W*0.8},{H*0.35} L{W*0.8},{H*0.82} Z" fill="#e6e9ef" stroke="{INK}" stroke-width="2.6"/>'
                          f'<circle cx="{W*0.5}" cy="{H*0.42}" r="{W*0.14}" fill="#9ecbe8" stroke="{INK}" stroke-width="2.4"/>'
                          f'<path d="M{W*0.32},{H*0.84} Q{W*0.5},{H*1.02} {W*0.68},{H*0.84} Z" fill="#ffb300" stroke="#e07b00" stroke-width="2"/>')


def _drive_away(n=4, s=80):
    """n parking spaces: n-1 cars stay, the last space shows a dashed ghost, and 1 blue car drives away out of the
    parking lot (red arrow out over the top), the same look as the fish and apples that go away (_take1)."""
    oy = 40                                     # room above the spaces for the arrow
    bw = s * 1.18
    body = ""
    for i in range(n):
        x = 4 + i * bw
        body += f'<rect x="{x}" y="{oy}" width="{bw}" height="{s}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if i < n - 1:
            body += pkpic("car", x + bw / 2, oy + s / 2, s * 0.86)
        else:
            body += f'<rect x="{x+bw*0.12}" y="{oy+s*0.22}" width="{bw*0.76}" height="{s*0.56}" rx="{s*0.14}" fill="none" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="7 5"/>'
    gx = 4 + (n - 1) * bw + bw / 2
    out_x = 4 + n * bw + s * 1.1
    body += (f'<path d="M{gx},{oy+s*0.12} Q{gx+20},4 {(gx+out_x)/2},6 Q{out_x-10},8 {out_x},{oy+s*0.1}" fill="none" stroke="{RED}" stroke-width="4"/>'
             f'<polygon points="{out_x-9},{oy+s*0.04} {out_x+9},{oy+s*0.04} {out_x},{oy+s*0.2}" fill="{RED}"/>')
    body += pkpic("car", out_x, oy + s * 0.62, s * 0.86, "#2f6fd1")
    return svg._svg(out_x + s * 0.55, oy + s + 8, body)


L = dict(
    id="PK_1_less", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "cube", "numberline"],
    grade="PK4",
    title="1 less",
    ican="I can find 1 less.",
    ccss="K.CC.B.4",
    wrm="WRM Reception · Autumn Block 5 · Step 5",
    warm_domains=["Capacity", "Position"],
    warm=[
        dict(low=dict(q=f'Circle the <b>empty</b> bucket.{V(side(container("bucket", 0.8, s=100), container("bucket", 0, s=100), gap=50))}', a="the bucket on the right", slide="Circle the empty bucket."),
             high=dict(q=f'Circle the bottle with the <b>least</b> water.{V(side(container("bottle", 0.6, s=100), container("bottle", 0.2, s=100), container("bottle", 0.9, s=100), gap=30))}',
                       a="the middle bottle", slide="Circle the bottle with the least water.")),
        dict(low=dict(q=f'Circle the ball <b>under</b> the table.{V(side(F(pos("ball", "on", "table", W=180, H=130)), F(pos("ball", "under", "table", W=180, H=130)), gap=24))}',
                      a="the picture on the right", slide="Circle the ball under the table."),
             high=dict(q=f'Circle the teddy <b>behind</b> the box.{V(side(F(pos("teddy", "front", "box", W=170, H=140, s=62)), F(pos("teddy", "behind", "box", W=170, H=140, s=80)), gap=24))}',
                       a="the picture on the right (teddy at the back, part hidden)", slide="Circle the teddy behind the box.")),
    ],
    prereq=[
        dict(q=f'Count back. Which number is next?{V(side(numcards([5, 4, 3], w=64, h=76, fs=50, gap=16, write=False), _qbox(68), gap=16))}', a="2", slide="5, 4, 3, ... Which number is next?"),
        dict(q=f'Which group has <b>fewer</b> buns?{V(side(F(grid_of("bun", 5, per=3, s=52, gap=12)), F(grid_of("bun", 4, per=2, s=52, gap=12)), gap=30))}', a="the group on the right (4 buns)", slide="Which group has fewer buns?"),
    ],
    intro=dict(
        vocab=[("less", "not as many"), ("take away", "one goes away"), ("before", "the number just before")],
        svg=side(fiveframe(5, "bun", s=60), _arrow(), fiveframe(4, "bun", s=60), gap=20),
        rule="1 less is the number before when we count.",
        stem="1 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="5 buns. 1 is taken away. How many now?", svg=_take1(5, "bun"),
             a="4. “1 less than 5 is 4.”",
             notes="Sing 'Five currant buns in a baker's shop'. SAY: 'There are 5 buns. A child buys 1.' DO: Take 1 bun off the five frame. "
                   "SAY: 'Now there is 1 less. 5 ... 4. The number before 5 is 4.' All say: '1 less than 5 is 4.' Children show 5 fingers, then fold 1 down."),
        dict(prompt="4 buns. 1 is taken away. How many now?", svg=_take1(4, "bun"),
             a="3. “1 less than 4 is 3.”",
             notes="SAY: '4 buns. 1 is taken away.' Take 1 away. Count back: '4 ... 3.' Point to 4 on the track, then step back to 3. "
                   "SAY: '1 less than 4 is 3. 3 comes before 4.'"),
    ],
    wedo=[
        dict(prompt="3 buns. 1 is taken away. How many now?", svg=_take1(3, "bun"),
             a="2. “1 less than 3 is 2.”",
             notes="Act the song: 3 children stand at the front as buns. Another child 'buys' 1 with a coin and takes a bun child back to their seat. "
                   "ASK: 'How many buns now?' Count back: 3 ... 2. All say: '1 less than 3 is 2.' Then 1 less than 2 is 1, and 1 less than 1: no buns left."),
        dict(prompt="Count back: 5, 4, 3, 2, 1, blast off! What number is 1 less than 3?", svg=side(_rocket(220), track(1, 5, s=84), gap=60),
             a="2. 1 less than 3 is 2.",
             notes="Crouch down together. Count back slowly from 5, standing up a little more each number: '5, 4, 3, 2, 1, blast off!' and jump. "
                   "Point to the track. ASK: 'What number is 1 less than 3?' Step back from 3 to 2. SAY: 'The number before is 1 less.'"),
        dict(prompt="4 cubes in the bag. I take 1 out. How many in the bag now?", svg=bag(1, "cube", s=200, col="#2f6fd1"),
             a="3 cubes are left in the bag",
             notes="Show 4 cubes and drop them into a bag, counting: 1, 2, 3, 4. Take 1 out. ASK: 'How many in the bag now?' Children say 3. "
                   "Tip the bag out and count to check: 3. Repeat: 4 in the bag, put 1 in: 5 (1 more). Take 1 out: 4 (1 less)."),
        dict(prompt="1 bun. Take 1 away. How many now?", svg=_take1(1, "bun"),
             a="0. No buns left.",
             notes="SAY: '1 bun left in the shop. A child buys it.' Take it away. ASK: 'How many now?' SAY: 'None. No buns left. We call it zero.' "
                   "Children show a closed fist for none."),
    ],
    youdo=[
        dict(stars=1, prompt="Cross out 1 balloon.", svg=_w(line_of("balloon", 3, s=120, gap=30)),
             a="1 balloon crossed out; 2 balloons left"),
        dict(stars=1, prompt="1 car drives away. How many cars now? Circle the number.", svg=_w(stack(_drive_away(4, s=78), numcards([2, 3, 4], w=70, h=84, fs=54, gap=24), gap=24)),
             a="3"),
        dict(stars=2, prompt="Match each group to 1 less.", svg=match([grid_of("frog", 5, per=3, s=62, gap=10), grid_of("frog", 3, per=3, s=62, gap=10)],
                                                                     [grid_of("frog", 2, per=2, s=62, gap=10), grid_of("frog", 4, per=2, s=62, gap=10)], gap=30),
             a="5 frogs to 4 frogs; 3 frogs to 2 frogs"),
        dict(stars=3, prompt="Draw 1 less dot than this.", svg=_w(stack(F(line_of("dot", 3, s=50, gap=36)), drawbox(250, 190, write=False), gap=24)),
             a="2 dots drawn"),
    ],
    exit=[
        dict(wide=True, prompt="Show me 5 fingers. Fold 1 down. How many? Which number is before 3?", svg=side(hand(5, 170), track(1, 5, s=90), gap=60), work="",
             a="4 (“1 less than 5 is 4”); 2 is before 3, so 1 less than 3 is 2"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 5), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 5 · 1 less"
L["guide_url"] = "https://drive.google.com/file/d/1Yi0wG8pPWCwJSgLf9_MyMjnk-AKv6JJ5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1 less is the number before when we count. Children take one away and say: “1 less than ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> count back from the number you have: 5 ... 4. The number before is 1 less.</div>
<h4>Key model</h4><p>Five Currant Buns on a five frame, with a 1 to 5 number track to step back along.</p>
<h4>Avoid</h4><p>The − and = signs and number sentences. Numbers past 5.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud; children point first, then circle. Rotate: capacity, position.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count back from 5: 5, 4, 3, then 2.</li><li>Compare 2 groups: which has fewer?</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count back from 5, pause. Chant the rocket count (5, 4, 3, 2, 1, blast off) on a floor track first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>less</b> = not as many</li><li><b>take away</b> = one goes away</li><li><b>before</b> = the number just before</li></ul>
<h4>Teacher words</h4><ul><li>“How many now?”</li><li>“What is 1 less than ___?”</li><li>“What number comes before ___?”</li></ul>
<h4>Routine</h4><p>Say how many, take 1 away, count back, step back on the track, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 buns, take 1: 4.</li><li>4 buns, take 1: 3.</li><li>Step back on the track each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts on instead of back:</b> “One went away. Is it more or less?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Act Five Currant Buns with coins, the rocket count back (blast off!), 4 cubes in a bag with 1 taken out, then the last bun: no buns left.</p>
<h4>Watch for</h4><ul><li><b>Says the bag has 4 still:</b> tip it out and count to check.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Counters and a five frame on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: take 1 away, say how many now. Leave the matching (★★) and drawing 1 less (★★★) until 1 less than 3 and 4 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child shows 5 fingers, folds 1 down: “1 less than 5 is 4.”</li><li>“What number is before 3?” Child points to 2 on the track: “1 less than 3 is 2.”</li></ul>
<h4>Show call</h4><p>Show a tower of 4 cubes and a tower of 3. “Which is 1 less? How do you know?” A child stands them side by side.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“1 less than ___ is ___.” “Now there are ___.” “___ comes before ___.”</p><h4>Support</h4><p>A five frame and counters: take a real counter away before drawing or coloring.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 5 slides and adult-led ideas (Five Currant Buns with coins, the rocket count back, a bag of 4 things, Five Little Men in a Flying Saucer, towers and five frames); sheet ideas from the MW4K Counting Pictures Up to 5 and one more, one less sheets, redrawn. Materials: five frames, counters, play coins, a cloth bag, multilink cubes, a floor number track 1 to 5.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they circle. Help: pour water into real bottles; put a real ball on and under a table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count back from 5. Each number is 1 less than the one before.", say="“5, 4, 3, ... what comes next? Fold a finger down: we have 1 less each time.”", ell="Fold 1 finger down for each number: “One goes down. 1 less.”",
        tier2="Walk backward along a floor track from 5.",
        watch="Saying 4 again or jumping to 1. Response: “Fold one finger with each number. 5, 4, 3 ... how many fingers up now? 2.”"),
    _gd(point="Fewer means not as many. Count each group: the smaller number is fewer.", say="“Which group has fewer buns? How do you know?”", ell="Teach “fewer” with hands: one hand lower. Frame: “This group has fewer because ___.”",
        tier2="Match buns one to one with counters. The group with buns left over has more; the other has fewer.",
        watch="Choosing the bigger group. Response: “Match them one to one. Which group runs out first? That group has fewer.”",
        stuck="Gate: if a child cannot count back from 5, do the rocket count on a floor track before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="1 less is the number before when we count.",
                       ell="Pre-teach 3 words: less (hands come closer), take away (sweep one counter off), before (step back).",
                       student="“1 less than ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Take a real counter off a five frame and step back on a floor track.")
for p, g in zip(L["ido"], [
    _gd(point="1 bun goes away, so there is 1 less. We count back 1: 5 ... 4.", say="“A child buys 1 bun. 5 ... 4. Why 4? 1 went away, so we step back 1.”", student="“1 less than 5 is 4.”",
        ell="Show 5 fingers, fold 1 down: “1 went away. Now 4.”", tier2="Take a real counter off the five frame. Now 1 box is empty. Count: 4.",
        watch="Counting all again from 1. Response: “We had 5. 1 went away. We know 5, so count back 1: 4.”"),
    _gd(point="1 less than 4 is 3. One bun goes away, so we step back 1 on the track.", say="“What number is before 4? Why? One went away, so it is 1 less.”", student="“1 less than 4 is 3.”",
        ell="4 fingers, fold 1 down: “1 went away. Now 3.”", tier2="Step back from 4 to 3 on a floor track. One step back is 1 less.",
        watch="Saying 5. Response: “Look: 1 went away. Do we have more or less? Less. Step back: 3.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="1 less than 3 is 2. One bun went away, so we count back 1.", say="“How many buns now? How do you know?”", student="“1 less than 3 is 2.”",
        ell="Frame: “1 less than ___ is ___ because 1 went away.”", tier2="Act it with children as buns. One child leaves. Count the children left: 2.",
        watch="Saying 4. Response: “A bun went away. Is that more or less? Count back: 3 ... 2.”"),
    _gd(point="The number before is 1 less. Counting back takes 1 away each time.", say="“What number is 1 less than 3? Fold a finger: 3 ... 2.”", student="“2 is 1 less than 3.”",
        ell="Count back and fold one finger with each number. “1 less means 1 step back.”", tier2="Step back along a floor track. Each step back is 1 less.",
        watch="Saying 4 (the number after). Response: “4 is the next number: that is 1 more. 1 less means go back. Step back: 2.”"),
    _gd(point="We cannot see in the bag. We know there were 4. 1 came out, so 1 less: 3.", say="“How many in the bag now? How do you know, without looking?”", student="“There are 3 in the bag.”",
        ell="Say “in” and “out” with the action. Frame: “There were 4. 1 came out. Now 3.”", tier2="Use a clear bag first, then a cloth bag. Count back from 4 before you tip it out.",
        watch="Saying 4. Response: “1 came out. Can there still be 4? Tip the bag out and count to check: 3.”"),
    _gd(point="1 less than 1 is none. The last bun goes, so there are no buns: 0.", say="“How many now? How do you know?”", student="“No buns left.”",
        ell="Show 1 finger, fold it down: a closed fist. “None. 0.”", tier2="Take the last counter off a five frame. Every box is empty: 0.",
        watch="Saying 1. Response: “Look at the plate. Is there a bun? It went away. None.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Cross out 1: that one went away. 3 balloons, 1 less: 2.", ell="Frame: “Now there are 2 balloons.”", tier2="Take 1 counter away from 3 first.",
        steps=["Count the balloons: 3.", "Cross out 1.", "Count the rest: 2."], tell="“Cross out just one. One goes away.”",
        watch="Crossing out 2. Response: “1 less means just one goes. Count the ones left: are there 2?”"),
    _gd(point="4 cars, 1 drives away, so 1 less: 3 cars stay.", ell="Frame: “There are 3 cars left.”", tier2="Move 4 toy cars and drive 1 away.",
        steps=["There were 4 cars.", "The blue car drives away.", "Count the cars left: 3.", "Circle 3."], tell="“Count the cars that stay.”",
        watch="Coloring 4. Response: “Did the blue car stay? It went away, so count back 1: 3.”"),
    _gd(point="★★ 1 less is the number before. Count a group, step back 1, find that group.", ell="Frame: “5 and 4. 4 is 1 less.”", tier2="Make each group with counters. Take 1 away. Count what is left. Find the same group.",
        steps=["Count the first group: 5.", "1 less is 4.", "Find the 4 and draw a line.", "Do the 3."], tell="“1 less is the number before.”",
        watch="Matching 3 to 4. Response: “4 is 1 more than 3. We want 1 less. Take 1 away from 3: 2.”"),
    _gd(point="★★★ Draw 1 less than 3: 2. It is the number before 3.", ell="Frame: “I drew 2. 2 is 1 less than 3.”", tier2="Put 3 counters down, take 1 away, draw the rest.",
        steps=["Count the dots: 3.", "1 less is 2.", "Draw 2 dots.", "Count to check."], tell="“The number before 3.”",
        watch="Drawing 4 dots (1 more). Response: “Less means fewer. Show 3 fingers, fold 1 down. How many?”", reveals="Can find 1 less without objects. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find 1 less by taking 1 away (fold a finger) or stepping back 1 on the track.", reveals="Says “1 less than 5 is 4” and points to 2 as the number before 3. Note who counts on instead of back.",
        ell="Frame: “1 less than ___ is ___.”", tier2="Allow the child to step back on a floor track.",
        watch="Pointing to 4 as before 3. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.fingers(4), w.old(L, 0, "last month"), w.old(L, 1, "last week"), w.same("teddy", ["ball", "teddy", "duck"], when="last term")])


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
        ("In this problem we count back from 5.", [{"k": "numbertrack", "from": 5, "to": 1, "hide": [2], "marker": 5}, FG(5)],
         _S(["Show 5 fingers.", "Say 5, 4, 3 and fold 1 finger down each time.", "How many fingers up now? 2."],
            ["Point along a number track 5, 4, 3.", "Step back 1 more box: 2."], "“Each number back is 1 less: 5, 4, 3, 2.”",
            [{"k": "numbertrack", "from": 5, "to": 1, "hide": [2], "marker": 3}, FG(3)])),
        ("In this problem we find the group with fewer buns.", [{"k": "compare", "a": 5, "b": 4}, {"k": "counters", "n": 5}],
         _S(["Put 5 counters in one line and 4 in a line under it.", "Match them one to one.", "The line that runs out first has fewer: 4."],
            ["Draw a line from each bun to a bun in the other group.", "One bun has no partner: that group has more."],
            "“4 is not as many as 5. The group with 4 has fewer.”", [{"k": "compare", "a": 5, "b": 4}, {"k": "counters", "n": 9, "rows": 5}])),
    ],
    "ido": [
        ("In this problem 5 buns are on the plate and 1 is taken away.", [TF5(5), FG(5), NT5(5)],
         _S(["Put 5 counters on a five frame.", "Take 1 counter off.", "Count the counters left: 4."],
            ["Point to 5 on the number track.", "Step back 1 box: 4."], "“1 went away, so there is 1 less. 1 less than 5 is 4.”", [TF5(5), NT5(5)])),
        ("In this problem 4 buns are on the plate and 1 is taken away.", [TF5(4), NT5(4)],
         _S(["Put 4 counters on a five frame.", "Take 1 counter off.", "Count the counters left: 3."],
            ["Point to 4 on the number track.", "Step back 1 box: 3."], "“1 less than 4 is 3. 3 comes before 4.”", [TF5(4), NT5(4), FG(4)])),
    ],
    "wedo": [
        ("In this problem 3 buns are left and 1 is taken away.", [TF5(3), FG(3)],
         _S(["3 children stand as buns.", "1 child sits down.", "Count the children standing: 2."],
            ["Show 3 counters on a five frame. Take 1 off.", "Point to 3 on the track. Step back: 2."], "“1 went away, so we step back 1: 2.”", [TF5(3), NT5(3)])),
        ("In this problem we count back and find 1 less than 3.", [{"k": "numbertrack", "from": 1, "to": 5, "marker": 3, "hide": [2]}, FG(5)],
         _S(["Walk back along a floor track: 5, 4, 3.", "Stand on 3. Step back 1. Say the number: 2."],
            ["Point to 3 on the number track.", "Move 1 box back: 2."], "“1 less means 1 step back. 1 less than 3 is 2.”",
            [{"k": "numbertrack", "from": 5, "to": 1, "marker": 3, "hide": [2]}])),
        ("In this problem 4 cubes are in a bag and 1 comes out.", [{"k": "objects", "kind": "cube", "n": 4, "color": "blue"}, NT5(4)],
         _S(["Drop 4 cubes in a bag: 1, 2, 3, 4.", "Take 1 out.", "Tip the bag out and count: 3."],
            ["Draw 4 cubes. Cross out 1.", "Count the cubes left: 3."], "“There were 4. 1 came out. 1 less than 4 is 3.”",
            [{"k": "objects", "kind": "cube", "n": 4, "color": "blue"}, TF5(4)])),
        ("In this problem 1 bun is left and it is taken away.", [TF5(1), FG(1)],
         _S(["Put 1 counter on a five frame.", "Take it off.", "No counters: 0."], ["Show 1 finger. Fold it down: a closed fist.", "None left is 0."],
            "“1 less than 1 is 0. No buns left.”", [TF5(1), FG(1)])),
    ],
    "youdo": [
        ("In this problem we cross out 1 balloon.", [{"k": "counters", "n": 3, "color": "red"}, TF5(3)],
         _S(["Put 3 counters in a line.", "Take 1 away.", "Count the rest: 2."], ["Draw 3 circles.", "Cross out 1. Count the circles left: 2."],
            "“Cross out 1: 1 went away. 3, then 2.”", [{"k": "counters", "n": 3, "color": "red"}, TF5(3)])),
        ("In this problem 4 cars are parked and 1 drives away.", [{"k": "objects", "kind": "car", "n": 4}, NT5(4)],
         _S(["Line up 4 toy cars.", "Drive 1 car away.", "Count the cars that stay: 3."], ["Point to 4 on the track.", "Step back 1 box: 3. Circle 3."],
            "“1 car went away, so 1 less: 3 cars stay.”", [{"k": "objects", "kind": "car", "n": 4}, NT5(4)])),
        ("In this problem we match each group to the group with 1 less.", [{"k": "dotcards", "n": 5}, {"k": "dotcards", "n": 3}, NT5(5)],
         _S(["Make 5 counters. Take 1 away: 4. Find the group of 4.", "Make 3 counters. Take 1 away: 2. Find the group of 2."],
            ["Point to 5 on the track. Step back: 4.", "Point to 3. Step back: 2."], "“1 less is the number before: 5 goes with 4, 3 goes with 2.”",
            [TF5(5), TF5(3), NT5(5)])),
        ("In this problem we draw 1 less dot than 3.", [{"k": "dotcards", "n": 3, "layout": "line"}, TF5(3)],
         _S(["Put 3 counters down.", "Take 1 away.", "Copy the counters left as dots: 2."], ["Show 3 fingers. Fold 1 down: 2.", "Draw 2 dots."],
            "“1 less than 3 is 2. 2 comes before 3.”", [{"k": "dotcards", "n": 3, "layout": "line"}, FG(3)])),
    ],
    "exit": [
        ("In this problem you show 5 fingers, fold 1 down, then find the number before 3.", [FG(5), NT5(3, hide=[2])],
         _S(["Show 5 fingers. Fold 1 down. Count: 4.", "Stand on 3 on a floor track. Step back 1: 2."],
            ["Point to 5 on the track. Step back: 4.", "Point to 3. Step back: 2."], "“1 less is 1 step back: 1 less than 5 is 4, 1 less than 3 is 2.”",
            [FG(5), NT5(5)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count fingers.", steps=["Touch each finger.", "Say one number for each finger.", "The last number is how many: 4."],
          point="The last number we say tells how many fingers: 4.", ell="Frame: “I see 4 fingers.”", tier2="Show the same fingers on your own hand. Count them.",
          watch="Counting the thumb that is down. Response: “Count only the fingers that are up.”", tools=[FG(4)],
          support=_S(["Show 4 fingers on your hand.", "Touch each one and count: 1, 2, 3, 4."], ["Draw 4 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 4.”", [FG(4), {"k": "dotcards", "n": 4}])),
    _gd26(intro="In this box we find the empty bucket.", steps=["Look at the 2 buckets.", "Find the bucket with no water.", "Circle it."],
          point="Empty means nothing inside. Full means it is to the top.", ell="Frame: “This bucket is empty.”", tier2="Pour water out of a real cup: now it is empty.",
          watch="Circling the bucket with water. Response: “Is there water inside? Empty means none.”", tools=[{"k": "jug", "scale": False, "jugs": [0.8, 0]}],
          support=_S(["Fill one cup with water. Leave one cup with nothing in it.", "Point to the cup with nothing: empty."],
                     ["Draw 2 buckets. Color water in one.", "Point to the one with no water."], "“Nothing inside: empty.”", [{"k": "jug", "scale": False, "jugs": [0.8, 0]}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at each picture.", "Find the ball below the table top.", "Circle that picture."],
          point="Under means below something: the table top is over the ball.", ell="Frame: “The ball is under the table.” Point down for “under”.",
          tier2="Put a real ball on, then under, a table.", watch="Circling the ball on the table. Response: “On is on top. Under is below.”",
          tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball on a table. Say “on”.", "Put it under the table. Say “under”."], ["Point to the table top in each picture.", "Is the ball above or below it?"],
                     "“Under means below.”", [{"k": "position", "obj": "ball", "hide": True}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the top picture: a teddy.", "Look at the 3 pictures.", "Circle the teddy."],
          point="The same means it looks just like it: same shape, same color.", ell="Frame: “This is the same. It is a teddy.”",
          tier2="Hold a real teddy. Find the picture that matches it.", watch="Circling the duck. Response: “Is a duck the same as a teddy?”",
          tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 2}, {"kind": "ball", "n": 1}]}],
          support=_S(["Put a teddy, a ball and a toy duck on the table.", "Hold up a second teddy. Put it next to the one that is the same."],
                     ["Draw a line from the top teddy to the teddy below."], "“Same shape, same color: the same.”",
                     [{"k": "objects", "items": [{"kind": "teddy", "n": 2}, {"kind": "ball", "n": 1}]}])),
]

L["student_intro"] = "In this lesson we will find 1 less. 1 less is the number just before."


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_T5 = lambda m, **k: b.NT(1, 5, marker=m, **k)
_LESS = lambda n, item="bun": b.SM("plate", item, n, 1, "leave", show="pictures")
set_best(L, {
    "warm": [
        [b.FG(4), b.DC(4, "line"), b.CM(4, "teddy", "line")],
        [b.JUG(0.8, 0), b.POUR(["bucket", "bucket"], [0.8, 0], ask="empty")],
        [b.POS("ball"), b.PS("table", [["ball", "under", "table"]], ask="under")],
        [b.OBI(("teddy", 2), ("ball", 1)), b.SORT(["ball", "teddy", "duck"], ["the same as teddy", "not the same"], answers=["not the same", "the same as teddy", "not the same"])],
    ],
    "prereq": [
        [b.NT(5, 1, marker=5, hide=[2]), b.FG(5), b.NC(1, 5, hide=[2])],
        [b.ML(5, 4, "bun", "bun"), b.CMP(5, 4), b.CT(5, 4)],
    ],
    "ido": [
        [_LESS(5), b.FV(5), _T5(5, hide=[4])],
        [_LESS(4), b.FV(4), _T5(4, hide=[3])],
    ],
    "wedo": [
        [b.FV(3), _LESS(3), b.FG(3)],
        [b.NT(5, 1, marker=3, hide=[2]), b.FG(5), b.NC(1, 5, hide=[2])],
        [b.OB("cube", 4, "blue"), b.FV(4), _T5(4, hide=[3])],
        [b.FV(1), _LESS(1), b.FG(1)],
    ],
    "youdo": [
        [b.OB("ball", 3, "red"), b.FV(3), b.FG(3)],
        [b.CM(3, "car", "line"), b.OB("car", 4), _T5(4, hide=[3])],
        [b.FV(5), b.FV(3), _T5(5)],
        [b.DC(3, "line"), b.FV(3), b.FG(3)],
    ],
    "exit": [
        [b.FG(5), _T5(3, hide=[2]), b.FV(5)],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(4), b.DC(4, "line")), (b.POUR(["cup", "cup"], [0.8, 0], ask="empty"), b.JUG(0.8, 0)),
             (b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="under"), b.POS("ball")),
             (b.OBI(("teddy", 2), ("ball", 1)), b.OBI(("teddy", 2), ("ball", 1)))],
    "prereq": [(b.FG(5), b.NT(5, 1, marker=3, hide=[2])), (b.ML(5, 4, "counter", "counter"), b.ML(5, 4, "bun", "bun"))],
    "ido": [(b.FV(5), _T5(5)), (b.FV(4), _T5(4))],
    "wedo": [(b.SM("plate", "bun", 3, 1, "leave"), _T5(3)), (b.NT(5, 1, marker=3, hide=[2]), _T5(3, hide=[2])),
             (b.OB("cube", 4, "blue"), b.FV(4)), (b.FV(1), b.FG(1))],
    "youdo": [(b.CN(3, color="red"), b.FV(3)), (b.OB("car", 4), _T5(4)), ([b.FV(5), b.FV(3)], _T5(5)), (b.CN(3, color="red"), b.FG(3))],
    "exit": [(b.FG(5), _T5(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 4}),
        dict(mode='point', prompt='Point to the empty bucket.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the bucket on the right', tool={'k': 'jug', 'scale': False, 'jugs': [0.8, 0]}),
        dict(mode='point', prompt='Point to the ball under the table.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the teddy (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 2}, {'kind': 'ball', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'numbertrack', 'from': 5, 'to': 1, 'marker': 5, 'hide': [2]}),
        dict(mode='point', prompt='Point to the group that has fewer buns.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the group on the right (4 buns)', tool={'k': 'matchline', 'a': 5, 'b': 4, 'kind_a': 'bun', 'kind_b': 'bun'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “1 less than 5 is 4.”', tool={'k': 'tenframe', 'count': 5, 'five': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “1 less than 4 is 3.”', tool={'k': 'tenframe', 'count': 4, 'five': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. “1 less than 3 is 2.”', tool={'k': 'tenframe', 'count': 3, 'five': True}),
        dict(mode='tap', card='number', prompt='Point to the number that is 1 less than 3.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2. 1 less than 3 is 2.', tool={'k': 'numbertrack', 'from': 5, 'to': 1, 'marker': 3, 'hide': [2]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 cubes are left in the bag', tool={'k': 'objects', 'kind': 'cube', 'n': 4, 'color': 'blue'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the 0 card): 0. No buns left.', tool={'k': 'tenframe', 'count': 1, 'five': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to 1 balloon to cross out.', correct_when='Points to 1 balloon crossed out; 2 balloons left', tool={'k': 'objects', 'kind': 'ball', 'n': 3, 'color': 'red'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cars.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 cars stay', tool={'k': 'countmat', 'n': 3, 'kind': 'car', 'layout': 'line'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['5 frogs', '4 frogs'], ['3 frogs', '2 frogs']], correct_when='Moves or points each one to its match: 5 frogs to 4 frogs; 3 frogs to 2 frogs', tool={'k': 'tenframe', 'count': 5, 'five': True}),
        dict(mode='build', prompt='Put 1 less counter than this.', correct_when='Builds it: 2 dots drawn', tool={'k': 'dotcards', 'n': 3, 'layout': 'line'}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that comes before 3.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2 is before 3, so 1 less than 3 is 2 (and 1 less than 5 is 4)', tool={'k': 'fingers', 'n': 5}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402


def _counted(pic, xs, y, labels, fs=30):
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


# decision 7: a partly worked We Do 1 (the I Do type): 1 apple is taken away and the first 3 apples that stay are counted
add_problem(L, "wedo", dict(prompt="5 apples. 1 is taken away. How many now?",
                            svg=_counted(_take1(5, "apple"), [4 + 55 + i * 110 for i in range(4)], 0, ["1", "2", "3", None]),
                            a="4. “1 less than 5 is 4.”",
                            notes="Partly worked: 1 apple is taken away and the first 3 apples are counted (1, 2, 3). Children count the last apple and say how many now. "
                                  "SAY: '5 apples. 1 is taken away. We counted 1, 2, 3. Touch the last apple. What number?' All say: '1 less than 5 is 4.'"),
            dict(intro="In this problem we finish the last step.", point="1 apple went away, so there is 1 less. The first 3 are counted. The last one is 4: 1 less than 5 is 4.",
                 steps=["1 apple is taken away.", "Point to the counted apples: 1, 2, 3.", "Children touch the last apple and say 4."],
                 say="“1 apple went away. We counted 1, 2, 3. Touch the last apple. What number?”", student="“1 less than 5 is 4.”",
                 ell="Frame: “Now there are ___.” Show 5 fingers, fold 1 down.", tier2="Put 5 counters on a five frame. Take 1 off. Count the rest.",
                 watch="Saying 5 (counts the apple that went away). Response: “Did that apple stay? It went away. Count only the apples in the frame.”",
                 stuck="Reteach the prerequisite: count a small group: touch each counter once and say one number for each. The last number is how many.",
                 tools=[TF5(5), NT5(5)]),
            _S(["Put 5 counters on a five frame.", "Take 1 off.", "Count the counters left: 1, 2, 3, 4."], ["Point to 5 on the track.", "Step back 1 box: 4."],
               "“1 less than 5 is 4.”", [TF5(5), NT5(5)]),
            best=[_LESS(5, "apple"), b.FV(5), _T5(5, hide=[4])], tools=(b.FV(5), _T5(5)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4,
                          correct_when='Shows 4 (fingers or the 4 card): 4. “1 less than 5 is 4.”', tool={'k': 'tenframe', 'count': 5, 'five': True}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: 1 goes away, how many now? circle the number (fish 5, cars 4, apples 3)
def _stay(n, kind, plural, verb, at):
    prob = dict(stars=1, prompt=f"1 {kind} {verb}. How many {plural} now? Circle the number.",
                svg=_w(stack(_take1(n, kind, s=70).replace('fill="white"', 'data-cell="0" fill="white"'), numcards([n - 2, n - 1, n], w=70, h=84, fs=54, gap=24), gap=24)), a=f"{n - 1}")
    note = dict(intro=f"In this problem {n} {plural} are in the frame and 1 {verb}.", point=f"★ 1 {kind} went away, so there is 1 less: {n - 1} {plural} stay.",
                steps=[f"There were {n} {plural}.", f"1 {kind} {verb}.", f"Count the {plural} that stay: {n - 1}.", f"Circle {n - 1}."],
                tell=f"“Count the {plural} that stay.”", ell=f"Frame: “There are {n - 1} {plural} left.”", tier2=f"Put {n} counters on a five frame. Take 1 away.",
                watch=f"Coloring {n}. Response: “Did that {kind} stay? It went away. Count back 1: {n - 1}.”",
                stuck="Reteach the prerequisite: count back 1 on a track: stand on a number on a floor track and step back 1.",
                tools=[TF5(n), NT5(n)])
    sup = _S([f"Put {n} counters on a five frame.", "Take 1 away.", f"Count the counters that stay: {n - 1}."], [f"Point to {n} on the track.", f"Step back 1 box: {n - 1}. Circle {n - 1}."],
             f"“1 went away, so 1 less: {n - 1}.”", [TF5(n), NT5(n)])
    add_problem(L, "youdo", prob, note, sup, best=[b.CM(n - 1, kind, "line"), b.OB(kind, n), _T5(n, hide=[n - 1])], tools=(b.FV(n), _T5(n)),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many stay.', choices=[n - 2, n - 1, n], answer=n - 1,
                              correct_when=f'Points to or taps {n - 1}: {n - 1} {plural} stay', tool={'k': 'countmat', 'n': n - 1, 'kind': kind, 'layout': 'line'}),
                at=at)


_stay(5, "fish", "fish", "swims away", 0)
_stay(3, "apple", "apples", "is taken away", 3)
move(L, "youdo", 1, 3)                        # "Cross out 1 balloon" (★) follows the 3 of one type
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_B = "Reteach the prerequisite: count back from 5: walk back along a floor track 5, 4, 3, 2, 1 and fold a finger with each step."
_C = "Reteach the prerequisite: count a small group: touch each counter once and say one number for each. The last number is how many."
_N = "Reteach the prerequisite: zero: put 1 counter on a plate, take it off. “None left. That is 0.” Show a closed fist."
fill_teacher(L, {
    "prereq": [(None, _B), (None, None)],
    "ido": [(None, _C), (None, _B)],
    "wedo": [(None, None), (None, _B), (None, _B), (None, _C), (None, _N)],
    "youdo": [(None, None), (None, _B), (None, None), (None, _C), (None, _B), (None, _C)],
    "exit": [("“Show me 5 fingers. Fold 1 down. How many now? Now point to the number before 3.”", _B)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "how many now?" problems (all that fit beside the exit ticket)

# ---------- picture fixes (4 Dec): the exit ticket asked 2 things with 1 picture and no place for "how many": now 2 items ----------
from defs._hands import ahand  # noqa: E402
_ex = L["exit"][0]
_ex.update(prompt="Which number is before 3? Circle it.", svg=track(1, 5, s=72), a="2. 2 is before 3, so 1 less than 3 is 2.")
_ex.pop("wide", None)
add_problem(L, "exit", dict(prompt="Show me 5 fingers. Fold 1 down. How many now? Circle the number.",
                            svg=_w(stack(ahand(5, 150, tone="brown"), numcards([3, 4, 5], w=64, h=78, fs=50, gap=20), gap=18)), work="",
                            a="4. “1 less than 5 is 4.”"),
            dict(intro="In this problem you show 5 fingers and fold 1 down.", point="Fold 1 finger down: 1 less. 1 less than 5 is 4.",
                 steps=["Show 5 fingers.", "Fold 1 finger down.", "Count the fingers up: 4.", "Circle 4."],
                 say="“Show me 5 fingers. Fold 1 down. How many now?”", student="“1 less than 5 is 4.”",
                 reveals="Says “1 less than 5 is 4”. Note who counts all 5 again.", ell="Frame: “1 less than 5 is ___.”",
                 tier2="Fold the finger down with the child. Count the fingers up together.",
                 watch="Circling 5 (counts the folded finger). Note it; do not correct during the exit ticket.", stuck=_B,
                 tools=[FG(5), NT5(5)]),
            _S(["Show 5 fingers.", "Fold 1 down.", "Count the fingers up: 4."], ["Point to 5 on the track.", "Step back 1 box: 4."],
               "“1 less than 5 is 4.”", [FG(5), NT5(5)]),
            best=[b.FG(5), _T5(5, hide=[4]), b.FV(5)], tools=(b.FG(5), _T5(5)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many fingers are up after you fold 1 down.', choices=[3, 4, 5], answer=4,
                          correct_when='Shows 4 (fingers or the 4 card): “1 less than 5 is 4.”', tool={'k': 'fingers', 'n': 5}),
            at=0)
