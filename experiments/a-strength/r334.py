# r334.py: solve a DIMACS file with CaDiCaL (python-sat); prints status and the model as a 0/1 string (same 'v' format as sat/cdcl)
# usage: python3 r334.py file.cnf   (use the shell 'timeout' for a time limit)
import sys,time
from pysat.formula import CNF
from pysat.solvers import Solver
ARGV334=sys.argv[1:]
f=CNF(from_file=ARGV334[0]); t0=time.time()
name=ARGV334[1] if len(ARGV334)>1 else 'cadical153'
with Solver(name=name,bootstrap_with=f.clauses) as s:
    r=s.solve()
    print('s SATISFIABLE' if r else 's UNSATISFIABLE')
    if r:
        m=set(x for x in s.get_model() if x>0)
        print('v',''.join('1' if i in m else '0' for i in range(1,f.nv+1)))
    print('c solver',name,'time %.1f'%(time.time()-t0),flush=True)
