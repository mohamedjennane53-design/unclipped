"""English content: the pillar guide and the five topic pages. Facts about Unclipped must stay true to the app.
Blocks: str = paragraph (HTML allowed), ("ol", [...]), ("ul", [...]), ("img", key, caption), ("h3", text),
("table", [headers], [[cells]]). FAQ answers are plain text: they are copied as-is into the FAQPage JSON-LD."""

CR_SOURCE = ('<a href="https://contentrewards.com/articles/clipping-data">Content Rewards clipping data</a>')

GUIDE = dict(
    path="/guide/", short="Clipping guide", toc=True, image="results",
    title="The complete guide to clipping streams in 2026 | Unclipped",
    desc="How to clip streams in 2026: pick a streamer, find moments, avoid duplicates, edit in 9:16, add captions, post and get paid on campaigns.",
    h1="The complete guide to clipping streams in 2026",
    intro=("Clipping a stream comes down to a few steps: pick a streamer you are allowed to clip, find the moments worth "
           "cutting, check that they aren’t already clipped everywhere, edit them for vertical platforms, post them, and "
           "get paid if you work on a campaign. This guide walks through each step, with links to the detailed pages. "
           "It also says where Unclipped, a Windows app, fits in: it finds voice and chat spikes in a VOD and shows how "
           "many Twitch clips already cover each moment."),
    alternates={"en": "/guide/", "fr": "/fr/guide-clipping/"},
    sections=[
        ("Find a streamer to clip", [
            "Start with permission. Clip your own streams, streams of creators who allow clipping, or streams that are part of a clipping campaign. Campaigns list the creators you may clip, the platforms you may post on and the rules for each video. If a streamer hasn’t allowed it, don’t repost their content.",
            "Pick streamers whose content you understand. You will watch hours of their VODs, so knowing their running jokes, their friends and their games helps you see why a moment matters. Clips of a stream you follow are usually easier to title and to cut than clips of a stream you just discovered.",
            "Think about the length of the streams too. Long streams give you more material, but they also take longer to go through. That is where a tool helps: it reads the whole VOD for you, including the hours you would skip.",
            ("ul", [
                "Your own streams: no permission needed, and you know the context.",
                "Streamers who allow clipping: check their rules, often in their channel description or Discord.",
                'Paid campaigns: the brief tells you who to clip and how. See <a href="/make-money-clipping/">how to make money clipping on Whop, Content Rewards and Kick streams</a>.',
            ]),
        ]),
        ("Find the moments", [
            "A good clip usually starts with a reaction: the streamer shouts, laughs or goes silent, and the chat explodes. Those reactions leave traces you can measure. The streamer’s voice gets louder or changes. The chat writes in caps, spams the same message, and many different people type at once.",
            "By hand, you scrub the VOD, read the chat replay and note timecodes. It works, but on a stream of several hours it takes a long time, and the last hours are often skipped.",
            "With Unclipped, you paste the VOD link and it measures those signals across the whole stream. Each signal is compared to the normal level of that stream, so a calm stream and a loud one are judged on their own terms. You get a list of moments, each with the reason it came up and tags such as Voice spike, Chat in caps, Same message spammed, Many chatters or Long reaction.",
            ("img", "moments", "The list of moments in Unclipped, with the reason, the signals and the number of Twitch clips for each one."),
            'Read the detailed method in <a href="/twitch-vod-highlight-finder/">how to find the best moments in a Twitch VOD</a>. For other platforms, see <a href="/kick-clipping-tool/">clipping Kick VODs</a> and <a href="/youtube-vod-clipping/">clipping YouTube VODs</a>.',
        ]),
        ("Avoid duplicate clips", [
            "The biggest moments of a stream get clipped by many people. When dozens of clippers post the same moment, the copies compete for the same viewers, and platforms bury most of them. A slightly smaller moment with no Twitch clips yet can be worth more of your time than the tenth copy of the biggest one.",
            "Before you cut, check what already exists. Unclipped reads the clips created on Twitch or Kick for the VOD and shows, for each moment, how many already exist and how many views they have. The counts are minimums, because the platforms don’t always return every clip, and only Twitch and Kick clips are counted: reposts on TikTok, YouTube Shorts or Reels aren’t seen.",
            'Read more in <a href="/duplicate-clips/">why your clips get no views: duplicate clips</a>.',
        ]),
        ("Edit in 9:16", [
            "Short-form platforms show vertical video. A stream is horizontal, so you have to choose what stays in the frame. The simplest option is a centered crop. For gameplay with a facecam, many clippers stack the facecam above the game, or follow the streamer’s face.",
            "Unclipped exports each moment as a vertical MP4 with TikTok, Shorts or Reels presets. Its speaker zoom can follow the face, punch in when the voice gets loud, or put the facecam on top, and it can add a background video in split screen.",
            ("ul", [
                "Keep the important action inside the vertical frame for the whole clip.",
                "Check the start: the first second decides if people keep watching.",
                "Cut dead air before and after the reaction.",
            ]),
            'Details and editor tips: <a href="/vertical-clips-9-16/">vertical clips in 9:16 for TikTok, Shorts and Reels</a>.',
        ]),
        ("Add captions", [
            "Many people watch short videos with the sound off, and streamers often talk fast. Captions make a clip easier to follow. Most editors can generate them automatically; read them again, because stream speech, names and slang are often transcribed wrong.",
            "Keep captions short, large and inside the safe area of the platform, away from the buttons and the description that cover the bottom and the right side of the screen.",
            "Unclipped can add captions itself: speech is recognized on your PC, with 7 caption styles burnt into the MP4, and timeline exports get an .srt file you can edit. You can also add them in CapCut, Premiere Pro or DaVinci Resolve.",
        ]),
        ("Choose the right length", [
            "There is no single ideal length. A clip should be as long as the moment needs: the setup, the reaction, and a short ending. Cutting too early loses the context; cutting too late loses viewers.",
            "Two practical limits matter. First, campaigns often set a minimum or maximum length in their brief, so read it before you edit. Second, TikTok only pays creators through its rewards program for videos over one minute. Unclipped has a TikTok mode that makes every moment 61 seconds or longer, starting closer to the peak so the hook comes fast.",
            "You can also trim each moment in Unclipped before exporting: drag the start and end, or move them by one second. The exports use the start and end you set.",
        ]),
        ("Post on TikTok, Shorts and Reels", [
            "Post the same clip on several platforms if your campaign or the streamer allows it. Each platform has its own audience, and a clip that does nothing on one can work on another.",
            ("ul", [
                "Write a title or hook that says what happens without spoiling it.",
                "Credit the streamer, and follow the campaign’s rules for tags, links and disclosures.",
                "Check each platform’s current rules on length, reposted content and branded content before you post.",
            ]),
            "Keep track of what you posted and when, especially on campaigns where you submit links to get paid.",
        ]),
        ("Get paid", [
            "Clippers get paid in two main ways: directly by a streamer or a brand, or through campaigns on marketplaces such as Content Rewards, where brands and creators pay for the views of the videos you post. Content Rewards says it is independent of Whop and that Whop processes the payouts.",
            f"Rates vary a lot between campaigns. As an estimate, {CR_SOURCE} reported a median listed rate of $1.0875 per 1,000 views across 707 live campaigns (November 10, 2026), and a median of $1.00 in a later update (November 23, 2026). These are rates listed by campaigns, not what clippers actually earned.",
            'Kick streams can be clipped like any other stream when the creator allows it. We found no official Kick program that pays clippers (checked December 2026). Read <a href="/make-money-clipping/">how to make money clipping</a> and the <a href="/whop-clipping-tool/">guide for Whop and Content Rewards clippers</a>.',
        ]),
        ("Common mistakes", [
            ("ul", [
                "Clipping without permission. Your account and your earnings depend on it.",
                "Posting the moment everyone already posted. Check the Twitch clips first.",
                "Only watching the first hours of a stream. The end of a long stream is often clipped less.",
                "Long intros. Start as close to the reaction as the context allows.",
                "Unreadable captions or captions hidden behind the platform’s buttons.",
                "Ignoring the campaign brief: length, tags, links and the platforms allowed.",
                "Promising yourself a number of views. No tool can guarantee them.",
            ]),
        ]),
        ("Tools that help", [
            "You can clip with a video player and an editor. Tools save time on long VODs. Unclipped finds the moments and shows what’s already clipped on Twitch, then exports to your editor. Other tools focus on automatic editing and posting in the cloud.",
            'Compare them honestly in <a href="/best-clipping-tools/">the best clipping tools for stream clippers</a>, or read <a href="/vs/streamladder/">Unclipped vs StreamLadder</a>, <a href="/vs/eklipse/">Unclipped vs Eklipse</a> and <a href="/vs/opusclip/">Unclipped vs OpusClip</a>. To move moments into a timeline, see <a href="/twitch-clips-to-premiere-davinci/">exporting moments to Premiere Pro and DaVinci Resolve</a>. New to all this? Start with <a href="/clipping-for-beginners/">how to start clipping streams</a>.',
        ]),
    ],
    faq=[
        ("Do I need a tool to clip streams?", "No, you can do it by hand. A tool saves time on long VODs and shows what’s already clipped."),
        ("Which formats should I export?", "A timeline for your editor, or MP4 files. Use vertical 9:16 for TikTok, Reels and Shorts."),
        ("Is Unclipped free?", "There is a free version: 1 analysis per week, 10 of 20 moments, 3 MP4 clips in 720p. Pro is 39 € once."),
        ("How much do clipping campaigns pay?", "It varies by campaign. Content Rewards reported a median listed rate of about $1 per 1,000 views in November 2026. That is a listed rate, not what clippers earned."),
        ("Does Unclipped add captions?", "Yes. Auto captions are made on your PC and burnt into the MP4, in 7 styles. Timeline exports get an .srt file."),
    ],
    neighbours=["/clipping-for-beginners/", "/make-money-clipping/"],
)

TOPICS = []

TOPICS.append(dict(
    path="/twitch-vod-highlight-finder/", short="Finding moments in a Twitch VOD", image="moments",
    title="Find the best moments in a Twitch VOD | Unclipped",
    desc="How to find the moments worth clipping in a long Twitch VOD: voice and chat spikes, and which ones already have Twitch clips. Step by step.",
    h1="How to find the best moments in a Twitch VOD",
    intro=("Look for the places where the streamer’s voice and the chat both spike, compared to the rest of that stream. "
           "Unclipped does this on your Windows PC: paste the VOD link and it lists up to 50 moments (30 by default), "
           "each with the reason it came up. It also shows how many Twitch clips already cover each moment, so you can "
           "see which ones have no Twitch clips yet. It doesn’t decide what’s best: it shows what spiked, and you judge."),
    sections=[
        ("What makes a moment worth clipping", [
            "A clip works when something happens and people react. On a stream, both leave traces. The streamer shouts, laughs, or suddenly goes quiet. The chat changes too: more messages in caps, the same message repeated, and many different viewers typing at the same time.",
            "Those signals don’t tell you whether a moment is funny. They tell you where to look. A spike can be a great reaction, a technical problem or a donation alert. You still decide, but you decide on a short list instead of a five-hour VOD.",
            ("ul", [
                "<strong>Voice spike</strong>: the streamer’s voice gets much louder than usual for that stream.",
                "<strong>Chat in caps</strong>: a burst of messages written in capitals or with repeated letters.",
                "<strong>Same message spammed</strong>: viewers copy the same message, a sign that everyone reacts to the same thing.",
                "<strong>Many chatters</strong>: a lot of different people type at once, not just one person spamming.",
                "<strong>Long reaction</strong>: the reaction lasts, which often makes a clip easier to cut.",
            ]),
        ]),
        ("Why loud doesn’t always mean good", [
            "In games, the loudest seconds are often explosions, gunfire or music. A tool that only measures volume picks up every firefight. Unclipped separates the streamer’s voice from game noise, so a loud scene on its own doesn’t count as a reaction.",
            "Each signal is also compared to the normal level of the stream you are looking at, not to other streamers. A calm streamer’s small laugh can be a spike; a loud streamer’s normal shouting isn’t.",
        ]),
        ("Doing it by hand", [
            ("ol", [
                "Open the VOD and the chat replay side by side.",
                "Scrub the timeline and watch for bursts in the chat.",
                "Note the timecode of each burst, then watch a minute around it.",
                "Search the channel’s clips to see if the moment was already clipped.",
                "Repeat until the end of the stream, including the last hours.",
            ]),
            "This works, and it teaches you a lot about a streamer. It is also slow, and the end of long streams is easy to skip when you are tired.",
        ]),
        ("Doing it with Unclipped, step by step", [
            ("ol", [
                "Install Unclipped on Windows 10 or 11 and open it.",
                "Paste the link of a Twitch VOD. Kick and YouTube VOD links work too, and so does a video file from your PC.",
                "Click Find moments. Unclipped reads the audio and the chat replay of the whole VOD.",
                "Connect your Twitch account if you want the clip counts. Unclipped uses it to read the clips that exist on Twitch for that VOD.",
                "Go through the list. Each moment has a number, a thumbnail, its timecode, the reason it came up, its signals and its Twitch clip count.",
                "Click a moment to preview it from the stream, trim its start and end, and keep it or skip it. The keyboard works too.",
                "Export the moments you kept to Premiere Pro, DaVinci Resolve or as MP4 files.",
            ]),
            ("img", "results", "The results screen: video preview (blurred here), trim bar, hype curve of the whole stream and list of moments."),
        ]),
        ("Check what’s already clipped", [
            "A big moment is often clipped many times on Twitch, then reposted everywhere. Before you spend time on it, look at its Twitch clip count. “No Twitch clips yet” means Twitch returned no clips for that moment when you analyzed the VOD.",
            "The counts are minimums: Twitch doesn’t always return every clip. And only Twitch and Kick clips are counted, so reposts on TikTok or Shorts aren’t seen. Hover a count to see the views of those clips. Use the count as a signal, not as proof.",
            'This is the core idea behind Unclipped. Read <a href="/duplicate-clips/">why duplicate clips get fewer views</a> to see why it matters.',
        ]),
        ("Use the hype curve", [
            "The results screen shows a curve of voice and chat activity across the whole stream. Moments are marked on it. It shows at a glance whether a stream had one big peak or many smaller ones, and where they are. Click the curve to jump to the closest moment.",
            "The curve also shows the end of the stream. Long streams often have strong moments late, when fewer people are watching and fewer clips are made.",
        ]),
        ("How many moments you get", [
            "Pro lists up to 50 moments per analysis: you can choose 10, 20, 30 or 50, and 30 is the default. The free version lists 20 moments and unlocks 10 of them; your very first analysis is fully unlocked.",
            'See the <a href="/#pricing">free and Pro versions</a>, or start from the <a href="/guide/">complete guide to clipping streams</a>.',
        ]),
    ],
    faq=[
        ("Does Unclipped pick the best moment for me?", "No. It shows where the voice and the chat spiked, with the reason. You decide which moments are worth a clip."),
        ("How many moments do I get?", "Up to 50 moments per analysis in Pro, 30 by default. The free version unlocks 10 of 20 moments."),
        ("Does it count clips on TikTok or YouTube Shorts?", "No. Unclipped only counts Twitch and Kick clips, and the counts are minimums."),
        ("Do I need a Twitch account?", "To see the Twitch clip counts, you connect your own Twitch account in the app. Unclipped uses it to read the clips that exist for the VOD."),
        ("Does it work on long streams?", "Yes. It reads the whole VOD, including the last hours."),
    ],
    neighbours=["/duplicate-clips/", "/kick-clipping-tool/"],
))

TOPICS.append(dict(
    path="/kick-clipping-tool/", short="Clipping Kick VODs", image="paste",
    title="Kick clipping tool: clip Kick VODs on Windows | Unclipped",
    desc="Clip Kick VODs on Windows: Unclipped finds the voice and chat spikes in a Kick VOD and exports them to Premiere Pro, DaVinci Resolve or MP4.",
    h1="Kick clipping tool: clip Kick VODs on Windows",
    intro=("Paste a Kick VOD link into Unclipped, a Windows 10/11 app. It finds the spikes in the streamer’s voice and in "
           "the chat across the whole VOD, and lists the moments with the reason each one came up. You preview them, "
           "trim them and export them to Premiere Pro, DaVinci Resolve or as MP4 files, also in vertical 9:16. "
           "In Pro, it also shows how many Kick clips already cover each moment, with their views."),
    sections=[
        ("Why clip Kick streams", [
            "Kick streams are long, and the chat reacts a lot, which makes them good material for clips. Like any other platform, only clip creators who allow it, or creators that are part of a campaign you joined.",
            "Many streamers stream on several platforms. If a creator also streams on Twitch, you can analyze the Twitch VOD to get the Twitch clip counts, and use the Kick VOD for creators who only stream there.",
        ]),
        ("How to clip a Kick VOD with Unclipped", [
            ("ol", [
                "Open the Kick VOD you want to clip and copy its link.",
                "Paste it in Unclipped, in the same field as Twitch and YouTube links, and click Find moments.",
                "Unclipped reads the audio and the chat replay of the whole VOD.",
                "Go through the list of moments: timecode, reason, signal tags such as Voice spike or Chat in caps.",
                "Preview a moment, trim its start and end, and keep it or skip it.",
                "Export the moments you kept to Premiere Pro (.xml), DaVinci Resolve (.xml or .edl) or as MP4 files, also in 9:16.",
            ]),
            ("img", "paste", "The Unclipped home screen, where you paste a VOD link."),
        ]),
        ("What Unclipped measures on Kick", [
            "The same signals as on Twitch. The streamer’s voice is separated from game noise, so explosions and music don’t count as reactions. The chat is read for messages in caps, the same message spammed, and the number of different people typing at once. It works in any language, because it doesn’t rely on a word list.",
            "Each signal is compared to the normal level of the stream you analyze, so a calm Kick stream and a loud one are both judged on their own terms.",
        ]),
        ("Exports for Kick clips", [
            "Each moment can be exported as an MP4 for CapCut or any editor, named with its number, time and chat word. MP4 exports can be cropped to vertical 9:16. For a full edit, export a timeline: Premiere Pro (.xml) or DaVinci Resolve (.xml or .edl), with one marker per moment.",
            'The TikTok mode makes every moment 61 seconds or longer, for platforms that only pay for videos over one minute. More on vertical edits in <a href="/vertical-clips-9-16/">vertical clips in 9:16</a>, and on timelines in <a href="/twitch-clips-to-premiere-davinci/">exporting moments to Premiere Pro and DaVinci Resolve</a>.',
        ]),
        ("What it doesn’t do on Kick", [
            ("ul", [
                "It doesn’t see reposts of Kick moments on TikTok, Shorts or Reels: only Kick clips are counted.",
                "When Kick doesn’t answer, the results say “Kick clips: unavailable” instead of a count.",
                "It doesn’t post to Kick or to any platform. You post the clips yourself.",
            ]),
            'If you clip for campaigns, read <a href="/make-money-clipping/">how to make money clipping</a>. If the creator also streams on Twitch, see <a href="/duplicate-clips/">why checking Twitch clips first helps you avoid duplicates</a>.',
        ]),
        ("Free version and Pro", [
            'The free version gives you 1 analysis per week (your first one fully unlocked), 10 of 20 moments unlocked and 3 MP4 clips per VOD in 720p. Pro is 39 € once, with VAT added at checkout where applicable: unlimited analyses, up to 50 moments, all exports in 1080p, 9:16, the TikTok mode and live mode, on 2 PCs. See <a href="/#pricing">pricing</a>, or the <a href="/guide/">complete clipping guide</a>.',
        ]),
    ],
    faq=[
        ("Does Unclipped count Kick clips?", "Yes, in Pro: each moment shows how many Kick clips already cover it, with their views."),
        ("Can I export Kick moments in 9:16?", "Yes. MP4 exports can be cropped to vertical 9:16."),
        ("Does it run on Mac?", "No. Unclipped runs on Windows 10 and 11 only."),
        ("Can I follow a Kick stream live?", "Yes, with Pro: live mode follows up to 2 Twitch or Kick channels at once."),
        ("Does it read Kick chat in other languages?", "Yes. The chat signals don’t rely on a word list, so they work in any language."),
    ],
    neighbours=["/twitch-vod-highlight-finder/", "/gta-6-clipping/"],
))

TOPICS.append(dict(
    path="/duplicate-clips/", short="Duplicate clips", image="moments",
    title="Why your clips get no views: duplicate clips | Unclipped",
    desc="When many clippers post the same stream moment, the copies compete. How to see which moments already have Twitch clips before you cut one.",
    h1="Why your clips get no views: duplicate clips",
    intro=("When dozens of clippers post the same moment, the copies compete for the same viewers, and platforms bury most "
           "of them. Before you cut, check whether a moment already has Twitch clips. Unclipped shows, for each moment it "
           "finds in a VOD, how many Twitch clips already cover it, so you choose knowing what’s already out there. "
           "It can’t promise views: it tells you what exists on Twitch."),
    sections=[
        ("Why the same moment gets clipped again and again", [
            "Everyone watches the same peaks. When a streamer has a huge reaction, the chat explodes, viewers make Twitch clips, and clippers repost them on TikTok, Shorts and Reels. The same thirty seconds end up online in many versions.",
            "Moments later in a long stream are watched by fewer people, so they are often clipped less. A strong moment in the fifth hour can have no clip at all, while the moment from the first hour has dozens.",
        ]),
        ("What happens when you post a duplicate", [
            "When many copies of the same moment exist, they compete for the same viewers. People who already saw it scroll past, and platforms show only a few versions. Your copy may get very few views, even if your edit is good.",
            "That doesn’t mean popular moments are never worth clipping. A different angle, better context or a better edit can still work. But you start with a handicap, and you should know it before you spend time on the edit.",
        ]),
        ("How to check before you cut", [
            ("ol", [
                "Analyze the VOD in Unclipped and connect your Twitch account.",
                "Unclipped reads the clips created on Twitch for that VOD and matches them to each moment.",
                "Each moment shows “No Twitch clips yet” or “N Twitch clips”.",
                "Turn on “Only unclipped” to hide the moments that already have clips, while keeping their numbers.",
                "Preview the moments with no Twitch clips yet, and keep the ones that work.",
            ]),
            ("img", "moments", "Moments with their status: 7 Twitch clips, 2 Twitch clips, and No Twitch clips yet."),
        ]),
        ("What the counts mean, and their limits", [
            ("ul", [
                "The counts are minimums. Twitch doesn’t always return every clip, so the real number can be higher.",
                "Only Twitch and Kick clips are counted. Reposts on TikTok, YouTube Shorts, Reels or anywhere else aren’t seen.",
                "The counts reflect the moment of the analysis. New clips can be made later.",
            ]),
            "Use the count as a filter, not as proof that a moment was never posted. A moment with no Twitch clips is a good starting point; a moment with many is likely to be everywhere.",
        ]),
        ("Hook ideas from existing clips", [
            "When a moment already has Twitch clips, Unclipped shows the title of the most viewed one as a hook idea. It tells you how viewers described the moment. If there are no clips, there is no hook idea: nothing is made up.",
        ]),
        ("Scan the whole VOD", [
            "Unclipped reads the whole VOD, including the last hours most clippers skip. Combined with the clip counts, this is often where moments with no Twitch clips yet show up.",
            'Read <a href="/twitch-vod-highlight-finder/">how to find the best moments in a Twitch VOD</a> for the full method.',
        ]),
        ("What still matters", [
            'Your edit, your hook and the rules of the campaign or platform you post on. A moment with no Twitch clips is a starting point, not a guarantee. See <a href="/vertical-clips-9-16/">how to edit vertical clips</a>, <a href="/make-money-clipping/">how clipping campaigns pay</a> and the <a href="/guide/">complete clipping guide</a>.',
        ]),
    ],
    faq=[
        ("Does “No Twitch clips yet” mean the moment was never posted?", "No. It means Twitch returned no clips for that moment when you analyzed the VOD. Reposts on TikTok, YouTube Shorts and other platforms aren’t seen."),
        ("Will a moment with no Twitch clips get more views?", "There’s no guarantee. Views depend on the moment, your edit and the platform."),
        ("Why are the counts minimums?", "Twitch doesn’t always return every clip, so the real number can be higher."),
        ("Can I hide the moments that already have clips?", "Yes. The Only unclipped filter hides them and keeps the numbers of the other moments."),
        ("Does it work on Kick or YouTube VODs?", "Yes. On Kick VODs, Pro shows the Kick clips of each moment. YouTube clips aren’t counted."),
    ],
    neighbours=["/twitch-vod-highlight-finder/", "/whop-clipping-tool/"],
))

TOPICS.append(dict(
    path="/whop-clipping-tool/", short="Whop and Content Rewards clipping", image="export",
    title="A tool for Whop and Content Rewards clippers | Unclipped",
    desc="Unclipped helps clippers on paid campaigns find stream moments and see which already have Twitch clips. Not affiliated with Whop or Content Rewards.",
    h1="A tool for Whop and Content Rewards clippers",
    intro=("If you clip streams for campaigns on Whop or Content Rewards, Unclipped helps with the first step: finding "
           "moments in a long VOD and seeing which ones already have Twitch clips. It runs on your Windows PC and exports "
           "to Premiere Pro, DaVinci Resolve or MP4, also in 9:16 and in 61-second clips. Unclipped isn’t affiliated "
           "with Whop or Content Rewards."),
    sections=[
        ("How clipping campaigns work", [
            "Brands, agencies and creators publish campaigns. Each campaign says what to clip, where to post, the rules for each video and how you get paid. Many campaigns pay per 1,000 views on the videos you post; others pay per post, through a retainer or from a shared pool.",
            "Content Rewards describes itself as a clipping and UGC campaign marketplace run by Content Rewards Inc., independent of Whop, with payouts processed by Whop. It also says “Whop Content Rewards” is an older name.",
            f"Rates vary by campaign. As an estimate, {CR_SOURCE} reported a median listed rate of $1.0875 per 1,000 views across 707 live campaigns on November 10, 2026, and a median of $1.00 in a later update. These are listed rates, not what clippers earned.",
        ]),
        ("Follow the campaign’s rules", [
            ("ul", [
                "Clip only the streams the campaign allows.",
                "Respect the length, format, tags and links required by the brief.",
                "Post on the platforms the campaign accepts, and follow their rules.",
                "Submit your links the way the campaign asks, on time.",
            ]),
            "Payouts and view counts depend on the campaign and the platform. Unclipped doesn’t promise any earnings.",
        ]),
        ("Where Unclipped fits in your workflow", [
            ("ol", [
                "Pick a campaign and the creator you are allowed to clip.",
                "Paste the creator’s VOD link in Unclipped (Twitch, Kick or YouTube).",
                "Look at the moments and their Twitch clip counts. Turn on Only unclipped to focus on moments with no Twitch clips yet.",
                "Preview, trim and keep the moments that fit the brief.",
                "Export: one MP4 per moment, vertical 9:16, or a timeline for Premiere Pro or DaVinci Resolve.",
                "Edit, add captions, post, and submit your links to the campaign.",
            ]),
            ("img", "export", "The export panel: MP4 clips for CapCut or any editor, with a Vertical 9:16 option."),
        ]),
        ("Why duplicates matter more on campaigns", [
            'On a popular campaign, many clippers work on the same creator at the same time. The obvious moments get posted many times. Picking moments with no Twitch clips yet, and reading the whole VOD including the last hours, helps you post something different. Read <a href="/duplicate-clips/">why duplicate clips get fewer views</a>.',
        ]),
        ("61-second clips", [
            "Some platforms only pay creators for videos over one minute. TikTok’s rewards program is one of them. Unclipped’s TikTok mode makes every moment 61 seconds or longer, with the start moved closer to the peak so the hook comes fast. If you trim a moment below 61 seconds in this mode, Unclipped warns you.",
        ]),
        ("Free version and Pro", [
            'The free version is enough to try it: 1 analysis per week, the first one fully unlocked, 10 of 20 moments and 3 MP4 clips per VOD in 720p. Pro is 39 € once: unlimited analyses, up to 50 moments, all exports in 1080p, 9:16, the TikTok mode and live mode for 2 Twitch channels. See <a href="/#pricing">pricing</a>, <a href="/make-money-clipping/">how to make money clipping</a> and the <a href="/guide/">complete clipping guide</a>.',
        ]),
    ],
    faq=[
        ("Is Unclipped affiliated with Whop or Content Rewards?", "No. Unclipped is an independent app."),
        ("Does Unclipped guarantee views or payouts?", "No. It shows measurements. Views and payouts depend on the campaign, your edit and the platform."),
        ("Can I make clips of 61 seconds or more?", "Yes. The TikTok mode makes every moment 61 seconds or longer."),
        ("How much do campaigns pay per 1,000 views?", "It depends on the campaign. Content Rewards reported a median listed rate of about $1 per 1,000 views in November 2026."),
        ("Does Unclipped post or submit my clips?", "No. You post your clips and submit your links to the campaign yourself."),
    ],
    neighbours=["/duplicate-clips/", "/make-money-clipping/"],
))

TOPICS.append(dict(
    path="/gta-6-clipping/", short="Clipping GTA 6 streams", image="results",
    title="Find unclipped GTA 6 stream moments | Unclipped",
    desc="GTA 6 streams are loud. Unclipped separates the streamer’s voice from game noise, finds chat spikes and shows which moments have no Twitch clips yet.",
    h1="Find unclipped GTA 6 stream moments",
    intro=("GTA 6 streams are long and loud, so gunfire and explosions can hide the real reactions. Unclipped separates the "
           "streamer’s voice from game noise, measures the chat reactions, and lists the moments that spiked. For each "
           "one, it shows how many Twitch clips already cover it, so you can find moments with no Twitch clips yet. "
           "Unclipped isn’t affiliated with Rockstar Games."),
    sections=[
        ("Why GTA streams are hard to clip", [
            "Open-world games are noisy. Car chases, gunfights and music are often louder than the streamer. If you look for the loudest seconds, you find explosions, not reactions.",
            "Streams are also long. Role-play sessions and story playthroughs can last many hours, and the funniest moments are spread across the whole stream, not only at the start.",
            "And popular streamers are clipped by many people at once. The big moments are posted everywhere within hours.",
        ]),
        ("Voice, not game noise", [
            "Unclipped measures the streamer’s voice separately from the rest of the audio. A firefight on its own doesn’t count as a reaction; the streamer shouting during it does. This matters most in loud games, where volume alone is misleading.",
            "The chat is measured too: messages in caps, the same message spammed, and how many different people type at once. Both are compared to the normal level of that stream.",
        ]),
        ("How to clip a GTA 6 VOD, step by step", [
            ("ol", [
                "Copy the link of the Twitch, Kick or YouTube VOD.",
                "Paste it in Unclipped and click Find moments. The whole stream is read, including the last hours.",
                "Connect your Twitch account to see how many Twitch clips cover each moment.",
                "Turn on Only unclipped to focus on moments with no Twitch clips yet.",
                "Preview the moments, trim them, keep the ones that work.",
                "Export to Premiere Pro, DaVinci Resolve or MP4, also in 9:16.",
            ]),
            ("img", "results", "The results screen on a long stream: preview (blurred), trim bar, hype curve and moments."),
        ]),
        ("Follow GTA streams live", [
            "With Pro, live mode follows up to 2 Twitch or Kick channels at once. It measures the same signals while the stream runs, saves each spike as an MP4 on your PC about 15 seconds after the peak, and counts the Twitch clips as viewers make them. Twitch ads are never recorded into your moments.",
            ("img", "live", "Live mode following two Twitch channels, with a saved moment and its Twitch clip count."),
        ]),
        ("Editing GTA clips", [
            'Gameplay with a facecam often works best in vertical with the facecam on top, which Unclipped’s speaker zoom can do for you. Read <a href="/vertical-clips-9-16/">vertical clips in 9:16</a> for layouts, and <a href="/twitch-clips-to-premiere-davinci/">exporting to Premiere Pro and DaVinci Resolve</a> for timelines.',
        ]),
        ("Rules and trademarks", [
            'Clip only streamers who allow it or who are part of your campaign. Unclipped isn’t affiliated with Rockstar Games or Take-Two Interactive, and this page uses no image of the game. For the full method, see the <a href="/guide/">complete clipping guide</a> and <a href="/duplicate-clips/">why duplicate clips get fewer views</a>.',
        ]),
    ],
    faq=[
        ("Does Unclipped only work on GTA 6?", "No. It works on any stream. Separating the voice from game noise helps most with loud games."),
        ("Is Unclipped affiliated with Rockstar Games?", "No."),
        ("Can I follow a GTA 6 stream live?", "Yes, with Pro: live mode follows up to 2 Twitch or Kick channels at once."),
        ("Are explosions counted as reactions?", "No. The streamer’s voice is measured separately from game noise."),
        ("Can I clip several streamers from the same role-play scene?", "Yes, if you are allowed to clip each of them. Analyze each streamer’s own VOD: the voice, the chat and the Twitch clips are those of that stream."),
        ("Does it work on streams in other languages?", "Yes. The chat signals don’t rely on a word list, so they work in any language."),
    ],
    neighbours=["/kick-clipping-tool/", "/whop-clipping-tool/"],
))
