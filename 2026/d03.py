DAY,_,_=__file__.rpartition('.')

from alg.file import download_input
download_input(DAY)

r=[]
s=0

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        r+=[l]        
        
W,H=len(r[0]),len(r)

for i,l in enumerate(r):
    for j,c in enumerate(l):
        if c=='#':
            for h in range(i+1,H):
                if r[h][j]=='#':
                    w=(j)+(h-i)
                    if 0<=w<W and r[i][w]==r[h][w]=='#':
                        s+=1

print(s)

# ---

s=0
for i,l in enumerate(r):
    for j,c in enumerate(l):
        if c=='#':
            for h in range(i+1,H):
                for w in range(j,W):
                    if r[h][w]=='#':
                        dx,dy=w-j,h-i
                        q=[(i+dy,j+dx),(i+dx,j-dy),(i+dx+dy,j-dy+dx)]
                        if all(0<=y<H and 0<=x<W and r[y][x]=='#' for (y,x) in q):
                            s+=1
print(s)