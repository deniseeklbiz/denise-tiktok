import { sql, guard, send, body, okName } from './_lib.js';
// One-time move from the old app. Sent in small parts so each request stays under Vercel's size limit.
//   {part:'docs', products:[...], settings:{...}, backups:[...], issues:[...]}
//   {part:'images', images:{id: 'data:image/jpeg;base64,...'}}
export default async function handler(req, res) {
  if (!(await guard(req, res))) return;
  if (req.method !== 'POST') return send(res, 405, { error: 'POST only' });
  try {
    const b = await body(req);
    const now = Date.now();
    if (b.part === 'docs') {
      let n = 0;
      const put = async (col, id, d) => {
        if (!okName(id) || !d || typeof d !== 'object') return;
        await sql`INSERT INTO docs (col, id, data, updated) VALUES (${col}, ${id}, ${JSON.stringify(d)}::jsonb, ${now})
                  ON CONFLICT (col, id) DO UPDATE SET data = EXCLUDED.data, updated = EXCLUDED.updated`; n++;
      };
      for (const p of b.products || []) await put('products', p.id, p);
      for (const x of b.backups || []) await put('backups', x.id, x);
      for (const x of b.issues || []) await put('issues', x.id, x);
      if (b.settings && typeof b.settings === 'object') await put('settings', 'main', b.settings);
      return send(res, 200, { ok: true, saved: n });
    }
    if (b.part === 'images') {
      let n = 0;
      for (const [id, url] of Object.entries(b.images || {})) {
        const m = /^data:(image\/(?:jpeg|png|webp|gif));base64,(.+)$/.exec(String(url));
        if (!/^[0-9a-f]{32}$/.test(id) || !m) continue;
        await sql`INSERT INTO blobs (id, type, data, created) VALUES (${id}, ${m[1]}, ${m[2]}, ${now}) ON CONFLICT (id) DO NOTHING`; n++;
      }
      return send(res, 200, { ok: true, saved: n });
    }
    send(res, 400, { error: 'unknown part' });
  } catch (e) { console.error('import error', e && e.message); send(res, 500, { error: 'Import failed' }); }
}
