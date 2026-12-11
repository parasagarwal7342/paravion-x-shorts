# QA: The Game Awards 2026 long-form (11 Dec 2026)
Master: /workspace/paravion/longform_tga/nudge/final_spliced.mp4

## Technical
- Full video: 8:12.6 (492.6 s) incl. 5.07 s subscribe nudge inserted at 2:05.4. 1920x1080, 30 fps, H.264 + AAC 48 kHz. PASS (6–10 min target)
- Loudness (master): -14.1 LUFS integrated, true peak -1.3 dBFS. PASS (~-14 LUFS, < -1 dBTP)
- Repo copy final_video.mp4: 492.6 s, 1920x1080, 67.7 MB, -14.1 LUFS, peak -1.3 dBFS, SSIM vs master 0.93. PASS
- Teaser: 48.1 s (< 60 s), 1080x1920, -14.2 LUFS, peak -1.4 dBFS; repo copy 12.0 MB. PASS
- blackdetect: no black frames. freezedetect (>3 s): none. silencedetect (< -45 dB, >1.2 s): none. Nudge joins checked by frame and 10 ms audio RMS: no dropouts. PASS

## Visual checks (stills in qa/frames/)
- t=0.0: hook "DID GTA 6 SWEEP?" + "GAME OF THE YEAR · BUT ONE TROPHY GOT AWAY" fully opaque on frame 1. PASS
- Welcome card after the hook, spoken "Welcome to PARAVION X: daily updates on what's happening around the world, and whether the news is real or fake". PASS
- Nudge (t≈125.5–130.4): "ENJOYING THIS? / SUBSCRIBE TO PARAVION X / IT'S FREE" with red button. PASS
- Mid pop-up "SUBSCRIBE · A new real-or-fake explainer every day" at ~3:44. PASS
- Chapter cards 01–05 present. Source credit shown on fact screens; verdict cards show CLAIM n/5 counter. PASS
- End card (7:51–8:12, ~21 s): question "Did GTA 6 deserve Game of the Year? Yes or no.", YES/NO, SUBSCRIBE button, "SUBSCRIBE · IT'S FREE · youtube.com/@PARAVION_X" pill, "Stay tuned for further updates · Follow @PARAVION_X". PASS
- Teaser t=0 hook opaque; end card shows "Full video on YouTube: PARAVION X". PASS
- Thumbnail 1280x720. PASS

## Voice / transcript
- Kokoro bm_george (free); brand spelled "Para-veeon Ex" in the voice script; ElevenLabs not used.
- Full-master ASR (faster-whisper small.en, VAD off) vs script incl. nudge: match ratio 0.907 (Nobel: 0.923). Mismatches are number formatting (2026 vs twenty twenty-six), Six/VI/6, and name spellings (Clair→Claire, Beenox→Benox, Pokopia→Poco Pier, Manni→Annie).
- (With VAD on, ratio 0.788 because the music bed made VAD drop stretches, same as Nobel.)
- Isolated medium.en checks: intro "Welcome to ParavionX ..."; nudge "If you're enjoying this, subscribe to ParavionX, it's free."; outro "Did Grand Theft Auto 6 deserve Game of the Year? Yes or no? Comment below. Stay tuned for further updates. Subscribe to Paravion X for more."; teaser transcript matches its script.
- Fix applied: "mech" was heard as "match"; respelled "meck" in the voice script and r05 regenerated (now heard as "mech").

## Text checks
- Title 69 chars (<70). PASS
- Description: subscribe link line 1 and near the end; chapters from 0:00 with final-audio timestamps; sources; verdicts; yes/no + comment below + subscribe. PASS
- Pinned comment starts with subscribe line + link, then question, then credits. PASS
- x.txt: 248 weighted chars, no links, ends yes/no + Comment below 👇 + Follow @PARAVION_X for more. PASS

## Deviations / notes
- Photos are illustrative (Game Awards 2022 stage/audience, cosplay, consoles, LA venue); no game footage or trailers used (rights).
- Retention checklist is written for 25–35 s Shorts; long-form structure (hook, chapters, open loops, Fake or Fact, CTA) followed instead.
- Outro card is ~21 s (end-screen room); music bed extended under the held card and faded out.
