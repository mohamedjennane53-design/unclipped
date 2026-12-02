"""Build helper for getunclipped.app (static site, GitHub Pages).

Run from the repo root:  python tools/build.py
It (re)writes: the generated pages (about, guide, SEO pages, comparisons, changelog), the shared footer of every page,
the absolute URLs in the <head> of the hand-written pages, the JSON-LD of the home page, sitemap.xml, robots.txt
and llms.txt. SITE_URL is the only place where the site's address is written.
"""

import html
import json
import re
from pathlib import Path

SITE_URL = "https://getunclipped.app"  # no trailing slash
SITE_NAME = "Unclipped"
FULL_NAME = "Unclipped – Twitch clipping tool"
DOWNLOAD_URL = "https://github.com/mohamedjennane53-design/unclipped/releases/latest/download/Unclipped-Setup.exe"
CHECKOUT_URL = "https://checkout.freemius.com/product/45672/plan/80470/?pricing_id=121643"
SUPPORT = "unclippedsupport@gmail.com"
AUTHOR = "Mohamed Jennane"
TODAY = "2026-12-02"
UPDATED = "December 2026"
PUBLISHED = "2026-12-02"
PART = 3  # which parts of the SEO plan are live (1: base, 2: content pages, 3: extra structured data)

ROOT = Path(__file__).resolve().parent.parent

# Real screenshots of the app (file stem -> size, alt). WebP + PNG fallback.
IMG = {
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
if PART < 3:  # file names before the descriptive renames
    IMG = {k: ({"moments": "step-pick", "results": "results", "paste": "step-paste", "export": "step-export",
                "live": "live"}[k],) + v[1:] for k, v in IMG.items()}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def picture(key: str, lazy: bool = True) -> str:
    stem, w, h, alt = IMG[key]
    lz = ' loading="lazy" decoding="async"' if lazy else ""
    return (f'<picture><source srcset="/assets/img/{stem}.webp" type="image/webp">'
            f'<img src="/assets/img/{stem}.png" width="{w}" height="{h}"{lz} alt="{esc(alt)}"></picture>')


def ld(obj) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


ICONS = ('<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
         + ('<link rel="icon" href="/assets/img/icon-48.png" sizes="48x48" type="image/png">\n'
            '<link rel="icon" href="/assets/img/icon-192.png" sizes="192x192" type="image/png">\n'
            '<link rel="icon" href="/assets/img/icon-512.png" sizes="512x512" type="image/png">\n' if PART >= 3 else "")
         + '<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">')

NAV = [("/#how-it-works", "How it works"), ("/#pricing", "Pricing"), ("/guide/", "Clipping guide"), ("/#faq", "FAQ")]


def header() -> str:
    links = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in NAV if PART >= 2 or h != "/guide/")
    menu = "\n".join(f'        <a href="{h}">{t}</a>' for h, t in NAV if PART >= 2 or h != "/guide/")
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Unclipped home page">
      <svg viewBox="0 0 48 48" aria-hidden="true"><path d="M11 9V27a13 13 0 0 0 26 0V9" fill="none" stroke="#EDEBE6" stroke-width="7"/><path d="M7.5 9.5H18M30 9.5H40.5" stroke="#EDEBE6" stroke-width="7"/><circle cx="24" cy="25" r="5" fill="#FFB020"/></svg>
      <span class="wordmark" translate="no">UNCLIPPED</span>
    </a>
    <nav class="nav" aria-label="Main">
{links}
      <a class="btn btn-primary" href="{DOWNLOAD_URL}">Download free for Windows</a>
    </nav>
    <details class="menu">
      <summary>Menu</summary>
      <nav class="menu-panel" aria-label="Main">
{menu}
        <a href="{CHECKOUT_URL}">Get Pro — 39 €</a>
      </nav>
    </details>
  </div>
</header>'''


def head(title: str, desc: str, path: str, jsonld: list, robots: str = "") -> str:
    url = SITE_URL + path
    blocks = "\n".join(ld(o) for o in jsonld)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{robots}<meta name="theme-color" content="#0E0F11">
<meta property="og:type" content="article">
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


# ------------------------------------------------------------------------------------------------
# Content pages. Each: path, title (<= 60), description (<= 155), h1, intro (answer first), sections,
# image key, faq [(q, a)], neighbours (paths). FAQ text is used for both the page and its FAQPage JSON-LD.

PAGES = []


def page(**kw):
    PAGES.append(kw)


page(path="/twitch-vod-highlight-finder/",
     title="Find the best moments in a Twitch VOD | Unclipped",
     desc="How to find the moments worth clipping in a long Twitch VOD: voice and chat spikes, and which ones already have Twitch clips.",
     h1="How to find the best moments in a Twitch VOD",
     short="Finding moments in a Twitch VOD",
     intro=("Look for the places where the streamer’s voice and the chat both spike, compared to the rest of that stream. "
            "Unclipped does this on your Windows PC: paste the VOD link and it lists up to 50 moments (30 by default), "
            "each with the reason it came up. It also shows how many Twitch clips already cover each moment, so you can "
            "see which ones have no Twitch clips yet. It doesn’t decide what’s best: it shows what spiked, and you judge."),
     image="moments",
     sections=[
         ("What to look for", [
             "A spike in the streamer’s voice: shouting, laughing, a sudden reaction. In loud games, the voice matters more than explosions or gunfire.",
             "A reaction in the chat: messages in caps, the same message spammed, many different people typing at once.",
             "A reaction that lasts. A long reaction is often easier to cut into a clip than a one-second peak.",
         ]),
         ("Doing it by hand", [
             "You can scrub the VOD, read the chat replay and check the clips tab of the channel. On a stream of several hours, this takes a long time, and the last hours are easy to skip.",
         ]),
         ("Doing it with Unclipped", [
             "Paste a Twitch, Kick or YouTube VOD link, or open a video file from your PC.",
             "Unclipped measures the voice, separated from game noise, and the chat reactions across the whole VOD. Each signal is compared to the normal level of that stream.",
             "You get a list of moments with their timecode, the reason they came up, the signals that spiked and the number of Twitch clips that already cover them. Counts are minimums, and only Twitch clips are counted.",
             "Preview a moment, trim it, then export it to Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) or as MP4 files, also in 9:16.",
         ]),
     ],
     faq=[
         ("Does Unclipped pick the best moment for me?",
          "No. It shows where the voice and the chat spiked, with the reason. You decide which moments are worth a clip."),
         ("How many moments do I get?",
          "Up to 50 moments per analysis in Pro, 30 by default. The free version unlocks 10 of 20 moments."),
         ("Does it count clips on TikTok or YouTube Shorts?",
          "No. Unclipped only counts Twitch clips, and the counts are minimums."),
     ],
     neighbours=["/duplicate-clips/", "/kick-clipping-tool/"])

page(path="/kick-clipping-tool/",
     title="Kick clipping tool: clip Kick VODs on Windows | Unclipped",
     desc="Clip Kick VODs on Windows: Unclipped finds the voice and chat spikes in a Kick VOD and exports them to Premiere Pro, DaVinci Resolve or MP4.",
     h1="Kick clipping tool: clip Kick VODs on Windows",
     short="Clipping Kick VODs",
     intro=("Paste a Kick VOD link into Unclipped, a Windows 10/11 app. It finds the spikes in the streamer’s voice and in "
            "the chat across the whole VOD, and lists the moments with the reason each one came up. You preview them, "
            "trim them and export them to Premiere Pro, DaVinci Resolve or as MP4 files, also in vertical 9:16. "
            "Clip counts only cover Twitch clips, so they don’t apply to Kick clips."),
     image="paste",
     sections=[
         ("How it works on Kick", [
             "Copy the link of a Kick VOD and paste it in the same field as Twitch and YouTube links.",
             "Unclipped measures the voice, separated from game noise, and the chat reactions: messages in caps, the same message spammed, how many people type at once.",
             "You get up to 50 moments in Pro (30 by default), each with its timecode and signals.",
         ]),
         ("Exports", [
             "Premiere Pro timeline (.xml), DaVinci Resolve timeline (.xml or .edl), or one MP4 per moment. MP4 exports can be cropped to vertical 9:16, and the TikTok mode makes every moment 61 seconds or longer.",
         ]),
         ("What it doesn’t do on Kick", [
             "It doesn’t count Kick clips: the clip counts come from Twitch only.",
             "Live mode follows Twitch channels.",
         ]),
     ],
     faq=[
         ("Does Unclipped count Kick clips?", "No. The clip counts only cover Twitch clips."),
         ("Can I export Kick moments in 9:16?", "Yes. MP4 exports can be cropped to vertical 9:16."),
         ("Does it run on Mac?", "No. Unclipped runs on Windows 10 and 11 only."),
     ],
     neighbours=["/twitch-vod-highlight-finder/", "/gta-6-clipping/"])

page(path="/duplicate-clips/",
     title="Why your clips get no views: duplicate clips | Unclipped",
     desc="When many clippers post the same stream moment, the copies compete. How to see which moments already have Twitch clips before you cut.",
     h1="Why your clips get no views: duplicate clips",
     short="Duplicate clips",
     intro=("When dozens of clippers post the same moment, the copies compete for the same viewers, and platforms bury most "
            "of them. Before you cut, check whether a moment already has Twitch clips. Unclipped shows, for each moment it "
            "finds in a VOD, how many Twitch clips already cover it, so you choose knowing what’s already out there. "
            "It can’t promise views: it tells you what exists on Twitch."),
     image="moments",
     sections=[
         ("Why the same moment gets clipped again and again", [
             "Everyone watches the same peaks: the loudest reaction, the moment the chat explodes. Those moments get clipped first, and reposted many times.",
             "Moments later in a long stream are watched less, so they are often clipped less. Unclipped scans the whole VOD, including the last hours.",
         ]),
         ("How to check before you cut", [
             "Unclipped reads the clips that exist on Twitch for the VOD and matches them to each moment.",
             "A moment shows “No Twitch clips yet” or “N Twitch clips”. The counts are minimums: Twitch may not return every clip.",
             "Only Twitch clips are counted. Reposts on TikTok, YouTube Shorts or anywhere else aren’t seen.",
         ]),
         ("What still matters", [
             "Your edit, your hook and the rules of the campaign or platform you post on. A moment with no Twitch clips is a starting point, not a guarantee.",
         ]),
     ],
     faq=[
         ("Does “No Twitch clips yet” mean the moment was never posted?",
          "No. It means Twitch returned no clips for that moment when you analyzed the VOD. Reposts on TikTok, YouTube Shorts and other platforms aren’t seen."),
         ("Will a moment with no Twitch clips get more views?",
          "There’s no guarantee. Views depend on the moment, your edit and the platform."),
         ("Why are the counts minimums?",
          "Twitch doesn’t always return every clip, so the real number can be higher."),
     ],
     neighbours=["/twitch-vod-highlight-finder/", "/whop-clipping-tool/"])

page(path="/whop-clipping-tool/",
     title="A tool for Whop and Content Rewards clippers | Unclipped",
     desc="Unclipped helps clippers on paid campaigns find stream moments and see which already have Twitch clips. Not affiliated with Whop or Content Rewards.",
     h1="A tool for Whop and Content Rewards clippers",
     short="Whop and Content Rewards clipping",
     intro=("If you clip streams for campaigns on Whop or Content Rewards, Unclipped helps with the first step: finding "
            "moments in a long VOD and seeing which ones already have Twitch clips. It runs on your Windows PC and exports "
            "to Premiere Pro, DaVinci Resolve or MP4, also in 9:16 and in 61-second clips. Unclipped isn’t affiliated "
            "with Whop or Content Rewards."),
     image="export",
     sections=[
         ("Follow the campaign’s rules", [
             "Clip only the streams the campaign allows, and follow its rules and the rules of the platforms you post on.",
             "Payouts and view counts depend on the campaign and the platform. Unclipped doesn’t promise any earnings.",
         ]),
         ("Where Unclipped helps", [
             "Finding moments: voice and chat spikes across the whole VOD, compared to the normal level of that stream.",
             "Avoiding the most clipped moments: each moment shows how many Twitch clips already cover it (minimums, Twitch only).",
             "Delivering fast: MP4 per moment, vertical 9:16, and a TikTok mode that makes every moment 61 seconds or longer.",
         ]),
     ],
     faq=[
         ("Is Unclipped affiliated with Whop or Content Rewards?", "No. Unclipped is an independent app."),
         ("Does Unclipped guarantee views or payouts?", "No. It shows measurements. Views and payouts depend on the campaign, your edit and the platform."),
         ("Can I make clips of 61 seconds or more?", "Yes. The TikTok mode makes every moment 61 seconds or longer."),
     ],
     neighbours=["/duplicate-clips/", "/gta-6-clipping/"])

page(path="/gta-6-clipping/",
     title="Find unclipped GTA 6 stream moments | Unclipped",
     desc="GTA 6 streams are loud. Unclipped separates the streamer’s voice from game noise, finds chat spikes and shows which moments have no Twitch clips yet.",
     h1="Find unclipped GTA 6 stream moments",
     short="Clipping GTA 6 streams",
     intro=("GTA 6 streams are long and loud, so gunfire and explosions can hide the real reactions. Unclipped separates the "
            "streamer’s voice from game noise, measures the chat reactions, and lists the moments that spiked. For each "
            "one, it shows how many Twitch clips already cover it, so you can find moments with no Twitch clips yet. "
            "Unclipped isn’t affiliated with Rockstar Games."),
     image="results",
     sections=[
         ("Why loud games are hard to clip", [
             "In an action game, the loudest seconds are often game sounds, not reactions. A tool that only measures volume picks up every explosion.",
             "Unclipped measures the voice separately, so a firefight on its own doesn’t count as a reaction.",
         ]),
         ("How to use it on a GTA 6 VOD", [
             "Paste the Twitch, Kick or YouTube VOD link. Unclipped scans the whole stream, including the last hours.",
             "Sort through the moments: each has a reason, signal tags and its Twitch clip count.",
             "Export to Premiere Pro, DaVinci Resolve or MP4, also in 9:16.",
         ]),
         ("Live streams", [
             "With Pro, live mode follows up to 2 Twitch channels and saves each spike as an MP4 while the stream is still running.",
         ]),
     ],
     faq=[
         ("Does Unclipped only work on GTA 6?", "No. It works on any stream. Separating the voice from game noise helps most with loud games."),
         ("Is Unclipped affiliated with Rockstar Games?", "No."),
         ("Can I follow a GTA 6 stream live?", "Yes, with Pro: live mode follows up to 2 Twitch channels at once."),
     ],
     neighbours=["/kick-clipping-tool/", "/whop-clipping-tool/"])

VS_COMMON = [
    ("What Unclipped does differently", [
        "It shows, for each moment, how many Twitch clips already cover it (minimums, Twitch only).",
        "It runs on your Windows PC: the analysis and your exports stay on your computer.",
        "Pro is a one-time payment of 39 €, with VAT added at checkout where applicable.",
        "It exports timelines for Premiere Pro (.xml) and DaVinci Resolve (.xml or .edl), as well as MP4 files.",
    ]),
]

page(path="/vs/streamladder/",
     title="Unclipped vs StreamLadder: an honest comparison",
     desc="StreamLadder and Unclipped compared: what each tool does better, where they run, and how they are priced (checked December 2026).",
     h1="Unclipped vs StreamLadder",
     short="Unclipped vs StreamLadder",
     intro=("StreamLadder is a web and mobile tool to turn stream clips and VODs into vertical videos, with an editor and a "
            "publisher. Unclipped is a Windows app that finds voice and chat spikes in a VOD and shows how many Twitch clips "
            "already cover each moment. If you want to edit and post vertical clips from your browser or phone, StreamLadder "
            "does more. If you want to see what’s already clipped before you cut, that’s what Unclipped is for."),
     image="moments",
     sections=[
         ("What StreamLadder does better", [
             "It runs in the browser and has iOS and Android apps, so it isn’t limited to Windows.",
             "It has a full vertical clip editor with layouts, captions, stickers and effects.",
             "It can post and schedule clips to TikTok, YouTube, Instagram, Facebook and X.",
         ]),
         *VS_COMMON,
         ("Pricing", [
             "StreamLadder: a free plan, and paid plans from $15 a month (checked December 2026). See their pricing page for current prices.",
             "Unclipped: a free version, and Pro for 39 € once.",
         ]),
     ],
     faq=[
         ("Can I use both?", "Yes. You can find and check moments in Unclipped, export them as MP4, then edit them anywhere."),
         ("Does StreamLadder show existing Twitch clips for a moment?", "Their website doesn’t mention it (checked December 2026)."),
         ("Does Unclipped run on Mac or in the browser?", "No. Unclipped is a Windows 10/11 app."),
     ],
     neighbours=["/vs/eklipse/", "/vs/opusclip/"])

page(path="/vs/eklipse/",
     title="Unclipped vs Eklipse: an honest comparison",
     desc="Eklipse and Unclipped compared: what each tool does better and where they run. See Eklipse’s pricing page for current prices.",
     h1="Unclipped vs Eklipse",
     short="Unclipped vs Eklipse",
     intro=("Eklipse is an online service for streamers that finds highlights in streams and turns them into short videos. "
            "Unclipped is a Windows app that finds voice and chat spikes in a VOD and shows how many Twitch clips already "
            "cover each moment. If you want highlights made for you in the cloud, look at Eklipse. If you want to see "
            "what’s already clipped before you cut, that’s what Unclipped is for."),
     image="results",
     sections=[
         ("What Eklipse does better", [
             "It runs online, so you don’t need a Windows PC.",
             "It is built to turn stream highlights into ready-to-post short videos for you.",
             "Check their website for the current list of features and supported platforms.",
         ]),
         *VS_COMMON,
         ("Pricing", [
             "Eklipse: see their pricing page.",
             "Unclipped: a free version, and Pro for 39 € once.",
         ]),
     ],
     faq=[
         ("Can I use both?", "Yes. Unclipped exports MP4 files and editor timelines that you can use with any other tool."),
         ("Does Unclipped edit and post my clips?", "No. It finds moments, shows their Twitch clips and exports them. You edit and post them yourself."),
         ("Does Unclipped run online?", "No. It runs on your Windows PC."),
     ],
     neighbours=["/vs/streamladder/", "/vs/opusclip/"])

page(path="/vs/opusclip/",
     title="Unclipped vs OpusClip: an honest comparison",
     desc="OpusClip and Unclipped compared: what each tool does better, where they run, and how they are priced (checked December 2026).",
     h1="Unclipped vs OpusClip",
     short="Unclipped vs OpusClip",
     intro=("OpusClip is a web app that turns long videos into short clips with captions and reframing, and can publish them. "
            "Unclipped is a Windows app built for streams: it finds voice and chat spikes in a VOD and shows how many Twitch "
            "clips already cover each moment. For podcasts and any long video, OpusClip covers more. For stream VODs where "
            "you want to see what’s already clipped, that’s what Unclipped is for."),
     image="moments",
     sections=[
         ("What OpusClip does better", [
             "It works on any long video, not only streams, and runs in the browser.",
             "It adds captions, reframes for vertical with object tracking, and has an AI editor.",
             "It can publish and schedule to social platforms, and has an API.",
         ]),
         *VS_COMMON,
         ("Pricing", [
             "OpusClip: a free plan, and paid plans from $15 a month (checked December 2026). See their pricing page for current prices.",
             "Unclipped: a free version, and Pro for 39 € once.",
         ]),
     ],
     faq=[
         ("Does OpusClip read the Twitch chat?", "Their website doesn’t mention it (checked December 2026). Unclipped measures chat reactions in the VOD."),
         ("Can I use both?", "Yes. You can find moments in Unclipped, export MP4 files, then add captions in another tool."),
         ("Does Unclipped add captions?", "No. It finds, checks and exports moments. Captions are done in your editor."),
     ],
     neighbours=["/vs/streamladder/", "/vs/eklipse/"])

GUIDE = dict(
    path="/guide/",
    title="The complete guide to clipping streams in 2026 | Unclipped",
    desc="How to clip streams in 2026: permission, finding moments, avoiding duplicate clips, exporting for TikTok and Shorts, Kick, GTA 6 and tools.",
    h1="The complete guide to clipping streams in 2026",
    short="Clipping guide",
    intro=("Clipping a stream comes down to four steps: get permission, find the moments, check that they aren’t already "
           "clipped everywhere, and export them in the right format. This guide covers each step and links to the detailed "
           "pages. Unclipped, a Windows app, handles the middle two: it finds voice and chat spikes in a VOD and shows how "
           "many Twitch clips already cover each moment."),
    image="results",
)

GUIDE_SECTIONS = [
    ("1. Get permission", [
        "Clip your own streams, or streams you have permission to clip, like an authorized clipping campaign. Follow the rules of the platforms you post on.",
        'For paid campaigns, read the <a href="/whop-clipping-tool/">guide for Whop and Content Rewards clippers</a>.',
    ]),
    ("2. Find the moments", [
        "Look for spikes in the streamer’s voice and in the chat, compared to the rest of that stream.",
        'Read <a href="/twitch-vod-highlight-finder/">how to find the best moments in a Twitch VOD</a>.',
    ]),
    ("3. Avoid duplicate clips", [
        "Check whether a moment already has Twitch clips before you cut it.",
        'Read <a href="/duplicate-clips/">why duplicate clips get fewer views</a>.',
    ]),
    ("4. Export in the right format", [
        "Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) or MP4. Crop to vertical 9:16 for short-form platforms, and use 61-second clips where a platform only pays for videos over one minute.",
    ]),
    ("Kick and GTA 6", [
        'Clipping Kick VODs: <a href="/kick-clipping-tool/">Kick clipping tool for Windows</a>.',
        'Loud games: <a href="/gta-6-clipping/">find unclipped GTA 6 stream moments</a>.',
    ]),
    ("Choosing a tool", [
        '<a href="/vs/streamladder/">Unclipped vs StreamLadder</a>, <a href="/vs/eklipse/">Unclipped vs Eklipse</a> and <a href="/vs/opusclip/">Unclipped vs OpusClip</a>: honest comparisons of what each tool does better.',
    ]),
]
GUIDE_FAQ = [
    ("Do I need a tool to clip streams?", "No, you can do it by hand. A tool saves time on long VODs and shows what’s already clipped."),
    ("Which formats should I export?", "A timeline for your editor, or MP4 files. Use vertical 9:16 for TikTok, Reels and Shorts."),
    ("Is Unclipped free?", "There is a free version: 1 analysis per week, 10 of 20 moments, 3 MP4 clips in 720p. Pro is 39 € once."),
]

ABOUT = dict(
    path="/about/",
    title="About Unclipped and its developer",
    desc="Who makes Unclipped, why it exists and how it works. Unclipped is made by Mohamed Jennane, an independent developer.",
    h1="About Unclipped",
)

CHANGELOG = dict(
    path="/changelog/",
    title="Unclipped changelog: versions and release dates",
    desc="Every Unclipped release with its date and changes.",
    h1="Changelog",
)
RELEASES = [  # newest first: (version, ISO date, readable date, [changes])
    ("1.0.1", "2026-12-02", "2 December 2026", ["Sharper MP4 exports: finer H.264 encode, and 9:16 clips are now 1080×1920.",
                                                 "Windows 10/11, 64-bit. A SHA-256 checksum is published with the installer."]),
    ("1.0.0", "2026-12-02", "2 December 2026", ["First release."]),
]


def related_links(p) -> str:
    targets = ["/guide/"] + p.get("neighbours", [])
    names = {q["path"]: q["short"] for q in PAGES}
    names["/guide/"] = "The complete guide to clipping streams in 2026"
    items = "".join(f'<li><a href="{t}">{esc(names[t])}</a></li>' for t in targets)
    return f'<nav class="related" aria-label="Related pages"><h2>Related pages</h2><ul>{items}</ul></nav>'


def crumbs(trail):
    """trail: [(name, path)] from home to the current page."""
    vis = " / ".join(f'<a href="{p}">{esc(n)}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{esc(n)}</span>'
                     for i, (n, p) in enumerate(trail))
    obj = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + p} for i, (n, p) in enumerate(trail)]}
    return f'<nav class="crumbs" aria-label="Breadcrumb">{vis}</nav>', obj


def faq_block(faq):
    items = "".join(f"<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>" for q, a in faq)
    obj = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return f'<section class="doc-faq" aria-labelledby="faq-title"><h2 id="faq-title">Questions</h2><div class="faq">{items}</div></section>', obj


def article_obj(p):
    return {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"],
            "author": {"@type": "Person", "name": AUTHOR, "url": SITE_URL + "/about/"},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL},
            "datePublished": PUBLISHED, "dateModified": TODAY, "mainEntityOfPage": SITE_URL + p["path"],
            "image": SITE_URL + "/assets/img/og.png"}


def cta() -> str:
    return f'''<div class="doc-cta">
      <a class="btn btn-primary" href="{DOWNLOAD_URL}">Download free for Windows</a>
      <a class="btn btn-secondary" href="/">Unclipped home page</a>
    </div>'''


def byline() -> str:
    return f'<p class="updated">Updated {UPDATED} · By <a href="/about/">{AUTHOR}</a></p>'


def section_html(sections) -> str:
    out = []
    for h, paras in sections:
        if len(paras) > 1:
            body = "<ul>" + "".join(f"<li>{x}</li>" for x in paras) + "</ul>"
        else:
            body = f"<p>{paras[0]}</p>"
        out.append(f"<h2>{esc(h)}</h2>\n{body}")
    return "\n".join(out)


def content_page(p, sections, faq, trail):
    crumb_html, crumb_obj = crumbs(trail)
    faq_html, faq_obj = faq_block(faq)
    jsonld = [faq_obj] + ([crumb_obj, article_obj(p)] if PART >= 3 else [])
    body = f'''{header()}
<main id="main" class="paper doc">
  <div class="wrap"><article class="doc-inner">
    {crumb_html if PART >= 3 else ""}
    <h1>{esc(p["h1"])}</h1>
    {byline()}
    <p class="lead-answer">{esc(p["intro"])}</p>
    <figure class="doc-shot">{picture(p["image"])}</figure>
{section_html(sections)}
    {cta()}
    {faq_html}
    {related_links(p)}
  </article></div>
</main>
<!--FOOTER-->
</body>
</html>
'''
    return head(p["title"], p["desc"], p["path"], jsonld) + body


def about_page():
    p = ABOUT
    crumb_html, crumb_obj = crumbs([("Home", "/"), ("About", "/about/")])
    person = {"@context": "https://schema.org", "@type": "AboutPage", "name": p["title"], "url": SITE_URL + p["path"],
              "mainEntity": {"@type": "Person", "name": AUTHOR, "jobTitle": "Independent developer",
                             "email": "mailto:" + SUPPORT, "url": SITE_URL + "/about/"}}
    jsonld = [person] + ([crumb_obj] if PART >= 3 else [])
    body = f'''{header()}
<main id="main" class="paper doc">
  <div class="wrap"><article class="doc-inner">
    {crumb_html if PART >= 3 else ""}
    <h1>About Unclipped</h1>
    <p class="updated">Updated {UPDATED}</p>
    <h2>Who makes Unclipped</h2>
    <p>Unclipped is made by {AUTHOR}, an independent developer. He builds and supports the app himself.</p>
    <h2>Why it exists</h2>
    <p>When dozens of clippers post the same stream moment, the copies compete for the same viewers. Unclipped was made to show, before you cut, which moments of a VOD already have Twitch clips, so you can choose knowing what’s already out there.</p>
    <h2>How it works</h2>
    <ul>
      <li>Unclipped is a Windows 10/11 app. It analyzes a Twitch, Kick or YouTube VOD, or a video file on your PC.</li>
      <li>It finds the spikes in the streamer’s voice and in the chat, and lists up to 50 moments (30 by default).</li>
      <li>For each moment, it shows how many Twitch clips already cover it. The counts are minimums, and only Twitch clips are counted.</li>
      <li>You export the moments to Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) or as MP4 files, also in 9:16.</li>
      <li>The analysis runs on your PC. Nothing is uploaded.</li>
    </ul>
    <p>Read the <a href="/guide/">complete guide to clipping streams</a> or go back to the <a href="/">Unclipped home page</a>.</p>
    <h2>Contact</h2>
    <p>Email <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
  </article></div>
</main>
<!--FOOTER-->
</body>
</html>
'''
    return head(p["title"], p["desc"], p["path"], jsonld) + body


def changelog_page():
    p = CHANGELOG
    crumb_html, crumb_obj = crumbs([("Home", "/"), ("Changelog", "/changelog/")])
    items = "\n".join(
        f'<section class="release"><h2>Version {v}</h2><p class="updated"><time datetime="{iso}">{d}</time></p><ul>'
        + "".join(f"<li>{esc(c)}</li>" for c in changes) + "</ul></section>" for v, iso, d, changes in RELEASES)
    body = f'''{header()}
<main id="main" class="paper doc">
  <div class="wrap"><article class="doc-inner">
    {crumb_html}
    <h1>Changelog</h1>
    <p class="updated">Updated {UPDATED}</p>
    <p>Every release of Unclipped, newest first. Download the latest version from the <a href="/">Unclipped home page</a>.</p>
{items}
  </article></div>
</main>
<!--FOOTER-->
</body>
</html>
'''
    return head(p["title"], p["desc"], p["path"], [crumb_obj]) + body


def footer() -> str:
    guides = [("/guide/", "Clipping guide")] + [(p["path"], p["short"]) for p in PAGES] if PART >= 2 else []
    product = [("/", "Home"), ("/#pricing", "Pricing"), ("/about/", "About")] + ([("/changelog/", "Changelog")] if PART >= 3 else [])
    legal = [("/terms.html", "Terms"), ("/privacy.html", "Privacy"), ("/refund.html", "Refunds"), ("/legal.html", "Legal notice")]

    def col(title, links):
        return (f'<div><h2 class="footer-title">{title}</h2><ul class="footer-list">'
                + "".join(f'<li><a href="{h}">{esc(t)}</a></li>' for h, t in links) + "</ul></div>")
    cols = col("Unclipped", product) + (col("Guides", guides) if guides else "") + col("Legal", legal)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <nav class="footer-cols" aria-label="Footer">{cols}</nav>
    <div class="footer-grid">
      <p><a href="mailto:{SUPPORT}">Support: {SUPPORT}</a></p>
      <p>© 2026 Unclipped</p>
      <p class="footer-small">Payments are processed by Freemius, our merchant of record. Twitch, Kick, YouTube, Premiere Pro, DaVinci Resolve, CapCut and TikTok are trademarks of their owners. Unclipped isn’t affiliated with them.</p>
    </div>
  </div>
</footer>'''


# ------------------------------------------------------------------------------------------------
# Home page JSON-LD (FAQ copied from the visible FAQ).

DEMO_CLIPS = [  # checked frame by frame in assets/video/demo-40s.mp4: (name, start s, end s)
    ("Paste a Twitch or YouTube VOD link", 4, 9),
    ("Voice and chat spikes, each with its reason", 9, 19),
    ("Moments with no Twitch clips yet", 19, 22),
    ("Preview a moment in the app", 25, 30),
    ("Export to Premiere Pro, DaVinci Resolve or a 9:16 MP4", 30, 36),
]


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
           "founder": {"@type": "Person", "name": AUTHOR, "url": SITE_URL + "/about/"}}
    out = [app, org]
    if PART >= 3:
        org["sameAs"] = []  # TikTok, YouTube, GitHub profiles: add when available
        out.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
                    "alternateName": FULL_NAME, "url": SITE_URL})
        video = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Unclipped demo (40 seconds)",
                 "description": "A 40-second demo of Unclipped: paste a VOD link, see the voice and chat spikes, check which moments have Twitch clips, preview a moment and export it.",
                 "thumbnailUrl": SITE_URL + "/assets/img/unclipped-demo-poster.jpg", "uploadDate": "2026-11-19",
                 "duration": "PT40S", "contentUrl": SITE_URL + "/assets/video/demo-40s.mp4"}
        if DEMO_CLIPS:
            video["hasPart"] = [{"@type": "Clip", "name": n, "startOffset": s, "endOffset": e,
                                 "url": f"{SITE_URL}/assets/video/demo-40s.mp4#t={s}"} for n, s, e in DEMO_CLIPS]
        out.append(video)
    out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    return out


def sync_head_urls(text: str) -> str:
    """Point canonical / og / twitter URLs of a hand-written page at SITE_URL."""
    def fix(m):
        return m.group(1) + SITE_URL + m.group(3)
    return re.sub(r'((?:rel="canonical" href|property="og:(?:url|image)" content|name="twitter:image" content)=")'
                  r'(https?://[^/"]+(?:/unclipped)?)(/[^"]*)?', lambda m: m.group(1) + SITE_URL + (m.group(3) or "/"), text)


def main():
    footer_html = footer()
    generated = {}
    generated["about/index.html"] = about_page()
    if PART >= 2:
        for p in PAGES:
            trail = [("Home", "/"), ("Clipping guide", "/guide/"), (p["short"], p["path"])]
            generated[p["path"].strip("/") + "/index.html"] = content_page(p, p["sections"], p["faq"], trail)
        g = dict(GUIDE, neighbours=["/twitch-vod-highlight-finder/", "/duplicate-clips/"])
        generated["guide/index.html"] = content_page(g, GUIDE_SECTIONS, GUIDE_FAQ, [("Home", "/"), ("Clipping guide", "/guide/")])
    if PART >= 3:
        generated["changelog/index.html"] = changelog_page()
    for rel, text in generated.items():
        f = ROOT / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text.replace("<!--FOOTER-->", footer_html), encoding="utf-8", newline="\n")

    # hand-written pages: head URLs + shared footer
    for name in ["index.html", "terms.html", "privacy.html", "refund.html", "legal.html", "404.html"]:
        f = ROOT / name
        t = f.read_text(encoding="utf-8")
        t = sync_head_urls(t)
        t = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer_html, t, count=1, flags=re.S)
        if name == "index.html":
            blocks = "\n".join(ld(o) for o in home_jsonld(t))
            t = re.sub(r"<!-- JSONLD:START -->.*?<!-- JSONLD:END -->",
                       lambda m: "<!-- JSONLD:START -->\n" + blocks + "\n<!-- JSONLD:END -->", t, count=1, flags=re.S)
        f.write_text(t, encoding="utf-8", newline="\n")

    # sitemap, robots, llms.txt
    paths = ["/", "/about/"] + (["/guide/"] + [p["path"] for p in PAGES] if PART >= 2 else []) \
        + (["/changelog/"] if PART >= 3 else []) + ["/terms.html", "/privacy.html", "/refund.html", "/legal.html"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE_URL}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in paths)
        + "</urlset>\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8", newline="\n")
    pages_list = "".join(f"- [{p['short']}]({SITE_URL}{p['path']})\n" for p in PAGES) if PART >= 2 else ""
    llms = f"""# {FULL_NAME}

> Unclipped is a Windows 10/11 app that analyzes a Twitch, Kick or YouTube VOD (or a local video file) and finds the spikes in the streamer's voice and in the chat. For each moment, it shows how many Twitch clips already cover it, so clippers can see which moments have no Twitch clips yet.

## Who it is for
Clippers (including clippers on paid clipping campaigns) and streamers who clip their own streams.

## What it does
- Analyzes Twitch, Kick and YouTube VODs, or a video file on the PC.
- Finds voice and chat spikes; up to 50 moments per analysis (30 by default).
- Shows how many Twitch clips cover each moment (minimums, Twitch clips only).
- Exports to Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) and MP4 (vertical 9:16 possible); TikTok mode with clips of 61 seconds or more.
- Live mode (Pro): follows up to 2 Twitch channels at once.

## Pricing
- Free: 1 analysis per week (the first one fully unlocked), 10 of 20 moments unlocked, 3 MP4 clips per VOD in 720p.
- Pro: 39 EUR one-time, VAT added at checkout where applicable. Works on 2 PCs, all v1.x updates, 14-day refund. Payments by Freemius.

## What it does not do
- No Mac or Linux version (Windows 10/11 only).
- Only counts Twitch clips: reposts on TikTok, YouTube Shorts or other platforms are not seen, and counts are minimums.
- Does not upload anything: the analysis runs on the user's PC.

## Main pages
- [Home]({SITE_URL}/)
- [About]({SITE_URL}/about/)
{"- [The complete guide to clipping streams in 2026](" + SITE_URL + "/guide/)" + chr(10) if PART >= 2 else ""}{pages_list}{"- [Changelog](" + SITE_URL + "/changelog/)" + chr(10) if PART >= 3 else ""}- [Terms]({SITE_URL}/terms.html)
- [Privacy]({SITE_URL}/privacy.html)
- [Refunds]({SITE_URL}/refund.html)

## Links
- Download: {DOWNLOAD_URL}
- Buy Pro: {CHECKOUT_URL}

## Contact
{SUPPORT} (made by {AUTHOR})
"""
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8", newline="\n")
    print("built", len(generated), "generated pages,", len(paths), "URLs in the sitemap")


if __name__ == "__main__":
    main()
