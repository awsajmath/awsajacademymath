from plib import sub, row
IMP_OLD = 'from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers\n'
IMP_NEW = 'from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils\n'

def shp(word, pic, a, slide, b=True):
    w = f'<b>{word}</b>' if b else word
    return f"q=f'Circle the {w}.<div class=\"vis\">{{wshapes({pic})}}</div>', a=\"{a}\", slide=\"{slide}\""

def pen(word, pic, a, slide):
    return f"q=f'Circle the <b>{word}</b> pencil.<div class=\"vis\">{{wpencils({pic})}}</div>', a=\"{a}\", slide=\"{slide}\""

# L3 count_from_50_to_100: ★★ big triangle
row('k_count_from_50_to_100', 'slide="Circle the triangle."', high=
    "q=f'Circle the <b>big</b> triangle.<div class=\"vis\">{wshapes(\"tri_s\", \"square\", \"tri\")}</div>', a=\"the big triangle (3rd shape)\", slide=\"Circle the big triangle.\"")
# L4 tens_to_100: ★ big square
row('k_tens_to_100', 'slide="Circle the square."', low=
    "q=f'Circle the <b>big</b> square.<div class=\"vis\">{wshapes(\"square_s\", \"tri\", \"square\")}</div>', a=\"the big square (3rd shape)\", slide=\"Circle the big square.\"")
# L5 the_number_line_to_100: ★★ not a square ; ★ longer pencil
row('k_the_number_line_to_100', 'slide="Circle the square."', high=
    "q=f'Circle the shape that is <b>not</b> a square.<div class=\"vis\">{wshapes(\"square_s\", \"circle\", \"square\")}</div>', a=\"the circle (2nd shape)\", slide=\"Circle the shape that is not a square.\"")
sub('k_the_number_line_to_100', IMP_OLD, IMP_NEW)
row('k_the_number_line_to_100', 'slide="Circle the longer line."', low=pen('longer', '110, 200', 'the bottom pencil', 'Circle the longer pencil.'))
# L6 introduce_parts_and_wholes: ★ rectangle, ★★ 2 triangles
row('k_introduce_parts_and_wholes', 'slide="Circle the circle."',
    low="q=f'Circle the <b>rectangle</b>.<div class=\"vis\">{wshapes(\"circle\", \"tri\", \"rect\")}</div>', a=\"the rectangle (3rd shape)\", slide=\"Circle the rectangle.\"",
    high="q=f'Circle the <b>2</b> triangles.<div class=\"vis\">{wshapes(\"square\", \"tri_thin\", \"tri_down\")}</div>', a=\"the 2nd and 3rd shapes\", slide=\"Circle the 2 triangles.\"")
# L8 write_number_sentences: ★★ 2 circles; numbers
row('k_write_number_sentences', 'slide="Circle the rectangle."', high=
    "q=f'Circle the <b>2</b> circles.<div class=\"vis\">{wshapes(\"square_s\", \"circle\", \"circle_s\")}</div>', a=\"the 2nd and 3rd shapes\", slide=\"Circle the 2 circles.\"")
row('k_write_number_sentences', 'slide="5, 6, 7, ___"',
    low="q=f'What comes next?<p class=\"big\">9, 10, 11, {SBOX}</p>', a=\"12\", slide=\"9, 10, 11, ___\"",
    high="q=f'What comes before?<p class=\"big\">{SBOX}, 14, 15</p>', a=\"13\", slide=\"___, 14, 15\"")
row('k_write_number_sentences', 'slide="Which is bigger: 4 or 9?"',
    low="q=f'Circle the <b>bigger</b> number.{choices([2, 7])}', a=\"7\", slide=\"Which is bigger: 2 or 7?\"")
# L9 fact_families_addition_facts: ★ small triangle
row('k_fact_families_addition_facts', 'slide="Circle the circle."', low=
    "q=f'Circle the <b>small</b> triangle.<div class=\"vis\">{wshapes(\"tri\", \"square\", \"tri_s\")}</div>', a=\"the small triangle (3rd shape)\", slide=\"Circle the small triangle.\"")
# L10 number_bonds_within_10: ★ big circle, ★★ 2 rectangles; ★ longer pencil
row('k_number_bonds_within_10', 'slide="Circle the triangle."',
    low="q=f'Circle the <b>big</b> circle.<div class=\"vis\">{wshapes(\"circle_s\", \"square\", \"circle\")}</div>', a=\"the big circle (3rd shape)\", slide=\"Circle the big circle.\"",
    high="q=f'Circle the <b>2</b> rectangles.<div class=\"vis\">{wshapes(\"rect\", \"square\", \"rect_tall\")}</div>', a=\"the 1st and 3rd shapes\", slide=\"Circle the 2 rectangles.\"")
sub('k_number_bonds_within_10', IMP_OLD, IMP_NEW)
row('k_number_bonds_within_10', 'slide="Circle the longer line."', low=pen('longer', '190, 120', 'the top pencil', 'Circle the longer pencil.'))
# L11 systematic: ★ small square, ★★ small circle; numbers
row('k_systematic_number_bonds_within_10', 'a="the square (3rd shape)"',
    low="q=f'Circle the <b>small</b> square.<div class=\"vis\">{wshapes(\"square\", \"circle\", \"square_s\")}</div>', a=\"the small square (3rd shape)\", slide=\"Circle the small square.\"",
    high="q=f'Circle the <b>small</b> circle.<div class=\"vis\">{wshapes(\"circle_s\", \"circle\", \"square_s\")}</div>', a=\"the small circle (1st shape)\", slide=\"Circle the small circle.\"")
row('k_systematic_number_bonds_within_10', 'slide="1, 2, 3, ___"',
    low="q=f'What comes next?<p class=\"big\">0, 1, 2, {SBOX}</p>', a=\"3\", slide=\"0, 1, 2, ___\"")
# L12 number_bonds_to_10 (helpers live here): ★ shorter pencil
row('k_number_bonds_to_10', 'slide="Circle the shorter line."', low=pen('shorter', '190, 110', 'the bottom pencil', 'Circle the shorter pencil.'))
# L14 addition_add_more: ★ rectangle, ★★ not a circle; ★ shorter pencil, ★★ shortest pencil
row('k_addition_add_more', 'slide="Circle the square."',
    low="q=f'Circle the <b>rectangle</b>.<div class=\"vis\">{wshapes(\"tri\", \"rect\", \"circle\")}</div>', a=\"the rectangle (2nd shape)\", slide=\"Circle the rectangle.\"",
    high="q=f'Circle the shape that is <b>not</b> a circle.<div class=\"vis\">{wshapes(\"circle_s\", \"tri_thin\", \"circle\")}</div>', a=\"the thin triangle (2nd shape)\", slide=\"Circle the shape that is not a circle.\"")
sub('k_addition_add_more', IMP_OLD, IMP_NEW)
row('k_addition_add_more', 'slide="Circle the longer line."',
    low=pen('shorter', '130, 200', 'the top pencil', 'Circle the shorter pencil.'),
    high=pen('shortest', '150, 90, 200', 'the middle pencil', 'Circle the shortest pencil.'))
# L15 addition_problems: ★ big triangle; ★ longer pencil; number
row('k_addition_problems', 'slide="Circle the circle."', low=
    "q=f'Circle the <b>big</b> triangle.<div class=\"vis\">{wshapes(\"tri\", \"tri_s\", \"circle\")}</div>', a=\"the big triangle (1st shape)\", slide=\"Circle the big triangle.\"")
sub('k_addition_problems', IMP_OLD, IMP_NEW)
row('k_addition_problems', 'slide="Circle the taller tower."', low=pen('longer', '120, 180', 'the bottom pencil', 'Circle the longer pencil.'))
row('k_addition_problems', 'slide="Which is bigger: 4 or 9?"',
    low="q=f'Circle the <b>bigger</b> number.{choices([8, 5])}', a=\"8\", slide=\"Which is bigger: 8 or 5?\"")
# L16 eight_facts: ★ small circle, ★★ 2 rectangles; ★★ 2 pencils same length; number
row('k_fact_families_the_eight_facts', 'slide="Circle the triangle."',
    low="q=f'Circle the <b>small</b> circle.<div class=\"vis\">{wshapes(\"square\", \"circle_s\", \"circle\")}</div>', a=\"the small circle (2nd shape)\", slide=\"Circle the small circle.\"",
    high="q=f'Circle the <b>2</b> rectangles.<div class=\"vis\">{wshapes(\"square\", \"rect_tall\", \"rect\")}</div>', a=\"the 2nd and 3rd shapes\", slide=\"Circle the 2 rectangles.\"")
sub('k_fact_families_the_eight_facts', IMP_OLD, IMP_NEW)
row('k_fact_families_the_eight_facts', 'slide="Circle the longest line."', high=
    "q=f'Circle the <b>2</b> pencils that are the same length.<div class=\"vis\">{wpencils(180, 120, 180)}</div>', a=\"the top and bottom pencils\", slide=\"Circle the 2 pencils that are the same length.\"")
row('k_fact_families_the_eight_facts', 'slide="5, 6, 7, ___"',
    low="q=f'What comes next?<p class=\"big\">8, 9, 10, {SBOX}</p>', a=\"11\", slide=\"8, 9, 10, ___\"")
