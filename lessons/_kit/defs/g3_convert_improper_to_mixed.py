"""G3 · Convert improper fractions to mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, true or
false, answers and its Guide D teaching guide (Curriculum Hub). Model first: group the parts into wholes (counters
labelled 1/3, 1/5 with each full group in a frame: fcount, defs/_wk14g3.py; whole bars of the same length:
fbars), then the parts remaining, then numerator ÷ denominator = wholes r remaining. The denominator stays the same."""
from lessons import BOX, SBOX, choices, yes_no, coins_svg
import svg
from defs._w09_g3g4 import M, nl, xeq, bubble, cards2, row, col, R, C2, C3
from defs._g4_fractions_b import fbars
from defs._cc_b5 import guide, finish5, warm_note
from defs._wk14g3 import Q, learn_note2, frame, fcount
from defs._g3_place_value import write

B = lambda rows, unit=110, h=50, write=False: fbars(rows, unit=unit, h=h, gap=12, fs=30, bgap=10, write=write)
CV = lambda n, d, fs=36: xeq([(n, d), "=", M(None, None, d)], fs=fs, write=True)


def SG(each):
    """the grouping stem as short frames."""
    return frame(f'{BOX} wholes') + frame(f'{BOX} remaining')


FB = lambda d, k, bars=None: {"k": "fractionbar", "den": d, "shaded": k, "bars": bars or -(-k // d)}
MF = lambda n, d: {"k": "mixedfrac", "num": n, "den": d, "show": "improper"}
CT = lambda n, d: {"k": "counters", "n": n, "rows": d}

L = dict(
    id="G3_Convert_improper_fractions_to_mixed_numbers", warm_h=30, check_h=48,
    tools=["fractionbar", "counters", "numberline", "multchart"],
    grade="Grade 3",
    title="Convert improper fractions to mixed numbers",
    ican="I can group the parts into wholes to change an improper fraction into a mixed number.",
    ccss="3.NF.A.1, 4.NF.B.3.B",
    wrm="WRM Year 4 · Spring Block 3 · Step 8",
    student_intro="In this lesson we will group equal parts into wholes. We will write an improper fraction as a mixed number.",
    warm4=[
        dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the time.<div class="vis">{svg.clock(4, 30, r=70)}</div>' + frame(f'{BOX} : {BOX}'), a="4:30",
             slide="Write the time: ___ : ___", strand="Time", when="last term", calc=False),
        dict(q='<p class="big">63 + 29 =</p>', a="92", slide="63 + 29 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Find the total.<div class="vis">{coins_svg([25, 25, 10, 5], grade="Grade 3")}</div>' + frame(f'QR {BOX}'),
             a="QR 0.65", slide="Find the total: 0.25, 0.25, 0.10, 0.05. QR ___", strand="Money", when="last term", calc=False),
    ],
    prereq=[
        dict(q='How many quarters make 1 whole?' + frame(f'{BOX} quarters'),
             a="4", slide="How many quarters make 1 whole?"),
        dict(q=frame(f'24 ÷ 5 = {SBOX} r {SBOX}'), a="4 r 4", slide="24 ÷ 5 = ___ r ___"),
        dict(q='Circle the integers.' + choices(["1 2/6", "16", "7", "11/5"]), a="16 and 7", slide="Circle the integers: 1 2/6, 16, 7, 11/5"),
    ],
    intro=dict(
        vocab=[("whole", "a full group of equal parts"), ("remaining", "the parts left, not in a full group"),
               ("mixed number", "a whole number and a fraction, like 1 2/6")],
        svg=col(fcount(8, 6, ring=True), xeq([(8, 6), "=", M(1, 2, 6)], fs=34), gap=8),
        rule="Group the parts into wholes. Count the wholes. The parts remaining make the fraction. The denominator stays the same.",
        stem="There are ___ groups of ___, so ___ wholes. There are ___ remaining. As a mixed number, this is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Convert 7/3 to a mixed number.", svg=write(row(fcount(7, 3, ring=True, r=30, maxw=900), CV(7, 3, fs=44), gap=50)),
             a="2 groups of 3 thirds, 1 third remaining. 7/3 = 2 1/3."),
        dict(wide=True, prompt="Convert 15/4 to a mixed number.", svg=write(row(B([R(4, 15, nb=4, lab=None)], unit=90, h=70), CV(15, 4, fs=44), gap=50)),
             a="3 groups of 4 quarters, 3 quarters remaining. 15/4 = 3 3/4."),
        dict(wide=True, prompt="Convert 14/4. Divide, then check with the bars.", svg=write(row(B([R(4, 14, nb=4, lab=None)], unit=90, h=70), CV(14, 4, fs=44), gap=50)),
             work=frame(f'14 ÷ 4 = {BOX} r {BOX}'), a="14 ÷ 4 = 3 r 2. 14/4 = 3 2/4."),
    ],
    wedo=[
        dict(prompt="Each counter is 1 fifth. Circle groups of 5 fifths.", svg=write(col(fcount(12, 5, write=True, r=28, maxw=400), CV(12, 5, fs=32), gap=8)), a="2 groups of 5 fifths, 2 fifths remaining. 12/5 = 2 2/5."),
        dict(prompt="Amir and Kim convert 32/6. Who is right?",
             work=choices(["Amir: 32/6 = 5 2/6", "Kim: 32/6 = 4 8/6"]), a="Amir. 32 ÷ 6 = 5 r 2. Kim's 8 sixths make 1 more whole."),
        dict(prompt="Circle the fractions that are integers.", svg=cards2([(10, 5), (10, 3), (18, 4), (18, 6)], fs=36, write=True, ch=104),
             a="10/5 = 2 and 18/6 = 3 (no parts remaining)"),
        dict(wide=True, prompt="Use the number line to convert 9/4.",
             svg=nl(4, 0, 3, w=640, fs=24, label_all=True, top={0: "0", 4: "1", 8: "2", 12: "3"}, arrows={9: (9, 4)}),
             work=CV(9, 4, fs=32), a="9/4 = 2 1/4"),
    ],
    youdo=[
        dict(stars=1, prompt="Each counter is 1 third. Circle groups of 3 thirds.", svg=write(col(fcount(10, 3, write=True, r=28, maxw=400), CV(10, 3, fs=32), gap=8)), a="3 groups of 3 thirds, 1 third remaining. 10/3 = 3 1/3."),
        dict(stars=1, prompt="Convert 7/2 to a mixed number.", svg=write(col(B([R(2, 7, nb=4, lab=None)], unit=72, h=64), CV(7, 2), gap=8)),
             a="7/2 = 3 1/2"),
        dict(stars=1, prompt="Convert 13/5 to a mixed number.", svg=write(col(B([R(5, 13, nb=3, fill=C2, lab=None)], unit=96, h=64), CV(13, 5), gap=8)),
             a="13/5 = 2 3/5"),
        dict(stars=2, prompt="Convert 17/4. Divide.", svg=CV(17, 4), work=frame(f'17 ÷ 4 = {BOX} r {BOX}'), a="17 ÷ 4 = 4 r 1. 17/4 = 4 1/4."),
        dict(stars=2, prompt="Convert each fraction. Divide.", svg=row(CV(23, 7, fs=32), CV(19, 9, fs=32), gap=40),
             a="23/7 = 3 2/7 · 19/9 = 2 1/9"),
        dict(stars=2, prompt="Circle the fractions that are integers.", svg=cards2([(12, 4), (13, 4), (20, 5), (22, 5)], fs=36, write=True, ch=104),
             a="12/4 = 3 and 20/5 = 4"),
        dict(stars=3, prompt="Tiny says 26/6 = 3 8/6. Is Tiny correct?", svg=write(col(bubble("Tiny", [(26, 6), "=", M(3, 8, 6)], fs=28), CV(26, 6, fs=30), gap=10)),
             work=yes_no(), a="No. 8 sixths make 1 more whole and 2 sixths. 26/6 = 4 2/6."),
        dict(stars=3, prompt="Use the fact to convert.", svg=write(col(bubble("Tiny", [(72, 5), "=", M(14, 2, 5)], fs=28), row(CV(73, 5, fs=32), CV(77, 5, fs=32), gap=40), gap=10)),
             a="73/5 = 14 3/5 · 77/5 = 15 2/5"),
    ],
    exit=[
        dict(prompt="Convert 11/4 to a mixed number.", svg=CV(11, 4), a="11/4 = 2 3/4"),
        dict(prompt="Is 24/6 an integer?", work=yes_no() + frame(f'24 ÷ 6 = {BOX} r {BOX}'), a="Yes. 24 ÷ 6 = 4 r 0. 24/6 = 4."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 8 · Convert improper fractions to mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/18R3mNZeMPled_F36nqNSJuDQGY6_AlXu/view"
STRANDS = ["multiply facts", "time", "add", "money"]
L["guide"] = guide(
    one="An improper fraction is regrouped into wholes and a fraction remaining: every group of a denominator-worth of parts is 1 whole: “There are ___ groups of ___, so ___ wholes. There are ___ remaining. As a mixed number, this is ___.”",
    dnm="the denominator stays the same. The parts remaining must be fewer than the denominator (32/6 is not 4 8/6). No parts remaining: it is an integer.",
    model="Counters labelled 1/3 or 1/5 and whole bars of the same length: ring each full group as 1 whole. Then numerator ÷ denominator = wholes r remaining.",
    avoid="The ÷ rule before the grouping picture. Changing the denominator. Swapping the whole and the remaining parts.",
    strands=STRANDS,
    checks=["4 quarters make 1 whole.", "24 ÷ 5 = 4 r 4.", "Integers: 16 and 7."],
    gate="if division with a remainder is shaky, stay with the grouping model (fraction strips, counters) and leave the ÷ method for later.",
    vocab=[("whole", "a full group of equal parts"), ("remaining", "the parts left, not in a full group"),
           ("mixed number", "a whole number and a fraction, like 1 2/6")],
    words=["“How many parts make one whole?”", "“Ring each full group. How many wholes?”", "“How many parts are remaining?”",
           "“Now divide: numerator ÷ denominator. Does it match the picture?”"],
    routine="Read it, group the parts into wholes, count the parts remaining, say the stem, write the mixed number, check.",
    route=["7/3 with counters: 2 groups of 3 thirds, 1 third remaining: 2 1/3.", "15/4 with bars: 3 wholes, 3 quarters remaining.",
           "14/4: 14 ÷ 4 = 3 r 2, so 3 2/4. Match it to the bars."],
    ido_watch=["<b>Changes the denominator (7/3 = 2 1/2):</b> “The parts are still thirds. The denominator stays 3.”",
               "<b>Swaps whole and remaining (14/4 = 2 3/4):</b> “How many full groups? That is the whole number.”"],
    talk="Partner A rings the full groups and says the wholes; partner B counts the parts remaining; both say the stem.",
    wedo_watch=["<b>Kim (32/6 = 4 8/6):</b> “8 sixths: can you make another whole?”",
                "<b>Thinks 10/3 is an integer:</b> “Are there parts remaining? Then it is not an integer.”"],
    stuck="Use real counters or strips. Forced choice: “Is this 1 whole yet or not?” Start with 8/6 before bigger numerators.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and counters on the tables.",
    skip="Protect: group into wholes, name the parts remaining, write the mixed number. Leave the ★★★ problems and the ÷ method until the model is secure.",
    exits=["11/4 = 2 3/4. Shows: converts and keeps the denominator.", "24/6 = 4: yes, an integer. Shows: checks the remainder is 0."],
    show="Show “19/5 = 2 9/5”. “Is this finished? What has gone wrong?” (5 more fifths make a whole: 3 4/5.)",
    stems="“There are ___ groups of ___, so ___ wholes. There are ___ remaining. As a mixed number, this is ___.” “The denominator stays the same.”",
    support="Fraction strips, counters labelled with unit fractions, a 0 to 3 number line in quarters.",
)
L["warm_guide"] = warm_note(STRANDS, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and play coins for box 4.")
L["learn_guide"] = learn_note2(
    ["whole", "remaining", "mixed number"], "Group the parts into wholes; the parts remaining are the fraction. The denominator stays the same.",
    "“How many parts make one whole? Ring each full group.”",
    "“There are ___ groups of ___, so ___ wholes. There are ___ remaining. As a mixed number, this is ___.”",
    "Group real counters or strips into wholes before any rule. Keep the picture visible while students write.",
    "Changing the denominator. Response: “The parts are still sixths. The denominator stays 6.”",
    ["whole", "remaining", "mixed number", "improper fraction"])

finish5(L, {
    "prereq": [
        Q("In this problem we count the quarters in 1 whole.", "The denominator tells the parts in 1 whole.", ["Touch each part.", "Count: 1, 2, 3, 4.", "Write 4."],
          "“How many equal parts in this whole?”", "“4 quarters make 1 whole.”", "Touch and count each part.", "Fold a paper strip into 4.",
          "Writing 1. Response: “Count the parts, not the bars.”", [FB(4, 4)], words=["whole", "quarter"]),
        Q("In this problem we divide 24 by 5 with a remainder.", "Make groups of 5. Count the ones remaining.", ["Count in 5s: 5, 10, 15, 20.", "4 groups make 20.", "24 − 20 = 4 remaining."],
          "“How many groups of 5 in 24?”", "“24 ÷ 5 = 4 remainder 4.”", "Count in 5s on fingers.", "Group 24 counters into 5s.",
          "Writing 5 r 0. Response: “5 groups is 25. Too many.”", [CT(24, 5), {"k": "multchart", "col": 5}], words=["divide", "remainder"],
          stuck="Gate: if division with a remainder is shaky, use the grouping model only today."),
        Q("In this problem we find the integers.", "An integer is a whole number, no fraction.", ["Read each number.", "Does it have a fraction? Not an integer.", "Circle 16 and 7."],
          "“Is there a fraction part?”", "“___ is an integer.”", "Point: “whole number, no fraction”.", "Forced choice per card: integer or not?",
          "Circling 1 2/6. Response: “It has a fraction part. Not an integer.”", [MF(8, 6)], words=["integer", "whole number"]),
    ],
    "ido": [
        Q("In this problem we convert 7/3 with counters.", "Each group of 3 thirds is 1 whole.",
          ["3 thirds make 1 whole.", "Ring 2 groups of 3 thirds: 2 wholes.", "1 third remaining.", "Write 2 1/3."],
          "“How many thirds make one whole? Ring each full group.”", "“There are 2 groups of 3 thirds, so 2 wholes.”",
          "Point to each ring and say “1 whole”.", "Group 7 real counters into 3s.",
          "Writing 2 1/2. Response: “The parts are still thirds. Write 3.”", [CT(7, 3), MF(7, 3)], words=["whole", "remaining", "thirds"]),
        Q("In this problem we convert 15/4 with bars.", "Count the full bars, then the parts remaining.",
          ["4 quarters make 1 whole.", "Count the full bars: 3 wholes.", "Count the quarters remaining: 3.", "Write 3 3/4."],
          "“How many full bars? How many quarters remaining?”", "“There are 3 quarters remaining.”",
          "Trace each full bar with a finger.", "Shade 15 quarters on strips.",
          "Writing 3 3/15. Response: “The denominator stays 4: parts in 1 whole.”", [FB(4, 15), MF(15, 4)], words=["mixed number", "quarters"]),
        Q("In this problem we divide 14 by 4 to convert 14/4.", "Numerator ÷ denominator = wholes r remaining.",
          ["How many groups of 4 quarters in 14?", "14 ÷ 4 = 3 r 2.", "3 wholes, 2 quarters remaining.", "Check the bars: 3 2/4."],
          "“Divide: numerator ÷ denominator. Does it match the picture?”", "“14 ÷ 4 = 3 remainder 2, so 14/4 = 3 2/4.”",
          "Point from the remainder to the 2 parts.", "Count the bars first, then divide.",
          "Writing 2 3/4 (swaps). Response: “How many full groups? That is the whole number.”", [FB(4, 14), MF(14, 4), CT(14, 4)],
          words=["divide", "remainder", "denominator"]),
    ],
    "wedo": [
        Q("In this problem we circle groups of 5 fifths to convert 12/5.", "Ring each group of 5 fifths: 1 whole.",
          ["Circle 5 counters: 1 whole.", "Circle 5 more: 2 wholes.", "2 fifths remaining.", "Write 2 2/5."],
          "“Ring each full group. How many wholes?”", "“There are 2 groups of 5 fifths. There are 2 fifths remaining.”",
          "Partner A rings; partner B counts the remaining.", "Move real counters into groups of 5.",
          "Ringing groups of 2. Response: “1 whole is 5 fifths.”", [CT(12, 5), MF(12, 5)], words=["whole", "remaining"]),
        Q("In this problem we check Amir and Kim. They convert 32/6.", "The parts remaining must be fewer than 6.",
          ["Kim has 8 sixths remaining.", "6 of them make 1 more whole.", "4 + 1 = 5 wholes, 2 sixths: 5 2/6.", "Circle Amir."],
          "“8 sixths: can you make another whole?”", "“Amir is right. 32/6 = 5 2/6.”",
          "Thumbs up or down for each name.", "Group 8 sixth counters: 1 whole and 2.",
          "Choosing Kim. Response: “Remaining must be fewer than 6.”", [MF(32, 6), FB(6, 32)], words=["remainder", "whole"]),
        Q("In this problem we find which fractions are integers.", "No parts remaining: an integer.",
          ["Divide each numerator by its denominator.", "Remainder 0: it is an integer.", "Circle 10/5 and 18/6."],
          "“Are there parts remaining?”", "“10/5 is an integer because 10 ÷ 5 = 2 r 0.”",
          "Forced choice per card: integer or not?", "Group counters for each card.",
          "Circling 18/4. Response: “18 ÷ 4 = 4 r 2. Parts remaining: not an integer.”", [MF(10, 5), MF(18, 6), MF(18, 4)], words=["integer", "remainder"]),
        Q("In this problem we use the number line to convert 9/4.", "Count quarters from 0, then look up at the wholes.",
          ["Count quarters to 8/4: that is 2.", "1 more quarter: 9/4.", "9/4 is 2 and 1 quarter: 2 1/4."],
          "“Where is 8/4? What whole number is it?”", "“9/4 is the same as 2 1/4.”",
          "Point to the top line, then the bottom line.", "Count jumps with a finger from 0.",
          "Writing 9 1/4. Response: “Look up: how many wholes?”",
          [{"k": "numberline", "from": 0, "to": 3, "den": 4, "marks": [{"at": 2.25, "show": "?"}], "answer": "2 1/4"}, FB(4, 9)],
          words=["number line", "mixed number"]),
    ],
    "youdo": [
        Q("In this problem we circle groups of 3 thirds to convert 10/3.", "★ Each group of 3 thirds is 1 whole.",
          ["Circle groups of 3 counters.", "Count the groups: 3 wholes.", "1 third remaining: write 3 1/3."],
          "“Ring each group of 3.”", "“There are 3 groups of 3 thirds.”", "Point to each ring: “1 whole”.", "Use real counters.",
          "Writing 3 1/10. Response: “The denominator stays 3.”", [CT(10, 3), MF(10, 3)], words=["whole", "thirds"],
          tell="“Circle 3 counters at a time.”"),
        Q("In this problem we convert 7/2 with bars.", "★ 2 halves make 1 whole.", ["Count the full bars: 3.", "1 half remaining.", "Write 3 1/2."],
          "“How many full bars?”", "“7/2 = ___.”", "Trace each full bar.", "Shade 7 halves on strips.",
          "Writing 3 1/7. Response: “The denominator stays 2.”", [FB(2, 7), MF(7, 2)], words=["whole", "mixed number"],
          tell="“Count the full bars first.”"),
        Q("In this problem we convert 13/5 with bars.", "★ 5 fifths make 1 whole.", ["Count the full bars: 2.", "3 fifths remaining.", "Write 2 3/5."],
          "“How many fifths remaining?”", "“13/5 = ___.”", "Trace each full bar.", "Shade 13 fifths on strips.",
          "Writing 3 2/5. Response: “Count the FULL bars.”", [FB(5, 13), MF(13, 5)], words=["remaining", "mixed number"],
          tell="“Only full bars count as wholes.”"),
        Q("In this problem we divide 17 by 4 to convert 17/4.", "★★ 17 ÷ 4 = 4 r 1.", ["How many 4s in 17? 4.", "4 × 4 = 16. 1 remaining.", "Write 4 1/4."],
          "“Numerator ÷ denominator.”", "“17 ÷ 4 = 4 remainder 1.”", "Say the division aloud first.", "Use the multiplication chart, column 4.",
          "Writing 4 1/17. Response: “The remainder goes on top. The denominator stays 4.”", [MF(17, 4), {"k": "multchart", "col": 4}],
          words=["divide", "remainder"], tell="“The remainder is the numerator. The denominator stays.”"),
        Q("In this problem we convert 23/7 and 19/9.", "★★ Divide each numerator by its denominator.", ["23 ÷ 7 = 3 r 2: 3 2/7.", "19 ÷ 9 = 2 r 1: 2 1/9."],
          "“How many groups of 7 in 23?”", "“23/7 = ___.”", "Read each fraction aloud.", "Use the multiplication chart.",
          "Writing 3 2/23. Response: “The denominator stays 7.”", [MF(23, 7), MF(19, 9), {"k": "multchart", "col": 7}],
          words=["divide", "denominator"], tell="“Check: is the remainder less than the denominator?”"),
        Q("In this problem we find the fractions that are integers.", "★★ Remainder 0: an integer.", ["Divide each numerator.", "12 ÷ 4 = 3 r 0.", "20 ÷ 5 = 4 r 0.", "Circle 12/4 and 20/5."],
          "“Any parts remaining?”", "“___ is an integer because ___.”", "Forced choice per card.", "Group counters for each card.",
          "Circling 13/4. Response: “13 ÷ 4 = 3 r 1. Not an integer.”", [MF(12, 4), MF(20, 5)], words=["integer", "remainder"],
          tell="“An integer has no parts remaining.”"),
        Q("In this problem we check Tiny. Tiny says 26/6 = 3 8/6.", "★★★ The remaining parts must be fewer than 6.",
          ["8 sixths: make 1 more whole.", "3 + 1 = 4 wholes, 2 sixths remaining.", "Circle No. Write 4 2/6."],
          "“Can 8 sixths make another whole?”", "“Tiny is not correct. 26/6 = 4 2/6.”", "Frame: “Tiny is not correct because ___.”", "Group 8 sixth counters.",
          "Agreeing with Tiny. Response: “6 sixths make 1 whole. Regroup.”", [MF(26, 6), FB(6, 26)], words=["remainder", "whole"],
          tell="“Is the remainder less than the denominator?”", reveals="Checks the remainder is less than the denominator."),
        Q("In this problem we use 72/5 = 14 2/5 to convert.", "★★★ 1 more fifth, or 5 more fifths.", ["73/5: 1 more fifth: 14 3/5.", "77/5: 5 more fifths is 1 whole.", "14 2/5 + 1 = 15 2/5."],
          "“73/5 is 1 more fifth than 72/5.”", "“73/5 = 14 3/5.”", "Point to 72 and 73: “1 more”.", "Count on in fifths from 14 2/5.",
          "Writing 14 7/5. Response: “5 fifths make 1 whole. Regroup.”", [MF(73, 5), MF(77, 5)], words=["mixed number", "whole"],
          tell="“Use the fact. Count on in fifths.”", reveals="Uses a known fact; regroups past a whole."),
    ],
    "exit": [
        Q("In this problem we convert 11/4 to a mixed number.", "Group or divide; keep the denominator.", ["11 ÷ 4 = 2 r 3.", "Write 2 3/4."],
          "“Group or divide.”", "“11/4 = ___.”", "Read the fraction aloud.", "Allow fraction strips.",
          "Writing 2 3/11. Response: “The denominator stays 4.”", [MF(11, 4), FB(4, 11)], words=["mixed number", "denominator"],
          reveals="Converts and keeps the denominator: 2 3/4."),
        Q("In this problem we check if 24/6 is an integer.", "Remainder 0: an integer.", ["24 ÷ 6 = 4 r 0.", "No parts remaining.", "Circle Yes."],
          "“Any parts remaining?”", "“24/6 is an integer because ___.”", "Frame: “It is an integer because ___.”", "Allow counters.",
          "Circling No. Response: “24 ÷ 6 = 4 with 0 remaining.”", [MF(24, 6), CT(24, 6)], words=["integer", "remainder"],
          reveals="Checks the remainder is 0: 24/6 = 4."),
    ],
})
