# 英文第三稿的独立 AI 辅助审查

审查对象是 [第三稿](../strong_blockers_revision3/README.md)，固定于 [d1f7b07](https://github.com/gwr0-0/squarefree-covering-multiplicity/commit/d1f7b07f90f513255df9ceabbd6a877dff6077e9bfa0700fbc8b8c96a4938fde)。独立会话于 2026-12-26 建议小修，未发现影响主定理的数学缺口。[第四稿](../strong_blockers_revision4/output/pdf/transversals.pdf)按[逐项回复](../strong_blockers_revision4/RESPONSE.md)补写证明，定理范围不变。第四稿尚未单独复审。两稿均未经人类期刊同行评议。

## 先读结论和更正

- [主报告](REFEREE_REPORT.md)和[作者侧补查](../strong_blockers_revision3_followup/FOLLOWUP.md)应合读。第三稿 §7.3 中的几何平均界来自引理 6，式 (7.4) 提供的是另一个上界。第四稿写明了两项依据。
- 论文自足证明的全类恢复比适用于 $0<c\le1/4$。另引[单独审查过的定理 1](../overlap_02815_followup/revision/PROOF.md)可取 $\alpha=0.437$，通过 §8 将精确率和稳定性延伸到 $c\le0.2815$。审查报告中把整个 $c>1/4$ 区间称为未知的说法需要这一限定。更远的 [0.2835 稿](../blocker_tails/APPLICATION.md)仍待独立审查。
- [审稿勘误](ERRATA.md)记录了归一化和反向揭示事件的求和更正。后续补查另发现，原恢复测试的 400 个系统全部没有禁边，调平程序用终矩阵与自身计算距离。请使用[补查结果](../strong_blockers_revision3_followup/FOLLOWUP.md)评价这两项证据。原脚本仅供重放和追溯。

## 分项报告

| 主题 | 材料 |
|---|---|
| 证明与版本差异 | [逐项审计](MATHEMATICAL_AUDIT.md) · [第二稿至第三稿](REVISION_AUDIT.md) · [交叉复核](ADVERSARIAL_REVIEW_INTEGRATION.md) |
| 计算 | [作者程序审查](AUTHOR_CHECKS_AUDIT.md) · [审稿人程序说明](INDEPENDENT_COMPUTATION_REPORT.md) · [补查](../strong_blockers_revision3_followup/FOLLOWUP.md) |
| 文献与表述 | [公开资料检索](PUBLIC_LITERATURE_REVIEW.md) · [英文审读](ENGLISH_AUDIT.md) |

文献检索记作 [searched]，优先权仍为 [open]。精确有限核对记作 [verified]，浮点诊断记作 [numerical]。定理的依据是书面证明。

## 复现与文件范围

在仓库根目录执行以下命令。它依次重放第四稿的四个作者程序、第三稿的两份审稿程序和两份作者侧补查，逐项比对输出。

```sh
python3 -B scripts/verify_research.py --counts
```

本目录只选取审查交付中的报告和更正后的两份脚本。原始 80 项清单的 SHA-256 为 `28a4d08997c9665b0eeb1def6d303abba5020d1c79ca8262153ecf40bc749c02`。原始日志、封存初稿、外部资料及页面截图留在本地。脚本逐字保留，配套 txt 只摘取标准输出，去除日志末行的退出码。主报告的路径调整见文件头。各目录的 SHA256SUMS 仅覆盖实际归档文件。

第四稿按 ZIP 解包内容原样归档，共 14 个文件。原 ZIP 的 SHA-256 为 `7f01a25c1aeb4344779b434985c3e2e23179600b3c41cfdda394b6bee2b5aef3`。
