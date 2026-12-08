DAY,_,_=__file__.rpartition('.')

from math import isqrt

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        *_,l=l.split(': ')
        r+=l,

seed,st,le=r

st,le=int(st),int(le)

s=seed
i=0
while len(s)<st+le:
    i+=1
    s+=s[i-1:][:i][::-1]
print(s[st-1:st-1+le])

# ---

def char_at(seed, p):
    l=len(seed)
    while p>=l:
        w=p-l # offset from seed end
        # find triangular number block.
        #     w=(n*(n+1))//2
        n = (isqrt(8*w+1)+1) // 2 # length of current tr-row
        tr = n*(n-1)//2 # previous full triangle
        offset = w - tr # row offset
        row_source_end = 2*n-2 # row is copied from range(n-1, (n-1)+n) (n-1...(n-1)*2, end exclusive)
        p =  row_source_end - offset
    return seed[p]

def solve(seed, st,le):
    return ''.join(char_at(seed,st+i-1)for i in range(le))

print(solve(seed,st,le))
print(solve(seed,st + 100000000000000,le))
