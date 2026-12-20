"""Excel skills trackers (Tim 17 Dec: "make both, teachers choose"). Blank workbooks the teacher keeps (no student data on the site).
  skills-tracker-class.xlsx      one sheet per standard set (CCSS, EE): standards down, 10 students across, pick ✓ / H / –; Summary.
  skills-tracker-students-ccss.xlsx, -ee.xlsx   one tab per student like the paper sheet: 3 checks + dates + On my own date; Summary.
Every row links its code to the site's Standards page (all lessons for that code) and names the lessons that teach it."""
import os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter as L
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows as R
from render_pdf import COL, OUT
SITE = 'https://awsajmath.cultivatingthedigital.org/'
N = 10
INK = '1A1614'; THIN = Side(style='thin', color='D6CDBD'); BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HEAD = Font(name='Arial', bold=True, color='FBF7EF'); HFILL = PatternFill('solid', fgColor=INK)
F = lambda c: PatternFill('solid', fgColor=c.lstrip('#'))
GREEN, GOLD, GREY, GOLDBOX = F('C8E6C9'), F('FFE9A8'), F('EDEDED'), F('FFF8E3')
BODY = Font(name='Arial', size=11); WRAP = Alignment(wrap_text=True, vertical='center')
MARKS = '"✓,H,–"'
def std_link(r):
    c = (r.get('codes') or [r['code']])[0]; g = R.grade_of(c); g = 'K' if g == 'K' else 'G' + g
    return f"{SITE}index.html#std={c}&g={g}"
def lesson_text(r):
    ls = r['lessons']
    if not ls: return 'See the Standards page'
    t = ', '.join(l['title'] for l in ls[:3])
    return f"{len(ls)} lessons: {t}" + (', ...' if len(ls) > 3 else '')
def head_row(ws, row, labels, widths):
    for i, (t, w) in enumerate(zip(labels, widths), 1):
        c = ws.cell(row, i, t); c.font = HEAD; c.fill = HFILL; c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center' if i > 5 else 'left'); c.border = BOX
        if w: ws.column_dimensions[L(i)].width = w
    ws.row_dimensions[row].height = 30
def std_cells(ws, row, r, strand_name, kind):
    vals = [strand_name, R.GNAME[r['grade']].replace('Kindergarten', 'K').replace('Grade ', 'G'), r['code'], r['ican'], lesson_text(r)]
    for i, v in enumerate(vals, 1):
        c = ws.cell(row, i, v); c.font = BODY; c.alignment = WRAP; c.border = BOX
    c = ws.cell(row, 3); c.hyperlink = std_link(r); c.font = Font(name='Arial', bold=True, underline='single', color='1F4E8C' if kind == 'cc' else '6B5CA5')
    if r['lessons']:
        l = ws.cell(row, 5); l.hyperlink = f"{SITE}lessons/{r['lessons'][0]['slug']}/#slides"; l.font = Font(name='Arial', underline='single', color='1F4E8C')
    ws.row_dimensions[row].height = 32
def band(ws, row, s, ncol):
    ws.cell(row, 1, R.CS['names'][s])
    for i in range(1, ncol + 1):
        c = ws.cell(row, i); c.fill = F(COL[s]); c.font = Font(name='Arial', bold=True, size=12); c.border = BOX
    ws.row_dimensions[row].height = 24
def mark_rules(ws, rng):
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"✓"'], fill=GREEN))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"H"'], fill=GOLD))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"–"'], fill=GREY))
def how(ws, lines, title):
    ws.column_dimensions['A'].width = 110
    ws['A1'] = title; ws['A1'].font = Font(name='Georgia', italic=True, size=20)
    for i, t in enumerate(lines, 3):
        ws.cell(i, 1, t).font = Font(name='Arial', size=12, bold=t.startswith('•') is False and t.endswith(':')); ws.cell(i, 1).alignment = Alignment(wrap_text=True)
def class_list(wb):
    ws = wb.create_sheet('Class list'); ws.column_dimensions['A'].width = 8; ws.column_dimensions['B'].width = 30
    ws['A1'] = 'Type your students\u2019 names. They fill in the other tabs by themselves.'; ws['A1'].font = Font(name='Arial', bold=True)
    for i in range(N):
        ws.cell(i + 3, 1, i + 1).font = BODY; c = ws.cell(i + 3, 2, f'Student {i + 1}'); c.font = BODY; c.border = BOX; c.fill = GOLDBOX
    return ws
def class_book():
    wb = Workbook(); how(wb.active, [
        'One sheet for the whole class. Standards go down the rows; your students go across the top.', '',
        'How to use:', '• Type names on the Class list tab (up to 10).',
        '• After a unit test, domain exam or step check, find each question\u2019s code (it is on every question and on the key).',
        '• In the student\u2019s column, pick ✓ (on my own), H (with help) or – (not yet). Change it as the student grows.',
        '• "On my own" counts the ✓ marks. The Summary tab fills in by itself.',
        '• Click a code to see the standard and every lesson that teaches it. Click "lessons" to open the first lesson.',
        '• This file stays on your computer or drive. Nothing is saved on the website.'], 'Skills I can do on my own: class tracker')
    wb.active.title = 'How to use'
    cl = class_list(wb)
    dv_sheets = {}
    for kind, name in (('cc', 'CCSS'), ('ee', 'EE')):
        ws = wb.create_sheet(name); rows = R.build(kind)
        labels = ['Strand', 'Grade', 'Standard', 'I can...', 'Lessons that teach it'] + [f"='Class list'!B{i + 3}" for i in range(N)] + ['On my own']
        head_row(ws, 1, labels, [16, 7, 16, 46, 34] + [9] * N + [11])
        dv = DataValidation(type='list', formula1=MARKS, allow_blank=True); ws.add_data_validation(dv)
        row, s0, first = 2, None, None
        for r in rows:
            if r['strand'] != s0:
                s0 = r['strand']; band(ws, row, s0, 5 + N + 1); row += 1
            std_cells(ws, row, r, R.CS['names'][s0], kind)
            for j in range(N):
                c = ws.cell(row, 6 + j); c.border = BOX; c.alignment = Alignment(horizontal='center', vertical='center'); c.font = Font(name='Arial', bold=True, size=12)
            a, b = L(6), L(5 + N)
            c = ws.cell(row, 6 + N, f'=COUNTIF({a}{row}:{b}{row},"✓")&" of "&COUNTA(\'Class list\'!B3:B{N + 2})')
            c.font = Font(name='Arial', bold=True); c.alignment = Alignment(horizontal='center', vertical='center'); c.border = BOX
            row += 1
        dv.add(f'{L(6)}2:{L(5 + N)}{row}'); mark_rules(ws, f'{L(6)}2:{L(5 + N)}{row}')
        ws.freeze_panes = 'F2'; ws.auto_filter.ref = f'A1:{L(6 + N)}{row - 1}'
        dv_sheets[name] = row - 1
    sm = wb.create_sheet('Summary', 1)
    sm['A1'] = 'Summary: share of marked skills the student does on my own (✓), per strand. Fills in by itself.'; sm['A1'].font = Font(name='Arial', bold=True, size=12)
    sm.column_dimensions['A'].width = 22
    r0 = 3
    for name, last in dv_sheets.items():
        sm.cell(r0, 1, name).font = Font(name='Georgia', italic=True, size=16); r0 += 1
        head_row(sm, r0, ['Student'] + [R.CS['names'][s] for s in R.CS['order']], [22] + [17] * 8)
        for j in range(N):
            rr = r0 + 1 + j; col = L(6 + j)
            c = sm.cell(rr, 1, f"='Class list'!B{j + 3}"); c.font = Font(name='Arial', bold=True); c.border = BOX
            for k, s in enumerate(R.CS['order'], 2):
                sn = R.CS['names'][s].replace('"', '""')
                rng = f"{name}!$A$2:$A${last}"; mk = f"{name}!{col}$2:{col}${last}"
                f = f'=IFERROR(COUNTIFS({rng},"{sn}",{mk},"✓")/(COUNTIFS({rng},"{sn}",{mk},"✓")+COUNTIFS({rng},"{sn}",{mk},"H")+COUNTIFS({rng},"{sn}",{mk},"–")),"")'
                c = sm.cell(rr, k, f); c.number_format = '0%'; c.border = BOX; c.alignment = Alignment(horizontal='center')
            sm.row_dimensions[rr].height = 22
        rng = f'B{r0 + 1}:I{r0 + N}'
        sm.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(ISNUMBER(B{r0 + 1}),B{r0 + 1}>=0.7)'], fill=GREEN))
        sm.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(ISNUMBER(B{r0 + 1}),B{r0 + 1}>=0.4,B{r0 + 1}<0.7)'], fill=GOLD))
        sm.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(ISNUMBER(B{r0 + 1}),B{r0 + 1}<0.4)'], fill=F('F8D0CC')))
        r0 += N + 3
    wb.save(f'{OUT}/skills-tracker-class.xlsx')
def student_book(kind):
    name = 'CCSS' if kind == 'cc' else 'EE'
    wb = Workbook(); how(wb.active, [
        f'One tab per student, like the paper sheet ({name}). Up to 10 students.', '',
        'How to use:', '• Type names on the Class list tab. Each student tab shows its name at the top. You can rename the tabs too.',
        '• After a unit test, domain exam or step check, fill the next empty Check: pick ✓ (on my own), H (with help) or – (not yet) and type the date.',
        '• When the student shows the skill on their own, type the date in the gold On my own box.',
        '• The Summary tab counts On my own skills per strand by itself.',
        '• Click a code to see the standard and every lesson that teaches it. Click "lessons" to open the first lesson.',
        '• This file stays on your computer or drive. Nothing is saved on the website.'], f'Skills I can do on my own: {name} tracker, one tab per student')
    wb.active.title = 'How to use'
    class_list(wb); rows = R.build(kind); last = 0
    for j in range(N):
        ws = wb.create_sheet(f'Student {j + 1}')
        ws['A1'] = f"='Class list'!B{j + 3}"; ws['A1'].font = Font(name='Georgia', italic=True, size=18)
        ws['D1'] = f'{name} skills I can do on my own'; ws['D1'].font = Font(name='Arial', bold=True, color='6B6158')
        head_row(ws, 2, ['Strand', 'Grade', 'Standard', 'I can...', 'Lessons that teach it', 'Check 1', 'Date', 'Check 2', 'Date', 'Check 3', 'Date', 'On my own'],
                 [16, 7, 16, 46, 34, 9, 10, 9, 10, 9, 10, 13])
        dv = DataValidation(type='list', formula1=MARKS, allow_blank=True); ws.add_data_validation(dv)
        dd = DataValidation(type='date', operator='greaterThan', formula1='DATE(2020,1,1)', allow_blank=True); ws.add_data_validation(dd)
        row, s0 = 3, None
        for r in rows:
            if r['strand'] != s0:
                s0 = r['strand']; band(ws, row, s0, 12); row += 1
            std_cells(ws, row, r, R.CS['names'][s0], kind)
            for k in range(6, 13):
                c = ws.cell(row, k); c.border = BOX; c.alignment = Alignment(horizontal='center', vertical='center')
                if k in (7, 9, 11, 12): c.number_format = 'd mmm'
            ws.cell(row, 12).fill = GOLDBOX
            row += 1
        last = row - 1
        for col in 'FHJ': dv.add(f'{col}3:{col}{last}')
        for col in 'GIKL': dd.add(f'{col}3:{col}{last}')
        for col in 'FHJ': mark_rules(ws, f'{col}3:{col}{last}')
        ws.freeze_panes = 'F3'
    sm = wb.create_sheet('Summary', 1)
    sm['A1'] = 'Summary: skills the student does on their own (gold box filled), per strand. Fills in by itself.'; sm['A1'].font = Font(name='Arial', bold=True, size=12)
    head_row(sm, 3, ['Student'] + [R.CS['names'][s] for s in R.CS['order']], [22] + [17] * 8)
    tot = {s: sum(r['strand'] == s for r in rows) for s in R.CS['order']}
    for j in range(N):
        rr = 4 + j; tab = f"'Student {j + 1}'"
        c = sm.cell(rr, 1, f"='Class list'!B{j + 3}"); c.font = Font(name='Arial', bold=True); c.border = BOX
        for k, s in enumerate(R.CS['order'], 2):
            sn = R.CS['names'][s].replace('"', '""')
            c = sm.cell(rr, k, f'=COUNTIFS({tab}!$A$3:$A${last},"{sn}",{tab}!$L$3:$L${last},"<>")&" of {tot[s]}"')
            c.border = BOX; c.alignment = Alignment(horizontal='center')
    wb.save(f'{OUT}/skills-tracker-students-{"ccss" if kind == "cc" else "ee"}.xlsx')
if __name__ == '__main__':
    class_book(); student_book('cc'); student_book('ee'); print('xlsx written to', OUT)
