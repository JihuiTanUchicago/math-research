import sys,itertools,collections,time,random,subprocess,os
exec(open('r263.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time()
# ---- symmetry group of C5 tensor on F2^10: maps as tuples img[v] (mask) ----
ident=tuple(1<<i for i in range(10))
def app(m,x):
    r=0
    for i in range(10):
        if x>>i&1: r^=m[i]
    return r
def compose(a,b): return tuple(app(a,b[i]) for i in range(10))     # (a o b)(x_i) = a(b(x_i))
def fixesT(m):
    S=set()
    for mono in T0:
        P={0}
        for w in range(10):
            if mono>>w&1: P=pm(P,{1<<j for j in range(10) if m[w]>>j&1})
        S^=P
    return S==T0
gens=[]
eidx={frozenset(e):k for k,e in enumerate(C5)}
for sg,t in ((1,1),(-1,0)):
    pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
    for k,(a,b) in enumerate(C5): p[k]=1<<eidx[frozenset((pv[a],pv[b]))]
    for i in range(5): p[5+i]=1<<(5+pv[i])
    gens.append(tuple(p))
for e,(a,b) in enumerate(C5):
    for w in (a,b):
        m=list(ident); m[e]^=1<<(5+w); gens.append(tuple(m))
assert all(fixesT(g) for g in gens)
G={ident}; frontier=[ident]
while frontier:
    nf=[]
    for x in frontier:
        for g in gens:
            y=compose(g,x)
            if y not in G: G.add(y); nf.append(y)
    frontier=nf
print('group order per copy',len(G),'| all generators fix T: True | t=%.0f'%(time.time()-t0),flush=True)
def stab_image(K):
    S=set(span(list(K))); out=set()
    for m in G:
        imgs=[app(m,f) for f in K]
        if all(x in S for x in imgs):
            # matrix A: rows = coordinates of image of basis form j in basis K
            rows=[]
            for x in imgs:
                c=next(c for c in range(1<<len(K)) if (lambda c: (lambda s: s==x)(__import__('functools').reduce(lambda a,b:a^b,[K[i] for i in range(len(K)) if c>>i&1],0)))(c))
                rows.append(c)
            out.add(tuple(rows))
    return out
k3=reps[0]; A1=stab_image(k3); A2=stab_image(K2)
print('image of stabilizer in GL(K1):',len(A1),'| in GL(K2):',len(A2),'| t=%.0f'%(time.time()-t0),flush=True)
adm,total=admissible(k3,K2,maxpi=10**6); print('admissible (u, pi):',len(adm),total,flush=True)
def canon(u,B):
    p=(u&-u).bit_length()-1; B=list(B)
    for l in range(7):
        if l!=p and B[p]>>l&1:
            # add u ^ d_l
            for k in range(7):
                if u>>k&1 and k!=l: B[k]^=1<<l; B[l]^=1<<k
    return (u,tuple(B))
items={}
for (u,cb,M) in adm:
    B=[0]*7
    for a in range(6):
        for b in range(a+1,6):
            if M[a]>>b&1:
                x,y=cb[a],cb[b]
                for k in range(7):
                    if x>>k&1:
                        for l in range(7):
                            if y>>l&1 and k!=l: B[k]^=1<<l; B[l]^=1<<k
    items[canon(u,B)]=len(items)
print('distinct canonical (u, B):',len(items))
def act(A,u,B):
    # A: 7 row masks (row j = coordinates of image). u' = A u ; B' = A B A^T
    u2=sum(1<<j for j in range(7) if bin(A[j]&u).count('1')&1)
    AB=[]
    for j in range(7):
        r=0
        for k in range(7):
            if A[j]>>k&1: r^=B[k]
        AB.append(r)
    B2=[sum(1<<m for m in range(7) if bin(AB[j]&A[m]).count('1')&1) for j in range(7)]
    return canon(u2,B2)
mats=[tuple(list(a)+[8,16,32,64]) for a in A1]+[tuple([1,2,4]+[x<<3 for x in b]) for b in A2]
parent=list(range(len(items)))
def find(x):
    while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
    return x
closed=True; keys=list(items)
for A in mats:
    for key in keys:
        k2=act(A,*key)
        if k2 not in items: closed=False; continue
        a,b=find(items[key]),find(items[k2])
        if a!=b: parent[a]=b
print('set invariant under the group:',closed,'| orbits:',len({find(i) for i in range(len(items))}),'| t=%.0f'%(time.time()-t0))
