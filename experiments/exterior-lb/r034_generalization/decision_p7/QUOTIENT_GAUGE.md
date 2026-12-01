# R034 decision checkpoint: quotient representatives at symplectic pivot columns

Work in the commutative exterior algebra over F2. Let P denote restriction
to the 21 moving variables. Write the seven ordered pairs as (A_i,B_i),
starting at i=0. In the existing normalization k=14-rho initial factors
satisfy P(A_i)=0. The remaining s=7-k pairs have independent pure rows.
This update applies only for 9 <= rho <= 13, with the unrestricted
symplectic gauge enabled and no owner index specified.

## Equivalence in a parity-word leaf

First normalize the s pairs by the existing symplectic pivot procedure.
Let H be the 2s by 210 matrix of their pure rows. Read columns in the
encoder's low-bit order. Take the two selected low-bit columns from each
pair, in pair order. On the diagonal of this square submatrix are identity
blocks: the A pivot precedes the B pivot, B vanishes at the former and A
at the latter. Each later pair vanishes on both earlier pivots by the
existing gauge. Hence the pivot submatrix is block upper triangular with
identity diagonal and is invertible, irrespective of the entries above it.

Fix i<k. To add A_j (j>=k) to B_i, simultaneously add A_i to B_j.
The additional terms in A_i B_i + A_j B_j are two copies of A_i A_j.
To add B_j to B_i, simultaneously add A_i to A_j. The two extra terms
are then copies of A_i B_j. Both moves preserve the alternating Gram
matrix on all quadratic coefficient columns: in the symmetric pairing
of two columns the same extra pair of cross terms occurs twice. Thus
all three individual pairing contributions, the entire parity word and
all incident-word comparisons are preserved. P(A_i)=0 ensures every
row of H stays fixed during these moves.

Use invertibility of the pivot submatrix to clear all 2s pivot entries
of each P(B_i) by these operations. Normalize the k resulting radical
partners by invertible row operations, applying the inverse transpose to
the A partners as usual. The pure A partners remain zero and pivot zeros
are preserved. These k partners are independent modulo the row span of H
by the original rank assumption, so reduced echelon form exists. The
coefficient of x0*x1 in B_i can finally be discarded by the earlier
scalar normalization: its only pure multiplier P(A_i) is zero, and this
coefficient never occurs in a single-row quartet.

Conversely the existing radical echelon constraints imply k independent
rows. A linear relation among all active rows, restricted to the 2s
chosen columns, annihilates every H coefficient in that relation. Radical
independence now kills the remaining coefficients. Thus the resulting
system has exact rank k+2s=rho without the separate wide-bitvector rank
test. Every assignment still satisfies the original exterior equations.
This proof gives no decision about feasibility of a rank.

Owner indices can move under these operations. The encoder retains its
previous normalization and rank test whenever owners are specified.
Rank eight also retains its special LB47 chart. This change makes no new
partition of the queue. The control at rank fourteen exercises the common
encoder and multiplication verifier; the new transformations are tested
separately on dense rows in the five intermediate ranks.

## A partial pure-column certificate

In check_partial_columns.py use moving indices y_i=i, z_i=7+i,
w_i=14+i. Number factors from 0 through 13, with mate j xor 1. Start
with the previous lambda-three calibration containing y_i w_(3i) and
w_(3i) z_(i+3), subscripts modulo seven. A column records all fourteen
pure coefficients on one moving pair. Freeze only the 36 columns listed
in quotient-partial.log to their indicated values. The other 174 columns
may take arbitrary values.

For row r and a moving triple q, multiply out the products. For each a
in q the coefficient of each mixed bit L_(r,j)[a] is the pure coefficient
of its mate at q minus a. Thus a triple with its three columns fixed and
exactly one source forces that mixed bit to the target coefficient of q.
The checker selects 15 triples and explicitly reconstructs each singleton
from the partial dictionary alone. At (u,v)=(0,12) the coefficient of
x0*x1*u*v is the sum over all j of
L_(0,j)[u] L_(1,mate(j))[v] + L_(0,j)[v] L_(1,mate(j))[u],
plus double-row scalars times the mate's pure entry at (u,v).
The fixed zero column removes all scalar terms. Of the 28 mixed products
the checker obtains a forced zero in 27 and two forced ones in the
remaining product, with (j,a,mate(j),b)=(11,12,10,0). The target
coefficient is zero, proving the contradiction for every completion.
This certificate imposes labeled pure columns and is not used to close
any unrestricted leaf. Its overlap with the canonical leaf representatives
has not been measured.

## Replay

    python check_quotient.py
    python check_partial_columns.py
    python decide.py 2 14 --template --full-word --cube 11111112222222 --seconds 60 > control2.log
    python verify.py control2.log 2 14
    python decide.py 3 14 --template --full-word --cube 11111112222222 --seconds 60
    python audit_template.py
    python decide.py 3 10 --gauge --cyclic --full-word --cube 00 --seconds 90
    python audit_frontier.py

The 90-second pilot is a smoke test on the changed unrestricted model.
Elapsed time from a timeout is not an estimate of time to solution.
