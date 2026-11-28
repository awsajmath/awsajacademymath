"""PK4 · Add more (WRM Reception Summer Block 2 Step 1).
Sources: the teaching slides (How many now? fingers 5 and 2, 5 and 4, 4 and 2; first there were 6 counters, then
Annie added 3 more, now there are 9 altogether; 4 and 4; 8 and 2; your turn with a numeral card and double-sided
counters), the step page (notes and guidance, key questions, sentence stems "First there were ___. Then ___ more were
added. Now there are ___ altogether."; adult-led learning: fingers, ten frames with double-sided counters, a bus and bus
stops, Mouse Count, hidden cubes under a cloth) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_a import side, stack, caption
from defs._pk_b4 import hands
from defs._pk_b7 import (wb, V, finish, attach, warm_guide, gdict, _gd, tf, ntrack, cards, group, plate, pond, panel, story,
                         RED, YEL)

TF = lambda a, b=0: {"k": "tenframe", "count": a + b}
NT = lambda m=None, **k: {"k": "numbertrack", "from": 0, "to": 10, **({"marker": m} if m is not None else {}), **k}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}
TRK = lambda: ntrack(1, 10, s=62)

L = dict(
    id="PK_Add_more", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack", "fingers"],
    grade="PK4",
    title="Add more",
    ican="I can add more and say how many now.",
    ccss="K.OA.A.1, K.OA.A.2",
    wrm="WRM Reception · Summer Block 2 · Step 1",
    warm_domains=["Numbers to 20", "Height", "Patterns", "Counting to 30"],
    prereq=[
        dict(q=f'Count the counters. Circle how many.{V(stack(tf(6, s=64), cards([5, 6, 7], w=84, h=96, fs=56, gap=30), gap=36))}',
             a="6", slide="Count the counters. Circle how many."),
        dict(q=f'4 counters and 1 more. Circle how many now.{V(stack(tf(4, 1, s=64), cards([4, 5, 6], w=84, h=96, fs=56, gap=30), gap=36))}', a="5", slide="4 counters and 1 more. Circle how many now."),
    ],
    intro=dict(
        vocab=[("more", "put some in: it gets bigger"), ("now", "after we add"), ("altogether", "the whole amount")],
        svg=story(panel(tf(4, s=44), "First"), panel(tf(4, 3, s=44), "Now")),
        rule="When we add more, the group gets bigger.",
        stem="First there were ___. Then ___ more. Now there are ___ altogether.",
    ),
    ido=[
        dict(prompt="Show 5 fingers. Show 2 more. How many now?", svg=hands(7, s=150),
             a="7. “5 and 2 more is 7.”",
             notes="Show 5 fingers. SAY: 'I know this is 5.' Put up 2 more on the other hand and count on: '6, 7.' "
                   "ASK: 'How do you know there are 7?' Children copy with their fingers."),
        dict(prompt="First there were 6 counters. Then 3 more. How many now?", svg=tf(6, 3, s=80),
             a="9. “First there were 6. Then 3 more. Now there are 9 altogether.”",
             notes="Put 6 red counters on the ten frame: 'First there were 6.' Add 3 yellow counters one at a time: 'Then 3 more.' "
                   "Count on: '6 ... 7, 8, 9.' All say: 'Now there are 9 altogether.'"),
    ],
    wedo=[
        dict(prompt="First there were 4 counters. Then 4 more. How many now?", svg=tf(4, 4, s=80),
             a="8. “Now there are 8 altogether.”",
             notes="A child puts 4 red counters on. Another adds 4 yellow. Count on together: '4 ... 5, 6, 7, 8.' "
                   "All say the story: 'First 4. Then 4 more. Now there are 8 altogether.'"),
        dict(prompt="First there were 8 counters. Then 2 more. How many now?", svg=tf(8, 2, s=80),
             a="10. The ten frame is full.",
             notes="Start with 8 red. Add 2 yellow: '8 ... 9, 10.' ASK: 'Is the ten frame full?' (yes: 10) "
                   "Frame: 'Now there are ___ altogether.'"),
        dict(prompt="The bus: first 2 children. Then 2 more get on. How many now?",
             svg=story(panel(group("child", 2, s=60), "First"), panel(group("child", 2, s=60, cols=["#3fae5a"]), "Then"), panel(group("child", 4, s=60, cols=["#2f6fd1", "#2f6fd1", "#3fae5a", "#3fae5a"]), "Now")),
             a="4. “First there were 2. Then 2 more got on. Now there are 4.”",
             notes="Line up chairs as a bus. 2 children sit on the bus: 'First there were 2.' 2 more get on at the bus stop: 'Then 2 more.' "
                   "Count on: '2 ... 3, 4.' All say: 'Now there are 4 on the bus.'"),
        dict(prompt="First 3 ducks in the pond. Then 2 more. How many now?", svg=story(panel(pond(3, s=50, per=3), "First"), panel(pond(5, s=50, per=3), "Now")),
             a="5. “3 and 2 more is 5.”",
             notes="Tell the story with toy ducks in a tray of water. 'First there were 3 ducks. Then 2 more came.' "
                   "Children count on with fingers: '3 ... 4, 5.' Frame: 'Now there are 5 ducks.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count all the counters. Circle how many.", svg=stack(tf(5, 3, s=72), cards([3, 8, 5], w=90, h=104, fs=62, gap=40), gap=36, write=True),
             a="8 (in the middle)"),
        dict(stars=1, prompt="There are 4 apples. Draw 2 more.", svg=plate(4, "apple", s=70, W=460, H=230, per=5),
             a="2 apples drawn: now there are 6"),
        dict(stars=2, prompt="7 balls. Then 2 more. Circle how many now.", svg=stack(side(group("ball", 7, s=52, per=4), group("ball", 2, s=52, per=3, cols=["#3fae5a"]), gap=50), cards([2, 9, 7], w=90, h=104, fs=62, gap=40), gap=36, write=True),
             a="9 (in the middle)"),
        dict(stars=3, prompt="Draw 4 more counters. Circle how many now.", svg=stack(tf(5, s=72, write=True), cards([4, 9, 5], w=90, h=104, fs=62, gap=40), gap=36, write=True),
             a="4 counters drawn; 9"),
    ],
    exit=[
        dict(wide=True, prompt="Start with 4. Add 3 more. Circle how many now.", svg=stack(tf(4, s=80, write=True), ntrack(1, 10, s=76), gap=30, write=True), work="",
             a="7: “First there were 4. Then 3 more. Now there are 7 altogether.”"),
    ],
)

finish(L, [
    wb("count9", "fluency"),
    wb("taller", "last term"),
    wb("teen13", "last month"),
    wb("after20", "last week"),
], "In this lesson we will add more. We will say how many now.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 2 · Step 1 · Add more"
L["guide_url"] = "https://drive.google.com/file/d/1_SmF1qp00jt1INt-uG4_iERE69Nb9FTB/view"
L["guide"] = gdict(
    one="When we add more, the group gets bigger. Children tell the story: “First there were ___. Then ___ more were added. Now there are ___ altogether.”",
    dnm="keep the first amount and count on: “6 ... 7, 8, 9.”",
    model="A ten frame with two colors of counters: the first amount in red, the added ones in yellow.",
    avoid="The + and = signs and number sentences. Story and objects only, within 10.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 9 counters (fluency), the taller tower (height), 13 as 10 and 3 (numbers to 20), after 20 (counting to 30).",
    check=["Count 6 counters on a ten frame.", "Say 1 more than 4."],
    gate="if children cannot say how many without going back to 1, let them count all first. Nudge to count on when they are ready.",
    words=[("more", "put some in: it gets bigger"), ("now", "after we add"), ("altogether", "the whole amount")],
    tw=["“How many are there first?”", "“We added more. How many are there now?”", "“How many are there altogether?”", "“Don't start again. Count on from 6.”"],
    routine="See it, touch it, say first, then, now, count on.",
    ido=["Fingers: 5 and 2 more.", "Ten frame: first 6 red, then 3 yellow, now 9."],
    ido_watch=("Counts only the added part (says 3)", "“How many were there first? Now count them all.”"),
    wedo="4 and 4 more, 8 and 2 more, a bus story with children, ducks in a pond.",
    wedo_watch=("Starts at 1 every time", "“Hold the first number: 6 ... now 7, 8, 9.”"),
    youdo="Read each prompt aloud. Ten frames and two colors of counters on the tables. Children build first, then draw or circle.",
    skip="Protect: count all and draw 2 more. Leave the balls (★★) and drawing 4 more (★★★) until first, then, now is secure.",
    exit_items=["Start with 4, add 3 more: “Now there are 7 altogether.”", "“I had 6, then I added some, now I have 8. Did I add more or take some?” (added 2)"],
    showcall="Set 4 counters, then add 3. “First there were? Then we added? How many now?” Children say the stem together.",
    stems=["“First there were ___.”", "“Then ___ more were added.”", "“Now there are ___ altogether.”"],
    support="Start with small numbers (2 and 1 more) before the slide numbers.",
    resources="WRM Reception Summer Block 2 Step 1 slides and adult-led ideas (fingers, double-sided counters on a ten frame, a bus and bus stops, Mouse Count, hidden cubes under a cloth). Materials: ten frames, two-color counters, chairs for a bus, toy ducks, cubes, a cloth, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; stand real towers side by side; count along a track.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: more, now, altogether.", point="When we add more, the group gets bigger.",
                       ell="Pre-teach: more (put a counter in), now (point down: here, now), altogether (sweep both hands round all of them).",
                       student="“First there were ___. Then ___ more. Now there are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Use real counters in two colors; never clear the first ones.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count 6 counters.",
            steps=["Touch each counter once.", "Say the last number: 6.", "Circle 6."],
            tools=[TF(6)],
            point="Count to 10. Each counter gets one number. The last number is how many.", say="“Touch and count. How many? How do you know?”", ell="Frame: “There are 6 counters.”",
            tier2="Move each counter as you count.", watch="Counting a counter twice. Response: “Move each one as you count, so you know it is counted.”"),
        _gd(intro="In this problem we find 1 more than 4.",
            steps=["Count the red counters: 4.", "Count on the yellow: 5.", "Circle 5."],
            tools=[TF(4), NT(4)],
            point="1 more makes the group bigger: 4 and 1 more is the next number, 5.", say="“Show me 1 more. Is the group bigger or smaller now?”", ell="Frame: “Now there are 5.”",
            tier2="Add a real counter first.", watch="Circling 4. Response: “We put 1 more, so it is bigger. Count on: 4 ... 5.”",
            stuck="Gate: if a child counts from 1 every time, let them count all; nudge to count on later."),
    ],
    ido=[
        _gd(intro="In this problem we add 2 more fingers to 5.",
            steps=["Show 5 fingers: 5.", "Put up 2 more.", "Count on: 6, 7.", "Say: “Now there are 7.”"],
            tools=[{"k": "fingers", "n": 7}, TF(5, 2)],
            point="Count on from 5. We know the 5, so we say 6, 7 for the 2 more.", say="“How do you know there are 7?”", student="“5 and 2 more is 7.”",
            ell="Show it with your own fingers: 5 on one hand, 2 more on the other. Frame: “5 and 2 more is 7.”", tier2="Count all the fingers first. Then show: the 5 is still 5, so we can start at 5.",
            watch="Saying 2. Response: “2 is the more. How many were there first? 5. Count them all: 7.”"),
        _gd(intro="In this problem we add 3 more counters to 6.",
            steps=["Say: “First there were 6.”", "Add 3 yellow: “Then 3 more.”", "Count on: 7, 8, 9.", "Say: “Now there are 9 altogether.”"],
            tools=[TF(6, 3), NT(6)],
            point="When we add more, the first counters stay. Keep the 6 and count on 3 more: 9.", say="“Don't start again. The 6 are still here. 6 ... 7, 8, 9.”", student="“Now there are 9 altogether.”",
            ell="Point to red for first, yellow for then. Frame: “First 6. Then 3 more. Now 9.”", tier2="Add the yellow counters one at a time.",
            watch="Clearing the frame. Response: “Keep the 6. They are still here. Add the 3.”"),
    ],
    wedo=[
        _gd(intro="In this problem we add 4 more to 4.",
            steps=["Say: “First there were 4.”", "Add 4 yellow.", "Count on: 5, 6, 7, 8.", "Say the story."],
            tools=[TF(4, 4), NT(4)],
            point="Add more and the group gets bigger. 4 and 4 more: count on from 4 to 8.", say="“How many now? How do you know?”", student="“Now there are 8 altogether.”",
            ell="Frame: “First ___. Then ___ more. Now ___.”", tier2="Count on with fingers: show 4, then put up 4 more. Count all to check.",
            watch="Saying 4. Response: “That is the first part. The 4 more came too. Count them all: 8.”"),
        _gd(intro="In this problem we add 2 more to 8.",
            steps=["Say: “First there were 8.”", "Add 2 yellow.", "Count on: 9, 10.", "Say: “The ten frame is full.”"],
            tools=[TF(8, 2), NT(8)],
            point="8 and 2 more is 10. The 2 empty boxes get filled, so the ten frame is full: 10.", say="“Is the ten frame full? How do you know it is 10?”", student="“Now there are 10 altogether.”",
            ell="Pat each box: full.", tier2="Count the empty boxes first: 2.",
            watch="Saying 9. Response: “Touch each yellow: 9, 10. Every box is full. Full is 10.”"),
        _gd(intro="In this problem we tell a bus story.",
            steps=["Say: “First there were 2 on the bus.”", "2 more get on.", "Count on: 3, 4.", "Say: “Now there are 4.”"],
            tools=[CT(4), NT(2)],
            point="More children get on, so the bus has more. 2 and 2 more is 4.", say="“How many are on the bus now? Is it more or less than before? Why?”", student="“Now there are 4 on the bus.”",
            ell="Act it out with chairs.", tier2="Children stand up as they are counted. The first 2 stay standing; 2 more stand up.",
            watch="Saying 2. Response: “2 more got on. The first 2 are still on. Count everyone: 4.”"),
        _gd(intro="In this problem we add 2 more ducks to 3.",
            steps=["Count the ducks: 3.", "2 more come.", "Count on: 4, 5.", "Say: “Now there are 5 ducks.”"],
            tools=[CT(5), NT(3)],
            point="3 ducks and 2 more is 5. The 3 stay in the pond, so we count on from 3.", say="“How many ducks now? How do you know?”", student="“Now there are 5 ducks.”",
            ell="Frame: “Then ___ more came.”", tier2="Use toy ducks. Keep the 3 in the pond. Put in 2 more, counting on: 4, 5.",
            watch="Counting from 1. Response: “We know there are 3. They are still there. Start at 3: 4, 5.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count all the counters.",
            steps=["Count the red: 5.", "Count on the yellow: 6, 7, 8.", "Circle 8."],
            tools=[TF(5, 3), NT(5)],
            point="5 red and 3 more yellow is 8. All the counters are in the group now.", ell="Frame: “Now there are 8 altogether.”", tier2="Put real counters on the frame.",
            tell="“Count the red and the yellow.”", watch="Circling 3. Response: “3 is the more. The red ones are still there. Count them all.”"),
        _gd(intro="In this problem we draw 2 more apples.",
            steps=["Count the apples: 4.", "Draw 1 apple, then 1 more.", "Count on: 5, 6."],
            tools=[CT(6), TF(4, 2)],
            point="Add 2 more to 4. The 4 stay, the 2 new apples make the group bigger: 6.", ell="Frame: “Now there are 6 apples.”", tier2="Add 2 real counters first.",
            tell="“Draw just 2.”", watch="Drawing 6 apples. Response: “There are 4 already. They count. Draw just 2 more.”"),
        _gd(intro="In this problem we add 2 more balls to 7.",
            steps=["Count the first balls: 7.", "Count on the green: 8, 9.", "Circle 9."],
            tools=[TF(7, 2), NT(7)],
            point="★★ 7 and 2 more is 9. The 7 are still there, so count on 2.", ell="Frame: “First 7. Then 2 more. Now 9.”", tier2="Count all with a finger.",
            tell="“Start at 7.”", watch="Circling 2. Response: “How many were there first? 7. They are still there. Start at 7.”"),
        _gd(intro="In this problem we draw 4 more counters.",
            steps=["Count the counters: 5.", "Draw 4 more, one at a time.", "Count on: 6, 7, 8, 9.", "Circle 9."],
            tools=[TF(5, 4), NT(5)],
            point="★★★ 5 and 4 more is 9. Draw the 4 more, then count all.", ell="Frame: “Now there are 9 altogether.”", tier2="Add real counters, then draw.",
            tell="“Count as you draw.”", watch="Drawing 9 counters. Response: “There are 5 already. Draw just 4 more.”",
            reveals="Adds more and counts on to the total. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we add 3 more to 4.",
            steps=["Count the counters: 4.", "Add 3 more.", "Count on: 5, 6, 7.", "Circle 7."],
            tools=[TF(4, 3), NT(4)],
            point="Add more and say the new total; adding more makes the group bigger, taking away makes it smaller.", reveals="Keeps the 4, adds 3, says 7. Note who counts only the added part or starts again from 1.",
            ell="Frame: “Now there are ___ altogether.”", tier2="Allow real counters or fingers.",
            watch="Circling 3. Note it; do not correct during the exit ticket."),
    ],
)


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


FG = lambda n: {"k": "fingers", "n": n}
_add26(L, {
    "prereq": [
        (None, None, _S(["Put 6 counters on a ten frame.", "Move each one as you count: 1 to 6."], ["Point to each counter in the picture.", "The last number is how many: 6. Circle 6."],
                        "“One number for each counter. The last number tells how many.”", [TF(6), CT(6)])),
        (None, None, _S(["Put 4 red counters on a ten frame.", "Add 1 yellow counter.", "Count on from 4: 5."], ["Point to 4 on the number track.", "Step 1 box along: 5."],
                        "“1 more makes the group 1 bigger: 5.”", [TF(4, 1), NT(4)])),
    ],
    "ido": [
        (None, None, _S(["Show 5 fingers on one hand.", "Put up 2 more on the other hand.", "Count on from 5: 6, 7."], ["Draw 5 dots, then 2 more dots.", "Count on from 5: 6, 7."],
                        "“The 5 stay. We count on the 2 more: 6, 7.”", [FG(7), TF(5, 2)])),
        (None, None, _S(["Put 6 red counters on a ten frame.", "Add 3 yellow, one at a time.", "Count on: 7, 8, 9."], ["Point to 6 on the number track.", "Make 3 jumps: 7, 8, 9."],
                        "“First 6. Then 3 more. Now 9 altogether.”", [TF(6, 3), NT(6, hide=[9])])),
    ],
    "wedo": [
        (None, None, _S(["Put 4 red counters on a ten frame.", "Add 4 yellow.", "Count on: 5, 6, 7, 8."], ["Point to 4 on the number track.", "Make 4 jumps: 5, 6, 7, 8."],
                        "“The first 4 stay. 4 more makes 8.”", [TF(4, 4), NT(4)])),
        (None, None, _S(["Put 8 counters on a ten frame.", "Fill the 2 empty boxes.", "Count on: 9, 10. It is full."], ["Point to 8 on the number track.", "Make 2 jumps: 9, 10."],
                        "“8 and 2 more fills the ten frame: 10.”", [TF(8, 2), NT(8)])),
        (None, None, _S(["2 children sit on chairs as a bus.", "2 more children get on.", "Count everyone: 4."], ["Draw 2 faces, then 2 more.", "Count on from 2: 3, 4."],
                        "“More got on, so the bus has more: 4.”", [CT(4), NT(2)])),
        (None, None, _S(["Put 3 toy ducks in a pond (a blue paper).", "Put in 2 more.", "Count on from 3: 4, 5."], ["Point to 3 on the number track.", "Make 2 jumps: 4, 5."],
                        "“The 3 stay in the pond. 2 more: 5 ducks.”", [TF(3, 2), NT(3)])),
    ],
    "youdo": [
        (None, None, _S(["Put 5 red and 3 yellow counters on a ten frame.", "Count the red: 5.", "Count on the yellow: 6, 7, 8."], ["Point to 5 on the number track.", "Make 3 jumps: 6, 7, 8."],
                        "“Count all the counters, red and yellow: 8.”", [TF(5, 3), NT(5)])),
        (None, None, _S(["Put 4 apples or counters on a plate.", "Add 2 more.", "Count on: 5, 6."], ["Draw 2 apples on the plate.", "Count all: 6."],
                        "“The 4 stay. 2 more: 6.”", [{"k": "objects", "kind": "apple", "n": 6}, TF(4, 2)])),
        (None, None, _S(["Put 7 balls or counters in a row.", "Add 2 more.", "Count on from 7: 8, 9."], ["Point to 7 on the number track.", "Make 2 jumps: 8, 9."],
                        "“7 and 2 more is 9.”", [{"k": "objects", "kind": "ball", "n": 9}, NT(7)])),
        (None, None, _S(["Put 5 counters on a ten frame.", "Add 4 more, one at a time.", "Count on: 6, 7, 8, 9."], ["Point to 5 on the number track.", "Make 4 jumps: 6, 7, 8, 9."],
                        "“5 and 4 more is 9. The ten frame has 1 box empty.”", [TF(5, 4), NT(5)])),
    ],
    "exit": [
        (None, None, _S(["Put 4 counters on a ten frame.", "Add 3 more.", "Count on: 5, 6, 7."], ["Point to 4 on the number track.", "Make 3 jumps: 5, 6, 7."],
                        "“First 4. Then 3 more. Now 7 altogether.”", [TF(4, 3), NT(4)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the counters.", steps=["Touch each counter.", "Say one number for each.", "The last number is how many: 9."],
          point="A full ten frame is 10. 1 box is empty, so there are 9.", ell="Frame: “There are 9 counters.”", tier2="Put a finger on each counter as you count.",
          watch="Counting the empty box. Response: “Count only the counters.”", tools=[{"k": "tenframe", "count": 9}],
          support=_S(["Put 9 counters on a ten frame.", "Count them: 1 to 9.", "1 box is empty."], ["Point to each counter in the picture.", "Tick each one as you count."],
                     "“The last number tells how many: 9.”", [{"k": "tenframe", "count": 9}])),
    _gd26(intro="In this box we find the taller tower.", steps=["Look at the 2 towers.", "Check they stand on the same line.", "Circle the taller one: the green tower."],
          point="The taller tower goes up higher from the same line.", ell="Frame: “The green tower is taller.” Reach up for “taller”.", tier2="Build a tower of 4 and a tower of 7 cubes.",
          watch="Circling the shorter one. Response: “Which one goes up higher?”", tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "green", "len": 7, "color": "green"}]}],
          support=_S(["Build towers of 4 and 7 cubes.", "Stand them side by side on the table.", "Point to the top that is higher."], ["Draw a line across the tops.", "The green tower goes higher."],
                     "“Same bottom line. The taller tower goes up higher.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "green", "len": 7, "color": "green"}]}])),
    _gd26(intro="In this box we count the counters and circle the number.", steps=["Count the full ten frame: 10.", "Count on the rest: 11, 12, 13.", "Circle 13."],
          point="A full ten frame is 10. 10 and 3 more is 13.", ell="Frame: “10 and 3 is 13.”", tier2="Count all the counters one by one, then show the full frame is 10.",
          watch="Circling 3. Response: “Count the full frame too: 10, then 11, 12, 13.”", tools=[{"k": "tenframe", "count": 10, "count2": 3, "frames": 2}],
          support=_S(["Fill a ten frame: 10.", "Put 3 more counters in a second frame.", "Count on from 10: 11, 12, 13."], ["Point to 10 on a number track.", "Make 3 jumps: 11, 12, 13."],
                     "“10 and 3 more is 13.”", [{"k": "tenframe", "count": 10, "count2": 3, "frames": 2}, {"k": "numbertrack", "from": 8, "to": 15, "marker": 10}])),
    _gd26(intro="In this box we find what comes after 20.", steps=["Say 18, 19, 20.", "Say the next number: 21.", "Circle 21."],
          point="After 20 we say 21: 20 and 1 more.", ell="Frame: “After 20 comes 21.”", tier2="Count along a track from 18 with a finger.",
          watch="Circling 12. Response: “Say it: twenty-one. 2 then 1.”", tools=[{"k": "numbertrack", "from": 18, "to": 21, "hide": [21], "marker": 20}],
          support=_S(["Fill 2 ten frames: 20.", "Put 1 more counter: 21."], ["Point to 18, 19, 20 on the track.", "Step 1 box along: 21."],
                     "“After 20 comes 21: 1 more.”", [{"k": "numbertrack", "from": 18, "to": 21, "hide": [21], "marker": 20}, {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_T = lambda m, **k: b.NT(0, 10, marker=m, **k)
_ADD = lambda scene, item, s, c: b.SM(scene, item, s, c, "join", show="pictures")
set_best(L, {
    "warm": [
        [b.TF(9), b.CM(9, "star", "array"), b.RK(9)],
        [b.UM(("blue", 4, "blue"), ("green", 7, "green"), mode="height", unit="cubes"), b.CT(4, 7), b.ML(4, 7, mode="towers")],
        [b.TF(10, 3, frames=2), b.NT(8, 15, marker=10, hide=[13]), b.RK(13)],
        [b.NT(18, 21, marker=20, hide=[21]), b.TF(10, 10, frames=2), b.NC(18, 21, hide=[21])],
    ],
    "prereq": [
        [b.TF(6), b.CM(6, "counter", "line"), b.FG(6)],
        [b.TF(4), _T(4, hide=[5]), b.FG(4)],
    ],
    "ido": [
        [b.FG(7), b.TF(5, 2), _T(5, hide=[7])],
        [_ADD("plate", "apple", 6, 3), b.TF(6, 3), _T(6, hide=[9])],
    ],
    "wedo": [
        [b.TF(4, 4), _T(4, hide=[8]), b.FG(8)],
        [b.TF(8, 2), _T(8, hide=[10]), b.FG(10)],
        [_ADD("bus", "child", 2, 2), b.TF(2, 2), _T(2, hide=[4])],
        [_ADD("pond", "duck", 3, 2), b.TF(3, 2), _T(3, hide=[5])],
    ],
    "youdo": [
        [b.TF(5, 3), _T(5, hide=[8]), b.RK(8)],
        [_ADD("plate", "apple", 4, 2), b.TF(4, 2), b.OB("apple", 4, "red")],
        [b.TF(7, 2), _T(7, hide=[9]), b.OB("ball", 9)],
        [b.TF(5, 4), _T(5, hide=[9]), b.FG(9)],
    ],
    "exit": [
        [b.TF(4, 3), _T(4, hide=[7]), _ADD("plate", "apple", 4, 3)],
    ],
})
set_support_tools(L, {
    "warm": [(b.TF(9), b.CM(9, "star", "array")), (b.CT(4, 7), b.UM(("blue", 4, "blue"), ("green", 7, "green"), mode="height")),
             (b.TF(10, 3, frames=2), b.NT(8, 15, marker=10)), (b.TF(10, 10, frames=2), b.NT(18, 21, marker=20, hide=[21]))],
    "prereq": [(b.CM(6, "counter", "line"), b.TF(6)), (b.TF(4, 1), _T(4))],
    "ido": [(b.FG(7), b.DC(7, "line", parts=[5, 2])), (b.TF(6, 3), _T(6, hide=[9]))],
    "wedo": [(b.TF(4, 4), _T(4)), (b.TF(8, 2), _T(8)), (_ADD("bus", "child", 2, 2), b.DC(4, "line", parts=[2, 2])), (_ADD("pond", "duck", 3, 2), _T(3))],
    "youdo": [(b.TF(5, 3), _T(5)), (b.OB("apple", 6), b.TF(4, 2)), (b.OB("ball", 9), _T(7)), (b.TF(5, 4), _T(5))],
    "exit": [(b.TF(4, 3), _T(4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the taller tower.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the green tower (on the right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'blue', 'len': 4, 'color': 'blue'}, {'name': 'green', 'len': 7, 'color': 'green'}], 'unit': 'cubes'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13 (10 and 3)', tool={'k': 'tenframe', 'count': 10, 'count2': 3, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 20.', choices=[20, 21, 22], answer=21, correct_when='Points to or taps 21: 21', tool={'k': 'numbertrack', 'from': 18, 'to': 21, 'marker': 20, 'hide': [21]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'tenframe', 'count': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. “5 and 2 more is 7.”', tool={'k': 'fingers', 'n': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9. “First there were 6. Then 3 more. Now there are 9 altogether.”', tool={'k': 'tenframe', 'count': 6, 'count2': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. “Now there are 8 altogether.”', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10. The ten frame is full.', tool={'k': 'tenframe', 'count': 8, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “First there were 2. Then 2 more got on. Now there are 4.”', tool={'k': 'tenframe', 'count': 2, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “3 and 2 more is 5.”', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8 (in the middle)', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
        dict(mode='build', prompt='Put 2 more counters.', correct_when='Builds it: 2 apples drawn: now there are 6', tool={'k': 'tenframe', 'count': 4, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9 (in the middle)', tool={'k': 'tenframe', 'count': 7, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 4 counters drawn; 9', tool={'k': 'tenframe', 'count': 5, 'count2': 4}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7: “First there were 4. Then 3 more. Now there are 7 altogether.”', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
    ],
})
