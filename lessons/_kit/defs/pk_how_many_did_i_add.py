"""PK4 · How many did I add (WRM Reception Summer Block 2 Step 2).
Sources: the teaching slides (a jar of marbles shown with red counters on a ten frame; the monkey adds some more; how
many are there now? fill with yellow counters to the total: 1 to 4 (3 added), 4 to 6, 6 to 9, 9 to 10), the step page
(notes and guidance, key questions, sentence stems "First there were ___. Now there are ___. ___ were added." "I added
___."; adult-led learning: hidden numeral cards and cubes, a marble jar and a puppet, Mr Gumpy's Outing, Ten Green
Bottles) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_a import side, stack, caption, numcard
from defs._pk_b7 import (wb, V, finish, attach, warm_guide, gdict, _gd, tf, ntrack, cards, group, pond, jar, panel, story)

TF = lambda a, b=0: {"k": "tenframe", "count": a + b}
NT = lambda m=None, **k: {"k": "numbertrack", "from": 0, "to": 10, **({"marker": m} if m is not None else {}), **k}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}
NOW = lambda n: caption(numcard(n, w=96, h=112, fs=70, fill="#e6f4ea"), "now", fs=28)


def _jar(first, add, s=64):
    """the marble jar beside its ten frame (red = first, yellow = added) and the 'now' card."""
    return side(jar(first + add, s=30, W=150, H=200), tf(first, add, s=s), NOW(first + add), gap=36)


L = dict(
    id="PK_How_many_did_I_add", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack", "fingers"],
    grade="PK4",
    title="How many did I add",
    ican="I can find how many were added.",
    ccss="K.OA.A.1, K.OA.A.2",
    wrm="WRM Reception · Summer Block 2 · Step 2",
    warm_domains=["Number", "Mass", "Counting to 30", "Shapes"],
    prereq=[
        dict(q=f'First 6. Then 3 more. Circle how many now.{V(stack(tf(6, 3, s=64), cards([3, 6, 9], w=84, h=96, fs=56, gap=30), gap=36))}',
             a="9", slide="First 6. Then 3 more. Circle how many now."),
        dict(q=f'Count on. Circle what comes next.{V(stack(ntrack(4, 7, s=70, hide=(7,)), cards([7, 1], w=90, h=104, fs=60, gap=60), gap=36))}',
             a="7", slide="4, 5, 6 ... Circle what comes next."),
    ],
    intro=dict(
        vocab=[("added", "put more in"), ("how many", "the number of them"), ("now", "after we add")],
        svg=side(tf(4, 2, s=56), NOW(6), gap=40),
        rule="The yellow counters show how many were added.",
        stem="First there were ___. Now there are ___. ___ were added.",
    ),
    ido=[
        dict(prompt="First there was 1 marble. Now there are 4. How many were added?", svg=_jar(1, 3),
             a="3. “First there was 1. Now there are 4. 3 were added.”",
             notes="Put 1 red counter on the ten frame: 'First there was 1 marble.' The monkey adds some to the jar without children seeing. "
                   "Show the card: 'Now there are 4.' Add yellow counters one at a time until there are 4. Count the yellow: '3 were added.'"),
        dict(prompt="First there were 4 marbles. Now there are 6. How many were added?", svg=_jar(4, 2),
             a="2. “2 were added.”",
             notes="Put 4 red counters on: 'First there were 4.' 'Now there are 6.' Add yellow and count on: '5, 6.' "
                   "ASK: 'How many yellow counters?' (2) SAY: 'The yellow ones are what was added.'"),
    ],
    wedo=[
        dict(prompt="First there were 6. Now there are 9. How many were added?", svg=_jar(6, 3),
             a="3",
             notes="A child places 6 red counters. Show the 'now' card: 9. A child adds yellow, counting on: '7, 8, 9.' "
                   "Count the yellow: 3. All say: 'First there were 6. Now there are 9. 3 were added.'"),
        dict(prompt="First there were 9. Now there are 10. How many were added?", svg=_jar(9, 1),
             a="1. “1 was added.”",
             notes="9 red counters. 'Now there are 10.' A child adds yellow until the frame is full: 1. "
                   "SAY: '1 was added.'"),
        dict(prompt="Hidden cubes: first 5. Now 8. How many did I add?", svg=story(panel(group("cube", 5, s=50, per=5), "First"), panel(group("cube", 8, s=50, per=5), "Now")),
             a="3. “I added 3.”",
             notes="Count 5 cubes. Cover them with a cloth. Secretly add some. Lift the cloth: 8. ASK: 'How many did I add?' "
                   "Children count on from 5 with fingers: '6, 7, 8': 3."),
        dict(prompt="Mr Gumpy's boat: first 3. Now 5. How many got in?", svg=story(panel(group("child", 3, s=56, per=3), "First"), panel(group("child", 5, s=56, per=3), "Now")),
             a="2 got in",
             notes="3 children sit in a pretend boat. The others close their eyes; tap 2 more to join. Open eyes: 'Now there are 5.' "
                   "ASK: 'How many were added? How do you know?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the yellow counters. Circle how many were added.", svg=stack(tf(5, 2, s=72), cards([7, 2, 5], w=90, h=104, fs=62, gap=40), gap=36, write=True),
             a="2 (in the middle)"),
        dict(stars=1, prompt="First 3 cubes. Now 5. Circle how many were added.", svg=stack(side(panel(group("cube", 3, s=56, per=2), "First"), panel(group("cube", 5, s=56, per=2), "Now"), gap=40), cards([2, 5, 3], w=90, h=104, fs=62, gap=40), gap=30, write=True),
             a="2 (on the left)"),
        dict(stars=2, prompt="First 6. Now 8. Color yellow counters to make 8.", svg=stack(NOW(8), tf(6, s=72), gap=20, write=True),
             a="2 counters colored yellow: 2 were added"),
        dict(stars=3, prompt="There are 4 ducks. Draw more ducks to make 7.", svg=stack(NOW(7), pond(4, s=64, per=2, W=360, H=330), gap=20, write=True),
             a="3 ducks drawn: 3 were added"),
    ],
    exit=[
        dict(wide=True, prompt="Add yellow counters to make 7. Say how many you added.", svg=side(tf(4, s=84, write=True), NOW(7), gap=50), work="",
             a="3 were added. Then: “I had 6, now I have 6”: 0 were added"),
    ],
)

finish(L, [
    wb("count6", "fluency"),
    wb("heavier", "last term"),
    wb("teen16", "last month"),
    wb("after29", "last week"),
], "In this lesson we will find how many were added.")

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 2 · Step 2 · How many did I add"
L["guide_url"] = "https://drive.google.com/file/d/1UeHev0GWO616GOhY8DTzXVwGA7ueTNmr/view"
L["guide"] = gdict(
    one="When we know the start and the total, we can find how many were added: “First there were ___. Now there are ___. ___ were added.”",
    dnm="the added part is the missing bit. Fill with yellow up to the total, then count only the yellow.",
    model="A ten frame: red counters for the start, yellow counters added until you reach the total.",
    avoid="The +, − and = signs and written number sentences. Objects and stories only, within 10.",
    warm="4 boxes, 4 minutes. Read each box aloud; children point first, then circle. Boxes 1 and 2 are easier, boxes 3 and 4 harder. Rotate: count 6 counters (fluency), the heavier one (mass), 16 as 10 and 6 (numbers to 20), after 29 (counting to 30).",
    check=["First 6, then 3 more: how many now?", "Count on from 4."],
    gate="if children cannot yet add more and find a total (Step 1), do not start the missing part. The total must be secure first.",
    words=[("added", "put more in"), ("how many", "the number of them"), ("now", "after we add")],
    tw=["“How many were there first?”", "“How many are there now?”", "“How many were added?”", "“Add yellow ones until you reach the total. Count them.”"],
    routine="See the start, add yellow to the total, touch the yellow, say “___ were added.”",
    ido=["Marble jar: first 1, now 4: fill with yellow, 3 were added.", "First 4, now 6: 2 were added."],
    ido_watch=("Says the total (4) not the part added (3)", "“That is all of them. How many did we ADD? Count only the yellow.”"),
    wedo="6 to 9, 9 to 10, hidden cubes under a cloth, children joining Mr Gumpy's boat.",
    wedo_watch=("Adds too many yellow counters", "“Stop at the total. Check the card each time.”"),
    youdo="Read each prompt aloud. Ten frames with red and yellow counters on the tables. Children fill with yellow first, then circle or draw.",
    skip="Protect: count the yellow and first 3, now 5. Leave coloring to 8 (★★) and the ducks (★★★) until the added part is secure.",
    exit_items=["First 4 red, now 7: child adds yellow and says “3 were added.”", "“I had 6, now I have 6. How many were added?” (0)"],
    showcall="Show 5 red on a ten frame and a total of 8. “First there were? Now there are? How many were added?”",
    stems=["“First there were ___.”", "“Now there are ___.”", "“___ were added.”", "“I added ___.”"],
    support="Add just 1 yellow first (5 to 6), then bigger gaps.",
    resources="WRM Reception Summer Block 2 Step 2 slides and adult-led ideas (a marble jar and a puppet, hidden numeral cards and cubes, Mr Gumpy's Outing, Ten Green Bottles). Materials: a jar, marbles, ten frames, red and yellow counters, cubes, a cloth, a puppet, crayons.",
)
L["warm_guide"] = warm_guide("Read each box aloud. Help: touch each counter; hold a real feather and brick; count along a track.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: added, how many, now.", point="The yellow counters show how many were added.",
                       ell="Pre-teach: added (put a yellow counter in), how many (point and count), now (point down: here, now).",
                       student="“First there were ___. Now there are ___. ___ were added.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the red counters in place; never mix the colors.")
attach(L,
    prereq=[
        _gd(intro="In this problem we find how many now.",
            steps=["Count the red: 6.", "Count on the yellow: 7, 8, 9.", "Circle 9."],
            tools=[TF(6, 3), NT(6)],
            point="Add more and the group gets bigger: 6 and 3 more is 9.", say="“I had 6, then 3 more. How many now? How do you know?”", ell="Frame: “Now there are 9.”",
            tier2="Use real counters.", watch="Circling 3. Response: “3 is the more. The 6 are still there. Count them all.”"),
        _gd(intro="In this problem we count on from 4.",
            steps=["Point and say: 4, 5, 6.", "Step to the gap.", "Circle 7."],
            tools=[NT(6, hide=[7])],
            point="Count on from a number: we know 4, so we carry on 5, 6, 7.", say="“Start at 4. Carry on. Why can we start at 4?”", ell="Frame: “7 comes next.”",
            tier2="Hold 4 in a fist, then put up fingers: 5, 6, 7.", watch="Circling 1. Response: “Don't start again. Carry on from 6: each next number is 1 more.”",
            stuck="Gate: if adding more is not secure, redo first, then, now on the ten frame."),
    ],
    ido=[
        _gd(intro="In this problem we find how many marbles were added.",
            steps=["Say: “First there was 1.”", "Look: now there are 4.", "Add yellow to reach 4.", "Count the yellow: 3."],
            tools=[TF(1, 3), NT(1)],
            point="Fill with yellow to the total; the yellow is the part added. 1 red and 3 yellow make 4.", say="“How many yellow counters? So how many were added?”", student="“3 were added.”",
            ell="Point: red is first, yellow is added.", tier2="Add one yellow at a time and check the card.",
            watch="Saying 4. Response: “4 is how many now. The yellow ones were added. Count only the yellow.”"),
        _gd(intro="In this problem we find how many were added to 4.",
            steps=["Put 4 red.", "Add yellow to reach 6: 5, 6.", "Count the yellow: 2.", "Say: “2 were added.”"],
            tools=[TF(4, 2), NT(4)],
            point="Count on from the start to the total: 4 ... 5, 6. The numbers we count on are the ones added.", say="“How many did the monkey add? How do you know?”", student="“2 were added.”",
            ell="Frame: “___ were added.”", tier2="Count on with fingers from 4.",
            watch="Counting from 1. Response: “We know there were 4. Start at 4: 5, 6. 2 numbers, so 2 added.”"),
    ],
    wedo=[
        _gd(intro="In this problem we find how many were added to 6.",
            steps=["Put 6 red.", "Add yellow: 7, 8, 9.", "Count the yellow: 3."],
            tools=[TF(6, 3), NT(6)],
            point="Find the added part: count on from 6 to 9. The yellow counters are the 3 added.", say="“How many were added? How do you know?”", student="“3 were added.”",
            ell="Choral: first, now, added.", tier2="Cover the red: “You have 6. Count on.”",
            watch="Adding 9 yellow. Response: “9 is how many in all, red and yellow. Stop at 9 in all.”"),
        _gd(intro="In this problem we find how many were added to 9.",
            steps=["Put 9 red.", "Fill the frame: 10.", "Count the yellow: 1."],
            tools=[TF(9, 1), NT(9)],
            point="9 to 10: one gap gets filled, so 1 was added.", say="“Is the frame full now? How many were added? How do you know?”", student="“1 was added.”",
            ell="Point to the one gap.", tier2="Count the empty boxes.",
            watch="Saying 10. Response: “10 is how many now. How many yellow? 1.”"),
        _gd(intro="In this problem we find the hidden cubes.",
            steps=["Count the cubes: 5.", "Cover them; add some.", "Look: 8.", "Count on: 6, 7, 8: 3."],
            tools=[TF(5, 3), {"k": "fingers", "n": 3}],
            point="Count on from the start to find the added part: 5 ... 6, 7, 8. 3 were added.", say="“How many did I add? How do you know, without looking?”", student="“I added 3.”",
            ell="Frame: “I added ___.”", tier2="Hold up a finger for each number you count on.",
            watch="Saying 8. Response: “8 is now. How many more than 5? Count on: 6, 7, 8.”"),
        _gd(intro="In this problem we find how many children got in the boat.",
            steps=["Count: first 3.", "Look: now 5.", "Count on: 4, 5.", "Say: “2 got in.”"],
            tools=[TF(3, 2), NT(3)],
            point="The added part in a story: 3 were in the boat, now 5, so 2 got in.", say="“How many got in? How do you know?”", student="“2 were added.”",
            ell="Act it out with chairs.", tier2="Children stand as they are counted.",
            watch="Saying 5. Response: “5 is everyone now. How many joined? Count on from 3.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count the yellow counters.",
            steps=["Find the yellow counters.", "Count them: 2.", "Circle 2."],
            tools=[TF(5, 2)],
            point="The yellow counters are the part that was added: 2.", ell="Frame: “2 were added.”", tier2="Cover the red counters.",
            tell="“Count only the yellow.”", watch="Circling 7. Response: “7 is all of them. Count only the yellow.”"),
        _gd(intro="In this problem we find how many cubes were added.",
            steps=["Count first: 3.", "Count now: 5.", "Count on from 3: 4, 5.", "Circle 2."],
            tools=[TF(3, 2), NT(3)],
            point="First 3, now 5: count on 4, 5. 2 were added.", ell="Frame: “First 3. Now 5. 2 were added.”", tier2="Build it with real cubes.",
            tell="“Count on from 3.”", watch="Circling 5. Response: “5 is now. Count on from 3: how many more?”"),
        _gd(intro="In this problem we color yellow counters to make 8.",
            steps=["Count the red: 6.", "Color yellow: 7, 8.", "Count the yellow: 2."],
            tools=[TF(6, 2), NT(6)],
            point="★★ Color yellow until there are 8: the yellow ones are the part added.", ell="Frame: “2 were added.”", tier2="Place real yellow counters first.",
            tell="“Stop at 8.”", watch="Coloring all the boxes. Response: “Count as you color. Stop at 8 in all.”"),
        _gd(intro="In this problem we draw ducks to make 7.",
            steps=["Count the ducks: 4.", "Draw 1 duck at a time: 5, 6, 7.", "Count the ducks you drew: 3."],
            tools=[TF(4, 3), NT(4)],
            point="★★★ 4 ducks, now 7: draw until there are 7, then count the new ones: 3.", ell="Frame: “3 ducks were added.”", tier2="Use counters for ducks first.",
            tell="“Count on from 4.”", watch="Drawing 7 ducks. Response: “There are 4 already. Draw until there are 7 in all.”",
            reveals="Finds the part added by counting on to the total. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we find how many were added to make 7.",
            steps=["Count the red: 4.", "Add yellow: 5, 6, 7.", "Say: “3 were added.”"],
            tools=[TF(4, 3), NT(4)],
            point="Find the added part by filling to the total; adding none leaves it the same.", reveals="Fills to 7 and says 3 were added; says 0 for 6 to 6. Note who says the total.",
            ell="Frame: “___ were added.”", tier2="Allow real counters.",
            watch="Saying 7. Note it; do not correct during the exit ticket."),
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


_DC = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}
_J = lambda a, b: NT(a, jumps=[[a, a + b, f"{b}"]])


def _add(first, add, thing="marbles"):
    now = first + add
    return _S([f"Put {first} red counters in a ten frame: first.", f"Add yellow counters, counting on to {now}.", f"Count the yellow: {add}."],
              [f"Point to {first} on a number track.", f"Jump 1 at a time to {now}. Count the jumps: {add}."],
              f"“First there were {first}. Now there are {now}. {add} {'was' if add == 1 else 'were'} added.”", [_DC(first, add), _J(first, add)])


_add26(L, {
    "prereq": [
        _S(["Put 6 red counters in a ten frame.", "Add 3 yellow: 7, 8, 9.", "Count them all: 9."], ["Point to 6 on a number track.", "Jump 3: 7, 8, 9."],
           "“6 and 3 more is 9.”", [_DC(6, 3), _J(6, 3)]),
        _S(["Walk along a floor number track: 4, 5, 6.", "Take 1 more step: 7."], ["Point to 4, 5, 6 on the track.", "Say the next number: 7."],
           "“Counting on: the next number is 1 more.”", [NT(6, hide=[7]), {"k": "fingers", "n": 7}]),
    ],
    "ido": [_add(1, 3), _add(4, 2)],
    "wedo": [_add(6, 3), _add(9, 1),
             _S(["Show 5 cubes. Cover them with a cloth.", "Add some more under the cloth.", "Lift it: 8. Count on from 5: 6, 7, 8."], ["Point to 5 on a number track.", "Jump to 8. Count the jumps: 3."],
                "“First 5. Now 8. I added 3.”", [_DC(5, 3), _J(5, 3)]),
             _S(["Put 3 toy people in a box boat.", "Add people, counting on to 5: 4, 5.", "Count the new ones: 2."], ["Point to 3 on a number track.", "Jump to 5. Count the jumps: 2."],
                "“First 3. Now 5. 2 got in.”", [_DC(3, 2), _J(3, 2)])],
    "youdo": [
        _S(["Build the ten frame: 5 red and 2 yellow.", "Touch only the yellow ones: 1, 2."], ["Point to each yellow counter.", "Circle the number you said last: 2."],
           "“The yellow counters show how many were added: 2.”", [_DC(5, 2), {"k": "numcards", "from": 2, "to": 7}]),
        _S(["Put out 3 cubes. Add cubes to make 5.", "Count the new cubes: 2."], ["Point to 3 on a number track.", "Jump to 5. Count the jumps: 2."],
           "“First 3. Now 5. 2 were added.”", [_DC(3, 2), _J(3, 2)]),
        _S(["Put 6 red counters in a ten frame.", "Add yellow counters: 7, 8. Stop at 8.", "Color the same boxes yellow."], ["Point to the first empty box.", "Color it and say 7, then 8."],
           "“Count on from 6 to 8: 2 were added.”", [_DC(6, 2), _J(6, 2)]),
        _S(["Put 4 toy ducks on a blue paper pond.", "Add ducks, counting on: 5, 6, 7.", "Count the new ducks: 3."], ["Draw 1 duck at a time.", "Say 5, 6, 7. Stop at 7."],
           "“First 4. Now 7. 3 were added.”", [_DC(4, 3), _J(4, 3)]),
    ],
    "exit": [_add(4, 3)],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Touch each counter.", "Say one number for each.", "The last number is how many: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 counters.”", tier2="Count the top row: 5, then 1 more.",
        watch="Counting the empty boxes. Response: “Count only the counters.”", tools=[TF(6)],
        support=_S(["Put 6 counters in a real ten frame.", "Count the full row: 5. Then 6."], ["Cross off each counter as you count.", "Say the last number: 6."],
                   "“5 and 1 more: 6.”", [TF(6), {"k": "fingers", "n": 6}])),
    _gd(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
        point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for heavier.",
        tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the feather, the side that is up. Response: “Heavy goes down.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
        support=_S(["Put a feather and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                   "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
    _gd(intro="In this box we count the cubes.", steps=["Count 10 cubes: a full ten.", "Count on the rest: 11 to 16.", "Circle 16."],
        point="16 is 10 and 6 more.", ell="Frame: “There are 16 cubes. 10 and 6.”", tier2="Snap a tower of 10, then count on.",
        watch="Circling 6. Response: “Did you count the ten too? 10 and 6 is 16.”", tools=[{"k": "tenframe", "count": 10, "count2": 6}, {"k": "cube", "n": 16}],
        support=_S(["Build a tower of 16 cubes: a ten and 6.", "Count the ten: 10. Count on: 11 to 16."], ["Fill a ten frame, then 6 in a second frame.", "Say 10, then 11 to 16."],
                   "“10 and 6 more: 16.”", [{"k": "tenframe", "count": 10, "count2": 6}, {"k": "cube", "towers": [10, 6]}])),
    _gd(intro="In this box we find what comes after 29.", steps=["Say: 27, 28, 29.", "Say the next number.", "Circle 30."],
        point="After 29 comes 30: a new ten.", ell="Frame: “After 29 comes 30.”", tier2="Count along a 0 to 30 track with a finger.",
        watch="Circling 20. Response: “Say it again: 28, 29 ...?”", tools=[{"k": "numbertrack", "from": 27, "to": 30, "hide": [30]}],
        support=_S(["Walk along a floor number track: 27, 28, 29.", "Take 1 more step: 30."], ["Point to 27, 28, 29.", "Say the next number: 30."],
                   "“After 29 comes 30.”", [{"k": "numbertrack", "from": 27, "to": 30, "hide": [30]}, {"k": "hundred", "end": 100, "window": [21, 30], "shade": [30]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. How many did I add (change unknown): the ten frame with first (red) and added (yellow),
# storymat (planned: act out "first ..., now ..." with the change as "?"), and the number track counting on.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TF, NT = bt.TF, bt.NT
A = lambda a, b, scene="plate", item="counter": [TF(a, b - a), bt.SM(scene, item, a, "?", "join"), NT(0, 10, marker=a)]
S = lambda a, b: (TF(a, b - a), NT(0, 10, marker=a))
_sb(L, {
    "warm": [[TF(6), bt.CM(6, "counter", "line"), bt.FG(6)], [o("warm", 1), bt.BAL(["leaf"], ["leaf"])],
             [o("warm", 2), bt.CU(10, 6), bt.RK(16)], [o("warm", 3), bt.HU(100, window=[21, 30], shade=[30])]],
    "prereq": [[TF(6, 3), bt.SM("plate", "counter", 6, 3, "join"), NT(0, 10, marker=6)], [o("prereq", 1), bt.FG(7), bt.RK(7)]],
    "ido": [A(1, 4, "plate", "marble"), A(4, 6, "plate", "marble")],
    "wedo": [A(6, 9), A(9, 10), [bt.PMAT(8, [5, "?"], hide="part"), TF(5, 3), NT(0, 10, marker=5)], A(3, 5, "bus", "person")],
    "youdo": [[TF(5, 2), bt.NC(2, 7), bt.DC(7, "frame", parts=[5, 2])], A(3, 5, "plate", "cube"), A(6, 8), A(4, 7, "pond", "duck")],
    "exit": [A(4, 7)],
})
_sst(L, {
    "warm": [(TF(6), bt.FG(6)), (o("warm", 1), o("warm", 1)), (bt.CU(10, 6), o("warm", 2)), (o("warm", 3), bt.HU(100, window=[21, 30], shade=[30]))],
    "prereq": [S(6, 9), (o("prereq", 1), bt.FG(7))],
    "ido": [S(1, 4), S(4, 6)],
    "wedo": [S(6, 9), S(9, 10), (bt.PMAT(8, [5, 3], hide="part"), NT(0, 10, marker=5)), (bt.SM("bus", "person", 3, 2, "join"), NT(0, 10, marker=3))],
    "youdo": [(TF(5, 2), bt.NC(2, 7)), (bt.CU(3, 2), NT(0, 10, marker=3)), S(6, 8), (bt.SM("pond", "duck", 4, 3, "join"), NT(0, 10, marker=4))],
    "exit": [S(4, 7)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cubes.', choices=[15, 16, 17], answer=16, correct_when='Points to or taps 16: 16 (10 and 6)', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
        dict(mode='tap', card='number', prompt='Point to the number that comes after 29.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numbertrack', 'from': 27, 'to': 30, 'hide': [30]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'tenframe', 'count': 6, 'count2': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'marker': 6, 'hide': [7]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “First there was 1. Now there are 4. 3 were added.”', tool={'k': 'tenframe', 'count': 1, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. “2 were added.”', tool={'k': 'tenframe', 'count': 4, 'count2': 2}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 6, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1. “1 was added.”', tool={'k': 'tenframe', 'count': 9, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “I added 3.”', tool={'k': 'partmat', 'whole': 8, 'parts': [5, '?'], 'hide': 'part'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 got in', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many were added.', choices=[7, 2, 5], answer=2, correct_when='Points to or taps 2: 2 (in the middle)', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many were added.', choices=[2, 5, 3], answer=2, correct_when='Points to or taps 2: 2 (on the left)', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='build', prompt='Use counters on the ten frame to show yellow counters to make 8.', correct_when='Builds it: 2 counters colored yellow: 2 were added', tool={'k': 'tenframe', 'count': 6, 'count2': 2}),
        dict(mode='build', prompt='Use counters on the ten frame to show more ducks to make 7.', correct_when='Builds it: 3 ducks drawn: 3 were added', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many you added.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (the 3 card): 3 were added. Then: “I had 6, now I have 6”: 0 were added', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
    ],
})
