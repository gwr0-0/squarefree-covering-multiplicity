# 公开但未评审材料的补充查新

检索于 2026-12-25。范围涵盖 GitHub、Hexagon、Diderot、Palomar 和 Left to Solve 的公开材料。与前两轮论文检索合读。查新 [searched]，绝对优先权 [open]。新增推论见 [DIFFUSE](DIFFUSE.md)、[SOFT](SOFT.md)、[TARGETS](TARGETS.md)。这些是本轮研究笔记，尚未经过独立审稿，未更改仓库接受状态。

## 1. 结论与修订建议

本轮需要改动论文的相关工作部分。最重要的是 [Sinity 的八篇独立横截集稿件和 Lean 项目](https://github.com/Sinity/independent-transversals/tree/dfcb3922e895d14023f0d95d94cae75f10e75522)。这些材料明确给出平均负载计数底数，研究了软冲突对数二阶项、接近等号时的结构及删一部的计数。其平均度定理还直接处理了本项目的一个极限子类。

仍未在已查公开材料中找到直接证明下列同对象结论的先例。

- 一般完全图逐对禁配质量上限 $c/n$ 下，$C_n=n(1-d_{\rm crit}(K_n))$ 满足 $\liminf C_n>1/4$。目前继续以 [Csikvári–Nagy](https://arxiv.org/abs/1407.7873) 与 [Nagy](https://doi.org/10.37236/533) 给出的 $1/4\le\liminf C_n\le\limsup C_n\le1/2$ 为外部渐近基线。公开的固定 $n$ 严格改进见上轮 BASELINES §5。仓库 .2815 与后续工作稿分开列，不计入外部基线。
- 无额外局部度条件的硬禁配最少计数 $F_n=\inf Z^{1/n}$ 在 $c\downarrow0,nc\to\infty$ 时 $\log F_n=-c/2-3c^2/8+o(c^2)$ 及相应删除结构。软模型已经有完全相同的根式和换元后的二阶系数，不能笼统宣称首创。
- 前一轮非对称标签模型中 $0<c\le 2\mathrm e/(1+\mathrm e)^2$ 的精确极限，以及按部极小无独立横截集、恰有 $n-1$ 个完全二部连通分量时的逐对最优质量与严格树旋转。已有相关分量计数、逻辑树表示和单目标判据，须引述。

优先保留的增量是逐对预算下的硬禁配、规模一致性和极值结构。正文应分别定义 $p_{ij}$、$\sum_jp_{ij}$、$d_{ij}(x)$ 和 $\sum_jd_{ij}(x)$，否则读者很容易把已有的 $1/2$ 定理套过来。

## 2. 哪些公开结果改变了判断

### 2.1 一个此前遗漏的精确子类

[Sinity，Counting independent transversals at twice the maximum degree，v13，Theorem 7.2](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/independent-transversals.tex#L1174-L1201) 控制每部平均度与单点对每个其他部的度。令 $d_{ij}(x)$ 为固定 $x$ 后另一部与之冲突的概率。若 $\max_{i,j,x} d_{ij}(x)\to0$，则对任意固定 $0<c<1$，在逐对预算下计数底数的尖锐渐近保证为
$$
J(c)=\exp\int_0^1\log(1-ct)\,dt .
$$
这是外部定理的直接换算，等色冲突构造也见原文。其展开为 $\log J(c)=-c/2-c^2/6+O(c^3)$。不要再把局部度趋零的子类列作全新任务。

[本轮推论](DIFFUSE.md) 在 $0<c\le1/4$ 只要求单部最大冲突概率按取值与部平均趋零，并允许例外部。由于 $J(c)>h(c)$，一般近极值系统必有正比例的取值对某部形成常量级阻挡，同时必有正比例的取值连向线性多个部的强阻挡值。两种角色可以不同。此结论使用外部 Theorem 7.2，无需接受本地待审的更强计数稿。它把下一步压缩为研究两种角色是否能无显著代价地分开、强阻挡值能否同时有多个重要目标。

在 $c=1/4$ 的不同条件下，下列数各有来源。构造只给一般极小值上界。

| 条件 | 每部计数底数 | 方向或性质 |
|---|---:|---|
| 每部平均负载至多 $1/4$ | $\sqrt{\mathrm e}/2\approx.824361$ | Sinity 命题 2′ 的下界 |
| 每个值至多对另一部有冲突，且逐值总负载至多 $1/4$ | $27/32=.84375$ | Sinity 定理 9，无逐对约束时尖锐 |
| 逐对至多 $1/(4n)$ | .8475 | 本地 joint_slack 的待审下界 |
| 逐对至多 $1/(4n)$ | $(2+\sqrt2)/4\approx.853553$ | 对称标签构造达到的渐近值 |
| 同一逐对预算且最大单部冲突概率趋零 | $64/(27\mathrm e)\approx.872011$ | Theorem 7.2 的尖锐换算 |

### 2.2 软冲突已有相同的二阶系数

[Sinity，Soft conflicts，v2，Theorems 1.1–1.2、Lemma 3.1](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/soft-conflicts.tex#L181-L274) 令每次冲突留下因子 $1-u$，在逐值负载至多 $1/2$、$u\le1/220$ 时证明环形构造最优。代入 $u=2c$，每部对数展开的头两项与本地二阶稿相同。先展开对数、再用缺损量控制近等号结构的技术路线也有先例。

两种小参数需要区分。硬禁配允许一次命中使权重为零，原文的弱相互作用范围不包含 $u=1$。其环的相邻对软冲突质量为 $u/4=c/2$。若另外强制每对质量至多 $c/n$，[本轮比较](SOFT.md) 从原文 Theorem 1.2 得出，在 $0<c\le1/440$ 时每部对数至少为
$$
\log h(c)+\frac{c^2}{8}(1-440c)(1-2/n).
$$
所以最直接的逐对独立随机化在二阶上有严格差距。这也说明仅根据相同的系数判定优先权会产生误判。

### 2.3 平均负载、逐值负载与逐对预算

[Sinity，Avoiding conflicts up to load one half，v7，§2](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/local-lemma.tex#L231-L283) Proposition 2′ 明确给出每部平均总负载至多 $s\le1/4$ 时的有限规模下界
$$
 Z^{1/n}\ge e^{(b-1)/2}/b,\qquad b=2/(1+\sqrt{1-4s}).
$$
该式等于前轮从匹配多项式得到的渐近函数 $B(s)$。代换 $v=2/(1+\sqrt{1-4sx})$，则 $sx=(v-1)/v^2$。对 $-\int_0^1\log v\,dx$ 分部积分得 $-\log b+(b-1)/2$。这次找到的是直接写明公式的公开来源，且只要求逐部平均。对于逐对 $p_{ij}\le c/n$ 可取 $s=c(1-1/n)$，前提是 $s\le1/4$。不能在固定 $c>1/4$ 时一直如此选取。

逐值总负载至多 $1/2$ 这一假设与本项目互不蕴含。取八部，第一部质量 $1/32$ 的一个值与其余七部的每个值冲突，各对均不超过 $1/32$，但该值负载为 7。反向例为仅一对等权二元部禁止同色，逐值负载至多 $1/2$，该对质量却是 $1/2$。只知逐部平均负载至多 $1/4$ 也不够推出逐对上限，只需将 $1/4$ 全压在一对上。

[Theorem 9 与 §9 问题 2](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/local-lemma.tex#L495-L512) 讨论每个值至多冲突一部的情形及去掉限制的猜想。前轮标签稿只限制标签侧，普通值能与各部冲突。[本轮独立推导](TARGETS.md) 说明若每部按全部取值平均涉及的部数至多 $D=o(\sqrt n)$，$D$ 为正整数，则固定 $0<c<1$ 时逐对预算下 $\inf\log Z=-D\sqrt{cn}/2+O_c(D^2)$。这一类的极小底数趋于 1。

### 2.4 删除、恢复与单冲突着色

- [Sinity，Two inequalities，v2，§1](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/two-inequalities.tex#L188-L217) 每部总质量 2，冲突邻集质量至多 1。归一化后其两条一般猜想为 $\sum_i Z/Z_{-i}\ge1$、$\sum_i1/Z_{-i}\le2^{n-1}$。我们用的是 $\sum_i Z_{-i}/Z\le2n$。原文 §7 还报告了对另一条上界的 1002 部反例，涉及的预算和尺度不同。引言需要承认删一部计数比较已有近邻。
- [Clear rows，v6，§4](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/clear-rows.tex#L450-L468) 讨论无冲突部数的阶乘矩。[sparklesviii23 的匹配判据](https://github.com/sparklesviii23/solved-conjectures/blob/895c078e577913b217af8c837df5558ccec2cfe1/results/combinatorics/tang-zhao-2026-question-after-corollary-6-2-independent-transversals/paper.tex#L32-L60) 要求双向数值证书。其可行范围在完全图同一预算下可精确算出，见下节。
- [science-prince 的分量容量](https://github.com/science-prince/ai-math-research-2026/blob/6205171fb4676ba06c3af36eb9deeef06a8a486c/research/independent-transversals/2026-12-21-component-capacity/PROOF.md)、[二部簇占用](https://github.com/science-prince/ai-math-research-2026/blob/6205171fb4676ba06c3af36eb9deeef06a8a486c/research/independent-transversals/2026-12-21-cluster-occupancy/PROOF.md) 和随机顺序笔记处理额外结构下的计数。分量容量法要求每个分量的跨部质量和至多 1，在 $n$ 部仅 $n-1$ 个分量且无孤立点时，总质量 $n$ 立即排除该假设。[Pjotr5](https://github.com/Pjotr5/IndependentTransversals/tree/205372fe2b4b17ec77ef3f4629c43686223c1028) 的重点是重构连通性。
- [Chia Chuan Hsu，K₆、K₇、K₈](https://github.com/easyvibecoding/math/blob/d35307e732a7ced918dfcac9d913a93fef420519/research/single-conflict-complete-graphs/paper.tex#L122-L166) 提供 $K_8$ 每对一个禁配的三色无解表。本次独立逐点枚举全部 $3^8=6561$ 种赋值，零个通过，最少一次、最多十二次冲突，所有表项与全局颜色列表相符 [verified]。其 $1/9$ 大于 Nagy 递推的 $u_8\approx.08387456$，没有改善加权临界。没有复核 $K_7$ 的 LRAT 证书。

### 2.5 一份 GitHub 判据在均匀输入上的精确边界

本轮比较 [proved]。使用上段 sparklesviii23 稿第一个定理的充分条件，把部数改记为 $n\ge3$。该稿归一化按半个部大小的平方，所以均匀概率 $c/n$ 对应 $p^{\rm paper}=4c/n$。令 $s_i=\sum_{j\ne i}a_{ij}\le2$，约束为
$$
 0\le a_{ij}\le1,\qquad 4c/n\le a_{ij}(2-s_j+a_{ji}).
$$
若 $c>0$，所有右侧因子为正。固定 $j$，对分母用调和平均界，
$$
 \sum_{i\ne j}a_{ij}\ge
 \frac{4c}{n}\frac{(n-1)^2}{2(n-1)-(n-2)s_j}.
$$
再对 $j$ 平均，写 $s$ 为 $s_j$ 的均值，用相同不等式得到
$$
 \frac{4c}{n}(n-1)^2\le s[2(n-1)-(n-2)s]\le\frac{(n-1)^2}{n-2}.
$$
故 $c\le n/[4(n-2)]$。反向令全部 $a_{ij}=1/(n-2)$ 可取等，亦覆盖更小输入。这个判据的均匀边界正是 Csikvári–Nagy 推论 4.5 的通用度界，在该范围作为计数工具仍有价值。上限仅限该证书的可行性。

## 3. 版本和可靠性

[GitHub 主项目](https://github.com/Sinity/independent-transversals/tree/dfcb3922e895d14023f0d95d94cae75f10e75522) 固定于 2026-12-24 14:46:55 UTC 的提交。各稿独立编号。以下记录按定理名与实际声明区分。

| 材料 | 可以确认的内容 | 证据边界 |
|---|---|---|
| [Hexagon 2612.06371v4](https://hexagonmath.org/2612.06371v4) 与 [Palomar 登记](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000039&version=1) | 旧仓库提交 27463c3，登记时间 2026-12-24 02:29:32 UTC。公开机器核查记录含 Main.local_lemma，概率下界 $40^{-n}$ | [登记原件](https://data.palomar-registry.org/entries/PALOMAR-2026-12-24-000039-v1.json)列出 con-ron、NanoDa。review 为 neutral，列有模型审查者。没有覆盖下两行的全部结果 |
| [Diderot v7](https://projectdiderot.com/papers/a4c50544-976c-4ceb-b4eb-2057cb909561) 与 [CheckTwenty](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/lean-local-lemma/CheckTwenty.lean#L22-L31) | 站点列 v1 于 12 月 23 日、v7 于 24 日。v7 论文写 $18^{-n}$，Lean 定理入口写 $20^{-n}$ | 18 依赖附录书面证明与计算，命题 2′ 和定理 9 也仅按书面结果引用。未本地重跑 |
| [Theorem 7.2 的 AverageDegree.lean](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/AverageDegree.lean#L23-L54) 与 [软冲突 Check.lean](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/lean-soft-conflicts/Check.lean#L81-L141) | 读取数学陈述和 Lean 证明入口。主项目两个快照 2c0cd80 与 dfcb392 的 AverageDegree 路径及 Challenge.lean 的 blob 编号相同 | 主项目 README 报告 Palomar 检查和 NanoDa 超时。按仓库及作者查登记未找到对应独立正式条目，不把另一仓库的 40 版本登记移来使用。软冲突 README 声明两主定理未送独立检查器。均未本地构建 |
| [Left to Solve](https://lefttosolve.com/p/independent-transversals-count-at-twice-maximum-degree) | 目标是每部大小 $2d$、最大度 $d$ 时至少 $2d^n$ 个横截集。页面列为开放 | BeiningWu 等笔记的具体归属来自 Sinity 引文，未取得全部笔记原文 |

Hexagon 明示不做同行评议。Diderot 页面在本次观察时未给 v7 挂证明证书。Git 提交时间、站点发布日期、机器检查时间分别记录。未证明任何仓库的首次公开时间。镜像、迁移及同一预印本的多平台副本不视为独立发现。

## 4. 回到算术问题

- [the-omega-institute 的单冲突着色说明](https://github.com/the-omega-institute/trureturing/blob/5a96f2fe919a965602b3a3951b030ba78adc8554/Library/Combinatorics/dvorak2020singleconflict.md) 已把素数视为顶点、剩余值视为颜色，多条平行边表达多个禁配。另见[四顶点块报告](https://github.com/the-omega-institute/trureturing-experiments/blob/6f33d2bfc1079e8568cdc341bb7e10f05384b916/docs/reports/erdos7-odd-covering/problem-details/06c-four-vertex-blocks-and-cycle-breaking-vertices.md#L535-L542)对密度 Turán 的引述。本文献联系应注明。这些段落未给出前轮完全多重图高重数归一化的精确极限。
- [Zhao–Bi，Modulus-Use and Covering Multiplicity](https://github.com/Naszt/covering-system-papers/blob/9f5e29d04e919263c74688978a246a55e7830dce/papers/modulus-multiplicity-duality/modulus-multiplicity-duality.tex#L36-L76) 固定分支谱，让每个模数可用次数 $s\to\infty$，最大化每点保证重数。整数谱给 $e^\gamma s\log s$。我们的 rough coverings 让允许素数的下限变化，要求每点至少一次。没有对变动谱的一致误差，不能直接反演。该仓库的日期声明也与公开时间分开处理。
- [Stroud 的平方自由仓库](https://github.com/Stroudmj00/squarefree-odd-coverings/tree/1d6c9ddbc178ff1227cd3673176cd90be6201fad) 仍是前次审查版本。只有一个指定素数模数可重复，$\tau_7=6$ 不给本项目的 $r^*_\infty(7)$。按本地归约直接对应的是 $\tau_5$。其[另一稿](https://github.com/Stroudmj00/odd-coverings-315/tree/0a3bd3f4ae4ac763736a8e957d0ec86a9846e66b) 声称互异奇模数的最小公倍数必被 315 整除，作者报告 7 个原生求值，未在本轮重跑。
- [Tessera 的五素数族](https://github.com/Tessera868/five-prime-odd-covering-deficits/tree/34ddd9c3ea35f5f8e5e3b11efe5a2eafacec0945) 处理 $3p_1p_2p_3p_4$ 且 $p_i\ge17$，每个非单位因子一个类。[mikianaa](https://github.com/mikianaa/dcs-extremal-conjecture/tree/9541c801996adf153b5bbc131972af3627bf1797) 处理不交划分并明确标注未完成。这些对象与一般重叠覆盖的四次上限不同。
- 公开声明也需核对。[Svyable 的 Main.lean](https://github.com/Svyable/erdos7/blob/65267d00aafc95aafc36180aff540452db94171d/Erdos7/Main.lean#L12-L16) 调用 [probabilistic_contradiction](https://github.com/Svyable/erdos7/blob/65267d00aafc95aafc36180aff540452db94171d/Erdos7/Glue/ProbabilisticArgument.lean#L13-L19)，证明以 sorry 结束。另一个 Statement.lean 也留空。这里查的是主证明实际依赖路径，与单独列出待证命题的 Challenge 文件有区别。该仓库不能当作完成证明。以上材料未决定 $r^*_\infty(7)$ 或官方 Erdős–Selfridge 问题。

## 5. 可复核范围与下一步

GitHub 30 组仓库查询、24 组代码查询、11 组 issues/PR 查询和 9 组提交查询，共 74 组。只取每组第一页至多 100 项。第一次被限流的查询经过等待和降速后重查。cm08 返回不完整标志，8 组命中总数超过一页。检索有分词误命中、索引覆盖和更新延迟，未穷尽 fork、历史版本、纯 PDF 或未索引讨论。旧大仓库的搜索结果不收入交付索引，没有进入该仓库工作。另查 Hexagon 10 组、Palomar 10 组及指定登记、Diderot 首页当时显示的 50 条和具体论文页、Left to Solve 题面。没有上传未公开稿件或用内部常数查询。

[查询记录](QUERIES.tsv)、[命中链接](HITS.tsv)、[52 个固定版本文件](SOURCES.tsv)、[其他站点](SITES.tsv)。52 个文件来自 15 个项目，涵盖 TeX、Lean、研究笔记及 README。取得后对照 Git blob 编号，并另存 SHA-256。阅读深度不同，未把命中数或文件数当成审完的论文数。未执行外部仓库的脚本。

[独立有限检查](check.py) 仅使用 Python 3.10+ 标准库，见 [输出](check.txt)。包括 Hsu 实例、155 个软矩阵、两个计数常数的有理包络、99 个同色禁配计数、分组构造的小例、2040 个三点表和 3 至 2048 部的均匀证书等式。有限部分 [verified]，不替代外部定理或无限证明。仓库历史检查点输出 CHECKPOINT VERIFICATION: PASS。目录中原始快照和大日志只保留在本地。轻量包使用以下两条命令核查。

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B check.py
~~~

建议下一轮先核 Theorem 7.2 的证明依赖及 DIFFUSE 的例外处理，再尝试按强阻挡方向分割冲突。具体要证明的是，若保留具有多个强目标的值或同时承担两种角色的值，能否在对数计数上获得足以压过删边代价的正增益。若能无显著损失归入已有标签子类，才有机会得到一般系统在 $c=1/4$ 的精确极限。
