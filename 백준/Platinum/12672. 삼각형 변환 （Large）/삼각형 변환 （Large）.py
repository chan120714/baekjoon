def f():
    a,b,c,d,*_=map(int,input().split());return complex(a,b),complex(c,d)
for i in range(int(input())):
    a,b=f()
    c,d=f()
    p=(b*c-a*d)/(b-a-d+c)
    print(f'Case #{i+1}:',p.real,p.imag)