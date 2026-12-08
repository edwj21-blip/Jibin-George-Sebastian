<?php
/**
 * Template Name: JGS Music & Film Portfolio
 *
 * @package jgs-official
 */
get_header();
?>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Discography &amp; Filmography</span>
    <h1 class="display-title" style="margin-top:0.75rem;"><?php the_title(); ?></h1>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="filter-bar" data-filter-group="wp-discography-grid" role="group">
      <button class="filter-btn active" type="button" data-filter="all">All Releases</button>
      <button class="filter-btn" type="button" data-filter="film">Film Projects</button>
      <button class="filter-btn" type="button" data-filter="multilingual">Multilingual</button>
      <button class="filter-btn" type="button" data-filter="independent">Independent</button>
    </div>
    <div id="wp-discography-grid" class="cards-grid-3">
      <?php
      $q = new WP_Query( array( 'post_type' => 'jgs_release', 'posts_per_page' => -1 ) );
      while ( $q->have_posts() ) : $q->the_post();
          $year  = get_post_meta( get_the_ID(), '_jgs_year', true );
          $cat   = get_post_meta( get_the_ID(), '_jgs_category', true );
          $role  = get_post_meta( get_the_ID(), '_jgs_role', true );
          $col   = get_post_meta( get_the_ID(), '_jgs_collaborators', true );
          $url   = get_post_meta( get_the_ID(), '_jgs_official_url', true );
          ?>
          <article class="editorial-card" data-category="<?php echo esc_attr( $cat ); ?>">
            <?php if ( has_post_thumbnail() ) : ?>
              <div class="card-media poster-ratio"><?php the_post_thumbnail( 'medium_large', array( 'loading' => 'lazy' ) ); ?></div>
            <?php endif; ?>
            <div class="card-body">
              <div class="card-meta"><span><?php echo esc_html( $year ); ?></span></div>
              <h2 class="card-title"><?php the_title(); ?></h2>
              <?php if ( $role ) : ?><p style="font-size:0.84rem;color:var(--gold);">Role: <?php echo esc_html( $role ); ?></p><?php endif; ?>
              <div class="card-text"><?php the_excerpt(); ?></div>
              <?php if ( $col ) : ?><p style="font-size:0.8rem;color:var(--text-muted);"><strong>Collaborators:</strong> <?php echo esc_html( $col ); ?></p><?php endif; ?>
              <?php if ( $url ) : ?><a href="<?php echo esc_url( $url ); ?>" target="_blank" rel="noopener noreferrer" class="btn-link">Official Link &rarr;</a><?php endif; ?>
            </div>
          </article>
      <?php endwhile; wp_reset_postdata(); ?>
    </div>
  </div>
</section>
<?php get_footer();
