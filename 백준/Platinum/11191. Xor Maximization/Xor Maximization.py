def gauss(a,n): # GF(2) 가우스 소거, (rank, 피벗 열) 반환, 원본 변경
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

def solve(a,n): # Ax=b의 해 반환, n번 비트가 우변, 해 없으면 None
    a=a[:]
    r,p=gauss(a,n)
    for x in a[r:]:
        if x>>n&1:return None
    x=0
    for i in range(r-1,-1,-1):
        if ((a[i]&x).bit_count()^(a[i]>>n))&1:
            x|=1<<p[i]
    return x

def null(a,n): # Ax=0의 영공간 기저 반환, 비자명해 없으면 []
    a=a[:]
    r,p=gauss(a,n)
    s=set(p)
    res=[]
    for j in range(n):
        if j in s:continue
        x=1<<j
        for i in range(r-1,-1,-1):
            if (a[i]&x).bit_count()&1:
                x|=1<<p[i]
        res.append(x)
    return res

def basis(a): # 정수 배열 a의 XOR 선형기저 생성
    b=[0]*max(a,default=0).bit_length()
    for x in a:
        while x:
            i=x.bit_length()-1
            if not b[i]:
                b[i]=x
                break
            x^=b[i]
    return b

def insert(b,x): # 기저 b에 x 삽입, 독립이면 1, 종속이면 0
    if x.bit_length()>len(b):
        b.extend([0]*(x.bit_length()-len(b)))
    while x:
        i=x.bit_length()-1
        if not b[i]:
            b[i]=x
            return 1
        x^=b[i]
    return 0

def chk(b,x): # 기저 b의 XOR 조합으로 x 생성 가능 여부
    while x:
        i=x.bit_length()-1
        if i>=len(b) or not b[i]:return 0
        x^=b[i]
    return 1

def mx(b,x=0): # x ^ (부분집합 XOR)의 최댓값
    for y in b[::-1]:
        x=max(x,x^y)
    return x

def mn(b,x=0): # x ^ (부분집합 XOR)의 최솟값
    for y in b[::-1]:
        x=min(x,x^y)
    return x

def rank(b): # 선형기저의 차원, 독립인 벡터 개수
    return sum(x!=0 for x in b)


n=int(input())
print(mx(basis(list(map(int,input().split())))))