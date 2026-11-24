"""Kindergarten · Subtraction - take away cross out (How many left ).
Sources: WRM Y1 Autumn Block 2 Step 14 teaching slides, worksheet, TA pre-teach, true or false, answers and its
Guide D teaching guide (Curriculum Hub). Take away: start with all of them, cross out the ones that go, count the ones
left, and tell a First, Then, Now story. No − sign yet (that is Step 15). Pictures are redrawn: First / Then / Now bands
and rows of things with the ones taken away crossed out. Big and uncluttered for SPED/ELL Kindergarten."""
from lessons import BOX, SBOX
from defs.k_number_bonds_to_10 import wshapes, wlines
from defs._k_w09 import trk
from defs._k_w10 import draw_box
from defs._k_w13 import think
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._wk14k import things, many, story, ftn, fr, TF, choices, vis, big, ar, RED, YEL, GRN, BLU

CT = lambda n: {"k": "counters", "n": n, "color": "red"}
TFR = lambda n: {"k": "tenframe", "count": n}
TRK = lambda a, b: {"k": "numbertrack", "from": a, "to": b, "marker": a}
STEM = "First there were ___. Then ___ were taken away. Now there are ___."


def left(noun=""):
    return fr(f'Now there are {BOX} {noun}.'.replace(" .", "."))


L = dict(
    id="K_Subtraction_take_away_cross_out", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "numbertrack", "fingers"],
    grade="Kindergarten",
    title="Subtraction - take away cross out (How many left )",
    ican="I can take away by crossing out and count how many are left.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 14",
    student_intro="In this lesson we will take away. We will cross out and count how many are left.",
    warm4=[
        dict(q=f'<b>1 more</b> than 6 is<p class="big">{SBOX}</p>', a="7", slide="1 more than 6 is ___",
             strand="1 more", when="fluency", calc=False),
        dict(q=f'Circle the <b>longer</b> line.<div class="vis">{wlines(130, 210)}</div>', a="the bottom line",
             slide="Circle the longer line.", strand="Length", when="last term", calc=False),
        dict(q=f'Circle the <b>smallest</b> number.{choices([14, 9, 16])}', a="9", slide="Circle the smallest number: 14, 9 or 16.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count forwards.<div class="vis">{trk([67, 68, 69, None], cell=62, h=58, fs=27)}</div>', a="70",
             slide="Count forwards: 67, 68, 69, ___", strand="Count to 100", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Count the birds.<div class="vis">{things(many("bird", 6, BLU), s=40, per=6)}</div><p class="big">{SBOX}</p>', a="6",
             slide="Count the birds. How many?"),
        dict(q=f'Count backwards.<div class="vis">{trk([5, 4, None], cell=56, h=54, fs=26)}</div>', a="3",
             slide="Count backwards: 5, 4, ___"),
        dict(q=f'<b>1 less</b> than 8 is<p class="big">{SBOX}</p>', a="7", slide="1 less than 8 is ___"),
    ],
    intro=dict(
        vocab=[("take away", "some go away"), ("cross out", "draw a line through it"), ("left", "how many are still here")],
        svg=story("bird", 5, 3, BLU, s=58),
        rule="Start with all of them. Cross out the ones taken away. Count the ones left.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="5 birds are on a tree. 3 fly away. How many are left?", svg=story("bird", 5, 3, BLU, s=48),
             work=fr(f"{BOX} left"), a="2 birds. First 5, then 3 flew away, now 2."),
        dict(prompt="There are 7 apples. 5 are eaten. How many are left?", svg=things(many("apple", 7, RED), gone=5, s=56),
             work=fr(f"{BOX} left"), a="2 apples. First 7, then 5 were eaten, now 2."),
    ],
    wedo=[
        dict(prompt="6 children are on the bus. 3 get off. How many are left?", svg=things(many("child", 6), gone=3, s=56),
             work=fr(f"{BOX} left"), a="3 children"),
        dict(prompt="There are 9 balls. 4 are taken away. How many are left?", svg=things(many("ball", 9, YEL), gone=4, s=50),
             work=fr(f"{BOX} left"), a="5 balls"),
        dict(prompt="Draw the story. First 8 birds. Then 5 fly away.", svg=draw_box(420, 150),
             work=fr(f"{BOX} left"), a="8 birds drawn, 5 crossed out, 3 left"),
        dict(prompt="Tiny had 6 or 7 cookies. Now Tiny has 2. How many could Tiny eat?",
             svg=things(many("cookie", 2), s=60), work=fr(f"Tiny ate {BOX}"), a="4 (6 at first) or 5 (7 at first)"),
    ],
    youdo=[
        dict(stars=1, prompt="6 children are in the pool. 1 gets out. How many are left?", svg=things(many("child", 6), gone=1, s=56),
             work=fr(f"{BOX} left"), a="5 children"),
        dict(stars=1, prompt="There are 7 cookies. Cross out 6.", svg=things(many("cookie", 7), s=56, write=True),
             work=fr(f"{BOX} left"), a="6 crossed out, 1 cookie left"),
        dict(stars=1, prompt="There are 8 balls. Cross out 2.", svg=things(many("ball", 8, BLU), s=56, write=True),
             work=fr(f"{BOX} left"), a="2 crossed out, 6 balls left"),
        dict(stars=2, prompt="There are 9 sheep. 5 run away. How many are left?", svg=things(many("sheep", 9), gone=5, s=50),
             work=fr(f"{BOX} left"), a="4 sheep"),
        dict(stars=2, prompt="Complete the story.", svg=things(many("pear", 7), gone=2, s=50),
             work=fr(f"First {BOX}") + fr(f"Then {BOX}"), a="First 7, then 2 were taken away (5 left)"),
        dict(stars=2, prompt="There are 10 frogs. 3 jump away. How many are left?", svg=things(many("frog", 10), gone=3, s=50),
             work=fr(f"{BOX} left"), a="7 frogs"),
        dict(stars=3, prompt="Draw 10 stickers. Cross out 4.", svg=draw_box(420, 150),
             work=fr(f"{BOX} left"), a="10 stickers drawn, 4 crossed out, 6 left"),
        dict(stars=3, prompt="Jo had 8 cars. 4 are taken away. Jo says: “Now I have 8.” True or false?",
             svg=things(many("car", 8, RED), gone=4, s=50, per=8), work=TF, a="False. 4 cars are left."),
    ],
    exit=[
        dict(wide=True, prompt="Cross out 4 cookies.", svg=things(many("cookie", 6), s=36, per=6, gap=30),
             work=fr(f"{BOX} left"), a="4 crossed out, 2 left"),
        dict(wide=True, prompt="First 7. Then 3 are taken away.", work=fr(f"{BOX} left"), a="4"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 14 · Subtraction - take away cross out (How many left?)"
L["guide_url"] = "https://drive.google.com/file/d/1FiQqlRoAo6kfHYnUdMqmqdegJGf7EySb/view"
STRANDS = ["1 more", "length", "compare", "count to 100"]
L["guide"] = guide(
    one="Take away: start with all of them, cross out the ones that go, count the ones left. “First there were ___. Then ___ were taken away. Now there are ___.”",
    dnm="count only the ones that are NOT crossed out. The answer is how many are left, not how many went.",
    model="Real objects taken away, then a picture with the ones taken away crossed out. First, Then, Now bands.",
    avoid="The − sign and number sentences: that is the next step. Here we say the story.",
    strands=STRANDS,
    checks=["Count 6 birds.", "Count backwards: 5, 4, 3.", "1 less than 8 is 7."],
    gate="if counting a group is shaky, count real objects one by one first (TA pre-teach).",
    vocab=[("take away", "some go away"), ("cross out", "draw a line through it"), ("left", "how many are still here")],
    words=["“How many were there first?”", "“How many were taken away? Cross them out.”", "“How many are left? Count the ones not crossed out.”"],
    routine="Act it out with real objects, then cross out on the picture, then say the story. Choral, partner, alone.",
    route=["Act out: 5 children stand, 3 sit down.", "Show the birds: First, Then, Now.", "Cross out one at a time.",
           "Count the ones left.", "Say the whole story with the stem."],
    ido_watch=["<b>Gives the whole (says 7):</b> cover the crossed ones with a hand: “How many now?”"],
    talk="A tells the First part. B tells the Then part. Both say the Now part. Swap.",
    wedo_watch=["<b>Counts the crossed out ones:</b> “Crossed out means gone. Count the others.”"],
    stuck="Give real counters. Move the ones taken away off the table. Count what is still there.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables.",
    skip="Protect: cross out and count what is left. Leave drawing a story and the ★★★ problems for later.",
    exits=["6 cookies, cross out 4: 2 left. Shows: crosses out and counts what is left.", "First 7, then 3 taken away: 4. Shows: uses the story stem."],
    show="“First there were 9 grapes. Then 4 were eaten. How many are left? Show me with crosses.” (5.)",
    stems=f"“First there were ___. Then ___ were taken away. Now there are ___.”",
    support="Counters, small toys to take away, and a pencil to cross out.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students point to the number track and run a finger along each line.")
L["learn_guide"] = learn_note(["take away", "cross out", "left"], "Start with all of them, cross out the ones taken away, count the ones left.",
                              say="“First there were 5 birds. Then 3 flew away. Now there are 2.”", student=f"“{STEM}”",
                              tier2="Act it out first: 5 students stand, 3 sit down. Count who is still standing.",
                              watch="Counting the crossed out birds. Response: “Crossed out means gone. Count the others.”", ar=["left"])

finish5(L, {
    "prereq": [
        P("In this problem we count the birds.", "Count each one once.", ["Touch each bird.", "Say one number for each.", "Write 6."],
          "“Touch and count.”", "“There are ___ birds.”", "Count aloud together. " + ar("how many"),
          "Put a counter on each bird.", "Counting a bird twice. Response: “Touch each one once.”", [CT(6)]),
        P("In this problem we count backwards from 5.", "Backwards: 1 less each time.", ["Say 5, 4.", "Say the next number: 3.", "Write 3."],
          "“5, 4, ...?”", "“After 4 comes ___ when we count backwards.”", "Point down as you count backwards. " + ar("count backwards"),
          "Count down on fingers: 5, 4, 3.", "Writing 5. Response: “Backwards: the numbers get smaller.”", [TRK(5, 0)]),
        P("In this problem we find 1 less than 8.", "1 less is the number before.", ["Show 8 fingers.", "Put 1 finger down.", "Write 7."],
          "“8 fingers. 1 goes down. How many now?”", "“1 less than 8 is ___.”", "Gesture: 1 finger down for “1 less”. " + ar("how many"),
          "Use 8 counters, take 1 away.", "Writing 9. Response: “Less means fewer. Take 1 away.”", [CT(8), TRK(8, 0)]),
    ],
    "ido": [
        P("In this problem we see birds fly away.", "First, Then, Now tells a take away story.",
          ["First: count 5 birds.", "Then: 3 fly away. Cross them out.", "Now: count the birds left: 2."],
          "“First there were 5 birds. Then 3 flew away. Now there are 2.”", f"“{STEM}”",
          "Act it out: hands fly away. " + ar("take away", "now"), "Use 5 counters. Move 3 off the table.",
          "Saying 3 (the ones that went). Response: “3 flew away. How many are left?”", [CT(5), TFR(5)]),
        P("In this problem we find the apples that are left.", "Count only the ones not crossed out.",
          ["Count all the apples: 7.", "5 are crossed out: eaten.", "Count the others: 2."],
          "“The crossed out apples are eaten. They are gone.”", "“Now there are ___ apples.”",
          "Mime eating an apple. " + ar("left"), "Cover the crossed out apples with a hand.",
          "Saying 7. Response: “Cover the crossed ones. How many now?”", [CT(7), TFR(7)]),
    ],
    "wedo": [
        P("In this problem we find the children left on the bus.", "Take away: cross out, count the rest.",
          ["First: 6 children.", "Then: 3 get off. They are crossed out.", "Now: count the others: 3."],
          "“How many get off? How many are left?”", f"“First there were 6. Then 3 got off. Now there are ___.”",
          "Act it out: 6 students, 3 step away. " + ar("take away"), "Use 6 counters on a bus mat.",
          "Saying 6. Response: “6 was first. Who is still on the bus?”", [CT(6), TFR(6)]),
        P("In this problem we find the balls that are left.", "Count only the balls not crossed out.",
          ["Count all the balls: 9.", "4 are crossed out.", "Count the others: 5."],
          "“Touch only the balls with no cross.”", "“Now there are ___ balls.”",
          "Partners touch and count together. " + ar("left"), "Put a counter on each ball that is left.",
          "Saying 4. Response: “4 went away. Count the ones left.”", [CT(9), TFR(9)]),
        P("In this problem we draw a take away story.", "A drawing shows the story.",
          ["Draw 8 circles for birds.", "Cross out 5.", "Count the ones left: 3."],
          "“Draw simple circles. Then cross out the ones that fly away.”", "“Now there are ___ birds.”",
          "Say the story first, then draw. " + ar("take away"), "Draw circles, not birds. Use counters first.",
          "Crossing out 3. Response: “How many fly away? Cross out 5.”", [CT(8), TFR(8)]),
        P("In this problem we think about Tiny's cookies.", "There can be more than 1 answer.",
          ["Try 6 cookies. 6 take away 4 is 2.", "Try 7 cookies. 7 take away 5 is 2.", "Both work."],
          "“Tiny had 6 or 7 at first. How many did Tiny eat?”", "“If Tiny had ___, Tiny ate ___.”",
          "Hold up 6 fingers, then 7. " + ar("now", "left"), "Use 6 counters, then 7 counters. Take away until 2 are left.",
          "Saying 2. Response: “2 are left. How many were eaten?”", [CT(6), CT(7)]),
    ],
    "youdo": [
        P("In this problem we find the children left in the pool.", "★ Count the ones not crossed out.",
          ["First: 6 children.", "1 is crossed out.", "Count the others: 5."],
          "“Who is still in the pool?”", "“Now there are ___.”", "Mime getting out of a pool. " + ar("left"),
          "Use 6 counters. Take 1 away.", "Saying 6. Response: “1 got out. Count the others.”", [CT(6)],
          tell="“Do not count the crossed out child.”"),
        P("In this problem we cross out 6 cookies.", "★ Cross out one at a time.",
          ["Cross out 1 cookie. Say “1”.", "Keep going to 6.", "Count the cookie left: 1."],
          "“Cross out 6. Say each number.”", "“Now there is ___ cookie.”", "Show how to cross out: a big X. " + ar("take away"),
          "Use 7 counters. Push 6 away.", "Crossing out 7. Response: “Count as you cross: stop at 6.”", [CT(7), TFR(7)],
          tell="“Count as you cross out. Stop at 6.”"),
        P("In this problem we cross out 2 balls.", "★ Cross out, then count what is left.",
          ["Cross out 2 balls.", "Count the others: 6.", "Write 6."],
          "“Cross out 2. How many are left?”", "“Now there are ___.”", "Say “cross out” and draw an X in the air. " + ar("left"),
          "Use 8 counters. Push 2 away.", "Writing 2. Response: “2 are gone. Count the others.”", [CT(8), TFR(8)],
          tell="“Count only the balls with no X.”"),
        P("In this problem we find the sheep left.", "★★ Count the ones not crossed out.",
          ["Count all the sheep: 9.", "5 run away: crossed out.", "Count the others: 4."],
          "“How many sheep are still here?”", "“Now there are ___ sheep.”", "Mime running away. " + ar("left"),
          "Use 9 counters. Push 5 away.", "Writing 5. Response: “5 ran away. Count the others.”", [CT(9), TFR(9)],
          tell="“Touch each sheep with no X.”"),
        P("In this problem we complete the story.", "★★ First is all of them. Then is the ones crossed out.",
          ["Count all the pears: 7.", "Count the crossed out pears: 2.", "Write 7, then 2."],
          "“How many were there first? How many were taken away?”", f"“First there were ___. Then ___ were taken away.”",
          "Point to all, then to the crosses. " + ar("take away"), "Put a counter on each pear first.",
          "Writing 5 for First. Response: “First means all of them.”", [CT(7), TFR(7)],
          tell="“First is all the pears. Count the crossed ones too.”"),
        P("In this problem we find the frogs left.", "★★ Count the ones not crossed out.",
          ["Count all: 10.", "3 jump away: crossed out.", "Count the others: 7."],
          "“How many frogs are still here?”", "“Now there are ___ frogs.”", "Mime a frog jump. " + ar("left"),
          "Use a full ten frame. Take 3 away.", "Writing 3. Response: “3 jumped away. Count the others.”", [TFR(10), CT(10)],
          tell="“Touch each frog with no X.”"),
        P("In this problem we draw and cross out.", "★★★ Draw 10, cross out 4, count 6.",
          ["Draw 10 circles.", "Cross out 4.", "Count the ones left: 6."],
          "“Draw 10 first. Count them.”", "“Now there are ___.”", "Say “stickers” with a real sticker. " + ar("take away"),
          "Draw in 2 rows of 5.", "Drawing too many. Response: “Count as you draw. Stop at 10.”", [TFR(10), CT(10)],
          tell="“Draw in a line so you can count them.”", reveals="Draws a take away from words. Skip if overloaded."),
        P("In this problem we check what Jo says.", "★★★ The answer is the ones left, not the start.",
          ["Count all the cars: 8.", "4 are crossed out.", "Count the others: 4. Circle false."],
          "“Is 8 the cars left, or the cars first?”", "“Jo is wrong. Now there are ___.”",
          "Thumbs up for true, down for false. " + ar("left"), "Cover the crossed out cars.",
          "Circling true. Response: “8 was first. How many are left now?”", [CT(8), TFR(8)],
          tell="“Look at the crosses before you choose.”", reveals="Knows the answer is what is left. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we cross out 4 cookies.", "Cross out and count what is left.", ["Cross out 4.", "Count the others: 2.", "Write 2."],
          "“Cross out 4. How many are left?”", "“Now there are ___.”", "Read the question aloud. " + ar("left"),
          "Allow counters.", "Writing 4. Note it. Response: “4 are gone. Count the others.”", [CT(6)],
          reveals="2. Crosses out and counts what is left."),
        P("In this problem we finish a take away story.", "Uses the First, Then, Now story.", ["First: 7.", "Then: 3 taken away.", "Now: 4."],
          "“First 7. Then 3 were taken away.”", "“Now there are ___.”", "Read the story aloud twice. " + ar("take away", "now"),
          "Allow counters or fingers.", "Writing 10 (adds). Note it. Response: “Taken away means fewer.”", [CT(7), TFR(7)],
          reveals="4. Uses the story stem."),
    ],
})
