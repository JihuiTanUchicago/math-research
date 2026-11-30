import json,subprocess,sys,itertools,collections,time
src=open('r169.py').read(); src=src[:src.index("GR={'W5'")]
src=src.replace("        out.append((d,r,forms,sorted(T)))","        out.append((d,r,forms,sorted(T))); BAS.append((NB,XB))")
src=src.replace("    for d,S in subspaces(nv):\n","    for d,S in subspaces(nv):\n        if d!=3 or any((1<<v) in S for v in range(nv)): continue\n",1)
BAS=[]; exec(src)
G={'h11a':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,3),(2,5),(3,4)],'h11b':[(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4)],'prism':[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)],'octa':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,4),(2,5),(3,4),(3,5)],'prism1':[(0,1),(0,3),(0,4),(0,5),(1,2),(1,4),(1,5),(2,3),(2,5),(3,4)]}
name=sys.argv[1]; w=int(sys.argv[2]); budget=float(sys.argv[3]); ed=G[name]; nv=6; ne=len(ed); n=ne+nv; t0=time.time()
C=candidates(nv,ed,6); print(name,'worker',w,'candidates (d = 3, no vertex variable, d + r <= 6):',len(C),dict(collections.Counter((d,r) for d,r,_,_ in C)),'%.0fs'%(time.time()-t0),flush=True)
quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(quad); st=collections.Counter(); hit=None
START=int(sys.argv[4]) if len(sys.argv)>4 else 0
for i,(d,r,forms,T) in enumerate(C):
    if i%2!=w or i<START: continue
    if time.time()-t0>budget: break
    ps=list(pairings(forms)); res=batch([(n,list(p),T) for p in ps],'r178%s%d'%(name,w),5); st.update(res)
    if 's SATISFIABLE' in res: hit=(i,[p for p,x in zip(ps,res) if x=='s SATISFIABLE'][0]); break
print(name,'worker',w,'processed up to',i,dict(st),'hit',hit,'%.0fs'%(time.time()-t0),flush=True)
if hit:
    i,p=hit; d,r,forms,T=C[i]; NB,XB=BAS[i]
    open('sat/r178%s%d.q'%(name,w),'w').write('%d '%n+' '.join(map(str,p))+' %d '%len(T)+' '.join(map(str,T))+'\n')
    o=subprocess.run(['sat/cdcl4','-q','sat/r178%s%d.q'%(name,w),'60'],capture_output=True,text=True).stdout
    vl=' '.join(l[1:] for l in o.split('\n') if l.startswith('v')).split()
    if len(vl)==1 and set(vl[0])<={'0','1'}: val=[c=='1' for c in vl[0]]
    else:
        val=[False]*(6*nq+1)
        for b in vl:
            if b!='0' and abs(int(b))<=6*nq: val[abs(int(b))-1]=int(b)>0
    Qd=[{quad[k] for k in range(nq) if val[nq*j+k]} for j in range(6)]
    def form_of(var): return {1<<e for e in range(ne) if XB[var]>>e&1} if var<ne else {1<<(ne+v) for v in range(nv) if NB[var-ne]>>v&1}
    def back(P):
        R=set()
        for mono in P:
            prod={0}
            for b in range(n):
                if mono>>b&1: prod=pm(prod,form_of(b))
            R^=prod
        return R
    lf=[form_of(s) if s>=0 else set() for s in p]; Qo=[back(q) for q in Qd]
    nmv=lambda b:('x%d%d'%ed[b] if b<ne else 'u%d'%(b-ne))
    names=lambda P:{frozenset(nmv(b) for b in range(n) if m>>b&1) for m in P}
    def mul(P,Q):
        R=set()
        for a_ in P:
            for b_ in Q:
                if not a_&b_: R^={a_|b_}
        return R
    A={frozenset({'a'})}; tot=set()
    for j in range(3): tot^=mul(mul(A,names(lf[2*j]))^names(Qo[2*j+1]),mul(A,names(lf[2*j+1]))^names(Qo[2*j]))
    T0={frozenset({'x%d%d'%e,'u%d'%e[0],'u%d'%e[1]}) for e in ed}
    print(name,'VERIFIED a*T == sum of 3 pairs (independent multiplication on names):',tot==mul(A,T0),flush=True)
    fm=lambda P:' + '.join(''.join(sorted(m)) for m in sorted(names(P),key=sorted)) or '0'
    for j in range(3): print('  (a*(%s) + [%s]) * (a*(%s) + [%s])'%(fm(lf[2*j]),fm(Qo[2*j+1]),fm(lf[2*j+1]),fm(Qo[2*j])))
    json.dump({'graph':name,'edges':ed,'forms':[sorted(names(f),key=sorted) and [sorted(m) for m in names(f)] for f in lf],'quads':[[sorted(m) for m in names(q)] for q in Qo]},open('r178_%s_decomp.json'%name,'w'))
