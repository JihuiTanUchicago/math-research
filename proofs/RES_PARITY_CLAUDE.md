# Lower bounds for resolution over parities, Res(+) (queue item 41)

Opened round 1080. Lines of a Res(+) proof are disjunctions of F_2-linear equations; it is a subsystem of AC0[2]-Frege
(Itsykson-Sokolov 2014; also called ResLin, Raz-Tzameret). Superpolynomial lower bounds for general Res(+) are open.
Route relevance: superpolynomial lower bounds for every propositional proof system are equivalent to NP != coNP
(Cook-Reckhow), which implies P != NP; Res(+) is the frontier just above resolution where linear algebra enters.
Calibration warning, as for item 40: a lower bound for Res(+) is a step, not a route to NP != coNP by itself.

## 1. Literature map (round 1080)

| Subsystem | Result | Source |
|---|---|---|
| tree-like Res(+) | exponential lower bounds; general techniques via parity decision trees | Itsykson-Sokolov 2014; Beame-Koroth 2023; Chattopadhyay et al. |
| bottom-regular Res(+) | first exponential lower bound | Efremenko-Garlik-Itsykson, STOC 2024 |
| top-regular Res(+) | exponential lower bound (answers Gryaznov-Pudlak-Talebanfard) | Alekseev-Itsykson (ECCC TR24-128) |
| depth-bounded Res(+) | exponential for depth about N log log N, then N log N (amortized closure), then exp(N^eps) up to depth nearly N^2 | Alekseev-Itsykson STOC 2025; ECCC TR25-039; Bhattacharya-Chattopadhyay (arXiv 2507.23008) |
| depth-n Res(+) | SETH-type lower bounds | Efremenko-Itsykson, ECCC TR25-188 |
| bit pigeonhole in bounded-depth Res(+) | lower bounds for depth N^{1.5-eps} | Byramji-Impagliazzo, arXiv 2511.20023 |
| size-depth tradeoff | supercritical tradeoff for Res(+) | Itsykson-Knop, ECCC TR25-116 |
| general Res(+) | open; conditional polynomial-depth lower bound for CBPHP | ECCC TR26-007 |

## 2. Round 1080 instrument

experiments/s28/r1080_pdt.py computes the exact depth of parity decision trees (equivalently tree-like Res(+)
refutation depth) and of ordinary decision trees for the falsified-clause search problem, by memoised search over
affine subspaces given as point bitmasks (feasible up to about n = 7). Results (r1080_pdt.txt): PHP(3 -> 2) and nine
random unsatisfiable 3-CNFs with n = 6, 7 all have DT depth 4 = PDT depth 4. So small dense instances show no parity
advantage; the instrument is only useful on structured families (Tseitin-type, lifted formulas), where parity queries
change the picture, and at sizes beyond exhaustive search it gives nothing. Calibration only.

## 3. First target

Locate where the closure / lifting technique of the bounded-depth results stops (depth about N^2 for lifted Tseitin
and similar formulas) and write it as a ceiling statement; then test one strengthening (amortized closure with a
different potential, or a different gadget) on the smallest instance where the ceiling bites.

## 4. Round 1081: the depth-N^2 ceiling (from accessible sources only)

Full texts could not be read this round (the PDF fetches of arXiv 2507.23008 and ECCC TR25-039 required an approval
that was not given); the statements below rest on abstracts and search snippets and are marked accordingly.

Ceiling (cited, not re-proved). Bhattacharya and Chattopadhyay state that their depth bound "achieves the best possible
lower bound of N^2 on depth of efficient proofs that can be obtained using the random-walk-with-restart framework of
Alekseev and Itsykson". All nearly-quadratic results known to us use that framework: BC25 (Tseitin on expanders lifted
with an inner-product gadget of size O(log m), size exp(Omega~(N^eps)) for depth O(N^{2-eps})), Byramji-Impagliazzo
(constant-size gadget, lifting from (p, q)-DT-hardness), and ECCC TR26-018 / CCC 2026 (resolution width lifts to
near-quadratic-depth Res(+) size, with the walk defined relative to the refutation graph).

Heuristic reason (our reading, to be checked against the full texts). The walk descends the refutation DAG keeping an
affine space of codimension at most about N (each step adds at most one linear constraint); it must restart before the
codimension exhausts the N variables, so a depth-D path needs about D / N restarts; each restart costs a constant or
1/N-type loss in the probability that the walk avoids small-size traps, and the argument tolerates about N^{1-eps}
restarts. Hence D up to about N^{2-eps}. A general (unbounded-depth) lower bound needs either restarts that cost
nothing, or an argument that is not a single random walk.

Consequence for the item. Pushing the depth past N^2 is the live frontier question; the technique-level ceiling is
stated by the authors themselves, so a ceiling proposition here would be a restatement. The useful next step is a
concrete alternative to the restarting walk, which requires the full technical sections.

## 5. Round 1082: small Tseitin data and the XOR-lift calibration

experiments/s28/r1082_tseitin.py (output r1082_tseitin.txt; Tseitin with one odd charge):

| formula | n | DT depth | PDT depth |
|---|---|---|---|
| Tseitin, triangle | 3 | 3 | 3 |
| Tseitin, C4 | 4 | 3 | 3 |
| Tseitin, K4 | 6 | 5 | 4 |
| Tseitin, K_{2,3} | 6 | 5 | 4 |
| XOR-lifted Tseitin, triangle | 6 | 6 | 5 |
| XOR-lifted Tseitin, C4 | 8 | timed out (540 s) | timed out |

Lemma (XOR-lift calibration; folklore, stated for the record). For a CNF F of width w and the XOR-lifted CNF F o XOR
(x_e -> y_e + z_e, clauses expanded), PDT-depth(F o XOR) <= PDT-depth(F) + w, and a Res(+) refutation of F of size s
gives one of F o XOR of size at most s + O(2^{w} |F|). Proof: replace every query or linear form in x by the same form
in y + z (linear substitution preserves linear clauses); at a leaf where a clause C of F is falsified on the affine space,
fixing y_e for the w variables of C determines z_e and falsifies one expanded clause, costing w further queries. QED.
The triangle data fit exactly: PDT(F o XOR) = 5 = 3 + 2 (w = 2). This is why all Res(+) lifting results use stifling or
inner-product gadgets of size Omega(log n) or with small correlation with every parity; XOR-type gadgets give nothing
against Res(+). Calibration only; parity queries save one level on K4 and K_{2,3} (5 versus 4) at these sizes.

## Auditor revision (2026-12-05, run 55): rounds 1080 to 1082

Second AI audit (same model family as the author, not an independent human review). No statement above was changed.
Details: audits/AUDIT_RES_PARITY_CLAUDE.md.

1. XOR-lift lemma, DAG part: the proof above treats the tree (PDT) part; for the size bound one line is missing.
   After the substitution x_e -> y_e + z_e each axiom C of F becomes the linear clause
   L = OR_e (y_e + z_e = b_e), which is not a clause of F o XOR. It is derived from the 2^w expanded clauses in
   O(2^w) Res(+) steps: the expanded clause for alpha in {0,1}^w, OR_e (y_e != alpha_e or z_e != alpha_e + b_e + 1),
   weakens (semantic weakening) to OR_e (y_e != alpha_e or y_e + z_e = b_e), and resolving these 2^w clauses on
   y_1, ..., y_w gives L. Hence size at most s + O(2^w |F|), as stated.
2. The table of Section 5 (five rows with n <= 6) and PHP(3 -> 2) = (4, 4) of Section 2 were reproduced with an
   independent solver (audits/scripts/audit_r1080_r1082_pdt.py); the lemma was tested on 60 random unsatisfiable
   CNFs. The nine random 3-CNFs of round 1080 were not rerun.
3. Sections 1 and 4 are literature statements; none was checked against a source by the audit (the author marks
   Section 4 as resting on abstracts and snippets).
