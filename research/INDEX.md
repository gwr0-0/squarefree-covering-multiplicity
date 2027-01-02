# 研究交接总览 · 2027-01-02

[独立横截集](#counting) · [平方自由覆盖](#squarefree) · [大素因子覆盖](#rough) · [复现](#replay)

仓库主问题的已接受结论以 [STATUS.md](../STATUS.md) 为准。这里区分已接受的平方自由覆盖结果、相关问题的研究稿和独立会话的审查记录。会话审稿不等同于期刊评审。各稿中的时间、优先权检索和“待审”状态仅对应当时版本。

<a id="counting"></a>
## 独立横截集的计数与临界密度

每部按给定的有限分布独立取一个值，两部之间的禁配质量至多为 $c/n$。记 $Z$ 为没有冲突的概率，$F_n(c)=\inf Z^{1/n}$。**存在性**问何时必有 $Z>0$，**计数**问这个概率最低能有多大。两者与平方自由覆盖里的高元禁盒分开研究。

### 最小计数与稳定性

先读 [*Minimum counts and stability for independent transversals under pairwise density bounds* 第四稿 PDF](strong_blockers_revision4/output/pdf/transversals.pdf) · [源码](strong_blockers_revision4/transversals.tex) · [复现方法](strong_blockers_revision4/README.md)。[第三稿独立 AI 辅助审查](strong_blockers_revision3_referee/README.md)建议小修。第四稿按[逐项回复](strong_blockers_revision4/RESPONSE.md)补写证明，保留原定理范围，尚未单独复审。

| 版本 | 审查与修订 |
|---|---|
| [第二稿](strong_blockers_revision2/README.md) | [审稿与勘误](strong_blockers_revision2_referee/README.md) · [第三稿回复](strong_blockers_revision3/RESPONSE.md) |
| [第三稿](strong_blockers_revision3/README.md) | [审稿](strong_blockers_revision3_referee/REFEREE_REPORT.md) · [审稿勘误](strong_blockers_revision3_referee/ERRATA.md) · [作者补查](strong_blockers_revision3_followup/FOLLOWUP.md) |
| [第四稿](strong_blockers_revision4/README.md) | [证明修改与证据范围](strong_blockers_revision4/RESPONSE.md) · [后续问题](../OPEN_PROBLEMS.md#related) |

审查程序的 400 个恢复样例均无禁边，调平函数还用终矩阵与自身计算了距离。补查加入实际禁边，冻结初始矩阵，在 5,313 个系统上核对 67,756 次恢复比较，并重放 424 个调平输入 [verified]。这些是有限测试，渐近结论依赖书面证明。

- **形式化基础（2026-12-30）：** [有限避让概率演算](transversal_formal/README.md)形式化了 `System`、`Z(S)`、逐对禁配预算、单调性、条件化恒等式、任意原子分裂（精化）不变性、并集界，以及条件化后其余部对的预算不变性。构建命令为 `cd research/transversal_formal && lake build TransversalFormal`；公理审计见 [CHECK.txt](transversal_formal/CHECK.txt)（[AxiomsAll.lean](transversal_formal/AxiomsAll.lean) 覆盖全部 29 条 theorem/lemma），与第四稿的对应见 [STATEMENT_AUDIT.md](transversal_formal/STATEMENT_AUDIT.md)。这只是有限底座，**没有**形式化恢复比、比较引理、标签族或 Theorem 1–3，也不改变任何论文证据标签。两轮独立干净上下文复核（含第二轮敌对性复核）均给出 **PASS WITH CORRECTIONS**（仅文档/归档精度），报告与处理见 [REVIEW.md](transversal_formal/REVIEW.md)、[RESPONSE.md](transversal_formal/RESPONSE.md)、[ADVERSARIAL_REVIEW.md](transversal_formal/ADVERSARIAL_REVIEW.md)、[ADVERSARIAL_RESPONSE.md](transversal_formal/ADVERSARIAL_RESPONSE.md)。

设 $h(c)=(1+\sqrt{1-2c})/2$，$c_*=2e/(1+e)^2$。下列结论均针对固定 $c$。

| 结果 | 适用范围与边界 |
|---|---|
| 定理 1、2 [proved] | $0<c\le1/4$ 时，一般系统有 $F_n(c)\to h(c)$。拆分原子后到平衡标签族的归一化禁配对称差距离趋零，当且仅当该列系统达到此指数率。三次幂下界的最优性和一致误差的有效速率仍为 [open]。 |
| 定理 3 [proved] | $0<c\le1/2$ 时，存在依系统选取的 $o(n)$ 个例外部，其余部的避让概率至少为 $h(c)^n\exp(-o(n))$。这只保证部分横截集。 |
| 命题 4 [proved] | 平衡构造族在 $0<c<1/2$ 上具有共同指数率，且在 $c_*$ 发生转变。一般系统在该点是否发生相同转变仍为 [open]。 |
| 命题 11 与第 8 节 [proved]，附加假设见第 6.1 节 | 固定 $1/4<c<1/2$，若存在正恢复比下界统一适用于所有充分大的规模、全部合规系统及全部子集，则到 $c_*$ 为止可得精确极限与稳定性。超过 $c_*$ 只推出 $\liminf F_n(c)>h(c)$。 |

结合下列 0.2815 稿定理 1 的额外输入，取 $\alpha=0.437$，第 8 节将精确率和稳定性延伸到 $c\le0.2815$，充分大规模下的稳定性上界系数改为 $\alpha^{-2}$。第四稿的自足证明到 $1/4$。

### 另行研究的存在性与恢复比

- **已审原稿**　[.2815 原件](overlap_02815/PROOF.md)与[固定清单](overlap_02815/SHA256SUMS)保留不动。先读[审稿报告](overlap_02815_referee/REFEREE_REPORT.md)和[复核勘误](overlap_02815_followup/REVIEW.md)。[小修副本](overlap_02815_followup/revision/PROOF.md)说明了先截断再用凸性，以及退化方向的处理。对全部 $n\ge2$ 有 $d_{\rm crit}(K_n)\le1-.2815/n$。书面证明 [proved]，计数末段有理数比较 [verified]。在 $c=.272,.280,.2815$ 下原稿分别保证计数底数至少为 $.827,.818,.816$。
- **后续未审稿**　[联合余量](joint_slack/PROOF.md)将全规模存在性系数推进到 $17/60$，[计数](joint_slack/COUNTING.md)在这一预算下给出 .815。[三重阻挡](blocker_tails/APPLICATION.md)处理 $n\ge23000$ 的 .2835，未把 .815 推到这个预算。另见[余量恒等式](overlap_02815_followup/revision/SLACK.md)和[阻挡次数](blocker_tails/STRUCTURE.md)。后续稿的证据标签对应作者书面推导及有限核算，未获独立审查。

### 固定预算的早期工作与受限模型

下表回顾 $c=1/4$ 的早期路径。新稿直接处理一般系统。后三行的下界仍只适用于相应子类。

| 适用范围 | 结论与来源 |
|---|---|
| 一般系统 | [早期计数稿](joint_slack/COUNTING.md)给出有限规模的 $F_n(1/4)\ge .8475$。[对称构造](exclusive_stability/CONSTRUCTION.md)给出渐近上界。第四稿定理 1 确定极限为 $(2+\sqrt2)/4\approx.853553$。 |
| 只允许普通值与标签冲突，每部按原始质量加权的标签目标数一致有界 | [标签模型](literature_counts/LABEL_FULL.md)第 7 节给出该类极小底数的极限 $(2+\sqrt2)/4$。一般公式在 $0<c\le2e/(1+e)^2$ 内为 $h(c)=(1+\sqrt{1-2c})/2$。 |
| 每个取值对任一其他部的最大冲突概率一致趋零 | [外部定理的换算](literature_github/DIFFUSE.md)给出该类尖锐底数 $64/(27e)\approx.872011$，依赖 Sinity 定理 7.2。 |
| 对每部全部取值，涉及的目标部数的期望至多为正整数 $D=o(\sqrt n)$ | [目标数附注](literature_github/TARGETS.md)给出底数趋于 1。此处普通值也受限。 |

第四稿第 7 节从重复阻挡损失推出近极值系统的普通值与标签划分。[小预算稳定性](exclusive_stability/SMALL_C.md)及其[删除估计](exclusive_stability/PROOF.md)处理的是 $c\downarrow0,\ nc\to\infty$。该极限中的二阶展开不能直接用于固定 $c=1/4$。另一条存在性路线见[极小无横截集的树优化](literature_wide/TREE.md)，需要恰有 $n-1$ 个非平凡完全二部连通分量。

### 查新与归属

1. [论文与引用检索](literature_counts/REPORT.md)和[匹配多项式基线](literature_counts/BASELINES.md)区分总概率、每部底数和计数的上下界。后者第 3 节更正早期审稿比较。
2. [扩展查新](literature_wide/REPORT.md)及[模型换算](literature_wide/BRIDGES.md)涉及单冲突着色、团密度与协作着色。
3. [GitHub 和未评审材料](literature_github/REPORT.md)列出[固定来源](literature_github/SOURCES.tsv)和证明核查边界。平均负载底数 $\sqrt e/2$ 已有明确出处。[软冲突比较](literature_github/SOFT.md)说明了根式和二阶系数的重合及假设差异。检索结论为 [searched]，优先权 [open]，未独立构建外部 Lean 工程。
4. [英文第二稿审查时的查新](strong_blockers_revision2_referee/LITERATURE_REVIEW.md)另核对了 Sinity 的《Clear rows》等公开手稿。其逐值负载条件与本文的逐对禁配质量约束不同。
5. [第三稿审查时的查新](strong_blockers_revision3_referee/PUBLIC_LITERATURE_REVIEW.md)核对同一逐对预算下的计数、极值结构和方法前身。第四稿更新了出处及版本说明。

<a id="squarefree"></a>
## 平方自由覆盖与单个例外模数

**从 7 开始的十三维问题**　[S6f](../STATUS.md#s6f) 给出[五个模数至少使用十九个余数类的必要条件](rstar7_n13/PROOF.md)，排除 326 种填满的 $xy,xz$ 形状中的 244 种。只缺一个模式时还有 9 种候选。[固定三坐标检验](rstar7_n13/LIMIT.md)在十二维仍能处理所有前缀，从十三维起有具体前缀让这一检验失效。[S6g](../STATUS.md#s6g) 进一步证明，任意十三个不小于 7 的素数若容许四次覆盖，必须包含从 7 到 43 的所有素数，且[七个模数合计至少使用 27 个余数类](rstar7_alphabets/PROOF.md)。[S6h](rstar7_seven/PROOF.md) 在标准网格上证明模 77 的四类必须全部有效。七模式只剩两种形状，其中分散在两个 $x$ 值的情形只剩 28 个完整前缀代表。[S6i](rstar7_prefix_i/PROOF.md) 对八模式的困难前缀 I 保留九份平面列表的分块计数，证明 $x4,x5,x6$ 中至少两个盒子取 $x=2$。一般十三维覆盖仍为 [open]。

**2026-12-31 · 从 11 开始的平方自由覆盖**　[结论与证据范围](../STATUS.md#s7)

| 研究对象 | 已知结论 | 依据 |
|---|---|---|
| 一般覆盖 | $r^*_{11}(9)=r^*_{11}(10)=7$。任意六次可容许族在这两维的自由盒中分别至少漏掉 47,099,867 和 101,630,015 个点。 | [漏点下界](rstar11_r6_boundary/PROOF.md) · [九维七次覆盖](../artifacts/p11r7n9/FINDINGS.md) |
| 固定七维的 720 个盒子 | 保留全部盒子并只添加涉及新坐标的盒子，直到十四维仍无法覆盖。 | [原始构造](rstar11_r6_base/REPORT.md) · [延拓限制](rstar11_r6_boundary/PROOF.md#4-指定七维前缀的延拓) |
| 三坐标比较 | 从十一维起，存在合法前缀使指定比较值始终大于 1。任意总重为正的非负权重、尾部顺序与固定实阈值都无法用该式排除这个前缀。 | [适用范围与证明](rstar11_r6_boundary/LIMIT.md) |

一般六次覆盖的首个开放维数为 11。极限范围仍为 $5\le r^*_\infty(11)\le7$。运行 `python3 scripts/verify_core.py` 可复核这三项结论的整数证书。

- **2026-12-30 更新（有限上界）：** 新包 [rstar13_rstar17_finite](rstar13_rstar17_finite/README.md) 归档显式覆盖与精确有限值：$p=13$ 的 42 盒四维覆盖给出 \(r^*_\infty(13)\le10\)，$p=17$ 的 52 盒三维覆盖给出 \(r^*_\infty(17)\le13\)；同时证明 \(r_{13}^*(3)=11\) 和 \(r_{17}^*(3)=13\)。下界仍来自阶梯记录，故 \(6\le r^*_\infty(13)\le10\)、\(7\le r^*_\infty(17)\le13\)。包内含见证、独立穷举验证器与报告；CP-SAT 的可/不可行状态和阶梯 $H$ 网格探测只列为搜索边界，不作为排除结论。
- **2026-12-30 更新（$p=11$ 构造种子）：** [rstar11_r6_base](rstar11_r6_base/REPORT.md) 归档一个经独立精确枚举核对的 \(r=6,n=7\) 部分覆盖：720 盒、6,481,571 个洞（自由盒 48,923,875 点），每个非单点方向恰六盒。它仍不是覆盖，不改变上界。
- **2026-12-30 更新：** 新包 [p7_allslab_threshold](p7_allslab_threshold/README.md) 归档条件性 all-slab 阈值结果：若 \(9s_T\le p_T\)，则 \(P_T(12,4)\) 不存在。这覆盖全部 495 个四坐标目标与 106/220 个三坐标目标；再用精确和 S6b 与固定 S6d 支撑补排 10 个纯尾三元组和 33 个单前缀坐标三元组，共 **149/220** 个三坐标目标被排除，余 71 个。包内包含证明、独立审计（PASS WITH CORRECTIONS）与可复算脚本；依赖已接受的 S6b/S6d、严格 all-15 修复的 S12 census 与 refined stage-4 transfer。独立审计确认以上论证不使用被撤回的 all-220 填充选择，并记录了 4 项精确修正（含 \(\{3,4,9\}\) 的等号情形和 5 个依赖 S14 的 \(k=1\) 三元组）。主问题仍为 \(4\le r^*_\infty(7)\le5\) `[open]`，没有一般 \(Q_{13}\) 4-覆盖的排除。

- **2026-12-29 更新：** $P(12,4)$ 的原 robust-only 验证器在 depth-4 使用了不足的 any-allocation 量词；严格全十五 allocation 审计发现 106 个 $(E,q)$ 分支未闭合。基于合法的 $y4/z4$ 计数精化第一阶 S6d 不等式、20 张合法整数表和 4 张补充稳健表，严格全十五、全 458-root census 重新得到 `missing=0`。见[P12 修复包](../research/rstar7_p12_exclusion_repair/REPORT.md)与独立的[审计](../research/rstar7_p12_exclusion_repair/AUDIT.md)；旧包 [rstar7_p12_exclusion](../research/rstar7_p12_exclusion/REPORT.md) 仅保留为历史数据/证明。新的结构边界见[第三轮结构包](../research/p7_structural_round3/REPORT.md)：任意 singleton-free $Q_{12}$ 4-可容许族至少有 $485{,}406{,}225$ 个洞（只在 singleton-free 作用域内；见 [S14](../STATUS.md#s14)），并在 $Q_5=(5^5)$ 上给出满足完整 R6、TLD、支撑闭和 TI 但 M1 不可行的 toy 反例。主问题仍为 $4\le r^*_\infty(7)\le5$ `[open]`。
- **2026-12-28 更新：** 有限的四坐标平板目标 $P(12,4)$ 的首次 robust-only census 声称完全排除（439 张 robust exact S6d 指定点表、458 个四边根、`missing=0`）；该验证器的 any-allocation 量词已由 2026-12-29 修复包取代，主结论在修复后仍成立。新的全 $n$ 必要条件——一元 Hall 负载、残余松弛与高元支撑传播、二元多项式 orientation——及其非容量含义/边界见[第二轮结构包](../research/p7_structural_round2/REPORT.md)。
- 已接受的 $p=7$ 一般覆盖下界已推进到维数 12。依次看[加权前缀](../artifacts/weighted_prefix/PROOF.md)、[联合前缀](../artifacts/joint_prefix/PROOF.md)、[切片证明](../artifacts/slice_n12/PROOF.md)和[数量松弛的限制](../artifacts/slice_n12/BUDGET.md)。维数 13 必须重新考虑全部前缀形状。$r^*_\infty(7)\in\{4,5\}$ 仍为 [open]；近期的末坐标、roof、reload 与 block-lift 结构界及纠错见[结构总结](../research/p7_recent_structural/REPORT.md)。$p=11$ 有新的[显式 7-可容许覆盖（$n=9$，1,848 盒，340 方向）](../artifacts/p11r7n9/FINDINGS.md)，故 $5\le r^*_\infty(11)\le7$（先前的 $r=8,n=4$ 上界 8 被超越）。修正为六元 x-degree 后的[完整扫描](../research/rstar11_six_tuple/REPORT.md)重新验证无 5-覆盖 for $n\le32$ 及 $r_{11}^*(5)\in\{7,8\}$；[$\kappa=2$ 联合证书](../research/rstar11_n33_joint/REPORT.md)、[$n=34$ 的 34,085 个形状类证书](../research/rstar11_n34_joint/REPORT.md)与新的[$n=36$ 闭合包](../research/rstar11_n35_n36/REPORT.md)在继承的精确基线上排除 $n\le36$ 的 5-覆盖，故 $r_{11}^*(n)\ge6$ 对 $n\le36$ 成立（作用域见该包）。原“仅 6 个例外度对”的旧证明仍然**撤回**，结论由新方法重新建立。
- [早期归约](horizon/review/REPORT.md)与[后续研究](stroud_implications/FINDINGS.md)讨论 HSW 的 $\tau_5=r^*_\infty(7)$、四个来源的 CRT 归约和用满四次的模数必须满足的加权条件。两套有限算术已复算，研究稿尚未提升为核心结论。
- [Stroud 外部研究审计](stroud_audit/STROUD_AUDIT_REPORT.md)与[主张台账](stroud_audit/CLAIM_LEDGER.md)记录 [computer-assisted] 结论和原生求值信任边界。版本历史更正见后续研究第 1 节。Stroud 的 $\tau_7=6$ 限制仅模数 7 可以重复。这里没有把它赋给 $r^*_\infty(7)$。外部源码及 Lean 构建缓存不随仓库分发。
- [旧研究审稿勘误](referee_audit/ERRATA_AND_REVISED_FINDINGS.md)和[复核](referee_followup/FINDINGS.md)说明逐历史估计出错的原因。[修正补证](referee_audit/REPAIRED_D_PROOF_v2.md)取代已标作废的 v1。
- **2026-12-26 查新**：[平方自由盒覆盖查新报告](literature_squarefree/REPORT.md)（[查询日志](literature_squarefree/QUERIES.tsv) · [关键来源](literature_squarefree/SOURCES.tsv)）。211 组查询式覆盖 arXiv、Crossref、zbMATH、OpenAlex、GitHub 与公开网页；结论为 [searched]，绝对优先权仍 [open]。最接近的是 HSW 的 $\tau_p$ 单素数重复模型、KKL 的一般有界重数定理和 Balister–Walker Mackay 的 $M$-覆盖；未发现本仓库核心数值、区间和有限证书的公开先例。引用时必须继续区分 $r^*_\infty(p)$ 与 $\tau_p$；SCAL 比较引理现已在 Lean 中验证。
- **SCAL 审稿、Lean 形式化与证据状态（2026-12-29；极值定义 2027-01-02）**：[独立审稿报告](scal_review/REPORT.md)（ACCEPT WITH CORRECTIONS）、[Lean 形式化目录](scal_formal/README.md)和[证据状态审计](scal_review/EVIDENCE_STATUS_AUDIT.md)。审稿把 SCAL 归属于 arXiv:2611.15110v1 §2 的失真比较（Lemma 2.1、Lemma 2.5、Theorem 2.6）加 $r$-重复计数改写，不是原文直接定理；同时补出自由盒归一化、$c>2$ 延拓和 S1 所用整盒变体。归一化后的自由盒与整盒 SCAL、任意 $B_n(p)$ 覆盖到自由盒的归一化/恢复两个方向（§1.1）、存在性等价以及直接推论 `scal_of_cover` 已在 Lean 4.37.1 中证明（无 `sorry`，公理仅 `propext`、`Classical.choice`、`Quot.sound`）。2027-01-02 新增 [Extremal 定义与基本定理](scal_formal/EXTREMAL_NOTES.md)：连续素数索引、$r_p^*(n)$ 与 $r^*_\infty(p)$ 的定义、极值存在性、覆盖提升单调性、最终稳定与极限收敛均已在 Lean 中检查。证据状态审计据此撤回 S1、S3、S4、S6、S7、S8 的 “conditional on SCAL” 限定：`[proved]` 标签不变，`using SCAL` 现在指内部 Lean 已验证定理。下游有理数/尾部证书以及从 $U_n<1$ 推出具体数值界的 Lean 形式化**尚未完成**，不宣称全机器检查。

<a id="rough"></a>
## 大素因子覆盖

令 $R_{\rm all}\le R_{\rm sf}\le R_{\rm pair}$ 为三个模型的最小统一模数重复上限，$D_R=(p-R)/(p/\log p)-\log\log p$。两篇研究稿的书面论证 [proved] 使用带余项素数定理，合得
$$
 \gamma-1\le\liminf D_R\le\limsup D_R\le\gamma-.003 .
$$
两个修订稿都保留了论文、源文件、回复和复算程序。原审查意见只适用于原稿。二阶极限及三模型是否分离仍为 [open]。

| 主题 | 被审源码与报告 | 后续版本 |
|---|---|---|
| 精确主项、构造及二阶窗口 | [原稿](theorem_d/rough_coverings.tex) · [审稿](theorem_d_referee/REFEREE_REPORT.md) | [修订 1](theorem_d_revision1/README.md) · [PDF](theorem_d_revision1/output/pdf/rough_coverings.pdf) |
| 双向删除及严格改进 | [原稿](second_order/two_sided.tex) · [审稿](second_order_referee/REFEREE_REPORT.md) | [修订 1](second_order_revision1/README.md) · [PDF](second_order_revision1/output/pdf/two_sided.pdf) |
| 固定延拓比的限制 | [证明](route_assessment/RATIO_LIMIT.md) | 仅限制指定的统一延拓比归纳 |

## 完全图路线的版本与审查

| 密度系数 | 证明与方法 | 审查及复核 |
|---:|---|---|
| .26，$n\ge60000$ | [定向及双向删除](route_assessment/TRANSVERSAL.md) | [报告](transversal_referee/REFEREE_REPORT.md) |
| .271844506… | [英文稿](transversal_revision1/README.md) · [PDF](transversal_revision1/output/pdf/transversals.pdf) · [加权附注](transversal_revision1/notes/WEIGHTED.md) | [报告](harmonic_referee/REFEREE_REPORT.md) · [复核](harmonic_followup/REVIEW.md) |
| .271849169… | [调和参数优化](harmonic_followup/PROOF.md) | [联合审稿](stability_referee/REFEREE_REPORT.md) |
| .27185 | [低比集合](next_directions/STABILITY.md) · [星构造](next_directions/COUNTING.md) | [勘误复核](stability_followup/REVIEW.md) |
| .272 | [共同恢复余量及全部前缀](pair_0272/PROOF.md) | [审稿](pair_0272_referee/REFEREE_REPORT.md) · [复核与统计更正](pair_0272_followup/REVIEW.md) |
| .2815 | [重复阻挡与唯一阻挡](overlap_02815/PROOF.md) | [原审查任务](overlap_02815/REFEREE_TASK.md) · [审稿](overlap_02815_referee/REFEREE_REPORT.md) · [修订](overlap_02815_followup/revision/README.md) |
| $17/60$ | [截断权重、共同恢复与前缀](joint_slack/README.md) | 未独立审查 |
| .2835，$n\ge23000$ | [三重阻挡](blocker_tails/README.md) | 未独立审查 |

<a id="replay"></a>
## 复现与归档范围

从仓库根目录执行以下命令，研究脚本使用 Python 3.11 以上标准库，核心验证另需 NumPy。

~~~sh
python3 scripts/verify_core.py
python3 -B research/strong_blockers_revision4/verify.py
python3 -B scripts/verify_research.py --counts
python3 -B scripts/verify_research.py
python3 -B scripts/verify_research.py --all
~~~

第二条单独复跑第四稿。第三条执行第四稿、第三稿审查及作者侧补查共八项程序。第四条沿用默认的 .2815 小修副本五项检查。第五条执行已登记的全部 24 组、66 项程序，包括第二至第四稿和两轮审稿。独立计数证书只以 --verify 模式读取。输出核对依赖本机的浮点打印和确定种子随机流，跨平台差异需逐项分析。有限程序无法证明全部渐近推导或优先权。

仓库保留可读的稿件、精选审稿报告、勘误、短输出及版本清单。历史报告中提及的完整日志、审稿过程副本、外部源码和网页快照仅存于原机器的 .work/ 下。部分报告归档时替换本机绝对路径、更新链接或去除行尾空白，改动过的归档副本在文件头列出原摘要。三轮查新保留原始索引的空字段。历史文档中 .work/joint_slack/review/ 对应本目录的 joint_slack/，其余本轮归档研究包沿用各自目录名。旧补丁的上下文空格按原件保留。2026-12-31 对研究报告中重复的范围声明做过编辑性清理，记录见 [scope_cleanup/AUDIT.md](scope_cleanup/AUDIT.md)；未改动 `docs/originals/` 或任何数学内容。
