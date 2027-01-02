#!/usr/bin/env python3
"""Compress the lesson data in a STAGED copy of the site (handoff/SITE_SIZE_OPTION3.md; Tim, 14 Dec: GitHub Pages' 1 GB limit).

  python3 lessons/_kit/compress_lessons.py DIR      rewrites DIR/lessons/<slug>/index.html in place

Run it on the output of `publish.py --stage DIR`, never on the repo: the repo's lesson pages stay plain JSON, because many
tools read and patch window.LESSON in them. .github/workflows/pages.yml runs both on every push to main.

A lesson page holds its data (the Guide, notes and problem cards) in two inline scripts:
  <script>window.LESSON = {...};</script>
  <script>Object.assign(window.LESSON, {...});</script>
They become <script src="../player/databundles.js?v=2"></script> (the decoder) and, in the same two places,
  <script>window.LESSON = __awz("...");</script>  and  <script>Object.assign(window.LESSON, __awz(1));</script>
The packed text is base64 of: the length of the JSON (4 bytes, little-endian), then raw deflate of a JSON list of pieces.
A piece is text, or [start, length]: a copy of text that came earlier. (The same Guide text is often in the page twice, too
far apart for deflate to see.) The pieces joined give '[first,second]', the two objects.
The page's slides (everything inside <div id="stage">) are packed the same way (27 Dec 2026, about 100 MB): in their place stands
  <script>__awzw("...");</script>, which writes them there while the page loads. The decoder then comes before the slides.
window.awsajPageOf(html) puts the slides back in a page's text; fetch() of a lesson page does so by itself (databundles.js).
A lesson's mastery.js (window.MASTERY = {...};) is packed the same way: window.MASTERY = __awz("..."); (25 Dec). It runs after the
page's decoder; lessons/mastery/index.html loads the decoder itself. It stays plain when the page of its lesson does.
The web copies of the papers (sheet.html, extra.html and the assessments' pages in lessons/tests; 1 Jan 2027, 75 MB) are packed in
the same way: everything from <body> to its first script. The writer gets a 1 and takes itself and the decoder's tag away, so the
page is exactly the plain one; awsajPageOf() and fetch() give the plain page too. A page not in the known shape stays plain.
window.awsajLessonOf(html), in databundles.js, reads the lesson data from a page's text, packed or plain."""
import base64, json, os, re, struct, sys, zlib
from concurrent.futures import ProcessPoolExecutor

PAGE_RE = re.compile(r'^lessons/(?:pk|k|g[1-5])-[^/]+/index\.html$')
PACKED_RE = re.compile(r'^lessons/(?:(?:pk|k|g[1-5])-[^/]+/(?:index\.html|mastery\.js|sheet\.html|extra\.html)|tests/.+\.html)$')   # everything this script packs
FIRST_RE = re.compile(r'<script>window\.LESSON = (\{.*\});</script>')
SECOND_RE = re.compile(r'<script>Object\.assign\(window\.LESSON, (\{.*\})\);</script>')
DECODER = '<script src="../player/databundles.js?v=2"></script>'   # a new v when the page needs a newer decoder: an old copy kept by the browser would show no slides
MASTERY_RE = re.compile(r'^((?:/\*.*?\*/\s*)?)window\.MASTERY = (\{.*\});\s*$', re.S)
STAGE = '<div id="stage">'
WRITER_RE = re.compile(r'<script>__awzw\("([^"]*)"\);</script>')
MIN_COPY = 120


def pieces(text):
    """text as a list of strings and [start, length] copies of earlier text (whole HTML tags at a time)."""
    segs = re.findall(r'[^>]*>|[^>]+$', text)
    at, p = [], 0
    for s in segs:
        at.append(p); p += len(s)
    seen, out, lit, i, n = {}, [], 0, 0, len(segs)
    while i < n:
        key = tuple(segs[i:i + 3])
        src = seen.get(key)
        j = i
        if src is not None:
            k = src
            while j < n and k < i and segs[j] == segs[k]:
                j += 1; k += 1
        end = at[j] if j < n else len(text)
        if j > i and end - at[i] >= MIN_COPY:
            if at[i] > lit:
                out.append(text[lit:at[i]])
            out.append([at[src], end - at[i]])
            lit = end
        else:
            j = i + 1
        for q in range(i, j):
            seen.setdefault(tuple(segs[q:q + 3]), q)
        i = j
    if lit < len(text):
        out.append(text[lit:])
    return out


def join(ps):
    t = ''
    for p in ps:
        t += p if isinstance(p, str) else t[p[0]:p[0] + p[1]]
    return t


def pack(text):
    # characters outside the BMP as \\uXXXX pairs, so positions count the same in Python and JavaScript
    text = re.sub(r'[\U00010000-\U0010ffff]', lambda m: json.dumps(m.group(0))[1:-1], text)
    ps = pieces(text)
    if join(ps) != text:
        raise ValueError('pieces do not join back to the text')
    raw = json.dumps(ps, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    return base64.b64encode(struct.pack('<I', len(raw)) + c.compress(raw) + c.flush()).decode('ascii')


def unpack(b64):
    b = base64.b64decode(b64)
    return join(json.loads(zlib.decompress(b[4:], -15)))


def compress_html(h, name=''):
    """The page with its lesson data packed. Stops (ValueError) when the page is not in the known shape."""
    a, b = FIRST_RE.findall(h), SECOND_RE.findall(h)
    if len(a) != 1 or len(b) != 1:
        raise ValueError(f'{name}: {len(a)} LESSON scripts and {len(b)} Object.assign scripts, expected 1 of each')
    first, second = json.loads(a[0]), json.loads(b[0])
    text = '[' + a[0] + ',' + b[0] + ']'
    z = pack(text)
    if json.loads(unpack(z)) != [first, second]:
        raise ValueError(f'{name}: the packed data does not read back the same')
    head, tail = h[:h.index('<script>window.LESSON = ')], h[h.index('<script>window.LESSON = '):]
    tail = FIRST_RE.sub(lambda m: f'<script>window.LESSON = __awz("{z}");</script>', tail)
    tail = SECOND_RE.sub(lambda m: '<script>Object.assign(window.LESSON, __awz(1));</script>', tail)
    return compress_slides(head, name) + tail


def compress_slides(head, name=''):
    """The page up to its data, with the slides packed and the decoder in front of them. Slides that cannot be packed
    (a script inside, or not in the known shape) stay plain: the decoder then comes last, in front of the data."""
    i, j = head.find(STAGE), head.rfind('</section>')
    if head.count(STAGE) != 1 or j < i:
        return head + DECODER + '\n'
    i += len(STAGE); j += len('</section>')
    slides = head[i:j]
    if '<script' in slides or not slides.lstrip().startswith('<section'):
        return head + DECODER + '\n'
    z = pack(slides)
    if WRITER_RE.search(slides) or join(json.loads(zlib.decompress(base64.b64decode(z)[4:], -15))) != slides:
        raise ValueError(f'{name}: the packed slides do not read back the same')
    return f'{head[:i]}{DECODER}<script>__awzw("{z}");</script>{head[j:]}'


PAPER_RE = re.compile(r'^(.*/)?lessons/(?:(?:pk|k|g[1-5])-[^/]+/(?:sheet|extra)|tests/.+)\.html$')
PAPER_DECODER = '<script src="%splayer/databundles.js?v=3"></script>'


def compress_paper(h, p):
    """A student sheet, an Extra Practice page or an assessment page with its pages packed."""
    i = h.find('<body')
    i = h.find('>', i) + 1 if i >= 0 else 0
    j = h.find('<script', i)
    if not i or j < 0 or 'class="page' not in h[i:j] or '__awzw' in h:
        raise ValueError('')                                 # a small page of another kind: plain on purpose
    z = pack(h[i:j])
    if join(json.loads(zlib.decompress(base64.b64decode(z)[4:], -15))) != re.sub(r'[\U00010000-\U0010ffff]', lambda m: json.dumps(m.group(0))[1:-1], h[i:j]):
        raise ValueError(f'{p}: the packed page does not read back the same')
    rel = p.replace(os.sep, '/').split('lessons/', 1)[1] if not p.startswith('lessons/') else p[8:]
    return f'{h[:i]}{PAPER_DECODER % ("../" * rel.count("/"))}<script>__awzw("{z}",1);</script>{h[j:]}'


def compress_mastery(js, name=''):
    """mastery.js with its data packed. Stops (ValueError) when the file is not in the known shape."""
    m = MASTERY_RE.match(js)
    if not m:
        raise ValueError(f'{name}: no window.MASTERY = {{...}}; on its own')
    z = pack('[' + m[2] + ',null]')
    if json.loads(unpack(z)) != [json.loads(m[2]), None]:
        raise ValueError(f'{name}: the packed data does not read back the same')
    return f'{m[1]}window.MASTERY = __awz("{z}");\n'


def one(p, write=True):
    """(size before, size after, problem). A page that cannot be packed stays plain, which works too: it is only bigger."""
    h = open(p, encoding='utf-8', newline='').read()
    n = len(h.encode('utf-8'))
    try:
        if p.endswith('mastery.js'):
            # the decoder must be on the lesson's page before mastery.js: only when that page was packed too
            if write and DECODER not in open(os.path.join(os.path.dirname(p), 'index.html'), encoding='utf-8').read():
                raise ValueError(f'{p}: the page of its lesson is plain')
            out = compress_mastery(h, p)
        elif PAPER_RE.match(p.replace(os.sep, '/')):
            out = compress_paper(h, p)
            if len(out) >= len(h):
                return n, n, ''
        else:
            out = compress_html(h, p)
    except ValueError as e:
        return n, n, str(e)          # '' = plain on purpose
    if write:
        open(p, 'w', encoding='utf-8', newline='').write(out)
    return n, len(out.encode('utf-8')), ''


def size_only(p):
    return one(p, write=False)


def saving(paths):
    """How much bigger or smaller (bytes, negative = smaller) these pages get when packed. Writes nothing."""
    with ProcessPoolExecutor() as ex:
        return sum(r[1] - r[0] for r in ex.map(size_only, paths, chunksize=16))


def compress_dir(dest):
    root = os.path.join(dest, 'lessons')
    pages = [os.path.join(root, s, 'index.html') for s in sorted(os.listdir(root)) if PAGE_RE.match(f'lessons/{s}/index.html')]
    pages = [p for p in pages if os.path.isfile(p)]
    if not pages:
        raise SystemExit(f'no lesson pages in {root}')
    with ProcessPoolExecutor() as ex:
        sizes = list(ex.map(one, pages, chunksize=16))
    report(sizes, 'lesson pages')
    ms = [p for p in (os.path.join(os.path.dirname(x), 'mastery.js') for x in pages) if os.path.isfile(p)]
    with ProcessPoolExecutor() as ex:
        report(list(ex.map(one, ms, chunksize=16)), 'Mastery Practice files')
    ps = [p for x in pages for p in (os.path.join(os.path.dirname(x), f) for f in ('sheet.html', 'extra.html')) if os.path.isfile(p)]
    ps += [os.path.join(d, f) for d, _, fs in os.walk(os.path.join(root, 'tests')) for f in fs if f.endswith('.html')]
    with ProcessPoolExecutor() as ex:
        report(list(ex.map(one, ps, chunksize=16)), 'sheets, Extra Practice and assessment pages')


def report(sizes, what):
    for s in sizes:
        if s[2]:
            print('left plain:', s[2])
    a, b = sum(s[0] for s in sizes), sum(s[1] for s in sizes)
    print(f'packed {sum(not s[2] for s in sizes)} of {len(sizes)} {what}: {a / 1e6:.1f} MB to {b / 1e6:.1f} MB (freed {(a - b) / 1e6:.1f} MB)')


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) == 2 else sys.exit(__doc__)
    if os.path.exists(os.path.join(d, '.git')):
        sys.exit('Refusing: that folder is a git checkout. Run this on a staged copy (publish.py --stage DIR).')
    compress_dir(d)
