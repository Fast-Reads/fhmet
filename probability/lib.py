import random
from math import factorial as f_, perm, gcd
from fractions import Fraction as Fr
from itertools import permutations, product
LV={}      # LV[lesson][level] = list of (tag, n, fn | list)
def P(k,v,tag,n):
    def d(fn): LV.setdefault(k,{}).setdefault(v,[]).append((tag,n,fn)); return fn
    return d
def F(k,v,tag,*items): LV.setdefault(k,{}).setdefault(v,[]).append((tag,len(items),[it(*i) for i in items]))
def it(q,c,w,s): return (q,c,w.split(' ; ') if isinstance(w,str) else w,s.split(' ; ') if isinstance(s,str) else s,None)
def st(v): return '{'+', '.join(map(str,v))+'}' if v else '∅'
def fr(x):
    x=Fr(x); return f'${x.numerator}$' if x.denominator==1 else r'$\f{%d}{%d}$'%(x.numerator,x.denominator)
def ft(x): return fr(x)[1:-1]
def dec(x): return ('%.4f'%float(x)).rstrip('0').rstrip('.')
def num(q,c,ws,s,lab=''):          # whole number answer
    o=[]
    for w in list(ws)+[c+1,c*2,c+2,c+3,c+10]:
        if w!=c and w>=0 and w==int(w) and w not in o:o.append(int(w))
    return (q,f'{c}',[str(w) for w in o[:3]],s,['n',c,str(c),lab])
def frac(q,c,ws,s,lab=''):
    c=Fr(c);o=[];d=c.denominator
    for w in list(ws)+[1-c,Fr(c.numerator+1,d),Fr(max(c.numerator-1,1),d),Fr(c.numerator,d+1),Fr(c.numerator,d+2)]:
        w=Fr(w)
        if w!=c and 0<w<1 and w not in o:o.append(w)
    assert 0<=c<=1 and len(o)>=3,(q,c,o)
    return (q,fr(c),[fr(w) for w in o[:3]],s,['n',float(c),ft(c),lab])
def deci(q,c,ws,s,lab=''):
    c=round(c,4);o=[]
    for w in list(ws)+[1-c,c+.1,c-.1,c+.05,c-.05]:
        w=round(w,4)
        if w!=c and 0<=w<=1 and w not in o:o.append(w)
    return (q,dec(c),[dec(w) for w in o[:3]],s,['n',c,dec(c),lab])
def text(q,c,w,s):
    o=[]
    for x in w:
        if x!=c and x not in o:o.append(x)
    assert len(o)>=3,(q,c,w);return (q,c,o[:3],s,None)
AU,AN,AB,BA,NA=r'$A\cup B$',r'$A\cap B$',r'$A\cap\bar{B}$',r'$\bar{A}\cap B$',r'$\bar{A}$'
NU,NN,ON=r'$\overline{A\cup B}$',r'$\overline{A\cap B}$',r'$(A\cap\bar{B})\cup(\bar{A}\cap B)$'
PU,PN,PA,PB=r'$P(A\cup B)$',r'$P(A\cap B)$','P(A)','P(B)'
V=lambda m:f'[[W v{m} 0]]'
def npr(n,r):return r'$_{%d}P_{%d}$'%(n,r)
