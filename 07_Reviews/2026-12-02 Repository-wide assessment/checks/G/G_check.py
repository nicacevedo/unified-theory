"""Referee G independent checks of 'Stationary power coupling frontier and finite speed price'.
Written from the note's statements, not from check_stationary_efficiency.py."""
import numpy as np, mpmath as mp
from scipy.optimize import minimize
from scipy.linalg import expm, null_space
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve, expm_multiply
rng = np.random.default_rng(7)
f = lambda a: a*np.arctanh(a)

def stat(Q):
    v = null_space(Q.T)[:, 0]; return v/v.sum()

def ep(Q, p):
    s = 0.
    for i in range(len(p)):
        for j in range(i+1, len(p)):
            if Q[i, j] > 0:
                F, R = p[i]*Q[i, j], p[j]*Q[j, i]; s += (F-R)*np.log(F/R)
    return s

def Dmin_generic(P0, P1, J, t):
    """min hidden input EP excess for fine TV t, by generic SLSQP over a_z (no water-filling)."""
    s = (P0+P1)/2; m = np.abs((P0-P1)/(P0+P1))
    obj = lambda a: 4*J*np.sum(s*(f(np.clip(a, 0, 1-1e-12))-f(m)))
    cons = [{'type': 'eq', 'fun': lambda a: s@a-t}]
    best = np.inf
    for _ in range(5):
        a0 = np.clip(m+rng.random(len(m))*0.3, m, 0.999)
        r = minimize(obj, a0, bounds=[(mi, 0.999999) for mi in m], constraints=cons, method='SLSQP', options={'ftol': 1e-14, 'maxiter': 500})
        if r.success: best = min(best, r.fun)
    return best

# ---------- 1. A5 driven target rebuilt from fluxes ----------
p0 = np.array([1/2, 1/3, 1/6]); p1 = p0[::-1].copy()
rho0 = np.array([7/12, 1/3, 1/12]); rho1 = rho0[::-1].copy()
g = np.zeros((2, 3, 3))
for x, rho in enumerate([rho0, rho1]):
    for i in range(3):
        for j in range(3):
            if i != j: g[x, i, j] = 4*rho[j]
for i in range(3):  # add cycle flux J=1/12 on 0->1->2->0 at x=0
    j = (i+1) % 3; g[0, i, j] += (1/12)/p0[i]; g[0, j, i] -= (1/12)/p0[j]
G = np.zeros((6, 6))
for x in range(2):
    G[3*x:3*x+3, 3*x:3*x+3] = g[x]
    for z in range(3): G[3*x+z, 3*(1-x)+z] = 1.
G -= np.diag(G.sum(1)); U = stat(G)
assert np.allclose(U, np.r_[p0, p1]/2)
w = ep(G, U); J = 0.5; t0 = 0.5*np.abs(p0-p1).sum()
print('A5: w=%.13f J=%.2f t0=%.6f Bcrit=%.10f' % (w, J, t0, w/(J*t0)))
mp.mp.dps = 40
s = (p0+p1)/2; mz = np.abs((p0-p1)/(p0+p1))
def bis(F, a, b, n=110):
    fa = F(a)
    for _ in range(n):
        m = (a+b)/2; fm = F(m)
        if (fm > 0) == (fa > 0): a, fa = m, fm
        else: b = m
    return (a+b)/2
def gss(F, a, b, n=160):
    gr = (mp.sqrt(5)-1)/2
    for _ in range(n):
        c = b-gr*(b-a); d = a+gr*(b-a)
        if F(c) < F(d): b = d
        else: a = c
    return (a+b)/2
def Dwf(t):  # water filling, mpmath
    lam = bis(lambda L: sum(mp.mpf(si)*max(mp.mpf(mi), L) for si, mi in zip(s, mz))-t, mp.mpf(0), mp.mpf(1)) if t > t0 else 0
    return 4*J*sum(mp.mpf(si)*(max(mp.mpf(mi), lam)*mp.atanh(max(mp.mpf(mi), lam))-mp.mpf(mi)*mp.atanh(mp.mpf(mi))) for si, mi in zip(s, mz))
for t in [0.36, 0.42, 0.5, 0.6]:
    print('  D(t) waterfill %.10f generic %.10f' % (float(Dwf(t)), Dmin_generic(p0, p1, J, t)))
ratio = lambda t: (w+Dwf(t))/(J*t)
tB = gss(ratio, mp.mpf(t0)+mp.mpf(10)**-25, mp.mpf('0.99'))
print('  Bmin=%.10f at t=%.6f' % (float(ratio(tB)), float(tB)))
for B in [4.148616504398533, 4.351695633984477, 4.973366438839402]:
    ts_ = bis(lambda t: w+Dwf(t)-B*J*t, mp.mpf(t0)+mp.mpf(10)**-25, tB)
    print('  B=%.6f t*=%.8f W_rel=%.8f' % (B, float(ts_), float(w+Dwf(ts_))))
# uninformative
h = lambda t: w/(J*t)+4*mp.atanh(t)
tu = gss(h, mp.mpf('1e-6'), mp.mpf('0.99'))
print('  uninformative Bmin=%.10f' % float(h(tu)))
for B in [6, 10, 20]:
    tt = bis(lambda t: w+4*J*t*mp.atanh(t)-B*J*t, mp.mpf('1e-12'), tu)
    print('  B=%d W_rel=%.8f  asympt w+4w^2/(J B^2)=%.6f' % (B, float(B*J*tt), w+4*w**2/(J*B**2)))

# ---------- 2. random passive candidates: converse D2-D3 and finite D6 balance inequality ----------
worst = [np.inf, np.inf, np.inf]
for trial in range(400):
    nz = rng.integers(2, 4); sizes = rng.integers(1, 4, nz); blocks = np.repeat(np.arange(nz), sizes); nh = len(blocks)
    q01, q10 = rng.uniform(.3, 3, 2); e = rng.normal(0, 1.5, (2, nh))
    Q = np.zeros((2*nh, 2*nh))
    bar = rng.exponential(1, (nh, nh)); mk = rng.random((nh, nh)) < .7; mk = mk | mk.T; bar = (bar+bar.T)*mk; np.fill_diagonal(bar, 0)
    for x in range(2):
        for i in range(nh):
            for j in range(nh):
                if bar[i, j] > 0: Q[x*nh+i, x*nh+j] = bar[i, j]*np.exp(-(e[x, j]-e[x, i])/2)
        for i in range(nh): Q[x*nh+i, (1-x)*nh+i] = q01 if x == 0 else q10
    Q -= np.diag(Q.sum(1))
    # ensure irreducible clamped: add small symmetric chain
    for x in range(2):
        for i in range(nh-1):
            for (a, b) in [(i, i+1), (i+1, i)]:
                Q[x*nh+a, x*nh+b] += 0.05*np.exp(-(e[x, b]-e[x, a])/2)
    np.fill_diagonal(Q, 0); Q -= np.diag(Q.sum(1))
    p = stat(Q); R = p.reshape(2, nh); pi = R.sum(1); Jf = pi[0]*q01; R = R/pi[:, None]
    W = Jf*np.sum((R[0]-R[1])*(e[1]-e[0])); Bspan = np.ptp(e[1]-e[0]); t = 0.5*np.abs(R[0]-R[1]).sum()
    EP = ep(Q, p)
    assert abs(W-EP) < 1e-9*(1+EP), (W, EP)  # passive: work = total EP
    assert W <= Bspan*Jf*t+1e-12
    # coarse
    Pc = np.array([[R[x][blocks == z].sum() for z in range(nz)] for x in range(2)])
    Uc = (pi[:, None]*Pc).ravel()
    F = np.zeros((2*nz, 2*nz))
    for a in range(2*nh):
        for b in range(2*nh):
            ca = (a//nh)*nz+blocks[a % nh]; cb = (b//nh)*nz+blocks[b % nh]
            if a != b and ca != cb: F[ca, cb] += p[a]*Q[a, b]
    wc = sum((F[i, j]-F[j, i])*np.log(F[i, j]/F[j, i]) for i in range(2*nz) for j in range(i+1, 2*nz) if F[i, j] > 0)
    t0c = 0.5*np.abs(Pc[0]-Pc[1]).sum()
    sP = (Pc[0]+Pc[1])/2; mP = np.abs((Pc[0]-Pc[1])/(Pc[0]+Pc[1]))
    if t > t0c+1e-9:
        lo, hi = 0., 1.
        for _ in range(200):
            mid = (lo+hi)/2
            if sP@np.maximum(mP, mid) < t: lo = mid
            else: hi = mid
        a_ = np.maximum(mP, hi); Dt = 4*Jf*np.sum(sP*(f(a_)-f(mP)))
    else: Dt = 0.
    worst[0] = min(worst[0], W-(wc+Dt))
    # finite D6 balance inequality at x=0 blocks
    rhs = 0.
    for z in range(nz):
        idx = np.where(blocks == z)[0]; Ucz = pi[0]*Pc[0, z]; pz = p[idx]
        for b in range(2*nz):
            if b == z: continue
            tgt = [j for j in range(2*nh) if (j//nh)*nz+blocks[j % nh] == b]
            if b >= nz and b-nz == z: continue  # input edge, not device
            r = np.array([Q[i, tgt].sum() for i in idx])
            sr = np.array([sum(p[j]*Q[j, i] for j in tgt)/p[i] for i in idx])
            ra, sa = (pz*r).sum()/pz.sum(), (pz*sr).sum()/pz.sum()
            rhs += Ucz*((pz/pz.sum())@np.abs(r-ra)+(pz/pz.sum())@np.abs(sr-sa))
        net = np.array([sum(p[j]*Q[j, i]-p[i]*Q[i, j] for j in idx if j != i) for i in idx])
        rhs += np.abs(net).sum()
    lhs = 2*Jf*(t-t0c)
    worst[1] = min(worst[1], rhs-lhs)
    # triple moment: P(b,c,b) at small lag vs U_c E[r s]
print('random passive chains: min[W-(w_c+D(t))]=%.3e  min[D6 balance slack]=%.3e (both must be >=0)' % (worst[0], worst[1]))

# triple-moment check on one random chain
n = 5; Qr = rng.exponential(1, (n, n)); np.fill_diagonal(Qr, 0); Qr -= np.diag(Qr.sum(1)); pr = stat(Qr)
blk = np.array([0, 0, 1, 1, 1]); c, b = 0, 1; ic = blk == c; ib = blk == b
rr = Qr[np.ix_(ic, ib)].sum(1); ss = (pr[ib]@Qr[np.ix_(ib, ic)])/pr[ic]
for tt in [1e-2, 1e-3]:
    E = expm(Qr*tt); Pb = np.zeros(n); Pb[ib] = 1
    trip = sum(pr[j]*E[j, i]*(E[i]@Pb) for j in np.where(ib)[0] for i in np.where(ic)[0])
    print('  triple/t^2=%.6f  U_c E[r s]=%.6f' % (trip/tt**2, (pr[ic]*rr*ss).sum()))

# ---------- 3. independent D4 lift on a new small target ----------
q = 1.0; g2 = {0: np.array([[0, 2.], [1., 0]]), 1: np.array([[0, 1.], [3., 0]])}
G2 = np.zeros((4, 4))
for x in range(2):
    G2[2*x:2*x+2, 2*x:2*x+2] = g2[x]
    for z in range(2): G2[2*x+z, 2*(1-x)+z] = q
G2 -= np.diag(G2.sum(1)); U2 = stat(G2); w2 = ep(G2, U2)
P2 = U2.reshape(2, 2)/U2.reshape(2, 2).sum(1)[:, None]; J2 = 0.5*q; t02 = 0.5*np.abs(P2[0]-P2[1]).sum()
ecoarse = np.array([[0, 0], np.sign(P2[0]-P2[1])/2]); c2 = J2*t02; b0 = w2/c2
print('lift target: w=%.6f t0=%.6f Bcrit=%.6f K0=%.1f' % (w2, t02, w2/(J2*t02), max(g2[0].sum(1).max(), g2[1].sum(1).max())))
tau = 0.5; target_pair = np.diag(U2)@expm(tau*G2)
def lift(eta, delta, L, Rl=0.1):
    lev = np.arange(-L, L+1); M = len(lev); N = 4*M
    idx = lambda x, z, l: (2*x+z)*M+l
    bn = np.where(lev < 0, b0-eta, b0+eta)
    En = lambda x, z, l: -delta*lev[l]+bn[l]*ecoarse[x, z]
    Q = lil_matrix((N, N))
    for x in range(2):
        for z in range(2):
            for l in range(M):
                Q[idx(x, z, l), idx(1-x, z, l)] = q
                if l+1 < M:
                    Q[idx(x, z, l), idx(x, z, l+1)] = Rl
                    Q[idx(x, z, l+1), idx(x, z, l)] = Rl*np.exp(En(x, z, l+1)-En(x, z, l))
        i, j = 0, 1; fr, rv = g2[x][0, 1], g2[x][1, 0]
        for l in range(M):
            a = np.log(fr/rv)+bn[l]*(ecoarse[x, j]-ecoarse[x, i])
            k = int(np.floor(a/delta)); a0, a1 = k*delta, (k+1)*delta
            th = (np.exp(a1)-np.exp(a))/(np.exp(a1)-np.exp(a0))
            for sh, wt in [(k, th), (k+1, 1-th)]:
                if wt <= 0 or not (0 <= l+sh < M): continue
                fw = fr*wt*np.exp(sh*delta-a)
                Q[idx(x, i, l), idx(x, j, l+sh)] += fw
                Q[idx(x, j, l+sh), idx(x, i, l)] += fw*np.exp(En(x, j, l+sh)-En(x, i, l))
    Q = csr_matrix(Q); Q = Q-csr_matrix((np.asarray(Q.sum(1)).ravel(), (range(N), range(N))), shape=(N, N))
    A = Q.T.tolil(); A[0, :] = 1.; rhs = np.zeros(N); rhs[0] = 1.
    pst = spsolve(A.tocsr(), rhs); pst = np.maximum(pst, 0); pst /= pst.sum()
    vis = np.repeat(np.arange(4), M)
    # LDB check on device edges
    Qc = Q.tocoo(); err = 0
    for a_, b_, v in zip(Qc.row, Qc.col, Qc.data):
        if a_ != b_ and vis[a_]//2 == vis[b_]//2:
            x = vis[a_]//2
            Ea = -delta*lev[a_ % M]+bn[a_ % M]*ecoarse[x, vis[a_] % 2]; Eb = -delta*lev[b_ % M]+bn[b_ % M]*ecoarse[x, vis[b_] % 2]
            err = max(err, abs(np.log(v/Q[b_, a_])-(Ea-Eb)))
    work = sum(pst[idx(x, z, l)]*q*bn[l]*(ecoarse[1-x, z]-ecoarse[x, z]) for x in range(2) for z in range(2) for l in range(M))
    span = np.ptp([bn[l]*(ecoarse[1, z]-ecoarse[0, z]) for z in range(2) for l in range(M)])
    pair = np.zeros((4, 4))
    for yp in range(4):
        v = (vis == yp).astype(float); ev = expm_multiply(Q*tau, v)
        for y in range(4): pair[y, yp] = pst[vis == y]@ev[vis == y]
    tvpair = 0.5*np.abs(pair-target_pair).sum()
    exitc = max(-Q.diagonal()-q)
    return N, span, work, tvpair, exitc, err, pst.reshape(4, M)[:, :3].sum()+pst.reshape(4, M)[:, -3:].sum()
print(' eta delta L | states span work(w=%.5f) lagTV exitcap LDBerr boundarymass' % w2)
for eta, delta, L in [(1, .5, 150), (.5, .25, 400), (.25, .125, 1200), (.125, .08, 2500)]:
    print(' ', eta, delta, L, '|', *['%.6g' % v for v in lift(eta, delta, L)])

# ---------- 4. finite-speed: D5 augmented target, internal reset cap ----------
# strongly lumpable augmented target: fine labels with t>t0, reset rate gamma; min internal EP vs rate cap
tt = t02+0.15; sP = (P2[0]+P2[1])/2; mP = (P2[0]-P2[1])/(P2[0]+P2[1])
lo, hi = 0., 1.
for _ in range(200):
    mid = (lo+hi)/2
    if sP@np.maximum(np.abs(mP), mid) < tt: lo = mid
    else: hi = mid
aa = np.maximum(np.abs(mP), hi)
wts = np.column_stack(((1+mP/aa)/2, (1-mP/aa)/2)); sn = sP[:, None]*wts
fine = np.stack([sn*(1+np.column_stack((aa, -aa))), sn*(1-np.column_stack((aa, -aa)))])
r = fine/P2[:, :, None]
for gam in [3, 10, 30, 100, 300]:
    Qa = np.zeros((8, 8)); ix = lambda x, z, k: 4*x+2*z+k
    for x in range(2):
        for z in range(2):
            Ux = U2[2*x+z]; Uy = U2[2*(1-x)+z]
            rho = r[x, z]-(q*Uy*(r[1-x, z]-r[x, z]))/(gam*Ux)
            assert rho.min() > 0
            for k in range(2):
                Qa[ix(x, z, k), ix(1-x, z, k)] = q; Qa[ix(x, z, k), ix(x, z, 1-k)] = gam*rho[1-k]
                Qa[ix(x, z, k), ix(x, 1-z, 0)] = g2[x][z, 1-z]*r[x, 1-z, 0]; Qa[ix(x, z, k), ix(x, 1-z, 1)] = g2[x][z, 1-z]*r[x, 1-z, 1]
    Qa -= np.diag(Qa.sum(1)); pa = stat(Qa); assert np.allclose(pa, (U2.reshape(2, 2)[:, :, None]*r).ravel(), atol=1e-10)
    EPa = ep(Qa, pa); Dt = J2*np.sum((fine[0]-fine[1])*np.log(fine[0]/fine[1]))-J2*np.sum((P2[0]-P2[1])*np.log(P2[0]/P2[1]))
    dint = EPa-w2-Dt
    Kint = max(gam*rho.max() for rho in [r[x, z] for x in range(2) for z in range(2)])
    # D6 non-asymptotic (strongly lumpable => C_K term vanishes): 2J(t-t0)<=||int||_1<=sqrt(2*A_int*d)
    print('  gamma=%4d internal EP d=%.6f  d*gamma=%.4f  2J(t-t0)=%.4f  sqrt(2*Kint*d)=%.4f' % (gam, dint, dint*gam, 2*J2*(tt-t02), np.sqrt(2*Kint*dint)))
