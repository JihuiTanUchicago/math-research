# Round 76: Low-weight witnesses for alternating modular circuits with gatewise sparse interactions

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: unconditional descriptor-oblivious sampler for a new class of alternating modular circuits, allowing dense union of interaction graphs, arbitrary fixed bottom moduli (including moduli sharing factors with the top prime), and a polylog-degree top decoder over a fixed prime field. Proved a precise limitation of universal low-weight hitting: extending it to unrestricted nonzero circuits would require superpolynomial AND lower bounds. Full uniform ACC and P versus NP remain open.

## 1. State restoration and literature

Fetched BARRIER_ATLAS_CHATGPT.md first, then the three latest ChatGPT files R73, R74, R75 (commits 196aa35a681231ca11d79aa477cecc88d32c92e6, 20021f75858862c77dbbaed9e7ae5fe66ff6b0b7, 312779a184c39e3f30a2f68675713313bdbd28d4). Checked recent commits and searched for R75 reviews and R76; no specific new review or competing R76 found in the targeted search. Immediately before commit, main was abe62d77d5714e2d5d2a0100d63e6a8b08e62898 (Claude round 1306). No shared file edited.

Sources:
- Grolmusz and Tardos, Lower Bounds for (MOD_p - MOD_m) Circuits, SIAM J. Comput. 1999, ECCC TR98-036, https://eccc.weizmann.ac.il/report/1998/036/ . Their degree-decreasing and random restriction arguments cover important restricted cases. We do not claim a new AND lower bound for the classical linear-bottom case.
- Kawałek et al., Violating Constant Degree Hypothesis Requires Breaking Symmetry, STACS 2025, https://doi.org/10.4230/LIPIcs.STACS.2025.58 , HTML full text inspected, in particular Theorem 1, Theorem 3, Corollary 4, Section 5. Their exponential lower bound for constant degree assumes syntactically symmetric circuits. Their introduction and Section 5 discuss prior sparse-connection and sublinear-multiplication lower bounds. Do not silently drop symmetry or claim the unrestricted CDH.
- Optimal Lower Bounds for Symmetric Modular Circuits, ICALP 2026, https://doi.org/10.4230/LIPIcs.ICALP.2026.187 ; On CC0 Lower Bounds for AND via Torus Polynomials, MFCS 2026, https://doi.org/10.4230/LIPIcs.MFCS.2026.62 ; recent lower bounds arXiv:2612.00720. These recent papers were checked at abstract/HTML record level, not used as mathematical premises.
- Santhanam, An Algorithmic Approach to Uniform Lower Bounds, CCC 2023, https://doi.org/10.4230/LIPIcs.CCC.2023.35 , Theorem 21 and Corollary 22, conference page 35:16 visually checked again.
- LLNV ECCC TR26-251, and Chattopadhyay et al. TR26-208 revision 1, Lee–Viola TR25-071 revision 2, checked at record level; LLNV PDF download failed this round. No reliance on their PRGs in this proof. R75's PRG application remains separate.

The algebra below is self-contained and uses classical finite-field Fourier inversion, binomial coefficient identities and a union bound. The new target is a sampler, not priority for the classical modular circuit lower bounds. No exhaustive priority check for the precise gatewise graph criterion or product-functional proof.

## 2. Product-functional low-weight lemma

Let K be a field containing a finite multiplicative subgroup Gamma of size M>=2. Consider a nonzero function f:{0,1}^v -> K represented by R>=1 rank-one terms

    f(x)=sum_(j=1)^R c_j product_(i=1)^v f_ji(x_i).

For each j there is an exceptional set E_j of at most c coordinates (different sets for different j). For i not in E_j the univariate factor satisfies f_ji(0)=1, f_ji(1) in Gamma. On E_j there are no restrictions.

Lemma A. Some nonzero input has Hamming weight at most

    c + log(R)/log(M/(M-1)).

Proof. Choose a minimum-weight nonzero input of weight t. If t<=c there is nothing to prove. Fix its complement to zero. All proper subsets of its support have weight less than t, hence give zero. On the remaining t bits the restricted function is a nonzero scalar multiple of AND_t. The rank-one representation retains the same bound on exceptional coordinates, with constants absorbed into c_j (zero terms may be discarded).

Choose lambda_i independently uniformly in Gamma and define L_i(g)=g(1)-lambda_i g(0). The tensor product L=otimes_i L_i is a linear functional on the space of functions on the t-cube; on AND_t its value is 1. For term j each regular coordinate has probability 1/M to annihilate its factor, independently across coordinates. Thus the probability that the whole term survives is at most (1-1/M)^(t-c). If R times this quantity is <1, some choice annihilates every term, contradicting the nonzero value on the restricted f. Rearranging proves the lemma. QED.

The lemma is insensitive to the coefficient size or computation time. No actual use of the functional by the sampler is needed. For R=1 and c=0 the all-zero input is nonzero, consistent with the bound. For AND_t itself, take a single product of x_i factors, all exceptional: c=t. Thus exceptions cannot simply be dropped. The same proof works after arbitrary coordinate restrictions, retaining the upper bound on c.

## 3. Affine modular tests, including the characteristic-dividing case

Fix a prime q for the decoder field, and a finite collection of integer bottom moduli m>=2. Write each m=q^e m', gcd(q,m')=1, and Q=q^e (Q=1 allowed). Choose a common integer M>=2 coprime to q divisible by all m' (if their LCM is 1, multiply by any fixed prime different from q). A finite extension K of F_q contains a cyclic subgroup of order M: choose extension degree with q^k=1 modulo M, and use cyclicity of its multiplicative group. This is only an existence argument.

Lemma B (affine modular test). For an affine function L(x) over Z_m and any acceptance set A subset Z_m, the function g(x)=1[L(x) in A] has a rank-one expansion with at most C_m (v+1)^(Q-1) terms, each having at most Q-1 exceptional coordinates in the sense of Lemma A. The constant may depend on the fixed moduli. If Q=1 no exceptions are needed.

Proof, coprime component. For the residue modulo m', Fourier inversion in K is legal since m' is invertible in characteristic q and K contains a primitive m'-th root omega. A residue indicator is a linear combination of the characters omega^(a L(x)), a=0,...,m'-1. Each character of an affine sum is a product of regular univariate factors (1, omega^(a b_i)), up to a constant.

Proof, q-power component. Choose nonnegative integer representatives of the affine coefficients and offset modulo Q, so L_Q(x)=c+sum b_i x_i is an ordinary nonnegative integer on Boolean inputs. In F_q[T]/(T^Q),

    (1+T)^(L_Q(x)) = (1+T)^c product_i (1+x_i((1+T)^(b_i)-1)).

The coefficient of T^j for 0<=j<Q is a polynomial in x of degree at most j, because each selected nonconstant factor contributes at least one power of T. It is also binom(L_Q(x),j) mod q. Since (1+T)^Q=1 in this ring, each coefficient depends only on L_Q mod Q. The Q by Q matrix of values binom(r,j) mod q, 0<=r,j<Q, is triangular with ones on the diagonal. Thus its columns span all functions of the residue; in particular each residue indicator is a polynomial in x of degree <=Q-1. For Q=1 the indicator is constant.

Combine the two components by CRT: sum products of their residue indicators over pairs representing A. Expand the q-power component polynomial into squarefree monomials (x_i^2=x_i on Boolean inputs). Each monomial gives <=Q-1 exceptional coordinates, and the coprime component characters are regular on every other coordinate. Number of terms is bounded by the claimed constant times sum_(j<=Q-1) binom(v,j) <= C_m(v+1)^(Q-1), adjusting constants for fixed moduli. QED.

This proof also handles arbitrary Boolean residue predicates, negated tests, signed weights and repeated children. Crucially we did not attempt Fourier inversion at a modulus divisible by the field characteristic.

## 4. Gatewise vertex cover and arbitrary low-degree decoder

Let P_i be the unique squarefree coefficient polynomial over Z_(m_i) representing the integer count modulo m_i on Boolean inputs. Existence and uniqueness follow from the Boolean subset-zeta transform, triangular with diagonal 1 over any ring. Let G_i be its semantic interaction graph: an edge is a pair of variables occurring together in some nonzero coefficient monomial. Restricting coordinates cannot create an edge not already present on the remaining variables; cancellation can remove edges. Suppose each G_i has a vertex cover of size <=c0, with no common cover required.

If the cover is fixed to a Boolean pattern, P_i on the other coordinates is affine, since no monomial contains two variables outside the cover. Split each gate function g_i=1[P_i in A_i] into its at most 2^c0 cover-pattern indicators times the affine residue tests from Lemma B. Each cover pattern is a product of univariate delta functions, all exceptional; its regular factors outside the cover remain as in Lemma B. Consequently each g_i has at most B=C 2^c0 (v+1)^a0 terms and <=c0+a0 exceptions per term, where a0=max_i(q^e_i-1) is fixed and C is a constant depending on the allowed moduli.

Let the output F(x)=h(g_1(x),...,g_S(x)) be Boolean-valued and assume h on Boolean input vectors has a polynomial representation over F_q of degree D. This can be a semantic promise; its coefficients need not be found. Squarefree expansion of h has at most sum_(j<=D) binom(S,j) <=(S+1)^(D+1) terms (cap D by S if necessary). Multiplying the expansions of at most D bottom tests per term gives a representation of F over K with

    R <= (1+S B)^(D+1),
    c <= D(c0+a0).

Regular factors multiply to regular factors because Gamma is a group. Exceptions lie in the union of at most D exceptional sets. Constants can be absorbed into coefficients; all resulting sums are purely existential.

Theorem C. If F is nonzero, there is a satisfying input of Hamming weight at most

    O_(q,moduli)((D+1)(c0 + log(S+1) + log(v+2))).

This is Lemma A with the preceding counts. It is valid after arbitrary coordinate restrictions of P_i and with h unchanged.

The theorem includes MOD_(q^e) at the top with fixed e, by the binomial argument of Lemma B applied directly to its Boolean inputs; any constant number of same-prime-power modular layers above the bottom layer also has constant degree under composition. Polylog-fanin arbitrary Boolean gates, ANDs and ORs interleaved with such top layers give degree polylog(v_original) when depth is fixed. More generally the semantic degree promise is all that is needed. This includes dense top polynomials with many monomials and does not require a short accepting certificate over the bottom gates.

Top field prime q and all bottom moduli fixed are sufficient; a top MOD with two different prime factors does not automatically admit the required low-degree polynomial over one field. The input degree of P_i is unrestricted in this theorem; only its graph and vertex cover matter. An arbitrary dense quadratic may have a large cover, and the theorem gives no improvement there.

## 5. Random restriction: sparse graphs per gate, dense union allowed

Theorem D. On n original variables, suppose there are S<=n^b bottom modular tests g_i for some fixed b, with any fixed finite set of moduli, and their semantic interaction graphs each have <=n^(2-delta) edges for some fixed delta>0. No bound is imposed on the union of all graphs. The Boolean decoder h has F_q degree <=polylog(n) with any fixed exponent, for a fixed prime q. If F has density >=2/3, a single ordinary polynomial-time sampler, independent of b, delta, q, the moduli, the degree exponent, and the circuit descriptor, gives some satisfying y point mass

    Pr[A(1^n)=y] >= 2^(-n+Omega(n^(min(delta,1)/3))).

In particular it meets Santhanam's requirement for all fixed k. Neither the coefficient polynomials, the graphs, nor their covers are computed. Repeated indexed terms and difficult multiplicities modulo m are allowed. The same proof even permits S quasipolynomial if the independence parameter is increased to dominate its unknown exponent, but we do NOT claim that extension with the present O(log^2 n)-bit mask. Restrict to polynomial S here.

Proof.
1. Let delta0=min(delta,1). The sampler chooses j among 0,...,ceil(2 log_2(n+2)), using O(log log n) bits with a default for invalid encodings. Set rho=2^-j. With a 2t-wise independent Bernoulli-rho mask, t=ceil(log_2(n+2)), select free coordinates J. Use polynomial evaluations at distinct labels in a binary field of size 2^l >= (n+2)^2 times a fixed factor, with l=O(log n) large enough to represent every allowed dyadic rho exactly. Uniform coefficients of a degree-(2t-1) polynomial and thresholding produce the specified mask. Field construction by testing irreducible binary polynomials of degree l costs poly(n), since 2^l=poly(n). Total mask seed O(log^2 n). The generator has no delta input.
2. There is an allowed j such that rho=Theta(n^(-1+delta0/3)). Pairwise independence yields Var(|J|)<=E|J|, so |J|=Theta(n^(delta0/3)) with probability 1-o(1) for that j.
3. For any given interaction graph with e<=n^(2-delta) edges, the event that its induced graph on J has a matching of size t is contained in the union over at most e^t possible t-edge matchings. Each such matching uses 2t distinct vertices, all selected with probability rho^(2t). Therefore

    Pr[matching number >=t] <= (e rho^2)^t
                              <= (O(n^(-delta0/3)))^t.

The union bound over S<=n^b graphs is o(1) for every fixed b. Thus some mask seed has both the large free set and, for EVERY graph separately, matching number <t. A maximal matching's endpoints form a vertex cover, hence each induced graph has a cover of size <2t. The covers may be different for every gate. We do not need their union to be small. This is why a union-of-edges approach would fail on examples with dense global union.
4. Fix one good mask in the existence proof. Average over all complement assignments b0: some restricted cube has density >=2/3, so is nonempty. Its bottom coefficient interaction graphs are subgraphs of the induced graphs. Apply Theorem C on its u=|J| free variables with c0<2t, S<=n^b, D=polylog(n), and fixed moduli. This gives a satisfying free assignment with weight polylog(n), eventually <=floor(sqrt(u)) for every fixed hidden exponent.
5. Actual sampler: sample the mask as in step 1; fill complement uniformly; on the free coordinates choose a length in 0,...,floor(sqrt(u)) using O(log(u+2)) bits and a default for invalid encodings. Draw floor(sqrt(u)) index slots of ceil(log_2(u+1)) bits, use the chosen number of slots, and set the valid indexed free positions to 1, all other free positions 0. Repetitions and invalid indices may be ignored; when u=0 output the complement. For every free assignment of weight <=floor(sqrt(u)), there is a seed producing it, with probability at least 2^-O(sqrt(u) log(u+2)). This is a fixed-length seed distribution and uses only polynomial time.

For the selected mask, complement and low-weight satisfying free assignment the full point mass is at least

    2^(-O(log^2 n)) * 2^(-(n-u)) * 2^(-O(sqrt(u) log(u+2)))
      = 2^(-n+Omega(n^(delta0/3))).

This proves the theorem. No verification of successful random branches is required, and no overall success-probability claim is made. QED.

Uniform consequence. For the polynomially simulatable ACC subclass satisfying these semantic promises, Theorem D is a sampler of the type in Santhanam Theorem 21: ignores the succinct descriptor, runtime independent of hidden size exponent, eventual amplification for every fixed k, no PH oracle. Thus NP is not contained in LOGTIME-uniform polynomial-size circuits of this subclass. We do not claim priority over existing nonuniform or uniform lower bounds for overlapping subclasses, or that this is a superset of R71–R75. It is a new application of a distinct sampling mechanism. The sampler itself is independent of the fixed moduli/field/degree/sparsity parameters, so these may vary between fixed circuit families as long as each family satisfies the stated fixed-exponent promises. Full ACC does not.

Example: bottom MOD_6 gates with coefficients q_i(x)=x_i sum_(j!=i) a_ij x_j + arbitrary affine background mod 6, one such star per i, with all a_ij nonzero. Each graph has n-1 edges but their union is complete. Each gate may have global support, arbitrary overlaps, and unknown coefficients; top MOD_2 (or MOD_4) is covered, with no rank or short-certificate requirement. The top prime dividing the bottom modulus is explicitly handled by CRT and binomial expansion. The example illustrates the promise, not a claimed hard function.

## 6. Sharp conceptual limitation and circularity screen

For a restriction-closed Boolean circuit class C, let L(t) denote the minimum size of an AND_t circuit in C, with infinity if absent. The minimum-weight argument proves: any nonzero n-input circuit of size S in C with minimum satisfying weight t has L(t)<=S (or <=S+O(n) if the representation needs fixed-constant bookkeeping; use size including input declarations). Conversely AND_t itself has minimum satisfying weight t.

Therefore:
- An exponential AND lower bound L(t)>=2^(Omega(t)) yields O(log S) low-weight witnesses, and such a uniform-in-S weight bound implies an exponential AND lower bound by applying it to AND_t.
- For polynomial-size families, a superpolynomial eventual AND lower bound suffices for min satisfying weight <=sqrt(n) eventually for every fixed size exponent b: if t>sqrt(n), choose a lower-bound exponent greater than 2b (with slack for restriction bookkeeping), contradiction. Conversely a universal eventual sqrt(n)-weight hitting set for every NONZERO polynomial-size family implies AND_t has no polynomial-size circuits even infinitely often, by the same example. The equivalence is with the eventual superpolynomial AND lower bound, not necessarily with an exponential lower bound.

The unrestricted constant-degree hypothesis (CDH) asks for exponential size lower bounds for AND in mixed-modulus depth-three circuits, including MOD_q composed with MOD_m composed with bounded-fanin AND. STACS 2025 Theorem 3 proves the symmetric case, not the unrestricted asymmetric one. Extending the present O(log S) low-weight lemma to arbitrary dense-interaction bottom polynomials in those classes would prove that case of CDH. Even the weaker universal nonzero sqrt(n) radius would require a superpolynomial AND lower bound. Do not call this a simplification that removes the original difficulty. The DENSE sampler target is weaker: AND has density 2^-n, so this equivalence does not apply to dense-only hitting. No assertion that dense sampling is equivalent to CDH. Full ACC even contains AND explicitly, so the universal nonzero low-weight approach cannot cover full ACC at all.

Easy negative controls: one bottom MOD_3 test on sum_(i<j)x_i x_j mod 3 has a complete interaction graph, and a complement implemented via a top MOD_2 gate. It is nonetheless readily computable from Hamming weight. The graph promise is not necessary for easy sampling; failure of the promise is not a circuit lower bound. An arbitrary low-degree top decoder in one field is a promise, not a consequence of arbitrary alternating modular layers. A general h on the coordinate vector can be AND_n, or an arbitrary truth table.

Locality check: in the top part, fixed-depth insertion of arbitrary polylog-fanin Boolean gates preserves polylog-degree if the remaining operations are fixed-prime-power modular gates or bounded-fanin Boolean gates, via ordinary multilinear representation and degree multiplication. In the bottom part, arbitrary polylog-fanin local gates feeding modular sums are allowed when the resulting per-gate interaction graphs still satisfy the sparsity promise. Without it, even width-two ANDs can create complete interaction graphs. No claim of unrestricted locality survival or a P/poly magnification theorem.

## 7. Actual exact finite tests

Python seed 7601:
- 100 random affine sums on five Boolean inputs, 20 for each (q,e)=(2,1),(2,2),(2,3),(3,1),(3,2). Exhaustively checked all Boolean inputs and all Q=q^e truncated generating-function coefficients against binom(L mod Q,j) modulo q. All 16,640 coefficient identities passed.
- For dimensions 1 through 6, 20 random rank-one factors per dimension with random exception sets and delta factors, exhaustively checked all 3^v choices of lambda over F_4^*. Compared the product of univariate functionals against direct sum over all Boolean inputs and verified annihilation whenever a regular root matches. All 21,840 identities passed.
These are finite algebra checks, not a test of asymptotic mask probabilities, the uniform lower bound, or an implementation of a complete modular circuit sampler.

## 8. Status and direction

| Claim | Status |
|---|---|
| R75 short-certificate sampler | retained, not needed here |
| Product-functional low-weight lemma | proved |
| Affine modular tests, including q-power factors | proved |
| Per-gate cover and polylog-degree top decoder | proved |
| Gatewise sparse nonlinear graph sampler, dense union allowed | proved |
| Uniform lower bound for stated subclass | follows from Santhanam Theorem 21 |
| Universal nonzero low-weight route beyond graph promise | requires AND lower bounds; do not pursue as a shortcut |
| Arbitrary dense bottom nonlinear interactions | OPEN |
| Arbitrary alternating global MOD layers | OPEN |
| Full SYM+ sampling | OPEN |
| NP not subset LOGTIME-uniform ACC | OPEN |
| P vs NP | OPEN |

A target check: new global nonliteral MOD coverage, no full separation. B easy controls above. C locality precise. D explicit nonzero vs dense distinction, no circular shortcut. E recent literature and source theorem as above; no exhaustive priority certification. F counterexamples above. G new tensor-functional/matching mechanism rather than numerical optimization. H remain on owner-selected mainline.

Next suggestion only: because demanding universal low-weight witnesses for all nonzero mixed-modulus circuits is tied to CDH, do not attempt that as a shortcut. Investigate genuinely density-sensitive hitting for dense-interaction bottom polynomials, starting with MOD_2 composed with MOD_3 of dense quadratic polynomials. Look for a signed approximation or distribution comparison that only needs to retain one accepting point, with a P-function counterexample test before further generalization. No frozen branch reopened, no changes to any other file or automation, no implication to P!=NP.

## Auditor revision (2026-12-15, second AI audit, run 259)

Scope: whole file read line by line; Sections 2 to 5 audited step by step and rederived by hand, Section 6 by reasoning; Lemma A, Lemma B, Theorem C, Theorem D step 3 with tests (audits/scripts/audit_uniform_acc_gatewise_sparse_low_weight_pass1.py). NOT audited: Santhanam Theorem 21 (not opened in this run), the literature statements of Sections 1 and 6, the author's tests of Section 7 (program not in the repository). Verdict: second AI audit: no gap found; Lemmas A, B and Theorems C, D are self-contained, the uniform consequence is conditional on the cited theorem. No statement was changed; remarks only. Details: audits/AUDIT_UNIFORM_ACC_GATEWISE_SPARSE_MOD_LOW_WEIGHT_SAMPLING_CHATGPT.md.

1. Lemma A is attained for M = 2: AND_t is a combination of the 2^t sign characters over F_3.
2. Section 4: the count gives R <= sum_j C(S, j) B^j <= (1 + S B)^D; the stated exponent D + 1 is valid and slightly loose.
3. Theorem D: the density hypothesis is used only to obtain a nonempty restricted cube; the same proof gives a satisfying output of the stated point mass for every nonzero member of the class (consistent with Section 6: by Theorem C the class has no polynomial-size AND_t for t above a polylogarithm).
4. Theorem D is asymptotic only: with all constants 1 the two conditions of steps 3 and 4 first hold at n = 2^100 (delta = 1, b = 2, D = log_2 n) and n = 2^345 (delta = 1/2, b = 3, D = (log_2 n)^2).
5. Section 8, row 'Uniform lower bound for stated subclass': conditional on Santhanam Theorem 21 in this audit.
