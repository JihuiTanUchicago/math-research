## Research audit checkpoint 10: deterministic reference-lift approximation

This iteration addresses the reference-lift construction identified as a central unresolved dependency in checkpoint 9. A useful partial result is an exact algorithm for the bounded-support case, together with an obstruction to treating bounded decomposition strength as bounded ambient support.

### 1. Intrinsic support can be recovered deterministically

Let Q belong to Λ⁴V. Define its intrinsic support U(Q) as the span of all triple contractions of Q by elements of V*.

**Theorem.** U(Q) is the unique smallest subspace U of V such that Q belongs to Λ⁴U.

**Proof.** If Q belongs to Λ⁴U, every triple contraction belongs to U. Consequently, U(Q) is contained in every ambient support of Q.

Conversely, choose a basis of V adapted to U(Q). Suppose a nonzero coefficient of Q corresponds to a four-element basis subset containing a vector outside U(Q). Contract Q by the three dual basis vectors corresponding to the other three elements of that subset. The resulting vector has a nonzero coordinate outside U(Q), contradicting the definition of U(Q). Therefore every nonzero coefficient of Q is supported entirely inside U(Q), proving that Q belongs to Λ⁴U(Q). Uniqueness follows from minimality. QED.

The support is computable by Gaussian elimination on the matrix of the contraction map Λ³V* → V. Its construction requires only polynomial time in the ambient dimension.

### 2. Exact support reduction preserves decomposition strength

**Theorem.** If Q belongs to Λ⁴U for a subspace U of V, its quadratic-product strength computed in ΛU equals its strength computed in ΛV.

**Proof.** Every decomposition inside ΛU is also a decomposition inside ΛV, giving one inequality.

For the converse, choose any linear retraction π: V → U whose restriction to U is the identity. Exterior powers of π induce an algebra homomorphism ΛV → ΛU. Applying this homomorphism to an arbitrary decomposition Q = Σ AᵢBᵢ gives Q = Σ π(Aᵢ)π(Bᵢ), with no increase in the number of products. Taking minimum lengths proves equality. QED.

Unlike arbitrary quotient-based compression, this reduction is exact because the retraction fixes Q.

### 3. A certified deterministic algorithm for bounded intrinsic support

Let d = dim U(Q). After computing U(Q), express Q in a basis of that space. Enumerate ordered lists of 2r quadratic factors in Λ²U(Q), and verify whether their paired products sum to Q.

There are 2^{2r binom(d,2)} possible lists. Consequently, the unrestricted quadratic-product decision problem admits an exact deterministic algorithm with running time

2^{O(rd²)} poly(n).

This is an unconditional FPT result for the combined parameter (r,d). It also produces a feasible reference lift of rank at most 2r whenever one exists.

In particular, if d = O(r^{3/2}), the running time becomes 2^{O(r⁴)} poly(n). If d = O(r²), it becomes 2^{O(r⁵)} poly(n).

These are restricted-input results, not a proof of the claimed general FPT algorithm.

### 4. Counterexample: intrinsic support is unbounded even at strength one

Take V with basis x₁,y₁,…,xₘ,yₘ,z,w. Define

A = Σᵢ xᵢyᵢ, B = zw, Q = AB.

For every m≥1, Q is nonzero and has quadratic-product strength exactly one.

Nevertheless, its intrinsic support is all of V. Contracting by the dual vectors corresponding to yᵢ,z,w produces xᵢ. Contracting by xᵢ,z,w produces yᵢ. Contracting by x₁,y₁,w produces z, and contracting by x₁,y₁,z produces w.

Thus dim U(Q)=2m+2, which is arbitrarily large while r=1 remains fixed.

This refutes any general strategy that attempts to derive a parameter-bounded intrinsic ambient support directly from bounded quadratic-product strength.

It does not contradict the earlier multiplication-kernel support theorem. That theorem bounds the support of differences between low-rank lifts, rather than the support of the quartic form itself.

### 5. Cumulative theorem ledger additions

| Result | Audit status |
|---|---|
| Intrinsic support characterization by triple contractions | Proved |
| Polynomial-time intrinsic support recovery | Proved |
| Exact decomposition-strength preservation under support retraction | Proved |
| Deterministic 2^{O(rd²)} poly(n) algorithm | Proved |
| Restricted 2^{O(r⁴)} poly(n) algorithm for d=O(r^{3/2}) | Proved |
| Parameter-bounded intrinsic support for arbitrary strength-r forms | Refuted, already at r=1 |
| General parameter-bounded reference-lift construction | Unresolved |
| General deterministic FPT algorithm | Unresolved |
| Unrestricted quartic NP-completeness | Unresolved |

The previously established mixed-factor hardness results, deterministic high-rank reconstruction, multiplication-kernel support theorem, global uniqueness criteria, and conditional residual-search algorithm remain in the cumulative ledger.

### 6. Updated dependency graph and research direction

The new certified branch is:

Triple-contraction map → intrinsic support recovery → exact support retraction → bounded-support exhaustive reconstruction.

The counterexample blocks the extension from bounded strength to bounded intrinsic support. Therefore, the general algorithm must distinguish high-rank quadratic directions, which can have unbounded ambient support, from low-rank residual ambiguities, which admit the previously established parameter-bounded support theorem.

The next priority is a mixed-rank reconstruction theorem that isolates recoverable high-rank directions while retaining an exact representation of the residual problem. This is more promising than attempting further unconditional ambient compression of Q itself.

### 7. Audit limitations

This iteration used the preceding conversation checkpoints as the cumulative research record. The new proofs and counterexample are explicit algebraic arguments. No separate historical archive was retrieved, no computational certificates were executed, no fresh scholarly literature was verified, and no persistent manuscript files were generated. The restricted algorithm is certified by its proof, but the general FPT claim and originality assessment remain unresolved. The complete research package is not ready.
