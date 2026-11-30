# r382.py (round 367): restricted exact invariant decompositions (LB34 shape), CryptoMiniSat native XOR.
# Orbit products: factors use cross-type monomials only (xy,xz,xw,yz,yw,zw). Free (correction) products: A in span{x_a x_b},
# B in span of pure pairs (yz,yw,zw,yy,zz,ww).  Q_p = sum_{j<p} h^j(sum_{i<k} A_i B_i) + sum_{i<e} C_i D_i.
# r397.py (round 385): r382 with richer classes. usage: p lam s1 s2 k e time ORB FREE
#  ORB: 'lin' (cross only, as r382) or 'xx' (A factors may also contain x-x monomials)
#  FREE: 'xxpure' (as r382), 'cross' (both factors general cross + xx), 'lin' (A cross incl x, B pure)
import sys,time,json
from itertools import combinations
import pycryptosat
p,lam,s1,s2,k,e=[int(a) for a in sys.argv[1:7]]; TL=float(sys.argv[7]); ORB=sys.argv[8]; FREE=sys.argv[9]
n=4*p; sh=(s1%p,s2%p,(s1+s2)%p,(s1+lam*s2)%p)
act=lambda v,j:(v//p)*p+(v%p+j*sh[v//p])%p
grp=lambda v:v//p
allp=list(combinations(range(n),2))
crossP=[u for u in allp if grp(u[0])!=grp(u[1])]
xxP=[u for u in allp if grp(u[0])==0 and grp(u[1])==0]
pureP=[u for u in allp if grp(u[0])>0 and grp(u[1])>0]
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
def AND(x,y):
    z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
prods=[]
allcross=crossP+xxP
for i in range(k): prods.append(('orb',{u:new() for u in (allcross if ORB=='xx' else crossP)},{u:new() for u in crossP}))
for i in range(e):
    if FREE=='xxpure': prods.append(('free',{u:new() for u in xxP},{u:new() for u in pureP}))
    elif FREE=='cross': prods.append(('free',{u:new() for u in allcross},{u:new() for u in allcross+[q for q in pureP if q not in crossP]}))
    else: prods.append(('free',{u:new() for u in crossP},{u:new() for u in pureP}))
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p)) for a in range(p) for b in range(p)}
orbterms={}; freeterms={}
for kind,A,B in prods:
    for u,a in A.items():
        for v,b in B.items():
            if set(u)&set(v): continue
            m=frozenset(u+v); t=AND(a,b)
            (orbterms if kind=='orb' else freeterms).setdefault(m,[]).append(t)
def orbit(m): return frozenset(frozenset(act(v,j) for v in m) for j in range(p))
mons=set(orbterms)|set(freeterms)|Q
done=set(); neq=0
for m in mons:
    if m in done: continue
    O=orbit(m); done|=O
    ts=[t for mo in O for t in orbterms.get(mo,[])]
    if e==0 or not any(mo in freeterms for mo in O):
        rhs=any(mo in Q for mo in O)
        if not ts and not rhs: continue
        if not ts and rhs: print('infeasible: orbit of',sorted(m),'not reachable'); sys.exit()
        S.add_xor_clause(ts,rhs); neq+=1
    else:
        so=new(); S.add_xor_clause(ts+[so],False)
        for mo in O: S.add_xor_clause([so]+freeterms.get(mo,[]),mo in Q); neq+=1
t0=time.time(); sat,sol=S.solve()
print('p',p,'lambda',lam,'shift',sh,'k',k,'e',e,'total',p*k+e,'vars',nv[0],'equations',neq,'->',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'%.0fs'%(time.time()-t0),flush=True)
if sat:
    nm=lambda v:'xyzw'[v//p]+str(v%p); out=[]
    for kind,A,B in prods:
        F=[u for u in A if sol[A[u]]]; G=[u for u in B if sol[B[u]]]
        for j in (range(p) if kind=='orb' else [0]):
            out.append([[nm(act(u[0],j))+nm(act(u[1],j)) for u in F],[nm(act(u[0],j))+nm(act(u[1],j)) for u in G]])
    fn='witness_r397_%s_%s_lam%d_p%d_%d.json'%(ORB,FREE,lam,p,len(out)); json.dump({'p':p,'lambda':lam,'products':out},open(fn,'w')); print('witness written',fn)
