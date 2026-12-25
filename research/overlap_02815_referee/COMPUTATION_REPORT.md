# 计算复现、独立证书与变异报告

所有新文件都位于 `.work/overlap_02815_referee/`。审稿原件内容未改动；未提交、未推送、未发送未发表文本。注意：`scripts/verify_core.py` 在复跑时会由 `research/rstar11/exact_scalar_n27.py` 以 `'w'` 等价重写 tracked 文件 `research/rstar11/scalar_n27_exact.json`；该文件每次复写后与 HEAD 逐字节相同、`git diff` 为空，但 mtime 会变化。默认 `run_all.sh` 不再调用它，只有显式 `--core` 才调用。

## 1. 固定版本与包完整性

- 主证明 `PROOF.md`: `92cde0f8e3e08f9fa3b3e8bbd2d27c6bd81d2a7789c174ee3c6a1a437cd89a03`
- `OLD_LIMIT.md`: `139d8f972464453ba1a12591a0b68c8bf5569bb946b1f725f598f1195c4fe4b1`
- 附件 `.work/overlap_02815/overlap_02815_review.zip`: `bc296c3e11486529b527dc86ed1f821ee2601eb951dc5872102ed46ac3280b6d`
- 新解压副本 `package_zip/` 的 `sha256sum -c SHA256SUMS`: 13 个主文件全部 OK。
- Git 副本 `git_copy/` 的 `sha256sum -c SHA256SUMS`: 13 个主文件全部 OK；`diff -rq` 只显示 `REFEREE_TASK.md` 是 Zip 外的额外审稿说明。没有版本错配。
- `python3 scripts/verify_core.py`: 退出码 `0`，末行 `CHECKPOINT VERIFICATION: PASS`。输出中记录了 `Python 3.15.3`, `numpy 2.5.5`。

## 2. 作者五份程序的直接运行

命令形式为 `python3 -B git_copy/<name>.py > author_runs/<name>.stdout 2> author_runs/<name>.stderr`，未使用管道吞掉退出码。逐份结果：

| 程序 | 退出码 | stderr | stdout 与同名 `.txt` |
|---|---:|---:|---|
| `constants.py` | 0 | 0 bytes | 完全一致 |
| `counting.py` | 0 | 0 bytes | 完全一致 |
| `crosscheck.py` | 0 | 0 bytes | 完全一致 |
| `finite.py` | 0 | 0 bytes | 完全一致 |
| `old_limit.py` | 0 | 0 bytes | 完全一致（其 \([l,u]\) 是 \(t\) 区间；见 §6） |

## 3. 独立定理 1 精确检查

`independent_theorem1.py` 不导入作者模块，按多项式乘法重建 (3) 与 (6)。结果：

- (3) 右减左系数与作者打印一致；
- (6) \(P\) 系数与作者打印一致；
- 二次下界 \(V=300060621/500000000\)，判别式
  \(2405081448984180951/160000000000000000000000>0\)；
- 在 \([0,1/128]\) 与 \([1/128,1/2]\) 上的精确 Bernstein 系数也全部严格正；
- 标量 (5) 等号例 \(k=2/5,a=1,\ldots\) 两边同为 \(26/15\)；
- 退出码 `0`。

## 4. 独立定理 2 证书

`independent_counting.py` 不导入作者代码。候选 \((B,M)\) 由独立的浮点搜索提出；任何判定均用 `fractions.Fraction`：

- 严格的 \(D=\lfloor10^{16}\sqrt{2a_0M(3+M)}\rfloor/10^{16}\)；
- \(k_0,s,d_0\) 的精确重构与 \(0<k,1-k<1\) 端点/单调检查；
- \((2-k)k+3w_0X\) 的五次多项式系数用多项式乘法重建；
- 每段向上取到 \(10^{-14}\) 网格；
- 对数用 \(2\sum_{j=0}^4y_b^{2j+1}/(2j+1)\) 的有理下界。

独立证书 `independent_certificate.json` 含三行共 \(3\cdot4095=12285\) 个 \((B,M)\) 记录；提供 `--verify` 在全新进程重验。各行为：

| \(c\) | 独立积分上界 | 对数下界 | 作者积分上界 |
|---:|---:|---:|---:|
| \(.272\) | .1898603689246039 | .1899505839574404 | .189860452035 |
| \(.280\) | .2005377191693111 | .2008929423775339 | .200537802280 |
| \(.2815\) | .2028585897254981 | .2033409240159110 | .202858672836 |

三行均严格小于，生成与`--verify`退出码均 `0`。本证书与作者证书均使用相同候选生成公式族的浮点提议；这不是数学证据。数学证据是：独立证书直接由上述分数不等式判定，并可从 JSON 重验。作者 `crosscheck.py` 的 5003 段 Bernstein 复算也是独立数值结构检查，但只共享候选函数，不能替代正确性证明。

## 5. 独立小系统枚举

`independent_finite_enumeration.py` 的特点：

- 枚举全部分配元组并逐点求和，不按理论空间大小估算；
- 覆盖二元穷举的 \(n=2\)、\(n=3\) 非均匀/零质量系统，以及 \(n=4\) 的定向三重阻挡、正/负相关、空关系、零边际禁配、非饱和预算；
- 同时检查所有子集的定理 1 结论与适用时的定理 2 下界，以及全集的 (1)、(2)、加权点态 (5)；
- 全部用 `Fraction`。

关键计数（精确来自日志 `independent_finite_enumeration.log`）：

- `candidate_iterations = iterations_systems_seen = 16951`
- `distinct_inputs = 16951`
- `admissible_systems = 656`（其余 16295 因预算不合格未进入有效系统）
- `strictly_unsaturated_systems = 656`
- `empty_relation_systems = 531`
- `systems_with_zero_mass = 531`
- `zero_mass_atoms_seen = 12364`（全部 16951 个候选输入中的访问数）；有效 656 个系统内为 `zero_mass_atoms_in_admissible = 1584`
- `subset_assignment_visits = 21096`（实际枚举的 \(\prod_i(1+|V_i|)\) 个元组总和，不是理论估计）
- `blocking_old_assignment_visits = 16708`
- `rho_old_assignment_visits = 5390`
- `forbidden_points_visited = 2627`（其中正质量 305，零边际 2322）
- `subsets_checked = 5048`
- `theorem2_subset_checks = 15144`
- 断言总数 `60978`，失败 `0`；具体标签计数在 JSON 日志中。

边界/相关事件计数：

- \(N=0,1,2,\ge3\) 的阻挡次数：`11295, 4162, 1249, 2`，最大 \(N=3\)；
- \(t_i=0\): `2352`，\(t_i=1\): `1178`；
- \(\rho\ne uv\): `35`（\(\rho>uv\): 21，\(\rho<uv\): 14）；
- \(\rho=0\): `12`，\(\rho<\min(u,v)\): `16`，\(\rho=\min(u,v)\): `289`；
- `violations_if_rho_replace_by_uv` 的点态计数为 0（这并不表示修改全局式 (2) 安全）；
- **把 \(\rho\) 换成 \(uv\) 后，有 7 个系统满足“左边 > 右边”**；日志给出首个反例：
  - 权重 \(\{1/10,9/10\}^3\)，三对均只禁配 \((0,0)\)；
  - \(L=\text{rhs 真值}=11232981/305630000\)；
  - \(\text{rhs}_{uv}=213426639/6112600000<L\)。
- 脚本退出码 `0`。

## 6. `OLD_LIMIT` 的复跑与初轮误报的撤回

作者 `old_limit.py` 退出码 0，其 725 个区间是 \(t=Bc\) 的区间（不是 \(c\) 的区间）。在该解释下 \(s\le u(1-l)/.275\)、\(\eta_*\ge.275(1-\bar s)/u\)、\(t/2\le u/2\)、\(1-t\le1-l\) 全部成立；初轮把它读成 \(c\) 区间并断言错误，是审稿者误读，现撤回。作者 725 段下界 \(E_{\min}=73723901851/2883690000000\approx.025565820824>1/50\)、\(D_{\min}\approx.004935709260>1/250\) 有效。

独立 `independent_old_limit.py` 仍作为冗余交叉检查：把 \((c,t)\) 分盒为 263175 个，全部使用 `Fraction`，退出码 `0`，给出：

- \(\min E_{\rm lb}=73723901851/2883690000000\approx0.025565820824>1/50\)；
- \(\min D_{\rm lb}=324320138053/68421718750000\approx0.004740017409>1/250\)。

这是较弱但独立的二维界，不是对原证明的修复。建议仅在 `OLD_LIMIT.md` §3 明确写“把 \(t=Bc\) 的区间 \([.275,1]\) 分段”，以免再次误读。详见 `CORRECTIONS_AND_COUNTEREXAMPLES.md` 第 2 节。

## 7. 隔离变异表

`run_mutations.py` 每次在 `mutations/<name>/` 新复制代码并只改一处，用 `subprocess.run` 直接读退出码。汇总文件 `mutation_summary.log`：

| 变异 | 位置 | 退出码 | 结果与解释 |
|---|---|---:|---|
| `finite_rho_uv` | `finite.py` 的 \(\rho\) | 1 | 捕获；实际在 `finite.py:106` 的 `integral<=rhs<=cap` 失败（\(\rho=uv\) 使 RHS 变小），不是 totals 断言；另有独立枚举的 7 个真反例 |
| `finite_mix_unique_all` | `finite.py` 唯一项条件 | 1 | 捕获；唯一身份断言失败 |
| `finite_swap_uv` | `finite.py` 的 \(u,v\) 位置 | 1 | 捕获；点态/加权检验失败 |
| `finite_coeff_299` | `finite.py` 的 \(3/k\) | 1 | 捕获；实际在 `abstract()` 的标量枚举 `finite.py:121` 失败，不是具体系统点态检查 |
| `finite_weaken_m_minus_2` | `finite.py` 恢复比 | 1 | 捕获；在对 \(m=1\) 也套用 \(m-2\) 时改变了系数，产生过强要求 |
| `finite_weaken_m_minus_2_only_m_ge_2` | 仅 \(m\ge2\) | 1 | 仍捕获；\(m=2\) 时把系数 \(1-2\delta\) 改成 1，反而更强 |
| `finite_ratio_one_extra_loss` | 系数改成 \(1-2m\delta\) | 0 | **存活**；对每个 \(m\ge1\)，新系数都比原系数少 \(2\delta\)，是统一放宽（\(m=1\) 时由 \(1\) 降为 \(1-2\delta\)） |
| `counting_skip_segment` | `range(2,n)` | 1 | 捕获；实际在 `counting.py:89` 的 `len(schedule)==n-1` 失败，尚未到达后续 `left==1` |
| `counting_int_zero_float` | `zero=0.0` | 1 | 捕获；Fraction 类型断言失败 |
| `counting_round_integral_down` | 向下取整 | 1 | 捕获；`units` 的向上取整断言失败 |
| `counting_round_integral_down_no_guard` | 向下取整并删断言 | 0 | **存活**；但失去严格上界方向，不能作证书 |
| `counting_coeff_299_in_gate` | gate 中 \(3w\to2.99w\) | 0 | **存活**；只放松被检查的 (6) 多项式；现有有限反例/独立等号例针对 (5) 的 \(3/k\)，不能误称它们直接反驳这个 (6) gate 放松；正确性靠 (6) 的推导 |
| `counting_overcredit_null` | 删去空值负项 \(btm\) | 0 | **存活**；只让 (6) 更宽松；不能由正例验证发现 |
| `crosscheck_reverse_log` | 反向 `loss<bound` | 1 | 捕获；对数包络方向错即失败 |
| `crosscheck_coeff_299` | Bernstein 检查中 \(3w\to2.99w\) | 0 | **存活**；同样只是检查更弱的多项式 |

**结论。** 退出码 0 只对当前实现和当前断言成立；变异中多项存活说明正例程序不是对证明逻辑的完备验证。原证明的保障来自逐式推导、独立精确多项式/不等式检查，而不是“两个程序都通过”。

## 8. 可复跑脚本

见 `.work/overlap_02815_referee/run_all.sh`。默认只重跑独立数学检查、独立计数证书、独立枚举和冗余的 OLD_LIMIT 二维检查，并检查固定版本哈希；不调用会重写 `research/rstar11/scalar_n27_exact.json` 的 `verify_core.py`。显式选项：

- `--core`：额外运行 `scripts/verify_core.py`（该脚本会等价重写上述 tracked JSON，内容不变）。
- `--mutations`：额外重跑 15 个隔离变异并重建 `mutation_summary.log`；变异日志中的绝对路径被替换为 `<MUTATION_DIR>`，因此整个审稿目录复制到其他路径后哈希仍稳定。
