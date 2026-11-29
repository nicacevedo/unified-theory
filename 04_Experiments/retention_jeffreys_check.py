"""Numerical checks for the conjectured all-coupling retention bound

    J_h / 4  <=  G(r h) * b,

where J_h is the Jeffreys divergence between P(Z_t | X_{t-h} = +1) and
P(Z_t | X_{t-h} = -1), b is the total device work rate divided by r*theta,
and G(u) = sup_gamma f_u(gamma)^2 / q(gamma) is the linear-response
retention factor. See "03_Theory/Nonlinear retention conjecture.md". Standard library only; theta = 1 and r = 1.

These are floating-point random-sample checks, not proofs or certified
bounds. Adversarial hill-climbing (scratch scripts) is reported in the note.
"""
import math
import random

R = 1.0


def F(v):
    if v <= 0:
        return 0.0
    s = math.sqrt(v)
    return s * math.atanh(s)


def f_h(g, u):
    """gamma * int_0^inf exp(-gamma s - |u - s|) ds, with r = 1."""
    if abs(1.0 - g) > 1e-9:
        a = g * math.exp(-u) * (math.exp((1.0 - g) * u) - 1.0) / (1.0 - g)
    else:
        a = g * u * math.exp(-u)
    return a + g * math.exp(-g * u) / (g + 1.0)


def G(u):
    best = 0.0
    for k in range(-600, 600):
        g = math.exp(k / 60.0)
        best = max(best, f_h(g, u) ** 2 * (g + 1.0) / g)
    return best


def stationary(Q):
    n = len(Q)
    M = [[Q[j][i] for j in range(n)] + [0.0] for i in range(n)]
    M[-1] = [1.0] * n + [1.0]
    for c in range(n):
        piv = max(range(c, n), key=lambda i: abs(M[i][c]))
        M[c], M[piv] = M[piv], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0.0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def matmul(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]


def expm(Q, t):
    n = len(Q)
    norm = max(sum(abs(x) for x in row) for row in Q) * t
    s = max(0, int(math.ceil(math.log2(norm + 1e-300))) + 4)
    A = [[Q[i][j] * t / 2 ** s for j in range(n)] for i in range(n)]
    E = [[float(i == j) for j in range(n)] for i in range(n)]
    term = [row[:] for row in E]
    for k in range(1, 20):
        term = [[x / k for x in row] for row in matmul(term, A)]
        E = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(E, term)]
    for _ in range(s):
        E = matmul(E, E)
    return E


def generator(rates, n):
    """rates[(x, i, j)] for x in (0: +1, 1: -1); joint index x*n + z."""
    N = 2 * n
    Q = [[0.0] * N for _ in range(N)]
    for x in range(2):
        for z in range(n):
            Q[x * n + z][(1 - x) * n + z] += R / 2
    for (x, i, j), k in rates.items():
        Q[x * n + i][x * n + j] += k
    for i in range(N):
        Q[i][i] = -sum(Q[i][j] for j in range(N) if j != i)
    return Q


def delayed_stats(Q, n, h):
    """Return (stationary p, J_h/4, C_h)."""
    p = stationary(Q)
    P = expm(Q, h) if h > 0 else [[float(i == j) for j in range(2 * n)] for i in range(2 * n)]
    joint = [[sum(p[y * n + w] * P[y * n + w][x * n + z] for w in range(n) for x in range(2))
              for z in range(n)] for y in range(2)]
    j4 = 0.0
    C = 0.0
    for z in range(n):
        a, c = joint[0][z], joint[1][z]
        if a > 0 and c > 0:
            j4 += (a - c) * math.log(a / c) / 2  # = (1/4) sum (p+ - p-) log(p+/p-)
        C += (a - c) ** 2 / (a + c)
    return p, j4, C


def heat_rate(rates, p, n):
    return sum(p[x * n + i] * k * math.log(k / rates[(x, j, i)]) for (x, i, j), k in rates.items())


def passive_device(n, scale):
    e = [random.gauss(0, scale) for _ in range(n)]
    u = [random.gauss(0, scale) for _ in range(n)]
    E = [[e[z] - u[z] for z in range(n)], [e[z] + u[z] for z in range(n)]]
    rates = {}
    for i in range(n):
        for j in range(i + 1, n):
            if j == i + 1 or random.random() < 0.5:
                k = math.exp(random.uniform(-4, 4))
                for x in range(2):
                    rates[(x, i, j)] = k * math.exp(-(E[x][j] - E[x][i]) / 2)
                    rates[(x, j, i)] = k * math.exp(-(E[x][i] - E[x][j]) / 2)
    return rates


def driven_device(n):
    rates = {}
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j:
                    rates[(x, i, j)] = math.exp(random.uniform(-4, 4))
    return rates


def main():
    random.seed(20261128)
    hs = [0.3, 1.0, 3.0]
    Gs = {h: G(R * h) for h in hs}
    print("G(rh):", {h: round(Gs[h], 5) for h in hs})
    worst = {("passive", False): 0.0, ("passive", True): 0.0,
             ("driven", False): 0.0, ("driven", True): 0.0}
    for trial in range(240):
        kind = "passive" if trial % 2 == 0 else "driven"
        n = random.choice([2, 3, 4])
        rates = passive_device(n, random.choice([0.3, 1, 3])) if kind == "passive" else driven_device(n)
        Q = generator(rates, n)
        p = stationary(Q)
        b = heat_rate(rates, p, n) / R
        if b < 1e-9:
            continue
        for h in hs:
            _, j4, C = delayed_stats(Q, n, h)
            ratio = j4 / (Gs[h] * b)
            assert F(C) <= j4 * (1 + 1e-9) + 1e-15, "Jensen step failed"
            assert ratio <= 1 + 1e-9, ("conjecture violated", kind, n, h, ratio)
            key = (kind, b >= 0.3)
            worst[key] = max(worst[key], ratio)
    for (kind, strong), v in worst.items():
        print(f"{kind:8s} b {'>= 0.3' if strong else '<  0.3'}: max J_h/(4 G b) = {v:.4f}")

    # Universal slope identity d m_h / dh at h = 0+ equals r m_0 (finite difference).
    rates = driven_device(3)
    Q = generator(rates, 3)
    p = stationary(Q)
    m0 = [(p[z] - p[3 + z]) / (p[z] + p[3 + z]) for z in range(3)]
    eps = 1e-5
    P = expm(Q, eps)
    joint = [[sum(p[y * 3 + w] * P[y * 3 + w][x * 3 + z] for w in range(3) for x in range(2))
              for z in range(3)] for y in range(2)]
    mh = [(joint[0][z] - joint[1][z]) / (joint[0][z] + joint[1][z]) for z in range(3)]
    for z in range(3):
        slope = (mh[z] - m0[z]) / eps
        assert abs(slope - R * m0[z]) < 1e-3 * max(1.0, abs(m0[z])), (slope, m0[z])
    print("slope identity m_h'(0) = r m_0 checked on a driven 3-state device")

    # Direct bit: J_h/4 = F(eta^2 f_h^2) <= (f_h^2/q) b.
    for g, eta, h in [(1.0, 0.5, 1.0), (0.3, 0.9, 3.0), (5.0, 0.99, 0.3)]:
        a = math.atanh(eta)
        rates = {}
        for x, xs in ((0, 1), (1, -1)):
            rates[(x, 1, 0)] = g * (1 + eta * xs) / 2   # state 0 = s=+1, 1 = s=-1
            rates[(x, 0, 1)] = g * (1 - eta * xs) / 2
        Q = generator(rates, 2)
        p, j4, C = delayed_stats(Q, 2, h)
        b = heat_rate(rates, p, 2) / R
        q = g / (g + R)
        assert abs(C - eta ** 2 * f_h(g, h) ** 2) < 1e-8
        assert abs(b - q * eta * a) < 1e-8
        assert j4 <= f_h(g, h) ** 2 / q * b + 1e-12
    print("direct-bit special case checked")

    # Two-state device with equal relaxation rates and bias: J_h/4 = K(e f_h), b = q K(e).
    def K(t, p):
        return t / 2 * math.log((p + t) * (1 - p + t) / ((p - t) * (1 - p - t)))
    for lam, p, e, h in [(0.4, 0.3, 0.2, 1.0), (3.0, 0.8, -0.15, 3.0), (1.0, 0.5, 0.45, 0.3)]:
        bp, bm = lam * (p + e), lam * (p - e)           # rate - -> + at x = +1, -1 (state 0 = +)
        rates = {(0, 1, 0): bp, (0, 0, 1): lam - bp, (1, 1, 0): bm, (1, 0, 1): lam - bm}
        Q = generator(rates, 2)
        pz, j4, C = delayed_stats(Q, 2, h)
        b = heat_rate(rates, pz, 2) / R
        q = lam / (lam + R)
        assert abs(b - q * K(e, p)) < 1e-9 and abs(j4 - K(e * f_h(lam, h), p)) < 1e-9
        assert j4 <= G(R * h) * b + 1e-12
    print("equal-rate biased two-state case checked")


if __name__ == "__main__":
    main()
