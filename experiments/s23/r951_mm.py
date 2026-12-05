# Round 951: G3 probe over F2: can <2,2,2> (GR 3, sr 4, Q 2) gain 4? search S image of <2,2,2> in <n>, test Q(<n>-S) <= n-4.
import sys, time, itertools, numpy as np
from r949_gain import Qge, apply, unit
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); TL = float(sys.argv[3]); n = int(sys.argv[4]); TOT=float(sys.argv[5]); G=int(sys.argv[6])
MM = np.zeros((4,4,4), int)
for i,j,k in itertools.product(range(2), repeat=3): MM[2*i+j, 2*j+k, 2*k+i] = 1
T0=time.time(); st={}
for it in range(N):
    if time.time()-T0>TOT: break
    maps = [rng.integers(0, 2, (n, 4)) for _ in range(3)]
    R = (unit(n) + apply(MM, *maps)) % 2
    ok = Qge(R, n - G + 1, TL); st[ok]=st.get(ok,0)+1
    if ok is False: print('gain witness', [m.tolist() for m in maps], flush=True)
print('n',n,'tried',sum(st.values()),'gain G, Q>=n-G+1 results',st,'time',round(time.time()-T0),flush=True)
