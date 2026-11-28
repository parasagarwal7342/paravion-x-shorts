# PARAVION X:  · "Are India's ₹2,000 Notes Still Legal Tender? Fake or Fact 2026"

**STATUS: BUILT, WAITING FOR OWNER APPROVAL.** Committed and pushed; NOT scheduled, NOT posted.

- Video: `final_video.mp4`, 1080x1920, 30 fps, 55.8 s, -14.1 LUFS integrated, peak -1.5 dBTP, H.264/AAC
- Cover / thumbnail: `cover.png` (frame 1, full hook text)
- Voice: Kokoro (free, open-source) voice bm_george (British male), speed 1.0, pauses trimmed, sped up x1.14. Brand written as "Para-veeon Ex" in the TTS input so it is spoken as PARAVION X. ElevenLabs not used (last free-tier characters kept; resets 21 Dec 2026). VO vs script: unchanged wording; on screen the rupee sign is written 'RS 2,000' because the house font has no ₹ glyph.
- Whisper QA: `voice_qa.txt` (ASR may still spell the brand loosely, e.g. "Paravi on X")
- Pipeline: copy of the 28 Nov Huang Short (`render_short.py` wrapping origin/main `longform.py` from /workspace/paravion/px_origin_ref); CTA text read from script.json; verdict stamp amber for non-REAL/FAKE verdicts. Rebuild: `python3 get_photos.py && python3 voice_kokoro.py bm_george 1.0 && python3 tighten.py 1.14 && python3 render_short.py .`

## Story
India's ₹2,000 note (launched Nov 2016) has been withdrawn from circulation since 19 May 2023 but remains legal tender (RBI circular RBI/2026-27/107, 9 Jun 2026; RBI 1 Apr 2026 release). 98.45% returned by 31 Mar 2026 (₹5,501 crore left ≈ $590M at ~₹93/$); banks stopped exchanging on 7 Oct 2023; now only RBI's 19 Issue Offices, or by India Post. Re-checked 28 Nov: RBI page unchanged; latest status release still 1 May 2026 (₹5,451 crore at 30 Apr = 98.47%); 9 Jun 2026 circular still says the notes 'continue to be legal tender'. No fact change.
Sources and per-claim fact-check: `script.md`. Photo credits: `credits.txt`.

## Text files
`x.txt`, `yt_title.txt`, `yt_desc.txt` (with sources and photo credits), `tags.txt`. YouTube: Not made for kids, comments ON, tags from `tags.txt`.

## Pre-export QA (news-video-retention-checklist)
| Check | Result |
|---|---|
| Full hook text at t=0.0, opaque | PASS (frame t0 = cover.png) |
| Motion + SFX within 0.5 s | PASS (Ken Burns push-in, boom at start) |
| Hook question answered only in last 20% | DEVIATION: channel format puts the REAL stamp mid-video; strongest fact/twist held to the end |
| Length | PASS for Paras's 50-60 s brief (55.8 s); exceeds the checklist's 45 s cap by design |
| No still screen over 2.5 s | PASS (continuous push-in, 2 photos per scene, captions change every 3-5 words) |
| Teaser every 5-7 s | PARTIAL (fact counter + mid pop-up; no spoken teaser lines) |
| Fact counter visible | PASS (1/2-2/2) |
| No fact twice on a screen; headline <= 6 words; captions 3-5 words | PASS |
| Text in safe zone | PASS for captions, headlines, CTA (brand bug top-left is house style) |
| No empty zone > 20%; >= 50% real rights-cleared images; no placeholder avatars | PASS |
| Light/dark alternation every <= 3 screens | PARTIAL (light intro + light end card; photo screens are dark-graded) |
| No low-contrast screens | PASS |
| SFX on every cut/reveal | PASS (whoosh per scene, stamp on REAL, booms on cards) |
| Music under voice, ducked | PASS (auto-ducked bed, fades out) |
| Voice ~ -14 LUFS, peaks < -1 dBTP | PASS (-14.1 LUFS, -1.5 dBTP) |
| Mid CTA at 40-60% | PASS (42-52%: "FOLLOW · DAILY FAKE OR FACT") |
| End card | PASS for Paras's spec: says and shows the yes/no question, COMMENT BELOW, "Stay tuned for further updates", SUBSCRIBE + FOLLOW "PARAVION X for more" (longer than the checklist's 2 s by design) |
| Source credit on every fact screen; reported vs confirmed labelled | PASS |
| Last frame loops to first | NOT DONE (end card is white; hook is dark) |
