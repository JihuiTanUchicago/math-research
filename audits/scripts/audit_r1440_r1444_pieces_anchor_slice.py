#!/usr/bin/env python3
# Second AI audit, run 109: Sections 301 to 305 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
# (R483 PIECES, R484 ANCHOR, R485 CAL, R486 SLICE-RECORD, R487 SLICE-BREAK). Standard library only.
import math, itertools, random
from math import log, exp, comb, lgamma

def lff(logn, n_is_big, x, a):
    # log of falling factorial [x]_a ; for x = n = 2^bits (huge) use a*log n (relative error < a^2/n)
    if n_is_big: return a*logn
    return sum(log(x-i) for i in range(a))

print("A. Table R483 (iv): exponent x = log_n(1/N*_c), N*_c = [k]_c/([n]_c p^C(c,2)), p from C(n,k)p^C(k,2)=1")
def setup(bits):
    L=bits*log(2); k=int(round(L)); M=k*(k-1)//2
    lp=-(k*L-lgamma(k+1))/M      # log p ; [n]_k = n^k up to 1 + O(k^2/n)
    return L,k,lp
for bits in (64,256,1024):
    L,k,lp=setup(bits)
    cs=[1,2,3,4,int(round(math.sqrt(k)))]
    xs=[round(-(lff(0,False,k,c)-c*L-lp*(c*(c-1)//2))/L,2) for c in cs]
    # where does N*_c stop decreasing in c ?
    prev=None; turn=None
    for c in range(1,k+1):
        v=lff(0,False,k,c)-c*L-lp*(c*(c-1)//2)
        if prev is not None and v>prev and turn is None: turn=c
        prev=v
    print(" bits",bits,"k",k,"p %.3f"%exp(lp),"c",cs,"x",xs,"| N*_c decreasing for c <",turn,"(k/2 = %.1f)"%(k/2))

print("B. Table R484 (iv): anchor recursion")
for bits in (64,256,1024):
    L,k,lp=setup(bits)
    lnj=L; kj=k; tot=0.0; steps=0
    while kj>=2 and lnj>log(kj):
        tot+=(2*lnj-log(2))-log(kj*(kj-1)/2); steps+=1
        lnj+=2*lp; kj-=2
    print(" bits",bits,"k",k,"steps",steps,"x %.2f"%(tot/L),"k/4 = %.2f"%(k/4), "first step exponent %.2f"%((2*L-log(2)-log(k*(k-1)/2))/L))

print("C. PIECES (ii): is P[no member clique] <= (1 + D_core) exp(-N p^C(c,2) q) ?  cores = all triangles (c = 3, empty petals, q = 1)")
def tri_free_prob(n,p):
    V=range(n); E=list(itertools.combinations(V,2)); idx={e:i for i,e in enumerate(E)}
    T=[(1<<idx[(a,b)])|(1<<idx[(a,c)])|(1<<idx[(b,c)]) for a,b,c in itertools.combinations(V,3)]
    cnt=[0]*(len(E)+1)
    for g in range(1<<len(E)):
        ok=True
        for t in T:
            if g&t==t: ok=False;break
        if ok: cnt[bin(g).count("1")]+=1
    return cnt,len(E)
cnt,M=tri_free_prob(6,0.5)
print(" triangle-free labelled graphs on 6 vertices:",sum(cnt),"(known value 5789)")
for p in (0.3,0.5,0.7,0.8,0.9,0.95):
    P=sum(c*p**j*(1-p)**(M-j) for j,c in enumerate(cnt))
    N=20; mu=N*p**3; Delta=N*9*p**5      # ordered pairs sharing an edge: each triangle meets 3*(6-3) others in an edge
    D=Delta/mu
    claimed=(1+D)*exp(-mu)
    safe=exp(-mu*mu/(2*(mu+Delta)))
    print("  p=%.2f exact P[off]=%.4e  claimed (1+D)exp(-mu)=%.4e %s | safe Janson exp(-mu/(2(1+D)))=%.4e %s"%(p,P,claimed,"VIOLATED" if P>claimed*(1+1e-12) else "ok",safe,"ok" if P<=safe else "VIOLATED"))
print(" asymptotic form at the section's densities: P[off] >= (1-p)^C(n,2) (empty graph); least n with (1+D)exp(-C(n,3)p^3) < (1-p)^C(n,2):")
for p in (0.145,0.140,0.137):
    n=4
    while True:
        mu=comb(n,3)*p**3; D=3*(n-3)*p*p
        if log(1+D)-mu < comb(n,2)*log(1-p): break
        n+=1
    print("  p=%.3f n=%d"%(p,n))

print("D. Repaired PIECES: cost = P_K[K contains a member] * P[no member clique] <= 2(1+D)/(e m0) * max_i N*_(c_i), exact test, 6 vertices")
random.seed(1)
n=6; V=range(n); E=list(itertools.combinations(V,2)); idx={e:i for i,e in enumerate(E)}
def mask(U): 
    m=0
    for e in itertools.combinations(sorted(U),2): m|=1<<idx[e]
    return m
graphs_by=[[] for _ in range(len(E)+1)]
worst=0.0; tests=0
allU={u:[frozenset(U) for U in itertools.combinations(V,u)] for u in (3,4)}
for trial in range(400):
    c=random.choice((1,2)); u=random.choice((3,4)); k=random.choice((4,5))
    cores=random.sample([frozenset(C) for C in itertools.combinations(V,c)],random.randint(1,6))
    fam={}   # member -> piece index (partition)
    for i,C in enumerate(cores):
        mem=[U for U in allU[u] if C<=U and U not in fam]
        random.shuffle(mem)
        for U in mem[:random.randint(1,max(1,len(mem)))]: fam[U]=i
    pieces={}
    for U,i in fam.items(): pieces.setdefault(i,[]).append(U)
    members=list(fam); masks=[mask(U) for U in members]
    # exact P_K
    PK=sum(1 for K in itertools.combinations(V,k) if any(U<=set(K) for U in members))/comb(n,k)
    # exact off-count by number of edges
    cnt=[0]*(len(E)+1)
    for g in range(1<<len(E)):
        if not any(g&t==t for t in masks): cnt[bin(g).count("1")]+=1
    for p in (0.15,0.4,0.7,0.9):
        Poff=sum(cc*p**j*(1-p)**(len(E)-j) for j,cc in enumerate(cnt))
        mu=len(members)*p**comb(u,2)
        Delta=sum(p**bin(a|b).count("1") for a in masks for b in masks if a!=b and a&b)
        D=Delta/mu
        m0=min(len(v) for v in pieces.values())*p**(comb(u,2)-comb(c,2))
        Nstar=math.perm(k,c)/(math.perm(n,c)*p**comb(c,2))
        bound=2*(1+D)/(math.e*m0)*Nstar
        tests+=1; worst=max(worst,PK*Poff/bound)
        assert PK*Poff<=bound*(1+1e-12),(trial,p)
print(" %d exact tests, no violation; largest cost/bound = %.3f"%(tests,worst))

print("E. ANCHOR (i): window-anchored families do not give an anchored AND (s = 2, window [2,4] for g1; h window [4,8])")
n=7; V=range(1,n+1); E=list(itertools.combinations(V,2)); idx={e:i for i,e in enumerate(E)}
def cl(U):
    m=0
    for e in itertools.combinations(sorted(U),2): m|=1<<idx[e]
    return m
W=cl({3,4,5,6,7})
g1=lambda x: bool(x>>idx[(1,2)]&1) or (x&W==W)
g2=lambda x: bool(x>>idx[(3,4)]&1)
h=lambda x: g1(x) and g2(x)
A1=[set(U) for u in (2,3,4) for U in itertools.combinations(V,u) if g1(cl(U))]
print(" every set of size 2..4 accepted by g1 contains {1,2}:",all({1,2}<=U for U in A1),"(",len(A1),"sets )")
print(" h accepts the clique on {3,4,5,6,7} (size 5 in [4,8]):",h(W),"; it contains {1,2,3,4}:",{1,2,3,4}<={3,4,5,6,7})

print("F. SLICE-BREAK (i),(ii): shift and certificate counts; C'(E(K)) for a slice circuit")
for n in (10**3,10**6,10**12):
    k=int(log(n)); M=n*(n-1)//2; p=exp(-2); m=int(p*M); K2=k*(k-1)//2
    shift=-K2*(M-m)/(m*(M-K2))
    lc=(lgamma(M)-lgamma(m+1)-lgamma(M-m))/log(n)
    vmin=math.ceil((1+math.sqrt(1+8*m))/2)
    print("  n=%g k=%d 1-m/M=%.6f rel.shift=%.2e log_n C(M-1,m)=%.3e ; an m-edge set can live on %d vertices = %.3f n"%(n,k,1-m/M,shift,lc,vmin,vmin/n))
print("  below the slice every threshold literal T_m(x_-e) is 0: on the input E(K) (C(k,2) < m edges) C' equals the circuit with all negated literals set to 0")
