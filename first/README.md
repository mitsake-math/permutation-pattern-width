# Width and rank profiles of permutation pattern intervals

**Research draft, 23 December 2026.** This repository presents a proposed negative answer to the uniform-ratio question in [Tyler B. Hughes, §6](https://hexagonmath.org/2612.03234v1). It includes two further results. The proofs are mathematical arguments. The code checks finite instances and local counts. No independent peer review, formal proof, or claim of priority is implied.

In the classical pattern order, one permutation lies below another when it is the relative order of a subsequence. An **antichain** contains no two distinct comparable patterns. Write $w$ for maximum antichain size and $R$ for the largest number of distinct patterns of a single length.

| Result | Scope | Statement |
|---|---|---|
| [1 · Width versus rank](width.md) | Explicit layered intervals with layers of size at most 3 | Top length $13n+4$, bottom length $9n-3$, and $w/R=\Theta(\sqrt n)$. Thus the ratio is unbounded. |
| [2 · Maximum additive deficiency](deficiency.md) | Principal downsets with top length $N$ | The maximum of $w-R$ lies between $\Omega(2^N/N^{3/2})$ and $O(2^N/\sqrt N)$. Its $N$th root tends to 2. |
| [3 · Limiting rank profiles](profiles.md) | Layered intervals with layers of size at most 3 | All probability laws on $[1/2,9/16]$ occur as weak limits of normalized ranks. In particular there can be arbitrarily many peaks separated by lower ranks. |

Theorem 1 does not assert an unbounded ratio for principal downsets. Theorem 2 leaves a polynomial factor open. Theorem 3 allows plateaus in the general peak statement. The finite example has two strict peaks. The question about unimodality of arbitrary principal permutation downsets remains outside these results.

## Reproduce

Use Python 3.10 or later, standard library only, with assertions enabled.

```sh
python check.py --n 512 --full --direct
```

The command reproduces [sample.txt](sample.txt). Omitting `--direct` skips the slowest check, the independent enumeration by rank for the 6660-entry example. A quick run is `python check.py --n 16`. No randomness, network access, or floating point decisions are used.

- `local_checks` counts distinct words in short intervals, checks pair polynomials and verifies the rank decomposition against a second method.
- `formula` evaluates the closed polynomial in a large integer base exceeding the total coefficient sum. The geometric quotient is exact. `antichain` replaces one factor at a time by exact polynomial division and adds the largest long-gap rank from each slot.
- `greedy` is independent of the gap argument. For each candidate next letter it uses the earliest possible position in the upper word. Simultaneously it tracks the longest prefix of the lower word greedily matched. This gives one path per distinct accepted word. The algorithm prunes states whose remaining upper suffix cannot fit the remaining lower word. A base larger than $2^{|U|}$ suffices, as there are at most that many distinct subpatterns of the upper permutation, including prefixes.
- `principal_checks` recovers the full 34-entry suffix downset by repeated deletion, then checks the binomial comparisons for four finite sizes. The asymptotic conclusion uses the proof in the note.
- `--full` checks the separate two-peak witness by both the first-eligible-slot decomposition and the greedy method.

The antichain size printed for the example is a certified **lower bound** on width. The program does not compute maximum matchings on the large intervals.

[ranks.csv](ranks.csv) contains the full rank counts for both examples. Import the final column as text to preserve hundreds of digits. The separate command `python literal.py` checks the 12 ranks at $n=1$ by deleting entries of an explicit permutation, with no gap or word encoding. It finds 592 interval elements out of 1300 distinct subpatterns of the top.

## Provenance and search scope

AI-generated research notes and code prepared with OpenAI ChatGPT/Codex. The motivating open questions appear in Hughes's [17 December 2026 preprint](https://hexagonmath.org/2612.03234v1) and [companion page](https://mathdiscoveries.org/results/pattern-poset-not-sperner). The two-leader suffix is Hughes's. The dense prefix adapts the [Albert–Coleman–Flynn–Leader grid](https://arxiv.org/abs/math/0609771). The layered-order translation appears in [McNamara and Steingrímsson](https://arxiv.org/abs/1305.5569).

The existence of a non-unimodal classical interval was [reported previously](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/). See [profiles.md](profiles.md) for the distinction and credits. Searches of indexed web results, including arXiv, Hexagon, GitHub and public proof pages, for the author, title, Sperner ratio, width versus largest rank, generalized subword order, layered intervals and multiple peaks did not locate these three specific statements. Unindexed works, alternate terminology and recent announcements remain possible.
