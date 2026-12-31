// Shared helpers: database, login check, JSON replies.
import { neon } from '@neondatabase/serverless';
import crypto from 'node:crypto';

// Vercel's Neon connection may add a prefix (e.g. STORAGE_DATABASE_URL), so accept any of these names.
function dbUrl() {
  const e = process.env;
  const direct = e.DATABASE_URL || e.POSTGRES_URL || e.NEON_DATABASE_URL;
  if (direct) return direct;
  const keys = Object.keys(e).sort();
  for (const end of ['_DATABASE_URL', '_POSTGRES_URL']) {
    const k = keys.find(k => k.endsWith(end) && e[k]);
    if (k) return e[k];
  }
  return '';
}
const URL_ = dbUrl();
// ST_TEST_SQL is only for local tests (a stand-in database); Vercel never sets it.
export const sql = globalThis.ST_TEST_SQL || (URL_ ? neon(URL_) : null);

let ready = null;
export function setup() {
  if (!sql) throw Object.assign(new Error('No database connected yet'), { code: 503 });
  if (!ready) ready = (async () => {
    await sql`CREATE TABLE IF NOT EXISTS docs (col text NOT NULL, id text NOT NULL, data jsonb NOT NULL, updated bigint NOT NULL, PRIMARY KEY (col, id))`;
    await sql`CREATE TABLE IF NOT EXISTS blobs (id text PRIMARY KEY, type text NOT NULL, data text NOT NULL, created bigint NOT NULL)`;
  })().catch(e => { ready = null; throw e; });
  return ready;
}

const PASS = process.env.APP_PASSWORD || '';
const SECRET = process.env.AUTH_SECRET || crypto.createHash('sha256').update('sample-tracker:' + PASS).digest('hex');
const COOKIE = 'st_session';
const sign = v => crypto.createHmac('sha256', SECRET).update(v).digest('base64url');

export function passwordOk(p) {
  if (!PASS) return false;
  const a = Buffer.from(String(p || '')), b = Buffer.from(PASS);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}
export function sessionCookie() {
  const v = 'v1.' + Date.now();
  return `${COOKIE}=${v}.${sign(v)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${60 * 60 * 24 * 400}`;
}
export const clearCookie = `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`;
export function authed(req) {
  const m = String(req.headers.cookie || '').match(new RegExp(COOKIE + '=([^;]+)'));
  if (!m || !PASS) return false;
  const i = m[1].lastIndexOf('.');
  if (i < 0) return false;
  const v = m[1].slice(0, i), s = m[1].slice(i + 1);
  const good = sign(v);
  return s.length === good.length && crypto.timingSafeEqual(Buffer.from(s), Buffer.from(good));
}
export function send(res, code, obj) {
  res.statusCode = code;
  res.setHeader('Content-Type', 'application/json');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(obj));
}
export async function guard(req, res) {
  if (!authed(req)) { send(res, 401, { error: 'login' }); return false; }
  try { await setup(); } catch (e) { send(res, e.code || 500, { error: e.message }); return false; }
  return true;
}
export async function body(req) {
  if (req.body !== undefined && req.body !== null && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') return JSON.parse(req.body || '{}');
  const chunks = []; for await (const c of req) chunks.push(c);
  const t = Buffer.concat(chunks).toString('utf8');
  return t ? JSON.parse(t) : {};
}
export const okName = s => typeof s === 'string' && /^[A-Za-z0-9_-]{1,80}$/.test(s);
