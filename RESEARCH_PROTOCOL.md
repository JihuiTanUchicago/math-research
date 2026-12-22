# Research protocol (adopted 2026-12-03 at the owner's request, from round 812)

Goal: results an expert would care about, not a steady stream of small entries. Rounds start 5 minutes after the previous one ends (owner's
request 2026-12-03, 20:52 PST; earlier 3 to 4 hours, then hourly) and may work longer inside a round.

## 1. Topic check (start of every round, at most 3 sentences, written to proofs/STATUS_ROUTE_B_CLAUDE.md)
1. Which problem does this round attack? Would an expert in the field care if it succeeds, and why?
2. Is there a literature result already? If not checked, check first.
3. If the round succeeds, which status changes (open -> proved -> audited -> in the paper)? If none, change topic.

## 2. Working rules
- No case-by-case progress. After a case such as d = 4 is done, the next step is an argument for general d, not d = 5.
  Computation only tests conjectures or looks for counterexamples; it does not replace proofs.
- No mere equivalent reformulations. A reformulation is committed only together with why it is easier and at least one
  new case proved with it.
- Budget per subgoal: a lemma or conjecture gets at most 10 rounds. When the budget runs out without success, record it
  in FAILED_APPROACHES.md (the failed-routes file) and decide between a different route and a conditional theorem.
- PAUSED by the owner on 2026-12-22: the periodic audit runs (hourly 'Audit run' series) are stopped, and no new
  audit run is opened unless an owner instruction asks for one. Results keep the status PENDING AUDIT. Former rule,
  kept for the record: a result marked proved is not used as a premise for later work until another session has
  reviewed it.
- Every round must produce new mathematical content: a new lemma, a new proof, a new counterexample or a new
  computation. 'No gap found' or 'checked' is never the whole output of a round.
- If two consecutive rounds produce no new mathematical content, the report must state the obstruction explicitly
  and propose a new concrete subgoal.

## 3. Self-critique (end of every round)
Three criticisms as a demanding referee: the biggest weakness of this round's result, where it may already be covered
by the literature, and the proof step most likely to be wrong. The next round starts with the most serious one.

## 4. Priority queue (strict order)
1. R191 (Q(<2,2,2>) = 2): literature check, in particular Christandl-Gesmundo-Zuiddam and Derksen-Makam-Zuiddam on
   subrank gaps; then replace the sympy check by a hand proof.
   Status (round 812): literature check done (KMZ, CGZ, Gesmundo-Zuiddam, DMZ, moment-polytope paper: none states
   Q(<2,2,2>)); sympy step replaced by a hand-proved block lemma (proofs/SEGRE_SUBRANK_CLAUDE.md). Remaining from the
   self-critique: re-read Strassen 1987/1991 and Buergisser-Clausen-Shokrollahi for a possible earlier statement;
   then the item waits for audit. Round 813: GL_2 x GL_2 normalisation written out; Strassen 1987 / BCS full texts are
   not reachable from this environment (web search found only citations), so the remaining caveat is recorded in
   LITERATURE.md; the item now waits for audit.
2. R119 (NP-hardness of order-4 subrank): write a complete, self-contained proof for independent audit.
   Status (round 813): done, proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md; paper proof expanded; waits for audit.
   Open literature point: whether the determinantal bound (a Cayley-type hyperdeterminant with one free factor) or
   Q(T_H) = nu(H) appears earlier.
3. Order-3 subrank: stop per-d computation; extract a structural lemma for general d from the d = 4 and d = 5
   classifications (R192, R197). Budget 10 rounds, counted from round 813.
   Status (round 822): closed after 10 rounds: conditional theorem R201 written, base case R200 proved, R198/R199
   proved; waits for audit. Route record F105.
4. Write items 1 to 3 into papers/partition_rank_hardness.tex.
   Status (round 822): R119 (expanded), R191, R198-R201 are in the paper; recompiled.
5. Wasted-parts lemma W_k (OPEN_PROBLEMS): if T = T_1 + ... + T_q (parts in slices) and Q(T) = q - k, some k parts can
   be removed without lowering Q. Topic check: with R199 and Lemma F it turns (H_F) into combinatorial conditions (the
   two-clause instance already satisfies the k = 1 condition, F105), so a proof would give order-3 subrank hardness
   modulo audits and a computable certificate per instance family; it is also a natural structural statement about
   slice decompositions of the unit tensor that a referee would find meaningful. Literature: check Karam 2024 and
   slice-rank decomposition structure first. Budget 10 rounds, rounds 823-832. Also: compute, for the unsatisfiable
   8-clause instance, the minimum number of parts whose removal makes every leg part have a perfect induced matching
   (C_k holds iff this exceeds k), as a test of the combinatorial side.
   Re-scoped in round 824 (after F106, F107): the active subgoal is 'mixed Lemma F' (deficiency 0): for a degree-2
   tight support Z, Q_F(T_Z) = s(Z) (slice cover number) implies nu_ind(Z) = s(Z). R199 gives full leg parts, R202 the
   cross-block vanishing; the gluing of the per-leg perfect induced matchings is the open step. It generalises Lemma F
   (one leg) and R200, and is the deficiency-0 base case any proof of C642 needs. W_k stays in OPEN_PROBLEMS. Budget
   unchanged (rounds 823-832; 824 is round 2).
   Round 828: partial write-up done (COVER_RIGIDITY note, paper paragraph); proved R202, R203; gluing open.
   Round 829: CLOSED early (F108): partial result R198, R199, R202, R203 plus conjectures (mixed Lemma F, read-off);
   the special classes tried either contain open odd-cycle questions or have no local obstruction.
6. ACTIVE from round 830 (moved up after F108; budget 10 rounds, 830-839; decided in round 828 by the topic check): audit-support packages for the load-bearing
   unaudited results, starting with R136 (NP-hardness of nu_ind on degree-2 tight supports; carries R201) and then
   Lemma F (R164-R173, carries R199's consequences and Route B). Topic check: under the protocol's 'audit before
   building' rule nothing built on R136/R172 counts until they are reviewed; experts care because R201 and every
   order-3 statement rest on them; success moves R136 and R172 from 'proved, scattered across round notes' to
   'self-contained proof notes ready for independent audit' (like proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md), with every
   step re-derived and re-checked, and any gap recorded. Budget 10 rounds (830-839).
   CLOSED in round 839: R136 package complete, no gap. Lemma F: Section 0, R149, Sections 1-4 re-derived; gap A1
   found (F109), partly repaired (extended killer rule), remaining step = compatibility of the H_b and H_c orientations
   across opposite-type sharings; Sections 5-6 not re-derived.
7. DONE (round 843) from round 840 (budget 10 rounds, 840-849): the orientation compatibility lemma for Lemma F. Topic check:
   Lemma F carries Route B, R199's consequences and every order-3 statement beyond d = 6; the audit showed its proof
   is incomplete exactly where the two orientation problems (H_c for type-c groups, H_b for type-b groups) interact
   through opposite-type sharings (a type-b group sharing a c-value, or dually), which R158 treats as independent.
   Target lemma: the R158 orientations can be chosen jointly so that no cell is surrounded through an opposite-type
   sharing; first test it on all reduced models d = 5, 6 (pattern-level, experiments/s22/r752_enumlib.py), then prove it,
   then finish A1 and re-derive Sections 5-6. Success moves Lemma F from 'computer-verified d <= 6' to 'proved, ready for
   audit'. Literature: none expected (Lemma F is ours).
   Round 841: A1 closed in writing by Lemma A1' (R204: the opposite-type group's walk in H_b can be oriented away from
   the j-cell's value); remaining: re-derive Sections 5-6 with A1' in place.
   Round 842: walk lemma and Section 5 re-derived (R205); remaining item G4 (two typed-owner rank-2 groups joined by a
   typed segment).
   Round 843: G4 proved (R206). Item 7 COMPLETE (4 of 10 rounds used): Lemma F proof complete as written, ready for
   audit. Next item to be chosen by the topic check of round 844.
8. DONE (round 849) from round 844 (budget 10 rounds, 844-853): self-contained Lemma F proof (proofs/LEMMA_F_COMPLETE_CLAUDE.md)
   and paper appendix. Topic check: Lemma F is the half of C642 on which every order-3 statement beyond d = 6 rests; a
   proof scattered over 150 rounds of notes cannot be audited, so consolidation is the step that moves it from
   'ready for audit' to 'audited / in paper'. Plan: Sections 0-3 (round 844), 4 (845), 5 (846), 6 (847), paper appendix
   and PDF (848-849), then return to W_k / (H_F).
   Round 849: done (6 of 10 rounds): proofs/LEMMA_F_COMPLETE_CLAUDE.md complete, Appendix B of
   papers/partition_rank_hardness.tex self-contained (B.1-B.6), PDF 28 pages.
9. CLOSED EARLY (round 855, 6 of 10 rounds) from round 850 (budget 10 rounds, 850-859): Lemma K in codimension one (K1: Q(T_Z) = d - 1 on a tight
   support implies nu_ind >= d - 1), via the merged diagonal form R207 (proofs/LEMMA_K1_CLAUDE.md). Topic check
   (round 850): with Lemma F proved, Route B to NP-hardness of order-3 subrank needs only Lemma K; K1 is its first case
   and the merged form turns it into Lemma F for merged groups, where the proved pattern machinery applies; W_k and
   (H_F) were set aside because F107 shows per-leg conditions cannot give (H_F) and mixed Lemma F contains the open
   odd-cycle question (F108). Literature (web search 2026-12-04): no NP-hardness result for order-3 subrank found.
   Steps: test (F4) (one four-cell merged group), single-group lemma for four-cell diagonal groups, proof of (F4),
   general |U|.
   Closed in round 855: the zero-pattern route fails (F111) and the natural exchange sub-claim is false (F112);
   output: conditional theorem R209 (Lemma K implies NP-hardness of order-3 subrank), in the paper.
10. CLOSED EARLY (round 859, 4 of 10 rounds) from round 856 (budget 10 rounds, 856-865): parameterized complexity of subrank (C658),
   proofs/SUBRANK_PARAMETERIZED_CLAUDE.md. Topic check (round 856): expected value. (H_F) has the highest impact but
   F107, F108 and items 5 and 9 show no handle within 10 rounds; C593 (Chow rank) is explicitly open in the literature
   but needs Hastad/Shitov-type machinery; C658 asks whether subrank is FPT in r, is open (tensor RANK is FPT over finite
   fields, Yang 2024; nothing on subrank found), and our exact-value families (R119, R136, R143) give concrete
   reductions. Round 856: R210 (W[1]-hardness and ETH bound for unbounded order). Next: fixed order 3 or 4.
   Closed in round 859: fixed order has no handle (all exact-value families are FPT at fixed order; the copy
   construction gives Q = rank, F113); R210 and the remarks are in papers/partition_rank_hardness.tex.
11. DONE (round 865, 6 of 10 rounds) from round 860 (budget 10 rounds, 860-869): a short submission-ready paper 'On the complexity of tensor
   subrank' (papers/subrank_complexity.tex): R119 (determinantal bound, order-4 NP-hardness and inapproximability),
   R210 (W[1]-hardness, unbounded order), R191 (Q(<2,2,2>) = 2 over every field), and the order-3 status (Lemma F
   proved, R209 conditional on Lemma K). Topic check (round 860), expected value: (a) high probability (the proofs exist
   and were self-audited) and real impact (first hardness results for subrank and an explicit value of a
   long-studied tensor, in one citable document), status change 'in paper -> ready for submission'; (b) C642 claws,
   (c) K1 algebraic, (d) Chow rank: high impact but probability within 10 rounds judged low after items 5, 9, 10.
   Literature (round 860): Gesmundo-Zuiddam (arXiv:2307.06115) and a search for the subrank of <2,2,2> found no statement
   of Q(<2,2,2>) = 2. Plan: 860 sections 1-3; 861 section 4 (<2,2,2>, with the block lemma of R190); 862 section 5
   (order 3, Lemma F statement and outline, R209); 863 references and polish; 864 a careful re-read as referee;
   865 final compile and README.
   Round 865: done; papers/subrank_complexity.pdf (13 pages) is self-contained and ready for an independent audit.
12. ACTIVE from round 866 (budget 10 rounds, 866-875): independent review of papers/subrank_complexity.pdf by a separate
   session (the owner's protocol of 2026-12-03 suggests another session as referee), then fixing every confirmed
   issue. Topic check (round 866), expected value: the paper's results (order-4 NP-hardness, Q(<2,2,2>) = 2, Lemma F)
   are the archive's strongest; an outside check has high probability of finding real issues cheaply and moves them
   toward audit; the research candidates ((H_F), K1 algebraic, subrank of <n,n,n> for n >= 3, border rank) were
   judged low-probability within 10 rounds (items 5, 9, 10). Statuses stay PENDING AUDIT; audits/ is not touched; the
   review is stored in proofs/REVIEW_SUBRANK_PAPER_AGENT.md. Remaining rounds after the fixes: a research target
   chosen then (candidate: upper bounds on Q(<n,n,n>) below 3n^2/4 via the split-determinant method of Section 4).
   Round 873: review received and processed (proofs/REVIEW_SUBRANK_RESPONSE_CLAUDE.md): all issues confirmed, all but
   6.4 fixed; main finding is gap G873 in Lemma F. Remaining rounds 874-875 and then item 13: close G873.
   DONE (round 875): both reviews processed (first review: 23 issues fixed incl. 6.4 = AVZ Section 1.4.1; mmn review:
   no false step); item closed.
13. NEXT (from round 874, budget 10 rounds): write the consistency lemma G873 for Lemma F (case table over owner type,
   cross contact, killer, child/sibling relations, cycle membership), with a SAT check of each case at the pattern level;
   if not closed within budget, Lemma F stays a conditional statement in both papers.
   Round 874: G873 written (R214, Lemma B-cons) in round 1 of the budget; independent review launched
   (proofs/REVIEW_CONS_AGENT.md); remaining rounds: process that review, then fix or extend.
   CLOSED (round 883, budget end): G873 written (R214 + Lemma B-killsib), B-cons reviewed (one fixable gap, closed),
   B-killsib reviewed (round 883: no false claim, three wording fixes applied). G873 closed and reviewed.
14. ACTIVE from round 883 (budget 10 rounds, 883-892): Q(<4,4,4>), now 9 <= Q <= 12 (R213, KMZ). Expected value: an exact value
   or a split-determinant upper bound below ceil(3n^2/4) for some n >= 4 would be the first subrank/border-subrank
   separation for matrix multiplication beyond n = 2, 3. Fallback: Lemma K only with a genuinely new idea (F111-F113).
   Round 889: route A parked (F114), route C stalled (F115); R213, R215 written into the paper (remark after
   thm:mmn); R215 under independent review (proofs/REVIEW_R215_AGENT.md). Item to be closed in round 890 unless the
   review requires work.
   CLOSED (round 890): results R213 (nu_ind of supp <n,n,n>), R215 (singular case at r = n^2 - n impossible, under
   review); failed routes F114 (structure of det R), F115 (rank-one ansatz search). Q(<4,4,4>) stays in [9, 12].
15. ACTIVE from round 890 (budget 10 rounds, 890-899): submission readiness of papers/subrank_complexity.pdf. Topic check:
   the paper's results (order-4 NP-hardness and inapproximability of subrank, W[1]-hardness, Q(<2,2,2>) = 2,
   Q(<3,3,3>) = 6, R215, order-3 conditional on Lemma K with Lemma F proved and reviewed) are the archive's most
   expert-relevant output; turning them into a clean, checked manuscript has high expected value and low risk.
   Steps: one full end-to-end referee pass by a fresh session on the whole paper, fix, unify notation, check every
   citation against its source, shorten the order-3 part, prepare an arXiv-style version. Lemma K stays parked
   (F111-F113) until a genuinely new idea appears.
   Round 893: full referee report received (major revision; no false theorem; Appendix B needs restructuring);
   quick fixes done; Appendix B restructure planned for rounds 894-897; ECCC TR25-131 overlap check pending.
   CLOSED (round 899, budget end). Done: quick fixes of the full referee report, citation table (most entries
   verified at source), novelty checks (R215 found known: KMZ Thm 6.1; ECCC TR25-131 no overlap), Section B.0
   (definitions and the rule), R216 (Lemma B-toggle) replacing a false sentence. Open: gap G898 (both-cycles case),
   the many-rank-2 assembly paragraph, the referee's remaining structural points (forward references, asserted steps).
16. CLOSED round 908 (budget 900-909): systematic verification of Appendix B (Lemma F). Final independent review: complete up to fixable gaps, no false statement (proofs/REVIEW_APPB_FINAL_AGENT.md); fixes R-1..R-7 applied and confirmed correct by a second referee (proofs/REVIEW_APPB_FIXCHECK_AGENT.md), its exposition items E1-E4 applied.
   Topic check: Lemma F is half of the order-3 NP-hardness route and the paper's main open-ended claim; three written
   gaps were found in a week, so only a systematic rewrite makes it certifiable. Steps: (i) a complete, linear proof of
   Theorem B-main in proofs/LEMMA_F_V2_CLAUDE.md, every case named and proved, no forward references; (ii) a
   pattern-level regression checker verifying each lemma's statement on patterns up to d = 5 (sampled); (iii) close
   G898 and the many-rank-2 paragraph; (iv) independent review, then replace Appendix B in both papers. Fallback if
   not closed: state Lemma F in the paper as a theorem for d <= 6 (computer-verified, R160, R173) plus a conjecture.
17. CLOSED round 917 (final referee: minor fixes, applied; ready for arXiv except author line and repository URL, owner's decision). Was: ACTIVE from round 909, after item 16 (planned round 907; budget 10 rounds). Topic checks:
   (i) Lemma K (deletion lemma; with Lemma F it gives NP-hardness of order-3 subrank, the archive's headline open
   problem): impact very high, probability of success in 10 rounds low (estimate 5-10%; three routes failed, F111-F113;
   no new idea yet). (ii) Submission packaging of papers/subrank_complexity.pdf (arXiv-ready: author block decided by
   the owner, abstract, final notation pass, reproducibility appendix listing scripts, one last full referee pass):
   impact moderate-high (turns the results into a citable paper), probability high (80%+). (iii) Q(<4,4,4>) by structured
   search: interest moderate, probability low (two routes parked, F114, F115).
   Choice: (ii) first, with a parallel low-cost thread on (i): one round per three spent looking for a new idea for
   Lemma K (literature on deletion/criticality of subrank, matroid-like exchange for restrictions).

## 5. Reporting
Report to the owner only when the status of a queue item changes; otherwise only write to the repository.

## Note on running computations
The d = 5 exact F_2 runs (R196, all 10 types by R197) were started before this protocol and are left to finish
(coordinator experiments/s22/r810_coord.py); no new per-d computation is started.

18. CLOSED round 925: direct proof not found (F119); conditional reduction R218 (Lemma K needed only on acyclic supports for NP-hardness), review requested. Was: ACTIVE from round 918 (budget 10 rounds, 918-927): Lemma K (C698) in the acyclic case (idea K-I2, proofs/LEMMA_K_IDEAS_CLAUDE.md).
   Topic check: Lemma K plus Lemma F gives NP-hardness of order-3 subrank (open, AVZ); the acyclic case (the (b, c)
   bipartite graph of the support is a forest, so every minor of the pencil S(Phi) is a monomial) covers 37462 of 43095
   supports without PIM at d = 5 and 2594 of 2648 hard codimension-one Lemma K cases (r917_hardacyc.txt); no literature
   result found. Success: a written proof of Lemma K (hence C642) for acyclic supports, reviewed, then in the paper.

19. CLOSED round 929 (F120, F121: neither patterns nor rank information alone can certify near-full subrank on acyclic supports; R218 in the paper). Was: ACTIVE from round 926 (budget 10 rounds, 926-935). Topic checks (round 925):
   (i) Q(<4,4,4>) in [9,12]: moderate interest (first unknown exact matrix multiplication subrank), probability low
   (F114, F115), expected value low-moderate.
   (ii) Lemma K on a further restricted class where the R218 reduction still works (e.g. acyclic and claw-free cell graph,
   or the exact gadget class Z(phi) of R218, whose structure is explicit: variable cycles plus clause vertices): impact very
   high (completes NP-hardness of order-3 subrank), probability low but higher than general Lemma K because the class is
   explicit; expected value highest.
   (iii) Standalone note on Lemma F: moderate impact, high probability, but the subrank paper already contains it.
   Choice: (ii), starting by putting R218 into the paper (after review) and by characterising the gadget class exactly
   (degree-3 clause cells, variable cycles of length 4k, private values) to see whether Lemma K for it reduces to a
   finite local statement around clause cells.

20. CLOSED round 930 (F122: the combined system is no stronger; the rank constraint is inactive). Was: ACTIVE from round 930 (budget 10 rounds, 930-939). Topic check (round 929): F120 and F121 show that patterns alone and
   rank alone both fail for near-full C642 (codimension-one Lemma K) on acyclic supports; the next honest test is the
   combined system: the zero-pattern SAT of F111/r928 (merged group) plus the forest rank constraints (for every set S of
   groups and every pattern, the number of diagonal coordinates forced nonzero on vectors vanishing on S is at most the
   forest matching number) encoded as extra clauses. If the combined system is UNSAT on all acyclic d = 5 supports with
   nu = 3, it is a certificate method for near-full C642 on this class, to be turned into a proof; if it stays SAT, record
   and move to Q(<4,4,4>) or to the standalone Lemma F note. Impact high if it works (first case of Lemma K beyond Lemma F),
   probability low-moderate (about 10%); cost 2-3 rounds to decide.

21. CLOSED round 931: (a) is trivial (Q <= |V_1| <= n cells and nu_ind >= n/10 via an independent set of the square of the cell graph, max degree 9), not registered; (b) impossible as posed (a gap route needs a provable C below the APX gap of nu_ind, essentially C642). Side result R219 (NP-hardness of border subrank at order 4, free corollary of R119). Was: ACTIVE from round 931 (budget 10 rounds, 931-940). Topic check (round 930): after F111, F119-F122 the exact route to
   NP-hardness of order-3 subrank (C642) has no viable tool. A different, unconditional target: (a) prove an upper bound
   Q(T_Z) <= C * nu_ind(Z) for tight (or all linear) degree-two supports with an explicit constant C, via
   Q <= slice rank <= tau (minimum set of values covering all cells) and tau <= 3 nu_match <= C nu_ind (bounded degree);
   this gives a polynomial-time constant-factor approximation of order-3 subrank on such supports (nu_match is polynomial)
   and is new if no source states it (literature check first); (b) then ask whether a gap version of R136 (APX-hardness of
   nu_ind on tight degree-two supports with a gap larger than C) exists, which would give unconditional NP-hardness of
   approximating order-3 subrank. Impact of (a) moderate, probability high; (b) high impact, low probability (the gap
   needed is large). Start with (a) and the exact constant.

22. CLOSED round 934 (F123, F124: no order-3 class for border subrank hardness). Was: ACTIVE from round 932 (budget 10 rounds, 932-941). Topic check (round 931): border subrank at order 3. R219 settles
   order >= 4; at order 3 the border subrank of degree-two tight supports can exceed nu_ind (<2,2,2>: 3 > 2), so a hardness
   proof needs a different combinatorial quantity: the largest combinatorial degeneration to a matching (Strassen's
   combinatorial degeneration, a lower bound on border subrank) versus an upper bound valid for border subrank (geometric
   rank, support functionals). Target: find a support class where these coincide and the combinatorial quantity is NP-hard
   (e.g. the R136 gadget or an antichain class where GR = slice cover, C565/C576, R103, R107). Impact high (complexity of
   border subrank at order 3 is open, like border rank), probability low-moderate.

23. CLOSED round 938 (F125: 16 numerical starts, no bounded q = 10 solution; numerical evidence only). Was: ACTIVE from round 935 (budget 10 rounds, 935-944): Q(<4,4,4>) in [9, 12], lower bound side. Topic check (round 934):
   the first unknown exact subrank of a matrix multiplication tensor; Q(<4,4,4>) >= 10 would show that subrank exceeds the
   induced matching number for matrix multiplication (a natural question after Q(<3,3,3>) = 6 = nu_ind), and Q <= 11 is
   the parked route A (F114). New angle: numerical optimisation over the reals/complex numbers of
   ||(A (x) B (x) C)<4,4,4> - <10>||^2 with norm control (bounded entries, to avoid converging to border solutions, since
   the border subrank is 12), followed by rational reconstruction of any exact-looking solution and an exact check;
   then, if found, a field-independent verification. Literature: no exact value of Q(<4,4,4>) known (round 913 search,
   KMZ bounds). Probability of a lower bound 10: low-moderate; cost of the numerical test: 1-2 rounds.

24. CLOSED round 945 (all 18 referee changes of proofs/REVIEW_PARTITION_FINAL_AGENT.md done, see proofs/REVIEW_PARTITION_RESPONSE_CLAUDE.md; remaining arXiv blocker: author line and repository URL, owner decision). Was: ACTIVE from round 939 (budget 10 rounds, 939-948): submission packaging of papers/partition_rank_hardness.tex (the
   archive's main paper: hardness of slice rank, partition rank, geometric and analytic rank, strength and subrank), as item 17
   did for the subrank paper: abstract versus body check, notation, citations, computations appendix, arXiv build check
   (0 LaTeX errors), final independent referee pass with novelty check, processing of the report. Topic check: the research
   items 18-23 have not moved the core open problem; turning the archive's main results into a checked, citable paper has the
   highest expected value now (probability high). Author line and repository URL stay the owner's decision.

25. CLOSED round 948 (F127: the DPLL decomposition does not localise (H_F); outcome R221 multiset family, independently reviewed, R222 conditional reduction, F126 barrier, smallest open (H_F) instance now 26 cells). Was: ACTIVE from round 946 (budget 10 rounds, 946-955): a branching (DPLL) lemma for (H_F). Topic check (round 946): by F116
   and F126 an upper bound proving (H_F) (Q(T_phi) <= t(phi)-1 for unsatisfiable phi, R136 family) can be neither a closed
   bound nor a short certificate, so it has to follow a refutation of phi; the simplest such scheme is tree-like resolution
   (DPLL): for a variable x, Q(T_phi) <= max_b [Q(T_{phi|x=b}) + c(x)] with an explicit c(x) (the cycle C_x contributes 2k_x
   in the satisfiable case), iterated down to formulas containing an empty clause, where the gadget must lose 1. Plan:
   (a) extend the R136 gadget to clauses of size 1-3 keeping tightness and nu_ind = t on satisfiable formulas; (b) state the
   branching inequality and test it exactly on small formulas over F_2 (sizes reachable by the existing SAT tools);
   (c) if it holds on the data, prove it by a restriction argument on the cycle C_x (restrictions to <r> split according to
   which alternating class the cycle cells' coordinates favour). Impact: NP-hardness of order-3 subrank over finite fields
   (via R201 / (H_F)); probability low-moderate; not a reformulation of Lemma K (a disjunction over the two values of one
   variable rather than one deletion), not tried before (grep: no branching/DPLL/resolution entry in FAILED_APPROACHES).

26. CLOSED round 952 (F128: no handle on G1-G4; outcome R223). Was: ACTIVE from round 949 (budget 10 rounds, 949-958): the subrank gain g(A) = sup_R [Q(A (+) R) - Q(R)] (R223).
   Topic check (round 949): g is a one-shot, monotone, subadditive parameter with Q <= g <= sr that measures
   non-additivity of subrank; it controls the conflict inequality (C) of C947 (via g(T_conf)) and C584 (via g(W)), and
   over F2 it exceeds the asymptotic subrank of W. Targets G1-G4 (OPEN_PROBLEMS); first G1 (char != 2, the R113 condition
   for W, where the F2 counterexample R138 is not available) and G2 (g = sr over F2, by structured search for R138-type
   witnesses). Impact moderate (new invariant, C584, (C)); probability of a theorem on G1 or G2 moderate. Not a route in
   FAILED_APPROACHES (F116 concerns closed bounds; g is not closed).

27. CLOSED round 956 (goal reached: R226 proves C598 in characteristic 2; R224, R225 on the way). Was: ACTIVE from round 952 (budget 10 rounds, 952-961): the term-rank inequality for subrank in characteristic 2 (C598
   over F2): Q_F2(T) <= nu(supp T) for every 3-tensor T over F2, where nu is the largest set of support cells pairwise
   distinct in all coordinates. Topic check (round 952): C598 is false in characteristic != 2 (F045, the group algebra
   F[Z/2]) but no F2 counterexample is known (441 random checks, rounds 598-599); the first case, "intersecting support
   (nu = 1) implies Q <= 1 over F2", holds on all 45866 non-slice subsets of maximal intersecting families in [m]^3 for
   m <= 4 (r952_c598.py). Plan: prove the threshold-2 case (a parity argument on the 2x2x2 restriction, using that
   T(a_i, b_j, c_k) counts support cells in boxes mod 2), then the general case by induction or a char-2 polynomial
   identity, or find a counterexample at larger q. Impact: a clean char-2 analogue of rank <= term rank for tensors
   (and with R118 the F2 case of hardness consequences); probability moderate for q = 2, low-moderate in general.

28. CLOSED round 958 (F129: pq >= t on the unsatisfiable conflict gadget). Was: ACTIVE from round 957 (budget 10 rounds, 957-966): the parity bound pq on the R136 gadgets in characteristic 2.
   Topic check (round 957): R226/R227 give Q <= pq(T) <= nu(supp T) in characteristic 2, where pq(T) is the largest q such
   that some q x q x q sub-box of the support carries an odd number of transversals; if pq(T_phi) <= t(phi) - 1 for
   unsatisfiable phi (multiset family R221), then (H_F) and NP-hardness of order-3 subrank hold over every field of
   characteristic 2. pq is a closed (polynomial) bound, so F116 applies only if the gadgets' border subrank reaches t,
   and pq <= t - 1 is not a short certificate (F126 does not apply). Plan: compute pq exactly on small gadgets (13-cell
   satisfiable, 26-cell conflict) by a dynamic program over the sub-box choices or by evaluating P((A x B x C)T) at random
   points over GF(2^k) (nonzero iff pq >= q, Plucker coordinates are independent), in C if Python is too slow; then try to
   prove the parity statement. Impact very high if true (order-3 subrank NP-hard in characteristic 2); probability
   low-moderate (the parity of transversals may not track satisfiability).

29. CLOSED round 961 (paper papers/term_rank_char2 revised after an independent referee pass: all G items fixed, see proofs/REVIEW_TERMRANK_RESPONSE_CLAUDE.md; remaining arXiv blockers: author line, repository URL and public companion papers, owner decision). Was: ACTIVE from round 958 (budget 10 rounds, 958-967): write the short paper papers/term_rank_char2.tex, "Subrank is at
   most the term rank in characteristic 2": R226 (char-2 Cauchy-Binet for Cayley's first hyperdeterminant, Q <= nu(supp)),
   R227 (order d, border subrank <= pq <= nu, graph tensors Q = nu(G) and Q(W^{(+)k}) = k in characteristic 2), R224
   (classification of intersecting families; nu = 1 over every field without a full even cube), sharpness F045 and the
   even-cube criterion (product of coefficients a square), the limitation F129, related work (Amanov-Yeliussizov,
   term rank for matrices, C572/C584 context). Topic check (round 958): R224 and R226 are independently reviewed and form a
   self-contained note of real interest (a char-2 phenomenon for subrank with a short proof); packaging it is the highest
   value use of the next rounds while the hardness question is blocked (F116, F126, F127, F129). Then an independent
   referee pass on the note, as in item 24.

30. CLOSED round 966 (F130: factor-critical and additivity barrier; outcome R228 and the prism over F3). Was: ACTIVE from round 962 (budget 10 rounds, 962-971): private-value supports. Conjecture C962: if every support cell
   of a 3-tensor has a private value (a coordinate value used by no other cell), then Q = nu(supp) over every field.
   Topic check (round 962): in such supports every matching is induced, so Q >= nu always; Q <= nu is R226 in
   characteristic 2, R119/[Sub] Theorem det when all private values lie in one coordinate, and R143 when every value lies
   in at most two cells; the open core is C572 (graph tensors of maximum degree 3, private values in all three parts) when
   2 is invertible. Tools: the pinning argument of round 608 (rank-one private slices pin coordinates of the restriction),
   the decomposition form and the Q(S + R) <= Q(S) + sr(R) reduction of round 609 (Gallai-Edmonds would need additivity),
   and the m(T) bound with a free coordinate. Plan: (a) exact data over F3/F5 on the smallest open graphs (prism,
   3-coloured cubic graphs with 6-10 vertices) with a pinned SAT/z3 model; (b) a pinning lemma for one vertex of degree 3;
   (c) a proof or a counterexample. Impact moderate (closes C572, a polynomial class of subrank over every field);
   probability moderate-low (round 608-609 got only an 8-edge example).

31. CLOSED round 969 (papers/subrank_complexity updated with sec:barriers and the graph-tensor reduction, full referee pass applied: all G items fixed, see proofs/REVIEW_SUBRANK_RESPONSE3_CLAUDE.md; remaining blockers are owner decisions: author line, repository URL, public companion papers). Was: ACTIVE from round 967 (budget 10 rounds, 967-976): bring papers/subrank_complexity.tex up to date with rounds
   944-966 and make it arXiv-ready except the author line. Topic check (round 967): the order-3 complexity question is
   blocked by F116, F126, F127, F129, F130, while the companion paper still describes only the round-930 state; adding the
   barrier section (closed bounds, the certificate barrier, characteristic-2 matchings, the multiset family and the
   26-cell smallest open instance) and, after review, the R228 reduction for graph tensors gives a definite deliverable.
   Steps: new subsection sec:barriers (done round 967), R228 remark, independent referee pass, bibliography check,
   response table. Impact moderate (publishable state of the archive's second paper), probability high.

32. CLOSED round 973 (R229 reviewed, R230 reviewed, both in papers/term_rank_char2.tex Section 5, paper retitled "Subrank and term rank in positive characteristic"; the F129 barrier persists in every characteristic; the finer parameter hq^{(p)} rarely closes the gap on small data). Was: ACTIVE from round 970 (budget 10 rounds, 970-979): characteristic-p term-rank bounds for subrank. Topic check
   (round 970): the first-hyperdeterminant method gives, for odd order in characteristic p, Q <= nu^{(p)} (cells distinct
   in all but one coordinate, the remaining coordinate's values used at most p-1 times; R229), interpolating between
   R226 (p = 2) and the characteristic-0 bound m(T); plan: independent review, sharpness families for every p, relation
   to Glynn's p-modular invariants, consequences (graph tensors in characteristic 3; whether nu^{(p)} can be combined
   over the choice of the special coordinate), and a section in papers/term_rank_char2.tex. Chosen because the
   order-3 hardness cluster is blocked (F116-F130) and C582/C636 have no new route (F039, F054; R134). Impact moderate
   (a clean characteristic-dependent family of bounds), probability high for the theorem, moderate for sharpness.
33. CLOSED round 979 (R231 threshold 2 is linear algebra over R; R232, R233: every fixed threshold is polynomial over R for all formats, all reviewed; Proposition prop:fixedk in papers/subrank_complexity.tex; real hardness reduces to (H_R), as open as (H_F); warm-start LM weakly supports Q_R <= 11 on the 26-cell gadget). Was: ACTIVE from round 974 (budget 10 rounds, 974-983): order-3 subrank over the reals, a real-algebraic route to hardness
   (proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md). Topic check: support parameters (F129 in every characteristic), closed bounds
   (F116) and short certificates (F126) all block (H_F) over finite fields, while over R a reduction may use sign conditions;
   target NP- or ER-hardness of Q_R(T) >= k, first for k = 2 on nets n_1 x n_2 x 3 (over finite fields fixed k is polynomial,
   R141).
34. CLOSED round 982 (F131: polynomial-size algebraic refutations are NP witnesses, so they cannot prove (H) unless NP = coNP; <2,2,2> -> <3> needs Nullstellensatz degree > 4). Was: ACTIVE from round 980 (budget 10 rounds, 980-989): algebraic refutations of the restriction system (A x B x C)T = <q>
   (Nullstellensatz, polynomial calculus, real Positivstellensatz) as non-closed upper bounds for subrank
   (proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md, OPEN_PROBLEMS C980). Topic check: they are complete and avoid F116 (not
   closed) and F126 (not finite-field NP witnesses); test beds <2,2,2> (q = 3), <3,3,3> (q = 7), the 26-cell gadget.
35. CLOSED round 986 (R234, reviewed: order-d subrank over F_q is FPT, q^{O(d k^d)} (kn)^{O(d)}, by random completion of affine subspaces and eps-biased derandomisation; Proposition prop:fpt in papers/subrank_complexity.tex; C658 answered over finite fields at fixed order; open over R, Q, C beyond XP). Was: ACTIVE from round 983 (budget 10 rounds, 983-992): parameterized complexity of order-3 subrank (C658), FPT or W[1]-hard
   in k (proofs/PARAMETERIZED_SUBRANK_CLAUDE.md). Topic check: XP is known (prop:fixedk), W[1]-hardness only at unbounded
   order (R210); route to FPT: Chen-Ye give Q < k => sr <= f(k), leaving FPT slice-rank detection and a kernel for
   bounded-slice-rank tensors; the projection lemma localises witnesses to 3k^2 indices.
36. CLOSED round 988 (R235, reviewed: generic projection to k^{d-1} per factor preserves Q >= k over infinite fields; FPT over R and C at fixed order, randomised and deterministic; merged into Proposition prop:fixedk of papers/subrank_complexity.tex; over Q the bounded instance asks for rational points). Was: ACTIVE from round 987 (budget 10 rounds, 987-996): parameterized subrank over infinite fields (C658 over R, C, Q)
   (proofs/FPT_INFINITE_FIELDS_CLAUDE.md). Topic check: random completion (R234) fails over infinite fields, but a generic
   projection of each factor to dimension k^{d-1} preserves Q >= k, giving FPT over R and C (R235, first round); remaining:
   review, deterministic family, Q (rational points), and the consequences for the papers.
37. CLOSED round 992 (fourth full referee pass incorporated, Section 3 rewritten with lem:proj, thm:fptR at every fixed order (independently checked, proofs/REVIEW_FPTR_ORDERD_AGENT.md), prop:thr2; R8 fixed; Q question recorded as C991; papers/subrank_complexity.tex final apart from owner decisions: author line and public companion papers PRH, TR2). Was: ACTIVE from round 989 (budget 10 rounds, 989-998): bring papers/subrank_complexity.tex to submission state after the
   additions of rounds 969-988 (full independent referee pass, proofs/REVIEW_SUBRANK_PAPER_AGENT4.md; response table), and
   in parallel the first case of subrank over Q (threshold 2: rational version of R231 via Hasse-Minkowski). Topic check:
   the parameterized picture is settled at fixed order (R234, R235), so the paper must be made consistent before further
   additions; the Q question is the only fixed-order case left.
38. CLOSED round 995 (term-rank paper: referee pass 3 incorporated, final apart from owner decisions; C572: R229 gives only a b-matching bound on graph tensors in odd characteristic and adds nothing beyond R119 and R227; odd cycles are covered by the known maximum-degree-2 case, so the open cases are factor-critical graphs with degree-3 vertices, e.g. the prism, for which no new idea was found). Was: ACTIVE from round 993 (budget 10 rounds, 993-1002): bring papers/term_rank_char2.tex to submission state (full
   referee pass after Section 5, proofs/REVIEW_TERMRANK_PAPER_AGENT3.md; response table), then return to the main problem:
   C572 for graph tensors outside characteristic 2 using the char-p bound R229 (multiplicity p - 1) together with the
   factor-critical reduction R228. Topic check: both papers should be final before new research items; C572 is the most
   concrete open subrank equality with partial results in every characteristic.
39. CLOSED round 997 (registry rows R141, R229, R230, README, DEPENDENCY_GRAPH, OPEN_PROBLEMS and item notes point to the final labels; audits/ untouched; afterwards minimal mode until a research route or owner input appears). Was: ACTIVE from round 996 (budget 10 rounds, 996-1005): registry and paper consistency (low-cost maintenance). Topic check:
   no route to (H_F) or C572 is currently available (OPEN_PROBLEMS status notes), so the expected value of a new research
   item is low; consistency of THEOREM_REGISTRY rows R141, R229-R235 with the final paper labels and of README is cheap and
   protects the finished work. Round 996: R141, R229, R230 rows and README updated to the final labels.

40. CLOSED round 1080 (F132 code amplification capped; F133 substitution ceiling and Q2'; R236 tight-support lemma with a joint-support proof of mu_2(4) >= 9; F134 tight-support gains are additive O(1); no route to a linear gain over 3.5276n or a field-independent (3+eps)n). Was: ACTIVE from round 1074 (budget 10 rounds, 1074-1083; opened on the user's instruction of 2026-12-05 to stop
   maintenance-only rounds and choose a route toward P vs NP after studying open-goat/pequalnp-proofs): explicit tensor
   rank lower bounds beyond the 3n ceiling (Strassen / Raz route to arithmetic formula lower bounds). Topic check: the
   pequalnp project has no viable end-to-end route (its Evasion chain reduces P != NP to an alternation-speedup hypothesis
   HLint that relativizes in the same way); our subrank results are hardness results and do not move P vs NP; explicit
   tensor rank is the nearest live frontier that uses our tensor tools. Round 1074: literature map
   (proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md): over F_2 the field-multiplication tensor already has rank >= 3.52n - o(n)
   by the code argument (known), while the TCS statements of "best explicit 3n - o(n)" are field-independent; target
   (a) a multi-directional / star-product code bound beating 3.5276n for mu_2(n), (b) a field-independent (3+eps)n.
   Rules for the item: every round produces a lemma, a computation or a FAILED_APPROACHES entry; no maintenance-only rounds.
41. CLOSED round 1083, early and resumable (no own route reachable: full texts of the depth-N^2 papers blocked pending approval, exact PDT solver capped at about 7 variables, inner-product-lifted instances need at least 12; outputs: literature map, cited ceiling of the restart framework, small Tseitin data, XOR-lift calibration lemma; resume if full-text access is approved). Was: ACTIVE from round 1080 (budget 10 rounds, 1080-1089): lower bounds for resolution over parities, Res(+) (Itsykson-Sokolov),
   the simplest fragment of AC0[2]-Frege without superpolynomial lower bounds; a step on the proof-complexity route to
   NP != coNP (hence P != NP). Topic check: item 40 closed without a route to a linear gain; among the two candidates
   (Williams' algorithmic method for THR o THR, Res(+)), Res(+) has a fast-moving frontier with incremental targets
   (regular, top-regular, bounded depth up to about N^{2-eps}, SETH-type for depth n) and computable small cases, and it
   overlaps the pequalnp ProofComplexity front (linear clauses) and our F131 analysis of algebraic proof systems.
   Notes: proofs/RES_PARITY_CLAUDE.md. Round 1080: literature map and an exact parity-decision-tree depth solver
   (tree-like Res(+) depth) for small CNFs (experiments/s28/r1080_pdt.py). First target: locate exactly where the
   closure / lifting technique stops at depth about N^2 and state it as a ceiling, then test a strengthening.
42. CLOSED round 1086 (F135 counting forces no tight supports; F136 the exact span-search engine reproduces R(<2,2,2>) = 7 over F_2 but cannot reach <2,2,3> or <3,3,3>, and our joint constraints add nothing a restriction-class backtracking engine (Wang) lacks; no route to 21). Was: ACTIVE from round 1083 (budget 10 rounds, 1083-1092): raise the lower bound R(<3,3,3>) >= 20 over F_2 (Wang 2026,
   automated substitution and backtracking; upper bound 23, Laderman) to 21, by adding joint support / code constraints
   (R236-type, slice-rank-weighted) to the search. Topic check: items 40 and 41 produced calibration only; this is a
   recognised open problem with a concrete, machine-checkable target that uses our tensor tools; P vs NP relevance is
   low (explicit bilinear lower bounds, linear regime), stated openly. Round 1083: the plain code bound for <3,3,3>
   (weights >= 3 rank(X)) lies between 16 and 18 (LP 15.75, ILP 18 found, dual 16 at 500 s), so codes alone are weaker
   than 20; joint constraints are needed. Notes: proofs/MATMUL_333_F2_CLAUDE.md.
43. CLOSED round 1088 (R237 span criterion; R238 complete threshold-2 criterion over infinite fields of characteristic != 2: concise core with all sides >= 2 and one side >= 3, or 2x2x2 core with nonzero square hyperdeterminant; C991 answered, polynomial-time decidable over Q). Was: ACTIVE from round 1086 (budget 10 rounds, 1086-1095): C991, subrank over Q at threshold 2: describe the set
   Sigma(T) of square classes of hyperdeterminants of rational 2 x 2 x 2 restrictions of a rational tensor T
   (Q_Q(T) >= 2 iff 1 in Sigma(T)) and decide Q_Q(T) >= 2. Topic check: items 40-42 gave calibration and negative results
   only and full-text access to the Res(+) papers is still blocked; C991 is our own self-contained open problem where an
   actual theorem is within reach; P vs NP relevance is low and stated openly (item 41 resumes if full texts become
   readable). Round 1086 data: for the 3-dimensional algebras Q(cbrt 2), the cyclic cubic field and Q[x]/(x^3 - 2x), random
   integer restrictions already hit the square class 1 (721, 601, 1439 of 4000 samples), so Q_Q >= 2 for them, unlike
   the 2 x 2 x 2 case Q(sqrt 2) where the class is GL-invariant. Conjecture C43: for concise T with Q_C(T) >= 2 and some
   factor of dimension >= 3, Q_Q(T) >= 2 (the obstruction lives only in format 2 x 2 x 2 up to conciseness).
44. CLOSED round 1093 (F137; results R239, R240; C1090 open for m >= 3, F_4^3 settled). Was: ACTIVE from round 1088 (budget 10 rounds, 1088-1097): subrank over Q at threshold 3 (C991 general threshold): is
   Q_Q(T) >= 3 decidable, and is there a concise-core criterion as in R238 (gap between Q_Q and Q_C only in a bounded list
   of small formats)? Topic check: R238 closes threshold 2 with a clean dichotomy; threshold 3 is the next case of the
   same question and uses the same witness technique (rank-one roots of slice pencils, now for 3 x 3 x 3 restrictions);
   P vs NP relevance is low and stated openly; item 41 resumes first if full texts become readable.
   Round 1090: the bounded-list question is answered negatively by R239 (field multiplication of degree n: Q_Q = ceil(n/2),
   Q_C = n, gap unbounded); remaining budget goes to C1090 (etale additivity) and a decision procedure at threshold 3.

45. CLOSED round 1103 (R241-R248; limits in F138: block restriction + counting caps at N^(5/2) gates and N^(7/2) wires for Clique, both reached up to polylog). Was: ACTIVE from round 1094 (budget 10 rounds, 1094-1103): Clique against depth-two threshold circuits (LTF o LTF, MAJ o LTF,
   LTF o MAJ) by projections and beyond; reference: pequalnp CircuitLowerBounds fronts (L297-L299). Topic check: depth-two
   threshold circuits are the frontier model for explicit lower bounds; round 1094 transfers Kane-Williams to Clique
   (R241) and shows projections saturate at N^(3/2) gates; remaining targets: (a) the same bounds under the regular-graph
   promise used by pequalnp (regularise the gadget), (b) Forster sign-rank transfer (LTF o MAJ size 2^(Omega(N)) for
   Clique via IP with an edge partition), (c) a non-projection argument (random restriction of Clique, Kane-Williams style)
   aiming beyond N^(3/2) gates. Direct relevance to the P vs NP circuit route; item 41 resumes first if fetches are approved.

46. CLOSED round 1108 (R249-R251; limit F139: the block restriction cannot shrink the middle layer). Was: ACTIVE from round 1104 (budget 10 rounds, 1104-1113): Clique against depth-three threshold circuits (MAJ o LTF o LTF, then
   LTF o LTF o LTF). Topic check: depth two is capped for our method (F138) and depth-three threshold circuits are the next
   frontier on the TC0 route to P vs NP; round 1104 gives the average-case form of R245/R248 and a trade-off s t^3 >= N^(5/2)
   for MAJ o LTF o LTF (R249), weak in total size; targets: avoid the t^3 loss (small-bias address functions as in
   Kane-Williams' depth-three result, stored on edges), or a restriction lemma that simplifies middle gates directly.

47. CLOSED round 1110 (R252; LP data; F140: known high-threshold-degree families project only up to ~N). Was: ACTIVE from round 1108 (budget 10 rounds, 1108-1117): threshold degree of Clique (gap Omega(N) vs O(N^(5/3)) for
   K = Theta(N), R252). Topic check: after the depth-two and depth-three threshold-circuit routes hit F138 and F139, the
   sign-degree of Clique is the nearest open exponent in the same family; target: a lower bound N^(1+delta) via an
   edge-stored composition (truth tables on edges, R244) with high threshold degree and DNF/CNF size <= 2^N, or an upper
   bound below N^(5/3) exploiting Clique's structure. Indirect P vs NP relevance, stated openly.

48. CLOSED round 1113 (data-density lemma, exact small-n data, F141: the 5/4 ratio is tied to the 5n frontier). Was: ACTIVE from round 1111 (budget 10 rounds, 1111-1120): explicit circuit lower bounds for SAT at length n (pequalnp
   encoding encodeCNF; basis AND, OR, NOT of fan-in <= 2 with NOT counted); pequalnp has 5k + 1 at length 4k + 2 (ratio
   5/4). Topic check: the most direct form of P vs NP progress available at small scale; round 1111 shows that template
   (projection) arguments with polarity data cannot beat 5/4 without new gate-elimination bounds (data-density lemma), so
   the item targets the well-formedness bits and exact small-n computations. Item 41 resumes first if fetches are approved.

49. CLOSED round 1116 (R253, R254; F142: shrinkage plus edge-stored address functions capped at M^2 / M^(3/2)). Was: ACTIVE from round 1114 (budget 10 rounds, 1114-1123): formula lower bounds for Clique via edge storage (De Morgan
   formulas, then formulas over the full binary basis B2 and the KRW-type compositions of Filmus-Meir-Tal). Topic check:
   R253 gives Omega(M^2/polylog) De Morgan formula size for Clique (the standard transfer gives M^(3/2)); targets: the B2
   formula bound (shrinkage exponent 1 there, so a different argument: Nechiporuk-type counting on edge-stored truth
   tables), average-case versions, and whether an edge-stored KRW composition can exceed M^2. Direct bearing (NP vs NC^1).

50. CLOSED (round 1124, 8 of 10 rounds) from round 1117 (budget 10 rounds, 1117-1126): negation-limited circuits for Clique (the halving reduction of
   pequalnp L115547 combined with monotone lower bounds). Topic check: R255 gives superpolynomial lower bounds for CLIQUE
   with up to (1/2) log n - O(log log n) NOT gates (n inputs), a factor 2 from Fischer's log(n+1), which would give
   NP not in P/poly; the result is surprisingly strong relative to the literature found, so the item first verifies it
   (literature, independent re-derivation, audit), then studies the factor-2 gap (a halving per NOT gate is lossy: can one
   NOT gate cost less than a factor 2 in vertices, e.g. by splitting edges rather than vertices?). Direct bearing.
   Outcome (round 1124): R255 (vertex halving, (1/2) log2 n NOT gates), R256 (block hosts with triangle condition,
   (3/4) log2 n), R257 (k-block families, log2 n - 18 log2 log2 m for CLIQUE(m, (log m)^3)), R258 (OR-compositions:
   log2 n - (2 + o(1)) log2 log2 n with the Cavalar-Kumar-Rossman function); F143, F144 (scope note), F145 (Lemma F:
   restriction-and-halving arguments cannot pass log2 n - log2 log2 n - omega(1)). Frontier of this route:
   log2 n - Theta(log log n) NOT gates; the last log log n NOT gates up to Fischer's log2(n+1) need a non-halving idea
   (C1122). pequalnp recheck (round 1124, 17 new Lean files L_clb_629..653, L_lib, L_meta): no negation-related idea
   beyond the halving reduction in the files sampled.
51. CLOSED EARLY (round 1126, 3 of 10 rounds) from round 1124 (budget 10 rounds, 1124-1133): negation-limited depth and formula size via OR-compositions.
   Topic check: Lemma D0 preserves depth up to +1 per NOT gate and formula size up to +1, so monotone depth and monotone
   formula lower bounds transfer to circuits with log2 n - O(log log n) NOT gates; Rossman (CCC 2015) obtained NC1 lower
   bounds (average case) with (1/2 - eps) log n NOT gates and called the previous record (1/6) log log n; the item derives
   the worst-case depth/formula frontier for explicit monotone functions in P and mP (perfect matching, GEN), compares
   with Rossman, and looks for a non-halving step for the residual log log n. Direct bearing (NC1 vs P with negations).
   Outcome (round 1126): R259 (depth via perfect matching), R260 (tight halving frontier log2 n - (1 + o(1)) log2 log2 n
   for depth and formulas), F146 (halving is a self-reduction: the residual NOT gates are equivalent to general lower
   bounds for the inner function). Next item chosen in round 1127.
52. CLOSED EARLY (round 1131, 4 of 10 rounds) from round 1127 (budget 10 rounds, 1127-1136): monotone lower bounds for slice functions. Topic check: on
   slices negation is powerless (Berkowitz/Valiant: monotone size <= O(size) + O(n log^2 n)), so a superpolynomial
   monotone lower bound for a slice of an NP function is equivalent to NP not in P/poly; all known monotone methods fail
   on slices (Wegener). The item determines exactly where approximation, lifting/KW and restriction arguments fail on a
   single slice, and looks for a slice-compatible measure (balanced test pairs on one weight). Direct bearing. Notes:
   proofs/SLICE_FUNCTIONS_CLAUDE.md; experiments/s34.
   Outcome (round 1131): exact SAT check (L_mon = L on all 2-slices on 4 variables); Lemma CS (CLIQUE slices with
   e <= C(k,2) + O(k) or e >= t(m, k-1) are polynomial; hard slices only in the middle range); F147 (approximation method
   with balanced test pairs fails on dense slices: inexact AND for clique indicators, discard error vs robust-sunflower
   budget for edge monomials); F148 (lifting / KW: on a slice the monotone KW game is the general KW game on equal-weight
   pairs up to O(log^2 n), and constant-weight encodings turn monotone complexity into general complexity). Barrier
   picture: both modern monotone technique families reduce on slices to the general problem.
53. CLOSED EARLY (round 1134, 3 of 10 rounds) from round 1131 (budget 10 rounds, 1131-1140): the equal-weight KW game of the middle CLIQUE slice as a
   concrete KRW-type target. Topic check: by LW1 the formula depth of a CLIQUE slice equals the communication complexity
   of finding a differing edge (present in the clique side, absent in the k-free side) between two graphs with the same
   edge count; an omega(log n) lower bound for a middle slice would give NP not in NC1. The item studies lower-bound
   measures for this specific game (fooling sets, rectangle/rank measures, information complexity under natural
   distributions such as planted clique vs random k-free graphs), computes small cases exactly, and identifies which
   measure could exceed the known (3 - o(1)) log n formula-depth frontier. Direct bearing (P vs NC1 route).
   Outcome (round 1134): F149 (fooling sets about log2 n; swap-Khrapchenko Lemma SK capped at depth 2 log2 n) and R261
   (middle CLIQUE slices are complete for NP/poly under weight-preserving literal projections): the target of item 53 is
   exactly NP vs NC1 with no slice-specific leverage. pequalnp recheck (round 1134): 77 new Lean files since round 1124
   (32 L_clb clique-lower-bound lemmas, e.g. degree bounds and pair deletion for set families over Fin q, char-2 field
   lemmas; 43 L_lib; 2 L_meta): approximation-method combinatorics, nothing beyond F147/F148-type routes.
54. CLOSED EARLY (round 1139, 6 of 10 rounds) from round 1134 (budget 10 rounds, 1134-1143): average-case negation-limited lower bounds beyond Rossman.
   Topic check: Rossman (CCC 2015) gets average-case NC1 lower bounds with (1/2 - eps) log n NOT gates via a transfer
   losing a factor 2^(t+1) - 1; Lemma D0 is loss-free in the worst case but uses the all-zero point, which is atypical
   under product distributions. The item asks whether an OR-composition dichotomy with subexponential loss in t exists
   for average-case hardness, which would push average-case bounds past (1/2) log n; the first step is a barrier for
   transfers with loss c^t (O'Donnell-Wimmer correlation of monotone functions with mNC1). Direct bearing (NC1 with
   negations, average case).
   Outcome (round 1139): Lemmas AV, AV2, AV3/AV4 (Rossman-type transfers: cap (1/2) log2 n under the uniform measure,
   exactly log2 n under any product measure), C1135 open (monotone amplification under biased measures), Monte Carlo
   evidence that Tribes gains nothing from biasing. Literature alignment (ChatGPT note d1badbc): Kardes and Andrades
   already reach log m - O(log log m) NOT gates for HALF-CLIQUE, so R255's order is not new; ChatGPT improved R257's
   deficit to (8 + eps) log log n.
55. CLOSED EARLY (round 1144, 5 of 10 rounds) from round 1139 (budget 10 rounds, 1139-1148): beyond the halving barrier: state regions with a shared
   monotone skeleton. Topic check: a circuit with T NOT gates partitions the cube into at most 2^T regions on which it
   equals monotone circuits with the same skeleton (NOT outputs frozen); every halving argument (R255-R260, Kardes,
   Andrades) uses ONE region, which forces the residual log log n loss (F145); the item seeks lower bounds that use all
   regions simultaneously (the ChatGPT note's "next target"). Direct bearing: the last log log n NOT gates.
   Outcome (round 1144): Lemma SR (state regions), tiny-case SAT (no negation savings at <= 5 variables), adoption of the
   ChatGPT distributional-chain criterion, Lemmas CH, BB (block-by-block chains reproduce halving), PREC (polylog cores
   need strongly exponential average-case monotone indistinguishability), MC1, MC2 and F150 (moving-clique chains stay at
   deficit Theta(log log n); C1142 refuted for partite backgrounds). The negation-limited frontier is left to the ChatGPT
   line (deficit (4 + eps) log log n). pequalnp recheck (round 1144): 65 new Lean files since 96612d0 (12 L_clb clique-
   lower-bound lemmas, 50 L_lib including circuit wiring/plugging lemmas, 3 L_meta); nothing beyond F145-F150-type routes.
56. PAUSED (round 1144, owner instruction 2026-12-06 00:48 PT: keep attacking the negation-limited problem jointly with ChatGPT) from round 1144 (budget 10 rounds, 1144-1153): algebraic route via high-order tensor rank (Raz: an explicit
   order-d tensor of rank n^(d(1 - o(1))) for suitable d gives superpolynomial formula lower bounds). Topic check: the
   repository's tensor tools (slice rank, partition rank, subrank, strength) are capped at n or n^(floor(d/2)) and
   cannot reach Raz's regime; the item first maps these caps against the literature (rank-method barriers), then looks
   for a measure in the repository's characteristic-2 toolkit that is not a flattening/rank method. Direct bearing
   (algebraic analogue, formula lower bounds).
57. CLOSED in round 1154 (was active rounds 1145-1154): JOINT attack with the ChatGPT line on milestone B
   (superpolynomial size for CLIQUE / HALF-CLIQUE with log2 n - o(log log n) NOT gates, beyond every halving or
   disjoint-block argument). Owner instruction (2026-12-06 00:48 PT): do not leave the problem; attack it together.
   Division of labour (proofs/JOINT_MILESTONE_B.md): ChatGPT develops the dual / LP witness side (fractional monotone
   dual, signed witnesses, graphic-rank obstructions, block-host constructions); this session supplies (i) obstruction
   filters for candidate positive/negative families (simple monotone statistics: edge count, degrees, triangle and
   small-subgraph counts, codegree tails; Lemmas MC1, MC2, PREC) and (ii) constructions of dense entangled positive
   families with overlapping k-cliques and growing blocker sets that pass these filters, tested by simulation.
   Direct bearing.

   Closing summary (round 1154): no milestone-B witness found. Filters and barriers obtained: BAT, CS2, OBS (rounds
   1145-1147); Tseitin-Karp candidate refuted by audit Lemma SL (F152); dense moving-clique chains capped (Lemma DC,
   F153); Lemma SLS (SL per chain step) makes every fixed-density chain useless (F154); band simulation: SAND, BB2,
   ASM, SLS-b (round 1152); R262 Theorem BAND (strips of width b in monotone size n^(O(b)) s0) and the size-deficit
   barrier (at deficit g, lower bounds above n^(C 2^g) prove NP not in P/poly); Lemma RL (one downward-extension step
   needs n - 1 restricted copies in the restriction-combination scheme, round 1154). Joint state:
   proofs/JOINT_MILESTONE_B.md; ChatGPT rounds 10-16 (sparse strips (D+1)^(O(w)) poly).
58. CLOSED in round 1164 (was active rounds 1155-1164): JOINT with the ChatGPT line: milestone B in the window between
   n^(omega(1)) and 2^((log n)^(1+o(1))) left by R262. Targets: (i) the monotone cost of MIDDLE strips of width b
   (n^(O(b)) upper bound; 2^(O(b)) poly open; sparse strips are (D+1)^(O(w)) poly by ChatGPT round 16); (ii) the converse
   of Lemma ASM (band hardness at width b implying bounds for log2(n/b) - O(1) NOT gates); (iii) witnesses whose steps
   are density mixtures (C1151) checked against R262 and Lemma SLS-b. Next pequalnp recheck in round 1164.
   Closing summary (round 1164): R263 (strip lower bound exp(b^(1/3-o(1)))/n, central strips by Lemma PAD), R264
   (symmetric-NOT circuits = partitions into 2^t weight bands; Theorem MSC general form), R265 (converse of the band
   assembly false; symmetric-NOT circuits exponentially weaker), R266 (CLIQUE band-hard at width k^(6+o(1)) at every
   middle position), Lemmas DEG, CNT, PAD, DSL, SL-DEG, F155-F158; with ChatGPT results taken as correct (user
   instruction 2026-12-06 03:30 PT): Lemmas WB, IMP (what the hyperplane-witness conjecture means), construction CW and
   Lemmas CW1, FI, UNB, TR (CLIQUE-native witness; T5 fixed; T4 impossible via independence). Milestone B open; joint
   shape constraints at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 20.
59. CLOSED in round 1174 (was active rounds 1165-1174): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   transfer of the hyperplane witness to CLIQUE / HALF-CLIQUE (C1162). Route (a): the CLIQUE-native witness CW with an
   unbalanced maxterm (Lemma UNB); prove the discrepancy theorems with vertex-label conditioning in place of t-wise
   independence (F158). Route (b): near-linear monotone projections of binary matroid spanning into HALF-CLIQUE.
   Next pequalnp recheck in round 1174.
   Closing summary (round 1174): giant-part CLIQUE witness (alpha >= 1/2) survives all tests tried; balanced version
   refuted (F159); F158 / TR'; R267 (probe compositions), R268 + Section 33 corollary (pattern-count circuits with bounded
   C_P), Lemmas SP, GR, ID, NP, MED, CD, ALPHA, COMP, KC, PC. Remaining: host domination (*) for all small monotone
   circuits.
60. CLOSED round 1184 (R267-R273 classes, F162-F164, conditional Theorem CT60: corrected C1179 implies the B-target for the giant-part witness; residual = overlapping sunflowers). Was: ACTIVE from round 1175 (budget 10 rounds, 1175-1184): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   host domination (*) (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 30) on the giant-part CLIQUE witness for broader
   circuit classes: merged probe + count circuits, pattern-count circuits (Conjecture PC), bounded-depth monotone
   circuits, and the general case; search for violations (a violation refutes the witness). Next pequalnp recheck in
   round 1184.
61. CLOSED round 1194 (R274-R281, F165: giant-part witness fails at the B-scale; sparse-part witness SPW passes the local, count, probe and composition layers and becomes the working witness; Conjecture DC). Was: ACTIVE from round 1185 (budget 10 rounds, 1185-1194), REDIRECTED round 1186 after R275 / F165 (the giant-part witness fails at the B-scale): rounds 1187-1194 search for a codegree-equalised CLIQUE witness (C1186) and test it against local tests first. Original scope: JOINT with the ChatGPT line (ChatGPT results taken as correct):
   overlapping-sunflower lemma for (*) on the giant-part CLIQUE witness: DNFs as unions of sunflowers with petals
   sharing vertices and coupled cores (Section 43 residual), with count-threshold replacements and per-critical-pair
   error C(s)/n; then depth-3 / general circuits via Lemma GATE; in parallel, the matroid-side analogue (ChatGPT
   round-25 scalar sprinkling approximation lemma). Next pequalnp recheck in round 1194.
62. CLOSED round 1204 (R282-R286 on SPW; F166, F167: label revealing blocks SPW beyond counts, exact form C1201; new witness candidate VTW with typical endpoints, circulant hosts up to k = 8). Was: ACTIVE from round 1195 (budget 10 rounds, 1195-1204): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   C1179 on the sparse-part witness SPW (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 46-53): every small monotone
   circuit has its critical pairs covered, up to C(s)/n, by wide / count primitives; equivalently, critical gates are
   wide on most critical samples (the averaged form of the ChatGPT round-25 scalar sprinkling approximation lemma).
   Also Conjecture DC (dense cores) and second-order local tests on SPW. Next pequalnp recheck in round 1204.
63. CLOSED round 1214 (VTW with selected cyclotomic hosts p = 61, 89, 97, 109, 233; F168; R287; conditional Theorem CT63: (H1) host family plus (H2) C1179 on VTW imply milestone B). Was: ACTIVE from round 1205 (budget 10 rounds, 1205-1214): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   the vertex-transitive witness VTW (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 61-63): C1202 (a family of
   vertex-transitive K_k-saturated hosts with k growing and non-elevated rooted statistics of polynomial cost, e.g.
   algebraic Cayley graphs), transfer of R277-R286 to VTW (now without label revealing), and C1179 on VTW. Next
   pequalnp recheck in round 1214.
64. CLOSED in round 1224 (budget 10 rounds, 1215-1224; summary: Section 83 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R287-R294, F168-F171, audits 73-75; single-pair blow-up witnesses closed by Lemma BT + auditor Proposition TT): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   (H2) of Theorem CT63 = C1179 on the vertex-transitive witness VTW: every small monotone circuit has its critical pairs
   covered, up to C(s)/n, by count thresholds of patterns of size O(log n) (the circuit-to-count reduction), the CLIQUE
   analogue of the ChatGPT round-25 scalar sprinkling approximation lemma; both witnesses are now algebraic and
   homogeneous. Start with depth-2/3 circuits on VTW and with the grouping issue (large-lambda DNFs). Next pequalnp
   recheck in round 1224.

65. CLOSED in round 1234 (budget 10 rounds, 1225-1234; summary: Section 94 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R295-R300, F172, C1225 withdrawn, C1228, C1229, (SPR), audit 76): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   planted-clique witnesses for milestone B. Since a single planted pair cannot carry a K_k in the regime k = Theta(log n)
   (Lemma BT, R294, with auditor Proposition TT), use the Razborov / Rossman distributions X = G(n, p) versus
   Y = G(n, p) + planted K_k and formulate the B-target as a bound on the advantage of every monotone circuit of size
   n^O(1) restricted to negation-limited compositions (Markov / Amano-Maruoka decomposition into monotone slices), with
   the ChatGPT round-25 scalar sprinkling approximation lemma as premise. First rounds: (i) state the planted-clique
   B-target precisely (advantage per slice) and the conditional theorem it implies; (ii) transfer the grouped-count lemmas
   R288 / R293 to the planted-clique measure (orbital structure = symmetric group); (iii) check the known obstructions
   (twins F170 do not exist in G(n, p); elevation F171: the planted clique's vertices have elevated degree, quantify).
   Next pequalnp recheck in round 1234.

66. CLOSED in round 1244 (budget 10 rounds, 1235-1244; summary: Section 104 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R301-R307, F173-F175, C1243', audits 77-78): JOINT with the ChatGPT line (ChatGPT results taken as correct):
   (SPR) in marginal form: for every monotone m of polynomial size and p in the window,
   Pr[m(G(n, p') + E(K)) = 1] <= Pr[m(G(n, p + delta)) = 1] + tau/N with delta N = (log N)^(O(1)) small enough that
   delta/Delta <= tau/N fails only by polylog (precise budget to be fixed in round 1235: Lemma RDOM needs delta/Delta <= tau/N,
   i.e. delta N <= tau Delta, while the degree computation r1234 needs delta N of order k^3 sqrt(log n)/sqrt(n), compatible
   only asymptotically). First rounds: (i) prove (SPR) for monotone DNFs of constant width via missing-set / peeling
   arguments (R297 adapted to structured versus random sprinkling); (ii) identify the class of monotone functions for
   which the planted clique beats random sprinkling at second order (degree-type) and bound it; (iii) relate (SPR) to the
   ChatGPT round-25 scalar sprinkling approximation lemma (premise). Next pequalnp recheck in round 1244.

67. CLOSED in round 1254 (budget 10 rounds, 1245-1254; summary: Section 114 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R308-R315, F176-F180, open C1252). Was: ACTIVE from round 1245 (budget 10 rounds, 1245-1254): Conjecture C1243' (second-derivative sharp-threshold inequality for
   monotone functions: |phi''(q)| q(1-q) <= C phi'(q) sqrt(M (1 + log^+(1/phi'(q))))), as a self-contained analytic problem with
   direct bearing (it gives single-star (SPR), R307), together with the multi-vertex extension (measure change MC' of R304).
   First rounds: (i) prove C1243' or find a counterexample beyond M = 6 (random and structured monotone functions for M up to
   30: thresholds of weighted sums, compositions, tribes, recursive majority); (ii) attempt a proof via phi'' = sum_{i != j}
   E[D_i D_j g], the 0/1 functions D_i g and level-2 inequalities (Talagrand-type L1-L2 bounds, hypercontractivity);
   (iii) state the two-star (multi-vertex) analogue of Lemma STAR. JOINT with the ChatGPT line. Next pequalnp recheck in
   round 1254.

68. CLOSED in round 1264 (budget 10 rounds, 1255-1264; summary: Section 124 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R316-R325, conditional Theorem CT68, F181, audits 80-81). Was: ACTIVE from round 1255 (budget 10 rounds, 1255-1264): Conjecture C1252 (high U-layers of polynomial-size monotone circuits
   on the density-matched planted clique, kappa <= C log n, constant p'), the only open analytic core of (SPR) at milestone-B
   scale after item 67 (low layers R311 / R312 for all monotone g; clique-indicator DNFs R314). JOINT with the ChatGPT line
   (ChatGPT results taken as correct). F180: the standard approximation method fails at constant density (clique-indicator
   AND step errs on dense planted graphs; monomial approximators cannot balance robust-sunflower size against truncation).
   First rounds: (i) an approximator class closed under AND on dense planted laws (e.g. clique indicators with a random cross
   pattern, or 'cores plus sprinkled edges'), with errors measured relative to the allowance tau (1 + Delta I) rather than
   absolutely; (ii) a direct high-layer bound for monotone formulas / read-once structures and for depth-2 / depth-3 monotone
   circuits of polynomial size (via R314 and its CNF dual); (iii) the reverse direction of (SPR) and the low part of the
   missing-set grouping (relative); (iv) test whether milestone B can be routed through a slice statement that allows
   quasi-polynomial L (monomial approximators with L = n^(O(log log n)) satisfy the high-part bound of R314 with v_0 = O(log log n)).
   Next pequalnp recheck in round 1264.

69. CLOSED in round 1274 (budget 10 rounds, 1265-1274; summary: Section 134 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R326-R334, F182-F184, audits 82). Was: ACTIVE from round 1265 (budget 10 rounds, 1265-1274): hypothesis (H2) of Theorem CT68 (R325): the repair-union bound (*') for
   polynomial-size monotone circuits. JOINT with the ChatGPT line (ChatGPT results taken as correct). First rounds: (i) C1263 for DNFs
   (K-first decoupling R323: Janson for Pr(D_omega = 0) against the active-term union, bounded term support first); (ii) the union form
   for CNFs (R317 branching applied to unions) and OR-of-CNFs / AND-of-DNFs (depth 3); (iii) a semi-localized extension of R324 (circuits
   whose relevant vertex set is large but whose repairs concentrate on n^(1 - eps) vertices with high probability); (iv) whether (H2) for
   general depth can be reduced to depth 3 by a restriction / switching argument that preserves the planted law. Next pequalnp recheck in
   round 1274.

70. CLOSED in round 1284 (budget 10 rounds, 1275-1284; summary: Section 144 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R335-R341, F185-F188, audit 83). Was: ACTIVE from round 1275 (budget 10 rounds, 1275-1284): (H2) beyond bounded-support DNFs, jointly with the ChatGPT line (ChatGPT
   results taken as correct). (i) The s-dependence: make the constants of R329 / R332 polynomial (not exponential) in the support s, or
   find a counterexample DNF of support O(log n) and polynomial size violating (*'); (ii) moderate-degree heavy pairs (C1272) via multi-scale
   thresholds; (iii) CNFs and depth-3 circuits in the minimal-repair form (R317 branching, R321 / ULR'); (iv) a first look at hypothesis (S)
   (slice sizes in R295), untouched for many items. Next pequalnp recheck in round 1284.

71. CLOSED in round 1294 (budget 10 rounds, 1285-1294; summary: Section 154 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R342-R349, F189). Was: ACTIVE from round 1285 (budget 10 rounds, 1285-1294): the signed tail C1282 of the vertex-moment expansion, jointly with the ChatGPT
   line (ChatGPT results taken as correct). Repair-event (absolute-value) tail conditions are false in general at kappa = Theta(log n)
   (F187, F188). (i) The cancellation mechanism for degree-type functions (computation r1284: max degree, v_0 = 5, signed tail
   consistent with 0 while the absolute tail is about 800 / N at n = 100): state and prove it for functions of the form
   OR_x [deg_U-type statistic at x >= r_x]; (ii) whether kappa can be taken O(1) in the planting (small planted structure plus
   amplification) so that the repair-event condition (H2') becomes usable; (iii) a signed tail for DNFs that does not go through the repair
   event (consistency check with ENC'); (iv) monotone circuits as sums of 'degree-type' and 'local' parts. Next pequalnp recheck in round 1294.

72. CLOSED in round 1304 (budget 10 rounds, 1295-1304; summary: Section 164 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R350-R357, F190). Was: ACTIVE from round 1295 (budget 10 rounds, 1295-1304): general monotone gates and the signed tail, jointly with the ChatGPT line
   (ChatGPT results taken as correct). (i) C1285: define a count statistic for a general monotone gate restricted to subsets of K (e.g.
   via the number of minimal repairs or pivotal pairs of the gate inside K) and test whether R342-R349 apply to it; (ii) C1290:
   finite-difference smoothness of the threshold law for degree and subgraph-count gates (local limit theorems with derivative bounds);
   (iii) the non-geometric and many-critical-vertex terms (C1284) via Lemma DIFF; (iv) a check that the (H1) layers and the signed tail
   fit together in Theorem CT68's structure without double counting. Next pequalnp recheck in round 1304.

73. CLOSED in round 1314 (budget 10 rounds, 1305-1314; summary: Sections 173-174 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R358-R363, F191, audit 88). Was: ACTIVE from round 1305 (budget 10 rounds, 1305-1314): beyond binomial threshold laws, jointly with the ChatGPT line (ChatGPT results
   taken as correct). (i) Subgraph-count thresholds (triangles, K4): derivative local limit bounds for the count law (Gilmer-Kopparty 2016,
   Berkowitz 2018 give values; finite differences are needed) and the extension of Proposition DEG-EDGE via Lemma DIFF-Phi with t = 3, 4;
   (ii) the structure of general gates (C1285 / C1291 / C1293): what count statistic a general monotone gate restricted to subsets of K
   thresholds, with the sorting-network case (R357) as the model; (iii) consistency of CT68' with the signed-tail results (no double
   counting of the layers handled by (H1)). Next pequalnp recheck in round 1314.

74. CLOSED in round 1324 (budget 10 rounds, 1315-1324; summary: Sections 183-184 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R364-R367, F192-F194). Was: ACTIVE from round 1315 (budget 10 rounds, 1315-1324): the structure of general gates (main target), jointly with the ChatGPT line
   (ChatGPT results taken as correct). (i) C1293: for a polynomial-size monotone circuit at a typical (W, K), describe U -> g(W + E(U)) on
   subsets of K: is it a bounded Boolean combination of thresholds of count statistics with smooth laws plus rarely-active local parts?
   Start from explicit families (sorting networks done; monotone formulas of depth 2-3 over degree / subgraph thresholds; the Razborov-type
   clique approximators) and look for a gate type that escapes; (ii) BAL for correlated statistics (G2, G4); (iii) the window C1300 if a
   short argument is found. Next pequalnp recheck in round 1324.

75. CLOSED in round 1334 (budget 10 rounds, 1325-1334; summary: Sections 193-194 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R368-R377, F195-F196, audit 91). Was: ACTIVE from round 1325 (budget 10 rounds, 1325-1334): the inductive step of C1306 (mean-field count-threshold approximation), jointly with
   the ChatGPT line (ChatGPT results taken as correct). (i) One gate: AND / OR of two count-threshold combinations approximated by a
   count-threshold combination at per-gate error N^(-c-1) under both laws; (ii) the intermediate regime (few gates per pattern, several
   active thresholds) by MDIFF, with computations at larger n; (iii) consistency checks against further monotone tests (spectral-type
   monotone statistics, e.g. thresholds of the number of closed walks). Next pequalnp recheck in round 1334.
76. CLOSED in round 1344 (budget 10 rounds, 1335-1344; summary: Sections 204-205 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R378-R386, F197-F199). Was: ACTIVE from round 1335 (budget 10 rounds, 1335-1344): the clique-size profile scale C1310 by threshold-width methods, jointly with
   the ChatGPT line (ChatGPT results taken as correct). (i) Formulate the clique-size variable as a monotone path in the edge lattice
   (nested planted cliques V_0 < V_1 < ... along a uniformly random vertex order) and transfer the Friedgut-Kalai / Bourgain / Hatami
   width bounds from the p-variable to the clique-size variable; (ii) the constant-clique bound a(v_0 - 1) - a(0) <= polylog (1 + Delta I)/N
   for general polynomial-size monotone circuits ((H1)-type); (iii) consistency checks of C1310 on further circuit families (sorting-network
   thresholds of local statistics, two-level circuits at larger n with higher differences resolved). Next pequalnp recheck in round 1344.
77. CLOSED in round 1354 (budget 10 rounds, 1345-1354; summary: Sections 214-215 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R387-R396, F200-F202, C1314-C1316). Was: ACTIVE from round 1345 (budget 10 rounds, 1345-1354): the top-window conjecture C1313 (equivalently C1252 at the B' scale) by
   approximation-method counting, jointly with the ChatGPT line (ChatGPT results taken as correct). (i) State what approximation error
   suffices on the top window: bound the window mass of m - A by error probabilities of m and A under the planted laws at planted sizes
   k - C log log n..k only, and compare with the per-gate errors exp(-Omega(l)) of the approximation method at l of order log n;
   (ii) extend CID (R314) from DNFs of clique indicators to Razborov / Alon-Boppana / Rossman approximators (ORs of clique indicators
   with sunflower-plucking error terms), bounding their window mass; (iii) consistency checks on explicit circuits (sorting-network
   thresholds composed with clique indicators). Next pequalnp recheck in round 1354.
78. CLOSED in round 1364 (budget 10 rounds, 1355-1364; summary: Sections 224-225 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R397-R406, F203-F207, C1317-C1319). Was: ACTIVE from round 1355 (budget 10 rounds, 1355-1364): reconsider the planted distribution of the slice-lemma route, jointly with the
   ChatGPT line (ChatGPT results taken as correct). Items 75-77 returned to the round-1252 obstacle (precision-1/N average-case monotone
   clique hardness at constant density; R396). (i) Formalize what a planted distribution must satisfy for R295/R337: constant-advantage
   separation by an NP function, per-slice advantage tau/N for polynomial-size monotone circuits; (ii) test alternatives: sparse planted
   cliques at the K_k threshold density (where approximators work, Rossman's regime), planted dense subgraphs, distributions where the
   slice target needs only constant precision; (iii) revisit Lemma EW / F172 (planted cliques limited to milestone B'); (iv) literature
   check of negation-limited lower bounds (Amano-Maruoka; Blais-Canonne-Oliveira-Servedio-Tan; Rossman) for the precision their
   reductions actually need. Next pequalnp recheck in round 1364.

79. CLOSED in round 1374 (budget 10 rounds, 1365-1374; summary: Sections 234-235 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R407-R416, F208-F212, C1319', C1320/C1320' false, C1321'). Was: ACTIVE from round 1365 (budget 10 rounds, 1365-1374): jointly with the ChatGPT line (ChatGPT results taken as correct). Thread A (main): quasi-sunflower error analysis of Rossman's threshold-density theorem with growing k, with explicit k-dependence of every error term, i.e. C1317 in the one-sided (dominated) regime at precision (log n)^(-C), C > 1/6. Thread B: C1319, degree-corrected planted laws: floors of codegree and local triangle statistics, and whether some moment-matched planting has floor N^(-1+o(1)). Thread C (one round): recheck C1313 against the min-degree statistic at the normalisation of Section 202. The C1318 check requested at item opening is already settled by TWODIR (R406, round 1364). Closing round 1374: summary section, pequalnp recheck, item 80 proposal.

80. CLOSED in round 1384 (budget 10 rounds, 1375-1384; summary: Sections 244-245 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R416-R427, F213-F217, C1322/C1323 refuted or ill-posed, C1322', C1323' open). Was: ACTIVE from round 1375 (budget 10 rounds, 1375-1384): jointly with the ChatGPT line (ChatGPT results taken as correct). C1321' in Shapley form: for monotone circuits with approximators at threshold density (dominated law Y = G(n,p) + K_k, p = n^(-2/(k-1))), bound the sum over gates of the absolute Shapley charges of the approximation errors (R414-R416). Plan: (a) exact formulas for Shapley charges on OR-of-AND and AND-of-OR shapes, sign analysis (when are all charges nonnegative); (b) depth-3 and read-once-layer circuits, numerically at small n; (c) a structural bound for read-once circuits in terms of HARRIS-type input advantages; (d) search for a counterexample circuit where the absolute Shapley sum greatly exceeds the total; (e) relation to the matched-law obstacle C1313/C1314. Reason for the choice: the only route to C1317 not closed by item 79, testable now, and the threshold-density analogue of the main-chain obstacle. Closing round 1384: summary section, pequalnp recheck, item 81 proposal.

81. CLOSED in round 1394 (budget 10 rounds, 1385-1394; summary: Sections 254-255 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R428-R437, F218-F220, C1324-C1328). Was: ACTIVE from round 1385 (budget 10 rounds, 1385-1394): jointly with the ChatGPT line (ChatGPT results taken as correct). Direct bounds on the advantage of structured approximator families under the dominated law Y = G(n,p) + K_k at threshold density: extend HARRIS (R402, independent clique terms: adv <= max g/e) and HARRIS-S (R403, one sunflower) to (a) families with bounded pairwise vertex overlap t, (b) unions of several sunflowers, (c) AND-of-OR gates built from such families, with explicit dependence on n, k, l, t and the number of terms; test numerically at small n and in exact arithmetic for product approximations; target: adv <= C rho(l) polylog for every family of clique indicators of size <= l <= 3k/4 (C1324). Reason: items 79-80 reduced C1317 to bounding such totals, the base cases are proved, and coupling tools cannot reach the matched law (R427). Closing round 1394: summary section, pequalnp recheck, item 82 proposal.

82. CLOSED in round 1404 (budget 10 rounds, 1395-1404; summary: Section 265 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R438-R447, F221-F224, C1329-C1333; audit run 101). Was: ACTIVE from round 1395 (budget 10 rounds, 1395-1404): jointly with the ChatGPT line (ChatGPT results taken as correct). Pivotal-set counting (PIV, R437) as the common tool for C1317 at threshold density under the dominated law: (a) C1328 (hence C1327, C1324): bound the expected number of pivotal a-sets of plucked families with many kernels, using that a non-robust kernel limits how many completions can be pivotal; (b) the AND-gate side: express the per-gate differential charges (items 79-80, WCOUP) as pivotal counts of error events and bound the substitution loss by sets pivotal for a gate but not for the output; (c) numerical checks at n = 60-200 and asymptotic estimates at threshold density. Reason: PIV is exact up to a union bound, contains HARRIS and GATE, was within 2x of the truth where tested, and applies to both halves of C1317. Closing round 1404: summary section, pequalnp recheck, item 83 proposal.
83. CLOSED in round 1414 (budget 10 rounds, 1405-1414; summary: Section 275 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R448-R457, F225, F226, C1334-C1341; audit run 102). Was: ACTIVE from round 1405 (budget 10 rounds, 1405-1414): jointly with the ChatGPT line (ChatGPT results taken as correct). Test and attack C1333 on genuinely small approximated circuits: (a) build small monotone circuits for k-clique detection that are not the trivial circuit (random-restriction or greedy-shared constructions with S << C(n,k), and partial circuits that are correct with probability bounded away from 1 at threshold density), apply the approximation step (discard unions of size > l), and measure the two-sided output-pivotal switching mass by set size a against S^2 n^(-c a) at n = 16-40; (b) prove C1333 for depth-2 and depth-3 approximated circuits, using PAIR/MIX (R438/R439) and the audited two-sided COVER (R443, audit run 101); (c) replace the open-gap CAP (R444) by an Efron-Stein type per-gate estimate as suggested by audit run 101. Reason: item 82 showed that per-gate capacity (F222, heuristic), global distinct counting (F223) and output-pivotality alone (F224) give no superpolynomial bound; circuit size can enter only through the approximation step, which C1333 isolates. Closing round 1414: summary section, pequalnp recheck, item 84 proposal.
84. CLOSED in round 1424 (budget 10 rounds, 1415-1424; summary: Section 285 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R458-R467, F227-F230, C1342-C1349; audit run 103). Was: ACTIVE from round 1415 (budget 10 rounds, 1415-1424): jointly with the ChatGPT line (ChatGPT results taken as correct). The leaf-level pivotal expansion C1341: adv <= sum_t (rho* gamma)^t E[N_t], N_t = number of t-sets of leaves jointly but not singly pivotal in X. (a) Bound the t = 1 term without disjoint supports (gamma_INF of R456) and bound the certificate size w for approximated circuits; (b) for 2 <= t <= l/2, bound E[N_t] by circuit size S (each jointly pivotal t-set must be completed inside one gate's switching set; count via R450 repaired: minimal on-switching sets are unions of M(T_i) over off inputs); (c) for t > l/2 connect to the Razborov-type capacity L^2 [k]_(l+1)/[n]_(l+1) (R450 (iv) as repaired by audit run 102); (d) numerical checks of E[N_t] in layered circuits at n = 24-40. Use Janson (not Harris) wherever a sum of gate probabilities is bounded by beta (audit run 102). Reason: item 83 reduced the small-switch side to the depth-free Lemma INF; the expansion over t is the remaining single statement. Closing round 1424: summary section, pequalnp recheck, item 85 proposal.
85. CLOSED in round 1434 (budget 10 rounds, 1425-1434; summary: Section 295 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R468-R477, F231, F232, C1349-C1356; audits runs 104-105). Was: ACTIVE from round 1425 (budget 10 rounds, 1425-1434): jointly with the ChatGPT line (ChatGPT results taken as correct). The constant-share Razborov statement C1349 on canonical certificate trees: (a) analyse the first discarded union on the tree of a missed forced-overlap switch (two input terms T_1, T_2 with |T_1 cup T_2| > l): bound the probability that both are present in X up to edges inside a set of at most l vertices of K (the small-error mechanism of R465 (ii), F230) by a second-moment/Janson argument, and show that its share among missed forced-overlap switches is at most 1 - c; (b) test at larger n (32-64) with exact detectors (chain, balanced, cover, drop3) and approximation parameters L2 up to k - 1, using sparse sampling of k-sets; (c) bound the local false-positive rate of the true circuit needed in R466 or isolate it as a separate hypothesis on the distinguisher; (d) combine with R464 (Razborov part, repaired TWO-OFF, Erdős-Rado plucking) into a conditional statement S >= n^(0.44 k - o(k)) at k = ln n. Use Janson, not Harris, for any sum of gate probabilities bounded by beta (audit run 102); use the repaired KILL (audit run 103): adv <= (1 - beta)((1 + rho*)^W - 1). Closing round 1434: summary section, pequalnp recheck, item 86 proposal.
86. CLOSED in round 1444 (budget 10 rounds, 1435-1444; summary: Section 305 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R478-R487, F233-F236). Was: ACTIVE from round 1435 (budget 10 rounds, 1435-1444): jointly with the ChatGPT line (ChatGPT results taken as correct). The two remaining inputs of the conditional chain R477: (a) C1356, the null-side negative-error rates q_g = P[D_g(X) = 1] summed over the E(K)-certificate T(K): exact computations for the chain, balanced and drop3 detectors under their approximations (with plucking after every gate, as repaired by audit run 105), and an attempt to bound E_K[sum q_g] by the circuit's null firing probability and its size; (b) the pricing of positive plucking errors (audit run 105: with Erdős-Rado plucking the chain gives only S >= n^(c sqrt(k))): quantify the positive-error budget on X, test robust-sunflower-type term bounds (C1329 type) numerically for approximator families at threshold density, and state the exponent obtainable in each case; (c) record audits of Sections 286 onward when they arrive. Use Janson, not Harris, for sums of gate probabilities bounded by beta; use the repaired KILL; pluck after AND gates too. Closing round 1444: summary section, pequalnp recheck, item 87 proposal.
87. CLOSED in round 1454 (budget 10 rounds, 1445-1454; summary: Section 315 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R487-R497, F237-F241, C1364-C1371). Was: ACTIVE from round 1445 (budget 10 rounds, 1445-1454): jointly with the ChatGPT line (ChatGPT results taken as correct). Slice barrier analysis (R486, R487): null = uniform G(n,m), planted = uniform G(n,m) containing a planted k-clique; monotone circuits obtained from general circuits by the slice construction (threshold literals). (a) C1364: price mixed certificates (clique piece inside E(K) plus required non-edges outside E(K)) and test whether a modified cut inequality survives; (b) transfer the random-graph estimates R472-R482 (shapes, N*, R*, Delta/mu) to G(n,m); (c) compute, for small n, the null and planted probabilities of small mixed-certificate gates exactly; (d) record audits when they arrive. Use Janson, not Harris; repaired KILL; pluck after every gate. Closing round 1454: summary section, pequalnp recheck, item 88 proposal.
88. CLOSED in round 1464 (budget 10 rounds, 1455-1464; summary: Section 325 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R498-R507, F242-F243, C1372-C1380). Was: ACTIVE from round 1455 (budget 10 rounds, 1455-1464): jointly with the ChatGPT line (ChatGPT results taken as correct). Low-degree GF(2) polynomials versus the planted slice at k = Theta(log n), p = e^(-2) (C1372): (a) exact correlations of degree 1-3 GF(2) polynomials with the planted/null distinguisher at small n; (b) the role of the slice (edge-count parity is degree 1); (c) a character-sum bound for E_Y[(-1)^P] - E_X[(-1)^P] in terms of clique structure, reusing R472-R482 and R488-R489; (d) the triangle count mod 2 as a degree-3 test; goal: a correlation bound that via Razborov-Smolensky gives super-polynomial AC0[parity] lower bounds for planted clique. Closing round 1464: summary section, pequalnp recheck, item 89 proposal.
   Round 1455 redirect of item 88: at k = Theta(log n) the clique-count parity has GF(2) degree C(k,2) and advantage about 1 (R498, F242); rounds 1456-1464 work on C1373 (k = n^delta, degree up to n^(c delta)).
89. CLOSED in round 1474 (budget 10 rounds, 1465-1474; summary: Section 335 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R508-R517, C1381-C1387; audit run 110). Was: ACTIVE from round 1465 (budget 10 rounds, 1465-1474): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove C1377 in general (E_S[2^(-rank(A_S)/2)] <= (1-q^2/2)^(rank(A)/2) for alternating GF(2) matrices and q-random S): pivot rules, nullity theorem for nonsingular A, or interpolation between small q (R507) and q = 1; (b) first cubic step toward C1373 (C1380): bias bounds for GF(2) cubic forms under p-biased and planted measures at k = n^delta via one derivative to quadratic forms. Closing round 1474: summary section, pequalnp recheck, item 90 proposal.
90. CLOSED in round 1484 (budget 10 rounds, 1475-1484; summary: Section 345 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R518-R527, F245-F246, C1388-C1392; audit run 111). Was: ACTIVE from round 1475 (budget 10 rounds, 1475-1484): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove C1387 (Hall condition for the min-degree pivot between bad sets and surplus slots), via a symplectic characterization of bad sets and a counting or exchange argument, and check the induction along all Schur complements; this completes the quadratic case of C1373 (with R506). (b) C1386 for cubic polynomials: apply the biased van der Corput identity (R511 (ii)) to (-1)^P G_P and reduce the self-correlation to derivative ranks. Closing round 1484: summary section, pequalnp recheck, item 91 proposal.
91. CLOSED in round 1494 (budget 10 rounds, 1485-1494; summary: Section 356 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R528-R537, F247-F253, C1393-C1397; audit run 112). Was: ACTIVE from round 1485 (budget 10 rounds, 1485-1494): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove C1392 (the recursion averaged uniformly over the edges of A) by double counting over pairs (subset S, edge uv), using the local rank facts R503 (ii) and the descriptions R518-R520; (b) if (a) succeeds, assemble the complete proof of C1376 and of the quadratic case of C1373 (R501, R506 as repaired by audit run 111); (c) otherwise continue C1391 (cubic self-correlation). Closing round 1494: summary section, pequalnp recheck, item 92 proposal.
92. CLOSED in round 1504 (budget 10 rounds, 1495-1504; summary: Section 367 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R538-R547, F254-F263, main result R544 MIXED-PIVOT proving C1382, C1377, C1376 and R545 QUAD-THM; open C1402-C1404). Was: ACTIVE from round 1495 (budget 10 rounds, 1495-1504): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove C1394 at j = 1: split P1(1, m) into star, complete bipartite and tripartite images (J1-FORM) and find an explicit injection for the classes |N_W(u)| = 1, in particular (1,1,0) and (1,2,1) (R537); (b) run an exhaustive N = 8 check of C1394 in background chunks over the 2^28 graphs; (c) if (a) succeeds, lift to j >= 2 via DROP-OMEGA (R534) and the extended family C1397; otherwise return to the cubic side C1391. Closing round 1504: summary section, pequalnp recheck, item 93 proposal.
93. CLOSED in round 1514 (budget 10 rounds, 1505-1514; summary: Section 378 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R548-R557, F264-F272; main results: Deletion Lemma, ONE-MONOMIAL, FIBRE reduction, C1409 for nu <= 2 (R557); domination route refuted). Was: ACTIVE from round 1505 (budget 10 rounds, 1505-1514): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove C1404 (cubic on-D branch: X_T given that the pivot monomial is sampled dominates 1 + Bin(nu - 1, s^3) for s <= 1/2), which by R547 gives C1403 and C1402, i.e. |E_p[(-1)^C]|^2 <= (1 - s^3/2)^nu for cubic forms (s = 2p(1 - p)); (b) the planted side for cubics: combine R513 ACTIVATION, R514 RESPONSE and R526 SELF-VDC with (a) to bound the planted advantage of cubic forms at k = n^delta; (c) target the cubic case of C1373. Closing round 1514: summary section, pequalnp recheck, item 94 proposal.
94. CLOSED in round 1524 (budget 10 rounds, 1515-1524; summary: Section 389 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R558-R567, F273-F274; main results R562 TRI-UNCOND and R564 (cubic case of C1373 reduced to the structure statement C1415)). Was: ACTIVE from round 1515 (budget 10 rounds, 1515-1524): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) A charging argument for C1409 (E_T[2^(-X_T)] <= (1 - s^3/2)^nu) for general nu, using off-D surplus and guided by the nu = 2 exhaustive data (R556, R557); (b) the planted side for cubics: combine R514 RESPONSE and R526 SELF-VDC with R544 (applied to the quadratic derivatives D_h P) to bound the planted advantage; (c) assemble the cubic case of C1373 for cubics with bounded nu as a first unconditional cubic result. Closing round 1524: summary section, pequalnp recheck, item 95 proposal.
95. CLOSED in round 1534 (budget 10 rounds, 1525-1534; summary: Section 399 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R568-R577, F275-F281, C1416-C1420; main results R573 (bounded r3 handled, reduction to a restriction statement), R574 SPARSE-VDC, R575 TRI-QUAD (triangle parity adv exp(-Omega(n^2))); write-up proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md). Was: ACTIVE from round 1525 (budget 10 rounds, 1525-1534): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove C1415 (link-graph dichotomy) or a weaker structure theorem sufficient for the cubic case of C1373; (b) extend R564 to degree d by iterated biased van der Corput (|bias Q|^(2^(d-1)) bounded through supports of the (d-2)-fold derivative matrices), aiming at the degree n^(c delta) required by C1373; (c) audit readiness: a self-contained write-up of QUAD-THM (R545) and TRI-UNCOND (R562) with all dependencies. Closing round 1534: summary section, pequalnp recheck, item 96 proposal.
96. CLOSED in round 1544 (budget 10 rounds, 1535-1544; summary: Section 409 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R578-R587, F282-F288, C1421-C1429; main results K4-PLANE, KS-GROW (clique family to degree Theta((log n)^2)), JOIN-PATTERN, MM-WITNESS, AVG-DELETION, SPLIT-PIVOT; cubic case reduced to C1429). Was: ACTIVE from round 1535 (budget 10 rounds, 1535-1544): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1420 for s = 4: a rigorous exp(-c n^2) bound for the SPARSE-VDC functional of the 4-clique parity via a random-matrix rank argument on the DET-ENTRY matrix (kernel second moment, or row exposure with conditioning on shared coordinates as in TRI-QUAD, restricted to a configuration where cross terms are controlled); (b) C1418, a sparse U^3-type inverse statement for cubics (rho_3(P) >= eta implies bounded r3), starting from the cases with a product configuration (C1419) and from STS; (c) a precise definition of product-configuration witnesses and a proof that every cubic either has one of size Omega(N) or has bounded r3 (C1419); (d) keep the write-up current. Next pequalnp recheck in round 1544.
97. CLOSED in round 1554 (budget 10 rounds, 1545-1554; summary: Section 419 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R588-R597, F289-F294, C1430-C1437; main results BIAS-COMPARE and INVERSE-COMPARE, C1429-FULL, DIRECT-NULL, PIVOT-SUM, GENERAL-PIVOT, PIVOT-BIAS, PIVOT-KL-TRI, RAINBOW; cubic case reduced to one inheritance core). Was: ACTIVE from round 1545 (budget 10 rounds, 1545-1554): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1429 in the simplest nontrivial setting (directions of bias rho, T = all coordinates): adapt a proof of the F2 U^3 inverse theorem or find a direct argument for cubics (biased Gowers-Cauchy-Schwarz, symplectic and quadratic Fourier steps); (b) the planted version of SPLIT-PIVOT written out (directions and rows avoiding E(K)); (c) C1420 (exponent 2 for the 4-clique parity) via quartic conditioning (C1422); (d) write-up maintenance. Next pequalnp recheck in round 1554.
98. CLOSED in round 1564 (budget 10 rounds, 1555-1564; summary: Section 429 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R598-R607, F295-F304, C1438-C1443; main results SPARSE-CUBIC (R599), INDUCED-MATCHING (R600), RANDOM-DENSE (R601), CONV-CUBIC (R602), INDUCED-DELETION (R603), PRIVATE-PAIR-RANK and RANK-SPAN (R604), CYCLE-FLAT (R605), FLAT-LINEAR and FLAT-LEVEL (R606, R607); C1439 refuted; cubic case reduced to the three-way split C1440/C1441; C1420 (s = 4) reduced to C1442/C1443). Was: ACTIVE from round 1555 (budget 10 rounds, 1555-1564): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Prove the inheritance core (null half of C1417 / C1436 / C1437) for a substantial class beyond pivot sums, e.g. cubics whose pivot slices have bounded pairwise overlap, generalizing PIVOT-SUM through WEIGHT-AVERAGE and PIVOT-BIAS; (b) systematic search for a counterexample to C1437 on small exhaustive and structured cubics, with F-entries for every failed candidate family; (c) C1420/C1422 (exponent 2 for the 4-clique parity); (d) write-up maintenance. Next pequalnp recheck in round 1564.
99. CLOSED in round 1574 (budget 10 rounds, 1565-1574; summary: Section 439 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R608-R617, F305-F314, C1444-C1451; main results LIVE-PIVOT (R608), TRACE-CUBIC and CODE-CUBIC (R609, R610; explicit dense cubics with bias exp(-c N), null and planted), ROW-BLOCK (R611), EXP-MOMENT (R612), COLUMN-FACTORIZATION (R613), HYPERCUBE and DIAG-PIVOT (R614), planted robustness (R615); C1442 reduced through C1448 and C1449 to the one-column statement C1451). Was: ACTIVE from round 1565 (budget 10 rounds, 1565-1574): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1442 via C1443: block non-degeneracy in the matching pivot of R607, using the B x C bits of U and the off-diagonal blocks, or a second-moment / counting bound on the number of U with rank F < c m^2; (b) C1441 for a deterministic class beyond random cubics (sums of random cubics on overlapping blocks, cubics with random-like links on a random U); (c) planted versions of R603-R607 (planted loss C(k,2) for matchings and private pairs, rectangles meeting the planted clique for CYCLE-FLAT); (d) write-up: WRITEUP_LOWDEG_PLANTED_CLAUDE Section 12. pequalnp recheck in round 1574.
100. CLOSED in round 1584 (budget 10 rounds, 1575-1584; summary: Section 449 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R618-R626, F315-F324, C1452-C1459; main results MASKED-RANDOM-RANK and G_L-Markov (R618), PATTERN-DENSE (R619), BILINEAR-LIGHT (R620; with R605-R619 the 4-clique parity has bias exp(-c n^2) for every fixed p, null and planted, pending audit), FIVE-FLAT (R621), AFFINE-EXP-MOMENT and CROSS-SUPPORT (R622), RESTRICTED-ARANK and PRODUCT-CUBIC (R623), DIAGONAL-EXACT (R624), BLOCK-ARANK (R626); cubic case of C1373 reduced to C1458/C1459). Was: ACTIVE from round 1575 (budget 10 rounds, 1575-1584): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) Finish C1442: prove C1451 (one-column rank, using the randomness of G_L inside the selected blocks or a second-moment kernel bound) and count the exceptional Lambda of C1449 (sparse and low-rank Lambda, F309), giving C1420 for s = 4 at exponent n^2, null and planted; (b) C1440/C1441 for general cubics with the rank-metric tools (RANK-SPAN, HYPERCUBE, CODE-CUBIC); (c) C1446 (robust rank-metric links beyond field multiplication); (d) write-up Section 13. pequalnp recheck in round 1584.
101. CLOSED in round 1594 (budget 10 rounds, 1585-1594; summary: Section 459 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R626-R636, F324-F332, C1459-C1465; main results the self-contained s = 4 proof (R627), the s = 5 chain and proof document (R629-R632), BIASED-ARANK (R628), DET-FORM (R633), APEX-PAIR (R634), APEX-FACTOR (R636); open C1458/C1460, C1465). Was: ACTIVE from round 1585 (budget 10 rounds, 1585-1594): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1458/C1459: inheritance of analytic rank under q-random coordinate restriction for general cubics (beyond block-disjoint, R626), e.g. via comparison with partition rank, symmetrization over overlapping slices, or induction on the number of slices; (b) C1456/C1457 for the 5-clique parity (triangular factorization tolerating apex leakage); (c) an audit-support document proofs/S4_CHAIN_CLAUDE.md: a single self-contained proof of the 4-clique parity bound listing every step (R574, R605, R612-R615, R618-R620) with hypotheses, constants and the exact small checks; (d) write-up Section 14. pequalnp recheck in round 1594.
102. CLOSED in round 1604 (budget 10 rounds, 1595-1604; summary: Section 469 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R636-R646, F333-F335, C1465-C1473; main results the 6-clique parity bound exp(-c n^2) for p in (0.08, 1/2], null (R642, R645) and planted with k <= (1 - eps) n (R646), proofs/S6_CHAIN_CLAUDE.md, RANK-CODE SELECTION (R640, R643), PLANTED-REDUCTION for all s (R646), BOOTSTRAP for the cubic inheritance (R644); open C1472 (a), C1463/C1473, C1471). Was: ACTIVE from round 1595 (budget 10 rounds, 1595-1604): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1465 and hence C1464: analytic rank of the apex tensor (rounds 1595-1598), then the dependence of K on the apex bits and the s = 6 proof; (b) C1463 general s via iterated apex factorization; (c) C1458/C1460 for the cubic case (one round per three); (d) audit support for proofs/S4_CHAIN_CLAUDE.md and proofs/S5_CHAIN_CLAUDE.md (respond to audit findings first when they appear); (e) write-up Section 15. pequalnp recheck in round 1604.
103. CLOSED in round 1614 (budget 10 rounds, 1605-1614; summary: Section 479 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R647-R656, F335-F338, C1473-C1478; main results MULTIPARTITE-FLAT (R647), the multipartite rank bounds for s = 4, 5 (R648, R650), PEELING-INDUCTION and NONDEGENERACY for every s with the claimed exp(-c_s n^2) bound at p = 1/2 for every fixed s, null and planted (R651, R652, R654, proofs/SGEN_MULTIPARTITE_CLAUDE.md), DERIVATIVE implies INHERITANCE for cubics (R653) with C1478 supported up to N = 8 (R655, R656); open C1477, C1478, C1472 (a)). Was: ACTIVE from round 1605 (budget 10 rounds, 1605-1614): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1463/C1473: s = 7 and general s by iterated apex/type factorization, starting with the decoupling of apices coupled through (4,3)-completions (F335); (b) C1472 (a): s = 6 for p <= 0.08 via finer types; (c) C1471: cubic inheritance at one q0 for forms of low analytic rank (one round per three); (d) audit support for proofs/S4_CHAIN_CLAUDE.md, S5_CHAIN_CLAUDE.md, S6_CHAIN_CLAUDE.md (answer audit findings first when they appear); (e) write-up Section 16 in round 1613. pequalnp recheck in round 1614.
104. CLOSED in round 1624 (budget 10 rounds, 1615-1624; summary: Section 489 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R657-R665, F339-F345, C1477-C1479; main results the extension of the multipartite route to every p (R657), the referee pass and repairs of SGEN (R658, R660), C1478 for single slices (R659), the split of C1478 into (I1), (I2) with (I2) proved for k = 2 and for disjoint groups (R662, R665), three generic routes to (I2) excluded (F342-F344); audit run 131 confirmed s = 4, 5, 6 and found the s >= 7 gap (F345, C1479)). Was: ACTIVE from round 1615 (budget 10 rounds, 1615-1624): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) C1477: every p in (0, 1/2] for every s in the multipartite route (S-masks as block masks private to the process vertex, R643 for selections over Bernoulli(p) variables, the PIVOT bound for biased apex bits); (b) C1478: a proof (single slices first, then an entropy or Shearer-type inequality for the bias), one round per three; (c) audit support for proofs/SGEN_MULTIPARTITE_CLAUDE.md, S4_CHAIN_CLAUDE.md, S5_CHAIN_CLAUDE.md, S6_CHAIN_CLAUDE.md (answer audit findings first when they appear); (d) C1472 (a); (e) write-up Section 17 in round 1623. pequalnp recheck in round 1624.
105. CLOSED in round 1634 (budget 10 rounds, 1625-1634; summary: Section 499 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R666-R675, F345-F349, C1479-C1481; main results the s = 7 case (R666) and the NESTED ROW PROCESS for every s (R667), both found without gap by audit run 132, so that C1420 has passed an AI audit at every written step for every fixed s; general-degree SPARSE-VDC (R668, audit run 132 no gap); explicit constants (R671); the cubic program reduced to slice-rank inheritance C1480 (R669), which holds exactly up to N = 6 (R672 to R674), with the witness routes closed (F347 to F349); DET-FORM in general degree written as proofs/DET_FORM_CLAUDE.md (R675); pequalnp unchanged at 4db4bf9 in round 1634).
106. CLOSED in round 1644 (budget 10 rounds, 1635-1644; summary: Section 509 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R675-R685, F350, C1482-C1484; main results: every dependency of C1420 through a second AI audit (runs 126 to 133; DET_FORM_CLAUDE.md, AFFINE_EXP_MOMENT_CLAUDE.md); C1458 proved by a one-mode lemma, Jensen, monotonicity and a coupling (R679, audited in run 134); cubic bias bounds (R680, audited); C1482 via U3^8 = bias(T), Samorodnitsky and Kaufman-Lovett (R681, audited, conditional); planted reduction (R682, audited) and bounded high-rank kernel via Draisma-Karam and Lampert (R683, pending audit), giving the cubic case of C1373 null and planted; end-to-end check (R684); the k-linear version of R679 (R685); pequalnp unchanged at 4db4bf9).
107. CLOSED in round 1654 (budget 10 rounds, 1645-1654; summary: Section 519 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R686-R695, F351, F352, C1485-C1490; main results: RESTRICTED-ARANK in every degree and the large-arank side of C1373 in every degree, null and planted (R686, R687; audited run 135); LINEAR-MOD (R688, audited); integer quadratics mod 4 complete (R689 to R692: third-derivative form T_Q, 0.2284 rank_F2(A) <= arank(T_Q) <= 3 rank_F2(A), degree-2 non-classical phases); mixed non-classical cubic phases, large-rank side (R693, R694); F351 (symmetric quartic: classical rank fails in degree 4), F352 (matching number is the wrong parameter); the degree-4 case reduced to C1490; pequalnp unchanged at 4db4bf9).
108. CLOSED in round 1664 (budget 10 rounds, 1655-1664; summary: Section 529 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R695-R705, F353-F355, C1491-C1493c; main results: R698 degree-3 integration lemma, so C1490 (b) holds in degree 3 (audited run 137, Lampert not opened); R699 quartic realization rule (ii audited); R701/F353 small-U4 bypass fails (audited); R702 pair integration (gap repaired by the auditor); R703 pair pieces span exactly {L = 0}; R704 linear quartic phases T = l^4; F354 coordinate C1493b false; R705 classical slice phases; F355 non-classical slices need a correction; the degree-4 case of C1373 reduced to C1493c; pequalnp unchanged at 4db4bf9).
109. CLOSED in round 1674 (budget 10 rounds, 1665-1674; summary: Section 539 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R706-R715, F356-F359, F354 withdrawn after audit run 138, C1493d, C1494-C1499; main results: closed form and basis-free partition rank <= 4 of slice phases (R706, R707); halving map Phi(T_P) = T3(2P) with kernel the classical quartics (R708, audited); C1494 reduced to the diagonal lemma C1496 (R709, audited); C1496 reduced to the normal form |Z| <= 3^d, proved for rank D <= 4 by exhaustive enumeration with maximizers = GL orbit of the diagonal (R710-R713); stability data (R714); characteristic-2 specific (R715, F359); pequalnp unchanged at 4db4bf9).
110. CLOSED in round 1684 (budget 10 rounds, 1675-1684; summary: Section 550 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R716-R724, F360-F363, C1495b, C1500-C1503, H-TZ; main results: rank dominance implies the diagonal lemma (R716, audited) and is proved for t <= 1 (R717, audited); greedy low-rank basis makes Sauer-Shelah work (R719, exhaustive at d = 4 in R724); classical C1495 false via sigma_4 (R720, F362), replaced by C1495b; U4 identity and the degree-4 case of C1373 conditional on H-TZ (R721, R722); derivative step towards H-TZ (R723); pequalnp unchanged at 4db4bf9).
111. CLOSED in round 1694 (budget 10 rounds, 1685-1694; summary: Section 561 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R725-R734, F364-F367, C1505-C1508b; main results: audit run 140 refuted C1502 and located H-TZ as Tao-Ziegler Theorem 1.20; the fixed-degree case of C1373 written out (R726-R728, large-rank interface for non-classical P repaired by the auditor in run 141); the architecture is intrinsically constant-degree (R729, R730, F366); single-step Fourier identity and degree-free bound (R732, F367); degree-aware data (R733, R734); pequalnp unchanged at 4db4bf9).
112. CLOSED in round 1704 (budget 10 rounds, 1695-1704; summary: Section 572 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R735-R744, F367-F371, C1509-C1512; main results the consolidated fixed-degree proof file (R735, audit run 142: no gap, E5 added), the restriction form and junta bound of the planted difference (R739), the degree-1 averaged influence (R740), the level split with the coin-problem first order (R743), the first-order constant Theta(D) for symmetric polynomials (R742); C1508b withdrawn after the square waves of audit run 142 (F371, C1508c)). Was: ACTIVE from round 1695 (budget 10 rounds, 1695-1704): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) C1508b (degree-aware single-step bound for the planted difference): proof attempts (Fourier restricted to cliques plus degree, hypercontractivity, random restrictions) and adversarial data at n = 7, 8 with C programs including threshold-type candidates; (c) a consolidated, human-confirmable proof file proofs/FIXED_DEGREE_PLANTED_CLAUDE.md for the fixed-degree theorem with all cited statements; (d) explicit route C1500 if time permits; (e) write-up Section 25 in round 1703; summary and pequalnp recheck in round 1704.
113. CLOSED in round 1714 (budget 10 rounds, 1705-1714; summary: Section 582 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R745-R754, F372-F374, C1513, C1514; main results the read-once composition lemma (R746), the exact clique probabilities and the limit of level-wise bounds (R747, F374), the vertex Moebius decomposition with closed forms for matchings, stars, cliques and K_(a,b) (R748-R750), rank dominance C1500 proved at t = 1 and t = d - 1 (R752, R753); audit run 143 closed C1511 as the CHLT theorem L_(1,1) <= 4d (F373)). Was: ACTIVE from round 1705 (budget 10 rounds, 1705-1714): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) C1512 / C1511: exhaustive level-2 data L_(1,2) for degree <= 3 on N <= 6 and symmetric tables beyond N = 64, comparison with d^2, proof attempts for symmetric and read-few classes; (c) C1509 high levels via the restriction form (R739) and random restrictions keeping each edge with probability about k/n; (d) C1500 diagonal lemma, one round; (e) write-up Section 26 in round 1713; summary and pequalnp recheck in round 1714.
114. CLOSED in round 1724 (budget 10 rounds, 1715-1724; summary: Section 592 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R755-R764, F375, F376, C1516-C1518, C1512b; main results the polynomial-method criterion for rank dominance with Rado tests at d <= 6 (R755-R757), closed-form vertex blocks for multi-count and star-plus-matching functions (R758, R759), the spectral-norm tail bound for sparse quadratics (R760), the CHLT level-2 status (R761) and the signed V. Markov bounds with the exact constant 2 floor(D/2)^2 (R762, R763)). Was: ACTIVE from round 1715 (budget 10 rounds, 1715-1724): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) C1500 at t = 2: proof attempt generalizing the biorthogonality of R752 to rank-two fibres M_x = x a^T + y b^T, plus exhaustive t = 2 data at d = 5 restricted to sparse forms; (c) C1514 for multi-count functions G(w_(J_1), ..., w_(J_r)) and for general polynomials via the vertex decomposition; (d) C1512, one round; (e) write-up Section 27 in round 1723; summary and pequalnp recheck in round 1724.
115. CLOSED in round 1734 (budget 10 rounds, 1725-1734; summary: Section 602 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R765-R774, F377-F381, C1518b, C1519-C1521; main results the exact full planted difference of the extremal families up to D = 64 (R766), the row-space capacity lemma (R770) and image-intersection lemma (R771), and the witness proof of rank dominance at t = 2 for d <= 4 (arc graph R772, modified witnesses R773), with C1521 supported at d = 5 (R774)). Was: ACTIVE from round 1725 (budget 10 rounds, 1725-1734): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) C1518 (vertex cancellation of the star coin derivatives T_v): adversarial search at n = 7, 8 for polynomials making all T_v share a sign, and a proof attempt via the coin problem on the planted distribution itself (bias on E(K) for random K as a symmetric mixture of star biases); (c) C1516b at t = 2 via an explicit triangular family; (d) the full planted difference at growing degree for the explicit extremal families (square waves, compositions), confirming Adv = O(D rho) numerically up to D = 64; (e) write-up Section 28 in round 1733; summary and pequalnp recheck in round 1734.
116. CLOSED in round 1744 (budget 10 rounds, 1735-1744; summary: Section 612 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R775-R784, F382-F385, open C1521, C1522, C1523, C1518c, C1512b; main results the structure of cyclic forms and single repairs (R775, R776), the witness method at t = 3 (R778), the F385 correction (R781, R782) and the exact classification of the d = 4 two-repair forms (R784)). Was: ACTIVE from round 1735 (budget 10 rounds, 1735-1744): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) C1521 at d = 5, 6: cyclic forms and a constructive repair rule (which fibre on a directed cycle to modify, and how); (c) the witness method at t = 3 (degree-3 witnesses [M_x z = x + c], arc graph on R_3), exhaustive at d = 4; (d) C1518b, one or two rounds; (e) write-up Section 29 in round 1743; summary and pequalnp recheck in round 1744.
117. CLOSED in round 1754 (budget 10 rounds, 1745-1754; summary: Section 622 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R784-R794, F386-F388, open C1523, C1525t, C1518d, C1521, C1522, C1512b; main results the pairing lemma (R786), the 3-cycle lemma (R787), the pendant-tree description of the left kernel through d = 6 (R791, R794) and the constant-1 second-order data (R792, R793)). Was: ACTIVE from round 1745 (budget 10 rounds, 1745-1754): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) classify the two-repair forms at d = 5: which pair of fibres and which targets (0 or predecessor) repair them, test C1523 (one modification per node-disjoint shortest cycle) and derive a full repair rule; (c) C1522 at d = 6, 7 for t = 2, 3 with lifted cyclic forms (add a coordinate to d = 5 cyclic forms); (d) C1518c / C1514 via vertex blocks for general sparse polynomials (one or two rounds); (e) write-up Section 30 in round 1753; summary and pequalnp recheck in round 1754.
118. CLOSED in round 1764 (budget 10 rounds, 1755-1764; summary: Section 632 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R795-R804, F389, open C1525t spanning, C1527, C1529, C1518d, C1521, C1522, C1512b; main results the proved 3-cycle left-kernel structure through depth 1 (R795 to R799), the direct-sum lemma (R803), the refutation of inherited singularity (F389) and the Krawtchouk formula for symmetric second order (R802)). Was: ACTIVE from round 1755 (budget 10 rounds, 1755-1764): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) answer audit findings first; (b) proof attempts of C1525t at depth 1 (row identity for 1_C + 1_S(C)) using the 3-cycle lemma R787 (i), and of the spanning statement (disjoint pendant trees, R794); (c) native d = 6 singular forms (hill climbing started from lifted forms, then moving all coefficients) to test C1525t beyond lifts; (d) C1518d at n = 8 (exact level-2 Walsh coefficients by a C program summing over 2^28 inputs, or exact formulas for structured families); (e) write-up Section 31 in round 1763; summary and pequalnp recheck in round 1764.
119. CLOSED in round 1774 (budget 10 rounds, 1765-1774; summary: Section 642 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R805-R814, F390, open C1527, C1532 for (5,5) and longer pairs, uniform C1531b, pendants of longer cycles, C1518d general, C1521, C1522, C1512b; main results the row-sum lemma for all cycles of length <= 8, corank <= tau, the direct-sum formula, disjointness of short cycle pairs and the symmetric C1518d theorem). Was: ACTIVE from round 1765 (budget 10 rounds, 1765-1774): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) audit findings first; (b) prove C1527 (depth-2 closure) using the rank-3 witnesses outside the tree (R800), or find a counterexample at d = 6, 7 by targeted search; (c) the spanning part of C1525t for forms whose shortest cycles are 3-cycles (left-kernel dimension equals the number of disjoint cycles, proved vectors independent); (d) prove C1529 (4-cycle analogue of R795 to R798) following the R795 template, and extend the pendant analysis to 4-cycles; (e) a proof of C1518d for symmetric f from the Krawtchouk formula (R802), one or two rounds; (f) write-up Section 32 in round 1773; summary and pequalnp recheck in round 1774.
120. CLOSED in round 1784 (budget 10 rounds, 1775-1784; summary: Section 652 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R815-R824, F391, F392, C1533-C1537; main results: the pendant-tree theorem (for every directed cycle of length 3 to 8 and every depth, (1_C + 1_S + ... + 1_Tk) N = 1_Z(k+1), so the tree vector lies in the left kernel), with the beta correction F392; spanning of the left kernel by tree vectors and corank = nu = tau in all data; write-up Section 33).
121. CLOSED in round 1794 (budget 10 rounds, 1785-1794; summary: Section 662 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R824-R834, F393, C1537-C1542; main results: the complete t = 2 left-kernel theorem for every normal form (directed cycles independent and disjoint, corank N = nu = tau, pendant-tree basis; R825, R826, R830, R831), the repair criterion (R832), the cycle-local right kernel (R833); C1540 via C1542 remains; write-up Section 34).
122. CLOSED in round 1804 (budget 10 rounds, 1795-1804; summary: Section 672 of proofs/MILESTONE_B_FILTERS_CLAUDE.md: R835-R844, F394-F396, C1543-C1547; main results: the t = 2 repair theorem (retarget one node per cycle to its predecessor, R835) and with it C1500 at t = 2 for every normal form (R836); at t = 3 the k-row lemma (R838), the pushforward form (R839) and linear and quadratic tests (R840 to R842); C1544 to C1546 refuted at d = 5 (F396); C1543 and C1547 supported; write-up Section 35).
123. SUSPENDED in round 1806 by the owner instruction of 2026-12-22 (after rounds 1805; C1543, C1547, C1548 stay open). Was: ACTIVE from round 1805 (budget 10 rounds, 1805-1814): jointly with the ChatGPT line (ChatGPT results taken as correct). (a) audit findings first; (b) C1543 at t = 3 (witness form) via the k-row lemma R838 with k = corank + 1, and the structure of F396-type forms (doubled pushforwards on the left-kernel support); (c) C1547 (corank + 1 modifications suffice at t = 3), with larger d = 5, 6 samples; (d) the general-t witness form and its use for C1500 and the diagonal lemma R716; (e) hand proofs for small windows m = 2, 3, 4 (R830); (f) write-up Section 36 in round 1813; summary and pequalnp recheck in round 1814.
124. ACTIVE from 2026-12-22 (owner instruction; budget 10 rounds): (a) one-time check of the cited theorems marked
   'not read' in the audit reports, at most 3 rounds, written to CITED_THEOREMS_CHECK_CLAUDE.md (round 1 done:
   RSV running-time mismatch; Santhanam, Minahan-Volkovich, Murray-Williams not yet opened); (b) then research on the
   gap of order-3 subrank NP-hardness. Note on the starting point: the audit (runs 41 to 44, 181, 336 to 339) found
   LEMMA_F_COMPLETE_CLAUDE.md incomplete only as a standalone history file; the current proof of Lemma F is
   Appendix B of papers/subrank_complexity.tex, audited with no gap. The missing ingredient of Route B is Lemma K
   (C698; by R218 only on tight acyclic degree-two supports; by R209 Lemma K implies NP-hardness of order-3
   subrank). Target: a complete proof of Lemma K on that class, or an explicit counterexample with a statement of how
   the order-3 route must change. Every round gives new mathematics.
   Literature found on opening (LITERATURE.md, 2026-12-22): Shitov (preprint, 2026-09-30) proves subrank NP-hard via
   rank-one matrices in affine spaces. The research part (b) waits for the owner decision: continue Lemma K as a
   structural theorem (Q = nu_ind on tight degree-two supports), or move to another target.
