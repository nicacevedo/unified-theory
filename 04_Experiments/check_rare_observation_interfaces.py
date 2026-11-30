"""Exact checks for the readout-interface hierarchy in the Dobrynin-Stroujkova rare-observation model.

Model (r = lambda = 2*gamma; Y flips at r/2; held sensor Z changes at f(1-eta*Y*Z)/2; memory rates W_z).
Stationary laws are solved in exact rational arithmetic; only logs/Phi are floating point.
Checks:
 (1) two-state LAG memory + joint (Z,M) readout: C_(Z,M)/x -> eta^2 r/(8(r+d)^2(1/(4d)+a/2)), P_m/(f ln(1/eps)) -> 1/2,
     while memory-only readout of the same device stays O(x^2);
 (2) one-state memory (Z readout): C_Z = eta^2 x^2/(1+x)^2 exactly;
 (3) sharpness of the cap-free two-state bound: a fast copy memory has C_M/(eta x)^2 -> 1;
 (4) random two-state generators (rates 10^-11..10^14, eta in {1,3/5}): |E[Y|M=i]| <= eta x(1+x);
 (5) preprint S9 three-state construction: G/f -> 4.095e-4 and P_m/(kT f ln(1/eps)) -> 3/4 at its parameters.
Run: python3 04_Experiments/check_rare_observation_interfaces.py   (about 1 minute)
"""
from fractions import Fraction as Fr
import math, random

def stationary(n, f, eta, W, r=Fr(1)):
    N = 4 * n; Q = [[Fr(0)] * N for _ in range(N)]
    idx = lambda y, z, m: (y * 2 + z) * n + m          # y,z in {0:-1, 1:+1}
    for y in (0, 1):
        for z in (0, 1):
            for m in range(n):
                i = idx(y, z, m); Y, Z = 2 * y - 1, 2 * z - 1
                Q[i][idx(1 - y, z, m)] += r / 2
                Q[i][idx(y, 1 - z, m)] += f / 2 * (1 - eta * Y * Z)
                for j in range(n):
                    if j != m: Q[i][idx(y, z, j)] += W[z][m][j]
                Q[i][i] = -sum(Q[i][k] for k in range(N) if k != i)
    A = [[Q[i][j] for i in range(N)] + [Fr(0)] for j in range(N)]
    A[-1] = [Fr(1)] * N + [Fr(1)]
    for c in range(N):
        p = next(k for k in range(c, N) if A[k][c] != 0); A[c], A[p] = A[p], A[c]
        v = A[c][c]; A[c] = [t / v for t in A[c]]
        for k in range(N):
            if k != c and A[k][c] != 0:
                w = A[k][c]; A[k] = [s - w * t for s, t in zip(A[k], A[c])]
    pi = [A[i][N] for i in range(N)]
    assert all(v > 0 for v in pi) and sum(pi) == 1
    for j in range(N): assert sum(pi[i] * Q[i][j] for i in range(N)) == 0
    a = [[pi[idx(0, z, m)] + pi[idx(1, z, m)] for m in range(n)] for z in (0, 1)]
    b = [[pi[idx(1, z, m)] - pi[idx(0, z, m)] for m in range(n)] for z in (0, 1)]
    return a, b

def summary(n, f, eta, W, r=Fr(1)):
    a, b = stationary(n, f, eta, W, r)
    p = [a[0][m] + a[1][m] for m in range(n)]; c = [b[0][m] + b[1][m] for m in range(n)]
    CM = sum(c[m] ** 2 / p[m] for m in range(n))
    CZM = sum(b[z][m] ** 2 / a[z][m] for z in (0, 1) for m in range(n))
    Pm = sum(float(a[z][i] * W[z][i][j]) * math.log(W[z][i][j] / W[z][j][i])
             for z in (0, 1) for i in range(n) for j in range(n) if i != j and W[z][i][j] > 0)
    return dict(a=a, b=b, p=p, c=c, CM=CM, CZM=CZM, Pm=Pm)

def Phi(s): return ((1 + s) * math.log1p(s) + (1 - s) * math.log1p(-s)) / 2
F = lambda M: [[[Fr(v) for v in row] for row in Wz] for Wz in M]
out = {}

# (1) two-state lag memory, joint readout
for eta in (Fr(1), Fr(3, 5)):
    d, a_ = Fr(3), Fr(1); pred = float(eta ** 2 / (8 * (1 + d) ** 2 * (1 / (4 * d) + a_ / 2)))
    rows = []
    for k in (3, 5, 7, 9):
        f = Fr(1, 10 ** k); eps = a_ * f
        s = summary(2, f, eta, F([[[0, eps * d], [d, 0]], [[0, d], [eps * d, 0]]]))
        x = float(f); rows.append((k, float(s['CZM']) / x / pred, float(s['CM']) / x ** 2,
                                   s['Pm'] / (x * math.log(1 / float(eps)))))
    assert abs(rows[-1][1] - 1) < 1e-6 and abs(rows[-1][3] - 0.5) < 1e-6 and rows[-1][2] < 1
    out[f'lag eta={eta}: (k, CZM/(x*pred), CM/x^2, Pm/(f ln 1/eps))'] = rows

# (2) one-state memory: readout Z only
for eta in (Fr(1), Fr(3, 5)):
    for k in (1, 4):
        x = Fr(1, 10 ** k); s = summary(1, x, eta, [[[Fr(0)]], [[Fr(0)]]])
        assert s['CZM'] == (eta * x / (1 + x)) ** 2 and s['CM'] == 0

# (3) fast copy memory attains the two-state constant
for k in (3, 6):
    x = Fr(1, 10 ** k); R = Fr(10 ** 12)
    s = summary(2, x, Fr(1), F([[[0, 1], [R, 0]], [[0, R], [1, 0]]]))
    out[f'copy memory C_M/x^2 at x=1e-{k}'] = float(s['CM'] / x ** 2)

# (4) random cap-free two-state search
random.seed(7); worst = 0
for t in range(200):
    k = random.randint(2, 8); x = Fr(1, 10 ** k); eta = random.choice([Fr(1), Fr(3, 5)])
    rate = lambda: Fr(random.randint(1, 9)) * Fr(10) ** random.randint(-k - 3, 14)
    s = summary(2, x, eta, [[[Fr(0), rate()], [rate(), Fr(0)]] for _ in (0, 1)])
    for i in (0, 1):
        ratio = abs(s['c'][i]) / s['p'][i] / (eta * x * (1 + x)); assert ratio <= 1; worst = max(worst, float(ratio))
out['two-state max |s_i|/(eta x(1+x)) over 200 random models'] = worst

# (5) preprint S9 three-state construction (gamma=1 => r=2), and eta=1 positivity
for eta, tag in ((Fr(1, 2), 'S9 eta=1/2'), (Fr(1), 'S9 eta=1')):
    u, d, r = Fr(7), Fr(3), Fr(2); q = math.exp(-0.8); rows = []
    for k in (6, 9):
        f = Fr(1, 10 ** k); e = Fr(1, 100) * f
        W = F([[[0, e * d, e * u], [d, 0, 0], [u, 0, 0]], [[0, u, 0], [e * u, 0, d], [0, e * d, 0]]])
        s = summary(3, f, eta, W, r)
        G = sum(float(s['p'][m]) * Phi(q * float(s['c'][m] / s['p'][m])) for m in range(3))
        rows.append((k, G / float(f), s['Pm'] / (float(f) * math.log(1 / float(e)))))
    if eta == Fr(1, 2): assert abs(rows[-1][1] - 4.095e-4) < 1e-7 and abs(rows[-1][2] - 0.75) < 1e-6
    out[tag + ': (k, G/f, Pm/(f ln 1/eps))'] = rows

for key, v in out.items(): print(key, v)
print('all assertions passed')
