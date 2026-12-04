# Writes the mockup papers (awsaj-paper/1 JSON) for the paper player, with base-ten blocks drawn from the number.
import json, sys, os
OUT = sys.argv[1]
def blocks(n, glow_rod=False, glow_col='#E8590C', lit=None):
    h, t, o = n // 100, n // 10 % 10, n % 10
    s = []; x = 10
    def grid(x0, y0, w, hgt, step, col):
        r = []
        for k in range(1, w // step):
            r.append(f'<line x1="{x0+k*step}" y1="{y0}" x2="{x0+k*step}" y2="{y0+hgt}" stroke="{col}" stroke-width="1"/>')
        for k in range(1, hgt // step):
            r.append(f'<line x1="{x0}" y1="{y0+k*step}" x2="{x0+w}" y2="{y0+k*step}" stroke="{col}" stroke-width="1"/>')
        return ''.join(r)
    for i in range(h):
        s.append(f'<rect class="bk-flat" x="{x}" y="10" width="200" height="200" fill="#8BC34A" stroke="#33691E" stroke-width="3"/>' + grid(x, 10, 200, 200, 20, '#33691E')); x += 220
    x += 10
    for i in range(t):
        glow = glow_rod and i == t - 1
        stroke = glow_col if glow else '#8D6E00'; sw = 6 if glow else 3
        extra = f'<rect x="{x-9}" y="1" width="38" height="218" rx="8" fill="none" stroke="{glow_col}" stroke-width="4" opacity=".55"/>' if glow else ''
        s.append(extra + f'<rect class="bk-rod{" bk-new" if glow else ""}" x="{x}" y="10" width="20" height="200" fill="#FFC107" stroke="{stroke}" stroke-width="{sw}"/>' + grid(x, 10, 20, 200, 20, '#8D6E00')); x += 32
    x += 14
    # ones: columns of up to 5, bottom-up
    cols = min(o, 5)
    for i in range(o):
        c, r = i % 5, i // 5
        s.append(f'<rect class="bk-one" x="{x + c*28}" y="{190 - r*28}" width="20" height="20" fill="#E53935" stroke="#7f1d1d" stroke-width="3"/>')
    W = x + max(cols, 1) * 28
    top = 0
    if glow_rod:
        rx = 10 + h * 220 + 10 + (t - 1) * 32
        s.append(f'<text x="{rx+10}" y="-14" text-anchor="middle" font-family="Andika,sans-serif" font-weight="700" font-size="30" fill="{glow_col}">+1 ten</text>'); top = -50
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top} {W} {220-top}" width="{W}" height="{220-top}">' + ''.join(s) + '</svg>'

def item(n, num, prompt=None, steps=True, **kw):
    a = num + 10
    p = prompt or f'Find 10 more than {num}.'
    it = {"id": f"mock-{n}", "n": n, "prompt": p, "svg": blocks(num), "kind": "number", "boxes": len(str(a)),
          "answer": str(a), "paper_answer": str(a),
          "steps": [f"Count the blocks: {num//100} hundreds, {num//10%10} tens, {num%10} ones = {num}.",
                    f"10 more: add 1 ten. Now there are {num//10%10+1} tens.",
                    f"{num//100} hundreds, {num//10%10+1} tens, {num%10} ones.", f"Answer: {a}"],
          "read_aloud": f'Say: "{p}" Point to the blocks.', "ccss": ["2.NBT.B.8"],
          "picture_alt": f"{num//100} hundred flats, {num//10%10} ten rods, {num%10} ones",
          "supports": {"tools": [{"k": "pvchart"}]}}
    it.update(kw); return it

def paper(fn, title, sub, kind, sec, col, items):
    d = {"format": "awsaj-paper/1", "about": "MOCKUP for the Regenerate mockups (handoff/regenerate-mockups). Not a real class paper.",
         "paper": {"kind": kind, "title": title, "subtitle": sub, "grade": "G2"},
         "sections": [{"title": sec, "color": col, "items": items}]}
    json.dump(d, open(os.path.join(OUT, fn), 'w'), indent=1)

L = "Find 1, 10 or 100 more or less"
paper('regen-orig.json', L, 'Grade 2 · Counting and Place Value', 'review', 'Practice together', '#1F4E8C', [item(1, 352)])
paper('regen-new.json', L, 'Grade 2 · Counting and Place Value', 'review', 'Practice together', '#1F4E8C',
      [item(1, 427, prompt='Omar makes 427 with blocks. Find 10 more than 427.',
            read_aloud='Say: "Omar makes 427 with blocks. Find 10 more than 427." Point to the blocks.')])
paper('regen-example.json', L, 'Grade 2 · Counting and Place Value', 'review', 'Example', '#6A4C93', [item(1, 243)])
paper('regen-assess.json', 'Counting and place value: Unit assessment', 'Grade 2 · Post-assessment', 'assessment', 'Question', '#1E8C80', [item(3, 352)])
if __name__ == '__main__':
    open(os.path.join(OUT, 'blocks-243-glow.svg'), 'w').write(blocks(253, glow_rod=True))
    for n in (143, 361, 528, 607, 395, 794): open(os.path.join(OUT, f'blocks-{n}.svg'), 'w').write(blocks(n))
