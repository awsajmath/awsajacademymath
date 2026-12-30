#!/usr/bin/env python3
"""The "Add the parts" column beside every 2-digit × 2-digit area model (S4; layout approved by Tim, 10 Dec; built 30 Dec 2026).

The model stands on the left, the parts are added in a column on the right (H T O boxes, one row for each part, a line, the
total), and "31 × 12 = [ ]" stands under them. Mockup: handoff/mockups/area-model/columns.png.

  picture(a, b, show, key)   the picture: show = the parts already written ("tt", "to", "ot", "oo"), key = every answer in red
  python3 lessons/_kit/area_add.py     puts it on the published pages, in place (safe to run twice). Then: reprint_text.py on
                                       the sheets and extra.html, answer_boxes.py --pdf on the assessments, form_question_pictures.py

Every empty box holds its answer (data-cell="1" data-an): Show answer, the Magic pen and the keys read it from there. Boxes that
stay empty (the hundreds of 80) have data-cell="0". multdiv.js areaPic draws the same picture for Easier, Same and Harder."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HW, CW, RH, FS, BW, BH = 80, 112, 72, 34, 56, 50      # model: side column, part, row, type; column: digit box
RED = '#c62828'


def T(x, y, t, fs, fill='#222', w='700'):
    return f'<text x="{x:g}" y="{y:g}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="middle">{t}</text>'


def R(x, y, w, h, fill, an=None, sw=2.2):
    return f'<rect data-cell="{0 if an is None else 1}"' + ('' if an is None else f' data-an="{an}"') + f' x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="#555" stroke-width="{sw}"/>'


def column(a, b, show, key, x0):
    """the parts added in place value columns; returns (svg, width, height)"""
    parts = [(k, u * v) for ku, u in (('t', b // 10 * 10), ('o', b % 10)) for kv, v in (('t', a // 10 * 10), ('o', a % 10)) for k in (ku + kv,)]
    n = len(str(a * b)); names = ['Th', 'H', 'T', 'O'][-n:]; W = n * BW
    s = T(x0 + W / 2, 18, 'Add the parts', 20, '#444') + ''.join(T(x0 + (i + .5) * BW, 42, t, 20, '#444') for i, t in enumerate(names))
    rows = [(k in show, v) for k, v in parts] + [(False, a * b)]
    for j, (given, v) in enumerate(rows):
        y, d = 50 + j * BH + (12 if j == len(parts) else 0), str(v).rjust(n)
        for i, c in enumerate(d):
            s += R(x0 + i * BW, y, BW, BH, 'white', None if c == ' ' or given else c)
            if c != ' ' and (given or key): s += T(x0 + (i + .5) * BW, y + BH / 2 + FS * .36, c, FS, '#222' if given else RED, '400' if given else '700')
    yl = 50 + len(parts) * BH
    s += T(x0 - 24, yl - BH / 2 + 13, '+', 36) + f'<line x1="{x0 - 38}" y1="{yl + 6}" x2="{x0 + W + 2}" y2="{yl + 6}" stroke="#222" stroke-width="4"/>'
    return s, W, yl + 12 + BH + 4


def model(a, b, show, key):
    cols, rows = ((a // 10 * 10, 't'), (a % 10, 'o')), ((b // 10 * 10, 't'), (b % 10, 'o'))
    tint = lambda k: '#dbeaf7' if k == 't' else '#fde3c0'
    y0 = 50; s = R(4, y0, HW, RH, '#e9eef4') + T(4 + HW / 2, y0 + RH / 2 + FS * .36, '×', FS)
    for i, (v, k) in enumerate(cols): s += R(4 + HW + i * CW, y0, CW, RH, tint(k)) + T(4 + HW + (i + .5) * CW, y0 + RH / 2 + FS * .36, v, FS)
    for j, (u, ku) in enumerate(rows):
        y = y0 + (j + 1) * RH; s += R(4, y, HW, RH, tint(ku)) + T(4 + HW / 2, y + RH / 2 + FS * .36, u, FS)
        for i, (v, kv) in enumerate(cols):
            given = ku + kv in show; s += R(4 + HW + i * CW, y, CW, RH, 'white', None if given else f'{u * v:,}')
            if given or key: s += T(4 + HW + (i + .5) * CW, y + RH / 2 + FS * .36, f'{u * v:,}', FS, '#222' if given else RED, '400' if given else '700')
    return s


def picture(a, b, show=(), key=False, left=None):
    """(inside of the svg, width, height). left: (svg, width, height) of another drawing in place of the model"""
    if left: s, w = f'<svg x="0" y="50" width="{left[1]}" height="{left[2]}" viewBox="0 0 {left[1]} {left[2]}">{left[0]}</svg>', left[1]
    else: s, w = model(a, b, show, key), 8 + HW + 2 * CW
    c, cw, h = column(a, b, show, key, w + 50)
    return s + c, w + 50 + cw + 4, max(h, 50 + left[2] if left else 0)


SUM = re.compile(r'(\d\d) × (\d\d)')
SHOW = {(34, 23): ('tt',), (13, 24): ('tt', 'to'), (24, 35): ('tt', 'oo')}
SVG = re.compile(r'<svg([^>]*?)viewBox="0 0 (418 272|558 368|316 194|406 253|408 140)" width="\d+" height="\d+"([^>]*)>(.*?)</svg>', re.S)


def redraw(svg, a, b, key=False, size=None):
    """the same <svg> tag, with the new picture in it. size(width, height, w0, h0) -> the printed size in px"""
    m = SVG.search(svg); inner = m.group(4)
    left = (inner, 406, 253) if m.group(2) == '406 253' else None
    s, w, h = picture(a, b, SHOW.get((a, b), ()), key, left)
    tag = f'<svg{m.group(1)}viewBox="0 0 {w} {h}" width="{w}" height="{h}"{m.group(3)}>'
    if 'data-write' not in tag: tag = tag.replace('<svg', '<svg data-write="1"', 1)
    q = re.search(r'(?<!-)width:([\d.]+)px( !important)?;height:([\d.]+)px', tag)
    if q:
        W, H = (size or (lambda *x: x[2:]))(w, h, float(q.group(1)), float(q.group(3))); i = q.group(2) or ''
        tag = tag.replace(q.group(0), f'width:{W:.3f}px{i};height:{H:.3f}px')
    return svg[:m.start()] + tag + s + '</svg>' + svg[m.end():]


A2, A1 = 'g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model', 'g4-multiply-a-2-digit-number-by-a-2-digit-number'
SLIDES = {A2: ('Find 26 × 15.', 'Noor finds 24 × 35 with', 'Find 42 × 32. Complete', 'Find 34 × 23. Complete', 'Find 21 × 12. Complete', 'Find 13 × 24. Complete', 'Find 26 × 31. Complete'), A1: ('Use the area model: 31 × 12',)}
ALL = SLIDES[A2] + SLIDES[A1]


def half(w, h, w0, h0): W = min(318, w0 if w0 > 300 else 318); return W, W * h / w
def wide(w, h, w0, h0): H = min(h0 * 1.12, 470 * h / w); return H * w / h, H


def jbox(n, js='clamp(70px, 1.5em, 140px)'):
    return f'<span class="jbox" data-an="{n}" style="--js:{js}">' + ''.join(f'<span class="jd"><span class="kd ans">{c}</span></span>' for c in str(n)) + '</span>'


def patch(s, words, key=False):
    """every place of `words` with its picture right after it: the picture and the answer line. returns (page, how many)"""
    n, at = 0, 0
    a, b = map(int, SUM.search(words).groups())
    while (i := s.find(words, at)) >= 0:
        at = i + len(words); j = s.find('<svg', i)
        if j < 0 or j - i > 420 or 'data-q=' in s[i:j]: continue
        k = s.index('</svg>', j) + 6
        if not SVG.match(s[j:k]): continue
        full = 'cell full' in s[max(0, i - 260):i] or a == 24
        new = redraw(s[j:k], a, b, key, wide if full else half)
        e = min(x for x in (s.find('</section>', k), s.find('data-q=', k), k + 6000, s.find('class="answer"', k), s.find('class="ecell"', k)) if x > 0)
        tail = s[k:e]; eq = f'{a} × {b} ='
        tail = re.sub(r'\bTotal:', eq, tail, count=1)
        if (a, b) == (31, 12): tail = one_box(tail, eq)
        s = s[:j] + new + tail + s[e:]; at = j + len(new); n += 1
    return s, n


def one_box(t, eq):
    """31 × 12 = [300] + [10] + [60] + [2] = [372]: the parts are in the column now, so the line keeps only the total"""
    if '<div class="frame">' in t[:40]: return re.sub(r'<div class="frame">.*?</div>', lambda m: f'<div class="frame">{eq} {jbox(372)}</div>' if '"jd"' in m.group(0) and 'jbox" data-an="372" ' in m.group(0) else f'<div class="frame">{eq} <span class="jbox" data-an="372"><span class="jd"><span class="kd ans">372</span></span></span></div>', t, count=1, flags=re.S)
    box = re.search(r'<span class="box dstrip" data-an="372".*?</span></span>(?:</span>)*', t, re.S)
    b = t[box.start():]; d = 0
    for m in re.finditer(r'<(/?)span', b):
        d += -1 if m.group(1) else 1
        if d == 0: b = b[:b.index('>', m.start()) + 1]; break
    end = [m.end() for m in re.finditer('</p>', t) if m.end() > box.start()][0]; p0 = t.index('<p class="ans frame"'); st = re.search(r'style="[^"]*"', t[p0:]).group(0)
    return t[:p0] + f'<p class="ans frame" {st}><span class="u wd lead">{eq}</span><span class="u">{b}</span></p>' + t[end:]


def main():
    P = lambda *x: os.path.join(ROOT, 'lessons', *x)
    for slug, words in SLIDES.items():
        for name in ('index.html', 'sheet.html', 'extra.html'):
            f = P(slug, name); s = o = open(f, encoding='utf-8').read(); c = {}
            for w in words: s, c[w] = patch(s, w)
            if name == 'index.html':      # the list of all the You Do problems on one slide
                s = re.sub(r'(Find (\d\d) × (\d\d)\. Complete the area model\.<span class="yw">)Total:', r'\1\2 × \3 =', s)
            if s != o: open(f, 'w', encoding='utf-8').write(s)
            print(slug, name, c)
    for f in sorted(glob.glob(P('tests', '*', '*.html'))):
        s = o = open(f, encoding='utf-8').read(); c = {}
        if 'rea model' not in s: continue
        for w in ALL:
            s, n = patch(s, w, f.endswith('-key.html'))
            if n: c[w] = n
        if s != o: open(f, 'w', encoding='utf-8').write(s); print(os.path.relpath(f, ROOT), c)


if __name__ == '__main__':
    main()
