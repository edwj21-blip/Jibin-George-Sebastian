"""Offline filesystem verification of all 14 HTML pages, local assets, WXR XML, and WordPress theme ZIP."""
import os
import re
import xml.etree.ElementTree as ET
import zipfile
from html.parser import HTMLParser

BASE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(BASE, "web")
WP = os.path.join(BASE, "wordpress-theme")


class TagChecker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1_count = 0
        self.has_title = False
        self.has_main = False

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.h1_count += 1
        elif tag == "title":
            self.has_title = True
        elif tag == "main":
            self.has_main = True


def main():
    # 1. Validate WXR XML
    tree = ET.parse(os.path.join(WP, "jgs-site-content.xml"))
    items = tree.findall("./channel/item")
    print(f"WXR XML valid: {len(items)} items")

    # 2. Validate WordPress Theme ZIP & PHP tags
    with zipfile.ZipFile(os.path.join(WP, "jgs-official-theme.zip")) as zf:
        names = zf.namelist()
        print(f"Theme ZIP valid: {len(names)} files")
        for req in (
            "style.css",
            "functions.php",
            "front-page.php",
            "header.php",
            "footer.php",
            "page-contact.php",
            "page-music-film.php",
            "page-awards.php",
            "inc/customizer.php",
            "inc/cpt-portfolio.php",
            "inc/contact-handler.php",
        ):
            assert any(n.endswith(req) for n in names), f"Missing {req} in theme ZIP"

        for name in names:
            if name.endswith(".php"):
                src = zf.read(name).decode("utf-8")
                assert "<?php" in src, f"Missing <?php tag in {name}"
                assert src.count("{") == src.count("}"), f"Unbalanced braces in {name}"

    # 3. Validate all HTML pages and local references
    html_files = sorted(f for f in os.listdir(WEB) if f.endswith(".html"))
    checked_assets = set()
    for page in html_files:
        full_path = os.path.join(WEB, page)
        with open(full_path, "r", encoding="utf-8") as f:
            body = f.read()

        checker = TagChecker()
        checker.feed(body)
        assert checker.has_title, f"Missing <title> in {page}"
        assert checker.has_main, f"Missing <main> in {page}"
        assert checker.h1_count == 1, f"Expected 1 <h1> in {page}, found {checker.h1_count}"
        assert "autoplay=1" not in body.lower(), f"Autoplay found in {page}"

        for ref in re.findall(r'(?:href|src)="([^"]+)"', body):
            if ref.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            target = ref.split("#")[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(WEB, target))
            assert os.path.isfile(resolved), f"Broken local file reference {target} in {page}"
            checked_assets.add(target)

    print(f"Verified {len(html_files)} HTML pages and {len(checked_assets)} unique local assets with 0 broken links.")


if __name__ == "__main__":
    main()
