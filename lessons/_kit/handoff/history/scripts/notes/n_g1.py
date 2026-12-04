"""G1_Count_on_to_120. Words: count on, one hundred ___, 120 chart, after, tens, ones, bundle.
Stem: I start at ___. I count on: ___, ___, ___."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)


def T(a, b, hide, marker=None):
    d = {"k": "numbertrack", "from": a, "to": b, "hide": hide}
    if marker is not None: d["marker"] = marker
    return d


def C(w0, w1, hide=None, end=120, **k):
    d = {"k": "hundred", "end": end, "window": [w0, w1]}
    if hide: d["hide"] = hide
    d.update(k)
    return d


NOTES = {
    "prereq": [
        N("We count on from 97 to 100.",
          ["Touch 97, 98, 99.", "Say the number after 99.", "Write 100."],
          [T(97, 100, [100], 97), C(91, 100, [100], end=100)]),
        N("We find the number after 59.",
          ["Find 59.", "Count on 1: a new ten.", "Say: “After 59 comes 60.”"],
          [T(57, 60, [60], 57), C(51, 60, [60], end=100)]),
        N("We count 10 tens.",
          ["Point to each bundle.", "Count the tens: 10, 20, 30 ... 100.", "Write 100."],
          [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10}]),
    ],
    "ido": [
        N("We count on from 97, past 100.",
          ["Start at 97. Touch 98, 99.", "Say: “After 99 comes 100.”", "Count on: one hundred one, one hundred two.", "Write 100, 101, 102."],
          [T(97, 102, [100, 101, 102], 97), C(91, 120, [100, 101, 102])]),
        N("We count on from 107, past 110.",
          ["Start at 107. Touch 108, 109.", "Say: “After 109 comes 110.”", "Count on: 111, 112.", "Write 110, 111, 112."],
          [T(107, 112, [110, 111, 112], 107), C(101, 120, [110, 111, 112])]),
        N("We count the straws: tens, then ones.",
          ["Count the bundles in tens: 10, 20 ... 110.", "Count on the ones: 111, 112, 113, 114.", "Say: “11 tens and 4 ones. The number is 114.”", "Write 114."],
          [{"k": "bundles", "tens": 11, "ones": 4}, C(101, 120, [114])]),
    ],
    "wedo": [
        N("We fill the gaps in the 120 chart.",
          ["Read along each row: count on 1.", "Fill 104 and 107.", "Look up: 113 is under 103.", "Fill 113 and 116."],
          [C(101, 120, [104, 107, 113, 116])]),
        N("We count on from 99, past 100.",
          ["Start at 99. Touch 100.", "Say: “After 100 comes 101.”", "Count on: 102. Then 103.", "Write 101, 102, 104."],
          [T(99, 104, [101, 102, 104], 99), C(91, 110, [101, 102, 104])]),
        N("Which number is one hundred seven?",
          ["Say: one hundred is 1, 0.", "7 ones go in the ones place.", "Circle 107."],
          [{"k": "bundles", "tens": 10, "ones": 7}, C(101, 120)]),
        N("We start at 89. We count on 7.",
          ["Put your finger on 89.", "Count on 7: 90, 91 ... 96.", "Raise 1 finger for each number.", "Say: “I land on 96.”"],
          [T(89, 96, [90, 91, 92, 93, 94, 95, 96], 89),
           {"k": "numberline", "from": 89, "to": 96, "labels": [89], "marks": [89, {"at": 96, "show": "?"}], "answer": 96}]),
    ],
    "youdo": [
        N("We count on from 103. The track ends at 107.",
          ["Read 102, 103.", "Count on: 104, 105, 106.", "Check: after 106 comes 107."],
          [T(102, 107, [104, 105, 106], 102), C(101, 110, [104, 105, 106])]),
        N("We count on from 115 to 120.",
          ["Read 115, 116.", "Count on: 117, 118, 119.", "Say: “After 119 comes 120.”"],
          [T(115, 120, [117, 118, 119, 120], 115), C(111, 120, [117, 118, 119, 120])]),
        N("We write numbers from words: one hundred ___.",
          ["Read the words aloud.", "One hundred: write 1 first.", "Write the tens and ones.", "Find each number on the 120 chart."],
          [C(101, 120), {"k": "bundles", "tens": 11, "ones": 2}]),
        N("We count back from 120.",
          ["Start at 120. Touch 119.", "Count back: 118, 117, 116.", "The numbers get smaller."],
          [T(116, 120, [116, 117, 118], 120), C(111, 120, [116, 117, 118])]),
        N("We count the straws: tens, then ones.",
          ["Count the bundles in tens: 10, 20 ... 100.", "Count on the ones: 101 ... 106.", "Say: “10 tens and 6 ones. The number is 106.”"],
          [{"k": "bundles", "tens": 10, "ones": 6}, C(101, 110, [106])]),
        N("We fill the gaps in the 120 chart.",
          ["Read along a row: count on 1.", "Look up or down a column: 10 more.", "Fill each gap."],
          [C(91, 120, [98, 100, 107, 109, 118, 120])]),
        N("Tiny counts 108, 109, 200. What comes after 109?",
          ["Count on: 108, 109.", "Say: “After 109 comes 110.”", "Is 200 one more than 109? No.", "Write 110."],
          [T(108, 110, [110], 108), C(101, 120, [110])]),
        N("We start at 100. We count on 10.",
          ["Put your finger on 100.", "Count on 10: 101, 102 ... 110.", "Raise 1 finger for each number.", "Circle 110."],
          [T(100, 110, [101, 102, 103, 104, 105, 106, 107, 108, 109, 110], 100), C(91, 120)]),
    ],
    "exit": [
        N("We count on from 96, past 100.",
          ["Read 96, 97.", "Count on: 98, 99, 100, 101.", "Write each number."],
          [T(96, 101, [98, 99, 100, 101], 96), C(91, 110, [98, 99, 100, 101])]),
        N("We count the straws: tens, then ones.",
          ["Count the bundles in tens: 10, 20 ... 110.", "Count on the ones: 111, 112, 113.", "Write 113."],
          [{"k": "bundles", "tens": 11, "ones": 3}, C(101, 120, [113])]),
    ],
}
