import { sql, guard, send, body } from './_lib.js';
import crypto from 'node:crypto';
// Save a picture: body {type:'image/jpeg', data:'<base64>'} → {id}
export default async function handler(req, res) {
  if (!(await guard(req, res))) return;
  if (req.method !== 'POST') return send(res, 405, { error: 'POST only' });
  try {
    const b = await body(req);
    const type = String(b.type || 'image/jpeg');
    if (!/^image\/(jpeg|png|webp|gif)$/.test(type) || typeof b.data !== 'string') return send(res, 400, { error: 'bad image' });
    if (b.data.length > 3_000_000) return send(res, 413, { error: 'image too big' });
    const id = /^[0-9a-f]{32}$/.test(b.id || '') ? b.id : crypto.randomBytes(16).toString('hex');
    await sql`INSERT INTO blobs (id, type, data, created) VALUES (${id}, ${type}, ${b.data}, ${Date.now()}) ON CONFLICT (id) DO NOTHING`;
    send(res, 200, { id, url: '/_blob/' + id });
  } catch (e) { console.error('asset error', e && e.message); send(res, 500, { error: 'Could not save picture' }); }
}
