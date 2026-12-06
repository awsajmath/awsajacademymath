# python3 montage.py RAWDIR OUTDIR : one sheet per grade: for each sample problem a row of its steps (small), with a caption
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
raw, out = sys.argv[1], sys.argv[2]
man = json.load(open(os.path.join(raw, 'manifest.json')))
try:
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22); FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
except Exception:
    F = FB = ImageFont.load_default()
TW, TH, COLS, PAD, CAP = 455, 256, 4, 14, 64
order = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5']
os.makedirs(out, exist_ok=True)
made = []
for g in order:
    ps = [m for m in man if m['g'] == g]
    if not ps: continue
    blocks = []
    for m in ps:
        n = len(m['files']); rows = (n + COLS - 1) // COLS
        blocks.append((m, rows))
    H = sum(56 + r * (TH + CAP + PAD) for _, r in blocks) + 90
    W = COLS * (TW + PAD) + PAD
    img = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(img)
    d.text((PAD, 20), f'Steps picture sheet, {g.upper()}: every step of one problem per kind of picture', fill='black', font=FB)
    y = 80
    for m, rows in blocks:
        d.rectangle([0, y, W, y + 44], fill='#EEF2F7')
        d.text((PAD, y + 9), f"{m['vis']}  |  {m['slug']}  {m['q']}  |  {m['prompt'][:90]}", fill='#1A2B44', font=F)
        y += 56
        for i, f in enumerate(m['files']):
            r, c = divmod(i, COLS)
            im = Image.open(f).convert('RGB'); im.thumbnail((TW, TH))
            x0, y0 = PAD + c * (TW + PAD), y + r * (TH + CAP + PAD)
            img.paste(im, (x0, y0)); d.rectangle([x0, y0, x0 + im.width, y0 + im.height], outline='#999')
            txt = f"{i + 1}. {(m['steps'][i] if i < len(m['steps']) else '')}"
            d.text((x0, y0 + TH + 4), txt[:44], fill='black', font=F)
            if len(txt) > 44: d.text((x0, y0 + TH + 30), txt[44:88], fill='black', font=F)
        y += rows * (TH + CAP + PAD)
    p = os.path.join(out, f'steps-{g}.png'); img.save(p, optimize=True); made.append(p)
print('\n'.join(made))
