"""Independent adversarial checks of 'Bounded transition bias and joint resource frontier' (67a1d3a).
Written without reusing the author's script. Fair binary telegraph source (decay rate r=1, flip rate 1/2 each way),
binary noisy observation channel, arbitrary reciprocal background W and pulse kernels K_o with every used edge
satisfying |ln(forward/reverse)| <= A. theta=1. Checks the all-f inequalities the proofs rely on.
"""
import numpy as np, math, itertools as it
rng = np.random.default_rng(20261202)

def stat(Q):
    n = Q.shape[0]
    M = np.vstack([Q.T, np.ones(n)])
    rhs = np.zeros(n + 1); rhs[-1] = 1
    z = np.linalg.lstsq(M, rhs, rcond=None)[0]
    assert np.max(np.abs(z @ Q)) < 1e-9 * max(1, np.max(np.abs(Q))), np.max(np.abs(z @ Q))
    return z

def recip_rates(K, A, density, lo=-2, hi=2, extreme=0.5):
    """Random connected reciprocal rate matrix (off-diagonal) with |log ratio|<=A on every used edge."""
    R = np.zeros((K, K))
    perm = rng.permutation(K)
    edges = set()
    for k in range(1, K):  # random spanning tree
        a, b = perm[k], perm[rng.integers(k)]
        edges.add((min(a, b), max(a, b)))
    for i in range(K):
        for j in range(i + 1, K):
            if rng.random() < density: edges.add((i, j))
    for i, j in edges:
        c = 10 ** rng.uniform(lo, hi)
        lr = rng.choice([-A, A]) if rng.random() < extreme else rng.uniform(-A, A)
        R[i, j] = c * math.exp(lr / 2); R[j, i] = c * math.exp(-lr / 2)
    return R

def gen(R):
    return R - np.diag(R.sum(1))

def model(W, Ks, O, x):
    """Joint stationary law. O[y,o]: prob of observation o given y (y index 0:+1, 1:-1)."""
    K = W.shape[0]; I = np.eye(K)
    Q = np.zeros((2 * K, 2 * K))
    for y in range(2):
        Ky = sum(O[y, o] * Ks[o] for o in range(len(Ks)))
        Q[y*K:(y+1)*K, y*K:(y+1)*K] = W + x * (Ky - I)
    Q[:K, K:] += 0.5 * I; Q[K:, :K] += 0.5 * I
    Q -= np.diag(Q.sum(1))
    z = stat(Q); pp, pm = z[:K], z[K:]
    p = pp + pm; w = pp - pm
    u = sum((O[0, o] * pp + O[1, o] * pm) @ Ks[o] for o in range(len(Ks)))
    v = sum((O[0, o] * pp - O[1, o] * pm) @ Ks[o] for o in range(len(Ks)))
    # stationary identities
    tol = 1e-10 * max(1.0, float(np.max(np.abs(W))))
    assert np.allclose(p @ W, x * (p - u), atol=tol) and np.allclose((1 + x) * w, w @ W + x * v, atol=tol)
    # entropy production (theta=1): background + resolved pulse channels
    ep_b = sum(p[i] * W[i, j] * math.log(W[i, j] / W[j, i]) for i in range(K) for j in range(K) if i != j and W[i, j] > 0)
    ep_p = 0.0
    for o in range(len(Ks)):
        for y, py in ((0, pp), (1, pm)):
            for i in range(K):
                for j in range(K):
                    if i != j and Ks[o][i, j] > 0:
                        ep_p += x * O[y, o] * py[i] * Ks[o][i, j] * math.log(Ks[o][i, j] / Ks[o][j, i])
    return p, w, u, v, ep_b + ep_p, ep_p, pp, pm

def KL(a, b):
    m = a > 0
    return float(np.sum(a[m] * np.log(a[m] / b[m])))

def random_kernel(K, A):
    if rng.random() < 0.3:  # symmetric permutation-like swap of two states (ratio 1)
        P = np.eye(K); i, j = rng.choice(K, 2, replace=False); P[[i, j]] = P[[j, i]]
        a = rng.uniform(0.2, 1.0)
        return (1 - a) * np.eye(K) + a * P, [(i, j)]
    R = recip_rates(K, A, 0.5, -1, 1)
    G = gen(R); sc = max(-np.diag(G)) * rng.uniform(1.0, 3.0)
    return np.eye(K) + G / sc, None

viol = {k: 0 for k in ['cut', 'cutpair', 'crude', 'res2', 'res3', 'agenv', 'ent', 'perfect', 'jensen', 'capfree']}
worst = {k: 0.0 for k in viol}
ntest = 0; ncapfree = 0; nperfect = 0
for trial in range(3000):
    K = int(rng.integers(2, 8)); A = float(rng.choice([0.3, 0.7, 1.5, 3.0]))
    x = 10 ** rng.uniform(-6, 0.3)
    Wr = recip_rates(K, A, rng.uniform(0, 0.8)); W = gen(Wr)
    Ks = []; kerA = []
    for o in range(2):
        Kk, _ = random_kernel(K, A); Ks.append(Kk)
    perfect = rng.random() < 0.3
    if perfect:
        O = np.array([[1.0, 0.0], [0.0, 1.0]])
    else:
        a1, a2 = rng.uniform(0, 1, 2); O = np.array([[a1, 1 - a1], [a2, 1 - a2]])
    p, w, u, v, Pm, Pp, pp, pm = model(W, Ks, O, x)
    if p.min() <= 1e-13: continue
    ntest += 1
    H = KL(u, p)
    # entropy: x H <= resolved pulse-channel total EP (incl. system-entropy term) <= total medium EP P_m.
    # (Pp above is pulse *medium* entropy only, which is not an upper bound by itself.)
    sig = 0.0
    for o in range(2):
        for y, py in ((0, pp), (1, pm)):
            for i in range(K):
                for j in range(K):
                    if i != j and Ks[o][i, j] > 0:
                        F = x * O[y, o] * py[i] * Ks[o][i, j]; Fr = x * O[y, o] * py[j] * Ks[o][j, i]
                        if F > 0: sig += F * math.log(F / Fr)
    assert math.isfinite(sig)
    r = max(x * H - sig, sig - Pm); worst['ent'] = max(worst['ent'], r)
    if r > 1e-10: viol['ent'] += 1
    # used edges (memory graph), with joint resolved channels
    used = (Wr > 0) | (Wr.T > 0)
    for Kk in Ks: used |= ((Kk - np.diag(np.diag(Kk))) > 0)
    order = np.argsort(p); P = p[order]; aw = np.abs(w)
    eA = math.exp(A)
    for e in (0.0, 0.01, 0.1, 0.5):
        t0 = max(0.0, float(np.max(aw - e * p)))
        Rr = eA * (1 + e) / (1 - e); T = (1 + eA) * t0 / (1 - e)
        for i in range(K - 1):
            r = P[i + 1] - (Rr * P[i] + T)
            worst['cut'] = max(worst['cut'], r / P[i + 1])
            if r > 1e-12: viol['cut'] += 1
        lb = (Rr - 1) / (Rr ** K - 1) - T / (Rr - 1)
        if P[0] < lb - 1e-12: viol['cut'] += 1
    # structural: each sorted cut has a used crossing edge with p_h-|w_h| <= e^A (p_l+|w_l|)
    for i in range(1, K):
        low, high = order[:i], order[i:]
        ok = any(used[h, l] and p[h] - aw[h] <= eA * (p[l] + aw[l]) * (1 + 1e-12) + 1e-15 for h in high for l in low)
        if not ok: viol['cutpair'] += 1
    crude = 2 * (eA - 1) / (math.exp(2 * K * A) - 1)
    if p.min() < crude * (1 - 1e-9): viol['crude'] += 1
    C = float(np.sum(w * w / p))
    S2 = float(np.sum(u * u / p))
    r = C / ((x / (1 + x / 2)) ** 2 * S2); worst['res2'] = max(worst['res2'], r)
    if r > 1 + 1e-9: viol['res2'] += 1
    d = p.min()
    for a in (1.5, 3.0, 10.0, max(1.5, d ** -0.5)):
        bound = (x / (1 + x / 2)) ** 2 * (a + min(1.0, (H + 1) / math.log(a)) ** 2 / d)
        r = C / bound; worst['res3'] = max(worst['res3'], r)
        if r > 1 + 1e-9: viol['res3'] += 1
    for i in range(K):
        Li = math.log(1 / p[i])
        if Li <= 0: continue
        env = x / (1 + x) * (2 * (H + math.log(2)) / Li + math.exp(-(1 + x) * Li / (2 * x)))
        r = aw[i] / env; worst['agenv'] = max(worst['agenv'], r)
        if r > 1 + 1e-9: viol['agenv'] += 1
    if perfect:
        nperfect += 1
        r = C / ((x / 2) * (1 - 1 / K)); worst['perfect'] = max(worst['perfect'], r)
        if r > 1 + 1e-9: viol['perfect'] += 1
    g = float(max(-np.diag(W)))
    jb = x * (g + x) / ((g + x) * (x + 2) + 1)
    r = C / jb; worst['jensen'] = max(worst['jensen'], r)
    if r > 1 + 1e-9: viol['jensen'] += 1
    if math.log(1 / x) >= 10:
        ncapfree += 1
        r = C / ((5 * x + 2 * Pm) / math.log(1 / x)); worst['capfree'] = max(worst['capfree'], r)
        if r > 1 + 1e-9: viol['capfree'] += 1
print(f'random bounded-bias memories tested: {ntest} (perfect obs {nperfect}, cap-free regime {ncapfree})')
for k in viol: print(f'  {k:8s} violations={viol[k]}  worst ratio/excess={worst[k]:.4g}')

# ---------------- Ladder construction (independent full joint generator) ----------------
def ladder_model(m, q, d, x, ap, am):
    K = m + 1; R = np.zeros((K, K))
    for i in range(1, K): R[i, i - 1] = d; R[i - 1, i] = q * d
    W = gen(R); S = np.eye(K); S[[0, m]] = S[[m, 0]]
    Ks = [S, np.eye(K)]; O = np.array([[ap, 1 - ap], [am, 1 - am]])
    return W, Ks, O

lad_bad = 0; lad_n = 0
for m, q, d, x, (ap, am) in it.product((1, 2, 3, 6, 10), (0.2, 0.5, 0.8), (0.1, 0.5, 2.0), (1e-5, 1e-3, 1e-1), ((1, 0), (0.8, 0.3), (0.55, 0.45))):
    W, Ks, O = ladder_model(m, q, d, x, ap, am)
    p, w, u, v, Pm, Pp, pp, pm = model(W, Ks, O, x)
    lad_n += 1
    J = ap * (pp[0] - pp[m]) + am * (pm[0] - pm[m]); Js = ap * (pp[0] - pp[m]) - am * (pm[0] - pm[m])
    A = math.log(1 / q)
    ok = abs(Pm - x * A * m * J) < 1e-10 * max(1, x) and abs(Pp) < 1e-14
    ok &= all(abs(d * p[i] - q * d * p[i - 1] - x * J) < 1e-12 for i in range(1, m + 1))
    c1 = (1 - math.exp(-1 / (4 * d))) / 2
    ok &= w[m] >= x * Js * c1 * (1 - 1e-9) and J > 0 and Js > 0
    ok &= p[m] <= q ** m + x / (d * (1 - q)) + 1e-15
    if not ok: lad_bad += 1
print(f'ladder cases: {lad_n}, failures of exact power x*A*m*J, current identities, w_m>=x Js c1, p_m bound: {lad_bad}')

# Prepared mixture accounting: active ladder (weight lam) + frozen state; compare direct joint computation.
mix_bad = 0
for m, q, x, lam in it.product((2, 5), (0.3, 0.6), (1e-4, 1e-2), (0.05, 0.5)):
    W, Ks, O = ladder_model(m, q, 0.5, x, 1, 0)
    p, w, u, v, Pm, Pp, pp, pm = model(W, Ks, O, x)
    C_act = float(np.sum(w * w / p))
    # mixture: block-diagonal memory with frozen extra state; stationary law of a reducible chain chosen as lam*active + (1-lam)*frozen
    K = m + 2
    pmix = np.concatenate([lam * p, [1 - lam]]); wmix = np.concatenate([lam * w, [0.0]])
    Cmix = float(np.sum(wmix ** 2 / pmix))
    if abs(Cmix - lam * C_act) > 1e-14: mix_bad += 1
print('prepared-mixture score identity C=lam*C_active failures:', mix_bad)
