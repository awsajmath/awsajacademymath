"""Kindergarten · Make doubles.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 7 teaching slides, worksheet (hands, dice and ten
frames copied to make a double, match doubles to additions, draw on ten frames, base 10 to double 12), TA pre-teach
(number piece snap), true or false (the apples have doubled) and its Guide D teaching guide (Curriculum Hub).
Kindergarten support-block lesson: MAKE a double by copying a set (the same again), then count all; doubles to 10,
double 10 with two tens as the stretch. No × symbol and no word "times". Pictures are our own. Year build yb35."""
from defs._yb35 import (dice, vis, big, fr, frs, choices, TF, w4, domino, dbl_frame, hands, two_rows, wcount, wshape, wcmp, wtrack,
                        tens_ones, ringed, plates, match, arrow_pair, side, cstack, fin, N, guide, learn_guide, warm_guide,
                        CNT, TF10, wide3, BOX)
from defs._k_w09 import tfn
from defs._k_w11 import tower
from defs.k_number_bonds_to_10 import pw
import svg as _svgm
from defs._k_picfix import hand_pair, hands_row, dashbox


def hands(a, b, s=1.0):
    """picture fixes (4 Dec): a child's 2 hands from the approved hand set (finger order 1 index, 2 adds middle,
    3 adds ring, 4 adds little, 5 open hand); a fingers up on one hand, b on the other."""
    return hand_pair(a, b, s=146 * s)


def again_hands(n, s=1.0):
    """the same again, left for the child: one hand showing n and an empty dashed box where the other hand goes."""
    h = 146 * s
    return _svgm.side_by_side(hands_row([n], s=h, tones=["brown"], sides=["L"]), dashbox(h * 0.75, h, "?"), gap=10)


def again_box(p):
    """the same again, left for the child: picture p and an empty dashed box the same size to draw it again."""
    import re
    w = float(re.search(r'width="([\d.]+)"', p).group(1)); h = float(re.search(r'height="([\d.]+)"', p).group(1))
    return _svgm.side_by_side(p, dashbox(w, h, "?"), gap=14)

DS = lambda n="{B}", r="{B}": fr(f"Double {n} is {r}.")
AS = lambda n="{B}", r="{B}": fr(f"{n} + {n} = {r}")
TF2 = lambda n, cell=52: side(tfn(n, cell=cell), tfn(0, cell=cell, write=True), gap=36)     # copy the frame: draw the same
FING = lambda n: {"k": "fingers", "n": n}
DOT = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(7, 0, s=34))}{big("{B}")}', a="7", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (in the middle)"),
    wcmp("greater", [14, 19], 19),
    wtrack("What comes after 49?", [47, 48, 49, None], 50, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Make_doubles", warm_h=30, check_h=48,
    tools=["fingers", "dotcards", "tenframe", "counters", "bundles"],
    grade="Kindergarten",
    title="Make doubles",
    ican="I can make a double: the same group again, then count them all.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Summer Block 1 · Step 7",
    student_intro="In this lesson we will make doubles. We make the same group again. Then we count them all.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    prereq=[
        dict(q=f'Are the groups equal?{vis(plates([3, 2], "apple", s=26, r=48))}{choices(["Yes", "No"])}', a="No", slide="Are the 2 groups equal?"),
        dict(q=f'Count them all.{vis(ringed([2, 2], "counter", s=36))}{big("2 + 2 = {B}")}', a="4", slide="2 and 2. Count them all. 2 + 2 = ___"),
        dict(q=f'Count the fingers.{vis(hands(4, 3, s=0.5))}{big("{B}")}', a="7", slide="Count the fingers."),
    ],
    intro=dict(
        vocab=[("double", "the same group again, then count them all"), ("same", "equal: not more, not fewer"),
               ("in all", "all of them counted")],
        svg=arrow_pair(ringed([3], "apple", s=50), ringed([3, 3], "apple", s=50)),
        rule="To make a double, make the same group again. Count them all. Double 3 is 6.",
        stem="Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Make the same again. Complete.", svg=arrow_pair(hands(3, 0, s=0.55), hands(3, 3, s=0.55)),
             work=DS(3), a="Double 3 is 6."),
    ],
    wedo=[
        dict(prompt="Draw the same on the empty ten frame. Complete.", svg=TF2(4, cell=44),
             work=AS(4) + DS(4), a="Draw 4. 4 + 4 = 8. Double 4 is 8."),
        dict(prompt="Match each double to its addition.", svg=match(["Double 3", "Double 5", "Double 2"], ["5 + 5", "2 + 2", "3 + 3"]),
             work="", a="Double 3 → 3 + 3. Double 5 → 5 + 5. Double 2 → 2 + 2."),
        dict(prompt="Is it a double? Circle Yes or No.", svg=plates([4, 3], "cookie", s=34),
             work=choices(["Yes", "No"]) + fr("{B} and {B} are not the same."), a="No. 4 and 3 are not the same."),
        dict(prompt="Tamim says double 3 is 4. Circle True or False.", svg=ringed([3, 3], "star", s=48),
             work=TF + DS(3), a="False. Double 3 is 6."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Draw the same again in the box. Complete.", svg=arrow_pair(hands(2, 0, s=0.9), again_hands(2, s=0.9)),
             work=DS(2), a="Double 2 is 4."),
        dict(stars=1, prompt="Make the same again. Complete.", svg=arrow_pair(dice(4, s=26), dice(4, 4, s=26)),
             work=DS(4), a="Double 4 is 8."),
        dict(stars=1, prompt="Draw the same on the empty plate. Complete.", svg=plates([3, 0], "counter", s=36),
             work=DS(3), a="Draw 3. Double 3 is 6."),
        dict(stars=2, prompt="Match each double to its addition.", svg=match(["Double 1", "Double 4", "Double 6"], ["6 + 6", "1 + 1", "4 + 4"], w=128, mid=70, fs=26),
             work="", a="Double 1 → 1 + 1. Double 4 → 4 + 4. Double 6 → 6 + 6."),
        dict(stars=2, prompt="Draw the same on the empty ten frame. Complete.", svg=TF2(7, cell=52),
             work=DS(7), a="Draw 7. Double 7 is 14."),
        dict(stars=2, prompt="Write the same number in both boxes.", svg=dbl_frame(0, cell=50),
             work=fr("{B} + {B} = 8"), a="4 + 4 = 8"),
        dict(stars=3, prompt="Make the same again. Complete.", svg=arrow_pair(tens_ones(1, 0, s=15), tens_ones(2, 0, s=15)),
             work=DS(10), a="Double 10 is 20."),
        dict(stars=3, prompt="Joud doubles some cookies. Now there are 10. How many were there first?", svg=ringed([5, 5], "cookie", s=44),
             work=fr("Double {B} is 10."), a="5. Double 5 is 10."),
    ],
    exit=[
        dict(wide=True, prompt="Draw the same again in the box. Complete.", svg=arrow_pair(ringed([2], "star", s=44), again_box(ringed([2], "star", s=44))),
             work=DS(2), a="Double 2 is 4."),
        dict(wide=True, prompt="Draw the same on the empty ten frame. Complete.", svg=TF2(5, cell=48),
             work=AS(5) + DS(5), a="5 + 5 = 10. Double 5 is 10."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 7 · Make doubles"
L["guide_url"] = "https://drive.google.com/file/d/19AFRaNHEAGlC-OApvX6i5kNCktSycb9i/view"
L["guide"] = guide(
    one="A double is the same number twice: we make the same group again, then count them all: “Double ___ is ___.”",
    dnm="double means the SAME amount again (double 3 is 3 and 3 more, 6). It is not 1 more (double 3 is not 4) and not the digit twice (double 4 is not 44).",
    model="Two matching sets: hands, dominoes, two ten frames (fill one, copy it), plates of counters. Two tens rods for double 10.",
    avoid="The × symbol and the word “times”. Doubles past 10 before doubles to 10 are secure.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count to 100 (last week)"],
    checks=["Equal groups: 3 and 2 are not equal.", "Count 2 groups: 2 + 2 = 4.", "Count fingers on 2 hands: 7."],
    gate="if a child cannot add a small number to itself by counting all, build 3 + 3 and 5 + 5 with two ten frames before naming them doubles (instructional assistant pre-teach: number piece snap).",
    vocab=[("double", "the same group again, then count them all"), ("same", "equal: not more, not fewer"), ("in all", "all of them counted")],
    words=["“Make the same group again.”", "“How many in all now?”", "“Double ___ is ___. Say it with me.”", "“Is this a double? How do you know?”"],
    routine="Build it, copy it, count all, say “Double ___ is ___.” Choral, partner, on your own.",
    route=["Hands: 3 fingers, then the same again: double 3 is 6.", "Then (We Do) ten frames: fill one with 4, copy it on the other: double 4 is 8."],
    ido_watch=["<b>Adds 1 more</b> (double 3 is 4): “Double means the same again. Make another 3.”",
               "<b>Counts only one group</b>: “Count them all, both groups.”"],
    talk="Partner A builds a group of counters. Partner B makes the same again. Both say “Double ___ is ___.” Swap.",
    wedo_watch=["<b>Calls 4 and 3 a double</b>: match the cookies one to one: 1 is left over.", "<b>Agrees with Tamim</b>: “Count all the stars. Is it 4?”"],
    stuck="Use fingers: show the number on one hand, match it on the other hand, then count all.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, ten frames and dominoes on the tables. Read each problem aloud.",
    skip="Protect: copy the group, count all, “Double ___ is ___” for doubles to 5. Leave double 7, double 10 and Joud's cookies until doubles to 5 are secure.",
    exits=["Double 2 is 4. Shows: copies a group and counts all.", "5 + 5 = 10, double 5 is 10. Shows: builds a double on ten frames and links it to adding."],
    show="Show 6 apples, then 7 apples: “The apples have doubled. True or false?” (False: double 6 is 12.)",
    stems="“Double ___ is ___.” “___ + ___ = ___.” “It is a double because the groups are the same.”",
    support="Counters, two ten frames each, dominoes, tens rods and ones cubes, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count to 100"],
                             "Touch each counter once; trace each shape with a finger; find the numbers on a number track; count on along a hundred square from 47.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will make doubles: the same group again, then count them all.",
    point="A double is 2 equal groups: we make the same group again and count them all. 3 apples and the same again is 6, so double 3 is 6.",
    ell="Pre-teach 3 words with hands: show 3 fingers, then 3 on the other hand: “the same: a double”. Sweep both hands: “in all”.",
    student="“Double ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: build 3 cubes, copy them, join the towers and count. Then the picture, then the sentence.",
    watch="Students who say double 3 is 4. Response: “Is 4 the same group again? Make another 3.”")

fin(L, {
    "prereq": [
        N("In this problem we check if the groups are equal.", "Equal groups have the same number. 3 and 2 are not the same.",
          ["Count each plate: 3 and 2.", "Are they the same? No.", "Circle No."], "Forced choice: “equal or not equal?”",
          "Pair the apples one to one: 1 is left over.", "Circling Yes (both are plates). Response: “Count each plate. Same number?”",
          tools=[CNT(5)]),
        N("In this problem we count 2 groups.", "2 and 2 more is 4: we count them all.",
          ["Count the first group: 2.", "Keep counting: 3, 4.", "Write 4."], "Frame: “2 and 2 is 4.”",
          "Real counters: slide each one as you count.", "Writing 2. Response: “Count both groups.”", tools=[CNT(4)]),
        N("In this problem we count the fingers.", "A hand of 4 and 3 more: count on 5, 6, 7.",
          ["Count the first hand: 4.", "Count on: 5, 6, 7.", "Write 7."], "Students hold up the same fingers.",
          "Students show it on their own hands.", "Starting again at 1. Response: “This hand is 4. Count on.”",
          tools=[FING(7)], stuck="Gate: if adding 2 small groups is not secure, build 3 + 3 with two ten frames first."),
    ],
    "ido": [
        N("In this problem we make the same again with fingers.", "3 fingers and the same again: 3 and 3 is 6, so double 3 is 6.",
          ["Show 3 fingers.", "Show the same on the other hand: 3.", "Count them all: 6.", "Say “Double 3 is 6.”"],
          "Two hands side by side: “the same”.", "Students copy with their own hands, then count all.",
          "Showing 4 on the second hand. Response: “Is it the same as the first hand?”",
          say="“Make the same group again. How many in all?”", student="“Double 3 is 6.”", tools=[FING(6)]),
    ],
    "wedo": [
        N("In this problem we draw the same on a ten frame.", "4 and the same again: 4 + 4 = 8, double 4 is 8.",
          ["Count the frame: 4.", "Draw 4 on the empty frame.", "Count all: 8.", "Write 8 twice."],
          "Partners: A draws, B counts. Frame: “Double 4 is 8.”", "Real counters on two ten frames.",
          "Writing 44. Response: “Count all the counters.”", tools=[TF10(8)]),
        N("In this problem we match doubles to additions.", "Double 3 is 3 + 3: the same number added to itself.",
          ["Read the card: Double 3.", "Find the card with 3 and 3.", "Draw a line.", "Do the next card."],
          "Read each card aloud together.", "Build each double with cubes first.",
          "Matching Double 3 to 5 + 5. Response: “Double 3 has 3 and 3. Find it.”"),
        N("In this problem we check if it is a double.", "4 and 3 are not the same, so it is not a double.",
          ["Count each plate: 4 and 3.", "Are they the same? No.", "Circle No.", "Write 4 and 3."],
          "Frame: “4 and 3 are not the same.”", "Pair the cookies one to one: 1 is left.",
          "Circling Yes. Response: “Match them up. Is one left over?”", tools=[CNT(7)]),
        N("In this problem Tamim says double 3 is 4.", "Double 3 is 3 and the same again: 6, not 4. Tamim added only 1 more.",
          ["Count each group: 3 and 3.", "Count all: 6.", "Tamim said 4: circle False.", "Write 6."],
          "Thumbs down for false. Frame: “Tamim is wrong. Double 3 is 6.”", "Build 3 and 3 with cubes.",
          "Agreeing with Tamim. Response: “Is 4 the same group again?”", tools=[CNT(6)]),
    ],
    "youdo": [
        N("In this problem we double 2 with fingers.", "2 fingers and the same again: 4.",
          ["Count the fingers: 2.", "The same again: 2.", "Count all: 4. Write 4."], "Frame: “Double 2 is 4.”",
          "Show it on your own hands.", "Writing 3. Response: “Is it the same again?”",
          tell="“Count both hands.”", tools=[FING(4)]),
        N("In this problem we double 4 with dice.", "4 dots and 4 more: 8.",
          ["Count the dots on 1 die: 4.", "The same again: 4.", "Count all: 8. Write 8."], "Frame: “Double 4 is 8.”",
          "Counters on the dots.", "Writing 44. Response: “Count all the dots.”", tell="“Count both dice.”", tools=[{"k": "dice", "n": 2, "values": [4, 4]}]),
        N("In this problem we draw on the empty plate.", "3 on the plate, draw 3 more: 6.",
          ["Count the plate: 3.", "Draw 3 on the empty plate.", "Count all: 6. Write 6."], "Frame: “Double 3 is 6.”",
          "Put real counters on the plate first.", "Drawing 4. Response: “The same as the first plate?”",
          tell="“Draw the same number.”", tools=[CNT(6)]),
        N("In this problem we match doubles to additions.", "★★ A double is a number added to itself.",
          ["Read the card.", "Find the same number twice.", "Draw a line."], "Read each card aloud.",
          "Build each one with cubes.", "Matching Double 4 to 1 + 1. Response: “Double 4 has 4 and 4.”",
          tell="“Look for the same number twice.”"),
        N("In this problem we double 7 on ten frames.", "★★ 7 and 7 more: count on from 7 to 14.",
          ["Count the frame: 7.", "Draw 7 on the empty frame.", "Count on from 7: 14. Write 14."], "Frame: “Double 7 is 14.”",
          "Count on with a number track.", "Losing count past 10. Response: “Start at 7. Touch each one.”",
          tell="“Fill the top row first, then 2 more.”", tools=[TF10(14)]),
        N("In this problem we write the same number twice.", "★★ The same number in both boxes makes 8: 4 + 4 = 8 (an assessment format).",
          ["Share 8 counters into 2 rows the same.", "Each row has 4.", "Write 4 and 4."], "Frame: “4 + 4 = 8.”",
          "8 real counters: share them into 2 rows.", "Writing 5 + 3. Response: “Are 5 and 3 the same number?”",
          tell="“Both boxes have the same number.”", tools=[TF10(8)]),
        N("In this problem we double 10 with tens.", "★★★ 1 ten and the same again is 2 tens: 20.",
          ["Count the ten: 10.", "The same again: 10.", "Count in tens: 10, 20. Write 20."], "Frame: “Double 10 is 20.”",
          "Two ten frames full: count 10, 20.", "Writing 11. Response: “The same again is another ten.”",
          tell="“Count in tens.”", reveals="Doubles past 10 with tens. Skip if overloaded.", tools=[{"k": "bundles", "tens": 2, "ones": 0}]),
        N("In this problem Joud doubles some cookies.", "★★★ 10 now is double 5: 5 and 5 make 10.",
          ["Look at the 2 rings: they are the same.", "Count 1 ring: 5.", "Write 5."], "Frame: “Double 5 is 10.”",
          "Share 10 real counters into 2 rows the same.", "Writing 10 or 20. Response: “How many in 1 ring?”",
          tell="“Count 1 ring.”", reveals="Works back from a double. Skip if overloaded.", tools=[CNT(10, 5)]),
    ],
    "exit": [
        N("In this problem we double 2 stars.", "Copy the group and count all: 4.", ["Count the stars: 2.", "The same again: 2.", "Count all: 4."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 3 (1 more). Note it for tomorrow.",
          reveals="4. Students who write 3 add 1 more, not the same again.", tools=[{"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "stars"}]),
        N("In this problem we draw double 5.", "Draw the same on the empty frame: 10.", ["Count the frame: 5.", "Draw 5.", "Count all: 10."],
          "Read the sentences aloud.", "Allow counters; no prompting.", "Writing 55 or 6. Note it for tomorrow.",
          reveals="10 and 10. Builds a double and links it to adding.", tools=[TF10(10)]),
    ],
})
wide3(L)

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _dbl(n, tool=None, draw=False):
    """Support: make double n (copy the group, count all)."""
    return dict(concrete=[f"Build a tower of {n} cubes.", f"Build the same tower again: {n}.", f"Join them and count all: {2 * n}."],
                visual=[f"Draw {n} dots in a ten frame.", f"Draw the same {n} dots in a second frame." if draw else f"Draw the same {n} dots again under them.",
                        f"Count all the dots: {2 * n}."],
                say=f"“Double means the same group again. {n} and {n} more is {2 * n}. Double {n} is {2 * n}.”",
                tools=[tool or {"k": "equalgroups", "groups": 2, "each": n, "total": 2 * n, "item": "cubes"}, DOT(n, n) if n <= 5 else TF10(2 * n)])


def _match(pairs):
    return dict(concrete=["Build each double with 2 towers of cubes.", "Say it: “Double " + str(pairs[0]) + " is " + str(pairs[0]) + " and " + str(pairs[0]) + ".”",
                          "Put each tower pair next to its addition card."],
                visual=["Read the double card.", "Find the card with the same number twice.", "Draw the line."],
                say="“Double " + str(pairs[0]) + " means " + str(pairs[0]) + " + " + str(pairs[0]) + ": the same number added to itself.”",
                tools=[DOT(p, p) if p <= 5 else TF10(2 * p) for p in pairs])


_SUP = {
    "prereq": [dict(concrete=["Put 3 counters on one plate and 2 on another.", "Match them one to one.", "1 is left over: not equal."],
                    visual=["Draw lines from each apple to one on the other plate.", "1 apple has no partner."], say="“Equal means the same number. 3 and 2 are not equal.”",
                    tools=[{"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}, {"kind": "apple", "n": 2, "color": "green"}]}]),
               dict(concrete=["Put 2 counters in one ring and 2 in another.", "Count them all: 1, 2, 3, 4."], visual=["Draw 2 dots and 2 dots.", "Count all: 4."],
                    say="“2 and 2 more is 4.”", tools=[DOT(2, 2)]),
               dict(concrete=["Hold up 4 fingers on one hand and 3 on the other.", "Say 4, then count on: 5, 6, 7."], visual=["Draw 4 dots and 3 dots.", "Count on from 4: 7."],
                    say="“This hand is 4. Count on: 5, 6, 7.”", tools=[FING(7)])],
    "ido": [_dbl(3, FING(6))],
    "wedo": [_dbl(4, TF10(8), draw=True), _match([3, 5, 2]),
             dict(concrete=["Put 4 cookies on one plate and 3 on the other.", "Match them one to one.", "1 is left over: not the same."],
                  visual=["Draw lines between partners.", "1 cookie has no partner: not a double."], say="“A double has the same number twice. 4 and 3 are not the same.”",
                  tools=[DOT(4, 3)]),
             dict(concrete=["Build 3 cubes and the same again: 3.", "Count all: 6.", "Tamim said 4: that is only 1 more."], visual=["Draw 3 dots and 3 dots.", "Count all: 6, not 4."],
                  say="“Double 3 is 3 and 3 more: 6. Tamim is wrong.”", tools=[DOT(3, 3)])],
    "youdo": [_dbl(2, FING(4)), _dbl(4, {"k": "dice", "n": 2, "values": [4, 4]}), _dbl(3, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}),
              _match([1, 4, 6]), _dbl(7, TF10(14), draw=True),
              dict(concrete=["Take 8 counters.", "Share them into 2 rows, one each in turn.", "Each row has 4: 4 + 4 = 8."],
                   visual=["Draw 8 dots in 2 rows, one at a time.", "Count 1 row: 4."], say="“The same number twice makes 8: 4 and 4.”",
                   tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "counters"}, TF10(8)]),
              dict(concrete=["Show 1 rod of 10.", "Show the same again: another rod.", "Count in tens: 10, 20."], visual=["Draw 2 sticks.", "Write 10, 20 under them."],
                   say="“Double 10 is 10 and 10 more: 20.”", tools=[{"k": "bundles", "tens": 2, "ones": 0}]),
              dict(concrete=["Take 10 counters.", "Share them into 2 rings, the same in each.", "Count 1 ring: 5."], visual=["Draw 10 dots in 2 rings of 5.", "1 ring is what Joud had first: 5."],
                   say="“10 is double 5. So Joud had 5 first.”", tools=[{"k": "equalgroups", "groups": 2, "each": 5, "total": 10, "item": "cookies"}])],
    "exit": [_dbl(2, {"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "stars"}), _dbl(5, TF10(10), draw=True)],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 7 cubes.", steps=["Start at the bottom.", "Touch each cube: 1 to 7.", "Write 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 cubes.”", tier2="Build the same tower with real cubes.",
        watch="Skipping a cube. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "cube", "n": 7}],
        support=dict(concrete=["Build a tower of 7 cubes.", "Take off 1 cube at a time and count."], visual=["Put a dot on each cube.", "Count the dots: 7."],
                     say="“The last number tells how many: 7.”", tools=[TF10(7)])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace a real triangle block.",
        watch="Circling the square. Say: “Count the sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        support=dict(concrete=["Give a circle, triangle and square block.", "Trace each side and count."], visual=["Put a dot on each side.", "3 dots: the triangle."],
                     say="“A triangle has 3 sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we find the greater number: 14 or 19.", steps=["Find 14 and 19 on a track.", "The one further on is greater.", "Circle 19."],
        point="19 comes after 14 when we count, so 19 is greater.", ell="Frame: “19 is greater than 14.”", tier2="Count on a 0 to 20 track with a finger.",
        watch="Circling 14. Say: “Which do we say later?”", tools=[{"k": "compare", "a": 14, "b": 19}],
        support=dict(concrete=["Build towers of 14 and 19 cubes.", "Stand them side by side: 19 is taller."], visual=["Draw a track 10 to 20.", "Ring 14 and 19. 19 is further along."],
                     say="“19 has more. 19 is greater than 14.”", tools=[{"k": "compare", "a": 14, "b": 19}, {"k": "numbertrack", "from": 10, "to": 20}])),
    _gd(intro="In this box we find what comes after 49.", steps=["Say 47, 48, 49.", "Say the next number: 50.", "Write 50."],
        point="After 49 the tens change: 4 tens and 9 ones, then 5 tens.", ell="Frame: “After 49 comes 50.”", tier2="Count on a hundred square from 47.",
        watch="Writing 410 or 40. Say: “After 9 ones we make a new ten: 50.”", tools=[{"k": "numbertrack", "from": 47, "to": 50, "hide": [50]}],
        support=dict(concrete=["Build 49: 4 rods and 9 cubes.", "Add 1 cube: 10 cubes make a new rod.", "Now 5 rods: 50."],
                     visual=["Find 49 on a hundred square.", "The next square starts a new row: 50."], say="“49 and 1 more is 50. The ones make a new ten.”",
                     tools=[{"k": "bundles", "tens": 4, "ones": 9}, {"k": "hundred", "shade": [49, 50]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A double is the same group again: two cube towers the same height (the lesson's hands-on model), the ten frame in two
# colours (a and a), and the domino dot card or part-whole with two equal parts. Warm-ups: their own skill.
from lessons import set_best, set_support_tools  # noqa: E402
TW = lambda a: {"k": "cube", "towers": [a, a]}
TF = lambda a: dict({"k": "tenframe", "count": a, "count2": a}, **({"frames": 2} if 2 * a > 10 else {}))
DOM = lambda a: {"k": "dotcards", "n": 2 * a, "layout": "domino", "parts": [a, a]}
PWD = lambda a: {"k": "partwhole", "whole": "?", "parts": [a, a], "answer": 2 * a}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "compare", "a": 14, "b": 19}, {"k": "cube", "towers": [14, 19]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 19}],
        [{"k": "hundred", "end": 100, "shade": [49], "hide": [50], "window": [41, 60]}, {"k": "bundles", "tens": 4, "ones": 9}, {"k": "numbertrack", "from": 45, "to": 52, "hide": [50], "marker": 49}],
    ],
    "prereq": [
        [{"k": "matchline", "a": 3, "b": 2, "kind_a": "apple", "kind_b": "apple", "spread": "even"}, {"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}, {"kind": "apple", "n": 2, "color": "green"}]}, {"k": "cube", "towers": [3, 2]}],
        [DOM(2), {"k": "counters", "n": 4, "rows": 2}, PWD(2)],
        [{"k": "fingers", "n": 7}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 4}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [4, 3]}],
    ],
    "ido": [[TW(3), TF(3), {"k": "fingers", "n": 6}]],
    "wedo": [
        [TF(4), TW(4), DOM(4)],
        [DOM(3), DOM(5), TW(2)],
        [{"k": "matchline", "a": 4, "b": 3, "kind_a": "cookie", "kind_b": "cookie", "spread": "even"}, {"k": "dotcards", "n": 7, "layout": "domino", "parts": [4, 3]}, {"k": "cube", "towers": [4, 3]}],
        [TW(3), DOM(3), {"k": "numberline", "from": 0, "to": 6, "marks": [4, {"at": 6, "show": "?", "answer": 6}], "jumps": [[0, 3, "+3"], [3, 6, "+3"]]}],
    ],
    "youdo": [
        [TW(2), {"k": "fingers", "n": 4}, DOM(2)],
        [{"k": "dice", "n": 2, "values": [4, 4]}, TW(4), TF(4)],
        [{"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6, "item": "counters"}, TW(3), DOM(3)],
        [DOM(1), DOM(4), DOM(6)],
        [TF(7), TW(7), {"k": "rekenrek", "beads": 20, "show": 14}],
        [TF(4), {"k": "partwhole", "whole": 8, "parts": ["?", "?"], "answers": [4, 4]}, TW(4)],
        [{"k": "bundles", "tens": 2, "ones": 0}, {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}, {"k": "rod", "n": 2}],
        [{"k": "equalgroups", "groups": 2, "each": "?", "total": 10, "answer": 5, "item": "cookies"}, {"k": "partwhole", "whole": 10, "parts": ["?", "?"], "answers": [5, 5]}, TF(5)],
    ],
    "exit": [
        [TW(2), {"k": "equalgroups", "groups": 2, "each": 2, "total": "?", "answer": 4, "item": "stars"}, DOM(2)],
        [TF(5), TW(5), {"k": "fingers", "n": 10}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 7}, {"k": "countmat", "n": 7, "kind": "cube", "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}),
        ({"k": "cube", "towers": [14, 19]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 19}),
        ({"k": "bundles", "tens": 4, "ones": 9}, {"k": "hundred", "end": 100, "shade": [49, 50], "window": [41, 60]}),
    ],
    "prereq": [({"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}, {"kind": "apple", "n": 2, "color": "green"}]}, {"k": "matchline", "a": 3, "b": 2, "kind_a": "apple", "kind_b": "apple", "spread": "even"}),
               ({"k": "counters", "n": 4, "rows": 2}, DOM(2)),
               ({"k": "fingers", "n": 7}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [4, 3]})],
    "ido": [(TW(3), TF(3))],
    "wedo": [(TW(4), TF(4)), (TW(3), DOM(3)),
             ({"k": "counters", "n": 7, "rows": 4}, {"k": "matchline", "a": 4, "b": 3, "kind_a": "cookie", "kind_b": "cookie", "spread": "even"}),
             (TW(3), DOM(3))],
    "youdo": [(TW(2), TF(2)), (TW(4), TF(4)), (TW(3), TF(3)), (TW(1), DOM(1)), (TW(7), TF(7)),
              ({"k": "counters", "n": 8, "rows": 4}, TF(4)), ({"k": "rod", "n": 2}, {"k": "bundles", "tens": 2, "ones": 0}),
              ({"k": "counters", "n": 10, "rows": 5}, {"k": "equalgroups", "groups": 2, "each": "?", "total": 10, "answer": 5, "item": "cookies"})],
    "exit": [(TW(2), TF(2)), (TW(5), TF(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 19], answer=19, correct_when='Points to or taps 19: 19', tool={'k': 'compare', 'a': 14, 'b': 19}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[49, 50, 51], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'hundred', 'end': 100, 'shade': [49], 'hide': [50], 'window': [41, 60]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'matchline', 'a': 3, 'b': 2, 'kind_a': 'apple', 'kind_b': 'apple', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many fingers with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'fingers', 'n': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): Double 3 is 6.', tool={'k': 'cube', 'towers': [3, 3]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the answer.', frame='4 + 4 = ___.', correct_when='Says it (or points while the adult says it): Draw 4. 4 + 4 = 8. Double 4 is 8.', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['Double 3', '3 + 3'], ['Double 5', '5 + 5'], ['Double 2', '2 + 2']], correct_when='Moves or points each one to its match: Double 3 to 3 + 3; Double 5 to 5 + 5; Double 2 to 2 + 2', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a double?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 4 and 3 are not the same.', tool={'k': 'matchline', 'a': 4, 'b': 3, 'kind_a': 'cookie', 'kind_b': 'cookie', 'spread': 'even'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tamim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Double 3 is 6.', tool={'k': 'cube', 'towers': [3, 3]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Double 2 is 4.', tool={'k': 'cube', 'towers': [2, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): Double 4 is 8.', tool={'k': 'dice', 'n': 2, 'values': [4, 4]}),
        dict(mode='say', prompt='Say the answer.', frame='Double 3 is ___.', correct_when='Says it (or points while the adult says it): Draw 3. Double 3 is 6.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': '?', 'answer': 6, 'item': 'counters'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['Double 1', '1 + 1'], ['Double 4', '4 + 4'], ['Double 6', '6 + 6']], correct_when='Moves or points each one to its match: Double 1 to 1 + 1; Double 4 to 4 + 4; Double 6 to 6 + 6', tool={'k': 'dotcards', 'n': 2, 'layout': 'domino', 'parts': [1, 1]}),
        dict(mode='say', prompt='Say the answer.', frame='Double 7 is ___.', correct_when='Says it (or points while the adult says it): Draw 7. Double 7 is 14.', tool={'k': 'tenframe', 'count': 7, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 4 + 4 = 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: Double 10 is 20.', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many were with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. Double 5 is 10.', tool={'k': 'equalgroups', 'groups': 2, 'each': '?', 'total': 10, 'answer': 5, 'item': 'cookies'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Double 2 is 4.', tool={'k': 'cube', 'towers': [2, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 5 + 5 = 10. Double 5 is 10.', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
    ],
})
