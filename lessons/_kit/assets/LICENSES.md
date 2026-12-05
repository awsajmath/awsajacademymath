# Picture assets: sources and licences

`lessons/_kit/assets/pictures/` holds the SVG pictures that `pictures.py` puts into the lessons (inline, in slides and
sheets). Each picture gets one dark outline round it when it is drawn, so it matches the hand-drawn pictures and prints
clearly in black and white.

## Microsoft Fluent Emoji (Flat style), MIT License

Files: `cow.svg`, `camel.svg`, `ant.svg`, `banana.svg`, `giraffe.svg`, `wolf.svg`, `shortcake.svg` (used for the kind `cakeslice`),
`catbody.svg` (Fluent `Cat`, used for the kind `catbody`, a whole cat), `child_light.svg`, `child_medium.svg`,
`child_dark.svg` (Fluent `Child`, Light / Medium / Dark skin tones, kinds `childlight`, `childmedium`, `childdark`), `old_woman.svg` (from `assets/Old woman/Default/Flat/`, used for the kind `grandma`).
Added Dec 2026 (picture fixes): `school.svg` (kind `mapschool`) and `playground_slide.svg` (kind `mapslide`), the icons on the
Explore mapping school map.

Added for the Grade 1 picture fixes (Dec 2026): `automobile.svg` (kind `automobile`, a car).

Also (G2 picture fixes, Dec 2026): `soft_ice_cream.svg` ("Soft ice cream", kind `icecream`), `package.svg` ("Package", kind `parcel`).

Source: https://github.com/microsoft/fluentui-emoji (`assets/<Name>/Flat/<name>_flat.svg`, main branch, fetched Nov 2026). Unchanged.

```
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Drawn for this project (same flat style, 32 × 32 view box)

`sheep.svg` (four legs, woolly body, dark face), `date.svg` (a date fruit), `sandwich.svg` (a triangle sandwich with
the filling showing, so it reads as food and still shows the triangle). Free to use with the lessons.

## Adding a picture

Put a 32 × 32 view box SVG (flat fills, no gradients or ids) in `assets/pictures/`, add `kind: file` to `KINDS` in
`pictures.py`, and record its source and licence here. Keep it culturally appropriate (no pork or alcohol, modest
clothing).
