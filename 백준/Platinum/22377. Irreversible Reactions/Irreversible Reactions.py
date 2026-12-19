import sys
input=sys.stdin.readline
sys.setrecursionlimit(10**6)
mod=10**9+7

def gauss(a):
    n=len(a)

    for i in range(n):
        pivot=i

        for j in range(i+1,n):
            if not a[pivot][i] and a[j][i]:
                pivot=j
        if not a[pivot][i]:
            return

        a[pivot],a[i]=a[i],a[pivot]
        v=pow(a[i][i],-1,mod)

        for j in range(i+1,n):
            if not a[j][i]:continue
            t=a[j][i]*v%mod
            for k in range(i,-~n):
                a[j][k]=(a[j][k]-a[i][k]*t)%mod

    res=[0 for i in range(n)]

    for i in range(n-1,-1,-1):
        p=0
        for j in range(i+1,n):
            p+=res[j]*a[i][j]
        res[i]=(a[i][n]-p)*pow(a[i][i],-1,mod)%mod

    return res

def dfs(u,g,v):
    v.add(u)
    for i in g[u]:
        if i not in v:
            dfs(i,g,v)

n,m,s=map(int,input().split())
s-=1
g=[[]for i in range(n)]
h=[[]for i in range(n)]

for i in range(m):
    a,b=map(int,input().split())
    a-=1
    b-=1
    g[a].append(b)
    h[b].append(a)

if not g[s]:
    print(0)
    exit()

a=set()
b=set()
dfs(s,g,a)
dfs(s,h,b)
v=a&b

if all(j in v for i in v for j in g[i]):
    print(-1)
    exit()

a=[[0]*-~n for i in range(n)]

for i in range(n):
    if i in v:
        a[i][i]=a[i][n]=len(g[i])
        for j in g[i]:
            a[i][j]=mod-1
    else:
        a[i][i]=1
print(gauss(a)[s])