"""Build the FireClient static documentation from docs-src."""
from pathlib import Path
from urllib.parse import urlsplit
import html
import json
import os
import re
import shutil
import sys

import markdown
import yaml

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
OUTPUT = ROOT / "site"
BASE = os.environ.get("BASE", "https://docs.fireclient.net").rstrip("/")
EDITION = "2.3.3"
UPDATED = "2026-12-16"
WEBSITE = "https://fireclient.org"
REPO = "https://github.com/Fire-Client/FireClient"
RELEASES = "https://github.com/untitledinfo/verifed-fireclient/releases"
SITE = "FireClient Docs"


def escape(value):
    return html.escape(str(value), quote=True)


def file_of(page):
    return page["slug"] + ".html"


def url_of(page):
    return BASE + "/" + ("" if page["slug"] == "index" else file_of(page))


def load_pages():
    pages = []
    for path in sorted((SOURCE / "content").glob("*.md")):
        source = path.read_text(encoding="utf-8-sig")
        match = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", source, re.S)
        if not match:
            raise ValueError(f"Missing YAML frontmatter: {path}")
        page = yaml.safe_load(match[1])
        for required in ("title", "description", "group", "order"):
            if required not in page:
                raise ValueError(f"Missing {required}: {path}")
        md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "md_in_html"], extension_configs={"toc": {"permalink": "#", "permalink_class": "headerlink", "permalink_title": "Link to this section"}})
        page.update(slug=path.stem, html=md.convert(match[2].strip()))
        page["html"] = re.sub(r'href="([a-z0-9-]+)\.md(#[^\"]*)?"', lambda m: 'href="' + m[1] + '.html' + (m[2] or '') + '"', page["html"])
        page["toc"] = [(t["id"], html.unescape(re.sub(r"<[^>]+>", "", t["name"])).rstrip("#").strip()) for t in md.toc_tokens if t["level"] == 2]
        page["text"] = html.unescape(re.sub(r"<[^>]+>", " ", page["html"]))
        pages.append(page)
    return sorted(pages, key=lambda p: (p["order"], p["slug"]))


def navigation(pages, current):
    groups = {}
    for page in pages:
        groups.setdefault(page["group"], []).append(page)
    result = []
    for number, (group, entries) in enumerate(groups.items(), 1):
        links = []
        for page in entries:
            active = ' aria-current="page"' if page["slug"] == current["slug"] else ''
            links.append(f'<a href="{file_of(page)}"{active}>{escape(page.get("nav_title", page["title"]))}</a>')
        result.append(f'<div class="nav-group"><h2><span>{number:02d}</span> {escape(group)}</h2>{"".join(links)}</div>')
    return "\n".join(result)


def hero():
    return f'''<section class="docs-hero" aria-labelledby="page-title">
<div class="eyebrow"><span class="status-dot"></span> THE FIRECLIENT HANDBOOK <span class="edition">EDITION {EDITION}</span></div>
<h1 id="page-title">YOUR GAME.<br><span>YOUR WAY.</span></h1>
<p class="hero-lede">From your first launch to your next server.<br>Make every part of Minecraft feel like yours.</p>
<div class="hero-actions"><a class="button button-primary" href="first-launch.html">Get started <span aria-hidden="true">↗</span></a><a class="button button-secondary" href="launcher-tour.html">Explore the launcher <span aria-hidden="true">→</span></a></div>
<div class="platform-line"><span>WINDOWS</span><span>macOS</span><span>LINUX</span><i></i><span>ONE WORKSPACE</span></div>
<figure class="product-shot"><div class="shot-bar"><span><i></i> FIRECLIENT / PLAY</span><a href="launcher-tour.html">Take the tour <span aria-hidden="true">↗</span></a></div><a href="launcher-tour.html" aria-label="Explore the FireClient launcher"><img src="assets/screenshots/play.webp" alt="FireClient Play workspace with instance selection and game console" width="1920" height="1080" fetchpriority="high"></a><figcaption>Versions, mods, worlds and servers. Everything in its place.</figcaption></figure>
</section>'''


def header():
    return f'''<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
<a class="brand" href="index.html"><img src="assets/brand/pixel-logo.png" width="36" height="36" alt=""><span>FIRECLIENT<small>DOCUMENTATION</small></span></a>
<nav class="top-links" aria-label="Project"><a href="{WEBSITE}/">Website <span aria-hidden="true">↗</span></a><a href="{REPO}">GitHub <span aria-hidden="true">↗</span></a></nav>
<button class="search-trigger" id="search-open" type="button"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="10" cy="10" r="6"></circle><path d="m15 15 5 5"></path></svg><span>Search the docs</span><kbd>Ctrl K</kbd></button>
<button class="icon-button" id="theme-toggle" aria-label="Switch to light theme" type="button"><span aria-hidden="true">◐</span></button>
<button class="icon-button mobile-menu" id="menu-toggle" aria-label="Open documentation menu" aria-controls="docs-nav" aria-expanded="false" type="button"><span aria-hidden="true">☰</span></button>
<a class="header-download" href="{WEBSITE}/download/">Get FireClient <span aria-hidden="true">↗</span></a>
</header>'''


def search_dialog():
    return '''<dialog id="search-dialog" aria-labelledby="search-title"><div class="search-heading"><label id="search-title" for="search-input">Find your next step</label><button class="icon-button" id="search-close" type="button" aria-label="Close search">×</button></div><input id="search-input" type="search" placeholder="Try mods, Java, server or API…" autocomplete="off" spellcheck="false" aria-controls="search-results"><p class="search-hint" id="search-count" role="status">Search guides, features and reference pages.</p><div id="search-results"></div><div class="search-footer"><span><kbd>↑</kbd><kbd>↓</kbd> navigate <kbd>Enter</kbd> open</span><span><kbd>Esc</kbd> close</span></div></dialog>'''


def article(page, index, pages):
    if page.get("hero") or page["slug"] == "index":
        opening = hero()
    else:
        opening = f'<div class="breadcrumb"><a href="index.html">Docs</a><span>/</span>{escape(page["group"])}</div><div class="article-heading"><p class="eyebrow">FIRECLIENT / {EDITION}</p><h1 id="page-title">{escape(page["title"])}</h1><p class="article-description">{escape(page["description"])}</p></div>'
    previous = pages[index - 1] if index > 0 else None
    following = pages[index + 1] if index + 1 < len(pages) else None
    adjacent = '<nav class="page-navigation" aria-label="Adjacent pages">'
    adjacent += f'<a href="{file_of(previous)}"><small>← PREVIOUS</small><strong>{escape(previous["title"])}</strong></a>' if previous else '<span></span>'
    adjacent += f'<a href="{file_of(following)}"><small>NEXT →</small><strong>{escape(following["title"])}</strong></a>' if following else '<span></span>'
    adjacent += '</nav>'
    edit = f'{REPO}/edit/main/docs-src/content/{page["slug"]}.md'
    return opening + f'<div class="prose">{page["html"]}</div><div class="article-meta"><span>Documentation edition {EDITION}</span><a href="{edit}">Improve this page ↗</a></div>' + adjacent


def toc(page):
    entries = ''.join(f'<a href="#{escape(anchor)}">{escape(title)}</a>' for anchor, title in page["toc"])
    return f'<aside class="page-outline" aria-label="On this page"><p class="eyebrow">ON THIS PAGE</p>{entries}<div class="outline-help"><span>Need a hand?</span><a href="troubleshooting.html">Troubleshooting ↗</a><a href="{WEBSITE}/support/">Contact support ↗</a></div></aside>'


def head(page):
    title = f'FireClient {EDITION} — Documentation' if page['slug'] == 'index' else f'{page["title"]} | FireClient Docs'
    canonical = url_of(page)
    schema = {"@context": "https://schema.org", "@type": "TechArticle", "headline": page['title'], "description": page['description'], "url": canonical, "inLanguage": "en", "dateModified": UPDATED, "publisher": {"@type": "Organization", "name": "FireClient", "url": WEBSITE}}
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title>
<meta name="description" content="{escape(page['description'])}"><meta name="theme-color" content="#151310"><link rel="canonical" href="{escape(canonical)}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(page['description'])}"><meta property="og:type" content="article"><meta property="og:url" content="{escape(canonical)}"><meta property="og:image" content="{BASE}/assets/og-image.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/brand/pixel-logo.png"><link rel="preload" href="assets/fonts/instrument-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/bigshoulders-700.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{document.documentElement.dataset.theme=localStorage.getItem('fc-docs-theme')||'dark'}}catch(e){{}}</script><link rel="stylesheet" href="style.css">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False).replace('<', chr(92)+'u003c')}</script>'''


def render(page, index, pages):
    body = article(page, index, pages)
    home = ' home-page' if page['slug'] == 'index' else ''
    return f'''<!doctype html><html lang="en" data-theme="dark"><head>{head(page)}</head><body class="{home.strip()}">{header()}
<div class="docs-layout"><div class="sidebar" id="docs-nav"><div class="sidebar-heading"><span>THE HANDBOOK</span><a href="release-notes.html">v{EDITION}</a></div><nav aria-label="Documentation">{navigation(pages, page)}</nav><div class="sidebar-footer"><span class="status-dot"></span> Built for your next session.<a href="{WEBSITE}/">fireclient.org ↗</a></div></div>
<main id="main-content" tabindex="-1">{body}</main>{toc(page)}</div>
<button id="menu-backdrop" aria-label="Close documentation menu" tabindex="-1" hidden></button>
<footer class="site-footer"><a class="footer-wordmark" href="{WEBSITE}/">FIRECLIENT<span> MINECRAFT, YOUR WAY.</span></a><p>An independent project. Not affiliated with Mojang or Microsoft.</p><div><a href="{WEBSITE}/support/">Support</a><a href="privacy.html">Privacy</a><a href="license.html">License</a></div></footer>
{search_dialog()}<script src="search-index.js" defer></script><script src="script.js" defer></script></body></html>'''


def build():
    pages = load_pages()
    OUTPUT.mkdir(exist_ok=True)
    shutil.copytree(SOURCE / 'assets', OUTPUT / 'assets', dirs_exist_ok=True)
    shutil.copyfile(SOURCE / 'theme.css', OUTPUT / 'style.css')
    shutil.copyfile(SOURCE / 'theme.js', OUTPUT / 'script.js')
    for i, page in enumerate(pages):
        (OUTPUT / file_of(page)).write_text(render(page, i, pages), encoding='utf-8')
    search = [{"title": p['title'], "group": p['group'], "url": file_of(p), "description": p['description'], "text": re.sub(r'\s+', ' ', p['text']).strip()} for p in pages]
    (OUTPUT / 'search-index.js').write_text('window.FC_DOCS_INDEX = ' + json.dumps(search, ensure_ascii=False).replace('<', '\\u003c') + ';', encoding='utf-8')
    missing = {"slug": "404", "title": "Page not found", "description": "Find your way back to the FireClient handbook.", "group": "Documentation", "html": '<p>This address does not match a guide. <a href="index.html">Return to the handbook</a>, or search for the topic above.</p>', "toc": []}
    (OUTPUT / '404.html').write_text(render(missing, -1, []).replace('</head>', '<meta name="robots" content="noindex"></head>'), encoding='utf-8')
    entries = ''.join(f'<url><loc>{escape(url_of(p))}</loc><lastmod>{UPDATED}</lastmod></url>' for p in pages)
    (OUTPUT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{entries}</urlset>', encoding='utf-8')
    (OUTPUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n', encoding='utf-8')
    host = urlsplit(BASE).hostname
    if host:
        (OUTPUT / 'CNAME').write_text(host + '\n', encoding='utf-8')
    print(f'Built {len(pages)} pages into {OUTPUT}; documentation edition {EDITION}.')


if __name__ == '__main__':
    build()
