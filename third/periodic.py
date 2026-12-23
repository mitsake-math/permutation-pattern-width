"""Integer checks of the two histograms for (2222221)^n followed by r twos.
Python 3.10+. No floating point decisions. The first-run letter is 1.
"""
from fractions import Fraction

def hist(n, r, a, b):
    # A word with l letters including j ones has weight a*l + b*j.
    # Coefficients are packed as base-256^stride digits. There are fewer
    # than 16^n * 8 distinct words by the injection into greedy run
    # counts (7*2 choices per complete period would suffice with 4n bits).
    stride=(4*n+4+7)//8
    x=a*8*stride
    y=(a+b)*8*stride
    end_2=end_1=0
    for _ in range(n):
        # H <- H*x^6 + (1+G)*(x+...+x^6) by six single-letter updates
        m=1+end_1
        for _ in range(6):
            end_2=(end_2+m)<<x
        end_1=(1+end_2+end_1)<<y
    for _ in range(r):
        end_2=(1+end_2+end_1)<<x
    top=1+end_1+end_2
    raw=top.to_bytes(((top.bit_length()+8*stride-1)//(8*stride))*stride,'little')
    out=[int.from_bytes(raw[j:j+stride],'little') for j in range(0,len(raw),stride)]
    # Remove the words 1^i 2^j. For every i, choose the first i ones.
    for i in range(n+1):
        for j in range(6*(n-i)+r+1):
            out[(a+b)*i+a*j]-=1
    assert min(out)>=0
    return out

def witness(n,r=0,weights=(8,19)):
    a,b=weights
    u=hist(n,r,1,0)
    v=hist(n,r,a,b)
    assert sum(u)==sum(v)
    # The increasing patterns up to length 6*n+r each contribute one.
    for j in range(6*n+r+1):
        u[j]+=1
    best=0; start=0; total=0
    for i,x in enumerate(v):
        total+=x
        if i>=a:total-=v[i-a]
        if total>best:
            best=total
            start=i-a+1
    return u.index(max(u)),max(u),start,best

def numbers():
    for n in [2,3,4,5,6,7,8,9,10,15,20,30,40,60,100,200,400]:
        k,R,h,w=witness(n)
        print('n',n,'N',7*n,'peak length',k,'band',h,h+7,'ratio %.10f'%float(Fraction(w,R)))
        if n<=20:
            print('R',R,'witness',w)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("run with assertions enabled")
    numbers()
