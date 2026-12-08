<?php
/**
 * Custom Post Types & Admin Meta Boxes for Ventures, Music/Film Releases, Awards, Media & Enquiries.
 * Allows complete maintenance from WordPress Admin without touching code.
 *
 * @package jgs-official
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

function jgs_register_custom_post_types() {
    $types = array(
        'jgs_venture' => array(
            'label'     => __( 'Ventures', 'jgs-official' ),
            'singular'  => __( 'Venture', 'jgs-official' ),
            'menu_icon' => 'dashicons-building',
            'supports'  => array( 'title', 'editor', 'thumbnail', 'excerpt' ),
        ),
        'jgs_release' => array(
            'label'     => __( 'Music & Film', 'jgs-official' ),
            'singular'  => __( 'Release', 'jgs-official' ),
            'menu_icon' => 'dashicons-format-audio',
            'supports'  => array( 'title', 'editor', 'thumbnail', 'excerpt' ),
        ),
        'jgs_award'   => array(
            'label'     => __( 'Awards', 'jgs-official' ),
            'singular'  => __( 'Award', 'jgs-official' ),
            'menu_icon' => 'dashicons-awards',
            'supports'  => array( 'title', 'editor', 'thumbnail', 'excerpt' ),
        ),
        'jgs_media'   => array(
            'label'     => __( 'Media & TEDx', 'jgs-official' ),
            'singular'  => __( 'Media Item', 'jgs-official' ),
            'menu_icon' => 'dashicons-video-alt3',
            'supports'  => array( 'title', 'editor', 'thumbnail', 'excerpt' ),
        ),
    );

    foreach ( $types as $slug => $cfg ) {
        register_post_type( $slug, array(
            'labels'       => array(
                'name'          => $cfg['label'],
                'singular_name' => $cfg['singular'],
            ),
            'public'       => true,
            'has_archive'  => false,
            'show_in_rest' => true,
            'menu_icon'    => $cfg['menu_icon'],
            'supports'     => $cfg['supports'],
        ) );
    }

    // Private CPT for managing submitted contact enquiries in WP Admin.
    register_post_type( 'jgs_enquiry', array(
        'labels'       => array(
            'name'          => __( 'Enquiries', 'jgs-official' ),
            'singular_name' => __( 'Enquiry', 'jgs-official' ),
        ),
        'public'       => false,
        'show_ui'      => true,
        'menu_icon'    => 'dashicons-email-alt',
        'supports'     => array( 'title', 'editor' ),
        'capabilities' => array( 'create_posts' => 'do_not_allow' ),
        'map_meta_cap' => true,
    ) );
}
add_action( 'init', 'jgs_register_custom_post_types' );

/**
 * Add structured credit/metadata fields for Releases and Awards.
 */
function jgs_add_meta_boxes() {
    add_meta_box(
        'jgs_release_meta',
        __( 'Release & Credit Details', 'jgs-official' ),
        'jgs_render_release_meta_box',
        'jgs_release',
        'normal',
        'high'
    );

    add_meta_box(
        'jgs_award_meta',
        __( 'Award Verification Details', 'jgs-official' ),
        'jgs_render_award_meta_box',
        'jgs_award',
        'normal',
        'high'
    );
}
add_action( 'add_meta_boxes', 'jgs_add_meta_boxes' );

function jgs_render_release_meta_box( $post ) {
    wp_nonce_field( 'jgs_save_meta', 'jgs_meta_nonce' );
    $fields = array(
        '_jgs_year'          => 'Release Year (e.g. 2017)',
        '_jgs_category'      => 'Category (film | multilingual | independent)',
        '_jgs_role'          => 'Exact Credit / Role (e.g. Composer — Original Song)',
        '_jgs_collaborators' => 'Verified Collaborators',
        '_jgs_official_url'  => 'Official Listening / Viewing URL',
    );
    foreach ( $fields as $key => $label ) {
        $val = get_post_meta( $post->ID, $key, true );
        echo '<p><label style="display:block;font-weight:600;">' . esc_html( $label ) . '</label>';
        echo '<input type="text" name="' . esc_attr( $key ) . '" value="' . esc_attr( $val ) . '" class="widefat" /></p>';
    }
}

function jgs_render_award_meta_box( $post ) {
    wp_nonce_field( 'jgs_save_meta', 'jgs_meta_nonce' );
    $fields = array(
        '_jgs_award_year'     => 'Award Year',
        '_jgs_award_category' => 'Award Category',
        '_jgs_award_project'  => 'Associated Project',
        '_jgs_award_status'   => 'Verification / Certificate Status',
    );
    foreach ( $fields as $key => $label ) {
        $val = get_post_meta( $post->ID, $key, true );
        echo '<p><label style="display:block;font-weight:600;">' . esc_html( $label ) . '</label>';
        echo '<input type="text" name="' . esc_attr( $key ) . '" value="' . esc_attr( $val ) . '" class="widefat" /></p>';
    }
}

function jgs_save_meta_boxes( $post_id ) {
    if ( ! isset( $_POST['jgs_meta_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['jgs_meta_nonce'] ) ), 'jgs_save_meta' ) ) {
        return;
    }
    if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) {
        return;
    }
    if ( ! current_user_can( 'edit_post', $post_id ) ) {
        return;
    }

    $keys = array(
        '_jgs_year',
        '_jgs_category',
        '_jgs_role',
        '_jgs_collaborators',
        '_jgs_official_url',
        '_jgs_award_year',
        '_jgs_award_category',
        '_jgs_award_project',
        '_jgs_award_status',
    );

    foreach ( $keys as $k ) {
        if ( isset( $_POST[ $k ] ) ) {
            $raw = wp_unslash( $_POST[ $k ] );
            $val = ( '_jgs_official_url' === $k ) ? esc_url_raw( $raw ) : sanitize_text_field( $raw );
            update_post_meta( $post_id, $k, $val );
        }
    }
}
add_action( 'save_post', 'jgs_save_meta_boxes' );
