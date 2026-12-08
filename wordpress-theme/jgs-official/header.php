<?php
/**
 * Theme Header Template.
 *
 * @package jgs-official
 */
?><!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
  <meta charset="<?php bloginfo( 'charset' ); ?>" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="sr-only" href="#main-content"><?php esc_html_e( 'Skip to main content', 'jgs-official' ); ?></a>

<?php
if ( ! function_exists( 'elementor_theme_do_location' ) || ! elementor_theme_do_location( 'header' ) ) :
    $yt = get_theme_mod( 'jgs_social_youtube', 'https://www.youtube.com/watch?v=VRqV1li4i3U' );
    $li = get_theme_mod( 'jgs_social_linkedin', 'https://in.linkedin.com/in/jibingeorgesebastian' );
    $ig = get_theme_mod( 'jgs_social_instagram', 'https://www.instagram.com/jibingeorgesebastian' );
    ?>
<header class="site-header" role="banner">
  <div class="container nav-inner">
    <a href="<?php echo esc_url( home_url( '/' ) ); ?>" class="brand-mark" aria-label="Jibin George Sebastian Home">
      <span class="brand-monogram">JGS</span>
      <span class="brand-name">Jibin George<br />Sebastian</span>
    </a>

    <nav aria-label="<?php esc_attr_e( 'Primary navigation', 'jgs-official' ); ?>">
      <?php
      if ( has_nav_menu( 'primary' ) ) {
          wp_nav_menu( array(
              'theme_location' => 'primary',
              'container'      => false,
              'menu_class'     => 'nav-links',
              'depth'          => 1,
          ) );
      } else {
          $default_pages = array(
              'Home'         => home_url( '/' ),
              'About'        => home_url( '/about/' ),
              'Business'     => home_url( '/business/' ),
              'Music & Film' => home_url( '/music-film/' ),
              'Projects'     => home_url( '/projects/' ),
              'Media'        => home_url( '/media/' ),
              'Awards'       => home_url( '/awards/' ),
              'Journal'      => home_url( '/journal/' ),
              'Contact'      => home_url( '/contact/' ),
          );
          echo '<ul class="nav-links">';
          foreach ( $default_pages as $label => $url ) {
              echo '<li><a href="' . esc_url( $url ) . '">' . esc_html( $label ) . '</a></li>';
          }
          echo '</ul>';
      }
      ?>
    </nav>

    <div class="nav-socials" aria-label="Social media">
      <?php if ( $yt ) : ?><a class="social-icon-link" href="<?php echo esc_url( $yt ); ?>" target="_blank" rel="noopener noreferrer" aria-label="YouTube">YT</a><?php endif; ?>
      <?php if ( $li ) : ?><a class="social-icon-link" href="<?php echo esc_url( $li ); ?>" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">in</a><?php endif; ?>
      <?php if ( $ig ) : ?><a class="social-icon-link" href="<?php echo esc_url( $ig ); ?>" target="_blank" rel="noopener noreferrer" aria-label="Instagram">IG</a><?php endif; ?>
      <a href="<?php echo esc_url( home_url( '/contact/' ) ); ?>" class="nav-connect-btn">Let&rsquo;s Connect &rarr;</a>
    </div>

    <button class="mobile-toggle" type="button" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="mobile-drawer">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" /></svg>
    </button>
  </div>
</header>

<div id="mobile-drawer" class="mobile-drawer" aria-label="Mobile navigation">
  <?php
  if ( has_nav_menu( 'primary' ) ) {
      wp_nav_menu( array(
          'theme_location' => 'primary',
          'container'      => false,
          'menu_class'     => 'mobile-nav-list',
          'depth'          => 1,
      ) );
  }
  ?>
</div>
<?php endif; ?>

<main id="main-content">
