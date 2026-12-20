# Sharp second-order risk for pooled least squares with repeated projection DPPs

**Henryk Soboń** · [ORCID](https://orcid.org/0009-0007-3910-8480) · [Research portfolio](https://henryksobon300-code.github.io/my-work-henryk-sobon/#papers) · [Discussion #7](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/7) · Submitted for publication, independent review pending

[Two-point test](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#comparison) · [Pooled risk](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#risk) · [Finite calculation](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#certificate) · [Download all 11 checks (ZIP)](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/DPP-checks.zip)

What happens when we pool several independent samples from a projection determinantal point process (DPP) and fit **one** weighted least-squares model to all the observations? Two questions can be checked separately.

## 1. A two-point test of stochastic comparison

Take two equally likely points with feature vectors $\sqrt{2}e_1$ and $\sqrt{2}e_2$. For a block of two draws, the normalized Gram matrix is $A=\mathrm{diag}(N,2-N)$, where $N$ counts the first point. The projection DPP selects each point once. Under independent draws the four ordered outcomes have equal probability.

For $F(A)=\exp(-A_{11})$, taking the threshold $t=\exp(-3/2)$ turns $F(A)>t$ into $N<3/2$. The functional is positive, convex and nonincreasing in the Loewner order. The probabilities cross when the threshold changes. This two-point design has no residual energy, so the risk ratio below is defined on other examples.

| Event | Projection DPP | Independent draws |
| --- | ---: | ---: |
| $N<3/2$ | 1 | 3/4 |
| $N<1/2$ | 0 | 1/4 |

The first row reverses the proposed inequality in [Nouy and Michel, §5, (5.1)](https://doi.org/10.5802/smai-jcm.117), also [arXiv v4, Conjecture 5.3, (13)](https://arxiv.org/html/2312.14057v4#S5). This challenges the comparison as stated. The conditional implications derived from that comparison remain intact.

[Exact enumeration](Checks/verify_sampling.py) · [Recorded comparisons for (5.1)–(5.4)](Checks/sampling_checks.txt)

## 2. A single fit to repeated samples

Let $R_r$ be the expected squared distance of the pooled fit from the best approximation, divided by the positive residual energy. In the $L^2(\mu)$ norm this is $R_r=\mathbb E\|\widehat f-\Pi f\|^2/\|f-\Pi f\|^2$, where $\Pi f$ is the best approximation in the chosen space. Each of $r$ independent rank-$m$ projection DPP blocks contains $m$ observations. Pool them in one fit with weights $1/\ell$ on the sampled support, where $\ell=\|\varphi\|^2/m$ for the feature vector $\varphi$. The proposed sharp expansion takes the supremum at fixed dimension over real orthonormal designs and square-integrable responses with positive residual energy. For $m\ge 2$ and $r\ge128\log m$ it is

$$
\sup R_r=\frac{1}{r}+\frac{4(m-1)}{3(m+2)r^2}+O(r^{-3}).
$$

The claim includes a dimension-independent remainder constant. A mixture assigns mass $(m+6)/(3(m+2))$ uniformly to the signed coordinate axes and the rest uniformly to the normalized cube vertices. Taking the response to be the indicator of the axes gives the proposed matching coefficients. The exact worst case at a fixed number of repetitions remains open here.

## 3. A finite lower bound

A separate finite example uses $m=18$, $r=28$ and axis mass $2/5$. A cubic lower bound from three moments gives

$$
R_{28}\ge\frac{31049957407}{838338336000}
=\frac{1}{27}+\frac{389407}{838338336000}.
$$

This rules out $1/(r-1)$ as a universal upper bound. This benchmark is a separate extrapolation from the sphere. The fraction is a lower bound on risk. For $m=18$ the expansion requires at least 370 blocks. The [calculation for 28 blocks](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/#certificate) uses the first three moments of the conditional spectral measure instead.

[Second-order coefficients](Checks/verify_envelope.py) · [Finite moment calculation](Checks/verify_palm.py) · [Exact fractions](Checks/palm_results.txt)

## Reproduce the checks

[Download the checks](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/DPP-checks.zip) · [SHA-256](https://henryksobon300-code.github.io/my-work-henryk-sobon/research/repeated-dpp/DPP-checks.zip.sha256) · [Runner](Checks/reproduce.py) · [Original inputs and outputs](https://github.com/henryksobon300-code/my-work-henryk-sobon/tree/27687af4209d33f1bdff387e60c39da20a0f126e/research/repeated-dpp/Checks)

After extracting the ZIP, run `python3 -IB Checks/reproduce.py` in the folder containing `Checks`. With a repository checkout, run both commands below from its root. Use Python 3.10 or later with assertions enabled. The scripts use the standard library and require no network connection.

```sh
cd research/repeated-dpp
python3 -IB Checks/reproduce.py
```

The runner compares each script's output with its recorded text after trimming outer whitespace. The expected last line is `11 verification scripts agree with their recorded outputs.` For the two examples alone, run `python3 -IB Checks/verify_sampling.py` and `python3 -IB Checks/verify_palm.py`.

| Calculation | Source | Recorded result |
| --- | --- | --- |
| Two-point comparison | [`verify_sampling.py`](Checks/verify_sampling.py) | [Output](Checks/sampling_checks.txt) |
| Finite risk bounds | [`verify_palm.py`](Checks/verify_palm.py) | [Output](Checks/palm_results.txt) |
| Second-order coefficients | [`verify_envelope.py`](Checks/verify_envelope.py) | [Output](Checks/envelope_results.txt) |
| Mixtures at finite sample sizes | [`verify_finite.py`](Checks/verify_finite.py) | [Output](Checks/finite_results.txt) |
| Pooled fits | [`verify_pooled.py`](Checks/verify_pooled.py) | [Output](Checks/pooled_results.txt) |
| Conditioning on one block | [`verify_leave.py`](Checks/verify_leave.py) | [Output](Checks/leave_results.txt) |
| 144 pooled blocks | [`verify_long_run.py`](Checks/verify_long_run.py) | [Output](Checks/long_run_results.txt) |
| Spherical moments | [`verify_sphere.py`](Checks/verify_sphere.py) | [Output](Checks/sphere_results.txt) |
| Signed products | [`verify_words.py`](Checks/verify_words.py) | [Output](Checks/words_results.txt) |
| Conditional trace bounds | [`verify_trace.py`](Checks/verify_trace.py) | [Output](Checks/trace_results.txt) |
| Noncommuting matrices | [`verify_log.py`](Checks/verify_log.py) | [Output](Checks/log_results.txt) |

The checks cover finite calculations. The uniform remainder and the general inequalities require mathematical review. I directed this research. OpenAI ChatGPT assisted substantially with the derivations, code, literature review and writing. I welcome corrections, independent calculations and references to earlier results.

[Comment on #7](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/7) · [All working papers](../papers/) · [Research portfolio](https://henryksobon300-code.github.io/my-work-henryk-sobon/#papers)
