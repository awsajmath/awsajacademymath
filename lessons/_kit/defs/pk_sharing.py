"""PK4 · Sharing (WRM Reception Summer Block 4 Step 2).
Sources: the teaching slides (the bears share the picnic one at a time: there are 8 altogether, they are shared equally
between 2; 10 altogether; 6 shared between 2, then between 3 (Daddy Bear joins), then between 4 (the baby bears join):
any left over?; Your turn: teddies, plates and loose parts: share them fairly; are there any left over? what if
another teddy joins?), the step page and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, line_of
from defs._pk_b8 import (set_warm, V, plate, share_row, to_share, leftover, pile, thumbs, numcards, opts, attach, guide, crossed)

EG = lambda groups, each, item, rem=0: [{"k": "equalgroups", "groups": groups, "each": each, "total": groups * each + rem, "remainder": rem, "item": item},
                                        {"k": "counters", "n": groups * each + rem, "color": "red"}]
PAIR = lambda a, b, kind="cookie", s=50: frame(side(plate(a, kind, s, w=170), plate(b, kind, s, w=170), gap=20), pad=10)

L = dict(
    id="PK_Sharing", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "tenframe"],
    grade="PK4",
    title="Sharing",
    ican="I can share equally.",
    ccss="K.CC.B.5 (readiness)",
    wrm="WRM Reception · Summer Block 4 · Step 2",
    prereq=[
        dict(q=f'Compare the plates. Circle yes if it is fair.{V(stack(PAIR(2, 2, "apple"), thumbs(70), gap=16))}', a="yes (2 and 2)", slide="Compare the plates. Circle yes if it is fair."),
        dict(q=f'Count the shells.{V(crossed("shell", 8, 0, s=60, gap=14, per=4))}', a="8", slide="Count the shells."),
    ],
    intro=dict(
        vocab=[("share equally", "give the same to each"), ("each", "every one"), ("left over", "the ones still there at the end")],
        svg=share_row([3, 3], "teddy", "cookie", s=46, ws=100, w=170),
        rule="Share 1 at a time until none are left. Each one gets the same.",
        stem="There are ___ in each. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Share 6 shells between 2 teddies. Find how many each.", svg=stack(pile(6, "shell", 54), share_row([3, 3], "teddy", "shell", s=46, ws=100, w=180), gap=20),
             a="3 each. “There are 3 in each. There are 6 altogether.”",
             notes="Count the shells together: 6 altogether. SAY: 'One for this teddy, one for this teddy.' Deal one at a time until none are left. "
                   "Count each plate: 3 and 3. All say: 'They are shared equally between 2. There are 3 in each. There are 6 altogether.'"),
        dict(prompt="Share 10 buttons between 2 teddies. Find how many each.", svg=to_share(10, 2, "button", s=46, ws=100, w=200, per=5),
             a="5 each. “There are 5 in each. There are 10 altogether.”",
             notes="Children deal the 10 buttons one at a time. ASK: 'Are there any left?' Keep going until the pile is empty. "
                   "Count each plate: 5 and 5. All say the stem."),
    ],
    wedo=[
        dict(prompt="Daddy Bear joins. Share 6 dates between 3 teddies.", svg=to_share(6, 3, "date", s=48, ws=96, w=150),
             a="2 each. “There are 2 in each. There are 6 altogether.”",
             notes="Same 6 dates, 3 plates now. Deal one at a time to each teddy. Count: 2, 2, 2. ASK: 'More teddies: more or fewer each?' (fewer)"),
        dict(prompt="2 baby bears join. Share 6 dates between 4 teddies. Find the left over.", svg=leftover(1, 4, 2, "date", s=46, ws=86, w=130),
             a="1 each, 2 left over",
             notes="Deal the 6 dates to 4 teddies: 1 each, then 2 are still there. ASK: 'Can each teddy have another one?' (no) "
                   "SAY: 'There are 2 left over. That is OK.' Frame: 'There are 2 left over.'"),
        dict(prompt="Share 7 strawberries between 2 teddies. Find the left over.", svg=leftover(3, 2, 1, "strawberry", s=46, ws=100, w=170),
             a="3 each, 1 left over",
             notes="Children deal 7 strawberries to 2 teddies. ASK: 'How many in each?' (3) 'Any left over?' (1) "
                   "All say: 'There are 3 in each. There is 1 left over.'"),
        dict(prompt="Share 9 cookies between 3 teddies. Find how many each.", svg=to_share(9, 3, "cookie", s=46, ws=96, w=170, per=5),
             a="3 each. “There are 3 in each. There are 9 altogether.”",
             notes="A child deals the 9 cookies to 3 teddies. The class says 'one, one, one' each round. Count each plate: 3. "
                   "ASK: 'Any left over?' (no)"),
    ],
    youdo=[
        dict(stars=1, prompt="Share 4 cookies between 2 plates. Draw them.", svg=to_share(4, 2, "cookie", s=54, ws=96, w=200),
             a="2 cookies on each plate"),
        dict(stars=1, prompt="Share 3 apples between 3 teddies. Circle how many each.", svg=stack(to_share(3, 3, "apple", s=54, ws=84, w=150), numcards([1, 2, 3], w=64, h=76, fs=50), gap=16), multistep=False,
             a="1"),
        dict(stars=2, prompt="Share 8 buttons between 4 teddies. Draw them.", svg=to_share(8, 4, "button", s=44, ws=80, w=130, per=4),
             a="2 buttons on each plate"),
        dict(stars=3, prompt="Share 5 cookies between 2 plates. Circle the one left over.", svg=to_share(5, 2, "cookie", s=56, ws=96, w=200),
             a="2 on each plate; 1 cookie circled (left over)"),
    ],
    exit=[
        dict(wide=True, prompt="Share 8 cookies between 2 teddies. Draw them.", svg=to_share(8, 2, "cookie", s=54, ws=100, w=230, per=8), work="",
             a="4 on each plate (8 altogether)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will share things equally. We will find how many in each."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 4 · Step 2 · Sharing"
L["guide_url"] = "https://drive.google.com/file/d/1_LDNaiD8pG0wR8Uw3fPsosXVp4QSQTOz/view"
L["guide"] = guide(
    one_line="We share a set equally by giving 1 at a time until none are left: “They are shared equally between ___. There are ___ in each. There are ___ altogether.”",
    dnm="deal one at a time and keep going until the pile is empty. Sometimes some are left over, and that is OK.",
    model="Real loose parts dealt one for each teddy onto plates.",
    avoid="The ÷ sign, “divide” and grouping (Step 3). Making every example share evenly: left over is a learning point.",
    warm="",
    check=["Say if 2 plates are fair (Step 1).", "Count 8 shells."],
    gate="if a child cannot deal one for you, one for me with 4 objects, go back to Step 1 with 2 plates.",
    words=["<b>share equally</b> = give the same to each", "<b>each</b> = every one", "<b>left over</b> = the ones still there at the end"],
    tw=["“Share them equally. How many does each teddy get?”", "“Are there any left over?”", "“What will happen if another teddy joins?”"],
    resources="Teddies (4), plates, a picnic blanket, loose parts (shells, buttons, dates, cookies or counters).",
    ido_route=["6 between 2: 3 each.", "10 between 2: 5 each.", "Count each plate; say in each and altogether."],
    ido_watch=["<b>Puts a handful on one plate:</b> model “one ... one ... one” slowly."],
    wedo="Share 6 between 3, then between 4 (2 left over), 7 between 2 (1 left over), 9 between 3.",
    wedo_watch=["<b>Stops before the pile is empty:</b> “Keep sharing until none are left.”", "<b>Hides the left over one:</b> “Sometimes there is one left over. That is OK.”"],
    youdo="Read each prompt aloud. Counters, teddies and paper plates on the tables: share real counters, then draw.",
    skip="Protect: share between 2, count each plate. Leave 4 teddies (★★) and left over (★★★) until sharing between 2 is secure.",
    exit_items=["“Share 8 objects equally between 2. How many each?” (4 each, 8 altogether)", "“Share 7 between 2. Any left over?” (3 each, 1 left over)"],
    show_call="Give a child 6 objects and 2 teddies: “Share these equally. How many does each teddy get?”",
    stems="“There are ___ in each.” “There are ___ altogether.” “There is ___ left over.”",
    support="Cross out each one as you share it. Start with 4 between 2.")
attach(L,
    prereq=[
        _gd(intro="We say if the plates are fair.", steps=["Count each plate: 2 and 2.", "Same?", "Circle yes."], tools=EG(2, 2, "apples"),
            point="Fair means each plate has the same number (Step 1). Count both to check.", say="“Is it fair? How do you know?”", ell="Frame: “It is fair because we have the same.”", tier2="Match the apples one to one.",
            watch="Circling no. Response: “Count both plates.”"),
        _gd(intro="We count the shells.", steps=["Touch each shell.", "Say one number for each.", "Say the last number: 8."], tools=[{"k": "counters", "n": 8, "color": "red"}],
            point="Touch each shell once. The last number tells how many: 8.", say="“How many shells?”", ell="Frame: “There are 8 shells.”", tier2="Put a counter on each shell.",
            watch="Counting a shell twice. Response: “Touch each one once.”",
            stuck="Gate: practice one for you, one for me with 4 objects first."),
    ],
    ido=[
        _gd(intro="We share 6 shells between 2 teddies.", steps=["Count all: 6.", "Give 1 to each teddy.", "Again until none are left.", "Count each: 3."],
            tools=EG(2, 3, "shells"),
            point="Share one at a time, so each teddy gets the same. Stop when none are left.", say="“One for this teddy, one for this teddy. Is it fair?”", student="“There are 3 in each. There are 6 altogether.”",
            ell="Chant: one, one; one, one.", tier2="Hand-over-hand dealing.",
            watch="Dealing 2 at once. Response: “One at a time.”"),
        _gd(intro="We share 10 buttons between 2 teddies.", steps=["Deal one at a time.", "Check the pile: any left?", "Count each: 5.", "Say the stem."],
            tools=EG(2, 5, "buttons"),
            point="Keep going until none are left, so every button is shared.", say="“Are there any left?”", student="“There are 5 in each. There are 10 altogether.”",
            ell="Frame: “There are ___ in each.”", tier2="Cross out each button as it is shared.",
            watch="Stopping early. Response: “Look at the pile. Keep sharing.”"),
    ],
    wedo=[
        _gd(intro="We share 6 dates between 3 teddies.", steps=["Give 1 to each teddy.", "Again.", "Count each: 2."],
            tools=EG(3, 2, "dates"),
            point="The same 6 dates for more teddies: each teddy gets fewer.", say="“More or fewer each? Why?”", student="“There are 2 in each.”",
            ell="Frame: “There are ___ in each.”", tier2="Point to each teddy as you deal.",
            watch="Missing a teddy. Response: “Each teddy gets one.”"),
        _gd(intro="We share 6 dates between 4 teddies.", steps=["Give 1 to each teddy.", "Try again: not enough.", "Count the left over: 2."],
            tools=EG(4, 1, "dates", 2),
            point="Sometimes some are left over. Not every teddy can get one more, so to keep it fair they stay out.", say="“Can each teddy have another one?”", student="“There are 2 left over.”",
            ell="Frame: “There are ___ left over.”", tier2="Leave the left over dates in a red ring.",
            watch="Giving 2 teddies an extra one. Response: “Is it fair now?”"),
        _gd(intro="We share 7 strawberries between 2 teddies.", steps=["Deal one at a time.", "Count each: 3.", "Count the left over: 1."],
            tools=EG(2, 3, "strawberries", 1),
            point="1 is left over. If one teddy gets it, the share is not fair.", say="“Any left over?”", student="“There are 3 in each. There is 1 left over.”",
            ell="Frame: “There is 1 left over.”", tier2="Use real strawberries or counters.",
            watch="Hiding the left over one. Response: “That is OK. Say: 1 left over.”"),
        _gd(intro="We share 9 cookies between 3 teddies.", steps=["Say one, one, one each round.", "Count each: 3.", "Any left over? No."],
            tools=EG(3, 3, "cookies"),
            point="Give one to each of the 3 plates, then again. Count each plate: the same is fair.", say="“How many each?”", student="“There are 3 in each. There are 9 altogether.”",
            ell="Frame: “There are ___ altogether.”", tier2="Cross out each cookie as you share it.",
            watch="Unequal plates. Response: “Count each plate. Same number?”"),
    ],
    youdo=[
        _gd(intro="In this problem we share 4 cookies between 2 plates.", steps=["Cross out 1 cookie.", "Draw it on a plate.", "Do the same for the other plate.", "Keep going until none are left."],
            tools=EG(2, 2, "cookies"),
            point="Share 4 one at a time between 2. Each plate gets 2, the same, so it is fair.", ell="Frame: “There are 2 in each.”", tier2="Share real counters first.",
            tell="“Cross out each one you share.”", watch="Drawing 4 on each plate. Response: “Share these 4. Cross out as you go.”"),
        _gd(intro="In this problem we share 3 apples between 3 teddies.", steps=["Give 1 apple to each teddy.", "None are left.", "Count each: 1.", "Circle 1."],
            tools=EG(3, 1, "apples"),
            point="3 apples and 3 teddies: one each uses them all, so each teddy gets 1.", ell="Frame: “Each teddy gets 1.”", tier2="Give 3 real counters and 3 teddies.",
            tell="“Count one plate.”", watch="Circling 3 (altogether). Response: “How many on one plate?”"),
        _gd(intro="In this problem we share 8 buttons between 4 teddies.", steps=["Give 1 to each teddy.", "Again.", "Count each: 2."],
            tools=EG(4, 2, "buttons"),
            point="★★ One for each teddy, then again, so all 4 plates stay the same.", ell="Frame: “There are 2 in each.”", tier2="Cross out each button as you draw it.",
            tell="“One for each teddy, then again.”", watch="Filling the first plates. Response: “Each teddy gets one before anyone gets 2.”"),
        _gd(intro="In this problem we share 5 cookies and find the one left over.", steps=["Share one at a time.", "Draw 2 on each plate.", "Circle the cookie left over."],
            tools=EG(2, 2, "cookies", 1),
            point="★★★ 5 shared between 2 is 2 each and 1 left over. 3 and 2 is not fair.", ell="Frame: “There is 1 left over.”", tier2="Share 5 real counters.",
            tell="“Is there one with no plate?”", watch="Drawing 3 and 2. Response: “Is it equal? One is left over.”",
            reveals="Shares equally and names a left over."),
    ],
    exit=[
        _gd(intro="Share 8 cookies between 2 teddies.",
            steps=["Share one at a time.", "Draw them on the plates.", "Count each: 4.", "Then share 7 between 2."],
            tools=EG(2, 4, "cookies"),
            point="Share equally and count each group; notice a left over.", reveals="Draws 4 and 4; says 3 each, 1 left over for 7.",
            ell="Frame: “There are ___ in each.”", tier2="Allow real counters.",
            watch="Unequal plates. Note it; do not correct during the exit ticket."),
    ])
# qw7 practice level: box 3 was 4 frogs and 2 more (combining past 5); PK warm-ups combine to 5 -> 4 apples and 1 more.
# Same steps as _pk_b8.set_warm(L, "sharing") with the "apples" box in place of "frogs" (def-only; the shared SETS stays as it is).
from defs import _pk_b8 as _b8
_W8 = _b8._warms()
_items = [_W8[k] for k in ("tf6", "cut2", "apples", "shorter_t")]
L["warm4"] = [w for w, _ in _items]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
L["warm_domains"] = list(dict.fromkeys(w["strand"] for w in L["warm4"]))
_rot = ", ".join(f'{w["slide"].rstrip(".?")} ({w["when"]})' for w in L["warm4"])
L["guide"]["Warm-up"] = (f'<h4>Warm-up</h4><p>4 boxes, 4 minutes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. '
                         f'Read every box aloud; children point first, then circle or say. Rotate: {_rot}.</p>')
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
                      steps=["Read box 1 and box 2 aloud.", "Children point, then circle.", "Then box 3 and box 4.", "Check the answers together."],
                      point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every box aloud. Help: " + " ".join(h for _, h in _items))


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


def _SH(n, g, item, each, rem=0, say=None):
    """a sharing card: deal n real things to g teddies one at a time; draw 1 dot on each plate per round."""
    c = [f"Put {n} real {item} and {g} teddies on plates.", "Give 1 to each teddy, then again.", f"Stop when none are left. Count each plate: {each}."]
    v = [f"Draw {g} circles for the plates.", f"Cross out 1 {dict(strawberries='strawberry').get(item, item[:-1])} at a time and draw a dot on the next plate.", f"Count the dots on each plate: {each}."]
    if rem:
        c[2] = f"Stop when you cannot give every teddy one more. Count each plate: {each}. {rem} left over."
        v.append(f"Ring the {rem} left over.")
    return _S(c, v, say or f"“One at a time, so each teddy gets the same: {each} each.”", EG(g, each, item, rem)[:1] + [{"k": "counters", "n": n, "color": "red"}])


_add26(L, {
    "prereq": [
        _S(["Put 2 real apples on each of 2 plates.", "Take 1 from each plate at the same time: 1 and 1, 1 and 1. None left on both."], ["Draw a line from each apple on one plate to an apple on the other.", "No apple has no partner: fair."],
           "“Each plate has the same, so it is fair.”", EG(2, 2, "apples")),
        _S(["Put a counter on each shell.", "Move each counter away as you count: 1 to 8."], ["Touch each shell once, row by row.", "Say the last number: 8."],
           "“One touch, one number. The last number is how many: 8.”", [{"k": "counters", "n": 8, "color": "red", "rows": 4}, {"k": "tenframe", "count": 8}]),
    ],
    "ido": [_SH(6, 2, "shells", 3), _SH(10, 2, "buttons", 5)],
    "wedo": [_SH(6, 3, "dates", 2, say="“The same 6 dates, more teddies: each teddy gets fewer, 2 each.”"),
             _SH(6, 4, "dates", 1, 2, say="“Each teddy has 1. 2 are left over: not enough for everyone, so they stay out.”"),
             _SH(7, 2, "strawberries", 3, 1, say="“3 each. 1 is left over. If one teddy takes it, it is not fair.”"),
             _SH(9, 3, "cookies", 3)],
    "youdo": [_SH(4, 2, "cookies", 2), _SH(3, 3, "apples", 1, say="“3 apples, 3 teddies: 1 each uses them all.”"),
              _SH(8, 4, "buttons", 2), _SH(5, 2, "cookies", 2, 1, say="“2 each and 1 left over. 3 and 2 is not fair.”")],
    "exit": [_SH(8, 2, "cookies", 4)],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Touch each counter once.", "Count: 1 to 6.", "Say: “6.”"],
        point="Each counter gets one number. The last number is how many: 6.", ell="Count together: “1, 2, 3, 4, 5, 6.”", tier2="Count the full top row: 5, then 1 more.",
        watch="Counting the empty boxes. Response: “Count only the boxes with a counter.”", tools=[{"k": "tenframe", "count": 6}],
        support=_S(["Put 6 real counters on a ten frame.", "Move each one off as you count."], ["Point to each counter.", "Top row 5, then 1 more: 6."],
                   "“A full row is 5. 1 more is 6.”", [{"k": "tenframe", "count": 6}, {"k": "counters", "n": 6, "color": "red", "rows": 5}])),
    _gd(intro="In this box we find the 2 shapes the cut makes.", steps=["Look at the cut: corner to corner.", "Look at the 2 cards.", "Circle the 2 triangles."],
        point="A cut from corner to corner makes 2 shapes with 3 sides: 2 triangles.", ell="Frame: “The cut makes 2 triangles.”", tier2="Cut a real paper square corner to corner.",
        watch="Circling the 2 rectangles. Response: “Where is the cut? Corner to corner.”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "triangle"], "show": ["sides"]}],
        support=_S(["Fold a paper square corner to corner. Cut on the fold.", "Count the sides of each piece: 3."], ["Trace the cut line on the square.", "Point to each side of the new shapes."],
                   "“Corner to corner makes 2 triangles.”", [{"k": "shapes2d", "shapes": ["square", "right triangle", "right triangle"], "show": ["sides"]}])),
    _gd(intro="In this box there are 4 apples and 1 more comes.", steps=["Count the 4 apples.", "Count on as 1 more comes: 5.", "Say: “5 apples.”"],
        point="1 more is the next number: 4 and 1 more is 5.", ell="Frame: “4 and 1 more is 5.”", tier2="Count on with real fruit.",
        watch="Saying 1. Response: “Count all the apples now.”", tools=[{"k": "tenframe", "count": 4, "count2": 1}, {"k": "objects", "items": [{"kind": "apple", "n": 4}, {"kind": "apple", "n": 1, "color": "green"}]}],
        support=_S(["Put 4 real apples down. Add 1 more.", "Count them all: 1 to 5."], ["Point to the 4 apples, then the 1 more.", "Count on: 5."],
                   "“1 more came, so now there are 5.”", [{"k": "tenframe", "count": 4, "count2": 1}])),
    _gd(intro="In this box we find the shorter tower.", steps=["Look at the 3 towers.", "Check the bottoms line up.", "Circle the one that stops first: purple."],
        point="Line up the bottoms. The shorter tower does not go up as far.", ell="Frame: “The purple tower is shorter.”", tier2="Build the towers with real cubes: 5, 2, 6.",
        watch="Circling the tallest. Response: “Shorter means not as tall.”",
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "orange", "len": 5, "color": "orange"}, {"name": "purple", "len": 2, "color": "purple"}, {"name": "blue", "len": 6, "color": "blue"}]}],
        support=_S(["Build towers of 5, 2 and 6 cubes on the table.", "Stand them side by side. Which stops first?"], ["Draw a line across the top of the purple tower.", "The others go above it."],
                   "“Bottoms together. This one stops first, so it is shorter.”",
                   [{"k": "unitmeasure", "mode": "height", "items": [{"name": "orange", "len": 5, "color": "orange"}, {"name": "purple", "len": 2, "color": "purple"}, {"name": "blue", "len": 6, "color": "blue"}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Sharing: equalgroups (built: deal onto the teddies' plates, one for you, one for you; the
# left-over), counters in rows of the share, and matchline (planned) to check each plate is fair.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
EG, CT, ML = bt.EG, bt.CT, bt.ML
S = lambda g, e, t, item, r=None: [o_eg(g, e, t, item, r), CT(t, rows=g), ML(e, e, item[:-1] if item.endswith("s") else item)]
o_eg = lambda g, e, t, item, r=None: bt._d("equalgroups", groups=g, each=e, total=t, remainder=r, item=item)
_sb(L, {
    "warm": [[bt.TF(6), bt.CM(6, "counter", "line"), bt.FG(6)], [o("warm", 1), bt.PB(["square", "triangle", "triangle"]), bt.SYM(line="diagonal", shape="square")],
             [o("warm", 2, 0), bt.SM("tree", "apple", 4, 1, "join"), o("warm", 2, 1)], [o("warm", 3), bt.CU(5, 2, 6)]],
    "prereq": [[ML(2, 2, "apple"), o("prereq", 0, 0), bt.CP(2, 2)], [bt.CM(8, "shell", "scatter"), bt.TF(8), CT(8)]],
    "ido": [S(2, 3, 6, "shells"), S(2, 5, 10, "buttons")],
    "wedo": [S(3, 2, 6, "dates"), [o_eg(4, 1, 6, "dates", 2), CT(6, rows=4), bt.DC(6, "scatter")], [o_eg(2, 3, 7, "strawberries", 1), CT(7, rows=2), ML(4, 3, "strawberry")],
             S(3, 3, 9, "cookies")],
    "youdo": [S(2, 2, 4, "cookies"), S(3, 1, 3, "apples"), S(4, 2, 8, "buttons"), [o_eg(2, 2, 5, "cookies", 1), CT(5, rows=2), ML(3, 2, "cookie")]],
    "exit": [S(2, 4, 8, "cookies")],
})
P = lambda g, e, t, item, r=None: (o_eg(g, e, t, item, r), CT(t, rows=g))
_sst(L, {
    "warm": [(bt.TF(6), bt.FG(6)), (bt.PB(["triangle", "triangle"]), o("warm", 1)), (o("warm", 2, 0), o("warm", 2, 1)), (bt.CU(5, 2, 6), o("warm", 3))],
    "prereq": [(ML(2, 2, "apple"), o("prereq", 0, 0)), (bt.TF(8), bt.CM(8, "shell", "scatter"))],
    "ido": [P(2, 3, 6, "shells"), P(2, 5, 10, "buttons")],
    "wedo": [P(3, 2, 6, "dates"), P(4, 1, 6, "dates", 2), P(2, 3, 7, "strawberries", 1), P(3, 3, 9, "cookies")],
    "youdo": [P(2, 2, 4, "cookies"), P(3, 1, 3, "apples"), P(4, 2, 8, "buttons"), P(2, 2, 5, "cookies", 1)],
    "exit": [P(2, 4, 8, "cookies")],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='point', prompt='Point to the 2 shapes the cut makes.', correct_when='Points to the 2 triangles', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'triangle'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 apples', tool={'k': 'tenframe', 'count': 4, 'count2': 1}),
        dict(mode='point', prompt='Point to the shorter tower.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the purple tower (in the middle)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'orange', 'len': 5, 'color': 'orange'}, {'name': 'purple', 'len': 2, 'color': 'purple'}, {'name': 'blue', 'len': 6, 'color': 'blue'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it fair?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes (2 and 2)', tool={'k': 'matchline', 'a': 2, 'b': 2, 'kind_a': 'apple', 'kind_b': 'apple'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many shells on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'shell', 'layout': 'scatter'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 each. “There are 3 in each. There are 6 altogether.”', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'shells'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 each. “There are 5 in each. There are 10 altogether.”', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10, 'item': 'buttons'}),
    ],
    "wedo": [
        dict(mode='build', prompt='Share 6 dates between 3 teddies.', correct_when='Builds it: 2 each. “There are 2 in each. There are 6 altogether.”', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'dates'}),
        dict(mode='point', prompt='Point to the left over.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to 1 each, 2 left over', tool={'k': 'equalgroups', 'groups': 4, 'each': 1, 'total': 6, 'remainder': 2, 'item': 'dates'}),
        dict(mode='point', prompt='Point to the left over.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to 3 each, 1 left over', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 7, 'remainder': 1, 'item': 'strawberries'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 each. “There are 3 in each. There are 9 altogether.”', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'cookies'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Share 4 cookies between 2 plates.', correct_when='Builds it: 2 cookies on each plate', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'cookies'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[0, 1, 2], answer=1, correct_when='Points to or taps 1: 1', tool={'k': 'equalgroups', 'groups': 3, 'each': 1, 'total': 3, 'item': 'apples'}),
        dict(mode='build', prompt='Share 8 buttons between 4 teddies.', correct_when='Builds it: 2 buttons on each plate', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'buttons'}),
        dict(mode='point', prompt='Point to the one left over.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to 2 on each plate; 1 cookie circled (left over)', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 5, 'remainder': 1, 'item': 'cookies'}),
    ],
    "exit": [
        dict(mode='build', prompt='Share 8 cookies between 2 teddies.', correct_when='Builds it: 4 on each plate (8 altogether)', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'cookies'}),
    ],
})
