import sys, itertools, time
from pycryptosat import Solver
def run(a,b,c,r):
    s=Solver(threads=1); nv=[0]
    def new():
        nv[0]+=1; return nv[0]
    A=[(i,j) for i in range(a) for j in range(b)]; B=[(j,k) for j in range(b) for k in range(c)]; C=[(k,i) for k in range(c) for i in range(a)]
    va={(x,l):new() for x in A for l in range(r)}; vb={(x,l):new() for x in B for l in range(r)}; vc={(x,l):new() for x in C for l in range(r)}
    terms=[((i,j),(j,k),(k,i)) for i in range(a) for j in range(b) for k in range(c)]
    for p in range(r):
        for q in range(r):
            for t in range(r):
                ys=[]
                for (x,y,z) in terms:
                    u,v,w=va[(x,p)],vb[(y,q)],vc[(z,t)]
                    g=new(); ys.append(g)
                    s.add_clause([-g,u]);s.add_clause([-g,v]);s.add_clause([-g,w]);s.add_clause([g,-u,-v,-w])
                s.add_xor_clause(ys, p==q==t)
    t0=time.time(); sat,sol=s.solve()
    print(f"<{a},{b},{c}> r={r} F_2: {'SAT' if sat else 'UNSAT'} ({time.time()-t0:.1f}s)",flush=True)
    if sat:
        # verify
        import numpy as np
        ok=True
        for p in range(r):
          for q in range(r):
            for t in range(r):
              val=sum(sol[va[(x,p)]] and sol[vb[(y,q)]] and sol[vc[(z,t)]] for (x,y,z) in terms)%2
              ok&= (val==(1 if p==q==t else 0))
        print("  verified:",ok)
a,b,c,r=map(int,sys.argv[1:5]); run(a,b,c,r)
