# 对干净复核报告的回复

2026-12-30。复核者为不继承上下文的全新子代理 `clean-review`，报告见
[REVIEW.md](REVIEW.md)，结论为 **PASS WITH CORRECTIONS**。复核确认没有
数学/Lean 陈述错误、没有构建或仓库卫生失败、没有实质性范围过度声明；
五点发现都是文档精度或术语问题。

以下全部处理只修改 `README.md` 与 `STATEMENT_AUDIT.md`，不改
`TransversalFormal/Basic.lean`、`TransversalFormal.lean`、构建配置或
定理陈述。因而复核的快照哈希仅对修正前的文档成立，Lean 侧结论不变。

## 逐条处理

| 编号 | 复核意见 | 处理 |
|---|---|---|
| F1 | `pairProb s i j = π_ij(E_ij)` 需要 `Weighted s` 与 `i ≠ j`；因式化的两坐标求和没有单独的 Lean 定理 | `README.md` 的对象说明、模型约定和 `STATEMENT_AUDIT.md` 的对象表都改为：`pairProb` 定义为全赋值的乘积期望；在 `Weighted s` 且 `i ≠ j` 时由对其余坐标边缘化得到 `π_ij(E_ij)`；论文只用 `i < j`；`i = j` 的对角量不是乘积测度质量；因式化等式未单独形式化为 Lean 定理。没有新增可选引理 |
| F2 | `README.md` 的 `Z_mono` 摘要暗示对禁配关系 `E` 的单调性，但只形式化了 `S ⊆ T` | 表格改为“部的集合 `S` 变大时避让概率下降（固定 `E`；未形式化对 `E` 的单调性）” |
| F3 | `STATEMENT_AUDIT.md` 说明 `Z_condition` 不需要 `Weighted`，README 没有 | README 表格的 `pin` 行及模型约定明确写出：`Z_condition` 与 `Z_pin_eq_sum` 是逐项代数恒等式，不假设 `Weighted`；`Weighted` 只用于条件概率解释 |
| F4 | 把 `pin i a` 称为“对 `X_i = a` 条件化”时未说明零质量原子 | README 与 audit 都补充：`μ_i(a) > 0` 时是通常的条件概率；`μ_i(a) = 0` 时 `pin` 仍是形式上的单点替换，恒等式仍作为代数恒等式成立，不作正概率条件解释 |
| F5 | Lean 的 `E` 不强制 `E_ji = E_ij^T`；`i ≥ j` 的 `pairProb` 没有论文对应物 | README 与 audit 增补方向性说明：`Avoids`、`Budget`、并集界只读 `i < j`；`i > j` 与 `i = j` 不在论文使用范围内；`Refinement.forbidden` 对所有有序对要求兼容，比只检查 `i < j` 更强，但真实的原子分裂满足它 |

## 修正后验证

- **Lean 源码未改动。** 既有干净副本构建结论仍为
  `lake build TransversalFormal` 成功（Lean 4.37.1，6673 jobs）。
- 重新生成 `MANIFEST.sha256`，并加入 `REVIEW.md`、本 `RESPONSE.md` 及
  文档修正后的哈希。
- `python3 scripts/verify_core.py` 在仓库根目录再次运行，结果
  `CHECKPOINT VERIFICATION: PASS`。
- 没有重新要求 `clean-review` 对修正后的文档做第二次独立复核；本回复
  由主代理整理，复核者的结论只针对 `REVIEW.md` 所记录的快照。
- 复核原始日志留在未提交的 `.work/transversal_formal_clean_review/`；
  本次归档只包含报告正文与日志摘要中已经写出的结果。

## 勘误（2026-12-30，敌对性复核后）

第一轮复核报告 [REVIEW.md](REVIEW.md) 在若干处称它检查了全部 **28** 条
theorem/lemma 声明。实际数量是 **29** 条；遗漏的是
`System.Budget.budgetOn`（`TransversalFormal/Basic.lean` 中的一条 helper）。
第二轮敌对性复核独立打印了全部 29 条的公理依赖，包括该条，全部仍只依赖
`[propext, Classical.choice, Quot.sound]`，没有 `sorryAx`。因此第一轮
报告关于没有隐藏坏声明的数学结论不变，但其“全部声明”的证据覆盖范围表述
不准确。按“不静默修改历史报告”的原则，保留 [REVIEW.md](REVIEW.md) 正文
不变，只在此记录勘误。第二轮报告、处理回复与全 29 条检查脚本分别是
[ADVERSARIAL_REVIEW.md](ADVERSARIAL_REVIEW.md)、
[ADVERSARIAL_RESPONSE.md](ADVERSARIAL_RESPONSE.md) 和
[AxiomsAll.lean](AxiomsAll.lean)。
