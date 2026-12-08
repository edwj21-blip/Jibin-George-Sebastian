<?php
/**
 * Archive / Fallback Index Template.
 *
 * @package jgs-official
 */
get_header();
?>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Editorial Archive</span>
    <h1 class="display-title" style="margin-top:0.75rem;"><?php echo is_home() ? 'Journal &amp; Insights' : get_the_archive_title(); ?></h1>
  </div>
</section>
<section class="section">
  <div class="container cards-grid-3">
    <?php if ( have_posts() ) : while ( have_posts() ) : the_post(); ?>
      <article class="editorial-card">
        <div class="card-body">
          <div class="card-meta"><?php echo esc_html( get_the_date() ); ?></div>
          <h2 class="card-title"><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2>
          <div class="card-text"><?php the_excerpt(); ?></div>
          <a href="<?php the_permalink(); ?>" class="btn-link">Read Article &rarr;</a>
        </div>
      </article>
    <?php endwhile; endif; ?>
  </div>
</section>
<?php get_footer();
