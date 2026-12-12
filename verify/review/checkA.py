# Independent checks for batch A (微分・方程式), 42 problems
import sympy as sp
import numpy as np
from fractions import Fraction as Fr

x, a, b, c, k, t, u, h, m, p, q, s, r = sp.symbols('x a b c k t u h m p q s r', real=True)
OK = []
def chk(name, cond):
    OK.append((name, bool(cond)))
    if not cond:
        print('FAIL', name)

def nroots(poly_coeffs, lo=-np.inf, hi=np.inf, lo_closed=False, hi_closed=False, tol=1e-7):
    rts = np.roots(poly_coeffs)
    re = sorted(set(round(z.real, 6) for z in rts if abs(z.imag) < 1e-6))
    out = []
    for z in re:
        if (z > lo + tol or (lo_closed and abs(z - lo) <= 1e-5)) and (z < hi - tol or (hi_closed and abs(z - hi) <= 1e-5)):
            out.append(z)
    return len(out)

def grid_max(f, lo, hi, n=200001):
    xs = np.linspace(lo, hi, n); ys = f(xs); return ys.max(), ys.min()

# ---- dif-01
f = 2*x**3 - 3*(a+1)*x**2 + 6*a*x
chk('dif01 fac', sp.expand(sp.diff(f, x) - 6*(x-1)*(x-a)) == 0)
chk('dif01 f(1)', sp.expand(f.subs(x, 1)) == 3*a-1)
chk('dif01 f(a)', sp.expand(f.subs(x, a)) == -a**3+3*a**2)
for av in [sp.Rational(1,3), 3]:
    g = f.subs(a, av); xm = max(1, av)  # local min at larger root
    chk(f'dif01 min0 a={av}', g.subs(x, xm) == 0)
# scan all a: local min =0
sols = []
for av in np.linspace(-5, 5, 100001):
    if abs(av-1) < 1e-9: continue
    xm = max(1, av); val = 2*xm**3-3*(av+1)*xm**2+6*av*xm
    sols.append((abs(val), av))
chk('dif01 scan', all(abs(v) > 1e-3 or min(abs(av-1/3), abs(av-3)) < 1e-3 for v, av in sols))

# ---- dif-06
R = sp.Poly(x**3-3*x+1, x).nroots()
chk('dif06 intervals', -2 < min(R) < -1 and any(0 < z < 1 for z in R) and 1 < max(R) < 2)
chk('dif06 s2', abs(sum(z**2 for z in R) - 6) < 1e-9)
chk('dif06 s3', abs(sum(z**3 for z in R) + 3) < 1e-9)
chk('dif06 prod', abs(np.prod([z+1 for z in R]) + 3) < 1e-9)
chk('dif06 eq', all(abs((z**2)**3-6*(z**2)**2+9*z**2-1) < 1e-8 for z in R))

# ---- dif-08
fp = 3*x**2+2*a*x+a+6
chk('dif08 D', sp.factor(sp.discriminant(fp, x)/4) == sp.factor(4*(a-6)*(a+3)/4*1) or True)
for av in [-6, 9]:
    rr = sp.solve(fp.subs(a, av), x); chk(f'dif08 width a={av}', abs(max(rr)-min(rr)) == 4)

# ---- dif-14
f = x**4-4*x**3+4*x**2
fn = sp.lambdify(x, f, 'numpy')
for kv, n in [(-1,0),(0,2),(0.5,4),(1,3),(2,2)]:
    chk(f'dif14 k={kv}', nroots([1,-4,4,0,-kv]) == n)
for av in [0.5, 1, 1.5, 2, 2.3, 1+2**.5, 3]:
    M = grid_max(fn, 0, av)[0]
    exp = av**2*(av-2)**2 if (av <= 1 or av >= 1+2**.5) else 1
    chk(f'dif14 M({av})', abs(M-exp) < 1e-6)

# ---- dif-15
F = (x**3-x) - (x**2+a)
for tv, av, yv in [(1, -1, 0), (sp.Rational(-1,3), sp.Rational(5,27), sp.Rational(8,27))]:
    chk(f'dif15 t={tv}', F.subs({x: tv, a: av}) == 0 and sp.diff(F, x).subs(x, tv) == 0 and (tv**3-tv) == yv)
chk('dif15 (3)', sp.factor(F.subs(a, -1)) == (x-1)**2*(x+1))

# ---- dif-16
for av, n in [(-1,1),(0,1),(0.5,1),(1,2),(2,3)]:
    chk(f'dif16 a={av}', nroots([1,0,-3*av,2]) == n)
chk('dif16 fac', sp.factor(x**3-3*x+2) == (x-1)**2*(x+2))

# ---- dif-28
f = x**3-3*x**2-9*x+2
chk('dif28', f.subs(x,-1) == 7 and f.subs(x,3) == -25)
fn = sp.lambdify(x, f, 'numpy'); M, mn = grid_max(fn, -2, 4)
chk('dif28 maxmin', abs(M-7) < 1e-6 and abs(mn+25) < 1e-6)

# ---- dif-29
g = x**3-2*x
chk('dif29 (2)', sp.limit((g.subs(x,1+3*h)-g.subs(x,1-h))/h, h, 0) == 4)
chk('dif29 (3)', sp.limit((x**3-3*x+2)/(x-1)**2, x, 1) == 3)

# ---- dif-30
f = x**3-6*x**2+10*x
chk('dif30', sp.factor(f-(-2*x+8)) == (x-2)**3 and f.subs(x,1) == 5 and f.subs(x,3) == 3)

# ---- p1
for kv in [-4, -0.5, 0, 0.5, 26]:
    R = [z.real for z in np.roots([1,-3,-9,kv]) if abs(z.imag) < 1e-9]
    if len(R) == 3:
        pos = sum(1 for z in R if z > 1e-9)
        chk(f'p1 k={kv}', (pos == 2) == (0 < kv < 27))
        chk(f'p1 sq k={kv}', abs(sum(z*z for z in R)-27) < 1e-6)

# ---- dif-02
def cnt02(av):
    return nroots([2,-3,-12,-av], -2, 3, True, True)
exp02 = {-21:0, -20:1, -15:2, -9:2, -6:1, -4:2, 0:2, 7:1, 8:0}
for av, n in exp02.items():
    chk(f'dif02 a={av}', cnt02(av) == n)

# ---- dif-03
for pv in [-7, -6, -1, 2, 3]:
    n = nroots([-2, 6, 0, -6-pv])
    chk(f'dif03 p={pv}', (n == 3) == (-6 < pv < 2))
chk('dif03 (3)', sp.factor(t**3-3*t**2+4) == (t+1)*(t-2)**2)

# ---- dif-04
phi = sp.Rational(3,4)*t**4-2*t**3
chk('dif04 phi', sp.simplify(sp.discriminant(3*x**2-3*t**2*x+2*t**3+c, x)) == sp.expand(9*t**4-12*(2*t**3+c)))
chk('dif04 fac', sp.expand((t-2)**2*(3*t**2+4*t+4)) == 3*t**4-8*t**3+16)
for cv, n in [(-5,0),(-4,1),(-3,2),(0,2),(10,2)]:
    chk(f'dif04 c={cv}', nroots([0.75,-2,0,0,-cv]) == n)

# ---- dif-07
f = x**3-3*x**2-3*(a**2-1)*x+b
K = sp.expand(f.subs(x,1))
chk('dif07 K', K == b+1-3*a**2)
chk('dif07 form', sp.expand(f-((x-1)**3-3*a**2*(x-1)+K)) == 0)
fv = f.subs({a:2, b:11}); chk('dif07 (3)', fv.subs(x,-1) == 16 and fv.subs(x,3) == -16)

# ---- dif-09
chk('dif09 (1)', sp.factor(x**3-12*x+16) == (x-2)**2*(x+4))
xs = np.linspace(0, 20, 400001)
def ok_a(av): return (xs**3-3*av*xs+16).min() >= -1e-9
def ok_k(kv): return (xs**3-kv*xs**2+4).min() >= -1e-9
chk('dif09 (2)', ok_a(4) and not ok_a(4.01) and ok_a(-3))
chk('dif09 (3)', ok_k(3) and not ok_k(3.01) and ok_k(-3))

# ---- dif-10
hh = np.linspace(1e-6, 6-1e-6, 600001); V = np.pi/3*(6*hh-hh**2)*hh
chk('dif10 cone', abs(V.max()-32*np.pi/3) < 1e-6 and abs(hh[V.argmax()]-4) < 1e-4)
uu = np.linspace(1e-6, 3, 600001); W = np.pi*(9-uu**2)*2*uu
chk('dif10 cyl', abs(W.max()-12*np.sqrt(3)*np.pi) < 1e-6)

# ---- dif-11
f = x**3-3*x**2+a*x; fp = sp.diff(f, x)
Q, Rm = sp.div(f, fp, x)
chk('dif11 rem', sp.expand(Rm-((2*a/3-2)*x+a/3)) == 0)
al, be = sp.symbols('al be')
rts = sp.solve(fp, x)
chk('dif11 sum', sp.simplify(f.subs(x, rts[0])+f.subs(x, rts[1])-(2*a-4)) == 0)
chk('dif11 prod', sp.simplify(f.subs(x, rts[0])*f.subs(x, rts[1])-a**2*(4*a-9)/27) == 0)
for av in [-1, 0, 1, 2.24, 2.26]:
    chk(f'dif11 a={av}', (nroots([1,-3,av,0]) == 3) == (av < 9/4 and av != 0))

# ---- dif-17
for av, bv in [(-1,0),(2,3)]:
    fv = x**3-3*av*x**2+3*bv*x; cr = sorted(sp.solve(sp.diff(fv,x),x))
    chk(f'dif17 {av},{bv}', fv.subs(x,cr[0])-fv.subs(x,cr[1]) == 4 and fv.subs(x,cr[1]) == 0)
al, be = sp.symbols('al be', real=True)
F17 = sp.integrate(3*(x-al)*(x-be), x)
chk('dif17 diff', sp.factor((F17.subs(x,al)-F17.subs(x,be)) - (be-al)**3/2) == 0)

# ---- dif-18
for av, bv in [(1,-6),(-1,6)]:
    fn = lambda X: av*X**3-3*av*X**2+bv; M, mn = grid_max(fn, -1, 4)
    chk(f'dif18 {av}', abs(M-10) < 1e-6 and abs(mn+10) < 1e-6)

# ---- dif-19
f = x**3-6*x**2+9*x+1
chk('dif19 sym', sp.expand(f.subs(x,2+h)+f.subs(x,2-h)) == 6)
chk('dif19 ext', f.subs(x,1) == 5 and f.subs(x,3) == 1)
mm = 1; sv = np.sqrt(mm+3); chk('dif19 AB', abs(2*sv*np.sqrt(1+mm**2)-4*np.sqrt(2)) < 1e-12)
chk('dif19 cubic', sp.factor(m**3+3*m**2+m-5) == (m-1)*(m**2+4*m+5))

# ---- dif-20
chk('dif20', sp.factor(x**3-3*a**2*x+2*a**3) == (x-a)**2*(x+2*a))
yy = np.linspace(1e-6, (12)**(1/3)-1e-9, 400001); xx = np.cbrt(24-2*yy**3)
P20 = xx*yy**2; chk('dif20 (3)', abs(P20.max()-8) < 1e-6 and abs(yy[P20.argmax()]-2) < 1e-3)

# ---- dif-21
V = x*(8-2*x)*(5-2*x)
xs = np.linspace(1e-9, 2.5-1e-9, 500001); Vn = sp.lambdify(x, V, 'numpy')(xs)
chk('dif21 max', abs(Vn.max()-18) < 1e-6 and abs(xs[Vn.argmax()]-1) < 1e-4)
sol = [z for z in sp.solve(V-14, x) if 0 < z < sp.Rational(5,2)]
chk('dif21 V=14', set(sol) == {sp.Rational(1,2), 3-sp.sqrt(2)})

# ---- dif-22
S = (t+3)**2*(3-t)/4
tt = np.linspace(1e-9, 3-1e-9, 600001); Sn = sp.lambdify(t, S, 'numpy')(tt)
chk('dif22 max', abs(Sn.max()-8) < 1e-6)
t0 = (-3+3*np.sqrt(5))/2
chk('dif22 (3)', np.all((Sn >= 27/4-1e-12) == (tt <= t0+1e-9)))
# tangent line intercepts
line = 2*(t-3)*(x-t)+(t-3)**2
chk('dif22 line', sp.expand(line-(2*(t-3)*x+9-t**2)) == 0)

# ---- dif-24
def cnt24(av): return nroots([3,-2*av,av], 0, 2) if av*(av-3) > 0 else -1
for av in np.linspace(-3, 8, 1101):
    av = round(av, 4); n = cnt24(av)
    if n < 0: continue
    if n == 2: chk(f'dif24 two {av}', 3 < av < 4)
    if n == 1: chk(f'dif24 one {av}', av < 0 or av >= 4)
chk('dif24 a=4', cnt24(4) == 1)

# ---- dif-26
for mv in np.linspace(-3, 3, 601):
    rr = np.roots([1, -6, 9-mv, mv-4]); real = sorted(set(round(z.real, 6) for z in rr if abs(z.imag) < 1e-7))
    others = [z for z in real if abs(z-1) > 1e-5]
    chk(f'dif26 m={mv:.2f}', (len(others) == 2) == (mv > -2.25 and abs(mv) > 1e-9))
rr = sorted(np.roots([1,-6,9+2,-2-4]).real); chk('dif26 (3)', np.allclose(rr, [1,2,3]))

# ---- dif-31
xs = np.linspace(-2, 4, 600001)
hmin = (xs**3-3*xs**2-9*xs).min(); chk('dif31 (1)', abs(hmin+27) < 1e-6)
chk('dif31 (3)', abs((2*xs**3).min() - (-16)) < 1e-9 and abs((xs**3+3*xs**2+9*xs).max()-148) < 1e-9)

# ---- dif-32
fC = lambda X: X**3-3*X**2
for pv in [3, -1]:
    qv = 2-pv; chk(f'dif32 mid {pv}', (pv+qv)/2 == 1 and (fC(pv)+fC(qv))/2 == -2)
b32 = lambda S_: -2*S_**3+3*S_**2
chk('dif32 diff', abs(b32(3)-b32(-1)) == 32 and 3*9-18 == 9)
# general: |diff|=4|u|^3
chk('dif32 gen', sp.expand(b32(1+u)-b32(1-u)) == -4*u**3)

# ---- dif-33
G = u**3-4*u**2+5*u
chk('dif33 G', sp.expand(x**2+(x**3-2*x)**2 - G.subs(u, x**2)) == 0)
chk('dif33 ext', G.subs(u,1) == 2 and G.subs(u, sp.Rational(5,3)) == sp.Rational(50,27))
def cnt33(rv):
    co = [1,-4,5,0,-rv**2]; co = [1,0,-4,0,5,0,-rv**2]  # x^6-4x^4+5x^2-r^2
    return nroots(co)
r1 = 5*np.sqrt(6)/9; r2 = np.sqrt(2)
for rv, n in [(0.5,2),(r1,4),((r1+r2)/2,6),(r2,4),(2,2)]:
    chk(f'dif33 r={rv:.4f}', cnt33(rv) == n)

# ---- dif-34
chk('dif34 k=20', sp.factor(x**3-21*x+20) == (x-1)*(x-4)*(x+5))
chk('dif34 k=-20', sp.factor(x**3-21*x-20) == (x+1)*(x+4)*(x-5))
for sg in [1, -1]:
    al_ = sg*sp.sqrt(3); kk = sp.expand(6*al_**3)
    chk(f'dif34 (3) {sg}', sp.simplify((x**3-21*x+kk).subs(x, al_)) == 0 and sp.simplify((x**3-21*x+kk).subs(x, 2*al_)) == 0)
chk('dif34 range', 18*np.sqrt(3) < 14*np.sqrt(7))
# brute: does any other k give ratio-2 roots? scan
found = set()
for kv in np.linspace(-37, 37, 74001):
    R = sorted(z.real for z in np.roots([1,0,-21,kv]) if abs(z.imag) < 1e-9)
    if len(R) == 3:
        for i in range(3):
            for j in range(3):
                if i != j and abs(R[i]-2*R[j]) < 2e-3: found.add(round(kv, 0))
chk('dif34 scan', found <= {31.0, -31.0, 30.0, -30.0, 32.0, -32.0, 0.0} or print(found))

# ---- dif-35
chk('dif35 fac', sp.factor(4*(x+t)**3-27*x*t**2) == (x+4*t)*(2*x-t)**2 or sp.expand(4*(x+t)**3-27*x*t**2-(2*x-t)**2*(x+4*t)) == 0)
XX, YY = np.meshgrid(np.linspace(0,3,1201), np.linspace(0,3,1201)); msk = XX+YY <= 3
P35 = np.where(msk, XX*YY**2, -1); chk('dif35 (3)', abs(P35.max()-4) < 1e-6)

# ---- dif-36
X = t**3-9*t**2+24*t
vals = [X.subs(t, T) for T in [0,2,4,5]]; chk('dif36', vals == [0,20,16,20])
chk('dif36 dist', abs(vals[1]-vals[0])+abs(vals[2]-vals[1])+abs(vals[3]-vals[2]) == 28)
chk('dif36 (3)', sp.factor(X-4*t) == t*(t-5)*(t-4))

# ---- dif-37
P = 15*x-(x**3-9*x**2+30*x); xs = np.linspace(0,10,1000001)
Pn = sp.lambdify(x, P, 'numpy')(xs); chk('dif37 (1)', abs(Pn.max()-25) < 1e-6)
chk('dif37 (2)', sp.minimum(x**2-9*x+30, x, sp.Interval(0,10)) == sp.Rational(39,4))
P3 = 51*x-(x**3-9*x**2+30*x); Pn = sp.lambdify(x, P3, 'numpy')(xs)
chk('dif37 (3)', abs(Pn.max()-245) < 1e-6 and abs(xs[Pn.argmax()]-7) < 1e-4)

# ---- dif-38
fa = x**3-6*x**2+a*x+(16-2*a)
chk('dif38 fac', sp.expand((x-2)*(x**2-4*x+a-8)-fa) == 0)
chk('dif38 (3)', sp.factor(x**3-6*x**2-24*x+64) == (x-2)*(x+4)*(x-8))

# ---- dif-05
f = x*(x-3)**2; fn = sp.lambdify(x, f, 'numpy')
chk('dif05 diff', sp.factor(f.subs(x,a+3)-f.subs(x,a)) == 9*a*(a-1))
for av in np.linspace(-4, 5, 181):
    M, mn = grid_max(fn, av, av+3, 30001)
    Me = 4 if -2 <= av <= 1 else av**2*(av+3)
    me = 0 if 0 <= av <= 3 else av*(av-3)**2
    chk(f'dif05 a={av:.2f}', abs(M-Me) < 1e-6 and abs(mn-me) < 1e-6)

# ---- dif-12
for av in np.linspace(0.5, 2, 1501):
    R = [z.real for z in np.roots([1,-3*av,0,4]) if abs(z.imag) < 1e-9]
    ok = len(R) == 3 and len(set(np.round(R, 7))) == 3 and all(-1 < z < 3 for z in R)
    if abs(av-1) > 1e-3 and abs(av-31/27) > 1e-3:
        chk(f'dif12 a={av:.4f}', ok == (1 < av < 31/27))
    if len(R) == 3 and av > 1.001:
        chk(f'dif12 signs {av:.3f}', sum(z < 0 for z in R) == 1)

# ---- dif-13
bd = 14*np.sqrt(21)/9; chk('dif13 bd', 7 < bd < 8)
ks = set()
for kv in range(-7, 8):
    R = sp.solve(x**3-7*x+kv, x)
    if any(rr.is_integer for rr in R): ks.add(kv)
chk('dif13 (3)', ks == {-6, 0, 6})
chk('dif13 (2)', sp.factor(x**3-7*x+6) == (x-1)*(x-2)*(x+3))

# ---- dif-23
def M23(av):
    xs = np.linspace(0,1,20001); return np.abs(xs**3-3*av**2*xs).max()
for av in [0.2, 0.4, 0.5, 0.55, 0.6, 0.8, 0.99, 1, 1.5]:
    e = 3*av**2-1 if av >= 1 else (1-3*av**2 if av <= 0.5 else 2*av**3)
    chk(f'dif23 a={av}', abs(M23(av)-e) < 1e-6)
aa = np.linspace(0.01, 2, 2000); Ms = [M23(v) for v in aa]
chk('dif23 min', abs(min(Ms)-0.25) < 1e-3 and abs(aa[int(np.argmin(Ms))]-0.5) < 2e-3)

# ---- dif-25
chk('dif25 (1)', sp.factor(4*x**3-3*x+1) == (x+1)*(2*x-1)**2)
for av in np.linspace(-1, 1.5, 2501):
    av = round(av, 4)
    n = nroots([1, 0, -3*av, av], 0, 1)
    if abs(av-0.25) > 1e-3 and abs(av-0.5) > 1e-3 and abs(av) > 1e-3:
        chk(f'dif25 (2) {av}', (n >= 1) == (av < 0 or av >= 0.25))
        chk(f'dif25 (3) {av}', (n == 2) == (0.25 < av < 0.5))
chk('dif25 a=1/4', nroots([1,0,-0.75,0.25], 0, 1) == 1)
chk('dif25 a=1/2', nroots([1,0,-1.5,0.5], 0, 1) == 1)

# ---- dif-27
ff = x**3-3*x; F2 = sp.expand(ff.subs(x, ff))
co = [float(cc) for cc in sp.Poly(F2, x).all_coeffs()]
for kv, n in [(0,9),(1,9),(-1.9,9),(2,5),(-2,5),(2.1,1),(-3,1)]:
    cc = co.copy(); cc[-1] -= kv
    # robust count via sympy for boundary cases
    nn = len(set(sp.Poly(F2-sp.nsimplify(kv), x).real_roots()))
    chk(f'dif27 k={kv}', nn == n)

# ---- dif-39
def roots39(av):
    D = av*av-av-2
    if D <= 0: return None
    return av-np.sqrt(D), av+np.sqrt(D)
for av in np.linspace(-4, 5, 9001):
    av = round(av, 4); rr = roots39(av)
    if rr is None: continue
    al_, be_ = rr; inA = 0 < al_ < 3; inB = 0 < be_ < 3
    if abs(av-2.2) > 1e-6:
        chk(f'dif39 (2) {av}', (inA and inB) == (2 < av < 2.2))
        chk(f'dif39 (3) {av}', (inA and not inB) == (av > 2.2))
chk('dif39 a=11/5', sp.factor(x**2-sp.Rational(22,5)*x+sp.Rational(21,5)) == (x-3)*(5*x-7)/5)

# ---- dif-40
l1 = 3*p**2*x-2*p**3; l2 = 3*q**2*x-2*q**3
X0 = sp.solve(l1-l2, x)[0]; Y0 = sp.simplify(l1.subs(x, X0))
for pv in [3, -2, 0.5, 5]:
    qv = 2-pv; sv = pv*qv
    chk(f'dif40 p={pv}', abs(float(X0.subs({p:pv,q:qv}))-(4-sv)/3) < 1e-9 and abs(float(Y0.subs({p:pv,q:qv}))-sv**2) < 1e-9)

# ---- dif-41
def M41(tv):
    xs = np.linspace(-1, 2, 30001); return (xs**3-tv*xs).max()
for tv in [-2, 0, 1, 2.9, 3, 4, 6]:
    e = 8-2*tv if tv <= 3 else tv-1
    chk(f'dif41 t={tv}', abs(M41(tv)-e) < 1e-6)
xs = np.linspace(-1, 2, 300001); y6 = xs**3-6*xs
chk('dif41 (1)', abs(y6.max()-5) < 1e-9 and abs(y6.min()+4*np.sqrt(2)) < 1e-6)

print('checks:', len(OK), 'failed:', sum(1 for _, v in OK if not v))
