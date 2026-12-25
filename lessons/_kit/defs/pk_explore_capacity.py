"""PK4 · Explore capacity (Block 8).
Sources: WRM Reception Spring Block 2 (Mass and capacity) Step 3: the teaching slides (how many pebbles, pine cones,
bricks fill the same pitcher: 3, 5, 3; "The pitcher has the same capacity as ___ pebbles."; your turn: fill a container with
loose parts), the step page (notes and guidance, adult-led ideas: water, sand, spoons and ladles, cubes leave gaps)
and its Guide D teaching guide. All pictures are redrawn; pebbles are called stones for our students."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, frame, numcards, balance, dice
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, pick, rings, attach, jug, vessel, plate_of, shape, unit, arrow



def _stones(n, s=60, gap=18):
    return svg._svg(8 + n * (s + gap) - gap, s * 0.8 + 8, "".join(unit("stone", 4 + s / 2 + i * (s + gap), 4 + s * 0.4, s) for i in range(n)))


L = dict(
    id="PK_Explore_capacity", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "numbertrack"],
    grade="PK4",
    title="Explore capacity",
    ican="I can fill a container and count what fits.",
    ccss="K.MD.A.1",
    wrm="WRM Reception · Spring Block 2 · Step 3",
    warm_domains=["Number", "Shapes"],
    warm=[],
    prereq=[
        dict(q=f'Circle the full glass.{V(side(F(vessel("glass", 0, s=1.5)), F(vessel("glass", 1, s=1.5)), gap=60))}', a="the glass on the right (water to the top)", slide="Circle the full glass."),
        dict(q=f'Count the stones. How many?{V(_stones(4, s=70))}', a="4", slide="Count the stones. How many?"),
    ],
    intro=dict(
        vocab=[("full", "right to the top"), ("capacity", "how much a container holds"), ("more", "a bigger amount")],
        svg=side(jug(4, "stone", per=1, us=80), arrow(), jug(water=1), gap=24),
        rule="Fill it to the top. Count what fits. That is how much it holds.",
        stem="The pitcher holds ___ stones.",
    ),
    ido=[
        dict(prompt="How many stones fill the pitcher?", svg=jug(3, "stone", per=1, us=110, w=190, h=230), a="3. “The pitcher holds 3 stones.”",
             notes="SAY: 'Look at the pitcher.' DO: Drop real stones into a clear pitcher, one at a time. Count together: 1, 2, 3. "
                   "SAY: 'Is it full? Yes, to the top.' All say: 'The pitcher holds 3 stones.'"),
        dict(prompt="How many pine cones fill the pitcher?", svg=jug(5, "pinecone", per=2, us=70, w=190, h=230), a="5. “The pitcher holds 5 pine cones.”",
             notes="Tip out the stones. SAY: 'Same pitcher. Now pine cones.' Drop them in and count: 1, 2, 3, 4, 5. "
                   "SAY: 'It is full.' All say: 'The pitcher holds 5 pine cones.' ASK: 'Same pitcher. Why a different number?' (smaller things, more fit)"),
    ],
    wedo=[
        dict(prompt="How many bricks fill the pitcher?", svg=jug(3, "brick", per=1, us=120, w=190, h=230), a="3. “The pitcher holds 3 bricks.”",
             notes="Tip out the pine cones. A child drops in toy bricks; the class counts. ASK: 'Is it full?' "
                   "All say: 'The pitcher holds 3 bricks.' Line up the 3 pitchers' counts: 3 stones, 5 pine cones, 3 bricks."),
        dict(prompt="Is the pitcher full?", svg=jug(2, "stone", per=1, us=110, w=190, h=230), a="No. There is room at the top. Put in more stones until it is full.",
             notes="Show the pitcher with 2 stones. ASK: 'Is it full?' Children point to the gap at the top. SAY: 'No. Fill it to the top.' "
                   "A child adds stones. Count again. SAY: 'Now it is full.'"),
        dict(prompt="Which holds more: the cup or the bucket?", svg=side(F(vessel("mug", 0)), F(vessel("bucket", 0)), gap=60),
             a="the bucket. The cup of water fits in the bucket and it is not full.",
             notes="ASK: 'Which holds more?' Children point. DO: Fill the cup with water. Pour it into the bucket. "
                   "SAY: 'The bucket is not full. The bucket holds more.' All say: 'The bucket holds more.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Color the water. Fill the glass to the top.", svg=_w(F(vessel("glass", 0, s=1.6))),
             a="the glass colored blue right to the top"),
        dict(stars=1, prompt="Count the shells in the pitcher. Circle the number.",
             svg=_w(stack(jug(4, "shell", per=2, us=80, w=210, h=240), numcards([3, 4, 5], w=64, h=76, fs=50, gap=18, write=False), gap=30)),
             a="4"),
        dict(stars=2, prompt="Draw stones. Fill the pitcher to the top.", svg=_w(jug(1, "stone", per=1, us=110, w=190, h=250)),
             a="stones drawn up to the top of the pitcher (about 2 more)"),
        dict(stars=3, prompt="Which pitcher holds more? Circle it.",
             svg=_w(stack(F(jug(2, "stone", per=1, us=70, w=110, h=140)), F(jug(6, "stone", per=2, us=70, w=180, h=230)), gap=30)),
             a="the big pitcher (it holds 6 stones; the small pitcher holds 2)"),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="1. Fill a real cup with stones. Count. 2. Circle the one that holds more.", svg=side(F(vessel("mug", 0, s=1.4)), F(vessel("bowl", 0, s=1.3)), gap=90),
             work="", a="The cup holds about 3 or 4 stones (counts to the top). The bowl holds more."),
    ],
)
L["warm4"] = [
    W("Count the dots.", die(5, s=130), "5", "Count the dots.", "Number", "fluency"),
    W("Circle the plate with 0 cookies.", side(F(plate_of(2, s=170, ps=46)), F(plate_of(0, s=170)), gap=40),
      "the plate on the right (no cookies)", "Circle the plate with 0 cookies.", "Number", "last month"),
    W("Circle the <b>heavier</b> one.", balance("bun", "brick", heavy="right"), "the brick (its side is down)", "Circle the heavier one.", "Mass", "last week"),
    W("Circle the shape with 4 sides.", side(F(shape("triangle", 80)), F(shape("circle", 80)), F(shape("square", 76)), gap=26),
      "the square (on the right)", "Circle the shape with 4 sides.", "Shape", "last term"),
]
L["student_intro"] = "In this lesson we will fill a pitcher and count how many things fit."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B2 Step 3), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 2 · Step 3 · Explore capacity"
L["guide_url"] = "https://drive.google.com/file/d/178n4KIIhdFpYDYREFkrU0F_RXkLxQZM6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A container holds a certain amount. We fill it to the top and count what fits: “The pitcher holds ___ stones.”</p>
<div class="dnm"><b>Do not miss:</b> fill right to the top before you count.</div>
<h4>Key model</h4><p>One clear pitcher filled with stones, then pine cones, then bricks: 3, 5, 3.</p>
<h4>Avoid</h4><p>Standard units (milliliters, liters) and written numbers. Keep it hands-on and spoken.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting dots (fluency), zero (last month), mass (last week), shapes with 4 sides (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the full glass.</li><li>Touch and count 4 stones.</li></ul>
<div class="dnm"><b>Gate:</b> if full and empty are not secure, pause. Pour water to the top and tip it out, saying “full ... empty”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>full</b> = right to the top</li><li><b>capacity</b> = how much a container holds</li><li><b>more</b> = a bigger amount</li></ul>
<h4>Teacher words</h4><ul><li>“How many stones fill the pitcher?”</li><li>“Is it full? Fill it right to the top.”</li><li>“Which holds more?”</li></ul>
<h4>Routine</h4><p>Fill it, count it, say it, compare it.</p>
<h4>Resources</h4><p>A clear pitcher, stones, pine cones, toy bricks, a cup, a bucket, a big bowl, water or rice, a tray.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fill the pitcher with stones: 3.</li><li>Tip out. Fill the same pitcher with pine cones: 5.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Stops before it is full:</b> “Is there room for more? Fill it to the top, then count.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Bricks in the same pitcher (3), a pitcher that is not full yet, then cup or bucket: pour to check.</p>
<h4>Watch for</h4><ul><li><b>Big things means a big number:</b> “Big bricks: only 3 fit. Small pine cones: 5 fit.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real stones and a cup on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: fill to the top, count. Leave the ★★★ compare until filling and counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>The child fills a cup with stones and says: “The cup holds ___ stones.”</li><li>The child points to the one that holds more: the bowl.</li></ul>
<h4>Show call</h4><p>Hold up an egg cup and a big pitcher. “Which holds more? How could we check?” Fill both with the same stones and count.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The pitcher holds ___ stones.” “It is full.” “The ___ holds more.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 2 Step 3 slides and adult-led ideas (water, sand, spoons and ladles, cubes and sand), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; show a real empty plate; hold a real bun and a brick; run a finger around each shape and count the sides.")
L["learn_guide"] = _gd(intro="In this lesson we will fill a pitcher and count how many things fit.",
                       point="Capacity is how much a container holds. Fill to the top and count.",
                       ell="Pre-teach 3 words: full (hand flat at the top of the pitcher), capacity (hands around the pitcher: “how much it holds”), more (arms wide).",
                       student="“The pitcher holds ___ stones.” Rehearse: choral, partner, on your own.",
                       tier2="Real pitcher and stones on the carpet. Leave the full pitcher where all can see it.")
attach(L,
    prereq=[
        _gd(intro="In this problem we find the full glass.", steps=["Look at the water.", "Find the water at the top.", "Circle the full glass."],
            point="Full means right to the top: no more can go in.", say="“Which glass is full? How do you know?”", ell="Frame: “This glass is full.”",
            tier2="Fill a real cup to the top and tip it out: full, empty.",
            watch="Circling the empty glass. Response: “Is there water? Full means water to the top.”"),
        _gd(intro="In this problem we count the stones. How many?", steps=["Touch each stone once.", "Say one number for each.", "Say the last number: 4."],
            tools=[{"k": "counters", "n": 4, "color": "red"}],
            point="Count 4 objects, one touch each. The last number is how many.", say="“How many stones? How do you know?”", ell="Frame: “There are 4 stones.”",
            tier2="Move each real stone into a cup as you count.",
            watch="Touching a stone twice. Response: “One number for each stone. Move it as you count.”",
            stuck="Gate: if counting to 4 is not secure, count stones into a cup together before the lesson."),
    ],
    ido=[
        _gd(intro="In this problem we fill the pitcher with stones and count.", steps=["Drop in one stone at a time.", "Count each stone: 1, 2, 3.", "Check: is it full?", "Say: “The pitcher holds 3 stones.”"],
            tools=[{"k": "counters", "n": 3, "color": "red"}],
            point="Capacity is how much fits. Fill to the top, then count the stones: the pitcher holds 3.", say="“Is it full? Why must we fill it right to the top?”", student="“The pitcher holds 3 stones.”",
            ell="Point to the top of the pitcher: “full”.", tier2="Each child drops in one real stone.",
            watch="Counting before the pitcher is full. Response: “Is there room for more? Then we do not know yet how many fit.”"),
        _gd(intro="In this problem we fill the same pitcher with pine cones.", steps=["Tip out the stones.", "Drop in pine cones and count.", "Stop when it is full: 5.", "Say: “The pitcher holds 5 pine cones.”"],
            tools=[{"k": "counters", "n": 5, "color": "yellow"}],
            point="The same pitcher holds a different number of different things. Pine cones are smaller, so more fit.", say="“Why 5 now? Did the pitcher change?”", student="“The pitcher holds 5 pine cones.”",
            ell="Show 3 fingers (stones), then 5 fingers (pine cones).", tier2="Put the 3 stones and 5 pine cones side by side.",
            watch="Saying the pitcher got bigger. Response: “Same pitcher. The pine cones are smaller, so more fit.”"),
    ],
    wedo=[
        _gd(intro="In this problem we fill the same pitcher with bricks.", steps=["Drop in bricks and count.", "Stop when it is full: 3.", "Say: “The pitcher holds 3 bricks.”"],
            tools=[{"k": "counters", "n": 3, "color": "red"}],
            point="Big things take more space, so only a few fit: 3 bricks.", say="“How many bricks fill the pitcher? Why so few?”", student="“The pitcher holds 3 bricks.”",
            ell="Frame: “The pitcher holds ___ bricks.”", tier2="A child drops each brick in; all count.",
            watch="Thinking big bricks give a big number. Response: “Big bricks take a lot of space: only 3 fit.”"),
        _gd(intro="In this problem we look at the top of the pitcher. Is it full?", steps=["Point to the top of the pitcher.", "See the gap.", "Say: “No, it is not full.”", "Put in more stones."],
            point="Full means no room at the top. If a stone can still fit, it is not full.", say="“Is there room for more? So is it full?”", student="“It is not full.”",
            ell="Forced choice: “Full or not full?”", tier2="Run a finger from the stones up to the top.",
            watch="Saying full when there is a gap. Response: “Can a stone fit here? Then it is not full.”"),
        _gd(intro="In this problem we pour to find which holds more.", steps=["Fill the cup with water.", "Pour it into the bucket.", "The bucket is not full.", "Say: “The bucket holds more.”"],
            point="Pour to compare: the cup of water goes into the bucket and the bucket is not full, so the bucket holds more.", say="“Which holds more? How can we check? What did we find?”", student="“The bucket holds more.”",
            ell="Arms wide for more, hands close for less.", tier2="Pour real water over a tray.",
            watch="Guessing without pouring. Response: “Let's pour and check. Is the bucket full?”"),
    ],
    youdo=[
        _gd(intro="In this problem we color the water to the top.", steps=["Find the top of the glass.", "Color from the bottom.", "Stop at the top."],
            point="Full means right to the top: color all the way up.", ell="Frame: “The glass is full.”", tier2="Show a real full glass first.",
            tell="“Color right to the top.”",
            watch="Coloring half the glass. Response: “Is it full? Can more go in? Keep going to the top.”"),
        _gd(intro="In this problem we count the shells in the pitcher.", steps=["Touch each shell.", "Count: 1, 2, 3, 4.", "Circle 4."],
            tools=[{"k": "counters", "n": 4, "color": "yellow"}],
            point="The pitcher holds 4 shells: count the things that fill it, one each.", ell="Frame: “The pitcher holds 4 shells.”", tier2="Put a counter on each shell.",
            tell="“Touch each shell once.”",
            watch="Circling 5. Response: “Count again. One number for each shell.”"),
        _gd(intro="In this problem we draw stones to fill the pitcher.", steps=["Find the gap at the top.", "Draw one stone at a time.", "Stop when it is full."],
            point="★★ Fill to the top: add stones until no more fit.", ell="Frame: “Now it is full.”", tier2="Put real stones in a real pitcher first.",
            tell="“Draw stones up to the top.”",
            watch="Drawing stones outside the pitcher. Response: “Capacity is what fits inside. Inside the pitcher, up to the top.”"),
        _gd(intro="In this problem we find the pitcher that holds more.", steps=["Count the stones in each pitcher.", "Small pitcher: 2. Big pitcher: 6.", "Circle the pitcher that holds more."],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="★★★ More stones fit in the big pitcher, so it holds more.", ell="Frame: “The big pitcher holds more.”", tier2="Count each pitcher with a finger on each stone.",
            tell="“Count the stones in each pitcher.”",
            watch="Circling the small pitcher. Response: “Count each pitcher. Which pitcher has more stones in it?”", reveals="Links holding more to counting more. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we fill a cup with stones and count.", steps=["Fill the cup to the top.", "Count the stones.", "Say: “The cup holds ___ stones.”", "Point to the one that holds more."],
            tools=[{"k": "counters", "n": 4, "color": "red"}],
            point="Fill fully, count the stones, compare: more stones means it holds more.", reveals="Fills to the top and counts; says the bowl holds more. Note who stops before full.",
            ell="Frame: “The cup holds ___ stones.”", tier2="Allow pointing instead of saying.",
            watch="Stopping before the cup is full. Note it; do not correct during the exit ticket."),
    ],
)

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


_J = lambda *lv: {"k": "jug", "scale": False, "jugs": list(lv)}
_sup26(L, {
    "prereq": [
        ([_J(0, 1)], _S(["Pour water into a cup up to the top: full.", "Tip it out: empty."], ["Point to the top of each glass.", "Is the water at the top? Circle that glass."],
                        "“The water is right at the top, so it is full.”", [_J(1, 0)])),
        _S(["Put 4 stones in a line.", "Move each one as you count: 1, 2, 3, 4."], ["Draw 4 stones.", "Check off each stone as you count."],
           "“The last number tells how many: 4.”", [{"k": "counters", "n": 4, "color": "red"}, {"k": "numcards", "from": 1, "to": 5}]),
    ],
    "ido": [
        _S(["Drop 3 stones into a clear pitcher, one at a time.", "Count each one.", "Look: no room at the top. It holds 3."], ["Draw the pitcher.", "Draw 1 stone at a time and count: 1, 2, 3."],
           "“It is full, so the pitcher holds 3 stones.”", [{"k": "counters", "n": 3, "color": "red"}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 3}]),
        _S(["Tip out the stones.", "Drop pine cones into the same pitcher and count: 1 to 5.", "Stop when it is full."], ["Put the 2 pitchers side by side: 3 stones, 5 pine cones.", "Point: small things, more fit."],
           "“Pine cones are smaller, so more fit: 5.”", [{"k": "counters", "n": 5, "color": "yellow"}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 5}]),
    ],
    "wedo": [
        _S(["Drop toy bricks into the same pitcher and count: 1, 2, 3.", "Stop when it is full."], ["Draw 3 bricks in the pitcher.", "Line up the counts: 3 stones, 5 pine cones, 3 bricks."],
           "“Big bricks: only 3 fit.”", [{"k": "counters", "n": 3, "color": "red"}]),
        ([{"k": "counters", "n": 2, "color": "red"}, _J(0.5, 1)],
         _S(["Put 2 stones in the pitcher.", "Look at the gap at the top.", "Add stones until there is no gap. Count again."], ["Point to the gap at the top of the pitcher.", "Draw stones in the gap."],
            "“There is room at the top, so it is not full yet.”", [{"k": "counters", "n": 2, "color": "red"}, _J(0.5, 1)])),
        ([_J(0.3, 1)],
         _S(["Fill a cup with water.", "Pour it into an empty bucket.", "The bucket is not full: it holds more."], ["Draw the bucket.", "Color the water from the cup at the bottom: a little bit."],
            "“The cup of water did not fill the bucket, so the bucket holds more.”", [_J(1, 0.3)])),
    ],
    "youdo": [
        ([_J(0, 1)], _S(["Pour water into a real glass right to the top."], ["Put a finger at the top of the glass.", "Color from the bottom up to your finger."],
                        "“Full means right to the top.”", [_J(0, 1)])),
        _S(["Put 4 shells in a cup, one at a time.", "Count: 1, 2, 3, 4.", "Find the card 4."], ["Check off each shell in the pitcher as you count.", "Circle 4."],
           "“The last number tells how many: 4.”", [{"k": "counters", "n": 4, "color": "yellow"}, {"k": "numcards", "from": 3, "to": 5}]),
        ([{"k": "counters", "n": 3, "color": "red"}],
         _S(["Put 1 stone in a pitcher.", "Add stones until there is no room at the top."], ["Draw 1 stone at a time in the gap.", "Stop at the top."],
            "“Stop when it is full: no gap at the top.”", [{"k": "counters", "n": 3, "color": "red"}])),
        _S(["Fill a small cup with stones: 2.", "Fill a big pitcher with stones: 6.", "6 is more than 2."], ["Count the stones in each pitcher: 2 and 6.", "Circle the pitcher with more stones."],
           "“More stones fit in the big pitcher, so it holds more.”", [{"k": "counters", "n": 6, "color": "red"}, {"k": "counters", "n": 2, "color": "yellow"}, {"k": "compare", "a": 2, "b": 6}]),
    ],
    "exit": [
        _S(["Fill a cup with stones to the top and count.", "Pour the cup of stones into the bowl: the bowl is not full."], ["Draw the stones in the cup and count them.", "Circle the bowl: it holds more."],
           "“The cup of stones did not fill the bowl, so the bowl holds more.”", [{"k": "counters", "n": 4, "color": "red"}, _J(1, 0.4)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 5}],
          support=_S(["Put a counter on each of the 5 dots.", "Move each one off as you count."], ["Draw the 5 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 5.”", [{"k": "dotcards", "n": 5}, {"k": "counters", "n": 5, "color": "red"}])),
    _gd26(intro="In this box we find the plate with 0 cookies.", steps=["Count the cookies on each plate.", "Find the plate with none.", "Circle it."],
          point="0 means none: there are no cookies.", ell="Frame: “This plate has 0 cookies.” Show an empty hand: 0.", tier2="Show a real empty plate.",
          watch="Circling the plate with 2. Response: “Are there any cookies? 0 means none.”", tools=[{"k": "counters", "n": 2, "color": "yellow"}, {"k": "tenframe", "count": 0}],
          support=_S(["Put 2 counters on one plate and none on the other.", "Point to the plate with none: 0."], ["Point to each plate and count.", "The empty one is 0."],
                     "“No cookies at all: 0.”", [{"k": "fingers", "n": 0}, {"k": "tenframe", "count": 0}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for heavier.", tier2="Hold a bun in one hand and a brick in the other.",
          watch="Circling the bun, the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a soft toy and a brick on a real balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we find the shape with 4 sides.", steps=["Look at the 3 shapes.", "Count the sides of each one.", "Circle the square: 4 sides."],
          point="A square has 4 straight sides. A triangle has 3. A circle has none.", ell="Frame: “The square has 4 sides.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "hideNames": True}],
          support=_S(["Hold a triangle, a circle and a square block.", "Run a finger along each side and count."], ["Draw a square.", "Number its 4 sides."],
                     "“1, 2, 3, 4 sides: the square.”", [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_FILL = lambda thing, n, cont="jug": b.POUR([cont], mode="scoops", scoop=thing, holds=[n], ask="full")
set_best(L, {
    "warm": [
        [b.DI(5), b.DC(5, "dice"), b.FD(5, "dice")],
        [b.FV(0), b.CN(2, color="yellow"), b.FG(0)],
        [b.BAL(["ball"], ["cube", "cube", "cube"]), b.BAL(["ball"], ["cube"])],
        [b.S2("triangle", "circle", "square", show=["sides"], hide=True), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
    ],
    "prereq": [
        [b.JUG(0, 1), b.POUR(["glass", "glass"], [0, 1], ask="full")],
        [b.CM(4, "stone", "line"), b.CN(4, color="red"), b.NC(1, 5)],
    ],
    "ido": [[_FILL("stone", 3), b.CM(3, "stone", "line"), b.NT(1, 5, marker=3)],
            [_FILL("pine cone", 5), b.CM(5, "pine cone", "line"), b.CT(3, 5)]],
    "wedo": [[_FILL("brick", 3), b.CM(3, "brick", "line"), b.CT(3, 5, 3)],
             [b.JUG(0.5, 1), _FILL("stone", 4), b.CN(2, color="red")],
             [b.POUR(["cup", "bucket"], [1, 0], ask="more"), b.JUG(1, 0.3)]],
    "youdo": [[b.JUG(0, 1), b.POUR(["glass"], [0], ask="full")],
              [b.CM(4, "shell", "scatter"), b.CN(4, color="yellow"), b.NC(3, 5)],
              [_FILL("stone", 3), b.JUG(0.3, 1), b.CN(3, color="red")],
              [b.POUR(["cup", "jug"], mode="scoops", scoop="stone", holds=[2, 6], ask="more"), b.CT(2, 6), b.CMP(2, 6)]],
    "exit": [[_FILL("stone", 4, "cup"), b.POUR(["cup", "bowl"], [1, 0], ask="more"), b.CN(4, color="red")]],
})
set_support_tools(L, {
    "warm": [(b.CN(5, color="red"), b.DC(5)), (b.FV(2), b.FV(0)), (b.BAL(["ball"], ["cube", "cube", "cube"]), b.BAL(["ball"], ["cube", "cube", "cube"])),
             (b.PB(["square", "triangle"]), b.S2("triangle", "circle", "square", show=["sides"]))],
    "prereq": [(b.POUR(["cup"], [0], ask="full"), b.JUG(1, 0)), (b.CM(4, "stone", "line"), b.NC(1, 5))],
    "ido": [(_FILL("stone", 3), b.NT(1, 5, marker=3)), (_FILL("pine cone", 5), b.CT(3, 5))],
    "wedo": [(_FILL("brick", 3), b.CT(3, 5, 3)), (_FILL("stone", 4), b.JUG(0.5, 1)), (b.POUR(["cup", "bucket"], [1, 0], ask="more"), b.JUG(1, 0.3))],
    "youdo": [(b.POUR(["glass"], [0], ask="full"), b.JUG(0, 1)), (b.CM(4, "shell", "scatter"), b.NC(3, 5)), (_FILL("stone", 3), b.CN(3, color="red")),
              (b.POUR(["cup", "jug"], mode="scoops", scoop="stone", holds=[2, 6]), b.CT(2, 6))],
    "exit": [(_FILL("stone", 4, "cup"), b.JUG(1, 0.4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='point', prompt='Point to the plate with 0 cookies.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the plate on the right (no cookies)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the shape with 4 sides.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['sides'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the full glass.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the glass on the right (water to the top)', tool={'k': 'jug', 'scale': False, 'jugs': [0, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many stones on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'stone', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stones on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “The pitcher holds 3 stones.”', tool={'k': 'countmat', 'n': 3, 'kind': 'stone', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “The pitcher holds 5 pine cones.”', tool={'k': 'countmat', 'n': 5, 'kind': 'pine cone', 'layout': 'line'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many bricks on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “The pitcher holds 3 bricks.”', tool={'k': 'countmat', 'n': 3, 'kind': 'brick', 'layout': 'line'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the pitcher full?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. There is room at the top. Put in more stones until it is full.', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 1]}),
        dict(mode='point', prompt='Point to the one that holds more: the cup or the bucket.', correct_when='Points to the bucket. The cup of water fits in the bucket and it is not full.', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.3]}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use real cups to show the water.', correct_when='Builds it: the glass colored blue right to the top', tool={'k': 'jug', 'scale': False, 'jugs': [0, 1]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many shells.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'countmat', 'n': 4, 'kind': 'shell', 'layout': 'scatter'}),
        dict(mode='build', prompt='Use real cups to show stones.', correct_when='Builds it: stones drawn up to the top of the pitcher (about 2 more)', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 1]}),
        dict(mode='point', prompt='Point to the pitcher that holds more.', correct_when='Points to the big pitcher (it holds 6 stones; the small pitcher holds 2)', tool={'k': 'cube', 'towers': [2, 6]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the one that holds more.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the bowl: it holds more. (With a real cup: it holds about 3 or 4 stones, counted to the top.)', tool={'k': 'counters', 'n': 4, 'color': 'red'}),
    ],
})
