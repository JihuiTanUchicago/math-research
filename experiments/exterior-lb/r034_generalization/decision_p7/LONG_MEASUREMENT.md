# R034: frozen-frontier long-budget measurement

The queue snapshot contains 54 leaves. long_measure.py submits those leaves
and the additional overlapping rank-nine all-threes parent to four local
workers. The two priority measurements get 3600 seconds each, every other
leaf gets 1800 seconds. The parent is diagnostic and counts as no extra leaf.
The batch reads the snapshot once, writes individual logs, and never mutates
the frontier. Interrupted jobs must be recorded as interrupted. Only a SAT
witness passing verify.py or a replayably certified UNSAT closes a leaf.
The single-leaf resume.py also retains an unknown leaf without splitting.
There is no measured reduction in child solving time in this checkpoint.

The alternative solver reads the same SMT assertions, applies simplification
and bit blasting, and translates the Boolean result to CryptoMiniSat. Each
gate gets a fresh output variable. For v=AND(a_i), the binary clauses enforce
v implies each input; the reverse clause enforces all inputs imply v. OR
uses the dual clauses. NOT uses two complementary binary clauses. ITE
enforces equality with its selected branch using two clauses per selector
value. XOR adds the row v + sum(a_i) = 0 over F2. Binary equality adds the
same row with right side 1. Top-level assertions become units. Induction on
the gate DAG proves equivalence after projecting away gate variables. The
encoder only accepts the listed Boolean operations. The independent witness
test multiplies the factors and checks rank in the original exterior algebra.

Run compare_long.py with z3-solver and pycryptosat installed, then run
long_measure.py from a fresh directory containing the decision scripts and
the frozen frontier. The timed control includes Python startup, construction,
translation and solving, excluding external verification. Its timings are
a single paired measurement under concurrent load. The control selected
the default Z3 backend for this batch. No general performance comparison
for unrestricted inputs follows. long-dispatch.log in this checkpoint is
a launch snapshot, not a completion report.
