# Pre-export QA: Europa Clipper long-form (4 Dec 2026)
Checklists: news-video-retention-checklist (long-form adaptation) + youtube-short-upload-seo-check (adapted to long-form).
Master: 482.3 s (8:02), 1920x1080, 30 fps, H.264 + AAC 48 kHz stereo. Repo copy: same edit re-encoded 2-pass ~1.35 Mbps (89.8 MB). Full-quality master (769 MB) kept on the box for the YouTube upload.
Voice: Kokoro bm_george (free, local), speed 1.05 (hook 1.2); brand written "Para-veeon Ex" in the TTS text. ElevenLabs not used: 925 of 10,000 chars left (below the 2,000 + 1,000 reserve rule).

## Retention checklist (long-form)
| Item | Result | Notes |
|---|---|---|
| Full hook text at t=0.0 | PASS | "ALIEN HUNTER?" fully opaque on frame 1 (qa/longform_grid.jpg f_0000.0) |
| Motion + SFX within 0.5 s | PASS | slam-scale title + boom at 0.05 s |
| Spoken hook <= 12 words, in first 3-4 s | PASS | "A NASA spacecraft just buzzed Earth. Is it hunting for alien life?" (11 words, ~3.5 s of speech) |
| Hook answered only in last 20% | PASS | "Misleading: not a life-detection mission" at 6:41 (83%); wrap-up at 7:39 (95%) |
| Length 6-10 min | PASS | 8:02 |
| Visual change every 2-4 s / no still > 5 s | PARTIAL | continuous Ken Burns on every scene, second photo cut halfway through each long scene, captions change every ~1.5 s; some photos stay up 8-10 s (house Nvidia/El Niño style) |
| Open loop every ~30-45 s and at chapter ends | PASS | "the last one answers the question you came here for", "Hold that thought", "This is where it gets interesting", "Here's the wild part", "So how do we know?", "let's clear up what's real", "the one you came for" |
| Chapters promised up front + counter | PASS | "five big claims" in the open; CLAIM 1/5…5/5 badge on verdict cards; 7 chapter cards |
| Speech 150-175 wpm | PASS | 161 wpm average while speaking (1,221 words / 454 s) |
| Trim pauses > 0.4 s | PARTIAL | natural TTS sentence pauses kept for long-form pacing |
| No fact twice on a screen / headline <= 6 words | PASS | |
| 16:9 safe zone | PASS | captions above the bottom letterbox; credit line top-right inside 5% margin |
| >= 50% real rights-cleared images | PASS | 34 images: NASA/JPL/KSC/ESA public domain, SpaceX & Library of Congress CC0, Wikimedia CC BY; artist's concepts labelled "artist's concept" |
| Light/dark alternate | PARTIAL | cinematic dark grade throughout (house style); light screens on intro/outro only |
| No low-contrast screens | PASS | 30-frame grid checked |
| SFX on cuts/reveals, music ducked | PASS | whoosh on cuts, riser + boom into chapters, stamp on verdict words; music ducked under voice |
| Voice ~ -14 LUFS, peaks < -1 dBTP | PASS | -14.07 LUFS integrated, true peak -1.20 dBTP, LRA 1.4 |
| Mid CTA at 40-60% | PASS | SUBSCRIBE pop-up "Part 2 when NASA shares the flyby data" at 4:10 (52%) |
| End screen <= 10 s with reason + comment question | PARTIAL | outro card ~12.5 s: required yes/no question + comment below + stay tuned + subscribe lines (~10 s) + 2.5 s tail for YouTube end-screen elements |
| Ends on comment question / last frame loops to first | PARTIAL | spoken order required by owner: question, comment below, stay tuned, subscribe; white end card does not loop into the dark hook |
| Source credit on every fact screen; reported vs confirmed | PASS | source line on every fact screen; verdicts FACT / FAKE / LIKELY / UNCONFIRMED / MISLEADING; estimates called estimates |
| Voice intelligibility | PASS | qa/voice_qa_clips.txt: Whisper on 27 s windows reproduces the full script (only number formatting differs; brand heard as "Paravion X") |

## X teaser (teaser_x_vertical.mp4)
1080x1920, 51.5 s, -14.1 LUFS, TP -1.5 dBTP. Hook text at frame 1, welcome intro, 1 claim + MISLEADING verdict, 3 facts with 1/3-3/3 and source lines, mid FOLLOW pop-up, end card with spoken + on-screen yes/no, COMMENT BELOW, "Stay tuned for further updates", SUBSCRIBE/FOLLOW PARAVION X. Length 51.5 s (house 45-60 s; deviates from the 45 s Shorts cap like the other daily Shorts). Grid: qa/teaser_grid.jpg.

## SEO check
| Item | Result |
|---|---|
| Not made for kids, comments ON | set at upload (upload_settings.md) |
| Title starts with the search phrase, names the entity | PASS: "Europa Clipper Explained: Is NASA Hunting Alien Life? Fake or Fact" (66 chars) |
| First description line repeats the search phrase | PASS |
| Chapters match the rendered audio | PASS (computed from the real segment timings; 0:00 first) |
| Sources one per line with full URLs | PASS (16 in description, 24 in sources.md) |
| End question + subscribe/follow line | PASS (description ends with yes/no + "Comment below 👇" + Subscribe / Follow @PARAVION_X) |
| Keyword line + 3-6 hashtags | PASS (6 hashtags, placed just before the closing question per owner's "end with the question" rule) |
| Tags 6-10 | PASS (10) |
| Facts in title/description match sources.md | PASS |
| X post < 280 chars, ends with yes/no + comment below 👇 + Follow @PARAVION_X for more | PASS (247 weighted chars) |
