/* The live part of the PD (Ana, 31 Dec 2026): a Worker of its own, "awsaj-pd-live", on awsajmath.cultivatingthedigital.org/pd-live/*.
   The slides and the book work without it. It keeps one small store for each live PD (a Durable Object), and empties it after 7 days.
     POST /pd-live/open                 the presenter starts: {room, key}. Only the key can read, or end, the room.
     PUT  /pd-live/r/ROOM/book          a book sends its own answers: {id, team, v}. No names. id is a secret of that book, so nobody can change another one.
     GET  /pd-live/r/ROOM               {live, at, to}: is this code right, the activity the presenter started (at: {p, n}), and the one each team was sent to (to: {"3": {p, n, ask}})
     PUT  /pd-live/r/ROOM/at            the presenter: start an activity, {p: the page of the book, team: only this one, ask: the books ask first, w: only say Look at the board}
     GET  /pd-live/r/ROOM/all           the presenter (Authorization: Bearer key): the books, without names and in no order
     DELETE /pd-live/r/ROOM             the presenter: end it and delete everything
   No student data: the book leaves out notes, "my own class" and what one partner says about the other, and refuses here what it does not know. */
import { DurableObject } from 'cloudflare:workers';
const KEEP = 7 * 864e5, MAXBOOKS = 150, MAXBODY = 24000, ROOMS = 30;
const out = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' } });
const hash = async (t) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, '0')).join('');
const PAGES = /^(today|a1|a1b|a2|a3|a3b|a4|a4b|a4t|a4s|a4c|a5|a6|a7|a8|s2|exit)-/,
  PRIVATE = /notes$|who-|group-name$|-row-\d-group$|^a1b-student-|^a4s-this-student|^a4s-what-i-will-say|^a4c-(i-liked|next-time|said|asked|used|showed)/, TEAM = /^(PK4|K|[1-5])$/;

export class Room extends DurableObject {
  constructor(ctx, env) { super(ctx, env); ctx.blockConcurrencyWhile(async () => { ctx.storage.sql.exec('CREATE TABLE IF NOT EXISTS book (id TEXT PRIMARY KEY, team TEXT, v TEXT)'); }); }
  async start(keyHash) { if (await this.ctx.storage.get('key')) return false; await this.ctx.storage.put({ key: keyHash, day: Date.now() }); await this.ctx.storage.setAlarm(Date.now() + KEEP); return true; }
  async live() { return !!(await this.ctx.storage.get('key')); }
  async look() { const m = await this.ctx.storage.get(['key', 'at', 'to']); return { live: !!m.get('key'), at: m.get('at') || null, to: m.get('to') || {} }; }
  async at(p, team, ask, w) {   // everyone, or one team. ask: the books show Go there / Stay here and move only on a tap
    const o = { p, n: Date.now() }; if (ask || team) o.ask = 1; if (w) o.w = 1; if (!team) return this.ctx.storage.put({ at: o, to: {} }); const to = (await this.ctx.storage.get('to')) || {}; to[team] = o; await this.ctx.storage.put('to', to);
  }
  async owner(k) { return (await this.ctx.storage.get('key')) === k; }
  async put(id, team, v) {
    if (!(await this.live())) return 404;
    const S = this.ctx.storage.sql, has = S.exec('SELECT 1 FROM book WHERE id = ?', id).toArray().length;
    if (!has && S.exec('SELECT COUNT(*) AS n FROM book').one().n >= MAXBOOKS) return 429;
    S.exec('INSERT INTO book VALUES (?, ?, ?) ON CONFLICT(id) DO UPDATE SET team = excluded.team, v = excluded.v', id, team, v); return 200;
  }
  async drop(id) { this.ctx.storage.sql.exec('DELETE FROM book WHERE id = ?', id); }
  async all() { return this.ctx.storage.sql.exec('SELECT team, v FROM book ORDER BY id').toArray().map((b) => ({ team: b.team, v: JSON.parse(b.v) })); }
  async end() { await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); }
  async alarm() { await this.ctx.storage.deleteAll(); }
  // one object counts the rooms started today, so nobody can fill the store
  async count() { const d = new Date().toISOString().slice(0, 10), c = (await this.ctx.storage.get('c')) || {}; const n = c.d === d ? c.n + 1 : 1; if (n > ROOMS) return false; await this.ctx.storage.put('c', { d, n }); return true; }
}

export default {
  async fetch(req, env) {
    const u = new URL(req.url), p = u.pathname.replace(/^\/pd-live\/?/, '').split('/'), room = (r) => env.ROOM.get(env.ROOM.idFromName('room-' + r));
    try {
      const o = req.headers.get('origin'); if (o && o !== u.origin && new URL(o).host !== req.headers.get('host')) return out({ error: 'other site' }, 403);
      if (p[0] === 'open' && req.method === 'POST') {
        if (!(await env.ROOM.get(env.ROOM.idFromName('lobby')).count())) return out({ error: 'too many today' }, 429);
        const key = [...crypto.getRandomValues(new Uint8Array(24))].map((b) => b.toString(16).padStart(2, '0')).join('');
        for (let i = 0; i < 8; i++) { const r = String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000)); if (await room(r).start(await hash(key))) return out({ room: r, key }); }
        return out({ error: 'try again' }, 503);
      }
      if (p[0] !== 'r' || !/^\d{6}$/.test(p[1] || '')) return out({ error: 'not found' }, 404);
      const R = room(p[1]);
      if (p[2] === undefined && req.method === 'GET') return out(await R.look());
      if (p[2] === 'book' && req.method === 'PUT') {
        const t = await req.text(); if (t.length > MAXBODY) return out({ error: 'too long' }, 413);
        let b; try { b = JSON.parse(t); } catch (e) { return out({ error: 'not json' }, 400); }
        if (!b || !/^[a-f0-9]{32}$/.test(b.id || '')) return out({ error: 'bad id' }, 400);
        const id = await hash(b.id); if (b.off) { await R.drop(id); return out({ ok: 1 }); }
        const v = {}; let n = 0; for (const k of Object.keys(b.v || {})) { if (!/^[a-z0-9-]{1,60}$/.test(k) || !PAGES.test(k) || PRIVATE.test(k) || ++n > 480) continue; const x = b.v[k]; v[k] = x === 1 ? 1 : String(x).slice(0, 400); }
        const s = await R.put(id, TEAM.test(b.team) ? b.team : '', JSON.stringify(v)); return out(s === 200 ? { ok: 1 } : { error: s === 404 ? 'no such code' : 'full' }, s);
      }
      const k = (req.headers.get('authorization') || '').replace(/^Bearer /, ''); if (!k || !(await R.owner(await hash(k)))) return out({ error: 'only the presenter' }, 403);
      if (p[2] === 'all' && req.method === 'GET') return out({ books: await R.all() });
      if (p[2] === 'at' && req.method === 'PUT') { let b; try { b = JSON.parse((await req.text()).slice(0, 200)); } catch (e) { return out({ error: 'not json' }, 400); } if (!b || !/^[a-z0-9]{2,6}$/.test(b.p || '')) return out({ error: 'bad page' }, 400); if (b.team && !TEAM.test(b.team)) return out({ error: 'bad team' }, 400); await R.at(b.p, b.team || '', !!b.ask, !!b.w); return out({ ok: 1 }); }
      if (p[2] === undefined && req.method === 'DELETE') { await R.end(); return out({ ok: 1 }); }
      return out({ error: 'not found' }, 404);
    } catch (e) { return out({ error: 'something went wrong' }, 500); }
  }
};
