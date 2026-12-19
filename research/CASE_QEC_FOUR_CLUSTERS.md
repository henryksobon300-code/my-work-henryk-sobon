# Four qLDPC code-equivalence clusters

**Finding reported by:** Henryk Soboń  
**Independent maintainer correction:** 3 October 2026

The qLDPC Challenge had flagged four pairs of catalogue entries as possible duplicates. In [issue #2643](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643) I supplied an explicit relabelling of the physical qubits for each pair. After relabelling, the X and Z stabilizer row spaces of the two entries in each pair matched. This established that each pair represented one code.

## How the project used the result

Vincent Russo [independently verified the four matches](https://github.com/unitaryfoundation/qldpc-challenge/issues/2643#issuecomment-5970310657). His [research note](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/fieldnotes/2026-10-03-four-duplicate-pairs-by-permutation.md) and the [permutation records](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/research/audits/permutation_equivalences.json#L1-L4) identify me as the finder of the four permutations.

- In [PR #2701](https://github.com/unitaryfoundation/qldpc-challenge/pull/2701), Russo documented the [“One code, one entry” rule](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/CONTRIBUTING.md#one-code-one-entry). His [checker](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/research/audits/permutation_equivalence.py) reads the exact file versions from Git so that anyone can repeat the checks after a duplicate is removed. The [tests](https://github.com/unitaryfoundation/qldpc-challenge/blob/e1d62e3c600ab39c5c34e4f64d95e3fcc43898e7/research/audits/test_permutation_equivalence.py) also check that an incorrect relabelling fails.
- In [PR #2702](https://github.com/unitaryfoundation/qldpc-challenge/pull/2702), Russo applied the rule and removed four duplicate entries.

I supplied the equivalence evidence. Russo authored both changes, which the project merged on 3 October 2026.

[All results](RESULTS_INDEX.md) · [Portfolio](../README.md)
