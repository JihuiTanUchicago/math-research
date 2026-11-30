# r362.py: r350.py with the code parameter lambda (shift of w is lambda): usage p trials seed smax lambda
# A = sum_a x_a lam_a + P', B = sum_a x_a mu_a + P with P, P' pure quadrics in y,z,w.  Row a is covered iff
# T_a in S(P,P') = Tr(W P) + Tr(W P')  (Tr = sum over the orbit; W = linear forms in y,z,w), and one needs Tr(P P') = 0.
# The x-degree-2 residual sum x_a x_a' Tr(lam_a mu_a' + lam_a' mu_a) is paid by corrections (at most the dimension of the
# space of invariant pure quadrics, shared by all gadgets).
# Random search over sparse P, P' (cross-type monomials only); reports the best number of covered rows.
import sys,random
from itertools import combinations
p=int(sys.argv[1]); N=int(sys.argv[2]); rnd=random.Random(int(sys.argv[3])); smax=int(sys.argv[4]) if len(sys.argv)>4 else 4
lam=int(sys.argv[5]) if len(sys.argv)>5 else 2
n=3*p; sh=(1,1,lam)
def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
def canon(mon): return min(tuple(sorted(tr(v,j) for v in mon)) for j in range(p))
cid={}
def orbit_id(mon):
    c=canon(mon)
    if c not in cid: cid[c]=len(cid)
    return cid[c]
def Tr_lin_quad(v,P):   # variable v times quadric P (set of pairs) -> invariant cubic as bitmask over orbit ids (orbit size p, odd)
    m=0
    for (a,b) in P:
        if v!=a and v!=b: m^=1<<orbit_id((v,a,b))
    return m
def Tr_quad_quad_zero(P,P2):
    acc={}
    for (a,b) in P:
        for (c,d) in P2:
            if len({a,b,c,d})==4:
                k=canon((a,b,c,d)); acc[k]=acc.get(k,0)^1
    return not any(acc.values())
Trow=[1<<orbit_id((0,p+a,2*p+a)) for a in range(p)]     # T_a = orbit of y_0 z_a w_a
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
def rows_covered(P,P2):
    basis=[]
    def red(v):
        for b in basis: v=min(v,v^b)
        return v
    for Pq in (P,P2):
        for v in range(n):
            x=red(Tr_lin_quad(v,Pq))
            if x: basis.append(x)
    return [a for a in range(p) if red(Trow[a])==0]
best=0; hist={}
for it in range(N):
    P=set(rnd.sample(cross,rnd.randint(1,smax))); P2=set(rnd.sample(cross,rnd.randint(1,smax)))
    if not Tr_quad_quad_zero(P,P2): continue
    r=rows_covered(P,P2); hist[len(r)]=hist.get(len(r),0)+1
    if len(r)>best:
        best=len(r); nm=lambda i:'yzw'[i//p]+str(i%p)
        print('rows',r,'P =',' + '.join(nm(a)+nm(b) for a,b in sorted(P)),'| P\' =',' + '.join(nm(a)+nm(b) for a,b in sorted(P2)),flush=True)
print('lambda',lam,'p',p,'trials',N,'histogram of covered rows (valid pairs only):',dict(sorted(hist.items())))
