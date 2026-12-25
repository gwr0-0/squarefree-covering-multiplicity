# STROUD_AUDIT_REPORT
## 独立数学审稿报告：*Lower bounds for exceptional prime multiplicity in squarefree odd coverings*（review draft v1）

**审稿对象**：Michael Stroud, *Lower bounds for exceptional prime multiplicity in squarefree odd coverings*, review draft v1, 2026-12-13；公开仓库 `https://github.com/Stroudmj00/squarefree-odd-coverings`。
**获取时间**：2026-12-24T09:03:25Z（`git ls-remote`）；克隆后 `HEAD = 1d6c9ddbc178ff1227cd3673176cd90be6201fad`（2026-12-13 12:10:48 −0600）。论文 v1 的 tag `review-v1 = b952382f8a43957dc9b95571d8d6e9fe1500b01f`；tag 之后 3 个 commit 才加入 Lean（论文文件与 tag 一致）。
**本报告的证据标签**：`[proved]`、`[verified]`、`[computer-assisted]`、`[searched]`、`[numerical]`、`[open]`。

---

## 0. 审稿结论（先看这一段）

**没有发现反例、致命数学错误或 Lean 语义错位。** 在下列“信任前提”下，草稿的主要结论成立：

1. 接受 Lean 4.29.1 的 8 个 `native_decide` 闭布尔求值的**编译/运行时可信号**（不是内核证明）；
2. 接受本审计独立重放的有限算术（我们用自己的 10^30 定标整数区间递推、自己的 192 元重标号群枚举、自己的 8-mask 穷举、自己的 66 类构造检查）；
3. 接受 Part I 的解析归约（人工逐条复核，补写若干压缩细节后无误）。

在这些前提下：

- **$\tau_7 = 6$** 成立（上界 HSW Theorem 3.4 已有；下界来自 Part II，Part I 只给 $\tau_7\ge5$）。
- **$\tau_p \ge p-4$（所有奇素数 $p$）** 成立。
- 精化表 $\tau_5\ge4$、$\tau_{11}\ge9$、$\tau_p\ge p-3$（$p=13,17,19,23$）成立。
- 因而 $t_p<\tau_p$（$p\ge5$）作为表算术成立；**上界 $\tau_7\le6$、$\tau_p\le p-1$ 与 $t_p$ 的所有上界都是 HSW/Bispels 的已有结果**。

**问题等级**：没有 P0（可能推翻定理）问题；有若干 P1 级“可局部补写的论证缺口”（不改变真值），以及 P2/P3 级的归属/措辞/记录问题。详见 `CORRECTIONS.md`。
**能否投稿**：可以作为一篇（篇幅不小的）**computer-assisted** 论文送审/预印本；它不是“纯内核已证”的论文。主要待办：把关键数值链的独立复核做全，并明确披露 `native_decide` 信任边界。

---

## 1. 获取、完整性、版本

| 项 | 结果 |
|---|---|
| HEAD | `1d6c9ddbc178ff1227cd3673176cd90be6201fad`（main） |
| tag `review-v1` | `b952382f8a43957dc9b95571d8d6e9fe1500b01f`（仅论文+工具+证书，无 Lean） |
| commit date | 2026-12-13 12:10:48 −0600 |
| 文件清单 | `SHA256SUMS.txt` 共 118 条，`shasum -a 256 -c` **118/118 OK** |
| 关键 SHA-256 | `paper.tex 08dacd38…`, `paper.pdf e2ac160f…`, README `0408f0e8…`, 四个 certificate，工具等（见 `independent_checks/PROVENANCE.md`） |
| Lean | toolchain `leanprover/lean4:v4.29.1`，Lean 4.29.1（commit f72c35b…, arm64）；Lake 5.0.0-src；无 Mathlib（lake-manifest 无依赖） |
| Python | 3.15.3；C++：Homebrew GCC 16.2.0 (`g++-16 -O3 -std=c++17`)；NumPy 2.5.5；macOS arm64 |
| 原作者环境 | README 自述 Python 3.14.0 + Clang 22.1.7，Windows（不可逐字节复现） |
| 受跟踪文件 | 审计全程未改；`git status` 最后为 clean（只清理过自建的 `__pycache__`） |

从公开仓库重新克隆；本报告不依赖旧的 `.work/referee_audit/` 快照（只把其中文献抄本当线索并重新核对）。

---

## 2. $\tau_p$ 的精确含义（先定义，后证明）

HSW Question 1.5 原文（期刊版 p.2，arXiv:2104.00602 同）：

> “For any odd prime $p$, let $\tau_p$ be the smallest nonnegative integer for which there exists a covering system of the integers that has $p$ as a modulus exactly $\tau_p$ times, such that all other moduli are odd, distinct, square-free, and greater than 1.”

逐项核对 Stroud 的 `Audit/Signed.lean`（`Valid`/`Covers`/`multiplicity`）与 `Audit/Statement.lean`（`Allowed`/`Covers`/`Uses`）：

| 问题 | HSW Q1.5 | Stroud | 结论 |
|---|---|---|---|
| 模数奇、$>1$ | 是 | `Valid` 有 $∃k>0, m=2k+1$；`Allowed`: $1<m\land m\%2=1$ | 一致 |
| 平方自由 | 全部（“all other”只针对 p；p 是素数） | `∀d, d^2∣m → d≤1`；`Squarefree` | 一致；$p^2$ 排除 |
| 只有一个模数可重复 | 模数恰为 $p$ 的类可以出现多次；其余模数互异 | `Valid`: 对 $m\ne p$, count≤1；`Allowed`: filter $(m\ne p)$ 的 Nodup | 一致 |
| $pd$（$d>1$） | 可用，且是“另一个模数”、只计一次 | 同 | 一致，草稿显式声明 |
| 冗余/重叠覆盖 | 允许；Definition 1.1 只要求覆盖 | 未要求 disjoint/exact/minimal | 一致 |
| $p$ 可出现 0 次吗 | “smallest nonnegative”；定义允许 | `Realized p 0` 允许 | 一致（但 BBMST 排除 0、1；实际 $\tau_p\ge2$） |
| 是否计“含 p 的模数个数” | 否，只计模数恰为 p | `multiplicity` 只 filter $=p$ | 一致 |

**不与 $t_p$、全局重数 $s$、最小模数问题混淆。** $t_p$ = HSW Question 1.4（去掉 squarefree）；$s=m(\mathcal A)$ = 所有模数出现次数的**全局**最大重数（KKL Def. 2.2）；minimum modulus 研究的是 $\min m_i$。草稿没有把这几者混同：它明确写 “Only the integer p itself may repeat. Distinct multiples of p remain available.”，并且在引用 HSW/Bispels 的 $t_p$ 界时一直带 “unrestricted” 的限定。

**一个语义检查**：`SignedCover.tau` 有 fallback 0（`if h : ∃k, Minimum p k then … else 0`）。这不造成假定理：Lean 证明 `tau_spec` 说明 “对奇素数 p，最小值存在”，且所有结论都用 `OddPrime p` 假设。`uniform_lower`、`paper_bounds` 的类型与论文陈述一致：`p - 4 ≤ tau p` for all odd prime p（同 `p ≤ tau p + 4` 避免 $p=3$ 的截断减法）。

---

## 3. 数学证明逐部分审核（Part I）

### 3.1 尾部失真论证（§I.1，行52–69）

对所有素数 $>P=2^{22}$ 的有限系统按最大素因子排“行”。在 q 处，条件命中概率的上界来自一个“把概率尽量压到未命中数字上”的分布：每个数字质量至多 $3/(2q)$。于是条件命中概率
$$(1-\tfrac32(1-u))_+ = \frac{(3u-1)_+}{2} \le 2u^3 \quad (4u^3-3u+1=(2u-1)^2(u+1)\ge0).$$
$u\le R_q/q$，把 $R_q^3$ 展开成有序三元组（允许重复）；三行在各自素因子并集 $U$ 上“相同数字”的逐次条件概率 ≤$\prod_{r\in U}3/(2r)$——这需要“任意历史下、任一 $r$ 数字的条件质量 ≤3/(2r)”这一事实（论文只隐含写了；见 CORRECTIONS B-1/B-2）。把行数换成容量，并用独立 Bernoulli $I_r$（均值 $3/(2r)$）替代逐次条件化，得到必要代价
$$\Phi_{\rm tail}(N)=\sum_{q>P}\frac2{q^3}\mathbb E\Big(\sum_a N_{aq}\prod_{r\mid a}I_r\Big)^3\ge1.$$
常数向量 $x$ 上为 $Kx^3$，$K=2\sum_{q>P}q^{-3}\prod_{P<r<q}(1+21/(2r))$。核对：$\mathbb E(1+I)^3\le1+21/(2r)$（$r\ge7$）；$(n,2n]$ 内素数 ≤$2n/j$（它们整除 $\binom{2n}{n}\le4^n$，$j=\log_2 n$），块乘子 <3，块贡献 $\le12/(jn^2)$，比 ≤3/4，故 $K\le48/(22P^2)<3/P^2$。加 $(3/P^2-K)N_{d_*}^3$ 变成精确 $3x^3/P^2$ 的对角线，保持单调与方向凸。**以上复核无误**；收敛/极限交换性一句可由单调收敛补全（实际系统有限）。

### 3.2 前缀素数（§I.1 行71–90）

(I.1) 由对 $q-x$ 个 free digits 的投影覆盖取平均 + 方向凸（次可加）得到；核对无误。
(I.2) 的三个分支：对 $x<t$ 直接有 (I.1)；对 $t\le x<q$ 用 $\Delta\ge(q-x)(1-U)$ 代入；$x\ge q$ 或 $U\ge1$ 显然。核对无误。
**关键（也是最压缩）的是保持 increasing differences**：$F_2-F_1= \frac{(t-x)[\Delta-(q-t)]}{(q-t)(q-x)}$ 随 $\Delta$ 单调，故两分支“single crossing”，max 才有 increasing differences；$x$ 方向导数 $\min(\Delta,q-t)/(q-x)^2$（$x<t$）、$1/(q-t)$（$x\ge t$）在 $t$ 处不下跳。文中提了单调整但未点明这对“max 保持”的必要性（CORRECTIONS B-5/B-6）。**结论与证明方向均正确**。

### 3.3 一次比较所有投影（§I.2，行92–106）

(I.3)⇒(I.4) 的证明：固定排序网络逐列 compare-and-swap（每次把两行换逐点 max/min，由四点不等式总 cost 不降）；排序后所有列递减；用 $ja+\sum_i(v_i-a)_+=v_1+\dots+v_j$（在 $a=v_j$ 取等）把 (I.3) 化成“任意前 $j$ 项和 ≤ $L$”；逐列替换 + 前向差 $s_i$ 非增 + 求和分部。**逐行核对成立**。证明回答了一个可能会被忽略的点：不需要各列的“中心”相同，排序网络是同一套操作即可（这里代价 $\Phi$ 方向凸即可）。

### 3.4 小三维网格与 8-mask 表（§I.3，行108–131）

- 删三条线（长 $k,4,2$）与至多一点后 $h\ge8k-(k+4+2+1)=7k-7$；等号三线不交。
- 固定后续非空 support $d$，8 个 $e\mid 105$ 的模数 $ed$ 各给一个 mask（$\emptyset$ 是常数 1）；对任何放置，投影计数 ≤8 mask 和。
- 表中 $B_j=\sum_H(N-j)_+$ 的界：全盒最大分布 $8,4,2,1$（$1,k+3,4k-1,3(k-1)$ 个格）→ $B_1=7k+15,B_2=2k+12,B_3=k+8,B_{4..7}=4,3,2,1$；删三线 ⇒ $B_1$ 至少损失 3；disjoint 时第一坐标 singleton 全包含一条线 ⇒ 额外损失 $\min(k,4)$；$B_2,B_3$ 在 disjoint 情形至少损失 1（纤维切片 + 中点不等式 + 整数性把 $1/2$ 变成 1）。
- 由二阶差分 $c_i=B_{i-1}-2B_i+B_{i+1}$ 造 $L$；核对 $c_i\ge0$、$\sum c_i=h$、$c_5=c_6=c_7=0$。

**这些有限组合事实已由独立脚本从头穷举确认**：128 个参数选择（77 个互异 $H$）全部含四模板之一的 192 元重标号像；四模板的极大和个数 **407 / 344 / 442 / 527** 合计 1720；加零 mask（缺类）后极大集不变；全部 8-mask 和都被这些极大向量支配。**这一项是 [verified]。**

### 3.5 算术、遗漏、阈值与表（§I.4，行133–160）

- 坐标扩大单调性（限制乘积/重标号/丢空 mask）成立；因此 omit11 可同时覆盖 $p=7,11$；omit23 覆盖 $13\le p\le23$；完整列表覆盖 $p\ge29$ 与 $p=5$（也用于 $p\ge7$ 的弱界）。
- STARTS 阈值：$1\le t<q$；独立复算全部通过。
- 递推中 $x\ge t$ 与 $x<t$ 两分支都是 $U=V(x),W=V(2x)$ 的非负系数线性组合，故分别对两个输入单调 ⇒ 分别上取整合法（即使“两个上界之差”小于真差）；$x\ge P$ 的对角式 $Ax-B+C(x/P)^3$ 系数递推 $(A+1)/(q-t),\,t/(q-t),\,7C/(q-t)$ 核对无误。
- **本审计独立复算（不复用作者代码）**：用 scale $10^{30}$ 的整数区间递推（`independent_checks/interval_diagonal.py`）复现了 3 个 omission 的 $V(1),V(2),V(4),V(8)$，每个都与论文 9 位表相同；由它重算的 6 个“最坏电荷”全部 $<1$，数字与论文表在 9 位上一致（`grid_charge_replay.py`）。$p=5$ 的特例 $(V(4)+2V(2))/3=0.798506442<1$ 也核对。**这是 [verified]（有限算术）。**
- 由表得到的结论：$\tau_5\ge4$；$\tau_7\ge5$；$\tau_{11}\ge9$；$\tau_{13..23}\ge p-3$；$\tau_{p\ge29}\ge p-4$；通式 $\tau_p\ge p-4$。**注意 Part I 自身只给 $\tau_7\ge5$，不是 6。**

---

## 4. 数学证明逐部分审核（Part II：$\tau_7=6$）

### 4.1 上界（§II.1，行171–179）

独立重放 66 类构造：66 个类、61 个互异模数（只有 7 出现 6 次）、所有模数奇且平方自由、周期 $255255$ 的每个剩余类至少被击中一次（实际击中数 1..6，即有重叠）。**$[verified]$**（上界本身是 HSW Theorem 3.4，不新；此构造是独立见证）。

### 4.2 归约到 4 个模板（§II.2）

若 $\tau_7\le5$：在 $2\times4\times2$ 盒上删除 $(0,0,*)$、$(a,*,0)$、$(*,b,c)$ 与一点 $(u,v,w)$ 得 $H(abcuvw)$；128 个参数选择每个都包含四模板（111010、111020、111021、011021）之一在重标号群 $(S_2\times S_4\times S_2)\rtimes C_2$（阶 192）下的像。**该群必须完整**（少了换轴只有 107/128 覆盖）；独立验证 128/128 通过。128 是参数选择数，互异 $H$ 只有 77 个（纯文字问题）。
对每个模板 $H$，投影计数向量 ≤8-mask 和 ≤ 某个极大和（407/344/442/527 个）。$[verified]$。

### 4.3 价格、传递、两个锚定素数（§II.3–II.5）

- (II.2) $\Phi(N)\le b_0+\sum_d f_d(N_d)$：用路径收费 + increasing differences（对目标截断的增量 ≤ 全扫描增量）；$b_0=V(1)$；价格凸。射线分解 $\sum_d\lambda_{d,\nu}=1$。
- 价格传递 (II.1)/(II.4)：$c_j=(p-\min(j,t))^{-1}$、$D(j)=\sum_f(f(2j)-f(j))$；$D(j)\le p-t$ 条件只在传递时用；三条增量公式给出新的射线；到 cut 后有 $f(1)=0$。
- 双锚定 (II.3)：对 $X,Y\in Q$，$a=11-X$、$b=13-Y$；删 $Z$ 个 rectangle 点（$Z\in Q$ 支配 $143d$ 的计数）；用凸性把同一条线上的行对齐；得到
  $$0\le -(1-b_0)\langle w,ab\rangle +(1-b_0)\max_{Z\in Q}\langle w,Z\rangle +\sum_f\max_{A,B,C,D\in Q}\langle w,G_f(A,B,C,D)\rangle.$$
  关键点：两个混合项 **共享同一个 $A$**（不能分别独立最大化）；证明用同一张 11×13 矩形上的计数总上界。又用 $Z\ge1$ 得系数 $(a-1)(b-1)-1\ge7$（$a\ge3,b\ge5$；因为 $Q$ 的任一分量 ≤8）与 $0\le b_0\le1$。这一推导逐式复核成立（CORRECTIONS B-12/B-13 要求补写细节）。
- 单锚定 (II.4) 同理；$w$ 由证书 base 与 $r$ 序列定义（默认 cut=5，特定 $Y$ 有 `-` 覆盖行）；权重 ≤25000。
- 有限最大：先对固定 $A$ 分别由中点界优化 $B,C$，$D$ 单独 max；剪枝用“可 skipping 的上界”；`--audit` 用原式（不做中点差修正）重算 8 个选择。证书 136,519 条（单 1,178 + 双 135,341）全部严格负；四条模板结果 `7/80613/388954`、`262/28208/45687`、`382/26520/123675`、`527/0/9900256` 与 README 表一致。
- 64 位溢出：int64 的绝对量上界 $\le 8\cdot25000\cdot480\cdot50\cdot10^9\approx4.8\cdot10^{18}<2^{63}-1$；中间量也有界。核对了 `Test` 中 `4*top*(unit−base)`、`4*((r−1)(s−1)−1)` 等；C++ `int64` 无溢出迹象（作者还写了对照论证）。**这不是独立形式证明，但数值上成立。**

**Part II 的独立复核状态**：我们的独立脚本复算的是**输入组合事实**（模板、极大向量、66 类构造、对称群、条数），以及 `tight.py` 对最紧两例的直接数值；**没有**从零重算全部 7 张价格表/136,519 条。若要求“完全独立”，仍需一次独立实现的重算。这是本审计未完成的最大一项（`[open]`）。

---

## 5. Lean 形式化审核

（详见 `notes/lean_trust_audit.md`；本节为摘要。）

- `Audit/Signed.lean` 是一个不 import 实现细节的独立定义族（`System := List (Nat×Int)`，`Valid`、`Covers`、`multiplicity`、`Realized`、`Minimum`、`tau`）。`Audit/Statement.lean` 用 `List Row`/`Allowed`（与论文一致）。`Translation.lean` 证明 `realized_iff`、`lower_iff`、`exact_iff`（`Signed` ↔ `internal`）。`Minimum.lean` 证明对奇素数最小值存在（用全部 p 个 mod p 类）。
- `Audit/Review.lean` 的最终类型（全部由 `#check` 验证）：
  - `SignedCover.no_five_or_fewer (C : System) (v : Valid 7 C) (h : Covers C) (few : multiplicity 7 C ≤ 5) : False`
  - `SignedCover.tau_seven : tau 7 = 6`
  - `SignedCover.uniform_lower (p : Nat) (hp : OddPrime p) : p - 4 ≤ tau p`
  - `SignedCover.paper_bounds : 4 ≤ tau 5 ∧ tau 7 = 6 ∧ 9 ≤ tau 11 ∧ (∀p, OddPrime p → 13≤p → p≤23 → p−3≤tau p) ∧ (∀p, OddPrime p → p−4≤tau p)`
  - `SignedCover.headline`。
- **没有 `sorry`、没有新增 `axiom`、没有 `unsafe`/`implemented_by`/`extern`/`opaque`**（grep + 构建全程）。额外信任全部来自 **8 个 `native_decide` 宣告**：`Wide.checked`、`Cuts.evaluated`、`Cuts.priceEvaluated`、`Search.checkedFirst`、`checkedSecond`、`checkedThird`、`checkedFourth`、`Wide.smallEvaluated`。`headline`（uniform + τ7）的闭包含其中 7 个（不含 smallEvaluated），`paper_bounds` 含全部 8 个；`Trust.lean` 逐一列出对应的 `_native.native_decide.ax_1_1` 并比对集合。
- `checks/Trust.lean` 用 `collectAxioms` 检查每个最终定理的闭包**精确**等于 allowlist（`propext`, `Classical.choice`, `Quot.sound` + 对应 native axiom），并拒绝缺失或额外的依赖。294 条 `#print axioms` 报告（`Audit.lean` 为主）由 `verify.ps1` 对照 allowlist。
- **构建与重放（本次全新构建，exit 0）**：

  | 命令（`repo/lean/` 下） | wall | 结果 |
  |---|---:|---|
  | `lake build Audit` | 4014.9 s（≈66m55s） | 100/100 目标；包括 4 个 Search 的原生求值 |
  | `lake env leanchecker -v Audit Weighted` | 73.9 s | exit 0；96 模块 kernel 重放，无错误 |
  | `lake env lean -j1 -M 1450 Audit.lean` | 9.8 s | exit 0；294 条 `#print axioms`：282 条带公理但均为标准 3 公理，12 条无公理；无 `native` 字样 |
  | `lake env lean -j1 -M 1450 checks/Trust.lean` | 15.7 s | exit 0；35 条依赖集检查全部通过，末行 `All dependency sets matched.` |

  关键中点：`SignedCover.no_five_or_fewer`/`tau_seven` 依赖 6 个 native 公理；`uniform_lower` 1 个；`paper_bounds` 8 个；`headline` 7 个。`SignedCover.six_suffice` 只依赖标准三公理。`lake env leanchecker -v` 重放的是证明项，**不执行/不验证** `native_decide` 的闭求值（8 个原生公理作为普通 axiom 被 kernel 接受）——Lean README 本身也这样写。
- **Lean 与论文原检查器并不逐字相同（已披露，不构成漏洞）**：Lean 的 uniform 证明用自己的 $P=2^{20}$、scale $10^{19}$、不同阈值分段（论文写 $2^{22}$/$10^{22}$/STARTS）；`README` 已说 “shorter schedule suffices”。`Weighted` 的 `verify` 用无界 `Nat`，**不**检查权重 ≤25000/64 位溢出，也不拒绝多余的 `changes`（论文说 “rejects … unused record”）；缺必需记录仍会失败，多余的忽略不会放过未检验的 (X,Y)。论文的 136,519/407 等是诊断统计，不是 Lean 证明前提（Lean 只依赖 `check … = true`）。这些都记录在 `notes/lean_trust_audit.md` §7.6。
- **边角语义**：`Audit.lean` 的 294 条中 12 条无公理、282 条只有标准三公理是本审计逐行数的；“294” 不是「294 个定理需要 native」——Trust.lean 另行给出 35 条最终依赖数。
- **可选的 `checks/Cases.lean` 诊断也单独复跑（117.58 s）**：`111010 407/7/80613`、`111020 344/262/28208`、`111021 442/382/26520`、`011021 527/527/0`，`missing 0`，与 README 计数一致（`logs/lean_cases.txt`）。同样，这些计数不是 Lean 证明的输入，只是诊断。
- **语义符合性**：最终定理里的 `tau` 与论文的 $\tau_p$ 逐字一致（见 §2）；`SignedCover` 侧没有把 “all other distinct” 写错：`Valid` 对 $m\ne p$ 的 `multiplicity m C ≤1`；`Allowed` 的 `filter (· ≠ p)` 是 Nodup。`OddPrime` 是 $1<p$、奇、无真因子（与素数等价，Lean 证明 `prime_iff`）。

**边界**：`native_decide` 的语义是“执行编译后的程序并相信它返回了 true”；Lean 自己的说明也承认这种证明依赖 compiler/runtime。对不信任此点的读者，最终数值结论目前只能算 [computer-assisted]，不是 [proved]。

---

## 6. Python / C++ 证书审核

| 文件 | 作用 | 本审计做了什么 | 结果 |
|---|---|---|---|
| `tools/verify-repeated-prime.py` | Part I 的对角递推、$V(1..8)$、6 个电荷 | 通读；运行（exit 0）；用**自己的** $10^{30}$ 区间递推独立重算 | 一致；$[verified]$ 有限算术 |
| `tools/audit-repeated-prime.cpp` | 55 layouts × 3 widths 的整数枚举；独立 `__int128` 路径 | 通读；`g++-16 -O3 -std=c++17` 编译运行 | exit 0；0.991360603…、0.983814519…、0.987129257… 与论文一致；$[verified]$（另立枚举） |
| `tools/verify-tau-seven.py` | 66 类构造；价格表生成；调用 C++ | 通读；运行 `--audit`（≈5m57s） | exit 0；4 模板 7/80613/388954 等与表一致 |
| `tools/tau-seven-masks.cpp` | 模板、8-mask 极大向量、权重检验 | 通读；运行；另用独立枚举重算极大向量 | exit 0；极大个数 407/344/442/527 独立一致；136,519 条 strict 负 |
| `certificates/tau-seven/*.txt` | 4 个权重文件（`111010` 有 281 条 override，208 个 main = 407 的对称轨道代表） | 读格式；SHA 一致；C++ 使用它们 | 一致 |
| `lean/checks/tight.py` | NumPy 独立数值重算最紧的两个例子 | 运行 | exit 0；single excess ×4=−51,169,607,400，margin 45,687；paired ×4=−107,948,393,291,848，margin 21,125,062；与 README 同。只复核两输入，不证全局最小 |
| 我的 `independent_checks/*` | 66 类构造、区间递推、电荷、128 模板/极大向量 | 运行 | 全部通过 |

**未独立完成**：从零独立重写并运行整条 Part II 价格链（7 张表）。作者 C++ 与 Python 的交叉一致性只说明两份实现一致，不等于独立。这是应继续投入的点。`--audit` 只重算 **8** 个所选最大化，不是全量重放（README 已如实说明；C++ 输出 `direct audits 3+2+2+1`）。

**数值细节核查**：两点中点界、舍入方向、`a=11−X`、`b=13−Y`、$Z\ge1$、$b_0$ 的 $[0,1]$、`base≤unit`、`cap≤50·unit` 均在 C++ `assert` 中且通过；`Q` 的每个分量在 1 到 8 之间（独立确认），所以 $a\ge3,b\ge5$、$(a−1)(b−1)−1\ge7$。**唯一应注意的文档点**：论文行158 “scale is 10^22” 是对 Python 主检查器说的，C++ 独立检查器用 $10^{15}$（CORRECTIONS C-3）；不影响结论。

---

## 7. 针对题目列举的常见错误逐项排查

| 可能的错误 | 结论 |
|---|---|
| 有限截断与无限尾部的非法交换 | 没有：$P=2^{22}$ 的尾部用显式收敛级数与块估计（$K<3/P^2$）包住；$P$ 与覆盖系统大小无关（Lean “cutoff independent of modulus sizes”）；实际系统有限，无穷和由单调收敛；Part II 的 $P=2^{20}$ 同理。 |
| 隐藏的 $p,k$ 依赖 | 阈值由 $p$ 定义、$k\in\{3,4,5\}$；网格 $h\ge7k-7$ 依赖 $k$；没有把 $p$ 或 $k$ 当常数漏掉。遗漏列表的坐标扩大单调性（对每个 p 单独比较）已核对。 |
| 量词顺序 | 最终为 $\forall p$ 奇素数，$\forall$ 覆盖…；$X,Y$ 的枚举是 $\forall X$ 或 $\forall(X,Y)$；权重证书 per (X,Y/cut) 定量；见 `Search.exclude_five` 的穷尽。未见倒置。 |
| 舍入方向 | 朝向安全方向：对 $V$ 用上取整、$B$ 用下取整、$V(3)\le(V(2)+V(4))/2$、$D(j)\le p−t$ 条件；已从两个输入分别单调性确认（见 §3.5）。 |
| 溢出/负值 | C++ 的 int64 上界论证成立（<2^63）；Lean 用任意精度 Nat/Int；无负数被当成上界；`1−b0≥0`。 |
| “每个模数最多几次” vs “每个整数被覆盖几次” | 没混淆：$\tau_p$ 计模数出现；覆盖重叠被允许。66 类的见证覆盖数最多 6（验证），不要求 exact。 |
| $p^2$ 或 $pd$ | 定义一致：$p^2$ 被 squarefree 排除；$pd$ 是可用的另一个模数。 |
| 把“每个模数最多出现若干次”当全局重数 $s$ | 没发生；未引用 $s$ 类结果作下界。 |
| 把 $t_p$ 的上界 / 最小模数结果当 $\tau_p$ 下界 | 没发生；草稿对 $t_p$ 的引用都带“unrestricted”。 |

---

## 8. 文献与原创性（详见 `LITERATURE_AND_PRIORITY.md`）

- **HSW（Discrete Math 345 (2022) 112936）**：Question 1.5 = $\tau_p$；Thm 3.4 $\tau_7\le6$；Cor 5.2 $\tau_p\le p-1$（$p\ge7$）；$t_p$ 的表与 Theorem 3.2 条件结论。**没有 $\tau_p$ 的下界**。BBMST 2021（不存在奇、平方自由、互异覆盖）⇒ $\tau_p\ge2$。这是已发表的最强 $\tau_p$ 下界（此前）。
- **Bispels et al.（Discrete Math 349 (2026) 115013；arXiv:2507.16135）**：只研究 $t_k$（无平方自由），Thm 2.4：$t_p\le p-5$ for $p\ge17$；无 $\tau_p$。不要把它的 $t_p$ 界当 $\tau_p$ 界。
- **KKL（arXiv:2212.01299v2; Int. J. Number Theory 20 (2024) 471–479）**：$s$ 是全局重数；Theorem 1/2 最小模数、Theorem 3 由 $s$ 控制最小模数。无 $\tau_p$；不可与 $\tau_p$ 混。distortion method 来自 BBMST。
- **Dai–Li–Li–Yi（arXiv:2611.15110）**：只对 distinct covering 的最小模数；Lemma 3.2 是条件比较/方向凸性引理。**Stroud 的 (I.2) 同型但不是其逐字特例**（CORRECTIONS C-1）。
- **经典 exact/disjoint covering（Newman–Znám、Berger–Felzenbaum–Fraenkel、Simpson、Zeleke–Simpson 等）**：对象是最大模数/唯一重复模数、exact/disjoint 结构；不是指定素数 $p$ 的 $\tau_p$。
- **相对于已查公开文献的新东西（若证明成立）**：$\tau_p\ge p-4$、$\tau_7=6$ 的下界、$\tau_5\ge4$、$\tau_{11}\ge9$、$p=13..23$ 的 $p-3$；以及 $t_p<\tau_p$ 的推论（表算术）。**非新**：所有上界（HSW），$t_p$ 界（HSW/Bispels），distortion method 本身。归属上应说“在已查公开文献中未见”，不宣称世界首次。

---

## 9. 哪些只是已有理论的直接应用

1. $\tau_7\le6$、$\tau_p\le p-1$：HSW Thm 3.4 / Cor 5.2 的直接引用（本稿给独立 66 类见证，但上界不是新定理）。
2. $t_p$ 的上界：HSW Table 1 / Thm 4.3、Bispels Thm 2.4。
3. “$t_p<\tau_p$”：由上述上界和本稿下界的**表算术**直接得到（并且需要用精化表，不只是统一 $p-4$：$p=13$ 处 $\tau_{13}\ge9=t_{13}$ 不严格）。
4. 方法层面：distortion 来自 BBMST（1811.03547, 1901.11465），direction convexity 比较来自 Dai；Stroud 的新意在把 pricing / 条件比较用于“指定素数的重复次数”的平方自由问题，以及随之而来的有限证书（尤其是共享 $A$ 的 (II.3) 与 4 模板归约）。
5. 需要独立反思的原创性：4 模板/8-mask、价格传递、加权证书等设计是否已有同类方法（未在已查文献中见到）；只能保守地相对已查文献陈述。

---

## 10. 最终判断与 8 问答案

1. **核心主张成立吗？** 在“接受 8 个 `native_decide` 求值的编译/运行时信任 + 本审计独立重放”的前提下：**成立**。未找到反例或致命错误。严格证据等级是 [computer-assisted]，不是 [proved]。
2. **哪些证明/Lean/计算证书有致命问题？** **没有发现致命问题。** 唯一的信任边界是 `native_decide`（不是内核证明；leanchecker 重放不覆盖）；不是错误。
3. **哪些只是可修复缺口？** 见 `CORRECTIONS.md` B-1…B-16（条件质量 ≤3/(2q)、successive conditioning 的量词、max 保持 increasing differences 的 single crossing、跨 t 的凸性、尾部级数收敛、8-mask 表中 $B_2/B_3$ 的 disjoint 损失、价格分解/传递的细节、从逐点成本到加权 (II.3) 的代数、舍入、阈值表入正文）。都可局部补写；不影响真值。
4. **哪些相对于已发表文献是新的？** $\tau_p\ge p-4$、$\tau_7=6$ 的（下界）精确值、$\tau_5\ge4$、$\tau_{11}\ge9$、$\tau_{13..23}\ge p-3$，以及 $t_p<\tau_p$（$p\ge5$）这一推论。**在已查公开文献中未见**，不说世界首次。
5. **哪些只是 HSW/经典的直接推论？** $\tau_7\le6$、$\tau_p\le p-1$、$t_p$ 上界、distortion/direction-convexity 方法本体；$t_p<\tau_p$ 是表算术。把 $t_p$ 的 $p-5$ 当 $\tau_p$ 界是错误的（草稿没犯）。
6. **足以形成可投稿论文吗？** 可以作为一篇带完整证书的 computer-assisted 论文送审；不建议按“纯证明已终审”的口吻宣传。需：补写 §3/§4 的压缩缺口；披露 native 信任边界；补全独立重算（尤其 Part II 价格链）。按当前公开状态是合格的“unrefereed preprint + unaudited? 现已被本审计复核”档位，不是已发表定理。
7. **只保留一个主张？** **$\tau_7=6$**。它是精确值，上界已有 HSW 对照，下界只用 4 模板 + 证书（较独立的逻辑单元）；也是最小、最可核查的“完成一个未决量”的结论。其次是 $\tau_p\ge p-4$（面更广但要依赖 Part I 全链）。
8. **下一步最值得投入？** (a) 把 8 个 `native_decide` 的闭布尔检验改为**内核可验**的证书（或独立可信 checker + 正确性证明），尤其是 4 个 search 的最大化；(b) 从零独立重写 Part II 价格链并重放 136,519 条； (c) 定出精确 $\tau_5\in\{4,5\}$、$\tau_{11}\in\{9,10\}$（及 $\tau_p$ 是否 $p-1$）；(d) 尝试把 $p-4$ 改进为 $p-3$（或反例）；(e) 检查“$t_p<\tau_p$”对 $p=3$ 的情形（$\tau_3$ 未知）。

---

## 11. 本审计的局限

- 没有从零重写 Part II 全部 7 张价格表/136,519 条加权检验（只做了输入组合事实、最紧两例、作者代码重放）。
- Lean 的 `native_decide` 评估我们**重跑了**（编译成功→告诉/道理：构建成功并打印依赖），但“重跑成功”本身仍是对同一 compiler/runtime 的信任；没有独立的 second implementation of the compiled evaluator。
- 我们没有做数据库级的世界文献穷尽；只核查了指定文献及直接邻居。
- 我们只读了 `paper.tex`；`paper.pdf` 的正文一致性没有逐字 diff（SHA 固定、体积、来源同一 commit）。
- 我们对 Lean 源码做了人工抽读（定义、主要定理、关键 helper 的类型），没有逐行逐证明阅读 11,500 行；build + `#print axioms` + Trust.lean 是主要的机器保证。

---

### 附：本审计交付物索引

| 文件 | 内容 |
|---|---|
| `STROUD_AUDIT_REPORT.md` | 本报告 |
| `CLAIM_LEDGER.md` | 逐条主张/引理/证书的台账（含证据标签、依赖、文献、结论） |
| `LITERATURE_AND_PRIORITY.md` | 定义/定理号/优先权核查 |
| `CORRECTIONS.md` | 全部问题的定位、类型、影响、最小修复 |
| `ASSESSMENT.md` | 总体评价、保留哪一个、下一步 |
| `independent_checks/` | 独立重写脚本、重放日志、hash/环境记录 |
| `notes/` | part1/part2/lean/enumeration 的详细备忘录（中间证据） |
| `logs/` | 全部运行日志（原始输出） |
