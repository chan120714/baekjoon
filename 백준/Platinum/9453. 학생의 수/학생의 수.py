from math import gcd
a,b,c,d=map(int,input().split())
g=gcd(b,c)
m=c//g
n=b//g

while m<=a or n<=d or m<c or n<b or a*m%2 or d*n%2:
    m+=c//g
    n+=b//g

print(m,n)
if a%2:
    for i in range(m//2):
        print(i+1,i+m//2+1)
    
for i in range(a//2):
    for j in range(m):
        print(j+1,(j+i+1)%m+1)
if d%2:
    for i in range(n//2):
        print(m+i+1,m+i+n//2+1)
    
for i in range(d//2):
    for j in range(n):
        print(m+j+1,m+(j+i+1)%n+1)

for i in range(m):
    for j in range(b):
        print(i+1,m+(j+b*i)%n+1)
