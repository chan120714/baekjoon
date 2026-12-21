import sys
input=sys.stdin.readline
INF=10**18

n=int(input())
a=[list(map(int,input().split())) for _ in range(n)]
a.append([0,0,0])

g=[[] for _ in range(8)]

def f(s,m,t,h):
    if m==7:
        g[s].append((t,h))
        return

    j=0
    while m&(1<<j):j+=1

    f(s,m|(1<<j),t|(1<<j),h)

    if j<2 and not m&(1<<(j+1)):
        f(s,m|(3<<j),t,h|(1<<j))

for s in range(8):f(s,s,0,0)

mx=[-INF]*8
mn=[INF]*8
mx[0]=0
mn[0]=0

for i in range(n):
    x,y=a[i],a[i+1]
    v=[abs(x[j]-y[j]) for j in range(3)]
    h=[abs(x[0]-x[1]),abs(x[1]-x[2])]

    w=[0]*8
    for j in range(1,8):
        b=j&-j
        w[j]=w[j^b]+v[b.bit_length()-1]

    p=[-INF]*8
    q=[INF]*8

    for s in range(8):
        if mx[s]==-INF: continue
        for t,k in g[s]:
            c=w[t]
            if k: c+=h[k.bit_length()-1]
            p[t]=max(p[t],mx[s]+c)
            q[t]=min(q[t],mn[s]+c)
    mx,mn=p,q

print(mx[0],mn[0],sep='\n')