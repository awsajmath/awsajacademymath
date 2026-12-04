# Tracker change: feedback on every tool, problem, slide and the site

Every 💬 on the site sends a note to the My Teaching tracker (`awsaj-math-tracker-api`, Cloudflare Worker + D1):

| Where the 💬 is | type | What the note says it is about |
|---|---|---|
| A tool window's title bar (floating or side by side) | `tool` | the tool, the values it was opened with, the problem it was opened for |
| The small 💬 ✕ chip on pieces on the slide (counters, ten frames, rods, cubes, place value chart, grid) | `tool` | the tool, its set-up values, what is on the slide now (e.g. 7 red, 3 yellow) |
| The "💬 Magic pen" pill shown while 🪄 / ✨ is on | `tool` | `magic-color` (with the colour) or `magic-answer` |
| A planned tool's "We need this tool" (best tools row) | `tool` | the planned tool (`planned: true`) |
| Each problem's heading in Guide D, and next to each problem number on the student sheet | `problem` | the problem (key, label, words) |
| The bottom bar 💬 (K) — a switch at the top picks: This problem · This tool · This slide/page · General | any | |
| "💬 Feedback" at the bottom right of the home page | `general` | the site |

**Right now the tracker does not have the feedback route** (`/api/feedback` answers 404 "No such endpoint."), so every note
waits in the teacher's browser (the 💬 button shows how many). Nothing is lost: once the steps below are done, the waiting
notes are sent automatically the next time that teacher opens a lesson or the home page (and every 3 minutes while one is open).

Teachers read the notes at **`lessons/feedback.html`** (https://awsaj-math.tjm-my-worker.workers.dev/lessons/feedback.html):
filters for type, grade, lesson, tool, tag and status, counts per tool and per problem, and Mark done. Until the route is
installed it says so and shows the notes waiting in that browser (with a Download button).

---

## Step by step for Tim (about 10 minutes, all in the Cloudflare dashboard)

### Step 1. Find the tracker's database name
1. Go to **https://dash.cloudflare.com** and sign in.
2. In the left menu click **Compute (Workers)** → **Workers & Pages** (older dashboards: **Workers & Pages**).
3. Click **awsaj-math-tracker-api**.
4. Click the **Settings** tab, then **Bindings**. You will see a **D1 database** binding, e.g. `DB` → `awsaj-tracker`.
   Write down both: the **variable name** (left, e.g. `DB`) and the **database name** (right).

### Step 2. Make the feedback table
1. In the left menu click **Storage & Databases** → **D1 SQL Database**.
2. Click the database name from Step 1.
3. Click the **Console** tab.
4. Paste this whole block and click **Execute**:

```sql
CREATE TABLE IF NOT EXISTS feedback (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL,        -- when the tracker got it
  sent_at TEXT,                    -- when the teacher pressed Send (it may have waited in the browser)
  type TEXT,                       -- tool | problem | slide | general
  lesson TEXT NOT NULL,            -- e.g. G4_Multiples ('site' for the home page)
  grade TEXT, title TEXT,
  view TEXT,                       -- slide | sheet | home
  slide INTEGER, section TEXT, page INTEGER,
  problem TEXT,                    -- the problem's key, e.g. youdo-3
  problem_label TEXT,              -- e.g. You Do 4
  problem_text TEXT,
  tool TEXT,                       -- tool key, e.g. pvchart, counters, magic-color
  tool_cfg TEXT,                   -- JSON: the values the tool was opened with
  tool_state TEXT,                 -- JSON: what the pieces showed when the note was sent
  tags TEXT,                       -- JSON array, e.g. ["Too hard","Confusing wording"]
  kind TEXT,                       -- the tags joined (older notes)
  text TEXT,                       -- the teacher's words alone
  note TEXT NOT NULL,              -- the words + "Problem: ..." / "Tool: ..." lines
  name TEXT, teacher TEXT,         -- name typed, or the signed-in teacher
  url TEXT, ua TEXT, device TEXT,  -- page, browser/screen, board | laptop | desktop | tablet/phone
  version TEXT,                    -- e.g. "player 2026-11-27 #adacd7e2"
  cid TEXT,                        -- the note's own id (stops a re-sent note being stored twice)
  status TEXT NOT NULL DEFAULT 'open',   -- open | done | wontfix
  reply TEXT
);
CREATE INDEX IF NOT EXISTS feedback_lesson ON feedback(lesson, status);
CREATE INDEX IF NOT EXISTS feedback_type ON feedback(type, status);
CREATE INDEX IF NOT EXISTS feedback_tool ON feedback(tool, status);
CREATE UNIQUE INDEX IF NOT EXISTS feedback_cid ON feedback(cid);
```

You should see "Executed" with no error. (If you ever made the older, smaller `feedback` table, use the lines in
**"Already have a feedback table?"** at the bottom instead.)

### Step 3. Add the feedback code to the Worker
1. Go back to **Workers & Pages** → **awsaj-math-tracker-api**.
2. Click **Edit code** (the `</>` button, top right). The Worker's code opens in the browser.
3. Scroll to the **very bottom** of the main file (usually `worker.js` or `index.js`) and paste the whole block below.
4. Find the line that starts the request handler. It looks like one of these:
   - `export default { async fetch(request, env, ctx) {`
   - `async function handleRequest(request, env) {`
   Right after that `{`, as the first line inside, paste:

   ```js
   const fb = await handleFeedback(request, env); if (fb) return fb;
   ```
5. **Sign-in (recommended).** Teachers' names and notes should only be readable by signed-in teachers. Look in the Worker
   for the code that handles `/api/marks` or `/api/admin/summary`: it finds the signed-in teacher from the
   `Authorization: Bearer ...` token, with a line like `const teacher = await getTeacher(request, env)` (the name may differ:
   `auth`, `requireTeacher`, `teacherFromToken`, ...). In the pasted block, change the line
   `const WHO = null;` to use that function, e.g. `const WHO = getTeacher;`.
   If you leave `WHO = null`, everything works, but anyone with the link can read the feedback list and nobody can mark
   notes done from the page (you can still do it in the D1 console).
6. If Step 1 showed a variable name other than `DB`, change `env.DB` in the line `const db = env.DB;`.
7. Click **Deploy** (top right).

```js
/* ---------- feedback from the lesson player and the site (lessons/_kit/TRACKER_FEEDBACK.md) ----------
   POST /api/feedback          store one note (anyone; the teacher is taken from the sign-in token when there is one)
   GET  /api/feedback          list, newest first: ?status=open|done|wontfix|all &type= &lesson= &tool= &grade= &limit=
   POST /api/feedback/status   { id, status: 'open'|'done'|'wontfix', reply }  (signed-in teachers) */
async function handleFeedback(request, env) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith('/api/feedback')) return null;
  const WHO = null;                    // ← the Worker's own "who is signed in" function, e.g. getTeacher (Step 3.5)
  const db = env.DB;                   // ← the D1 binding name from Step 1
  const cors = { 'access-control-allow-origin': allowOriginFor(request.headers.get('Origin'), env), 'vary': 'Origin',   // allow-list: tracker/feedback.js
    'access-control-allow-headers': 'content-type,authorization', 'access-control-allow-methods': 'GET,POST,OPTIONS' };
  const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { ...cors, 'content-type': 'application/json' } });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...cors, 'access-control-max-age': '86400' } });
  let teacher = null;
  if (WHO) { try { teacher = await WHO(request, env); } catch (e) { teacher = null; } }
  const who = t => t ? String(t.name || t.email || t.id || 'teacher') : null;
  const s = (v, n) => v == null || v === '' ? null : String(v).slice(0, n);
  const j = (v, n) => v == null ? null : (typeof v === 'string' ? v : JSON.stringify(v)).slice(0, n);
  const int = v => Number.isFinite(+v) && v !== null && v !== '' ? Math.round(+v) : null;

  if (request.method === 'POST' && url.pathname === '/api/feedback') {
    const b = await request.json().catch(() => null);
    if (!b || !b.note || String(b.note).length > 8000) return json({ error: 'note is required' }, 400);
    const type = ['tool', 'problem', 'slide', 'general'].includes(b.type) ? b.type : (b.tool ? 'tool' : b.problem ? 'problem' : 'slide');
    await db.prepare(`INSERT OR IGNORE INTO feedback (created_at, sent_at, type, lesson, grade, title, view, slide, section, page,
        problem, problem_label, problem_text, tool, tool_cfg, tool_state, tags, kind, text, note, name, teacher, url, ua, device, version, cid)
      VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17,?18,?19,?20,?21,?22,?23,?24,?25,?26,?27)`).bind(
      new Date().toISOString(), s(b.at, 40), type, s(b.lesson, 120) || 'site', s(b.grade, 10), s(b.title, 200), s(b.view, 20),
      int(b.slide), s(b.section, 200), int(b.page),
      s(b.problem, 120), s(b.problemLabel, 120), s(b.problemText, 600), s(b.tool, 60), j(b.toolCfg, 2000), j(b.toolState, 1000),
      j(Array.isArray(b.tags) ? b.tags.slice(0, 12) : [], 500), s(b.kind, 300), s(b.text, 4000), String(b.note).slice(0, 8000),
      s(b.name, 120) || s(b.teacher, 120), who(teacher), s(b.url, 500), s(b.ua, 300), s(b.device, 40), s(b.version, 80), s(b.cid, 40)
    ).run();
    return json({ ok: true });
  }
  if (request.method === 'GET' && url.pathname === '/api/feedback') {
    if (WHO && !teacher) return json({ error: 'sign in first' }, 401);
    const where = [], args = [];
    const add = (col, v) => { if (v) { args.push(v); where.push(`${col} = ?${args.length}`); } };
    const st = url.searchParams.get('status') || 'open';
    if (st !== 'all') add('status', st);
    ['type', 'lesson', 'tool', 'grade'].forEach(k => add(k, url.searchParams.get(k)));
    const limit = Math.min(2000, Math.max(1, parseInt(url.searchParams.get('limit'), 10) || 500));
    const q = db.prepare(`SELECT * FROM feedback ${where.length ? 'WHERE ' + where.join(' AND ') : ''} ORDER BY id DESC LIMIT ${limit}`);
    const r = await (args.length ? q.bind(...args) : q).all();
    return json({ items: r.results || [] });
  }
  if (request.method === 'POST' && url.pathname === '/api/feedback/status') {
    if (!teacher) return json({ error: 'sign in first' }, 401);
    const b = await request.json().catch(() => ({}));
    const status = ['open', 'done', 'wontfix'].includes(b.status) ? b.status : 'done';
    await db.prepare('UPDATE feedback SET status = ?1, reply = COALESCE(?2, reply) WHERE id = ?3').bind(status, s(b.reply, 2000), int(b.id)).run();
    return json({ ok: true });
  }
  return json({ error: 'not found' }, 404);
}
```

### Step 4. Check it
1. Open **https://awsaj-math-tracker-api.tjm-my-worker.workers.dev/api/feedback?status=all** in the browser.
   - With `WHO = null`: you see `{"items":[]}` (or the notes already sent).
   - With sign-in on: you see `{"error":"sign in first"}`. That is right: the viewer page sends your sign-in.
2. Open **lessons/feedback.html** on the site (sign in on the home page first, My Teaching). The yellow
   "not set up yet" message is gone.
3. Open any lesson, press 💬, pick a tag, write "test", Send. The toast says **"Your feedback was sent"** (not
   "Saved on this device"). Reload `lessons/feedback.html`: the note is there. Mark it done.
4. Teachers' waiting notes arrive on their own the next time they open a lesson or the home page.

If something goes wrong: in the Worker page, **Logs** (or **Observability**) shows the error. The most common ones:
`no such table: feedback` (Step 2 not run on the same database as the binding) and `env.DB is undefined` (Step 3.6).

---

## What each note contains (the POST body)

```js
{
  "type": "tool",                       // tool | problem | slide | general
  "lesson": "G4_Multiples", "grade": "G4", "title": "Multiples",
  "view": "slide", "slide": 12, "section": "You Do · You Do 3", "page": null,
  "problem": "youdo-2", "problemLabel": "You Do 3", "problemText": "Is 36 a multiple of 4? ...",
  "tool": "counters", "toolCfg": { "k": "counters", "n": 12, "rows": 4 }, "toolState": { "pieces": 12, "red": 9, "yellow": 3 },
  "planned": false,
  "tags": ["Too hard", "Confusing wording"], "kind": "Too hard, Confusing wording",
  "text": "the teacher's words", "note": "the teacher's words\n\nProblem: ...\nTool: ...",
  "name": "Ms A", "teacher": "Ms A", "teacherId": "t12",
  "at": "2026-11-27T10:15:00.000Z", "url": "/awsajacademymath/lessons/g4-multiples/index.html#slide=12",
  "ua": "Chrome 131 · Windows · board · screen 1920x1080 · window 1920x969", "device": "board",
  "version": "player 2026-11-27 #adacd7e2", "cid": "m3x9k2ab12cd"
}
```
Quick tags: problem — Too hard, Too easy, Wrong answer, Confusing wording, Picture problem, Layout problem, Love it;
tool: Doesn't do what I wanted, Looks wrong (picture or drawing), A button doesn't work, Too clunky / too many steps, Too small or too big, Wrong numbers, Need a feature, Love it (older notes: Tool problem, Hard to use, Too small / too big);
slide — Mistake/error, Confusing wording, Picture problem, Layout problem, Too much on it, Love it;
general — Bug, Idea, Hard to find, Slow, Love it, Other.

`kind`, `section` and `note` keep their old meaning, so an older Worker that stores only
`lesson, grade, title, view, slide, section, page, kind, note, name` still keeps everything (inside `note`).

---

## Already have a feedback table?
Only if you made the table from an earlier version of this page (it has `kind` and `note` but no `type`). Run these in the
D1 Console instead of the CREATE TABLE in Step 2 (if one says "duplicate column name", that column is already there: skip it
and run the rest):

```sql
ALTER TABLE feedback ADD COLUMN sent_at TEXT;
ALTER TABLE feedback ADD COLUMN type TEXT;
ALTER TABLE feedback ADD COLUMN problem TEXT;
ALTER TABLE feedback ADD COLUMN problem_label TEXT;
ALTER TABLE feedback ADD COLUMN problem_text TEXT;
ALTER TABLE feedback ADD COLUMN tool TEXT;
ALTER TABLE feedback ADD COLUMN tool_cfg TEXT;
ALTER TABLE feedback ADD COLUMN tool_state TEXT;
ALTER TABLE feedback ADD COLUMN tags TEXT;
ALTER TABLE feedback ADD COLUMN text TEXT;
ALTER TABLE feedback ADD COLUMN url TEXT;
ALTER TABLE feedback ADD COLUMN ua TEXT;
ALTER TABLE feedback ADD COLUMN device TEXT;
ALTER TABLE feedback ADD COLUMN version TEXT;
ALTER TABLE feedback ADD COLUMN cid TEXT;
CREATE INDEX IF NOT EXISTS feedback_type ON feedback(type, status);
CREATE INDEX IF NOT EXISTS feedback_tool ON feedback(tool, status);
CREATE UNIQUE INDEX IF NOT EXISTS feedback_cid ON feedback(cid);
UPDATE feedback SET type = 'slide' WHERE type IS NULL;
```
Then replace the old `handleFeedback` function in the Worker with the one in Step 3 (the call line changes to
`const fb = await handleFeedback(request, env); if (fb) return fb;`).

## For developers
- Player: `lessons/player/player.js`, section "feedback" (`openFb(opt)`, `fbItem`, `sendOne`, `flush`, the queue
  `awsaj_feedback_queue`, `fbGuideMarks`, `fbSheetMarks`, `pieceChip`, `#mgFb`). `AwsajPlayer.feedback(opt)` opens the
  dialog: `{ type, problem: {key,label,text}, tool: {k,cfg,q,state}, title, planned }`.
- Site: `lessons/player/sitefb.js` (loaded by the root `index.html`).
- Viewer: `lessons/feedback.html`.
- Tests: `lessons/_kit/handoff/team/tests/fb2_feedback_test.js` (no server, no real tracker: every request is answered by the test).
