# 独立横截集的有限避让概率演算（Lean 形式化）

2026-12-30。本目录形式化[《Minimum counts and stability for independent
transversals under pairwise density bounds》第四稿](../strong_blockers_revision4/transversals.tex)
的第一层基础：有限独立抽样系统的避让概率及其条件化、原子分裂和并集界。
它不包含恢复引理、比较引理、平衡标签族或任何渐近定理，因而没有形式化
Theorem 1–3；`STATUS.md` 中的证据标签也不因本目录改变。

## 构建

需要 Lean 4.37.1 与 Mathlib v4.37.1（见 `lean-toolchain` 与
`lake-manifest.json`）。在本目录执行：

```sh
lake build TransversalFormal
```

若工具链尚未在 `PATH` 中，可先执行 `export PATH="$HOME/.elan/bin:$PATH"`。
本工作副本的 `.lake/packages` 符号链接复用未提交的
`.work/scal37/.lake/packages` 缓存；从零复现时 Lake 会按清单获取依赖。

## 已形式化内容

核心对象在 `TransversalFormal/Basic.lean`：

- `System ι`：有限索引集 `ι`、每部有限值集 `V i`、实数权重 `μ i` 和自带
  的禁配关系 `E i j`。`Weighted s` 表示每部权重非负且总和为一。
- `Avoids s S x`：赋值 `x` 在 `S` 内不违反任何禁配关系（只数 `i < j`）。
- `Z s S`：在 `Weighted s` 下是 `S` 内无禁配的乘积测度概率，即第四稿的
  `Z(S)`。
- `pairProb s i j`：全赋值乘积测度下事件 `E i j (x i) (x j)` 的期望。在
  `Weighted s` 且 `i ≠ j`（论文实际只用 `i < j`）时，对其余坐标求和得到
  第四稿的 `π_ij(E_ij)`；本目录没有把 `V i × V j` 上的因式化求和另立为
  Lean 定理。`pairProb s i i` 不是乘积测度的对角线质量，也不在论文使用
  范围内。`Budget s c` 即 `pairProb s i j ≤ c / #ι` 对所有 `i < j`。
- `BudgetOn s c T`：只要求 `T` 内的部对满足上述预算。

已机器检查的有限引理。除明确写出“无需 `Weighted`”或纯求和/精化恒等式外，
概率类结论都假设 `Weighted s`；表中各定理的 Lean 签名均带有相应假设。

| Lean 名称 | 内容 |
|---|---|
| `sum_fun_prod`（无需 `Weighted`）, `sum_weight_eq_one` | 有限积上的 Fubini/因子分解；`Weighted` 下归一化权重总和为一 |
| `Z_nonneg`, `Z_le_one`, `pairProb_nonneg`, `pairProb_le_one` | `Weighted` 下 `Z` 与 `pairProb` 是概率 |
| `Z_empty` | `Weighted` 下 `Z(∅) = 1` |
| `Avoids.mono`（无需 `Weighted`）, `Z_mono` | `Weighted` 下固定 `E`，部的集合 `S` 变大时 `Z` 下降；未形式化对 `E` 的单调性 |
| `one_sub_Z_eq`, `union_bound`（均需 `Weighted`）；`avoid_indicator_le`（纯指标不等式） | 精确补事件恒等式与并集界 `1 - Z(S) ≤ Σ_{i<j∈S} pairProb(i,j)` |
| `Refinement`, `sum_weight_comp` | 沿逐部映射的加权前推测 |
| `Z_refinement`, `Z_atom_split` | 精化/任意原子分裂不改变所有 `Z(S)`；禁配质量也不变 |
| `pairProb_refinement`, `budget_iff_of_refinement` | 精化保持禁配概率与预算 |
| `pin`, `Z_condition`, `Z_pin_eq_sum` | 单点质量替换后的避让概率展开与恒等式；`Z_condition` 为逐项代数恒等式，不假设 `Weighted` |
| `pairProb_pin_of_ne`（需 `Weighted`）, `budget_pin_erase`（需 `Weighted` 与 `Budget`） | 条件化后，其余部对之间的预算保持不变 |

完整的名称、类型与第四稿对应关系见 [STATEMENT_AUDIT.md](STATEMENT_AUDIT.md)；
构建与公理记录见 [CHECK.txt](CHECK.txt)。

## 模型约定

- **不丢弃零质量原子。** 第四稿在开头丢弃零质量原子；这里允许 `μ i a = 0`。
  零质量原子不改变任何概率，且使“先扩张值集、再赋予零权”这类构造更方便。
- **`Z(S)` 使用全部坐标的乘积权重，事件只读 `S` 内的部。** 在 `Weighted`
  下，`S` 外各坐标的权重和为一，故与第四稿只在 `S` 上求和的写法相同。
- **`pairProb` 是全乘积测度下的事件期望。** 其定义是
  `Σ_x weight s x · 1[E i j (x i) (x j)]`。在 `Weighted s` 且 `i ≠ j` 时，
  对其余坐标求和得到 `pairProb s i j = π_ij(E_ij)`；论文只使用 `i < j`。
  本目录没有另外定义或证明一个只在 `V i × V j` 上求和的 `pairMass`；
  `i = j` 的对角量 `Σ_a μ_i(a) 1[E i i a a]` 不是乘积测度的对角线质量，
  也不属于论文预算。
- **禁配关系的方向性。** Lean 的 `E i j` 对每个有序对都可独立定义，不要求
  `E j i = E i j^T`。`Avoids`、`Budget` 和并集界只读 `i < j`；`i > j` 与
  `i = j` 的 `pairProb` 不在论文使用范围内。`Refinement.forbidden` 为搬运
  全部关系而对所有有序对提出兼容条件；这比只检查 `i < j` 更强，论文的
  原子分裂满足它。
- **`pin i a` 是单点质量替换。** 保留禁配关系，只把第 `i` 部的权重换成
  单点 `a` 的 Dirac 质量。`Z_condition` 说
  `Z(s,S) = Σ_a μ_i(a) Z(pin i a,S)`；`Z_condition` 与 `Z_pin_eq_sum` 都是
  逐项代数恒等式，不假设 `Weighted`。`Weighted` 只用于把
  `(pin i a).Z S` 解释为给定 `X_i = a` 的条件避让概率；当
  `s.μ i a > 0` 时这是通常的条件概率，当 `s.μ i a = 0` 时 `pin` 仍是形式
  替换、恒等式仍成立，但不应解释为对正概率事件取条件。对含 `i` 的部对，
  条件化后的禁配概率不再受原预算控制，因此 `budget_pin_erase` 只主张
  `S.erase i` 内的部对；这正是“剩余部对预算不变”的正确陈述。
- **原子分裂是 `Refinement` 的特例。** 取新值集为各旧原子的有限纤维
  `Σ_{a} C_{i,a}`，令纤维内部各新原子质量之和等于旧原子质量，并令新禁配
  关系仅通过映射回旧原子判断。`Z_atom_split` 对任意这样的分裂证明所有
  `Z(S)` 不变。第四稿 `d_n` 下确界中允许的正是这类任意有限分裂。

## 证据与未完成范围

- 本目录的引理由 Lean 内核检查；`TransversalFormal.lean` 的
  `#print axioms` 只出现 `propext`、`Classical.choice`、`Quot.sound`。
  `CHECK.txt` 记录了构建命令与输出；`AxiomsAll.lean` 另行对全部
  29 条定理/引理打印公理依赖。这些是有限组合与实数代数命题，不涉及
  任何未移除的 `sorry`、自定义公理或 `native_decide`。
- 这里**不是**第四稿 Theorem 1–3 的形式化。恢复比
  `Recovery α`、`Lemma half`（`c ≤ 1/4` 时恢复比至少 `1/2`）、
  `comparison`、标签族与速率公式、`Theorem 3` 的 `o(n)`/删部量词，
  以及 `verify.py` 的有限算术核验，均尚未在 Lean 中实现。
- 与 `research/scal_formal` 的 SCAL 形式化没有共享证明代码；两者只共享
  Mathlib 工具链。SCAL 的归一化/比较框架可作为未来工程的模板，但对象不同。

## 独立复核

2026-12-30，本包经历两轮不继承上下文的子代理复核。两轮都从干净源码副本
重新构建，结论均为 **PASS WITH CORRECTIONS**：没有数学/Lean 陈述错误、
没有证明或构建失败、没有实质性范围过度声明。

- **第一轮（一般复核）：** 报告见 [REVIEW.md](REVIEW.md)，逐条处理见
  [RESPONSE.md](RESPONSE.md)。该报告称检查了全部 28 条 theorem/lemma；
  `RESPONSE.md` 中的 2026-12-30 勘误将其更正为 29 条，遗漏的
  `System.Budget.budgetOn` 也只用标准公理。
- **第二轮（敌意复核）：** 报告见
  [ADVERSARIAL_REVIEW.md](ADVERSARIAL_REVIEW.md)，逐条处理见
  [ADVERSARIAL_RESPONSE.md](ADVERSARIAL_RESPONSE.md)。其后的处理修正了
  `OPEN_PROBLEMS.md` 的相对链接和若干摘要遗漏 `Weighted` 假设的问题，并新增
  全 29 条公理检查脚本 `AxiomsAll.lean`。

两轮复核的快照均早于后续文档/归档修正；这些修正不改 `Basic.lean` 的定理
陈述或证明。原始日志分别保留在未提交的
`.work/transversal_formal_clean_review/` 与
`.work/transversal_formal_adversarial_review/`。

## 建议的下一阶段

1. 一般恢复归纳：若更小集合的恢复比为 `α`，则
   `Z(S) ≥ (1 - c/α) Z(S - i)`；由此形式化 `c ≤ 1/4, α = 1/2` 的
   `Lemma half`，并显式记录该初等论证在 `c > 1/4` 的障碍。
2. 删除比较引理：反复删除单条禁配，并对中间系统使用同一恢复界；
   这会直接对应 `RETRACTIONS.md` §19–20 记录的量词陷阱。
3. 平衡标签族 `w_ij`、精确避让概率与 `h(c)`、`c_*` 的有限版本；
   之后再考虑渐近极限。
