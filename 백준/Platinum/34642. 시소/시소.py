import sys
input=sys.stdin.readline
from heapq import*

n=int(input())
p=[]
w=[]

for i in range(n):
    a,b=map(int,input().split())
    p.append(a)
    w.append(b)
s=sum(p[i]*w[i] for i in range(n))

if s==0:
    print(0)
    exit()

if s<0:
    s=-s
    p=[-x for x in reversed(p)]
    w.reverse()

cnt=[1]*n
pr=[i-1 for i in range(n)]
nxt=[i+1 for i in range(n)]

pq=[(-w[i],i,1) for i in range(n)]
heapify(pq)

res=0

while s>0:
    _,i,c=heappop(pq)

    if cnt[i]!=c: continue

    j=pr[i]

    if j==-1:
        res+=s*cnt[i]/w[i]
        break

    d=p[i]-p[j]
    t=d*w[i]
    if s<=t:
        res+=s*cnt[i]/w[i]
        break
    res+=d*cnt[i]
    s-=t

    w[j]+=w[i]
    cnt[j]+=cnt[i]

    cnt[i]=0
    nxt[j]=nxt[i]
    if nxt[i]<n:pr[nxt[i]]=j
    heappush(pq,(-w[j]/cnt[j],j,cnt[j]))

print(res)