"""Extra sections inserted into existing pages (before their last section). Same rules: true facts only."""

EXTRA = {}

EXTRA["/guide/"] = [
    ("Set up a simple workflow", [
        "Clipping gets easier when every VOD goes through the same steps. A simple setup is enough:",
        ("ol", [
            "One folder per streamer, and one subfolder per VOD.",
            "A list of the VODs you analyzed, with the date and the moments you kept.",
            "Exports named so you can find them again. Unclipped names MP4 files by number, time and chat word, like 03_4-07-14_DEAL.mp4, and the number matches the marker in the timeline.",
            "A log of what you posted: platform, link, date, and the campaign if there is one.",
        ]),
        "This makes it easy to answer a campaign that asks for your links, and to avoid posting the same moment twice yourself.",
    ]),
    ("Clip live streams", [
        "Some moments are worth posting while the stream is still running. Unclipped Pro has a live mode that follows up to 2 Twitch or Kick channels at once. It measures the same voice and chat signals in real time, saves each spike as an MP4 on your PC about 20 seconds after the peak, and counts the Twitch clips as viewers make them, updated every minute.",
        "A Windows notification tells you when a new moment is saved, and Twitch ads are never recorded into your moments. When the stream ends, you can analyze the full VOD to catch what you missed.",
        ("img", "live", "Live mode following two Twitch channels, with a saved moment and its Twitch clip count."),
    ]),
    ("Learn from your results", [
        "Look back at your clips after a few days. Which ones held viewers? Which hooks worked? Which streamers and which kinds of moments did better? Keep notes: over time you will see patterns that apply to the streamers you clip.",
        "Note the signals of the moments that worked. If moments with a long reaction or many chatters keep doing well for a streamer, look for those tags first in their next VOD. Treat this as your own observation, not a rule: results vary a lot from one clip to another.",
    ]),
    ("Checklist before you post", [
        ("ul", [
            "I am allowed to clip this streamer, on this platform.",
            "The moment isn’t already everywhere: I checked the Twitch clips.",
            "The clip starts close to the action and ends after the reaction.",
            "The important part stays inside the vertical frame.",
            "Captions are correct, readable and away from the platform’s buttons.",
            "The length fits the campaign brief and the platform.",
            "The title says what happens without spoiling it.",
            "The streamer is credited, and the campaign’s tags and links are there.",
        ]),
    ]),
    ("Glossary", [
        ("ul", [
            "<strong>VOD</strong>: the recording of a past stream, kept on Twitch, Kick or YouTube.",
            "<strong>Clip</strong>: a short extract. On Twitch, viewers create clips from the stream; clippers then edit and repost moments elsewhere.",
            "<strong>CPM</strong>: a payment per 1,000 views.",
            "<strong>9:16</strong>: the vertical format of TikTok, YouTube Shorts and Instagram Reels.",
            "<strong>Hook</strong>: the first seconds or the title that make people keep watching.",
            "<strong>Safe area</strong>: the part of the screen not covered by the platform’s buttons and text.",
            "<strong>XML / EDL</strong>: timeline files that Premiere Pro and DaVinci Resolve can import.",
        ]),
    ]),
]

EXTRA["/twitch-vod-highlight-finder/"] = [
    ("Reading a moment card", [
        "Each moment in the list is a card with the same layout:",
        ("ul", [
            "A checkbox to keep or skip it, and a number such as #3. The number is the rank found by the analysis and never changes, even when you filter the list.",
            "A thumbnail taken at the peak of the moment.",
            "The timecode in the VOD and the duration, for example 4:07:14 and 32s.",
            "The Twitch status: No Twitch clips yet, or N Twitch clips.",
            "The reason, for example Chat exploded: \"DEAL\" or Loudest moment of the stream, and the signal tags.",
            "When there are Twitch clips, a hook idea: the title of the most viewed clip.",
        ]),
    ]),
    ("Trimming a moment", [
        "The detected start and end are a starting point. Under the preview, a trim bar shows a few minutes of the VOD around the moment. Drag the handles, move the start or the end by one second, or set them at the playback position. A moment can be between 5 seconds and 3 minutes long. Reset brings back the detected bounds.",
        "Your trims are kept for the VOD and used by every export, whether you export MP4 files or a timeline.",
    ]),
    ("Keyboard shortcuts", [
        ("ul", [
            "Up and down arrows: previous and next moment.",
            "Space: play or pause the preview.",
            "X: keep or skip the moment.",
            "I and O: set the start or the end at the playback position.",
            "E: export.",
        ]),
        'With the keyboard, going through 30 moments takes a few minutes. Then read <a href="/twitch-clips-to-premiere-davinci/">how to export the moments to Premiere Pro or DaVinci Resolve</a>.',
    ]),
]

EXTRA["/kick-clipping-tool/"] = [
    ("Kick and Twitch VODs in Unclipped", [
        ("table", ["", "Kick VOD", "Twitch VOD"], [
            ["Voice and chat signals", "Yes", "Yes"],
            ["Up to 50 moments (30 by default)", "Yes", "Yes"],
            ["Clip count per moment", "Kick clips (Pro)", "Twitch clips (Pro, minimums)"],
            ["Hook ideas from clip titles", "Yes", "Yes"],
            ["Exports: Premiere Pro, DaVinci Resolve, MP4, 9:16", "Yes", "Yes"],
            ["Live mode (Pro)", "Yes", "Yes (2 channels at once, Twitch or Kick)"],
        ]),
    ]),
    ("Tips for clipping Kick streams", [
        ("ul", [
            "Read the streamer’s rules about clipping, and the campaign brief if you work on one.",
            "Kick chats can be fast and multilingual. Unclipped’s chat signals don’t rely on a word list, so caps, spam and the number of chatters are measured the same way in any language.",
            "Long Kick streams often have strong moments late. Look at the end of the list and the hype curve, not only the first hour.",
            "If the streamer also streams on Twitch, analyze the Twitch VOD too: Twitch clips and Kick clips are counted separately on each platform’s VOD.",
        ]),
    ]),
    ("A workflow for multi-platform streamers", [
        ("ol", [
            "Analyze the Kick VOD to find the moments of that stream.",
            "If the same creator streams on Twitch, analyze their Twitch VODs too: each VOD shows the clips made on its own platform.",
            "Keep the moments that fit your campaign, trim them and export them in 9:16.",
            "Post on the platforms your campaign accepts, and keep a log of your links.",
        ]),
    ]),
]

EXTRA["/duplicate-clips/"] = [
    ("Reading the three statuses", [
        ("table", ["Status", "Meaning", "What to do"], [
            ["No Twitch clips yet", "Twitch returned no clip for this moment when you analyzed the VOD", "A good candidate: preview it first"],
            ["1 to 9 Twitch clips", "A few clips exist on Twitch", "Check whether your angle or edit can be different"],
            ["10 Twitch clips or more", "The moment is clipped a lot on Twitch", "Expect it to be reposted widely; skip it or find a new angle"],
        ]),
        "Remember that the counts are minimums and only cover Twitch and Kick clips.",
    ]),
    ("A routine to avoid duplicates", [
        ("ol", [
            "Analyze the VOD as soon as it is available, and again later if you come back to it: new clips can appear.",
            "Turn on Only unclipped and go through those moments first.",
            "Look at the end of the stream: scroll the list and the hype curve to the last hours.",
            "For moments with a few clips, read the hook idea to see how viewers already described them.",
            "Keep a log of what you posted, so you don’t post the same moment twice yourself.",
        ]),
    ]),
    ("When a popular moment is still worth it", [
        "Sometimes the biggest moment of a stream is still worth clipping: you have a better edit, more context, or you post on a platform where it isn’t everywhere yet. That is your call. Unclipped doesn’t hide crowded moments by default; it shows how crowded they are on Twitch so you can decide.",
    ]),
]

EXTRA["/whop-clipping-tool/"] = [
    ("Reading a campaign brief", [
        ("ul", [
            "Which creators you may clip, and from which platforms.",
            "Where to post: TikTok, YouTube Shorts, Instagram Reels, X, Facebook.",
            "Length, format and caption rules.",
            "Required tags, links, mentions and disclosures.",
            "How and when to submit your links, and how views are counted.",
            "The rate, the budget and any fees.",
        ]),
        "Keep the brief open while you choose moments in Unclipped: it tells you which moments fit before you spend time editing.",
    ]),
    ("Organizing your exports", [
        "Unclipped names each MP4 with the moment number, its time in the VOD and a word from the chat, for example 03_4-07-14_DEAL.mp4. The same number appears in the app and in the timeline markers, so you always know which file is which moment.",
        "Keep one folder per campaign and per VOD, and a log of the links you submitted. Campaigns may ask for proof, and a log saves time.",
    ]),
    ("Using live mode on campaigns", [
        "If a campaign covers a creator who streams on Twitch, live mode (Pro) can follow their channel while they stream, save each spike as an MP4 about 20 seconds after the peak and count the Twitch clips every minute. You can start editing before the stream ends. Follow the campaign’s rules on what you may post and when.",
    ]),
]

EXTRA["/gta-6-clipping/"] = [
    ("Role-play and multi-streamer sessions", [
        "Role-play sessions often have several streamers in the same scene, each with their own point of view. Clip only the streamers you are allowed to clip, and analyze each streamer’s own VOD: the voice, the chat and the Twitch clips are those of that stream.",
        "When the same scene happens on several streams, the moment can be clipped many times across channels. Check the Twitch clip count on the VOD of the streamer you clip.",
    ]),
    ("Use the hype curve on long sessions", [
        "On a long GTA session, the hype curve shows where the activity was, from the first minute to the last. Look for clusters: a series of spikes close together often means a long scene, which can make a longer clip or a 61-second clip in the TikTok mode.",
        "Click the curve to jump to the closest moment, then trim it to the part that tells the story.",
    ]),
    ("Posting GTA clips", [
        ("ul", [
            "Credit the streamer and follow the campaign’s or the streamer’s rules.",
            "Avoid spoilers in titles when the game is new.",
            "Follow each platform’s rules about game footage and reposted content.",
            "Keep the action inside the vertical frame: in-game text and maps are often at the edges.",
        ]),
    ]),
]

VS_EXTRA = [
    ("Two example workflows", [
        ("h3", "Pick moments in Unclipped, finish elsewhere"),
        ("ol", [
            "Analyze the VOD in Unclipped and turn on Only unclipped.",
            "Keep and trim the moments you want.",
            "Export MP4 files, vertical if you like.",
            "Import them into your editor or posting tool, add captions and post.",
        ]),
        ("h3", "Everything in one cloud tool"),
        ("ol", [
            "Import the stream or VOD into the cloud tool.",
            "Let it suggest clips, then edit them in the browser.",
            "Post or schedule them from the same tool.",
        ]),
        "The first workflow gives you control over which moments you pick and where you edit. The second saves steps if you are happy with the tool’s suggestions and editor.",
    ]),
    ("Questions to ask before you choose", [
        ("ul", [
            "Which platforms do I clip from: Twitch, Kick, YouTube?",
            "Do I need to know which moments already have Twitch clips?",
            "Do I edit in Premiere Pro, DaVinci Resolve or CapCut, or in the browser?",
            "Do I need automatic captions and posting?",
            "Am I on Windows, Mac or a phone?",
            "Do I prefer a subscription or a one-time payment?",
        ]),
    ]),
]

ABOUT_EXTRA = [
    ("Principles", [
        ("ul", [
            "Measure, don’t promise. Unclipped shows what spiked and what’s already clipped on Twitch; it never promises views or earnings.",
            "Say what we don’t see. Clip counts are minimums, and only Twitch and Kick clips are counted.",
            "Keep it on your PC. The analysis runs locally and nothing is uploaded to us.",
            "Pay once. Pro is a one-time payment with all v1.x updates, not a subscription.",
        ]),
    ]),
    ("Updates and releases", [
        'Each version of Unclipped is published on GitHub with its release notes, and the installer comes with a SHA-256 checksum. The <a href="/changelog/">changelog</a> lists every version with its date. Pro includes all v1.x updates.',
    ]),
]

EXTRA["/kick-clipping-tool/"] += [
    ("Choosing which Kick moments to keep", [
        "The list gives you candidates, not answers. A few questions help you decide quickly:",
        ("ul", [
            "Does the moment make sense without the rest of the stream, or does it need a sentence of context in the title?",
            "Is the reaction visible or audible in the first seconds?",
            "Did several signals spike together, for example Voice spike and Many chatters? That often means the whole chat reacted to the same thing.",
            "Is it a long reaction? Long reactions are easier to cut into 61-second clips with the TikTok mode.",
            "Does it fit the campaign or the streamer’s rules?",
        ]),
        "Preview the moment, trim it to the part that tells the story, and skip it if it doesn’t work. With the keyboard, X keeps or skips a moment and the arrows move through the list.",
    ]),
    ("Captions and length for Kick clips", [
        'Kick streams are often in fast, casual speech. Generate captions in your editor and read them again. Keep the clip as long as the moment needs, and use the TikTok mode when you need clips of 61 seconds or more. More details in <a href="/vertical-clips-9-16/">vertical clips in 9:16</a> and the <a href="/guide/">complete clipping guide</a>.',
    ]),
]

EXTRA["/duplicate-clips/"] += [
    ("Why the last hours matter", [
        "On a long stream, most viewers and most clippers are there at the start. As the hours go by, fewer people watch live, fewer Twitch clips are made, and clippers who go through the VOD by hand often stop before the end.",
        "Unclipped reads the whole VOD the same way, from the first minute to the last, and each moment is compared to the normal level of that stream. A strong reaction in the last hour is listed like one in the first hour, with its own Twitch clip count.",
    ]),
    ("What Unclipped can’t tell you", [
        ("ul", [
            "Whether a moment was reposted on TikTok, Shorts or Reels without a Twitch clip.",
            "How many views other clippers got on the same moment.",
            "Whether a moment will do well for you.",
        ]),
        "It gives you one reliable signal, the Twitch clips that exist for each moment, and leaves the judgment to you.",
    ]),
]

EXTRA["/whop-clipping-tool/"] += [
    ("From VOD to submitted link", [
        "Here is what a typical session can look like, from a new VOD to links you can submit:",
        ("ol", [
            "Read the brief again and note the length and the platforms.",
            "Paste the creator’s latest VOD in Unclipped and let it read the whole stream.",
            "Turn on Only unclipped and preview those moments first, then look at the moments with a few Twitch clips.",
            "Keep the moments that fit the brief, and trim each one so it starts close to the action.",
            "Turn on the TikTok mode if the campaign or the platform needs clips over one minute.",
            "Export the moments as vertical MP4 files, or as a timeline if you edit in Premiere Pro or DaVinci Resolve.",
            "Add captions and the required tags, post, then submit your links and write them in your log.",
        ]),
    ]),
    ("Quality checks before you submit", [
        ("ul", [
            "The clip respects the length and format in the brief.",
            "The creator is the one the campaign allows, and the content is from an allowed source.",
            "Captions are correct and readable.",
            "Required tags, links and disclosures are in place.",
            "You haven’t already posted the same moment for this campaign.",
        ]),
        'For more on payouts and rates, read <a href="/make-money-clipping/">how to make money clipping</a>.',
    ]),
]

EXTRA["/gta-6-clipping/"] += [
    ("What to look for in a GTA stream", [
        "Every streamer is different, so let the signals point you to the moments, then judge them yourself. In GTA streams, the moments that spike are often:",
        ("ul", [
            "Sudden surprises: something goes wrong, or very right, and the streamer reacts out loud.",
            "Funny conversations with other players, where the streamer laughs and the chat spams the same message.",
            "Long scenes with many chatters reacting together, which can make longer clips.",
            "Calm moments that turn suddenly: they stand out because each signal is compared to the normal level of that stream.",
        ]),
        "A spike can also be a technical problem or an alert. Preview before you keep a moment.",
    ]),
    ("Free version and Pro for GTA clippers", [
        'The free version gives you 1 analysis per week (your first one fully unlocked), 10 of 20 moments and 3 MP4 clips per VOD in 720p. Long GTA sessions often have many moments, so Pro lists up to 50 per analysis (30 by default), shows the Twitch clip status on every moment, and adds 1080p exports, 9:16, the TikTok mode and live mode for 2 Twitch channels. Pro is 39 € once. See <a href="/#pricing">pricing</a>.',
    ]),
    ("Exporting the right format", [
        'For quick posts, export vertical MP4 files. For a full edit with a facecam layout, export a timeline to Premiere Pro or DaVinci Resolve: each moment has a marker with its number and reason. Read <a href="/twitch-clips-to-premiere-davinci/">exporting moments to Premiere Pro and DaVinci Resolve</a>.',
    ]),
]
