"""Produce a CNF refutation for a reduced patch and replay its resolution trace."""
import argparse
import ctypes as C
from collections import Counter
from pathlib import Path
import json
from patch_refute import equations
from row_lift_walk import indices
from tangent_delta import witness

def cnf(K,core_path=None):
    n,rules=equations(witness(),K,set(json.loads((core_path or Path(f'patch-cores/{K}.json')).read_text())))
    clauses=[]
    gates={}
    def gate(op,a,b):
        nonlocal n
        key=op,*sorted((a,b))
        if key in gates: return gates[key]
        n+=1
        r=gates[key]=n
        if op=='and': clauses.extend([(-a,-b,r),(a,-r),(b,-r)])
        else: clauses.extend([(a,b,-r),(-a,-b,-r),(a,-b,r),(-a,b,r)])
        return r
    def parity(vars):
        it=iter(vars)
        a=next(it)
        for b in it: a=gate('xor',a,b)
        return a
    def affine(a): return (-1 if a&1 else 1)*parity(indices(a&~1))
    for rhs,terms in rules:
        values=Counter()
        for a,b in terms:
            if not a or not b: continue
            if a==1 and b==1:
                rhs ^= 1
            else:
                if a==1 or b==1: v=affine(max(a,b))
                elif a==b: v=affine(a)
                elif a^b==1: continue
                else: v=gate('and',affine(a),affine(b))
                if v<0: rhs ^= 1
                values[abs(v)] += 1
        active=sorted(v for v,count in values.items() if count%2)
        if active:
            v=parity(active)
            clauses.append((v if rhs else -v,))
        elif rhs: clauses.append(())
    return clauses

def produce(libpath,clauses,path):
    lib=C.CDLL(libpath)
    p=C.c_void_p
    for name,args,ret in [('picosat_init',[],p),('picosat_enable_trace_generation',[p],C.c_int),
                          ('picosat_add',[p,C.c_int],C.c_int),('picosat_sat',[p,C.c_int],C.c_int),
                          ('picosat_write_extended_trace',[p,p],None),('picosat_reset',[p],None)]:
        fn=getattr(lib,name)
        fn.argtypes=args
        fn.restype=ret
    solver=lib.picosat_init()
    assert lib.picosat_enable_trace_generation(solver)
    for clause in clauses:
        for v in (*clause,0): lib.picosat_add(solver,v)
    status=lib.picosat_sat(solver,-1)
    assert status==20,status
    libc=C.CDLL(None)
    libc.fopen.argtypes=[C.c_char_p,C.c_char_p]
    libc.fopen.restype=p
    f=libc.fopen(str(path).encode(),b'w')
    assert f
    lib.picosat_write_extended_trace(solver,f)
    libc.fclose.argtypes=[p]
    libc.fclose(f)
    lib.picosat_reset(solver)

def check(clauses,lines):
    known={}
    originals=derived=0
    for line in lines:
        vals=list(map(int,line.split()))
        if not vals: continue
        label=vals[0]
        cut=vals.index(0,1)
        clause=frozenset(vals[1:cut])
        parents=vals[cut+1:-1]
        assert vals[-1]==0 and label not in known
        if not parents:
            assert 1<=label<=len(clauses) and clause==frozenset(clauses[label-1])
            originals+=1
        else:
            # An antecedent list can be unordered. Check the recorded clause by
            # reverse unit propagation using only those earlier antecedents.
            assignment={-v for v in clause}
            pending=[known[i] for i in parents]
            while True:
                rem=[]
                conflict=False
                for c in pending:
                    if c & assignment: continue
                    left=[v for v in c if -v not in assignment]
                    if not left:
                        conflict=True
                        break
                    if len(left)==1: assignment.add(left[0])
                    else: rem.append(c)
                if conflict: break
                assert len(rem)<len(pending),'non-RUP dependency list'
                pending=rem
            derived+=1
        known[label]=clause
    assert frozenset() in known.values()
    return originals,derived

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('K',type=int)
    ap.add_argument('trace',type=Path)
    ap.add_argument('--library')
    args=ap.parse_args()
    clauses=cnf(args.K)
    if args.library: produce(args.library,clauses,args.trace)
    if args.trace.suffix=='.xz':
        import lzma
        stream=lzma.open(args.trace,mode='rt')
    else:
        stream=args.trace.open()
    with stream as f: counts=check(clauses,f)
    print('K',args.K,'CNF clauses',len(clauses),'replayed original and derived clauses',counts)
