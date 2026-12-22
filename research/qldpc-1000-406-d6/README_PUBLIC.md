# Exact distance of the 1,000-qubit CSS code

For the fixed matrices of the code constructed by @hirobumii, the minimum logical weights in the X and Z sectors are both six. Hence **d_X = d_Z = d = 6**.

The [original code and weight-six witnesses](https://github.com/unitaryfoundation/qldpc-challenge/pull/3863) establish the upper bound. Henryk Soboń supplied the [lower-bound proof](PROOF.md). The code author independently checked the argument, formalized it in Lean and contributed the formal certificate in [PR #4226](https://github.com/unitaryfoundation/qldpc-challenge/pull/4226), merged on 30 October 2026.

[Wynik, dowód i instrukcja po polsku](WYNIK_I_PROCEDURA.md)

## Check the result

1. Download and extract the [public verifier ZIP](../../MathemaSpace_D6_PUBLIC.zip). It includes the frozen input, the proof, a Python verifier, the reference output, a checksum manifest and attribution files.
2. From the extracted directory, run the following command with Python 3.10 or later. It uses only the standard library and writes to a separate directory so the reference output is preserved.

```sh
python3 independent_check.py --math-only --out rerun
```

3. Compare `rerun/independent_check.json` with `results/independent_check.json`. Both ranks must be 297. The checker validates both weight-six witnesses, tests 4,950 pairs in each sector and rejects the identity permutation in the negative control.
4. Read the case analysis in [§3 of the proof](PROOF.md). It shows why the checked graph conditions exclude errors of weight one through five. The separate Lean formalization is linked in the merged PR above.

The claim concerns this code and these matrices. It gives no circuit-level performance guarantee. Keep the included license and attribution with the source input.
