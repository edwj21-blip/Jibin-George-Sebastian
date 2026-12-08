<?php
/**
 * Template Name: JGS Contact Page
 *
 * @package jgs-official
 */
get_header();
$status = isset( $_GET['enquiry'] ) ? sanitize_key( wp_unslash( $_GET['enquiry'] ) ) : '';
$email  = get_theme_mod( 'jgs_contact_email', 'info@ebrands.in' );
?>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Enquiries &amp; Collaborations</span>
    <h1 class="display-title" style="margin-top:0.75rem;">Contact &amp; Collaboration</h1>
    <p class="section-sub" style="margin-top:1rem;">Secure professional enquiry channel routed directly to WP Admin Enquiries and verified business contact.</p>
  </div>
</section>

<section class="section">
  <div class="container" style="display:grid;grid-template-columns:1.25fr 0.75fr;gap:2.5rem;align-items:start;">
    <div class="form-panel">
      <h2 class="section-heading" style="font-size:2rem;margin-bottom:1rem;">Send an Enquiry</h2>
      <?php if ( 'sent' === $status ) : ?>
        <div class="form-feedback success" style="display:block;margin-bottom:1.5rem;">Thank you. Your enquiry has been securely recorded and forwarded.</div>
      <?php elseif ( 'validation_error' === $status || 'invalid_nonce' === $status ) : ?>
        <div class="form-feedback error" style="display:block;margin-bottom:1.5rem;">Please verify all required fields and submit again.</div>
      <?php endif; ?>

      <form action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" method="post">
        <input type="hidden" name="action" value="jgs_submit_enquiry" />
        <?php wp_nonce_field( 'jgs_submit_enquiry', 'jgs_enquiry_nonce' ); ?>
        <div style="position:absolute;left:-9999px;" aria-hidden="true">
          <input type="text" name="website_url" tabindex="-1" autocomplete="off" />
        </div>
        <div class="form-grid">
          <div class="form-group">
            <label for="wp-name">Full Name *</label>
            <input id="wp-name" name="name" type="text" class="form-control" required />
          </div>
          <div class="form-group">
            <label for="wp-email">Email Address *</label>
            <input id="wp-email" name="email" type="email" class="form-control" required />
          </div>
          <div class="form-group">
            <label for="wp-org">Organization</label>
            <input id="wp-org" name="organization" type="text" class="form-control" />
          </div>
          <div class="form-group">
            <label for="wp-cat">Enquiry Category *</label>
            <select id="wp-cat" name="category" class="form-control" required>
              <option value="">Select category</option>
              <option value="Business enquiries">Business enquiries</option>
              <option value="Music composition">Music composition</option>
              <option value="Film and media">Film and media</option>
              <option value="Partnerships">Partnerships</option>
              <option value="Speaking engagements">Speaking engagements</option>
              <option value="Interviews">Interviews</option>
              <option value="General enquiries">General enquiries</option>
            </select>
          </div>
          <div class="form-group full">
            <label for="wp-msg">Enquiry Details *</label>
            <textarea id="wp-msg" name="message" rows="5" class="form-control" required></textarea>
          </div>
        </div>
        <div style="margin-top:1.5rem;"><button type="submit" class="btn btn-primary">Submit Enquiry &rarr;</button></div>
      </form>
    </div>

    <aside class="stat-box">
      <span class="badge" style="margin-bottom:0.65rem;">Verified Business Contact</span>
      <strong style="font-size:1.35rem;">eBrands Global Services</strong>
      <span style="display:block;margin-top:0.5rem;">Email: <a href="mailto:<?php echo esc_attr( $email ); ?>" class="text-gold"><?php echo esc_html( $email ); ?></a><br />Website: <a href="https://www.ebrands.in/" target="_blank" rel="noopener noreferrer" class="text-gold">https://www.ebrands.in/</a></span>
    </aside>
  </div>
</section>
<?php get_footer();
