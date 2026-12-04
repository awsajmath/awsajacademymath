"""G4_Multiples. Words: multiple, times table, skip count, step. Stem: ___ is a multiple of ___ because ___ × ___ = ___.
The multiplication chart is read down the columns."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)


def M(col, row=None):
    d = {"k": "multchart", "col": col}
    if row: d["hit"] = [row, col]
    return d


def NL(a, b, step, labels, **k):
    d = {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels}
    d.update(k)
    return d


NOTES = {
    "prereq": [
        N("We skip count in 5s from 0.",
          ["Read 0, 5, 10.", "Add 5 each time.", "Write 15, 20, 25."],
          [NL(0, 25, 5, [0, 5, 10]), M(5)]),
        N("5 × 6 is 6 lots of 5.",
          ["Read 5 × 6 as 6 lots of 5.", "Skip count in 5s six times.", "Write 30."],
          [M(5, 6), {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}]),
        N("Is 30 in the 5 times table?",
          ["Skip count in 5s from 0.", "Stop at 30.", "Prove it: 5 × 6 = 30. Circle Yes."],
          [M(5, 6), NL(0, 30, 5, "all")]),
    ],
    "ido": [
        N("We write the first 3 multiples of 3.",
          ["Build 1 row of 3: 3 × 1 = 3.", "Build 2 rows of 3: 3 × 2 = 6.", "Build 3 rows of 3: 3 × 3 = 9.", "Say: “6 is a multiple of 3 because 3 × 2 = 6.”"],
          [{"k": "counters", "n": 9, "color": "red", "rows": 3}, M(3)]),
        N("Which numbers are in the 7 times table?",
          ["Read down the 7s column.", "Test each number: 7 × ___ = ?", "Find 35 (7 × 5), 70 (7 × 10) and 84 (7 × 12).", "Circle 35, 70 and 84."],
          [M(7), NL(0, 84, 7, "all")]),
    ],
    "wedo": [
        N("The ten frames show equal rows of 5.",
          ["Count the counters in each row: 5.", "Skip count in 5s: 5, 10, 15, 20.", "Say: “These numbers are all multiples of 5.”"],
          [{"k": "counters", "n": 20, "color": "red", "rows": 5}, M(5)]),
        N("We find the step, then fill the track.",
          ["Find the step: 9 − 0 = 9.", "Add 9 to fill each gap.", "Check: 45 and 81 land in their boxes."],
          [M(9), NL(0, 90, 9, [0, 9, 45, 81])]),
        N("We list the multiples of 2 up to 20.",
          ["Start at 2: 2 × 1 = 2.", "Skip count in 2s.", "Stop at 20."],
          [M(2), {"k": "hundred", "end": 100, "window": [1, 20]}]),
        N("Which numbers are multiples of 3?",
          ["Read down the 3s column.", "Test each number: 3 × ___ = ?", "Circle 6, 18 and 21."],
          [M(3), NL(0, 33, 3, "all")]),
    ],
    "youdo": [
        N("We list the multiples of 4 up to 20.",
          ["Start at 4: 4 × 1 = 4.", "Add 4 each time.", "Stop at 20."],
          [NL(0, 20, 4, [0]), M(4), {"k": "counters", "n": 20, "color": "red", "rows": 4}]),
        N("We skip count in 7s to fill the track.",
          ["Find the step: 14 − 7 = 7.", "Add 7 to fill each gap.", "Check: 42 and 70 land in their boxes."],
          [NL(0, 70, 7, [7, 14, 21, 42, 49, 70]), M(7)]),
        N("We skip count in 8s. The track starts before 8.",
          ["Find the step: 16 − 8 = 8.", "Fill the first box: 8 − 8 = 0.", "Add 8 to fill each gap.", "Check: 40 lands in its box."],
          [NL(0, 80, 8, [8, 16, 40]), M(8)]),
        N("Which numbers are multiples of 5?",
          ["Look at the ones digit of each number.", "5 or 0: it is a multiple of 5.", "Circle 25, 40, 70 and 85."],
          [{"k": "hundred", "end": 100, "multiples": 5}, M(5)]),
        N("Is 47 a multiple of 4?",
          ["Skip count in 4s: 40, 44, 48.", "47 is not in the 4 times table.", "Multiples of 4 are even. 47 is odd.", "Circle No. Write the reason."],
          [NL(40, 48, 1, "all", marks=[40, 44, 48], jumps=[[40, 44, "+4"], [44, 48, "+4"]]), M(4)]),
        N("Which number is not a multiple of 8?",
          ["Read down the 8s column.", "Test each number: 8 × ___ = ?", "6 has no fact. Circle 6."],
          [M(8), NL(0, 64, 8, "all")]),
        N("We find the multiples of 15 between 100 and 160.",
          ["Start from a fact: 15 × 10 = 150.", "Count back in 15s: 135, 120, 105.", "90 is less than 100. Stop.", "Write 105, 120, 135, 150."],
          [NL(90, 165, 15, [90, 150], marks=[100, 160])]),
        N("Rosie and Jack each think of a number. Could it be the same?",
          ["List the multiples of 10: 10, 20, 30 ...", "Test each one: is it a multiple of 3 and 5?", "30 works for Rosie and Jack.", "Circle Yes. Write 30."],
          [{"k": "hundred", "end": 100, "multiples": 10}, M(3), M(5)]),
    ],
    "exit": [
        N("We write the first five multiples of 6.",
          ["Start at 6: 6 × 1 = 6.", "Add 6 each time.", "Write 6, 12, 18, 24, 30."],
          [M(6), NL(0, 30, 6, [0])]),
        N("Is 57 a multiple of 6?",
          ["Skip count in 6s: 48, 54, 60.", "57 is not in the 6 times table.", "Multiples of 6 are even. 57 is odd.", "Circle No. Write the reason."],
          [NL(48, 60, 1, "all", marks=[48, 54, 60], jumps=[[48, 54, "+6"], [54, 60, "+6"]]), M(6)]),
    ],
}
