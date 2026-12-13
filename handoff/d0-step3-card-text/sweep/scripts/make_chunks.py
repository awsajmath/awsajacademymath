"""rebuild the review batches from cards.json(.gz): lessons kept whole, at most 160 cards per batch, slug order.
usage: make_chunks.py CARDS_JSON[.gz] OUTDIR PNGDIR   (batches 00-10 are already done: see ../edits)"""
import json, gzip, sys, os, collections
src, out, png = sys.argv[1:4]
c = json.load(gzip.open(src) if src.endswith('.gz') else open(src))
by = collections.defaultdict(list)
for r in c: by[r['slug']].append(r)
chunks, cur = [], []
for slug in sorted(by):
    rs = sorted(by[slug], key=lambda r: (min(r['slides']), r['q']))
    if cur and len(cur) + len(rs) > 160: chunks.append(cur); cur = []
    cur += rs
chunks.append(cur)
os.makedirs(out, exist_ok=True)
for n, ch in enumerate(chunks):
    items = [{'id': r['id'], 'slug': r['slug'], 'grade': r['grade'], 'slides': sorted(set(r['slides'])), 'section': r['section'],
              'png': ['%s/%s_s%d.png' % (png, r['slug'], s) for s in sorted(set(r['slides']))],
              'slide_text': r['slide_text'][:1200], 'slide_has_picture': r['slide_has_picture'], 'intro': r['intro'][:400],
              'teaching_point': r['point'][:300], 'concrete': r['concrete'], 'concrete_tool': r['concrete_tool'], 'visual': r['visual'],
              'visual_tool': r['visual_tool'], 'teacher_words': r['teacher'][:300], 'machine_flags': r['flags']} for r in ch]
    json.dump(items, open('%s/chunk_%02d.json' % (out, n), 'w'), ensure_ascii=False, indent=0)
print(len(chunks), 'batches')
