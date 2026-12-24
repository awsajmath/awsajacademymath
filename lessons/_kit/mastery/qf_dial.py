"""Mastery Practice: read a scale (g, kg) and a jug (mL, L), draw the arrow or the water, more and less, compare 2 (Grades 1 to 3)."""
from qf_base import *
from qf_best import unitT
R = lambda a, b, k=1: list(range(a, b, k))
def rd(d, r, V, name=None): return readT(d, supply(r, V), name or d.nr)
def rt(d, r, w, V): return rightT(d, supply(r, V), w, r)
L_ = {
    'g2-measure-mass-in-grams': lambda r, w: [rd(Dial(500, 100, 'g', 2), r, R(50, 500, 50)), rt(Dial(100, 20, 'g', 2), r, w, R(10, 100, 10)), unitT('g', r)],
    'g2-measure-mass-in-kilograms-and-grams': lambda r, w: [rd(Dial(4000, 1000, 'g', 10, two=('kg', 'g')), r, [v for v in R(1100, 4000, 100) if v % 1000]), changeT(Dial(4000, 1000, 'g', 10, two=('kg', 'g')), r, w, R(400, 3900, 100), [200, 300, 400, 500]), rt(Dial(4000, 1000, 'g', 10, two=('kg', 'g')), r, w, [v for v in R(1200, 3900, 100) if v % 1000])],
    'g2-measure-capacity-and-volume-in-millilitres': lambda r, w: [rd(Jug(1000, 200, 'mL', 2), r, R(100, 1000, 100)), rd(Jug(500, 100, 'mL'), r, R(50, 500, 50) , 'Between 2 marks'), changeT(Jug(1000, 200, 'mL', 2), r, w, R(100, 1100, 100), [100, 200, 300, 400])],
    'g2-measure-capacity-and-volume-in-litres-and-millilitres': lambda r, w: [rd(Jug(1000, 100, 'mL', lab=200), r, R(100, 1000, 100)), rd(Jug(3000, 1000, 'mL', 10, two=('L', 'mL')), r, [v for v in R(1100, 3000, 100) if v % 1000], 'Read liters and milliliters'), changeT(Jug(1000, 100, 'mL', lab=200), r, w, R(100, 1100, 100), [100, 200, 300])],
    'g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l': lambda r, w: [rd(Dial(1000, 200, 'g', 4), r, R(50, 1000, 50)), rd(Jug(1000, 200, 'mL', 4), r, R(50, 1000, 50)), unitT(r.choice(['mL']), r)],
}
def lessons():
    I = index(); O = {}
    for g, f in L_.items(): r = random.Random(g); O[g] = lesson(g, I[g], f(r, names(r)))
    return O
