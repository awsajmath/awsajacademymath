# Awsaj Math Curriculum

The White Rose Maths curriculum site for Awsaj Academy: pacing grids, lesson popups, EE standards, tools, PD, IXL, Twinkl, This Week, and catch-me-up.

The whole site is one self-contained file, `index.html`. All data, fonts and code are inline, so you can host it anywhere static.

## Hosting on GitHub Pages

Settings → Pages → Source: **Deploy from a branch**, branch `main`, folder `/ (root)`.
The site is then served at `https://timjmills.github.io/awsajacademymath/`.

## MY TEACHING (sign-in and tracking)

The tracker is a separate Cloudflare Worker (`awsaj-math-tracker-api`) with a D1 database. It stays on Cloudflare, because GitHub Pages can't run a server.
After moving the site, set the Worker's `ALLOW_ORIGIN` setting to `https://timjmills.github.io`. Otherwise sign-in fails with "Failed to fetch".

**No student data in the tracker.** The tracker holds teacher feedback and "taught" marks only. Student records (names,
school IDs, scores, levels, groups) live only in the school Drive (Google Forms and the record Sheet). The Worker refuses
any request body with a field named `student`, `name`, `id` or `score` (any letter case, at any depth) with HTTP 400:
`tracker/student_guard.js`, wired into the feedback route in `tracker/feedback.js`, tested by
`node tracker/test/student_guard_test.mjs`. The site sends a typed teacher name as `teacher` and tool values as JSON
text, so its own notes pass. The Worker's full source is kept in the Cloudflare dashboard: `tracker/DEPLOY.md` says how
to paste the guard in.

## Site versions

The default `index.html` is the updated K–5 curriculum resequenced by Common Core State Standards (CCSS) domain. Its purple banner links to `old/`, which preserves the previous curriculum and is clearly labeled OLD SITE. The former `preview/` address redirects to the updated default site; its downloadable documents remain in `preview/docs/`.

The default site uses the existing production local storage and tracker API; the preview-only tracking restriction has been removed.

Domain cards on each grade overview expand to show the scheduled lessons and domain data, including a separate enrichment section after MAP. Weekly pacing can be expanded or collapsed by domain. These preferences are saved per grade and signed-in teacher in that browser; signed-out visitors use a separate browser-local preference. Preferences do not sync across devices.

## How the page is built

`index.html` is generated, not hand-edited: the builder in the `domain-sequence` branch (`tools/domain-sequence/make_preview.sh`) takes the previous site (kept at `old/`), applies the CCSS domain sequence, and writes `index.html` plus the PDFs and workbook in `preview/docs/`. Edit the builder and rerun it rather than changing `index.html` directly, or the next rebuild will undo the change.

CCSS build list: after a rebuild, run `tools/domain-sequence/ccss_build/ccss_build_list.py index.html preview/docs` and `render_pdfs.js preview/docs` (the six `*-CCSS-Build-Lessons-2026-27.pdf` reports, by unit and build-by date), then `patch_site.py index.html component.js`. The patch puts the dated build list on each grade's Standards tab and the Standards page, and a CCSS BUILD LIST button in each grade header. It is safe to run twice.

Lesson tracking: a lesson that is not its grade's own White Rose step (copied in from another grade, or matched to files by its title) is recorded under its title (`grade|-|title`), so it never shares a record with another lesson.
