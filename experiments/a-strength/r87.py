# Round 87: direct SAT encoding of "a*T is a sum of s products of quadrics" (forms unknown).
import subprocess, sys, time, itertools, json
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if not m&q:
                x=m|q
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def graph_tensor(nvtx,edges):
    return {(1<<i)|(1<<j)|(1<<(nvtx+k)) for k,(i,j) in enumerate(edges)}, nvtx+len(edges)
class CNF:
    def __init__(s,n): s.n=n; s.cl=[]; s.andv={}
    def new(s): s.n+=1; return s.n
    def emit(s,lits,par):
        k=len(lits)
        if k==0:
            if par: s.cl.append([])
            return
        for signs in itertools.product([0,1],repeat=k):
            if sum(signs)%2!=par: s.cl.append([(-l if g else l) for l,g in zip(lits,signs)])
    def xor(s,lits,par):
        lits=list(lits)
        while len(lits)>4:
            t=s.new(); s.emit([lits[0],lits[1],lits[2],t],0); lits=[t]+lits[3:]
        s.emit(lits,par)
    def AND(s,a,b):
        if (a,b) not in s.andv:
            t=s.new(); s.andv[(a,b)]=t; s.cl+= [[-t,a],[-t,b],[t,-a,-b]]
        return s.andv[(a,b)]
def encode(T,n,s,extra=None):
    quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(quad); qi={m:k for k,m in enumerate(quad)}
    Fv=lambda j,k: j*n+k+1
    Dv=lambda j,q: 2*s*n+j*nq+q+1
    c=CNF(2*s*n+2*s*nq)
    eq={}
    for j in range(2*s):
        for k in range(n):
            for q,m in enumerate(quad):
                if not m&(1<<k): eq.setdefault(m|(1<<k),[]).append(c.AND(Fv(j,k),Dv(j,q)))
    for key in set(eq)|set(T): c.xor(eq.get(key,[]),1 if key in T else 0)
    eq={}
    for i in range(s):
        for q,m in enumerate(quad):
            for q2,m2 in enumerate(quad):
                if not m&m2: eq.setdefault(m|m2,[]).append(c.AND(Dv(2*i,q),Dv(2*i+1,q2)))
    for key,l in eq.items(): c.xor(l,0)
    if extra: extra(c,Fv,Dv,quad)
    return c,quad,Fv,Dv
def solve(T,n,s,tl,tag,extra=None):
    c,quad,Fv,Dv=encode(T,n,s,extra)
    fn='sat/%s.cnf'%tag
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(c.n,len(c.cl))); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in c.cl))
    t0=time.time()
    out=subprocess.run(['sat/cdcl',fn,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; ver=None
    if st=='s SATISFIABLE':
        m=out.split('\nv ')[1].split('\n')[0]
        a=1<<n; tot=set(); prods=[]
        for i in range(s):
            l={1<<k for k in range(n) if m[Fv(2*i,k)-1]=='1'}; mm={1<<k for k in range(n) if m[Fv(2*i+1,k)-1]=='1'}
            B=set(quad[q] for q in range(len(quad)) if m[Dv(2*i,q)-1]=='1'); A=set(quad[q] for q in range(len(quad)) if m[Dv(2*i+1,q)-1]=='1')
            P=pmul({a},l)^A; Q=pmul({a},mm)^B; prods.append((sorted(P),sorted(Q))); tot^=pmul(P,Q)
        ver=(tot==pmul({a},T)); json.dump(prods,open('sat/%s_model.json'%tag,'w'))
    return st,ver,c.n,len(c.cl),time.time()-t0,out.strip().split('\n')[-1]
C=lambda k:[(i,(i+1)%k) for i in range(k)]
if __name__=='__main__':
    tests=[('triangle s=1',graph_tensor(3,C(3)),1,60),('2K2 s=1',({0b000111,0b111000},6),1,60),
           ('C4 s=2',graph_tensor(4,C(4)),2,60),('C4 s=1',graph_tensor(4,C(4)),1,60),
           ('C5 s=3',graph_tensor(5,C(5)),3,60),('C5 s=2',graph_tensor(5,C(5)),2,float(sys.argv[1]))]
    for name,(T,n),s,tl in tests:
        r=solve(T,n,s,tl,name.replace(' ','_').replace('=',''))
        print('%-14s %-16s verified=%s vars %d clauses %d %.1fs  %s'%(name,r[0],r[1],r[2],r[3],r[4],r[5]),flush=True)
