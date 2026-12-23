"""Check principal downset examples and certify the asymptotic constants."""
from collections import deque
from fractions import Fraction
from itertools import product
import gzip
import json
from pathlib import Path
import sys

def down(p):
    return {
        tuple(y-(y>x) for y in p if y!=x) for x in p
    }

def ideal(*tops):
    seen=set(tops)
    todo=list(seen)
    while todo:
        for t in down(todo.pop()):
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return seen

def tail(n,*leaders):
    return leaders+tuple(i for i in range(n,0,-1) if i not in leaders)

def cases():
    yield 'even', (1,3,2),tail(19,3,14,8),0
    yield 'odd', (2,4,6,1,5,3),tail(18,2,13,7),1

def build(head,body):
    a,b=sorted(ideal(head)),sorted(ideal(body))
    low=ideal(*(tuple(y-(y>x) for y in body if y!=x) for x in body[1:3]))
    la={x:i for i,x in enumerate(a)}
    lb={x:i for i,x in enumerate(b)}
    edges=[]
    for i,x in enumerate(a):
        for z in sorted(down(x)):
            edges.extend((i*len(b)+j,la[z]*len(b)+j) for j in range(len(b)))
    for j,x in enumerate(b):
        for z in sorted(down(x)):
            edges.extend((i*len(b)+j,i*len(b)+lb[z]) for i in range(len(a)))
    r=[len(x)+len(y) for x,y in product(a,b)]
    picked={i for i,(x,y) in enumerate(product(a,b)) if y in low}
    assert all(v in picked for u,v in edges if u in picked)
    return r,edges,picked

def closure(edges,weights):
    # Directed implication u -> v requires including v whenever u is chosen.
    # Integer max flow by blocking flows, followed by a residual cut check.
    s=len(weights)
    t=s+1
    graph=[[] for _ in range(t+1)]
    def arc(u,v,c):
        a=[v,c,None]
        b=[u,0,a]
        a[2]=b
        graph[u].append(a)
        graph[v].append(b)
        return b
    total=sum(v for v in weights if v>0)
    back=[arc(u,v,total+1) for u,v in edges]
    for i,c in enumerate(weights):
        if c>0:arc(s,i,c)
        if c<0:arc(i,t,-c)
    value=0
    while True:
        level=[-1]*(t+1)
        level[s]=0
        queue=deque([s])
        while queue:
            u=queue.popleft()
            for v,c,_ in graph[u]:
                if c and level[v]<0:
                    level[v]=level[u]+1
                    queue.append(v)
        if level[t]<0:break
        ptr=[0]*(t+1)
        def send(u,n):
            if u==t:return n
            while ptr[u]<len(graph[u]):
                e=graph[u][ptr[u]]
                if e[1] and level[e[0]]==level[u]+1:
                    f=send(e[0],min(n,e[1]))
                    if f:
                        e[1]-=f
                        e[2][1]+=f
                        return f
                ptr[u]+=1
            return 0
        while (f:=send(s,total+1)):value+=f
    take={i for i in range(s) if level[i]>=0}
    assert all(v in take for u,v in edges if u in take)
    score=sum(weights[i] for i in take)
    assert score==total-value
    return score,[b[1] for b in back]

def verify(weights,edges,flow):
    """No flow algorithm needed. Move nonnegative amounts down in the poset."""
    assert len(edges)==len(flow)
    residual=weights[:]
    for (u,v),z in zip(edges,flow):
        assert type(z)==int and z>=0
        residual[u]-=z
        residual[v]+=z
    return sum(max(0,z) for z in residual)

def main():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    regenerate='--regenerate' in sys.argv
    path=Path(__file__).with_name('flows.json.gz')
    if regenerate:
        store={}
    else:
        with gzip.open(path,'rt') as f:
            store=json.load(f)

    for name,head,body,par in cases():
        r,edges,picked=build(head,body)
        q=(2*sum(r)+(1+par)*len(r))//(2*len(r))
        print(name,len(head),len(body),'parity',par,'q',q)
        print('total',len(r),sum(r),'ideal',len(picked),sum(r[j] for j in picked))
        gain=sum(2*r[j]+par-2*q-1 for j in picked)
        print('gain',gain,'normalized by core size',Fraction(gain,2**(len(head)+len(body))))
        for k in (q-1,q,q+1):
            w=[2*v+par-2*k-1 for v in r]
            key=f'{name}_{k}'
            if regenerate:
                score,store[key]=closure(edges,w)
            maximum=verify(w,edges,store[key])
            expected={q-1:sum(w),q:gain,q+1:0}[k]
            assert maximum==expected
            assert gain=={'even':459,'odd':1330}[name]
            print(k,'max ideal weight',maximum,'full weight',sum(w),'gain over best constant',maximum-max(0,sum(w)))
    if regenerate:
        with gzip.open(path,'wt') as f:
            json.dump(store,f,separators=(',',':'))

if __name__=='__main__':main()

