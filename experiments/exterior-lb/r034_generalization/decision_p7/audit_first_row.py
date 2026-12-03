"""Independently test the first cubic on the full archived trajectory via binary kernels."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json
from compare_check import pairs
from mixed_joint import partners

def first_failure(words):
    basis={}
    for x in words:
        while x:
            b=x&-x
            if b not in basis:
                basis[b]=x
                break
            x^=basis[b]
    dual=[]
    for i in range(21):
        v=1<<i
        if v in basis: continue
        for b,row in sorted(basis.items(),reverse=True):
            if (row&v).bit_count()%2: v|=b
        assert all((w&v).bit_count()%2==0 for w in words)
        dual.append(v)
    for i,j,k in combinations(range(len(dual)),3):
        a,b,c=dual[i],dual[j],dual[k]
        value=0
        for n in range(7):
            y,z,w=n,7+n,14+(3*n)%7
            for p,q,r in ((y,z,w),(y,w,z),(z,y,w),(z,w,y),(w,y,z),(w,z,y)):
                value^=(a>>p)&(b>>q)&(c>>r)&1
        if value: return True
    return False

if __name__=="__main__":
    base=Path("staged47063107401")
    indices=[pairs.index((0,i)) for i in range(2,23)]
    counts=Counter()
    for art in json.loads((base/"manifest.json").read_text()):
        with ZipFile(base/f"{art['index']}.zip") as z:
            rho=json.loads(z.read("job.json"))["leaf"]["rho"]
            for raw in z.read("models.jsonl").splitlines():
                factors=json.loads(raw)
                words=[]
                for i,m in partners(rho):
                    w=int(factors[i][m],16)
                    words.append(sum(((w>>j)&1)<<k for k,j in enumerate(indices)))
                counts[first_failure(words)]+=1
    print("first-row completion inconsistent",counts[True],"consistent",counts[False])
