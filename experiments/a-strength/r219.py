import sys,itertools,subprocess,collections,time,os
def encode(n,label,slots,classes,T,fn):
    # slots: list of form index or -1 ; classes[s]: frozenset of 2 labels (or 1 label for same-label pairs) or None (quadric zero)
    nv=0; var={}; cl=[]
    def new():
        nonlocal nv; nv+=1; return nv
    def xor(vs,rhs):
        vs=list(vs)
        if not vs:
            if rhs: cl.append([])
            return
        while len(vs)>3:
            t=new(); a,b,c=vs[0],vs[1],vs[2]
            for sa in (1,-1):
                for sb in (1,-1):
                    for sc in (1,-1):
                        par=(sa<0)^(sb<0)^(sc<0)    # parity of a^b^c when literal true pattern... encode t = a^b^c
                        # assignment a=(sa>0), b=(sb>0), c=(sc>0): t must equal a^b^c
                        val=(sa>0)^(sb>0)^(sc>0)
                        cl.append([-sa*a,-sb*b,-sc*c,(t if val else -t)])
            vs=[t]+vs[3:]
        k=len(vs)
        for signs in itertools.product((0,1),repeat=k):
            if sum(signs)%2!=rhs:   # forbid assignments with wrong parity
                cl.append([(-v if sg else v) for v,sg in zip(vs,signs)])
    monos=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]
    for s,c in enumerate(classes):
        if c is None: continue
        for m in monos:
            i=m.bit_length()-1; j=(m&-m).bit_length()-1
            if frozenset((label[i],label[j]))==c and (label[i]!=label[j] or len(c)==1): var[(s,m)]=new()
    L=collections.defaultdict(list)
    for (s,m),v in var.items():
        f=slots[s]
        if f>=0 and not m>>f&1: L[m|(1<<f)].append(v)
    Ts=set(T)
    for m in set(L)|Ts: xor(L.get(m,[]),1 if m in Ts else 0)
    S=collections.defaultdict(list)
    for i in range(len(slots)//2):
        A=[(m,v) for (s,m),v in var.items() if s==2*i]; B=[(m,v) for (s,m),v in var.items() if s==2*i+1]
        for m,a in A:
            for m2,b in B:
                if m&m2: continue
                t=new(); cl.append([-t,a]); cl.append([-t,b]); cl.append([t,-a,-b]); S[m|m2].append(t)
    for m,vs in S.items(): xor(vs,0)
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(nv,len(cl)))
        for c in cl: f.write(' '.join(map(str,c))+' 0\n')
    return var,nv,len(cl)
def solve(fn,tl):
    o=subprocess.run(['sat/cdcl4',fn,str(tl)],capture_output=True,text=True).stdout
    return ([l for l in o.split('\n') if l.startswith('s ')] or ['none'])[0],o
F=frozenset
if __name__=='__main__':
    tag=os.getpid()
    # toy: K2 + K2 in 2 pairs (double duty)
    n=6; label=['X1','X2','U1','U1','U2','U2']; T=[(1<<0)|(1<<2)|(1<<3),(1<<1)|(1<<4)|(1<<5)]
    encode(n,label,[2,4,-1,-1],[F(('X1','U1')),F(('X2','U2')),F(('X1','U2')),F(('U1','X2'))],T,'sat/t%d.cnf'%tag); print('toy K2+K2 double duty:',solve('sat/t%d.cnf'%tag,20)[0])
    encode(n,label,[2,4,-1,-1],[F(('X1','U1')),F(('X2','U2')),None,None],T,'sat/t%d.cnf'%tag); print('toy without the mixed pair (must be UNSAT):',solve('sat/t%d.cnf'%tag,20)[0])
    # 2 C5
    C5=[(i,(i+1)%5) for i in range(5)]; ed=C5+[(5+i,5+(i+1)%5) for i in range(5)]
    n=20; T=[(1<<e)|(1<<(10+v))|(1<<(10+w)) for e,(v,w) in enumerate(ed)]
    label=['X1']*5+['X2']*5+['U1']*5+['U2']*5
    types=[(F(('X1','U1')),F(('X2','U2'))),(F(('X1','U2')),F(('U1','X2'))),(F(('X1','X2')),F(('U1','U2'))),
           (F(('X1','U1')),F(('X1','U1'))),(F(('X1',)),F(('U1',))),(F(('X2','U2')),F(('X2','U2'))),(F(('X2',)),F(('U2',)))]
    shapes=[[10,15,12,17,13,18],[10,17,12,15,13,18],[10,12,13,15,17,18],[10,12,13,17,15,18],[10,15,12,13,17,18]]
    t0=time.time(); res=collections.Counter(); sat=[]
    for sh in shapes:
        fc=[F(('X1','U1')) if f<15 else F(('X2','U2')) for f in sh]
        for a,b in itertools.combinations_with_replacement(range(7),2):
            _,nvv,ncl=encode(n,label,sh+[-1]*4,fc+list(types[a])+list(types[b]),T,'sat/t%d.cnf'%tag)
            r,_=solve('sat/t%d.cnf'%tag,30); res[r]+=1
            if r!='s UNSATISFIABLE': sat.append((sh,a,b,r))
        print('shape',sh,dict(res),'%.0fs'%(time.time()-t0),flush=True)
    print('2 C5 graded, 5 shapes x 28 type choices:',dict(res),'non-UNSAT:',sat[:5])
