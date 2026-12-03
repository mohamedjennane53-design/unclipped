"""One-off: bring the content in line with Unclipped 1.2.0 (Kick clip counts, captions, zoom, live on Kick)."""
from pathlib import Path

HERE = Path(__file__).parent
R = {
"content_extra.py": [
    ("Unclipped Pro has a live mode that follows up to 2 Twitch channels at once.", "Unclipped Pro has a live mode that follows up to 2 Twitch or Kick channels at once."),
    ("Remember that the counts are minimums and only cover Twitch.", "Remember that the counts are minimums and only cover Twitch and Kick clips."),
    ("Say what we don’t see. Clip counts are minimums, and only Twitch clips are counted.", "Say what we don’t see. Clip counts are minimums, and only Twitch and Kick clips are counted."),
    ('["Twitch clip count per moment", "No", "Yes (minimums)"],', '["Clip count per moment", "Kick clips (Pro)", "Twitch clips (Pro, minimums)"],'),
    ('["Hook ideas from clip titles", "No", "Yes"],', '["Hook ideas from clip titles", "Yes", "Yes"],'),
    ('["Live mode", "No", "Yes, up to 2 channels (Pro)"],', '["Live mode (Pro)", "Yes", "Yes (2 channels at once, Twitch or Kick)"],'),
    ("If the streamer also streams on Twitch, compare with the Twitch VOD to see which moments already have Twitch clips.", "If the streamer also streams on Twitch, analyze the Twitch VOD too: Twitch clips and Kick clips are counted separately on each platform’s VOD."),
    ("If the same creator streams on Twitch, analyze their Twitch VODs too: the clip counts show which of their moments are already clipped on Twitch.", "If the same creator streams on Twitch, analyze their Twitch VODs too: each VOD shows the clips made on its own platform."),
],
"content_guides.py": [
    ("Unclipped reads the clips created on Twitch for the VOD and shows, for each moment, “No Twitch clips yet” or “N Twitch clips”. The counts are minimums, because Twitch doesn’t always return every clip, and only Twitch clips are counted: reposts on TikTok, YouTube Shorts or Reels aren’t seen.",
     "Unclipped reads the clips created on Twitch or Kick for the VOD and shows, for each moment, how many already exist and how many views they have. The counts are minimums, because the platforms don’t always return every clip, and only Twitch and Kick clips are counted: reposts on TikTok, YouTube Shorts or Reels aren’t seen."),
    ("The simplest option is a centered crop. For gameplay with a facecam, many clippers stack the facecam above the game, or zoom on the part of the screen where the action happens.",
     "The simplest option is a centered crop. For gameplay with a facecam, many clippers stack the facecam above the game, or follow the streamer’s face."),
    ("Unclipped can export each moment as an MP4 already cropped to vertical 9:16, centered. For layouts with a facecam on top, export the horizontal MP4 or a timeline and build the layout in your editor.",
     "Unclipped exports each moment as a vertical MP4 with TikTok, Shorts or Reels presets. Its speaker zoom can follow the face, punch in when the voice gets loud, or put the facecam on top, and it can add a background video in split screen."),
    ("Unclipped doesn’t add captions. It exports the moments, and you add captions in CapCut, Premiere Pro, DaVinci Resolve or any other editor.",
     "Unclipped can add captions itself: speech is recognized on your PC, with 7 caption styles burnt into the MP4, and timeline exports get an .srt file you can edit. You can also add them in CapCut, Premiere Pro or DaVinci Resolve."),
    ('("Does Unclipped add captions?", "No. It finds, checks and exports moments. You add captions in your editor."),',
     '("Does Unclipped add captions?", "Yes. Auto captions are made on your PC and burnt into the MP4, in 7 styles. Timeline exports get an .srt file."),'),
    ("The counts are minimums: Twitch doesn’t always return every clip. And only Twitch clips are counted, so reposts on TikTok or Shorts aren’t seen. Use the count as a signal, not as proof.",
     "The counts are minimums: Twitch doesn’t always return every clip. And only Twitch and Kick clips are counted, so reposts on TikTok or Shorts aren’t seen. Hover a count to see the views of those clips. Use the count as a signal, not as proof."),
    ('("Does it count clips on TikTok or YouTube Shorts?", "No. Unclipped only counts Twitch clips, and the counts are minimums."),',
     '("Does it count clips on TikTok or YouTube Shorts?", "No. Unclipped only counts Twitch and Kick clips, and the counts are minimums."),'),
    ("Clip counts only cover Twitch clips, so they don’t apply to Kick clips.", "In Pro, it also shows how many Kick clips already cover each moment, with their views."),
    ('"It doesn’t count Kick clips. The clip counts come from Twitch only.",\n                "Live mode follows Twitch channels, not Kick channels.",',
     '"It doesn’t see reposts of Kick moments on TikTok, Shorts or Reels: only Kick clips are counted.",\n                "When Kick doesn’t answer, the results say “Kick clips: unavailable” instead of a count.",'),
    ('("Does Unclipped count Kick clips?", "No. The clip counts only cover Twitch clips."),', '("Does Unclipped count Kick clips?", "Yes, in Pro: each moment shows how many Kick clips already cover it, with their views."),'),
    ('("Can I follow a Kick stream live?", "No. Live mode follows Twitch channels."),', '("Can I follow a Kick stream live?", "Yes, with Pro: live mode follows up to 2 Twitch or Kick channels at once."),'),
    ("Only Twitch clips are counted. Reposts on TikTok, YouTube Shorts, Reels or anywhere else aren’t seen.", "Only Twitch and Kick clips are counted. Reposts on TikTok, YouTube Shorts, Reels or anywhere else aren’t seen."),
    ('("Does it work on Kick or YouTube VODs?", "Unclipped analyzes them, but the clip counts only cover Twitch clips."),', '("Does it work on Kick or YouTube VODs?", "Yes. On Kick VODs, Pro shows the Kick clips of each moment. YouTube clips aren’t counted."),'),
    ("With Pro, live mode follows up to 2 Twitch channels at once.", "With Pro, live mode follows up to 2 Twitch or Kick channels at once."),
    ("Gameplay with a facecam often works best in vertical with the facecam on top, but the simplest export is a centered 9:16 crop.", "Gameplay with a facecam often works best in vertical with the facecam on top, which Unclipped’s speaker zoom can do for you."),
    ('("Can I follow a GTA 6 stream live?", "Yes, with Pro: live mode follows up to 2 Twitch channels at once."),', '("Can I follow a GTA 6 stream live?", "Yes, with Pro: live mode follows up to 2 Twitch or Kick channels at once."),'),
],
"content_more.py": [
    ('"twitch": "Yes, on every moment (minimums, Twitch only)",', '"twitch": "Yes, Twitch and Kick clips with their views (minimums)",'),
    ("The counts are minimums and only Twitch clips are counted, but it tells you which moments have no Twitch clips yet before you cut.", "The counts are minimums and only Twitch and Kick clips are counted, but it tells you which moments have no clips yet before you cut."),
    ('"No built-in editor, captions or posting: you edit in your own editor.",', '"No timeline editor and no posting: it finishes MP4 clips (captions, zoom, chat on clip, handle) but you post them yourself.",'),
    ('"It only counts Twitch clips, not reposts on TikTok, Shorts or Reels.",', '"It only counts Twitch and Kick clips, not reposts on TikTok, Shorts or Reels.",'),
    ('"editor": "No: exports to Premiere Pro, DaVinci Resolve or MP4 (9:16)",', '"editor": "Finishing options on MP4: captions, speaker zoom, chat on clip, handle, covers; timelines for Premiere Pro and DaVinci Resolve",'),
    ('"Shows how many Twitch clips cover each moment (minimums, Twitch only).",', '"Shows how many Twitch and Kick clips cover each moment, with their views (minimums).",'),
    ('"Limits: Windows only, no built-in editor, captions or posting."]),', '"Limits: Windows only, no timeline editor, no posting."]),'),
    ('("Does it count YouTube clips or Shorts?", "No. The clip counts only cover Twitch clips."),', '("Does it count YouTube clips or Shorts?", "No. Only Twitch and Kick clips are counted."),'),
    ('"Add captions in your editor: Unclipped doesn’t add them.",', '"Captions: burn them into the MP4 with Unclipped, or edit the .srt that comes with timeline exports.",'),
    ('"in the frame. The quickest way is a centered crop: Unclipped can export each moment as a vertical MP4, "\n'
     '           "centered, ready to post or to finish in your editor. For facecam layouts and captions, finish the clip in "\n'
     '           "CapCut, Premiere Pro or DaVinci Resolve."),',
     '"in the frame. The quickest way is a preset: Unclipped exports each moment as a vertical MP4 for TikTok, "\n'
     '           "Shorts or Reels, and its speaker zoom can follow the face or put the facecam on top. Captions can be "\n'
     '           "burnt in too, all on your PC."),'),
    ('("Can Unclipped put the facecam on top?", "No. It exports a centered vertical crop. Build facecam layouts in your editor."),', '("Can Unclipped put the facecam on top?", "Yes. The speaker zoom has a facecam-on-top mode, with a frame you place on the facecam."),'),
    ('("Does Unclipped add captions?", "No. Add captions in your editor."),', '("Does Unclipped add captions?", "Yes. Auto captions are made on your PC and burnt into the MP4, in 7 styles."),'),
    ("The counts are minimums, because Twitch doesn’t always return every clip, and only Twitch clips are counted.", "The counts are minimums, because the platforms don’t always return every clip, and only Twitch and Kick clips are counted."),
    ('"It doesn’t edit, caption or post your clips.",', '"It doesn’t post your clips, and it isn’t a timeline editor.",'),
],
"content_fr.py": [
    ("Les comptes sont des minimums, car Twitch ne renvoie pas toujours tous les clips, et seuls les clips Twitch sont comptés : les reposts sur TikTok, Shorts ou Reels ne sont pas vus.",
     "Les comptes sont des minimums, car les plateformes ne renvoient pas toujours tous les clips, et seuls les clips Twitch et Kick sont comptés : les reposts sur TikTok, Shorts ou Reels ne sont pas vus."),
    ("Unclipped n’ajoute pas de sous-titres : vous les ajoutez dans CapCut, Premiere Pro, DaVinci Resolve ou un autre logiciel.",
     "Unclipped peut les ajouter lui-même : la parole est reconnue sur votre PC, avec 7 styles incrustés dans le MP4, et les exports en timeline ont un fichier .srt modifiable."),
    ('("Unclipped ajoute-t-il des sous-titres ?", "Non. Il trouve, vérifie et exporte les moments. Les sous-titres se font dans votre logiciel."),',
     '("Unclipped ajoute-t-il des sous-titres ?", "Oui. Les sous-titres automatiques sont faits sur votre PC et incrustés dans le MP4, en 7 styles."),'),
],
}
for name, pairs in R.items():
    p = HERE / name
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        n = s.count(old)
        if n == 0 and new in s:
            continue  # already applied
        if n != 1:
            raise SystemExit(f"{name}: {n}x {old[:70]!r}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
print("ok")
