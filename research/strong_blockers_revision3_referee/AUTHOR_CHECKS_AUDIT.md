# 第三稿作者有限检查审计

## 1. 实际运行

在固定提交的隔离快照 `snapshot/` 根目录执行：

```sh
python3 -B research/strong_blockers_revision3/verify.py
```

退出码 0；完整输出保存在 `AUTHOR_VERIFY.log`：

```text
Verified 13 file digests.
power output matches.
rate output matches.
stability output matches.
stack output matches.
FINITE CHECKS: PASS
```

另在隔离快照运行 `python3 -O -B research/strong_blockers_revision3/verify.py`，退出码 1，输出 `Run without optimization.`（`AUTHOR_VERIFY_OPTIMIZED.log`）。说明作者的门禁有效；没有改动的固定解包文件仍然与 `SHA256SUMS` 逐项相符。

`verify.py` 自己重算 13 个文件的 SHA-256 并逐字节比较四份 `.txt`。它不检查 `SHA256SUMS` 文件本身，也不拒绝包外多余文件；外层 `INTEGRITY_LOG.txt` 独立检查了 14 个文件、无重复、无遗漏。两个检查各自只覆盖其声称范围。

## 2. 有限检查的实际内容和边界

我读了 `power_checks.py`, `rate_checks.py`, `stability_checks.py`, `stack_checks.py` 及四份输出，而不只依赖 `verify.py` 的匹配。它们都是 Python 标准库、固定种子、精确 `Fraction`/整数比较（`stack_checks` 也没有浮点概率），没有外部求解器或未决断言。

### power_checks.py / .txt

- 用 \(n=2,\dots,5\) 的全部三值逐对和矩阵、\(n=6,\dots,25\) 的每规模 15 个随机整数矩阵，共 **60,108** 个矩阵测试二步/直连调行的事实断言；记录了通过中介的转移、非零矩阵、sharp examples 等。
- 对 5 元非负整数参数的和（归一化为五个 Bernoulli 概率）共 \(6^5=\mathbf{7,776}\) 种，枚举所有结果，核验 \(I\le2\) 时的 \(J^2/16\) 界与 \(I>2\) 时的 \(I/2\) 界。`collision_small=2373`, `collision_large=5403`, `collision_positive_J=2347`。
- `failures_if_factor_25_dropped=2037`：作者明确记录了若把 (7.2) 中的 \(J^2/16\) 错写成不含 25 缩放因子的更强断言，会有 2,037 个输入失败。这是有限的负对照说明，不是正文证明。
- 枚举 \(a,g,G\) 的小格点，共 **880** 个 `tilt_bounds`，核对 \(q=a/G\), \(t=(g-a)_+\) 的 \(t^2q/(1-q)\le t\) 离散代理。没有用这些数值替代 (7.2) 的连续不等式。

### rate_checks.py / .txt

- 36 个平衡矩阵系统，其中 24 个非对称（`bias=1,2`），每个 \(n=7,\dots,12\) 有 \(a=7,8\) 两种 \(h_n\)；共 **48,384** 个平衡矩阵子集，核对 (2.1) 的表示、AM-GM 界等恒等式。
- 7 部例子的直接正权赋值共 **3,326,940** 个，直接枚举输出与子集和完全一致。它覆盖了非对称 7 部例子；对 \(n>7\) 只是恒等式检查而非全部赋值枚举。报告如实只引用其有限的子集和/七部赋值数字。
- 这类计算检查有限 \(n=7,\dots,12\) 的代数恒等式，不证明 \(n\to\infty\) 的有限界/率。

### stability_checks.py / .txt

- 180 个随机小矩阵，17,856 个子集用于 AM-GM/平衡子集和；其中 148 个部分重置系统、172 个非零混合、10,143 个完整赋值。输出与正文附录列的数字一致。
- 30 个 `tilt` 局部有限系统，10,530 个普通/空位模式；94 个 positive-star、56 个 zero-star、70 个 tilted rows。核对普通值/空位采样、Taylor 前的精确矩、KL 离散代理等。这里并没有声称验证任意系统的渐近结论；并且 `tilt()` 只在一个构造的局部代数模型中测试，不能视为 Proposition 11 的证明。

### stack_checks.py / .txt

- 48,704 个反向枚举赋值：729 个三行零/单箭头关系系统 × 每个 \(4^3=64\) 个赋值 = 46,656；两个三行有向环特例各 512；一个四行特例 1,024；合计 48,704。文件注释/输出与这个分解一致。
- 5,888 个前向完整栈赋值，`cycle_exception_needed=1612`, `off_stack_difference=168`, `nonpeelable_upper_root_visits=243`, `positive_double_terms=22`, `positive_equalities=429` 等。它枚举了作者声称的环异常、两候选重复命中、失败剥离等例子，是有限回归测试；不是对所有 \(n\) 的证明。
- 所有比较都在精确整数/有理数上（`hits` 用位掩码，列举质量用整数），只对文档所标有限输入有效。

## 3. 计数与附录 B 核对

| 附录 B 数字 | 程序输出 / 复核 |
|---|---|
| stack：48,704 reverse assignments, 5,888 forward | 一致；48,704 的分解见上 |
| rate：36 balanced systems, 24 asymmetric, 3,326,940 seven-part assignments | 一致；48,384 subsets 另在输出 |
| stability：30 systems, 10,530 patterns; separate balancing test | 一致；180 matrices, 17,856 subsets, 10,143 full assignments |
| power：60,108 matrices, 7,776 collision, 880 relative-entropy scale | 一致；880 对应 `tilt_bounds` |

因此附录 B 的“these checks have no bearing on uniformity”是正确的；这些文件支持 `[verified]` 的有限事实，不支持 `[proved]` 的渐近全类结论。原作者 README 也明确如此。

## 4. 结论与限制

作者检查程序全部通过，门禁 `-O` 拒绝运行，输出与文件相符；没有发现伪计数或篡改。有限测试的覆盖范围、固定种子、合成局部模型和“不验证渐近”的限制已在论文/README 明说，不能把它们当作独立数学证明。没有运行求解器或未列出的作者程序；没有用作者实现替代本审稿人自己的独立检查（后者见 `INDEPENDENT_*_CHECKS.log`）。
