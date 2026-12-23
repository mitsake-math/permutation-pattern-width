"""Reproduce the binary interval identities using integer arithmetic."""
from collections import defaultdict
from functools import lru_cache
def wt(w,g):
    return len(w)+g*w.count('2')
def accepts(x,y,g):
    return x==y or (g and x<y)
def embeds(l,u,g):
    it=iter(u)
    return all(any(accepts(x,y,g) for y in it) for x in l)

def add(a,b,s=1):
    c=list(a)+[0]*max(0,len(b)-len(a))
    for j,x in enumerate(b):c[j]+=s*x
    while c and not c[-1]:c.pop()
    return c

def mul(a,b):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(b):
        if x:
            for i,y in enumerate(a):c[i+j]+=x*y
    return c

def digits(v,n):
    raw=v.to_bytes(((v.bit_length()+8*n-1)//(8*n))*n,'little')
    return [int.from_bytes(raw[i:i+n],'little') for i in range(0,len(raw),n)]

@lru_cache(maxsize=160)
def F(l,u,g):
    """Distinct interval polynomial. One earliest host path per distinct word."""
    if not embeds(l,u,g):return []
    # A prefix has at most 2^weight(u) possibilities, so digit addition is exact.
    # For a long test use a tighter bound. Each retained prefix in a fixed
    # state extends injectively by the same completion of the bottom word.
    # Its count is bounded by the total interval size, evaluated separately.
    stride=(wt(u,g)//8+1 if len(u)<2000 else
            (direct_value(l,u,g,1).bit_length()+7)//8)
    need=[len(l)]*(len(u)+1)
    for i in range(len(u)-1,-1,-1):
        j=need[i+1]
        need[i]=j-int(j>0 and accepts(l[j-1],u[i],g))
    rows=[defaultdict(int) for _ in range(len(u)+1)]
    rows[0][0]=1
    out=0
    targets=[None,None]
    transitions=[]
    for k in range(len(u)-1,-1,-1):
        for j,d in enumerate('12'):
            if accepts(d,u[k],g):targets[j]=k+1
        transitions.append(tuple(targets))
    transitions=transitions[::-1]+[(None,None)]
    for i,row in enumerate(rows):
        for j,v in row.items():
            if j==len(l):out+=v
            for d,k in zip('12',transitions[i]):
                if k is None:continue
                z=j+int(j<len(l) and accepts(l[j],d,g))
                if z>=need[k]:
                    rows[k][z]+=v<<(8*stride*wt(d,g))
        row.clear()
    return digits(out>>(8*stride*wt(l,g)),stride)

def G(l,t,g):
    def stop(v):
        return add(F(l,v,g),[0]*(1+g)+F(l+'2',v,g),-1)
    return add(stop(t),stop(t[:t.rindex('2')]),-1)

def base(g):
    a=5-g
    x='1'*a+'2'+'1'*a
    y='1'*(2*a+g-1)
    return x,y,y,'1'*(len(y)-3)

def ends(x,y,s,r,n):
    return '2'.join([s,r]*n),'2'.join([x,y]*n+[x])

def polynomial(g):
    x,y,s,r=base(g)
    p=mul(F(r,y,g),F(s,x,g))
    q=mul(F(r,x,g),F(s,y,g))
    start=mul(G(s,x+'2'+y,g),F(r,x,g))
    finish=mul(F(s,x,g),F(r,y+'2'+x,g))
    inner=mul(mul(F(s,x,g),G(r+'2'+s,y+'2'+x+'2'+y,g)),F(r,x,g))
    return p,q,start,finish,inner

def profile(g,n):
    p,q,a,b,c=polynomial(g)
    pn,qn,z=[1],[1],[]
    for _ in range(n-1):
        z=add(mul(z,q),pn)
        pn,qn=mul(pn,p),mul(qn,q)
    return add(add(mul(qn,a),mul(pn,b)),mul(z,c))

def varying(g,x,y,first,blocks,last):
    """Gap decomposition at the odd lower markers. A block is a pair (r,s)."""
    left=F(first,x,g)
    total=G(first,x+'2'+y,g)
    for r,s in blocks:
        pl=mul(F(r,y,g),F(s,x,g))
        pr=mul(F(r,x,g),F(s,y,g))
        w=G(r+'2'+s,y+'2'+x+'2'+y,g)
        total=add(mul(total,pr),mul(left,w))
        left=mul(left,pl)
    return add(mul(total,F(last,x,g)),mul(left,F(last,y+'2'+x,g)))

def peaks(g,k,n):
    x,y,s,r=base(g)
    t=s[:-1]
    blocks=[(s,t)]*k+[(r,s)]*n+[(t,s)]*k
    words=[s]+[w for b in blocks for w in b]+[r]
    l='2'.join(words)
    u='2'.join([x,y]*(len(blocks)+1)+[x])
    return l,u,varying(g,x,y,s,blocks,r)

def sparse_formula(p,h):
    from math import comb
    out=[0]*(h+p+1)
    for b in range(p+1):
        for d in range(h+1):
            out[h-d+b]+=comb(p,b)*comb(d+b,b)
    return out

def direct_value(l,u,g,x):
    """Evaluate at a single integer by reading chosen words from right to left."""
    l,u=l[::-1],u[::-1]
    rows=[defaultdict(int) for _ in range(len(u)+1)]
    rows[0][0]=1
    # Keep only matchable states, by a rightmost completion test.
    need=[len(l)]*(len(u)+1)
    for i in range(len(u)-1,-1,-1):
        j=need[i+1]
        need[i]=j-int(j>0 and accepts(l[j-1],u[i],g))
    out=0
    for i,states in enumerate(rows):
        dest=[]
        for d in '12':
            if g and d=='1':k=i if i<len(u) else -1
            else:k=u.find(d,i)
            if k!=-1:dest.append((d,k+1))
        for j,b in states.items():
            if j==len(l):out+=b
            for d,k in dest:
                z=j+int(j<len(l) and accepts(l[j],d,g))
                if z>=need[k]:
                    increment=wt(d,g)-(wt(l[j],g) if z>j else 0)
                    rows[k][z]+=b*x**increment
        states.clear()
    return out

def test():
    from itertools import product
    if not __debug__: raise RuntimeError("run with assertions enabled")
    for g in (0,1):
        x,y,s,r=base(g)
        p,q,a,b,c=polynomial(g)
        assert p==[1,4,5,5,4,1] and q==[1,6,5,4,3,1]
        assert (sum(a),sum(b),sum(c))==[(5320,2185,170900),(4380,1670,146600)][g]
        for n in [1,2,3,4,5,10,20,32]:
            l,u=ends(x,y,s,r,n)
            prof=profile(g,n)
            assert prof==F(l,u,g)==varying(g,x,y,s,[(r,s)]*(n-1),r)
            assert len(prof)==5*n+13
        for v in product([s,r],repeat=6):
            l='2'.join(v)
            u='2'.join([x,y]*3+[x])
            assert F(l,u,g)==varying(g,x,y,v[0],[(v[1],v[2]),(v[3],v[4])],v[5])
        print('g =',g, 'main profiles and 64 nonconstant input tests passed')
        print('local totals',sum(a),sum(b),sum(c))
        for j in range(1,6):
            e=13
            xx='2'.join(['1'*e]*(j+1))
            cap=(j+1)*e+g*j
            for h in range(8):
                assert F('1'*(cap-h),xx,g)==sparse_formula(j,h)
        print('40 sparse-gap identities passed')
        l,u,p=peaks(g,40,200)
        peaks_at=[j for j in range(1,len(p)-1) if p[j]>max(p[j-1],p[j+1])]
        assert len(peaks_at)==2
        valley=min(range(*peaks_at),key=p.__getitem__)
        for point in (-2,-1,1,2,3):
            z=0
            for v in reversed(p):z=z*point+v
            assert z==direct_value(l,u,g,point)
        print('lengths',wt(l,g),wt(u,g),'ranks',len(p),'peaks',peaks_at,'valley',valley)
        print('valley ratio (parts per million, rounded down)',p[valley]*10**6//min(p[j] for j in peaks_at))
        print('five reversed evaluations passed')
        import sys
        if '--full' in sys.argv:
            assert p==F(l,u,g)
            print('Full independent profile passed')

if __name__=='__main__':test()
