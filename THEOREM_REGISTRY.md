# Theorem registry

Identifiers are permanent. Baseline numbers 1–16 map to R001–R016. Source B
is the user's Chinese consolidation of 2026-11-28 in the originating conversation.
Source A is [audit checkpoint 10](sources/audit-checkpoint-10.md).
Source C is the [continuous research report](sources/continuous-research.md).
Unless specified, provenance is B, proof evidence is a synopsis, independent
audit is unrecorded, and novelty is unassessed. “Source review” records the
user's account of prior review. No entry has been promoted to PROVEN.

| ID | Statement as supplied, with scope or missing definitions | Dependencies and proof evidence | Complexity | Status and source review |
|---|---|---|---|---|
| <a id="r001"></a>R001 | If \(Q=\sum_{i=1}^t A_i B_i\), any \(x,y\in V^*\) give \(\iota_y\iota_xQ=L+E\), where \(L=\sum_i(A_i(x,y)B_i+B_i(x,y)A_i)\) lies in the factor span and \(\operatorname{rank}E\le4t\). | Leibniz expansion gives \(2t\) cross products of linear factors. Complete second-party proof: [basic identities, Part A](proofs/BASIC_IDENTITIES.md). | Rank bound \(4t\). | PENDING AUDIT. Source review reports no gap found. Second-party proof written, round 308. |
| <a id="r002"></a>R002 | For \(W\subseteq\Lambda^2 V\) of dimension \(d\), each functional on \(W\) admits a representative in \(\Lambda^2 V^*\) of rank at most \(2q(d)\), where \(q(d)=\max\{r:r(r+1)/2\le d\}\). | Minimal-rank representative with cross-block perturbations in an affine space of invertible matrices. The invoked dimension bound is at most \(r(r-1)/2\). Second-party tests in round 309 found no counterexample for \(n=6\) (`experiments/a-strength/r309.py`, `r309b.py`); related literature in [LITERATURE](LITERATURE.md). Complete second-party proof conditional on the cited theorem on affine spaces of nonsingular matrices: [low-rank representative](proofs/LOW_RANK_REPRESENTATIVE.md). | Representative rank \(O(\sqrt d)\). | PENDING AUDIT. Source review reports no gap found. Tested and proved conditionally by a second party (round 309). |
| <a id="r003"></a>R003 | If \(T\in\ker\mu\) has rank \(2s\), every element of its support in \(E\) has alternating rank at most \(4s q(2s)\). The order in \(s\) is claimed tight. | R001, R002. Apply \(T\) to a low-rank representative. Sharpness uses a rectangular matrix multiplication identity whose construction is missing. Complete second-party proof of the upper bound, conditional through R002: [kernel support rank](proofs/KERNEL_SUPPORT_RANK.md). | \(O(s^{3/2})\). | PENDING AUDIT. Source review reports no gap found. Second-party proof of the upper bound written, round 310; tightness not examined. |
| <a id="r004"></a>R004 | If a shortest length-\(t\) decomposition has support \(U\) of minimum nonzero alternating rank \(>8t\), its lift is unique among lifts of rank at most \(2t\). | Difference has rank \(2r\le4t\), and its support meets \(U\) in dimension at least \(r\). The half-dimension lemma supplies a nonzero element of rank at most \(4r\) in this intersection. [Outline](proofs/high_rank_uniqueness.tex). Second-party partial reconstruction: [half-dimension note](proofs/HALF_DIMENSION.md) proves the intersection bound and the lemma for dimension at least \(r+1\); the boundary case of dimension exactly \(r\) with \(r\ge2\) is open there. | Uniqueness threshold \(8t\). | PENDING AUDIT. Source review reports no gap found. Round 311: proved by a second party except in one boundary configuration. Round 312: boundary configuration closed; complete second-party proof in the same note, using only R001. |
| <a id="r005"></a>R005 | Under the same decomposition model, minimum nonzero rank \(>16t^2+8t\) permits recovery of the support and decomposition. | Rank-gap decoding, coordinate inversion \(D=P^{-\top}JF\), and injectivity of multiplication on \(\Lambda^2U\). [Outline](proofs/coordinate_inversion.tex). Second-party reconstruction with complete proof: [rank-gap decoding](proofs/RANK_GAP_DECODING.md), using R001 and the half-dimension lemma. | \(2^{O(t)}\operatorname{poly}(n)\). | PENDING AUDIT. No specific review record in B. Reconstructed and proved by a second party, round 313; agreement with the original procedure unconfirmed. |
| <a id="r006"></a>R006 | For disjoint variable spaces \(X,Y\), \(A_i\in\Lambda^2 X\), independent probes \(B_i\in\Lambda^2Y\), \(k=2s+r\), let \(\widehat Q=Q_X+\sum_i A_iB_i+\sum_{j=1}^sB_{2j-1}B_{2j}\). If the probe span has minimum rank \(>4(t+s)q(2t+2s)+4tq(2t+k)\), the source claims \(\sigma(\widehat Q)\le t\iff\sigma_{\bmod U_{\rm rad}}(Q_{\rm res})\le t-s-r\). Exact definitions of the two residual objects and any additional hypotheses require the original proof. | R002, R003. Separate pure \(X\), pure \(Y\), and mixed factors. Eliminate both low-rank interferences with probe duals. Vectors \(J\beta^\top\lambda_i\) have Gram matrix \(J_{2s}\oplus0_r\). Extend to a symplectic basis. Probe construction \(B_i=\sum_j u_jv_{j+i}\) has constant nonzero rank \(2\ell\) via polynomial multiplication. Setting \(A_i=0\) gives additivity with a sufficiently high-rank block; that special case now has an independent proof as R028. | Probe threshold above. | PENDING AUDIT. Source review reports no gap found. Round 321: the case \(A_i=0\) reproved by a second party (R028); the general statement is unaudited because its definitions are missing. Round 322: a reconstruction with explicit definitions and a complete proof, with a quadratic threshold, is registered as R029. |
| <a id="r007"></a>R007 | Unrestricted strength decision is claimed NP-complete via reduction from 3-SAT with \(m\) clauses, \(t\le86m\), \(n=O(m^{3/2})\). | R004, R006 and a linear-syzygy argument. Rank one of \(\left[\begin{smallmatrix}1&a\\ b&c\end{smallmatrix}\right]\) enforces \(c=ab\). Two modules per clause, linear consistency, finite-field anchor forms of rank \(2\ell\) with \(\ell>4s\), and guards \(pq+p'q'\), \(rs+r's'\) in \(Q^*=\sum(P_i+A_i)(R_i+B_i)+yzC_0\) modulo an ideal. Reverse direction uses anchor uniqueness, bidegrees \((3,1),(2,2)\), and coefficients of guarded monomials to force local factors before reading the \(yz\) matrices. | Source reports transfer \(2^{g(86m)}\operatorname{poly}(m)\) for nondecreasing \(g\), or use \(\max_{t\le86m}g(t)\) without monotonicity. No ETH claim recorded. | PENDING AUDIT. B reports no gap found. A calls unrestricted hardness unresolved. |
| <a id="r008"></a>R008 | General deterministic decision and reconstruction for degree-four exterior strength over \(\mathbb F_2\), parameterized by \(t\). | R001 and five steps in [FPT source](proofs/general_fpt.tex). Full historical proof unavailable. A records a separate restricted algorithm and an unresolved reference-lift route. Steps 1 and 2 proved by a second party in round 314: [clustering and skeleton](proofs/FPT_STEP1_CLUSTERING.md). Step 3 proved by a second party in round 315: [gauge normalization](proofs/FPT_STEP3_GAUGE.md). Step 4, round 316: existence proved and an explicit universal family constructed into dimension \(O(t^2\log t)\) rather than \(O(t^2)\): [universal projection](proofs/FPT_STEP4_PROJECTION.md). Step 5 proved in round 317: [extension](proofs/FPT_STEP5_EXTENSION.md). Complete second-party proof with running time \(2^{O(t^4\log t)}\operatorname{poly}(n)\), summarized in [FPT summary](proofs/FPT_SUMMARY.md); the exponent \(2^{O(t^4)}\) is not confirmed; no independent review. Update of the same day: with the alternative step 4 supplied from the originating conversation and audited in [FPT_STEP4_ALTERNATIVE](proofs/FPT_STEP4_ALTERNATIVE.md), the running time \(2^{O(t^4)}\operatorname{poly}(n)\) follows. | Claimed \(2^{O(t^4)}\operatorname{poly}(n)\). | PENDING AUDIT. B reports no gap found in material reviewed. A records the general claim as unresolved. |
| <a id="r009"></a>R009 | Effective obstruction dimension \(d(t)\) is claimed at most \(2^{O(t^2\log t)}\). Original definition of \(d(t)\) required. | Related to R008. Minimum-rank candidates have unique rank-preserving extensions which fail. Enlarge the anchor via simultaneous nonvanishing of residuals. Claimed increase at least two per round, at most \(12t^2+1\) rounds. | Dimension bound above. | PENDING AUDIT. Source review reports no gap found. |
| <a id="r010"></a>R010 | For exterior divided powers \(\gamma_j\), \(\sigma(Q)\ge h_\gamma(Q)=\max\{j:\gamma_j(Q)\ne0\}\). | \(\gamma_j(AB)=j!\gamma_j(A)\gamma_j(B)\) and the generating function for a sum of \(t\) products has degree at most \(t\). Complete second-party proof: [divided-power bound](proofs/DIVIDED_POWER_BOUND.md). | Strength lower bound. | PENDING AUDIT. Source review reports no gap found. Second-party proof written, round 307; it awaits review by someone other than its author. |
| <a id="r011"></a>R011 | For \(A\in\Lambda^2V\), \(\sigma(\gamma_2(A))=\lfloor\operatorname{rank}A/4\rfloor\). For elementary exterior sums \(S_j\), \(S_4=\gamma_2(S_2)\) and the stated slice-type strengths equal \(\lfloor n/2\rfloor-1\); original dimension range and slice conventions needed. | R010. Odd coefficient \((2j)!/(2^jj!)\) relates iterated divided powers. Upper bound uses \(\gamma_2(p_1+p_2+R)=(p_1+R)(p_2+R)+\gamma_2(R)\). Slice bound uses a quotient killing all linear factors. Complete second-party proof of the first statement only: [basic identities, Part B](proofs/BASIC_IDENTITIES.md). | Exact values above. | PENDING AUDIT. Source review reports no gap found. Second-party proof of the first statement written, round 308. |
| <a id="r012"></a>R012 | If \(F_1\cdots F_k\ne0\) for quadratic exterior forms, each translate of their span contains at most \(\sum_{i=0}^r\binom{k}{i}\) forms of rank at most \(2r\). Bound claimed sharp. | Nonzero top product implies independence of products of a fixed degree. Degree-\((r+1)\) Boolean coefficients of \(\gamma_{r+1}(A+\sum x_i F_i)\) give degree reduction on low-rank points. | Counting bound above. | PENDING AUDIT. Source review reports no gap found. |
| <a id="r013"></a>R013 | Under full saturation, linear syzygies have dimension at most \(2k\) and share a factor support. Exact saturation and support conventions require the original source. | Maximal-rank relation gives symmetric \(w_{ij}\) in \(F_i=A_i+\sum_j x_jw_{ij}\). Uses the exterior determinant identity, independent diagonal forms, vanishing of an external block, and simultaneous diagonalization of internal operators. | Dimension bound \(2k\). | PENDING AUDIT. Source review reports no gap found. |
| <a id="r014"></a>R014 | Exact strength remains NP-hard under \(h_\gamma\ge(1-\varepsilon)\sigma\) for the reported near-saturation regime. Fix the admissible \(\varepsilon\) range from the original reduction. | R006, R007, R010. Padding with an additive high-rank block. | NP-hard as reported. | PENDING AUDIT. Source review reports no gap found. |
| <a id="r015"></a>R015 | For alternating forms \(F_i\), \(c=\min\{\dim S:F_i\in S\wedge V\ \forall i\}\). For two, \(c=\frac12\operatorname{rank}_{\mathbb F_2(z)}(M_1+zM_2)\). For three, threshold decision is claimed NP-complete, while the stated zero-cost common-Lagrangian case is in P. For arbitrary length, a deterministic factor-two approximation is claimed. The zero-cost normalization needs its original definition. | Two uses Kronecker form and inverse pencil representation. Three uses vertex cover and symplectic degeneration to a coordinate transversal with no rank increase. Common-Lagrangian test uses even multiplicities of self-dual simples under the source's module setup. Approximation quotients by successive images. | P / NP-complete / P / factor two in the respective regimes. | PENDING AUDIT. Hardness and Lagrangian case reviewed per B. Inverse pencil proof and formula unseen. |
| <a id="r016"></a>R016 | Maximum rank in the source's entangled matrix space is claimed polynomial for two square-zero operators and NP-complete for three. Exact space construction and field assumptions require the source. | Max-Cut reduction using star blocks and irreducible polynomial labels. Two-operator algorithm source missing. | P / NP-complete. | PENDING AUDIT. Hardness reviewed per B. Polynomial algorithm proof unseen. |
| <a id="r017"></a>R017 | Near-saturation deterministic algorithm with deficit parameter \(\Delta\), whose formal definition and hypotheses require the original source. | Source B mentions a two-stage proof which the reporter had not seen. | Claimed \(2^{O(t^3+t^2\Delta^2)}\operatorname{poly}(n)\), with polynomial factor requiring confirmation. | PENDING AUDIT. Proof not retrieved. |
| <a id="r018"></a>R018 | Intrinsic support of \(Q\in\Lambda^4 V\) is the span of its triple contractions, is minimal, and is computable in polynomial time. Retraction to this support preserves strength. | A §§1–2 contain source proofs. | Polynomial in \(n\) to find support. | PENDING AUDIT. Source theorem and proof retained. |
| <a id="r019"></a>R019 | If \(Q\) has intrinsic support of dimension \(d\), exact deterministic strength decision and reconstruction for threshold \(t\) take \(2^{O(td^2)}\operatorname{poly}(n)\). | R018. Full source proof in A §3. | \(2^{O(t^4)}\operatorname{poly}(n)\) when \(d=O(t^{3/2})\). | PENDING AUDIT. Source proof retained. |
| <a id="r020"></a>R020 | Intrinsic ambient support cannot be bounded by strength alone. | A §4 gives the counterexample \((\sum_{i=1}^m x_i y_i)zw\), of strength one and support \(2m+2\). | Unbounded dimension. | REFUTED refers to the proposed parameter-only bound. |
| <a id="r021"></a>R021 | Over \(\mathbb F_2\), in eight variables \(a,b,c,d,z_1,\dots,z_4\), take \(D=\langle ac,ad,bc,bd,ab+cd\rangle\). The degree-six quotient by the ideal generated by \(D\) has dimension one; no surjection to six variables kills \(D\). Tensor powers of the four-variable block give a one-dimensional top quotient in degree \(2k\) with a unique nonzero dual certificate of support \(4k\). | C §§1–6 preserve proof text, with a dependency on the historical exterior-pairing and quotient-map equivalence. The source also reports an experiment for \(k=1\). | Explicit finite example and scalable construction. | PENDING AUDIT. Source proof retained. |
| <a id="r022"></a>R022 | Notation for R022–R026: for a squarefree cubic \(T\) over \(\mathbb F_2\) and a new variable \(a\), put \(s(T)=\sigma(aT)\); \(T_G=\sum_{e=vw}x_e u_v u_w\) for a graph \(G\). Claim: \(s(T_{C_5})=3\). | Source D = [Claude session log](sources/claude-session/NOTES.md), summary in [THEOREMS](sources/claude-session/THEOREMS.md). 7,236 of the 7,321 killers of dimension 3 and 4 are excluded by linear algebra (graded first and second order tests); 85 by exact SAT with RUP proofs checked by a separate checker. Code in [experiments/a-strength](experiments/a-strength/). | Finite computation. | PENDING AUDIT. Computer-assisted; self-audited only. |
| <a id="r023"></a>R023 | \(s(T_{C_5}+xuv)=4\) (\(C_5\) plus a disjoint edge). | Source D. Exact SAT with the project's own CDCL solver over killer arrangements; no checked proofs. The graded tests are weak here (NOTES §6ki). | Finite computation. | PENDING AUDIT. Solver-trusted. |
| <a id="r024"></a>R024 | \(s(\det_3)=2\), \(s(\det_3+xuv)=3\), \(s(\det_3+\det_3')=4\) on disjoint variables. | Source D (NOTES round 244, [ADDITIVITY](sources/claude-session/ADDITIVITY.md)). Killer enumeration and first-order linear algebra; SAT with RUP proofs as second confirmation. | Finite computation. | PENDING AUDIT. Self-audited only. |
| <a id="r025"></a>R025 | \(s(T_{C_5}\oplus T_{C_5})\ge5\) for two disjoint five-cycles; hence the value is 5 or 6 (\(6=2\,s(T_{C_5})\)). | R022 data (killer lists). [Self-contained proof](proofs/DIRECT_SUM_2C5.md): symplectic arrangement lemma, graded first and second order tests, shape classification of killers of a direct sum, exhaustive case table, 1,196 + 281 exact SAT instances all re-verified by an independent encoder and RUP checker; second-order tester cross-checked by an independent implementation. | Finite computation (about \(1.4\times10^8\) killers up to symmetry). | PENDING AUDIT. Computer-assisted; self-audited in rounds 285–299; no independent review. |
| <a id="r026"></a>R026 | \(T_{C_5}\oplus T_{C_5}\) has no 5-product decomposition whose linear forms span a 6-dimensional space with a 4-dimensional radical (one product with two forms, four with one form each). | R025 methods. First order exhaustive (15 representative pairs × 651 subspaces, 378 survivors), then exact SAT, all unsatisfiable (NOTES §6km, §6kn). | Finite computation. | PENDING AUDIT. Own solver, no checked proofs. |
| <a id="r027"></a>R027 | First-order obstruction: a 5-product decomposition of \(T_{C_5}\oplus T_{C_5}\) whose forms span a 6-dimensional killer \(K_1+K_2\) with a 2-dimensional radical requires \(K_1\) or \(K_2\) to be a vertex cover \(\langle u_i,u_{i+1},u_{i+3}\rangle\). | R025 methods (killers of dimension 6 are split). Exhaustive linear algebra: 10 non-cover representative pairs × 651 subspaces × 28 forms = 182,280 cases, annihilator test plus span test, no solution and no undecided case (NOTES §6kp, `r302.py`). | Finite computation, solver-free. | PENDING AUDIT. Self-checked only. |
| <a id="r028"></a>R028 | Additivity with a high-rank block. Let \(V=X\oplus Y\), \(Q_X\in\Lambda^4X\), \(P=\sum_{j\le s}B_{2j-1}B_{2j}\) with \(B_k\in\Lambda^2Y\) independent and every nonzero element of their span of rank \(>R\), \(t=\sigma(Q_X)+s\). If \(R\ge32t^2\) then \(\sigma(Q_X+P)=\sigma(Q_X)+s\); assuming the cited theorem (T), \(R\ge8t\,q(4t)\) suffices. Every minimal lift splits off the block. | R001 (unconditional version); R003 (conditional version). [Proof](proofs/ADDITIVITY_HIGH_RANK.md). This is the case \(A_i=0\) of R006, reproved without the original source. | Thresholds \(32t^2\), resp. \(O(t^{3/2})\). | PENDING AUDIT. Written by a second party in round 321; checked by its author only. |
| <a id="r029"></a>R029 | Probe gadget (reconstruction of R006). With \(X,Y\) disjoint, \(A_i\in\Lambda^2X\), independent probes \(B_i\in\Lambda^2Y\) (\(i\le k=2s+r\)) whose span has minimum nonzero rank \(>R\), \(\widehat Q=Q_X+\sum_iA_iB_i+\sum_{j\le s}B_{2j-1}B_{2j}\), \(Q_{\rm res}=Q_X+\sum_{j\le s}A_{2j-1}A_{2j}\), \(U_{\rm rad}=\langle A_i:i>2s\rangle\) of dimension \(r_0\), \(\sigma_{\rm mod}(Q_{\rm res})=\min_{C_i\in\Lambda^2X}\sigma(Q_{\rm res}+\sum_{i>2s}A_iC_i)\): always \(\sigma(\widehat Q)\le s+r_0+\sigma_{\rm mod}(Q_{\rm res})\), with equality if \(R\ge8(\sigma(\widehat Q)+s+r)^2\); hence for \(R\ge8(t+s+r)^2\), \(\sigma(\widehat Q)\le t\iff\sigma_{\rm mod}(Q_{\rm res})\le t-s-r_0\). | R001 only. [Proof](proofs/PROBE_GADGET.md). The definitions of the residual objects are reconstructed; agreement with the original R006 is unconfirmed. | Threshold \(8(t+s+r)^2\) (registry value for R006 is \(O(t^{3/2})\)). | PENDING AUDIT. Written by a second party in round 322; checked by its author only. |
| <a id="r030"></a>R030 | Divided-power bound modulo an ideal: for \(Q\in\Lambda^4V\), \(A_i\in\Lambda^2V\) and \(I=(A_1,\dots,A_r)\), if \(\gamma_j(Q)\notin I\) then \(\sigma(Q+\sum_iA_iC_i)\ge j\) for all \(C_i\in\Lambda^2V\). | R010 (and its Lemmas 2, 3). Proof in [hardness route notes](proofs/HARDNESS_ROUTE_NOTES.md), Lemma M. The same file refutes equality between strength modulo decomposables and a MinRank quantity by a four-variable example. | Lower bound computable by linear algebra in degree \(4j\). | PENDING AUDIT. Written by a second party in round 323; checked by its author only. |
| <a id="r031"></a>R031 | Graph instances. For a graph \(G\) on \(N\) vertices, \(p_i=x_iy_i\), \(Q_G=\sum_{i<i'}p_ip_{i'}\), \(A_e=x_ix_{i'}\) for edges: \(\lfloor\alpha(G)/2\rfloor\le\sigma_{\rm mod}(Q_G)\le\operatorname{mr}(G)/2\), where \(\operatorname{mr}(G)\) is the minimum rank of an alternating matrix with ones on all non-adjacent pairs; and \(\operatorname{mr}(G)\le2\) iff the complement of \(G\) is 3-colourable. Computed: \(\sigma_{\rm mod}(Q_{C_7})=2\). | R010, R030. [Proof](proofs/GRAPH_STRENGTH_MOD_IDEAL.md); scripts `r324.py`, `r324b.py`. The same file states a reduction from 3-colourability to strength that is conditional on an open claim (Claim X). | Explicit bounds. | PENDING AUDIT. Written by a second party in round 324; checked by its author only. No NP-hardness is claimed. |


## Recovery update: R002, R003, R006, R007 and HARD02

Historical rows above are preserved. The following evidence supersedes their descriptions of missing source material, but does not change their independent-review status.

| ID | Recovered evidence / current statement | Status |
|---|---|---|
| R002 | [R006 sharp forcing §1](proofs/R006_SHARP_FORCING.md) uses Quinlan (2011), whose arbitrary-field dimension bound is explicitly stated in the published abstract, including F_2. Thus the cited theorem is no longer an unresolved hypothesis. | PENDING AUDIT |
| R003 | [R006 sharp forcing §2](proofs/R006_SHARP_FORCING.md): upper bound \(4a q(2a)\) now has its classical external dependency identified. Tightness remains unaudited. | PENDING AUDIT |
| R004 | Final theorem of [HALF_DIMENSION](proofs/HALF_DIMENSION.md) applies to any reference rank-2t lift satisfying the minimum-rank condition, without circular minimality assumptions; used in R007. | PENDING AUDIT |
| R006 | [Full proof](proofs/R006_SHARP_FORCING.md): \(Q_{\rm res}=Q_X+\sum_{j\le s}A_{2j-1}A_{2j}\), \(U_{\rm rad}=\langle A_i:i>2s\rangle\), radical-index forms independent, \(t\ge s+r\); threshold \(4(t+s)q(2t+2s)+4tq(2t+k)\) restored, with explicit O(t^{3/2}) probes. | PENDING AUDIT |
| R007 | [Full proof](proofs/R007_LINEAR_HARDNESS.md): 3-SAT with m clauses, \(t\le86m\), \(n=O(m^{3/2})\); exact t vs t+1 gap with probes chosen at t+1. Main Paper I hardness route. R029 also gives the linear budget with \(n=O(m^2)\). Only unconditional runtime transfer is stated. | PENDING AUDIT |
| HARD02 | [Full independent proof](proofs/HARD02_CLIQUE_HARDNESS.md): CLIQUE → separate-budget bipartite vertex cover → tensor subspace cover → relative QPD → unrestricted QPD. Elementary threshold; original \(t=O(N^8)\), \(n=O(N^{16})\); shared padding variant \(t=O(N^4)\), \(n=O(N^8)\). Alternative proof only. | PENDING AUDIT |

## Explicit lower-bound program (LB identifiers)

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB01 | For any homogeneous quartic formal polynomial f over F_2, exterior quotient strength σ(πf) is at most its arithmetic multiplicative complexity. | Ideal induction; adaptation of two-slice decomposition; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md). | PENDING AUDIT |
| LB02 | Uniform random quartic strength exceeds cn² with probability 1−2^{-Ω(n⁴)} for every fixed c<(1−sqrt(2/3))/4; universally σ≤n²/6+O(n). | Support counting and three-way partition; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md). | PENDING AUDIT |
| LB03 | For a four-partite quartic tensor T, σ≤R_{2,2}(T)≤6σ; ordinary second-contraction and wedge-multiplication rank-ratio methods give only constant bounds. | Multidegree projection and explicit strength-one calibration; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md). | PENDING AUDIT |
| LB04 | Pair-color rules with c classes and symmetric coefficients h give σ≤floor(rank(A)/4)+rank(C)/2, with A=Σ h_ii A_i and alternating C_ij=h_ij+h_ii h_jj. In particular XOR planes have σ=O(n). | R010, R011, alternating normal form; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md); 210 random identity checks and n=4..32 XOR certificates. | PENDING AUDIT |

Phase B pilot: exact σ(S4)=floor(n/4), verified n=4..10; both seven-variable XOR and cyclic AP quartics have h_gamma=1 and σ=2 by complete one-product enumeration and explicit two-product witnesses. Larger cases are certified intervals, not exact unless lower and upper bounds match. See proof note and experiments/exterior-lb.

## Explicit lower-bound program: Phase B second batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB05 / historical Theorem M | σ(zT)≥h_gamma(T) for a fresh linear factor z and cubic T. In particular σ(zΣ a_i b_i c_i)=m for m disjoint triples, although h_gamma of that quartic is 1. | Historical Claude NOTES §6bd (round 56); [reproof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md). This is a duplicate, not a new result. | RECOVERED; prior audit status unchanged |
| LB06 | For Q=Q_0+zT with σ(Q)≤t, γ_j(T) lies in the ideal generated by γ_ℓ(Q_0) for ℓ≥j−t, whenever j>t. In particular σ(Q)≥h_gamma(T)−h_gamma(Q_0). | R010; extends historical Theorem M; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md), 120 planted ideal-membership checks. | PENDING AUDIT |
| LB07 | For odd n≥9, the cyclic four-term AP quartic is not in the image of LB04's natural pair-sum color rule A_s=Σ_{i+j=s}x_ix_j. Does not rule out arbitrary linear-strength decompositions. | Translation averaging and doubling graph; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md), exact linear elimination for odd n=5..19. | PENDING AUDIT |

Updated finite results: XOR8=XOR9 has exact strength 2; AP8 has exact strength 2. XOR10∈[2,3], AP9∈[2,3], AP10∈[2,4]. All upper certificates checked directly; solver unknown and failed randomized searches do not establish lower bounds. See Phase B proof and experiments/exterior-lb.

## Addendum, round 329 (Claude research session)

| ID | Statement | Evidence | Status |
|---|---|---|---|
| R032 | For n = 8 the XOR-plane quartic and the cyclic arithmetic-progression quartic both have σ = 2 (hence also the XOR quartic for n = 9). | Lower bound: divided-power height 2 (R010). Upper bound: explicit two-product witnesses found by SAT and verified by multiplication; [note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A_AUDIT.md), `experiments/a-strength/r329.py`, `r329b.py`, `r329_results.txt`. | PENDING AUDIT |

Note on R009 (round 330): a reconstructed precise definition of \(d(t)\) is recorded in [proofs/R009_DEFINITION.md](proofs/R009_DEFINITION.md) (least \(d\) such that every \(Q\) with \(\sigma(Q)>t\) has a linear image in \(\mathbb F_2^d\) of strength \(>t\)). Not confirmed against the original wording; the bound of R009 remains without a proof in the repository; status unchanged.

## Exterior lower bounds: Phase B follow-up and Phase C initial batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB08 | For every m divisible by 6, an explicit four-partite quartic on 4m variables has σ=2 and all three balanced flattening ranks m². | Companion-matrix construction, determinant lemma, eigenvalues, γ₂ certificate; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md). Six numerical rank checks. | PENDING AUDIT |
| LB09 | For odd prime p, Q_p=Σ_{a,b} x_a y_b z_{a+b} w_{a+2b} over F_2 has all balanced ranks p² and p≤σ(Q_p)≤p². | Pair projections of the code, Theorem M, monomial upper bound. [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md). | PENDING AUDIT |
| LB10 | For Q_p, h_gamma≤p−2, so σ−h_gamma≥2; exact heights 1,3,5 for p=3,5,7. | Involution, extension of near-perfect matchings, exact parity enumeration. [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md). | PENDING AUDIT |
| LB11 | For Q_p and G its code-translation group, the minimum balanced rank sum with each of the three components G-invariant equals p²; G-invariant exterior lifts have half-rank≥p²/6; any lift with half-rank t and orbit size d satisfies td≥p²/6. | Fourier dual code, submatrix rank, odd orbit averaging. [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md). Does NOT prove unrestricted superlinear strength. | PENDING AUDIT |

## Addendum, round 330 (Claude research session)

| ID | Statement | Evidence | Status |
|---|---|---|---|
| R033 | Contraction criterion: if σ(Q) ≤ t, every subspace Φ of Λ²V* of dimension ≥ 2t+1 contains a nonzero φ with rank Q(φ) ≤ 2t·rank φ. It can certify at most σ ≥ n/4. Also: partition-rank and bias methods certify at most n/6, rigid decompositions (R004) at most n/8. | [proofs/LOWER_BOUND_METHODS_NOTES.md](proofs/LOWER_BOUND_METHODS_NOTES.md); depends on R001. | PENDING AUDIT |

Note on R032 (round 331): the same statement was obtained concurrently by the owner (Phase B table, commit 3daf9d7) with different witnesses; both sets verify. R032 is therefore a duplicate confirmation, not a separate result.

## Phase C second batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB12 | For the four-partite MDS candidate Q_p, σ(Q_p)≤(p²+1)/2, with a translation-invariant lift; applies to odd-sized index-one orthogonal arrays of strength two. | R010 and all-off-diagonal alternating lift; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md). | PENDING AUDIT |
| LB13 | W=span(F_c), S=W+span(B,D) as in LB12. μ is injective on Λ²W and has a two-dimensional kernel on Λ²S. Every lift of Q_p in Λ²S has rank p²+1, without a symmetry assumption. | Rectangle reflections, SL_2 transitivity over odd prime field, repeated multidegrees; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md); exhaustive linear elimination p=3,5,7. | PENDING AUDIT |
| LB14 | Any binary three-component balanced decomposition of Q_p with rank sum R has at least max(0,(p⁴/R−p²)/4) distinct off-code cancellation positions. Over a Fourier splitting field, p²≤Σ_i s_i r_i for charge support sizes s_i. Exterior lifts of half-rank t have R≤6t. | Sparse matrix rank lemma and Fourier charge bijection; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md). Necessary conditions, not unrestricted superlinear bound. | PENDING AUDIT |

## Phase C third batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB15 | For any complementary partition ij|kl and at most two pure group indices P, the exact minimum half-rank of a Q_p lift supported in W+E_ij+E_kl+Σ_{r∈P}E_rr is (p²+1)/2. With two pure groups this space has half the full quadratic-space dimension. | Rectangle reflections, midpoint propagation, cancellation of two identical balanced components; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md); 54 projected linear-system checks. | PENDING AUDIT |
| LB16 | For odd prime p a rank-two alternating pair-block K formed from the identity and cyclic shift has rectangle reshuffling rank p²−p, and rank(K+K^Γ)=p²−p+2. A single outside factor direction can generate such a residual, but this is not a counterexample to the actual lift rank-drop conjecture. | Centralizer dimension, direct sum of images; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md); exact checks at ten primes. | PENDING AUDIT |

## Addendum, round 332 (Claude research session)

| ID | Statement | Evidence | Status |
|---|---|---|---|
| R034 | For the MDS candidate \(Q_3\) (n = 12): \(3\le\sigma(Q_3)\le4\) and \(R_{2,2}(Q_3)=5\). | Upper bounds: explicit witnesses verified by multiplication. \(R_{2,2}\ge5\): 15 UNSAT instances (own solver, not proof-checked). Lower bound 3: LB09. [note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01_AUDIT.md), `experiments/a-strength/r332*.py`. | PENDING AUDIT |

## Phase C fourth batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB17 | At p=3, S0=W+E12+E34+E22+E44, 501 of the 511 nonzero E∈E13 give exact restricted strength 5 in S0+span(E); remaining ten have interval [4,5]. Other pure-block placements have different projected-rank distributions. | Complete affine projected-fiber enumeration; [proof and scope](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md); phase_c4_check.py. | PENDING AUDIT |
| LB18 | R034's verified rank-eight Q3 lift cannot have its rank reduced by a single rank-two kernel perturbation. Its support contains no independent pair of quadrics with zero product. | 255 exhaustive annihilator checks and elementary Schur complement; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md). Local only. | PENDING AUDIT |

## Phase C fifth batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB19 | The R034 rank-eight lift H* has an eight-dimensional support U with injective μ on Λ²U. For all L⊆U of dimension 1,2,3, μ(Λ²U)∩LE=μ(L∧U). Every extension of U by one arbitrary direction has exact restricted strength four. | Complete elimination on 255, 10795, 97155 subspaces and principal-block argument; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md). | PENDING AUDIT |
| LB20 | A nonzero single product in μ(Λ²U) has a rank-two lift in Λ²U; every extension of U by two arbitrary directions has exact restricted strength four. | One-dimensional degree-four multiplication kernel, divided-square recovery and block elimination; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md). | PENDING AUDIT |
| LB21 | Any rank-six lift H' of Q3 has dim(Supp(H')∩U)≤2, hence rank(H'+H*)≥10. All three-direction extensions of U retain exact restricted strength four. | Isotropic case via LB19, nonisotropic case via 13 triple candidates, 43 relative single-product decisions, all excluded; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md). | PENDING AUDIT |

These finite results do not close the ordinary strength interval [3,4].

## Phase C sixth batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB22 | For any quartic Q with γ₂(Q)=0 and rank-six lift with support S, QABC=0 for every A,B,C∈S. For every plane J=span(A,B)⊆S, S⊆K_J=Ann_E(QAB) and Q∈μ(Λ²K_J). | Symplectic completion and divided-square identity; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md). | PENDING AUDIT |
| LB23 | Every rank-six Q3 lift shares at most one support dimension with the known R034 support U. Thus any four-direction extension retains restricted strength four; rank(H'+H*)≥12 for any rank-six lift H'. | All 10795 planes: 3324 dimension exclusions, 7470 image exclusions, one exceptional plane excluded in both symplectic cases by quotient slices; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md). | PENDING AUDIT |
| LB24 | Sixteen of the 28 nonzero one-dimensional group projections of Q3 have cubic divided-power height three (odd-weight functionals). Every rank-six lift support must project injectively under all sixteen. Of the 255 nonzero vectors of U, f0+f1 is excluded by these tests. | Matching parity and exact finite computation; [proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md). | PENDING AUDIT |

No global rank-six exclusion: ordinary σ(Q3) remains in {3,4}.

## Phase C seventh batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB25 | For the three nine-variable cubic slices of Q3, the minimum common quadratic generator dimension κ satisfies 4≤κ≤5. | Structural lemma and exhaustive 9550572 normalized bases; five-product certificate. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md). | PENDING AUDIT |
| LB26 | Any rank-six Q3 lift, under any whole-group deletion, has projected support dimension ρ and pure lift rank r in {(4,2),(4,4),(5,4),(6,6)}. In rank two the pure lift factors have combined linear support ≤4. | LB25, symplectic restriction and zero-product normal form. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md). | PENDING AUDIT |

## Phase C eighth batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB27 | For any rank-six Q3 lift, the support kernel of every whole-group deletion is isotropic; pure rank r=2ρ−6. | Symplectic completion and full-height coordinate slice. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md). | PENDING AUDIT |
| LB28 | Every rank-six Q3 lift has (ρ,r)=(5,4) or (6,6) under each whole-group deletion. The (4,2) case is impossible. | Complete seven-slice compatibility enumeration, shared decomposable pure factor and all 1179576 second-factor classes; independent check of final 36 failures. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md). | PENDING AUDIT |

## Phase C ninth batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB29 | For four independent quadrics on F2^9 satisfying FG=DE, common linear support has dimension ≤8 and their span has minimum nonzero rank ≤4. | Analytical rank-two and 4D-pencil cases, alternating Kronecker classification and exhaustive 160781 independent quadruple representatives. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md). | PENDING AUDIT |
| LB30 | For a rank-2t lift with image Q and support S, μ_j(Λ^j S) lies in the ideal of divided powers γ_l(Q), l≥j−t for j>t. In particular μ_j=0 for j>t+h_gamma(Q). | Extension of R010/LB06 cancellation. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md). | PENDING AUDIT |
| LB31 | In Q3's (5,4) case the pure rank-four kernel support lies in Λ² ker λ for some nonzero λ∈W*. With b_i=λ(a_i)=0 for all three coefficients of the pure-zero factor, c=ι_λ C0 must satisfy the contraction triple quotient test; exactly 7914 (λ,c) pass this necessary test. Joint quartic multiplication by T0,T1,T2 has kernel dimension 45. | LB29–LB30, exact elimination and contraction enumeration. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md). | PENDING AUDIT |

## Phase C tenth batch

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB32 | In case (5,4), for λ annihilating the four-dimensional pure kernel support, b=0 and K=ker λ/<c>, the three contraction images must belong to a projected kernel support. When their span D has dimension three, its possible extensions are enumerated by zero-product pairs or the seven radical lines and linear product equations. | Symplectic completion and exact elimination: 3465 of 7914 pairs excluded. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md). | PENDING AUDIT |
| LB33 | In the same b=0 branch, c≠0 and dim D=2 are necessary. All 7704 dimension-three pairs surviving LB31 excluded, leaving 210 dimension-two pairs in 12 symmetry orbits. | Complete projected cover, graph recovery and 7616 inconsistent joint linear systems. [Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md); experiments/exterior-lb/phase_c10/. | PENDING AUDIT |

## Q3 decision FROZEN by owner; R034 generalization is the sole active task

3 ≤ σ(Q₃) ≤ 4，倾向 4；已排除交叠维数 ≥ 2 的情形、秩零与秩二纯 lift、秩四纯核 b = 0 分支的三维收缩像；剩余情形见归档。

The owner reports checking LB19, LB20, LB22, LB23; LB30's idea accepted. Do not promote other claims to fully independently audited. Graph-lift recovery in LB33 uses the same mechanism as R008 step 5 (FPT_STEP5_EXTENSION.md); no independent new-technique designation. All earlier evidence and unresolved branches are retained; Q3 decision is not to be continued.

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB34 | The archived R034 witness is a three-row cyclic gadget plus one correction at p=3. For primes p≥5, σ(Q_p)≤(floor(p/3)+1)p+floor(p/3)+2=p²/3+O(p), giving an improved quadratic leading coefficient over LB12. | [Explicit identity and proof](proofs/R034_GENERALIZATION_01.md); verified p=5,7,11,13,17,19,23,31. | PENDING AUDIT |

Exact second original solver witness coefficients not archived; the distinct symmetry-transformed control is not represented as that witness. No subquadratic bound or lower-bound improvement.

## Addendum, round 340 (Claude research session)

| ID | Statement | Evidence | Status |
|---|---|---|---|
| R035 | Orbit-gadget criterion for \(Q_p\): for pure quadrics \(P,P'\) with \(\operatorname{Tr}(PP')=0\), the rows covered by the orbit of one product \((\sum x_a\lambda_a+P')(\sum x_a\mu_a+P)\) are exactly the \(a\) with \(T_a\in\operatorname{Tr}(WP)+\operatorname{Tr}(WP')\); all corrections lie in \(\Lambda^2X\otimes I_2\), \(\dim I_2=(9p-3)/2\). Hence \(m\) rows per \(k\) orbit products give \(\sigma(Q_p)\le kp\lceil p/m\rceil+(9p-3)/2\). | [proofs/R034_GENERALIZATION_CLAUDE_01.md](proofs/R034_GENERALIZATION_CLAUDE_01.md); searches r349, r350 (maximum found: 3 rows per product). | PENDING AUDIT |

## Addendum, audit session run 5 (2026-11-30)

| ID | Note | Status |
|---|---|---|
| R002 | Second AI audit: no gap found. (T) verified exhaustively over F2 for sizes up to 4; R002 needs no cited theorem for d <= 9. [Audit](audits/AUDIT_LOW_RANK_REPRESENTATIVE.md) | PENDING AUDIT (unchanged) |
| R003 | Second AI audit: no gap found; no cited theorem needed for s <= 4. [Audit](audits/AUDIT_KERNEL_SUPPORT_RANK.md) | PENDING AUDIT (unchanged) |
| R028 | Second AI audit: theorem, no gap found; Remark 2 of the proof file was false as written and is corrected (gap repaired). [Audit](audits/AUDIT_ADDITIVITY_HIGH_RANK.md) | PENDING AUDIT (unchanged) |

## R034 generalization: code parameter test and subforms

| LB35 | In normalized LB34 pure template F=y0 z0, G=y0 z1+z0 w_t, allowing arbitrary mixed linear coefficients and corrections of x-degree >=2, the exactly covered row labels are {0}, 1 iff t=1, -1 iff t=λ−1. Up to moving-group relabeling, maximum three for harmonic cross ratios {2,-1,1/2}, two otherwise. | [Analytic proof and p=11,13 exact checks](proofs/R034_GENERALIZATION_03.md). Not an arbitrary pure-factor bound. | PENDING AUDIT |
| LB36 | Simplified three-row harmonic gadget has corrections x_(c−1)x_c Y_(c−2), x_(c−1)x_(c+1) Y_(c+3), x_c x_(c+1) J. At p=5 the Y factors coincide, giving three-row strength ≤7 and full Q5 strength ≤12 after sharing J with the two-row gadget. | [Explicit identity and verified products](proofs/R034_GENERALIZATION_03.md). | PENDING AUDIT |
| LB37 | For k nonempty consecutive rows, σ≥p, exact for k=1. If a rank-2t lift has γ_(t−1)(Q)=0, then γ_(t−2)(Q)ABC=0 on its support (t≥2); general divided-power identity Pγ_(t−1)(Q)=γ_t(Q) for symplectic-pair products P. These necessary conditions have not increased the p=5,7 row lower bounds. | [Proof and computed heights](proofs/R034_GENERALIZATION_03.md); generalization of LB22, no independent claim of priority. | PENDING AUDIT |

| R036 | Problem (\(\star\)) (subspaces on lines of \(\mathbb Z_p^2\), \(e_{i+j}\) in the sum at each point) computes the balanced rank of \(Q_p\) for decompositions invariant under a translation subgroup of order \(p\) fixing a variable group; two-class version has total dimension \(\ge2p^2/(p+1)\); minimum 6 at p = 3; solutions of cost 15 at p = 5 (two and three classes). Expected \(\Theta(p^2)\) (heuristic). | [proofs/R034_GENERALIZATION_CLAUDE_01.md](proofs/R034_GENERALIZATION_CLAUDE_01.md) sections 5, 6; r352, r353. | PENDING AUDIT |

| R037 | Restricted-model lower bound: every lift of \(Q_p\) invariant under the order-\(p\) translation subgroup fixing a variable group has half-rank \(\ge\frac p6\rho_p\ge\frac1{12}p^{1+\log_72}\) (\(\approx p^{1.356}\)); more generally \(\min(\star)\ge p\rho_p\), \(\rho_p\) = max of \(|P|/\max_k|\pi_kP|\) over point sets injective in the fourth direction. | [proofs/INVARIANT_LOWER_BOUND.md](proofs/INVARIANT_LOWER_BOUND.md): Fourier reduction, a direct-sum inequality, Katz–Tao configuration; machine check of the point sets (r354) and of the inequality on a computed solution. | PENDING AUDIT |

## R034 step 3: wide nonharmonic templates and exact two-row strength

| LB38 | For λ=3 at p=11,13, every trace-zero cross-only pure seed with one monomial factor and the other of ≤4 monomials covers at most two rows in R035's model (all three orientations). | Trace-class classification and 1163067 normalized records; [proof](proofs/R034_GENERALIZATION_04.md). Both multi-monomial factors not exhaustively tested. | PENDING AUDIT |
| LB39 | For every odd prime p and any two distinct rows of the harmonic code, ordinary strength is exactly p, with an explicit zero-correction orbit of p products. | [Analytic identity](proofs/R034_GENERALIZATION_04.md), Theorem M lower bound; 14 actual multiplication checks. No general positive per-row increment from k=1 to k=2. | PENDING AUDIT |

Note on R037 (round 344): constant and exponent improved to \(\sigma^H(Q_p)\ge p^{1+\log_62}/24\) (probabilistic point set); self-checked and tested numerically at p = 5; still PENDING AUDIT.

## R034 two-row compatibility

| LB40 | Minimal single-row decompositions attain every pure projection dimension rho=p,...,2p, with projected rank 2rho−2p. Zero-pure-lift class has linear factors selecting a line in each original triple block; shared linear-factor spaces for two distinct rows are impossible in that class. | [Proof](proofs/R034_TWO_ROW_COMPATIBILITY_02.md); disjoint-volume isotropy argument and 26 verified single-row constructions. | PENDING AUDIT |
| LB41 | Local monomial-pair model: p products, individually generating one triple per row and individually zero pure product, exist iff the parameter is harmonic. No equivariance needed; arbitrary mixed and pure-xx coefficients allowed. | [Proof](proofs/R034_TWO_ROW_COMPATIBILITY_02.md); exact off-code pair uniqueness, finite corroboration. Not an unrestricted strength lower bound. | PENDING AUDIT |

Owner checked LB39. Its literal formula requires 2h=1 and lambda*h=1; other harmonic parameters follow by relabeling. At p=5 lambda=3 is harmonic, at p=7 it is nonharmonic. [Conditional VP/VNP transfer note](proofs/VP_VNP_TRANSFER_NOTE.md): direct uniform spectral pricing of the three pairings cannot certify more than O(p), not a general method barrier.

| R038 | Generalization of R037: for every code \((\ell_1,\dots,\ell_4)\) of pairwise independent linear forms on \(\mathbb F_p^2\) (e.g. \(a,b,a+b,a+\lambda b\), \(\lambda\ne0,1\); includes the \(\lambda=3\) candidate) and each of the four subgroups \(\ker\ell_g\), invariant lifts of the code form have half-rank \(\ge p^{2-\log_32}/18\) (\(\approx p^{1.369}\)). | [proofs/INVARIANT_LOWER_BOUND.md](proofs/INVARIANT_LOWER_BOUND.md), section "Round 346"; triangle configuration; r357.py. | PENDING AUDIT |

Note on R037/R038 (round 348): for the subgroup fixing the x-group the exponent improves to \(2-\log4/\log10\approx1.398\) for \(\lambda=2\) and \(2-\log3/\log7\approx1.435\) for \(\lambda=3\) (explicit configurations found by search, verified; proofs/INVARIANT_LOWER_BOUND.md, section "Round 348"). PENDING AUDIT.

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R039 | For fixed \(\lambda\ge2\) and every \(\alpha<\mathrm{SD}(\{0,1,\infty\};1-\lambda)\) (sums-differences exponent): lifts of the code form of \((a,b,a+b,a+\lambda b)\) over \(\mathbb F_p\) invariant under the translation subgroup fixing the \(x\)-group have half-rank \(\ge c(\lambda,\alpha)\,p^{2-1/\alpha}\). With Lemm's bound \(\mathrm{SD}(\{0,1,\infty\};-1)\ge1.77898\): exponent 1.4378 for \(\lambda=2\); ceiling of the method \(2-6/11\) by Katz–Tao. | [proofs/INVARIANT_LOWER_BOUND.md](proofs/INVARIANT_LOWER_BOUND.md), section "Round 351"; depends on R037/R038 and on published results (Lemm 2015, Katz–Tao 1999) that were not re-proved. | PENDING AUDIT |

Note on R039 (round 352): (i) the same exponent \(\mathrm{SD}(\{0,1,\infty\};1-\lambda)\) governs all four subgroups (cross-ratio computation, r360.py), so R039 holds for each of them; (ii) for \(\lambda\ge3\): \(\mathrm{SD}\ge1.8394\) from an explicit weighted seven-point configuration (direct evaluation), giving half-rank \(\ge c\,p^{1.4563}\) for invariant lifts, above the ceiling \(2-6/11\) of the method for \(\lambda=2\). proofs/INVARIANT_LOWER_BOUND.md, section "Round 352". PENDING AUDIT.

Note on R039 (round 353): certified weighted configurations (r361b.py) give \(\mathrm{SD}_3\ge1.8505\), \(\mathrm{SD}_4\ge1.8798\), \(\mathrm{SD}_5\ge1.8930\); invariant half-rank exponents 1.4596, 1.4680, 1.4717 for \(\lambda=3,4,5\) (all four subgroups). PENDING AUDIT.

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R040 | Code \((a,b,a+b,a+3b)\) (\(\lambda=3\)): two products per orbit of the translation \(b\mapsto b+1\) cover five consecutive rows (pure parts \(y_0w_0\mid y_0z_1\) and \(y_\beta w_0+z_2w_2\mid z_2w_0\), \(\beta=-4/3\)); hence \(\sigma\le2p\lfloor p/5\rfloor+(p\bmod5)p+(9p-3)/2\le\tfrac25p^2+O(p)\). Verified by exact expansion of the gadget for all primes \(7\le p\le199\); general \(p\) not proved. Beats \((p^2+1)/2\) from \(p=61\) on. | [proofs/R034_GENERALIZATION_CLAUDE_01.md](proofs/R034_GENERALIZATION_CLAUDE_01.md) section 9; r363–r366.py; uses R035 for the corrections. | PENDING AUDIT |

Note on R040 (round 357): closed form for every \(\lambda\) with a hand proof (nine monomial products; proofs/R034_GENERALIZATION_CLAUDE_01.md section 10; machine check r367.py): two products per orbit cover the rows \(\{0,\gamma,\lambda-1,\lambda,\lambda+1\}\), \(\gamma\) free. Hence \(\sigma(Q_p^{(\lambda)})\le\tfrac25p^2+O_\lambda(p)\) for all primes \(p\) when \(\lambda\equiv2,3\pmod5\); for \(\lambda=3\): \(2p\lfloor p/5\rfloor+(p\bmod5)p+(9p-3)/2\) for all \(p\ge5\). PENDING AUDIT.

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R041 | Hub and spokes, every \(\lambda\): one hub product (rows \(0,\gamma\)) and \(m\) spoke products of type Z (rows \(v\{\lambda,1-\lambda,-\lambda\}\)) or S (rows \(t\{\lambda-1,\lambda,\lambda+1\}\)), with pairwise distinct rows, cover \(2+3m\) rows per orbit of \(g\) with \(1+m\) products (ratio \(\to3\)). | [proofs/R034_GENERALIZATION_CLAUDE_01.md](proofs/R034_GENERALIZATION_CLAUDE_01.md) section 11 (term-by-term check); r370.py direct expansion, 108 instances. Packing of all rows and the resulting bound \(p^2/3+O(p)\) for \(\lambda=3\): open. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R042 | Explicit decompositions for the code \((a,b,a+b,a+3b)\): \(\sigma\le57\) (\(p=11\)), 121 (17), 172 (19), 254 (23), 380 (29), 405 (31), 563 (37), 702 (41), 736 (43); all below \((p^2+1)/2\). | Hub-and-spokes (R041) with exact packing and rank-factorized corrections; full expansion equals \(Q_p\) (r371.py); witness files for \(p=11,17,31\) verified by the independent r372.py. proofs/R034_GENERALIZATION_CLAUDE_01.md section 12. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R043 | Improved explicit decompositions for \(\lambda=3\): \(\sigma\le77\) (\(p=13\)), 152 (19), 228 (23), 347 (29), 369 (31), 519 (37), 658 (41), 691 (43); with R042 below \((p^2+1)/2\) for all primes \(11\le p\le43\). For \(\lambda=2\) the construction does not beat LB34. | r373.py (extra hubs, choice among optimal packings), full expansion; witnesses for \(p=13,19,23\) verified by r372.py. proofs/R034_GENERALIZATION_CLAUDE_01.md section 13. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R044 | Tiles: if \(\{0,\gamma\}\) and \(m\) spoke triples (integers) are pairwise distinct modulo \(N=2+3m\), then \(\sigma(Q_p^{(\lambda)})\le\frac{1+m}{2+3m}p^2+O(p)\) for all primes \(p\). For \(\lambda=3\) tiles exist for \(N=5,8,11,17,20,32,44,59,68\); hence \(\sigma(Q_p^{(\lambda=3)})\le\frac{23}{68}p^2+O(p)\). | proofs/R034_GENERALIZATION_CLAUDE_01.md section 14 (uses R041, R035); tiles by r374.py, r375.py; mechanism checked by r376.py. | PENDING AUDIT |

| ID | Statement | Evidence | Status |
|---|---|---|---|
| LB42 | For p≥2 and every pure projection dimension p≤ρ≤2p, there is a minimum p-product decomposition of x times p disjoint cubic volumes whose projected factor space is not invariant under the block projections. Consequently the fixed-lift block decomposition conjecture is false. | [Proof](proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md), with exact correction-family checks for p=3,5. | PENDING AUDIT |

| LB43 | In the two-row zero-pure-lift case the two linear covers cannot both be coordinate. | Joint cubic coefficient comparison. | PENDING AUDIT | [Proof](proofs/R034_TWO_ROW_COORDINATE_COVERS.md)

| LB44 | At pure dimension p neither row cover can be entirely coordinate. | [Proof](proofs/R034_ONE_COORDINATE_COVER.md) | PENDING AUDIT |

| LB45 | For two distinct code rows at odd prime p, a p-product witness requires pure dimension at least p+1. | [Proof](proofs/R034_ZERO_PURE_LIFT_EXCLUSION.md), analytic for p>=5, finite check for p=3. | PENDING AUDIT |

| LB46 | At pure dimension p+1 a common divisor of the projected pencil is a coordinate, with two common transversals intersecting in that coordinate (p>=5). | [Proof](proofs/R034_RANK_TWO_COMMON_DIVISOR.md) | PENDING AUDIT |

| LB47 | For two code rows, p>=5, any p-product witness at pure dimension p+1 requires a pure pencil equivalent to span(ab,ac+bd). | [Proof](proofs/R034_RANK_TWO_PENCIL_EXCLUSION.md) | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R045 | \(\sigma(Q_{11})\le48\) for the code \((a,b,a+b,a+2b)\) (previous bound 49, LB34). | LB34's pure parts with linear parts re-chosen in the kernel of the row criterion and corrections by rank factorization (r391.py); witness `experiments/a-strength/witness_r391_lam2_p11_48.json`, full expansion equals \(Q_{11}\) (r372.py). proofs/R034_GENERALIZATION_CLAUDE_01.md section 28. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R046 | \(\sigma(Q_{11}^{(\lambda=3)})\le56\) (previous record 57, R042). | Kernel optimization of the linear parts of the R042 decomposition (r392.py); witness `experiments/a-strength/witness_r392_lam3_p11_56.json`, full expansion equals \(Q_{11}^{(3)}\) (r372.py). proofs/R034_GENERALIZATION_CLAUDE_01.md section 29. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R047 | \(\sigma(Q_7^{(\lambda=2)})\le24\), \(\sigma(Q_7^{(\lambda=3)})\le24\), \(\sigma(Q_{13}^{(\lambda=2)})\le70\) (previous 25, 25, 71). Within LB34's pure parts 12 (p=5) and 48 (p=11) are optimal; within the R043 pure parts 24 is optimal at p=7, lambda=3. | Exact SAT for the minimal correction rank over kernel choices (r393.py); witnesses `experiments/a-strength/witness_r393_*.json`, full expansions equal \(Q_p\) (r372.py). proofs/R034_GENERALIZATION_CLAUDE_01.md section 30. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R048 | \(\sigma(Q_{17}^{(\lambda=2)})\le108\) (was 109) and \(\sigma(Q_{13}^{(\lambda=3)})\le76\) (was 77). | r393.py exact correction-rank SAT; witnesses `experiments/a-strength/witness_r393_lam2_p17_108.json`, `witness_r393_lam3_p13_76.json`, full expansions equal \(Q_p\) (r372.py). Section 31. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R049 | For every prime \(7\le p\le43\): \(\sigma(Q_p)\le(\lfloor p/3\rfloor+1)p+\lfloor p/3\rfloor+1\) (LB34 minus one; new values 140, 192, 300, 352, 494, 588, 660 at p = 19, 23, 29, 31, 37, 41, 43). Also \(\sigma(Q_{17}^{(3)})\le120\). | Explicit decompositions (r393.py: LB34 pure parts, linear parts of rows {0,1} for p = 1 mod 3 or rows {0,3,p-2} for p = 2 mod 3 changed in the criterion kernel, corrections by rank); full expansions equal \(Q_p\) (r372.py); witnesses in experiments/a-strength. General p open. Section 32. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R050 | For every prime \(p\equiv1\pmod3\), \(p\ge7\): \(\sigma(Q_p)\le(\lfloor p/3\rfloor+1)p+\lfloor p/3\rfloor+1\) (LB34 minus one), by an explicit four-monomial modification of LB34. For \(p\equiv2\pmod3\) an explicit closed form gives the same count for 11 <= p <= 59 (proof pending). Also \(\sigma(Q_{19}^{(3)})\le151\). | Hand proof (section 33 of proofs/R034_GENERALIZATION_CLAUDE_01.md; depends on LB34); construction without solver verified by full expansion (r394.py) for p = 7..67 (p = 1 mod 3) and 11..59 (p = 2 mod 3). | PENDING AUDIT |

Note on R050 (round 381): the case \(p\equiv2\pmod3\) is now proved by hand (section 34: explicit eight-monomial change and \(k+1\) explicit corrections); with the owner's \(\sigma(Q_5)\le12\), \(\sigma(Q_p)\le(\lfloor p/3\rfloor+1)p+\lfloor p/3\rfloor+1\) holds for every prime \(p\ge5\) (given LB34). PENDING AUDIT.

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R051 | For every prime \(p\ge7\): \(\sigma(Q_p^{(3)})\le(2\lfloor p/5\rfloor+(p\bmod5))p+4\lfloor p/5\rfloor+1\) (explicit linear term for the five-row gadget). | Hand proof, proofs/R034_GENERALIZATION_CLAUDE_01.md section 35 (uses R040); check by full expansion for 7 <= p <= 47 (r395.py). Manuscript papers/upper_bounds_Qp.tex. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R052 | Explicit corrections for hub-and-spoke tiles: for a tile with \(m_Z\) Z-spokes, \(m_S\) S-spokes, \(N=2+3m\), window \(w\), and primes \(p>w\): \(\sigma(Q_p^{(\lambda)})\le(1+m)pJ+(p-NJ)p+(1+2m_Z+3m_S)J+2m_Z+m_S\), \(J=\lfloor(p-1-w)/N\rfloor+1\). For \(\lambda=3\): \(\sigma(Q_p^{(3)})\le\frac{23}{68}p^2+320p+39\) for all primes \(p>228\). | Hand proof (block list per hub/spoke; yy and ww trace quadrics are translation invariant), section 37; full-expansion checks (r396.py). Uses R041, R044. | PENDING AUDIT |

| ID | Statement | Proof / evidence | Status |
|---|---|---|---|
| R053 | One orbit product (x-fixing shift) with \(P'\) a cross monomial and \(P\) of at most 3 cross monomials (all configurations with \(\operatorname{Tr}(PP')=0\)) covers at most 2 rows for \(\lambda=3\) (primes 7..31 for \(|P|\le2\), 7..19 for \(|P|=3\)) and at most 3 rows for \(\lambda=2\) (7..23, resp. 7..13). | Complete enumeration r398.py, r399.py (section 40). Finite list of primes only. | PENDING AUDIT |
| R054 | For \(\lambda\notin\{0,1\}\), one orbit product of the \(x\)-fixing shift with \(P'\) a cross monomial and \(P\) a sum of at most two cross monomials (\(\operatorname{Tr}(PP')=0\)) covers at most 3 rows, and at most 2 unless \(\lambda\in\{2,1/2,-1\}\), where 3 is attained. For \(\lambda=3\) the bound 2 holds for every prime \(p\ge7\). | Graph criterion (components of cubic classes must reach a grounded class), line picture, case analysis on the types of \(m_0,m_1,m_2\); the third row needs \(\sigma(\lambda-2)=0\), \(\sigma(2\lambda-1)=0\) or \(\sigma(\lambda+1)=0\). proofs/R034_GENERALIZATION_CLAUDE_01.md section 41; graph criterion checked against linear algebra (r400.py). Proves the \(|P|\le2\) part of R053 for all primes. | PENDING AUDIT |
| R055 | One orbit product with \(P'=m_0\) a cross monomial and \(P\) of three cross monomials: (a) if two monomials of \(P\) share no variable with \(m_0\) (the share1+pair case) they are \(g^{\pm e}m_0\) and at most 2 rows are covered, for all \(\lambda\), \(p\); (b) if all three share a variable with \(m_0\), at most 2 rows for \(\lambda=3\), \(7\le p\le23\) (computational). | (a) quartic comparison plus the support lemma (rows lie on the lines of the monomials); (b) r399.py, r402.py; heredity to sub-products of size \(\le2\) checked at \(p=11,13\) (r403.py). proofs/R034_GENERALIZATION_CLAUDE_01.md section 42. | PENDING AUDIT |
| R056 | For \(\lambda\notin\{0,1\}\), \(p\ge5\): one orbit product with \(P'=m_0\) a cross monomial and \(P\) three cross monomials all sharing a variable with \(m_0\) covers at most 3 rows, at most 2 unless \(\lambda\in\{2,1/2,-1\}\); three rows force an R054 three-row pair inside \(P\). Corollary with R054, R055(a): \(|P|\le3\) gives at most 2 rows for non-harmonic \(\lambda\), all primes. | Peeling of generators with private classes, profiles of non-\(yzw\) classes, case analysis on the numbers of \(\gamma\) and \(\delta\) monomials; the only three-row case reduces to the conditions of R054 case (ii). proofs/R034_GENERALIZATION_CLAUDE_01.md section 43; r404.py maxima by kind. | PENDING AUDIT |
| R057 | One orbit product with \(P'\) and \(P\) each a sum of two cross monomials, \(\operatorname{Tr}(PP')=0\), covers at most 2 rows for \(\lambda=2,3\) and primes \(7\le p\le29\); exactly \(12(p-1)\) two-row configurations (\(m_0\) up to translation and scaling), same for both \(\lambda\). | Exhaustive enumeration with the two-family graph criterion (r405.py), calibrated against linear algebra (r405c.py). proofs/R034_GENERALIZATION_CLAUDE_01.md section 44. Extended to p = 31 (lambda = 3). Round 391: a sharing pair grounds exactly one class (proved); R057 reduces to (C1) one row per grounded component and (C2) a non-sharing pair covers at most one row, both checked at p = 13, 17, 19 (section 45). Finite list of primes only. Round 393: no mixing of grounds (covered rows = union of rows reached from each pair's grounds), p = 11, 13 (r411.py). Round 394: K0 has no pi0-edge (proved); its component has 1 or 3 classes at p = 11, 13 (r412.py). Round 395: dichotomy {K0} or path K0-v-K1 (data, r413.py); C2 mechanism (P = P' or all cross pairs share, r414.py), section 49. Round 396: C2 case P = P' proved (at most one row); all-sharing structure lemma; joining mechanism (section 50). Round 397: only the joining pi1-edges occur at K0 (data p = 11, 13, r416.py; section 51). Round 399: partner classification for a non-sharing pair (section 53). Round 400: Lemma Z (equal-type pairs cover no row, proved by the parity of yzw-classes); class counts (section 54). Round 401: Lemma M (mixed configurations: rows only via pi_E-components meeting the lines of the different-type pair), section 55. Round 402: Lemma E (a disjoint equal-type pair forces an equal-type partner, so no row); remaining rows are always grounded classes (data r419.py), section 56. Round 403: in the remaining configurations the components of grounded classes contain only grounded classes (data r420.py, r421.py; corrected in round 404), which would finish R057 (section 57). Round 405: remaining configurations reduced to two all-sharing families (A), (B) (section 59). | PENDING AUDIT |
| R058 | For \(\lambda\notin\{0,1\}\), \(p\ge5\): one orbit product with \(P'=a+b\), \(P=c+d\) cross monomials, \(a,b\) sharing a variable and \(c,d\) sharing a variable, \(\operatorname{Tr}(PP')=0\), covers at most 2 rows; the component of \(K_0=a\cup b\) is \(\{K_0\}\) or a path \(K_0-v-K_1\). | Lemma A (one grounded class per pair), no own-pair edge, exclusion of all other \(\pi_1\)-edges at \(K_0\) by the equal-signature trace condition (group-by-group comparison of quartic classes), the middle vertex has exactly two edges. proofs/R034_GENERALIZATION_CLAUDE_01.md section 52; data r413, r415, r416. Proves R057 for both-sharing configurations. | PENDING AUDIT |
| R059 | For \(\lambda\notin\{0,1\}\) and every prime \(p\ge5\): one orbit product with \(P'\) and \(P\) each a sum of two cross monomials, \(\operatorname{Tr}(PP')=0\), covers at most 2 rows (R057 for all primes). | R058 (both pairs share); Lemmas E, Z (disjoint equal-type pair: no row); classification of partners of a disjoint pair of different types (only \(P=P'\) and two all-sharing families) and profile separation plus peeling in each family (at most one row). proofs/R034_GENERALIZATION_CLAUDE_01.md sections 52 to 60. Round 407: family spans audited by r423.py (no failure); manuscript Theorem 8. | PENDING AUDIT |
| R060 | One orbit product with \(P'=m_0\) a cross monomial and \(P\) any sum of cross monomials of the type of \(m_0\), \(\operatorname{Tr}(Pm_0)=0\): at most 2 rows (\(d(m_0)\), and \(d(L^*)\) only if all monomials of \(P\) off \(\ell(m_0)\) lie on one line \(L^*\)); any \(\lambda\notin\{0,1\}\), any odd prime. | Only generators with \(t\) in the third group carry \(yzw\)-classes; on each line they are shifts of a polynomial \(\sigma_L\) in \(\mathbb F_2[x]/(x^p-1)\); a unit vector forces one line. proofs/R034_GENERALIZATION_CLAUDE_01.md section 62; r424.py. | PENDING AUDIT |
| R061 | One orbit product with \(P'=m_0\) a cross monomial and arbitrary valid \(P\): WLOG all monomials of \(P\) share a variable with \(m_0\) (others are impossible or translates of \(m_0\), which contribute only grounded classes); if \(P\) contains monomials of both other types sharing \(u_0\) resp. \(v_0\), at most 2 rows; if \(P\) has a single type \(\neq\) type\((m_0)\), at most 2 rows (1 if \(|P|\ge2\)). | Profile separation by the group of \(t\); the \(W^2U\) cancellation equation forces \(T\in\{\emptyset,\Gamma_W\}\); private classes kill the \(U\)- or \(V\)-group. proofs/R034_GENERALIZATION_CLAUDE_01.md section 63. | PENDING AUDIT |
| R062 | For \(\lambda\notin\{0,1\}\) and every odd prime: one orbit product with \(P'\) a single cross monomial covers at most 3 rows for every valid \(P\) (three-rows conjecture for \(k=1\), monomial \(P'\)); sharp for harmonic \(\lambda\). | R060, R061; in the remaining case the \(V\)-group's \(yzw\)-classes lie on parallel disjoint \(\gamma\)-lines, so clearing one \(\gamma\)-line leaves a one-dimensional family of representations. proofs/R034_GENERALIZATION_CLAUDE_01.md sections 63, 64. Round 411: random audit r425.py (up to 15 monomials, p = 11, 13, several lambda: never above 3); manuscript Theorem 9. Round 412: at most 2 rows when |Gamma_W| >= 3 (section 66). | PENDING AUDIT |
| R063 | For every prime \(p\ge5\) and non-harmonic \(\lambda\) (\(\lambda\notin\{0,1,2,1/2,-1\}\)): one orbit product with \(P'\) a single cross monomial covers at most 2 rows for every valid \(P\); in particular \(\lambda=3\), \(p\ge7\). | R062 case analysis; \(|\Gamma_W|\ge3\) and \(=2\) give at most 2 for every \(\lambda\) (rows on two \(\gamma\)-lines would lie on one \(UV\) line); \(|\Gamma_W|=1\) reduces the third row to R054 case (ii). proofs/R034_GENERALIZATION_CLAUDE_01.md sections 66, 67. Round 414: targeted audit r427.py (no violation; 3-row cases exactly as predicted); manuscript Theorem 9. By symmetry of P and P' also covers |P| = 1 with any P' (round 415). | PENDING AUDIT |
