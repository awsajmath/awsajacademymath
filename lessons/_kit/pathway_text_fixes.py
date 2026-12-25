#!/usr/bin/env python3
"""Intervention pathway audit (22 Dec 2026): rules that were not always true, and UK words, in Short path lessons.

    python3 lessons/_kit/pathway_text_fixes.py          (can be run again: a fix already in place is left alone)

Then print the changed sheet.html / extra.html again with print_sheet.js. Words only: no answer or number changes.
"""
import os, re

L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BOX = r'<span class="sbox"[^>]*></span>'
CANDY = [(r'(?<![\w;])sweets(?=[ .,!?”<:])', 'candies'), (r'(?<=[a-z0-9] )sweet(?=[ .,!?”<:])', 'candy')]
UNIT = [(r'(&quot;unit&quot;: &quot;)sweets(?=&quot;)', r'\1candies')]
FIXES = {
    'g2-find-1-10-or-100-more-or-less': [
        (r'Rule: 1 more or less: the ones digit changes\. 10 more or less: the tens digit\. 100 more or less: the hundreds digit\.',
         'Rule: 1 more or less changes the ones, 10 the tens, 100 the hundreds. Past 9 or below 0, the next digit changes too.')],
    'g4-10-100-1000-10000-100000-more-or-less': [
        (r'add 1 to the tens digit only: 312,368 → 312,378\.', 'add 1 to the tens digit: 312,368 → 312,378. If the digit is 9, exchange: 312,398 → 312,408.')],
    'k-recognise-and-name-2d-shapes': [
        (r'(Rule: Count the sides to name a shape\.)(?! A square)', r'\1 A square has 4 equal sides and 4 square corners.')],
    'g2-tell-the-time-to-5-minutes': [
        (r'Rule: The clock has 12 equal parts\. 60 ÷ 12 = 5, so each number is 5 minutes\.', 'Rule: Count in 5s from 12: 5, 10, 15. Each number is 5 minutes.'),
        (r'(points to ___\. )___ × 5 = ___ minutes\.', r'\1I count in 5s: ___ minutes.'),
        (rf'(points to {BOX}\. ){BOX} × 5 = ({BOX}) minutes\.', r'\1I count in 5s: \2 minutes.')],
    # g3-9-times-table-and-division-facts keeps "Treble": the Same / Easier / Harder rules read that prompt (lessons/regen/strands/multdiv_rules.json)
    'pk-subitise-0-to-5': [(r'<b>subitise</b>', '<b>subitize</b>'), (r'("w": ")subitise(")', r'\1subitize\2')],
    'pk-bonds-to-10-2-parts': [(r'car parks', 'parking lots'), (r'parking lot', 'parking lot')],
    'g4-subtract-whole-numbers-with-more-than-four-digits': [(r'on a holiday', 'on a trip')],
    'k-addition-add-together': CANDY + UNIT, 'k-addition-problems': CANDY + UNIT, 'k-number-bonds-to-10': CANDY + UNIT,
    'g5-solve-multi-step-problems': CANDY + UNIT, 'k-add-equal-groups': CANDY + UNIT,
}

if __name__ == '__main__':
    for slug, subs in FIXES.items():
        for f in ('index.html', 'sheet.html', 'extra.html', 'cards.html'):
            p = os.path.join(L, slug, f)
            if not os.path.exists(p):
                continue
            t = open(p, encoding='utf-8', newline='').read()
            n = 0
            for a, b in subs:
                t, k = re.subn(a, b, t)
                n += k
            if n:
                open(p, 'w', encoding='utf-8', newline='').write(t)
                print(f'{slug}/{f}: {n}')
