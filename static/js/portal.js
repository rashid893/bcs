/**
 * BRAHUI PORTAL — portal.js
 * UI interactions: nav scroll, search toggle, mobile menu,
 * back-to-top, scroll reveal, language switcher, audio.
 */

'use strict';

/* ─── Helpers ─────────────────────────────────────────────────── */
const $  = (sel, ctx = document) => ctx.querySelector(sel);
const $$ = (sel, ctx = document) => [...ctx.querySelectorAll(sel)];

/* ─── 1. Nav Scroll Shadow ────────────────────────────────────── */
(function initNavScroll() {
  const nav = $('#portalNav');
  if (!nav) return;
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 40);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();

/* ─── 2. Global Search Bar ────────────────────────────────────── */
(function initSearch() {
  const toggleBtn = $('#searchToggle');
  const closeBtn  = $('#searchClose');
  const bar       = $('#globalSearchBar');
  const input     = bar?.querySelector('.global-search-input');
  if (!toggleBtn || !bar) return;

  function openSearch() {
    bar.classList.add('open');
    input?.focus();
  }
  function closeSearch() {
    bar.classList.remove('open');
  }

  toggleBtn.addEventListener('click', () => {
    bar.classList.contains('open') ? closeSearch() : openSearch();
  });
  closeBtn?.addEventListener('click', closeSearch);

  // Close on Escape
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') closeSearch();
  });
})();

/* ─── 3. Mobile Hamburger ─────────────────────────────────────── */
(function initMobileMenu() {
  const hamburger = $('#hamburger');
  const menu      = $('#navMenu');
  if (!hamburger || !menu) return;

  hamburger.addEventListener('click', () => {
    const open = menu.classList.toggle('open');
    hamburger.classList.toggle('open', open);
    hamburger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  });

  // Mobile sub-menu toggles
  $$('.has-dropdown .nav-link', menu).forEach(link => {
    link.addEventListener('click', e => {
      if (window.innerWidth < 992) {
        e.preventDefault();
        const parent = link.closest('.has-dropdown');
        parent.classList.toggle('open');
      }
    });
  });

  // Close on outside click
  document.addEventListener('click', e => {
    if (!menu.contains(e.target) && !hamburger.contains(e.target)) {
      menu.classList.remove('open');
      hamburger.classList.remove('open');
      hamburger.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }
  });
})();

/* ─── 4. Back to Top ──────────────────────────────────────────── */
(function initBackToTop() {
  const btn = $('#backToTop');
  if (!btn) return;

  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 400);
  }, { passive: true });

  btn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
})();

/* ─── 5. Scroll Reveal ────────────────────────────────────────── */
(function initScrollReveal() {
  const els = $$('.reveal');
  if (!els.length || !('IntersectionObserver' in window)) {
    els.forEach(el => el.classList.add('visible'));
    return;
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

  els.forEach(el => observer.observe(el));
})();

/* ─── 6. Staggered Card Animations ───────────────────────────── */
(function initStagger() {
  $$('.features-grid .feature-card, .word-cards-grid .word-card, .food-cards-grid .food-card, .blog-cards-grid .blog-card')
    .forEach((card, i) => {
      card.classList.add('reveal');
      card.style.transitionDelay = `${i * 0.06}s`;
    });
})();

/* ─── 7. Language Switcher ────────────────────────────────────── */
(function initLangSwitcher() {
  const btn      = $('#langBtn');
  const dropdown = $('#langDropdown');
  if (!btn || !dropdown) return;

  btn.addEventListener('click', e => {
    e.stopPropagation();
    dropdown.classList.toggle('open');
  });
  document.addEventListener('click', () => dropdown.classList.remove('open'));
})();

/* ─── 8. User Dropdown ────────────────────────────────────────── */
(function initUserMenu() {
  const btn  = $('#userMenuBtn');
  const menu = $('#userDropdown');
  if (!btn || !menu) return;

  btn.addEventListener('click', e => {
    e.stopPropagation();
    menu.classList.toggle('open');
  });
  document.addEventListener('click', () => menu.classList.remove('open'));
})();

/* ─── 9. Dictionary AJAX Search Suggestions ──────────────────── */
(function initDictSuggest() {
  const input = $('#dictSearchInput');
  const box   = $('#dictSuggestBox');
  if (!input || !box) return;

  let timer;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    const q = input.value.trim();
    if (q.length < 2) { box.innerHTML = ''; box.hidden = true; return; }

    timer = setTimeout(async () => {
      try {
        const res  = await fetch(`/dictionary/suggest/?q=${encodeURIComponent(q)}`);
        const data = await res.json();
        if (!data.results?.length) { box.hidden = true; return; }

        box.innerHTML = data.results.map(w =>
          `<a href="${w.url}" class="suggest-item">
            <span class="suggest-word">${w.word}</span>
            <span class="suggest-meaning">${w.meaning_english}</span>
           </a>`
        ).join('');
        box.hidden = false;
      } catch (err) {
        box.hidden = true;
      }
    }, 280);
  });

  document.addEventListener('click', e => {
    if (!input.contains(e.target)) box.hidden = true;
  });
})();

/* ─── 10. Newsletter Toast Feedback ──────────────────────────── */
(function initNewsletter() {
  $$('form[action*="newsletter"]').forEach(form => {
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const btn   = form.querySelector('button[type="submit"]');
      const email = form.querySelector('input[name="email"]');
      if (!btn || !email) return;

      const orig = btn.innerHTML;
      btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin me-2"></i>Subscribing…';
      btn.disabled  = true;

      try {
        const fd  = new FormData(form);
        const res = await fetch(form.action, { method: 'POST', body: fd });
        const data = await res.json();

        btn.innerHTML = data.success
          ? '<i class="fa-solid fa-check me-2"></i>Subscribed!'
          : '<i class="fa-solid fa-xmark me-2"></i>Try again';

        if (data.success) {
          email.value = '';
          setTimeout(() => { btn.innerHTML = orig; btn.disabled = false; }, 3000);
        } else {
          setTimeout(() => { btn.innerHTML = orig; btn.disabled = false; }, 2000);
        }
      } catch {
        btn.innerHTML = orig;
        btn.disabled  = false;
      }
    });
  });
})();

/* ─── 11. Audio Pronunciation ─────────────────────────────────── */
(function initAudio() {
  $$('[data-audio]').forEach(btn => {
    btn.addEventListener('click', () => {
      const src = btn.dataset.audio;
      if (!src) return;
      const audio = new Audio(src);
      audio.play().catch(() => {});
      btn.classList.add('playing');
      audio.addEventListener('ended', () => btn.classList.remove('playing'));
    });
  });
})();

/* ─── 12. Gallery Lightbox ─────────────────────────────────────── */
(function initLightbox() {
  const items = $$('.gallery-item[data-src]');
  if (!items.length) return;

  // Create overlay
  const overlay = document.createElement('div');
  overlay.id = 'lightboxOverlay';
  overlay.innerHTML = `
    <div class="lightbox-inner">
      <button class="lb-close"><i class="fa-solid fa-xmark"></i></button>
      <button class="lb-prev"><i class="fa-solid fa-chevron-left"></i></button>
      <button class="lb-next"><i class="fa-solid fa-chevron-right"></i></button>
      <div class="lb-img-wrap"><img id="lbImg" src="" alt=""></div>
      <p class="lb-caption" id="lbCaption"></p>
    </div>`;
  Object.assign(overlay.style, {
    position: 'fixed', inset: 0, zIndex: 9999,
    background: 'rgba(0,0,0,.92)',
    display: 'none', alignItems: 'center', justifyContent: 'center'
  });
  document.body.appendChild(overlay);

  let currentIdx = 0;

  function show(idx) {
    const item  = items[idx];
    const img   = $('#lbImg');
    const cap   = $('#lbCaption');
    img.src     = item.dataset.src;
    cap.textContent = item.dataset.caption || '';
    overlay.style.display = 'flex';
    currentIdx = idx;
  }

  items.forEach((item, i) => item.addEventListener('click', () => show(i)));
  $('#lbImg')?.closest('.lb-img-wrap')?.addEventListener('click', e => e.stopPropagation());

  overlay.addEventListener('click', () => { overlay.style.display = 'none'; });
  overlay.querySelector('.lb-close')?.addEventListener('click', e => { e.stopPropagation(); overlay.style.display = 'none'; });
  overlay.querySelector('.lb-prev') ?.addEventListener('click', e => { e.stopPropagation(); show((currentIdx - 1 + items.length) % items.length); });
  overlay.querySelector('.lb-next') ?.addEventListener('click', e => { e.stopPropagation(); show((currentIdx + 1) % items.length); });

  document.addEventListener('keydown', e => {
    if (overlay.style.display === 'none') return;
    if (e.key === 'Escape')     overlay.style.display = 'none';
    if (e.key === 'ArrowLeft')  show((currentIdx - 1 + items.length) % items.length);
    if (e.key === 'ArrowRight') show((currentIdx + 1) % items.length);
  });
})();

/* ─── 13. Auto-dismiss alerts ──────────────────────────────────── */
(function initAlerts() {
  $$('.portal-alert').forEach(alert => {
    setTimeout(() => {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      bsAlert?.close();
    }, 6000);
  });
})();

/* ─── 14. Active nav link ──────────────────────────────────────── */
(function highlightNav() {
  const path = window.location.pathname;
  $$('.nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href && href !== '/' && path.startsWith(href)) {
      link.classList.add('active');
    }
  });
})();
