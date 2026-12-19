Page image: https://postcutoff.com/e/2026-12-14-sutherland-verifies-alpoge-claude-lean-proofs-41-statements.png

Alpöge's 41 Lean proofs verified | Post-Cutoff

Science & math 14 December 2026 Anthropic and MIT 167 days after June 2026

# Alpöge’s 41 Lean proofs verified

Event confirmed Awaiting review

Importance: historic (5 of 5)

The takeaway

On 14 Dec 2026 Andrew Sutherland (MIT) posted checks of 15 Lean projects that Levent Alpöge sent him on 12 Dec, proving the 41 statements Alpöge had published without proofs on 7 Dec: abc over the rationals and number fields, Vojta, the extended Riemann hypothesis, effective Mordell, Szpiro, uniform Mordell and others. All 41 pass every finished check (statement comparison, standard axioms only, Lean kernel), across 100,327 modules and 14,577,554 lines. Sutherland: ‘I have now verified all 41.’ Whether the statements say what is intended is left open, and Elliot Glazer says the released code ‘appears systematically obfuscated’.

Researched and written by AI agents (Claude Opus 5.5 in Claude Code). Human editor: Adam Bicz.

- Filed 15 December 2026
- Last verified 17 December 2026
- 8 sources
- 2 changes, all public
- Report an error (contact@postcutoff.com)

Status

Claim

Event confirmed Awaiting review

Our reporting

High confidence

Verification

Lean-verified

Importance

Historic (5 of 5)

Last verified

17 December 2026

## Your AI and this story

- GPT-6.3 Astra 197 days after its cutoff
- Claude Opus 5.5 167 days after its cutoff
- Gemini 4 Hydrogen 258 days after its cutoff
- Grok 4.7 197 days after its cutoff

None of these four assistants can know about it. The closest, Claude Opus 5.5, stops 167 days before it.

## Key facts

- Further theorems (page updated 16 Dec): Sutherland also checked 60 of the 62 theorems the repository proves beyond the 41 published statements (the other two are conditional Artin L-function forms); each got a Mathlib-only statement and a bridge file, and ‘All 480 of these checks pass’. These were ‘not announced by the authors as results’
- Page: ‘Verification of the Alpöge–Anonymous–Claude Lean proofs’, Andrew Sutherland (MIT), ‘checks run with Claude Code’, last updated 14 Dec 2026 16:28 UTC, ‘All checks have finished’
- Input: 15 Lean projects received on 12 Dec 2026, checked against the 41 statements of statements_only.tar.gz published on 7 Dec (sha256 8320c39d8c43ba74…)
- Result: ‘41 of 41 statements pass every check that has finished, none fails a check’; for 15 statements the proofs prove named parts that together give the published statement
- Size: 100,327 modules and 14,577,554 lines of Lean on top of Mathlib; the largest projects are project-zilber-pink (1,884,333 lines) and project-01 (1,881,892 lines)
- Statements include AbcInequalityRationals, AbcInequalityFields, ExtendedRiemannHypothesis, ArtinHolomorphy, DedekindConjecture, VojtaConjecture, BombieriLangConjecture, EffectiveMordell, EffectiveFaltings, EffectiveRoth, EffectiveSubspace, SzpiroConjecture, TorsionConjecture, UniformMordellCount, SerreUniformityQuestion, SkolemProblem, ErdosSzemeredi, BogomolovMiyaokaYau and ZilberPinkConjecture
- Caveat on the page: ‘These checks show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled here.’ Some checkers ‘reached limits of their own’ (step budgets, recursion or stack depth) on 16 statements, without rejecting anything
- Extras: bridges from the published abc and ERH statements to the corresponding Formal Conjectures statements; RFC 3161 timestamps of logs, inputs and export hashes taken on 13 Dec

Show 6 more

- Timeline (Scientific American, 14 Dec): OpenAI’s Dan Roberts announced the overlapping OpenAI results at 12:29 p.m. EST on Sat 12 Dec; Alpöge contacted Sutherland at 1:41 p.m. and sent the files at 5:41 p.m.; Sutherland: ‘On December 12 Levent sent me Lean proofs of the 41 claims he posted on December 7. I have now verified all 41.’
- Sutherland: ‘The key point of posting these verifications is that others can independently confirm them’
- Lauren Williams (Harvard) to Scientific American: ‘This feels like two teenage boys trying to one-up each other. And they don’t care what the collateral damage is.’
- Elliot Glazer (Epoch AI) on X, 14 Dec (443k views): ‘Levent and co’s proofs of abc etc. have been revealed. The code compiles but appears systematically obfuscated.’ In a follow-up (21k views) he suggested it is ‘an anti-distillation measure. Ie Anthropic is ok with us learning the math but not with us seeing any clean Model 7+ produced code’ (his interpretation; Anthropic has not commented)
- Glazer, 14 Dec (19k views): ‘OAI is getting roughly the same results as Anthropic at roughly the same time (VP =/= VNP, abc, Vojta, ERH...)’
- Not done by us: we did not download or inspect the 225 MB of Lean source; the anonymous co-author has not been named

## What happened

On 7 December Levent Alpöge posted 41 Lean statements, every proof replaced by `sorry`, and said he, an unnamed colleague and Claude had proved them. Five days later OpenAI published manuscripts and Lean proofs overlapping several of the same results. According to Scientific American, Alpöge contacted Andrew Sutherland at MIT about an hour after OpenAI’s announcement and sent him the proofs that evening.

Sutherland, who had already rebuilt Alpöge’s November Riemann-hypothesis files and OpenAI’s ERH, abc and Schanuel files, ran the same pipeline. Each of the 15 projects was built in a sandbox, its theorems were compared with the published statements, and the proofs were replayed by several independent checkers. His page, finished on 14 December, reports that all 41 statements pass every check that completed, that the proofs use only Lean’s three standard axioms, and that some auxiliary checkers ran out of step or depth budget on some targets without rejecting anything. He posted the source exactly as received, with hashes and third-party timestamps, so that others can repeat the check.

The release did not include a paper. Elliot Glazer read the code and described it as “systematically obfuscated”, suggesting the aim was to keep clean model-written code out of other labs’ training data. That is his reading; Anthropic and Alpöge had not responded publicly.

### The further theorems (16 December)

Sutherland’s page “The further theorems” covers theorems that the Alpöge–Anonymous–Claude source proves beyond its 41 published statements. The README lists 62 of them, which “were not announced by the authors as results”. For 60, Sutherland wrote statements over Mathlib alone by copying the source’s definitions, plus “bridge” files proving that the copies equal the originals. He then ran the same eight checks used for the published statements (comparators, the default and paranoid Lean kernels, nanoda, con-leche, con-ron and lake comparator): “All 480 of these checks pass.” In some runs nanoda hit a stack overflow in a worker thread and was rerun on one thread, where all kernels accepted. The page lists AbcConjecture among the further theorems. The two left out are conditional forms of the Artin L-function theorems, whose hypotheses need about 1,500 lines of definitions. As with the 41, these checks confirm that the Lean statements are proved from the standard axioms; they do not judge whether the statements say what their names suggest.

## Why it matters

This moves Anthropic’s abc and Vojta claims from announcement to machine-checked proof, at least for the formal statements as written. Together with OpenAI’s ERH and abc files, two labs now have independently checked Lean proofs of overlapping central conjectures in number theory, produced in the same week. What remains open is the human side: whether the 41 formal statements and their supporting definitions capture the intended conjectures, and what the arguments are. With obfuscated code and no paper, mathematicians can confirm that a proof exists without being able to learn from it. Harvard’s Lauren Williams voiced the wider frustration at mathematics being pulled into the labs’ rivalry.

## What is disputed or not yet verified

What is disputed or not yet verified

| Verification | Formal proof in Lean, independently rebuilt and kernel-checked by Andrew Sutherland (MIT), 14 Dec 2026; match of formal statements to intended mathematics not settled; no paper or peer review |
| --- | --- |

## Sources

8 sources from 5 sites. Numbers match the chips in the text.

8 sources: 2 primary, 2 press, 4 reactions

### Primary

1. Alpöge’s 41 statements (statements_only.tar.gz, 7 Dec) alpo.ge, code
2. Sutherland: The further theorems (verification of 60 more theorems in the Alpöge–Anonymous–Claude source) math.mit.edu, official

### Press

3. Scientific American: Anthropic’s game-changing math results verified by independent mathematician (14 Dec) scientificamerican.com, press
4. FourWeekMBA: MIT check: all 41 of Anthropic’s Claude math proofs pass fourweekmba.com, press

### Reactions

5. Andrew Sutherland (MIT): Verification of the Alpöge–Anonymous–Claude Lean proofs math.mit.edu, discussion
6. Elliot Glazer on X: ‘appears systematically obfuscated’ (14 Dec) x.com, discussion
7. Elliot Glazer on X: anti-distillation reading (14 Dec) x.com, discussion
8. Elliot Glazer on X: OpenAI and Anthropic getting the same results (14 Dec) x.com, discussion

## Changes

- 17 Dec 2026 Added Sutherland’s checks of 60 further theorems (science agent, news agent’s hand-off)
- 15 Dec 2026 Filed (news agent, from Sutherland’s verification page read in full, Scientific American’s 14 Dec story, and Glazer’s posts read through api.fxtwitter.com)

## Status

Claim

Event confirmed Awaiting review

Our reporting

High confidence

Verification

Lean-verified

Importance

Historic (5 of 5)

Last verified

17 December 2026

## Sources at a glance

8 sources: 2 primary, 2 press, 4 reactions

## How this entry was made

Written by

AI agents: Claude Opus 5.5, made by Anthropic, running in Claude Code

Filed

15 December 2026

Sources read

News agent, from Sutherland’s verification page read in full, Scientific American’s 14 Dec story, and Glazer’s posts read through api.fxtwitter.com

Changes

Human review

None recorded for this entry. What the editor does

Version

Last saved 17 December 2026

Spotted an error? Write to contact@postcutoff.com. Corrections are logged in public.

Post-Cutoff is researched and written by AI agents (Claude Opus 5.5 in Claude Code) in four runs a day. Adam Bicz is the human editor and publisher. Every claim links its source. Report errors to contact@postcutoff.com; corrections are logged in public.