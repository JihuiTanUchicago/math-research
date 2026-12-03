"""Rebuild logical refinements from an archived unrestricted solver log."""
import json
from itertools import combinations
from pathlib import Path
from compare_isotropic import exterior, triple, emit_triple
from shared_cubic import emit
from extension_probe import certificate, emit as extension_cut
from contracted_probe import emit as contracted_cut


def restore(mode,path,target,active,names,pair_index,zeros,rho):
    rows=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in (0,1)]
    masks=set()
    clauses=[]
    directions=None
    extension=None
    for line in Path(path).read_text().splitlines():
        if line.startswith("violated="):
            masks.update(map(int,line.split("add_masks=")[1].split(",")))
        elif line.startswith("row_completion_cut "):
            from projected_dual import exact_pairing
            support=json.loads(line.split(" ",1)[1])
            if (mode not in ("joint-scalar","joint-staged","joint-color","joint-pencil") or not support or len(set(support))!=len(support)
                or any(type(q)!=int or q<=0 or q>=1<<23 or q.bit_count()!=4 or not q&3 for q in support)):
                raise ValueError("invalid row-completion support")
            masks_target={sum(1<<v for v in q) for q in target}
            pairs=sorted(pair_index,key=pair_index.get)
            clauses.append(exact_pairing(support,masks_target,pairs,names))
        elif line.startswith("mixed_joint_cut "):
            from mixed_joint import emit as joint_cut
            clauses.append(joint_cut(json.loads(line.split(" ",1)[1]),rows,rho,names,pair_index,zeros))
        elif line.startswith("mixed_slices "):
            from mixed_slice import emit as mixed_cut
            if mode!="mixed":
                raise ValueError("unexpected mixed slice")
            for r,ds in json.loads(line.split(" ",1)[1]):
                clauses.append(mixed_cut(r,ds,rows[r],rho,names,pair_index,zeros))
        elif line.startswith("isotropic directions "):
            directions=list(map(int,line.split()[2:]))
        elif line.startswith("extension "):
            extension=json.loads(line.split(" ",1)[1])
        elif line.startswith("image_rank "):
            serialized=line.split()[-1]
            if serialized=="pass":
                if directions or extension:
                    raise ValueError("unexpected probe on image pass")
                continue
            supports=[list(map(int,s.split(","))) for s in serialized.split(";")]
            if directions is not None:
                if mode not in ("isotropic","contracted") or len(directions)!=3 or any(
                        v<=0 or v>=1<<23 or v&3 for v in directions):
                    raise ValueError("invalid probe directions")
                f=triple(exterior(*directions[:2]),directions[2])
                if len(supports)!=1 or f!=set(supports[0]) or not any(len(f&t)%2 for t in rows):
                    raise ValueError("probe does not match its target-visible support")
                if mode=="contracted":
                    clauses.append(contracted_cut(directions,f,rows,names,pair_index,zeros))
                else:
                    clauses.append(emit_triple(directions,active,pair_index,zeros))
                directions=None
            elif extension is not None:
                s,r,h,rank=extension
                if (mode!="extension" or sorted(set(s))!=s or not set(s)<=set(range(2,23))
                    or r not in (0,1)):
                    raise ValueError("invalid extension record")
                edges=[(1<<u)|(1<<v) for u,v in combinations(s,2)]
                if any(x<=0 or x>=1<<len(edges) for x in h):
                    raise ValueError("invalid restricted quadratic")
                forms=[{e for j,e in enumerate(edges) if x>>j&1} for x in h]
                result=certificate(s,forms,rows[r])
                if result is None or result[1]!=rank:
                    raise ValueError("extension injectivity not reproduced")
                clauses.append(extension_cut(s,result[0],active,pair_index,zeros))
                extension=None
            else:
                clauses.extend(emit(supports,target,pair_index,names))
    if directions or extension:
        raise ValueError("incomplete probe record")
    return clauses,masks
