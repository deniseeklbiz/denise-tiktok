import { guard, send, body } from './_lib.js';
// Read a screenshot with Google Gemini (free tier) and return the JSON the app asked for.
// body {prompt, images:[{type, data(base64)}], temperature?} — also writes script drafts (with a higher temperature)
const MODELS = [process.env.GEMINI_MODEL, 'gemini-3.6-flash', 'gemini-3.8-flash', 'gemini-flash-latest', 'gemini-3.5-flash-lite', 'gemini-2.5-flash'].filter(Boolean);
export default async function handler(req, res) {
  if (!(await guard(req, res))) return;
  if (req.method !== 'POST') return send(res, 405, { error: 'POST only' });
  const key = process.env.GEMINI_API_KEY;
  if (!key) return send(res, 503, { error: 'Screenshot reading isn’t set up yet (GEMINI_API_KEY missing)' });
  let b; try { b = await body(req); } catch { return send(res, 400, { error: 'bad request' }); }
  const parts = [{ text: String(b.prompt || '') + '\n\nAnswer with JSON only.' }];
  for (const im of (b.images || []).slice(0, 4)) parts.push({ inline_data: { mime_type: im.type || 'image/jpeg', data: im.data } });
  let last = '', limited = false;
  for (const m of [...new Set(MODELS)]) {
    try {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(m)}:generateContent`, {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
        body: JSON.stringify({ contents: [{ role: 'user', parts }], generationConfig: { responseMimeType: 'application/json', temperature: Math.max(0, Math.min(1.5, +b.temperature || 0)) } })
      });
      const j = await r.json();
      if (r.status === 429) limited = true;
      if (!r.ok) { last = `${m}: ${r.status} ${(j.error && j.error.message || '').slice(0, 120)}`; continue; }
      const text = (j.candidates?.[0]?.content?.parts || []).map(p => p.text || '').join('');
      const mm = text.match(/[\[{][\s\S]*[\]}]/);
      return send(res, 200, { model: m, json: mm ? JSON.parse(mm[0]) : null });
    } catch (e) { last = `${m}: ${e.message}`; }
  }
  console.error('gemini failed', last);
  if (limited) return send(res, 429, { error: 'Free screenshot limit reached for now — try again in a minute', code: 'rate_limited' });
  send(res, 502, { error: 'Couldn’t read the screenshot right now' });
}
