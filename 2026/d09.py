DAY,_,_=__file__.rpartition('.')

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        r+=[l]

W,H=len(r[0]),len(r)
m=[list(l)for l in r]

#region methods

def get_neigbors_orto(m, y, x):
    for dy, dx in (-1, 0), (1, 0), (0, -1), (0, 1):
        X, Y = x+dx, y+dy
        if 0 <= X < len(m[0]) and 0 <= Y < len(m):
            yield m[Y][X]
        else:
            yield '#'

def resolve_normal(m):
    mmod=0
    while 1:
        q=[]
    #    break
        mod=0
        for i,l in enumerate(m):
            for j,c in enumerate(l):
                if c=='.':
                    q+=(i,j),
        for i,j in q:
            U,D,L,R=get_neigbors_orto(m,i,j) # U, R, L, D
            Uo,Ro,Lo,Do = U in 'F7|', R in '-J7', L in '-LF', D in 'LJ|'
            Uc,Rc,Lc,Dc = U in '#-LJ', R in '#|FL', L in '#|J7', D in '#-F7'
            if (Uc and Lc) or (Ro and Do):
                mod=1
                m[i][j]='F'
            elif (Uc and Rc) or (Lo and Do):
                mod=1
                m[i][j]='7'
            elif (Dc and Lc) or (Ro and Uo):
                mod=1
                m[i][j]='L'
            elif (Dc and Rc) or (Lo and Uo):
                mod=1
                m[i][j]='J'
            elif (Uo and Do) or (Lc and Rc):
                mod=1
                m[i][j]='|'
            elif (Lo and Ro) or (Uc and Dc):
                mod=1
                m[i][j]='-'

        mmod|=mod
        if not mod:break
    return m,mmod

def calc_value(m):
    s=0
    V={'|':2,'-':3,'F':5,'7':7,'L':11,'J':13}
    for i,l in enumerate(m):
        for j,c in enumerate(l):
            if c in V:
                s+= V[c] * (1+i + j*1000)
    return(s)

def follow(i,j,d): # d: ^ > v <
    while 1:
        c=m[i][j]
        if c=='.' or c not in '7FJL|-':return (i,j,d)
        if c=='|':
            i,j,d =(i-1,j,d) if d == 0 else (i+1,j,d)
        elif c=='-':
            i,j,d= (i,j-1,d) if d == 3 else (i,j+1,d)
        elif c=='F':
            i,j,d= (i,j+1,1) if d == 0 else (i+1,j,2)
        elif c=='7':
            i,j,d= (i,j-1,3) if d == 0 else (i+1,j,2)
        elif c=='L':
            i,j,d= (i,j+1,1) if d == 2 else (i-1,j,0)
        elif c=='J':
            i,j,d= (i,j-1,3) if d == 2 else (i-1,j,0)
        else:
            print('!')
            return

def resolve_loops(m):
    q=[]
    for i,l in enumerate(m):
        for j,c in enumerate(l):
            if c=='.':
                q+=(i,j),

    dd={(-1,0):0,(+1,0):2,(0,-1):3,(0,+1):1}

    for i,j in q:
        if m[i][j]!='.':continue
        U,D,L,R=get_neigbors_orto(m,i,j) # U, R, L, D
        Up,Rp,Lp,Dp = U in 'F7|', R in '-J7', L in '-LF', D in 'LJ|'
        Uo,Ro,Lo,Do = U in 'F7|.', R in '-J7.', L in '-LF.', D in 'LJ|.'
        if Up:
            r=follow(i-1,j,0)
            if r:
                y,x,d=r
                if (y,x) in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                    d=dd[(y-i,x-j)]
                    if d==1:
                        if Lo and not Do:m[i][j]='J'
                        if Do and not Lo:m[i][j]='|'
                    elif d==2:
                        if Lo and not Ro:m[i][j]='J'
                        if Ro and not Lo:m[i][j]='L'
                    elif d==3:
                        if Ro and not Do:m[i][j]='L'
                        if Do and not Ro:m[i][j]='|'
        if Dp:
            r=follow(i+1,j,2)
            if r:
                y,x,d=r
                if (y,x) in ((i-1,j),(i+1,j),(i,j-1),(i,j+1),):
                    d=dd[(y-i,x-j)]
                    if d==0:
                        if Lo and not Ro:m[i][j]='7'
                        if Ro and not Lo:m[i][j]='F'
                    elif d==1:
                        if Lo and not Uo:m[i][j]='7'
                        if Uo and not Lo:m[i][j]='|'
                    elif d==3:
                        if Ro and not Uo:m[i][j]='F'
                        if Uo and not Ro:m[i][j]='|'
        if Lp:
            r=follow(i,j-1,3)
            if r:
                y,x,d=r
                if (y,x) in ((i-1,j),(i+1,j),(i,j-1),(i,j+1),):
                    d=dd[(y-i,x-j)]
                    if d==0:
                        if Ro and not Do:m[i][j]='-'
                        if Do and not Ro:m[i][j]='7'
                    elif d==1:
                        if Do and not Uo:m[i][j]='7'
                        if Uo and not Do:m[i][j]='J'
                    elif d==2:
                        if Ro and not Uo:m[i][j]='-'
                        if Uo and not Ro:m[i][j]='J'
        if Rp:
            r=follow(i,j+1,1)
            if r:
                y,x,d=r
                if (y,x) in ((i-1,j),(i+1,j),(i,j-1),(i,j+1),):
                    d=dd[(y-i,x-j)]
                    if d==0:
                        if Lo and not Do:m[i][j]='-'
                        if Do and not Lo:m[i][j]='F'
                    elif d==2:
                        if Lo and not Uo:m[i][j]='-'
                        if Uo and not Lo:m[i][j]='L'
                    elif d==3:
                        if Do and not Uo:m[i][j]='F'
                        if Uo and not Do:m[i][j]='L'
    return m

#endregion

# part1
m,_=resolve_normal(m)
print(calc_value(m))

# part2
while 1:
    m=resolve_loops(m)
    m,mod=resolve_normal(m)
    if not mod:break
print(calc_value(m))

if False:
    with open(f'{DAY}_o.txt','w')as F:
        F.writelines(''.join(l)+'\n' for l in m)