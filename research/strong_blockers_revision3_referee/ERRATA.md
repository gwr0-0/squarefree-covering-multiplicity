# 封存后更正与澄清记录

封存的 `FIRST_ROUND.md` SHA-256 为 `4059121cf6aad03a382c437475715a1d73252e3cdf74a4c024a6ee439433a9d2`，其 `FIRST_ROUND.sha256` 未被改动。以下只记录第二阶段获得的新信息/更正；**不改数学结论**。

## 1. 审稿人自己第一阶段程序的测试设计错误（证据等级下调）

第二阶段独立敌意复核发现，最初的 `independent_first_round_checks.py` 有两处有限检查设计不当：

1. `check_balanced_rate` 计算的是 \(z=Z_w/h_n^n=\sum_A\prod_{i\in A}S_i(A)/h_n^2\)，却断言 \(h_n^n\le z\le(n+1)h_n^n\)。正确归一化应为 \(1\le z\le n+1\)。旧断言上界偏紧、下界偏松，所测少数例只碰巧通过，因而没有验证所声称的 Prop4 有限界。该检查还使用 `math.sqrt` 等浮点，不能标 `[verified]`，应为 `[numerical]`。
2. `check_reverse_exposure_exhaustive` 初版只在每个单个先前赋值上断言 \(1/4\le u_0u_1\)，没有把共享同一图/终值/阈值的多个合法赋值相加，因此不是 Lemma 8 合并事件界的充分有限检验。修正版先按事件汇总，计算 2,304 个阈值比较；全部通过。第二阶段的 100,000 次比较本来就是正确汇总。

为保留可审计性，原程序和日志改名为 `independent_first_round_checks_original.py` 与 `INDEPENDENT_FIRST_ROUND_CHECKS_original.log`；修正后重新生成 `independent_first_round_checks.py` 与 `INDEPENDENT_FIRST_ROUND_CHECKS.log`。同时把临界恒等式、平衡圆周界、KL 浮点检查的打印改成 `NUMERICAL PASS`，只把整数/有理枚举标 `[verified]`。这只降低 `FIRST_ROUND.md` 中“有限检查全部精确通过”的总括的权重，不改变任何数学证明或结论。作者四程序和第二阶段审稿程序不含浮点的数值/重放仍为 `[verified]`。

## 2. 对首轮两处简写的澄清（不改变判断）

1. **Lemma 6 的 \(A'=2\) 括注。** 首轮第 103 行写“`A'=2` 永远违反（\(uc<1\)）”。按文中的 \(A'-1\le (uc/2)(A')^2\)，\(A'=2\) 时需要 \(1\le2uc\)；正确条件是 \(2uc<1\)（由 \(u\le1,c<1/2\) 得）。原稿证明仍正确，首轮只是括注不精确。
2. **式 (5.2) 中 \(i\in U_0\) 的额外因子。** 首轮已指出 \(i\in U_0\) 的位置求和给 \(K\)，但 (5.2) 的 \(\prod_{i=1}^n(g_i+\lambda_i-\xi)^{-1}\) 对 \(i\in U_0\) 还乘了本不应有的分母。因为这些因子均 \(\ge1\)，右边更大，原不等式仍成立；它是放宽后的上界。最终报告把这一点说明为“upper bound continues to hold after multiplying by extra factors ≥1”。

## 3. 第二阶段新证据支持但未改变初判的事项

- 作者 `verify.py` 实际退出 0，13 文件摘要与四份 `.txt` 输出逐字节相符，`python3 -O` 退出1；作者 Appendix B 的 ten numbers 全对上。这只是 `[verified]` 有限检查，不是证明。
- 第二稿到第三稿结构比较：12 条编号陈述 + §6.1 假设 + §8 Remark 逐字相同；21 个 diff hunk；旧问题（§7.2 删边次序、§7.3 Taylor/两方向、Lemma7 短环、Lemma8 条件化、\(m_i\)、文献）在第三稿中有正确补写。
- TeX 第 929 行（PDF p.13）的“(7.4)”误引在第二稿已存在，第三稿仍留；正确来源是 Lemma 6/(3.2)。首轮已指出，证据复核独立确认。
- 公开文献检索未找到同假设的精确结果；Sinity 五篇的 Hexagon record version 与 PDF 内部 Version 必须分开，论文引用的是后者；当前 GitHub HEAD 与论文钉住 commit 的 paper/ 文件相同。
- 两个不继承上下文子代理的独立判断均为数学核心通过、无新反例、**Minor revision**；它们指出本报告工作性错误（本文件第1节、\(b\) vs \(b_n\) 记号）和证据措辞问题，已处理，没有相反数学裁定。详见 `ADVERSARIAL_REVIEW_INTEGRATION.md`。

## 4. 不撤回项

第一阶段没有把任何定理判错，也没有提出后续被撤回的反例。第 1 节、第 2 节仅更正审稿人程序的证据强度/简写；正式裁定仍是：数学正确、原创新增，**Minor revision**，绝对优先权 `[open]`。
