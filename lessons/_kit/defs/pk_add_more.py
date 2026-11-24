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
