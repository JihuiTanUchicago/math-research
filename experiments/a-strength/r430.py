# r430.py (round 417): for P' = s(x+y), list which monomials m (by sharing pattern with a, b and type relation) occur in
# valid P (|P| = 2, 3, p = 7) whose signature is nonempty, i.e. that must be cancelled by another monomial.
import sys,itertools
from collections import Counter
k=int(sys.argv[3]); sys.argv=sys.argv[:3]
exec(open('r410.py').read().split("best=0; bestc=None")[0].replace("K1,K2,T=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); random.seed(int(sys.argv[6])); sys.argv=sys.argv[:3]",""))
ty=lambda m: frozenset(v//p for v in m)
C=Counter()
for a in reps:
    for b in cross:
        if b==a or not set(a)&set(b): continue
        A={a,b}; same=ty(a)==ty(b)
        N=[m for m in cross if m not in A]
        for P in itertools.combinations(N,k):
            if not valid(A,set(P)): continue
            for m in P:
                pa='S' if set(m)&set(a) else '0'; pb='S' if set(m)&set(b) else '0'
                if pa+pb=='SS': continue
                tr_=('type=a' if ty(m)==ty(a) else '')+('type=b' if ty(m)==ty(b) else '')
                C[('P\' same type' if same else 'P\' two types',pa+pb,tr_ or 'other type')]+=1
for kk,v in sorted(C.items()): print(kk,v)
