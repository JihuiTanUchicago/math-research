import sys
exec(open('r86.py').read().split("\nif __name__=='__main__':")[0])
_build=build
def build_skip(skip):
    def b(Tt,Fl,extra_units=()):
        nvar=[6*78]; clauses=[]
        def new():
            nvar[0]+=1; return nvar[0]
        def emit(lits,par):
            k=len(lits)
            if k==0:
                if par: clauses.append([])
                return
            for signs in itertools.product([0,1],repeat=k):
                if sum(signs)%2!=par: clauses.append([(-l if s else l) for l,s in zip(lits,signs)])
        def xor_clauses(lits,par):
            lits=list(lits)
            while len(lits)>4:
                t=new(); emit([lits[0],lits[1],lits[2],t],0); lits=[t]+lits[3:]
            emit(lits,par)
        eq={}
        for i in range(6):
            fb=1<<Fl[i]
            for n,m in enumerate(quad):
                if not m&fb: eq.setdefault(m|fb,[]).append(78*i+n+1)
        for k in set(eq)|set(Tt): xor_clauses(eq.get(k,[]),1 if k in Tt else 0)
        andv={}
        def AND(a,b_):
            if (a,b_) not in andv:
                t=new(); andv[(a,b_)]=t
                clauses.append([-t,a]); clauses.append([-t,b_]); clauses.append([t,-a,-b_])
            return andv[(a,b_)]
        eqs={}
        for i in range(3):
            for n,m in enumerate(quad):
                for n2,q in enumerate(quad):
                    if not m&q: eqs.setdefault(m|q,[]).append(AND(78*(2*i)+n+1,78*(2*i+1)+n2+1))
        for k,l in eqs.items():
            if k in skip: continue
            xor_clauses(l,0)
        for u in extra_units: clauses.append([u])
        return nvar[0],clauses
    return b
Q0=[{M(4,9)},{M(4,8),M(2,7)},{M(0,10),M(0,5)},{M(10,12),M(5,12)},{M(1,6)},{M(0,1)}]
print('near-miss defect',show(defect(Q0)))
build=build_skip(defect(Q0))
r=solve(T,F,60,'dbg1'); print('target minus the defect equation (must be SAT):',r[0],r[5],'verified L:', r[1] is not None and lhs(r[1])==T, 'defect:', show(defect(r[1])) if r[1] else None)
# with near-miss forced by units
units=[]
for i in range(6):
    for n,m in enumerate(quad): units.append((78*i+n+1) if m in Q0[i] else -(78*i+n+1))
r=solve(T,F,60,'dbg2',extra_units=units); print('same with near-miss forced (must be SAT):',r[0],r[5])
build=_build
r=solve(T,F,60,'dbg3',extra_units=units); print('full target with near-miss forced (must be UNSAT):',r[0],r[5])
