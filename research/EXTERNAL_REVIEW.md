# External review — public record and claim boundaries

**Selected review records updated 19 December 2026** · [Research results index](RESULTS_INDEX.md)

This page records review that a visitor can independently inspect in **public primary sources**. Private correspondence is indexed separately and is **not posted or quoted without permission**. Technical correspondence is not equivalent to formal peer review.

## Public independent checks and accepted changes

### Campaign 4 — qcode-discovery

[PR #11](https://github.com/qiskit-community/qcode-discovery/pull/11) ([direct reviewer confirmation](https://github.com/qiskit-community/qcode-discovery/pull/11#issuecomment-6368684584)) contains a public independent review of the five proposed exact-distance transfers and the eventual merge into the repository. The accepted claim concerns five records proven permutation-equivalent to an existing exact reference.

### CSS invariant in the qLDPC verifier

[PR #2740](https://github.com/unitaryfoundation/qldpc-challenge/pull/2740) ([direct independent review](https://github.com/unitaryfoundation/qldpc-challenge/pull/2740#pullrequestreview-5405628122)) records the public discussion, requested fixes and accepted implementation of an established GF(2) rank invariant in the verifier.

### Four quantum-code equivalence clusters

In [issue #2643](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643) I supplied the qubit permutations that resolved four open equivalence cases. Vincent Russo [independently checked the results](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643#issuecomment-5970310657) and credited me in his [research note](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/fieldnotes/2026-10-03-four-duplicate-pairs-by-permutation.md) and the [data file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/research/audits/permutation_equivalences.json#L1-L4). His [PR #2701](https://github.com/unitaryfoundation/qldpc-challenge/pull/2701) added the “One code, one entry” rule, a [checker](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/research/audits/permutation_equivalence.py) and [tests](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/research/audits/test_permutation_equivalence.py). His [PR #2702](https://github.com/unitaryfoundation/qldpc-challenge/pull/2702) removed four duplicates. Both changes were merged on 3 October 2026.

### Two binary-CHC benchmark corrections

[Original report #1](https://github.com/aaronbembenek/binary-chc-problems/issues/1) includes the submitted evidence and the completed maintainer correction of two specific `demo/06` verdicts.

### Ten decomposable Campaign 4 CSS records

I reported ten Campaign 4 CSS records that split into smaller code blocks. Vincent Russo rebuilt all 39 inputs and independently confirmed exactly those ten decompositions. The qLDPC Challenge verifier already checks connectedness.

- [Original issue #2942](https://github.com/unitaryfoundation/qldpc-challenge/issues/2942)
- [Vincent Russo's independent verification](https://github.com/unitaryfoundation/qldpc-challenge/issues/2942#issuecomment-6124605835)

### 684-qubit weight-72 witness — independently checked and adopted

Vincent Russo [rechecked the witness against the existing catalogue matrices](https://github.com/unitaryfoundation/qldpc-challenge/pull/5591#issuecomment-6979095564). [PR #5591](https://github.com/unitaryfoundation/qldpc-challenge/pull/5591) merged 18 November; the correctly formatted [catalogue revision #6789](https://github.com/unitaryfoundation/qldpc-challenge/pull/6789) merged 19 November. This establishes an upper bound of 72, not exact distance, and the two PRs concern the same witness.

### Exact distance six — formal certificate by the original code author

[PR #4226](https://github.com/unitaryfoundation/qldpc-challenge/pull/4226), authored by @hirobumii, merged 30 October 2026. It credits Henryk Soboń's supplied proof and records the Lean formalization and replay for the unchanged `[[1000,406,6]]` code. The code construction and formal-certificate PR belong to @hirobumii.

### Two n=180 codes — research note accepted

[Author PR #5336](https://github.com/unitaryfoundation/qldpc-challenge/pull/5336) merged 18 November 2026 as a preliminary research record. The merge does not certify exact distance 14 or change official distance-confidence values.

### NetworkX — concrete regression incorporated in merged third-party PR

Reported a concrete extreme-float regression in another contributor's spanning-arborescence PR. The PR author acknowledged the cancellation bug, corrected it and incorporated the reported two-edge −1e308 example into the regression suite, alongside a positive-weight counterpart. NetworkX maintainer Dan Schult approved the revised PR on 10 December 2026, and Ross Barnowski approved and merged it into main on 13 December 2026. The PR was authored by @Roshanraj2580; this records my regression report and its adoption, not a PR authored by me or an endorsement of my broader local candidate.

[My report](https://github.com/networkx/networkx/pull/8979#issuecomment-7143906292) · [PR-author acknowledgement and correction](https://github.com/networkx/networkx/pull/8979#issuecomment-7184429671). [Dan Schult’s approval, 10 December 2026](https://github.com/networkx/networkx/pull/8979#pullrequestreview-6285743702) · [Regression tests](https://github.com/networkx/networkx/pull/8979/files). The correction was committed in revision `5f71f10925dd1e3b96e4f30164df2024d6ed332e`. The author's report of 221 passing tests is attributed to that author; this audit does not claim a fresh independent test run.

### SymPy — revised implementation still awaiting review

[PR #31142](https://github.com/sympy/sympy/pull/31142): Open and unmerged. Automated checks on commit `64c30bc967b018df6af8d918702f7f0a47887235` passed; the revised implementation awaits maintainer review. Earlier feedback on an older implementation is not approval of the current revision. Public comments on the earlier implementation include requests for reuse of existing cycle logic and a reported regression; they are not final approval.

### ABS Tools — merged fix and public acknowledgment

[PR #483](https://github.com/abstools/abstools/pull/483) merged 7 December; [Rudolf Schlatte's public thanks](https://github.com/abstools/abstools/pull/483#issuecomment-7511681645) followed on 8 December. The separate #481 proposal was closed in favor of the maintainer's implementation #486; it is not an author merge.

## External references and documented downstream use

Selected public records checked on 19 December 2026. Each date refers to the external action. These records document individual contributions and references. They do not establish use of the private MathemaSpace engine or constitute a scholarly citation count.

### Reuse and corrections by other contributors

- **Lean formalization** · 30 Oct 2026 — @hirobumii formalized my proof for the existing [[1000,406,6]] code in Lean. He replaced parts of the search with algebraic and combinatorial arguments. The merged certificate establishes dX = dZ = 6. The code construction and formalization are his work. [My proof](https://github.com/unitaryfoundation/qldpc-challenge/pull/3863#issuecomment-6510333662) · [Certificate and credit](https://github.com/unitaryfoundation/qldpc-challenge/pull/4226) · [Credit in certificate](https://github.com/unitaryfoundation/qldpc-challenge/blob/b4e20c15483a58f65e97b09702f2f8a8d1a352b6/certs/1000-406-6.json)
- **NetworkX regression test** · 13 Dec 2026 — @Roshanraj2580 incorporated my two-edge example with weights of −1e308 into the spanning-arborescence tests and fixed the cancellation error. @rossbar merged the revised PR. [Report](https://github.com/networkx/networkx/pull/8979#issuecomment-7143906292) · [Author response](https://github.com/networkx/networkx/pull/8979#issuecomment-7184429671) · [Tests](https://github.com/networkx/networkx/pull/8979/files)
- **Four duplicate qLDPC entries** · 3 Oct 2026 — Vincent Russo recorded my four permutations, added a checker and tests, and used the results to remove four duplicate catalogue entries. Mathys Rennela merged the correction. [Report](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643) · [Research note and credit](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/fieldnotes/2026-10-03-four-duplicate-pairs-by-permutation.md) · [Rule, checker and tests](https://github.com/unitaryfoundation/qldpc-challenge/pull/2701) · [Correction](https://github.com/unitaryfoundation/qldpc-challenge/pull/2702)
- **Two further duplicate qLDPC catalogue pairs** · 19 Nov 2026 — Mathys Rennela used both explicit permutations I supplied for the 10- and 12-qubit CSS entries, recorded them in the project audit and removed the redundant entries through his merged PR. [My report](https://github.com/unitaryfoundation/qldpc-challenge/issues/5592) · [Maintainer's merged PR](https://github.com/unitaryfoundation/qldpc-challenge/pull/6296) · [Replay](qldpc-css-equivalences/)
- **Two Binary CHC verdicts** · 12 Oct 2026 — Aaron Bembenek updated demo/06 at O0 and O2 from unknown to UNSAT after independent replay. The project README links to my report. [Report](https://github.com/aaronbembenek/binary-chc-problems/issues/1) · [Verdict changes](https://github.com/aaronbembenek/binary-chc-problems/commit/eb11112bbad26321e493acb1d637902493521f40) · [README](https://github.com/aaronbembenek/binary-chc-problems#readme)

### Changes accepted by project maintainers

- **Campaign 4 catalogue** · 23 Oct 2026 — Juan (@cbjuan) independently verified the results and merged my update transferring exact-distance status to five equivalent code records. [Independent check](https://github.com/qiskit-community/qcode-discovery/pull/11#issuecomment-6368684584) · [Merged update](https://github.com/qiskit-community/qcode-discovery/pull/11)
- **684-qubit upper bound** · 19 Nov 2026 — Vincent Russo checked my weight-72 witness. Mathys Rennela merged the revision from 75 to 72. Later work lowered the bound to 50. The history credits the earlier improvement without establishing reuse of my method. [Check](https://github.com/unitaryfoundation/qldpc-challenge/pull/5591#issuecomment-6979095564) · [Revision](https://github.com/unitaryfoundation/qldpc-challenge/pull/6789) · [History](https://qecchallenge.com/codes/684-6-50.html) · [Revision log](https://github.com/unitaryfoundation/qldpc-challenge/blob/b4e20c15483a58f65e97b09702f2f8a8d1a352b6/notes/684-6-50.md)
- **qLDPC verifier** · 4 Oct 2026 — Mathys Rennela merged my implementation of an established CSS row-space intersection diagnostic. The contribution is its implementation in the verifier. [Review](https://github.com/unitaryfoundation/qldpc-challenge/pull/2740#pullrequestreview-5405628122) · [Merged code](https://github.com/unitaryfoundation/qldpc-challenge/pull/2740)
- **qLDPC research record** · 15 Dec 2026 — Mathys Rennela merged six files on minimum-weight logical operators. The merge covers the research materials. The mathematical novelty of the associated formula remains unconfirmed. [Research issue](https://github.com/unitaryfoundation/qldpc-challenge/issues/7903) · [Accepted files](https://github.com/unitaryfoundation/qldpc-challenge/pull/9545/files)
- **ABS Tools shutdown fix** · 7 Dec 2026 — @rudi merged my fix for handling cleared weak references in observer snapshots and queue cleanup, including regression tests. [Merged change](https://github.com/abstools/abstools/pull/483) · [Maintainer response](https://github.com/abstools/abstools/pull/483#issuecomment-7511681645)
- **Iraqi Arabic NLP Toolkit** · 1 Dec 2026 — @hussainhade12345-max requested and merged my 11 regression cases and documentation for missing text. The maintainer handled the algorithm fix separately. [Request](https://github.com/hussainhade12345-max/Iraqi-Arabic-NLP-Toolkit-IANLP-/issues/7#issuecomment-7244649692) · [Tests and documentation](https://github.com/hussainhade12345-max/Iraqi-Arabic-NLP-Toolkit-IANLP-/pull/9)

### Reference to prior work

- **Carlos Toledo · Campaign 7** · 5 Dec 2026 — Carlos Toledo recorded reading my two upper bounds while checking prior work for a different code. The entry documents a reference, without confirming either bound or use of my algorithm. [Prior-art register](https://github.com/carlostoledo1891/cert-machine/blob/main/corpus/qldpc-c447/prior-art.tsv#L5) · [Report](https://carlostoledo.co/reports/qldpc-c447.html) · [Referenced bounds](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/qcode-distance-bounds/) · [Reference in certificate](https://github.com/carlostoledo1891/cert-machine/blob/41c2ac3476257f60c3216161e533aa8df6ef9215/certs/qldpc-c447.json)

## Other expert conversations — restricted to private records

There have also been technical conversations about:

- Unpublished mathematical/engineering concepts (technical questions about possible applications; no implementation details disclosed).
- Competition-grade parity-game witnesses and CHC model validation (reproducibility questions and outstanding official validation).
- Possible modular-system applications for an adaptive graph concept (early interest only, no funding or signed collaboration).

These exchanges helped refine scope and experimental design. **They are not presented as official endorsement, collaboration, funded work or independent validation of the entire research platform.** The internal private archive stores source correspondence and follow-up decisions.

## Policy for acknowledgements and quotations

Publicly thank a contributor for a specific form of assistance, such as identifying a missing baseline or performing an independent replay, only when appropriate. Never manufacture testimonials. For direct extracts from private email or name-and-quote displays, obtain explicit permission from the correspondent and preserve their context.

[Portfolio](../README.md) · [Complete public issue/PR index](RESULTS_INDEX.md) · [Publication status](PUBLICATION_STATUS.md)
