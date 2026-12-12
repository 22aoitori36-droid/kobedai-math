# Batch E independent checks (数列, 指数・対数)
from fractions import Fraction as F
from math import log10, log2, floor, isqrt, gcd, comb
import sympy as sp
n,k,m,t,x,y,a=sp.symbols('n k m t x y a')
def P(*s): print(*s)
def first(cond, start=1, lim=10**6):
    for i in range(start,lim):
        if cond(i): return i
def seqgen(a1, f, N):
    s=[None,a1]
    for i in range(1,N): s.append(f(s[i],i))
    return s
def simp(e): return sp.factor(sp.simplify(e))
L2,L3=0.3010,0.4771
T2,T3=log10(2),log10(3)

P('== seq-01')
an=3*n+2; S=sp.summation(an.subs(n,k),(k,1,n)); P(simp(S), first(lambda i: i*(3*i+7)/2>500))
T=sp.summation((3*k+2)*2**k,(k,1,n)); P(sp.simplify(T))
P('== seq-03')
P(simp(sp.summation((3**(k-1)+1)/sp.Integer(2),(k,1,n))))
P('== seq-04')
s=seqgen(3,lambda v,i:3*v-4,30); P(s[1:6], [3**(i-1)+2 for i in range(1,6)])
P(first(lambda i: sum(s[1:i+1])>10000))
P(sp.simplify(sp.summation(3**(k-1)+2,(k,1,n))))
P('== seq-14')
c=[2**i for i in range(1,40) if (2**i+1)%3==0]; P(c[:3], sum(v for v in c if v<=10**4))
P('== seq-15')
P(simp(sp.summation(1/((2*k-1)*(2*k+1)),(k,1,n))), simp(sp.summation(1/(k*(k+1)*(k+2)),(k,1,n))))
P(first(lambda i: (i+1)**0.5-1>=10), 'sqrt(121)-1 =',isqrt(121)-1)
P('== seq-16')
P(sum(i*(i+1) for i in range(1,21)), simp(sp.summation(k**2,(k,1,n))), simp(sp.summation(k*(n+1-k),(k,1,n))))
P('== seq-26')
# a, ar, ar^2 product 8 => ar=2, 2/r+2+2r=7 => r=2, a1=1
P('a_n=2^(n-1)', simp(sp.summation(2**(k-1),(k,1,n))), simp(sp.summation(sp.Rational(1,2)**(k-1),(k,1,n))))
P(simp(sp.summation(2**(k-1),(k,1,n))/sp.summation(sp.Rational(1,2)**(k-1),(k,1,n))))
P('P_n=2^(n(n-1)/2)', first(lambda i: 2**(i*(i-1)//2)>10**10))
P('== seq-27')
d=sp.Rational(20-41,7); a1=41-2*d; P(d,a1, sp.expand(a1+(n-1)*d), sp.expand(sp.summation(a1+(k-1)*d,(k,1,n))))
Ss=[sum(int(a1+(j-1)*d) for j in range(1,i+1)) for i in range(1,40)]; mx=max(Ss); P(mx,[i+1 for i,v in enumerate(Ss) if v==mx])
P(sum(abs(int(a1+(j-1)*d)) for j in range(1,31)), 'S30=',Ss[29], '2S16-S30=',2*Ss[15]-Ss[29])
P('== seq-28')
s=seqgen(1,lambda v,i:v+(-1)**i*i,40); P(s[1:13]); P([sum(s[1:i+1]) for i in range(1,13)])
P('== p5')
s=seqgen(1,lambda v,i:3*v+2**i,40); P(s[1:6], [3**i-2**i for i in range(1,6)]); P([i for i in range(1,40) if s[i]%5==0])
P('== seq-02')
P('first',[ (k-1)**2+1 for k in range(1,5)], 'last',[k*k for k in range(1,5)])
kk=first(lambda k:k*k>=2000); P(kk, 2000-(kk-1)**2)
tot=lambda k: sum(range((k-1)**2+1,k*k+1)); P([tot(k) for k in range(1,5)], [ (2*k-1)*(k*k-k+1) for k in range(1,5)], first(lambda k:tot(k)>10000))
P('== seq-05')
s=seqgen(1,lambda v,i:2*v-i+2,40); P(s[1:8],[2**(i)-2+i for i in range(1,8)][:0]); P(sp.rsolve(sp.Function('f')(n+1)-2*sp.Function('f')(n)+n-2, sp.Function('f')(n), {sp.Function('f')(1):1}))
P(first(lambda i: sum(s[1:i+1])>1000), [sum(s[1:i+1]) for i in range(7,11)])
P('== seq-06')
s=seqgen(4,lambda v,i:2*v+3**i,30); P(s[1:6]); f=sp.Function('f'); g=sp.rsolve(f(n+1)-2*f(n)-3**n,f(n),{f(1):4}); P(g, simp(sp.summation(g.subs(n,k),(k,1,n))))
P('== seq-07')
# S1=2a1-3 => a1=3; a_{n+1}=2a_n+3; a_n=6*2^(n-1)-3=3*2^n-3
P([3*2**i-3 for i in range(1,5)]); P(simp(sp.summation(k*(3*2**k-3),(k,1,n))))
P('== seq-08')
s=seqgen(F(1),lambda v,i:v/(3*v+2),20); P(s[1:5],[F(1,2**(i+1)-3) for i in range(1,5)]); P(first(lambda i: 2**(i+1)-3>1000))
P('== seq-09')
s=seqgen(1,None,1); s=[None,1,4]
for i in range(1,30): s.append(5*s[-1]-6*s[-2])
P(s[1:7],[2**i -3**(i-1)*0 for i in range(1,7)][:0]); g=sp.rsolve(f(n+2)-5*f(n+1)+6*f(n),f(n),{f(1):1,f(2):4}); P(g, simp(sp.summation(g.subs(n,k),(k,1,n))))
P([s[i+1]-2*s[i] for i in range(1,5)],[s[i+1]-3*s[i] for i in range(1,5)])
P('== seq-11')
s=seqgen(F(2),lambda v,i:1-1/v,101); P(s[1:5], sum(s[1:101]))
pr=F(1)
for v in s[1:101]: pr*=v
P(pr)
P('== seq-17')
cnt=lambda N: sum(N*x0-x0*x0+1 for x0 in range(0,N+1)); P(cnt(4),[cnt(i) for i in range(1,6)], simp(sp.summation(n*k-k*k+1,(k,0,n))))
inner=lambda N: sum(max(0,N*x0-x0*x0-1) for x0 in range(1,N)); P([inner(i) for i in range(1,7)], simp(sp.summation(n*k-k*k-1,(k,1,n-1))))
P('== seq-18')
P([ (i*i+i+2)//2 for i in range(1,5)], 'circles b_n=n^2-n+2', 100-10+2)
P('== seq-19')
# b1=1,b_{n+1}=2+2b_n => b_n+2 = 3*2^(n-1) => b_n=3*2^(n-1)-2
s=seqgen(2,lambda v,i:4*v*v,12); P([sp.log(v,2) for v in s[1:6]])
for L in (L2,T2): P(first(lambda i:(3*2**(i-1)-2)*L>100))
P([ (3*2**(i-1)-2) for i in range(1,10)], 100/T2)
P('== seq-20')
s=[None,2]
for i in range(1,20): s.append(2*sum(s[1:i+1])+1)
P(s[1:6]); P([sum(s[1:i+1]) for i in range(1,8)], first(lambda i: sum(s[1:i+1])>1000))
P('== seq-21')
s=seqgen(1,lambda v,i: v+3 if i%2 else 2*v,40); P(s[1:11]); P(sum(s[1:21]))
P([s[2*j-1] for j in range(1,6)],[s[2*j] for j in range(1,6)],[sum(s[1:2*j+1]) for j in range(1,6)])
P('== seq-24')
A=[None]+[F(i*i*2**i,3**i) for i in range(1,60)]; P([float(A[i+1]/A[i]) for i in range(1,8)]); mx=max(A[1:]); P(mx,A.index(mx)); P([i for i in range(1,59) if A[i]>=1][-1]+1)
P('== seq-29')
s=seqgen(F(2),lambda v,i:(4*v-3)/v,40); P(s[1:4]); P(first(lambda i: 3-s[i]<F(1,10**5)))
P('== seq-30')
# side ratio sqrt(1/9+4/9)=sqrt5/3, area ratio 5/9
P('s_n=(5/9)^(n-1)', first(lambda i: F(5,9)**(i-1) < F(1,100)))
U=lambda M: sum(F(4,9)*F(5,9)**(2*j) for j in range(0,M)); P([U(i) for i in range(1,5)],[float(U(i)) for i in range(1,5)], first(lambda i:U(i)>F(5,8)))
P(sp.simplify(sp.summation(sp.Rational(4,9)*sp.Rational(25,81)**(k-1),(k,1,m))))
P('== seq-31')
P(sum(1 for i in range(1,101) if isqrt(5*i+4)**2==5*i+4))
sq=[i for i in range(1,100000) if isqrt(5*i+4)**2==5*i+4]; P(sq[:6], sq[99], sq[100])
P('== seq-32')
A_=lambda N: N*(N+1)*(N+2)//6; B_=lambda N:N*(N+1)*(2*N+1)//6
P([(p,q) for p in range(1,20) for q in range(1,20) if B_(p)+A_(q)==300])
P('== seq-33')
s=seqgen(F(1),lambda v,i:F(i+2,i)*v,20); P(s[1:6]); P([sum(1/s[j] for j in range(1,i+1)) for i in range(1,6)], [F(2*i,i+1) for i in range(1,6)])
b=seqgen(F(1),lambda v,i:(F(i+2)*v+i*(i+1)*(i+2))/i,20); P(b[1:7])
P([F(i*(i+1)*(2*i-1),2) for i in range(1,7)])
P([sum(b[1:i+1]) for i in range(1,7)])
P(sp.factor(sp.summation(k*(k+1)*(2*k-1)/2,(k,1,n))))
P('== seq-34')
s=seqgen(1,lambda v,i:v+2*i,200); S=[None]+[sum(s[1:i+1]) for i in range(1,150)]
P(s[1:6],S[1:8],sp.factor(sp.summation(k*k-k+1,(k,1,n))))
P('odd',[i for i in range(1,30) if S[i]%2]); P('8',[i for i in range(1,50) if S[i]%8==0], sum(1 for i in range(1,101) if S[i]%8==0))
P('== int-31')
P([sum(1 for j in range(1,1000) if isqrt(j)==kk) for kk in range(1,5)])
P([sum(isqrt(j) for j in range(1,mm*mm)) for mm in range(2,6)], sp.factor(sp.summation(k*(2*k+1),(k,1,m-1))), sum(isqrt(j) for j in range(1,2027)))
P('== seq-10')
s=seqgen(F(1,2),lambda v,i:1/(2-v),50); P(s[1:5]); P(all(sum((1-s[j])**2 for j in range(1,i+1))<s[i] for i in range(1,50)))
P('== seq-12')
s=[None,1,3]
for i in range(60): s.append(s[-1]+s[-2])
P('even',[i for i in range(1,40) if s[i]%2==0]); P('4',[i for i in range(1,40) if s[i]%4==0]); P(all(gcd(s[i],s[i+1])==1 for i in range(1,60)))
P('== seq-13')
A=[None,1];B=[None,1]
for i in range(30): A.append(A[-1]+2*B[-1]); B.append(A[-2]+B[-1])
P(A[1:4],B[1:4],all(A[i]**2-2*B[i]**2==(-1)**i for i in range(1,30)))
import mpmath; mpmath.mp.dps=60
P(all(abs(mpmath.mpf(A[i])/B[i]-mpmath.sqrt(2))<mpmath.mpf(1)/(2*B[i]**2) for i in range(1,30)))
P([( (1+sp.sqrt(2))**i + (1-sp.sqrt(2))**i)/2 for i in range(1,4)], [sp.expand(((1+sp.sqrt(2))**i - (1-sp.sqrt(2))**i)/(2*sp.sqrt(2))) for i in range(1,4)])
P('== seq-22')
for N in range(1,6): P(N, sum(comb(N,j) for j in range(0,N+1,2)), sum(j*comb(N,j) for j in range(N+1)), sum(F(comb(N,j),j+1) for j in range(N+1)), F(2**(N+1)-1,N+1), sum(F((-1)**j*comb(N,j),j+1) for j in range(N+1)))
P('== seq-23')
P([i for i in range(1,200) if 2**i>i**3]) ; P([i for i in range(1,20) if 2**i>i**2])
P('== seq-25')
a_=[None,1,3]
for i in range(30): a_.append(a_[-1]+2*a_[-2])
# brute force tilings 2xn with dominoes and 2x2 squares
from functools import lru_cache
def brute(N):
    @lru_cache(None)
    def go(col,mask):  # mask of filled cells in column col (bit0 top, bit1 bottom) and next col
        pass
    # simple recursion on cells
    import itertools
    grid=[[0]*N for _ in range(2)]
    def rec():
        for c in range(N):
            for r in range(2):
                if not grid[r][c]:
                    tot=0
                    # vertical domino
                    if r==0 and not grid[1][c]:
                        grid[0][c]=grid[1][c]=1; tot+=rec(); grid[0][c]=grid[1][c]=0
                    if c+1<N and not grid[r][c+1]:
                        grid[r][c]=grid[r][c+1]=1; tot+=rec(); grid[r][c]=grid[r][c+1]=0
                    if r==0 and c+1<N and not grid[1][c] and not grid[0][c+1] and not grid[1][c+1]:
                        for rr in (0,1):
                            for cc in (c,c+1): grid[rr][cc]=1
                        tot+=rec()
                        for rr in (0,1):
                            for cc in (c,c+1): grid[rr][cc]=0
                    return tot
        return 1
    return rec()
P([brute(i) for i in range(1,8)], a_[1:8], a_[10], [(2**(i+1)+(-1)**i)//3 for i in range(1,11)])
P('== seq-35')
S100=sum(F(1,j*j) for j in range(1,101)); P(float(S100), float(F(3,2)-F(1,101)))
P(all(F(1,kk)-F(1,kk+1)<F(1,kk*kk)<F(2,2*kk-1)-F(2,2*kk+1) for kk in range(2,200)))
P('== seq-36')
mpmath.mp.dps=80; A=mpmath.mpf(3);B=mpmath.mpf(1)
for i in range(1,7):
    P(i, mpmath.nstr(A-B,10), mpmath.nstr(A*B,20)); A,B=(A+B)/2,2*A*B/(A+B)
# bound chain d1=2, d_{n+1}<d_n^2/6
d=F(2)
for i in range(2,7): d=d*d/6; P(i,float(d))
P('== seq-37')
s=seqgen(2,lambda v,i:v*v-v+1,12); P(s[1:7]); P([ (i, len(str(s[i+1]-1))) for i in range(1,9)])
P(first(lambda i: F(1,s[i+1]-1)<F(1,10**20)))
P('== exp-01')
P(sp.solve(4**x-3*2**(x+1)+8,x), sp.solve_univariate_inequality(9**x-4*3**x+3<0,x))
# two distinct positive roots of t^2-2at+a+2
P([av for av in [F(i,4) for i in range(-20,40)] if (lambda D: D>0 and av>0 and av+2>0)(av*av-av-2)][:3])
P('== exp-07')
for l2,l3 in ((L2,L3),(T2,T3)):
    l5=1-l2; l6=l2+l3; e=30*(l2-l3); P(round(l5,4),round(l6,4),e, 10**(e-floor(e)), first(lambda i:i*(l6-1)<-3))
P(float(F(2,3)**30))
P('== exp-10')
P(sp.solve((x-1)*(x+2)-4,x), sp.solve((x+3)**2-(x+9),x))
P('== exp-02')
P(sp.expand((t-2)*(t+3)))
P('== exp-03')
for l2,l3 in ((L2,L3),(T2,T3)):
    e=50*(l2+l3); P(e, 10**(e-floor(e)), first(lambda i:i*(l3-l2)>5))
P(len(str(6**50)), str(6**50)[0], first(lambda i:F(2,3)**i<F(1,10**5)))
P('== exp-06')
for av in [F(i,2) for i in range(-4,12)]:
    tt=[2+F(j,1000) for j in range(0,10000)]; P(av, min(v*v-2*av*v-2 for v in tt), (2-4*av if av<=2 else -av*av-2))
P('== exp-09')
for av in [-1,0,1,2,4,5]:
    r=[z for z in sp.real_roots(t**3-6*t**2+9*t-av) if z>0]; P(av, sorted(set(r)))
P('== exp-11 (3)')
P(sp.solve(sp.Eq(x**3,3*x),x))
P('== exp-12')
for l2,l3 in ((L2,L3),(T2,T3)):
    l108=2*l2+3*l3-2; P(l108, first(lambda i: i/30*l2>=2), first(lambda i:i*l108>=l2), first(lambda i:i*l108>=l3))
P(first(lambda i: F(1,2)**F(i,30)<=0.01 if False else 0.5**(i/30)<=0.01), first(lambda i:1.08**i>=2), first(lambda i:135*(1.08**i-1)>=270))
P([round(sum(10*1.08**j for j in range(1,i+1)),4) for i in range(1,4)], [round(135*(1.08**i-1),4) for i in range(1,4)])
P('== exp-14')
Ys=[F(j,300) for j in range(0,601)]
v=[((6-3*Y)*Y,Y) for Y in Ys]; P(max(v),min(v)); v=[((5-3*Y)*(Y+1),Y) for Y in Ys]; P(max(v),min(v))
P('== exp-04')
P([(mm,nn) for mm in range(1,80) for nn in range(1,60) if 3**nn-2**mm==1])
P('== exp-13')
P(2**33<3**21<2**34, 21*log2(3))
cnts=[sum(1 for mm in range(1,200) if 3**nn<2**mm<3**(nn+1)) for nn in range(1,21)]; P(cnts, cnts.count(2), [i+1 for i,c in enumerate(cnts) if c==2])
