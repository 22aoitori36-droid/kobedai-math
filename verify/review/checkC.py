# Independent checks for batch C (整数・論証)
from math import gcd, comb, isqrt, log2, factorial
from fractions import Fraction as F
from sympy import divisors, divisor_count, divisor_sigma, isprime, factorint, primerange, totient, n_order, symbols, Rational, solve, Poly, factor, expand, sqrt, nsimplify
import itertools
def P(*a): print(*a)
def issq(n): return n>=0 and isqrt(n)**2==n
# int-01
P('int-01',[pow(2,n,7) for n in range(1,7)], pow(2,100,7), [n for n in range(1,30) if (2**n+4**n+1)%7==0][:10])
# int-02
N=720; d=divisors(N); P('int-02',factorint(N),len(d),sum(d),[x for x in d if issq(x)],sum(x for x in d if issq(x)))
# int-04
def tob(n,b):
    s=''
    while n: s=str(n%b)+s; n//=b
    return s
P('int-04',int('101101',2),tob(100,3),sum(1 for n in range(1,1000) if len(tob(n,5))==3),
  [n for n in range(1,400) if len(tob(n,7))==3 and len(tob(n,5))==3 and tob(n,5)==tob(n,7)[::-1]])
# int-12
P('int-12',set(n*n%4 for n in range(100)), [n for n in range(1,200) if n%4==3 and any(issq(n-x*x) for x in range(isqrt(n)+1))], [int('1'*m) for m in range(2,15) if issq(int('1'*m))])
# int-19
P('int-19',[(a,b) for a in range(1,10) for b in range(10) if int(f'{a}67{b}')%36==0])
# int-21
P('int-21',[(a,b) for a in range(1,400) for b in range(a,400) if gcd(a,b)==12 and a*b//gcd(a,b)==360],
  [(a,228-a) for a in range(1,115) if a*(228-a)//gcd(a,228-a)==720])
# int-22
P('int-22',[p for p in primerange(2,10000) if isprime(p+2) and isprime(p+4)],[p for p in primerange(2,10000) if isprime(p*p+2)],[p for p in primerange(2,10000) if isprime(2*p+1) and isprime(4*p+1)])
# int-24
P('int-24',[n for n in range(1,201) if divisor_count(n)==3],min(n for n in range(1,1000) if divisor_count(n)==12),sum(1 for n in range(1,101) if divisor_count(n)==6))
# int-35
P('int-35',set(p%6 for p in primerange(5,10000)),all((p*p-1)%24==0 for p in primerange(5,10000)),[(p,q) for p in primerange(2,200) for q in primerange(2,p) if p*p-q*q==72])
# int-36
pal4=[n for n in range(1000,10000) if str(n)==str(n)[::-1]]
pal5=[n for n in range(10000,100000) if str(n)==str(n)[::-1]]
P('int-36',all(n%11==0 for n in pal4),len(pal4),sum(pal4),sum(1 for n in pal5 if n%11==0))
# int-37
P('int-37',set(n*n%5 for n in range(10)),set(n**4%5 for n in range(10)),[(x,y) for x in range(-200,201) for y in range(-100,101) if x*x-5*y*y==3],
  [(x,y,z) for x in range(7) for y in range(7) for z in range(7) if x**4+y**4+z**4==2030])
# int-38
P('int-38',set(gcd(n*n+1,n+1) for n in range(1,1000)),[n for n in range(1,30) if gcd(n*n+1,n+1)==2],[n for n in range(1,10000) if (n**3+2)%(n+2)==0])
# p2
P('p2',all((n**3-n)%6==0 and (n**5-n)%30==0 for n in range(-500,500)),all((n**5-n)%240==0 for n in range(-501,501,2)))
# int-03
P('int-03',gcd(1517,1189),[(x,y) for x in range(-100,100) for y in range(-200,200) if 41*x+29*y==1][:5],[(x,y) for x in range(1,60) for y in range(1,80) if 41*x+29*y==2026])
# int-05
P('int-05',all((n*(n+1)*(n+2)*(n+3))%24==0 and issq(n*(n+1)*(n+2)*(n+3)+1) for n in range(1,500)),[n for n in range(1,40) if isqrt(n*(n+1)*(n+2)*(n+3)+1)%5==0])
# int-06
P('int-06',[(x,y) for x in range(1,200) for y in range(1,200) if x*y-3*x-2*y==4],[(x,y) for x in range(1,100) for y in range(1,100) if x*x-y*y==60],
  [(x,y) for x in range(1,200) for y in range(1,200) if F(1,x)+F(2,y)==F(1,3)])
# int-07
a,b=symbols('a b'); P('int-07',solve([a**2+3*b**2-7,2*a*b-4],[a,b]))
# int-08
al=2+sqrt(3); be=2-sqrt(3)
an=[None,4,14]
for n in range(3,12): an.append(4*an[-1]-an[-2])
P('int-08',an[1:8],[expand(al**n+be**n) for n in range(1,6)],int((al**5).evalf(50)),(al**5).evalf(20))
# int-09
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
P('int-09',vp(factorial(30),2),vp(factorial(30),5),min(m for m in range(1,100) if vp(factorial(m),3)>=10))
# int-10
res=[]
for aa in range(-200,201):
    roots=[x for x in range(-10,11) if x**3-2*x**2+aa*x+6==0]
    if roots: res.append((aa,roots))
P('int-10 (2)',res)
x=symbols('x')
for aa,_ in res:
    print('   a=',aa,factor(x**3-2*x**2+aa*x+6))
# int-11
P('int-11',[(x,y,z) for x in range(1,50) for y in range(x,50) for z in range(y,200) if x+y+z==x*y*z],
  [(x,y,z) for x in range(1,50) for y in range(x,50) for z in range(y,200) if F(1,x)+F(1,y)+F(1,z)==1],
  [(x,y,z) for x in range(1,50) for y in range(x,50) for z in range(y,300) if x*y*z==2*(x+y+z)])
# int-14
P('int-14',all((3**(2*n+1)+2**(n+2))%7==0 and (4**n+15*n-1)%9==0 and (5**n+2*3**(n-1)+1)%8==0 for n in range(1,200)))
# int-15
dn=[gcd(n*n+n+5,n+3) for n in range(1,101)]
P('int-15',set(gcd(n*n+n+5,n+3) for n in range(1,10000)),sum(1 for v in dn if v!=1))
# int-20
P('int-20',[(a,b) for a in range(20) for b in range(20) if 7*a+11*b==100],sum(1 for a in range(100) for b in range(100) if 7*a+11*b==500),
  [n for n in range(1,200) if not any((n-11*b)>=0 and (n-11*b)%7==0 for b in range(n//11+1))][-3:])
# int-23
P('int-23',set(gcd(a+b,a*a-a*b+b*b) for a in range(1,200) for b in range(1,200) if gcd(a,b)==1),[(a,b) for a in range(1,300) for b in range(a+1,300) if gcd(a,b)==1 and (a*a-a*b+b*b)%(a+b)==0])
# int-25
P('int-25',[n for n in range(2,10000) if divisor_sigma(n)==2*n])
# int-26
P('int-26',all((a**7-a)%42==0 for a in range(-300,300)),sum(1 for a in range(1,101) if (a**7-a)%84==0), expand((x-1)*x*(x+1)*(x**2+x+1)*(x**2-x+1)))
# int-27
cub=set(n**3%9 for n in range(9)); P('int-27',cub,(2030%9),sorted(set((a+b+c)%9 for a in cub for b in cub for c in cub)),
  all(x%7==0 and y%7==0 for x in range(49) for y in range(49) if (x*x+y*y)%7==0))
# int-28
P('int-28',sum(1 for n in range(1,101) if any(x*x-y*y==n for x in range(1,60) for y in range(1,x))))
# int-29
sols6=[(x,y) for x in range(7,100) for y in range(7,100) if F(1,x)+F(1,y)==F(1,6)]
P('int-29',sols6,len(sols6),min(n for n in range(1,200) if divisor_count(n*n)==15))
# int-30
ones=[bin(n).count('1') for n in range(1,1024)]
P('int-30',bin(2026),bin(2026).count('1'),sum(1 for n in range(1,1024) if bin(n).count('1')==3),sum(n for n in range(1,1024) if bin(n).count('1')==3),sum(ones))
# int-39
def reps(N):
    r=[]
    for k in range(2,2*N):
        if k*(k+1)>2*N: break
        if (2*N)%k==0:
            t=2*N//k-k+1
            if t>0 and t%2==0: r.append((t//2,k))
    return r
P('int-39',reps(105),[m for m in range(0,12) if reps(2**m)],min(N for N in range(1,2000) if len(reps(N))==5))
# int-40
P('int-40',[(p,comb(2*p,p)%(p*p)) for p in primerange(2,60)])
# int-41
aa,bb,cc=symbols('a b c')
cands=[]
for twoa in range(-5,5):
  A=F(twoa,2)
  if not (0<A<1): continue
  # f(1)=A+B+C=3, f(3)=9A+3B+C=10 -> 8A+2B=7
  B=(7-8*A)/2; C=3-A-B
  cands.append((A,B,C,(A+B).denominator==1,C.denominator==1))
P('int-41',all(F(n**3,3)+F(n**2,2)+F(n,6)==(n*(n+1)*(2*n+1))//6 for n in range(-50,50)),cands)
# int-42
def S(a,b,c): return F(1,a)+F(1,b)+F(1,c)
t1=[(a,b,c) for a in range(1,2) for b in range(a,100) for c in range(b,100) if S(a,b,c).denominator==1]
t2=[(a,b,c) for a in range(2,50) for b in range(a,100) for c in range(b,100) if S(a,b,c).denominator==1]
P('int-42',t1,t2,sum(1 for a in range(1,50) for b in range(1,50) for c in range(1,50) if S(a,b,c).denominator==1))
# int-43
P('int-43',divisor_count(factorial(10)),[n for n in range(2,31) if factorial(n)%(n*n)!=0])
# int-44
sol=[]
for n in range(100,1000):
    ds=sorted(str(n)); L=int(''.join(ds[::-1])); Sm=int(''.join(ds))
    assert L-Sm==99*(int(ds[-1])-int(ds[0]))
    if L-Sm==n: sol.append(n)
P('int-44',sol)
# int-46
fr=[F(k,60) for k in range(1,60) if gcd(k,60)==1]
P('int-46',len(fr),sum(fr),len(set(F(a,b) for b in range(2,13) for a in range(1,b))))
# int-13
tr=[(a,b,isqrt(a*a+b*b)) for a in range(1,300) for b in range(1,300) if issq(a*a+b*b)]
P('int-13',all(a%3==0 or b%3==0 for a,b,c in tr),all(a%4==0 or b%4==0 for a,b,c in tr),all(a*b*c%60==0 for a,b,c in tr))
# int-16
A=[None,1,3]
for n in range(3,200): A.append(A[-1]+A[-2])
P('int-16',[A[n]%3 for n in range(1,11)],[n for n in range(1,40) if A[n]%3==0],all(sum(A[1:n+1])==A[n+2]-3 for n in range(1,100)),sum(1 for n in range(1,101) if sum(A[1:n+1])%3==0))
# int-17
P('int-17',[n for n in range(1,100) if issq(n*n+33)],[(x,y) for x in range(-20,21) for y in range(-20,21) if x*x-2*x*y+3*y*y==9])
ms=[]
for r1 in range(-100,101):
    for r2 in range(r1+1,101):
        # r1+r2=m+2, r1r2=3m
        m=r1+r2-2
        if r1*r2==3*m: ms.append((m,r1,r2))
P('   int-17(3)',ms)
# int-18
P('int-18',3**12>2**19,3**5<2**8,len(bin(3**30))-2)
# int-32
P('int-32',solve(2*x**3-3*x**2-11*x+6,x))
ks=set()
for k in range(-1000,1001):
    for p_ in [1,-1,2,-2]:
        for q_ in [1,3]:
            r=F(p_,q_)
            if 3*r**3+k*r**2+r-2==0: ks.add(k)
P('   int-32(3)',sorted(ks))
# int-33
P('int-33',all(all(n2%4==1 for n2 in factorint(M)) <= (M%4==1) for M in range(3,5000,2)))
# int-34
def c1(n): return sum(1 for X in range(0,2*n+1) for Y in range(0,n+1) if X+2*Y<=2*n)
def c2(n): return sum(1 for X in range(0,n+1) for Y in range(0,n*n) if Y<=n*X-X*X)
def c3(n): return sum(1 for X in range(1,2**n+1) for Y in range(0,n+1) if 2**Y<=X)
P('int-34',[(n,c1(n),c2(n),c3(n)) for n in range(1,7)])
# int-47
P('int-47',[n for n in range(-200,200) if issq(n*n+7*n+2)],[n for n in range(1,200) if issq(2**n+9)], all((n+3)**2<n*n+7*n+2<(n+4)**2 for n in range(8,1000)))
# int-48 check (3) n case and small brute force for (2)
def cnt3(n):
    import itertools
    for S_ in itertools.combinations(range(1,2*n+1),n+1):
        if not any(b%a==0 for a,b in itertools.combinations(S_,2)): return False
    return True
P('int-48',[cnt3(n) for n in range(1,7)])
# int-49
P('int-49',set(pow(3,n,8) for n in range(1,50,2)),[vp(3**(2**k)-1,2) for k in range(1,8)],min(n for n in range(1,2000) if (3**n-1)%1024==0))
# int-50
P('int-50',F(1,37),[ (10**3)//37 ],(10**5)//41,[p for p in primerange(3,10**4) if p!=5 and n_order(10,p)==6], factorint(999999))
# extra checks on solution text
P('int-08 alpha^5',expand((2+sqrt(3))**5))
P('int-33 17555',4*3*7*11*19-1,factorint(17555))
P('int-36 b-a range',min(b-a for a in range(1,10) for b in range(10)),max(b-a for a in range(1,10) for b in range(10)))
P('int-50 decimals',str(F(1,7)),[ (10**6)//7, (10**6)//13 ])
P('int-49 n=2,4,6',[(n,3**n-1,factorint(3**n-1)) for n in (2,4,6)])
