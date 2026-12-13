# PACKAGE - Geminids: "150 shooting stars an hour tonight?" Fake or Fact Short - 13 Dec 2026 (9 AM IST run)
Status: built, committed; Buffer scheduling recorded at the bottom.

Video: final_video.mp4 - 1080x1920, H.264 + AAC 48 kHz stereo, 30 fps, 56.0 s, -14.0 LUFS, true peak -1.5 dBFS, 55383281 bytes. Voice: Kokoro bm_george ("Para-veeon Ex", Phaethon respelled "Fay-uh-thon"), tempo 1.27 + pause trim. ElevenLabs not used (925 characters left, under the ~1,000 threshold). Cover: cover.png (= frame 0).
Why trending: Geminids peak tonight (night of 13-14 Dec), the strongest annual shower, with a thin Moon. X News trending stories "Geminid Meteor Shower peaks on December 13-14, 2026"; X posts on geminids/#Geminids rose from ~220/day (6-7 Dec) to 2,264 (11 Dec) and 1,526 (12 Dec); viral posts promise "50-75+" or "up to 150 shooting stars an hour"; global coverage (NASA, BBC Sky at Night, Universe Today, Oman Observer, Asahi/NAOJ livestreams). Search spike every year on 13 Dec in the US/UK.
Viral angle modelled: shocking number (150 an hour) + "is it real?" gap + mystery twist (an asteroid, not a comet, and NASA can't fully explain it) -> hook "A hundred and fifty shooting stars an hour, tonight? Fake or fact?" (12 words).
Verdict: MISLEADING (150 is the ideal ZHR; NASA expects ~50/hr under clear dark skies, fewer from cities). The shower and peak night are confirmed. Steady story: facts won't flip within hours.
Respect: non-political, no nation/religion/disaster angle.

## Subscriber elements (10 Dec rule)
- Closing card shows AND says "Subscribe to PARAVION X" with a red YouTube-style SUBSCRIBE button graphic, plus "Follow PARAVION X for more", the yes/no question, "Comment below" and "Stay tuned for further updates".
- Mid-video pop-up at 42-52% (~23.5-29.1 s): "SUBSCRIBE · DAILY WORLD NEWS".
- yt_desc.txt: subscribe link on line 2.

## Text
X: x.txt (255 weighted chars, no links). YouTube: yt_title.txt "Geminids Tonight: 150 Shooting Stars an Hour?" (45 chars, keyword first, no caps-lock words, no hashtags, verdict not given) / yt_desc.txt (compact: keyword-first line 1, subscribe link line 2, summary, yes/no + Comment below, compact sources, 5 hashtags ending #shorts) / tags.txt (10). Category 28 Science & Technology. Audience: Not made for kids.

## QA (news-video-retention-checklist)
Hook: full hook text opaque at t=0 PASS | motion+SFX <0.5 s (boom 0.02 s, title slam) PASS | spoken hook 12 words PASS | verdict spoken at ~39 s = ~69% (house format puts verdict before the twist/CTA; DEVIATION from "last 20%"), strongest/strangest fact (asteroid mystery) last before verdict PASS.
Pacing: 56.0 s (house 45-60 s; DEVIATION vs 45 s skill cap) | Ken Burns motion + caption chunks change every ~1 s, photo cross-cut mid-segment (~3.5-4.5 s per image; house DEVIATION vs 2.5 s) | teasers ("Three facts", "Real skies are not perfect", "The last fact is the strangest") PASS | counter 1/3-3/3 PASS.
Screen: no fact repeated on one screen PASS (chart shows numbers; headline gives NASA's figure - minor overlap) | headlines <=6 words PASS | captions 3-5 word chunks PASS | text in safe zone PASS | frame filled PASS | >=50% real rights-cleared photos PASS (Wikimedia: NASA PD, NOIRLab/ESO/IAU OAE CC BY 4.0, CC BY-SA 4.0; 1 self-made chart) | light/dark alternation every <=3 screens PASS (intro light, chart light, Phaethon trail map light, outro light) | no low-contrast screens PASS.
Audio: SFX on cuts/reveals (whoosh, boom, stamp on MISLEADING) PASS | music ducked under voice PASS | -14.0 LUFS, peak -1.5 dBFS PASS.
CTA/accuracy: mid CTA 42-52% PASS | end card spoken + on-screen yes/no, comment below, stay tuned, subscribe button + follow PASS | ends on comment question PASS | source credit on every fact screen PASS | figures attributed ("NASA says") PASS.
Whisper transcript (voice_qa.txt) matches the script.
Fixes during QA: hook headline shortened to "150 METEORS AN HOUR?" for a bigger frame-1 title; chart moved/trimmed so it clears the mid-CTA pill and the headline.

## SEO check (youtube-short-upload-seo-check)
Not made for kids PASS (set in Buffer) | comments on (default) | title starts with searched term "Geminids Tonight", names the number, curiosity gap PASS (45 chars) | description order per 12 Dec compact rule PASS | 10 tags PASS | facts match sources.md PASS | links plain text PASS.
Files: sources.md, credits.txt, script.json, contact_sheet.png, voice_qa.txt, render_short.py, voice_kokoro.py, tighten.py, get_photos.py (img/meta.json), make_graphics.py.

## Buffer (recorded after scheduling)
SCHEDULED in Buffer (connector user-Buffer, auto-schedule-with-heads-up, 13 Dec 9 AM IST run). Buffer video asset 6b1e1afaac2f055e929b604e (uploaded from the raw GitHub mp4, 55,383,281 bytes, 56.0 s, 1080x1920, H.264/AAC).
- X 6b1e1b072efac0defcf5a91e at Sun 13 Dec 1:00 PM IST (07:30 UTC). Text = x.txt. X day total so far: 1 (cap 3).
- YouTube 6b1e1b16576400542855b014 at Sun 13 Dec 1:00 PM IST (07:30 UTC). Type short, title = yt_title.txt, desc = yt_desc.txt, category 28 Science & Technology, public, Not made for kids. YouTube day total: 2 (Seed 42 Short sent 8:00 AM IST + this) = cap of 2; later 13 Dec runs must use 14 Dec for YouTube.
Both read back: status scheduled, correct time, video asset attached. No existing posts moved or deleted.
