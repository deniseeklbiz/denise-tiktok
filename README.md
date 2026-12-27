# Sample tracker (website)

Jet's TikTok Shop sample tracker as its own website, so it opens full screen from the iPhone home screen.

- `public/index.html` — the app (built from the Claude artifact by `build.py`), `public/st-shim.js` — storage, pictures, screenshot reading, downloads, password screen and the one-time move.
- `api/*` — Vercel functions: login, documents (`/api/db`), pictures (`/api/assets`, served at `/_blob/<id>`), screenshot reading with Google Gemini (`/api/read`), one-time move (`/api/import`).

## Settings in Vercel (Project → Settings → Environment Variables)
- `APP_PASSWORD` — the password you type to open the app.
- `GEMINI_API_KEY` — free key from Google AI Studio (aistudio.google.com/apikey).
- `DATABASE_URL` — added automatically when you connect a Neon database (Storage tab).
- Optional: `GEMINI_MODEL` to force a model; `AUTH_SECRET` to sign logins separately from the password.

Changing the app: edit the artifact's page, then `python3 build.py ../tracker/index.html` and push.
