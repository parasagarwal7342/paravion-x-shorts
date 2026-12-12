# QA: GPT-6.3 Astra long-form (12 Dec 2026)
Master: /workspace/paravion/longform_astra/final_video.mp4 (on the box, 829 MB)

## Technical
- Full video: 8:50.3 (530.3 s). Subscribe nudge built in at 1:54 (segment n01). 1920x1080, 30 fps, H.264 + AAC 48 kHz. PASS (6–10 min target)
- Loudness (master): -14.2 LUFS integrated, true peak -1.0 dBFS. PASS
- Repo copy final_video.mp4: 530.3 s, 1920x1080, 72.0 MB (two-pass ~950 kbps + AAC 128k), -14.2 LUFS, peak -1.2 dBFS. PASS
- Teaser: 51.8 s (< 60 s), 1080x1920, -14.2 LUFS, peak -1.4 dBFS; repo copy 11.4 MB. PASS
- blackdetect: no black frames. silencedetect (< -45 dB, > 1.2 s): none. PASS
- freezedetect: flags the static welcome card (~7.3–13.7 s) and the held end card. These are static by design, same as earlier episodes. NOTE

## Visual checks (contact sheets in qa/frames/)
- t=0.0: hook "IT MADE ITS OWN AD?" + "GPT-6.3 ASTRA · REAL OR HYPE?" fully visible on frame 1. PASS
- Welcome card right after the hook, spoken "Welcome to PARAVION X: daily updates on what's happening around the world, and whether the news is real or fake". PASS
- Nudge (1:54, ~5 s): "ENJOYING THIS? / SUBSCRIBE TO PARAVION X / IT'S FREE"; a cursor clicks the red SUBSCRIBE button, which turns into a grey SUBSCRIBED button. PASS
- Mid-video SUBSCRIBE pop-up at ~3:57 (d04). PASS
- Chapter cards 01–06. Source credit shown on fact screens; verdict cards show a CLAIM n/5 counter; the REAL verdict has a green stamp. PASS
- End card (8:27–8:50, ~22.9 s): question, YES/NO, SUBSCRIBE button + pill, "Stay tuned for further updates". PASS
- Teaser: hook visible at t=0; end card shows "Full video on YouTube: PARAVION X". PASS
- Thumbnail 1280x720, checked by eye: full-bleed servers + Altman cutout with rim glow, "GPT-6.3 ASTRA", yellow "WORKS A DAY ALONE", red "DIDN'T ASK FIRST?", "AI-MADE?" card. PASS

## Voice / transcript
- Kokoro bm_george (free), brand spelled "Para-veeon Ex". ElevenLabs not used: the script is 7.2K chars, which is over the credit threshold.
- Full-master ASR (faster-whisper small.en) vs script: match ratio 0.942. Most mismatches are number formatting (six point three → 6.3) or spelling (Sutro → Soutro, Kundel → Coondell, UK vs US spelling).
- Fix applied: "Reuters" in a02 was heard as "users"/"Writers". I respelled it "Roy-ters", regenerated the line, time-fitted it to the same length (0.9% tempo change), and patched the mix. medium.en now hears "Reuters called the response mixed." Video frames were unchanged.
- "hype" → "high" in h02 is a full-mix ASR artifact; the isolated medium.en check hears "real or hype". d02 "the, the" was also an ASR artifact (the isolated check is clean).
- Isolated checks: nudge "If you're enjoying this, subscribe to Paravion X, it's free."; outro "Would you let an AI work on its own for a whole day? Yes or no? Comment below. Stay tuned for further updates. Subscribe to Paravion X for more."; the teaser transcript matches its script.

## SEO / text (youtube-short-upload-seo-check adapted to long-form)
- Title 59 chars (< 70), curiosity gap, answer not given away. PASS
- Description: subscribe link on line 1 and at the end; chapters from 0:00 with final-audio timestamps; 5 verdicts; sources; hashtags; yes/no + comment below + subscribe. PASS
- Tags: 10 phrases. PASS
- Pinned comment starts with a subscribe line + link, then the question, then photo credits. PASS
- x.txt: ~279 weighted chars (≤ 280), no links, ends with yes/no + "Comment below 👇" + "Follow @PARAVION_X for more". PASS

## Retention (news-video-retention-checklist adapted to long-form)
- Hook in the first 3–4 s is on screen from frame 1. The spoken hook is ~4.6 s, slightly over 4 s. NOTE
- Open loop ("Did it?") is paid off in claim 5; chapter roadmap at 0:05; pattern interrupts (chapters, verdict stamps, pop-ups) every 20–40 s. PASS
- The checklist is written for 25–35 s Shorts. I followed the long-form structure instead (hook, chapters, open loops, Fake or Fact, CTA).

## Fact-check
- Every claim in the script has 2+ independent sources (sources.md, 27-row claim table). Single-source items were dropped (e.g. the WSJ 95% spending figure and the 29.3%/17.4% permission rates). The WSJ revenue story is labelled REPORTED. Viral demo claims are attributed ("That's his account. We haven't tested it ourselves.").
