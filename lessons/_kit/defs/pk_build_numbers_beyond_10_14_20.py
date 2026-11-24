"""PK4 · Build numbers beyond 10 (14-20) (WRM Reception Summer Block 1 Step 3).
Sources: the teaching slides (children hold numeral and picture cards and find a partner with the matching number;
match the picture card to 16; build a tower to match 14, 18 and 17: "___ has 10 and ___"), the step page (notes and
guidance, key questions, sentence stems; adult-led learning: One Moose, Twenty Mice, a cityscape filled with number
shapes, picture and numeral cards to 20, number story books) and its Guide D teaching guide. Towers show the ten in
yellow and the extra cubes in blue, as on the slides. All pictures are redrawn."""
from defs._pk_a import side, stack, caption, numcard, match, balance
from defs._pk_b7 import (wb, V, W4, finish, attach, warm_guide, gdict, _gd, tower, color_tower, frames, empty_frames, cards, band,
                         mot, opts, RED, BLU, YEL, GRN, PUR)
import svg

TF = lambda n: {"k": "tenframe", "count": 10, "count2": n - 10, "frames": 2}
BU = lambda n: {"k": "bundles", "tens": 1, "ones": n - 10}
dot = lambda col, s=90: svg._svg(s + 8, s + 8, mot("circle", 4 + s / 2, 4 + s / 2, s, col))


def _build(n, s=22):
    """a numeral card beside a tower of n (ten yellow, rest blue)."""
    return side(numcard(n, w=110, h=130, fs=80, fill="#e9ddff"), tower(n, s=s), gap=70, valign="bottom")


L = dict(
    id="PK_Build_numbers_beyond_10_14_20", warm_h=30, check_h=46,
    tools=["tenframe", "cube", "bundles", "numbertrack"],
    grade="PK4",
    title="Build numbers beyond 10 (14-20)",
    ican="I can build numbers to 20.",
    ccss="K.CC.B.5, K.NBT.A.1",
    wrm="WRM Reception · Summer Block 1 · Step 3",
    warm_domains=["Mass", "Patterns"],
    prereq=[
        dict(q=f'Count the cubes. Circle the number.{V(stack(tower(12, s=30, flat=True), cards([12, 2, 10], w=80, h=92, fs=52, gap=30), gap=40))}',
             a="12 (10 and 2)", slide="Count the cubes. Circle the number."),
        dict(q=f'Circle 17.{V(stack(cards([14, 20], w=100, h=118, fs=64, gap=60), cards([17], w=100, h=118, fs=64), gap=30))}', a="17 (at the bottom)", slide="Circle 17."),
    ],
    intro=dict(
        vocab=[("ten", "a tower of 10 cubes"), ("and", "put with it"), ("more", "the extra ones")],
        svg=side(numcard(14, w=110, h=130, fs=80, fill="#e9ddff"), caption(tower(14, s=20), "10 and 4", fs=28), gap=60, valign="bottom"),
        rule="A number from 11 to 20 is 10 and some more.",
        stem="___ has 10 and ___.",
    ),
    ido=[
        dict(prompt="Build a tower to match 14.", svg=_build(14, s=22), a="10 yellow cubes and 4 blue cubes. “14 has 10 and 4.”",
             notes="Build a ten tower first: count 10 yellow cubes and click them together. SAY: 'This is 10.' Add blue cubes and count on: '11, 12, 13, 14.' "
                   "All say: '14 has 10 and 4.' Stand the tower next to the card."),
        dict(prompt="Build a tower to match 18.", svg=_build(18, s=20), a="10 yellow cubes and 8 blue cubes. “18 has 10 and 8.”",
             notes="Start with the ten tower. Count on with blue cubes: '11, 12, ... 18.' Count the blue cubes: 8. "
                   "All say: '18 has 10 and 8.' ASK: 'What do you notice?' (a ten and 8 more)"),
    ],
    wedo=[
        dict(prompt="Match the picture to 16.", svg=side(numcard(16, w=110, h=130, fs=80, fill="#fde2ef"), stack(frames(16, s=34, gap=12), frames(19, s=34, gap=12), gap=24), gap=50),
             a="the top picture: 10 and 6 is 16",
             notes="Hold up the 16 card. Point to each picture: 'A full ten and how many more?' Count on from 10. "
                   "A child points to the match. All say: '16 has 10 and 6.'"),
        dict(prompt="Build a tower to match 17.", svg=_build(17, s=20), a="10 yellow cubes and 7 blue cubes. “17 has 10 and 7.”",
             notes="A child builds the ten tower. Another adds blue cubes as the class counts on: '11, 12, ... 17.' "
                   "ASK: 'How many blue cubes?' (7) All say: '17 has 10 and 7.'"),
        dict(prompt="Find a partner. Which cards show 15?", svg=side(numcard(15, w=100, h=118, fs=70, fill="#fff3c4"), tower(15, s=22), frames(15, s=34, gap=12, vertical=True), gap=50, valign="bottom"),
             a="all three show 15: the numeral, the tower and the ten frames",
             notes="Give each child a numeral or picture card. Children find a partner with the same number. "
                   "ASK: 'How do you know?' Frame: 'They both have 10 and 5.'"),
        dict(prompt="Build 20.", svg=side(numcard(20, w=110, h=130, fs=80, fill="#e9ddff"), tower(20, s=18), gap=70, valign="bottom"),
             a="10 yellow and 10 blue: “20 has 10 and 10.”",
             notes="Build a ten tower, then count on with blue cubes to 20. ASK: 'How many blue cubes?' (10) "
                   "SAY: '20 has 10 and 10: 2 tens.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the cubes. Circle the number.", svg=stack(side(tower(15, s=20), gap=10), cards([14, 15, 16], w=84, h=96, fs=54, gap=26), gap=30, write=True),
             a="15"),
        dict(stars=1, prompt="Color 10 cubes yellow. Color 6 cubes blue.", svg=stack(numcard(16, w=70, h=80, fs=52, fill="#e9ddff"), color_tower(16, s=36), gap=24, write=True),
             a="the first row of 10 yellow and 6 blue: 16"),
        dict(stars=2, prompt="Match each picture to its number.", svg=match([frames(19, s=46, gap=10, vertical=True), frames(14, s=46, gap=10, vertical=True)], [14, 19], gap=50, vgap=40),
             a="10 and 9 to 19; 10 and 4 to 14"),
        dict(stars=3, prompt="Draw counters to show 18.", svg=stack(numcard(18, w=90, h=104, fs=66, fill="#e9ddff"), empty_frames(s=56, vertical=True, write=False), gap=24, write=True),
             a="10 counters in the first frame and 8 in the second"),
    ],
    exit=[
        dict(wide=True, prompt="Color 16 cubes. Say: “16 has 10 and ___.”", svg=side(numcard(16, w=80, h=92, fs=60, fill="#e9ddff"), color_tower(20, s=44), gap=40, write=True), work="",
             a="10 cubes and 6 more: “16 has 10 and 6.” Then: 18 is more than 14"),
    ],
)

finish(L, [
    wb("count9", "fluency"),
    wb("heavier", "last term"),
    wb("next_shh", "last month"),
    wb("longer", "last term"),
], "In this lesson we will build numbers to 20. We will say 10 and some more.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 1 · Step 3 · Build numbers beyond 10 (14-20)"
L["guide_url"] = "https://drive.google.com/file/d/15uKyMOpkCAQIbQHPFGavK3IgO08pWtMb/view"
L["guide"] = gdict(
    one="Each number from 14 to 20 is one full ten and some more ones. Children build them and say: “___ has 10 and ___.”",
    dnm="build the full ten first, then add the extra ones and count on.",
    model="A cube tower: 10 yellow cubes (a ten) and blue cubes for the extra ones; also ten frames and number shapes.",
    avoid="Tens and ones columns, “tens digit” and written addition (10 + 4). Just build and say.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 9 counters (fluency), the heavier one (mass), star, heart, heart (patterns), the longer ribbon (length).",
    check=["Count a tower of 12: 10 and 2.", "Point to 17 among 14, 17, 20."],
    gate="if “10 and ___” for 11 to 13 is not secure, build 11, 12 and 13 first. Teen numbers only make sense when a full ten is one group.",
    words=[("ten", "a tower of 10 cubes"), ("and", "put with it"), ("more", "the extra ones")],
    tw=["“How will you build ___?”", "“Build a tower to match the number.”", "“What number have you built? What do you notice?”"],
    routine="Build the ten, add the extra ones, count on, say the stem.",
    ido=["Build 14: a ten tower and 4 blue cubes.", "Build 18: a ten tower and 8 blue cubes.", "Count the whole tower to check."],
    ido_watch=("Builds ones in a line with no full ten", "“Make a full ten first. Then how many more?”"),
    wedo="Match a picture to 16, build 17, find a partner card for 15, build 20.",
    wedo_watch=("Says 41 for 14", "Point to the ten and the ones: “ten and four: fourteen.”"),
    youdo="Read each prompt aloud. Cubes and two ten frames on the tables. Children build first, then circle, color or draw.",
    skip="Protect: count a tower and color 16. Leave matching (★★) and drawing 18 (★★★) until “10 and ___” is secure.",
    exit_items=["Child colors 16 cubes and says: “16 has 10 and 6.”", "Ask: “Which is more, 14 or 18?” (18: 10 and 8 is more than 10 and 4)"],
    showcall="Hold up a 17 card and a cube tower. “What number is this? How do you know?” (17 has 10 and 7)",
    stems=["“I can see ___.”", "“I have made ___.”", "“___ has 10 and ___.”"],
    support="Give a ready ten tower so children add the ones to it.",
    resources="WRM Reception Summer Block 1 Step 3 slides and adult-led ideas (cityscape with number shapes, picture and numeral cards to 20, cubes for a story, number story books). Materials: interlocking cubes in 2 colors, numeral cards 14 to 20, picture cards, two ten frames, counters, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: hold a real feather and a real brick; say the pattern together.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: ten, and, more.", point="A number from 11 to 20 is 10 and some more.",
                       ell="Pre-teach: ten (hold up a ten tower), and (put the blue cubes with it), more (point to the extra cubes).",
                       student="“___ has 10 and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Pre-build a ten tower; the child adds the extra cubes.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count a tower of 12.",
            steps=["Point to the yellow cubes: 10.", "Count on the blue: 11, 12.", "Circle 12."],
            tools=[BU(12), TF(12)],
            point="12 is 10 and 2. The yellow tower is a ten, so we start at 10 and count on 2.", say="“How many more than 10? How do you know?”", ell="Frame: “12 has 10 and 2.”",
            tier2="Build it with real cubes.", watch="Circling 2. Response: “2 is the extra. The yellow cubes are 10. Count them too: 11, 12.”"),
        _gd(intro="In this problem we find 17.",
            steps=["Point to each card.", "Say each number.", "Circle 17."],
            tools=[{"k": "numbertrack", "from": 10, "to": 20, "marker": 17}],
            point="17 says seven-teen: it is 10 and 7. The 7 is the part we hear.", say="“Point to 17. How do you know it is 17?”", ell="Read each card aloud together.",
            tier2="Match the card to 17 on a number track.", watch="Circling 14. Response: “Seven-teen. Listen: seven. Find the card with the 7.”",
            stuck="Gate: if 10 and ___ for 11 to 13 is not secure, build those numbers first."),
    ],
    ido=[
        _gd(intro="In this problem we build 14.",
            steps=["Build a ten tower: 10 yellow.", "Add blue cubes: 11, 12, 13, 14.", "Say: “14 has 10 and 4.”"],
            tools=[BU(14), TF(14)],
            point="14 is 10 and 4. Build the ten first, so we can see the ten and count on 4.", say="“Build the ten first. Why? Then we start at 10 and count on.”", student="“14 has 10 and 4.”",
            ell="Point to the ten, then to each blue cube.", tier2="Give a ready ten tower.",
            watch="Building 4 cubes only. Response: “Four-teen has a ten in it. Where is the ten? Build it first.”"),
        _gd(intro="In this problem we build 18.",
            steps=["Build a ten tower.", "Count on with blue: 11 to 18.", "Count the blue cubes: 8.", "Say: “18 has 10 and 8.”"],
            tools=[BU(18), TF(18)],
            point="18 is 10 and 8. The yellow ten stays 10; the 8 blue cubes make 11 to 18.", say="“What do you notice? Where is the 10? Where is the 8?”", student="“18 has 10 and 8.”",
            ell="Frame: “I can see 18. It has 10 and 8.”", tier2="Count on with fingers: 10 fingers, then 8 more.",
            watch="Miscounting past 10. Response: “The yellow tower is 10. Touch each blue cube: 11, 12 ...”"),
    ],
    wedo=[
        _gd(intro="In this problem we match a picture to 16.",
            steps=["Look at the card: 16.", "Point to the full frame: 10.", "Count on the blue counters.", "Find 10 and 6."],
            tools=[TF(16)],
            point="Different pictures can show the same number. 10 and 6 is 16, so that picture matches.", say="“Which one is 16? How do you know?”", student="“16 has 10 and 6.”",
            ell="Forced choice: “10 and 6 or 10 and 9?”", tier2="Count each picture with a finger.",
            watch="Picking by the look. Response: “Find the full frame: 10. Count on the rest. Which one is 16?”"),
        _gd(intro="In this problem we build 17.",
            steps=["Build the ten tower.", "Add blue cubes to 17.", "Say: “17 has 10 and 7.”"],
            tools=[BU(17), TF(17)],
            point="17 is 10 and 7. Seven-teen tells us: a ten and 7 more.", say="“How many blue cubes? Why 7?”", student="“17 has 10 and 7.”",
            ell="Stress “seven-teen”.", tier2="Count on with a partner: one builds, one counts.",
            watch="Saying 71. Response: “Seven-teen means the ten and 7 more. Show me the ten. Show me the 7.”"),
        _gd(intro="In this problem we find cards that show 15.",
            steps=["Look at each card.", "Find the full ten.", "Count on: 11 to 15.", "Say: “They both show 15.”"],
            tools=[TF(15), BU(15)],
            point="15 can be shown in different ways. Each card has 10 and 5, so each card is 15.", say="“Which cards show 15? How do you know?”", student="“This card shows 10 and 5.”",
            ell="Frame: “They both have 10 and 5.”", tier2="Start with the tower and the numeral only.",
            watch="Thinking a different picture is a different number. Response: “Find the 10. Find the 5. Is it 15?”"),
        _gd(intro="In this problem we build 20.",
            steps=["Build a ten tower.", "Count on with blue to 20.", "Count the blue cubes: 10.", "Say: “20 has 10 and 10.”"],
            tools=[BU(20), TF(20)],
            point="20 is 10 and 10: 2 full tens.", say="“How many blue cubes? How do you know the blue tower is 10 too?”", student="“20 has 10 and 10.”",
            ell="Show 10 fingers, then 10 more.", tier2="Stand two ten towers side by side.",
            watch="Stopping at 19. Response: “Stand the towers side by side. Are they the same? Then blue is 10 too: 20.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count a tower of 15.",
            steps=["Point to the yellow cubes: 10.", "Count on the blue: 11 to 15.", "Circle 15."],
            tools=[BU(15), TF(15)],
            point="15 is 10 and 5. Start at the ten, count on the 5 blue cubes.", ell="Frame: “15 has 10 and 5.”", tier2="Build the tower with real cubes.",
            tell="“Start at 10.”", watch="Circling 14. Response: “Touch each blue cube. 11, 12, 13, 14, 15.”"),
        _gd(intro="In this problem we color 16 cubes.",
            steps=["Color the top row yellow: 10.", "Color 6 cubes blue.", "Say: “16 has 10 and 6.”"],
            tools=[BU(16), TF(16)],
            point="16 is 10 and 6. The yellow ten first, then 6 blue more.", ell="Frame: “16 has 10 and 6.”", tier2="Put real cubes on the picture first.",
            tell="“10 yellow, then 6 blue.”", watch="Coloring all 16 blue. Response: “Make the ten first: yellow. Then we can see 10 and 6.”"),
        _gd(intro="In this problem we match pictures to 14 and 19.",
            steps=["Point to the full frame: 10.", "Count on the blue counters.", "Draw a line to the number."],
            tools=[TF(19), TF(14)],
            point="★★ A full frame is 10. Count on the rest to find the number.", ell="Frame: “This has 10 and 9.”", tier2="Cover the full frame: “This is 10.”",
            tell="“The full frame is 10. Count on the rest.”", watch="Matching by the blue counters only. Response: “The full frame counts too: 10. Count on from 10.”"),
        _gd(intro="In this problem we draw 18 on two ten frames.",
            steps=["Fill the first frame: 10.", "Count on in the second: 11 to 18.", "Check: 10 and 8."],
            tools=[TF(18)],
            point="★★★ Build 18 as 10 and 8: fill the first frame, then 8 more.", ell="Frame: “18 has 10 and 8.”", tier2="Place counters first, then draw.",
            tell="“Fill the first frame first.”", watch="Drawing 8 counters only. Response: “Eight-teen has a ten in it. Where is the ten?”",
            reveals="Builds a teen number as a full ten and some more. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we color 16 cubes and say the number.",
            steps=["Color the first row: 10.", "Color 6 more.", "Say: “16 has 10 and 6.”"],
            tools=[BU(16), TF(16)],
            point="Build and describe 16 as 10 and 6; compare 14 and 18 by the ones after the ten.", reveals="Colors 10 and 6, says the stem, and says 18 is more than 14. Note who counts every cube from 1.",
            ell="Frame: “16 has 10 and ___.”", tier2="Allow real cubes.",
            watch="Coloring 6 cubes only. Note it; do not correct during the exit ticket."),
    ],
)
