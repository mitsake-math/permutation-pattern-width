"""Extra tests for the variable-gap construction. Pure Python 3.10+."""
from binary import F, G, varying, sparse_formula, embeds, wt
from itertools import product
from fractions import Fraction
from math import comb

def check():
    assert __debug__
    for g in [0,1]:
        tests=0
        for p in [1,2,3,4]:
            b=p+7
            x='2'.join(['1'*b]*(p+1))
            W=(p+1)*b+g*p
            k=2
            y='1'*(W-k)
            for d in [0,1,3]:
                r=y[:len(y)-d]
                assert F(r,x,g)==sparse_formula(p,k+d)
                v=y+'2'+x+y
                l=r+'2'+y
                u=y+'2'+x+'2'+y
                assert embeds(l,v,g) and embeds(v,u,g)
                assert not embeds(l+'2',v,g)
                assert not embeds(v,u[:u.rindex('2')],g)
                assert G(l,u,g)[wt(v,g)-wt(l,g)]>0
            for choices in product([0,1,3],repeat=2):
                blocks=[(y[:len(y)-d],y) for d in choices]
                l='2'.join([y]+[s for pair in blocks for s in pair]+[y])
                u='2'.join([x,y]*3+[x])
                assert F(l,u,g)==varying(g,x,y,y,blocks,y)
                tests+=1
        print('g =',g, tests,'multi-gap profiles and 12 switch witnesses passed')
    for p in [1,2,3,4,6,8]:
        # k = 16^p so k^(1+1/p) is exactly integral.
        k=16**p
        def mass(h):
            return sum(comb(p,b)*comb(h+b+1,b+1) for b in range(p+1))
        lo,hi=[Fraction((d+1)*mass(k),mass(k+d)) for d in (8*k,32*k)]
        assert lo>1>hi
    print('All six opposite-sign balance checks passed.')

if __name__=='__main__':check()
