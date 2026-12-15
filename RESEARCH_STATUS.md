# Research contributions — evidence and status

**Henryk Soboń** · Base ledger reviewed 24 October 2026; selected GitHub statuses rechecked 7 December 2026

For the expanded inventory of research experiments and pending full public proof packages, see the [publication-status register](research/PUBLICATION_STATUS.md). A recorded test or draft does not upgrade its prior independent-review status.

This ledger separates contributions merged into external repositories, maintainer-confirmed findings and author-side results awaiting external verification. A merged PR is evidence that a *specific change* was accepted; it does not by itself establish a new mathematical theorem.

## Accepted contributions and independently confirmed findings

| Record | Contribution | External evidence | Status |
| --- | --- | --- | --- |
| QEC-01 | CSS row-space intersection dimension diagnostic for the qLDPC Challenge verifier | [Author PR #2740](https://github.com/unitaryfoundation/qldpc-challenge/pull/2740) | **Merged, 4 Oct 2026.** Applied the established GF(2) rank identity as a tested verifier diagnostic. |
| QEC-02 | Exact-distance status transfer to five permutation-equivalent Campaign 4 records | [Author PR #11](https://github.com/qiskit-community/qcode-discovery/pull/11) · [issue #8](https://github.com/qiskit-community/qcode-discovery/issues/8) | **Merged, 23 Oct 2026.** Exact `[[288,12,12]]` reference; explicit permutations and replay verifier. 39 source records, 29 equivalence classes, five status transfers. |
| QEC-03 | Explicit qubit permutations for four duplicate-code clusters | [Author issue #2643](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643) · [maintainer PR #2702](https://github.com/unitaryfoundation/qldpc-challenge/pull/2702) | **Maintainer correction merged, 3 Oct 2026.** Four mappings independently re-derived by the maintainer; duplicate entries removed. PR #2702 was written by the maintainer, not by me. |
| QEC-08 | Structural decomposition of ten Campaign 4 CSS records | [Author issue #2942](https://github.com/unitaryfoundation/qldpc-challenge/issues/2942) · [independent check](https://github.com/unitaryfoundation/qldpc-challenge/issues/2942#issuecomment-6124605835) | **Independently confirmed, 12 Oct 2026.** Vincent Russo rebuilt all 39 records and confirmed exactly the ten reported decompositions. Existing connectedness checks cover these cases. |
| CHC-01 | Exact UNSAT certificates for two `demo/06` O0/O2 bit-vector CHC instances | [Author issue #1](https://github.com/aaronbembenek/binary-chc-problems/issues/1) | **Maintainer confirmed and benchmark results updated, 12 Oct 2026.** Scope is limited to those two exact benchmark files. |
| QEC-9545 | Multi-level structural census of minimum-weight CSS logical operators | [Author PR #9545](https://github.com/unitaryfoundation/qldpc-challenge/pull/9545) · [research files](https://github.com/unitaryfoundation/qldpc-challenge/pull/9545/files) · [issue #7903](https://github.com/unitaryfoundation/qldpc-challenge/issues/7903) | **Merged 15 Dec 2026 by Mathys Rennela.** Integrated exact minimum-support enumeration, validated geometric automorphisms, logical quotient-orbit and multiplicity analysis, and cross-sector pairing. For the [[144,12,12]] code, the PR reports 1,884 minimum supports, 30 geometric orbits, 9 logical orbits and 246 distinct logical cosets per sector. Its documented verification includes 500 randomized sector comparisons, four public codes and negative controls. Mathys Rennela merged six research files into main on 15 December 2026. The existing verifier is unchanged; no new theorem, scientific priority or new distance algorithm is claimed. |

## Public submissions pending external adoption or certification

| Record | Evidence | Status / claim boundary |
| --- | --- | --- |

| SAT-01 | [SAT Competition issue #2](https://github.com/satcompetition/2026/issues/2) · [GBD PR #3](https://github.com/Udopia/gbd-data/pull/3) | **GBD PR #3 CLOSED WITHOUT MERGE by owner, 11 Nov 2026 (08:07:56 UTC); no explanatory review/comment.** Original [SAT Competition issue #2](https://github.com/satcompetition/2026/issues/2) remains open. Public author-side 400-variable witness reportedly satisfies 31,600/31,600 clauses; negative control fails at original clause 12,954. No upstream acceptance or fresh independent replay established. [Details](research/CASE_SAT_VDWB_K6_N400.md). |
| CHC-02 | [Eight quic3 benchmarks, CHC-COMP issue #11](https://github.com/chc-comp/chc-comp26-benchmarks/issues/11) | **Open, checked 31 Oct 2026.** Public model ZIP, exact generator, hashes and 8/8 author-side checks are linked in [issue #11 reproduction guide](research/chc_comp_issue11/README.md). Current-organizer validator previously failed to return a result in the reviewer’s time window; no exact reproduction command was provided. The 2026 YAML files already say `expected_verdict: true` only as auto-added placeholders, whereas the 2025 metadata lacks the verdict. No official model replay or final correction is claimed. |
| CHC-03 | [O3 array benchmark, CHC-COMP issue #10](https://github.com/chc-comp/chc-comp26-benchmarks/issues/10) | **Open, checked 24 Oct 2026.** Author-side validation claim; external acceptance pending. |
| CHC-04 | [ADTRem/clam/goal71, CHC-COMP issue #9](https://github.com/chc-comp/chc-comp26-benchmarks/issues/9) | **Open, checked 24 Oct 2026.** Author-side model; external acceptance pending. |
| CHC-05 | [Two VMT/CHC array cases, issue #1](https://github.com/chc-comp/vmt-chc-benchmarks/issues/1) | **Open, checked 24 Oct 2026.** Author-side models; external acceptance pending. |
| SYNT-01 | [Parity-realizability witness record](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/1) | Author-side replayable environment counterstrategy for `steadygame_pb_12_pe_`; no official SYNTCOMP certificate or competition ranking claimed. |

## Additional public research records — individual verification states

These records have publicly accessible technical artifacts with different levels of outside adoption. A formal-certificate PR by the original code author credits the separate proof by Soboń; it is not an additional PR authored or merged by Soboń.

| Record | Public evidence | Claim boundary and next check |
| --- | --- | --- |
| QEC-06 | [`[[1000,406,6]]` proof argument](research/qldpc-1000-406-d6/PROOF.md) · [public verifier archive](MathemaSpace_D6_PUBLIC.zip) · [source code PR #3863](https://github.com/unitaryfoundation/qldpc-challenge/pull/3863) | An exact-distance certificate is accepted for a code due to @hirobumii. The original code author independently verified Henryk Soboń's distance-6 proof and formalized it in Lean. The [formal-tier certificate was merged in PR #4226](https://github.com/unitaryfoundation/qldpc-challenge/pull/4226) on 30 Oct 2026. Do not attribute the code construction or PR authorship to Soboń. |
| QEC-09 | [Two tighter Campaign 7 PBB distance bounds](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/qcode-distance-bounds/) | Author-side Pauli certificates verify \(d \leq 16\) and \(d \leq 14\) for two identified qcode-discovery records. The Python verifier passed for both. Upstream review is pending. |
| QEC-10 | [Public witness](research/qldpc-684-distance-bound/) · [merged catalogue revision #6789](https://github.com/unitaryfoundation/qldpc-challenge/pull/6789) | Vincent Russo independently verified the witness. Author PRs #5591 and #6789 merged 18 and 19 Nov 2026 respectively; the existing catalogue upper bound is now 72. This is not exact distance. |
| QEC-11 | [Lower leading decoding error for a distinct `[[980,398,6]]` code](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/qldpc-980-low-noise/) | Two implementations reproduce distance six and a 3.869% reduction of the leading ML failure coefficient under independent depolarizing noise with perfect syndrome measurements. External review is pending. |
| QEC-12 | [Two CSS catalogue pairs equivalent under qubit permutation](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/qldpc-css-equivalences/) | Exact X and Z row-space checks passed in the Challenge verifier and in full span enumeration. External review is pending. |
| SCIPY-01 | [Issue #26549](https://github.com/scipy/scipy/issues/26549) · [public patch](research/scipy-26549/laplacian_dtype_promotion.patch) | Author-side local regression tests reported. No full upstream SciPy CI or maintainer acceptance demonstrated here. |
| MATH-01 | [BLR 26-family proof/certificate package](research/blr-positivity-26-families/) | An all-`k` partial-positivity argument is proposed for `j=3,…,28`; checks and scripts are public, but a mathematical review and prior-work comparison are needed. Not a proof of the full positivity conjecture. |

Selected statuses rechecked 26 November 2026; historical entries retain their stated validation scope.

## Documentation principles

- Link to primary source records and distinguish **my PRs** from **maintainer PRs prompted by my issues**.
- Preserve unsuccessful reviews, counterexamples, scope limits and pending verification.
- Separate computational verification of a concrete instance from proof of an unlimited general claim.
- Do not publish private engines, research correspondence or patent-sensitive material in this public repository.
- Dates and statuses are a checked snapshot, not continuously updated claims.

Contact and source contributions are available through [my GitHub profile](https://github.com/henryksobon300-code).

## Selected status audit — 26 November 2026

Five author PRs are merged: #2740, qcode-discovery #11, #5336, #5591 and #6789. PR #5336 accepts a preliminary n=180 research note, not exact distance 14. PRs #5591 and #6789 concern the same weight-72 witness and its catalogue adoption. Formal-certificate PR #4226 is separately authored by @hirobumii and already merged.

- [SymPy #31142](https://github.com/sympy/sympy/pull/31142): Open and unmerged. Automated checks on commit `64c30bc967b018df6af8d918702f7f0a47887235` passed; the revised implementation awaits maintainer review. Earlier feedback on an older implementation is not approval of the current revision.
- [NetworkX #8979](https://github.com/networkx/networkx/pull/8979): Reported a concrete extreme-float regression in another contributor's spanning-arborescence PR. The PR author acknowledged the cancellation bug, corrected it and incorporated the reported two-edge −1e308 example into the regression suite, alongside a positive-weight counterpart. NetworkX maintainer Dan Schult approved the revised PR on 10 December 2026, and Ross Barnowski approved and merged it into main on 13 December 2026. The PR was authored by @Roshanraj2580; this records my regression report and its adoption, not a PR authored by me or an endorsement of my broader local candidate. [Maintainer approval](https://github.com/networkx/networkx/pull/8979#pullrequestreview-6285743702). [Report](https://github.com/networkx/networkx/pull/8979#issuecomment-7143906292) · [Acknowledgement and correction](https://github.com/networkx/networkx/pull/8979#issuecomment-7184429671).
- SciPy #26747 remains an open draft; igraph #3005 is closed without merge.

This audit checks public status and review evidence; it does not rerun all local calculations.


## December 2026 additions — verified public records

- **Merged 7 Dec:** [ABS Tools PR #483](https://github.com/abstools/abstools/pull/483), cleared weak values in observer snapshots, regression tests and clean process exit checks.
- **Merged 1 Dec:** [Iraqi Arabic NLP Toolkit PR #9](https://github.com/hussainhade12345-max/Iraqi-Arabic-NLP-Toolkit-IANLP-/pull/9), tests and documentation following [bug report #7](https://github.com/hussainhade12345-max/Iraqi-Arabic-NLP-Toolkit-IANLP-/issues/7); algorithm fix by maintainer.
- **Maintainer alternative:** [ABS proposal #481](https://github.com/abstools/abstools/pull/481) closed without merge; [maintainer PR #486](https://github.com/abstools/abstools/pull/486) merged; [issue #330](https://github.com/abstools/abstools/issues/330) completed.
- **External prior-art reference:** [Carlos Toledo's register](https://github.com/carlostoledo1891/cert-machine/blob/main/corpus/qldpc-c447/prior-art.tsv#L5) links to the published Campaign 7 distance bounds; not evidence of method adoption.
- **Open submission:** [binary CHC demo/39 O0/O2 certificates](https://github.com/aaronbembenek/binary-chc-problems/issues/3), author-side evidence pending independent acceptance.

- **8 Dec — maintainer acknowledgment:** [Rudolf Schlatte's public thanks](https://github.com/abstools/abstools/pull/483#issuecomment-7511681645) for the ABS contributions; not an additional merge.
- **8 Dec — SciPy:** [current source replay](research/scipy-26549/PR26747_SOURCE_REPLAY_20261208.md) reports 1,202 local passing module tests; baseline selection 49 failed / 27 passed, PR selection 76 passed. Open draft, no full upstream build or acceptance.
- **8 Dec — new review requests, not accepted contributions:** [NeLS Desktop #12](https://github.com/ELIXIR-NO/nels-desktop/issues/12), [FEGA-Norway #852](https://github.com/ELIXIR-NO/FEGA-Norway/issues/852#issuecomment-7516398571), [Sensitive Data Archive #2775](https://github.com/neicnordic/sensitive-data-archive/issues/2775#issuecomment-7517316034), [MONAI #7836](https://github.com/Project-MONAI/MONAI/issues/7836#issuecomment-7518915941). These are author-side reports or proposals; the reported local tests have not been independently reproduced in full. Docker integration (SDA) and multiprocessing (MONAI) remain outstanding.

- **9 Dec — tskit #3529:** [maintainer acknowledgment](https://github.com/tskit-dev/tskit/issues/3529#issuecomment-7536877306) of documentation issues; [left open for a project-involved contributor](https://github.com/tskit-dev/tskit/issues/3529#issuecomment-7565547865). No merge or independently reproduced execution claimed.
