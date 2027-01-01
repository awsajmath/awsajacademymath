"""The slides' own drawings, for the tools (#47 of the 26 Dec audit: a tool shows the same things and colors as the slide).
Writes lessons/player/tk/slideart.js: { name: [main color or '', drawing in a 100 x 100 box, the main color written as § ] }.
Most come from the picture helper the slides use (defs/_pk_a.pkpic); slide_art_more.json holds things drawn straight on a slide
({ name: { t: its place in the box, h: drawing, main, shades: 1 = its light and dark sides change with the main color } }). 'car~2' is one more
drawing of a car that some slides use; 'solid cube' is the 3D shape (a counting cube is something else). Run it after a picture helper changes:

    python3 build_slide_art.py
"""
import contextlib, io, json, os, re, sys
KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import defs                      # noqa: F401  (loads the helpers in the right order)
    from defs import _pk_a
    import lessons                   # noqa: F401
    from defs import _cc_b3

NAMES = ('ball balloon banana beanbag bear bee bird bone brick bucket button car cat chick cookie cow crayon date dog duck fish flower frog giraffe '
         'hat marble orange pear pencil sheep camel star strawberry sweet apple teddy shell plum bun sandwich feather wolf').split()
MARK = '#0a0b0c'                     # a color no picture uses: where it comes back is the main color


def tidy(s):
    s = re.sub(r'-?\d+\.\d{2,}', lambda m: '%g' % round(float(m.group(0)), 1), s)
    s = re.sub(r'></(rect|circle|ellipse|path|line|polygon|polyline)>', '/>', s)
    return re.sub(r'\s+', ' ', s)


def one(k):
    plain = tidy(_pk_a.pkpic(k, 50, 50, 92))
    try:
        col = tidy(_pk_a.pkpic(k, 50, 50, 92, MARK))
    except Exception:
        col = ''
    if MARK in col:                  # the same drawing, with one color to change
        a = re.search(re.escape(MARK), col).start()
        m = re.match(r'#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}', plain[a:])
        if m and plain.replace(m.group(0), MARK) == col.replace(m.group(0), MARK):
            return [m.group(0), col.replace(MARK, '§')]
    return ['', plain]


out = {k: one(k) for k in NAMES}
for k, v in json.load(open(os.path.join(KIT, 'slide_art_more.json'), encoding='utf-8')).items():
    h = v['h'].replace(v['main'], '§') if v['main'] else v['h']
    out[k] = [v['main'], f'<g transform="{v["t"]}">{h}</g>'] + ([1] if v.get('shades') else [])
# the K to 5 lessons' own objects (defs/_cc_b3.icon): another drawing of the same things
for k, col in dict(cup='#f6b26b', bucket='#5fb0e0', book='#5b8fd6', spoon='#c9d3de', chair='#b07a3a', eraser='#f4a6b8', bag='#6aa86a', pencil='').items():
    h = tidy(re.sub(r'^<svg[^>]*>|</svg>$', '', _cc_b3.icon(k, 100)))
    col = col or re.search(r'fill="(#[0-9a-fA-F]{6})"', h).group(1)
    out[next(q for q in [k] + [f'{k}~{i}' for i in range(2, 9)] if q not in out)] = [col, h.replace(col, '§')]
js = ("/* made by lessons/_kit/build_slide_art.py: the slides' own drawings, so a tool shows the same thing (tk/slidecolors.js reads it).\n"
      "   name: [its color on the slides, the drawing in a 100 x 100 box with § for that color, 1 = its other shades change with it] */\n"
      "window.AwsajSlideArt = {\n" + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(out.items())) + "\n};\n")
open(os.path.join(KIT, '..', 'player', 'tk', 'slideart.js'), 'w', encoding='utf-8').write(js)
print(len(out), 'things,', len(js) // 1024, 'KB; no color to change:', ' '.join(k for k, v in out.items() if not v[0]))
