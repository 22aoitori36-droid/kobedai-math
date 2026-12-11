# Verification for group "seq" (p5, seq-01..13, alg-01..03, exp-01..04)
from fractions import Fraction as F
from math import gcd, log10, log2, isqrt
import random, itertools
import sympy as sp

N = 60

# ---------- p5 ----------
a = {1: 1}
for n in range(1, N): a[n+1] = 3*a[n] + 2**n
for n in range(1, N):
    b = F(a[n], 2**n); b1 = F(a[n+1], 2**(n+1))
    assert b1 == F(3, 2)*b + F(1, 2)
    assert a[n] == 3**n - 2**n
    assert (a[n] % 5 == 0) == (n % 2 == 0)
print("p5 ok")

# ---------- seq-01 ----------
an = lambda n: 3*n + 2
assert an(3) == 11 and an(8) == 26
S = lambda n: sum(an(k) for k in range(1, n+1))
for n in range(1, N): assert S(n) == F(n*(3*n+7), 2)
assert S(17) == 493 and S(18) == 549
assert min(n for n in range(1, 100) if S(n) > 500) == 18
for n in range(1, N):
    assert sum(an(k)*2**k for k in range(1, n+1)) == (3*n-1)*2**(n+1) + 2
print("seq-01 ok")

# ---------- seq-02 ----------
groups = []; x = 1
for k in range(1, 60):
    groups.append(list(range(x, x + 2*k - 1))); x += 2*k - 1
for k in range(1, 60):
    g = groups[k-1]
    assert g[0] == (k-1)**2 + 1 and g[-1] == k**2
    assert sum(g) == (2*k-1)*(k*k-k+1)
for k, g in enumerate(groups, 1):
    if 2000 in g: assert (k, g.index(2000)+1) == (45, 64)
assert min(k for k in range(1, 60) if sum(groups[k-1]) > 10000) == 18
assert sum(groups[16]) == 9009 and sum(groups[17]) == 10745
print("seq-02 ok")

# ---------- seq-03 ----------
a = {1: 1}
for n in range(1, N): a[n+1] = a[n] + 3**(n-1)
assert [a[i] for i in range(1, 6)] == [1, 2, 5, 14, 41]
for n in range(1, N):
    assert a[n] == F(3**(n-1) + 1, 2)
    assert sum(a[k] for k in range(1, n+1)) == F(3**n + 2*n - 1, 4)
print("seq-03 ok")

# ---------- seq-04 ----------
a = {1: 3}
for n in range(1, N): a[n+1] = 3*a[n] - 4
for n in range(1, N):
    assert a[n] == 3**(n-1) + 2
    assert sum(a[k] for k in range(1, n+1)) == F(3**n - 1, 2) + 2*n
Sn = lambda n: sum(a[k] for k in range(1, n+1))
assert Sn(9) == 9859 and Sn(10) == 29544
assert min(n for n in range(1, N) if Sn(n) > 10000) == 10
print("seq-04 ok")

# ---------- seq-05 ----------
a = {1: 1}
for n in range(1, N): a[n+1] = 2*a[n] - n + 2
b = {n: a[n+1] - a[n] for n in range(1, N-1)}
for n in range(1, N-2): assert b[n+1] == 2*b[n] - 1
for n in range(1, N-1): assert b[n] == 2**(n-1) + 1
for n in range(1, N):
    assert a[n] == 2**(n-1) + n - 1
    assert sum(a[k] for k in range(1, n+1)) == 2**n - 1 + F(n*(n-1), 2)
Sn = lambda n: sum(a[k] for k in range(1, n+1))
assert Sn(9) == 547 and Sn(10) == 1068
assert min(n for n in range(1, N) if Sn(n) > 1000) == 10
print("seq-05 ok")

# ---------- seq-06 ----------
a = {1: 4}
for n in range(1, N): a[n+1] = 2*a[n] + 3**n
for n in range(1, N-1):
    b = F(a[n], 2**n); b1 = F(a[n+1], 2**(n+1))
    assert b1 - b == F(3**n, 2**(n+1))
    assert a[n] == 3**n + 2**(n-1)
    assert sum(a[k] for k in range(1, n+1)) == F(3**(n+1) - 3, 2) + 2**n - 1
    c = F(a[n], 3**n); c1 = F(a[n+1], 3**(n+1))
    assert c1 == F(2, 3)*c + F(1, 3)
print("seq-06 ok")

# ---------- seq-07 : S_n = 2a_n - 3n ----------
a = {1: 3}
for n in range(1, N): a[n+1] = 2*a[n] + 3
for n in range(1, N):
    Sn_ = sum(a[k] for k in range(1, n+1))
    assert Sn_ == 2*a[n] - 3*n
    assert a[n] == 3*2**n - 3
    assert sum(k*a[k] for k in range(1, n+1)) == 3*((n-1)*2**(n+1) + 2) - F(3*n*(n+1), 2)
    assert 3*((n-1)*2**(n+1) + 2) - F(3*n*(n+1), 2) == 3*(n-1)*2**(n+1) + 6 - F(3*n*(n+1), 2)
print("seq-07 ok")

# ---------- seq-08 ----------
a = {1: F(1)}
for n in range(1, 40): a[n+1] = a[n] / (2 + 3*a[n])
for n in range(1, 40):
    assert 1/a[n] + 3 == 2**(n+1)
    assert a[n] == F(1, 2**(n+1) - 3)
assert min(n for n in range(1, 40) if a[n] < F(1, 1000)) == 9
assert a[8] == F(1, 509) and a[9] == F(1, 1021)
print("seq-08 ok")

# ---------- seq-09 ----------
a = {1: 1, 2: 4}
for n in range(1, N): a[n+2] = 5*a[n+1] - 6*a[n]
for n in range(1, N):
    assert a[n+1] - 2*a[n] == 2*3**(n-1)
    assert a[n+1] - 3*a[n] == 2**(n-1)
    assert a[n] == 2*3**(n-1) - 2**(n-1)
    assert sum(a[k] for k in range(1, n+1)) == 3**n - 2**n
print("seq-09 ok")

# ---------- seq-10 ----------
a = {1: F(1, 2)}
for n in range(1, 300): a[n+1] = 1/(2 - a[n])
assert (a[2], a[3], a[4]) == (F(2, 3), F(3, 4), F(4, 5))
for n in range(1, 300): assert a[n] == F(n, n+1)
s = F(0)
for n in range(1, 300):
    s += (1 - a[n])**2
    assert s < a[n]
# induction step inequality used: 1/(m+1)^2 < 1/m - 1/(m+1)
for m in range(1, 1000): assert F(1, (m+1)**2) < F(1, m) - F(1, m+1)
print("seq-10 ok")

# ---------- seq-11 ----------
t = sp.symbols('t')
f = lambda x: sp.simplify(1 - 1/x)
a2 = f(t); a3 = f(a2); a4 = f(a3)
assert sp.simplify(a2 - (t-1)/t) == 0 and sp.simplify(a3 + 1/(t-1)) == 0 and sp.simplify(a4 - t) == 0
assert sp.simplify(t*a2*a3 + 1) == 0
a = {1: F(2)}
for n in range(1, 200): a[n+1] = 1 - 1/a[n]
assert (a[2], a[3], a[4]) == (F(1, 2), F(-1), F(2))
assert sum(a[k] for k in range(1, 101)) == F(103, 2)
p = F(1)
for k in range(1, 101): p *= a[k]
assert p == -2
print("seq-11 ok")

# ---------- seq-12 ----------
a = {1: 1, 2: 3}
for n in range(1, 3000): a[n+2] = a[n+1] + a[n]
for n in range(1, 3000):
    assert (a[n] % 2 == 0) == (n % 3 == 0)
    assert (a[n] % 4 == 0) == (n % 6 == 3)
    assert a[n] % 4 == [2, 1, 3, 0, 3, 3][n % 6]
    assert gcd(a[n], a[n+1]) == 1
print("seq-12 ok")

# ---------- seq-13 ----------
a = {1: 1}; b = {1: 1}
for n in range(1, 40): a[n+1] = a[n] + 2*b[n]; b[n+1] = a[n] + b[n]
assert (a[2], b[2], a[3], b[3]) == (3, 2, 7, 5)
r2 = sp.sqrt(2)
for n in range(1, 40):
    assert a[n]**2 - 2*b[n]**2 == (-1)**n
    assert a[n] >= b[n]
    assert sp.expand((1+r2)**n) == sp.expand(a[n] + b[n]*r2)
    assert sp.expand(((1+r2)**n + (1-r2)**n)/2) == a[n]
    assert sp.expand(((1+r2)**n - (1-r2)**n)/(2*r2)) == b[n]
    err = abs(sp.Rational(a[n], b[n]) - r2)
    assert sp.N(err - sp.Rational(1, 2*b[n]**2), 60) < 0
# alpha with a_n + alpha b_n geometric: alpha = +-sqrt2
al = sp.symbols('alpha')
assert set(sp.solve(sp.Eq(al*(1+al), 2+al), al)) == {r2, -r2}
print("seq-13 ok")

# ---------- alg-01 ----------
x = sp.symbols('x')
# a family of P satisfying conditions: P(1)=3, P(-2)=9, remainder by (x-1)^2 is 4x-1
for _ in range(20):
    Q = sum(random.randint(-5, 5)*x**i for i in range(5))
    P = sp.expand(Q*(x-1)**2*(x+2) + 2*x**2 + 1)
    assert P.subs(x, 1) == 3 and P.subs(x, -2) == 9
    assert sp.rem(P, sp.expand((x-1)*(x+2)), x) == -2*x + 5
    assert sp.rem(P, sp.expand((x-1)**2), x) == 4*x - 1
    assert sp.expand(sp.rem(P, sp.expand((x-1)**2*(x+2)), x) - (2*x**2+1)) == 0
for n in range(1, 60):
    assert sp.expand(sp.rem(x**n, (x-1)**2, x) - (n*x - n + 1)) == 0
    assert ((-2)**n + 3*n - 1) % 9 == 0
    R = sp.Rational((-2)**n + 3*n - 1, 9)*(x-1)**2 + n*x - n + 1
    assert sp.expand(sp.rem(x**n, sp.expand((x-1)**2*(x+2)), x) - R) == 0
print("alg-01 ok")

# ---------- alg-02 ----------
for _ in range(20000):
    p, q, r = [random.uniform(-10, 10) for _ in range(3)]
    assert p*p+q*q+r*r >= p*q+q*r+r*p - 1e-9
    X, Y = random.uniform(0.01, 10), random.uniform(0.01, 10)
    assert (X + 1/Y)*(Y + 4/X) >= 9 - 1e-9
    u, v = random.random()+1e-6, random.random()+1e-6; w = random.random()+1e-6
    s = u+v+w; u, v, w = u/s, v/s, w/s
    assert u*v+v*w+w*u <= F(1, 3) + 1e-12
    assert 1/u+1/v+1/w >= 9 - 1e-9
X, Y = 1, 2  # xy = 2 equality
assert F(X) + F(1, Y) == F(3, 2) and (F(X)+F(1, Y))*(F(Y)+F(4, X)) == 9
print("alg-02 ok")

# ---------- alg-03 ----------
w = (-1 + sp.sqrt(3)*sp.I)/2
assert sp.simplify(w**2 + w + 1) == 0 and sp.simplify(w**3 - 1) == 0
assert sp.simplify(w**100 + w**50 + 1) == 0
assert sp.expand(sp.rem(x**2026 + x + 1, x**2 + x + 1, x) - (2*x + 1)) == 0
for n in range(1, 120):
    divisible = sp.rem(x**(2*n) + x**n + 1, x**2 + x + 1, x) == 0
    assert divisible == (n % 3 != 0)
    if n % 3 == 0:
        assert sp.rem(x**(2*n) + x**n + 1, x**2 + x + 1, x) == 3
print("alg-03 ok")

# ---------- exp-01 ----------
X = sp.symbols('X', real=True)
assert set(sp.solve(4**X - 3*2**(X+1) + 8, X)) == {1, 2}
for xv in [i/1000 for i in range(-3000, 3000)]:
    assert (9**xv - 4*3**xv + 3 < 0) == (0 < xv < 1) or abs(xv) < 1e-9 or abs(xv-1) < 1e-9
# (3) t^2 - 2at + a + 2 = 0 has two distinct positive roots iff a > 2
def two_pos(av):
    D = av*av - av - 2
    if D <= 0: return False
    r1 = av - D**0.5; return r1 > 0
for i in range(-5000, 5000):
    av = i/500
    if abs(av-2) < 1e-9 or abs(av+1) < 1e-9: continue
    assert two_pos(av) == (av > 2)
print("exp-01 ok")

# ---------- exp-02 ----------
f = lambda xv: log2(xv/4)*log2(8*xv)
xs = [2**(-1 + 5*i/100000) for i in range(100001)]
vals = [f(v) for v in xs]
assert abs(max(vals) - 14) < 1e-9 and abs(f(16) - 14) < 1e-9
assert abs(min(vals) + 25/4) < 1e-6 and abs(f(2**-0.5) + 25/4) < 1e-12
# (3) x>=1,y>=1,x^2 y=64: max log2x*log2y = 9/2 at x=2sqrt2, y=8
best = max(s*(6-2*s) for s in [i/10000 for i in range(30001)])
assert abs(best - 4.5) < 1e-9
assert abs((2*2**0.5)**2*8 - 64) < 1e-9
print("exp-02 ok")

# ---------- exp-03 ----------
L2, L3 = 0.3010, 0.4771
v = 6**50
assert len(str(v)) == 39 and str(v)[0] == '8' and v % 10 == 6
assert 50*(L2+L3) == 38.905 or abs(50*(L2+L3) - 38.905) < 1e-9
assert 3*L2 < 0.905 < 2*L3   # log8 < 0.905 < log9 with given values
assert min(n for n in range(1, 100) if F(2, 3)**n < F(1, 10**5)) == 29
assert 28*(L3-L2) < 5 < 29*(L3-L2)
assert abs((L3 - L2) - 0.1761) < 1e-12
print("exp-03 ok")

# ---------- exp-04 ----------
assert 2**3 < 3**2 and 3**5 < 2**8
assert 1.5 < log2(3) < 1.6
sols = [(m, n) for m in range(1, 200) for n in range(1, 130) if 3**n - 2**m == 1]
assert sols == [(1, 1), (3, 2)]
for n in range(1, 50):  # 3^n mod 4
    assert 3**n % 4 == (1 if n % 2 == 0 else 3)
print("exp-04 ok")
print("ALL OK")

# ---- extra checks for statements in explanations ----
S = lambda n: 3**n - 2**n
for n in range(1, 50): assert S(n+2) == 5*S(n+1) - 6*S(n)
assert (S(1), S(2), S(3)) == (1, 5, 19)
al = sp.symbols('alpha')
assert sp.solve(sp.expand((3+2*al)**2 - (1+al)*(7+5*al)), al) in ([-sp.sqrt(2), sp.sqrt(2)], [sp.sqrt(2), -sp.sqrt(2)])
assert abs(17/12 - 2**0.5) < 1/288
assert sp.expand(sp.rem(x**2, sp.expand((x-1)**2*(x+2)), x)) == x**2
assert F(1, 10**6) <= F(2, 3)**29 < F(1, 10**5)
for n in range(1, 40):
    if n % 3 == 0: assert sp.rem(x**(2*n)+x**n+1, x**2+x+1, x) == 3
print("extra ok")
