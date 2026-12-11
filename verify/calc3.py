"""calc 第3弾（dif-28..dif-41, itg-15..itg-22）の答えの検証。使い方: python verify/calc3.py"""
from sympy import *
x, t, a, b, c, k, m, p, q, s, u, d, y, r = symbols('x t a b c k m p q s u d y r', real=True)


def feq(A, B):
    return simplify(expand(A - B)) == 0


def rroots(expr, var=x):
    return sorted(set(real_roots(Poly(expr, var))), key=lambda z: float(z))


def grid(lo, hi, n=4000):
    lo, hi = float(lo), float(hi)
    return [lo + (hi - lo) * i / n for i in range(n + 1)]


# ---------- dif-28 極値の条件から3次関数を決定 ----------
f = x**3 + a*x**2 + b*x + c
sol = solve([diff(f, x).subs(x, -1), diff(f, x).subs(x, 3)], [a, b], dict=True)
assert sol == [{a: -3, b: -9}]
f = f.subs({a: -3, b: -9})
assert solve(f.subs(x, -1) - 7, c) == [2]
f = f.subs(c, 2)
assert feq(diff(f, x), 3*(x - 3)*(x + 1))
assert f.subs(x, 3) == -25 and f.subs(x, -2) == 0 and f.subs(x, 4) == -18
fl = lambdify(x, f)
vals = [fl(v) for v in grid(-2, 4, 6000)]
assert abs(max(vals) - 7) < 1e-9 and abs(min(vals) + 25) < 1e-9
print("dif-28 ok")

# ---------- dif-29 微分係数の定義と極限 ----------
h = symbols('h')
assert limit(((a + h)**3 - a**3) / h, h, 0) == 3*a**2
g = x**3 - 2*x
assert limit((g.subs(x, 1 + 3*h) - g.subs(x, 1 - h)) / h, h, 0) == 4
sol = solve([1 + a + b, 3 + a], [a, b], dict=True)
assert sol == [{a: -3, b: 2}]
assert feq(x**3 - 3*x + 2, (x - 1)**2*(x + 2))
assert limit((x**3 - 3*x + 2) / (x - 1)**2, x, 1) == 3
# 他の (a,b) では有限にならない例
assert limit((x**3 - 2*x + 1) / (x - 1)**2, x, 1, '+') == oo
print("dif-29 ok")

# ---------- dif-30 接線の傾きの最小 ----------
f = x**3 - 6*x**2 + 10*x
fp = diff(f, x)
assert expand(fp - (3*(x - 2)**2 - 2)) == 0
assert f.subs(x, 2) == 4
assert feq(f - (-2*x + 8), (x - 2)**3)
assert set(solve(fp - 1, x)) == {1, 3}
assert f.subs(x, 1) == 5 and f.subs(x, 3) == 3
assert expand(fp.subs(x, 1)*(x - 1) + 5 - (x + 4)) == 0
assert expand(fp.subs(x, 3)*(x - 3) + 3 - x) == 0
assert ((1 + 3) / 2, (5 + 3) / 2) == (2, 4)
print("dif-30 ok")

# ---------- dif-31 2つの3次関数の大小 ----------
f = 2*x**3 + a; g = x**3 + 3*x**2 + 9*x
hh = f - g
assert feq(diff(hh, x), 3*(x - 3)*(x + 1))
assert [hh.subs(x, v) - a for v in (-2, -1, 3, 4)] == [-2, 5, -27, -20]
for av in [26, 27, 28]:
    mn = min(lambdify(x, hh.subs(a, av))(v) for v in grid(-2, 4))
    assert (mn >= -1e-9) == (av >= 27)
assert diff(g, x) == 3*x**2 + 6*x + 9  # 判別式負で単調増加
assert g.subs(x, 4) == 148 and f.subs(x, -2) == a - 16
print("dif-31 ok")

# ---------- dif-32 傾きが等しい接線 ----------
f = x**3 - 3*x**2
fp = diff(f, x)
assert feq(fp.subs(x, p) - fp.subs(x, q), 3*(p - q)*(p + q - 2))
assert simplify((f.subs(x, p) + f.subs(x, 2 - p)) / 2) == -2
icpt = lambda z: f.subs(x, z) - z*fp.subs(x, z)
assert expand(icpt(1 + u) - icpt(1 - u)) == -4*u**3
assert solve(4*u**3 - 32, u) == [2]
assert f.subs(x, 3) == 0 and f.subs(x, -1) == -4 and fp.subs(x, 3) == 9 and fp.subs(x, -1) == 9
assert icpt(3) == -27 and icpt(-1) == 5
print("dif-32 ok")

# ---------- dif-33 3次関数のグラフと円 ----------
f = x**3 - 2*x
assert expand(x**2 + f**2 - (u**3 - 4*u**2 + 5*u).subs(u, x**2)) == 0
G = u**3 - 4*u**2 + 5*u
assert feq(diff(G, u), (u - 1)*(3*u - 5))
assert G.subs(u, 1) == 2 and G.subs(u, Rational(5, 3)) == Rational(50, 27)
assert (5*sqrt(6)/9)**2 == Rational(50, 27)


def npts(R2):
    return len(rroots(x**2 + f**2 - R2))


for R2, n in [(Rational(1, 2), 2), (Rational(50, 27), 4), (Rational(19, 10), 6), (2, 4), (3, 2)]:
    assert npts(R2) == n, (R2, npts(R2))
print("dif-33 ok")

# ---------- dif-34 3解の差・比 ----------
assert solve(diff(x**3 - 21*x, x), x) == [-sqrt(7), sqrt(7)]
assert (x**3 - 21*x).subs(x, sqrt(7)) == -14*sqrt(7)
assert expand((x - 1)*(x - 4)*(x + 5)) == x**3 - 21*x + 20
assert expand((x + 1)*(x + 4)*(x - 5)) == x**3 - 21*x - 20
assert 20 < 14*sqrt(7)
# 2つの解の差が 3 となる k をすべて（数値探索で確認）
found = set()
for kv in range(-37, 38):
    rs = [float(z) for z in rroots(x**3 - 21*x + kv)]
    if len(rs) == 3 and any(abs(abs(r1 - r2) - 3) < 1e-9 for r1 in rs for r2 in rs):
        found.add(kv)
assert found == {20, -20}
sol = solve([3*a + b, 2*a**2 + 3*a*b + 21], [a, b], dict=True)  # 解 a,2a,b
assert {s_[a] for s_ in sol} == {sqrt(3), -sqrt(3)}
assert expand((x - sqrt(3))*(x - 2*sqrt(3))*(x + 3*sqrt(3))) == x**3 - 21*x + 18*sqrt(3)
assert 18*sqrt(3) < 14*sqrt(7)
print("dif-34 ok")

# ---------- dif-35 x(t-x)^2 <= 4t^3/27 ----------
g = x*(t - x)**2
assert feq(diff(g, x), (t - x)*(t - 3*x))
assert simplify(g.subs(x, t/3) - 4*t**3/27) == 0
assert feq(4*(x + y)**3 - 27*x*y**2, (2*x - y)**2*(x + 4*y))
assert simplify(g.subs(x, 4*t/3) - 4*t**3/27) == 0
# (3) x,y>=0, x+y<=3 で xy^2 の最大 4 (x=1,y=2)
best = max(xv*yv**2 for xv in [i/100 for i in range(301)] for yv in [j/100 for j in range(301)] if xv + yv <= 3 + 1e-12)
assert abs(best - 4) < 1e-9 and 1*2**2 == 4
print("dif-35 ok")

# ---------- dif-36 速度と位置 ----------
X = t**3 - 9*t**2 + 24*t
v = diff(X, t)
assert feq(v, 3*(t - 2)*(t - 4))
assert [X.subs(t, z) for z in (0, 2, 4, 5)] == [0, 20, 16, 20]
Xl = lambdify(t, X)
dist = sum(abs(Xl((i + 1) / 1000) - Xl(i / 1000)) for i in range(5000))
assert abs(dist - 28) < 1e-6
assert feq(X - 4*t, t*(t - 4)*(t - 5))
assert v.subs(t, 4) == 0 and v.subs(t, 5) == 9
print("dif-36 ok")

# ---------- dif-37 費用と利益 ----------
C = x**3 - 9*x**2 + 30*x
P = 15*x - C
assert feq(diff(P, x), -3*(x - 5)*(x - 1))
assert P.subs(x, 5) == 25 and P.subs(x, 10) == -250 and P.subs(x, 1) == -7
assert expand(C / x) == x**2 - 9*x + 30
assert (C / x).subs(x, Rational(9, 2)) == Rational(39, 4)
assert diff(C, x).subs(x, 7) == 51
P51 = 51*x - C
assert feq(diff(P51, x), -3*(x - 7)*(x + 1))
assert P51.subs(x, 7) == 245 and P51.subs(x, 10) == 110
assert abs(max(lambdify(x, P51)(z) for z in grid(0, 10)) - 245) < 1e-9
print("dif-37 ok")

# ---------- dif-38 解が等差数列 ----------
f = x**3 - 6*x**2 + a*x + b
roots_ap = expand((x - (2 - d))*(x - 2)*(x - (2 + d)))
assert expand(roots_ap - (x**3 - 6*x**2 + (12 - d**2)*x - 2*(4 - d**2))) == 0
assert expand(f.subs(x, 2) - (2*a + b - 16)) == 0
assert solve((2 - d)**2 - 2*(2 + d), d) == [0, 6]
assert solve((2 + d)**2 - 2*(2 - d), d) == [-6, 0]
assert solve(4 - (2 - d)*(2 + d), d) == [0]
assert expand((x + 4)*(x - 2)*(x - 8)) == x**3 - 6*x**2 - 24*x + 64
assert 2*(-4) == -8 and (-8)*(-2) == 16  # 2, -4, 8 は公比 -2
print("dif-38 ok")

# ---------- dif-39 極値と解の配置 ----------
f = x**3 - 3*a*x**2 + 3*(a + 2)*x


def extrema_in(av):
    """0<x<3 にある極大点の個数, 極小点の個数"""
    fp = diff(f.subs(a, av), x)
    mx = mn = 0
    for z in rroots(fp):
        if 0 < z < 3:
            l, rr = fp.subs(x, z - Rational(1, 10**6)), fp.subs(x, z + Rational(1, 10**6))
            if l > 0 and rr < 0: mx += 1
            if l < 0 and rr > 0: mn += 1
    return mx, mn


for av in [Rational(i, 10) for i in range(-40, 41)] + [Rational(11, 5), Rational(219, 100), Rational(221, 100), Rational(201, 100)]:
    mx, mn = extrema_in(av)
    has_ext = len(rroots(diff(f.subs(a, av), x))) == 2
    assert has_ext == (av < -1 or av > 2)
    assert (mx == 1 and mn == 1) == (2 < av < Rational(11, 5)), av
    assert (mx == 1 and mn == 0) == (av >= Rational(11, 5)), av
assert feq(diff(f, x).subs(a, Rational(11, 5)), factor(3*(x - 3)*(x - Rational(7, 5))))
print("dif-39 ok")

# ---------- dif-40 接線の交点の軌跡 ----------
tp = 3*p**2*x - 2*p**3; tq = 3*q**2*x - 2*q**3
X0 = solve(tp - tq, x)[0]
assert simplify(X0 - 2*(p**2 + p*q + q**2)/(3*(p + q))) == 0
Y0 = simplify(tp.subs(x, X0))
assert simplify(Y0 - 2*p**2*q**2/(p + q)) == 0
for pv in [Rational(-3), Rational(-1, 2), Rational(0), Rational(1, 3), Rational(7, 4), Rational(5)]:
    qv = 2 - pv
    if pv == qv: continue
    xr, yr = X0.subs({p: pv, q: qv}), Y0.subs({p: pv, q: qv})
    sv = pv*qv
    assert xr == (4 - sv)/3 and yr == sv**2 and yr == (3*xr - 4)**2 and xr > 1
print("dif-40 ok")

# ---------- dif-41 最大値 M(t) の最小 ----------
g = x**3 - t*x
gl = lambda tv: lambdify(x, g.subs(t, tv))
g6 = g.subs(t, 6)
assert g6.subs(x, -1) == 5 and g6.subs(x, 2) == -4 and simplify(g6.subs(x, sqrt(2)) + 4*sqrt(2)) == 0
for tv in [Rational(i, 10) for i in range(-50, 120)]:
    gf = gl(tv)
    M = max(gf(z) for z in grid(-1, 2))
    Mf = 8 - 2*tv if tv <= 3 else tv - 1
    assert abs(M - float(Mf)) < 1e-6, tv
assert min(lambdify(x, g6)(z) for z in grid(-1, 2, 20000)) - float(-4*sqrt(2)) < 1e-6
print("dif-41 ok")

# ---------- itg-15 1/12 公式 ----------
al, be = symbols('alpha beta', real=True)
assert expand((x - al)**2*(x - be) - ((x - al)**3 - (be - al)*(x - al)**2)) == 0
assert feq(integrate((x - al)**2*(x - be), (x, al, be)) + (be - al)**4/12, 0)
assert feq(integrate((x - al)*(x - be)**2, (x, al, be)) - (be - al)**4/12, 0)
f = x**3 - 3*x**2 + 4
assert diff(f, x).subs(x, 0) == 0 and f.subs(x, 0) == 4
assert integrate(4 - f, (x, 0, 3)) == Rational(27, 4)
assert feq(f, (x - 2)**2*(x + 1))
assert integrate(f, (x, -1, 2)) == Rational(27, 4)
print("itg-15 ok")

# ---------- itg-16 積分で定義された関数 ----------
F = integrate(t**2 - 4*t + 3, (t, 0, x))
assert F.subs(x, 1) == Rational(4, 3) and F.subs(x, 3) == 0
assert feq(F, x*(x - 3)**2/3)
for kv, n in [(Rational(-1), 1), (0, 2), (Rational(1, 2), 3), (Rational(4, 3), 2), (2, 1)]:
    assert len(rroots(F - kv)) == n
G = integrate(t**2 - 4*t + 3, (t, a, a + 1))
assert expand(diff(G, a)) == 2*a - 3
assert G.subs(a, Rational(3, 2)) == Rational(-11, 12)
print("itg-16 ok")

# ---------- itg-17 2つの放物線の共通接線 ----------
C2 = -x**2 + 8*x - 40
tl = 2*t*x - t**2
disc = discriminant(Poly(expand(tl - C2), x))
assert set(solve(disc, t)) == {-2, 6}
assert feq(C2 - (-4*x - 4), -(x - 6)**2)
assert feq(C2 - (12*x - 36), -(x + 2)**2)
assert feq(x**2 - (-4*x - 4), (x + 2)**2) and feq(x**2 - (12*x - 36), (x - 6)**2)
assert solve((-4*x - 4) - (12*x - 36), x) == [2]
assert C2.subs(x, 6) == -28 and C2.subs(x, -2) == -60
S1 = integrate(x**2 - (-4*x - 4), (x, -2, 2)) + integrate(x**2 - (12*x - 36), (x, 2, 6))
S2 = integrate((12*x - 36) - C2, (x, -2, 2)) + integrate((-4*x - 4) - C2, (x, 2, 6))
assert S1 == Rational(128, 3) and S2 == Rational(128, 3)
assert expand(-(-x**2 + 8*x - 40).subs(x, 4 - x) - 24) == x**2  # 点(2,-12)に関する点対称
print("itg-17 ok")

# ---------- itg-18 |x^2 - s^2| の積分 ----------
S = lambda sv: Rational(round(sum(abs(((i + 0.5) / 20000)**2 - float(sv)**2) for i in range(20000)) / 20000 * 10**6), 10**6)  # 中点則（数値）
Sf = Rational(4, 3)*s**3 - s**2 + Rational(1, 3)
for sv in [Rational(i, 8) for i in range(0, 9)]:  # 0<=s<=1
    assert abs(S(sv) - Sf.subs(s, sv)) < Rational(1, 10**5)
for sv in [1, Rational(3, 2), 2]:
    assert abs(S(sv) - (sv**2 - Rational(1, 3))) < Rational(1, 10**5)
for av in [-1, Rational(-1, 3)]:  # a<=0 では 1/3 - a
    assert abs(sum(abs(((i + 0.5) / 20000)**2 - float(av)) for i in range(20000)) / 20000 - float(Rational(1, 3) - av)) < 1e-6
assert feq(diff(Sf, s), 2*s*(2*s - 1))
assert Sf.subs(s, Rational(1, 2)) == Rational(1, 4)
print("itg-18 ok")

# ---------- itg-19 面積が整数・平方数 ----------
line = (p + q)*x - p*q
assert feq(integrate(line - x**2, (x, p, q)) - (q - p)**3/6, 0)
for dv in range(1, 1001):
    assert (dv**3 % 6 == 0) == (dv % 6 == 0)
sq = [dv for dv in range(1, 3000) if dv**3 % 6 == 0 and integer_nthroot(dv**3 // 6, 2)[1]]
assert sq == [6*j*j for j in range(1, 23) if 6*j*j < 3000]
assert 6**3 // 6 == 36
print("itg-19 ok")

# ---------- itg-20 三角形・台形との差 ----------
f = -x**2 + 4*x
assert f.subs(x, 3) == 3
assert integrate(f, (x, 0, 3)) == 9
assert integrate(f - x, (x, 0, 3)) == Rational(9, 2)
T = Rational(1, 2)*(3*f.subs(x, r) - 3*r)
assert expand(T - Rational(3, 2)*(-r**2 + 3*r)) == 0
assert T.subs(r, Rational(3, 2)) == Rational(27, 8)
assert Rational(9, 2) / Rational(27, 8) == Rational(4, 3)
# 一般の放物線 y=-x^2+(係数) で 弦 PQ: S=(q-p)^3/6, Tmax=(q-p)^3/8
B1, B0 = symbols('B1 B0', real=True)
fg = -x**2 + B1*x + B0
L = fg.subs(x, p) + (fg.subs(x, q) - fg.subs(x, p))/(q - p)*(x - p)
assert feq(integrate(fg - L, (x, p, q)) - (q - p)**3/6, 0)
assert feq((fg - L).subs(x, (p + q)/2) - (q - p)**2/4, 0)
assert simplify(Rational(1, 2)*(q - p)*(q - p)**2/4 - (q - p)**3/8) == 0
print("itg-20 ok")

# ---------- itg-21 3次曲線と x 軸の面積の和 ----------
f = x*(x - a)*(x - 2)
S1 = integrate(f, (x, 0, a)); S2 = -integrate(f, (x, a, 2))
assert feq(S1 - a**3*(4 - a)/12, 0)
assert feq(S2 - (2 - a)**3*(2 + a)/12, 0)
assert expand(12*(S1 - S2)) == 16*a - 16
T = S1 + S2
assert expand(12*T) == -2*a**4 + 8*a**3 - 16*a + 16
assert feq(diff(12*T, a), -8*(a - 1)*(a**2 - 2*a - 2))
assert T.subs(a, 1) == Rational(1, 2)
assert abs(min(lambdify(a, T)(z) for z in grid(0.0001, 1.9999)) - 0.5) < 1e-6
print("itg-21 ok")

# ---------- itg-22 法線と放物線の面積 ----------
nl = t**2 - (x - t)/(2*t)
xs = solve(x**2 - nl, x)
assert set(simplify(z) for z in xs) == {t, simplify(-t - 1/(2*t))}
w = 2*t + 1/(2*t)
Sx = integrate(nl - x**2, (x, -t - 1/(2*t), t))
assert simplify(Sx - w**3/6) == 0
assert w.subs(t, Rational(1, 2)) == 2 and Sx.subs(t, Rational(1, 2)) == Rational(4, 3)
assert abs(min(float(Sx.subs(t, Rational(i, 100)))for i in range(1, 400)) - 4/3) < 1e-12
print("itg-22 ok")

print("calc3: all asserts passed")
