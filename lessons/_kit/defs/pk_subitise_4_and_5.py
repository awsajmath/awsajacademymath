"""PK4 · Subitize 4 and 5.
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 2: the teaching slides (dot plates: How many dots? Show the
number on your fingers; match the numerals 4 and 5 to the plates; find a partner with the same plate), the step page
(notes and guidance, key questions, sentence stems, adult-led activities: buttons on a five frame, dot plates and
fingers, bean-bag swat on numeral cards 1 to 5, the missing picture card game) and its Guide D teaching guide.
Sheet ideas: MW4K Counting and Cardinality, Count the Pictures and Counting on a Ten Frame sheets. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, match, numcards, line_of, plate, PLATES, hand, drawbox)

V = lambda s: f'<div class="vis">{s}</div>'
P = lambda k, s=170: plate(PLATES[k] if isinstance(k, str) else k, s=s)
# new arrangements used only on the sheet (not in the I Do / We Do)
P4_PAIRS = [(-0.75, -0.45), (-0.75, 0.45), (0.75, -0.45), (0.75, 0.45)]        # 2 and 2, far apart
P4_SLANT = [(-0.75, -0.75), (-0.25, -0.25), (0.25, 0.25), (0.75, 0.75)]
P5_RING = [(0, -0.9), (0.86, -0.28), (0.53, 0.73), (-0.53, 0.73), (-0.86, -0.28)]
P5_2AND3 = [(-0.8, -0.5), (-0.8, 0.5), (0.5, -0.8), (0.5, 0), (0.5, 0.8)]

L = dict(
    id="PK_Subitise_4_and_5", warm_h=30, check_h=46,
    tools=["dots", "tenframe", "counters", "timer"],
    grade="PK4",
    title="Subitize 4 and 5",
    slug="pk-subitise-4-and-5",  # keep live URL after US spelling title change
    ican="I can see 4 and 5 without counting.",
    ccss="K.CC.B.5",
    wrm="WRM Reception · Autumn Block 5 · Step 2",
    warm_domains=["Shapes", "Sorting"],
    warm=[
        dict(low=dict(q=f'Color the <b>triangles</b>.{V(choose(["triangle", "circle", "triangle"], s=70, col="white", write=False))}', a="the first and the last shape", slide="Color the triangles."),
             high=dict(q=f'Circle <b>all</b> the triangles.{V(choose(["tri_thin", "circle", "tile_down", "treeslice"], s=60, gap=16, col="white", write=False))}',
                       a="the thin triangle and the upside-down triangle", slide="Circle all the triangles.")),
        dict(low=dict(q=f'Circle the ball that is a <b>different</b> color.{V(choose(["ball", "ball", "ball", "ball"], s=60, gap=16, col=["#d33", "#d33", "#2f6fd1", "#d33"], write=False))}',
                      a="the blue ball (third)", slide="Circle the ball that is a different color."),
             high=dict(q=f'Circle <b>all</b> the red things.{V(choose(["apple", "banana", "car", "pear"], s=60, gap=16, write=False))}',
                       a="the apple and the car", slide="Circle all the red things.")),
    ],
    prereq=[
        dict(q=f'How many dots? Show me on your fingers.{V(P("3tri", 150))}', a="3 (shows 3 fingers)", slide="How many dots? Quick! Show me on your fingers."),
        dict(q=f'How many cars? Touch and count.{V(line_of("car", 4, s=70, gap=24))}', a="4", slide="How many cars? Touch and count."),
    ],
    intro=dict(
        vocab=[("subitize", "see how many in a flash"), ("without counting", "no touching, no saying 1, 2, 3"), ("arrangement", "how the dots are placed")],
        svg=side(caption(P("4sq", 150), "4"), caption(P("4line", 150), "4"), caption(P("4T", 150), "4"), gap=50),
        rule="I can see how many without counting. 4 can look different and still be 4.",
        stem="I can see ___ without counting. I can subitize ___.",
    ),
    ido=[
        dict(prompt="How many dots? Show me on your fingers.", svg=side(P("4sq", 240), hand(4, 200), gap=80),
             a="4. “I can see 4 without counting.”",
             notes="DO: Show a real paper plate with 4 dots like a dice for 2 seconds, then hide it. SAY: 'How many dots? Don't count. Show me on your fingers.' "
                   "Show the slide. SAY: 'I saw 2 at the top and 2 at the bottom. That is 4. I did not count. I can subitize 4.' Children show 4 fingers. All say: 'I can see 4 without counting.'"),
        dict(prompt="How many dots now?", svg=side(P("5line", 260), hand(5, 200), gap=70),
             a="5. A line of 5 dots.",
             notes="Flash a plate with 5 dots in a line, then hide it. SAY: 'A line is harder. I saw 3 and 2 more. That is 5.' Show the slide. "
                   "Point to 3 dots, then 2 dots: '3 and 2. 5.' Count once to check: 1, 2, 3, 4, 5. Children show 5 fingers (a whole hand)."),
    ],
    wedo=[
        dict(prompt="Quick! How many dots?", svg=P("4T", 280),
             a="4", notes="Flash the slide for 2 seconds (cover it with paper, then lift and drop). ASK: 'How many? Show me on your fingers.' "
                          "Children hold up fingers. ASK: 'How did you see it?' A child says: '3 on top and 1 below.' Count once together to check: 4."),
        dict(prompt="Quick! How many dots?", svg=P("5pyr", 280),
             a="5", notes="Flash, then hide. Children show fingers. ASK: 'What did you see?' Take 2 ways: '1, 2 and 2' or '3 at the bottom and 2 on top.' "
                          "SAY: 'Different ways of seeing, same number: 5.' All say: 'I can see 5 without counting.'"),
        dict(prompt="Match the number to the plate.", svg=match([P("5W", 200), P("4zig", 200)], [4, 5], gap=70),
             a="The zigzag of 4 goes to 4. The W of 5 goes to 5.",
             notes="Put numeral cards 4 and 5 on the board. Flash one plate, then show it. A child draws a line to its numeral. "
                   "ASK: 'How did you know it was 5?' Accept: 'I saw 3 and 2.' Then partners: each child gets a plate and finds a partner with the same number."),
        dict(prompt="Bean-bag swat: throw to the number you see.", svg=stack(P("4L", 190), numcards([1, 2, 3, 4, 5], w=70, h=80, fs=52, gap=20, write=False), gap=26),
             a="the bean bag lands on 4",
             notes="Lay numeral cards 1 to 5 on the floor. Flash a dot plate. A child throws a bean bag (or swats with a fly swat) at the numeral that matches. "
                   "The class checks: 'Is it 4? Show me on your fingers.' Use plates of 1 to 5 in new arrangements; repeat with 4 or 5 children."),
    ],
    youdo=[
        dict(stars=1, prompt="Color the plate with 4 dots.", svg=_w(side(P("4diam", 160), P("5dice", 160), gap=40)),
             a="the first plate (4 dots)"),
        dict(stars=1, prompt="Match each plate to the hand.", svg=match([P("5cross", 160), P("3line", 160)], [hand(3, 140), hand(5, 140)], gap=40),
             a="the cross of 5 to 5 fingers, the line of 3 to 3 fingers"),
        dict(stars=2, prompt="Circle 2 plates that are the same.",
             svg=_w(stack(side(P(P5_RING, 150), P(P4_PAIRS, 150), gap=36), side(P(P5_2AND3, 150), gap=0), gap=24)),
             a="the ring of 5 and the 2 and 3 plate (both 5)"),
        dict(stars=3, prompt="Draw 5 dots on the plate.", svg=_w(plate([], s=260)),
             a="5 dots in any arrangement; a partner sees 5 without counting"),
    ],
    exit=[
        dict(wide=True, prompt="Quick! How many dots? Show me on your fingers.", svg=side(P(P4_SLANT, 190), P("5scat", 190), gap=80), work="",
             a="4 (the slant), then 5 (the scattered plate), shown on fingers without counting"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 2), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 2 · Subitise 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1ESzQpZlIBppj2dcRA_A_eEqjKck6LXDg/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children see 4 and 5 in a flash, without counting, and show them on their fingers: “I can see ___ without counting.”</p>
<div class="dnm"><b>Do not miss:</b> 4 is not always the dice square. 4 in a line, an L or a T is still 4; 5 in a line or a pyramid is still 5.</div>
<h4>Key model</h4><p>Paper dot plates flashed for 2 seconds, then hidden. Fingers show the number.</p>
<h4>Avoid</h4><p>Leaving the plate up so children count one by one. Numbers past 5. Writing numerals.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Children do one side: ★ Try this or ★★ Challenge. 3 minutes. Read every question aloud; children point first, then circle or color. Rotate: shapes, sorting.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>See 3 dots in a flash and show 3 fingers.</li><li>Touch and count 4 cars.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot subitize 3, pause. Flash plates of 1, 2 and 3 only, then build to 4 with the dice pattern.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>subitize</b> = see how many in a flash</li><li><b>without counting</b> = no touching, no 1, 2, 3</li><li><b>arrangement</b> = how the dots are placed</li></ul>
<h4>Teacher words</h4><ul><li>“How many? Show me on your fingers.”</li><li>“How did you see it?”</li><li>“Where are the 2? Where are the 3?”</li></ul>
<h4>Routine</h4><p>Flash, hide, fingers up, say how you saw it, then count once to check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Flash 4 like a dice: 2 and 2.</li><li>Flash 5 in a line: 3 and 2.</li><li>Show the hand with the same number.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts each dot:</b> flash faster. “What groups did you see?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Flash plates of 4 and 5 in new arrangements, match numerals to plates, find a partner with the same plate, then bean-bag swat on numeral cards 1 to 5.</p>
<h4>Watch for</h4><ul><li><b>Thinks a new arrangement is a new number:</b> “Different place, same number.” Count once to check.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Counters and a five frame on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: see 4, see 5. Leave the same-number plates (★★) and drawing 5 dots (★★★) until 4 and 5 are seen in a flash.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Cover both plates. Show the 4 plate for 2 seconds: child shows 4 fingers. Then the 5 plate: 5 fingers.</li><li>If time: “How did you see it?”</li></ul>
<h4>Show call</h4><p>Show 2 plates of 5 in different arrangements. “Are they the same number? How do you know?” A child says the groups they see.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see ___ without counting.” “I can subitize ___.” “I saw ___ and ___.”</p><h4>Support</h4><p>Counters on a five frame to copy the plate, then count once to check.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 2 slides and adult-led ideas (dot plates and fingers, buttons on a five frame, bean-bag swat on numeral cards, the missing picture card game); sheet ideas from the MW4K Counting and Cardinality and Counting on a Ten Frame sheets, redrawn. Materials: paper plates with 1 to 5 dots in different arrangements, numeral cards 1 to 5, bean bags, a five frame, buttons or counters.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Children choose one side.",
                      tier2="Read every question aloud. Let children point before they color. Help: trace each shape with a finger and count the corners; put real red and blue balls on the table and sort them.")
for p, g in zip(L["prereq"], [
    _gd(point="See 3 in a flash.", say="“Quick! How many? Show me.”", ell="Show 3 fingers and say “three” together.",
        tier2="Flash a real dice on 3 several times.",
        watch="Counting the dots one by one. Response: flash it faster: “What shape did you see? A triangle of 3.”"),
    _gd(point="Count 4 objects, touching each once.", say="“How many cars?”", ell="Frame: “There are 4 cars.”",
        tier2="Move 4 toy cars into a line as you count.",
        watch="Touching a car twice. Response: “One number for each car.”",
        stuck="Gate: if a child cannot subitize 3, flash plates of 1, 2 and 3 before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="We can see small numbers without counting. 4 can look different and still be 4.",
                       ell="Pre-teach 3 words: subitize (flash hands open and shut), without counting (finger on lips), arrangement (move counters around).",
                       student="“I can see ___ without counting.” Rehearse: choral, partner, on your own.",
                       tier2="Copy a plate with counters on a five frame, then say the number.")
for p, g in zip(L["ido"], [
    _gd(point="See 4 as 2 and 2.", say="“I saw 2 at the top and 2 at the bottom. 4.”", student="“I can see 4 without counting.”",
        ell="Show 2 fingers on each hand, then put them together: 4.", tier2="Copy the plate with 4 counters, then flash it again.",
        watch="Starting to count aloud. Response: “No counting. Flash! What did you see?”"),
    _gd(point="See 5 as 3 and 2.", say="“A line is harder. I saw 3 and 2 more.”", student="“I can see 5 without counting.”",
        ell="Show a whole hand: 5.", tier2="Cover 2 dots, show 3, then show all 5.",
        watch="Saying 4 for the line. Response: “Let's count once to check: 5.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="See 4 in a new arrangement.", say="“How did you see it?”", student="“I saw 3 and 1. I can see 4.”",
        ell="Frame: “I saw ___ and ___.”", tier2="Flash it 3 times before asking.",
        watch="Saying a new number because the dots moved. Response: “Different place, same number. Count to check.”"),
    _gd(point="See 5 in different ways.", say="“What did you see?”", student="“I saw 3 and 2. 5.”",
        ell="Point to each small group as children say its number.", tier2="Show the plate longer, then shorter.",
        watch="Counting each dot. Response: “Flash! Show me fingers first.”"),
    _gd(point="Match a numeral to a plate.", say="“Which number shows how many?”", student="“This plate shows 5.”",
        ell="Say the number word as you point to the card.", tier2="Forced choice: “4 or 5?”",
        watch="Joining straight across. Response: “How many dots? Find that number.”"),
    _gd(point="Recognize a numeral to match a flash of dots.", say="“Throw to the number you see.”", student="“It is 4.”",
        ell="Say the numbers 1 to 5 as you point to the floor cards.", tier2="Use only cards 3, 4 and 5 at first.",
        watch="Throwing to 5 for 4 dots. Response: “Show me on your fingers. Now find that number.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Find the plate with 4.", ell="Frame: “This plate has 4 dots.”", tier2="Cover one plate, look at the other, then swap.",
        steps="1. Look at a plate. 2. How many? 3. Is it 4? 4. Color that plate.", tell="“Look, don't count. How many?”",
        watch="Coloring the dice 5. Response: “Show me on your fingers. Is it 4 or 5?”"),
    _gd(point="Match dots to the same number of fingers.", ell="Frame: “3 dots, 3 fingers.”", tier2="Hold up your fingers next to each picture.",
        steps="1. Look at the plate. 2. How many dots? 3. Find the hand with that many fingers. 4. Draw a line.", tell="“Same number of dots and fingers.”",
        watch="Joining straight across. Response: “How many fingers on this hand?”"),
    _gd(point="★★ Same number, different arrangement.", ell="Frame: “They both have 5.”", tier2="Copy each plate with counters.",
        steps="1. Look at each plate. 2. Say how many. 3. Find 2 that are the same. 4. Circle them.", tell="“Different place, same number.”",
        watch="Circling plates that look alike. Response: “How many on each? Count to check.”"),
    _gd(point="★★★ Make your own arrangement of 5.", ell="Frame: “I drew 5 dots.”", tier2="Put 5 counters on the plate first, then draw a dot under each.",
        steps="1. Draw one dot. 2. Keep going: 2, 3, 4, 5. 3. Stop at 5. 4. Show a partner: can they see 5 in a flash?", tell="“Make 5 your way.”",
        watch="Drawing 6 or more. Response: “Count your dots. Cross one out.”", reveals="Can make 5 in a new arrangement. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="See 4 and 5 in a flash and show them on fingers.", reveals="Shows 4 and 5 fingers without counting. Note who counts dot by dot or says the wrong number.",
        ell="Frame: “I can see ___.”", tier2="Allow a second flash.",
        watch="Counting aloud while looking. Note it; do not correct during the exit ticket."),
]): p["guide"] = g
