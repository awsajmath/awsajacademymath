"""PK4 · Represent 1, 2 and 3 (Block 3 Step 3).
Sources: WRM Reception Autumn Block 3 (It's me 1, 2, 3!) Step 3: the teaching slides (Baby Bear is 3 today: 3 bears,
then cups, bowls and spoons counted 1, 2, 3, "There are 3 ___ in all."; candles on the cake; "Set up your own party
for Baby Bear"), the step page (notes and guidance, key questions, sentence stems, adult-led activities: claps shown on a
five frame, drum beats matched with beanbags, a feely bag) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, one, choose, row, cards, dplate, numcards, ff, line_of, balance, guide,
                         WARM_GUIDE, attach, A)

L = dict(
    id="PK_Represent_1_2_and_3", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "fingers", "numcards"],
    grade="PK4",
    title="Represent 1, 2 and 3",
    ican="I can show 1, 2 and 3 in different ways.",
    ccss="K.CC.A.3, K.CC.B.5",
    wrm="WRM Reception · Autumn Block 3 · Step 3",
    student_intro="In this lesson we will show 1, 2 and 3 in different ways.",
    warm4=[
        dict(q=f'<p>Circle the lighter one.</p>{V(balance("ball", "brick", heavy="right", s=100))}',
             a="the ball (its side is up)", slide="Circle the lighter one.", strand="Mass", when="last month"),
        dict(q=f'<p>Circle what comes next.</p>{V(stack(row(["star", "flower", "star", "flower", "star"], s=60, blanks=1), choose(["star", "flower"], s=56, write=False), gap=16))}',
             a="the flower", slide="Circle what comes next.", strand="Patterns", when="last week"),
    ],
    prereq=[
        # picture fixes (4 Dec): number cards to circle, so the paper check can be marked; the fingers stay in the teacher note
        dict(q=f'Look at the dots. Circle how many.{V(stack(dplate(3, s=150), numcards([1, 2, 3], w=70, h=84, fs=56, gap=36), gap=20))}', a="3 (on the right). Then shows 3 fingers",
             slide="Look at the dots. Circle how many."),
        dict(q=f'Touch and count the bananas. Circle how many.{V(stack(line_of("banana", 2, s=90, gap=40), numcards([1, 2, 3], w=70, h=84, fs=56, gap=36), gap=20))}', a="2 (in the middle)", slide="Touch and count the bananas. Circle how many."),
    ],
    intro=dict(
        vocab=[("show", "make the number with things"), ("in all", "all of them"), ("each", "one for every one")],
        svg=side(row(["mug"] * 3, s=70), row(["bowl"] * 3, s=70), gap=50),
        rule="We can show 3 with cups, bowls, claps or counters.",
        stem="There are ___ in all.",
    ),
    ido=[
        dict(prompt="Baby Bear is 3 today. Count the bears.", svg=side(one("bear", 150), one("bear", 120), one("bear", 90), gap=40),
             a="3. “There are 3 bears in all.”",
             notes="Tell the story: 'Baby Bear is 3 today. Mama Bear, Papa Bear and Baby Bear have a party.' Touch and count the bears: 1, 2, 3. "
                   "Sweep over all: 'There are 3 bears in all.' The last number is how many."),
        dict(prompt="Count the cups. 1 cup for each bear.", svg=row(["mug"] * 3, s=110, gap=40),
             a="3. “There are 3 cups in all.”",
             notes="SAY: 'We need to set the table. Each bear needs 1 cup.' Put out 3 real cups, touching each: 1, 2, 3. "
                   "All say: 'There are 3 cups in all.'"),
    ],
    wedo=[
        dict(prompt="Count the bowls.", svg=row(["bowl"] * 3, s=110, gap=40),
             a="3. “There are 3 bowls in all.”",
             notes="A child puts out 1 bowl for each bear, counting aloud. The class checks: touch and count. All say the stem. "
                   "ASK: 'Does it matter which bowl we start with?' (No, it is still 3.)"),
        dict(prompt="Count the spoons.", svg=row(["spoon"] * 3, s=110, gap=40),
             a="3. “There are 3 spoons in all.”",
             notes="A child counts out 3 spoons. SAY: '3 cups, 3 bowls, 3 spoons. They are all 3.' Children show 3 fingers."),
        dict(prompt="Baby Bear is 3. How many candles?", svg=A.cake(0, s=260),
             a="3 candles (Baby Bear is 3)",
             notes="ASK: 'Baby Bear is 3. How many candles do we need?' A child puts 3 candles (or 3 sticks) on a play dough cake, counting aloud. "
                   "All say: 'There are 3 candles in all.'"),
        dict(prompt="Listen. Show the claps on your five frame.", svg=side(cards(["clap", "clap"], s=80), ff(0, s=70), gap=60),
             a="2 counters on the five frame",
             notes="Clap 2 times. Children put 1 counter on their five frame for each clap. Count together: 'There are 2 claps. 2 counters.' "
                   "Repeat with 1 and 3 claps, then drum beats."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the apples. Circle the number.", svg=side(row(["apple"] * 2, s=90, gap=30), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=80),
             a="2"),
        dict(stars=1, prompt="Draw 1 candle on the cake.", svg=A._w(A.cake(0, s=230)),
             a="1 candle drawn"),
        dict(stars=2, wide=True, prompt="Color 3 cups.", svg=row(["mug"] * 5, s=80, gap=24, write=True),
             a="any 3 cups colored"),
        dict(stars=3, prompt="Draw 2 spoons.", svg=A.drawbox(380, 170),
             a="2 spoons drawn"),
    ],
    exit=[
        dict(wide=True, prompt="Put 3 counters on the five frame.", svg=ff(0, s=100), work="",
             a="3 counters; touch-counts: “There are 3 in all.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 3 · Step 3 · Represent 1, 2 and 3"
L["guide_url"] = "https://drive.google.com/file/d/1fNEBT1YfwxUlaryzcm_FVJjUOwAmVQ9P/view"
L["guide"] = guide(
    one_line="Children show 1, 2 or 3 in many ways (objects, sounds, actions, counters) and check by counting: “There are ___ in all.”",
    dnm="touch each object once and say the last number as the total.",
    model="Baby Bear's party: 1 cup, 1 bowl and 1 spoon for each bear; a five frame for claps.",
    avoid="Numbers past 3. Moving on before touch-counting is secure.",
    rotate="mass, patterns",
    check=["See 3 on a dot plate: circle 3, then show 3 fingers.", "Touch and count 2 bananas: circle 2."],
    gate="if a child cannot say one, two, three while touching one object at a time, count 2 then 3 objects with them first.",
    words=["<b>show</b> = make the number with things", "<b>in all</b> = all of them", "<b>each</b> = one for every one"],
    tw=["“How many in all?”", "“How many do we need?”", "“Does it matter which one we start from?”"],
    routine="Count out, touch each one, say the last number, say the stem.",
    ido_route=["3 bears at the party: count them.", "Set out 1 cup for each bear."],
    ido_watch=["<b>Counts again when asked how many:</b> “You said 3 last. So there are 3.”"],
    wedo="Bowls and spoons for the bears, candles on the cake, then claps shown on a five frame.",
    wedo_watch=["<b>Thinks a new object is a new number:</b> “3 cups, 3 spoons. Both 3.”"],
    youdo="Read each prompt aloud. Counters, cups and spoons on the tables. Check every child's first ★ problem.",
    skip="Protect: count and circle the number. Leave the drawing (★★★) until counting out 3 is secure.",
    exit_items=["Child puts 3 counters on a five frame and touch-counts: “There are 3 in all.”", "Show 2 spoons: “Which number card matches?” (2)"],
    showcall="Show 3 cups and 3 claps. “Are they the same number? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“There is 1 ___.” “There are ___ in all.” “We clapped ___ times.”",
    support="Move each object to one side as you count it.",
    resources="WRM Reception Autumn Block 3 Step 3 slides and adult-led ideas (Baby Bear's party, claps on a five frame, drum and beanbags, a feely bag). "
              "Get ready: 3 teddy bears, cups, bowls and spoons, play dough and candles or sticks, five frames and counters, a drum, beanbags.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will show 1, 2 and 3 in different ways.",
                       point="We can show 3 with cups, bowls, claps or counters.",
                       ell="Pre-teach 3 words: show (hold it up), in all (sweep over all), each (point to each bear).",
                       student="“There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Real cups and bears. Move each one as you count.")
N = lambda n: [{"k": "counters", "n": n, "color": "red"}, {"k": "tenframe", "count": n}]
attach(L, {
    "prereq": [
        _gd(intro="Look at the plate. How many dots?", steps=["Look at the dots.", "Say how many: 3.", "Circle 3.", "Show 3 fingers."],
            tools=[{"k": "dotcards", "n": 3}, {"k": "fingers", "n": 3}], point="See 3 without counting (last lesson): the dots make a shape we know.",
            ell="Frame: “There are 3 dots.”", tier2="Count the dots with a finger to check.", watch="Showing 2. Response: “Look again. Count to check.”"),
        _gd(intro="Here are 2 bananas. Touch and count.", steps=["Touch the first banana: 1.", "Touch the next: 2.", "Say: “2.” Circle 2."],
            tools=N(2), point="Touch each banana once and say one number, so none is missed or counted twice.", ell="Count together: 1, 2.", tier2="Move a counter onto each banana.",
            watch="Touching one twice. Response: “One touch, one number.”",
            stuck="Gate: if touch-counting is not secure, count 2 then 3 real objects before the lesson."),
    ],
    "ido": [
        _gd(intro="Baby Bear is 3 today. How many bears are at the party?", steps=["Touch each bear: 1, 2, 3.", "Sweep over all.", "Say: “There are 3 bears in all.”"],
            tools=N(3), point="The last number we say is how many.", say="“How many bears in all?”", student="“There are 3 bears in all.”",
            ell="Sweep your hand: “in all.”", tier2="Use 3 real teddies.", watch="Saying “1, 2, 3” but not the total. Response: “So how many in all?”"),
        _gd(intro="Each bear needs 1 cup. How many cups?", steps=["Put 1 cup for each bear.", "Touch and count: 1, 2, 3.", "Say: “There are 3 cups in all.”"],
            tools=N(3), point="1 cup for each bear. When every bear has a cup, there are 3 bears and 3 cups: the same.", say="“How many cups do we need? How do you know?”", student="“There are 3 cups in all.”",
            ell="Point: “1 for Mama Bear, 1 for Papa Bear, 1 for Baby Bear.”", tier2="Put a real cup in front of each teddy.",
            watch="Putting 2 cups. Response: “Does each bear have a cup?”"),
    ],
    "wedo": [
        _gd(intro="Each bear needs 1 bowl. How many bowls?", steps=["Count out 1 bowl for each bear.", "Touch and count.", "Say the stem."],
            tools=N(3), point="Count out 3 to match. Start with any bowl: it is still 3, because we count each one once.", say="“Does it matter which bowl we start with?”", student="“There are 3 bowls in all.”",
            ell="Frame: “There are ___ bowls.”", tier2="Move each bowl as you count it.", watch="Counting a bowl twice. Response: “Move it when you count it.”"),
        _gd(intro="Each bear needs 1 spoon. How many spoons?", steps=["Count out 3 spoons.", "Touch and count.", "Say: “3 cups, 3 bowls, 3 spoons.”"],
            tools=N(3), point="Different things can show the same number: 3 bowls, 3 spoons, both 3.", say="“Are they all 3?”", student="“There are 3 spoons in all.”",
            ell="Show 3 fingers for each set.", tier2="Line the spoons up under the bowls.",
            watch="Thinking spoons are a different number. Response: “Count them: 1, 2, 3. Still 3.”"),
        _gd(intro="Baby Bear is 3. How many candles?", steps=["Say: Baby Bear is 3.", "Put candles on the cake: 1, 2, 3.", "Say: “There are 3 candles in all.”"],
            tools=N(3), point="Baby Bear is 3, so we need 3 candles: one candle for each year.", say="“How many candles do we need?”", student="“There are 3 candles.”",
            ell="Hold up 3 fingers: “Baby Bear is 3.”", tier2="Push 3 sticks into play dough.",
            watch="Putting 4 candles. Response: “Count them. Is Baby Bear 4?”"),
        _gd(intro="Listen to the claps. Show them on your five frame.", steps=["Listen: clap, clap.", "Put 1 counter for each clap.", "Count: 2."],
            tools=[{"k": "tenframe", "count": 2}, {"k": "counters", "n": 2, "color": "red"}], point="One counter for each clap. The counters show how many claps we heard.",
            say="“How many claps? Show me.”", student="“We clapped 2 times.”", ell="Clap and count aloud together.",
            tier2="Clap slowly; the child puts a counter on each clap.", watch="Putting 3 counters. Response: “Listen again. 1 counter for each clap.”"),
    ],
    "youdo": [
        _gd(intro="In this problem we count the apples for the party.", steps=["Touch and count the apples.", "Say the last number: 2.", "Circle 2."],
            tools=N(2), point="Touch each apple once. The last number tells how many; find that numeral.", ell="Frame: “There are 2 apples.”", tier2="Put a counter on each apple.",
            tell="“The last number is how many.”", watch="Circling 3. Response: “Touch each apple: 1, 2.”"),
        _gd(intro="In this problem we draw 1 candle on the cake.", steps=["Look at the number: 1.", "Draw 1 candle.", "Say: “1.” Stop."],
            tools=N(1), point="1 is one thing on its own. Say “1” as you draw, then stop: 1 candle shows 1.", ell="Frame: “There is 1 candle.”", tier2="Push 1 stick into play dough first.",
            tell="“Draw 1. Then stop.”", watch="Drawing 3 (like Baby Bear's cake). Response: “Read it again: 1 candle. Count yours.”"),
        _gd(intro="Here are 5 cups. Color 3.", steps=["Color 1 cup: 1.", "Color the next: 2.", "Color the next: 3. Stop."],
            tools=N(3), point="★★ Count out 3 from a bigger group. Stop at 3: we do not need them all.", ell="Frame: “I colored 3 cups.”", tier2="Put 3 counters on the cups first.",
            tell="“Count as you color. Stop at 3.”", watch="Coloring all 5. Response: “Stop at 3. Count them.”"),
        _gd(intro="Draw 2 spoons.", steps=["Draw 1 spoon.", "Draw 1 more.", "Count: 1, 2."],
            tools=[{"k": "objects", "kind": "spoon", "n": 2}, {"k": "fingers", "n": 2}],
            point="★★★ Draw one spoon for each and count. Stop at 2.", ell="Frame: “I drew 2 spoons.”", tier2="Put 2 real spoons in the box first.",
            tell="“Stop at 2.”", watch="Drawing 3. Response: “Count them. Is it 2?”", reveals="Makes a set of 2. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Put 3 counters on the five frame.", steps=["Put 3 counters, 1 in each box.", "Touch and count: 1, 2, 3.", "Say: “There are 3 in all.”"],
            tools=[{"k": "tenframe", "count": 3}], point="Represent 3 and count it.", reveals="Puts 3 and says the total. Note who recounts to answer how many.",
            ell="Frame: “There are 3 in all.”", tier2="Allow real counters.",
            watch="Putting 4. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("fish", "blue", ["yellow", "red"], 2), w.more("button", 2, 5, when="last month"), _E[0], _E[1]])

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


TF5 = lambda n: {"k": "tenframe", "count": n, "frames": 1}
FG = lambda n: {"k": "fingers", "n": n}
OB = lambda kind, n, col=None: {"k": "objects", "kind": kind, "n": n, **({"color": col} if col else {})}
_add26(L, {
    "prereq": [
        _S(["Put 3 counters on a plate in a triangle.", "Look, then cover them.", "Show 3 fingers."], ["Point to the 3 dots: a triangle shape.", "Match 1 finger to each dot."],
           "“3 dots make a triangle. 3 fingers show 3.”", [{"k": "dotcards", "n": 3, "flash": 1.5}, FG(3)]),
        _S(["Put 2 real bananas or counters in a line.", "Move each one as you count: 1, 2."], ["Point to each banana.", "Check off each one as you count."],
           "“One touch, one number. The last number is how many: 2.”", [{"k": "counters", "n": 2, "color": "red"}, FG(2)]),
    ],
    "ido": [
        _S(["Put 3 teddies on the table.", "Touch each one: 1, 2, 3.", "Sweep your hand over all: 3 in all."], ["Point to each bear in the picture.", "Draw a ring around all 3."],
           "“The last number we say is how many: 3 bears.”", [OB("teddy", 3, "brown"), TF5(3)]),
        _S(["Put 1 cup in front of each teddy.", "Touch and count the cups: 1, 2, 3."], ["Draw a line from each bear to a cup.", "Count the cups: 3."],
           "“1 cup for each bear. 3 bears, 3 cups.”", [OB("cup", 3, "blue"), TF5(3)]),
    ],
    "wedo": [
        _S(["Give 1 bowl to each teddy.", "Count the bowls. Start with any bowl.", "It is still 3."], ["Point to each bowl.", "Count again from the other end: 3."],
           "“Start anywhere. Count each one once: 3 bowls.”", [{"k": "counters", "n": 3, "color": "yellow"}, TF5(3)]),
        _S(["Put 1 spoon by each bowl.", "Count the spoons: 1, 2, 3."], ["Line up the spoons under the bowls.", "Count each row: 3 and 3."],
           "“3 bowls, 3 spoons: the same number.”", [OB("spoon", 3), TF5(3)]),
        _S(["Push 3 sticks into a play dough cake.", "Count: 1, 2, 3. Stop."], ["Draw 1 candle at a time.", "Count as you draw. Stop at 3."],
           "“Baby Bear is 3, so 3 candles: 1 for each year.”", [{"k": "counters", "n": 3, "color": "red"}, FG(3)]),
        _S(["Clap 2 times, slowly.", "Put 1 counter on the five frame for each clap.", "Count: 2."], ["Point to each clap card.", "Draw 1 counter for each clap."],
           "“1 counter for each clap: 2 claps.”", [TF5(2), FG(2)]),
    ],
    "youdo": [
        _S(["Put a counter on each apple.", "Count: 1, 2.", "Find the 2 card."], ["Point to each apple.", "Circle 2."], "“2 apples. The last number is 2.”",
           [OB("apple", 2), {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Push 1 stick into play dough.", "Say: 1. Stop."], ["Draw 1 candle.", "Say 1. Stop."], "“1 is one on its own.”", [FG(1), TF5(1)]),
        _S(["Put 5 cups in a row.", "Put a counter in 3 cups: 1, 2, 3. Stop."], ["Color 1 cup at a time.", "Count as you color. Stop at 3."],
           "“We need 3, not all 5. Stop at 3.”", [OB("cup", 5, "blue"), TF5(3)]),
        _S(["Put 2 real spoons in a box.", "Count: 1, 2."], ["Draw 1 spoon.", "Draw 1 more. Count: 2."], "“1 spoon and 1 more is 2 spoons.”", [OB("spoon", 2), FG(2)]),
    ],
    "exit": [
        _S(["Put 1 counter in each box of a five frame.", "Count: 1, 2, 3. Stop."], ["Point to each counter.", "Count: 3. 2 boxes are empty."],
           "“3 counters, 3 in all.”", [TF5(3), FG(3)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the blue fish.", steps=["Look at the 3 fish.", "Find the blue one.", "Circle it."],
          point="Blue is a color word. We match the word to the color.", ell="Point to something blue in the room: “blue”.", tier2="Hold a blue crayon next to each fish.",
          watch="Circling the yellow fish. Response: “Is it blue? Find the blue one.”",
          tools=[{"k": "objects", "items": [{"kind": "fish", "n": 1, "color": "yellow"}, {"kind": "fish", "n": 1, "color": "red"}, {"kind": "fish", "n": 1, "color": "blue"}]}],
          support=_S(["Put a yellow, a red and a blue cube on the table.", "Pick up the blue one."], ["Point to each fish and say its color.", "Find blue."],
                     "“This fish is blue.”", [{"k": "objects", "items": [{"kind": "fish", "n": 1, "color": "yellow"}, {"kind": "fish", "n": 1, "color": "red"}, {"kind": "fish", "n": 1, "color": "blue"}]}])),
    _gd26(intro="In this box we find the set with more.", steps=["Look at the 2 sets of buttons.", "Find the set with more.", "Circle it."],
          point="More means a bigger amount. 5 buttons is more than 2.", ell="Frame: “This set has more.”", tier2="Match the buttons 1 to 1 with counters.",
          watch="Circling 2. Response: “Line them up. Which set has some left over?”", tools=[{"k": "compare", "a": 2, "b": 5}],
          support=_S(["Put 2 counters in one row and 5 in a row under it.", "Match them 1 to 1."], ["Draw lines from each button to one in the other set.", "The set with buttons left over has more."],
                     "“5 has some left over, so 5 is more.”", [{"k": "compare", "a": 2, "b": 5}, {"k": "counters", "n": 5, "color": "red"}])),
    _gd26(intro="In this box we find the lighter one.", steps=["Look at the balance.", "Find the side that is up.", "Circle the ball."],
          point="The heavier thing pushes its side down, so the lighter one goes up.", ell="Frame: “The ball is lighter.”", tier2="Hold a ball and a brick, one in each hand.",
          watch="Circling the brick. Response: “Which side is up? Up is lighter.”", tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a ball on one pan and 3 cubes on the other.", "Watch the ball side go up."], ["Point to the high side: lighter.", "Circle what is on it."],
                     "“Up is lighter.”", [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say: star, flower, star, flower, star.", "Say what comes next.", "Circle the flower."],
          point="Star, flower repeats. After star comes flower.", ell="Frame: “Flower comes next.”", tier2="Lay star and flower cards in a row.",
          watch="Circling the star. Response: “Say it with me: star, flower, star, ...?”", tools=[{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 2}],
          support=_S(["Lay star, flower, star, flower, star cards.", "Say each one. Put the next card."], ["Point to each picture and say it.", "Clap on star, tap on flower."],
                     "“Star, flower repeats. Next is flower.”", [{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 2, "blanks": 2}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Represent 1, 2 and 3: countmat (planned: touch each bear, bowl, spoon once), the five
# frame, fingers, numeralwrite (planned: the numeral with its amount), and matchline (planned): 1 cup for each bear.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
F5, FG, NW, CM = bt.TF5, bt.FG, bt.NW, bt.CM
_sb(L, {
    "warm": [[o("warm", 0), bt.VE(["blue"], ["yellow fish", "red fish", "blue fish"])], [bt.ML(2, 5, "button"), o("warm", 1), bt.TF(2, 5)],
             [o("warm", 2), bt.BAL(["ball"], ["ball"])], [o("warm", 3), bt.AP("AB", 2, 2)]],
    "prereq": [[bt.DC(3), FG(3), bt.FD(3, "dice")], [CM(2, "banana", "line"), F5(2), bt.CT(2)]],
    "ido": [[CM(3, "bear", "line"), F5(3), NW(3)], [bt.ML(3, 3, "bear", "cup"), CM(3, "cup", "line"), F5(3)]],
    "wedo": [[CM(3, "bowl", "line"), bt.ML(3, 3, "bear", "bowl"), F5(3)], [CM(3, "spoon", "line"), bt.ML(3, 3, "bear", "spoon"), F5(3)],
             [CM(3, "candle", "line"), F5(3), NW(3)], [bt.AP("A", 2, acts=["clap"]), F5(2), bt.CT(2)]],
    "youdo": [[CM(2, "apple", "line"), bt.NC(1, 3), F5(2)], [F5(1), NW(1), FG(1)], [bt.CT(3), F5(3), CM(3, "cup", "line")], [o("youdo", 3, 0), FG(2), F5(2)]],
    "exit": [[F5(3), bt.CT(3), CM(3, "counter", "line")]],
})
_sst(L, {
    "warm": [(o("warm", 0), o("warm", 0)), (bt.ML(2, 5, "button"), o("warm", 1)), (o("warm", 2), o("warm", 2)), (bt.PM("AB", "colors", 2, 2), o("warm", 3))],
    "prereq": [(FG(3), bt.DC(3)), (bt.CT(2), F5(2))],
    "ido": [(CM(3, "bear", "line"), F5(3)), (bt.ML(3, 3, "bear", "cup"), F5(3))],
    "wedo": [(bt.ML(3, 3, "bear", "bowl"), F5(3)), (bt.ML(3, 3, "bear", "spoon"), F5(3)), (bt.CT(3), NW(3)), (bt.CT(2), F5(2))],
    "youdo": [(CM(2, "apple", "line"), bt.NC(1, 3)), (bt.CT(1), F5(1)), (bt.CT(3), F5(3)), (o("youdo", 3, 0), FG(2))],
    "exit": [(bt.CT(3), F5(3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the blue fish.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the blue fish (on the right)', tool={'k': 'objects', 'items': [{'kind': 'fish', 'n': 1, 'color': 'yellow'}, {'kind': 'fish', 'n': 1, 'color': 'red'}, {'kind': 'fish', 'n': 1, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the set with more.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the set on the right (5 buttons)', tool={'k': 'matchline', 'a': 2, 'b': 5, 'kind_a': 'button', 'kind_b': 'button'}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the ball (its side is up)', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to the flower', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 2, 'blanks': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (shows 3 fingers)', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to and count the bananas.', correct_when='Points to 2', tool={'k': 'countmat', 'n': 2, 'kind': 'banana', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many bears on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 bears in all.”', tool={'k': 'countmat', 'n': 3, 'kind': 'bear', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 cups in all.”', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'bear', 'kind_b': 'cup'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many bowls on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 bowls in all.”', tool={'k': 'countmat', 'n': 3, 'kind': 'bowl', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many spoons on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 spoons in all.”', tool={'k': 'countmat', 'n': 3, 'kind': 'spoon', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many candles on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 candles (Baby Bear is 3)', tool={'k': 'countmat', 'n': 3, 'kind': 'candle', 'layout': 'line'}),
        dict(mode='build', prompt='Listen, then show the claps on your five frame.', correct_when='Builds it: 2 counters on the five frame', tool={'k': 'tenframe', 'count': 2, 'five': True}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'countmat', 'n': 2, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='build', prompt='Put 1 counter on the cake.', correct_when='Builds it: 1 candle drawn', tool={'k': 'tenframe', 'count': 1, 'five': True}),
        dict(mode='build', prompt='Put a counter on 3 cups.', correct_when='Builds it: any 3 cups colored', tool={'k': 'counters', 'n': 3, 'color': 'red'}),
        dict(mode='build', prompt='Put 2 counters.', correct_when='Builds it: 2 spoons drawn', tool={'k': 'objects', 'kind': 'spoon', 'n': 2}),
    ],
    "exit": [
        dict(mode='build', prompt='Put 3 counters on the five frame.', correct_when='Builds it: 3 counters; touch-counts: “There are 3 in all.”', tool={'k': 'tenframe', 'count': 3, 'five': True}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
import svg as _svgm  # noqa: E402


def _counted(kind, n, k, s=110, gap=40):
    """n pictures in a line; the first k are already counted (1, 2 ... under them); the children count the rest."""
    pts = [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)]
    body = A._pics(kind, pts, s)
    body += "".join(f'<text x="{x}" y="{s + 50}" {A._F} font-size="36" font-weight="700" fill="{A.BLU}" text-anchor="middle">{i + 1}</text>'
                    for i, (x, _) in enumerate(pts[:k]))
    return _svgm._svg(12 + n * (s + gap) - gap, s + 62, body)


# decision 7: a partly worked We Do 1 (the I Do 1 type): 2 plates are counted; children count the last one and say how many
add_problem(L, "wedo", dict(prompt="Count the plates.", svg=_counted("plate", 3, 2), a="3. “There are 3 plates in all.”",
                            notes="Partly worked: plates 1 and 2 are counted (the numbers are under them). Children touch the last plate, say “3” and say the stem."),
            dict(intro="In this problem we finish the last step.", point="1, 2 are done. The next number is 3. The last number we say is how many: 3 plates.",
                 steps=["Point to the 1 and the 2 under the plates.", "A child touches the last plate: 3.", "All say: “There are 3 plates in all.”"],
                 say="“1, 2 are counted. Touch the last plate. What number?”", student="“3. There are 3 plates in all.”",
                 ell="Frame: “There are ___ plates.”", tier2="Put 3 real plates out; the child touches the last one.",
                 watch="Starting again at 1 on the last plate. Response: “1, 2 are done. What comes next?”",
                 stuck="Reteach the prerequisite: say 1, 2, 3 in order. Count 3 claps together, then 3 cubes.", tools=N(3)),
            dict(concrete=["Put 3 plates in a row.", "Touch 1, 2 with the child.", "The child touches the last one: 3."], visual=["Point to 1 and 2 under the plates.", "Point to the last plate: 3."],
                 say="“1, 2 ... 3. The last number is how many.”", tools=[OB("plate", 3), TF5(3)]),
            best=[CM(3, "plate", "line"), F5(3), FG(3)], tools=(CM(3, "plate", "line"), F5(3)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many plates on your fingers.', choices=[2, 3, 4], answer=3,
                          correct_when='Shows 3 (fingers or the 3 card): 3 plates', tool={'k': 'countmat', 'n': 3, 'kind': 'plate', 'layout': 'line'}),
            at=0)


# decision 7: 3 ★ problems of one type in a row (count and circle the number): 2 apples, then a new 3 cups and a new 1 banana
def _count_circle(kind, name, n, nums, at):
    nm, one_ = name + "s", name + ("s" if n > 1 else "")
    add_problem(L, "youdo", dict(stars=1, prompt=f"Count the {nm}. Circle the number.",
                                 svg=stack(row([kind] * n, s=80, gap=26), numcards(nums, w=64, h=74, fs=52, gap=18), gap=24), a=str(n)),
                dict(intro=f"In this problem we count the {nm}.", point="★ Touch each one once. The last number tells how many; find that numeral.",
                     steps=["Touch and count.", f"Say the last number: {n}.", f"Circle {n}."], tell="“The last number is how many.”",
                     ell=f"Frame: “There {'are' if n > 1 else 'is'} {n} {one_}.”", tier2=f"Put a counter on each {name}.",
                     watch=f"Circling a different number. Response: “Touch each {name} once. How many?”",
                     stuck="Reteach the prerequisite: touch and count. Move each object to one side as you count it.", tools=N(n)),
                dict(concrete=[f"Put a counter on each {name}.", "Count the counters.", f"Find the {n} card."], visual=[f"Point to each {name}.", f"Circle {n}."],
                     say=f"“{n}. The last number is {n}.”", tools=[OB(name, n), {"k": "numcards", "from": 1, "to": 3}]),
                best=[CM(n, name, "line"), bt.NC(1, 3), F5(n)], tools=(CM(n, name, "line"), bt.NC(1, 3)),
                nopencil=dict(mode='tap', card='number', prompt=f'Point to the number that shows how many {nm}.', choices=[1, 2, 3], answer=n,
                              correct_when=f'Points to or taps {n}: {n}', tool={'k': 'countmat', 'n': n, 'kind': name, 'layout': 'line'}),
                at=at)


_count_circle("mug", "cup", 3, [1, 2, 3], 1)
_count_circle("banana", "banana", 1, [1, 2, 3], 2)
_ST = "Reteach the prerequisite: touch and count to 3. Move each object to one side as you count it: 1, 2, 3."
_SUB = "Reteach the prerequisite: see 1, 2 and 3 on dot plates and show the same on fingers."
fill_teacher(L, {
    "prereq": [(None, _SUB), (None, None)],
    "ido": [(None, _ST), (None, "Reteach the prerequisite: 1 for each. Give each teddy 1 cube, then count the cubes.")],
    "wedo": [(None, None), (None, _ST), (None, _ST), (None, "Reteach the prerequisite: count to 3 in order. Hold up 1, 2, 3 fingers as you say them."),
             (None, "Reteach the prerequisite: 1 counter for 1 clap. Clap once, put 1 counter. Then 2 claps.")],
    "youdo": [(None, _ST), (None, None), (None, None), (None, "Reteach the prerequisite: 1 is one thing on its own. Hold up 1 finger, then 1 cube."),
              (None, "Reteach the prerequisite: stop at the number. Count 3 cubes out of a pile of 5, then stop."),
              (None, "Reteach the prerequisite: count out 2. Put 2 real spoons in the box, then draw them.")],
    "exit": [("“Show me 3. Count them for me.”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count ... Circle the number" problems
