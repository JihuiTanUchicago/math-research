"""Eliminate all old pure variables by independent target-y slices."""
from itertools import combinations
from pathlib import Path
import json
import subprocess
from functools import cache
from tempfile import TemporaryDirectory

@cache
def scanner():
    directory = TemporaryDirectory(prefix="r034-column-")
    binary = Path(directory.name) / "scan"
    source = Path(__file__).with_name("column_scan.cpp")
    subprocess.run(["c++", "-std=c++17", "-O3", str(source), "-o", str(binary)], check=True)
    return directory, binary
from check_coordinate_cover import input_forms
from decide import code_target


def prepare(forms,kept,new):
    # h_{b,i} is the coefficient vector of y_b in pure quadratic i.
    m=len(kept)
    n=10*m
    target=code_target(7,3)
    pivots={}
    for r in (0,1):
        for j,k in combinations(range(m),2):
            a,b=kept[j],kept[k]
            lhs=0
            for i,pair in enumerate(forms):
                lhs |= (int(a in pair[r])<<(i*m+k)) | (int(b in pair[r])<<(i*m+j))
            rhs=sum(int((r,y,a,b) in target)<<(y-2) for y in range(2,9))
            while lhs:
                h=lhs.bit_length()-1
                if h not in pivots:
                    pivots[h]=lhs,rhs
                    break
                v,q=pivots[h]
                lhs^=v
                rhs^=q
            else:
                if rhs:
                    raise ValueError("outside not jointly feasible")
    def solve(x,col):
        for h,(row,rhs) in sorted(pivots.items()):
            bit=((rhs>>col)&1 if col is not None else 0)^((row&x).bit_count()%2)
            x|=bit<<h
        return x
    ker=[solve(1<<i,None) for i in range(n) if i not in pivots]
    particular=[solve(0,b) for b in range(7)]
    const=[sum(int(w in forms[i][r])<<(r*m+j) for r in (0,1) for j,w in enumerate(kept)) for i in range(10)]
    rhs=[sum(int((r,y,*sorted((new,w))) in target)<<(r*m+j) for r in (0,1) for j,w in enumerate(kept)) for y in range(2,9)]
    shift=[[(x>>(i*m)&((1<<m)-1))<<(r*m) for r in (0,1) for i in range(10)] for x in ker+particular]
    return m,ker,const,rhs,shift


def enumerate_columns(forms,kept,new):
    m,ker,const,rhs,shift=prepare(forms,kept,new)
    data=[m,len(ker),*const,*rhs,*(a for row in shift for a in row)]
    out=subprocess.run([scanner()[1]],input=' '.join(map(str,data)),text=True,capture_output=True,check=True).stdout
    return [int(s) for s in out.split()]


def assign(forms,v,word):
    return [[(ls-{v})|({v} if word>>(10*r+i)&1 else set()) for r,ls in enumerate(pair)] for i,pair in enumerate(forms)]


if __name__=='__main__':
    forms=input_forms()
    kept=sorted(set(range(9,23))-{15,18,19})
    first=assign(forms,15,0)
    for v,w in ((18,19),(19,18)):
        survivors=enumerate_columns(first,sorted(kept+[15]),v)
        print("first column 15=0; next",v,"tested",1<<20,"feasible",len(survivors),"first values",survivors[:8],flush=True)
        if survivors:
            final=enumerate_columns(assign(first,v,survivors[0]),sorted(kept+[15,v]),w)
            print("third",w,"tested",1<<20,"feasible",len(final),"first values",final[:8],flush=True)
            if final:
                model=assign(assign(first,v,survivors[0]),w,final[0])
                from check_coordinate_cover import solve_projection
                pure=solve_projection(model,code_target(7,3),(),return_pure=True)
                print("full joint cubic multiplied",sum(map(len,pure)),flush=True)
                Path('column-cubic-witness.json').write_text(json.dumps({'forms':[[sorted(f) for f in pair] for pair in model],'pure':[sorted(p) for p in pure]})+'\n')
                break
