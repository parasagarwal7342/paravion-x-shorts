# PACKAGE - Drake's $900K bet on Tyson Fury (Fury vs Joshua) Fake or Fact Short - 12 Dec 2026 (9 AM IST run)
Status: built and committed; Buffer scheduling recorded below after scheduling.

Video: final_video.mp4 - 1080x1920, H.264 + AAC 48 kHz, 30 fps, 57.2 s, -14.1 LUFS, true peak -1.4 dBFS, 56823751 bytes. Voice: Kokoro bm_george ("Para-veeon Ex"), tempo 1.22 + pause trim. ElevenLabs not used. Cover: cover.png (= frame 0).
Why trending: #FuryJoshua was the #1 X trend Worldwide, in the US and in the UK (~91.6K posts) at ~9:20 AM IST, with "Congratulations AJ", "Waited 10", Wilder, Usyk, Boxing also trending; X news carried "Drake places $900,000 bet on Tyson Fury" (Drake Curse chatter) and "Anthony Joshua defeats Tyson Fury by majority decision". Google Trends UK: Joshua/Fury searches (1,000+). Global audience: UK fighters, US/Canadian celebrity, streamed worldwide on Netflix.
Viral angle modelled: celebrity + big number + running meme ("Drake curse") -> hook "Drake bet $900,000 on Tyson Fury. Did the Drake curse strike again?"
Verdict: FACT - Drake's $900,000 bet on Fury lost; Joshua won by majority decision (116-112, 116-112, 114-114).

## Subscriber elements (10 Dec rule)
- Closing card shows AND says "Subscribe to PARAVION X" with a red YouTube-style SUBSCRIBE button graphic, plus "Follow PARAVION X for more".
- Mid-video pop-up at 42-52% (~24-29.7 s): "SUBSCRIBE · DAILY WORLD NEWS".
- yt_desc.txt: subscribe link on line 2 and again at the end ("Subscribe to PARAVION X for more").

## Text
X: x.txt (~258 weighted chars, no links). YouTube: yt_title.txt (93 chars incl. #FuryJoshua #Drake #shorts; curiosity gap, verdict not given) / yt_desc.txt / tags.txt (10). Category 17 Sports. Audience: Not made for kids.

## QA (news-video-retention-checklist)
Hook text opaque at t=0 PASS | motion+SFX <0.5 s PASS | spoken hook 12 words PASS | verdict early (house Fake-or-Fact format; DEVIATION), strongest fact (3 bets, 3 losses) last PASS | length 57.2 s (house 45-60 s; DEVIATION vs 45 s cap) | numbered promise "Three facts" + counter 1/3-3/3 PASS | headlines <=6 words PASS | captions 3-5 word chunks PASS | >=50% real rights-cleared photos PASS (Wikimedia CC, credited; archive/illustrative, no fight footage) | light/dark alternation (intro + end card light) PASS | mid CTA 42-52% PASS | end card spoken + on-screen yes/no, comment below, stay tuned, subscribe + follow PASS | source credit on every fact screen PASS | LUFS -14.1, peak -1.4 dBFS PASS. Whisper transcript of every VO segment matches script.
Fix during QA: verdict line "Drake's bet lost" was transcribed as "Drake's been lost" -> rewritten "Drake lost the bet", re-voiced and fully re-rendered.
## SEO check (youtube-short-upload-seo-check)
Not made for kids PASS (set in Buffer) | title starts with search phrase "Fury vs Joshua", names Drake + $900K PASS (93 chars, over the 60-char aim because of required hashtags) | desc order: search line, subscribe link, summary, sources, yes/no, subscribe line + link, channel line, credits, keywords, hashtags (#shorts last) PASS | 10 tags PASS | facts match sources.md PASS.
Respect: sport/pop-culture; no nationality, ethnicity or religion referenced; no mocking of either fighter; "Drake curse" framed as an internet joke in the description.
Files: sources.md, credits.txt, script.json, contact_sheet.png, render_short.py, voice_kokoro.py, tighten.py, get_photos.py (img/meta.json).

## Buffer (recorded after scheduling)
SCHEDULED in Buffer (connector user-Buffer, auto-schedule-with-heads-up, 12 Dec 9 AM IST run). X 6b1cc818e4127730e13db29a at Sat 12 Dec 1:00 PM IST (07:30Z). YouTube 6b1cc8276424bceeb2f78dd3 at Sat 12 Dec 1:00 PM IST (07:30Z). Both read back: scheduled, Buffer video asset 6b1cc809f4ef398d55b6c2e2 (uploaded from the raw GitHub mp4, 56,823,751 bytes, 57.2 s, 1080x1920), text matches x.txt / yt_desc.txt, YouTube type short, Not made for kids, category 17 Sports, public. No other PARAVION X posts were scheduled for 12 Dec, so day totals after this: X 1, YouTube 1.
Note: the 11 Dec Changi YouTube post 6b1bcb9953133fb5cc3dfaf1 is in ERROR in Buffer ("The daily posting limit for this channel has been reached"); left untouched.
