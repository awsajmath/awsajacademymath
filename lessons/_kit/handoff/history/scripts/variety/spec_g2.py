from plib import sub, row

def ch(q, opts, a, slide):
    o = ", ".join(f'"{x}"' for x in opts)
    return f"q=f'{q}{{choices([{o}])}}', a=\"{a}\", slide=\"{slide}\""

def fill(q, a, slide, big=False):
    q2 = q.replace('___', '{SBOX}')
    if big: q2 = f'<p class="big">{q2}</p>'
    return f"q=f'{q2}', a=\"{a}\", slide=\"{slide}\""

H1 = 'slide="Which is heavier: 1 g or 1 kg?"'
# ---- Mass rows: replace the guessable 1 g / 1 kg item and its 2-option estimate
row('g2_add_subtract_number_line', H1,
    low=ch('Which is <b>heavier</b>?', ["5 kg", "50 g"], "5 kg", "Which is heavier: 5 kg or 50 g?"),
    high=ch('A school bag is about…', ["3 g", "3 kg", "300 kg"], "3 kg", "A school bag is about 3 g, 3 kg or 300 kg?"))
row('g2_estimate_number_line_to_1000', H1,
    low=ch('Which is <b>lighter</b>?', ["2 kg", "200 g"], "200 g", "Which is lighter: 2 kg or 200 g?"),
    high="q=f'Order from <b>lightest</b>: 4 kg, 40 g, 400 g<p class=\"big\">{SBOX}, {SBOX}, {SBOX}</p>', a=\"40 g, 400 g, 4 kg\", slide=\"Order from lightest: 4 kg, 40 g, 400 g\"")
row('g2_multiply_by_3', H1,
    low=fill('A camel is about 500 ___. g or kg?', "kg", "A camel is about 500 ___. g or kg?"),
    high=ch('An apple is about…', ["1 g", "100 g", "100 kg"], "100 g", "An apple is about 1 g, 100 g or 100 kg?"))
row('g2_reasoning_about_multiplication', H1,
    low="q=f'Write g or kg.<p>A bag of rice is 2 {SBOX}. A pencil is 5 {SBOX}.</p>', a=\"2 kg, 5 g\", slide=\"Write g or kg: a bag of rice is 2 ___, a pencil is 5 ___\"",
    high=ch('A cat is about…', ["4 g", "4 kg", "40 kg"], "4 kg", "A cat is about 4 g, 4 kg or 40 kg?"))
row('g2_the_4_times_table', H1,
    low=fill('A spoon is about 30 ___. g or kg?', "g", "A spoon is about 30 ___. g or kg?"),
    high=ch('Which is the <b>lightest</b>?', ["2 kg", "20 g", "200 g"], "20 g", "Which is the lightest: 2 kg, 20 g or 200 g?"))

# ---- Time
row('g2_doubling_and_halving', 'slide="1 hour = ___ minutes"', low=fill('1 hour after 11 o’clock is ___ o’clock', "12", "1 hour after 11 o’clock is ___ o’clock", big=True))
row('g2_multiplication_equal_groups', 'slide="1 hour = ___ minutes"', low=fill('Half past 3 is 3:___', "30", "Half past 3 is 3:___"))
row('g2_number_line_to_100', 'slide="1 day = ___ hours"', low=fill('1 week = ___ days', "7", "1 week = ___ days", big=True))
row('g2_the_3_times_table', 'slide="Which is shorter: 1 minute or 1 hour?"',
    low=ch('Which is <b>longer</b>?', ["50 minutes", "1 hour"], "1 hour (60 minutes)", "Which is longer: 50 minutes or 1 hour?"))

# ---- Shapes
row('g2_use_arrays', 'slide="A hexagon has ___ sides."', low=fill('A quadrilateral has ___ sides.', "4", "A quadrilateral has ___ sides."))
row('g2_estimate_number_line_to_1000', 'slide="A hexagon has ___ sides."',
    low=ch('A shape with 6 sides is a…', ["pentagon", "hexagon"], "hexagon", "A shape with 6 sides is a pentagon or a hexagon?"),
    high=fill('A cone has ___ flat face.', "1", "A cone has ___ flat face."))
row('g2_number_line_to_100', 'slide="A pentagon has ___ vertices."',
    low=ch('A shape with 4 sides is a…', ["triangle", "quadrilateral"], "quadrilateral", "A shape with 4 sides is a triangle or a quadrilateral?"),
    high=fill('A sphere has ___ flat faces.', "0", "A sphere has ___ flat faces."))
row('g2_the_4_times_table', 'slide="A pentagon has ___ vertices."',
    low=fill('A rectangle has ___ vertices.', "4", "A rectangle has ___ vertices."),
    high=fill('A square-based pyramid has ___ faces.', "5", "A square-based pyramid has ___ faces."))
row('g2_multiply_by_3', 'slide="A pentagon has ___ sides."',
    low=ch('A shape with 5 sides is a…', ["square", "pentagon"], "pentagon", "A shape with 5 sides is a square or a pentagon?"))
row('g2_multiples_of_5_and_10', 'slide="An octagon has ___ vertices."',
    low=ch('A shape with 8 sides is a…', ["hexagon", "octagon"], "octagon", "A shape with 8 sides is a hexagon or an octagon?"))
row('g2_odd_and_even_numbers', 'slide="An octagon has ___ sides."', low=fill('A quadrilateral has ___ vertices.', "4", "A quadrilateral has ___ vertices."))

# ---- Fractions
row('g2_add_subtract_number_line', 'slide="4 quarters = ___ whole"',
    low=fill('3 thirds = ___ whole', "1", "3 thirds = ___ whole"),
    high=fill('A quarter of 12 = ___', "3", "A quarter of 12 = ___"))
row('g2_multiples_of_5_and_10', 'slide="1 whole = ___ quarters"', low=fill('Half of 6 = ___', "3", "Half of 6 = ___"))
row('g2_number_line_to_100', 'slide="1 whole = ___ halves"',
    low=fill('2 quarters = ___ half', "1", "2 quarters = ___ half"),
    high=fill('Half of 14 = ___', "7", "Half of 14 = ___"))

# ---- Length
row('g2_multiples_of_2', 'slide="Which is longer: 1 cm or 1 m?"', low=fill('A ruler is 30 ___ long. cm or m?', "cm", "A ruler is 30 ___ long. cm or m?"))
row('g2_odd_and_even_numbers', 'slide="Which is longer: 1 cm or 1 m?"',
    low=ch('Which is <b>longer</b>?', ["8 cm", "3 m"], "3 m", "Which is longer: 8 cm or 3 m?"),
    high=ch('A door is about…', ["2 cm", "2 m", "20 m"], "2 m", "A door is about 2 cm, 2 m or 20 m tall?"))
