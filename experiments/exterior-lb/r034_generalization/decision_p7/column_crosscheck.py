"""Check selected column words by original shared-quadratic elimination."""
import ast
from pathlib import Path
from random import Random
from check_coordinate_cover import input_forms
from column_extension import assign, enumerate_columns
from projected_cubic import obstruction
from projected_repairs import reference

rng = Random(3407)
checked = [0, 0]
for line in Path('column-first-check.log').read_text().splitlines():
    label, rest = line.split(' restored ')
    sites = ast.literal_eval(label)
    vertex = int(rest.split()[0])
    words = enumerate_columns(input_forms(), sorted(set(range(9,23))-set(sites)), vertex)
    assert len(words) == int(rest.split()[-1])
    sample = rng.sample(words, min(len(words), 2)) + rng.sample(range(1<<20), 4)
    good = set(words)
    deleted = sum(1<<v for v in sites if v != vertex)
    targets = reference()[1]
    for word in sample:
        assigned = assign(input_forms(), vertex, word)
        forms = [tuple(sum(1<<v for v in row) for row in pair) for pair in assigned]
        ok = obstruction(forms, targets, deleted) is None
        assert ok == (word in good)
        checked[ok] += 1
print('original cubic elimination agrees: infeasible', checked[0], 'feasible', checked[1])
