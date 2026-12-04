from plib import sub, row
P = 'slide="How many cubes long is the pencil?"'
LL = 'slide="Circle the longer line."'
SL = 'slide="Circle the shorter line."'

def ch(q, opts, a, slide):
    o = ", ".join(f'"{x}"' for x in opts)
    return f"q=f'{q}{{choices([{o}])}}', a=\"{a}\", slide=\"{slide}\""

def bx(q, after, a, slide):
    return f"q=f'{q}<p class=\"big\">{after}</p>', a=\"{a}\", slide=\"{slide}\""

# ---- Length rows that stay Length, with new items
row('g1_count_on_to_120', P, high=ch('Ali is taller than Omar. Sara is taller than Ali. Who is the <b>tallest</b>?', ["Ali", "Omar", "Sara"], "Sara",
    "Ali is taller than Omar. Sara is taller than Ali. Who is the tallest?"))
row('g1_bonds_to_100_tens', LL, low=ch('Which is <b>taller</b>?', ["a camel", "a cat"], "a camel", "Which is taller: a camel or a cat?"))
row('g1_add_to_the_next_10', P, high=ch('Ribbons: red 9 cubes, blue 14 cubes, green 11 cubes. Which is the <b>longest</b>?', ["red", "blue", "green"], "blue (14 cubes)",
    "Ribbons: red 9 cubes, blue 14 cubes, green 11 cubes. Which is the longest?"))
row('g1_subtract_from_a_10', P, high=ch('Put a bus, a pen and a table in order, shortest first. Which is in the <b>middle</b>?', ["a bus", "a pen", "a table"], "a table (pen, table, bus)",
    "Put a bus, a pen and a table in order, shortest first. Which is in the middle?"))
row('g1_add_and_subtract_10s', LL,
    low=ch('Which is <b>longer</b>?', ["a bus", "a bike"], "a bus", "Which is longer: a bus or a bike?"),
    high=ch('Omar is shorter than Mona. Mona is shorter than Ali. Who is the <b>shortest</b>?', ["Omar", "Mona", "Ali"], "Omar",
            "Omar is shorter than Mona. Mona is shorter than Ali. Who is the shortest?"))
row('g1_add_two_2digit_not_across_10', LL,
    low=ch('The pen is 6 cubes long. The crayon is 4 cubes long. Which is <b>longer</b>?', ["the pen", "the crayon"], "the pen",
           "The pen is 6 cubes long. The crayon is 4 cubes long. Which is longer?"),
    high=bx('Three toy snakes are 10, 7 and 15 cubes long. How long is the <b>shortest</b>?', '{SBOX} cubes', "7 cubes",
            "Three toy snakes are 10, 7 and 15 cubes long. How long is the shortest? ___ cubes"))
row('g1_add_two_2digit_across_10', P, high=bx('Three ropes are 12, 21 and 15 cubes long. How long is the <b>longest</b>?', '{SBOX} cubes', "21 cubes",
    "Three ropes are 12, 21 and 15 cubes long. How long is the longest? ___ cubes"))
row('g1_subtract_two_2digit_across_10', SL,
    low=ch('Which is <b>shorter</b>?', ["a spoon", "a broom"], "a spoon", "Which is shorter: a spoon or a broom?"),
    high=bx('Order the lengths, shortest first: 9 cubes, 4 cubes, 7 cubes', '{SBOX}, {SBOX}, {SBOX}', "4, 7, 9 cubes",
            "Order the lengths, shortest first: 9 cubes, 4 cubes, 7 cubes"))
row('g1_count_sides_on_2d_shapes', LL,
    low=ch('Which is <b>taller</b>?', ["a palm tree", "a chair"], "a palm tree", "Which is taller: a palm tree or a chair?"),
    high=ch('Ribbon 11 cubes, rope 9 cubes, string 13 cubes. Which is the <b>shortest</b>?', ["ribbon", "rope", "string"], "the rope (9 cubes)",
            "Ribbon 11 cubes, rope 9 cubes, string 13 cubes. Which is the shortest?"))
row('g1_draw_2d_shapes', LL,
    low=ch('The red tower has 7 cubes. The blue tower has 9 cubes. Which is <b>taller</b>?', ["red", "blue"], "the blue tower",
           "The red tower has 7 cubes. The blue tower has 9 cubes. Which is taller?"),
    high=ch('Ali is taller than Omar. Omar is taller than Sara. Who is the <b>shortest</b>?', ["Ali", "Omar", "Sara"], "Sara",
            "Ali is taller than Omar. Omar is taller than Sara. Who is the shortest?"))
row('g1_sort_2d_shapes', SL,
    low=ch('Which is <b>longer</b>?', ["a crayon", "a skipping rope"], "a skipping rope", "Which is longer: a crayon or a skipping rope?"),
    high=bx('Order the lengths, longest first: 6 cubes, 10 cubes, 8 cubes', '{SBOX}, {SBOX}, {SBOX}', "10, 8, 6 cubes",
            "Order the lengths, longest first: 6 cubes, 10 cubes, 8 cubes"))
row('g1_count_faces_on_3d_shapes', LL,
    low=ch('The book is 9 cubes long. The pen is 6 cubes long. Which is <b>shorter</b>?', ["the book", "the pen"], "the pen",
           "The book is 9 cubes long. The pen is 6 cubes long. Which is shorter?"),
    high=bx('Three towers are 14, 11 and 17 cubes tall. How tall is the <b>tallest</b>?', '{SBOX} cubes', "17 cubes",
            "Three towers are 14, 11 and 17 cubes tall. How tall is the tallest? ___ cubes"))

# ---- Length row swapped for another strand
def dom(f, old, new, rold, rnew):
    sub(f, f'warm_domains={old}', f'warm_domains={new}')
    sub(f, f'Rotate: {rold}.', f'Rotate: {rnew}.')

# add across a 10: Length -> Time
row('g1_add_across_a_10', LL,
    low=bx('The long hand points to 12. The short hand points to 3. What time is it?', '{SBOX} o’clock', "3 o’clock",
           "The long hand points to 12. The short hand points to 3. What time is it? ___ o’clock"),
    high=ch('The long hand points to 6. The short hand is between 6 and 7. What time is it?', ["half past 6", "half past 7"], "half past 6",
            "The long hand points to 6. The short hand is between 6 and 7. What time is it? half past 6 or half past 7?"))
dom('g1_add_across_a_10', '["Money", "Data", "Length", "Shapes"]', '["Money", "Data", "Time", "Shapes"]', 'money, data, length, shapes', 'money, data, time, shapes')
sub('g1_add_across_a_10', 'tier2="Read every question aloud. Allow cubes to check the length.")', 'tier2="Read every question aloud. Have a clock with hands ready to show the time.")')

# 10 more, 10 less: Length -> Data
row('g1_10_more_10_less', LL,
    low=ch('Fruit vote: apple 3, date 5, banana 2. Which has the <b>most</b> votes?', ["apple", "date", "banana"], "date (5 votes)",
           "Fruit vote: apple 3, date 5, banana 2. Which has the most votes?"),
    high="q=f'Which kind has the <b>most</b>? {SBOX}<p class=\"big\">● ▲ ● ■ ▲ ● ● ■ ▲ ●</p>', a=\"● (5 ●, 3 ▲, 2 ■)\", slide=\"Which kind has the most? ● ▲ ● ■ ▲ ● ● ■ ▲ ●\"")
dom('g1_10_more_10_less', '["Money", "Subtract", "Length", "Shapes"]', '["Money", "Subtract", "Data", "Shapes"]', 'money, subtract, length, shapes', 'money, subtract, data, shapes')

# subtract two 2-digit (not across): Length -> Time
row('g1_subtract_two_2digit_not_across_10', LL,
    low=bx('Half past 2 comes between 2 o’clock and', '{SBOX} o’clock', "3 o’clock",
           "Half past 2 comes between 2 o’clock and ___ o’clock"),
    high=ch('Lunch is at half past 11. Play is 1 hour later. When is play?', ["half past 12", "12 o’clock"], "half past 12",
            "Lunch is at half past 11. Play is 1 hour later. When is play? half past 12 or 12 o’clock?"))
dom('g1_subtract_two_2digit_not_across_10', '["Data", "Money", "Length", "Shapes"]', '["Data", "Money", "Time", "Shapes"]', 'data, money, length, shapes', 'data, money, time, shapes')

# mixed addition and subtraction: Length -> Time
row('g1_mixed_addition_and_subtraction', LL,
    low=ch('Which time is <b>later</b>?', ["4 o’clock", "half past 4"], "half past 4", "Which time is later: 4 o’clock or half past 4?"),
    high=bx('The short hand is between 9 and 10. The long hand points to 6. What time is it?', 'half past {SBOX}', "half past 9",
            "The short hand is between 9 and 10. The long hand points to 6. What time is it? half past ___"))
dom('g1_mixed_addition_and_subtraction', '["Money", "Data", "Length", "Shapes"]', '["Money", "Data", "Time", "Shapes"]', 'money, data, length, shapes', 'money, data, time, shapes')

# count vertices on 2D shapes: Length -> Data
row('g1_count_vertices_on_2d_shapes', SL,
    low=ch('Pet vote: cat 4, fish 6, bird 3. Which has the <b>fewest</b> votes?', ["cat", "fish", "bird"], "bird (3 votes)",
           "Pet vote: cat 4, fish 6, bird 3. Which has the fewest votes?"),
    high="q=f'Colour vote. Which colour has the <b>most</b>? {SBOX}<p>red, blue, red, green, red, blue, red, green, blue</p>', a=\"red (4 red, 3 blue, 2 green)\", slide=\"Colour vote: red, blue, red, green, red, blue, red, green, blue. Which colour has the most?\"")
dom('g1_count_vertices_on_2d_shapes', '["Number", "Money", "Subtract", "Length"]', '["Number", "Money", "Subtract", "Data"]', 'number, money, subtract, length', 'number, money, subtract, data')
