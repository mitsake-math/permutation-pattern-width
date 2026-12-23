"""Independent integer and exhaustive tests for the third set of notes."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction
from periodic import hist,witness

def next_table(w,g=False):
    table=[{} for _ in range(len(w)+1)]
    for i in range(len(w)-1,-1,-1):
        table[i]=table[i+1].copy()
        for a in range(1 if g else w[i],w[i]+1):
            table[i][a]=i+1
    return table

def dynamic(w):
    # Counts *only* words containing 21 by first-occurrence transitions.
    dp=[Counter() for _ in range(len(w)+1)]
    dp[0][(0,0,0)]=1
    ans=Counter()
    for i,edges in enumerate(next_table(w)):
        for (r,j,s),v in dp[i].items():
            if s==2:ans[r,j]+=v
            for a,k in edges.items():
                f=1 if s==0 and a==2 else 2 if s==1 and a==1 else s
                dp[k][r+1,j+(a==1),f]+=v
    return ans

def check_periodic():
    for n in (1,2,3,4,5,6,7,8,9,10,15,20,30):
        for r in range(7):
            w=(2,2,2,2,2,2,1)*n+(2,)*r
            c=dynamic(w)
            for a,b in [(1,0),(8,19)]:
                t=hist(n,r,a,b)
                for (l,j),x in c.items():t[l*a+j*b]-=x
                assert not any(t)
    n=8
    c=dynamic((2,2,2,2,2,2,1)*n)
    v=Counter(range(49))
    for (l,j),x in c.items():v[l]+=x
    selected=sorted((l,j,x) for (l,j),x in c.items() if 393<=8*l+19*j<=400)
    print('length, first run, count',selected)
    assert max(v.values())==v[33]==1878811
    assert sum(x for l,j,x in selected)==1893516
    assert witness(n)==(33,1878811,393,1893516)
    print('two histograms for 91 different hosts agree')

def direct(w,g=False):
    z={()}
    for t in w:
        z|={u+(x,) for u in z for x in range(1 if g else t,t+1)}
    return z

def greedy(w,u,g=False):
    i=0
    mask=[0]*len(w)
    for a in u:
        while i<len(w) and (w[i]<a if g else w[i]!=a):i+=1
        if i==len(w):return None
        mask[i]=1
        i+=1
    return mask

def check_runs(w):
    runs=[0]
    for i in range(1,len(w)):
        if w[i]!=w[i-1]:runs.append(i)
    runs.append(len(w))
    t=[b-a for a,b in zip(runs,runs[1:])]
    vectors=set()
    for u in direct(w):
        m=greedy(w,u)
        y=tuple(sum(m[a:b]) for a,b in zip(runs,runs[1:]))
        assert y not in vectors
        vectors.add(y)
    def sub(y,i,k):return y[:i]+(k,)+y[i+1:]
    for i,l in enumerate(t):
        freq=defaultdict(Counter)
        pairs=defaultdict(Counter)
        for y in vectors:
            freq[y[i+1:]][y[i]]+=1
            pairs[y[i+2:]][int(0<y[i]<l)]+=1
            if 0<y[i]<l:
                assert all(sub(y,i,x) in vectors for x in range(1,l))
            if 0<i<len(t)-1 and y[i-1]==t[i-1] and y[i+1]==t[i+1]:
                assert all(sub(y,i,x) in vectors for x in range(l+1))
        for f in freq.values():
            for h in range(1,l+1):
                assert sum(f[x] for x in range(h,l+1))*(l+2)>=f.total()*(l-h+1)
        if l>=3:
            for f in pairs.values():assert f[1]*(l+7)>=f.total()*(l-1)

def check_layers(w):
    K=max(w)
    gaps=[()]
    for x in w:
        if x==K:gaps.append(())
        else:gaps[-1]+=(x,)
    out=Counter()
    prefix=[()]
    for index,g in enumerate(gaps):
        D=direct(g,True)
        out.update(p+u for p in prefix for u in D)
        if g is gaps[-1] and False:break
        E=[u+(b,) for u in D for b in range(1,K+1) if u+(b,) not in D]
        prefix=[p+v for p in prefix for v in E]
    assert out==Counter(direct(w,True))

def covariance():
    # Compute the Hessian multiplied by sqrt(60)^3. Trace after
    # normalization has exponent vectors (6,0),(1,1),...,(7,1) minus c.
    vec=[(Fraction(2*x-7,2),Fraction(2*y-1,2)) for x,y in [(6,0)]+[(i,1) for i in range(1,8)]]
    g=list(map(sum,zip(*vec)))
    A,B,C=[60*sum(v[i]*v[j] for v in vec)-8*g[i]*g[j] for i,j in ((0,0),(0,1),(1,1))]
    assert (A,B,C)==(1872,-114,48)
    assert -B/C==Fraction(19,8)
    assert A*C/(A*C-B*B)==Fraction(2496,2135)
    print('scaled covariance',int(A),int(B),int(C),'squared ratio',A*C/(A*C-B*B))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("run with assertions enabled")
    covariance()
    check_periodic()
    for f,m in [(check_runs,7),(check_layers,6)]:
        for n in range(1,m+1):
            for w in product(range(1,4),repeat=n):f(w)
        print(f.__name__,sum(3**n for n in range(1,m+1)),'ternary hosts OK')
