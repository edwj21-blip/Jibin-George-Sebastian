<?php
/**
 * Template Name: JGS Awards & Recognition
 *
 * @package jgs-official
 */
get_header();
?>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Honors &amp; Verification</span>
    <h1 class="display-title" style="margin-top:0.75rem;"><?php the_title(); ?></h1>
  </div>
</section>
<section class="section">
  <div class="container awards-grid">
    <?php
    $q = new WP_Query( array( 'post_type' => 'jgs_award', 'posts_per_page' => -1 ) );
    while ( $q->have_posts() ) : $q->the_post();
        $year    = get_post_meta( get_the_ID(), '_jgs_award_year', true );
        $cat     = get_post_meta( get_the_ID(), '_jgs_award_category', true );
        $project = get_post_meta( get_the_ID(), '_jgs_award_project', true );
        $status  = get_post_meta( get_the_ID(), '_jgs_award_status', true );
        ?>
        <article class="award-card">
          <div class="award-year"><?php echo esc_html( $year ); ?></div>
          <h2 style="font-size:1.4rem;"><?php the_title(); ?></h2>
          <p style="font-size:0.88rem;color:var(--gold);"><?php echo esc_html( $cat ); ?></p>
          <p class="text-muted" style="font-size:0.88rem;"><strong>Project:</strong> <?php echo esc_html( $project ); ?></p>
          <div class="text-muted" style="font-size:0.84rem;"><?php the_content(); ?></div>
          <?php if ( $status ) : ?><span class="badge badge-neutral"><?php echo esc_html( $status ); ?></span><?php endif; ?>
        </article>
    <?php endwhile; wp_reset_postdata(); ?>
  </div>
</section>
<?php get_footer();
