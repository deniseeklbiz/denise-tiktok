/* Side menu for the website layout on big screens. It drives the app through its own page menu, so the app
   itself doesn't change; on a phone the side menu is hidden by CSS and none of this is seen. */
(function () {
  const I = {
    home: '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    box: '<path d="M3 7l9-4 9 4v10l-9 4-9-4z M3 7l9 4 9-4 M12 11v10"/>',
    inbox: '<path d="M3 13l3-8h12l3 8v6H3z M3 13h5l1 3h6l1-3h5"/>',
    star: '<path d="M12 3l2.6 6 6.4.5-4.9 4.2 1.5 6.3L12 16.8 6.4 20l1.5-6.3L3 9.5 9.4 9z"/>',
    vid: '<path d="M4 6h11v12H4z M15 10l5-3v10l-5-3"/>',
    trash: '<path d="M5 7h14 M9 7V4h6v3 M7 7l1 13h8l1-13"/>',
    gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    pen: '<path d="M4 20l4-1 11-11-3-3L5 16z"/>',
    wand: '<path d="M4 20L15 9 M13 4v3 M17.5 5.5l-2 2 M20 10h-3 M11 6.5l-2-2"/>',
    chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    spark: '<path d="M12 2Q13 11 22 12Q13 13 12 22Q11 13 2 12Q11 11 12 2Z" fill="currentColor" stroke="none"/>'
  };
  const svg = k => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]}</svg>`;
  // [page, label, icon]; 'samples' is the samples part of the home page
  const MAIN = [['home', 'Dashboard', 'home'], ['samples', 'Samples', 'box'], ['req', 'Sample requests', 'inbox'],
                ['pri', 'High priority', 'star'], ['vid', 'My videos', 'vid'], ['trash', 'Trash', 'trash']];
  const VIEWS = { home: 'home', reqView: 'req', vidView: 'vid', priView: 'pri', trashView: 'trash', setView: 'set', scrView: 'scr', aiView: 'ai', nextView: 'home', errView: 'home' };

  function go(p) {
    const menu = document.getElementById('menu'); if (!menu) return;
    const target = p === 'samples' ? 'home' : p;
    const b = document.createElement('button'); b.hidden = true; b.dataset.nav = target;
    menu.appendChild(b); b.click(); b.remove();             // the app's own menu handler switches the page
    if (p === 'samples') setTimeout(() => { const t = document.getElementById('tabsAt') || document.getElementById('tabs'); if (t) window.scrollTo({ top: t.getBoundingClientRect().top + scrollY - 20, behavior: 'smooth' }); }, 30);
    else if (p === 'home') window.scrollTo({ top: 0, behavior: 'instant' });
    mark(p);
  }
  let side;
  function current() {
    for (const [id, p] of Object.entries(VIEWS)) { const e = document.getElementById(id); if (e && !e.hidden) return p; }
    return 'home';
  }
  function mark(p) {
    if (!side) return; p = p || current();
    if (p === 'home' && side.dataset.last === 'samples' && current() === 'home') p = 'samples';
    side.dataset.last = p;
    side.querySelectorAll('button[data-p]').forEach(b => b.classList.toggle('on', b.dataset.p === p));
  }
  function build() {
    if (document.getElementById('stSide') || !document.getElementById('home')) return false;
    side = document.createElement('nav'); side.id = 'stSide'; side.setAttribute('aria-label', 'Pages');
    side.innerHTML = `<div class="logo">${svg('spark')}Sample tracker</div>`
      + MAIN.map(([p, t, k]) => `<button data-p="${p}">${svg(k)}${t}</button>`).join('')
      + `<div class="h">TOOLS</div><button data-p="scr">${svg('pen')}Scripts</button><button data-p="ai">${svg('wand')}AI scripts</button>`
      + `<button disabled>${svg('chart')}Stats<span class="soon">SOON</span></button>`
      + `<div class="grow"></div><button data-p="set">${svg('gear')}Settings</button>`;
    side.addEventListener('click', e => { const b = e.target.closest('button[data-p]'); if (b) { side.dataset.last = ''; go(b.dataset.p); } });
    document.body.prepend(side);
    // keep the highlight right when the app changes page by itself (Back buttons, links inside pages)
    const mo = new MutationObserver(() => mark());
    Object.keys(VIEWS).forEach(id => { const e = document.getElementById(id); if (e) mo.observe(e, { attributes: true, attributeFilter: ['hidden'] }); });
    mark('home');
    return true;
  }
  if (!build()) { const mo = new MutationObserver(() => { if (build()) mo.disconnect(); }); mo.observe(document.documentElement, { childList: true, subtree: true }); }
})();
