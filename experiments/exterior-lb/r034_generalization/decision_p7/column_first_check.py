"""Test one necessary projection for each archived feasible deletion triple."""
import ast
from pathlib import Path
from column_extension import enumerate_columns
from check_coordinate_cover import input_forms

forms = input_forms()
for line in Path('projected-cubic.log').read_text().splitlines():
    if not line.endswith('consistent'):
        continue
    positions = ast.literal_eval(line.split(' projected')[0])
    kept = sorted(set(range(9, 23)) - set(positions))
    for vertex in reversed(positions):
        words = enumerate_columns(forms, kept, vertex)
        print(positions, 'restored', vertex, 'tested', 1 << 20,
              'feasible', len(words), flush=True)
        if not words:
            break
