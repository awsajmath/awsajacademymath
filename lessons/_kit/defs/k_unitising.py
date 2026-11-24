"""Kindergarten · Unitising.
Sources: WRM Y1 Summer Block 5 (Money) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
Kindergarten support-block lesson. One counter can be worth more than 1: big round counters show their value as dots
(1, 2, 5 or 10), and the total of a set is found by counting in that value. Qatari money only (Tim, 24 Nov): WRM's
1p, 2p, 5p, 10p coins become plain gray dirham coins "1 dh", "5 dh", "10 dh" (there is no 2 dh coin, so the
2-counters stay counters). One kind of coin at a time; no mixed totals or change. Year build yb23 (24 Nov)."""
import svg
from lessons import coins_svg
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, nc, counters, labeled,
                        group, towers, notes, F, INK)


def coins(vals, s=1.0):
    return nc(coins_svg(vals, gap=18, grade="Kindergarten"))


VAL = "The counter has a value of {B}."
TOT = "The total value is {B}."

WARM4 = [
    Wm(wq("Count the apples.", group("apple", 7, s=50, per=4), "{B}"), "7", "Count the apples.", "Counting", "fluency"),
    Wm(wq("Count the dots.", svg.dots(9, per_row=5, r=13, gap=36), "{B}"), "9", "Count the dots.", "Counting", "last term"),
    Wm(wq("What comes next?", None, "17, 18, 19, {B}"), "20", "17, 18, 19, ___", "Count to 50", "last month"),
    Wm(wq("Circle the note worth more.", notes([10, 5], w=120, h=64)), "QR 10", "Which note is worth more: QR 10 or QR 5?", "Money", "last week"),
]

L = dict(
    id="K_Unitising", warm_h=30, check_h=48,
    tools=["dotcards", "coins", "counters", "hundred"],
    grade="Kindergarten",
    title="Unitising",
    ican="I can say the value of a counter or a coin. I can count in its value to find the total.",
    ccss="K.CC.A.1, 2.MD.C.8 (readiness)",
    wrm="WRM Year 1 · Summer Block 5 · Step 1",
    prereq=[
        dict(q=wq("Count the dots.", counters([4], r=60), "{B}"), a="4", slide="Count the dots."),
        dict(q=wq("Count in 2s.", None, "2, 4, 6, {B}"), a="8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=wq("Count in 10s.", None, "10, 20, 30, {B}"), a="40", slide="Count in 10s: 10, 20, 30, ___"),
    ],
    intro=dict(
        vocab=[("value", "how much it is worth"), ("counter", "a round piece we count with"), ("coin", "metal money")],
        svg=counters([1, 2, 5, 10], r=48),
        rule="Count the dots on a counter. That is its value. To find the total, count in the value.",
        stem="The counter has a value of ___.",
    ),
    ido=[
        dict(prompt="What is the value of the counter?", svg=counters([5], r=80), work=fr(VAL), a="5",
             notes="Count the dots: 5. It is 1 counter, but its value is 5."),
        dict(prompt="What is the total value?", svg=counters([1, 1, 1, 1, 1], r=40), work=fr(TOT), a="5",
             notes="Each counter has a value of 1. Count in 1s: 1, 2, 3, 4, 5."),
        dict(prompt="What is the total value? Count in 5s.", svg=counters([5, 5, 5, 5], r=44), work=fr(TOT), a="20",
             notes="4 counters, but each has a value of 5. Count in 5s: 5, 10, 15, 20."),
    ],
    wedo=[
        dict(prompt="Circle the coin with the same value as the counter.", svg=counters([10], r=64),
             work=vis(coins([1, 5, 10])), a="the 10 dh coin",
             notes="The counter has 10 dots: value 10. The 10 dh coin is worth 10 dirhams."),
        dict(prompt="What is the total value? Count in 2s.", svg=counters([2, 2, 2], r=46), work=fr(TOT), a="6",
             notes="Each counter has a value of 2. Count in 2s: 2, 4, 6."),
        dict(prompt="What is the total value? Count in 10s.", svg=counters([10, 10, 10], r=50), work=fr(TOT), a="30",
             notes="Each counter is worth 10. Count in 10s: 10, 20, 30."),
        dict(prompt="Tiny says: “The total value is 4.” Circle True or False.", svg=counters([2, 2, 2, 2], r=42),
             work=TF + fr(TOT), a="False. The total value is 8.",
             notes="Tiny counted the counters. Each has a value of 2. Count in 2s: 2, 4, 6, 8."),
    ],
    youdo=[
        dict(stars=1, prompt="What is the value of the counter?", svg=counters([2], r=70), work=fr(VAL), a="2"),
        dict(stars=1, prompt="What is the value of the counter?", svg=counters([10], r=70), work=fr(VAL), a="10"),
        dict(stars=1, prompt="What is the total value?", svg=counters([1, 1, 1], r=46), work=fr(TOT), a="3"),
        dict(stars=2, prompt="What is the total value? Count in 2s.", svg=counters([2, 2, 2, 2], r=42, per=2), work=fr(TOT), a="8"),
        dict(stars=2, prompt="What is the total value? Count in 5s.", svg=counters([5, 5, 5], r=46), work=fr(TOT), a="15"),
        dict(stars=2, prompt="Circle the coin with the same value as the counter.", svg=counters([5], r=60),
             work=vis(coins([10, 1, 5])), a="the 5 dh coin"),
        dict(stars=3, prompt="What is the total value? Count in 10s.", svg=coins([10, 10, 10, 10]),
             work=fr("{B} dirhams"), a="40 dirhams"),
        dict(stars=3, prompt="Circle the set with a total value of 10.", svg=labeled([counters([5, 5], r=40), counters([2, 2, 2], r=40)], gap=60),
             work=choices(["A", "B"]), a="A (5, 10). B is 6."),
    ],
    exit=[
        dict(wide=True, prompt="What is the total value? Count in 10s.", svg=counters([10, 10, 10], r=50), work=fr(TOT), a="30"),
        dict(wide=True, prompt="Circle the coin with the same value as the counter.", svg=counters([5], r=56),
             work=vis(coins([1, 5, 10])), a="the 5 dh coin"),
    ],
)
L["student_intro"] = "In this lesson we will find the value of a counter. One counter can be worth more than 1. We count in its value."
finish_warm(L, WARM4, "Touch each apple once; count the full row of 5, then on; say the numbers along a number track; read the number on each note.")

# ---------- Guide D (Y1 Sum B5 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 1 · Unitising (dirham coins)"
L["guide_url"] = "https://drive.google.com/file/d/1kEzBC-yw5gM4UWII1hKpwQuv9q060rYX/view"
L["guide"] = guide(
    one="One counter can be worth more than 1: its dots show its value, so we find the total by counting in that value: “The counter has a value of ___.”",
    dnm="count in the value (2s, 5s, 10s), not the counters. Four 5-counters are worth 20, not 4.",
    model="Big dot counters (1, 2, 5, 10) next to dirham coins (1 dh, 5 dh, 10 dh): read the value, then count in it.",
    avoid="Counting every counter as 1. Mixing different coins in one total (later).",
    strands=["counting (fluency)", "counting (last term)", "count to 50 (last month)", "money (last week)"],
    checks=["A counter with 4 dots: 4.", "Count in 2s: 2, 4, 6, 8.", "Count in 10s: 10, 20, 30, 40."],
    gate="if students count every counter as 1, stay with one counter: “How many dots? What is its value?” Match it to a number card.",
    vocab=[("value", "how much it is worth"), ("counter", "a round piece we count with"), ("coin", "metal money")],
    words=["“How many dots? What is the value of this counter?”", "“One counter can be worth more than 1.”",
           "“Count in fives to find the total: 5, 10, 15.”"],
    routine="See the dots, say the value, count in the value.",
    route=["Look at one counter: how many dots?", "Say its value: “The counter has a value of ___.”", "Match it to a coin with the same value.",
           "A set of counters: count in the value (1s, 2s, 5s, 10s).", "Say the total value."],
    ido_watch=["<b>Says 4 for four 5-counters:</b> “What is each counter worth? Count in 5s.”",
               "<b>Counts every dot one by one:</b> fine at first; then “Say 5, then count on in 5s.”"],
    talk="Partner A points to each counter and says its value. Partner B counts in that value. Swap.",
    wedo_watch=["<b>Picks the 1 dh coin for the 10-counter:</b> “Read the coin. Which says 10?”",
                "<b>Agrees with Tiny (4):</b> “Tiny counted the counters. What is each one worth?”"],
    stuck="Give a forced choice: “Is this counter worth 1 or 5?” Then count in that value on a number track.",
    indep="Check every student's first ★ problem within 2 minutes. Keep dot counters and play coins on the tables. Read each question aloud.",
    skip="Protect: read a counter's value, total a set of the same counters. Leave the ★★★ problems and 10s until 2s and 5s are secure.",
    exits=["30: counts in 10s, not the 3 counters.", "5 dh coin: links a counter to a coin of the same value."],
    show="Show four 5-counters. “What is the total value? How do you know?” (5, 10, 15, 20.)",
    stems="“The counter has a value of ___.” “It is the same as a ___ dirham coin.” “The total value is ___.”",
    support="Dot counters, play dirham coins, a hundred square and a number track on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: value, counter, coin.",
                      point="One counter can stand for more than 1. Its value is the number of dots. A coin works the same way: 1 coin, value 5.",
                      ell="Hold up a 5-counter: “1 counter, value 5.” Point to the dots, then to a 5 dh coin. Students echo.",
                      student="“The counter has a value of 5.” Rehearse: choral, partner, on your own.",
                      tier2="Put 5 cubes on the 5-counter, then take them off: 1 counter stands for 5 cubes.")

DC = lambda v: {"k": "dotcards", "n": v, "layout": "dice"} if v <= 6 else {"k": "dotcards", "n": v, "layout": "frame"}
CO = lambda *c: {"k": "coins", "coins": list(c), "grade": "K"}
HS = lambda m, upto=None: {"k": "hundred", "multiples": m}
attach(L, {
    "prereq": [
        N("In this problem we count the dots.", "The number of dots is how many.", ["Touch each dot.", "Count 1, 2, 3, 4.", "Write 4."],
          "Frame: “There are 4 dots.”", "Put a cube on each dot.", "Writing 1 (one counter). Response: “Count the dots.”",
          stuck="Gate: if students count the counter as 1, stay with dots and number cards.", tools=[DC(4)]),
        N("In this problem we count in 2s.", "Counting in 2s helps us count 2-counters.", ["Say 2, 4, 6.", "What comes next?", "Write 8."],
          "Choral count, whisper the odd numbers.", "Use a hundred square with the 2s shaded.", "Writing 7. Response: “Jump 2: 6, 7, 8.”", tools=[HS(2)]),
        N("In this problem we count in 10s.", "Counting in 10s helps us count 10-counters.", ["Say 10, 20, 30.", "What comes next?", "Write 40."],
          "Choral count with a clap on each ten.", "Point down the 10s column of a hundred square.", "Writing 31. Response: “We jump 10.”", tools=[HS(10)]),
    ],
    "ido": [
        N("In this problem 1 counter has 5 dots.", "It is 1 counter, but its value is 5, because it has 5 dots.",
          ["Count the dots: 5.", "Say “The counter has a value of 5.”", "Write 5."], "Frame: “The counter has a value of 5.”",
          "Put 5 cubes on the counter.", "Writing 1. Response: “1 counter. What is it worth?”",
          say="“How many dots? What is the value of this counter?”", student="“The counter has a value of 5.”", tools=[DC(5)]),
        N("In this problem each counter has 1 dot.", "Each counter has a value of 1, so we count in 1s.",
          ["Each counter: value 1.", "Count 1, 2, 3, 4, 5.", "Write 5."], "Frame: “The total value is 5.”",
          "Touch each counter once.", "Skipping a counter. Response: “Touch and count.”", tools=[{"k": "counters", "n": 5}]),
        N("In this problem 4 counters have 5 dots each.", "4 counters, but each is worth 5, so we count in 5s: 20.",
          ["Each counter: value 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."], "Frame: “The total value is 20.”",
          "Put up 1 hand (5 fingers) for each counter.", "Writing 4. Response: “What is each one worth?”",
          say="“One counter can be worth more than 1.”", tools=[HS(5), CO(5, 5, 5, 5)]),
    ],
    "wedo": [
        N("In this problem we match a counter to a coin.", "The counter is worth 10. The 10 dh coin is worth 10 dirhams.",
          ["Count the dots: 10.", "Read each coin.", "Circle the 10 dh coin."], "Frame: “It is the same as a 10 dirham coin.”",
          "Put real play coins beside the counter.", "Circling the 1 dh coin (1 counter). Response: “What is the counter worth?”", tools=[DC(10), CO(1, 5, 10)]),
        N("In this problem each counter is worth 2.", "We count in 2s: 2, 4, 6.", ["Each counter: value 2.", "Count 2, 4, 6.", "Write 6."],
          "Partner A points, partner B counts in 2s.", "Put 2 cubes on each counter.", "Writing 3. Response: “Count in 2s.”", tools=[HS(2)]),
        N("In this problem each counter is worth 10.", "We count in 10s: 10, 20, 30.", ["Each counter: value 10.", "Count 10, 20, 30.", "Write 30."],
          "Choral count in 10s.", "Use ten frames: 1 full frame for each counter.", "Writing 3. Response: “What is each worth?”",
          tools=[{"k": "tenframe", "count": 30, "frames": 3}]),
        N("In this problem we check Tiny's idea.", "Tiny counted the counters. Each is worth 2, so the total is 8.",
          ["Each counter: value 2.", "Count 2, 4, 6, 8.", "Tiny said 4: False.", "Write 8."], "Frame: “False. The total value is 8.”",
          "Put 2 cubes on each counter.", "Circling True. Response: “What is each counter worth?”", tools=[HS(2)]),
    ],
    "youdo": [
        N("In this problem 1 counter has 2 dots.", "Its value is 2.", ["Count the dots: 2.", "Write 2."], "Frame: “The counter has a value of 2.”",
          "Touch each dot.", "Writing 1. Response: “Count the dots.”", tell="“Count the dots, not the counter.”", tools=[DC(2)]),
        N("In this problem 1 counter has 10 dots.", "Its value is 10.", ["Count the top row: 5.", "Count on: 6 to 10.", "Write 10."],
          "Frame: “The counter has a value of 10.”", "Count the dots with a finger.", "Writing 5 (one row). Response: “Count both rows.”",
          tell="“Count both rows of dots.”", tools=[DC(10)]),
        N("In this problem each counter is worth 1.", "Count in 1s: 3.", ["Each counter: value 1.", "Count 1, 2, 3.", "Write 3."],
          "Frame: “The total value is 3.”", "Touch each counter.", "Writing 1. Response: “Count all 3.”", tell="“Touch each one.”", tools=[{"k": "counters", "n": 3}]),
        N("In this problem each counter is worth 2.", "Count in 2s: 2, 4, 6, 8.", ["Each counter: value 2.", "Count 2, 4, 6, 8.", "Write 8."],
          "Frame: “The total value is 8.”", "Put 2 cubes on each counter.", "Writing 4. Response: “Count in 2s.”",
          tell="“Count in 2s, not 1s.”", tools=[HS(2)]),
        N("In this problem each counter is worth 5.", "Count in 5s: 5, 10, 15.", ["Each counter: value 5.", "Count 5, 10, 15.", "Write 15."],
          "Frame: “The total value is 15.”", "Hold up a hand of 5 for each counter.", "Writing 3. Response: “Count in 5s.”",
          tell="“Count in 5s.”", tools=[HS(5)]),
        N("In this problem we match a counter to a coin.", "The counter is worth 5, so it matches the 5 dh coin.",
          ["Count the dots: 5.", "Read the coins.", "Circle the 5 dh coin."], "Frame: “It is the same as a 5 dirham coin.”",
          "Hold the play coins.", "Circling 1 dh. Response: “What is the counter worth?”", tell="“Read the number on each coin.”", tools=[DC(5), CO(10, 1, 5)]),
        N("In this problem 4 coins are worth 10 dirhams each.", "Each coin is worth 10, so count in 10s: 40 dirhams.",
          ["Each coin: 10 dirhams.", "Count 10, 20, 30, 40.", "Write 40."], "Frame: “The total value is 40 dirhams.”",
          "Use play 10 dh coins.", "Writing 4. Response: “What is each coin worth?”", tell="“Count in 10s.”",
          reveals="Unitises with coins. Skip if overloaded.", tools=[CO(10, 10, 10, 10)]),
        N("In this problem we find a total of 10.", "A: 5, 10. B: 2, 4, 6. Only A makes 10.",
          ["Count A in 5s: 5, 10.", "Count B in 2s: 2, 4, 6.", "Circle A."], "Frame: “A has a total value of 10.”",
          "Put cubes on each counter.", "Circling B (more counters). Response: “Count in the value.”", tell="“Count each set in its value.”",
          reveals="Compares totals, not counters. Skip if overloaded.", tools=[HS(5)]),
    ],
    "exit": [
        N("In this problem each counter is worth 10.", "Count in 10s: 30.", ["Count 10, 20, 30.", "Write 30."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3. Note it for tomorrow.", reveals="30: counts in the value."),
        N("In this problem we match a counter to a coin.", "The counter is worth 5: the 5 dh coin.", ["Count the dots.", "Circle the 5 dh coin."],
          "Read the question aloud.", "Read aloud.", "Circling 1 dh. Note it.", reveals="Links a counter to a coin."),
    ],
})
