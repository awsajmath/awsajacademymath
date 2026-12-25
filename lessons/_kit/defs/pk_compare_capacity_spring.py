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
        # picture fixes (4 Dec): only the cups that fill each glass are drawn (4 cups beside every glass read as 4)
        dict(prompt="How many cups of water fill the small glass?", svg=side(cups(2, s=1.1, gap=14), vessel("glass", 0, 1.3), gap=60),
             a="2 cupfuls. “The glass holds 2 cupfuls.”",
             notes="DO: Pour cup by cup into the small glass. Count together: 1, 2. SAY: 'It is full.' All say: 'The glass holds 2 cupfuls.'"),
    ],
    wedo=[
        dict(prompt="How many cups fill the tall glass?", svg=side(cups(2, s=1.1, gap=14), vessel("tall", 0, 1.0), gap=60),
             a="2 cupfuls. The tall glass holds the same as the small glass.",
             notes="A child pours cup by cup. The class counts: 1, 2. ASK: 'Is it full?' SAY: 'The tall glass holds 2 cupfuls. Tall does not mean more.'"),
        dict(prompt="How many cups fill the big glass?", svg=side(cups(3, s=1.1, gap=14), vessel("glass", 0, 1.7), gap=60),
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
             work="", a="The pitcher holds the most (4 cupfuls). The glass holds 2, the bottle 3."),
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
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the stones that fill a pitcher.</li><li>Count cups.</li></ul>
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
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>The child counts the cups under each container.</li><li>The child points: “The pitcher holds the most.”</li></ul>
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
        _gd(intro="In this problem we count the stones that fill the pitcher.", steps=["Touch each stone.", "Count: 1, 2, 3, 4.", "Circle 4."],
            tools=[{"k": "counters", "n": 4, "color": "red"}],
            point="Capacity is how much fits inside. 4 stones fill the pitcher, so it holds 4 stones.", say="“How many stones fill the pitcher? How do you know?”", ell="Frame: “The pitcher holds 4 stones.”",
            tier2="Drop real stones into a pitcher and count.",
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
        _gd(intro="In this problem we count the cups and find the most.", steps=["Count the cups under each one: 2, 4, 3.", "Find the most: 4.", "Point to the pitcher.", "Say: “The pitcher holds the most.”"],
            tools=[{"k": "counters", "n": 4, "color": "yellow"}],
            point="Compare 3 containers by counting cupfuls; the most cupfuls holds the most.", reveals="Counts each column and says “The pitcher holds the most.” Note who chooses by height.",
            ell="Frame: “The ___ holds the most.”", tier2="Allow pointing instead of saying.",
            watch="Choosing the bottle (tallest). Note it; do not correct during the exit ticket."),
    ],
)


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(tools, support), ...]}; adds tools at the top (if the note has none) and the support card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}
TW = lambda *its: {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True,
                   "items": [{"name": n, "len": v, "color": c} for (n, v), c in zip(its, ["red", "blue", "green"])]}
POUR = "Pour 1 full cup at a time. Fill the cup to the top each time."
_add26(L, {
    "prereq": [
        (None, _S(["Drop 4 real stones into a pitcher, one at a time.", "Count each stone: 1, 2, 3, 4.", "Point to the card 4."],
                  ["Draw a dot for each stone.", "Count the dots: 4."], "“4 stones fill the pitcher. The pitcher holds 4 stones.”", [CT(4), {"k": "dotcards", "n": 4}])),
        (None, _S(["Line up 3 real cups.", "Touch each cup and count: 1, 2, 3."], ["Draw a dot under each cup.", "Count the dots: 3."],
                  "“One number for each cup. The last number is how many: 3.”", [CT(3), {"k": "objects", "kind": "cup", "n": 3}])),
    ],
    "ido": [
        ([TW(("small glass", 2), ("tall glass", 2), ("big glass", 3))],
         _S(["Stand the 3 glasses on a tray.", POUR, "Count the cupfuls in each: 2, 2, 3."],
            ["Build a cube tower for each glass: 1 cube for each cupful.", "The tallest tower holds the most: the big glass."],
            "“We cannot tell by looking. We check with the same cup.”", [TW(("small glass", 2), ("tall glass", 2), ("big glass", 3))])),
        (None, _S(["Fill the cup to the top. Pour it into the small glass: 1.", "Pour again: 2. It is full."],
                  ["Put a counter down for each cupful.", "Count the counters: 2."], "“The small glass holds 2 cupfuls.”", [CT(2), TW(("small glass", 2))])),
    ],
    "wedo": [
        (None, _S(["Pour cup by cup into the tall glass.", "Count: 1, 2. It is full."], ["Build a tower of 2 cubes for the small glass and 2 for the tall glass.", "The towers are the same."],
                  "“Tall does not mean more. Both hold 2 cupfuls.”", [CT(2), TW(("small glass", 2), ("tall glass", 2))])),
        (None, _S(["Pour cup by cup into the big glass.", "Count: 1, 2, 3. It is full."], ["Build a tower of 3 cubes next to the tower of 2.", "3 is taller: it holds more."],
                  "“3 cupfuls is more than 2 cupfuls.”", [CT(3), TW(("small glass", 2), ("big glass", 3))])),
        (None, _S(["Put 2, 2 and 3 counters under the 3 glasses.", "Find the most counters: 3."], ["Build cube towers of 2, 2 and 3.", "Point to the tallest tower: the big glass."],
                  "“The most cupfuls holds the most: the big glass.”", [TW(("small glass", 2), ("tall glass", 2), ("big glass", 3))])),
        ([TW(("mug", 1), ("bottle", 2), ("bucket", 4))],
         _S(["Fill each one cup by cup: mug 1, bottle 2, bucket 4.", "Put the mug first, then the bottle, then the bucket."],
            ["Build cube towers of 1, 2 and 4.", "Line them up from the shortest to the tallest."],
            "“Fewer cupfuls: it holds less. Mug, bottle, bucket.”", [TW(("mug", 1), ("bottle", 2), ("bucket", 4))])),
    ],
    "youdo": [
        ([{"k": "jug", "scale": False, "jugs": [0.2, 1]}],
         _S(["Fill a real mug with water.", "Pour it into a bucket.", "The bucket is not full: it holds more."],
            ["Draw a big bucket and a small mug.", "Draw the mug inside the bucket: it fits."],
            "“The mug fits inside the bucket many times. The bucket holds more.”", [{"k": "jug", "scale": False, "jugs": [0.2, 1]}])),
        (None, _S(["Put a counter on each cup.", "Count the counters: 1, 2, 3.", "Point to the card 3."], ["Draw a dot for each cup.", "Count the dots: 3."],
                  "“3 cups fill the bowl. The bowl holds 3 cupfuls.”", [CT(3), TW(("bowl", 3))])),
        (None, _S(["Put 1, 4 and 2 counters in 3 rows.", "Find the longest row: 4."], ["Build cube towers of 1, 4 and 2.", "Point to the tallest: the bowl."],
                  "“4 cupfuls is the most. The bowl holds the most.”", [TW(("mug", 1), ("bowl", 4), ("tall glass", 2))])),
        (None, _S(["Fill a tall glass and pour it into a wide tub.", "The tub is not full: it holds more.", "Count: tall 2, wide 3."],
                  ["Build a tower of 2 cubes for the tall glass and 3 for the wide tub.", "3 is taller: the tub holds more."],
                  "“Count the cups, not how tall it looks.”", [TW(("tall glass", 2), ("wide tub", 3))])),
    ],
    "exit": [
        (None, _S(["Put 2, 4 and 3 counters under the glass, pitcher and bottle.", "Find the most: 4."], ["Build cube towers of 2, 4 and 3.", "Point to the tallest tower: the pitcher."],
                  "“The pitcher has the most cupfuls: 4.”", [TW(("glass", 2), ("jug", 4), ("bottle", 3))])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each finger.", "The last number is how many: 4."],
          point="One number for each finger. The last number we say is how many.", ell="Frame: “There are 4 fingers.”", tier2="Show 4 fingers and count them together.",
          watch="Counting the thumb twice. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 4, "hide": True}],
          support=_S(["Hold up 4 fingers.", "Touch each one and count: 1, 2, 3, 4."], ["Draw 4 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 4.”", [{"k": "fingers", "n": 4}, {"k": "dotcards", "n": 4}])),
    _gd26(intro="In this box we find the lighter one.", steps=["Look at the balance.", "Find the side that is up.", "Circle the feather."],
          point="The lighter one does not push its side down, so its side goes up.", ell="Frame: “The feather is lighter.” Lift a hand up for “lighter”.",
          tier2="Hold a feather in one hand and a teddy in the other.", watch="Circling the side that is down. Response: “Light goes up.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}],
          support=_S(["Put a feather and a teddy on a balance.", "Watch which side goes up: the feather."], ["Point to the high side of the balance.", "Circle what is on it."],
                     "“The lighter side goes up.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}])),
    _gd26(intro="In this box we find 1 more than 3.", steps=["Count the counters: 3.", "Add 1 more.", "Count: 4. Circle 4."],
          point="1 more is the next number: after 3 comes 4.", ell="Frame: “1 more than 3 is 4.”", tier2="Put 3 real counters on a five frame and add 1.",
          watch="Circling 3. Response: “Add the new counter. Count again.”", tools=[{"k": "tenframe", "count": 3, "frames": 1}],
          support=_S(["Put 3 counters on a five frame.", "Put 1 more. Count: 4."], ["Point to 3 on the track.", "Step 1 box along: 4."],
                     "“1 more than 3 is 4.”", [{"k": "tenframe", "count": 3, "frames": 1}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 3, "hide": [4]}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say the pattern: apple, banana, apple.", "Say what comes next: banana.", "Circle the banana."],
          point="An AB pattern repeats: apple, banana, apple, banana.", ell="Say it like a song and clap each item.", tier2="Lay out a real apple, banana, apple.",
          watch="Circling the apple. Response: “Say it again: apple, banana, apple ...”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 1, "blanks": 2, "items": "objects"}],
          support=_S(["Lay out red, yellow, red cubes.", "Say the colors. Put the next cube: yellow."], ["Draw the pattern.", "Ring apple, banana: it repeats."],
                     "“Apple, banana, apple, banana. It repeats.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "colors"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SC = lambda names, holds: b.POUR(names, mode="scoops", holds=holds, scoop="cup", ask="more")
_U = lambda *it: b.UM(*it, mode="height", unit="cubes", units=True)
_G3 = (("small glass", 2, "red"), ("tall glass", 2, "blue"), ("big glass", 3, "green"))
set_best(L, {
    "warm": [
        [b.FG(4, hide=True), b.DC(4, "dice"), b.FD(4, "fingers")],
        [b.BAL(["leaf"], ["teddy"]), b.BAL(["leaf"], ["cube"])],
        [b.FV(3), b.NT(1, 5, marker=3, hide=[4]), b.FG(3)],
        [b.PAT("AB", repeats=1, blanks=2, items="objects"), b.PAT("AB", repeats=2, blanks=1, items="colors")],
    ],
    "prereq": [
        [b.CM(4, "counter", "line"), b.CN(4, color="yellow"), b.NC(3, 5)],
        [b.CM(3, "cup", "line"), b.OB("cup", 3), b.CN(3, color="yellow")],
    ],
    "ido": [
        [_SC(["small glass", "tall glass", "big glass"], [2, 2, 3]), _U(*_G3), b.CT(2, 3)],
        [_SC(["small glass"], [2]), b.CN(2, color="yellow"), _U(("small glass", 2, "red"))],
    ],
    "wedo": [
        [_SC(["small glass", "tall glass"], [2, 2]), _U(("small glass", 2, "red"), ("tall glass", 2, "blue")), b.CT(2, 2)],
        [_SC(["small glass", "big glass"], [2, 3]), _U(("small glass", 2, "red"), ("big glass", 3, "blue")), b.CT(2, 3)],
        [_U(*_G3), _SC(["small glass", "tall glass", "big glass"], [2, 2, 3]), b.ML(2, 3, mode="towers")],
        [_U(("mug", 1, "red"), ("bottle", 2, "blue"), ("bucket", 4, "green")), _SC(["mug", "bottle", "bucket"], [1, 2, 4])],
    ],
    "youdo": [
        [b.POUR(["cup", "bucket"], [1, 0], ask="more"), b.JUG(0.2, 1)],
        [b.CM(3, "cup", "line"), b.CN(3, color="yellow"), b.NC(1, 5)],
        [_U(("mug", 1, "red"), ("bowl", 4, "blue"), ("tall glass", 2, "green")), _SC(["mug", "bowl", "tall glass"], [1, 4, 2])],
        [_SC(["tall", "wide"], [2, 3]), _U(("tall glass", 2, "red"), ("wide tub", 3, "blue")), b.JUG(1, 0.7)],
    ],
    "exit": [
        [_U(("glass", 2, "red"), ("jug", 4, "blue"), ("bottle", 3, "green")), _SC(["glass", "jug", "bottle"], [2, 4, 3]), b.CT(2, 4)],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(4), b.DC(4, "dice")), (b.BAL(["leaf"], ["teddy"]), b.BAL(["leaf"], ["teddy"])), (b.FV(3), b.NT(1, 5, marker=3, hide=[4])),
             (b.PAT("AB", repeats=2, blanks=1, items="colors"), b.PAT("AB", repeats=1, blanks=2, items="objects"))],
    "prereq": [(b.CN(4, color="yellow"), b.DC(4, "line")), (b.CM(3, "cup", "line"), b.OB("cup", 3))],
    "ido": [(_SC(["small glass", "tall glass", "big glass"], [2, 2, 3]), _U(*_G3)), (_SC(["small glass"], [2]), _U(("small glass", 2, "red")))],
    "wedo": [(_SC(["tall glass"], [2]), _U(("small glass", 2, "red"), ("tall glass", 2, "blue"))), (_SC(["big glass"], [3]), _U(("small glass", 2, "red"), ("big glass", 3, "blue"))),
             (b.CN(7, rows=3, color="yellow"), _U(*_G3)), (_SC(["mug", "bottle", "bucket"], [1, 2, 4]), _U(("mug", 1, "red"), ("bottle", 2, "blue"), ("bucket", 4, "green")))],
    "youdo": [(b.POUR(["mug", "bucket"], [1, 0], ask="more"), b.JUG(0.2, 1)), (b.CN(3, color="yellow"), b.DC(3, "line")),
              (b.CN(7, rows=4, color="yellow"), _U(("mug", 1, "red"), ("bowl", 4, "blue"), ("tall glass", 2, "green"))),
              (b.POUR(["tall", "wide"], [1, 0], ask="more"), _U(("tall glass", 2, "red"), ("wide tub", 3, "blue")))],
    "exit": [(b.CN(9, rows=4, color="yellow"), _U(("glass", 2, "red"), ("jug", 4, "blue"), ("bottle", 3, "green")))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 4, 'hide': True}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the feather (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['teddy']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'tenframe', 'count': 3, 'five': True}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['apple', 'banana'], answer='banana', correct_when='Points to or taps banana: the banana', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 2, 'repeats': 1}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many stones.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'countmat', 'n': 4, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 3, 'kind': 'cup', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the container that holds the most.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big glass on the right. Check: fill each with the same cup and count.', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'small glass', 'len': 2, 'color': 'red'}, {'name': 'tall glass', 'len': 2, 'color': 'blue'}, {'name': 'big glass', 'len': 3, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 cupfuls. “The glass holds 2 cupfuls.”', tool={'k': 'counters', 'n': 2, 'color': 'yellow'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cups on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 cupfuls. The tall glass holds the same as the small glass.', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'small glass', 'len': 2, 'color': 'red'}, {'name': 'tall glass', 'len': 2, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 cupfuls. “The big glass holds 3 cupfuls.”', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'small glass', 'len': 2, 'color': 'red'}, {'name': 'big glass', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the one that holds the most.', correct_when='Points to the big glass: 3 cupfuls is the most', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'small glass', 'len': 2, 'color': 'red'}, {'name': 'tall glass', 'len': 2, 'color': 'blue'}, {'name': 'big glass', 'len': 3, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='build', prompt='Put them in order: from the least to the most.', correct_when='Builds it: mug (1 cupful), bottle (2 cupfuls), bucket (4 cupfuls)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'mug', 'len': 1, 'color': 'red'}, {'name': 'bottle', 'len': 2, 'color': 'blue'}, {'name': 'bucket', 'len': 4, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the one that holds more.', correct_when='Points to the bucket', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 1]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cups.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'countmat', 'n': 3, 'kind': 'cup', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the one that holds the most.', correct_when='Points to the bowl (4 cupfuls)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'mug', 'len': 1, 'color': 'red'}, {'name': 'bowl', 'len': 4, 'color': 'blue'}, {'name': 'tall glass', 'len': 2, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='word', prompt='Show the tall card or the wide card.', choices=['tall', 'wide'], answer='wide', correct_when='Shows wide: the wide tub (3 cupfuls; the tall glass holds 2)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'tall glass', 'len': 2, 'color': 'red'}, {'name': 'wide tub', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the one that holds the most.', correct_when='Points to The pitcher holds the most (4 cupfuls). The glass holds 2, the bottle 3.', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'glass', 'len': 2, 'color': 'red'}, {'name': 'jug', 'len': 4, 'color': 'blue'}, {'name': 'bottle', 'len': 3, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
    ],
})
