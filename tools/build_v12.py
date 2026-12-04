"""Unclipped 1.2.0 site: home page, /features/, /pricing/, Discord guide, Clips Kitty comparison, download/buy
blocks that adapt to phones and non-Windows computers. Called from build.py with the build module as `b`."""

import html

from content_home import (BLOCKS, CLIPS_KITTY, CLIPS_KITTY_DIFF, COMPARE_ROWS, DISCORD_STEPS, FEATURES, HOME_FAQ,
                          INSTALLER, PRICING_FAQ, VERSION, VOD_NOTE)

SITE_LINK = "https://getunclipped.app"
MAIL = ("mailto:?subject=Unclipped%20%E2%80%93%20download%20on%20my%20PC&body=Unclipped%20for%20Windows%3A%20"
        "https%3A%2F%2Fgetunclipped.app")
REASSURE = f"Windows 10/11 · 100 % local · no account · {INSTALLER} · free version"
STR = {
    "en": dict(other="Unclipped runs on Windows. Get the link on your PC:", copy="Copy link", copied="Link copied",
               mail="Email it to me", pro_mobile="You can buy on your phone and install later on your PC.",
               refund="14-day refund · VAT added at checkout where applicable"),
    "fr": dict(other="Unclipped fonctionne sous Windows. Recevez le lien sur votre PC :", copy="Copier le lien",
               copied="Lien copié", mail="Me l’envoyer par e-mail",
               pro_mobile="Vous pouvez acheter sur votre téléphone et installer plus tard sur votre PC.",
               refund="Remboursement sous 14 jours · TVA ajoutée au paiement selon le pays"),
}
REASSURE_FR = f"Windows 10/11 · 100 % local · sans compte · {INSTALLER} · version gratuite"


def esc(s):
    return html.escape(s, quote=True)


def cta_mini(b, lang="en") -> str:
    """Compact end-of-section buttons: Download (Windows) or Copy link (others) + Get Pro."""
    t, s = b.T[lang], STR[lang]
    return f'''<div class="cta cta-compact">
      <div class="cta-buttons">
        <a class="btn btn-primary cta-win" href="{b.GO_DOWNLOAD}" data-track="download">{t["download"]}</a>
        <button class="btn btn-primary copy-link cta-other-inline" type="button" data-link="{SITE_LINK}" data-done="{esc(s["copied"])}">{s["copy"]} for your PC</button>
        <a class="btn btn-secondary" href="{b.GO_PRO}" data-track="get-pro">{t["pro"]}</a>
      </div>
      <p class="copy-status" role="status" aria-live="polite"></p>
    </div>'''


def cta_block(b, lang="en", center=False) -> str:
    """Download (Windows) or copy/email the link (phones, Mac, Linux) + Get Pro. JS sets html.not-windows."""
    t, s = b.T[lang], STR[lang]
    reassure = REASSURE if lang == "en" else REASSURE_FR
    smart = ("First launch: if Windows shows a SmartScreen warning, click More info, then Run anyway."
             if lang == "en" else "Premier lancement : si Windows affiche SmartScreen, cliquez sur Informations complémentaires, puis Exécuter quand même.")
    return f'''<div class="cta{' cta-center' if center else ''}">
      <div class="cta-buttons">
        <a class="btn btn-primary cta-win" href="{b.GO_DOWNLOAD}" data-track="download">{t["download"]}</a>
        <div class="cta-other">
          <p class="cta-other-text">{s["other"]}</p>
          <div class="cta-other-buttons">
            <button class="btn btn-primary copy-link" type="button" data-link="{SITE_LINK}" data-done="{esc(s["copied"])}">{s["copy"]}</button>
            <a class="btn btn-secondary" href="{MAIL}">{s["mail"]}</a>
          </div>
          <p class="copy-status" role="status" aria-live="polite"></p>
        </div>
        <a class="btn btn-secondary" href="{b.GO_PRO}" data-track="get-pro">{t["pro"]}</a>
      </div>
      <p class="cta-note">{reassure}</p>
      <p class="cta-note cta-small cta-win-note">{smart}</p>
      <p class="cta-note cta-small cta-other-note">{s["pro_mobile"]}</p>
    </div>'''


def badge(plan) -> str:
    if plan == "free":
        return '<span class="plan plan-free">Free</span>'
    if plan == "pro":
        return '<span class="plan plan-pro">Pro</span>'
    return (f'<span class="plan plan-free">Free: {esc(plan["free"])}</span>'
            f'<span class="plan plan-pro">Pro: {esc(plan["pro"])}</span>')


def cell(v) -> str:
    if v is True:
        return '<span class="yes" aria-hidden="true">✓</span><span class="sr-only">Included</span>'
    if v is False:
        return '<span class="no" aria-hidden="true">—</span><span class="sr-only">Not included</span>'
    return esc(v)


def compare_table() -> str:
    rows = "".join(f'<tr><th scope="row">{esc(l)}</th><td>{cell(f)}</td><td class="col-pro">{cell(p)}</td></tr>'
                   for l, f, p in COMPARE_ROWS)
    price = ('<tr><th scope="row">Price</th><td><span class="price">0 €</span></td><td class="col-pro">'
             '<span class="price">39 €</span><span class="price-was">39 € once · works on 2 PCs · VAT added at checkout '
             'where applicable · 14-day refund</span><span class="price-was">Lifetime license with all v1.x updates.</span></td></tr>')
    return (f'<div class="table-scroll"><table class="pricing-table"><thead><tr><th scope="col"><span class="sr-only">Feature</span></th>'
            f'<th scope="col">Free</th><th scope="col" class="col-pro">Pro</th></tr></thead><tbody>{price}{rows}</tbody></table></div>')


IMG_V12 = {
    "dup": ("unclipped-duplicates-compare", 1560, 306,
            "Two moment cards from the same VOD: #12 at 0:26:30 already has 5 Twitch clips; #4 at 0:31:30 shows No Twitch clips yet."),
    "search": ("unclipped-chat-search", 835, 1076,
               "Chat search: 195 messages with the word non, a curve across the stream and the busiest peaks, each with an Add as moment button."),
    "captions": ("unclipped-captions-styles", 1400, 898,
                 "The Auto captions window: caption styles such as Punch, Comic, One word, Boxed and Cartoon, with a 9:16 preview."),
    "zoom": ("unclipped-speaker-zoom", 1400, 623,
             "The Speaker zoom window: No zoom, Follow face, Punch-in on voice and more modes, with a preview."),
    "discord": ("unclipped-discord-settings", 1126, 778,
                "The Discord notifications window: a field for the webhook URL, a Send test message button, and options for live moments and finished analyses."),
    "export": ("unclipped-export-options", 842, 1187,
               "The export panel: MP4 clips with the TikTok preset, Smart trim, split screen, auto captions, speaker zoom, Normalize audio (−14 LUFS), Remove silences, Show chat on clip, Add my handle and Export cover images."),
    "results": ("unclipped-results-v12", 2000, 1225,
                "The Unclipped results screen: video preview (blurred), trim bar, hype curve of the whole stream and the list of moments with their Twitch clip status."),
    "paste": ("unclipped-paste-vod-link-v12", 1400, 325,
              "The Unclipped home screen: a VOD or Live switch, a field to paste a Twitch, Kick or YouTube VOD link, Find moments and Add to queue."),
}


def fig(b, key, cls="shot", first=False, caption=None) -> str:
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="{cls}">{b.picture(key, first)}{cap}</figure>'


def feature_item(f, link=True) -> str:
    more = f' <a href="/features/#{f["id"]}">More about {esc(f["name"].lower() if f["name"][0].islower() else f["name"])}</a>' if link else ""
    return f'<li><h3>{esc(f["name"])} {badge(f["plan"])}</h3><p>{esc(f["short"])}{more}</p></li>'


def home(b) -> str:
    t = b.T["en"]
    blocks = []
    for i, (key, title, lead, img) in enumerate(BLOCKS):
        items = "".join(feature_item(f, link=False) for f in FEATURES if f["block"] == key)
        side = " feature-block-flip" if i % 2 else ""
        live = " live" if key == "live" else ""
        blocks.append(f'''<section class="section feature-block{side}{live}" id="feature-{key}" aria-labelledby="fb-{key}">
    <div class="wrap feature-grid">
      <div class="feature-text">
        <h2 id="fb-{key}">{esc(title)}</h2>
        <p class="lead">{esc(lead)}</p>
        <ul class="feature-list">{items}</ul>
        <p><a href="/features/#block-{key}">{MORE_LINK[key]}</a></p>
        {cta_mini(b)}
      </div>
      {fig(b, img, "shot feature-shot")}
    </div>
  </section>''')
    faq = "".join(f"<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>" for q, a in HOME_FAQ)
    body = f'''{b.header("en")}
<main id="main">
  <section class="hero" id="top" aria-labelledby="hero-title">
    <div class="wrap hero-grid">
      <div class="hero-text">
        <p class="eyebrow">Twitch &amp; Kick clipping tool</p>
        <h1 id="hero-title">Find the stream moments with no Twitch clips yet.</h1>
        <p class="hero-sub">Paste a Twitch, Kick or YouTube VOD: Unclipped finds the moments with no clips yet and exports them to Premiere Pro, DaVinci Resolve or CapCut.</p>
        {cta_block(b)}
        <p class="hero-links"><a class="hero-check-link" href="#check">Check a Twitch VOD for free, right here</a><a class="community-link" href="{b.DISCORD_URL}" rel="noopener" target="_blank">{b.DISCORD_ICON}Community &amp; support on Discord</a></p>
      </div>
      <figure class="hero-video">
        <video class="hero-loop" autoplay muted loop playsinline preload="metadata" width="1280" height="720"
               poster="/assets/img/unclipped-hero-poster.webp"
               aria-label="10-second loop of the Unclipped app, with on-screen text: paste a VOD link, the voice and chat spikes are measured, a moment with no Twitch clips yet is picked, then exported.">
          <source data-src="/assets/video/hero-loop.webm" type="video/webm">
          <source data-src="/assets/video/hero-loop.mp4" type="video/mp4">
        </video>
        <button class="loop-toggle" type="button" aria-pressed="false" hidden>Pause</button>
        <figcaption>The real app in a 10-second loop, with on-screen text and no sound. <a href="/assets/video/demo-40s.mp4" data-demo aria-haspopup="dialog">Watch the 40-second demo</a></figcaption>
      </figure>
    </div>
  </section>

  {check_section(b)}

  <section class="works-with" aria-label="Works with">
    <div class="wrap">
      <p class="works-title">Works with</p>
      <ul class="works-list"><li>Twitch</li><li>Kick</li><li>YouTube</li><li>Premiere Pro</li><li>DaVinci Resolve</li><li>CapCut</li></ul>
    </div>
  </section>

  <section class="section problem" id="why" aria-labelledby="why-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="why-title">The same moment, posted by dozens of accounts</h2>
        <p>When everyone clips the biggest moment, the views get split between all the copies. A moment with no clips yet gives your clip a better start.</p>
      </div>
      {fig(b, "dup", "shot dup-shot", caption="Moment #12 already had 5 Twitch clips with 13,806 views in total. Moment #4, five minutes later, had none. " + VOD_NOTE)}
      <p class="problem-close">Unclipped shows this for every moment it finds, and scans the whole VOD, including the last hours most clippers skip. <a href="/duplicate-clips/">Why duplicate clips get fewer views</a>. Want a quick look first? Try the <a href="/check/">free Twitch VOD clip checker</a>.</p>
      {cta_mini(b)}
    </div>
  </section>

  <section class="section" id="how-it-works" aria-labelledby="how-title">
    <div class="wrap">
      <div class="section-head"><h2 id="how-title">How it works</h2></div>
      <ol class="steps">
        <li class="step"><span class="step-n" aria-hidden="true">1</span><div><h3>Paste a VOD link</h3><p>A Twitch, Kick or YouTube VOD, or a video file from your PC. Add several to the queue with Pro.</p></div>{fig(b, "paste")}</li>
        <li class="step"><span class="step-n" aria-hidden="true">2</span><div><h3>See the moments and how many clips exist</h3><p>Each moment comes with the reason it came up, its signals and the Twitch or Kick clips that already cover it.</p></div>{fig(b, "results")}</li>
        <li class="step step-export"><span class="step-n" aria-hidden="true">3</span><div><h3>Export</h3><p>A timeline for Premiere Pro or DaVinci Resolve, or MP4 clips with captions, zoom and presets for TikTok, Shorts and Reels.</p></div>{fig(b, "export")}</li>
      </ol>
      {cta_mini(b)}
    </div>
  </section>

  {"".join(blocks)}

  <div class="paper">
    <section class="section" id="pricing" aria-labelledby="pricing-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="pricing-title">Free or Pro</h2>
          <p>Start free. Pro is 39 € once · works on 2 PCs · VAT added at checkout where applicable · 14-day refund.</p>
        </div>
        {compare_table()}
        {cta_block(b)}
        <p class="pricing-more"><a href="/pricing/">Pricing details and purchase questions</a></p>
      </div>
    </section>

    <section class="section" id="no-subscription" aria-labelledby="nosub-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="nosub-title">Why not a subscription</h2>
          <p>Many clipping tools charge every month. Unclipped Pro is paid once.</p>
        </div>
        <div class="table-scroll">
          <table class="doc-table nosub-table">
            <thead><tr><th scope="col">Tool</th><th scope="col">Price</th><th scope="col">Source</th></tr></thead>
            <tbody>
              <tr><th scope="row">Unclipped Pro</th><td>39 € once</td><td><a href="/pricing/">Unclipped pricing</a></td></tr>
              <tr><th scope="row">StreamLadder</th><td>Paid plans from $15 to $39 a month</td><td><a href="https://streamladder.com/pricing">streamladder.com/pricing</a>, checked December 3, 2026</td></tr>
              <tr><th scope="row">OpusClip</th><td>Paid plans from $15 a month</td><td><a href="https://www.opus.pro/pricing">opus.pro/pricing</a>, checked December 3, 2026</td></tr>
              <tr><th scope="row">Eklipse</th><td>Premium from $24.99 a month</td><td><a href="https://eklipse.gg/help/how-much-does-eklipse-premium-cost/">eklipse.gg help page</a>, checked December 3, 2026</td></tr>
            </tbody>
          </table>
        </div>
        <p class="estimate">An estimate: at about $1 per 1,000 paid views (the median listed rate of public clipping campaigns was $1.00 per 1,000 views on <a href="https://contentrewards.com/articles/clipping-data">Content Rewards, November 23, 2026</a>), Pro pays for itself after roughly 40,000 to 45,000 paid views, depending on the exchange rate. Your results may differ: these are listed rates, not earnings.</p>
        <p class="pricing-more">Each tool does different things: read the <a href="/best-clipping-tools/">honest comparison of clipping tools</a>.</p>
        {cta_mini(b)}
      </div>
    </section>

    <section class="section" id="faq" aria-labelledby="faq-title">
      <div class="wrap">
        <div class="section-head"><h2 id="faq-title">FAQ</h2></div>
        <div class="faq">{faq}</div>
        {cta_mini(b)}
      </div>
    </section>
  </div>

  <section class="section download" id="download" aria-labelledby="download-title">
    <div class="wrap">
      <h2 id="download-title">Try it on your next VOD</h2>
      <p>Your first analysis is fully unlocked. <a href="/guide/">Read the clipping guides</a> or <a href="/features/">see every feature</a>.</p>
      {cta_block(b)}
    </div>
  </section>
</main>
<!--FOOTER-->
<div class="sticky-cta" aria-hidden="true">
  <a class="btn btn-primary cta-win" href="{b.GO_DOWNLOAD}" tabindex="-1" data-track="download">{t["download"]}</a>
  <button class="btn btn-primary copy-link cta-other-inline" type="button" tabindex="-1" data-link="{SITE_LINK}" data-done="Link copied">Copy the link for your PC</button>
</div>
<dialog class="demo-dialog" id="demo-dialog" aria-label="Unclipped demo, 40 seconds">
  <button class="dialog-close" type="button" aria-label="Close the demo">×</button>
  <video controls playsinline preload="none" width="1280" height="720" poster="/assets/img/unclipped-demo-poster.webp" data-src="/assets/video/demo-40s.mp4"></video>
</dialog>
<script src="/assets/check.js" defer></script>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    return b.head(HOME_TITLE, HOME_DESC, "/", home_jsonld(b), "en", {"en": "/", "fr": "/fr/"}, og_type="website") + body


MORE_LINK = {"find": "More about finding moments", "check": "More about checking duplicates",
             "edit": "More about finishing clips", "export": "More about exports", "live": "More about live mode"}
HOME_TITLE = "Unclipped – Twitch clipping tool | Find VOD moments with no clips yet"
HOME_DESC = ("Windows clipping tool for Twitch, Kick and YouTube VODs. Find moments with no Twitch clips yet and export "
             "to Premiere, Resolve or CapCut.")
FEATURES_BY_BLOCK = {}
for _f in FEATURES:
    FEATURES_BY_BLOCK.setdefault(_f["block"], _f["id"])


def home_jsonld(b) -> list:
    desc = ("Windows 10/11 app for clippers. Paste a Twitch, Kick or YouTube VOD link, or open a video file: Unclipped "
            "finds the voice and chat spikes, shows how many Twitch or Kick clips already cover each moment, and exports "
            "to Premiere Pro, DaVinci Resolve and MP4 with captions, speaker zoom and presets.")
    app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": b.SITE_NAME,
           "alternateName": b.FULL_NAME, "softwareVersion": VERSION, "operatingSystem": "Windows 10, Windows 11",
           "applicationCategory": "MultimediaApplication", "url": b.SITE_URL, "downloadUrl": b.DOWNLOAD_URL,
           "fileSize": "130MB", "image": b.SITE_URL + "/assets/img/og.png", "description": desc,
           "featureList": [f["name"] for f in FEATURES],
           "offers": [
               {"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "EUR", "url": b.SITE_URL + "/pricing/"},
               {"@type": "Offer", "name": "Pro (lifetime license, 2 PCs)", "price": "39", "priceCurrency": "EUR", "url": b.CHECKOUT_URL},
           ]}
    org = {"@context": "https://schema.org", "@type": "Organization", "name": b.SITE_NAME, "url": b.SITE_URL,
           "logo": b.SITE_URL + "/assets/img/icon-512.png", "email": b.SUPPORT,
           "founder": {"@type": "Person", "name": b.AUTHOR, "url": b.SITE_URL + "/about/"},
           "sameAs": [b.DISCORD_URL]}  # add TikTok, YouTube, GitHub profiles when available
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": b.SITE_NAME, "alternateName": b.FULL_NAME,
            "url": b.SITE_URL, "inLanguage": ["en", "fr"]}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Unclipped demo (40 seconds)",
             "description": "A 40-second demo of Unclipped: paste a VOD link, see the voice and chat spikes, check which moments have Twitch clips, preview a moment and export it.",
             "thumbnailUrl": b.SITE_URL + "/assets/img/unclipped-demo-poster.jpg", "uploadDate": "2026-11-19",
             "duration": "PT40S", "contentUrl": b.SITE_URL + "/assets/video/demo-40s.mp4",
             "hasPart": [{"@type": "Clip", "name": n, "startOffset": s, "endOffset": e,
                          "url": f"{b.SITE_URL}/assets/video/demo-40s.mp4#t={s}"} for n, s, e in b.DEMO_CLIPS]}
    return [app, org, site, video, b.faq_obj(HOME_FAQ)]


def check_section(b) -> str:
    """The free Twitch VOD clip checker, on the home page (same form and script as /check/)."""
    import check_page
    return f'''<section class="section check-home" id="check" aria-labelledby="check-title">
    <div class="wrap">
      <div class="check-home-card">
        <div class="check-home-head">
          <p class="check-badge">Free tool · in your browser · works on your phone</p>
          <h2 id="check-title">How clipped is that VOD already?</h2>
          <p class="lead">Paste a Twitch VOD link. In a few seconds, see how many Twitch clips the stream already has and where they sit, 5 minutes at a time.</p>
        </div>
        <form class="check-form" id="check-form" data-api="{esc(check_page.WORKER_URL)}" novalidate>
          <label class="check-label" for="vod-link">Twitch VOD link</label>
          <div class="check-row">
            <input id="vod-link" name="vod" type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false"
                   placeholder="https://www.twitch.tv/videos/1234567890" aria-describedby="vod-hint vod-status">
            <button class="btn btn-primary" type="submit">Check clips</button>
          </div>
          <p class="check-hint" id="vod-hint">A VOD link looks like twitch.tv/videos/ followed by numbers. No account, nothing stored.</p>
          <p class="check-status" id="vod-status" role="status" aria-live="polite"></p>
          <noscript><p class="check-status check-error">The checker needs JavaScript.</p></noscript>
        </form>
        <div class="check-result" id="result" hidden>
          <p class="check-vod"><span id="r-title"></span><span class="check-sep" aria-hidden="true"> · </span><span id="r-channel"></span><span class="check-sep" aria-hidden="true"> · </span><span class="tc" id="r-duration"></span></p>
          <h3 id="result-title" tabindex="-1"></h3>
          <figure class="heatmap-figure">
            <div class="heatmap" id="r-heatmap" role="img"></div>
            <ol class="heatmap-axis" id="r-axis" aria-hidden="true"></ol>
            <figcaption>
              <ul class="heatmap-legend">
                <li><span class="swatch h0" aria-hidden="true"></span>No Twitch clips yet</li>
                <li><span class="swatch-scale" aria-hidden="true"><span class="swatch h1"></span><span class="swatch h2"></span><span class="swatch h3"></span><span class="swatch h4"></span></span>Fewer to more clips, per 5 minutes</li>
              </ul>
            </figcaption>
          </figure>
          <p class="check-quiet" id="r-quiet"></p>
          <p class="check-note">{esc(check_page.HONEST)} Counts are minimums, up to 1,000 clips.</p>
          <div class="check-next">
            <p><strong>Want the moments inside those blue stretches?</strong> The Unclipped app finds the voice and chat spikes of the whole VOD and shows the Twitch or Kick clips on each moment, then exports them.</p>
            {cta_mini(b)}
          </div>
        </div>
      </div>
      <p class="check-more"><a href="/check/">Open the clip checker on its own page</a></p>
    </div>
  </section>'''


def simple_page(b, path, title, desc, h1, short, intro, body_html, faq=None, first_img=None, crumbs_trail=None):
    trail = crumbs_trail or [("Home", "/"), (short, path)]
    crumb_html, crumb_o = b.crumbs(trail)
    jsonld = [crumb_o] + ([b.faq_obj(faq)] if faq else [])
    img = fig(b, first_img, "doc-shot", first=True) if first_img else ""
    faq_html = b.faq_html(faq, "en") if faq else ""
    page = f'''{b.header("en")}
<main id="main" class="paper doc doc-wide">
  <div class="wrap"><article class="doc-inner">
    {crumb_html}
    <h1>{esc(h1)}</h1>
    {b.byline("en", author=False)}
    <p class="lead-answer">{intro}</p>
    {img}
    {body_html}
    {faq_html}
  </article></div>
</main>
<!--FOOTER-->
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    return b.head(title, desc, path, jsonld, og_type="website") + page


def features_page(b) -> str:
    out = []
    toc = "".join(f'<li><a href="#block-{k}">{esc(t)}</a></li>' for k, t, _, _ in BLOCKS)
    out.append(f'<nav class="toc" aria-label="Contents"><h2>Contents</h2><ol>{toc}</ol></nav>')
    for key, title, lead, img in BLOCKS:
        out.append(f'<h2 id="block-{key}">{esc(title)}</h2><p>{esc(lead)}</p>')
        for f in FEATURES:
            if f["block"] != key:
                continue
            pic = fig(b, f["image"], "doc-shot") if f.get("image") and f["image"] != img else ""
            out.append(f'''<section class="feature-detail" id="{f["id"]}" aria-labelledby="h-{f["id"]}">
      <h3 id="h-{f["id"]}">{esc(f["name"])} {badge(f["plan"])}</h3>
      <p><strong>What it does:</strong> {esc(f["short"])} {esc(f["detail"])}</p>
      <p><strong>Why it helps:</strong> {esc(f["why"])}</p>
      {pic}
    </section>''')
        out.append(fig(b, img, "doc-shot"))
    out.append(f'<h2 id="get-it">Get Unclipped</h2><p>Compare the versions on the <a href="/pricing/">pricing page</a>, read the <a href="/guide/">clipping guides</a> or set up <a href="/guide/discord-notifications/">Discord notifications</a>.</p>{cta_block(b)}')
    return simple_page(b, "/features/", "Unclipped features: find, check, edit and export clips",
                       "Every Unclipped 1.2.0 feature, free or Pro: voice and chat detection, Twitch and Kick clip counts, captions, speaker zoom, chat on clip, live mode.",
                       "Unclipped features", "Features",
                       "Everything Unclipped 1.2.0 does, grouped by step: find the moments, check what’s already clipped, finish the clips and export them. Each feature says whether it is in the free version or in Pro.",
                       "\n".join(out), first_img="results")


def pricing_page(b) -> str:
    body = f'''<h2 id="compare">Free vs Pro</h2>
    {compare_table()}
    {cta_block(b)}
    <h2 id="what-you-pay">What you pay</h2>
    <ul>
      <li>Pro: 39 € once, a lifetime license with all v1.x updates.</li>
      <li>VAT is added at checkout where applicable, depending on your country.</li>
      <li>One license works on 2 PCs at the same time.</li>
      <li>14-day refund, on request by email. See the <a href="/refund.html">refund policy</a>.</li>
      <li>Payments are processed by Freemius, our merchant of record.</li>
    </ul>
    <p>See every feature in detail on the <a href="/features/">features page</a>, or why a one-time payment on the <a href="/#no-subscription">home page comparison</a>.</p>'''
    return simple_page(b, "/pricing/", "Unclipped pricing: free version and Pro for 39 € once",
                       "Unclipped is free to start. Pro is 39 € once, works on 2 PCs, VAT added at checkout where applicable, with a 14-day refund. Free vs Pro compared.",
                       "Unclipped pricing", "Pricing",
                       "Unclipped has a free version and Pro, a one-time payment of 39 €. Pro works on 2 PCs, includes all v1.x updates and comes with a 14-day refund. VAT is added at checkout where applicable.",
                       body, faq=PRICING_FAQ)


DISCORD_FAQ = [
    ("Does the message go through Unclipped’s servers?", "No. The message goes from your PC straight to your Discord webhook. Nothing goes through us."),
    ("Where is my webhook kept?", "In the Windows vault on your PC, never in a file."),
    ("Is it free?", "Discord notifications are part of Pro."),
    ("How many messages can it send?", "At most one message every 2 seconds. When several moments come at once, they are grouped."),
]


def discord_page(b) -> dict:
    return dict(
        path="/guide/discord-notifications/", short="Discord notifications", image="discord",
        title="Discord notifications from Unclipped: set up a webhook",
        desc="Get a Discord message when Unclipped saves a live moment or finishes an analysis: create a webhook in your own server and paste it in Unclipped.",
        h1="Set up Discord notifications in Unclipped",
        intro=("Unclipped Pro can post a message on your own Discord when the live mode saves a moment, or when a VOD "
               "analysis or the queue is done. You create a webhook in your Discord server and paste it in Unclipped. "
               "The message goes from your PC to your Discord: nothing goes through us."),
        sections=[
            ("Create the webhook and paste it", [("ol", DISCORD_STEPS),
                                                 ("img", "discord", "Unclipped’s Discord notifications window, with the webhook field, Send test message and the two options.")]),
            ("What a message contains", [
                "Each message gives the channel, the time in the stream, the score, the signals, the clips that already exist and a link that opens the VOD at the moment. When a VOD analysis is done, the message lists the top moments.",
                ("img", "live", "Live mode following two channels: each saved moment can send a Discord message."),
            ]),
            ("Privacy", [
                "The webhook URL is kept in the Windows vault on your PC, never in a file, and messages never include your files or your license key. Anyone with the webhook URL can post in that channel, so keep it to yourself. To stop the messages, click Remove webhook in Unclipped, or delete the webhook in Discord.",
                'Read more about <a href="/features/#live">live mode</a>, the <a href="/features/#queue">VOD queue</a> and the <a href="/guide/">complete clipping guide</a>.',
            ]),
        ],
        faq=DISCORD_FAQ,
        callout='Need help setting up the webhook? <a href="https://discord.gg/zjaJYnrc5" rel="noopener" target="_blank">Join the Unclipped Discord</a>',
        neighbours=["/features/", "/pricing/"],
    )


def clips_kitty_page(b, vs_page, competitors, checked) -> dict:
    competitors["clips-kitty"] = CLIPS_KITTY
    p = vs_page("clips-kitty", ["/vs/opusclip/", "/best-clipping-tools/"], "results")
    for i, (h, blocks) in enumerate(p["sections"]):
        if h == "What Unclipped does differently":
            p["sections"][i] = (h, [("ul", CLIPS_KITTY_DIFF)])
        if h == "Pricing":
            p["sections"][i] = (h, [
                f'Clips Kitty: free and open source under AGPL-3.0, with no paid tier, according to <a href="{CLIPS_KITTY["pricing"]}">its Kick page</a> ({checked}). Its source code is on <a href="https://github.com/ColinGPT9/clips-studio">GitHub</a>.',
                'Unclipped: a free version, and Pro for 39 € once. See <a href="/pricing/">Unclipped pricing</a>.'])
    p["desc"] = f"Clips Kitty vs Unclipped: a free open-source auto-clipper, and a tool to avoid duplicate clips with editor export and live mode ({checked})."
    p["faq"][1] = ("Does Clips Kitty show existing Twitch clips for a moment?", f"Its pages don’t mention it ({checked}).")
    p["faq"].append(("Does Clips Kitty need a graphics card?", "Its page says a graphics card is optional and recommends an RTX 2060 or newer."))
    return p
