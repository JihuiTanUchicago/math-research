"""Compile exact simultaneous image membership into target-visible scalar tests."""
import json
from pathlib import Path
from shared_cubic import certificates,load_forms,vertices,triples
from decide import code_target


def target_rows(lam):
    return [{sum(1<<v for v in q[1:]) for q in code_target(7,lam) if q[0]==r} for r in (0,1)]


def image(forms,fs):
    result={0}
    for form in forms:
        for v in vertices:
            col={m|(1<<v) for m in form if not m&(1<<v)}
            value=sum((len(col&f)%2)<<i for i,f in enumerate(fs))
            if value not in result:
                result.update([x^value for x in result])
    return result


def compile_tests(fs,targets):
    span={frozenset()}
    for f in fs:
        span.update([s^f for s in span])
    return [sorted(s) for s in sorted(span,key=lambda s:(len(s),sorted(s)))
            if any(len(t&s)%2 for t in targets)]


if __name__=="__main__":
    forms=load_forms("shared-models.jsonl")
    fs=[set(f) for f in json.loads(Path("shared-portfolio.json").read_text())]
    targets=target_rows(3)
    _,support=certificates(forms)
    g=set(support)
    # Extend the archived basis by mixing the new separator with an old test.
    # Each individual coordinate remains feasible on the observed anchor.
    im=image(forms,fs)
    assert len(im)==2**len(fs)
    h=next(f for f in fs if any(len((f^g)&t)%2 for t in targets))
    fs.append(h^g)
    im=image(forms,fs)
    rhs=[sum((len(f&t)%2)<<i for i,f in enumerate(fs)) for t in targets]
    print("coordinate count",len(fs),"image dimension",len(im).bit_length()-1,
          "coordinate tests pass",all(any(x>>i&1 for x in im) for i in range(len(fs))))
    print("two target vectors",rhs,"joint membership",[y in im for y in rhs],
          "separator terms",len(g))
    assert all(any(x>>i&1 for x in im) for i in range(len(fs))) and any(y not in im for y in rhs)
    Path("joint-basis.json").write_text(json.dumps([sorted(f) for f in fs])+"\n")
    for lam in (2,3):
        active=compile_tests(fs,target_rows(lam))
        Path(f"joint-tests{lam}.json").write_text(json.dumps(active)+"\n")
        print("lambda",lam,"visible functionals",len(active))


def coupled(fs,target,index,names):
    """Bind both projected target rows to their actual mixed coefficients."""
    from shared_cubic import triples
    allowed=set(triples)
    rows=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in (0,1)]
    for f in fs:
        support=set(f)
        if not support or len(f)!=len(support) or not support<=allowed:
            raise ValueError("invalid cubic support")
        contractions=[]
        for v in vertices:
            cols=[index[tuple(j for j in vertices if j!=v and m>>j&1)] for m in f if m>>v&1]
            if cols: contractions.append((v,cols))
        for r,t in enumerate(rows):
            terms=[]
            for pure,mixed in (("a","b"),("b","a")):
                for P,B in zip(names[pure],names[mixed]):
                    for v,cols in contractions:
                        bits=[P[j] for j in cols]
                        parity=bits[0] if len(bits)==1 else "(xor "+" ".join(bits)+")"
                        terms.append("(and "+parity+" "+B[index[r,v]]+")")
            value="(xor "+" ".join(terms)+")"
            yield "(assert "+(value if len(t&support)%2 else "(not "+value+")")+")"
