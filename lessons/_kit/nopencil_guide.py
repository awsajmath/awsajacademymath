"""One-page teacher guide to No writing access (the code calls it nopencil) (Tim, 29 Nov): lessons/cards/nopencil_guide.html + .pdf, for teachers and
instructional assistants. Run: python3 nopencil_guide.py (writes into lessons/cards)."""
import os
B = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(B, '..', 'cards')
FONTS = f"file://{B}/fonts/"
MODES = [('👉', 'Point', 'The child points to the answer on the page or the board.'),
         ('👆', 'Tap', 'The child taps a big tile on the board (or points to the card).'),
         ('✋', 'Hold up', 'The child holds up fingers (1 to 10) or a number / word card.'),
         ('🧱', 'Build', 'The child builds it with real materials; the tool opens ready on the board.'),
         ('🗂', 'Sort', 'The child drags (or taps, then taps the place) each card into its group.'),
         ('🔗', 'Match', 'The child drags each card to its partner.'),
         ('💬', 'Say', 'The child says the sentence frame; you check it.')]
HTML = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>No writing access: teacher guide</title><style>
@font-face{{font-family:Andika;src:url({FONTS}andika-latin-400-normal.woff)}}
@font-face{{font-family:Andika;font-weight:700;src:url({FONTS}andika-latin-700-normal.woff)}}
@page{{size:A4;margin:11mm 12mm}}
body{{font-family:Andika,Lexend,sans-serif;color:#1d1b29;font-size:10.4pt;line-height:1.32;margin:0}}
h1{{font-size:20pt;margin:0 0 1mm;color:#4a3a86}} .sub{{font-size:10.5pt;margin:0 0 3mm;color:#444}}
h2{{font-size:12.5pt;margin:3.2mm 0 1.2mm;color:#4a3a86;border-bottom:1pt solid #c9bdf0;padding-bottom:.6mm}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:0 7mm}}
ol,ul{{margin:0;padding-left:5mm}} li{{margin:.5mm 0}}
table{{border-collapse:collapse;width:100%}} td{{padding:.8mm 1.2mm;vertical-align:top;border-bottom:.5pt solid #ddd}}
td.ic{{font-size:13pt;width:7mm}} td.m{{font-weight:700;width:17mm}}
.box{{background:#f3effc;border:1pt solid #c9bdf0;border-radius:3mm;padding:2mm 3mm;margin-top:2mm}}
.ft{{font-size:8.5pt;color:#555;margin-top:3mm}} b.k{{background:#eee;border:.6pt solid #999;border-radius:1mm;padding:0 1mm}}
</style></head><body>
<h1>✋ No writing access: teacher guide</h1>
<p class="sub">Pre-K to Grade 2. Every problem in every lesson can also be answered without writing. The papers stay the same;
a child who cannot write yet answers by pointing, tapping, holding up a card, building or saying.</p>
<div class="cols"><div>
<h2>1. Before the lesson</h2>
<ul><li>Print the lesson's <b>answer cards</b> (Lesson menu: No writing access cards, or 🖨 Answer cards on the strip). They hold every card
the lesson needs: number, digit and arrow cards, yes / no, true / false and the lesson's word and picture cards. Cut them out and keep them in an envelope.</li>
<li>A class may also keep a laminated <b>master set</b> (number cards 0 to 20, yes / no, true / false, &lt; = &gt;, same / different,
more / less / fewer; Grade 1 and 2 also clocks, fractions, digit and arrow cards). It is optional: the lesson's cards are complete without it.</li></ul>
<h2>2. In the lesson</h2>
<ol><li>Find the purple <b>✋ No writing access</b> strip in the guide (Supports tab). It shows the mode, the child's prompt,
and <b>Correct when</b> (what counts as right).</li>
<li><b>Read the prompt aloud.</b> Prompts are written for the child: “Show how many apples on your fingers.”</li>
<li>Press <b>✋ No writing access</b> (or <b class="k">W</b>) to put the problem on the board. Big tiles to tap; a right tap
gets a green ✓, a wrong one wobbles. Nothing is scored or saved.</li>
<li>Or the child answers with fingers or a card at the table: check it against <b>Correct when</b>.</li></ol>
<h2>3. Several answers, several blanks</h2>
<ul><li><b>“Find 3”</b>: problems with several right answers (circle all ...). Each right tile turns green and the
board counts “2 of 3 found”. The ✓ comes when all are found.</li>
<li><b>Steps 1, 2, 3</b>: problems with several blanks go one at a time (“Show the 2nd missing number.”).
The board moves on after a right answer; tap 1, 2, 3 to go back.</li></ul>
</div><div>
<h2>4. The 7 ways</h2>
<table>{''.join(f'<tr><td class="ic">{i}</td><td class="m">{m}</td><td>{d}</td></tr>' for i, m, d in MODES)}</table>
<h2>5. You or the instructional assistant</h2>
<ul><li>When the board shows <b>“Adult: ✓ Right / Try again”</b>, the answer has no single place to tap: watch the child
point or listen to them say it, then press ✓.</li>
<li><b>Build</b> opens the tool with the problem's numbers; use real counters, cubes or coins when you can.</li>
<li>Let the child point while you say the words, if they cannot say them yet.</li></ul>
<div class="box"><b>Tips.</b> Model it once: “Watch me. I show 5 like this.” Keep the cards in the same place every day.
Give a child time to answer before you help. Praise the thinking: “You counted on from 8. Smart.”</div>
<h2>6. Where things are</h2>
<ul><li>Guide: Supports tab, purple ✋ strip (classic: the folded supports under each problem).</li>
<li>Board: ✋ No writing access in the header (A+) or ✋ in the bar (classic); key <b class="k">W</b>.</li>
<li>Cards: lessons/cards/master.pdf, master_time_fractions.pdf, master_digits.pdf; each lesson's cards.pdf.</li></ul>
</div></div>
<p class="ft">Awsaj Academy · No writing access · Print on one A4 page.</p>
</body></html>"""
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'nopencil_guide.html'), 'w', encoding='utf-8').write(HTML.replace(FONTS, '../player/fonts/'))
    from weasyprint import HTML as W
    W(string=HTML, base_url=OUT).write_pdf(os.path.join(OUT, 'nopencil_guide.pdf'))
    import pypdf; print(len(pypdf.PdfReader(os.path.join(OUT, 'nopencil_guide.pdf')).pages), 'page(s)')
