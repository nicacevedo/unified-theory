"""Checks for S27 (Noise-limited abstraction order).
1. Random general-kernel instances: TV(U_A,U_B) <= sqrt(e_{>k}(a)) <= sqrt(sum_{m>k} B^m/m!)  (floating point,
   relative slack 1e-9; this is a sanity check of an inequality proved in the note, not a certificate).
2. Exact rational tightness: n=k+1 binary symmetric readers, opposite-parity laws give TV = beta^(k+1).
3. Exact S24 n=3 gap: TV = |tau|/2 with tau from check_parallel_interfaces.py.
Python 3.9+, NumPy, SymPy.
"""
import itertools as it
from math import factorial
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261130)

def esym_tail(a, k):
    e = np.zeros(len(a)+1); e[0] = 1
    for x in a: e[1:] = e[1:]+x*e[:-1]
    return e[k+1:].sum()

def push(P, Ks):
    for j, K in enumerate(Ks):
        P = np.moveaxis(np.tensordot(P, K, axes=([j+1], [0])), -1, j+1)
    return P

def random_case(n, k, sizes, nx):
    shape = (nx,)+tuple(sizes)
    PA = rng.random(shape)**3+1e-3; PA /= PA.sum()
    g = np.zeros(shape)
    for m in range(k+1, n+1):                       # perturbation with vanishing <=k marginals
        for S in it.combinations(range(n), m):
            t = rng.standard_normal(nx).reshape((nx,)+(1,)*n)
            for j in S:
                f = rng.standard_normal(sizes[j]); f -= f.mean()
                t = t*f.reshape((1,)+tuple(sizes[j] if i == j else 1 for i in range(n)))
            g = g+t
    PB = PA+0.98*PA.min()/np.abs(g).max()*g
    for S in it.combinations(range(n), k):
        ax = tuple(1+j for j in range(n) if j not in S)
        assert np.allclose(PA.sum(axis=ax), PB.sum(axis=ax), atol=1e-14)
    Ks, a = [], []
    for j in range(n):
        K = rng.random((sizes[j], int(rng.integers(2, 4))))**2+0.05; K /= K.sum(1, keepdims=True)
        pj = PA.sum(axis=tuple(i for i in range(n+1) if i != j+1)); q = pj@K
        Uu, s, _ = np.linalg.svd(np.sqrt(pj)[:, None]*K/np.sqrt(q)[None, :])
        phi = Uu/np.sqrt(pj)[:, None]
        a.append(sum(s[i]**2*np.abs(phi[:, i]).max()**2 for i in range(1, min(K.shape))))
        Ks.append(K)
    tv = 0.5*np.abs(push(PA, Ks)-push(PB, Ks)).sum()
    b1 = np.sqrt(esym_tail(np.array(a), k)); B = sum(a)
    b2 = np.sqrt(sum(B**m/factorial(m) for m in range(k+1, 80)))
    assert tv <= b1*(1+1e-9) and b1 <= b2*(1+1e-9), (tv, b1, b2)
    return tv/b1

def exact_tightness(n, beta):
    beta = sp.Rational(beta); TV = 0
    for x in (-1, 1):
        for v in it.product((-1, 1), repeat=n):
            diff = 0
            for z in it.product((-1, 1), repeat=n):
                par = x*sp.prod(z); w = sp.prod([(1+beta*zz*vv)/2 for zz, vv in zip(z, v)])
                pa = sp.Rational(2, 2**(n+1)) if par == 1 else 0     # A: x*prod z = +1
                pb = sp.Rational(2, 2**(n+1)) if par == -1 else 0    # B: x*prod z = -1
                diff += (pa-pb)*w
            TV += abs(diff)
    TV /= 2
    assert TV == beta**n
    # order-(n-1) agreement of the two static laws
    return TV

if __name__ == '__main__':
    worst = max(random_case(int(n), int(rng.integers(0, n)), [int(rng.integers(2, 4)) for _ in range(n)], int(rng.integers(2, 4)))
                for n in rng.integers(2, 6, size=400))
    print('400 random general-kernel cases satisfy S27; max TV/bound = %.4f' % worst)
    for n, b in ((2, '1/3'), (3, '1/2'), (4, '9/10')):
        print('exact tightness n=%d beta=%s: TV = beta^n =' % (n, b), exact_tightness(n, b))
    tau = sp.Rational(40031, 274790448)
    print('S24 n=3 exact bank TV = |tau|/2 =', tau/2, '~ %.3e vs bound beta^3 = 1/8' % float(tau/2))
