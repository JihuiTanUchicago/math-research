# r429.py (round 416): P' = s(x+y) (a=(s,x), b=(s,y)), P = k monomials each sharing a variable with a or b, valid
# (XOR of quartic classes empty); exhaustive at small p; max rows and the extremal patterns.
import sys,itertools
k=int(sys.argv[3]); sys.argv=sys.argv[:3]
exec(open('r410.py').read().split("best=0; bestc=None")[0].replace("K1,K2,T=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); random.seed(int(sys.argv[6])); sys.argv=sys.argv[:3]",""))
from collections import Counter
H=Counter(); seen=set()
for a in reps:
    for b in cross:
        if b==a or not set(a)&set(b): continue
        A={a,b}
        N=[m for m in cross if m not in A and (set(m)&set(a) or set(m)&set(b))]
        for P in itertools.combinations(N,k):
            if not valid(A,set(P)): continue
            r=rows_of(A,set(P)); H[r]+=1
print('p',p,'lambda',lam,"P' = s(x+y), |P| =",k,'valid configurations rows histogram',dict(sorted(H.items())),flush=True)
