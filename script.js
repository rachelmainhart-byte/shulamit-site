// האתר של שולמית: הגלריה, ההמלצות, הקליניקות, השובר ופרטי הקשר נטענים מקבצי content/
// ששולמית מעדכנת מעמוד הניהול. הטקסטים הקבועים של כל דף נבנים מ-tools/build_pages.py.
{
  const TREATMENTS = { brows: 'גבות', lips: 'שפתיים', lashline: 'קו ריסים', removal: 'הסרה', makeup: 'איפור כלות וערב', shaping: 'עיצוב ושיקום גבות', lift: 'הרמת גבות וריסים' };
  const PMU = ['brows', 'lips', 'lashline', 'removal'];
  const $ = (id) => document.getElementById(id);

  const el = (tag, attrs = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === 'class') n.className = v;
      else if (k === 'text') n.textContent = v;
      else n.setAttribute(k, v);
    }
    for (const k of kids) if (k) n.append(k);
    return n;
  };

  async function load(name, fallback) {
    if (window.SITE_DATA && window.SITE_DATA[name] !== undefined) return window.SITE_DATA[name];
    try {
      const r = await fetch('content/' + name + '.json', { cache: 'no-cache' });
      if (!r.ok) throw new Error(r.status);
      return await r.json();
    } catch (e) {
      console.warn('לא נטען', name, e);
      return fallback;
    }
  }

  // ---------- וואטסאפ ופרטי קשר ----------
  function waUrl(s, msg) {
    const num = String(s.whatsapp || '').replace(/\D/g, '');
    if (!num) return '';
    const m = msg || s.whatsapp_message;
    return 'https://wa.me/' + num + (m ? '?text=' + encodeURIComponent(m) : '');
  }

  function renderContact(s) {
    document.querySelectorAll('.wa-link').forEach((a) => {
      const u = waUrl(s, a.dataset.waMsg);
      if (u) { a.href = u; a.target = '_blank'; a.rel = 'noopener'; }
    });
    const dl = $('contact-list');
    if (dl) {
      const prev = dl.previousElementSibling;
      const wa = waUrl(s, prev && prev.dataset ? prev.dataset.waMsg : '');
      const rows = [
        ['וואטסאפ וטלפון', s.phone_display, wa],
        ['מייל', s.email, s.email ? 'mailto:' + s.email : ''],
        ['קליניקות', [s.address, s.area].filter(Boolean).join(', '), s.maps_link],
        ['שעות', s.hours, ''],
        ['אינסטגרם', s.instagram ? 'לעמוד באינסטגרם' : '', s.instagram],
        ['פייסבוק', s.facebook ? 'לעמוד בפייסבוק' : '', s.facebook],
      ];
      if (rows.some((r) => r[1])) {
        dl.replaceChildren();
        for (const [label, value, href] of rows) {
          if (!value) continue;
          dl.append(el('dt', { text: label }));
          const dd = el('dd');
          if (href) {
            const a = el('a', { href, text: value });
            if (/^https?:/.test(href)) { a.target = '_blank'; a.rel = 'noopener'; }
            if (label === 'וואטסאפ וטלפון') a.dir = 'ltr';
            dd.append(a);
          } else dd.append(document.createTextNode(value));
          dl.append(dd);
        }
      }
    }
    if (s.show_draft_banner && $('draft-banner')) $('draft-banner').hidden = false;
  }

  // ---------- גלריה ----------
  let gallery = [];
  let current = 'all';
  const isFresh = (g) => g.stage === 'fresh' && PMU.includes(g.treatment);

  function photos(item) {
    const pair = el('div', { class: 'pair' + (item.before ? '' : ' one') });
    const add = (src, label) => {
      const ph = el('div', { class: 'ph' });
      ph.append(el('img', { src, alt: (TREATMENTS[item.treatment] || '') + ' ' + label, loading: 'lazy', decoding: 'async' }));
      if (label) ph.append(el('span', { class: 'lbl', text: label }));
      pair.append(ph);
    };
    if (item.before) add(item.before, 'לפני');
    add(item.after, item.before ? 'אחרי' : '');
    return pair;
  }

  function card(item) {
    const fresh = isFresh(item);
    const btn = el('button', { type: 'button', 'aria-label': 'להגדלה' }, photos(item));
    btn.addEventListener('click', () => openLightbox(item));
    const cap = el('figcaption', {},
      (!PMU.includes(item.treatment) || !item.stage) ? null : el('span', { class: 'badge' + (fresh ? ' fresh' : ''), text: fresh ? 'מיד אחרי הטיפול' : 'אחרי החלמה' }),
      el('span', { text: item.caption || TREATMENTS[item.treatment] || '' }));
    if (fresh) {
      cap.append(el('p', { class: 'warn', text: item.treatment === 'lips'
        ? 'צולם מיד אחרי הטיפול: השפתיים עוד נפוחות, ובהחלמה הפיגמנט מתבהר בכ-40% לתוצאה טבעית ועדינה.'
        : 'צולם מיד אחרי הטיפול, לפני ההחלמה. התוצאה הסופית נראית אחרת.' }));
    }
    return el('figure', { class: 'item' }, btn, cap);
  }

  function renderChips() {
    const box = $('chips');
    if (!box) return;
    const used = Object.keys(TREATMENTS).filter((t) => gallery.some((g) => g.treatment === t));
    box.replaceChildren();
    if (used.length < 2) return;
    for (const key of ['all', ...used]) {
      const b = el('button', { type: 'button', class: 'chip', 'aria-pressed': String(key === current), text: key === 'all' ? 'הכל' : TREATMENTS[key] });
      b.addEventListener('click', () => { current = key; renderChips(); renderGrid(); });
      box.append(b);
    }
  }

  function renderGrid() {
    const grid = $('grid');
    if (!grid) return;
    const fixed = grid.dataset.treatment;
    let list = gallery.filter((g) => (fixed ? g.treatment === fixed : (current === 'all' || g.treatment === current)));
    if (grid.dataset.healed) list = list.filter((g) => !isFresh(g));
    if (grid.dataset.limit) list = list.slice(0, Number(grid.dataset.limit));
    grid.replaceChildren();
    if (!list.length) { grid.append(el('p', { class: 'empty', text: 'בקרוב יעלו לכאן תמונות' })); return; }
    list.forEach((g) => grid.append(card(g)));
    const s = $('gallery-sample');
    if (s) s.hidden = !list.some((g) => String(g.after).includes('images/samples/'));
  }

  function renderHero() {
    const box = $('hero-ba');
    if (!box) return;
    const t = box.dataset.treatment;
    const pool = gallery.filter((g) => !t || g.treatment === t);
    const pick = pool.find((g) => g.featured && g.before) || pool.find((g) => !isFresh(g) && g.before) || pool.find((g) => !isFresh(g)) || pool[0];
    box.replaceChildren();
    if (pick) box.append(card(pick));
    else if (box.dataset.fallback) box.append(el('img', { class: 'hero-fallback', src: box.dataset.fallback, alt: '' }));
    else box.hidden = true;
  }

  // תמונה בכל ריבוע טיפול בדף הבית: התוצאה האחרונה אחרי החלמה של אותו טיפול
  function renderTiles() {
    document.querySelectorAll('[data-tile]').forEach((tile) => {
      const g = gallery.find((x) => x.treatment === tile.dataset.tile && !isFresh(x));
      const img = tile.querySelector('img');
      if (g && img) img.src = g.after;
    });
  }

  function openLightbox(item) {
    const dlg = $('lightbox');
    const body = $('lb-body');
    if (!dlg || !body) return;
    body.replaceChildren(photos(item));
    if (item.caption) body.append(el('p', { text: item.caption }));
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  if ($('lb-close')) $('lb-close').addEventListener('click', () => $('lightbox').close());
  if ($('lightbox')) $('lightbox').addEventListener('click', (e) => { if (e.target.id === 'lightbox') e.target.close(); });

  // ---------- המלצות ----------
  function renderQuotes(list) {
    const box = $('quotes');
    if (!box) return;
    box.replaceChildren();
    const real = (list || []).filter((q) => q && q.text);
    if (!real.length) { box.append(el('p', { class: 'empty', text: 'כאן יופיעו המלצות אמיתיות של לקוחות' })); return; }
    const limit = Number(box.dataset.limit) || real.length;
    real.forEach((q, i) => {
      const who = [q.name, q.treatment ? TREATMENTS[q.treatment] : ''].filter(Boolean).join(' · ');
      const b = el('blockquote', { class: 'quote' }, el('p', { text: q.text }), who ? el('footer', { text: who }) : null);
      if (i >= limit) b.hidden = true;
      box.append(b);
    });
    if (real.length > limit) {
      const more = el('button', { type: 'button', class: 'btn ghost more-btn', text: 'לעוד המלצות' });
      more.addEventListener('click', () => { box.querySelectorAll('.quote[hidden]').forEach((q) => { q.hidden = false; }); more.remove(); });
      box.after(more);
    }
  }

  // ---------- קליניקות ----------
  function renderClinics(list) {
    const box = $('clinic-list');
    if (!box) return;
    box.replaceChildren();
    for (const c of (Array.isArray(list) ? list : []).filter((x) => x && x.city)) {
      const ph = el('div', { class: 'cph' });
      for (const src of [c.photo, c.photo2].filter(Boolean)) ph.append(el('img', { src, alt: 'הקליניקה ב' + c.city, loading: 'lazy', decoding: 'async' }));
      if (c.photo && c.photo2) ph.classList.add('two');
      if (!c.photo && !c.photo2) ph.append(el('span', { text: 'תמונה בקרוב' }));
      const body = el('div', { class: 'cbody' }, el('h3', { text: c.city }));
      const line = (label, v) => { const p = el('p'); p.append(el('strong', { text: label + ': ' })); if (v) p.append(document.createTextNode(v)); else p.append(el('span', { class: 'todo', text: 'יתווסף' })); body.append(p); };
      line('כתובת', c.address);
      line('ימים ושעות', c.days);
      if (c.waze && /^https:\/\//.test(c.waze)) body.append(el('a', { class: 'btn ghost', href: c.waze, target: '_blank', rel: 'noopener', text: 'ניווט בוויז' }));
      box.append(el('article', { class: 'clinic' }, ph, body));
    }
  }

  // ---------- שובר מתנה ----------
  function renderGift(g, settings) {
    if (!g || typeof g !== 'object' || !$('gift-btn')) return;
    if (g.title) $('gift-title').textContent = g.title;
    if (g.subtitle) $('gift-sub').textContent = g.subtitle;
    if (g.text) $('gift-text').textContent = g.text;
    if (g.image) $('gift-img').src = g.image;
    if (g.button_text) $('gift-btn').textContent = g.button_text;
    const wa = waUrl(settings, g.whatsapp_message);
    if (wa) $('gift-btn').href = wa;
  }

  // ---------- תפריט ----------
  const nav = $('nav'), mb = $('menu-btn');
  if (nav && mb) {
    mb.addEventListener('click', () => { nav.hidden = !nav.hidden; mb.setAttribute('aria-expanded', String(!nav.hidden)); });
    nav.addEventListener('click', (e) => { if (e.target.tagName === 'A') { nav.hidden = true; mb.setAttribute('aria-expanded', 'false'); } });
  }
  if ($('year')) $('year').textContent = new Date().getFullYear();

  // ---------- טעינה ----------
  (async () => {
    const [settings, items, quotes, clinics, gift] = await Promise.all([
      load('settings', {}), load('gallery', []), load('testimonials', []), load('clinics', []), load('gift', null)]);
    renderContact(settings || {});
    // תוצאות אחרי החלמה קודם, תמונות "מיד אחרי" בסוף
    gallery = (Array.isArray(items) ? items : []).filter((g) => g && g.after)
      .sort((a, b) => isFresh(a) - isFresh(b));
    const hv = $('hero-video');
    if (hv && window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) { hv.removeAttribute('autoplay'); hv.pause(); }
    renderHero(); renderTiles(); renderChips(); renderGrid(); renderQuotes(quotes); renderClinics(clinics); renderGift(gift, settings || {});
  })();
}
