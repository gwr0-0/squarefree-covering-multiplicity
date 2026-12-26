# 公开文献、版本与原创性报告

检索日期：2026-12-26（Asia/Shanghai；首次下载时间 2026-12-25T19:02:32Z）。仅使用公开题名、作者、通用数学词和公开仓库/DOI；没有上传本稿、审稿记录或私有数据。检索文件、PDF、文本抽取和元数据保存在本目录 `literature/`。所有“未搜到”只记 `[searched]`，绝对优先权为 `[open]`。

## 1. 实际检索范围

- 网页检索：题名全称、题名片段、`independent transversals` + `pairwise`, `density`, `counting`, `probability`, `stability`, `forbidden pairs`, `pair density`；另检索作者、arXiv、Hexagon、GitHub、Lean。结果未指向与本稿同题或同假设的公开稿。
- arXiv API：保存了全词 `independent transversals`、精确标题 `ti:"independent transversal"`、`all:"independent transversal" AND all:counting`、`all:"independent transversal" AND all:density` 四组查询的 XML（`arxiv_search_independent_transversal.xml`, `arxiv_exact.xml`, `arxiv_count.xml`, `arxiv_density.xml`）。逐一看题名/摘要，相关文献均属最大度、平均度、部分横截集、超图或重构问题，未发现同一定理。
- 已发表论文核对到 DOI/期刊信息：
  - P. Csikvári, Z. L. Nagy, *The density Turán problem*, Combin. Probab. Comput. 21 (2012), 531–553, DOI [10.1017/S0963548312000016](https://doi.org/10.1017/S0963548312000016), arXiv:1407.7873。下载并读了 Theorem 4.4 及其概率/独立集多项式证明。
  - Z. L. Nagy, *A multipartite version of the Turán problem — density conditions and eigenvalues*, Electron. J. Combin. 18 (2011), P46, [10.37236/533](https://doi.org/10.37236/533)。
  - J. Ruotolo, K. Wang, F. Wei, *An asymptotically sharp bound on the maximum number of independent transversals*, Electron. J. Combin. 31 (2024), P1.68, [10.37236/11670](https://doi.org/10.37236/11670), arXiv:2211.06722。读了 Theorem 1.2：给的是固定各对密度下最大数的渐近上界，方向与本稿相反。
  - P. Haxell, R. Wdowinski, *Degree criteria and stability for independent transversals*, J. Graph Theory 106 (2024), 352–371, [10.1002/jgt.23085](https://doi.org/10.1002/jgt.23085), arXiv:2305.10595。读到 Theorem 11：在 \(t\)-thick 分区、最大度接近 \(t/2\) 且无独立横截集时给稳定性，不是本稿有正概率的 near-minimizer。
  - Y. Tang, Y. Zhao, *Number of independent transversals in multipartite graphs*, Forum Math. Sigma 14 (2026), e157, [10.1017/fms.2026.10314](https://doi.org/10.1017/fms.2026.10314), arXiv:2504.03950。读到 Theorem 1.3/1.4 的最大度条件；不控制平均逐对预算。
- P. Haxell, A. Mittal, Y. Zhao, *Partial independent transversals in multipartite graphs*, arXiv:2506.09515 (2025)；W. Cames van Batenburg, P. Haxell, R. J. Kang, R. Wdowinski, *Supersaturation and reconfiguration diameter of independent transversals*, arXiv:2611.21966 (2026)；二者都从最大度或部分横截集/重构条件出发，未给本稿的逐对概率模型或三次幂稳定界。
- 方法/先例：A. D. Scott, A. D. Sokal, *The repulsive lattice gas, the independent-set polynomial, and the Lovász local lemma*, arXiv:cond-mat/0309352；D. G. Harris, A. Srinivasan, arXiv:1507.02674；D. Kempe, J. Kleinberg, É. Tardos, *Maximizing the spread of influence through a social network*, Theory Comput. 11 (2015), 105–147（核对 Eq. (3.2)、Lemma 3.1 的阈值条件化）；M. Marty, arXiv:2608.27145v2（核对 Theorem 5.1，\(k<n\)）；X. S. Cai, L. Devroye, arXiv:1504.06238（核对 Lemma A3）；R. A. Moser, G. Tardos, arXiv:0903.0544。它们是工具先例，不推出主结论。
- GitHub：用 `git ls-remote` 查 `https://github.com/Sinity/independent-transversals`，2026-12-25 HEAD 为 `e0293ecb3cdf349ad3c6f614046cae1e17b45f4e`；`paper/` 下没有本稿；树中没有 `strong`/`blocker` 或本稿题名的文件。浅层对象中读取了该 commit 的 README、Lean 目录计数以及论文链接所钉住的 `dfcb3922e895d14023f0d95d94cae75f10e75522`。后者是论文 `\sinpaper` 的公开源提交；HEAD 比它新。
- Lean：公开仓库确实有 `lean-local-lemma`, `lean-clear-sets`, `lean-two-inequalities`, `lean-soft-conflicts`, `lean-union` 等目录（分别 35/272/47/25/165 个树对象）；本机 `lake`/`lean` 不存在，未重放构建，不能把 README 的“已验证”写成我自己的重放结果。未找到本稿任何 Lean 形式化。
- Hexagon：访问了 [2612.06371v4](https://hexagonmath.org/2612.06371v4)（页面 URL 版次 4，正文 Version 7）、[2612.06839v2](https://hexagonmath.org/2612.06839v2)（URL 2，正文 Version 6）、[2612.05701v8](https://hexagonmath.org/2612.05701v8)（URL 8，正文 Version 13）、[2612.06847v2](https://hexagonmath.org/2612.06847v2)（正文 Version 2）、[2612.07419v1](https://hexagonmath.org/2612.07419v1)（URL 1，正文 Version 2）。下载了这五篇和未引用的 union paper `2612.06339v2` 的 PDF，文本抽取在 `literature/*.txt`。页面都声明 AI 生成、未有人类数学审阅；因此只能作为公开预印本 `[searched]`，不是同行评议定理。

## 2. 最接近源的结果与“能否直接推出”

### 2.1 匹配多项式率 \(B(c)\)：弱于 \(h(c)\)

Csikvári–Nagy 2012 的 Theorem 4.4、Scott–Sokal Theorem 4.1 连同邻域并合给
\[
 Z\ge M_n\to B(c)^n,\qquad
 B(c)=r\exp((1/r-1)/2),\quad r=(1+\sqrt{1-4c})/2 .
\]
本稿 Appendix A 的递推、正性判据、积分和严格比较成立。但这只给 \(B(c)\)，而全区间有 \(B(c)<h(c)\)（\(c=1/4\) 时 \(0.8243606<0.8535534\)）。差的不是 \(o(1)\) 因子，而是固定正指数差，不能用它推出 Theorem 1 的精确率，更无 \(d_n^3\) 稳定界。并且原 Scott–Sokal/CN 证明只对存在性/概率下界，不含本稿的任意非均匀权重近极值分类。

### 2.2 Sinity, *Avoiding conflicts up to load one half*, Hexagon 2612.06371v4 / Version 7

该稿 Theorem 1 假设**每个值**的 load \(\le1/2\)，给 \(Z\ge18^{-n}\)（其 PDF 写明 18 为 written proof、20 的那版在 Lean；固定网页正文）。Proposition 2′ 只假设**平均** \(\mathbf E\ell_i(X_i)\le c\)，给 \(B(c)^n\)，其中 \(B\) 正就是上面同一函数（核对 PDF 第 2 页公式和证明）。

- 本稿逐对预算只给平均 load \(\le c\)，不控制逐值 load：取质量 \(\varepsilon=c/n\) 的值 \(x\)，令它与其它所有部的全部值冲突，则每一对的质量 \(\pi_{ij}\le c/n\)，但 \(x\) 的 load 为 \(n-1\)。相反，Sinity 的逐值假设不被满足。因此 Theorem 1 / \(18^{-n}\) 不能直接用。
- 对平均版本，本稿预算确实可推出 \(B(c)^n\)，但 \(B<h\) 且无等号/稳定性结构描述；不能推出本稿的精确极限或 Theorem 2。这个平均负载定理是比本稿弱但最接近的外部基线。

### 2.3 Sinity, *Clear rows*, Hexagon 2612.06839v2 / Version 6

核对 Theorem 1.2：在每个值的 load \(\le1/2\) 下，对 \(n\ge3000m\) 有
\[
\mathbf E\binom{u}{m}\ge2^{-m}\binom{n}{m},
\]
其中 \(u\) 是所选值无冲突的 clear rows 数；Theorem 1.3 以 \(X=\mathbf E u-n/2\) 给删冲突的 stability。这个稿的 Theorem 1.2 的 \(n\ge3000m\) 范围不含 \(m=n-1\)（除极小无意义的数），而 \(m=n-1\) 的一般情形在摘要/正文中明确仍是猜想。其假设是逐值 load，非逐对平均预算。

若关键 \(m=n-1\) 猜想已证，则因每个冲突使至少两行不 clear，
\[
\mathbf E\binom{u}{n-1}=nZ,
\]
从而只给 \(Z\ge2^{1-n}\)；这仍远弱于 \(h(1/4)^n\)，无三次幂稳定界。另外本稿平衡构造里标签对目标部的全部普通值冲突，标签 load 可以 \(=h_n>1/2\)，故意落在 Clear rows 的假设之外。因此该文是最新相邻计数稳定性工作，但不是可直接推出本文的定理。

### 2.4 Sinity, *Independent transversals with soft conflicts*, Hexagon 2612.06847v2

该稿在每 label 度 \(\le d\)、每行 \(2d\) 的图中给软配分
\(\sum_\sigma(1-u)^{e(\sigma)}\) 的环下界，其中 \(s=\sqrt{1-u}\)；在 \(u=2c\) 时出现同一 \(s=\sqrt{1-2c}\) 根式。但：

- 它只覆盖 \(u\le1/220\)（即 \(c\le1/440\)），远小于本稿 \(c\le1/4\)；
- 是逐值度/等行图假设，非任意非均匀逐对预算；
- 更关键，它仍给有冲突配置正权 \((1-u)^{e(\sigma)}\)，硬避让是 \(e=0\) 的单独项，对总配分的下界不控制这一项。不能把根式相同当作推出。

### 2.5 Sinity, *Counting independent transversals at twice the maximum degree*, 2612.05701v8 / Version 13

核对 Theorem 7.2：对等大小无权 \(r\)-部图，行平均度 \(\le d\)，且每 label 在每个**别的部**的邻居数 \(\le\delta d\)（\(\delta=\delta(c,\varepsilon)>0\)，与 \(n,r,d\) 无关），给 \(d\exp(I(c)-\varepsilon)\) 的指数计数。本稿允许任意实权、任意部大小，且预算只控平均 pair mass；即使把平衡构造等原子化，标签对目标部的普通值是完全二分，局部邻居数与平均度之比仍是正常数（约 \(h_n/c\)），不能把 \(\delta\) 取任意小。故不推出本稿。Sinity *Two inequalities* 的两条 inequalities 一般情形仍 open；*union condition* 的相邻结果也不控制本稿模型（且只是不同假设下的计数/存在性）。

### 2.6 反射方向的极值论文与稳定/部分横截集结果

- Ruotolo–Wang–Wei Theorem 1.2 给给定 pair densities 的最大数上界；本稿是全体 systems 的下确界。最大上界不能推最小下界，且该文不控制指数小的子概率事件。
- Tang–Zhao、Cames van Batenburg 等以及 Haxell–Mittal–Zhao 都是最大度、块大小或 partial transversal 条件；逐对预算不控最大度/局部度（可用上述质量 \(c/n\) 且连到所有其它部的稀有值令度/负载大）。Haxell–Wdowinski 的稳定性是“没有 IT/近度阈值”的负结论，不是本稿的 near-minimizer。
- Nagy 2011 与 Csikvári–Nagy 是存在性密度阈值；Tang–Zhao 2026 的平滑度阈值结果不同模型。
- Harris–Srinivasan、Moser–Tardos、Kempe–Kleinberg–Tardos、Marty、Cai–Devroye 提供的是输出熵/重抽见证/阈值转换/闭集多项式等工具先例。它们不推出反向暴露 Lemma 8 的完整“任意值依赖次序 + 固定阈值”界，也不推出本稿的全局 \(d_n^3\) 结构。Marty Theorem 5.1 明确要求边数 \(<\) 顶点数，本稿随机映射每个顶点一条出边，不能直接作为随机非对称平衡矩阵的极值输入。

**结论：** 在本次可查阅的已发表论文、arXiv、Hexagon、GitHub 与 Lean 项目中，没有找到已经给出本稿 Theorem 1–3、Proposition 11 或同假设定量稳定性的公开工作。最强的外部定理（平均负载 \(B(c)\)、匹配多项式、Sinity Clear rows、最大度/平均度计数）都因假设更强/不同或结论严格更弱而不能推出。该结论仅是 `[searched]`；绝对优先权仍 `[open]`。

## 3. 可核实的原创增量与不应当声称首创的部分

**可核实的新增量：**
1. 对任意有限非均匀概率空间、任意逐对质量预算、允许重叠/高度不对称的全体系统，在 \(0<c\le1/4\) 确定 \(\lim F_n(c)=h(c)\)（不限于等权/等行/最大度），并给全类 near-minimizer 刻画。
2. 以原乘积测度下的对称差 \(d_n\) 给出带 \(k_c d_n^3\) 下界和 \(4d_n\) 上界的统一定量稳定定理（\(d_n\to0\iff Z^{1/n}\to h\)），以及 Proposition 11 的 conditional 全范围结构估计；这在检索到的文献中未见。
3. 任意非对称平衡矩阵（不只圆环/对称）在完整 \(0<c<1/2\) 的共同指数率及 \(c_*=2e/(1+e)^2\) 相变；这虽使用闭集多项式的语言，但其一致矩阵率是实质贡献。
4. Theorem 3 在 \(0<c\le1/2\) 对全类给 \(h(c)^n e^{-\varepsilon n}\) 的部分横截集计数（删 \(o(n)\) 整部），包括 \(c=1/2\) 的重标定。

**有先例、不能宣称首创：** \(h(c)\) 根式函数（soft-conflict 环界的小参数版本）、匹配多项式 \(B(c)\)、Moser–Tardos/输出熵式见证、阈值转换、随机映射闭集多项式、二步流和普通恢复归纳。本文的贡献是把这些压到一般逐对硬预算模型的必要结构与定量稳定。

## 4. 版本/日期核对结果

1. 固定稿参考文献以 `\sinpaper` 把内部 PDF 版次与 Hexagon URL 版本分开：例如 load URL `v4` 的 PDF 标题写 Version 7；average URL `v8` 写 Version 13；two URL `v1` 写 Version 2；clear URL `v2` 写 Version 6。核对页面后这些内部版次与 PDF 标题一致。页面“Version 4”是 Hexagon 记录 URL 版号，不是论文内部 Version，不能混写。
2. 论文的源链接钉在 `dfcb3922...`（2026-12-24），而 2026-12-25 的公开 GitHub HEAD 是 `e0293ec...`。因此“固定查阅日期/Pinned commit”要与“当前 GitHub 最新”区分。固定稿的五个 Sinity 参考文献都写“Public manuscript, Version X, 24 December 2026”并显式列 Hexagon URL 版次、访问日 26 December 2026；这是可核查的版本引用，不是把所有版本混成一个日期。
3. `load` 固定 PDF 本身把 Theorem 1 的 \(18^{-n}\) 标为 written proof，并把 \(20^{-n}\) 的那版标为 Lean；较新 GitHub README（25 December）称 \(18^{-n}\) 已形式化。该差别与主稿引用无冲突，但说明不能把不同日期的 Lean 状态混写。Clear rows 的 Theorem 1.2/1.3 在固定 PDF/正文中确有形式化声明；本机没有 Lean 4.37.1，未重放任何 Lean 构建，因而不把局部目录存在写成独立核验。
4. 本稿自足证明范围止于 \(c\le1/4\)，\(c\le c_*\) 的精确极限/稳定性在额外 \(\mathcal R(c)\) 下；\(c_*<c<1/2\) 在 \(\mathcal R(c)\) 下只得 \(\liminf F_n>h\)。不能把条件性 §8 写成无条件结果；也不能把 Theorem3 说成全填横截集存在。

## 5. 检索局限

没有穷尽付费数据库、未索引手稿、所有 GitHub 提交历史或所有 Lean 项目；没有执行 Lean 构建或形式化审稿；没有人类期刊审稿记录。上述阴性结论仅是在 2026-12-26 可公开检索到的结果，绝不升级为“首次”。本报告未将其他项目（如固定素数 \(7\) 的平方自由覆盖问题、Nagy/Buyes–Kang–Ozeki 猜想、官方 Erdős–Selfridge/Erdős #7 问题）混入。
