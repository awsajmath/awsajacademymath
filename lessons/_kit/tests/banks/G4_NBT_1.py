"""G4.NBT.1 Place Value (+ G4.NBT.90 tested with it): unit test bank. Pilot items reused (tests/defs/G4_NBT_1.py)."""
from tests.items import Q, B, BS, frame, big, pvchart, nline, numbers_row

UNIT = "G4.NBT.1"
NLM = lambda a, minor=None: nline(0, 1000000, 100000, labels=[0, 1000000], arrow=a, minor=minor, fs=24, W=620)

BANK = {
    "Numbers to 10,000": [
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("7038", cw=78), work=frame(B("7,038")), wide=True,
          wrong=[("738", "left out the zero hundreds")]),
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("5602", cw=78), work=frame(B("5,602")), wide=True, wrong=[("562", "left out the zero tens")]),
    ],
    "Numbers to 100,000": [
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("64205", cw=78), work=frame(B("64,205")), wide=True,
          wrong=[("6,425", "left out the zero tens")]),
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("38047", cw=78), work=frame(B("38,047")), wide=True, wrong=[("3,847", "left out the zero hundreds")]),
    ],
    "Numbers to 1,000,000": [
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("304519", cw=78), work=frame(B("304,519")), wide=True,
          wrong=[("34,519", "left out the zero ten thousands")]),
        Q("4.NBT.A.2", "Write the number.", svg=pvchart("520316", cw=78), work=frame(B("520,316")), wide=True, wrong=[("52,316", "left out the zero thousands")]),
    ],
    "Read and write numbers to 1,000,000": [
        Q("4.NBT.A.2", "Write the number: forty-two thousand, six hundred five.", work=frame(B("42,605")),
          wrong=[("42,650", "wrote fifty for five"), ("42,6005", "wrote 600 and 5 side by side")]),
        Q("4.NBT.A.2", "Write the number: sixty-one thousand, three hundred eight.", work=frame(B("61,308")), wrong=[("61,380", "wrote eighty for eight"), ("61,3008", "wrote 300 and 8 side by side")]),
    ],
    "Powers of 10": [
        Q("4.NBT.A.1", "Fill in.", work=frame("10,000 = 10 × ", B("1,000")), wrong=[("100", "one place off")]),
        Q("4.NBT.A.1", "Fill in.", work=frame("100,000 = 10 × ", B("10,000")), wrong=[("1,000", "one place off")]),
    ],
    "10 / 100 / 1,000 / 10,000 / 100,000 more or less": [
        Q("4.NBT.A.1", "Find 10,000 more than 245,300.", work=frame(B("255,300")), wrong=[("246,300", "added 1,000")]),
        Q("4.NBT.A.1", "Find 10,000 more than 563,140.", work=frame(B("573,140")), wrong=[("564,140", "added 1,000")]),
    ],
    "Partition numbers to 1,000,000": [
        Q("4.NBT.A.2", "Fill in the expanded form of 251,846.",
          work=frame("200,000 + ", B("50,000"), " + 1,000 + ", B(800), " + 40 + 6"), wide=True, wrong=[("5,000 and 80", "one place off")]),
        Q("4.NBT.A.2", "Fill in the expanded form of 368,527.", work=frame("300,000 + ", B("60,000"), " + 8,000 + ", B(500), " + 20 + 7"), wide=True, wrong=[("6,000 and 50", "one place off")]),
    ],
    "Number line to 1,000,000": [
        Q("4.NBT.A.2", "Write the number at the arrow.", svg=NLM(700000), work=frame(B("700,000")), wide=True,
          wrong=[("7", "counted the jumps, not their value")]),
        Q("4.NBT.A.2", "Write the number at the arrow.", svg=NLM(300000), work=frame(B("300,000")), wide=True, wrong=[("3", "counted the jumps, not their value")]),
    ],
    "Compare and order numbers to 100,000": [
        Q("4.NBT.A.2", "Write &lt;, &gt; or =.", work=big("92,618 ", BS("&lt;"), " 92,681"), wrong=[("&gt;", "compared the ones first")]),
        Q("4.NBT.A.2", "Write &lt;, &gt; or =.", work=big("57,439 ", BS("&gt;"), " 57,394"), wrong=[("&lt;", "compared the ones first")]),
    ],
    "Compare and order numbers to 1,000,000": [
        Q("4.NBT.A.2", "Write in order. Start with the greatest.", svg=numbers_row([405312, 450312, 45312], fs=34),
          work=frame(B("450,312")) + frame(B("405,312")) + frame(B("45,312")), wide=True,
          wrong=[("45,312 first", "looked at the first digit, not the number of digits")]),
        Q("4.NBT.A.2", "Write in order. Start with the greatest.", svg=numbers_row([601245, 61245, 610245], fs=34), work=frame(B("610,245")) + frame(B("601,245")) + frame(B("61,245")), wide=True, wrong=[("61,245 first", "looked at the first digit, not the number of digits")]),
    ],
    "Round to the nearest 10, 100 or 1,000": [
        Q("4.NBT.A.3", "Round 7,846 to the nearest 100.", work=frame(B("7,800")), wrong=[("7,900", "rounded up"), ("7,850", "rounded to 10")]),
        Q("4.NBT.A.3", "Round 3,251 to the nearest 100.", work=frame(B("3,300")), wrong=[("3,200", "rounded down"), ("3,250", "rounded to 10")]),
    ],
    "Round within 100,000": [
        Q("4.NBT.A.3", "Round 46,519 to the nearest 10,000.", work=frame(B("50,000")), wrong=[("40,000", "rounded down")]),
        Q("4.NBT.A.3", "Round 73,804 to the nearest 10,000.", work=frame(B("70,000")), wrong=[("80,000", "rounded up")]),
    ],
    "Round within 1,000,000": [
        Q("4.NBT.A.3", "Round 815,467 to the nearest 10,000.", work=frame(B("820,000")), wrong=[("810,000", "rounded down")]),
        Q("4.NBT.A.3", "Round 246,712 to the nearest 10,000.", work=frame(B("250,000")), wrong=[("240,000", "rounded down")]),
    ],
    "Place value: 10 times and one tenth of a digit's value": [
        Q("4.NBT.A.1", "Fill in.", work=frame("10 times 40 is ", B(400), ".") + frame("One tenth of 400 is ", B(40), "."), stars=2,
          wrong=[("4,000 / 4", "moved two places")]),
        Q("4.NBT.A.1", "Fill in.", work=frame("10 times 60 is ", B(600), ".") + frame("One tenth of 600 is ", B(60), "."), stars=2, wrong=[("6,000 / 6", "moved two places")]),
    ],
    "Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30)": [
        Q("4.NBT.B.5 4.NBT.B.6", "Fill in.", work=big("30 × 20 = ", B(600)) + big("480 ÷ 6 = ", B(80)),
          wrong=[("60", "multiplied 3 × 2 and kept one zero"), ("8", "did not keep the ten")]),
        Q("4.NBT.B.5 4.NBT.B.6", "Fill in.", work=big("40 × 30 = ", B("1,200")) + big("350 ÷ 7 = ", B(50)), wrong=[("120", "multiplied 4 × 3 and kept one zero"), ("5", "did not keep the ten")]),
    ],
}
