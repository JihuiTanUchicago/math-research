#!/usr/bin/env python3
"""Audit run 210 (audit pass 51). Independent re-check (no code shared with the C program) of single forms printed by
audit_r1785_r1804_pass51_d5.c. Usage: prog c01 c02 c03 c04 c12 c13 c14 c23 c24 c34  (B(e_i,e_j) as integers, d = 5, t = 3).
Prints R_3, corank, supports P (left) and S (right), s, the pushforwards of 1_S on P, number of single repairs and of
repairing pairs by direct rank computation."""
import sys, itertools
d=5; n=32; c=list(map(int,sys.argv[1:11])); pr=[(i,j) for i in range(d) for j in range(i+1,d)]
e={}
for (i,j),w in zip(pr,c): e[i,j]=e[j,i]=w
for i in range(d): e[i,i]=1<<i
def B(x,y):
    r=0
    for i in range(d):
        if x>>i&1:
            for j in range(d):
                if y>>j&1: r^=e[i,j]
    return r
def rank(v):
    v=list(v); r=0
    for b in range(40):
        p=[k for k in range(r,len(v)) if v[k]>>b&1]
        if not p: continue
        v[r],v[p[0]]=v[p[0]],v[r]
        for k in range(len(v)):
            if k!=r and v[k]>>b&1: v[k]^=v[r]
        r+=1
    return r
assert all(B(x,x)==x for x in range(n))
R=[x for x in range(n) if rank([B(x,1<<j) for j in range(d)])<=3]; m=len(R)
N=[[int(B(x,y)==x) for y in R] for x in R]
rows=[sum(N[i][j]<<j for j in range(m)) for i in range(m)]
print('R_3 =',R,'|R_3| =',m,'corank =',m-rank(rows))
def nullvecs(M):  # brute force over the small kernel via elimination on the augmented matrix
    aug=[M[i]|(1<<(m+i)) for i in range(m)]; out=[]
    for b in range(m):
        p=[k for k in range(len(out),m) if aug[k]>>b&1 and k not in out]
        pass
    # simple: Gaussian elimination tracking combinations
    piv=[]; a=aug[:]
    for b in range(m):
        q=[k for k in range(m) if k not in piv and a[k]>>b&1]
        if not q: continue
        for k in range(m):
            if k!=q[0] and a[k]>>b&1: a[k]^=a[q[0]]
        piv.append(q[0])
    return [a[k]>>m for k in range(m) if k not in piv]
cols=[sum(N[i][j]<<i for i in range(m)) for j in range(m)]
V=nullvecs(rows); Rk=nullvecs(cols)   # combinations of rows that vanish = left kernel; of columns = right kernel
if len(V)==1:
    P=[R[i] for i in range(m) if V[0]>>i&1]; S=[R[j] for j in range(m) if Rk[0]>>j&1]; s=0
    for y in S: s^=y
    print('P =',P,'S =',S,'s =',s,'P inside S:',set(P)<=set(S))
    for x in P:
        cnt={}
        for y in S: cnt[B(x,y)]=cnt.get(B(x,y),0)+1
        print('  pushforward at fibre',x,':',sorted(cnt.items()))
mods=[]
for i,x in enumerate(R):
    im={B(x,y) for y in range(n)}
    for t in sorted(im-{x}): mods.append((i,sum(int(B(x,y)==t)<<j for j,y in enumerate(R))))
single=sum(1 for i,r in mods if rank(rows[:i]+[r]+rows[i+1:])==m)
pairs=0
for (i,r),(j,q) in itertools.combinations(mods,2):
    if i==j: continue
    w=rows[:]; w[i]=r; w[j]=q
    if rank(w)==m: pairs+=1
print('modifications',len(mods),'single repairs',single,'repairing pairs',pairs)
