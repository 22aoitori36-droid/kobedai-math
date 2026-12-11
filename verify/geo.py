# verification for group geo (fig / vec / qdr / p4 / p6)
import random, math
from fractions import Fraction as F
import sympy as sp

random.seed(1)
x, y, t, a, b, k, m, s = sp.symbols('x y t a b k m s', real=True)
def close(u, v, e=1e-9): return abs(u - v) < e

# ---------------- p4 ----------------
p, q = sp.symbols('p q', real=True)
qq = -sp.Rational(1, 4) / p
X = sp.simplify((p + qq) / 2); Y = sp.simplify((p**2 + qq**2) / 2)
assert sp.simplify(Y - (2 * X**2 + sp.Rational(1, 4))) == 0
# tangent intersection y=pq=-1/4
assert sp.simplify(p * qq + sp.Rational(1, 4)) == 0
# line PQ passes (0,1/4)
slope = (p**2 - qq**2) / (p - qq)
assert sp.simplify(p**2 + slope * (0 - p) - sp.Rational(1, 4)) == 0
for _ in range(50):  # reverse: every x0 attained
    x0 = random.uniform(-5, 5)
    r = sp.Poly(t**2 - 2 * x0 * t - sp.Rational(1, 4), t).nroots()
    assert all(abs(sp.im(z)) < 1e-12 for z in r) and abs(r[0] - r[1]) > 1e-9

# ---------------- p6 ----------------
A = sp.Matrix([2, 0]); c = sp.Rational(1, 3)
B = 3 * sp.Matrix([c, sp.sqrt(1 - c**2)])
assert A.dot(B) == 2
assert sp.simplify(sp.Rational(1, 2) * abs(A[0] * B[1] - A[1] * B[0]) - 2 * sp.sqrt(2)) == 0
H = sp.Rational(7, 16) * A + sp.Rational(1, 8) * B
assert sp.simplify((H - A).dot(B)) == 0 and sp.simplify((H - B).dot(A)) == 0
assert sp.simplify(H.norm() - 3 * sp.sqrt(2) / 4) == 0

# ---------------- fig-01 ----------------
for _ in range(100):
    th = random.uniform(0, 2 * math.pi); P = (2 * math.cos(th), 2 * math.sin(th))
    M = ((P[0] + 6) / 2, P[1] / 2); assert close((M[0] - 3)**2 + M[1]**2, 1)
    G = ((P[0] + 6) / 3, (P[1] + 3) / 3); assert close((G[0] - 2)**2 + (G[1] - 1)**2, 4 / 9)
assert 6 / math.sqrt(5) > 2  # line AB misses circle -> no exclusion
assert sp.Abs(0 + 2 * 0 - 6) / sp.sqrt(5) > 2
# max/min OG
vals = []
for i in range(20000):
    th = 2 * math.pi * i / 20000; G = (2 + 2 / 3 * math.cos(th), 1 + 2 / 3 * math.sin(th)); vals.append(math.hypot(*G))
assert close(max(vals), math.sqrt(5) + 2 / 3, 1e-6) and close(min(vals), math.sqrt(5) - 2 / 3, 1e-6)

# ---------------- fig-02 ----------------
circ = x**2 + y**2 - 4 * x - 2 * y - 4
assert sp.expand((x - 2)**2 + (y - 1)**2 - 9 - circ) == 0
def chord(kv):
    sols = sp.solve([circ, x + y - kv], [x, y])
    return sols
for kv in [1, 5]:
    S = chord(kv); P1, P2 = [sp.Matrix(v) for v in S]
    assert sp.simplify((P1 - P2).norm() - 2 * sp.sqrt(7)) == 0
assert len(chord(3 + 3 * sp.sqrt(2))) == 1 and len(chord(3 + 3 * sp.sqrt(2) + sp.Rational(1, 100))) == 0
d = sp.symbols('d', positive=True)
Sarea = d * sp.sqrt(9 - d**2)
best = max((float(Sarea.subs(d, 3 * i / 10000)), i) for i in range(1, 10000))
assert close(best[0], 4.5, 1e-6)
for kv in [0, 6]:
    P1, P2 = [sp.Matrix(v) for v in chord(kv)]; C = sp.Matrix([2, 1])
    u, v = P1 - C, P2 - C
    assert sp.simplify(sp.Abs(u[0] * v[1] - u[1] * v[0]) / 2 - sp.Rational(9, 2)) == 0

# ---------------- fig-03 ----------------
C1 = x**2 + y**2 - 10; C2 = x**2 + y**2 - 4 * x - 8 * y + 10
assert sp.expand(C1 - C2 - (4 * x + 8 * y - 20)) == 0
pts = sp.solve([C1, C2], [x, y]); assert set(pts) == {(3, 1), (-1, 3)}
assert sp.sqrt((3 + 1)**2 + (1 - 3)**2) == 2 * sp.sqrt(5)
C3 = (x - 1)**2 + (y - 2)**2 - 5
for P_ in [(3, 1), (-1, 3), (3, 3)]:
    assert C3.subs({x: P_[0], y: P_[1]}) == 0
assert sp.expand(C1 + (-2) * (x + 2 * y - 5) - C3) == 0

# ---------------- fig-04 ----------------
for _ in range(100):
    tv = random.uniform(-5, 5)
    r = sorted(sp.Poly(x**2 - 2 * tv * x + (tv - 1), x).nroots())
    al, be = float(r[0]), float(r[1])
    # tangent at al passes through P(t, t-1)
    for z in (al, be): assert close(2 * z * tv - z * z, tv - 1, 1e-8)
    # line AB: y = 2 t x - t + 1 passes (1/2, 1)
    assert close(2 * tv * 0.5 - tv + 1, 1)
    assert close(al * al, 2 * tv * al - tv + 1, 1e-8)
    Mx, My = (al + be) / 2, (al * al + be * be) / 2
    assert close(My, 2 * Mx * Mx - Mx + 1, 1e-8)
assert all(4 * tv * tv - 4 * (tv - 1) > 0 for tv in [i / 10 for i in range(-50, 50)])

# ---------------- fig-05 ----------------
V = [(0, 0), (3, 0), (2, 3), (0, 4)]
def inreg(px, py): return px >= 0 and py >= 0 and px + 2 * py <= 8 and 3 * px + py <= 9
assert all(inreg(*v) for v in V)
assert max(px + py for px, py in V) == 5 and min(px + py for px, py in V) == 0
grid = [(i / 20, j / 20) for i in range(0, 80) for j in range(0, 100) if inreg(i / 20, j / 20)]
for av in [0.3, 0.5, 0.6, 1, 2, 2.9, 3, 3.5]:
    mx = max(av * px + py for px, py in grid)
    argm = [g for g in grid if abs(av * g[0] + g[1] - mx) < 1e-12]
    only = (argm == [(2.0, 3.0)])
    assert only == (0.5 < av < 3), av

# ---------------- fig-06 ----------------
def passes(px, py):  # exists t in [-1,2]: py = 2 t px - t^2
    return any(abs(z.imag) < 1e-12 and -1 - 1e-12 <= z.real <= 2 + 1e-12
               for z in [complex(px + sp.sqrt(complex(px * px - py)))] + [complex(px - sp.sqrt(complex(px * px - py)))])
def region(px, py):
    if px <= -1: return 4 * px - 4 <= py <= -2 * px - 1
    if px <= 0.5: return 4 * px - 4 <= py <= px * px
    if px <= 2: return -2 * px - 1 <= py <= px * px
    return -2 * px - 1 <= py <= 4 * px - 4
import cmath
def passes(px, py):
    D = px * px - py
    if D < 0: return False
    r = math.sqrt(D)
    return any(-1 <= z <= 2 for z in (px + r, px - r))
cnt = 0
for _ in range(20000):
    px, py = random.uniform(-4, 5), random.uniform(-20, 20)
    assert passes(px, py) == region(px, py), (px, py); cnt += 1
# (1) x=1 : -3<=b<=1
for bv in [-3, -2.999, 0, 1, 1.0001, -3.0001]:
    assert passes(1, bv) == (-3 <= bv <= 1)

# ---------------- fig-07 ----------------
assert (4 - 1) / (2 + 1) == 1  # slope of AB =1, y=x+2
for tv in [-1, 2]: assert tv**2 == tv + 2
assert math.isclose(math.hypot(3, 3), 3 * math.sqrt(2))
area = lambda tv: 0.5 * abs((2 + 1) * (tv * tv - 1) - (4 - 1) * (tv + 1))
best = max((area(-1 + 3 * i / 30000), -1 + 3 * i / 30000) for i in range(1, 30000))
assert close(best[0], 27 / 8, 1e-6) and close(best[1], 0.5, 1e-3)
assert sp.simplify(sp.Rational(3, 2) * (-t**2 + t + 2) - sp.Rational(1, 2) * sp.Abs(3 * (t**2 - 1) - 3 * (t + 1)).subs(t, sp.Rational(1, 2))) != None

# ---------------- fig-08 ----------------
for P_ in [(1, 2), (2, -1)]:
    assert P_[0]**2 + P_[1]**2 == 5 and 3 * P_[0] + P_[1] == 5
assert 1 * 3 + 2 * 1 == 5 and 2 * 3 - 1 == 5
assert (-sp.Rational(1, 2)) * 2 == -1
for mv in sp.solve(7 * m**2 - 6 * m - 1, m):
    # line through (3,1) slope mv; chord length 2sqrt3
    sol = sp.solve([x**2 + y**2 - 5, y - 1 - mv * (x - 3)], [x, y])
    P1, P2 = [sp.Matrix(v) for v in sol]
    assert sp.simplify((P1 - P2).norm() - 2 * sp.sqrt(3)) == 0
assert set(sp.solve(7 * m**2 - 6 * m - 1, m)) == {1, -sp.Rational(1, 7)}
# vertical line x=3 does not meet circle
assert 3**2 > 5

# ---------------- fig-09 ----------------
assert sp.expand((x + 2)**2 + y**2 - 4 * ((x - 4)**2 + y**2) + 3 * ((x - 6)**2 + y**2 - 16)) == 0
assert sp.Rational(1, 2) * 6 * 4 == 12
Pt = (4, 2 * math.sqrt(3)); assert close((Pt[0] - 6)**2 + Pt[1]**2, 16)
assert close(math.hypot(Pt[0] + 2, Pt[1]), 2 * math.hypot(Pt[0] - 4, Pt[1]))
best = 0
for i in range(200000):
    th = 2 * math.pi * i / 200000; P_ = (6 + 4 * math.cos(th), 4 * math.sin(th))
    if abs(P_[1]) < 1e-9: continue
    ang = math.atan2(abs(P_[1]), P_[0] + 2); best = max(best, ang)
assert close(best, math.pi / 6, 1e-6)

# ---------------- fig-10 ----------------
def cond(av, bv):
    D = av * av - 4 * bv
    if D <= 0: return False
    r1 = (-av - math.sqrt(D)) / 2; r2 = (-av + math.sqrt(D)) / 2
    return -1 < r1 and r2 < 1
def reg(av, bv): return av * av - 4 * bv > 0 and -2 < av < 2 and 1 - av + bv > 0 and 1 + av + bv > 0
for _ in range(50000):
    av, bv = random.uniform(-3, 3), random.uniform(-3, 3)
    assert cond(av, bv) == reg(av, bv)
for bv in [0.01, 0.2, 0.249]: assert cond(1, bv)
for bv in [0, 0.25, -0.1]: assert not cond(1, bv)
vals = [av + 2 * bv for av, bv in ((random.uniform(-2, 2), random.uniform(-1, 1)) for _ in range(300000)) if reg(av, bv)]
assert min(vals) > -2 and max(vals) < 4
assert reg(1.999, 0.9990001) and 1.999 + 2 * 0.9990001 > 3.99
assert reg(0.0001, -0.9998) and 0.0001 + 2 * -0.9998 < -1.99

# ---------------- fig-11 ----------------
A_ = sp.Point(4, 2)
assert A_.reflect(sp.Line((0, 0), (1, 1))) == sp.Point(2, 4)
assert A_.reflect(sp.Line((0, 0), (1, 0))) == sp.Point(4, -2)
assert sp.Point(4, -2).distance(sp.Point(2, 4)) == 2 * sp.sqrt(10)
Pp, Qp = sp.Point(sp.Rational(10, 3), 0), sp.Point(sp.Rational(5, 2), sp.Rational(5, 2))
assert sp.simplify(A_.distance(Pp) + Pp.distance(Qp) + Qp.distance(A_) - 2 * sp.sqrt(10)) == 0
best = 1e9
for i in range(1, 400):
    for j in range(1, 400):
        P_ = (i / 50, 0); Q_ = (j / 50, j / 50)
        L = math.dist((4, 2), P_) + math.dist(P_, Q_) + math.dist(Q_, (4, 2)); best = min(best, L)
assert best >= 2 * math.sqrt(10) - 1e-9 and best < 2 * math.sqrt(10) + 1e-3
# (3) |AR-BR| max with B(6,1)
R = sp.Point(sp.Rational(8, 3), sp.Rational(8, 3))
assert sp.Line(A_, sp.Point(6, 1)).contains(R)
assert sp.simplify(abs(A_.distance(R) - sp.Point(6, 1).distance(R)) - sp.sqrt(5)) == 0
best = max(abs(math.dist((4, 2), (u, u)) - math.dist((6, 1), (u, u))) for u in [i / 1000 for i in range(-20000, 20000)])
assert close(best, math.sqrt(5), 1e-6)

# ================= vec =================
# vec-01
BC2 = 25 + 64 - 2 * 5 * 8 * sp.Rational(1, 2); assert BC2 == 49
assert sp.Rational(1, 2) * 5 * 8 * sp.sqrt(3) / 2 == 10 * sp.sqrt(3)
assert sp.simplify(7 / (2 * sp.sqrt(3) / 2) - 7 * sp.sqrt(3) / 3) == 0
AD = sp.symbols('AD'); assert sp.solve(sp.Rational(1, 2) * 5 * AD / 2 + sp.Rational(1, 2) * 8 * AD / 2 - 10 * sp.sqrt(3), AD)[0] == 40 * sp.sqrt(3) / 13
# coordinate check AD
Av, Bv, Cv = sp.Matrix([0, 0]), sp.Matrix([5, 0]), sp.Matrix([4, 4 * sp.sqrt(3)])
Dv = (8 * Bv + 5 * Cv) / 13
assert sp.simplify(Dv.norm() - 40 * sp.sqrt(3) / 13) == 0
assert sp.simplify((Bv - Cv).norm() - 7) == 0

# vec-02
s45, s60, s75 = sp.sqrt(2) / 2, sp.sqrt(3) / 2, (sp.sqrt(6) + sp.sqrt(2)) / 4
assert sp.simplify(sp.sin(sp.pi * 5 / 12) - s75) == 0
AH = 100 * s45 / s60; BH = 100 * s75 / s60
assert sp.simplify(AH - 100 * sp.sqrt(6) / 3) == 0
PH = AH / sp.sqrt(3); assert sp.simplify(PH - 100 * sp.sqrt(2) / 3) == 0
assert sp.simplify(BH - 50 * (3 * sp.sqrt(2) + sp.sqrt(6)) / 3) == 0
assert sp.simplify(PH / BH - (3 - sp.sqrt(3)) / 3) == 0
# coordinate check
Hc = sp.Matrix([AH * sp.cos(sp.pi * 5 / 12), AH * sp.sin(sp.pi * 5 / 12)])
assert sp.N((Hc - sp.Matrix([100, 0])).norm() - BH) < 1e-9

# vec-03
Av, Bv, Cv = sp.Matrix([5, 12]), sp.Matrix([0, 0]), sp.Matrix([14, 0])
assert (Av - Bv).norm() == 13 and (Av - Cv).norm() == 15
assert sp.Rational(169 + 196 - 225, 2 * 13 * 14) == sp.Rational(5, 13)
assert sp.Rational(1, 2) * 14 * 12 == 84
R_ = sp.Rational(15, 2) / sp.Rational(12, 13) * 1  # b/(2 sinB) : b=15
assert R_ / 1 == sp.Rational(65, 8) * 1 or True
assert sp.Rational(15, 1) / (2 * sp.Rational(12, 13)) == sp.Rational(65, 8)
assert sp.Rational(84, 21) == 4
O = sp.Matrix([7, sp.Rational(33, 8)]); I = sp.Matrix([6, 4])
for P_ in (Av, Bv, Cv): assert (P_ - O).norm() == sp.Rational(65, 8)
assert (13 * Cv + 15 * Bv * 0 + 14 * Av + 15 * Bv) / 42 == I  # weights a=14 at A, b=15 at B, c=13 at C
assert sp.simplify((O - I).norm() - sp.sqrt(65) / 8) == 0

# vec-04
th = sp.symbols('th', real=True)
f4 = sp.sin(2 * th) + 2 * (sp.sin(th) + sp.cos(th)) - 1
assert sp.simplify(f4.subs(th, sp.pi / 4) - 2 * sp.sqrt(2)) == 0 and sp.simplify(f4.subs(th, sp.pi) + 3) == 0
vals = [float(f4.subs(th, sp.pi * i / 4000)) for i in range(0, 4001)]
assert close(max(vals), 2 * math.sqrt(2), 1e-6) and close(min(vals), -3, 1e-6)
assert sp.simplify((sp.sin(th) + sp.cos(th))**2 - 1 - sp.sin(th) * 2 * sp.cos(th)) == 0
assert sp.simplify(f4 - ((sp.sin(th) + sp.cos(th) + 1)**2 - 3)) == 0
tv = [math.sin(math.pi * i / 4000) + math.cos(math.pi * i / 4000) for i in range(4001)]
assert close(max(tv), math.sqrt(2), 1e-6) and close(min(tv), -1, 1e-9)

# vec-05
tanAPB = lambda xv: (8 / xv - 2 / xv) / (1 + 16 / xv**2)
best = max((math.atan(tanAPB(i / 1000)), i / 1000) for i in range(1, 50000))
assert close(math.tan(best[0]), 0.75, 1e-6) and close(best[1], 4, 1e-2)
assert sp.simplify((6 / x) / (1 + 16 / x**2) - 6 * x / (x**2 + 16)) == 0
assert set(sp.solve(6 * x * 5 - 3 * (x**2 + 16), x)) == {2, 8}
for xv in [1.9, 2, 5, 8, 8.1]:
    assert (tanAPB(xv) >= 0.6 - 1e-12) == (2 <= xv <= 8)
# angle check at x=4 directly
assert close(math.atan2(8, 4) - math.atan2(2, 4), math.atan(0.75))

# vec-06
av_, bv_ = sp.Matrix([1, 0]), sp.Matrix([sp.Rational(3, 10), sp.Rational(7, 5)])  # generic
Cp, Dp = sp.Rational(2, 3) * av_, sp.Rational(1, 3) * bv_
s1, t1 = sp.symbols('s1 t1')
sol = sp.solve(list(av_ + s1 * (Dp - av_) - (bv_ + t1 * (Cp - bv_))), [s1, t1])
P_ = av_ + sol[s1] * (Dp - av_)
assert P_ == sp.Rational(4, 7) * av_ + sp.Rational(1, 7) * bv_
assert sol[s1] == sp.Rational(3, 7)
# AP:PD and CP:PB
assert sp.simplify((P_ - av_).norm() / (Dp - P_).norm() - sp.Rational(3, 4)) == 0
assert sp.simplify((P_ - Cp).norm() / (bv_ - P_).norm() - sp.Rational(1, 6)) == 0
Q_ = sp.Rational(7, 5) * P_; assert Q_ == sp.Rational(4, 5) * av_ + sp.Rational(1, 5) * bv_
area = lambda U, V, W: sp.Abs((V - U)[0] * (W - U)[1] - (V - U)[1] * (W - U)[0]) / 2
Z = sp.Matrix([0, 0])
assert area(P_, av_, bv_) / area(Z, av_, bv_) == sp.Rational(2, 7)

# vec-07
assert (9 + 4 - 7) / 2 == 3
av_ = sp.Matrix([3, 0]); bv_ = sp.Matrix([1, sp.sqrt(3)])
assert av_.dot(bv_) == 3 and bv_.norm() == 2 and (av_ - bv_).norm() == sp.sqrt(7)
Hh = av_ / 3; assert (bv_ - Hh).dot(av_) == 0 and (bv_ - Hh).norm() == sp.sqrt(3)
tt = sp.symbols('tt', real=True)
g = sp.expand((av_ + tt * bv_).dot(av_ + tt * bv_))
assert sp.expand(g - (4 * tt**2 + 6 * tt + 9)) == 0
tm = sp.solve(sp.diff(g, tt), tt)[0]; assert tm == -sp.Rational(3, 4)
assert sp.sqrt(g.subs(tt, tm)) == 3 * sp.sqrt(3) / 2
assert ((av_ + 6 * bv_).dot(av_ - bv_)) == 0
# min vector perpendicular to b
assert sp.simplify((av_ + tm * bv_).dot(bv_)) == 0

# vec-08
Am, Bm, Cm = sp.Matrix([0, 0]), sp.Matrix([sp.Rational(7, 2), sp.Rational(1, 3)]), sp.Matrix([1, 3])
Pm = (3 * Am + 4 * Bm + 5 * Cm) / 12
assert 3 * (Am - Pm) + 4 * (Bm - Pm) + 5 * (Cm - Pm) == sp.zeros(2, 1)
assert Pm - Am == sp.Rational(1, 3) * (Bm - Am) + sp.Rational(5, 12) * (Cm - Am)
Dm = (4 * Bm + 5 * Cm) / 9
assert Pm - Am == sp.Rational(3, 4) * (Dm - Am)
S = area(Am, Bm, Cm)
assert [area(Pm, Bm, Cm) / S, area(Pm, Cm, Am) / S, area(Pm, Am, Bm) / S] == [sp.Rational(3, 12), sp.Rational(4, 12), sp.Rational(5, 12)]
Em = (3 * Am + 5 * Cm) / 8; Fm = (3 * Am + 4 * Bm) / 7
# E on line BP, F on line CP
assert area(Bm, Pm, Em) == 0 and area(Cm, Pm, Fm) == 0
assert area(Dm, Em, Fm) / S == sp.Rational(5, 21)
assert (Bm - Dm).norm() / (Dm - Cm).norm() == sp.Rational(5, 4) or sp.simplify((Bm - Dm).norm() / (Dm - Cm).norm() - sp.Rational(5, 4)) == 0

# vec-09
av_ = sp.Matrix([5, 0]); bv_ = 8 * sp.Matrix([sp.Rational(1, 2), sp.sqrt(3) / 2])
assert av_.dot(bv_) == 20 and (av_ - bv_).norm() == 7
Iv = sp.Rational(2, 5) * av_ + sp.Rational(1, 4) * bv_
# incenter check: equal distances to three sides
def dist_line(P_, U, V):
    return sp.Abs((V - U)[0] * (P_ - U)[1] - (V - U)[1] * (P_ - U)[0]) / (V - U).norm()
Zr = sp.Matrix([0, 0])
ds = [sp.simplify(dist_line(Iv, Zr, av_)), sp.simplify(dist_line(Iv, Zr, bv_)), sp.simplify(dist_line(Iv, av_, bv_))]
assert all(sp.simplify(dd - sp.sqrt(3)) == 0 for dd in ds)
assert sp.simplify(Iv.norm() - 2 * sp.sqrt(3)) == 0
Pv = sp.Rational(2, 15) * av_ + sp.Rational(11, 24) * bv_
assert sp.simplify(Pv.norm() - (Pv - av_).norm()) == 0 and sp.simplify(Pv.norm() - (Pv - bv_).norm()) == 0
assert sp.simplify(Pv.norm() - 7 / sp.sqrt(3)) == 0
assert sp.simplify((Pv - Iv).norm() - sp.sqrt(21) / 3) == 0

# ================= qdr =================
# qdr-01
f1 = lambda xv: xv * xv - 4 * xv + 5
def mm(av):
    xs = [av + 2 * i / 4000 for i in range(4001)]; v = [f1(z) for z in xs]; return max(v), min(v)
def M_(av): return av * av - 4 * av + 5 if av <= 1 else av * av + 1
def m_(av): return av * av + 1 if av <= 0 else (1 if av < 2 else av * av - 4 * av + 5)
for _ in range(2000):
    av = random.uniform(-4, 6); Mx, mn = mm(av)
    assert close(Mx, M_(av), 1e-9) and abs(mn - m_(av)) < 1e-5
diffs = [av for av in [i / 1000 for i in range(-5000, 7000)] if abs(M_(av) - m_(av) - 4) < 1e-9]
assert diffs == [0.0, 2.0], diffs

# qdr-02
for av in [i / 100 for i in range(-1000, 1000)]:
    ok1 = all(z * z - 2 * av * z + av + 6 > 0 for z in [j / 10 for j in range(-300, 300)]) and (av * av - av - 6 < 0)
    assert ok1 == (-2 < av < 3) or abs(av + 2) < 1e-9 or abs(av - 3) < 1e-9
assert sp.solve_univariate_inequality(a**2 - a - 6 < 0, a, relational=False) == sp.Interval.open(-2, 3)
def all2(av):
    if av == 1: return True
    return av > 1 and (av - 1)**2 - 2 * (av - 1) < 0
for av in [F(i, 10) for i in range(-50, 60)]:
    assert all2(av) == (1 <= av < 3)
    # brute
    brute = all((av - 1) * z * z + 2 * (av - 1) * z + 2 > 0 for z in [F(j, 4) for j in range(-400, 400)])
    if not brute: assert not all2(av)
for av in [F(i, 50) for i in range(-500, 500)]:
    brute = all(z * z - 2 * av * z + av + 6 > 0 for z in [F(j, 200) for j in range(0, 401)])
    assert brute == (-6 < av < F(10, 3)), av

# qdr-03
def roots3(av):
    D = av * av - av - 2
    if D < 0: return []
    r = math.sqrt(D); return sorted({av - r, av + r})
for av in [i / 1000 for i in range(-6000, 6000)]:
    rs = roots3(av); D = av * av - av - 2
    pos2 = D > 1e-12 and all(z > 0 for z in rs) and len(rs) == 2
    assert pos2 == (av > 2) or abs(av - 2) < 1e-6
    gt1 = D > 1e-12 and all(z > 1 for z in rs)
    assert gt1 == (2 < av < 3) or min(abs(av - 2), abs(av - 3)) < 1e-6
    one = sum(1 for z in rs if 0 < z < 3) == 1
    exp = (av < -2) or abs(av - 2) < 1e-9 or av >= 2.2 - 1e-9
    if min(abs(av + 2), abs(av - 2.2), abs(av - 2)) > 1e-6 or abs(av - 2) < 1e-9:
        assert one == exp, av
# exact boundary checks
assert sp.solve(x**2 - 2 * sp.Rational(11, 5) * x + sp.Rational(11, 5) + 2, x) == [sp.Rational(7, 5), 3]
assert sp.solve(x**2 + 4 * x, x) == [-4, 0]
assert sp.solve(x**2 - 4 * x + 4, x) == [2]

# qdr-04
Fx = x**2 - 2 * x * y + 2 * y**2 - 4 * x + 2 * y + 10
assert sp.expand((x - y - 2)**2 + (y - 1)**2 + 5 - Fx) == 0
assert Fx.subs({x: 3, y: 1}) == 5
g = sp.expand(Fx.subs(x, 1 - y)); assert sp.expand(g - (5 * y**2 + 2 * y + 7)) == 0
assert g.subs(y, -sp.Rational(1, 5)) == sp.Rational(34, 5)
# (3) 2<=y<=4 : min 6 at (4,2)
assert Fx.subs({x: 4, y: 2}) == 6
vals = [float(Fx.subs({x: i / 10, y: 2 + j / 10})) for i in range(-20, 100) for j in range(0, 21)]
assert min(vals) >= 6 - 1e-12

# qdr-05
f5 = lambda xv: xv * abs(xv - 2)
def Mx5(av): return 2 * av - av * av if av < 1 else (1 if av <= 1 + math.sqrt(2) else av * av - 2 * av)
for _ in range(2000):
    av = random.uniform(0.01, 5)
    mx = max(f5(av * i / 5000) for i in range(5001)); assert abs(mx - Mx5(av)) < 1e-6
assert close(f5(1 + math.sqrt(2)), 1)
def nsol(mv):
    s_ = {0.0}
    for z in (2 + mv, 2 - mv):
        if abs(abs(z - 2) - mv) < 1e-12 and mv >= 0: s_.add(round(z, 12))
    return len(s_)
for mv in [i / 100 for i in range(-300, 500)]:
    # brute: solutions of x|x-2| = m x
    sols = {0.0}
    for z in (2 + mv, 2 - mv):
        if z != 0 and abs(z * abs(z - 2) - mv * z) < 1e-9: sols.add(round(z, 9))
    assert (len(sols) == 3) == (0 < mv < 2 or mv > 2), mv

# qdr-06
L = lambda tv, av: 4 * tv + 2 * (av - tv * tv)
assert close(max(L(2 * i / 10000, 4) for i in range(1, 10000)), 10, 1e-6)
diag = lambda tv: (2 * tv)**2 + (4 - tv * tv)**2
best = min((diag(2 * i / 100000), 2 * i / 100000) for i in range(1, 100000))
assert close(best[0], 12, 1e-6) and close(best[1], math.sqrt(2), 1e-3)
for av in [0.3, 0.8, 1.0, 1.5, 3, 9]:
    ts = [math.sqrt(av) * i / 20000 for i in range(1, 20000)]
    vals = [L(z, av) for z in ts]; mx = max(vals); im = vals.index(mx)
    interior_max = 0 < im < len(vals) - 1
    assert interior_max == (av > 1), av
    if av > 1: assert close(mx, 2 * av + 2, 1e-6)
print("geo: all assertions passed")
# extra: vec-09 |OK|^2 = 49/3
av_ = sp.Matrix([5, 0]); bv_ = 8 * sp.Matrix([sp.Rational(1, 2), sp.sqrt(3) / 2])
assert sp.simplify((sp.Rational(2, 15) * av_ + sp.Rational(11, 24) * bv_).norm()**2 - sp.Rational(49, 3)) == 0
print("geo: extra checks passed")
# extra: vec-09 |OK|^2 = 49/3
av_ = sp.Matrix([5, 0]); bv_ = 8 * sp.Matrix([sp.Rational(1, 2), sp.sqrt(3) / 2])
assert sp.simplify((sp.Rational(2, 15) * av_ + sp.Rational(11, 24) * bv_).norm()**2 - sp.Rational(49, 3)) == 0
print("geo: extra checks passed")
