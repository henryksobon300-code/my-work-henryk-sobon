# Covariance limits in volume-sampled least squares

[Read the 12-page working paper](Volume_sampling_covariance_limits.pdf) · [Discuss the calculations in #5](https://github.com/henryksobon300-code/my-work-henryk-sobon/issues/5) · [Earlier eight-page note](Volume_sampling_note_v2.pdf)

Henryk Soboń · Sandefjord, Norway · 20 December 2026

What can happen to the covariance of an ordinary least-squares fit when a tiny change in the design gives a formerly impossible sample positive probability?

**Rounding correction, 22 December 2026.** On [page 10](Volume_sampling_covariance_limits.pdf#page=10), the second diagonal entry for h = (3, 3, −3, −3, 1) rounds to 0.166668. The [original version](https://github.com/henryksobon300-code/my-work-henryk-sobon/blob/b8814dfc1d762b136437541de097fd7aec09c4ce/research/volume-sampling/Volume_sampling_covariance_limits.pdf#page=10) displayed 0.166667. The limiting covariance remains I₂/6.

## Start with eight rows

In [Rhee, Byun and Seo, §7.4, equation (157)](https://arxiv.org/pdf/2608.26877v3#page=32), a block rotation changes the limiting trace for five of eight rows from 3/4 to 5/4. Theorem 8 (page 9) considers other rotations around the same doubled basis. The full Gram matrix, row leverages, response, full fit and loss stay fixed. The proposed range of limiting traces is **[3/4, 9/4]**.

| Rows retained | Original design | Block rotation | Mean limit over directions | Largest limit |
|---:|---:|---:|---:|---:|
| 5 | 3/4 | 5/4 | 3/2 | 9/4 |
| 6 | 1/2 | 2/3 | 2/3 | 1 |
| 7 | 1/4 | 1/4 | 1/4 | 1/4 |

Page 10 gives both numerical examples. For a different family, Figure 1 on page 7 illustrates why the smallest and largest limits alone can miss gaps in the attainable set.

## Reproduce the checks

Use Python 3.10 or later with assertions enabled. Both scripts use only the standard library. From this directory run

```sh
python3 verify_rotations.py
python3 verify_appendix.py
```

- [Rotation check](verify_rotations.py) enumerates each subset at two rational perturbation scales, including the original block rotation and the paths in Sections 9–10. The path labelled `mean` is a deterministic path attaining the predicted mean in the limit. Fits and weights use exact arithmetic. Displayed decimal traces are rounded.
- [Appendix A](verify_appendix.py) checks the covariance identity and both hyperplane counts. The expected output is `1206 31356 7608 72360` for full-rank designs, indexed subsets, singular subsets and design–size–response combinations, respectively.

## Related work and status

[Singular subsets in volume sampling, version 2](Volume_sampling_note_v2.pdf) develops the earlier inverse-moment and covariance formulas (pages 1–4). Pages 5–7 study expected effective resistance when extra edges are added to a uniform spanning tree. The current paper develops the covariance question further. It uses the number of retained rows as its index, while the earlier note counts omissions.

These are working drafts for independent assessment. The computations test finite cases. They do not establish the general theorems or priority. Henryk Soboń set the research direction. OpenAI ChatGPT developed the arguments, checks, literature comparison and text with substantial autonomy. The paper includes a disclosure on page 11.
