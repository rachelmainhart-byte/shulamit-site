// האתר של שולמית: הגלריה, ההמלצות ופרטי הקשר נטענים מקבצי content/
// ששולמית מעדכנת מעמוד הניהול. שאר הטקסטים כתובים ב-index.html.
{
  const TREATMENTS = { brows: 'גבות', lips: 'שפתיים', lashline: 'קו ריסים', removal: 'הסרה', makeup: 'איפור כלות וערב' };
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
    if (window.SITE_DATA && window.SITE_DATA[name]) return window.SITE_DATA[name];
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
  function waUrl(s) {
    const num = String(s.whatsapp || '').replace(/\D/g, '');
    if (!num) return '';
    const msg = s.whatsapp_message ? '?text=' + encodeURIComponent(s.whatsapp_message) : '';
    return 'https://wa.me/' + num + msg;
  }

  function renderContact(s) {
    const wa = waUrl(s);
    document.querySelectorAll('.wa-link').forEach((a) => {
      if (wa) { a.href = wa; a.target = '_blank'; a.rel = 'noopener'; }
    });

    const rows = [
      ['וואטסאפ', s.phone_display, wa],
      ['טלפון', s.phone_display, s.whatsapp ? 'tel:+' + String(s.whatsapp).replace(/\D/g, '') : ''],
      ['מייל', s.email, s.email ? 'mailto:' + s.email : ''],
      ['מיקום', [s.address, s.area].filter(Boolean).join(', '), s.maps_link],
      ['שעות', s.hours, ''],
      ['אינסטגרם', s.instagram ? 'לעמוד באינסטגרם' : '', s.instagram],
      ['פייסבוק', s.facebook ? 'לעמוד בפייסבוק' : '', s.facebook],
    ];
    const dl = $('contact-list');
    dl.replaceChildren();
    for (const [label, value, href] of rows) {
      if (!value && (label === 'פייסבוק')) continue;
      dl.append(el('dt', { text: label }));
      const dd = el('dd');
      if (!value) dd.append(el('span', { class: 'todo', text: 'יתווסף' }));
      else if (href) {
        const a = el('a', { href, text: value });
        if (/^https?:/.test(href)) { a.target = '_blank'; a.rel = 'noopener'; }
        if (label !== 'מייל' && label !== 'מיקום') a.dir = 'ltr';
        dd.append(a);
      } else dd.append(document.createTextNode(value));
      dl.append(dd);
    }
    if (s.show_draft_banner) $('draft-banner').hidden = false;
  }

  // ---------- גלריה ----------
  let gallery = [];
  let current = 'all';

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
    const makeup = item.treatment === 'makeup';
    const fresh = !makeup && item.stage === 'fresh';
    const btn = el('button', { type: 'button', 'aria-label': 'להגדלה' }, photos(item));
    btn.addEventListener('click', () => openLightbox(item));
    const cap = el('figcaption', {},
      makeup ? null : el('span', { class: 'badge' + (fresh ? ' fresh' : ''), text: fresh ? 'מיד אחרי הטיפול' : 'אחרי החלמה' }),
      el('span', { text: item.caption || TREATMENTS[item.treatment] || '' }));
    if (fresh) {
      cap.append(el('p', { class: 'warn', text: item.treatment === 'lips'
        ? 'צולם מיד אחרי הטיפול: השפתיים עוד נפוחות, ובהחלמה הפיגמנט מתבהר בכ-40% לתוצאה טבעית ועדינה.'
        : 'צולם מיד אחרי הטיפול, לפני ההחלמה. התוצאה הסופית נראית אחרת.' }));
    }
    return el('figure', { class: 'item' }, btn, cap);
  }

  function renderChips() {
    const used = Object.keys(TREATMENTS).filter((t) => gallery.some((g) => g.treatment === t));
    const box = $('chips');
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
    grid.replaceChildren();
    const list = gallery.filter((g) => current === 'all' || g.treatment === current);
    if (!list.length) { grid.append(el('p', { class: 'empty', text: 'בקרוב יעלו לכאן תמונות' })); return; }
    list.forEach((g) => grid.append(card(g)));
  }

  function renderHero() {
    const pick = gallery.find((g) => g.featured && g.before) || gallery.find((g) => g.stage !== 'fresh' && g.before && g.treatment !== 'makeup') || gallery[0];
    const box = $('hero-ba');
    box.replaceChildren();
    if (pick) box.append(card(pick));
  }

  function openLightbox(item) {
    const dlg = $('lightbox');
    const body = $('lb-body');
    body.replaceChildren(photos(item));
    if (item.caption) body.append(el('p', { text: item.caption }));
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  $('lb-close').addEventListener('click', () => $('lightbox').close());
  $('lightbox').addEventListener('click', (e) => { if (e.target.id === 'lightbox') e.target.close(); });

  // כפתור "לתמונות של הסרות" מסנן את הגלריה
  document.querySelectorAll('[data-filter]').forEach((a) => a.addEventListener('click', () => {
    if (gallery.some((g) => g.treatment === a.dataset.filter)) { current = a.dataset.filter; renderChips(); renderGrid(); }
  }));

  // ---------- המלצות ----------
  function renderQuotes(list) {
    const box = $('quotes');
    box.replaceChildren();
    const real = (list || []).filter((q) => q && q.text);
    if (!real.length) { box.append(el('p', { class: 'empty', text: 'כאן יופיעו המלצות אמיתיות של לקוחות' })); return; }
    for (const q of real) {
      const who = [q.name || 'לקוחה', q.treatment ? TREATMENTS[q.treatment] : ''].filter(Boolean).join(' · ');
      box.append(el('blockquote', { class: 'quote' }, el('p', { text: q.text }), who ? el('footer', { text: who }) : null));
    }
  }

  // ---------- קליניקות ----------
  function renderClinics(list) {
    const box = $('clinic-list');
    box.replaceChildren();
    for (const c of (Array.isArray(list) ? list : []).filter((x) => x && x.city)) {
      const ph = el('div', { class: 'cph' });
      if (c.photo) ph.append(el('img', { src: c.photo, alt: 'הקליניקה ב' + c.city, loading: 'lazy', decoding: 'async' }));
      else ph.append(el('span', { text: 'תמונה בקרוב' }));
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
    if (!g || typeof g !== 'object') return;
    if (g.title) $('gift-title').textContent = g.title;
    if (g.subtitle) $('gift-sub').textContent = g.subtitle;
    if (g.text) $('gift-text').textContent = g.text;
    if (g.image) $('gift-img').src = g.image;
    if (g.button_text) $('gift-btn').textContent = g.button_text;
    const wa = waUrl(Object.assign({}, settings, { whatsapp_message: g.whatsapp_message || settings.whatsapp_message }));
    if (wa) $('gift-btn').href = wa;
  }

  // ---------- תפריט ----------
  const nav = $('nav'), mb = $('menu-btn');
  mb.addEventListener('click', () => { nav.hidden = !nav.hidden; mb.setAttribute('aria-expanded', String(!nav.hidden)); });
  nav.addEventListener('click', (e) => { if (e.target.tagName === 'A' && getComputedStyle(mb).display !== 'none') { nav.hidden = true; mb.setAttribute('aria-expanded', 'false'); } });
  $('year').textContent = new Date().getFullYear();

  // ---------- טעינה ----------
  (async () => {
    const [settings, items, quotes, clinics, gift] = await Promise.all([load('settings', {}), load('gallery', []), load('testimonials', []), load('clinics', []), load('gift', null)]);
    renderContact(settings || {});
    // תוצאות אחרי החלמה קודם, תמונות "מיד אחרי" בסוף
    gallery = (Array.isArray(items) ? items : []).filter((g) => g && g.after)
      .sort((a, b) => (a.stage === 'fresh' && a.treatment !== 'makeup') - (b.stage === 'fresh' && b.treatment !== 'makeup'));
    $('gallery-sample').hidden = !gallery.some((g) => String(g.after).includes('images/samples/'));
    renderHero(); renderChips(); renderGrid(); renderQuotes(quotes); renderClinics(clinics); renderGift(gift, settings || {});
  })();
}
