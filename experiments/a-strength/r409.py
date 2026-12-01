# r409.py (round 392): one product, P' = m0, P = general set of cross monomials with Tr(P m0) = 0, |P| <= K;
# hill climbing from random valid starts (moves: add/remove a sharing monomial, add/remove a cancelling pair).
# usage: python3 r409.py p lam K seconds seed
import sys,random,time
K=int(sys.argv[3]); T=float(sys.argv[4]); random.seed(int(sys.argv[5]))
sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
def rows_of(m0,P):
    B=basis_of(basis_of(G1[m0])+gens_P(P)); return sum(1 for a in range(p) if red(B,Trow[a])==0)
info={}
for m0 in reps:
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    far={}
    for m in cross:
        if m!=m0 and not set(m)&set(m0): far.setdefault(canon(m+m0),[]).append(m)
    pairs=[tuple(sorted((a,b))) for L in far.values() for a in L for b in L if a<b]
    info[m0]=(Nb,pairs)
best=0; bestc=None; t0=time.time(); hist={}
while time.time()-t0<T:
    m0=random.choice(reps); Nb,pairs=info[m0]
    P=set(random.sample(Nb,min(K,2)))
    cur=rows_of(m0,tuple(P))
    for it in range(60):
        moves=[]
        for _ in range(12):
            Q=set(P); r=random.random()
            if r<0.4 and len(Q)<K: Q.add(random.choice(Nb))
            elif r<0.7 and len(Q)<=K-2:
                a,b=random.choice(pairs)
                if a in Q or b in Q: continue
                Q|={a,b}
            elif Q:
                x=random.choice(sorted(Q)); Q.discard(x)
                # removing one of a cancelling pair would break validity: remove its partner too
                if not set(x)&set(m0):
                    for y in sorted(Q):
                        if not set(y)&set(m0) and canon(y+m0)==canon(x+m0): Q.discard(y); break
            moves.append(Q)
        for Q in moves:
            # validity check: XOR of quartic classes of non-sharing monomials is empty
            s=set()
            for m in Q:
                if not set(m)&set(m0): s^={canon(m+m0)}
            if s or not Q: continue
            r=rows_of(m0,tuple(Q))
            if r>=cur: P,cur=Q,r
        hist[cur]=hist.get(cur,0)+1
        if cur>best: best,bestc=cur,(m0,sorted(P))
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
print('p',p,'lambda',lam,'|P| <=',K,'hill climbing %.0fs'%T,'| best rows',best,"P' =",fm(bestc[0]),'P =',' + '.join(fm(m) for m in bestc[1]),'| steps histogram',dict(sorted(hist.items())),flush=True)
