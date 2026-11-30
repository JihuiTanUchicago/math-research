import sys,json,time,os,collections
MYARGV=list(sys.argv)
exec(open('r266.py').read().split("\nif __name__=='__main__'")[0])
def adm_iter(k3,k4,info):
    C=[{t>>3 for t in c} for c in forced(T0,n,list(k3))]+[{(t>>4)<<7 for t in c} for c in forced(T0,n,list(k4))]
    def lin(code):
        s=set()
        for k in range(7):
            if code>>k&1: s^=C[k]
        return s
    for u in range(1,128):
        if not u&7: continue                      # case C (u1 = 0): no solutions (round 259)
        cb=[]; cur=[u]
        for k in range(7):
            if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
        A=[lin(c) for c in cb]; U=lin(u)
        monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
        basis={}
        if U:
            for q in quads:
                w=enc(pm(U,{q}))
                while w:
                    h=w.bit_length()-1
                    if h in basis: w^=basis[h]
                    else: basis[h]=w; break
        def red(w):
            for h in sorted(basis,reverse=True):
                if w>>h&1: w^=basis[h]
            return w
        idx=[(a,b) for a in range(6) for b in range(a+1,6)]
        ok,null,_=solve_aff([red(enc(pm(A[a],A[b]))) for a,b in idx],0)
        if len(null)<3: continue
        if len(null)>15: info['toobig']=info.get('toobig',0)+1; continue
        for c in range(1,1<<len(null)):
            code=0
            for k in range(len(null)):
                if c>>k&1: code^=null[k]
            M=[0]*6
            for k,(a,b) in enumerate(idx):
                if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
            if rank(M)==6: yield (u,cb,M)
if __name__=='__main__':
    shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
    if not os.path.exists('r267_targets.json'):
        K4=rd('r242_C5_k4.txt'); tg=[list(k) for k in K4 if cls4(k) in ((1,1),(2,0),(2,2))]
        json.dump(tg,open('r267_targets.json','w'))
    tg=json.load(open('r267_targets.json')); fn='r267_progress_%d.json'%shard
    st=json.load(open(fn)) if os.path.exists(fn) else {'done':{}}
    k3=[v(5),v(6),v(8)]
    for i in range(shard,len(tg),2):
        if str(i) in st['done']: continue
        if time.time()-t0>budget: break
        k4=tg[i]; P=Pair(k3,k4); info={}; nadm=0; res=collections.Counter(); passing=[]
        for (u,cb,M) in adm_iter(k3,k4,info):
            nadm+=1; B=liftB(cb,M); r=P.test(u,B); res[r]+=1
            if r=='pass' and len(passing)<20: passing.append((u,B))
        st['done'][str(i)]={'adm':nadm,'res':dict(res),'passing':passing,'toobig':info.get('toobig',0)}
        json.dump(st,open(fn,'w'))
    d=st['done']; tot=collections.Counter()
    for x in d.values():
        for k,vv in x['res'].items(): tot[k]+=vv
    print('shard',shard,'targets',len(tg),'pairs done',len(d),'| arrangements',sum(x['adm'] for x in d.values()),dict(tot),'| pairs with a passing arrangement',sum(1 for x in d.values() if x['passing']),'| toobig',sum(x['toobig'] for x in d.values()),'| t=%.0f'%(time.time()-t0))
