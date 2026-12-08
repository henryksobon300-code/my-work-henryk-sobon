# SciPy #26747 — current source replay, 2026-12-08

Actual Git refs fetched from upstream: main 133009c5234df21fe5865ee918284647161bca36; PR head 404632ccb54ba99d01fdac0ff5bc31aa9a8142bc.

Git blob hashes: base implementation 762158e0d86ff92293a9f181b1ad444bd02706c9; PR implementation 7ccab1ab8265fc5b3eb8e6c71b2d77ec5d4533c0; PR tests ced00b959d1692a0ac967a0089c0f5b2b343b006. Diff matches the two changed files in the PR.

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 installed runtime, pytest 9.2.0. Loaded exact source files via importlib and replaced scipy.sparse.csgraph.laplacian before tests. Ran unchanged PR test module.

- PR: 1202 passed, 1 unrelated pytest plugin deprecation warning.
- Base: 49 failed, 27 passed, 1126 deselected, using -k 'requested_wide_dtype or wide_dtype_product or normalized_unsigned or copy_false_preserves or float_output'.
- Thus all 76 selected cases pass on PR, including 9 new float-output cases.

This is local source-level verification, not a full SciPy build or upstream CI approval. AI assisted execution and documentation. Maintainer review remains outstanding.
