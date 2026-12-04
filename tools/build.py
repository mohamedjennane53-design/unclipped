"""Build helper for getunclipped.app (static site, GitHub Pages).

Run from the repo root:  python tools/build.py
It (re)writes the generated pages (about, guides, comparisons, French pages, changelog), the shared footer of
every page, the head of the hand-written pages (URLs, hreflang, descriptions), the JSON-LD of the home page,
sitemap.xml, robots.txt and llms.txt. SITE_URL is the only place where the site's address is written.
Page content lives in content_guides.py, content_more.py and content_fr.py.
"""

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_fr import FR_GUIDE, FR_HOME_FAQ, FR_MONEY  # noqa: E402
from content_guides import GUIDE, TOPICS  # noqa: E402
from content_more import ABOUT_SECTIONS, NEW, VS  # noqa: E402
from content_extra import ABOUT_EXTRA, EXTRA, VS_EXTRA  # noqa: E402
from content_more import CHECKED, COMPETITORS, vs_page  # noqa: E402
import build_v12  # noqa: E402
import check_page  # noqa: E402

VS.append(build_v12.clips_kitty_page(None, vs_page, COMPETITORS, CHECKED))
DISCORD = build_v12.discord_page(None)

for _p in [GUIDE] + TOPICS:  # extra sections go before the last section of each page
    _p["sections"][-1:-1] = EXTRA.get(_p["path"], [])
for _p in VS:
    _p["sections"][-2:-2] = VS_EXTRA
ABOUT_SECTIONS[-2:-2] = ABOUT_EXTRA

SITE_URL = "https://getunclipped.app"  # no trailing slash
SITE_NAME = "Unclipped"
FULL_NAME = "Unclipped – Twitch clipping tool"
DOWNLOAD_URL = "https://github.com/mohamedjennane53-design/unclipped/releases/latest/download/Unclipped-Setup.exe"
CHECKOUT_URL = "https://checkout.freemius.com/product/45672/plan/80470/?pricing_id=121643"
SUPPORT = "unclippedsupport@gmail.com"
DISCORD_URL = "https://discord.gg/zjaJYnrc5"  # official community server (permanent invite)
DISCORD_ICON = ('<svg class="icon-discord" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.317 4.37a19.79 19.79 0 0 0-4.885-1.515.074.074 0 0 0-.079.037c-.21.375-.444.865-.608 1.25a18.27 18.27 0 0 0-5.487 0 12.64 12.64 0 0 0-.617-1.25.077.077 0 0 0-.079-.037A19.74 19.74 0 0 0 3.677 4.37a.07.07 0 0 0-.032.028C.533 9.046-.32 13.58.099 18.058a.082.082 0 0 0 .031.056 19.9 19.9 0 0 0 5.993 3.03.078.078 0 0 0 .084-.028c.462-.63.874-1.295 1.226-1.994a.076.076 0 0 0-.041-.106 13.11 13.11 0 0 1-1.872-.892.077.077 0 0 1-.008-.128c.126-.094.252-.192.372-.291a.074.074 0 0 1 .078-.011c3.928 1.793 8.18 1.793 12.062 0a.074.074 0 0 1 .078.01c.12.099.246.198.373.292a.077.077 0 0 1-.006.128 12.3 12.3 0 0 1-1.873.891.077.077 0 0 0-.041.107c.36.698.772 1.363 1.225 1.993a.076.076 0 0 0 .084.029 19.84 19.84 0 0 0 6.002-3.03.077.077 0 0 0 .032-.054c.5-5.177-.838-9.674-3.549-13.66a.061.061 0 0 0-.031-.03zM8.02 15.331c-1.183 0-2.157-1.086-2.157-2.419 0-1.333.956-2.419 2.157-2.419 1.21 0 2.176 1.095 2.157 2.42 0 1.332-.956 2.418-2.157 2.418zm7.975 0c-1.183 0-2.157-1.086-2.157-2.419 0-1.333.955-2.419 2.157-2.419 1.21 0 2.176 1.095 2.157 2.42 0 1.332-.946 2.418-2.157 2.418z"/></svg>')
GO_DOWNLOAD = "/go/download/"  # relay pages: counted by Cloudflare Web Analytics, then redirect (not in the sitemap)
GO_PRO = "/go/pro/"
CF_SNIPPET = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
              "data-cf-beacon='{\"token\": \"f1c380667f5f4ac7aafe33cccbca62d8\"}'></script><!-- End Cloudflare Web Analytics -->")


def with_analytics(text: str) -> str:
    """Cloudflare Web Analytics (no cookies) just before </body>, once."""
    if "static.cloudflareinsights.com" in text:
        return text
    return text.replace("</body>", CF_SNIPPET + chr(10) + "</body>", 1)


def go_page(target: str, title: str, heading: str) -> str:
    """Relay page: the analytics beacon loads, then (load + 400 ms) the browser goes to the real link."""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0E0F11">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<main id="main" class="notfound">
  <div class="wrap">
    <h1>{heading}</h1>
    <p><a href="{target}">Click here if nothing happens</a></p>
    <p><a href="{DISCORD_URL}" rel="noopener" target="_blank">Questions? Join the Unclipped Discord</a></p>
  </div>
</main>
{CF_SNIPPET}
<script>window.addEventListener("load", function () {{ setTimeout(function () {{ location.replace("{target}"); }}, 400); }});</script>
</body>
</html>
'''

AUTHOR = "Mohamed Jennane"
TODAY = "2026-12-02"
DATE_TEXT = {"en": "December 2, 2026", "fr": "2 décembre 2026"}
PUBLISHED = "2026-12-02"

ROOT = Path(__file__).resolve().parent.parent

IMG = {  # see also build_v12.IMG_V12 (1.2.0 screenshots), merged below
    "moments": ("unclipped-moments-list", 829, 1100,
                "The Unclipped list of moments: #1 at 1:52:52 with 7 Twitch clips, #2 at 1:55:47 with 2 Twitch clips, "
                "#3 at 4:07:14 marked No Twitch clips yet, each with the reason it came up and signal tags."),
    "results": ("unclipped-results-screen", 2000, 1225,
                "The Unclipped results screen on a 4 h 39 min Twitch VOD: the video preview (blurred), a trim bar, "
                "the hype curve of the whole stream and the list of moments with their Twitch clip counts."),
    "paste": ("unclipped-paste-vod-link", 1400, 338,
              "The Unclipped home screen: a VOD or Live switch, a field to paste a VOD link and a Find moments button."),
    "export": ("unclipped-export-panel", 829, 313,
               "The Unclipped export panel: MP4 clips for CapCut or any editor, a Vertical 9:16 checkbox and an Export button."),
    "live": ("unclipped-live-mode", 1955, 610,
             "The Unclipped live screen following two Twitch channels: LIVE status, a Stop button and a saved moment "
             "with 6 Twitch clips."),
}

IMG.update(build_v12.IMG_V12)

T = {  # interface words
    "en": dict(features="Features", guides="Guides", home="Home", guide="Clipping guide", how="How it works", pricing="Pricing", faq="FAQ",
               download="Download free for Windows", download_short="Download", pro="Get Pro — 39 € once", menu="Menu", skip="Skip to content",
               updated="Last updated", by="By", contents="Contents", questions="Questions", related="Related pages",
               homepage="Unclipped home page", home_path="/"),
    "fr": dict(features="Fonctions", guides="Guides", home="Accueil", guide="Guide du clipping", how="Comment ça marche", pricing="Prix", faq="FAQ",
               download="Télécharger gratuitement pour Windows", download_short="Télécharger", pro="Passer Pro — 39 € une fois", menu="Menu",
               skip="Aller au contenu", updated="Mis à jour le", by="Par", contents="Sommaire",
               questions="Questions", related="Pages liées", homepage="Accueil d’Unclipped en français", home_path="/fr/"),
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def slug(s: str) -> str:
    s = strip_tags(s).lower()
    s = re.sub(r"[’'`]", "", s)
    return re.sub(r"[^a-z0-9àâçéèêëîïôûùüÿœ]+", "-", s).strip("-")


def picture(key: str, first: bool = False) -> str:
    stem, w, h, alt = IMG[key]
    load = ' loading="eager" fetchpriority="high" decoding="async"' if first else ' loading="lazy" decoding="async"'
    return (f'<picture><source srcset="/assets/img/{stem}.webp" type="image/webp">'
            f'<img src="/assets/img/{stem}.png" width="{w}" height="{h}"{load} alt="{esc(alt)}"></picture>')


def ld(obj) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


ICONS = ('<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
         '<link rel="icon" href="/assets/img/icon-48.png" sizes="48x48" type="image/png">\n'
         '<link rel="icon" href="/assets/img/icon-192.png" sizes="192x192" type="image/png">\n'
         '<link rel="icon" href="/assets/img/icon-512.png" sizes="512x512" type="image/png">\n'
         '<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">')


def header(lang="en") -> str:
    t = T[lang]
    hp = t["home_path"]
    guide = "/guide/" if lang == "en" else "/fr/guide-clipping/"
    nav = [("/features/", t["features"]), ("/pricing/" if lang == "en" else hp + "#pricing", t["pricing"]),
           (guide, t["guides"]), (hp + "#faq", t["faq"])]
    switch = ""
    links = "\n".join(f'      <a href="{h}">{x}</a>' for h, x in nav)
    menu = "\n".join(f'        <a href="{h}">{x}</a>' for h, x in nav)
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{hp}" aria-label="{esc(t["homepage"])}">
      <svg viewBox="0 0 48 48" aria-hidden="true"><path d="M11 9V27a13 13 0 0 0 26 0V9" fill="none" stroke="#EDEBE6" stroke-width="7"/><path d="M7.5 9.5H18M30 9.5H40.5" stroke="#EDEBE6" stroke-width="7"/><circle cx="24" cy="25" r="5" fill="#FFB020"/></svg>
      <span class="wordmark" translate="no">UNCLIPPED</span>
    </a>
    <nav class="nav" aria-label="Main">
{links}
      {switch}
      <a class="btn btn-primary nav-download" href="/#download" data-track="nav-download">{t["download_short"]}</a>
    </nav>
    <details class="menu">
      <summary>{t["menu"]}</summary>
      <nav class="menu-panel" aria-label="Main">
{menu}
        {switch}
        <a href="{GO_PRO}" data-track="get-pro">{t["pro"]}</a>
      </nav>
    </details>
  </div>
</header>'''


def hreflang_links(alternates) -> str:
    if not alternates:
        return ""
    out = [f'<link rel="alternate" hreflang="{lg}" href="{SITE_URL}{p}">' for lg, p in alternates.items()]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{alternates["en"]}">')
    return "\n".join(out) + "\n"


def head(title, desc, path, jsonld, lang="en", alternates=None, og_type="article") -> str:
    url = SITE_URL + path
    blocks = "\n".join(ld(o) for o in jsonld)
    locale = "en_US" if lang == "en" else "fr_FR"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var u=navigator.userAgent||"",d=navigator.userAgentData,p=(d&&d.platform)||navigator.platform||"";if(/Android|iPhone|iPad|iPod|Mobile/i.test(u)||(d&&d.mobile)||!(/Win/i.test(p)||/Windows/i.test(u)))document.documentElement.classList.add("not-windows")}})()</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{hreflang_links(alternates)}<meta name="theme-color" content="#0E0F11">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{locale}">
<meta property="og:site_name" content="{esc(FULL_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE_URL}/assets/img/og.png">
{ICONS}
<link rel="preload" href="/assets/fonts/BarlowCondensed-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
{blocks}
</head>
<body>
'''


# ---------------------------------------------------------------------------------------------- rendering

def render_block(b) -> str:
    if isinstance(b, str):
        return f"<p>{b}</p>"
    kind = b[0]
    if kind in ("ul", "ol"):
        return f"<{kind}>" + "".join(f"<li>{x}</li>" for x in b[1]) + f"</{kind}>"
    if kind == "h3":
        return f"<h3>{esc(b[1])}</h3>"
    if kind == "img":
        return f'<figure class="doc-shot">{picture(b[1])}<figcaption>{esc(b[2])}</figcaption></figure>'
    if kind == "table":
        heads, rows = b[1], b[2]
        th = "".join(f'<th scope="col">{esc(h) if h else "<span class=sr-only>Feature</span>"}</th>' for h in heads)
        body = "".join("<tr>" + f'<th scope="row">{esc(r[0])}</th>' + "".join(f"<td>{esc(c)}</td>" for c in r[1:]) + "</tr>"
                       for r in rows)
        return f'<div class="table-scroll"><table class="doc-table"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'
    raise ValueError(b)


def sections_html(sections) -> str:
    return "\n".join(f'<h2 id="{slug(h)}">{esc(h)}</h2>\n' + "\n".join(render_block(b) for b in blocks)
                     for h, blocks in sections)


def toc_html(sections, lang) -> str:
    items = "".join(f'<li><a href="#{slug(h)}">{esc(h)}</a></li>' for h, _ in sections)
    return f'<nav class="toc" aria-label="{T[lang]["contents"]}"><h2>{T[lang]["contents"]}</h2><ol>{items}</ol></nav>'


def crumbs(trail):
    vis = " / ".join(f'<a href="{p}">{esc(n)}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{esc(n)}</span>'
                     for i, (n, p) in enumerate(trail))
    obj = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + p} for i, (n, p) in enumerate(trail)]}
    return f'<nav class="crumbs" aria-label="Breadcrumb">{vis}</nav>', obj


def faq_obj(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]}


def faq_html(faq, lang, cls="doc-faq") -> str:
    items = "".join(f"<details><summary>{esc(q)}</summary><div><p>{a if '<a ' in a else esc(a)}</p></div></details>" for q, a in faq)
    return (f'<section class="{cls}" aria-labelledby="faq-title"><h2 id="faq-title">{T[lang]["questions"]}</h2>'
            f'<div class="faq">{items}</div></section>')


def callout_html(p) -> str:
    return f'<aside class="callout">{p["callout"]}</aside>' if p.get("callout") else ""


def article_obj(p, lang):
    return {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"],
            "inLanguage": lang, "author": {"@type": "Person", "name": AUTHOR, "url": SITE_URL + "/about/"},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL,
                          "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/img/icon-512.png"}},
            "datePublished": PUBLISHED, "dateModified": TODAY, "mainEntityOfPage": SITE_URL + p["path"],
            "image": SITE_URL + "/assets/img/og.png"}


def byline(lang, author=True) -> str:
    t = T[lang]
    a = f' · {t["by"]} <a href="/about/">{AUTHOR}</a>' if author else ""
    return f'<p class="updated">{t["updated"]} <time datetime="{TODAY}">{DATE_TEXT[lang]}</time>{a}</p>'


def cta(lang) -> str:
    return build_v12.cta_block(sys.modules[__name__], lang)


ALL = {}  # path -> short label, for related links


def related(p, lang) -> str:
    guide = "/guide/" if lang == "en" else "/fr/guide-clipping/"
    targets = [guide] + [x for x in p.get("neighbours", []) if x != guide]
    targets = [x for x in targets if x != p["path"]]
    items = "".join(f'<li><a href="{x}">{esc(ALL[x])}</a></li>' for x in targets)
    return f'<nav class="related" aria-label="{T[lang]["related"]}"><h2>{T[lang]["related"]}</h2><ul>{items}</ul></nav>'


def content_page(p) -> str:
    lang = p.get("lang", "en")
    t = T[lang]
    guide_path = "/guide/" if lang == "en" else "/fr/guide-clipping/"
    trail = [(t["home"], t["home_path"])]
    if p["path"] != guide_path:
        trail.append((t["guide"], guide_path))
    trail.append((p["short"], p["path"]))
    crumb_html, crumb_o = crumbs(trail)
    jsonld = [faq_obj(p["faq"]), crumb_o, article_obj(p, lang)]
    toc = toc_html(p["sections"], lang) if p.get("toc") else ""
    body = f'''{header(lang)}
<main id="main" class="paper doc">
  <div class="wrap"><article class="doc-inner">
    {crumb_html}
    <h1>{esc(p["h1"])}</h1>
    {byline(lang)}
    {callout_html(p)}
    <p class="lead-answer">{esc(p["intro"])}</p>
    <figure class="doc-shot">{picture(p["image"], first=True)}</figure>
    {toc}
{sections_html(p["sections"])}
    {cta(lang)}
    {faq_html(p["faq"], lang)}
    {related(p, lang)}
  </article></div>
</main>
<!--FOOTER-->
</body>
</html>
'''
    return head(p["title"], p["desc"], p["path"], jsonld, lang, p.get("alternates")) + body


ABOUT = dict(path="/about/", short="About", title="About Unclipped and its developer, Mohamed Jennane",
             desc="Who makes Unclipped, why it exists and how its detection works: voice and chat spikes, and the Twitch clips that already cover each moment.",
             h1="About Unclipped")


def about_page():
    p = ABOUT
    crumb_html, crumb_o = crumbs([("Home", "/"), ("About", "/about/")])
    page_o = {"@context": "https://schema.org", "@type": "AboutPage", "name": p["title"], "url": SITE_URL + p["path"],
              "dateModified": TODAY,
              "mainEntity": {"@type": "Person", "name": AUTHOR, "jobTitle": "Independent developer",
                             "email": "mailto:" + SUPPORT, "url": SITE_URL + "/about/",
                             "sameAs": ["https://github.com/mohamedjennane53-design"]}}
    body = f'''{header()}
<main id="main" class="paper doc">
  <div class="wrap"><article class="doc-inner">
    {crumb_html}
    <h1>About Unclipped</h1>
    {byline("en", author=False)}
    <figure class="doc-shot">{picture("results", first=True)}</figure>
{sections_html(ABOUT_SECTIONS)}
    {cta("en")}
  </article></div>
</main>
<!--FOOTER-->
</body>
</html>
'''
    return head(p["title"], p["desc"], p["path"], [page_o, crumb_o], og_type="website") + body


CHANGELOG = dict(path="/changelog/", title="Unclipped changelog: versions and release dates",
                 desc="Every Unclipped release for Windows 10 and 11, newest first, with its release date and what changed in it. Updated at each new version.")
RELEASES = [  # newest first: (version, ISO date, readable date, [changes])
    ("1.2.0", "2026-12-03", "December 3, 2026", [
        "Search chat: type a word, an emote or a quoted phrase to see when the chat said it, and add a peak as a moment.",
        "Export history: an Exported badge on moments you already exported, a warning before exporting them again, and a list of every export.",
        "Cover images (Pro): 3 JPG covers next to each MP4, with an optional title.",
        "Smart trim (Pro): clips start at the start of a sentence just before the action and end at the end of a sentence.",
        "Remove silences (Pro, MP4): jump cuts in the silent parts, never during a chat burst or the peak.",
        "Show chat on clip (Pro, MP4): the real chat messages scroll on the clip, with Twitch, 7TV, BTTV and FFZ emotes on Twitch VODs.",
        "Discord notifications (Pro): a message on your own Discord when the live mode saves a moment or an analysis is done.",
        "VOD queue (Pro): analyze several VODs one after the other, with optional auto-export and sleep or shut down at the end.",
        "Clip views: hover a clip count to see the total views, click it to open the most viewed clip; Kick clip counts kept for 24 hours.",
        "Includes 1.1.0: audio normalized to −14 LUFS, TikTok, Shorts and Reels presets, your handle on the clips (Pro) and clearer error messages.",
        "Faster Twitch downloads: a 4-hour VOD’s audio in 85 s instead of 286 s on our test, and faster exports.",
        "Fixes: readable buttons in Windows dialogs, the number box arrow, and Kick VODs after Kick changed its video links.",
    ]),
    ("1.0.1", "2026-12-02", "December 2, 2026", ["Sharper MP4 exports: finer H.264 encode, and 9:16 clips are now 1080×1920.",
                                                 "Windows 10/11, 64-bit. A SHA-256 checksum is published with the installer."]),
    ("1.0.0", "2026-12-02", "December 2, 2026", ["First release."]),
]


def changelog_page():
    p = CHANGELOG
    crumb_html, crumb_o = crumbs([("Home", "/"), ("Changelog", "/changelog/")])
    items = "\n".join(
        f'<section class="release"><h2>Version {v}</h2><p class="updated"><time datetime="{iso}">{d}</time></p><ul>'
        + "".join(f"<li>{esc(c)}</li>" for c in changes) + "</ul></section>" for v, iso, d, changes in RELEASES)
    body = f'''{header()}
<main id="main" class="paper doc">
  <div class="wrap"><article class="doc-inner">
    {crumb_html}
    <h1>Changelog</h1>
    {byline("en", author=False)}
    <p>Every release of Unclipped, newest first. Download the latest version from the <a href="/">Unclipped home page</a>.</p>
{items}
  </article></div>
</main>
<!--FOOTER-->
</body>
</html>
'''
    return head(p["title"], p["desc"], p["path"], [crumb_o], og_type="website") + body


FR_HOME = dict(path="/fr/", title="Unclipped – Outil de clipping Twitch et Kick",
               desc="Appli Windows de clipping pour les VODs Twitch, Kick et YouTube : trouvez les moments sans clip Twitch et exportez vers Premiere, Resolve ou CapCut.",
               alternates={"en": "/", "fr": "/fr/"})


def fr_home():
    p = FR_HOME
    t = T["fr"]
    faq = "".join(f"<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>" for q, a in FR_HOME_FAQ)
    NO = '<span class="no" aria-hidden="true">—</span><span class="sr-only">Non inclus</span>'
    smart = "Windows peut afficher un avertissement SmartScreen car l’appli est récente. Cliquez sur « Informations complémentaires » puis « Exécuter quand même »."
    dl = build_v12.cta_block(sys.modules[__name__], "fr")
    body = f'''{header("fr")}
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="wrap">
      <p class="eyebrow">Outil de clipping Twitch et Kick</p>
      <h1 id="hero-title">Trouvez les moments de stream sans clip Twitch.</h1>
      <div class="hero-body">
        <p>Moins de doublons, plus de vues. Unclipped repère les pics de voix et de chat dans une VOD et montre lesquels ont déjà des clips Twitch.</p>
        {dl}
      </div>
      <figure class="hero-video">
        <video class="hero-loop" autoplay muted loop playsinline preload="metadata" width="1280" height="720"
               poster="/assets/img/unclipped-hero-poster.jpg"
               aria-label="Boucle de 10 secondes de l’appli Unclipped : un lien de VOD est collé, les moments apparaissent, l’un est marqué No Twitch clips yet, puis il est exporté.">
          <source data-src="/assets/video/hero-loop.webm" type="video/webm">
          <source data-src="/assets/video/hero-loop.mp4" type="video/mp4">
        </video>
        <button class="loop-toggle" type="button" aria-pressed="false" hidden>Pause</button>
        <figcaption>La vraie appli (en anglais), en boucle de 10 secondes, sans son.</figcaption>
      </figure>
    </div>
  </section>

  <section class="section why" aria-labelledby="why-title">
    <div class="wrap why-grid">
      <h2 id="why-title">Pourquoi les doublons font mal</h2>
      <div>
        <p>Quand des dizaines de clippeurs publient le même moment, les plateformes enterrent les copies. Unclipped montre quels moments n’ont pas encore de clip Twitch, pour que vous choisissiez en connaissance de cause.</p>
        <p>Il analyse toute la VOD, y compris les dernières heures que la plupart des clippeurs sautent.</p>
        <p><a href="/fr/guide-clipping/">Lire le guide complet du clipping de streams</a></p>
      </div>
    </div>
  </section>

  <section class="section" id="how-it-works" aria-labelledby="how-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="how-title">Comment ça marche</h2>
        <p>Trois étapes, les mêmes qu’en haut de l’appli (l’interface est en anglais).</p>
      </div>
      <ol class="steps">
        <li class="step"><span class="step-n" aria-hidden="true">1</span><div><h3>Collez un lien de stream</h3><p>Copiez le lien d’une VOD Twitch, Kick ou YouTube et collez-le. Unclipped lit l’audio du stream et le replay du chat. Vous pouvez aussi ouvrir un fichier vidéo de votre PC.</p></div>
          <figure class="shot">{picture("paste")}</figure></li>
        <li class="step step-pick"><span class="step-n" aria-hidden="true">2</span><div><h3>Choisissez vos moments</h3><p>Jusqu’à 50 moments par analyse (30 par défaut). Chacun dit pourquoi il est remonté et quels signaux ont réagi, avec une miniature et un numéro qui ne change pas.</p><p>Cliquez sur un moment pour le prévisualiser, recadrez son début et sa fin, gardez-le ou passez. Le clavier marche aussi.</p></div>
          <figure class="shot">{picture("moments")}</figure></li>
        <li class="step step-export"><span class="step-n" aria-hidden="true">3</span><div><h3>Exportez vers votre logiciel</h3><p>Exportez les moments gardés en timeline Premiere Pro ou DaVinci Resolve, ou en fichiers MP4 pour CapCut et tout autre logiciel, en vertical 9:16 si besoin.</p></div>
          <figure class="shot">{picture("export")}</figure></li>
      </ol>
    </div>
  </section>

  <section class="section" aria-labelledby="measures-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="measures-title">Ce qu’il mesure</h2>
        <p>Unclipped ne devine pas ce qui est drôle. Il mesure des choses que vous pouvez vérifier vous-même.</p>
      </div>
      <dl class="measures">
        <dt>La voix du streamer, pas le jeu</dt><dd><p>La voix est séparée des bruits du jeu comme les explosions et les tirs : une fusillade seule ne compte pas comme une réaction.</p></dd>
        <dt>Les réactions du chat, dans toutes les langues</dt><dd><p>Messages en majuscules, même message recopié, nombre de personnes qui écrivent en même temps, mots qui explosent. Pas de liste de mots : ça marche dans toutes les langues.</p></dd>
        <dt>Comparé à ce stream uniquement</dt><dd><p>Chaque signal est comparé au niveau normal du stream analysé, pas aux autres streamers.</p></dd>
        <dt>Les clips Twitch existants</dt><dd><p>Chaque moment affiche combien de clips Twitch le couvrent. Ce sont des minimums, et seuls les clips Twitch et Kick sont comptés : TikTok, YouTube Shorts et les autres reposts ne sont pas vus.</p></dd>
      </dl>
    </div>
  </section>

  <section class="section live" aria-labelledby="live-title">
    <div class="wrap live-grid">
      <div class="live-card">
        <p class="pro-badge">Pro</p>
        <h2 id="live-title">Mode Live</h2>
        <p class="live-lead">Suivez jusqu’à 2 chaînes Twitch ou Kick en direct et récupérez les pics pendant que le stream tourne.</p>
        <ul class="facts">
          <li><strong>Enregistré en MP4</strong> sur votre PC environ 15 secondes après le pic.</li>
          <li><strong>Clips Twitch comptés</strong> au fil du live, mis à jour chaque minute.</li>
          <li><strong>Une notification Windows</strong> à chaque nouveau moment.</li>
          <li><strong>Les pubs Twitch</strong> ne sont jamais enregistrées dans vos moments.</li>
        </ul>
      </div>
    </div>
  </section>

  <div class="paper">
    <section class="section" id="pricing" aria-labelledby="pricing-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="pricing-title">Prix</h2>
          <p>Essayez gratuitement sur une VOD par semaine. Payez une fois pour tout le reste.</p>
        </div>
        <div class="table-scroll">
          <table class="pricing-table">
            <thead><tr><th scope="col"><span class="sr-only">Fonction</span></th><th scope="col">Gratuit</th><th scope="col" class="col-pro">Pro</th></tr></thead>
            <tbody>
              <tr><th scope="row">Prix</th><td><span class="price">0 €</span></td><td class="col-pro"><span class="price">39 €</span><span class="price-was">39 € une seule fois. TVA ajoutée au paiement selon le pays.</span><span class="price-was">Licence à vie avec toutes les mises à jour v1.x.</span><span class="price-was">Fonctionne sur 2 PC.</span></td></tr>
              <tr><th scope="row">Analyses de VOD</th><td>1 par semaine (la première entièrement débloquée)</td><td class="col-pro">Illimitées</td></tr>
              <tr><th scope="row">1re analyse entièrement débloquée (tout Pro pour cette VOD, non comptée)</th><td>Inclus</td><td class="col-pro">Inclus</td></tr>
              <tr><th scope="row">Moments</th><td>10 moments débloqués sur 20</td><td class="col-pro">Jusqu’à 50 par analyse (30 par défaut)</td></tr>
              <tr><th scope="row">Clips Twitch et Kick existants</th><td>Compteur : combien de moments n’ont pas de clip, sans dire lesquels</td><td class="col-pro">Sur chaque moment, avec les vues</td></tr>
              <tr><th scope="row">Sous-titres auto, zoom sur le visage, son −14 LUFS</th><td>Inclus</td><td class="col-pro">Inclus</td></tr>
              <tr><th scope="row">Chat incrusté, coupe intelligente, suppression des blancs, @pseudo, couvertures</th><td>{NO}</td><td class="col-pro">Inclus</td></tr>
              <tr><th scope="row">File d’attente, notifications Discord</th><td>{NO}</td><td class="col-pro">Inclus</td></tr>
              <tr><th scope="row">Idées d’accroche</th><td>{NO}</td><td class="col-pro">Incluses</td></tr>
              <tr><th scope="row">Exports</th><td>3 clips MP4 par VOD en 720p</td><td class="col-pro">Tous : Premiere Pro, DaVinci Resolve, MP4 en 1080p et 9:16, mode TikTok 61 s</td></tr>
              <tr><th scope="row">Mode Live</th><td>{NO}</td><td class="col-pro">2 chaînes Twitch ou Kick à la fois</td></tr>
              <tr><th scope="row">PC</th><td>Illimité</td><td class="col-pro">2</td></tr>
            </tbody>
          </table>
        </div>
        <div class="pricing-after">
          <p>Les paiements sont traités par Freemius, notre vendeur officiel (merchant of record).</p>
          <p>Remboursement sous 14 jours. Voir la <a href="/refund.html" hreflang="en">politique de remboursement</a> (en anglais).</p>
        </div>
      </div>
    </section>

    <section class="section" id="faq" aria-labelledby="faq-title">
      <div class="wrap">
        <div class="section-head"><h2 id="faq-title">FAQ</h2></div>
        <div class="faq">{faq}</div>
      </div>
    </section>
  </div>

  <section class="section download" aria-labelledby="download-title">
    <div class="wrap">
      <h2 id="download-title">Essayez-le sur votre prochaine VOD</h2>
      <p>Commencez avec la version gratuite. Votre première analyse est entièrement débloquée.</p>
      {dl}
      <p><a href="/fr/gagner-argent-clipping/">Comment gagner de l’argent avec le clipping</a></p>
    </div>
  </section>
</main>
<!--FOOTER-->
<div class="sticky-cta"><a class="btn btn-primary" href="{GO_DOWNLOAD}" data-track="download">{t["download"]}</a></div>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    jsonld = [faq_obj(FR_HOME_FAQ)]
    return head(p["title"], p["desc"], p["path"], jsonld, "fr", p["alternates"], og_type="website") + body


def footer(lang="en") -> str:
    product = [("/", "Home"), ("/features/", "Features"), ("/pricing/", "Pricing"), ("/about/", "About"), ("/changelog/", "Changelog"),
               (check_page.PATH, "Twitch VOD clip checker")]
    guides = [("/guide/", "Clipping guide")] + [(p["path"], p["short"]) for p in TOPICS + NEW if p["path"] != "/best-clipping-tools/"]         + [(DISCORD["path"], "Discord notifications")]
    compare = [("/best-clipping-tools/", "Best clipping tools")] + [(p["path"], p["short"]) for p in VS]
    legal = [("/terms.html", "Terms"), ("/privacy.html", "Privacy"), ("/refund.html", "Refunds"), ("/legal.html", "Legal notice")]
    fr = [("/fr/", "Accueil"), ("/fr/guide-clipping/", "Guide du clipping"), ("/fr/gagner-argent-clipping/", "Gagner de l’argent avec le clipping")]

    def col(title, links, lg=None):
        attr = f' lang="{lg}"' if lg and lg != lang else ""
        return (f'<div{attr}><h2 class="footer-title">{title}</h2><ul class="footer-list">'
                + "".join(f'<li><a href="{h}">{esc(x)}</a></li>' for h, x in links) + "</ul></div>")
    cols = col("Unclipped", product, "en") + col("Guides", guides, "en") + col("Compare", compare, "en") + col("Legal", legal, "en") + col("En français", fr, "fr")
    small = ("Payments are processed by Freemius, our merchant of record. Twitch, Kick, YouTube, Premiere Pro, DaVinci Resolve, "
             "CapCut and TikTok are trademarks of their owners. Unclipped isn’t affiliated with them.")
    return f'''<footer class="site-footer">
  <div class="wrap">
    <nav class="footer-cols" aria-label="Footer">{cols}</nav>
    <div class="footer-grid" lang="en">
      <p class="footer-support"><a href="mailto:{SUPPORT}">Support: {SUPPORT}</a> <a class="footer-discord" href="{DISCORD_URL}" rel="noopener" target="_blank">{DISCORD_ICON}Discord</a></p>
      <p>© 2026 Unclipped</p>
      <p class="footer-small">{small}</p>
    </div>
  </div>
</footer>'''


# ---------------------------------------------------------------------------------------------- home page

DEMO_CLIPS = [  # checked frame by frame in assets/video/demo-40s.mp4: (name, start s, end s)
    ("Paste a Twitch or YouTube VOD link", 4, 9),
    ("Voice and chat spikes, each with its reason", 9, 19),
    ("Moments with no Twitch clips yet", 19, 22),
    ("Preview a moment in the app", 25, 30),
    ("Export to Premiere Pro, DaVinci Resolve or a 9:16 MP4", 30, 36),
]
HOME_DESC = ("Windows clipping tool for Twitch, Kick and YouTube VODs. Find moments with no Twitch clips yet and export "
             "to Premiere, Resolve or CapCut.")
LEGAL_DESC = {
    "terms.html": "Terms of use and license for Unclipped, the Windows clipping app: free version, Pro license on 2 PCs, allowed use, payments and refunds.",
    "privacy.html": "Unclipped’s privacy policy: the app runs on your PC and sends nothing to us; the site uses cookieless Cloudflare Web Analytics; Freemius takes payments.",
    "refund.html": "Unclipped Pro refund policy: a full refund within 14 days of purchase, on request by email, processed through Freemius, our merchant of record.",
    "legal.html": "Legal notice for getunclipped.app: publisher Mohamed Jennane, contact email, hosting by GitHub Pages, payments by Freemius and trademark notes.",
}


def home_jsonld(index_html: str) -> list:
    faq = []
    for q, a in re.findall(r"<details>\s*<summary>(.*?)</summary>\s*<div>(.*?)</div>\s*</details>", index_html, re.S):
        faq.append((strip_tags(q), re.sub(r"\s+", " ", strip_tags(a))))
    desc = ("Windows 10/11 app for clippers. Paste a Twitch, Kick or YouTube VOD link, or open a video file: Unclipped "
            "finds the voice and chat spikes and shows how many Twitch clips already cover each moment. Exports to "
            "Premiere Pro, DaVinci Resolve and MP4.")
    app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": SITE_NAME,
           "alternateName": FULL_NAME, "operatingSystem": "Windows 10, Windows 11",
           "applicationCategory": "MultimediaApplication", "url": SITE_URL, "downloadUrl": DOWNLOAD_URL,
           "image": SITE_URL + "/assets/img/og.png", "description": desc,
           "offers": [
               {"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "EUR", "url": SITE_URL + "/#pricing"},
               {"@type": "Offer", "name": "Pro (lifetime license)", "price": "39", "priceCurrency": "EUR", "url": CHECKOUT_URL},
           ]}
    org = {"@context": "https://schema.org", "@type": "Organization", "name": SITE_NAME, "url": SITE_URL,
           "logo": SITE_URL + "/assets/img/icon-512.png", "email": SUPPORT,
           "founder": {"@type": "Person", "name": AUTHOR, "url": SITE_URL + "/about/"},
           "sameAs": [DISCORD_URL]}  # add TikTok, YouTube, GitHub profiles when available
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "alternateName": FULL_NAME,
            "url": SITE_URL, "inLanguage": ["en", "fr"]}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Unclipped demo (40 seconds)",
             "description": "A 40-second demo of Unclipped: paste a VOD link, see the voice and chat spikes, check which moments have Twitch clips, preview a moment and export it.",
             "thumbnailUrl": SITE_URL + "/assets/img/unclipped-demo-poster.jpg", "uploadDate": "2026-11-19",
             "duration": "PT40S", "contentUrl": SITE_URL + "/assets/video/demo-40s.mp4",
             "hasPart": [{"@type": "Clip", "name": n, "startOffset": s, "endOffset": e,
                          "url": f"{SITE_URL}/assets/video/demo-40s.mp4#t={s}"} for n, s, e in DEMO_CLIPS]}
    return [app, org, site, video, faq_obj(faq)]


def sync_head(text: str, name: str) -> str:
    """Hand-written pages: absolute URLs on SITE_URL, description, twitter card, hreflang on the home page."""
    text = re.sub(r'((?:rel="canonical" href|property="og:(?:url|image)" content|name="twitter:image" content)=")'
                  r'(https?://[^/"]+(?:/unclipped)?)(/[^"]*)?', lambda m: m.group(1) + SITE_URL + (m.group(3) or "/"), text)
    desc = HOME_DESC if name == "index.html" else LEGAL_DESC.get(name)
    if desc:
        text = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', text, count=1)
        if name != "index.html":
            text = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', text, count=1)
        else:
            text = re.sub(r'<meta (property="og:description"|name="twitter:description") content="[^"]*">',
                          lambda m: f'<meta {m.group(1)} content="{esc(desc)}">', text)
    if name != "index.html" and 'name="twitter:card"' not in text:
        text = text.replace('<meta property="og:image"', '<meta name="twitter:card" content="summary_large_image">\n<meta property="og:image"', 1)
    if name == "index.html":
        links = hreflang_links({"en": "/", "fr": "/fr/"})
        text = re.sub(r"<!-- HREFLANG -->.*?<!-- /HREFLANG -->\n", "", text, flags=re.S)
        text = text.replace('<meta name="theme-color"', "<!-- HREFLANG -->\n" + links + "<!-- /HREFLANG -->\n" + '<meta name="theme-color"', 1)
    return text


def main():
    ALL.update({"/": "Unclipped home page", "/fr/": "Accueil d’Unclipped en français", "/about/": "About Unclipped",
                "/features/": "All Unclipped features", "/pricing/": "Unclipped pricing"})
    ALL["/guide/"] = "The complete guide to clipping streams in 2026"
    for p in TOPICS + NEW + VS + [FR_GUIDE, FR_MONEY]:
        ALL[p["path"]] = p["h1"] if p["path"].startswith("/fr/") else p["short"]
    ALL["/fr/guide-clipping/"] = "Le guide complet du clipping de streams"

    ALL[DISCORD["path"]] = "Discord notifications setup"
    pages = [GUIDE] + TOPICS + NEW + VS + [DISCORD, FR_GUIDE, FR_MONEY]
    generated = {p["path"]: content_page(p) for p in pages}
    generated["/about/"] = about_page()
    generated["/changelog/"] = changelog_page()
    generated["/fr/"] = fr_home()
    me = sys.modules[__name__]
    generated["/features/"] = build_v12.features_page(me)
    generated["/pricing/"] = build_v12.pricing_page(me)
    generated["/"] = build_v12.home(me)
    for path, text in generated.items():
        f = ROOT / path.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(with_analytics(text.replace("<!--FOOTER-->", footer("fr" if path.startswith("/fr/") else "en"))),
                     encoding="utf-8", newline="\n")
    for rel, target, title, heading in (("go/download", DOWNLOAD_URL, "Downloading Unclipped", "Starting your download…"),
                                        ("go/pro", CHECKOUT_URL, "Opening checkout", "Opening the secure checkout…")):
        f = ROOT / rel / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(go_page(target, title, heading), encoding="utf-8", newline="\n")
    # the clip checker: no analytics beacon on this page (no third-party script while the tool is used)
    f = ROOT / check_page.PATH.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(check_page.page(me).replace("<!--FOOTER-->", footer("en")), encoding="utf-8", newline="\n")

    for name in ["terms.html", "privacy.html", "refund.html", "legal.html", "404.html"]:
        f = ROOT / name
        t = sync_head(f.read_text(encoding="utf-8"), name)
        t = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer(), t, count=1, flags=re.S)
        t = re.sub(r'<a class="skip" href="#main">.*?</header>', lambda m: header("en"), t, count=1, flags=re.S)
        if name == "index.html":
            blocks = "\n".join(ld(o) for o in home_jsonld(t))
            t = re.sub(r"<!-- JSONLD:START -->.*?<!-- JSONLD:END -->",
                       lambda m: "<!-- JSONLD:START -->\n" + blocks + "\n<!-- JSONLD:END -->", t, count=1, flags=re.S)
        f.write_text(with_analytics(t), encoding="utf-8", newline="\n")

    public = ["/", check_page.PATH, "/features/", "/pricing/", "/fr/"] + [p["path"] for p in pages] + ["/about/", "/changelog/",
                                                           "/terms.html", "/privacy.html", "/refund.html", "/legal.html"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE_URL}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in public)
        + "</urlset>\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8", newline="\n")

    from content_home import FEATURES as _F

    def plan_txt(pl):
        return pl.capitalize() if isinstance(pl, str) else f"Free: {pl['free']}; Pro: {pl['pro']}"
    features_md = chr(10).join(f"- {f['name']} ({plan_txt(f['plan'])}): {f['short']}" for f in _F)

    def lines(ps):
        return "".join(f"- [{p['h1']}]({SITE_URL}{p['path']})\n" for p in ps)
    llms = f"""# {FULL_NAME}

> Unclipped is a Windows 10/11 app that analyzes a Twitch, Kick or YouTube VOD (or a local video file) and finds the spikes in the streamer's voice and in the chat. For each moment, it shows how many Twitch clips already cover it, so clippers can see which moments have no Twitch clips yet.

## Who it is for
Clippers (including clippers on paid clipping campaigns) and streamers who clip their own streams.

## Features (version {build_v12.VERSION}; Free = in the free version, Pro = Pro only)
{features_md}

## Pricing
- Free: 1 analysis per week (the first one fully unlocked), 10 of 20 moments unlocked, 3 MP4 clips per VOD in 720p.
- Pro: 39 EUR one-time, VAT added at checkout where applicable. Works on 2 PCs, all v1.x updates, 14-day refund. Payments by Freemius.

## What it does not do
- No Mac or Linux version (Windows 10/11 only).
- Only counts Twitch and Kick clips: reposts on TikTok, YouTube Shorts or other platforms are not seen, and counts are minimums.
- Does not upload anything: the analysis runs on the user's PC.
- Does not post clips, is not a timeline editor, and does not promise views or earnings.
- No GPU needed; auto captions download a ~480 MB speech model once.

## Main pages
- [Home]({SITE_URL}/)
- [Features]({SITE_URL}/features/)
- [Pricing]({SITE_URL}/pricing/)
- [Twitch VOD clip checker (free, in the browser)]({SITE_URL}{check_page.PATH})
- [About]({SITE_URL}/about/)
- [Changelog]({SITE_URL}/changelog/)
- [Discord notifications setup]({SITE_URL}/guide/discord-notifications/)
- [{GUIDE['h1']}]({SITE_URL}{GUIDE['path']})

## Guides
{lines(TOPICS + [p for p in NEW if p['path'] != '/best-clipping-tools/'])}
## Comparisons
{lines([p for p in NEW if p['path'] == '/best-clipping-tools/'] + VS)}
## In French
- [Accueil]({SITE_URL}/fr/)
{lines([FR_GUIDE, FR_MONEY])}
## Legal
- [Terms]({SITE_URL}/terms.html)
- [Privacy]({SITE_URL}/privacy.html)
- [Refunds]({SITE_URL}/refund.html)

## Links
- Download: {DOWNLOAD_URL}
- Buy Pro: {CHECKOUT_URL}

## Contact
Community & support: {DISCORD_URL}
{SUPPORT} (made by {AUTHOR})
"""
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8", newline="\n")
    print("built", len(generated), "generated pages,", len(public), "URLs in the sitemap")


if __name__ == "__main__":
    main()
