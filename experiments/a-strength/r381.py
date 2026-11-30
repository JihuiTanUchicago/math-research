# r381.py (round 365): exact H-invariant decompositions Q_p = sum_{j<p} h^j(A_1 B_1 + ... + A_k B_k) + e extra products,
# h = translation by the codeword with parameters (s1, s2): shifts (s1, s2, s1+s2, s1+lam*s2).  CryptoMiniSat, native XOR.
# usage: python3 r381.py p lam s1 s2 k e time [seed]
import sys,time,json
from itertools import combinations
import pycryptosat
p,lam,s1,s2,k,e=[int(a) for a in sys.argv[1:7]]; TL=float(sys.argv[7])
n=4*p; sh=(s1%p,s2%p,(s1+s2)%p,(s1+lam*s2)%p)
act=lambda v,j:(v//p)*p+(v%p+j*sh[v//p])%p
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
def AND(x,y):
    z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
pairs=list(combinations(range(n),2)); pid={pr:i for i,pr in enumerate(pairs)}
A=[[new() for _ in pairs] for _ in range(k+e)]; B=[[new() for _ in pairs] for _ in range(k+e)]
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p)) for a in range(p) for b in range(p)}
def terms(i,m):
    m=sorted(m); a,b,c,d=m; out=[]
    for u,v in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        out.append(AND(A[i][pid[u]],B[i][pid[v]])); out.append(AND(A[i][pid[v]],B[i][pid[u]]))
    return out
seen=set(); neq=0
for m in combinations(range(n),4):
    fm=frozenset(m)
    if fm in seen: continue
    orb=[frozenset(act(v,j) for v in m) for j in range(p)]; orbset=set(orb); seen|=orbset
    ts=[]
    for i in range(k):
        for mo in orbset: ts+=terms(i,mo)
    if len(orbset)<p:      # cannot happen for p prime unless fixed; guard
        pass
    if e==0:
        S.add_xor_clause(ts,(fm in Q)); neq+=1
    else:
        so=new(); S.add_xor_clause(ts+[so],False)
        for mo in orbset:
            te=[so]
            for i in range(k,k+e): te+=terms(i,mo)
            S.add_xor_clause(te,(mo in Q)); neq+=1
t0=time.time(); sat,sol=S.solve()
print('p',p,'lambda',lam,'shift',sh,'orbit products k',k,'extra',e,'total products',p*k+e,'vars',nv[0],'equations',neq,'->',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'%.0fs'%(time.time()-t0),flush=True)
if sat:
    nm=lambda v:'xyzw'[v//p]+str(v%p); prods=[]
    for i in range(k+e):
        F=[pr for pr in pairs if sol[A[i][pid[pr]]]]; G=[pr for pr in pairs if sol[B[i][pid[pr]]]]
        for j in (range(p) if i<k else [0]):
            prods.append([[nm(act(u,j))+nm(act(v,j)) for u,v in F],[nm(act(u,j))+nm(act(v,j)) for u,v in G]])
    fn='witness_h_lam%d_p%d_%d.json'%(lam,p,len(prods)); json.dump({'p':p,'lambda':lam,'products':prods},open(fn,'w')); print('witness written',fn)
