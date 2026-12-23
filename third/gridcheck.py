"""Small direct tests of the grid comparison lemma, without asymptotics."""
from itertools import product

def runs(w):
    a=[0]
    for x,y in zip(w,w[1:]):
        a.append(a[-1]+(x<y))
    return a

def rowscols(w):
    c=runs(w)
    inverse=sorted(range(len(w)),key=w.__getitem__)
    r=runs(inverse)
    return [(c[i],r[w[i]]) for i in range(len(w))]

def standardize(w):
    ranks={x:i for i,x in enumerate(sorted(w))}
    return tuple(ranks[x] for x in w)

def inflate(blocks):
    return standardize([(r,-c,v) for (c,r),block in sorted(blocks.items(),key=lambda x:(x[0][0],-x[0][1])) for v in block])

def embeds(a,b):
    # Require order agreement at each recursion step. No block labels used.
    used=[]
    def rec(i,start):
        if i==len(a):return True
        for j in range(start,len(b)-len(a)+i+1):
            if all((a[k]<a[i])==(x<b[j]) for k,x in enumerate(used)):
                used.append(b[j])
                if rec(i+1,j+1):return True
                used.pop()
        return False
    return rec(0,0)

def main():
    # A binary choice of length-two block type independently at three sites.
    # Use the two conclusions of the good-set test directly.
    grid=[(c,r) for c in range(4) for r in reversed(range(4))]
    special=[(0,0),(1,2),(3,3)]
    examples=[]
    for choices in product([(),(0,),(0,1),(1,0)],repeat=len(special)):
        d=dict.fromkeys(grid,(0,))
        d.update(zip(special,choices))
        active=[p for p in grid if d[p]]
        q=inflate(dict.fromkeys(active,(0,)))
        if rowscols(q)!=active:continue
        if any(abs(q[i]-q[j])<=2 for i in range(len(q)) for j in range(i+1,min(i+3,len(q)))):continue
        examples.append((choices,inflate(d)))
    assert len(examples)>27
    assert len({a for _,a in examples})==len(examples)
    yes=0
    for (x,a),(y,b) in product(examples,repeat=2):
        predicted=all(embeds(i,j) for i,j in zip(x,y))
        assert predicted==embeds(a,b)
        yes+=int(predicted)
    print('grid examples',len(examples),'ordered pairs',len(examples)**2,'comparable',yes)
if __name__=='__main__':
    if not __debug__:raise RuntimeError("run with assertions enabled")
    main()
