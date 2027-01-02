# Handoff: printable materials 16 and up (11 Dec)

Branch: `claude/project-thread-mbausw` = PR 42's branch + 1 commit ("Printable materials 16 and up"). Patch copy: /mnt/project-files/m16-printables/. Contact sheets: m16-printables/new-pages-1..4.jpg.

Done: 22 new page sets in `lessons/_kit/materials/printables.js` (ids = materials-list ids, so `mapId` finds them), variants + `variantFor` rules, TODO.md status. String, stickers, weights, timer stay list-only.

To do when PR 42 merges:
1. Branch from latest main, cherry-pick the one commit (not PR 42's commits).
2. `node lessons/_kit/materials/render_printables.js`, commit the new PDFs in print/.
3. Print one page at 100% to check true size; open the PR (attribution lines, assign timjmills).
