"""Placement on the handoff 6.3 worked example (SAMPLE rows only) gives the same results as the record Sheet.

    python3 -m unittest tests.test_placement      (from lessons/_kit)
"""
import os, sys, json, unittest
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if B not in sys.path: sys.path.insert(0, B)
from tests import placement as P
from tests import normalize as N
from tests import strand_ladders as SL

# handoff 6.3: student, grade, strand pre scores, Secure at, Start at, Grades below, Recommended
SAMPLES = [
    ('SAMPLE A', 'G5', {'G1': 3, 'G2': 3, 'G3': 2, 'G4': 1}, 'G3', 'G4', 1, 'Grade level, support from G4'),
    ('SAMPLE B', 'G5', {'G3': 3, 'G4': 3, 'G5': 2}, 'G5', 'Beyond G5', -1, 'Grade level'),
    ('SAMPLE C', 'G5', {'G1': 2, 'G2': 1}, 'G1', 'G2', 3, 'Intervention, start at G2'),
    # lower-grade fixtures (6.3, last sentence)
    ('SAMPLE D (G1, fails PK)', 'G1', {'PK': 1}, 'None yet', 'PK', 2, 'Intervention, start at PK'),
    ('SAMPLE E (G1, secure at PK only)', 'G1', {'PK': 2, 'K': 1}, 'PK', 'K', 1, 'Teacher check'),
    # A2 (every test starts at PK): a full run from PK
    ('SAMPLE F (G4, from PK)', 'G4', {'PK': 3, 'K': 3, 'G1': 3, 'G2': 2, 'G3': 0}, 'G2', 'G3', 1, 'Grade level, support from G3'),
]


class TestPlacement(unittest.TestCase):
    def test_samples(self):
        for name, g, sc, sec, st, gb, rec in SAMPLES:
            with self.subTest(name):
                p = P.place(g, sc)
                self.assertEqual(p['secure_at'], sec)
                self.assertEqual(p['start_at'], st)
                self.assertEqual(p['grades_below'], gb)
                self.assertEqual(P.recommended(g, sc), rec)

    def test_post_and_gain(self):
        # SAMPLE C post strand: G2 3, G3 1 -> Start at G3, Grades gained 1
        self.assertEqual(P.start_at({'G2': 3, 'G3': 1}), 'G3')
        self.assertEqual(P.grades_gained('G2', P.start_at({'G2': 3, 'G3': 1})), 1)

    def test_stop_rule(self):
        self.assertEqual(P.given_by_stop_rule({'PK': 3, 'K': 2, 'G1': 1, 'G2': 3, 'G3': 3}), {'PK': 3, 'K': 2, 'G1': 1})
        self.assertEqual(P.given_by_stop_rule({'PK': 0, 'K': 3}), {'PK': 0})
        self.assertEqual(P.start_at(P.given_by_stop_rule({'PK': 3, 'K': 2, 'G1': 1, 'G2': 3})), 'G1')

    def test_climb(self):
        # Tim, 13 Dec: start 3 grades below, stop after 2 grades missed in a row
        self.assertEqual(P.start_grade('G5'), 'G2'); self.assertEqual(P.start_grade('G2'), 'PK'); self.assertEqual(P.start_grade('K'), 'PK')
        c = P.climb('G5', {'G2': 3, 'G3': 2, 'G4': 1, 'G5': 0})
        self.assertEqual((c['working_level'], c['grades_below'], c['pathway']), ('G4', 1, False))
        c = P.climb('G5', {'G2': 1, 'G3': 3, 'G4': 0, 'G5': 3})          # G2 missed, G3 passed, G4 missed, G5 kept (not 2 in a row)
        self.assertEqual((c['working_level'], c['grades_below'], c['pathway'], list(c['given'])), ('G2', 3, True, ['G2', 'G3', 'G4', 'G5']))
        c = P.climb('G5', {'G2': 1, 'G3': 0, 'G4': 3})                    # stop after G2 and G3 missed
        self.assertEqual(list(c['given']), ['G2', 'G3'])
        c = P.climb('G4', {'K': 2, 'G1': 1})                              # G1 missed first: went down to K, passed
        self.assertEqual((c['start'], c['working_level'], c['grades_below']), ('G1', 'G1', 3))
        self.assertEqual(P.climb('G3', {'K': 3, 'G1': 3, 'G2': 3, 'G3': 2})['working_level'], 'G4')

    def test_blank(self):
        self.assertEqual(P.secure_at({}), '')
        self.assertEqual(P.recommended('G5', {}), 'Give strand pre-test')


class TestNormalize(unittest.TestCase):
    def test_kinds(self):
        self.assertTrue(N.correct('6948', dict(kind='number', answer='6948', accept=['6,948'])))
        self.assertTrue(N.correct('6,948', dict(kind='number', answer='6948', accept=[])))
        self.assertTrue(N.correct(' 6 948 ', dict(kind='number', answer='6948', accept=[])))
        self.assertTrue(N.correct('QR34', dict(kind='money', answer='QR 34', accept=[])))
        self.assertTrue(N.correct('34 QR', dict(kind='money', answer='QR 34', accept=[])))
        self.assertTrue(N.correct('¾', dict(kind='fraction', answer='3/4', accept=[])))
        self.assertTrue(N.correct('3 / 4', dict(kind='fraction', answer='3/4', accept=[])))
        self.assertTrue(N.correct('9 centimeters', dict(kind='measure', answer='9 cm', accept=[])))
        self.assertTrue(N.correct('9cm', dict(kind='measure', answer='9 cm', accept=[])))
        self.assertTrue(N.correct('4:30', dict(kind='time', answer='4:30', accept=[])))
        self.assertFalse(N.correct('4.30', dict(kind='time', answer='4:30', accept=[])))
        self.assertTrue(N.correct('Even', dict(kind='choice', answer='Even', accept=['even'])))
        self.assertTrue(N.correct('145 R2', dict(kind='text', answer='145 r 2', accept=['145 r2'])))
        self.assertFalse(N.correct('', dict(kind='number', answer='0', accept=[])))


class TestLadders(unittest.TestCase):
    def test_rungs_and_scoring(self):
        items = json.load(open(os.path.join(B, 'tests', 'strand_items.json'), encoding='utf-8'))['items']
        for slug in {it['strand_slug'] for it in items}:
            for form in 'AB':
                rs = SL.rungs(items, slug, form)
                self.assertEqual([r['grade'] for r in rs], SL.GRADES)
                self.assertTrue(all(len(r['items']) == 3 for r in rs))
        rs = SL.rungs(items, 'counting-place-value', 'A')
        answers = {it['id']: it['answer'] for r in rs[:3] for it in r['items']}       # PK, K, G1 all right
        answers.update({rs[3]['items'][0]['id']: rs[3]['items'][0]['answer']})     # G2: 1 right
        res = SL.score(rs, answers, student_grade='G3')
        self.assertEqual(res['scores'], {'PK': 3, 'K': 3, 'G1': 3, 'G2': 1})
        self.assertEqual((res['secure_at'], res['start_at'], res['grades_below']), ('G1', 'G2', 1))
        self.assertEqual(SL.check(items), [])


if __name__ == '__main__':
    unittest.main()
