# Rubric: how Fable scores what it sees

Apply it **per step** of a teaching pass (journey step, or a moment in your own play) and **per tool**. Score as the
teacher in front of 25 ELL / SPED children at a Promethean board, not as a tester. The harness gives you numbers
(taps, ms to ready, layout shift, long tasks, covered %, touch-target sizes); you add judgement.

## 1. Dimensions (score each 0-3)

| # | Dimension | 3 = good | 1 = poor | Evidence to cite |
|---|---|---|---|---|
| E | **Ease** | the teacher's intent takes 1-2 taps on targets ≥ 56 px she can find without looking twice | 4+ taps, small targets (< 44 px), hidden in a menu or under "Change numbers", needs scrolling | `taps`, `touch-targets`, `tool-control-reachable` |
| F | **Focus on the problem** | the current problem is whole, readable (slide ≥ 60% scale on the board) and uncovered; everything else is quieter | problem shrunk, clipped, covered by a tool, the guide, a dim, a frame or a caption; attention pulled elsewhere | `problem-visible`, `problem-not-covered`, `problem-readable`, screenshot |
| C | **Correctness** | the tool opens with this problem's values, the right mode (tenths vs hundredths, denominator, range) and the right maths; ink stays where written | wrong values / mode, mismatched picture (bar parts in a different order from the slide), lost ink, wrong guide note | `tool-values`, `tool-mode-inferred`, `ink-anchored`, guide title vs picked problem |
| T | **Transitions and placement** | views switch in < 300 ms with no jump; tools open next to the problem in a predictable place, dock / undock / reopen in the same place; state survives (ink, tool values, focus) | jumps, re-flows, tools landing over the problem, docking that changes size, the slide shrinking, focus lost after a view switch | `readyMs`, `perf.cls`, `perf.longMs`, `dock-stable`, `tool-remembers`, video |
| K | **Consistency** | the same action looks and works the same in slides, sheet, pop-up and every tool (✕ place, A+ / A−, 💬, "Show all") | each tool has its own layout; controls move; sheet and slides behave differently | compare tools in TOOLS_INVENTORY.md |
| S | **Speed / smoothness** | no visible wait; frames smooth; nothing re-renders the whole page | long tasks > 300 ms, slow frames, print taking > 5 s with no progress | `perf`, `ms` |
| A | **Accessibility** | contrast ≥ 4.5:1, body text ≥ 24 px at the back of the room (slide) and ≥ 16 px in the guide, ELL-friendly words, colour never the only cue, works with finger, stylus and mouse | small grey text, colour-only states, finger fails where the mouse works | screenshot, axe-style spot checks |
| P | **Pedagogical value** (tools) | makes the problem's STRUCTURE visible (part-whole, equal groups, exchange, intervals, area), bridges concrete → pictorial → abstract, fits the grade, matches the problem's numbers and the slide's own model | shows only the answer; a counting tool for multiplicative structure; a model different from the page's; G5 tool for K or the reverse | BESTTOOLS.md rules 1-8; the guide's support card |
| W | **Teacher wording** | short Say line (≤ 15 words) at the moment it is needed, next to the tool button; student line first; findable without scrolling | long notes, the useful line below the fold, wrong problem's note, wording that does not match the picture | `readGuide` notes (words, "must scroll"), screenshot |

**Smooth tool** (Tim's decimal-model example, 27 Nov; principles a-d in CONTEXT.md item 31) is scored inside E, C and T:
- (a) the main switch (tenths ↔ hundredths, step ↔ manual, show all) is at the top, no scrolling, no "Change numbers";
- (b) the tool reads its mode from the problem;
- (c) it remembers the teacher's last settings for this lesson / problem;
- (d) placing, spacing and docking are predictable and stable.

Example, scored: *G4 decimal grid on "3/10 + 4/100", 1366×768.* Opens from the guide in hundredths with the shading
hidden; the Tenths / Hundredths switch is a button in the row under the grid (visible at 1920, below the fold at
1366 when docked); switching **clears the shading**, so "3 tenths = 30 hundredths" cannot be shown; closing and
reopening resets it. E 1, C 1, T 1, P 1 (the tool fights the lesson's key idea). Severity S2 (major), owner: tool framework.

**Container and menu** (Tim: they "do not feel smooth") are scored on every view switch and every bar tap:
- *Container*: how slides / sheet / PDF / print switch (one tap? same problem kept in focus? `readyMs`, layout shift);
  scroll (sheet scrolls smoothly, the focused problem stays in view, two-finger scroll on the board); fit (scale of the
  slide or sheet page at each screen size, with the guide and tools open); transitions (instant vs animated, any
  flash or jump); focus (the problem frame `.sfocus` / `.picked` visible but never covering the problem).
- *Menu / toolbar*: discoverability (can a new teacher find pen colours, Tools, Print, Guide position in < 5 s?),
  taps per common job (open the best tool, change colour, switch view, print), grouping (navigation · views · ink ·
  tools · guide · help), touch targets (≥ 56 px for the board), what disappears at 1366 px (colour swatches and sizes
  are hidden under 1500 px; the top bar hides while a tool zooms), smoothness (no reflow of the bar when modes change).

## 2. Severity

| Level | Name | Meaning | Examples |
|---|---|---|---|
| S1 | **Blocker** | the teacher cannot do the lesson part, or students see wrong maths | problem hidden behind a tool with no way to see it; tool opens with wrong numbers; ink lost; crash / console error that stops a feature |
| S2 | **Major** | the part can be done, but it breaks the flow in front of the class (extra taps, hunting, a visible glitch) or weakens the learning | slide shrinks to 34%; tool covers the problem; ✕ 15 px; switch hidden under "Change numbers"; mode not inferred; forgets settings |
| S3 | **Minor** | noticeable, a workaround is easy | inconsistent button order; small layout shift; guide note needs a scroll |
| S4 | **Polish** | nice to have | wording, colours, icons, animation |

Add **frequency** (every lesson / most / some / one) and **who is hurt** (teacher, students, both). Rank findings by
severity, then frequency.

## 3. Findings template

One JSON object per finding in `findings.json` (array). Keep a pass log too (README "Audit protocol").

```json
{
  "id": "F-012",
  "title": "Docked tool shrinks the slide to 34% at 1366x768",
  "area": "container | menu | guide | tool-framework | tool:<key> | ink | sheet | print | feedback | content",
  "severity": "S2",
  "frequency": "every lesson with a tool open on a laptop",
  "who": "teacher+students",
  "scores": { "E": 2, "F": 0, "C": 3, "T": 1, "K": 2, "S": 2, "A": 1, "P": null, "W": null },
  "where": { "lesson": "g2-hundreds", "pass": "p1-slides-first", "config": "laptop-1366x768", "step": 9,
             "view": "slides", "part": "I Do", "tool": "bundles" },
  "intent": "I want students to see 10 tens make 100 while I write 100 beside the bundles.",
  "what_happened": "Opening the bundles docked them (Auto). Guide side + dock column leave 34% for the slide; the problem text is ~12 px.",
  "expected": "The problem keeps at least 60% scale; the tool takes the space the guide does not need, or the guide folds.",
  "evidence": ["BASELINE/run-x/shots/j01_p1_laptop_09.jpg", "BASELINE/run-x/videos/g2-hundreds_p1-slides-first_laptop-1366x768.mp4#t=74"],
  "checks": ["problem-readable", "problem-not-covered"],
  "tim_refs": ["CONTEXT 23 tools shrinking/clipping the lesson (hlfix)"],
  "known": "known, fix in progress (hlfix)",
  "proposal": "One layout manager decides guide + tool + problem space together; the problem gets a minimum scale.",
  "passes_seen": ["p1", "p3"],
  "status": "open"
}
```

## 4. Per-tool sheet (TOOLS_INVENTORY.md has one row per tool)

For each tool, answer: opens pre-loaded with the problem? right mode? main controls visible without scroll? fits the
window at 1366 without inner scroll? ✕ ≥ 44 px? remembers settings? keeps the amount when switching representation?
makes the structure visible? which CPA stage (C / P / A)? grade fit? consistent with the other tools? Score E C T K P.
