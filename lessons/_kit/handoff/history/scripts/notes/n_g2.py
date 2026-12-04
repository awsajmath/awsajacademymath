"""G2_The_3_times_table. Words: groups of 3, multiple of 3, divide, count in 3s, array, column, row, total.
Stem: ___ groups of 3 = ___ × 3 = ___."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)


def M(row=None):
    d = {"k": "multchart", "col": 3}
    if row: d["hit"] = [row, 3]
    return d


def EG(groups, total="?", answer=None):
    d = {"k": "equalgroups", "groups": groups, "each": 3}
    if total is not None: d["total"] = total
    if answer is not None: d["answer"] = answer
    return d


NOTES = {
    "prereq": [
        N("We count in 3s from 12.",
          ["Read 12, 15, 18.", "Add 3 to 18.", "Write 21."],
          [{"k": "numberline", "from": 12, "to": 21, "step": 1, "labels": [12, 15, 18],
            "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]], "marks": [{"at": 21, "show": "?"}], "answer": 21}, M()]),
        N("5 × 3 is 5 groups of 3.",
          ["Read 5 × 3 as 5 groups of 3.", "Count in 3s: 3, 6, 9, 12, 15.", "Write 15."],
          [EG(5, answer=15), M(5)]),
        N("We count the groups of 3.",
          ["Point to each group of 3.", "Count the groups: 1, 2, 3, 4.", "Write 4 × 3."],
          [EG(4, total=None), M(4)]),
    ],
    "ido": [
        N("This array is 4 groups of 3. We write 4 facts.",
          ["Point down each column: a group of 3.", "Count in 3s: 3, 6, 9, 12. Write 4 × 3 = 12.", "Read the rows: 3 × 4 = 12.", "Divide: 12 ÷ 3 = 4 and 12 ÷ 4 = 3."],
          [{"k": "array", "rows": 3, "cols": 4, "label": True}, M(4)]),
        N("We use 10 × 3 and 2 × 3 to find 12 × 3.",
          ["Find 10 groups of 3: 10 × 3 = 30.", "Find 2 more groups of 3: 2 × 3 = 6.", "Add: 30 + 6 = 36.", "Write 12 × 3 = 36."],
          [{"k": "array", "rows": 3, "cols": 12, "split": 10}, M(12),
           {"k": "barmodel", "mode": "equal", "groups": 12, "each": 3, "total": "?", "answer": 36}]),
    ],
    "wedo": [
        N("We count in 3s to fill the track.",
          ["Put your finger on 3.", "Add 3 for each box.", "Write the missing multiples of 3.", "Check: the last box is 36."],
          [{"k": "numberline", "from": 0, "to": 36, "step": 3, "labels": [0, 3, 6, 12, 18, 27, 33]}, M()]),
        N("We count the counters in groups of 3.",
          ["Count the groups: 7.", "Each group has 3.", "Count in 3s to 21.", "Say: “7 groups of 3 = 7 × 3 = 21.”"],
          [EG(7, answer=21), M(7)]),
        N("We shade the multiples of 3 on the 1 to 30 square.",
          ["Start at 3. Shade it.", "Add 3. Shade each multiple of 3.", "Stop at 30.", "Look for a pattern."],
          [{"k": "hundred", "end": 100, "window": [1, 30], "label": "1 to 30 square"},
           {"k": "hundred", "end": 100, "window": [1, 30], "multiples": 3, "label": "1 to 30 square: multiples of 3"}]),
        N("We find the missing numbers with groups of 3.",
          ["___ × 3 = 27: count in 3s to 27.", "Count the groups: 9.", "18 ÷ 3: how many groups of 3 in 18? 6.", "3 × ___ = 30: 10 groups of 3."],
          [M(), {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "all"}]),
    ],
    "youdo": [
        N("We write the × fact for 5 groups of 3.",
          ["Count the groups: 5.", "Count the counters in one group: 3.", "Count in 3s to the total: 15.", "Write 5 groups of 3 = 5 × 3 = 15."],
          [EG(5, answer=15), M(5)]),
        N("We count in 3s from 0 to fill the track.",
          ["Read 0, 3, 6.", "Add 3 each time: 9, 12.", "Check: 12 and 3 more is 15.", "Add 3 each time: 18, 21."],
          [{"k": "numberline", "from": 0, "to": 21, "step": 3, "labels": [0, 3, 6, 15]}, M()]),
        N("We find 2 × 3, 6 × 3 and 10 × 3.",
          ["Read 2 × 3 as 2 groups of 3.", "Count in 3s: 6.", "Do the same for 6 × 3 and 10 × 3."],
          [M(), {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": "ends"}]),
        N("This array has 3 rows of 5. We write 4 facts.",
          ["Count the rows: 3. Count the columns: 5.", "Write 3 × 5 = 15 and 5 × 3 = 15.", "Divide: start with the total, 15.", "Write 15 ÷ 3 = 5 and 15 ÷ 5 = 3."],
          [{"k": "array", "rows": 3, "cols": 5, "label": True}, M(5)]),
        N("We find the missing numbers. One fact has a 0.",
          ["___ ÷ 3 = 5: 5 groups of 3 is 15.", "3 × ___ = 24: count in 3s to 24.", "Count the groups: 8.", "___ × 3 = 0: 0 groups of 3 is 0."],
          [M(), {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "ends"}]),
        N("The bar has 6 parts. Each part is 3.",
          ["Count the parts: 6.", "Each part is 3.", "Count in 3s to the total: 18."],
          [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 3, "total": "?", "answer": 18}, M(6)]),
        N("Mo and Eva have packets of stickers. Who has more?",
          ["Find Mo's total: 7 × 3 = 21.", "Find Eva's total: 3 × 9 = 27.", "Compare: 27 is more than 21.", "Circle Eva."],
          [{"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21, "item": "stickers", "label": "Mo: 7 packets of 3"},
           {"k": "equalgroups", "groups": 3, "each": 9, "total": "?", "answer": 27, "item": "stickers", "label": "Eva: 3 packets of 9"},
           {"k": "multchart", "col": 3, "hit": [9, 3]}]),
        N("We use 12 × 3 = 36 to find new facts.",
          ["Start at 36.", "13 × 3 is 1 more group of 3: 39.", "11 × 3 is 1 less group of 3: 33.", "15 × 3 is 3 more groups of 3: 45."],
          [{"k": "array", "rows": 3, "cols": 13, "split": 12}, M(12),
           {"k": "numberline", "from": 30, "to": 48, "step": 3, "labels": [36], "marks": [36]}]),
    ],
    "exit": [
        N("The array has 6 groups of 3. We write 4 facts.",
          ["Count in 3s down the columns: 18.", "Write 6 × 3 = 18 and 3 × 6 = 18.", "Divide: start with the total, 18.", "Write 18 ÷ 3 = 6 and 18 ÷ 6 = 3."],
          [{"k": "array", "rows": 3, "cols": 6, "label": True}, M(6)]),
        N("We use 12 × 3 = 36 to find 14 × 3.",
          ["Start at 36.", "14 × 3 is 2 more groups of 3.", "2 × 3 = 6.", "Add: 36 + 6 = 42."],
          [{"k": "array", "rows": 3, "cols": 14, "split": 12}, M(12)]),
    ],
}
