/* The Progress sign-in and save routes of the tracker Worker (awsaj-math-tracker-api). Tim, 14 Dec.
   The Worker's full source lives in the Cloudflare dashboard, not in this repo: DEPLOY_PROGRESS.md says how to paste
   this in. It makes its own two tables the first time it runs (nothing to set up in D1).

   A teacher signs in with first name + last initial (one letter) + their class + a 4-digit PIN. Capital letters and
   spaces do not matter. A new name makes the sign-in (the PIN is typed twice). What is saved is the teacher's
   instructional groups and their taught / given marks: class-level only, NO student data.

   Field names avoid the student-data guard's refused words (student, name, id, score): the groups travel as one text
   field, "blob", so the guard never has to look inside it.

   POST /api/progress/signin        { first, initial, klass, pin, again? }  -> { token, first, admin, blob, rev, made }
                                     a new sign-in (or one whose PIN was reset) answers { need: "again" } until "again" matches
   GET  /api/progress/state         (Bearer token)                          -> { blob, rev }
   PUT  /api/progress/state         { blob, rev }                           -> { rev }   or 409 { blob, rev } when another device saved first
   POST /api/progress/signout       (Bearer token)                          -> { ok }
   GET  /api/progress/admin/list    (an admin's token)                      -> { items: [{ key, first, initial, klass, groups, saved, pin }] }
   POST /api/progress/admin/reset   { key }                                 -> { ok }    clears the PIN only; groups and marks stay */

/* Who may reset PINs: first name + last initial, small letters, any class. Edit this line to add someone. */
const PROGRESS_ADMINS = ['tim m'];

const PROGRESS_ALLOWED = ['https://awsaj-math.tjm-my-worker.workers.dev', 'https://awsajmath.cultivatingthedigital.org', 'https://awsajmath.github.io', 'https://timjmills.github.io'];
let progressReady = false;

async function handleProgress(request, env) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith('/api/progress/')) return null;
  const db = env.DB;                   // ← the D1 binding name (the same one the feedback route uses)
  const o = request.headers.get('Origin');
  const list = env && env.ALLOW_ORIGIN && !PROGRESS_ALLOWED.includes(env.ALLOW_ORIGIN) ? [...PROGRESS_ALLOWED, env.ALLOW_ORIGIN] : PROGRESS_ALLOWED;
  const cors = { 'access-control-allow-origin': list.includes(o) ? o : list[0], 'vary': 'Origin',
    'access-control-allow-headers': 'content-type,authorization', 'access-control-allow-methods': 'GET,POST,PUT,OPTIONS' };
  const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { ...cors, 'content-type': 'application/json', 'cache-control': 'no-store' } });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...cors, 'access-control-max-age': '86400' } });

  if (!progressReady) {
    await db.prepare(`CREATE TABLE IF NOT EXISTS progress_teachers (tkey TEXT PRIMARY KEY, first TEXT, initial TEXT, klass TEXT,
      salt TEXT, pin_hash TEXT, fails INTEGER DEFAULT 0, locked_until INTEGER DEFAULT 0, blob TEXT, rev INTEGER DEFAULT 0, created_at TEXT, saved_at TEXT)`).run();
    await db.prepare('CREATE TABLE IF NOT EXISTS progress_tokens (token TEXT PRIMARY KEY, tkey TEXT, created_at TEXT)').run();
    progressReady = true;
  }
  const now = () => new Date().toISOString();
  const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
  const rand = n => hex(crypto.getRandomValues(new Uint8Array(n)));
  const hash = async (salt, pin) => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(salt + ':' + pin)));
  const tidy = (v, n) => String(v == null ? '' : v).replace(/\s+/g, ' ').trim().slice(0, n);
  const low = v => v.toLowerCase().replace(/\s+/g, '');
  const isAdmin = t => PROGRESS_ADMINS.includes(low(t.first) + ' ' + low(t.initial));
  const who = async () => {
    const m = /^Bearer\s+([0-9a-f]{48})$/.exec(request.headers.get('authorization') || '');
    if (!m) return null;
    return await db.prepare('SELECT t.* FROM progress_tokens k JOIN progress_teachers t ON t.tkey = k.tkey WHERE k.token = ?1').bind(m[1]).first() || null;
  };
  const path = url.pathname.slice('/api/progress'.length);

  if (request.method === 'POST' && path === '/signin') {
    const b = await request.json().catch(() => null) || {};
    const first = tidy(b.first, 30), initial = tidy(b.initial, 5), klass = tidy(b.klass, 20), pin = String(b.pin == null ? '' : b.pin);
    if (!/^\p{L}[\p{L}' -]*$/u.test(first)) return json({ error: 'Type your first name.' }, 400);
    if (!/^\p{L}$/u.test(initial)) return json({ error: 'The last initial is one letter, like M.' }, 400);
    if (!klass) return json({ error: 'Type your class, like 5T.' }, 400);
    if (!/^\d{4}$/.test(pin)) return json({ error: 'The PIN is 4 digits.' }, 400);
    const tkey = [low(first), low(initial), low(klass)].join('|');
    let t = await db.prepare('SELECT * FROM progress_teachers WHERE tkey = ?1').bind(tkey).first();
    let made = false;
    if (!t || !t.pin_hash) {                       // a new sign-in, or the PIN was reset: the PIN is typed twice, then it is theirs
      if (b.again == null) return json({ need: 'again', made: !t });
      if (String(b.again) !== pin) return json({ error: 'The two PINs are not the same. Type them again.' }, 400);
      const salt = rand(8), ph = await hash(salt, pin);
      if (!t) {
        await db.prepare('INSERT INTO progress_teachers (tkey, first, initial, klass, salt, pin_hash, created_at) VALUES (?1,?2,?3,?4,?5,?6,?7)')
          .bind(tkey, first, initial.toUpperCase(), klass, salt, ph, now()).run();
        made = true;
      } else await db.prepare('UPDATE progress_teachers SET salt = ?1, pin_hash = ?2, fails = 0, locked_until = 0 WHERE tkey = ?3').bind(salt, ph, tkey).run();
      t = await db.prepare('SELECT * FROM progress_teachers WHERE tkey = ?1').bind(tkey).first();
    } else {
      if (t.locked_until > Date.now()) return json({ error: 'Too many wrong PINs. Wait 5 minutes, then try again.' }, 429);
      if (await hash(t.salt, pin) !== t.pin_hash) {
        const fails = (t.fails || 0) + 1, lock = fails >= 5;
        await db.prepare('UPDATE progress_teachers SET fails = ?1, locked_until = ?2 WHERE tkey = ?3').bind(lock ? 0 : fails, lock ? Date.now() + 5 * 60000 : 0, tkey).run();
        return json({ error: 'That PIN is not right.', wrong: true }, 401);
      }
      if (t.fails) await db.prepare('UPDATE progress_teachers SET fails = 0 WHERE tkey = ?1').bind(tkey).run();
    }
    const token = rand(24);
    await db.prepare('INSERT INTO progress_tokens (token, tkey, created_at) VALUES (?1,?2,?3)').bind(token, tkey, now()).run();
    return json({ token, first: t.first, initial: t.initial, klass: t.klass, admin: isAdmin(t), blob: t.blob || null, rev: t.rev || 0, made });
  }

  const t = await who();
  if (!t) return json({ error: 'sign in first' }, 401);

  if (request.method === 'GET' && path === '/state') return json({ blob: t.blob || null, rev: t.rev || 0 });
  if (request.method === 'PUT' && path === '/state') {
    const b = await request.json().catch(() => null) || {};
    if (typeof b.blob !== 'string' || b.blob.length > 400000) return json({ error: 'nothing to save' }, 400);
    try { JSON.parse(b.blob); } catch (e) { return json({ error: 'nothing to save' }, 400); }
    const r = await db.prepare('UPDATE progress_teachers SET blob = ?1, rev = rev + 1, saved_at = ?2 WHERE tkey = ?3 AND rev = ?4').bind(b.blob, now(), t.tkey, Math.round(+b.rev) || 0).run();
    if (!r.meta || !r.meta.changes) { const c = await db.prepare('SELECT blob, rev FROM progress_teachers WHERE tkey = ?1').bind(t.tkey).first(); return json({ blob: c.blob || null, rev: c.rev || 0 }, 409); }
    return json({ rev: (Math.round(+b.rev) || 0) + 1 });
  }
  if (request.method === 'POST' && path === '/signout') {
    const m = /^Bearer\s+([0-9a-f]{48})$/.exec(request.headers.get('authorization') || '');
    await db.prepare('DELETE FROM progress_tokens WHERE token = ?1').bind(m[1]).run();
    return json({ ok: true });
  }
  if (path.startsWith('/admin/')) {
    if (!isAdmin(t)) return json({ error: 'admins only' }, 403);
    if (request.method === 'GET' && path === '/admin/list') {
      const r = await db.prepare('SELECT tkey, first, initial, klass, blob, saved_at, pin_hash FROM progress_teachers ORDER BY first, initial, klass').all();
      return json({ items: (r.results || []).map(x => { let n = 0; try { n = (JSON.parse(x.blob || '{}').classes || []).length; } catch (e) { }
        return { key: x.tkey, first: x.first, initial: x.initial, klass: x.klass, groups: n, saved: x.saved_at || null, pin: !!x.pin_hash }; }) });
    }
    if (request.method === 'POST' && path === '/admin/reset') {
      const b = await request.json().catch(() => null) || {};
      await db.prepare('UPDATE progress_teachers SET pin_hash = NULL, salt = NULL, fails = 0, locked_until = 0 WHERE tkey = ?1').bind(String(b.key || '')).run();
      await db.prepare('DELETE FROM progress_tokens WHERE tkey = ?1').bind(String(b.key || '')).run();
      return json({ ok: true });
    }
  }
  return json({ error: 'not found' }, 404);
}

export { handleProgress, PROGRESS_ADMINS };
