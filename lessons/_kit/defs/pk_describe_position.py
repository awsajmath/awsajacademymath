"""PK4 · Describe position.
Sources: WRM Reception Autumn Block 4 (Circles and triangles) Step 4: the teaching slides (Where's my teddy? teddy under
the table, between the cones, in the box, behind the haystack), the step page (notes and guidance, key questions,
sentence stems, adult-led activities: position stories, obstacle course, treasure hunt with picture clues, hide the
teddy) and its Guide D teaching guide. Sheet ideas: MW4K Above and Below, Front and Behind, Over and Under sheets.
All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, numcards, line_of, dice, pos, container)

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)

L = dict(
    id="PK_Describe_position", warm_h=30, check_h=46,
    tools=["cube", "counters", "timer"],
    grade="PK4",
    title="Describe position",
    ican="I can say where something is: in, on, under, behind, between.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Autumn Block 4 · Step 4",
    warm_domains=["Numbers to 3", "Capacity"],
    warm=[
        dict(low=dict(q=f'How many birds? Circle the number.{V(stack(line_of("bird", 2, s=70, gap=40), numcards([1, 2, 3], w=60, h=70, fs=46, gap=30, write=False), gap=20))}',
                      a="2", slide="How many birds? Circle the number."),
             high=dict(q=f'Circle the dice with <b>3</b> dots.{V(side(dice(1, s=80), dice(3, s=80), dice(2, s=80), gap=30))}', a="the middle dice", slide="Circle the dice with 3 dots.")),
        dict(low=dict(q=f'Circle the <b>full</b> cup.{V(side(container("cup", 0, s=100), container("cup", 1, s=100), gap=50))}', a="the cup on the right", slide="Circle the full cup."),
             high=dict(q=f'Circle the cup with the <b>most</b> water.{V(side(container("cup", 0.45, s=90, col=None), container("cup", 0.85, s=90), container("cup", 0.2, s=90), gap=30))}',
                       a="the middle cup", slide="Circle the cup with the most water.")),
    ],
    prereq=[
        dict(q=f'Circle the teddy.{V(choose(["ball", "car", "teddy"], s=80, write=False))}', a="the teddy (on the right)", slide="Circle the teddy."),
        dict(q=f'Point to the table. Point to the teddy.{V(pos("teddy", "next", "table", W=310, H=170))}', a="points to the table, then to the teddy", slide="Point to the table. Point to the teddy."),
    ],
    intro=dict(
        vocab=[("under", "below, lower down"), ("in", "inside"), ("behind", "at the back, part hidden")],
        svg=side(caption(pos("ball", "under", "table", W=220, H=170), "under"), caption(pos("ball", "in", "box", W=220, H=170), "in"),
                 caption(pos("ball", "behind", "bush", W=220, H=170), "behind"), gap=40),
        rule="Position words tell us where something is.",
        stem="Teddy is ___ the ___.",
    ),
    ido=[
        dict(prompt="Where is teddy?", svg=pos("teddy", "under", "table", W=420, H=300),
             a="“Teddy is under the table.”",
             notes="SAY: 'Where's my teddy? I am looking ... There it is!' DO: Point to the table top, then slowly move your finger down to the teddy. "
                   "SAY: 'The table is on top. Teddy is lower down. Teddy is under the table.' Children point down and say: 'Teddy is under the table.' "
                   "Put a real teddy under a real table to show it."),
        dict(prompt="Where is teddy now?", svg=pos("teddy", "between", "cones", W=420, H=260),
             a="“Teddy is between the cones.”",
             notes="SAY: 'There is a cone here and a cone here. Teddy is in the middle.' DO: Point to one cone, then the teddy, then the other cone. "
                   "SAY: 'Teddy is between the cones.' Two children stand up; a third stands between them. All say: 'Sara is between Ali and Mona.' (use real names)"),
    ],
    wedo=[
        dict(prompt="Where is teddy?", svg=pos("teddy", "in", "box", W=420, H=280),
             a="“Teddy is in the box.”",
             notes="ASK: 'Where is teddy?' Take answers. Use a real box: put teddy inside. SAY: 'Teddy is inside the box. Teddy is in the box.' "
                   "Choral, then partners: one child says the sentence, the other points."),
        dict(prompt="Where's my teddy? Find teddy!", svg=pos("teddy", "behind", "bush", W=420, H=300),
             a="“Teddy is behind the bush.”",
             notes="Play the hide game: children cover their eyes while you hide a real teddy behind something in the room (a chair, the curtain). "
                   "ASK: 'Where's my teddy?' A child finds it and says where it was: 'Teddy is behind the chair.' Then look at the slide: 'We can only see teddy's head. Teddy is behind the bush.'"),
        dict(prompt="Which duck is on the box?", svg=side(F(pos("duck", "in", "box", W=240, H=190)), F(pos("duck", "on", "box", W=240, H=190)), gap=50),
             a="The duck on the right is on the box. The other duck is in the box.",
             notes="ASK: 'Which duck is on the box?' Children point. A child comes up and touches it. SAY: 'On is on top. In is inside.' "
                   "Act it: put a real cube on a cup, then in the cup. 'Is the cube in or on?' Children show the answer with their hands: flat hand on top for on, cupped hands for in."),
        dict(prompt="Listen and move teddy.", svg=pos("teddy", "next", "box", W=420, H=260),
             a="Children move teddy: in the box, behind the box, then on the box.",
             notes="Use a real box and teddy, like the obstacle course. SAY: 'Put teddy in the box.' A child does it. The class checks: 'Is teddy in the box? Yes!' "
                   "Next: 'Put teddy behind the box.' Then: 'Put teddy on the box.' After each move, all say the sentence: 'Teddy is ___ the box.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cat on the table.",
             svg=_w(stack(F(pos("cat", "under", "table", W=250, H=190, s=74)), F(pos("cat", "on", "table", W=250, H=190, s=74)), gap=20)),
             a="the bottom picture (the cat on the table)"),
        dict(stars=1, prompt="Color the duck under the chair.",
             svg=_w(stack(F(pos("duck", "on", "chair", W=250, H=170, s=64, icol="white")), F(pos("duck", "under", "chair", W=250, H=170, s=64, icol="white")), gap=20)),
             a="the duck under the chair (bottom picture) colored"),
        dict(stars=2, prompt="Draw a ball on the table.", svg=_w(pos(None, "on", "table", W=280, H=260)),
             a="a ball drawn on top of the table"),
        dict(stars=3, prompt="Circle the teddy behind the box.",
             svg=_w(stack(side(F(pos("teddy", "front", "box", W=190, H=180, s=92)), F(pos("teddy", "behind", "box", W=190, H=180, s=96)), gap=20),
                          side(F(pos("teddy", "on", "box", W=190, H=180, s=72)), gap=0), gap=20)),
             a="the top right picture (the teddy behind the box)"),
    ],
    exit=[
        dict(wide=True, prompt="Where is teddy? Say: Teddy is ___ the ___.", svg=pos("teddy", "under", "chair", W=440, H=260), work="",
             a="“Teddy is under the chair.” Then puts a real teddy behind a box when asked."),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B4 Step 4), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 4 · Step 4 · Describe position"
L["guide_url"] = "https://drive.google.com/file/d/1KhfDECVfEMh7TPJhW6uTqCNXdJ0NDkQO/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Position words tell us where something is. Children find teddy and say: “Teddy is under / in / behind / between the ___.”</p>
<div class="dnm"><b>Do not miss:</b> in and on are different. In is inside; on is on top.</div>
<h4>Key model</h4><p>A real teddy and a real box, table and chair: move it, then say the sentence.</p>
<h4>Avoid</h4><p>Left and right, maps and written position words. Keep it spoken and acted.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud; children point first, then circle. Rotate: numbers to 3, capacity.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a familiar toy: find the teddy.</li><li>Point to the object you name: table, then teddy.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the table, chair and box, pause. Touch and name each real object first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>under</b> = lower down, below</li><li><b>in</b> = inside</li><li><b>behind</b> = at the back, part hidden</li></ul>
<h4>Teacher words</h4><ul><li>“Where is teddy?”</li><li>“Can you put teddy under / in / behind the ___?”</li><li>“Is teddy in or on the box?”</li></ul>
<h4>Routine</h4><p>Move it, point to it, say it: “Teddy is ___ the ___.” Add between in the I Do.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Teddy under the table: point from the top down.</li><li>Teddy between the cones: one cone, teddy, other cone.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Says only “there”:</b> “Use a position word: Teddy is under the table.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Teddy in the box, the hide game (Where's my teddy?), in or on with real cubes and cups, then children move teddy to follow spoken instructions.</p>
<h4>Watch for</h4><ul><li><b>Mixes in and on:</b> “Is it inside or on top?” Show both with a cube and a cup.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. A small toy on each table to act it out.</p>
<h4>Skip if overloaded</h4><p>Protect: on, under. Leave drawing on the table (★★) and behind (★★★) until under and in are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>On the picture: “Where is teddy?” Child says “Teddy is under the chair.”</li><li>Then: “Now put teddy behind the box.” Child puts a real teddy behind a real box.</li></ul>
<h4>Show call</h4><p>Put a cube in a cup and another on a cup. “Which cube is in the cup? How do you know?” A child shows it.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“Teddy is ___ the ___.” “It is in / on / under / behind / between.”</p><h4>Support</h4><p>A small toy and a cup or box on each table to act out each picture first.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 4 Step 4 slides and adult-led ideas (Where's my teddy? hide game, position stories, obstacle course, treasure hunt); sheet ideas from the MW4K Above and Below, Front and Behind, and Over and Under sheets, redrawn. Materials: a teddy, a box, a table, a chair, 2 cones, cubes and cups.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they circle. Help: count 2 real toy birds and hold up 2 fingers; pour water into a real cup until it is full.")
for p, g in zip(L["prereq"], [
    _gd(point="Name the toys first, so we can say where each one is.", say="“Which one is the teddy? How do you know?”", ell="Show a real teddy and say “teddy” together.",
        tier2="Hold a real teddy, ball and car; the child gives you the teddy.",
        watch="Circling the ball. Response: show the real teddy: “This is a teddy. Find it in the picture.”"),
    _gd(point="Point to the object named. Position words tell where one thing is from another.", say="“Point to the table. Now point to the teddy. Is the teddy near the table?”", ell="Touch the real table and say “table” together.",
        tier2="Point to real objects in the room first.",
        watch="Pointing to the teddy both times. Response: touch a real table: “This is a table. Where is the table in the picture?”",
        stuck="Gate: if a child cannot name the table, chair and box, name the real objects before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Position words tell us where something is.",
                       ell="Pre-teach 3 words with actions: under (crouch low), in (step into a hoop), behind (step behind a chair).",
                       student="“Teddy is ___ the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use a real teddy and box; the child moves teddy as you say each word.")
for p, g in zip(L["ido"], [
    _gd(point="Under means lower down, below something. The table is on top, teddy is lower down.", say="“The table is on top. Teddy is lower down. Where is teddy?”", student="“Teddy is under the table.”",
        ell="Point down and say “under” together.", tier2="Put a real teddy under a real table.",
        watch="Saying “Teddy is down.” Response: “Down where? Below the table. Teddy is under the table.”"),
    _gd(point="Between means in the middle of two things: a cone on each side of teddy.", say="“A cone here, a cone here. Where is teddy? How do you know?”", student="“Teddy is between the cones.”",
        ell="Two hands apart, then point to the middle: “between”.", tier2="Stand a child between two others.",
        watch="Saying “next to”. Response: “There is a cone on this side and on this side. Teddy is in the middle: between.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="In means inside: the box is all round teddy.", say="“Where is teddy? Is teddy inside? How do you know?”", student="“Teddy is in the box.”",
        ell="Cupped hands for in.", tier2="The child puts a real teddy in a real box.",
        watch="Saying “Teddy is box.” Response: “The box is all round teddy. Teddy is in the box. Say it with me.”"),
    _gd(point="Behind means at the back, so we may only see part of it: we see teddy's head over the bush.", say="“We can only see teddy's head. Why? Where is teddy?”", student="“Teddy is behind the bush.”",
        ell="Stand behind a chair and say “behind”.", tier2="Play the hide game with a real teddy behind a chair.",
        watch="Saying “in the bush”. Response: “Is teddy inside the bush? Teddy is at the back. Behind.”"),
    _gd(point="In and on are different: on is on the top, in is inside.", say="“Which duck is on the box? Which is in? How do you know?”", student="“This duck is on the box.”",
        ell="Flat hand on top for on, cupped hands for in.", tier2="Put a real cube on and in a cup first.",
        watch="Choosing the duck in the box. Response: “On is on top. Is that duck on the top, or inside?”"),
    _gd(point="Follow a position word: it tells exactly where teddy goes from the box.", say="“Put teddy behind the box. Can you see all of teddy? Why not?”", student="“Teddy is behind the box.”",
        ell="Say the word and show the action at the same time.", tier2="Give one word at a time and model first.",
        watch="Putting teddy in front of the box. Response: “Can you see teddy? Behind means at the back, so the box hides teddy.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="On means on top. The cat on the table is on its top.", ell="Frame: “The cat is on the table.”", tier2="Put a real toy on a table first.",
        steps=["Look at both pictures.", "Find the table top.", "Which cat is on top?", "Circle it."], tell="“On is on top.”",
        watch="Circling the cat under the table. Response: “Is it on top or lower down? Lower down is under.”"),
    _gd(point="Under means lower down. The duck under the chair is below the seat.", ell="Frame: “The duck is under the chair.”", tier2="Put a real toy under a real chair.",
        steps=["Look at both ducks.", "Find the seat.", "Which duck is lower down?", "Color that duck."], tell="“Under is lower down.”",
        watch="Coloring the duck on the chair. Response: “Is that duck on the seat or lower down?”"),
    _gd(point="★★ Draw on: the ball goes on the top of the table.", ell="Frame: “The ball is on the table.”", tier2="Put a real ball on a real table first, then draw.",
        steps=["Find the top of the table.", "Draw a ball sitting on top.", "Say: The ball is on the table."], tell="“On is on top.”",
        watch="Drawing under the table. Response: “Where is the top? On means on top.”"),
    _gd(point="★★★ Behind means at the back: we see only part of teddy.", ell="Frame: “Teddy is behind the box.”", tier2="Act it with a real toy and box.",
        steps=["Look at all 3 pictures.", "Which teddy is at the back, part hidden?", "Circle it."], tell="“Behind is at the back. We see only part of it.”",
        watch="Circling the teddy on the box. Response: “Is it on top or at the back? Can we see all of it?”", reveals="Can tell behind from in front of and on. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Say where teddy is, then put teddy in a position; say how you know.", reveals="Says “Teddy is under the chair” and puts teddy behind a box. Note who uses “there” or mixes behind and in front.",
        ell="Frame: “Teddy is ___ the ___.”", tier2="Allow the child to point and say one word (under) first.",
        watch="Saying “on the chair”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.dots(3), w.shape_pick("triangle", ["square", "circle", "triangle"], "triangle", when="last week"), w.old(L, 1, "last month"),
         w.pattern_next(["car", "ball", "car", "ball"], ["ball", "car", "teddy"], "car", when="last month")])  # was a 2nd counting box (QA qw7)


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


def _add26s(L, cards):
    """cards: {section: [(intro, steps, tools, support), ...]}: Introduce, How to do it (when missing) and Tools at the top, the card at the end."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, steps, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro, steps=steps if "How to do it" not in g else None, tools=tools)
            p["guide"] = head + g + _gd26(support=sup)


POS = lambda obj="teddy", hide=True: {"k": "position", "obj": obj, "hide": hide}
_add26s(L, {
    "prereq": [
        ("In this problem we find the teddy.", ["Look at the 3 toys.", "Name each one: ball, car, teddy.", "Circle the teddy."],
         [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "yellow"}, {"kind": "car", "n": 1, "color": "red"}, {"kind": "teddy", "n": 1}]}],
         _S(["Put a real ball, car and teddy on the table.", "Say each name. Give me the teddy."], ["Point to each picture and say its name.", "Circle the teddy."],
            "“This is a teddy.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "yellow"}, {"kind": "car", "n": 1, "color": "red"}, {"kind": "teddy", "n": 1}]}])),
        ("In this problem we point to the table and the teddy.", ["Say: “Point to the table.”", "Say: “Point to the teddy.”", "Ask: “Is the teddy near the table?”"],
         [POS(hide=False)],
         _S(["Touch a real table. Say “table”.", "Put a teddy next to it. Touch the teddy. Say “teddy”."], ["Point to the table in the picture.", "Point to the teddy."],
            "“First we name things. Then we can say where they are.”", [POS(hide=False)])),
    ],
    "ido": [
        ("In this problem we say where teddy is: under the table.", ["Point to the table top.", "Move your finger down to teddy.", "Say: “Teddy is under the table.”"],
         [POS()], _S(["Put a real teddy under a real table.", "Crouch low and point: under."], ["Point to the table top, then down to teddy.", "Say: “Teddy is lower down.”"],
                     "“The table is on top. Teddy is lower down: under.”", [POS()])),
        ("In this problem teddy is between 2 cones.", ["Point to one cone.", "Point to teddy.", "Point to the other cone.", "Say: “Teddy is between the cones.”"],
         [{"k": "objects", "items": [{"kind": "cup", "n": 2, "color": "orange"}, {"kind": "teddy", "n": 1}], "label": "Picture counters: 2 cones and teddy"}],
         _S(["Stand 2 cups (cones) apart. Put a teddy in the middle.", "Touch cone, teddy, cone."], ["Point to each cone, then to teddy in the middle."],
            "“A cone on each side. Teddy is in the middle: between.”", [{"k": "objects", "items": [{"kind": "cup", "n": 2, "color": "orange"}, {"kind": "teddy", "n": 1}], "label": "Picture counters: 2 cones and teddy"}])),
    ],
    "wedo": [
        ("In this problem teddy is in the box.", ["Point to the box.", "Is teddy inside?", "Say: “Teddy is in the box.”"],
         [POS()], _S(["Put a real teddy inside a real box.", "Cup your hands: in."], ["Trace the box around teddy with a finger."],
                     "“The box is all round teddy: in.”", [POS()])),
        ("In this problem we find teddy behind the bush.", ["Look: we see only teddy's head.", "Teddy is at the back.", "Say: “Teddy is behind the bush.”"],
         [POS()], _S(["Hide a real teddy behind a chair.", "Find it. Say: “Teddy is behind the chair.”"], ["Point to the bush, then to teddy's head.", "Teddy is at the back, part hidden."],
                     "“Behind means at the back. We see only part of it.”", [POS()])),
        ("In this problem we find the duck on the box.", ["Look at both ducks.", "Find the box top.", "Point to the duck on top.", "Say: “This duck is on the box.”"],
         [POS("cup")], _S(["Put a cube on a cup, then in the cup.", "Flat hand for on, cupped hands for in."], ["Point to the top of each box.", "Is the duck on the top or inside?"],
                          "“On is on top. In is inside.”", [POS("cup")])),
        ("In this problem we listen and move teddy.", ["Say: “Put teddy in the box.”", "Then behind the box.", "Then on the box.", "Say the sentence after each move."],
         [POS(hide=False)], _S(["Give a child a real teddy and box.", "Say one word at a time: in, behind, on.", "The child moves teddy. All say the sentence."],
                               ["Show a picture card for each word.", "The child copies the picture with teddy."], "“The word tells where teddy goes.”", [POS(hide=False)])),
    ],
    "youdo": [
        ("In this problem we find the cat on the table.", None, [POS("cup")],
         _S(["Put a toy cat on a real table, then under it.", "Say on, under."], ["Point to the table top in each picture.", "Circle the cat on the top."],
            "“On is on top.”", [POS("cup")])),
        ("In this problem we find the duck under the chair.", None, [POS("ball")],
         _S(["Put a toy duck on a chair, then under it.", "Say on, under."], ["Point to the seat in each picture.", "Color the duck lower down."],
            "“Under is lower down, below the seat.”", [POS("ball")])),
        ("In this problem we draw a ball on the table.", None, [POS("ball")],
         _S(["Put a real ball on a real table.", "Touch the top. Say “on”."], ["Trace the table top with a finger.", "Draw the ball sitting on it."],
            "“On is on top.”", [POS("ball")])),
        ("In this problem we find the teddy behind the box.", None, [POS()],
         _S(["Put a real teddy in front of, behind and on a box.", "Ask: “Can you see all of teddy?”"], ["Point to each picture.", "Find the teddy that is part hidden. Circle it."],
            "“Behind is at the back. We see only part of it.”", [POS()])),
    ],
    "exit": [
        ("In this problem we say where teddy is.", ["Point to the chair.", "Point to teddy.", "Say: “Teddy is under the chair.”", "Put a real teddy behind a box."],
         [POS()], _S(["Put a real teddy under a real chair.", "Crouch low: under.", "Then put teddy behind a box."], ["Point to the seat, then down to teddy."],
                     "“Teddy is lower down: under the chair.”", [POS()])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 3."],
          point="The last number we say tells how many: 3.", ell="Frame: “There are 3 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 3}],
          support=_S(["Put a counter on each dot.", "Count: 1, 2, 3."], ["Draw 3 dots.", "Tick each dot as you count."], "“The last number tells how many: 3.”",
                     [{"k": "dotcards", "n": 3}, {"k": "fingers", "n": 3}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 corners.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "hideNames": True}],
          support=_S(["Hold a square, a circle and a triangle block.", "Touch each corner and count."], ["Draw a triangle.", "Dot its 3 corners."],
                     "“3 corners, 3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at both cups.", "Find the one with water to the top.", "Circle it."],
          point="Full means it holds as much as it can: water to the top.", ell="Frame: “This cup is full.”", tier2="Pour water into a real cup until it is full.",
          watch="Circling the empty cup. Response: “Is there any water in it?”", tools=[{"k": "jug", "scale": False, "jugs": [0, 1]}],
          support=_S(["Pour water into a clear cup to the top.", "Put an empty cup next to it. Say full, empty."], ["Point to each cup.", "Circle the one with water to the top."],
                     "“Full means to the top.”", [{"k": "jug", "scale": False, "jugs": [0, 1]}])),
    _gd26(intro="In this box we find what comes next in the pattern.", steps=["Say the pattern: car, ball, car, ball.", "Say what comes next: car.", "Circle the car."],
          point="An AB pattern repeats: car, ball, again and again. After ball comes car.", ell="Clap and say: “car, ball, car, ball, car.”", tier2="Point to each picture as you say it.",
          watch="Circling the ball. Response: “What comes after ball? Say it again.”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}],
          support=_S(["Make the pattern with a toy car and a ball: car, ball, car, ball.", "Say it. Put the next one: a car."], ["Point to each picture and say it.", "Say the next one: car."],
                     "“Car, ball, car, ball ... car comes next.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}])),
]

L["student_intro"] = "In this lesson we will say where things are: in, on, under, behind and between."


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_P = lambda scene, items, ask: b.PS(scene, items, ask=ask)
set_best(L, {
    "warm": [
        [b.DI(3), b.DC(3, "dice"), b.FD(3, "dice")],
        [b.S2("square", "circle", "triangle", show=["vertices"], hide=True), b.PB(["triangle"]), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])],
        [b.JUG(0, 1), b.POUR(["cup", "cup"], [0, 1], ask="full")],
        b.PATB("AB", 2, 1, items="objects", colors=("red", "yellow")),
    ],
    "prereq": [
        [b.OBI(("ball", 1, "yellow"), ("car", 1, "red"), ("teddy", 1)), b.SORT(["ball", "car", "teddy"], ["teddy", "not teddy"], answers=["not teddy", "not teddy", "teddy"])],
        [b.POS("teddy", hide=False), _P("table", [["teddy", "next to", "table"]], "teddy")],
    ],
    "ido": [
        [_P("table", [["teddy", "under", "table"]], "under"), b.POS("teddy"), b.GMAP(cols=3, rows=3, items=[[1, 1, "table"], [1, 0, "teddy"]], char="none")],
        [_P("park", [["teddy", "between", "cones"]], "between"), {"k": "objects", "items": [{"kind": "cup", "n": 2, "color": "orange"}, {"kind": "teddy", "n": 1}], "label": "Picture counters: 2 cones and teddy"},
         b.GMAP(cols=3, rows=1, items=[[0, 0, "cone"], [1, 0, "teddy"], [2, 0, "cone"]], char="none")],
    ],
    "wedo": [
        [_P("bedroom", [["teddy", "in", "box"]], "in"), b.POS("teddy")],
        [_P("park", [["teddy", "behind", "bush"]], "behind"), b.POS("teddy")],
        [_P("table", [["duck", "on", "box"], ["duck", "in", "box"]], "on"), b.POS("cup")],
        [_P("bedroom", [["teddy", "in", "box"], ["teddy", "behind", "box"], ["teddy", "on", "box"]], "in, behind, on"), b.POS("teddy", hide=False)],
    ],
    "youdo": [
        [_P("table", [["cat", "on", "table"], ["cat", "under", "table"]], "on"), b.POS("cup")],
        [_P("classroom", [["duck", "on", "chair"], ["duck", "under", "chair"]], "under"), b.POS("ball")],
        [_P("table", [["ball", "on", "table"]], "on"), b.POS("ball")],
        [_P("bedroom", [["teddy", "in front of", "box"], ["teddy", "behind", "box"], ["teddy", "on", "box"]], "behind"), b.POS("teddy")],
    ],
    "exit": [
        [_P("classroom", [["teddy", "under", "chair"], ["teddy", "behind", "box"]], "under"), b.POS("teddy")],
    ],
})
_S = lambda scene, items, ask, obj: (b.PS(scene, items, ask=ask, hide=False), b.POS(obj))
set_support_tools(L, {
    "warm": [(b.CN(3, color="red"), b.DC(3)), (b.PB(["triangle", "square"]), b.S2("square", "circle", "triangle", show=["vertices"])), (b.POUR(["cup", "cup"], [0, 1], ask="full"), b.JUG(0, 1)),
             b.PATS("AB", 2, 1, items="objects", colors=("red", "yellow"))],
    "prereq": [(b.OBI(("ball", 1, "yellow"), ("car", 1, "red"), ("teddy", 1)), b.OBI(("ball", 1, "yellow"), ("car", 1, "red"), ("teddy", 1))), _S("table", [["teddy", "next to", "table"]], "teddy", "teddy")],
    "ido": [_S("table", [["teddy", "under", "table"]], "under", "teddy"), (b.PS("park", [["teddy", "between", "cones"]], ask="between", hide=False), b.GMAP(cols=3, rows=1, items=[[0, 0, "cone"], [1, 0, "teddy"], [2, 0, "cone"]], char="none"))],
    "wedo": [_S("bedroom", [["teddy", "in", "box"]], "in", "teddy"), _S("classroom", [["teddy", "behind", "chair"]], "behind", "teddy"), _S("table", [["cube", "on", "cup"], ["cube", "in", "cup"]], "on", "cup"),
             _S("bedroom", [["teddy", "in", "box"], ["teddy", "behind", "box"], ["teddy", "on", "box"]], "in, behind, on", "teddy")],
    "youdo": [_S("table", [["cat", "on", "table"], ["cat", "under", "table"]], "on", "cup"), _S("classroom", [["duck", "on", "chair"], ["duck", "under", "chair"]], "under", "ball"),
              _S("table", [["ball", "on", "table"]], "on", "ball"), _S("bedroom", [["teddy", "in front of", "box"], ["teddy", "behind", "box"]], "behind", "teddy")],
    "exit": [_S("classroom", [["teddy", "under", "chair"], ["teddy", "behind", "box"]], "under", "teddy")],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dice', 'n': 1, 'value': 3}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cup on the right', tool={'k': 'jug', 'scale': False, 'jugs': [0, 1]}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['car', 'ball'], answer='car', correct_when='Points to or taps car: the car (in the middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the teddy.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the teddy (on the right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'car', 'n': 1, 'color': 'red'}, {'kind': 'teddy', 'n': 1}]}),
        dict(mode='point', prompt='Point to the teddy.', correct_when='Points to points to the table, then to the teddy', tool={'k': 'position', 'obj': 'teddy', 'hide': False}),
    ],
    "ido": [
        dict(mode='say', prompt='Where is teddy?', frame='Teddy is ___ the table.', correct_when='Says it (or points while the adult says it): “Teddy is under the table.”', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='say', prompt='Where is teddy now?', frame='Teddy is ___ the cones.', correct_when='Says it (or points while the adult says it): “Teddy is between the cones.”', tool={'k': 'objects', 'items': [{'kind': 'cup', 'n': 2, 'color': 'orange'}, {'kind': 'teddy', 'n': 1}], 'label': 'Picture counters: 2 cones and teddy'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Where is teddy?', frame='Teddy is in the ___.', correct_when='Says it (or points while the adult says it): “Teddy is in the box.”', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='say', prompt="Where's my teddy?", frame='Teddy is ___ the bush.', correct_when='Points to it and says it (or points while the adult says it): “Teddy is behind the bush.”', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='point', prompt='Point to the duck that is on the box.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to The duck on the right is on the box. The other duck is in the box.', tool={'k': 'position', 'obj': 'cup', 'hide': True}),
        dict(mode='build', prompt='Listen and move teddy.', correct_when='Builds it: Children move teddy: in the box, behind the box, then on the box.', tool={'k': 'position', 'obj': 'teddy', 'hide': False}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cat on the table.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom picture (the cat on the table)', tool={'k': 'position', 'obj': 'cup', 'hide': True}),
        dict(mode='build', prompt='Use counters to show the duck under the chair.', correct_when='Builds it: the duck under the chair (bottom picture) colored', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='build', prompt='Put a counter on the table.', correct_when='Builds it: a ball drawn on top of the table', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the teddy behind the box.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top right picture (the teddy behind the box)', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
    "exit": [
        dict(mode='say', prompt='Show it with counters and say it.', frame='Teddy is ___ the ___.', correct_when='Shows it and says it: “Teddy is under the chair.” Then puts a real teddy behind a box when asked.', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
    ],
})
