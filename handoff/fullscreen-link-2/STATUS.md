# fullscreen-link-2: STATUS (NEXT_JOBS job 2, the part that was left)

Branch `fullscreen-link-2`, from origin/main (up to date with origin/main at the test run). Head: see `git log -1 fullscreen-link-2`.

## Pages covered
Every page loads the same `lessons/player/fullscreen-link.js` (icon only, tooltip and aria-label "Open full screen in a new tab",
bottom-right corner like the player, 44 px on screen even on the zoomed home page, above the site's Feedback pill, AA contrast,
hidden on paper, a page that scrolls gets 76 px room at the bottom so nothing stays under the icon; no icon inside a frame).
- **Home app** (`index.html`, one new line: the two script tags; `home/fulllink.js`; `home/home.js` exposes `partsLesson()`):
  the view keys the app keeps on the device (route: grade page, My Teaching, a page; the grade's tab, unit, pacing tab, domain
  and lesson filters; pathway and strand; Standards view; Stations settings; text size) go in `?st=` and are written back before
  the app starts; the scroll place in `?fsy=`; an open pop-up in the hash: `#parts=<lesson>` (Parts), `#stations=<lesson>`
  (Stations, read by home/stations.js, not changed), `#setup` (My class), `#calendar`. The class setup (awsaj_class) is only
  filled in on a device that has none, never replaced. Sign-ins (awsaj_trk), progress and notes are never put in the URL.
  The new tab drops `st`/`fsy` from its address once restored.
- **Domain / pacing pages** (inside the home app: a grade's units with the pacing tabs) and **My Teaching** (the tracker view): as above.
- **Intervention pathway** (`lessons/intervention/`, 9 pages; generator build_pathways.py changed and re-run; pathway.js):
  Critical path / Full chain and the open rungs.
- **PD guides** (`lessons/pd/`, 8 pages; build_pd.py changed and re-run). The committed pages had hand-edited "assessment"
  wording that the generator lacked; the generator now has it (record.html also gets "blank assessments").
- **PD mode** (`pd-mode.html`): an icon-only button in its toolbar is the link (no corner icon over the frames); the new tab
  shows the same view (`show=site|deck|test`) and the site frame on the same page and view (its own link state).
- **Group pages** (`lessons/<slug>/group.html`, 935; render_group.py changed and re-run): Short / Long. Note: 37 group pages
  also pick up picture changes already in lessons.py on main (the output was stale).
- **Feedback** (`lessons/feedback.html`): type, grade, lesson, tool, tag, status and search filters.
- **Tool pages** (`lessons/regen/demo.html`, `demo_strands.html`): type, example, version code, view, key, step.
- **Player tools**: the player's link now also carries the open tool and its set-up values (`#...&tool=K&tcfg=<hex>`) and
  opens it again in the new tab (hex so no word the player reads in its hash).
- Also: `lessons/guide3/preview.html`, `old/index.html` (script tag only).
- Not covered, on purpose: print sources whose PDF or paper player is what the site links (sheet/extra/cards/assessment HTML,
  lessons/cards/*.html, lessons/_pp), `lessons/draft-check.html` (a generated dev page), `awsaj/k/*.html` (not linked),
  `preview/index.html` (a redirect).

## Tests (after merging origin/main)
All 0 failed: menus 110, lessonlist 3057, paper_player 134, papers_land 3939, home 167, guide_tabs 660, probsteps 172,
fullscreen_link 77 (was 23: + the player tool, home units/pacing/scroll, My Teaching, Parts, Stations, pathway, PD guide,
lesson flow print, feedback, group page, Regenerate demo, PD mode). check_guide3 0 failures; escape_scan 4230 pages 0 failed;
publish --check OK.

## Screenshots (Chromium, 1366x768, deviceScaleFactor 2)
- handoff/fullscreen-link-2/home.png (icon above the Feedback pill)
- handoff/fullscreen-link-2/domain-pacing.png (G2, unit 1, Priority pacing)
- handoff/fullscreen-link-2/tracker.png (My Teaching)
- handoff/fullscreen-link-2/tool.png (Regenerate demo), tool-in-player.png (a number line open in a lesson)
- handoff/fullscreen-link-2/pathway.png, pd-mode.png (the toolbar icon)

## Questions for Tim
1. There is no standalone tools page: tools open inside the lesson player. The link now reopens the open tool with the
   values it was opened with, but not what the teacher did on it after (moved counters etc.). Is that enough?
2. Print pages (sheets, assessments, keys) get no icon, since the site links their PDFs or the paper player. Agree?
3. PD mode: the Google Slides deck restarts on its first slide in the new tab (Google keeps no place we can read). OK?
