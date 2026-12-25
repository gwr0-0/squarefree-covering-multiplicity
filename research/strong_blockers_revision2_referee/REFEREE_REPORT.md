> 本文为针对[英文第二稿](../strong_blockers_revision2/README.md)的 AI 辅助审查记录。归档时将本机绝对路径替换为仓库根目录的相对路径。原件 SHA-256 为 `075ab0ae648899dd29d09d9cc769975740f3ffd85afe58f9470dfe5df34bf99b`。关于恢复假设、计算证据和文件范围的说明见[归档说明](README.md)。

# 独立组合数学审稿报告

**稿件：** *Minimum counts and stability for independent transversals under pairwise density bounds*

**版本：** Research draft, Revision 2，固定英文 16 页稿

**审稿范围：** 仅 `.work/strong_blockers_revision2/` 的固定 Revision 2 英文论文及其配套证据；不审 `MAPPING.md` 的双随机矩阵推广，不把别的项目结果回填。

**隔离记录：** `pwd` 为 `.`；`git remote -v` 为 `origin https://github.com/gwr0-0/squarefree-covering-multiplicity.git`；`git rev-parse HEAD` 为 `4c00e7ec2013bb6625a70084f0709b45ed67b85861ad6836386b3ea52ffd0c15`；起始 `git status --short --branch` 为 `## main...origin/main`。ZIP、`transversals.tex`、`output/pdf/transversals.pdf`、`SHA256SUMS` 的 SHA-256 均匹配任务书。独立解包得到 14 个文件，无重名/目录项/不安全路径，清单 13 项全覆盖，逐文件与工作副本字节一致。全程未改受跟踪文件，未 commit/push，未外发未公开材料。首轮报告 `FIRST_ROUND.md` 已封存，SHA-256 为 `2e1846b72c9e7f4eb700164e6a6e3511e866a74722511065857bdb2083992fab`；后续更正只写 `ERRATA.md`。

**证据标签：** 只用项目允许的 `[proved]`, `[verified]`, `[computer-assisted]`, `[searched]`, `[numerical]`, `[open]`。本报告的 `[proved]` 是审稿人按固定英文稿逐式重建的结果，不是形式化证明；`[verified]` 是有限精确枚举。

---

## 1. 最终裁定

### 数学正确性

**主数学结论通过。** 在我能重建的范围内，Theorem 1–3、Proposition 4、Lemma 5–10、Proposition 11（在它明确写出的 \(\mathcal R(c)\) 假设下）、Lemma 12 的结论和证明均成立；没有发现满足题设而推翻任何无条件结论的反例，没有发现致命错误、不可补的实质缺口或循环论证。Appendix A 的匹配多项式基准在引用 Scott–Sokal/Csikvári–Nagy 正性判据后成立；Appendix B 对外部工作只作定位，不构成主定理依赖。

不能把上述裁定扩大成未陈述的结论：

- §8 在 \(\mathcal R(c)\) 下：\(c\le c_*\) 得精确极限和稳定性，\(c_*<c<1/2\) 只得到 \(\liminf F_n(c)>h(c)\) 的严格下界。全类全子集恢复假设在 \(c>1/4\) 仍是 `[open]`。Theorem 1/2 的无条件范围止于 \(c\le1/4\)。
- \(r_n\to0\) 的一致误差是存在的，但**没有有效速度**；\(d_n^3\) 的下界没有最优性结论。不能把“三次幂”写成已证最优。
- Theorem 3 只说明存在一个可依赖系统的 exemption set \(U\)，不能推出全体 \(n\) 部的独立横截集存在，也不解决 Nagy 的临界密度、固定素数 7 的平方自由覆盖或官方 Erdős–Selfridge/Erdős #7 问题。

### 原创性、深度与判断

**原创性：有实质贡献；绝对优先权仍 `[open]`。** 在本次公共检索所见，根式 \(h(c)\) 本身不是新函数：Sinity 的 soft-conflict 环界在 \(u=2c\) 的小参数、强逐值度假设下已出现该式；匹配多项式率 \(B(c)<h(c)\) 更早；反向阈值编码、随机映射闭集多项式、Moser–Tardos 式见证、输出熵计数等也都各有先例。真正的新内容是把**任意非均匀、允许重叠和高度非对称硬禁配的全体系统**压到平衡标签构造，给出 \(0<c\le1/4\) 的一般精确极限、定性等号刻画和带原始关系对称差的三次幂定量下界。对完整 \(0<c<1/2\) 的平衡族共同率及 \(c_*\) 相变也是可保留的实在工作，但它部分建立在已有随机闭集多项式语言上。

**研究深度：强。** 这不是套用局部引理或匹配多项式的一个直接推论；最吃重的 Proposition 11 同时处理一般系统、非均匀权重、例外值、重复命中、删除边后的恢复比以及类别质量回收。它足以支撑一篇专业组合数学长文。

**发表成熟度：接近，但不是“原样接受”。** 英文重写总体忠实、页式完整、无由重写引入的新数学漏洞；作者有限检查也能复现。仍有两类系统性修改：若干关键推导被压成 “substitution”/“by (7.3)”，必须补出；以及最新相邻的 *Clear rows* 未纳入定位。它们都是局部、可完成的修订，不需要新引理，不是 Major revision 级的重建。

### 建议

\[
\boxed{\textbf{Minor revision}}
\]

理由：数学核心通过；英文成稿已可读；必须做的是补写几处关键中间不等式、把 §8 的条件性反复标明、补最新相邻文献和统一参考文献版本信息，不是推翻或重做定理。若作者仅做语言润色而拒绝补写 §7.2–7.3 的次序/误差链，编辑应再要求一次 minor revision；但这不改变学术裁定。

---

## 2. 逐项数学裁定

| 项目 | 最终裁定 | 范围/证据 |
|---|---|---|
| **Theorem 1** | `[proved]` | 固定 \(0<c\le1/4\)，任意有限非均匀概率空间和下确界，\(\lim F_n=h(c)\)。由 Thm3 + Lemma9 + Prop4；无外部恢复定理。 |
| **Theorem 2** | `[proved]` | 固定 \(0<c\le1/4\)，存在 \(k_c>0\)、系统无关 \(r_n\to0\) 的 \(k_cd_n^3-r_n\le z-\log h\le4d_n+r_n\)，并得等号刻画。 |
| **Theorem 3** | `[proved]` | 固定 \(0<c\le1/2\)，任意 \(\varepsilon>0\) 足够大 \(n\)，存在 \(|U|\le\varepsilon n\) 使 \(Z([n]\setminus U)\ge h(c)^n e^{-\varepsilon n}\)。含 \(c=1/2\) 重标定；不是全填。 |
| **Proposition 4** | `[proved]` | 固定 \(0<c<1/2\)，所有非对称平衡 \(w\) 的一致极限；\(c\le c_*\) 分支为 \(h\)，否则为 \((1-h)e^{h/(e(1-h))}\)。\(c_*\) 处连续。 |
| **Lemma 5** | `[proved]` | 固定长度 \(a\)，\(\le a\) 的短有向环期望部数 \(o(n)\)；固定根的可达部数二阶矩一致有界，含根重抽。 |
| **Lemma 6** | `[proved]` | 可用质量固定点 \(g_i=1-\sum_jp_{ji}/g_j\)，\(s\le g_i\le1\)，\(n^{-1}\sum g_i^{-1}\le1/h\)。 |
| **Lemma 7** | `[proved]` | 前缀过程对固定 \(M,K,T\) 的方差和、尾部 \(\sum(\Pr(N_i^t\ge k)-b_i^{k-1})_+=o(n)\)、平均 \(D_i\) 上界。 |
| **Lemma 8** | `[proved]` | 给定终止位置/值和阈值，两个条件同时成立的条件概率 \(\le\prod_i u_i^{\kappa_i-1}\)；暴露顺序可依赖全体值。 |
| **Lemma 9** | `[proved]` | \(0<c\le1/4\) 时每个系统和每个子集有恢复比 \(1/2\)；\(c=1/4\) 等号边界也可用。 |
| **Lemma 10** | `[proved]` | 在 \(\mathcal R(c)\) 下，同一空间两预算系统的归一化对数概率差 \(\le\alpha^{-2}d(E,E')\)；删边后的中间系统仍满足该假设。 |
| **Proposition 11** | `[proved]` (implication) | 在明确假设 \(\mathcal R(c)\), \(0<c<1/2\) 下成立；未证明 \(\mathcal R(c)\) 对 \(c>1/4\)。 |
| **Lemma 12** | `[proved]` | 对非负、零对角、逐对和 \(c/n\) 的矩阵，保持逐对和把行和调至 \(b_n\)，L1 改变量 \(\le2\sum_i|D_i-b_n|\)。 |
| **§8 conditional remark** | `[proved]` (conditional) | \(c\le c_*\) 的精确极限与 \(c_*<c<1/2\) 的严格下界；前提 \(\mathcal R(c)\)，不能删。 |
| **Appendix A** | `[proved]` using stated external positivity criterion | 匹配递推、\(B(c)\) 的率、\(B(c)<h(c)\) 的全区间严格比较成立；Scott–Sokal/Csikvári–Nagy 是引用输入，不是自足推导。 |
| **Appendix B** | `[verified]` scope of code; `[searched]` external claims | 主定理不依赖它；外部 .2815/.2835 笔记未被重审，不能并入主证明。 |

### 2.1 主要证明链（重建后的顺序）

```text
Thm3 ◄─ omission bound (5.3) ◄─ Lem8 ◄─ prefix error control (Lem7) ◄─ Lem5,6
Thm1 ◄─ Thm3 + Lem9 (restore omitted parts) + Prop4 (matching upper bound)
Lem10 (assuming R) ◄─ deletion changes
Prop11 (assuming R) ◄─ Lem7/8 + Lem10 + Lem12 + entropy/reweighting
Thm2 ◄─ Lem9 (R at α=1/2) + Prop11 + Lem10 + Prop4 upper
§8 ◄─ Thm3 + Lem10 + Prop4; needs full R only when c>1/4
Appendix A ─ external benchmark only; not used in Thm1–3
```

无主依赖环。Prop11 只在 R 已给时用；\(c\le1/4\) 的 R 由 Lem9 独立提供。不能把 §8 的条件结论反推成 R 的证据。

### 2.2 主要公式的非平凡核对

- 平衡构造：若 \(A\) 是标签部集合，
  \[
  Z_w/h_n^n=\sum_{A\subseteq[n]}\prod_{i\in A}\frac{S_i(A)}{h_n^2},\quad
  S_i(A)=\sum_{j\in A}w_{ji}.
  \]
  对 \(|A|=k\)，\(\sum_{i\in A}S_i(A)=ck(k-1)/(2n)\)，AM–GM 给每项至多 \((t_nk/n)^k\)。若 \(et\le1\)，\((n+1)h_n^n\) 的有限界成立；若 \(et>1\)，最大化 \(f_t(x)=-(1-x)\log(1-x)+x\log t\) 得阈值 \(c_*=2e/(1+e)^2\) 和分支率。下界用辅助 Bernoulli\((x)\) 集合、Hoeffding \(\sum_jw_{ji}^2\le cb_n/n\) 和每个好集合的 \(\exp(-nH(x)+o(n))\) 抽样概率；不需要 \(S_i(A)\) 相互独立。
- Lemma 6：一次乘法不动点迭代给出 \(A'-1\le(uc/2)(A')^2\)，小根为 \(1/h(uc)\)；每坐标下界 \(1-uc/h(uc)=\sqrt{1-2uc}\ge s\)。几何平均/调和平均给出 \(\prod g_i\ge h^n\)。
- Lemma 9：删去加入部 \(i\) 后有
  \[
  Z(S)\ge Z(S-i)-\frac cn\sum_{j\in S-i}Z(S-i-j),
  \]
  由归纳恢复率 \(Z(S-i-j)\le2Z(S-i)\)，损失至多 \(2c|S-i|/n\le2c\)。
- Proposition 11 的核心：令 \(\Delta=z-\log h+\epsilon_n\), \(R=\Delta^{1/3}\)。由一致下界得 \(\Delta\ge n^{-1/3}\)，\(\frac1n\sum\lambda_i=O(\Delta)\)，\(\frac1n\sum|g_i-h|=O(\sqrt\Delta)\)；删边到标签系统费用 \(O(R)\)；换测度用 \(\delta=b/2\) 得
  \[
  (\delta b-\delta^2)\sum_i t_i=O(nR),\quad \delta b-\delta^2=b^2/4>0,\quad t_i=(g_i-a_i)_+ .
  \]
  随后 \(|a_i-h|\) 的均值 \(O(R)\)，矩形差 \(O(nR)\)，再用 Lemma12 调行，类别搬运给 \(d_n\le CR\)。最后一步由 \(d_n^3\le C^3\Delta\)（\(\Delta\le1\)）及 \(d_n^3\le c^3\Delta\)（\(\Delta>1\)）得到统一 \(k\)。
- Lemma12 的容量：对 \(D_i>b_n>D_j\)，
  \[
  w_{ij}+\sum_{k\ne i,j}\min(w_{ik},w_{kj})
  \ge w_{ij}+\sum_{k\ne i,j}(w_{ik}-w_{jk})
  =D_i-D_j+w_{ji}.
  \]
  沿直连/二步路同时把对应互反项一减一增，中间行和抵消；总量为 \(\frac12\sum|D-b_n|\)，每单位 L1 代价至多 4。我的独立枚举（见 §4）逐例通过。

---

## 3. 问题、严重性与最小修复（没有发现致命数学错误）

以下不是反例或错误定理；它们是成稿层面的必要修订。若作者不补，读者不能仅凭正文在合理时间内无误恢复的地方，我标为 **E-exp**；涉及定位的是 **E-lit**；纯英文是 **E-eng**。没有一项需要撤回结果或新增实质引理。

### 3.1 最高优先：§7.2 高 \(I\) 出边删除的隐含次序

- **位置：** PDF p.11，TeX 787–793（§7.2，最后一段）。
- **原文：** “Finally remove all outgoing arrows from values with original \(I\ge R\). By \eqref{double} this costs at most \(O(\Delta)/(R(1-\exp(-R)))=O(R)\) after normalization.”
- **为什么需要补：** (7.3) 的被积函数有原 \(q_{ji}(x)\) 因子。对任意出边，这个因子可以远小于 \(R\)；不能孤立地拿 (7.3) 支付所有高 \(I\) 值的出边。真正的理由在于本段先做了“每种接收值只留一个最大来源”和“删掉保留源质量 \(<R\) 的入箭头”。因此**尚存**箭头 \(y\to x\) 的原 \(q_{ji}(x)\ge R\)。若 \(I_j(y)\ge R\)，被积函数至少 \(R(1-e^{-R})\)，于是费用界才成立。
- **影响：** 这是读者最可能判成“证明缺口”的地方；按文中先后顺序补一句即可闭合，不是新引理。
- **最小修复：** 在原文的 “By (7.3)” 前加：“After the two preceding deletions, every surviving arrow \(y\to x\) has original source mass at least \(R\). Hence, if \(I_j(y)\ge R\), the integrand in (7.3) is at least \(R(1-e^{-R})\) on that arrow.” 其余式不变。可直接使用 `ENGLISH_AUDIT.md` E3。

### 3.2 §7.3 从 \(t_i\) 估计回到绝对偏差的方向

- **位置：** PDF p.13，TeX 884–894。
- **原文：** “The coefficient is \(b^2/4>0\). Substitution gives \(\sum_i(a_i-g_i)_+\le\sum_i(\log G_i-\log g_i)=O(nR)\).”
- **问题：** 前一页只直接得到 \(t_i=(g_i-a_i)_+\) 的和是 \(O(nR)\)；反向的正部 \((a_i-g_i)_+\) 必须靠从 \(z^*\le\log h+O(R)\) 回代 \(\sum(\log G_i-\log g_i)=O(nR)\)，或等价地重写上面一行与下界的合并。正文把两个方向都压成“Substitution”，读者易误以为把 \(t_i\) 的界直接用于错误的 \((a_i-g_i)_+\)；这不是错误，而是缺一行说明。
- **影响：** 影响 Proposition 11 的“类质量回收”自足阅读；不补时审稿人必须自行增加推导。
- **最小修复：** 写成：“Since the coefficient is \(b^2/4>0\), \(\sum_i t_i=O(nR)\). Writing \(z^*_\omega=n^{-1}\log Z^*_\omega\), the special-label bound \(Z^*_\omega\le Z^*(1+\omega/\alpha)^n\) gives \(z^*_\omega\le z^*+O(\omega)\le\log h+O(R)\). Combining this upper bound with the displayed Jensen lower bound for \(\log Z^*_\omega\) yields \(\sum_i(\log G_i-\log g_i)=O(nR)\). Since \(G_i\ge a_i\), this also gives \(\sum_i(a_i-g_i)_+=O(nR)\); together with the second estimate in (7.2) it yields (7.5).” 完整已核对于 `FIRST_ROUND.md` §4.8。

### 3.3 §7.3 Taylor 余项与 \(\omega=n^{-1/3}\) 的均摊

- **位置：** PDF p.12，TeX 860–866。
- **原文：** “The average cost of this replacement and the added weights is \(O(\omega)\).”
- **问题：** 此处同时用 \(\Var T_i\le c/(ns)\)、二阶导下界 \(-\omega^{-2}\)、\(n^{-1}\sum\Var T_i\le c/(ns)\) 和特殊标签 \(nO(\omega)\)。若不写出归一化，读者无法看出 Taylor 项为什么不是 \(O(n^{2/3})\)。正确计算是
  \[
  \frac1n\frac{\sum_i\Var T_i}{2\omega^2}\le\frac{c}{2ns\omega^2}=O(n^{-1/3})=O(\omega).
  \]
- **影响：** 统一误差是全篇多次使用的“魔法”，应明确。属可读性/自足性，不是反例。
- **最小修复：** 用 `ENGLISH_AUDIT.md` E7 的替换段，并明确引用 §7.3 的 \(Z^*_\omega\le Z^*(1+\omega/\alpha)^n\) 上界，而不是不存在的公式编号。

### 3.4 Lemma 7 尾部的 Cauchy–Schwarz 步骤与短环因果

- **位置：** PDF p.6–7，TeX 414–457。
- **原文：** “By (4.1) and Cauchy–Schwarz we also have \(\sum_i \mathbb E(D_i^t-b_i)_+=o(n)\).”
- **问题：** 只有均方差和正部指数范数没有写出。作者只证了 \(\mathbb E D_i^t\le b_i+o(1)\)，**没有**下界；因此不能换成绝对值。正确写法是
  \((D_i^t-b_i)_+\le |D_i^t-\mathbb E D_i^t|+(\mathbb E D_i^t-b_i)_+\)
  和
  \(\sum_i\mathbb E(D_i^t-b_i)_+\le\sqrt{n\sum_i\Var D_i^t}+o(n)=o(n)\)。
  另外，“unless \(i\) lies on a short directed cycle, the two unions agree on the \(K\) candidates” 的因果反证只写了一句；若受影响的前缀首次改变，可沿“首次受影响”反向追踪到 \(i\)，再接回 \(i\) 得短环。这不是新的隐藏假设。
- **影响：** 这两处不能靠公式自动补足；作者应各加一句。特别是读者若把条件事件“not on cycle”留在期望里，会损坏独立性论证；正文其实先付 \(P_i\) 再丢弃无环条件，方向正确。
- **最小修复：** 加：“Since \(\sum_i\Var D_i^t=o(n)\), Cauchy–Schwarz and the uniform \(o(1)\) mean bound give ...”; 以及一句反证追踪。其余不动。

### 3.5 反向暴露后的停止选择 \(U\) 与条件化

- **位置：** PDF p.7–8，TeX 466–506、566–578。
- **检查结果：** 证明正确：固定 \(U_0\) 后在 \(U_0\) 上取阈值 \(1\)、在外取 \(u_i\)，对固定位置/终值用 Lemma 8，再对可能 \(U_0\) 平均；不存在把停止规则事后条件化的循环。这里建议加一句 “We do not condition on the event \(U=U_0\); we bound it by the fixed-threshold event for each \(U_0\).” 以消除读者对选择偏差的疑虑。不是漏洞（我已在首轮独立重建；第二阶段的非均匀枚举也通过）。
- **最小修复：** TeX 566–571 替换首句为 “Fix a deterministic set \(U_0\). We do not condition on \(U=U_0\); for this fixed threshold vector we apply Lemma 8 to a superset of the corresponding event.” 这样保留原式不变。

### 3.6 英文/定位/成稿问题

- **位置：** PDF p.3 TeX 166–170（平均度定理的假设）、p.9 TeX 659–667（“precedes the deletion”）、p.1 TeX 82–84（“parts of q equally likely points”）、p.12–13 的 “cubic” 说明和 “near minimizers” 连字符。
- **问题：** 不是数学错误；其中 “every value's degree into each other part by δd for a sufficiently small parameter δ and average-degree bound d” 把两类参数合在一句，容易被误读成 \(\delta d\) 是某个未定义的统一度。应明确 \(\delta>0\) 只需依赖 Sinity 定理的参数且与 \(n,d,r\) 无关，并写“every other part separately”。可逐句替换的版本见 `ENGLISH_AUDIT.md` E1–E10。
- **最新相邻文献：** 参考表应加 Sinity, *Clear rows: a counting conjecture for independent transversals*, Hexagon 2612.06839v2（2026-12-24；本文写作时 v2/正文 Version 6）。其 Theorem 1.2/1.3 处理逐值 load≤1/2 的 clear-row 计数/近极值结构；它**不能**推出本稿（逐对平均预算不控逐值 load；\(m=n-1\) 一般仍 open；率 \(2^{-n}\) 远弱），但应作为最新相邻的对计数稳定性工作。正文 §1.2 末尾可加一句：
  > A recent related direction bounds the expected number of \(m\)-element clear sets of rows under a pointwise load bound; it does not imply an exact rate under pairwise budgets.
  并补相应 bibliography 条目。
- **参考文献版本：** Sinity 的 Hexagon 条目有 URL 版本号、历史 current 日期与正文 Version 号不同（例如 2612.06371v4 页面 current 标注 2026-12-25，正文 Version 7），不要把三者混写成一个日期。建议每条同时写 `Hexagon:IDvN`、正文 Version 与访问日期；不要简写成已评审期刊论文。作者 `README.md`/`RESPONSE.md` 对版本的谨慎说明是优点。

### 3.7 明确不构成问题的事项

- \(c=1/4\) 的等号边界：Lemma 9 的 \(Z\ge(1-2c)Z(S-i)=1/2Z(S-i)\) 与恢复率 \(1/2\) 一致；Theorem 1 的上界用 \(1/4<c_*\) 的平衡构造，仍然严格适用。
- \(c=1/2\) 的 Theorem 3：先取 \(m=\lfloor(1-\varepsilon/4)n\rfloor\) 部，预算重标为 \(c'/m\), \(c'=(1-\varepsilon/4)/2<1/2\)，再删至多 \(\varepsilon m/2\) 部；总删除量 \(\le\varepsilon n\)（大 \(n\)）。不能误读成全填。
- \(d_n\) 的定义允许拆原子；Proposition 11 给出的 \(d_n\le CR\) 在拆原子后的相同测度上比较，随后 Lemma12 的 \(w\) 是满足预算的平衡矩阵——没有把“补全矩形”的越预算矩阵当作输入。
- Proposition 11 末尾“由 (7.4) 得调平后行和偏差”也只需一句展开：把剩余预算均分后，新行和为 \(D_i'=D_i^*+r_i\)，其中 \(r_i=\frac12\sum_j(c/n-P_{ij}-P_{ji})\ge0\) 且 \(\sum_i r_i=b(n-1)-\sum_iD_i^*=O(nR)\)。故 \(\sum_i|D_i'-b_n|\le\sum_i|D_i^*-b_n|+\sum_i r_i=O(nR)\)。这里不需要先另证 \(P\) 的入边质量界，也不能把这行误判成缺口。
- \(\Delta>1\) 分支用 \(d_n\le c\)、\(\Delta\le1\) 用 \(d_n\le CR\)；两分支的 \(k\) 取 \(\min\{c^{-3},C^{-3}\}\)，确实统一。小 \(n<n_1\) 的有限 floor 只需 \(2^{-n}\le Z\le1\)。
- 论文诚实地不声称 \(r_n\) 有效、三次幂最优或 \(c>1/4\) 无条件；不要把这些 open 项当拒稿理由。

---

## 4. 独立计算与作者证据审计

### 4.1 作者包

在解包目录运行 `python3 -B verify.py`：退出 0，13 份 digest、四个输出逐字节相符，末行 `FINITE CHECKS: PASS`。详见 `author_verify.log` 与 `AUTHOR_CHECKS_AUDIT.md`。实际输出与 Appendix B 数字一致：

- power：**60,108** matrices, **7,776** collision inputs, **880** entropy/tilt bounds；`failures_if_factor_25_dropped 2037`。
- rate：**36** systems（24 asymmetric），**48,384** subsets，**3,326,940** positive-weight assignments。
- stability：**180** matrices，**17,856** subsets，**10,143** full assignments，**30** tilt systems，**10,530** patterns。
- stack：**48,704** reverse assignments，**5,888** forward assignments，`cycle_exception_needed 1612`，`nonpeelable_upper_root_visits 243` 等。

`python3 -O` 下 `verify.py` 与脚本失败关闭；对审稿副本篡改一个预期 `.txt` 后 `verify.py` 以 `SHA-256 mismatch` 退出 1。`verify.py` 不验证 `SHA256SUMS` 自身或多余文件，但我的 `phase0_integrity.py` 已独立覆盖固定 ZIP 的 14 成员。四程序用固定种子时只是指定有限实例，作者也在 Appendix B/README 明说它们不证明一致渐近误差或重排逻辑。

### 4.2 审稿人自写精确检查

这些脚本不导入/不调用作者实现；所有比较使用 `fractions.Fraction` 或精确二次域/整数，有限枚举范围见 JSON 日志。

- `phase1_checks.py`：在精确二次域中验证 \(n=2,\ldots,6\) 的对称平衡标签和、非对称 6 部、奇数 \(n=3,5,7\) 圆环矩阵；对 \(n=4\)、逐对和 2 的 **729** 个流矩阵穷举全部 **15** 个平衡输出，L1 界无一违反；570 个 Bernoulli 反向 KL 网格；以及 \(n=2\)、每部 2 值的 **256** 个箭头系统、**25,600** 个阈值比较的反向暴露检查。
- `phase2_independent_checks.py`：改用极端非均匀权重 \((1/5,4/5)\)、\(K=3\)，对 **256** 个箭头系统做 **1,115,136** 个阈值/位置比较，仍无违反；另对 nonuniform partial rectangle 的 §7.3 换测度作直接全枚举：特殊标签展开与 \(Z_\omega\) 精确相等、Jensen 下界、KL 和方差界均通过。我还在同一枚举上实际运行了一个变异负对照：把每个正确界 \(u_i^{\kappa_i-1}\) 错改成 \(u_i^{\kappa_i}\)，在 1,115,136 次比较中有 **76,864** 个事件质量超过错误界，证明该检查器会拒绝这种界。
- 这些检查确认了能被有限实例否定的代数/组合步骤；它们**不**构成 Proposition 11 的渐近全称证明。程序没有用浮点替代精确概率；只有涉及 \(\log\) 的比较（phase1 的 KL 网格和 phase2 的 Jensen 下界）使用 IEEE-754 double，并保留 \(10^{-12}\) 或 \(2\times10^{-12}\) 的容差。

---

## 5. 文献、原创性与改进空间

完整证据、URL、版本和逐条不可推出理由见 `LITERATURE_REVIEW.md`。摘要如下。

### 5.1 最接近的公开工作

| 来源 | 的关键假设/结果 | 与本文的关系 |
|---|---|---|
| Csikvári–Nagy 2012, The density Turán problem | 匹配多项式/邻接特征值存在性；匹配多项式给 \(B(c)^n\) | \(B(c)<h(c)\)（本稿 Appendix A 证）；只给弱基线，不给精确率/稳定化。已发表。 |
| Sinity, *Avoiding conflicts up to load one half*, Hexagon 2612.06371v4 | Theorem 1：逐值 load≤1/2 时 \(P\ge18^{-n}\)；Prop2′：平均 load≤c 时 \(B(c)^n\) | 平均预算可蕴含 Prop2′，但 \(B<h\) 严格，故不推出 Theorem1；Theorem1需要逐值 load，本稿不控。 |
| Sinity, *Independent transversals with soft conflicts*, 2612.06847v2 | soft 环界在 \(u\le1/220\) 出现 \(h(c)\)（\(u=2c\)） | 强逐值度、软权重，小 \(c\)；不能把含冲突的正权重总和拿来下界硬躲避项；非直接归约。 |
| Sinity, *Counting independent transversals at twice the maximum degree*, 2612.05701v8, Thm7.2 | 等行长的无权图、平均度+每行局部邻居数 \(\delta d\) 的精确底 | 本稿允许任意实数权重/不等行；即使在等原子表示中，平衡标签只与目标部普通值相邻，局部门数约 \(h_n q\)，而平均度约 \(c q\)，比值是正常数，不能取任意小 \(\delta\)。 |
| Sinity, *Clear rows*, 2612.06839v2, Thm1.2/1.3 | 逐值 load≤1/2 时 \(E\binom{u}{m}\ge\binom nm2^{-m}\)（\(n\ge3000m\)）和近 clear-row 数稳定化 | 最新相邻计数稳定性；需要逐值 load；关键 \(m=n-1\) 一般仍 open；率弱，不能推出本稿 Theorem1/2。**当前稿未引，应补定位。** |
| Tang–Zhao 2026; Cames etc. 2026; Haxell–Wdowinski 2024; Haxell–Mittal–Zhao 2025 | 最大度/块大小下独立横截集计数、存在性、近度阈值的稳定性 | 不同假设/对象；本稿逐对预算完全不控最大度。 |
| Ruotolo–Wang–Wei 2024 | 固定 pair density 下最大独立横截集数的上界 | 最大化不等于最小化；不推出本稿下确界/稳定化。 |

本次 extra check 没有发现能直接推出 Theorem1/2/3 或 Proposition11 的公开定理；也没有发现同假设的 arXiv 精确版本、GitHub 公共稿或 Lean 形式化。`git grep` 当前题名在公开仓库无命中；作者较早公开的 `research/transversal_revision1` 是另一条恢复比 \(c=0.2718445\ldots\) 的 5 页稿，不是本稿。这个阴性结论仅 `[searched]`，不主张绝对首次。

### 5.2 哪些是实质原创

**实质新：**

1. 一般硬逐对预算系统的精确指数极限及其对所有 \(0<c\le1/4\) 的自足下界；
2. 通过重复命中、删边、换测度与二步流得到到平衡族的别距离，以及 \(d_n^3\) 定量下界（命题 11/定理 2）；
3. 非对称平衡矩阵在完整 \(0<c<1/2\) 的共同率与 \(c_*\) 相变（命题 4）；
4. Theorem3 的留空部精确率下界及其与恢复、端点的组合。

**有先例/不是首创新：** 根式 \(h(c)\) 已在 soft 模型小参数出现；\(B(c)\) 匹配多项式；反向阈值转移、Moser–Tardos 见证、输出熵、闭集多项式、二步流引理、恢复归纳均有先例。本文的价值在组装成一般硬模型的必要结构和定量结论，不在宣称这些部件的首创。

### 5.3 后续数学方向（按价值）

1. 证明 \(c\in(1/4,1/2)\) 的全类全子集恢复假设 \(\mathcal R(c)\)，或找反例；它能决定 §8 的严格 gap 是否变成无条件定理。
2. 确定 \(d_n^3\) 的指数最优值；给出 \(r_n\) 的有效（如多项式）速度。
3. 确定 \(c>c_*\) 时平衡族之外的一般系统最小率（是否真的严格大于 \(h\)）以及全填临界点。
4. 把反向暴露/前缀分析形式化或机器验证；把本文“明显值”遍历的常数逐项优化。

---

## 6. 对十三个问题的直接回答

1. **核心定理是否严格成立？** 是。Theorem1–3、Prop4、Lem5–10、Prop11（在 \(\mathcal R(c)\) 下）、Lem12 的结论均成立；无条件范围严格按定理所写。没有找到反例。
2. **是否有致命错误/重大证明缺口/隐藏假设？** 数学上没有；明确条件只有 §8 的 \(\mathcal R(c)\)（\(c>1/4\) 未证）和 Appendix A 的外部正性判据。若干句子压缩成 “substitution”/“By (7.3)”，需要补写但均可补，不构成隐藏假设。
3. **哪条链最脆弱？** Proposition11：7.2 高 \(I\) 源删边的次序—7.3 换测度/KL—7.4 类别搬运和流平衡。次为 Lemma7 的前缀/短环，第三 Lemma8 的固定终值反向暴露。
4. **哪些结果可原样保留？** Theorem1–3、Prop4、Lem5–10、Lem12 的陈述和核心代数；§8 的条件性表述；Appendix A 的基准比较（在引用所依赖定理后）。英文/符号本身按 §3 做 local clarification。
5. **哪些需要补证、减弱或撤回？** 无需撤回；需补写 §7.2–7.3 的中间句、Lemma7 的两句因果/ Cauchy–Schwarz、明确 §8 条件，并补最新文献。不能把 \(\mathcal R(c)\) 写成已证或把 Theorem3 写成全填。
6. **英文重写是否忠实保住原量词？** 是；无由重排引入的新数学漏洞。少数句子的指代/术语不精确（`average-degree` 句、“precedes”、“Substitution”）需润色；条件句必須保持。
7. **哪些成果有实质原创性？** 一般硬逐对系统的精确率与必要结构、定量距离/立方稳定化、完整 \(c<1/2\) 非对称平衡率相变、留空部的精确率。
8. **哪些只是已有方法/重述？** 根式函数、soft/matching baseline、阈值化、随机映射闭集多项式、见证树/输出熵、初等恢复归纳、二步流本身。它们被新地组合，但不应包装成各自首次。
9. **是否达到正规专业期刊发表标准？** 数学上达到；作为稿件目前需 Minor revision，补几段证明文字、最新相邻文献和 refs 版本信息后可送。不是由作者自报断言接受的。
10. **只留一个主定理选哪个？** **Theorem 1**。它最干净、无条件、覆盖随机非均匀一般系统，而且主结果最完整；Theorem2 是强 companion，不是替代核心。
11. **如果拒稿，最有说服力的数学理由是什么？** 目前没有站得住脚的数学拒稿理由。若硬要找，只有“绝对优先权和部分引理/工具非首见”不足以拒绝；未证的 \(\mathcal R(c)\) 不在无条件 Theorem1/2 的假设内。任何把 §8 条件部分当无条件定理的误读不构成作者定理错误；最多要求改文。
12. **如果支持发表，最有说服力的理由？** 给出一般非均匀硬逐对模型的无条件精确极限和到近极值结构的定量稳定性，证明链自足且非直接套已有平均/最大度假定；这是该对象上实质且可检查的新数学。
13. **下一步最有价值方向？** 证明/反驳 \(c>1/4\) 的全类恢复假设；改进 \(d_n\) 下界幂和 \(r_n\) 有效速率；确定 \(c>c_*\) 的一般系统最小率及全填临界；再做形式化和常数优化。

---

## 7. 交付与限制

本报告的新增目录：`.work/strong_blockers_revision2_referee/independent_20261226_0127/`。核心文件：

- `FIRST_ROUND.md`, `FIRST_ROUND.sha256`（封存初判）、`ERRATA.md`；
- `REFEREE_REPORT.md`（本文件）；
- `AUTHOR_CHECKS_AUDIT.md` 的复跑日志、`author_verify.log`；
- `VERSION_AUDIT.md`, `LITERATURE_REVIEW.md`, `ENGLISH_AUDIT.md`；
- `adversarial_review/clean_math/REPORT.md`, `adversarial_review/clean_evidence/REPORT.md` 和两层复核的处置记录 `ADVERSARIAL_REVIEW_INTEGRATION.md`；
- `phase0_integrity.py/json/log`, `phase1_checks.py/json/log`, `phase2_independent_checks.py/json/log`；
- `external_sources/` 的公开 arXiv/Hexagon 元数据与 PDF 文本（仅供查新）；
- 最终 `SHA256SUMS` 与 `MAIN_SESSION_SUMMARY.md`。

**限制：** 未做 Lean/形式化证明，未编译或重新排版 TeX（环境无 tectonic/pdflatex），未穷尽付费库、所有 GitHub 代码或未索引手稿；没有人类同行评议记录可读。绝对优先权 `[open]`。本轮没有把作者有限检查当证明，没有重审附录 B 的外部 .2815/.2835 笔记，没有把 `MAPPING.md` 双随机矩阵推广纳入本次裁定。

**敌意复核后的状态：** 两个不继承上下文、只读的干净敌意子代理均维持数学核心通过和稿件的 Minor revision 建议；它们发现的第一版审稿报告自身的编号、补写方向、负对照措辞及计数审计错误，已在 `ADVERSARIAL_REVIEW_INTEGRATION.md` 逐条处置并修正到本活报告。封存的 `FIRST_ROUND.md` 未改；`ERRATA.md` 记录其公式号勘误。最终裁定不变。
