# 两个干净敌意子代理复核的整合记录

按用户要求启动两个**不继承父会话上下文**的 `subagent`（不是 fork）：

- `clean-math`: 先独立读固定英文稿，再核查 `REFEREE_REPORT.md` 的数学与量词。报告：`adversarial_review/clean_math/REPORT.md`。
- `clean-evidence`: 核查作者/审稿人程序、日志、版本、文献、原创新和文本。报告：`adversarial_review/clean_evidence/REPORT.md`。

两者均只读原有材料，只写各自的 `REPORT.md`；未改稿、未改封存件、未 commit/push。两份报告均维持 **数学核心通过、稿件建议 Minor revision**；未发现任何定理的新反例或 critical/major 数学错误。它们发现的是本轮审稿报告自身的局部错误，已按下列方式处理。

## 1. 接受的数学/证据更正

| 来源 | 问题 | 处置 |
|---|---|---|
| clean-math A | 本报告 §3.4 把原稿 Lemma 7 的**正部** Cauchy–Schwarz 误补成绝对值；作者只有 \(E D_i^t\le b_i+o(1)\)，没有下界。绝对值结论为假。 | 接受；`REFEREE_REPORT.md` 已改为 \((D-b)_+\le|D-ED|+(ED-b)_+\) 的两步。作者 Lemma 7 原断言正部，不受影响。 |
| clean-math B | §3.2 建议直接由 \(z^*\le\log h+O(R)\) 和 Jensen 下界回代，漏了 \(Z^*_\omega\le Z^*(1+\omega/\alpha)^n\) 上界，补写方向不完整。 | 接受；最终报告和 `ENGLISH_AUDIT.md` E6/E7 已加入特殊标签上界。作者原稿本有该界（TeX 846–847）。 |
| clean-evidence F1 | 报告/英文审计引用了不存在的公式号：把 omission (5.3) 写成 (5.4)，Jensen 显示没有 (7.8)/(7.9)，把 (7.2) 误写 (7.4)，(6.1) 误写 (1.4)，并虚构 Appendix A 的 (A.1)。 | 接受；所有现行报告已改为固定 PDF 的实际编号或描述性指代。封存 `FIRST_ROUND.md` 不改，在 `ERRATA.md` 说明其 (5.4) 应读作 (5.3)。这是报告编辑错误，不是作者稿错误。 |
| clean-evidence F2 | stability 模式数是每部 2 个普通值+1 vacancy，\(3^n\)，不是 \(2^n\)。 | 接受；`AUTHOR_CHECKS_AUDIT.md` 已改。10,530 数字与代码一致。 |
| clean-evidence F3 | 48,704 不是全由 729×64；还有三环/四部附加实例。 | 接受；已拆成 729×64=46,656 + 两个三部特例各512 + 一个四部特例1,024。 |
| clean-evidence F4 | 原 phase2 “负对照”只是断言 \(1/2>1/4\)，不是实现级测试。 | **已实际实现变异检查并重跑脚本**：把每个 \(u_i^{\kappa_i-1}\) 改成 \(u_i^{\kappa_i}\)，在 1,115,136 次比较中得到 76,864 个反例；JSON/日志已更新。报告措辞随之改写。 |
| clean-evidence F5 / clean-math F6 | “冲突质量 \(h_n\)”不等于 Sinity Theorem 7.2 的**每行邻居数**条件；δ 依赖 \(c,\varepsilon\)，不是绝对常数。 | 接受；`LITERATURE_REVIEW.md`/报告已改：Theorem 7.2 处理等行长无权图并限制 neighbour count；本稿允许任意实数权重；等原子化下标签的局部门数/平均度比仍为正常数（约 \(h_n/c\)），不能取小 δ。英文 E1 的 “absolute constant” 改成 \(\delta=\delta(c,\varepsilon)>0\)，独立于 \(n,d,r\)。 |
| clean-evidence F7 | 只有 KL 用高精度浮点不准确；Jensen 比较也用 IEEE-754 double。 | 接受；改成“涉及 log 的比较使用 double 并留 1e−12 或 2e−12 容差”，概率与有理权重仍为精确 Fraction。 |
| clean-evidence F8 | “六组查询”与实际九个 `arxiv_query_*.xml` 不符。 | 接受；改成九组查询文件，按主题六类，部分零命中只用于排除。 |
| clean-evidence F9 | Clear rows 的 \(P\ge2^{1-n}\) 不能称为已证 Theorem1.2 的直接推论。 | 接受；已改为“若补证 \(m=n-1\) 的 \((C_{n-1})\) 才得……；已证 \(n\ge3000m\) 范围不含 \(m=n-1\)”。 |
| clean-math D / E | 摘要对 §8 范围写成整个 \(c>1/4\) 的 exact limit，易夸大；阈值 “1/\(u_i\)” 是笔误。 | 接受；摘要改为 \(c\le c_*\) 精确极限/稳定性、\(c_*<c<1/2\) 严格下界；阈值改为“在 \(U_0\) 上取1、在外取 \(u_i\)”。 |

## 2. 不接受的一项建议

`clean-math` 的 C 建议在 Lemma 12 前补一个“入边质量 \(P_i^{\rm in}\)”的 \(L^1\) 控制。该建议不是必需，已拒绝：

\[
D_i'=D_i^*+r_i,\quad r_i=\frac12\sum_{j\ne i}\left(\frac cn-P_{ij}-P_{ji}\right)\ge0,
\]
\[
\sum_i r_i=b(n-1)-\sum_iD_i^*=O(nR),\qquad
\sum_i|D_i'-b_n|\le\sum_i|D_i^*-b_n|+\sum_i r_i=O(nR).
\]

所以用 (7.4) 已足够。我已在最终报告 §3.7 增加这句展开，避免读者误判为缺口。`clean-math` 的其余 A/B/D/E 均已接受。

## 3. 对最终裁定的影响

- 没有改变任何 Theorem/Lemma 的状态或依赖图；
- 没有改变“数学核心通过”或作者稿 **Minor revision**；
- 改动只涉及审稿报告自身的补写、编号、计数描述和证据措辞；
- 修正后的 `REFEREE_REPORT.md`、`ENGLISH_AUDIT.md`、`LITERATURE_REVIEW.md`、`VERSION_AUDIT.md`、`AUTHOR_CHECKS_AUDIT.md`、`MAIN_SESSION_SUMMARY.md`、`ERRATA.md` 才是最终活文件；`FIRST_ROUND.md` 仍按原 hash 封存，错误编号在 `ERRATA.md` 说明；
- 新的 phase2 负对照数字 76,864 与重跑日志已进入最终证据。
