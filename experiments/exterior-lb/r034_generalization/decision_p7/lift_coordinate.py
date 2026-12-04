"""Try one-coordinate extensions of the independently multiplied projected completions."""
from itertools import combinations
from check_coordinate_cover import input_forms, solve_projection
from decide import code_target
from projected_repairs import vertices,reference,project
from common_contraction import dimensions


def extend(forms,pure,target,removed,s):
    outside=sorted(set(vertices)-set(removed))
    rho=len(forms)
    pivots={}
    for r in range(2):
        for a,b in combinations(outside,2):
            row=0
            for i,f in enumerate(forms):
                if (a,b) in pure[i]:
                    row |= 1<<(r*rho+i)
                for v,w in ((a,b),(b,a)):
                    if v in f[r]:
                        row |= 1<<(2*rho+rho*(w-2)+i)
            rhs=int((r,*sorted((a,b,s))) in target)
            while row:
                p=row.bit_length()-1
                if p not in pivots:
                    pivots[p]=row,rhs
                    break
                other,parity=pivots[p]
                row^=other
                rhs^=parity
            else:
                if rhs:
                    return None
    solution=0
    for p,(row,rhs) in sorted(pivots.items()):
        if rhs^((row&solution).bit_count()%2):
            solution|=1<<p
    newforms=[[f-{s} for f in pair] for pair in forms]
    newpure=[set(edges) for edges in pure]
    for i in range(rho):
        for r in range(2):
            if solution>>(r*rho+i)&1:
                newforms[i][r].add(s)
        for w in outside:
            if solution>>(2*rho+rho*(w-2)+i)&1:
                newpure[i].add(tuple(sorted((s,w))))
    kept=set(outside)|{s}
    observed=set()
    for i,pair in enumerate(newforms):
        for r,ls in enumerate(pair):
            for a,b in newpure[i]:
                for w in (ls&kept)-{a,b}:
                    observed.symmetric_difference_update([(r,*sorted((a,b,w)))])
    assert observed=={q for q in target if set(q[1:])<=kept}
    return newforms,newpure


if __name__=='__main__':
    forms=input_forms()
    ref,rows=reference()
    target=code_target(7,3)
    trials=passes=0
    for subset in combinations(vertices,3):
        deleted=sum(1<<v for v in subset)
        if dimensions(*project(ref,rows,deleted))[1]:
            continue
        pure=solve_projection(forms,target,subset,return_pure=True)
        for s in subset:
            lift=extend(forms,pure,target,subset,s)
            success=lift is not None
            print(subset,'restore',s,'linear extension',success)
            trials+=1
            passes+=success
            if success:
                remaining=tuple(v for v in subset if v!=s)
                for w in remaining:
                    second=extend(*lift,target,remaining,w)
                    print("second restore",w,"consistent",second is not None)
                    if second:
                        last=next(z for z in remaining if z!=w)
                        third=extend(*second,target,(last,),last)
                        print("third restore",last,"consistent",third is not None)

    print('tested',trials,'consistent',passes)
