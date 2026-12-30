# 对敌对性干净复核报告的回复

2026-12-30。复核者为不继承上下文的敌对子代理 `adversarial-review`，报告见
[ADVERSARIAL_REVIEW.md](ADVERSARIAL_REVIEW.md)，结论为 **PASS WITH
CORRECTIONS**。它确认 `TransversalFormal/Basic.lean` 没有数学/Lean 陈述错误、
没有平凡化或实质范围过度声明；在干净源码副本中重新构建成功
（6673 jobs），`verify_core.py` 通过，全部 29 条 theorem/lemma 只用
`propext`、`Classical.choice`、`Quot.sound`，无 `sorryAx`、自定义公理、
`native_decide` 或 unsafe 声明。三条发现均为文档/归档精度问题。

本轮处理同样不改 `TransversalFormal/Basic.lean` 的定理陈述或证明。

## 逐条处理

| 编号 | 复核意见 | 处理 |
|---|---|---|
| F-A | 上一轮归档报告 `REVIEW.md` 声称检查了全部 28 条 theorem/lemma，实际有 29 条，遗漏 `System.Budget.budgetOn` | 在 [RESPONSE.md](RESPONSE.md) 末尾加入 2026-12-30 勘误，说明正确计数为 29 且遗漏项也只用标准公理；按“不静默修改历史报告”的规则保持 `REVIEW.md` 正文不变。另新增 [AxiomsAll.lean](AxiomsAll.lean) 对全部 29 条打印公理依赖，并在 [CHECK.txt](CHECK.txt) 记录该命令与结果 |
| F-B | `OPEN_PROBLEMS.md:74` 的相对链接 `transversal_formal/README.md` 从仓库根解析不到 | 改为 [`research/transversal_formal/README.md`](research/transversal_formal/README.md)（在 `OPEN_PROBLEMS.md` 中为相对链接） |
| F-C | `README.md` 与 `STATEMENT_AUDIT.md` 若干摘要遗漏实际 Lean 签名中的 `Weighted` 假设 | 在 README 表格补上 `Weighted`、`Budget` 等前提并加总说明；在 audit 的 item 2–5、8 补上 `Weighted`（`one_sub_Z_eq`、`union_bound`、`Z_empty`、`Z_mono`、`budget_pin_erase` 等）；把 “使用非负权重” 改为证明观察并注明 Lean 签名仍假设 `Weighted` |
| NIT | 可选：给出全部 29 条的公理报告；可选：从 `START_HERE.md`/`STATUS.md` 链接 | 采纳前者（新增 `AxiomsAll.lean` 并记录于 `CHECK.txt`）。不修改 `START_HERE.md`/`STATUS.md`：它们当前没有与本包矛盾的表述，保持范围最小 |

## 修正后验证

- `lake build TransversalFormal`：成功；Lean 源码未改，结论仍为
  Lean 4.37.1、6673 jobs。
- `lake env lean AxiomsAll.lean`：exit 0；29 条公理输出全部为
  `[propext, Classical.choice, Quot.sound]`。
- `python3 scripts/verify_core.py`（仓库根目录）：最后一次运行结果为
  `CHECKPOINT VERIFICATION: PASS`。
- 重新生成 `MANIFEST.sha256`，包含 `ADVERSARIAL_REVIEW.md`、本文件、
  `AxiomsAll.lean` 及全部文档修正。
- 没有要求 `adversarial-review` 对修正后的最终快照做第三轮复核；本回复
  由主代理整理。两轮复核的原始日志分别在未提交的
  `.work/transversal_formal_clean_review/` 与
  `.work/transversal_formal_adversarial_review/`。
