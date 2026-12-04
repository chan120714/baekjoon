from math import isqrt
a,b,n=map(int,input().split())
def f(x):
    if x<=0: return 0
    r=isqrt(x)

    res=2*sum(x//i for i in range(1,r+1))-r*r

    i=1
    while i**n<=x:
        res-=x//(i**n)
        i+=1
    return res-~-x

print(f(a+b)-f(a-1))