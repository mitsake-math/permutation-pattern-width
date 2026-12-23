"""Exact verification. Python 3.10+ with only the standard library.
Run with assertions enabled.  See README.md for the scope of these checks.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from math import comb as _comb

comb = lru_cache(None)(_comb)


def embeds(s, t):
    it = iter(t)
    return all(any(a >= b for a in it) for b in s)


def weight(s):
    return sum(map(int, s))


def downset(t):
    out = {""}
    for c in t:
        out |= {w + str(d) for w in out for d in range(1, int(c)+1)}
    return out


def histogram(words, offset=0):
    h = Counter(weight(w)-offset for w in words)
    assert min(h) >= 0
    return [h[i] for i in range(max(h)+1)]


@lru_cache(None)
def interval(s, t):
    return histogram((w for w in downset(t) if embeds(s, w)), weight(s))


def plus(a, b, sign=1):
    c = list(a) + [0]*max(0, len(b)-len(a))
    for j, r in enumerate(b):
        c[j] += sign*r
    return c


def times(a, b):
    c = [0]*(len(a)+len(b)-1)
    for j, r in enumerate(b):
        if r:
            for i, v in enumerate(a):
                c[i+j] += r*v
    return c


def pack(a, stride):
    return int.from_bytes(b"".join(x.to_bytes(stride, "little") for x in a), "little")


def unpack(x, stride):
    raw = x.to_bytes(((x.bit_length()+8*stride-1)//(8*stride))*stride, "little")
    return [int.from_bytes(raw[i:i+stride], "little") for i in range(0, len(raw), stride)]


def greedy(lower, upper):
    """Distinct words via earliest embeddings, independently of all gap formulas.
    Store a rank vector as digits in base B > 2**weight(upper).
    Every distinct subword arises by deleting a subset of permutation entries.
    """
    assert embeds(lower, upper)
    l, u = list(map(int, lower)), list(map(int, upper))
    stride = (sum(u)+8)//8
    # need[i] counts how much of l must have been matched before suffix u[i:].
    need = [len(l)]*(len(u)+1)
    for i in range(len(u)-1, -1, -1):
        j = need[i+1]
        need[i] = j - int(j > 0 and u[i] >= l[j-1])
    rows = [defaultdict(int) for _ in range(len(u)+1)]
    rows[0][0] = 1
    out = 0
    for i, row in enumerate(rows):
        for j, counts in row.items():
            if j == len(l):
                out += counts
            mx = 0
            for k in range(i, len(u)):
                if need[k+1] > j+1:
                    break
                if u[k] <= mx:
                    continue
                for d in range(mx+1, u[k]+1):
                    z = j + int(j < len(l) and d >= l[j])
                    if z >= need[k+1]:
                        rows[k+1][z] += counts << (8*stride*d)
                mx = u[k]
                if mx == 3:
                    break
        row.clear()
    return unpack(out >> (8*stride*sum(l)), stride)


X, Y = "121", "111"
P = [1, 2, 2, 2, 1]
Q = [1, 1, 2, 3, 1]
H = [0, 4, 15, 34, 68, 103, 114, 98, 60, 21, 3]
C = [1, 1, 2, 4, 3, 5, 10, 12, 14, 13, 6, 1]
G = [1, 5, 9, 9, 5, 1]  # absolute weight minus four


def endpoints(config):
    gaps = [s for a, b, copies in config for s in [a,b]*copies]
    return "3".join(gaps), "12131113"*(len(gaps)//2)+"121"


def parts(s, x, y):
    a, b = interval(s, x), interval(s, y)
    m = interval(s, x+"3"+y)
    overlap = times([1,0,0]+interval("",x), b)
    w = plus(m, overlap, -1)
    assert min(w) >= 0
    return a, b, m, w


def gap_count(lower, upper):
    pref, total = [1], []
    t = upper.split("3")
    assert len(t) == len(lower.split("3"))+1
    for j, (s, x, y) in enumerate(zip(lower.split("3"), t, t[1:])):
        a, b, m, w = parts(s, x, y)
        total = plus(times(total, b), times(pref, w if j else m))
        pref = times(pref, a)
    return total


def local_checks():
    a, b, m, w = parts(Y, X, Y)
    d, e, f, v = parts("", Y, X)
    assert times(a, d) == P and times(b, e) == Q
    assert plus(times(w, e), times(a, v)) == H+[0]
    assert times(plus(m, w, -1), e) == C
    assert sum(m)*sum(e)+sum(a)*sum(f) == 672
    for t in (X+"2"+Y, Y+"2"+X):
        assert histogram((z for z in downset(t) if len(z)>3), 4) == G
    pairs = [("", "1"), ("11","111"), ("2","12"), ("21","121")]
    assert {z for p in pairs for z in p} == downset(X)
    assert all(embeds(a,b) for a,b in pairs)
    for n in (1,2,3,4,8,16):
        l,u = endpoints([(Y,"",n)])
        exact = gap_count(l,u)
        assert exact == greedy(l,u) == formula(n)
        if n == 1:
            assert exact == interval(l,u)
    # Exhaustive check of all 4^3 sequences of 3 binary gaps under this scheme.
    from itertools import product
    for s in product(("", "1", "11", "111"), repeat=3):
        l, u = "3".join(s), "3".join([X,Y,X,Y])
        assert gap_count(l,u) == greedy(l,u)


def formula(n):
    # Integer substitution with power-of-two base, evaluating the exact polynomial.
    stride = (3*n+20+n.bit_length()+7)//8
    p,q,h,c = [pack(t,stride) for t in (P,Q,H,C)]
    z,rem = divmod(p**n-q**n,p-q)
    assert rem == 0
    a = unpack(h*z+c*q**(n-1),stride)
    assert sum(a) == (520*n+72)*8**(n-1)
    assert len(a) == 4*n+8 and max(a) <= 269*8**n
    return a


def next_product(row):
    # Replace one Q by P. Divide low coefficient first, using Q(0)=1.
    r = row+[0]*4
    d = [0]*len(row)
    for j in range(len(row)-4):
        b = r[j]
        assert b >= 0
        r[j+1] -= b
        r[j+2] -= 2*b
        r[j+3] -= 3*b
        r[j+4] -= b
        d[j+1] += b
        d[j+3] -= b
    assert not any(r[len(row)-4:])
    return plus(row,d)


def antichain(n):
    # Base row G Q^(n-1), then G P^i Q^(n-1-i).
    stride = (3*n+16)//8
    row = unpack(pack(G,stride)*pack(Q,stride)**(n-1),stride)
    total = 0
    for i in range(n):
        total += max(times(row,Q)) + max(times(row,[1,1]))
        if i+1 < n:
            row = next_product(row)
    assert pack(row,stride) == pack(G,stride)*pack(P,stride)**(n-1)
    return total


def principal_checks():
    # Generate distinct subpatterns by deleting one entry and standardizing.
    k=5
    a,b = 4*k+3, 2*k+1
    tail = (a,b)+tuple(j for j in range(6*k+4,0,-1) if j not in (a,b))
    seen, todo = {tail}, [tail]
    while todo:
        t = todo.pop()
        for x in t:
            s = tuple(y-int(y>x) for y in t if x!=y)
            if s not in seen:
                seen.add(s)
                todo.append(s)
    all_ranks = Counter(map(len,seen))
    low = Counter(len(t) for t in seen if all(x>y for x,y in zip(t[1:],t[2:])))
    assert (len(seen),sum(j*v for j,v in all_ranks.items())) == (1969,35981)
    assert (sum(low.values()),sum(j*v for j,v in low.items())) == (396,7546)
    for m in (2000,2001,20000,20001):
        def f(c,j):
            return sum(v*comb(m, m//2+j-i) for i,v in c.items())
        j = 18 + m%2
        assert f(all_ranks,j) == max(f(all_ranks,t) for t in range(36))
        assert f(low,j+1)>f(low,j)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n",type=int,default=512,help="size of the width certificate")
    ap.add_argument("--direct", action="store_true", help="independent full rank vector for the width family (slower)")
    ap.add_argument("--full",action="store_true",help="also check the two-peak interval")
    args = ap.parse_args()
    if not __debug__ or args.n<1:
        ap.error("use positive n and run without -O")
    local_checks()
    principal_checks()
    print("Local polynomials, small intervals, and the 34-entry tail verified.")
    n=args.n
    vector=formula(n)
    if args.direct:
        assert vector == greedy(*endpoints([(Y,"",n)]))
        print(f"Independent greedy count agrees on all {len(vector)} width-family ranks.")
    r=max(vector)
    a=antichain(n)
    print(f"n = {n}, bottom length = {9*n-3}, top length = {13*n+4}")
    print(f"R = {r}\nConstructed antichain size = {a}")
    z = a*10**6//r
    print(f"Width / R >= {z//10**6}.{z%10**6:06d} (rounded down)")
    if args.full:
        l,u=endpoints([(Y,'1',25),(Y,'',180),('1',Y,25)])
        p=gap_count(l,u)
        assert p == greedy(l,u)
        peaks=[i for i in range(1,len(p)-1) if p[i]>max(p[i-1],p[i+1])]
        assert peaks == [447,478]
        v=min(range(448,478),key=p.__getitem__)
        print(f"Two peaks. Lengths {weight(l)}, {weight(u)}. All {len(p)} ranks agree.")
        for i in [447,v,478]:
            print(f"rank {i} = {p[i]}")


if __name__=="__main__":
    main()
