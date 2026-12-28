# `p7-roof-audit`: 对 roof theorem、fiber average、p=5 校准与 §5A roof-aware 放松的独立审计

> **Archive correction note (2026-12-28).** This audit originally checked the
> conditional algebra of the \(G_1\)-based dichotomy but missed that \(G_1\)
> is trivially false (\(q_1=3\le4\); three singleton boxes on coordinate 1
> cover \(Q_{12}\)). The appended correction (§8, written after the report
> body below) retracts those vacuous consequences. Any recommendation above
> to prove \(G_1\) is superseded. The roof theorem, conditional fibre-average
> inequality and p=5 calibration remain confirmed.

*独立敌意审计子代理 `p7-roof-audit`，2026-12-28。只读 tracked 文件；本审计的全部新文件只在 `.work/p7_roof_audit/`。没有修改、staged、commit 或 push 任何 Git-tracked 文件。这是 squarefree box-cover checkpoint，不是官方 Erdős–Selfridge / Erdős #7 问题。*

## 0. 快照与结论摘要

审计对象：

- `.work/p7_obstruction_slice/REPORT.md` **12:20 版本**，
  SHA-256 `1ba1050ee9214852acbb513194b93b4a25572b83e6f959b0f38e68380e2862db`，
  545 行；快照 `.work/p7_roof_audit/REPORT_snapshot.md`。
- 同一路径 **12:29/12:30 更新版本**，新增 §5A 与 `roof_lp_audit.py`，
  SHA-256 `9f8f46dee0054838b6b30f75b7b5c1149d357dc17ccf1ee7025b0f64e3fea85c`，
  772 行；快照 `.work/p7_roof_audit/REPORT_snapshot_1230.md`。审计时两者都复核；以下以更新版为准，原 12:20 内容的检查全部保留。

**总体判断：**

| 对象 | 审计结论 |
|---|---|
| Theorem A（last-coordinate roof theorem） | **正确**（在 S6d 基数与 \(p_n>4n\) 下），未发现漏算、方向冲突或覆盖重数错误。仅 §0 有一处关于 "triple 不必有四个 boxes" 的措辞歧义（见 §2.4）。 |
| Theorem B（fiber-average atom inequality） | **正确**，条件于已接受的 SCAL 及其 audit-repaired stage-union/conditional-atom 形式。本质上是 `.work/alln_atom/` 不等式对任意坐标 \(i\) 的重新编号；空方向 atom 已被 singleton-free 正确排除。精确分数与数值均复算通过。 |
| \(p=5,r=3,n=8\) 校准 | **全部复算通过**：hole=2112、min roof mult=15、min distinct roof directions=6、roof 单独不覆盖、\(A_8\)+pair projections 覆盖、max A-coverage=6。见证哈希与 STATUS 一致。 |
| Proposition C（§5A.1） | **正确**（存在性等价与 splitting 的更强条件均正确）。注意它依赖 \(d_{13}=1\)，且只到 8-cover 的存在性层面；last-coordinate origin 与 pair-box overlay 未被捕获。 |
| (C1)–(C6)（§5A.2） | **结论方向正确，但报告中两处书写需要修正**：(i) `check.gap(w,0,None)` 对 pure-\(yz\) 表用的是 \(W_L=W-4M\)，不是 \(W\)；(ii) 代码用 `check.gap`，所以数值检查是保守且正确的，但 (C1)–(C2) 的公式应把 margin 写成 \((D-H)W_L-\mathrm{Geo}\) 或说明 \(w\) 已支撑在 residual \(R\) 上。 |
| `.work/s6d_sliceavg` 的 \(L_{\mathrm{tot}}\le4\Pi S(w)\) | **确有缺口，且是真实缺口**：漏掉了 prefix 为空、整体落在 tail 的 private 方向。给出了显式反例：表 `1111222200445566` 上某个 4-admissible private family 的 charge 为 \(88{,}308{,}219.00\ldots>4\Pi S(w)=62{,}758{,}989.45\ldots\)。正确的统一上界应至少加入 \(4W(\Pi-1)\)（或更弱的 \(4\Pi(S+W)\)）。建议更新 `.work/AUDIT_NOTICES.md`。 |
| (C7) 全局 LP | 数学上是**有限有理 LP**（concave piecewise-linear 最大化，epigraph 变量），但必须把 residual \(R\)/345 类、\(W_L\) 记账和 support 纳入才是真正的 roof 证书；目前没有优化结果，报告对此是诚实的。 |
| §5.3 的 "S6b reduction" 说法 | 若指 n=13 的无条件证明，**不成立**；S6b 形状强制只在 dimension 12，且 `.work/s6e_n13/` 已明确警告它在 n=13 不可用。§5A 开头已正确改为“conditional on the S6d/S6b prefix ansatz”，但 §5.3 item 1 的 "would prove n=13 under the S6b reduction" 仍应加同样限定。 |

接受状态不变：\(r_7^*(n)=5\ (5\le n\le12)\)，\(4\le r^*_\infty(7)\le5\)，\(r^*_\infty(7)\) 仍 `[open]`；本审计没有产生任何新 cover 或新的无条件 \(n=13\) 排除。

## 1. 读取的输入

已读：`AGENTS.md`、`START_HERE.md`、`STATUS.md`（S1–S6e、S9、S10 及 S7/S8 相关段）、`OPEN_PROBLEMS.md`、`RETRACTIONS.md`、`.work/AUDIT_NOTICES.md`、目标 REPORT 两个快照；以及目标引用的 `.work/alln_struct/REPORT.md`、`.work/alln_compression/REPORT.md`、`.work/alln_independence/REPORT.md`、`.work/b13_largen/REPORT.md`、`.work/alln_atom/REPORT.md`、`.work/alln_slice_audit/REPORT.md`、`.work/s6d_sliceavg/REPORT.md`、`.work/s6e_n13/REPORT.md`、`artifacts/slice_n12/{PROOF.md,check.py,tables.txt}`、`artifacts/weighted_prefix/PROOF.md`、`artifacts/joint_prefix/PROOF.md`（相关段）、`artifacts/lns8/` 及 `artifacts/p7r5n5/` 文件。没有读启动之后其他新并行目录中的新报告；`roof_lp_audit.py`、`lift5_attempt.py` 与 `s6d_sliceavg` 是目标明确引用的输入，已读。

验证脚本都在 `.work/p7_roof_audit/`：

- `independent_thresholds.py`
- `independent_p5.py`
- `check_p5_containment.py`
- `prefix_empty_counterexample.py`
- `scan_prefix_empty.py`
- `REPORT_snapshot.md` / `REPORT_snapshot_1230.md`

## 2. Theorem A（last-coordinate roof theorem）逐步核对

### 2.1 假设与 \(H\neq\varnothing\)

设 \(n\ge13\) 是最小维度，\(\mathcal F\) 是 \(Q_n=\prod_{i=1}^n[q_i]\) 的 singleton-free 4-admissible cover，\(q_i=p_i-4\)。令 \(A\) 为不含 \(n\) 的 boxes，\(H=Q_{n-1}\setminus\cup A\)。

- 对 \(i=n\)：若 \(A\) 覆盖 \(Q_{n-1}=Q_{n-1}\)，则 \(A\) 是 singleton-free 4-admissible cover of \(Q_{12}\)（当 \(n=13\)）或 \(Q_{n-1}\)（当 \(n\ge14\)）；前者与 S6d 矛盾，后者与 \(n\) 最小矛盾。故 \(H\neq\varnothing\)。
- 报告中“对每个坐标 \(i\)，avoiding 子族不能覆盖其 residual box”的更强说法也成立：删除 \(q_i\) 后的坐标序列排序后坐标wise dominate \(Q_{n-1}\)，限制到较小的 \(Q_{n-1}\) 仍是 singleton-free 4-cover，矛盾。这里用的是 sorting/domination，不改变方向的 singleton-free 性。

### 2.2 \(d_n\) 与 \(G\) 的 admissibility

\[
d_n=q_n-4(n-1)=p_n-4n.
\]

`alln_struct` 已给出 \(p_n>4n\) 对 \(n\ge13\)（\(13\le n\le20000\) 数值验证，\(n\ge55\) 用 \(p_m>m\log m\)）；因此 \(d_n\ge1\)。前几个值复算为

\[
(d_{13},\ldots,d_{20})=(1,3,1,3,3,1,3,3).
\]

\(G\) 是含 \(n\)、方向大小至少 3 的 boxes 投影后的 multiset。原方向 \(S\ni n\)、\(|S|\ge3\) 投影到 \(S\setminus\{n\}\)，大小至少 2；原方向 \(S\) 最多 4 个 boxes，因此每个投影方向也最多 4 个（计数重数）。所以 \(G\) 4-admissible、singleton-free。正确。

### 2.3 重数下界 (3)

固定 \(x\in H\)。对每个 \(t\in[q_n]\)，点 \((x,t)\) 必须由某个含 \(n\) 的 box 覆盖。含 \(n\) 的 pair boxes 只有 \(\{j,n\}\)（\(j<n\)），每个方向最多 4 个，总共至多 \(4(n-1)\) 个。每个 pair box 固定一个 \(t\)，至多覆盖一个 \(t\)；而方向大小至少 3 的 boxes 也各固定一个 \(t\)。因此未被 pair boxes 覆盖的至少

\[
q_n-4(n-1)=d_n
\]

个 \(t\) 值必须由高元 boxes 覆盖。对这些 \(t\)，对应的投影 \(C\) 含 \(x\)，且不同的 \(t\) 给出不同的 boxes。于是

\[
\#\{C\in G:x\in C\}\ge d_n.
\]

这一计数没有遗漏方向大小 \(\ge3\) 的 boxes，也不受方向冲突影响。若 boxes 允许重复模式，计数只会更大；每个 \(t\) 至少一个 box 的论证仍然成立。正确。

### 2.4 其余 part (1)–(5)

- (1) 正确（见 2.2）。
- (2) 的 \(A\cup G\) 是 8-admissible cover of \(Q_{n-1}\)：\(A\) 4-admissible，\(G\) 4-admissible，所以并集每方向至多 8；\(x\notin H\) 由 \(A\) 覆盖，\(x\in H\) 由 (3) 的 \(d_n\ge1\) 得由 \(G\) 覆盖。正确。
- (3) \(d_n|H|\le\sum_{C\in G}|H\cap C|\le\sum_{C\in G}|C|\le |Q_{n-1}|4(\prod_{i<n}(1+1/q_i)-1-\sum_{i<n}1/q_i)\)。正确；系数 \(4\) 来自每方向最多 4 个 boxes，且 \(G\) 无 singleton 方向。
- (4) compressed normal form：`alln_struct` Lemma 2.2（NF）与 `alln_compression` Lemma I（containment avoidance）的证明都成立且不用 SCAL。取 \(F\) 为最小 boxes、再最小 \(\sum|\operatorname{dir}|\) 的 cover。对 \(G\) 的方向 \(R\)，存在 used direction \(T=R\cup\{n\}\)（\(|T|\ge3\)）；\(R\) 是 \(T\) 的 proper subset，故 \(b_R=4\)，且这四个 \(R\)-boxes 都不含 \(n\)，故都在 \(A\)。Lemma I 说明任意 \(T\)-box 在 \(R\) 上的 pattern 不等于任一 \(R\)-box 的 pattern，因此 \(G\) 的 pattern 与 \(A\) 的四个 pattern 不交。正确。唯一小瑕疵在 §0 的 "though that triple need not itself have four boxes"：若环境高元方向 \(T\) 的大小恰为 3，则这个 triple 作为 maximal used direction 确实可能少于 4 个 boxes；若 \(|T|>3\)，则 \(T\) 的每个 triple proper subset 都被 NF 强制有 4 个 boxes。因此 §0 的 qualifier 只对 \(|T|=3\) 的情形可能成立；§2 Theorem A part (5) 的正式表述（没有该 qualifier）是正确的。建议把 §0 那句话改为 "a used triple containing \(n\) exists; if the ambient used direction itself has size 3 it need not be saturated."
- (5) 由 (3) 的 \(H\neq\varnothing\) 得 \(G\neq\varnothing\)，故存在含 \(n\) 的高元 box；NF 又给出其 proper subsets saturated。正确。

### 2.5 密度式 (R1) 与数值

\[
C_{n-1}^{\ge2}:=4\left(\prod_{i=1}^{n-1}\left(1+\frac1{q_i}\right)-1-\sum_{i=1}^{n-1}\frac1{q_i}\right).
\]

- \(n=13\)：\(C_{12}^{\ge2}=28902818172092/14889810110175=1.941113953652\ldots\)；\(d_{13}=1\)，故 (R1) 只是 \(|H|\le1.941|Q_{12}|\) 的平凡界。
- \(n=14\)：\(C_{13}^{\ge2}=2.059649899138\ldots\)；\(d_{14}=3\)，故 \(|H|/|Q_{13}|\le0.686549966\ldots\)。复算通过。
- “\(d_n\sim n\log n\) 而 \(C_{n-1}^{\ge2}=O((\log n)^4)\)”：前者正确（\(p_n\sim n\log n\)）；后者作为上界正确，虽然实际上由 Mertens 乘积 \(C=O(\log n)\)，报告写得偏松但无误。

Theorem A 的证明完整，没有发现反例或缺口。

## 3. Theorem B（fiber-average）审计

Theorem B 说对 singleton-free 4-admissible cover \(F\) of \(Q_n\)、任意坐标 \(i\)、任意 schedule \(c=(c_j)_{j\ne i}\)、\(1\le c_j\le q_j\)：

\[
q_i(1-U^{(-i)}(c))\le4\left(\prod_{j\ne i}\left(1+\frac{c_j}{q_j}\right)-1\right). \tag{F}
\]

证明逐步核对：

1. 令 \(A\) 为不含 \(i\) 的 boxes，\(V\) 为含 \(i\) 的 boxes 的投影 multiset。对 \(y\in Q_{\widehat i}\)，令 \(\alpha(y)\) 为 \(A\) 覆盖重数，\(\nu(y)\) 为 \(V\) 覆盖重数（含重数）。若 \(\alpha(y)=0\)，则对每个 \(t\in[q_i]\)，\((y,t)\) 必须由含 \(i\) 的 box 覆盖，且该 box 的投影含 \(y\)、固定唯一 \(t\)。故 \(\nu(y)\ge q_i\)，即
   \[
   q_i\mathbf 1_{\alpha=0}(y)\le\nu(y).
   \]
   这一步正确。
2. 对 \(A\) 使用已接受的 SCAL construction：得到 tail 上的 measure \(\mu_c\) 与 stage unions \(E_j\)，且
   \[
   \mu_c(E_j)\le c_j\,\mathbb E\left[\left(\frac{4(2^{K_{j-1}}-1)}{q_j}-\left(1-\frac1{c_j}\right)\right)_+\right],\qquad B_i\sim\mathrm{Bernoulli}(c_i/q_i).
   \]
   这与 `alln_slice_audit` §4.2 的 repaired proof 一致；该 construction 只要求 \(A\) 是 singleton-free 4-admissible，不要求 \(A\) 覆盖（上界部分不使用 coverage）。因此
   \[
   \{\alpha\ge1\}\subseteq\bigcup_jE_j,\qquad \mu_c(\alpha=0)\ge1-U^{(-i)}(c).
   \]
   若 \(\mu_c\) 的 stage unions 只覆盖 \(A\) 的 boxes，这一步正是使用“covered by \(A\) 的点属于某 stage”的并集界；没有误用 \(\mathbb E_{\mu_c}[\sum\mathbf1_{E_j}]\ge\) coverage 这种反向/错误的 statement（原 `.work/alln_atom/` 的旧 gap 已在 `alln_slice_audit` 修复）。正确。
3. 结合 pointwise \(\nu\ge q_i\mathbf1_{\alpha=0}\)：
   \[
   q_i(1-U^{(-i)}(c))\le q_i\mu_c(\alpha=0)\le \mathbb E_{\mu_c}[\nu].
   \]
   正确。
4. \(V\) 在 tail 上是 4-admissible：tail 方向 \(R\) 来自唯一原方向 \(R\cup\{i\}\)，每方向至多 4 个 boxes；因为 \(F\) singleton-free，\(R\ne\varnothing\)，所以没有空方向/空 atom。由 conditional-atom bounds \(c_j/q_j\) 和 linear cylinder comparison：
   \[
   \mathbb E_{\mu_c}[\nu]\le4\sum_{\varnothing\ne R\subseteq[n]\setminus\{i\}}\prod_{j\in R}\frac{c_j}{q_j}
   =4\left(\prod_{j\ne i}\left(1+\frac{c_j}{q_j}\right)-1\right).
   \]
   这里用到的 condition atom bound 对所有 coordinate cylinders 成立（通过对 increasing prefixes 的条件原子界取平均），与 `alln_atom`/`alln_slice_audit` 的用法相同。正确。
5. 因此 (F) 正确；重排 (8) 也只是代数等价。

**关于“zero/empty atom”与 batching：** (F) 对 singleton-free \(Q_n\) 陈述，坐标 \(i\) 没有 direction \(\{i\}\) 的 boxes，所以 \(V\) 没有 \(\varnothing\)-direction atom；右端乘积也正确地排除了空子集（从 \(\prod(1+c_j/q_j)-1\) 得到）。没有重蹈 `.work/alln_new2/` 删掉整个 empty atom 的错误，也没有把 (F) 和 `.work/s6d_sliceavg/` 的 retired budget-only/AUG 混同；报告 §3 明确区分，正确。

**与已有结果的 relation：** Theorem B 实际上就是 `.work/alln_slice_audit` §4.2 的 \((7-v)(1-U)\le4(P-1)\) 在 free-box、任意坐标、\(q_i\) 代替 \(7-v\) 后的重新编号；其新内容主要是把坐标一般化并在报告中单独命名。它并不提供比 `alln_atom` 更强的新机制，报告也没有声称更强的机制；作为 `[proved] conditional on SCAL` 是合适的。

**精确数值（已用独立脚本复算）：**

\[
\prod_{j=1}^{12}\left(1+\frac1{q_j}\right)-1
 =\frac{591140863}{407103489}=1.4520653322\ldots ,
\]
\[
U^{(-13)}(1)=\frac{28902818172092}{14889810110175}=1.9411139537\ldots ,
\]
\[
1-\frac4{49}\left(\prod_{j=1}^{12}\left(1+\frac1{q_j}\right)-1\right)
 =\frac{17583507509}{19948070961}=0.8814640545\ldots .
\]

注意 \(U^{(-13)}(1)=C_{12}^{\ge2}\)：在 \(c=1\) 时
\[
\sum_j\frac4{q_j}\left(\prod_{i<j}\left(1+\frac1{q_i}\right)-1\right)
=4\sum_{|R|\ge2}\prod_{i\in R}\frac1{q_i}.
\]
这一恒等式复算无误。各坐标 \(i\) 在 \(c=1\) 的阈值复算为

\[
-0.168774,\ 0.320375,\ 0.443601,\ 0.592804,\ 0.641140,\ 0.710105,\ 0.775060,
\]
\[
0.790704,\ 0.826847,\ 0.844728,\ 0.852353,\ 0.865559,\ 0.881464,
\]

与报告一致且随 \(q_i\) 递增。Right side \((8)\) 在任意 \(c\) 上被 \(c=1\) 的阈值控制（因为 \(c_j\ge1\) 时 \(\prod(1+c_j/q_j)\) 最小），所以确实最大阈值在 \(i=13,c=1\)。报告说“其他坐标未单独优化 schedule”是诚实的；我另外用 `.work/alln_struct/scalar_lib.py` 的 optimizer 对 13 个 tail 各跑了一次（仅 `[numerical]`）：得到最小值 \(i=1,\ldots,13\) 为
\[
0.274506,\ 0.533212,\ 0.632806,\ 0.812641,\ 0.867255,\ 0.928857,\ 1.004933,
\]
\[
1.020725,\ 1.053229,\ 1.067154,\ 1.072773,\ 1.089646,\ 1.105421,
\]
均高于各自 \(c=1\) 阈值，最小数值 margin 约 \(0.1892\)（\(i=3\)），\(i=13\) 约 \(0.22396\)。所以报告的数值结论对全部坐标也成立，但仍只是优化器输出，不是 all-schedule 下界。报告把 “SCAL alone cannot yield the required contradiction” 放在 `[numerical]` 语境中是正确的；若读到 §0 时把它当成定理，应加 “numerically”。

## 4. \(p=5,r=3,n=8\) 校准审计

直接独立解码 `artifacts/lns8/best_family8.json`（SHA-256 与 STATUS 一致：`ee653a...`），不导入目标脚本，重算结果：

| 量 | 复算结果 |
|---|---:|
| \(A_8\)（不含坐标 8 的 boxes） | 360 |
| 含坐标 8 的高元 boxes（projected \(G_8\)） | 360 |
| 含坐标 8 的 pair boxes \(\{j,8\}\) | 21（7 个方向 × 3） |
| \(H_A\subset Q_7\) | 2112 / 2,867,200 |
| \(d_8=26-3\cdot7\) | 5 |
| \(H_A\) 上 \(G_8\) 最小重数 | 15 |
| \(H_A\) 上 \(G_8\) 最小不同方向数 | 6 |
| \(G_8\) 单独覆盖 \(Q_7\)？ | 否（全域最小值 0） |
| \(A_8\) 加所有 pair projections 覆盖 \(Q_7\)？ | 是（0 holes） |
| \(Q_7\) 上 \(A_8\) 最大覆盖重数 | 6 |
| \(Q_8\) 上 741 个 non-singleton boxes 覆盖 | 0 holes，min 1，max 7 |

另外独立验证了 \(p=5,r=3\) witness 的 \(r=3\) 版本 containment avoidance：对全部 comparable \((S,T)\)（\(|T|\ge2\)）检查 15,102 次，0 个违规；其每个方向恰有 3 个 boxes（full-simplex saturated），所以 Theorem A 的 part (4) 的 \(r=3\) 类比也成立。注意：该 witness 不一定是 minimal-box 的压缩 cover，且 \(n=8\) 是否是该 \(p=5,r=3\) 问题的最小维度我们没有另行证明；因此这个校准严格检验的是 (3)/(R1)、8-admissibility/覆盖加强命题与 containment 结构，不检验“n 最小”假设本身。报告只把它用作一致性校准，没有把它当作主问题的反例，这是正确的。

结论：p=5 校准的所有数值、方向数和覆盖/不覆盖判断均正确。

## 5. 更新版 §5A（roof-aware finite relaxation）审计

### 5.1 Proposition C

Proposition C：对 \(Q_{12}\)，下列等价：

1. 存在 4-admissible singleton-free \(A,G\)，\(G\) 的所有方向大小至少 2，且 \(G\) covers \(Q_{12}\setminus A\)；
2. 存在 8-admissible singleton-free cover of \(Q_{12}\)。

审计：

- (1)⇒(2)：\(A\cup G\) 每方向至多 \(4+4=8\)，singleton-free，覆盖。正确。
- (2)⇒(1)：对每个方向，任选顺序，把前 4 个 boxes 放入 \(A\)，其余的放入 \(G\)。若该方向至多 4 个则全部进 \(A\)。则 \(A,G\) 各 4-admissible、singleton-free；\(G\) 方向大小至少 2；任何未被 \(A\) 覆盖的点由 \(C\) 的某个 box 覆盖，该 box 属于 \(G\)。正确。
- "A has exactly four boxes in every direction used by G, and patterns are disjoint"：若方向有 \(k>4\) 个 boxes，\(A\) 恰有 4 个，\(G\) 有 \(k-4\) 个；若 \(k\le4\)，\(G\) 不用该方向。同一方向的 patterns 在 splitting 后互不相同且 \(A,G\) 不交。正确（需先假定每个方向的 boxes patterns 互异；如有重复先删去，删去不破坏覆盖或等价性，报告也写明 distinct）。
- "A has a hole"：\(A\) 是 4-admissible singleton-free on \(Q_{12}\)；若覆盖则与 S6d 矛盾。正确。
- 注意：这个等价只使用 \(d_{13}=1\)。对一般 \(n\)，Theorem A 的 \(G\) 要覆盖 holes 至少 \(d_n\) 次；当 \(d_n>1\) 时，“纯粹 8-admissible”并不编码这个重数条件。报告 §5A 标题明确是 \(Q_{12}\)/dimension-12 ansatz 下的分析，所以不构成错误，但 “Theorem A's structural hypotheses ... not stronger” 这句话应理解为 n=13 且不考虑 last-coordinate origin/pair-box overlay 的版本。报告在 "Consequence" 旁边确实排除了 origin 与 overlay，并说明仅存在性层面；建议再显式写出 \(d_{13}=1\)。

### 5.2 (C1)–(C6) 的测度推导

**核心机制。** 对 4-admissible \(A\)（不必覆盖）以及 pure-\(yz\) 权重表 \(w\)，把 S6a/S6d 的 tail union-bound/convex-comparison 的“上界一半”应用到 \(A\)：S6a 的事实是，对任意 4-admissible \(A\)，在 tail law 下 \(A\)-covered 的质量不超过它的 stage charge；coverage 只用于把 \(1\) 写成 \(1\le\) charge。因此报告把 `check.gap` 解释为尾部测度上的 hole-mass 下界，是合理的重新解释，但严格说它不是 STATUS 中 S6d 定理字面上的“cover 必要条件”，而是它的证明中不依赖 coverage 的那一半。建议在文字中说清这一点，不要写成直接引用 S6d 的已知推论。

**具体 re-derivation。** 对每个 prefix \(u\)，S6d 的 tail law 用 atom bounds \(1/d_j\)，其中 \(d=(9,11,15,13,15,21,25,11,15)\)（不是 \(q_j\)）。若 \(A\)-covered 的 tail 质量在 \(u\) 处为 \(S_A(u)\)，则 S6a/S6d 的有限比较给出
\[
\sum_u w(u)S_A(u)\le\frac{HW+\mathrm{Geo}_A(w)}{D},
\]
这里 \(D=\prod_jd_j=25{,}084{,}434{,}375\)，\(H=599{,}983{,}000\)，\(\mathrm{Geo}_A(w)\) 是 `check.gap` 里的 full geometry upper bound。结合
\[
\mu_w(H_A)=W-\sum_u w(u)S_A(u)\ge W-\frac{HW+\mathrm{Geo}_A(w)}{D}
=\frac{(D-H)W-\mathrm{Geo}_A(w)}{D}
\]
得到报告 (C2) 的形式。正确，但有两个 important caveats：

1. **\(W\) vs \(W_L=W-4M\)（对 d=0 pure-\(yz\) 表）。** S6d §4 的 `check.gap(w,0,None)` 实际用
   \[
   W_L=W-(4-0)M=W-4M
   \]
   作为左边 \(W\) 的 lower bound，再减去 upper(w)；因为四个 xyz 点可以任选，表权重 \(w_0\) 在这些点上的总权重至多 \(4M\)。所以
   \[
   \texttt{check.gap}(w,0,\text{None})=(D-H)(W-4M)-\mathrm{Geo}(w),
   \]
   不是报告文字写的 \((D-H)W-\mathrm{Geo}\)。对 `1111222200445566` 例如 \(W=9{,}246{,}374\)，\(M=100{,}000\)，\(W_L=8{,}846{,}374\)。报告 §5A.2 的 “the d=0 tables ..., for which \(W_L=W\)” 是**错误**的。
   - 但脚本 `roof_lp_audit.py` 使用的是 `margin=check.gap(w,0,None)`（即 \(W_L\) 版本），所以数值检查 **conservative/正确**；右侧用 `W=int(w.sum())`（full）则是对 G-coverage 的更大上界，也保守。结论不需要改变，但报告应改写 (C1)–(C2) 的 margin 定义，或直接把 \(w\) 取为已支撑在 residual \(R\) 上的真实权重并把右侧写成 \(W\ge W_L\)。
2. **S6a/S6d 的 upper bound 对 \(A\) 的 prefix placement 有要求。** §5A 开头已声明依赖 dimension-12 S6d/S6b prefix ansatz（345 类、994 表），该 ansatz 在 n=13 一般 cover 中未知；因此 (C1)–(C6) 都是 conditional，不是无条件 n=13 结果。报告这一点标注正确。

**结论：** (C1)–(C6) 的数学方向正确，但 (C1)/(C2) 的精确书写需要 W→W_L 修正；脚本用的是修正后的 conservative 版本，故其数值结论有效。

### 5.3 \(\Pi\)、七列表与 prefix-empty 缺口（独立反例）

\[
\Pi=\prod_{j=4}^{12}\left(1+\frac1{d_j}\right)=\frac{1048576}{556875}=1.882964758698\ldots
\]
与 `check.DEN=(9,11,15,13,15,21,25,11,15)` 一致。报告 (C3) 的 \(S(w)\) 定义与 `roof_lp_audit.py` 的 `S_priv` 一致（\(P_v(w)\) 为过 \(v\) 的三个 plane 权重和，lines 为三个方向的最大 line 权重，point 为最大点权）。

**报告指出 s6d_sliceavg 的 \(L_{\mathrm{tot}}\le4\Pi S(w)\) 漏掉 prefix-empty private 方向，独立核查结果：这是真的，而且不止“可能漏”。**

推理：对固定 tail 子集 \(T\)，private box 的方向 \(S=P\cup T\)，\(P\subseteq\{x,y,z\}\)。当 \(P\ne\varnothing\) 时，七个非空 prefix 方向（单点、pair、triple）被七列表覆盖，每个至多 4 个 boxes，其 prefix 权重被 \(S(w)\) 控制；当 \(P=\varnothing\)、\(T\ne\varnothing\) 时，direction 全部落在 tail，七个列表里没有它，但每个这样的方向仍可有至多 4 个 boxes，其 prefix cylinder 是**整个** \(G\)，权重为 \(W=\sum w\)。因此一个统一的（对所有 4-admissible private families 的）上界必须至少是

\[
4\Pi S(w)+4W(\Pi-1)\quad(\text{或更粗的 }4\Pi(S(w)+W)),
\]

而不是 \(4\Pi S(w)\)。注意 \(\Pi-1>0\)。

**显式反例。** 取 `.work/s6d_sliceavg` 的 325 个 pure-\(yz\) 表中 ratio 最大的表 `1111222200445566`（`check.expand` 展开）：

- \(W=9{,}246{,}374\)，\(M=100{,}000\)，\(S(w)=8{,}332{,}470\)。
- \(4\Pi S(w)=86{,}293{,}610{,}496/1{,}375=62{,}758{,}989.4516\ldots\)。
- 构造 4-admissible private family：对每个非空 tail \(T\) 和每个非空 prefix \(P\)，取 4 个方向 \(P\cup T\) 的 boxes，prefix pattern 取使 \(w(P\text{-cylinder})\) 最大的 pattern（若 \(T\ne\varnothing\)，tail 模式至少 13 种，可保证 4 个 distinct boxes）；\(T=\varnothing\) 时取该 \(P\) 的前 \(\min(4,\prod_{i\in P}q_i)\) 个最优 prefix pattern；\(P=\varnothing,T\ne\varnothing\) 时取 4 个 distinct tail patterns。每方向至多 4 个 boxes，admissible。其 `s6d_sliceavg` 定义的 charge 为
  \[
  L_{\mathrm{tot}}^{\max}
  =\frac{49176639457076}{556875}
  =88{,}308{,}219.0026\ldots
  >4\Pi S(w)=62{,}758{,}989.4516\ldots
  \]
  其中 tail-only 部分为
  \[
  4W(\Pi-1)=\frac{18185805368696}{556875}=32{,}656{,}889.5510\ldots .
  \]
  比值 \(L_{\mathrm{tot}}^{\max}/(4\Pi S)=1.40710\ldots\)。对所有 994 个表扫描，general private family 的最大比值为 \(1.419147\ldots\)（表 `1111222244455456`）。
- 报告修正后的 \(4\Pi(S(w)+W)=73{,}731{,}015{,}704{,}576/556{,}875=132{,}401{,}375.0026\ldots\) 确实覆盖这个反例；更紧的 \(4\Pi S+4W(\Pi-1)\) 也覆盖。因此报告的 `+W` 修复是**必要且正确**的（保守版）；严格说，最自然的修正是加 \(4W(\Pi-1)\)，报告用 \(4\Pi(S+W)\) 比它更松 \(4W\)。

**对 roof G（singleton-free，方向至少 2）的备注。** s6d_sliceavg 的 \(L_{\mathrm{tot}}\) 是全部 private projections（含 pair 产生的 singleton），上述反例直接针对它的 [proved] BND。对于 roof G 只用方向至少 2 的 private boxes，缺少的 tail-only 项仍存在（只是 \(T\) 的大小至少 2），所以七列表论证本身仍不完整，报告加 `+W` 是安全保守的。很值得注意：在我的 994 表扫描中，若**限制到 singleton-free 的 G**，旧的 \(4\Pi S\) 恰好都还成立（最大比值 \(0.7126<1\)）；但这只是数值巧合/可能被 T=∅ 处排除 singleton prefix 产生的 slack 抵消，并不是 s6d_sliceavg 已证明的推导，所以不应据此删去 `+W` 修复。这个 distinction 建议写入主线说明。

**关于旧 s6d_sliceavg 的数值结论。** 旧报告说“0 of 994 tables satisfy (CERT)”（其中 CERT 用 \(4\Pi S/49\)）。由于正确的上界更大，凡 margin 小于旧（较小）上界的表也必然小于新（较大）上界，所以“0 of 994 pass”的**负面结论**在正确的 conservative bound 下仍然成立；但这并不使旧的 \(L_{\mathrm{tot}}\le4\Pi S(w)\) [proved] 标签正确。旧的 (CERT) 证明和 BND 必须被更正；建议在 `.work/AUDIT_NOTICES.md` 增加一条，说明旧 BND 漏项、正确的 bound 为 \(4\Pi S+4W(\Pi-1)\le4\Pi(S+W)\)，且 `check.gap` 的 \(W_L=W-4M\) 记账。目标报告 §5A 的新检查（0/325，ratio ≤0.0014004）使用的正是 corrected bound，脚本也使用 `check.gap`，其数值可保留。

**对 s6d_sliceavg 的 `4P(w)` 与 `4S(w)` 子界：** 这两个只涉及非空 prefix 方向，不受 prefix-empty 项影响，报告引用它们作为“旧表远未接近 Farkas 证书”的说明是安全的；但不要把它们当作完整 private charge 的上界（完整上界需加 prefix-empty 项）。

### 5.4 49 层 (C6) 与数值

(C6) 的论证：对 n=13 的假设 cover，令 \(V\) 为所有含 13 的 boxes 的投影（包括 pair 和 high-arity）。固定 hole \(x\in H_A\)，对每个 \(t\in[49]\)，\((x,t)\) 的覆盖 box 的投影都含 \(x\)，且不同 \(t\) 给出不同的 boxes；因此 \(V\) 在 \(H_A\) 上的覆盖重数至少 49。对 \(V\) 的每个方向 \(S=P\cup T\)（\(S\ne\varnothing\)）仍有至多 4 个 boxes，于是
\[
49\,\mu_w(H_A)\le \mu_w(V\text{-covering})\le4\Pi(S(w)+W).
\]
结合 (C2) 得 \(49\,\text{margin}(w)/D\le4\Pi(S(w)+W)\)。逻辑正确；这里 \(V\) 允许 singleton 方向，但 `+W` 的完整上界已经覆盖所有非空方向，所以正确。

数值（脚本 `roof_lp_audit.py`，325 pure-\(yz\) 表、精确整数）：

- (C5) 违反数：0/325；比值 \(\text{margin}/(4D\Pi(S+W))\) 从 \(4.3524\times10^{-6}\) 到 \(0.001400409\ldots\)。
- (C6) 比值最大值 \(49\times0.001400409=0.068620\ldots<1\)；也无违反。
- 最小整数 margin \(13{,}135{,}614{,}271{,}755\)。

这些数值我独立复算与脚本完全一致。报告说 669 个带指定 \(xyz\) 点的表未检查，原因（需 separate fixed-point \(W_L\) accounting）正确；不要把这 325 表的结果推广成全部 994 表的 C5/C6 结果。

### 5.5 C7 的数学/有限性判断

报告定义
\[
\Phi(w)=\operatorname{margin}(w)-4D\Pi(S(w)+W),\qquad w\in\mathbb Q_{\ge0}^{189},\ W=1,
\]
并声称 (C7) 是有限有理 LP。审计要点：

- \(\operatorname{margin}(w)\) 是 `check.gap` 的凹函数（concave piecewise-linear）：\((D-H)W_L\) 是凹的（\(W_L\) 含 \(-4M\) 或更一般的 fixed 点项），减去 upper(w) 的凸 piecewise-linear。\(S(w)=\max_v P_v(w)+\sum_i\max_L w(L)+\max_u w(u)\) 是凸 piecewise-linear。因此 \(\Phi\) 是凹的、齐次的 piecewise-linear 函数（\(W=1\) 归一化后）。
- 这些 max/min 都是**有限个**线性型：centers \(v\in G\) 共 189 个；P_v 由三个 plane 的线性项；line 方向只有 x/y/z 三类，每类的 line 数有限（\(7\cdot9,3\cdot9,3\cdot7\)）；triple point 189 个；first-stage allocation 15 个分支；RAYS 系数三元组来自 `check.py` 的有限集合。所以引入 epigraph 变量后确实是一个有限的有理 LP（data 为整数），不是无限/非线性问题。这一点报告正确。
- 但要注意这是 **relaxation**：实际 S6d 表只允许支撑在某个 345 类的 residual \(R\) 上，并带对称/固定点约束；若把所有 \(w\in\mathbb Q_{\ge0}^{189}\) 都允许，正的最优值只说明放宽问题存在 Farkas 证书，不自动证明实际 cover 被排除。报告说“for each prefix shape class”且 (C7) 只是 finite LP 目标，并未声称已求值；要把正最优值变成 roof obstruction，需要：
  1. 把每个类别的 support \(R\)、可能的 fixed \(xyz\) 点以及 \(W_L\) 修正完整编码；
  2. 对求得的 rational \(w\) 用 exact arithmetic 复验 (C5)/(C6)；
  3. 才可称为 conditional on the ansatz 的 roof obstruction。
- “an infeasibility/Farkas dual certificate for \(\Phi\le0\) would show that no weight in this relaxation can produce a roof obstruction”：由于 \(w\ge0,W=1\) 的 simplex 非空，更准确的说法是“对 LP 的最优值 \(\le0\) 的对偶证书（Farkas dual）”。作为定性表述可以接受。
- 报告没有声称优化结果，这符合 scratch 的实际状态。

### 5.6 §5.3 的 S6b 说法

§5.3 item 1 写 “its infeasibility would prove n=13 under the S6b reduction”。这是报告唯一一处我认为需要明确纠正/加限定的已有文字：

- S6b 的 345 类和 994 表是 **dimension-12** 的 shape forcing；`.work/s6e_n13/REPORT.md` 已明确记录 “the 345 starting cases of S6d are a dimension-12 reduction; they are not justified at n=13 (the S6b shape forcing is not available there)”。
- 若一个 LP 只在 S6d/S6b prefix ansatz 下求解，其不可行最多证明“该 ansatz 下的 roof relaxation 不可行”，不能无条件证明 n=13。§5A 开头已经正确写明这一 conditional 性质，建议在 §5.3 的句子加上 “inside the S6d/S6b prefix ansatz (not known for general n=13)”，否则读者会误以为 S6b 可直接用于 n=13。

## 6. 证据等级/标签审计

- Theorem A（上述假设下）：`[proved]` 成立。其 parts (1)–(5) 成立；`(R1)` 成立。需注意 §0 的 triple qualifier 只在 \(|T|=3\) 时可成立。
- Theorem B 与 (8)：`[proved]` conditional on accepted SCAL and its repaired stage-union/sequential form；成立。它本质上是 `alln_slice_audit` §4.2 的坐标重命名，不是独立于 SCAL 的新定理。
- \(p=5\) 校准的所有数值：`[verified]` 成立；独立复算一致。
- SCAL 下界/数值 \(m(q_{12}),m(q_{13})\) 等：`[numerical]` 标签正确；我额外跑 13 个 tail 的数值也支持其结论，但仍是 optimizer 输出，不能当作 all-schedule 下界。`SCAL alone cannot yield the required contradiction` 只能在 `[numerical]`/conditional 意义下使用。
- Proposition C、fractional 8-cover：`[proved]` 成立（Proposition C 不依赖 SCAL；fractional LP 的 3.882227907 是精确有理数）。注意 Proposition C 的存在性等价只在 \(d_{13}=1\) 且忽略 origin/overlay 时成立。
- (C1)–(C6)：`[proved]` conditional on the S6d/S6b dimension-12 prefix ansatz（以及 S6a/S6d 的 union-bound half），方向正确；但 (C1)–(C2) 的 \(W\) 应改为 \(W_L\)（或说明 w 支撑在 R 上）才能与 `check.gap` 一致。脚本的数值检查是可保留的。
- `.work/s6d_sliceavg` 的 \(L_{\mathrm{tot}}\le4\Pi S(w)\)：原 `[proved]` 标签 **不应保留**；这是本审计发现的一个真实 corrrection。正确的 safe bound 为 \(4\Pi S+4W(\Pi-1)\le4\Pi(S+W)\)。
- (C5)/(C6) 的 0/325 违反、ratio 范围、min margin：`[verified]` 成立（exact integer arithmetic）。不能把 325 表结论扩展到 669 个 fixed-\(xyz\) 表。
- (C7) 的优化、integral 8-cover 存在性、无条件 n=13 roof 排除：`[open]`，报告标签正确。

## 7. 下一步是否有希望

1. **Theorem A/B 本身不关主问题。** Theorem A 的 \(n=13\) 只有 \(d_{13}=1\)，而 \(C_{12}^{\ge2}=1.941>1\) 使 (R1) 在第一个维度完全平凡；Theorem B 的数值最优点远高于所需阈值（所有坐标数值上都有正 margin，最小的约 0.189），单靠 SCAL/fiber average 没有接近矛盾。报告的 “SCAL alone cannot yield the required contradiction” 作为数值判断是稳健的（但仍非证明）。
2. **Proposition C 的 8-cover 等价是一个负面的简化：** 结构性/饱和性条件在允许 8-budget 后没有额外约束力；fractional 8-cover 还是可行的（coverage 3.88），所以不能靠 marginal LP/Farkas 排除 roof relaxation。真正困难的是**整数 8-cover 的存在性**，报告没有构造它，也没有排除它。
3. **Roof-aware LP 是定义明确的有限目标，但当前条件很强：** 它要依靠未证明的 dimension-12 S6d/S6b prefix ansatz；即使 (C7) 有正最优值，也只在 ansatz 内给出条件性 obstruction。旧 325 表的 (C5) ratio 至多 0.0014（需约 714 倍改善才到违反），(C6) ratio 至多 0.0686（需约 14.6 倍改善）。因此旧表远远不够；需要真正新的 weight table（以及一个新机制证明 prefix ansatz 在 n=13 也适用），否则这个路线不立即有希望。
4. **更现实的方向（审计视角）：** (a) 证明一个不依赖 S6b shape forcing 的 n=13 必要结构（或证明 G1），(b) 寻找 new integral 8-cover / 13-cover construction，(c) 若坚持 averaged 方法，需要把 +W 修正后的 roof-aware 容量与某个正的 hole-weight lower bound 结合，而不仅是现在的 nonemptiness/极小 density lower bounds。当前材料没有给出这样的 lower bound。
5. 状态不变：本审计没有发现新的 cover、没有发现新的无条件 obstruction；\(r^*_\infty(7)\) 仍 open。

## 8. 复现命令

```sh
python3 .work/p7_roof_audit/independent_thresholds.py
python3 .work/p7_roof_audit/independent_p5.py
python3 .work/p7_roof_audit/check_p5_containment.py
python3 .work/p7_roof_audit/prefix_empty_counterexample.py
python3 .work/p7_roof_audit/scan_prefix_empty.py
python3 .work/p7_obstruction_slice/roof_lp_audit.py    # 复现目标的 325 表检查
python3 .work/p7_obstruction_slice/lift5_attempt.py     # 复现 11,443 holes
```

关键独立脚本输出（摘要）：

- `independent_thresholds.py`: \(P-1=591140863/407103489\)，\(C_{12}^{\ge2}=U^{(-13)}(1)=28902818172092/14889810110175\)，threshold \(=17583507509/19948070961\)；\(C_{13}^{\ge2}/3=0.686549966\ldots\)。
- `independent_p5.py`: `Q_8` 0 holes, min 1 max 7；A=360 boxes, G=360 boxes；H=2112；min G mult=15；min distinct directions=6；G alone not cover；A+pair projections 0 holes；A∪G 0 holes；d8=5。
- `prefix_empty_counterexample.py`: table `1111222200445566`；max \(L_{\mathrm{tot}}=49176639457076/556875\)；\(4\Pi S=86293610496/1375\)；max exceeds \(4\Pi S\)；max \(\le4\Pi(S+W)\)。
- `scan_prefix_empty.py`: 994 tables; max all-private ratio vs \(4\Pi S\) \(=1.419147\ldots\)；max singleton-free ratio \(=0.712615\ldots\)。这支持“s6d_sliceavg 的 general BND 失败，但 roof G 的旧界在这些表上数值上仍成立；安全修复仍应保留”。

## 9. 对主线的最小建议

1. 在 `.work/AUDIT_NOTICES.md` 增加一个 notice：
   - `.work/s6d_sliceavg` 的 (BND) \(L_{\mathrm{tot}}\le4\Pi S(w)\) 漏掉 prefix-empty（tail-only）private 方向。显式反例表 `1111222200445566`；正确统一上界 \(L_{\mathrm{tot}}\le4\Pi S(w)+4W(\Pi-1)\le4\Pi(S(w)+W)\)。
   - 旧的 994 表“fail (CERT)”数值结论本身仍真（更大的上界只会让失败更容易），但旧的 [proved] BND 和作为充分条件的 (CERT) 推导须更正。
   - `check.gap(w,0,None)` 对 pure-yz 表使用 \(W_L=W-4M\)；报告/脚本中凡把 margin 写成 \((D-H)W-\mathrm{Geo}\) 或 \(W_L=W\) 的地方要改成 \(W_L\)，并说明右侧 G-bound 使用 full \(W\) 是保守的。
   - 提醒后续不要用 `4P(w)`/`4S(w)` 子界作为完整 private charge 上界而不加 prefix-empty 项。
2. 若更新目标报告，修正 §5A.2 的 margin 定义和 “W_L=W”；给 §5.3 item 1 加 prefix-ansatz 限定；把 §0 的 “triple need not have four boxes” 改为 “only if the ambient used direction has size 3”；把 “SCAL alone cannot ...” 明确标注为 numerical。
3. 若要继续 roof-aware LP，先补上 exact support/ansatz、W_L 记账和 rational 验证，再谈 C7 优化；当前没有优化结果，不能声称有 new obstruction。

（审计结束。）
