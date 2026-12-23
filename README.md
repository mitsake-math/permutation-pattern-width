# Antichains, rank distributions and the permutation pattern order / 反链、秩分布与排列模式偏序

**Research drafts • 23 December 2026** · [Third-round brief in Chinese](third/排列主下集的宽度与极限.pdf)

**研究草稿 · 2026 年 12 月 23 日** · [第三轮中文简报](third/排列主下集的宽度与极限.pdf)

Width $w$ is the largest size of a family of pairwise incomparable elements. The largest rank size $R$ counts distinct patterns at one length. A principal downset permits every deletion from the top, including deletion of all entries. Our starting questions come from [Hughes, §6](https://hexagonmath.org/2612.03234v1).

宽度 $w$ 是一族两两不可比元素所能达到的最大基数；最大层大小 $R$ 是固定长度的不同模式数在所有长度上的最大值。主下集包含从顶排列任意删除元素得到的所有模式，包括删光元素得到的空排列。出发点见 [Hughes，第 6 节](https://hexagonmath.org/2612.03234v1)。

## Reader’s guide / 导读

This project distinguishes two superficially similar questions. For permutation intervals with both endpoints allowed to vary, the constructions give unbounded ratios of width to largest rank size. For **principal downsets**, which include all patterns of the top permutation, the general boundedness question remains open. The third round gives special classes with bounded ratios and a whole interval of attainable limiting ratios. The programs check finite examples and arithmetic, not the infinite theorems independently.

本项目区分两个看似相同、答案却不同的问题。对于上下端都可变化的排列区间，草稿给出的构造使「最大反链大小 / 最大层大小」无界；但对包含顶排列所有子模式的**主下集**，这里并未证明一般情形有界或无界。第三轮给出若干有界的特殊类，以及一整段可达到的极限比值。有限程序核验的是实例与算术，不是对无限结论的独立证明。

- [Round 1: Antichains and rank sizes in permutation intervals](first/排列区间的反链与层宽.pdf)  
  [第一轮：排列区间的反链与层宽](first/排列区间的反链与层宽.pdf)
- [Round 2: Two binary interval classes and principal downsets](second/排列模式研究续篇.pdf)  
  [第二轮：两类二元区间与主下集](second/排列模式研究续篇.pdf)
- [Round 3: Width and limits of principal permutation downsets](third/排列主下集的宽度与极限.pdf)  
  [第三轮：排列主下集的宽度与极限](third/排列主下集的宽度与极限.pdf)

## Third round / 第三轮

Two restricted families from the second round exhibit a sharp distinction. Allowing a moving bottom gives unbounded ratios in both. Taking the entire principal downset gives bounded ratios in both, with extensions well beyond the two binary classes.

第二轮研究的两个特殊族在这里呈现出鲜明差别：允许改变区间下端时，两族的比值都无界；改取整个主下集时，两族的比值都有界。后一结论还可推广到远超这两个二元类的情形。

| Note<br>笔记 | Main result<br>主要结果 |
|---|---|
| [D. Distinct subsequences](third/words.md)<br>D. 不同子序列 | Over every alphabet the width and largest rank of the distinct subwords of a host are both of order the number of subwords divided by the Euclidean norm of the vector of run lengths. This bounds permutation ratios when the top descent count and bottom length are bounded.<br>对任意字母表，宿主词的不同子词所成偏序的宽度与最大层大小，都与「不同子词数除以各等字符段长度向量的欧几里得范数」同阶。由此可知，当顶排列的下降数与底排列的长度均有界时，排列区间的宽度与最大层大小之比有界。 |
| [E. Layered permutations](third/layers.md)<br>E. 分层排列 | For fixed maximum layer size, principal width and largest rank are of the same order. The note gives a common scale in terms of the layer sizes.<br>若各层长度的上界固定，则主下集宽度与最大层大小同阶。文中用各层的长度给出二者共同的数量级。 |
| [F. Multiples of seven](third/periodic.md)<br>F. 长度为 7 的倍数 | In a family of one-descent principal downsets an explicit antichain divided by the largest rank tends to $\sqrt{2496/2135}\approx1.0812431$. At length 56 the exhibited antichain beats the peak by 14,705.<br>在一族单下降排列的主下集中，一个显式反链的大小与最大层大小之比趋于 $\sqrt{2496/2135}\approx1.0812431$。在长度为 56 时，该反链比最大层多 14,705 个元素。 |
| [G. Grid inflations](third/grid.md)<br>G. 网格膨胀 | The actual ratio of principal width to largest rank can converge to any number from 1 through $\sqrt{2496/2135}$. The proof transfers products of finite pattern downsets to a single host, preserving all comparisons on a large subset. These hosts need not have bounded descent count.<br>主下集实际宽度与最大层大小之比，可趋于从 1 到 $\sqrt{2496/2135}$ 的任意值（含端点）。证明把有限模式下集的乘积转移到单个宿主排列上，在一个大子集上保留全部比较关系。这些宿主的下降数不必有界。 |

The third round does not settle whether principal ratios are bounded over all permutations. The order of maximum additive deficiency is also still open up to a factor of order $N$. The endpoint in F and G is a proved achievable limit for the respective statistics. It is not claimed to be an extremal value.

第三轮并未解决所有排列的主下集比值是否一致有界。最大加法亏量的量级也未完全确定，上下界仍相差一个 $N$ 阶因子。F 和 G 中的端点是对应统计量可达到的极限，并非已知的极值。

### Reproduction / 复现第三轮

Use Python 3.10 or later with assertions enabled. No external packages are needed.

需要 Python 3.10 或更高版本，并保持断言启用。无需安装第三方包。

~~~sh
python third/check.py
python third/gridcheck.py
python third/periodic.py
~~~

- [Cross-checks](third/checks.txt) compare two different exact counting methods for 91 hosts, check the covariance algebra with fractions, test reverse greedy claims on 3,279 ternary words and test the layered factorization on 1,092 ternary words.  
  [交叉核验](third/checks.txt)：对 91 个宿主比较两种精确计数方法，用分数运算核对协方差推导，在 3,279 个三元词上检验反向贪心结论，并在 1,092 个三元词上检验分层分解。
- [Grid checks](third/gridcheck.txt) compare coordinatewise containment with direct embedding searches for 2,916 ordered pairs. The small test checks the two quotient conditions directly, so it does not need the asymptotic occupancy test.  
  [网格核验](third/gridcheck.txt)：对 2,916 个有序对，比较逐坐标包含判定和直接搜索嵌入的结果。小规模测试直接核验两个商结构条件，不需要渐近占用判据。
- [Numerical output](third/numbers.txt) gives peak lengths and antichain bands through top length 2,800. The last script uses packed polynomial coefficients and may take a minute or longer.  
  [数值输出](third/numbers.txt)列出顶排列长度直至 2,800 时的峰值所在长度与反链带。最后一个脚本将多项式系数打包运算，运行可能需要一分钟或更久。

The new notes include proofs. The tests check finite instances and arithmetic. The classical fixed-descent encoding, layered encoding, dense grid and minimum-variance product theorem are credited in the notes. Searches of public results for permutation pattern widths, distinct subsequences, bounded descents and generalized subword order did not establish priority. These are AI-assisted drafts without formal verification or external peer review. Earlier work and checks follow below.

新笔记给出数学证明；程序只核验有限实例与算术。固定下降数编码、分层编码、稠密网格以及最小方差乘积定理的来源均已注明。就排列模式宽度、不同子序列、有界下降数和广义子词序进行的公开检索不足以确认优先权。这些是 AI 辅助完成的草稿，未经形式化验证或外部同行评审。前两轮结果与核验如下。

## Second round / 第二轮

| Note<br>笔记 | Main result<br>主要结果 |
|---|---|
| [Two binary orders](second/binary.md)<br>两种二元偏序 | The ratio of width to largest rank is unbounded even for intervals consisting entirely of one-descent permutations. It is also unbounded for intervals consisting of direct sums of 1 and 21. Each family achieves order $\sqrt n$ with top length $22n+O(1)$.<br>即使区间完全由单下降排列组成，宽度与最大层大小之比仍可无界；对元素均由 1 和 21 直和而成的区间，比值也可无界。两个族都在顶排列长度为 $22n+O(1)$ 时达到 $\sqrt n$ 阶。 |
| [Lower-half rank laws](second/limits.md)<br>下半区间的秩分布 | Within either class, every probability law on $[0,1/2]$ can be obtained as a weak limit of normalized rank. This includes arbitrarily many separated peaks.<br>在任一类中，$[0,1/2]$ 上的任意概率分布都可作为归一化秩的弱极限；特别地，可以出现任意多个彼此分隔的峰。 |
| [Fixed outer permutations](second/cores.md)<br>固定外层排列 | An optimization formula gives the exact leading deficiency for two families of principal downsets. This raises the leading lower-bound constants from the first round by factors of about 4273 and 30953 for even and odd total lengths.<br>一个优化公式给出两类主下集加法亏量的精确首项。与第一轮相比，总长度为偶数和奇数时，下界的首项常数分别提高至原来的约 4,273 倍和 30,953 倍。 |

The two interval restrictions are separate. Both width-ratio constructions have nonempty lower endpoints. Whether the ratio is unbounded on principal downsets is left open. The asymptotic lower and upper bounds for maximum principal deficiency still differ by a factor of order $N$. The new constants describe specific constructions and are not asserted to be globally optimal.

这两个区间限制是分别施加的。两个无界比值构造的区间下端都不是空排列。对于主下集，该比值是否无界仍未解决；最大主下集加法亏量的渐近上下界仍相差一个 $N$ 阶因子。新常数针对具体构造，不主张全局最优。

## Reproduce the second round / 复现第二轮

Run these commands from the repository root with Python 3.10 or later and assertions enabled. Only the standard library is used.

在仓库根目录执行以下命令。需要 Python 3.10 或更高版本，并保持断言启用。只用到标准库。

```sh
python second/binary.py --full
python second/crosscheck.py
python second/cores.py
```

- The first command compares the section recurrence with a direct greedy word automaton. It checks the full vectors of two 1258-rank examples. Omit `--full` for the smaller tests and five independent evaluations of each large polynomial. See [full output](second/binary-full.txt).  
  第一条命令将分段递推与直接贪心词自动机作比较，核验两个各含 1,258 个秩层的实例的完整向量。省略 `--full` 可运行较小测试，并对每个大多项式作五次独立求值。见[完整输出](second/binary-full.txt)。
- The second command checks sparse-gap formulas and terminal conditions, including several internal twos per gap. See [extra tests](second/extra.txt).  
  第二条命令核验稀疏间隙公式与终止条件，涵盖一个间隙内部出现多个数字 2 的情况。见[附加测试](second/extra.txt)。
- The third command reconstructs the finite product posets and verifies six upper bounds using [nonnegative integer transfers](second/flows.json.gz). It checks matching ideals for the lower bounds. See [output](second/core-results.txt). No flow solver is needed for verification. Running `python second/cores.py --regenerate` recomputes and replaces the transfer file with a maximum-flow construction.  
  第三条命令重建有限乘积偏序集，利用[非负整数转移证书](second/flows.json.gz)核验六个上界，并核验给出相应下界的序理想。见[输出](second/core-results.txt)。核验无需流求解器；运行 `python second/cores.py --regenerate` 则会用最大流构造重新生成并覆盖转移文件。

## Earlier results and research status / 早期结果与研究状态

[First-round README](first/README.md) provides the earlier size-three construction, additive lower bound, and related limiting rank profiles. The first directory retains the files of the earlier archive.

[第一轮 README](first/README.md)介绍早期层大小至多为 3 的构造、加法亏量下界以及相关极限秩分布。第一轮目录保留了早期归档文件。

The notes and code were produced with OpenAI ChatGPT/Codex. Proofs are given in the linked notes. Finite computations do not by themselves prove the infinite results. There has been no external peer review or formal proof. Searches of publicly indexed material for the Hughes questions, ordinary and generalized subword orders, Sperner ratios and one-descent intervals did not identify the same results. This is not a guarantee of priority. In particular the word correspondences, shellability for fixed descents, dense grid method and maximum-closure algorithm are prior work cited in the notes.

笔记与代码由 OpenAI ChatGPT/Codex 协助生成，证明见所链接的笔记。有限计算本身不证明无限情形的结论。工作未经外部同行评审，也没有形式化证明。对 Hughes 的问题、普通及广义子词序、Sperner 比值和单下降区间所作的公开索引检索，未找到相同结果，但这并不保证优先权。特别是词与排列的对应、固定下降数情形的可壳性、稠密网格方法和最大闭包算法，均为笔记中引用的前人工作。

## License / 许可

Original Python source code is licensed under [MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC-1.0.txt). Original documentation, notes, PDFs, figures, and certificate/output data are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0.txt). Attribution: m1tsake, *Antichains, rank distributions and the permutation pattern order*, with a link to this repository. Third-party references and dependencies retain their own terms.

原创 Python 源码采用 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE-MITNC-1.0.txt)。原创说明文档、笔记、PDF、图及证书与输出数据采用[知识共享署名 4.0 国际许可（CC BY 4.0）](LICENSE-CC-BY-4.0.txt)。署名请注明 m1tsake、项目名《Antichains, rank distributions and the permutation pattern order》，并附上本仓库链接。第三方引用材料与依赖项沿用各自的许可。
