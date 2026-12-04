"""K_Count_from_50_to_100. Words: after, before, forwards, backwards, number track, hundred square.
Stem: The number after ___ is ___. The number before ___ is ___."""
def N(intro, steps, tools): return dict(intro=intro, steps=steps, tools=tools)


def T(a, b, hide, marker=None):
    d = {"k": "numbertrack", "from": a, "to": b, "hide": hide}
    if marker is not None: d["marker"] = marker
    return d


def H(w0, w1, hide=None, **k):
    d = {"k": "hundred", "end": 100, "window": [w0, w1]}
    if hide: d["hide"] = hide
    d.update(k)
    return d


NOTES = {
    "prereq": [
        N("We count forwards from 43. What comes next?",
          ["Touch 43, 44, 45.", "Say the number after 45.", "Write 46."],
          [T(43, 46, [46], 43), H(41, 50, [46])]),
        N("We find the number before 40.",
          ["Find 40 on the number track.", "Count backwards 1.", "Say: “The number before 40 is 39.”"],
          [T(37, 41, [39]), H(31, 40, [39])]),
        N("Sixty or sixteen? We find sixty.",
          ["Say six-TY, then six-TEEN.", "Six-TY is 6 tens.", "Circle 60."],
          [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "end": 100, "shade": [16, 60]}]),
    ],
    "ido": [
        N("We count forwards from 48, past 50.",
          ["Touch 48, then 49.", "Say: “The number after 49 is 50.”", "Count forwards: 51, 52, 53, 54.", "Write each number in its box."],
          [T(48, 54, [50, 51, 52, 53, 54], 48), H(41, 60, [50, 51, 52, 53, 54])]),
        N("We count forwards from 94 to 100.",
          ["Touch 94, then 95.", "Count forwards: 96, 97, 98, 99.", "Say slowly: “The number after 99 is 100.”", "Write each number in its box."],
          [T(94, 100, [96, 97, 98, 99, 100], 94), H(91, 100, [96, 97, 98, 99, 100])]),
        N("We know 70 and 71. We count backwards and forwards.",
          ["Start at 70. Count backwards: 69, 68.", "Say: “The number before 70 is 69.”", "Start at 71. Count forwards: 72, 73, 74.", "Write each number in its box."],
          [T(68, 74, [68, 69, 72, 73, 74]), H(61, 80, [68, 69, 72, 73, 74])]),
    ],
    "wedo": [
        N("Kim counts forwards from 71. Which numbers will Kim say?",
          ["Find 71 on the hundred square.", "Read a number. Is it after 71?", "After 71: circle it.", "Check all 8 numbers."],
          [{"k": "hundred", "end": 100, "shade": [71]}, {"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 60, 70, 71, 80, 90, 100], "marks": [71]}]),
        N("Tiny counts forwards from 87. Tiny missed a number.",
          ["Touch 87, 88, 89.", "Say: “The number after 89 is 90.”", "Find the gap on the number track.", "Write 90."],
          [T(87, 92, [90], 87), H(81, 100, [90])]),
        N("Tiny says 68, 69, seventeen. What comes after 69?",
          ["Count forwards: 68, 69.", "Say: “The number after 69 is 70.”", "Stretch the end: seven-TY.", "Circle 70."],
          [T(67, 70, [70], 67), {"k": "bundles", "tens": 7, "ones": 0}]),
        N("We count backwards from 75.",
          ["Put your finger on 75.", "Count backwards: 74, 73.", "Keep going: 72, 71, 70.", "Write each number in its box."],
          [T(70, 75, [70, 71, 72], 75), H(61, 80, [70, 71, 72])]),
    ],
    "youdo": [
        N("Ron counts forwards from 50.",
          ["Read 50, 51, 52.", "Say the number after 52: 53.", "Count forwards: 54, 55.", "Write 53, 54, 55."],
          [T(50, 55, [53, 54, 55], 50), H(41, 60, [53, 54, 55])]),
        N("Kim counts backwards from 85.",
          ["Read 85, 84, 83.", "Say the number before 83: 82.", "Count backwards: 81, 80.", "Write 82, 81, 80."],
          [T(80, 85, [80, 81, 82], 85), H(71, 90, [80, 81, 82])]),
        N("We fill the gaps in a number track.",
          ["Read 65, 66.", "Count forwards: 67, 68.", "Check: the number after 68 is 69."],
          [T(65, 70, [67, 68], 65), H(61, 70, [67, 68])]),
        N("We fill the gaps in the 80s.",
          ["Start at 80.", "Count forwards: 81, 82, 83.", "Read 84. Say the number after 84: 85.", "Check: the number after 85 is 86."],
          [T(80, 86, [81, 82, 83, 85], 80), H(71, 90, [81, 82, 83, 85])]),
        N("We count backwards from 95.",
          ["Read 95, 94, 93.", "Say the number before 93: 92.", "Count backwards: 91, 90.", "Write 92, 91, 90."],
          [T(90, 95, [90, 91, 92], 95), H(81, 100, [90, 91, 92])]),
        N("Tiny counts forwards from 57. Which numbers will Tiny say?",
          ["Find 57 on the hundred square.", "Read a number. Is it after 57?", "After 57: circle it.", "Check all 8 numbers."],
          [{"k": "hundred", "end": 100, "shade": [57]}, {"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 57, 60, 70, 80, 90, 100], "marks": [57]}]),
        N("We fill the gaps in the hundred square.",
          ["Read along a row: the number after.", "Fill each gap in the row.", "At the end of a row, go to the next row."],
          [H(61, 90, [67, 70, 76, 79, 88])]),
        N("We put the numbers in order. We start at 78.",
          ["Start at 78.", "Find the number after 78: 79.", "Count forwards: 80, 81, 82, 83.", "Cross off each card you use."],
          [T(78, 83, [79, 80, 81, 82, 83], 78), H(71, 90)]),
    ],
    "exit": [
        N("We count forwards from 57, past 60.",
          ["Read 57, 58.", "Count forwards: 59, 60.", "Keep going: 61, 62, 63."],
          [T(57, 63, [59, 60, 61, 62, 63], 57), H(51, 70, [59, 60, 61, 62, 63])]),
        N("Jo says after 79 comes 90. True or false?",
          ["Find 79 on the number track.", "Say the number after 79.", "Circle false. Write 80."],
          [T(77, 80, [80], 77), H(71, 90, [80])]),
    ],
}
