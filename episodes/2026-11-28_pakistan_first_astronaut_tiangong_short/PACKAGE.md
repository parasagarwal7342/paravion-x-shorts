# PARAVION X: 2026-11-28_pakistan_first_astronaut_tiangong_short · "Pakistan's Zeeshan Ali: First Foreign Astronaut on Tiangong"

**STATUS: BUILT, WAITING FOR OWNER APPROVAL.** Committed and pushed; NOT scheduled, NOT posted.

- Video: `final_video.mp4`, 1080x1920, 30 fps, 58.9 s, -14.1 LUFS integrated, peak -1.4 dBTP, H.264/AAC
- Cover / thumbnail: `cover.png` (frame 1, full hook text)
- Voice: ElevenLabs "Daniel" (onwK4e9ZLuTAKqWW03F9), one take of 1,018 characters (cached in eleven_take.json), pauses trimmed, sped up x1.22. ElevenLabs free tier had about 1,739 characters left before this take (about 720 after it).
- Whisper QA: `voice_qa.txt` (only ASR slips on the brand name, e.g. "Paravir X")
- Pipeline: copy of the 28 Nov Rohit Short (`render_short.py` wrapping origin/main `longform.py` from /workspace/paravion/px_origin_ref); CTA text now read from script.json. Rebuild: `python3 get_photos.py && python3 voice_eleven.py && python3 tighten.py 1.22 && python3 render_short.py .` (cached take, so no new ElevenLabs charge)

## Story
Muhammad Zeeshan Ali, Pakistan's first astronaut, launched on Shenzhou-24 on 25 Nov 2026 and is the first foreign astronaut on Tiangong. 4 joint experiments; returns on Shenzhou-23 after about a week. Re-checked 28 Nov evening: CMSA/Xinhua (28 Nov handover) still say return 'in the coming days', so the PRE-landing Fact three is used. If it is rebuilt after landing, use the after-landing variant in script.md.
Sources and per-claim fact-check: `script.md`. Photo credits: `credits.txt`.

## Text files
`x.txt`, `yt_title.txt`, `yt_desc.txt` (with sources and photo credits), `tags.txt`. YouTube: Not made for kids, comments ON, tags from `tags.txt`.

## Pre-export QA (news-video-retention-checklist)
| Check | Result |
|---|---|
| Full hook text at t=0.0, opaque | PASS (frame t0 = cover.png) |
| Motion + SFX within 0.5 s | PASS (Ken Burns push-in, boom at 0.02 s) |
| Hook question answered only in last 20% | DEVIATION: channel format puts the REAL stamp mid-video; strongest fact held to the end |
| Length | PASS for Paras's 50-60 s brief (58.9 s); exceeds the checklist's 45 s cap by design |
| No still screen over 2.5 s | PASS (continuous push-in, 2 photos per scene, captions change every 3-5 words) |
| Teaser every 5-7 s | PARTIAL (counter 1/3-3/3 + mid pop-up; no spoken teaser lines) |
| Fact counter visible | PASS |
| No fact twice on a screen; headline <= 6 words; captions 3-5 words | PASS |
| Text in safe zone | PASS for captions, headlines, CTA (brand bug top-left is house style) |
| No empty zone > 20%; >= 50% real rights-cleared images; no placeholder avatars | PASS |
| Light/dark alternation every <= 3 screens | PARTIAL (light intro + light end card; photo screens are dark-graded) |
| No low-contrast screens | PASS |
| SFX on every cut/reveal | PASS (whoosh per scene, stamp on REAL, booms on cards) |
| Music under voice, ducked | PASS (auto-ducked bed, fades out) |
| Voice ~ -14 LUFS, peaks < -1 dBTP | PASS (-14.1 LUFS, -1.4 dBTP) |
| Mid CTA at 40-60% | PASS (42-52%: "FOLLOW · WE'LL UPDATE WHEN HE LANDS") |
| End card | PASS for Paras's spec: says and shows the yes/no question, COMMENT BELOW, "Stay tuned for further updates", SUBSCRIBE + FOLLOW "PARAVION X for more" (longer than the checklist's 2 s by design) |
| Source credit on every fact screen; reported vs confirmed labelled | PASS |
| Last frame loops to first | NOT DONE (end card is white; hook is dark) |
