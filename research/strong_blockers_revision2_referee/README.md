# 独立横截集最小计数与稳定性 · 第二稿审查记录

2026-12-26 的独立 AI 辅助会话审查了[英文第二稿](../strong_blockers_revision2/README.md)，建议小修。审查对象为 16 页送审版。后续 [17 页第三稿](../strong_blockers_revision3/output/pdf/transversals.pdf)补全中间推导和参考文献，尚未另行审查。两版都未经过人类期刊同行评议。

- [主报告](REFEREE_REPORT.md)给出逐项结论、证明依赖和修订建议。报告第 7 节列的是本地审稿工作区。
- [交叉复核](ADVERSARIAL_REVIEW_INTEGRATION.md)与[审稿勘误](ERRATA.md)记录审稿过程中改正的误读。
- [文献比较](LITERATURE_REVIEW.md)记录公开预印本、GitHub、Hexagon 和 Lean 等来源的检索范围 [searched]。优先权仍为 [open]。
- [逐条回复](../strong_blockers_revision3/RESPONSE.md)列出第三稿的修改和复现边界。两版的定理、命题和引理陈述、第 6.1 节的假设与第 8 节的条件推论逐字一致。

## 阅读时的两点限定

1. 报告中的“\(c>1/4\) 未证”指第二稿的自足证明范围。项目另有[已审查并小修的恢复比证明](../overlap_02815_followup/revision/PROOF.md)，适用于 \(c\le0.2815\)；[0.2835 工作稿](../blocker_tails/APPLICATION.md)要求 \(n\ge23000\)，尚待独立审查。两项输入均在本轮审查范围之外。
2. [第一阶段程序](phase1_checks.py)以二次域精确核对标签和式恒等式，另用浮点数检查对称例的范围。六部非对称例仅检验恒等式。两阶段的对数比较均为 [numerical]。[第二阶段程序](phase2_independent_checks.py)的反向揭示概率比较使用有理数 [verified]。换测度例只检验局部代数，程序注释中的 \(b=19/200\) 有笔误，实际代码取 \(b=c/2=19/400\) 并断言该等式。有限测试不验证渐近推理。

## 复现与版本

从仓库根目录执行以下命令。首两条分别复跑两版作者的检查。最后一条包含两份独立程序，在临时目录运行副本，避免程序在仓库中写入 JSON。

~~~sh
python3 -B research/strong_blockers_revision2/verify.py
python3 -B research/strong_blockers_revision3/verify.py
python3 -B scripts/verify_research.py --all
~~~

原审稿的两个程序按原件保存，预期标准输出仅将扩展名从 .log 改为 .txt。对应目录均由各自的 SHA256SUMS 覆盖。主报告中的本机路径已替换，原件摘要见文件头。原始审稿日志、盲审过程稿、外部论文及网页快照留在本地。两版作者包均按解压内容归档，逐一核对了包括清单在内的 14 个文件。

| 版本 | 原始 ZIP 的 SHA-256 |
|---|---|
| 第二稿 | `4239253bb1fcfa9a5eee6e50691b81bc099833d9c6b37e12a4d8a35e088f32aa` |
| 第三稿 | `fba5b2886c4c03d04156efb30f38aaa11a5d699eab5bab2986427bcc1a1153d5` |
