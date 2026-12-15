// A small stand-in for Cloudflare D1 on top of Node's built-in SQLite (Node 22+), for the tracker tests only.
const { DatabaseSync } = require('node:sqlite');
exports.fakeD1 = () => { const d = new DatabaseSync(':memory:');
  return { prepare(sql) { let args = []; const st = d.prepare(sql); const api = {
    bind(...a) { args = a; return api; },
    async run() { const r = st.run(...args); return { meta: { changes: Number(r.changes) } }; },
    async first() { return st.get(...args) || null; },
    async all() { return { results: st.all(...args) }; } }; return api; } }; };
