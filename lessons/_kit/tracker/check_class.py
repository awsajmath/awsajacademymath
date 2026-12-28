"""Check every class file: fill a copy with made-up scores (in a temporary folder), let LibreOffice work it out, and compare the
Summary with sums done here.  python3 lessons/_kit/tracker/check_class.py [folder with class-tracker-*.xlsx]"""
import glob, os, random, subprocess, sys, tempfile
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_class as B

def fill(src, dst, groups, sel, seed):
    rnd = random.Random(seed); wb = openpyxl.load_workbook(src); cl = wb['Class list']; iv = src.endswith('intervention.xlsx')
    g = None if iv else wb['Scores Grade level']; it = wb['Scores Intervention']; st = {n: wb['Standards ' + n] for n in ('CCSS', 'EE') if 'Standards ' + n in wb.sheetnames}
    steps = sorted({c.value for c in it[10] if c.value and ', ' in c.value}); line = {}
    for i in range(4 if groups else 1):
        s = rnd.choice(steps); path = 'Intervention' if iv or i == 3 else 'Grade level'; pace = rnd.choice(['Standard', 'Priority', 'Essential'])
        line[i] = (path, pace, s); cl.cell(6 + i, 3).value = path; a, b = s.rsplit(', ', 1)
        if path == 'Intervention': cl.cell(6 + i, 5).value, cl.cell(6 + i, 6).value = a, b
        else: cl.cell(6 + i, 4).value = pace
    P = ['Standard', 'Priority', 'Essential']; exp = {}; inn = lambda t: f'|{sel}|' in (t or '')
    for i in range(30):
        k = rnd.randint(0, 3) if groups else 0; path, pace, step = line[k]; cl.cell(14 + i, 2).value = f'Student {i+1}'
        if k: cl.cell(14 + i, 3).value = f'Group {k}'
        ee = 'EE' in st and rnd.random() < .3
        if ee: cl.cell(14 + i, 4).value = 'EE'
        ch, old = 0, pace
        if not iv and path == 'Grade level' and rnd.random() < .3: ch, old = rnd.randint(2, 30), rnd.choice(P); cl.cell(14 + i, 7).value = ch; cl.cell(14 + i, 8).value = old
        E = exp[i] = {t: [0, 0] for t in 'QUDBAS'}
        if path == 'Grade level':
            for c in range(7, g.max_column + 1):
                t = g.cell(9, c).value
                if not t or rnd.random() < .3: continue
                o = g.cell(6 + P.index(old if g.cell(10, c).value < ch else pace), c).value
                if not o: continue
                if rnd.random() < .05: g.cell(12 + i, c).value = 'A'; continue
                v = rnd.randint(0, o); g.cell(12 + i, c).value = v
                if inn(g.cell(11, c).value): E[t][0] += v; E[t][1] += o
        else:
            for c in range(3, it.max_column + 1):
                t, o, key = (it.cell(r, c).value for r in (9, 7, 10))
                if not t or rnd.random() < .5: continue
                v = rnd.randint(0, o or 3); it.cell(12 + i, c).value = v
                if t == 'P' and inn(it.cell(11, c).value): E['Q'][0] += v; E['Q'][1] += o
                if t in 'BA' and key == step: E[t][0] += v; E[t][1] += o
        for n, w in st.items():
            for r in range(5, w.max_row + 1):
                if not w.cell(r, 5).value or rnd.random() < .5: continue
                m = rnd.choice('✓✓H–'); w.cell(r, 6 + i).value = m
                if (n == 'EE') == ee and inn(w.cell(r, 5).value): E['S'][1] += 1; E['S'][0] += m == '✓'
    wb['Summary']['B4'] = sel; wb.save(dst); return exp

def main(folder):
    tmp = tempfile.mkdtemp(); jobs = []
    for f in sorted(glob.glob(f'{folder}/class-tracker-*.xlsx')):
        li = openpyxl.load_workbook(f)['Lists']; opts = [c.value for c in li['A'][1:] if c.value]
        for n, (gr, sel) in enumerate([(True, opts[0]), (False, opts[0]), (True, opts[1]), (True, opts[-1])]):
            d = f'{tmp}/{os.path.basename(f)[:-5]}-{n}.xlsx'; jobs.append((d, sel, gr, fill(f, d, gr, sel, n + 7)))
    subprocess.run(['soffice', '--headless', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', tmp + '/out'] + [j[0] for j in jobs], capture_output=True, check=True)
    bad = seen = 0
    for d, sel, gr, exp in jobs:
        wb = openpyxl.load_workbook(f'{tmp}/out/{os.path.basename(d)}', data_only=True); s = wb['Summary']
        for w in wb:
            for row in w.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and c.value.startswith('#') and len(c.value) > 1: bad += 1; print('ERROR CELL', d, w.title, c.coordinate, c.value)
        for i, E in exp.items():
            for t, c in zip('QUDBAS', (4, 5, 6, 7, 8, 9)):
                a, b = E[t]; want = round(a / b, 6) if b else None; v = s.cell(B.T1 + i, c).value; v = None if v in ('', None) else round(v, 6); seen += b > 0
                if v != want: bad += 1; print('DIFF', os.path.basename(d), sel, 'student', i + 1, t, 'file', v, 'want', want)
    print(f'{len(jobs)} filled copies, {seen} numbers compared, {bad} wrong'); return bad

if __name__ == '__main__': sys.exit(1 if main(sys.argv[1] if len(sys.argv) > 1 else B.OUT) else 0)
