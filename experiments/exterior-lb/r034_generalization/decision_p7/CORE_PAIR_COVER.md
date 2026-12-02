# R034. Two additional coefficient tests cannot contradict the 133-seed relaxation

Fix the unrestricted rank-14 all-threes leaf at lambda 3 and its checkpoint
paired-next.json. Work in the exterior algebra on 23 generators over F2. Let
S be those 133 off-target equations. The base relaxation imposes S, all 14
target equations and the structural constraints of the stated leaf. There
are 8855 - 14 - 133 = 8708 additional quartet equations. For every choice
of two distinct additional equations there exists a seven-pair assignment
satisfying the augmented relaxation. The assignment may depend on the pair.
This is a finite certified property of a relaxation. The unrestricted
decision remains open.

## Certificate and proof

The three anchor files encode factor supports as hexadecimal bit vectors,
using the lexicographic ordering of the 253 unordered pairs of generators
(starting at bit zero). Each anchor came from an actual relaxation query
inside the unrestricted solver. The first starts from S. The next starts
from 149 equations. The third starts from S plus 37 coordinates, the
endpoints of 180 pairs still uncovered by the first two affine fibers.

Fix all seven A factors of an anchor. Vary entries of the seven B factors.
For each B, hold its pure pivot, the zero coordinates preceding it in the
low-bit gauge order, and the earlier B pivot columns fixed. The other
gauge comparisons involving this B depend only on these fixed bits and
on the frozen A factors. Coefficients of the product sum and its three
target pairing contributions are affine linear in the remaining variables.
Require a homogeneous change of zero in each seed coefficient and each of
the three contributions at each target. Every vector of the resulting
kernel produces an assignment in the base relaxation. The all-threes word
itself forces each required pure column to be nonzero: in each nonzero
pairing at least one product involves the associated pure monomial. Those
42 columns discharge every projection box in this leaf. The all-threes
word is fixed by the coordinate symmetries, and there are no owner or
template constraints here.

For an additional quartet q let v(q) denote its reduced linear row on that
kernel, and e(q) the error of the anchor. Its correction equation is
v(q)z=e(q) in free coordinates. A singleton is inconsistent exactly for
v(q)=0, e(q)=1. Two nonzero rows cause inconsistency exactly when they
coincide and the right sides differ: distinct nonzero rows over F2 are
independent. Together with singleton failures this gives the exact failed
pairs of any one affine fiber. Intersecting the failures across fibers
yields the table in core-full-fiber.log.

There is a second verification that does not rely on those row counts.
core_cover.py reconstructs 303 explicit assignments, including the three
anchors. For each assignment core_check.py independently multiplies all
seven products using disjoint monomial pairs, verifies the all-threes
pairings, the seed, rank and pivot conditions, and records its residual.
For each deferred q, mark the assignments satisfying q in a bit mask C(q).
A pair (q,r) is witnessed exactly when C(q) AND C(r) is nonzero. Group equal
masks with their multiplicities and count disjoint pairs (including any
two zero masks in the same group). The actual count is zero among
37,910,278 pairs. Every reconstructed assignment still has a nonempty
full residual. No independent human audit is claimed.

## Reproduction

Run from this directory. Solver budgets and actual outputs are saved in
the respective logs. The files with archived model data can be used even
if another solver run returns different models. For a new sampling run
choose a fresh --samples path. All unrestricted runs use decide.py 3 14
--gauge --full-word --cube 33333333333333 --refinement-batch 1 plus the
specified --refinement-seed, --seconds and --samples.

    python core_check.py paired-next.json core-models.jsonl core-top.json
    python core_fiber.py
    python core_fiber.py core-probe-models.jsonl
    python core_cover.py
    python audit_frontier.py

The first core_fiber command writes the 170-coordinate probe from its
first two input files. The second checks all three fibers and overwrites
the diagnostic output core-pair-probe.json. The probe actually used is
preserved as core-170.json. Controls used decide.py with lambda 2 and 3,
rank 14, --template --full-word --cube 11111112222222 --refinement-batch 1
--seconds 60, followed by check_lb39_span.py and audit_template.py.
The negative control certifies the template only. Full problem coverage
continues to use frontier.json.

## Triple diagnostic and continuation

A search among the archived masks found three indices (1097792, 6340608,
10760) whose common mask is empty. Thus these three equations exclude
all 303 archived assignments. Starting the unrestricted solver with their
union with S gave an additional, separately archived assignment satisfying
all 136 equations. Independent multiplication found 2173 residual errors
in it. This particular triple therefore gives a satisfiable relaxation.
Other triples are unclassified. The four unrestricted time limits were
90, 80, 100 and 60 seconds respectively. All four full decision attempts
returned UNKNOWN. core-restart.json contains the union of every initial
and newly activated coefficient from the four logs. No support restrictions
or splits have been introduced.

## Full-space fixed-side diagnostics

For each archived anchor either side may be fixed. For a quartet q its
coefficient is then a linear row in the 7 times 253 unrestricted entries
of the opposite side. A dual certificate consists of distinct q for which
the rows XOR to zero and an odd number of q are targets. No choice of the
opposite side can complete that particular fixed list to Q.

core_short_dual.py tests supports of up to three exhaustively. A support
with odd target evaluation uses one target and up to two nontargets, or
three targets. Hash the distinct nontarget rows to test the first case and
enumerate target triples for the second. If no such support exists, reduce
the full matrix in order of increasing row weight, tracking a bit vector
of source rows and retaining the shortest contradiction encountered. This
fallback does not guarantee minimum support. Independently check each
returned certificate by multiplying each fixed factor against each quadratic
monomial and evaluating the resulting quartet coefficients on the support.

The four anchor models gave eight verified fixed-side certificates, with
support sizes 104,223,641,353,150,106,87,72 in file/side order. All exceed
three. Run python core_short_dual.py core-models.jsonl core-more.jsonl
core-probe-models.jsonl core-triple-models.jsonl to regenerate them.
A fifth unrestricted solve used core-restart.json and batch 7, with 90 seconds.
Its sampled assignment satisfies every one of the 189 seed equations and
fails 3464 other coordinates under full multiplication. Verdict UNKNOWN.
The final seed core-next.json has 196 coordinates. The earlier small-core
coverage certificate concerns the 133-coordinate base only.
