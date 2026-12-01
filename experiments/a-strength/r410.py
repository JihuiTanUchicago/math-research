# r410.py (round 393): one product with general P' and P (sets of cross monomials), |P'| <= K1, |P| <= K2, Tr(P P') = 0
# (XOR of quartic classes [m m'] over non-sharing pairs is empty). Hill climbing; full linear algebra row count.
# usage: python3 r410.py p lam K1 K2 seconds seed
import sys,random,time
K1,K2,T=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); random.seed(int(sys.argv[6])); sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
def valid(A,B):
    s=set()
    for m in A:
        for mm in B:
            if not set(m)&set(mm): s^={canon(m+mm)}
    return not s
def rows_of(A,B):
    gs=gens_P(tuple(A))+gens_P(tuple(B)); Bs=basis_of(gs); return sum(1 for a in range(p) if red(Bs,Trow[a])==0)
def near(A,B):
    # monomials sharing a variable with every monomial of the other side keep validity when added
    pool=set()
    for m in A|B:
        for v in m:
            pool.update(c for c in crossby[v])
    return list(pool)
crossby={v:[m for m in cross if v in m] for v in range(n)}
best=0; bestc=None; t0=time.time(); hist={}
while time.time()-t0<T:
    A={random.choice(cross)}; B={random.choice([m for m in cross if set(m)&set(next(iter(A)))])}
    cur=rows_of(A,B)
    for it in range(80):
        for _ in range(10):
            A2,B2=set(A),set(B); side=random.random()<0.5; S,K=(A2,K1) if side else (B2,K2)
            r=random.random()
            if r<0.45 and len(S)<K: S.add(random.choice(near(A,B)))
            elif r<0.65 and len(S)<=K-2: S.add(random.choice(near(A,B))); S.add(random.choice(cross))
            elif len(S)>1: S.discard(random.choice(sorted(S)))
            if not valid(A2,B2): continue
            rr=rows_of(A2,B2)
            if rr>=cur: A,B,cur=A2,B2,rr
        hist[cur]=hist.get(cur,0)+1
        if cur>best: best,bestc=cur,(sorted(A),sorted(B))
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
print('p',p,'lambda',lam,"|P'| <=",K1,'|P| <=',K2,'hill climbing %.0fs'%T,'| best rows',best,"P' =",' + '.join(map(fm,bestc[0])),'P =',' + '.join(map(fm,bestc[1])),'| steps histogram',dict(sorted(hist.items())),flush=True)
