# Antichains, rank distributions and the permutation pattern order

**Research drafts • 23 December 2026** · [第三轮中文简报](third/排列主下集的宽度与极限.pdf)

Width $w$ is the largest size of a family of pairwise incomparable elements. The largest rank size $R$ counts distinct patterns at one length. A principal downset permits every deletion from the top, including deletion of all entries. Our starting questions come from [Hughes, §6](https://hexagonmath.org/2612.03234v1).

## 中文导读

本项目区分两个看似相同、答案却不同的问题。对于上下端都可变化的排列区间，草稿给出的构造使「最大反链大小 / 最大层大小」无界；但对包含顶排列所有子模式的**主下集**，这里并未证明一般情形有界或无界。第三轮给出若干有界的特殊类，以及一整段可达到的极限比值。有限程序核验的是实例与算术，不是对无限结论的独立证明。

- [第一轮：排列区间的反链与层宽](first/排列区间的反链与层宽.pdf)
- [第二轮：两类二元区间与主下集](second/排列模式研究续篇.pdf)
- [第三轮：排列主下集的宽度与极限](third/排列主下集的宽度与极限.pdf)

## Third round

Two restricted families from the second round exhibit a sharp distinction. Allowing a moving bottom gives unbounded ratios in both. Taking the entire principal downset gives bounded ratios in both, with extensions well beyond the two binary classes.

| Note | Main result |
|---|---|
| [D. Distinct subsequences](third/words.md) | Over every alphabet the width and largest rank of the distinct subwords of a host are both of order the number of subwords divided by the Euclidean norm of the vector of run lengths. This bounds permutation ratios when the top descent count and bottom length are bounded. |
| [E. Layered permutations](third/layers.md) | For fixed maximum layer size, principal width and largest rank are of the same order. The note gives a common scale in terms of the layer sizes. |
| [F. Multiples of seven](third/periodic.md) | In a family of one-descent principal downsets an explicit antichain divided by the largest rank tends to $\sqrt{2496/2135}\approx1.0812431$. At length 56 the exhibited antichain beats the peak by 14,705. |
| [G. Grid inflations](third/grid.md) | The actual ratio of principal width to largest rank can converge to any number from 1 through $\sqrt{2496/2135}$. The proof transfers products of finite pattern downsets to a single host, preserving all comparisons on a large subset. These hosts need not have bounded descent count. |

The third round does not settle whether principal ratios are bounded over all permutations. The order of maximum additive deficiency is also still open up to a factor of order $N$. The endpoint in F and G is a proved achievable limit for the respective statistics. It is not claimed to be an extremal value.

### Reproduction

Use Python 3.10 or later with assertions enabled. No external packages are needed.

~~~sh
python third/check.py
python third/gridcheck.py
python third/periodic.py
~~~

- [Cross-checks](third/checks.txt) compare two different exact counting methods for 91 hosts, check the covariance algebra with fractions, test reverse greedy claims on 3,279 ternary words and test the layered factorization on 1,092 ternary words.
- [Grid checks](third/gridcheck.txt) compare coordinatewise containment with direct embedding searches for 2,916 ordered pairs. The small test checks the two quotient conditions directly, so it does not need the asymptotic occupancy test.
- [Numerical output](third/numbers.txt) gives peak lengths and antichain bands through top length 2,800. The last script uses packed polynomial coefficients and may take a minute or longer.

The new notes include proofs. The tests check finite instances and arithmetic. The classical fixed-descent encoding, layered encoding, dense grid and minimum-variance product theorem are credited in the notes. Searches of public results for permutation pattern widths, distinct subsequences, bounded descents and generalized subword order did not establish priority. These are AI-assisted drafts without formal verification or external peer review. Earlier work and checks follow below.

## Second round

| Note | Main result |
|---|---|
| [Two binary orders](second/binary.md) | The ratio of width to largest rank is unbounded even for intervals consisting entirely of one-descent permutations. It is also unbounded for intervals consisting of direct sums of 1 and 21. Each family achieves order $\sqrt n$ with top length $22n+O(1)$. |
| [Lower-half rank laws](second/limits.md) | Within either class, every probability law on $[0,1/2]$ can be obtained as a weak limit of normalized rank. This includes arbitrarily many separated peaks. |
| [Fixed outer permutations](second/cores.md) | An optimization formula gives the exact leading deficiency for two families of principal downsets. This raises the leading lower-bound constants from the first round by factors of about 4273 and 30953 for even and odd total lengths. |

The two interval restrictions are separate. Both width-ratio constructions have nonempty lower endpoints. Whether the ratio is unbounded on principal downsets is left open. The asymptotic lower and upper bounds for maximum principal deficiency still differ by a factor of order $N$. The new constants describe specific constructions and are not asserted to be globally optimal.

## Reproduce the second round

Run these commands from the repository root with Python 3.10 or later and assertions enabled. Only the standard library is used.

```sh
python second/binary.py --full
python second/crosscheck.py
python second/cores.py
```

- The first command compares the section recurrence with a direct greedy word automaton. It checks the full vectors of two 1258-rank examples. Omit `--full` for the smaller tests and five independent evaluations of each large polynomial. See [full output](second/binary-full.txt).
- The second command checks sparse-gap formulas and terminal conditions, including several internal twos per gap. See [extra tests](second/extra.txt).
- The third command reconstructs the finite product posets and verifies six upper bounds using [nonnegative integer transfers](second/flows.json.gz). It checks matching ideals for the lower bounds. See [output](second/core-results.txt). No flow solver is needed for verification. Running `python second/cores.py --regenerate` recomputes and replaces the transfer file with a maximum-flow construction.

## Earlier results and research status

[First-round README](first/README.md) provides the earlier size-three construction, additive lower bound, and related limiting rank profiles. The first directory retains the files of the earlier archive.

The notes and code were produced with OpenAI ChatGPT/Codex. Proofs are given in the linked notes. Finite computations do not by themselves prove the infinite results. There has been no external peer review or formal proof. Searches of publicly indexed material for the Hughes questions, ordinary and generalized subword orders, Sperner ratios and one-descent intervals did not identify the same results. This is not a guarantee of priority. In particular the word correspondences, shellability for fixed descents, dense grid method and maximum-closure algorithm are prior work cited in the notes.

## License

Original Python source code is licensed under [MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC-1.0.txt). Original documentation, notes, PDFs, figures, and certificate/output data are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0.txt). Attribution: m1tsake, *Antichains, rank distributions and the permutation pattern order*, with a link to this repository. Third-party references and dependencies retain their own terms.

许可：原创代码采用 MITNC-1.0；原创文稿、笔记、图表、说明及证书和输出数据采用 CC BY 4.0。第三方材料保持原有权利和许可。
