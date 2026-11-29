"""Certified enclosures of b, D_h, C_h, C_0 and activity for a rational device.

Model: 03_Theory/Thermodynamic tracking bound.md with r = theta = 1, exactly as in
change_detection_search.stats (joint generator of retention_falsification).

Rigour (what is guaranteed).  The device rates K are exact rationals (gmpy2.mpq).
  1. Stationary law p: exact Gaussian elimination over Q on the system Q^T p = 0
     (last row replaced by sum p = 1); the solution is then re-checked exactly
     (p^T Q = 0, sum p = 1, p >= 0).  A nonsingular system means p is the unique
     stationary law.  No rounding.
  2. exp(hQ): s scalings so that M = hQ/2^s has max|M_ii| <= 1/2 (exact), then
     A = M + I/2 >= 0 entrywise with every row sum exactly 1/2, and
     exp(M) = e^{-1/2} exp(A).  exp(A) is enclosed by the Taylor sum S_N (Horner)
     plus an entrywise tail in [0, T_N], T_N = (1/2)^{N+1}/(N+1)! / (1 - 1/(2(N+2))),
     valid because the tail is a nonnegative matrix whose row sums are
     sum_{k>N} (1/2)^k/k! <= T_N.  Every quantity in this stage is nonnegative, so a
     lower matrix computed entirely with MPFR round-down and an upper matrix computed
     entirely with round-up bracket the exact value entrywise (monotonicity of + and *
     on nonnegative numbers).  The bracket is then squared s times the same way.
  3. J, E[Y|z], D, C_h, b: interval arithmetic with explicit MPFR directed rounding
     (class Iv); exp/log endpoints use MPFR's correctly rounded exp/log in the
     outward direction.  Rational -> binary conversions are checked exactly.
  C_0 and the activity A are exact rationals.
Trusted base: MPFR/GMP (via gmpy2) correct rounding, and this code.  The only
non-rigorous steps are outside the certificate: choosing the rational rates from a
floating witness, and the floating search for a budget rescaling factor; the
certificate is for the rational device that is written out.

Usage
  python3 certify_capacity.py check
  python3 certify_capacity.py record FILE.jsonl LINE [--B B] [--digits 12] [--out OUT.json]
  python3 certify_capacity.py rates RATES.json H [--B B]   (RATES.json: K[x][i][j] "p/q")
  python3 certify_capacity.py batch DATADIR OUT.json      (fixed witness list, h=0.5/1, B=10)
  python3 certify_capacity.py records IN.jsonl OUT.json   (task cd: D, b<=B; task ret: R, b>=bmin)
  python3 certify_capacity.py G U                         (rigorous enclosure of G(U), U rational)

Retention ratio (question C): R = J4/(G(h) b), J4 = (1/2) sum_z (a-c) log(a/c).  G(u) =
sup_gam f_h(gam,u)^2 (gam+1)/gam is enclosed by best-first branch and bound on [1e-3, 1e3]
(monotone-factor bound and mean-value form) plus explicit analytic tail bounds outside.
"""
import argparse
import json
import math
import os
import sys
from collections import deque
from decimal import Decimal, localcontext
from fractions import Fraction

import gmpy2
import numpy as np
from gmpy2 import mpfr, mpq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PREC = 256
CDN = gmpy2.context(precision=PREC, round=gmpy2.RoundDown)
CUP = gmpy2.context(precision=PREC, round=gmpy2.RoundUp)
HALF = mpq(1, 2)
# Unary minus / abs are exact only if the result precision >= operand precision, so the
# default context also gets PREC bits (all rounded arithmetic uses CDN / CUP explicitly).
gmpy2.get_context().precision = PREC


# ---------------------------------------------------------------- rationals
def q_of(s):
    s = str(s)
    if "/" in s:
        a, b = s.split("/")
        return mpq(int(a), int(b))
    f = Fraction(Decimal(s))
    return mpq(f.numerator, f.denominator)


def q_str(q):
    q = mpq(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def round_sig(v, digits):
    return q_of(format(float(v), f".{digits - 1}e"))


def dec(x, rnd, sig=17):
    """Decimal string of x (mpfr or mpq) rounded down/up at `sig` significant digits."""
    q = mpq(x)
    if q == 0:
        return "0"
    e = math.floor(math.log10(abs(float(q))))
    k = sig - 1 - e
    sc = q * mpq(10) ** k
    m = int(gmpy2.floor(sc)) if rnd == "down" else int(gmpy2.ceil(sc))
    with localcontext() as c:
        c.prec = 60
        return str(Decimal(m).scaleb(-k))


# ---------------------------------------------------------------- intervals
def dn(q):
    q = mpq(q)
    with CDN:
        r = mpfr(q)
    assert mpq(r) <= q
    return r


def up(q):
    q = mpq(q)
    with CUP:
        r = mpfr(q)
    assert mpq(r) >= q
    return r


class Iv:
    """Closed interval [lo, hi] with mpfr endpoints and outward rounding."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        assert lo <= hi, (lo, hi)
        self.lo, self.hi = lo, hi

    @staticmethod
    def q(x):
        return x if isinstance(x, Iv) else Iv(dn(x), up(x))

    def __add__(self, o):
        o = Iv.q(o)
        with CDN:
            lo = self.lo + o.lo
        with CUP:
            hi = self.hi + o.hi
        return Iv(lo, hi)

    __radd__ = __add__

    def __neg__(self):
        with CDN:                       # exact (same precision)
            lo, hi = -self.hi, -self.lo
        return Iv(lo, hi)

    def __sub__(self, o):
        return self + (-Iv.q(o))

    def __rsub__(self, o):
        return Iv.q(o) + (-self)

    def __mul__(self, o):
        o = Iv.q(o)
        pr = [(self.lo, o.lo), (self.lo, o.hi), (self.hi, o.lo), (self.hi, o.hi)]
        with CDN:
            lo = min(a * b for a, b in pr)
        with CUP:
            hi = max(a * b for a, b in pr)
        return Iv(lo, hi)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Iv.q(o)
        assert o.lo > 0, "division by an interval not bounded away from 0"
        pr = [(self.lo, o.lo), (self.lo, o.hi), (self.hi, o.lo), (self.hi, o.hi)]
        with CDN:
            lo = min(a / b for a, b in pr)
        with CUP:
            hi = max(a / b for a, b in pr)
        return Iv(lo, hi)

    def __rtruediv__(self, o):
        return Iv.q(o) / self

    def sq(self):
        with CDN:                       # exact (same precision)
            a, b = abs(self.lo), abs(self.hi)
        if self.lo <= 0 <= self.hi:
            with CUP:
                return Iv(mpfr(0), max(a, b) ** 2)
        m, M = min(a, b), max(a, b)
        with CDN:
            lo = m * m
        with CUP:
            hi = M * M
        return Iv(lo, hi)

    def exp(self):
        with CDN:
            lo = gmpy2.exp(self.lo)
        with CUP:
            hi = gmpy2.exp(self.hi)
        return Iv(lo, hi)

    def log(self):
        assert self.lo > 0
        with CDN:
            lo = gmpy2.log(self.lo)
        with CUP:
            hi = gmpy2.log(self.hi)
        return Iv(lo, hi)

    def width(self):
        with CUP:
            return self.hi - self.lo

    def out(self, sig=17):
        return dict(lo=dec(self.lo, "down", sig), hi=dec(self.hi, "up", sig),
                    width=float(self.width()))


# ---------------------------------------------------------------- exact model pieces
def joint_generator_q(K):
    n = len(K[0])
    N = 2 * n
    Q = [[mpq(0)] * N for _ in range(N)]
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j:
                    Q[x * n + i][x * n + j] = K[x][i][j]
            Q[x * n + i][(1 - x) * n + i] = HALF
    for i in range(N):
        Q[i][i] = -sum(Q[i][j] for j in range(N) if j != i)
    return Q


def strongly_connected(Q):
    N = len(Q)
    def reach(adj):
        seen, dq = {0}, deque([0])
        while dq:
            u = dq.popleft()
            for v in range(N):
                if v not in seen and adj(u, v):
                    seen.add(v)
                    dq.append(v)
        return len(seen) == N
    return reach(lambda u, v: u != v and Q[u][v] > 0) and reach(lambda u, v: u != v and Q[v][u] > 0)


def stationary_exact(Q):
    N = len(Q)
    A = [[Q[j][i] for j in range(N)] + [mpq(0)] for i in range(N)]
    A[N - 1] = [mpq(1)] * N + [mpq(1)]
    for c in range(N):
        piv = next((r for r in range(c, N) if A[r][c] != 0), None)
        if piv is None:
            raise ArithmeticError("singular stationary system: stationary law not unique")
        A[c], A[piv] = A[piv], A[c]
        for r in range(c + 1, N):
            if A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    p = [mpq(0)] * N
    for c in range(N - 1, -1, -1):
        p[c] = (A[c][N] - sum(A[c][k] * p[k] for k in range(c + 1, N))) / A[c][c]
    # exact a posteriori verification
    assert sum(p) == 1
    for i in range(N):
        assert sum(p[j] * Q[j][i] for j in range(N)) == 0
    assert min(p) >= 0
    return p


def matmul(X, Y, ctx):
    Yt = list(zip(*Y))
    with ctx:
        return [[gmpy2.fsum([a * b for a, b in zip(row, col)]) for col in Yt] for row in X]


def expm_enclosure(Q, h):
    """Entrywise bracket lo <= exp(hQ) <= hi for an exact rational generator Q."""
    N = len(Q)
    lam = max(-Q[i][i] for i in range(N))
    s = 0
    while h * lam / mpq(2) ** s > HALF:
        s += 1
    sc = h / mpq(2) ** s
    A = [[sc * Q[i][j] + (HALF if i == j else 0) for j in range(N)] for i in range(N)]
    assert all(a >= 0 for row in A for a in row) and all(sum(row) == HALF for row in A)
    Nt, T = 1, None
    while True:
        T = HALF ** (Nt + 1) / mpq(math.factorial(Nt + 1)) / (1 - HALF / (Nt + 2))
        if T < mpq(1, 2 ** (PREC + 8)):
            break
        Nt += 1
    res = []
    for ctx, conv in ((CDN, dn), (CUP, up)):
        Am = [[conv(a) for a in row] for row in A]
        S = [[mpfr(1) if i == j else mpfr(0) for j in range(N)] for i in range(N)]
        for k in range(Nt, 0, -1):
            AS = matmul(Am, S, ctx)
            with ctx:
                S = [[AS[i][j] / k + (1 if i == j else 0) for j in range(N)] for i in range(N)]
        tail = up(T) if ctx is CUP else mpfr(0)          # (contexts must not be nested)
        with ctx:
            eh = gmpy2.exp(mpfr(-1) / 2)
            E = [[(S[i][j] + tail) * eh for j in range(N)] for i in range(N)]
        for _ in range(s):
            E = matmul(E, E, ctx)
        res.append(E)
    lo, hi = res
    assert all(lo[i][j] <= hi[i][j] for i in range(N) for j in range(N))
    with CUP:
        wmax = max(hi[i][j] - lo[i][j] for i in range(N) for j in range(N))
    return lo, hi, dict(s=s, taylor_terms=Nt, uniform_rate=float(lam), max_entry_width=float(wmax))


# ---------------------------------------------------------------- certification
def certify(K, h, B=None, bmin=None):
    """K: 2 x n x n nested lists of mpq (diagonal ignored); h: rational."""
    h = mpq(h)
    n = len(K[0])
    N = 2 * n
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j:
                    assert K[x][i][j] >= 0
                    if K[x][i][j] > 0 and K[x][j][i] == 0:
                        raise ArithmeticError("irreversible edge: b is infinite")
    Q = joint_generator_q(K)
    sc = strongly_connected(Q)
    p = stationary_exact(Q)
    lo, hi, einfo = expm_enclosure(Q, h)
    plo, phi = [dn(v) for v in p], [up(v) for v in p]
    J = [[[None] * n for _ in range(2)] for _ in range(2)]
    for y in range(2):
        for x in range(2):
            for z in range(n):
                c = x * n + z
                with CDN:
                    a = gmpy2.fsum([plo[y * n + w] * lo[y * n + w][c] for w in range(n)])
                with CUP:
                    b_ = gmpy2.fsum([phi[y * n + w] * hi[y * n + w][c] for w in range(n)])
                J[y][x][z] = Iv(a, b_)
    # consistency (stationarity): sum_y J[y,x,z] must contain p(x,z)
    for x in range(2):
        for z in range(n):
            t = J[0][x][z] + J[1][x][z]
            assert mpq(t.lo) <= p[x * n + z] <= mpq(t.hi), "enclosure inconsistent"
    pz = [p[z] + p[n + z] for z in range(n)]
    rho = Iv.q(-h).exp()
    one_m_rho2 = 1 - Iv.q(-2 * h).exp()
    Ds, Ch = Iv.q(0), Iv.q(0)
    eymin, eymax = None, None
    for z in range(n):
        if pz[z] == 0:
            continue
        ey = J[0][0][z] + J[1][1][z] - J[0][1][z] - J[1][0][z]
        Ds = Ds + (ey - rho * pz[z]).sq() / pz[z]
        mh = J[0][0][z] + J[0][1][z] - J[1][0][z] - J[1][1][z]
        Ch = Ch + mh.sq() / pz[z]
        e = ey / pz[z]
        eymin = e if eymin is None or e.lo < eymin.lo else eymin
        eymax = e if eymax is None or e.hi > eymax.hi else eymax
    D = Ds / one_m_rho2
    # J4 = J_h/4 = (1/2) sum_z (a - c) log(a/c), a = P(X_{t-h}=+1, z), c = P(X_{t-h}=-1, z)
    J4 = Iv.q(0)
    for z in range(n):
        if pz[z] == 0:
            continue
        a, c = J[0][0][z] + J[0][1][z], J[1][0][z] + J[1][1][z]
        if not (a.lo > 0 and c.lo > 0):
            raise ArithmeticError("a(z) or c(z) not certified positive")
        J4 = J4 + (a - c) * (a / c).log()
    J4 = J4 * HALF
    C0 = sum(((p[z] - p[n + z]) ** 2 / pz[z] for z in range(n) if pz[z] > 0), mpq(0))
    act = mpq(0)
    b = Iv.q(0)
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j and K[x][i][j] > 0:
                    fl = p[x * n + i] * K[x][i][j]
                    act += fl
                    b = b + Iv.q(fl) * Iv.q(K[x][i][j] / K[x][j][i]).log()
    r = dict(n=n, h=float(h), b=b.out(), D=D.out(), Ch=Ch.out(), J4=J4.out(),
             C0=dict(exact_float=float(C0), **Iv.q(C0).out()),
             act=dict(exact_float=float(act), **Iv.q(act).out()),
             EYmin=eymin.out(8), EYmax=eymax.out(8),
             stationary=dict(unique=True, strongly_connected=sc, pmin=float(min(p))),
             expm=einfo, prec_bits=PREC)
    if B is not None:
        r["B"] = float(B)
        r["b_le_B_certified"] = bool(mpq(b.hi) <= mpq(B))
    if bmin is not None:
        r["bmin"] = float(bmin)
        r["b_ge_bmin_certified"] = bool(mpq(b.lo) >= mpq(bmin))
    r["_iv"] = dict(b=b, D=D, J4=J4)
    return r


# ---------------------------------------------------------------- passivity
def cycle_affinities(K, x):
    """Exact cycle-basis check. Returns (n_cycles, all_zero_exact, max|affinity| upper bound)."""
    n = len(K[x])
    adj = {i: [j for j in range(n) if j != i and (K[x][i][j] > 0 or K[x][j][i] > 0)] for i in range(n)}
    for i in range(n):
        for j in adj[i]:
            if K[x][i][j] == 0 or K[x][j][i] == 0:
                return None, False, float("inf")
    phi, tree = {}, set()
    for root in range(n):
        if root in phi:
            continue
        phi[root] = mpq(1)
        dq = deque([root])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in phi:
                    phi[v] = phi[u] * K[x][u][v] / K[x][v][u]
                    tree.add(frozenset((u, v)))
                    dq.append(v)
    nc, allzero, amax = 0, True, mpfr(0)
    for u in range(n):
        for v in adj[u]:
            if u < v and frozenset((u, v)) not in tree:
                nc += 1
                prod = phi[u] * K[x][u][v] / K[x][v][u] / phi[v]   # exp(affinity) of the cycle
                allzero &= prod == 1
                a = Iv.q(prod).log()
                with CUP:
                    amax = max(amax, abs(a.lo), abs(a.hi))
    return nc, allzero, float(amax)


def float_max_affinity(Kf, x):
    Kq = [[[mpq(float(v)) for v in row] for row in Kx] for Kx in Kf]
    return cycle_affinities(Kq, x)[2]


# ---------------------------------------------------------------- rationalization
def rationalize(Kf, mode, digits=12):
    """Exact rational rates within ~10^-digits relative of Kf.  Passive: exact detailed
    balance via rational Boltzmann weights (so all cycle affinities are exactly 0)."""
    Kf = np.asarray(Kf, float)
    n = Kf.shape[1]
    Kq = [[[mpq(0)] * n for _ in range(n)] for _ in range(2)]
    for x in range(2):
        und = {frozenset((i, j)) for i in range(n) for j in range(n) if i != j and Kf[x, i, j] > 0}
        comps = len(_components(n, und))
        if mode != "passive" or len(und) == n - comps:   # driven, or a forest: no cycles
            for i in range(n):
                for j in range(n):
                    if i != j and Kf[x, i, j] > 0:
                        Kq[x][i][j] = round_sig(Kf[x, i, j], digits)
            continue
        lw = {}
        for root in range(n):
            if root in lw:
                continue
            lw[root] = 0.0
            dq = deque([root])
            while dq:
                u = dq.popleft()
                for v in range(n):
                    if v != u and Kf[x, u, v] > 0 and v not in lw:
                        lw[v] = lw[u] + math.log(Kf[x, u, v]) - math.log(Kf[x, v, u])
                        dq.append(v)
        mx = max(lw.values())
        w = [round_sig(math.exp(lw[i] - mx), digits) for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if Kf[x, i, j] > 0 or Kf[x, j, i] > 0:
                    a, c = (i, j) if Kf[x, i, j] >= Kf[x, j, i] else (j, i)
                    Kq[x][a][c] = round_sig(Kf[x, a, c], digits)
                    Kq[x][c][a] = Kq[x][a][c] * w[a] / w[c]      # K_ac w_a = K_ca w_c
    rel = max(abs(float(Kq[x][i][j]) / Kf[x, i, j] - 1) for x in range(2) for i in range(n)
              for j in range(n) if i != j and Kf[x, i, j] > 0)
    return Kq, rel


def _components(n, und):
    par = list(range(n))
    def f(i):
        while par[i] != i:
            i = par[i]
        return i
    for e in und:
        i, j = tuple(e)
        par[f(i)] = f(j)
    return {f(i) for i in range(n)}


def to_float(Kq):
    return np.array([[[float(v) for v in row] for row in Kx] for Kx in Kq])


def scale(Kq, c):
    return [[[v * c for v in row] for row in Kx] for Kx in Kq]


def fit_budget(Kq, h, B=None, digits=12, bmin=None):
    """If the certified b violates b <= B (or b >= bmin), rescale all device rates by a
    rational c near 1 (floating secant search: non-rigorous search, rigorous re-certification)."""
    import change_detection_search as cds
    ok = lambda r: r.get("b_le_B_certified", True) and r.get("b_ge_bmin_certified", True)
    r = certify(Kq, h, B, bmin)
    if ok(r):
        return Kq, r, mpq(1)
    Kf = to_float(Kq)
    bf = lambda c: cds.stats(c * Kf, float(h))["b"]
    margin = 1e-10
    for _ in range(8):
        target = float(B) * (1 - margin) if not r.get("b_le_B_certified", True) else float(bmin) * (1 + margin)
        c0, c1 = 1.0, 1.0 - 1e-6
        f0, f1 = bf(c0) - target, bf(c1) - target
        for _ in range(30):
            if f1 == f0:
                break
            c0, c1, f0 = c1, c1 - f1 * (c1 - c0) / (f1 - f0), f1
            f1 = bf(c1) - target
            if abs(f1) < 1e-3 * margin * target:
                break
        cq = round_sig(c1, digits)
        Kn = scale(Kq, cq)
        r = certify(Kn, h, B, bmin)
        if ok(r):
            return Kn, r, cq
        margin *= 10
    raise RuntimeError("could not fit budget")


# ---------------------------------------------------------------- G(u) of the retention conjecture
def _phi(t, K=60, deriv=False):
    """Enclosure at rational t of phi(t) = (e^t-1)/t = int_0^1 e^{ts} ds, or (deriv=True) of
    phi'(t) = int_0^1 s e^{ts} ds = (e^t (t-1) + 1)/t^2.  Both are increasing in t."""
    t = mpq(t)
    if abs(t) >= mpq(1, 4):
        e = Iv.q(t).exp()
        if deriv:
            return (e * (t - 1) + 1) / (t * t)
        return (e - 1) / t if t > 0 else (1 - e) / (-t)
    S = Iv.q(0)
    for k in range(K - 1, -1, -1):        # phi: sum_{k<K} t^k/(k+1)!;  phi': sum (k+1) t^k/(k+2)!
        S = S * t + (mpq(k + 1, math.factorial(k + 2)) if deriv else mpq(1, math.factorial(k + 1)))
    # |tail| <= sum_{k>=K} |t|^k/(k+1)! <= |t|^K/((K+1)! (1-|t|)), |t| < 1/4
    r = up(mpq(4, 3) / mpq(4) ** K / math.factorial(K + 1))
    with CDN:
        nr = -r
    return S + Iv(nr, r)


def _f_parts(ga, gb, u, ue):
    """Interval enclosures over gam in [ga, gb] of f_h and d f_h / d gam, using monotone factors."""
    G = Iv(dn(ga), up(gb))
    ph = Iv(_phi((1 - gb) * u).lo, _phi((1 - ga) * u).hi)
    dph = Iv(_phi((1 - gb) * u, deriv=True).lo, _phi((1 - ga) * u, deriv=True).hi)
    ex = Iv(Iv.q(-gb * u).exp().lo, Iv.q(-ga * u).exp().hi)            # e^{-gam u}
    r1 = Iv(dn(ga / (ga + 1)), up(gb / (gb + 1)))                       # gam/(gam+1)
    r2 = Iv(dn(1 / (gb + 1) ** 2), up(1 / (ga + 1) ** 2))               # 1/(gam+1)^2
    t1 = Iv((ue * ga * Iv.q(ph.lo)).lo, (ue * gb * Iv.q(ph.hi)).hi)    # gam u e^{-u} phi, monotone
    t2 = Iv((Iv.q(r1.lo) * Iv.q(ex.lo)).lo, (Iv.q(r1.hi) * Iv.q(ex.hi)).hi)
    f = t1 + t2
    df = ue * (ph - G * u * dph) + ex * (r2 - r1 * u)
    return G, f, df


def g_box(ga, gb, u):
    """Enclosure of g(gam) = f_h(gam,u)^2 (gam+1)/gam over gam in [ga, gb], 0 < ga <= gb, where
    (retention_falsification.f_h)  f_h = gam (e^{-gam u} - e^{-u})/(1-gam) + gam e^{-gam u}/(gam+1)
                                     = gam u e^{-u} phi((1-gam)u) + gam e^{-gam u}/(gam+1).
    Upper bound = min(monotone-factor bound, mean-value form g(m) + g'([ga,gb]) (gam - m))."""
    ga, gb, u = mpq(ga), mpq(gb), mpq(u)
    ue = Iv.q(u) * Iv.q(-u).exp()
    G, f, df = _f_parts(ga, gb, u, ue)
    assert f.lo > 0
    glo = (Iv(f.lo, f.lo).sq() * (1 + 1 / gb)).lo
    ghi = (Iv(f.hi, f.hi).sq() * (1 + 1 / ga)).hi
    if ga < gb:
        m = (ga + gb) / 2
        _, fm, _ = _f_parts(m, m, u, ue)
        gm = fm.sq() * (1 + 1 / m)
        dg = 2 * f * df * (1 + 1 / G) - f.sq() / G.sq()
        mv = (gm + dg * Iv(dn(ga - m), up(gb - m))).hi
        ghi = min(ghi, mv)
    return glo, ghi


def certify_G(u, tol=mpq(1, 10 ** 30), max_boxes=200000):
    """Rigorous [G_lo, G_hi] for G(u) = sup_{gam>0} f_h(gam,u)^2 (gam+1)/gam (u > 0).
    Tails: for gam <= g0 < 1, f_h <= gam*c0 with c0 = (1-e^{-u})/(1-g0) + 1, so g <= g0(1+g0)c0^2;
    for gam >= G1 > 1, f_h <= G1/(G1-1) e^{-u} + e^{-G1 u}, so g <= (that)^2 (G1+1)/G1.
    Middle [g0, G1]: best-first branch and bound with g_box."""
    import heapq
    u = mpq(u)
    g0, G1 = mpq(1, 1000), mpq(1000)
    emu = Iv.q(-u).exp()
    c0 = (1 - emu) / (1 - g0) + 1
    tail0 = (c0.sq() * (g0 * (1 + g0))).hi
    tail1 = ((emu * (G1 / (G1 - 1)) + Iv.q(-G1 * u).exp()).sq() * ((G1 + 1) / G1)).hi
    glo = mpfr(0)
    lo, hi = g_box(g0, G1, u)
    heap = [(-mpq(hi), g0, G1)]
    nbox = 0
    while heap:
        nh, a, b = heapq.heappop(heap)
        if -nh - mpq(glo) <= tol or nbox >= max_boxes:
            heapq.heappush(heap, (nh, a, b))
            break
        m = (a + b) / 2 if b <= 2 * a else round_sig(math.sqrt(float(a) * float(b)), 6)
        assert a < m < b
        pl, _ = g_box(m, m, u)
        glo = max(glo, pl)
        for (x, y) in ((a, m), (m, b)):
            l2, h2 = g_box(x, y, u)
            glo = max(glo, l2)
            heapq.heappush(heap, (-mpq(h2), x, y))
            nbox += 1
    ghi = max(-heap[0][0], mpq(tail0), mpq(tail1))
    gmax = min(heap)[1]
    return dict(lo=glo, hi=up(ghi), boxes=nbox, tail_small=float(tail0), tail_large=float(tail1),
                argmax_approx=float(gmax))


def mp_independent(Kq, h, dps=80, want_j4=False):
    """Independent non-interval recomputation (mpmath lu_solve + expm) on the exact rates."""
    import mpmath as mp
    mp.mp.dps = dps
    Q = joint_generator_q(Kq)
    N, n = len(Q), len(Q) // 2
    Qm = mp.matrix([[mp.mpf(int(v.numerator)) / int(v.denominator) for v in row] for row in Q])
    A = Qm.T
    for j in range(N):
        A[N - 1, j] = 1
    rhs = mp.zeros(N, 1)
    rhs[N - 1] = 1
    p = mp.lu_solve(A, rhs)
    P = mp.expm(Qm * (mp.mpf(int(h.numerator)) / int(h.denominator)))
    rho = mp.e ** (-(mp.mpf(int(h.numerator)) / int(h.denominator)))
    D = mp.mpf(0)
    for z in range(n):
        pz = p[z] + p[n + z]
        ey = sum((1 if y == x else -1) * p[y * n + w] * P[y * n + w, x * n + z]
                 for y in range(2) for x in range(2) for w in range(n))
        D += (ey - rho * pz) ** 2 / pz
    if want_j4:
        J4 = mp.mpf(0)
        for z in range(n):
            a = sum(p[w] * P[w, x * n + z] for w in range(n) for x in range(2))
            c = sum(p[n + w] * P[n + w, x * n + z] for w in range(n) for x in range(2))
            J4 += (a - c) * mp.log(a / c) / 2
        return D / (1 - rho ** 2), J4
    return D / (1 - rho ** 2)


# ---------------------------------------------------------------- witness driver
def run_witness(rec, digits=12, B=None, src=None):
    import change_detection_search as cds
    h = q_of(repr(rec["h"]))
    B = q_of(repr(rec["B"] if B is None else B))
    Kq, rel = rationalize(rec["K"], rec["mode"], digits)
    Kq, r, c = fit_budget(Kq, h, B, digits)
    Kf = to_float(Kq)
    fs = cds.stats(Kf, float(h))
    fo = cds.stats(np.asarray(rec["K"], float), float(h))
    iv = r.pop("_iv")
    cross = {}
    for key in ("b", "D"):
        mid = (mpq(iv[key].lo) + mpq(iv[key].hi)) / 2
        cross[key] = dict(float_on_rational=fs[key], diff_float_minus_cert=float(mpq(fs[key]) - mid),
                          float_on_original=fo[key], record=rec[key])
    dmp = mp_independent(Kq, h)          # mpmath context is at 80 digits after this call
    for end in ("lo", "hi"):
        e = mpq(getattr(iv["D"], end))
        cross["D"][f"mp80_minus_cert_{end}"] = float(dmp - dmp.context.mpf(int(e.numerator)) / int(e.denominator))
    for key in ("Ch", "C0", "act"):
        cross[key] = dict(float_on_rational=fs[key], record=rec.get(key))
    pas = []
    for x in range(2):
        nc, z, am = cycle_affinities(Kq, x)
        pas.append(dict(x=x, n_cycles=nc, all_affinities_exactly_zero=z, max_abs_affinity_ub=am,
                        float_original_max_abs_affinity=float_max_affinity(rec["K"], x)))
    out = dict(src=src, mask=rec["mask"], mode=rec["mode"], n=rec["n"], h=rec["h"], B=float(B),
               digits=digits, max_rel_rounding=rel, budget_scale=q_str(c),
               certified=r, L_D=r["D"]["lo"], cross_check=cross, passivity=pas,
               K_rational=[[[q_str(v) for v in row] for row in Kx] for Kx in Kq])
    return out


def select_best(datadir, mode, n, h, B):
    best = None
    for f in ("phase1_summary.jsonl", "phase2_scaling.jsonl"):
        for i, l in enumerate(open(os.path.join(datadir, f))):
            r = json.loads(l)
            if (r.get("goal") == "budget" and r["mode"] == mode and r["n"] == n and r["h"] == h
                    and r["B"] == B and "K" in r and (best is None or r["D"] > best[0]["D"])):
                best = (r, f"{f}:{i}")
    return best


def _mp_minus(x, ivl):
    """(x - lo, x - hi) as floats for an mpmath value x and an interval; x inside <=> (>=0, <=0)."""
    return [float(x - x.context.mpf(int(mpq(e).numerator)) / int(mpq(e).denominator))
            for e in (ivl.lo, ivl.hi)]


def run_record2(rec, Gcache, digits=12, src=None):
    """Certify one record of the cap-free recheck (task cd: D and b <= B; task ret: R and b >= bmin)."""
    import change_detection_search as cds
    import retention_falsification as rf
    mode = "passive" if rec.get("passive_by_structure") else "driven"
    h = q_of(repr(rec["h"]))
    B = q_of(repr(rec["B"])) if rec["task"] == "cd" else None
    bmin = q_of(repr(rec["bmin"])) if rec["task"] == "ret" else None
    Kq, rel = rationalize(rec["K"], mode, digits)
    Kq, r, c = fit_budget(Kq, h, B, digits, bmin=bmin)
    iv = r.pop("_iv")
    Kf = to_float(Kq)
    pas = []
    for x in range(2):
        nc, z, am = cycle_affinities(Kq, x)
        pas.append(dict(x=x, n_cycles=nc, all_affinities_exactly_zero=z, max_abs_affinity_ub=am))
    out = dict(src=src, task=rec["task"], fam=rec["fam"], n=rec["n"], h=rec["h"],
               budget=("b<=%g" % float(B)) if B is not None else ("b>=%g" % float(bmin)),
               mode=mode, passive_exact=all(p_["all_affinities_exactly_zero"] for p_ in pas),
               max_abs_affinity=max(p_["max_abs_affinity_ub"] for p_ in pas), passivity=pas,
               digits=digits, max_rel_rounding=rel, budget_scale=q_str(c),
               budget_certified=r.get("b_le_B_certified", r.get("b_ge_bmin_certified")),
               b=r["b"], record_value=rec["value"], record_b=rec["b"], certified=r)
    if rec["task"] == "cd":
        val = iv["D"]
        fl = cds.stats(Kf, float(h))
        dmp = mp_independent(Kq, h)
        out["cross_check"] = dict(float_on_rational=fl["D"], float_b=fl["b"],
                                  mp80_minus_cert=_mp_minus(dmp, val))
    else:
        if h not in Gcache:
            Gcache[h] = certify_G(h)
        Gd = Gcache[h]
        Giv = Iv(Gd["lo"], Gd["hi"])
        val = iv["J4"] / (Giv * iv["b"])
        fl = rf.stats(Kf, float(h))
        Gf = rf.G(float(h))
        _, j4mp = mp_independent(Kq, h, want_j4=True)
        out["G"] = dict(lo=dec(Gd["lo"], "down", 25), hi=dec(Gd["hi"], "up", 25), boxes=Gd["boxes"],
                        argmax_approx=Gd["argmax_approx"], float_G=Gf)
        out["J4"] = r["J4"]
        out["cross_check"] = dict(float_on_rational=fl["J4"] / (Gf * fl["b"]), float_J4=fl["J4"],
                                  float_b=fl["b"], mp80_J4_minus_cert=_mp_minus(j4mp, iv["J4"]))
    out["value"] = val.out()
    out["cross_check"]["float_minus_cert_lo"] = float(mpq(out["cross_check"]["float_on_rational"]) - mpq(val.lo))
    out["K_rational"] = [[[q_str(v) for v in row] for row in Kx] for Kx in Kq]
    return out


def records(inpath, outpath):
    Gc, res = {}, []
    for i, l in enumerate(open(inpath)):
        rec = json.loads(l)
        w = run_record2(rec, Gc, src=f"{os.path.basename(inpath)}:{i}")
        res.append(w)
        print(f"{i:2d} {w['task']} h={w['h']} {w['budget']:6s} n={w['n']:2d} {w['fam']:13s} "
              f"passive={w['passive_exact']!s:5s} val=[{w['value']['lo'][:14]}, {w['value']['hi'][:14]}] "
              f"b=[{w['b']['lo'][:13]}, {w['b']['hi'][:13]}] ok={w['budget_certified']} "
              f"scale={float(q_of(w['budget_scale'])):.12f} rec={w['record_value']:.12f}", flush=True)
    meta = dict(model="r=theta=1 telegraph input; see certify_capacity.py docstring", prec_bits=PREC,
                R="R = J4/(G(h) b), J4 = (1/2) sum_z (a-c) log(a/c); G(h) enclosed by certify_G",
                note="Enclosures are for the rational rates K_rational listed.")
    json.dump(dict(meta=meta, records=res), open(outpath, "w"), indent=1)


def batch(datadir, outpath):
    cases = [(m, n, 0.5) for m in ("driven", "passive") for n in (3, 4, 5, 6, 8, 10, 12)]
    cases += [("driven", 12, 1.0), ("passive", 12, 1.0)]
    res = []
    for m, n, h in cases:
        rec, src = select_best(datadir, m, n, h, 10.0)
        w = run_witness(rec, src=src)
        res.append(w)
        c = w["certified"]
        print(f"{m:8s} n={n:2d} h={h} {w['mask']:9s} D in [{c['D']['lo'][:12]}, {c['D']['hi'][:12]}]"
              f" b in [{c['b']['lo'][:12]}, {c['b']['hi'][:12]}] b<=B:{c['b_le_B_certified']}"
              f" scale={float(q_of(w['budget_scale'])):.12f} wD={c['D']['width']:.1e}", flush=True)
    meta = dict(model="r=theta=1 telegraph input; see certify_capacity.py docstring",
                prec_bits=PREC, note="Enclosures are for the rational rates K_rational listed.")
    json.dump(dict(meta=meta, witnesses=res), open(outpath, "w"), indent=1)


# ---------------------------------------------------------------- self tests
def check():
    import mpmath as mp
    import change_detection_search as cds
    # 1. no device (n = 1): exp entries (1 +- e^{-h})/2 and D = 0 exactly
    K = [[[mpq(0)]], [[mpq(0)]]]
    h = mpq(7, 10)
    lo, hi, _ = expm_enclosure(joint_generator_q(K), h)
    e = Iv.q(-h).exp()
    same, diff = (1 + e) * HALF, (1 - e) * HALF
    tol = mpq(1, 10 ** 70)   # compare exactly (mpq), never in the 53-bit default context
    assert mpq(same.lo) - tol <= mpq(lo[0][0]) <= mpq(hi[0][0]) <= mpq(same.hi) + tol
    assert mpq(diff.lo) - tol <= mpq(lo[0][1]) <= mpq(hi[0][1]) <= mpq(diff.hi) + tol
    r = certify(K, h)
    D = r["_iv"]["D"]
    assert D.lo <= 0 <= D.hi and mpq(D.hi) < mpq(1, 10 ** 60), D.out()
    # 2. random rational driven 3-state device vs independent mpmath expm (90 digits)
    rng = np.random.default_rng(3)
    Kf = np.exp(rng.normal(0, 1.5, (2, 3, 3)))
    for x in range(2):
        np.fill_diagonal(Kf[x], 0)
    Kq, _ = rationalize(Kf, "driven", 12)
    h = mpq(1, 2)
    Q = joint_generator_q(Kq)
    lo, hi, _ = expm_enclosure(Q, h)
    mp.mp.dps = 90
    Qm = mp.matrix([[mp.mpf(int(v.numerator)) / int(v.denominator) for v in row] for row in Q])
    Em = mp.expm(Qm * mp.mpf(1) / 2)
    for i in range(6):
        for j in range(6):
            v = Em[i, j]
            assert mp.mpf(lo[i][j]) - mp.mpf(10) ** -70 <= v <= mp.mpf(hi[i][j]) + mp.mpf(10) ** -70
    r = certify(Kq, h)
    fs = cds.stats(to_float(Kq), 0.5)
    for k in ("b", "D"):
        iv = r["_iv"][k]
        assert float(iv.lo) - 1e-9 <= fs[k] <= float(iv.hi) + 1e-9, (k, fs[k], iv.out())
    # 3. passive rationalization gives exactly zero cycle affinities
    Kp, _ = rationalize(np.array(json.loads(json.dumps(_passive_example()))), "passive", 12)
    assert all(cycle_affinities(Kp, x)[1] for x in range(2))
    # 4. G(u): point enclosures of g = f_h^2 (g+1)/g contain a direct 60-digit evaluation of
    #    retention_falsification.f_h (incl. gam = 1), and the certified G brackets the float G
    import retention_falsification as rf
    mp.mp.dps = 60
    tomp = lambda v: mp.mpf(int(mpq(v).numerator)) / int(mpq(v).denominator)
    for u in (mpq(1, 2), mpq(1)):
        um = tomp(u)
        for gam in (mpq(1, 3), mpq(1), mpq(1001, 1000), mpq(7, 2), mpq(50)):
            gm = tomp(gam)
            f = (gm * um * mp.exp(-gm * um) if gam == 1 else
                 gm * (mp.exp(-gm * um) - mp.exp(-um)) / (1 - gm)) + gm * mp.exp(-gm * um) / (gm + 1)
            v = f ** 2 * (gm + 1) / gm
            lo_, hi_ = g_box(gam, gam, u)
            assert tomp(lo_) - mp.mpf(10) ** -50 <= v <= tomp(hi_) + mp.mpf(10) ** -50, (u, gam)
        G = certify_G(u, tol=mpq(1, 10 ** 12))
        assert float(G["lo"]) - 1e-12 <= rf.G(float(u)) <= float(G["hi"]) + 1e-12
    print("checks passed")


def _passive_example():
    rng = np.random.default_rng(5)
    n = 4
    K = np.zeros((2, n, n))
    for x in range(2):
        E = rng.normal(0, 2, n)
        for i in range(n):
            for j in range(i + 1, n):
                bar = rng.normal(0, 1)
                K[x, i, j] = math.exp((E[i] - E[j]) / 2 - bar)
                K[x, j, i] = math.exp((E[j] - E[i]) / 2 - bar)
    return K.tolist()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["check", "record", "rates", "batch", "records", "G"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--B", type=str, default=None)
    ap.add_argument("--digits", type=int, default=12)
    ap.add_argument("--out", type=str, default=None)
    a = ap.parse_args()
    if a.mode == "check":
        check()
    elif a.mode == "record":
        f, line = a.args[0], int(a.args[1])
        rec = json.loads(open(f).readlines()[line])
        w = run_witness(rec, a.digits, None if a.B is None else float(a.B), src=f"{f}:{line}")
        s = json.dumps(w, indent=1)
        open(a.out, "w").write(s) if a.out else print(s)
    elif a.mode == "rates":
        K = [[[q_of(v) for v in row] for row in Kx] for Kx in json.load(open(a.args[0]))]
        r = certify(K, q_of(a.args[1]), None if a.B is None else q_of(a.B))
        r.pop("_iv")
        print(json.dumps(r, indent=1))
    elif a.mode == "records":
        records(a.args[0], a.args[1])
    elif a.mode == "G":
        G = certify_G(q_of(a.args[0]))
        print(json.dumps(dict(G, lo=dec(G["lo"], "down", 30), hi=dec(G["hi"], "up", 30)), indent=1))
    else:
        batch(a.args[0], a.args[1])


if __name__ == "__main__":
    main()
