"""Cubic tests for the common pure-factor span of several relaxed assignments."""
from itertools import combinations
from pathlib import Path
import json
from core_check import pairs,targets

vertices=range(2,23)
triples=[sum(1<<v for v in t) for t in combinations(vertices,3)]
target_rows=[{sum(1<<v for v in q[1:]) for q in targets if q[0]==r} for r in (0,1)]


def image_separators(forms, rows_to_match=target_rows):
    rows={q:0 for q in triples}
    for i,form in enumerate(forms):
        for m in form:
            for j,v in enumerate(vertices):
                if not m&(1<<v):
                    rows[m|(1<<v)] |= 1<<(21*i+j)
    basis={}
    best={}
    for j,q in sorted(enumerate(triples),key=lambda item:(rows[item[1]].bit_count(),item[0])):
        row=rows[q]
        trace=1<<j
        value=sum(1<<r for r,t in enumerate(rows_to_match) if q in t)
        while row:
            k=row.bit_length()-1
            if k not in basis:
                basis[k]=(row,trace,value)
                break
            a,b,c=basis[k]
            row ^= a
            trace ^= b
            value ^= c
        if not row and value and (value not in best or trace.bit_count()<best[value].bit_count()):
            best[value]=trace
    return len(basis),{s:[q for j,q in enumerate(triples) if trace>>j&1]
                       for s,trace in best.items()}


def certificates(forms, rows_to_match=target_rows):
    rank,options=image_separators(forms,rows_to_match)
    return rank,min(options.values(),key=len,default=[])


def separating_plane(forms,rows_to_match):
    rank,options=image_separators(forms,rows_to_match)
    if len(options)<2:
        return rank,list(options.values())
    # Distinct nonzero two-bit evaluations are linearly independent.
    a,b=min(combinations(options.values(),2),key=lambda p:len(set(p[0])|set(p[1])))
    return rank,[a,b,sorted(set(a)^set(b))]


def load_forms(path):
    model=json.loads(Path(path).read_text().splitlines()[0])
    return [{p for j,p in enumerate(pairs) if p&3==0 and int(w,16)>>j&1} for pair in model for w in pair]


if __name__=="__main__":
    paths=["core-models.jsonl","core-more.jsonl","core-probe-models.jsonl",
           "core-triple-models.jsonl","core-union-models.jsonl"]
    forms=[load_forms(p) for p in paths]
    saved=[]
    for k in range(1,len(paths)+1):
        rank,f=certificates(sum(forms[:k],[]))
        print("anchors",k,"image rank",rank,"cubic certificate terms",len(f))
        if f:
            saved.append(dict(anchors=paths[:k],support=f))
    Path("shared-cubic.json").write_text(json.dumps(saved)+"\n")
    selected=[saved[-1]["support"]]
    assert len(saved[-1]["anchors"])==4
    Path("shared-four.json").write_text(json.dumps(selected)+"\n")
    from decide import code_target
    harmonic=code_target(7,2)
    assert any(sum(sum(1<<v for v in q[1:]) in selected[0] for q in harmonic if q[0]==r)%2
               for r in (0,1))
    Path("shared-common.json").write_text(json.dumps(selected)+"\n")


def emit(functionals,target,pairs_index,names):
    """For each target-visible functional require a surviving contraction."""
    t=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in (0,1)]
    for f in functionals:
        support=set(f)
        if len(support)!=len(f) or not support<=set(triples):
            raise ValueError("invalid pure cubic functional")
        if not any(len(support & row)%2 for row in t):
            raise ValueError("functional vanishes on both target rows")
        groups=[]
        for v in vertices:
            indices=[pairs_index[tuple(i for i in vertices if q>>i&1 and i!=v)]
                     for q in sorted(support) if q>>v&1]
            if indices: groups.append(indices)
        terms=[]
        for side in "ab":
            for form in names[side]:
                for group in groups:
                    bits=[form[j] for j in group]
                    terms.append(bits[0] if len(bits)==1 else "(xor "+" ".join(bits)+")")
        yield "(assert (or "+" ".join(terms)+"))"
