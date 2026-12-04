"""Build the pilot's 2 real review lessons into lessons/<slug>/ (slides, sheet, Group view), the same way render_site.py
builds every lesson, but WITHOUT touching lessons/index.json (review lessons are not unit lessons; listing them under
their unit as "Before the unit: review lessons" is a later step: see handoff/PRESKILLS_PILOT_REPORT.md).

    python3 lessons/_kit/preskills/build_review_lessons.py
"""
import io, contextlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
sys.path.insert(0, KIT); sys.path.insert(0, HERE)
with contextlib.redirect_stderr(io.StringIO()):
    import lessons  # noqa: F401
import render_site as RS                 # noqa: E402
import render_group as RG                # noqa: E402
import review_defs as RD                 # noqa: E402

for make in RD.BUILT:
    L = make()
    out = os.path.join(RS.SITE, RS.slug(L))
    assert RS.slug(L).startswith('review-cpv-'), RS.slug(L)         # render() deletes this folder first: never an existing lesson
    e = RS.render(L)
    with open(os.path.join(out, 'group.html'), 'w', encoding='utf-8') as f:
        f.write(RG.page(L))
    print(e['path'], e['slides'], 'slides')
