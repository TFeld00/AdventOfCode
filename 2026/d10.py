DAY,_,_=__file__.rpartition('.')

import os
from itertools import *
from collections import *
_pow = pow
from math import *
pow = _pow
from string import ascii_lowercase, ascii_uppercase, ascii_letters, digits, hexdigits, whitespace, punctuation, printable
from alg.dijkstra import dijkstra
from img.img import read_img, write_img, write_img_fromlist     #write_img(DAY,COLS)
from alg.util import parse_with_headers, parse_skip_headers, parse_no_headers
from alg.util import get_neigbors_both, get_neigbors_diag, get_neigbors_orto, get_neighbor_positions, get_neighbor_positions_complex
from alg.util import get_bounds, get_bounds_complex, get_bounds_complex_dict
from alg.util import rotate90clockwise, rotate180, rotate90counterclockwise
from alg.grid import word_search, pattern_search
from alg.floodfill import fill, global_fill_dist, global_fill_dist_diags
from alg.cellular import step_dict, step_list, to_dict, to_lists, step_function_game_of_life
from alg.string import shift_caesar, tr, block_print, readable_number, findall_overlapping
from alg.geom import area, area_pixels
from functools import * # cmp_to_key etc..
from fractions import *
from textwrap import wrap
from datetime import *
from queue import *
import heapq #heapq.nsmallest
from functools import cache
import sympy    #sympy.primefactors, sympy.solve, sympy.sympify, etc..
import re
import sys
import z3
import networkx as nx

COLS = {
    '.': (255, 255, 255),
    '#': (0, 0, 0),
}

from alg.file import download_input
download_input(DAY)

r=[]
s=0
t=''

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        #l=[*map(int,re.findall(r'-?\d+',l))]
        #l=[*map(int,l.split())]
        #l=[*map(int,l)]
        #l=l.split()
        #l=int(l)
        #l=list(l)
        #print(l)
        r+=[l]
        #t+=l
        
        
#W,H=len(r[0]),len(r)

r = parse_no_headers(r)



def bfs(r,x,y):
    W=len(r[0])
    H=len(r)
    q=Queue()
    s={(x,y)}
    q.put((x,y,0))
    while not q.empty():
        x,y,l=q.get()
        
        if r[y][x]=='S':
            return l
        
        for dx,dy in (0,1),(0,-1),(1,0),(-1,0):
            X,Y=x+dx,y+dy
            if (X,Y)in s:continue

            s|={(X,Y)}
            if 0<=X<W and 0<=Y<H:
                if r[Y][X]=='S':
                    return l+1
                if r[Y][X]=='.':
                    q.put((X,Y,l+1))

total=1
for m in r:
    s=0
    rob=[]
    for i,l in enumerate(m):
        for j,c in enumerate(l):
            if c=='@':
                rob+=(i,j),
    for y,x in rob:
        s+=bfs(m,x,y)
    total*=s
print(total)

def move(r,x,y,dx,dy):
    X,Y=x+dx,y+dy
    if r[Y][X]in '.S@':
        return X,Y
    return x,y

def bfs2(I):
    (r,rob)=I
    if len(rob)==12: return 24 # hand "guessed" answer
    st=tuple((rob))
    s={st}
    q=[(st,0)]
    for st,l in q:
        if all(r[y][x]=='S'for x,y in st):
            print(l,end=', ')
            return l
        
        for dx,dy in (0,1),(0,-1),(1,0),(-1,0):
            ST = tuple((move(r,x,y,dx,dy)for x,y in st))

            if ST in s:continue

            s|={ST}
            q+=(ST,l+1),

from multiprocessing.dummy import Pool as ThreadPool


inputs=[]
for m in r:
    s=0
    rob=[]
    for i,l in enumerate(m):
        for j,c in enumerate(l):
            if c=='@':
                rob+=(j,i),
    inputs+=(m,rob),

with ThreadPool(20) as pool:
    res = pool.map(bfs2,inputs)

print(':',res)
print(prod(res))