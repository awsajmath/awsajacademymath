# Site size, option 3: the live copy of each lesson page is packed (built 22 Dec, waits for Tim's switch)

**How it works now**
- The repo's lesson pages stay plain JSON, so every builder and patch script works as before. Nothing has to be redone when lessons change: the packing runs on every push to main.
- `lessons/_kit/compress_lessons.py` packs the `window.LESSON` data in a staged copy; `python3 lessons/_kit/publish.py --stage DIR --compress` makes that copy.
- Since 27 Dec 2026 the SLIDES are packed too (894 to 793 MB): on the live page `<div id="stage">` holds `<script>__awzw("...");</script>`, which writes them in place while the page loads. In the repo they stay plain HTML, so edit lessons as before.
  - Code on the site that reads another lesson's page: use `fetch()` on a page that loads player.js, home.js, paper.js or databundles.js (it puts the slides back), or `window.awsajPageOf(html)`. A synchronous request, or curl on the live site, sees packed text.
  - No `<script>` inside a slide: that lesson's slides would stay unpacked.
- Since January 2027 (927 to 736 MB):
  - **PDFs** are written tighter in the staged copy (`lessons/_kit/tighten_pdfs.py`, needs PyMuPDF). Only how they are stored changes. Each one is read again, and the old file stays when anything differs.
  - **sheet.html, extra.html and the pages in lessons/tests** are packed like the slides (`compress_paper`). In a frame or a tab they open by themselves. Code that reads one as text: use `fetch()` on a page with databundles.js, or `window.awsajPageOf(text)` after a synchronous request.
  - **pd/jan3** (the first version of the January 3 training) is off the site. It stays in git: `pd/session/book/build.py` reads from it.
- `.github/workflows/pages.yml` does this on every push to main and sends the copy to GitHub Pages. It deploys only when Settings > Pages > Source is "GitHub Actions"; until then it only builds.
- The reader is in the databundles block (`lessons/player/databundles.js` and its 3 copies): `__awz` for the page itself, `window.awsajLessonOf(html)` for code that reads another lesson's page. Use that, not a pattern of your own.
- Cloudflare still gets the plain pages (it has no total limit), so the backup does not depend on the packing.
- Test: `lessons/_kit/handoff/team/tests/packed_lessons_test.js PLAIN PACKED` (`PART=5` is the sheets and assessments).

**To switch it on:** merge, wait for the normal deploy, then Settings > Pages > Build and deployment > Source: **GitHub Actions**, then Actions > "Publish GitHub Pages" > Run workflow. Until that run ends, the site stays as it was. Then set `PAGES_PACKED = True` in publish.py so `--check` counts the packed size.

**To go back:** set Source to "Deploy from a branch", main, / (root).

The original plan (14 Dec) follows.

Tim, 14 Dec: do this "later, when the site passes 900 MB". `python3 lessons/_kit/publish.py --check` warns at 900 MB.
GitHub Pages is the live site (1 GB limit); Cloudflare is the backup.

## What it frees
On 14 Dec, the `window.LESSON` data in the 944 `lessons/<slug>/index.html` pages was 183 MB of the pages' 292 MB:
- guideSlides: 97 MB
- guideProblems: 70 MB, of which 65 MB are notes already in guideSlides
- notes: 8 MB
- guide: 3.5 MB

Deflated and base64-encoded, it comes to about 25 MB, so this frees **about 158 MB**. A test on g3-what-is-area took the page from 261 KB to 149 KB and gave the same page and Guide (see /mnt/project-files/file-limit/size/option3-before-after.png).

## Why it needs a build step
Many tools read and patch `window.LESSON` in index.html in place (patch_site_lessons.py, the Guide fixes, materials and more). The repo's pages must stay plain JSON. So compress only the published copy:
1. Add a workflow, `.github/workflows/pages.yml`. On a push to main, it runs `python3 lessons/_kit/publish.py --stage _site`, then the compress step (3), then `actions/upload-pages-artifact` and `actions/deploy-pages`.
2. Tim changes one setting: **Settings > Pages > Build and deployment > Source: GitHub Actions**, in place of "Deploy from a branch".
   - _config.yml is no longer used by Pages; EXCLUDE in publish.py still decides what goes live.
   - With this in place, lessons/bundles/ and lessons/styles/ could also be built here instead of committed.
3. The compress step: in each staged `lessons/<slug>/index.html`, replace
   - `<script>window.LESSON = {...};</script>` with `<script>window.LESSON = __awz("<base64>");</script>`
   - `<script>Object.assign(window.LESSON, {...});</script>` with the same, using `__awz`
   
   Use the same format as lessons/bundles (4-byte length, then raw deflate). `__awz` is tiny-inflate (as in lessons/player/databundles.js) plus a base64 decode. It must run before those scripts: put it in a small `lessons/player/awz.js`, loaded by a `<script src>` that the compress step adds in front of them.
4. Readers that parse a lesson page's text for LESSON must decode it too:
   - home/stations.js (around line 29: `/window\.LESSON\s*=\s*(\{...\})/`)
   - lessons/player/short.js (around line 257, m1/m2)
   
   They should accept both forms (plain JSON or `__awz("...")`).
5. Test the staged copy against main, as for PR 96: lesson pages (Guide, Steps, Short lesson), home Stations and the print builder, with the suites in lessons/_kit/handoff/team/tests.

Effort: 2 to 3 days. Risk: medium-high, because it changes how the site goes live. Keep the old branch deploy as the fallback until the first Actions deploy is checked.
