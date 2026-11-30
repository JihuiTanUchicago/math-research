# r365.py (round 356): structured family for lambda = 3, two products per orbit:
# P1 = y0 w0, P1' = y0 z_g ; P2 = y_b w0 + z_c w_e, P2' = z_c w0.  Enumerate (g,b,c,e); list those covering >= 5 rows.
import sys
p=int(sys.argv[1]); lam=int(sys.argv[2]) if len(sys.argv)>2 else 3
n=3*p; sh=(1,1,lam)
def tr(v,j): G=v//p; return G*p+(v%p+j*sh[G])%p
def canon(mon): return min(tuple(sorted(tr(v,j) for v in mon)) for j in range(p))
cid={}
def oid(mon):
    c=canon(mon)
    if c not in cid: cid[c]=len(cid)
    return cid[c]
def gens(Pq):
    out=[]
    for v in range(n):
        m=0
        for (a,b) in Pq:
            if v!=a and v!=b: m^=1<<oid((v,a,b))
        if m: out.append(m)
    return out
Trow=[1<<oid((0,p+a,2*p+a)) for a in range(p)]
def rows(gs):
    basis=[]
    def red(v):
        for b in basis: v=min(v,v^b)
        return v
    for g in gs:
        x=red(g)
        if x: basis.append(x)
    return [a for a in range(p) if red(Trow[a])==0]
Y=lambda i:i%p; Z=lambda i:p+i%p; W=lambda i:2*p+i%p
hist={}; sols=[]
for g in range(p):
    G1=gens([(Y(0),W(0))])+gens([(Y(0),Z(g))])
    for b in range(1,p):
        for c in range(p):
            for e in range(1,p):
                r=rows(G1+gens([(Y(b),W(0)),(Z(c),W(e))])+gens([(Z(c),W(0))]))
                hist[len(r)]=hist.get(len(r),0)+1
                if len(r)>=5: sols.append((g,b,c,e,r))
print('p',p,'lambda',lam,'histogram',dict(sorted(hist.items())),'solutions with >= 5 rows:',len(sols))
for s in sols[:40]: print('  g,b,c,e =',s[:4],'rows',s[4])
