mod=1000

def mul(a,b): return [[sum(x*y for x,y in zip(r,c))%mod for c in zip(*b)] for r in a]

def mpow(a,k):
    n=len(a)
    r=[[int(i==j) for j in range(n)] for i in range(n)]
    while k:
        if k&1:
            r=mul(r,a)
        a=mul(a,a)
        k>>=1
    return r

n,b=map(int,input().split())
a=[list(map(int,input().split())) for i in range(n)]
x=mpow(a,b)
for i in x:
    print(*i)
