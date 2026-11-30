# r394.py (round 380): closed-form "LB34 minus one" for p = 1 mod 3, built WITHOUT any solver.
# LB34 (owner's construct.py): triples at r = 3j (rows r, r+1, r+2) and the monomial row 3k (k = floor(p/3)).
# Change: in the r = 0 triple remove x0 y_b from A_b and x0 w_{2b+2} from B_b;
#         in the monomial row product add x0 w_{3k+2b} to A_b and x1 y_b to B_b.
# Corrections: rank factorization of the x-degree-2 residual; then full expansion against Q_p.
import sys
sys.path.insert(0,'/home/claude/math-research/experiments/exterior-lb/r034_generalization')
import construct as C
def lin(p,g,i): return 1<<(g*p+i%p)
def mulset(A,B):
    out=set()
    for a in A:
        for b in B:
            if not a&b: out^={a|b}
    return out
def build(p,variant=True):
    k,rem=divmod(p,3); assert rem==1
    x=lambda a:lin(p,0,a); y=lambda b:lin(p,1,b); z=lambda c:lin(p,2,c); w=lambda d:lin(p,3,d)
    prods=[]
    for j in range(k):
        f,_=C.triple(p,3*j); prods+= [(set(A),set(B)) for A,B in f]
    if variant:
        for b in range(p):
            A,B=prods[b]; A^={x(0)|y(b)}; B^={x(0)|w(2*b+2)}
    for b in range(p):
        A={x(3*k)|y(b)}; B={z(3*k+b)|w(3*k+2*b)}
        if variant: A^={x(0)|w(3*k+2*b)}; B^={x(1)|y(b)}
        prods.append((A,B))
    return prods
def corrections(p,prods):
    xm=(1<<p)-1
    tot=set()
    for A,B in prods: tot^=mulset(A,B)
    Q=set(C.target(p))
    R=tot^Q
    bad=[q for q in R if bin(q&xm).count('1')!=2]
    rows={}
    for q in R: rows.setdefault(q&xm,set()).symmetric_difference_update({q>>p})
    pid={}; inv=[]
    for xs in rows:
        for c in rows[xs]:
            if c not in pid: pid[c]=len(pid); inv.append(c)
    basis=[]
    for xs in rows:
        v=sum(1<<pid[c] for c in rows[xs])
        for b in basis: v=min(v,v^b)
        if v:
            hb=v.bit_length()-1
            basis=[b^v if b>>hb&1 else b for b in basis]; basis.append(v)
    piv=[(b.bit_length()-1,i) for i,b in enumerate(basis)]
    xi=[set() for _ in basis]
    for xs in rows:
        v=sum(1<<pid[c] for c in rows[xs])
        for hb,i in sorted(piv,reverse=True):
            if v>>hb&1: v^=basis[i]; xi[i]^={xs}
        assert v==0
    corr=[(xi[i],{inv[t]<<p for t in range(len(inv)) if basis[i]>>t&1}) for i in range(len(basis))]
    return corr,len(bad)
if __name__=='__main__':
    for p in [int(a) for a in sys.argv[1:]]:
        prods=build(p); corr,bad=corrections(p,prods)
        tot=set()
        for A,B in prods+corr: tot^=mulset(A,B)
        ok=(tot==set(C.target(p)))
        k=p//3; lb34=(k+1)*p+k+2
        print('p',p,'orbit-type products',len(prods),'non-x2 residual terms',bad,'corrections',len(corr),'total',len(prods)+len(corr),'LB34',lb34,'full expansion equals Q_p:',ok,flush=True)

# ---- p = 2 mod 3 (round 380): changes read off from the minimal SAT solution at p = 11 ----
def build2(p):
    k,rem=divmod(p,3); assert rem==2 and k>=2
    x=lambda a:lin(p,0,a); y=lambda b:lin(p,1,b); w=lambda d:lin(p,3,d)
    prods=[]
    for j in range(k):
        f,_=C.triple(p,3*j); prods+= [(set(A),set(B)) for A,B in f]
    f,_=C.triple(p,3*k,three=False); prods+= [(set(A),set(B)) for A,B in f]
    r=3*k
    for b in range(p):
        A,B=prods[b]; A^={x(0)|y(b),x(0)|y(b+1)}; B^={x(0)|y(b-1),x(0)|w(2*b+2)}          # r = 0 triple
        A,B=prods[p+b]; A^={x(3)|y(b)}; B^={x(3)|w(2*b+5)}                                  # r = 3 triple
        A,B=prods[k*p+b]; A^={x(0)|w(r+2*b+2)}; B^={x(r)|y(b)}                             # pair r = p-2
    return prods
def run2(p):
    prods=build2(p); corr,bad=corrections(p,prods)
    tot=set()
    for A,B in prods+corr: tot^=mulset(A,B)
    ok=(tot==set(C.target(p))); k=p//3; lb34=(k+1)*p+k+2
    print('p',p,'(p = 2 mod 3) orbit-type products',len(prods),'non-x2 residual terms',bad,'corrections',len(corr),'total',len(prods)+len(corr),'LB34',lb34,'full expansion equals Q_p:',ok,flush=True)

# ---- explicit corrections for p = 2 mod 3 (section 34), no rank factorization ----
def explicit2(p):
    k=p//3; x=lambda a:lin(p,0,a); y=lambda b:lin(p,1,b); w=lambda d:lin(p,3,d)
    T=lambda c:{y(b)|w(2*b+c) for b in range(p)}
    R02=lambda r:T(r+2)^T(r+4)
    R12={w(t)|w(t+1) for t in range(p)}
    corr=[({x(0)|x(2),x(3)|x(4),x(0)|x(p-2)},T(2))]
    for j in range(1,k): corr.append(({x(3*j)|x(3*j+2),x(3*j+3)|x(3*j+4)},R02(3*j)))
    corr.append(({x(3*j+1)|x(3*j+2) for j in range(k)}|{x(0)|x(p-1)},R12))
    prods=build2(p); tot=set()
    for A,B in prods+corr: tot^=mulset(A,B)
    print('p',p,'explicit corrections',len(corr),'total',len(prods)+len(corr),'full expansion equals Q_p:',tot==set(C.target(p)),flush=True)
