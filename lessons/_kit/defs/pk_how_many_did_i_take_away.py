"""PK4 · How many did I take away (WRM Reception Summer Block 2 Step 4).
Sources: the teaching slides (first there were 10 shells; some were taken; now there are 5: use counters to help us,
5 shells were taken away; first 8 pieces of fruit, now 3: 5 were taken away), the step page (notes and guidance, key
questions, sentence stems "First there were ___. Now there are ___. ___ were taken away." "I took away ___."; adult-led
learning: The Shopping Basket with cube towers, a train and a station, small-world stories in pairs with numeral cards,
Ten Little Ducks) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_a import side, stack, caption, numcard
from defs._pk_b7 import (wb, V, finish, attach, warm_guide, gdict, _gd, tf, cards, group, panel, story, arrow)

TF = lambda n: {"k": "tenframe", "count": n}
NT = lambda m=None, **k: {"k": "numbertrack", "from": 10, "to": 0, **({"marker": m} if m is not None else {}), **k}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}
NOW = lambda n: caption(numcard(n, w=96, h=112, fs=70, fill="#e6f4ea"), "now", fs=28)
FIRST = lambda n: caption(numcard(n, w=96, h=112, fs=70, fill="#fff3c4"), "first", fs=28)


def _fn(kind, a, b, s=52, per=5):
    """first a, now b: two panels."""
    return story(panel(group(kind, a, s=s, per=per), "First"), panel(group(kind, b, s=s, per=per), "Now"))


L = dict(
    id="PK_How_many_did_I_take_away", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack", "cube"],
    grade="PK4",
    title="How many did I take away",
    ican="I can find how many were taken away.",
    ccss="K.OA.A.1, K.OA.A.2",
    wrm="WRM Reception · Summer Block 2 · Step 4",
    warm_domains=["Number", "Length", "3-D shapes", "Counting to 30"],
    prereq=[
        dict(q=f'First 7. Take away 3. Circle how many are left.{V(stack(tf(4, 0, 3, s=64), cards([3, 4, 7], w=84, h=96, fs=56, gap=30), gap=36))}',
             a="4 (in the middle)", slide="First 7. Take away 3. Circle how many are left."),
        dict(q=f'Count the shells. Circle how many.{V(stack(group("shell", 10, s=56, per=5), cards([9, 10, 8], w=84, h=96, fs=56, gap=30), gap=30))}',
             a="10 (in the middle)", slide="Count the shells. Circle how many."),
    ],
    intro=dict(
        vocab=[("taken away", "moved out: gone"), ("now", "what is still there"), ("missing", "the part we do not know")],
        svg=side(tf(10, s=44), arrow(70, 40), tf(5, 0, 5, s=44), gap=24),
        rule="Count the ones that went. That is how many were taken away.",
        stem="First there were ___. Now there are ___. ___ were taken away.",
    ),
    ido=[
        dict(prompt="First Ali had 10 shells. Now there are 5. How many were taken away?", svg=side(FIRST(10), tf(5, 0, 5, s=64), NOW(5), gap=36),
             a="5. “5 shells were taken away.”",
             notes="Build 10 on the ten frame: 'First there were 10 shells.' Show the card: 'Now there are 5.' Take counters off until 5 are left. "
                   "Count the counters you took off: '1, 2, 3, 4, 5.' All say: 'First 10. Now 5. 5 were taken away.'"),
        dict(prompt="First Sara had 8 pieces of fruit. Now there are 3. How many were taken away?", svg=side(FIRST(8), tf(3, 0, 5, s=64), NOW(3), gap=36),
             a="5. “5 were taken away.”",
             notes="Build 8. 'Now there are 3.' Take counters off one at a time until the frame shows 3. "
                   "Line up the counters taken off and count them: 5. SAY: 'These were taken away.'"),
    ],
    wedo=[
        dict(prompt="First 6 cubes. Now 4. How many were taken away?", svg=side(FIRST(6), tf(4, 0, 2, s=64), NOW(4), gap=36),
             a="2",
             notes="A child builds a tower of 6 cubes. Take cubes off until the tower is 4. ASK: 'How many cubes did I take away?' (2) "
                   "Frame: 'I took away 2.'"),
        dict(prompt="First 9. Now 7. How many were taken away?", svg=side(FIRST(9), tf(7, 0, 2, s=64), NOW(7), gap=36),
             a="2",
             notes="Build 9 on the frame. Take off counters until 7 are left. Count the ones taken off: 2. "
                   "ASK: 'How do you know?'"),
        dict(prompt="The train: first 8 children at the station. Now 5. How many got on?", svg=_fn("child", 8, 5, s=50, per=4),
             a="3 got on the train",
             notes="8 children wait at the station. The others close their eyes; 3 children get on the train and leave. "
                   "'Now there are 5 at the station.' ASK: 'How many have gone?' Count on from 5 to 8: 3."),
        dict(prompt="First 4 ducks. Now 1. How many swam away?", svg=_fn("duck", 4, 1, s=60, per=2),
             a="3 swam away",
             notes="Sing Ten Little Ducks with 4 ducks. 'Now there is 1.' Build 4, take away to 1. Count the ducks taken away: 3. "
                   "Frame: '3 were taken away.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the empty circles. Circle how many were taken away.", svg=stack(tf(6, 0, 2, s=72), cards([2, 6, 8], w=90, h=104, fs=62, gap=40), gap=36, write=True),
             a="2 (on the left)"),
        dict(stars=1, prompt="First 5 apples. Now 3. Circle how many were taken away.", svg=stack(side(panel(group("apple", 5, s=64, per=3), "First"), panel(group("apple", 3, s=64, per=3), "Now"), gap=30), cards([3, 2, 5], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="2 (in the middle)"),
        dict(stars=2, prompt="First 8. Now there are 6. Draw an X on the ones taken away.",
             # picture fixes (4 Dec): say and show the first amount, so the frame of 8 is "first" and 6 is "now"
             svg=side(FIRST(8), tf(8, s=60), NOW(6), gap=24),
             a="X on 2 counters: 2 were taken away"),
        dict(stars=3, prompt="First 10 fish. Now 4. Circle how many were taken away.", svg=stack(panel(group("fish", 10, s=50, per=5), "First"), panel(group("fish", 4, s=50, per=4), "Now"), cards([4, 6, 10], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="6 (in the middle)"),
    ],
    exit=[
        dict(wide=True, prompt="First 5. Now 2. Circle how many were taken away.", svg=stack(side(FIRST(5), tf(2, 0, 3, s=70), NOW(2), gap=40), cards([2, 3, 5], w=90, h=104, fs=62, gap=50), gap=24), work="",
             a="3 were taken away. Then: first 8, now 6: 2 were taken away"),
    ],
)

finish(L, [
    wb("count9", "fluency"),
    wb("longer", "last term"),
    wb("cylinder", "last month"),
    wb("after20", "last week"),
], "In this lesson we will find how many were taken away.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 2 · Step 4 · How many did I take away"
L["guide_url"] = "https://drive.google.com/file/d/1C7bjLStybNggNznSWkUEelKucYPQ2LmO/view"
L["guide"] = gdict(
    one="When we know how many there were first and how many are left, we can find how many were taken away: “First there were ___. Now there are ___. ___ were taken away.”",
    dnm="the question has changed: not how many are left, but how many were taken away.",
    model="Build the start on a ten frame, take counters off until it matches “now”, then count the counters taken off.",
    avoid="The − sign, the word “minus” and written number sentences. Objects and stories only, within 10.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 9 counters (fluency), the longer ribbon (length), the cylinder (3-D shapes), after 20 (counting to 30).",
    check=["First 7, take away 3: how many are left?", "Count 10 shells: how many did we start with?"],
    gate="children must answer “how many are left?” (Step 3) before “how many were taken away?”. The question is turned around.",
    words=[("taken away", "moved out: gone"), ("now", "what is still there"), ("missing", "the part we do not know")],
    tw=["“How many were there first?”", "“How many are there now?”", "“How many were taken away? How do you know?”", "“Build the start, then take some off until it looks like now.”"],
    routine="Build the start, take away, match “now”, count what went.",
    ido=["10 shells, now 5: take off to 5, count what went: 5.", "8 pieces of fruit, now 3: 5 were taken away."],
    ido_watch=("Says how many are left, not taken", "“That is how many stayed. How many went away?”"),
    wedo="6 cubes to 4, 9 to 7, children leaving the station on a train, Ten Little Ducks.",
    wedo_watch=("Guesses without matching “now”", "“Take off one at a time. Does it look like now yet?”"),
    youdo="Read each prompt aloud. Ten frames and two colors of counters on the tables. Children build the start, take away to “now”, then circle.",
    skip="Protect: count the empty circles and first 5, now 3. Leave the X (★★) and the fish (★★★) until “taken away” is secure.",
    exit_items=["First 5, now 2: “3 were taken away.”", "First 8, now 6: “2 were taken away. How do you know?”"],
    showcall="Build 6 on a ten frame. Cover it, then show 4. “First 6, now 4. How many did I take away?”",
    stems=["“First there were ___.”", "“Now there are ___.”", "“___ were taken away.”", "“I took away ___.”"],
    support="Act it live: hide some in your hand, show the rest, then open your hand to count what was taken.",
    resources="WRM Reception Summer Block 2 Step 4 slides and adult-led ideas (The Shopping Basket with cube towers, a train and a station, small-world stories in pairs, Ten Little Ducks). Materials: ten frames, two-color counters, cubes, shells, toy ducks, numeral cards, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; lay real ribbons side by side; hold real 3-D shapes.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: taken away, now, missing.", point="Count the ones that went: that is how many were taken away.",
                       ell="Pre-teach: taken away (push counters off), now (point to the ones left), missing (cover the part: we do not know it).",
                       student="“First there were ___. Now there are ___. ___ were taken away.” Rehearse: choral, partner, on your own.",
                       tier2="Use small numbers first (start 4, now 1).")
attach(L,
    prereq=[
        _gd(intro="In this problem we find how many are left.",
            steps=["Count the red: 4.", "The empty circles were taken away.", "Circle 4."],
            tools=[TF(7), NT(7)],
            point="Take away and the group gets smaller: 7 take away 3 leaves 4.", say="“First 7, take away 3. How many left? How do you know?”", ell="Frame: “4 are left.”",
            tier2="Use real counters.", watch="Circling 3. Response: “3 went away. We want the ones that stayed. Count them.”"),
        _gd(intro="In this problem we count the shells.",
            steps=["Touch each shell once.", "Count the rows of 5.", "Circle 10."],
            tools=[CT(10), TF(10)],
            point="Count the start amount: one touch each. We need to know how many there were first.", say="“How many did we start with? How do you know?”", ell="Frame: “There are 10 shells.”",
            tier2="Put a counter on each shell.", watch="Circling 9. Response: “Touch each one. Put a counter on it.”",
            stuck="Gate: if “how many are left” is not secure, go back to Step 3 first."),
    ],
    ido=[
        _gd(intro="In this problem we find how many shells were taken away.",
            steps=["Build 10: first.", "Take off counters until 5 are left.", "Count the ones taken off: 5.", "Say the story."],
            tools=[TF(10), NT(10)],
            point="We know first (10) and now (5). The empty circles show the ones that went: 5.", say="“How many were taken away? How do you know?”", student="“5 were taken away.”",
            ell="Point to the empty circles: “taken away.”", tier2="Use two colors: one for now, one for taken.",
            watch="Saying 5 because 5 are left. Response: “5 are left. Here the answer is also 5. Count the empty ones that went.”"),
        _gd(intro="In this problem we find how much fruit was taken away.",
            steps=["Build 8.", "Take off counters until 3 are left.", "Line up the ones taken off.", "Count them: 5."],
            tools=[TF(8), NT(8)],
            point="8 to 3: 5 were taken away. The ones that went plus the ones left make the 8 we had.", say="“How many were taken away? How do you know?”", student="“I took away 5.”",
            ell="Frame: “First 8. Now 3. 5 were taken away.”", tier2="Take off one counter at a time.",
            watch="Saying 3. Response: “3 is now, the ones left. How many went?”"),
    ],
    wedo=[
        _gd(intro="In this problem we find how many cubes were taken away.",
            steps=["Build a tower of 6.", "Take cubes off until it is 4.", "Count the cubes taken: 2."],
            tools=[TF(6), {"k": "cube", "n": 6}],
            point="6 to 4: 2 came off. Taking away makes the tower smaller.", say="“How many did I take away? How do you know?”", student="“I took away 2.”",
            ell="Frame: “I took away ___.”", tier2="Use real cubes.",
            watch="Saying 4. Response: “4 is now. How many came off? Count them.”"),
        _gd(intro="In this problem we find how many were taken away from 9.",
            steps=["Build 9.", "Take off until 7 are left.", "Count the ones taken off: 2."],
            tools=[TF(9), NT(9)],
            point="9 to 7: count back 8, 7. Two numbers, so 2 were taken away.", say="“How many were taken away? How do you know?”", student="“2 were taken away.”",
            ell="Choral: first, now, taken away.", tier2="Count back from 9 to 7 on fingers.",
            watch="Taking off too many. Response: “Stop when there are 7 left, like now.”"),
        _gd(intro="In this problem we find how many children got on the train.",
            steps=["Count first: 8.", "Count now: 5.", "Count on from 5 to 8: 3."],
            tools=[TF(8), NT(8)],
            point="Find the missing part in a story: 8 were there, 5 are left, so 3 got on the train.", say="“How many have gone? How do you know?”", student="“3 got on the train.”",
            ell="Act it out with chairs.", tier2="Children who leave stand to one side.",
            watch="Saying 5. Response: “5 are still here. How many went? Count the ones standing to the side.”"),
        _gd(intro="In this problem we find how many ducks swam away.",
            steps=["Count first: 4.", "Count now: 1.", "Count the ducks that went: 3."],
            tools=[TF(4), NT(4)],
            point="4 to 1: 3 swam away, because 1 and 3 make the 4 we had.", say="“How many swam away? How do you know?”", student="“3 were taken away.”",
            ell="Sing and act out Ten Little Ducks.", tier2="Use toy ducks.",
            watch="Saying 1. Response: “1 is still here. How many swam away? Count the ones that went.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count the counters taken away.",
            steps=["Find the empty circles.", "Count them: 2.", "Circle 2."],
            tools=[TF(8), NT(8)],
            point="The empty circles show the ones taken away: 2.", ell="Frame: “2 were taken away.”", tier2="Put a finger on each empty circle.",
            tell="“Count the empty circles.”", watch="Circling 6. Response: “6 are left. The empty ones went. Count the empty ones.”"),
        _gd(intro="In this problem we find how many apples were taken away.",
            steps=["Count first: 5.", "Count now: 3.", "Count on from 3 to 5: 2.", "Circle 2."],
            tools=[TF(5), NT(5)],
            point="5 to 3: 2 were taken away. 3 left and 2 gone make 5.", ell="Frame: “First 5. Now 3. 2 were taken away.”", tier2="Build 5 counters and take away to 3.",
            tell="“How many went?”", watch="Circling 3. Response: “3 is now. How many went?”"),
        _gd(intro="In this problem we find how many to take away from 8 to leave 6.",
            steps=["Count the counters: 8.", "Draw an X on 1 counter at a time.", "Stop when 6 are left.", "Count the X: 2."],
            tools=[TF(8), NT(8)],
            point="★★ Cross out until 6 are left, like now. The crossed-out ones were taken away: 2.", ell="Frame: “2 were taken away.”", tier2="Take off real counters first.",
            tell="“Stop at 6.”", watch="Crossing out 6. Response: “6 must be left. Count the ones with no X.”"),
        _gd(intro="In this problem we find how many fish were taken away.",
            steps=["Count first: 10.", "Count now: 4.", "Count on from 4 to 10: 6.", "Circle 6."],
            tools=[TF(10), NT(10)],
            point="★★★ 10 to 4: count on from 4 to 10. 6 were taken away.", ell="Frame: “6 were taken away.”", tier2="Build 10, take off to 4, count what went.",
            tell="“Count on from 4.”", watch="Circling 4. Response: “4 is now. How many went? Count on from 4 to 10.”",
            reveals="Finds the missing part with bigger numbers. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we find how many were taken away.",
            steps=["Count first: 5.", "Count now: 2.", "Count the empty circles: 3.", "Circle 3."],
            tools=[TF(5), NT(5)],
            point="Find the part taken away; the part gone and the part left make the first amount.", reveals="Says 3 were taken away; for 8 to 6 says 2 and shows how. Note who says how many are left.",
            ell="Frame: “___ were taken away.”", tier2="Allow real counters.",
            watch="Circling 2. Note it; do not correct during the exit ticket."),
    ],
)


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_TRK = lambda a, b: {"k": "numbertrack", "from": 0, "to": 10, "marker": b, "label": f"Number track: {b} to {a}"}


def _take(first, now, thing="counters", verb="were taken away"):
    gone = first - now
    return _S([f"Put {first} counters in a ten frame: first.", f"Take counters off until {now} are left.", f"Line up the ones you took off. Count them: {gone}."],
              [f"Point to {now} on a number track.", f"Count on to {first}: that is {gone}."],
              f"“First there were {first}. Now there are {now}. {gone} {verb}.”", [TF(first), CT(gone), _TRK(first, now)])


_add26(L, {
    "prereq": [
        _S(["Put 7 counters in a ten frame.", "Take 3 off. Count the ones left: 4."], ["Point to the red counters.", "Count them: 4. The empty circles are gone."],
           "“7, take away 3, leaves 4.”", [TF(7), CT(3)]),
        _S(["Put a counter on each shell.", "Move them into a ten frame: full, 10."], ["Count the top row: 5.", "Count on the bottom row: 6 to 10."],
           "“5 and 5: 10 shells.”", [TF(10), {"k": "numcards", "from": 8, "to": 10}]),
    ],
    "ido": [_take(10, 5), _take(8, 3)],
    "wedo": [
        _S(["Build a tower of 6 cubes.", "Take cubes off until it is 4.", "Count the cubes you took: 2."], ["Point to 4 on a number track.", "Count on to 6: 2."],
           "“First 6. Now 4. 2 were taken away.”", [{"k": "cube", "towers": [6, 4]}, CT(2), _TRK(6, 4)]),
        _take(9, 7),
        _take(8, 5, verb="got on"),
        _take(4, 1, verb="swam away"),
    ],
    "youdo": [
        _S(["Build the ten frame: 6 counters and 2 empty circles.", "Touch only the empty circles: 1, 2."], ["Point to each empty circle.", "Circle the number you said last: 2."],
           "“The empty circles show how many were taken away: 2.”", [TF(8), CT(2), {"k": "numcards", "from": 2, "to": 8}]),
        _take(5, 3),
        _S(["Put 8 counters in a ten frame.", "Take 1 off at a time. Stop when 6 are left.", "Count the ones you took: 2."], ["Draw an X on 1 counter at a time.", "Stop when 6 are left. Count the X: 2."],
           "“First 8. Now 6. 2 were taken away.”", [TF(8), CT(2), _TRK(8, 6)]),
        _take(10, 4),
    ],
    "exit": [_take(5, 2)],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Touch each counter.", "Say one number for each.", "The last number is how many: 9."],
        point="The last number we say tells how many: 9.", ell="Frame: “There are 9 counters.”", tier2="Count the full row: 5, then count on.",
        watch="Counting the empty box. Response: “Count only the counters.”", tools=[TF(9)],
        support=_S(["Put 9 counters in a real ten frame.", "Count the full row: 5. Count on: 6 to 9."], ["Cross off each counter as you count.", "Say the last number: 9."],
                   "“5 and 4 more: 9. 1 box is empty.”", [TF(9), {"k": "fingers", "n": 9}])),
    _gd(intro="In this box we find the longer ribbon.", steps=["Look at the 2 ribbons.", "The ends start together.", "Circle the one that goes further: longer."],
        point="Line up the ends. The one that goes further is longer.", ell="Frame: “The red ribbon is longer.” Hands wide apart for long.",
        tier2="Lay 2 real ribbons side by side, ends together.", watch="Circling the short ribbon. Response: “Which one goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "short", "len": 5, "color": "blue"}, {"name": "red", "len": 9, "color": "red"}]}],
        support=_S(["Lay a long and a short ribbon side by side.", "Line up the ends.", "Point to the one that goes further."], ["Put a finger at the start of both ribbons.", "Slide along. Which ends last?"],
                   "“Ends together. The one that goes further is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "short", "len": 5, "color": "blue"}, {"name": "red", "len": 9, "color": "red"}]}])),
    _gd(intro="In this box we find the cylinder.", steps=["Look at the 3 shapes.", "Find 2 circle faces and a curved side.", "Circle the cylinder."],
        point="A cylinder has 2 flat circle faces and a curved side, so it can roll.", ell="Frame: “This is a cylinder.” Roll a real tin.", tier2="Hold a tin, a cone and a cube.",
        watch="Circling the cone. Response: “How many circle faces? A cylinder has 2.”", tools=[{"k": "shapes3d", "shapes": ["cylinder", "cone", "cube"]}],
        support=_S(["Give a tin, a cone and a cube.", "Feel the flat circle on each end of the tin.", "Roll it: the side is curved."], ["Point to each shape.", "Find the one like a tin. Circle it."],
                   "“2 circle faces and a curved side: a cylinder.”", [{"k": "shapes3d", "shapes": ["cylinder", "cone", "cube"], "show": ["faces2d"]}])),
    _gd(intro="In this box we find what comes after 20.", steps=["Say: 18, 19, 20.", "Say the next number.", "Circle 21."],
        point="After 20 comes 21: 20 and 1 more.", ell="Frame: “After 20 comes 21.”", tier2="Count along a 0 to 30 track with a finger.",
        watch="Circling 12. Response: “Say it again: 19, 20 ...?”", tools=[{"k": "numbertrack", "from": 18, "to": 21, "hide": [21]}],
        support=_S(["Walk along a floor number track: 18, 19, 20.", "Take 1 more step: 21."], ["Point to 18, 19, 20.", "Say the next number: 21."],
                   "“After 20 comes 21.”", [{"k": "numbertrack", "from": 18, "to": 21, "hide": [21]}, {"k": "hundred", "end": 100, "window": [11, 30], "shade": [21]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. How many did I take away (change unknown): the ten frame of the "first" amount, storymat
# (planned: "first ..., now ...", the ones that left as "?"), and the number track counting on from "now" to "first".
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TF, NT = bt.TF, bt.NT
A = lambda a, b, scene="plate", item="counter": [TF(a), bt.SM(scene, item, a, "?", "leave"), NT(0, 10, marker=b)]
S = lambda a, b: (TF(a), NT(0, 10, marker=b))
_sb(L, {
    "warm": [[TF(9), bt.CM(9, "counter", "line"), bt.FG(9)], [o("warm", 1), bt.ML(9, 5, "ribbon", mode="lengths")],
             [o("warm", 2, show=["faces2d"]), bt.S2("circle", "triangle", "square")], [o("warm", 3), bt.HU(100, window=[11, 30], shade=[21])]],
    "prereq": [[TF(7), bt.SM("plate", "counter", 7, 3, "leave"), NT(10, 0, marker=7)], [bt.CM(10, "shell", "scatter"), TF(10), bt.NC(8, 10)]],
    "ido": [A(10, 5, "beach", "shell"), A(8, 3, "plate", "apple")],
    "wedo": [[bt.CU(6, 4), TF(6), NT(0, 10, marker=4)], A(9, 7), A(8, 5, "bus", "person"), A(4, 1, "pond", "duck")],
    "youdo": [[TF(6), bt.SM("plate", "counter", 8, "?", "leave"), bt.NC(1, 4)], A(5, 3, "tree", "apple"), A(8, 6), A(10, 4, "pond", "fish")],
    "exit": [A(5, 2)],
})
_sst(L, {
    "warm": [(TF(9), bt.FG(9)), (o("warm", 1), o("warm", 1)), (o("warm", 2, show=["faces2d"]), o("warm", 2)), (o("warm", 3), bt.HU(100, window=[11, 30], shade=[21]))],
    "prereq": [(TF(7), bt.CT(4)), (TF(10), bt.NC(8, 10))],
    "ido": [S(10, 5), S(8, 3)],
    "wedo": [(bt.CU(6, 4), NT(0, 10, marker=4)), S(9, 7), S(8, 5), S(4, 1)],
    "youdo": [(TF(8), bt.CT(2)), S(5, 3), (TF(8), bt.CT(2)), S(10, 4)],
    "exit": [S(5, 2)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the longer ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the red ribbon (at the bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'short', 'len': 5, 'color': 'blue'}, {'name': 'red', 'len': 9, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the cylinder.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the cylinder (on the left)', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'cube'], 'show': ['faces2d']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 20.', choices=[20, 21, 22], answer=21, correct_when='Points to or taps 21: 21', tool={'k': 'numbertrack', 'from': 18, 'to': 21, 'hide': [21]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 (in the middle)', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many shells.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10 (in the middle)', tool={'k': 'countmat', 'n': 10, 'kind': 'shell', 'layout': 'scatter'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “5 shells were taken away.”', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “5 were taken away.”', tool={'k': 'tenframe', 'count': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'cube', 'towers': [6, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 got on the train', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 swam away', tool={'k': 'tenframe', 'count': 4}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2 (on the left)', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2 (in the middle)', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='build', prompt='Put a counter on the ones taken away.', correct_when='Builds it: X on 2 counters: 2 were taken away', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6 (in the middle)', tool={'k': 'tenframe', 'count': 10}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 were taken away. Then: first 8, now 6: 2 were taken away', tool={'k': 'tenframe', 'count': 5}),
    ],
})
