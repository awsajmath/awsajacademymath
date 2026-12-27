"""Re-print assessment PDFs from their saved HTML after a hand fix to the HTML (no re-plan, no new numbers).
Student paper: <form>.html -> <form>.pdf. Key: the answer pages of <form>-key.html (A4 portrait) and its teacher
notes (.knotes, A4 landscape, the NOTES_CSS of render_test) are printed apart and merged, as render_unit_test does.
Usage: python3 lessons/_kit/tests/rebuild_pdf.py lessons/tests/<folder>/<form>.html [...]   (student or -key html)"""
import os, re, sys, tempfile
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, K)
import render_test as RT
from weasyprint import HTML
from weasyprint.text.fonts import FontConfiguration

FC = FontConfiguration()


def pages_only(h):
    """the key's answer pages: drop the screen-only notes block and its scoped style."""
    i = h.find('<style>@media screen { .knotes')
    if i < 0: return h, None
    j = h.index('<div class="knotes">', i)
    notes = h[j + len('<div class="knotes">'):re.search(r'</div>(?:<script[^>]*></script>)*</body>', h[j:]).start() + j]
    return h[:i] + '</body></html>', notes


def rebuild(path):
    h = open(path, encoding='utf-8').read()
    out = path[:-5] + '.pdf'
    if not path.endswith('-key.html'):
        HTML(string=h, base_url=K).write_pdf(out, font_config=FC)
        return out
    pages, notes = pages_only(h)
    tmp = tempfile.mkdtemp()
    a, n = os.path.join(tmp, 'a.pdf'), os.path.join(tmp, 'n.pdf')
    HTML(string=pages, base_url=K).write_pdf(a, font_config=FC)
    parts = [a]
    if notes is not None:
        RT.render_notes(notes, n, FC); parts.append(n)
    RT.merge_pdfs(parts, out)
    return out


if __name__ == '__main__':
    for p in sys.argv[1:]: print('rebuilt', rebuild(p))
