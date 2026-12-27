import { sql, guard, send, body, okName } from './_lib.js';
// Tiny document store shaped like the app's old storage:
//   GET  ?ver=1                → {col: {n, at}} (cheap change check)
//   GET  ?col=products         → [{id, data}]
//   GET  ?doc=settings/main    → {exists, data}
//   PUT  ?doc=products/abc     body = the document
//   DELETE ?doc=products/abc
const COLS = new Set(['products', 'settings', 'backups', 'issues']);
function split(path) {
  const [col, id, extra] = String(path || '').split('/');
  if (extra !== undefined || !COLS.has(col) || !okName(id)) return null;
  return [col, id];
}
export default async function handler(req, res) {
  if (!(await guard(req, res))) return;
  const q = req.query || {};
  try {
    if (req.method === 'GET' && q.ver) {
      const r = await sql`SELECT col, count(*)::int AS n, coalesce(max(updated),0)::bigint AS at FROM docs GROUP BY col`;
      const o = {}; for (const x of r) o[x.col] = { n: x.n, at: Number(x.at) };
      return send(res, 200, o);
    }
    if (req.method === 'GET' && q.col) {
      if (!COLS.has(q.col)) return send(res, 400, { error: 'bad collection' });
      const r = await sql`SELECT id, data FROM docs WHERE col = ${q.col}`;
      return send(res, 200, r);
    }
    const p = split(q.doc);
    if (!p) return send(res, 400, { error: 'bad path' });
    if (req.method === 'GET') {
      const r = await sql`SELECT data FROM docs WHERE col = ${p[0]} AND id = ${p[1]}`;
      return send(res, 200, r.length ? { exists: true, data: r[0].data } : { exists: false });
    }
    if (req.method === 'PUT') {
      const d = await body(req);
      if (!d || typeof d !== 'object' || Array.isArray(d)) return send(res, 400, { error: 'bad document' });
      const s = JSON.stringify(d);
      if (s.length > 900000) return send(res, 413, { error: 'document too big' });
      await sql`INSERT INTO docs (col, id, data, updated) VALUES (${p[0]}, ${p[1]}, ${s}::jsonb, ${Date.now()})
                ON CONFLICT (col, id) DO UPDATE SET data = EXCLUDED.data, updated = EXCLUDED.updated`;
      return send(res, 200, { ok: true });
    }
    if (req.method === 'DELETE') {
      await sql`DELETE FROM docs WHERE col = ${p[0]} AND id = ${p[1]}`;
      // a delete must still bump the change check: keep a marker row
      await sql`INSERT INTO docs (col, id, data, updated) VALUES ('_deleted', ${p[0]}, '{}'::jsonb, ${Date.now()})
                ON CONFLICT (col, id) DO UPDATE SET updated = EXCLUDED.updated`;
      return send(res, 200, { ok: true });
    }
    send(res, 405, { error: 'method' });
  } catch (e) { console.error('db error', e && e.message); send(res, 500, { error: 'Database error' }); }
}
