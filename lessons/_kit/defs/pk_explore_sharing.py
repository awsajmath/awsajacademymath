"""PK4 · Explore sharing (WRM Reception Summer Block 4 Step 1).
Sources: the teaching slides (we need to share the strawberries between 2 children: it is not fair because you have
more than me; let's share them one at a time; pinecones in 2 hoops and dinosaurs on 2 mats: it is fair because we both
have the same number; Your turn: a bowl of strawberries and 2 plates, a handful on each plate: is it fair? how can you
make it fair? what if there are 3 plates?), the step page and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, line_of
from defs._pk_b8 import (set_warm, V, plate, share_row, to_share, hoop, pile, thumbs, opts, arrow, attach, guide, RED, BLU)

EG = lambda groups, each, item: [{"k": "equalgroups", "groups": groups, "each": each, "total": groups * each, "item": item},
                                 {"k": "counters", "n": groups * each, "color": "red"}]
PAIR = lambda a, b, kind="cookie", s=50: frame(side(plate(a, kind, s, w=170), plate(b, kind, s, w=170), gap=20), pad=10)

L = dict(
    id="PK_Explore_sharing", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "tenframe"],
    grade="PK4",
    title="Explore sharing",
    ican="I can share so it is fair.",
    ccss="K.CC.B.5 (readiness)",
    wrm="WRM Reception · Summer Block 4 · Step 1",
    prereq=[
        dict(q=f'Count the strawberries.{V(line_of("strawberry", 5, s=64, gap=16))}', a="5", slide="Count the strawberries."),
        dict(q=f'Circle the plate with <b>more</b>.{V(opts(plate(2, "apple", 54, w=160), plate(4, "apple", 54, w=160), gap=24))}', a="the plate with 4 apples (on the right)", slide="Circle the plate with more."),
    ],
    intro=dict(
        vocab=[("share", "give out to each one"), ("fair", "each one has the same"), ("not fair", "one has more")],
        svg=share_row([3, 3], "child", "strawberry", s=46, ws=110, w=180),
        rule="It is fair when each one has the same.",
        stem="It is fair because we have the same.",
    ),
    ido=[
        dict(prompt="Is it fair?", svg=share_row([4, 2], "child", "strawberry", s=48, ws=120, w=200),
             a="not fair. “It is not fair because you have more than me.”",
             notes="SAY: 'We need to share 6 strawberries between 2 children.' Point to the plates. Count each: 4 and 2. "
                   "ASK: 'Is it fair? How do you know?' Model: 'It is not fair because you have more than me.'"),
        dict(prompt="Share them one at a time. One for you, one for me.", svg=to_share(6, 2, "strawberry", who="child", s=50, ws=110, w=190),
             a="3 each. “It is fair because we have the same.”",
             notes="Put the 6 strawberries back in the bowl. SAY: 'One for you, one for me.' Deal one at a time onto the 2 plates. "
                   "Keep going until the bowl is empty. Count each plate: 3 and 3. All say: 'It is fair because we have the same.'"),
    ],
    wedo=[
        dict(prompt="Is it fair? How do you know?", svg=side(hoop(4, "shell", 52, w=200), hoop(4, "shell", 52, w=200, col="#2f6fd1"), gap=40),
             a="fair: 4 shells and 4 shells",
             notes="Two children share 8 shells into 2 hoops, one at a time. ASK: 'Is it fair?' Count each hoop together: 4 and 4. "
                   "All say: 'It is fair because we have the same number.'"),
        dict(prompt="Is it fair? How do you know?", svg=side(hoop(3, "car", 56, w=200, col="#3f9b3a"), hoop(3, "car", 56, w=200, col="#3f9b3a"), gap=40),
             a="fair: 3 cars and 3 cars",
             notes="Share 6 toy cars onto 2 mats. ASK: 'Is it fair?' Children check by counting or by lining the cars up side by side. "
                   "Frame: 'It is fair because ___.'"),
        dict(prompt="It is not fair. How can we make it fair?", svg=share_row([5, 3], "teddy", "cookie", s=46, ws=110, w=200),
             a="move 1 cookie: 4 and 4",
             notes="Put a handful on each plate without counting: 5 and 3. ASK: 'Is it fair?' (no) 'How can we make it fair?' "
                   "A child moves 1 cookie. Count: 4 and 4. All say: 'Now it is fair. We both have the same.'"),
        dict(prompt="What if there are 3 plates? Share the dates.", svg=to_share(9, 3, "date", s=50, ws=96, w=150),
             a="3 dates on each plate",
             notes="Put out 3 plates. Deal the dates one at a time: 'One for you, one for you, one for you.' Keep going until none are left. "
                   "Count each plate: 3, 3, 3. ASK: 'Is it fair?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the plates that are fair.", svg=stack(PAIR(3, 3), PAIR(4, 2), gap=24, write=True),
             a="the top plates (3 and 3)"),
        dict(stars=1, prompt="Compare the plates. Circle yes if it is fair.", svg=stack(PAIR(3, 1, "apple"), thumbs(80), gap=24),
             a="no (3 and 1: one plate has more)"),
        dict(stars=2, prompt="Share the 4 cookies. Draw them on the plates.", svg=to_share(4, 2, "cookie", s=56, ws=100, w=190),
             a="2 cookies on each plate"),
        dict(stars=3, prompt="Share the 6 apples. Draw them on the 3 plates.", svg=to_share(6, 3, "apple", s=52, ws=90, w=150),
             a="2 apples on each plate"),
    ],
    exit=[
        dict(wide=True, prompt="Compare the plates. Circle yes if it is fair.", svg=side(PAIR(5, 2, "strawberry", 46), thumbs(90), gap=50, write=True), work="",
             a="no (5 and 2); then the child shares 4 objects between 2 friends: 2 and 2"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will share things so it is fair."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 4 · Step 1 · Explore sharing"
L["guide_url"] = "https://drive.google.com/file/d/1dyralmnCjqNryjXHTHueZF6xTYH4fxKi/view"
L["guide"] = guide(
    one_line="Sharing is fair when each group has the same amount: “It is fair because we have the same.” “It is not fair because you have more than me.”",
    dnm="judge fair by counting or matching, not by how big the pile looks.",
    model="Real objects dealt “one for you, one for me” onto 2 plates or into 2 hoops.",
    avoid="The ÷ sign and the word “divide”. Grouping (Step 3).",
    warm="",
    check=["Count 5 strawberries.", "Point to the plate with more (compare amounts)."],
    gate="if a child cannot count 5 objects or say which has more, count and compare 2 small sets first.",
    words=["<b>share</b> = give out to each one", "<b>fair</b> = each one has the same", "<b>not fair</b> = one has more"],
    tw=["“Do all the plates have the same amount?”", "“How can you make it fair?”", "“One for you, one for me.”"],
    resources="Plates and hoops, real fruit or play food, shells, toy cars, teddies, a bowl.",
    ido_route=["4 and 2: not fair. Say why.", "Share one at a time: 3 and 3, fair.", "Count each plate to check."],
    ido_watch=["<b>Says fair because the piles look the same size:</b> “Count each plate. Same number?”"],
    wedo="Shells in hoops, cars on mats, make 5 and 3 fair, then share between 3 plates.",
    wedo_watch=["<b>Puts a handful on each plate:</b> model “one for you, one for me” slowly."],
    youdo="Read each prompt aloud. Counters and 2 paper plates on the tables: children share real counters, then draw.",
    skip="Protect: fair or not fair, and why; share 4 between 2. Leave 3 plates (★★★) for later.",
    exit_items=["“Share 4 objects between 2 friends fairly. How many each?” (2 and 2)", "“One plate has 5, one has 2. Fair or not?” (not fair: one has more)"],
    show_call="Hold up 2 plates, one with more: “Is this fair? Show me how to make it fair.”",
    stems="“It is fair because we have the same.” “It is not fair because ___ has more.” “Now it is fair.”",
    support="Start with 2 for you, 2 for me. Line the 2 sets up side by side to compare.")
attach(L,
    prereq=[
        _gd(intro="We count the strawberries.", steps=["Touch each strawberry.", "Say one number for each.", "Say the last number: 5."], tools=[{"k": "counters", "n": 5, "color": "red"}],
            point="Count 5: one touch, one number. The last number is how many.", say="“How many strawberries? How do you know?”", ell="Frame: “There are 5 strawberries.”", tier2="Put a counter on each one.",
            watch="Skipping one. Response: “Touch each one. Put a counter on it.”"),
        _gd(intro="We find the plate with more.", steps=["Count each plate.", "Find the bigger number.", "Circle that plate."], tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Compare 2 amounts: line them up; the plate with some left over has more.", say="“Which plate has more? How do you know?”", ell="Frame: “This plate has more.”", tier2="Line the apples up side by side.",
            watch="Circling the plate with fewer. Response: “Line them up. Which plate has some with no partner?”",
            stuck="Gate: compare 2 small sets with real objects first."),
    ],
    ido=[
        _gd(intro="We look at 2 plates. Is it fair?", steps=["Count each plate: 4 and 2.", "Compare.", "Say: “It is not fair.”", "Say why."],
            tools=EG(2, 3, "strawberries"),
            point="Not fair: one has more. Line them up and some strawberries have no partner.", say="“Is it fair? How do you know?”", student="“It is not fair because you have more than me.”",
            ell="Thumbs up for fair, thumbs down for not fair.", tier2="Line the 2 sets up side by side.",
            watch="Judging by the plate size. Response: “The plate does not matter. Count the strawberries.”"),
        _gd(intro="We share one at a time.", steps=["Say: one for you, one for me.", "Put 1 on each plate.", "Keep going until none are left.", "Count: 3 and 3."],
            tools=EG(2, 3, "strawberries"),
            point="Deal one at a time to make it fair: each gets one, then one again, so the plates stay the same.", say="“One for you, one for me. Why does this make it fair?”", student="“It is fair because we have the same.”",
            ell="Chant “one for you, one for me” together.", tier2="Hand-over-hand dealing.",
            watch="Putting 2 on one plate. Response: “One each. Then again. Then both plates stay the same.”"),
    ],
    wedo=[
        _gd(intro="We check the shells in 2 hoops.", steps=["Count the shells in each hoop.", "Same number?", "Say: fair."],
            tools=EG(2, 4, "shells"),
            point="Fair: the same number in each hoop, 4 and 4.", say="“Is it fair? How do you know?”", student="“It is fair because we have the same number.”",
            ell="Frame: “It is fair because ___.”", tier2="Match the shells one to one.",
            watch="Counting one hoop only. Response: “Fair compares both. Now count the other hoop.”"),
        _gd(intro="We check the cars on 2 mats.", steps=["Count each mat.", "Or line the cars up.", "Say if it is fair."],
            tools=EG(2, 3, "cars"),
            point="Check by counting or matching: 3 and 3, every car has a partner.", say="“How do you know?”", student="“We both have 3.”",
            ell="Frame: “We both have ___.”", tier2="Line up the cars in 2 rows.",
            watch="Saying not fair (cars point different ways). Response: “The way they point does not matter. Count them. Same number?”"),
        _gd(intro="It is not fair. We make it fair.", steps=["Count: 5 and 3.", "Move 1 cookie.", "Count: 4 and 4.", "Say: now it is fair."],
            tools=EG(2, 4, "cookies"),
            point="Move one to make it fair: 5 and 3 becomes 4 and 4, because one leaves the big plate and joins the small one.", say="“How can we make it fair? Why does moving one work?”", student="“Now it is fair. We both have 4.”",
            ell="Frame: “Now it is fair.”", tier2="Use real cookies or counters.",
            watch="Adding a new cookie. Response: “Use only these cookies. Move one from the plate with more.”"),
        _gd(intro="We share between 3 plates.", steps=["Put 1 on each plate.", "Again.", "Stop when none are left.", "Count: 3, 3, 3."],
            tools=EG(3, 3, "dates"),
            point="Share between 3: one for each plate, then again, so every plate gets the same.", say="“What if there are 3 plates? How do we keep it fair?”", student="“Each plate has 3.”",
            ell="Frame: “Each plate has ___.”", tier2="Point to each plate as you deal.",
            watch="Missing a plate. Response: “One for each plate. Point to each one, so no plate is missed.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the fair plates.", steps=["Count the top plates.", "Count the bottom plates.", "Circle the fair plates."],
            tools=EG(2, 3, "cookies"),
            point="Fair: the same number on each plate, 3 and 3.", ell="Frame: “It is fair because they have the same.”", tier2="Put a counter on each cookie.",
            tell="“Count both plates.”", watch="Circling 4 and 2. Response: “Same number? Count. 4 and 2 are not the same.”"),
        _gd(intro="In this problem we say if it is fair.", steps=["Count each plate: 3 and 1.", "Same number?", "Circle no."],
            tools=EG(2, 2, "apples"),
            point="Not fair: 3 and 1 are not the same; one plate has more.", ell="Frame: “It is not fair because this plate has more.”", tier2="Match the apples one to one.",
            tell="“Fair means the same.”", watch="Circling yes. Response: “Is 3 the same as 1? Match them: 2 apples have no partner.”"),
        _gd(intro="In this problem we share 4 cookies.", steps=["Draw 1 cookie on each plate.", "Draw 1 more on each plate.", "Count: 2 and 2."],
            tools=EG(2, 2, "cookies"),
            point="★★ Share 4 between 2 one at a time: 2 each, so it is fair.", ell="Frame: “Each plate has 2.”", tier2="Share 4 real counters first.",
            tell="“One for this plate, one for that plate.”", watch="Drawing 3 and 1. Response: “Is it fair? Count. Share one at a time.”"),
        _gd(intro="In this problem we share 6 apples on 3 plates.", steps=["Draw 1 apple on each plate.", "Draw 1 more on each plate.", "Count: 2, 2, 2."],
            tools=EG(3, 2, "apples"),
            point="★★★ Share 6 between 3, one each at a time: 2 on each plate.", ell="Frame: “Each plate has 2.”", tier2="Cross out each apple as you draw it.",
            tell="“Cross out each apple you share.”", watch="Filling the first plate. Response: “One for each plate, then again, so they stay the same.”",
            reveals="Can deal one at a time to more than 2 groups."),
    ],
    exit=[
        _gd(intro="Look at the 2 plates. Is it fair?",
            steps=["Count each plate: 5 and 2.", "Circle yes or no.", "Say why.", "Then share 4 objects between 2."],
            tools=EG(2, 2, "objects"),
            point="Judge fair or not fair, say how you know, and make a fair share.", reveals="Says not fair, one has more; shares 4 as 2 and 2.",
            ell="Frame: “It is not fair because ___.”", tier2="Allow real objects.",
            watch="Says fair because both plates have some. Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "explore_sharing")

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


def _fair(a, b, what, ok):
    """support card: is a and b fair?"""
    if ok:
        return _S([f"Put {a} {what} on one plate and {b} on the other.", "Take one from each plate at the same time.", "Both run out together: fair."],
                  [f"Write the number under each plate: {a} and {b}.", "The same number: fair."],
                  f"“{a} and {b}: we have the same, so it is fair.”", EG(2, a, what))
    return _S([f"Put {a} {what} on one plate and {b} on the other.", "Match them one to one.", f"{a - b} {'is' if a - b == 1 else 'are'} left with no match: not fair."],
              [f"Write the number under each plate: {a} and {b}.", "Not the same number: not fair."],
              f"“{a} and {b}: one plate has more, so it is not fair.”", [{"k": "compare", "a": a, "b": b}, {"k": "counters", "n": a + b, "color": "red"}])


_sup26(L, {
    "prereq": [
        _S(["Put a counter on each strawberry.", "Move each one off as you count: 1 to 5."], ["Check off each strawberry as you count.", "Say the last number: 5."],
           "“The last number tells how many: 5.”", [{"k": "counters", "n": 5, "color": "red"}, {"k": "fingers", "n": 5}]),
        _S(["Put 2 apples on one plate and 4 on the other.", "Match them one to one.", "2 apples have no match: that plate has more."], ["Draw a line from each apple to one on the other plate.", "Circle the plate with apples left over."],
           "“4 is more than 2. That plate has more.”", [{"k": "compare", "a": 2, "b": 4}, {"k": "counters", "n": 6, "color": "red"}]),
    ],
    "ido": [
        _fair(4, 2, "strawberries", False),
        _S(["Put 6 strawberries in a bowl.", "Deal them onto 2 plates: one for you, one for me.", "Stop when the bowl is empty. Count: 3 and 3."], ["Draw 2 plates.", "Draw 1 dot on each plate, again and again, until 6 dots.", "Count each plate: 3."],
           "“One at a time keeps it fair: 3 and 3.”", EG(2, 3, "strawberries")),
    ],
    "wedo": [
        _fair(4, 4, "shells", True),
        _fair(3, 3, "cars", True),
        _S(["Put 5 cookies on one plate and 3 on the other.", "Match them one to one: 2 have no match.", "Move 1 cookie to the other plate. Count: 4 and 4."], ["Write 5 and 3 under the plates.", "Cross out 1 cookie on the 5 plate and draw it on the 3 plate."],
           "“Move 1 from the plate with more: 4 and 4. Now it is fair.”", EG(2, 4, "cookies") + [{"k": "compare", "a": 5, "b": 3}]),
        _S(["Put 9 dates in a bowl and 3 plates out.", "Deal them: one for you, one for you, one for you.", "Stop when the bowl is empty. Count: 3, 3, 3."], ["Draw 3 plates.", "Draw 1 dot on each plate, again and again, until 9 dots."],
           "“Every plate gets one each time, so it stays fair.”", EG(3, 3, "dates")),
    ],
    "youdo": [
        _S(["Put cookies on 2 pairs of plates: 3 and 3, 4 and 2.", "Match each pair one to one."], ["Write the number under each plate.", "Circle the pair with the same numbers: 3 and 3."],
           "“3 and 3: the same, so it is fair.”", EG(2, 3, "cookies") + [{"k": "compare", "a": 4, "b": 2}]),
        _fair(3, 1, "apples", False),
        _S(["Deal 4 real cookies onto 2 plates: one for you, one for me.", "Count: 2 and 2."], ["Cross out a cookie, draw it on a plate.", "Cross out the next, draw it on the other plate. Again."],
           "“One at a time: 2 and 2. It is fair.”", EG(2, 2, "cookies")),
        _S(["Deal 6 apples onto 3 plates: one for each plate, again.", "Count each plate: 2, 2, 2."], ["Cross out an apple, draw it on a plate.", "Go around the 3 plates until all 6 are drawn."],
           "“Go around the plates one at a time: 2 on each.”", EG(3, 2, "apples")),
    ],
    "exit": [
        _S(["Put 5 strawberries on one plate and 2 on the other.", "Match them one to one: 3 have no match.", "Not fair. Then share 4 between 2 friends: 2 and 2."], ["Write 5 and 2 under the plates.", "Not the same: circle no."],
           "“5 and 2: one plate has more, so it is not fair.”", [{"k": "compare", "a": 5, "b": 2}] + EG(2, 2, "objects")),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each finger.", "The last number is how many: 5."],
          point="The last number we say tells how many fingers: 5. A whole hand is 5.", ell="Frame: “There are 5 fingers.”", tier2="Children hold up the same fingers and count them.",
          watch="Missing the thumb. Response: “Count the thumb too.”", tools=[{"k": "fingers", "n": 5}],
          support=_S(["Hold up a whole hand.", "Touch each finger as you count: 1 to 5."], ["Draw around your hand.", "Check off each finger as you count."],
                     "“A whole hand is 5.”", [{"k": "fingers", "n": 5, "hide": True}, {"k": "counters", "n": 5, "color": "red"}])),
    _gd26(intro="In this box we find the 2 squares.", steps=["Look at each shape.", "Count the sides: 4 sides the same.", "Circle both squares, even the turned one."],
          point="A turned square is still a square: 4 sides, all the same.", ell="Frame: “This is a square. It is turned.”", tier2="Turn a real square tile.",
          watch="Missing the turned square. Response: “Turn it in your head. Count the sides.”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", {"name": "square", "rotate": 45}, "triangle"], "hideNames": True}],
          support=_S(["Hold a square tile.", "Turn it on its corner.", "Count the sides again: still 4, all the same."], ["Number the 4 sides on each shape.", "Circle each shape with 4 same sides."],
                     "“Turning does not change the shape. It is still a square.”", [{"k": "shapes2d", "shapes": ["square", {"name": "square", "rotate": 45}], "show": ["sides"]}])),
    _gd26(intro="In this box we count the counters.", steps=["Say 10 for the full ten frame.", "Count on the others: 11, 12, 13.", "There are 13."],
          point="A full ten frame is 10. Then we count on: 11, 12, 13.", ell="Frame: “10 and 3 more is 13.”", tier2="Touch each counter after the frame.",
          watch="Counting all from 1 and losing count. Response: “The full frame is 10. Count on from 10.”", tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=_S(["Fill a ten frame with 10 counters.", "Put 3 more beside it.", "Say 10, then count on: 11, 12, 13."], ["Point to the full frame: 10.", "Check off the others as you count on."],
                     "“10 and 3 more: 13.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numbertrack", "from": 10, "to": 13, "marker": 10}])),
    _gd26(intro="In this box we find the empty cup.", steps=["Look at the water in each cup.", "Find the cup with no water.", "Circle it."],
          point="Empty means nothing inside: no water.", ell="Frame: “This cup is empty.” Turn a real cup upside down: empty.", tier2="Show a real empty cup.",
          watch="Circling the cup with a little water. Response: “Is there any water? Empty means none.”", tools=[{"k": "jug", "scale": False, "jugs": [0.7, 1, 0]}],
          support=_S(["Pour water into 2 cups and leave 1 cup empty.", "Look inside each cup: is there water?"], ["Point to the bottom of each cup.", "Circle the cup with no water."],
                     "“No water at all: empty.”", [{"k": "jug", "scale": False, "jugs": [0.7, 1, 0]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Fair or not fair: matchline (planned: pair the two plates one to one, left-overs glow)
# with compare (built) and equal groups; sharing out: equalgroups (plates), counters dealt in rows.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
ML, EG, CT, CP = bt.ML, bt.EG, bt.CT, bt.CP
_sb(L, {
    "warm": [[bt.FG(5), bt.CM(5, "counter", "line"), bt.DC(5)],
             [o("warm", 1), c("warm", 1), bt.PB(["square", "square"])],
             [o("warm", 2), bt.NT(10, 13, marker=10), bt.RK(13)],
             [o("warm", 3), bt.JG(1, 0)]],
    "prereq": [[bt.CM(5, "strawberry", "line"), CT(5), bt.FG(5)],
               [ML(2, 4, "apple"), CP(2, 4), CT(6, rows=2)]],
    "ido": [[ML(4, 2, "strawberry"), CP(4, 2), EG(2, 3, 6, "strawberries")],
            [EG(2, 3, 6, "strawberries"), CT(6, rows=2), ML(3, 3, "strawberry")]],
    "wedo": [[ML(4, 4, "shell"), EG(2, 4, 8, "shells"), CP(4, 4)],
             [ML(3, 3, "car"), EG(2, 3, 6, "cars"), CP(3, 3)],
             [ML(5, 3, "cookie"), CP(5, 3), EG(2, 4, 8, "cookies")],
             [EG(3, 3, 9, "dates"), CT(9, rows=3), bt.DC(9, "dice")]],
    "youdo": [[ML(3, 3, "cookie"), ML(4, 2, "cookie"), EG(2, 3, 6, "cookies")],
              [ML(3, 1, "apple"), CP(3, 1), EG(2, 2, 4, "apples")],
              [EG(2, 2, 4, "cookies"), CT(4, rows=2), ML(2, 2, "cookie")],
              [EG(3, 2, 6, "apples"), CT(6, rows=3)]],
    "exit": [[ML(5, 2, "strawberry"), CP(5, 2), EG(2, 2, 4, "objects")]],
})
_sst(L, {
    "warm": [(bt.FG(5), bt.CM(5, "counter", "line")), (bt.PB(["square"]), c("warm", 1)), (o("warm", 2), bt.NT(10, 13, marker=10)), (o("warm", 3), o("warm", 3))],
    "prereq": [(CT(5), bt.CM(5, "strawberry", "line")), (ML(2, 4, "apple"), CP(2, 4))],
    "ido": [(ML(4, 2, "strawberry"), CP(4, 2)), (EG(2, 3, 6, "strawberries"), CT(6, rows=2))],
    "wedo": [(ML(4, 4, "shell"), CP(4, 4)), (ML(3, 3, "car"), CP(3, 3)), (ML(5, 3, "cookie"), EG(2, 4, 8, "cookies")), (EG(3, 3, 9, "dates"), CT(9, rows=3))],
    "youdo": [(ML(4, 2, "cookie"), CP(3, 3)), (ML(3, 1, "apple"), CP(3, 1)), (EG(2, 2, 4, "cookies"), CT(4, rows=2)), (EG(3, 2, 6, "apples"), CT(6, rows=3))],
    "exit": [(ML(5, 2, "strawberry"), CP(5, 2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fingers', 'n': 5}),
        dict(mode='point', prompt='Point to the 2 squares.', correct_when='Points to the 2 squares (one is turned)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', {'name': 'square', 'rotate': 45}, 'triangle'], 'hideNames': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the 13 card): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='point', prompt='Point to the empty cup.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cup on the right', tool={'k': 'jug', 'scale': False, 'jugs': [0.7, 1, 0]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many strawberries on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'strawberry', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the plate with more.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the plate with 4 apples (on the right)', tool={'k': 'matchline', 'a': 2, 'b': 4, 'kind_a': 'apple', 'kind_b': 'apple'}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it fair?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): not fair. “It is not fair because you have more than me.”', tool={'k': 'matchline', 'a': 4, 'b': 2, 'kind_a': 'strawberry', 'kind_b': 'strawberry'}),
        dict(mode='build', prompt='Share them one at a time.', correct_when='Builds it: 3 each. “It is fair because we have the same.”', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'strawberries'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: how do you know?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): fair: 4 shells and 4 shells', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'shell', 'kind_b': 'shell'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: how do you know?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): fair: 3 cars and 3 cars', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'car', 'kind_b': 'car'}),
        dict(mode='build', prompt='Move cookies to make it fair.', correct_when='Builds it: moves 1 cookie from the 5 to the 3: 4 and 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'cookies'}),
        dict(mode='build', prompt='Share the dates.', correct_when='Builds it: 3 dates on each plate', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'dates'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the plates that are fair.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top plates (3 and 3)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'cookie', 'kind_b': 'cookie'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it fair?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no (3 and 1: one plate has more)', tool={'k': 'matchline', 'a': 3, 'b': 1, 'kind_a': 'apple', 'kind_b': 'apple'}),
        dict(mode='build', prompt='Share the 4 cookies.', correct_when='Builds it: 2 cookies on each plate', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'cookies'}),
        dict(mode='build', prompt='Share the 6 apples.', correct_when='Builds it: 2 apples on each plate', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'apples'}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it fair?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no (5 and 2); then the child shares 4 objects between 2 friends: 2 and 2', tool={'k': 'matchline', 'a': 5, 'b': 2, 'kind_a': 'strawberry', 'kind_b': 'strawberry'}),
    ],
})
