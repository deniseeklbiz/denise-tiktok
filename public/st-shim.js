/* Sample tracker — standalone website helper.
   Gives the app the same storage, picture, screenshot-reading and download tools it had inside Claude,
   backed by this site's own server (/api/*). Also handles the password screen and the one-time move. */
(() => {
  window.STANDALONE = true;
  const $ = s => document.querySelector(s);
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const err = (m, x) => Object.assign(new Error(m), x || {});
  async function J(url, opt = {}) {
    const r = await fetch(url, { credentials: 'same-origin', ...opt, headers: { 'Content-Type': 'application/json', ...(opt.headers || {}) } });
    const t = await r.json().catch(() => ({}));
    if (r.status === 401) { showLogin(); throw err('Please log in', { code: 'login' }); }
    if (!r.ok) throw err(t.error || 'HTTP ' + r.status, { status: r.status, code: t.code });
    return t;
  }
  const dataURL = b => new Promise((ok, no) => { const f = new FileReader(); f.onload = () => ok(String(f.result)); f.onerror = no; f.readAsDataURL(b); });
  const toBlob = async x => x instanceof Blob ? x : (x && x.toBlob) ? await new Promise(r => x.toBlob(r, 'image/jpeg', .85)) : await (await fetch(x)).blob();

  /* ---------- storage (same shape as the app's old storage) ---------- */
  const cache = {}, subs = {}, docSubs = {}, loading = {};
  const snap = col => { const docs = Object.entries(cache[col] || {}).map(([id, d]) => ({ id, data: () => d, exists: true })); return { docs, size: docs.length, empty: !docs.length, metadata: { fromCache: false } }; };
  const call = (f, a) => { try { f(a); } catch (e) { console.error(e); } };
  function fire(col) {
    for (const f of subs[col] || []) call(f, snap(col));
    for (const p in docSubs) if (p.startsWith(col + '/')) fireDoc(p);
  }
  function fireDoc(p) {
    const [c, id] = p.split('/'), d = cache[c] && cache[c][id];
    for (const f of docSubs[p] || []) call(f, { id, exists: !!d, data: () => d });
  }
  function loadCol(col) {
    if (!loading[col]) loading[col] = J('/api/db?col=' + col).then(r => { cache[col] = Object.fromEntries(r.map(x => [x.id, x.data])); fire(col); }).finally(() => { loading[col] = null; });
    return loading[col];
  }
  // queue writes that fail (no signal) and send them again later, in order
  const QK = 'st-queue';
  let Q = []; try { Q = JSON.parse(localStorage.getItem(QK) || '[]'); } catch (e) {}
  const saveQ = () => { try { localStorage.setItem(QK, JSON.stringify(Q)); } catch (e) {} };
  let flushing = false;
  async function flush() {
    if (flushing || !Q.length) return; flushing = true;
    try { while (Q.length) { const w = Q[0]; await J('/api/db?doc=' + encodeURIComponent(w.p), w.d === null ? { method: 'DELETE' } : { method: 'PUT', body: JSON.stringify(w.d) }); Q.shift(); saveQ(); } bumpVer(); }
    catch (e) {} finally { flushing = false; }
  }
  function write(p, d) { Q = Q.filter(w => w.p !== p); Q.push({ p, d }); saveQ(); return flush(); }
  setInterval(flush, 15000); addEventListener('online', flush);
  // cheap change check so edits on another device show up
  let ver = null, vt = 0;
  const same = (a, b) => JSON.stringify(a || null) === JSON.stringify(b || null);
  async function poll() {
    if (document.hidden || Q.length) return;
    try {
      const v = await J('/api/db?ver=1');
      if (ver) {
        const ch = new Set(); for (const k of new Set([...Object.keys(v), ...Object.keys(ver)])) if (!same(v[k], ver[k])) ch.add(k);
        if (ch.has('_deleted')) Object.keys(cache).forEach(c => ch.add(c));
        for (const c of ch) if (c in cache) await loadCol(c);
      }
      ver = v;
    } catch (e) {}
  }
  function bumpVer() { clearTimeout(vt); vt = setTimeout(async () => { try { ver = await J('/api/db?ver=1'); } catch (e) {} }, 1200); }
  setInterval(poll, 20000); document.addEventListener('visibilitychange', () => { if (!document.hidden) { flush(); poll(); } });
  const db = {
    collection: col => ({
      onSnapshot(cb, onErr) { (subs[col] = subs[col] || []).push(cb); (cache[col] ? Promise.resolve(call(cb, snap(col))) : loadCol(col)).catch(e => onErr && onErr(e)); if (!ver) bumpVer(); return () => {}; },
      async get() { if (!cache[col]) await loadCol(col); return snap(col); }
    }),
    doc: path => {
      const [c, id] = String(path).split('/');
      return {
        onSnapshot(cb, onErr) { (docSubs[path] = docSubs[path] || []).push(cb); (cache[c] ? Promise.resolve(fireDoc(path)) : loadCol(c)).catch(e => onErr && onErr(e)); return () => {}; },
        async get() { if (!cache[c]) await loadCol(c); const d = cache[c][id]; return { id, exists: !!d, data: () => d }; },
        async set(d) { const copy = JSON.parse(JSON.stringify(d)); (cache[c] = cache[c] || {})[id] = copy; fire(c); await write(path, copy); },
        async delete() { if (cache[c]) delete cache[c][id]; fire(c); await write(path, null); }
      };
    }
  };

  /* ---------- pictures, screenshot reading, downloads ---------- */
  const assets = { async upload(b) { const u = await dataURL(await toBlob(b)); const m = /^data:([^;]+);base64,(.*)$/.exec(u); return J('/api/assets', { method: 'POST', body: JSON.stringify({ type: m[1], data: m[2] }) }); } };
  const sample = {
    async limits() { return { images: true }; },
    async json(prompt, o) {
      const images = [];
      for (const im of (o && o.images) || []) { const u = await dataURL(await toBlob(im)); const m = /^data:([^;]+);base64,(.*)$/.exec(u); images.push({ type: m[1], data: m[2] }); }
      const r = await J('/api/read', { method: 'POST', body: JSON.stringify({ prompt, images, temperature: o && o.temperature }) });
      return r.json;
    }
  };
  const downloads = {
    async save({ filename, data }) {
      const file = new File([data], filename, { type: data.type || 'application/octet-stream' });
      if (navigator.canShare && navigator.canShare({ files: [file] })) {
        try { await navigator.share({ files: [file], title: filename }); return; } catch (e) { if (e && e.name === 'AbortError') throw err('declined', { code: 'declined' }); }
      }
      const url = URL.createObjectURL(file), a = document.createElement('a');
      a.href = url; a.download = filename; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(url); a.remove(); }, 4000);
    }
  };
  window.claude = { use: async n => ({ db, assets, sample, downloads })[n] || Promise.reject(err('not available here')) };

  /* ---------- password screen ---------- */
  function overlay(html) {
    let o = $('#stOverlay'); if (!o) { o = document.createElement('div'); o.id = 'stOverlay'; document.body.appendChild(o); }
    o.innerHTML = `<div class="stbox">${html}</div>`; o.hidden = false; return o;
  }
  function showLogin(me) {
    if ($('#stPass')) return;
    const note = me && !me.password ? '<p class="stnote">Almost there: the password hasn’t been set in Vercel yet (APP_PASSWORD).</p>' : '';
    const o = overlay(`<h1>Sample tracker</h1><p>Enter your password to open your samples.</p>${note}
      <form id="stForm"><input id="stPass" type="password" autocomplete="current-password" placeholder="Password" aria-label="Password" required>
      <button type="submit">Open</button><p id="stErr" class="stnote" role="alert"></p></form>`);
    o.querySelector('#stForm').addEventListener('submit', async e => {
      e.preventDefault(); const p = $('#stPass').value; $('#stErr').textContent = 'Checking…';
      try { await J('/api/login', { method: 'POST', body: JSON.stringify({ password: p }) }); location.reload(); }
      catch (x) { $('#stErr').textContent = x.message === 'Please log in' ? 'Wrong password' : x.message; }
    });
    setTimeout(() => $('#stPass') && $('#stPass').focus(), 50);
  }

  /* ---------- one-time move from the old app ---------- */
  function pick() {
    const i = document.createElement('input'); i.type = 'file'; i.accept = '.json,application/json'; i.hidden = true; document.body.appendChild(i);
    i.addEventListener('change', () => { const f = i.files && i.files[0]; i.remove(); if (f) importFile(f); });
    i.click();
  }
  window.STPICK = pick;
  async function importFile(f) {
    const o = overlay(`<h1>Moving your samples</h1><p id="stProg">Reading the file…</p><div class="stbar"><i id="stFill"></i></div>`);
    const prog = (t, k) => { $('#stProg').textContent = t; if (k != null) $('#stFill').style.width = Math.round(k * 100) + '%'; };
    try {
      const pack = JSON.parse(await f.text());
      if (!pack || pack.app !== 'sample-tracker' || !Array.isArray(pack.products)) throw err('That isn’t the move file from your old app.');
      prog(`Saving ${pack.products.length} samples…`, .05);
      await J('/api/import', { method: 'POST', body: JSON.stringify({ part: 'docs', products: pack.products, settings: pack.settings, backups: pack.backups, issues: pack.issues }) });
      const ent = Object.entries(pack.images || {}); let batch = {}, size = 0, done = 0;
      const send = async () => { if (!Object.keys(batch).length) return; await J('/api/import', { method: 'POST', body: JSON.stringify({ part: 'images', images: batch }) }); done += Object.keys(batch).length; batch = {}; size = 0; prog(`Saving pictures… ${done} of ${ent.length}`, .1 + .9 * done / Math.max(1, ent.length)); };
      for (const [id, u] of ent) { if (size + u.length > 2_500_000) await send(); batch[id] = u; size += u.length; }
      await send();
      o.innerHTML = `<div class="stbox"><h1>All moved ✓</h1><p>${pack.products.length} samples and ${ent.length} pictures are now on your website.</p><button id="stDone">Open my samples</button></div>`;
      $('#stDone').onclick = () => location.reload();
    } catch (e) {
      o.innerHTML = `<div class="stbox"><h1>That didn’t work</h1><p>${String(e.message).replace(/[<>&]/g, '')}</p><button id="stAgain">Try again</button> <button id="stClose" class="stghost">Close</button></div>`;
      $('#stAgain').onclick = pick; $('#stClose').onclick = () => { o.hidden = true; };
    }
  }
  function welcome() {
    const o = overlay(`<h1>Welcome to your website</h1><p>Bring your samples over from your old app. You only do this once.</p>
      <ol><li>Open your old Sample tracker in the Claude app.</li><li>Go to <b>☰ → Settings → Your data</b> and tap <b>Move everything to my new website</b>. Save the file.</li><li>Come back here and tap <b>Choose the file</b>.</li></ol>
      <button id="stPick">Choose the file</button> <button id="stLater" class="stghost">Later</button>`);
    $('#stPick').onclick = pick; $('#stLater').onclick = () => { o.hidden = true; };
  }

  /* ---------- start ---------- */
  async function boot() {
    let me = null;
    try { me = await (await fetch('/api/me', { credentials: 'same-origin' })).json(); try { if (me.authed) localStorage.setItem('st-in', '1'); } catch (e) {} } catch (e) {}
    if (!me) { let was = false; try { was = !!localStorage.getItem('st-in'); } catch (e) {} if (!was) { overlay('<h1>No connection</h1><p>Connect to the internet and open the app again.</p>'); return; } me = { authed: true }; }
    if (!me.authed) { showLogin(me); return; }
    const s = document.createElement('script'); s.textContent = $('#stApp').textContent; document.body.appendChild(s);
    if (me.dbError) setTimeout(() => overlay('<h1>Database not connected</h1><p>The website can’t reach its database yet. In Vercel, connect the Neon database to this project, then redeploy.</p><button id="stClose" class="stghost">Close</button>') && ($('#stClose').onclick = () => { $('#stOverlay').hidden = true; }), 800);
    else if (me.products === 0) setTimeout(welcome, 900);
  }
  boot();
})();
