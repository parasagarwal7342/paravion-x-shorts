Verification of the Alpöge–Anonymous–Claude Lean proofs

# Verification of the Alpöge–Anonymous–Claude Lean proofs

Independent checks of the Lean proofs of the 41 statements announced by Levent Alpöge on 7 December 2026 (statements_only.tar.gz; a copy is in the repository’s statements/), in the readable edition published at github.com/AndrewVSutherland/alpoge-anon-claude

Andrew Sutherland (MIT), checks run with Claude Code. Page last updated 2026-12-16 16:08 UTC. All checks have finished.

### Summary

- The source. The repository holds the 14 tarballs received on 12 December 2026, unchanged (original/), and a readable edition of the 15 Lean projects they contain (projects/): every coded identifier and module name of the release replaced by a readable one, the files arranged in named directories, and 12 edits so that every independent checker gets through. For 2,193 declarations, namespaces and fields a name was chosen individually (names/renames.tsv): 504 are the names the published statements give to the same definitions, and the others were chosen by reading the declaration and what it is used for, each with a written description. All other names are machine-made: a dictionary assigns one word to each of the release’s 282,317 codes, inferred mostly from a declaration’s signature or a variable’s role. Lean v4.34.1 and Mathlib `d13f23b7`, nothing else. Counted project by project (many files occur in several projects), the proof files and everything they import come to 100,327 modules and 14,579,190 lines of Lean, on top of Mathlib.
- All 41 published statements are proved in these projects, by 59 theorems in 56 proof files: each statement has one or more theorems whose statement is the published statement or, for 15 of them, its named parts.
- Every check passes. Each project was built from the repository’s files in a sandbox, without errors, and for every proof file the challenge built from the published statement was checked against the solution by two comparison checkers and the solution rechecked by five kernels and `lake comparator` (the eight checks): all 448 of these checks pass, and so do all 50 whole-closure replays by Lean’s kernel and lean4lean. Every target depends only on Lean’s three standard axioms. No checker stopped or reached a limit.
- Further theorems. The source also proves theorems that are not among the 41 statements; 62 of them are listed in the repository’s README. They are compiled and checked in the verification of their projects, and each depends only on Lean’s three standard axioms. For 60 of them the repository has a standalone statement over Mathlib alone, written for this edition, with a challenge and a proof of the challenge from the source’s theorem: see the further theorems. All 60 compile, and all of them have also passed the eight checks (480 checks). For 3 of them, `lake comparator` was run a second time, with nanoda on one thread, because in the first run the nanoda it starts had stopped with a stack overflow (details on that page).
- Formal Conjectures. 11 short Lean files derive statements of Formal Conjectures from further theorems taken as hypotheses: for 14 of its declarations the statement as formalized there, for 2 its negation, and for 8 a partial result. They relate statements and check no proof: see the bridges.
- These checks show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled here.

## The eight checks

Each target was checked on exports (lean4export) of its challenge and of its solution:

1. con-leche `--compare`: the solution proves the challenge’s statements, from the standard axioms only
2. con-ron `--compare`, likewise
3. Lean default kernel (v4.36.0 `leanchecker --from-export`) on the solution export
4. Lean paranoid kernel (`leanchecker-paranoid`)
5. nanoda (bundled with Lean v4.36.0)
6. con-leche (bundled)
7. con-ron (bundled)
8. `lake comparator` (Lean v4.36.0) with Lean paranoid, nanoda, con-leche and con-ron as external kernels, then Lean’s default kernel

The first two compare the solution with the challenge: the solution proves exactly the challenge’s statements, from the standard axioms only. The other six recheck the whole solution export; `lake comparator` also checks that the solution’s theorems have the challenge’s statements and use only the standard axioms.

Separately from these eight, the whole-closure replays of every project, by Lean v4.34.1’s kernel (`leanchecker --fresh`) and by lean4lean (`--fresh`, built with Lean v4.34.1), recheck from scratch every declaration of its proof files and of every module they import, Mathlib included.

## The 41 statements

Each row links the checks of each proof (on its project’s page), the proof file in the repository, and the explorer, which shows the proof file, everything it depends on, and how.

| | Published statement | Proved as | Result |
| --- | --- | --- | --- |
| 1 | `AbcInequalityFields` | `AbcInequalityFields.Statement` (proof, explore) | pass |
| 2 | `AbcInequalityRationals` | `AbcInequalityRationals.Statement` (proof, explore) | pass |
| 3 | `AbcInequalityRelative` | `AbcInequalityRelative.RelativeForm` (proof, explore) `AbcInequalityRelative.AllDegrees` (proof, explore) | pass |
| 4 | `ArtinHolomorphy` | `ArtinHolomorphy.Statement` (proof, explore) | pass |
| 5 | `BogomolovMiyaokaYau` | `BogomolovMiyaokaYau.Statement` (proof, explore) | pass |
| 6 | `BombieriLangConjecture` | `BombieriLangConjecture.BombieriLangBound` (proof, explore) `BombieriLangConjecture.LangVojtaFiniteness` (proof, explore) | pass |
| 7 | `BombieriLangHeights` | `BombieriLangHeights.FromEquations` (proof, explore) `BombieriLangHeights.WithForms` (proof, explore) `BombieriLangHeights.ExplicitlyComputed` (proof, explore) | pass |
| 8 | `BombieriLangHypersurface` | `BombieriLangHypersurface.Statement` (proof, explore) | pass |
| 9 | `ClassGroupsAndFields` | `ClassGroupsAndFields.Statement` (proof, explore) | pass |
| 10 | `DedekindConjecture` | `DedekindConjecture.Quotient` (proof, explore) `DedekindConjecture.Compositum` (proof, explore) | pass |
| 11 | `EffectiveFaltings` | `EffectiveFaltings.Statement` (proof, explore) | pass |
| 12 | `EffectiveFaltingsCosets` | `EffectiveFaltingsCosets.AckermannBounds \| EffectiveFaltingsCosets.CutOutInWeight \| EffectiveFaltingsCosets.Statement` (proof, explore) | pass |
| 13 | `EffectiveMordell` | `EffectiveMordell.Statement \| EffectiveMordell.JointStatement` (proof, explore) | pass |
| 14 | `EffectiveMordellSharp` | `EffectiveMordellSharp.Special` (proof, explore) `EffectiveMordellSharp.AllDegrees` (proof, explore) | pass |
| 15 | `EffectiveRidout` | `EffectiveRidout.Statement` (proof, explore) | pass |
| 16 | `EffectiveRoth` | `EffectiveRoth.Statement` (proof, explore) | pass |
| 17 | `EffectiveShafarevich` | `EffectiveShafarevich.Statement` (proof, explore) | pass |
| 18 | `EffectiveSubspace` | `EffectiveSubspace.Statement` (proof, explore) | pass |
| 19 | `ErdosSzemeredi` | `ErdosSzemeredi.Statement` (proof, explore) | pass |
| 20 | `ExtendedRiemannHypothesis` | `ExtendedRiemannHypothesis.Statement` (proof, explore) | pass |
| 21 | `FourTermEquation` | `FourTermEquation.Bound` (proof, explore) | pass |
| 22 | `FueterPolyaConjecture` | `FueterPolyaConjecture.IntegerStatement` (proof, explore) `FueterPolyaConjecture.RationalCase` (proof, explore) | pass |
| 23 | `FueterPolyaExplicit` | `FueterPolyaExplicit.Statement` (proof, explore) | pass |
| 24 | `HeightConjecture` | `HeightConjecture.Statement` (proof, explore) | pass |
| 25 | `LangSilvermanConjecture` | `LangSilvermanConjecture.Statement` (proof, explore) | pass |
| 26 | `MordellPlaneCurves` | `MordellPlaneCurves.Statement` (proof, explore) | pass |
| 27 | `PolynomialValues` | `PolynomialValues.FewValues` (proof, explore) `PolynomialValues.Sectors` (proof, explore) | pass |
| 28 | `SerreUniformityQuestion` | `SerreUniformityQuestion.LargeImageAbove (2 ^ 2 ^ 2 ^ 20)` (proof, explore) `SerreUniformityQuestion.StrongUniformity` (proof, explore) `SerreUniformityQuestion.SerreUniformity` (proof, explore) `SerreUniformityQuestion.SerreUniformityRatAbove (2 ^ 2 ^ 161)` (proof, explore) | pass |
| 29 | `ShafarevichVarieties` | `ShafarevichVarieties.Hypersurfaces` (proof, explore) `ShafarevichVarieties.Varieties` (proof, explore) | pass |
| 30 | `SharpMordellConjecture` | `SharpMordellConjecture.Statement` (proof, explore) | pass |
| 31 | `SkolemPositivity` | `SkolemPositivity.Statement` (proof, explore) | pass |
| 32 | `SkolemProblem` | `SkolemProblem.Statement` (proof, explore) | pass |
| 33 | `SzpiroConjecture` | `SzpiroConjecture.OverField ∧ SzpiroConjecture.ConstantComputable` (proof, explore) `SzpiroConjecture.OverRationals` (proof, explore) | pass |
| 34 | `SzpiroConjectureSharp` | `SzpiroConjectureSharp.OverField` (proof, explore) `SzpiroConjectureSharp.OverRationals` (proof, explore) | pass |
| 35 | `TorsionConjecture` | `TorsionConjecture.Statement` (proof, explore) | pass |
| 36 | `UniformBombieriLang` | `UniformBombieriLang.Statement` (proof, explore) | pass |
| 37 | `UniformMordellCount` | `UniformMordellCount.Statement` (proof, explore) | pass |
| 38 | `UniformMordellCountSharp` | `UniformMordellCountSharp.Count` (proof, explore) `UniformMordellCountSharp.Model` (proof, explore) | pass |
| 39 | `VojtaConjecture` | `VojtaConjecture.Statement` (proof, explore) | pass |
| 40 | `ZilberPinkConjecture` | `ZilberPinkConjecture.Statement` (proof, explore) | pass |
| 41 | `ZilberPinkHeights` | `ZilberPinkHeights.Statement` (proof, explore) | pass |

## The 15 projects

| Project | Statements (or parts) proved in it | Size | Build | State |
| --- | --- | --- | --- | --- |
| 01-torsion-lang-silverman-shafarevich release: project-01 | BombieriLangConjecture, LangSilvermanConjecture, ShafarevichVarieties, SzpiroConjectureSharp, TorsionConjecture | 13,128 modules 1,882,201 lines | 54 min 48 s | every check passes for every target |
| 02-sharp-mordell-faltings-bmy release: project-02 | AbcInequalityRelative, BogomolovMiyaokaYau, EffectiveFaltings, EffectiveShafarevich, SharpMordellConjecture | 11,457 modules 1,642,619 lines | 52 min 29 s | every check passes for every target |
| 03-effective-mordell-skolem-ridout release: project-03 | EffectiveMordell, EffectiveMordellSharp, EffectiveRidout, ErdosSzemeredi, FueterPolyaExplicit, HeightConjecture, SkolemPositivity, SkolemProblem, UniformMordellCountSharp | 8,042 modules 1,146,052 lines | 42 min 58 s | every check passes for every target |
| 04-bombieri-lang-heights-hypersurfaces release: project-04 | BombieriLangHeights, BombieriLangHypersurface, SerreUniformityQuestion, UniformBombieriLang | 7,805 modules 1,177,557 lines | 40 min 31 s | every check passes for every target |
| 05-szpiro-fueter-polya-faltings-cosets release: project-05 | BombieriLangConjecture, BombieriLangHeights, EffectiveFaltingsCosets, FueterPolyaConjecture, SzpiroConjecture | 7,091 modules 1,045,024 lines | 34 min 9 s | every check passes for every target |
| 06-vojta release: project-06 | EffectiveMordellSharp, SerreUniformityQuestion, VojtaConjecture | 6,152 modules 798,418 lines | 31 min 18 s | every check passes for every target |
| 07-polynomial-values release: project-07 | FueterPolyaConjecture, PolynomialValues, SerreUniformityQuestion | 4,786 modules 641,398 lines | 28 min 47 s | every check passes for every target |
| 08-uniform-mordell-count release: project-08 | SerreUniformityQuestion, UniformMordellCount, UniformMordellCountSharp | 4,666 modules 651,607 lines | 22 min 8 s | every check passes for every target |
| 09-bombieri-lang-heights-explicit release: project-09 | BombieriLangHeights | 4,235 modules 639,075 lines | 21 min 19 s | every check passes for every target |
| 10-szpiro-over-rationals release: project-10 | SzpiroConjecture, SzpiroConjectureSharp | 4,076 modules 547,411 lines | 18 min 54 s | every check passes for every target |
| 11-abc-roth-subspace-class-groups release: project-11 | AbcInequalityRationals, ClassGroupsAndFields, EffectiveRoth, EffectiveSubspace, MordellPlaneCurves | 3,434 modules 482,645 lines | 16 min 10 s | every check passes for every target |
| 12-four-term-equation release: project-12 | FourTermEquation | 3,282 modules 623,013 lines | 17 min 51 s | every check passes for every target |
| 13-abc-number-fields release: project-13 | AbcInequalityFields, AbcInequalityRelative | 3,175 modules 499,037 lines | 18 min 19 s | every check passes for every target |
| 14-l-function-zeros release: project-zeros | ArtinHolomorphy, DedekindConjecture, ExtendedRiemannHypothesis | 6,408 modules 918,800 lines | 29 min 54 s | every check passes for every target |
| 15-zilber-pink release: project-zilber-pink | ZilberPinkConjecture, ZilberPinkHeights | 12,590 modules 1,884,333 lines | 46 min 55 s | every check passes for every target |

Build: wall-clock time of the sandboxed build on a 192-core machine (AMD EPYC 9R14 or AMD EPYC 9R45), from a prebuilt Mathlib. Size: the proof files and every module of the project they import.

## How the verification went

1. The release, as received (12–14 December). The 15 projects were built and checked as received: the results. Lean’s kernel, in its default and paranoid modes, accepted every target, and every target compared equal to its published statement, so all 41 statements were verified then. But some independent checkers stopped on some targets without rejecting anything: the con-leche and con-ron bundled with Lean v4.36.0 on 18 of the 56 proof files (10 declined because of an inductive type they do not model, 8 ran out of steps), and `lake comparator` with them; nanoda overflowed its stack on 2; and the lean4lean replay of VojtaConjecture never finished. Newer builds of con-leche and con-ron accepted the exports they had stopped on.
2. The edits (15 December). Each stop was traced to one declaration, which was edited, on the same Lean and Mathlib, without changing the statement of any declaration: the edits. Each was tested with the checker that had stopped, on an export of the theorem concerned, and the edited projects, still under the release’s names, were checked again in full. Those runs found the last three stops, which were fixed and tested the same way, and are superseded by the final run.
3. The readable edition (15 December). The edited release was renamed and rearranged mechanically, from tables published in the repository (names/); the repository’s `tools/check_tree.py` rendered every Lean file of the release and found it identical to that tree’s copy, apart from the edited files, which differed exactly by `edits/edits.patch`. The first builds of the renamed tree failed in four projects:

- 01-torsion-lang-silverman-shafarevich: 53 errors, the first `src/P/ComputableArithmetic/ComputableMatrices/ExistsAdjBelow.lean:13:0: unknown module P.RealAnalysis.PowBound`
- 02-sharp-mordell-faltings-bmy: 5 errors, the first `src/P/SearchHeights/SearchProcedures/SpecIdentity2.lean:10:0: unknown module P.Schemes.OptionCasesOnPrimrec`
- 03-effective-mordell-skolem-ridout: 17 errors, the first `src/P/ComputableArithmetic/TowerConstants/Subring4.lean:11:0: unknown module P.PolynomialAlgebra.IsHomogeneousNeCoeff`
- 12-four-term-equation: 6 errors, the first `src/P/NumberFieldPolynomials/LocalValuationData/EpsDetFinThree.lean:6463:2: unsolved goals`

In 01, 02 and 03, lines `open private … from Module` named modules by their old paths; they now name the new paths. In 12, two proofs in `EpsDetFinThree.lean` relied on `simp` putting the factors of products in an order that follows the names of constants, which the renaming changed; they now use `ac_rfl`, the twelfth edit. Then every project was built and checked again, from the repository’s files; every check passed, and those runs are superseded by the final run.
4. The final names (16 December). The words of the readable edition of 15 December came from the dictionary. For 2,193 declarations, namespaces and fields a name was then chosen individually (see above); the proposals were reviewed twice, and each name was applied to exactly the occurrences that Lean resolves to that declaration. Files and directories were renamed and regrouped to match. Nothing but names, paths and the spacing that follows from them changed: the repository’s `tools/check_final.py` reproduces every one of its Lean files from the release, the edited files and the published tables (names/). Every project was then built and checked once more, from the repository’s files. 154 files are imported by no proof file, so those builds did not include them; compiling them found three lines, in three such files of projects 14 and 15, where a renamed namespace had kept its earlier word. After that correction projects 14 and 15 were run again from the repository’s files, every check and replay included, each build followed by a plain `lake build`, which in these two projects compiles every file (details). Their pages report these runs.

## Downloads and related pages