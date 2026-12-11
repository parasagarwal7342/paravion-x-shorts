# PACKAGE - Changi Airport Data Breach (1.7 million passengers) Fake or Fact Short - 11 Dec 2026 (3 PM IST run)
Status: built and committed; Buffer scheduling recorded below after scheduling.

Video: final_video.mp4 - 1080x1920, H.264 + AAC 48 kHz, 30 fps, 59.0 s, -14.0 LUFS, true peak -1.4 dBFS, 58546327 bytes. Voice: Kokoro bm_george ("Para-veeon Ex"), tempo 1.2 + pause trim. ElevenLabs not used. Cover: cover.png (= frame 0).
Why trending: Google Trends US (11 Dec 2026, ~3:25 PM IST) listed "singapore" (1,000+ searches) with the headlines "If You've Recently Traveled Through This Airport, Hackers May Have Your Passport" and "Data of 1.7 million passengers stolen in Singapore Changi airport hack"; X news carried "Changi Airport Data Breach Exposes 1.7 Million Passengers' Details". Global travel/tech story affecting passengers from many countries. Different from today's BioShock Short and GTA 6 Game Awards long-form.
Verdict: FACT - Changi Airport Group confirmed personal data tied to flight bookings, including passport information, of about 1.7 million passengers was stolen.

## Subscriber elements (10 Dec rule)
- Closing card shows AND says "Subscribe to PARAVION X" with a red YouTube-style SUBSCRIBE button graphic, plus "Follow PARAVION X for more".
- Mid-video pop-up at 42-52% (~24.8-30.7 s): "SUBSCRIBE · DAILY WORLD NEWS".
- yt_desc.txt: subscribe link https://www.youtube.com/@PARAVION_X?sub_confirmation=1 on line 2 and again at the end ("Subscribe to PARAVION X for more").

## Text
X: x.txt (263 weighted chars, no links). YouTube: yt_title.txt (60 chars) / yt_desc.txt / tags.txt (10). Category 28 Science & Technology. Audience: Not made for kids.

## QA (news-video-retention-checklist)
Hook text opaque at t=0 PASS | motion+SFX <0.5 s PASS | spoken hook 11 words PASS | verdict early (house Fake-or-Fact format; DEVIATION), most traveller-relevant fact (scam warning) last PASS | length 59.0 s (house 45-60 s; DEVIATION vs 45 s cap) | numbered promise "Three facts" + counter 1/3-3/3 PASS | headline <=6 words PASS | captions 3-5 word chunks PASS | >=50% real rights-cleared photos PASS (Wikimedia CC/CC0, credited; illustrative, no leaked data) | mid CTA 42-52% PASS | end card spoken + on-screen yes/no, comment below, stay tuned, subscribe + follow PASS | source credit on every fact screen PASS | LUFS -14.0, peak -1.4 dBFS PASS. Whisper transcript matches script (hook "Hackers" confirmed with medium model).
Fix during QA: first hook headline "1.7 MILLION PASSPORTS?" was imprecise (it was passport data of 1.7M passengers) -> changed to "CHANGI AIRPORT HACKED" / "1.7 MILLION PASSENGERS · WHAT DID THE HACKERS TAKE?" and re-rendered (cached part deleted).
## SEO check (youtube-short-upload-seo-check)
Not made for kids PASS (set in Buffer) | title starts with "Changi Airport Data Breach", 60 chars PASS | desc order: search line, subscribe link, summary, sources, yes/no, subscribe line + link, channel line, credits, keywords, hashtags (#shorts last) PASS | 10 tags PASS | facts match sources.md PASS.
Respect: tech/travel story; no nation, religion or group referenced negatively; no attack methods described.
Files: sources.md, credits.txt, script.json, contact_sheet.png, render_short.py, voice_kokoro.py, tighten.py, get_photos.py (img/meta.json).
