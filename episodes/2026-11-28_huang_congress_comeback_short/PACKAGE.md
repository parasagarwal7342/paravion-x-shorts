# PARAVION X: 2026-11-28_huang_congress_comeback_short · "Jensen Huang Congress Testimony Explained: Nvidia CEO Dec 1 & 3"

**STATUS: BUILT, WAITING FOR OWNER APPROVAL.** Committed and pushed; NOT scheduled, NOT posted.

- Video: `final_video.mp4`, 1080x1920, 30 fps, 58.3 s, -14.2 LUFS integrated, peak -1.5 dBTP, H.264/AAC
- Cover / thumbnail: `cover.png` (frame 1, full hook text)
- Voice: Kokoro (free, open-source) voice bm_george (British male), speed 1.0, pauses trimmed, sped up x1.12. FALLBACK: the ElevenLabs free tier did not have enough characters left for a second Short (resets 21 Dec 2026).
- Brand fix (28 Nov, re-render): intro and end-card lines re-voiced with the brand written "Para-veeon Ex" in the TTS input, so it is spoken as PARAVION X (was "Para-vee-on", heard as "ParaV on X"). Other lines unchanged (identical audio).
- Whisper QA: `voice_qa.txt` (intro now transcribed as "Paravion X"; ASR still writes the closing one loosely as "Paravi on X")
- Pipeline: copy of the 28 Nov Rohit Short (`render_short.py` wrapping origin/main `longform.py` from /workspace/paravion/px_origin_ref); CTA text now read from script.json. Rebuild: `python3 get_photos.py && python3 voice_kokoro.py bm_george 1.0 && python3 tighten.py 1.12 && python3 render_short.py .`

## Story
Huang resigned 12 Nov, reinstated 23 Nov. Closed-door House interview 1 Dec; public Senate Banking hearing 3 Dec 10 AM ET (sole witness); Nvidia GC 2 Dec; Commerce Secretary 10 Dec. Re-checked 28 Nov: Senate Banking hearing page still lists 3 Dec 10:00 AM, Dirksen 106; Edit USA (27 Nov) and The Independent (27 Nov) confirm the House 1 Dec / 2 Dec dates. Keeps 'faces' (posts before 1 Dec).
Sources and per-claim fact-check: `script.md`. Photo credits: `credits.txt`.

## Text files
`x.txt`, `yt_title.txt`, `yt_desc.txt` (with sources and photo credits), `tags.txt`. YouTube: Not made for kids, comments ON, tags from `tags.txt`.

## Pre-export QA (news-video-retention-checklist)
| Check | Result |
|---|---|
| Full hook text at t=0.0, opaque | PASS (frame t0 = cover.png) |
| Motion + SFX within 0.5 s | PASS (Ken Burns push-in, boom at 0.02 s) |
| Hook question answered only in last 20% | DEVIATION: channel format puts the REAL stamp mid-video; strongest fact held to the end |
| Length | PASS for Paras's 50-60 s brief (58.3 s); exceeds the checklist's 45 s cap by design |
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
| Voice ~ -14 LUFS, peaks < -1 dBTP | PASS (-14.2 LUFS, -1.5 dBTP) |
| Mid CTA at 40-60% | PASS (42-52%: "FOLLOW · WE'LL COVER THE HEARING") |
| End card | PASS for Paras's spec: says and shows the yes/no question, COMMENT BELOW, "Stay tuned for further updates", SUBSCRIBE + FOLLOW "PARAVION X for more" (longer than the checklist's 2 s by design) |
| Source credit on every fact screen; reported vs confirmed labelled | PASS |
| Last frame loops to first | NOT DONE (end card is white; hook is dark) |
