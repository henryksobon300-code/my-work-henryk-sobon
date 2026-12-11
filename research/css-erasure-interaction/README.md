# Conditional erasure-interaction graphs of binary CSS codes
## Exact realizability, sharp dimension bounds, and screening of jointly harmful erasures

Henryk Soboń — independent researcher.

**Working paper · 10 December 2026 · author-side mathematical and computational evidence; independent specialist review and novelty assessment pending.**

### Abstract

For binary CSS codes, the logical dimension supported on a prescribed erased region defines a set function. We classify the signed graph of its mixed second differences at a fixed background and in one fixed logical sector. Every nontrivial component is either a positive complete multipartite graph or a negative clique. We prove the converse, including the exact minimum remaining logical dimension for any realizable graph on a prescribed coordinate set. A consequence is an exact procedure to screen two additional erasures that are individually correctable but jointly uncorrectable. We compare the procedure with an exhaustive signature-based scan and direct shortened-space rank calculations on bivariate bicycle codes. The contribution is a mathematically explicit characterization with a reproducible computational application; novelty and practical decoder-level benefit remain open.

### 1. Introduction and relation to previous work

Logical information supported on an erased region is an established object in quantum error correction. Haah and Preskill's cleaning lemma gives an exact complementary-region identity for opposite Pauli sectors [4](https://doi.org/10.1103/PhysRevA.86.032308). Delfosse and Zémor use ranks of restricted check matrices and examine rank submodularity and mixed derivatives in the quantum erasure setting [1](https://arxiv.org/abs/1205.7036). Set-function differences and interaction representations also have an established mathematical literature [6](https://doi.org/10.1287/moor.25.2.157.12225). Matroid quotients provide the standard combinatorial framework for comparing nested linear ranks [7](https://doi.org/10.1007/s00493-024-00085-4). These ingredients are background, not claims of novelty in this work.

The question addressed here is different: given a fixed erased background, which signed graphs can describe the local pair interactions of the logical dimension, and what minimum remaining logical dimension is required to realize such a graph? The answer gives a structural test for impossibility and an exact constructive converse. It also enables screening of additional pairs of individually safe erasures without evaluating every pair separately.

The contributions presented for review are:

1. An exact classification of signed pair-interaction graphs in one fixed sector and at a fixed background.
2. A sharp, attainable lower bound on the remaining logical dimension, together with a binary CSS construction on the specified coordinates.
3. An exact screening consequence for two additional erasures and a reproducible comparison of grouping versus pair scanning.
4. A contextual formulation of higher-order X/Z duality, explicitly derived from known results rather than advanced as a new theorem of physics.

The specific classification and exact minimum were not identified in our limited literature review. They may nevertheless be known or implicit in matroid theory; priority is not asserted.

### 2. Definitions

Let E be a nonempty finite coordinate set, V = F₂^E, and let H_X and H_Z be binary check matrices of arbitrary finite row counts, with |E| columns and H_X H_Zᵀ = 0. In the X sector put B = row(H_X) ⊆ C = ker(H_Z). Define k = dim C − dim B, V_A = {v in V : supp(v) ⊆ A}, and

    ℓ(A) = dim(C ∩ V_A) − dim(B ∩ V_A).

This is the dimension of the logical classes with a representative supported in A. The Z sector is obtained by interchanging the matrices throughout. Fix S ⊆ E and T = E ∖ S. For distinct i,j ∈ T define

    K_S(i,j) = ℓ(S ∪ {i,j}) − ℓ(S ∪ {i}) − ℓ(S ∪ {j}) + ℓ(S).

The graph G_S has vertex set exactly T and an edge ij with sign K_S(i,j) whenever this score is nonzero. Let h = k − ℓ(S).

### 3. Background: complementary-sector duality and higher differences

For a subset A of E, the CSS specialization of the cleaning lemma (Haah and Preskill, Lemma 2, Eq. (3), [4](https://doi.org/10.1103/PhysRevA.86.032308)) states

    ℓ_X(A) + ℓ_Z(E ∖ A) = k.

For S and U disjoint and r = |U| ≥ 1, define the mixed set difference

    Δ_U ℓ_X(S) = Σ_{A⊆U} (−1)^{r−|A|} ℓ_X(S∪A).

Put R=E∖(S∪U). The preceding identity implies

    Δ_U ℓ_X(S) = (−1)^{r+1} Δ_U ℓ_Z(R).              (D)

Indeed, substitute ℓ_X(S∪A)=k−ℓ_Z(R∪(U∖A)). The constant k cancels because U is nonempty. Re-index the sum by W=U∖A; its coefficient is −(−1)^|W| = (−1)^{r+1}(−1)^{r−|W|}. This gives (D) at every order. Thus odd-order differences preserve sign and even-order differences reverse sign, at the specified complementary backgrounds. Neither the cleaning identity nor the general set-difference operator is claimed as new; (D) is an elementary corollary in the notation of this paper. Changing the background rule generally invalidates it.

The accompanying [standalone verifier](verify.cjs) includes a deterministic supplemental check that generated 160 binary CSS instances with lengths 1–8 (20 per length; instances need not be distinct), tested 10,200 complementary-set identities and 186,600 mixed differences (orders 1–8), with zero discrepancies. Reversing the predicted sign caused 20,642 disagreements, and using the same rather than complementary background caused 29,520 disagreements. This is computational corroboration, not a priority claim or a substitute for the proof.

### 4. Main theorem: exact realizability and minimum dimension

Fix E, S, a nonnegative integer r, and any simple undirected signed graph G on T, whose edges carry signs +1 or −1. Then the following are equivalent:

1. G is exactly G_S of a binary CSS code on E, in one fixed sector, with h ≤ r.
2. Every connected component is an isolated vertex, an all-positive complete multipartite graph with at least two nonempty parts, or an all-negative clique of size at least two. Let m be the greatest number of parts of any positive component (m = 1 if absent) and c the number of nontrivial negative cliques. Then m ≤ 2^r and c + 1 ≤ 2^r.

Every actual score is −1, 0 or +1. In particular for a graph satisfying the structural condition the exact minimum remaining dimension, over all realizations on E at S, is

    h_min = max(ceil(log₂ m), ceil(log₂(c+1))).

A graph violating the structural condition has no realization. The result does not infer the actual h of a given code, does not combine sectors, and imposes no distance, geometry or sparsity constraints on the realizing code.

### 5. Proof

Let D = V/(B + V_S) and Q = V/(C + V_S), with the natural surjection f : D → Q. Let d_i and q_i = f(d_i) be the images of the i-th coordinate unit vector. The dimension formula gives, for U ⊆ T,

    ℓ(S ∪ U) − ℓ(S) = dim span{d_i : i ∈ U} − dim span{q_i : i ∈ U}.

Indeed, the rank of V_U modulo P + V_S is dim(P + V_S + V_U) − dim(P + V_S); expanding the two terms for P = B,C by the dimension formula gives the claimed identity. Moreover, dim ker f = dim(C + V_S) − dim(B + V_S) = h.

For binary vectors write e(a,b)=1 if a=b≠0 and 0 otherwise. This is the sum of the singleton ranks minus their pair rank. Consequently

    K_S(i,j) = e(q_i,q_j) − e(d_i,d_j).                         (1)

Positive edges require identical nonzero q labels and different d labels; partitioning that q class by its d labels gives a complete multipartite graph. Negative edges require identical nonzero d labels in the zero fibre of f, giving cliques. No vertex belongs to edges of both signs and different nonzero q classes have no edges between them. Each fibre has exactly 2^h elements; its zero fibre has 2^h−1 nonzero elements. Therefore m ≤ 2^h and c+1 ≤ 2^h.

Conversely set h₀ = max(ceil(log₂ m),ceil(log₂(c+1))) and let p be the number of positive components. Use label spaces F₂^p ⊕ F₂^h₀ and F₂^p with projection f'. In each positive component a assign labels (e_a,u), where e_a is the a-th unit vector and there is a distinct u for each part. For negative cliques assign distinct nonzero labels (0,u). Isolated vertices receive zero. Extend these labels linearly to d: F₂^T → F₂^p ⊕ F₂^h₀ and put B_T=ker d, C_T=ker(f'd). By (1) the resulting pair realizes G. Since d(C_T) is contained in ker f', its quotient dimension is at most h₀; the proved lower bound forces equality. Extend to E by B=B_T ⊕ V_S, C=C_T ⊕ V_S. Then ℓ(S)=0, k=h₀, and the same graph occurs at the prescribed S. A row basis of B and a row basis of C^⊥ give H_X and H_Z, which satisfy H_X H_Zᵀ=0 and have the stated kernels and row spaces. The construction also handles empty T. Since h₀≤r under condition 2, this completes both implications. ∎

### 6. Illustrative consequences and exact screening of pair-triggered logical loss

For example, suppose a signed graph consists of a positive complete tripartite component, two nontrivial negative cliques and any number of isolated vertices. Its minimum remaining logical dimension is max(ceil(log₂ 3), ceil(log₂ 3)) = 2. A code with one remaining logical dimension cannot realize the graph; the construction above gives one with two. A graph with a positive and a negative edge incident to the same vertex is unrealizable under the stated assumptions, regardless of the number of remaining logical dimensions. These are statements about the prescribed graph, not a reconstruction of a given code's actual logical dimension.

### 6.1 Pair screening

Assume the background S is correctable, i.e. ℓ_X(S)=ℓ_Z(S)=0. Restrict attention to candidates i for which S ∪ {i} is also correctable. For any two distinct such candidates, equation (1) and the defining second difference give

    K_S^X(i,j)=ℓ_X(S ∪ {i,j}),   K_S^Z(i,j)=ℓ_Z(S ∪ {i,j}).

Thus S ∪ {i,j} is uncorrectable if and only if ij is a positive edge in at least one sector. This is exact, without assumptions on a distribution of erasures. The union of two sector graphs is not asserted to obey the single-sector classification.

The necessary labels are obtainable by ordinary binary linear algebra from H_X and H_Z. Once those labels are computed, it suffices to group individually safe candidates by their nonzero q label and then by their d label within each group. Emit cross-part pairs and take the union of the two sectors. The output is precisely the set of jointly harmful pairs; no pairwise elimination is required. After signature computation, expected grouping and enumeration time with hash tables is O(|T|+P_X+P_Z), where P_X,P_Z count the emitted pairs in the respective sectors, with ordinary unit-cost label/hash accounting. Label bit lengths and the cost of linear algebra are not constant in general. A dense output still needs quadratic enumeration; alternatively the component partitions represent it implicitly.

### 7. Validation and performance

A direct verifier, not relying on the graph characterization, computes

    ℓ_X(A) = |A| − rank(H_Z[:,A]) − rank(H_X) + rank(H_X[:,E∖A]).

It exchanges X and Z for ℓ_Z. We compare all materialized output pairs and eligible counts between the grouping method, a quadratic scan sharing the exact same signatures, and repeated shortened-rank calculation. All candidates are screened using both sectors. Backgrounds are selected with fixed seed from several erasure sizes and only retained if correctable; deliberately selected prior positive witnesses are included separately. Background selection is not timed. Timings include label computation, filtering and output construction; group/scan times are medians of seven runs per case, direct times one run per case. The experiment is a local Python implementation comparison on known matrices, not a comparison to a specialized erasure decoder, a noise-threshold experiment or a representative hardware workload.

| Code | Backgrounds | Eligible pair occurrences | Harmful pair occurrences | Grouped (ms) | Scan (ms) | Direct (ms) |
|---|---:|---:|---:|---:|---:|---:|
| BB72 | 6 | 11,605 | 26 | 3.247 | 6.495 | 613.595 |
| BB144 | 8 | 49,087 | 292 | 12.642 | 29.489 | 7849.683 |
| BB288 | 8 | 199,742 | 6 | 44.666 | 107.300 | 94611.075 |
| Total | 22 | 260,434 | 324 | 60.555 | 143.284 | 103074.353 |

All 22 cases matched exactly, with 260,434 eligible pair occurrences and 324 harmful pair occurrences (not distinct physical pairs across backgrounds). The grouped implementation was 2.37× faster than the shared-signature scan in aggregate; it was 1702× faster than the deliberately simple repeated-rank reference. The latter is a correctness baseline, not a competitive decoder, and is not the headline comparison. The false insertion of an edge (0,1) in the BB72 empty-background case was rejected by the reference. No discrepancies were detected.

For a concrete positive control, the BB144 example has a 57-coordinate background S; adding coordinate 3 or 27 separately preserves correctability while adding both reveals one X-logical dimension. Indices are zero-based. This is an algebraic witness, not a measurement of quantum hardware.


### 8. Evidence, related work and limitations

The binary rank identity, sign classification, graph certificate, lower bound for fixed S, and optimal construction of commuting CSS matrices at S=∅ have been checked with Lean 4.19.0 and mathlib v4.19.0. The extension to a specified nonempty background and the pair-screening consequence above are algebraic arguments, not independently claimed as Lean-formalized theorems. The previous exhaustive enumeration of 6,363 nested binary space pairs and 59,809 signed graphs for n≤5, and independent end-to-end tests of 155 constructed graphs with 100,306 directly computed off-diagonal scores, found no discrepancy. Computational evidence supplements the universal proof.

Erasure shortening ranks and mixed derivatives of expected rank are treated in [1](https://arxiv.org/abs/1205.7036); the latter concern a rank function under a product erasure measure, not the present fixed-background signed difference of two ranks. Nested linear spaces and matroid quotients are standard [7](https://doi.org/10.1007/s00493-024-00085-4). Our graph is not the physical lattice graph used in surface-code erasure decoding [2](https://doi.org/10.1103/PhysRevResearch.2.033042) or the peeling graph of hypergraph-product codes [3](https://doi.org/10.22331/q-2024-08-27-1450). The bivariate bicycle matrices used for testing are existing constructions [5](https://arxiv.org/abs/2308.07915), not new codes. The specific classification and sharp realization bound were not identified in the scoped prior-art review, but could be previously known or implicit. Independent expertise in matroid quotients, quantum erasure decoding and relative generalized Hamming weights is needed before claiming originality. The result by itself establishes neither improved code distance nor faster production decoding.

### 9. Reproducibility and scope

The mathematical argument is self-contained. The accompanying [standalone verifier](verify.cjs) requires a JavaScript runtime (Node.js): run `node verify.cjs`. Tested with Node.js v24.22.3 (exit 0). It regenerates all nested binary subspaces through n=4, checks 8,790 fixed-background instances and 12,720 pair scores by direct support counts, and compares exact minima for all 908 signed graph/background candidates (164 realized, 744 impossible). Zero discrepancies were found. It also regenerates the 160 CSS instances for the higher-order check in Section 3, including both negative controls. The published verifier is an independent small-instance reproduction of the mathematical statements, not a replay of the BB timings in Section 7. The BB inputs, full benchmark scripts, and formal proof artifacts are archived by the author but are not included in this release. The larger historical results are author-side evidence, available for separately agreed review. The experimental evidence does not establish a speedup over a production decoder or hardware benefit. The fixed-background, fixed-sector and binary assumptions are essential to the exact stated minimum; for example, adding the two sector scores can give +2, and a nonbinary field changes the counting bound. A prescribed large minimum distance or sparsity constraint need not be attainable by the converse construction.

### 10. Conclusion

The logical-dimension interaction graph admits a precise structural description and a sharp realization bound. This supplies a certificate of impossibility for excluded graphs and a constructive inverse for permitted ones. The same description can be used to group jointly harmful erasure pairs at a correctable background. The theorem, proof and measured comparison are the basis for specialist review; originality relative to the full matroid and quantum-coding literature remains unresolved.

### 11. Follow-up research direction: dynamic erasure backgrounds (10 December 2026)

A further question for specialist review is whether successive background changes can be handled incrementally rather than recomputing all shortened-space ranks.

The quotient spaces D and Q of Section 5 admit a direct algebraic update when a coordinate t outside S is added to the background: the new spaces are naturally isomorphic to D/span(d_t) and Q/span(q_t), respectively. This follows from the third isomorphism theorem applied to the inclusion V_S ⊆ V_{S∪{t}}. The surviving coordinate labels are their images under these quotient maps; equation (1) then gives the updated graph. This is a consequence of standard linear algebra, not a claim of a new general quotient theorem.

The signed graph alone does not determine the next graph, even with the same remaining logical dimension: take B=0, S=∅ and, on four coordinates, C=span(1110) or C=span(1101). Both initially have no pair edges and h=1. Adding coordinate 3 to S produces a positive edge between coordinates 1 and 2 in the first case but not in the second (coordinates numbered from 1).

A separate preliminary author-side exhaustive calculation over nested binary subspaces through four coordinates compared 12,510 surviving pair-score updates against direct supported-space dimension counts, with zero discrepancies. This supplemental experiment is not part of the published verify.cjs replay.

Open questions: Can incremental state maintenance outperform established dynamic binary-rank or erasure-decoding methods at realistic code sizes? Can useful structural invariants predict the onset of logical loss? The computational advantage, novelty and applicability to practical decoders are unestablished. Independent feedback and relevant prior art are particularly welcome. No private framework implementation is included.

### 12. Finite-field extension (11 December 2026)

The main theorem extends to nested linear spaces over any finite field F_q, where q is a prime power. Keep the definitions of supported quotient dimension, fixed background, and signed pair interaction from Section 2, replacing F₂ by F_q. The signed graph classification is unchanged, but the sharp dimension bound becomes

    h_min = max(ceil(log_q m), ceil(log_q(1 + (q−1)c))).

Here m and c have exactly the same meanings as in Section 4.

**Proof.** In the quotient map f:D→Q of Section 5, replace equality of nonzero vectors by equality of their one-dimensional spans. The singleton-rank sum minus pair rank is one precisely when the two vectors are nonzero and parallel. Thus positive components are complete multipartite graphs arising from nonzero projective points in Q, partitioned by projective lift classes in D. Negative components are cliques corresponding to distinct projective points of ker f. Mixed-sign components remain impossible.

For a fixed nonzero projective point in Q, normalize its lifts to have one fixed nonzero image. Each projective lift class then has exactly one normalized representative in a fibre of cardinality q^h. The kernel itself has (q^h−1)/(q−1) projective points. Consequently m ≤ q^h and c ≤ (q^h−1)/(q−1), giving the stated lower bound.

Conversely, at the predicted minimum h, use independent target directions for the positive components and distinct kernel offsets within each component, distinct projective kernel points for the negative cliques, and zero labels for isolates. As in Section 5, take the kernels of the label map and its projection, then extend both subspaces by V_S. The resulting residual quotient dimension is at most h; the necessary lower bound forces equality. This proves attainability for every prime power q. Orthogonal check spaces follow by taking row bases of B and C^⊥.

A simple control illustrates why merely changing the base of the binary logarithms would be incorrect: five negative cliques over F₃ require h≥3, since a two-dimensional kernel has only four projective points.

Author-side computational corroboration: 600 generated graphs over prime fields q=2,3,5,7, with 285,903 pair scores checked by modular rank elimination and all constructed residual dimensions matching the formula. No discrepancies were observed. This supplemental experiment is not part of the binary verifier linked above; the proof applies to prime powers more generally. Projective point counting is classical; the originality of this specific sharp graph-realization formulation remains subject to specialist review.

### Author and research-assistance note

AI assistance was used for mathematical development, computational checks, literature search and drafting. The author is responsible for the claims and their attribution. This is a working paper, not a peer-reviewed publication, and no DOI or endorsement is claimed.

### References (clickable DOI/arXiv links)

1. N. Delfosse and G. Zémor, Upper bounds on the rate of low density stabilizer codes for the quantum erasure channel, Quantum Information and Computation 13, 793–826 (2013), [source](https://arxiv.org/abs/1205.7036).
2. N. Delfosse and G. Zémor, Linear-time maximum likelihood decoding of surface codes over the quantum erasure channel, Physical Review Research 2, 033042 (2020), [source](https://doi.org/10.1103/PhysRevResearch.2.033042).
3. N. Connolly, V. Londe, A. Leverrier, N. Delfosse, Fast erasure decoder for hypergraph product codes, Quantum 8, 1450 (2024), [source](https://doi.org/10.22331/q-2024-08-27-1450).
4. J. Haah and J. Preskill, Logical-operator tradeoff for local quantum codes, Physical Review A 86, 032308 (2012), [source](https://doi.org/10.1103/PhysRevA.86.032308).
5. S. Bravyi et al., High-threshold and low-overhead fault-tolerant quantum memory, Nature 627, 778–782 (2024), [arXiv:2308.07915](https://arxiv.org/abs/2308.07915); [public construction repository](https://github.com/sbravyi/BivariateBicycleCodes).
6. M. Grabisch, J.-L. Marichal, M. Roubens, Equivalent representations of set functions, Mathematics of Operations Research 25(2), 157–178 (2000), [DOI](https://doi.org/10.1287/moor.25.2.157.12225).
7. C. Benedetti-Velásquez, K. Knauer, Lattice Path Matroids and Quotients, Combinatorica 44, 621–650 (2024), [DOI](https://doi.org/10.1007/s00493-024-00085-4), Section 2.2.
