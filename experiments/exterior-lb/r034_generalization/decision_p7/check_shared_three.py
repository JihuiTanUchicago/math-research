"""Direct expansion of orbit sums, and full Gaussian check of the edge reduction."""
from itertools import combinations
from pathlib import Path
import json
from random import Random
from zipfile import ZipFile
from compare_check import pairs
from decide import code_target
from mixed_joint import slots,partners
from shared_edge_audit import rejected,targets
from shared_orbit import supports


def masks():
    result = []
    for cert in supports(3,code_target(7,3)):
        groups = {}
        for k in cert:
            row,q = slots[k]
            for v in range(2,23):
                if q>>v&1:
                    e = q^(1<<v)
                    groups[e] = groups.get(e,0) ^ (1<<pairs.index((row,v)))
        result.append(tuple(groups.values()))
    return result


def hits(model,rho,tests):
    words = [int(model[i][s],16) for i,s in partners(rho)]
    # Each group is one coefficient of an independent pure edge in a partner.
    allowed = {g:all((g&w).bit_count()%2==0 for w in words) for g in {g for t in tests for g in t}}
    return sum(all(allowed[g] for g in t) for t in tests)


def full(model,rho,u,v,target):
    words = [int(model[i][s],16) for i,s in partners(rho)]
    mat = {}
    for r in range(2):
        for w in range(21):
            if w in (u,v):
                continue
            q = tuple(sorted((2+u,2+v,2+w)))
            rhs = int((r,*q) in target)
            coeff = 0
            for i,word in enumerate(words):
                for j,k in enumerate(q):
                    if word>>pairs.index((r,k))&1:
                        rem = q[:j]+q[j+1:]
                        coeff ^= 1<<(253*i+pairs.index(rem))
            while coeff:
                k = coeff.bit_length()
                if k not in mat:
                    mat[k] = coeff,rhs
                    break
                other,val = mat[k]
                coeff ^= other
                rhs ^= val
            else:
                if rhs:
                    return False
    return True


if __name__=='__main__':
    tests = masks()
    root = Path('staged47063107401')
    source = json.loads(Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0])
    print('source orbit hits',hits(source,10,tests))
    # Precompute the distinct parity masks once for archive evaluation.
    groups = sorted({g for t in tests for g in t})
    incidence = {g:sum(1<<j for j,t in enumerate(tests) if g in t) for g in groups}
    total = covered = 0
    for item in json.loads((root/'manifest.json').read_text()):
        with ZipFile(root/f"{item['index']}.zip") as z:
            rho=json.loads(z.read('job.json'))['leaf']['rho']
            for raw in z.read('models.jsonl').splitlines():
                model=json.loads(raw)
                words=[int(model[i][s],16) for i,s in partners(rho)]
                remaining=(1<<len(tests))-1
                for g in groups:
                    if remaining & incidence[g] and any((w&g).bit_count()%2 for w in words):
                        remaining &= ~incidence[g]
                    if not remaining:
                        break
                total+=1
                covered+=bool(remaining)
    print('orbit archive',total,'rejected',covered)
    target = code_target(7,3)
    rng = Random(713)
    n = bad = 0
    for (u,v),rhs in targets(3).items():
        for density in (0,1,3,8):
            model=source if density==0 else [[hex(sum(1<<j for j in range(43) if rng.randrange(10)<density)) for s in range(2)] for i in range(7)]
            fast = rejected(model,10,{(u,v):rhs}) is None
            assert full(model,10,u,v,target)==fast
            n+=1
            bad+=not fast
    print('edge systems versus full elimination',n,'inconsistent',bad)
