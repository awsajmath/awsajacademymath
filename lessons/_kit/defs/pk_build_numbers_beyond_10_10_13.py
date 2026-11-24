"""PK4 · Build numbers beyond 10 (10 -13) (WRM Reception Summer Block 1 Step 1).
Sources: the teaching slides (a child fills a 10-hole egg box with pom-poms, another adds 1, 2 or 3 more: "I can see
13", "13 has 10 and 3"; then 11 and 12; the egg-box guessing game), the step page (notes and guidance, key questions,
sentence stems "I can see ___", "I can build ___", "___ has ten and ___"; adult-led learning: counting books,
number shapes and cubes, 1 to 13 staircases, the egg-box game) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from defs._pk_a import side, stack, caption, numcard, match
from defs._pk_b1 import tower as ctower
from defs._pk_b7 import (V, W4, finish, attach, warm_guide, gdict, _gd, eggs, eggbox, tf, frames, empty_frames, cards, ntrack,
                         stairs, band, mot, opts, darrow, rows5, RED, BLU, YEL, GRN, EXTRA)

TF = lambda n: {"k": "tenframe", "count": 10, "count2": n - 10, "frames": 2}
dot = lambda col, s=100: svg._svg(s + 8, s + 8, mot("circle", 4 + s / 2, 4 + s / 2, s, col))
NT = lambda m=None: {"k": "numbertrack", "from": 1, "to": 13, **({"marker": m} if m else {})}

L = dict(
    id="PK_Build_numbers_beyond_10_10_13", warm_h=30, check_h=46,
    tools=["tenframe", "numbertrack", "cube", "counters"],
    grade="PK4",
    title="Build numbers beyond 10 (10 -13)",
    ican="I can build 11, 12 and 13.",
    ccss="K.CC.B.5, K.NBT.A.1",
    wrm="WRM Reception · Summer Block 1 · Step 1",
    warm_domains=["Patterns", "Height"],
    prereq=[
        dict(q=f'Count the counters. Circle how many.{V(stack(tf(10, s=64), cards([9, 10, 11], w=84, h=96, fs=54), gap=40))}',
             a="10 (the ten frame is full)", slide="Count the counters. Circle how many."),
        dict(q=f'Count the apples. Circle how many.{V(stack(rows5("apple", 9, s=62), cards([8, 9, 10], w=84, h=96, fs=54), gap=40))}',
             a="9", slide="Count the apples. Circle how many."),
    ],
    intro=dict(
        vocab=[("ten", "a full egg box or ten frame: 10"), ("and", "put with it"), ("altogether", "the whole number")],
        svg=side(eggs(13, s=56, gap=14), caption(numcard(13, w=110, h=130, fs=86), "13 has 10 and 3", fs=28), gap=50),
        rule="11, 12 and 13 are 10 and some more.",
        stem="___ has 10 and ___.",
    ),
    ido=[
        dict(prompt="Amir fills a box with 10. Then 3 more. What number is it?", svg=eggs(13, s=70, gap=20),
             a="“I can see 13.” “13 has 10 and 3.”",
             notes="SHOW the full box. SAY: 'The box is full. That is 10.' Do not count it again. Point to the second box and count on: 'ten ... 11, 12, 13.' "
                   "All say: 'I can see 13. 13 has 10 and 3.'"),
        dict(prompt="Noor fills a box with 10. Then 1 more. What number is it?", svg=eggs(11, s=70, gap=20),
             a="“I can see 11.” “11 has 10 and 1.”",
             notes="Point to the full box: 'ten.' Point to the 1 pom-pom: '11.' SAY: 'eleven.' Stress the word. "
                   "All say: '11 has 10 and 1.' Children hold up 10 fingers, then a partner holds up 1 more."),
    ],
    wedo=[
        dict(prompt="Mo fills a box with 10. Then 2 more. What number is it?", svg=eggs(12, s=70, gap=20),
             a="“I can see 12.” “12 has 10 and 2.”",
             notes="ASK: 'Is the box full? How many is that?' (10) 'Count on: ten ... 11, 12.' A child builds 12 with a real egg box and pom-poms. "
                   "All say: '12 has 10 and 2.'"),
        dict(prompt="Build a staircase: 10, 11, 12, 13.", svg=stairs(10, 13, s=26, gap=40),
             a="10, 11, 12, 13: each tower is 1 more",
             notes="Build cube towers of 10, 11, 12 and 13 with a ten in one color and the extra cubes in another. Point along: '10, 11, 12, 13.' "
                   "ASK: 'What do you notice?' (each one is 10 and 1 more cube)"),
        dict(prompt="The egg-box game: How many pom-poms?", svg=side(eggbox(10, s=60), eggbox(2, s=60, cols=["#e85d9a"]), gap=30),
             a="12 (10 and 2)",
             notes="In pairs: one child closes their eyes. The partner puts 1, 2 or 3 pom-poms in the empty box. "
                   "SAY: 'Look at the full box: 10. Now count on.' Frame: 'I can see ___. ___ has 10 and ___.'"),
        dict(prompt="Find 11, 12 and 13 on the number track.", svg=ntrack(8, 13, s=80, ring=(11, 12, 13)),
             a="11, 12, 13 come after 10",
             notes="Count along the track together: '8, 9, 10, 11, 12, 13.' A child points to 11, 12 and 13. "
                   "SAY: 'After 10 we say eleven, twelve, thirteen.' Children say them with you, slowly."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the pom-poms. Circle the number.", svg=stack(eggs(11, s=56, gap=14), cards([10, 11, 12], w=80, h=92, fs=52), gap=30, write=True),
             a="11 (10 and 1)"),
        dict(stars=1, prompt="Draw 2 pom-poms in the empty box. Make 12.", svg=stack(eggbox(10, s=70), eggbox(0, s=70), gap=24, write=True),
             a="2 pom-poms drawn: 12 (10 and 2)"),
        dict(stars=2, prompt="Match each picture to its number.", svg=match([frames(13, s=46, gap=10, vertical=True), frames(11, s=46, gap=10, vertical=True)], [11, 13], gap=50, vgap=40),
             a="10 and 3 to 13; 10 and 1 to 11"),
        dict(stars=3, prompt="Draw counters to show 13.", svg=stack(numcard(13, w=90, h=104, fs=66), empty_frames(s=56, vertical=True, write=False), gap=24, write=True),
             a="10 counters in the first frame and 3 in the second"),
    ],
    exit=[
        dict(wide=True, prompt="Build 13. Say: “13 has 10 and ___.”", svg=stack(numcard(13, w=100, h=116, fs=74), empty_frames(s=76, gap=40), gap=24, write=True), work="",
             a="10 and 3: “13 has 10 and 3.” Then: a full ten and 1 more is 11"),
    ],
)

finish(L, [
    W4("Circle what comes next.", stack(band([("circle", RED), ("circle", BLU)], 5, s=70, blanks=1, q=True), opts(dot(BLU), dot(RED), gap=70), gap=40),
       "the blue bead (on the left)", "Red, blue, red, blue, red ... Circle what comes next.", "Patterns", "last week"),
    W4("Circle the taller tower.", side(ctower(4, s=48), ctower(7, s=48, col="#3fae5a"), gap=90, valign="bottom"),
       "the green tower (on the right)", "Circle the taller tower.", "Height", "last term"),
], "In this lesson we will build 11, 12 and 13. We will say 10 and some more.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 1 · Build numbers beyond 10 (10 -13)"
L["guide_url"] = "https://drive.google.com/file/d/1xnT1gt_Ky0nk1szv7DBNK8_G9EkxErLr/view"
L["guide"] = gdict(
    one="11, 12 and 13 are a full ten and some more. Children build them and say: “I can see 13.” “13 has 10 and 3.”",
    dnm="see the full ten without counting it again, then count on: “ten ... 11, 12, 13.”",
    model="A full 10-hole egg box (a ten) and loose pom-poms; also two ten frames and cube towers.",
    avoid="Numbers past 13. Writing “10 + 3”. Tens and ones words.",
    warm="2 boxes, 3 minutes. Read each box aloud. Review: continue a red, blue pattern (patterns); the taller tower (height).",
    check=["Count a full ten frame: 10.", "Count 9 apples, touching each one."],
    gate="if a child cannot say 11, 12, 13 in order, count on and back to 13 together before building.",
    words=[("ten", "a full egg box or ten frame: 10"), ("and", "put with it"), ("altogether", "the whole number")],
    tw=["“Is the box full? How many is that?”", "“Count on: ten ... 11, 12, 13.”", "“What number have you built?”", "“What do you notice?”"],
    routine="See the ten, touch the extra ones, count on, say the stem, build it.",
    ido=["Full box and 3 more: count on to 13.", "Full box and 1 more: 11.", "Say “___ has 10 and ___.”"],
    ido_watch=("Counts the full box from 1", "“The box is full. It is 10. Start at 10.”"),
    wedo="12 in egg boxes, a cube staircase 10 to 13, the egg-box guessing game in pairs, 11 to 13 on a number track.",
    wedo_watch=("Says “thirty” for 13", "“Thir-teen. Say it with me: eleven, twelve, thirteen.”"),
    youdo="Read each prompt aloud. Egg boxes, pom-poms and ten frames on the tables. Children build first, then circle or draw.",
    skip="Protect: count the pom-poms and draw 2 more. Leave the matching (★★) and drawing 13 (★★★) until 10 and some more is secure.",
    exit_items=["Child builds 13 on two ten frames: “13 has 10 and 3.”", "Show a full ten and 1 more: “What number?” (11)"],
    showcall="Show a full box and 2 loose pom-poms. “What number is this? How do you know?” (12: 10 and 2)",
    stems=["“I can see ___.”", "“I can build ___.”", "“___ has 10 and ___.”"],
    support="Give a full box and 1 pom-pom; the child adds more to make 12, then 13.",
    resources="WRM Reception Summer Block 1 Step 1 slides and adult-led ideas (egg-box game, cubes, number shapes, staircases, counting books). Materials: 10-hole egg boxes, pom-poms, two ten frames, counters, cubes, a number track 1 to 13.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: say the colors in order; stand two real cube towers side by side.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: ten, and, altogether.", point="11, 12 and 13 are 10 and some more.",
                       ell="Pre-teach: ten (show 10 fingers), and (push two groups together), altogether (sweep both hands round both).",
                       student="“___ has 10 and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use a real egg box: fill it, then add 1 pom-pom at a time.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count a full ten frame.",
            steps=["Touch each counter once.", "Say one number for each.", "Say the last number: 10.", "Circle 10."],
            tools=[{"k": "tenframe", "count": 10}],
            point="A full ten frame is 10.", say="“Is the ten frame full? How many?”", ell="Frame: “There are 10 counters.”",
            tier2="Fill a real ten frame with counters.", watch="Saying 9. Response: “Touch each one. Did you touch them all?”"),
        _gd(intro="In this problem we count 9 apples.",
            steps=["Touch the first apple.", "Count along each row.", "Say the last number: 9.", "Circle 9."],
            tools=[{"k": "counters", "n": 9, "color": "red"}],
            point="Count objects one to one.", say="“Touch and count.”", ell="Frame: “There are 9 apples.”",
            tier2="Put a counter on each apple as you count.", watch="Missing an apple. Response: “Touch each one once.”",
            stuck="Gate: if a child cannot say 11, 12, 13 in order, chant to 13 on a number track first."),
    ],
    ido=[
        _gd(intro="In this problem we build 13: a full box and 3 more.",
            steps=["Point to the full box: 10.", "Count on: 11, 12, 13.", "Say: “I can see 13.”", "Say: “13 has 10 and 3.”"],
            tools=[TF(13), NT(10)],
            point="13 is 10 and 3.", say="“The box is full. Start at 10.”", student="“13 has 10 and 3.”",
            ell="Point to the full box, then to each extra pom-pom.", tier2="Use a real egg box and pom-poms.",
            watch="Counting from 1. Response: “The box is full: 10. Count on.”"),
        _gd(intro="In this problem we build 11: a full box and 1 more.",
            steps=["Point to the full box: 10.", "Count on: 11.", "Say: “11 has 10 and 1.”"],
            tools=[TF(11), NT(10)],
            point="11 is 10 and 1.", say="“What number have you built?”", student="“11 has 10 and 1.”",
            ell="Say “eleven” slowly; children echo.", tier2="Hold up 10 fingers; a partner shows 1 more.",
            watch="Saying “10 and 1” but not 11. Response: “10 and 1 is eleven. Say it.”"),
    ],
    wedo=[
        _gd(intro="In this problem we build 12: a full box and 2 more.",
            steps=["Point to the full box: 10.", "Count on: 11, 12.", "Say: “12 has 10 and 2.”"],
            tools=[TF(12), NT(10)],
            point="12 is 10 and 2.", say="“Count on from 10.”", student="“I can see 12.”",
            ell="Frame: “___ has 10 and ___.”", tier2="Build it with a real box and 2 pom-poms.",
            watch="Saying 2. Response: “Count the full box too. 10 ... 11, 12.”"),
        _gd(intro="In this problem we build a staircase from 10 to 13.",
            steps=["Build a tower of 10.", "Build 11: 10 and 1 more.", "Build 12 and 13.", "Point and say: 10, 11, 12, 13."],
            tools=[{"k": "numbertrack", "from": 10, "to": 13}, TF(13)],
            point="Each number is 1 more.", say="“What do you notice?”", student="“It is 1 more each time.”",
            ell="Point to each tower and say its number.", tier2="Give a ready tower of 10 to add cubes to.",
            watch="Towers not in order. Response: “Which is 1 more? Put it next.”"),
        _gd(intro="In this problem we play the egg-box game.",
            steps=["Look at the full box: 10.", "Look at the other box.", "Count on: 11, 12.", "Say the number."],
            tools=[TF(12)],
            point="See the ten, count on the rest.", say="“How many altogether?”", student="“12 has 10 and 2.”",
            ell="Frame: “I can see ___.”", tier2="Start with 1 pom-pom in the second box.",
            watch="Counting the full box. Response: “Is it full? Then it is 10.”"),
        _gd(intro="In this problem we find 11, 12 and 13 on a number track.",
            steps=["Count along: 8, 9, 10.", "Keep going: 11, 12, 13.", "Point to each one."],
            tools=[NT(10)],
            point="11, 12, 13 come after 10.", say="“What comes after 10?”", student="“11, 12, 13 come after 10.”",
            ell="Clap and say each number.", tier2="Walk along a floor track.",
            watch="Skipping 12. Response: “Touch each box. 11, 12, 13.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count 10 and 1 more.",
            steps=["Point to the full box: 10.", "Count on: 11.", "Circle 11."],
            tools=[TF(11)],
            point="A full ten and 1 more is 11.", ell="Frame: “11 has 10 and 1.”", tier2="Build it with a real box first.",
            tell="“The full box is 10. Count on.”", watch="Circling 10. Response: “Count the extra one too.”"),
        _gd(intro="In this problem we draw 2 more to make 12.",
            steps=["Point to the full box: 10.", "Draw 1 pom-pom: 11.", "Draw 1 more: 12."],
            tools=[TF(12)],
            point="10 and 2 is 12.", ell="Frame: “12 has 10 and 2.”", tier2="Put 2 real pom-poms in, then draw them.",
            tell="“Draw just 2.”", watch="Drawing 12 pom-poms. Response: “The first box is 10. You need 2 more.”"),
        _gd(intro="In this problem we match each picture to 11 or 13.",
            steps=["Point to the full frame: 10.", "Count on the blue counters.", "Say the number.", "Draw a line to it."],
            tools=[TF(13), TF(11)],
            point="★★ Match 10 and some more to the number.", ell="Frame: “This is 10 and 3. It is 13.”", tier2="Cover the full frame: “This is 10.”",
            tell="“Count on from 10.”", watch="Matching by the blue counters only. Response: “Count the full frame too.”"),
        _gd(intro="In this problem we draw 13 on two ten frames.",
            steps=["Fill the first frame: 10.", "Count on in the second: 11, 12, 13.", "Check: 10 and 3."],
            tools=[TF(13)],
            point="★★★ Build 13 as 10 and 3.", ell="Frame: “13 has 10 and 3.”", tier2="Place counters first, then draw.",
            tell="“Fill the first frame first.”", watch="Spreading counters over both frames. Response: “Fill the top frame first.”",
            reveals="Builds a teen number as a full ten and some more. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we build 13 and say the number.",
            steps=["Fill one frame: 10.", "Put 3 more in the next frame.", "Say: “13 has 10 and 3.”"],
            tools=[TF(13)],
            point="Build and describe 13 as 10 and 3.", reveals="Builds 13 as a full ten and 3, says the stem; then says 11 for a full ten and 1. Note who counts from 1.",
            ell="Frame: “13 has 10 and ___.”", tier2="Allow real counters.",
            watch="Building 3 or 13 loose counters. Note it; do not correct during the exit ticket."),
    ],
)
