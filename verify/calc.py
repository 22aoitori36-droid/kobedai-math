from sympy import *
x, t, a, b, k, c, m, h, p = symbols('x t a b k c m h p', real=True)

def nreal(expr, var=x):
    """number of distinct real roots of polynomial"""
    return len(set(real_roots(Poly(expr, var))))

def roots_real(expr, var=x):
    return sorted(set(real_roots(Poly(expr, var))), key=lambda r: float(r))

# ---------- p1 ----------
f = x**3 - 3*x**2 - 9*x + k
assert solve(diff(f, x), x) == [-1, 3]
assert simplify(f.subs(x, -1) - (k + 5)) == 0 and simplify(f.subs(x, 3) - (k - 27)) == 0
for kv in [Rational(-6), -5, Rational(-49, 10), 0, 1, 26, 27, 28]:
    n = nreal(f.subs(k, kv))
    assert (n == 3) == (-5 < kv < 27)
for kv in [Rational(-9, 2), -1, 0, Rational(1, 10), 10, Rational(269, 10)]:
    rs = roots_real(f.subs(k, kv))
    pos = sum(1 for r in rs if r > 0)
    assert (pos == 2) == (0 < kv < 27)
    s = sum(r**2 for r in rs)
    assert abs(float(s) - 27) < 1e-9
print("p1 ok")

# ---------- dif-01 ----------
f = 2*x**3 - 3*(a+1)*x**2 + 6*a*x
assert factor(diff(f, x)) == factor(6*(x-1)*(x-a))
assert expand(f.subs(x, 1) - (3*a - 1)) == 0
assert expand(f.subs(x, a) - (-a**3 + 3*a**2)) == 0
sols = []
for av in solve(-a**3 + 3*a**2, a):
    if av > 1: sols.append(av)
for av in solve(3*a - 1, a):
    if av < 1: sols.append(av)
assert sorted(sols) == [Rational(1, 3), 3]
# numeric check of minimum value
for av in [Rational(1, 3), 3]:
    g = f.subs(a, av)
    cps = solve(diff(g, x), x)
    mins = [g.subs(x, q) for q in cps if diff(g, x, 2).subs(x, q) > 0]
    assert mins == [0]
print("dif-01 ok")

# ---------- dif-02 ----------
g = 2*x**3 - 3*x**2 - 12*x
assert g.subs(x, -1) == 7 and g.subs(x, 2) == -20 and g.subs(x, -2) == -4 and g.subs(x, 3) == -9
def cnt_all(av): return nreal(g - av)
def cnt_int(av): return sum(1 for r in roots_real(g - av) if -2 <= r <= 3)
def exp_all(av):
    if av < -20 or av > 7: return 1
    if av in (-20, 7): return 2
    return 3
def exp_int(av):
    if av > 7 or av < -20: return 0
    if av == 7 or av == -20: return 1
    if -4 <= av < 7: return 2
    if -9 < av < -4: return 1
    return 2  # -20 < a <= -9
for av in [Rational(q, 2) for q in range(-50, 20)]:
    assert cnt_all(av) == exp_all(av), av
    assert cnt_int(av) == exp_int(av), av
print("dif-02 ok")

# ---------- dif-03 ----------
C = x**3 - 3*x
tan = diff(C, x).subs(x, t)*(x - t) + C.subs(x, t)
assert expand(tan - ((3*t**2 - 3)*x - 2*t**3)) == 0
hh = expand(tan.subs(x, 2))
assert expand(hh - (-2*t**3 + 6*t**2 - 6)) == 0
for pv in [Rational(q, 4) for q in range(-40, 20)]:
    n = nreal(hh - pv, t)
    assert (n == 3) == (-6 < pv < 2)
ts = roots_real(hh - 2, t)
assert ts == [-1, 2]
assert expand(tan.subs(t, -1)) == 2 and expand(tan.subs(t, 2)) == 9*x - 16
print("dif-03 ok")

# ---------- dif-04 ----------
# C: y=x^3, D: y=3x^2+c
tanC = 3*t**2*x - 2*t**3
disc = discriminant(Poly(3*x**2 + c - tanC, x))
assert expand(disc - (9*t**4 - 12*(2*t**3 + c))) == 0
phi = Rational(3, 4)*t**4 - 2*t**3
assert solve(diff(phi, t), t) == [0, 2] and phi.subs(t, 2) == -4
# c=-4: tangent y=12x-16, touches both at x=2
assert expand(tanC.subs(t, 2)) == 12*x - 16
assert factor(3*x**2 - 4 - (12*x - 16)) == 3*(x - 2)**2
for cv in [Rational(q, 3) for q in range(-30, 30)]:
    n = nreal(phi - cv, t)
    exp = 2 if cv > -4 else (1 if cv == -4 else 0)
    assert n == exp, cv
    # distinct t give distinct lines (check)
    lines = {(3*r**2, -2*r**3) for r in roots_real(phi - cv, t)}
    assert len(lines) == n
print("dif-04 ok")

# ---------- dif-05 ----------
f = x**3 - 6*x**2 + 9*x
assert factor(f) == x*(x - 3)**2
assert factor(expand(f.subs(x, a + 3) - f.subs(x, a))) == 9*a*(a - 1)
def M_exp(av):
    return 4 if -2 <= av <= 1 else av**2*(av + 3)
def m_exp(av):
    return 0 if 0 <= av <= 3 else av*(av - 3)**2
for av in [Rational(q, 4) for q in range(-24, 28)]:
    pts = [av, av + 3] + [q for q in (1, 3) if av <= q <= av + 3]
    vals = [f.subs(x, q) for q in pts]
    assert max(vals) == M_exp(av), av
    assert min(vals) == m_exp(av), av
print("dif-05 ok")

# ---------- dif-06 ----------
f = x**3 - 3*x + 1
assert [f.subs(x, q) for q in (-2, -1, 0, 1, 2)] == [-1, 3, 1, -1, 3]
rs = [r for r in Poly(f, x).nroots()]
assert len(rs) == 3 and all(abs(im(r)) < 1e-12 for r in rs)
rs = [re(r) for r in rs]
assert abs(sum(r**2 for r in rs) - 6) < 1e-9
assert abs(sum(r**3 for r in rs) + 3) < 1e-9
assert abs(prod_ := (rs[0]+1)*(rs[1]+1)*(rs[2]+1) + 3) < 1e-9
newp = expand((x - rs[0]**2)*(x - rs[1]**2)*(x - rs[2]**2))
target = x**3 - 6*x**2 + 9*x - 1
for q in range(4):
    assert abs(float(newp.subs(x, q) - target.subs(x, q))) < 1e-9
print("dif-06 ok")

# ---------- dif-07 ----------
f = x**3 - 3*x**2 - 3*(a**2 - 1)*x + b
assert set(solve(diff(f, x), x)) == {1 - a, 1 + a}
apos = symbols('apos', positive=True)
fp = f.subs(a, apos)
assert simplify(fp.subs(x, 1 - apos) - fp.subs(x, 1 + apos) - 4*apos**3) == 0
assert simplify(fp.subs(x, 1 - apos) + fp.subs(x, 1 + apos) - 2*(b + 1 - 3*apos**2)) == 0
sol = solve([4*a**3 - 32, b + 1 - 3*a**2], [a, b], dict=True)
assert sol == [{a: 2, b: 11}]
g = f.subs({a: 2, b: 11})
assert g.subs(x, -1) == 16 and g.subs(x, 3) == -16
print("dif-07 ok")

# ---------- dif-08 ----------
f = x**3 + a*x**2 + (a + 6)*x
fd = diff(f, x)
D4 = a**2 - 3*(a + 6)
assert factor(D4) == (a - 6)*(a + 3)
for av in range(-10, 15):
    mono = all(v >= 0 for v in [fd.subs({a: av, x: Rational(q, 7)}) for q in range(-200, 200)]) and nreal(fd.subs(a, av)) <= 1
    assert mono == (-3 <= av <= 6), av
for av in [9, -6]:
    r = roots_real(fd.subs(a, av))
    assert r[1] - r[0] == 4
assert set(solve(Rational(2, 3)*sqrt(D4) - 4, a)) == {9, -6}
print("dif-08 ok")

# ---------- dif-09 ----------
assert factor(x**3 - 12*x + 16) == (x - 2)**2*(x + 4)
def minval(expr):
    cps = [r for r in roots_real(diff(expr, x)) if r > 0] if degree(diff(expr, x), x) > 0 else []
    cand = [expr.subs(x, 0)] + [expr.subs(x, r) for r in cps]
    return min(cand)
for av in [Rational(q, 4) for q in range(-12, 30)]:
    ok = minval(x**3 - 3*av*x + 16) >= 0
    assert ok == (av <= 4), av
for kv in [Rational(q, 4) for q in range(-12, 24)]:
    ok = minval(x**3 - kv*x**2 + 4) >= 0
    assert ok == (kv <= 3), kv
print("dif-09 ok")

# ---------- dif-10 ----------
V = pi/3*h**2*(6 - h)
cp = solve(diff(V, h), h)
assert 4 in cp and V.subs(h, 4) == 32*pi/3
assert all(V.subs(h, Rational(q, 10)) <= 32*pi/3 for q in range(1, 60))
# r^2 = 9-(h-3)^2
assert expand(9 - (h - 3)**2 - h*(6 - h)) == 0
W = pi*(9 - t**2)*2*t
assert simplify(W.subs(t, sqrt(3)) - 12*sqrt(3)*pi) == 0
assert all(W.subs(t, Rational(q, 10)) <= 12*sqrt(3)*pi + 1e-9 for q in range(1, 30))
print("dif-10 ok")

# ---------- dif-11 ----------
f = x**3 - 3*x**2 + a*x
fd = diff(f, x)
q_, r_ = div(Poly(f, x), Poly(fd, x))
assert expand(r_.as_expr() - ((Rational(2, 3)*a - 2)*x + a/3)) == 0
al, be = symbols('al be')
# symmetric: al+be=2, al*be=a/3
R = lambda z: (Rational(2, 3)*a - 2)*z + a/3
S1 = expand(R(al) + R(be)).subs({al: 2 - be})
assert simplify(S1 - (2*a - 4)) == 0
P = expand(R(al)*R(be))
P = P.subs(al*be, a/3)
P = expand(P.subs(al, 2 - be))
P = expand(P.subs(be**2, 2*be - a/3))
assert simplify(P - a**2*(4*a - 9)/27) == 0
for av in [Rational(q, 4) for q in range(-12, 16)]:
    n = nreal(f.subs(a, av))
    assert (n == 3) == (av < Rational(9, 4) and av != 0), av
print("dif-11 ok")

# ---------- dif-12 ----------
f = x**3 - 3*a*x**2 + 4
assert expand(f.subs(x, 2*a) - (4 - 4*a**3)) == 0
for av in [Rational(q, 8) for q in range(-16, 24)]:
    rs = roots_real(f.subs(a, av))
    three = len(rs) == 3
    assert three == (av > 1), av
    if three:
        assert sum(1 for r in rs if r < 0) == 1 and sum(1 for r in rs if r > 0) == 2
    inside = three and all(-1 < r < 3 for r in rs)
    assert inside == (1 < av < Rational(31, 27)), av
for av in [Rational(31, 27) - Rational(1, 1000), Rational(31, 27), Rational(1001, 1000)]:
    rs = roots_real(f.subs(a, av))
    inside = len(rs) == 3 and all(-1 < r < 3 for r in rs)
    assert inside == (1 < av < Rational(31, 27))
print("dif-12 ok")

# ---------- dif-13 ----------
f = x**3 - 7*x + k
crit = 14*sqrt(21)/9
g = -x**3 + 7*x
assert simplify(g.subs(x, sqrt(Rational(7, 3))) - crit) == 0
assert 7 < crit < 8
for kv in range(-10, 11):
    n = nreal(f.subs(k, kv))
    assert (n == 3) == (abs(kv) <= 7), kv
# all integer roots (with multiplicity)
found = set()
for r1 in range(-10, 11):
    for r2 in range(r1, 11):
        r3 = -r1 - r2
        if r3 < r2: continue
        if r1*r2 + r2*r3 + r3*r1 == -7:
            found.add(-r1*r2*r3)  # k = constant term = -r1 r2 r3
assert found == {6, -6} or found == {-6, 6}
# brute force: k with integer root and 3 distinct real roots
ks = set()
for kv in range(-100, 101):
    has_int = any(r.is_integer for r in roots_real(f.subs(k, kv)))
    if has_int and nreal(f.subs(k, kv)) == 3:
        ks.add(kv)
assert ks == {-6, 0, 6}
for kv in (6, -6):
    assert all(r.is_integer for r in roots_real(f.subs(k, kv))) and nreal(f.subs(k, kv)) == 3
assert roots_real(f.subs(k, 6)) == [-3, 1, 2]
print("dif-13 ok")

# ---------- itg-01 ----------
assert roots_real(x**2 - 3*x - 4) == [-1, 4]
assert integrate((x + 4) - (x**2 - 2*x), (x, -1, 4)) == Rational(125, 6)
assert integrate(-(x**2 - 2*x), (x, 0, 2)) == Rational(4, 3)
for mv in (1, -5):
    lo, hi = sorted([0, mv + 2])
    assert abs(integrate((m*x - (x**2 - 2*x)).subs(m, mv), (x, lo, hi))) == Rational(9, 2)
assert set(solve((m + 2)**3 - 27, m)) == {1} and set(solve((m + 2)**3 + 27, m)) == {-5}
print("itg-01 ok")

# ---------- itg-02 ----------
C1 = x**2; C2 = -x**2 + 2*x + 4
assert roots_real(C2 - C1) == [-1, 2]
assert integrate(C2 - C1, (x, -1, 2)) == 9
L = x + 2
assert L.subs(x, -1) == 1 and L.subs(x, 2) == 4
assert integrate(L - C1, (x, -1, 2)) == Rational(9, 2)
assert integrate(C2 - L, (x, -1, 2)) == Rational(9, 2)
Ck = C2 + k
kv = Rational(27, 2)
rs = roots_real((Ck - C1).subs(k, kv))
assert integrate((Ck - C1).subs(k, kv), (x, rs[0], rs[1])) == 72
assert solve((9 + 2*k)**Rational(3, 2)/3 - 72, k) == [Rational(27, 2)]
print("itg-02 ok")

# ---------- itg-03 ----------
C = x**3 - 3*x
T = diff(C, x).subs(x, 1)*(x - 1) + C.subs(x, 1)
assert T == -2
assert factor(C - T) == (x - 1)**2*(x + 2)
assert integrate(C - T, (x, -2, 1)) == Rational(27, 4)
tv = symbols('tv', positive=True)
Tt = expand(diff(C, x).subs(x, t)*(x - t) + C.subs(x, t))
assert factor(C - Tt) == (x - t)**2*(x + 2*t)
for tval in (2, -2, 1, Rational(1, 2), -3):
    lo, hi = sorted([tval, -2*tval])
    S = abs(integrate((C - Tt).subs(t, tval), (x, lo, hi)))
    assert S == Rational(27, 4)*tval**4
assert set(solve(Rational(27, 4)*t**4 - 108, t)) == {2, -2}
print("itg-03 ok")

# ---------- itg-04 ----------
line = m*(x - 1) + 2
D = discriminant(Poly(x**2 - line, x))
assert expand(D - ((m - 2)**2 + 4)) == 0
for mv in [Rational(q, 2) for q in range(-6, 12)]:
    rs = roots_real((x**2 - line).subs(m, mv))
    S = integrate((line - x**2).subs(m, mv), (x, rs[0], rs[1]))
    assert simplify(S - ((mv - 2)**2 + 4)**Rational(3, 2)/6) == 0
    assert S >= Rational(4, 3)
assert integrate((2*x - x**2), (x, 0, 2)) == Rational(4, 3)
print("itg-04 ok")

# ---------- itg-05 ----------
def S5(av):
    rs = sorted({q for q in (0, av) if 0 < q < 2})
    pts = [0] + rs + [2]
    return sum(abs(integrate(x*(x - av), (x, pts[i], pts[i+1]))) for i in range(len(pts)-1))
def S5_old(av):
    return integrate(Abs(x*(x - av)), (x, 0, 2))
assert S5(1) == 1
for av in [Rational(q, 4) for q in range(0, 9)]:
    assert simplify(S5(av) - (av**3/3 - 2*av + Rational(8, 3))) == 0
for av in [Rational(q, 4) for q in range(-8, 0)]:
    assert simplify(S5(av) - (Rational(8, 3) - 2*av)) == 0
for av in [Rational(q, 4) for q in range(9, 20)]:
    assert simplify(S5(av) - (2*av - Rational(8, 3))) == 0
mn = Rational(8, 3) - 4*sqrt(2)/3
assert simplify(S5(sqrt(2)) - mn) == 0
assert all(S5(Rational(q, 8)) >= mn for q in range(-16, 40))
print("itg-05 ok")

# ---------- itg-06 ----------
F = 3*t**2 - 2*t - 1
A = integrate(F, (t, 0, 1))
assert A == -1
assert expand(3*x**2 + 2*x*A + A - F.subs(t, x)) == 0
G = integrate(F, (t, 0, x))
assert expand(G - (x**3 - x**2 - x)) == 0
assert G.subs(x, Rational(-1, 3)) == Rational(5, 27) and G.subs(x, 1) == -1
H = expand(integrate(F, (t, a, a + 1)))
assert H == 3*a**2 + a - 1
assert expand(diff(H, a) - (F.subs(t, a + 1) - F.subs(t, a))) == 0
assert H.subs(a, Rational(-1, 6)) == Rational(-13, 12)
print("itg-06 ok")

# ---------- extra checks of intermediate steps written in solutions ----------
assert expand((t-2)**2*(3*t**2+4*t+4) - (3*t**4-8*t**3+16)) == 0          # dif-04
assert expand((x-1)**3 - 3*a**2*(x-1) + (b+1-3*a**2) - (x**3-3*x**2-3*(a**2-1)*x+b)) == 0  # dif-07
fd11 = 3*x**2-6*x+a
assert expand(Rational(1,3)*(x-1)*fd11 + (Rational(2,3)*a-2)*x + a/3 - (x**3-3*x**2+a*x)) == 0  # dif-11
f12 = x**3-3*a*x**2+4
assert f12.subs(x,-1) == 3-3*a and expand(f12.subs(x,3)) == 31-27*a and Rational(31,27) < Rational(3,2)  # dif-12
assert integrate((x-1)**3+3*(x-1)**2,(x,-2,1)) == Rational(27,4)            # itg-03
assert 1029 < 1296 and 84 > 81 and 7**2*21 == 1029                           # dif-13
assert integrate(a*x-x**2,(x,0,a)) == a**3/6                                 # itg-05
assert expand(3*(a+Rational(1,6))**2 - Rational(13,12) - (3*a**2+a-1)) == 0  # itg-06
assert integrate(3*t**2+2*k*t+k,(t,0,1)) == 1+2*k                            # itg-06 (A=k)
assert sqrt(8) == 2*sqrt(2)                                                  # dif-10 r
print("extra ok")
print("ALL OK")
