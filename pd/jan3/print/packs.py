"""Builds the January 3 print packs. Run from this folder after ../workbook/render.js and render-run-sheet.js.
lessons/<grade>-sheet.pdf          the lesson's student sheet (lessons/<slug>/sheet.pdf)
lessons/<grade>-teacher-wording.pdf the player's Print > For the teacher > Teacher wording (made by teacher-wording.js)
pack-<grade>.pdf                   workbook + sheet + teacher wording + Measurement strand assessment Form A,
                                   with blank pages so each document starts on a front (odd) page."""
import shutil, os
from pypdf import PdfReader, PdfWriter
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(R, '..', '..', '..')
# grade -> first Week 15 lesson, Standard pace (PK4 has none: it uses the K lesson)
# Tim 16 Dec: ONE shared pack for everyone, using the Grade 3 Week 15 lesson (lives in a g2- folder; Grades 2 and 3 share it)
GRADES = [('all', 'g2-understand-the-denominators-of-unit-fractions')]
TW = os.environ.get('TW', '/tmp/wb/tw')  # teacher wording PDFs from teacher-wording.js
os.makedirs(os.path.join(R, 'lessons'), exist_ok=True)
STRAND = os.path.join(ROOT, 'lessons/tests/strand-measurement/A.pdf')
WB = os.path.join(R, '..', 'workbook', 'workbook.pdf')
for g, slug in GRADES:
    sheet = os.path.join(R, 'lessons', f'grade-{g}-sheet.pdf'); tw = os.path.join(R, 'lessons', f'grade-{g}-teacher-wording.pdf')
    shutil.copy(os.path.join(ROOT, 'lessons', slug, 'sheet.pdf'), sheet)
    shutil.copy(os.path.join(TW, slug + '.pdf'), tw)
    w = PdfWriter(); counts = []
    # Tim 16 Dec: not all the teacher wording, only the I Do + We Do pages the PD uses (pages 6-7: I Do 1-2, We Do 1-2)
    TWPAGES = (5, 7)
    for f in [WB, sheet, tw, STRAND]:
        if len(w.pages) % 2: w.add_blank_page(595.28, 841.89)
        n0 = len(w.pages)
        if f == tw: w.append(PdfReader(f), pages=TWPAGES)
        else: w.append(PdfReader(f))
        counts.append((os.path.basename(f), n0 + 1, len(w.pages) - n0))
    out = os.path.join(R, 'pack.pdf' if g == 'all' else f'pack-grade-{g}.pdf'); w.write(out)
    print(os.path.basename(out), len(w.pages), 'pages;', ' '.join(f'{n}@p{s}({c})' for n, s, c in counts))
