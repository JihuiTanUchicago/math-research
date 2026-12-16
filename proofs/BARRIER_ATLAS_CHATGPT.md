# Barrier Atlas: locality audit and frozen research routes

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: owner-directed consolidation and Williams-method audit only. No new exterior research, magnification conjecture, or claimed P vs NP separation. The exterior-border branch is frozen in EXTERIOR_BORDER_STRENGTH_SUMMARY_CHATGPT.md. All prior proofs retain their existing audit status.

## 1. Exact locality model and decision

Write n for the number of Boolean input bits of the circuit under discussion. Fix c>0. Let Loc_c(ACC) denote polynomial-size constant-depth circuits using AND, OR, NOT, MOD_m for a fixed m, and arbitrary Boolean gates of fan-in at most ceil((log_2(n+2))^c). The arbitrary gates can each compute a different, nonuniform function; a single arbitrary oracle restricted to these query lengths is a special case. All oracle gates count toward depth. The size exponent, depth and modulus may depend on the language, but c is fixed for the entire containment claim. This model does not require a uniform algorithm for the functions of the arbitrary gates.

**Verdict: localizable in this model.** The already known Williams lower bounds survive adding these gates. This is not a proof that every conceivable algorithms-to-lower-bounds argument is local, nor a claim about arbitrary oracle access by the underlying Turing machines. Nor does it establish the locality of an arbitrary magnification reduction when the input lengths or allowed oracle budgets differ.

The compilation is elementary. Each w-bit oracle gate has a DNF with at most 2^w terms and O(w 2^w) wires. Simulate the entire circuit using these DNFs and ordinary ACC gates, increasing constant depth by at most a fixed factor. Thus, for S skeleton size,

    size_expanded <= S * 2^{O((log n)^c + log log n)} * poly(S,n).

For S=poly(n), for each fixed c choose K>max(c,1); each language's expanded family has size at most 2^{(log n)^K} eventually. Constants can be absorbed by increasing K once, and finite exceptions can be addressed by finite hardwiring (or formulate bounds asymptotically). The common exponent is what matters, not a common polynomial-size exponent of the original families.

For clarity, the following distinct assertions must NOT be identified:
- fixed c, arbitrary per-gate truth tables, constant depth;
- c allowed to depend on the language without a common upper bound, i.e. union_c Loc_c(ACC);
- unrestricted depth or gates on polynomially many input bits;
- oracle gates local relative to an exponentially longer truth-table input N=2^n rather than to the SAT circuit's own n variables;
- relativization of every language and every algorithm to arbitrary external oracle machines.

Our result is for the first. The fixed-c conclusion does not imply a single hard NQP language for the union over every c. When locality is measured on the truth-table length N, polylog(N) may be n^c, and the substitution may destroy the necessary SAT saving. CHOPRS locality parameters must be evaluated at the actual input length of the particular lower-bound theorem before applying this audit.

Primary locality reference: Carmosino, Hirahara, Oliveira, Pich, Rajgopal and Santhanam, *Beyond Natural Proofs: Hardness Magnification and Locality*, ITCS 2020, https://www.dcs.warwick.ac.uk/~igorcarb/documents/papers/CHOPRS20.pdf , locality definitions and Appendix A.2. Compare gate number, query fan-in and oracle nesting separately; our bound allows every skeleton gate to be local, but fixes the fan-in exponent and depth. No claim that all magnification locality barriers are resolved.

## 2. Williams proof chain: link-by-link audit

Primary references:
- Ryan Williams, *Non-uniform ACC Circuit Lower Bounds*, CCC 2011 / JACM 2014, https://people.csail.mit.edu/rrw/acc-lbs-ccc.pdf , Sections 3–4, especially Lemma 3.1, Theorems 3.2 and 4.1.
- Cody Murray and Ryan Williams, *Circuit Lower Bounds for Nondeterministic Quasi-Polytime: An Easy Witness Lemma for NP and NQP*, STOC 2018 / SICOMP 2020, https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf , easy-witness lemmas, Theorems 1.2, 1.3 and Section 5.
- Lijie Chen, *New Lower Bounds and Derandomization for ACC, and a Derandomization-Centric View on the Algorithmic Method*, ITCS 2023, https://doi.org/10.4230/LIPIcs.ITCS.2023.34 , alternative perspective, not necessary for the present proof.

The main source PDF theorem pages were checked visually as well as textually. The following is a reconstruction of their argument with the explicit local-gate compilation; not a claim of a new ACC lower bound.

### 2.1 Link A: nontrivial ACC-SAT

For each fixed depth d and modulus m, the Williams SAT theorem provides positive constants epsilon, delta (with the input-size cutoff chosen sufficiently small) so that a deterministic algorithm decides satisfiability on n-input ACC[d,m] circuits of size <=2^{n^epsilon}, in time 2^{n-Omega(n^delta)}. In particular, by reducing the positive constant exponent if necessary, it has the same-exponent form O(2^{n-n^eta}) on size <=2^{n^eta}. This form is sufficient for Murray–Williams Theorem 1.2. Their Theorem 5.1 also records the stronger ACC composed with bottom threshold gates result.

The key original algorithmic steps are to use the Yao–Beigel–Tarui conversion to a symmetric function of ANDs of quasipolynomial size in the circuit size, branch over a carefully chosen number of variables and batch the evaluations. It saves more than every polynomial factor over 2^n. Simply finding a satisfying assignment to a dense instance is not this algorithm.

Locality check. Apply the SAT theorem at the compiled constant depth d'. A skeleton of size <=2^{n^a}, for any sufficiently small fixed a>0, expands to size <=2^{O(n^a+(log n)^c)}, which lies below the theorem's cutoff for large n. Reading the gate truth tables and doing the compilation also takes at most that much time. Reduce a and the saving exponent if necessary: this yields an exact SAT algorithm on the expanded class, with time O(2^{n-n^a}) for a fixed a=a(d,m,c)>0. No exponential-in-n new work has been hidden in the local gates.

For a nonuniform circuit lower bound, the arbitrary gates are just Boolean functions and the explicit DNF exists. For an actual algorithm on succinct gate descriptions, access to their truth tables must be specified: either the tables are explicitly present or the algorithm can query all 2^w entries. An entirely inaccessible black-box symbol with no evaluation access cannot in general be simulated (even its constant value is unknown). A relative computation with long external oracle queries is a different problem. The local gate truth table itself is never a free NP or counting oracle.

**Link A survives** with the stated model and slack.

### 2.2 Link B: easy witnesses

The IKW easy-witness theorem used by Williams turns an assumed small-circuit containment of nondeterministic exponential-time languages into small ordinary circuits for accepting witness strings (addressed bit-by-bit). It is not a claim that every accepting witness is small or that a small witness can be found deterministically.

The Murray–Williams NQP version is quantitative: a common bound NQP subset SIZE[2^{(log n)^K}] implies witness circuits of size 2^{O((log n)^{K^3})}, for the relevant time verifiers. These are ordinary general circuits, not local-oracle circuits. The fixed K is essential for this application. The general easy-witness machinery has precise time-constructibility and size hypotheses; for sufficiently large time exponents in the hierarchy construction they are satisfied (see their Lemma 4.1 and Section 5).

Under the contradiction assumption NQP subset Loc_c(ACC), DNF expansion gives exactly the common quasi-polynomial bound required. Thus the usual easy-witness lemma applies unchanged. Under an analogous NEXP containment the original IKW version accommodates the quasi-polynomial overhead; alternatively the stronger NQP contradiction already rules out the NEXP containment.

**Link B survives.** In particular it is unnecessary and unjustified to posit a new easy-witness lemma for arbitrary uncomputable oracles. The compilation reduces to ordinary circuits first.

### 2.3 Link C: the verification circuit and soundness

This is the often omitted bridge between easy witnesses and fast SAT. The guessed witness circuit need not be in ACC! Williams handles this by using the containment assumption for the ordinary polynomial-time EVAL-GATE language. Given a general circuit, an assignment and a gate index, EVAL-GATE returns that gate's value. Guess a small circuit E computing the evaluations needed on the relevant length; hardwire the guessed witness description and the succinct verifier description. Verify E simultaneously for every assignment to the verifier's address/randomness inputs, using one circuit D that ORs the local gate-consistency violations (including input gates). On ordinary acyclic fan-in-two gate descriptions, consistency determines the true evaluation by induction. Check that D is unsatisfiable, and then check that the resulting verifier rejection circuit is unsatisfiable, or use the corresponding gap verification in the original PCP proof. Completeness uses the hypothesized correct evaluator and an accepting easy witness. Soundness does not assume the guessed E is correct: it has to pass the consistency checks. This avoids accepting an invalid witness merely because a guessed nonuniform evaluator lies.

In the local model E is a guessed explicit ACC circuit after DNF expansion. The hypothesis applies to EVAL-GATE since it is in P subset NQP. That SINGLE language has some fixed depth and modulus, even if they vary among all languages. The consistency circuits formed from copies of E and AND/OR/NOT add only constant depth. Sizes are quasipolynomial in original instance length n. No test of all oracle functions or all truth tables of the long witness is needed.

**Link C survives.** This argument also handles arbitrary fixed depth/modulus of the hypothesized language family, without erroneously treating the whole union over all depths/moduli as a single fixed-depth class.

### 2.4 Link D: nondeterministic time hierarchy

For NEXP the original proof uses succinct verification with essentially log T address variables and a lower-order additive term, with T exponential in the hierarchy input length. The exponential saving from ACC-SAT absorbs witness and evaluator sizes, compilation, and the succinct verifier overhead. It contradicts the ordinary nondeterministic time hierarchy by providing a faster nondeterministic algorithm for a chosen hierarchy language.

For NQP the crucial improvement is that one can choose a quasi-polynomial hierarchy time T(n)=2^{(log n)^p}. The Ben-Sasson–Viola PCP construction in the Murray–Williams proof gives a verifier with address/randomness length

    ell = log T(n) + O(log log n),

so the verifier's full exhaustive search scale is T(n)*polylog(n). Under the common fixed K containment assumption the witness size and the EVAL-GATE consistency circuit size are 2^{O((log n)^B)} for a fixed B (the published proof has the K^3 and K^4 powers). Choose p large enough that p*a > B, where a is the positive SAT exponent for the compiled verifier depth and modulus. Then those explicit circuits fit under size 2^{ell^a}; their generation time is also negligible compared with the saved time. The exact SAT algorithm is more than sufficient for the gap version required by the original proof. The PCP has perfect completeness and a constant gap in rejection probability on NO instances, so using an exact unsatisfiability check for the guessed proof is sound. This gives time at most

    T(n) * polylog(n) / 2^{Omega((log T(n))^a)},

even after polynomial/quasipolynomial setup costs. The time-hierarchy separation used in Section 5, with a tally language not in NTIME[T(n)/2^{(log T(n))^{a/2}}], is violated. No external oracle is used by the simulation. This uses the existing PCP/easy-witness proof, not a claim that arbitrary Cook–Levin reductions have this tight input-length overhead.

**Link D survives.** An ordinary hierarchy argument alone does not give a lower bound for NP versus P. It separates prescribed time bounds; both the lower-bound class and the size quantifiers must be tracked.

### 2.5 Quantifiers and final verdict

For each fixed c>0,

    NQP not subset Loc_c(ACC),
    NEXP not subset Loc_c(ACC).

Proof for the union over fixed depths/moduli at fixed c: suppose NQP contained. After compilation obtain one common K as above. Easy witnesses and the single EVAL-GATE language fix the exponent B and the verifier depth/modulus, then choose p large enough for the SAT algorithm at those parameters. All simulations in the published proof follow, giving the hierarchy contradiction. NQP subset NEXP then gives the second statement. For fixed d,m one can alternatively apply Murray–Williams Theorem 1.3 directly to the compiled circuits; their fixed-quasipolynomial-exponent theorem by itself does not justify a single NQP language hard for every quasipolynomial exponent. Do not exchange these quantifiers.

| Link | Added arbitrary polylog-fanin gates | Explanation |
|---|---|---|
| Exact SAT | Survives | Expand the small truth tables; choose exponent slack |
| Easy witness | Survives | Common fixed quasi-polynomial size after expansion |
| EVAL-GATE / consistency / PCP | Survives | Guess explicit ordinary circuits and verify them |
| Time hierarchy | Survives | Ordinary faster simulation, no external oracle |
| Lower bound for NQP and NEXP | Survives at fixed locality exponent | Same contradiction as ordinary ACC |
| Upgrade to NP not subset P/poly | Not established | No such transfer from these restricted-model/time-class lower bounds |

This positive locality audit does not assert a universal metatheorem blocking Williams's method. The large gap is to remove the fixed-size/fixed-depth and weak-input-class restrictions, or find a new transfer. A full general circuit SAT algorithm with sufficient savings is itself an open route to circuit lower bounds. The requested nonlocal branch is not activated: we do not propose a new MCSP variant or presume that a local-model lower bound satisfies a magnification theorem for unrestricted circuits.

## 3. Barrier atlas of the investigated routes

This table groups the ChatGPT rounds by mathematical mechanism, rather than reprinting hundreds of permanent registry entries. Round numbers are session rounds, not the Rxxx identifiers in the older theorem ledger. Earlier round identification uses the preserved source notes, prior session summaries and main-branch commit records (R10–29, R32–44, R59 retrieved this session). Later rounds are consolidated from the named proof files and prior checkpoints. README, MASTER and FAILED_APPROACHES.md were consulted for the shared archive. This is a route-level atlas, not a new independent proof audit of every historical theorem, every Claude subcase or all individual SAT instances. Where early details were recovered only at commit-summary level, the conclusion is deliberately limited to the documented route and model, not an asserted exhaustive negative theorem.

Legend: REFUTED means a specific conjecture has a counterexample; CIRCULAR means an equivalence or conditional simulation removes the proposed leverage; MODEL means a valid restricted-model result without a general transfer; OPEN means the key bridge is still missing. All results that remain pending audit stay pending.

| Route / rounds | Core target or achieved result | Screen / barrier | Disposition |
|---|---|---|---|
| Baseline exterior strength, registry R001–R008, R019 and related | NP-completeness, FPT, high-rank uniqueness and recovery; improve parameter dependence | Decision NP-hardness not algorithm lower bound; FPT can coexist with P!=NP or P=NP. R007/R008 remain pending audit in MASTER. A genuinely polynomial unrestricted decision algorithm would imply P=NP if NP-hardness holds. | MODEL; preserve |
| Explicit exterior/code quartic bounds, AP/invariant/paired families; shared archive F001–F011 and later searches | Lower-bound values of sigma, additivity, eliminate decomposition ansatz | Rank methods and structured ansatz lower bounds not arbitrary Boolean decision lower bounds. Counterexamples to some bounded-support and quotient-detection assumptions; UNKNOWN SAT timeouts are not lower bounds. | MODEL/REFUTED where documented; separate research not modified |
| R1–14 monotone CLIQUE, bounded NOT and fractional critical-edge covers | Size-negation tradeoffs; multipartite/color-coding/sparse and affine hosts; fractional LP and signed overlapping supports | Monotone lower bounds are model-specific; critical-edge cover alone need not capture full fractional LP, and host/projection structure may erase hardness. No way to charge arbitrary NOT gates or convert to general circuits. | MODEL |
| R15–16 sparse Hamming-ball/strip adaptive simulation | Transfer monotone complexity through small negative corrections | Simulation under small general circuits and adaptive-growth constraints; cannot equate a small local description to general hard behavior. | CIRCULAR/MODEL |
| R17–23 binary matroid, large contractions, hyperplane and critical-edge witnesses | Produce robust hard witnesses and control rank/nullity, minor-preserving probes | Explicit P/NC1 matroid negative controls; local slice probe refutes the sublinear-rank hyperplane conjecture (R22); fixed-probe robustness is not general circuit hardness. | REFUTED/MODEL |
| R24–30 multiprobe sprinkling, signed gate accounting, separators, CMI/KL, certified pivots, adaptive replacements | Approximate monotone simulation with bounded gate replacement cost | Certificate, VC and information estimates are local; pointwise dense-certificate and threshold counterexamples obstruct global repair. Do not infer impossibility of every approximation. | MODEL/OPEN |
| R31 near-logarithmic NOT budget | For monotone f and fixed c, absence of poly circuits with at most ceil(log n)-c NOT gates | B-prime simulation establishes equivalence to f notin P/poly in the stated regime. Thus desired general-strength lower bound has not become easier by this reformulation. | CIRCULAR |
| R32–34 projection locality and anti-checker samples | Sparse fixed projection obstruction, batched local selection, subcube tradeoffs and communication separations | Few local probes, fixed affine covers or a particular projection do not control arbitrary global computations. Stronger randomized and communication models differ. | MODEL |
| R35–37 MCSP exact streaming, synopsis and recurrence fingerprints | Near-optimal state count, gap-two transition, terminal parity fingerprint, tight recurrence/seed tradeoffs | Information-only lower bound doesn't control computation on states; allowing terminal oracle can make hard decoding free; periodic witness control. | MODEL/CIRCULAR |
| R38–44 sparse magnification, interval folding, graph coloring, syndrome and CLY-style hashing | Compress sparse positive sets; exploit local projection/near-2N circuit bounds, reduce seeds | Folding/global encoding/randomized matching defeat naive sparsity targets; R44 deterministic obstruction to near-linear circuits in the specified regime equivalent to exponential E-hardness. Sparse support lower bounds alone do not furnish the required unrestricted explicit obstruction. | MODEL/CIRCULAR |
| R45–46 full-domain MCSP merge and canonical lift | Small state merge/feasibility across all summaries | Full canonical merge oracle or short lifting of succinct descriptions equivalent to NP subset P/poly in stated versions; paying for that oracle is the original difficulty. Black-box lift lower bounds and AC0 synopsis lower bounds do not eliminate general decoders. | CIRCULAR/MODEL |
| R47 affine queries and oracle locality | Remove oracle in restricted all-YES reductions; produce hard instances by oracle diagonalization | Tagged transcripts handle restricted all-YES case; affine projection fails even on easy twisted-IP control. No general locality-breaking reduction. | MODEL |
| R48 partial MCSP / secret-sharing mask | Preserve soundness while supplying local masked bits | Secret-dependent mask complexity and incompressibility of randomness; free mask oracle can destroy soundness; no short sound mask encoding shown. | OPEN/negative controls |
| R49–50 MKTP / local nondeterministic KT descriptions | Use hard global compression and small generators to magnify | Extraction at stretched-exponential hardness scale compatible with P=NP; global deterministic generator is not per-address nondeterministic KT; random suffix can destroy local bound. | MODEL/REFUTED transfer assumption |
| R51–53, R62 succinct DISJ/OBDD streaming | Obtain generic separation from small states/decoders on two succinct truth tables | Injective trie/sketch exists on promise, so information collisions insufficient. Width-3 unknown-order OBDD intersection hard on description scale, but fixed-width truth-table stream exact reconstruction is unconditional with near-linear table time and polylog space. Short decoder/fast-forward and total-time models differ. | MODEL; fixed-width streaming route closed |
| R54 finite student–teacher and circuit Shannon games | Amplify query lower bounds into NP not subset P/poly | For every k an NP language requiring n^k is not one NP language requiring all polynomials. Bounded rounds with short PH computation simulatable under NP subset P/poly; free oracle issue. | CIRCULAR/MODEL |
| R54–56 hidden succinct Promise-Majority | Query lower bound with gap and efficient decoder | Nonlinear decoder beats threshold-specific bound; small separating samples exist, PH decoder under collapse. Robust transcript certification lies in AM intersect coAM; sampled hardness iff OWFs in specified model, not general worst-case separation. | MODEL/CIRCULAR |
| R57 weak pigeon hidden maps | Collision hardness for two-batch polynomial-query search | Nonadaptive exponential query bound survives simple sparse perturbations but two-batch free-computation algorithm has polynomial queries; short PH search under P=NP, and efficient hard sampler characterized by OWFs. | MODEL/CIRCULAR |
| R58 hidden total search | Use totality and limited rounds for a general refuter | Version-space halving gives O(r log |H|) queries with PH computation for genuinely total relations; pointer-chain batch barrier does not imply time lower bound; partial singleton promise not covered. | MODEL |
| R59 proof search/automatability | Resolution short-proof search lower bound, witnessed samplers, weak automation | Strong Resolution automatability iff P=NP (known theorem). Witnessed average-case hardness iff OWFs; always-UNSAT certified gap does not defeat weak separators. Universal short dead-prefix property equivalent to polynomial boundedness. Homer–Selman oracle separates P from NP while every disjoint NP pair is separable. | CIRCULAR/OPEN for weak automatability |
| R60–61 exterior-to-Boolean AND synthesis | Transfer sigma to general Boolean lower bound | Top symbol cost and exact ANF cost differ; exact depth-two quotient formula still restricted to multiplicative complexity. Explicit determinant family in P gives homogeneous-extraction gap. | MODEL/REFUTED generic transfer |
| R63–64 formal multilinear extension, finite-field evaluation, unique lift | Use VP!=VNP or parity hardness to obtain Boolean separation | Easy perfect-matching recognition in P with VNP-hard multilinearization; F4 evaluation parity-hard; raw witness parity can vanish. Functional arithmetic is not formal arithmetic; unique generic lift need not have polynomial inverse. | CIRCULAR/MODEL |
| R65–66 generic symbolic lift | Turn hard divided-power coefficients into lower bound for inversion | Explicit polynomial-size rational inverse bypasses the hard intermediate for n=Omega(t^2); pivot chart decision in P; cannot transfer coefficient hardness to arbitrary inverse. | MODEL; generic algorithm achieved |
| R67–69 anchors and border strength | Reduce arbitrary input to generic chart; recover finite limits | Compatible linear embeddings preserve multiple lifts; rank-two directions persist. Explicit sigma=3t, border=t, poles escape; exact image not closed. Dimension-free polynomial debordering and small-space localization existential, not worst-case algorithm. | REFUTED natural anchors; frozen |
| Williams algorithmic method, current audit | NEXP/NQP circuit lower bounds via nontrivial ACC-SAT, easy witnesses, hierarchy | All links survive fixed polylog-fanin arbitrary gates. This known method does not itself escape the specified locality regime or give NP general circuit lower bounds. | LOCAL; not a universal impossibility theorem |

Selected source anchors (commit links relative to https://github.com/JihuiTanUchicago/math-research/commit/):
- R10–13: 9aa636750b543fff3db83cb97c7323f2fef4db4f, c05f6b2e37b6f85e054b11d63172b12722838ee0, fbd7f4ee86342d0f5dd17083957aece80209132f, a6c5225ecb7c675d0a961ee4f3e26ed09286e926.
- R15–17: 779cc03cf4b2625a6ed7d7cbd571f00a2da8b21f, 6e2b7db8974a0b0f407aa50003f8ae2c2cfb0c66, e5a6280d0b6e97779d21c93a2ec1ec08cbad6394.
- R18–24: 606117ab78c5611a6400f5ce0ce33d0acc355c3d, aa04a05b84a6f8b421d3623d04a90fb9048d2abb, ed76fb9b3de8ee1196e0da4c96e67a1a57cf5bb5, 05ce34d941660b5b439e065972caf9692e878d08, cf6e583810419ba62d80e39fe91f961782b1acd3, a55a88efff8bffdcc5b6282e811a0de1fcbb45ab, 4c7f05e60d7351e51345969b2886cd6dca0a2c38.
- R25–29: fc7d99822218891c5334f02a0fb6a0b6b2c9b677, eb57184641ee2d7eabe80fa00994ce9f4835e16f, 977fcf139d66e4d58f983fd4017c63389b0dd1ca, 25788f0a2c98c565ae17e16864772ecbd32cb063, 486989baa2e1ae31a26d1b79b096bd8adf446578.
- R32–37: a6bd8abddc540cd226b710096085707930d1700f, 8e969e0af6e7961a282bb45cddce3b2ade7a311a, e9b8b55c499351ac329ef50bf6e06a7d824db05a, 0380cd9d26b807d1e06b70629665520a68b52b9b, 3652ace3044ec6a4c1f0bc7783d63be3bd1f4e51, 14e48c9a2b0d8cbb450def71bca7abc6e01a9567.
- R38–44: 97bdc742d34bf12c36aa8a99cd5b6e445f7dd8d3, af4bc687afecee3083afc25e9975ad8afbd44779, 14d8db0b64064a95a1548e826e9ad88ba8b2264f, bab321eb6b56180c6acb90c9568393ee93930758, e999a44d93d74cd3d5ebb9846beae154868e37c5, 34b14dabfde8ae32833493add0ced1073eebea35, dd6e9e2bd6fc8648a6b605b4fbe3fa25fe41c846.
- [R59 certified proof-search gap and OWF](HARDNESS_MAGNIFICATION_PROOF_SEARCH_CERTIFIED_GAP_AND_OWF_CHATGPT.md), commit 8725b0c68d56b2cd60010b979866ad00eed4354a.
- [R62–69 full theorem and dependency inventory](EXTERIOR_BORDER_STRENGTH_SUMMARY_CHATGPT.md).
- Older shared archive: ../MASTER.md, ../README.md, ../FAILED_APPROACHES.md. These have their own permanent identifiers; no claim of independent re-audit of all entries.

Cross-cutting conclusion. The repeated failures are not one universal impossibility theorem. They fall into five concrete categories: (i) local or restricted model fails to transfer; (ii) nonuniform/uniform or fixed-degree/all-degree quantifiers are changed; (iii) the oracle/decoder hides precisely the sought computational work; (iv) strengthening the sampler yields a known cryptographic or class-separation question; (v) algebraic formal complexity does not control Boolean decision complexity. The standard relativization, natural-proofs and algebrization barriers are relevant background but should not be invoked as proofs of impossibility for a new approach without checking their hypotheses.

## 4. Three weaker, concrete candidate goals

We interpret "strictly weaker than P!=NP" as weaker in the required computational resource and implication direction: P!=NP implies each proposed uniform noncontainment because each of the three uniform circuit classes is contained in P. No converse is known. It would be unjustified to assert a theorem of strict logical nonimplication between unresolved unrelativized complexity statements. In particular, do NOT replace these by nonuniform NP circuit lower bounds and assert that P!=NP implies them.

Use a published uniform algorithmic transfer rather than inventing a new hardness-magnification premise. Primary reference: Rahul Santhanam, *An Algorithmic Approach to Uniform Lower Bounds*, CCC 2023, https://doi.org/10.4230/LIPIcs.CCC.2023.35 , https://eccc.weizmann.ac.il/report/2023/028/ . Definition 18, Theorem 21 and Corollaries 22–25 checked in the PDF (pp. 35:15–16). The following is the same quantitative task with explicit resource interpretation.

For a fixed circuit class C, define succinct Dense-C-SAT sampling: input 1^n and a C-circuit D of size at most n computing the direct connection language of an n-input C-circuit F of size at most n^b. Promise Pr_uniform[F(x)=1]>=2/3. For every fixed k>0 require a randomized algorithm A_k, allowed a fixed PH oracle, and an exponent d=d(k,C) independent of b, such that for each fixed b>0 and all sufficiently large n with the promise,

    time(A_k) <= n^d,
    exists y=y(D) with F(y)=1 and Pr[A_k(1^n,D)=y] >= n^k / 2^n.

The algorithms and d cannot be chosen separately to absorb b. The probability is point mass on a single fixed satisfying assignment for that input, NOT total success probability. Uniform sampling already succeeds overall with probability >=2/3 but has point mass 2^-n, so is not a solution. The allowed PH oracle is on explicitly constructed ordinary polynomial-length inputs at a fixed level; it is not a free exponential description expander. Time includes writing queries. This is a sufficient algorithmic target under the paper's model and its polynomial simulability assumption.

The paper's lower bound transfer has a win-win: under the contrary uniform C containment of NP, P=NP follows because uniform C is in P; the fixed PH oracle can then be simulated in polynomial time, and the probabilistic time-bounded Kolmogorov complexity argument gives a contradiction to the specified sampling property and uniform circuit assumption. The exact reduction is Theorem 21, not a new proof claimed in this atlas. The unrestricted C=Circuit version of the sufficient condition implies P!=NP (Corollary 25), so we do not select that version as a weaker task.

### Goal 1 (recommended): NP not subset LOGTIME-uniform ACC^0

**Precise milestone:** achieve the sampler above for each fixed ACC depth d0, using the class and modular-gate convention of Corollary 22. If treating fixed moduli separately, preserve the quantifiers and obtain the full class only as warranted by the theorem; a fixed depth/modulus result is a smaller milestone. The time exponent may depend on the fixed class parameters and k, but not on b.

Existing foothold: the paper establishes uniform lower bounds for AC0 with a bottom MOD layer. ACC already has strong nontrivial explicit SAT algorithms and algebraic decompositions; these provide tools unavailable for general circuits. Reproduce the known bottom-layer sampling result as a control before extending the sampler to multiple modular layers. The next real difficulty is converting the structure of a succinctly described circuit into a biased point-mass sampler within n^d without expanding n^b gates. Neither Williams's explicit SAT algorithm nor trivial random satisfaction solves that task. Stop if a proposed sampler merely reads the entire expanded circuit or assumes general efficient counting.

What remains to P vs NP: uniform ACC is a proper-resource candidate subclass of P, not all deterministic polytime; even proving this noncontainment leaves arbitrary uniform polynomial-size circuits untouched. Do not claim an implication to NP not subset P/poly.

### Goal 2: NP not subset LOGTIME-uniform polynomial-size depth-two threshold circuits

**Precise milestone:** the same sampler for the depth-two TC0 class of Corollary 23, with both the compact description and expanded circuit satisfying the relevant class convention. In particular do not silently substitute the already-treated AC0-on-bottom-threshold model. If weighted THR gates are used in a separate extension, specify weight encoding and polynomial simulability and do not conflate it with the stated TC0 theorem.

Existing foothold: the known AC0-with-bottom-threshold uniform lower bound gives a positive control, and depth two restricts how threshold scores interact. A possible first milestone is an exact analysis of conditional sampling with restricted top-gate weights or sparse bottom incidence, but no such extension is proved here. It must increase the point mass on one valid solution for arbitrary b. Concentration alone gives only global acceptance probability, not that amplification. Full weighted score counting must be charged; it may be a counting-hard oracle.

What remains to P vs NP: two threshold layers are a highly restricted circuit model. The theorem is uniform; no lower bound against arbitrary-depth threshold or general polynomial circuits follows.

### Goal 3: NP not subset uniform NC^1 (equivalently NP != NC^1 in the uniform convention)

**Precise milestone:** the sampler above for polynomial-size Boolean formulas (Corollary 24), with a formula of size <=n as succinct direct-connection description and an n^b-size formula as the expanded object. Obtain it with a uniform time exponent independent of b. Use the paper's uniform NC1 convention, not nonuniform formula lower bounds.

Existing foothold: tree structure, formula balancing and small-width branching-program descriptions suggest useful restrictions; R62 gives an unconditional near-linear-in-truth-table algorithm for unknown-order constant-width read-once programs. This is a useful negative/positive control only: Barrington programs can read variables many times and R62 does NOT handle general formulas or succinct Dense-Formula-SAT. First identify a sampler for a growing but genuinely nontrivial restricted formula family that avoids expanding the tree and has the required point mass; a successful restricted sampler is only a milestone, not Corollary 24. The gap is repeated-variable correlations and succinct evaluation/sampling across all polynomial exponents.

What remains to P vs NP: separating NP from uniform NC1 still allows NP=P with P larger than NC1. It neither supplies general circuits' sampler nor proves a nonuniform formula lower bound.

### Priority and stopping rule

Goal 1 first: it reuses the most mature explicit algorithmic machinery and published uniform sampling controls, without claiming that its locality is a route to the full problem. Goal 2 second, Goal 3 third. This is a proposal list only; the owner requested no additional research in this round. No proof of any new sampler is asserted. No equivalence of these restricted sampling tasks to P!=NP is claimed; their full general-circuit analogue has the much stronger published consequence. A bounded review of recent literature located the CCC 2023 results and later threshold lower bounds for larger complexity classes, but is not an exhaustive priority/current-status certification. Before starting any of the three, verify the precise uniformity model, check subsequent literature, and keep the ordinary P control. 

## 5. Closure

The exterior-border summary and the two R69 clarifications were committed separately. The Williams locality decision activates the atlas branch, not the alternative request for a novel MCSP magnification target. The user-authorized VP_F2 != VNP_F2 assumption remains available as a conditional premise in the preserved algebra work but is not needed for the locality argument or uniform sampler targets. There is no new P vs NP result, no universal impossibility theorem for the algorithms-to-lower-bounds program, and no change to MASTER, the separate R034 automation or other researchers' files.

## Auditor revision (2026-12-16, second AI audit, run 261)

Scope: whole file read; Sections 1 and 2.5 rederived, Links A to D checked by reasoning only (the cited papers of Williams, Murray and Williams, Carmosino et al., Santhanam were not opened, so quoted theorem numbers and exponents are unverified); the 33 commit anchors of Section 3 resolved through the GitHub API (all exist, titles match the round groups); the Section 3 table only spot-checked (R22, R31, R44, R58, R59). Verdict: second AI audit: no gap found. No statement was changed; remarks (details in audits/AUDIT_BARRIER_ATLAS_CHATGPT.md):

1. Section 1: the expanded size is at most S (w + 2) 2^w with w the fan-in (the factor poly(S, n) in the display is not needed) and the depth at most triples; K > 1 is needed because of the polynomial factor, K > c because of the gates.
2. Link A: its locality check is at the wrong scale for the chain (in Link D the gates have fan-in (log n)^c, about ell^(c/p) in terms of the ell SAT variables, not polylog(ell)); harmless, since Links B and C compile before any SAT call and the SAT instances are ordinary ACC circuits.
3. Link B: the IKW statement with quasi-polynomial overhead is asserted, not derived (for c > 1 the class is not inside polynomial-size general circuits); the alternative through NQP inside NEXP is complete.
4. Section 2.5 follows from the cited fixed (k, d, m) lower bound used as a black box: circuit evaluation is in P, so it has compiled circuits of one depth 3 d0 and modulus m0 and size 2^((log N)^K); hardwiring the compiled general circuit (size 2^((log n)^K)) of any NQP language gives depth 3 d0, modulus m0, size 2^((log n)^(K^2 + 1)), contradicting the black box with k = K^2 + 1. This removes the dependence on the link-by-link reconstruction.
5. Section 3, last row: "LOCAL" means fan-in (log n)^c with c fixed only; the compilation gives nothing for fan-in n^eps (see the warning in Section 1).
