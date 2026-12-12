#!/usr/bin/env python3
"""Audit run 185: papers/partition_rank_hardness.tex, Propositions R138, R145, R146/R147 (combinatorial parts).
Standard library only. Usage: python3 audits/scripts/audit_prk_paper_sec11b.py"""
import random, itertools
random.seed(185)

# ---------- T1: Proposition R138, the explicit maps ----------
u=(1,0,0,0,0); v=(1,0,1,1,1); u1=(0,0,1,0,1); v1=(0,1,1,0,1); w=(0,0,1,1,1); w1=(0,1,0,1,0)
def r1(a,b,c):
    return {(i,j,k):a[i]*b[j]*c[k] for i in range(5) for j in range(5) for k in range(5) if a[i]*b[j]*c[k]}
def add(*ts):
    o={}
    for t in ts:
        for k,x in t.items():
            o[k]=o.get(k,0)+x
    return {k:x for k,x in o.items() if x}
S=add(r1(u,u1,w),r1(u,v1,w1),r1(v,u1,w1))
A=add({(i,i,i):1 for i in range(5)},{k:-x for k,x in S.items()})
# W = e0 e0 e1 + e0 e1 e0 + e1 e0 e0 ; bases (e0,e1) -> (u,v), (u',v'), (w',w)
P=[(u,v),(u1,v1),(w1,w)]
imgW=add(*[r1(P[0][i],P[1][j],P[2][k]) for (i,j,k) in [(0,0,1),(0,1,0),(1,0,0)]])
assert imgW==S
assert add(imgW,A)=={(i,i,i):1 for i in range(5)}
print("T1 R138: image of W under the stated maps = S: True ; S + A = <5> over Z: True ; entries of A over Z:",
      sorted(set(A.values())), "; |supp A| =",len(A))

# ---------- supports ----------
def rand_support(n,m):
    """random support: every coordinate value in <= 2 cells, two cells share <= 1 value"""
    Z=[]; cnt=[{},{},{}]
    tries=0
    while len(Z)<n and tries<4000:
        tries+=1
        c=tuple(random.randrange(m) for _ in range(3))
        if c in Z: continue
        if any(cnt[f].get(c[f],0)>=2 for f in range(3)): continue
        if any(sum(c[f]==z[f] for f in range(3))>=2 for z in Z): continue
        Z.append(c)
        for f in range(3): cnt[f][c[f]]=cnt[f].get(c[f],0)+1
    return Z
def nbrs(Z):
    N={z:set() for z in Z}
    for a,b in itertools.combinations(Z,2):
        if any(a[f]==b[f] for f in range(3)): N[a].add(b); N[b].add(a)
    return N
def is_im(I,Z):
    """definition: pairwise distinct coordinates, no other cell of Z in the box"""
    for f in range(3):
        if len({c[f] for c in I})<len(I): return False
    box=[{c[f] for c in I} for f in range(3)]
    Is=set(I)
    return not any(all(z[f] in box[f] for f in range(3)) for z in Z if z not in Is)
def nu(Z):
    best=0
    for r in range(len(Z),0,-1):
        for I in itertools.combinations(Z,r):
            if is_im(I,Z): return r
    return 0
def centres(Z):
    N=nbrs(Z)
    C=set()
    for z in Z:
        if all(any(y[f]==z[f] for y in Z if y!=z) for f in range(3)): C.add(z)
    return C,N
def comps(Z,N):
    seen=set(); out=[]
    for z in Z:
        if z in seen: continue
        st=[z]; comp={z}
        while st:
            a=st.pop()
            for b in N[a]:
                if b not in comp: comp.add(b); st.append(b)
        seen|=comp; out.append(comp)
    return out
def in_class(Z):
    C,N=centres(Z)
    return all(any(c not in C for c in comp) for comp in comps(Z,N))

# ---------- T2: Proposition R145, combinatorial part ----------
nsup=ncen=npairs=ncl=0; char_ok=0
while ncen<400:
    n=random.randint(6,11); Z=rand_support(n,random.randint(4,6))
    if len(Z)<5: continue
    C,N=centres(Z)
    nsup+=1
    # graph characterisation of induced matchings on degree-2 supports
    for r in range(1,4):
        for I in itertools.combinations(Z,r):
            Is=set(I)
            g=all(b not in N[a] for a,b in itertools.combinations(I,2)) and not any(c not in Is and N[c]<=Is for c in C)
            assert g==is_im(I,Z); char_ok+=1
    if in_class(Z):
        # closure under deleting one cell
        for y in Z:
            assert in_class([c for c in Z if c!=y]); ncl+=1
    nZ=None
    for z in C:
        if not any(y not in C for y in N[z]): continue
        if nZ is None: nZ=nu(Z)
        ncen+=1; vals=[]
        for y in N[z]:
            Zy=[c for c in Z if c!=y and not (y in C and c==z)]
            ny=nu(Zy); assert ny<=nZ; vals.append(ny); npairs+=1
        assert max(vals)==nZ
print("T2 R145:",nsup,"random supports;",char_ok,"sets: box definition = graph characterisation;",
      ncl,"single deletions keep the class;",ncen,"centres with a non-centre neighbour,",npairs,
      "pairs (z,y): nu(Z_y) <= nu(Z) and max_y nu(Z_y) = nu(Z): all True")

# ---------- T3: Proposition R146 / R147 ----------
def perfect_by_conflicts(Z):
    groups={}
    for c in Z: groups.setdefault(c[0],[]).append(c)
    conf=set()
    for a,b in itertools.combinations(Z,2):
        if a[1]==b[1] or a[2]==b[2]: conf.add(frozenset((a,b)))
    for y in Z:
        us=[c for c in Z if c!=y and c[1]==y[1]]; vs=[c for c in Z if c!=y and c[2]==y[2]]
        for a in us:
            for b in vs: conf.add(frozenset((a,b)))
    for pick in itertools.product(*groups.values()):
        if not any(frozenset((a,b)) in conf for a,b in itertools.combinations(pick,2)): return True
    return False
def perfect_brute(Z):
    d=len({c[0] for c in Z})
    return any(is_im(I,Z) for I in itertools.combinations(Z,d))
n3=yes=0; n4=0
for _ in range(1500):
    Z=rand_support(random.randint(4,11),random.randint(3,6))
    if not Z: continue
    a=perfect_by_conflicts(Z); b=perfect_brute(Z); assert a==b; n3+=1; yes+=a
    if n4<300:
        d=len({c[0] for c in Z}); nZ=nu(Z); vals=sorted({c[0] for c in Z})
        for k in range(0,d+1):
            rhs=any(perfect_by_conflicts([c for c in Z if c[0] not in U]) if k<d else True
                    for U in itertools.combinations(vals,k))
            assert (nZ>=d-k)==rhs
        n4+=1
print("T3 R146 (i): conflict-graph criterion = brute force on",n3,"supports (",yes,"with a perfect induced matching );",
      "R147 (ii): nu_ind >= d - k iff k groups can be removed, all k, on",n4,"supports: True")
