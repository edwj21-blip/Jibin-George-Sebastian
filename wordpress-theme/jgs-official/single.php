<?php
/**
 * Single Journal Post Template.
 *
 * @package jgs-official
 */
get_header();
while ( have_posts() ) :
    the_post();
    ?>
    <section class="page-hero">
      <div class="container">
        <div class="card-meta" style="margin-bottom:0.75rem;"><?php the_category( ' · ' ); ?> &middot; <?php echo esc_html( get_the_date() ); ?></div>
        <h1 class="display-title"><?php the_title(); ?></h1>
      </div>
    </section>
    <section class="section">
      <div class="container" style="max-width:820px;">
        <article class="entry-content" style="display:grid;gap:1.25rem;color:var(--text-secondary);">
          <?php the_content(); ?>
        </article>
      </div>
    </section>
<?php endwhile;
get_footer();
