"""K.CC.2 Place Value within 20 (Kindergarten, W05-W07): counting strand. Here only its diagnostic rung (rung 1 of the
place value ladder: teen numbers as 10 and some more). Its pre- and post-tests come with the counting strand."""
from tests.items import I, B, frame, b10, ten_frames, stars_set

U = dict(
    unit="K.CC.2", name="Place Value within 20", no_test="counting strand: tests come with that strand; rung 1 of the place value ladder only",
    skills=[
        dict(id="S1", name="Teen numbers as 10 and some ones",
             steps=["Understand 11, 12 and 13", "Understand 14, 15 and 16", "Understand 17, 18 and 19"], ccss="K.NBT.A.1",
             type="fill blank", anchor=True),
        dict(id="S2", name="Count a group to 20", steps=["Count within 20", "Understand 20"], ccss="K.CC.B.5", type="write numeral"),
        dict(id="S3", name="Count on within 20", steps=["1 more and 1 less", "The number line to 20"], ccss="K.CC.A.2", type="fill blank"),
    ],
)

U["diag"] = [
    I("S1", "new", "Fill in.", svg=ten_frames(1, 3), work=frame("10 and 3 is ", B(13), "."), wide=True, form="C"),
    I("S1", "new", "Write the missing number.", work=frame("10 + ", B(6), " = 16"), form="C"),
    I("S1", "new", "What number is shown?", svg=b10(0, 1, 8, s=16), work=frame(B(18)), form="C", type="write numeral"),
]
