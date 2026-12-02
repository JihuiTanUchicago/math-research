import itertools, numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool
src=open('r572_subrank.py').read().split('tests = {')[0]
src=src.replace("s = Cadical153(bootstrap_with=cl); res = s.solve(); s.delete(); return res","s = Cadical153(bootstrap_with=cl); res = s.solve(); m=set(x for x in (s.get_model() or []) if x>0); s.delete(); return res and ([[int(A[i][a] in m) for a in range(dims[0])] for i in range(r)],[[int(B[i][a] in m) for a in range(dims[1])] for i in range(r)],[[int(C[i][a] in m) for a in range(dims[2])] for i in range(r)])")
exec(src)
exec(open('r585_bad.py').read().split('r=int(sys.argv[1])')[0].split('exec(')[0])
import sys
def tens(r,p0,p1,q0,q1,s0,s1):
    T=np.zeros((r,r,r),dtype=int)
    for i in range(r): T[i,i,i]=1
    for a,b,c in [(p1,q0,s0),(p0,q1,s0),(p0,q0,s1)]: T=(T+np.einsum('i,j,k->ijk',a,b,c))%2
    return T
E=np.eye(3,dtype=int)
for p1,q1,s1 in [((1,1,1),(1,1,1),(1,1,1)),((0,0,0),(0,0,0),(0,0,0)),((1,0,0),(0,1,0),(0,0,1)),((0,1,1),(1,0,1),(1,1,0))]:
    T=tens(3,E[0],np.array(p1),E[1],np.array(q1),E[2],np.array(s1)); cells=[tuple(x) for x in zip(*np.nonzero(T))]
    print("p1,q1,s1=",p1,q1,s1,"support",cells); print("  maps A,B,C:",subrank_ge([3]*3,cells,2))
