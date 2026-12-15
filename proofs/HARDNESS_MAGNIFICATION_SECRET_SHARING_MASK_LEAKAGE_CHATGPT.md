# Round 48: The linear secret-sharing mask leaks the hidden hard functions

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a syndrome-to-secret-function recovery lemma, a joint relative Kolmogorov and circuit lower bound for the mask, a full-support conjunction characterization, hardness of both constant totalizations, a conditional instance-specific free-mask oracle attack, and a description-length obstruction to derandomizing the original incompressibility proof. These are barriers to a particular reduction architecture, not a general MCSP lower bound or a complexity-class separation. Only this new CHATGPT file is added. Read round 47 on main (blob 3421c4fb35ba881bcc27331f1ba7281f01084be9); no CLAUDE files, registries, or automations changed.

## 1. Primary-source audit

Hirahara, NP-Hardness of Learning Programs and Partial MCSP, ECCC TR22-119 (2022), https://eccc.weizmann.ac.il/report/2022/119/download/. Checked the actual text and relevant PDF page images: Lemma 4.5 (linear reconstruction from secret shares), Theorem 5.2 (CMMSA hardness for monotone DNFs), Lemma 8.1 (IW-style local encoding/list decoding), Lemma 8.2 (Uhlig direct-product circuits), Lemma 8.3 (randomized reduction), Theorem 8.5 (partial MCSP hardness), Theorem 8.7 (average-error MCSP by random filling). In particular Section 8 uses randomly chosen functions and the support of an encrypted secret-sharing distribution; it does not exhibit a succinct mask. This is a targeted audit of the relevant construction and statements, not an independent line-by-line reproof of all 48 pages or all imported PCP/IW/Uhlig theorems.

Use m for the number of CMMSA variables, nu for the number of formulas, Delta for their literal bound, w(k)>=1 for their integer weights, wmax=max w(k), theta>=1 for the nontrivial budget. In the polynomial-output regime of the paper, nu, wmax and lambda are polynomially bounded in m, Delta=floor(sqrt(log_2 m)) up to rounding, and lambda >= (m Delta wmax)^4, lambda >= theta. Each f_k is an independent uniform string of length L_k=lambda w(k). Lemma 8.3 sets s=theta lambda; Theorem 8.5 uses a circuit cap of order s/log s (choose a sufficiently large constant multiple for completeness), with log N=O(log m+Delta^2)=O(log m). In particular this chosen cap is polynomially large in m and not polylog N. This is a statement about the cap in the published reduction, not a claim that every YES completion must have that size. The source reductions are randomized polynomial time; neither deterministic near-linear time nor near-linear output length is guaranteed. These are independent failures of the round-47 magnification requirements.

Hirahara--Moshkovitz, Regularization of Low Error PCPs and an Application to MCSP, ISAAC 2023, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ISAAC.2023.39, gives a conditional deterministic NP-hardness result using a direct-sum property of an E function. Hirahara--Ilango, FOCS 2025, https://www.rahulilango.com/papers/MCSP-Proceedings-2025.pdf, proves conditional NP-hardness of total MCSP with additional assumptions. The CCC 2026 monotone learning hardness paper, https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.html, concerns different classes and encodings. The STACS 2026 paper on simple circuit extensions, https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/html/LIPIcs.STACS.2026.23/LIPIcs.STACS.2026.23.html, also discusses the oracle-independence barrier to totalizing Hirahara's partial construction. None of these retrieved results supplies the required deterministic resource-preserving reduction to the low-threshold masked problem. We have not rederived their full proofs.

## 2. Exact abstraction of the standard LINEAR sharing instantiation

The sharing lemma as stated in Hirahara gives linear reconstruction; the following proof assumes additionally that the sharing map itself is linear in the secret bit b and uniform random bits r. This is satisfied by the usual formula-based AND/XOR-splitting and OR/copying construction, with deterministic zero padding of unused share coordinates; it is not asserted for every imaginable sharing scheme permitted by Lemma 4.5. Affine offsets can also be included as public data. Fix the public data P=(formulas, weights, parameters, fixed NW design, choice of sharing scheme and all deterministic padding conventions), independent of the sampled f_k's.

For each fixed formula j, concatenate all its share coordinates into t_j bits, t_j<=Delta^2 in the stated construction. A linear sharing map is G_j(b,r); L_j=im G_j is the support when both secrets are permitted. L_(j,b) is the nonempty affine subspace of shares for secret b. Assume each access structure authorizes the full party set, so correctness makes L_(j,0), L_(j,1) disjoint and of equal dimension. No constant-false formula is needed for this abstraction; conflicting labels in the original reduction may be rejected as in its footnote 23. Let F_k=Amp(f_k) on ell input bits. For each of the t_j slots a let k_j(a) be its variable index. Let S_a subseteq [d] have size ell, with pairwise intersections <=rho. The paper chooses ell=c0 ceil(log_2(wmax lambda)), rho<=ell/(2c0) (rounding harmless), d=O(ell). Thus 2^rho=O(sqrt(wmax lambda)).

Define Y_j(z)_a=F_(k_j(a))(z|S_a). The support mask at a valid j is exactly

    W(j,z,xi) = [xi+Y_j(z) in L_j].                       (1)

The label-b indicator on the full address domain is

    Z_b(j,z,xi) = [xi+Y_j(z) in L_(j,b)].                 (2)

Invalid j codes can be assigned zero in these indicators. We only use fixed valid j. The full secret-sharing support is an affine translate, not a uniform random set of raw addresses.

## 3. Syndrome recovery and the joint mask lower bound

Lemma A. Let W be given by (1), and let h be any nonzero vector in L_j^perp. For any slot a* with h_(a*)=1,

    K^A(F_(k_j(a*)) | W,P) <= O(t_j 2^rho + polylog m)    (3)

for any fixed oracle A, where K^A is ordinary time-unbounded oracle Kolmogorov complexity. The same bound holds if W is replaced by the membership indicator of any public affine sharing support L'=u0+V, and h in V^perp is nonzero.

Proof. For a seed z, enumerate xi until membership returns one (the translated support is never empty). Then h dot xi = h dot Y_j(z), or add h dot u0 for the affine case. This computes p_h(z)=xor_(a:h_a=1) F_(k_j(a))(z|S_a). Set z|S_(a*)=u and all other seed coordinates to zero. Each term with a!=a* depends on at most rho bits of u; its restricted truth table, of at most 2^rho bits, can be encoded as advice. Xor these terms out of p_h(z(u)). This recovers F_(k_j(a*))(u) exactly. The indices and public design, row and lookup conventions cost polylog m bits, and the lookup tables cost <=t_j 2^rho. The program uses W and P (and may use A), with no computational-time restriction. QED.

For a mask define B to be the set of variable indices k for which some slot belonging to k occurs with nonzero coefficient in some parity check h of the full sharing subspace L_j of some formula j. This set is determined by P, not by random secrets. Equivalently these are the party indices appearing in some nonzero check, including fixed-padding constraints. For each k in B choose one such (j,h,a*) using P.

Theorem B. Fix any oracle A before sampling the independent uniform f_k's. With probability at least 1-2^(-m), simultaneously for the full mask W and the label-indicator masks Z_0,Z_1, their respective active sets B satisfy

    K^A(W | P) >= (1-o(1)) lambda w(B)                   (4)

when B is nonempty; likewise for Z_b with its affine-support direction space defining B_b. For circuits over a fixed complete bounded-fanin basis and optional A gates whose input wires are charged, this implies

    CC^A(W) >= Omega(lambda w(B) / log(lambda w(B)))      (5)

and the analogous bounds for Z_b.

Proof. The standard counting bound for relative descriptions, union-bounded over the <=2^m subsets T, gives K^A(f_T | P) >= lambda w(T)-2m for every T, except with probability <=2^-m. Here P and A are fixed before sampling, and tuple order and lengths are public. This event works for every possible active set, including the three considered masks. (Adjust an additive O(1) or deficiency by one if using a different convention for K.) By Lemma A,

    K^A(F_k | W,P) <= O(Delta^2 sqrt(wmax lambda)+polylog m)
                   = o(lambda).

For the last inequality use lambda >= (m Delta wmax)^4 and wmax>=1. The decoder underlying Hirahara Lemma 8.1 (gamma=1/2) gives a description of f_k given F_k and P, of length at most

    O(sqrt(L_k) poly(1/(eps delta)) + L_k H_2(delta) + ell)
      = o(L_k),

with delta=1/log m, eps=eps0/(2 Delta^2), eps0 inverse polylog m in the Theorem 8.5 regime. Roundings of L_k to powers of two only incur constant-factor overhead and do not change the little-o claim. More precisely the proof of Lemma 8.1 gives a short F_k-oracle reconstruction program that approximates f_k plus a short description of the error positions; it works relative to A by replacing calls to F_k with its recovered computation. This is a conditional decoding statement, not an invalid inference from an inequality between unconditional K values.

Concatenate the recovery and correction descriptions over k in B. Self-delimitation costs O(|B| log(m lambda wmax))=o(lambda w(B)). Hence K^A(f_B | W,P) <= o(lambda w(B)). By concatenating a W description with this conditional program,

    lambda w(B)-2m <= K^A(f_B | P)
                     <= K^A(W | P)+o(lambda w(B)).

Since lambda>=m^4, (4) follows. A circuit with g gates/wires on log N address bits can be described using O((g+1) log(g+log N+2)) bits in the stated basis and oracle-wire accounting. If g >= lambda w(B), (5) is immediate; otherwise log(g+log N+2)=O(log(lambda w(B))), yielding (5). This works with an A-oracle evaluation program even if A is uncomputable. The same proof with public affine offset applies to Z_b. QED.

The relative bound is per fixed A independent of the random choice, not simultaneous over all possible A. An oracle chosen after seeing the instance may simply encode W. No algorithmic complexity bound for the public data P is required for this conditional counting proof; P is available to the description programs.

## 4. Full support cannot realize nonconjunctive access structures

Theorem C. In a linear perfect one-bit secret-sharing scheme with correctness for the full party set, if the full share vector over both secrets has full support on F_2^t, then the access structure is a conjunction of a fixed nonempty subset of parties.

Proof. The linear map from (b,r) to the shares is surjective. Since b is recoverable from the full vector, the kernel of the sharing map is contained in the kernel of projection onto b. Thus b factors through a unique nonzero linear functional h* on the entire share space. (This also follows from the linear reconstruction property.) For a set of parties T, if it contains every party whose share coordinates intersect supp(h*), then it reconstructs b. Otherwise, choose an omitted coordinate with nonzero coefficient. Two full vectors differing in just that coordinate have identical observed shares but different b, and both occur with positive probability because the full support is all of F_2^t. Thus T cannot reconstruct b. Perfect privacy ensures a reconstructing set cannot be unauthorized. Therefore the access predicate equals the conjunction of these mandatory parties. QED.

Corollary: for a formula implementing a genuinely nonconjunctive access structure (e.g. x1 OR x2 with distinct variables), at least one nontrivial check exists and B is nonempty. So Theorem B applies without relying on gratuitous zero padding. If every formula has a full-support sharing scheme, every formula is semantically a conjunction; for the explicit monotone DNF source of Theorem 5.2 the mandatory sets can be obtained from the union of variables in a minimal term when the function is a conjunction (remove duplicate literals and subsumed terms, then there is one minimal term), and all-formula feasibility is simply whether the union of mandatory parties has weight <=theta. It solves the perfect-completeness vs low-soundness gap on this restricted source, since NO forbids an all-satisfying set of budget theta. Hence requiring full support everywhere removes the useful source hardness in this model.

Boundary: this does not prove the same statement for arbitrary nonlinear sharing; nor does a proper subspace imply that the access structure is nonconjunctive, because redundant padding may impose additional checks. For AND of two parties, shares r and b xor r have full support, and each individual party is private. For OR of two, shares (b,b) have support {(0,0),(1,1)} and a nonzero parity check. With NW encryption, mask membership is xi1 xor xi2 = F_1(z|S1) xor F_2(z|S2), explicitly illustrating the recovery lemma. A source formula with one necessary party can also have a padded share with a redundant fixed coordinate.

## 5. Both constant totalizations are hard, even on YES instances

Let Z_0,Z_1 be defined by (2). The canonical zero-fill completion is C_0=Z_1; the one-fill completion is C_1=1-Z_0. This is because the supports for the two labels are disjoint. In any correct linear sharing scheme for a nonconstant uniformly random secret bit, the two affine supports are nonempty and disjoint, so their common direction space is proper. Thus B_0 and B_1 are nonempty for every valid formula, even when the full mask has no checks. Apply Theorem B:

    min(CC(C_0), CC(C_1)) = Omega(lambda/log lambda)      (6)

where the equality notation here means both lower bounds, not an upper bound. Complementing changes circuit size by at most a constant. In fact each lower bound scales with its active weight. This is a random-secret high-probability statement independent of whether the source formula collection is YES or NO.

Boundary and strategic implication: (6) rules out obtaining a polylog-size total function just by filling every wildcard with the same bit, even for a trivial YES source. It does NOT show that every completion is hard on YES, which would contradict completeness; the paper supplies a larger O(theta lambda/log(theta lambda)) completion, and a nonconstant fill may exploit its structure. The full-mask lower bound (5) alone would imply only that at least one of the two constant fills is hard, using W=Z_0 OR Z_1. The affine-coset argument gives both.

For a general partial table with an ordinary mask circuit of size b and partial completion complexity p, zero filling Z has p<=CC(Z)<=p+b+O(1), by ANDing a valid completion with the mask. Hence a gap instance with YES p<=s, NO p>=S transfers to total Gap-MCSP with thresholds s+b+O(1), S if the gap remains positive. For polylog b,s and near-linear output this is a trivial transfer, not a solution of the total-MCSP hardness problem. Our mask obstruction explains why this transfer does not apply directly to the original reduction. It does not exclude every transformation into a different partial problem with a different mask.

## 6. Making the instance-specific mask a free oracle can destroy soundness

Proposition D. Suppose every variable used in the sharing construction is active in the full mask W, and t=max t_j<=Delta^2+Delta=log_2 m+O(sqrt(log m)). This holds, for example, for a variant with one extra zero-padded share bit for each used party, retaining a design with the same ell,rho bounds. We do not assert that every instantiation of the original paper has this property, or reprove NP-hardness for the variant. If the represented circuits may call an oracle for the SPECIFIC instance's W, then there is a completion of size o(lambda/log lambda), under the parameters of Section 1, irrespective of the source YES/NO status.

Proof. For each active k choose a (j,h,a*) as in Lemma A. Turn its recovery into a circuit: on u construct z(u) by fixing coordinates outside S_(a*), and query W(j,z(u),xi) for every xi with h dot xi=1 (or use the appropriate offset convention). OR the answers. This equals h dot Y_j(z(u)), since all valid xi have the same syndrome and at least one exists. Xor the small lookup tables for the other slots. The resulting W-oracle circuit evaluates F_k(u) with cost O(2^t log N + t(1+rho)2^rho), charging all incoming wires and using naive truth-table lookup circuits. No uniform synthesis is claimed: the small restricted tables are hardwired.

For each k and slot a, instantiate a copy on u=z|S_a; use at most m t copies. For each j, decode every share by xoring the relevant F_k values with xi, and recover b by the public linear reconstruction on the full party set. Select the output for j with a multiplexer. Cost is at most

    O(m t (2^t log N + t(1+rho)2^rho) + nu t log(nu+2)).

Since 2^t <= m^(1+o(1)), lambda >= (m Delta wmax)^4, 2^rho=O(sqrt(wmax lambda)), and nu is polynomially bounded with the original choice lambda >= nu^2 (or choose the polynomial exponent in that term large enough), this cost is o(lambda/log lambda). For the nu term it suffices that nu<=sqrt(lambda). All components agree on the support. QED.

Thus using the entire large, instance-specific mask as a free gate in the REPRESENTED circuits can bypass the original information cost of knowing many secret functions. It is not the same as the round-47 fixed A in PH, independent of the input. If W is available only to the merge algorithm, not to the represented witness circuits, the proposition does not apply; but the local short-query algorithm then must somehow implement the W access and retain sufficient information. This is a concrete model boundary, not an assertion that all mask oracles automatically break all hardness reductions.

## 7. The original incompressibility certificate is incompatible with short deterministic seeds

Proposition E. For any deterministic computable secret-table generator G(P,r) with a seed of length h, the entire tuple f_[m] has K(f_[m] | P) <= h+O(log(h+2))+O_G(1). Therefore a guarantee of relative-to-public-data incompressibility K(f_[m] | P) >= lambda w([m])-2m requires h >= lambda w([m])-O(m+log(h+2)). The published proof uses unconditional K(f_[m]) >= lambda w([m])-log m; the same argument with the public data encoded explicitly gives h >= lambda w([m])-|enc(P)|-O(log(lengths)+log m) for that exact certificate.

Proof: encode the seed self-delimited and run the fixed generator with P supplied, or encode P and the seed for the unconditional version. QED.

This does NOT prove that the randomized reduction cannot be derandomized; a deterministic generator may produce circuit-hard or time-bounded-K-hard tables with low ordinary K. It proves that short-seed deterministic generation cannot preserve the same incompressibility certificate when conditioning on public data, and cannot preserve the original unconditional certificate when the public encoding length is negligible compared with the total random bits. A nonuniform sequence of incompressible tables, or a generator with hardwired length-dependent advice of sufficient length, is not ruled out. No claim about necessary randomness for every reduction is made.

## 8. Decision

Close direct reuse of the published CMMSA linear-sharing reduction as a main magnification route. The threshold cap, mask, random incompressibility, and output expansion fail independently. Full-support sharing reduces the access structure to conjunctions; constant filling leaks a hard function; free instance-specific mask gates can erase the hardness. A fundamentally different nonlinear or time-bounded construction is not ruled out. The mask theorem itself fails the main-target test: even the one-variable YES source with redundant padding gives a hard mask, so its hardness does not distinguish P from NP. Also the conditional guarded-merge algorithm tolerates local PH gates, so these representation bounds are tool-only.

Next bounded research direction: exploit time-bounded rather than time-unbounded description complexity, in a target for which a near-linear conditional solver really exists. MMW already covers MKTP as well as MCSP (do not claim this as new). Examine random-access, per-address programs with a fixed polylogarithmic description/time cap and whether a deterministic time-hierarchy construction can force failure of all such programs while preserving reduction cost, using actual uniform diagonalization rather than random unbounded-K tables. First compare the MMW MKTP model with Hu--Lu--Oliveira, Hardness of Computing Nondeterministic Kolmogorov Complexity, ECCC TR25-203 rev.2 (July 2026), https://eccc.weizmann.ac.il/report/2025/203/ ; CCC 2026 version https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.9/LIPIcs.CCC.2026.9.html. Their whole-string nondeterministic time-bound model is not automatically the bitwise bounded-time model. Do not claim any hierarchy reduction until exact time, output length and oracle quantifiers are checked. For a successful deterministic near-linear transfer from a hierarchy-hard P language to the low-threshold MKTP target, P=NP plus MMW would yield a contradiction. No such transfer is proved.

| Claim | Status |
|---|---|
| Published partial-MCSP reduction parameter audit | checked relevant primary sections |
| Syndrome recovery and joint relative-K mask lower bound | proved for standard linear sharing |
| Full-support conjunction characterization | proved |
| Both constant fillings hard with random secrets | proved for linear sharing |
| Instance-specific free-mask oracle attack | proved under all-active/parameter hypotheses |
| Short-seed incompressibility certificate obstruction | proved, not a general derandomization impossibility |
| General nonlinear sharing or other succinct-mask reductions | open |
| Resource-preserving time hierarchy transfer | open |
| NP not subset P/poly / P vs NP | open |

Rules A--G: the new results are tools/obstructions only; the main proposed time-hierarchy transfer would separate P and NP. Simple YES sources serve as negative controls. Local PH-oracle compatibility is explicit. No implication equating arbitrary succinct-mask hardness to P!=NP is asserted. Recent literature was searched; no identical mask-syndrome theorem was identified in the retrieved sources, but no exhaustive priority search or first-discovery claim is made. The NW reconstruction pattern, linear algebra, conditional description-length argument, and counting are standard ingredients. No numerical experiment or machine formalization was used.


## Auditor revision (2026-12-15, second AI audit, run 256)

Scope: whole file read line by line; Sections 2 to 7 audited step by step with tests (audits/scripts/audit_secret_sharing_mask_leakage_pass1.py; details in audits/AUDIT_HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE_CHATGPT.md). Not audited: Section 1 (no paper was opened) and Section 8. The parameter regime, the form of the decoder of Hirahara's Lemma 8.1 and the claim that the published construction fits the abstraction of Section 2 are taken as quoted.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR. Theorem B is conditional on the quoted parameters and decoder; Proposition D also on item 3 below. No statement of the original text was changed.

1. MINOR, Lemma A: the bound (3) uses the design inequality only between slots of one formula, and needs distinct slots to have distinct sets; two slots may carry the same variable.
2. MINOR, Section 5: Z_0 and Z_1 have the same direction space, so B_0 = B_1, and this set contains the active set B of the full mask.
3. MINOR, Proposition D, "use at most m t copies": correct when the design sets are indexed by the slot position a in [t] and shared by all formulas. With design sets depending on the formula the count is nu t, and for nu up to sqrt(lambda) the term nu t^2 rho 2^rho = lambda sqrt(wmax) polylog is not o(lambda / log lambda). The shared design is a hypothesis of the proposition.
4. MINOR, Theorem C: in a linear scheme every party set either determines b or has identical view distributions for b = 0 and b = 1, so perfect privacy is automatic and not an extra hypothesis. Confirmed exhaustively for all linear schemes with at most 4 share bits and 3 random bits, with every partition into parties.
5. MINOR, Theorem B: the bound is void when B is empty; by Section 5 this does not happen for Z_0 and Z_1.
