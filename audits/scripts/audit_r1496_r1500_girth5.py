# Auditor (run 115): independent checks for Sections 358 to 362 of
# proofs/MILESTONE_B_FILTERS_CLAUDE.md (R539 to R543).
#  (a) the N = 10 counterexample of 360.1: N_bad, P1, P2, c at (1, 2), from the definitions of R531;
#  (b) Lemma GIRTH5 (360.2) on random girth >= 5 graphs and the Petersen graph;
#  (c) Lemma 359.3: every j = 1 configuration has >= 2 one-swap candidates (random graphs);
#  (d) Lemma EXPAND (362.1): |E(B_e)| for girth >= 5 and the q^2 coefficient of the j = 1 margin,
#      the latter from exact polynomials on small graphs.
# python3 audit_r1496_r1500_girth5.py
import itertools, random
from fractions import Fraction
def rank(rows):
    rows=list(rows); r=0
    for i in range(len(rows)):
        if not rows[i]: continue
        low=rows[i]&-rows[i]; r+=1
        for k in range(i+1,len(rows)):
            if rows[k]&low: rows[k]^=rows[i]
    return r
def mk(n,edges):
    a=[0]*n
    for u,v in edges: a[u]|=1<<v; a[v]|=1<<u
    return a
def rS(a,S):
    return rank([a[i]&S for i in range(len(a)) if S>>i&1])
def counts(a,j,m):
    n=len(a); E=[(u,v) for u in range(n) for v in range(u+1,n) if a[u]>>v&1]
    P1=P2=NB=0
    for Z in itertools.combinations(range(n),m):
        Zm=sum(1<<x for x in Z)
        if rS(a,Zm)!=2*j: continue
        for z in Z:
            for w in range(n):
                if not Zm>>w&1 and a[z]>>w&1 and rS(a,Zm|1<<w)==2*j: P1+=1
    for u,v in E:
        rest=[x for x in range(n) if x!=u and x!=v]
        for W in itertools.combinations(rest,m):
            Wm=sum(1<<x for x in W); rw=rS(a,Wm)
            if rw not in (2*j,2*j-2): continue
            ru=rS(a,Wm|1<<u|1<<v)
            if rw==2*j and ru==2*j: P2+=1
            if rw==2*j-2 and ru==2*j+2: NB+=1
    # closed form (i) of R531
    f=lambda S: rS(a,S)>=2*j
    g=lambda S: rS(a,S)>=2*j+2
    e=lambda S: sum(1 for u,v in E if S>>u&1 and S>>v&1)
    msk=lambda T: sum(1<<x for x in T)
    c=sum((len(E)-e(msk(Z))) for Z in itertools.combinations(range(n),m) if f(msk(Z)))
    c-=2*sum(e(msk(U)) for U in itertools.combinations(range(n),m+1) if g(msk(U)))
    c-=sum(e(msk(U)) for U in itertools.combinations(range(n),m+2) if g(msk(U)))
    return P1,P2,NB,c
# (a)
s="01 03 05 07 14 15 16 19 25 26 27 28 34 37 38 46 48 58 67 69"
a=mk(10,[(int(x[0]),int(x[1])) for x in s.split()])
P1,P2,NB,c=counts(a,1,2)
print("(a) N=10 graph: degrees",[bin(x).count('1') for x in a],"N_bad",NB,"P1",P1,"P2",P2,"c",c,"P1+P2-N_bad",P1+P2-NB)
bad=[(m,)+counts(a,1,m) for m in range(0,7)]
print("    all (1,m):",[(m,p1+p2-nb) for m,p1,p2,nb,cc in bad], "closed form agrees:",all(p1+p2-nb==cc for m,p1,p2,nb,cc in bad))
# (b)
def girth_ok(n,adj,u,v):
    # adding uv keeps girth >= 5 iff dist(u,v) >= 4
    d={u:0}; fr=[u]
    for step in range(3):
        nf=[]
        for x in fr:
            for y in adj[x]:
                if y not in d: d[y]=step+1; nf.append(y)
        fr=nf
    return v not in d
def rand_g5(n,maxdeg,rnd):
    adj=[set() for _ in range(n)]; pairs=[(u,v) for u in range(n) for v in range(u+1,n)]; rnd.shuffle(pairs)
    for u,v in pairs:
        if len(adj[u])<maxdeg and len(adj[v])<maxdeg and girth_ok(n,adj,u,v): adj[u].add(v); adj[v].add(u)
    return [(u,v) for u in range(n) for v in adj[u] if u<v]
rnd=random.Random(115)
pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
tests=[("Petersen",10,pet)]+[("g5 n=%d D=%d"%(n,D),n,rand_g5(n,D,rnd)) for n in (10,11,12,13,14) for D in (3,4,5) for _ in range(2)]
okb=True; neg=0
for name,n,E in tests:
    a=mk(n,E); d=[bin(x).count('1') for x in a]
    P1,P2,NB,c=counts(a,1,2)
    f1=sum(x*(x-1) for x in d); f2=sum((d[u]-1)*(d[v]-1) for u,v in E)
    if not (P2==0 and NB==f2 and P1==f1 and c==f1-f2): okb=False; print("  MISMATCH",name,P1,P2,NB,c,f1,f2)
    if c<0: neg+=1
    if name=="Petersen": print("(b) Petersen: P1,P2,N_bad,c =",P1,P2,NB,c)
print("(b) GIRTH5 formulas hold on",len(tests),"graphs:",okb,"; graphs with c(1,2) < 0:",neg)
# (c)
minc=99; nconf=0
for t in range(300):
    n=rnd.choice([6,7,8,9]); p=rnd.choice([0.2,0.35,0.5,0.7])
    E=[(u,v) for u in range(n) for v in range(u+1,n) if rnd.random()<p]; a=mk(n,E)
    for m in range(1,n-1):
        for u,v in E:
            rest=[x for x in range(n) if x!=u and x!=v]
            for W in itertools.combinations(rest,m):
                Wm=sum(1<<x for x in W)
                if rS(a,Wm)!=0 or rS(a,Wm|1<<u|1<<v)!=4: continue
                nconf+=1; cand=set()
                for x in W:
                    for y in (u,v):
                        Z=Wm^(1<<x)|(1<<y)
                        if rS(a,Z)!=2: continue
                        for z in range(n):
                            if Z>>z&1:
                                for w in range(n):
                                    if not Z>>w&1 and a[z]>>w&1 and rS(a,Z|1<<w)==2: cand.add((Z,z,w))
                minc=min(minc,len(cand))
print("(c) j=1 configurations tested:",nconf,"minimum number of one-swap candidates:",minc)
# (d)
def schur(a,u,v):
    n=len(a); b=[0]*n
    for x in range(n):
        if x in (u,v): continue
        r=a[x]
        if a[x]>>u&1: r^=a[v]
        if a[x]>>v&1: r^=a[u]
        b[x]=r&~(1<<u)&~(1<<v)
    return b
okd=True; ne=0
for name,n,E in tests:
    a=mk(n,E); d=[bin(x).count('1') for x in a]
    for u,v in E:
        b=schur(a,u,v); eb=sum(bin(x).count('1') for x in b)//2
        ne+=1
        if eb!=len(E)-d[u]-d[v]+1+(d[u]-1)*(d[v]-1): okd=False
        if len(E)-1-eb!=1-(d[u]-2)*(d[v]-2): okd=False
print("(d) |E(B_e)| formula and coefficient 1-(d_u-2)(d_v-2) on",ne,"pivots of girth-5 graphs:",okd)
# exact polynomial margin at j=1 on arbitrary small graphs: coefficient of q^2
def edge_poly(a,verts):
    # P(G[S] has an edge) as list of coefficients in q, S q-random subset of verts
    k=len(verts); co=[0]*(k+1)
    for T in range(1<<k):
        S=sum(1<<verts[i] for i in range(k) if T>>i&1)
        if any(a[x]&S for x in verts if S>>x&1):
            m=bin(T).count('1')
            # q^m (1-q)^(k-m)
            for i in range(k-m+1):
                co[m+i]+=(-1)**i*__import__('math').comb(k-m,i)
    return co
okq=True; nq=0
for t in range(40):
    n=rnd.choice([5,6,7,8]); E=[(u,v) for u in range(n) for v in range(u+1,n) if rnd.random()<0.4]
    if not E: continue
    a=mk(n,E); pa=edge_poly(a,list(range(n)))
    for u,v in E:
        b=schur(a,u,v); verts=[x for x in range(n) if x not in (u,v)]
        pb=edge_poly(b,verts)+[0,0]
        # margin = pa - q^2 - (1-q^2) pb
        mg=[pa[i]-(1 if i==2 else 0)-pb[i]+(pb[i-2] if i>=2 else 0) for i in range(n+1)]
        eb=sum(bin(x).count('1') for x in b)//2
        nq+=1
        if not (mg[0]==0 and mg[1]==0 and mg[2]==len(E)-1-eb): okq=False
print("(d) exact j=1 margin: q^0, q^1 coefficients 0 and q^2 coefficient |E|-1-|E(B_e)| on",nq,"pivots:",okq)
