import sys,collections,time,random,itertools,json
exec(open('r128.py').read().split("tab=collections.defaultdict")[0])
t0=time.time()
# (3) structure of Ann_3 on planted examples
def annbasis(C):
    rows=[]
    for i,m in enumerate(E3):
        v=0
        for t in C:
            if not t&m: v^=1<<(t|m)
        rows.append([v,1<<i])
    piv={}; out=[]
    for v,c in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=[v,c]; break
        if not v: out.append({E3[i] for i in range(84) if c>>i&1})
    return out
cand=collections.Counter(); nex=0; modK=collections.Counter()
while nex<0 and time.time()-t0<60:
    p1,p2=lf(),lf(); A1=pm(p1,lf())^pm(p2,lf()); A2=pm(p1,lf())^pm(p2,lf())
    if not A1 or not A2: continue
    ns=nullspace(A1,A2); v=0
    for b in ns:
        if rng.random()<0.5: v^=b
    B1,B2=dec(v); Cp=pm({1},B1)^pm({2},A1)^pm({4},B2)^pm({8},A2)
    if not Cp or dspan(Cp)<9 or killers(Cp,2): continue
    nex+=1; ab=annbasis(Cp)
    x=[{1},{2},{4},{8}]
    tests={'C1=l1B1+m1A1':pm(x[0],B1)^pm(x[1],A1),'l1A1+m1B1':pm(x[0],A1)^pm(x[1],B1),'l1A1+l2A2':pm(x[0],A1)^pm(x[2],A2),'l1B2+l2B1':pm(x[0],B2)^pm(x[2],B1),
           'l1A2+l2A1':pm(x[0],A2)^pm(x[2],A1),'m1B2+m2B1':pm(x[1],B2)^pm(x[3],B1),'l1B2+m2A1':pm(x[0],B2)^pm(x[3],A1),'m1A2+l2B1':pm(x[1],A2)^pm(x[2],B1),
           'l1A2+m2B1?':pm(x[0],A2)^pm(x[3],B1),'l1m1l2':{7},'l1l2m2':{13}}
    for k,q in tests.items():
        if q and not pm(q,Cp): cand[k]+=1
    # image of Ann_3 modulo ideal(x1..x4): cubics in x5..x9
    modK[(len(ab),rk([sum(1<<E3.index(m) for m in q if not m&15) for q in ab]))]+=1
print('planted examples',nex,'candidate cubics killing C (count):',dict(cand)); print('(dim Ann3, dim of its image mod ideal(l,m)):',dict(modK),flush=True)
# (1) independent s<=2 cubics via SAT
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9
res=collections.Counter(); bad=[]
while time.time()-t0<float(sys.argv[1]):
    C=set(rng.sample(E3,rng.randint(6,14)))
    if dspan(C)<9 or killers(C,2) or not killers(C,3): continue
    lam,r,ks=decide(C,'r129',maxk4=0); v=r.split(' {')[0][:22]; a=ANN3(C); res[(v,a)]+=1
    if r.startswith('s<=2') and a==4: bad.append(sorted(C)); print('*** H FALSE',sorted(C),r,flush=True)
print(dict(res)); json.dump(bad,open('r129_bad.json','w'))
