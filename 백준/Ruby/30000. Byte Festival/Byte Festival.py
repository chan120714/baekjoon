from math import gcd
from itertools import product
import zlib,base64
P=print
def f0(print=print):
    print('BOJ 30000')
    
def f1(print=print):
    n=989345275647
    while n>1:
        print(n)
        if n%2:n*=3;n+=1
        else:n//=2
    print(1)
    
def f2(print=print):
    t=['one','ten','one hundred']
    s='illion'
    for i in t:print(i)
    for i in t:print(i,'thousand')
    k=['','','duo','tre','quattuor','quin','sex','septen','octo','novem']
    p=['dec','vi','tri','quadra','quinqua','sexa','septua','octo','nona']
    for i in range(1,10):k[i]+='millia'
    for i in range(1,9):p[i]+='gint'
    for a in k:
        for x in['','cen','duocen','trecen','quadringen','quingen','sescen','septingen','octingen','nongen']:
            if x=='' and a!='':
                for j in t:print(j,a+x+'t'+s)
            elif x!='':
                for j in t:print(j,a+x+s)        
            for i in['m','b','tr','quadr','quint','sext','sept','oct','non']:
                for j in t:print(j,a+x+i+s)
            for i in p:
                for j in['','un','do','tre','quattuor','quin','sex','septen','octo','novem']:
                    for k in t:print(k,a+x+j+i+s)

def f3(print=print):
    g=[[1]*1112 for i in range(1112)]
    for i in range(1111):g[i][1]=0;g[1][i]=0;g[i][1111]=0;g[1111][i]=0
    for i in range(1111):
        for j in range(1111):
            if gcd(i,j)==1:g[i][j]=0
    for i in range(1111):
        for k in range(3):
            s=[]
            for j in range(1111):
                if g[i][j]<1:s.append(' '*3)
                else:
                    if k<1:s.append('#'+' #'[g[i-1][j]<1]+'#')
                    elif k<2:s.append(' #'[g[i][j-1]<1]+' '+' #'[g[i][j+1]<1])
                    else:s.append('#'+' #'[g[i+1][j]<1]+'#')
            print(''.join(s))
def f4(print=print):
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
    
def f5(print=print):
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

def f6(print=print):
    print('f(x) = 8, g(x) = 2x, h(x) = ?g(x)')
    for i in range(1,30001):print(8,i*2,3*i)
    print('f(x) = f(x-1)+?, g(x) = ?g(x-1)+?g(x-2), h(x) = ?h(x-1)+?h(x-2)+?h(x-3)+?h(x-4)+?h(x-5)+?h(x-6)')
    f=9099099909999099999
    mod=1000000007
    p=[1,1]
    k=[1,10,100,1000,10000,100000]
    for i in range(30000):
        print(f,p[i],k[i])
        f+=30000
        f%=mod
        p+=(p[-1]+p[-2])%mod,
        k+=(k[-6]+k[-5]*9+k[-4]*8+k[-3]*2+k[-2]*6+k[-1])%mod,
    print('f(x) = ?x^2+?x+?, g(x) = ?^f(x), h(x) = ?x^6+?x^5+?x^4+?x^3+?x^2+?x+?')
    mod=73939133
    for i in range(1,30001):
        y=(1*(i**6))+73938466*(i**5)+185292*(i**4)+46497867*(i**3)+66865799*(i**2)+5835641*i+68502405
        y%=mod
        x=(123*(i**2)+456*i+789)
        print(x%mod,pow(30000,x,mod),y)
        
def f7(print=print):
    data=[0]*10
    for i in range(10):
        if i==7:continue
        rows=[]
        def save(*args,sep=' '):
            rows.append(sep.join(map(str,args)))
        funcs[i](save)
        data[i]=rows
    q=[tuple(map(int,s.split())) for s in data[6] if s[0].isdigit()]
    ans=['']*90000
    for i,c in [(30697,'3'),(30818,'0'),(52419,'0'),(35094,'0'),(64567,'0')]:ans[i]=c
    def get(i):
        if ans[i]:return ans[i]
        f,g,h=q[i]
        f%=10
        if f==7:ans[i]=get(h%90000)
        else:
            r=data[f][g%len(data[f])]
            ans[i]=r[h%len(r)]
        return ans[i]
    print(''.join(get(i) for i in range(90000)))
def f8(print=print):
    a = [[' ']*3000 for _ in range(3000)]
    초성 = [
        ['##########', '        ##', '        ##', '        ##', '        ##'],
        ['##########', '    #    #', '    #    #', '    #    #', '    #    #'],
        ['##        ', '##        ', '##        ', '##        ', '##########'],
        ['##########', '##        ', '##        ', '##        ', '##########'],
        ['##########', '#    #    ', '#    #    ', '#    #    ', '##########'], 
        ['##########', '        ##', '##########', '##        ', '##########'],
        ['##########', '##      ##', '##      ##', '##      ##', '##########'],
        ['##      ##', '##      ##', '##########', '##      ##', '##########'],
        ['#   ##   #', '#   ##   #', '##########', '#   ##   #', '##########'],
        ['    ##    ', '  ##  ##  ', '  ##  ##  ', '##      ##', '##      ##'],
        ['  #    #  ', ' # #  # # ', ' # #  # # ', '#   ##   #', '#   ##   #'],
    ]
    중성 = [
        ['            #   ', '            #   ', '            #   ', '            #   ', '            ### ', '            ### ', '            #   ', '            #   ', '            #   ', '            #   '],
        ['           # #  ', '           # #  ', '           # #  ', '           # #  ', '           ###  ', '           ###  ', '           # #  ', '           # #  ', '           # #  ', '           # #  '],
        ['            #   ', '            #   ', '            ### ', '            ### ', '            #   ', '            #   ', '            ### ', '            ### ', '            #   ', '            #   '],
        ['           # #  ', '           # #  ', '           ###  ', '           ###  ', '           # #  ', '           # #  ', '           ###  ', '           ###  ', '           # #  ', '           # #  '],
        ['             #  ', '             #  ', '             #  ', '             #  ', '           ###  ', '           ###  ', '             #  ', '             #  ', '             #  ', '             #  '],
        ['            # # ', '            # # ', '            # # ', '            # # ', '           ## # ', '           ## # ', '            # # ', '            # # ', '            # # ', '            # # '],
        ['             #  ', '             #  ', '           ###  ', '           ###  ', '             #  ', '             #  ', '           ###  ', '           ###  ', '             #  ', '             #  '],
        ['            # # ', '            # # ', '           ## # ', '           ## # ', '            # # ', '            # # ', '           ## # ', '           ## # ', '            # # ', '            # # '],
        ['                ', '                ', '                ', '                ', '                ', '    ##          ', '    ##          ', '##########      ', '                ', '                '],
        ['            #   ', '            #   ', '            #   ', '            #   ', '            ### ', '    ##      ### ', '    ##      #   ', '##########  #   ', '            #   ', '            #   '],
        ['           # #  ', '           # #  ', '           # #  ', '           # #  ', '           ###  ', '    ##     ###  ', '    ##     # #  ', '########## # #  ', '           # #  ', '           # #  '],
        ['            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '    ##      #   ', '    ##      #   ', '##########  #   ', '            #   ', '            #   '],
        ['                ', '                ', '                ', '                ', '                ', '  ##  ##        ', '  ##  ##        ', '##########      ', '                ', '                '],
        ['                ', '                ', '                ', '                ', '                ', '                ', '##########      ', '    ##          ', '    ##          ', '                '],
        ['            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '##########  #   ', '    ##      #   ', '    ##    ###   ', '          ###   '],
        ['           # #  ', '           # #  ', '           # #  ', '           # #  ', '           # #  ', '           # #  ', '########## # #  ', '    ##     # #  ', '    ##    ## #  ', '          ## #  '],
        ['            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '##########  #   ', '    ##      #   ', '    ##      #   ', '            #   '],
        ['                ', '                ', '                ', '                ', '                ', '                ', '##########      ', '  ##  ##        ', '  ##  ##        ', '                '],
        ['                ', '                ', '                ', '                ', '                ', '                ', '                ', '##########      ', '                ', '                '],
        ['            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '##########  #   ', '            #   ', '            #   '],
        ['            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   ', '            #   '],
    ]
    종성 = [
        ['          ', '          ', '          ', '          ', '          '],
        ['##########', '        ##', '        ##', '        ##', '        ##'],  
        ['##########', '    #    #', '    #    #', '    #    #', '    #    #'],  
        ['#####  #  ', '    # # # ', '    # # # ', '    ##   #', '    ##   #'],  
        ['##        ', '##        ', '##        ', '##        ', '##########'],  
        ['#    #####', '#      #  ', '#     # # ', '#     # # ', '######   #'],  
        ['#      #  ', '#    #####', '#      #  ', '#     # # ', '#####  #  '],  
        ['##########', '##        ', '##        ', '##        ', '##########'],  
        ['##########', '        ##', '##########', '##        ', '##########'],  
        ['##########', '    #    #', '#####    #', '#        #', '#####    #'],  
        ['##########', '    ##   #', '######   #', '#    #   #', '##########'],  
        ['######   #', '    ##   #', '##########', '#    #   #', '##########'],  
        ['#####  #  ', '    # # # ', '##### # # ', '#    #   #', '######   #'],  
        ['##########', '    ##    ', '##########', '#    #    ', '##########'],  
        ['##########', '    # # # ', '##### # # ', '#     # # ', '##########'],  
        ['#####  #  ', '    ######', '#####  #  ', '#     # # ', '#####  #  '],  
        ['##########', '##      ##', '##      ##', '##      ##', '##########'],  
        ['##      ##', '##      ##', '##########', '##      ##', '##########'],  
        ['#   #  #  ', '#   # # # ', '##### # # ', '#   ##   #', '######   #'],  
        ['    ##    ', '  ##  ##  ', '  ##  ##  ', '##      ##', '##      ##'],  
        ['  #    #  ', ' # #  # # ', ' # #  # # ', '#   ##   #', '#   ##   #'],  
        ['  ######  ', '##      ##', '##      ##', '##      ##', '  ######  '],  
        ['##########', '    ##    ', '  ##  ##  ', '  ##  ##  ', '##      ##'],  
        ['    ##    ', '##########', '    ##    ', '  ##  ##  ', '##      ##'],  
        ['##########', '        ##', '##########', '        ##', '        ##'],  
        ['##########', '##        ', '##########', '##        ', '##########'],  
        ['##########', '  ##  ##  ', '  ##  ##  ', '  ##  ##  ', '##########'],  
        ['    ##    ', '##########', '    ##    ', '  ##  ##  ', '    ##    '],  
    ]


    for k in range(6000):
        c=k//588
        v=k//28%21
        t=k%28
        y=k//120*16
        x=k%120*16

        for i in range(10):
            a[y+i][x:x+16] = list(중성[v][i])
        for i in range(5):
            a[y+i][x:x+10] = list(초성[c][i])
            a[y+10+i][x:x+10] = list(종성[t][i])

    p='\\'*4+'/'*4
    q='/'*4+'\\'*4
    p1=[p*9+'\\'*2,q*9+'/\\',p*8+'\\'*4 + '____/\\',q*9+'//']

    for i in range(800):a[i][1920:1994] = list(p1[i%4])

    seg=[1111110,110000,1101101,1111001,110011,1011011,1011111,1110010,1111111,1111011]

    dp=[0]*8**6
    for i in range(1,len(dp)):
        dp[i]=dp[i//10]+seg[i%10]
    for i in range(834,2543):
        for j in range(64):
            x=j*1709+(i-833)
            s=f'S[{x:6d}]={dp[x]:07d}'
            a[i][698+j*19:715+j*19]=list(s)
    c=[
        [
            [' _____ ', '|2    |', '|  ^  |', '|     |', '|  ^  |', '|____Z|'], [' _____ ', '|2    |', '|  v  |', '|     |', '|  v  |', '|____Z|'], [' _____ ', '|2    |', '|  o  |', '|     |', '|  o  |', '|____Z|'],[' _____ ', '|2    |', '|  &  |', '|     |', '|  &  |', '|____Z|'],],
        [
            [' _____ ', '|3    |', '| ^ ^ |', '|     |', '|  ^  |', '|____E|'], [' _____ ', '|3    |', '| v v |', '|     |', '|  v  |', '|____E|'],[' _____ ', '|3    |', '| o o |', '|     |', '|  o  |', '|____E|'], [' _____ ', '|3    |', '| & & |', '|     |', '|  &  |', '|____E|'],],
        [
            [' _____ ', '|4    |', '| ^ ^ |', '|     |', '| ^ ^ |', '|____h|'], [' _____ ', '|4    |', '| v v |', '|     |', '| v v |', '|____h|'], [' _____ ', '|4    |', '| o o |', '|     |', '| o o |', '|____h|'],[' _____ ', '|4    |', '| & & |', '|     |', '| & & |', '|____h|'],],
        [  
            [' _____ ', '|5    |', '| ^ ^ |', '|  ^  |', '| ^ ^ |', '|____S|'], [' _____ ', '|5    |', '| v v |', '|  v  |', '| v v |', '|____S|'],[' _____ ', '|5    |', '| o o |', '|  o  |', '| o o |', '|____S|'],[' _____ ', '|5    |', '| & & |', '|  &  |', '| & & |', '|____S|'],],
        [
            [' _____ ', '|6    |', '| ^ ^ |', '| ^ ^ |', '| ^ ^ |', '|____9|'],
            [' _____ ', '|6    |', '| v v |', '| v v |', '| v v |', '|____9|'], 
            [' _____ ', '|6    |', '| o o |', '| o o |', '| o o |', '|____9|'], 
            [' _____ ', '|6    |', '| & & |', '| & & |', '| & & |', '|____9|'],
        ],
        [
            [' _____ ', '|7    |', '| ^ ^ |', '|^ ^ ^|', '| ^ ^ |', '|____L|'],
            [' _____ ', '|7    |', '| v v |', '|v v v|', '| v v |', '|____L|'], 
            [' _____ ', '|7    |', '| o o |', '|o o o|', '| o o |', '|____L|'], 
            [' _____ ', '|7    |', '| & & |', '|& & &|', '| & & |', '|____L|'],
        ],
        [
            [' _____ ', '|8    |', '|^ ^ ^|', '| ^ ^ |', '|^ ^ ^|', '|____8|'],
            [' _____ ', '|8    |', '|v v v|', '| v v |', '|v v v|', '|____8|'],
            [' _____ ', '|8    |', '|o o o|', '| o o |', '|o o o|', '|____8|'],
            [' _____ ', '|8    |', '|& & &|', '| & & |', '|& & &|', '|____8|'],
        ],
        [
            [' _____ ', '|9    |', '|^ ^ ^|', '|^ ^ ^|', '|^ ^ ^|', '|____6|'], 
            [' _____ ', '|9    |', '|v v v|', '|v v v|', '|v v v|', '|____6|'],
            [' _____ ', '|9    |', '|o o o|', '|o o o|', '|o o o|', '|____6|'],
            [' _____ ', '|9    |', '|& & &|', '|& & &|', '|& & &|', '|____6|'],
        ],
        [
            [' _____ ', '|10 ^ |', '|^ ^ ^|', '|^ ^ ^|', '|^ ^ ^|', '|___0I|'],
            [' _____ ', '|10 v |', '|v v v|', '|v v v|', '|v v v|', '|___0I|'],
            [' _____ ', '|10 o |', '|o o o|', '|o o o|', '|o o o|', '|___0I|'], 
            [' _____ ', '|10 & |', '|& & &|', '|& & &|', '|& & &|', '|___0I|'],
        ],
        [
            [' _____ ', '|J  ww|', '| ^ {)|', '|(.)%%|', '| |%%%|', '|_%%%[|'], 
            [' _____ ', '|J  ww|', '| /\\{)|', '| \\/%%|', '|  %%%|', '|_%%%[|'],
            [' _____ ', '|J  ww|', '|   {)|', '|(v)%%|', '| v%%%|', '|_%%%[|'],
            [' _____ ', '|J  ww|', '| o {)|', '|o o%%|', '| |%%%|', '|_%%%[|'], 
        ],
        [
            [' _____ ', '|Q  ww|', '| ^ {(|', '|(.)%%|', '| |%%%|', '|_%%%O|'],
            [' _____ ', '|Q  ww|', '| /\\{(|', '| \\/%%|', '|  %%%|', '|_%%%O|'],
            [' _____ ', '|Q  ww|', '|   {(|', '|(v)%%|', '| v%%%|', '|_%%%O|'],
            [' _____ ', '|Q  ww|', '| o {(|', '|o o%%|', '| |%%%|', '|_%%%O|'],
        ],
        [
            [' _____ ', '|K  WW|', '| ^ {)|', '|(.)%%|', '| |%%%|', '|_%%%>|'],
            [' _____ ', '|K  WW|', '| /\\{)|', '| \\/%%|', '|  %%%|', '|_%%%>|'],
            [' _____ ', '|K  WW|', '|   {)|', '|(v)%%|', '| v%%%|', '|_%%%>|'], 
            [' _____ ', '|K  WW|', '| o {)|', '|o o%%|', '| |%%%|', '|_%%%>|'], 
        ],
        [  
            [' _____ ', '|A .  |', '| /.\\ |', '|(_._)|', '|  |  |', '|____V|'],
            [' _____ ', '|A ^  |', '| / \\ |', '| \\ / |', '|  .  |', '|____V|'],
            [' _____ ', '|A_ _ |', '|( v )|', '| \\ / |', '|  .  |', '|____V|'],
            [' _____ ', '|A _  |', '| (.) |', '|(_ _)|', '|  |  |', '|____V|'], 
        ],
    ]


    h=0
    for i in range(10):
        r=[(12-i-j)%13 for j in range(5)]
        for j in product(range(4),repeat=5):
            if len(set(j))==1:continue
            y=h//24*6
            x=1995+h%24*42
            for k in range(5):
                for l in range(6):
                    a[y+l][x+8*k:x+8*k+7]=list(c[r[k]][j[k]][l])
            h+=1

    v=[list(range(10,0,-1)),[],[]]
    s=0

    def draw():
        nonlocal s
        y=826+s//8*17
        x=s%8*79

        for p,st in enumerate(v):
            c=x+14+23*p

            for j in range(1,14):
                a[y+j][c]='|'

            for j,d in enumerate(st):
                a[y+13-j][c-d:c+d+1]=list('-'*d+'+'+'-'*d)

        a[y+14][x:x+76]=['#']*76
        s+=1

    def h(n,s,e,t):
        if n==0:return

        h(n-1,s,t,e)
        v[e].append(v[s].pop())
        draw()
        h(n-1,t,e,s)

    draw()
    h(10,0,2,1)
    b=zlib.decompress(base64.b85decode('c-rk<;hG~msw=<$OYgUP&dekg8w3bZne89vyFHzx?<y{143b!DUDvwS`scs>kH)XCm#%;R&%ZzZ_otWN{`%+bjn~VMzh1i5$FKkV<Mqd1|Bruvc5UDI?@KT5{`0?hy?tu^dinQ{|6u<8+h6~@y>Y$#@BH}SdjC{E3S*gol?2}UX9Zu@>1~xh7x{mG=i2=IzUVLS`TRQW51jG!e0(RLf9bHO>%NlbMPB#k;qxyEP!tw2@X^gyT-)8dS>OBfv94>g^RN3uy#E@m!_Hmjt@8Wd?<@5B@6DQjuJ1ZN3rmTDzP!8T-bLWG+$Z4u{nz`GbAK%MPq_Qt8DHGTakSs3-V<Og|J#$IK(V@){k}H4NWR&v*ZyhvjPBQEqB;e(L%7^NsB0a=^X5$UgZ?sicPk3o7WQ_xyM@>1?{?9^3--ptfBKeg`{=aX$QC}W^(`8lmb)EA`+sKiz3j)}bWnp|&h86BW8h|!?AB?w%xEOPZFK>PrX9WA-Pie&<)v?4a0p~8hs4L<R(Q^JNZ;Jxpg_^T!!JKO-{xY#VScS+h(kgmatyw_j%Mf9`;5a|fI<?`_XqAh$e+^j-4bse0V}*&nTxZ;f4(R?NFVbr=k>Rr1t?lBUz^pAX5r~OH=e&nBBxU%aW*a#{{<*iyW6-h@7B=T`MY4BxRRoK;$?S7(=l{sFChxaazhud+w$Ho+q?JN&TsF^vU|Y2jK(a5E_3^OpZ&=41t{7pYhH<^c(en>iRz(v`6ZU>(Y`b&Chy&+>gWRQ;_rVia~nmA8Nd!lGIHR;CO{#~%+cT-D6gQGG4#O)f;k$z1Lc)_FmFX6yLX#Q=~Ucyk^c3cfo4#q8gZzkxyuKncAMSZh(go=jnu?5<@H!KIaint)x=Zfbp;A(nFVccnT6H;=d4^cdh$7$dFqk{<ZcQSnp7=z4u`h+wW23jx=dNDtvKho0EO`0eLAn5tQ#%8fafoi{|4^e)>21rW(pLVRL!BIygm+S%jA}-p+t_#)yD07t#HfamZ~+QXjs}~s&=ZEB$}d!x;dkqe5hC>yE)htwb(3eD5N#>R1XBFMP$DyfKX8FfgrR91qw;37A>I!884aQLzF9$D4_%yF9H+~?RO`uYSnUbqD2xZiYHqnR1}X&)sh#pEa$c<RZCvX1SlR@Gmn;E5;gPamzAiQN0)qwP>j$UklJ`8pab1u0t?k!@&XI>S|Su}0sL)q9|CoPleXoZJ0UK><~lL9y+9q|q#bzY0u;)AcZRosm1G#n4N%Oerf5z{Mu1`>m`7{pMph5-%#qtHu$KyiVmPZ;ppf>v(@So*O9&kDOjb^Amk3Y{%L=l)`gRaxI3R^K3Cd&%-qi&tgbmQh#cG?)pUW|cD~U_NHtJXK#p<y1hetqwLU?vlGz5qGIgx#TC{Hpq1jiz)0EN8Fg5Is+X6PTeO_s+Ayq>*Vhh7(;7|+ZrXZMD0ULY1*-DCo>*zJicP-xS%%^8fSL;z{R0@z+&h%|i@E{L<{1$xW<L4iVdb|>hik(zpfm>H->XX&Mpnz{mowyK6^;jx-}CVx#-qoY}Pu%<3RG12b^Rh?)Q$m<~^^z5{%GvMK(KryBfO9_4VSv*rBYkavZp|3$aZbl&_FJ<r8KoqFnPSNsZ;f@VN0Rf5ut{Re-5x8nzLPOxHd1)Det42nlmIMaMC=j9Py*LpqKp<2ggW?dSFgSN}0Sa*uwV~G?P1l~;>%LSSd!1;A)a%|o5=~uV&}6I9>ppPR+E7S>`6<IbcFP_`I`(+x4AQZ~Gbf?=f~p#F#uw{Rz?WC8sv(bn0)=dM7u*><O8}BP116?VyEAx}00I;mQfixp-p7+dH=q0SUz>&AC)c(Sg*2E~9FDD^PVxqJQZ<Idv6HH`qtLQhIL2Dr_w$XlUVq<Uto8Zm2vEpVHHNX)Nf*wur1H*dQa1kfcNHk4Mbxbkd0|&?yjh~jP9*;YE$qX)`qP`G3B{oEQpJm9b1;xe#;EgB#ft@WUZSEHX@I)*@K|8aNMjQrF)Hv)lv$clOl0OKURqIYLTq#v91|;Q69tOrS>PUcXol3FGFl6DdoK(KL*93tN6!#Zh`DMNl9EAHWYK#pk{^krWKb0aD5hE@T&f~NYD1C*7O08>6oambRjT4G-6M={us%l{Kw*7Ofa1|A60`tI41ozIOSU^^&>PxNXz2}2hFiRw>3O~$?|yyE&;=+)6rgZB1kBV6LOC$Ut;qf0OkIFNURBGqNjy*0#LYB#v(4PE!}oImiuQ>GnVFx_nrh4#HWw{J_O_{*uR!s&2G<vbn+eyZnhdTtY?ek8Q)QMyg>6G?WYnA>XOmjx%-QAw6zYpu(~t^IH`vx+aC+M2?iZjKZ;>#DR1}&E@V>~mNZ><UfMSHabh=DscfW5_0b5HZ_~q#Cc6Yx3#i$hzO9=`xtqZNi=xFv#gH(Y+>d(S9=m7NHM7!t?gAP#NO+qp3XAarqVP|;7U=BF_sy2DZ8LmJvqwfYTT_4MDd$UxoE9kYSaOncQS(;INkvEGK(D|*x2v4m#402OMZ9^e%ksPwLoTUF#-<>skclu1}C5%uQ1t_Fvch@|zUMEpQ#z&nera&>4nX~**gU(9{C()?$Qpyiif@0Xcp`aYu6;L~rBO7`HQ8{w5z->eEGbJ$XyyTtL|DRI=t8Ed#8OoMJAKHjaQTM@Dtr>+dm@|zruf4qm(^Ar4qIPl46(}Cl?=F~dHHhaBHY$svnCy2aP&{1Dk4A+8i4WXQ6)GYe6$B`>sakRH<DulTlGhlk!LUn)2!kJul8XQZYw)A>Hp1XX@BUUFnds_;>VqG>vp|62VROV*ZU|NLT-+--M=Yr+6QCGSkz}X)IxQB)TwHKuTtzzI45w&EF*=+gyQ>dNO-N=kW?Q5Q1_BfVEfUyYEk;euR>}g@#EidMkeb+z;<3czh#a9n*#(LG72+{0M-ZSG8BXzC6}60{Kfz}cpcs<#A2dK|QE-sblc-fiiAgExzW~LfS|o`8Zh5m*z5X515F>y)q9HPhr=Q&c4mwG0W61egq9H@h-;UzP@%YE_xa;h0OxuuoJB5S?of=f~Y!RT4XXcfX%0bItEioeGzG9&ipePDZOj8qcyfmwTN?>%MTyvI%p5ci~M)82moN%_Yd1>H;zydFA_xA)S#N;I_C<ET7-lV|l^~IT1fC_va?^A19K|2a<i=<~#Aep2zG$~Mk;sLISj7fnxyJwcK8f{Xb0EJ!>c(&9@TiEyc3|0%Hk&=u8#UuLNMJI>M%)F$PUS#rL(8)o7VrX~Y&tk%~0+v@Wd3Oh=6||!momPO_-#P)G!O9MfpUDJt=XC*!C&~G1?UTl-z7e8QrG276q1oLDH>E)BygH~QI7f_Shil9cYeF$NM=V=AKYVTxtIp2Z-DTRLKryqs4Hsl2&>JceuLOyPNJB;9%LuSQZ>UI`Pz>AXMbbFOpo_uPH1-RNacb^*0SfL!Az)a6vs1U1v{%3LO`yowN*+VrfeV!|$2<k@;|%b26odNis{PK!b%|_Tb83+=?RO3>k~S22eK*H`=k@hQ`<<v!N8xn=ieX<h7R{l@xF#y)FVh?ZD8|OdF=-A>_B%jDjY)G*ppddzi1s_zC9&VJ`rQQk9k1U_M)4Pne7(M1EOgg*H==lGizHZa%QP1fg7|2QB>1QZP)y1Sh^>;K^LL`j5cMxlwMqmiW<^8Jy?Vt4LuPKIfmAJfuMVVY?I<2GizL7)KP^9*Q|_5{6glNqX5NZIJFdNUMxUYp`HZ$(h~+cdI=h=u2$#FjJ&`bB3%=g;xhD!xh<Ep@&H6k&GR#?@E<vC?>+|%;2v7{j3Ow0BLQztkl8NNP#aW*~MlV3|5PCzgQ`RVekI);6oiYK6Asao$efyQLTok|qqpqtmeu(cTKq2plvHZ;)(GY{w=ZJ<F1y)BiL`R_){3bJXLw?XO3m55kGc)xiLGi@h4J`S(-0?HyFN-MwG>o>|QH+>%tjegk{VWpZkTpwHN*Wb+m_^czVrm8`*YLV|vajXfKs3A-pctAX)?j#@DU1fJqLYQukm0og#mpQruHkj#^bW+Ig=BawKruLJh-i3?hQK0mKeDS6)i(i(0gYIb;Wdi{09f%bN-K^PPa6u^?(T9<bVL#i_Sc5I#OAPV$V&|<2Dxg9c_S6B8sY3_%o{0k)xPWOuCP~(v!2EK2&QQn_KI=V3s6jE=5=#S<lasG5*y4hk$X1@#TVP?`7(e``+Am*o?&0#fa1r#{>Q%lnfCRTmW*WlZqR#K_VpG?S%Kn_2G?K*?A`!n6Z-<Pz$`rxG}<De7+|wltduMj0yJ_b7;Oce5Hm(wttiHJx0Q)|Ox1O5JH(mm3EE!F44Vj?^`L!y5rvY;0`7A6k+_#@;^P{SD%x#aa&+hfP(`~BeU_jY_e3T6nzQ5shL<_Z@%Wev2vEq0#|^&bO!<J5<2L%53s4NFYAj##CXtXqJZ|wd7oZrQR>1HzuTyf7G_6W3cF%bMibq_;s=nqNVsYp0h629;g?@K8_?i;~I!HY3@HJPUkjn}he9arDcX$pCM6(V7iienWRGBTg*&>lvV`8>QoY^8kA#IUd`x%~;$-i-j(1?ux)VpR*{#BqDy>~<WHUF%yYAph`(OJa^a3Ba!JW$S`aCjh10gNa}BGs~hXs8**L*|HOx?(RcFbMcySF9o<a9$Unn6$tpj-TmGa4L<@5U)*uLMr(E&NOY8nX}WhO=jMLLhg865cZ<??uxKCIlr5*%LOQg&hDhJ*JHA<guNhNjclhUKp{5CBnW%Aj|5K=Ygyp3guR9ZZaa$6;S|wbeWEN9g}sN*5rw_y&k0b-<@}`5iZ#@kRa!Y%;1WwKCkxy*6q;0xUs~~utx2U7uc}5g&lI2-l=DZqYj3~%bWLQkvO(ffg<HP)ya2_p!8J+N-_b5KE@MryegTRBCTfSQACvSkt7<K>egO*UP{=M>e{4iU&Y~(dXd;!l3sC5n+mQ?G0=M_RfaykLm})>DhFaa4#aID~Q8_>9ERTAVlL$=YX+r`O6N2CT6yM7l4IA_(PYi`*O!2+^NkgqDwA4iOUJcy4H-ca0eB8v6XNE#<1iy_a9>6mX`?2iiwR4?JoSHeqkHx8(x1pFx)yNYJY|jFQ_djcjuXzXvP>fjMq5(T0=dVoh1?BvODZZ$jzYWDB<@~|+N%L&IteihsfEAz^a7`pp8eV_dJt6R5l1ZEpC_*uH?=Bi{ZTj4#dv%0o&NAFGI$~rL11gfJ3lkFXgVp0isEpRYQvqLq;>Sks$40Nc-_6a?8O4Z10hOGg3s4Mm)v|64J3<uK=OAl+TT+S&P<+j}b}N%7)uTWrYUMHpGEv)5jO=dXQdKe2L@!m%b4ap;Ck2X;aqVQfBEfMC8PndZ1Qnnd5DitVa1Tq~I7Tr-S17Vt1SkenButK)F<gp1w1q$2cVorVj$&pgWKryU<GyvsWbb>XLF{|m`2rLV8&2`#y!3ZFFM%>a>#VP{R4#xeR$!?>X&qQqE29|Gce`iwDWhM<@=7+;fyInUzy?Y(0u<f_iYO7=Dmhm^L)%)LZ@!c(o!h*BpVnn7ouMtXHpoIDP1R^U?sY{)L(%TA;l9M`aU1iyn@|kd*E5tOAmNxX5OSj;ArFMK9O9@bq|Qs3i`T+NyR&bpfeF9WNWO$9MwqA!_hWEmJIM&XW2n@jMbe5wy4=~ixmSrJOzHsc+|{}{&;V^m@wf(PMlBjICq{LanWAV|Eh<1EP1R_1@^zhvOYBo`ld7@L?oF!JhGNXDBdjPnQx`MyxTB=M_&n|?by0xgAvStN-xh{!0A#cjWCLCfAV4uyM2)0le#@kq$OLp^*>ntOnFvq}ke7h8t2%9nHRj=#s?jKjr?gIh;xR^BUKB9S^vuM+gr2h6^>W@PKq0izYs}2a{zR^4LQiHcKq1`SP3@8E`WxCKm!`?1w$Vdr4o-Rom}F)(8K6f?MOkwATLKh+!9eFi?<kN9cMo(1I${(QUn%&#eZEsF8=N*&kOm4+D3`l$hIe5IYB<O3o8c`$@qm%944b_=Y0o#0ty2%(_X|)+m%F0=1ZwO>^|O`Z(lp#wrY=D7sIxn1v&YP731@fmbpeVWvyLCLjybcAtj%8HCK@!T%iO2KHhTgTW0F9}usWK)A*GT+;scgSO6i*d#Un<(7M&cJwQ*<K5G`<jJ|Y4XlO~z*+W3*XMy!nkT(x3t9O0_9p^%S!?clC)NcYy4Ns|s(kAwh)oSNtkq(}sOpx96hl}O2?8t@e;q~0u5ZrY)V%4BsR`>DuHbB0qiq8Pk)huxQewo1{r$hiJw&gN)aMS)_*ti!gnjcUgVmbR5M+_AKc26h380kaOqFba@~S{UPiGEqyzC@>}}5ydbQ^^~@qyw$AtCpnym^rpx}MFd1eCMt|V%2o4xO_OOInr0P8BqNtEME+;=yPHuAYQ&h%i3Dm7dDLslIZ=S(SvGok{yB@SVoWJuI44@~Q=rfU^V<%saMw0zUZa;<b(aUKZvqs<BVW@V=I2riOL`L+`I;3FUHHgX8VV`TyosimtujYLW};Re2>b#R6FhULYK8{<gB1@F3eiw`u;M`iIvVf~Ry=Jeet70TJo9e*dM4%J`Wxhcmqye$#50eMcm?j=)#0c~qYf%VRe(Zv5hELP>^#-j1|6q8)8MbRX@EAM7?AT5?%9_yu02wMOpa@h6jGDp+M7@eRMi;w>_cWwyrG^lbLKt!keRol7#mK(u;=;ZF5TcWm>l_<vF8cuy9+2Lyjh}7$MJr5)0l^f({ZBT-GD;f@9s6-V(y3FeVbvrr9dGI=HIFOjOx2H%Fm#_yMW?pqi2kJwYBSsZYD<#C(o1R_~-~wJVF6l5DcBp@$V80T`Jkrs78z-7`psWR+QR6Qv9l5NP^-?9kIs>h9Vs?!cfRo6uRBb7(cT=`-3L#sq0MCiavfR6QFodW{#4OH-E31(<0ZKVrC9p(gY~PTs5@69h3=Xs>>N2MzBU6O!EXN2KC*{4p~rdkqD7d)kr4LD^SQBkJBV$V|Vk+t04w=fn*F+;RGnA{LI&J7B@>HX3gRzX~c|K+$@b48AUf~X)U)ZcB3koY2C+1&KmFRD8<i7wZBKc20L5<$73Ce5lJAsj!vW?9+Dp-1@WB12~doVjbk||_AtAyz}Ps7gQ5V1o|@R_pqQySffeaW<qWN>D^QG-S;!8G*@l0x@tH}%0uG7-6b~%30G79wB#<m4sFYcP0bPJ%*x;J%sMtu%FS1Ob2B`wYjA)2suyv17-)XRQ59W<11~T*SGT1t0=1haFLuTHB;t^InNrSCjF_mqw1y<Aw23tFW>oydlySr$xwQG?y7;Nn_YNEl`u0_&@LOS6$r6BP$bmov$hu**#_3F?Y8c{sWiU-Wl9fNB|ZtECaGct6?;JO8cTvpI{8EYJxnjP4jtg5x4kXO|fYxL{+rpg+cdT2H<N55YC3BOG!9xyg8qU8oN^M*;9Of5H<nYW;raZO~fQkUtP$l!B2JDR~tHSFtKP{=a#N<epfRXx#MhOD%mZO`GF8}{|hC<ZiQjC=N>WRuiIqPx4I?gV$YkK#Y6=K<g'))
    k=0
    for q,v in enumerate(b):
        if not v:continue
        x=q%99+1
        y=q//495*2+1
        z=q//99%5+1
        r=2600+k//165
        c=690+k%165*14
        a[r][c:c+14]=list(f' ({x:2d}, {y:3d}, {z}),')
        k+=1

    b=zlib.decompress(base64.b85decode('c-rmV=}r_|7=}@2!3h~eoUl+tL7^3A96(W-yo5^j{oe(<N+QN+Otjj3n_7?QteoT=e^k=;d&=EKRY{U0Ns{z)gIt~a8(lp~k|ZhqZYN2`G38tfa`@)?lu~U&%5En~+UsO!^V_a=>OgioNzz^?<KJ($+hw<tB<*!F{QdTUb275qNs{(D>3q9nx09s3PSW{y+3h4rd!2N?U9#Ir(q1R&e7o#+lBB&(()o7T?IcNiopiokvfD}0UMJ~%yX<z7q`gkk`F7duBx$dcbiQ4(+ey-1C+U2<>~@l*y-qscF4^rQX|I!XzFl^^_aI4ju-AQ(OOot%l60S)r0=E5ZucG}$$zog>~*Srl1q~8c9L|Touuc<$Zq!@BuRUnr02=VZYN25ouuc<NOn6(+Uq2JFI9FsN!shK1<Awn?a79e-A<CF?)B#1ui6`NB#*fH4R1rrZYRkS@2|K2jWt8|N9SZ@x07VC=V6j3!%33tc9INze!cxY@;~`hktEseBpLntrvBz!k`#Hj`<RkcY+X(EgZ~Av+a*bnce^iCOS0RWZ>cpuip3?BB-!nf6n?k6-!4fCx!Vsus9Z!zec$chto(r}NwV7|Dg18tJQ+z+?A`9s6eK-T#{G6lQsA3SuAU@Gk`#ZpxB6>gN#)k%{rjr<+2<~)B*|`<q|m#)J$B=gN|M6vcE@ETm0NSZy$jnv5<Le}k`#QmlO$XH0BK2*-A<DHUk}D1`G@yfsvQ%S-A<CU*U8}K`DC}tZYN3F>ty)*?M}tXZYN3F>ty)*?E|}Ab~{PZUMHPzm+W?uwAV>G-!8kIBx$dc&bLc;J4xE>B%N=U-A<CU*GW3xF1wv1X|I#cw@Y?AN!sfqoo|=jPLj0ONjl#yyPYKMb&}4vOLjX++Uq2pZ<pOplC;-J=i4Q_oh0pblFqlwZucG}$qvkm-KUBq$!;e}_t{DMUaIVNlBB&(()Utjx09s3PSW>MCA*y@?RApAmnyrRB<*$Ag5>w}?a79e-A<DBI?3?o+wFGQ?Ic<7UU%ilzL=bok=;&`<=$UUt{>T>d+w6mPLjo*hw)@MNs`@8lHt#<=ikkziX<uOZcjd@B$ZpI{~ORe(%B`IB-!nf6n?im@hVA*yxZI1PLieh<5`(*em}cik~F-0ev@QZ`U#3sfATFMk|aykmXYjsk|Y^k_uHl3<j*{kB>f~7Np?F)k{sfb;O%y)HyxAo+xB+9?)>_-y*9Ntu{QPK_Wiq`tA#sX=DfVTyu7@^zUH@PKi%5A`SHew>l@eBXWn0ZH~sd?o5|PXuP(nFdvWRc#b+0uo?kupWc2aK;Oxqo<<pN&Jv_N|;@)w;LjBqYJ~_=G'))
    for i,t in enumerate(b[77*3000:]):
        for j,c in enumerate(b[t*3000:(t+1)*3000].decode()):
            if c!=' ':a[i][j]=c
            
    for i in a:print(''.join(i))

def f9(print=print):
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
        s=''
        for j in range(n*2-1):
            x=min(i,2*n-2-i)
            y=min(j,2*n-2-j)

            v=dp[x+1][y+1]%2
            if i==n-1 or j==n-1:s+=db[4][v]
            elif i<n-1 and j<n-1:s+=db[0][v]
            elif i<n-1 and j>n-1:s+=db[1][v]
            elif i>n-1 and j<n-1:s+=db[2][v]
            else:s+=db[3][v]
        print(s)

funcs=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
funcs[int(input())]()
