# Sources: 500 papers report random numbers as data (seed 42), Fake or Fact Short, 12 Dec 2026 (3 PM IST run)

Verdict: FACT (the matches are real and reproducible), intent UNPROVEN (stated by Blacklight itself). Verdict is stable: it rests on published, checkable data, not on a developing event.

## Trend evidence (scanned ~3:20-3:40 PM IST, 12 Dec 2026)
- X News (Science) trending story "Hundreds of Scientific Papers Use Random Numbers as Real Data" (updated 12 Dec 09:12 UTC = 2:42 PM IST).
- X post count for the topic jumped from single digits a day to 377 posts on 11 Dec and 175 more by 3:20 PM IST on 12 Dec (x get_posts_counts_recent).
- Viral X explainers: @JeremyNguyenPhD ("20 papers in Nature use 'measured data' that turns out to be randomly generated numbers!"), @Gabe__MD ("Peer review is now being peer reviewed"), @BlacklightSci thread (10 Dec).
- Spread to Lemmy/Mastodon science communities, daily.dev (dev audience), and YouTube explainers (e.g. Wondercast, 11 Dec).
- Why it hooks: shocking number (500 papers, 1 in 10^200 odds), a meme-able clue (seed 42 = Hitchhiker's Guide joke), "can you trust science?" debate, and a myth-vs-fact twist (match proves origin, not intent).
- Other candidates rejected: Milwaukee Islamic center shooting (tragedy/religion, skip), Serbia explosives-factory blasts (disaster, developing), Fury/Joshua and GPT-6.3 Astra (already covered today), Sean Penn tax claim (partisan), Google AI math proof (similar to 30 Nov Riemann AI Short).

## Claims and sources (2+ independent each)
1. Blacklight scanned source data of over a million papers and lists 500 where numbers presented as measured data match common RNG outputs, with no statement they were simulated; none had notices/retractions on Crossref.
   - Blacklight, "Hundreds of papers report randomly generated numbers as data", 10 Dec 2026: https://blacklight.science/posts/papers-report-rng-data
   - Dan Elton, Metascience Observatory (independent researcher), "Detecting random number generator usage in scientific datasets", 10 Dec 2026: https://moreisdifferent.blog/p/detecting-random-number-generator ("Blacklight ... has announced an initial tranche of 500 papers from Europe PMC believed to have unreported RNG usage")
   - daily.dev summary, 12 Dec 2026: https://daily.dev/posts/hundreds-of-papers-report-randomly-generated-numbers-as-data-sblk3qije
2. A 2026 PLOS One paper (doi:10.1371/journal.pone.0344573) shows oxygen uptake for 15 runners whose deposited values equal 3.58 + 0.25*np.random.randn(15) with seed 42, to 14 decimal places; Blacklight puts chance odds at ~1 in 10^200.
   - Blacklight post (above) and @BlacklightSci thread: https://threadreaderapp.com/thread/2131172367703605258.html
   - INDEPENDENTLY VERIFIED by PARAVION X: downloaded the public deposit Zenodo 17702665 ("Assessing Lactate Stability at the Minimum Lactate Steady State Velocity in Trained Middle-Distance Runners", file MLSS-Full Data.xlsx) and re-ran NumPy seed 42: all 15 values match exactly (diff < 1e-12). https://zenodo.org/records/17702665
   - Runners wording: Zenodo title says "trained middle-distance runners"; Blacklight says "15 athletes" in a "3000 m time trial".
3. A 2021 Nature paper (Hoijman et al., Nature 590, 618-623) has 78 "direction angles" behind Fig. 2h that equal MATLAB's default randn (x30, rounded to 4 decimals).
   - Blacklight post and thread (above); daily.dev summary ("a 2021 Nature paper's 78 angles match MATLAB's default normal generator").
   - Video names no authors; only "a 2021 Nature paper".
4. Dan Elton screened ~8 million open-access papers (Europe PMC) and reported 419 papers with top-level findings; open-sourced code.
   - Elton blog (above); @Gabe__MD summary on X (https://x.com/Gabe__MD/status/2131463459418025984); Wondercast video transcript.
5. Blacklight: share of papers with RNG data "has doubled in the last year, likely the result of AI tools"; estimates true rate >1% of empirical papers. Labelled in video as "Blacklight says" (their estimate, not independently confirmed).
   - Blacklight post; @Gabe__MD summary.
6. Intent unproven: Blacklight "make[s] no claims about intent. Some may be placeholders that were never replaced, or simulations whose description was left out."
   - Blacklight post; Jeremy Nguyen on X ("not necessarily fraud: it could well be honest mistakes"); daily.dev.
7. Seed 42 is a common tutorial seed / Hitchhiker's Guide joke (on-screen "seed 42 clue" only).
   - Elton blog; Jeremy Nguyen X post.

## Dropped / not used
- X News summary claim of a "Frontiers in Nuclear Medicine retraction on December 11": Elton says Frontiers emailed a retraction decision on 24 Nov; date unconfirmed, so not used.
- Exact per-journal counts (e.g. Nature Communications ~168): only in secondary posts / parsed from Blacklight's table; not used in video.
- No paper is called "fraud"; no authors named.
