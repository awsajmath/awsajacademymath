"""One colour scheme for the drawn maths models, the same as the player's tools (pictures2, Nov 2026).

Place value: the counter colours of the place value chart tool (player/tk/pvchart.js PV) and, for chart headers,
a pale tint of the same colour. Base 10 pieces: the player's pieces (player.css .rod / .cube / .flat).
Counters: the player's two-colour counters (player.css .ctr.r / .ctr.y).
Every coloured part keeps a dark outline and its value label, so the models still read printed in black and white.

Keys: M HTh TTh Th H T O t (tenths) h (hundredths) th (thousandths); lower-case h/t/o are the svg.py style keys
for hundreds / tens / ones and are given too (PV_COL['o'] is ones), so use PV / PV_TINT with the upper-case keys
for whole-number places and t / h / th only through DEC / DEC_TINT."""

PV = {'M': '#16a085', 'HTh': '#d35400', 'TTh': '#8e44ad', 'Th': '#2f6fbd', 'H': '#3f9b3a', 'T': '#f2b705', 'O': '#e04a3a'}
PV_TINT = {'M': '#d0ede6', 'HTh': '#f6dcc8', 'TTh': '#e8d9f0', 'Th': '#d3e3f8', 'H': '#d6ecd0', 'T': '#fdeebd', 'O': '#f8cfca'}
DEC = {'t': '#e86fa6', 'h': '#7d5ba6', 'th': '#2e9fb0'}            # tenths, hundredths, thousandths
DEC_TINT = {'t': '#fadbe8', 'h': '#e4ddf0', 'th': '#d2ecef'}

ONE = '#d62828'      # base 10 cube
TEN = '#f2c300'      # base 10 rod
HUNDRED = '#8cc63f'  # base 10 flat
CTR_RED, CTR_YELLOW = '#e63946', '#ffd23f'
