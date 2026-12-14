# Exterior Border Strength: consolidated record and freeze (Rounds 62–69)

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: FROZEN for the P vs NP exploration. This is a preservation and dependency document, not a new research direction. The owner explicitly accepted the R69 proof after checking the alternating Smith/congruence normal form, integral evaluation extraction, double contraction and saturated-lattice specialization. The two requested clarifications are included below and in the R69 source. Owner audit does not imply independent external peer review or certify priority. No registry status is silently promoted. The separate R034/code-quartic automation is outside this branch freeze and was not modified.

## 1. Model and status

Let E=Lambda^2 V over F2, and mu:Lambda^2 E -> Lambda^4 V be exterior multiplication. Exact (2,2)-strength sigma(Q) is half the minimum alternating rank of a lift T with mu(T)=Q. For geometry use an algebraically closed characteristic-two field K, X_t={rank(T)<=2t}, Y_t=closure(mu(X_t)), and border strength bsigma(Q)=min{t:Q in Y_t}. Explicit binary examples are not automatically field-descent theorems. The working assumption VP_F2 != VNP_F2 is authorized by the owner, not independently verified here. All geometric results in R64–R69 and the cubic lower bound in R63 are unconditional; the claimed superpolynomial formal arithmetic lower bounds rely on that assumption.

R007 NP-completeness and R008 FPT (2^{O(t^4)} poly(n)) are project baseline claims, still PENDING AUDIT in MASTER.md. Their restored proofs and status are not altered by this archive. NP membership of exact binary strength is immediate from polynomial-size factors and coefficient verification. We accept the owner's strategic premise that the decision problem is NP-complete, while preserving the repository's audit qualification. The results below do not require R007 or R008.

## 2. Theorem inventory with source notes

Numbers R62–R69 here denote this conversation's hardness-magnification rounds, not the unrelated permanent registry IDs. Links are relative to proofs/.

| Round / source | Results retained | Scope and remaining caveats |
|---|---|---|
| [R62](HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT.md) | Fixed-width w, unknown-order multilinear ROABP exact reconstruction from a lexicographic Boolean-grid stream: one pass, 2^n poly(n) total time, poly(n) space, at most w^2 width-w output terms. Full whitebox PIT/skeleton/merge implementation over F2. DISJ on two such streams is easy. | Separate algorithmic manuscript, archived for completeness; output need not be a single OBDD or an optimal order. No short terminal decoder or worst-case update-time claim. 70 random reconstructions, 240 rank checks, 41 PIT checks; finite testing only. |
| [R63](HARDNESS_MAGNIFICATION_CUBIC_DIVIDED_POWER_VNP_TRANSFER_CHATGPT.md) | For independent a and cubic T, sigma(aT)>=h_gamma(T), via cancellation of the zero relation among quadratic products. If H has r triples then sigma(aT_H)=r iff its edges are pairwise disjoint. Lowest degree-m part of the formal extension of [sigma(aT_z)>=m] is the perfect 3-matching polynomial. Weighted exact-cover gadget proves its VNP-completeness. Formal StrengthDecision extension in VP iff VP=VNP over F2. | Exact-weight matching recognition g is in P and has the same VNP-hard homogeneous component; this blocks the general Boolean-to-formal transfer. No claim Dhat is in VNP unconditionally or that general matching number equals strength. |
| [R64](HARDNESS_MAGNIFICATION_LIFT_BIRATIONALITY_AND_PARITY_EVALUATION_CHATGPT.md) | Kernel support rank <=8r^2 for a kernel bivector of rank 2r, over every characteristic-two field. Geometrically high-minimum-rank support (>32t^2) gives unique rank<=2t lift and injective tangent map. Birationality for n>=2t(32t^2+2). No polynomial inverse on the dense cone or inverse regular at origin. Local inverse jets of degree k have poly(n,t,k) arithmetic circuits. Ordered factor-witness parity identically zero; n=4 monomial has 336 distinct rank-two lifts. F4 evaluation of ghat is parity-SAT complete in coordinate sense; fhat/Dhat logarithmic extension degree evaluation parity-hard, matching upper bounds conditional on decision collapse. | Generic uniqueness does not imply symbolic polynomial reconstruction. Fixed-field functional evaluation is not formal polynomial computation. No unique-lift SAT reduction or parity collapse assumed. |
| [R65](HARDNESS_MAGNIFICATION_DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE_CHATGPT.md) | gamma_t(Q)=product of the 2t factors for a rank-2t lift. For n>=12t, generically U=Ann_2(gamma_t(Q)); explicit six-variable blocks witness equality and injective mu on Lambda^2 U. Rational inverse with denominator degree D=2t(e-2t) binom(2t,2), numerator D+1, e=binom(n,2); size 2^{O(t)} poly(n), uniform construction. Weighted tripartite matching polynomial is VNP-complete; one designated gamma_t coefficient is VNP-hard even with supplied unique high-rank lift, including rational circuits on the dense image after division elimination. | Hard auxiliary coefficients are not a lower bound on the inverse. R66 supersedes the exponential circuit bound in its larger dimension regime only. |
| [R66](HARDNESS_MAGNIFICATION_THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION_CHATGPT.md) | For r=2t and n>=12r^2+14r=48t^2+28t, use (3,1) mixed-space images, (2,2) quotients and three-space intersection to reconstruct U and T by polynomial-size rational circuits on a nonempty fixed pivot chart. Exact YES/NO on this chart by verifying mu(T)=Q. Random parametric factors over large finite fields succeed with probability >=1-D/q for polynomial D. | No high divided powers computed. Generic inversion is now easy even when an auxiliary coefficient is conditionally hard. Pivot failure is inconclusive; no claim for all binary or all high-rank inputs. |
| [R67](HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md) | Compatible injective linear factor embedding plus fixed anchor injects all bounded lifts, thus cannot make every YES uniquely liftable. Full mixed observability implies minimum quadratic rank >=p. For binary n>=7, product-compatible injective L either maps into a common star with zero quartic map or is Lambda^2 g for variable injection g. Contraction bound bsigma(Q)>=ceil(h_gamma(i_v Q)/2). Explicit sigma=2t, bsigma=t; degree<=3 curve through R66 reference, nonzero first-order kernel residue. | Natural additive anchors and linear inflation fail, not all nonlinear or isolating reductions. Exact strength image not closed. Universal twofold conjecture refuted by R68. |
| [R68](HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP_CHATGPT.md) | Explicit binary Q_t=sum_i(ab_i P_i+ac_i R_i+b_i c_i d_i e_i) with private anchor rank B=288t^2+2: exact sigma=3t over F2 and K, bsigma=t. High-rank probe forcing plus alternating block rank identity proves lower bound. Every border-one Q over K is AB, AP+BR with AB=0 and independent A,B, or abP+acR+bcde with independent a,b,c (allow degeneracies). Thus optimal maximum actual strength on Y_1 is three in sufficiently large dimension. For pole order <=k, sigma<= (k+1)t. Triple family minimum pole order two. | No general factor-three theorem; closure of t-fold sum need not equal sum of closures. No binary descent of the full classification. |
| [R69](HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING_CHATGPT.md) | Simultaneous pole localization: for rank 2s<=2t Laurent lift, h pole pairs, D of dimension <=min(n,8s^2), Q=Q_reg+sum_(i=1)^h(F_i G'_i+F'_i G_i)+Q_D, F_i,F'_i in Lambda^2 D, Q_D in Lambda^4 D, sigma(Q_reg)<=s-h. Hence sigma(Q)<=s+h+floor(binom(dim D,2)/2)<=16t^4-2t^2+2t, independently of pole order and ambient dimension. Projection by D leaves actual strength <=s-h; strict border points allow decrease by at least one. | Owner proof audit accepted. Existence, not recovery of D from Q. Geometric closure over K, no general F2 descent. Border-two sigma>=7 would require genuine cancellation between two nonintegral product images. |

## 3. Dependency graph

- R53 (balanced skeleton reconstruction) + R61 (self-contained whitebox PIT special case) -> R62. This branch is independent of the exterior border results.
- R60/R61 distinguish the top exterior symbol from exact Boolean synthesis; R63 strengthens the formal-polynomial barrier, not a Boolean lower bound.
- R63 cubic divided powers + classical even divided-power identities -> R67 contraction bound and exact twofold gap -> R68 exact triple gap and classification. R63 weighted exact cover -> R65 tripartite matching polynomial and hard coefficient.
- R64 double contraction/kernel support -> R68 anchor lower bound; R64 local geometry -> R65 explicit rational inverse (R65 has its own proof of generic uniqueness). R65 hardness and inverse question -> R66 three-quotient alternative (does not use gamma_t).
- R66 pivot chart -> R67/R68 explicit boundary curves meeting the chart.
- R68 DVR arc/alternating normal form + R64 double contraction -> R69 simultaneous localization. R69 main bound uses no border-one classification; only its secondary border-two obstruction uses R68.
- VP_F2 != VNP_F2 -> conditional hardness of formal extensions/coefficients in R63–R66. No edge from these conclusions to Boolean StrengthDecision hardness, NP not subset P/poly, or P != NP.
- No dependence of R63–R69 on the pending R007/R008 proofs; the implication of a hypothetical polynomial-time worst-case strength decision algorithm to P=NP does depend on NP-hardness.

## 4. R69 audit clarification: integral extraction

The reductions of the 2s frame vectors are independent, so the chosen square evaluation matrix M(lambda) has invertible constant matrix M(0) over K. Hence det M(lambda) is a unit in R=K[[lambda]], and M(lambda)^(-1)=adj(M(lambda))/det M(lambda) has entries in R. This is stronger than invertibility over K((lambda)) alone.

For each pole factor A_i with exponent -k_i, coefficient extraction expresses lambda^(-k_i) A_i as an R-linear combination of the r chosen contractions of the lift T. The double contraction formula splits each into the integral double contraction of q=mu(T) and an error in Lambda^2 D_F. Multiplying by lambda^{k_i} gives A_i=L_i+lambda^{k_i} M_i, with M_i integral because its coefficients are entries of the integral inverse evaluation matrix and q is integral. Same for B_i. Consequently L_i is integral as well. Saturate D_F in the integral ambient lattice before taking its reduction D; this makes the specialization of the residual sum rigorous even when separate pole images are nonintegral. This is exactly the proof accepted by the owner; the clarification supplies the explicit unit-determinant step.

## 5. R69 literature comparison: Bik–Draisma–Eggermont–Snowden

Arthur Bik, Jan Draisma, Rob Eggermont and Andrew Snowden, *Uniformity for limits of tensors*, arXiv:2305.19866, https://arxiv.org/abs/2305.19866 , Sections 1.1, 1.7 and Theorem 1.2 (full HTML text checked).

Their characteristic-zero GL-variety argument proves a dimension-independent bound on the minimum pole/degeneration order for ordinary homogeneous polynomial strength, permitting factors of any complementary positive degrees in a symmetric algebra. A qualitative bound on actual strength follows by taking the specified coefficient of each product. It is important prior art for the idea of dimension-independent debordering. They do not provide the explicit polynomial dependence claimed in R69; their theorem itself concerns existence of a uniform order bound.

R69's distinctive contribution within the project is:
1. Characteristic two, exterior quartics, only (2,2) factors, rather than characteristic-zero symmetric mixed-degree strength.
2. Explicit dimension-independent actual-strength bound 16t^4-2t^2+2t, without a bound on the available degeneration order.
3. Stronger structural localization of all escaping pairs into a shared subspace of dimension <=8t^2, with the projected quartic having actual strength <=s-h.

Neither theorem subsumes the other as stated: R69 does not bound the minimal degeneration order, and the characteristic-zero framework is not directly applicable by reduction modulo two. This is a precise contribution comparison, not an exhaustive novelty or first-priority claim. The later work Bik–Draisma–Lampert–Ziegler, *Strength and partition rank under limits and field extensions*, arXiv:2502.10007, is related but concerns different strength/rank models; no direct transfer is asserted.

## 6. Open questions preserved, not activated

| Question | Status |
|---|---|
| General Boolean-to-formal transfer from small circuits for StrengthDecision | Open; universal compiler false under VP!=VNP by easy P controls |
| Polynomial-size rational inversion down to n>=12t | Open; R66 only quadratic dimension regime |
| All-input/high-rank finite-field recovery and worst-case-to-chart reduction | Open; compatible linear lift-preserving anchors obstructed |
| Exact geometric strength vs F2 descent | Open in general |
| Universal sigma<=3 bsigma | Open; twofold false, triple optimal at t=1 |
| Existence of border-two sigma>=7 | Open |
| Uniform intrinsic pole order for arbitrary t in this model | Open; R69 does not prove an order bound |
| Recover D from Q or recognize Y_t efficiently | Open; theorem existential |
| Sharper polynomial debordering bounds | Open, deliberately deprioritized |
| Full independent review, originality, proof-assistant verification | Incomplete |

## 7. Freeze decision and its exact rationale

The owner directs freezing this R62–R69 exterior-border branch. The project has established useful algebraic structure and algorithms but has no viable transfer from exterior strength to a general Boolean circuit lower bound. R60 gives only a restricted/top-component multiplicative-complexity connection; R61 provides a counterexample to equating top and exact synthesis, and R63–R66 make the formal/Boolean and auxiliary/inverse gaps concrete. NP-completeness of a decision problem alone is not a lower bound against its decision algorithms. Parameterized improvements, geometric debordering or stronger lower bounds on the *value* sigma(Q) do not imply P!=NP. A genuine polynomial-time worst-case decision algorithm, if NP-hardness is valid, would instead imply P=NP; a genuine superpolynomial-time lower bound on that NP-complete decision problem would imply P!=NP. Neither has been obtained. Thus the freeze is a strategic decision based on absence of a transfer mechanism, not a theorem that all future work on sigma is logically incapable of settling P vs NP.

Preserve all proof files. Do not initiate further exterior-border experiments, conjecture refinement or parameter optimization without explicit new owner direction. R62 manuscript remains independently available. This scope does not authorize changing other agents' files, MASTER/registry, or the distinct code-quartic automation. The Williams/locality decision and next candidate goals are recorded separately in BARRIER_ATLAS_CHATGPT.md.

## Auditor revision (2026-12-14, second AI audit, run 229)
Scope: whole file read. Audited: Section 4 (rederived against the R69 source), the arithmetic of all quoted bounds, the agreement of each inventory row with its source note, the logic of Sections 1 and 7. NOT audited: the proofs of the eight source notes of rounds 62 to 69 (no second audit exists for any of them), the normal form (1) and the specialization (2) of R69, the literature comparison of Section 5. No original text changed. No GAP and no ERROR found in what this file itself asserts.
1. Section 1: MINOR: 'unconditional' means 'without complexity assumption'; the listed results are reported results whose source notes have no second audit.
2. Section 2, R64 row: MINOR: the bound 8r^2 (kernel rank 2r) was not reconciled with the normalization 4s q(2s) of registry R003.
3. Section 2, R69 row: MINOR: the decrease by at least one at strict border points uses h >= 1 (stated in the source, not here).
4. Section 4: MINOR: the r coordinate evaluations must be chosen with invertible constant matrix (possible because the frame reductions are independent); a random choice often fails.

Tests: audits/scripts/audit_exterior_border_summary_pass1.py (336 and 315 lifts enumerated; double contraction identity; integral extraction over F2[[lambda]]; 16t^4 - 2t^2 + 2t). Details: audits/AUDIT_EXTERIOR_BORDER_STRENGTH_SUMMARY_CHATGPT.md. Verdict: second AI audit: no gap found in the summary itself; rounds 62 to 69 remain unaudited. Not PROVEN: AI audit only.
