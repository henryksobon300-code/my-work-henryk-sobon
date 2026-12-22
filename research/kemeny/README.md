# Kemeny’s constant on graphs of diameter two

**Exact maximizers for every order** · Henryk Soboń · Working paper v1.0 · Independent review pending

[Version DOI](https://doi.org/10.5281/zenodo.25515577) · [Read the paper](Kemeny_All_Orders.pdf) · [Verification notebook](Kemeny_Verification.ipynb) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)

For a simple random walk, draw the target from the stationary distribution. The hitting time is zero if the walk starts at that target. Which finite, simple, connected, undirected graphs of a fixed order and diameter exactly two maximize the expected hitting time? All edges have unit conductance.

## A nine-vertex example

Join a hub to every vertex of two disjoint four-vertex cliques. Now try three cliques of orders 2, 3 and 3 instead. The two graphs have different degree sequences, yet both give **K = 48/5**. The proposed theorem identifies both as maximizers. The only other tie occurs at order five, where the five-cycle and two triangles sharing a vertex both give **K = 4**.

In §1 the author proposes a classification for all orders n ≥ 3. Apart from the five-cycle at order five, each proposed maximizer has a universal vertex. Deleting it leaves disjoint cliques whose orders differ by at most one. The optimal number of cliques depends on n. Simple rounding can fail in both directions, as orders 17 and 19 illustrate.

## Run the verification

1. Save the files in the same directory. On Linux, run `sha256sum -c SHA256SUMS` there to check the copies. The notebook also verifies the 33 resources it carries.
2. Open `Kemeny_Verification.ipynb` in Jupyter or Google Colab on a Linux CPU runtime. Start with a fresh kernel and choose **Run all**. No external dataset is needed.
3. Keep `FULL = False` for the standard run. For a complete replay set `FULL = True` in the first code cell, restart and run all cells. The last executed cell reports what passed. A separate excerpt at the end records an earlier full run.

Use Python 3.9 or newer, SymPy and GNU C++17 with the undefined-behavior sanitizer. The full run also needs Bash, OpenMP, `diff` and temporary storage. Leave assertions enabled. The reference run used Linux x86-64 with Python 3.12.16, SymPy 1.14.0 and g++ 14.2.0.

## What to check

| Part of the argument | Scope and expected result |
| --- | --- |
| §3, pp. 3–4 | Check the equality condition in the resistance bound when both endpoints select the same crossing edge. |
| §§5–9, pp. 7–13 | Check the threshold argument on 4,096 rational rectangles, the rule for clique sizes and the sharp remainder. Formula (11) gives the value for a windmill. |
| §§10–12, pp. 14–17 | For orders 12–399, the C++ verifier checks 6,328 intervals, comprising 261 J and 6,067 P intervals. They cover 1,644,296 even degree sums and require 214,637,177 degree-pair inequalities. All five intentionally corrupted inputs must fail. |
| §13, pp. 18–19 | In full mode the graph checks cover 4,213,019 isomorphism classes of diameter two through order ten. At eleven, 464,594,591 extensions may include repeats. A filter leaves 497,633 candidates. The unique maximizing class has clique sizes 3, 3 and 4 with K = 1399/110. |

The full run also checks the degree certificates in Python and tests 1,642,992,567 partitions of totals from 1 through 100. This last search compares windmills only. It does not enumerate all graphs of those orders.

The smallest certified lower bound in the P tests occurs at order 249, for the degree-sum interval [7454, 8084] and the degree pair (89, 37). Both implementations certify a lower bound greater than 4.4 × 10⁻⁷. This is a margin in the certificate inequality. It does not measure the difference between two values of K.

The finite computations use the supplied integer coefficients. Their validity can be checked directly. The analytic arguments, including the sign change in §11 and the treatment of all orders from 400 onward, still need independent scrutiny.

## Prior work and attribution

[Li, Sun and Yang](https://arxiv.org/abs/2608.08797) proved a linear bound. [Kooij and Dubbeldam](https://doi.org/10.1016/j.dam.2020.05.033) studied equal windmill parts. The calculation for unequal parts uses the [one-separation formula of Faught, Kempton and Knudson](https://arxiv.org/abs/2108.01061). The questions here concern the exact extremum, the equality cases and the choice of clique sizes. Priority has not been established.

[Henryk Soboń](https://orcid.org/0009-0007-3910-8480) directed the research. OpenAI ChatGPT assisted extensively with derivations, proof development, code, computations, literature searches and writing.

## Reuse

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers the author’s text and verification data where rights apply. The author’s verification code is available under the [MIT License](LICENSE-MIT). See the [scope of the licenses](LICENSE).
