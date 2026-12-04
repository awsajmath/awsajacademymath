# New Grade 4 warm-ups. Each row: (domain, low=(q, a, slide), high=(q, a, slide)) or (domain, "KEEP").
# q strings are written into f-strings in the defs files, so {SBOX}, {BOX}, {choices(...)}, {lines(1)} stay literal here.
B = '<p class="big">'
E = '</p>'
SB = '{SBOX}'


def eq(expr, ans):
    """a one-line calculation with a small answer box."""
    return (f'{B}{expr} = {SB}{E}', ans, f'{expr} = ___')


def fe(expr, ans):
    """a wordy one-line calculation in a frame (normal size text)."""
    return (f'<p class="frame">{expr} = {SB}{E}', ans, f'{expr} = ___')


def tb(text, ans, unit='', slide=None):
    """a short line of text, then a big answer box (with a unit)."""
    u = unit if unit == '¢' else (f' {unit}' if unit else '')
    return (f'{text}{B}{SB}{u}{E}', ans, slide or f'{text} ___{u}')


def ch(text, opts, ans, slide=None):
    return (text + '{choices(' + repr(opts).replace("'", '"') + ')}', ans, slide or text)


def yn(text, ans, slide=None, fn='choices(["Yes", "No"])'):
    return (text + '{' + fn + '}', ans, slide or text)


def ln(text, ans, slide=None):
    return (text + '{lines(1)}', ans, slide or text)


def cmpq(a, b, ans):
    return (f'Write &lt;, &gt; or =.{B}{a} ◯ {b}{E}', ans, f'Write <, > or =: {a} ○ {b}')


SPEC = {}

SPEC["g4_find_emergent_features.py"] = dict(
    rotate="fractions, money, shapes, measure",
    tier2="Read the ★ questions aloud. Have play coins for the money row.",
    rows=[
        ("Fractions", tb("8 equal slices. 3 are eaten. What fraction is eaten?", "3/8"),
                      tb("10 equal slices. 4 are eaten. What fraction is left?", "6/10")),
        ("Money", tb("2 quarters + 3 dimes =", "80¢", "¢", "2 quarters + 3 dimes = ___¢"),
                  tb("Pay $1 for a 65¢ pen. How much change?", "35¢", "¢")),
        ("Shapes", tb("Sides in all: 1 triangle and 1 square.", "7"),
                   tb("Vertices in all: 2 pentagons and 1 hexagon.", "16 (5 + 5 + 6)")),
        ("Measure", tb("A rectangle is 7 cm by 5 cm. Perimeter =", "24 cm", "cm"),
                    tb("A triangle has sides of 13 cm, 9 cm and 9 cm. Perimeter =", "31 cm", "cm")),
    ])

SPEC["g4_follow_rule_extend_number_pattern.py"] = dict(
    rotate="place value, fractions, measure, time",
    tier2="Read the ★ questions aloud. Have a place value chart and a clock ready.",
    rows=[
        ("Place value", tb("The value of the 7 in 5,742 is", "700"),
                        tb("The value of the 4 in 346,018 is", "40,000")),
        ("Fractions", (f'{B}1/2 = {SB}/4{E}', "2 (2/4)", "1/2 = ___/4"),
                      (f'{B}2/3 = {SB}/6{E}', "4 (4/6)", "2/3 = ___/6")),
        ("Measure", tb("A rectangle is 6 cm by 4 cm. Perimeter =", "20 cm", "cm"),
                    tb("A rectangle is 15 m by 9 m. Perimeter =", "48 m", "m")),
        ("Time", tb("Write quarter past 7 in digits.", "7:15"),
                 tb("Write quarter to 9 in digits.", "8:45")),
    ])

SPEC["g4_multiples_of_10_100_1000.py"] = dict(
    rotate="fractions, time, shapes, money",
    tier2="Read the ★ questions aloud. Have play coins and a clock ready.",
    rows=[
        ("Fractions", tb("How many fifths make 1 whole?", "5"),
                      tb("How many thirds make 2 wholes?", "6")),
        ("Time", tb("The bus leaves at 7:25. The trip is 30 minutes. It arrives at", "7:55"),
                 tb("The bus leaves at 2:45 p.m. The trip is 40 minutes. It arrives at", "3:25 p.m.")),
        ("Shapes", ln("Which shape has 6 sides?", "hexagon"),
                   yn("Is every square a rectangle?", "Yes: a square has 4 square corners", fn="yes_no()")),
        ("Money", tb("3 quarters + 3 pennies =", "78¢", "¢", "3 quarters + 3 pennies = ___¢"),
                  ln("Make 60¢ with exactly 3 coins. Which coins?", "2 quarters and 1 dime")),
    ])

SPEC["g4_prime_numbers.py"] = dict(
    rotate="place value, measure, add, money",
    tier2="Read the ★ questions aloud. Have play coins for the money row.",
    rows=[
        ("Place value", tb("Round 6,850 to the nearest thousand.", "7,000"),
                        tb("Round 749,600 to the nearest 100,000.", "700,000")),
        ("Measure", tb("A rectangle is 4 cm by 5 cm. Perimeter =", "18 cm", "cm"),
                    tb("A fence goes around a garden 12 m by 8 m. How long is the fence?", "40 m", "m")),
        ("Add", "KEEP"),
        ("Money", tb("3 quarters + 2 nickels =", "85¢", "¢", "3 quarters + 2 nickels = ___¢"),
                  tb("Pay $1 for a 45¢ juice. How much change?", "55¢", "¢")),
    ])

SPEC["g4_extend_growing_shape_patterns.py"] = dict(
    rotate="place value, fractions, time, money",
    tier2="Read the ★ questions aloud. Have real coins for the money row.",
    rows=[
        ("Place value", tb("Write in digits: three thousand, two hundred six.", "3,206"),
                        tb("Write in digits: forty thousand, seventy-five.", "40,075")),
        ("Fractions", ch("Circle the smallest fraction.", ["1/2", "1/8", "1/4"], "1/8", "Which is the smallest: 1/2, 1/8 or 1/4?"),
                      ch("Circle the smallest fraction.", ["2/3", "2/9", "2/5"], "2/9", "Which is the smallest: 2/3, 2/9 or 2/5?")),
        ("Time", tb("What time is 25 minutes after 6:30?", "6:55"),
                 tb("What time is 45 minutes after 6:30?", "7:15")),
        ("Money", tb("Make 50¢ with the fewest coins. How many coins?", "2 (2 quarters)"),
                  tb("Make 85¢ with the fewest coins. How many coins?", "4 (3 quarters and 1 dime)")),
    ])

SPEC["g4_find_missing_numbers.py"] = dict(
    rotate="fractions, shapes, measure, place value",
    tier2="Read the ★ questions aloud. Allow a place value chart.",
    rows=[
        ("Fractions", cmpq("1/3", "1/5", "1/3 > 1/5"),
                      cmpq("2/4", "1/2", "2/4 = 1/2")),
        ("Shapes", yn("A shape has 5 sides. Is it a quadrilateral?", "No: a quadrilateral has 4 sides", fn="yes_no()"),
                   yn("Is a square a rhombus?", "Yes: it has 4 equal sides", fn="yes_no()")),
        ("Measure", tb("A triangle has sides of 5 cm, 7 cm and 8 cm. Perimeter =", "20 cm", "cm"),
                    tb("A rectangle is 13 cm by 6 cm. Perimeter =", "38 cm", "cm")),
        ("Place value", "KEEP"),
    ])

SPEC["g4_multiplicative_comparison_times_as_many.py"] = dict(
    rotate="fractions, add, place value, money",
    tier2="Read the ★ questions aloud. Allow base 10 blocks and play coins.",
    rows=[
        ("Fractions", tb("A ribbon is cut into 6 equal parts. What fraction is 1 part?", "1/6"),
                      ch("Which is equal to 2 wholes?", ["2/4", "8/4", "4/8"], "8/4", "Which is equal to 2 wholes: 2/4, 8/4 or 4/8?")),
        ("Add", eq("428 + 315", "743"), "KEEP_HIGH"),
        ("Place value", "KEEP"),
        ("Money", tb("4 dimes + 3 nickels =", "55¢", "¢", "4 dimes + 3 nickels = ___¢"),
                  tb("A snack is 80¢. You have 2 quarters. How much more do you need?", "30¢", "¢")),
    ])

SPEC["g4_multiplicative_comparison_word_problems.py"] = dict(
    rotate="place value, fractions, time, subtract",
    tier2="Read the ★ questions aloud. Allow a place value chart and a clock.",
    rows=[
        ("Place value", eq("5,000 + 300 + 8", "5,308"),
                        fe("60,000 + 4,000 + 70 + 2", "64,072")),
        ("Fractions", ch("Which fraction is equal to 1 whole?", ["3/4", "4/4", "1/4"], "4/4", "Which fraction is equal to 1 whole: 3/4, 4/4 or 1/4?"),
                      cmpq("5/8", "5/6", "5/8 < 5/6")),
        ("Time", tb("What time is 15 minutes before 9:00?", "8:45"),
                 tb("What time is 35 minutes before 1:10?", "12:35")),
        ("Subtract", eq("524 − 186", "338"), eq("6,003 − 2,457", "3,546")),
    ])

SPEC["g4_solve_problems_multiplication.py"] = dict(
    rotate="fractions, time, money, add",
    tier2="Read the ★ questions aloud. Have play coins and a clock ready.",
    rows=[
        ("Fractions", ch("Circle the smaller fraction.", ["1/3", "1/10"], "1/10", "Which is smaller: 1/3 or 1/10?"),
                      (f'{B}4/6 = {SB}/3{E}', "2 (2/3)", "4/6 = ___/3")),
        ("Time", tb("Ali reads from 5:05 for 40 minutes. Ali stops at", "5:45"),
                 tb("Ali reads from 5:50 to 6:25. How many minutes?", "35", "minutes")),
        ("Money", yn("Is 3 quarters more than 8 dimes?", "No: 75¢ is less than 80¢"),
                  yn("Is 7 dimes more than 13 nickels?", "Yes: 70¢ is more than 65¢")),
        ("Add", "KEEP"),
    ])

SPEC["g4_divide_interpret_remainder.py"] = dict(
    rotate="place value, measure, money, subtract",
    tier2="Read the ★ questions aloud. Have play coins and a place value chart ready.",
    rows=[
        ("Place value", fe("100 less than 3,025", "2,925"),
                        fe("100,000 less than 1,000,000", "900,000")),
        ("Measure", tb("A rectangle is 8 cm by 6 cm. Perimeter =", "28 cm", "cm"),
                    tb("A field is 45 m by 30 m. Perimeter =", "150 m", "m")),
        ("Money", tb("3 quarters + 4 nickels =", "95¢", "¢", "3 quarters + 4 nickels = ___¢"),
                  yn("Is 11 dimes more than 4 quarters?", "Yes: 110¢ is more than 100¢", fn="yes_no()")),
        ("Subtract", eq("800 − 345", "455"), eq("7,200 − 3,456", "3,744")),
    ])

SPEC["g4_equivalent_non_unit_fraction.py"] = dict(
    rotate="place value, time, money, add",
    tier2="Read the ★ questions aloud. Allow a place value chart and play coins.",
    rows=[
        ("Place value", (f'<p class="frame">4,630 = 4,000 + {SB} + 30{E}', "600", "4,630 = 4,000 + ___ + 30"),
                        (f'<p class="frame">507,040 = 500,000 + {SB} + 40{E}', "7,000", "507,040 = 500,000 + ___ + 40")),
        ("Time", tb("Science starts at 9:15 and ends at 9:55. How many minutes?", "40", "minutes"),
                 tb("Science lasts 45 minutes. It ends at 10:10. It started at", "9:25")),
        ("Money", (f'<p class="frame">248¢ = ${SB} and {SB}¢{E}', "$2 and 48¢", "248¢ = $___ and ___¢"),
                  (f'{B}$3 and 5¢ = {SB}¢{E}', "305¢", "$3 and 5¢ = ___¢")),
        ("Add", eq("456 + 378", "834"), eq("4,567 + 3,688", "8,255")),
    ])

SPEC["g4_equivalent_unit_fraction.py"] = dict(
    rotate="place value, measure, shapes, subtract",
    tier2="Read the ★ questions aloud. Allow a place value chart.",
    rows=[
        ("Place value", cmpq("3,409", "3,490", "3,409 < 3,490"),
                        cmpq("207,815", "270,158", "207,815 < 270,158")),
        ("Measure", tb("A triangle has sides of 9 cm, 6 cm and 6 cm. Perimeter =", "21 cm", "cm"),
                    tb("A rectangle is 25 m by 12 m. Perimeter =", "74 m", "m")),
        ("Shapes", ln("I have 5 sides. What am I?", "a pentagon"),
                   ln("I have 4 square corners. My sides are not all equal. What am I?", "a rectangle")),
        ("Subtract", eq("732 − 458", "274"), eq("9,000 − 6,725", "2,275")),
    ])

SPEC["g4_solve_problems_mult_div.py"] = dict(
    rotate="fractions, time, shapes, subtract",
    tier2="Read the ★ questions aloud. Have a clock ready for the time row.",
    rows=[
        ("Fractions", tb("5 equal parts. 3 are shaded. What fraction is not shaded?", "2/5"),
                      cmpq("3/3", "6/6", "3/3 = 6/6 (both are 1 whole)")),
        ("Time", tb("It is 11:50. Prayer is at 12:05. How many minutes to wait?", "15", "minutes"),
                 tb("It is 11:38. Prayer is at 12:05. How many minutes to wait?", "27", "minutes")),
        ("Shapes", yn("Is a triangle a quadrilateral?", "No: a triangle has 3 sides"),
                   yn("A shape has 4 sides. Is it always a rectangle?", "No: for example a rhombus or a trapezoid")),
        ("Subtract", eq("913 − 467", "446"), eq("7,005 − 2,368", "4,637")),
    ])

SPEC["g4_convert_improper_to_mixed.py"] = dict(
    rotate="place value, money, shapes, add",
    tier2="Read the ★ questions aloud. Have play coins for the money row.",
    rows=[
        ("Place value", tb("How many tens are in 450?", "45"),
                        tb("How many hundreds are in 36,200?", "362")),
        ("Money", tb("2 quarters + 2 dimes + 2 pennies =", "72¢", "¢", "2 quarters + 2 dimes + 2 pennies = ___¢"),
                  tb("You have 90¢. You buy a 35¢ pencil and a 40¢ eraser. How much is left?", "15¢", "¢")),
        ("Shapes", tb("Sides in all: 1 square and 1 pentagon.", "9 (4 + 5)"),
                   tb("Sides in all: 3 triangles and 1 octagon.", "17 (3 + 3 + 3 + 8)")),
        ("Add", eq("589 + 236", "825"), eq("3,749 + 4,659", "8,408")),
    ])

SPEC["g4_convert_mixed_to_improper.py"] = dict(
    rotate="place value, time, measure, add",
    tier2="Read the ★ questions aloud. Have a clock and a ruler ready.",
    rows=[
        ("Place value", tb("Round 3,749 to the nearest ten.", "3,750"),
                        tb("Round 45,962 to the nearest hundred.", "46,000")),
        ("Time", tb("Swim class is from 4:25 to 4:58. How many minutes?", "33", "minutes"),
                 tb("Swim class is from 4:48 to 5:25. How many minutes?", "37", "minutes")),
        ("Measure", tb("A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil?", "8 cm", "cm"),
                    tb("A ribbon is 1 m long. Cut off 35 cm. How much is left?", "65 cm", "cm")),
        ("Add", eq("645 + 289", "934"), eq("3,764 + 4,587", "8,351")),
    ])

SPEC["g4_recognise_equivalent_fractions.py"] = dict(
    rotate="time, measure, shapes, money",
    tier2="Read the ★ questions aloud. Have a clock, a cube and play coins ready.",
    rows=[
        ("Time", tb("It is 8:40. What time will it be in 20 minutes?", "9:00"),
                 tb("It is 8:47. What time will it be in 25 minutes?", "9:12")),
        ("Measure", tb("A rectangle is 8 cm by 3 cm. Perimeter =", "22 cm", "cm"),
                    tb("A square has sides of 11 m. Perimeter =", "44 m", "m")),
        ("Shapes", tb("How many faces does a cube have?", "6"),
                   tb("How many faces does a square pyramid have?", "5")),
        ("Money", ch("Ali has 3 dimes. Sara has 5 nickels. Who has more money?", ["Ali", "Sara"], "Ali (30¢ is more than 25¢)"),
                  ch("Ali has 6 dimes. Sara has 2 quarters and 3 nickels. Who has more money?", ["Ali", "Sara"], "Sara (65¢ is more than 60¢)")),
    ])

SPEC["g4_add_subtract_fractions_same_denominator.py"] = dict(
    rotate="place value, multiply and divide, time, money",
    tier2="Read the ★ questions aloud. Have a clock and play coins ready.",
    rows=[
        ("Place value", tb("Which number is halfway between 4,000 and 5,000?", "4,500"),
                        tb("Which number is halfway between 60,000 and 70,000?", "65,000")),
        ("Multiply and divide", eq("23 × 4", "92"), eq("1,206 × 7", "8,442")),
        ("Time", tb("A game starts at 3:20 and ends at 3:55. How many minutes?", "35", "minutes"),
                 tb("A game starts at 3:35 and ends at 4:20. How many minutes?", "45", "minutes")),
        ("Money", tb("1 quarter + 1 dime + 1 nickel + 1 penny =", "41¢", "¢", "1 quarter + 1 dime + 1 nickel + 1 penny = ___¢"),
                  tb("Water is 35¢. Buy 2. Pay with $1. How much change?", "30¢", "¢")),
    ])

SPEC["g4_compare_fractions_less_than_1.py"] = dict(
    rotate="place value, time, measure, shapes",
    tier2="Read the ★ questions aloud. Have a clock ready for the time row.",
    rows=[
        ("Place value", fe("1,000 more than 6,450", "7,450"),
                        fe("10,000 more than 395,200", "405,200")),
        ("Time", tb("Break starts at 10:15. It lasts 20 minutes. It ends at", "10:35"),
                 tb("The lesson starts at 11:40. It lasts 50 minutes. It ends at", "12:30")),
        ("Measure", tb("A rectangle is 9 cm by 4 cm. Perimeter =", "26 cm", "cm"),
                    tb("A rectangle has a perimeter of 30 cm. It is 10 cm long. How wide is it?", "5 cm", "cm")),
        ("Shapes", ln("Name a shape with 8 sides.", "an octagon"),
                   yn("A rhombus has 4 equal sides. Is every rhombus a square?", "No: its corners may not be square corners")),
    ])

SPEC["g4_compare_order_fractions_greater_than_1.py"] = dict(
    rotate="time, add, measure, shapes",
    tier2="Read the ★ questions aloud. Have a clock ready for the time row.",
    rows=[
        ("Time", tb("Football practice is 1 hour. It starts at 3:30. It ends at", "4:30"),
                 tb("Football practice is 1 hour 15 minutes. It starts at 3:50. It ends at", "5:05")),
        ("Add", eq("278 + 564", "842"), eq("5,876 + 2,349", "8,225")),
        ("Measure", tb("A square has sides of 8 cm. Perimeter =", "32 cm", "cm"),
                    tb("A rectangle is 23 m by 17 m. Perimeter =", "80 m", "m")),
        ("Shapes", tb("How many vertices does a hexagon have?", "6"),
                   tb("Sides in all: 3 triangles and 2 pentagons.", "19 (9 + 10)")),
    ])

SPEC["g4_decompose_a_fraction.py"] = dict(
    rotate="place value, multiply and divide, measure, money",
    tier2="Read the ★ questions aloud. Have a place value chart and play coins ready.",
    rows=[
        ("Place value", tb("6 thousands, 4 hundreds and 9 ones =", "6,409"),
                        tb("3 ten thousands, 5 thousands and 2 tens =", "35,020")),
        ("Multiply and divide", eq("96 ÷ 4", "24"), eq("2,436 ÷ 6", "406")),
        ("Measure", tb("A triangle has 3 equal sides of 7 cm. Perimeter =", "21 cm", "cm"),
                    tb("A rectangle is 18 cm by 12 cm. Perimeter =", "60 cm", "cm")),
        ("Money", tb("5 dimes + 6 nickels =", "80¢", "¢", "5 dimes + 6 nickels = ___¢"),
                  tb("Pay $1 for a 38¢ pencil. How much change?", "62¢", "¢")),
    ])

SPEC["g4_order_fractions_less_than_1.py"] = dict(
    rotate="place value, money, shapes, subtract",
    tier2="Read the ★ questions aloud. Have play money for the money row.",
    rows=[
        ("Place value", tb("How many hundreds are in 2,400?", "24"),
                        tb("How many thousands are in 53,000?", "53")),
        ("Money", (f'A $5 bill, a $1 bill and 3 dimes.{B}${SB} and {SB}¢{E}', "$6 and 30¢", "A $5 bill, a $1 bill and 3 dimes = $___ and ___¢"),
                  (f'A book is $6 and 40¢. Pay with $10. How much change?{B}${SB} and {SB}¢{E}', "$3 and 60¢", "A book is $6 and 40¢. Pay with $10. How much change? $___ and ___¢")),
        ("Shapes", tb("How many vertices does an octagon have?", "8"),
                   tb("Sides in all: 4 squares and 2 triangles.", "22 (16 + 6)")),
        ("Subtract", eq("621 − 354", "267"), eq("9,040 − 5,186", "3,854")),
    ])
