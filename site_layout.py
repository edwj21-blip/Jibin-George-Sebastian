"""Static multi-page generator for Jibin George Sebastian Official Website."""
import os
import html

ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(ROOT, "web")

NAV_ITEMS = [
    ("Home", "index.html"),
    ("About", "about.html"),
    ("Business", "business.html"),
    ("Music & Film", "music-film.html"),
    ("Projects", "projects.html"),
    ("Media", "media.html"),
    ("Awards", "awards.html"),
    ("Journal", "journal.html"),
    ("Contact", "contact.html"),
]

SOCIAL_LINKS = {
    "youtube": "https://www.youtube.com/watch?v=VRqV1li4i3U",
    "linkedin": "https://in.linkedin.com/in/jibingeorgesebastian",
    "instagram": "https://www.instagram.com/jibingeorgesebastian",
    "imdb": "https://www.imdb.com/name/nm7735708/",
    "apple": "https://music.apple.com/us/artist/jibin-george-sebastian/1464146686",
    "ted": "https://www.ted.com/talks/jibin_george_sebastian_from_kochi_to_hollywood",
}

SVG_ICONS = {
    "youtube": '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31.4 31.4 0 0 0 0 12a31.4 31.4 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31.4 31.4 0 0 0 24 12a31.4 31.4 0 0 0-.5-5.8ZM9.6 15.6V8.4l6.3 3.6-6.3 3.6Z"/></svg>',
    "linkedin": '<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5ZM3 9h4v12H3V9Zm7 0h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4.1 0 4.8 2.7 4.8 6.1V21h-4v-5.4c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21h-4V9Z"/></svg>',
    "instagram": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
    "briefcase": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M2 12h20"/></svg>',
    "music": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>',
    "film": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M7 4v16M17 4v16M2 9h5M17 9h5M2 15h5M17 15h5"/></svg>',
    "users": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "play_box": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="3"/><polygon points="10,9 16,12 10,15" fill="currentColor" stroke="none"/></svg>',
    "laurel_left": '<svg width="28" height="44" viewBox="0 0 28 44" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M22 40C10 34 6 20 12 6"/><path d="M12 12c-4 1-6 4-5 7M10 20c-4 1-6 4-4 7M11 28c-4 1-5 4-3 7M15 35c-3 1-4 4-2 6"/></svg>',
    "laurel_right": '<svg width="28" height="44" viewBox="0 0 28 44" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M6 40C18 34 22 20 16 6"/><path d="M16 12c4 1 6 4 5 7M18 20c4 1 6 4 4 7M17 28c4 1 5 4 3 7M13 35c3 1 4 4 2 6"/></svg>',
}


def portrait_placeholder(variant: str) -> str:
    if variant == "hero":
        return """
        <div class="portrait-editorial hero-blend">
          <img src="assets/images/hero-portrait-rgba.webp" alt="Jibin George Sebastian wearing a black suit and pink shirt" width="470" height="618" loading="eager" />
        </div>
        """
    return """
    <div class="portrait-editorial about-blend">
      <img src="assets/images/about-portrait-bw-rgba.webp" alt="Black-and-white editorial portrait of Jibin George Sebastian in a dark suit" width="448" height="618" loading="lazy" />
    </div>
    """


def render_page(active_file: str, title: str, description: str, body_html: str) -> str:
    nav_links = "\n".join(
        f'<li><a href="{href}" class="{"active" if href == active_file else ""}">{html.escape(label)}</a></li>'
        for label, href in NAV_ITEMS
    )
    mobile_links = "\n".join(
        f'<li><a href="{href}" class="{"active" if href == active_file else ""}">{html.escape(label)}</a></li>'
        for label, href in NAV_ITEMS
    )
    footer_links = "\n".join(
        f'<li><a href="{href}">{html.escape(label)}</a></li>'
        for label, href in NAV_ITEMS
    )

    socials = f"""
      <a class="social-icon-link" href="{SOCIAL_LINKS['youtube']}" target="_blank" rel="noopener noreferrer" aria-label="YouTube TEDx Talk">{SVG_ICONS['youtube']}</a>
      <a class="social-icon-link" href="{SOCIAL_LINKS['linkedin']}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn Profile">{SVG_ICONS['linkedin']}</a>
      <a class="social-icon-link" href="{SOCIAL_LINKS['instagram']}" target="_blank" rel="noopener noreferrer" aria-label="Instagram Profile">{SVG_ICONS['instagram']}</a>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(description)}" />
  <meta property="og:site_name" content="Jibin George Sebastian" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Manrope:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/css/styles.css" />
</head>
<body>
  <a class="sr-only" href="#main-content">Skip to main content</a>

  <header class="site-header" role="banner">
    <div class="container nav-inner">
      <a href="index.html" class="brand-mark" aria-label="Jibin George Sebastian Home">
        <span class="brand-monogram">JGS</span>
        <span class="brand-name">Jibin George<br />Sebastian</span>
      </a>

      <nav aria-label="Primary navigation">
        <ul class="nav-links">
          {nav_links}
        </ul>
      </nav>

      <div class="nav-socials" aria-label="Social media">
        {socials}
        <a href="contact.html" class="nav-connect-btn">Let&rsquo;s Connect &rarr;</a>
      </div>

      <button class="mobile-toggle" type="button" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="mobile-drawer">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
          <path d="M3 6h18M3 12h18M3 18h18" />
        </svg>
      </button>
    </div>
  </header>

  <div id="mobile-drawer" class="mobile-drawer" aria-label="Mobile navigation">
    <ul class="mobile-nav-list">
      {mobile_links}
    </ul>
    <div>
      <p style="font-size:0.75rem;letter-spacing:0.16em;text-transform:uppercase;color:var(--gold);margin-bottom:0.75rem;">Official Profiles</p>
      <div class="nav-socials" style="display:flex;">
        {socials}
      </div>
    </div>
  </div>

  <main id="main-content">
    {body_html}
  </main>

  <section class="collab-banner" aria-label="Collaboration invitation">
    <div class="container">
      <span class="eyebrow eyebrow-centered">Collaboration &amp; Enquiries</span>
      <h2 class="section-heading" style="margin:0.85rem auto 1rem;max-width:720px;">Let&rsquo;s Create Something Meaningful Together</h2>
      <p class="section-sub" style="margin:0 auto 2rem;">Open to business leadership partnerships, original film scoring, musical collaborations, and international speaking engagements.</p>
      <a href="contact.html" class="btn btn-primary">Get In Touch <span aria-hidden="true">&rarr;</span></a>
    </div>
  </section>

  <footer class="site-footer" role="contentinfo">
    <div class="container">
      <div class="footer-top">
        <a href="index.html" class="brand-mark">
          <span class="brand-monogram">JGS</span>
          <span class="brand-name">Jibin George<br />Sebastian</span>
        </a>
        <ul class="footer-nav">
          {footer_links}
        </ul>
        <div class="nav-socials" style="display:flex;">
          {socials}
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; 2026 Jibin George Sebastian. Official Personal Brand Website.</span>
        <span>Ventures &amp; Profiles: <a href="https://www.ebrands.in/" target="_blank" rel="noopener noreferrer" class="text-gold">eBrands.in</a> &middot; <a href="http://www.20db.in/" target="_blank" rel="noopener noreferrer" class="text-gold">20DB.in</a> &middot; <a href="http://www.beatofindianyouth.in" target="_blank" rel="noopener noreferrer" class="text-gold">Beat of Indian Youth</a> &middot; <a href="{SOCIAL_LINKS['imdb']}" target="_blank" rel="noopener noreferrer" class="text-gold">IMDb</a> &middot; <a href="{SOCIAL_LINKS['apple']}" target="_blank" rel="noopener noreferrer" class="text-gold">Apple Music</a></span>
      </div>
    </div>
  </footer>

  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""
