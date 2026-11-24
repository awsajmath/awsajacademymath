
import sys; sys.argv=["x"]; sys.path.insert(0, ".")
import render_sheet as R
from weasyprint import HTML
for L in R.LESSONS:
    HTML(string=R.build(L, R.STYLES["B_Accent"]), base_url=R.B).write_pdf(f"out/{L['id']} - Student - B_Accent" + (" - REDRAWN" if R.REDRAW else "") + ".pdf")
