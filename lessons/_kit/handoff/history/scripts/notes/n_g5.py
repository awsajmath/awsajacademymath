"""G5_Solve_multi_step_problems. Words: step, altogether (add), left / spare (take away), work out first, check the question.
Stem: First I can work out ___. Then I can use that to find ___."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)


def EQ(groups, each, unit, answer, label=None):
    d = {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": "?", "unit": unit, "answer": answer}
    if not unit: del d["unit"]
    if label: d["label"] = label
    return d


def PW(whole, parts, unit, answer, label=None):
    d = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": unit, "answer": answer}
    if label: d["label"] = label
    return d


def GR(total, each, unit, answer, label=None):
    d = {"k": "barmodel", "mode": "group", "total": total, "each": each, "groups": "?", "unit": unit, "answer": answer}
    if label: d["label"] = label
    return d


NOTES = {
    "prereq": [
        N("We multiply 55 by 6.",
          ["Split 55 into 50 and 5.", "Work out 50 × 6 = 300 and 5 × 6 = 30.", "Add the parts: 300 + 30 = 330."],
          [EQ(6, 55, "", 330), {"k": "grid", "cols": 6, "rows": 5}]),
        N("We choose the operation for boxes of eggs.",
          ["Read it: 4 boxes, 6 eggs in each.", "4 groups of 6: choose ×.", "Work out 4 × 6 = 24."],
          [{"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24, "item": "eggs"}, EQ(4, 6, "eggs", 24)]),
        N("We change metres to centimeters.",
          ["Say: 1 m = 100 cm.", "4 m is 4 lots of 100 cm.", "Write 400 cm."],
          [EQ(4, 100, "cm", 400), {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": [0, 100]}]),
    ],
    "ido": [
        N("A shop orders apples and oranges in boxes. How many boxes altogether?",
          ["Read it twice. Underline the facts and the question.", "Step 1: boxes of apples: 300 ÷ 25 = 12.", "Step 2: boxes of oranges: 600 ÷ 24 = 25.", "Step 3: altogether: 12 + 25 = 37 boxes."],
          [GR(300, 25, "kg", 12, "Step 1: apples"), GR(600, 24, "kg", 25, "Step 2: oranges"), PW("?", [12, 25], "boxes", 37, "Step 3: altogether")]),
        N("A school books coaches and minibuses. How many seats are spare?",
          ["Step 1: coach seats: 55 × 6 = 330.", "Step 2: minibus seats: 17 × 8 = 136.", "Step 3: all seats: 330 + 136 = 466.", "Step 4: spare seats: 466 − 431 = 35.", "Check the question: spare seats. 35."],
          [EQ(6, 55, "seats", 330, "Step 1: coach seats"), EQ(8, 17, "seats", 136, "Step 2: minibus seats"), PW(466, [431, "?"], "seats", 35, "Step 4: spare seats")]),
    ],
    "wedo": [
        N("Tiles make a strip 4 m long. How many tiles?",
          ["Step 1: length of 1 tile: 40 ÷ 5 = 8 cm.", "Step 2: make the units match: 4 m = 400 cm.", "Step 3: tiles: 400 ÷ 8 = 50.", "Check the question: how many tiles? 50."],
          [{"k": "grid", "cols": 8, "rows": 5, "label": "1 tile: 5 cm wide, 40 cm²"}, GR(400, 8, "cm", 50, "Step 3: tiles in 400 cm")]),
        N("Ron and Mo save every week. How much altogether in 13 weeks?",
          ["Step 1: altogether each week: 3 + 4 = $7.", "Step 2: 13 weeks: 7 × 13 = $91.", "Check the question: how much altogether? $91."],
          [PW("?", [3, 4], "$", 7, "Step 1: each week"), EQ(13, 7, "$", 91, "Step 2: 13 weeks")]),
        N("Friends eat some bags of sweets. How many sweets are left?",
          ["Circle the unit: 9 bags, not 9 sweets.", "Step 1: bags left: 16 − 9 = 7.", "Step 2: sweets left: 7 × 12 = 84.", "Check the question: how many sweets? 84."],
          [PW(16, [9, "?"], "bags", 7, "Step 1: bags left"), EQ(7, 12, "sweets", 84, "Step 2: sweets left")]),
        N("Jack buys pens and pencils. Is $20 enough?",
          ["Step 1: pens: 7 × 3 = $21.", "Step 2: pencils: 6 × 1 = $6.", "Step 3: altogether: 21 + 6 = $27.", "Step 4: compare: $27 is more than $20. Circle No."],
          [EQ(7, 3, "$", 21, "Step 1: pens"), PW("?", [21, 6], "$", 27, "Step 3: altogether"),
           {"k": "barmodel", "mode": "compare", "bars": [{"label": "Cost", "value": 27}, {"label": "Jack has", "value": 20}], "diff": "?", "unit": "$", "answer": 7, "label": "Step 4: compare"}]),
    ],
    "youdo": [
        N("Ms Lee buys pencils and gives some out. How many are left?",
          ["Read it twice.", "Step 1: pencils in 5 packs: 5 × 8 = 40.", "Step 2: pencils left: 40 − 26 = 14.", "Check the question: how many left? 14 pencils."],
          [EQ(5, 8, "pencils", 40, "Step 1: 5 packs"), PW(40, [26, "?"], "pencils", 14, "Step 2: left")]),
        N("A cinema has rows of seats. How many seats are empty?",
          ["Step 1: all seats: 9 × 12 = 108.", "Step 2: empty seats: 108 − 85 = 23.", "Check the question: empty seats. 23."],
          [{"k": "array", "rows": 9, "cols": 12, "label": True}, PW(108, [85, "?"], "seats", 23, "Step 2: empty seats")]),
        N("Sam buys apples and bananas. How much does Sam pay?",
          ["Step 1: apples: 6 × 2 = $12.", "Step 2: bananas: 5 × 1 = $5.", "Step 3: altogether: 12 + 5 = $17."],
          [EQ(6, 2, "$", 12, "Step 1: apples"), PW("?", [12, 5], "$", 17, "Step 3: altogether")]),
        N("Nijah and 8 friends share marbles equally. How many each?",
          ["Step 1: all marbles: 3 × 123 = 369.", "Step 2: count the people: Nijah + 8 = 9.", "Step 3: share: 369 ÷ 9 = 41 each."],
          [EQ(3, 123, "marbles", 369, "Step 1: 3 bags"),
           {"k": "barmodel", "mode": "share", "total": 369, "groups": 9, "each": "?", "unit": "marbles", "answer": 41, "label": "Step 3: share by 9"}]),
        N("A car goes 13 miles in 15 minutes. How far in 3 hours?",
          ["Step 1: 4 × 15 minutes = 1 hour.", "Step 2: miles in 1 hour: 13 × 4 = 52.", "Step 3: miles in 3 hours: 52 × 3 = 156."],
          [{"k": "clock", "time": "12:00", "to": "12:15", "label": "15 minutes"}, EQ(4, 13, "miles", 52, "Step 2: 1 hour"), EQ(3, 52, "miles", 156, "Step 3: 3 hours")]),
        N("Ron and Mo save for a games console. How many weeks?",
          ["Step 1: altogether each week: 3 + 4 = $7.", "Step 2: weeks: 343 ÷ 7 = 49.", "Check the question: how many weeks? 49."],
          [PW("?", [3, 4], "$", 7, "Step 1: each week"), GR(343, 7, "$", 49, "Step 2: weeks"), {"k": "multchart", "col": 7}]),
        N("Two sticker books. How many more stickers does Book B hold?",
          ["Step 1: Book A, 1 page: 5 × 12 = 60.", "Step 2: Book A, 6 pages: 60 × 6 = 360.", "Step 3: Book B, 1 page: 9 × 16 = 144.", "Step 4: Book B, 8 pages: 144 × 8 = 1,152.", "Step 5: how many more: 1,152 − 360 = 792."],
          [{"k": "array", "rows": 12, "cols": 5, "label": True}, {"k": "array", "rows": 16, "cols": 9, "label": True},
           {"k": "barmodel", "mode": "compare", "bars": [{"label": "Book B", "value": 1152}, {"label": "Book A", "value": 360}], "diff": "?", "unit": "stickers", "answer": 792}]),
        N("Water comes in packs of 6 or 9. Which packs are cheaper?",
          ["Step 1: packs of 6: 268 ÷ 6 = 44 r 4, so 45 packs.", "Step 2: cost: 45 × $4 = $180.", "Step 3: packs of 9: 268 ÷ 9 = 29 r 7, so 30 packs.", "Step 4: cost: 30 × $5 = $150.", "Step 5: compare: $180 − $150 = $30. Packs of 9 are cheaper."],
          [GR(268, 6, "bottles", "44 r 4", "Step 1: packs of 6"), GR(268, 9, "bottles", "29 r 7", "Step 3: packs of 9"),
           {"k": "barmodel", "mode": "compare", "bars": [{"label": "Packs of 6", "value": 180}, {"label": "Packs of 9", "value": 150}], "diff": "?", "unit": "$", "answer": 30, "label": "Step 5: compare"}]),
    ],
    "exit": [
        N("There are 16 bags of sweets. They eat 9 sweets. How many are left?",
          ["Circle the unit: 9 sweets.", "Step 1: all sweets: 12 × 16 = 192.", "Step 2: sweets left: 192 − 9 = 183."],
          [EQ(16, 12, "sweets", 192, "Step 1: 16 bags"), PW(192, [9, "?"], "sweets", 183, "Step 2: left")]),
        N("Textbooks go in boxes of 24. How many full boxes?",
          ["Step 1: books left: 561 − 45 = 516.", "Step 2: boxes: 516 ÷ 24 = 21 r 12.", "Check the question: full boxes. 21."],
          [PW(561, [45, "?"], "books", 516, "Step 1: books left"), GR(516, 24, "books", "21 r 12", "Step 2: boxes of 24")]),
    ],
}
