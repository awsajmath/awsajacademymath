"""as_image(svg): the same picture as an svg that holds it as an embedded image (picture fixes, 4 Dec).
Use it for pictures with clip paths or other ids (the approved hands): a lesson page repeats the same problem html on a
slide, its answer slide and the sheet, and repeated ids break the copies (a hidden first copy blanks the clip paths, so a
hand showed as a brown square). Inside an image the ids are private to that copy."""
import base64
import re


def as_image(s):
    w = re.search(r'width="([\d.]+)"', s).group(1)
    h = re.search(r'height="([\d.]+)"', s).group(1)
    src = "data:image/svg+xml;base64," + base64.b64encode(s.encode("utf-8")).decode("ascii")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<image href="{src}" x="0" y="0" width="{w}" height="{h}"/></svg>')
