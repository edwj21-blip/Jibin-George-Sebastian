<?php
/**
 * Secure Contact Enquiry Handler (WordPress Nonce + Honeypot + WP Admin Archive + wp_mail).
 *
 * @package jgs-official
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

function jgs_handle_enquiry_submission() {
    $redirect_base = wp_get_referer() ? wp_get_referer() : home_url( '/contact/' );

    if ( ! isset( $_POST['jgs_enquiry_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['jgs_enquiry_nonce'] ) ), 'jgs_submit_enquiry' ) ) {
        wp_safe_redirect( add_query_arg( 'enquiry', 'invalid_nonce', $redirect_base ) );
        exit;
    }

    // Honeypot anti-spam trap.
    if ( ! empty( $_POST['website_url'] ) ) {
        wp_safe_redirect( add_query_arg( 'enquiry', 'sent', $redirect_base ) );
        exit;
    }

    $name     = isset( $_POST['name'] ) ? sanitize_text_field( wp_unslash( $_POST['name'] ) ) : '';
    $email    = isset( $_POST['email'] ) ? sanitize_email( wp_unslash( $_POST['email'] ) ) : '';
    $org      = isset( $_POST['organization'] ) ? sanitize_text_field( wp_unslash( $_POST['organization'] ) ) : '';
    $category = isset( $_POST['category'] ) ? sanitize_text_field( wp_unslash( $_POST['category'] ) ) : '';
    $message  = isset( $_POST['message'] ) ? sanitize_textarea_field( wp_unslash( $_POST['message'] ) ) : '';

    if ( strlen( $name ) < 2 || ! is_email( $email ) || empty( $category ) || strlen( $message ) < 10 ) {
        wp_safe_redirect( add_query_arg( 'enquiry', 'validation_error', $redirect_base ) );
        exit;
    }

    $post_title = sprintf( '[%s] %s (%s)', $category, $name, $email );
    $post_body  = sprintf(
        "Name: %s\nEmail: %s\nOrganization: %s\nCategory: %s\n\nMessage:\n%s",
        $name,
        $email,
        $org,
        $category,
        $message
    );

    wp_insert_post( array(
        'post_type'    => 'jgs_enquiry',
        'post_status'  => 'private',
        'post_title'   => $post_title,
        'post_content' => $post_body,
    ) );

    $recipient = get_theme_mod( 'jgs_contact_email', get_option( 'admin_email' ) );
    $headers   = array(
        'Content-Type: text/plain; charset=UTF-8',
        sprintf( 'Reply-To: %s <%s>', $name, $email ),
    );
    wp_mail( $recipient, 'Website Enquiry: ' . $post_title, $post_body, $headers );

    wp_safe_redirect( add_query_arg( 'enquiry', 'sent', $redirect_base ) );
    exit;
}
add_action( 'admin_post_nopriv_jgs_submit_enquiry', 'jgs_handle_enquiry_submission' );
add_action( 'admin_post_jgs_submit_enquiry', 'jgs_handle_enquiry_submission' );
