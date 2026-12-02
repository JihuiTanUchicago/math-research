"""Audit and summarize all adaptive trajectories after the solver exits."""
from pathlib import Path
import json
from learn_audit import audit
from extension_audit import audit as audit_extension
from compare_check import audit_contracted,check_emitter,support,target,pair_index


def check_mixed(name,rho,initial=()):
    candidates=[json.loads(l) for l in Path(name+".jsonl").read_text().splitlines()]
    position=0
    cuts=list(initial)
    fallback=0
    checks=0
    for line in Path(name+".log").read_text().splitlines():
        if not line.startswith(("mixed_slices ","image_rank ")):
            continue
        model=candidates[position]
        rows=[]
        for r in (0,1):
            linear=[]
            for i,pair in enumerate(model):
                for side in (0,1):
                    if side==0 and i<14-rho:
                        continue
                    bits=int(pair[1-side],16)
                    linear.append(sum(1<<v for v in range(2,23) if bits>>pair_index[r,v]&1))
            rows.append(linear)
        def survives(r,ds):
            return any((w&d).bit_count()%2 for w in rows[r] for d in ds)
        for r,ds in cuts:
            assert survives(r,ds)
            checks+=1
        if line.startswith("mixed_slices "):
            for r,ds in json.loads(line.split(" ",1)[1]):
                assert not survives(r,ds)
                terms={q^(1<<r) for q in target(3) if q & (1<<r)}
                assert len(support(ds)&terms)%2
                cuts.append((r,ds))
        else:
            fallback+=1
        position+=1
    assert position==len(candidates)
    print(name,"new mixed cuts",len(cuts)-len(initial),"prior-cut checks",checks,"full-image fallback models",fallback)
    return cuts


def summary():
    for name in ("common","separate","triple","contracted","extension10","extension14","rank310","rank314","mixed","continue"):
        lines=Path("compare-"+name+".log").read_text().splitlines()
        actual=[q for q in lines if q in ("unknown","unsat","sat")]
        assert len(actual)<=1
        if not actual:
            assert name!="continue"
        sampled=sum(1 for line in Path("compare-"+name+".jsonl").open())
        assert sampled==sum(l.startswith(("image_rank ","mixed_slices ")) for l in lines)
        passes=sum(l.startswith("image_rank ") and l.endswith("pass") for l in lines)
        print(name,actual[0] if actual else "interrupted/unknown",next((l for l in lines if l.startswith("elapsed_seconds=")),"elapsed unavailable"),
              "candidates",sampled,"full image passes",passes)


if __name__=="__main__":
    summary()
    for name,seed in [("common","learn-common"),("separate","learn-restart10"),
                      ("triple","learn-common"),("contracted","learn-common")]:
        base="compare-"+name
        audit(base+".log",base+".jsonl",3,json.loads(Path(seed+".json").read_text()))
    for name in ("extension10","extension14","rank310","rank314"):
        audit_extension("compare-"+name)
    check_emitter()
    audit_contracted()
    cuts=check_mixed("compare-mixed",10)
    check_mixed("compare-continue",10,cuts)
