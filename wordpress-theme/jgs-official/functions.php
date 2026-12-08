<?php
/**
 * JGS Official Editorial functions and definitions.
 *
 * @package jgs-official
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

define( 'JGS_THEME_VERSION', '1.0.0' );

require_once get_template_directory() . '/inc/customizer.php';
require_once get_template_directory() . '/inc/cpt-portfolio.php';
require_once get_template_directory() . '/inc/contact-handler.php';

/**
 * Set up theme defaults, Elementor compatibility, and menus.
 */
function jgs_theme_setup() {
    add_theme_support( 'title-tag' );
    add_theme_support( 'post-thumbnails' );
    add_theme_support( 'custom-logo', array(
        'height'      => 120,
        'width'       => 320,
        'flex-height' => true,
        'flex-width'  => true,
    ) );
    add_theme_support( 'html5', array(
        'search-form',
        'comment-form',
        'comment-list',
        'gallery',
        'caption',
        'style',
        'script',
    ) );

    // Elementor & wide Gutenberg block support.
    add_theme_support( 'align-wide' );
    add_theme_support( 'elementor-default-colors' );

    register_nav_menus( array(
        'primary' => esc_html__( 'Primary Header Navigation', 'jgs-official' ),
        'footer'  => esc_html__( 'Footer Navigation', 'jgs-official' ),
    ) );
}
add_action( 'after_setup_theme', 'jgs_theme_setup' );

/**
 * Enqueue Google Fonts, stylesheet, and progressive JS.
 */
function jgs_enqueue_assets() {
    wp_enqueue_style(
        'jgs-google-fonts',
        'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Manrope:wght@300;400;500;600;700&display=swap',
        array(),
        null
    );

    wp_enqueue_style(
        'jgs-editorial-style',
        get_template_directory_uri() . '/assets/css/styles.css',
        array( 'jgs-google-fonts' ),
        JGS_THEME_VERSION
    );

    wp_enqueue_style(
        'jgs-theme-root',
        get_stylesheet_uri(),
        array( 'jgs-editorial-style' ),
        JGS_THEME_VERSION
    );

    wp_enqueue_script(
        'jgs-site-js',
        get_template_directory_uri() . '/assets/js/site.js',
        array(),
        JGS_THEME_VERSION,
        true
    );
}
add_action( 'wp_enqueue_scripts', 'jgs_enqueue_assets' );

/**
 * Allow WebP uploads and enforce lazy loading on content images.
 */
add_filter( 'upload_mimes', function ( $mimes ) {
    $mimes['webp'] = 'image/webp';
    return $mimes;
} );

/**
 * Register Elementor theme locations if Elementor Pro is active.
 */
add_action( 'elementor/theme/register_locations', function ( $elementor_theme_manager ) {
    $elementor_theme_manager->register_location( 'header' );
    $elementor_theme_manager->register_location( 'footer' );
} );

/**
 * Output Open Graph and basic SEO metadata when no dedicated SEO plugin handles it.
 */
function jgs_output_seo_meta() {
    if ( defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' ) ) {
        return;
    }
    $title = wp_get_document_title();
    $desc  = is_singular() && has_excerpt()
        ? wp_strip_all_tags( get_the_excerpt() )
        : get_theme_mod( 'jgs_hero_intro', 'Bringing together business, technology and music through a journey driven by creativity, ambition and innovation.' );
    $url   = is_singular() ? get_permalink() : home_url( '/' );
    ?>
    <meta name="description" content="<?php echo esc_attr( $desc ); ?>" />
    <meta property="og:type" content="<?php echo is_single() ? 'article' : 'website'; ?>" />
    <meta property="og:title" content="<?php echo esc_attr( $title ); ?>" />
    <meta property="og:description" content="<?php echo esc_attr( $desc ); ?>" />
    <meta property="og:url" content="<?php echo esc_url( $url ); ?>" />
    <meta property="og:site_name" content="<?php echo esc_attr( get_bloginfo( 'name' ) ); ?>" />
    <meta name="twitter:card" content="summary_large_image" />
    <?php
}
add_action( 'wp_head', 'jgs_output_seo_meta', 5 );

/**
 * Helper to render portrait frame (uses uploaded Customizer image or authentic placeholder).
 */
function jgs_render_portrait( $slot = 'hero' ) {
    $img_base = get_template_directory_uri() . '/assets/images/';
    if ( 'hero' === $slot ) {
        $img_id = absint( get_theme_mod( 'jgs_hero_portrait_id', 0 ) );
        echo '<div class="portrait-editorial hero-blend">';
        if ( $img_id ) {
            echo wp_get_attachment_image( $img_id, 'large', false, array(
                'loading' => 'eager',
                'alt'     => 'Jibin George Sebastian wearing a black suit and pink shirt',
            ) );
        } else {
            echo '<img src="' . esc_url( $img_base . 'hero-portrait-rgba.webp' ) . '" alt="Jibin George Sebastian wearing a black suit and pink shirt" width="470" height="618" loading="eager" />';
        }
        echo '</div>';
        return;
    }

    $bw_id = absint( get_theme_mod( 'jgs_about_portrait_id', 0 ) );
    echo '<div class="portrait-editorial about-blend">';
    if ( $bw_id ) {
        echo wp_get_attachment_image( $bw_id, 'large', false, array(
            'loading' => 'lazy',
            'alt'     => 'Black-and-white editorial portrait of Jibin George Sebastian in a dark suit',
        ) );
    } else {
        echo '<img src="' . esc_url( $img_base . 'about-portrait-bw-rgba.webp' ) . '" alt="Black-and-white editorial portrait of Jibin George Sebastian in a dark suit" width="448" height="618" loading="lazy" />';
    }
    echo '</div>';
}
