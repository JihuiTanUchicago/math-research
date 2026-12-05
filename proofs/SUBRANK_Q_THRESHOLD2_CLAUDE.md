# Subrank over Q at threshold 2 (queue item 43, C991)

Opened round 1086. For a rational tensor T, Q_Q(T) >= 2 iff some rational restriction T' = (A, B, C) . T of format
2 x 2 x 2 has hyperdeterminant Det(T') a nonzero rational square (C991; a square discriminant gives two distinct rational
roots of the slice pencil). Let Sigma(T) be the set of square classes of nonzero Det((A, B, C) . T). Then
Q_Q(T) >= 2 iff 1 in Sigma(T).

Invariance in format 2 x 2 x 2: Det((A, B, C) . T) = det(A)^2 det(B)^2 det(C)^2 Det(T), so Sigma(T) is a single class and
Q_Q(T) >= 2 iff Det(T) is a nonzero square (example Q(sqrt 2): class 2, Q_Q = 1).

Round 1086 data (experiments/s29/r1086_c991.py, 4000 random integer restrictions with entries in [-2, 2]):

| algebra (3 x 3 x 3 multiplication tensor) | classes seen | class 1 hits |
|---|---|---|
| Q(cbrt 2) | 817 | 721 |
| cyclic cubic x^3 - 3x + 1 | 1090 | 601 |
| Q[x]/(x^3 - 2x) = Q(sqrt 2) x Q | 559 | 1439 |

So these have Q_Q >= 2. Conjecture C43: if T is concise, Q_C(T) >= 2 and some factor has dimension >= 3, then
Q_Q(T) >= 2. Proof idea: vary one row of A along a line; Det becomes a quadratic q(t) in t, and s^2 = q(t) is a conic with
the rational point at infinity when the leading coefficient is a square; one needs a choice of line whose leading
coefficient is a square, using the extra dimension.
