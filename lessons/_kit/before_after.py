"""Before/after sheet of Class echo and Tier 2-3 (D0-2) for some lessons: old line (from a git ref) beside the new one.
    python3 lessons/_kit/before_after.py <ref> <out.md> <slug> ...
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import students_say as S


def blocks_at(text):
    out = {}; fl = S.field(text, 'guideSlides')
    for i, s in enumerate(fl[2] if fl else []):
        if isinstance(s, str):
            for a, b, blk in S.blocks(s): out.setdefault(S.key(blk), (i + 1, S.sections(blk)))
    return out


def show(s):
    s = re.sub(r'\*([^*]+)\*', r'**\1**', s); s = re.sub(r'\[([^\]]+)\]', r'**\1**', s).replace(' / ', ' · ')
    a = s.split(' | '); return 'Line 1: ' + a[0] + '<br>Line 2: ' + a[1] if len(a) == 2 else s


def cell(s): return (s or '(none)').replace('|', '/').replace('\n', ' ')


ref, out, slugs = sys.argv[1], sys.argv[2], sys.argv[3:]
md = ['# Class echo and Tier 2-3: before and after', '',
      'Old line on the left, new line on the right. Class echo: the teacher says each chunk, the class echoes it; "·" is a pause; bold numbers in Line 2 are the answers (blanks until Show answer or Next); the bold word in Line 1 is the key idea. Tier 2-3 now changes the task or teaches the prerequisite first.', '']
for slug in slugs:
    old = blocks_at(subprocess.run(['git', 'show', f'{ref}:lessons/{slug}/index.html'], capture_output=True, text=True).stdout)
    sc = json.load(open(f'lessons/_kit/students_say/{slug}.json'))['scripts']
    tl = json.load(open(f'lessons/_kit/tier23/{slug}.json'))['lines']
    md += [f'## {slug}', '', '| Slide | Problem | Before (ELL) | After (Class echo) | Before (Tier 2-3) | After (Tier 2-3) |', '|---|---|---|---|---|---|']
    for k, (n, sec) in sorted(old.items(), key=lambda x: x[1][0]):
        if k not in sc: continue
        md.append(f"| {n} | {cell(sec.get('Introduce', '')[:70])} | {cell(sec.get('ELL access'))} | {show(sc[k])} | {cell(sec.get('Tier 2-3 access'))} | {cell(tl.get(k))} |")
    md.append('')
open(out, 'w').write('\n'.join(md).replace('—', ','))
print(out, len(md))
