import { sql, authed, setup } from './_lib.js';
// Serve a saved picture at /_blob/<id>. Pictures never change, so phones cache them for a year.
export default async function handler(req, res) {
  const id = String((req.query || {}).id || '');
  if (!/^[0-9a-f]{32}$/.test(id)) { res.statusCode = 404; return res.end(); }
  if (!authed(req)) { res.statusCode = 401; return res.end(); }
  try {
    await setup();
    const r = await sql`SELECT type, data FROM blobs WHERE id = ${id}`;
    if (!r.length) { res.statusCode = 404; return res.end(); }
    res.setHeader('Content-Type', r[0].type);
    res.setHeader('Cache-Control', 'private, max-age=31536000, immutable');
    res.end(Buffer.from(r[0].data, 'base64'));
  } catch (e) { res.statusCode = 500; res.end(); }
}
