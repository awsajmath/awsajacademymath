"""The paper player's print fonts, measured for fit.py: each character's advance width (in em) and the line height that
CSS "line-height: normal" gives, for Andika and Lexend 400 and 700 (lessons/player/fonts/*.woff, the files paper.js loads).
Run from lessons/_kit:  python3 -m warmup.fit_fonts   (writes warmup/fit_fonts.json; standard library only)."""
import json
import os
import struct
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', '..', 'player', 'fonts')


def _tables(path):
    b = open(path, 'rb').read()
    n = struct.unpack('>H', b[12:14])[0]
    T = {}
    for i in range(n):
        tag, off, cl, ol, _ = struct.unpack('>4sIIII', b[44 + 20 * i:64 + 20 * i])
        d = b[off:off + cl]
        T[tag.decode()] = zlib.decompress(d) if cl < ol else d
    return T


def _cmap(cm):
    m = {}
    for i in range(struct.unpack('>H', cm[2:4])[0]):
        _, _, off = struct.unpack('>HHI', cm[4 + 8 * i:12 + 8 * i])
        fmt = struct.unpack('>H', cm[off:off + 2])[0]
        if fmt == 4:
            sx2 = struct.unpack('>H', cm[off + 6:off + 8])[0]; s = sx2 // 2
            ends = struct.unpack(f'>{s}H', cm[off + 14:off + 14 + sx2]); st = off + 16 + sx2
            starts = struct.unpack(f'>{s}H', cm[st:st + sx2])
            dl = struct.unpack(f'>{s}h', cm[st + sx2:st + 2 * sx2]); ro = st + 2 * sx2
            ros = struct.unpack(f'>{s}H', cm[ro:ro + sx2])
            for k in range(s):
                for c in range(starts[k], ends[k] + 1):
                    if c == 0xFFFF: continue
                    if ros[k] == 0: g = (c + dl[k]) & 0xFFFF
                    else:
                        a = ro + 2 * k + ros[k] + 2 * (c - starts[k]); g = struct.unpack('>H', cm[a:a + 2])[0]
                        if g: g = (g + dl[k]) & 0xFFFF
                    m.setdefault(c, g)
        elif fmt == 12:
            for k in range(struct.unpack('>I', cm[off + 12:off + 16])[0]):
                s0, e0, g0 = struct.unpack('>III', cm[off + 16 + 12 * k:off + 28 + 12 * k])
                for c in range(s0, e0 + 1): m.setdefault(c, g0 + c - s0)
    return m


def font(path):
    T = _tables(path)
    upem = struct.unpack('>H', T['head'][18:20])[0]
    asc, desc, gap = struct.unpack('>hhh', T['hhea'][4:10]); nh = struct.unpack('>H', T['hhea'][34:36])[0]
    os2 = T['OS/2']
    if struct.unpack('>H', os2[62:64])[0] & 128: asc, desc, gap = struct.unpack('>hhh', os2[68:74])   # USE_TYPO_METRICS
    adv = [struct.unpack('>H', T['hmtx'][4 * i:4 * i + 2])[0] for i in range(nh)]
    chars, widths = '', []
    for c, g in sorted(_cmap(T['cmap']).items()):
        if 32 <= c < 0x2600: chars += chr(c); widths.append(round(adv[min(g, nh - 1)] / upem, 4))
    return {'lh': round((asc - desc + gap) / upem, 4), 'chars': chars, 'w': widths}


def main():
    out = {f'{n}-{w}': font(os.path.join(FONTS, f'{n}-{w}.woff')) for n in ('andika', 'lexend') for w in (400, 700)}
    json.dump(out, open(os.path.join(HERE, 'fit_fonts.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print({k: (v['lh'], len(v['chars'])) for k, v in out.items()})


if __name__ == '__main__':
    main()
