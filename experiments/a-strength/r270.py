import sys,json,time,os,itertools,collections,random
exec(open('r269.py').read().split("\nif __name__=='__main__'")[0])
def kills(F):
    try: forced(T0,n,list(F)); return True
    except AssertionError: return False
def hyper(K4):
    """killer hyperplanes of a dim-4 space: list of (basis of hyperplane, x outside)"""
    S=[z for z in span(list(K4)) if z]; out=[]; seen=set()
    for a,b,c in itertools.combinations(S,3):
        if a^b==c: continue
        H=frozenset(span([a,b,c]))
        if len(H)!=8 or H in seen: continue
        seen.add(H)
        if kills((a,b,c)): out.append(((a,b,c),next(z for z in S if z not in H)))
    return out
tg=[tuple(k) for k in json.load(open('r267_targets.json'))]
K4=rd('r242_C5_k4.txt'); four=[k for k in tg if all(z>=32 for z in span(list(k)) if z)]
print('four-vertex-type killers (pure u):',len(four),'| killer hyperplanes per four-vertex killer:',[len(hyper(k)) for k in four[:5]],flush=True)
tgs=set(tg); generic=[k for k in K4 if k not in tgs]
def run_group(name,pairs,budget,t0):
    hist=collections.Counter(); tot=collections.Counter(); npass=0; nk=0
    for (h1,x),(h2,yv) in pairs:
        if time.time()-t0>budget: break
        g=list(h1)+[z<<10 for z in h2]+[x|(yv<<10)]
        nadm,res,passing,big=Gen(g).run(); nk+=1; hist[nadm]+=1
        for k,vv in res.items(): tot[k]+=vv
        if passing: npass+=1; print('   PASS:',name,'g =',g,'(u,B) =',passing[0],flush=True)
        if big: print('   too big u count',big,g)
    print(name,': killers',nk,'| admissible histogram',sorted(hist.items()),'| second-order verdicts',dict(tot),'| killers with PASS',npass,'| t=%.0f'%(time.time()-t0),flush=True)
if __name__=='__main__':
    t0=time.time(); random.seed(270)
    H4={k:hyper(k) for k in four}
    g1=[]
    for _ in range(10):
        a,b=random.choice(four),random.choice(four); g1.append((random.choice(H4[a]),random.choice(H4[b])))
    run_group('group 1 (four-vertex x four-vertex)',g1,150,t0)
    g2=[]
    while len(g2)<60:
        a,b=random.choice(tg),random.choice(tg); ha,hb=hyper(a),hyper(b)
        if ha and hb: g2.append((random.choice(ha),random.choice(hb)))
    run_group('group 2 (940 x 940)',g2,330,t0)
    g3=[]
    while len(g3)<20:
        a,b=random.choice(tg),random.choice(generic); ha,hb=hyper(a),hyper(b)
        if ha and hb: g3.append((random.choice(ha),random.choice(hb)))
    run_group('group 3 (940 x generic, control)',g3,420,t0)
