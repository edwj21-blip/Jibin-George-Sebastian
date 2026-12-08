"""Generates WordPress WXR export (jgs-site-content.xml) and packages jgs-official-theme.zip."""
import os
import zipfile
from xml.sax.saxutils import escape
from site_data import DISCOGRAPHY, AWARDS, JOURNAL_ARTICLES

BASE = os.path.dirname(os.path.abspath(__file__))
WP_DIR = os.path.join(BASE, "wordpress-theme")
THEME_DIR = os.path.join(WP_DIR, "jgs-official")


def cdata(text: str) -> str:
    return "<![CDATA[" + text.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def build_wxr() -> str:
    items = []
    post_id = 100

    # 1. Core 9 pages + 5 spotlight pages
    pages = [
        ("Home", "home", "", ""),
        ("About", "about", "", "<p>Jibin George Sebastian is an entrepreneur and creative professional whose journey connects business, technology, music composition and entertainment.</p>"),
        ("Business", "business", "", "<p>eBrands Global Services (Director), 20DB Productions LLP (Incorporated 22 Feb 2013), Beat of Indian Youth, and News 24 Hours.</p>"),
        ("Music & Film", "music-film", "page-music-film.php", "<p>Filterable verified discography and filmography (2009–2024).</p>"),
        ("Projects", "projects", "", "<p>Featured project spotlights: Unbridled, Rakshapurushan, Beat of Indian Youth, Poradidam & Juta Haunsla, and Elza.</p>"),
        ("Awards", "awards", "page-awards.php", "<p>Documented honors and verification status.</p>"),
        ("Media", "media", "", "<p>TEDxSubhashPark talk 'From Kochi to Hollywood' and documented press coverage in The New Indian Express and The Times of India.</p>"),
        ("Journal", "journal", "", "<p>Editorial insights across entrepreneurship, music, film, and technology.</p>"),
        ("Contact", "contact", "page-contact.php", "<p>Secure professional enquiry channel.</p>"),
        ("Unbridled (2017)", "unbridled", "", "<p>Original song composition: 'Sometimes I Can't Relate' for the Hollywood feature film Unbridled.</p>"),
        ("Rakshapurushan (2019)", "rakshapurushan", "", "<p>Composer and lyricist credits for 'Parayu Engu Nee' (Vijay Yesudas) and 'Pranayam En Kanavil' (Najim Arshad).</p>"),
        ("Beat of Indian Youth", "beat-of-indian-youth", "", "<p>Unity in Diversity — 13 songs across 9 languages, Dr. A.P.J. Abdul Kalam poetry contribution, and 2015 Limca Book of Records entry.</p>"),
        ("Poradidam & Juta Haunsla", "poradidam-juta-haunsla", "", "<p>2020 six-language COVID-19 resilience music project featured in The Times of India.</p>"),
        ("Elza", "elza", "", "<p>Multilingual musical film directed by Saan with documented tracks and international session musicians.</p>"),
    ]

    for title, slug, tpl, content in pages:
        post_id += 1
        meta_xml = ""
        if tpl:
            meta_xml = f"""
      <wp:postmeta>
        <wp:meta_key>_wp_page_template</wp:meta_key>
        <wp:meta_value>{cdata(tpl)}</wp:meta_value>
      </wp:postmeta>"""
        items.append(f"""
    <item>
      <title>{escape(title)}</title>
      <wp:post_id>{post_id}</wp:post_id>
      <wp:post_name>{escape(slug)}</wp:post_name>
      <wp:status>publish</wp:status>
      <wp:post_type>page</wp:post_type>
      <content:encoded>{cdata(content)}</content:encoded>{meta_xml}
    </item>""")

    # 2. Music & Film CPT (jgs_release)
    for rel in DISCOGRAPHY:
        post_id += 1
        items.append(f"""
    <item>
      <title>{escape(rel['title'])}</title>
      <wp:post_id>{post_id}</wp:post_id>
      <wp:post_name>{escape(rel['slug'])}</wp:post_name>
      <wp:status>publish</wp:status>
      <wp:post_type>jgs_release</wp:post_type>
      <excerpt:encoded>{cdata(rel['description'])}</excerpt:encoded>
      <content:encoded>{cdata(rel['description'])}</content:encoded>
      <wp:postmeta><wp:meta_key>_jgs_year</wp:meta_key><wp:meta_value>{cdata(rel['year'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_category</wp:meta_key><wp:meta_value>{cdata(rel['category'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_role</wp:meta_key><wp:meta_value>{cdata(rel['role'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_collaborators</wp:meta_key><wp:meta_value>{cdata(rel['collaborators'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_official_url</wp:meta_key><wp:meta_value>{cdata(rel['link'])}</wp:meta_value></wp:postmeta>
    </item>""")

    # 3. Awards CPT (jgs_award)
    for aw in AWARDS:
        post_id += 1
        items.append(f"""
    <item>
      <title>{escape(aw['title'])}</title>
      <wp:post_id>{post_id}</wp:post_id>
      <wp:status>publish</wp:status>
      <wp:post_type>jgs_award</wp:post_type>
      <content:encoded>{cdata(aw['notes'])}</content:encoded>
      <wp:postmeta><wp:meta_key>_jgs_award_year</wp:meta_key><wp:meta_value>{cdata(aw['year'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_award_category</wp:meta_key><wp:meta_value>{cdata(aw['category'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_award_project</wp:meta_key><wp:meta_value>{cdata(aw['project'])}</wp:meta_value></wp:postmeta>
      <wp:postmeta><wp:meta_key>_jgs_award_status</wp:meta_key><wp:meta_value>{cdata(aw['status'])}</wp:meta_value></wp:postmeta>
    </item>""")

    # 4. Journal Posts (post)
    for art in JOURNAL_ARTICLES:
        post_id += 1
        items.append(f"""
    <item>
      <title>{escape(art['title'])}</title>
      <wp:post_id>{post_id}</wp:post_id>
      <wp:post_name>{escape(art['id'])}</wp:post_name>
      <wp:status>publish</wp:status>
      <wp:post_type>post</wp:post_type>
      <category domain="category" nicename="{escape(art['category'])}">{cdata(art['category_label'])}</category>
      <excerpt:encoded>{cdata(art['summary'])}</excerpt:encoded>
      <content:encoded>{cdata(art['body'])}</content:encoded>
    </item>""")

    return f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0"
  xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"
  xmlns:content="http://purl.org/rss/1.0/modules/content/"
  xmlns:wp="http://wordpress.org/export/1.2/">
  <channel>
    <title>Jibin George Sebastian</title>
    <description>Official Personal Brand Website Content Export</description>
    <language>en-US</language>
    <wp:wxr_version>1.2</wp:wxr_version>
    {''.join(items)}
  </channel>
</rss>
"""


def main():
    wxr_path = os.path.join(WP_DIR, "jgs-site-content.xml")
    with open(wxr_path, "w", encoding="utf-8") as f:
        f.write(build_wxr())

    zip_path = os.path.join(WP_DIR, "jgs-official-theme.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(THEME_DIR):
            for fn in files:
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, WP_DIR)
                zf.write(full, rel)
    print(f"Created {wxr_path} and {zip_path}")


if __name__ == "__main__":
    main()
