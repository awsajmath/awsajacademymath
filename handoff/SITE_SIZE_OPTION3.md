# Site size, option 3: compress the Guide notes in lesson pages (planned, not built)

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
