/**
 * Jibin George Sebastian — Official Personal Brand Site Interactions
 * Vanilla ES6+, accessible, zero autoplay, progressive enhancement.
 */
(function () {
  'use strict';

  /* 1. Sticky Header Elevation */
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => {
      header.classList.toggle('scrolled', window.scrollY > 24);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* 2. Accessible Mobile Navigation Drawer */
  const toggle = document.querySelector('.mobile-toggle');
  const drawer = document.querySelector('.mobile-drawer');
  if (toggle && drawer) {
    const closeDrawer = () => {
      drawer.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    };

    toggle.addEventListener('click', () => {
      const open = drawer.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });

    drawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', closeDrawer);
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && drawer.classList.contains('open')) {
        closeDrawer();
        toggle.focus();
      }
    });
  }

  /* 3. Minimalist Scroll Reveal */
  const reveals = document.querySelectorAll('.reveal');
  if (reveals.length && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
    );
    reveals.forEach((el) => observer.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('visible'));
  }

  /* 4. Click-to-Load YouTube Embed (Never Autoplays) */
  document.querySelectorAll('.video-facade[data-youtube-id]').forEach((facade) => {
    const loadVideo = () => {
      if (facade.dataset.loaded === 'true') return;
      const vid = facade.dataset.youtubeId;
      const title = facade.dataset.videoTitle || 'YouTube Video';
      const iframe = document.createElement('iframe');
      iframe.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(vid)}?autoplay=0&rel=0`;
      iframe.title = title;
      iframe.allow = 'accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      iframe.allowFullscreen = true;
      facade.innerHTML = '';
      facade.appendChild(iframe);
      facade.dataset.loaded = 'true';
    };

    facade.addEventListener('click', loadVideo);
    facade.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        loadVideo();
      }
    });
  });

  /* 5. Portfolio & Journal Category Filtering */
  document.querySelectorAll('[data-filter-group]').forEach((bar) => {
    const targetId = bar.getAttribute('data-filter-group');
    const container = document.getElementById(targetId);
    if (!container) return;

    const buttons = bar.querySelectorAll('.filter-btn');
    const items = container.querySelectorAll('[data-category]');

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const filter = btn.getAttribute('data-filter');
        buttons.forEach((b) => {
          b.classList.toggle('active', b === btn);
          b.setAttribute('aria-pressed', String(b === btn));
        });

        items.forEach((item) => {
          const cats = (item.getAttribute('data-category') || '').split(/\s+/);
          const show = filter === 'all' || cats.includes(filter);
          item.style.display = show ? '' : 'none';
        });
      });
    });
  });

  /* 6. Journal Article Modal Reader */
  const modal = document.getElementById('article-modal');
  if (modal) {
    const titleEl = modal.querySelector('[data-modal-title]');
    const metaEl = modal.querySelector('[data-modal-meta]');
    const bodyEl = modal.querySelector('[data-modal-body]');
    const closeBtn = modal.querySelector('.modal-close');

    const closeModal = () => {
      modal.classList.remove('open');
      document.body.style.overflow = '';
    };

    document.querySelectorAll('[data-open-article]').forEach((trigger) => {
      trigger.addEventListener('click', (e) => {
        e.preventDefault();
        const card = trigger.closest('[data-article-title]');
        if (!card) return;
        titleEl.textContent = card.getAttribute('data-article-title') || '';
        metaEl.textContent = card.getAttribute('data-article-meta') || '';
        const tplId = card.getAttribute('data-article-template');
        const tpl = tplId ? document.getElementById(tplId) : null;
        bodyEl.innerHTML = tpl ? tpl.innerHTML : '<p>Editorial article content.</p>';
        modal.classList.add('open');
        document.body.style.overflow = 'hidden';
        closeBtn.focus();
      });
    });

    if (closeBtn) closeBtn.addEventListener('click', closeModal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modal.classList.contains('open')) closeModal();
    });
  }

  /* 7. Secure Enquiry Form Validation & Spam Guard */
  const form = document.getElementById('jgs-contact-form');
  if (form) {
    const feedback = document.getElementById('form-feedback');
    const loadedAt = Date.now();

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      feedback.className = 'form-feedback';
      feedback.textContent = '';

      const honeypot = form.querySelector('input[name="website_url"]');
      if (honeypot && honeypot.value.trim() !== '') {
        // Silent reject for bots
        feedback.classList.add('success');
        feedback.textContent = 'Thank you. Your enquiry has been recorded.';
        form.reset();
        return;
      }

      // Basic time-trap (blocks instant automated submissions < 1.5s)
      if (Date.now() - loadedAt < 1500) {
        feedback.classList.add('error');
        feedback.textContent = 'Please review your message carefully before submitting.';
        return;
      }

      const name = (form.querySelector('#enquiry-name')?.value || '').trim();
      const email = (form.querySelector('#enquiry-email')?.value || '').trim();
      const category = (form.querySelector('#enquiry-category')?.value || '').trim();
      const message = (form.querySelector('#enquiry-message')?.value || '').trim();
      const consent = form.querySelector('#enquiry-consent')?.checked;

      const emailValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

      if (name.length < 2) {
        feedback.classList.add('error');
        feedback.textContent = 'Please enter your full name.';
        return;
      }
      if (!emailValid) {
        feedback.classList.add('error');
        feedback.textContent = 'Please provide a valid email address.';
        return;
      }
      if (!category) {
        feedback.classList.add('error');
        feedback.textContent = 'Please select an enquiry category.';
        return;
      }
      if (message.length < 15) {
        feedback.classList.add('error');
        feedback.textContent = 'Please provide a brief overview of your enquiry (at least 15 characters).';
        return;
      }
      if (!consent) {
        feedback.classList.add('error');
        feedback.textContent = 'Please confirm enquiry submission consent before sending.';
        return;
      }

      feedback.classList.add('success');
      feedback.innerHTML =
        '<strong>Enquiry Validated &amp; Prepared.</strong> In the live WordPress deployment, this submits directly to WP Admin Enquiries and <code>info@ebrands.in</code>. For immediate direct correspondence regarding eBrands Global Services, please write to <a href="mailto:info@ebrands.in" class="text-gold">info@ebrands.in</a>.';
      form.reset();
    });
  }
})();
