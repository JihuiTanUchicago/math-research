import sys,json,collections,itertools
sys.argv=['x','0']
src=open('r176.py').read().rsplit("PAR=int",1)[0]
exec(src)
def gen(nv,edges,auts,out):
    ne=len(edges); eidx={frozenset(e):i for i,e in enumerate(edges)}
    def actv(m,s): return sum(1<<s[v] for v in range(nv) if m>>v&1)
    def acte(m,s): return sum(1<<eidx[frozenset((s[edges[e][0]],s[edges[e][1]]))] for e in range(ne) if m>>e&1)
    seen=set(); jobs=[]; cnt=collections.Counter(); npairs=0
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
        ab=basis_of(F,ne); r=len(ab)
        if r>=3: continue
        cnt[r]+=1
        # 3-dim Y containing F
        Ys=set()
        for extra in itertools.combinations(range(1,1<<ne),3-r):
            Y=span(ab+list(extra))
            if len(Y)==8: Ys.add(Y)
            if r==2 and False: pass
        for Y in Ys:
            npairs+=1
            key=min((tuple(sorted(actv(x,s) for x in S)),tuple(sorted(acte(y,s) for y in Y))) for s in auts)
            if key in seen: continue
            seen.add(key)
            yb=basis_of(Y,ne); XB=complete(yb,ne); xinv=invert(XB,ne)
            T=set()
            for e in range(ne):
                xf={1<<j for j in range(ne) if xinv[e]>>j&1}
                T^=pm(xf,Q[e])
            forms=[ne+j for j in range(3)]+[0,1,2]; fm=sum(1<<f for f in forms)
            assert all(t&fm for t in T)
            jobs.append((r,forms,sorted(T)))
    json.dump(jobs,open(out,'w')); print(out,'K_U by r',dict(cnt),'pairs (K_U,Y)',npairs,'orbit reps',len(jobs),dict(collections.Counter(j[0] for j in jobs)))
if __name__=='__main__':
    nv=7; ed=[(i,(i+1)%7) for i in range(7)]
    auts=[tuple((sg*i+t)%7 for i in range(7)) for sg in (1,-1) for t in range(7)]
    gen(nv,ed,auts,'r191_C7_jobs.json')
