"""The "explain" page of each domain: one question a version, with its own marks (2, 1, 0), never part of the domain test's score.
It opens from the Challenge button of the domain's last unit (Tim, 25 Dec: "Together with Challenge"; home/challenge.js).

  python3 lessons/_kit/tests/explain_pages.py [domain-g3-nf ...]     prints lessons/tests/<domain>/explain-pre.pdf (Version A),
                                                                    explain-post.pdf (Version B) and a -key.pdf for each
The head of the page comes from the finished domain test (pre.html), so run it again if a test gets a new name,
and after render_domain_exam.py --page: it adds the four files and the two questions to lessons/tests/domain-exams.json, which the site's links read.
"""
import html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'lessons', '_kit'))

# domain | version | standard | is the child in the story right | question | what to draw | sentence, [answer] = a blank | reason | listen for
ROWS = '''
k-cc|A|K.CC.B.4|no|Sam counts 5 cups. Sam moves the cups. Sam says there are 6 cups now. Is Sam right?|Draw 5 cups. Draw them again in a new place.|There are still [5] cups.|no cups were added|Moving things does not change how many.
k-cc|B|K.CC.C.6|no|Huda has 4 big balls. Ali has 6 small balls. Huda says: I have more, because my balls are big. Is Huda right?|Draw 4 big balls and 6 small balls. Match them.|[6] is more than [4].|we count how many, not how big|Count them. 6 is more than 4.
k-oa|A|K.OA.A.3|no|Ali says there is only 1 way to make 5. Is Ali right?|Draw 5 counters 2 ways. Use 2 colors.|5 is [4] and [1]. 5 is [3] and [2].|we can make 5 in more than one way|4 and 1. 3 and 2. Other ways to make 5 are right too.
k-oa|B|K.OA.A.3|no|Sara says 6 is 3 and 3. Omar says 6 is 4 and 2. Sara says Omar is wrong. Is Sara right?|Draw 6 counters 2 ways. Use 2 colors.|6 is [3] and [3]. 6 is [4] and [2].|both ways make 6|There is more than one way to make 6.
k-nbt|A|K.NBT.A.1|yes|Omar says 14 is 1 ten and 4 ones. Is Omar right?|Draw 14 dots. Circle 10.|14 is [1] ten and [4] ones.|10 and 4 more make 14|10 and 4 make 14.
k-nbt|B|K.NBT.A.1|no|Noor says 17 is 7 tens and 1 one. Is Noor right?|Draw 17 dots. Circle 10.|17 is [1] ten and [7] ones.|10 and 7 more make 17|There is only 1 ten in 17.
k-md|A|K.MD.A.2|no|Ali and Sara put 2 pencils side by side. The ends do not start together. Ali says the pencil that sticks out is longer. Can Ali be sure?|Draw 2 pencils that start at the same line.|The pencils must [start] at the same place.|we can only compare when they start together|Line up the ends first.
k-md|B|K.MD.A.2|yes|Sam puts 2 ribbons side by side. Both start at the same line. The red ribbon goes past the blue ribbon. Sam says red is longer. Is Sam right?|Draw the 2 ribbons.|The [red] ribbon is longer.|they start together and red goes farther|They start at the same line.
k-g|A|K.G.A.2|no|Huda turns a triangle upside down. Huda says it is not a triangle now. Is Huda right?|Draw a triangle. Draw it upside down.|It still has [3] sides.|turning a shape does not change it|It still has 3 sides and 3 corners.
k-g|B|K.G.A.2|no|Omar has a small square and a big square. Omar says the small one is not a square. Is Omar right?|Draw a small square and a big square.|Both have [4] sides the same.|size does not change the shape|Small or big, it is a square.
g1-oa|A|1.OA.D.7|yes|Ali says 5 + 3 = 4 + 4 is true. Is Ali right?|Draw both sides.|5 + 3 = [8] and 4 + 4 = [8].|both sides are the same amount|Equal means the same amount.
g1-oa|B|1.OA.B.3|yes|Sara knows 9 + 2 = 11. Sara says 2 + 9 is 11 too. Is Sara right?|Draw 9 and 2. Then draw 2 and 9.|9 + 2 = [11] and 2 + 9 = [11].|we can add in any order|The order changes. The total does not.
g1-nbt|A|1.NBT.B.3|no|Omar says 39 is greater than 42, because 9 is greater than 2. Is Omar right?|Draw the tens and ones for 39 and 42.|42 has [4] tens. 39 has [3] tens.|we compare the tens first|4 tens is more than 3 tens.
g1-nbt|B|1.NBT.B.3|yes|Noor says 51 is greater than 48. Is Noor right?|Draw the tens and ones for 51 and 48.|51 has [5] tens. 48 has [4] tens.|we compare the tens first|5 tens is more than 4 tens.
g1-md|A|1.MD.A.2|no|Ali measures a book with cubes. Ali leaves gaps. Ali counts 5 cubes. Is 5 cubes the right length?|Draw the book. Draw cubes with no gaps.|The cubes must have no [gaps].|with gaps, Ali counts too few cubes|No gaps. More cubes would fit.
g1-md|B|1.MD.A.2|no|Huda measures a pencil. Huda uses 3 big cubes and 2 small cubes. Huda says it is 5 cubes long. Is this a good way to measure?|Draw the pencil. Draw cubes that are all the same size.|The cubes must be the same [size].|different sizes give a wrong count|Use cubes that are all the same.
g1-g|A|1.G.A.3|no|Sam cuts a pizza into 2 equal parts. Sara cuts the same pizza into 4 equal parts. Sam says a fourth is bigger than a half. Is Sam right?|Draw 2 circles. Show halves and fourths.|A [half] is bigger than a fourth.|more parts means smaller parts|2 parts are bigger than 4 parts.
g1-g|B|1.G.A.1|no|Omar draws a blue shape with 3 sides that meet. Omar says it is a triangle because it is blue. Is that a good reason?|Draw a triangle.|A triangle has [3] sides.|color does not make a shape a triangle|3 straight sides and 3 corners.
g2-oa|A|2.OA.C.3|no|Ali says 9 is an even number. Is Ali right?|Draw 9 dots in pairs.|There is [1] dot left over.|an even number makes pairs with none left|One is left with no partner.
g2-oa|B|2.OA.C.3|yes|Sara says 14 is an even number. Is Sara right?|Draw 14 dots in pairs.|14 makes [7] pairs. [0] are left over.|every dot has a partner|All the dots make pairs.
g2-nbt|A|2.NBT.A.4|no|Omar says 298 is greater than 304, because 9 is greater than 0. Is Omar right?|Draw the hundreds for each number.|304 has [3] hundreds. 298 has [2] hundreds.|we compare the hundreds first|3 hundreds is more than 2 hundreds.
g2-nbt|B|2.NBT.B.9|no|Noor finds 47 + 25. Noor says the answer is 612. Is Noor right?|Draw the tens and ones. Make a new ten.|7 + 5 = [12]. 47 + 25 = [72].|12 ones is 1 ten and 2 ones|12 ones makes a new ten.
g2-md|A|2.MD.A.2|no|Ali measures a desk in inches. Sara measures the same desk in feet. Ali has the bigger number. Ali says the desk is longer now. Is Ali right?|Draw the desk. Show some inches and some feet.|The desk is the [same] length.|an inch is smaller than a foot, so more inches fit|Smaller units need a bigger number.
g2-md|B|2.MD.A.1|no|Omar puts a crayon at 1 on the ruler. It ends at 5. Omar says it is 5 inches long. Is Omar right?|Draw the crayon from 1 to 5.|The crayon is [4] inches long.|the crayon started at 1, not at 0|Count the spaces from 1 to 5.
g2-g|A|2.G.A.3|no|Sara cuts a square into 4 equal squares. Ali cuts the same square into 4 equal strips. Ali says the strips are not fourths. Is Ali right?|Draw 2 squares. Show both ways.|Both squares have [4] equal parts.|equal parts can have different shapes|4 equal parts are fourths.
g2-g|B|2.G.A.3|no|Omar cuts a rectangle into 3 parts. One part is bigger. Omar says each part is a third. Is Omar right?|Draw a rectangle with 3 equal parts.|Thirds are [3] equal parts.|the parts are not equal|The parts must be equal.
g3-oa|A|3.OA.B.5|yes|Ali says 4 × 6 is the same as 6 × 4. Is Ali right?|Draw 4 rows of 6. Then draw 6 rows of 4.|4 × 6 = [24] and 6 × 4 = [24].|turning the array does not change how many|The order changes. The total does not.
g3-oa|B|3.OA.B.5|yes|Sara does not know 7 × 6. Sara finds 5 × 6 and 2 × 6. Then Sara adds. Does this work?|Draw 7 rows of 6. Split the rows into 5 and 2.|5 × 6 = [30]. 2 × 6 = [12]. 7 × 6 = [42].|5 rows and 2 rows make 7 rows|I can split 7 into 5 and 2.
g3-nbt|A|3.NBT.A.1|no|Omar rounds 348 to the nearest 100. Omar says 400. Is Omar right?|Mark 350 and 348 on the number line.|348 rounds to [300].|348 is less than 350, so it is closer to 300|350 is halfway.
g3-nbt|B|3.NBT.A.1|yes|Noor rounds 462 to the nearest 100. Noor says 500. Is Noor right?|Mark 450 and 462 on the number line.|462 rounds to [500].|462 is more than 450, so it is closer to 500|450 is halfway.
g3-nf|A|3.NF.A.3.D|no|Ali says 1/6 is greater than 1/3, because 6 is greater than 3. Is Ali right?|Split each bar into equal parts. Show 1/3 and 1/6.|1/3 is [greater] than 1/6.|3 parts is fewer than 6 parts, so each part is bigger|More parts means each part is smaller.
g3-nf|B|3.NF.A.3.B|yes|Sara says 1/2 and 3/6 are the same amount. Is Sara right?|Split each bar into equal parts. Show 1/2 and 3/6.|1/2 is [equal] to 3/6.|the same amount of the bar is shaded|The shading ends at the same place.
g3-md|A|3.MD.D.8|no|Omar has 2 rectangles. One is 5 by 1. One is 3 by 3. Both have a perimeter of 12. Omar says they have the same area. Is Omar right?|Draw both rectangles.|The areas are [5] and [9] square units.|the same perimeter can have a different area|Perimeter is around. Area is inside.
g3-md|B|3.MD.C.7|yes|Huda has a rectangle 4 by 7. Huda splits it into 4 by 5 and 4 by 2. Huda adds the 2 areas. Does this work?|Draw the rectangle. Show the split.|[20] + [8] = [28] square units.|the 2 parts make the whole rectangle|Nothing is missing. Nothing is counted 2 times.
g3-g|A|3.G.A.1|yes|Ali says every square is a rectangle. Is Ali right?|Draw a square. Mark the 4 right angles.|A square has [4] right angles.|a rectangle is a shape with 4 sides and 4 right angles|A square has all that a rectangle needs.
g3-g|B|3.G.A.1|no|Sara says every rectangle is a square. Is Sara right?|Draw a rectangle that is not a square.|A square has 4 [equal] sides.|some rectangles have 2 long sides and 2 short sides|A 5 by 2 rectangle is not a square.
g4-oa|A|4.OA.A.2|no|Ali has 3 stickers. Sara has 4 times as many. Ali says Sara has 7 stickers. Is Ali right?|Draw 1 bar for Ali. Draw 4 bars for Sara.|4 × 3 = [12].|times as many means multiply, not add|4 groups of 3.
g4-oa|B|4.OA.B.4|no|Omar says 9 is a prime number, because it is odd. Is Omar right?|Draw 9 dots in equal rows.|3 × [3] = 9.|9 has more than 2 factors: 1, 3 and 9|An odd number is not always prime.
g4-nbt|A|4.NBT.A.1|yes|Noor says the 5 in 5,300 is worth 10 times the 5 in 530. Is Noor right?|Write both numbers in the chart.|The values are [5,000] and [500].|10 × 500 = 5,000|1 place to the left is 10 times as much.
g4-nbt|B|4.NBT.B.5|no|Ali finds 23 × 14. Ali adds 20 × 10 and 3 × 4. Ali says 212. Is Ali right?|Draw an area model with 4 parts.|The answer is [322].|20 × 4 and 3 × 10 are missing|The area model has 4 parts.
g4-nf|A|4.NF.B.3|no|Sara says 2/5 + 1/5 = 3/10. Is Sara right?|Shade 2 parts. Then shade 1 more part.|2/5 + 1/5 = [3/5].|the parts are still fifths|We add the parts. The size stays the same.
g4-nf|B|4.NF.C.7|no|Omar says 0.35 is greater than 0.4, because 35 is greater than 4. Is Omar right?|Shade 0.35 and 0.4.|0.4 = [40] hundredths.|40 hundredths is more than 35 hundredths|Compare the tenths first.
g4-md|A|4.MD.C.5|no|Ali draws the same angle 2 times. One has longer lines. Ali says the angle with longer lines is bigger. Is Ali right?|Draw the same angle with short lines and long lines.|The angles are the [same] size.|an angle is how much it turns, not how long the lines are|Look at the turn.
g4-md|B|4.MD.A.3|yes|Noor has a rectangle. The area is 24 square cm. The length is 6 cm. Noor says the width is 4 cm. Is Noor right?|Draw the rectangle. Label the sides.|24 ÷ 6 = [4].|length times width is the area, and 6 × 4 = 24|I can check: 6 × 4 = 24.
g4-g|A|4.G.A.1|no|Sara draws 2 lines. They do not touch on the paper. They would meet if they were longer. Sara says they are parallel. Is Sara right?|Draw 2 parallel lines. Draw 2 lines that would meet.|Parallel lines [never] meet.|the lines would meet if they were longer|Parallel lines stay the same distance apart.
g4-g|B|4.G.A.3|no|Omar draws a line from corner to corner on a 6 by 3 rectangle. Omar says it is a line of symmetry. Is Omar right?|Draw the rectangle. Draw its lines of symmetry.|This rectangle has [2] lines of symmetry.|the 2 parts do not match when we fold on that line|Fold it. The parts must match.
g5-oa|A|5.OA.A.1|no|Ali says 2 × (3 + 4) and 2 × 3 + 4 are equal. Is Ali right?|Show the steps for both.|The answers are [14] and [10].|the parentheses tell us to add first|Do the part in parentheses first.
g5-oa|B|5.OA.B.3|yes|Sara starts at 0 and adds 2. Omar starts at 0 and adds 6. Sara says Omar’s number is always 3 times Sara’s number. Is Sara right?|Write the first 4 numbers of each pattern.|Sara: 0, [2], [4], [6]. Omar: 0, [6], [12], [18].|6 is 3 times 2, so each number is 3 times as much|Look at each pair: 2 and 6, 4 and 12.
g5-nbt|A|5.NBT.B.7|no|Omar says 0.3 × 0.2 = 0.6. Is Omar right?|Shade 3 tenths across. Shade 2 tenths down.|0.3 × 0.2 = [0.06].|tenths times tenths makes hundredths|3 × 2 = 6 hundredths.
g5-nbt|B|5.NBT.A.3|no|Noor says 0.7 is less than 0.65, because 7 is less than 65. Is Noor right?|Draw or write both numbers in hundredths.|0.7 = [70] hundredths.|70 hundredths is more than 65 hundredths|Compare the tenths first.
g5-nf|A|5.NF.B.5|no|Ali says 1/2 × 8 is greater than 8, because we multiply. Is Ali right?|Draw a bar for 8. Show 1/2 of it.|1/2 × 8 = [4].|we take only part of 8|Multiplying by less than 1 makes it smaller.
g5-nf|B|5.NF.A.1|no|Sara says 1/2 + 1/3 = 2/5. Is Sara right?|Split each bar into sixths. Show 1/2 and 1/3.|3/6 + 2/6 = [5/6].|halves and thirds are not the same size parts|Make the parts the same size first.
g5-md|A|5.MD.C.5|no|Omar has a box 3 by 2 by 4. Omar turns it on its side. Omar says the volume changes. Is Omar right?|Draw the box. Label the 3 sides.|3 × 2 × 4 = [24] cubes.|the same number of cubes fill the box|Turning the box does not change the cubes.
g5-md|B|5.MD.A.1|no|Noor changes 3 m to cm. Noor divides by 100, because a cm is smaller. Is Noor right?|Draw 3 meters. Show the centimeters in 1 meter.|3 m = [300] cm.|cm are smaller, so we need more of them|Multiply to get more small units.
g5-g|A|5.G.A.1|no|Ali says (2, 5) and (5, 2) are the same point. Is Ali right?|Mark both points.|For (2, 5), go across [2] and up [5].|the first number tells across and the second tells up|The order matters.
g5-g|B|5.G.B.3|yes|Sara says every square is a rhombus. Is Sara right?|Draw a square. Mark the equal sides.|A rhombus has 4 [equal] sides.|a square also has 4 equal sides|A square is a special rhombus.
'''.strip().split('\n')

RED, BLUE, ORANGE, INK = '#c62828', '#8ec1ea', '#f3b067', '#222'


# ---- pictures: every helper gives (svg inside, width, height) ----
def text(s, size=22, color=INK, bold=False):
    m = re.fullmatch(r'(\d+)/(\d+)', s)
    if m:
        return (text(m[1], size, color, bold)[0].replace('<text ', '<text transform="translate(4 -2)" ', 1)
                + f'<path d="M2 {size+4}H{size+8}" stroke="{color}" stroke-width="2"/>'
                + text(m[2], size, color, bold)[0].replace('<text ', f'<text transform="translate(4 {size+4})" ', 1), size + 10, 2*size + 8)
    w = len(s) * size * .56
    return (f'<text x="0" y="{size}" font-size="{size}" font-family="Andika" font-weight="{700 if bold else 400}" fill="{color}">{html.escape(s)}</text>', w, size * 1.3)


def join(parts, gap=20, down=False, center=True):
    parts = [p for p in parts if p]
    W = max(p[1] for p in parts) if down else sum(p[1] for p in parts) + gap*(len(parts)-1)
    H = sum(p[2] for p in parts) + gap*(len(parts)-1) if down else max(p[2] for p in parts)
    out, at = '', 0
    for s, w, h in parts:
        x, y = ((W-w)/2 if center else 0, at) if down else (at, (H-h)/2)
        out += f'<g transform="translate({x:.1f} {y:.1f})">{s}</g>'
        at += (h if down else w) + gap
    return out, W, H


def row(*p, gap=20): return join(p, gap)
def col(*p, gap=14, center=True): return join(p, gap, True, center)
def T(s, size=22): return text(s, size, RED, True)


def dots(n, per=5, fill=BLUE, size=26, second=0, ring=0):
    s = 6; r = size/2; out = ''; rows = -(-n//per); step = size+s
    for i in range(n):
        out += f'<circle cx="{i%per*step+r+4}" cy="{i//per*step+r+4}" r="{r}" fill="{ORANGE if i >= n-second else fill}" stroke="{INK}" stroke-width="1.5"/>'
    if ring: out += f'<rect x="0" y="0" width="{min(per, ring)*step+2}" height="{-(-ring//per)*step+2}" rx="12" fill="none" stroke="{RED}" stroke-width="3"/>'
    return out, min(n, per)*step+2, rows*step+2


def pairs(n):
    return row(*[col(dots(1), dots(1), gap=2) if i*2+1 < n else dots(1, fill=ORANGE) for i in range((n+1)//2)], gap=12)


def ten(t, o, h=0):
    c = 9; ps = []
    for _ in range(h):
        ps.append(('<g stroke="#222" stroke-width=".6">' + ''.join(f'<rect x="{x*c}" y="{y*c}" width="{c}" height="{c}" fill="{BLUE}"/>' for x in range(10) for y in range(10)) + '</g>', c*10, c*10))
    for _ in range(t):
        ps.append((''.join(f'<rect x="0" y="{y*c}" width="{c}" height="{c}" fill="{BLUE}" stroke="{INK}" stroke-width="1"/>' for y in range(10)), c, c*10))
    if o:
        ps.append((''.join(f'<rect x="{i//5*(c+5)}" y="{i%5*(c+5)+20}" width="{c}" height="{c}" fill="{ORANGE}" stroke="{INK}" stroke-width="1"/>' for i in range(o)), (o+4)//5*(c+5), c*10))
    return row(*ps, gap=6)


def bar(n, k, w=360, h=40, fill=BLUE, labels=None, second=0, blank=False):
    out = ''
    if blank: n, k = 1, 0
    for i in range(n):
        f = fill if i < k-second else ORANGE if i < k else '#fff'
        out += f'<rect x="{i*w/n+1:.1f}" y="1" width="{w/n:.2f}" height="{h}" fill="{f}" stroke="{INK if blank else RED}" stroke-width="2"/>'
        if labels: out += f'<text x="{(i+.5)*w/n:.1f}" y="{h/2+7}" text-anchor="middle" font-size="19" font-family="Andika">{labels[i] if isinstance(labels, (list, tuple)) else labels}</text>'
    return out, w+2, h+2


def bars(*b, blank=False):
    lw = 48; g = []
    for lab, n, k in b:
        t = text(lab, 20); g.append(row((f'<g transform="translate({(lw-t[1])/2:.1f} 0)">{t[0]}</g>', lw, t[2]), bar(n, k, blank=blank, fill=BLUE if len(g) == 0 else ORANGE), gap=12))
    return col(*g, gap=12)


def line(a, b, step, marks=(), w=420, small=0, blank=False, name=None):
    n = round((b-a)/step); out = f'<path d="M10 34H{w+10}" stroke="{INK}" stroke-width="2.5"/>'
    for i in range(n+1):
        x = 10+i*w/n; v = a+i*step
        if blank and i not in (0, n): continue
        out += f'<path d="M{x:.1f} 25V43" stroke="{INK}" stroke-width="2"/><text x="{x:.1f}" y="64" text-anchor="middle" font-size="18" font-family="Andika">{v}</text>'
    if not blank:
        for m in marks:
            x = 10+(m-a)/(b-a)*w
            out += f'<circle cx="{x:.1f}" cy="34" r="6" fill="{RED}"/><text x="{x:.1f}" y="18" text-anchor="middle" font-size="18" font-weight="700" font-family="Andika" fill="{RED}">{m}</text>'
    return out, w+30, 70


def grid(c, r, cut=0, u=22, fill=BLUE, cutrow=0):
    out = ''.join(f'<rect x="{x*u+1}" y="{y*u+1}" width="{u}" height="{u}" fill="{ORANGE if (cut and x >= cut) or (cutrow and y >= cutrow) else fill}" stroke="{INK}" stroke-width="1.2"/>' for x in range(c) for y in range(r))
    return out, c*u+2, r*u+2


def array(r, c, cut=0):
    u = 20; return ''.join(f'<circle cx="{x*u+9}" cy="{y*u+9}" r="7" fill="{ORANGE if cut and y >= cut else BLUE}" stroke="{INK}"/>' for x in range(c) for y in range(r)), c*u, r*u


def path(d, w, h, fill='none', color=INK, more=''):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>{more}', w, h


def red(d, wide=2.5, dash=''): return f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="{wide}" {"stroke-dasharray=" + chr(34) + dash + chr(34) if dash else ""}/>'
def box(w, h, fill='none', more=''): return path(f'M2 2H{w}V{h}H2Z', w+2, h+2, fill, INK, more)
def pie(n, k=1, r=48):
    import math
    out = f'<circle cx="{r+2}" cy="{r+2}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    p = lambda t: (r+2+r*math.sin(t*2*math.pi), r+2-r*math.cos(t*2*math.pi))
    x, y = p(k/n); out += f'<path d="M{r+2} {r+2}V2A{r} {r} 0 0 1 {x:.1f} {y:.1f}Z" fill="{BLUE}"/>'
    for i in range(n): x, y = p(i/n); out += f'<path d="M{r+2} {r+2}L{x:.1f} {y:.1f}" stroke="{INK}" stroke-width="2"/>'
    return out, 2*r+4, 2*r+4


def pencil(w, x=0, fill=BLUE): return f'<rect x="{x}" y="2" width="{w}" height="18" rx="4" fill="{fill}" stroke="{INK}" stroke-width="2"/>', x+w+4, 24
def lined(a, b, f=BLUE, g=ORANGE): s = col(pencil(a, fill=f), pencil(b, fill=g), center=False); return s[0]+red(f'M0 -8V{s[2]+8}'), s[1], s[2]
def ruler(n, a, b, u=50, unit='', blank=False):
    out = f'<rect x="5" y="34" width="{n*u+20}" height="36" fill="#fff8e1" stroke="{INK}" stroke-width="2"/>'
    for i in range(n+1): out += f'<path d="M{15+i*u} 34V46" stroke="{INK}" stroke-width="2"/><text x="{15+i*u}" y="64" font-size="16" text-anchor="middle" font-family="Andika">{i}</text>'
    if not blank:
        out += f'<rect x="{15+a*u}" y="10" width="{(b-a)*u}" height="16" rx="4" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/>'
        out += ''.join(f'<text x="{15+(a+i+.5)*u}" y="4" font-size="16" font-weight="700" text-anchor="middle" fill="{RED}" font-family="Andika">{i+1}</text>' for i in range(b-a))
    return f'<g transform="translate(0 12)">{out}</g>', n*u+30, 86


def hundred(n, fill=BLUE):
    u = 11; return ''.join(f'<rect x="{x*u+1}" y="{y*u+1}" width="{u}" height="{u}" fill="{fill if x*10+y < n else "#fff"}" stroke="{INK}" stroke-width=".7"/>' for x in range(10) for y in range(10)), 112, 112


def product(blank=False):
    u = 14; f = lambda x, y: '#fff' if blank else '#5f9e6e' if x < 3 and y < 2 else BLUE if x < 3 else '#f9dcb8' if y < 2 else '#fff'
    return ''.join(f'<rect x="{x*u+1}" y="{y*u+1}" width="{u}" height="{u}" fill="{f(x, y)}" stroke="{INK}" stroke-width=".7"/>' for x in range(10) for y in range(10)), 142, 142


def coords(blank=False):
    u = 26; o = 24; H = 6*u+8; out = ''
    for i in range(7):
        out += f'<path d="M{o+i*u} 8V{H}M{o} {8+i*u}H{o+6*u}" stroke="#9aa6b2" stroke-width="1"/><text x="{o+i*u}" y="{H+18}" text-anchor="middle" font-size="14" font-family="Andika">{i}</text>'
        if i: out += f'<text x="{o-8}" y="{H-i*u+5}" text-anchor="end" font-size="14" font-family="Andika">{i}</text>'
    out += f'<path d="M{o} 4V{H}H{o+6*u+6}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    if not blank:
        for x, y, dx in ((2, 5, 9), (5, 2, -10)):
            out += f'<circle cx="{o+x*u}" cy="{H-y*u}" r="5.5" fill="{RED}"/><text x="{o+x*u+dx}" y="{H-y*u-8}" text-anchor="{"start" if dx > 0 else "end"}" font-size="15" font-weight="700" fill="{RED}" font-family="Andika">({x}, {y})</text>'
    return out, o+6*u+44, H+24


def table(head, rows, blank=False, w=74):
    out = ''
    for i, r in enumerate([head]+rows):
        for j, c in enumerate(r):
            out += f'<rect x="{j*w+1}" y="{i*34+1}" width="{w}" height="34" fill="{"#eaf2fb" if not i else "#fff"}" stroke="{INK}" stroke-width="1.5"/>'
            if not i or not blank: out += f'<text x="{(j+.5)*w}" y="{i*34+24}" text-anchor="middle" font-size="{14 if not i else 20}" font-family="Andika" font-weight="700" fill="{RED if i else INK}">{c}</text>'
    return out, len(head)*w+2, (len(rows)+1)*34+2


def solid():
    u = 26; d = 13; out = ''                                    # 3 long, 4 high, 2 deep
    for y in range(4):
        for x in range(3): out += f'<rect x="{x*u+2}" y="{y*u+28}" width="{u}" height="{u}" fill="{BLUE}" stroke="{INK}" stroke-width="1.3"/>'
        for z in range(2): out += f'<path d="M{3*u+2+z*d} {y*u+28-z*d}l{d} {-d}v{u}l{-d} {d}Z" fill="#6ca6d4" stroke="{INK}" stroke-width="1.3"/>'
    for x in range(3):
        for z in range(2): out += f'<path d="M{x*u+2+z*d} {28-z*d}h{u}l{d} {-d}h{-u}Z" fill="#c4e0f5" stroke="{INK}" stroke-width="1.3"/>'
    t = f'font-size="18" font-weight="700" font-family="Andika" fill="{RED}"'
    return out + f'<text x="{1.5*u-3}" y="152" {t}>3</text><text x="{3*u+20}" y="140" {t}>2</text><text x="{3*u+36}" y="70" {t}>4</text>', 3*u+52, 158


ANG = lambda k: f'<path d="M{90*k} 90H4L{80*k} {90-54*k}" fill="none" stroke="{INK}" stroke-width="2.5"/><path d="M34 90A30 30 0 0 0 28.5 72.8" fill="none" stroke="{RED}" stroke-width="3"/>'
SQ = f'M1 1h11v11'
CORNERS = lambda w, h: red(f'M2 14H14V2M{w-12} 2V14H{w}M{w} {h-12}H{w-12}V{h}M14 {h}V{h-12}H2')


# the picture on the key; a second entry is the start that is already on the student page (else an empty space)
PICS = {
 'k-cc A': (lambda: row(dots(5), T('5'), dots(5, 3), T('5')),),
 'k-cc B': (lambda: col(row(dots(4, 6, size=40, fill=BLUE), T('4')), row(dots(6, 6, size=22, fill=ORANGE), T('6')), center=False),),
 'k-oa A': (lambda: col(row(dots(5, second=1), T('4 and 1')), row(dots(5, second=2), T('3 and 2'))),),
 'k-oa B': (lambda: col(row(dots(6, 6, second=3), T('3 and 3')), row(dots(6, 6, second=2), T('4 and 2'))),),
 'k-nbt A': (lambda: row(dots(14, ring=10), T('10 and 4')),),
 'k-nbt B': (lambda: row(dots(17, ring=10), T('10 and 7')),),
 'k-md A': (lambda: lined(200, 160),),
 'k-md B': (lambda: lined(260, 170, '#e57373', BLUE),),
 'k-g A': (lambda: row(path('M50 3L98 84H3Z', 100, 88, BLUE), path('M3 3H98L50 84Z', 100, 88, BLUE), gap=50),),
 'k-g B': (lambda: row(box(38, 38, BLUE), box(100, 100, BLUE), gap=50),),
 'g1-oa A': (lambda: row(dots(8, 4, second=3), T('='), dots(8, 4, second=4), gap=26),),
 'g1-oa B': (lambda: col(row(dots(9, 9), dots(2, fill=ORANGE), T('11')), row(dots(2, fill=ORANGE), dots(9, 9), T('11'))),),
 'g1-nbt A': (lambda: row(col(ten(3, 9), T('39')), col(ten(4, 2), T('42')), gap=80),),
 'g1-nbt B': (lambda: row(col(ten(5, 1), T('51')), col(ten(4, 8), T('48')), gap=80),),
 'g1-md A': (lambda: col(box(264, 60, '#dfe9f3'), grid(8, 1, u=33, fill=ORANGE)),),
 'g1-md B': (lambda: col(pencil(230), grid(7, 1, u=33, fill=ORANGE)),),
 'g1-g A': (lambda: row(pie(2), pie(4), gap=60),),
 'g1-g B': (lambda: path('M50 3L98 84H3Z', 100, 88),),
 'g2-oa A': (lambda: pairs(9),),
 'g2-oa B': (lambda: pairs(14),),
 'g2-nbt A': (lambda: row(col(ten(0, 0, 2), T('298: 2 hundreds')), col(ten(0, 0, 3), T('304: 3 hundreds')), gap=50),),
 'g2-nbt B': (lambda: row(ten(6, 0), T('+'), dots(12, 5, size=16, ring=10), T('= 72')),),
 'g2-md A': (lambda: col(box(362, 34, '#dfe9f3'), bar(3, 3, labels='1 ft', h=30), bar(36, 36, h=16, fill=ORANGE)),),
 'g2-md B': (lambda: ruler(6, 1, 5), lambda: ruler(6, 1, 5, blank=True)),
 'g2-g A': (lambda: row(box(100, 100, BLUE, red('M51 2V100M2 51H100')), box(100, 100, BLUE, red('M26.5 2V100M51 2V100M75.5 2V100')), gap=60),),
 'g2-g B': (lambda: box(240, 90, BLUE, red('M81 2V90M161 2V90')),),
 'g3-oa A': (lambda: row(array(4, 6), array(6, 4), gap=70),),
 'g3-oa B': (lambda: row(array(7, 6, 5), col(T('5 × 6 = 30'), T('2 × 6 = 12'), gap=40), gap=30),),
 'g3-nbt A': (lambda: line(300, 400, 10, (348,)), lambda: line(300, 400, 10, blank=True)),
 'g3-nbt B': (lambda: line(400, 500, 10, (462,)), lambda: line(400, 500, 10, blank=True)),
 'g3-nf A': (lambda: bars(('1/3', 3, 1), ('1/6', 6, 1)), lambda: bars(('1/3', 3, 1), ('1/6', 6, 1), blank=True)),
 'g3-nf B': (lambda: bars(('1/2', 2, 1), ('3/6', 6, 3)), lambda: bars(('1/2', 2, 1), ('3/6', 6, 3), blank=True)),
 'g3-md A': (lambda: row(grid(5, 1, u=28), grid(3, 3, u=28, fill=ORANGE), gap=60),),
 'g3-md B': (lambda: row(grid(7, 4, 5), col(T('4 × 5 = 20'), T('4 × 2 = 8')), gap=40),),
 'g3-g A': (lambda: box(110, 110, BLUE, CORNERS(110, 110)),),
 'g3-g B': (lambda: grid(5, 2, u=36),),
 'g4-oa A': (lambda: col(row(text('Ali'), bar(1, 1, 70, labels='3')), row(text('Sara'), bar(4, 4, 280, labels='3', fill=ORANGE)), center=False),),
 'g4-oa B': (lambda: array(3, 3),),
 'g4-nbt A': (lambda: table(['thousands', 'hundreds', 'tens', 'ones'], [list('5300'), ['', '5', '3', '0']], w=88), lambda: table(['thousands', 'hundreds', 'tens', 'ones'], [[''] * 4] * 2, True, w=88)),
 'g4-nbt B': (lambda: table(['×', '20', '3'], [['10', '200', '30'], ['4', '80', '12']], w=88),),
 'g4-nf A': (lambda: bar(5, 3, second=1), lambda: bar(5, 0)),
 'g4-nf B': (lambda: row(col(hundred(35), text('0.35')), col(hundred(40, ORANGE), text('0.4')), gap=70), lambda: row(col(hundred(0), text('0.35')), col(hundred(0), text('0.4')), gap=70)),
 'g4-md A': (lambda: row((ANG(1), 94, 94), (ANG(1.6), 150, 94), gap=70),),
 'g4-md B': (lambda: row(T('4 cm'), col(T('6 cm'), box(180, 120, BLUE)), gap=10),),
 'g4-g A': (lambda: row(path('M2 20H160M2 60H160', 162, 80), path('M2 12L160 34M2 72L160 46', 162, 84, more=red('M160 34L198 39.5M160 46L198 39.8', dash='5 4')), gap=80),),
 'g4-g B': (lambda: box(220, 110, BLUE, red('M111 -6V118M-6 56H228', dash='8 5')),),
 'g5-oa A': (lambda: row(col(text('2 × (3 + 4)'), T('2 × 7'), T('14')), col(text('2 × 3 + 4'), T('6 + 4'), T('10')), gap=90),),
 'g5-oa B': (lambda: table(['Sara', 'Omar'], [['0', '0'], ['2', '6'], ['4', '12'], ['6', '18']], w=100), lambda: table(['Sara', 'Omar'], [[''] * 2] * 4, True, w=100)),
 'g5-nbt A': (lambda: product(), lambda: product(True)),
 'g5-nbt B': (lambda: row(col(hundred(70), text('0.7')), col(hundred(65, ORANGE), text('0.65')), gap=70),),
 'g5-nf A': (lambda: bar(8, 4, labels='1'),),
 'g5-nf B': (lambda: bars(('1/2', 6, 3), ('1/3', 6, 2)), lambda: bars(('1/2', 6, 3), ('1/3', 6, 2), blank=True)),
 'g5-md A': (solid,),
 'g5-md B': (lambda: bar(3, 3, labels='100 cm', w=420),),
 'g5-g A': (coords, lambda: coords(True)),
 'g5-g B': (lambda: box(110, 110, BLUE, red('M56 -5V9M56 103V117M-5 56H9M103 56H117', 3)),),
}

CSS = '''
.xp { position: absolute; left: 0; right: 0; top: 0; bottom: 0; border: 1.2px solid #2a62a8; padding: 4mm 5mm; font-family: Andika, sans-serif; box-sizing: border-box; color: #111 }
.xp .xchip { float: right; font: 700 7.5pt Andika; color: #3d4752; background: #eef2f7; border: 1px solid #9aa6b2; border-radius: 1.5mm; padding: .2mm 1.3mm; margin: 1mm 0 1mm 3mm }
.xp .opt { font-size: 10.5pt; color: #3d4752; margin: 0 0 3mm }
.xp .q { font-size: 15pt; font-weight: 700; line-height: 1.4; padding-left: 10mm; position: relative; margin: 0 0 4mm }
.xp .q .n { position: absolute; left: 0; top: .6mm; width: 7mm; height: 7mm; border-radius: 50%; background: #1565c0; color: #fff; text-align: center; font-size: 12pt; line-height: 7mm }
.xp h3 { font-size: 13pt; color: #1c5fb0; margin: 0 0 2mm; font-weight: 700 }
.xp .draw { height: 72mm; text-align: center; margin: 0 0 4mm; border: 1px solid #b8c4d0; border-radius: 2mm; box-sizing: border-box; padding: 3mm }
.xp .draw svg { overflow: visible }
.xp .w { font-size: 16pt; line-height: 1.95; margin: 0 }
.xp .w u { display: inline-block; text-decoration: none; border-bottom: 1.6px solid #222; min-width: 26mm; height: 7mm; vertical-align: -1mm }
.xp .w u.long { width: 118mm } .xp .w u.all { width: 168mm }
.xp .w b { color: #c62828 }
.xp .mark { border: 1.6px solid #c62828; border-radius: 3mm; padding: 2.5mm 4mm; margin-top: 3mm; font-size: 11pt; line-height: 1.5 }
.xp .mark b.h { color: #c62828 }
.xp .fr { display: inline-block; vertical-align: middle; text-align: center; line-height: 1.1 }
.xp .fr i { display: block; font-style: normal; padding: 0 1mm } .xp .fr i + i { border-top: 1.6px solid currentColor }
'''


def words(s):
    return re.sub(r'\b(\d+)/(\d+)\b', r'<span class="fr"><i>\1</i><i>\2</i></span>', html.escape(s, quote=False))


def picture(p):
    s, w, h = p; k = min(2.2, 470/w, 200/h)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" style="width:{w*k:.0f}px;height:{h*k:.0f}px;margin-top:{max(0, (236-h*k)/2):.0f}px">{s}</svg>'


def verdict(q, yes):
    """the first sentence, and the words that go in its blank"""
    m = re.search(r'Is (\w+) right\?$', q)
    if m: return m[1] + ' is', 'right' if yes else 'not right'
    return 'Yes or no?', 'Yes' if yes else 'No'


def cell(r, key):
    d, v, std, yes, q, draw, sent, why, listen = r; yes = yes == 'yes'
    pic = PICS[d + ' ' + v]
    art = picture(pic[0]()) if key else picture(pic[1]()) if len(pic) > 1 else ''
    start, ans = verdict(q, yes)
    blank = lambda a: f'<b>{words(a)}</b>' if key else '<u></u>'
    said = ''.join(blank(p[1:-1]) if p.startswith('[') else words(p) for p in re.split(r'(\[[^\]]*\])', sent))
    out = f'<div class="xp"><span class="xchip">{std}</span><p class="opt">Challenge: draw it, then say why.' + (' The teacher reads the question aloud.' if d[0] == 'k' or d[:2] == 'g1' else '') + '</p>'
    out += f'<p class="q"><span class="n">1</span>{words(q)}</p><h3>{words(draw)}</h3><div class="draw">{art}</div><h3>Write it, or tell your teacher.</h3>'
    out += f'<p class="w">{start} {blank(ans)}{"." if start.endswith("is") else ""}</p><p class="w">{said}</p>'
    out += f'<p class="w">I know because ' + (f'<b>{words(why)}.</b></p>' if key else '<u class="long"></u></p><p class="w"><u class="all"></u></p>')
    if key:
        good, bad = (f'Says {start} {ans}', f'Says {start} {"not right" if yes else "right"}') if start.endswith('is') else (f'Says {ans.lower()}', f'Says {"no" if yes else "yes"}')
        out += (f'<div class="mark"><b class="h">Marking (not part of the domain assessment)</b><br><b>2</b> &nbsp;{good} AND gives a reason. A correct drawing or a spoken reason counts.<br>'
                f'<b>1</b> &nbsp;{good}. No reason, or the reason is not clear.<br><b>0</b> &nbsp;{bad}, or no answer.<br><b>Listen for:</b> “{words(listen)}”</div>')
    return out + '</div>'


def page(d, rows, key):
    src = open(os.path.join(ROOT, 'lessons', 'tests', 'domain-' + d, 'pre.html'), encoding='utf-8').read()
    head = src[:src.index('<body')].replace('</head>', f'<style>{CSS}</style></head>')
    body = re.search(r'<body[^>]*>', src)[0]
    top = re.search(r'<div class="phead">.*?</small></div></div>', src, re.S)[0]
    top = re.sub(r'Page 1 of \d+', '', top).replace('Domain assessment:', 'Explain your thinking:')
    foot = re.search(r'<div class="pfoot"><span>(.*?)</span>', src)[1]
    out = ''
    for r in rows:
        ver = 'Version ' + r[1]; t = top.replace('Version A', ver)
        if key: t = t.replace(f'<span class="frm">{ver}</span>', f'<span class="frm">{ver}</span><span class="frm kk">Answer key</span>')
        out += f'<div class="page">{t}<div class="pbody" style="height:923px;top:149px">{cell(r, key)}</div><div class="pfoot"><span>{foot.replace("Version A", ver).replace("Domain assessment", "Challenge: explain page")}</span></div></div>'
    return head + body + '<div id="pages" data-level="0">' + out + '</div></body></html>'


def main(only):
    from weasyprint import HTML
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration(); doms = {}
    for r in ROWS:
        r = r.split('|'); assert len(r) == 9, r; doms.setdefault(r[0], []).append(r)
    for d, rs in doms.items():
        if only and 'domain-' + d not in only: continue
        folder = os.path.join(ROOT, 'lessons', 'tests', 'domain-' + d)
        for name, rows, key in (('explain-pre', rs[:1], False), ('explain-pre-key', rs[:1], True), ('explain-post', rs[1:], False), ('explain-post-key', rs[1:], True)):
            doc = HTML(string=page(d, rows, key), base_url=folder + '/').render(font_config=fc)
            if len(doc.pages) != len(rows): sys.exit(f'{d} {name}: {len(doc.pages)} pages')
            doc.write_pdf(os.path.join(folder, name + '.pdf'))
        print('domain-' + d, flush=True)
    p = os.path.join(ROOT, 'lessons', 'tests', 'domain-exams.json'); D = json.load(open(p, encoding='utf-8'))
    for e in D['exams']:
        f = {k: f'{e["slug"]}/explain-{k}.pdf' for k in ('pre', 'post', 'pre-key', 'post-key')}
        if all(os.path.exists(os.path.join(os.path.dirname(p), x)) for x in f.values()): e['files']['explain'] = {**{k.replace('-', '_'): v for k, v in f.items()}, 'ask': [r[4] for r in doms[e['slug'][7:]]]}
    json.dump(D, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


if __name__ == '__main__': main(sys.argv[1:])
