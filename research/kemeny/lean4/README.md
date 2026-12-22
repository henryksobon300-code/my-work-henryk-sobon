# Lean 4 supplement to Kemeny’s constant on graphs of diameter two

Henryk Soboń · 22 December 2026 · Supplement v1.1

[Calculator](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#calculator) · [Scope and Lean Web link](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#lean4) · [Preprint v1.0, §3](../Kemeny_All_Orders.pdf#page=3)

## Which result does the proof cover?

For distinct vertices of degrees $a$ and $b$, theorem `Kemeny.resistance_bound` proves the effective resistance estimate in §3, inequality (2),
$R(u,v) \leq 2/(a+1) + 2/(b+1)$.
The model is a finite undirected graph with unit conductances. The hypothesis `meet` says that any two closed neighborhoods intersect, so the diameter is at most two. Resistance is the reciprocal of the infimum of the Dirichlet energy, with terminal voltages 1 and 0 and all voltages in the unit interval.

The source also contains auxiliary results, including the sign rule in §§11–12. The report explains the scope and assumptions. The translation to the Laplacian pseudoinverse, all cases of equality, the classification of maximizers and the calculator implementation remain outside this formal proof. The calculator uses the choice of clique sizes in §1 and formula (11) on page 9.

## How to check it

1. Open the [supplement on the website](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/kemeny/#lean4) and choose **Open the proof in Lean Web**. If the editor loads without the code, copy the [Lean source](Kemeny_Lean4_v1.1.lean) into [Lean Web](https://live.lean-lang.org/) with Mathlib.
2. Open **All Messages**. The [recorded output](Lean_Web.txt) shows the Lean version followed by 21 axiom checks. Each lists only `propext`, `Classical.choice` and `Quot.sound`. The online environment may change. In a Mathlib project with Lean 4.37.1, the local command is `lake env lean Kemeny_Lean4_v1.1.lean`.
3. Read the [three-page verification report in English](Kemeny_Lean4_Report_v1.1.pdf) for the proof structure and limitations. The Python and C++ tests in the report are separate from Lean.

## Versions and file integrity

The [Zenodo record](https://doi.org/10.5281/zenodo.25515577) archives version 1.0. This directory is a separate Lean supplement. Inequality (2) and formula (11) have the same numbering in both versions. The paper and notebook hashes on page 3 of the report refer to the working revision v1.1. Use [this manifest](SHA256SUMS) for this directory and [the original manifest](../SHA256SUMS) for the archived files.

The earlier filename `Kemeny_Lean4_Raport_v1.1.pdf` still works and serves the same English report.

Run `sha256sum -c SHA256SUMS` from this directory to check local copies. Code is available under the [MIT License](LICENSE-MIT). The author's text and verification data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where rights apply. The full paper awaits independent review.
