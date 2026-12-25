# CLAIM_LEDGER — Stroud 草稿逐条主张台账

审计对象：Michael Stroud, *Lower bounds for exceptional prime multiplicity in squarefree odd coverings*, review draft v1, 2026-12-13；公开仓库 `https://github.com/Stroudmj00/squarefree-odd-coverings`，HEAD commit `1d6c9ddbc178ff1227cd3673176cd90be6201fad`（2026-12-13）。
审计日期：2026-12-24（UTC+8）。证据标签沿用项目约定：`[proved]`、`[verified]`、`[computer-assisted]`、`[searched]`、`[numerical]`、`[open]`。
本台账的“结论”指：**接受为（在所列证据等级下的）已支持结论 / 接受但有条件 / 待修 / 拒绝**。

> 记号：$\tau_p$ 始终指 HSW Question 1.5 的量：有限覆盖，全部模数奇、平方自由、$>1$；只有模数恰好 $p$ 可以重复；其他模数互异；允许重叠、冗余；不计 $pd$（$d>1$）为 $p$ 的出现。$t_p$ 是去掉平方自由限制的 HSW Question 1.4 的量。

## A. 定义与主结论

| ID | 出处（论文 / Lean） | 精确陈述与假设 | 依赖 | 证据标签 | 独立验证状态 | 最近文献 | 结论 |
|---|---|---|---|---|---|---|---|
| A1 | §1 p.1；`Audit/Signed.lean` `Valid/Covers/multiplicity`；`Audit/Statement.lean` `Allowed` | $\tau_p$ 的定义与 HSW Q1.5 逐字一致：覆盖所有整数；模数奇、平方自由、$>1$；仅模数恰为 $p$ 者可重复；其余互异；$pd$ 是另一个模数、可用一次；$p^2$ 不许；无 minimal/disjoint/exact 要求；允许冗余；$\tau_p$ 可为 0。 | HSW Q1.5 | `[verified]` 定义对照 | 对照 HSW 期刊版 p.2 与 arXiv 源码；Signed↔Statement 的等价由 Lean `realized_iff` 证明 | HSW Q1.5 | 接受（定义吻合） |
| A2 | Proposed theorem，p.1（行20–27） | 对所有奇素数 $p$，$\tau_p\ge p-4$。（$p=3$ 时右端 $-1$，显然。） | Part I；$\tau_5$ 另见 A7；$\tau_7$ 另见 A6 | `[computer-assisted]` | Lean `SignedCover.uniform_lower : ∀ p, OddPrime p → p−4 ≤ tau p`；依赖 `Wide.checked` 一个 `native_decide`；Part I 数学人工复核未见 fatal gap；独立重放 Part I 对角线数值与不等式（`independent_checks/interval_diagonal.py`） | 已查公开文献未见同型下界；HSW 只给上界 $\tau_p\le p-1$ | 接受为 [computer-assisted]（条件：接受 `native_decide` 的编译/运行信任） |
| A3 | 主表 p.1（行22–25） | 精化表：$\tau_5\ge4$；$\tau_7=6$；$\tau_{11}\ge9$；$\tau_p\ge p-3$（$p=13,17,19,23$）；$\tau_p\ge p-4$（$p\ge29$）。 | A2、A6、A7、A8、A9 | `[computer-assisted]` | Lean `SignedCover.paper_bounds` 同型；8 个（去重 7 类）native 计算依赖 | 同 A2 | 接受为 [computer-assisted] |
| A4 | 行27；HSW Theorem 3.4 / Corollary 5.2 | $\tau_7\le6$；$\tau_p\le p-1$（$p\ge7$）。 | HSW | `[proved]`（已发表） | 直接引用 HSW；本审计另独立重放了 66 类 6 次 7 的构造（A17） | **HSW 已有，不新** | 接受（非草稿贡献） |
| A5 | Part I §I.4 表（行147–160） | 由 Part I 表可得 $\tau_5\ge4$、$\tau_7\ge5$、$\tau_{11}\ge9$、$\tau_p\ge p-3$（$13\le p\le23$）、$\tau_p\ge p-4$（$p\ge29$）、以及通式 $\tau_p\ge p-4$（$p\ge7$）。 | Part I（A10–A16） | `[computer-assisted]` | Python 主检查器与 C++ 独立检查器复跑成功；本审计自己的整数区间重放（`interval_diagonal.py`, `grid_charge_replay.py`）复现所有 $V(1..8)$ 与电荷严格 $<1$ | — | 接受为 [computer-assisted]；注意**Part I 本身只给 $\tau_7\ge5$** |
| A6 | Part II §II.4–II.6（行279–337）；Lean `SignedCover.tau_seven` | 若 $\tau_7\le5$ 则矛盾，故 $\tau_7\ge6$；结合 A4 有 $\tau_7=6$。 | Part II 的 (II.3)/(II.4)、4 个模板、136,519 个严格不等式、价格表 | `[computer-assisted]` | Lean `OddCover.tau_seven : Exact 7 6`；独立重放：四个模板极大向量 407/344/442/527；作者 C++ 重放 136,519 检验；`tight.py` 重算两个最紧例子；本审计独立脚本复现模板/极大向量计数 | 上界 $\tau_7\le6$ 是 HSW Thm 3.4；下界部分在已查文献中未见 | 接受为 [computer-assisted]（**最坚固的可独立表述结论之一**） |
| A7 | 行129–131；Lean `OddCover.five_lower` | $\tau_5\ge4$（若 $\tau_5\le3$，取 $2\times2$ 盒，删一格得 3 格，用 $L=(4,2,2)$ 得电荷 $\approx0.7985<1$）。 | Part I 的 $V$ 值、$p=5$ 特例表 | `[computer-assisted]` | 电荷用独立数值：$(V(4)+2V(2))/3=0.798506442<1$；Lean `five_lower` 走 `Wide.checked_schedule` | 已查文献未见 | 接受为 [computer-assisted] |
| A8 | 行152–156；Lean `oddCover.eleven_lower` | $\tau_{11}\ge9$（用 omit11 的 width 3 表；$\tau_{11}\le p-1=10$ 来自 HSW）。 | omit 11 的 $V$ 值与 width 3 电荷 0.9738/0.9913 | `[computer-assisted]` | 重放一致；独立区间计算 | 未见 | 接受为 [computer-assisted] |
| A9 | 行154–156；Lean `thirteen_to_twenty_three` | $\tau_p\ge p-3$（$p=13,17,19,23$，用 omit23 的 width 4 表；电荷 0.9838/0.9758）。 | omit 23 表；`SmallEvaluation` 的额外 schedule | `[computer-assisted]` | 重放一致 | 未见 | 接受为 [computer-assisted] |
| A10 | 行27、33 | 若上述下界成立，则 $t_p<\tau_p$ 对所有奇素数 $p\ge5$。 | 定义包含 $t_p\le\tau_p$ 与 HSW Table 1 / Bispels Thm 2.4 的 $t_p$ 上界，逐项比较 A3 的下界 | `[proved]`（条件于 A2/A3 的算术推论） | 逐项核对：$p=5$: $t_5\le3<4$；$7$: $t_7\le4<6$；$11..19$: $t_p\le p-4<\tau_p$ 下界；$23$: $t_{23}\le18<20$；$p\ge29$: $t_p\le p-5<p-4$ | 上界 HSW Table 1 / Bispels | 接受（作为新下界的直接推论；不是独立新技巧） |

## B. 证明中的关键引理（数学）

| ID | 出处 | 精确陈述与假设 | 依赖 | 证据标签 | 独立验证状态 | 最近文献 | 结论 |
|---|---|---|---|---|---|---|---|
| B1 | §I.1 行52–69 | 尾部失真：$\Pr[\text{条件命中}]\le 2u^3$，$u\le R_q/q$；展开 $R_q^3$ 得 $q$ 阶段三元组概率上界为 $\prod_{r\mid a}3/(2r)$；得必要代价 $\sum_{q>P}\frac2{q^3}\mathbb E(\sum_a N_{aq}\prod I_r)^3$；$K=\dots\le48/(22P^2)<3/P^2$；补 $\frac{3}{P^2}-K$ 立方项到固定标签使对角成 $3x^3/P^2$。 | 独立 Bernoulli $I_r$，$\mathbb E I_r=3/(2r)$ | `[proved]`（人工复核，补写若干细节后） | 本审计独立复算：$(3u-1)_+/2\le2u^3$、$4u^3-3u+1=(2u-1)^2(u+1)$、$\mathbb E(1+I)^3\le1+21/(2r)$、二项式素数计数、块乘积与几何级数求和 $48/22$ | BBMST distortion method（1811.03547）；KKL 的对全局重数 $s$ 的 distortion | 接受；**原创属于方法应用，不是 distortion 本身**；需补写“每个数字质量 $\le3/(2q)$”与严格收敛句 |
| B2 | §I.1 (I.1) 行73–77 | 若 $q$ 是下一素因子，$x=N_q<q$，$A=(N_d)$，$B=(N_{qd})$，$U=\Phi(A)$，$\Delta=\Phi(A+B)-U$，则覆盖要求 $1\le U+\Delta/(q-x)$。 | $\Phi$ 单调、方向凸（increasing differences） | `[proved]` | 从 $q-x$ 个 free digits 的平均/次可加性重推，正确 | — | 接受；行文压缩（“telescope”）但可补全 |
| B3 | §I.1 (I.2) 行79–90 | $\Psi=U+\max\{\Delta/(q-x),\Delta/(q-t)-(t-x)/(q-x)\}$（$x<t$），$U+(\Delta+x-t)/(q-t)$（$x\ge t$）；对所有 $1\le t<q$ 必要；并保持单调、方向凸、increasing differences；对角只用 $V(x),V(2x)$。 | B2 | `[proved]`（补写 max 的 single-crossing 条件后） | 逐分支代数复核；导数 $\min(\Delta,q-t)/(q-x)^2$ 与 $1/(q-t)$ 在 $t$ 处不下跳；Lean `Blend/Slope/PrimeStep` 有细引理 | 形式类似 Dai Lemma 3.2，但**不是其逐字特例**（见 CORRECTIONS） | 接受；指出归属表述过头 |
| B4 | §I.2 (I.3)⇒(I.4) 行94–106 | 若 $|L|=|H|$ 且对每个 $d$ 与所有整数 $a\ge0$，$\sum_{z\in H}(n_d(z)-a)_+\le\sum_{\ell\in L}(\ell-a)_+$，则覆盖要求 $|H|\le\sum_{\ell\in L}V(\ell)$。 | $\Phi$ 方向凸；固定排序网络排序列；hinge 反演；前缀和求和分部 | `[proved]` | 逐行复核：四点不等式让 compare-and-swap 不降代价；$ja+\sum(v_i-a)_+$ 在排序向量取最小；逐列替换 + summation by parts；Lean `Majorize.lean` | 经典 majorization / 比较原理的改编 | 接受 |
| B5 | §I.2 表格 行114–127 | 对 $h\ge7k-6$：$B_1\le7k+12$，$B_2\le2k+12$，$B_3\le k+8$，$B_4..B_7\le4,3,2,1$；对 $h=7k-7$（必 disjoint）：$B_1\le7k+12-\min(k,4)$，$B_2\le2k+11$，$B_3\le k+7$，其余同。 | 8 个 mask（$e\mid105$）；$h\ge7k-7$；$k=3,4,5$ | `[computer-assisted]`（Lean） + `[verified]`（独立枚举） | 作者 C++ 枚举 55 个规范化布局/宽度；本审计独立枚举 128 布局、8-mask 穷举、极大向量计数；数学论证核对（全盒 max 7k+15 等） | 无直接先例 | 接受；`[verified]` 的部分是有限组合事实 |
| B6 | §I.2 行127 | 由 $B_j$ 二阶差分得列表 $L$（$c_i=B_{i-1}-2B_i+B_{i+1}$ 个 $i$），$c_i\ge0$、$\sum c_i=h$、$5,6,7$ 的个数为 0；$h$ 更大时加 1；$V(1)<1$。 | B5 | `[verified]` | 审计逐一列出 $k=3,4,5$ 的权重；$L$ 构造正确 | — | 接受 |
| B7 | §I.3 行110 | 删除三条线（长 $k,4,2$）与一点后 $h\ge7k-7$；等号时三线不交。 | 低坐标盒 $2\times4\times k$ 共 $8k$ | `[proved]` | 简单计数 $8k-k-4-2-1$ | — | 接受 |
| B8 | §I.3 行135–137 | 坐标扩大单调性：对一个“坐标尺寸列表”证否的界，对逐坐标更大的列表也成立；由此 omit11 覆盖 $p=7,11$；omit23 覆盖 $p=13..23$；完整列表覆盖 $p\ge29$ 与 $p=5$。 | 限制乘积/重标号/丢空 mask | `[proved]`（论证短但正确） | 已逐项核对被比较列表逐坐标大小关系 | — | 接受 |
| B9 | §I.4 行137–158 表 | $P=2^{22}$ 的 STARTS 阈值 $1\le t<q$；递推在 $x\ge t$/$x<t$ 两分支用上取整都是合法上界；$x\ge P$ 的对角形式 $Ax-B+C(x/P)^3$ 的系数递推正确；得表 $V(1),V(2),V(4),V(8)$ 与 6 个电荷 $<1$。 | B3 | `[computer-assisted]` | 本审计用独立的 10^30 定标整数区间递推重放（不是作者代码）；所有值上取整到 9 位与表一致；`grid_charge_replay.py` 复算电荷 | 无 | 接受 |
| B10 | §II.2 行181–208 | 若 $\tau_7\le5$：2×4×2 盒、三条线+(一点)，128 个参数选择 $H(abcuvw)$，每个包含四模板（111010/111020/111021/011021）之一的重标号副本；8-mask 极大向量数 407/344/442/527（$1720$ 总计）。 | 7 允许重复至多 5 次；其余模数互异、平方自由 | `[verified]` | 独立脚本从头重建；128 个参数**选择**含 77 个互异 $H$；完整重标号群 $=(S_2\times S_4\times S_2)\rtimes C_2$ 阶 192，必要；极大向量 antichain 且支配全部 8-mask 和（含缺失类/零掩码） | 无 | 接受；见 CORRECTIONS 关于 “128 sets” 的措辞 |
| B11 | §II.3 行206–239 | 价格分解 $\Phi(N)\le b_0+\sum_d f_d(N_d)$（$f_d(1)=0$）；$b_0=V(1)$，price 凸；二阶差分/射线分解 $f_d(h)=\sum_\nu\lambda_{d,\nu}f^{(\nu)}(h)$，$\sum_d\lambda_{d,\nu}=1$。 | Part I 的 $\Phi$；`Path`/`Independent`/`Fees` | `[proved]`（Lean 有证明） | 审读 Lean 定理类型与思路；未独立重证全部细节 | — | 接受（依赖 Lean 内核证明；见 §Lean） |
| B12 | §II.4 行241–261 | 价格传递：$c_j=(p-\min(j,t))^{-1}$，$D(j)=\sum_f(f(2j)-f(j))$；$D(j)\le p-t$（$1\le j\le t$）时三个增量公式把射线继续传递；到某个 cut 有 $f_d(1)=0$、价格递增凸。 | 上一行的射线分解；(II.1) | `[computer-assisted]` | Lean `Transfer/Carry/CertifiedBook` 证明，`CutEvaluation/PriceEvaluation` native 检查；本审计未独立重算全部价格表 | — | 接受（源码与证明结构合理；未逐值重放） |
| B13 | §II.5 (II.3)/(II.4) 行279–307 | 双锚定（11,13）加权不等式 (II.3)；单锚定 (II.4)；$a=11-X$，$b=13-Y$，$X,Y\in Q$；用 $Z$ 删点、$Z\ge1$ 使系数变为 $(a-1)(b-1)-1\ge7$；$0\le b_0\le1$；对每个 $\nu$ 用同一 $A,B,C,D$ 的共享最大值。 | B11, B12, B10 | `[proved]`（数学推导复核）+ 有限最大值 `[computer-assisted]` | 逐式复核：删点后仍全覆盖 → 剩下 $ab-Z$ 个点各 $\Phi\ge1$；加权、取 max；未使用的标签置 1 与共享份额的论证核对 | — | 接受；(II.3) 的共享 $A$ 设计是本稿最有实质的新意之一 |
| B14 | §II.6 行309–322 | 对四模板：固定 $A$ 分 $B$、$C$ 优化（中点界），$D$ 单独 max；分数乘 $4\cdot10^9$；证书给定权重后逐条算 excess<0；守恒/对称：111010 的 $s_2\leftrightarrow s_3$ 置换 $(0\ 2)(1\ 3)(5\ 6)$ 保 $Q$；无溢出（int64 上界论证）。 | B13 | `[computer-assisted]` | 作者 C++ 重放 136,519 条全部严格负；`tight.py` 直接重算两条最紧例子；本审计独立重放模板/极大向量；证书条数 $7+80613=80620$? 不，列：单 1178 + 双 135341 = 136519 与输出相符 | — | 接受；整数溢出界限经粗算成立（见报告 §5） |
| B15 | §II.1 行171–179；Lean `Upper.lean` | 66 个类、61 个互异模数、只 7 重复 6 次、周期 $255255$、覆盖每类；$\tau_7\le6$。 | Part II 上界构造 | `[verified]` | 本审计独立脚本从构造重算：66 行、61 模数、7 出现 6 次、模数奇平方自由、覆盖 255255 个剩余类（每类至少 1  Hits） | HSW Thm 3.4 已有上界；本构造是另一个明确见证 | 接受（上界本身不新） |
| B16 | §II.2 行202 | “投影计数向量 $\le$ 某个 8-mask 和”且可用极大向量支配（缺失类、重复余数允许）。 | 方自由：$e\mid105$ 共 8 个 | `[verified]` | 独立穷举确认，加零掩码不改变极大集 | — | 接受 |
| B17 | 行110 “Equality requires the three lines to be disjoint” / “moving its hit if the point is already covered” | $h=7k-7$ 时三线必两两不交；若点已被删则少删一点。 | — | `[proved]` | 计数核对 | — | 接受（措辞略松） |

## C. 形式化/计算证书

| ID | 出处 | 陈述 | 依赖 | 证据标签 | 独立验证状态 | 与论文陈述一致性 | 结论 |
|---|---|---|---|---|---|---|---|
| C1 | `Audit/Signed.lean`、`Statement.lean`、`Translation.lean`、`Minimum.lean` | Signed `System`（模数自然数、残数整数）与 `Row`（自然数残数）定义同一族覆盖与同一个 multiplicity；Signed `tau` 是最小值；`OddPrime` 与 `IsOddPrime` 等价；`realized_iff`、`lower_iff`、`exact_iff`。 | Std only | `[proved]`（Lean 内核，标准公理） | `#print axioms` 不含额外公理（构建日志 `lean_trust_audit.md`） | 与 HSW Q1.5 逐项一致（见 A1） | 接受 |
| C2 | `Audit/Uniform.lean`、`WideEndpoints.lean` | `Wide.checked : Wide.check (Sieve.schedule 15 20) = true`（一个 `native_decide`）；`uniform_lower : UniformClaim`。 | `native_decide` 的编译器/运行时信任 + `Wide.checked` 的 Boolean 定义 + 归约定理（内核证明） | `[computer-assisted]` | 本次重跑 `lake build Audit` 成功；`#print axioms` 仅 `propext, Classical.choice, Quot.sound, Wide.checked._native.native_decide.ax_1_1` | 与 A2 同 | 接受（条件于 native 信任） |
| C3 | `Audit/Search*.lean`、`CutEvaluation.lean`、`PriceEvaluation.lean`、`SmallEvaluation.lean` | 八个 closed Boolean 的 `native_decide`：`Wide.checked`、`Cuts.evaluated`、`Cuts.priceEvaluated`、`Search.checkedFirst..Fourth`、`Wide.smallEvaluated`（`headline` 依赖 7 个、`paper_bounds` 依赖 8 个，集合见 Trust.lean）。 | `lean/Weighted.lean` 的 executable core（`precompileModules`）+ 编译器 | `[computer-assisted]` | 重跑成功；`checks/Trust.lean` 检查 294 条 #print axioms 与 expected native 名称精确匹配、无额外公理 | 声明的 8 个论文界对应 `paper_bounds` 全依赖集 | 接受（条件于 native 信任） |
| C4 | `lean/checks/Trust.lean` | 检查每个最终定理的 `collectAxioms` 精确等于 allowlist（`propext, Classical.choice, Quot.sound` + 对应 `_native.native_decide.ax_1_1`），collect 缺失 native 依赖会报错。 | Lean meta | `[verified]`（重跑） | 若 Trust.lean 通过，说明没有隐式 `sorry`、额外 axiom、`unsafe` 等 | — | 接受 |
| C5 | `tools/verify-repeated-prime.py` | Python 整数递推得到 Part I 表；断言阈值/比较严格；$S=10^{22}$。 | — | `[computer-assisted]` | 已复跑退出 0；本审计独立整数区间/分数部分重放一致 | 与行139–160 表一致 | 接受 |
| C6 | `tools/audit-repeated-prime.cpp` | 独立 C++（int128）枚举 55 normalized layouts/宽度；得 width 3/4/5 上界 0.991361/0.983815/0.987130。 | — | `[computer-assisted]` | 已用 g++-16 编译复跑退出 0；输出与论文一致 | 一致 | 接受 |
| C7 | `tools/verify-tau-seven.py`、`tools/tau-seven-masks.cpp`、`certificates/tau-seven/*.txt` | 价格构造 + 4 模板检验；136,519 条严格负；条数、最小 margin 与 README 表一致。 | `Weighted`/整数算术 | `[computer-assisted]` | 已复跑（`--audit`）退出 0；clock ≈6 min；本审计独立复算模板计数/maxima 一致；`tight.py` 重算最紧两例一致 | 与 §II.6 表一致 | 接受为 [computer-assisted] |
| C8 | `lean/checks/tight.py` | 独立数值重放（NumPy）最紧两例：single -51,169,607,400（margin 45,687e−9）；paired -107,948,393,291,848（margin 21,125,062e−9）。 | NumPy | `[numerical]` | 已跑，输出与 README 一致；**只复核两个输入，不证明全局最小性** | 一致 | 接受为数值佐证 |
| C9 | `lean/Audit.lean` 294 个 `#print axioms`；`verify.ps1` | 数学归约（不含 native）的依赖只有标准 3 公理。 | — | `[verified]` | 重跑日志见 `logs/lean_axioms_*.txt` | — | 接受 |

## D. 语义/措辞层面的已知瑕疵（不改变真值）

| ID | 位置 | 问题 | 严重度 | 处理 |
|---|---|---|---|---|
| D1 | 行189 “$8\cdot16=128$ sets” | 128 是参数选择数；互异 $H$ 只有 77 个（带重数 1,2,6,7,8）。 | 文字（非数学） | 建议改为 “128 parameter choices (77 distinct sets)” |
| D2 | 行88 “This is ... specialization ... of [dai, Lemma 3.2]” | Dai Lemma 3.2 不是 Stroud (I.2) 的逐字特例；只是同型的方向凸性条件比较。 | 归属/措辞 | 改写为 “inspired by / adapted from Dai Lemma 3.2”；正确性由本节自证 |
| D3 | 行158 “The scale is $10^{22}$” | 仅指 Python `verify-repeated-prime.py`；独立的 C++ 用 $10^{15}$。 | 文字 | 注记即可 |
| D4 | 行52–58 “conditional hit probability is ...” | 未写出“任一数字的条件质量 $\le3/(2q)$”，这正是后续逐步条件化的定量输入。 | 可修补叙述 | 补一句 |
| D5 | 行88 max 的 increasing differences | “Their maximum preserves increasing differences” 对任意函数不真；这里靠 $F_2-F_1$ 随 $\Delta$（从而随 $A,B$）单调（single crossing）。 | 可修补叙述 | 补写；Lean 已分拆引理 |
| D6 | 行69 尾部求和/极限 | 极限与无限和的交换只以一句“only increases”带过；对实际有限系统是有限的，用单调收敛可得。 | 可修补叙述 | 补一句 |
| D7 | 行125 B2/B3 的 disjoint 损失 | 用了未写的纤维切片与中点不等式细节（$(4-j)/2$；整数性把 $j=3$ 的 $1/2$ 变成 1）。 | 可修补叙述 | 补写 |
| D8 | 行297 “$(a-1)(b-1)-1\ge7$” | 这是对 $Z=1$（系数 −1）成立；对一般 $Z$ 的原始系数 $(a-1)(b-1)-Z\ge0$。行文可能被误读。 | 可修补措辞 | 明确“先丢 $Z\ge1$ 的 $Z-1$ 份 $f(A)$，之后用系数 −1 的 $G_f$” |
| D9 | 行158 “verified ... 294 report” | 294 条报告是 `Audit.lean` + `Trust.lean` 的合计（README/verify.ps1 断言）。 | 文字 | 注明来源 |
| D10 | 行341 “The first calculation uses verify-repeated-prime.py” | Part II 的 profile 枚举其实在 C++ `tau-seven-masks.cpp`，`verify-tau-seven.py` 只做价格表与上界构造。 | 文字 | 校正文件名即可 |

## E. 明确未做/不能声称的

| ID | 事项 | 状态 |
|---|---|---|
| E1 | 完全独立的、不依赖作者代码的 Part II 价格表全量复算（7 张表、全部 136,519 条） | 未做（本轮仅复核了作者 C++ 的输入/输出一致性、独立重算模板/极大向量、tight.py 两例）；`[open]` 待独立重做 |
| E2 | 把 `native_decide` 的闭布尔检查改用内核可约的证明/独立卫星证书 | 未做；`[open]`（这是剩余最大信任缺口） |
| E3 | 对 $\tau_p$ 的精确值（如 $\tau_5$ 是 4 还是 5；$\tau_{11}$ 是 9 还是 10） | 未定；`[open]` |
| E4 | 世界优先权 | 只写“在已查公开文献中未找到”；不作“首次”声明 |
