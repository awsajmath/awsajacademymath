"""PK4 · Explore grouping (WRM Reception Summer Block 4 Step 3).
Sources: the teaching slides (we need to put the sheep in equal groups in each field: the groups are not equal
because ...; how many fields will we need? groups of 2: there are 4 groups of 2, there are 8 sheep altogether; horses
in groups of 4: 2 groups; hens in groups of 3: 3 groups, 1 hen left over; Your turn: 6 sheep, 2 in each field: how
many fields? what about groups of 3?), the step page and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack
from defs._pk_b8 import (set_warm, V, plate, share_row, fields, field, loops, spread, pile, thumbs, numcards, crossed, attach, guide)

EG = lambda groups, each, item, rem=0: [{"k": "equalgroups", "groups": groups, "each": each, "total": groups * each + rem, "remainder": rem, "item": item},
                                        {"k": "counters", "n": groups * each + rem, "color": "red", "rows": each}]

L = dict(
    id="PK_Explore_grouping", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "tenframe"],
    grade="PK4",
    title="Explore grouping",
    ican="I can make equal groups.",
    ccss="K.CC.B.5 (readiness)",
    wrm="WRM Reception · Summer Block 4 · Step 3",
    prereq=[
        dict(q=f'Compare the plates. Circle yes if they are equal.{V(stack(share_row([3, 3], "teddy", "cookie", s=44, ws=80, w=170), thumbs(70), gap=14))}', a="yes (3 and 3)",
             slide="Compare the plates. Circle yes if they are equal."),
        dict(q=f'Count the sheep.{V(crossed("sheep", 8, 0, s=66, gap=18, per=4))}', a="8", slide="Count the sheep."),
    ],
    intro=dict(
        vocab=[("group", "things put together"), ("groups of 2", "2 in each group"), ("altogether", "all of them")],
        svg=loops([2, 2, 2], "sheep", s=64),
        rule="Groups of 2 means 2 in each group. We count the groups.",
        stem="There are ___ groups of ___. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Put 2 sheep in each field. How many fields do we need?", svg=stack(pile(8, "sheep", 56, per=8), fields([0, 0, 0, 0, 0], "sheep", 60, w=170, per=5, gap=14), gap=20),
             a="4 fields. “There are 4 groups of 2. There are 8 sheep altogether.”",
             notes="Count the sheep: 8. SAY: '2 sheep go in each field.' Move 2 sheep into a field: 'That is a group of 2.' Fill the next field. "
                   "Keep going until no sheep are left. Count the fields: 4. All say: 'There are 4 groups of 2. There are 8 sheep altogether.'"),
        dict(prompt="Are the groups equal? Why not?", svg=fields([3, 1, 2, 2], "sheep", 58, w=200, per=4, gap=16),
             a="not equal: one field has 3 and one has 1",
             notes="Point to each field and count: 3, 1, 2, 2. ASK: 'Are the groups equal?' (no) 'How can we make them equal?' "
                   "A child moves 1 sheep. Frame: 'The groups are equal because each has 2.'"),
    ],
    wedo=[
        dict(prompt="Put the cows in groups of 4. How many fields?", svg=stack(pile(8, "cow", 52, per=8), fields([0, 0, 0], "cow", 52, w=220, per=3, gap=24), gap=20),
             a="2 groups of 4; 8 cows altogether",
             notes="Count the cows: 8. Children move 4 into each field. ASK: 'How many fields?' (2) "
                   "Compare with the sheep: 'Groups of 2 made 4 groups. Groups of 4 made 2 groups.'"),
        dict(prompt="Put the chicks in groups of 3. Any left over?", svg=spread(10, "chick", per=5, s=60, gx=34, gy=30, write=False),
             a="3 groups of 3, 1 chick left over (10 altogether)",
             notes="Children make groups of 3 with 10 chick counters. ASK: 'How many groups?' (3) 'Any left over?' (1) "
                   "All say: 'There are 3 groups of 3. There is 1 left over.'"),
        dict(prompt="Put 3 cakes on each plate. How many plates?", svg=stack(pile(6, "cakeslice", 56, per=6), side(plate(0, "cakeslice", 56, w=200), plate(0, "cakeslice", 56, w=200), plate(0, "cakeslice", 56, w=200), gap=30), gap=20),
             a="2 plates (2 groups of 3; 6 cakes altogether)",
             notes="Put out 6 cakes. SAY: '3 cakes go on each plate.' A child fills a plate, then the next. ASK: 'How many plates?' (2)"),
        dict(prompt="Groups of 2 or groups of 3: which makes more groups?", svg=stack(loops([2, 2, 2], "ball", s=56), loops([3, 3], "ball", s=56), gap=30),
             a="groups of 2 make more groups (3 groups); groups of 3 make 2 groups",
             notes="Use 6 balls. Make groups of 2: 3 groups. Make groups of 3: 2 groups. ASK: 'Which makes more groups?' "
                   "SAY: 'Smaller groups: more groups.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the groups of 2. Circle the number.", svg=stack(loops([2, 2, 2], "duck", s=60, gap=24), numcards([2, 3, 4]), gap=24),
             a="3"),
        dict(stars=1, prompt="Draw a loop around each group of 2.", svg=spread(6, "ball", per=3, s=70, gx=40, gy=40),
             a="3 loops with 2 balls in each"),
        dict(stars=2, prompt="Circle the equal groups.", svg=stack(frame(fields([2, 2, 2], "sheep", 50, w=150, per=3, gap=10), pad=10), frame(fields([3, 1, 2], "sheep", 50, w=150, per=3, gap=10), pad=10), gap=20, write=True),
             a="the top fields (2, 2, 2)"),
        dict(stars=3, prompt="Draw a loop around each group of 3. Circle the one left over.", svg=spread(7, "apple", per=4, s=66, gx=36, gy=40),
             a="2 groups of 3; 1 apple left over"),
    ],
    exit=[
        dict(wide=True, prompt="Draw 2 sheep in each field. Count the fields you use.", svg=stack(pile(6, "sheep", 54, per=6), fields([0, 0, 0, 0], "sheep", 54, w=180, per=4, gap=14), gap=16, write=True), work="",
             a="3 fields (3 groups of 2; 6 sheep altogether); then 7 pencils, 3 in each pot: 2 pots, 1 left over"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will make equal groups. We will count the groups."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 4 · Step 3 · Explore grouping"
L["guide_url"] = "https://drive.google.com/file/d/1V_sf_ApkNMcutlb_xjSfHVkjsMbS-Lt3/view"
L["guide"] = guide(
    one_line="Grouping means putting the same number in each group and counting how many groups: “There are ___ groups of ___. There are ___ altogether.”",
    dnm="count the groups, not how many in each (that is sharing).",
    model="Small-world animals placed into fields (or pencils into pots), a set number in each.",
    avoid="The ÷ sign, “divide”, number sentences or written recording.",
    warm="",
    check=["Say if 2 plates are shared equally (Step 2).", "Count 8 sheep."],
    gate="if a child cannot count 8 objects one to one, count small sets first; grouping needs counting.",
    words=["<b>group</b> = things put together", "<b>groups of 2</b> = 2 in each group", "<b>altogether</b> = all of them"],
    tw=["“Put ___ in each group. How many groups can you make?”", "“Are the groups equal? How do you know?”", "“Is there anything left over?”"],
    resources="Small-world animals (sheep, cows, chicks), green paper fields, plates, pencil pots and pencils, balls.",
    ido_route=["8 sheep, 2 in each field: 4 fields.", "Unequal fields: why not equal?", "Say the stem: groups of, altogether."],
    ido_watch=["<b>Counts the sheep in a field, not the fields:</b> “How many groups? Count the fields.”"],
    wedo="Cows in groups of 4, chicks in groups of 3 with 1 left over, cakes on plates, groups of 2 or 3: which makes more groups?",
    wedo_watch=["<b>Makes unequal groups:</b> “Count each group. Same number?”", "<b>Ignores the left over one:</b> “Is there 1 left over?”"],
    youdo="Read each prompt aloud. Counters on the tables: make the groups first, then draw loops or circle.",
    skip="Protect: make groups of 2 and count the groups. Leave groups of 3 with a left over (★★★) for later.",
    exit_items=["“Here are 6 sheep. Put 2 in each field. How many fields?” (3)", "“Here are 7 pencils, 3 in each pot. What happens?” (2 pots, 1 pencil left over)"],
    show_call="Show 8 objects: “Put them in groups of 2. How many groups? Now groups of 4. How many now?” Bigger groups, fewer groups.",
    stems="“There are ___ groups of ___.” “There are ___ altogether.” “The groups are equal because each has the same.” “There is 1 left over.”",
    support="Put out exactly the right number of fields. Count “1, 2: a group” as each group is made.")
attach(L,
    prereq=[
        _gd(intro="We check if it is shared equally.", steps=["Count each plate: 3 and 3.", "Same?", "Circle yes."], tools=EG(2, 3, "cookies"),
            point="Equal means the same number in each: 3 and 3.", say="“Is it shared equally? How do you know?”", ell="Frame: “There are 3 in each.”", tier2="Match the cookies one to one.",
            watch="Circling no. Response: “Count both plates. 3 and 3: the same.”"),
        _gd(intro="We count the sheep.", steps=["Touch each sheep.", "Say one number for each.", "Say the last number: 8."], tools=[{"k": "counters", "n": 8, "color": "red"}],
            point="Count 8: one touch, one number. The last number is how many.", say="“How many sheep? How do you know?”", ell="Frame: “There are 8 sheep.”", tier2="Put a counter on each sheep.",
            watch="Missing a sheep. Response: “Touch each one. Put a counter on it.”",
            stuck="Gate: count small sets one to one first."),
    ],
    ido=[
        _gd(intro="We put 2 sheep in each field.", steps=["Count all: 8.", "Put 2 in a field.", "Fill the next field.", "Count the fields: 4."],
            tools=EG(4, 2, "sheep"),
            point="Grouping: put the same number in each group, then count the groups. 8 sheep in 2s fill 4 fields.", say="“2 in each field. How many fields do we need? How do you know?”", student="“There are 4 groups of 2. There are 8 sheep altogether.”",
            ell="Frame: “There are ___ groups of ___.”", tier2="Move real animals.",
            watch="Putting 3 in a field. Response: “The rule is 2 in each field. Take 1 out.”"),
        _gd(intro="We check if the groups are equal.", steps=["Count each field.", "Same number?", "Move 1 sheep to make them equal."],
            tools=EG(4, 2, "sheep"),
            point="Equal groups have the same number. One field has 3 and one has 1, so they are not equal.", say="“Are the groups equal? Why not?”", student="“The groups are not equal because one has 3.”",
            ell="Frame: “The groups are not equal because ___.”", tier2="Line the groups up side by side.",
            watch="Saying equal because there are 4 fields. Response: “Equal is about what is inside. Count each field.”"),
    ],
    wedo=[
        _gd(intro="We put the cows in groups of 4.", steps=["Count all: 8.", "Put 4 in each field.", "Count the fields: 2."],
            tools=EG(2, 4, "cows"),
            point="Bigger groups make fewer groups: 8 cows in 4s fill only 2 fields.", say="“How many fields? Why fewer than before?”", student="“There are 2 groups of 4.”",
            ell="Frame: “There are ___ groups of ___.”", tier2="Count 1, 2, 3, 4 into each field.",
            watch="Saying 4 (the group size). Response: “4 is how many in each. How many groups? Count the fields.”"),
        _gd(intro="We put the chicks in groups of 3.", steps=["Make a group of 3.", "Make another.", "And another.", "1 is left over."],
            tools=EG(3, 3, "chicks", 1),
            point="Sometimes one is left over: 10 chicks make 3 groups of 3 and 1 more that cannot make a group.", say="“Any left over? Why can it not go in a group?”", student="“There are 3 groups of 3. There is 1 left over.”",
            ell="Frame: “There is 1 left over.”", tier2="Use 10 counters on a mat.",
            watch="Putting 4 in a group to use it up. Response: “3 in each group, so the groups stay equal. It is left over.”"),
        _gd(intro="We put 3 cakes on each plate.", steps=["Count all: 6.", "Put 3 on a plate.", "Put 3 on the next plate.", "Count the plates: 2."],
            tools=EG(2, 3, "cakes"),
            point="Count how many groups: 6 cakes, 3 on each plate, fill 2 plates.", say="“How many plates? How do you know?”", student="“There are 2 groups of 3.”",
            ell="Frame: “There are ___ plates.”", tier2="Use real plates.",
            watch="Sharing 1 at a time. Response: “Grouping is 3 on one plate first. Then 3 on the next.”"),
        _gd(intro="We make groups of 2, then groups of 3.", steps=["Make groups of 2: 3 groups.", "Make groups of 3: 2 groups.", "Compare."],
            tools=EG(3, 2, "balls"),
            point="Smaller groups make more groups: 6 in 2s is 3 groups; 6 in 3s is 2 groups.", say="“Which makes more groups? Why?”", student="“Groups of 2 make more groups.”",
            ell="Frame: “Groups of ___ make more groups.”", tier2="Use the same 6 real balls for both.",
            watch="Thinking groups of 3 make more. Response: “Count the groups. Small groups use fewer each, so we get more groups.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count the groups of 2.", steps=["Touch each loop.", "Count the loops: 3.", "Circle 3."],
            tools=EG(3, 2, "ducks"),
            point="Count the groups: each loop is one group of 2.", ell="Frame: “There are 3 groups of 2.”", tier2="Put a counter on each loop.",
            tell="“Count the loops, not the ducks.”", watch="Circling 6. Response: “6 is the ducks. How many groups? Count the loops.”"),
        _gd(intro="In this problem we draw loops round groups of 2.", steps=["Draw a loop round 2 balls.", "Draw a loop round 2 more.", "Count the loops: 3."],
            tools=EG(3, 2, "balls"),
            point="Make groups of 2: each loop has 2 balls. 6 balls make 3 groups.", ell="Frame: “There are 3 groups of 2.”", tier2="Make groups with real counters first.",
            tell="“2 in each loop.”", watch="Loops of 3. Response: “Count the balls in the loop. The rule is 2.”"),
        _gd(intro="In this problem we find the equal groups.", steps=["Count each field in the top row.", "Count each field in the bottom row.", "Circle the equal groups."],
            tools=EG(3, 2, "sheep"),
            point="★★ Equal groups have the same in each group: 2, 2, 2.", ell="Frame: “The groups are equal because each has 2.”", tier2="Count with a finger on each sheep.",
            tell="“Every field must match.”", watch="Circling the bottom row (6 sheep too). Response: “The same total is not enough. Count each field.”"),
        _gd(intro="In this problem we make groups of 3.", steps=["Draw a loop round 3 apples.", "Draw a loop round 3 more.", "Circle the apple left over."],
            tools=EG(2, 3, "apples", 1),
            point="★★★ 7 apples in groups of 3: 2 groups and 1 left over, too few for another group.", ell="Frame: “There are 2 groups of 3. There is 1 left over.”", tier2="Make groups with 7 counters.",
            tell="“3 in each loop.”", watch="Putting 4 in a loop. Response: “3 in each, so the groups are equal. Is 1 left over?”",
            reveals="Makes equal groups and names a left over."),
    ],
    exit=[
        _gd(intro="Put 2 sheep in each field. How many fields?",
            steps=["Cross out 2 sheep.", "Draw them in a field.", "Do it again until none are left.", "Count the fields: 3."],
            tools=EG(3, 2, "sheep"),
            point="Make equal groups and count the groups; name a left over and say why it is left.", reveals="Uses 3 fields; says 2 pots and 1 left over for 7 pencils.",
            ell="Frame: “There are ___ groups of ___.”", tier2="Allow real animals.",
            watch="Puts 1 in each field (sharing). Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "grouping")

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


_sup26(L, {
    "prereq": [
        _S(["Put 3 cookies on each of 2 plates.", "Take one from each plate at the same time.", "Both run out together: equal."], ["Draw a line from each cookie to one on the other plate.", "No cookie left alone: circle yes."],
           "“3 and 3: the plates are equal.”", EG(2, 3, "cookies")),
        _S(["Put a counter on each sheep.", "Move each counter off as you count: 1 to 8."], ["Tick each sheep as you count.", "Say the last number: 8."],
           "“The last number tells how many: 8.”", [{"k": "counters", "n": 8, "color": "red", "rows": 4}, {"k": "objects", "kind": "teddy", "n": 8}]),
    ],
    "ido": [
        _S(["Put 8 toy sheep and 5 green paper fields on the table.", "Put 2 sheep in a field. Again, until no sheep are left.", "Count the fields with sheep: 4."],
           ["Draw 4 loops.", "Draw 2 dots in each loop.", "Count the loops: 4. Count all the dots: 8."],
           "“2 in each field. We count the fields: 4 groups of 2.”", EG(4, 2, "sheep")),
        _S(["Put 3, 1, 2 and 2 sheep in 4 fields.", "Move 1 sheep from the field of 3 to the field of 1.", "Now each field has 2: equal."],
           ["Write the number under each field: 3, 1, 2, 2.", "Not all the same: not equal."],
           "“Equal groups have the same number in each group.”", EG(4, 2, "sheep")),
    ],
    "wedo": [
        _S(["Put 8 toy cows on the table.", "Move 4 into a field, then 4 into the next.", "Count the fields: 2."], ["Draw 2 loops with 4 dots in each.", "Count the loops: 2."],
           "“Groups of 4 make 2 groups. Groups of 2 made 4 groups.”", EG(2, 4, "cows")),
        _S(["Count out 10 chick counters.", "Make groups of 3: 3 groups.", "1 chick cannot make a group: left over."], ["Draw a loop around 3 chicks, again and again.", "Ring the 1 left over."],
           "“3 groups of 3, and 1 left over.”", EG(3, 3, "chicks", 1)),
        _S(["Put 6 cakes on the table.", "Put 3 on a plate, then 3 on the next plate.", "Count the plates: 2."], ["Draw 2 plates with 3 dots on each.", "Count the plates: 2."],
           "“3 on each plate. We count the plates: 2.”", EG(2, 3, "cakes")),
        _S(["Make 6 balls into groups of 2: 3 groups.", "Put them back. Make groups of 3: 2 groups.", "3 groups is more than 2 groups."], ["Draw 6 dots. Loop them in 2s: 3 loops.", "Draw 6 dots again. Loop them in 3s: 2 loops."],
           "“Smaller groups, so more groups.”", EG(3, 2, "balls") + [{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "balls"}]),
    ],
    "youdo": [
        _S(["Make 3 pairs of counters.", "Touch each pair and count: 1, 2, 3 groups."], ["Point to each loop and count: 3.", "Circle 3."],
           "“We count the groups, not the ducks: 3.”", EG(3, 2, "ducks") + [{"k": "numcards", "from": 2, "to": 4}]),
        _S(["Put 6 counters on the 6 balls.", "Push 2 together, then 2 more, then 2 more."], ["Draw a loop around 2 balls.", "Loop 2 more, then 2 more: 3 loops."],
           "“Each loop has 2 balls: groups of 2.”", EG(3, 2, "balls")),
        _S(["Put counters on the sheep: 2, 2, 2 and 3, 1, 2.", "Count each field."], ["Write the number under each field.", "Circle the fields where every number is the same: 2, 2, 2."],
           "“2, 2, 2: the same in each group, so they are equal.”", EG(3, 2, "sheep")),
        _S(["Put 7 counters on the apples.", "Push 3 together, then 3 more.", "1 is left over."], ["Draw a loop around 3 apples, then 3 more.", "Circle the 1 left over."],
           "“2 groups of 3, and 1 left over.”", EG(2, 3, "apples", 1)),
    ],
    "exit": [
        _S(["Put 6 toy sheep and 4 paper fields out.", "Put 2 sheep in each field until none are left.", "Count the fields you used: 3."], ["Draw 2 sheep in a field, then the next field.", "Count the fields with sheep: 3."],
           "“2 in each field: 3 groups of 2.”", EG(3, 2, "sheep") + [{"k": "equalgroups", "groups": 2, "each": 3, "total": 7, "remainder": 1, "item": "pencils"}]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 4."],
          point="The last number we say tells how many: 4.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 4}],
          support=_S(["Put a counter on each of the 4 dots.", "Move each one off as you count."], ["Draw the 4 dots.", "Tick each dot as you count."],
                     "“The last number tells how many: 4.”", [{"k": "dotcards", "n": 4}, {"k": "counters", "n": 4, "color": "red", "rows": 2}])),
    _gd26(intro="In this box we find the copy that is the same.", steps=["Look at the house at the top.", "Look at each copy: the door, the window, the roof.", "Circle the copy with the window."],
          point="The same means every shape is there, in the same place.", ell="Frame: “This one is the same. It has a window.”", tier2="Point to each shape in the top house, then find it in each copy.",
          watch="Circling the copy with no window. Response: “Look for the window. Is it there?”", tools=[{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}],
          support=_S(["Build the house with a square and a triangle block.", "Add a small square for the window.", "Hold it by each copy: which one matches?"], ["Point to each shape in the top house.", "Tick it in each copy.", "Circle the copy with every tick."],
                     "“Every shape is there, so it is the same.”", [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle", "square"]}])),
    _gd26(intro="In this box we find the missing number.", steps=["Say the numbers: 20, 21.", "Say the next number: 22.", "Check: 22, then 23, 24."],
          point="Each number on the track is 1 more than the one before: after 21 comes 22.", ell="Frame: “The missing number is 22.”", tier2="Count along the track with a finger.",
          watch="Saying 12. Response: “Twenty-one, twenty-two. Say it with me.”", tools=[{"k": "numbertrack", "from": 20, "to": 24, "hide": [22], "marker": 20}],
          support=_S(["Lay number cards 20, 21, 23, 24 on the floor with a gap.", "Step along and say each number.", "Step into the gap: 22."], ["Point to each number and say it.", "Say the one in the gap: 22."],
                     "“One more than 21 is 22.”", [{"k": "numbertrack", "from": 20, "to": 24, "hide": [22], "marker": 21}, {"k": "numcards", "from": 20, "to": 24, "hide": [22]}])),
    _gd26(intro="In this box we find the double.", steps=["Count the dots on each side of each domino.", "Find the domino with the same on both sides.", "Circle 2 and 2."],
          point="A double has the same number on both sides: 2 and 2.", ell="Frame: “2 and 2 is a double.”", tier2="Cover one side of each domino, then the other.",
          watch="Circling 3 and 1 (4 dots too). Response: “Is it the same on both sides?”", tools=[{"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}],
          support=_S(["Put red counters on one side of each domino and blue on the other.", "Make a tower for each side.", "The towers are the same only for 2 and 2."], ["Write the number on each side: 3 and 1, 2 and 2, 4 and 1.", "Circle the one with the same numbers."],
                     "“The same on both sides: a double.”", [{"k": "dotcards", "n": 4, "layout": "domino", "parts": [2, 2]}, {"k": "dotcards", "n": 4, "layout": "domino", "parts": [3, 1]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _eg(g, e, t, item):
    return dict({"k": "equalgroups", "groups": g, "each": e, "total": t, "item": item}, **({"remainder": t - g * e} if t - g * e else {"remainder": 0}))


_GR = lambda n, size, item: b.SH(n, kind=item, mode="groups", size=size)
_GB = lambda g, e, t, item: [_GR(t, e, item), _eg(g, e, t, item), b.CN(t, rows=e, color="red")]
_GS = lambda g, e, t, item: (_GR(t, e, item), _eg(g, e, t, item))
set_best(L, {
    "warm": [
        [b.DI(4), b.DC(4, "dice"), b.FD(4, "dice")],
        [b.SP("house", mode="spot", diff={"shape": "square", "kind": "missing"}), b.PB(["square", "triangle"])],
        [b.NT(20, 24, marker=20, hide=[22]), b.NC(20, 24, hide=[22]), b.RK(22)],
        [b.DC(4, "domino", parts=[2, 2]), b.ML(2, 2), b.CT(2, 2)],
    ],
    "prereq": [
        [b.ML(3, 3, "cookie", "cookie"), _eg(2, 3, 6, "cookies"), b.SH(6, 2, "cookie")],
        [b.CM(8, "sheep", "scatter"), b.CN(8, rows=4, color="red"), b.TF(8)],
    ],
    "ido": [_GB(4, 2, 8, "sheep"), [b.SH(8, 4, "sheep"), _eg(4, 2, 8, "sheep"), b.SORT(["3, 1, 2, 2", "2, 2, 2, 2"], ["equal", "not equal"], answers=["not equal", "equal"])]],
    "wedo": [_GB(2, 4, 8, "cows"), _GB(3, 3, 10, "chicks"), _GB(2, 3, 6, "cakes"), [_GR(6, 2, "ball"), _GR(6, 3, "ball"), _eg(3, 2, 6, "balls")]],
    "youdo": [_GB(3, 2, 6, "ducks"), _GB(3, 2, 6, "balls"), [b.SORT(["2, 2, 2", "3, 1, 2"], ["equal", "not equal"], answers=["equal", "not equal"]), _eg(3, 2, 6, "sheep"), b.SH(6, 3, "sheep")],
              _GB(2, 3, 7, "apples")],
    "exit": [_GB(3, 2, 6, "sheep")],
})
set_support_tools(L, {
    "warm": [(b.CN(4, rows=2, color="red"), b.DC(4, "dice")), (b.PB(["square", "triangle"]), b.SP("house", mode="spot")), (b.NC(20, 24, hide=[22]), b.NT(20, 24, marker=20, hide=[22])),
             (b.CT(2, 2), b.DC(4, "domino", parts=[2, 2]))],
    "prereq": [(b.SH(6, 2, "cookie"), b.ML(3, 3, "cookie", "cookie")), (b.CM(8, "sheep", "scatter"), b.CN(8, rows=4, color="red"))],
    "ido": [_GS(4, 2, 8, "sheep"), (b.SH(8, 4, "sheep"), _eg(4, 2, 8, "sheep"))],
    "wedo": [_GS(2, 4, 8, "cows"), _GS(3, 3, 10, "chicks"), _GS(2, 3, 6, "cakes"), ([_GR(6, 2, "ball"), _GR(6, 3, "ball")], [_eg(3, 2, 6, "balls"), _eg(2, 3, 6, "balls")])],
    "youdo": [_GS(3, 2, 6, "ducks"), _GS(3, 2, 6, "balls"), (b.SH(6, 3, "sheep"), _eg(3, 2, 6, "sheep")), _GS(2, 3, 7, "apples")],
    "exit": [_GS(3, 2, 6, "sheep")],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dice', 'n': 1, 'value': 4}),
        dict(mode='point', prompt='Point to the copy that is the same.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the house on the right (with the window)', tool={'k': 'patternblocks', 'pieces': ['square', 'triangle']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[21, 22, 23], answer=22, correct_when='Points to or taps 22: 22', tool={'k': 'numbertrack', 'from': 20, 'to': 24, 'marker': 20, 'hide': [22]}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle domino (2 and 2)', tool={'k': 'dotcards', 'n': 4, 'layout': 'domino', 'parts': [2, 2]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes (3 and 3)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'cookie', 'kind_b': 'cookie'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'sheep', 'layout': 'scatter'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many fields on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 fields. “There are 4 groups of 2. There are 8 sheep altogether.”', tool={'k': 'sharemat', 'n': 8, 'groups': 2, 'kind': 'sheep', 'mode': 'groups', 'size': 2}),
        dict(mode='say', prompt='Why not?', frame='It is ___.', correct_when='Says it (or points while the adult says it): not equal: one field has 3 and one has 1', tool={'k': 'sharemat', 'n': 8, 'groups': 4, 'kind': 'sheep'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many fields on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 groups of 4; 8 cows altogether', tool={'k': 'sharemat', 'n': 8, 'groups': 2, 'kind': 'cows', 'mode': 'groups', 'size': 4}),
        dict(mode='point', prompt='Point to show your answer.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to 3 groups of 3, 1 chick left over (10 altogether)', tool={'k': 'sharemat', 'n': 10, 'groups': 2, 'kind': 'chicks', 'mode': 'groups', 'size': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many plates on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 plates (2 groups of 3; 6 cakes altogether)', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'cakes', 'mode': 'groups', 'size': 3}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to groups of 2 make more groups (3 groups); groups of 3 make 2 groups', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'ball', 'mode': 'groups', 'size': 2}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many groups.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'ducks', 'mode': 'groups', 'size': 2}),
        dict(mode='point', prompt='Point to each group of 2.', correct_when='Points to or traces 3 loops with 2 balls in each', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'balls', 'mode': 'groups', 'size': 2}),
        dict(mode='point', prompt='Point to the equal groups.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top fields (2, 2, 2)', tool={'k': 'sorter', 'items': ['2, 2, 2', '3, 1, 2'], 'groups': ['equal', 'not equal'], 'answers': ['equal', 'not equal']}),
        dict(mode='point', prompt='Point to the one left over.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to 2 groups of 3; 1 apple left over', tool={'k': 'sharemat', 'n': 7, 'groups': 2, 'kind': 'apples', 'mode': 'groups', 'size': 3}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many fields on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 fields (3 groups of 2; 6 sheep altogether); then 7 pencils, 3 in ...', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'sheep', 'mode': 'groups', 'size': 2}),
    ],
})
