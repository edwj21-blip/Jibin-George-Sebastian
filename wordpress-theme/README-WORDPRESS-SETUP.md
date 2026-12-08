# Jibin George Sebastian — WordPress Implementation & Setup Guide

## Included Deliverables

1. **Installable WordPress Theme (`jgs-official-theme.zip`)**
   - Location: `wordpress-theme/jgs-official-theme.zip` (source folder: `wordpress-theme/jgs-official/`).
   - Implements the luxury black-and-gold editorial design (`#080808`, `#151515`, `#D6B779`, `#A88B52`, `#F4EFE5`, `#B7B1A7`, Cormorant Garamond & Manrope).
   - Compatible with **Elementor** (theme header/footer locations + Elementor document detection on `front-page.php` and `page.php`) and standard WordPress Block Editor.
2. **WordPress Content Import File (`jgs-site-content.xml`)**
   - Imports all 9 primary pages (`Home`, `About`, `Business`, `Music & Film`, `Projects`, `Awards`, `Media`, `Journal`, `Contact`), 5 project spotlight pages, 10 `jgs_release` entries, 3 `jgs_award` entries, and 6 `post` Journal articles.
3. **Complete Standalone Static Preview (`web/`)**
   - Mirror of the entire 14-page website for immediate local preview, QA, and verification.

---

## Step-by-Step WordPress Installation

1. **Install & Activate Theme**
   - Log into WordPress Admin (`wp-admin`).
   - Go to **Appearance → Themes → Add New → Upload Theme**.
   - Upload `jgs-official-theme.zip` and click **Activate**.
   - *(Optional Astra + Elementor workflow: If your hosting environment uses Astra + Elementor, install Astra + Elementor first or keep `jgs-official` active for built-in CPTs and Customizer controls.)*
2. **Import All Pages, Releases, Awards & Journal Posts**
   - Go to **Tools → Import → WordPress** (install importer if prompted).
   - Upload `wordpress-theme/jgs-site-content.xml` and assign author.
3. **Set Static Homepage & Journal Page**
   - Go to **Settings → Reading**.
   - Select **A static page**: Homepage = `Home`, Posts page = `Journal`.
4. **Upload Original High-Resolution Portraits (Image A & Image B)**
   - Go to **Appearance → Customize → JGS Brand Settings → Hero & Portraits**.
   - Upload **Image A** (colour portrait in black suit & pink shirt) and **Image B** (black-and-white portrait).
   - Update verified social links and business email (`info@ebrands.in`) in the same Customizer panel.
5. **Manage Content Without Coding**
   - **Music & Film**: WP Admin → **Music & Film** (add/edit releases, posters, exact roles, collaborators, links).
   - **Awards**: WP Admin → **Awards** (upload official certificates as featured images once approved).
   - **Journal**: WP Admin → **Posts** (publish/edit articles across all 9 categories).
   - **Enquiries**: WP Admin → **Enquiries** (view all validated contact form submissions safely stored with nonce + honeypot protection).
6. **Recommended Security & Performance Plugins**
   - SSL enforcement (Really Simple SSL or host HTTPS).
   - Backups (UpdraftPlus).
   - Caching & WebP delivery (LiteSpeed Cache or WP Fastest Cache).
   - Optional SMTP plugin (WP Mail SMTP) for reliable `wp_mail()` delivery on contact enquiries.
