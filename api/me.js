import { authed, send, sql, setup } from './_lib.js';
// Who am I + is everything connected. Cheap: one tiny query only when logged in.
export default async function handler(req, res) {
  const out = { authed: authed(req), db: !!sql, password: !!process.env.APP_PASSWORD, ai: !!process.env.GEMINI_API_KEY };
  if (out.authed && sql) {
    try { await setup(); const r = await sql`SELECT count(*)::int AS n FROM docs WHERE col = 'products'`; out.products = r[0].n; }
    catch (e) { out.dbError = 'Database not reachable'; }
  }
  send(res, 200, out);
}
