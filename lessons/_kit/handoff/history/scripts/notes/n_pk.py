"""PK_1_more. Words: 1 more, next, now, count on, five frame, track. Stem: 1 more than ___ is ___."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)

TF = lambda n: {"k": "tenframe", "count": n}
TR = lambda m, **k: dict({"k": "numbertrack", "from": 1, "to": 5, "marker": m}, **k)

NOTES = {
    "prereq": [
        N("We count the strawberries. How many?",
          ["Touch each strawberry once.", "Say one number for each strawberry.", "Say the last number: 4."],
          [{"k": "counters", "n": 4, "color": "red"}, TF(4)]),
        N("We say 1, 2, 3. Which number is next?",
          ["Point to 1, 2, 3 on the track.", "Step one place.", "Say the next number: 4."],
          [{"k": "numbertrack", "from": 1, "to": 4, "hide": [4], "marker": 3}, {"k": "counters", "n": 3, "color": "red"}]),
    ],
    "ido": [
        N("There are 3 strawberries. We put 1 more.",
          ["Count the strawberries: 1, 2, 3.", "Put 1 more in the next box.", "Count on: 3 ... 4.", "Say: “1 more than 3 is 4.”"],
          [TF(3), TR(3)]),
        N("There is 1 counter. We put 1 more.",
          ["Count the counter: 1.", "Put 1 more in the next box.", "Step from 1 to 2 on the track.", "Say: “1 more than 1 is 2.”"],
          [TF(1), TR(1)]),
    ],
    "wedo": [
        N("There are 2 apples. We put 1 more.",
          ["Count the apples: 1, 2.", "Put 1 more counter in the next box.", "Count on: 2 ... 3.", "Say: “1 more than 2 is 3.”"],
          [TF(2), TR(2)]),
        N("There are 4 balls. We put 1 more.",
          ["Count the balls: 4.", "Point to the gap: 1 box.", "Put 1 more: 4 ... 5. It is full.", "Say: “1 more than 4 is 5.”"],
          [TF(4), TR(4)]),
        N("Each tower is 1 more. One tower is missing.",
          ["Point to each tower: 1, 2, gap, 4, 5.", "Find the tower before the gap: 2.", "Say: “1 more than 2 is 3.”", "Build the tower of 3."],
          [{"k": "numbertrack", "from": 1, "to": 5, "hide": [3]}, TF(2)]),
        N("The caterpillar eats 1 more each day. How many on day 4?",
          ["Count each day: 1, 2, 3.", "Day 4 is 1 more than 3.", "Count on: 3 ... 4.", "Say: “1 more than 3 is 4.”"],
          [TF(3), {"k": "numbertrack", "from": 1, "to": 5, "hide": [4], "marker": 3}]),
    ],
    "youdo": [
        N("There are 3 dates on the dish. We draw 1 more.",
          ["Count the dates: 3.", "Draw 1 more date.", "Count on: 3 ... 4."],
          [TF(3), TR(3)]),
        N("There are 2 balls and 1 more. How many now?",
          ["Count the balls: 2.", "1 more: count on, 2 ... 3.", "Find 3 on the track.", "Circle 3."],
          [TR(2), TF(2)]),
        N("There are 3 ducks. Which group has 1 more?",
          ["Count the ducks at the top: 3.", "Say: “1 more than 3 is 4.”", "Count each group.", "Circle the group of 4."],
          [TF(3), TR(3)]),
        N("There are 4 flowers. We draw 1 more.",
          ["Count the flowers: 4.", "Draw 1 more flower.", "Count on: 4 ... 5."],
          [TF(4), TR(4)]),
    ],
    "exit": [
        N("There are 3 counters. Put 1 more.",
          ["Count the counters: 3.", "Put 1 more counter in the next box.", "Say: “1 more than 3 is 4.”", "Point to 4 on the track."],
          [TF(3), TR(3)]),
    ],
}
