<?php
/**
 * WordPress Customizer Settings for non-developer brand management.
 *
 * @package jgs-official
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

function jgs_customize_register( $wp_customize ) {
    $wp_customize->add_panel( 'jgs_brand_panel', array(
        'title'       => __( 'JGS Brand Settings', 'jgs-official' ),
        'description' => __( 'Manage portraits, biography, verified contact details, and social profiles without editing code.', 'jgs-official' ),
        'priority'    => 25,
    ) );

    // 1. Portraits & Hero Section
    $wp_customize->add_section( 'jgs_hero_section', array(
        'title' => __( 'Hero & Portraits (Image A / Image B)', 'jgs-official' ),
        'panel' => 'jgs_brand_panel',
    ) );

    $wp_customize->add_setting( 'jgs_hero_portrait_id', array( 'sanitize_callback' => 'absint' ) );
    $wp_customize->add_control( new WP_Customize_Media_Control( $wp_customize, 'jgs_hero_portrait_id', array(
        'label'     => __( 'Image A: Hero Colour Portrait (Black Suit & Pink Shirt)', 'jgs-official' ),
        'section'   => 'jgs_hero_section',
        'mime_type' => 'image',
    ) ) );

    $wp_customize->add_setting( 'jgs_about_portrait_id', array( 'sanitize_callback' => 'absint' ) );
    $wp_customize->add_control( new WP_Customize_Media_Control( $wp_customize, 'jgs_about_portrait_id', array(
        'label'     => __( 'Image B: About Black-and-White Portrait', 'jgs-official' ),
        'section'   => 'jgs_hero_section',
        'mime_type' => 'image',
    ) ) );

    $wp_customize->add_setting( 'jgs_hero_kicker', array(
        'default'           => 'ENTREPRENEUR. BUSINESS LEADER. MUSIC COMPOSER. CREATIVE PROFESSIONAL.',
        'sanitize_callback' => 'sanitize_text_field',
    ) );
    $wp_customize->add_control( 'jgs_hero_kicker', array(
        'label'   => __( 'Professional Designation Line', 'jgs-official' ),
        'section' => 'jgs_hero_section',
        'type'    => 'text',
    ) );

    $wp_customize->add_setting( 'jgs_hero_intro', array(
        'default'           => 'Bringing together business, technology and music through a journey driven by creativity, ambition and innovation.',
        'sanitize_callback' => 'sanitize_textarea_field',
    ) );
    $wp_customize->add_control( 'jgs_hero_intro', array(
        'label'   => __( 'Hero Introduction Statement', 'jgs-official' ),
        'section' => 'jgs_hero_section',
        'type'    => 'textarea',
    ) );

    // 2. Biography & Contact Section
    $wp_customize->add_section( 'jgs_bio_contact', array(
        'title' => __( 'Biography & Verified Contact', 'jgs-official' ),
        'panel' => 'jgs_brand_panel',
    ) );

    $wp_customize->add_setting( 'jgs_about_intro', array(
        'default'           => 'Jibin George Sebastian is an entrepreneur and creative professional whose journey connects business, technology, music composition and entertainment.',
        'sanitize_callback' => 'sanitize_textarea_field',
    ) );
    $wp_customize->add_control( 'jgs_about_intro', array(
        'label'   => __( 'About Lead Paragraph', 'jgs-official' ),
        'section' => 'jgs_bio_contact',
        'type'    => 'textarea',
    ) );

    $wp_customize->add_setting( 'jgs_contact_email', array(
        'default'           => 'info@ebrands.in',
        'sanitize_callback' => 'sanitize_email',
    ) );
    $wp_customize->add_control( 'jgs_contact_email', array(
        'label'   => __( 'Verified Business Contact Email', 'jgs-official' ),
        'section' => 'jgs_bio_contact',
        'type'    => 'email',
    ) );

    // 3. Verified Social Links
    $wp_customize->add_section( 'jgs_socials_section', array(
        'title' => __( 'Social & Platform Links', 'jgs-official' ),
        'panel' => 'jgs_brand_panel',
    ) );

    $social_defaults = array(
        'jgs_social_youtube'   => array( 'YouTube / TEDx URL', 'https://www.youtube.com/watch?v=VRqV1li4i3U' ),
        'jgs_social_linkedin'  => array( 'LinkedIn Profile URL', 'https://in.linkedin.com/in/jibingeorgesebastian' ),
        'jgs_social_instagram' => array( 'Instagram URL', 'https://www.instagram.com/jibingeorgesebastian' ),
        'jgs_social_imdb'      => array( 'IMDb Profile URL', 'https://www.imdb.com/name/nm7735708/' ),
        'jgs_social_apple'     => array( 'Apple Music URL', 'https://music.apple.com/us/artist/jibin-george-sebastian/1464146686' ),
        'jgs_social_ted'       => array( 'TED Talk URL', 'https://www.ted.com/talks/jibin_george_sebastian_from_kochi_to_hollywood' ),
    );

    foreach ( $social_defaults as $key => $cfg ) {
        $wp_customize->add_setting( $key, array(
            'default'           => $cfg[1],
            'sanitize_callback' => 'esc_url_raw',
        ) );
        $wp_customize->add_control( $key, array(
            'label'   => __( $cfg[0], 'jgs-official' ),
            'section' => 'jgs_socials_section',
            'type'    => 'url',
        ) );
    }
}
add_action( 'customize_register', 'jgs_customize_register' );
