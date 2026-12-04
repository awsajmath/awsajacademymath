# Deploy note for Tim: tracker refuses student data (HANDOFF_STREAMS 4.5)

The Worker `awsaj-math-tracker-api` is edited in the Cloudflare dashboard; its full source is not in this repo, so this
change is NOT live until you paste it in. About 5 minutes.

## What changes
- Any POST / PUT / PATCH with a JSON field named `student`, `name`, `id` or `score` (any letter case, nested in objects or
  arrays) gets **400** and nothing is stored.
- The feedback "name" column is now filled from the `teacher` field (the site already sends it that way).
- "Mark done" on `lessons/feedback.html` now sends `row` instead of `id`. Deploy the Worker change at the same time as
  the site change, or Mark done does nothing until you do (notes are still sent and kept).

## Steps
1. dash.cloudflare.com > Workers & Pages > **awsaj-math-tracker-api** > **Edit code**.
2. At the very bottom of the main file, paste the whole of `tracker/student_guard.js`, without its last line
   (`export { ... }`).
3. Replace your existing `handleFeedback` function with the one in `tracker/feedback.js` (from `async function
   handleFeedback` to its closing `}`; leave out the `import` and `export` lines). If you set `const WHO = getTeacher;`
   before, set it again.
4. In the request handler (`export default { async fetch(request, env, ctx) {`), make these the first lines inside:
   ```js
   const refused = await refuseStudentFields(request, cors);
   if (refused) return refused;
   const fb = await handleFeedback(request, env); if (fb) return fb;
   ```
5. Click **Deploy**.

## Check it
- In this repo: `node tracker/test/student_guard_test.mjs` prints `22 passed, 0 failed`.
- Live (any terminal):
  ```
  curl -s -X POST https://awsaj-math-tracker-api.tjm-my-worker.workers.dev/api/feedback \
    -H 'content-type: application/json' -d '{"note":"test","student":"SAMPLE Student A"}'
  ```
  answers `{"error":"refused: the tracker holds no student data (field \"student\")"}` with status 400.
- Sign-in, "taught" marks and feedback from the site keep working (their bodies have none of those fields).

## D1 schema review
The `feedback` table has a `name` column (teacher name, from `teacher`) and an `id` primary key (row number). Neither can
hold student data any more: the guard refuses those fields in requests. No column needs dropping.

## CORS (deployed 28 Nov 2026)
The Worker answers each request with its own origin when it is on the allow-list: https://awsaj-math.tjm-my-worker.workers.dev
(the site), https://timjmills.github.io (the old address, still listed) and `env.ALLOW_ORIGIN`; any other origin gets the site's
address. `Vary: Origin` is set. Both places changed: the `cors()` helper and the feedback route (mirrored in feedback.js here).
Backup of the code before the change: the Drive Doc "awsaj-math-tracker-api backup 2026-11-28"; the edited code: "awsaj-math-tracker-api CORS edit 2026-11-28".
Not deployed yet: the student-data guard (student_guard.js, above).

