#!/usr/bin/env python3
"""Cut each lesson's one long PDF (lessons/_kit/drive_papers.js) into its papers: DIR/<slug>/homework.pdf, sheet-key.pdf ...

Usage: python3 lessons/_kit/drive_split.py IN_DIR [IN_DIR ...] OUT_DIR      (names are PAPER_FILES in drive_export.py)
A lesson already cut is left as it is. The student's Lesson PDF and Extra Practice are not cut: the site keeps those files.
"""
import glob
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

from pypdf import PdfReader, PdfWriter

NAMES = {('Slides', ''): 'slides', ('Key', 'Lesson'): 'sheet-key', ('Key', 'Extra Practice'): 'extra-key',
         ('Advanced Practice', ''): 'advanced', ('Key', 'Advanced Practice'): 'advanced-key',
         ('Homework', ''): 'homework', ('Key', 'Homework'): 'homework-key'}
KEPT = {('Lesson', ''), ('Extra Practice', '')}


def cut(job):
    info, out = job
    slug = os.path.basename(info)[:-5]
    with open(info, encoding='utf-8') as f:
        d = json.load(f)
    if d.get('note'):
        return slug, 'note: ' + d['note']
    pdf = PdfReader(info[:-5] + '.pdf')
    if len(pdf.pages) != len(d['pages']):
        return slug, 'the PDF has %d pages, the Print screen had %d' % (len(pdf.pages), len(d['pages']))
    parts, packets, seen = {}, [], {}
    for i, (label, key, cls) in enumerate(d['pages']):
        if label in ('2 groups', '3 groups'):
            # each packet has its own source class; for each size the student packet comes first, then the teacher set
            src = [c for c in cls.split() if c.startswith('src')][0]
            if (label, src) not in packets:
                packets.append((label, src))
                seen[label] = seen.get(label, 0) + 1
            nth = [p for p in packets if p[0] == label].index((label, src))
            if nth > 1:
                return slug, 'more than 2 packets for ' + label
            name = 'g%s-%s' % (label[0], ('students', 'teacher')[nth])
        elif (label, key) in KEPT:
            continue
        elif (label, key) in NAMES:
            name = NAMES[(label, key)]
        else:
            return slug, 'no name for the page %r' % ((label, key),)
        parts.setdefault(name, []).append(i)
    if any(n != 2 for n in seen.values()):
        return slug, 'a groups packet is missing'
    os.makedirs(os.path.join(out, slug), exist_ok=True)
    for name, pages in parts.items():
        p = os.path.join(out, slug, name + '.pdf')
        if os.path.exists(p):
            continue
        w = PdfWriter()
        for i in pages:
            w.add_page(pdf.pages[i])
        w.write(p + '.part')
        os.replace(p + '.part', p)
    return slug, ''


def main(args):
    if len(args) < 2:
        raise SystemExit(__doc__)
    jobs = [(p, args[-1]) for d in args[:-1] for p in sorted(glob.glob(os.path.join(d, '*.json')))]
    with ProcessPoolExecutor(4) as ex:
        bad = [r for r in ex.map(cut, jobs, chunksize=4) if r[1]]
    print('%d lessons cut, %d with a problem' % (len(jobs) - len(bad), len(bad)))
    for slug, why in bad:
        print('  %s: %s' % (slug, why))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
