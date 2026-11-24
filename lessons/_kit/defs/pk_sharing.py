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
        dict(prompt="Share 6 shells between 2 teddies. How many each?", svg=stack(pile(6, "shell", 54), share_row([3, 3], "teddy", "shell", s=46, ws=100, w=180), gap=20),
             a="3 each. “There are 3 in each. There are 6 altogether.”",
             notes="Count the shells together: 6 altogether. SAY: 'One for this teddy, one for this teddy.' Deal one at a time until none are left. "
                   "Count each plate: 3 and 3. All say: 'They are shared equally between 2. There are 3 in each. There are 6 altogether.'"),
        dict(prompt="Share 10 buttons between 2 teddies. How many each?", svg=to_share(10, 2, "button", s=46, ws=100, w=200, per=5),
             a="5 each. “There are 5 in each. There are 10 altogether.”",
             notes="Children deal the 10 buttons one at a time. ASK: 'Are there any left?' Keep going until the pile is empty. "
                   "Count each plate: 5 and 5. All say the stem."),
    ],
    wedo=[
        dict(prompt="Daddy Bear joins. Share 6 dates between 3 teddies.", svg=to_share(6, 3, "date", s=48, ws=96, w=150),
             a="2 each. “There are 2 in each. There are 6 altogether.”",
             notes="Same 6 dates, 3 plates now. Deal one at a time to each teddy. Count: 2, 2, 2. ASK: 'More teddies: more or fewer each?' (fewer)"),
        dict(prompt="2 baby bears join. Share 6 dates between 4 teddies. Any left over?", svg=leftover(1, 4, 2, "date", s=46, ws=86, w=130),
             a="1 each, 2 left over",
             notes="Deal the 6 dates to 4 teddies: 1 each, then 2 are still there. ASK: 'Can each teddy have another one?' (no) "
                   "SAY: 'There are 2 left over. That is OK.' Frame: 'There are 2 left over.'"),
        dict(prompt="Share 7 strawberries between 2 teddies. Any left over?", svg=leftover(3, 2, 1, "strawberry", s=46, ws=100, w=170),
             a="3 each, 1 left over",
             notes="Children deal 7 strawberries to 2 teddies. ASK: 'How many in each?' (3) 'Any left over?' (1) "
                   "All say: 'There are 3 in each. There is 1 left over.'"),
        dict(prompt="Share 9 cookies between 3 teddies. How many each?", svg=to_share(9, 3, "cookie", s=46, ws=96, w=170, per=5),
             a="3 each. “There are 3 in each. There are 9 altogether.”",
             notes="A child deals the 9 cookies to 3 teddies. The class says 'one, one, one' each round. Count each plate: 3. "
                   "ASK: 'Any left over?' (no)"),
    ],
    youdo=[
        dict(stars=1, prompt="Share 6 cookies between 2 plates. Draw them.", svg=to_share(6, 2, "cookie", s=54, ws=96, w=200),
             a="3 cookies on each plate"),
        dict(stars=1, prompt="Share 4 apples between 2 teddies. Circle how many each.", svg=stack(to_share(4, 2, "apple", s=54, ws=90, w=170), numcards([1, 2, 3], w=64, h=76, fs=50), gap=16),
             a="2"),
        dict(stars=2, prompt="Share 8 buttons between 4 teddies. Draw them.", svg=to_share(8, 4, "button", s=44, ws=80, w=130, per=4),
             a="2 buttons on each plate"),
        dict(stars=3, prompt="Share 5 cookies between 2 plates. Circle the one left over.", svg=to_share(5, 2, "cookie", s=56, ws=96, w=200),
             a="2 on each plate; 1 cookie circled (left over)"),
    ],
    exit=[
        dict(wide=True, prompt="Share 8 cookies between 2 teddies. Draw them.", svg=to_share(8, 2, "cookie", s=54, ws=100, w=230, per=8), work="",
             a="4 on each plate (8 altogether); then 7 between 2: 3 each, 1 left over"),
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
            point="The same buttons for more teddies: each teddy gets fewer.", say="“More or fewer each? Why?”", student="“There are 2 in each.”",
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
        _gd(intro="In this problem we share 6 cookies between 2 plates.", steps=["Cross out 1 cookie.", "Draw it on a plate.", "Do the same for the other plate.", "Keep going until none are left."],
            tools=EG(2, 3, "cookies"),
            point="Share 6 one at a time between 2. Each plate gets 3, the same, so it is fair.", ell="Frame: “There are 3 in each.”", tier2="Share real counters first.",
            tell="“Cross out each one you share.”", watch="Drawing 6 on each plate. Response: “Share these 6. Cross out as you go.”"),
        _gd(intro="In this problem we share 4 apples between 2 teddies.", steps=["Share the apples in your head or with counters.", "Count each: 2.", "Circle 2."],
            tools=EG(2, 2, "apples"),
            point="Count one plate. Each plate has the same, so that is how many each teddy gets.", ell="Frame: “Each teddy gets 2.”", tier2="Give 4 real counters.",
            tell="“How many does one teddy get?”", watch="Circling 4 (altogether). Response: “How many on one plate?”"),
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
set_warm(L, "sharing")
