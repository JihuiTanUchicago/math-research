# Round 950: G2 test on 2x2x2 tensors over F2: does g(A) = sr(A) = 2 for A in {W, M (F4 multiplication)}?
# Search random restrictions S of A into n = 5 and test Q(<5> - S) >= 4 (failure => g(A) >= 2).
import sys, time, numpy as np
from r949_gain import Qge, apply, unit, Q, sr
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); TL = float(sys.argv[3]); TOT = float(sys.argv[4])
W = np.zeros((2,2,2), int); W[0,0,1] = W[0,1,0] = W[1,0,0] = 1
# F4 = F2[w]/(w^2+w+1), basis 1, w: 1*1=1, 1*w=w, w*w=1+w ; T[a,b,c] = coeff of basis c in e_a e_b
M = np.zeros((2,2,2), int); M[0,0,0] = 1; M[0,1,1] = 1; M[1,0,1] = 1; M[1,1,0] = 1; M[1,1,1] = 1
T0 = time.time()
for name, A in [('W', W), ('M', M)]:
    print(name, 'Q', Q(A), 'sr', sr(A), flush=True)
    fails = 0; tried = 0; unk = 0
    while tried < N and time.time() - T0 < TOT * (1 if name == 'W' else 2):
        maps = [rng.integers(0, 2, (5, 2)) for _ in range(3)]
        R = (unit(5) + apply(A, *maps)) % 2
        ok = Qge(R, 4, TL); tried += 1
        if ok is None: unk += 1
        elif not ok:
            fails += 1; print(' witness: maps', [m.T.tolist() for m in maps], flush=True)
    print(name, 'tried', tried, 'Q(<5>-S) < 4 found', fails, 'unknown', unk, 'time', round(time.time() - T0), flush=True)
