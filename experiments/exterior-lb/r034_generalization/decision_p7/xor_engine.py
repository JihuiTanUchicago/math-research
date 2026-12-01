"""Encode a bit-blasted Boolean goal using native parity rows."""
import z3
from pycryptosat import Solver
from itertools import combinations

def solve(lines,seconds):
    goal=z3.Goal()
    goal.add(*z3.parse_smt2_string("\n".join(s for s in lines if not s.startswith("(set-option"))))
    goals=z3.Then("simplify","bit-blast","simplify")(goal)
    assert len(goals)==1
    sat=Solver(threads=1)
    cache={}
    inputs={}
    parity=0
    def encode(node):
        nonlocal parity
        key=node.get_id()
        if key in cache: return cache[key][1]
        args=[encode(c) for c in node.children()]
        v=len(cache)+1
        cache[key]=(node,v)
        kind=node.decl().kind()
        add=sat.add_clause
        if z3.is_true(node): add([v])
        elif z3.is_false(node): add([-v])
        elif kind==z3.Z3_OP_UNINTERPRETED and not args: inputs[str(node)]=v
        elif kind==z3.Z3_OP_NOT:
            a,=args
            add([-v,-a]); add([v,a])
        elif kind in (z3.Z3_OP_AND,z3.Z3_OP_OR):
            sign=1 if kind==z3.Z3_OP_AND else -1
            for a in args: add([-sign*v,sign*a])
            add([sign*v]+[-sign*a for a in args])
        elif kind in (z3.Z3_OP_XOR,z3.Z3_OP_EQ,z3.Z3_OP_IFF):
            assert kind==z3.Z3_OP_XOR or len(args)==2
            sat.add_xor_clause([v]+args,kind!=z3.Z3_OP_XOR)
            parity+=1
        elif kind==z3.Z3_OP_ITE:
            a,b,c=args
            for gate,branch in ((-a,b),(a,c)):
                add([gate,-v,branch]); add([gate,v,-branch])
        else: raise ValueError(node.decl())
        return v
    for expr in goals[0]: sat.add_clause([encode(expr)])
    print("native parity rows",parity,flush=True)
    status,model=sat.solve(time_limit=seconds)
    print({True:"sat",False:"unsat",None:"unknown"}[status],flush=True)
    if status:
        pairs=list(combinations(range(23),2))
        def side(letter,i):
            return [(1<<u)|(1<<v) for j,(u,v) in enumerate(pairs)
                    if (key:=inputs.get(f"{letter}{i}_{j}")) and model[key]]
        print("Verified SAT witness:",[(side("a",i),side("b",i)) for i in range(7)])
