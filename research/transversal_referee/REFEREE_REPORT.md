# 独立审稿总报告

审查日期：2026-12-24。审查性质：独立数学正确性、反例搜索、计算复核、
公开文献查新、原创性与发表价值评估。作者原稿、检查脚本、自审结论均
只作为被审对象，不作为正确性证据。

## 0. 被审版本和交付范围

核心文件及 SHA-256：

| 文件 | SHA-256 |
|---|---|
| `.work/route_assessment/TRANSVERSAL.md` | `eb055aa4fd14eab2cfd3ddac736218ad156172ed180eea937a7faeb16fd9d980` |
| `.work/second_order_revision1/two_sided.tex` | `79beabf57fb6ab8f08f5a4e61c24dceb9c2b483956d10f8d3a432fd3129b1443` |
| `.work/route_assessment/RATIO_LIMIT.md` | `bd96621896ce4c0326f241d49aed6e65e04b789d716cb78491c7b5dcd583722f` |
| `.work/theorem_d_revision1/rough_coverings.tex` | `b4055a9954a3672022a9795efed1238b81f4b7f08dc4dcb6d75d44f111b10725` |

辅助检查程序的哈希在 `logs/INPUT_SHA256.txt`。研究包
`second_order_revision1.zip` 的 SHA-256 经核对为
`811e8ac9ce233ace08e0bc156e79a9035bf876d6cf4c1fca32ab0eeb49764f91`，
与任务指定一致。仓库 remote 为
`https://github.com/gwr0-0/squarefree-covering-multiplicity.git`；
仓库检查点 `verify_core.py` 正常退出并打印
`CHECKPOINT VERIFICATION: PASS`。该检查点仅覆盖既有历史成果，本报告
未把它当作本次新定理的证明。

所有新增交付仅在 `.work/transversal_referee/`；未修改作者稿、历史
审稿或仓库状态，未 commit/push/publish。

## 1. 数学裁定摘要

**主定理成立。** 对任意 \(n\ge60000\)、任意有限 (非均匀) 概率空间和
任意对称二部禁配关系，只要每对禁配质量不超过
\[
 \delta=\frac{13}{50n},
\]
就存在独立横截集。等价地
\[
 d_{\rm crit}(K_n)\le1-\frac{13}{50n}.
\]
未发现反例或 A/B 类证明错误。需要 D 类修订：明确定义
\(L_{i\to j}\dot\cup L_{j\to i}^{\mathsf T}=E_{ij}\)，以及写清
\(\mathcal E\) 的权重是 \(w_i/n\)、正向反向都借 \(w_iw_j\le w_i\)
才不超支。

**一般双向删除引理成立。** `two_sided.tex` Appendix A Lemma 4
在所列有限加权盒、good \(S\)、\(a_z\ge1\)、逐点预算及换测度假设下
严格成立；两次出现的 \(E\) 分别来自方向选择与截断，不是重复计费。
直接缩放归约至多给 \(c\le1/4\)，不能直接推出 \(13/50n\)。

**固定延拓比障碍成立。** `RATIO_LIMIT.md` 在上述量词下证明
\(a_u\le x_u+z_d+o(1)\)，且若 \(a_p=1\) 则只能支持
\(d\le\log2\)。它只是固定、位置无关统一延拓比归纳的方法障碍，
不是 \(d_{\rm crit}\) 或真实覆盖常数的上界。

## 2. 第一轮独立审查及撤回/更正

第一阶段只阅读 `TRANSVERSAL.md`，未看作者 `check.py`、`check.txt`
或任何会话评价。最先重建的是最小失败集、边际密度、损失恒等式和
方向计费；随后尚未凭作者自审确认任何一般结论。

第一轮曾把 \(\mathcal E\) 的 \(D\) 项误写成带权 \(w_iw_j\)。后续回到
定义发现恒等式中是 \(w_i(U_{ij}+D_{ij})/n\)，正向/反向项另带
\(w_j\)。正确解释是 \(w_iw_j\le w_i\)，故该误读**已撤回**，不构成
对原稿的误报，也不改变主定理通过。`FIRST_ROUND.md` 保留第一轮原文
并追加更正。另一项“\(L\) 记号可能歧义”保留为 D 类，不是数学反例。

## 3. 独立计算与反例搜索

独立脚本全部在 `independent_checks/`，使用标准库有理数/根式精确比较。
没有导入作者实现。详细见 `COMPUTATIONAL_AUDIT.md` 与
`COUNTEREXAMPLES.md`。

- 三部每部二元：全部 \(4096\) 张禁配图 × \(4\) 组概率权重
  （均匀、两种非均匀、极端非均匀），共 \(16384\) 个图–权重组；
  其中 \(611\) 组满足题设 \(\delta\le c/3\) 并在固定 \(c/3\) 重查；
  完整 good 评估 \(1646+611\)，全部通过。
- 四部随机稀疏系统 \(720\) 个，其中 good \(421\) 个；全部通过。
- 合计数 \(2679\) 次 good 核心检查、\(241524\) 个精确断言；无违规。
  核心非平凡最小边距约 \(0.0002555935>0\)。
- 加权盒 Lemma 4：生成 \(706\) 个候选，\(640\) 个满足前提；
  其中 \(553\) 个含高元盒，\(155\) 个有 \(G\) 外坐标，\(555\) 个非零重叠，
  \(411\) 个非平凡换测度，\(23\) 个 \(H_0>0\)；\(61887\) 个断言全过。
- 精确数值：\(n=60000\) 的 gap 为
  \[
   \frac{1262963278561}{2252236818000000}>0;
  \]
  其平方减 \(c^3/n\) 为
  \[
   \frac{109151203856560885240321}
   {5072570684354765124000000000000}>0.
  \]
  精确二分表明同一末段从 \(n=55912\) 起已成立；60000 是安全阈值。

作者检查确已正常运行，哈希清单全通过，输出与文本一致；但作者
Appendix 检查只覆盖一个 3 坐标计数系统、8 个平局定向与 64 个
2×3 关系，`deletion_checks.py` 只有等权计数测度。因此不能把其
通过数量写成一般加权引理已证；本报告的通过来自独立推导与独立测试。

## 4. 公开文献与优先权

公开证据见 `LITERATURE_AND_PRIORITY.md`：

1. Nagy 2011（EJC 18, #P46）给一般界与完全图递归构造。令
   \(r_n=1-d_n\)，递归 \(r_n=r_{n-1}(1-r_n)^2\) 有
   \(r_n\sim1/(2n)\)，因此公开已有
   \[
    d_{\rm crit}(K_n)\ge1-\frac1{2n}+O(n^{-2}).
   \]
2. Csikvári–Nagy 2012（arXiv:1407.7873）Corollary 4.5 用匹配多项式
   \[
    d_{\rm crit}(H)\le1-\frac1{t(H)^2}<1-\frac1{4(\Delta-1)}.
   \]
   对 \(K_n\) 有 \(t(K_n)\sim2\sqrt n\)，故此前公开最优下界
   \[
    d_{\rm crit}(K_n)\le1-\frac1{4n}+o(n^{-1}).
   \]
3. 两项合并，不计本稿时公开知识为
   \[
    \frac14+o(1)\le\liminf C_n\le\limsup C_n\le\frac12+o(1),
    \qquad C_n=n(1-d_{\rm crit}(K_n)).
   \]
4. Wang 2026-12-14 预印本
   [2612.23464](https://arxiv.org/abs/2612.23464) Theorem 1 证明
   \(d_{\rm crit}(K_{m,n})=1-1/(m+n-1)\)，Theorem 2 否定一般 Uniform
   Star Decomposition Conjecture。目标图和范围不同，不能直接给
   \(K_n\) 的 \(0.26/n\)，也不影响本稿谱分解猜想讨论之外的完全图。
5. Wanless–Wood 的 \(t/4\) average block degree、Glock–Sudakov 的
   渐近平均度、Groenland 等的 \((1/4+\varepsilon)t\) 紧性反例均只控
   总平均/最大度；它们不能直接替代“每对部统一密度”。Groenland
   反例未证明满足本稿逐对界，也不说明本稿错误。
6. variable LLL 可以好于抽象 Shearer，但现有一般定理没有给出
   此 \(13/50\) 的统一 pairwise 常数。

截至检索日未找到公开先例证明超过 \(0.25/n\) 或达到 \(0.26/n\)。
因此本稿的主定理很可能是公开前沿上的新推进；不把“未找到”写成
绝对首次或永久优先权。

## 5. 研究价值与发表建议

该问题本身是国际公认的 density Turán/independent transversal 问题；
此前 \(1/4\) 来自抽象依赖图上的 Shearer 最优界，本次首次可核查地
越过它，机制价值大于 \(0.01\) 的数值增量。不过同一证明的一参数
渐近上限仅约 \(0.26031\)（数值诊断），离 Nagy 构造决定的
\(1/2\) 上界仍远；不应夸大。

建议：

- 若只保留一个独立主定理，保留 `TRANSVERSAL.md` 的
  \(13/(50n)\) 定理。
- 数学正确性建议：**Accept（需 D 类文字修订）**。
- 以当前三份材料打包投组合数学期刊：**Major revision**。
  修订主因是定位、定义和计费说明；不是 Reject，也不是要求补做
  大型计算。
- 目标层次：CPC、JGT、EJC 是现实且有价值的首选；若重写清晰并突出
  首次越过 \(1/4\) 屏障的机制，可尝试 JCTA。是否达到顶刊取决于
  novelty 评估和能否把结果定位为独立完整论文。
- Lemma 4 可作方法附录或单独小文；`RATIO_LIMIT` 更适合作为
  算术覆盖论文中的方法限制，不宜与密度 Turán 主定理混合宣称。

## 6. 最终必须回答的十个问题

### 1. \(n\ge60000\) 的 \(0.26/n\) 定理是否严格成立？

**是。** [proved]；在补全有向 \(L_{i\to j}\) 记号后，全部一般 \(n\)
推导成立。独立精确检查也支持。

### 2. 核心不等式 \(M-A+aB\le\mathcal E+c\sqrt{c/n}\) 是否有隐藏错误？

**没有。** 关键点：(i) \(D_{ij}\) 的两个用途在
\(L_{i\to j}\) 与 \(L_{j\to i}^{\mathsf T}\) 上不交；(ii) 额外权重
\(w_iw_j\le w_i\)；(iii) \(O_i\) 只在正向截断出现；(iv) 小区间
方向正确；(v) carry 的 \(\binom n2/(na)\) 系数正确；(vi) 正反向
都用同一个 \(P_{S-i}\) 边际定义。第一轮关于权重的误解已撤回。

### 3. 一般双向删除引理是否严格成立？

**是。** [proved] 在明示的 good \(S\)、\(a_z\ge1\)、逐点预算和
两个假设下。高维盒通过 \(O_z\) 进入，overlap 没有漏掉；两个 \(E\)
是两次不同损失。只是不能直接推出 0.26。

### 4. 固定延拓比的 \(d\le\log2\) 方法障碍是否严格成立？

**是。** [proved] 对固定 \(d\in(0,1)\)、固定核心区间 \(C\)，
先 \(p\to\infty\)；障碍是固定统一延拓比归纳，不是实际极值限制。

### 5. 当前完全图 Density Turán 问题的真实国际前沿是什么？

不计本稿：\(1/4+o(1)\le C_n\le1/2+O(1/n)\)，即
\(1-1/(2n)+O(n^{-2})\le d_{\rm crit}(K_n)\le
1-1/(4n)+o(n^{-1})\)。计入本稿后下界提高到
\(C_n\ge13/50\)（\(n\ge60000\)），区间
\([0.26,0.5+O(1/n)]\)。本次未检索到公开的 \(0.26\) 或更高结果。

### 6. \(0.26/n\) 是否超越已公开最佳结果？

**是（相对于本次全面检索所见的公开文献）。** 它越过经典
\(1/4\)，但不应声称绝对世界首次；Wang 2026 的突破是不同目标
\(K_{m,n}\)，不能混淆。

### 7. 最具原创性的部分是什么？

把删除一个坐标后的条件分布、恢复丢失坐标的换测度、逐边方向选择、
正向/反向互补 \(D\) 预算和实际重叠 \(O_i\) 放进同一个有限精确损失
恒等式，并以 \(x^2/(x+a)\) 标量收尾；它从原本 Shearer 最优的
\(1/4\) 机制之外真实抽出额外信息。一般加权盒引理与延拓比负结果
是独立技术贡献，但不是同一主定理的必要部分。

### 8. 只能保留一个独立论文主定理时保留什么？

保留 `TRANSVERSAL.md`：对 \(n\ge60000\)、每对禁配质量
\(\le13/(50n)\) 的完全图独立横截定理。它自足、范围最强、与公开
前沿直接对话。

### 9. 正式期刊审稿建议？

MSC 分类 05C35, 05C42, 05C69 (maybe 05D40). 

- **Correctness:** Accept（需 D 类文字修订）。
- **Publication:** Major revision as currently bundled; after splitting
  and rewriting main theorem, recommend acceptance at a strong specialist
  journal (CPC/EJC/JGT; JCTA if novelty valued highly). Not Reject.

### 10. 下一步最有价值的目标？能否看到通向 \(1/2\) 的可信路线？

短期先把机制写成清晰自足论文，并研究多坐标删除/二阶恢复能否突破
单坐标并集界的 0.26031 天花板。长期目标是 Nagy 递归构造的匹配下界
\(C_n\to1/2\)。目前没有已成形可信路线；通向 \(1/2\) 需要本质新的
全局结构/高阶换测度，单纯优化 \(a,c\) 或 Cauchy 远不够。

## 7. 可直接复制回原研究会话的中文审稿摘要

> 被审版本：`TRANSVERSAL.md` SHA-256 `eb055aa4fd14eab2cfd3ddac736218ad156172ed180eea937a7faeb16fd9d980`；`two_sided.tex` SHA-256 `79beabf57fb6ab8f08f5a4e61c24dceb9c2b483956d10f8d3a432fd3129b1443`；`RATIO_LIMIT.md` SHA-256 `bd96621896ce4c0326f241d49aed6e65e04b789d716cb78491c7b5dcd583722f`。独立数学裁定：主定理对 \(n\ge60000\)、\(\delta=13/(50n)\) 严格成立；核心不等式未发现重复计费，关键是按有向集合 \(L_{i\to j}\dot\cup L_{j\to i}^{\mathsf T}=E_{ij}\) 分割，且 \(\mathcal E\) 的权重是 \(w_i/n\)、正反向另带 \(w_iw_j\le w_i\)。一般加权盒双向删除引理在 good \(S\)、\(a_z\ge1\)、逐点预算和换测度假设下成立，但不能直接给 0.26（直接缩放至多恢复 1/4）。固定延拓比障碍 \(a_u\le x_u+z_d+o(1)\)、固定 \(a_p=1\Rightarrow d\le\log2\) 成立，但只限制固定统一的归纳目标，不是实际极值上界。最主要的问题是表述/自足性与材料混合（D/E 类），非致命数学错误；需明确定义方向符号、权重计费，并把三份独立结果分开。公开前沿（不计本稿）：\(1/4+o(1)\le C_n\le1/2+O(1/n)\)，下界来自 Csikvári–Nagy 匹配多项式，上界来自 Nagy 2011 构造；Wang 2026 只解 \(K_{m,n}\) 并反驳一般星分解，不直接给 \(K_n\)。截至检索日未发现公开的 \(>1/4\) 或 \(0.26/n\) 先例，但不作绝对首次声明。精确常数：\(n=60000\) 的 gap \(=1262963278561/2252236818000000>0\)，平方减 \(c^3/n\) 的精确分数严格为正；同一末段实际从 \(n=55912\) 起成立，60000 非必要临界。同机制参数上限约 \(0.26031\) [numerical]，固定 \(a=1/2\) 为 \((\sqrt{10}+1)/16\approx0.260142\)，故不能靠调参接近 1/2。独立计算：三部 \(4096\) 图×4 权重组全穷举，720 个四部随机系统，\(2679\) 次 good 核心检查、\(241524\) 断言全过；Lemma 4 有 \(640\) 个完整有理权重实例（\(553\) 高元盒、\(155\) 个 \(G\) 外坐标、\(555\) 非零重叠、\(23\) 个 \(H_0>0\)）、\(61887\) 断言全过。发表判断：主定理是首次越过 Shearer/匹配多项式 1/4 屏障的实质机制推进，值得独立发表；仅保留一个结果应保留 0.26 定理。数学正确性建议 Accept（D 类修订）；当前混合稿建议 Major revision，修订后适合 CPC/EJC/JGT，若重写突出机制可试 JCTA。后续关键不是微调常数，而是多坐标删除/二阶恢复或全局稳定性；目前没有通向 1/2 的可信定型路线。交付目录：`.work/transversal_referee/`。

## 8. 文件索引

- `FIRST_ROUND.md`（含后续更正）
- `TRANSVERSAL_PROOF_AUDIT.md`
- `WEIGHTED_DELETION_AUDIT.md`
- `RATIO_LIMIT_AUDIT.md`
- `COUNTEREXAMPLES.md`
- `COMPUTATIONAL_AUDIT.md`
- `LITERATURE_AND_PRIORITY.md`
- `PUBLICATION_ASSESSMENT.md`
- `CORRECTIONS.md`
- `FUTURE_DIRECTIONS.md`
- `independent_checks/`, `logs/`, `SHA256SUMS`
