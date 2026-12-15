"""Form pictures for Google Drive (Tim, 13 Dec: "one shared picture A", kept in Google Drive, not on the website).

Cuts every question of every unit test out of its student paper page (never the key), the way paper_cutouts.py does, but
with WeasyPrint (no browser needed) and with the circled question number taken off, so the same question on another
pacing or form is the same picture: one shared file per picture. The Form question title already carries the number
("<n>. <form_prompt>").

Writes nothing into the repo. Output folder (default /mnt/project-files/unit-form-pictures):
    <grade>/<unit folder>/<picture>.png   one file per distinct question (named after the first item that uses it)
    manifest.csv / manifest.json          every Form question (test folder, pacing, form, number, item id) -> its file
    README.md                             what the Forms builder needs to do with them
Usage: python3 lessons/_kit/form_pictures.py [--out DIR] [--grade G4 ...] [test folder ...]"""
import csv, glob, hashlib, json, os, re, subprocess, sys, tempfile

K = os.path.dirname(os.path.abspath(__file__)); T = os.path.normpath(os.path.join(K, '..', 'tests'))
sys.path.insert(0, K)
OUT = '/mnt/project-files/unit-form-pictures'
MAXW = 1100
DPI = 192                                     # 2x the CSS px, as the browser cut-outs were
HIDE = '<style>.qh > .num, .cband > .num { display: none !important; }</style>'


def groups(d):
    """[(version, form, file, items)] in paper order: unit PRE forms print Part 1 first."""
    out = []
    for v, V in (d.get('versions') or {}).items():
        for f, F in (V.get('forms') or {}).items():
            its = (d['part1']['items'] if f == 'pre' and d.get('part1') and F.get('part1_items') else []) + list(F.get('items') or [])
            out.append((v, f, f'{v}-{f}.html', its))
    return out


def tag_cells(html):
    """mark each printed question's own box with data-cut="k" (k = its place on paper, from 1): its cell when the cell
    holds only this question, else the parent of its heading. Returns (html, number of questions)."""
    import lxml.html as LH
    doc = LH.document_fromstring(html)
    nums = doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " num ")]')
    nums = [n for n in nums if n.getparent() is not None and set((n.getparent().get('class') or '').split()) & {'qh', 'cband'}]
    for k, n in enumerate(nums, 1):
        el = n
        while el is not None and not (el.get('data-q') or 'cell' in (el.get('class') or '').split()): el = el.getparent()
        if el is None or len(el.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " num ")]')) != 1:
            el = n.getparent().getparent()
        el.set('data-cut', str(k))
    return LH.tostring(doc, encoding='unicode', doctype='<!doctype html>'), len(nums)


def content_key(el_html):
    """the same question prints the same words, picture and answer space: drop sizes, places and numbers of layout."""
    s = re.sub(r'\s(style|data-[a-z-]+|width|height)="[^"]*"', '', el_html)
    s = re.sub(r'<span class="num">\d+</span>', '', s)
    return hashlib.sha256(re.sub(r'\s+', ' ', s).encode()).hexdigest()


def cut_page(path, items, fc, tmp):
    """{place on paper: (PIL image, content key)} for one student page."""
    import lxml.html as LH
    from PIL import Image
    from weasyprint import HTML
    import render_sheet_weasy as RW
    raw = open(path, encoding='utf-8').read()
    html, n = tag_cells(raw)
    keys = {}
    src = LH.document_fromstring(html)
    for el in src.xpath('//*[@data-cut]'):
        keys[int(el.get('data-cut'))] = content_key(LH.tostring(el, encoding='unicode'))
    html = html.replace('</head>', HIDE + '</head>', 1)
    doc = HTML(string=html, base_url=path).render(font_config=fc)
    boxes = {}
    for pi, pg in enumerate(doc.pages):
        for b, el, _ in RW._first_boxes(pg._page_box):
            c = el.get('data-cut')
            if c and int(c) not in boxes:
                boxes[int(c)] = (pi, b.position_x + b.margin_left, b.position_y + b.margin_top, b.border_width(), b.border_height())
    pdf = os.path.join(tmp, 'p.pdf'); doc.write_pdf(pdf)
    for f in glob.glob(os.path.join(tmp, 'pg-*.png')): os.remove(f)
    subprocess.run(['pdftoppm', '-r', str(DPI), '-png', pdf, os.path.join(tmp, 'pg')], check=True)
    pages = sorted(glob.glob(os.path.join(tmp, 'pg-*.png')), key=lambda f: int(re.search(r'-(\d+)\.png$', f).group(1)))
    s = DPI / 96
    out, ims = {}, {}
    for k, (pi, x, y, w, h) in boxes.items():
        if pi not in ims: ims[pi] = Image.open(pages[pi]).convert('RGB')
        im = ims[pi]
        box = (max(0, round(x * s) - 2), max(0, round(y * s) - 2), min(im.width, round((x + w) * s) + 2), min(im.height, round((y + h) * s) + 2))
        out[k] = (im.crop(box), keys.get(k))
    return out, n


def save(im, f):
    from PIL import Image
    if im.width > MAXW: im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)


def main(a):
    out = OUT
    if '--out' in a: i = a.index('--out'); out = a[i + 1]; del a[i:i + 2]
    grades = []
    while '--grade' in a: i = a.index('--grade'); grades.append(a[i + 1].lower()); del a[i:i + 2]
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    dirs = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(T, '*', 'items.json')))
    dirs = [t for t in dirs if (not a or t in a) and (not grades or t.split('-')[0] in grades)]
    rows, files, problems = [], {}, []
    for t in dirs:
        d = json.load(open(os.path.join(T, t, 'items.json'), encoding='utf-8'))
        if not d.get('versions'): continue
        g = t.split('-')[0].upper()
        od = os.path.join(out, g, t); os.makedirs(od, exist_ok=True)
        for f in glob.glob(os.path.join(od, '*.png')): os.remove(f)
        seen = {}
        with tempfile.TemporaryDirectory() as tmp:
            for v, form, page, its in groups(d):
                p = os.path.join(T, t, page)
                if not its: continue
                if not os.path.isfile(p): problems.append(f'{t}: no paper page {page}'); continue
                cuts, n = cut_page(p, its, fc, tmp)
                if n != len(its): problems.append(f'{t}/{page}: {n} numbers on paper for {len(its)} items'); continue
                for k, it in enumerate(its, 1):
                    if k not in cuts: problems.append(f'{t}/{page}: question {k} ({it["id"]}) not found'); continue
                    im, key = cuts[k]
                    if key not in seen:
                        name = f'{it["id"]}.png'
                        save(im, os.path.join(od, name))
                        seen[key] = name
                        files[f'{g}/{t}/{name}'] = os.path.getsize(os.path.join(od, name))
                    rows.append(dict(grade=g, test=t, pacing=v, form=form, n=k, part='1' if '-part1-' in it['id'] else '2',
                                     item=it['id'], picture=f'{g}/{t}/{seen[key]}', drive_name=seen[key]))
        print(f'{t}: {sum(1 for r in rows if r["test"] == t)} questions, {len(seen)} pictures', flush=True)
    if not grades and not a:
        pass
    mf = os.path.join(out, 'manifest.csv')
    old = []
    if os.path.isfile(mf):                    # keep the rows of tests not cut this run
        old = [r for r in csv.DictReader(open(mf, encoding='utf-8')) if r['test'] not in dirs]
    allrows = old + rows
    with open(mf, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['grade', 'test', 'pacing', 'form', 'n', 'part', 'item', 'picture', 'drive_name'])
        w.writeheader(); w.writerows(allrows)
    json.dump({r['item']: r['picture'] for r in allrows}, open(os.path.join(out, 'manifest.json'), 'w'), indent=0)
    pics = sorted({r['picture'] for r in allrows})
    size = sum(os.path.getsize(os.path.join(out, p)) for p in pics if os.path.isfile(os.path.join(out, p)))
    print(json.dumps(dict(tests=len(dirs), questions=len(rows), pictures_this_run=len(files), pictures_all=len(pics),
                          mb_all=round(size / 1e6, 1), problems=len(problems))))
    for x in problems[:40]: print('PROBLEM', x)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
