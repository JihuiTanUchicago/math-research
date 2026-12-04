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


def code_target(p, lam):
    return {
        (a, 2 + b, 2 + p + (a+b) % p, 2 + 2*p + (a+lam*b) % p)
        for a in range(2) for b in range(p)
    }


def run_solver(p, lam, rho, local, timeout_ms, template=False, orbit=False, centers=False, gauge=False, matching=None, cube=(), cyclic=False, first=False, full_word=False, short_probes=False, owners=(), dual_probes=False, refinement_batch=0, refinement_seed=(), packed=False, packed_order="greedy", projected_cuts=0, dual_seed=(), exact_duals=False, factor_shear=False, sample_file=None, cubic_seed=(), coupled_seed=(), learn_image=False, replay_runs=(), two_seed=None, checkpoint_models=0, tripartite=False, first_cubic=False, quotient_row=(), block_lines=False, block_planes=False, mixed_orbit=False, shared_orbit=False, adaptive_edge=False, coordinate_cover=False, column_repair=False):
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
    if block_lines or block_planes:
        from block_line import emit
        lines.extend(emit(lam,rho,names,pair_index,planes=block_planes))
        print("mixed block-plane constraints" if block_planes else "mixed block-line constraints",2*p,flush=True)
    if quotient_row:
        from quotient_row import emit as emit_quotient
        lines.extend(emit_quotient(quotient_row,lam,rho,names,pair_index))
        print("first-row quotient tests",len(quotient_row),flush=True)
    if orbit:
        # Translation by i fixes row symbols and acts on (y,z,w) with
        # increments (i,i,lam*i). Unrestricted seeds, restricted orbit.
        def shift(v, i):
            if v < 2:
                return v
            group, position = divmod(v-2,p)
            step = lam if group == 2 else 1
            return 2 + group*p + (position+step*i)%p
        for i in range(1,p):
            for j,(v,t) in enumerate(pairs):
                index = pair_index[tuple(sorted((shift(v,i),shift(t,i))))]
                for side in "ab":
                    lines.append(f"(assert (= {names[side][i][index]} {names[side][0][j]}))")
    if matching is not None:
        assert sorted(matching) == list(range(p)) and len(matching)==p
    if centers or matching is not None:
        # Any one of three intersecting second triples per first triple.
        # All coefficients and all center choices remain free.
        for i in range(p):
            first = {2+i,2+p+i,2+2*p+(lam*i)%p}
            choices = []
            for offset in (0,1,pow(lam,-1,p)):
                b = (i-offset)%p
                if matching is not None and matching[i] != b:
                    continue
                vertices = first | {0,1,2+b,2+p+(1+b)%p,2+2*p+(1+lam*b)%p}
                outside = [f"(not {names[side][i][j]})" for side in "ab"
                           for j,(v,t) in enumerate(pairs) if v not in vertices or t not in vertices]
                choices.append("(and " + " ".join(outside) + ")")
            assert choices
            lines.append("(assert (or " + " ".join(choices) + "))")
    # The same sparse search order is used for both target parameters.
    # Mixed coefficients on either row variable can use any local endpoint.
    h = pow(lam, -1, p)
    pure_indices = [j for j, pair in enumerate(pairs) if pair[0] >= 2]
    active = []
    forced_zero = set()
    if first and template:
        from first_digit import canonical_support
        products = []
        for i in range(p):
            y,w,z=2+i,16+(lam*i)%7,9+(i+1-h)%7
            products.append([[(y,w),(0,z),(1,2+(i-h)%7)],[(w,z),(0,9+i),(1,y)]])
        fitted = canonical_support(lam,products)
    for i in range(p):
        y = 2+i
        w = 2+2*p+(lam*i)%p
        z = 2+p+(i+1-h)%p
        endpoints = {y,w,z,2+(i-h)%p,2+p+i}
        for side in "ab":
            row = names[side][i]
            killed = side == "a" and i < 2*p-rho
            for j,(v,t) in enumerate(pairs):
                allowed = not local or (v in endpoints | {0,1} and t in endpoints | {0,1})
                if template:
                    slots = [(y,w),(0,z),(1,2+(i-h)%p)] if side=="a" else [(w,z),(0,2+p+i),(1,y)]
                    allowed = (v,t) in (fitted[i][int(side=="b")] if first else {tuple(sorted(slot)) for slot in slots})
                redundant_scalar = side == "b" and i < 2*p-rho and (v,t) == (0,1)
                if not allowed or (killed and v>=2) or redundant_scalar:
                    forced_zero.add(row[j])
                    lines.append(f"(assert (not {row[j]}))")
            if not killed:
                active.append(row)
    if column_repair:
        from column_repair_cut import assertions
        cuts = assertions(lam, rho, names, pair_index)
        lines.extend(cuts)
        print("column repair clauses", len(cuts), flush=True)
    if coordinate_cover:
        from coordinate_cover import assertions
        cuts=assertions(target,rho,names,pair_index,forced_zero)
        lines.extend(cuts)
        print("coordinate cover cuts",len(cuts),flush=True)
    if shared_orbit:
        from shared_orbit import assertions
        probes = assertions(lam,target,rho,names,pair_index,forced_zero)
        lines.extend(probes)
        print("shared three-slot orbit",len(probes),flush=True)
    if mixed_orbit:
        from mixed_orbit import assertions
        probes = assertions(lam,target,rho,names,pair_index,forced_zero)
        lines.extend(probes)
        print("mixed row orbit assertions",len(probes),flush=True)
    if owners:
        assert cube == (3,)*14 and len(owners)<=42 and all(0<=v<rho for v in owners)
        columns=sorted({pair for quad in target for pair in combinations(quad[1:],2)})
        for pair, owner in zip(columns,owners):
            idx=pair_index[pair]
            for row in active[:owner]:
                lines.append(f"(assert (not {row[idx]}))")
            lines.append(f"(assert {active[owner][idx]})")
        print("first nonzero indices",owners,flush=True)
    from pure_probes import add_constraints
    boxes, columns = add_constraints(lines,target,active,pair_index,forced_zero,full=not short_probes,cube=cube,dual=dual_probes)
    print(f"pure projection probes={boxes} column tests={columns}",flush=True)
    if p == 7 and lam == 3 and rho == 14 and 3 not in cube:
        # Each target needs one pure edge. The checked coordinate-span
        # certificate forces an extra column beyond these fourteen choices.
        def column(pair):
            j = pair_index[pair]
            return "(or " + " ".join(row[j] for row in active) + ")"
        target_edges = [list(combinations(q[1:],2)) for q in sorted(target)]
        used = {edge for triple in target_edges for edge in triple}
        extra = [column(pair) for pair in pairs if pair[0]>=2 and pair not in used]
        for triple in target_edges:
            for a,b in combinations(triple,2):
                extra.append(f"(and {column(a)} {column(b)})")
        lines.append("(assert (or " + " ".join(extra) + "))")
        print("coordinate-span certificate: at least 15 active pure columns",flush=True)
    if rho == p+1:
        # LB47: normalize the last projected pair using a symplectic
        # change of basis on that pair (GL(2,2)=Sp(2,2)).
        for v in range(2,n):
            for letter in "uvcd":
                lines.append(f"(declare-const {letter}_{v} Bool)")
        for j in pure_indices:
            v,t = pairs[j]
            def minor(a,b):
                return f"(xor (and {a}_{v} {b}_{t}) (and {a}_{t} {b}_{v}))"
            lines.append(f"(assert (= {names['a'][-1][j]} {minor('u','v')}))")
            lines.append(f"(assert (= {names['b'][-1][j]} (xor {minor('u','c')} {minor('v','d')})))")
    # Independent remaining rows enforce exact pure rank.
    width = len(pure_indices)
    sort = f"(_ BitVec {width})"
    zero = f"(_ bv0 {width})"
    def bitrow(label, row):
        bits = " ".join(f"(ite {row[j]} #b1 #b0)" for j in pure_indices)
        lines.extend([f"(declare-const {label} {sort})", f"(assert (= {label} (concat {bits})))"])
    if gauge:
        k = 2*p-rho
        # Put the radical partners in reduced echelon form by GL(k).
        for i in range(k):
            bitrow(f"rad{i}", names["b"][i])
            lines.append(f"(define-fun rp{i} () {sort} (bvand rad{i} (bvneg rad{i})))")
            if i:
                lines.append(f"(assert (bvult rp{i-1} rp{i}))")
        for i in range(k):
            for j in range(k):
                if j != i:
                    lines.append(f"(assert (= (bvand rad{i} rp{j}) {zero}))")
        # On the independent symplectic remainder choose the first nonzero
        # column, then the first column pairing to one with it. Both become
        # unit vectors. Repeat on their symplectic complement.
        if rho > p+1:
            for i in range(k,p):
                for side in "ab":
                    label = f"g{side}{i}"
                    bitrow(label, names[side][i])
                    lines.append(f"(define-fun low{label} () {sort} (bvand {label} (bvneg {label})))")
                    lines.append(f"(assert (distinct {label} {zero}))")
                lines += [f"(assert (bvult lowga{i} lowgb{i}))",
                          f"(assert (= (bvand ga{i} lowgb{i}) {zero}))"]
            for i in range(k,p):
                for j in range(i+1,p):
                    for side in "ab":
                        lines += [f"(assert (bvult lowga{i} lowg{side}{j}))",
                                  f"(assert (= (bvand g{side}{j} lowgb{i}) {zero}))"]
    # Owner cubes were partitioned before this normalization. Their row
    # indices can change under the shear, so retain the old encoding there.
    quotient_gauge = gauge and p + 1 < rho < 2*p and not owners
    if quotient_gauge:
        k = 2*p - rho
        for i in range(k):
            for j in range(k,p):
                for side in "ab":
                    lines.append(f"(assert (= (bvand rad{i} lowg{side}{j}) {zero}))")
        print(f"quotient gauge: {2*k*(p-k)} radical pivot zeros", flush=True)
    rank_implied = gauge and (rho == 2*p or quotient_gauge)
    for i,row in enumerate([] if rank_implied else active):
        bits = " ".join(f"(ite {row[j]} #b1 #b0)" for j in pure_indices)
        expr = f"(concat {bits})"
        for k in range(i+1):
            name = f"r{i}_{k}"
            lines += [f"(declare-const {name} {sort})",f"(assert (= {name} {expr}))"]
            if k<i:
                expr = f"(ite (= (bvand {name} pivot{k}) {zero}) {name} (bvxor {name} r{k}_{k}))"
        lines += [f"(assert (distinct {name} {zero}))", f"(declare-const pivot{i} {sort})",
                  f"(assert (= pivot{i} (bvand {name} (bvneg {name}))))"]
    print(f"rho={rho} local={local} template={template} orbit={orbit} centers={centers} gauge={gauge} matching={matching} cube={cube}", flush=True)
    quads = list(combinations(range(n), 4))
    target_order = {q:i for i,q in enumerate(sorted(target))}
    def xor_terms(terms):
        if not terms:
            return "false"
        if len(terms) == 1:
            return terms[0]
        return "(xor " + " ".join(terms) + ")"

    deferred = {}
    emitted = 0
    surviving_terms = 0
    for quad in quads:
        j, k, l, m = quad
        # In the LB47 parametrization the only surviving pure pair multiplies to zero.
        if rho == p+1 and j >= 2:
            assert quad not in target
            continue
        groups = [[], [], []]
        partitions = [((j, k), (l, m)), ((j, l), (k, m)), ((j, m), (k, l))]
        for i in range(p):
            for group, (left, right) in zip(groups, partitions):
                s, t = pair_index[left], pair_index[right]
                a, b = names["a"][i], names["b"][i]
                for v, w in ((a[s], b[t]), (a[t], b[s])):
                    if v not in forced_zero and w not in forced_zero:
                        group.append(f"(and {v} {w})")
        pos = target_order.get(quad)
        if pos is not None and (cyclic or pos < len(cube)):
            for pairing in range(2):
                group = xor_terms(groups[pairing])
                if cyclic:
                    lines.append(f"(define-fun digit{pos}_{pairing} () (_ BitVec 1) (ite {group} #b1 #b0))")
                if pos < len(cube):
                    lines.append(f"(assert {group if cube[pos] & (1<<pairing) else '(not ' + group + ')'})")
        terms = [term for group in groups for term in group]
        if terms or quad in target:
            parity = xor_terms(terms)
            assertion = f"(assert {parity if quad in target else '(not ' + parity + ')'})"
            if refinement_batch and quad not in target:
                deferred[sum(1 << v for v in quad)] = assertion
            else:
                lines.append(assertion)
            emitted += 1
            surviving_terms += len(terms)
    print(f"coefficient equations emitted={emitted} AND occurrences={surviving_terms}", flush=True)
    if cyclic:
        def word(shift):
            order = [r*p+(i+shift)%p for r in range(2) for i in range(p)]
            bits = [f"digit{j}_{k}" for j in order for k in (1,0)]
            return "(concat " + " ".join(bits) + ")"
        for shift in range(1,p):
            lines.append(f"(assert (bvule {word(0)} {word(shift)}))")
        print("cyclic canonical parity word", flush=True)
    if first:
        from first_digit import actions, relabel_digit
        perms={perm for perm,_ in actions(lam)}
        minima=[min(relabel_digit(d,perm) for perm in perms) for d in range(4)]
        for j in range(2*p):
            digit=f"(concat digit{j}_1 digit{j}_0)"
            for d,minimum in enumerate(minima):
                lines.append(f"(assert (=> (= {digit} #b{d:02b}) (bvule (concat digit0_1 digit0_0) #b{minimum:02b})))")
        print("affine group minimum first digit",minima,flush=True)
    if full_word and cube != (3,)*14:
        from incidence import transforms
        digits=[f"(concat digit{j}_1 digit{j}_0)" for j in range(14)]
        base="(concat "+" ".join(digits)+")"
        for action in transforms(lam):
            image=[]
            for j,rename in action:
                if rename==(0,1,2,3):
                    image.append(digits[j])
                else:
                    expr=f"#b{rename[3]:02b}"
                    for d in (2,1,0):
                        expr=f"(ite (= {digits[j]} #b{d:02b}) #b{rename[d]:02b} {expr})"
                    image.append(expr)
            lines.append(f"(assert (bvule {base} (concat {' '.join(image)})))")
        print("full incidence parity-word normalization",flush=True)
    print(f"p={p} lambda={lam} n={n} products={p} booleans={2*p*len(pairs)} "
          f"equations={len(quads)} timeout_ms={timeout_ms}", flush=True)
    if two_seed:
        from extension_two import restore_two
        rows=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in (0,1)]
        lines.append(restore_two(two_seed,rows,active,pair_index,forced_zero))
    if cubic_seed:
        from shared_cubic import emit
        lines.extend(emit(cubic_seed,target,pair_index,names))
        print(f"shared cubic functionals={len(cubic_seed)}",flush=True)
    if coupled_seed:
        from joint_image import coupled
        lines.extend(coupled(coupled_seed,target,pair_index,names))
        print(f"coupled projected row equations={2*len(coupled_seed)}",flush=True)
    start = monotonic()
    try:
        import os
        if os.environ.get("R034_ENGINE") == "cms":
            if refinement_batch:
                raise ValueError("coefficient refinement requires Z3")
            from xor_engine import solve
            solve(lines, timeout_ms/1000)
            return
        def evaluate(script):
            return solver.Z3_eval_smtlib2_string(context, script.encode()).decode().strip()

        def read_candidate():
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
            return factors, observed

        target_masks = {sum(1 << i for i in quad) for quad in target}
        if not refinement_batch:
            result = evaluate("\n".join(lines + ["(check-sat)", "(get-info :reason-unknown)"]))
            print(result, flush=True)
            print(f"elapsed_seconds={monotonic() - start:.2f}", flush=True)
            if result.splitlines()[0] != "sat":
                return
            factors, observed = read_candidate()
            assert observed == target_masks
        else:
            packer = None
            if packed:
                from packed_quartets import PackedQuartets
                packer = PackedQuartets(n,names,pair_index,forced_zero,packed_order)
                lines.extend(packer.definitions())
            def activate(masks):
                if any(mask not in deferred for mask in masks):
                    raise ValueError("mask outside deferred equations")
                scalar = [deferred.pop(mask) for mask in masks]
                if packer is None:
                    return scalar
                assertions = packer.assertions(masks)
                print(f"packed coordinates={len(masks)} vector equalities={len(assertions)}",flush=True)
                return assertions
            if dual_seed:
                from projected_dual import cut, exact_pairing
                for support in dual_seed:
                    if (len(set(support)) != len(support) or
                        any(m <= 0 or m >= 1 << n or m.bit_count() != 4 for m in support)):
                        raise ValueError("invalid quartet functional")
                    if exact_duals:
                        lines.append(exact_pairing(support,target_masks,pairs,names,shear=factor_shear))
                        continue
                    for name in "ab":
                        lines.append(cut(support,[None]*p,target_masks,pairs,names[name]))
                print(f"replayed duals={len(dual_seed)} mode={'exact' if exact_duals else 'two-sided'}",flush=True)
            if replay_runs:
                from probe_replay import restore
                masks=set(refinement_seed)
                for mode,path in replay_runs:
                    clauses,extra=restore(mode,path,target,active,names,pair_index,forced_zero,rho)
                    lines.extend(clauses)
                    masks.update(extra)
                    print(f"restored {path}: {len(clauses)} cuts, {len(extra)} coefficient masks",flush=True)
                refinement_seed=sorted(masks)
            if first_cubic:
                chosen={q for q in deferred if q&3==1}
                refinement_seed=sorted(set(refinement_seed)|chosen)
                print("first cubic off-target coordinates",len(chosen),flush=True)
            if tripartite:
                from tripartite_seed import seed
                chosen=seed(lam).intersection(deferred)
                refinement_seed=sorted(set(refinement_seed)|chosen)
                print("tripartite off-target coordinates",len(chosen),flush=True)
            lines.extend(activate(refinement_seed))
            if refinement_seed:
                print(f"replayed coefficient assertions={len(refinement_seed)}",flush=True)
            print(f"initial coefficient assertions={emitted-len(deferred)} deferred={len(deferred)}",flush=True)
            reply = evaluate("\n".join(lines))
            if reply:
                raise RuntimeError(reply)
            result = "unknown"
            def add_violations(errors, preferred=()):
                if not errors or not errors <= deferred.keys():
                    raise RuntimeError("candidate violates an active or absent coefficient")
                preferred = set(preferred)
                batch = sorted(errors, key=lambda m: (m not in preferred, m))[:refinement_batch]
                print(f"violated={len(errors)} add_masks=" + ",".join(map(str,batch)),flush=True)
                reply = evaluate("\n".join(activate(batch)))
                if reply:
                    raise RuntimeError(reply)

            processed=0
            while True:
                if checkpoint_models and processed>=checkpoint_models:
                    result="unknown"
                    print('unknown\n(:reason-unknown "model checkpoint")',flush=True)
                    break
                remaining = int(timeout_ms - 1000*(monotonic()-start))
                if remaining <= 0:
                    result = "unknown"
                    print('unknown\n(:reason-unknown "overall budget exhausted")')
                    break
                result = evaluate(f"(set-option :timeout {remaining})\n(check-sat)")
                if result in ("unknown","unsat"):
                    print(result,flush=True)
                    if result=="unknown":
                        print(evaluate("(get-info :reason-unknown)"),flush=True)
                    break
                if result!="sat":
                    raise RuntimeError(result)
                factors, observed = read_candidate()
                processed+=1
                errors = observed ^ target_masks
                if sample_file is not None:
                    import json
                    encoded = [[format(sum(1 << pair_index[tuple(v for v in range(n) if m >> v & 1)]
                                           for m in factor), "x") for factor in pair] for pair in factors]
                    print(json.dumps(encoded),file=sample_file,flush=True)
                if learn_image:
                    from shared_cubic import certificates,emit,separating_plane
                    pure=[{m for m in f if not m&3} for pair in factors for f in pair]
                    tr=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in (0,1)]
                    if learn_image in ("joint-mixed","joint-staged","joint-color","joint-pencil"):
                        from mixed_joint import linear_parts, slots, solve as solve_joint, emit as joint_cut
                        ls=linear_parts(factors,rho)
                        cert=None
                        if adaptive_edge:
                            from adaptive_edge import certificate as edge_certificate
                            cert=edge_certificate(ls,tr)
                            print("adaptive edge",len(cert) if cert else "pass",flush=True)
                        if cert is None and learn_image=="joint-pencil":
                            from pencil_probe import probe
                            cert=probe(ls,tr)
                            print("F4 pencil", "obstruction" if cert else "pass",flush=True)
                        if cert is None:
                            cert,completion,nullity=solve_joint(ls,tr,color_first=learn_image in ("joint-color","joint-pencil"))
                        if cert is not None:
                            import json
                            print("mixed_joint_cut",json.dumps(cert),flush=True)
                            reply=evaluate(joint_cut(cert,tr,rho,names,pair_index,forced_zero))
                            if reply:
                                raise RuntimeError(reply)
                            support = {q | (1<<r) for r,q in (slots[k] for k in cert)}
                            if not (support & errors):
                                raise RuntimeError("joint separator misses the residual")
                            add_violations(errors,support)
                            continue
                        print("mixed_joint_pass nullity",nullity,flush=True)
                    if learn_image in ("joint-scalar","joint-staged","joint-color","joint-pencil"):
                        import json
                        from row_completion import obstruction
                        from projected_dual import exact_pairing
                        support,nullity=obstruction(factors,rho,target_masks)
                        if support:
                            if len(errors.intersection(support))%2!=1:
                                raise RuntimeError("invalid row-completion certificate")
                            print("row_completion_cut",json.dumps(support),flush=True)
                            reply=evaluate(exact_pairing(support,target_masks,pairs,names))
                            if reply:
                                raise RuntimeError(reply)
                            add_violations(errors,support)
                            continue
                        print("row_completion_pass nullity",nullity,flush=True)
                    if learn_image=="mixed":
                        from mixed_slice import separate, emit as mixed_cut
                        probes=separate(factors,tr,rho)
                        if probes:
                            import json
                            print("mixed_slices",json.dumps(probes),flush=True)
                            reply=evaluate("\n".join(mixed_cut(r,ds,tr[r],rho,names,pair_index,forced_zero) for r,ds in probes))
                            if reply:
                                raise RuntimeError(reply)
                            continue
                    if learn_image=="plane":
                        rank,supports=separating_plane(pure,tr)
                    else:
                        rank,support=certificates(pure,tr)
                        supports=[support] if support else []
                    cut_script=None
                    if supports and learn_image in ("isotropic","contracted"):
                        from compare_isotropic import find, emit_triple
                        answer=find(pure,tr)
                        if answer is not None:
                            directions,support=answer
                            supports=[support]
                            if learn_image=="contracted":
                                from contracted_probe import emit as contract_equation
                                cut_script=contract_equation(directions,support,tr,names,pair_index,forced_zero)
                            else:
                                cut_script=emit_triple(directions,active,pair_index,forced_zero)
                            print("isotropic directions",*directions,flush=True)
                    if supports and learn_image=="extension":
                        from extension_probe import choose, emit as extension_cut
                        cert=choose(pure,tr)
                        if cert is not None:
                            import json
                            indices,row,span,ideal_rank=cert
                            cut_script=extension_cut(indices,span,active,pair_index,forced_zero)
                            print("extension",json.dumps([indices,row,list(span.values()),ideal_rank]),flush=True)
                    print("image_rank",rank,"separator",";".join(",".join(map(str,f)) for f in supports) or "pass",flush=True)
                    if supports:
                        assert errors
                        reply=evaluate(cut_script or "\n".join(emit(supports,target,pair_index,names)))
                        if reply:
                            raise RuntimeError(reply)
                        if learn_image in ("joint-mixed","joint-scalar","joint-staged","joint-color","joint-pencil"):
                            add_violations(errors)
                        continue
                if not errors:
                    print("sat",flush=True)
                    break
                if projected_cuts:
                    from projected_dual import dual, cut
                    vertices = sorted({v for quad in sorted(target)[:3] for v in quad})
                    vertices += [v for v in range(n) if v not in vertices]
                    for side, name in enumerate("ab"):
                        left = [pair[side] for pair in factors]
                        support = dual(left,target_masks,vertices[:12])
                        if support:
                            clause = cut(support,left,target_masks,pairs,names[name])
                            reply = evaluate(clause)
                            if reply:
                                raise RuntimeError(reply)
                            print(f"dual side={name} support=" + ",".join(map(str,support)),flush=True)
                            projected_cuts -= 1
                            break
                add_violations(errors)
            print(f"elapsed_seconds={monotonic() - start:.2f}",flush=True)
            if result != "sat":
                return
        print("Verified SAT witness:", [(sorted(a), sorted(b)) for a, b in factors])
    finally:
        solver.Z3_del_context(context)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("lam", type=int, choices=[2,3])
    parser.add_argument("rho", type=int, choices=range(8,15))
    parser.add_argument("--local", action="store_true")
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--template", action="store_true")
    parser.add_argument("--orbit", action="store_true")
    parser.add_argument("--centers", action="store_true")
    parser.add_argument("--gauge", action="store_true")
    parser.add_argument("--matching", help="second triple indices in first-triple order")
    parser.add_argument("--cube", default="", help="base-four digits for first two pairing parities of sorted target quartets")
    parser.add_argument("--cyclic", action="store_true")
    parser.add_argument("--first",action="store_true")
    parser.add_argument("--full-word", action="store_true")
    parser.add_argument("--short-probes", action="store_true", help="use only singleton and two-coordinate probes")
    parser.add_argument("--dual-probes", action="store_true", help="encode full probe families by their dual row-span witnesses")
    parser.add_argument("--dual-seed")
    parser.add_argument("--learn-image",nargs="?",const="single",choices=["single","plane","isotropic","contracted","extension","mixed","joint-mixed","joint-scalar","joint-staged","joint-color","joint-pencil"])
    parser.add_argument("--two-seed",help="verified rank-three quotient-cut certificate log")
    parser.add_argument("--replay-run",nargs=2,action="append",default=[],metavar=("MODE","LOG"))
    parser.add_argument("--coupled-seed",help="cubic projections using the actual mixed coefficients")
    parser.add_argument("--cubic-seed",help="JSON list of pure cubic functionals")
    parser.add_argument("--quotient-row",help="JSON list of quotient-coordinate triples")
    parser.add_argument("--first-cubic",action="store_true",help="activate the entire x0 cubic row before search")
    parser.add_argument("--tripartite", action="store_true", help="activate all surviving XYZW coefficients before refinement")
    parser.add_argument("--checkpoint-models",type=int,default=0,help="checkpoint after this many fully processed relaxed models")
    parser.add_argument("--samples",help="new JSONL file for compact relaxation assignments")
    parser.add_argument("--factor-shear",action="store_true",help="shorten the XORs in each exact dual")
    parser.add_argument("--exact-duals",action="store_true")
    parser.add_argument("--projected-cuts",type=int,default=0)
    parser.add_argument("--packed-order",choices=("greedy","prefix"),default="greedy")
    parser.add_argument("--packed", action="store_true", help="pack activated off-target equations by coordinate triple")
    parser.add_argument("--refinement-seed", help="JSON array of distinct off-target quartet masks to assert initially")
    parser.add_argument("--refinement-batch",type=int,default=0,help="add up to this many violated off-target coefficients per Z3 check")
    parser.add_argument("--owners",type=int,nargs="+",default=[])
    parser.add_argument("--block-lines",action="store_true")
    parser.add_argument("--block-planes",action="store_true")
    parser.add_argument("--mixed-orbit",action="store_true")
    parser.add_argument("--shared-orbit",action="store_true")
    parser.add_argument("--adaptive-edge",action="store_true")
    parser.add_argument("--column-repair",action="store_true")
    parser.add_argument("--coordinate-cover",action="store_true")
    args = parser.parse_args()
    if args.adaptive_edge and args.learn_image not in ("joint-staged","joint-mixed","joint-color","joint-pencil"):
        parser.error("--adaptive-edge requires joint mixed completion")
    if args.first_cubic and not args.refinement_batch: parser.error("--first-cubic requires coefficient refinement")
    if args.checkpoint_models < 0 or (args.checkpoint_models and not args.refinement_batch):
        parser.error("model checkpoints require a positive refinement batch")
    quotient_row=[]
    if args.quotient_row:
        import json
        from pathlib import Path
        quotient_row=json.loads(Path(args.quotient_row).read_text())
    refinement_seed = []
    if args.refinement_seed:
        import json
        from pathlib import Path
        refinement_seed = json.loads(Path(args.refinement_seed).read_text())
        if not (args.refinement_batch and isinstance(refinement_seed,list)
                and all(type(mask) is int for mask in refinement_seed)
                and len(set(refinement_seed))==len(refinement_seed)):
            parser.error("a refinement seed requires a batch and distinct integer masks")
    if args.packed and not args.refinement_batch:
        parser.error("packed mode requires refinement")
    if args.refinement_batch < 0:
        parser.error("negative refinement batch")
    if args.dual_probes and args.short_probes:
        parser.error("dual probes encode the full family")
    if args.full_word:
        args.first=True
    if args.first:
        args.cyclic = True
        if args.orbit or args.centers or args.local or args.matching:
            parser.error("use first with unrestricted factors or the calibrated template")
    if args.cyclic and args.matching:
        parser.error("fixed matchings need not be translation stable")
    if len(args.cube)>14 or any(c not in '0123' for c in args.cube):
        parser.error("invalid parity prefix")
    matching = tuple(map(int,args.matching.split(","))) if args.matching else None
    if args.gauge and any((args.local,args.template,args.centers,args.orbit,matching)):
        parser.error("gauge requires unrestricted factor coordinates")
    if args.orbit and args.rho != 14:
        parser.error("orbit-labelled factors are only searched at rho=14")
    dual_seed = ()
    if args.dual_seed:
        import json
        from pathlib import Path
        dual_seed = json.loads(Path(args.dual_seed).read_text())
        if not args.refinement_batch:
            parser.error("--dual-seed requires coefficient refinement")
    cubic_seed = ()
    if args.cubic_seed:
        import json
        from pathlib import Path
        cubic_seed = json.loads(Path(args.cubic_seed).read_text())
    coupled_seed = ()
    if args.coupled_seed:
        import json
        from pathlib import Path
        coupled_seed = json.loads(Path(args.coupled_seed).read_text())
    from contextlib import nullcontext
    if args.replay_run and not args.refinement_batch:
        parser.error("replaying refinements requires a refinement batch")
    if args.learn_image and not args.refinement_batch:
        parser.error("--learn-image requires coefficient refinement")
    if args.samples and not args.refinement_batch:
        parser.error("--samples requires coefficient refinement")
    with (open(args.samples,"x") if args.samples else nullcontext()) as samples:
        run_solver(7,args.lam,args.rho,args.local,1000*args.seconds,args.template,args.orbit,args.centers,args.gauge,matching,tuple(map(int,args.cube)),args.cyclic,args.first,args.full_word,args.short_probes,tuple(args.owners),args.dual_probes,args.refinement_batch,refinement_seed,args.packed,args.packed_order,args.projected_cuts,dual_seed,args.exact_duals,args.factor_shear,samples,cubic_seed,coupled_seed,args.learn_image,args.replay_run,args.two_seed,args.checkpoint_models,args.tripartite,args.first_cubic,quotient_row,args.block_lines,args.block_planes,args.mixed_orbit,args.shared_orbit,args.adaptive_edge,args.coordinate_cover,args.column_repair)
