# r439.py (round 432): build a full decomposition of Q_p from given orbit products (pure parts) + row-shift copies,
# solve the linear parts row by row, add monomial rows and grouped corrections, write witness JSON for r372.py.
# usage: python3 r439.py p lam spec shifts out.json
import sys,json,random
p,lam=int(sys.argv[1]),int(sys.argv[2]); groups=[(g.split('@')[0],[int(x) for x in g.split('@')[1].split(',')]) for g in sys.argv[3].split('#')]; out=sys.argv[4]
G={'y':0,'z':1,'w':2}; sh=(1,1,lam); n=3*p
def var(s): return G[s[0]]*p+int(s[1:])%p
def name(v): return 'yzw'[v//p]+str(v%p)
def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
def rowshift(v,s): g=v//p; return v if g==0 else g*p+(v%p+s)%p   # y fixed, z,w shifted by s
prods=[]
for spec,shifts in groups:
    base=[]
    for part in spec.split(';'):
        a,b=part.split('|')
        base.append(([tuple(var(t) for t in m.split('*')) for m in a.split('+')],[tuple(var(t) for t in m.split('*')) for m in b.split('+')]))
    for s in shifts:
        for Pp,P in base: prods.append(([tuple(rowshift(v,s) for v in m) for m in Pp],[tuple(rowshift(v,s) for v in m) for m in P]))
cc={}
def canon(mon):
    mon=tuple(sorted(mon)); c=cc.get(mon)
    if c is None:
        T=[tuple(sorted(tr(v,j) for v in mon)) for j in range(p)]; c=min(T)
        for t in T: cc[t]=c
    return c
cid={}
def bit(c):
    if c not in cid: cid[c]=len(cid)
    return 1<<cid[c]
def trvec(t,Q):
    x=0
    for m in Q:
        if t not in m: x^=bit(canon((t,)+m))
    return x
# unknowns: for product i: l_i (n coords, pairs with P_i) and m_i (n coords, pairs with P'_i)
cols=[]
for i,(Pp,P) in enumerate(prods):
    for t in range(n): cols.append(('l',i,t,trvec(t,P)))
    for t in range(n): cols.append(('m',i,t,trvec(t,Pp)))
# elimination with tracking
basis={}  # lead -> (vec, combo bitmask over cols)
for ci,(_,_,_,v) in enumerate(cols):
    x=v; comb=1<<ci
    while x:
        h=x.bit_length()-1
        if h in basis: bv,bc=basis[h]; x^=bv; comb^=bc
        else: basis[h]=(x,comb); break
def solve(target):
    x=target; comb=0
    while x:
        h=x.bit_length()-1
        if h not in basis: return None
        bv,bc=basis[h]; x^=bv; comb^=bc
    return comb
L={}; M={}  # (a,i) -> set of variables
covered=[]
for a in range(p):
    tgt=bit(canon((0,p+a,2*p+a)))
    comb=solve(tgt)
    if comb is None: continue
    covered.append(a)
    for ci in range(len(cols)):
        if comb>>ci&1:
            kind,i,t,_=cols[ci]
            (L if kind=='l' else M).setdefault((a,i),set()).symmetric_difference_update({t})
# check row by row: the x-linear part for row a must be T_a; uncovered rows get monomial products
products=[]
def xs(a): return 'x%d'%a
for i,(Pp,P) in enumerate(prods):
    for j in range(p):
        A=[name(tr(u,j))+name(tr(v,j)) for (u,v) in Pp]+[xs(a)+name(tr(t,j)) for (a,ii),S in L.items() if ii==i for t in S]
        B=[name(tr(u,j))+name(tr(v,j)) for (u,v) in P]+[xs(a)+name(tr(t,j)) for (a,ii),S in M.items() if ii==i for t in S]
        products.append((A,B))
unc=[a for a in range(p) if a not in covered]
for a in unc:
    for b in range(p): products.append(([xs(a)+'y%d'%b],['z%dw%d'%((a+b)%p,(a+lam*b)%p)]))
# x-degree-2 residual: N_{aa'} = sum_i Tr(l_{a,i} m_{a',i} + l_{a',i} m_{a,i}) as a set of quadratic monomials
def Tr2(S1,S2):
    out=set()
    for u in S1:
        for v in S2:
            if u==v: continue
            for j in range(p): out^={frozenset((tr(u,j),tr(v,j)))}
    return out
N={}
for ai,a in enumerate(covered):
    for a2 in covered[ai+1:]:
        q=set()
        for i in range(len(prods)):
            q^=Tr2(L.get((a,i),()),M.get((a2,i),())); q^=Tr2(L.get((a2,i),()),M.get((a,i),()))
        if q: N.setdefault(frozenset(q),[]).append((a,a2))
for q,pairs in N.items():
    products.append(([xs(a)+xs(a2) for a,a2 in pairs],[''.join(name(v) for v in sorted(mn)) for mn in q]))
json.dump({'p':p,'lambda':lam,'products':products},open(out,'w'))
print('p',p,'lambda',lam,'orbit products',len(prods),'covered rows',len(covered),covered,'monomial rows',len(unc),'distinct corrections',len(N),'TOTAL',len(prods)*p+len(unc)*p+len(N))
