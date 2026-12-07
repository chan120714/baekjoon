import sys
input = sys.stdin.readline
##=================================================
def std_in():
    while True:
        buf = input()
        if not buf:
            yield "END OF INPUT!!"
        else:
            buf = buf.strip().split()
            for x in buf:
                yield x
std_in = std_in()
int1 = lambda: int(next(std_in))
str1 = lambda: next(std_in)
ints = lambda x=2: (int1() for _ in range(x))
vi = lambda x=2: [*ints(x)]
##=================================================

from math import gcd
a=0
b=0
c=0
d=0
m=0
n=0

def same(start,X,M,friend):
    now = []
    if X==1:
        for i in range(0,M,2):
            now += [ (i, i+1) ]
    elif X==2:
        for i in range(M):
            now += [ (i, (0 if i+1==M else i+1)) ]
    else:
        D = X//2
        for i in range(M):
            for j in range(D):
                now += [ (i, (i+j+1)%M) ]
        if X%2:
            for i in range(M//2):
                now += [ (i, i+M//2) ]

    for xx,yy in now:
        friend += [ (start+xx, start+yy) ]
    return

def different(X,Y,friend):
    global a,b,c,d,m,n
    
    for i in range(m):
        for j in range(b):
            friend+=[ (X+i, Y+(i*b+j)%n) ]
    return


def solve():
    global a,b,c,d,m,n
    
    try: a,b,c,d = ints(4)
    except: return False

    # 여학생-남학생 간선 수의 합은 m * b = n * c 이고,
    # m은 c이상, n은 b이상이어야 한다

    m = c
    n = b

    # m은 c의 배수, n은 b의 배수여야 하는가? 아니면 비율만 맞으면 되는가?
    # m * b = n * c 에서 b,c가 상수이므로 두 수에 1 이상의 특정 비율을 곱할 수 있음
    # gcd가 1초과한다면 m/g - n/g 그룹을 지을 수 있으므로, m/g의 배수이기만 하면 된다

    # m은 a+1 이상, n은 b+1 이상이어야 하고
    # a가 홀수이면 m이 짝수여야 함 # 증명: 간선의 개수가 (m*a)/2 개이기 때문

    # 이 두 조건을 만족하면 다각형 내부 별모양으로 다 구성할 수 있음
    # 구성방법은 1->2,3,4,5 2->3,4,5,1 3->4,5,1,2 4->5,1,2,3 이런식
    # a가 홀수인 경우에는 마주보는 짝끼리도 연결

    g = gcd(m,n)
    mul = g
    mg = m//g
    ng = n//g

    while mg*mul < a+1:
        mul+=1
    while ng*mul < d+1:
        mul+=1
    if (a%2 and mg*mul%2) or (d%2 and ng*mul%2):
        mul+=1

    m = mg * mul
    n = ng * mul

    friend = []

   

    same(1,a,m,friend)
    same(m+1,d,n,friend)

    
    different(1,m+1,friend)
    print(m,n)
    for x in friend:
        print(*sorted(x))
    return True

solve()
