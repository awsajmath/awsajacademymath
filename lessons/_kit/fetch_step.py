"""Download one WRM small step's files from the Curriculum Hub and render their pages to PNG for reading.

    python3 fetch_step.py G3 1 2 OUT_DIR [--dpi 70]
        grade (K, G1..G5), block number, step number

Reads the file list from the site's own data (index.html, RESOURCES), downloads the lesson slides PDF, worksheet,
TA pre-teach, TA worksheet, answers, true-or-false and teaching guide (Drive files are link-shared), and writes
OUT_DIR/<kind>.pdf plus OUT_DIR/<kind>-NN.png pages. Teaching guides also get a .txt with their text.
"""
import base64, gzip, json, os, re, subprocess, sys, urllib.request
B = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(B, '..', '..', 'index.html'))
KINDS = {'slides': 'teaching-slides', 'lesson': 'lesson-notes', 'ws': 'worksheet', 'tap': 'ta-preteach', 'taw': 'ta-worksheet', 'ans': 'answers',
         'taa': 'ta-answers', 'tf': 'true-false', 'guide': 'guide'}


def site_data():
    s = open(SITE, encoding='utf-8').read()
    m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
    return json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))


def step_files(grade, block, step):
    R = site_data()['RESOURCES'][grade]
    blk = R['b'][str(block)]
    return blk['n'], blk.get('s', {}).get(str(step), [])


def download(fid, path):
    url = f'https://drive.google.com/uc?export=download&id={fid}'
    with urllib.request.urlopen(url, timeout=120) as r:
        data, html = r.read(), 'text/html' in r.headers.get('Content-Type', '')
    if html:   # large files: Drive shows a "can't scan for viruses" page first, so confirm the download
        url = f'https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t'
        with urllib.request.urlopen(url, timeout=180) as r:
            data = r.read()
    with open(path, 'wb') as f:
        f.write(data)


if __name__ == '__main__':
    grade, block, step, out = sys.argv[1:5]
    dpi = sys.argv[sys.argv.index('--dpi') + 1] if '--dpi' in sys.argv else '70'
    os.makedirs(out, exist_ok=True)
    bname, files = step_files(grade, block, step)
    print(bname, '· step', step)
    for f in files:
        k = KINDS.get(f.get('k'))
        if not k or not f.get('id', '').strip() or f['id'].startswith('vid-'): continue
        p = os.path.join(out, k + '.pdf')
        try:
            if f['n'].lower().endswith('.pptx'):          # teaching slides: convert to PDF with LibreOffice
                px = os.path.join(out, k + '.pptx'); download(f['id'], px)
                subprocess.run(['soffice', f'-env:UserInstallation=file:///tmp/lo_profile_{os.getpid()}', '--headless', '--convert-to', 'pdf', '--outdir', out, px], capture_output=True, timeout=300)   # own profile: parallel runs do not clash
            else:
                download(f['id'], p)
        except Exception as e:
            print('  could not download', f['n'], e); continue
        subprocess.run(['pdftoppm', '-r', dpi, '-png', p, os.path.join(out, k)], check=False)
        if k == 'guide':
            subprocess.run(['pdftotext', '-layout', p, os.path.join(out, 'guide.txt')], check=False)
        n = len([x for x in os.listdir(out) if x.startswith(k + '-') and x.endswith('.png')])
        print(f'  {k:13s} {n:2d} pages  {f["n"]}')
