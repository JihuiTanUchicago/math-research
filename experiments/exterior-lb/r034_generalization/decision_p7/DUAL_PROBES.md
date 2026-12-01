# R034: full projection probes by row-span membership

This optional encoding changes only the pure projection probes. Fix a target
triple and choose its moving axis of size seven. Write i for its anchor on
that axis and a,b for the other two coordinates. Let c be the vector of
active pure coefficients on the pair {a,b}. For each coordinate t on the
moving axis, stack the pure columns on {t,a} and {t,b} to form column t
of a matrix D over F2. Zero pure factors can be omitted. The old full
family ranges over all characteristic vectors x with x_i=1. Its condition
is precisely that c is nonzero or Dx is nonzero for every such x.

When c=0, this holds exactly when x_i vanishes on ker D. The row space
annihilates ker D by matrix multiplication. Their dimensions are rank D
and 7-rank D, so the row space is the entire annihilator. Thus the full
family is equivalent to the existence of h with D^T h=e_i. Alternatively,
h defines the functional on im D taking Dx to x_i; the kernel condition
makes this well-defined and a basis extension extends it to the codomain.
Both directions also hold for a matrix with zero rows or rank zero.
When c is nonzero the whole family is satisfied for every h. Guard each of
the seven equations by that same disjunction.

Each target-axis family gets independent selector bits h. Inactive entries
are omitted. Required nonzero columns from the prefix are still asserted.
If the opposite column is required, skip its family. In the old version
individual boxes implied by such requirements were skipped; reintroducing
them through the dual representation cannot change feasibility. Shared
singleton boxes across families also do not affect a conjunction. Thus
after forgetting selectors, the old full encoding and the new one have
identical factor assignments, including on each fixed owner and parity
leaf. This does not apply to the optional short-probe experiment. The
two modes are mutually exclusive. No frontier or rank case is removed.

For the unrestricted rank-ten 02 leaf, check_dual_probes.py sizes only the
probe text: 2534 assertions / 1505071 bytes become 282 assertions /
152522 bytes with 800 existential bits. The main quartic equations remain.
No time-to-solution improvement follows from input size alone. The new
mode remains opt-in pending a solving-time comparison that resolves a leaf.

## Reproduce in this directory

    python check_dual_probes.py
    python decide.py 2 14 --template --full-word --cube 11111112222222 --dual-probes --seconds 60 > dual-control2.log
    python check_lb39_span.py dual-control2.log
    python decide.py 3 14 --template --full-word --cube 11111112222222 --dual-probes --seconds 60
    python audit_template.py
    python decide.py 3 10 --gauge --full-word --cube 02 --dual-probes --seconds 90
    python audit_frontier.py

The two earlier persistent jobs used the prior full probes. Both artifacts
from run 46680280469 were downloaded, their ZIP SHA-256 digests verified,
and their contents kept under that run's directory. Both unrestricted
logs end in UNKNOWN with an explicit timeout. They do not certify UNSAT.
The harmonic check in both archives identifies the literal LB39 witness
and independently expands its seven products. The nonharmonic negative
control concerns only its fixed template.
