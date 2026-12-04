"""Block the certified mixed restrictions and their cyclic translates."""
from check_coordinate_cover import input_forms
from mixed_joint import partners

# Each pair (triple, restored coordinate) has zero admissible columns in
# column-first-check.log. The other two coordinates may vary arbitrarily.
EMPTY = [
    ((15,17,19),19), ((15,18,19),19), ((16,17,20),17),
    ((16,18,20),18), ((17,19,20),19), ((18,19,20),19),
    ((18,19,21),21),
]

def assertions(lam, rho, names, pair_index):
    if (lam, rho) != (3, 10):
        return []
    forms = input_forms()
    clauses = []
    for shift in range(7):
        for triple, _ in EMPTY:
            differences = []
            for v in range(2, 23):
                if v in triple:
                    continue
                group, b = divmod(v-2, 7)
                moved = 2 + 7*group + (b + (3 if group == 2 else 1)*shift) % 7
                for j, (factor, side) in enumerate(partners(10)):
                    for row in (0, 1):
                        var = names['ab'[side]][factor][pair_index[row,moved]]
                        differences.append(f'(not {var})' if v in forms[j][row] else var)
            clauses.append('(assert (or ' + ' '.join(differences) + '))')
    return clauses
