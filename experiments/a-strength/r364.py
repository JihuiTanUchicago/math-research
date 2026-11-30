# r364.py (round 356): exact verification of a k-product orbit gadget.
# Input: p, lambda, pure parts (P_i, P'_i). Solves for linear forms lam_{i,a}, mu_{i,a} in W with
# sum_i Tr(lam_{i,a} P_i + mu_{i,a} P'_i) = T_a, builds A_i = sum_a x_a lam_{i,a} + P'_i, B_i = sum_a x_a mu_{i,a} + P_i,
# expands sum_j g^j(sum_i A_i B_i) in the exterior algebra over F_2 and checks: x-degree 0 part = 0,
# x-degree 1 part = sum_{a in R} x_a T_a; reports the x-degree 2 residual (invariant).
import sys,re
def run(p,lam,pairs,verbose=True):
    V=lambda g,i: 'xyzw'.index(g)*p+i%p
    sh=(0,1,1,lam)
    def gact(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
    def parse(s): return {frozenset((V(t[0],int(t[1:])),V(u[0],int(u[1:])))) for t,u in re.findall(r'([yzw]\d+)([yzw]\d+)',s)}
    def mul(F,G):
        out=set()
        for a in F:
            for b in G:
                if not (a&b): out^={a|b}
        return out
    def Tr(F):
        out=set()
        for j in range(p): out^={frozenset(gact(v,j) for v in m) for m in F}
        return out
    PP=[(parse(a),parse(b)) for a,b in pairs]
    Wv=list(range(p,4*p))
    # generators: (i, side, v): Tr(v * P_i) (side 0, multiplies lam) or Tr(v * P'_i) (side 1, mu)
    gens=[]
    for i,(P,P2) in enumerate(PP):
        for side,Q in ((0,P),(1,P2)):
            for v in Wv: gens.append(((i,side,v),Tr(mul({frozenset([v])},Q))))
    mons=sorted({m for _,g in gens for m in g},key=sorted); mid={m:k for k,m in enumerate(mons)}
    vec=lambda F: sum(1<<mid[m] for m in F) if all(m in mid for m in F) else None
    # elimination with combination tracking
    basis=[]   # (pivot vector, combo mask)
    for k,(_,g) in enumerate(gens):
        v=vec(g); c=1<<k
        for bv,bc in basis:
            if v^bv<v: v^=bv; c^=bc
        if v: basis.append((v,c)); basis.sort(reverse=True)
    rowsR=[]; A=[set(P2) for P,P2 in PP]; B=[set(P) for P,P2 in PP]
    for a in range(p):
        T={frozenset((V('y',b),V('z',a+b),V('w',a+lam*b))) for b in range(p)}
        v=vec(T)
        if v is None: continue
        c=0
        for bv,bc in basis:
            if v^bv<v: v^=bv; c^=bc
        if v: continue
        rowsR.append(a)
        for k,((i,side,var),_) in enumerate(gens):
            if c>>k&1:
                term={frozenset((V('x',a),var))}
                if side==0: A[i]^=term      # lam_{i,a} multiplies P_i, which sits in B_i
                else: B[i]^=term
    total=set()
    for i in range(len(PP)): total^=Tr(mul(A[i],B[i]))
    xdeg=lambda m: sum(1 for v in m if v<p)
    d0={m for m in total if xdeg(m)==0}; d1={m for m in total if xdeg(m)==1}; d2={m for m in total if xdeg(m)==2}
    target={frozenset((V('x',a),V('y',b),V('z',a+b),V('w',a+lam*b))) for a in rowsR for b in range(p)}
    ok=(not d0) and d1==target and all(xdeg(m)<=2 for m in total)
    nm=lambda v:'xyzw'[v//p]+str(v%p)
    if verbose:
        print('p',p,'lambda',lam,'rows covered',rowsR,'| x-degree 0 empty:',not d0,'| x-degree 1 equals the rows:',d1==target,'| x-degree 2 residual monomials:',len(d2),'| VERIFIED' if ok else '| FAILED')
        for i in range(len(PP)):
            print('  A%d ='%i,' + '.join(sorted(nm(min(m))+nm(max(m)) for m in A[i]))); print('  B%d ='%i,' + '.join(sorted(nm(min(m))+nm(max(m)) for m in B[i])))
    return rowsR,ok
if __name__=='__main__':
    run(7,3,[('y6w5','y6z4'),('y2w5 + z6w4','z6w5')])
    run(7,3,[('y6w5','y6z4')])
    run(7,3,[('y2w5 + z6w4','z6w5')])
