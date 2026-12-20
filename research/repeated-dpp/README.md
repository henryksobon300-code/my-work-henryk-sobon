# Prediction risk with repeated projection DPPs

**Henryk Soboń** · [ORCID](https://orcid.org/0009-0007-3910-8480) · 20 December 2026 · Research results awaiting independent review

What happens when we pool several independent samples from a projection determinantal point process (DPP) and fit **one** weighted least-squares model to all the observations? Two questions can be checked separately.

## 1. A two-point test of stochastic comparison

Take two equally likely points with feature vectors $\sqrt{2}e_1$ and $\sqrt{2}e_2$. For a block of two draws, the normalized Gram matrix is $A=\operatorname{diag}(N,2-N)$, where $N$ counts the first point. The projection DPP selects each point once. Under independent draws the four ordered outcomes have equal probability.

For $F(A)=\exp(-A_{11})$, taking the threshold $t=\exp(-3/2)$ turns $F(A)>t$ into $N<3/2$. The functional is positive, convex and decreasing in the Loewner order. The probabilities cross when the threshold changes.

| Event | Projection DPP | Independent draws |
| --- | ---: | ---: |
| $N<3/2$ | 1 | 3/4 |
| $N<1/2$ | 0 | 1/4 |

The first row reverses the proposed inequality in [Nouy and Michel, §5, (5.1)](https://doi.org/10.5802/smai-jcm.117), also [arXiv v4, Conjecture 5.3, (13)](https://arxiv.org/html/2312.14057v4#S5). This challenges the comparison as stated. The conditional implications derived from that comparison remain intact.

[Exact enumeration](Checks/verify_sampling.py) · [Recorded comparisons for (5.1)–(5.4)](Checks/sampling_checks.txt)

## 2. A single fit to repeated samples

Let $R_r$ be the expected squared distance of the pooled fit from the best approximation, divided by the positive residual energy. Each of $r$ independent blocks contains $m$ observations. The proposed sharp expansion takes the supremum over real orthonormal designs and square-integrable responses in this setting. For $m\ge 2$ and $r\ge128\log m$ it is

$$
\sup R_r=\frac{1}{r}+\frac{4(m-1)}{3(m+2)r^2}+O(r^{-3}).
$$

The claim includes a dimension-independent remainder constant. A mixture assigns mass $(m+6)/(3(m+2))$ uniformly to the signed coordinate axes and the rest uniformly to the normalized cube vertices. Taking the response to be the indicator of the axes gives the proposed matching coefficients. The exact worst case at a fixed number of repetitions remains open here.

A separate finite example uses $m=18$, $r=28$ and axis mass $2/5$. A cubic lower bound from three moments gives

$$
R_{28}\ge\frac{31049957407}{838338336000}
=\frac{1}{27}+\frac{389407}{838338336000}.
$$

This rules out $1/(r-1)$ as a universal upper bound. This benchmark is a separate extrapolation from the sphere. The fraction is a lower bound on risk. The calculation does not use the asymptotic expansion.

[Second-order coefficients](Checks/verify_envelope.py) · [Finite moment calculation](Checks/verify_palm.py) · [Exact fractions](Checks/palm_results.txt)

## Reproduce the checks

From the root of a local copy of this repository, use Python 3.10 or later with assertions enabled. The scripts use the standard library and require no network connection.

```sh
cd research/repeated-dpp
python3 -IB Checks/reproduce.py
```

The runner compares each script's output with its recorded text after trimming outer whitespace. The expected last line is `11 verification scripts agree with their recorded outputs.` For the two examples alone, run `python3 -IB Checks/verify_sampling.py` and `python3 -IB Checks/verify_palm.py`.

| Checks | What to inspect |
| --- | --- |
| sampling, pooled, leave, long_run | Finite designs, pooled fits and conditioning |
| sphere, words, envelope, finite | Moment calculations, expansion coefficients and finite optimization |
| trace, log, palm | Conditional matrix inequalities and the finite risk certificate |

The checks cover finite calculations. The uniform remainder and the general inequalities require mathematical review. I directed this research. OpenAI ChatGPT assisted substantially with the derivations, code, literature review and writing. I welcome corrections, independent calculations and references to earlier results.
