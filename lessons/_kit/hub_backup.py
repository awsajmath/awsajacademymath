#!/usr/bin/env python3
"""Plan (and stage) the curriculum hub backup of the NEW pathways, in teaching order.

    python3 lessons/_kit/hub_backup.py --plan out.csv          # one row per file: source, Drive path
    python3 lessons/_kit/hub_backup.py --stage DIR             # copy the PDFs into the folder tree (outside the repo)

Reads home/sequence.json (grade-level Standard / Priority / Essential) and
home/sequence-intervention.json (8 strands). Numbers every step 001, 002 ... so
Drive's name sort keeps the lesson order. Unit folders are numbered too.
"""
import csv, json, os, re, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOP = 'Awsaj Math Pathways 2026-27'
GRADES = {'PK': '00 PK4', 'K': '01 Kindergarten', 'G1': '02 Grade 1', 'G2': '03 Grade 2',
          'G3': '04 Grade 3', 'G4': '05 Grade 4', 'G5': '06 Grade 5'}
SITE = 'https://awsajmath.github.io/awsajacademymath/'
PACES = ['Standard', 'Priority', 'Essential']
LESSON_FILES = [('sheet.pdf', 'Practice sheet'), ('extra.pdf', 'Extra practice'), ('cards.pdf', 'No writing cards')]
KIND = {'pre': 'Pre-assessment', 'post': 'Post-assessment', 's': 'Strand placement test'}


def safe(t):
    t = t.replace('&', 'and').replace(':', ' -').replace('?', '').replace(' / ', ', ')
    t = re.sub(r'(\d)/(\d)', '\\1\u2044\\2', t).replace('/', '-')
    return re.sub(r'\s+', ' ', t).strip()


def rows_for(items, L, units, base, interv=False, steps=None):
    """items in teaching order -> (source, drive path) rows."""
    out, n, unit_dirs = [], 0, {}
    plabel = {}   # a unit's name: the unit of its pre-assessment, else of its first lesson, else its tag (Review ...)
    for it in items:
        p = it.get('p')
        if it.get('u') and it['k'] == 'pre':
            plabel[p] = units.get(it['u'], '')
    for it in items:
        if it.get('p') not in plabel and (it.get('u') or it.get('y')):
            plabel[it['p']] = units.get(it.get('u'), '') or it.get('y', '')
    for it in items:
        if it['k'] == 'x' or (it.get('h', '').startswith('http')):
            continue  # Drive links already live elsewhere
        if interv:
            ukey = (it.get('p'), it.get('g'))
            label = f"{GRADES[it['g']][3:]} Intervention" if it.get('g') else 'Strand placement test'
        else:
            ukey = it.get('p')
            label = plabel.get(ukey) or 'Unit'
        if ukey not in unit_dirs:
            unit_dirs[ukey] = f"{len(unit_dirs) + 1:02d} {safe(label)}"
        udir = unit_dirs[ukey]
        n += 1
        num = f'{n:03d}'
        if steps is not None:
            if it['k'] == 'l':
                st = (num, it.get('w', ''), udir[3:], 'Lesson', L[it['l']][1], L[it['l']][2] if len(L[it['l']]) > 2 else '',
                      SITE + L[it['l']][0])
            else:
                st = (num, it.get('w', ''), udir[3:], KIND[it['k']] + (' - ' + it.get('sn', '') if it['k'] == 's' else ''), '', '', '')
            steps.append(st)
        if it['k'] == 'l':
            path, title = L[it['l']][0], L[it['l']][1]
            wk = f" {it['w']}" if it.get('w') else ''
            for f, lab in LESSON_FILES:
                src = os.path.join(path, f)
                if os.path.exists(os.path.join(ROOT, src)):
                    out.append((src, '/'.join(base + [udir, f'{num}{wk} {safe(title)} - {lab}.pdf'])))
        else:
            name = KIND[it['k']]
            if it['k'] == 's':
                name = f"{name} - {safe(it.get('sn', ''))}"
            srcs = [(it['h'], 'Form A' if it.get('hb') else '')]
            if it.get('hb'):
                srcs.append((it['hb'], 'Form B'))
            for src, form in srcs:
                for s2, tag in ((src, ''), (src[:-4] + '-key.pdf', ' - Key')):
                    if os.path.exists(os.path.join(ROOT, s2)):
                        nm = f"{num} {name}{(' ' + form) if form else ''}{tag}.pdf"
                        out.append((s2, '/'.join(base + [udir, nm])))
    return out


def plan():
    seq = json.load(open(os.path.join(ROOT, 'home/sequence.json'), encoding='utf-8'))
    ints = json.load(open(os.path.join(ROOT, 'home/sequence-intervention.json'), encoding='utf-8'))
    rows, lists = [], {}
    for pace in PACES:
        items = seq['paces'][pace]['items']
        for g, gdir in GRADES.items():
            base = [TOP, '2 PDF copies', '1 Grade level', gdir, f'{PACES.index(pace) + 1} {pace}']
            st = lists.setdefault(('1 Grade level', f'{gdir} pathways.xlsx'), {}).setdefault(pace, [])
            rows += rows_for([i for i in items if i.get('g') == g], seq['L'], seq['units'], base, steps=st)
    for si, (k, s) in enumerate(ints['strands'].items(), 1):
        base = [TOP, '2 PDF copies', '2 Intervention', f'{si:02d} {safe(s["name"])}']
        st = lists.setdefault(('2 Intervention', 'Intervention pathways.xlsx'), {}).setdefault(safe(s['name'])[:31], [])
        rows += rows_for(s['items'], ints['L'], {}, base, interv=True, steps=st)
    return rows, lists


def write_lists(lists, out):
    import openpyxl
    from openpyxl.styles import Font, PatternFill
    for (sub, fname), tabs in lists.items():
        wb = openpyxl.Workbook(); wb.remove(wb.active)
        for tab, steps in tabs.items():
            ws = wb.create_sheet(tab)
            ws.append(['#', 'Week', 'Unit', 'Type', 'Lesson', 'CCSS', 'Open on the site'])
            for c in ws[1]:
                c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F6FD1')
            for st in steps:
                ws.append(list(st))
                if st[6]:
                    ws.cell(ws.max_row, 7).hyperlink = st[6]; ws.cell(ws.max_row, 7).value = 'Open lesson'
            for col, w in zip('ABCDEFG', (6, 7, 30, 26, 44, 18, 14)):
                ws.column_dimensions[col].width = w
            ws.freeze_panes = 'A2'
        d = os.path.join(out, TOP, '1 Pathway lists', sub); os.makedirs(d, exist_ok=True)
        wb.save(os.path.join(d, fname))


if __name__ == '__main__':
    rows, lists = plan()
    if '--plan' in sys.argv:
        with open(sys.argv[sys.argv.index('--plan') + 1], 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['source', 'drive_path']); w.writerows(rows)
    if '--stage' in sys.argv:
        out = os.path.abspath(sys.argv[sys.argv.index('--stage') + 1])
        assert not out.startswith(ROOT), 'stage outside the repo'
        for src, dst in rows:
            d = os.path.join(out, dst); os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copyfile(os.path.join(ROOT, src), d)
        write_lists(lists, out)
    size = sum(os.path.getsize(os.path.join(ROOT, s)) for s, _ in rows)
    dup = len(rows) - len({d.lower() for _, d in rows})
    print(f'{len(rows)} files, {size / 1e6:.1f} MB, {len({os.path.dirname(d) for _, d in rows})} folders, duplicate names {dup}')
