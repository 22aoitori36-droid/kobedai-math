# Independent checks for batch F (図形と方程式)
import math, itertools, random
import numpy as np
from sympy import *
x, y, t, k, m, a, b, s = symbols('x y t k m a b s', real=True)
random.seed(1); np.random.seed(1)

def hdr(n): print('\n=====', n)

hdr('fig-01')
th = np.linspace(0, 2*np.pi, 2000); P = np.c_[2*np.cos(th), 2*np.sin(th)]
M = (P + [6, 0]) / 2; print('M on (x-3)^2+y^2=1:', np.allclose((M[:,0]-3)**2+M[:,1]**2, 1))
G = (P + [6, 0] + [0, 3]) / 3; print('G on (x-2)^2+(y-1)^2=4/9:', np.allclose((G[:,0]-2)**2+(G[:,1]-1)**2, 4/9))
d = np.hypot(G[:,0], G[:,1]); print('OG max/min', d.max(), d.min(), math.sqrt(5)+2/3, math.sqrt(5)-2/3)
print('dist O to AB', 6/math.sqrt(5))

hdr('fig-05')
V = [(0,0),(3,0),(2,3),(0,4)]
print('x+y at vertices', [p[0]+p[1] for p in V])
for av in [0.49,0.5,0.51,1,2.99,3,3.01]:
    vals = [av*p[0]+p[1] for p in V]; mx = max(vals)
    print(av, 'unique max at (2,3)?', vals.count(mx)==1 and vals[2]==mx)

hdr('fig-07')
area = Rational(3,2)*(-t**2+t+2); print('area max', maximum(area, t, Interval.open(-1,2)), 'at', solve(diff(area,t),t))
print('AB', sqrt(18))

hdr('fig-12')
print('A', solve([x-1, x+y-3],[x,y]))
dist = Abs(-k-3)/sqrt((k+1)**2+1)
ks = np.linspace(-5,5,200001); dv = np.abs(-ks-3)/np.sqrt((ks+1)**2+1); print('max dist', dv.max(), ks[dv.argmax()], math.sqrt(5))
print('PQ cond', solve_univariate_inequality((3*k+1)*(-2*k-4) <= 0, k))

hdr('fig-13')
N = 2_000_000; X = np.random.uniform(-2.5,2.5,N); Y = np.random.uniform(-2.5,4.5,N); A = 5*7
in1 = X**2+Y**2<=4; in2 = X**2+(Y-2)**2<=4
print('(1)', A*np.mean(in1&(Y>=1)), 4*math.pi/3-math.sqrt(3))
print('(2)', A*np.mean(in1&in2), 8*math.pi/3-2*math.sqrt(3))
print('(3)', A*np.mean((X**2+Y**2-4)*(X**2+Y**2-4*Y)<=0), 8*math.pi/3+4*math.sqrt(3))

hdr('fig-22')
O=np.array([0,0.]);Aa=np.array([21,0.]);B=np.array([6,8.])
la=np.linalg.norm(B-Aa); lb=np.linalg.norm(B-O); lc=np.linalg.norm(Aa-O)
I=(la*O+lb*Aa+lc*B)/(la+lb+lc); print('sides', lc, lb, la, 'I', I, 'r', 84/24)
s_=(la+lb+lc)/2; T = Aa + (s_-lb)/la*(B-Aa); print('T', T, Rational(147,17), Rational(112,17))

hdr('fig-23')
def ntan(r, d=5, r1=2):
    if d > r+r1: return 4
    if abs(d-(r+r1))<1e-12: return 3
    if abs(r-r1) < d: return 2
    if abs(d-abs(r-r1))<1e-12: return 1
    return 0
for r in [1,3,4,7,8]: print(r, ntan(r))
sl = solve(8*s**2-24*s+15, s); print('slopes', sl)
for v in sl: print(' dist O', simplify(Abs(6*v-8)/sqrt(1+v**2)), 'dist C2', simplify(Abs(v*(3+6)-(4+8))/sqrt(1+v**2)))

hdr('fig-02')
print(solve(Abs(3-k)/sqrt(2)-3,k), solve((3-k)**2-2,k), solve((3-k)**2/2-Rational(9,2),k))

hdr('fig-03')
print('PQ len', 2*sqrt(10-5)); circ = x**2+y**2-10-2*(x+2*y-5); print(expand(circ), circ.subs({x:3,y:3}))

hdr('fig-04')
print('M locus check', simplify(((2*t)**2-2*(t-1))/2 - (2*t**2-t+1)))
# line AB: y=2t x - (t-1)
print('fixed pt', solve([2*x-1, 1-y],[x,y]))

hdr('fig-08')
sol = solve([x**2+y**2-5, 3*x+y-5],[x,y]); print('contacts', sol)
print('slopes chord', solve(7*m**2-6*m-1, m))

hdr('fig-09')
print(expand((x+2)**2+y**2-4*((x-4)**2+y**2)))
print('angle', math.degrees(math.asin(4/8)), 'P check', (4-6)**2+12)

hdr('fig-10')
# brute force a+2b over D
best=[1e9,-1e9]
for av in np.linspace(-2,2,801):
    for bv in np.linspace(-1.5,1.5,601):
        if av*av-4*bv>0 and -2<av<2 and 1-av+bv>0 and 1+av+bv>0:
            v=av+2*bv; best=[min(best[0],v),max(best[1],v)]
print('a+2b range approx', best)
# a=1 check b range
bs=[bv for bv in np.linspace(-1,1,20001) if 1-4*bv>0 and bv>0 and 2+bv>0]; print('a=1 b in', min(bs), max(bs))

hdr('fig-14')
def count14(av):
    pts=set()
    for yv in np.roots([1,-(2*av-1),av*av-1]):
        if abs(yv.imag)<1e-9 and yv.real>-1e-12:
            yy=max(yv.real,0)
            for xx in {round(math.sqrt(yy),9), round(-math.sqrt(yy),9)}: pts.add((xx,round(yy,9)))
    return len(pts)
for av in [-2,-1,-0.5,0,0.5,1,1.1,1.25,1.3]: print(av, count14(av))

hdr('fig-15')
Px=(3-m**2)/(1+m**2); Py=4*m/(1+m**2); print('circle', simplify((Px-1)**2+Py**2))
ms=np.linspace(1,1e5,2000001); xs=(3-ms**2)/(1+ms**2); ys=4*ms/(1+ms**2); print('len m>=1', np.sum(np.hypot(np.diff(xs),np.diff(ys))), math.pi)

hdr('fig-16')
print(solve(-a**2+2*a+2,a), solve_univariate_inequality((a+1)**2 <= -a**2+2*a+2, a))

hdr('fig-17')
V=[(Rational(3,5),Rational(11,5)),(5,0),(Rational(4,3),Rational(11,3))]
print([p[1]/p[0] for p in V],[p[0]**2+p[1]**2 for p in V])
best=[1e9,-1e9,1e9,-1e9]
for xv in np.linspace(0,5.5,1101):
    for yv in np.linspace(-0.5,4,901):
        if xv+2*yv>=5-1e-12 and yv<=2*xv+1+1e-12 and xv+yv<=5+1e-12:
            r=yv/xv; q=xv*xv+yv*yv; best=[min(best[0],r),max(best[1],r),min(best[2],q),max(best[3],q)]
print(best)

hdr('fig-18')
Kc=(2,Rational(1,2)); print('R', sqrt(4+Rational(7,2)**2)); H=(0,3); Gc=(Rational(4,3),Rational(4,3))
print('KG',(Gc[0]-Kc[0],Gc[1]-Kc[1]),'GH',(H[0]-Gc[0],H[1]-Gc[1]))

hdr('fig-19')
print(solve(8*m**2-12*m+3,m)); m1,m2=solve(8*m**2-12*m+3,m); print('tan', simplify(Abs(m1-m2)/(1+m1*m2)))
print(solve(17*m**2-24*m+7,m))

hdr('fig-24')
ts=np.linspace(-5,5,2000001)
d1=np.hypot(ts,ts**2-2); print('(1)', d1.min(), math.sqrt(7)/2, ts[d1.argmin()])
for av in [-1,0,0.3,0.5,1,3]:
    dd=np.hypot(ts,ts**2-av).min(); f = math.sqrt(4*av-1)/2 if av>=0.5 else abs(av); print(' a',av,dd,f)
print('(3) factor', factor(t**4+t**2-6*t+4)); d3=np.hypot(ts-3,ts**2); print(d3.min(), ts[d3.argmin()])

hdr('fig-25')
def refl(p, k):
    u=np.array([1,k])/math.hypot(1,k); p=np.array(p,float); return 2*np.dot(p,u)*u-p
print("C' center", refl((5,0),0.5), 'min PQ', 2*math.sqrt(5)-2)
for kv in [1/3,1,3]: print(kv, refl((5,0),kv))

hdr('fig-26')
for c in [(6,2),(-6,-2),(-2/3,2),(2/3,-2)]: print(c, abs(c[1]), abs(3*c[0]-4*c[1])/5)

hdr('fig-27')
print(solve([x**2+y**2-8,x+y-2],[x,y]))
N=2_000_000; X=np.random.uniform(-3,3,N);Y=np.random.uniform(-3,3,N); D=X**2+Y**2<=8
print('(2)',36*np.mean(D&(X+Y>=2)), 8*math.pi/3-2*math.sqrt(3))
print('(3)',36*np.mean(D&((X+Y-2)*(Y-X)>=0)), 4*math.pi)

hdr('fig-29')
print(sqrt(0+9-1), sqrt(36+9-13)); print(solve(x**2-4*x+1,x))

hdr('fig-30')
pts=[(i,j) for i in range(0,7) for j in range(0,8) if 2*i+3*j<=21 and 5*i+2*j<=30]
mx=max(3*i+4*j for i,j in pts); print('int max', mx, [p for p in pts if 3*p[0]+4*p[1]==mx]); print('cont max', Rational(324,11))

hdr('p4')
pv=np.random.uniform(-3,3,10); qv=-1/(4*pv); print('intersection y', pv*qv, 'mid on y=2x^2+1/4', np.allclose((pv**2+qv**2)/2, 2*((pv+qv)/2)**2+0.25))

hdr('fig-06')
def brange(av):
    ts=np.linspace(-1,2,30001); bs=2*ts*av-ts**2; return bs.min(), bs.max()
for av in [-2,-1,0,0.5,1,2,3]:
    lo = 4*av-4 if av<=0.5 else -2*av-1; hi = (-2*av-1) if av<-1 else (av*av if av<=2 else 4*av-4)
    print(av, brange(av), (lo,hi))

hdr('fig-11')
print('perim', math.hypot(2,6), 'P', 10/3, 'Q', 2.5)
Rs=np.linspace(-50,50,1000001); dif=np.abs(np.hypot(Rs-4,Rs-2)-np.hypot(Rs-6,Rs-1)); print('max|AR-BR|', dif.max(), Rs[dif.argmax()], math.sqrt(5), 8/3)

hdr('fig-20')
def N_(n): return sum(1 for X_ in range(0,n+1) for Y_ in range(0,n*n+1) if X_*X_<=Y_<=n*X_)
for n in range(1,8): print(n, N_(n), (n+1)*(n*n-n+6)//6, 'N>=2S', N_(n)>=2*Fraction(n**3,6) if False else N_(n)*3>=n**3)

hdr('fig-21')
G=np.array([2,1.]);
def segd(P,Q):
    ts=np.linspace(0,1,100001)[:,None]; pts=P+ts*(Q-P); d=np.linalg.norm(pts-G,axis=1); return d.min(), d.max()
Os=np.array([0,0.]);As=np.array([6,0.]);Bs=np.array([0,3.])
segs=[segd(Os,As),segd(Os,Bs),segd(As,Bs)]; print(segs)
lo=max(s_[0] for s_ in segs); hi=min(s_[1] for s_ in segs); print('k range', 30+3*lo**2, 30+3*hi**2)

hdr('fig-28')
N=1_000_000; X=np.random.uniform(0.5,3.5,N); Y=np.random.uniform(-1.5,3.5,N)
dmin=np.where(Y<0,np.hypot(X-2,Y),np.where(Y>2,np.hypot(X-2,Y-2),np.abs(X-2)))
dmax=np.maximum(np.hypot(X-2,Y),np.hypot(X-2,Y-2))
print('area', 15*np.mean((dmin<=1)&(dmax>=1)), math.pi+4)
print('(2)', solve(Abs(2-a/2)/sqrt(2)-1,a))

hdr('fig-31')
sols=solve([y-x**2+4, x-y**2+4],[x,y]); print(sols)
print([simplify(p[0]**2+p[1]**2-p[0]-p[1]-8) for p in sols])
pts=[(float(p[0]),float(p[1])) for p in sols]; c=(0.5,0.5); pts.sort(key=lambda p: math.atan2(p[1]-c[1],p[0]-c[0]))
ar=0.5*abs(sum(pts[i][0]*pts[(i+1)%4][1]-pts[(i+1)%4][0]*pts[i][1] for i in range(4))); print('area', ar, math.sqrt(221))
