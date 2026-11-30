"""Verify the shear family and run the unrestricted two-row Boolean model."""
import ctypes as C
from ctypes.util import find_library
from itertools import combinations, product
from time import monotonic


def wedge(a, b):
    out = set()
    for i, j in product(a, b):
        if not i & j:
            out.symmetric_difference_update({i | j})
    return out


def check_shears(p, twisted):
    x = 1
    blocks = [tuple(1 << (1 + 3 * i + j) for j in range(3)) for i in range(p)]
    target = {x | u | v | w for u, v, w in blocks}
    u, v, w = blocks[0]
    off_block = [a for block in blocks[1:] for a in block]
    local = [( {x | a}, {b | c}) for a, b, c in blocks[1:]]
    a, b = ({u | v, x | v}, u | w) if twisted else ({x | u}, v | w)
    annihilator = v if twisted else u
    count = violations = 0
    for bits in product((0, 1), repeat=len(off_block)):
        correction = {annihilator | z for bit, z in zip(bits, off_block) if bit}
        factors = [(a, {b} ^ correction), *local]
        result = set()
        pure_span = {frozenset()}
        for left, right in factors:
            result ^= wedge(left, right)
            for factor in (left, right):
                pure = {m for m in factor if not m & x}
                pure_span |= {q ^ pure for q in pure_span}
        assert result == target
        assert len(pure_span) == 2 ** (p + twisted)
        assert (frozenset({b}) in pure_span) == (not correction)
        count += 1
        violations += bool(correction)
    print(f"p={p} rho={p + twisted}: {count} shears verified, {violations} nonlocal", flush=True)


def code_target(p, lam):
    return {
        (a, 2 + b, 2 + p + (a+b) % p, 2 + 2*p + (a+lam*b) % p)
        for a in range(2) for b in range(p)
    }


def run_solver(p, lam, timeout_ms):
    n = 2 + 3*p
    pairs = list(combinations(range(n), 2))
    pair_index = {pair: index for index, pair in enumerate(pairs)}
    target = code_target(p, lam)
    solver = C.CDLL(find_library("z3"))
    for name, args, result in [
        ("Z3_mk_config", [], C.c_void_p),
        ("Z3_mk_context", [C.c_void_p], C.c_void_p),
        ("Z3_del_config", [C.c_void_p], None),
        ("Z3_del_context", [C.c_void_p], None),
        ("Z3_eval_smtlib2_string", [C.c_void_p, C.c_char_p], C.c_char_p),
        ("Z3_get_full_version", [], C.c_char_p),
    ]:
        function = getattr(solver, name)
        function.argtypes = args
        function.restype = result
    print("Z3", solver.Z3_get_full_version().decode(), flush=True)
    config = solver.Z3_mk_config()
    context = solver.Z3_mk_context(config)
    solver.Z3_del_config(config)
    names = {s: [[f"{s}{i}_{j}" for j in range(len(pairs))]
                 for i in range(p)] for s in "ab"}
    lines = [f"(set-option :timeout {timeout_ms})"]
    lines += [f"(declare-const {v} Bool)" for table in names.values()
              for row in table for v in row]
    quads = list(combinations(range(n), 4))
    for quad in quads:
        j, k, l, m = quad
        partitions = [((j, k), (l, m)), ((j, l), (k, m)), ((j, m), (k, l))]
        terms = []
        for i in range(p):
            for left, right in partitions:
                s, t = pair_index[left], pair_index[right]
                a, b = names["a"][i], names["b"][i]
                terms.extend((f"(and {a[s]} {b[t]})", f"(and {a[t]} {b[s]})"))
        parity = "(xor " + " ".join(terms) + ")"
        lines.append(f"(assert {parity if quad in target else '(not ' + parity + ')'})")
    print(f"p={p} lambda={lam} n={n} products={p} booleans={2*p*len(pairs)} "
          f"equations={len(quads)} timeout_ms={timeout_ms}", flush=True)
    start = monotonic()
    try:
        scenario = "\n".join(lines + ["(check-sat)", "(get-info :reason-unknown)"])
        result = solver.Z3_eval_smtlib2_string(context, scenario.encode()).decode()
        print(result.strip(), flush=True)
        print(f"elapsed_seconds={monotonic() - start:.2f}", flush=True)
        if result.splitlines()[0] == "sat":
            import re
            all_names = [v for table in names.values() for row in table for v in row]
            model = solver.Z3_eval_smtlib2_string(
                context, ("(get-value (" + " ".join(all_names) + "))").encode()
            ).decode()
            values = dict(re.findall(r"\((\w+) (true|false)\)", model))
            assert set(values) == set(all_names)
            factors = [
                [{(1 << j) | (1 << k) for name, (j, k) in zip(names[s][i], pairs)
                  if values[name] == "true"} for s in "ab"]
                for i in range(p)
            ]
            observed = set()
            for a, b in factors:
                observed ^= wedge(a, b)
            assert observed == {sum(1 << i for i in quad) for quad in target}
            print("Verified SAT witness:", [(sorted(a), sorted(b)) for a, b in factors])
    finally:
        solver.Z3_del_context(context)


if __name__ == "__main__":
    for p in (3, 5):
        for twisted in (False, True):
            check_shears(p, twisted)
    run_solver(7, 3, 60000)
