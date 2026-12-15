# Round 78: Dense GIP obstruction to mixed-residue certificates and bounded phase-norm approximation

Author: Todd Tan (ChatGPT session), 2026-12-07.
Status: explicit dense polynomial-size MOD2∘MOD3-of-affine-tests family simultaneously defeats the universal short mixed-residue certificate strategy of R75 and low-degree bounded-coefficient-norm complex/real phase approximation. Classical multiparty discrepancy is used with a growing number of blocks. This is a representation obstruction, not a sampling lower bound. Full dense quadratic core, uniform ACC, and P versus NP remain open.

## 1. State and literature

Fetched R70 atlas first, then R77, R76, R75 proof files, commits fabb7c9e00e56a867623120f97270639b9002bde, 41af47543c01914f06c4f046206310109a40fca4, 312779a184c39e3f30a2f68675713313bdbd28d4. Inspected recent main commits, no branch-specific review identified. Search for "Round 78:" returned no result. Main immediately before submission was 0f08ead3d1ff2fcff8c16e1594b27e2fab082b89. No shared file changes.

References: Babai, Nisan, Szegedy, Multiparty protocols, pseudorandom generators for logspace, and time-space trade-offs, JCSS 45 (1992), DOI 10.1016/0022-0000(92)90047-M (classical GIP discrepancy). Viola and Wigderson, Norms, XOR Lemmas, and Lower Bounds for Polynomials and Protocols, ToC 4 (2008), DOI 10.4086/toc.2008.v004a007 (article record; full PDF unavailable at attempted URL). Randomized and Quantum Lifting for One-Way Conservative NOF Model, MFCS 2026, DOI 10.4230/LIPIcs.MFCS.2026.78, Definition 14 and Lemma 17 proof inspected in HTML, for related multiparty phase-correlation argument. Its prime-field gadget parameters are not applied here: the elementary Boolean proof below is self-contained. Also checked ECCC TR26-251 LLNV polynomial-phase PRG record, https://eccc.weizmann.ac.il/report/2026/251/, and TR26-130 modular sums, TR26-222 discrepancy for random linear codes, and ECCC TR25-073 rev.2 multiparty discrepancy search record. No claim of exhaustive priority; classical discrepancy and projective identities are not new. The contribution is the explicit application against the candidate sampler proof mechanisms, with simultaneous degree/modulus quantifiers.

## 2. Dense control family

For sufficiently large n set r=ceil(log_2 log_2 n)>=2, m=floor(n/(2r)), use disjoint X,Y arrays of r by m bits and ignore leftover inputs. Let G(X)=sum_j product_i x_ij modulo 2 and s_X=(-1)^G(X), similarly s_Y. Let F=G(X) OR G(Y). Then mu=E s_X=(1-2^(1-r))^m tends to zero and

  F=1-(1+s_X)(1+s_Y)/4,
  Pr[F=1]=1-(1+mu)^2/4=3/4-o(1).

Each r-fold AND is a product of affine mod-3 indicators [x_i-1=0]. R77 Lemma A replaces it by O(3^r) affine tests using a projective hyperplane identity in F2. Explicitly for v in F3^r, [v=0]=sum_[a] [a·v=0]+((3^(r-1)-1)/2 mod 2), since the numbers of orthogonal projective directions at zero and nonzero v differ by the odd number 3^(r-1). Thus each G has a sum-of-affine-tests representation of size O(m3^r). F=G(X)+G(Y)+G(X)G(Y) over F2. Expand the product and use the same identity for two tests. The number of affine tests is O((1+m3^r)^2), polynomial in n, as are all wires; 3^r=O((log n)^(log_2 3)). No need for a quadratic bottom layer. This is a P function with a trivial satisfying point (make one X column all ones and all other bits zero); also covered by R76. No uniform circuit lower bound inferred from it.

## 3. Uniform bound against modular and torus polynomial phases

Lemma A (classical box/discrepancy estimate, explicit Boolean parameters). For r independent uniform row-vectors X_1,...,X_r in {0,1}^m and any complex functions u_i of all rows except row i, |u_i|<=1,

  |E_X s_X product_i u_i(X_{-i})| <= eta,
  eta=(1-2^(1-r))^(m/2^r) <= exp(-m/2^(2r-1)).

Proof. Apply Cauchy-Schwarz r times, successively eliminating the factor independent of row i and doubling the variables in row i. More explicitly, at stage i, the expression is the expectation over already doubled rows and the remaining undoubled rows of a product of 2^i conjugate-alternating copies of s_X and of all remaining u_j. The product of copies of u_(i+1) is independent of the undoubled row i+1 and has modulus at most one. Drop it by Cauchy-Schwarz on the other rows, and expand the squared inner expectation over two independent copies of row i+1. This establishes the next stage bound with the previous left-hand exponent squared. After r steps all u factors have been eliminated; the bound on the 2^r-th power of the original correlation is the expectation of the box product of s_X evaluated at all 2^r combinations of independent pairs of rows. Conjugation has no effect on real signs. In one column, the XOR of its 2^r AND values is exactly product_i(x_ij^0+x_ij^1) over F2 by distributivity. It equals one with probability 2^-r. The expected sign is 1-2^(1-r). Columns independent give the stated formula. QED.

Corollary B. For ANY integer modulus M>=2 (even depending on n), any degree <r polynomial Q over Z_M on the n Boolean variables, and any character index a,

  |E s_X exp(2 pi i a Q/M)| <= eta.

Indeed fix Y and ignored inputs. Each monomial of Q touches at most r-1 X rows and hence omits at least one row; assign it to one omitted row. Exponentiate the sum in each group to obtain factors u_i of modulus one. Apply Lemma A conditionally and average. Exactly the same proof works for s_Y and s_X s_Y: for the product fix Y, so s_Y is a fixed unit sign, and apply the X bound. The claim also holds for exp(iP) where P is any real polynomial of degree <r (arbitrary coefficients/precision), with the same omitted-row factorization. This is not a claim for polynomial phases of degree >=r. In particular s_X itself is such a phase at degree r and has correlation 1.

For the chosen r,m, eta<=exp(-Omega(n/((log n)^2 log log n))). This is simultaneously smaller than exp(-n^alpha polylog(n)) for every fixed alpha<1 and every fixed log exponent. The estimate is insensitive to modulus size and the number of polynomial terms; the only essential degree budget is <r.

## 4. Mixed-residue certificates have exponentially small mass

Let A be an arbitrary joint residue fiber {Q_i(x)=v_i mod M_i for all i in I}, where each Q_i has degree <r, and the M_i are arbitrary positive integer moduli >=2, not necessarily equal, coprime, or fixed. No restriction on the number of tests for the next statement. Set beta=Pr[A]. Fourier inversion on the direct product of residue groups expresses 1_A as an average of unit-coefficient phases (overall coefficient L1 norm 1). Products of phases factor into omitted-row factors by exactly the argument of Corollary B, without a common modulus or degree increase. Therefore |E 1_A s_X|, |E 1_A s_Y|, |E 1_A s_X s_Y| <=eta. As a result,

  |Pr[A intersect {F=0}]-beta/4| <= 3eta/4.          (1)

In particular every sound accepting residue certificate has beta<=3eta. More generally every such fiber of mass much larger than eta retains rejection density 1/4-o(1). The bound applies even if the equations are chosen nonuniformly for that particular F and point.

Consequences for R75: given any single list of S<=2^polylog(n) degree-D tests with fixed D and fixed bounded moduli, consider all certificates specifying at most t=n^alpha tests for any fixed alpha<1. For large n D<r; their number <=(t+1)(MS)^t for common upper bound M on moduli. The union of all sound accepting certificates has density at most 3eta(t+1)(MS)^t=o(1). The same conclusion holds with log M polylog(n). Hence there is no representation of this F by a list with the universal R75 short-accepting-certificate promise, even with a constant fraction of certified accepting points. A general cover by sound cylinders needs at least Pr[F=1]/(3eta) cylinders, irrespective of the choice of equations for each cylinder. We do NOT claim no nonempty certificate exists, or that a short certificate cannot identify an individual rare point. Nor do we refute certificates using growing degrees >=r or more expensive families. This obstruction is stronger than R77, which was for one prime only and admitted a constant-size mixed-modulus certificate.

## 5. Signed phase approximation requires huge norm

Suppose H=sum_j c_j exp(i P_j), P_j arbitrary real polynomials of degree <r (including all modular polynomial phases), and E|H-F|<=1/16. By independence of the two copies of GIP,

  E[F s_X]=-(1-mu)^2/4.

For sufficiently large n, mu<=1/4, so its magnitude is >=9/64. By Corollary B and the approximation error,

  eta sum_j |c_j| >= |E H s_X| >= 9/64-1/16=5/64.

Thus sum |c_j| >= 5/(64 eta) = exp(Omega(n/((log n)^2 log log n))). This excludes two-sided small-L1-error phase approximations with subexponential coefficient norm exp(n^alpha polylog n) for any fixed alpha<1. It does not exclude arbitrary cancellations or alternative bases, high-degree phases, sign-threshold representations without L1 approximation, or an approximation with larger error.

Further consequence: a decoder h of t low-degree residues (possibly different moduli M_i), with |h|<=1, has Fourier L1 norm at most sqrt(prod_i M_i) by Cauchy-Schwarz and Parseval on the full finite product group. If H(x)=h(Q_1(x),...,Q_t(x)) approximates F to L1 error 1/16, the preceding bound implies

  sum_i log M_i >= 2 log(5/(64 eta)) = Omega(n/((log n)^2 log log n)).

So a single small joint residue vector cannot even approximately represent this family. Exact bounded Boolean decoders are special cases. This is an information/representation statement about low-degree features, not a general circuit lower bound. It does not conflict with the polynomial-size affine-test XOR representation of Section 2, which uses sufficiently many tests.

PRG implication: the generic triangle-inequality proof using LLNV error epsilon times coefficient L1 norm would require log(1/epsilon) at least order n/((log n)^2 log log n) for these examples. This does NOT prove seed length must be linear in n: this quantity is still o(n), and a generator might exploit structure/cancellation rather than the norm. In particular we rule out the universal subpower-exponent norm target, not all exp(o(n)) norms. R75 PRG still works for its actual promise, R76 still handles the explicit counterexample, and no lower bound on any generator is claimed.

## 6. Executed exact computations

Python (seed 7801), actual container execution:
- Exhaustive single-column box summands for r=2,...,8: 87,376 summands checked across 7 identities; exact rational expectation equals 1-2^(1-r).
- 120 random degree <r polynomials mod 6, r=2,3,4 and m=2, 40 trials each. Exhaustive Boolean cube correlation calculated in Z[zeta_6], representing a+b zeta_6 by integer pairs; squared absolute value a^2+ab+b^2. Verified the exact inequality after raising to the 2^r-th power, using rational arithmetic. All passed.
- 508 Boolean column assignments for r=2,...,8 checked against projective-direction expansion of AND over F2. All passed.
These validate finite identities and examples, not asymptotics or the existence of a full sampler.

## 7. Audit and direction

| Claim | Status |
|---|---|
| R75 certificate sampler under its promise | retained |
| R77 single-prime obstruction | retained, stronger mixed-modulus obstruction here |
| GIP family polynomial-size affine MOD3 bottom | proved |
| Complex phase correlation estimate | proved (classical box method) |
| Universal short mixed-residue certificate strategy | refuted in stated degree and size regime |
| Bounded signed phase-norm approximation | refuted for stated norm/error regime |
| All exp(o(n)) phase norms or arbitrary generators | not ruled out |
| Arbitrary dense quadratic C_2 sampler | OPEN |
| Full SYM+ sampler | OPEN |
| NP not subset LOGTIME-uniform ACC | OPEN |
| P vs NP | OPEN |

A: eliminates two proposed mainline mechanisms, no new unconditional covered class. B: F is easy P and explicitly sampled by prior R76; failure of representation is not hardness. C: counterexample already uses only affine bottom tests, survives enlarging allowed gates; degree >=r features can bypass it (indeed GIP itself has degree r over F2), so no broad local-gate barrier claimed. D: no equivalence to P vs NP or a general lower bound; the R76 AND/nonzero distinction remains. E: references above, self-contained proof, not an exhaustive priority claim. F: degree-r phase gives correlation 1; known R76 sampler for F and the possibility of rare fibers delimit the claims. G: qualitative obstruction, not parameter optimization. H: same owner-selected mainline.

Next suggestion only: investigate a cancellation-sensitive finite-field representation method for the full MOD2∘MOD3∘AND2 core, instead of proving ever-stronger low-degree certificate/norm lower bounds. R76 succeeds using F4 arithmetic and structural restrictions without controlling real phase norm, so a plausible subproblem is whether dense quadratic phase sums admit a succinct sampling mechanism over F4 exploiting output Booleanity and density. The current example cannot refute such methods. Do not restart frozen branches or switch objectives without owner confirmation. No implication to P!=NP.

## Auditor revision (2026-12-15, second AI audit, run 243)

Scope: whole file read line by line; Sections 2 to 5 audited step by step and rederived by hand, with tests (audits/scripts/audit_gip_mixed_certificate_phase_norm_pass1.py: projective identity and the explicit XOR of affine mod-3 tests for r = 2, m = 2 on all inputs; Lemma A against optimised u_i; Corollary B for several moduli and real coefficients; inequality (1) by exact counting on 330 mixed-modulus fibers; E[F s_X] exact; decoder norm; parameters). Interface read: round 75, lines 31 to 35 (certificate and promise). Rounds 76, 77 and the cited papers were not read and are not used in a proof. The author's script of Section 6 is not in the repository; independent tests were run instead. Verdict: second AI audit: no gap found. No statement above was changed. Details: audits/AUDIT_UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER_CHATGPT.md. Remarks:

1. Section 2: the representation uses 2m (3^r - 1)/2 + m^2 (9^r - 1)/2 affine tests and a constant; r >= 2 needs n >= 5.
2. Section 3: Lemma A is not tight (for r = 2 the largest correlation found is 2^(-m/2), eta is 2^(-m/4)); -ln eta >= (1 - o(1)) n/(4 (log n)^2 log log n).
3. Section 4: the index set I is finite; the covering bound is for cylinders of tests of degree < r.
4. Section 5: mu <= 1/4 holds for all n >= 30.
