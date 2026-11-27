# Tracker change: lesson feedback

The lesson player's 💬 button sends feedback to the My Teaching tracker (`awsaj-math-tracker-api`, Cloudflare Worker + D1).
Until the Worker has the routes below, each note is kept in the teacher's browser and sent automatically
the next time a lesson is opened after the change is live. Nothing is lost.

## 1. Add the table (Cloudflare dashboard → D1 → the tracker database → Console)

```sql
CREATE TABLE IF NOT EXISTS feedback (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL,
  lesson TEXT NOT NULL,          -- e.g. G4_Multiples
  grade TEXT, title TEXT,
  view TEXT,                     -- slide | sheet
  slide INTEGER, section TEXT, page INTEGER,
  kind TEXT, note TEXT NOT NULL,
  name TEXT, teacher TEXT,       -- teacher = signed-in teacher, when there is one
  status TEXT NOT NULL DEFAULT 'open',   -- open | done | wontfix
  reply TEXT
);
CREATE INDEX IF NOT EXISTS feedback_lesson ON feedback(lesson, status);
```

## 2. Add the routes to the Worker

Paste this function into the Worker and call it at the top of the request handler, before the existing routes:
`const fb = await handleFeedback(request, env, cors); if (fb) return fb;`
(`cors` = the headers the Worker already adds, with `Access-Control-Allow-Origin: https://timjmills.github.io`;
`env.DB` = the D1 binding name the Worker already uses; change it if yours is different.)

```js
async function handleFeedback(request, env, cors) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith('/api/feedback')) return null;
  const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { ...cors, 'content-type': 'application/json' } });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...cors,
    'access-control-allow-methods': 'GET,POST,PATCH,OPTIONS', 'access-control-allow-headers': 'content-type,authorization' } });
  // who is signed in (optional for POST). Reuse the Worker's own token check here if it has one:
  const teacher = (typeof teacherFromRequest === 'function') ? await teacherFromRequest(request, env).catch(() => null) : null;
  if (request.method === 'POST') {
    const b = await request.json().catch(() => null);
    if (!b || !b.lesson || !b.note || String(b.note).length > 4000) return json({ error: 'lesson and note are required' }, 400);
    await env.DB.prepare(`INSERT INTO feedback (created_at, lesson, grade, title, view, slide, section, page, kind, note, name, teacher)
      VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12)`).bind(new Date().toISOString(), b.lesson, b.grade || null, b.title || null,
      b.view || null, b.slide || null, b.section || null, b.page || null, b.kind || null, String(b.note).slice(0, 4000),
      (b.name || '').slice(0, 120), teacher ? (teacher.email || teacher.name || null) : null).run();
    return json({ ok: true });
  }
  if (request.method === 'GET') {           // list, newest first; ?lesson=G4_Multiples&status=open
    const lesson = url.searchParams.get('lesson'), status = url.searchParams.get('status') || 'open';
    const q = lesson ? env.DB.prepare('SELECT * FROM feedback WHERE lesson=?1 AND status=?2 ORDER BY id DESC').bind(lesson, status)
                     : env.DB.prepare('SELECT * FROM feedback WHERE status=?1 ORDER BY id DESC LIMIT 500').bind(status);
    return json({ items: (await q.all()).results });
  }
  if (request.method === 'PATCH') {         // mark done: { id, status: 'done', reply }
    if (!teacher) return json({ error: 'sign in first' }, 401);
    const b = await request.json().catch(() => ({}));
    await env.DB.prepare('UPDATE feedback SET status=?1, reply=?2 WHERE id=?3').bind(b.status || 'done', b.reply || null, b.id).run();
    return json({ ok: true });
  }
  return json({ error: 'not found' }, 404);
}
```

## 3. Check it
Open any customized lesson on the site, press 💬, send a note, then open
`https://awsaj-math-tracker-api.tjm-my-worker.workers.dev/api/feedback` in the browser: the note is listed.

## 4. Problem-specific feedback (27 Nov, player pl1)
Every note now says which problem it is about, and tool windows have their own 💬. The POST body has these extra keys:
`tags` (array: Too hard, Too easy, Mistake/error, Tool problem, Wording, Other), `problem` (the data-q id, e.g. `youdo-2`,
or the label), `problemLabel` ("You Do 3"), `problemText` (the problem's words), `tool` (tool key, e.g. `pvchart`),
`toolCfg` (the values the tool was loaded with), `text` (the teacher's note alone).
Until the Worker stores them, nothing is lost: `kind` = the tags joined, `section` = "<section> · <problem label>", and
`note` = the teacher's note followed by "Problem: ..." and "Tool: ... {values}" lines.
To store them as columns (optional):
```sql
ALTER TABLE feedback ADD COLUMN tags TEXT;
ALTER TABLE feedback ADD COLUMN problem TEXT;
ALTER TABLE feedback ADD COLUMN problem_label TEXT;
ALTER TABLE feedback ADD COLUMN problem_text TEXT;
ALTER TABLE feedback ADD COLUMN tool TEXT;
ALTER TABLE feedback ADD COLUMN tool_cfg TEXT;
```
and add to the INSERT: `JSON.stringify(b.tags || [])`, `b.problem`, `b.problemLabel`, `b.problemText`, `b.tool`,
`b.toolCfg ? JSON.stringify(b.toolCfg) : null`.
