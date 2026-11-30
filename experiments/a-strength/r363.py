# r363.py (round 356): k = 2 products per orbit. Rows covered = {a : T_a in sum_i Tr(W P_i) + Tr(W P'_i)}, with Tr(sum_i P_i P'_i) = 0.
# Mode A (pool): combine two individually valid pairs. Mode B (joint): pairs whose quartic traces are equal and nonzero.
# usage: python3 r363.py p lambda trials seed smax
import sys,random
p=int(sys.argv[1]); lam=int(sys.argv[2]); N=int(sys.argv[3]); rnd=random.Random(int(sys.argv[4])); smax=int(sys.argv[5])
n=3*p; sh=(1,1,lam)
def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
def canon(mon): return min(tuple(sorted(tr(v,j) for v in mon)) for j in range(p))
cid={}
def oid(mon):
    c=canon(mon)
    if c not in cid: cid[c]=len(cid)
    return cid[c]
def span_gens(Pq):
    out=[]
    for v in range(n):
        m=0
        for (a,b) in Pq:
            if v!=a and v!=b: m^=1<<oid((v,a,b))
        if m: out.append(m)
    return out
def qtrace(P,P2):
    acc={}
    for (a,b) in P:
        for (c,d) in P2:
            if len({a,b,c,d})==4:
                k=canon((a,b,c,d)); acc[k]=acc.get(k,0)^1
    return frozenset(k for k,v in acc.items() if v)
Trow=[1<<oid((0,p+a,2*p+a)) for a in range(p)]
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
def rows(gens):
    basis=[]
    def red(v):
        for b in basis: v=min(v,v^b)
        return v
    for g in gens:
        x=red(g)
        if x: basis.append(x)
    return [a for a in range(p) if red(Trow[a])==0]
pool=[]; byq={}
for it in range(N):
    P=tuple(rnd.sample(cross,rnd.randint(1,smax))); P2=tuple(rnd.sample(cross,rnd.randint(1,smax)))
    q=qtrace(P,P2); g=span_gens(P)+span_gens(P2)
    if not q: pool.append((P,P2,g,len(rows(g))))
    elif len(q)<=6: byq.setdefault(q,[]).append((P,P2,g))
nm=lambda i:'yzw'[i//p]+str(i%p)
fmt=lambda P:' + '.join(nm(a)+nm(b) for a,b in sorted(P))
histA={}; best=0; sup=0
M=min(len(pool),1500)
for i in range(M):
    for j in range(i+1,M):
        r=rows(pool[i][2]+pool[j][2]); m=len(r); histA[m]=histA.get(m,0)+1
        if m>pool[i][3]+pool[j][3]: sup+=1
        if m>best:
            best=m; print('A rows',r,'|',fmt(pool[i][0]),'|',fmt(pool[i][1]),'||',fmt(pool[j][0]),'|',fmt(pool[j][1]),flush=True)
histB={}; bestB=0; nB=0
for q,L in byq.items():
    for i in range(len(L)):
        for j in range(i+1,min(len(L),i+40)):
            r=rows(L[i][2]+L[j][2]); m=len(r); histB[m]=histB.get(m,0)+1; nB+=1
            if m>bestB:
                bestB=m; print('B rows',r,'|',fmt(L[i][0]),'|',fmt(L[i][1]),'||',fmt(L[j][0]),'|',fmt(L[j][1]),flush=True)
print('lambda',lam,'p',p,'trials',N,'pool',len(pool),'A (two valid pairs) histogram',dict(sorted(histA.items())),'superadditive cases',sup,'| B (joint, equal nonzero traces) combos',nB,'histogram',dict(sorted(histB.items())))
