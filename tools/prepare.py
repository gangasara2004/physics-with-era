"""Fill in the site address, Content-Security-Policy hashes and optional Google verification.

Run by the GitHub Actions workflow on every deploy. To run by hand (other hosts):
    python3 tools/prepare.py --domain join.physicswithera.lk [--gsv YOUR_GOOGLE_CODE]
It edits the files in site/ in place, so run it on a copy you are about to upload.
"""
import argparse, base64, hashlib, html, pathlib, re

ap = argparse.ArgumentParser()
ap.add_argument("--domain", required=True, help="host name, no https://, e.g. user.github.io/physics-with-era")
ap.add_argument("--gsv", default="", help="Google Search Console HTML-tag verification code (optional)")
a = ap.parse_args()
domain = a.domain.strip().removeprefix("https://").removeprefix("http://").rstrip("/")
site = pathlib.Path(__file__).resolve().parent.parent / "site"

for p in site.rglob("*"):
    if p.suffix in {".html", ".xml", ".txt"}:
        t = p.read_text(encoding="utf-8")
        t = t.replace("__DOMAIN__", domain)
        if p.suffix == ".html":
            # hash every executable inline <script> (JSON-LD is data, not executed)
            hashes = []
            for m in re.finditer(r"<script(?![^>]*\bsrc=)(?![^>]*application/ld\+json)[^>]*>(.*?)</script>", t, re.S):
                d = hashlib.sha256(m.group(1).encode("utf-8")).digest()
                hashes.append("'sha256-" + base64.b64encode(d).decode() + "'")
            t = t.replace("__CSP_SCRIPT_HASHES__", " ".join(hashes) or "'none'")
            if a.gsv:
                t = t.replace("<!--GOOGLE_SITE_VERIFICATION-->",
                              '<meta name="google-site-verification" content="' + html.escape(a.gsv, quote=True) + '">')
        p.write_text(t, encoding="utf-8")
print("Prepared site for", domain)
