> 归档说明　本副本将本机根路径改为相对路径并清理行尾空格。请同时阅读[补查及范围更正](../strong_blockers_revision3_followup/FOLLOWUP.md)。原件 SHA-256 为 `e326e5d9244bba1edf67cd1b6d2b8851e34221a5c1e2ff5613593adafbfc7dc5`。

# 独立、反驳优先的组合数学审稿报告

**稿件：** *Minimum counts and stability for independent transversals under pairwise density bounds*

**送审版：** 英文 Revision 3，17 页；固定提交 `d1f7b07f90f513255df9ceabbd6a877dff6077e9bfa0700fbc8b8c96a4938fde`，目录 `research/strong_blockers_revision3/`。TeX SHA-256 `7c65a17ee50edff3fed26b9599895241089d3b104d04dfe4234f15faa16a2bda`，PDF SHA-256 `c11b761d2ea7c85b93950756dceca5f097ecfe5d36f8117b46b0c53e15276add`。

**审查者与范围。** 这是一次独立 AI 辅助的数学复审，不是人类期刊同行评议；没有对作者原稿、受跟踪文件或历史审稿作任何修改。工作根目录为 `.`，新文件全部在隔离快照旁的本 RUN：`.work/strong_blockers_revision3_referee/run.UO0lLbjr/`。证据标签仅用 `[proved]`, `[verified]`, `[computer-assisted]`, `[searched]`, `[numerical]`, `[open]`。本报告的 `[proved]` 指对固定 TeX/PDF 的解析重证，不指机器形式化证明。

**初始 Git 状态。** `pwd` 为上述根目录；remote 为 `origin https://github.com/gwr0-0/squarefree-covering-multiplicity.git`（fetch/push 同 URL）；HEAD 为上面固定的 `d1f7b07...`；`git status --short --branch` 为 `## main...origin/main`，无短状态行。第三稿快照从该 commit `git archive` 生成；14 个文件、13 行无重复清单、SHA-256 全部匹配。隔离快照执行 `python3 scripts/verify_core.py`：退出 0，末行 `CHECKPOINT VERIFICATION: PASS`；这只复现仓库历史检查点，不是本文证明。

## 1. 总结裁定

**数学正确性：通过（在论文明确写出的范围内）。** 我逐条重建了 Theorem 1–3、Proposition 4、Lemma 5–10、Proposition 11、Lemma 12、§8 Remark 和 Appendix A 的证明。没有找到满足题设而推翻定理的反例，也没有发现证明未闭合、循环论证或未被披露的实质假设。Theorem 1–2 的无条件范围是固定 \(0<c\le1/4\)；Theorem 3 是 \(0<c\le1/2\) 的存在某一 \(|U|\le\varepsilon n\) 的删部界，不是全填横截集存在性。Proposition 11 与 §8 的 \(c>1/4\) 结论在明确写出的全类恢复假设 \(\mathcal R(c)\) 下成立；该假设在 \(c>1/4\) 的证明仍是 `[open]`。

**新问题：没有发现新的实质数学错误。** 唯一明确事实错误是 §7.3 的一个交叉引用（TeX 第 929 行、PDF 第 13 页：把 Lemma 6 的 \(\sum\log g_i\ge n\log h\) 误引为 (7.4)，正确来源是 Lemma 6/(3.2)）。它不影响任何推理。其余少数地方需要读者补写一行或一个包含关系；它们不改变结论。

**修订是否充分：数学缺陷均已解决；仍有 minor 编辑/补写。** 第二稿中被指出最危险的删边次序、正部方向、Taylor 归一化、短环追踪、反向暴露固定条件化、\(m_i>1\) 与调行起始矩阵，第三稿都做了正确的修改，我逐项重推通过。第三稿的 12 条陈述、§6.1 假设、§8 Remark 和旧公式标签与第二稿完全一致；没有靠改陈述躲旧问题。`RESPONSE.md` 中六项数学修正与 diff 一致；作者有限检查可复现。

**原创性、研究深度与发表价值。** 本次 `[searched]` 没有找到同假设、同一般非均匀权重模型下给出精确极限和定量稳定的公开结果。最接近的公开结果（Scott–Sokal/Csikvári–Nagy 匹配多项式、Sinity 的平均负载 \(B(c)\)、Clear rows、软冲突、平均度定理）要么严格更弱（如 \(B(c)<h(c)\)）要么假设不同，不能直接推出本文。真正的新贡献是把一般逐对硬预算系统以重复命中/删点/换测度压到平衡标签系统，并给原始乘积测度距离的 \(d_n^3\) 定量稳定；此外是完整 \(0<c<1/2\) 的任意非对称平衡矩阵率与 \(c_*\) 相变、以及 \(c\le1/2\) 的部分横截集计数。研究深度高；代价是证明长且若干常数非有效。绝对优先权仍 `[open]`，不把“未搜到”说成首次。

\[
\boxed{\textbf{建议：Minor revision}}
\]

理由不是数学结论有疑问，而是当前稿仍应完成一处错误交叉引用、几处关键补写和少量英文精确化。若这些改动照做，数学上无需新的结果、无需 major 重建。若作者拒绝把 Proposition 11 的删边次序/换测度补写清楚，编辑部应要求再修一次；但这不是定理错误。

## 2. 逐项状态

| 命题/引理 | 固定稿位置（TeX / PDF） | 裁定与必要条件 |
|---|---|---|
| Theorem 1 | 78–86 / 1、9 | `[proved]`；固定 \(0<c\le1/4\)；Theorem 3 + Lemma 9 + Prop4。 |
| Theorem 2 | 115–123 / 2、15 | `[proved]`；固定 \(0<c\le1/4\)；\(k_c>0\)、系统无关 \(r_n\to0\) 的 (1.3) 及“率趋向 h iff \(d_n\to0\)”。 |
| Theorem 3 | 127–136 / 2、8–9 | `[proved]`；固定 \(0<c\le1/2\)，任意 \(\varepsilon>0\)，大 \(n\) 每系统存在 \(|U|\le\varepsilon n\) 使 \(Z(S\setminus U)\ge h^n e^{-\varepsilon n}\)；不是全填。 |
| Proposition 4 | 232–293 / 3–4 | `[proved]`；固定 \(0<c<1/2\)，任意非对称平衡 \(w\) 的一致率；\(c\le c_*\) 给 \(h\) 与 \(h_n^n\le Z_w\le(n+1)h_n^n\)，\(c>c_*\) 给 \((1-h)e^{h/(e(1-h))}\)。 |
| Lemma 5 | 336–370 / 5 | `[proved]`；\(\le a\) 短有向环期望部数 \(o(n)\)，固定根的 \(a\)-步可达数第二矩一致有界，含根重抽/两图并。 |
| Lemma 6 | 372–396 / 5–6 | `[proved]`；固定点 \(g_i=1-\sum_j p_{ji}/g_j\)，\(s\le g_i\le1\)，\(n^{-1}\sum g_i^{-1}\le1/h\)，\(\prod g_i\ge h^n\)。 |
| Lemma 7 | 412–483 / 6–7 | `[proved]`；固定 \(M,K,T\) 下 (4.1)–(4.3)，含正部尾和删栈短圈。 |
| Lemma 8 | 491–531 / 7–8 | `[proved]`；固定终值/阈值时两条件的条件概率 \(\le\prod u_i^{\kappa_i-1}\)，对固定扫描逐位置阈值化。 |
| Lemma 9 | 643–658 / 9 | `[proved]`；\(0<c\le1/4\) 时每个预算系统的每个子集有 \(Z(S)\ge\frac12Z(S-i)\)。 |
| Lemma 10 | 684–700 / 10 | `[proved]`（在 \(\mathcal R(c)\)）；同空间两系统 \(|\Delta z|\le\alpha^{-2}d(E,E')\)，删边后的中间系统仍适用。 |
| Proposition 11 | 704–1021 / 10–14 | `[proved]`（conditional on \(\mathcal R(c)\)）；\(0<c<1/2\)，存在系统无关 \(k,\epsilon_n\to0\) 使 \(k d_n^3\le z-\log h+\epsilon_n\)。 |
| Lemma 12 | 974–996 / 14 | `[proved]`；从非负、零对角、逐对和 \(c/n\) 的矩阵经直接/二步流得到平衡矩阵，L1 改变≤ \(2\sum_i|D_i-b_n|\)。 |
| §8 Remark | 1039–1058 / 15 | `[proved]`（conditional）；\(c\le c_*\) 极限/稳定性，\(c_*<c<1/2\) 仅 \(\liminf F_n>h\)。 |
| Appendix A | 1067–1102 / 15–16 | `[proved]` using Scott–Sokal/Csikvári–Nagy positivity criterion；匹配递推、\(B(c)\) 积分、\(B(c)<h(c)\)。仅背景，不是主定理必要输入。 |
| Appendix B | 1104–1141 / 16 | 外部恢复笔记和有限检查的定位；不能当主证明输入；数值/有限检查范围受 `[verified]` 限制。 |

详细逐步重建见 `MATHEMATICAL_AUDIT.md`；证明依赖图也在其中。没有主依赖环：Theorem 3 由 Lemma 5–8；Theorem 1 由 Theorem3+Lemma9+Prop4；Theorem2 由 Lemma9+Prop11+Lemma10+Prop4；Prop11 的额外假设由 Theorem3 的恢复估计之外显式引入，不能由单个序列的恢复估计替代。

## 3. 具体问题、影响与最小修复

### M1（唯一明确文本错误；局部，不影响定理）

**位置：** TeX 929 行，PDF 13 页，§7.3：

> `By \eqref{trim}, $\sum_i\log g_i\ge n\log h$ and $\omega\le R$, ...`

**原式/原因：** (7.4)/(trim) 是 \(Z^*\) 与 \(Z\) 的比较和 \(z^*\) 上界，不能推出 \(\sum_i\log g_i\ge n\log h\)。后者是 Lemma 6 的 \(\prod g_i\ge h^n\)（等价于 (3.2)/(g)）的结论。作者没有把这个不等式写错，只是引错了来源；同一稿第 394–395 行已证明它。

**影响：** 读者若信旧引用会无法从 (7.4) 推出下式；但用 Lemma 6 替换后，后续 \(\sum(\log G-\log g)=O(nR)\) 的方向与系数不变。

**最小修复（可直用）：**
> `Since \sum_i\log g_i\ge n\log h by Lemma 6 (equivalently, by \eqref{g}), and \omega\le R, ...`

### E1--E5（需读者补写的压缩步骤；均无需新假设）

1. **Lemma 7 删栈包含关系，TeX 455--469 / PDF 7。** 原文直接写 `Hence μ_i(B_i^{t,-i})≤D_i^t`。建议在 `The remaining prefix lengths cannot increase...` 后显式补：
   > `At every time s, the omitted run has prefix lengths at most the original ones; hence B_i^{s,-i}⊆B_i^s and μ_i(B_i^{t,-i})≤Y_i^t≤D_i^t.`
   对短环句，在“a shortest such path and the arrow back”后加 `After deleting repeated vertices, it is a simple cycle of length at most t+1.` 这一步保证 Lemma5 的简单圈计数适用。
2. **Lemma 8 的固定条件化，TeX 517--530 / PDF 7--8。** 建议在阈值化前补一句：`For each position, once its current rejected set has mass a and the new set has mass b'≥a, the conditional success probability is (b'-a)/(1-a); the corresponding independent initial uniform is at most b'.` 并明确终值固定后扫描完成时每条非终端初始 \(U\le u_i\)。这直接化了“无顺序因子”结论。
3. **§7.1 的一致误差，TeX 763--772 / PDF 11。** 原文 `By (3.2) and p_{ji}≤c/n, 1-g_i=h^{-1}\sum p_{ji}+O(√Δ) uniformly` 只一行。可补：`Indeed, |\sum_j p_{ji}(1/g_j-1/h)|≤(c/n)\sum_j|1/g_j-1/h|=O(√Δ).` 以及 `∑_i|q_i-b|=O(n√Δ)`，从而给出总丢弃质量。这解释了为什么“平均”偏差可变成对每个 \(i\) 一致的误差。
4. **§7.3 特殊标签上界，TeX 877--906 / PDF 13。** 证明已有 \(Z_\omega^*\le Z^*(1+\omega/\alpha)^n\)。建议在 `For the opposite bound` 前明确：`Thus n^{-1}\log Z_\omega^*≤ n^{-1}\log Z^*+\log(1+\omega/\alpha)`, and combine its lower bound with \(z^*\le\log h+O(R)\); this is what makes the upper comparison one-sided. 否则读者容易从 Jensen 下界错误地反向解出 `∑log(G/g)`。
5. **§7.4 类别搬运与 \(m_i\)，TeX 949--1020 / PDF 14。** 第三稿已取消旧版 \(m_i≤1\) 的隐含用法；最好再写：
   `Write m_i^*=\sum_jw_{ij}/h_n=1-h_n. The target label categories have total mass w_{ij}/h_n; retaining common mass and splitting atoms changes at most \sum_{i\ne j}|\ell_{ji}-w_{ij}/h_n|+∑|a_i-h_n|=O(nR) mass of categories. Comparing full rectangles while keeping old ordinary sets fixed costs at most the total symmetric difference of the label categories; replacing ordinary values costs at most (1-h_n)|O_i\triangle O_i'|. These two estimates plus triangle inequality give d_n≤CR.`
   这里 \(i,j\) 的转置方向必须与文中 \(\ell_{ji},w_{ij}\) 对齐。

这些补写都不要求新不等式、修改假设或重做命题；其推导已在本审稿独立重算中闭合。若作者只做文字润色而未补 1–5，审稿人仍需自行补推；建议作为 minor revision 要求完成。

### L1（文献/引用定位，不是数学错误）

- 第三稿已补 Sinity *Clear rows*，并在 §1.2 正确区分逐值 load≤1/2、\(n\ge3000m\)、\(m=n-1\) 一般仍为猜想、\(\mathbb E\binom{u}{n-1}=nZ\)。我下载 v2 的 PDF/正文核对，这些句子和 Theorem 1.2/1.3 相符。
- 平均度 Theorem 7.2 的“\(δd\) 邻接数”限制是在无权等行模型中对每个 label 到另一个部的邻居数；\(δ=δ(c,ε)>0\) 独立于 \(n,r,d\)，不是普适绝对常数，也不是本稿任意实权模型的下降。文中这一层已经说清；不要把 δ 写成一个常数就称其为 pair budget 的直接推论。
- Hexagon URL 版本号、PDF 内部 Version、publication date 与 GitHub commit 已在第三稿参考文献分开写。当前 GitHub HEAD `e0293ec...` 比论文钉住的 `dfcb392...` 新；按日期/commit 看，第三稿的“Version 7/6/13”等对应固定 PDF，未混写。
- 文献细目仍可更准确：Sinity load Theorem 1 的原文是“almost every value”而不是字面逐点（有限正原子下等价）；Tang–Zhao 已有 Forum Math. Sigma 14 (2026) e157 的正式出处；Haxell–Wdowinski 的定理 11 号码核对的是 arXiv v1，最好固定版次或改成内容描述。这些均不改变主结论。
- 没有必要引用其他项目对固定素数 7 的平方自由覆盖、Nagy 猜想或官方 Erdős–Selfridge/Erdős #7 的结论；它们不解决本问题，也不被本稿解决。

## 4. 独立计算与作者证据

**作者程序。** 在隔离快照运行 `python3 -B research/strong_blockers_revision3/verify.py`，退出 0，末行 `FINITE CHECKS: PASS`；13 个文件 SHA-256 通过、四份输出逐字节匹配。`python3 -O` 被安全门拒绝（退出 1）。我读了四份程序与输出，并在 `AUTHOR_CHECKS_AUDIT.md` 核对附录 B 的 48,704 / 5,888 / 36 / 24 / 3,326,940 / 30 / 10,530 / 60,108 / 7,776 / 880 等数字。它们是固定种子、精确有理/整数的有限检查，不证明渐近量词；作者 README/Appendix B 也这么说。

**审稿人自写程序。** `independent_first_round_checks.py` 与 `independent_second_round_checks.py` 都在打开作者程序之前写成，覆盖：临界恒等式、平衡圆周构造与 (2.1)/AM-GM、360 个精确调行矩阵、5,000 个 KL 尺度、1,200 个单源 Bernoulli、256 个反向暴露图、400 个恢复系统；以及三部非均匀权反向暴露 800 图/1,124 个成功赋值/100,000 个阈值比较、条件化负对照、双命中与 \(L^0\le L^1\)、精确特殊标签展开、64 个零容量调行模式。全部通过，未发现满足题设的反例。详细数字和负对照见 `INDEPENDENT_COMPUTATION_REPORT.md` 与两份日志。有限检查不充当渐近证明，也没有覆盖 \(c>1/4\) 的未证恢复假设。

**证据等级更正（第二阶段敌意复核发现）。** 最初的 `independent_first_round_checks.py` 有两处测试设计误差：平衡圆周例把归一化 \(z=Z_w/h_n^n\) 错误地套用未归一化的 \(h_n^n\le z\le(n+1)h_n^n\)（正确为 \(1\le z\le n+1\)）；反向暴露初版只逐赋值断言、没有按事件求和（更正后为 2,304 个汇总阈值比较）。原程序/日志留作 `*_original.*`，修正版 `independent_first_round_checks.py` 和日志通过。含 `math.sqrt/log/exp` 的临界恒等式、平衡界和 5,000 个 KL 检查仅 `[numerical]`；360 个调行矩阵、1,200 个 Bernoulli、400 个恢复例的整数/有理检查才是 `[verified]`。这些缺陷不影响数学证明，也不把任何有限检查升格为渐近证明；详见 `ERRATA.md`。

## 5. 原创性、文献与价值

**可保留的原创贡献。**

1. 对**全体**任意有限非均匀空间、任意逐对质量预算、允许重叠与非对称的系统，在 \(0<c\le1/4\) 给出无条件精确指数极限 \(F_n(c)\to h(c)\)，尤其不是最大度/等权平均度模型的特例。
2. 以原乘积测度对称差 \(d_n\)（允许拆原子）给双侧定量稳定 \(k_c d_n^3-r_n\le z-\log h\le4d_n+r_n\) 与“\(Z^{1/n}\to h\iff d_n\to0\)”的等号刻画；Proposition 11 的逼近平衡标签族结构是实质工作。
3. 非对称平衡矩阵在完整 \(0<c<1/2\) 的一致率与 \(c_*=2e/(1+e)^2\) 相变。
4. Theorem 3 的 \(0<c\le1/2\) 部分横截集精确率下界（删 \(o(n)\) 整部），含 \(c=1/2\) 的 \(m\)-切片。

**不是首创的部分。** \(h(c)\) 根式函数已在 Sinity soft-conflict 环界的小参数出现；匹配多项式率 \(B(c)\)、反向阈值变换、Moser–Tardos 见证、输出熵、闭集多项式、二步流和普通恢复归纳都有先例。本文的新颖性在组装成一般硬预算系统的必要结构和定量结论，而不是宣称这些工具或函数本身首次出现。详见 `PUBLIC_LITERATURE_REVIEW.md`。

**最有力的拒稿理由（若必须找）：** 部分技术部件有先例，论文很长且常数/\(r_n\) 无有效速度，三次幂最优性未知；这些降低可读性和可计算性。它们不构成数学错误；“没有正式人类审稿”也不是拒稿理由。**最有力的支持理由：** 它解决了该一般模型上此前没有精确率/定量稳定的问题，且不依赖强最大度假设。综合判断为**高度有价值、数学上可发表**，而不是“正确但不值得发表”。

## 6. 英文与查重边界

英文总体流畅，量词/条件和 §8 的附加假设在该稿已谨慎。详细替换建议见 `ENGLISH_AUDIT.md`，其中只有 M1 是必须修；其余为 `removed parts`、`after its replacement`、`largest source`、`Use zero divergence...` 等精确化。17 页 PDF 已全页渲染查阅（联系页 `pdf_pages/contact_*.png`）并与 TeX 文本核对；没有 TeX 编译器，未重新排版。TeX/PDF 的编号、题目、引文和公式存在性已逐项核对；未发现不存在的式号或断引用。

## 7. 限制与交付

**已做：** 两阶段独立阅读/封存；作者验证；差异/结构比较；独立有理枚举和负对照；公开 arXiv/Hexagon/GitHub/Lean 检索；固定版本/历史审稿核对；两个不继承上下文子代理的独立复核及分歧整合（见 `ADVERSARIAL_REVIEW_INTEGRATION.md`）。

**未做/限制：** 无人类期刊同行评议；无 Lean 构建（本机无 Lean/Lake）；未重排 TeX/PDF（无编译工具）；未穷尽付费库、未索引手稿与全部 GitHub/Lean 项目；未独立重证 Appendix B 的两个外部恢复笔记的全文（只核对其固定快照中的定理陈述与在本文条件链中的使用）；未把外部笔记并入自足定理。绝对优先权 `[open]`。没有修改原稿、历史报告、证书或受跟踪文件，没有 commit/push/投稿/外发审稿材料。

**主要交付索引：**

- `FIRST_ROUND.md` / `FIRST_ROUND.sha256`：封存初判；
- `MATHEMATICAL_AUDIT.md`：逐命题重建；
- `REVISION_AUDIT.md`：第二稿到第三稿逐项修订；
- `INDEPENDENT_COMPUTATION_REPORT.md`、两份检查 `.py` 与日志：独立计算/反例搜索/负对照；
- `PUBLIC_LITERATURE_REVIEW.md`、`AUTHOR_CHECKS_AUDIT.md`、`ENGLISH_AUDIT.md`：文献、作者证据与英文；
- `ADVERSARIAL_REVIEW_INTEGRATION.md`、子代理报告：交叉复核与分歧处理；
- `ERRATA.md`：封存后新增信息；
- `MAIN_SESSION_SUMMARY.md`：可复制回主会话的中文摘要；
- `SHA256SUMS`：全部交付的终检清单。
