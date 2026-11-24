"""Kindergarten · Add or subtract 1 or 2.
Sources: WRM Y1 Autumn Block 2 Step 17 teaching slides, worksheet, TA pre-teach, true or false, answers and its
Guide D teaching guide (Curriculum Hub). More means add: jump forwards. Fewer or less means subtract: jump backwards.
Pictures are redrawn: 0 to 10 number lines with jumps of 1, rows of cookies, stickers and carrots, big draw boxes."""
import svg
from lessons import _gd, SBOX  # noqa: F401
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, fr, frs, TF
from defs._k_w13 import MINUS, think
from defs._wk14k import choices, things, many
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._b010 import jl, drawbox, row, named, ar, YEL, RED

M = MINUS
NL = lambda start, n=0, back=False: {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [start],
                                    "jumps": [[start - i, start - i - 1, ""] if back else [start + i, start + i + 1, ""] for i in range(n)]}
TFR = lambda n: {"k": "tenframe", "count": n}
CT = lambda n, c="red": {"k": "counters", "n": n, "color": c}
NT = lambda a, b, hide=(), marker=None: dict({"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}, **({"marker": marker} if marker is not None else {}))
STEM = "2 more than ___ is ___. 2 less than ___ is ___."
LN = dict(unit=40, fs=32)          # a big 0 to 10 number line

L = dict(
    id="K_Add_or_subtract_1_or_2", warm_h=30, check_h=48,
    tools=["numberline", "tenframe", "counters", "numbertrack"],
    grade="Kindergarten",
    title="Add or subtract 1 or 2",
    ican="I can add or subtract 1 or 2 on a number line.",
    ccss="K.OA.A.5",
    wrm="WRM Year 1 · Autumn Block 2 · Step 17",
    student_intro="In this lesson we will add or subtract 1 or 2. More means jump forwards. Fewer means jump backwards.",
    warm4=[
        dict(q=f'Count the stars.<div class="vis">{things(many("star", 7, YEL), s=50, per=4)}</div>', a="7", slide="Count the stars.",
             strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>rectangle</b>.<div class="vis">{wshapes("tri", "circle", "rect")}</div>', a="the rectangle (on the right)",
             slide="Circle the rectangle.", strand="Shape", when="last term", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([12, 15])}', a="15", slide="Circle the greater number: 12 or 15.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count in 10s.<div class="vis">{trk([40, 50, 60, None], cell=62, h=58, fs=27)}</div>', a="70",
             slide="Count in 10s: 40, 50, 60, ___", strand="Count in 10s", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'What is <b>1 more</b> than 6?<p class="big">{SBOX}</p>', a="7",
             slide="There are 6 counters. 1 more than 6 is ___"),
        dict(q=f'Count backwards.<div class="vis">{trk([8, 7, 6, None], cell=40, h=44, fs=24)}</div>', a="5",
             slide="Count backwards: 8, 7, 6, ___"),
        dict(q=f'Sam has 5. Ron has 3. Who has <b>fewer</b>?{choices(["Sam", "Ron"])}', a="Ron", slide="Sam has 5 cookies. Ron has 3 cookies. Who has fewer?"),
    ],
    intro=dict(
        vocab=[("more · add", "jump forwards on the number line"), ("fewer · less", "subtract: jump backwards"),
               ("jump", "move 1 number on the number line")],
        svg=jl(0, 10, start=4, n=2, land=True, write=False, unit=60, fs=30),
        rule="Add 1 or 2: jump forwards. Subtract 1 or 2: jump backwards. 1 jump for each number.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Mo has 4 stickers. Kim has 1 more. Draw Kim's stickers.",
             svg=named([("Mo", "star", 4), ("Kim", "star", None)], s=40, lw=76, per=6, write=True),
             work=fr("4 + 1 = {B}"), a="5. Kim has 5 stickers. 4 + 1 = 5"),
        dict(prompt="Jump forwards 2. Complete.", svg=jl(0, 10, start=4, **LN), work=fr("4 + 2 = {B}"), a="6. Start at 4: 5, 6."),
    ],
    wedo=[
        dict(prompt="Kim has 6 sweets. Ron has 2 fewer. Draw Ron's sweets.",
             svg=named([("Kim", "sweet", 6), ("Ron", "sweet", None)], s=40, lw=76, write=True),
             work=fr(f"6 {M} 2 = " + "{B}"), a=f"4. Ron has 4 sweets. 6 {M} 2 = 4"),
        dict(prompt="Jump backwards 2. Complete.", svg=jl(0, 10, start=7, **LN), work=fr(f"7 {M} 2 = " + "{B}"), a="5. Start at 7: 6, 5."),
        dict(prompt="Tiny says: “2 more than my number is 5.” What is Tiny's number? Circle.",
             work=choices([3, 7]), a="3. 3 + 2 = 5. Jump backwards 2 from 5."),
        dict(prompt="Complete. Do they land on the same number? Circle.",
             work=fr(f"9 {M} 1 = " + "{S}" + " &nbsp; 6 + 2 = {S}") + TF, a=f"9 {M} 1 = 8 and 6 + 2 = 8. True: both land on 8."),
    ],
    youdo=[
        dict(stars=1, prompt="Ron has 1 more cookie than Sam. Draw Ron's cookies.",
             svg=named([("Sam", "cookie", 6), ("Ron", "cookie", None)], s=38, lw=76, per=7, write=True),
             work=fr("Ron has {B}."), a="7"),
        dict(stars=1, prompt="Sam has 6 cookies. Mo has 1 fewer. How many does Mo have?",
             svg=row("cookie", 6, s=46), work=fr("Mo has {B}."), a="5"),
        dict(stars=1, prompt="Jump forwards 1. Complete.", svg=jl(0, 10, start=7, **LN), work=fr("7 + 1 = {B}"), a="8"),
        dict(stars=2, prompt="Jo has 2 more cookies than Sam. Draw Jo's cookies.",
             svg=named([("Sam", "cookie", 6), ("Jo", "cookie", None)], s=36, lw=70, per=8, write=True),
             work=fr("Jo has {B}."), a="8"),
        dict(stars=2, prompt="Sam has 6 cookies. Ben has 2 fewer. How many does Ben have?",
             svg=row("cookie", 6, s=46), work=fr("Ben has {B}."), a="4"),
        dict(stars=2, prompt="Jump backwards 2. Complete.", svg=jl(0, 10, start=10, **LN), work=fr(f"10 {M} 2 = " + "{B}"), a="8"),
        dict(stars=3, prompt=f"Show 8 {M} 1 and 5 + 2. Same number? Circle.",
             svg=jl(0, 10, start=None, unit=40, fs=32),
             work=fr(f"8 {M} 1 = " + "{S}" + " &nbsp; 5 + 2 = {S}") + TF, a=f"8 {M} 1 = 7 and 5 + 2 = 7. True: both land on 7."),
        dict(stars=3, prompt="What is Tiny's number?", svg=think("Tiny", "2 less than|my number is 4", w=260),
             work=fr("Tiny's number: {B}"), a=f"6. 6 {M} 2 = 4. Jump forwards 2 from 4."),
    ],
    exit=[
        dict(wide=True, prompt="Sam has 5 cookies. Jo has 2 more. How many does Jo have?",
             svg=row("cookie", 5, s=40, gap=30),
             work=fr("Jo has {B}."), a="7"),
        dict(wide=True, prompt="Ned has 8 carrots. Ned eats 1 carrot. Complete.",
             work=fr(f"8 {M} " + "{B} = {B}"), a=f"8 {M} 1 = 7"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 17 · Add or subtract 1 or 2"
L["guide_url"] = "https://drive.google.com/file/d/1-vvjuZszE09HVfzoCZXR4wYiFasAx-kO/view"
STRANDS = ["count", "shape", "compare", "count in 10s"]
L["guide"] = guide(
    one="Add 1 or 2 means count forwards; subtract 1 or 2 means count backwards: “2 more than ___ is ___. 2 less than ___ is ___.”",
    dnm="more means add and jump forwards; fewer or less means subtract and jump backwards. Land ON the next number for jump 1.",
    model="A 0 to 10 number line: ring the start, draw 1 arc for each jump. A ten frame and counters support the smallest numbers.",
    avoid="Numbers over 10 and crossing 10. Counting the start number as jump 1 (5, 4 for 5 − 2 gives 4, not 3).",
    strands=STRANDS,
    checks=["1 more than 6 is 7.", "Count backwards: 8, 7, 6, 5.", "Fewer: Ron has 3, Sam has 5, so Ron has fewer."],
    gate="if 1 less is not secure, stay here. Run the TA pre-teach first: build a digit on a ten frame, take 1 away, say “1 less than ___ is ___”.",
    vocab=[("more · add", "jump forwards on the number line"), ("fewer · less", "subtract: jump backwards"), ("jump", "move 1 number on the number line")],
    words=["“Is it more, or fewer? So do we add or subtract?”", "“Start at ___. Jump forwards or backwards? How many jumps?”",
           "“What do you notice? Do they land on the same number?”"],
    routine="See it, touch the start, say it, write it. Choral, then partner, then alone.",
    route=["Read the word: more, or fewer or less?", "Decide: add or subtract?", "Ring the start number on the number line.",
           "Jump forwards to add, backwards to subtract: 1 or 2 jumps.", "Say the stem. Write the number sentence."],
    ido_watch=["<b>Counts the start as jump 1:</b> “Land ON the next number. That is jump 1.”",
               "<b>One big jump for 2:</b> “2 jumps: jump, jump.” Draw 2 small arcs."],
    talk="A says a number and “1 more” or “2 less”. B rings the start and jumps. Swap.",
    wedo_watch=["<b>Adds for “fewer”:</b> “Fewer: does Ron have more or less? So we jump backwards.”",
                "<b>Tiny's number is 7:</b> “7 is 2 more than 5. Jump backwards 2 from 5 to find the start.”"],
    stuck="Forced choice: “More or fewer?” Then: “Forwards or backwards?” Do 1 jump before 2 jumps.",
    indep="Check every student's first ★ problem within 2 minutes. A 0 to 10 number line and counters on the tables.",
    skip="Protect: more is add and fewer is subtract, and jumps of 1 and 2. Leave the same-answer lines and Tiny's number until the jumps are secure.",
    exits=["Jo has 7. Shows: more means add, jump forwards 2.", f"8 {M} 1 = 7. Shows: eats means subtract; writes the number sentence."],
    show=f"Show a 0 to 10 number line. “Prove 7 {M} 2 lands on the same number as 3 + 2.” (Both land on 5.)",
    stems="“1 more than ___ is ___.” “2 less than ___ is ___.” “I add, so I jump forwards.” “I subtract, so I jump backwards.”",
    support="A 0 to 10 number line, ten frames, counters and mini whiteboards.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students touch each star, trace each shape and point along the number track.")
L["learn_guide"] = learn_note(["more · add", "fewer · less", "jump"], "More means add: jump forwards. Fewer or less means subtract: jump backwards.",
                              say="“4 + 2. Ring 4. Jump forwards: 5, 6. I land on 6.”", student="“2 more than ___ is ___.”",
                              tier2="Put a finger on the start. Move it 1 number for each jump. Say each number you land on.",
                              watch="Counting 4 as jump 1. Response: “Land ON the next number: 5 is jump 1.”", ar=["number line", "add", "subtract"])

finish5(L, {
    "prereq": [
        P("In this problem we find 1 more than 6.", "1 more is the next number.", ["Build 6 on a ten frame.", "Add 1 more counter.", "Say: “1 more than 6 is 7.”"],
          "“What is 1 more than 6?”", "“1 more than 6 is ___.”", "Show 1 finger for “1 more”. " + ar("1 more"),
          "Put 1 more counter on the ten frame. Count all.", "Writing 5. Response: “More means 1 is added. The number gets bigger.”",
          [TFR(6), CT(7)]),
        P("In this problem we count backwards from 8.", "Count backwards: 1 less each time.", ["Read 8, 7, 6.", "Say the number before 6.", "Write 5."],
          "“Count backwards with me: 8, 7, 6 ...”", "“The number after 6 when I count backwards is ___.”", "Point down for backwards. " + ar("count backwards"),
          "Count backwards on a 0 to 10 number line.", "Writing 7 again. Response: “6 is done. Say the next one: 5.”", [NT(8, 5, hide=[5], marker=8), NL(8)]),
        P("In this problem we find who has fewer cookies.", "Fewer means not as many.", ["Sam has 5. Ron has 3.", "3 is less than 5.", "Circle Ron: Ron has fewer."],
          "“Who has fewer cookies?”", "“Ron has fewer cookies.”", "Hands close together for “fewer”. " + ar("fewer"),
          "Line up 5 and 3 counters. Match them 1 to 1.", "Circling Sam. Response: “Sam has more. Who has fewer?”", [CT(5), CT(3, "yellow")]),
    ],
    "ido": [
        P("In this problem we find 1 more than 4.", "More means add.", ["Count Mo's stickers: 4.", "Kim has 1 more: draw 5.", "Say: “1 more than 4 is 5.”", "Write 4 + 1 = 5."],
          "“Kim has 1 more. Do we add or subtract? We add.”", "“1 more than 4 is ___.”", "Point to Kim's empty band: “1 more.” " + ar("more", "add"),
          "Build 4 counters. Add 1 more.", "Drawing 4 for Kim. Response: “Kim has 1 MORE than Mo.”", [CT(5), TFR(5), NL(4, 1)]),
        P("In this problem we add 2 on the number line.", "Add 2: 2 jumps forwards.", ["Ring 4.", "Jump forwards: 5, 6.", "Write 4 + 2 = 6."],
          "“Start at 4. Jump forwards 2: 5, 6.”", "“I add, so I jump forwards. I land on ___.”", "Show 2 jumps with your hand. " + ar("jump", "number line"),
          "Move a finger 1 number for each jump.", "Writing 5 (counts 4 as jump 1). Response: “Land ON 5 for jump 1.”", [NL(4, 2), TFR(6)]),
    ],
    "wedo": [
        P("In this problem we find 2 fewer than 6.", "Fewer means subtract.", ["Count Kim's sweets: 6.", "Ron has 2 fewer: count backwards 5, 4.", "Draw 4 sweets for Ron.", f"Write 6 {M} 2 = 4."],
          "“Fewer: do we add or subtract?”", "“2 less than 6 is ___.”", "Hands close together for “fewer”. " + ar("fewer", "subtract"),
          "Build 6 counters. Take 2 away.", "Writing 8 (adds). Response: “Fewer means subtract. The number gets smaller.”", [CT(6), NL(6, 2, back=True)]),
        P("In this problem we subtract 2 on the number line.", "Subtract 2: 2 jumps backwards.", ["Ring 7.", "Jump backwards: 6, 5.", f"Write 7 {M} 2 = 5."],
          "“Start at 7. Jump backwards 2.”", "“7 subtract 2 is ___.”", "Partners say each jump. " + ar("jump", "subtract"),
          "Finger on 7. Move back 1 number for each jump.", "Writing 6 (counts 7 as a jump). Response: “Land ON 6 for jump 1.”", [NL(7, 2, back=True), TFR(7)]),
        P("In this problem we find Tiny's number.", "Work backwards from the clue.", ["2 more than Tiny's number is 5.", "Start at 5. Jump backwards 2: 3.", "Check: 3 + 2 = 5."],
          "“5 is 2 MORE. So Tiny's number is 2 less.”", "“Tiny's number is ___.”", "Read the cloud aloud twice. " + ar("more", "count backwards"),
          "Try each number: 3 + 2 and 7 + 2 on the number line.", "Circling 7. Response: “7 + 2 is 9, not 5. Jump backwards from 5.”", [NL(5, 2, back=True), CT(5)]),
        P("In this problem we see if 2 sentences land on the same number.", "Different jumps can land on the same number.",
          [f"Ring 9. Jump backwards 1: 8.", "Ring 6. Jump forwards 2: 8.", "Both land on 8. Circle true."],
          "“What do you notice? Do they land on the same number?”", "“They both land on ___.”", "Point to each landing number. " + ar("same", "number line"),
          "Do one line at a time. Cover the other.", "Circling false (jumps look different). Response: “Look where they land.”", [NL(9, 1, back=True), NL(6, 2)]),
    ],
    "youdo": [
        P("In this problem we draw 1 more cookie than Sam.", "★ More means add 1.", ["Count Sam's cookies: 6.", "Draw 7 cookies for Ron.", "Write 7."],
          "“Ron has 1 more. Draw 1 more than 6.”", "“1 more than 6 is ___.”", "Point: “Sam, Ron.” " + ar("1 more"),
          "Draw 6 cookies first, then 1 more.", "Drawing 6. Response: “Ron has 1 MORE than Sam.”", [CT(7), NL(6, 1)],
          tell="“Draw Sam's 6 first. Then add 1 more.”"),
        P("In this problem we find 1 fewer cookie than Sam.", "★ Fewer means subtract 1.", ["Count Sam's cookies: 6.", "1 fewer: count backwards 1.", "Write 5."],
          "“Mo has 1 fewer. Is it more or less?”", "“1 less than 6 is ___.”", "Hands close together for “fewer”. " + ar("1 less", "fewer"),
          "Cover 1 cookie with a finger. Count the rest.", "Writing 7. Response: “Fewer: the number gets smaller.”", [CT(6), NL(6, 1, back=True)],
          tell="“Fewer means the number gets smaller.”"),
        P("In this problem we add 1 on the number line.", "★ Add 1: 1 jump forwards.", ["Ring 7.", "Jump forwards 1: 8.", "Write 8."],
          "“Start at 7. Jump forwards 1.”", "“7 + 1 = ___.”", "Say: “add, forwards.” " + ar("add", "jump"),
          "Move a finger 1 number.", "Writing 7. Response: “7 is the start. Jump to 8.”", [NL(7, 1), TFR(8)],
          tell="“Ring the start number first.”"),
        P("In this problem we draw 2 more cookies than Sam.", "★★ More means add 2.", ["Count Sam's cookies: 6.", "Draw 6, then 2 more.", "Count: 8. Write 8."],
          "“Jo has 2 more. Add 2.”", "“2 more than 6 is ___.”", "Show 2 fingers for “2 more”. " + ar("more", "add"),
          "Build 6 counters, add 2 yellow counters.", "Drawing 7 (adds 1). Response: “2 more: 7, 8.”", [CT(8), NL(6, 2), TFR(8)],
          tell="“2 more means 2 jumps: 7, 8.”"),
        P("In this problem we find 2 fewer cookies than Sam.", "★★ Fewer means subtract 2.", ["Count Sam's cookies: 6.", "Count backwards 2: 5, 4.", "Write 4."],
          "“Ben has 2 fewer. Count backwards 2.”", "“2 less than 6 is ___.”", "Count backwards on fingers. " + ar("fewer", "subtract"),
          "Cover 2 cookies. Count the rest.", "Writing 8. Response: “Fewer: count backwards.”", [CT(6), NL(6, 2, back=True)],
          tell="“Fewer: count backwards 2.”"),
        P("In this problem we subtract 2 from 10.", "★★ Subtract 2: 2 jumps backwards.", ["Ring 10.", "Jump backwards: 9, 8.", "Write 8."],
          "“Start at 10. Jump backwards 2.”", "“10 subtract 2 is ___.”", "Point backwards for each jump. " + ar("subtract", "jump"),
          "Use a full ten frame. Take 2 away.", "Writing 9 (counts 10 as a jump). Response: “Land ON 9 for jump 1.”", [NL(10, 2, back=True), TFR(10)],
          tell="“Say each number you land on.”"),
        P("In this problem we show 2 sentences on number lines.", "★★★ Different jumps, same number.", ["Ring 8. Jump backwards 1: 7.", "Ring 5. Jump forwards 2: 7.", "Both land on 7. Circle true."],
          "“Where does each one land?”", "“They both land on ___.”", "Partners say one sentence each. " + ar("same", "number line"),
          "Use 2 colors: one color for each sentence.", "Jumping forwards for 8 − 1. Response: “Subtract: jump backwards.”", [NL(8, 1, back=True), NL(5, 2)],
          tell="“Subtract: jump backwards. Add: jump forwards.”", reveals="Sees 2 sentences can land on the same number. Skip if overloaded."),
        P("In this problem we find Tiny's number.", "★★★ Work backwards from the clue.", ["2 less than Tiny's number is 4.", "Start at 4. Jump forwards 2: 6.", f"Check: 6 {M} 2 = 4."],
          "“4 is 2 LESS. So Tiny's number is 2 more.”", "“Tiny's number is ___.”", "Read the cloud aloud twice. " + ar("less", "count forwards"),
          "Try 2 and 6 on the number line.", f"Writing 2. Response: “2 {M} 2 is 0, not 4. Jump forwards from 4.”", [NL(4, 2), CT(6)],
          tell="“Check your number: subtract 2. Do you get 4?”", reveals="Reasons backwards. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we find 2 more cookies than Sam.", "More means add 2.", ["Count Sam's cookies: 5.", "Count forwards 2: 6, 7.", "Write 7."],
          "“Read it with me.”", "“2 more than 5 is ___.”", "Read the question aloud. " + ar("more"),
          "Allow counters.", "Writing 3 or 6. Note it. Response: “More: 2 jumps forwards.”", [CT(7), NL(5, 2)],
          reveals="7. More means add; jumps forwards 2."),
        P("In this problem we subtract 1 carrot.", "Eats means subtract.", ["Ned has 8 carrots.", "Ned eats 1: write 1.", "Write 7."],
          "“Ned eats 1. Do we add or subtract?”", f"“8 {M} 1 = ___.”", "Read aloud. Mime eating 1. " + ar("subtract"),
          "Allow the number line.", "Writing 9. Note it. Response: “Eats: there are fewer.”", [NL(8, 1, back=True), CT(8)],
          reveals=f"8 {M} 1 = 7. Fewer means subtract; records the sentence."),
    ],
})
