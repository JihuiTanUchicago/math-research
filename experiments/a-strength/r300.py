import sys,json,os
ARGV300=list(sys.argv)
S299=open('r299.py').read()
exec(S299.split("t0=time.time(); tot=0")[0])
REPS=[list(k) for k in reps]; CRR=CR; QUADS=quads
exec(open('r297.py').read().split("\nif __name__=='__main__'")[0])
import time,itertools,collections
def hits_for(i,j):
    C=CRR[i]+[{q<<10 for q in c} for c in CRR[j]]
    def lin(code):
        s=set()
        for k in range(6):
            if code>>k&1: s^=C[k]
        return s
    subs=set(); out=[]
    for u1 in range(1,64):
        for u2 in range(u1+1,64):
            key=frozenset((u1,u2,u1^u2))
            if key in subs: continue
            subs.add(key)
            ub=[]
            for x in range(1,64):
                if not par(x&u1) and not par(x&u2) and rk(ub+[x])>len(ub): ub.append(x)
            cb=[]; cur=list(ub)
            for k in range(6):
                if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
            monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
            basis={}
            for x in ub:
                Ux=lin(x)
                for q in QUADS:
                    v=enc(pm(Ux,{q}))
                    while v:
                        h=v.bit_length()-1
                        if h in basis: v^=basis[h]
                        else: basis[h]=v; break
            v=enc(pm(lin(cb[0]),lin(cb[1])))
            while v:
                h=v.bit_length()-1
                if h in basis: v^=basis[h]
                else: break
            if v==0: out.append((cb+ub))
    return out
def dualforms(i,j,D):
    g=REPS[i]+[z<<10 for z in REPS[j]]
    # X with D X^T = I : solve for each a: vector x_a (6 bits) with D_b . x_a = delta_ab
    F=[]
    for a in range(6):
        x=next(x for x in range(64) if all(par(D[b]&x)==(a==b) for b in range(6)))
        f=0
        for k in range(6):
            if x>>k&1: f^=g[k]
        F.append(f)
    return F
def fo5(T):
    C=[{m^(1<<j) for m in T if m&63==(1<<j)} for j in range(6)]
    free=[1<<i for i in range(6,20)]; qs=[a|b for a,b in itertools.combinations(free,2)]
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s); basis={}
    for c in C[2:]:
        for q in qs:
            v=enc(pm(c,{q}))
            while v:
                h=v.bit_length()-1
                if h in basis: v^=basis[h]
                else: basis[h]=v; break
    v=enc(pm(C[0],C[1]))
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: return False
    return True
SL5=[0,1,2,-1,3,-1,4,-1,5,-1]
if __name__=='__main__':
    t0=time.time()
    if not os.path.exists('r300_list.json'):
        L=[]
        for i in range(5):
            for j in range(i,5):
                for D in hits_for(i,j): L.append([i,j,D])
        json.dump(L,open('r300_list.json','w'))
    L=json.load(open('r300_list.json')); print('instances',len(L),'t=%.0f'%(time.time()-t0),flush=True)
    if ARGV300[1]=='test':
        bad=0
        for i,j,D in L[::7]:
            bad+= not fo5(build(dualforms(i,j,D)))
        print('first-order sanity on',len(L[::7]),'instances: failures',bad)
        # control: C5 + K2, 4 pairs known, padded to 5 pairs
        n,T=tensor(7,C5+[(5,6)]); cov=[6+0,6+2,6+3,6+5]
        r=batchN([(n,[cov[0],-1,cov[1],-1,cov[2],-1,cov[3],-1,-1,-1],T),(n,[cov[0],-1,cov[1],-1,cov[2],-1,-1,-1,-1,-1],T)],'r300c',30,10); print('control C5+K2 with 4 cover forms in 5 pairs (expect SAT), with 3 forms only:',r)
        r=batchN([(20,SL5,sorted(build(dualforms(*L[k])))) for k in (0,100,300)],'r300t',30,10); print('probe',r,'t=%.0f'%(time.time()-t0))
    else:
        sh=int(ARGV300[1]); fn='r300_done_%d.json'%sh; done=json.load(open(fn)) if os.path.exists(fn) else {}
        for q in range(sh,len(L),2):
            if str(q) in done: continue
            r=batchN([(20,SL5,sorted(build(dualforms(*L[q]))))],'r300_%d'%sh,30,10); done[str(q)]=r[0] if r else 'none'
            json.dump(done,open(fn,'w'))
        print('shard',sh,collections.Counter(done.values()))
