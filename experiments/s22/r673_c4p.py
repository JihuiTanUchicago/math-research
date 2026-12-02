# Round 673: smallest sub-support where the hybrid bound exceeds nu_ind: a 4-cycle with a pendant cell at one
# vertex (the 'C4 + pendant', cells 0,1,2,3 of a variable cycle and the clause cell). Exact Q over F2 and F3.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build, support
    from r608_sat3 import Qge_sat
import r663_claw as R
V, E = build(3, [(1, 2, 3)]); S = support(V, E)
H = [S[v] for v in (0, 1, 2, 3, 12)]
H2, d = R.relabel(H)
print('cells', H2, 'dims', d, 'nu_ind', R.nuind(H2))
print('F2: Q>=3', R.Qge(H2, 3))
print('F3: Q>=3', Qge_sat(d, H2, 3, 3))
