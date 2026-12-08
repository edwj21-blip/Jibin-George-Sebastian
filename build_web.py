"""Builds all 14 static pages in web/ from verified site_data and site_layout."""
import os
import html
from site_layout import render_page, portrait_placeholder, SVG_ICONS, SOCIAL_LINKS
from site_data import DISCOGRAPHY, TIMELINE, AWARDS, JOURNAL_ARTICLES

ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(ROOT, "web")


def render_discography_card(item: dict) -> str:
    if item["artwork"] == "plate":
        media_html = f"""
        <div class="artwork-plate">
          <span class="plate-tag">{html.escape(item['plate_tag'])}</span>
          <div>
            <div class="plate-title">{html.escape(item['title'])}</div>
            <div class="plate-sub">{html.escape(item['category_label'])}</div>
          </div>
          <span class="badge" style="align-self:flex-start;">{html.escape(item['year'])}</span>
        </div>
        """
    else:
        media_html = f'<img src="{item["artwork"]}" alt="{html.escape(item["title"])} official poster" loading="lazy" width="450" height="470" />'

    spotlight_link = (
        f'<a href="{item["spotlight"]}" class="btn-link">Project Spotlight &rarr;</a>'
        if item["spotlight"]
        else f'<a href="{item["link"]}" target="_blank" rel="noopener noreferrer" class="btn-link">{html.escape(item["link_label"])} &rarr;</a>'
    )

    return f"""
    <article class="editorial-card reveal" data-category="{html.escape(item['category'])}">
      <div class="card-media poster-ratio">
        {media_html}
      </div>
      <div class="card-body">
        <div class="card-meta">
          <span>{html.escape(item['year'])}</span>
          <span>&middot;</span>
          <span>{html.escape(item['category_label'])}</span>
        </div>
        <h3 class="card-title">{html.escape(item['title'])}</h3>
        <p style="font-size:0.82rem;color:var(--gold);font-weight:600;">Role: {html.escape(item['role'])}</p>
        <p class="card-text">{html.escape(item['description'])}</p>
        <p style="font-size:0.8rem;color:var(--text-muted);"><strong>Collaborators:</strong> {html.escape(item['collaborators'])}</p>
        <div style="padding-top:0.5rem;display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between;">
          {spotlight_link}
        </div>
      </div>
    </article>
    """


def render_timeline_items(items) -> str:
    return "\n".join(
        f"""
        <div class="timeline-item reveal">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:0.5rem;align-items:center;">
            <div class="timeline-year">{html.escape(year)}</div>
            <span class="badge badge-neutral">{html.escape(source)}</span>
          </div>
          <h3 style="font-size:1.35rem;margin-bottom:0.4rem;">{html.escape(heading)}</h3>
          <p class="text-muted" style="font-size:0.94rem;">{html.escape(desc)}</p>
        </div>
        """
        for year, heading, desc, source in items
    )


def render_award_cards() -> str:
    cards = []
    for aw in AWARDS:
        cards.append(f"""
        <article class="award-card reveal">
          <div class="laurel-wrap">
            {SVG_ICONS['laurel_left']}
            <div>
              <div class="award-year">{html.escape(aw['year'])}</div>
              <div style="font-size:0.72rem;letter-spacing:0.16em;text-transform:uppercase;color:var(--text-secondary);">Recognition</div>
            </div>
            {SVG_ICONS['laurel_right']}
          </div>
          <h3 style="font-size:1.4rem;">{html.escape(aw['title'])}</h3>
          <p style="font-size:0.88rem;color:var(--gold);">{html.escape(aw['category'])}</p>
          <p class="text-muted" style="font-size:0.88rem;"><strong>Project:</strong> {html.escape(aw['project'])}</p>
          <p class="text-muted" style="font-size:0.84rem;">{html.escape(aw['notes'])}</p>
          <span class="badge badge-neutral" style="margin-top:auto;">{html.escape(aw['status'])}</span>
        </article>
        """)
    return "\n".join(cards)


def render_journal_cards(limit=None) -> tuple[str, str]:
    articles = JOURNAL_ARTICLES[:limit] if limit else JOURNAL_ARTICLES
    cards_html = []
    templates_html = []
    for art in articles:
        cards_html.append(f"""
        <article class="editorial-card reveal" data-category="{html.escape(art['category'])}"
                 data-article-title="{html.escape(art['title'])}"
                 data-article-meta="{html.escape(art['category_label'])} · {html.escape(art['date'])}"
                 data-article-template="tpl-{art['id']}">
          <div class="card-body">
            <div class="card-meta">
              <span class="badge">{html.escape(art['category_label'])}</span>
              <span>{html.escape(art['date'])}</span>
            </div>
            <h3 class="card-title">{html.escape(art['title'])}</h3>
            <p class="card-text">{html.escape(art['summary'])}</p>
            <div style="padding-top:0.65rem;">
              <a href="journal.html#{art['id']}" class="btn-link" data-open-article>Read Article &rarr;</a>
            </div>
          </div>
        </article>
        """)
        templates_html.append(f'<template id="tpl-{art["id"]}">{art["body"]}</template>')
    return "\n".join(cards_html), "\n".join(templates_html)


ARTICLE_MODAL_HTML = """
<div id="article-modal" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modal-article-title">
  <div class="modal-panel">
    <button type="button" class="modal-close" aria-label="Close article">&times;</button>
    <div data-modal-meta class="card-meta" style="margin-bottom:0.75rem;"></div>
    <h2 id="modal-article-title" data-modal-title class="section-heading" style="font-size:2.1rem;margin-bottom:1.25rem;"></h2>
    <div data-modal-body style="display:grid;gap:1rem;color:var(--text-secondary);font-size:0.98rem;"></div>
  </div>
</div>
"""


def build_home() -> str:
    journal_cards, journal_tpls = render_journal_cards(limit=3)
    body = f"""
    <!-- 1. CINEMATIC HERO -->
    <section class="hero" aria-label="Executive introduction">
      <div class="container hero-grid" style="position:relative;z-index:2;">
        <div class="hero-copy reveal visible">
          <div class="hero-kicker">Entrepreneur &middot; Business Leader &middot; Music Composer &middot; Creative Professional</div>
          <hr class="hero-kicker-rule" />
          <h1 class="display-title hero-title">
            <span>Jibin George</span>
            <span class="surname">Sebastian</span>
          </h1>
          <p class="hero-lead">&ldquo;Bringing together business, technology and music through a journey driven by creativity, ambition and innovation.&rdquo;</p>
          <div class="btn-group">
            <a href="#about" class="btn btn-primary">Explore My Journey <span aria-hidden="true">&rarr;</span></a>
            <a href="#featured-works" class="btn btn-outline">Discover My Work <span aria-hidden="true">&#9654;</span></a>
          </div>
          <a href="#intro-strip" class="scroll-indicator">
            <span class="scroll-mouse" aria-hidden="true"></span>
            <span>Scroll Down</span>
          </a>
        </div>

        <div class="reveal visible" style="align-self:end;">
          {portrait_placeholder("hero")}
        </div>
      </div>

      <svg class="hero-gold-ribbon" viewBox="0 0 680 95" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <defs>
          <linearGradient id="heroRibbonGrad" x1="0" y1="95" x2="680" y2="10" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#A88B52" stop-opacity="0" />
            <stop offset="40%" stop-color="#D6B779" stop-opacity="0.88" />
            <stop offset="100%" stop-color="#A88B52" stop-opacity="0.95" />
          </linearGradient>
        </defs>
        <path d="M90 95 C290 84, 485 52, 680 4 L680 28 C490 72, 305 92, 160 95 Z" fill="url(#heroRibbonGrad)" />
      </svg>
    </section>

    <!-- 2. PROFESSIONAL INTRODUCTION STRIP -->
    <section id="intro-strip" class="intro-strip" aria-label="Career overview">
      <div class="container intro-strip-grid">
        <div class="intro-metric">
          <strong>2013 &ndash; Present</strong>
          <span>Director &mdash; eBrands Global Services (Kochi)</span>
        </div>
        <div class="intro-metric">
          <strong>Kochi to Hollywood</strong>
          <span>TEDxSubhashPark Speaker &amp; Film Song Composer</span>
        </div>
        <div class="intro-metric">
          <strong>13 Songs &middot; 9 Languages</strong>
          <span>Beat of Indian Youth (Limca Book of Records 2015)</span>
        </div>
        <div class="intro-metric">
          <strong>10+ Major Releases</strong>
          <span>Malayalam, Hindi, English &amp; Multilingual Works</span>
        </div>
      </div>
    </section>

    <!-- 3. ABOUT SECTION WITH B&W PORTRAIT -->
    <section id="about" class="section about-editorial-section">
      <div class="container about-grid">
        <div class="reveal">
          {portrait_placeholder("about")}
        </div>

        <div class="reveal">
          <span class="eyebrow">About Jibin</span>
          <h2 class="section-heading" style="margin:0.75rem 0 1.25rem;">A Creative Leader with a Global Vision</h2>
          <p class="text-muted" style="margin-bottom:1rem;">Jibin George Sebastian is an entrepreneur and creative professional whose journey connects business, technology, music composition and entertainment.</p>
          <p class="text-muted" style="margin-bottom:1.75rem;">From founding technology and media enterprises in Kochi to coordinating national multilingual initiatives featuring poetry by Dr. A.P.J. Abdul Kalam and composing original music for Hollywood and Indian cinema, his career reflects disciplined leadership paired with artistic ambition.</p>
          <a href="about.html" class="btn-link">Know More About Me &rarr;</a>
        </div>

        <div class="pillar-column reveal">
          <ul class="pillar-list">
            <li>Entrepreneurial Journey</li>
            <li>eBrands Global Services</li>
            <li>Music Composition</li>
            <li>Film Contributions</li>
            <li>Beat of Indian Youth</li>
            <li>20DB Productions LLP</li>
            <li>TEDx Appearance</li>
            <li>Awards &amp; Recognition</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 4. BUSINESS AND VENTURES -->
    <section id="business" class="section domains-horizon">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="eyebrow eyebrow-centered">My Domains</span>
          <h2 class="section-heading">Building, Creating &amp; Inspiring</h2>
          <p class="section-sub">Multidisciplinary ventures bridging digital technology, media production, and original music across India and international markets.</p>
        </div>

        <div class="domains-grid reveal">
          <a href="business.html#ebrands" class="domain-card">
            <span class="domain-icon">{SVG_ICONS['briefcase']}</span>
            <h3>Business Leadership</h3>
          </a>
          <a href="music-film.html" class="domain-card">
            <span class="domain-icon">{SVG_ICONS['music']}</span>
            <h3>Music Composition</h3>
          </a>
          <a href="projects.html" class="domain-card">
            <span class="domain-icon">{SVG_ICONS['film']}</span>
            <h3>Film &amp; Entertainment</h3>
          </a>
          <a href="project-beat-of-indian-youth.html" class="domain-card">
            <span class="domain-icon">{SVG_ICONS['users']}</span>
            <h3>Beat of Indian Youth</h3>
          </a>
          <a href="business.html#20db" class="domain-card">
            <span class="domain-icon">{SVG_ICONS['play_box']}</span>
            <h3>20DB Productions</h3>
          </a>
        </div>

        <div class="cards-grid-2">
          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta">
                <span class="badge">Prominent Venture</span>
                <span>Kochi, Kerala &middot; Est. 2013</span>
              </div>
              <h3 class="card-title">eBrands Global Services</h3>
              <p style="font-size:0.86rem;color:var(--gold);font-weight:600;">Jibin George Sebastian &mdash; Director (Client-Supplied Designation)</p>
              <p class="card-text">Digital services and technology company based in Kochi specializing in website design and development, IT solutions, e-commerce platforms, OTT web development, mobile applications, and digital branding.</p>
              <div class="btn-group" style="padding-top:0.5rem;">
                <a href="https://www.ebrands.in/" target="_blank" rel="noopener noreferrer" class="btn btn-outline" style="padding:0.65rem 1.25rem;font-size:0.76rem;">Visit eBrands.in &rarr;</a>
                <a href="business.html#ebrands" class="btn-link">Venture Details &rarr;</a>
              </div>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta">
                <span class="badge badge-neutral">ROC Ernakulam &middot; Inc. 22 Feb 2013</span>
              </div>
              <h3 class="card-title">20DB Productions LLP &amp; News 24 Hours</h3>
              <p class="card-text"><strong>20DB Productions LLP:</strong> Active Indian LLP incorporated in 2013 (designated partners Jibin George Sebastian and Vishnu Cheeranthara Salim), referenced in TEDx records as a software-cum-media enterprise. <strong>News 24 Hours:</strong> Founder association noted in the TEDx profile, subject to confirmation.</p>
              <div class="btn-group" style="padding-top:0.5rem;">
                <a href="http://www.20db.in/" target="_blank" rel="noopener noreferrer" class="btn btn-outline" style="padding:0.65rem 1.25rem;font-size:0.76rem;">Visit 20DB.in &rarr;</a>
                <a href="business.html" class="btn-link">All Ventures &rarr;</a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 5. FEATURED MUSIC AND FILM PORTFOLIO -->
    <section id="featured-works" class="section section-alt">
      <div class="container">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:1.5rem;margin-bottom:2.5rem;">
          <div class="reveal">
            <span class="eyebrow">Featured Works</span>
            <h2 class="section-heading" style="margin:0.6rem 0;">Music. Film. Creative Projects.</h2>
            <p class="section-sub">A journey of meaningful creations across music, cinema, and multilingual cultural collaboration, with precise credit attribution.</p>
          </div>
          <a href="music-film.html" class="btn btn-outline reveal">Explore All Projects &rarr;</a>
        </div>

        <div class="cards-grid-4">
          <article class="editorial-card reveal">
            <div class="card-media poster-ratio">
              <div class="artwork-plate">
                <span class="plate-tag">2013 &middot; National Initiative</span>
                <div>
                  <div class="plate-title">Beat of Indian Youth</div>
                  <div class="plate-sub">Unity in Diversity &middot; 13 Songs &middot; 9 Languages</div>
                </div>
                <span class="badge">Limca Record 2015</span>
              </div>
            </div>
            <div class="card-body">
              <p class="card-meta">Main Coordinator &amp; Composer</p>
              <h3 class="card-title">Beat of Indian Youth</h3>
              <p class="card-text">Multilingual project featuring poems contributed by Dr. A.P.J. Abdul Kalam.</p>
              <a href="project-beat-of-indian-youth.html" class="btn-link">Explore Story &rarr;</a>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-media poster-ratio">
              <img src="assets/images/poster-unbridled.webp" alt="Unbridled 2017 Hollywood film poster" loading="lazy" width="444" height="462" />
            </div>
            <div class="card-body">
              <p class="card-meta">Composer &middot; Original Song</p>
              <h3 class="card-title">Unbridled (2017)</h3>
              <p class="card-text">Composer of &ldquo;Sometimes I Can&rsquo;t Relate&rdquo; for the Hollywood film starring Eric Roberts.</p>
              <a href="project-unbridled.html" class="btn-link">View Spotlight &rarr;</a>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-media poster-ratio">
              <img src="assets/images/poster-rakshapurushan.webp" alt="Raksha Purushan 2019 Malayalam film poster" loading="lazy" width="309" height="373" />
            </div>
            <div class="card-body">
              <p class="card-meta">Composer &amp; Lyricist &middot; 2 Songs</p>
              <h3 class="card-title">Rakshapurushan (2019)</h3>
              <p class="card-text">Composed &amp; wrote &ldquo;Parayu Engu Nee&rdquo; (Vijay Yesudas) &amp; &ldquo;Pranayam En Kanavil&rdquo; (Najim Arshad).</p>
              <a href="project-rakshapurushan.html" class="btn-link">View Project &rarr;</a>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-media poster-ratio">
              <img src="assets/images/poster-elza.webp" alt="Elza musical film official poster crediting Music Composer Jibin George Sebastian" loading="lazy" width="448" height="462" />
            </div>
            <div class="card-body">
              <p class="card-meta">Music Composer &middot; 2022&ndash;2023</p>
              <h3 class="card-title">Elza</h3>
              <p class="card-text">Multilingual musical film by Saan featuring international musicians across 4 continents.</p>
              <a href="project-elza.html" class="btn-link">View Showcase &rarr;</a>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 6. BEAT OF INDIAN YOUTH SPOTLIGHT -->
    <section class="section">
      <div class="container">
        <div class="spotlight-panel reveal">
          <div>
            <span class="eyebrow">Signature Cultural Initiative</span>
            <h2 class="section-heading" style="margin:0.75rem 0 0.5rem;">BEAT OF INDIAN YOUTH</h2>
            <p style="font-size:0.86rem;letter-spacing:0.22em;text-transform:uppercase;color:var(--gold);margin-bottom:1.25rem;">Theme: Unity in Diversity</p>
            <p class="text-muted" style="margin-bottom:1rem;">Conceived and coordinated in Kochi, Beat of Indian Youth united musicians, lyricists, and vocalists across India to produce thirteen thematic songs in nine Indian languages encouraging youth against social evils.</p>
            <p class="text-muted" style="margin-bottom:1.75rem;">Following an outreach email from the young coordinating team, former President of India <strong>Dr. A.P.J. Abdul Kalam</strong> contributed poetry (including verses from <em>&ldquo;The Vision&rdquo;</em> for the Independence Day theme track). In 2015, the initiative earned a place in the <strong>Limca Book of Records</strong>.</p>
            <div class="btn-group">
              <a href="project-beat-of-indian-youth.html" class="btn btn-primary">Read Full Story &rarr;</a>
              <a href="http://www.beatofindianyouth.in" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Official Site</a>
            </div>
          </div>

          <div class="stat-grid">
            <div class="stat-box">
              <strong>13</strong>
              <span>Original Songs Produced</span>
            </div>
            <div class="stat-box">
              <strong>9</strong>
              <span>Indian Languages United</span>
            </div>
            <div class="stat-box">
              <strong>2015</strong>
              <span>Limca Book of Records Entry</span>
            </div>
            <div class="stat-box">
              <strong>Dr. Kalam</strong>
              <span>Documented Poetry Contribution</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. OTHER MAJOR PROJECTS -->
    <section class="section section-alt">
      <div class="container">
        <div class="section-header reveal">
          <span class="eyebrow">Expanded Catalog</span>
          <h2 class="section-heading">Other Major Projects &amp; Releases</h2>
          <p class="section-sub">From his 2009 debut release through the 2020 six-language pandemic resilience project and 2024 motion picture single.</p>
        </div>

        <div class="cards-grid-3">
          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta"><span class="badge">2020 &middot; 6 Languages</span></div>
              <h3 class="card-title">Poradidam &amp; Juta Haunsla</h3>
              <p class="card-text">Inspiring COVID-19 resilience project led by Malayalam single <em>Poradidam</em> (Najim Arshad) and Hindi counterpart <em>Juta Haunsla</em> (Alamgir Khan), alongside Tamil, Marathi, Kannada, and Telugu versions.</p>
              <a href="project-poradidam-juta-haunsla.html" class="btn-link">Explore Multilingual Project &rarr;</a>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta"><span class="badge">2024 &middot; Single</span></div>
              <h3 class="card-title">Choices</h3>
              <p class="card-text">Original Motion Picture Song released in 2024 on Apple Music and international streaming platforms, credited to Jibin George Sebastian.</p>
              <a href="https://music.apple.com/us/artist/jibin-george-sebastian/1464146686" target="_blank" rel="noopener noreferrer" class="btn-link">Listen on Apple Music &rarr;</a>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta"><span class="badge badge-neutral">2009 &ndash; 2016</span></div>
              <h3 class="card-title">The Divine Love, AAP Song &amp; Your Turn</h3>
              <p class="card-text">Early foundational releases including debut Malayalam EP <em>The Divine Love</em> (2009), Hindi single <em>AAP Song</em> (2014), and composer credit <em>Your Turn</em> (2016).</p>
              <a href="music-film.html" class="btn-link">Full Discography &rarr;</a>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 8. PROFESSIONAL JOURNEY TIMELINE -->
    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <span class="eyebrow">Chronology</span>
          <h2 class="section-heading">Verified Professional Journey</h2>
          <p class="section-sub">Key documented milestones across entrepreneurship, cinema, national music initiatives, and public speaking.</p>
        </div>

        <div class="timeline">
          {render_timeline_items(TIMELINE[:5])}
        </div>
        <div style="margin-top:2rem;">
          <a href="about.html#timeline" class="btn btn-outline">View Complete Timeline (2009&ndash;2024) &rarr;</a>
        </div>
      </div>
    </section>

    <!-- 9. AWARDS AND RECOGNITION -->
    <section class="section section-alt">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="eyebrow eyebrow-centered">Recognition</span>
          <h2 class="section-heading">Awards &amp; Achievements</h2>
          <p class="section-sub">Documented honors across Indian and international platforms, transparently labeled with evidentiary status.</p>
        </div>

        <div class="awards-grid">
          {render_award_cards()}
        </div>
        <div style="text-align:center;margin-top:2.25rem;">
          <a href="awards.html" class="btn btn-outline">View Recognition Details &rarr;</a>
        </div>
      </div>
    </section>

    <!-- 10. TEDx AND MEDIA APPEARANCES -->
    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <span class="eyebrow">Speaking &amp; Press</span>
          <h2 class="section-heading">TEDxSubhashPark &amp; Media Appearances</h2>
          <p class="section-sub">&ldquo;From Kochi to Hollywood | Jibin George Sebastian&rdquo; alongside documented national press features.</p>
        </div>

        <div class="cards-grid-2" style="align-items:stretch;">
          <div class="reveal" style="display:grid;gap:1.25rem;">
            <div class="video-facade" data-youtube-id="VRqV1li4i3U" data-video-title="From Kochi to Hollywood | Jibin George Sebastian | TEDxSubhashPark" tabindex="0" role="button" aria-label="Load TEDxSubhashPark YouTube talk">
              <div class="play-circle" aria-hidden="true">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><polygon points="8,5 19,12 8,19"/></svg>
              </div>
              <div>
                <div style="font-size:0.75rem;letter-spacing:0.16em;text-transform:uppercase;color:var(--gold);margin-bottom:0.35rem;">TEDxSubhashPark &middot; Official Video</div>
                <h3 style="font-size:1.5rem;">From Kochi to Hollywood | Jibin George Sebastian</h3>
                <p class="text-muted" style="font-size:0.86rem;margin-top:0.35rem;">Click to load embedded YouTube player (no autoplay).</p>
              </div>
            </div>

            <div class="editorial-card">
              <div style="display:grid;grid-template-columns:160px 1fr;gap:1rem;align-items:center;">
                <img src="assets/images/tedx-stage.webp" alt="Jibin George Sebastian speaking on the TEDx stage" loading="lazy" width="466" height="357" style="height:100%;object-fit:cover;" />
                <div style="padding:1rem 1.25rem 1rem 0;">
                  <div class="card-meta">TEDx Stage Photograph</div>
                  <p class="text-muted" style="font-size:0.86rem;margin-top:0.35rem;">Live stage appearance during TEDxSubhashPark. Also documented on <a href="https://commons.wikimedia.org/wiki/File:Jibin_George_Sebastian_TEDx.png" target="_blank" rel="noopener noreferrer" class="text-gold">Wikimedia Commons (CC BY-SA 4.0)</a>.</p>
                </div>
              </div>
            </div>
          </div>

          <div style="display:grid;gap:1.25rem;">
            <article class="editorial-card reveal">
              <div class="card-body">
                <div class="card-meta">The New Indian Express &middot; 30 Jan 2013 &amp; Aug 2012</div>
                <h3 class="card-title">Tracking a Youthful Beat &amp; Dr. Kalam&rsquo;s Poetry</h3>
                <p class="card-text">Covered Jibin George Sebastian and the Beat of Indian Youth coordinating team&rsquo;s outreach to former President Dr. A.P.J. Abdul Kalam and the album&rsquo;s multilingual concept.</p>
                <a href="https://www.newindianexpress.com/cities/kochi/2013/Jan/30/tracking-a-youthful-beat-445791.html" target="_blank" rel="noopener noreferrer" class="btn-link">Read Source Reference &rarr;</a>
              </div>
            </article>

            <article class="editorial-card reveal">
              <div class="card-body">
                <div class="card-meta">The Times of India &middot; 25 July 2020</div>
                <h3 class="card-title">Composer Jibin George Sebastian Comes Up With Multilingual Project</h3>
                <p class="card-text">Detailed <em>Poradidam</em> (Malayalam), <em>Juta Haunsla</em> (Hindi), and four regional language adaptations created to boost public morale during the COVID-19 pandemic.</p>
                <a href="https://timesofindia.indiatimes.com/entertainment/malayalam/music/composer-jibin-george-sebastian-comes-up-with-multilingual-project/articleshow/77162670.cms" target="_blank" rel="noopener noreferrer" class="btn-link">Read Times of India Article &rarr;</a>
              </div>
            </article>

            <div class="reveal">
              <a href="media.html" class="btn btn-outline">Explore Full Media Archive &rarr;</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 11. JOURNAL AND INSIGHTS -->
    <section class="section section-alt">
      <div class="container">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:1.5rem;margin-bottom:2.5rem;">
          <div class="reveal">
            <span class="eyebrow">Journal &amp; Insights</span>
            <h2 class="section-heading" style="margin:0.6rem 0;">Perspectives on Business, Music &amp; Innovation</h2>
          </div>
          <a href="journal.html" class="btn btn-outline reveal">Visit Editorial Journal &rarr;</a>
        </div>

        <div class="cards-grid-3">
          {journal_cards}
        </div>
      </div>
    </section>
    {journal_tpls}
    {ARTICLE_MODAL_HTML}
    """
    return render_page(
        "index.html",
        "Jibin George Sebastian — Entrepreneur, Business Leader & Music Composer",
        "Official personal brand website of Jibin George Sebastian: Director at eBrands Global Services, 20DB Productions LLP partner, Hollywood & Malayalam music composer, and TEDx speaker.",
        body,
    )


def build_about() -> str:
    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>About</span></div>
        <span class="eyebrow">Professional Biography</span>
        <h1 class="display-title" style="margin-top:0.75rem;">About Jibin George Sebastian</h1>
        <p class="section-sub" style="margin-top:1rem;font-size:1.12rem;">&ldquo;Jibin George Sebastian is an entrepreneur and creative professional whose journey connects business, technology, music composition and entertainment.&rdquo;</p>
      </div>
    </section>

    <section class="section">
      <div class="container" style="display:grid;grid-template-columns:0.9fr 1.1fr;gap:3rem;align-items:start;">
        <div class="reveal">
          {portrait_placeholder("about")}
        </div>

        <div class="reveal" style="display:grid;gap:1.25rem;">
          <h2 class="section-heading">Connecting Entrepreneurship, Cinema &amp; Sound</h2>
          <p class="text-muted">Based in Kochi, Kerala, Jibin George Sebastian has built a dual-track career spanning digital entrepreneurship and film music composition across Indian and international projects.</p>
          <p class="text-muted">On the business and technology front, he founded <strong>eBrands Global Services</strong> in 2013 (serving as Director, subject to final client confirmation), delivering web engineering, mobile applications, e-commerce platforms, OTT development, and digital branding. That same year, on 22 February 2013, <strong>20DB Productions LLP</strong> was incorporated in Ernakulam as a software-and-media enterprise alongside partner Vishnu Cheeranthara Salim.</p>
          <p class="text-muted">In music and entertainment, following his 2009 debut release <em>The Divine Love</em>, he served as main coordinator and composer for the national multilingual album <em>Beat of Indian Youth</em> (2013), which brought together 13 songs in 9 languages and included poetry contributed by former President of India Dr. A.P.J. Abdul Kalam—earning a 2015 Limca Book of Records listing.</p>
          <p class="text-muted">In 2017, he composed the original song <em>&ldquo;Sometimes I Can&rsquo;t Relate&rdquo;</em> for the Hollywood feature film <em>Unbridled</em>, starring Oscar nominee Eric Roberts—an experience chronicled in his TEDxSubhashPark talk, <em>&ldquo;From Kochi to Hollywood&rdquo;</em>. Subsequent milestones include Malayalam feature songs for <em>Rakshapurushan</em> (2019), the six-language 2020 resilience initiative led by <em>Poradidam</em> and <em>Juta Haunsla</em>, the multilingual musical film <em>Elza</em> (2022&ndash;2023), and the 2024 single <em>Choices</em>.</p>

          <div style="padding:1.25rem;border:1px solid var(--gold-border);border-radius:var(--radius-md);background:rgba(21,21,21,0.6);">
            <strong class="text-gold" style="display:block;margin-bottom:0.35rem;font-size:0.82rem;letter-spacing:0.12em;text-transform:uppercase;">Verification Integrity Note</strong>
            <p class="text-muted" style="font-size:0.88rem;">All dates, corporate records, and film credits on this biography are restricted to verified primary records and published press reports. Unverified personal details, unconfirmed dates, and educational records are intentionally omitted.</p>
          </div>
        </div>
      </div>
    </section>

    <section id="timeline" class="section section-alt">
      <div class="container">
        <div class="section-header reveal">
          <span class="eyebrow">Verified Chronology</span>
          <h2 class="section-heading">Career Timeline (2009 &ndash; 2024)</h2>
        </div>
        <div class="timeline">
          {render_timeline_items(TIMELINE)}
        </div>
      </div>
    </section>
    """
    return render_page("about.html", "About — Jibin George Sebastian", "Professional biography and verified career timeline of Jibin George Sebastian.", body)


def build_business() -> str:
    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Business &amp; Ventures</span></div>
        <span class="eyebrow">Entrepreneurship &amp; Leadership</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Business &amp; Ventures</h1>
        <p class="section-sub" style="margin-top:1rem;">Technology, media production, and cultural initiatives built with executive discipline and international outlook.</p>
      </div>
    </section>

    <section id="ebrands" class="section">
      <div class="container">
        <div class="spotlight-panel reveal">
          <div>
            <span class="eyebrow">Featured Leadership Role</span>
            <h2 class="section-heading" style="margin:0.75rem 0 0.4rem;">eBrands Global Services</h2>
            <p style="font-size:1rem;color:var(--gold);font-weight:600;margin-bottom:1.25rem;">JIBIN GEORGE SEBASTIAN &mdash; Director, eBrands Global Services <span class="badge badge-neutral" style="margin-left:0.5rem;">Client Designation</span></p>
            <p class="text-muted" style="margin-bottom:1rem;">Founded in 2013 in Kochi, Kerala, eBrands Global Services operates as a digital technology and branding company delivering custom website design and development, IT solutions, e-commerce ecosystems, OTT web platforms, mobile applications, and digital branding.</p>
            <p class="text-muted" style="margin-bottom:1.5rem;">Operating from Kochi (CP Building, Paramara Road / Panampilly Nagar, Ernakulam), the organization bridges strategic business execution with modern software and media engineering.</p>
            <div class="btn-group">
              <a href="https://www.ebrands.in/" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Visit Official Website (ebrands.in) &rarr;</a>
              <a href="contact.html" class="btn btn-outline">Business Enquiries</a>
            </div>
          </div>
          <div class="stat-grid">
            <div class="stat-box"><strong>2013</strong><span>Year Founded in Kochi</span></div>
            <div class="stat-box"><strong>Kochi</strong><span>Ernakulam, Kerala Base</span></div>
            <div class="stat-box"><strong>Digital</strong><span>Web, Apps, OTT &amp; E-Commerce</span></div>
            <div class="stat-box"><strong>info@</strong><span>ebrands.in Official Email</span></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container cards-grid-3">
        <article id="20db" class="editorial-card reveal">
          <div class="card-body">
            <div class="card-meta"><span class="badge">ROC Registered LLP</span><span>Inc. 22 Feb 2013</span></div>
            <h2 class="card-title">20DB Productions LLP</h2>
            <p class="card-text">Active Indian Limited Liability Partnership registered under ROC Ernakulam (incorporated 22 February 2013), with designated partners Jibin George Sebastian and Vishnu Cheeranthara Salim. Identified in TEDx profile records as a software-cum-media company.</p>
            <p class="text-muted" style="font-size:0.82rem;"><em>Historical operational designations and exact internal role dates remain subject to final verification before archival expansion.</em></p>
            <a href="http://www.20db.in/" target="_blank" rel="noopener noreferrer" class="btn-link" style="margin-top:0.5rem;">Visit 20db.in &rarr;</a>
          </div>
        </article>

        <article class="editorial-card reveal">
          <div class="card-body">
            <div class="card-meta"><span class="badge">National Initiative</span><span>2013 &ndash; 2015</span></div>
            <h2 class="card-title">Beat of Indian Youth</h2>
            <p class="card-text">Multilingual musical initiative built around the theme of Unity in Diversity—bringing together 13 songs in 9 Indian languages, national artistic collaboration, poetry contributed by Dr. A.P.J. Abdul Kalam, and 2015 Limca Book of Records recognition.</p>
            <div style="display:flex;gap:1rem;flex-wrap:wrap;margin-top:0.5rem;">
              <a href="project-beat-of-indian-youth.html" class="btn-link">Project Story &rarr;</a>
              <a href="http://www.beatofindianyouth.in" target="_blank" rel="noopener noreferrer" class="btn-link">Official Site &rarr;</a>
            </div>
          </div>
        </article>

        <article class="editorial-card reveal">
          <div class="card-body">
            <div class="card-meta"><span class="badge badge-neutral">Subject to Confirmation</span></div>
            <h2 class="card-title">News 24 Hours</h2>
            <p class="card-text">Digital news and media platform with which Jibin George Sebastian&rsquo;s founder association is noted in his TEDx profile. Published updates have covered regional business and technology developments including eBrands Global Services.</p>
            <p class="text-muted" style="font-size:0.82rem;"><em>Current corporate operational metrics and formal registry details are intentionally not extrapolated pending direct confirmation.</em></p>
          </div>
        </article>
      </div>
    </section>
    """
    return render_page("business.html", "Business & Ventures — Jibin George Sebastian", "eBrands Global Services, 20DB Productions LLP, Beat of Indian Youth, and News 24 Hours.", body)


def build_music_film() -> str:
    cards = "\n".join(render_discography_card(item) for item in DISCOGRAPHY)
    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Music &amp; Film</span></div>
        <span class="eyebrow">Discography &amp; Filmography</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Music &amp; Film Portfolio</h1>
        <p class="section-sub" style="margin-top:1rem;">Verified releases from 2009 to 2024 with strict credit distinction between Composer, Lyricist, Coordinator, and Film Song contributions.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="filter-bar" data-filter-group="discography-grid" role="group" aria-label="Filter music and film projects">
          <button class="filter-btn active" type="button" data-filter="all" aria-pressed="true">All Releases (10)</button>
          <button class="filter-btn" type="button" data-filter="film" aria-pressed="false">Film Projects</button>
          <button class="filter-btn" type="button" data-filter="multilingual" aria-pressed="false">Multilingual Initiatives</button>
          <button class="filter-btn" type="button" data-filter="independent" aria-pressed="false">Independent Singles &amp; EPs</button>
        </div>

        <div id="discography-grid" class="cards-grid-3">
          {cards}
        </div>
      </div>
    </section>
    """
    return render_page("music-film.html", "Music & Film Portfolio — Jibin George Sebastian", "Complete verified discography and film credits of Jibin George Sebastian (2009–2024).", body)


def build_projects_hub() -> str:
    body = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Projects</span></div>
        <span class="eyebrow">Featured Spotlights</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Major Creative Projects</h1>
        <p class="section-sub" style="margin-top:1rem;">Dedicated storytelling showcases covering international film music, Malayalam cinema, and national multilingual collaborations.</p>
      </div>
    </section>

    <section class="section">
      <div class="container cards-grid-2">
        <article class="editorial-card reveal">
          <div class="card-media"><img src="assets/images/poster-unbridled.webp" alt="Unbridled 2017 film poster" loading="lazy" /></div>
          <div class="card-body">
            <div class="card-meta"><span class="badge">2017 &middot; Hollywood</span></div>
            <h2 class="card-title">Unbridled &mdash; &ldquo;Sometimes I Can&rsquo;t Relate&rdquo;</h2>
            <p class="card-text">Original song composition for the American feature film starring Eric Roberts, associated with Best Song recognition at the US Christian Film Festival.</p>
            <a href="project-unbridled.html" class="btn-link">Open Project Spotlight &rarr;</a>
          </div>
        </article>

        <article class="editorial-card reveal">
          <div class="card-media"><img src="assets/images/poster-rakshapurushan.webp" alt="Raksha Purushan 2019 film poster" loading="lazy" /></div>
          <div class="card-body">
            <div class="card-meta"><span class="badge">2019 &middot; Malayalam Cinema</span></div>
            <h2 class="card-title">Rakshapurushan</h2>
            <p class="card-text">Composer and lyricist for &ldquo;Parayu Engu Nee&rdquo; (Vijay Yesudas) and &ldquo;Pranayam En Kanavil&rdquo; (Najim Arshad), released via Zee Music Company.</p>
            <a href="project-rakshapurushan.html" class="btn-link">Open Project Page &rarr;</a>
          </div>
        </article>

        <article class="editorial-card reveal">
          <div class="card-media">
            <div class="artwork-plate">
              <span class="plate-tag">2013 &ndash; 2015 &middot; Limca Book of Records</span>
              <div><div class="plate-title">Beat of Indian Youth</div><div class="plate-sub">Unity in Diversity &middot; 13 Songs &middot; 9 Languages</div></div>
              <span class="badge">Flagship Initiative</span>
            </div>
          </div>
          <div class="card-body">
            <div class="card-meta"><span class="badge">Multilingual Album</span></div>
            <h2 class="card-title">Beat of Indian Youth</h2>
            <p class="card-text">National youth collaboration featuring poetry contributed by Dr. A.P.J. Abdul Kalam and 13 songs across 9 Indian languages.</p>
            <a href="project-beat-of-indian-youth.html" class="btn-link">Open Storytelling Page &rarr;</a>
          </div>
        </article>

        <article class="editorial-card reveal">
          <div class="card-media"><img src="assets/images/poster-elza.webp" alt="Elza musical film poster" loading="lazy" /></div>
          <div class="card-body">
            <div class="card-meta"><span class="badge">2022 &ndash; 2023 &middot; Multilingual Film</span></div>
            <h2 class="card-title">Elza</h2>
            <p class="card-text">Musical film directed by Saan featuring documented tracks sung by Vineeth Sreenivasan, Najim Arshad, Nithya Mammen, and Alamgir Khan.</p>
            <a href="project-elza.html" class="btn-link">Open Film Music Showcase &rarr;</a>
          </div>
        </article>

        <article class="editorial-card reveal" style="grid-column:1 / -1;">
          <div class="card-body">
            <div class="card-meta"><span class="badge">2020 &middot; COVID-19 Morale Initiative</span></div>
            <h2 class="card-title">Poradidam &amp; Juta Haunsla (6-Language Project)</h2>
            <p class="card-text">Pandemic-era multilingual music initiative uniting Malayalam, Hindi, Tamil, Marathi, Kannada, and Telugu versions with international mastering by Sherman De Vries.</p>
            <a href="project-poradidam-juta-haunsla.html" class="btn-link">Open Project Page &rarr;</a>
          </div>
        </article>
      </div>
    </section>
    """
    return render_page("projects.html", "Featured Projects — Jibin George Sebastian", "Spotlights on Unbridled, Rakshapurushan, Beat of Indian Youth, Poradidam & Juta Haunsla, and Elza.", body)


def build_project_spotlights() -> list[tuple[str, str, str, str]]:
    unbridled = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="projects.html">Projects</a> <span>/</span> <span>Unbridled</span></div>
        <span class="eyebrow">Featured Project &middot; Hollywood Cinema</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Unbridled (2017)</h1>
        <p class="section-sub" style="margin-top:1rem;">Original Song Composition: &ldquo;Sometimes I Can&rsquo;t Relate&rdquo;</p>
      </div>
    </section>
    <section class="section">
      <div class="container" style="display:grid;grid-template-columns:0.85fr 1.15fr;gap:3rem;align-items:start;">
        <div class="portrait-stage reveal">
          <img src="assets/images/poster-unbridled.webp" alt="Official poster of Unbridled starring Eric Roberts" style="width:100%;border-radius:13px;" />
        </div>
        <div class="reveal" style="display:grid;gap:1.25rem;">
          <span class="badge" style="justify-self:start;">Exact Credit: Original Song Composer</span>
          <h2 class="section-heading">&ldquo;Sometimes I Can&rsquo;t Relate&rdquo;</h2>
          <p class="text-muted">For the 2017 American feature film <em>Unbridled</em> (starring Oscar nominee Eric Roberts alongside T&eacute;a Mckay, David Topp, T.C. Stallings, Jenn Gotzon, Dey Young, and Rachel Hendrix), Jibin George Sebastian composed the original motion picture song <strong>&ldquo;Sometimes I Can&rsquo;t Relate&rdquo;</strong>.</p>
          <p class="text-muted">In strict keeping with verified film credits, Jibin&rsquo;s role is presented specifically as composer of this original song rather than composer of the entire film score. The achievement also formed the centerpiece of his TEDxSubhashPark talk, <em>&ldquo;From Kochi to Hollywood.&rdquo;</em></p>
          <div class="stat-grid">
            <div class="stat-box"><strong>Composer</strong><span>Jibin George Sebastian</span></div>
            <div class="stat-box"><strong>Vocals</strong><span>Addie Nicole</span></div>
            <div class="stat-box"><strong>Lyricist</strong><span>Chris Hardy (David Hardy)</span></div>
            <div class="stat-box"><strong>Recognition</strong><span>Reported Best Song, US CFF 2017</span></div>
          </div>
          <div class="btn-group" style="margin-top:0.5rem;">
            <a href="https://www.imdb.com/name/nm7735708/" target="_blank" rel="noopener noreferrer" class="btn btn-primary">View IMDb Profile &rarr;</a>
            <a href="media.html" class="btn btn-outline">Watch TEDx Story</a>
          </div>
        </div>
      </div>
    </section>
    """

    raksha = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="projects.html">Projects</a> <span>/</span> <span>Rakshapurushan</span></div>
        <span class="eyebrow">Featured Project &middot; Malayalam Feature Film</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Rakshapurushan (2019)</h1>
        <p class="section-sub" style="margin-top:1rem;">Coral Reef Productions &middot; Documented Song Composition &amp; Lyricist Credits</p>
      </div>
    </section>
    <section class="section">
      <div class="container" style="display:grid;grid-template-columns:0.85fr 1.15fr;gap:3rem;align-items:start;">
        <div class="portrait-stage reveal">
          <img src="assets/images/poster-rakshapurushan.webp" alt="Official poster of Malayalam film Raksha Purushan" style="width:100%;border-radius:13px;" />
        </div>
        <div class="reveal" style="display:grid;gap:1.5rem;">
          <h2 class="section-heading">Documented Musical Contributions</h2>
          <p class="text-muted">Released in 2019 under Coral Reef Productions with audio published by Zee Music Company, <em>Rakshapurushan</em> features two documented songs where Jibin George Sebastian served as both Music Composer and Lyricist.</p>
          <div class="cards-grid-2">
            <div class="stat-box">
              <span class="badge" style="margin-bottom:0.6rem;">Track 01</span>
              <strong style="font-size:1.5rem;">Parayu Engu Nee</strong>
              <span style="display:block;margin-top:0.4rem;"><strong>Music Composer:</strong> Jibin George Sebastian<br /><strong>Lyricist:</strong> Jibin George Sebastian<br /><strong>Playback Singer:</strong> Vijay Yesudas<br /><strong>Label:</strong> Zee Music Company</span>
            </div>
            <div class="stat-box">
              <span class="badge" style="margin-bottom:0.6rem;">Track 02</span>
              <strong style="font-size:1.5rem;">Pranayam En Kanavil</strong>
              <span style="display:block;margin-top:0.4rem;"><strong>Music Composer:</strong> Jibin George Sebastian<br /><strong>Lyricist:</strong> Jibin George Sebastian<br /><strong>Playback Singer:</strong> Najim Arshad<br /><strong>Label:</strong> Zee Music Company</span>
            </div>
          </div>
          <div class="btn-group">
            <a href="https://music.apple.com/us/artist/jibin-george-sebastian/1464146686" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Listen on Apple Music &rarr;</a>
            <a href="music-film.html" class="btn btn-outline">Back to Music &amp; Film</a>
          </div>
        </div>
      </div>
    </section>
    """

    boiy = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="projects.html">Projects</a> <span>/</span> <span>Beat of Indian Youth</span></div>
        <span class="eyebrow">Flagship National Initiative &middot; 2013&ndash;2015</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Beat of Indian Youth</h1>
        <p class="section-sub" style="margin-top:1rem;letter-spacing:0.18em;text-transform:uppercase;color:var(--gold);">Theme: Unity in Diversity</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="spotlight-panel reveal" style="margin-bottom:3rem;">
          <div>
            <h2 class="section-heading" style="margin-bottom:1rem;">Thirteen Songs Across Nine Indian Languages</h2>
            <p class="text-muted" style="margin-bottom:1rem;">Serving as main coordinator and composer alongside fellow coordinators Krishna Raaj Kumar, Sajeev Sarathie, and Vinod Bhavnani, Jibin George Sebastian helped unite artists from across India into a single multilingual musical album addressing social awareness and national unity.</p>
            <p class="text-muted" style="margin-bottom:1rem;">As documented by <em>The New Indian Express</em>, the coordinating team wrote to former President of India <strong>Dr. A.P.J. Abdul Kalam</strong> in 2012 requesting poetry for the initiative. Dr. Kalam responded with verses from his poem <em>&ldquo;The Vision&rdquo;</em> and lyrical contributions associated with the track <em>&ldquo;Hindustan.&rdquo;</em></p>
            <p class="text-muted">In 2015, the album achieved national recognition in the <strong>Limca Book of Records</strong>, while its Tamil track <em>&ldquo;Vaa Vaa Jaikalam&rdquo;</em> won first place at the 2013 All India Fame Music Awards.</p>
          </div>
          <div class="stat-grid">
            <div class="stat-box"><strong>13</strong><span>Songs Produced</span></div>
            <div class="stat-box"><strong>9</strong><span>Indian Languages</span></div>
            <div class="stat-box"><strong>2013</strong><span>Album Release &amp; Fame Award</span></div>
            <div class="stat-box"><strong>2015</strong><span>Limca Book of Records</span></div>
          </div>
        </div>

        <div class="timeline reveal">
          <div class="timeline-item">
            <div class="timeline-year">August 2012</div>
            <h3>Dr. A.P.J. Abdul Kalam Contributes Poetry</h3>
            <p class="text-muted">Reported by <em>The New Indian Express</em> (&ldquo;Kalam&rsquo;s poetry is their I-Day song&rdquo;): Dr. Kalam graciously shared verses for the youth-led theme song scheduled around Independence Day.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-year">January 2013</div>
            <h3>National Press Coverage &amp; Multilingual Album</h3>
            <p class="text-muted">Featured in <em>The New Indian Express</em> (&ldquo;Tracking a youthful beat&rdquo;, 30 January 2013) detailing the 13-song, 9-language collaboration across India.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-year">2013</div>
            <h3>All India Fame Music Award</h3>
            <p class="text-muted">First place reported for the Tamil composition <em>&ldquo;Vaa Vaa Jaikalam&rdquo;</em>.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-year">2015</div>
            <h3>Limca Book of Records Recognition</h3>
            <p class="text-muted">Entered the Limca Book of Records for its multi-language scale under one unified social theme.</p>
          </div>
        </div>
        <div class="btn-group" style="margin-top:2rem;">
          <a href="http://www.beatofindianyouth.in" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Visit beatofindianyouth.in &rarr;</a>
          <a href="https://www.newindianexpress.com/cities/kochi/2013/Jan/30/tracking-a-youthful-beat-445791.html" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Press Reference</a>
        </div>
      </div>
    </section>
    """

    poradidam = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="projects.html">Projects</a> <span>/</span> <span>Poradidam &amp; Juta Haunsla</span></div>
        <span class="eyebrow">2020 Multilingual Resilience Initiative</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Poradidam &amp; Juta Haunsla</h1>
        <p class="section-sub" style="margin-top:1rem;">Six-language musical solidarity project launched during the COVID-19 pandemic (featured by The Times of India, 25 July 2020).</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="spotlight-panel reveal" style="margin-bottom:2.5rem;">
          <div>
            <h2 class="section-heading" style="margin-bottom:1rem;">Inspiring Hope During the 2020 Pandemic</h2>
            <p class="text-muted" style="margin-bottom:1rem;">Released first in Malayalam as <strong>Poradidam</strong> on 1 July 2020 (composed and penned by Jibin George Sebastian, sung by Najim Arshad), the song gained wide attention and support from the Kerala State Government&rsquo;s Information and Public Relations Department.</p>
            <p class="text-muted">Produced by Krishna Raaj, edited by Albichan Adhikaram, mixed by Ousepachan Vazhayil, and mastered by international engineer Sherman De Vries, the project expanded into five additional Indian languages.</p>
          </div>
          <div class="stat-grid">
            <div class="stat-box"><strong>6</strong><span>Language Versions</span></div>
            <div class="stat-box"><strong>1 July 2020</strong><span>Malayalam Debut Date</span></div>
            <div class="stat-box"><strong>Krishna Raaj</strong><span>Producer</span></div>
            <div class="stat-box"><strong>Sherman De Vries</strong><span>Mastering Engineer</span></div>
          </div>
        </div>

        <div class="cards-grid-3 reveal">
          <div class="stat-box"><span class="badge">Malayalam</span><strong style="margin-top:0.5rem;">Poradidam</strong><span>Lyrics &amp; Music: Jibin George Sebastian &middot; Singer: Najim Arshad</span></div>
          <div class="stat-box"><span class="badge">Hindi</span><strong style="margin-top:0.5rem;">Juta Haunsla</strong><span>Lyrics: Sajeev Sarathie &middot; Singer: Alamgir Khan</span></div>
          <div class="stat-box"><span class="badge">Tamil</span><strong style="margin-top:0.5rem;">Poraduvom</strong><span>Singer: Vishnu C Salim</span></div>
          <div class="stat-box"><span class="badge">Marathi</span><strong style="margin-top:0.5rem;">Gatisilata</strong><span>Singer: Abid Anwar</span></div>
          <div class="stat-box"><span class="badge">Kannada</span><strong style="margin-top:0.5rem;">Horaaduva</strong><span>Singer: Sreeguru</span></div>
          <div class="stat-box"><span class="badge">Telugu</span><strong style="margin-top:0.5rem;">Poradudham</strong><span>Regional Language Adaptation</span></div>
        </div>

        <div class="btn-group" style="margin-top:2rem;">
          <a href="https://timesofindia.indiatimes.com/entertainment/malayalam/music/composer-jibin-george-sebastian-comes-up-with-multilingual-project/articleshow/77162670.cms" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Read Times of India Feature &rarr;</a>
          <a href="https://music.apple.com/us/artist/jibin-george-sebastian/1464146686" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Listen on Apple Music</a>
        </div>
      </div>
    </section>
    """

    elza = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="projects.html">Projects</a> <span>/</span> <span>Elza</span></div>
        <span class="eyebrow">Film Music Showcase &middot; 2022&ndash;2023</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Elza</h1>
        <p class="section-sub" style="margin-top:1rem;">A Film by Saan &middot; Multilingual Musical Soundtrack &amp; Global Session Collaborations</p>
      </div>
    </section>
    <section class="section">
      <div class="container" style="display:grid;grid-template-columns:0.85fr 1.15fr;gap:3rem;align-items:start;">
        <div class="portrait-stage reveal">
          <img src="assets/images/poster-elza.webp" alt="Official poster of Elza crediting Music Composer Jibin George Sebastian" style="width:100%;border-radius:13px;" />
        </div>
        <div class="reveal" style="display:grid;gap:1.25rem;">
          <h2 class="section-heading">Verified Soundtrack &amp; Poster Credits</h2>
          <p class="text-muted">Written and directed by Saan (Creative Director: Sarin, DOP: Sudhi), <em>Elza</em> features documented musical compositions by Jibin George Sebastian uniting Indian playback vocalists with instrumentalists across four countries.</p>
          <div class="cards-grid-2">
            <div class="stat-box">
              <strong style="font-size:1.3rem;">Documented Singers</strong>
              <span>Vineeth Sreenivasan (&ldquo;Achante Sundari&rdquo;), Najim Arshad (&ldquo;Eriyum Thanthikalil&rdquo;), Nithya Mammen (&ldquo;Pranayardramam&rdquo;), Alamgir Khan (&ldquo;Phir Chauk&rdquo;).</span>
            </div>
            <div class="stat-box">
              <strong style="font-size:1.3rem;">International Musicians</strong>
              <span>Wojtek (Poland &ndash; Rap), Rajat Prasanna (Bansuri), Hector Ruano (Venezuela &ndash; Bass Guitar), Manuel Trabucco (Italy &ndash; Saxophone), Matthew Brett (Turkey &ndash; Electric Guitar).</span>
            </div>
            <div class="stat-box">
              <strong style="font-size:1.3rem;">Lyricists</strong>
              <span>Saan S, Sajeev Sarathie, Dr. Gokul Balaji, Vasanth, Surya Prakasah, Kabir.</span>
            </div>
            <div class="stat-box">
              <strong style="font-size:1.3rem;">Audio Engineering</strong>
              <span>Sound Engineers: P G Ragesh, S.K. Balachandran, Krishna Raaj, Nishanth B T, Midhun Manoj, Nandha Gopan, Akshay Kakkoth. Mixing &amp; Mastering: Roshan Sebastian.</span>
            </div>
          </div>
          <p class="text-muted" style="font-size:0.84rem;"><em>Credit note: Only officially released and poster-verified compositions and collaborators are listed above.</em></p>
          <div class="btn-group">
            <a href="https://music.apple.com/us/artist/jibin-george-sebastian/1464146686" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Explore Released Tracks &rarr;</a>
            <a href="music-film.html" class="btn btn-outline">Full Portfolio</a>
          </div>
        </div>
      </div>
    </section>
    """

    return [
        ("project-unbridled.html", "Unbridled (2017) — Jibin George Sebastian", "Spotlight on 'Sometimes I Can't Relate' from the Hollywood film Unbridled.", unbridled),
        ("project-rakshapurushan.html", "Rakshapurushan (2019) — Jibin George Sebastian", "Verified composer and lyricist credits for Rakshapurushan.", raksha),
        ("project-beat-of-indian-youth.html", "Beat of Indian Youth — Jibin George Sebastian", "Storytelling showcase of Beat of Indian Youth, Dr. Kalam's poems, and Limca Book of Records 2015.", boiy),
        ("project-poradidam-juta-haunsla.html", "Poradidam & Juta Haunsla — Jibin George Sebastian", "Multilingual COVID-19 resilience project featured in The Times of India.", poradidam),
        ("project-elza.html", "Elza — Jibin George Sebastian", "Film music showcase for Elza with verified poster credits and international collaborators.", elza),
    ]


def build_awards() -> str:
    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Awards</span></div>
        <span class="eyebrow">Honors &amp; Verification</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Awards &amp; Recognition</h1>
        <p class="section-sub" style="margin-top:1rem;">Documented national and international recognitions, presented without synthetic trophies or unverified claims.</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="awards-grid" style="margin-bottom:3rem;">
          {render_award_cards()}
        </div>

        <div class="spotlight-panel reveal">
          <div>
            <span class="eyebrow">Evidence &amp; Archive Policy</span>
            <h2 class="section-heading" style="margin:0.65rem 0;">Original Certificates &amp; Official Citations</h2>
            <p class="text-muted">In accordance with strict editorial verification standards, no artificial award logos or recreated certificates are displayed. Original scanned certificates and official festival/Limca documentation can be uploaded directly via the WordPress Awards Manager once approved for publication.</p>
          </div>
          <div class="stat-grid">
            <div class="stat-box"><strong>3</strong><span>Documented Honors</span></div>
            <div class="stat-box"><strong>2013&ndash;2017</strong><span>Award Timeline</span></div>
          </div>
        </div>
      </div>
    </section>
    """
    return render_page("awards.html", "Awards & Recognition — Jibin George Sebastian", "All India Fame Music Award 2013, Limca Book of Records 2015, and US Christian Film Festival 2017.", body)


def build_media() -> str:
    body = """
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Media &amp; TEDx</span></div>
        <span class="eyebrow">Speaking &amp; Press Coverage</span>
        <h1 class="display-title" style="margin-top:0.75rem;">TEDx &amp; Media Appearances</h1>
        <p class="section-sub" style="margin-top:1rem;">Featured talk at TEDxSubhashPark alongside verified articles in The New Indian Express and The Times of India.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="cards-grid-2" style="align-items:start;margin-bottom:3rem;">
          <div class="reveal" style="display:grid;gap:1.25rem;">
            <div class="video-facade" data-youtube-id="VRqV1li4i3U" data-video-title="From Kochi to Hollywood | Jibin George Sebastian | TEDxSubhashPark" tabindex="0" role="button" aria-label="Load TEDxSubhashPark video">
              <div class="play-circle" aria-hidden="true"><svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><polygon points="8,5 19,12 8,19"/></svg></div>
              <div>
                <div style="font-size:0.75rem;letter-spacing:0.16em;text-transform:uppercase;color:var(--gold);margin-bottom:0.35rem;">TEDxSubhashPark</div>
                <h2 style="font-size:1.55rem;">From Kochi to Hollywood | Jibin George Sebastian</h2>
                <p class="text-muted" style="font-size:0.86rem;margin-top:0.35rem;">Click to play official TEDx Talks YouTube video.</p>
              </div>
            </div>
            <div class="btn-group">
              <a href="https://www.youtube.com/watch?v=VRqV1li4i3U" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Watch on YouTube &rarr;</a>
              <a href="https://www.ted.com/talks/jibin_george_sebastian_from_kochi_to_hollywood" target="_blank" rel="noopener noreferrer" class="btn btn-outline">View on TED.com &rarr;</a>
            </div>
          </div>

          <div class="editorial-card reveal">
            <img src="assets/images/tedx-stage.webp" alt="Jibin George Sebastian presenting on the TEDxSubhashPark stage" style="width:100%;aspect-ratio:466/357;object-fit:cover;" />
            <div class="card-body">
              <div class="card-meta">TEDxSubhashPark &middot; Key Subjects</div>
              <h3 class="card-title">Purpose, Entrepreneurship &amp; Crossing Borders</h3>
              <p class="card-text">In &ldquo;From Kochi to Hollywood,&rdquo; Jibin reflects on asking himself a defining question about life purpose, launching 20DB Productions LLP, coordinating Beat of Indian Youth, and earning a Hollywood music credit on Unbridled.</p>
              <p class="text-muted" style="font-size:0.8rem;">Wikimedia Commons reference: <a href="https://commons.wikimedia.org/wiki/File:Jibin_George_Sebastian_TEDx.png" target="_blank" rel="noopener noreferrer" class="text-gold">File:Jibin_George_Sebastian_TEDx.png (CC BY-SA 4.0)</a>.</p>
            </div>
          </div>
        </div>

        <div class="section-header reveal">
          <span class="eyebrow">Press Archive</span>
          <h2 class="section-heading">Documented Newspaper Coverage</h2>
        </div>

        <div class="cards-grid-2">
          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta">The New Indian Express &middot; 30 January 2013</div>
              <h3 class="card-title">Tracking a Youthful Beat</h3>
              <p class="card-text">Feature coverage from Kochi documenting the multilingual Beat of Indian Youth album and its nationwide creative collaboration.</p>
              <a href="https://www.newindianexpress.com/cities/kochi/2013/Jan/30/tracking-a-youthful-beat-445791.html" target="_blank" rel="noopener noreferrer" class="btn-link">Article Link &rarr;</a>
            </div>
          </article>

          <article class="editorial-card reveal">
            <div class="card-body">
              <div class="card-meta">The Times of India &middot; 25 July 2020</div>
              <h3 class="card-title">Composer Jibin George Sebastian Comes Up With Multilingual Project</h3>
              <p class="card-text">Entertainment feature highlighting Poradidam (Malayalam), Juta Haunsla (Hindi), and four additional language adaptations during COVID-19.</p>
              <a href="https://timesofindia.indiatimes.com/entertainment/malayalam/music/composer-jibin-george-sebastian-comes-up-with-multilingual-project/articleshow/77162670.cms" target="_blank" rel="noopener noreferrer" class="btn-link">Read on Times of India &rarr;</a>
            </div>
          </article>
        </div>
      </div>
    </section>
    """
    return render_page("media.html", "TEDx & Media — Jibin George Sebastian", "TEDxSubhashPark talk and documented press coverage in New Indian Express and Times of India.", body)


def build_journal() -> str:
    cards_html, tpls_html = render_journal_cards(limit=None)
    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Journal</span></div>
        <span class="eyebrow">Editorial Blog &amp; Insights</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Journal &amp; Insights</h1>
        <p class="section-sub" style="margin-top:1rem;">Essays and case studies covering entrepreneurship, business leadership, music composition, film, technology, and global collaborations—managed via WordPress Posts without fabricated quotations.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="filter-bar" data-filter-group="journal-grid" role="group" aria-label="Filter journal categories">
          <button class="filter-btn active" type="button" data-filter="all" aria-pressed="true">All Topics</button>
          <button class="filter-btn" type="button" data-filter="entrepreneurship" aria-pressed="false">Entrepreneurship</button>
          <button class="filter-btn" type="button" data-filter="business" aria-pressed="false">Business Leadership</button>
          <button class="filter-btn" type="button" data-filter="music" aria-pressed="false">Music Composition</button>
          <button class="filter-btn" type="button" data-filter="film" aria-pressed="false">Film &amp; Entertainment</button>
          <button class="filter-btn" type="button" data-filter="technology" aria-pressed="false">Technology &amp; Innovation</button>
          <button class="filter-btn" type="button" data-filter="collaborations" aria-pressed="false">Collaborations</button>
        </div>

        <div id="journal-grid" class="cards-grid-3">
          {cards_html}
        </div>
      </div>
    </section>
    {tpls_html}
    {ARTICLE_MODAL_HTML}
    """
    return render_page("journal.html", "Journal & Insights — Jibin George Sebastian", "Editorial perspectives on entrepreneurship, music composition, film, technology, and collaborations.", body)


def build_contact() -> str:
    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Contact</span></div>
        <span class="eyebrow">Enquiries &amp; Collaborations</span>
        <h1 class="display-title" style="margin-top:0.75rem;">Contact &amp; Collaboration</h1>
        <p class="section-sub" style="margin-top:1rem;">Direct professional channel for business partnerships, music scoring, film production, speaking invitations, and press interviews.</p>
      </div>
    </section>

    <section class="section">
      <div class="container" style="display:grid;grid-template-columns:1.25fr 0.75fr;gap:2.5rem;align-items:start;">
        <div class="form-panel reveal">
          <h2 class="section-heading" style="font-size:2rem;margin-bottom:0.5rem;">Send an Enquiry</h2>
          <p class="text-muted" style="margin-bottom:1.75rem;font-size:0.92rem;">Protected with field validation and automated anti-spam screening. Personal phone numbers are intentionally excluded for privacy.</p>

          <form id="jgs-contact-form" novalidate>
            <div style="position:absolute;left:-9999px;" aria-hidden="true">
              <label for="website_url">Leave blank</label>
              <input type="text" id="website_url" name="website_url" tabindex="-1" autocomplete="off" />
            </div>

            <div class="form-grid">
              <div class="form-group">
                <label for="enquiry-name">Full Name *</label>
                <input id="enquiry-name" name="name" type="text" class="form-control" required placeholder="Your full name" />
              </div>

              <div class="form-group">
                <label for="enquiry-email">Email Address *</label>
                <input id="enquiry-email" name="email" type="email" class="form-control" required placeholder="name@organization.com" />
              </div>

              <div class="form-group">
                <label for="enquiry-org">Organization / Production House</label>
                <input id="enquiry-org" name="organization" type="text" class="form-control" placeholder="Company, studio, or institution" />
              </div>

              <div class="form-group">
                <label for="enquiry-category">Enquiry Category *</label>
                <select id="enquiry-category" name="category" class="form-control" required>
                  <option value="">Select a category</option>
                  <option value="Business enquiries">Business enquiries</option>
                  <option value="Music composition">Music composition</option>
                  <option value="Film and media">Film and media</option>
                  <option value="Partnerships">Partnerships</option>
                  <option value="Speaking engagements">Speaking engagements</option>
                  <option value="Interviews">Interviews</option>
                  <option value="General enquiries">General enquiries</option>
                </select>
              </div>

              <div class="form-group full">
                <label for="enquiry-message">Project / Enquiry Details *</label>
                <textarea id="enquiry-message" name="message" rows="5" class="form-control" required placeholder="Please share context, timelines, and key details..."></textarea>
              </div>

              <div class="form-group full" style="flex-direction:row;align-items:center;gap:0.75rem;">
                <input id="enquiry-consent" type="checkbox" required style="width:18px;height:18px;accent-color:var(--gold);" />
                <label for="enquiry-consent" style="text-transform:none;letter-spacing:0;color:var(--text-secondary);font-weight:400;">I confirm this enquiry is genuine and consent to response correspondence.</label>
              </div>
            </div>

            <div style="margin-top:1.5rem;">
              <button type="submit" class="btn btn-primary">Submit Enquiry &rarr;</button>
            </div>
            <div id="form-feedback" class="form-feedback" role="status" aria-live="polite"></div>
          </form>
        </div>

        <aside style="display:grid;gap:1.25rem;">
          <div class="stat-box reveal">
            <span class="badge" style="margin-bottom:0.65rem;">Verified Business Contact</span>
            <strong style="font-size:1.4rem;">eBrands Global Services</strong>
            <span style="display:block;margin-top:0.5rem;">Email: <a href="mailto:info@ebrands.in" class="text-gold">info@ebrands.in</a><br />Website: <a href="https://www.ebrands.in/" target="_blank" rel="noopener noreferrer" class="text-gold">https://www.ebrands.in/</a><br />Office: Ernakulam, Kochi, Kerala &ndash; 682018</span>
          </div>

          <div class="stat-box reveal">
            <span class="badge badge-neutral" style="margin-bottom:0.65rem;">Official Platforms</span>
            <ul style="list-style:none;display:grid;gap:0.55rem;font-size:0.9rem;color:var(--text-secondary);">
              <li><a href="{SOCIAL_LINKS['linkedin']}" target="_blank" rel="noopener noreferrer" class="text-gold">LinkedIn &rarr;</a></li>
              <li><a href="{SOCIAL_LINKS['instagram']}" target="_blank" rel="noopener noreferrer" class="text-gold">Instagram (@jibingeorgesebastian) &rarr;</a></li>
              <li><a href="{SOCIAL_LINKS['imdb']}" target="_blank" rel="noopener noreferrer" class="text-gold">IMDb (nm7735708) &rarr;</a></li>
              <li><a href="{SOCIAL_LINKS['apple']}" target="_blank" rel="noopener noreferrer" class="text-gold">Apple Music Artist Profile &rarr;</a></li>
              <li><a href="{SOCIAL_LINKS['ted']}" target="_blank" rel="noopener noreferrer" class="text-gold">TED Talk &rarr;</a></li>
              <li><a href="http://www.20db.in/" target="_blank" rel="noopener noreferrer" class="text-gold">20DB Productions LLP &rarr;</a></li>
              <li><a href="http://www.beatofindianyouth.in" target="_blank" rel="noopener noreferrer" class="text-gold">Beat of Indian Youth &rarr;</a></li>
            </ul>
          </div>
        </aside>
      </div>
    </section>
    """
    return render_page("contact.html", "Contact — Jibin George Sebastian", "Secure enquiry form and verified business contact details for Jibin George Sebastian.", body)


def main():
    os.makedirs(WEB_DIR, exist_ok=True)
    pages = [
        ("index.html", build_home()),
        ("about.html", build_about()),
        ("business.html", build_business()),
        ("music-film.html", build_music_film()),
        ("projects.html", build_projects_hub()),
        ("awards.html", build_awards()),
        ("media.html", build_media()),
        ("journal.html", build_journal()),
        ("contact.html", build_contact()),
    ]
    for filename, title, desc, content in build_project_spotlights():
        pages.append((filename, render_page(filename, title, desc, content)))

    for fname, html_str in pages:
        out = os.path.join(WEB_DIR, fname)
        with open(out, "w", encoding="utf-8") as f:
            f.write(html_str)
    print(f"Built {len(pages)} HTML pages in {WEB_DIR}")


if __name__ == "__main__":
    main()
