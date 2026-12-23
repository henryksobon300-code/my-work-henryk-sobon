# Working papers

Henryk Soboń · Independent researcher, Sandefjord, Norway · 22 December 2026

Each topic includes a worked example or a way to reproduce the calculation. These research drafts await independent assessment.

## Choose a question

| Topic | What can a reader check? | Paper or calculation |
| --- | --- | --- |
| [Kemeny’s constant](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/) | Which graphs of diameter two maximize the expected hitting time of a stationary target? Compare the tie on nine vertices. | [Preprint](../kemeny/Kemeny_All_Orders.pdf) · [KeMaD-2 calculator](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#calculator) |
| [Combinatorics](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/covering-47/) | Can 54 meetings of seven people cover every pair among 47 people? | [Paper](../covering-47/MathemaSpace_C47.pdf) · [Test the covering](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/covering-47/#example) |
| [System identification](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/fixed-sensors/) | Why can two different sets of rates then produce exactly the same measurements? | [Paper](../fixed-sensors/MathemaSpace_Fixed_sensors.pdf) · [Compare two systems](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/fixed-sensors/#example) |
| [Polynomial dynamics](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/input-interactions/) | How many inputs can occur together in one term of a measured response? | [Paper](../input-interactions/MathemaSpace_ODE.pdf) · [Try the bound](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/input-interactions/#example) |
| [#4 · Dimension spectrum](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/4) | Which residual dimensions can produce the same signed graph? Check the construction for every intermediate dimension. | [Theorem 3.1](Erasure_pairs.pdf) |
| [#6 · Counting erasures](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/6) | How can three X-sector pairs and four Z-sector pairs give six distinct failures? Run the 18-qubit example. | [Sections 7 and 8](Erasure_pairs.pdf) |
| [#5 · Volume sampling](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/5) | How far can the covariance move when the set of possible samples changes? | [Theorems 1–2 and 6–8](../volume-sampling/Volume_sampling_covariance_limits.pdf) |
| [#7 · Repeated projection DPPs](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/7) | When does a two-point example reverse the proposed comparison, and can the pooled risk exceed the spherical benchmark? | [Interactive example](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#comparison) · [11 checks](../repeated-dpp/) |

**Version history.** [#3 · Original binary CSS discussion](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/3) documents the starting point and subsequent extensions. The [nine-page draft](archive/CSS_dimension_spectrum_2026-12-19.pdf) is superseded by the [15-page paper](Erasure_pairs.pdf). The [eight-page volume sampling note](../volume-sampling/Volume_sampling_note_v2.pdf) precedes the [12-page covariance paper](../volume-sampling/Volume_sampling_covariance_limits.pdf) and includes a separate random-graph application.

## 1. Pairwise erasure interactions in quantum codes

**Question.** If all pairwise effects of additional erasures are known, which dimensions of the remaining logical space are possible? How many pairs are harmful together even though each erasure alone is harmless?

- **Theorem 3.1 and Section 4** give the range over finite fields and a construction for every integer in it. Theorem 5.1 and Corollary 5.3 incorporate single-coordinate effects and prescribed CSS check ranks.
- **[Theorems 7.1 and 8.1](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/6)** address two counting problems. The first gives the loss distribution for binary stabilizer codes. The second counts jointly harmful pairs in square toric codes using winding parity.
- **Checks.** The [six-field verifier](https://github.com/henryksobon300-code/my-work-henryk-sobon/blob/main/research/css-erasure-interaction/verify_independent.mjs) tests the dimension spectrum. The [pair-counting module and tests](https://github.com/henryksobon300-code/my-work-henryk-sobon/tree/main/research/conditional-pair-loss) cover a separate computational question. The [21-page reading guide and manuscript](../Erasure_pairs_portfolio.pdf) includes a linked contents page and two short notes before the 15-page paper.

**Feedback requested.** Does the construction of all intermediate dimensions in [step 5 of the proof](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/4) cover isolated coordinates correctly? For the [toric count](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/6), can you reproduce the overlap at edge pair (9, 11) by another method?

## 2. Covariance limits in volume-sampled least squares

[Working paper · 12 pages](../volume-sampling/Volume_sampling_covariance_limits.pdf) · [Two Python checks](../volume-sampling/) · [Discussion #5](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/5)

A zero-probability subset can acquire positive probability under a small perturbation. Pages 2–5 study the size of the resulting jump. Pages 6–8 ask when the set of possible limits is connected. Pages 9–10 return to the eight-row example of Rhee, Byun and Seo.

**Feedback requested.** In the five-of-eight case, does Theorem 8 account for every attainable limit under rotations? References to equivalent descriptions or counterexamples are welcome.

### Earlier note · [Singular subsets in volume sampling](../volume-sampling/Volume_sampling_note_v2.pdf)

**Question.** Why do subsets with zero sampling probability matter when a determinant cancels an inverse in a covariance calculation?

- **Pages 2–4** group singular contributions by the hyperplanes spanned by the rows. The five-row example gives a correction of (19/12) times the identity and a covariance of (1/6) times the identity.
- **Pages 5–7** derive a finite sum and a uniform approximation for expected effective resistance when extra edges are added to a random spanning tree of the complete graph.
- **Check.** The [Python example](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/5) enumerates ten triples using rational arithmetic. This check covers the example only. Page 8 reports the limits of the asymptotic approximation on small graphs.

**Feedback requested.** Is an equivalent form of the grouped covariance correction known? For the graph result, comments on the approximation of the discrete sum on page 6 would be particularly helpful.

## 3. Sharp second-order risk for pooled least squares with repeated projection DPPs

[Discussion #7](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/7) · [Two-point test](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#comparison) · [Asymptotic formula](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#risk) · [Exact lower bound](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#certificate) · [Code and outputs](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#checks)

The public materials cover selected results. Independent review is pending.

Two equally likely directions give a probability of 1 under a projection DPP and 3/4 under independent sampling for the same threshold event. This tests the scope of equation (5.1) in [Nouy and Michel](https://doi.org/10.5802/smai-jcm.117). A separate calculation in dimension 18 gives a lower bound on the normalized excess risk above 1/27 for 28 pooled blocks.

**Feedback requested.** Does the two-point example meet the intended assumptions? Can the finite bound be recovered independently from [the three moments](../repeated-dpp/Checks/palm_results.txt)? The proposed general expansion still awaits independent review.

## 4. Kemeny’s constant on graphs of diameter two

[Preprint](../kemeny/Kemeny_All_Orders.pdf) · [Version 1.0 on Zenodo](https://doi.org/10.5281/zenodo.25515577) · [Worked examples](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/) · [Verification notebook](../kemeny/Kemeny_Verification.ipynb) · [Replication notes](../kemeny/README.md)

I propose that every maximizer except the five-cycle consists of a hub joined to disjoint cliques whose sizes differ by at most one. The proposed classification combines exact searches through order 11, degree certificates for orders 12–399 and a structural argument from order 400. Independent review is pending.

- **[Resistance](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#resistance)** · [#8](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/8) · Does the argument for the degree bound account for all equality cases?
- **[Clique sizes](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#windmills)** · [#9](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/9) · Has an earlier optimization explained why nearest-integer rounding fails in opposite directions at orders 17 and 19?
- **[Degree certificates](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#certificate)** · [#10](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/10) · Is the endpoint argument valid when a coefficient changes sign within one interval of degree sums?

[Reproduce the calculations](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#checks) or consult the [verification files](../kemeny/).

## Review and attribution

I developed the research framework and directed the studies. ChatGPT assisted substantially with the derivations, code, literature review and writing. The checks are author-side tests. I welcome references, corrections and counterexamples on any of these questions.

[Research portfolio](https://henryksobon300-code.github.io/my-work-henryk-sobon/#papers)
