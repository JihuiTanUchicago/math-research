# r428.py (round 415): P' a fixed random binomial (restart often), P hill-climbs (|P| <= K) under Tr(PP')=0.
import sys,random,time
K,T=int(sys.argv[3]),float(sys.argv[4]); random.seed(int(sys.argv[5])); sys.argv=sys.argv[:3]
exec(open('r410.py').read().split("best=0; bestc=None")[0].replace("K1,K2,T=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); random.seed(int(sys.argv[6])); sys.argv=sys.argv[:3]",""))
best=0; bestc=None; t0=time.time(); hist={}
while time.time()-t0<T:
    a=random.choice(cross)
    b=random.choice([m for m in cross if m!=a and (random.random()<0.5 or set(m)&set(a))])
    A={a,b}
    B=set()
    # start P from a random valid monomial (sharing with both, or a,b themselves)
    cand=[m for m in cross if valid(A,{m})]
    if not cand: continue
    B={random.choice(cand)}; cur=rows_of(A,B)
    for it in range(60):
        for _ in range(10):
            B2=set(B); r=random.random()
            if r<0.5 and len(B2)<K: B2.add(random.choice(near(A,B)))
            elif r<0.7 and len(B2)<=K-2: B2.add(random.choice(near(A,B))); B2.add(random.choice(cross))
            elif len(B2)>1: B2.discard(random.choice(sorted(B2)))
            if not valid(A,B2): continue
            rr=rows_of(A,B2)
            if rr>=cur: B,cur=B2,rr
        hist[cur]=hist.get(cur,0)+1
        if cur>best: best,bestc=cur,(sorted(A),sorted(B))
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
print('p',p,'lambda',lam,"|P'| = 2 fixed binomial, |P| <=",K,'hill climbing %.0fs'%T,'| best rows',best,"P' =",' + '.join(map(fm,bestc[0])),'P =',' + '.join(map(fm,bestc[1])),'| steps histogram',dict(sorted(hist.items())),flush=True)
