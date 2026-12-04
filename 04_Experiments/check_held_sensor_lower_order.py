"""Reproduce the three-state lower-order limit in the RO manuscript.
Exact stationary solve; decimal display only. These are consistency checks, not the proof.
Run: python 04_Experiments/check_held_sensor_lower_order.py (SymPy).
"""
import sympy as S

r, u, d, a = map(S.Rational, (1, 7, 3, "1/100"))
for eta in (S.Rational(1), S.Rational(3, 5)):
    for f in (S.Rational(1, 10**4), S.Rational(1, 10**7), S.Rational(1, 10**10)):
        states = [(y,z,i) for y in (-1,1) for z in (-1,1) for i in range(3)]
        N = len(states)
        ix = {s:j for j,s in enumerate(states)}
        Q = S.zeros(N)
        eps = a*f
        edges = {1:[(0,1,u),(1,2,d)], -1:[(2,0,u),(1,0,d)]}
        for k,(y,z,i) in enumerate(states):
            Q[k,ix[-y,z,i]] = r/2
            Q[k,ix[y,-z,i]] = f*(1-eta*y*z)/2
            for j,l,v in edges[z]:
                if i == j:
                    Q[k,ix[y,z,l]] = v
                if i == l:
                    Q[k,ix[y,z,j]] = eps*v
            Q[k,k] = -sum(Q[k,j] for j in range(N))
        M = Q.T
        M[-1,:] = S.ones(1,N)
        p = M.inv()*S.Matrix([0]*(N-1)+[1])
        assert Q.T*p == S.zeros(N,1)
        assert sum(p) == 1 and min(p) > 0
        A = lambda z,i: sum(p[ix[y,z,i]] for y in (-1,1))
        c1 = sum(y*p[ix[y,z,1]] for y in (-1,1) for z in (-1,1))
        p1 = A(1,1)+A(-1,1)
        current = sum(v*(A(z,j)-eps*A(z,l)) for z in (-1,1) for j,l,v in edges[z])
        expected = (1/(4*d)+a, eta*u/(4*(r+u)*(r+d)), S.Rational(3,4))
        actual = (p1/f,c1/f,current/f)
        assert all(abs(v-w) <= 10*f for v,w in zip(actual,expected))
        print(eta, f, [float(v) for v in actual], "limits", [float(v) for v in expected])
