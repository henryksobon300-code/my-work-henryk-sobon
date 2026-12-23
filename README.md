# Henryk Soboń — Independent Research & Technical Contributions

<img src="Screenshot_20261008-214406~2.jpg" alt="Portrait of Henryk Soboń" width="225" align="right">

**Quantum error correction · qLDPC codes · formal verification · reproducible computational research**

I created MathemaSpace for computational research in quantum error correction, formal verification and scientific software. I develop the research tools, direct the work and submit results for external review. I use GPT extensively for mathematical reasoning, code and writing. The research software remains private. Individual records link to proofs, data, public verification code and independent reviews where available.

The portfolio links to accepted contributions, external uses, reproducible experiments and pending research. [About MathemaSpace and its public research evidence](https://henryksobon300-code.github.io/my-work-henryk-sobon/#framework).

[ORCID iD: 0009-0007-3910-8480](https://orcid.org/0009-0007-3910-8480) · **[Working papers and version history](research/papers/)** · [Research website](https://henryksobon300-code.github.io/my-work-henryk-sobon/) · [Uses and references](https://henryksobon300-code.github.io/my-work-henryk-sobon/#impact) · **[Website projects & public discussions](https://henryksobon300-code.github.io/my-work-henryk-sobon/projects.html)** · [Full GitHub source register](research/RESULTS_INDEX.md) · **[Publication status and missing proof packages](research/PUBLICATION_STATUS.md)** · [Evidence and status register](RESEARCH_STATUS.md) · [Experimental research catalogue](research/EXPERIMENTAL_RESEARCH_INDEX.md) · [External review record](research/EXTERNAL_REVIEW.md) · [Evidence and presentation standard](research/PORTFOLIO_REVIEW_STANDARD.md)

## Merged pull requests authored by me

### 1. qLDPC Challenge — CSS row-space intersection diagnostic

- **Merged 4 October 2026** — [unitaryfoundation/qldpc-challenge PR #2740](https://github.com/unitaryfoundation/qldpc-challenge/pull/2740)
- Added a computed GF(2) row-space intersection dimension diagnostic with regression tests to the trusted verifier.
- `dim(row(H_X) ∩ row(H_Z)) = rank(H_X) + rank(H_Z) − rank([H_X; H_Z])`.
- The identity is established mathematics; the contribution was its integration and verification in this codebase. [Read case study](research/CASE_QEC_INTERSECTION.md).

### 2. qcode-discovery — exact-distance status transfer, Campaign 4

- **Merged 23 October 2026** — [qiskit-community/qcode-discovery PR #11](https://github.com/qiskit-community/qcode-discovery/pull/11)
- Certified five records as permutation-equivalent to an already exact `[[288,12,12]]` representative using explicit qubit maps, exact row-space checks and a replay verifier.
- The audit covered 39 records in 29 equivalence classes. The change transfers exactness; it does not claim a newly discovered quantum code. [Read case study](research/CASE_QCODE_CAMPAIGN4.md).

### 3. qLDPC Challenge — n=180 exact-distance research note

- **Merged 18 November 2026** — [unitaryfoundation/qldpc-challenge PR #5336](https://github.com/unitaryfoundation/qldpc-challenge/pull/5336).
- Merged a preliminary research note on two existing 180-qubit CSS codes and computational evidence related to their distance.
- **Research note accepted; exact distance 14 is not thereby certified.** The PR explicitly leaves the official distance-confidence values unchanged.

### 4. qLDPC Challenge — weight-72 logical witness submission

- **PR merged 18 November 2026** — [unitaryfoundation/qldpc-challenge PR #5591](https://github.com/unitaryfoundation/qldpc-challenge/pull/5591).
- Vincent Russo [independently checked](https://github.com/unitaryfoundation/qldpc-challenge/pull/5591#issuecomment-6979095564) the new nontrivial weight-72 Z logical witness: zero X syndrome and outside the Z stabilizer row space, establishing an **upper bound d ≤ 72** for the existing 684-qubit code.
- The initial merged PR did not itself change the existing catalog record; the follow-up revision below was subsequently merged.

### 5. qLDPC Challenge — adopted 684-qubit distance upper-bound revision

- **Merged 19 November 2026** — [unitaryfoundation/qldpc-challenge PR #6789](https://github.com/unitaryfoundation/qldpc-challenge/pull/6789).
- Revised the existing 684-qubit CSS catalog entry from the recorded distance upper bound 75 to **72**, using the independently checked nontrivial weight-72 Z logical witness. Preserved the original construction and X-side witness.
- **This establishes only `d ≤ 72`, not exact distance 72.** PR #5591 documents the earlier witness submission; PR #6789 is its correctly formatted catalog revision, not a separate mathematical discovery.

### 6. ABS Tools — weak-value map shutdown fix

- **Merged 7 Dec 2026** — [Original PR](https://github.com/abstools/abstools/pull/483).
- Corrected cleared weak references in observer snapshots and stale queue cleanup. The initial fix passed five regression tests and 30 local runs of the unchanged 1000-COG test with clean exits. The final merged revision also preserves explicitly stored null values, following maintainer feedback, and adds two further regression tests.
- **8 December 2026:** Rudolf Schlatte publicly [thanked me for my contributions](https://github.com/abstools/abstools/pull/483#issuecomment-7511681645). This is maintainer acknowledgment, not an additional merged PR.

### 7. Iraqi Arabic NLP Toolkit — missing-text regression coverage

- **Merged 1 Dec 2026** — [Original PR](https://github.com/hussainhade12345-max/Iraqi-Arabic-NLP-Toolkit-IANLP-/pull/9).
- Reported a missing-text dataset splitting bug; the maintainer applied the algorithm fix separately. My merged PR adds 11 regression cases and documentation; 53 local tests passed. [Original bug report](https://github.com/hussainhade12345-max/Iraqi-Arabic-NLP-Toolkit-IANLP-/issues/7).

### 8. qLDPC Challenge — multi-level structural census of minimum-weight CSS logical operators

- **Merged 15 December 2026 by Mathys Rennela** — [author PR #9545](https://github.com/unitaryfoundation/qldpc-challenge/pull/9545) · [six merged research files](https://github.com/unitaryfoundation/qldpc-challenge/pull/9545/files) · [related completed research issue #7903](https://github.com/unitaryfoundation/qldpc-challenge/issues/7903).
- Integrated exact minimum-support enumeration, validated geometric automorphisms, logical quotient-orbit and multiplicity analysis, and cross-sector pairing. For the [[144,12,12]] code, the PR reports 1,884 minimum supports, 30 geometric orbits, 9 logical orbits and 246 distinct logical cosets per sector. Its documented verification includes 500 randomized sector comparisons, four public codes and negative controls. Mathys Rennela merged six research files into main on 15 December 2026. The existing verifier is unchanged; no new theorem, scientific priority or new distance algorithm is claimed.

## Independently confirmed findings and maintainer actions

### NetworkX — extreme-float regression adopted in merged PR

- **Merged 13 December 2026** — [NetworkX PR #8979](https://github.com/networkx/networkx/pull/8979), authored by @Roshanraj2580, approved and merged by Ross Barnowski after Dan Schult's approval on 10 December.
- [My minimal reproducer](https://github.com/networkx/networkx/pull/8979#issuecomment-7143906292) demonstrated floating-point cancellation for two edges of weight −1e308. The [PR author explicitly acknowledged and corrected the regression](https://github.com/networkx/networkx/pull/8979#issuecomment-7184429671), adding negative and positive extreme-weight [regression tests](https://github.com/networkx/networkx/pull/8979/files).
- **Accepted regression contribution, not an additional author PR.** The broader local candidate remains separate.

### External prior-art reference — Campaign 7 distance bounds

- Carlos Toledo's [public prior-art register](https://github.com/carlostoledo1891/cert-machine/blob/main/corpus/qldpc-c447/prior-art.tsv#L5) references my published upper bounds. This is not evidence of method adoption or peer-reviewed publication. [Research report](https://carlostoledo.co/reports/qldpc-c447.html).

### ABS Tools — await conjunction normalization

- [My proposal #481](https://github.com/abstools/abstools/pull/481) closed without merge; the maintainer thanked me for my contribution and merged [an alternative #486](https://github.com/abstools/abstools/pull/486). [Issue #330](https://github.com/abstools/abstools/issues/330) closed as completed.

### HWMCC’25 — Piccolo ADD safety certificate

- **Independently confirmed 3 December 2026 (private technical correspondence).** An inductive safety witness for HWMCC’25 benchmark ILA_Piccolo_ADD_problem.btor2 was independently confirmed correct for the original BTOR2 model on 3 December 2026 (private technical correspondence). The author-side record reports five successful Cerbtora/Bitwuzla checks and rejection of a deliberately corrupted witness. This establishes safety for that instance under its original constraints, not general solver performance or an official competition result. Public witness files and external replay details have not been located in this repository.
- [Website evidence status](https://henryksobon300-code.github.io/my-work-henryk-sobon/projects.html#piccolo-add). Private correspondence is not reproduced.

### Four duplicate qLDPC code clusters

- [My issue #2643](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643) provided explicit qubit permutations and row-space comparisons.
- Vincent Russo independently verified the four matches and [credited me in his research note](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/fieldnotes/2026-10-03-four-duplicate-pairs-by-permutation.md). He documented the “One code, one entry” rule and added a [checker and tests in PR #2701](https://github.com/unitaryfoundation/qldpc-challenge/pull/2701).
- Russo’s [PR #2702](https://github.com/unitaryfoundation/qldpc-challenge/pull/2702) removed four duplicates. The project merged both of his changes on 3 October 2026. [Read case study](research/CASE_QEC_FOUR_CLUSTERS.md) · [Use in the project](https://henryksobon300-code.github.io/my-work-henryk-sobon/#vincent-russo).

### Two further duplicate CSS catalogue pairs

- [My issue #5592](https://github.com/unitaryfoundation/qldpc-challenge/issues/5592) supplied explicit qubit permutations for the [[10,2,3]] and [[12,2,4]] pairs. Both X and Z stabilizer row spaces matched.
- **Adopted 19 November 2026** — Mathys Rennela's [merged PR #6296](https://github.com/unitaryfoundation/qldpc-challenge/pull/6296) recorded the two permutations in the project audit and removed the redundant entries. [Pinned inputs and standalone replay](research/qldpc-css-equivalences/). This is a maintainer-authored correction using my reported results, not an additional author PR.

### Two bit-vector CHC benchmark verdicts

- [My issue #1](https://github.com/aaronbembenek/binary-chc-problems/issues/1) supplied exact UNSAT certificates for `demo/06` O0 and O2 with an independent checker and a corrupted negative control.
- The project maintainer confirmed both UNSAT results, updated the expected-results table and closed the issue in October 2026.
- This establishes the verdicts for two exact test instances, not a general solver.

## Current software contributions (7 December 2026)

- **[SciPy PR #26747](https://github.com/scipy/scipy/pull/26747)** — prevention of integer overflow in graph Laplacian calculations; **open draft, not merged**. A [8 December source-level before/after regression replay](research/scipy-26549/PR26747_SOURCE_REPLAY_20261208.md) reports 49 failures and 27 passes on the baseline selection versus 76 passes after the fix, and 1,202 passing local module tests using the exact PR source in an installed SciPy runtime. This is not a full build or upstream CI result. Full upstream build, human review and acceptance remain outstanding.
- **[PauLie issue #73](https://github.com/QPauLie/PauLie/issues/73)** and **[SymPy issue #30430](https://github.com/sympy/sympy/issues/30430)** — additional candidate fixes pending integration and verification; no merged contributions claimed.

These are intentionally separate from the eight merged author PRs listed above. Private research bundles are not published here.

## Working papers open for review

[Research questions and version history](research/papers/) · 22 December 2026 · Independent assessment pending

### Kemeny’s constant on graphs of diameter two

[Read the preprint](research/kemeny/Kemeny_All_Orders.pdf) · [Version 1.0 on Zenodo](https://doi.org/10.5281/zenodo.25515577) · [Explore the two graphs on nine vertices](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/) · [KeMaD-2 calculator](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#calculator) · [Verification files](research/kemeny/)

For a fixed number of vertices and diameter exactly two, which graphs maximize the expected time for a simple random walk to reach a target drawn from stationarity? I propose a classification for every order from three onwards. Two distinct graphs tie at order five and another two at order nine. This computer-assisted preprint awaits independent review.

[Check the resistance bound](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#resistance) · [Compare clique sizes](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#windmills) · [Inspect a degree certificate](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#certificate) · [Reproduce the calculations](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#checks)

### MathemaSpace · Three working papers with interactive examples

- **[An optimal pair covering on 47 points and exact halvings of a 94-point design](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/covering-47/)** · [Test the covering](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/covering-47/#example) · [PDF](research/covering-47/MathemaSpace_C47.pdf)
- **[Loss of identifiability with fixed sensors](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/fixed-sensors/)** · [Compare two systems](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/fixed-sensors/#example) · [PDF](research/fixed-sensors/MathemaSpace_Fixed_sensors.pdf)
- **[A sharp bound on input interactions in polynomial dynamics](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/input-interactions/)** · [Try the bound](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/input-interactions/#example) · [PDF](research/input-interactions/MathemaSpace_ODE.pdf)

### Sharp second-order risk for pooled least squares with repeated projection DPPs

[Interactive two-point test](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#comparison) · [Risk expansion](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#risk) · [Finite lower bound](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#certificate) · [Code and 11 outputs](research/repeated-dpp/) · [Discussion · #7](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/7)

One threshold gives probability 1 for a projection DPP and 3/4 for independent draws. Another reverses their order. A separate calculation in dimension 18 shows why the spherical benchmark can underestimate the risk of a pooled fit. The public record contains selected results and their checks.

### Pairwise erasure interactions in quantum codes

[Current manuscript · 15 pages](research/papers/Erasure_pairs.pdf) · [Archived draft · 9 pages](research/papers/archive/CSS_dimension_spectrum_2026-12-19.pdf) · [Reading guide and manuscript · 21 pages](research/Erasure_pairs_portfolio.pdf)

Which residual dimensions fit the same signed graph of erasure interactions? The expanded manuscript also counts pairs of erasures by their effect on the logical information.

- [Dimension spectrum and proof · #4](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/4) · [Six-field verifier](research/css-erasure-interaction/verify_independent.mjs) · [Earlier CSS discussion · #3](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/3)
- [Pair histograms and toric counting · #6](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/6) · [QEC Challenge proposal #12684](https://github.com/unitaryfoundation/qldpc-challenge/issues/12684) · [Implementation and tests](research/conditional-pair-loss/) · [Earlier CSS note](research/css-erasure-interaction/README.md) · [Binary verifier](research/css-erasure-interaction/verify.cjs)

### Covariance limits in volume-sampled least squares

[Working paper · 12 pages](research/volume-sampling/Volume_sampling_covariance_limits.pdf) · [Discussion · #5](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/5) · [Reproduce both checks](research/volume-sampling/) · [Earlier note · 8 pages](research/volume-sampling/Volume_sampling_note_v2.pdf)

How far can covariance move under an arbitrarily small change to the design? Theorem 8 gives a complete range for rotations around a doubled coordinate basis. The earlier note also studies effective resistance in random graphs.

## Ongoing external review

- The [n=180 CSS research note — PR #5336](https://github.com/unitaryfoundation/qldpc-challenge/pull/5336) was **merged 18 Nov 2026**, without adopting an exact-distance assertion. Details are listed above under merged author PRs. No private MathemaSpace code was included.

- [CHC-COMP: eight quic3 SAT models — issue #11](https://github.com/chc-comp/chc-comp26-benchmarks/issues/11): **open**, with author-side validation and negative controls; awaiting external adoption.
- [Additional CHC-COMP and VMT models](RESEARCH_STATUS.md): submitted for review; no organizer certification claimed.
- [SYNTCOMP parity witness](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/1): independently checkable author-side evidence, without claiming a competition result.

## Other public research records — distinct verification states

The following research outputs have **different** verification states. In particular, an exact-distance certificate has now been formally merged by its original code author, whereas other mathematical and software investigations still await external review. Do not count third-party PRs as PRs I authored.

- **Quantum code `[[1000,406,6]]` — independently checked exact-distance proof; formal certificate merged.** [Proof argument](research/qldpc-1000-406-d6/PROOF.md) · [public verifier ZIP](MathemaSpace_D6_PUBLIC.zip) · [original code PR #3863](https://github.com/unitaryfoundation/qldpc-challenge/pull/3863). The exact-distance proof supplied by Henryk Soboń was independently verified and formalized in Lean by @hirobumii, the original code and weight-six witness author. His [formal distance-6 certificate was merged in PR #4226](https://github.com/unitaryfoundation/qldpc-challenge/pull/4226) on 30 October 2026.
- **SciPy graph Laplacian integer overflow.** [Original issue #26549](https://github.com/scipy/scipy/issues/26549) · [proposed patch](research/scipy-26549/laplacian_dtype_promotion.patch). Local tests are reported; upstream acceptance and full SciPy CI are not established.
- **BLR determinant positivity — 26 candidate infinite families.** [Public proofs, finite certificates and independent checker](research/blr-positivity-26-families/). This is a proposed partial result that requires external mathematical review. It does not solve the full conjecture or imply the Riemann hypothesis.

**Additional public artifacts:** [Campaign 7 bounds](research/qcode-distance-bounds/index.html) and [980-qubit candidate](research/qldpc-980-low-noise/index.html) have public replay packages; independent review remains pending.

**Recorded results awaiting full public evidence:** a proposed Array-Generator fix, a local NetworkX experiment and an unreviewed BLR extension are tracked in the [publication-status register](research/PUBLICATION_STATUS.md). **Any remaining items are not additional upstream-accepted results.** Their complete proof packages are not yet hosted here.

Other finite experiments, unsuccessful approaches and unresolved claims remain in the [experimental research register](research/EXPERIMENTAL_RESEARCH_INDEX.md). The website is organized around results and their verification rather than how they were discovered.

## Research practice

I distinguish: **(1)** code merged into a third-party repository, **(2)** findings independently confirmed and acted on by maintainers, **(3)** reproducible author-side calculations and certificates, and **(4)** hypotheses or prototypes still requiring validation.

For technical details, rejected proposals, known limitations and the current status of outstanding reports, see the [evidence register](RESEARCH_STATUS.md). The [curated public outcomes index](research/RESULTS_INDEX.md) collects substantive accepted results, outstanding validation requests and selected experiments. Superseded and rejected attempts are not advertised as discoveries. The [external review summary](research/EXTERNAL_REVIEW.md) links publicly inspectable review; private emails are not published.

*Portfolio documentation updated: 15 December 2026 (eight author PR merges recorded). A distance upper bound is not an exact-distance certificate.*

## Citation and archival records

[How to cite this portfolio](CITATION.cff) · [Licensing scope](LICENSE) · [Versioned research and archival procedure](research/ARCHIVING.md). Individual works have separate citation records. No journal acceptance or DOI is implied by a GitHub record.
