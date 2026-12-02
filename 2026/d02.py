DAY,_,_=__file__.rpartition('.')

r=''

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        r+=l

def move(r):
    i=0
    s='roygbv'*2
    for c in r:
        j=s[i%6+1:].index(c)+1
        i+=j
    return i


print(move(r))

S='rvbgyo' #reverse of s
r=sorted(r,key=S.index)
print(move(r))