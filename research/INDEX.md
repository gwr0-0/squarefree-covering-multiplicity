# 研究交接总览 · 2026-12-25

仓库主问题的已接受结论以 [STATUS.md](../STATUS.md) 为准。这里区分已接受的平方自由覆盖结果、相关问题的研究稿和独立会话的审查记录。会话审稿不等同于期刊评审。各稿中的时间、优先权检索和“待审”状态仅对应当时版本。

## 当前待审对象

将 [审查任务](overlap_02815/REFEREE_TASK.md) 全文交给独立会话。第一轮只读[主证明](overlap_02815/PROOF.md)，其后查[旧方法限制](overlap_02815/OLD_LIMIT.md)和[复现说明](overlap_02815/README.md)。源文件与审稿包逐字节相同，[13 项清单](overlap_02815/SHA256SUMS)固定研究对象，审查任务单独保存。

在任意有限非均匀独立乘积中，逐对禁配质量至多为 \(c/n\)。新稿用唯一阻挡事件的联合概率证明全体子集满足 \(W(S)\le2|S|Z(S)\)，并给出下列计数下界。主证明 [proved]，计数的有限有理比较 [verified]。两套计数检查共享候选生成器，均作精确验算。尚待独立审稿和单独查新。

| \(c\) | \(Z(S)^{1/|S|}\) 下界，\(S\ne\varnothing\) |
|---:|---:|
| .272 | .827 |
| .280 | .818 |
| .2815 | .816 |

密度结论 \(d_{\rm crit}(K_n)\le1-.2815/n\) 对所有 \(n\ge2\) 给出书面证明。各行预算与底数不能交叉组合。新稿不能直接用于原问题中的高元禁盒。计数极值极限、星构造最优性及精确临界均为 [open]。

## 平方自由覆盖与单个例外模数

- 已接受的 \(p=7\) 一般覆盖下界已推进到维数 12。依次看[加权前缀](../artifacts/weighted_prefix/PROOF.md)、[联合前缀](../artifacts/joint_prefix/PROOF.md)、[切片证明](../artifacts/slice_n12/PROOF.md)和[数量松弛的限制](../artifacts/slice_n12/BUDGET.md)。维数 13 必须重新考虑全部前缀形状。\(r^*_\infty(7)\in\{4,5\}\) 仍为 [open]。
- [早期归约](horizon/review/REPORT.md)与[后续研究](stroud_implications/FINDINGS.md)讨论 HSW 的 \(\tau_5=r^*_\infty(7)\)、四个来源的 CRT 归约和用满四次的模数必须满足的加权条件。两套有限算术已复算，研究稿尚未提升为核心结论。
- [Stroud 外部研究审计](stroud_audit/STROUD_AUDIT_REPORT.md)与[主张台账](stroud_audit/CLAIM_LEDGER.md)记录 [computer-assisted] 结论和原生求值信任边界。版本历史更正见后续研究第 1 节。Stroud 的 \(\tau_7=6\) 限制仅模数 7 可以重复。这里没有把它赋给 \(r^*_\infty(7)\)。外部源码及 Lean 构建缓存不随仓库分发。
- [旧研究审稿勘误](referee_audit/ERRATA_AND_REVISED_FINDINGS.md)和[复核](referee_followup/FINDINGS.md)说明逐历史估计出错的原因。[修正补证](referee_audit/REPAIRED_D_PROOF_v2.md)取代已标作废的 v1。

## 大素因子覆盖

令 \(R_{\rm all}\le R_{\rm sf}\le R_{\rm pair}\) 为三个模型的最小统一模数重复上限，\(D_R=(p-R)/(p/\log p)-\log\log p\)。两篇研究稿的书面论证 [proved] 使用带余项素数定理，合得
\[
 \gamma-1\le\liminf D_R\le\limsup D_R\le\gamma-.003 .
\]
两个修订稿都保留了论文、源文件、回复和复算程序。原审查意见只适用于原稿。二阶极限及三模型是否分离仍为 [open]。

| 主题 | 被审源码与报告 | 后续版本 |
|---|---|---|
| 精确主项、构造及二阶窗口 | [原稿](theorem_d/rough_coverings.tex) · [审稿](theorem_d_referee/REFEREE_REPORT.md) | [修订 1](theorem_d_revision1/README.md) · [PDF](theorem_d_revision1/output/pdf/rough_coverings.pdf) |
| 双向删除及严格改进 | [原稿](second_order/two_sided.tex) · [审稿](second_order_referee/REFEREE_REPORT.md) | [修订 1](second_order_revision1/README.md) · [PDF](second_order_revision1/output/pdf/two_sided.pdf) |
| 固定延拓比的限制 | [证明](route_assessment/RATIO_LIMIT.md) | 仅限制指定的统一延拓比归纳 |

## 完全图路线的版本与审查

| 密度系数 | 证明与方法 | 审查及复核 |
|---:|---|---|
| .26，\(n\ge60000\) | [定向及双向删除](route_assessment/TRANSVERSAL.md) | [报告](transversal_referee/REFEREE_REPORT.md) |
| .271844506… | [英文稿](transversal_revision1/README.md) · [PDF](transversal_revision1/output/pdf/transversals.pdf) · [加权附注](transversal_revision1/notes/WEIGHTED.md) | [报告](harmonic_referee/REFEREE_REPORT.md) · [复核](harmonic_followup/REVIEW.md) |
| .271849169… | [调和参数优化](harmonic_followup/PROOF.md) | [联合审稿](stability_referee/REFEREE_REPORT.md) |
| .27185 | [低比集合](next_directions/STABILITY.md) · [星构造](next_directions/COUNTING.md) | [勘误复核](stability_followup/REVIEW.md) |
| .272 | [共同恢复余量及全部前缀](pair_0272/PROOF.md) | [审稿](pair_0272_referee/REFEREE_REPORT.md) · [复核与统计更正](pair_0272_followup/REVIEW.md) |
| .2815 | [重复阻挡与唯一阻挡](overlap_02815/PROOF.md) | [待独立审查](overlap_02815/REFEREE_TASK.md) |

## 复现与归档范围

从仓库根目录执行以下命令，研究脚本使用 Python 3.11 以上标准库，核心验证另需 NumPy。

~~~sh
python3 scripts/verify_core.py
python3 -B scripts/verify_research.py
python3 -B scripts/verify_research.py --all
~~~

第二条只复跑最新稿五个程序。第三条覆盖十组材料，包含第二条。输出核对依赖本机的浮点打印和确定种子随机流，跨平台差异需逐项分析。有限程序无法证明全部渐近推导或优先权。

仓库保留可读的稿件、精选审稿报告、勘误、短输出及版本清单。历史报告中提及的完整日志、审稿过程副本、外部源码和网页快照仅存于原机器的 .work/ 下。三份报告的本机绝对路径在归档副本中替换为占位符，另有一份导读更新了本地链接，均在文件头列出原摘要。旧补丁的上下文空格按原件保留。当前仓库不解决官方 Erdős–Selfridge / Erdős #7 问题。
