<?php
/**
 * Homepage Template (13-Section Executive Editorial Journey).
 * Supports Elementor override when edited with Elementor, or renders structured CPT + Customizer layout.
 *
 * @package jgs-official
 */

get_header();

if ( defined( 'ELEMENTOR_VERSION' ) && \Elementor\Plugin::$instance->documents->get( get_the_ID() )->is_built_with_elementor() ) {
    while ( have_posts() ) {
        the_post();
        the_content();
    }
    get_footer();
    return;
}

$kicker     = get_theme_mod( 'jgs_hero_kicker', 'ENTREPRENEUR. BUSINESS LEADER. MUSIC COMPOSER. CREATIVE PROFESSIONAL.' );
$hero_intro = get_theme_mod( 'jgs_hero_intro', 'Bringing together business, technology and music through a journey driven by creativity, ambition and innovation.' );
$about_lead = get_theme_mod( 'jgs_about_intro', 'Jibin George Sebastian is an entrepreneur and creative professional whose journey connects business, technology, music composition and entertainment.' );
$img_base   = get_template_directory_uri() . '/assets/images/';
?>

<section class="hero" aria-label="Executive introduction">
  <div class="container hero-grid" style="position:relative;z-index:2;">
    <div class="hero-copy reveal visible">
      <div class="hero-kicker"><?php echo esc_html( $kicker ); ?></div>
      <hr class="hero-kicker-rule" />
      <h1 class="display-title hero-title"><span>Jibin George</span><span class="surname">Sebastian</span></h1>
      <p class="hero-lead">&ldquo;<?php echo esc_html( $hero_intro ); ?>&rdquo;</p>
      <div class="btn-group">
        <a href="#about" class="btn btn-primary">Explore My Journey &rarr;</a>
        <a href="#featured-works" class="btn btn-outline">Discover My Work &#9654;</a>
      </div>
      <a href="#intro-strip" class="scroll-indicator"><span class="scroll-mouse" aria-hidden="true"></span><span>Scroll Down</span></a>
    </div>
    <div class="reveal visible" style="align-self:end;"><?php jgs_render_portrait( 'hero' ); ?></div>
  </div>
  <svg class="hero-gold-ribbon" viewBox="0 0 680 95" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
    <defs>
      <linearGradient id="wpHeroRibbonGrad" x1="0" y1="95" x2="680" y2="10" gradientUnits="userSpaceOnUse">
        <stop offset="0%" stop-color="#A88B52" stop-opacity="0" />
        <stop offset="40%" stop-color="#D6B779" stop-opacity="0.88" />
        <stop offset="100%" stop-color="#A88B52" stop-opacity="0.95" />
      </linearGradient>
    </defs>
    <path d="M90 95 C290 84, 485 52, 680 4 L680 28 C490 72, 305 92, 160 95 Z" fill="url(#wpHeroRibbonGrad)" />
  </svg>
</section>

<section id="intro-strip" class="intro-strip">
  <div class="container intro-strip-grid">
    <div class="intro-metric"><strong>2013 &ndash; Present</strong><span>Director &mdash; eBrands Global Services</span></div>
    <div class="intro-metric"><strong>Kochi to Hollywood</strong><span>TEDxSubhashPark Speaker &amp; Composer</span></div>
    <div class="intro-metric"><strong>13 Songs &middot; 9 Languages</strong><span>Beat of Indian Youth (Limca 2015)</span></div>
    <div class="intro-metric"><strong>10+ Major Releases</strong><span>Film &amp; Independent Works</span></div>
  </div>
</section>

<section id="about" class="section about-editorial-section">
  <div class="container about-grid">
    <div class="reveal"><?php jgs_render_portrait( 'about' ); ?></div>
    <div class="reveal">
      <span class="eyebrow">About Jibin</span>
      <h2 class="section-heading" style="margin:0.75rem 0 1.25rem;">A Creative Leader with a Global Vision</h2>
      <p class="text-muted" style="margin-bottom:1.5rem;"><?php echo esc_html( $about_lead ); ?></p>
      <a href="<?php echo esc_url( home_url( '/about/' ) ); ?>" class="btn-link">Know More About Me &rarr;</a>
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

<section id="featured-works" class="section">
  <div class="container">
    <div class="section-header reveal">
      <span class="eyebrow">Featured Works</span>
      <h2 class="section-heading">Music. Film. Creative Projects.</h2>
    </div>
    <div class="cards-grid-3">
      <?php
      $releases = new WP_Query( array( 'post_type' => 'jgs_release', 'posts_per_page' => 6 ) );
      if ( $releases->have_posts() ) :
          while ( $releases->have_posts() ) : $releases->the_post();
              $year = get_post_meta( get_the_ID(), '_jgs_year', true );
              $role = get_post_meta( get_the_ID(), '_jgs_role', true );
              $url  = get_post_meta( get_the_ID(), '_jgs_official_url', true );
              ?>
              <article class="editorial-card reveal">
                <?php if ( has_post_thumbnail() ) : ?>
                  <div class="card-media poster-ratio"><?php the_post_thumbnail( 'medium_large', array( 'loading' => 'lazy' ) ); ?></div>
                <?php endif; ?>
                <div class="card-body">
                  <div class="card-meta"><span><?php echo esc_html( $year ); ?></span></div>
                  <h3 class="card-title"><?php the_title(); ?></h3>
                  <?php if ( $role ) : ?><p style="font-size:0.82rem;color:var(--gold);"><?php echo esc_html( $role ); ?></p><?php endif; ?>
                  <div class="card-text"><?php the_excerpt(); ?></div>
                  <?php if ( $url ) : ?><a href="<?php echo esc_url( $url ); ?>" target="_blank" rel="noopener noreferrer" class="btn-link">Official Link &rarr;</a><?php endif; ?>
                </div>
              </article>
          <?php endwhile;
          wp_reset_postdata();
      else :
          ?>
          <article class="editorial-card reveal">
            <div class="card-media poster-ratio"><img src="<?php echo esc_url( $img_base . 'poster-unbridled.webp' ); ?>" alt="Unbridled poster" loading="lazy" /></div>
            <div class="card-body"><div class="card-meta">2017 &middot; Composer (Original Song)</div><h3 class="card-title">Unbridled</h3><p class="card-text">Original song &ldquo;Sometimes I Can&rsquo;t Relate.&rdquo;</p></div>
          </article>
          <article class="editorial-card reveal">
            <div class="card-media poster-ratio"><img src="<?php echo esc_url( $img_base . 'poster-rakshapurushan.webp' ); ?>" alt="Rakshapurushan poster" loading="lazy" /></div>
            <div class="card-body"><div class="card-meta">2019 &middot; Composer &amp; Lyricist</div><h3 class="card-title">Rakshapurushan</h3><p class="card-text">&ldquo;Parayu Engu Nee&rdquo; &amp; &ldquo;Pranayam En Kanavil.&rdquo;</p></div>
          </article>
          <article class="editorial-card reveal">
            <div class="card-media poster-ratio"><img src="<?php echo esc_url( $img_base . 'poster-elza.webp' ); ?>" alt="Elza poster" loading="lazy" /></div>
            <div class="card-body"><div class="card-meta">2022&ndash;2023 &middot; Music Composer</div><h3 class="card-title">Elza</h3><p class="card-text">Multilingual musical film directed by Saan.</p></div>
          </article>
      <?php endif; ?>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-header reveal"><span class="eyebrow">Speaking &amp; Press</span><h2 class="section-heading">TEDxSubhashPark &amp; Media</h2></div>
    <div class="cards-grid-2">
      <div class="video-facade" data-youtube-id="VRqV1li4i3U" data-video-title="From Kochi to Hollywood | Jibin George Sebastian" tabindex="0" role="button">
        <div class="play-circle" aria-hidden="true">&#9654;</div>
        <h3 style="font-size:1.4rem;">From Kochi to Hollywood | Jibin George Sebastian</h3>
      </div>
      <div class="editorial-card">
        <img src="<?php echo esc_url( $img_base . 'tedx-stage.webp' ); ?>" alt="Jibin George Sebastian at TEDx" loading="lazy" />
        <div class="card-body"><h3 class="card-title">TEDxSubhashPark Stage</h3><p class="card-text">Official TEDx presentation sharing the journey from Kochi entrepreneurship to international cinema.</p></div>
      </div>
    </div>
  </div>
</section>

<?php
get_footer();
