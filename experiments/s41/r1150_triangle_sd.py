"""Round 1150 (item 57): standard deviation of the triangle count in G(m, p) for p near 1, to calibrate the triangle
advantage k (1-p)^2 / sd in dense moving-clique chains. Compares the empirical sd with the approximation
sd^2 ~ C(m,4) * 12 * p^5 (1-p) + C(m,3) p^3 (1-p^3) (edge-sharing pairs plus single triangles)."""
import numpy as np, math
rng = np.random.default_rng(1150)
for m in (100, 200):
    for p in (0.5, 0.8, 0.9, 0.95):
        T = []
        for _ in range(200):
            A = np.triu(rng.random((m, m)) < p, 1); A = (A | A.T).astype(np.float64)
            T.append(np.trace(A @ A @ A) / 6)
        T = np.array(T); approx = math.sqrt(math.comb(m, 4) * 12 * p ** 5 * (1 - p) + math.comb(m, 3) * p ** 3 * (1 - p ** 3))
        print(f"m={m} p={p}: sd_emp={T.std():.1f} sd_approx={approx:.1f} ratio={T.std()/approx:.2f}", flush=True)
