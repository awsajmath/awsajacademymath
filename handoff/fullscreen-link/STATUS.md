# fullscreen-link: STATUS (Tim, 5 Dec)

Branch `fullscreen-link`, from origin/main.

## Done
- `lessons/player/fullscreen-link.js` (one shared script): opens the exact current page in a NEW tab, full screen.
  - The URL carries the state: the page itself (lesson or paper deck), `#slide=N`, the view (`slides`, or `sheet` with
    `page=P` for the PDF / student sheet), `?layout=aplus|classic`, `?bar=simple` when the simple toolbar is on, and
    `?fs=1`. The new tab restores all of it (the PDF page through the player's own sheet focus, so A+'s camera follows).
  - The new tab shows "Tap to go full screen" (browsers only go full screen after a tap).
  - The lesson player and the paper player (decks run in the player): the toolbar's always-visible Full screen button
    is the link. Pages without it (the old bars, other pages): a small icon-only link (44 px, tooltip "Open this page
    full screen in a new tab") in the bottom-right corner, above a bottom toolbar when one shows.
  - Pages add their own state with `AwsajFullLink.addState(() => ({query: {...}, hash: '...'}))`.
  - Loaded by `lessons/player/player.js` (every lesson and paper deck).
- Test `lessons/_kit/handoff/team/tests/fullscreen_link_test.js`: 23 passed, 0 failed (both layouts, simple and old
  toolbar, the same slide, the PDF view on page 3, the paper player, the full-screen prompt, the icon).
- Also run: simplify_bar 408/0, player_requests 54/0, paper_player 134/0, menus 110/0.

## Left
- The home app (index.html) is owned by simplify-home: asked it to add
  `<script src="lessons/player/fullscreen-link.js"></script>` and an `AwsajFullLink.addState` hook for its own view
  (grade, tab, unit) if its state is not already restored from localStorage.
