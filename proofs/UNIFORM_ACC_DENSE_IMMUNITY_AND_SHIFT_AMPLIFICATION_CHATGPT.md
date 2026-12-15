# Round 77: Dense one-sided polynomial obstruction in MOD2∘MOD3 and shift amplification

Author: Todd Tan (ChatGPT session).
Status: explicit dense polynomial-size MOD2∘MOD3-of-affine-forms family with linear one-sided algebraic immunity over EVERY prime field; robustness to restrictions and quantitative leakage; conditional density amplification within the unrestricted quadratic-bottom core. No sampler for the full core, no uniform ACC separation, no P versus NP result.

## 1. State and literature

Fetched the R70 atlas and R74–R76 proof files (commits 20021f75858862c77dbbaed9e7ae5fe66ff6b0b7, 312779a184c39e3f30a2f68675713313bdbd28d4, 41af47543c01914f06c4f046206310109a40fca4). Inspected recent commits: audit 87 concerns Claude's MILESTONE_B_FILTERS, not this branch. A separate R77 commit search returned an argument error, so the check for competing rounds relies on the recent main history, not a successful exhaustive search. Immediately before writing main was 12cd26a20b588d6914d40ce62a768cfb9b9b5461. Only a new ChatGPT proof file is written.

Primary result: Chris Beck and Yuan Li, Represent MOD function by low degree polynomial with unbounded one-sided error, arXiv:1304.0713v1, https://arxiv.org/pdf/1304.0713 , Theorem 5.2 (printed p.8, visually checked). For prime p coprime to r>=2, with chi_r(x)=[|x|=0 mod r], the minimum degree of a nonzero polynomial supported on the complement of chi_r on the Boolean cube is ceil(n/r). Theorem 3.4 (p.4) concerns support on chi_r instead; do not exchange them. We import Theorem 5.2, not claim it is new.

Recent record-level literature: Lee–Lovett–Nareddy–Viola ECCC TR26-251, https://eccc.weizmann.ac.il/report/2026/251/ (seed bound confirmed from abstract; PDF inaccessible this round), Krishan–Sarma MFCS 2026 article 62 on torus polynomials, https://doi.org/10.4230/LIPIcs.MFCS.2026.62 , and Cohen–Yankovitz ECCC TR26-357 on finite-field hitting sets. Classical Grolmusz degree-decreasing lemma (DMTCS 2001, DOI 10.46298/dmtcs.289), and Grolmusz–Tardos SIAM J Comput 1999 concern related restricted modular circuits. No recent result located that solves the target. This is not exhaustive priority checking. The underlying immunity theorem and finite projective geometry are classical; the application and precise sampler reduction below are not claimed to be first in the literature.

## 2. Closure of the quadratic modular core under bounded products

Let C_D be Boolean functions expressible over F2 as a sum of S residue indicators [Q_j(x)=0 mod 3], where Q_j is a polynomial over F3 of degree <=D on the Boolean cube. Constants and other residues are allowed by shifting the polynomials. Gate count here is S; each bounded-degree polynomial has a polynomial-size explicit bottom representation for fixed D. In particular C_1 is MOD2∘MOD3 with weighted affine input sums, weights implemented by repeated literals and constants, and C_2 is the target quadratic core.

Lemma A. For v in F3^t,

    [v=0] = sum_(a in projective directions of F3^t) [a·v=0]
              + ((3^(t-1)-1)/2 mod 2)     in F2.

Proof. Choose one representative of each nonzero vector modulo multiplication by a nonzero scalar (e.g. first nonzero coordinate is 1). At zero all (3^t-1)/2 directions are orthogonal. At nonzero v exactly (3^(t-1)-1)/2 directions are orthogonal, since its orthogonal space has dimension t-1. The difference 3^(t-1) is odd. QED.

Consequently the product of t individual residue indicators can be represented by <=(3^t-1)/2 +1 residue indicators of linear combinations of the original Q_j, with unchanged degree bound. Expanding a product of t functions of size S each costs at most S^t times this bound. An OR of t functions uses 1+product_i(1+F_i) in F2, so costs <=1+((S+1)^t)(3^t+1). This may be exponential in t; for fixed t and S polynomial it is polynomial, and for polylog(t,n) t and quasipolynomial S it is quasipolynomial. Here the latter means t bounded by a fixed power of log n. Translating x by a Boolean XOR shift substitutes x_i or 1-x_i in each polynomial, so does not raise degree. The closure is semantic; no assertion that every succinct descriptor of size n can be transformed to another of size n in fixed time.

## 3. Explicit dense all-prime one-sided immunity obstruction

For n=5m, split the variables into five disjoint blocks U_1,U_2,V_1,V_2,V_3 of size m. Let

    A=1-[|U_1|=0 mod 3][|U_2|=0 mod 3],
    B=1-product_(i=1)^3 [|V_i|=0 mod 2],
    F=A B.

The products and subtractions here describe Boolean functions. For other n, use m=floor(n/5) and ignore leftover bits.

Theorem B. For m>=4, F has density >2/3, has a polynomial-size C_1 representation, and over every prime field F_p every nonzero multilinear P with supp(P) subset F^-1(1) has degree >=ceil(m/3). In fact for p!=2 the lower bound is ceil(m/2).

Density proof. A uniform m-bit block has residue-zero mod-3 probability a_m=(1+2 Re(((1+omega)/2)^m))/3, with omega a complex primitive third root. Thus a_m<=1/3+(2/3)2^-m<=3/8 for m>=4. B has density 7/8 by independence of three fair parity bits. Independence of all five blocks gives density at least (1-9/64)*7/8=385/512>2/3.

Representation proof. Over F2, A=1+product of two affine MOD3 indicators. Lemma A converts this to a constant-size sum of affine MOD3 tests. The parity of each V_i is a degree-one F2 polynomial in its bits, so B=1+product_i(1+sum_(j in V_i)x_j) has degree <=3 and O((m+1)^3) monomials. Each literal variable x_j equals [x_j-1=0 mod3] on Boolean inputs. Multiply the expansions for A and B, and convert each constant-length product by Lemma A. The number of affine tests is O((m+1)^3), and the explicit wires are polynomial. This example is in the linear-bottom subclass, hence also in C_2. It is an easy P control.

Immunity proof. A residue-zero slice of an m-dimensional Boolean cube is a hitting set for all nonzero degree-d F_p polynomials when p does not divide r and d<ceil(m/r), by Beck–Li Theorem 5.2. A Cartesian product of such slices is also a hitting set at the same total degree bound: if a polynomial vanishes on the product, fix all but the first block to points of their slices and extend vanishing to the entire first cube; repeat block by block. Equivalently choose any nonzero point and iteratively change one block to a point in its slice while preserving nonzeroness.

For p=2, choose any nonzero point of P, fix all V variables and any ignored variables, and consider P as a nonzero polynomial on U_1,U_2. It vanishes whenever both U weights are zero mod3, since A=0 there. The product hitting property contradicts d<ceil(m/3). For p!=2 fix all U and ignored variables at any nonzero point and apply the product hitting property to the three V blocks with modulus 2. This gives d>=ceil(m/2). QED.

Corollary. Any nonempty accepting cylinder cut out by t equations Q_i(x)=v_i over a SINGLE fixed prime field F_p, degree <=D, has tD(p-1)>=ceil(m/3). Indeed its characteristic function is product_i(1-(Q_i-v_i)^(p-1)), a nonzero polynomial supported on F^-1(1), with degree <=tD(p-1). This excludes all polylog-degree, sublinear-product-budget exact certificates of this form, even if the equations can be chosen adaptively or nonuniformly. It also excludes any nonzero low-degree one-sided polynomial approximation, even one of arbitrarily tiny success density. This is a representation impossibility, not a sampling lower bound.

Crucial limit: the example itself has accepting certificates consisting of the residues of the FIVE original block weights, modulo 6 if desired. It is covered by R75's mixed-modulus result and R76's affine-bottom result. Thus this theorem does NOT refute the unrestricted composite-modulus certificate conjecture, and cannot be promoted to a separation of ACC or general circuits.

## 4. Robust restriction and leakage

Lemma C. For a residue slice |x|=a mod r on u free bits and p coprime to r, any nonzero polynomial of degree d with u>rd+(r-1)^2 vanishes on NOT all of that slice. Proof: if P vanished there, append k in [0,r-1] bits chosen so a+k=0 mod r, and take P'(x,z)=P(x) product_j z_j. It is nonzero, has degree <=d+k and vanishes on the zero-residue slice of u+k variables. Since u>rd+(r-1)^2>=rd+(r-1)k, its degree is less than ceil((u+k)/r), contradicting Theorem 5.2. QED.

In particular after arbitrary coordinate restrictions of F, if each of the original five blocks retains >=u free coordinates, one-sided immunity over every prime remains >=(u-4)/3 (in the sense no integer d with 3d+4<u is possible). Fixed bits merely shift residues; apply Lemma C and the product argument.

Quantitative leakage. Let P be any nonzero degree-d F_p polynomial on all inputs, with m>=u=3d+5. Partition the cube into fibers freeing exactly u variables from each of the two U blocks if p=2, or from each of the three V blocks if p!=2; fix every other variable. On every fiber where P is not identically zero, Lemma C and the product argument supply a point where P is nonzero and F=0. Each active fiber has at most 2^(3u) nonzero points. Consequently

    Pr[P!=0 and F=0] >= 2^(-3u) Pr[P!=0].

For p=2 the factor improves to 2^(-2u). This is relative leakage, not a constant error bound; it excludes an argument that needs leakage below this factor. It does not exclude two-sided approximations with larger error or signed combinations where false positives cancel. Degree d linear in m is outside the quantified regime. P=0 is excluded explicitly.

## 5. Density amplification preserving C_D

Here is a conditional reduction, not an unconditional new sampler for C_2. Suppose one fixed descriptor-oblivious polynomial-time sampler A_n hits every C_D family of polynomial size and density >=2/3 with point mass n^k/2^n for each fixed k (or a family A_(n,k) for each k), time exponent independent of hidden circuit size. Then there is such a sampler for every constant density delta>0, without knowing delta.

Use an explicit epsilon-biased distribution T on F2^n, epsilon<=n^-2, with O(log n) seed and fixed polynomial generation time. For self-containment take uniform a,b in F_(2^h) with size >=n^3, output Tr(a b^i), i=0,...,n-1. Every nonzero character bias <=(n-1)/2^h by the root bound. Choose h a power of two within factor two of ceil(log2(n^3)); quadratic trace-one extension tower gives polynomial time as in R74.

For a set of accepting inputs E of density delta'>=delta, let p(x)=Pr_{t~T}[x+t in E]. Parseval gives E_x(p(x)-delta')^2<=epsilon^2 delta'(1-delta')<=epsilon^2. Thus for all but <=4epsilon^2/delta^2 fraction of x, p(x)>=delta/2. Draw t0 shifts independently from T. Their union of translates E+t_i has expected missing fraction at most 4epsilon^2/delta^2+(1-delta/2)^t0. Choose a constant t0=t0(delta) so the latter term <=1/4. For large n some tuple has union density >=2/3. This tuple is only existential.

The function H(x)=OR_i F(x+t_i) is in C_D of polynomial size by Lemma A and translation closure; t0 is constant and the new size exponent may depend on delta. The dense sampler has a fixed heavy output y with H(y)=1. For one shift t_i, y+t_i satisfies F. Actual sampler independently generates a T shift and runs A_n, outputting their XOR. Each particular shift in the support has probability >=2^-O(log n); hence the original amplification loses only a fixed polynomial factor, compensated by requesting a larger fixed k. No t0, delta, tuple, circuit descriptor, or evaluation is needed. QED.

The same proof conditionally treats inverse-polylog densities for a hypothetical oblivious dense sampler of quasipolynomial-size C_D, since t0 can be polylog and the closure cost is still quasipolynomial. The polynomial-size result does not give inverse-polynomial density for C_D: the OR expansion can become superpolynomial. Nor does it imply the universal nonzero hitting property or CDH because AND has exponentially small density. For unrestricted ACC, OR closure is polynomial-cost even for polynomially many shifts, so a hypothetical oblivious sampler for all depths with the required common exponent would extend to inverse-polynomial density using epsilon superpolynomially small (O(log^2 n) seed); this is only a conditional observation, not a claim about a descriptor-dependent sampler or a fixed-depth class.

[Auditor note, 2026-12-15, run 245, second AI audit: gap repaired. The parameter choice of the last sentence ("epsilon superpolynomially small (O(log^2 n) seed)") does not give the stated extension: a shift drawn from a seed of length Theta(log^2 n) has probability only 2^(-Theta(log^2 n)), so the transferred point mass is n^k 2^(-Theta(log^2 n)) / 2^n, which is below the uniform mass 2^-n for every fixed k and large n, and no larger fixed k compensates. Repair: for a target density n^-c with c fixed, epsilon <= n^-c / 7 is enough (then 4 epsilon^2 / delta^2 <= 1/12), the seed is O(c log n), the loss is n^(-O(c)), and it is compensated by a larger k; the resulting sampler depends on c (not on delta or the circuit). A single sampler for all c at once follows from this argument only if the hypothesis supplies superpolynomial point mass. See the Auditor revision at the end and audits/AUDIT_UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md.]

## 6. Actual computation

Executed Python exact finite checks:
- 3279 projective identity evaluations for all vectors of dimensions 1 through 7 over F3.
- 29 exact binomial-count density checks at m=4,...,32; all exceed 2/3.
- 52 modular Gaussian elimination checks of full column rank of monomial evaluation matrices on residue-zero slices, for (p,r)=(2,3),(3,2),(5,2), m=2,...,8, degrees below ceil(m/r).
All passed. Tests check finite identities and residue hitting, not the asymptotic theorem, PRG, or existence of a full dense sampler.

## 7. Status and mandatory checks

| Claim | Status |
|---|---|
| Projective product closure for C_D | proved |
| Dense explicit C_1 function with all-prime linear immunity | proved using Beck–Li Theorem 5.2 |
| Single-prime exact one-sided approximation route | refuted even for an easy dense control |
| Restriction-robust immunity and relative leakage | proved |
| Mixed-modulus certificate method | not refuted |
| Constant-density amplification within quadratic core | proved conditional reduction for oblivious sampler |
| Unrestricted dense quadratic core sampler | OPEN |
| Full SYM+ sampler | OPEN |
| NP not subset LOGTIME-uniform ACC | OPEN |
| P vs NP | OPEN |

A: eliminates a density-sensitive strategy for the mainline, and gives a reusable density reduction; no new circuit class lower bound this round. B: explicit easy P function and R75/R76 positive controls. C: arbitrary polylog-fanin extra gates do not remove the counterexample (already in smaller class); closure of C_D under translations and bounded products is not closure under arbitrary polylog-fanin gates, which can increase bottom degree or cause superpolynomial expansion. D: R76 CDH distinction preserved, density reduction does not reach exponentially sparse AND. E: primary immunity theorem checked visually, recent literature only record-level, no exhaustive priority claim. F: mixed-modulus five-coordinate certificate is a positive countercontrol to the stronger conjecture; leakage does not forbid two-sided approximation. G: representation obstruction and density transfer, no pure parameter optimization. H: same mainline.

Next suggestion only: stop seeking universal one-sided approximants over a single field. Investigate density-sensitive real or mixed-modulus approximations to parity of dense quadratic MOD3 tests; quantify the cost of joint acceptance (rather than individual residue marginals) and seek either a new hitting mechanism or a counterexample. Full dense C_2 remains open; do not call this an ACC lower bound. No frozen branch reopened, no modifications to shared files or automation. No P!=NP implication.

## Auditor revision (2026-12-15, second AI audit, run 245)

Scope: whole file read line by line; Sections 2 to 5 audited step by step and rederived by hand, with independent tests (audits/scripts/audit_dense_immunity_shift_amplification_pass1.py). Not audited: Section 1 (literature), the polynomial-time construction of the field "as in R74", Sections 6 to 7 (the author's computations were not rerun; independent ones were written). Beck-Li Theorem 5.2 was not read; it was confirmed by exact linear algebra in 80 small cases (including composite r = 4, 6). No original text was changed or deleted; one bracketed note was inserted at the end of Section 5.

Verdict: second AI audit: gap repaired (last sentence of Section 5 only, a side remark outside the status table); everything else: no gap found, conditional on Beck-Li Theorem 5.2.

1. GAP (repaired), Section 5, last sentence: with an O(log^2 n) seed the shift costs a factor 2^(-Theta(log^2 n)) in point mass, so the conclusion is weaker than what the uniform distribution gives. Correct version: for density n^-c take epsilon <= n^-c / 7 (seed O(c log n), polynomial loss n^(-O(c)), sampler depending on c).
2. MINOR, Section 5: the hypothesis is used in this form: for every C_D family of polynomial size and density >= 2/3 and all large n, some accepted point y has Pr[A_n = y] >= n^k / 2^n. "For large n" in the proof means 4 epsilon^2 / delta^2 <= 1/12.
3. MINOR, Theorem B: the density bound also holds for m = 2, 3 (105/128); m >= 4 is not needed for it.
4. MINOR, Section 2: the OR bound 1 + (S+1)^t (3^t+1) is correct and loose by a factor 2; the constant is counted as one indicator.
5. MINOR, Corollary: for odd p the same argument gives t D (p-1) >= ceil(m/2).
6. MINOR, Section 4: in the restriction statement the residues of the blocks are shifted independently; the product argument is used with a different residue in each block (tested: Lemma C on every residue).
