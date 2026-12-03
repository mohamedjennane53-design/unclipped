"""English content: comparisons, new topic pages and the about page. Competitor facts come from their own websites,
read on December 3, 2026 (see the URLs cited on each page)."""

CHECKED = "checked December 3, 2026"
CR_SOURCE = '<a href="https://contentrewards.com/articles/clipping-data">Content Rewards clipping data</a>'

UNCLIPPED_ROW = {
    "what": "Windows app that finds voice and chat spikes in a VOD and shows how many Twitch clips already cover each moment",
    "runs": "On your Windows 10/11 PC",
    "sources": "Twitch, Kick and YouTube VODs, video files",
    "twitch": "Yes, Twitch and Kick clips with their views (minimums)",
    "editor": "Finishing options on MP4: captions, speaker zoom, chat on clip, handle, covers; timelines for Premiere Pro and DaVinci Resolve",
    "posting": "No",
    "price": "Free version; Pro 39 € once",
}

COMPETITORS = {
    "streamladder": dict(
        name="StreamLadder", url="https://streamladder.com", pricing="https://streamladder.com/pricing",
        what="Web and mobile tool that turns stream clips and VODs into vertical videos, with an editor and a publisher",
        runs="In the browser, plus iOS and Android apps",
        sources="Twitch, YouTube and Kick imports, video uploads",
        twitch="Not mentioned on their website",
        editor="Yes: vertical editor with layouts, captions, stickers and effects",
        posting="Yes: TikTok, YouTube, Instagram, Facebook and X, with scheduling",
        price=f"Free plan; Starter $15/month, Creator $27/month, Pro $39/month, or yearly ({CHECKED})",
        better=[
            "It runs in the browser and on iOS and Android, so it isn’t limited to Windows.",
            "It has a full vertical clip editor: layouts, captions, stickers and effects.",
            "It can post and schedule clips to TikTok, YouTube, Instagram, Facebook and X.",
            "Its AI tool, ClipGPT, looks for moments in a VOD (included from the Creator plan, according to their pricing page).",
            "It has extra tools for streamers, such as a montage maker, an emote maker and a schedule maker.",
        ],
        best_for="Clippers and streamers who want to edit, caption and post vertical clips from the browser or a phone, in one place.",
    ),
    "eklipse": dict(
        name="Eklipse", url="https://eklipse.gg", pricing="https://eklipse.gg/help/how-much-does-eklipse-premium-cost/",
        what="AI clip maker for Twitch, Kick and YouTube streamers that finds highlights and turns them into vertical clips",
        runs="Web app, plus iOS and Android apps",
        sources="Twitch, Kick and YouTube Live streams",
        twitch="Not mentioned on their website",
        editor="Yes: AI editing and a studio for vertical clips",
        posting="Yes: TikTok, Instagram Reels, YouTube Shorts and Facebook",
        price=f"Free sign-up; Premium from $24.99/month, Premium Pro $39.99/month ({CHECKED})",
        better=[
            "It runs online, so you don’t need a Windows PC or to keep a program open.",
            "It is built to turn stream highlights into ready-to-post vertical clips for you.",
            "It can publish to TikTok, Instagram Reels, YouTube Shorts and Facebook.",
            "Its website says it supports more than 3,000 games, and it has features for live clipping.",
        ],
        best_for="Streamers who want highlights cut and turned into short videos automatically, without editing themselves.",
    ),
    "opusclip": dict(
        name="OpusClip", url="https://www.opus.pro", pricing="https://www.opus.pro/pricing",
        what="Web app that turns long videos into short clips with captions and reframing, and can publish them",
        runs="In the browser, with an API",
        sources="Uploads, YouTube links, and on paid plans many sources including Twitch",
        twitch="Not mentioned on their website",
        editor="Yes: AI editor, captions, reframing with object tracking",
        posting="Yes: social publishing and scheduling",
        price=f"Free plan; Starter $15/month, Pro $29/month, Business custom ({CHECKED})",
        better=[
            "It works on any long video, not only streams: podcasts, interviews, webinars.",
            "It adds captions and reframes for vertical with object tracking.",
            "It has an AI editor with text-based and timeline editing.",
            "It can publish and schedule to social platforms, and offers an API and integrations.",
            "On paid plans, it imports from many sources, such as Google Drive, Dropbox, Vimeo, Zoom and Twitch, according to their pricing page.",
        ],
        best_for="Creators who repurpose all kinds of long videos into captioned shorts, and want it done in the cloud.",
    ),
}

ROWS = [("what", "What it is"), ("runs", "Where it runs"), ("sources", "Sources"),
        ("twitch", "Shows existing Twitch clips per moment"), ("editor", "Built-in editor"),
        ("posting", "Posts to social platforms"), ("price", "Price")]

UNCLIPPED_DIFF = [
    "It shows, for each moment, how many Twitch clips already cover it. The counts are minimums and only Twitch and Kick clips are counted, but it tells you which moments have no clips yet before you cut.",
    "It measures the streamer’s voice separately from game noise, and the chat reactions (caps, the same message spammed, many chatters), compared to the normal level of that stream.",
    "It runs on your Windows PC. The analysis, your moments and your exports stay on your computer.",
    "It exports timelines for Premiere Pro (.xml) and DaVinci Resolve (.xml or .edl), as well as MP4 files, so you keep editing in your own tools.",
    "Pro is a one-time payment of 39 €, with VAT added at checkout where applicable. It works on 2 PCs and includes all v1.x updates, with a 14-day refund.",
]

UNCLIPPED_LIMITS = [
    "Windows 10/11 only: no Mac, Linux, browser or phone version.",
    "No timeline editor and no posting: it finishes MP4 clips (captions, zoom, chat on clip, handle) but you post them yourself.",
    "It only counts Twitch and Kick clips, not reposts on TikTok, Shorts or Reels.",
]


def vs_page(key, neighbours, image):
    c = COMPETITORS[key]
    n = c["name"]
    table = ("table", ["", "Unclipped", n],
             [[label, UNCLIPPED_ROW[k], c[k]] for k, label in ROWS])
    return dict(
        path=f"/vs/{key}/", short=f"Unclipped vs {n}", image=image,
        title=f"Unclipped vs {n}: an honest comparison",
        desc=f"{n} and Unclipped compared honestly: what each tool does better, who each one is for, where it runs and what it costs ({CHECKED}).",
        h1=f"Unclipped vs {n}",
        intro=(f"{n} is a {c['what'][0].lower() + c['what'][1:]}. Unclipped is a Windows app that finds voice and chat spikes "
               "in a VOD and shows how many Twitch clips already cover each moment. They solve different problems: "
               f"{n} focuses on making and posting clips, Unclipped on choosing moments and avoiding the ones that are "
               "already clipped. Here is what each does better, and who each one is for."),
        sections=[
            ("Comparison table", [
                table,
                f'Facts about {n} come from <a href="{c["url"]}">their website</a> and <a href="{c["pricing"]}">their pricing page</a>, {CHECKED}. Prices and features change: check their pages before you decide.',
            ]),
            (f"What {n} does better", [("ul", c["better"])]),
            ("What Unclipped does differently", [("ul", UNCLIPPED_DIFF)]),
            ("Unclipped’s limits", [("ul", UNCLIPPED_LIMITS),
                                     "We list them because they matter when you choose. If you need any of these, another tool will suit you better, or you can use both."]),
            ("Who each tool is for", [
                ("h3", f"{n} is best for"),
                c["best_for"],
                ("h3", "Unclipped is best for"),
                "Clippers who go through long Twitch, Kick or YouTube VODs, want to see which moments already have Twitch clips before they cut, and edit in Premiere Pro, DaVinci Resolve or CapCut on a Windows PC. Also streamers who clip their own streams and want to keep everything on their computer.",
            ]),
            ("Using both", [
                f"The tools don’t exclude each other. You can find and check moments in Unclipped, export them as MP4 files, and finish them in {n} or any other editor. Or use {n} for posting and Unclipped only to pick moments that aren’t clipped everywhere yet.",
                'Read the <a href="/best-clipping-tools/">comparison of the best clipping tools</a>, <a href="/duplicate-clips/">why duplicate clips get fewer views</a> and the <a href="/guide/">complete clipping guide</a>.',
            ]),
            ("Pricing", [
                f"{n}: {c['price']}. See <a href=\"{c['pricing']}\">their pricing page</a> for current prices.",
                'Unclipped: a free version (1 analysis per week, 10 of 20 moments, 3 MP4 clips per VOD in 720p) and Pro for 39 € once. See <a href="/#pricing">Unclipped pricing</a>.',
            ]),
        ],
        faq=[
            ("Can I use both?", f"Yes. You can find and check moments in Unclipped, export them as MP4 files, then edit or post them with {n}."),
            (f"Does {n} show existing Twitch clips for a moment?", f"Their website doesn’t mention it ({CHECKED})."),
            ("Does Unclipped run on Mac or in the browser?", "No. Unclipped is a Windows 10/11 app."),
            ("Does Unclipped have a subscription?", "No. Pro is 39 € once, with VAT added at checkout where applicable."),
        ],
        neighbours=neighbours,
    )


VS = [
    vs_page("streamladder", ["/vs/eklipse/", "/vs/opusclip/"], "moments"),
    vs_page("eklipse", ["/vs/streamladder/", "/vs/opusclip/"], "results"),
    vs_page("opusclip", ["/vs/streamladder/", "/vs/eklipse/"], "moments"),
]

TOOLS_TABLE = ("table", ["", "Unclipped", "StreamLadder", "Eklipse", "OpusClip"],
               [[label, UNCLIPPED_ROW[k]] + [COMPETITORS[x][k] for x in ("streamladder", "eklipse", "opusclip")] for k, label in ROWS])

NEW = []

NEW.append(dict(
    path="/best-clipping-tools/", short="Best clipping tools", image="results",
    title="Best clipping tools for stream clippers (2026) | Unclipped",
    desc="An honest comparison of clipping tools for stream clippers in 2026: Unclipped, StreamLadder, Eklipse and OpusClip. Features, platforms and prices.",
    h1="Best clipping tools for stream clippers (2026)",
    intro=("There is no single best clipping tool: it depends on what you need. StreamLadder, Eklipse and OpusClip edit "
           "and post clips for you in the cloud. Unclipped, made by us, is a Windows app that finds voice and chat "
           "spikes in a VOD and shows how many Twitch clips already cover each moment, then exports to your editor. "
           "Below is an honest comparison, with prices checked on December 3, 2026."),
    sections=[
        ("How we compared", [
            "We are the makers of Unclipped, so read this with that in mind. We only used facts from each tool’s own website and pricing page, read on December 3, 2026, and we list Unclipped’s limits too. We didn’t test hidden features or invent numbers. Prices and features change; check each tool before you pay.",
        ]),
        ("Comparison table", [TOOLS_TABLE]),
        ("Unclipped", [
            "Best for: clippers who go through long VODs and want to see which moments already have Twitch clips before they cut, then edit in Premiere Pro, DaVinci Resolve or CapCut on a Windows PC.",
            ("ul", ["Shows how many Twitch and Kick clips cover each moment, with their views (minimums).",
                    "Voice measured separately from game noise, chat reactions in any language.",
                    "Runs locally on Windows 10/11; exports .xml, .edl and MP4 (9:16).",
                    "Limits: Windows only, no timeline editor, no posting."]),
            'Pricing: free version, Pro 39 € once. <a href="/#pricing">See Unclipped pricing</a>.',
        ]),
        ("StreamLadder", [
            "Best for: editing, captioning and posting vertical clips from the browser or a phone.",
            ("ul", COMPETITORS["streamladder"]["better"][:4]),
            f'Pricing: {COMPETITORS["streamladder"]["price"]}. <a href="/vs/streamladder/">Read Unclipped vs StreamLadder</a>.',
        ]),
        ("Eklipse", [
            "Best for: streamers who want highlights turned into short videos automatically.",
            ("ul", COMPETITORS["eklipse"]["better"][:4]),
            f'Pricing: {COMPETITORS["eklipse"]["price"]}. <a href="/vs/eklipse/">Read Unclipped vs Eklipse</a>.',
        ]),
        ("OpusClip", [
            "Best for: repurposing any long video, not only streams, into captioned shorts.",
            ("ul", COMPETITORS["opusclip"]["better"][:4]),
            f'Pricing: {COMPETITORS["opusclip"]["price"]}. <a href="/vs/opusclip/">Read Unclipped vs OpusClip</a>.',
        ]),
        ("How to choose", [
            ("ul", [
                "You want everything in the browser, including editing and posting: look at StreamLadder, Eklipse or OpusClip.",
                "You clip many streamers and want to avoid moments that are already everywhere: Unclipped shows the Twitch clip counts.",
                "You edit in Premiere Pro or DaVinci Resolve: Unclipped exports timelines with one marker per moment.",
                "You don’t want a subscription: Unclipped Pro is a one-time payment.",
                "You are on Mac: Unclipped isn’t for you yet.",
            ]),
            'Many clippers combine tools. Read the <a href="/guide/">complete clipping guide</a> and <a href="/make-money-clipping/">how to make money clipping</a>.',
        ]),
    ],
    faq=[
        ("Which clipping tool is the best?", "It depends on what you need. Cloud tools edit and post for you; Unclipped helps you choose moments and avoid the ones already clipped on Twitch."),
        ("Is there a free clipping tool?", "StreamLadder, Eklipse and OpusClip have free plans or a free sign-up, and Unclipped has a free version. Limits differ, so check each one."),
        ("Which tool shows existing Twitch clips?", "Unclipped shows how many Twitch clips cover each moment. The other tools’ websites don’t mention it (checked December 3, 2026)."),
        ("Can I use several tools together?", "Yes. You can pick moments in Unclipped, export MP4 files, then edit or post them with another tool."),
    ],
    neighbours=["/vs/streamladder/", "/guide/"],
))

NEW.append(dict(
    path="/clipping-for-beginners/", short="Clipping for beginners", image="paste",
    title="How to start clipping streams in 2026 | Unclipped",
    desc="A beginner’s guide to clipping streams in 2026: what you need, which streamers to clip, how to find moments, edit vertical clips and post them.",
    h1="How to start clipping streams in 2026",
    intro=("To start clipping, you need a streamer you are allowed to clip, a way to find good moments in their VODs, an "
           "editor for vertical videos and accounts on TikTok, YouTube Shorts or Instagram Reels. You don’t need expensive "
           "gear: a PC and free tools are enough to begin. This page covers the basics, step by step, and where Unclipped "
           "can save you time."),
    sections=[
        ("What clipping is", [
            "Clipping means cutting short videos from longer content, here live streams, and posting them on short-form platforms. Streamers get new viewers, and clippers build their own channels or get paid by campaigns.",
        ]),
        ("What you need", [
            ("ul", [
                "A computer. Unclipped runs on Windows 10/11; many editors run on Windows and Mac.",
                "An editor that exports vertical video: CapCut, Premiere Pro or DaVinci Resolve, for example.",
                "Accounts on the platforms you will post on.",
                "Time to watch streams, or a tool that reads VODs for you.",
            ]),
        ]),
        ("Your first clip, step by step", [
            ("ol", [
                "Pick a streamer who allows clipping, or join a campaign that lists who you may clip.",
                "Open one of their recent VODs.",
                "Find a moment where something happens and the chat reacts.",
                "Cut it so it starts close to the action and ends after the reaction.",
                "Make it vertical (9:16) and add captions.",
                "Write a short title that says what happens without spoiling it.",
                "Post it, credit the streamer and follow the platform’s rules.",
            ]),
        ]),
        ("Find moments faster", [
            'Watching a five-hour VOD takes five hours. Unclipped reads the whole VOD and lists the moments where the streamer’s voice and the chat spiked, with the reason for each one. It also shows how many Twitch clips already cover each moment, so you can skip the ones that are everywhere. See <a href="/twitch-vod-highlight-finder/">how to find the best moments in a Twitch VOD</a>.',
            ("img", "paste", "The Unclipped home screen: paste a Twitch, Kick or YouTube VOD link and click Find moments."),
        ]),
        ("Edit for vertical", [
            'Crop the stream to 9:16, keep the action in the frame, cut dead air, and add readable captions. Unclipped can export each moment as a vertical MP4, centered. Read <a href="/vertical-clips-9-16/">how to make vertical clips for TikTok, Shorts and Reels</a>.',
        ]),
        ("Avoid beginner mistakes", [
            ("ul", [
                "Clipping without permission.",
                "Posting the same moment everyone already posted.",
                "Long intros before the action.",
                "Captions that are too small or hidden by the platform’s buttons.",
                "Giving up after a few clips: results vary a lot from one clip to another.",
            ]),
            'Read <a href="/duplicate-clips/">why duplicate clips get fewer views</a>.',
        ]),
        ("Getting paid later", [
            'Once you can make clips quickly, you can join paid campaigns. Read <a href="/make-money-clipping/">how to make money clipping</a> and the <a href="/guide/">complete guide to clipping streams</a>.',
        ]),
    ],
    faq=[
        ("Do I need to pay to start clipping?", "No. You can start with free editors and the free version of Unclipped: 1 analysis per week, 10 of 20 moments and 3 MP4 clips per VOD in 720p."),
        ("Do I need permission to clip a streamer?", "Yes. Clip your own streams, streamers who allow clipping, or creators listed in a campaign you joined."),
        ("Which editor should I use?", "Any editor that exports vertical video works, such as CapCut, Premiere Pro or DaVinci Resolve."),
        ("Can I clip on a Mac with Unclipped?", "No. Unclipped runs on Windows 10 and 11 only."),
    ],
    neighbours=["/guide/", "/make-money-clipping/"],
))

NEW.append(dict(
    path="/make-money-clipping/", short="Making money clipping", image="export",
    title="How to make money clipping (Whop, Content Rewards, Kick)",
    desc="How clippers get paid in 2026: campaigns on Content Rewards and Whop, rates per 1,000 views with sources, Kick streams, and what to watch out for.",
    h1="How to make money clipping (Whop, Content Rewards, Kick)",
    intro=("Most clippers get paid through campaigns: a brand or a creator pays for the views of the clips you post. "
           "Marketplaces such as Content Rewards list these campaigns, and Whop processes their payouts. Rates vary by "
           "campaign; as an estimate, Content Rewards reported a median listed rate of about $1 per 1,000 views in "
           "November 2026. Nothing guarantees earnings. Unclipped doesn’t pay you: it helps you find moments faster."),
    alternates={"en": "/make-money-clipping/", "fr": "/fr/gagner-argent-clipping/"},
    sections=[
        ("The ways clippers get paid", [
            ("ul", [
                "<strong>Per views (CPM)</strong>: you are paid for every 1,000 views on the clips you post.",
                "<strong>Per post</strong>: a fixed amount per accepted video.",
                "<strong>Retainer</strong>: a regular payment to clip a creator for a period.",
                "<strong>Pool</strong>: a budget shared between clippers according to results.",
                "<strong>Directly</strong>: a streamer pays you to clip their channel.",
            ]),
            "Content Rewards lists CPM, per post, retainer and pool as payout models on its own website.",
        ]),
        ("Content Rewards and Whop", [
            "Content Rewards describes itself as a clipping and UGC campaign marketplace where brands and agencies launch campaigns and creators get paid for the views their videos earn. It says it is run by Content Rewards Inc., independent of Whop, and that Whop processes the payouts. It also says “Whop Content Rewards” is an older name for Content Rewards.",
            "According to its pages, Content Rewards takes a 10% creator fee on per-view pay. Check the current terms on their website before you start.",
        ]),
        ("How much campaigns pay", [
            f"On November 10, 2026, {CR_SOURCE} reported a median listed rate of $1.0875 per 1,000 views across 707 live campaigns. A recheck on November 16 gave a median of $1.00 across 710 campaigns with a fixed rate, and the November 23 update also gave $1.00.",
            "Read these numbers as estimates. They are rates listed by campaigns, not what clippers actually earned, and the page itself says so. Your earnings depend on the campaign, the views your clips get and the fees.",
        ]),
        ("Kick", [
            "Kick streams can be clipped like any other stream when the creator allows it, and some campaigns may include Kick creators. We found no official Kick program that pays clippers (checked December 2, 2026). The views that pay are usually on TikTok, YouTube Shorts, Instagram Reels, X or Facebook, where you post the clips.",
            'To clip Kick VODs on Windows, read <a href="/kick-clipping-tool/">Kick clipping tool</a>.',
        ]),
        ("A workflow that saves time", [
            ("ol", [
                "Join a campaign and read the brief: who to clip, where to post, length, tags.",
                "Paste the creator’s VOD link in Unclipped.",
                "Check which moments have no Twitch clips yet, and read the whole VOD, including the last hours.",
                "Export the moments as vertical MP4 files or as a timeline for your editor.",
                "Edit, add captions, post, and submit your links to the campaign.",
            ]),
            ("img", "export", "Exporting moments from Unclipped as vertical MP4 files."),
            'More in <a href="/whop-clipping-tool/">the guide for Whop and Content Rewards clippers</a>.',
        ]),
        ("What to watch out for", [
            ("ul", [
                "Campaigns that ask you to pay before you can earn.",
                "Rules you didn’t read: posts that break the brief may not be paid.",
                "Clipping without permission: it can get your accounts removed.",
                "Promises of guaranteed income. No tool or campaign can promise views.",
            ]),
            'Start with <a href="/clipping-for-beginners/">how to start clipping streams</a> and the <a href="/guide/">complete clipping guide</a>.',
        ]),
    ],
    faq=[
        ("How much do clippers make per 1,000 views?", "It varies by campaign. Content Rewards reported a median listed rate of $1.0875 per 1,000 views in November 2026, then $1.00 in later updates. These are listed rates, not earnings."),
        ("Is Content Rewards part of Whop?", "Content Rewards says it is run by Content Rewards Inc., independent of Whop, and that Whop processes the payouts."),
        ("Does Kick pay clippers?", "We found no official Kick program that pays clippers (checked December 2, 2026). Clippers are usually paid by campaigns or by creators."),
        ("Does Unclipped pay me or guarantee earnings?", "No. Unclipped is a tool to find and export moments. It doesn’t pay clippers or guarantee views."),
    ],
    neighbours=["/whop-clipping-tool/", "/clipping-for-beginners/"],
))

NEW.append(dict(
    path="/youtube-vod-clipping/", short="Clipping YouTube VODs", image="moments",
    title="Clip YouTube VODs and live replays on Windows | Unclipped",
    desc="How to clip YouTube VODs and live replays: find the voice and chat spikes, preview them and export to Premiere Pro, DaVinci Resolve or vertical MP4.",
    h1="How to clip YouTube VODs and live replays",
    intro=("Paste the link of a YouTube video or a finished live stream into Unclipped. It reads the audio and, when the "
           "video has one, the live chat replay, then lists the moments where the voice and the chat spiked. You preview "
           "them, trim them and export them to Premiere Pro, DaVinci Resolve or MP4, also in 9:16. The clip counts only "
           "cover Twitch clips, so they don’t apply to YouTube."),
    sections=[
        ("Step by step", [
            ("ol", [
                "Copy the link of the YouTube video or live replay.",
                "Paste it in Unclipped and click Find moments.",
                "Unclipped reads the audio and the live chat replay if there is one. Without chat, it works on the audio only and tells you.",
                "Go through the moments: timecode, reason and signals.",
                "Preview a moment, trim it, keep it or skip it.",
                "Export to Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) or MP4, also in 9:16.",
            ]),
            ("img", "moments", "Moments found in a VOD, each with its reason and signals."),
        ]),
        ("Live replays vs regular videos", [
            "A finished YouTube live stream keeps its chat replay, so Unclipped can measure both the voice and the chat. A regular video has no live chat: Unclipped then uses the audio only. The voice is still separated from background noise and music.",
        ]),
        ("Twitch streamers who also stream on YouTube", [
            'If a creator streams on Twitch and YouTube, analyzing the Twitch VOD gives you the Twitch clip counts for each moment. That helps you <a href="/duplicate-clips/">avoid moments that are already clipped everywhere</a>. See also <a href="/twitch-vod-highlight-finder/">finding moments in a Twitch VOD</a>.',
        ]),
        ("Local video files", [
            "You can also open a video file from your PC, for example a recording of your own stream. Unclipped analyzes the audio; there is no chat for local files.",
        ]),
        ("Exports", [
            'Each moment can become an MP4 for CapCut or any editor, or part of a timeline with one marker per moment. Read <a href="/twitch-clips-to-premiere-davinci/">exporting moments to Premiere Pro and DaVinci Resolve</a> and <a href="/vertical-clips-9-16/">vertical clips in 9:16</a>, or go back to the <a href="/guide/">complete clipping guide</a>.',
        ]),
    ],
    faq=[
        ("Does Unclipped read the YouTube live chat?", "Yes, when the video has a live chat replay. Otherwise it works on the audio only."),
        ("Does it count YouTube clips or Shorts?", "No. Only Twitch and Kick clips are counted."),
        ("Can I analyze a video file from my PC?", "Yes. Open a video file and Unclipped analyzes its audio."),
        ("Which formats can I export?", "Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) and MP4, also in vertical 9:16."),
    ],
    neighbours=["/kick-clipping-tool/", "/twitch-clips-to-premiere-davinci/"],
))

NEW.append(dict(
    path="/twitch-clips-to-premiere-davinci/", short="Export to Premiere Pro and DaVinci Resolve", image="export",
    title="Export stream moments to Premiere Pro and DaVinci Resolve",
    desc="Send the moments of a Twitch, Kick or YouTube VOD to Premiere Pro or DaVinci Resolve as a timeline (.xml or .edl) with one marker per moment.",
    h1="Export stream moments to Premiere Pro and DaVinci Resolve",
    intro=("Unclipped exports the moments you keep as a timeline: an .xml file for Premiere Pro, and an .xml or .edl file "
           "for DaVinci Resolve. The moments are placed end to end, with one marker per moment that carries its number "
           "and the reason it came up. Only the segments you keep are downloaded, with the start and end you set. You "
           "can also export one MP4 per moment."),
    sections=[
        ("What you get", [
            ("table", ["Editor", "File", "Content"], [
                ["Premiere Pro", ".xml timeline", "Moments end to end, one marker per moment"],
                ["DaVinci Resolve", ".xml or .edl timeline", "The same timeline, as .xml or as an .edl"],
                ["CapCut or any editor", "MP4 files", "One MP4 per moment, named by number, time and chat word"],
            ]),
            "The numbers stay the same everywhere: moment #3 in the app is #3 in the marker and in the file names.",
        ]),
        ("Step by step", [
            ("ol", [
                "Analyze a VOD in Unclipped and keep the moments you want (checkbox or the X key).",
                "Trim them if needed: the exports use the start and end you set.",
                "Choose Premiere Pro, DaVinci Resolve or MP4 clips in the export panel.",
                "Click Export. Unclipped downloads only the segments you kept and writes the timeline.",
                "Import the .xml in Premiere Pro, or the .xml or .edl in DaVinci Resolve.",
            ]),
            ("img", "export", "The export panel with the list of editors and the Vertical 9:16 option."),
        ]),
        ("Editing tips", [
            ("ul", [
                "Use the markers to jump from moment to moment in your timeline.",
                "Build a vertical sequence in your editor if you want a facecam-on-top layout.",
                "Captions: burn them into the MP4 with Unclipped, or edit the .srt that comes with timeline exports.",
            ]),
            'For vertical layouts, read <a href="/vertical-clips-9-16/">vertical clips in 9:16</a>.',
        ]),
        ("Free version and Pro", [
            'Timeline exports to Premiere Pro and DaVinci Resolve are part of Pro, in 1080p. The free version exports 3 MP4 clips per VOD in 720p. See <a href="/#pricing">pricing</a>, <a href="/twitch-vod-highlight-finder/">how to find moments in a Twitch VOD</a> and the <a href="/guide/">complete clipping guide</a>.',
        ]),
    ],
    faq=[
        ("Which file do I import in DaVinci Resolve?", "The .xml or the .edl timeline. Both contain your moments end to end."),
        ("Are the full VODs downloaded?", "No. Only the segments you keep are downloaded."),
        ("Is the Premiere Pro export free?", "No. Premiere Pro and DaVinci Resolve exports are part of Pro. The free version exports 3 MP4 clips per VOD in 720p."),
        ("Do the exports keep my trims?", "Yes. Every export uses the start and end you set."),
    ],
    neighbours=["/vertical-clips-9-16/", "/youtube-vod-clipping/"],
))

NEW.append(dict(
    path="/vertical-clips-9-16/", short="Vertical clips in 9:16", image="export",
    title="Vertical 9:16 clips for TikTok, Shorts and Reels | Unclipped",
    desc="How to turn horizontal stream moments into vertical 9:16 clips for TikTok, YouTube Shorts and Instagram Reels, from crop to captions and length.",
    h1="Vertical clips in 9:16 for TikTok, Shorts and Reels",
    intro=("Streams are horizontal (16:9) and short-form platforms are vertical (9:16), so you have to choose what stays "
           "in the frame. The quickest way is a preset: Unclipped exports each moment as a vertical MP4 for TikTok, "
           "Shorts or Reels, and its speaker zoom can follow the face or put the facecam on top. Captions can be "
           "burnt in too, all on your PC."),
    sections=[
        ("Three common layouts", [
            ("ul", [
                "<strong>Centered crop</strong>: the middle of the screen, full height. Fast, works when the action is in the center.",
                "<strong>Facecam on top</strong>: the streamer’s camera above, the game below. Shows the reaction and the cause.",
                "<strong>Zoom on the action</strong>: a part of the screen enlarged, for chats, menus or small details.",
            ]),
        ]),
        ("Exporting vertical clips from Unclipped", [
            ("ol", [
                "Keep the moments you want and trim them.",
                "In the export panel, choose MP4 clips and check Vertical 9:16.",
                "Export: each moment becomes a vertical MP4, cropped in the center.",
                "Open the files in your editor to add captions or change the layout.",
            ]),
            ("img", "export", "Exporting MP4 clips with the Vertical 9:16 option checked."),
            "In Pro, MP4 exports are in 1080p. The free version exports 3 MP4 clips per VOD in 720p.",
        ]),
        ("Captions and safe areas", [
            "Most editors can generate captions. Read them again, because names and slang are often transcribed wrong. Keep them large and away from the bottom and the right side of the screen, where the platforms show buttons and descriptions.",
        ]),
        ("Length", [
            'Cut as close to the action as the context allows, and end after the reaction. If you post on TikTok and want to be eligible for its rewards program, clips must be over one minute: Unclipped’s TikTok mode makes every moment 61 seconds or longer. Campaigns may have their own rules; read the brief. More in the <a href="/guide/">complete clipping guide</a>.',
        ]),
        ("Before you post", [
            'Check that the moment isn’t already everywhere: read <a href="/duplicate-clips/">why duplicate clips get fewer views</a>. To get the moments into a timeline instead, see <a href="/twitch-clips-to-premiere-davinci/">exporting to Premiere Pro and DaVinci Resolve</a>.',
        ]),
    ],
    faq=[
        ("Does Unclipped make vertical clips?", "Yes. MP4 exports can be cropped to vertical 9:16, centered."),
        ("Can Unclipped put the facecam on top?", "Yes. The speaker zoom has a facecam-on-top mode, with a frame you place on the facecam."),
        ("Does Unclipped add captions?", "Yes. Auto captions are made on your PC and burnt into the MP4, in 7 styles."),
        ("How long should a vertical clip be?", "As long as the moment needs. For TikTok’s rewards program, clips must be over one minute, which the TikTok mode handles."),
    ],
    neighbours=["/twitch-clips-to-premiere-davinci/", "/clipping-for-beginners/"],
))

ABOUT_SECTIONS = [
    ("Who makes Unclipped", [
        "Unclipped is made by Mohamed Jennane, an independent developer. He designs, builds and supports the app himself, and answers the support emails.",
    ]),
    ("Why it exists", [
        "Clipping streams has become a real activity: clippers cut moments from long streams and post them on TikTok, YouTube Shorts and Instagram Reels, often for paid campaigns. The same problem kept coming back: the biggest moments of a stream get clipped by many people, and the copies compete for the same viewers.",
        "Unclipped was made to answer one question before you cut: which moments of this VOD already have Twitch clips? It shows it for every moment it finds, so you can choose knowing what’s already out there.",
    ]),
    ("How the detection works", [
        "Unclipped reads the audio and the chat replay of a VOD, and measures a few signals you can check yourself.",
        ("ul", [
            "The streamer’s voice, separated from game sounds such as explosions and gunfire.",
            "How the chat reacts: messages in caps, the same message spammed, how many different people type at once, and words that suddenly show up everywhere. It doesn’t rely on a word list, so it works in any language.",
            "Each signal is compared to the normal level of that stream, not to other streamers.",
        ]),
        "The moments are the places where these signals spike, and the tags show which ones did. It’s a measurement, not a verdict: you decide what makes a good clip.",
        "Then Unclipped reads the clips created on Twitch for that VOD and matches them to each moment. The counts are minimums, because the platforms don’t always return every clip, and only Twitch and Kick clips are counted.",
    ]),
    ("What runs where", [
        "Unclipped is a Windows 10/11 app. The analysis runs on your PC and nothing is uploaded to us. The app connects to Twitch (with your own account), Kick, YouTube, GitHub for tool updates and Freemius for the license.",
    ]),
    ("What it doesn’t do", [
        ("ul", [
            "It doesn’t run on Mac or Linux.",
            "It doesn’t see reposts on TikTok, YouTube Shorts or Reels.",
            "It doesn’t post your clips, and it isn’t a timeline editor.",
            "It doesn’t promise views or earnings.",
        ]),
    ]),
    ("Learn more", [
        'Read the <a href="/guide/">complete guide to clipping streams</a>, <a href="/duplicate-clips/">why duplicate clips get fewer views</a>, the <a href="/changelog/">changelog</a> and the <a href="/#pricing">pricing</a>.',
    ]),
    ("Links and contact", [
        'The app’s releases and this website are on <a href="https://github.com/mohamedjennane53-design/unclipped">GitHub</a>. Social accounts will be listed here when they are available.',
        'Email <a href="mailto:unclippedsupport@gmail.com">unclippedsupport@gmail.com</a>. Tell us what you tried and what happened, and add the VOD link if you can.',
    ]),
]
