# Referee report: "On the complexity of tensor subrank" (papers/subrank_complexity.tex)

Reviewer: independent agent referee. Scope: the whole paper (Sections 1-5, Appendices A and B, references), checked line by line. Line numbers refer to `subrank_complexity.tex`. Scripts used for the checks are in `/tmp/rev/` (temporary, not part of the repository).

Severity scale: **fatal error** / **gap needing a new argument** / **gap fixable by a sentence** / **unclear exposition** / **typo**.

---

## 0. Overall assessment

- Sections 2-4 (Theorems 1, 2, Corollary 3, Proposition 5, Theorem 6) are correct. I found no mathematical error, only small exposition issues. The most notable is the remark after Theorem 6, where the polarised Segre tensor claim is true but does **not** follow from "the same argument" verbatim.
- Section 5 and Appendix A (NP-hardness of `nu_ind` on tight degree-two supports) are correct. One sentence in the tightness proof (Lemma A2) is false as written, but its conclusion holds.
- Appendix B (Lemma F) is **not a complete proof at referee standard**. The local lemmas I could check (structure, sharing, propagation, segment, cross contact, two typed owners, owner cycles) are correct. However:
  - one lemma statement contains a false clause (Lemma B-onepath);
  - one proof contains a false intermediate claim (walk lemma);
  - several proofs skip cases (j-cell protection, nocross, 2-cycles with children);
  - the "Many rank-2 groups"/"Assembly" part asserts, without proof, that the per-group rules never conflict.

  I checked by hand that the conflicts I could think of do not occur. Exhaustive computation at the level of the paper's own zero-pattern rules found **no counterexample** to Theorem B-main for d <= 4 and in a 300k random sample at d = 5. So I believe Lemma F is true and the strategy works, but the written argument needs a further, more explicit round.
- No fatal error was found anywhere.

---

## 1. Section 2: determinantal bound and order four

### Theorem 1 (lines 22-29): checked, no issue
- `Det` with the free permutation fixed: expanding `Y=(A_1 x ... x A_k x C)T` gives `prod_i Y_{sigma_1(i),...,sigma_k(i),i} = sum_{(a^i,e^i)} prod_i C[i,e^i] T_{a^i,e^i} prod_f prod_i A_f[sigma_f(i),a^i_f]`.
  - Summing over each `sigma_f` independently with sign gives `det(A_f[:,a^1_f] | ... | A_f[:,a^q_f])`. Correct.
  - Repeated `a^i_f` give equal columns, so those terms vanish. No condition is placed on the `e^i`, which matches the definition of `m(T)`.
  - `Det(<q>)=1`: correct.
- Border clause: `Det` composed with the parametrisation is the zero polynomial, so `Det` vanishes on the Zariski closure. Correct.
- Minor (unclear exposition): the bound holds with any factor declared free, so `Q(T) <= min_f m_f(T)`. Worth one sentence.

### Theorem 2 (lines 31-36): checked, no issue
- `m(T_H)=nu(H)`: support elements that are distinct in every one of the k parts are exactly pairwise disjoint edges.
- The lower-bound construction is well defined because matched edges have distinct vertices in each part. The restriction is exactly `<q>`.

### Corollary 3 (lines 37-42): checked, no issue
- The map is value-preserving and polynomial. NP membership over finite fields holds, since a certificate is q x n_f matrices.
- I checked the cited factors against the sources:
  - ECCC TR03-026 (Chlebík–Chlebíková): 95/94 for 3-DM and 48/47 for 4-DM, i.e. orders 4 and 5.
  - ECCC TR03-020 (Hazan–Safra–Schwartz): 54/53 for 4-DM, 30/29 for 5-DM, 23/22 for 6-DM, and Omega(k/ln k) for k-DM, i.e. orders 6, 7 and k+1.
- Optional: arXiv:2409.17831 proves k/(12+eps) hardness for k-DM under NP ⊄ BPP. This would give Omega(k) at order k+1 under that assumption.

### Remark 4 (lines 43-45): checked, no issue
- `F[Z/2]` is isomorphic to `F x F` in characteristic not 2, so Q=2. In its 4-cell Latin-square support, every pair of cells agrees in some coordinate. Correct.
- At order 3, `m(T)` is a bipartite matching number. Correct.

## 2. Section 3: parameterized complexity

### Proposition 5 (lines 48-53): checked, no issue
- `a_l(u)=a_l(v)` holds iff both lie in `e_l`, so `m(T_G)=alpha(G)`.
- For an independent set I, the values `a_l(v)` for v in I are distinct in each leg, so the construction of Theorem 2 applies. Vertices outside I are killed by C.
- The input size is `N=n(m+1)` entries, polynomial in n, so ETH transfers.

### Paragraph after Proposition 5 (line 54): checked, no issue
- Degree count: each output entry is cubic in the map entries. The factor `1-(Y-delta)^{q-1}` has degree 3(q-1). There are r^3 factors. After reduction mod `x^q-x`, the polynomial is nonzero iff it is nonzero as a function. This gives `n^{O(qr^3)}`.
- The claim that `sum_{uv} e_u x e_v x e_u` has subrank rank(biadjacency) is correct:
  - lower bound: choose independent rows and use the dual basis on leg 2;
  - upper bound: the flattening rank of leg 2.
- Unclear exposition: "supports where it equals the induced matching number of a support of bounded value degree" is vague. Name the families explicitly.

## 3. Section 4: Theorem 6, Q(<2,2,2>) = 2

All of the following steps were checked and found correct.

- **Model** (line 58): the tensor of `M(x,y)=X^T Y` equals `<2,2,2>` up to transposition of factors 1 and 3. Correct.
- **Setup** (lines 63-65):
  - `beta` is onto, so dim ker = 1.
  - `R(Phi)=A Phi C^T + B Phi D^T = X^T diag(Phi,Phi) Z`. Correct.
  - The rows of `beta` form a basis of `k^perp`, and `R(Phi_l)=E_ll`, so `t_i` are the coordinate functionals in that basis. Correct.
- **Normalisation** (line 67): `M(gx,hz)=g M h^T`, and the new kernel is `g k h^T`. Under `GL_2 x GL_2`, every nonzero 2x2 matrix is equivalent to I or E11. Correct.
- **Block lemma** (line 69): verified symbolically with sympy (`/tmp/rev/sym.py`). Every nonzero 3x3 minor of `diag(Phi,Phi)` is `det(Phi)` times a monomial `Phi_rs`, and the same holds for `[[0,Phi],[Phi^T,0]]`.
- **Cauchy–Binet** (line 69): for generic symbolic X, Z (4x3), `det R(Phi)` divided by `det Phi` leaves remainder 0 with a linear quotient (sympy). The identity is polynomial, so it is valid over finite fields.
- **Irreducibility** (line 72): the coefficient argument is correct in every characteristic. I re-derived it, and brute-force search over F_2, F_3, F_5 and F_7 finds no factorisation of `a^2+bc` into linear forms.
- **E11 case** (lines 74-76): `t1=lambda Phi12`, `t2=mu Phi21`, `nu != 0` by independence. Rank one of `R(E22)` forces `(alpha2,beta2)` or `(gamma2,delta2)` into `<e3>`. The two contradictions are correct.
- **Computational confirmation** (`/tmp/rev/q3.py`): a search for x_1..x_3, z_1..z_3 and a kernel line K with the off-diagonal products in K and the diagonal products independent modulo K. Rado's condition was checked over the matroid F^3. Results:
  - over F_2, F_3 and F_5, with all kernel lines and no normalisation: `<2,2,2>` (both the `e_ij x e_jk x e_ki` form and the `M` form) does **not** restrict to `<3>`;
  - over F_7, using the paper's normalisation K in {I, E11}: same result;
  - sanity check: `<3>` embedded in 4x4x4 is found.

**Issue 3.1 (line 78), unclear exposition / gap fixable by a sentence.** "The same argument with [[0,Phi],[Phi^T,0]] shows that the polarised Segre tensor has subrank 2" is not literally true.
- For that tensor `R(Phi)=A Phi C^T + B Phi^T D^T`, so `R(E12)=alpha1 gamma2^T + beta2 delta1^T` and `R(E21)=alpha2 gamma1^T + beta1 delta2^T`.
- The final contradiction of the E11 case ("rows 1,2 of R(E21) vanish") then fails.
- The claim is nevertheless true:
  - in case (alpha2,beta2) in `<e3>`, rows 1-2 of `R(E21)` and `R(E12)` force `delta2 ∝ e2` and `gamma2 ∝ e1`, so `R(E22)=e3(a gamma2 + b delta2)^T` has zero (3,3) entry, contradicting `nu != 0`;
  - the other case is dual.
- I confirmed computationally that the polarised Segre tensor has Q < 3 over F_2, F_3 and F_5 (all K) and over F_7 (normalised K; its normalisation `g` on (a,d), `h` on (b,c) is valid).
- Fix: write out this modified last step.

**Issue 3.2 (line 58), unclear exposition.** "who note that the subrank of matrix multiplication tensors is open" is attributed to KMZ. I could not locate this sentence in the KMZ text I read (first 100k characters of the ar5iv version). Please give the precise location, or rephrase.

## 4. Section 5: order three

### Definitions and the bound Q(T_Z) >= nu_ind(Z) (line 84): checked, no issue
- Tight implies linear: correct.
- Restricting to the coordinates of S gives support `Z ∩ S1xS2xS3 = S`. Correct.

### Theorem 7 (line 85) and Appendix A: checked, correct
**Lemma A0** (lines 110-115): checked, no issue.
- Linearity makes the three cells meeting y through its values distinct.
- Degree two makes "y lies in the box" equivalent to "all three neighbours are in S".

**Construction and Lemma A1** (lines 116-122): checked, no issue.
- Consecutive attachments are at distance >= 3, including wrap-around and the case k_x = 1.
- The greedy colouring is valid. I implemented it, and it produced proper colourings on all test formulas.

**Lemma A2** (lines 127-129). The conclusion is correct. I verified tightness of Z(phi) directly by checking, over Q, that distinct values in each coordinate are distinct linear forms on the solution space. Issue 4.1 is about the written argument.

**Issue 4.1 (line 128), gap fixable by a sentence.** "labels of different kinds differ in their number of terms or signs" is false.
- A clause-edge label for i = 2,3 is `-(x_{g_i}+x_{h_i})`.
- A private label at a non-attachment cycle vertex whose two edges are free is `-(x_g+x_h)`.
- Both have two negative terms.
- They are still distinct because they are indexed by the two cycle edges at different vertices.
- Fix: group the labels by shape. Every two-negative-term label equals `-(sum of the two cycle edges at a vertex)`, and distinct vertices give distinct edge pairs.

Two smaller remarks on Lemma A2:
- The claim that the dependent edges are well defined uses that no cycle edge meets two attachments (distance >= 3). State this.
- Label shapes worth listing: the private label next to a dependent edge `g_1` has 5 positive terms and 1 negative term, and the clause edge with i = 1 has 4 positive terms.

**Proof of Theorem 7** (lines 130-133): checked, no issue.
- The run bound uses `sum(g_i - 1) = 2 d_x` and `ceil(g/3) <= g-1` for g >= 2.
- `3 m_S <= 2 sum d_x`, so `|S| <= t - (1/3) sum d_x`.
- The equality case is correct.

**Computational check** (`/tmp/rev/appA.py`, `appA2.py`, with pysat): I built Z(phi) for 54 formulas (up to 286 cells) and confirmed:
- degree two, linear, tight;
- `nu_ind <= t` always;
- `nu_ind = t` iff phi is satisfiable. This covered 13 unsatisfiable formulas, including all 8 sign patterns on 3 variables, where `nu_ind = t-1`.

### Theorem 9 / Theorem 10 (lines 92-103): logic checked, no issue
In the induction of Theorem 10:
- `Q(T_Z)=Q(T_{Z-G})=nu_ind(Z-G) <= nu_ind(Z) <= Q(T_Z)`;
- deleting a group preserves tightness and degree two.

**Issue 4.2 (lines 91, 104), unclear exposition.** Several claims are unverifiable as stated:
- "supported by all computed cases";
- "a substitution argument ... which we do not reproduce";
- "Lemma K ... holds when some optimal restriction has all group matrices diagonal except one, and in exhaustive or exact finite-field computations at d=4".

Either give the data, the argument or a reference, or remove them.

**Issue 4.3 (abstract line 12, item (4)), unclear exposition.** Item (4) says Lemma F "holds over every field". The main text calls its proof an "Outline", and Appendix B is not yet at full-proof standard (see Section 5 of this report). Soften the wording until the appendix is completed.

## 5. Appendix B (Lemma F)

### B.1 Setting, Lemma B-diag, rules (Z)(D)(O)(S) (lines 139-155)

**Issue 5.1 (line 139), unclear exposition.** The setting does not say that groups have at most two cells, but everything from line 148 onward assumes it. Lemma F has degree two, so add "and every group has at most two cells".

**Issue 5.2 (line 145), typo.** With the paper's convention (`A e_p`, D has rows `diag M_p`), the restricted tensor is `sum_{k,i} (AD)_{ki} e_k ⊗ E_ii`. So one needs `A = D^{-1}`, not `D^{-T}`.

The rest of this subsection was checked:
- Rank 2 means all four vectors lie in `span(e_i : i in S_p)`. Correct.
- The type b / type c dichotomy is correct, although the "Sylvester" sentence covers only one case. The dependent case is: the span of `b_x, b_y` is the column space of `M_p`.
- (D), (O) and (S) are correct.

**Issue 5.3, unclear exposition.** A "reduced solution" is defined as a zero pattern, but later proofs use coefficients (the γ, γ', δ in Lemma B-rankone). Every such use I checked is derivable from (D) and (O). State that Theorem B-main is a statement about patterns and that all arguments use only (Z)(D)(O)(S).

### B.2 Lemma B-red (lines 156-163)
- Components: checked, no issue.
- Vanishing cells: checked, no issue.
- Singletons: the induction S(Z,X) is correct in substance. I re-derived every step:
  - `y_2` survives;
  - `c_{y2} ∝ e_j` and `b_{y2} ⊆ {i,j}`;
  - `y` and `w` cannot lie in the same group, since that would make `D` singular;
  - `D''` is invertible by expanding along the row of `x`.

**Issue 5.4 (line 162), gap fixable by a sentence.** "multiple of e_i" includes the zero vector, so vanishing cells are also deleted. This is harmless, since their values are never covered, but say so.

**Issue 5.5 (line 162), gap fixable by a sentence.** "t has a vector proportional to an index of X'', so t ∉ I''" uses S(Z'',X'') only for cells of `I'' \ X''`. One must also exclude `t ∈ X''`:
- `t ≠ y_2` by linearity (this is stated);
- `t ≠ w_2` and `t ∉ X\{x}` because the indices of X'' are distinct and `t`'s restricted c-vector is a nonzero multiple of `e_j`.

Add this sentence.

### B.3 Typed vectors, structure lemma, sharing lemma (lines 173-192): checked, no issue
- (S1), (S2) and (S3) are re-derived correctly from (D) and (O).
- "Both cells are non-vanishing" follows because a vanishing cell would give rank <= 1. Add this.
- Sharing (a)/(b): the case list `o_p`, `o_r`, siblings, 2-cycle is complete because `i_p ≠ i_r`.

### B.4 Propagation and segment lemmas (lines 195-207): checked, no issue
- In the segment lemma, "each index lies in the support at one end" holds because the indices along the walk are distinct (S), so moving toward an end only toggles other indices.
- Length <= 2 requires the walk to be a path. In max-degree-2 graphs a walk could run around a cycle. Say "path".

### B.5 Walk lemma (lines 209-214)
The first two claims are correct:
- no forced group points toward γ;
- the exceptional case is exactly `S={i_{p'}}`, k=1, `g_1=o_{p'}`, re-derived.

**Issue 5.6 (line 213), gap fixable by a short argument.**
- "in any valid orientation in which g_1 covers γ, each g_t covers v_{t-1}" is false. Example: g_1 covers `v_0`, g_2 covers `v_2`, and `v_1` is left uncovered.
- Consequently, the statement "reorienting σ away from γ changes only the coverage of γ and of v_k" (line 210) is false in general, because intermediate values can change from uncovered to covered.
- The intended conclusion survives:
  - define the new orientation directly (every g_t covers v_t);
  - it is valid because `v_k` is free (path end, or a forced group pointing away);
  - changes at intermediate `v_t` are harmless, because an unpicked typed cell always has its own-type value uncovered (line 294).
- Rewrite the statement accordingly.

**Issue 5.7 (line 213), unclear exposition.** "The other cell at v_k ... is vanishing (no condition) or bad (its b-partner is bad ...)" is muddled. A type-b cell at the c-value `v_k` cannot be bad through `v_k`, because `v_k` is shared with the type-b cell of `g_k`. In fact that cell is vanishing through its b-vector. Simplify.

### B.6 Rank-one case (lines 217-222): checked, no issue
- (1), (2) and (3) are correct.
- The sub-path obstruction for path/cycle orientation with unit capacities is the standard one.
- The end contradiction uses that `r'` is a type-b index, hence different from `i_p`. This is correct but deserves a word.
- Computational check (`/tmp/rev/r1.py`): over all labelled linear connected supports with two cells per group and no perfect induced matching (584 at d=3, 101,904 at d=4, non-tight included), SAT finds no pattern satisfying (Z)(D)(O)(S) with every group rank one. This is consistent with the lemma, which is claimed without tightness.

### B.7 Lemma B-onepath (lines 227-232)

**Issue 5.8 (line 228), false clause; it appears unused, so the fix is to delete it.** "if it is one-sided with choice z, then b_{z̄} can still be left uncovered" is false.
- If the left part has `o` forced toward p with free groups `g_1..g_s` between `o` and `b_x`, then `o` covers `v_s`, so `g_s` must cover `v_{s-1}`, ..., and `g_1` covers `b_x`.
- If s = 0, `o` covers `b_x` directly.
- So `b_{z̄}` is necessarily covered.
- I could not find a use of this clause: Lemmas B-nocross and B-cross use only the non-one-sided case. Delete the clause, or replace it with "b_{z̄} is covered; z̄ must be protected in the other graph".

Also note: "within each part the orientation problem has no rank-2 edge" holds only in the one-rank-2-group setting. See Issue 5.12.

### B.8 Lemma B-nocross (lines 234-239)

**Issue 5.9 (line 238), gap fixable by a sentence.** In the case "if the cycle is free, choose z in the path with z̄'s value uncovered":
- If the path were one-sided, `z̄`'s path value would be covered (see 5.8). A cycle orientation covers every vertex, so `z̄` would be surrounded.
- This is excluded because the toggling argument shows that a free cycle through p's edge is `{p,o}` with `o` of the cycle's type, so the path in the other graph is not one-sided.
- That argument is given only in the "both cycles" case. Move it up.

The remaining cases were checked.

### B.9 Lemma B-cross (lines 241-246): checked, no issue
- I re-derived:
  - `b_x on e_j`, `c_y on e_i`, `c_x[j] ≠ 0`, `b_y[i] ≠ 0`;
  - the k = 0 linearity contradiction;
  - the propagation of `i_{g_1}` to `c_x`;
  - the cycle case `{p,o}`.
- In the cycle case it is worth noting that `w'` is admissible: `(O)` at `(j,i)` makes `w'` non-vanishing, and `c_{w'}=c_x` is not shared with a type-c cell.
- The non-circularity remark (line 247) is correct.

### B.10 Lemma B-killer (lines 249-256)
(a)-(d) were checked:
- In (a), the list of rank-2 partners omits siblings (other children of p). They are unpicked, so the conclusion stands.
- In (c), `supp b_{w̄}={i,j}` needs `c_w[j] ≠ 0`. That follows from `o` being free with `c_{x_r}` exactly on `e_i`. Say so.

The "several children" paragraph was checked.

### B.11 Lemma B-G4 (lines 258-263): checked, no issue
- The supports in both orders were re-derived.
- The three-choice argument holds because two cells of one group cannot both share the same value with the same `j`-cell.
- Unproved assumption: p and p'' can take their non-j-cells. This needs `o, o''` free, hence p and p'' not one-sided. This holds, but the text should say so.

### B.12 Lemma B-jcell (lines 266-271)

**Issue 5.10 (line 270), gap fixable by a sentence.** "Rank-2 partners of values of x are the i-cell w_r of r or j-cells of siblings (unpicked)" is not accurate.
- A sibling `s` (`o_s=r`) may lie on an owner cycle. Then `r` is on the cycle too.
- `s` picks its non-i-cell by Lemma B-cycles(b), which may be its j-cell. So that sibling j-cell can be picked.
- The conclusion survives:
  - for cycles of length >= 3, `r` picks its non-i-cell, so `w_r` is unpicked, and `o_r` is rank 2, so no walk is exceptional;
  - for 2-cycles, the situation is exactly Lemma B-G1.
- State these two cases.

The rest of the proof was checked, including the (S1) contradiction on `w̄_r` and the killer case.

### B.13 Lemma B-cycles (lines 273-278): checked, no issue
- (a) The decoupling statements follow as claimed. "Different cycles share no values" uses that a cycle node has exactly one cycle predecessor. Add that.
- (b) Correct. When a group has no i-cell, "its non-i-cell" is ambiguous. Say "either cell".
- (c) The four-shares pattern is forced by degree two plus linearity and gives the parity support. The non-tightness computation is correct.

### B.14 Lemma B-G1 (lines 280-285)

**Issue 5.11 (line 284), gap fixable by a sentence.** "failure requires children of both groups" ignores the mixed case:
- `(x,y)` inadmissible because its picks share a value, and
- `(x̄,ȳ)` killing a child of p' (or the mirror case).

This is impossible: the shares `x–y`, `x–ȳ`, `x̄–y` force `x=(b1,c1)`, `y=(b1,c2)`, `x̄=(b2,c2)`, `ȳ=(b3,c1)` up to symmetry. The free values of `x̄` and `ȳ` are then both b-values, so no child `v` can meet both. Add this.

The 6-cell support and the non-tightness identity were checked: cells 1+3+6 minus 2+4+5 give `α3=α2`. The labelling derived from `x,ȳ,u,v,x̄` matches the listed support.

### B.15 Assembly (lines 287-298)

**Issue 5.12 (lines 288-292), gap needing a new (probably routine) argument. This is the main weakness of the appendix.**
- Lemmas B-onepath, B-nocross and B-cross are proved for a component containing a single rank-2 edge.
- The "Many rank-2 groups" paragraph asserts several things without proof:
  - every maximal typed walk between rank-2 values is a killer route or a G4 walk;
  - such ends "act as path ends";
  - "constraints never compete for a walk";
  - the rules for one rank-2 group are mutually consistent: one-sidedness, cross contact (take y), killer (take w̄), G4 (take the non-j-cell), and the cycle rules.
- By hand I checked the following combinations, and all are consistent:
  - killer vs one-sided: a killer route needs `o` free, while one-sidedness needs `o` forced;
  - killer vs cross contact: a killer with `w=y` would need `c_y ∋ j`, but cross contact gives `c_y` on `e_i`;
  - G4 vs one-sided: G4 walks consist of free owners.
- The paper should state and prove a lemma of the form: for each rank-2 group, the set of rules that apply to it selects a unique cell, and the induced requirements on typed walks are compatible. This needs a case table over (owner type, cross contact, killer, child or sibling relations, cycle membership).

**Issue 5.13 (lines 170 and 225), unclear exposition.** H_c is defined at line 170 to include rank-2 groups. At line 225, H_c' is introduced "including the edges of rank-2 groups", which implies that H_c excludes them. Lemma B-rankone uses H_c with type-c groups only. Fix one convention.

**Computational evidence for Theorem B-main (field-independent, pattern level).** Script: `/tmp/rev/pat.py`, using pysat.
- I enumerated all labelled supports with d groups of two cells each (as pairs of partial matchings on the 2d cells for the b- and c-coordinates).
- I kept those that are linear, connected, tight, and have **no** perfect induced matching.
- For each, I asked SAT for a pattern satisfying exactly (Z)(D)(O)(S), with value-level supports, rank-2 or typed groups, and distinct `i_p`.

Results:

| d | supports enumerated | linear, connected | no perfect induced matching | tight | admit a pattern |
|---|---|---|---|---|---|
| 3 (exhaustive) | 5776 | 1824 | 584 | 512 | **0** |
| 4 (exhaustive) | 583,696 | 182,064 | 101,904 | 96,960 | **0** |
| 5 (300k random) | 300,000 | 92,357 | 68,371 | 66,728 | **0** |

- Sanity check: every support **with** a perfect induced matching at d=2,3 admits a pattern.
- The non-tight parity support at d=2 admits a pattern (two rank-2 groups). This is the paper's obstruction and shows that tightness is genuinely needed.

This strongly supports Theorem B-main, and hence Lemma F, at small size. It does not replace the missing written arguments.

## 6. Introduction and references

- **Issue 6.1 (line 16), unclear exposition.** "it bounds independence numbers of hypergraphs from below" has the direction unclear or reversed. The standard relation is that an independent/induced-matching set S gives `|S| <= Q(T)`, so subrank bounds such numbers from above, and is in turn at most slice rank. State the precise inequality.
- **Issue 6.2 (line 16), unclear exposition.** "bounded above by ... analytic rank" needs a citation and a precise form. Over finite fields, the relation between Q and AR is not as direct as Q <= GR <= SR.
- **Issue 6.3, typo.** The bibitem `ChenYe` is never cited.
- **Issue 6.4, unclear exposition.** The AVZ attribution ("described as largely unknown") should give the location of the statement.

---

## 7. Summary table

| Item | Verdict |
|---|---|
| Theorem 1 (det bound + border clause) | checked, no issue |
| Theorem 2 (`Q(T_H)=nu(H)`) | checked, no issue |
| Corollary 3 (hardness, factors 95/94, 48/47, 30/29, 23/22, Ω(k/ln k)) | checked against sources, no issue |
| Remark 4 | checked, no issue |
| Proposition 5 (W[1], ETH) | checked, no issue |
| Paragraph after Prop. 5 (XP algorithm, bipartite encoding) | correct; minor vagueness |
| Theorem 6 (`Q(<2,2,2>)=2`) | checked, no issue; verified computationally over F_2, F_3, F_5 (all kernels) and F_7 (normalised) |
| Remark on polarised Segre tensor | true (computationally checked), but "same argument" is wrong in the last step: issue 3.1 (fixable) |
| Section 5 definitions, `Q >= nu_ind` | checked, no issue |
| Lemma A0, A1 | checked, no issue |
| Lemma A2 (tightness) | conclusion correct (verified); one false sentence: issue 4.1 (fixable) |
| Theorem 7 / App. A main proof | checked, no issue; verified on 54 formulas incl. 13 unsatisfiable |
| Theorem 10 (conditional) | checked, no issue |
| Lemma B-diag | correct; typo `D^{-T}` → `D^{-1}` (5.2) |
| Lemma B-red | correct; two fixable sentences (5.4, 5.5) |
| Structure / sharing / propagation / segment lemmas | checked, no issue |
| Walk lemma | conclusion OK; false intermediate claim (5.6, fixable), muddled sentence (5.7) |
| Rank-one lemma | checked, no issue (+ SAT evidence) |
| Lemma B-onepath | false clause in the statement (5.8), apparently unused; delete |
| Lemma B-nocross | gap fixable by a sentence (5.9) |
| Lemma B-cross | checked, no issue |
| Lemma B-killer | correct; small omissions |
| Lemma B-G4 | correct; needs "owners free, so not one-sided" |
| Lemma B-jcell | gap fixable (siblings on owner cycles; 5.10) |
| Lemma B-cycles | checked, no issue (minor wording) |
| Lemma B-G1 | gap fixable (mixed case; 5.11) |
| Assembly / many rank-2 groups | **gap needing a new argument** (rule consistency lemma; 5.12) |
| Theorem B-main overall | not yet a complete written proof; no counterexample at d ≤ 4 (exhaustive) or in the d=5 sample |
| Abstract item (4) wording | overstated relative to the outline status (4.3) |
| Introduction statements (independence numbers, analytic rank) | unclear (6.1, 6.2) |
