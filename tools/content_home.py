"""Unclipped 1.2.0 features (single source for the home page, /features/, /pricing/, JSON-LD and llms.txt),
the home FAQ, the pricing FAQ, the Discord guide and the Clips Kitty comparison. Facts from the app's code and
CHANGELOG (version 1.2.0, December 3, 2026)."""

VERSION = "1.2.0"
INSTALLER = "~130 MB"
VOD_NOTE = ("Measured on a public Twitch VOD by Inoxtag (twitch.tv/videos/2918672343, 2 h 41 min), "
            "analyzed on December 3, 2026.")

# plan: "free" (Free and Pro), "pro" (Pro only), or a dict for different limits
BLOCKS = [
    ("find", "Find the moments", "Paste a Twitch, Kick or YouTube VOD and see where the stream reacted, in minutes instead of hours.", "search"),
    ("check", "Check duplicates", "See which moments already have Twitch or Kick clips, and how many views those clips have.", "results"),
    ("edit", "Finish the clips", "Captions, zoom on the speaker, chat on the clip and more, done on your PC.", "captions"),
    ("export", "Export anywhere", "Timelines for Premiere Pro and DaVinci Resolve, or MP4 clips ready for TikTok, Shorts and Reels.", "export"),
    ("live", "Live mode", "Follow up to 2 Twitch or Kick channels and catch spikes while the stream is still running.", "live"),
]

FEATURES = [
    # find
    dict(id="detection", block="find", name="Voice and chat detection", plan="free",
         short="Finds the spikes in the streamer’s voice and in chat reactions.",
         detail=("The streamer’s voice is measured separately from game noise such as explosions and gunfire. The chat is "
                 "read for messages in caps, the same message spammed, how many different people type at once and words "
                 "that suddenly show up everywhere, in any language. Each signal is compared to the normal level of that "
                 "stream, and every moment says why it came up."),
         why="Go through a long VOD in minutes, and judge each moment with its reason in front of you."),
    dict(id="moments", block="find", name="Up to 50 moments per analysis", plan={"free": "10 of 20 unlocked", "pro": "Up to 50 (30 by default)"},
         short="Choose 10, 20, 30 or 50 moments per VOD.",
         detail="Pro lists up to 50 moments per analysis, 30 by default. The free version lists 20 and unlocks 10 of them; your very first analysis is fully unlocked.",
         why="More candidates on long streams, so you can skip the crowded ones and still have enough to post."),
    dict(id="chat-search", block="find", name="Chat search", plan="free", image="search",
         short="Type a word, an emote or a “quoted phrase” and see when the chat said it.",
         detail=("A curve shows when the chat said it across the stream, with the busiest peaks listed. Add a peak as a "
                 "moment in one click. Suggestions show the words that exploded in this chat."),
         why="Find the running joke, the emote spam or the moment a name was shouted, even if it wasn’t in the top moments."),
    dict(id="queue", block="find", name="VOD queue", plan="pro",
         short="Paste several links: the VODs are analyzed one after the other.",
         detail=("Add VODs to the queue or paste several links at once. Drag to reorder, remove, pause and resume. "
                 "Optionally export the top moments of each VOD automatically with a preset, and put the PC to sleep or shut "
                 "it down when the queue is done (asked once, with a 60-second countdown you can cancel). The queue is kept: "
                 "after a crash or a closed window it starts again at the interrupted VOD."),
         why="Prepare a night of VODs and find the moments ready in the morning."),
    # check
    dict(id="clip-counts", block="check", name="Existing Twitch and Kick clips", plan={"free": "Counter only", "pro": "On every moment"},
         short="Each moment shows how many Twitch or Kick clips already cover it.",
         detail=("Unclipped reads the clips created on Twitch or Kick for the VOD and places them on the moments. The counts "
                 "are minimums, because the platforms don’t always return every clip, and only Twitch and Kick clips are "
                 "counted: reposts on TikTok, Shorts or Reels aren’t seen. The free version shows how many moments have no "
                 "clips, without saying which."),
         why="Skip the moments that everyone already posted, and spend your time on the ones with no clips yet."),
    dict(id="clip-views", block="check", name="Views of existing clips", plan="pro",
         short="Hover a clip count to see the total views; click it to open the most viewed clip.",
         detail="The views of the clips on each moment tell you how much that moment was already watched. Kick clip counts are kept for 24 hours; when Kick doesn’t answer, the results say so instead of showing a count.",
         why="Tell a moment with 2 clips and a few views from one with 2 clips and tens of thousands of views."),
    dict(id="unclipped-filter", block="check", name="Only unclipped filter and hook ideas", plan="pro",
         short="Hide the moments that already have clips; read the title of the most viewed clip as a hook idea.",
         detail="The filter keeps the moments’ numbers, so #12 stays #12. When a moment has clips, the title of the most viewed one is shown as a hook idea. No clips, no hook idea: nothing is made up.",
         why="Go straight to the moments with no clips yet."),
    dict(id="history", block="check", name="Export history", plan="free",
         short="Moments you already exported show an “Exported” badge.",
         detail="You are warned before exporting a moment again, and Settings › Export history lists every export, filtered by channel and date, with a link to the folder.",
         why="Never post the same moment twice by mistake."),
    # edit
    dict(id="captions", block="edit", name="Auto captions", plan="free", image="captions",
         short="Speech recognized on your PC, burnt into the MP4 in 7 styles.",
         detail=("The spoken word can be highlighted in colour. Timeline exports to Premiere Pro and DaVinci Resolve get an "
                 ".srt file you can edit. The speech model (~480 MB) is downloaded once, the first time you use captions; "
                 "after that, nothing leaves your PC."),
         why="Most short videos are watched without sound: captions keep viewers following."),
    dict(id="zoom", block="edit", name="Speaker zoom and face tracking", plan="free", image="zoom",
         short="5 modes: follow face, punch-in on voice, zoom on key words, slow push-in, facecam on top.",
         detail="Faces are found on your PC by a small model bundled with the app, so nothing is sent online. It works with split screens and captions, and each mode is previewed on the moment’s picture.",
         why="Vertical clips need the streamer’s face in frame; this does it without manual keyframes."),
    dict(id="split", block="edit", name="Split screen with a background video", plan={"free": "720p", "pro": "1080p"},
         short="Put the clip over a background video: your own file or one of the built-in loops.",
         detail="The clip always keeps its half of the frame, above, below or around the background.",
         why="A common format for short-form platforms, without building it in an editor."),
    dict(id="chat-on-clip", block="edit", name="Chat on the clip", plan="pro",
         short="The real chat messages scroll on the clip at their own times.",
         detail=("Names in colour, rounded bubbles, clear of the TikTok buttons in 9:16. On Twitch VODs, Twitch, 7TV, BTTV "
                 "and FFZ emotes are drawn as images. Links and bots are left out, long messages shortened, and usernames "
                 "can be blurred."),
         why="Viewers see the chat react with the streamer, like on the live."),
    dict(id="smart-trim", block="edit", name="Smart trim", plan="pro",
         short="Starts the clip at the start of a sentence just before the action and ends it at the end of a sentence.",
         detail="The start is placed 3 to 12 seconds before the peak. Dotted lines on the trim bar show where it will cut.",
         why="Clips that start and end cleanly, without cutting a word in half."),
    dict(id="silences", block="edit", name="Remove silences", plan="pro",
         short="Jump cuts in the silent parts, never during a chat burst or the peak.",
         detail="Three strengths: Light (over 1.2 s), Normal (over 0.8 s) and Strong (over 0.5 s). Captions and chat follow the new timing, and the app tells you how many seconds were removed.",
         why="Tighter clips that keep the pace of short-form video."),
    dict(id="handle", block="edit", name="Your @handle on the clips", plan="pro",
         short="Your handle drawn top left, top centre or bottom centre.",
         detail="White text, never under the TikTok, Shorts or Reels buttons and never over the captions.",
         why="Reposts of your clip still carry your name."),
    dict(id="covers", block="edit", name="Cover images", plan="pro",
         short="3 JPG covers next to each MP4, with an optional title.",
         detail="Sharp frames: one with a face if there is one, one at the peak. The optional title is drawn in big outlined text.",
         why="A thumbnail ready for the platforms that let you choose one."),
    # export
    dict(id="timelines", block="export", name="Premiere Pro and DaVinci Resolve timelines", plan="pro",
         short="An .xml for Premiere Pro, an .xml or .edl for DaVinci Resolve, with one marker per moment.",
         detail="Only the segments you keep are downloaded, with the start and end you set. Captions come as an .srt file.",
         why="Edit the moments in your own editor, already placed and named."),
    dict(id="mp4", block="export", name="MP4 clips", plan={"free": "3 per VOD, 720p", "pro": "Unlimited, 1080p"},
         short="One MP4 per moment, for CapCut or any editor.",
         detail="Files are named by channel, date, time and preset, so you always know which moment is which.",
         why="Post straight away, or finish the clip in any editor."),
    dict(id="presets", block="export", name="TikTok, Shorts and Reels presets", plan={"free": "720×1280", "pro": "1080×1920"},
         short="9:16 H.264 + AAC, 30 or 60 fps like the stream.",
         detail="Shorts take 60 seconds at most and Reels 90 seconds: longer moments can be cut around their peak. A Custom preset keeps your own settings.",
         why="The right format for each platform, without remembering the numbers."),
    dict(id="tiktok61", block="export", name="TikTok 61-second mode", plan="pro",
         short="Every moment becomes 61 seconds or longer.",
         detail="The start moves closer to the peak so the hook comes fast. Shorter moments can be lengthened to 61 seconds, and you are warned if you trim one below.",
         why="TikTok only pays creators through its rewards program for videos over one minute."),
    dict(id="loudness", block="export", name="Audio normalized to −14 LUFS", plan="free",
         short="Every MP4 clip is brought to −14 LUFS, on by default.",
         detail="Measured, then normalized in two passes (true peak −1.5 dB), so quiet and loud clips play at the same level. Timelines are not changed.",
         why="No clip that is too quiet or too loud next to the others on TikTok, Shorts and Reels."),
    # live
    dict(id="live", block="live", name="Live mode, 2 channels", plan="pro", image="live",
         short="Follow up to 2 Twitch or Kick channels at once.",
         detail=("The same voice and chat signals are measured while the stream runs. Each spike is saved as an MP4 on your "
                 "PC about 15 seconds after the peak, the clips made by viewers are counted every minute, and a Windows "
                 "notification tells you when a moment is saved. Ads are never recorded into your moments."),
         why="Post a moment while the stream is still live, before the VOD is out."),
    dict(id="discord", block="live", name="Discord notifications", plan="pro", image="discord",
         short="A message on your own Discord when a moment is saved or an analysis is done.",
         detail=("Paste your Discord webhook in Settings › Discord notifications, and send a test message. Each message "
                 "gives the channel, the time, the score, the signals, the existing clips and a link that opens the VOD at "
                 "the moment. At most one message every 2 seconds. The webhook is kept in the Windows vault, never in a file."),
         why="Know about a moment from your phone while your PC does the work."),
]


def plan_label(plan, side=None) -> str:
    if plan == "free":
        return "Free"
    if plan == "pro":
        return "Pro"
    return "Free · better in Pro"


COMPARE_ROWS = [  # pricing table: (label, free, pro) — True = check, False = no, str = text
    ("VOD analyses", "1 per week (your first one fully unlocked)", "Unlimited"),
    ("First analysis fully unlocked (everything Pro for that VOD, not counted)", True, True),
    ("Moments per analysis", "10 of 20 unlocked", "Up to 50 (30 by default)"),
    ("Voice and chat detection", True, True),
    ("Chat search", True, True),
    ("Export history", True, True),
    ("Auto captions", True, True),
    ("Speaker zoom and face tracking", True, True),
    ("Audio normalized to −14 LUFS", True, True),
    ("MP4 clips", "3 per VOD, 720p", "Unlimited, 1080p"),
    ("TikTok, Shorts and Reels presets", "720×1280", "1080×1920"),
    ("Split screen", "720p", "1080p"),
    ("Twitch and Kick clips on each moment", "Counter only", True),
    ("Views of existing clips", False, True),
    ("Only unclipped filter and hook ideas", False, True),
    ("Premiere Pro and DaVinci Resolve timelines", False, True),
    ("Chat on the clip", False, True),
    ("Smart trim", False, True),
    ("Remove silences", False, True),
    ("Your @handle on the clips", False, True),
    ("Cover images", False, True),
    ("TikTok 61-second mode", False, True),
    ("VOD queue", False, True),
    ("Live mode, 2 Twitch or Kick channels", False, True),
    ("Discord notifications", False, True),
    ("PCs", "Unlimited", "2"),
]

HOME_FAQ = [
    ("Is it safe? Why does Windows show a SmartScreen warning?",
     "The installer isn’t code-signed yet, so Windows SmartScreen doesn’t know it. Click More info, then Run anyway. Each release on GitHub comes with a SHA-256 checksum so you can check the file you downloaded."),
    ("Is there a Mac version?", "Not yet. Unclipped runs on Windows 10 and 11, 64-bit."),
    ("Does it work with Kick?", "Yes. Unclipped analyzes Kick VODs, shows the Kick clips of each moment in Pro, and live mode follows Kick channels too."),
    ("What’s free?", "1 analysis per week (your first one fully unlocked), 10 of 20 moments, 3 MP4 clips per VOD in 720p, chat search, auto captions, speaker zoom, presets in 720×1280 and audio normalization. Pro unlocks everything else."),
    ("Does it need a GPU?", "No GPU needed. Subtitles download a ~480 MB speech model once, the first time you use them."),
    ("Is my data uploaded?", "No. The analysis runs on your PC and your moments and exports stay there. The app only connects to Twitch, Kick, YouTube, GitHub, Freemius for the license, and Discord if you set up notifications."),
    ("How do refunds work?", "You can ask for a full refund within 14 days of purchase. Email us and the refund goes through Freemius, our merchant of record."),
    ("Is VAT included?", "Pro is 39 € once. VAT is added at checkout where applicable, depending on your country."),
    ("How many PCs can I use?", "One Pro license works on 2 PCs at the same time. To move it, deactivate it on one PC in Settings."),
    ("How do Discord notifications work?", "You create a webhook in your own Discord server and paste it in Unclipped. The messages go from your PC to your Discord; nothing goes through us."),
]

PRICING_FAQ = [
    ("Is it a subscription?", "No. Pro is a one-time payment of 39 €, a lifetime license with all v1.x updates."),
    ("Is VAT included in the price?", "VAT is added at checkout where applicable, depending on your country. Freemius, our merchant of record, calculates and collects it."),
    ("How do I get my license?", "After payment, Freemius gives you a license key. Paste it in Unclipped under Get Pro › I have a license key."),
    ("Can I use Pro on two PCs?", "Yes. One license works on 2 PCs at the same time."),
    ("How do I move my license to another PC?", "Open Settings on the PC you no longer use and click Deactivate this PC. Then activate the key on the new PC."),
    ("How do refunds work?", "You can ask for a full refund within 14 days of purchase, by email. The refund goes through Freemius to your original payment method, and the license key is deactivated."),
    ("Where can I get help?", 'On our <a href="https://discord.gg/zjaJYnrc5" rel="noopener" target="_blank">Discord</a> (#support forum, quick answers) or by email at <a href="mailto:unclippedsupport@gmail.com">unclippedsupport@gmail.com</a>.'),
    ("Can I buy on my phone?", "Yes. Buy on your phone, then install Unclipped on your Windows PC later and paste your key."),
]

DISCORD_STEPS = [
    "Open Discord and go to the server where you want the messages. You need the Manage Webhooks permission, which you have on your own server.",
    "Right-click the text channel, or hover it and click the gear icon, then choose Edit Channel.",
    "Open Integrations, then Webhooks, and click New Webhook. You can give it a name, such as Unclipped.",
    "Click Copy Webhook URL. It starts with https://discord.com/api/webhooks/.",
    "In Unclipped, open Settings › Discord notifications…, paste the URL and click Send test message. The test arrives in your channel.",
    "Tick when to send a message: when the live mode saves a moment, and/or when a VOD analysis (or the queue) is done. Click Save.",
]

CLIPS_KITTY = dict(
    name="Clips Kitty", url="https://colingpt9-clips-studio.static.hf.space/index.html",
    pricing="https://colingpt9-clips-studio.static.hf.space/kick.html",
    what="Free, open-source Windows app that clips long videos into short ones automatically",
    runs="On your Windows 10/11 PC (graphics card optional; RTX 2060 or newer recommended)",
    sources="Twitch VODs, Kick VODs, YouTube videos, files from your PC",
    twitch="Not mentioned on their pages",
    editor="Yes: automatic clipping, 9:16 crop that follows whoever is speaking, captions, editor with trim and watermark",
    posting="Optional, through a third-party service (WoopSocial or Upload-Post)",
    price="Free and open source (AGPL-3.0), no paid tier",
    better=[
        "It is free and open source (AGPL-3.0), with no paid tier.",
        "It picks clips automatically: signal analysis plus a language model that reads the transcript.",
        "Its 9:16 crop follows whoever is speaking, detected from mouth movement, and it burns in word-synced captions.",
        "It can write a title, description and hashtags, and post through a third-party service if you turn it on.",
        "It has many extras listed on its page, such as translation and dubbing, game-stream layouts and sports highlight detection.",
    ],
    best_for="Clippers who want clips picked and edited automatically for free, and have a PC with a recent graphics card or don’t mind slower processing on the CPU.",
)
CLIPS_KITTY_DIFF = [
    "It shows, for each moment, how many Twitch or Kick clips already cover it, with their views, so you can avoid duplicates. Clips Kitty’s pages don’t mention this.",
    "It exports timelines for Premiere Pro (.xml) and DaVinci Resolve (.xml or .edl). Clips Kitty’s pages mention export to folders, not these editors.",
    "It has a live mode that follows up to 2 Twitch or Kick channels while they stream. Clips Kitty’s Kick page says live streams are not supported, by design.",
    "It needs no graphics card: captions and face detection run on the processor.",
    "You choose the moments: Unclipped measures and explains, you judge.",
]
