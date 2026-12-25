"""G2.NBT.1 Place Value (Grade 2, W01-W03): blueprint, pre-test (Form A), post-test (Form B), diagnostic rung (Form C).
Exam mirrored: G2 NBT Q1-Q7, Q11, Q12 and MD Q7 (coverage.json), new numbers and contexts only."""
from tests.items import I, B, BS, BW, ch, frame, big, b10, rods_rows, nline, numbers_row

U = dict(
    unit="G2.NBT.1", name="Place Value",
    skills=[
        dict(id="S1", name="Hundreds (flats; 10 tens = 1 hundred)", steps=["Hundreds"], ccss="2.NBT.A.1",
             type="write number", exam=["G2 NBT Q2", "G2 NBT Q3"]),
        dict(id="S2", name="Read a base ten picture (H, T, O)", steps=["Represent numbers to 1,000", "Hundreds, tens and ones"],
             ccss="2.NBT.A.1", type="write numeral", exam=["G2 NBT Q4"], anchor=True),
        dict(id="S3", name="Hundreds, tens and ones to a number", steps=["Hundreds, tens and ones"], ccss="2.NBT.A.1",
             type="write numeral", exam=["G2 NBT Q1"], anchor=True),
        dict(id="S4", name="Break apart; expanded form and number names",
             steps=["Break apart numbers to 1,000", "Break apart numbers to 1,000 in different ways",
                    "Read and write numbers to 1,000 in words, numerals and expanded form"],
             ccss="2.NBT.A.3", type="write number/words", exam=["G2 NBT Q6"]),
        dict(id="S5", name="Count in 5s, 10s and 100s", steps=["Count in 50s"], ccss="2.NBT.A.2", type="fill 4 blanks each",
             exam=["G2 NBT Q5"]),
        dict(id="S6", name="10 or 100 more or less", steps=["Find 1, 10 or 100 more or less"], ccss="2.NBT.B.8", type="fill blank",
             exam=["G2 NBT Q11"]),
        dict(id="S7", name="Number line (add on a number line)", steps=["Number line to 100", "Number line to 1,000",
             "Estimate on a number line to 1,000"], ccss="2.MD.B.6", type="write x", exam=["G2 MD Q7"], test=False),
        # alignment rule (27 Nov): the number line lessons are on the calendar in W13, after this unit (W01-W03): not tested here
        dict(id="S8", name="Compare and order to 1,000", steps=["Compare numbers to 1,000", "Order numbers to 1,000"],
             ccss="2.NBT.A.4", type="symbol in circle", exam=["G2 NBT Q7"], anchor=True),
        dict(id="S9", name="Explain the value of each digit", steps=["Hundreds, tens and ones"], ccss="2.NBT.A.1",
             type="written explanation", exam=["G2 NBT Q12"]),
    ],
)

NL = lambda lo, hi: nline(lo, hi, 10, labels=list(range(lo, hi + 1, 10)), minor=1, fs=22)

U["pre"] = [
    # Ready? (G1.NBT.1)
    I("G1.NBT.1:S1", "ready", "What number is shown?", svg=b10(0, 4, 7, s=11), work=frame(B(47)), ccss="1.NBT.B.2", type="write numeral",
      wrong=[("74", "read the ones first")]),
    I("G1.NBT.1:S5", "ready", "Write the next 2 numbers.", work=big("98, 99, ", B(100), ", ", B(101)), ccss="1.NBT.A.1", type="fill blanks",
      wrong=[("910, 911", "does not know what comes after 99")]),
    I("G1.NBT.1:S7", "ready", "Write &lt;, &gt; or =.", work=big("56 ", BS("&lt;"), " 65"), ccss="1.NBT.B.3", type="symbol in circle",
      wrong=[("&gt;", "compared the ones (6 > 5) first")]),
    # New
    I("S3", "new", "Write the number.", work=frame("4 hundreds, 2 tens, 9 ones = ", B(429)),
      wrong=[("4,029 or 40,209", "wrote the values side by side"), ("924", "wrote the ones first")]),
    I("S2", "new", "What number is shown?", svg=b10(3, 4, 6, s=8), work=frame(B(346)),
      wrong=[("643", "read the ones first"), ("13", "counted the blocks, not their value")]),
    I("S8", "new", "Write &lt;, &gt; or =.", work=big("472 ", BS("&gt;"), " 427"),
      wrong=[("&lt;", "compared the ones (2 < 7) first")]),
    I("S4", "new", "Break apart 361.", work=frame("361 = ", B(300), " + ", B(60), " + ", B(1)),
      wrong=[("3 + 6 + 1", "wrote the digits, not their values")]),
    I("S5", "new", "Count in 10s.", work=big("538, 548, ", B(558), ", ", B(568)),
      wrong=[("549, 550", "counted in 1s")]),
    I("S6", "new", "Fill in.", work=frame("10 more than 296 is ", B(306), "."),
      wrong=[("396", "added 100"), ("2,106 or 2,916", "wrote 10 beside the number")]),
    I("S1", "new", "How many hundreds?", svg=b10(6, 0, 0, s=8), work=frame(B(6), " hundreds"),
      wrong=[("600", "wrote the value, not how many hundreds"), ("60", "counted the flats as tens")]),
]

U["post"] = [
    I("S2", "new", "What number is shown?", svg=b10(4, 0, 7, s=8), work=frame(B(407)), stars=2,
      wrong=[("47", "left out the zero tens"), ("470", "put the ones in the tens place")]),
    I("S3", "new", "Write the number.", work=frame("7 hundreds, 0 tens, 4 ones = ", B(704)), stars=2,
      wrong=[("74", "left out the zero"), ("7,004", "wrote 700 and 4 side by side")]),
    I("S4", "new", "Write the number.", work=frame("five hundred forty = ", B(540)),
      wrong=[("50,040 or 5,040", "wrote 500 and 40 side by side")]),
    I("S5", "new", "Count in 5s.", work=big("74, 79, ", B(84), ", ", B(89)),
      wrong=[("80, 81", "counted on in 1s after 79")]),
    I("S6", "new", "Fill in.", work=frame("100 less than 645 is ", B(545), ".") + frame("10 less than 307 is ", B(297), "."), stars=2,
      wrong=[("307 → 207", "took away 100, not 10"), ("307 → 2,97 or 397", "did not cross the hundred")]),
    I("S8", "new", "Write in order. Start with the smallest.", svg=numbers_row([518, 581, 158]),
      work=big(B(158), ", ", B(518), ", ", B(581)),
      wrong=[("518, 581, 158", "looked at the tens or ones first")]),
    I("S4", "new", "Break apart 728.", work=frame("728 = ", B(700), " + ", B(20), " + ", B(8)), stars=2,
      wrong=[("7 + 2 + 8", "wrote the digits, not their values")]),
    # Exam style
    I("S8", "exam", "Write &lt;, &gt; or =.", work=big("573 ", BS("&gt;"), " 537") + big("241 ", BS("&lt;"), " 250"),
      exam="G2 NBT Q7", wrong=[("573 < 537", "compared the ones first")]),
    I("S1", "exam", "Circle groups of 10 tens. How many hundreds?", svg=rods_rows(23, s=8, per_row=23),
      work=frame(B(2), " hundreds"), exam="G2 NBT Q3", wrong=[("23", "counted the tens, not groups of 10 tens"), ("230", "wrote the value")]),
    I("S9", "explain", "Explain why 418 = 400 + 10 + 8. Fill in.",
      work=frame("418 has ", B(4), " hundreds, ", B(1), " ten and ", B(8), " ones."), exam="G2 NBT Q12",
      rubric="2 = all three boxes right; 1 = two right; 0 = fewer."),
]

U["diag"] = [
    I("S2", "new", "What number is shown?", svg=b10(2, 6, 1, s=8), work=frame(B(261)), form="C"),
    I("S8", "new", "Write &lt;, &gt; or =.", work=big("693 ", BS("&gt;"), " 639"), form="C"),
    I("S3", "new", "Write the number.", work=frame("8 hundreds, 0 tens, 5 ones = ", B(805)), form="C"),
]
