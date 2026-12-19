Page image: https://i0.wp.com/fourweekmba.com/wp-content/uploads/2026/12/chart_w7347_mit_alpoge_41of41_1215-1.png?fit=1200%2C1200&ssl=1

MIT Check: All 41 of Anthropic's Claude Math Proofs Pass - FourWeekMBA

# MIT Check: All 41 of Anthropic’s Claude Math Proofs Pass

AI Business Brief / By Gennaro Cuofano / December 15, 2026 

An MIT mathematician has checked the computer proofs behind the 41 claims of Anthropic mathematician Levent Alpöge, and all 41 pass. Andrew Sutherland says on his verification page that for every target the proof depends only on Lean’s three standard axioms and Lean’s kernel accepts it.

Six days earlier the same 41 statements had no proofs anyone could check: we counted 0 of 41 on 8 December. Sutherland adds a caveat: the checks “show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled here.”

Alpöge, an Anthropic employee, found the results using an internal version of Claude with another anonymous human researcher, Scientific American reported. Our Anthropic stock page tracks the company behind the model.

Business Pill · The Cost of Checking

An evergreen Business Engineer explainer on what it costs to verify a claim. It teaches the general idea only and does not discuss Anthropic, Alpöge or these proofs.

The key insight: MIT mathematician Andrew Sutherland says all 41 statements Levent Alpöge published on 7 December now have Lean proofs that pass every finished check, across 15 projects and 14,577,554 lines; on 8 December we counted 0 of 41 checkable. Sutherland notes the checks do not settle whether the statements say what is intended.

## What Sutherland Checked

“On December 12 Levent sent me Lean proofs of the 41 claims he posted on December 7,” Sutherland told Scientific American. “I have now verified all 41.”

His page lists 15 Lean projects, received on 12 December, that together come to 100,327 modules and 14,577,554 lines of Lean, on top of Mathlib. The source arrived as 14 tarballs of 225 MB, which he posted unchanged.

Each project was built in a sandbox, its theorems compared with the published statements and rechecked by several independent proof checkers, the page says. The checks were run with Claude Code, and the logs and inputs carry RFC 3161 timestamps taken on 13 December.

The 41 statements include the abc inequality, Artin holomorphy, Bogomolov-Miyaoka-Yau, the Bombieri-Lang conjecture, the Extended Riemann Hypothesis, Vojta’s conjecture, Zilber-Pink and the Skolem problem. Our abc explainer covers why the first one matters.

The 15 Lean projects Sutherland checked range from about 0.48 million to 1.88 million lines; together they total 14,577,554 lines across 100,327 modules.

## The Numbers

That is about 355,550 lines of Lean per statement on average, by our arithmetic. The proofs are roughly 2,000 times the 7,424 lines of statements we counted on 8 December.

They are also about 3.2 times the roughly 4.5 million lines in the anonymous singularities proof sent to Bhargav Bhatt and János Kollár, by our arithmetic.

All 41 show “pass”. On 15 of them, by our count of his table, at least one checker reached a limit of its own, such as a step budget or recursion depth, without rejecting anything. Six of the 15 projects pass every check for every target.

## What Kernel-Checked Means

Lean is a programming language built to check a proof’s correctness automatically. Its kernel is the small core that accepts or rejects every step, so a kernel pass means no step of the proof was rejected.

That is not the same as proving the intended mathematics. The checks confirm the proofs match the statements as written in Lean; whether those formal statements capture what mathematicians mean by abc or Riemann is the question Sutherland leaves open.

He has started to close that gap for two of them. A separate bridges page shows the published abc and Extended Riemann statements imply the versions in Formal Conjectures, a public library of formal statements. “A bridge relates statements. It is not a check of any proof,” it says.

## The Rivalry Around It

The proofs have already led to a public clash between Anthropic and OpenAI, Scientific American reported. OpenAI employee Dan Roberts announced on 12 December that his company’s math team had released results overlapping several of Alpöge’s claims; the same day OpenAI added twelve mathematics manuscripts to its public repository, including papers on abc and the extended Riemann hypothesis, we reported.

“The key point of posting these verifications is that others can independently confirm them,” Sutherland said. Harvard mathematician Lauren Williams was blunter about the contest: “This feels like two teenage boys trying to one-up each other.”

## The Structural Read

As we read it, and this is our interpretation: the bottleneck in AI mathematics has moved from producing proofs to checking that the formal statements mean what people think, which is exactly the part Sutherland says is not settled.

## Three Implications

FOR ANTHROPIC An outside mathematician has now confirmed that Lean accepts proofs of all 41 statements its employee claimed with Claude’s help.

FOR OPENAI Its overlapping claims now sit beside a set that has passed an independent Lean check, in a contest Scientific American describes as a public clash.

FOR MATHEMATICIANS The open question is whether the formal statements match the intended theorems; Sutherland’s bridges cover two of the 41 so far.

## What Is Not Established

Sutherland’s page does not say whether the 41 formal statements match the intended theorems, and it does not cover human review of the mathematics. The anonymous co-author is not named.

The proofs were checked as received; how they were produced, and how much of the work Claude did, is described only in Alpöge’s and Scientific American’s accounts.

## The Bottom Line

In six days Alpöge’s 41 claims went from statements with no checkable proofs to 41 of 41 passing an MIT mathematician’s Lean checks, across 14.6 million lines. What the checks do not settle, Sutherland says, is whether the statements say what is intended.

98,000+ executives read Business Engineer for the AI strategy frameworks cited by ChatGPT, Claude, and Perplexity.

A note on sourcing. The check results, project sizes and Sutherland’s caveat are from his MIT verification page, last updated 14 December 2026; his quotes and the account of the rivalry are from Scientific American. The per-statement average, the size ratios and the count of 15 statements where a checker reached a limit are FourWeekMBA’s arithmetic from that page.

Sources: Andrew Sutherland (MIT), “Verification of the Alpöge–Anonymous–Claude Lean proofs”, last updated 14 December 2026 · Andrew Sutherland (MIT), “Bridges to Formal Conjectures statements”, 14 December 2026 · Scientific American, “Anthropic’s game-changing math results verified by independent mathematician”, 14 December 2026 · FourWeekMBA, “Anthropic’s Alpöge Claims abc Proof: 41 Lean Files, 0 Proofs”, 8 December 2026

### About The Author

#### Gennaro Cuofano

Gennaro Cuofano is a CRO and tech executive who has worked in AI since late 2015, starting with bringing NLP, natural-language generation, voice and chatbot products to the marketing industry. His background is in law and finance: he holds a Master's degree in Law and an International MBA with an emphasis on corporate finance (LUISS Business School and the University of San Diego, 2012), and worked as a financial analyst at a real-estate investment firm in San Diego and as an assistant controller. His work focuses on business model strategy, business engineering and, more broadly, structural analysis: how companies make money, read from their own filings. He created FourWeekMBA and leads research there and at The Business Engineer, his newsletter on AI and business strategy, with over 95,000 subscribers and more than 1,000 published analyses. His writing has also appeared on Entrepreneur (for example, How to Digitize a Family Business in Europe) and HackerNoon. Find him on LinkedIn and Substack. See how we source.

Book a talk → Sponsor the newsletter → Contact → (admin@fourweekmba.com)

© 2026 FourWeekMBA. Business analysis, not investment advice.

Copyright © 2026 FourWeekMBA