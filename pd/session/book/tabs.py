"""Says on each activity page when to go to the site and when to come back (Ana, 31 Dec): a dark tag "On the site" above the steps
to do there, and a light tag "Back in your book" where people answer or tick. Runs after marks.py, so the names of the places stay.
In the PDF the dark tag, and "Open the site" at the foot of these pages, are links."""
from bs4 import BeautifulSoup
SITE = 'https://awsajmath.cultivatingthedigital.org/'
GO = f'<a class="go" href="{SITE}">On the site</a>'
BACK = '<span class="back">Back in your book</span>'
# page id -> [(tag, how, where)]. how: bar = in the title bar of the card with this title; row = a line of its own above the first
# match of a selector; in = at the start of the first match
PLAN = {
    'today': [(GO, 'bar', 'Welcome: open the site'), (BACK, 'in', '.done > span'), (GO, 'in', '.tagkey')],
    'a1b': [(GO, 'bar', 'Find it on the site'), (BACK, 'bar', 'Which pace?')],
    'a2': [(GO, 'row', '.steps'), (BACK, 'bar', 'Our practice groups')],
    'a4': [(GO, 'bar', 'Try 5 things'), (BACK, 'bar', 'What did you see?')],
    'a3': [(GO, 'bar', 'Get yours ready'), (BACK, 'bar', 'What did you find?')],
    's2': [(GO, 'bar', 'Get ready to teach'), (BACK, 'in', '.done > span')],
    'a4b': [(GO, 'row', 'ol'), (BACK.replace('book<', 'book after each one<'), 'bar', 'Find all 4')],
    'a4t': [(GO, 'row', '.steps'), (BACK, 'bar', 'Three ways')],
    'a4s': [(GO, 'in', '.sub'), (BACK, 'bar', 'Choose 2 rows'), (GO, 'bar', 'Try No writing'), (BACK, 'bar', 'One student')],
    'a4c': [(GO, 'bar', 'Plan it'), (GO, 'bar', 'Teach it'), (BACK, 'bar', 'My partner saw')],
    'a5': [(GO, 'row', '.steps'), (BACK, 'bar', 'We choose')],
    'a6': [(GO, 'in', '.sub'), (BACK, 'bar', 'We will use it for')],
    'a7': [(GO, 'bar', 'Do both now'), (BACK, 'row', '.w .ln')],
    'a8': [(GO, 'bar', 'Delete your'), (BACK, 'bar', 'Ready to teach?')],
}
def tabs(pid, html):
    if pid not in PLAN: return html
    d = BeautifulSoup(html, 'html.parser')
    for tag, how, where in PLAN[pid]:
        t = BeautifulSoup(tag, 'html.parser').contents[0]
        if how == 'bar': next(h for h in d.select('.card2 > h2') if where in h.get_text()).append(t)
        elif how == 'in': d.select(where)[0].insert(0, t)
        else:
            r = d.new_tag('div'); r['class'] = 'gorow'; r.append(t); d.select(where)[0].insert_before(r)
    for k in d.select('.tagkey'): k.append(BeautifulSoup(' Go there and do the steps. ' + BACK + ' Come back to answer or tick.', 'html.parser'))
    return str(d)
def foot(pid): return f'<a class="fgo" href="{SITE}">Open the site</a>' if pid in PLAN else ''
