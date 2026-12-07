DAY,_,_=__file__.rpartition('.')

import z3

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        l=l.split()
        r+=[l]

C={}
D={}
for l in r:
    a,_,*l=l
    if len(l)==2:
        c=[*map(int,l[1].split(','))]
        D[a]=0,c
        C[a]=c
    elif len(l)==3:
        dc = [*map(int,l[0].split(','))]
        co=l[2]
        D[a]=1,dc,co
    else:
#        print(l)
        D[a]=2,l[1],l[3]

def res(v):
    if v in C:
        return C[v]
    i,*l=D[v]
    if i==1:
        d,b=l
        x,y=res(b)
        dx,dy=d
        C[v]=x+dx,y+dy
        return C[v]
    if i==2:
        a,b=l
        x,y=res(a)
        X,Y=res(b)
        C[v]= x+(X-x)//2 , y+(Y-y)//2
        return C[v]


print(res('SHOVEL'))

#part (1+)2
s = z3.Solver()

C={}
def I(name):
    if name not in C:
        C[name] = z3.Reals('%s_x %s_y'%(name,name))
    return C[name]

for l in r:
    a,_,*l=l
    ix,iy=I(a)
    if len(l)==2:
        x,y=[*map(int,l[1].split(','))]
        s.add(ix==x)
        s.add(iy==y)
    elif len(l)==3:
        x,y = [*map(int,l[0].split(','))]
        cx,cy=I(l[2])
        s.add(ix==cx+x)
        s.add(iy==cy+y)
    else:
        bx,by=I(l[1])
        cx,cy=I(l[3])
        s.add(ix == bx+(cx-bx)/2)
        s.add(iy == by+(cy-by)/2)


assert s.check() == z3.sat

m = s.model()

def find(s):
    x,y=C[s]
    print(m.eval(x),m.eval(y),sep=',')

find('SHOVEL')
find('X')
