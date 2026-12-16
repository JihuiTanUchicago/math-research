#!/usr/bin/env python3
"""Audit pass 1 of proofs/BARRIER_ATLAS_CHATGPT.md (run 261). Standard library only.
T1: DNF compilation of Section 1 on random constant-depth circuits with AND, OR, NOT, MOD_m and
    arbitrary gates of fan-in w: equality on all inputs, depth <= 3 * depth, size <= S * (w + 2) * 2^w + n.
    Control: dropping one term of one DNF changes the function.
T2: the exponent bookkeeping: first n = 2^L from which n^a * (w+2) * 2^w <= 2^(L^K), w = ceil(L^c),
    and the two-stage bound used in the auditor's black-box derivation (evaluator applied to the compiled
    circuit of a language): log2 of the final size against L^(K*K+1).
"""
import random, itertools, math

def rand_circuit(n, depth, width, w, m, rng):
    # layers of gates; gate = (type, inputs, table); wires refer to (layer, index), layer 0 = inputs
    layers = [n]; gates = []
    for d in range(1, depth + 1):
        layer = []
        for _ in range(width):
            t = rng.choice(['AND', 'OR', 'NOT', 'MOD', 'LOC', 'LOC'])
            prev = [(l, i) for l in range(d) for i in range(layers[l])]
            if t == 'NOT': ins = [rng.choice(prev)]; tab = None
            elif t == 'LOC':
                ins = [rng.choice(prev) for _ in range(w)]; tab = [rng.randrange(2) for _ in range(1 << w)]
            else: ins = [rng.choice(prev) for _ in range(rng.randrange(1, 6))]; tab = None
            layer.append((t, ins, tab))
        gates.append(layer); layers.append(width)
    return gates

def ev(gates, x, m):
    val = [list(x)]
    for layer in gates:
        cur = []
        for t, ins, tab in layer:
            v = [val[l][i] for l, i in ins]
            if t == 'AND': cur.append(int(all(v)))
            elif t == 'OR': cur.append(int(any(v)))
            elif t == 'NOT': cur.append(1 - v[0])
            elif t == 'MOD': cur.append(int(sum(v) % m == 0))
            else: cur.append(tab[sum(b << j for j, b in enumerate(v))])
        val.append(cur)
    return val[-1]

def compile_dnf(gates, n, drop=None):
    """flat gate list without LOC gates; returns (nodes, outputs, depthmap). node = (type, [ids])."""
    nodes = [('IN', [])] * n; dep = [0] * n; ident = {(0, i): i for i in range(n)}
    def add(t, ins):
        nodes.append((t, ins)); dep.append(1 + max([dep[i] for i in ins], default=0)); return len(nodes) - 1
    cnt = 0
    for d, layer in enumerate(gates, 1):
        for gi, (t, ins, tab) in enumerate(layer):
            src = [ident[u] for u in ins]
            if t != 'LOC': ident[(d, gi)] = add(t, src); continue
            neg = [add('NOT', [s]) for s in src]
            terms = []
            for a in range(len(tab)):
                if tab[a]:
                    cnt += 1
                    if drop is not None and cnt == drop: continue
                    terms.append(add('AND', [src[j] if (a >> j) & 1 else neg[j] for j in range(len(src))]))
            ident[(d, gi)] = add('OR', terms)          # empty OR = constant 0
    outs = [ident[(len(gates), i)] for i in range(len(gates[-1]))]
    return nodes, outs, dep, cnt

def ev_flat(nodes, outs, x, m):
    val = []
    for k, (t, ins) in enumerate(nodes):
        if t == 'IN': val.append(x[k]); continue
        v = [val[i] for i in ins]
        val.append({'AND': int(all(v)), 'OR': int(any(v)), 'NOT': 1 - v[0] if v else 0,
                    'MOD': int(sum(v) % m == 0)}[t])
    return [val[o] for o in outs]

def t1():
    rng = random.Random(261); cases = 0; ctrl = 0; ctrl_tot = 0
    for trial in range(300):
        n = rng.randrange(3, 8); depth = rng.randrange(1, 4); width = rng.randrange(1, 5)
        w = rng.randrange(1, 5); m = rng.choice([2, 3, 6])
        g = rand_circuit(n, depth, width, w, m, rng); S = depth * width
        nodes, outs, dep, cnt = compile_dnf(g, n)
        assert max(dep) <= 3 * depth, (max(dep), depth)
        assert len(nodes) - n <= S * (w + 2) * 2 ** w
        xs = list(itertools.product([0, 1], repeat=n))
        assert all(ev(g, x, m) == ev_flat(nodes, outs, x, m) for x in xs); cases += 1
        # control: the full vector of LOC gate values must change on some input when a term is dropped;
        # compare all layer values through a circuit whose outputs are all gates of the last layer
        if cnt:
            nodes2, outs2, _, _ = compile_dnf(g, n, drop=rng.randrange(1, cnt + 1)); ctrl_tot += 1
            if any(ev(g, x, m) != ev_flat(nodes2, outs2, x, m) for x in xs): ctrl += 1
    print("T1 compilation: %d random circuits equal on all inputs, depth <= 3d, size bound holds;" % cases)
    print("   control (one DNF term dropped): output changed in %d of %d circuits" % (ctrl, ctrl_tot))

def t2():
    print("T2 exponents: first L = log2 n from which a*L + log2(w+2) + w <= L^K, w = ceil(L^c)")
    for a, c, K in [(1, 0.5, 1.5), (3, 1, 1.5), (3, 2, 2.5), (10, 2, 2.1), (5, 3, 3.5), (50, 3, 3.01)]:
        L = 2; last_bad = None
        for L in range(2, 200000):
            w = math.ceil(L ** c)
            if a * L + math.log2(w + 2) + w > L ** K: last_bad = L
            if last_bad is not None and L > 4 * last_bad + 1000: break
            if last_bad is None and L > 3000: break
        print("   a=%g c=%g K=%g: holds for all L > %s (checked to %d)" % (a, c, K, last_bad, L))
    print("T2b two-stage bound: language circuit of size s = 2^(L^K), evaluator input N <= s*(2*L^K+3) bits,")
    print("   evaluator size 2^((log2 N)^K) <= 2^(L^(K*K+1)) ?")
    for K in [1.5, 2, 3, 4]:
        bad = [L for L in range(2, 5000) if (L ** K + math.log2(2 * L ** K + 3)) ** K > L ** (K * K + 1)]
        print("   K=%g: fails only for L in %s" % (K, bad[:6] if bad else "no L >= 2"))

t1(); t2()
