import sys
input=sys.stdin.readline

def gauss(a,n):
    m=len(a)
    r=0
    p=[]
    for i in range(n):
        k=r
        while k<m and not(a[k]>>i&1):
            k+=1
        if k==m:continue
        a[r],a[k]=a[k],a[r]
        for j in range(r+1,m):
            if a[j]>>i&1:
                a[j]^=a[r]
        p.append(i)
        r+=1
    return r,p

def f(x):
    a,b=0,x
    for _ in range(m):
        a,b=b,(a^b^(b<<1)^(b>>1))&ms
    return b

for _ in range(int(input())):
    m,n=map(int,input().split())
    ms=(1<<n)-1

    b=[f(1<<i)for i in range(n)]
    a=[sum((b[j]>>i&1)<<j for j in range(n))for i in range(n)]

    r,p=gauss(a,n)
    x=0

    if r<n:
        x=1<<min(set(range(n))-set(p))
        for i in range(r-1,-1,-1):
            x|=((a[i]&x).bit_count()&1)<<p[i]

    a,b=0,x
    for _ in range(m):
        print(*(b>>i&1 for i in range(n)))
        a,b=b,(a^b^(b<<1)^(b>>1))&ms
