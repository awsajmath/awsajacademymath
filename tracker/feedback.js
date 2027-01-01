/* The feedback route of the tracker Worker (awsaj-math-tracker-api), from lessons/_kit/TRACKER_FEEDBACK.md, with the
   student-data guard (student_guard.js) wired in. The Worker's full source lives in the Cloudflare dashboard, not in
   this repo: DEPLOY.md says how to paste this in. The "name" column keeps the teacher's name, sent as "teacher".
   POST /api/feedback          store one note
   GET  /api/feedback          list, newest first
   POST /api/feedback/status   { status, reply } (Tim only; the row is chosen by the "id" or "row" field or ?row=) */
import { refuseStudentFields } from './student_guard.js';

/* The same allow-list as the Worker's cors() helper (in the dashboard source): the site, the old address, and env.ALLOW_ORIGIN. */
const ALLOWED = ['https://awsaj-math.tjm-my-worker.workers.dev', 'https://awsajmath.cultivatingthedigital.org', 'https://awsajmath.github.io', 'https://timjmills.github.io'];
function allowOriginFor(o, env) {
  const list = env && env.ALLOW_ORIGIN && !ALLOWED.includes(env.ALLOW_ORIGIN) ? [...ALLOWED, env.ALLOW_ORIGIN] : ALLOWED;
  return list.includes(o) ? o : list[0];
}

async function handleFeedback(request, env) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith('/api/feedback')) return null;
  const WHO = null;                    // ← the Worker's own "who is signed in" function, e.g. getTeacher (Step 3.5)
  const db = env.DB;                   // ← the D1 binding name from Step 1
  // CORS allow-list (deployed by Tim, 28 Nov): the request's own origin if listed, else the site's address
  const cors = { 'access-control-allow-origin': allowOriginFor(request.headers.get('Origin'), env), 'vary': 'Origin',
    'access-control-allow-headers': 'content-type,authorization', 'access-control-allow-methods': 'GET,POST,OPTIONS' };
  const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { ...cors, 'content-type': 'application/json' } });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...cors, 'access-control-max-age': '86400' } });
  const refused = await refuseStudentFields(request, cors); if (refused) return refused;   // no student data (HANDOFF_STREAMS 4.5)
  let teacher = null;
  if (WHO) { try { teacher = await WHO(request, env); } catch (e) { teacher = null; } }
  const who = t => t ? String(t.name || t.email || t.id || 'teacher') : null;
  // Tim only (18 Dec): reading and marking notes is for Tim's account (teacher id 1, 5TI). Sending stays open to everyone.
  const isTim = t => !!t && (Number(t.id) === 1 || t.isAdmin === true || t.is_admin === 1);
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
      s(b.teacher, 120), who(teacher), s(b.url, 500), s(b.ua, 300), s(b.device, 40), s(b.version, 80), s(b.cid, 40)
    ).run();
    return json({ ok: true });
  }
  if (request.method === 'GET' && url.pathname === '/api/feedback') {
    if (WHO && !teacher) return json({ error: 'sign in first' }, 401);
    if (WHO && !isTim(teacher)) return json({ error: 'Tim only' }, 403);
    const where = [], args = [];
    const add = (col, v) => { if (v) { args.push(v); where.push(`${col} = ?${args.length}`); } };
    const st = url.searchParams.get('status') || 'open';
    if (st !== 'all') add('status', st);
    ['type', 'lesson', 'tool', 'grade'].forEach(k => add(k, url.searchParams.get(k)));
    const before = int(url.searchParams.get('before')); if (before) { args.push(before); where.push(`id < ?${args.length}`); }   // older notes, 2,000 at a time (1 Jan 2027)
    const limit = Math.min(2000, Math.max(1, parseInt(url.searchParams.get('limit'), 10) || 500));
    const q = db.prepare(`SELECT * FROM feedback ${where.length ? 'WHERE ' + where.join(' AND ') : ''} ORDER BY id DESC LIMIT ${limit}`);
    const r = await (args.length ? q.bind(...args) : q).all();
    return json({ items: r.results || [] });
  }
  if (request.method === 'POST' && url.pathname === '/api/feedback/status') {
    if (!teacher) return json({ error: 'sign in first' }, 401);
    if (!isTim(teacher)) return json({ error: 'Tim only' }, 403);
    const b = await request.json().catch(() => ({}));
    const status = ['open', 'done', 'wontfix'].includes(b.status) ? b.status : 'done';
    await db.prepare('UPDATE feedback SET status = ?1, reply = COALESCE(?2, reply) WHERE id = ?3').bind(status, s(b.reply, 2000), int(b.id != null ? b.id : b.row != null ? b.row : url.searchParams.get('row'))).run();
    return json({ ok: true });
  }
  return json({ error: 'not found' }, 404);
}

export { handleFeedback };
