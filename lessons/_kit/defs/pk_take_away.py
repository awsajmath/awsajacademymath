"""PK4 · Take away (WRM Reception Summer Block 2 Step 3).
Sources: the teaching slides (currant buns on a plate and a ten frame: first there were 10, then 2 were taken away,
now there are 8 left; 8 take away 3 is 5; 5 take away 2 is 3; 3 take away 1 is 2; Ten Currant Buns), the step page
(notes and guidance, key questions, sentence stems "First there were ___. Then ___ were taken away. Now there are ___
left."; adult-led learning: fingers, ten frames, Splash! small-world stories, Ten Currant Buns with more than one bun,
a treasure game with hidden objects) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_a import side, stack, caption, hand
from defs._pk_b5 import ahand
from defs._pk_b7 import (wb, V, finish, attach, warm_guide, gdict, _gd, tf, cards, group, plate, panel, story, opts)

TF = lambda n: {"k": "tenframe", "count": n}
NT = lambda m=None, **k: {"k": "numbertrack", "from": 10, "to": 0, **({"marker": m} if m is not None else {}), **k}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}

L = dict(
    id="PK_Take_away", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack", "fingers"],
    grade="PK4",
    title="Take away",
    ican="I can take away and say how many are left.",
    ccss="K.OA.A.1, K.OA.A.2",
    wrm="WRM Reception · Summer Block 2 · Step 3",
    warm_domains=["Number", "Capacity", "Numbers to 20", "Counting to 30"],
    prereq=[
        dict(q=f'Count the buns. Circle how many.{V(stack(plate(7, "bun", s=58, per=4), cards([6, 7, 8], w=84, h=96, fs=56, gap=30), gap=30))}',
             a="7", slide="Count the buns. Circle how many."),
        # picture fixes (4 Dec): the approved hands (thumb folded for 4), the choices as big as the open hand above them
        dict(q=f'5 fingers. Put 1 down. Circle the hand.{V(stack(ahand(5, 150, "brown"), opts(ahand(4, 150, "light"), ahand(3, 150, "dark"), gap=40), gap=24))}',
             a="the hand with 4 fingers (on the left)", slide="Show 5 fingers. Put 1 down. Circle the hand."),
    ],
    intro=dict(
        vocab=[("take away", "move some out"), ("left", "the ones that stay"), ("now", "after we take some away")],
        svg=story(panel(group("bun", 5, s=56), "First"), panel(group("bun", 5, s=56, cross=2), "Then"), panel(group("bun", 3, s=56), "Now")),
        rule="When we take away, the group gets smaller.",
        stem="First there were ___. Then ___ were taken away. Now there are ___ left.",
    ),
    ido=[
        dict(prompt="First there were 10 buns. Then 2 were taken away. Find how many are left.", svg=side(group("bun", 10, s=62, cross=2), tf(8, 0, 2, s=56), gap=50),
             a="8. “Now there are 8 left.”",
             notes="Sing Ten Currant Buns. Put 10 counters on the ten frame: 'First there were 10 buns.' Take 2 off and push them aside: 'Then 2 were taken away.' "
                   "Count what is left: '8.' All say: 'Now there are 8 left.'"),
        dict(prompt="First there were 8 buns. Then 3 were taken away. Find how many are left.", svg=side(group("bun", 8, s=62, per=4, cross=3), tf(5, 0, 3, s=56), gap=50),
             a="5. “Now there are 5 left.”",
             notes="8 counters on the frame. A child takes 3 away, one at a time. ASK: 'Are there more or fewer now?' (fewer) "
                   "Count the counters left: 5. All say the story."),
    ],
    wedo=[
        dict(prompt="First there were 5 buns. Then 2 were taken away. Find how many are left.", svg=side(group("bun", 5, s=66, cross=2), tf(3, 0, 2, s=56), gap=50),
             a="3",
             notes="A child is the shopper and takes 2 buns. Children see 3 left without counting. "
                   "Frame: 'Now there are 3 left.'"),
        dict(prompt="First there were 3 buns. Then 1 was taken away. Find how many are left.", svg=side(group("bun", 3, s=70, cross=1), tf(2, 0, 1, s=56), gap=50),
             a="2",
             notes="Take 1 bun. ASK: 'How many are left?' (2) SAY: 'Taking away 1 is 1 less.' "
                   "Children show 3 fingers and put 1 down."),
        dict(prompt="First 9 counters. Take away 4. Find how many are left.", svg=tf(5, 0, 4, s=80),
             a="5. “Now there are 5 left.”",
             notes="Show the 9 card. Children build 9 on their ten frames, then take away 4 and push them aside. "
                   "Count the counters left: 5. Say the story with a partner."),
        dict(prompt="The treasure game: 6 shells. 2 are taken. Find how many are left.", svg=group("shell", 6, s=80, per=3, cross=2),
             a="4 shells left",
             notes="Child 1 closes their eyes. Child 2 takes 2 shells and hides them. Child 1 counts the shells left: 4. "
                   "Frame: 'There are 4 left. 2 were taken away.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw an X on 1 apple. Circle how many are left.", svg=stack(group("apple", 4, s=74, per=4), cards([3, 4, 1], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="X on 1 apple; 3 are left (on the left)"),
        dict(stars=1, prompt="3 ducks swim away. Circle how many are left.", svg=stack(group("duck", 5, s=66, per=5, cross=3), cards([3, 2, 5], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="2 (in the middle)"),
        dict(stars=2, prompt="Draw an X on 2 buns. Circle how many are left.", svg=stack(plate(9, "bun", s=56, per=5), cards([7, 2, 9], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="X on 2 buns; 7 are left (on the left)"),
        dict(stars=3, prompt="Draw an X on 4 fish. Circle how many are left.", svg=stack(group("fish", 10, s=60, per=5), cards([4, 6, 10], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="X on 4 fish; 6 are left (in the middle)"),
    ],
    exit=[
        dict(wide=True, prompt="First 7 buns. Take away 3. Circle how many are left.", svg=side(plate(7, "bun", s=66, per=4, cross=3), cards([3, 4, 7], w=96, h=110, fs=66, gap=40), gap=60), work="",
             a="4 are left"),
    ],
)

finish(L, [
    wb("count7", "fluency"),
    wb("full", "last term"),
    wb("teen13", "last month"),
    wb("after29", "last week"),
], "In this lesson we will take away. We will say how many are left.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 2 · Step 3 · Take away"
L["guide_url"] = "https://drive.google.com/file/d/1xBbiEW05T0nMXHnuDIeXXKBEZYO2s9cr/view"
L["guide"] = gdict(
    one="Taking some away makes a group smaller. Children tell the story: “First there were ___. Then ___ were taken away. Now there are ___ left.”",
    dnm="really take the objects away, then count or see what is left.",
    model="Real objects on a ten frame: push the ones taken away to the side, then count what is left.",
    avoid="The − sign, the word “minus” and written number sentences. Objects and stories only, within 10.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 7 counters (fluency), the full glass (capacity), 13 as 10 and 3 (numbers to 20), after 29 (counting to 30).",
    check=["Count 7 buns.", "Show 5 fingers, put 1 down: 4 (1 less)."],
    gate="if children cannot show 1 less with fingers, stay there first. Taking away more than one builds on 1 less.",
    words=[("take away", "move some out"), ("left", "the ones that stay"), ("now", "after we take some away")],
    tw=["“How many are there first?”", "“How many were taken away?”", "“How many are left? How many now?”", "“Show me: take some away.”"],
    routine="See it, touch it, take it away, say how many are left.",
    ido=["10 buns, take away 2: 8 left.", "8 buns, take away 3: 5 left.", "Say the whole story each time."],
    ido_watch=("Says the number taken away (2), not left (8)", "“That is how many went. How many stayed?”"),
    wedo="5 take away 2, 3 take away 1, 9 counters take away 4, the treasure game with shells.",
    wedo_watch=("Adds instead of taking away", "“Take away means some go. Are there more or fewer now?”"),
    youdo="Read each prompt aloud. Counters and ten frames on the tables. Children put an X on the ones taken away, then count what is left.",
    skip="Protect: take away 2 apples and the ducks. Leave the buns (★★) and the fish (★★★) until “left” is secure.",
    exit_items=["First 7 buns, take away 3: “Now there are 4 left.”", "“I had 5, now I have 3. How many did I take away?” (2: a preview of the next step)"],
    showcall="Put 6 counters on a ten frame. Take away 2. “Tell me the story: first, then, now.”",
    stems=["“First there were ___.”", "“Then ___ were taken away.”", "“Now there are ___ left.”", "“There are fewer because I took some away.”"],
    support="Use a total of 3 or 4 so children can see how many are left without counting.",
    resources="WRM Reception Summer Block 2 Step 3 slides and adult-led ideas (fingers, ten frames, Splash! small-world stories, Ten Currant Buns, a treasure game). Materials: ten frames, counters, play-dough buns or pictures, shells, toy ducks, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; pour water into a real glass; count along a track.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: take away, left, now.", point="When we take away, the group gets smaller.",
                       ell="Pre-teach: take away (push a counter off), left (point to the ones that stay), now (point down: here, now).",
                       student="“First there were ___. Then ___ were taken away. Now there are ___ left.” Rehearse: choral, partner, on your own.",
                       tier2="Take away one at a time and keep the removed ones in view.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the buns.",
            steps=["Touch each bun once.", "Say the last number: 7.", "Circle 7."],
            tools=[CT(7), TF(7)],
            point="Touch each bun once. The last number tells how many.", say="“How many buns are there?”", ell="Frame: “There are 7 buns.”",
            tier2="Put a counter on each bun.", watch="Counting a bun twice. Response: “Touch each one once.”"),
        _gd(intro="In this problem we show 1 less with fingers.",
            steps=["Show 5 fingers.", "Put 1 finger down.", "Count: 4.", "Circle the hand with 4."],
            tools=[{"k": "fingers", "n": 4}],
            point="1 less is taking away 1: put 1 finger down and the group is 1 smaller.", say="“Show 5. Now put 1 down. What happened?”", ell="Frame: “Now there are 4.”",
            tier2="Do it with real fingers first.", watch="Circling 3. Response: “Put just 1 down.”",
            stuck="Gate: if a child cannot show 1 less with fingers, practice it before taking away more."),
    ],
    ido=[
        _gd(intro="In this problem we take away 2 buns from 10.",
            steps=["Say: “First there were 10.”", "Take 2 away: push them aside.", "Count what is left: 8.", "Say: “Now there are 8 left.”"],
            tools=[TF(10), NT(10)],
            point="Taking away makes the group smaller. Count the ones that stay to find how many are left.", say="“How many are left? How do you know?”", student="“Now there are 8 left.”",
            ell="Point to the ones left: “left.”", tier2="Use real counters on a ten frame.",
            watch="Saying 2. Response: “2 went. How many stayed?”"),
        _gd(intro="In this problem we take away 3 buns from 8.",
            steps=["Say: “First there were 8.”", "Take 3 away, one at a time.", "Count what is left: 5.", "Say the story."],
            tools=[TF(8), NT(8)],
            point="Take away more than 1: more go, so fewer are left.", say="“More or fewer now?”", student="“Now there are 5 left.”",
            ell="Forced choice: “more or fewer?”", tier2="Cover the ones taken away.",
            watch="Recounting all 8. Response: “Count only the ones left.”"),
    ],
    wedo=[
        _gd(intro="In this problem we take away 2 buns from 5.",
            steps=["Say: “First there were 5.”", "Take 2 away.", "See what is left: 3."],
            tools=[TF(5), NT(5)],
            point="Look at the ones that stayed. See how many are left without counting.", say="“How many are left?”", student="“Now there are 3 left.”",
            ell="Frame: “Then ___ were taken away.”", tier2="Act it out as a shopper.",
            watch="Saying 2. Response: “Point to the ones that stayed.”"),
        _gd(intro="In this problem we take away 1 bun from 3.",
            steps=["Say: “First there were 3.”", "Take 1 away.", "See what is left: 2."],
            tools=[TF(3), {"k": "fingers", "n": 2}],
            point="Taking away 1 is 1 less. 3 buns, 1 goes: 2 are left.", say="“What is 1 less than 3?”", student="“Now there are 2 left.”",
            ell="Show 3 fingers, put 1 down.", tier2="Use real buns or counters.",
            watch="Saying 4. Response: “We took one away. More or fewer?”"),
        _gd(intro="In this problem we take away 4 counters from 9.",
            steps=["Build 9 on the ten frame.", "Take away 4.", "Count what is left: 5.", "Tell the story to a partner."],
            tools=[TF(9), NT(9)],
            point="Take away on a ten frame: counters come off, so the empty boxes show what went.", say="“Show me: take some away.”", student="“Now there are 5 left.”",
            ell="Frame: “First ___. Then ___. Now ___ left.”", tier2="Take away one counter at a time.",
            watch="Adding 3. Response: “Take away means some go.”"),
        _gd(intro="In this problem we play the treasure game.",
            steps=["Count the shells: 6.", "Close your eyes. 2 are taken.", "Count the shells left: 4."],
            tools=[CT(6), TF(6)],
            point="Count only what is left. The hidden ones have gone.", say="“How many are left?”", student="“There are 4 left.”",
            ell="Frame: “There are ___ left.”", tier2="Start with 4 shells.",
            watch="Counting the hidden shells. Response: “Count only the ones you can see.”"),
    ],
    youdo=[
        _gd(intro="In this problem we take away 1 apple.",
            steps=["Count the apples: 4.", "Draw an X on 1 apple.", "Count the apples left: 3.", "Circle 3."],
            tools=[TF(4), NT(4)],
            point="4 take away 1: X shows the 1 that went. Count the ones with no X: 3 are left, 1 less than 4.", ell="Frame: “Now there are 3 left.”", tier2="Take away 1 real counter first.",
            tell="“X means taken away.”", watch="Circling 1. Response: “Count the ones with no X.”"),
        _gd(intro="In this problem we find how many ducks are left.",
            steps=["Count the ducks: 5.", "Find the 3 with an X.", "Count the ducks left: 2.", "Circle 2."],
            tools=[TF(5), NT(5)],
            point="3 ducks swam away. Count the ducks that stay: 5 take away 3 leaves 2.", ell="Frame: “3 swam away. 2 are left.”", tier2="Cover the crossed ducks.",
            tell="“Count the ducks that stay.”", watch="Circling 3. Response: “3 swam away. Count the rest.”"),
        _gd(intro="In this problem we take away 2 buns from 9.",
            steps=["Count the buns: 9.", "Draw an X on 2 buns.", "Count the buns left: 7.", "Circle 7."],
            tools=[TF(9), NT(9)],
            point="★★ X on 2 shows they went. The 7 with no X are left, fewer than 9.", ell="Frame: “Now there are 7 left.”", tier2="Use real counters on the plate.",
            tell="“X on just 2.”", watch="Circling 2. Response: “2 went. How many stayed?”"),
        _gd(intro="In this problem we take away 4 fish from 10.",
            steps=["Count the fish: 10.", "Draw an X on 4 fish.", "Count the fish left: 6.", "Circle 6."],
            tools=[TF(10), NT(10)],
            point="★★★ 4 go from a full 10. The fish with no X are left: 6.", ell="Frame: “Now there are 6 left.”", tier2="Take away 4 real counters from a full ten frame.",
            tell="“Count the fish with no X.”", watch="Circling 4. Response: “That is how many went.”",
            reveals="Takes away and counts what is left. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we take away 3 buns from 7.",
            steps=["Count the buns: 7.", "3 are crossed out: taken away.", "Count the buns left: 4.", "Circle 4."],
            tools=[TF(7), NT(7)],
            point="Take away and say how many are left; see that taken away and left are different.", reveals="Says 4 left; says 2 were taken for 5 to 3. Note who circles the number taken away.",
            ell="Frame: “Now there are ___ left.”", tier2="Allow real counters.",
            watch="Circling 3. Note it; do not correct during the exit ticket."),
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


def _TA(first, gone, item, left):
    """a take-away card: real objects pushed aside, then an X on each one taken away in the picture."""
    return _S([f"Put {first} real {item} (or counters) on a ten frame.", f"Take {gone} away: push them to the side.", f"Count the ones that stay: {left}."],
              [f"Draw {first} circles.", f"Draw an X on {gone}.", f"Count the circles with no X: {left}."],
              f"“First there were {first}. Then {gone} {'was' if gone == 1 else 'were'} taken away. Now there {'is' if left == 1 else 'are'} {left} left.”",
              [TF(first), CT(first)])


_add26(L, {
    "prereq": [
        _S(["Put a counter on each bun.", "Move the counters onto a ten frame: 1 to 7."], ["Point to each bun once.", "Say the last number: 7. Circle 7."],
           "“One touch, one number. The last number is 7.”", [CT(7), TF(7)]),
        _S(["Show 5 fingers.", "Fold 1 finger down.", "Count the fingers still up: 4."], ["Compare the 2 hands to the big hand.", "Circle the one with 1 fewer finger."],
           "“1 finger went down, so there is 1 less: 4.”", [{"k": "fingers", "n": 5}, {"k": "fingers", "n": 4}]),
    ],
    "ido": [_TA(10, 2, "buns", 8), _TA(8, 3, "buns", 5)],
    "wedo": [_TA(5, 2, "buns", 3), _TA(3, 1, "buns", 2), _TA(9, 4, "counters", 5), _TA(6, 2, "shells", 4)],
    "youdo": [_TA(4, 1, "apples", 3), _TA(5, 3, "ducks", 2), _TA(9, 2, "buns", 7), _TA(10, 4, "fish", 6)],
    "exit": [_TA(7, 3, "buns", 4)],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Touch each counter once.", "Top row 5, then 6, 7.", "Say: “7.”"],
        point="A full row is 5. Count on from 5 for the rest: 6, 7.", ell="Count together: “5, 6, 7.”", tier2="Touch and count from 1.",
        watch="Counting the empty boxes. Response: “Count only the boxes with a counter.”", tools=[TF(7)],
        support=_S(["Put 7 real counters on a ten frame.", "Move each one off as you count: 1 to 7."], ["Point to the full row: 5.", "Count on: 6, 7."],
                   "“5 and 2 more is 7.”", [TF(7), CT(7)])),
    _gd(intro="In this box we find the full glass.", steps=["Look at the 2 glasses.", "Find the one filled to the top.", "Circle it."],
        point="Full means it holds as much as it can, to the top.", ell="Frame: “This glass is full.”", tier2="Fill a real glass with water.",
        watch="Circling the glass with a little water. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.2, 1.0]}],
        support=_S(["Fill one real glass to the top. Put a little water in another.", "Can you add more to the full one?"], ["Point to the top of each glass.", "Circle the one with water at the top."],
                   "“Water to the top: full.”", [{"k": "jug", "scale": False, "jugs": [0.2, 1.0]}])),
    _gd(intro="In this box we count 10 and 3 more.", steps=["The full frame is 10.", "Count on the blue counters: 11, 12, 13.", "Circle 13."],
        point="A full ten frame is 10. 3 more make 13: 10 and 3.", ell="Frame: “10 and 3 is 13.”", tier2="Count along a number track from 10.",
        watch="Circling 3. Response: “Count the full frame too: 10, then 11, 12, 13.”", tools=[{"k": "tenframe", "count": 10, "count2": 3}],
        support=_S(["Fill a ten frame with 10 counters. Put 3 on a second frame.", "Say 10, then count on: 11, 12, 13."], ["Point to the full frame: 10.", "Touch each blue counter: 11, 12, 13."],
                   "“10 and 3 more is 13.”", [{"k": "tenframe", "count": 10, "count2": 3}])),
    _gd(intro="In this box we find what comes after 29.", steps=["Say: 27, 28, 29.", "What comes next?", "Circle 30."],
        point="After 29 we start a new ten: 30.", ell="Frame: “After 29 comes 30.”", tier2="Count along a number track with a finger.",
        watch="Circling 20. Response: “Say it with me: 27, 28, 29 ... 30.”", tools=[{"k": "numbertrack", "from": 25, "to": 31, "hide": [30], "marker": 29}],
        support=_S(["Stand on a floor number track at 27.", "Step and count: 28, 29, 30."], ["Point to 27, 28, 29 on the track.", "Say the next number: 30."],
                   "“1 more than 29 is 30.”", [{"k": "numbertrack", "from": 25, "to": 31, "hide": [30], "marker": 29}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Take away (result unknown): the ten frame of the "first" amount (take counters off),
# storymat (planned: "first ..., then ... taken away", the ones left as "?") and the number track counting back.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TF, NT = bt.TF, bt.NT
A = lambda a, b, scene="plate", item="bun": [TF(a), bt.SM(scene, item, a, b, "leave"), NT(10, 0, marker=a)]
S = lambda a, b, item="bun": (bt.SM("plate", item, a, b, "leave"), TF(a))
_sb(L, {
    "warm": [[TF(7), bt.CM(7, "counter", "line"), bt.FG(7)], [o("warm", 1), bt.JG(1, 0)],
             [TF(10, 3), bt.CU(10, 3), bt.RK(13)], [o("warm", 3), bt.HU(100, window=[21, 40], shade=[30])]],
    "prereq": [[bt.CM(7, "bun", "line"), TF(7), bt.CT(7)], [bt.FG(4), bt.SM("plate", "finger", 5, 1, "leave"), NT(5, 0, marker=5)]],
    "ido": [A(10, 2), A(8, 3)],
    "wedo": [A(5, 2), [TF(3), bt.FG(3), bt.SM("plate", "bun", 3, 1, "leave")], A(9, 4, "plate", "counter"), A(6, 2, "beach", "shell")],
    "youdo": [A(4, 1, "tree", "apple"), A(5, 3, "pond", "duck"), A(9, 2), A(10, 4, "pond", "fish")],
    "exit": [A(7, 3)],
})
_sst(L, {
    "warm": [(TF(7), bt.FG(7)), (o("warm", 1), o("warm", 1)), (bt.CU(10, 3), TF(10, 3)), (o("warm", 3), bt.HU(100, window=[21, 40], shade=[30]))],
    "prereq": [(bt.CT(7), TF(7)), (bt.FG(5), bt.FG(4))],
    "ido": [S(10, 2), S(8, 3)],
    "wedo": [S(5, 2), (bt.FG(3), TF(3)), S(9, 4, "counter"), S(6, 2, "shell")],
    "youdo": [S(4, 1, "apple"), S(5, 3, "duck"), S(9, 2), S(10, 4, "fish")],
    "exit": [S(7, 3)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the full glass.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the full glass (on the right)', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 1.0]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13 (10 and 3)', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 29.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numbertrack', 'from': 25, 'to': 31, 'hide': [30], 'marker': 29}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many buns.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'countmat', 'n': 7, 'kind': 'bun', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the hand.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the hand with 4 fingers (on the left)', tool={'k': 'fingers', 'n': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. “Now there are 8 left.”', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “Now there are 5 left.”', tool={'k': 'tenframe', 'count': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “Now there are 5 left.”', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 shells left', tool={'k': 'tenframe', 'count': 6}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to how many are left.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to X on 1 apple; 3 are left (on the left)', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2 (in the middle)', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='point', prompt='Point to how many are left.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to X on 2 buns; 7 are left (on the left)', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to how many are left.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to X on 4 fish; 6 are left (in the middle)', tool={'k': 'tenframe', 'count': 10}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 are left', tool={'k': 'tenframe', 'count': 7}),
    ],
})
