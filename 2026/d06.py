DAY,_,_=__file__.rpartition('.')

from alg.util import rotate90clockwise
import re

from alg.file import download_input
download_input(DAY)

r=[]
with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        l=[*map(int,re.findall(r'\d+',l))]
        r+=[l]
        
        

e={}
for a,*b in r:
    for c in b:
        e[a]=e.get(a,set())|{c}
        e[c]=e.get(c,set())|{a}

W=int(len(e)**0.5)
g=[[0]*W for _ in range(W)]

i=0
for j,v in e.items():
    if len(v)==2:
        i=j
        break
g[0][0]=i
a,b=e[i]
g[1][0]=a
g[0][1]=b

seen={i,a,b}
idx={i:(0,0),a:(1,0),b:(0,1)}

def n(i,j):
    ns=set()
    for x,y in (i-1,j),(i,j-1),(i+1,j),(i,j+1):
        if 0<=x<W>y>=0:
            ns.add(g[x][y])
    return ns-{0}


q={(i,j)for i in range(W)for j in range(W)}-{*idx.values()}
while q:
    for i,j in q:
        v = n(i,j)
        if len(v)>=2 and not g[i][j]:break
    if len(v)<2: # edge
        for i,j in q:
            v = n(i,j)
            if len(v)==1 and not g[i][j] and (i in (0,W-1) or j in (0,W-1)):break
        a=v.pop()
        ia,ja=idx[a]
        if len(e[a]-n(ia,ja))==1:
            w=(e[a]-n(ia,ja)).pop()
            seen.add(w)
            g[i][j]=w
            idx[w]=(i,j)
            q-={(i,j)}
    else:
        a,b,*_=v
        nc=((e[a]&e[b])-seen)
        q-={(i,j)}
        w=nc.pop()
        g[i][j]=w
        idx[w]=(i,j)
        seen.add(w)
        
print(g[20][20])

# ---

g2=g
for _ in range(2):
    for _ in range(4):
        idx = {g[i][j]:(i,j)for i in range(W)for j in range(W)}
        x,y = idx[1]
        dx,dy = (47-x,30-y)
        idx = {g[i][j]:(i+dx,j+dy)for i in range(W)for j in range(W)}
        if idx[1] == (47,30) and idx[2]==(29,59) and idx[3] == (56,35):
            RES=idx[2026]
            print(','.join(map(str,RES)))
            break
        g=rotate90clockwise(g)
    g=[l for l in zip(*g)]