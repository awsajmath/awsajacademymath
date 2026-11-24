"""PK4 · Compare capacity (Block 8, Spring). Not the Autumn step of the same name (Block 2, week 3): this file keeps its
own id and slug so both lessons can live on the site.
Sources: WRM Reception Spring Block 2 (Mass and capacity) Step 4: the teaching slides (which container has the
greatest capacity? three beakers; how many cups of water can this container hold: 2, 2, 3; then which holds the most;
your turn: order containers from the smallest to the greatest capacity), the step page (notes and guidance, adult-led
ideas: pour one container into another, nesting bowls, tall and wide) and its Guide D teaching guide. Redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, frame, numcards, balance, hand, fiveframe, one, pattern, choose
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, pick, rings, attach, jug, vessel, holds, cups, cup, arrow



def _row(*vs, gap=40):
    """containers standing on one shelf line."""
    return side(*vs, gap=gap, valign="bottom")


L = dict(
    id="PK_Compare_capacity_spring", slug="pk-compare-capacity-spring", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "numbertrack"],
    grade="PK4",
    title="Compare capacity",
    ican="I can find which container holds more.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Spring Block 2 · Step 4",
    warm_domains=["Number", "Mass", "Number", "Pattern"],
    warm=[],
    prereq=[
        dict(q=f'Circle how many stones.{V(side(jug(4, "stone", per=2, us=64, w=150, h=130), numcards([3, 4, 5], w=60, h=72, fs=48, gap=14, write=False), gap=30))}',
             a="4", slide="Circle how many stones."),
        dict(q=f'Count the cups. How many?{V(cups(3, s=1.5, gap=24))}', a="3", slide="Count the cups. How many?"),
    ],
    intro=dict(
        vocab=[("more", "a bigger amount fits inside"), ("less", "a smaller amount fits inside"), ("the most", "more than all the others")],
        svg=_row(holds("glass", 2, vs=1.1), holds("bowl", 3, vs=1.0), gap=60),
        rule="Fill each one with the same cup. More cupfuls: it holds more.",
        stem="The ___ holds more.",
    ),
    ido=[
        dict(prompt="Which container holds the most?", svg=_row(vessel("glass", 0, 1.2), vessel("tall", 0, 1.0), vessel("glass", 0, 1.7), gap=60),
             a="the big glass on the right. Check: fill each with the same cup and count.",
             notes="ASK: 'Which holds the most?' Take guesses. Many point to the tall one. SAY: 'Let's check. We use the same cup each time.' "
                   "Do not tell the answer yet."),
        dict(prompt="How many cups of water fill the small glass?", svg=side(cups(4, s=1.1, gap=14), vessel("glass", 0, 1.3), gap=60),
             a="2 cupfuls. “The glass holds 2 cupfuls.”",
             notes="DO: Pour cup by cup into the small glass. Count together: 1, 2. SAY: 'It is full.' All say: 'The glass holds 2 cupfuls.'"),
    ],
    wedo=[
        dict(prompt="How many cups fill the tall glass?", svg=side(cups(4, s=1.1, gap=14), vessel("tall", 0, 1.0), gap=60),
             a="2 cupfuls. The tall glass holds the same as the small glass.",
             notes="A child pours cup by cup. The class counts: 1, 2. ASK: 'Is it full?' SAY: 'The tall glass holds 2 cupfuls. Tall does not mean more.'"),
        dict(prompt="How many cups fill the big glass?", svg=side(cups(4, s=1.1, gap=14), vessel("glass", 0, 1.7), gap=60),
             a="3 cupfuls. “The big glass holds 3 cupfuls.”",
             notes="A child pours; the class counts: 1, 2, 3. All say: 'The big glass holds 3 cupfuls.'"),
        dict(prompt="Which holds the most?", svg=_row(holds("glass", 2, 1.2), holds("tall", 2, 1.0), holds("glass", 3, 1.7), gap=60),
             a="the big glass: 3 cupfuls is the most",
             notes="Stand the 3 glasses with their cups under them. Count each: 2, 2, 3. ASK: 'Which holds the most?' "
                   "All say: 'The big glass holds the most.'"),
        dict(prompt="Put them in order: from the least to the most.", svg=_row(holds("bucket", 4, 0.9), holds("mug", 1, 1.0), holds("bottle", 2, 0.8), gap=60),
             a="mug (1 cupful), bottle (2 cupfuls), bucket (4 cupfuls)",
             notes="Children count the cupfuls under each container. ASK: 'Which holds the least?' Move it to the left. Then the next. "
                   "SAY: 'Mug, bottle, bucket. From the least to the most.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the one that holds more.", svg=_w(_row(F(vessel("mug", 0, 1.3)), F(vessel("bucket", 0, 1.3)), gap=60)),
             a="the bucket"),
        dict(stars=1, prompt="Count the cups. Circle the number.",
             svg=_w(side(holds("bowl", 3, vs=1.0, cs=0.9), numcards([2, 3, 4], w=60, h=72, fs=48, gap=14, write=False), gap=40)),
             a="3"),
        dict(stars=2, prompt="Circle the one that holds the most.", svg=_w(_row(holds("mug", 1, 0.8), holds("bowl", 4, 1.1), holds("tall", 2, 0.8), gap=50)),
             a="the bowl (4 cupfuls)"),
        dict(stars=3, prompt="Tall or wide? Circle the one that holds more.", svg=_w(_row(holds("tall", 2, 1.0), holds("tub", 3, 1.0), gap=80)),
             a="the wide tub (3 cupfuls; the tall glass holds 2)"),
    ],
    exit=[
        dict(wide=True, prompt="Count the cups. Circle the one that holds the most.", svg=_row(holds("glass", 2, 1.1), holds("jug", 4, 1.0), holds("bottle", 3, 0.8), gap=70),
             work="", a="The jug holds the most (4 cupfuls). The glass holds 2, the bottle 3."),
    ],
)
L["warm4"] = [
    W("How many fingers?", hand(4, s=150), "4", "How many fingers?", "Number", "fluency"),
    W("Circle the <b>lighter</b> one.", balance("feather", "teddy", heavy="right"), "the feather (its side is up)", "Circle the lighter one.", "Mass", "last week"),
    W("3 counters. 1 more. Circle how many.", stack(fiveframe(3, s=48), one("counter", 44, "#3f9b3a"), numcards([3, 4, 5], w=52, h=62, fs=42, gap=16, write=False), gap=12),
      "4", "3 counters. 1 more. Circle how many.", "Number", "last month"),
    W("What comes next? Circle it.", stack(pattern(["apple", "banana", "apple"], s=54, gap=10), pick(["apple", "banana"], s=50), gap=14),
      "the banana", "Apple, banana, apple ... What comes next?", "Pattern", "last term"),
]
L["student_intro"] = "In this lesson we will find which container holds more."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B2 Step 4), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 2 · Step 4 · Compare capacity"
L["guide_url"] = "https://drive.google.com/file/d/1hGMGs4fUMK4dy7hkbcBwnDCkG0DpAqDk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compare how much containers hold: pour one into another, or fill each with the same cup and count. “The ___ holds more.”</p>
<div class="dnm"><b>Do not miss:</b> use the same cup every time. Tall does not mean it holds more.</div>
<h4>Key model</h4><p>The same small cup fills each glass: 2, 2, 3 cupfuls.</p>
<h4>Avoid</h4><p>Standard units (milliliters, liters). Judging by height alone.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: fingers (fluency), mass (last week), 1 more (last month), patterns (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the stones that fill a jug.</li><li>Count cups.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot yet say how much a container holds, stay on Step 3: fill one container cup by cup, counting aloud.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = a bigger amount fits inside</li><li><b>less</b> = a smaller amount fits inside</li><li><b>the most</b> = more than all the others</li></ul>
<h4>Teacher words</h4><ul><li>“Which container holds the most?”</li><li>“How many cups of water can this container hold?”</li><li>“Put them in order.”</li></ul>
<h4>Routine</h4><p>Pour it, count the cupfuls, say more or less, put in order.</p>
<h4>Resources</h4><p>3 clear glasses (small, tall and thin, big), one small cup, a mug, a bottle, a bucket, a bowl, water and a tray.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show 3 glasses: “Which holds the most?” Take guesses.</li><li>Fill the small glass with the same cup: 2.</li></ol>
<h4>Watch for</h4><ul><li><b>“The tallest holds the most”:</b> “Let's count cupfuls and check.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Tall glass 2, big glass 3, which holds the most, then order 3 containers from the least to the most.</p>
<h4>Watch for</h4><ul><li><b>Different cups:</b> “Use the same cup each time. Then it is fair.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. A cup, two containers and water or rice on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: compare two containers, say more. Leave the most (★★) and tall or wide (★★★) until more and less are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>The child counts the cups under each container.</li><li>The child points: “The jug holds the most.”</li></ul>
<h4>Show call</h4><p>Show a tall thin bottle and a wide bowl. “Which holds more? How can we be sure?” Pour to check.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ holds ___ cupfuls.” “The ___ holds more.” “The ___ holds the most.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 2 Step 4 slides and adult-led ideas (pouring, nesting bowls, tall and wide containers), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: show 4 fingers; hold a feather and a teddy; add a real counter; say the pattern aloud: apple, banana, apple, banana.")
L["learn_guide"] = _gd(intro="In this lesson we will find which container holds more.",
                       point="Fill each container with the same cup and count. More cupfuls: it holds more.",
                       ell="Pre-teach 3 words: more (arms wide), less (hands close), the most (arms wide and up high).",
                       student="“The ___ holds more.” Rehearse: choral, partner, on your own.",
                       tier2="Compare 2 containers first. Pour real water over a tray.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the stones that fill the jug.", steps=["Touch each stone.", "Count: 1, 2, 3, 4.", "Circle 4."],
            tools=[{"k": "counters", "n": 4, "color": "red"}],
            point="Capacity is how much fits inside. 4 stones fill the jug, so it holds 4 stones.", say="“How many stones fill the jug? How do you know?”", ell="Frame: “The jug holds 4 stones.”",
            tier2="Drop real stones into a jug and count.",
            watch="Circling 3. Response: “Touch each stone. One number each. The last number is how many.”"),
        _gd(intro="In this problem we count the cups.", steps=["Touch each cup.", "Say one number for each.", "Say the last number: 3."],
            tools=[{"k": "counters", "n": 3, "color": "yellow"}],
            point="Count cupfuls one by one. Each cup is one cupful.", say="“How many cups? How do you know?”", ell="Frame: “There are 3 cups.”",
            tier2="Line up 3 real cups and count.",
            watch="Counting a cup twice. Response: “One number for each cup. Touch it as you count.”",
            stuck="Gate: if a child cannot count cupfuls as they pour, fill one container together, counting each cup aloud."),
    ],
    ido=[
        _gd(intro="In this problem we guess which glass holds the most.", steps=["Look at the 3 glasses.", "Point to one: “This holds the most.”", "Say: “Let's check with the same cup.”"],
            point="We cannot tell by looking. A tall glass may hold less. We fill each with the same cup and count.", say="“Which holds the most? How can we check?”", student="“I think the ___ holds the most.”",
            ell="Point and say “this one”. Frame: “I think this one, because ___.”", tier2="Hold the real glasses side by side.",
            watch="Choosing the tall glass. Response: “Tall does not mean more. Let's check with the cup.”"),
        _gd(intro="In this problem we count the cups that fill the small glass.", steps=["Fill the cup to the top.", "Pour it in: 1.", "Pour again: 2. It is full.", "Say: “The glass holds 2 cupfuls.”"],
            tools=[{"k": "counters", "n": 2, "color": "yellow"}],
            point="Count cupfuls with one cup. The same full cup each time, so we can compare.", say="“How many cups of water fill the glass? Why do we use the same cup?”", student="“The glass holds 2 cupfuls.”",
            ell="Frame: “The glass holds ___ cupfuls.”", tier2="Put a counter down for each cupful.",
            watch="Cup not full before pouring. Response: “Fill the cup to the top each time, so every cupful is the same.”"),
    ],
    wedo=[
        _gd(intro="In this problem we count the cups that fill the tall glass.", steps=["Pour cup by cup.", "Count: 1, 2.", "Say: “The tall glass holds 2 cupfuls.”"],
            tools=[{"k": "counters", "n": 2, "color": "yellow"}],
            point="Tall does not mean it holds more. The tall glass holds 2 cupfuls, the same as the small glass.", say="“The tall glass holds the same. How do you know?”", student="“The tall glass holds 2 cupfuls.”",
            ell="Frame: “It holds ___ cupfuls.”", tier2="Put the small and tall glass side by side with 2 counters each.",
            watch="Expecting more because it is tall. Response: “Count: 2 cupfuls. The small glass held 2. The same.”"),
        _gd(intro="In this problem we count the cups that fill the big glass.", steps=["Pour cup by cup.", "Count: 1, 2, 3.", "Say: “The big glass holds 3 cupfuls.”"],
            tools=[{"k": "counters", "n": 3, "color": "yellow"}],
            point="The big glass holds 3 cupfuls. 3 is more than 2, so it holds more.", say="“How many cups? Is that more than 2? How do you know?”", student="“The big glass holds 3 cupfuls.”",
            ell="Frame: “The big glass holds ___ cupfuls.”", tier2="Put a counter down for each cupful.",
            watch="Miscounting cupfuls. Response: “Put a counter down as you pour. Count the counters.”"),
        _gd(intro="In this problem we find the glass that holds the most.", steps=["Count the cups under each glass: 2, 2, 3.", "Find the most: 3.", "Say: “The big glass holds the most.”"],
            tools=[{"k": "counters", "n": 3, "color": "yellow"}],
            point="The glass with the most cupfuls holds the most: 3 is the most.", say="“Which holds the most? How do you know?”", student="“The big glass holds the most.”",
            ell="Arms wide and high: “the most”.", tier2="Line up the counters for each glass and compare.",
            watch="Choosing the tall glass. Response: “Count the cups. Which glass has 3? That one holds the most.”"),
        _gd(intro="In this problem we put the containers in order.", steps=["Count the cups under each one.", "Find the least: the mug, 1.", "Then the bottle, 2.", "Then the bucket, 4."],
            point="Order by how much each holds: 1, 2, then 4 cupfuls. Fewer cupfuls means it holds less.", say="“From the least to the most. How do you know which is first?”", student="“The mug holds the least. The bucket holds the most.”",
            ell="Frame: “The ___ holds the least.”", tier2="Order 2 containers first, then add the third.",
            watch="Ordering by height. Response: “Order by the cups, not by how tall. Count the cupfuls.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the one that holds more.", steps=["Look at the mug and the bucket.", "Think: which holds more?", "Circle the bucket."],
            point="The bucket holds more: a mug of water fits in it many times.", ell="Frame: “The bucket holds more.”", tier2="Pour a real mug of water into a bucket.",
            tell="“Which holds more?”",
            watch="Circling the mug. Response: “Pour the mug into the bucket. Is it full? So which holds more?”"),
        _gd(intro="In this problem we count the cups that fill the bowl.", steps=["Touch each cup.", "Count: 1, 2, 3.", "Circle 3."],
            tools=[{"k": "counters", "n": 3, "color": "yellow"}],
            point="Count cupfuls: 3 cups fill the bowl, so it holds 3 cupfuls.", ell="Frame: “The bowl holds 3 cupfuls.”", tier2="Put a counter on each cup.",
            tell="“Count the cups under the bowl.”",
            watch="Circling 2 or 4. Response: “One number for each cup. Touch each one.”"),
        _gd(intro="In this problem we find the one that holds the most.", steps=["Count the cups under each one: 1, 4, 2.", "Find the most: 4.", "Circle the bowl."],
            tools=[{"k": "counters", "n": 4, "color": "yellow"}],
            point="★★ The most cupfuls means it holds the most: the bowl holds 4.", ell="Frame: “The bowl holds the most.”", tier2="Count each column of cups with a finger.",
            tell="“Count the cups. Find the most.”",
            watch="Circling the tall glass. Response: “Count its cups: 2. The bowl has 4. Which is the most?”"),
        _gd(intro="In this problem we compare a tall glass and a wide tub.", steps=["Count the cups: tall 2, wide 3.", "3 is more.", "Circle the wide tub."],
            tools=[{"k": "counters", "n": 3, "color": "yellow"}],
            point="★★★ Tall does not mean more. The wide tub holds 3 cupfuls; the tall glass holds 2.", ell="Frame: “The wide tub holds more.”", tier2="Pour real water from a tall glass into a wide tub.",
            tell="“Count the cups, not how tall.”",
            watch="Circling the tall glass. Response: “Count the cups. 2 or 3? Which is more?”", reveals="Compares by cupfuls, not by height. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we count the cups and find the most.", steps=["Count the cups under each one: 2, 4, 3.", "Find the most: 4.", "Point to the jug.", "Say: “The jug holds the most.”"],
            tools=[{"k": "counters", "n": 4, "color": "yellow"}],
            point="Compare 3 containers by counting cupfuls; the most cupfuls holds the most.", reveals="Counts each column and says “The jug holds the most.” Note who chooses by height.",
            ell="Frame: “The ___ holds the most.”", tier2="Allow pointing instead of saying.",
            watch="Choosing the bottle (tallest). Note it; do not correct during the exit ticket."),
    ],
)
