from math import gcd
P=print
x=int(input())
if x==0:P('BOJ 30000')
elif x==1:
    n=989345275647
    while n>1:
        P(n)
        if n%2:n*=3;n+=1
        else:n//=2
    P(1)
elif x==2:
    t=['one','ten','one hundred']
    s='illion'
    P(*t,sep='\n')
    for i in t:P(i,'thousand')
    k=['','','duo','tre','quattuor','quin','sex','septen','octo','novem']
    p=['dec','vi','tri','quadra','quinqua','sexa','septua','octo','nona']
    for i in range(1,10):k[i]+='millia'
    for i in range(1,9):p[i]+='gint'
    for a in k:
        for x in['','cen','duocen','trecen','quadringen','quingen','sescen','septingen','octingen','nongen']:
            if x=='' and a!='':
                for j in t:P(j,a+x+'t'+s)
            elif x!='':
                for j in t:P(j,a+x+s)        
            for i in['m','b','tr','quadr','quint','sext','sept','oct','non']:
                for j in t:P(j,a+x+i+s)
            for i in p:
                for j in['','un','do','tre','quattuor','quin','sex','septen','octo','novem']:
                    for k in t:P(k,a+x+j+i+s)
elif x==3:
    g=[[1]*1112 for i in range(1112)]
    for i in range(1111):g[i][1]=0;g[1][i]=0;g[i][1111]=0;g[1111][i]=0
    for i in range(1111):
        for j in range(1111):
            if gcd(i,j)==1:g[i][j]=0
    for i in range(1111):
        for k in range(3):
            s=''
            for j in range(1111):
                if g[i][j]<1:print(' '*3,end='')
                else:
                    if k<1:print('#'+' #'[g[i-1][j]<1]+'#',end='')
                    elif k<2:print(' #'[g[i][j-1]<1]+' '+' #'[g[i][j+1]<1],end='')
                    else:print('#'+' #'[g[i+1][j]<1]+'#',end='')
            print()
elif x==4:
    a=[chr(i) for i in range(126,31,-1)]
    print(*a,sep='')
    def f(s,e):
        if s>=e:return
        m=s+(e-s+1)//2-1
        f(s,m)
        f(m+1,e)
        if a[e]<a[m]:
            a[m],a[e]=a[e],a[m]
            print(*a,sep='')
        f(s,e-1)
    f(0,94)
elif x==5:
    a=[]
    for n in range(1,3000000):
        if n%3<1:
            a.append("F")
            a.append("i")
            a.append("z")
            a.append("z")
        if n%5<1:
            a.append("B");a.append("u");a.append("z");a.append("z")
        if n%3 and n%5:
            for i in str(n):a.append(i)

    for i in range(1500):print(*(a[(2*i+1)**2+2*j]for j in range(i+1)))
    for i in range(1499,-1,-1):print('',*(a[(2*i+1)**2+4*i-2*j]for j in range(i+1)))

elif x==6:
    P('f(x) = 8, g(x) = 2x, h(x) = ?g(x)')
    for i in range(1,30001):P(8,i*2,3*i)
    P('f(x) = f(x-1)+?, g(x) = ?g(x-1)+?g(x-2), h(x) = ?h(x-1)+?h(x-2)+?h(x-3)+?h(x-4)+?h(x-5)+?h(x-6)')
    f=9099099909999099999
    mod=1000000007
    p=[1,1]
    k=[1,10,100,1000,10000,100000]
    for i in range(30000):
        P(f,p[i],k[i])
        f+=30000
        f%=mod
        p+=(p[-1]+p[-2])%mod,
        k+=(k[-6]+k[-5]*9+k[-4]*8+k[-3]*2+k[-2]*6+k[-1])%mod,
    P('f(x) = ?x^2+?x+?, g(x) = ?^f(x), h(x) = ?x^6+?x^5+?x^4+?x^3+?x^2+?x+?')
    mod=73939133
    for i in range(1,30001):
        y=(1*(i**6))+73938466*(i**5)+185292*(i**4)+46497867*(i**3)+66865799*(i**2)+5835641*i+68502405
        y%=mod
        x=(123*(i**2)+456*i+789)
        P(x%mod,pow(30000,x,mod),y)
elif x==7:pass
elif x==8:pass
else:
    n=3**7
    a=[[0 for i in range(n)]for i in range(n)]
    for i in range(n):
        for j in range(n):
            k=i//3
            p=j//3
            if k%3==1 and p%3==1:pass
            elif i%3==1 and j%3==1:pass
            else:
                if i//9%3==1 and j//9%3==1:pass
                elif i//27%3==1 and j//27%3==1:pass
                elif i//81%3==1 and j//81%3==1:pass
                elif i//243%3==1 and j//243%3==1:pass
                elif i//729%3==1 and j//729%3==1:pass
                else:a[i][j]=1
    dp=[[0 for i in range(n+1)]for i in range(n+1)]

    for i in range(1,1+n):
        for j in range(1,n+1):
            dp[i][j]=dp[i-1][j]+dp[i][j-1]-dp[i-1][j-1]+a[i-1][j-1]

    db=['PR','EF','IX','_S','UM']
    for i in range(n*2-1):
        for j in range(n*2-1):
            x=min(i,2*n-2-i)
            y=min(j,2*n-2-j)

            v=dp[x+1][y+1]%2
            if i==n-1 or j==n-1:print(db[4][v],end='')
            elif i<n-1 and j<n-1:print(db[0][v],end='')
            elif i<n-1 and j>n-1:print(db[1][v],end='')
            elif i>n-1 and j<n-1:print(db[2][v],end='')
            else:print(db[3][v],end='')
        print()
