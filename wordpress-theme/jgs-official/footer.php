<?php
/**
 * Theme Footer Template.
 *
 * @package jgs-official
 */
?>
</main>

<?php if ( ! function_exists( 'elementor_theme_do_location' ) || ! elementor_theme_do_location( 'footer' ) ) : ?>
<section class="collab-banner" aria-label="Collaboration invitation">
  <div class="container">
    <span class="eyebrow eyebrow-centered">Collaboration &amp; Enquiries</span>
    <h2 class="section-heading" style="margin:0.85rem auto 1rem;max-width:720px;">Let&rsquo;s Create Something Meaningful Together</h2>
    <p class="section-sub" style="margin:0 auto 2rem;">Open to business leadership partnerships, original film scoring, musical collaborations, and international speaking engagements.</p>
    <a href="<?php echo esc_url( home_url( '/contact/' ) ); ?>" class="btn btn-primary">Get In Touch &rarr;</a>
  </div>
</section>

<footer class="site-footer" role="contentinfo">
  <div class="container">
    <div class="footer-top">
      <a href="<?php echo esc_url( home_url( '/' ) ); ?>" class="brand-mark">
        <span class="brand-monogram">JGS</span>
        <span class="brand-name">Jibin George<br />Sebastian</span>
      </a>
      <?php
      if ( has_nav_menu( 'footer' ) ) {
          wp_nav_menu( array(
              'theme_location' => 'footer',
              'container'      => false,
              'menu_class'     => 'footer-nav',
              'depth'          => 1,
          ) );
      }
      ?>
    </div>
    <div class="footer-bottom">
      <span>&copy; <?php echo esc_html( gmdate( 'Y' ) ); ?> <?php bloginfo( 'name' ); ?>. Official Personal Brand Website.</span>
      <span><a href="https://www.ebrands.in/" target="_blank" rel="noopener noreferrer" class="text-gold">eBrands.in</a> &middot; <a href="http://www.20db.in/" target="_blank" rel="noopener noreferrer" class="text-gold">20DB.in</a> &middot; <a href="http://www.beatofindianyouth.in" target="_blank" rel="noopener noreferrer" class="text-gold">Beat of Indian Youth</a></span>
    </div>
  </div>
</footer>
<?php endif; ?>

<?php wp_footer(); ?>
</body>
</html>
