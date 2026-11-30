import itertools,collections,sys,time,json,subprocess
src=open('r169.py').read(); exec(src[:src.index("GR={'W5'")])
s2=open('r182.py').read(); exec(s2[s2.index("def subspaces3"):s2.index("def analyse")])
def mat_inv(g):
    a=[[g>>(3*i+j)&1 for j in range(3)] for i in range(3)]
    for cand in range(512):
        b=[[cand>>(3*i+j)&1 for j in range(3)] for i in range(3)]
        if all((sum(a[i][k]&b[k][j] for k in range(3))&1)==(i==j) for i in range(3) for j in range(3)): return cand
def mat_T(g): return sum(((g>>(3*i+j)&1)<<(3*j+i)) for i in range(3) for j in range(3))
GL3=None; HIT=collections.Counter(); PAR=int(sys.argv[3])
def run(name,ed,budget,maxg=200):
    global GL3
    GL3=[h for h in range(512) if det3(h)]; kcount=0
    nv=6; ne=len(ed); n=ne+nv; t0=time.time(); st=collections.Counter(); nN=0; okK=0; first=None
    for kb in subspaces3(nv):
        if time.time()-t0>budget: st['TIME']+=1; break
        comp=[]; cur=list(kb)
        for i in range(nv):
            if rank(cur+[1<<i])>rank(cur): cur.append(1<<i); comp.append(1<<i)
        NB=kb+comp; inv=invert(NB,nv)
        al=[[c>>j&1 for j in range(3)] for c in inv]; ga=[[c>>(3+j)&1 for j in range(3)] for c in inv]
        cross=lambda a,b:[a[1]&b[2]^a[2]&b[1],a[0]&b[2]^a[2]&b[0],a[0]&b[1]^a[1]&b[0]]
        cs=[cross(ga[v],ga[w]) for v,w in ed]
        if rank([c[0]|c[1]<<1|c[2]<<2 for c in cs])<3: continue
        eqs=[]
        for (v,w),c in zip(ed,cs):
            row=0
            for j in range(3):
                for k in range(3):
                    if (al[v][j]&ga[w][k])^(al[w][j]&ga[v][k]): row|=1<<(3*j+k)
            for k in range(3):
                if c[k]: row|=1<<(9+k)
            eqs.append(row)
        ns=nullspace(eqs,12); gs=[]
        for comb in range(1,1<<len(ns)):
            v=0
            for t,b in enumerate(ns):
                if comb>>t&1: v^=b
            if det3(v&511) and (v&511) not in gs: gs.append(v&511)
        if not gs: continue
        nN+=1
        if nN%2!=PAR: continue
        yh=[sum(1<<e for e in range(ne) if cs[e][k]) for k in range(3)]
        insts=[]; meta=[]
        for g in gs[:maxg]:
            for h in {g,mat_T(g),mat_inv(g),mat_T(mat_inv(g))}:
                L=[0,0,0]
                for k in range(3):
                    for j in range(3):
                        if h>>(3*k+j)&1: L[k]^=kb[j]
                NB2=L+comp; inv2=invert(NB2,nv)
                uform=[{1<<(ne+j) for j in range(nv) if inv2[v]>>j&1} for v in range(nv)]
                XB=complete(yh,ne); xinv=invert(XB,ne)
                T=set()
                for e,(v,w) in enumerate(ed):
                    T^=pm({1<<j for j in range(ne) if xinv[e]>>j&1},pm(uform[v],uform[w]))
                insts.append((n,[ne,0,ne+1,1,ne+2,2],sorted(T))); meta.append((L,yh,h))
        res=batch(insts,'r183'+name,5); st.update(res)
        if 's SATISFIABLE' in res:
            okK+=1
            conv={}
            for g in gs:
                for nm_,h in (('g',g),('gT',mat_T(g)),('ginv',mat_inv(g)),('ginvT',mat_T(mat_inv(g)))): conv.setdefault(h,set()).add(nm_)
            insts2=[]
            for h in GL3:
                L=[0,0,0]
                for k in range(3):
                    for j in range(3):
                        if h>>(3*k+j)&1: L[k]^=kb[j]
                NB2=L+comp; inv2=invert(NB2,nv)
                uform=[{1<<(ne+j) for j in range(nv) if inv2[v]>>j&1} for v in range(nv)]
                XB=complete(yh,ne); xinv=invert(XB,ne)
                T=set()
                for e,(v,w) in enumerate(ed):
                    T^=pm({1<<j for j in range(ne) if xinv[e]>>j&1},pm(uform[v],uform[w]))
                insts2.append((n,[ne,0,ne+1,1,ne+2,2],sorted(T)))
            res2=batch(insts2,'r188'+name+str(PAR),5)
            for h,x in zip(GL3,res2):
                if x=='s SATISFIABLE':
                    if h in conv:
                        for c in conv[h]: HIT['inside:'+c]+=1
                        HIT['inside (any)']+=1
                    else: HIT['OUTSIDE']+=1
            HIT['subspaces fully scanned']+=1; HIT['solutions g total']+=len(gs)
    print(name,'worker',PAR,dict(HIT),flush=True)
    print('%-6s N-subspaces %d | with a decomposition under the prescribed matching: %d | instances %s | %.0fs'%(name,nN,okK,dict(st),time.time()-t0),flush=True)
    if first: print('   first: K_U basis',first[0],'forms L',first[1][0],'y',first[1][1])
    return first
G={'prism':[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)],'h11a':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,3),(2,5),(3,4)],'octa':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,4),(2,5),(3,4),(3,5)]}
name=sys.argv[1]; f=run(name,G[name],float(sys.argv[2])); json.dump(f,open('r183_%s_first.json'%name,'w'))
