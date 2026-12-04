"""Apply the Grade 5 warm-up fixes to the defs files. Run with the defs folder as argv[1]."""
import sys, re, os

D = sys.argv[1]
AOR = 'choices(["acute", "right", "obtuse"])'

def big(expr):           # one-line big equation, expr uses BOX
    return f'<p class="big">{expr}</p>'

def S(q, a, slide):
    return (q, a, slide)

def angle_type(deg):
    return S(f'Is a {deg}° angle acute, right or obtuse?{{{AOR}}}', None, f'Is a {deg}° angle acute, right or obtuse?')

def ch(text, opts):
    return '%s{choices(%s)}' % (text, "[" + ", ".join(f'"{o}"' for o in opts) + "]")

KEEP = "KEEP"
SPEC = {}

SPEC["g5_multiply_decimals_by_decimals.py"] = dict(
    domains=["Fractions", "Measurement", "Geometry", "Time"],
    rotate="fractions, measurement, geometry, time",
    tier2="Read the ★ questions aloud. Allow fraction strips and a clock.",
    rows=[
        (S(big("¾ = {BOX} eighths"), "6", "¾ = ___ eighths"),
         S(big("⅔ = {BOX} twelfths"), "8", "⅔ = ___ twelfths")),
        (S(big("4 m = {BOX} cm"), "400", "4 m = ___ cm"),
         S(big("3 km 250 m = {BOX} m"), "3,250", "3 km 250 m = ___ m")),
        (S(ch("Is a 120° angle acute, right or obtuse?", ["acute", "right", "obtuse"]), "obtuse (more than 90°)", "Is a 120° angle acute, right or obtuse?"),
         S('Angles on a straight line add to 180°.' + big("65° + {BOX}° = 180°"), "115°", "Angles on a straight line add to 180°. 65° + ___° = 180°")),
        (S(big("3 hours = {BOX} minutes"), "180", "3 hours = ___ minutes"),
         S('<p class="frame">150 minutes = {SBOX} hours {SBOX} minutes</p>', "2 hours 30 minutes", "150 minutes = ___ hours ___ minutes")),
    ])

SPEC["g5_divide_decimals_by_integers.py"] = dict(
    domains=["Fractions", "Measurement", "Geometry", "Patterns"],
    rotate="fractions, measurement, geometry, number patterns",
    tier2="Read the ★ questions aloud. Allow fraction strips and a number line.",
    rows=[
        (S(ch("Circle the bigger fraction.", ["⅜", "⅝"]), "⅝", "Which is bigger: ⅜ or ⅝?"),
         S(ch("Circle the bigger fraction.", ["⅔", "¾"]), "¾ (it is ¼ from 1; ⅔ is ⅓ from 1)", "Which is bigger: ⅔ or ¾?")),
        (S(big("6 kg = {BOX} g"), "6,000", "6 kg = ___ g"),
         S('<p class="frame">4,500 g = {SBOX} kg {SBOX} g</p>', "4 kg 500 g", "4,500 g = ___ kg ___ g")),
        (S('How many lines of symmetry does a rectangle have?' + big("{BOX}"), "2", "How many lines of symmetry does a rectangle have?"),
         S('How many lines of symmetry does a regular hexagon have?' + big("{BOX}"), "6", "How many lines of symmetry does a regular hexagon have?")),
        (S('Rule: add 25.' + big("40, 65, 90, {BOX}"), "115", "Rule: add 25. 40, 65, 90, ___"),
         S('Rule: subtract 15.' + big("200, 185, 170, {SBOX}, {SBOX}"), "155, 140", "Rule: subtract 15. 200, 185, 170, ___, ___")),
    ])

SPEC["g5_divide_by_a_decimal.py"] = dict(
    domains=["Fractions", "Measurement", "Time", "Geometry"],
    rotate="fractions, measurement, time, geometry",
    tier2="Read the ★ questions aloud. Allow fraction strips and a clock.",
    rows=[
        (S(big("⅖ + ⅕ = {BOX}"), "⅗", "⅖ + ⅕ = ___"),
         S(big("2 − ⅗ = {BOX}"), "1⅖", "2 − ⅗ = ___")),
        (S(big("5 feet = {BOX} inches"), "60", "5 feet = ___ inches"),
         S(big("2 yards 1 foot = {BOX} feet"), "7", "2 yards 1 foot = ___ feet")),
        (S('Break starts at 10:15. It lasts 20 minutes.' + big("It ends at {BOX}"), "10:35", "Break starts at 10:15. It lasts 20 minutes. It ends at ___"),
         S('A bus leaves at 8:40. The trip takes 1 hour 35 minutes.' + big("It arrives at {BOX}"), "10:15", "A bus leaves at 8:40. The trip takes 1 hour 35 minutes. It arrives at ___")),
        (S('How many right angles make a full turn?' + big("{BOX}"), "4", "How many right angles make a full turn?"),
         S(big("A ¾ turn = {BOX}°"), "270°", "A ¾ turn = ___°")),
    ])

SPEC["g5_multiply_and_divide_decimals_in_context.py"] = dict(
    domains=["Fractions", "Geometry", "Time", "Patterns"],
    rotate="fractions, geometry, time, number patterns",
    point="Warm-up is review, not new learning. Students choose one side.",
    tier2="Read the ★ questions aloud. Allow fraction strips and a clock.",
    warm_p="Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, geometry, time, number patterns.",
    rows=[
        (S(big("1¾ = {BOX} quarters"), "7", "1¾ = ___ quarters"),
         S(big("2⅗ = {BOX} fifths"), "13", "2⅗ = ___ fifths")),
        (S(ch("What is a shape with 8 sides called?", ["hexagon", "octagon", "pentagon"]), "octagon", "What is a shape with 8 sides called: hexagon, octagon or pentagon?"),
         S(ch("Which shape has 4 equal sides but no right angles?", ["square", "rhombus", "rectangle"]), "rhombus", "Which shape has 4 equal sides but no right angles: square, rhombus or rectangle?")),
        (S('School starts at 7:30 and ends at 2:30. How many hours?' + big("{BOX} hours"), "7", "School starts at 7:30 and ends at 2:30. How many hours?"),
         S('A film starts at 4:50 and ends at 6:25. How long is it?<p class="frame">{SBOX} hour {SBOX} minutes</p>', "1 hour 35 minutes", "A film starts at 4:50 and ends at 6:25. How long is it?")),
        (S('Rule: add 9.' + big("7, 16, 25, {BOX}"), "34", "Rule: add 9. 7, 16, 25, ___"),
         S('What comes next?' + big("5, 12, 19, 26, {BOX}"), "33 (add 7)", "What comes next? 5, 12, 19, 26, ___")),
    ])

SPEC["g5_factors.py"] = dict(
    domains=["Place value", "Add", "Fractions", "Measurement"],
    rotate="place value, add and subtract, fractions, measurement",
    tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.",
    rows=[
        ((KEEP, 3, "low"),
         S('<p class="frame">5,649 rounded to the nearest 100 is {SBOX}</p>', "5,600", "Round 5,649 to the nearest 100.")),
        (S(big("5,316 + 2,450 = {BOX}"), "7,766", "5,316 + 2,450 = ___"),
         S(big("8,003 − 2,465 = {BOX}"), "5,538", "8,003 − 2,465 = ___")),
        (S(big("⅝ + {BOX} = 1"), "⅜", "⅝ + ___ = 1"),
         S(big("3 − 1⅛ = {BOX}"), "1⅞", "3 − 1⅛ = ___")),
        (S(big("3 L = {BOX} mL"), "3,000", "3 L = ___ mL"),
         S(big("1 L − 350 mL = {BOX} mL"), "650", "1 L − 350 mL = ___ mL")),
    ])

SPEC["g5_common_factors.py"] = dict(
    domains=["Place value", "Decimals", "Fractions", "Geometry"],
    rotate="place value, decimals, fractions, geometry",
    tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.",
    rows=[
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
        (S(big("2.4 + 1.5 = {BOX}"), "3.9", "2.4 + 1.5 = ___"),
         S(big("6 − 2.35 = {BOX}"), "3.65", "6 − 2.35 = ___")),
        (S(ch("Circle the bigger fraction.", ["⅖", "⅘"]), "⅘", "Which is bigger: ⅖ or ⅘?"),
         S(ch("Circle the bigger fraction.", ["⅚", "⅘"]), "⅚ (it is ⅙ from 1; ⅘ is ⅕ from 1)", "Which is bigger: ⅚ or ⅘?")),
        (S(ch("Is a 35° angle acute, right or obtuse?", ["acute", "right", "obtuse"]), "acute (less than 90°)", "Is a 35° angle acute, right or obtuse?"),
         S('Angles around a point add to 360°.' + big("90° + 90° + 110° + {BOX}° = 360°"), "70°", "Angles around a point add to 360°. 90° + 90° + 110° + ___° = 360°")),
    ])

SPEC["g5_common_multiples.py"] = dict(
    domains=["Place value", "Add", "Fractions", "Time"],
    rotate="place value, add and subtract, fractions, time",
    tier2="Read the ★ questions aloud. Allow a number line and a clock.",
    rows=[
        (S('<p class="frame">4,683 rounded to the nearest 10 is {SBOX}</p>', "4,680", "Round 4,683 to the nearest 10."),
         (KEEP, 3, "high")),
        (S(big("6,850 − 2,400 = {BOX}"), "4,450", "6,850 − 2,400 = ___"),
         S(big("24,350 + 18,775 = {BOX}"), "43,125", "24,350 + 18,775 = ___")),
        (S(big("⅗ − ⅖ = {BOX}"), "⅕", "⅗ − ⅖ = ___"),
         S(big("1⅗ + ⅘ = {BOX}"), "2⅖", "1⅗ + ⅘ = ___")),
        (S('<p class="frame">90 minutes = {SBOX} hour {SBOX} minutes</p>', "1 hour 30 minutes", "90 minutes = ___ hour ___ minutes"),
         S('Lunch is at 11:45. It is now 10:58. How many minutes until lunch?' + big("{BOX} minutes"), "47", "Lunch is at 11:45. It is now 10:58. How many minutes until lunch?")),
    ])

SPEC["g5_mental_calculations_and_estimation.py"] = dict(
    domains=["Fractions", "Measurement", "Geometry", "Time"],
    rotate="fractions, measurement, geometry, time",
    tier2="Read the ★ questions aloud. Allow fraction strips and a clock.",
    rows=[
        (S(big("2½ = {BOX} halves"), "5", "2½ = ___ halves"),
         S(big("3⅜ = {BOX} eighths"), "27", "3⅜ = ___ eighths")),
        (S(big("2 m 45 cm = {BOX} cm"), "245", "2 m 45 cm = ___ cm"),
         S('<p class="frame">1,250 m = {SBOX} km {SBOX} m</p>', "1 km 250 m", "1,250 m = ___ km ___ m")),
        (S(ch("Lines that meet at a right angle are parallel or perpendicular?", ["parallel", "perpendicular"]), "perpendicular", "Lines that meet at a right angle are parallel or perpendicular?"),
         S('How many pairs of parallel sides does a rectangle have?' + big("{BOX}"), "2", "How many pairs of parallel sides does a rectangle have?")),
        (S(big("5 minutes = {BOX} seconds"), "300", "5 minutes = ___ seconds"),
         S(big("2 days 6 hours = {BOX} hours"), "54", "2 days 6 hours = ___ hours")),
    ])

SPEC["g5_rules_of_divisibility.py"] = dict(
    domains=["Decimals", "Fractions", "Measurement", "Geometry"],
    rotate="decimals, fractions, measurement, geometry",
    tier2="Read the ★ questions aloud. Allow a place value chart and fraction strips.",
    rows=[
        (S('<p class="frame">4.68 rounded to the nearest tenth is {SBOX}</p>', "4.7", "Round 4.68 to the nearest tenth."),
         S('<p class="frame">12.349 rounded to the nearest hundredth is {SBOX}</p>', "12.35", "Round 12.349 to the nearest hundredth.")),
        (S(big("1 − ⅖ = {BOX}"), "⅗", "1 − ⅖ = ___"),
         S(big("4 − 2⅜ = {BOX}"), "1⅝", "4 − 2⅜ = ___")),
        (S('A rectangle is 8 cm long and 3 cm wide.' + big("Perimeter = {BOX} cm"), "22", "A rectangle is 8 cm long and 3 cm wide. Perimeter = ___ cm"),
         S('A rectangle has a perimeter of 30 cm. It is 9 cm long.' + big("Width = {BOX} cm"), "6", "A rectangle has a perimeter of 30 cm. It is 9 cm long. Width = ___ cm")),
        (S(ch("Is a 150° angle acute, right or obtuse?", ["acute", "right", "obtuse"]), "obtuse (more than 90°)", "Is a 150° angle acute, right or obtuse?"),
         S('Angles on a straight line add to 180°.' + big("48° + {BOX}° = 180°"), "132°", "Angles on a straight line add to 180°. 48° + ___° = 180°")),
    ])

SPEC["g5_primes_to_100.py"] = dict(
    domains=["Add", "Decimals", "Fractions", "Time"],
    rotate="add and subtract, decimals, fractions, time",
    tier2="Read the ★ questions aloud. Allow a place value chart and a clock.",
    rows=[
        (S(big("3,240 + 1,350 = {BOX}"), "4,590", "3,240 + 1,350 = ___"),
         (KEEP, 3, "high")),
        (S(ch("Circle the bigger number.", ["0.7", "0.65"]), "0.7 (0.70 > 0.65)", "Which is bigger: 0.7 or 0.65?"),
         S(ch("Circle the smallest number.", ["0.5", "0.45", "0.405"]), "0.405", "Which is smallest: 0.5, 0.45 or 0.405?")),
        (S(big("3 × ⅕ = {BOX}"), "⅗", "3 × ⅕ = ___"),
         S(big("5 × ⅔ = {BOX}"), "3⅓ (10 thirds)", "5 × ⅔ = ___")),
        (S('Break starts at 9:50. It lasts 25 minutes.' + big("It ends at {BOX}"), "10:15", "Break starts at 9:50. It lasts 25 minutes. It ends at ___"),
         S('A trip leaves at 7:35 and takes 2 hours 50 minutes.' + big("It arrives at {BOX}"), "10:25", "A trip leaves at 7:35 and takes 2 hours 50 minutes. It arrives at ___")),
    ])

# ---- W11 to W13: replace only the rows that fail
SPEC["g5_solve_multi_step_problems.py"] = dict(
    domains=["Number", "Add", "Geometry", "Fractions"],
    rotate="number, add and subtract, geometry, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S(ch("Is an 89° angle acute, right or obtuse?", ["acute", "right", "obtuse"]), "acute (less than 90°)", "Is an 89° angle acute, right or obtuse?"),
         S('Two angles make a right angle.' + big("34° + {BOX}° = 90°"), "56°", "Two angles make a right angle. 34° + ___° = 90°")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_order_of_operations.py"] = dict(
    domains=["Number", "Add", "Measurement", "Fractions"],
    rotate="number, add and subtract, measurement, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S(big("6 m = {BOX} cm"), "600", "6 m = ___ cm"),
         S(big("2 km 80 m = {BOX} m"), "2,080", "2 km 80 m = ___ m")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_evaluate_expressions_brackets.py"] = dict(
    domains=["Number", "Add", "Geometry", "Fractions"],
    rotate="number, add and subtract, geometry, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S('How many lines of symmetry does a square have?' + big("{BOX}"), "4", "How many lines of symmetry does a square have?"),
         S('How many lines of symmetry does a regular octagon have?' + big("{BOX}"), "8", "How many lines of symmetry does a regular octagon have?")),
        ((KEEP, 3, "low"),
         S(big("⅜ of 32 = {BOX}"), "12", "⅜ of 32 = ___")),
    ])

SPEC["g5_write_interpret_expressions.py"] = dict(
    domains=["Number", "Add", "Time", "Fractions"],
    rotate="number, add and subtract, time, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S('<p class="frame">2 hours 15 minutes = {SBOX} minutes</p>', "135", "2 hours 15 minutes = ___ minutes"),
         S('<p class="frame">400 seconds = {SBOX} minutes {SBOX} seconds</p>', "6 minutes 40 seconds", "400 seconds = ___ minutes ___ seconds")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_form_expressions.py"] = dict(
    domains=["Number", "Add", "Geometry", "Fractions"],
    rotate="number, add and subtract, geometry, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S(ch("A triangle has 3 equal sides. What type is it?", ["equilateral", "isosceles", "scalene"]), "equilateral", "A triangle has 3 equal sides. Is it equilateral, isosceles or scalene?"),
         S(ch("A triangle has a 110° angle. What type is it?", ["acute", "right", "obtuse"]), "obtuse (110° is more than 90°)", "A triangle has a 110° angle. Is it an acute, right or obtuse triangle?")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_1_step_function_machines.py"] = dict(
    domains=["Number", "Add", "Measurement", "Fractions"],
    rotate="number, add and subtract, measurement, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S(big("3 feet = {BOX} inches"), "36", "3 feet = ___ inches"),
         S(big("4 pounds = {BOX} ounces"), "64", "4 pounds = ___ ounces")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_2_step_function_machines.py"] = dict(
    domains=["Number", "Add", "Time", "Fractions"],
    rotate="number, add and subtract, time, fractions",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S('Practice starts at 3:20. It lasts 45 minutes.' + big("It ends at {BOX}"), "4:05", "Practice starts at 3:20. It lasts 45 minutes. It ends at ___"),
         S('A bus leaves at 6:45. The trip takes 2 hours 30 minutes.' + big("It arrives at {BOX}"), "9:15", "A bus leaves at 6:45. The trip takes 2 hours 30 minutes. It arrives at ___")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_generate_two_sequences.py"] = dict(
    domains=["Number", "Add", "Fractions", "Coordinates"],
    rotate="number, add and subtract, fractions, coordinates (yesterday)",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S(big("⅓ of 27 = {BOX}"), "9", "⅓ of 27 = ___"),
         S(big("⅝ of 40 = {BOX}"), "25", "⅝ of 40 = ___")),
        ((KEEP, 3, "low"), (KEEP, 3, "high")),
    ])

SPEC["g5_form_ordered_pairs.py"] = dict(
    domains=["Number", "Add", "Fractions", "Measurement"],
    rotate="number, add and subtract, fractions, measurement",
    tier2="Read the ★ questions aloud. Allow a number line and fraction strips.",
    rows=[
        ((KEEP, 0, "low"), (KEEP, 0, "high")),
        ((KEEP, 1, "low"), (KEEP, 1, "high")),
        (S(big("¼ of 36 = {BOX}"), "9", "¼ of 36 = ___"),
         S(big("⅚ of 42 = {BOX}"), "35", "⅚ of 42 = ___")),
        (S(big("5 L = {BOX} mL"), "5,000", "5 L = ___ mL"),
         S(big("2 L 400 mL = {BOX} mL"), "2,400", "2 L 400 mL = ___ mL")),
    ])


def side_src(t):
    q, a, slide = t
    assert "'" not in q and '"' not in a and '"' not in slide, t
    return f"q=f'{q}', a=\"{a}\", slide=\"{slide}\""


def apply(fn, spec):
    p = os.path.join(D, fn)
    s = open(p, encoding="utf-8").read()
    i = s.index('    warm=[\n'); j = s.index('\n    ],\n', i)
    old = s[i:j].split('\n')[1:]
    orig = [(old[2 * k], old[2 * k + 1]) for k in range(4)]
    out = ['    warm=[']
    for low, high in spec["rows"]:
        if low[0] == KEEP:
            out.append(orig[low[1]][0])
        else:
            out.append(f"        dict(low=dict({side_src(low)}),")
        if high[0] == KEEP:
            out.append(orig[high[1]][1])
        else:
            out.append(f"             high=dict({side_src(high)})),")
    s = s[:i] + '\n'.join(out) + s[j:]
    # domains
    s, n = re.subn(r'warm_domains=\[[^\]]*\]', 'warm_domains=' + repr(spec["domains"]).replace("'", '"'), s, count=1)
    assert n == 1, fn
    # guide Warm-up paragraph
    if "warm_p" in spec:
        s, n = re.subn(r'("Warm-up": """<h4>Warm-up</h4><p>)[^<]*(</p>""")', lambda m: m.group(1) + spec["warm_p"] + m.group(2), s, count=1)
    else:
        s, n = re.subn(r'(Rotate: )[^<]*(\.</p>""")', lambda m: m.group(1) + spec["rotate"] + m.group(2), s, count=1)
    assert n == 1, (fn, "rotate")
    # warm_guide
    if "tier2" in spec or "point" in spec:
        m = re.search(r'L\["warm_guide"\] = _gd\((.*?)\)\n', s, re.S)
        args = m.group(1)
        if "point" in spec:
            args = re.sub(r'point="[^"]*"', 'point="%s"' % spec["point"], args)
        if "tier2" in spec:
            args = re.sub(r'tier2="[^"]*"', 'tier2="%s"' % spec["tier2"], args)
        s = s[:m.start(1)] + args + s[m.end(1):]
    open(p, "w", encoding="utf-8").write(s)
    print("ok", fn)


for fn, spec in SPEC.items():
    apply(fn, spec)
