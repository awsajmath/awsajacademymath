# Deploy note for Tim: Progress sign-in and save (14 Dec)

The site side is in this PR. The database side is `tracker/progress.js`, and it is NOT live until you paste it into the
Worker `awsaj-math-tracker-api` (its source lives in the Cloudflare dashboard, not in this repo). About 5 minutes.
Until you do, the Progress page works as before (saved on the computer) and "Sign in to save" answers "Could not sign in".

## Steps
1. dash.cloudflare.com > Workers & Pages > **awsaj-math-tracker-api** > **Edit code**.
2. At the very bottom of the main file, paste the whole of `tracker/progress.js`, without its last line (`export { ... }`).
3. In the request handler (`export default { async fetch(request, env, ctx) {`), add this line near the top, before the
   other routes (after the student-data guard lines if they are there):
   ```js
   const pg = await handleProgress(request, env); if (pg) return pg;
   ```
4. If your D1 binding is not called `DB`, change `env.DB` in the pasted code (one place, marked with an arrow).
5. Click **Deploy**. The two tables (`progress_teachers`, `progress_tokens`) make themselves on the first request.

## Who can reset PINs
The line `const PROGRESS_ADMINS = ['tim m'];` at the top of the pasted code: first name + last initial, small letters.
Sign in on the Progress page as Tim M (any class) and a **Teacher sign-ins** button shows beside "Hello, Tim".
Reset PIN clears the PIN only. The teacher's next sign-in types a new PIN twice and it becomes theirs.

## What is stored
One row per teacher sign-in: first name, last initial, class, a scrambled PIN (never the PIN itself), and one text field
with their instructional groups and taught / given marks. No student data. Request fields never use the words the
student-data guard refuses (`student`, `name`, `id`, `score`).

## Check it
- In this repo: `node tracker/test/progress_test.mjs` prints `58 passed, 0 failed`.
- Live: on the Progress page press **Sign in to save**, type a new name, class and PIN. It asks for the PIN again, then
  says "Hello, <first name>". Open the site on another computer, sign in the same way, and the same groups are there.
