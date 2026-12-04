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
        dict(stars=1, prompt="Color 10 cubes yellow. Color 9 cubes blue.", svg=stack(numcard(19, w=70, h=80, fs=52, fill="#e9ddff"), color_tower(19, s=36), gap=24, write=True),
             a="the first row of 10 yellow and 9 blue: 19"),
        dict(stars=2, prompt="Match each picture to its number.", svg=match([frames(19, s=46, gap=10, vertical=True), frames(14, s=46, gap=10, vertical=True)], [14, 19], gap=50, vgap=40),
             a="10 and 9 to 19; 10 and 4 to 14"),
        dict(stars=3, prompt="Draw counters to show 18.", svg=stack(numcard(18, w=90, h=104, fs=66, fill="#e9ddff"), empty_frames(s=56, vertical=True, write=False), gap=24, write=True),
             a="10 counters in the first frame and 8 in the second"),
    ],
    exit=[
        dict(wide=True, prompt="Color 16 cubes. Say: “16 has 10 and ___.”", svg=side(numcard(16, w=80, h=92, fs=60, fill="#e9ddff"), color_tower(20, s=44), gap=40, write=True), work="",
             a="10 cubes and 6 more: “16 has 10 and 6.”"),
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
    skip="Protect: count a tower and color 19. Leave matching (★★) and drawing 18 (★★★) until “10 and ___” is secure.",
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
        _gd(intro="In this problem we color 19 cubes.",
            steps=["Color the top row yellow: 10.", "Color 9 cubes blue.", "Say: “19 has 10 and 9.”"],
            tools=[BU(19), TF(19)],
            point="19 is 10 and 9. The yellow ten first, then 9 blue more, so we can see the ten.", ell="Frame: “19 has 10 and 9.”", tier2="Put real cubes on the picture first.",
            tell="“10 yellow, then 9 blue.”", watch="Coloring all 19 blue. Response: “Make the ten first: yellow. Then we can see 10 and 9.”"),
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


def _ten(n, how="tower"):
    k = n - 10
    if how == "tower":
        c = ["Build a tower of 10 yellow cubes. Say: “10.”", f"Add {k} blue cubes.", f"Count on from 10 to {n}."]
    else:
        c = ["Fill a ten frame with 10 counters. Say: “10.”", f"Put {k} more in a second ten frame.", f"Count on from 10 to {n}."]
    return _S(c, ["Point to the full ten: 10.", f"Point to 10 on a number track. Step on {k}: {n}."], f"“{n} has 10 and {k}.”",
              [TF(n), BU(n), {"k": "numbertrack", "from": 10, "to": 20, "marker": 10}])


_add26(L, {
    "prereq": [
        (None, None, _ten(12)),
        (None, None, _S(["Walk along a floor track from 10 to 20.", "Stop on 17. Say: “seventeen: 1 and 7.”"], ["Point to the number cards.", "Find the card with 1 then 7."],
                        "“17 is 10 and 7. We write 1 then 7.”", [{"k": "numbertrack", "from": 10, "to": 20, "marker": 17}, TF(17)])),
    ],
    "ido": [(None, None, _ten(14)), (None, None, _ten(18))],
    "wedo": [
        (None, None, _ten(16, "frame")),
        (None, None, _ten(17)),
        (None, None, _S(["Make 15 as a tower: 10 yellow and 5 blue.", "Make 15 on 2 ten frames: 10 and 5.", "Put them next to the card 15."],
                        ["Point to the 10 in each picture.", "Count on the 5: 11 to 15."], "“The card, the tower and the frames all show 10 and 5: 15.”", [TF(15), BU(15)])),
        (None, None, _ten(20)),
    ],
    "youdo": [
        (None, None, _ten(15)),
        (None, None, _ten(19)),
        (None, None, _S(["Make 19: a full ten frame and 9 more.", "Make 14: a full ten frame and 4 more.", "Put each next to its number."],
                        ["Point to the full ten in each picture.", "Count on the rest: 19 and 14."], "“10 and 9 is 19. 10 and 4 is 14.”", [TF(19), TF(14)])),
        (None, None, _ten(18, "frame")),
    ],
    "exit": [(None, None, _ten(16))],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the counters.", steps=["Touch each counter.", "Say one number for each.", "The last number is how many: 9."],
          point="A full ten frame is 10. 1 box is empty, so there are 9.", ell="Frame: “There are 9 counters.”", tier2="Put a finger on each counter as you count.",
          watch="Counting the empty box. Response: “Count only the counters.”", tools=[{"k": "tenframe", "count": 9}],
          support=_S(["Put 9 counters on a ten frame.", "Count them: 1 to 9.", "1 box is empty."], ["Point to each counter in the picture.", "Tick each one as you count."],
                     "“The last number tells how many: 9.”", [{"k": "tenframe", "count": 9}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.”", tier2="Hold a brick in one hand and a feather in the other.",
          watch="Circling the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a feather and a brick on a balance.", "The brick side goes down."], ["Point to the low side.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say the pattern: star, heart, heart, star, heart.", "Say what comes next: heart.", "Circle the heart."],
          point="The pattern is star, heart, heart, then it repeats. After star, heart comes heart.", ell="Say it together with a clap: star, heart, heart.",
          tier2="Make the pattern with cards.", watch="Circling the star. Response: “Star, heart, heart. How many hearts after each star?”",
          tools=[{"k": "patternmaker", "pattern": "ABB", "repeats": 1, "blanks": 1, "items": "shapes"}],
          support=_S(["Lay out star, heart, heart, star, heart cards.", "Say it. Put the next card: heart."], ["Ring each star, heart, heart.", "Draw what comes next."],
                     "“Star, heart, heart repeats. Next is heart.”", [{"k": "patternmaker", "pattern": "ABB", "repeats": 1, "blanks": 1, "items": "shapes"}])),
    _gd26(intro="In this box we find the longer ribbon.", steps=["Look at the 2 ribbons.", "Check the ends line up.", "Circle the longer one: the red ribbon."],
          point="Line up the ends. The longer ribbon goes further.", ell="Frame: “The red ribbon is longer.” Stretch arms for “longer”.", tier2="Lay 2 real ribbons side by side.",
          watch="Circling the shorter one. Response: “Which one goes further?”", tools=[{"k": "unitmeasure", "items": [{"name": "blue", "len": 5, "color": "blue"}, {"name": "red", "len": 9, "color": "red"}]}],
          support=_S(["Lay 2 real ribbons side by side.", "Line up the ends at one side.", "Point to the one that goes further."], ["Draw 2 lines from the same start.", "Circle the longer line."],
                     "“Line up the ends. The longer one goes further.”", [{"k": "unitmeasure", "items": [{"name": "blue", "len": 5, "color": "blue"}, {"name": "red", "len": 9, "color": "red"}]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_TT = lambda n: b.TF(10, n, frames=2)
_TW = lambda n: b.CT(10, n)
_TR = lambda n: b.NT(10, 20, marker=10, hide=[10 + n])
set_best(L, {
    "warm": [
        [b.TF(9), b.CM(9, "counter", "array"), b.RK(9)],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
        [b.PAT("ABB", repeats=1, blanks=1, items="shapes"), b.PAT("ABB", repeats=2, blanks=1, items="colors")],
        [b.UM(("blue", 5, "blue"), ("red", 9, "red")), b.ML(5, 9, mode="lengths"), b.CT(5, 9)],
    ],
    "prereq": [
        [_TW(2), _TT(2), b.NT(10, 20, marker=10, hide=[12])],
        [b.NT(10, 20, marker=17), b.NC(10, 20, order="shuffle"), _TT(7)],
    ],
    "ido": [
        [_TW(4), _TT(4), b.RK(14)],
        [_TW(8), _TT(8), b.RK(18)],
    ],
    "wedo": [
        [_TT(6), b.RK(16), _TR(6)],
        [_TW(7), _TT(7), b.RK(17)],
        [_TT(5), _TW(5), b.RK(15)],
        [_TW(10), _TT(10), b.RK(20)],
    ],
    "youdo": [
        [_TW(5), _TT(5), _TR(5)],
        [_TW(9), _TT(9), b.RK(19)],
        [_TT(9), _TT(4), b.RK(19)],
        [_TT(8), _TW(8), b.RK(18)],
    ],
    "exit": [
        [_TW(6), _TT(6), b.RK(16)],
    ],
})
_N = b.NT(10, 20, marker=10)
set_support_tools(L, {
    "warm": [(b.TF(9), b.CM(9, "counter", "array")), (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"])),
             (b.PAT("ABB", repeats=1, blanks=1, items="objects"), b.PAT("ABB", repeats=1, blanks=1, items="shapes")),
             (b.UM(("blue", 5, "blue"), ("red", 9, "red")), b.ML(5, 9, mode="lengths"))],
    "prereq": [(_TW(2), _N), (b.NT(10, 20, marker=17), b.NC(10, 20))],
    "ido": [(_TW(4), _N), (_TW(8), _N)],
    "wedo": [(_TT(6), _N), (_TW(7), _N), ([_TW(5), _TT(5)], b.NC(15, 15)), (_TW(10), _N)],
    "youdo": [(_TW(5), _N), (_TW(9), _N), ([_TT(9), _TT(4)], [_TT(9), _TT(4)]), (_TT(8), _N)],
    "exit": [(_TW(6), _N)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to what comes next.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the heart (on the right): star, heart, heart, star, heart, heart', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'shapes', 'blanks': 1, 'repeats': 1}),
        dict(mode='point', prompt='Point to the longer ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the red ribbon (at the bottom)', tool={'k': 'unitmeasure', 'items': [{'name': 'blue', 'len': 5, 'color': 'blue'}, {'name': 'red', 'len': 9, 'color': 'red'}]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[11, 12, 13], answer=12, correct_when='Points to or taps 12: 12 (10 and 2)', tool={'k': 'cube', 'towers': [10, 2]}),
        dict(mode='point', prompt='Point to 17.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to 17 (at the bottom)', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'marker': 17}),
    ],
    "ido": [
        dict(mode='build', prompt='Build a tower to match 14.', correct_when='Builds it: 10 yellow cubes and 4 blue cubes. “14 has 10 and 4.”', tool={'k': 'cube', 'towers': [10, 4]}),
        dict(mode='build', prompt='Build a tower to match 18.', correct_when='Builds it: 10 yellow cubes and 8 blue cubes. “18 has 10 and 8.”', tool={'k': 'cube', 'towers': [10, 8]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to show your answer.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top picture: 10 and 6 is 16', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
        dict(mode='build', prompt='Build a tower to match 17.', correct_when='Builds it: 10 yellow cubes and 7 blue cubes. “17 has 10 and 7.”', tool={'k': 'cube', 'towers': [10, 7]}),
        dict(mode='point', prompt='Point to the cards that show 15.', correct_when='Points to all three show 15: the numeral, the tower and the ten frames', tool={'k': 'tenframe', 'count': 10, 'count2': 5, 'frames': 2}),
        dict(mode='build', prompt='Build 20.', correct_when='Builds it: 10 yellow and 10 blue: “20 has 10 and 10.”', tool={'k': 'cube', 'towers': [10, 10]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'cube', 'towers': [10, 5]}),
        dict(mode='build', prompt='Build 10 yellow cubes and 9 blue cubes.', correct_when='Builds it: the first row of 10 yellow and 9 blue: 19', tool={'k': 'cube', 'towers': [10, 9]}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['10 and 9', '19'], ['10 and 4', '14']], correct_when='Moves or points each one to its match: 10 and 9 to 19; 10 and 4 to 14', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='build', prompt='Put counters to show 18.', correct_when='Builds it: 10 counters in the first frame and 8 in the second', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “16 has 10 and ___.”?', frame='16 has 10 and ___.', correct_when='Says it (or points while the adult says it): 10 cubes and 6 more: “16 has 10 and 6.”', tool={'k': 'cube', 'towers': [10, 6]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402


def _counted(pic, xs, labels, fs=26):
    """the picture with numbers under it (x centers xs); a None label is a dashed ? box: the step children do."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    for x, t in zip(xs, labels):
        if t is None:
            body += (f'<rect x="{x-18}" y="{h+6}" width="36" height="40" rx="8" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="7 5"/>'
                     f'<text x="{x}" y="{h+36}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
        else:
            body += f'<text x="{x}" y="{h+36}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">{t}</text>'
    return svg._svg(w, h + 52, body)


# decision 7: a partly worked We Do 1 (the I Do type): the tower of 16 is built; the ten is 10 and the count on is done to 15; children say the last number
_s = 48
add_problem(L, "wedo", dict(prompt="A tower of 10 yellow and 6 blue. Count on. How many cubes?",
                            svg=_counted(tower(16, s=_s, flat=True), [4 + 5 * _s] + [4 + (10 + i) * _s + _s / 2 for i in range(6)], ["10", "11", "12", "13", "14", "15", None]),
                            a="16. “16 has 10 and 6.”",
                            notes="Partly worked: the ten is 10 and the count on is done to 15. Children touch the last blue cube and say 16. "
                                  "SAY: 'The yellow cubes are 10. Count on: 11, 12, 13, 14, 15 ...' (16) All say: '16 has 10 and 6.'"),
            dict(intro="In this problem we finish the last step.", point="The yellow cubes are a ten: 10. Count on the blue cubes: 11 to 16. 16 has 10 and 6.",
                 steps=["Point to the yellow ten: 10.", "Read the count on: 11, 12, 13, 14, 15.", "Children touch the last cube and say 16."],
                 say="“The ten is 10. 11, 12, 13, 14, 15 ... What number comes next?”", student="“16 has 10 and 6.”",
                 ell="Frame: “___ has 10 and ___.”", tier2="Build the tower with real cubes: 10 yellow, then add blue ones.",
                 watch="Saying 6 (counts only the blue cubes). Response: “The yellow cubes count too: they are 10. 10 ... 11, 12, up to 16.”",
                 stuck="Reteach the prerequisite: count on from 10: walk along a floor track from 10 to 20, saying each number.",
                 tools=[TF(16), BU(16)]),
            _ten(16),
            best=[_TW(6), _TT(6), b.RK(16)], tools=(_TW(6), _N),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[15, 16, 17], answer=16,
                          correct_when='Shows 16 (the 16 card): “16 has 10 and 6.”', tool={'k': 'cube', 'towers': [10, 6]}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: count the cubes, circle the number (15, then 17 and 14 new)
def _cubes(n, cards_, at):
    k = n - 10
    prob = dict(stars=1, prompt="Count the cubes. Circle the number.", svg=stack(side(tower(n, s=20), gap=10), cards(cards_, w=84, h=96, fs=54, gap=26), gap=30, write=True), a=f"{n}")
    note = dict(intro=f"In this problem we count a tower of 10 and {k} more.", point=f"★ The yellow cubes are 10. Count on the blue cubes: {n}. {n} has 10 and {k}.",
                steps=["Point to the yellow ten: 10.", f"Count on the blue cubes to {n}.", f"Circle {n}."],
                tell="“The yellow cubes are 10. Count on.”", ell=f"Frame: “{n} has 10 and {k}.”", tier2="Build the tower with real cubes first.",
                watch=f"Circling a number that is 1 more or 1 less. Response: “Touch each blue cube as you count on from 10.”",
                stuck="Reteach the prerequisite: count on from 10: walk along a floor track from 10 to 20, saying each number.",
                tools=[TF(n), BU(n)])
    add_problem(L, "youdo", prob, note, _ten(n), best=[_TW(k), _TT(k), _TR(k)], tools=(_TW(k), _N),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=cards_, answer=n,
                              correct_when=f'Points to or taps {n}: {n}', tool={'k': 'cube', 'towers': [10, k]}),
                at=at)


_cubes(17, [16, 17, 18], 1)
_cubes(14, [13, 14, 15], 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_O = "Reteach the prerequisite: count on from 10: walk along a floor track from 10 to 20, saying each number."
_T = "Reteach the prerequisite: a ten: count 10 cubes and click them into a tower. Say: “This is 10.”"
fill_teacher(L, {
    "prereq": [(None, _T), (None, None)],
    "ido": [(None, _T), (None, _O)],
    "wedo": [(None, None), (None, _O), (None, _T), (None, "Reteach the prerequisite: the same number: match 5 counters to a 5 card, then 15 to a 15 card."), (None, _O)],
    "youdo": [(None, _O), (None, None), (None, None), (None, _T), (None, _O), (None, _T)],
    "exit": [("“Color 16 cubes. How many in the ten? How many more?”", _O)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Count the cubes. Circle the number." (all that fit beside the exit ticket)

L["np_numbers"] = [17, 18, 19, 20]      # picture fixes (4 Dec): Check B, We Do 2 and 4 and Extra Practice use 17 to 20: the card list has them all
