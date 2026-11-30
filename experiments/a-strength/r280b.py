import sys,json,time,os,collections
exec(open('r280.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time()
ident=tuple(1<<i for i in range(10))
def app(m,x):
    r=0
    for i in range(10):
        if x>>i&1: r^=m[i]
    return r
def compose(a,b): return tuple(app(a,b[i]) for i in range(10))
gens=[]; eidx={frozenset(e):k for k,e in enumerate(C5)}
for sg,t in ((1,1),(-1,0)):
    pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
    for k,(a,b) in enumerate(C5): p[k]=1<<eidx[frozenset((pv[a],pv[b]))]
    for i in range(5): p[5+i]=1<<(5+pv[i])
    gens.append(tuple(p))
for e,(a,b) in enumerate(C5):
    for w in (a,b):
        m=list(ident); m[e]^=1<<(5+w); gens.append(tuple(m))
G={ident}; fr=[ident]
while fr:
    nf=[]
    for x in fr:
        for g in gens:
            y=compose(g,x)
            if y not in G: G.add(y); nf.append(y)
    fr=nf
tabs=None
def canon_classes(K,xs):
    """orbit representative for each x (class modulo K) under the stabilizer of K in G"""
    Sp=set(span(list(K))); st=[m for m in G if all(app(m,f) in Sp for f in K)]
    red=lambda z: min(z^s for s in Sp)
    out={}
    for x in xs: out[x]=min(red(app(m,x)) for m in st)
    return out,len(st)
# side 1
rep1={}
for ri in range(5):
    xs=[x for (r,x) in k1 if r==ri]; cc,ns=canon_classes(R3[ri],xs)
    for x in xs: rep1[(ri,x)]=cc[x]
    print('dim-3 rep',ri,'stabilizer',ns,'x-orbits',len(set(cc.values())),flush=True)
used2=sorted(set(k2[b][0] for a,b,nn in hits)); rep2={}
for i in used2:
    ys=[y for (j,y) in k2 if j==i]; cc,ns=canon_classes(S[i]['k'],ys)
    for y in ys: rep2[(i,y)]=cc[y]
    print('dim-4 killer',i,'class',S[i]['cls'],'stabilizer',ns,'y-orbits',len(set(cc.values())),flush=True)
red=set()
for a,b,nn in hits:
    ri,x=k1[a]; i,y=k2[b]; red.add((ri,rep1[(ri,x)],i,rep2[(i,y)]))
idx1={(r,x):q for q,(r,x) in enumerate(k1)}; idx2={(i,y):q for q,(i,y) in enumerate(k2)}
def find1(ri,xc):
    Sp=set(span(list(R3[ri])))
    return next(q for q,(r,x) in enumerate(k1) if r==ri and min(x^s for s in Sp)==xc)
def find2(i,yc):
    Sp=set(span(list(S[i]['k'])))
    return next(q for q,(j,y) in enumerate(k2) if j==i and min(y^s for s in Sp)==yc)
m1={}; m2={}
out=[]
for ri,xc,i,yc in sorted(red):
    if (ri,xc) not in m1: m1[(ri,xc)]=find1(ri,xc)
    if (i,yc) not in m2: m2[(i,yc)]=find2(i,yc)
    out.append([m1[(ri,xc)],m2[(i,yc)]])
json.dump(out,open('r280_reduced.json','w')); print('hits',len(hits),'-> reduced by the full symmetry group to',len(out),'| t=%.0f'%(time.time()-t0))
