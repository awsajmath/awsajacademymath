"""Pictures of the weekly quiz questions for Google Forms (Tim, 24 Dec). The papers and items.json do not change.
Cuts each question's picture out of its quiz page (quiz_form_pictures.js), crops it, makes it 640 px wide and keeps one file for
pictures that are the same: lessons/tests/quiz-pictures/img/<hash>.png (in git, not on the site) and pictures.json {item id: hash}.
Run again after the quizzes are built. Usage: python3 lessons/_kit/quiz_form_pictures.py PORT   (a server for the repo on that port)
      python3 lessons/_kit/quiz_form_pictures.py --from DIR   (screenshots already taken)"""
import glob, hashlib, io, json, os, subprocess, sys, tempfile
from multiprocessing import Pool
from PIL import Image, ImageChops

K = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(K, '..', 'tests', 'quiz-pictures')


def tidy(f):
    im = Image.open(f).convert('RGB'); e = 12
    im = im.crop((e, e, im.width - e, im.height - e))                       # the question box's own line
    for x in (0, im.width - 26):                                            # and what is left of it at the round corners
        for y in (0, im.height - 26): im.paste('white', (x, y, x + 26, y + 26))
    box = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box: return os.path.basename(f)[:-4], None
    im = im.crop((max(0, box[0] - 24), max(0, box[1] - 24), min(im.width, box[2] + 24), min(im.height, box[3] + 24)))
    s = min(640 / im.width, 720 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    c = Image.new('RGB', (640, im.height), 'white'); c.paste(im, ((640 - im.width) // 2, 0))
    b = io.BytesIO(); c.quantize(48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(b, 'PNG', optimize=True)
    return os.path.basename(f)[:-4], b.getvalue()


def main(a):
    if a[0] == '--from': d = a[1]
    else:
        d = tempfile.mkdtemp()
        if any([p.wait() for p in [subprocess.Popen(['node', os.path.join(K, 'quiz_form_pictures.js'), a[0], d, str(i), '4']) for i in range(4)]]): return 1
    with Pool(4) as p: got = p.map(tidy, sorted(glob.glob(os.path.join(d, '*.png'))), chunksize=20)
    os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
    for f in glob.glob(os.path.join(OUT, 'img', '*.png')): os.remove(f)
    m = {}
    for i, b in got:
        if b is None: print('EMPTY', i); continue
        m[i] = hashlib.sha1(b).hexdigest()[:12]
        with open(os.path.join(OUT, 'img', m[i] + '.png'), 'wb') as h: h.write(b)
    with open(os.path.join(OUT, 'pictures.json'), 'w') as h: json.dump(m, h, indent=0, sort_keys=True)
    print(len(m), 'questions,', len(set(m.values())), 'pictures')
    return 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
