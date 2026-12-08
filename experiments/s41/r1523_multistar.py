"""Round 1523: check of Lemma MULTI-STAR on triangle parity of K_n: centres v_i = edges x_i y_i of a matching inside A,
   stars {v_i, x_i z, y_i z} for z in B; for random h, sigma_h(P) >= #{z in B : h_(x_i z) = 1} for the first i with
   h_(v_i) = 1 (rows x_i z, columns y_i z)."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits
from r1522_struct import sigma

p = math.exp(-2)
s = 2 * p * (1 - p)

if __name__ == "__main__":
    rng = random.Random(1523)
    viol = 0
    tests = 0
    for n in (12, 16, 20):
        E = list(itertools.combinations(range(n), 2))
        idx = {e: i for i, e in enumerate(E)}
        mons = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
        A = list(range(n // 2))
        B = list(range(n // 2, n))
        centres = [(A[2 * i], A[2 * i + 1]) for i in range(len(A) // 2)]
        for _ in range(30):
            h = [rng.random() < s for _ in E]
            lb = 0
            for (x, y) in centres:
                if h[idx[(x, y)]]:
                    lb = sum(1 for z in B if h[idx[(x, z)]])
                    break
            tests += 1
            viol += sigma(len(E), mons, h) < lb
    print("MULTI-STAR check on triangle parity: %d tests, violations %d" % (tests, viol))
