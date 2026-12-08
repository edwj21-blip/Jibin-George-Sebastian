<?php
/**
 * Standard Page Template (supports Elementor & Gutenberg cleanly).
 *
 * @package jgs-official
 */
get_header();
while ( have_posts() ) :
    the_post();
    ?>
    <section class="page-hero">
      <div class="container">
        <h1 class="display-title"><?php the_title(); ?></h1>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <?php the_content(); ?>
      </div>
    </section>
<?php endwhile;
get_footer();
