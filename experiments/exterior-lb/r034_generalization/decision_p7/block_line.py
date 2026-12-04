"""Necessary row constraints when a triple's mixed coefficient columns span a line."""
from mixed_joint import partners


def emit(lam, rho, names, index, planes=False):
    out = []
    for row in range(2):
        columns = []
        for v in range(2, 23):
            entries = [names["ab"[side]][i][index[row, v]] for i, side in partners(rho)]
            col = f"bc{row}_{v}"
            bits = " ".join(f"(ite {e} #b1 #b0)" for e in entries)
            out.append(f"(define-fun {col} () (_ BitVec {rho}) (concat {bits}))")
            columns.append(col)
        zero = f"(_ bv0 {rho})"
        for b in range(7):
            ids = (b, 7+(row+b)%7, 14+(row+lam*b)%7)
            u,v,w = [columns[j] for j in ids]
            rep = f"(ite (= {u} {zero}) (ite (= {v} {zero}) {w} {v}) {u})"
            name = f"bl{row}_{b}"
            out.append(f"(define-fun {name} () (_ BitVec {rho}) {rep})")
            out.append(f"(assert (distinct {name} {zero}))")
            line = "(and " + " ".join(f"(or (= {c} {zero}) (= {c} {name}))" for c in (u,v,w)) + ")"
            dual = f"bd{row}_{b}"
            out.append(f"(declare-const {dual} (_ BitVec {rho}))")
            def dot(col):
                masked = f"(bvand {dual} {col})"
                return "(xor " + " ".join(f"(= ((_ extract {k} {k}) {masked}) #b1)" for k in range(rho)) + ")"
            inside = dot(name)
            if planes:
                # Dependence of three columns over F2 has seven possible witnesses.
                columns3 = (u,v,w)
                sums = [u,v,w,f"(bvxor {u} {v})",f"(bvxor {u} {w})",
                        f"(bvxor {v} {w})",f"(bvxor {u} (bvxor {v} {w}))"]
                line = "(or " + " ".join(f"(= {c} {zero})" for c in sums) + ")"
                inside = "(or " + " ".join(dot(c) for c in columns3) + ")"
            tests = [inside] + [f"(not {dot(col)})" for j,col in enumerate(columns) if j not in ids]
            out.append(f"(assert (=> {line} (and {' '.join(tests)})))")
    return out
