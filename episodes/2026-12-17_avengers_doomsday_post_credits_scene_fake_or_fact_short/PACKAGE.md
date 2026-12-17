# PACKAGE - Avengers: Doomsday "Is the final scene locked?" Fake or Fact Short - 17 Dec 2026 (3 PM IST run)
Status: built, committed; Buffer scheduling recorded at the bottom.

Video: final_video.mp4 - 1080x1920, H.264 + AAC 48 kHz stereo, 30 fps, 57.5 s, -14.1 LUFS, true peak -1.5 dBFS, 56881802 bytes. Voice: Kokoro bm_george ("Para-veeon Ex", "I G N"), tempo 1.27 + pause trim. ElevenLabs not used (925 characters left, under the ~1,000 threshold). Cover: cover.png (= frame 0).
Different story from today's 9 AM Short (India-EU FTA) and from every earlier episode (no Marvel/Avengers episode in the repo).
Why trending: release week of the biggest global blockbuster (US opening 18 Dec; China 16 Dec, India 17 Dec). X UK trends: #AvengersDoomsday 233K, Marvel 318K; X News stories on the premium-screen post-credits lock (paywall backlash), record-low reviews and Russo comments; TikTok/IG "Dunesday" chatter (Virlo, SG/UK).
Viral angle modelled: outrage + curiosity gap ("your ticket may skip the ending") on a ritual every fan knows (staying for the credits) -> hook "Your Avengers ticket may skip the final scene. Fake or fact?" (11 words).
Verdict: FACT (Disney rep confirmed to IGN, 15 Dec). Stable within the posting window; whether it changes later is stated as unknown.
Respect: non-political, no nation/religion/disaster angle; no spoilers.

## Subscriber elements (10 Dec rule)
- Closing card shows AND says "Subscribe to PARAVION X" with a red YouTube-style SUBSCRIBE button graphic, plus "Follow PARAVION X for more", the yes/no question, "Comment below" and "Stay tuned for further updates".
- Mid-video pop-up at 42-52% (~24.1-29.9 s): "SUBSCRIBE · DAILY WORLD NEWS".
- yt_desc.txt: subscribe link on line 2.

## Text
X: x.txt (257 weighted chars, no links). YouTube: yt_title.txt "Avengers Doomsday: Is the Final Scene Locked?" (45 chars, keyword first, no caps-lock words, no hashtags, verdict not given) / yt_desc.txt (compact: keyword-first line 1, subscribe link line 2, summary, yes/no + Comment below, compact sources, 5 hashtags ending #shorts) / tags.txt (10). Category 24 Entertainment. Audience: Not made for kids.

## QA (news-video-retention-checklist)
Hook: full hook text opaque at t=0 PASS | motion+SFX <0.5 s (boom 0.02 s, Ken Burns on RDJ photo) PASS | spoken hook 11 words PASS | verdict spoken at ~40 s = ~70% (house format; DEVIATION from "last 20%"), twist (Disney confirmation) last before verdict PASS.
Pacing: 57.5 s (house 45-60 s; DEVIATION vs 45 s skill cap) | Ken Burns + caption chunks change ~1 s, photo cross-cut mid-segment (~3-4.5 s per image; house DEVIATION vs 2.5 s) | teasers ("Three facts", "The last fact is the twist", "No word yet...") PASS | counter 1/3-3/3 PASS.
Screen: no fact repeated on one screen PASS | headlines <=6 words PASS | captions 3-5 word chunks PASS | text in safe zone PASS | frame filled PASS | >=50% real rights-cleared photos PASS (Wikimedia CC BY-SA 2.0/3.0/4.0, CC0; 1 self-made spec card) | light/dark alternation every <=3 screens PASS (intro light, spec card light, verdict dark, outro light) | no low-contrast screens PASS.
Audio: SFX on cuts/reveals (whoosh, boom, stamp on FACT) PASS | music ducked under voice PASS | -14.1 LUFS, peak -1.5 dBFS PASS.
CTA/accuracy: mid CTA 42-52% PASS | end card spoken + on-screen yes/no, comment below, stay tuned, subscribe button + follow PASS | ends on comment question PASS | source credit on every fact screen PASS | "Disney confirmed to IGN" attributed; RT score "about 45%" (moving) PASS.
Whisper transcript (voice_qa.txt) matches the script (Whisper hears "Dune" as "June"; on-screen text says DUNE).
Fixes during QA: hook background swapped from a dark auditorium to an RDJ face photo for a brighter, face-led frame 1; script trimmed from 64 s to 57.5 s.

## SEO check (youtube-short-upload-seo-check)
Not made for kids PASS (set in Buffer) | comments on (default) | title starts with searched term "Avengers Doomsday", curiosity gap, no verdict PASS (45 chars) | description order per 12 Dec compact rule PASS | 10 tags PASS | facts match sources.md PASS | links plain text PASS.
Files: sources.md, credits.txt, script.json, contact_sheet.png, voice_qa.txt, render_short.py, voice_kokoro.py, tighten.py, get_photos.py (img/meta.json), make_graphics.py.

## Buffer (recorded after scheduling)
SCHEDULED in Buffer (connector user-Buffer, auto-schedule-with-heads-up, 17 Dec 3 PM IST run). Buffer video asset 6b23b548a400ff854d3735af (uploaded from the raw GitHub mp4, 56,881,802 bytes, 57.5 s, 1080x1920, H.264/AAC).
- X 6b23b55b950f1e16309452e9 at Thu 17 Dec 7:30 PM IST (14:00 UTC). Text = x.txt. X day total: 1 (cap 3).
- YouTube 6b23b564e686150189d506d8 at Thu 17 Dec 7:30 PM IST (14:00 UTC). Type short, title = yt_title.txt, desc = yt_desc.txt, category 24 Entertainment, public, Not made for kids, notifySubscribers false (as earlier Shorts). YouTube day total: 1 (cap 2). The 9 AM India-EU FTA Short was not in the Buffer queue when this was booked.
Both read back: status scheduled, correct time, video asset attached. Queue was empty for both channels before booking; no existing posts moved or deleted.
