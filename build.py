"""Render the academic profile into docs/ using only the Python standard library."""
import hashlib
import json
from datetime import date
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "docs"
ASSETS = OUTPUT / "assets"


def section(anchor, heading, body):
    if not body:
        return ""
    return (f'<section id="{anchor}" aria-labelledby="{anchor}-title">\n'
            f'      <h2 id="{anchor}-title">{heading}</h2>\n      {body}\n    </section>')


def local_file(path):
    candidate = (OUTPUT / path).resolve()
    return candidate.is_relative_to(OUTPUT) and candidate.is_file()


def link_icon(name):
    if not name:
        return ""
    if not name.isascii() or not name.replace("-", "").isalnum():
        raise ValueError(f"Invalid icon name: {name}")
    path = f"assets/icons/{name}.svg"
    if not local_file(path):
        raise ValueError(f"Missing icon: {path}")
    svg = (OUTPUT / path).read_text(encoding="utf-8").strip()
    return svg.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1)


def links(items):
    result = []
    for item in items:
        url = item["url"]
        parts = urlsplit(url)
        external = parts.scheme == "https" and parts.hostname
        relative = not parts.scheme and not parts.netloc and not url.startswith("/")
        if not (external or (relative and local_file(url))):
            raise ValueError(f"Invalid resource link: {url}")
        icon = link_icon(item.get("icon"))
        result.append(f'<a href="{escape(url)}">{icon}{escape(item["label"])}</a>')
    return '<div class="resources">' + " ".join(result) + "</div>" if result else ""


def picture(item):
    if not item.get("image"):
        return ""
    if not local_file(item["image"]):
        raise ValueError(f'Missing image: {item["image"]}')
    width, height = item.get("imageSize", [432, 338])
    return (f'<img src="{escape(item["image"])}" alt="{escape(item["imageAlt"])}" '
            f'width="{int(width)}" height="{int(height)}" loading="lazy">')


def publication_item(item):
    image = picture(item)
    layout = "publication with-image" if image else "publication"
    authors = ", ".join(escape(name) for name in item.get("authors", []))
    byline = f'<p class="authors">{authors}</p>' if authors else ""
    return (f'<article class="{layout}">{image}<div><h3>{escape(item["title"])}</h3>'
            f'{byline}<p class="venue">{escape(item["venue"])}</p>'
            f'<p class="kind">{escape(item["kind"])}</p>'
            f'{links(item["links"])}</div></article>')


def news_list(items):
    rows = []
    for item in sorted(items, key=lambda row: row["month"], reverse=True)[:5]:
        month = date.fromisoformat(item["month"] + "-01")
        months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
        label = f"{months[month.month - 1]} {month.year}"
        note = f'<small>{escape(item["dateNote"])}</small>' if item.get("dateNote") else ""
        rows.append(f'<li><time datetime="{escape(item["month"])}">{label}{note}</time>'
                    f'<span>{escape(item["text"])}</span></li>')
    return '<ul class="news">' + "\n".join(rows) + '</ul>' if rows else ""


def social_metadata(url):
    if not url:
        return ""
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.query or parts.fragment:
        raise ValueError("publicUrl must be the final HTTPS site directory URL")
    url = escape(url.rstrip("/") + "/")
    return (f'<link rel="canonical" href="{url}">\n  '
            f'<meta property="og:url" content="{url}">\n  '
            '<meta property="og:type" content="website">\n  '
            '<meta property="og:title" content="Kaoru Yoshida · Robotics at Keio University">\n  '
            '<meta property="og:description" content="Research in tactile sensing, '
            'adaptive manipulation, and multimodal perception.">')


def build():
    data = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
    template = Template((ROOT / "profile.html").read_text(encoding="utf-8"))
    photo = next((p for p in ("profile.webp", "profile.jpg", "profile.png")
                  if (ASSETS / p).is_file()), None)
    portrait = (f'<img class="portrait" src="assets/{photo or "monogram.svg"}" '
                f'width="232" height="260" alt="{"Kaoru Yoshida" if photo else "KY monogram"}">')
    contacts = [
        ("Email", "mailto:kaoru.yoshida@keio.jp", "envelope"),
        ("GitHub", "https://github.com/kaoruuy", "github"),
        ("LinkedIn", "https://linkedin.com/in/kaoruyoshida6", "linkedin"),
        # ("Google Scholar", "https://scholar.google.com/citations?user=PROFILE_ID", "mortarboard-fill"),
        ("X", "https://x.com/kaoruu_y", "twitter-x"),
    ]
    result = template.substitute(
        cv='<a class="cv-link" href="assets/Kaoru_Yoshida_CV.pdf">CV (PDF)</a>' if (ASSETS / "Kaoru_Yoshida_CV.pdf").is_file() else "",
        css_version=hashlib.sha256((ASSETS / "site.css").read_bytes()).hexdigest()[:12],
        navigation_version=hashlib.sha256((ASSETS / "navigation.js").read_bytes()).hexdigest()[:12],
        portrait=portrait, social=social_metadata(data["publicUrl"]),
        contacts="\n          ".join(
            f'<a href="{escape(url)}" aria-label="{label}" title="{label}">{link_icon(icon)}</a>'
            for label, url, icon in contacts
        ),
        news=section("news", "News", news_list(data["news"])),
        publications=section("publications", "Publications", "\n".join(map(publication_item, data["publications"]))),
        publications_nav='<a href="#publications">Publications</a>' if data["publications"] else "",
    )
    (OUTPUT / "index.html").write_text(result, encoding="utf-8")
    print("Rendered docs/index.html")


if __name__ == "__main__":
    build()

