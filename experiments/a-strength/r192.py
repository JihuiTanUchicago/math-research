import sys,json,collections,itertools,time
sys.argv0=sys.argv[:]; sys.argv=['x','0']
exec(open('r176.py').read().rsplit("PAR=int",1)[0])
exec(open('r189.py').read().split("def det3")[1].join(["def det3",""]).split("w=int(sys.argv[1])")[0])
sys.argv=sys.argv0
G={'prism':[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)],
'W5':[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)],
'octa':[(a,b) for a in range(6) for b in range(a+1,6) if b-a!=3],
'h11b':[(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4)],
'h11a':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,3),(2,5),(3,4)]}
def setup(nv,edges):
    ne=len(edges)
    for d,S in subspaces(nv):
        if d!=3: continue
        kb=basis_of(S,nv); NB=complete(kb,nv); inv=invert(NB,nv)
        uform=[{1<<(ne+j) for j in range(nv) if inv[v]>>j&1} for v in range(nv)]
        Q=[pm(uform[v],uform[w]) for v,w in edges]
        dead=sum(1<<(ne+j) for j in range(3))
        cols=collections.defaultdict(int)
        for e,q in enumerate(Q):
            for m in q:
                if not m&dead: cols[m]^=1<<e
        F=span(list(cols.values())) if cols else frozenset({0})
        ab=basis_of(F,ne)
        yield S,Q,cols,F,ab
def coords(v,ab):
    # coordinates of v in basis ab (v in span)
    for c in range(1<<len(ab)):
        x=0
        for k in range(len(ab)):
            if c>>k&1: x^=ab[k]
        if x==v: return c
def nvec(Q,cols,ab,h,ne):
    uv=[ne,ne+1,ne+2]; wall=sum(1<<(ne+3+i) for i in range(3))
    Abar=[set() for _ in ab]
    for m,cm in cols.items():
        c=coords(cm,ab)
        for k in range(len(ab)):
            if c>>k&1: Abar[k].add(m)
    n=0
    for e,q in enumerate(Q):
        q2=resub(q,uv,h); t=0
        for mono in q2:
            for k in range(len(ab)):
                if mono>>(ne+k)&1:
                    wpart=mono&~(1<<(ne+k))
                    if wpart&wall==wpart and bin(wpart).count('1')==1:
                        for m in Abar[k]:
                            if (m|wpart)==wall: t^=1
        if t: n|=1<<e
    return n
def instance(Q,yb,h,ne,nv):
    XB=complete(yb,ne); xinv=invert(XB,ne); T=set()
    for e in range(ne):
        xf={1<<j for j in range(ne) if xinv[e]>>j&1}
        T^=pm(xf,Q[e])
    uv=[ne,ne+1,ne+2]
    return (ne+nv,[uv[0],0,uv[1],1,uv[2],2],resub(sorted(T),uv,h))
if __name__=='__main__':
    name=sys.argv[1]; mode=sys.argv[2]; edges=G[name]; nv=6; ne=len(edges)
    if mode=='val':   # r=3: count K_U with some h such that n in F
        c=0; tot=0
        for S,Q,cols,F,ab in setup(nv,edges):
            if len(ab)!=3: continue
            tot+=1
            if any(nvec(Q,cols,ab,h,ne) in F for h in GL3): c+=1
        print(name,'r=3 subspaces',tot,'with some matching n in F:',c)
    if mode=='r2':
        t0=time.time(); budget=float(sys.argv[3]); st=collections.Counter(); hits=[]; inF=0; out=0; nK=0; pend=[]; meta=[]
        for S,Q,cols,F,ab in setup(nv,edges):
            if len(ab)!=2: continue
            nK+=1
            for h in GL3:
                n=nvec(Q,cols,ab,h,ne)
                if n in F: inF+=1; continue
                out+=1; pend.append(instance(Q,ab+[n],h,ne,nv)); meta.append((sorted(S)[1:],h,n))
        print(name,'r=2 K_U:',nK,'| (K_U,h) with n in F (Y free):',inF,'| with n outside F (Y determined):',out,flush=True)
        i=int(sys.argv[4]) if len(sys.argv)>4 else 0
        while i<len(pend) and time.time()-t0<budget:
            res=batch(pend[i:i+500],'r192_%s_%d'%(name,os.getpid()),3); st.update(res)
            hits+=[meta[i+j] for j,r in enumerate(res) if r=='s SATISFIABLE']; i+=500
        print('scanned',min(i,len(pend)),'of',len(pend),dict(st),'hits',len(hits),hits[:3],'%.0fs'%(time.time()-t0),flush=True)
        json.dump(hits,open('r192_%s_hits.json'%name,'w'))
    if mode=='r2F':
        import os
        t0=time.time(); budget=float(sys.argv[3]); start=int(sys.argv[4]); Wn=int(sys.argv[5]); w=int(sys.argv[6]); st=collections.Counter(); hits=[]; jobs=[]
        for S,Q,cols,F,ab in setup(nv,edges):
            if len(ab)!=2: continue
            reps=[]; seen=set()
            for z in range(1,1<<ne):
                if z in seen or z in F: continue
                reps.append(z); seen|={z^f for f in F}
            for h in GL3:
                if nvec(Q,cols,ab,h,ne) in F: jobs.append((sorted(S)[1:],Q,ab,h,reps))
        i=start; done=0
        while i<len(jobs) and time.time()-t0<budget:
            if i%Wn==w:
                Sm,Q,ab,h,reps=jobs[i]
                res=batch([instance(Q,ab+[z],h,ne,nv) for z in reps],'r194_%s_%d'%(name,os.getpid()),3); st.update(res); done+=1
                hits+=[(Sm,h,reps[j]) for j,r in enumerate(res) if r=='s SATISFIABLE']
            i+=1
        print(name,'r2F worker',w,'jobs (K_U,h) with n in F:',len(jobs),'completions each',len(reps) if jobs else 0,'| next index',i,'| done',done,dict(st),'hits',len(hits),hits[:2],'%.0fs'%(time.time()-t0),flush=True)
        if hits: json.dump(hits,open('r194_%s_hits_%d.json'%(name,w),'w'))
    if mode=='r1':
        import os
        t0=time.time(); budget=float(sys.argv[3]); start=int(sys.argv[4]); Wn=int(sys.argv[5]); w=int(sys.argv[6]); st=collections.Counter(); hits=[]
        pick=int(sys.argv[7]) if len(sys.argv)>7 else 0; r1=[t for t in setup(nv,edges) if len(t[4])==1]
        S,Q,cols,F,ab=r1[pick]
        ns=collections.Counter(); jobs=[]
        for h in GL3:
            n=nvec(Q,cols,ab,h,ne); ns[n]+=1
            if n in F: continue
            Fn=span(ab+[n]); reps=[]; seen=set()
            for z in range(1,1<<ne):
                if z in seen or z in Fn: continue
                reps.append(z); seen|={z^f for f in Fn}
            jobs.append((h,n,reps))
        i=start; done=0
        while i<len(jobs) and time.time()-t0<budget:
            if i%Wn==w:
                h,n,reps=jobs[i]
                res=batch([instance(Q,ab+[n,z],h,ne,nv) for z in reps],'r195_%s_%d'%(name,os.getpid()),3); st.update(res); done+=1
                hits+=[(h,n,reps[j]) for j,r in enumerate(res) if r=='s SATISFIABLE']
            i+=1
        print(name,'r1 worker',w,'K_U',sorted(S)[1:],'F',ab,'n values',dict(ns),'| jobs',len(jobs),'x',len(jobs[0][2]),'| next index',i,'| done',done,dict(st),'hits',len(hits),hits[:2],'%.0fs'%(time.time()-t0),flush=True)
        if hits: json.dump(hits,open('r195_%s_hits_%d.json'%(name,w),'w'))
    if mode=='deg':
        # degenerate Y: dim span(y_k) < 3, remaining pairs have a single U-form and a free quadric (slot -1)
        import os
        t0=time.time(); st=collections.Counter(); hits=[]; pend=[]; meta=[]; cnt=collections.Counter()
        for S,Q,cols,F,ab in setup(nv,edges):
            r=len(ab)
            if r>2: continue
            for h in GL3:
                n=nvec(Q,cols,ab,h,ne)
                if r==2:
                    if n not in F: cnt['r2 excluded by Lemma Y']+=1; continue
                    yb=ab
                else:
                    yb=ab if n in F else ab+[n]
                N,slots,T=instance(Q,yb,h,ne,nv)
                slots=[slots[0],0,slots[2],(1 if len(yb)==2 else -1),slots[4],-1]
                cnt['r%d dimY%d'%(r,len(yb))]+=1; pend.append((N,slots,T)); meta.append((sorted(S)[1:],h,n,len(yb)))
        i=0
        while i<len(pend):
            res=batch(pend[i:i+500],'r204_%s_%d'%(name,os.getpid()),3); st.update(res)
            hits+=[meta[i+j] for j,x in enumerate(res) if x=='s SATISFIABLE']; i+=500
        print(name,'degenerate-Y instances',dict(cnt),'|',dict(st),'hits',len(hits),hits[:2],'%.0fs'%(time.time()-t0),flush=True)
        if hits: json.dump(hits,open('r204_%s_hits.json'%name,'w'))
