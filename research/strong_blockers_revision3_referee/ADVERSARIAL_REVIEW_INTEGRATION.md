# 两个不继承上下文子代理的敌意交叉复核与分歧处理

## 1. 执行方式

按用户要求，通过普通 `subagent`（不是继承父上下文的 `subagent_fork`）启动两个独立、敌意、只读审稿代理；它们开始时没有本会话的对话上下文，只收到固定路径、任务与独立工作区。两者均在写完自己的独立报告之后才读 `FIRST_ROUND.md`。

- `clean-math-rev3`：攻击数学证明、量词、构造反例、复核独立计算。报告在
  `adversarial_review/clean_math_rev3/REPORT.md`（另有 `INDEPENDENT_REPORT.md`, `DISAGREEMENT.md`, `independent_checks.py`, `reverse_exposure_check.py` 及输出）。
- `clean-evidence-rev3`：攻击计算证据、版本一致性、旧意见修订、文献/原创性。报告在
  `adversarial_review/clean_evidence_rev3/REPORT.md`（另有自己的 diff、结构比较、重放输出与副本）。

它们都只写各自目录，没有改固定稿、`FIRST_ROUND.md`、历史审稿或受跟踪文件，没有 commit/push。两份报告均保留原文；本文件只做交叉整合。不是人类期刊审稿。

## 2. 两个代理的独立结论

### 数学代理

- 从第三稿独立重建 Proposition 4、Lemma 5–10、Proposition 11、Lemma 12、Theorems 1–3、§8 条件 Remark、Appendix A；逐项均判 `[proved]`（Prop11/Remark 明示的 \(\mathcal R(c)\) 条件保留，Appendix A 依赖外部 Scott–Sokal/Csikvári–Nagy 判据）。
- 未发现反例、未发现需要实质补证的新缺口；最薄弱仍是 §7.4 类别质量到 \(d_n\) 的对称差计量、Lemma 7 短环/Efron–Stein 逆推、Lemma 6 两支连续性。
- 独立有限检查全部通过：30 个平衡系统精确子集、\(n=3,q=4\) 的 4,913 个 Lemma9 系统、689 个精确调行矩阵、47,050 个 §7.4 代数网格点、185,344 个 Lemma8（K=2/3）阈值实例；另有少量浮点迭代 sanity（只 `[numerical]`）。
- 数学建议 **Minor revision**；未做文献优先权判断，优先权留 `[open]`。

### 证据/版本/文献代理

- 独立重放 `verify.py`：退出 0，13 摘要通过，四个 `.txt` 逐字节匹配；重算 Appendix B 的 ten numbers（48,704=729·64+2·512+1024、5,888=9·512+2·512+256、3,326,940=2(2·7^7+4^7)、60,108 等）全部正确。四个作者程序无浮点（整数/`Fraction`），是可靠的有限 `[verified]` 证据，但不证明渐近。
- 独立结构比较：第二稿/第三稿的 3 theorems +2 propositions +7 lemmas +Remark、§6.1 `quote` 正文逐字相同；21 个 diff hunk 没有改陈述/依赖/公式编号，只新增 `\label{boundary}`。旧审稿的 6 项实质修改在第三稿逐式重建后均成立；无新错误/隐藏假设。
- 文献独立核对：五篇 Sinity 的 Hexagon record version、PDF 内部 Version、日期、GitHub 提交要分开；`load` URL v4/PDF v7、`clear` v2/v6、`average` v8/v13、`soft` v2/v2、`two` v1/v2。最强外部定理仍因假设不同/结论更弱不能推出本稿。没有发现同假设的 arXiv/Hexagon/GitHub/Lean 结果；优先权 `[open]`。
- 推荐 **Minor revision**。未发现可拒稿的数学错误或直接压制优先权的外部定理。
- 它额外指出：`TZ` 已有正式 Forum Math. Sigma 14 (2026) e157 出处，`HW` 的 Theorem 11 是 arXiv v1 的编号，Sinity load Theorem1 是“almost every value”措辞；这些均属文献表述建议，不是数学错误。

## 3. 对封存第一轮及主报告的工作性更正

两个代理都独立确认第一轮对“TeX 929 把 Lemma6 的 \(\sum\log g_i\ge n\log h\) 误引为 (7.4)”的发现；数学代理起初漏报、读第一轮后承认第一轮正确。以下更正全部进入 `ERRATA.md`/活报告，未改 `FIRST_ROUND.md`：

1. **审稿人最初独立程序的测试设计缺陷（接受）**：`check_balanced_rate` 把归一化 \(z=Z_w/h_n^n\) 错误地检验成 \(h_n^n\le z\le(n+1)h_n^n\)（正确 \(1\le z\le n+1\)），且用 float；`check_reverse_exposure_exhaustive` 初版没有把同一事件的多个先前赋值相加。修正脚本重新运行（2,304 个汇总阈值比较），原脚本/日志保留为 `*_original.*`；这些检查只能按 `[numerical]` 或修正后的精确有限检查记账。它降低第一轮“有限检查全部精确通过”的措辞强度，不改变数学裁定。
2. **\(A'=2\) 括注（接受）**：第一轮写 \(A'=2\) 违反因 \(uc<1\)；准确所需是 \(2uc<1\)（从 \(u\le1,c<1/2\)）。原结论正确。
3. **(5.2) 因子（接受为澄清）**：对 \(i\in U_0\)，(5.2) 右边的全 \(i\) 乘积还含 \((g_i+\lambda_i-\xi)^{-1}\ge1\)。原式方向是 \(\le\)，所以是放宽后的正确上界；应在正文说明“放宽”，不是漏洞。
4. **\(b\) 与 \(b_n\)（接受为记号精确化）**：§7.1 的 incoming/outgoing 目标 ideal 是 \(b_n=b(1-1/n)\)，与 \(b\) 差 \(b/n=O(1/n)=o(\sqrt\Delta)\)，所有后续 O(R) 结论不受影响；建议统一写 \(b_n\)。
5. **外部审稿清单的“67项”（评级为未复核）**：`RESPONSE.md` 引用的“审稿清单 67 项”及嵌套清单在本 RUN 不存在；本 RUN 仅有第二稿审稿包 9 行清单、作者包 13 行清单。可能属于更早额外审稿 ZIP，不能在本任务材料中当作已核实。本任务自己的证明/证据不依赖该声称。

## 4. 是否存在实质分歧

- **无数学结论分歧。** 两位独立代理和主审均判核心 `[proved]`、无新反例、无实质未闭合证明、**Minor revision**；仅证据等级/文字更正。
- **无原创性相反判断。** 两个方向的独立检索均支持“未找到同假设直接推出”；证据代理强调不能把“未搜到”当绝对首次，主审接受，优先权 `[open]`。
- **未解决但已分类的问题：** 原稿的三处主要“薄弱但不缺”为 Lemma 6 小根连续支选择、Lemma7 短环/Efron–Stein、§7.4 类别质量对称差；它们不改数学状态。外部恢复 \(c>1/4\)、\(r_n\) 有效速率、三次幂最优、\(c=1/2\) 全填存在仍是 `[open]`，不应为了给建议而强求。

## 5. 整合后裁定

两位子代理的证词使最终报告保留 **数学正确、原创新增、Minor revision**；同时把第一阶段审稿程序的有限检查证据做向下更正，并补充一处 \(b/b_n\) 记号、文献版本/TZ 正式出处等编辑建议。没有因子代理意见撤回任何定理或更改主结论。
