"""Tests for tests/normalize.py: every kind (handoff section 5.5). Run: cd lessons/_kit && python3 -m unittest tests.test_normalize"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tests.normalize import matches, derive, kind_of, normalize, KINDS, DEFAULT_RULES


def item(kind, *accept, rules=None):
    return dict(kind=kind, accept=list(accept), normalize=rules or DEFAULT_RULES[kind])


class Kinds(unittest.TestCase):
    def test_every_kind_has_rules(self):
        self.assertEqual(set(KINDS), set(DEFAULT_RULES))

    def test_number(self):
        it = item('number', '4,240')
        for r in ('4,240', '4240', ' 4240 ', '4 240', '4240.', '04240'):
            self.assertTrue(matches(r, it), r)
        for r in ('4,204', '424', '42,40x'):
            self.assertFalse(matches(r, it), r)
        self.assertTrue(matches('0.50', item('number', '0.5')))
        self.assertTrue(matches('300+40+6', item('number', '300 + 40 + 6')))

    def test_text(self):
        it = item('text', 'Rhombus')
        for r in ('rhombus', ' RHOMBUS ', 'Rhombus.'):
            self.assertTrue(matches(r, it), r)
        self.assertFalse(matches('square', it))
        self.assertTrue(matches('3  hundreds 4 tens', item('text', '3 hundreds 4 tens')))

    def test_choice(self):
        it = item('choice', '3,405')
        self.assertTrue(matches('3405', it))
        self.assertTrue(matches(' 3,405', it))
        self.assertFalse(matches('3,450', it))

    def test_money(self):
        it = item('money', '5 QR')
        for r in ('QR 5', '5 QR', '5QR', 'qr5', '5 riyals', '5 qr.'):
            self.assertTrue(matches(r, it), r)
        self.assertFalse(matches('5 dh', it))
        dh = item('money', '75 dh')
        for r in ('75dh', '75 dirhams', 'dh 75'):
            self.assertTrue(matches(r, dh), r)
        both = item('money', '3 QR 25 dh')
        self.assertTrue(matches('QR 3 and 25 dh', both))
        self.assertTrue(matches('3QR, 25dh', both))

    def test_time(self):
        it = item('time', '3:05')
        for r in ('3:05', '03:05', ' 3:05 '):
            self.assertTrue(matches(r, it), r)
        self.assertFalse(matches('3.05', it))                       # only where the item says so
        self.assertTrue(matches('3.05', item('time', '3:05', rules=DEFAULT_RULES['time'] + ['time_dot'])))
        self.assertTrue(matches("7 o'clock", item('time', '7:00')))
        self.assertTrue(matches('4:30 p.m.', item('time', '4:30 pm')))

    def test_fraction(self):
        it = item('fraction', '3/4')
        for r in ('3/4', '3 / 4', '¾', '3⁄4'):
            self.assertTrue(matches(r, it), r)
        self.assertFalse(matches('4/3', it))
        self.assertFalse(matches('6/8', it))                         # equivalent forms only when accept lists them
        mixed = item('fraction', '1 1/2')
        for r in ('1 1/2', '1½', '1 ½', '1 and 1/2'):
            self.assertTrue(matches(r, mixed), r)

    def test_measure(self):
        it = item('measure', '12 cm')
        for r in ('12 cm', '12cm', '12 centimeters', '12 centimetres', '12 CM'):
            self.assertTrue(matches(r, it), r)
        self.assertFalse(matches('12 m', it))
        self.assertTrue(matches('1,500 grams', item('measure', '1500 g')))
        self.assertTrue(matches('24 square centimeters', item('measure', '24 sq cm')))
        self.assertTrue(matches('24 cm²', item('measure', '24 sq cm')))
        self.assertTrue(matches('45 minutes', item('measure', '45 min')))


class Derive(unittest.TestCase):
    def test_kinds(self):
        self.assertEqual(kind_of('4,240'), 'number')
        self.assertEqual(kind_of('5 QR'), 'money')
        self.assertEqual(kind_of('3:05'), 'time')
        self.assertEqual(kind_of('3/4'), 'fraction')
        self.assertEqual(kind_of('12 cm'), 'measure')
        self.assertEqual(kind_of('rhombus'), 'text')

    def test_one_box(self):
        k, acc, rules = derive(['4,240'], [])
        self.assertEqual(k, 'number'); self.assertIn('4240', acc)
        self.assertTrue(matches('4 240', dict(kind=k, accept=acc, normalize=rules)))

    def test_stacked_fraction_markup(self):
        h = '<span class="frac"><span class="n">3</span><span class="d">8</span></span>'
        k, acc, _ = derive([h], [])
        self.assertEqual((k, acc[0]), ('fraction', '3/8'))

    def test_boxes_and_choices(self):
        k, acc, rules = derive(['700', '40', '6'], [])
        it = dict(kind=k, accept=acc, normalize=rules)
        self.assertTrue(matches('700, 40, 6', it)); self.assertTrue(matches('700 40 6', it))
        k, acc, rules = derive([], ['3,405'])
        self.assertEqual(k, 'choice')
        self.assertTrue(matches('3405', dict(kind=k, accept=acc, normalize=rules)))

    def test_money_variants(self):
        k, acc, rules = derive(['12 QR'], [])
        it = dict(kind=k, accept=acc, normalize=rules)
        self.assertEqual(k, 'money')
        self.assertTrue(matches('QR12', it)); self.assertTrue(matches('12 riyals', it))


if __name__ == '__main__':
    unittest.main()
