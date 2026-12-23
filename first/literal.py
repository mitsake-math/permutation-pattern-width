"""Independent literal-permutation check of the smallest interval."""
from collections import Counter
from itertools import combinations


def standardize(seq):
    ranks = {v:i for i,v in enumerate(sorted(seq),1)}
    return tuple(ranks[v] for v in seq)


def patterns(top):
    seen = {top}
    stack = [top]
    while stack:
        p = stack.pop()
        for i in range(len(p)):
            q = standardize(p[:i]+p[i+1:])
            if q not in seen:
                seen.add(q)
                stack.append(q)
    return seen


def main():
    lower = (1, 2, 3, 6, 5, 4)
    upper = (1, 3, 2, 4, 7, 6, 5, 8, 9, 10, 13, 12, 11, 14, 16, 15, 17)
    whole = patterns(upper)
    ranks = Counter(len(t)-len(lower) for t in whole if any(
        standardize(s) == lower for s in combinations(t, len(lower))))
    counts = [ranks[i] for i in range(len(upper)-len(lower)+1)]
    assert counts == [1, 5, 17, 38, 71, 108, 124, 110, 74, 34, 9, 1]
    print(len(whole), "distinct patterns in the principal downset")
    print(sum(counts), "patterns in the interval")
    print(counts)


if __name__ == "__main__":
    main()
