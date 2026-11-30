# Round 98: machine check of sigma(gamma_2(A)) = floor(rank A / 4) on small ranks (direct SAT, quartic Q = sum of t products of quadrics).
import subprocess, sys, time, itertools
exec(open('r87.py').read().split("\nif __name__=='__main__':")[0])   # pmul, CNF
def gamma2(r):
    p=[(1<<(2*i))|(1<<(2*i+1)) for i in range(r)]
    return {p[i]|p[j] for i in range(r) for j in range(i+1,r)}, 2*r
def sigma_sat(Q,n,t,tl,tag):
    quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(quad)
    c=CNF(2*t*nq); eq={}
    for i in range(t):
        for a,m in enumerate(quad):
            for b,m2 in enumerate(quad):
                if not m&m2: eq.setdefault(m|m2,[]).append(c.AND(2*i*nq+a+1,(2*i+1)*nq+b+1))
    for key in set(eq)|set(Q): c.xor(eq.get(key,[]),1 if key in Q else 0)
    fn='sat/%s.cnf'%tag
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(c.n,len(c.cl))); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in c.cl))
    t0=time.time(); out=subprocess.run(['sat/cdcl',fn,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; dec=None
    if st=='s SATISFIABLE':
        mdl=out.split('\nv ')[1].split('\n')[0]; tot=set(); dec=[]
        for i in range(t):
            A={quad[a] for a in range(nq) if mdl[2*i*nq+a]=='1'}; B={quad[a] for a in range(nq) if mdl[(2*i+1)*nq+a]=='1'}
            dec.append((A,B)); tot^=pmul(A,B)
        assert tot==set(Q)
    return st,dec,time.time()-t0,out.strip().split('\n')[-1]
def show(P,n):
    return ' + '.join(''.join('x%d'%(i+1) for i in range(n) if (m>>i)&1) for m in sorted(P)) or '0'
def hgamma(Q):
    # E(Q) = prod(1 + monomial); gamma_j = degree 4j part
    E={0}
    for m in Q:
        E=E^{x|m for x in E if not x&m} if True else E
    degs={bin(x).count('1') for x in E}
    return max(degs)//4
if __name__=='__main__':
    tests=[(2,1,30),(3,1,30),(4,1,60),(4,2,60),(5,1,60),(5,2,120),(6,3,120),(6,2,float(sys.argv[1]))]
    for r,t,tl in tests:
        Q,n=gamma2(r)
        st,dec,dt,last=sigma_sat(Q,n,t,tl,'g2_%d_%d'%(r,t))
        print('rank %2d (r=%d) t=%d: %-16s predicted sigma=%d  h_gamma=%d  %.1fs %s'%(2*r,r,t,st,r//2,hgamma(Q),dt,last),flush=True)
        if dec and r in (3,5):
            for A,B in dec: print('     (',show(A,n),') * (',show(B,n),')')
