"""/check/: the free Twitch VOD clip checker. Called from build.py with the build module as `b`.

WORKER_URL is the address of the Cloudflare Worker (see README_WORKER.md), without a trailing slash.
Empty = the page says the checker isn't available yet. On localhost the page uses the mock server
(worker/dev/mock-server.js) instead.
"""

import html

import build_v12

WORKER_URL = ""  # e.g. "https://unclipped-clip-checker.<your-subdomain>.workers.dev"

PATH = "/check/"
TITLE = "Twitch VOD Clip Checker: Free Twitch Clip Finder"
DESC = ("Free Twitch VOD clip checker: paste a VOD link to see how many Twitch clips were made on the stream and "
        "where they sit, 5 minutes at a time.")
PROMO = ("Unclipped does the full analysis in the app: peak moments, existing clips at every moment, Kick and live, "
         "Premiere/Resolve export.")
HONEST = "Count based on the public clips returned by the Twitch API. Deleted or private clips are not counted."

FAQ = [
    ("How does the Twitch VOD clip checker work?",
     "It asks the Twitch API for the public clips made on the channel during the stream and up to 7 days after it, "
     "keeps the clips that belong to this VOD and counts them for every 5 minutes of the VOD."),
    ("Why can the count differ from what I see on Twitch?",
     "The count is based on the public clips returned by the Twitch API. Deleted or private clips are not counted, "
     "and the API can leave some clips out, so read the number as a minimum. The checker stops at 1,000 clips."),
    ("What does the Unclipped app add?",
     "The free Windows app measures the voice and chat spikes of the whole VOD, shows how many Twitch clips cover "
     "each moment, also works with Kick and live streams, and exports to Premiere Pro, DaVinci Resolve or MP4. "
     "The checker only shows the clip count."),
]


def esc(s):
    return html.escape(s, quote=True)


def page(b) -> str:
    crumb_html, crumb_o = b.crumbs([("Home", "/"), ("Twitch VOD clip checker", PATH)])
    app_o = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Twitch VOD clip checker",
             "url": b.SITE_URL + PATH, "applicationCategory": "MultimediaApplication", "operatingSystem": "Any",
             "browserRequirements": "Requires JavaScript", "description": DESC,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
             "publisher": {"@type": "Organization", "name": b.SITE_NAME, "url": b.SITE_URL}}
    faq = "".join(f"<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>" for q, a in FAQ)
    body = f'''{b.header("en")}
<main id="main" class="checker">
  <section class="hero check-hero" aria-labelledby="hero-title">
    <div class="wrap">
      {crumb_html}
      <p class="eyebrow">Free tool · Twitch clip finder</p>
      <h1 id="hero-title">Twitch VOD clip checker</h1>
      <p class="hero-sub">Paste a Twitch VOD link to see how many Twitch clips were made on that stream, and where they sit on its timeline.</p>
      <form class="check-form" id="check-form" data-api="{esc(WORKER_URL)}" novalidate>
        <label class="check-label" for="vod-link">Twitch VOD link</label>
        <div class="check-row">
          <input id="vod-link" name="vod" type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false"
                 placeholder="https://www.twitch.tv/videos/1234567890" aria-describedby="vod-hint vod-status">
          <button class="btn btn-primary" type="submit">Check clips</button>
        </div>
        <p class="check-hint" id="vod-hint">A VOD link looks like twitch.tv/videos/ followed by numbers. Free, no account, nothing stored.</p>
        <p class="check-status" id="vod-status" role="status" aria-live="polite"></p>
        <noscript><p class="check-status check-error">The checker needs JavaScript.</p></noscript>
      </form>
    </div>
  </section>

  <section class="section check-result" id="result" aria-labelledby="result-title" hidden>
    <div class="wrap">
      <p class="check-vod"><span id="r-title"></span><span class="check-sep" aria-hidden="true"> · </span><span id="r-channel"></span><span class="check-sep" aria-hidden="true"> · </span><span class="tc" id="r-duration"></span></p>
      <h2 id="result-title" tabindex="-1"></h2>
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
      <p class="check-note">{esc(HONEST)}</p>
    </div>
  </section>

  <section class="section check-promo" aria-labelledby="promo-title">
    <div class="wrap">
      <div class="live-card">
        <h2 id="promo-title">The clip count is the start</h2>
        <p class="live-lead">{esc(PROMO)}</p>
        <div class="cta">
          <div class="cta-buttons">
            <a class="btn btn-primary cta-win" href="{b.GO_DOWNLOAD}" data-track="download">Download Unclipped (free)</a>
            <button class="btn btn-primary copy-link cta-other-inline" type="button" data-link="{build_v12.SITE_LINK}" data-done="Link copied">Copy the link for your PC</button>
            <a class="btn btn-secondary" href="/features/">See every feature</a>
          </div>
          <p class="copy-status" role="status" aria-live="polite"></p>
          <p class="cta-note">{esc(build_v12.REASSURE)}</p>
          <p class="cta-note cta-small cta-other-note">Unclipped runs on Windows 10 and 11.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section why" aria-labelledby="about-title">
    <div class="wrap why-grid">
      <h2 id="about-title">What the checker shows</h2>
      <div>
        <p>Paste the link of a past Twitch broadcast. The checker counts the clips viewers made of it and draws them over the length of the VOD, 5 minutes at a time, so you can see which parts of the stream were clipped and which have no Twitch clips yet.</p>
        <p>{esc(HONEST)} Counts are minimums, up to 1,000 clips.</p>
        <p><a href="/duplicate-clips/">Why moments with fewer clips matter</a></p>
      </div>
    </div>
  </section>

  <div class="paper">
    <section class="section" id="faq" aria-labelledby="faq-title">
      <div class="wrap">
        <div class="section-head"><h2 id="faq-title">FAQ</h2></div>
        <div class="faq">{faq}</div>
      </div>
    </section>
  </div>
</main>
<!--FOOTER-->
<script src="/assets/check.js" defer></script>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    text = b.head(TITLE, DESC, PATH, [app_o, b.faq_obj(FAQ), crumb_o], "en", og_type="website") + body
    return text.replace('<meta name="theme-color"', '<meta name="referrer" content="strict-origin-when-cross-origin">\n<meta name="theme-color"', 1)
