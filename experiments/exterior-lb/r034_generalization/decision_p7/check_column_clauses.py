"""Evaluate the emitted clauses on the translated reference and local perturbations."""
import json
import re
from itertools import combinations
from pathlib import Path
from column_repair_cut import assertions, EMPTY
from compare_check import pairs, target
from mixed_joint import partners

index = {pair: i for i, pair in enumerate(pairs)}
names = {s: [[f'{s}{i}_{k}' for k in range(len(pairs))] for i in range(7)] for s in 'ab'}
clauses = assertions(3, 10, names, index)
raw = json.loads(Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0])
assert len(clauses) == 49
for shift in range(7):
    def move(v):
        if v < 2: return v
        g, b = divmod(v-2, 7)
        return 2 + 7*g + (b + (3 if g == 2 else 1)*shift) % 7
    target3 = target(3)
    moved = {sum(1 << move(v) for v in range(23) if mask >> v & 1) for mask in target3}
    assert moved == target3
    for j,(sites,_) in enumerate(EMPTY):
        details = re.findall(r'\(not ([ab]\d+_\d+)\)|([ab]\d+_\d+)',clauses[7*shift+j])
        failed = {neg or pos: bool(neg) for neg,pos in details}
        expected = {}
        for i,side in partners(10):
            for r in (0,1):
                for v in set(range(2,23))-set(sites):
                    key = names['ab'[side]][i][index[r,move(v)]]
                    expected[key] = bool(int(raw[i][side],16) >> index[r,v] & 1)
        assert failed == expected and len(details) == len(expected) == 360
assert not assertions(2,10,names,index) and not assertions(3,14,names,index)
print('49 clauses checked literally, 360 signed literals each; seven target translations verified')
