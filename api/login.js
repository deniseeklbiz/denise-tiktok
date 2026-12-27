import { passwordOk, sessionCookie, clearCookie, send, body } from './_lib.js';
export default async function handler(req, res) {
  if (req.method === 'DELETE') { res.setHeader('Set-Cookie', clearCookie); return send(res, 200, { ok: true }); }
  if (req.method !== 'POST') return send(res, 405, { error: 'POST only' });
  if (!process.env.APP_PASSWORD) return send(res, 503, { error: 'APP_PASSWORD is not set in Vercel yet' });
  const b = await body(req).catch(() => ({}));
  if (!passwordOk(b.password)) { await new Promise(r => setTimeout(r, 700)); return send(res, 401, { error: 'Wrong password' }); }
  res.setHeader('Set-Cookie', sessionCookie());
  send(res, 200, { ok: true });
}
