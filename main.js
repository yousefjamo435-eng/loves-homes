/* ============================================================
   LOVING HOMES — Shared JavaScript
   ============================================================ */

'use strict';

/* ── Navbar: scroll effect ────────────────────────────────── */
const navbar = document.querySelector('.navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 40);
  }, { passive: true });
}

/* ── Mobile Menu Toggle ───────────────────────────────────── */
const hamburger    = document.querySelector('.hamburger');
const mobileMenu   = document.querySelector('.mobile-menu');
if (hamburger && mobileMenu) {
  hamburger.addEventListener('click', () => {
    const open = hamburger.classList.toggle('open');
    mobileMenu.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
    hamburger.setAttribute('aria-expanded', open);
  });
  // Close on link click
  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      hamburger.classList.remove('open');
      mobileMenu.classList.remove('open');
      document.body.style.overflow = '';
    });
  });
}

/* ── Active nav link highlight ────────────────────────────── */
(function highlightActiveLink() {
  const page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a, .mobile-menu a').forEach(link => {
    const href = link.getAttribute('href');
    if (href === page || (page === '' && href === 'index.html')) {
      link.classList.add('active');
    }
  });
})();

/* ── Scroll-reveal animation ──────────────────────────────── */
(function initReveal() {
  const els = document.querySelectorAll('[data-reveal]');
  if (!els.length) return;
  const obs = new IntersectionObserver((entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        const delay = entry.target.dataset.delay || i * 80;
        setTimeout(() => entry.target.classList.add('revealed'), +delay);
        obs.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  els.forEach(el => obs.observe(el));
})();

/* ── Smooth counter animation ─────────────────────────────── */
function animateCount(el, target, duration = 1800) {
  const start = performance.now();
  const update = (now) => {
    const progress = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    el.textContent = Math.round(eased * target).toLocaleString() + (el.dataset.suffix || '');
    if (progress < 1) requestAnimationFrame(update);
  };
  requestAnimationFrame(update);
}

(function initCounters() {
  const counters = document.querySelectorAll('[data-count]');
  if (!counters.length) return;
  const obs = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        animateCount(entry.target, +entry.target.dataset.count);
        obs.unobserve(entry.target);
      }
    });
  }, { threshold: 0.5 });
  counters.forEach(c => obs.observe(c));
})();

/* ── Tab component ────────────────────────────────────────── */
function initTabs(containerSelector) {
  const containers = document.querySelectorAll(containerSelector);
  containers.forEach(container => {
    const btns    = container.querySelectorAll('.tab-btn');
    const panels  = container.querySelectorAll('.tab-panel');
    btns.forEach((btn, i) => {
      btn.addEventListener('click', () => {
        btns.forEach(b => b.classList.remove('active'));
        panels.forEach(p => { p.hidden = true; p.style.display = 'none'; });
        btn.classList.add('active');
        panels[i].hidden = false;
        panels[i].style.display = '';
      });
    });
    // Init first tab
    if (btns.length && panels.length) {
      btns[0].classList.add('active');
      panels.forEach((p, i) => { if (i > 0) { p.hidden = true; p.style.display = 'none'; } });
    }
  });
}
initTabs('.tabs-component');

/* ── FAQ Accordion ────────────────────────────────────────── */
(function initAccordion() {
  document.querySelectorAll('.accordion-item').forEach(item => {
    const btn    = item.querySelector('.accordion-btn');
    const body   = item.querySelector('.accordion-body');
    if (!btn || !body) return;
    btn.addEventListener('click', () => {
      const isOpen = item.classList.toggle('open');
      btn.setAttribute('aria-expanded', isOpen);
      body.style.maxHeight = isOpen ? body.scrollHeight + 'px' : '0';
    });
  });
})();

/* ── Gallery lightbox ─────────────────────────────────────── */
(function initGallery() {
  const cells = document.querySelectorAll('.gallery-cell[data-src]');
  if (!cells.length) return;

  // Create overlay
  const overlay = document.createElement('div');
  overlay.id = 'lightbox';
  overlay.style.cssText = `
    display:none;position:fixed;inset:0;z-index:9999;
    background:rgba(0,0,0,0.92);backdrop-filter:blur(8px);
    align-items:center;justify-content:center;cursor:pointer;
  `;
  const img = document.createElement('img');
  img.style.cssText = 'max-width:92vw;max-height:88vh;border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,0.6);';
  overlay.appendChild(img);
  document.body.appendChild(overlay);

  cells.forEach(cell => {
    cell.style.cursor = 'pointer';
    cell.addEventListener('click', () => {
      img.src = cell.dataset.src;
      img.alt = cell.dataset.alt || '';
      overlay.style.display = 'flex';
      document.body.style.overflow = 'hidden';
    });
  });
  overlay.addEventListener('click', () => {
    overlay.style.display = 'none';
    document.body.style.overflow = '';
  });
})();

/* ── Contact form: basic validation & success msg ─────────── */
(function initForms() {
  document.querySelectorAll('form[data-form]').forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let valid = true;
      form.querySelectorAll('[required]').forEach(field => {
        if (!field.value.trim()) {
          field.style.borderColor = '#e05c5c';
          valid = false;
        } else {
          field.style.borderColor = '';
        }
      });
      if (!valid) return;
      const msg = form.querySelector('.form-success');
      if (msg) { msg.style.display = 'block'; }
      form.reset();
      setTimeout(() => { if (msg) msg.style.display = 'none'; }, 5000);
    });
  });
})();

/* ── Smooth parallax on hero ──────────────────────────────── */
(function initParallax() {
  const hero = document.querySelector('.hero-parallax');
  if (!hero || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  window.addEventListener('scroll', () => {
    hero.style.backgroundPositionY = (window.scrollY * 0.35) + 'px';
  }, { passive: true });
})();

/* ── "Back to top" button ─────────────────────────────────── */
(function initBackToTop() {
  const btn = document.querySelector('.back-to-top');
  if (!btn) return;
  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 400);
  }, { passive: true });
  btn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
})();
