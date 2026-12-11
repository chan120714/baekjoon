from math import isqrt

mod=998244353
d=[i+1 for i,x in enumerate(input())if x=='1']
iv=pow(len(d),-1,mod)

def chk(n):
    if n<2:return False
    if n%2==0:return n!=2
    for i in range(3,isqrt(n)+1,2):
        if n%i==0:return True
    return False

def dfs(n):
    if chk(n):return 0
    res=0
    for x in d:res+=dfs(n*10+x)
    return (1+res*iv)%mod

print(dfs(0))