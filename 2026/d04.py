DAY,_,_=__file__.rpartition('.')

from itertools import *

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        r+=[l]

def solve(b):
    l=len(b)
    for w in range(1,len(b)+1):
        s=[b[j:j+w]for j in range(0,l,w)]
        s=[set(v)-{'?',None}for v in zip_longest(*s)]
        
        if max(len(v) for v in s)<=1:return w

print(sum(solve(b)for b in r))

print(solve(''.join(r)))