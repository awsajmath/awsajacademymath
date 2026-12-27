"""Pictures of every assessment and weekly quiz question for Google Forms (Tim, 24 Dec). The papers and items.json do not change.
Cuts each question out of its page (form_question_pictures.js), closes big empty gaps, crops it, makes it 640 px wide and keeps one
file for pictures that are the same: lessons/tests/form-pictures/img/<hash>.png (in git, not on the site) and pictures.json
{question id: hash} ({id/0, id/1 ...} when each box has a picture of its own). Run again after papers are built or form-own.json changes.
Usage: python3 lessons/_kit/form_question_pictures.py PORT   (a server for the repo on that port)
      python3 lessons/_kit/form_question_pictures.py PORT g3-time domain-g1-md ...   (only these test folders, the others stay)
      python3 lessons/_kit/form_question_pictures.py --from DIR   (screenshots already taken)
Not form_pictures.py: that one makes the "image" of items.json."""
import glob, hashlib, io, json, os, subprocess, sys, tempfile
from multiprocessing import Pool
from PIL import Image, ImageChops

K = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(K, '..', 'tests', 'form-pictures')


def close_gaps(im, most=44):
    """An empty band right across the picture is at most this high (px at 2 to 1)."""
    ink = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 12 else 0)
    keep, run = [], 0
    for y in range(im.height):
        run = 0 if ink.crop((0, y, im.width, y + 1)).getbbox() else run + 1
        if run <= most: keep.append(y)
    out = Image.new('RGB', (im.width, len(keep)), 'white'); i = 0
    while i < len(keep):
        j = i
        while j + 1 < len(keep) and keep[j + 1] == keep[j] + 1: j += 1
        out.paste(im.crop((0, keep[i], im.width, keep[j] + 1)), (0, i)); i = j + 1
    return out


def tidy(f):
    im = Image.open(f).convert('RGB'); e = 8
    im = im.crop((e, e, im.width - e, im.height - e))                       # the question box's own line
    for x in (0, im.width - 18):                                            # and what is left of it at the round corners
        for y in (0, im.height - 18): im.paste('white', (x, y, x + 18, y + 18))
    box = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box or box[3] - box[1] < 12: return os.path.basename(f)[:-4], None   # nothing but words or choices, which the Form has itself
    im = im.crop((max(0, box[0] - 16), max(0, box[1] - 16), min(im.width, box[2] + 16), min(im.height, box[3] + 16)))
    im = close_gaps(im); s = min(640 / im.width, 720 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    c = Image.new('RGB', (640, im.height), 'white'); c.paste(im, ((640 - im.width) // 2, 0))
    b = io.BytesIO(); c.quantize(48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(b, 'PNG', optimize=True)
    return os.path.basename(f)[:-4], b.getvalue()


def ids(folders=None):
    """The ids of the questions of these test folders (none = all)."""
    out, T = set(), os.path.join(K, '..', 'tests')

    def walk(o):
        if isinstance(o, dict):
            if o.get('prompt') and o.get('id'): out.add(o['id'])
            else: [walk(v) for v in o.values()]
        elif isinstance(o, list): [walk(v) for v in o]
    for f in glob.glob(os.path.join(T, '*', 'items.json')):
        if folders is None or os.path.basename(os.path.dirname(f)) in folders:
            with open(f) as h: walk(json.load(h))
    return out


def main(a):
    only = a[1:] if a[0] != '--from' else []
    if a[0] == '--from': d = a[1]
    else:
        d = tempfile.mkdtemp()
        if any([p.wait() for p in [subprocess.Popen(['node', os.path.join(K, 'form_question_pictures.js'), a[0], d, str(i), '4'] + only) for i in range(4)]]): return 1
    with Pool(4) as p: got = p.map(tidy, sorted(glob.glob(os.path.join(d, '*.png'))), chunksize=20)
    os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
    with open(os.path.join(OUT, 'pictures.json')) as h: mini = {k: v for k, v in json.load(h).items() if k.startswith('MIN_')}   # the minimal help papers': minimal_tests/forms.py makes them
    m, none = dict(mini), 0
    if only:                                                                # the pictures of the other folders stay
        now, redo = ids(), ids(only)
        with open(os.path.join(OUT, 'pictures.json')) as h: m = {k: v for k, v in json.load(h).items() if k.split('/')[0] in now - redo} | mini
    for f in glob.glob(os.path.join(OUT, 'img', '*.png')):
        if os.path.basename(f)[:-4] not in m.values(): os.remove(f)
    for i, b in got:
        if b is None: none += 1; continue
        i = i.replace('@', '/'); m[i] = hashlib.sha1(b).hexdigest()[:12]
        with open(os.path.join(OUT, 'img', m[i] + '.png'), 'wb') as h: h.write(b)
    with open(os.path.join(OUT, 'pictures.json'), 'w') as h: json.dump(m, h, indent=0, sort_keys=True)
    print(len(m), 'questions,', len(set(m.values())), 'pictures,', none, 'questions with nothing to show')
    return 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
