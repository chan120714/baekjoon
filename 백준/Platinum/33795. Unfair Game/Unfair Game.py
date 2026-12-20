for _ in range(int(input())):
    a,b,n=map(int,input().split())
    print('Alice' if n<=a+2*b-2 or 3*a<=n<=a+4*b-2 else 'Bob')