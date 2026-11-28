# PARAVION X:  · "Only 15% of India's Small Businesses Use AI: RBI Governor Explained"

**STATUS: BUILT, WAITING FOR OWNER APPROVAL.** Committed and pushed; NOT scheduled, NOT posted.

- Video: `final_video.mp4`, 1080x1920, 30 fps, 57.0 s, -14.1 LUFS integrated, peak -1.4 dBTP, H.264/AAC
- Cover / thumbnail: `cover.png` (frame 1, full hook text)
- Voice: Kokoro (free, open-source) voice bm_george (British male), speed 1.0, pauses trimmed, sped up x1.18. Brand written as "Para-veeon Ex" in the TTS input so it is spoken as PARAVION X. ElevenLabs not used (last free-tier characters kept; resets 21 Dec 2026). VO vs script: dates spoken as words ('the twenty-seventh of November'); F1-F3 phrased as full sentences so the TTS reads them cleanly; meaning unchanged.
- Whisper QA: `voice_qa.txt` (ASR may still spell the brand loosely, e.g. "Paravi on X")
- Pipeline: copy of the 28 Nov Huang Short (`render_short.py` wrapping origin/main `longform.py` from /workspace/paravion/px_origin_ref); CTA text read from script.json; verdict stamp amber for non-REAL/FAKE verdicts. Rebuild: `python3 get_photos.py && python3 voice_kokoro.py bm_george 1.0 && python3 tighten.py 1.18 && python3 render_short.py .`

## Story
RBI Governor Sanjay Malhotra, speaking at an SME summit in Mumbai on 27 Nov 2026, said AI adoption among India's MSMEs is about 15%, behind China, the US and Germany; AI could add an estimated $490-685 billion of value (estimate cited in the speech); a survey found 76% of small-business leaders use AI in some form but only 5% have made it core. Labelled as estimates. No fact change since scripting (speech-based, not time-sensitive).
Sources and per-claim fact-check: `script.md`. Photo credits: `credits.txt`.

## Text files
`x.txt`, `yt_title.txt`, `yt_desc.txt` (with sources and photo credits), `tags.txt`. YouTube: Not made for kids, comments ON, tags from `tags.txt`.

## Pre-export QA (news-video-retention-checklist)
| Check | Result |
|---|---|
| Full hook text at t=0.0, opaque | PASS (frame t0 = cover.png) |
| Motion + SFX within 0.5 s | PASS (Ken Burns push-in, boom at start) |
| Hook question answered only in last 20% | DEVIATION: channel format puts the REAL stamp mid-video; strongest fact/twist held to the end |
| Length | PASS for Paras's 50-60 s brief (57.0 s); exceeds the checklist's 45 s cap by design |
| No still screen over 2.5 s | PASS (continuous push-in, 2 photos per scene, captions change every 3-5 words) |
| Teaser every 5-7 s | PARTIAL (fact counter + mid pop-up; no spoken teaser lines) |
| Fact counter visible | PASS (1/3-3/3) |
| No fact twice on a screen; headline <= 6 words; captions 3-5 words | PASS |
| Text in safe zone | PASS for captions, headlines, CTA (brand bug top-left is house style) |
| No empty zone > 20%; >= 50% real rights-cleared images; no placeholder avatars | PASS |
| Light/dark alternation every <= 3 screens | PARTIAL (light intro + light end card; photo screens are dark-graded) |
| No low-contrast screens | PASS |
| SFX on every cut/reveal | PASS (whoosh per scene, stamp on REAL, booms on cards) |
| Music under voice, ducked | PASS (auto-ducked bed, fades out) |
| Voice ~ -14 LUFS, peaks < -1 dBTP | PASS (-14.1 LUFS, -1.4 dBTP) |
| Mid CTA at 40-60% | PASS (42-52%: "FOLLOW · WORLD BUSINESS, EXPLAINED") |
| End card | PASS for Paras's spec: says and shows the yes/no question, COMMENT BELOW, "Stay tuned for further updates", SUBSCRIBE + FOLLOW "PARAVION X for more" (longer than the checklist's 2 s by design) |
| Source credit on every fact screen; reported vs confirmed labelled | PASS |
| Last frame loops to first | NOT DONE (end card is white; hook is dark) |
