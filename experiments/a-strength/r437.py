# r436.py (round 429): k = 2 orbit products. Rows a with T_a in span(Tr(W P'_1), Tr(W P_1), Tr(W P'_2), Tr(W P_2)),
# joint validity sum_i Tr(P_i P'_i) = 0. Calibration on R040 (5 rows), then hill climbing with P'_i monomials,
# |P_i| <= K.  usage: p lam K seconds seed
import sys,random,time
NK,K1,K,T=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); random.seed(int(sys.argv[7])); sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
def classes_xor(prods):
    s=set()
    for (Pp,P) in prods:
        for m in P:
            for mm in Pp:
                if not set(m)&set(mm): s^={canon(m+mm)}
    return s
def rows(prods):
    gs=[]
    for (Pp,P) in prods: gs+=gens_P(tuple(Pp))+gens_P(tuple(P))
    B=basis_of(gs); return sum(1 for a in range(p) if red(B,Trow[a])==0)
V=lambda g,i: g*p+(i%p)
srt=lambda *m: tuple(sorted(m))
inv=lambda a: pow(a,p-2,p)
L=lam; c=L-1; beta=(-(L+1)*inv(L))%p
cal=[([srt(V(0,0),V(1,1))],[srt(V(0,0),V(2,0))]),([srt(V(1,c),V(2,0))],[srt(V(0,beta),V(2,0)),srt(V(1,c),V(2,c))])]
print('calibration R040 (gamma=1): joint validity',not classes_xor(cal),'rows',rows(cal),flush=True)
best=0; bestc=None; t0=time.time(); hist={}
def near(prods):
    pool=set()
    for (Pp,P) in prods:
        for m in list(Pp)+list(P):
            for v in m: pool.update(mm for mm in cross if v in mm)
    return list(pool)
while time.time()-t0<T:
    prods=[]
    for _ in range(NK):
        m1=random.choice(cross); prods.append(([m1],{random.choice([m for m in cross if set(m)&set(m1)])}))
    if classes_xor(prods): continue
    cur=rows(prods)
    for it in range(50):
        for _ in range(8):
            new=[(list(a),set(b)) for a,b in prods]
            i=random.randrange(NK); r=random.random(); Pset=new[i][1]; Ppl=new[i][0]
            if r<0.1: Ppl[random.randrange(len(Ppl))]=random.choice(near(prods))
            elif r<0.15 and len(Ppl)<K1: Ppl.append(random.choice(near(prods)))
            elif r<0.2 and len(Ppl)>1: Ppl.pop(random.randrange(len(Ppl)))
            elif r<0.55 and len(Pset)<K: Pset.add(random.choice(near(prods)))
            elif r<0.75 and len(Pset)<=K-2: Pset.add(random.choice(near(prods))); Pset.add(random.choice(cross))
            elif len(Pset)>1: Pset.discard(random.choice(sorted(Pset)))
            if classes_xor(new): continue
            rr=rows(new)
            if rr>=cur: prods,cur=new,rr
        hist[cur]=hist.get(cur,0)+1
        if cur>best: best,bestc=cur,prods
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
print('p',p,'lambda',lam,'k=',NK,"|P'_i| <=",K1,'P_i up to',K,'hill climbing %.0fs'%T,'| best rows',best,'|',' ; '.join("P'=%s P=%s"%('+'.join(map(fm,a)),'+'.join(map(fm,sorted(b)))) for a,b in bestc),'| steps histogram',dict(sorted(hist.items())),flush=True)
