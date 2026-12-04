"""Enumerate every mixed-column repair on the archived three-coordinate support."""
import json
from pathlib import Path
from column_extension import assign, enumerate_columns
from check_coordinate_cover import input_forms, solve_projection
from decide import code_target

def main():
    forms = input_forms()
    assert all(s.isdisjoint(range(2, 9)) for pair in forms for s in pair)
    kept = sorted(set(range(9, 23)) - {15, 18, 19})
    target = code_target(7, 3)
    first = enumerate_columns(forms, kept, 15)
    print('first-column survivors', len(first), 'of', 1 << 20, flush=True)
    total_pairs = 0
    for index, word in enumerate(first, 1):
        one = assign(forms, 15, word)
        second = enumerate_columns(one, sorted(kept + [15]), 18)
        print('first', word, 'second survivors', len(second), flush=True)
        total_pairs += len(second)
        for middle in second:
            two = assign(one, 18, middle)
            third = enumerate_columns(two, sorted(kept + [15, 18]), 19)
            print('pair', word, middle, 'third survivors', len(third), flush=True)
            if third:
                all_cols = assign(two, 19, third[0])
                pure = solve_projection(all_cols, target, (), return_pure=True)
                Path('column-cubic-witness.json').write_text(json.dumps({
                    'forms': [[sorted(v) for v in pair] for pair in all_cols],
                    'pure': [sorted(v) for v in pure]}) + '\n')
                print('full joint cubic verified', word, middle, third[0], flush=True)
                return
    print('completed', len(first), 'second scans and', total_pairs, 'third scans', flush=True)

if __name__ == '__main__':
    main()
