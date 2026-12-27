"""Grade 1 shapes: the wrong answers of the exits that goal_match changed (match names, draw 5 sides, sort with a rule, repeating part)."""
from kit import *
import g1_1, g1_3
from g1_1 import penta, tx
from g1_3 import P2

D = {}

CARDS = 'a cube, a cone and a paper square'
MATCH = SH(dict(t='cone', c='o', l='cone: B'), dict(t='square', c='g', l='square: C'), dict(t='cube', c='y', l='cube: A'))
D['g1-recognise-2d-and-3d-shapes'] = [Q('cone B, square C, cube A', 'B, C, A', [
    W('A for the square', 'Named the cube by its face', 'Saw a square on the cube. That square is only 1 face. The cube is solid.', 'Flat: square. Solid: cube.', [
        S('Show the cube and the square', SH(dict(t='cube', c='y', l='A: solid'), dict(t='square', c='g', l='C: flat')), '“Can I hold it? A is **solid**. C is **flat**.”'),
        S('Look at 1 face of the cube', SH(dict(t='cube', c='y', l='cube'), dict(t='square', c='y', l='1 face')), '“The square is only **1 face** of the cube.”'),
        S('Match all 3 names', MATCH, '“The flat one is the **square**: C. The cube is **A**.”')], ('Show a box, all faces square. Square or cube?', 'cube', 'square'), use=CARDS),
    W('A for the cone', 'Mixed up cone and cube', 'Mixed up the 2 words. Cone and cube both start with **c**.', 'A cone has a point. A cube has square faces.', [
        S('Touch the point', SH(dict(t='cone', c='o', l='cone'), z=130), '“It has a **point**. It is a **cone**.”'),
        S('Compare with the cube', SH(dict(t='cone', c='o', l='cone: point'), dict(t='cube', c='y', l='cube: no point')), '“This one has square faces. It is a **cube**.”'),
        S('Match all 3 names', MATCH, '“The cone is **B**. The cube is **A**.”')], ('Show a party hat. Is it a cone or a cube?', 'cone', 'cube'), use=CARDS)], short='Match the names'),
    g1_1.D['g1-recognise-2d-and-3d-shapes'][1]]

D['g1-draw-2d-shapes'] = [Q('5 straight sides, 5 vertices', '5', [
    W('4', 'Missed the first vertex', 'Counted 4 vertices. Did not count the vertex where the shape starts.', 'Put a dot on each vertex. Count the dots.', [
        S('Count the sides', penta(), '“1, 2, 3, 4, **5** sides.”'),
        S('Put a dot on each vertex', SH(dict(t='pentagon', dots=1), z=140), '“Start at the top. 1, 2, 3, 4, **5** dots.”'),
        S('Compare sides and vertices', TB(['sides', 'vertices'], ['5', '5'], h=1, z=34, hi=[(1, 1)]), '“5 sides and **5** vertices. The numbers are the same.”')], ('Draw a triangle. How many vertices?', '3', '2'), use='a ruler and 5 counters'),
    W('Drew 4 sides', 'Stopped 1 side too soon', 'Drew 4 sides and closed the shape. It needs 1 more side.', 'Count each side as you draw it.', [
        S('Count while you draw', penta(4), '“1, 2, 3, 4. I need 5. **1 more**.”'), S('Draw side 5', penta(), '“**5**. Now I am back at the start.”'),
        S('Count the vertices', SH(dict(t='pentagon', dots=1), z=140), '“1, 2, 3, 4, **5**. It has 5 vertices.”')], ('Draw a shape with 6 straight sides. Count them.', '6 sides', '5 sides'), use='a ruler, sticks or straws'),
    W('Left a gap', 'Did not close the shape', 'Drew 5 lines, but the last line does not meet the first line. A shape has no gap.', 'The last side must touch the first side.', [
        S('Find the gap', penta(5, True), '“Can an ant walk out? Yes, here. It is **open**.”'), S('Close the gap', penta(), '“Start on the last vertex. Stop on the first vertex.”'),
        S('Count the vertices', SH(dict(t='pentagon', c='y', dots=1), z=140), '“It is closed. 5 straight sides and **5** vertices.”')], ('Draw a triangle with 3 straight lines.', '3 sides, closed', '3 lines, a gap'), use='a ruler and a pencil')])]

CH = [[12, 5], [85, 5], [52, 34], [52, 66], [85, 95], [12, 95]]
def nf(P, N, fill):
    """A shape with a number beside each side, outside the shape, so no number is on a line."""
    s = f"<path d='M{' L'.join(f'{x} {y}' for x, y in P)}Z' fill='{fill}' stroke='#222' stroke-width='4' stroke-linejoin='round'/>"
    return SV(176, 206, "<g transform='translate(2 10)'>" + s + ''.join(tx(x, y, i + 1, 24) for i, (x, y) in enumerate(N)) + '</g>')
cn = lambda: nf([(34, 26), (136, 26), (92, 70), (92, 110), (136, 154), (34, 154)], [(85, 18), (132, 64), (108, 98), (132, 134), (85, 178), (16, 98)], '#7C9CC8')
an = lambda: nf([(28, 50), (142, 50), (142, 130), (28, 130)], [(85, 42), (156, 98), (85, 154), (12, 98)], '#F3C969')
dn = lambda: nf([(85, 8), (130, 65), (85, 174), (40, 65)], [(122, 36), (124, 132), (46, 132), (48, 36)], '#8FBF93')
KT = [[50, 3], [80, 38], [50, 97], [20, 38]]
RT = [[4, 25], [96, 25], [96, 75], [4, 75]]
A4, D4 = dict(p=RT, c='y'), dict(p=KT, c='g')
B6, C6 = dict(t='hexagon', c='r'), dict(p=CH, c='b')
GROUPS = SH(dict(A4, l='A: 4 sides'), dict(D4, l='D: 4 sides'), dict(B6, l='B: 6 sides'), dict(C6, l='C: 6 sides'), per=2, z=62)
ST = '4 paper shapes and straws'
D['g1-sort-2d-shapes'] = [Q('A, D: 4 sides. B, C: 6 sides', 'A, D: 4. B, C: 6', [
    W('A, C and B, D', 'Went by the look', 'Did not count the sides. C does not look like B, but it has 6 sides too.', 'Count the sides. Then sort.', [
        S('Count the sides of C', cn(), '“1, 2, 3, 4, 5, **6** sides.”'),
        S('Compare C with B', MM((SH(dict(B6, sides=1), z=110), 'B: 6'), (cn(), 'C: 6')), '“B has 6 sides. C has 6 sides. They go **together**.”'),
        S('Sort all 4 shapes', GROUPS, '“A and D: **4** sides. B and C: **6** sides.”')], ('Draw a thin triangle and a wide triangle. Same group?', 'Yes, 3 sides', 'No'), use=ST),
    W('5 sides for C', 'Missed 1 side of C', 'Counted 5 sides on C. It is easy to miss 1 of the 3 sides that go in.', 'Make a mark on each side.', [
        S('Mark each side', cn(), '“I mark each side one time: 1, 2, 3, 4, 5, **6**.”'),
        S('Count the vertices to check', SH(dict(C6, dots=1), z=150), '“1, 2, 3, 4, 5, **6** vertices. So 6 sides.”'),
        S('Sort all 4 shapes', GROUPS, '“B and C have **6** sides. A and D have **4** sides.”')], ('Draw a hexagon. How many sides?', '6', '5'), use=ST),
    W('No rule', 'Sorted, but gave no rule', 'The groups are right, but the 2 boxes are empty. The rule says what is the same in a group.', 'Ask: what is the same in this group?', [
        S('Look at A and D', MM((an(), 'A'), (dn(), 'D')), '“What is the same? Both have **4** sides.”'),
        S('Look at B and C', MM((SH(dict(B6, sides=1), z=110), 'B'), (cn(), 'C')), '“What is the same? Both have **6** sides.”'),
        S('Write the rule', TB(['A, D', 'B, C'], ['4 sides', '6 sides'], h=1, z=30, hi=[(1, 0), (1, 1)]), '“The rule is **4 sides** and **6 sides**.”')], ('Sort 2 triangles and 2 squares. What is the rule?', '3 sides, 4 sides', 'no rule'), use=ST)])]

N3 = ['circle', 'triangle', 'square']
RING = SH(*[dict(x, ring=1) for x in P2], *P2, per=6)
D['g1-make-patterns-with-2d-and-3d-shapes'] = [Q('circle, triangle, square, then circle', 'circle', [
    W('Circled 2 shapes', 'Left out the square', 'Circled only circle, triangle. The square repeats too.', 'Stop when the first shape comes again.', [
        S('Say the pattern', SH(*P2, *P2, per=6), '“Circle, triangle, square, **circle** ... It starts again here.”'),
        S('Circle the repeating part', RING, '“Circle, triangle, **square**. 3 shapes repeat.”'),
        S('Match the 2 lines', SH(*[dict(x, l=w) for x, w in zip(P2, N3)], *P2, per=3), '“The part comes again, the same. Next is a **circle**.”')], ('Draw: star, star, heart, star, star, heart. What repeats?', 'star, star, heart', 'star, star'), use='shape cards'),
    W('Drew a square', 'Copied the last shape', 'Drew the **last** shape again. The pattern starts again after the square.', 'After the square, start again.', [
        S('Say the pattern', SH(*P2, *P2, per=6), '“Say it with me: circle, triangle, square, circle, triangle, square ...”'),
        S('Find the part that repeats', RING, '“These **3** shapes repeat. Then we start again.”'),
        S('Start again', SH(*P2, dict(P2[0], ring=1), per=4), '“Square ... and back to the start: **circle**.”')], ('Draw: star, heart, star, heart. What is next?', 'star', 'heart'), use='shape cards')], short='Repeating part, next shape'),
    g1_3.D['g1-make-patterns-with-2d-and-3d-shapes'][1]]
