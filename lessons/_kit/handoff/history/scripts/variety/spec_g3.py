from plib import row
def big(expr, a):
    return f"q=f'<p class=\"big\">{expr} = {{SBOX}}</p>', a=\"{a}\", slide=\"{expr} = ___\""
def shp(question, a):
    return f"q=f'{question}<p class=\"big\">{{SBOX}}</p>', a=\"{a}\", slide=\"{question}\""
row('g3_add_fractions_and_mixed_numbers', 'slide="8 × 3 = ___"', high=big('7 × 7', '49'))
row('g3_understand_improper_fractions', 'slide="3 × 4 = ___"', low=big('2 × 9', '18'))
row('g3_number_line_to_10000', 'slide="9 × 3 = ___"', low=big('5 × 9', '45'))
row('g3_subtract_from_whole_amounts', 'slide="9 × 3 = ___"', high=big('5 × 8', '40'))
row('g3_round_to_nearest_10', 'slide="How many sides does a pentagon have?"', low=shp('How many sides does an octagon have?', '8'))
row('g3_roman_numerals', 'slide="How many sides does a hexagon have?"', low=shp('How many vertices does a hexagon have?', '6'))
row('g3_thousands', 'slide="How many sides does a quadrilateral have?"', low=shp('How many edges does a cube have?', '12'))
row('g3_roman_numerals', 'slide="3 quarters = ___ cents"', low="q=f'6 nickels.<p class=\"big\">{SBOX} ¢</p>', a=\"30¢\", slide=\"6 nickels = ___ cents\"")
row('g3_equivalent_fraction_families', 'slide="1 hour = ___ minutes"', low=big('Quarter past 6', '15').replace('Quarter past 6 = {SBOX}', 'Quarter past 6 = 6:{SBOX}').replace('Quarter past 6 = ___', 'Quarter past 6 = 6:___'))
row('g3_represent_numbers_to_1000', 'slide="1 hour = ___ minutes"', low=big('Half past 5', '30').replace('Half past 5 = {SBOX}', 'Half past 5 = 5:{SBOX}').replace('Half past 5 = ___', 'Half past 5 = 5:___'))
