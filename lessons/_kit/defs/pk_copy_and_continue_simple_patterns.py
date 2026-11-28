"""PK4 · Copy and continue simple patterns (Block 2 Step 5).
Sources: WRM Reception Autumn Block 2 (Talk about measure and pattern) Step 5: the teaching slides (AB patterns with
three full repeats: carrot and apple, leaf and conker, stick and acorn; "What pattern can you see?", "Continue the
pattern. The ___ will come next."), the step page (notes and guidance, key questions, sentence stems, adult-led
activities: drum "my turn, your turn", patterns outside with sticks and leaves, cubes and loose parts) and its Guide D
teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, frame, one, row, train, cards, guide, WARM_GUIDE, attach, choose, container,
                         RED, YEL, BLU)

AB = lambda a, b, n=3: [a, b] * n

L = dict(
    id="PK_Copy_and_continue_simple_patterns", warm_h=30, check_h=46,
    tools=["cube", "counters", "objects"],
    grade="PK4",
    title="Copy and continue simple patterns",
    ican="I can copy a pattern and say what comes next.",
    ccss="",
    wrm="WRM Reception · Autumn Block 2 · Step 5",
    student_intro="In this lesson we will copy a pattern and say what comes next.",
    warm4=[
        dict(q=f'<p>Circle the one that is the same.</p>{V(stack(frame(one("car", 100), pad=8, fill="#fff7d6"), choose(["ball", "car", "apple"], s=80, write=False), gap=26))}',
             a="the car (in the middle)", slide="Circle the one that is the same.", strand="Matching", when="last month"),
        dict(q=f'<p>Circle the full cup.</p>{V(side(container("cup", 0.15, s=130), container("cup", 0.95, s=130), container("cup", 0.5, s=130), gap=40))}',
             a="the middle cup", slide="Circle the full cup.", strand="Capacity", when="last week"),
    ],
    prereq=[
        dict(q=f'Circle the banana.{V(choose(["apple", "banana"], s=110, write=False))}', a="the banana (on the right)",
             slide="Circle the banana."),
        dict(q=f'Color the cubes the same.{V(side(train([RED, BLU], s=80), train([], s=80, blanks=2), gap=60))}', a="red, then blue",
             slide="Color the cubes the same: red, blue."),
    ],
    intro=dict(
        vocab=[("pattern", "the same things again and again"), ("copy", "make it the same"), ("continue", "keep it going")],
        svg=row(AB("apple", "banana"), s=80, blanks=1),
        rule="A pattern goes again and again.",
        stem="The ___ comes next.",
    ),
    ido=[
        dict(prompt="Copy my pattern: clap, jump.", svg=cards(AB("clap", "jump"), s=90),
             a="clap, jump, clap, jump, clap, jump",
             notes="DO: Clap, jump, clap, jump, clap, jump. Point to each card as you do it. SAY: 'My turn.' Then 'Your turn.' "
                   "Children copy. All say: 'Clap, jump. Clap, jump.' Then use a drum: tap, shake."),
        dict(prompt="Find what comes next.", svg=row(AB("apple", "banana"), s=96, blanks=1),
             a="apple. “The apple comes next.”",
             notes="Point to each fruit and read the pattern aloud: 'apple, banana, apple, banana, apple, banana.' "
                   "SAY: 'After banana comes ... apple.' All say: 'The apple comes next.' Put a real apple at the end."),
    ],
    wedo=[
        dict(prompt="Find what comes next.", svg=row(AB("date", "banana"), s=96, blanks=1),
             a="date. “The date comes next.”",
             notes="All read the pattern aloud together, pointing: 'date, banana ...' ASK: 'What comes next?' A child puts a date on the end. "
                   "All say: 'The date comes next.'"),
        dict(prompt="Copy the tower.", svg=side(train(AB(RED, YEL), s=50, vertical=True), train([], s=50, blanks=6, vertical=True), gap=80),
             a="red, yellow, red, yellow, red, yellow (top to bottom)",
             notes="Show a cube tower: red, yellow, red, yellow, red, yellow. A child builds the same tower next to it, one cube at a time. "
                   "Check cube by cube: 'Same as mine?' The pattern goes down too."),
        dict(prompt="Find what comes next.", svg=row(AB("cat", "dog"), s=96, blanks=1),
             a="cat. “The cat comes next.”",
             notes="Read it aloud: 'cat, dog, cat, dog, cat, dog.' Children make the sounds: meow, woof. ASK: 'What comes next?' (cat) "
                   "All say: 'The cat comes next.'"),
        dict(prompt="Copy the pattern outside.", svg=row(AB("shell", "feather"), s=96, blanks=2),
             a="shell, feather (copy, then continue: shell, feather)",
             notes="Outside, lay a big pattern on the ground: shell, feather, shell, feather, shell, feather. Partners copy it under yours, "
                   "then put the next 2: shell, feather. All say the pattern aloud to the end."),
    ],
    youdo=[
        dict(stars=1, prompt="Color the next cube.", svg=train(AB(RED, BLU), s=74, blanks=1),
             a="red"),
        dict(stars=1, prompt="Circle what comes next.",
             svg=side(row(["ball", "car", "ball", "car", "ball"], s=70, blanks=1), choose(["ball", "car"], s=60, gap=14, write=False), gap=50),
             a="the car"),
        dict(stars=2, prompt="Color to copy the pattern.", svg=side(train(AB(RED, YEL, 2), s=64), train([], s=64, blanks=4), gap=60, write=True),
             a="red, yellow, red, yellow"),
        dict(stars=3, prompt="Draw the next 2.", svg=row(AB("counter", "ring"), s=74, blanks=2, q=False, write=True),
             a="a dot, then a ring (red counter, then empty circle)"),
    ],
    exit=[
        dict(wide=True, prompt="Copy the train. Add the next cube.", svg=stack(train([BLU, YEL, BLU, YEL], s=64), train([], s=64, blanks=5), gap=24),
             work="", multistep=False, a="blue, yellow, blue, yellow, then blue. “The blue comes next.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 5 · Copy and continue simple patterns"
L["guide_url"] = "https://drive.google.com/file/d/1d7koZkhp0I5CAaYjbime8OsWJ6bImS6j/view"
L["guide"] = guide(
    one_line="An AB pattern repeats 2 things. Children copy it and continue it, saying: “The ___ comes next.”",
    dnm="read the pattern aloud to the end, then say what comes next.",
    model="Real objects in a line with 3 full repeats, left to right; the child's copy goes under it, item under item.",
    avoid="ABC or AAB patterns. Asking children to make up their own pattern (next lesson). Fewer than 3 repeats.",
    rotate="matching, capacity",
    check=["Name 2 things: “What is this? And this?”", "Copy 2 cubes: red, blue."],
    gate="if a child cannot copy red, blue, copy 2 items first, then 4. Use the drum (tap, shake) if objects overload.",
    words=["<b>pattern</b> = the same things again and again", "<b>copy</b> = make it the same", "<b>continue</b> = keep it going"],
    tw=["“Copy my pattern.”", "“What is the pattern? Say it with me.”", "“What comes next?”"],
    routine="See or hear it, touch each part, say “a, b, a, b”, place what comes next, say the stem.",
    ido_route=["Clap, jump: my turn, your turn.", "Apple, banana: read it aloud, say what comes next."],
    ido_watch=["<b>Puts any fruit:</b> “Read it: apple, banana ... what must come here?”"],
    wedo="Date and banana, a cube tower going down, cat and dog, then a shell and feather pattern outside.",
    wedo_watch=["<b>Puts 2 the same (a, a):</b> “After date always comes ... banana.”"],
    youdo="Read each prompt aloud and point. Cubes and crayons (red, blue, yellow) on the tables. Check every child's first ★ problem.",
    skip="Protect: color the next cube. Leave the drawing (★★★) until copy and continue is secure.",
    exit_items=["Child copies blue, yellow, blue, yellow with cubes and adds the next cube (blue).", "Child says: “The pattern is blue, yellow. The blue comes next.”"],
    showcall="Show an AB pattern with the last thing hidden. “Read the pattern. What comes next? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“The pattern is ___, ___.” “The ___ comes next.”",
    support="A tray with only the 2 pattern things, and one full repeat to copy under.",
    resources="WRM Reception Autumn Block 2 Step 5 slides and adult-led ideas (drum, cubes, loose parts, sticks and leaves outside). "
              "Get ready: multilink cubes (red, blue, yellow), a drum or tambourine, real apples, bananas and dates, shells and feathers.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will copy a pattern and say what comes next.",
                       point="A pattern is the same things again and again.",
                       ell="Pre-teach 3 words: pattern (point along), copy (do the same), continue (roll your hands: keep going).",
                       student="“The ___ comes next.” Rehearse: choral, partner, on your own.",
                       tier2="Use 2 very different real objects. Build the copy under the model.")
CUBE = lambda n=6: [{"k": "counters", "n": n, "color": "red"}]
attach(L, {
    "prereq": [
        _gd(intro="Here is an apple and a banana. Find the banana.", steps=["Point to each fruit.", "Say its name.", "Circle the banana."],
            tools=[{"k": "objects", "kind": "apple", "n": 1, "color": "red", "label": "Picture counters: the apple (hold a real banana)"}],
            point="Name the 2 things first, so we can say the pattern aloud.", ell="Hold up a real banana: “banana.” Children say it.",
            tier2="Give the real fruit to hold.", watch="Circling the apple. Response: “This is an apple: round and red. Where is the banana?”", say="“Which one is the banana? How do you know?”"),
        _gd(intro="We copy 2 cubes: red, blue.", steps=["Point: red, then blue.", "Color the first cube red.", "Color the next cube blue."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 1, "blanks": 0, "items": "colors"}, {"k": "cube", "towers": [1, 1]}],
            point="To copy, put each cube under the same cube: same color, same order.", ell="Say the colors: “red, blue.”",
            tier2="Build it with real cubes first.", watch="Coloring blue first. Response: “Look at mine. Which color is first? Copy it, one under one.”",
            stuck="Gate: if a child cannot copy red, blue, copy 1 cube, then 2, before the lesson.", say="“Which color is first? How do you know?”"),
    ],
    "ido": [
        _gd(intro="Copy my pattern: clap, jump.", steps=["Do it: clap, jump, clap, jump.", "Say: “My turn.”", "Children copy: “Your turn.”", "All say: “clap, jump.”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 0, "items": "objects"}],
            point="A pattern can be actions and sounds. Clap, jump is the part that repeats.", say="“Copy my pattern. What do you see? What repeats?”", student="“Clap, jump. Clap, jump.”",
            ell="Do it with no words first, then add the words.", tier2="Slow down: 2 actions, then stop.",
            watch="Clapping twice. Response: “The part is clap, then jump. Watch me: clap, jump.”"),
        _gd(intro="Look at the fruit. What comes next?", steps=["Point and read: apple, banana ...", "Read to the end.", "Say: “After banana comes apple.”", "Say: “The apple comes next.”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 1, "items": "objects"}],
            point="Read the pattern to the end. The part apple, banana repeats, so after banana comes apple.", say="“Read it with me. What comes next? Why?”", student="“The apple comes next.”",
            ell="Frame: “The ___ comes next.”", tier2="Use real fruit in a line.",
            watch="Saying banana. Response: “The last one is banana. What always comes after banana? Apple.”"),
    ],
    "wedo": [
        _gd(intro="Look at the dates and bananas. What comes next?", steps=["Read the pattern aloud.", "Stop at the end.", "Say what comes next: date."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 1, "items": "objects"}],
            point="The part date, banana repeats. After banana comes date.", say="“What comes next? How do you know?”", student="“The date comes next.”",
            ell="Point to each one as the class says it.", tier2="Put real dates and bananas in a line.",
            watch="Putting a banana. Response: “Read it again. After banana comes ...? Date, every time.”"),
        _gd(intro="Here is a tower. We copy it.", steps=["Look at the top cube: red.", "Put a red cube.", "Next: yellow. Keep going.", "Check: “Same as mine?”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 0, "items": "colors"}, {"k": "cube", "towers": [6]}],
            point="A pattern can go down too. The part red, yellow repeats from top to bottom.", say="“Copy my tower. What repeats?”", student="“Red, yellow, red, yellow.”",
            ell="Say each color as you build.", tier2="Build it beside the model, cube by cube.",
            watch="Two reds together. Response: “The part is red, yellow. After red comes ... yellow.”"),
        _gd(intro="Look at the cats and dogs. What comes next?", steps=["Read it: cat, dog ...", "Make the sounds: meow, woof.", "Say: “The cat comes next.”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 1, "items": "objects"}],
            point="Say the pattern aloud to the end. The part cat, dog repeats, so after dog comes cat.", say="“What comes next? How do you know?”", student="“The cat comes next.”",
            ell="Animal sounds help children say the pattern.", tier2="Point to each picture with the child's finger.",
            watch="Saying dog. Response: “The last one is dog. After dog comes ...? Cat.”"),
        _gd(intro="We copy a pattern outside: shell, feather.", steps=["Copy it under mine.", "Read it to the end.", "Put the next 2: shell, feather."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 2, "items": "objects"}],
            point="Copy, then continue: continue means the same part again, shell, feather.", say="“Copy my pattern. Then keep it going. What comes next? Why?”", student="“Shell, feather, shell, feather.”",
            ell="Partners say the pattern together.", tier2="Copy only 2 first, then add more.",
            watch="Adding any object. Response: “Continue means the same part again: shell, feather.”"),
    ],
    "youdo": [
        _gd(intro="Look at the train. Color the next cube.", steps=["Read the colors: red, blue ...", "Stop at the end: blue.", "Color the next cube red."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 1, "items": "colors"}],
            point="The part red, blue repeats. After blue comes red.", ell="Frame: “The red comes next.”", tier2="Give real red and blue cubes.",
            tell="“Read the colors to the end.”", watch="Coloring blue. Response: “After blue comes ...? Say the part: red, blue.”"),
        _gd(intro="Look at the ball and car. What comes next?", steps=["Read it: ball, car, ball ...", "The last one is ball.", "Circle the car."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 2, "items": "objects"}],
            point="The part ball, car repeats. After ball comes car.", ell="Frame: “The car comes next.”", tier2="Point to each picture with them.",
            tell="“Say the pattern first.”", watch="Circling the ball. Response: “Read it: ball, car, ball ... After ball comes car.”"),
        _gd(intro="Copy the cube train.", steps=["Look at the first cube: red.", "Color the first empty cube red.", "Next: yellow. Keep going."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 0, "items": "colors"}],
            point="★★ Copy cube by cube: each empty cube the same color as the cube in the same place.", ell="Say each color as you color.", tier2="Cover the rest; show one cube at a time.",
            tell="“Look at the model, then color the same.”", watch="Colors out of order. Response: “Point to the same cube in the model. Is it the same color?”"),
        _gd(intro="Look at the dot and ring. Draw the next 2.", steps=["Read it: dot, ring ...", "Draw a dot.", "Draw a ring."],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 3, "blanks": 2, "items": "shapes"}],
            point="★★★ The part dot, ring repeats. After the last ring: dot, then ring.", ell="Frame: “Next is dot, then ring.”", tier2="Use red counters and empty rings to build it first.",
            tell="“Draw 2 things.”", watch="Drawing 2 dots. Response: “After dot comes ...? Ring. The part is dot, ring.”",
            reveals="Continues an AB pattern 2 more. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Copy the train. Add the next cube.", steps=["Build blue, yellow, blue, yellow.", "Add the next cube: blue.", "Say: “The blue comes next.”"],
            tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "colors"}],
            point="Copy an AB pattern and continue it; the part that repeats tells what comes next.", reveals="Copies and adds blue; names both parts. Note who adds any color.",
            ell="Frame: “The pattern is blue, yellow. The blue comes next.”", tier2="Allow real cubes.",
            watch="Adding yellow. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(2), _E[0], _E[1], w.more("cookie", 2, 5, when="last month")])


# ---- qw7 b13 (26 Nov additions): Visual / concrete support card on every problem (tools pre-loaded); warm4_guides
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


def _PM(rep, bl, items="objects"):
    return {"k": "patternmaker", "pattern": "AB", "repeats": rep, "blanks": bl, "items": items}


def _ab(a, b, nxt, things, rep=3, bl=1, items="objects"):
    return _S([f"Lay out real {things}: {a}, {b}, {a}, {b}, {a}, {b}.", "Touch each one and say it aloud.", f"Say what comes next. Put it at the end: {nxt}."],
              [f"Draw a ring around each {a}, {b}.", f"After {b} always comes {a}." if nxt == a else f"After {a} always comes {b}."],
              f"“The pattern is {a}, {b}. The {nxt} comes next.” It goes again and again, so we know what is next.",
              [_PM(rep, bl, items)])


def _copyS(a, b, n, things="cubes", items="colors"):
    seq = ", ".join([a, b] * n)
    return _S([f"Build the model with real {things}: {seq}.", "Build your copy under it, one under one.", "Check each one: “Same as mine?”"],
              ["Point to a cube in the model, then the one under it.", "Color it the same."],
              f"“My copy is the same: {seq}.”", [_PM(n, 0, items), {"k": "cube", "towers": [2 * n]}])


_add26(L, {
    "prereq": [_S(["Hold a real apple and a real banana.", "Say each name. Hold up the banana."], ["Point to each fruit in the picture.", "Long and yellow: the banana. Circle it."],
                  "“This is a banana. This is an apple.” We name the things so we can say a pattern.", [{"k": "objects", "kind": "apple", "n": 1, "color": "red", "label": "Picture counters: the apple (hold a real banana)"}]),
               _copyS("red", "blue", 1)],
    "ido": [_S(["Clap, jump, clap, jump, clap, jump. Children copy.", "Then use a drum: tap, shake, tap, shake."], ["Point to the cards: clap, jump, clap, jump.", "Ring each clap, jump."],
               "“Clap, jump. Clap, jump. It goes again and again.”", [_PM(3, 0)]),
            _ab("apple", "banana", "apple", "fruit")],
    "wedo": [_ab("date", "banana", "date", "fruit"), _copyS("red", "yellow", 3), _ab("cat", "dog", "cat", "toy animals"),
             _S(["Lay shell, feather, shell, feather, shell, feather on the ground.", "Copy it under, one under one.", "Put the next 2: shell, feather."],
                ["Ring each shell, feather.", "Draw the next 2: shell, feather."], "“The pattern is shell, feather. Shell, feather comes next.”", [_PM(3, 2)])],
    "youdo": [_ab("red", "blue", "red", "cubes", items="colors"), _S(["Lay out a toy ball, car, ball, car, ball.", "Say it aloud. What comes after ball? Put a car."],
                                                                     ["Ring each ball, car.", "The last ring has only a ball: a car comes next."],
                                                                     "“The pattern is ball, car. The car comes next.”", [_PM(2, 2)]),
              _copyS("red", "yellow", 2),
              _S(["Lay out a red counter, a ring, a counter, a ring, a counter, a ring.", "Say it: dot, ring ... Put the next 2: a counter, a ring."],
                 ["Ring each dot, ring pair.", "Draw the next 2: a dot, then a ring."], "“Dot, ring. Dot, ring. A dot and a ring come next.”",
                 [_PM(3, 2, "shapes"), {"k": "counters", "n": 4, "color": "red"}])],
    "exit": [_S(["Build blue, yellow, blue, yellow with real cubes.", "Copy it under, one under one.", "Add the next cube: blue."],
                ["Point along: blue, yellow, blue, yellow.", "After yellow comes blue. Color it blue."], "“The pattern is blue, yellow. The blue comes next.”",
                [_PM(2, 1, "colors"), {"k": "cube", "towers": [5]}])],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each.", "The last number is 2."],
          point="One touch, one number. The last number tells how many.", ell="Frame: “There are 2 fingers.”", tier2="Show 2 fingers on your own hand.",
          watch="Saying 5 for the hand. Response: “Count only the fingers that are up.”", tools=[{"k": "fingers", "n": 2}],
          support=_S(["Hold up 2 fingers.", "Touch each one and count: 1, 2."], ["Point to each finger in the picture.", "The last number is 2."],
                     "“1, 2. There are 2 fingers.”", [{"k": "fingers", "n": 2}, {"k": "dotcards", "n": 2}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the car on top.", "Look at the 3 pictures.", "Circle the car."],
          point="The same means it looks just like it: same shape, same kind.", ell="Frame: “This car is the same.”", tier2="Hold a real toy car next to each picture.",
          watch="Circling the ball. Response: “Is it a car? Look at the top picture again.”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "car", "n": 1}, {"kind": "apple", "n": 1}]}],
          support=_S(["Hold a toy car.", "Put it next to a ball, a car and an apple.", "Which one matches? The car."], ["Point to the top car, then to each picture.", "Circle the car."],
                     "“Same shape, same kind: the car.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "car", "n": 1}, {"kind": "apple", "n": 1}]}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at the 3 cups.", "Find the cup filled to the top.", "Circle it."],
          point="Full means filled to the top. Half full is in the middle. Nearly empty has a little.", ell="Frame: “This cup is full.”", tier2="Fill a real cup to the top.",
          watch="Circling the half full cup. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.15, 0.95, 0.5]}],
          support=_S(["Pour a little water in a cup, then half, then to the top.", "To the top: full."], ["Point to the water line in each cup.", "The top one: full. Circle it."],
                     "“Full is to the top.”", [{"k": "jug", "scale": False, "jugs": [0.15, 0.95, 0.5]}])),
    _gd26(intro="In this box we find the set with more.", steps=["Look at both sets of cookies.", "Line them up: one with one.", "Circle the set with some left over: 5."],
          point="More means a bigger number. Match one to one: the set with some left over has more.", ell="Frame: “5 is more than 2.”", tier2="Line up real cookies or counters.",
          watch="Circling the set of 2. Response: “Match them up. Which set has some left over?”", tools=[{"k": "compare", "a": 2, "b": 5}],
          support=_S(["Make 2 counters and 5 counters in 2 lines.", "Match them one to one.", "5 has 3 left over: 5 is more."], ["Draw a line from each cookie on the left to one on the right.", "The right set has some left: more."],
                     "“5 is more than 2.”", [{"k": "compare", "a": 2, "b": 5}, {"k": "counters", "n": 5}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
set_best(L, {
    "warm": [
        [b.FG(2), b.DC(2, "dice"), b.FD(2, "fingers")],
        [b.OBI(("ball", 1), ("car", 1), ("apple", 1)), b.SORT(["ball", "car", "apple"], ["the same as car", "not the same"], answers=["not the same", "the same as car", "not the same"])],
        [b.JUG(0.15, 0.95, 0.5), b.POUR(["cup", "cup", "cup"], [0.15, 0.95, 0.5], ask="full")],
        [b.ML(2, 5, "cookie", "cookie"), b.CMP(2, 5), b.CT(2, 5)],
    ],
    "prereq": [
        [{"k": "objects", "kind": "apple", "n": 1, "color": "red", "label": "Picture counters: the apple (hold a real banana)"}, b.SORT(["apple", "banana"], ["banana", "not a banana"], answers=["not a banana", "banana"])],
        [b.PAT("AB", items="colors", repeats=1, blanks=0), b.OBI(("cube", 1, "red"), ("cube", 1, "blue")), b.CT(2)],
    ],
    "ido": [b.PATB("AB", 3, 0, items="objects"), b.PATB("AB", 3, 1, items="objects", colors=("red", "yellow"))],
    "wedo": [b.PATB("AB", 3, 1, items="objects", colors=("brown", "yellow")), [b.PAT("AB", items="colors", repeats=3, blanks=0), b.OBI(("cube", 3, "red"), ("cube", 3, "yellow")), b.CT(6)],
             b.PATB("AB", 3, 1, items="objects"), b.PATB("AB", 3, 2, items="objects")],
    "youdo": [b.PATB("AB", 3, 1), b.PATB("AB", 2, 2, items="objects"), [b.PAT("AB", items="colors", repeats=2, blanks=0), b.OBI(("cube", 2, "red"), ("cube", 2, "yellow")), b.CT(4)],
              b.PATB("AB", 3, 2, items="shapes")],
    "exit": [[b.PAT("AB", items="colors", repeats=2, blanks=1), b.OBI(("cube", 3, "blue"), ("cube", 2, "yellow")), b.CT(5)]],
})
set_support_tools(L, {
    "warm": [(b.FG(2), b.DC(2)), (b.OBI(("ball", 1), ("car", 1), ("apple", 1)), b.OBI(("ball", 1), ("car", 1), ("apple", 1))), (b.POUR(["cup"], [0.5], ask="full"), b.JUG(0.15, 0.95, 0.5)),
             (b.ML(2, 5, "counter", "counter"), b.ML(2, 5, "cookie", "cookie"))],
    "prereq": [({"k": "objects", "kind": "apple", "n": 1, "color": "red", "label": "Picture counters: the apple (hold a real banana)"}, b.SORT(["apple", "banana"], ["banana", "not a banana"], answers=["not a banana", "banana"])),
               (b.OBI(("cube", 1, "red"), ("cube", 1, "blue")), b.PAT("AB", items="colors", repeats=1, blanks=0))],
    "ido": [b.PATS("AB", 3, 0, items="objects"), b.PATS("AB", 3, 1, items="objects", colors=("red", "yellow"))],
    "wedo": [b.PATS("AB", 3, 1, items="objects", colors=("brown", "yellow")), (b.OBI(("cube", 3, "red"), ("cube", 3, "yellow")), b.PAT("AB", items="colors", repeats=3, blanks=0)),
             b.PATS("AB", 3, 1, items="objects"), b.PATS("AB", 3, 2, items="objects")],
    "youdo": [b.PATS("AB", 3, 1), b.PATS("AB", 2, 2, items="objects"), (b.OBI(("cube", 2, "red"), ("cube", 2, "yellow")), b.PAT("AB", items="colors", repeats=2, blanks=0)), b.PATS("AB", 3, 2, items="shapes")],
    "exit": [(b.OBI(("cube", 3, "blue"), ("cube", 2, "yellow")), b.PAT("AB", items="colors", repeats=2, blanks=1))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 2}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the car (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1}, {'kind': 'car', 'n': 1}, {'kind': 'apple', 'n': 1}]}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.15, 0.95, 0.5]}),
        dict(mode='point', prompt='Point to the set with more.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the set on the right (5 cookies)', tool={'k': 'matchline', 'a': 2, 'b': 5, 'kind_a': 'cookie', 'kind_b': 'cookie'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the banana.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the banana (on the right)', tool={'k': 'objects', 'kind': 'apple', 'n': 1, 'color': 'red', 'label': 'Picture counters: the apple (hold a real banana)'}),
        dict(mode='build', prompt='Use cubes to show the cubes the same: red, blue.', correct_when='Builds it: red, then blue', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 1}),
    ],
    "ido": [
        dict(mode='build', prompt='Copy my pattern: clap, jump.', correct_when='Builds it: clap, jump, clap, jump, clap, jump', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 0, 'repeats': 3}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to apple. “The apple comes next.”', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 3}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to date. “The date comes next.”', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 3}),
        dict(mode='build', prompt='Copy the tower.', correct_when='Builds it: red, yellow, red, yellow, red, yellow (top to bottom)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 3}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to cat. “The cat comes next.”', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 3}),
        dict(mode='build', prompt='Copy the pattern outside.', correct_when='Builds it: shell, feather (copy, then continue: shell, feather)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 2, 'repeats': 3}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use cubes to show the next cube.', correct_when='Builds it: red', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 1, 'repeats': 3}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to the car', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 2, 'repeats': 2}),
        dict(mode='build', prompt='Use cubes to copy the pattern.', correct_when='Builds it: red, yellow, red, yellow', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 2}),
        dict(mode='build', prompt='Use cubes to show the next 2.', correct_when='Builds it: a dot, then a ring (red counter, then empty circle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 2, 'repeats': 3}),
    ],
    "exit": [
        dict(mode='build', prompt='Copy the train, then add the next cube.', correct_when='Builds it: blue, yellow, blue, yellow, then blue. “The blue comes next.”', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 1, 'repeats': 2}),
    ],
})
